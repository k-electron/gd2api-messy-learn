"""What the shop's tables said about an order line at the moment it was placed: one row per line, for the trained models.

Built from `data/store/` only and without a word of any conversation (words.py and said.py add those). Each figure about a
customer, a product or a contact counts only what had happened before that moment. The rules are those of store.py: nothing at the same
moment counts, so neither does the rest of the same order, and the outcome of a case counts from when the shop had decided it.

How it works: everything that happened is a `Log`, sorted by group (a customer, or a customer and a category) and time. What a group had
seen by some moment is then the difference of two running totals, for all rows at once.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from functools import cached_property
from typing import Any

import numpy as np
import pandas as pd

from . import listing
from .store import CASE_STATES, CHANNELS, RETURN_REASONS, TOPIC_CODES, Store, month_name, month_number, track_records
from .view import _same_size_system, _size_scale

Array = np.ndarray
DAY = 86_400
SETTLED = 45  # days after which a line without a return counts as kept. Requests come within 30 days, parcels some days later
UNITS = 25.0  # a product starts with this many units at the rate of the version before it, or of its subcategory
LINES = 4.0  # a customer starts with this many returns that went as expected
KINDS = ("category", "subcategory", "brand", "region", "department", "last_reason", "last_channel", "last_topic", "last_outcome")  # codes, no amounts
LETTERS = {s: i for i, s in enumerate(("XXS", "XS", "S", "M", "L", "XL", "XXL", "XXXL", "4XL"))} | {"2XL": 6, "3XL": 7}


@dataclass(frozen=True)
class Table:
    """`frame` holds the columns; the other fields are about the same rows and are no columns. All past lines come first, oldest first,
    then all test orders. `returned_at` is the future: use `settled`."""

    frame: pd.DataFrame
    keys: list[str]  # "order_id/line_id" or checkout_id
    customers: Array  # customer_id
    skus: Array
    at: Array  # seconds since 1970
    is_test: Array
    returned_at: Array

    @cached_property
    def row_of(self) -> dict[str, int]:
        return {k: i for i, k in enumerate(self.keys)}

    @property
    def test(self) -> Array:
        return np.flatnonzero(self.is_test)

    @cached_property
    def cutoff(self) -> int:
        """The first test order. Nothing that happened later is ever learned from, so no test customer's rows after `as_of` either."""
        return int(self.at[self.is_test].min())

    def settled(self, now: int | None = None, since: int = 0) -> tuple[Array, Array]:
        """(rows, did it come back?) for the lines whose outcome the shop knew at `now`."""
        now = self.cutoff if now is None else now
        rows = np.flatnonzero(~self.is_test & (self.at <= now - SETTLED * DAY) & (self.at >= since))
        return rows, self.returned_at[rows] < now


def build(store: Store) -> Table:
    lines = _Lines(store)
    columns: dict[str, Array] = {}
    for part in (_order, _product, _customer, _reasons, _refusals, _sizes, _contacts, _listing):
        for name, values in part(store, lines).items():
            if name in columns:
                raise ValueError(f"two columns are called {name}")
            columns[name] = np.asarray(values, dtype=np.float32)
    returned = np.concatenate([lines.returned_at, np.full(lines.n - lines.m, NEVER)])
    return Table(pd.DataFrame(columns), lines.keys, lines.customer_ids, np.array(lines.skus)[lines.product], lines.at, np.arange(lines.n) >= lines.m, returned)


# --- time and running totals ------------------------------------------------------------------------

NEVER = np.int64(1) << 32  # later than anything


def asked_at(stamps: Sequence[str]) -> Array:
    """The moment of a question. A date alone means its first second."""
    return np.array(stamps, dtype="datetime64[s]").astype(np.int64)


def happened_at(stamps: Sequence[str | None]) -> Array:
    """The moment of an event, `NEVER` for None. With a date alone it counts from the next day on, as in store.before."""
    known = [s or "1970-01-01" for s in stamps]
    late = np.array([DAY - 1 if len(s) == 10 else 0 for s in known])
    return np.where([s is None for s in stamps], NEVER, asked_at(known) + late)


def codes(*parts: Any) -> Array:
    """One whole number per different combination."""
    out = None
    for part in parts:
        number = pd.factorize(np.asarray(part), sort=True)[0].astype(np.int64)
        out = number if out is None else out * (number.max(initial=0) + 1) + number
    return pd.factorize(out, sort=True)[0].astype(np.int64)


class Log:
    """Events by group and time. `NEVER` events are left out."""

    def __init__(self, group: Array, at: Array) -> None:
        self.order = np.flatnonzero(at < NEVER)
        key = (group[self.order] << 32) | at[self.order]
        by_time = np.argsort(key, kind="stable")
        self.order, self.key = self.order[by_time], key[by_time]

    def before(self, group: Array, at: Array, days: float | None = None) -> Seen:
        """What each group had seen before `at`; with `days`, only in so many days before it."""
        high = np.searchsorted(self.key, (group << 32) | at, side="left")
        start = np.zeros_like(at) if days is None else np.maximum(at - int(days * DAY), 0)
        return Seen(self, np.searchsorted(self.key, (group << 32) | start, side="left"), high, at)


@dataclass(frozen=True)
class Seen:
    log: Log
    low: Array
    high: Array
    at: Array

    @property
    def count(self) -> Array:
        return (self.high - self.low).astype(float)

    def sum(self, values: Array) -> Array:
        """Also of rows of values."""
        total = np.cumsum(np.asarray(values, dtype=float)[self.log.order], axis=0)
        total = np.concatenate([np.zeros_like(total[:1]) if len(total) else np.zeros((1, *np.shape(values)[1:])), total])
        return total[self.high] - total[self.low]

    def mean(self, values: Array) -> Array:
        return divide(self.sum(values), self.count)

    def last(self, values: Array, nothing: float = np.nan) -> Array:
        """The value of the latest event."""
        there = self.high > self.low
        out = np.full(len(self.high), nothing, dtype=float)
        out[there] = np.asarray(values, dtype=float)[self.log.order[self.high[there] - 1]]
        return out

    def first(self) -> Array:
        """The moment of the first event."""
        there = self.high > self.low
        out = np.full(len(self.high), np.nan)
        out[there] = self.log.key[self.low[there]] & (NEVER - 1)
        return out

    def days_since(self) -> Array:
        """Since the latest event."""
        there = self.high > self.low
        out = np.full(len(self.high), np.nan)
        out[there] = (self.at[there] - (self.log.key[self.high[there] - 1] & (NEVER - 1))) / DAY
        return out


def divide(a: Array, b: Array) -> Array:
    return np.divide(a, b, out=np.full(np.broadcast(a, b).shape, np.nan), where=np.asarray(b) > 0)


# --- the lines ----------------------------------------------------------------------------------------


class _Lines:
    """All past lines, oldest first, then the test orders. Arrays of length n cover both; those of length m only the past."""

    def __init__(self, store: Store) -> None:
        sales = sorted((s for mine in store.sales.values() for s in mine), key=lambda s: (s.order["ordered_at"], s.order["order_id"], s.line["line_id"]))
        tests = sorted(store.checkouts.values(), key=lambda c: (c["as_of"], c["checkout_id"]))
        self.m, self.n = len(sales), len(sales) + len(tests)
        self.keys = [f"{s.order['order_id']}/{s.line['line_id']}" for s in sales] + [c["checkout_id"] for c in tests]
        orders, rows = [s.order for s in sales] + tests, [s.line for s in sales] + [c["line"] for c in tests]
        self.at = np.concatenate([asked_at([s.order["ordered_at"] for s in sales]), asked_at([c["as_of"] for c in tests])]).astype(np.int64)
        self.placed = happened_at([s.order["ordered_at"] for s in sales])
        self.order_id = codes([s.order["order_id"] for s in sales])
        self.customer_ids = np.array([o["customer_id"] for o in orders])
        self.customer = codes(self.customer_ids)

        self.products = list(store.products.values())
        self.skus = list(store.products)
        place = {sku: i for i, sku in enumerate(self.skus)}
        self.place = place
        self.product = np.array([place[store.base_sku(r["sku"])] for r in rows], dtype=np.int64)
        self.sizes = [None if r["size"] is None else str(r["size"]) for r in rows]
        self.qty = np.array([r["qty"] for r in rows], dtype=float)
        self.price = np.maximum(np.array([r["unit_price"] for r in rows], dtype=float), 0.01)
        self.discount = np.array([r["discount_pct"] for r in rows], dtype=float)
        self.gift = np.array([o["gift_option"] for o in orders], dtype=float)
        self.elsewhere = np.array([o["ship_to"] != "home" for o in orders], dtype=float)

        of = lambda key: codes([p[key] for p in self.products])  # noqa: E731
        self.category, self.brand = of("category")[self.product], of("brand")[self.product]
        self.subcategory = codes([p["category"] for p in self.products], [p["subcategory"] for p in self.products])[self.product]
        self.family = codes([self._first_version(store, p) for p in self.products])[self.product]

        cases = [s.case for s in sales]
        opened = happened_at([c and c["opened_at"] for c in cases])
        after = lambda stamps: np.where(opened < NEVER, np.maximum(opened, happened_at(stamps)), NEVER)  # noqa: E731
        self.opened_at = opened
        self.returned_at = after([c and c["returned_at"] for c in cases])
        decided = after([s.decided_at if s.case else None for s in sales])
        refused = np.array([bool(c) and c["outcome"] == "refused" for c in cases], dtype=bool)
        self.refused_at = np.where(refused, decided, NEVER)
        # Approved and never sent: until it lapses, nothing sets the case apart from others that are open.
        lapsed = np.array([bool(c) and c["outcome"] == "not_sent" for c in cases], dtype=bool)
        self.lapsed_at = np.where(lapsed, after([c and c.get("closed_at") for c in cases]), NEVER)
        self.unhappy_at = np.minimum(np.minimum(self.returned_at, self.refused_at), self.lapsed_at)  # sent back, or wanted to
        self.reason_at = np.minimum(decided, self.returned_at)
        self.reason = np.array([RETURN_REASONS.index(c["reason"]) if c else -1 for c in cases], dtype=np.int64)
        self.via = np.array([c["via"] if c else "" for c in cases])
        self.outcome = np.array([c["outcome"] if c else "" for c in cases])
        self.settled_at = np.minimum(self.returned_at, self.placed + SETTLED * DAY)
        self.came_back = (self.returned_at <= self.settled_at) & (self.returned_at < NEVER)
        self.expected = np.zeros(self.m)  # chance of a return by the product's record when it was bought. Set by _product

    @staticmethod
    def _first_version(store: Store, p: dict[str, Any]) -> str:
        while p["predecessor_sku"] is not None:
            p = store.products[p["predecessor_sku"]]
        return p["sku"]

    def past(self, values: Array) -> Array:
        return values[: self.m]


# --- the columns --------------------------------------------------------------------------------------


def _order(store: Store, x: _Lines) -> dict[str, Array]:
    """The order itself and its date."""
    when = pd.DatetimeIndex(pd.to_datetime(x.at, unit="s"))
    listed = np.array([p["price"] for p in x.products], dtype=float)[x.product]
    region = {c["customer_id"]: c["region"] for c in store.customers.values()}
    wants_mail = {c["customer_id"]: c["marketing_opt_in"] for c in store.customers.values()}
    friday = {y: _black_friday(y) for y in set(when.year) | {y - 1 for y in set(when.year)}}
    christmas = np.array([(pd.Timestamp(y, 12, 25) - t).days for y, t in zip(when.year, when.normalize())])
    since_friday = np.array([(t - friday[y]).days for y, t in zip(when.year, when.normalize())])
    return {
        "category": x.category, "subcategory": x.subcategory, "brand": x.brand, "region": codes([region[c] for c in x.customer_ids]),
        "department": codes([p["attributes"].get("department") or "" for p in x.products])[x.product],
        "marketing": [wants_mail[c] for c in x.customer_ids],
        "price": x.price, "list_price": listed, "discount_pct": x.discount, "qty": x.qty, "amount": x.price * x.qty, "below_list": 1 - x.price / np.maximum(listed, 0.01),
        "gift": x.gift, "ships_elsewhere": x.elsewhere, "gift_or_elsewhere": np.maximum(x.gift, x.elsewhere),
        "month": when.month, "weekday": when.day_of_week, "hour": when.hour, "weekend": when.day_of_week >= 5, "year": when.year + (when.day_of_year - 1) / 365.25,
        "days_to_christmas": np.where((christmas >= 0) & (christmas <= 60), christmas, 99),
        "days_since_black_friday": np.clip(since_friday, -15, 15), "sale_days": (since_friday >= 0) & (since_friday <= 4),
        "after_christmas": (christmas < 0) | (when.day_of_year <= 10),
    }  # fmt: skip


def _black_friday(year: int) -> pd.Timestamp:
    first = pd.Timestamp(year, 11, 1)
    return first + pd.Timedelta(days=(3 - first.weekday()) % 7 + 22)


def _product(store: Store, x: _Lines) -> dict[str, Array]:
    """How the product, the version before it and its shelf had done up to the last full month, as in the requests."""
    number = pd.DatetimeIndex(pd.to_datetime(x.at, unit="s"))
    month = (number.year * 12 + number.month - 1).to_numpy()
    out: dict[str, Array] = {}
    shelf = _Shelves(store, x)
    for today in np.unique(month):
        rows = np.flatnonzero(month == today)
        for name, values in shelf.on(int(today)).items():
            out.setdefault(name, np.empty(x.n))[rows] = values[x.product[rows]]
    listed = happened_at([p["listed_on"] for p in x.products])[x.product]
    out["days_on_sale"] = np.maximum(0, (x.at - listed) / DAY)
    out["price_over_shelf"] = np.log(x.price / out["shelf_price"])
    x.expected = x.past(out["product_rate"])

    # Our own customers' single lines: this product in this size, and in the last three months.
    size = codes(x.product, [s or "" for s in x.sizes])
    seen = Log(x.past(size), x.settled_at).before(size, x.at)
    rate = out["product_rate"]
    out["size_lines"] = np.where([s is None for s in x.sizes], np.nan, seen.count)
    out["size_rate"] = np.where([s is None for s in x.sizes], np.nan, (seen.sum(x.came_back) + UNITS * rate) / (seen.count + UNITS))
    recent = Log(x.past(x.product), x.settled_at).before(x.product, x.at, days=120)
    out["recent_product_rate"] = (recent.sum(x.came_back) + UNITS * rate) / (recent.count + UNITS)
    everyone = Log(np.zeros(x.m, np.int64), x.settled_at).before(np.zeros(x.n, np.int64), x.at, days=365)
    out["shop_rate"] = (everyone.sum(x.came_back) + 15) / (everyone.count + 100)
    return out


class _Shelves:
    """Figures for all products as of a month."""

    def __init__(self, store: Store, x: _Lines) -> None:
        self.store, self.x = store, x
        self.sub, self.cat = codes([p["category"] for p in x.products], [p["subcategory"] for p in x.products]), codes([p["category"] for p in x.products])
        self.before = np.array([x.place.get(p["predecessor_sku"], -1) for p in x.products])
        self.listed = np.array([month_number(p["listed_on"]) for p in x.products])
        self.price = np.array([p["price"] for p in x.products], dtype=float)
        self.generations = self._by_generation()

    def _by_generation(self) -> list[Array]:
        """First versions, then their successors, and so on."""
        depth = np.zeros(len(self.before), int)
        for i in range(len(depth)):
            j = i
            while self.before[j] >= 0:
                depth[i], j = depth[i] + 1, self.before[j]
        return [np.flatnonzero(depth == d) for d in range(depth.max(initial=0) + 1)]

    def on(self, today: int) -> dict[str, Array]:
        known = track_records(self.store, month_name(today))
        records = [known[s] for s in self.x.skus]
        sold, back = (np.array([r.rated[i] for r in records], dtype=float) for i in (0, 1))
        latest = np.array([r.latest or r.rated for r in records], dtype=float)
        reasons = np.array([[r.reasons[k] for k in RETURN_REASONS] for r in records], dtype=float)
        total = lambda values, group: np.bincount(group, values)[group]  # noqa: E731
        shop = (back.sum() + 15) / (sold.sum() + 100)
        category = (total(back, self.cat) + 100 * shop) / (total(sold, self.cat) + 100)
        subcategory = (total(back, self.sub) + 50 * category) / (total(sold, self.sub) + 50)
        rate = subcategory.copy()
        for products in self.generations:  # an earlier version comes before the later ones that start from it
            prior = np.where(self.before[products] >= 0, rate[self.before[products]], subcategory[products])
            rate[products] = (back[products] + UNITS * prior) / (sold[products] + UNITS)
        by_shelf = np.array([total(column, self.sub) for column in reasons.T]).T
        usual = (by_shelf + 1) / (by_shelf + 1).sum(axis=1, keepdims=True)
        share = (reasons + 5 * usual) / (reasons.sum(axis=1, keepdims=True) + 5)
        on_sale = self.listed <= today
        rank = pd.Series(np.where(on_sale, rate, np.nan)).groupby(self.sub).rank(pct=True).to_numpy()
        price = pd.Series(np.where(on_sale, self.price, np.nan)).groupby(self.sub).transform("median").fillna(pd.Series(self.price)).to_numpy()
        old = self.before
        return {
            "product_rate": rate, "product_logit": np.log(rate / (1 - rate)), "raw_product_rate": divide(back, sold), "product_units": np.array([r.units for r in records], dtype=float),
            "product_units_rated": sold, "product_returns": back, "latest_rate": (latest[:, 1] + UNITS * rate) / (latest[:, 0] + UNITS),
            "latest_minus_product": (latest[:, 1] + UNITS * rate) / (latest[:, 0] + UNITS) - rate,
            "category_rate": category, "subcategory_rate": subcategory, "product_over_subcategory": np.log(rate / subcategory), "rank_on_shelf": rank,
            "shelf_price": price, "shelf_size": total(on_sale.astype(float), self.sub), "has_predecessor": old >= 0,
            "predecessor_rate": np.where(old >= 0, rate[old], np.nan), "predecessor_units": np.where(old >= 0, sold[old], np.nan),
            **{f"product_rate_{k}": share[:, i] * rate for i, k in enumerate(RETURN_REASONS)},
            "too_small_minus_large": share[:, 0] - share[:, 1],
        }  # fmt: skip


def _customer(store: Store, x: _Lines) -> dict[str, Array]:
    """What the customer had bought, kept and sent back. `excess` compares returns with what the records of the products led to expect."""
    out: dict[str, Array] = {}
    back, lines = x.came_back.astype(float), Log(x.past(x.customer), x.placed)
    mine, settled = lines.before(x.customer, x.at), Log(x.past(x.customer), x.settled_at).before(x.customer, x.at)
    returns = Log(x.past(x.customer), x.returned_at).before(x.customer, x.at)
    habit = np.log((settled.sum(back) + LINES * 0.15) / (settled.sum(x.expected) + LINES * 0.15))
    out |= {"items": mine.count, "items_settled": settled.count, "returns": returns.count, "return_share": divide(settled.sum(back), settled.count),
            "customer_rate": (settled.sum(back) + LINES * _shop_rate(x)) / (settled.count + LINES), "excess": habit}  # fmt: skip

    first_of_order = np.r_[True, x.order_id[1:] != x.order_id[:-1]] if x.m else np.zeros(0, bool)
    first_line = np.where(first_of_order, x.placed, NEVER)
    orders = Log(x.past(x.customer), first_line)
    so_far = orders.before(x.customer, x.at)
    out |= {"orders": so_far.count, "days_since_order": so_far.days_since(), "days_since_return": returns.days_since(), "new_customer": so_far.count == 0,
            "usual_basket": divide(mine.count, so_far.count)}  # fmt: skip
    for days in (30, 90, 365):
        out[f"orders_{days}d"] = orders.before(x.customer, x.at, days).count
        out[f"items_{days}d"] = lines.before(x.customer, x.at, days).count
        out[f"returns_{days}d"] = Log(x.past(x.customer), x.returned_at).before(x.customer, x.at, days).count
    opened = np.array([asked_at([c["account_opened"][:10]])[0] for c in store.customers.values()])[_positions(store.customers, x.customer_ids)]
    out["account_days"] = (x.at - opened) / DAY
    out["days_as_buyer"] = (x.at - so_far.first()) / DAY
    out["orders_per_year"] = so_far.count / np.maximum(out["account_days"], 30) * 365
    out["pace"] = np.log((out["orders_90d"] + 0.5) / (out["orders_per_year"] * 90 / 365 + 0.5))
    out["gap_over_usual"] = np.log((out["days_since_order"] + 1) * (out["orders_per_year"] + 0.5) / 365)

    price, bought = np.log(x.price), x.past(np.log(x.price))
    usual, squares = mine.mean(bought), mine.mean(bought**2)
    out |= {"usual_price": usual, "price_over_usual": price - usual, "price_z": (price - usual) / np.sqrt(np.maximum(squares - usual**2, 0) + 0.25),
            "highest_price": mine.last(_highest_so_far(x.past(x.customer), bought)), "usual_discount": mine.mean(x.past(x.discount)),
            "gift_share": mine.mean(x.past(x.gift)), "elsewhere_share": mine.mean(x.past(x.elsewhere)), "usual_qty": mine.mean(x.past(x.qty)),
            "price_of_returned": returns.mean(bought), "usual_expected": settled.mean(x.expected)}  # fmt: skip
    out["price_over_highest"] = price - out["highest_price"]
    out["discount_over_usual"] = x.discount - out["usual_discount"]
    out["price_over_returned"] = price - out["price_of_returned"]

    # The same questions for the part of the history that is like this order.
    alike = {
        "category": x.category, "subcategory": x.subcategory, "brand": x.brand, "family": x.family, "department": codes([p["attributes"].get("department") or "" for p in x.products])[x.product],
        "price_band": np.digitize(x.price, (15, 30, 60, 120, 250)), "gift": x.gift.astype(int), "discounted": (x.discount > 0).astype(int), "sized": np.array([s is not None for s in x.sizes], int),
    }  # fmt: skip
    for name, kind in alike.items():
        group = codes(x.customer, kind)
        seen = Log(x.past(group), x.settled_at).before(group, x.at)
        ever = Log(x.past(group), x.placed).before(group, x.at)
        out |= {f"{name}_items": ever.count, f"{name}_returns": seen.sum(back), f"{name}_return_share": divide(seen.sum(back), seen.count),
                f"{name}_excess": np.log((seen.sum(back) + LINES * 0.15 * np.exp(habit)) / (seen.sum(x.expected) + LINES * 0.15))}  # fmt: skip
        if name in ("category", "subcategory", "brand", "family"):
            out[f"{name}_days_since"] = ever.days_since()
            out[f"{name}_share"] = divide(ever.count, mine.count)
            out[f"new_{name}"] = ever.count == 0
        if name in ("category", "subcategory"):
            out[f"price_over_usual_{name}"] = price - ever.mean(bought)
    first_kind = np.where(_first_time(codes(x.past(x.customer), x.past(x.subcategory))), x.placed, NEVER)
    out["different_subcategories"] = Log(x.past(x.customer), first_kind).before(x.customer, x.at).count

    # The very same product, and the habit of ordering one product in two sizes.
    group = codes(x.customer, x.product)
    ever, seen = Log(x.past(group), x.placed).before(group, x.at), Log(x.past(group), x.settled_at).before(group, x.at)
    out |= {"same_product_items": ever.count, "same_product_returns": seen.sum(back), "same_product_days_since": ever.days_since(), "owns_product": ever.count > seen.sum(back)}
    twice = _in_two_sizes(x)
    out |= {"two_sizes_items": mine.sum(twice), "two_sizes_share": divide(mine.sum(twice), mine.count)}
    out |= {"last_settled_came_back": settled.last(back), "last_three_came_back": _last_three(settled, back)}
    return out


def _shop_rate(x: _Lines) -> Array:
    """The shop's usual rate, to steady small counts."""
    everyone = Log(np.zeros(x.m, np.int64), x.settled_at).before(np.zeros(x.n, np.int64), x.at)
    return (everyone.sum(x.came_back) + 15) / (everyone.count + 100)


def _positions(records: dict[str, Any], ids: Array) -> Array:
    place = {k: i for i, k in enumerate(records)}
    return np.array([place[i] for i in ids], dtype=np.int64)


def _highest_so_far(group: Array, values: Array) -> Array:
    """Rows are in order of time."""
    return pd.Series(values).groupby(group).cummax().to_numpy()


def _first_time(group: Array) -> Array:
    return ~pd.Series(group).duplicated().to_numpy()


def _in_two_sizes(x: _Lines) -> Array:
    frame = pd.DataFrame({"group": codes(x.order_id, x.past(x.product)), "size": codes([s or "" for s in x.sizes[: x.m]])})
    return (frame.groupby("group")["size"].transform("nunique") > 1).to_numpy(float)


def _last_three(seen: Seen, values: Array) -> Array:
    return Seen(seen.log, np.maximum(seen.low, seen.high - 3), seen.high, seen.at).mean(values)


def _reasons(store: Store, x: _Lines) -> dict[str, Array]:
    """Reason codes and other marks of earlier cases, overall and for this kind of product."""
    out: dict[str, Array] = {}
    is_reason = np.array([x.reason == i for i in range(len(RETURN_REASONS))], dtype=float).T
    for name, group in (("", x.customer), ("category_", codes(x.customer, x.category)), ("subcategory_", codes(x.customer, x.subcategory)), ("family_", codes(x.customer, x.family))):
        seen = Log(x.past(group), x.reason_at).before(group, x.at)
        counts = seen.sum(is_reason)
        out |= {f"{name}reason_{k}": counts[:, i] for i, k in enumerate(RETURN_REASONS)}
        if name != "family_":
            out |= {f"{name}reason_share_{k}": divide(counts[:, i], seen.count) for i, k in enumerate(RETURN_REASONS[:5])}
    decided = Log(x.past(x.customer), x.reason_at).before(x.customer, x.at)
    out["last_reason"] = decided.last(x.reason + 1, 0)  # in codes of this kind 0 is "none so far"
    out["last_return_same_category"] = _same_as_last(decided, x.category, x)
    out["last_return_same_subcategory"] = _same_as_last(decided, x.subcategory, x)
    opened, refused, lapsed = (Log(x.past(x.customer), at).before(x.customer, x.at) for at in (x.opened_at, x.refused_at, x.lapsed_at))
    back = Log(x.past(x.customer), x.returned_at).before(x.customer, x.at)
    out |= {"cases": opened.count, "cases_open": opened.count - refused.count - lapsed.count - back.count, "days_since_case": opened.days_since()}
    out |= {f"via_{k}": opened.sum(x.via == k) for k in ("form", *CHANNELS)}
    out["form_share"] = divide(out["via_form"], opened.count)
    out |= {f"outcome_{k}": back.sum(x.outcome == k) for k in ("replaced", "store_credit")}
    waited = np.where(x.returned_at < NEVER, (np.minimum(x.opened_at, x.returned_at) - x.placed) / DAY, 0)
    out["days_until_asked"] = back.mean(waited)
    return out


def _refusals(store: Store, x: _Lines) -> dict[str, Array]:
    """Requests that ended without a return, for the customer and for this kind of product: turned down by the shop, or approved and never sent. The tables
    count such a line as kept, though the customer did not want it. So there is an unhappy rate beside the return rate, with both counted like returns."""
    out: dict[str, Array] = {}
    is_reason = np.array([x.reason == i for i in range(len(RETURN_REASONS))], dtype=float).T
    rate, few = _shop_rate(x), 0.15 * LINES
    for name, kind in (("", np.zeros(x.n, int)), ("category_", x.category), ("subcategory_", x.subcategory), ("brand_", x.brand), ("family_", x.family)):
        group = codes(x.customer, kind)
        seen = lambda at: Log(x.past(group), at).before(group, x.at)  # noqa: B023, E731
        unhappy, cases, settled = seen(x.unhappy_at), seen(x.opened_at), seen(x.settled_at)
        rate = (unhappy.count + LINES * rate) / (settled.count + LINES)  # each kind of product starts from the customer's own rate
        out |= {f"{name}unhappy": unhappy.count, f"{name}unhappy_rate": rate, f"{name}unhappy_excess": np.log((unhappy.count + few) / (settled.sum(x.expected) + few))}
        for end, at in (("refused", x.refused_at), ("not_sent", x.lapsed_at)):
            ended = seen(at)
            out |= {f"{name}{end}": ended.count, f"{name}{end}_share": divide(ended.count, cases.count), f"{name}days_since_{end}": ended.days_since()}
            if name in ("", "category_"):
                counts = ended.sum(is_reason)
                out |= {f"{name}{end}_reason_{k}": counts[:, i] for i, k in enumerate(RETURN_REASONS)}
            if not name:
                out[f"{end}_365d"] = Log(x.past(group), at).before(group, x.at, 365).count
                out[f"last_{end}_same_category"], out[f"last_case_{end}"] = _same_as_last(ended, x.category, x), cases.last(x.opened_at) == ended.last(x.opened_at)
                out[f"orders_since_{end}"] = _orders_since(ended, x)
    return out


def _orders_since(event: Seen, x: _Lines) -> Array:
    """Lines ordered since the latest such event: did they come back to the shop after it?"""
    there = event.high > event.low
    out = np.full(x.n, np.nan)
    days = event.days_since()
    since = Log(x.past(x.customer), x.placed)
    earlier = since.before(x.customer, np.where(there, x.at - np.nan_to_num(days * DAY).astype(np.int64), x.at)).count
    out[there] = (since.before(x.customer, x.at).count - earlier)[there]
    return out


def _same_as_last(seen: Seen, kind: Array, x: _Lines) -> Array:
    last = seen.last(x.past(kind))
    return np.where(np.isnan(last), np.nan, last == kind)


def _sizes(store: Store, x: _Lines) -> dict[str, Array]:
    """The size ordered against the sizes offered and those that this customer kept and sent back. Sizes are compared as in the requests."""
    sized = np.array([s is not None for s in x.sizes])
    scale = [_size_scale(x.products[p], s) if s is not None else "" for p, s in zip(x.product, x.sizes)]
    department = [x.products[p]["attributes"].get("department") or "unisex" for p in x.product]
    worth = np.array([_size_number(s) for s in x.sizes])
    names = sorted(set(department))
    # A size counts for every department whose sizes it can be compared with: unisex for men's and women's.
    where = [(e, a) for e in names for a in names if _comparable(e, a)]
    rows = np.concatenate([np.flatnonzero(sized[: x.m] & (np.array(department[: x.m]) == e)) for e, _ in where] or [np.zeros(0, int)]).astype(int)
    towards = np.concatenate([np.full(int((sized[: x.m] & (np.array(department[: x.m]) == e)).sum()), a) for e, a in where] or [np.zeros(0, "U1")])
    scales, sizes = np.array(scale), np.array([s or "" for s in x.sizes])
    every = codes(np.r_[x.customer_ids[rows], x.customer_ids], np.r_[scales[rows], scales], np.r_[towards, np.array(department)])
    exact = codes(every, np.r_[sizes[rows], sizes])
    split = len(rows)
    settled = Log(every[:split], x.settled_at[rows]).before(every[split:], x.at)
    same = Log(exact[:split], x.settled_at[rows]).before(exact[split:], x.at)
    back = x.came_back[rows].astype(float)
    reasons = Log(every[:split], x.reason_at[rows]).before(every[split:], x.at)
    own = worth[rows]
    there, kept = np.isfinite(own), 1 - back
    usual = divide(settled.sum(np.where(there, own * kept, 0)), settled.sum(there * kept))
    same_reasons = Log(exact[:split], x.reason_at[rows]).before(exact[split:], x.at)
    small, large = (x.reason[rows] == RETURN_REASONS.index(k) for k in ("too_small", "too_large"))
    out = {
        "sizes_kept": settled.sum(kept), "sizes_returned": settled.sum(back), "same_size_kept": same.sum(kept), "same_size_returned": same.sum(back),
        "size_never_kept": (settled.sum(kept) > 0) & (same.sum(kept) == 0), "size_minus_usual": worth - usual, "size_off_usual": np.abs(worth - usual),
        "size_minus_last": worth - settled.last(own), "too_small_before": reasons.sum(small), "too_large_before": reasons.sum(large),
        "same_size_too_small": same_reasons.sum(small), "same_size_too_large": same_reasons.sum(large),
        "small_minus_large_before": reasons.sum(small.astype(float) - large),
    }  # fmt: skip
    out = {k: np.where(sized, v, np.nan) for k, v in out.items()}
    offered = [[str(s) for s in x.products[p]["attributes"].get("sizes") or []] for p in x.product]
    place = np.array([o.index(s) / max(1, len(o) - 1) if s in o else np.nan for o, s in zip(offered, x.sizes)])
    return out | {"sized": sized, "size": worth, "size_place": place, "size_at_edge": np.where(np.isnan(place), np.nan, (place == 0) | (place == 1)), "sizes_offered": [len(o) for o in offered]}


def _comparable(a: str, b: str) -> bool:
    return _same_size_system({"title": "", "attributes": {"department": a}}, "1", {"title": "", "attributes": {"department": b}}, "1")


def _size_number(size: str | None) -> float:
    if size is None:
        return np.nan
    try:
        return float(LETTERS.get(size.upper(), size))
    except ValueError:
        return np.nan


def _contacts(store: Store, x: _Lines) -> dict[str, Array]:
    """Everything about the customer's contacts but words and pictures. A contact counts from its first message, its outcome from its end."""
    talks = list(store.conversations.values())
    place = {c: i for c, i in zip(x.customer_ids, x.customer)}
    talks = [t for t in talks if t["customer_id"] in place]  # the others have no order
    who = np.array([place[t["customer_id"]] for t in talks], dtype=np.int64)
    product = np.array([x.place[store.base_sku(t["sku"])] for t in talks], dtype=np.int64)
    began = happened_at([t["messages"][0]["at"] for t in talks])
    ended = np.maximum(began, happened_at([t["ended_at"] for t in talks]))
    channel, topic, result = (np.array([names.index(t[k]) for t in talks], dtype=np.int64) for names, k in
                              ((CHANNELS, "channel"), (TOPIC_CODES, "topic_code"), (CASE_STATES, "outcome")))  # fmt: skip
    log = Log(who, began)
    seen, over = log.before(x.customer, x.at), Log(who, ended).before(x.customer, x.at)
    out = {"contacts": seen.count, "days_since_contact": seen.days_since(), "last_channel": seen.last(channel + 1, 0), "last_topic": seen.last(topic + 1, 0)}
    out["last_outcome"] = np.where(seen.last(ended, 0) < x.at, seen.last(result + 1, 0), 0)  # 0 also while it is going on
    out |= {f"contacts_{k}": seen.sum(channel == i) for i, k in enumerate(CHANNELS)}
    out |= {f"contacts_{k}": seen.sum(topic == i) for i, k in enumerate(TOPIC_CODES)}
    out |= {f"contact_ended_{k}": over.sum(result == i) for i, k in enumerate(CASE_STATES)}
    for days in (90, 365):
        out[f"contacts_{days}d"] = log.before(x.customer, x.at, days).count
    out["contacts_per_order"] = divide(seen.count, Log(x.past(x.customer), x.placed).before(x.customer, x.at).count)
    out["usual_contact_hours"] = over.mean((ended - began) / 3600)

    message = [(w, m["at"], m["from"] == "customer", len(m["photos"])) for w, t in zip(who, talks) for m in t["messages"]]
    speaker = np.array([m[0] for m in message], dtype=np.int64)
    said = Log(speaker, happened_at([m[1] for m in message])).before(x.customer, x.at)
    out |= {"messages": said.count, "customer_messages": said.sum(np.array([m[2] for m in message], dtype=float)), "photos_sent": said.sum(np.array([m[3] for m in message], dtype=float))}
    out["messages_per_contact"] = divide(said.count, seen.count)

    of_product = {"category": codes([p["category"] for p in x.products]), "subcategory": codes([p["category"] for p in x.products], [p["subcategory"] for p in x.products]),
                  "family": codes([x._first_version(store, p) for p in x.products])}  # fmt: skip
    for name, kind in of_product.items():
        group = x.customer * len(x.products) + kind[x.product]
        about = Log(who * len(x.products) + kind[product], began).before(group, x.at)
        out |= {f"contacts_{name}": about.count, f"days_since_contact_{name}": about.days_since()}
        out |= {f"contacts_{name}_{k}": about.sum(topic == TOPIC_CODES.index(k)) for k in ("return", "advice")}
    return out


def _listing(store: Store, x: _Lines) -> dict[str, Array]:
    """What the listing says, and how this customer has fared with products whose listings say the same."""
    says = {f"says_{k}": v for k, v in listing.terms(x.products).items()} | {f"field_{k}": v for k, v in listing.fields(x.products).items()}
    out = {k: v[x.product] for k, v in says.items()} | {f"amount_{k}": v[x.product] for k, v in listing.amounts(x.products).items()}
    where = listing.places(x.products).astype(float)
    out |= {f"listing_place_{i + 1}": where[x.product, i] for i in range(listing.SHOWN)}

    back = x.came_back.astype(float)
    settled = Log(x.past(x.customer), x.settled_at).before(x.customer, x.at)
    bought, asked = where[x.past(x.product)], where[x.product]
    toward = lambda weight: np.einsum("ij,ij->i", settled.sum(bought * weight[:, None]), asked)  # noqa: E731
    near = toward(np.ones(x.m))
    out |= {"alike_bought": divide(near, settled.count), "alike_returned": divide(toward(back), settled.sum(back)), "alike_kept": divide(toward(1 - back), settled.sum(1 - back)),
            "alike_excess": toward(back - x.expected), "alike_excess_share": toward(back - x.expected) / (np.maximum(near, 0) + 2)}  # fmt: skip

    wanted = Log(x.past(x.customer), x.unhappy_at).before(x.customer, x.at)  # sent back, refused or never sent
    out["alike_unhappy"] = divide(np.einsum("ij,ij->i", wanted.sum(bought), asked), wanted.count)

    # For every common word and field value in this listing: returns above expectation among the customer's purchases with the same one.
    flags = np.stack([*says.values()], axis=1)
    row, flag = np.nonzero(flags[x.product])
    group = x.customer[row] * flags.shape[1] + flag
    past = row < x.m
    seen = Log(group[past], x.settled_at[row[past]]).before(group, x.at[row])
    came, awaited = seen.sum(back[row[past]]), seen.sum(x.expected[row[past]])
    excess = np.log((came + 0.5) / (awaited + 0.5))
    unhappy = Log(group[past], x.unhappy_at[row[past]]).before(group, x.at[row]).count
    by_row = pd.DataFrame({"row": row, "excess": excess, "came": came, "surplus": came - awaited, "unhappy": unhappy - awaited}).groupby("row").agg(
        {"excess": ["max", "min", "mean"], "came": "max", "surplus": ["max", "sum"], "unhappy": ["max", "sum"]})  # fmt: skip
    for how, name in (("excess", "max"), ("excess", "min"), ("excess", "mean"), ("came", "max"), ("surplus", "max"), ("surplus", "sum"), ("unhappy", "max"), ("unhappy", "sum")):
        column = np.zeros(x.n)
        column[by_row.index] = by_row[how, name]
        out[f"same_words_{how}_{name}"] = column
    return out
