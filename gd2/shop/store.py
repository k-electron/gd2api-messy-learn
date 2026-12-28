"""The shop's own records: loading them, and what the shop knew at a given moment.

Reads one store directory (`data/store/`) and nothing else. Requests and trained models are built from here, so
everything they may know about a moment comes from the as-of functions: `known_sales`, `known_talks`, `track_record`.
`Store` itself holds the future too.

Stamps are shop time without a zone: `2026-10-03`, `2026-10-03T09:30` or `2026-10-03T09:30:00`.
"""

from __future__ import annotations

import gc
import gzip
import json
import re
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass, field
from datetime import date, datetime
from functools import cache, cached_property
from pathlib import Path
from typing import Any

from ..schema import DATA_DIR

STORE_DIR = DATA_DIR / "store"

CHANNELS = ("email", "chat", "phone")
TOPIC_CODES = ("return", "advice", "delivery", "exchange")
RETURN_REASONS = ("too_small", "too_large", "defective", "not_as_described", "changed_mind", "arrived_late", "no_reason_given")
RETURN_OUTCOMES = ("refunded", "replaced", "store_credit", "refused", "not_sent")
CASE_STATES = ("opened", "info_asked", "photo_asked", "approved", "refused", "escalated", "replaced", "refunded", "closed")

CHECKOUT_LINE = "sku size qty unit_price discount_pct"
FIELDS = {
    "products": "sku title brand category subcategory price listed_on attributes details",
    "product_months": "sku month units_sold units_returned reasons returned_by_month",
    "customers": "customer_id account_opened region marketing_opt_in",
    "orders": "order_id customer_id ordered_at gift_option ship_to lines",
    "returns": "order_id line_id opened_at returned_at reason via outcome closed_at",
    "conversations": "conversation_id customer_id agent_id channel topic_code started_at ended_at order_id line_id sku outcome messages",
    "agents": "agent_id first_name team",
    "checkouts": "checkout_id customer_id as_of gift_option ship_to line",
    "past": "order_id line_id",
}
OPTIONAL = {"products": "predecessor_sku discontinued_on"}  # left out means null
LINE = "line_id " + CHECKOUT_LINE
MESSAGE = "at from text photos"

# Returns arrive within 30 days, so by the end of the month after the sale nearly all are in. A sale
# on 31 January can still come back on 1 March, hence 2 months for the last possible return.
MONTHS_TO_RATE = 1
MONTHS_TO_LAST_RETURN = 2

Record = dict[str, Any]
LineKey = tuple[str, str]  # (order_id, line_id)


@dataclass(frozen=True, eq=False)
class Store:
    products: dict[str, Record]
    customers: dict[str, Record]
    orders: dict[str, Record]  # oldest first
    returns: dict[LineKey, Record]
    conversations: dict[str, Record]  # oldest first
    agents: dict[str, Record]
    checkouts: dict[str, Record]
    past: list[LineKey]
    product_months: list[Record]
    photo_dir: Path | None

    @cached_property
    def lines(self) -> dict[LineKey, tuple[Record, Record]]:
        """(order, line) by key, oldest first."""
        return {(o["order_id"], x["line_id"]): (o, x) for o in self.orders.values() for x in o["lines"]}

    @cached_property
    def sales(self) -> dict[str, list[_Line]]:
        """Every order line per customer, oldest first. The future is in here: use `known_sales`."""
        decided = self._decided
        out: dict[str, list[_Line]] = {c: [] for c in self.customers}
        for key, (o, line) in self.lines.items():
            out[o["customer_id"]].append(
                _Line(o, line, self.products[self.base_sku(line["sku"])], self.returns.get(key), decided.get(key)))
        return out

    @cached_property
    def _decided(self) -> dict[LineKey, str]:
        """When the shop had made up its mind about each return: at the end of the conversation, or at once on the form."""
        ends: dict[LineKey, str] = {}
        for c in self.conversations.values():
            key = (c["order_id"], c["line_id"])
            case = self.returns.get(key)
            if case and case["via"] != "form" and c["topic_code"] in ("return", "exchange") and c["ended_at"] >= case["opened_at"]:
                ends[key] = min(ends.get(key, c["ended_at"]), c["ended_at"])
        return {key: ends.get(key, case["opened_at"]) for key, case in self.returns.items()}

    @cached_property
    def talks(self) -> dict[str, list[Record]]:
        """Every conversation per customer, oldest first. The future is in here: use `known_talks`."""
        out: dict[str, list[Record]] = {c: [] for c in self.customers}
        for c in self.conversations.values():
            out[c["customer_id"]].append(c)
        return out

    @cached_property
    def months(self) -> dict[str, list[_Month]]:
        return _months_by_product(self)

    @cached_property
    def first_month(self) -> str:
        """The first month with any sales on record."""
        first_order = [o["ordered_at"][:7] for o in self.orders.values()][:1]
        return min([r["month"] for r in self.product_months] + first_order, default="")

    @cached_property
    def track_records(self) -> dict[int, dict[str, TrackRecord]]:
        """Filled by `track_records`, once per month."""
        return {}

    @cached_property
    def shelves(self) -> dict[str, list[Record]]:
        """Products by category."""
        out: dict[str, list[Record]] = {}
        for p in self.products.values():
            out.setdefault(p["category"], []).append(p)
        return out

    def base_sku(self, sku: str) -> str:
        return _base_sku(sku, self.products)

    def product(self, sku: str) -> Record:
        """The product, given its SKU or that of a variant such as a size."""
        return self.products[self.base_sku(sku)]

    def photo(self, photo_id: str) -> Path:
        if self.photo_dir is None:
            raise ValueError("this store was made without photos")
        return self.photo_dir / f"{photo_id}.jpg"


@dataclass(frozen=True)
class _Line:
    order: Record
    line: Record
    product: Record
    case: Record | None
    decided_at: str | None


# --- loading ------------------------------------------------------------------------------------


def load_store(path: Path = STORE_DIR, *, photos: bool = True) -> Store:
    """Read and check a store directory. Raises ValueError on anything the spec does not list.

    `photos=False` is for a store whose photos are not rendered yet. It serves the trained models, but not requests with photos.
    """
    path = Path(path)
    if strangers := {p.name for p in path.iterdir() if p.name[0] != "."} - _FILE_NAMES:
        raise ValueError(f"{path}: unknown files {sorted(strangers)}")
    files: set[str] | None = set() if photos else None
    if photos and (path / "photos").exists():
        files = {p.name for p in (path / "photos").iterdir() if p.name[0] != "."}
    collecting = gc.isenabled()
    gc.disable()  # millions of new objects and no garbage: collecting would double the time
    try:
        return make_store({name: _read(path, name) for name in FIELDS}, files, path / "photos" if photos else None)
    finally:
        if collecting:
            gc.enable()


_FILE_NAMES = {f"{name}{end}" for name in FIELDS for end in (".jsonl", ".jsonl.gz")} | {"photos"}


def _read(path: Path, name: str) -> list[Record]:
    plain, packed = path / f"{name}.jsonl", path / f"{name}.jsonl.gz"
    if plain.exists() == packed.exists():
        raise ValueError(f"{path}: needs either {plain.name} or {packed.name}")
    data = plain.read_bytes() if plain.exists() else gzip.decompress(packed.read_bytes())
    rows = []
    # Not splitlines(): a text may hold characters that it takes for line ends.
    for number, line in enumerate(data.decode("utf-8").split("\n"), 1):
        if line:
            try:
                rows.append(json.loads(line))
            except ValueError as e:
                raise ValueError(f"{name} line {number}: {e}") from None
    return rows


def make_store(tables: dict[str, list[Record]], photos: Iterable[str] | None = (), photo_dir: Path | None = None) -> Store:
    """Check the rows of all tables, by table name, and put them together. `photos`: the file names there are, or None to leave them unchecked."""
    for name, fields in FIELDS.items():
        want = frozenset(fields.split())
        may = want | frozenset(OPTIONAL.get(name, "").split())
        for number, record in enumerate(tables[name], 1):
            if not isinstance(record, dict) or record.keys() != want:
                _check_fields(f"{name} row {number}", record, want, may)
    products = _index("products", [dict.fromkeys(OPTIONAL["products"].split()) | p for p in tables["products"]], "sku")
    customers = _index("customers", tables["customers"], "customer_id")
    agents = _index("agents", tables["agents"], "agent_id")
    orders = _index("orders", tables["orders"], "order_id")
    conversations = _index("conversations", tables["conversations"], "conversation_id")
    checkouts = _index("checkouts", tables["checkouts"], "checkout_id")

    for p in products.values():
        _check_product(p, products)
    for c in customers.values():
        _stamp(f"customer {c['customer_id']}", c["account_opened"])
    for o in orders.values():
        _check_order(o, customers, products)
    for c in checkouts.values():
        where = f"checkout {c['checkout_id']}"
        _check_purchase(where, c, c["as_of"], customers)
        _check_line(where, c["line"], _CHECKOUT_LINE, c["as_of"], products)
    lines = {(o["order_id"], x["line_id"]): x for o in orders.values() for x in o["lines"]}
    returns = _check_returns(tables["returns"], orders, lines)
    _check_conversations(conversations.values(), customers, agents, orders, lines, products, None if photos is None else set(photos))
    past = [(r["order_id"], r["line_id"]) for r in tables["past"]]
    if missing := [key for key in past if key not in lines]:
        raise ValueError(f"past {missing[0]}: no such order line")
    if len(set(past)) < len(past):
        raise ValueError("past: a line is listed twice")
    _check_months(tables["product_months"], products)

    by_time = lambda rows, at, key: {r[key]: r for r in sorted(rows, key=lambda r: (r[at], r[key]))}  # noqa: E731
    return Store(products, customers, by_time(orders.values(), "ordered_at", "order_id"), returns,
                 by_time(conversations.values(), "started_at", "conversation_id"), agents, checkouts, past,
                 tables["product_months"], photo_dir)  # fmt: skip


_CHECKOUT_LINE, _LINE, _MESSAGE = (frozenset(f.split()) for f in (CHECKOUT_LINE, LINE, MESSAGE))


def _check_fields(where: str, record: Any, want: frozenset[str], may: frozenset[str] | None = None) -> None:
    got = record.keys() if isinstance(record, dict) else set()
    if got - (may or want) or want - got:
        raise ValueError(f"{where}: unknown fields {sorted(got - (may or want))}, missing fields {sorted(want - got)}")


def _index(where: str, records: Iterable[Record], key: str) -> dict[str, Record]:
    out: dict[str, Record] = {}
    for r in records:
        if r[key] in out:
            raise ValueError(f"{where}: duplicate {key} {r[key]!r}")
        if not isinstance(r[key], str) or not r[key]:
            raise ValueError(f"{where}: bad {key} {r[key]!r}")
        out[r[key]] = r
    return out


def _one_of(where: str, record: Record, key: str, allowed: Iterable[Any]) -> None:
    if record[key] not in allowed:
        raise ValueError(f"{where}: unknown {key} {record[key]!r}")


def _stamp(where: str, stamp: Any) -> str:
    """Stamps in these forms can be compared as text."""
    try:
        datetime.fromisoformat(stamp)
        if len(stamp) == 10 or (len(stamp) in (16, 19) and stamp[10] == "T" and stamp[-3] == ":"):
            return stamp
    except (TypeError, ValueError):
        pass
    raise ValueError(f"{where}: bad date or time {stamp!r}")


def _base_sku(sku: str, products: dict[str, Record]) -> str:
    """SPRT-RUNN-VELO-0142-39, a variant, belongs to the product SPRT-RUNN-VELO-0142."""
    if sku in products:
        return sku
    base = "-".join(str(sku).split("-")[:4])
    if base not in products:
        raise ValueError(f"unknown product {sku!r}")
    return base


def _check_product(p: Record, products: dict[str, Record]) -> None:
    where = f"product {p['sku']}"
    if not isinstance(p["attributes"], dict):
        raise ValueError(f"{where}: attributes must be an object")
    if not isinstance(p["details"], list) or not all(isinstance(d, str) and d for d in p["details"]):
        raise ValueError(f"{where}: details must be a list of texts")
    _stamp(where, p["listed_on"])
    if p["discontinued_on"] is not None:
        _stamp(where, p["discontinued_on"])
    seen, sku = set(), p["sku"]
    while sku is not None:
        if sku not in products:
            raise ValueError(f"{where}: unknown predecessor {sku!r}")
        if sku in seen:
            raise ValueError(f"{where}: predecessors form a loop")
        seen.add(sku)
        sku = products[sku]["predecessor_sku"]


def _check_purchase(where: str, record: Record, at: str, customers: dict[str, Record]) -> None:
    if record["customer_id"] not in customers:
        raise ValueError(f"{where}: unknown customer {record['customer_id']!r}")
    _one_of(where, record, "ship_to", ("home", "other"))
    if not isinstance(record["gift_option"], bool):
        raise ValueError(f"{where}: gift_option must be true or false")
    if _stamp(where, at)[:10] < customers[record["customer_id"]]["account_opened"][:10]:
        raise ValueError(f"{where}: older than the customer's account")


def _check_order(o: Record, customers: dict[str, Record], products: dict[str, Record]) -> None:
    where = f"order {o['order_id']}"
    _check_purchase(where, o, o["ordered_at"], customers)
    if not o["lines"]:
        raise ValueError(f"{where}: no lines")
    for line in o["lines"]:
        _check_line(where, line, _LINE, o["ordered_at"], products)
    if len({line["line_id"] for line in o["lines"]}) < len(o["lines"]):
        raise ValueError(f"{where}: duplicate line_id")


def _check_line(where: str, line: Any, fields: frozenset[str], at: str, products: dict[str, Record]) -> None:
    if not isinstance(line, dict) or line.keys() != fields:
        _check_fields(where, line, fields)
    try:
        product = products[_base_sku(line["sku"], products)]
    except ValueError as e:
        raise ValueError(f"{where}: {e}") from None
    if type(line["qty"]) is not int or line["qty"] < 1 or not line["unit_price"] >= 0 or not 0 <= line["discount_pct"] <= 100:
        raise ValueError(f"{where}: impossible quantity, price or discount")
    if at[:10] < product["listed_on"][:10]:
        raise ValueError(f"{where}: {line['sku']} was not on sale yet")


def _check_returns(rows: list[Record], orders: dict[str, Record], lines: dict[LineKey, Record]) -> dict[LineKey, Record]:
    returns: dict[LineKey, Record] = {}
    for r in rows:
        key = (r["order_id"], r["line_id"])
        where = f"return {key}"
        if key not in lines:
            raise ValueError(f"{where}: no such order line")
        if key in returns:
            raise ValueError(f"{where}: line returned twice")
        _one_of(where, r, "reason", RETURN_REASONS)
        _one_of(where, r, "via", ("form", *CHANNELS))
        _one_of(where, r, "outcome", RETURN_OUTCOMES)
        if (r["returned_at"] is None) != (r["outcome"] in ("refused", "not_sent")):
            raise ValueError(f"{where}: returned_at must be null for cases refused or not sent, and only for them")
        if (r["closed_at"] is None) != (r["outcome"] != "not_sent"):
            raise ValueError(f"{where}: closed_at must be set for cases not sent, and only for them")
        moments = [orders[key[0]]["ordered_at"], _stamp(where, r["opened_at"])]
        moments += [_stamp(where, r[k]) for k in ("returned_at", "closed_at") if r[k] is not None]
        if any(late[:10] < early[:10] for early, late in zip(moments, moments[1:])):
            raise ValueError(f"{where}: dated before its order, or over before it was opened")
        returns[key] = r
    return returns


def _check_conversations(rows: Iterable[Record], customers: dict[str, Record], agents: dict[str, Record], orders: dict[str, Record],
                         lines: dict[LineKey, Record], products: dict[str, Record], photos: set[str] | None) -> None:  # fmt: skip
    shown: set[str] = set()
    for c in rows:
        where = f"conversation {c['conversation_id']}"
        if c["customer_id"] not in customers:
            raise ValueError(f"{where}: unknown customer {c['customer_id']!r}")
        if c["agent_id"] not in agents:
            raise ValueError(f"{where}: unknown agent {c['agent_id']!r}")
        _one_of(where, c, "channel", CHANNELS)
        _one_of(where, c, "topic_code", TOPIC_CODES)
        _one_of(where, c, "outcome", CASE_STATES)
        try:
            sku = _base_sku(c["sku"], products)
        except ValueError as e:
            raise ValueError(f"{where}: {e}") from None
        key = (c["order_id"], c["line_id"])
        if key == (None, None):
            if c["topic_code"] != "advice":
                raise ValueError(f"{where}: only advice can do without an order")
        elif key not in lines or orders[key[0]]["customer_id"] != c["customer_id"]:
            raise ValueError(f"{where}: this customer has no order line {key}")
        elif _base_sku(lines[key]["sku"], products) != sku:
            raise ValueError(f"{where}: sku is not that of its order line")
        _check_messages(where, c, shown)
    if photos is not None and (wrong := {f"{p}.jpg" for p in shown} ^ photos):
        raise ValueError(f"photos: {len(wrong)} files missing or in no conversation, such as {min(wrong)}")


def _check_messages(where: str, c: Record, shown: set[str]) -> None:
    if not c["messages"]:
        raise ValueError(f"{where}: no messages")
    last = _stamp(where, c["started_at"])
    for m in c["messages"]:
        if not isinstance(m, dict) or m.keys() != _MESSAGE:
            _check_fields(where, m, _MESSAGE)
        if m["from"] not in ("customer", "agent"):
            _one_of(where, m, "from", ())
        if not isinstance(m["text"], str) or not isinstance(m["photos"], list) or not (m["text"].strip() or m["photos"]):
            raise ValueError(f"{where}: a message needs a text or a photo")
        if _stamp(where, m["at"]) < last:
            raise ValueError(f"{where}: messages out of order")
        last = m["at"]
        for photo in m["photos"]:
            if not re.fullmatch(r"[A-Za-z0-9_-]+", photo) or photo in shown:
                raise ValueError(f"{where}: bad or repeated photo {photo!r}")
            shown.add(photo)
    if _stamp(where, c["ended_at"]) < last:
        raise ValueError(f"{where}: ends before its last message")


def _check_months(rows: list[Record], products: dict[str, Record]) -> None:
    seen = set()
    for r in rows:
        where = f"product month {r['sku']} {r['month']}"
        if not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", str(r["month"])):
            raise ValueError(f"{where}: bad month")
        sold = month_number(r["month"])
        if r["sku"] not in products:
            raise ValueError(f"{where}: unknown product")
        if (r["sku"], sold) in seen:
            raise ValueError(f"{where}: listed twice")
        seen.add((r["sku"], sold))
        if not r["reasons"].keys() <= set(RETURN_REASONS):
            raise ValueError(f"{where}: unknown reason in {sorted(r['reasons'])}")
        if not sum(r["reasons"].values()) == sum(r["returned_by_month"].values()) == r["units_returned"]:
            raise ValueError(f"{where}: reasons, returned_by_month and units_returned disagree")
        if not 0 <= r["units_returned"] <= r["units_sold"]:
            raise ValueError(f"{where}: more units returned than sold")
        if any(not 0 <= month_number(m) - sold <= MONTHS_TO_LAST_RETURN for m in r["returned_by_month"]):
            raise ValueError(f"{where}: returns outside the return window")


def check_photos(store: Store) -> None:
    """Every photo is a JPEG that carries nothing but the picture. Opens each file, so it is not part of loading."""
    from PIL import Image

    for c in store.conversations.values():
        for photo_id in (p for m in c["messages"] for p in m["photos"]):
            with Image.open(store.photo(photo_id)) as image:
                extra = set(image.info) - {"jfif", "jfif_version", "jfif_unit", "jfif_density", "dpi", "progressive", "progression"}
                if image.format != "JPEG" or extra:
                    raise ValueError(f"photo {photo_id}: {image.format}, with metadata {sorted(extra)}")


# --- what the shop knew at a given moment ---------------------------------------------------------


def before(event: str, as_of: str) -> bool:
    """Whether the shop knew of an event at `as_of`. Never at the same moment, and for an event with a date only, not on that day."""
    return _moment(event, "T24") < _moment(as_of, "")


def _moment(stamp: str, end: str) -> str:
    return stamp + end if len(stamp) == 10 else stamp if len(stamp) == 19 else stamp + ":00"


@dataclass(frozen=True)
class Case:
    """A request to send something back, as known at some moment."""

    opened_at: str
    via: str
    status: str  # "open" | "returned" | "refused" | "not_sent": approved, but the item never came and the request lapsed
    returned_at: str | None  # only when returned
    reason: str | None  # None until the shop has decided
    outcome: str | None  # None while open
    approved_at: str | None = None  # only when not sent, like closed_at
    closed_at: str | None = None


@dataclass(frozen=True)
class Sale:
    """An order line of the customer, as known at some moment."""

    order: Record
    line: Record
    product: Record
    case: Case | None

    @property
    def returned(self) -> bool:
        return self.case is not None and self.case.status == "returned"


def known_sales(store: Store, customer_id: str, as_of: str) -> list[Sale]:
    """What the customer had ordered before `as_of`, with what was known of its return. Oldest first."""
    known = []
    for s in store.sales[customer_id]:
        if not before(s.order["ordered_at"], as_of):
            continue
        case = _known_case(s.case, s.decided_at, as_of) if s.case else None
        known.append(Sale(s.order, s.line, s.product, case))
    return known


def _known_case(case: Record, decided_at: str, as_of: str) -> Case | None:
    """An approved case is "open" until the item arrives or the request lapses. Until then nothing may tell which it will be."""
    if not before(case["opened_at"], as_of):
        return None
    opened, via = case["opened_at"], case["via"]
    if case["returned_at"] is not None and before(case["returned_at"], as_of):
        return Case(opened, via, "returned", case["returned_at"], case["reason"], case["outcome"])
    if case["closed_at"] is not None and before(case["closed_at"], as_of):
        return Case(opened, via, "not_sent", None, case["reason"], "not_sent", decided_at, case["closed_at"])
    if not before(decided_at, as_of):
        return Case(opened, via, "open", None, None, None)
    if case["outcome"] == "refused":
        return Case(opened, via, "refused", None, case["reason"], "refused")
    return Case(opened, via, "open", None, case["reason"], None)


def known_talks(store: Store, customer_id: str, as_of: str) -> list[Record]:
    """The customer's conversations before `as_of`, oldest first.

    One that was still going on is cut off there: `ended_at` is None and `outcome` is "open".
    """
    known = []
    for c in store.talks[customer_id]:
        if before(c["ended_at"], as_of):
            known.append(c)
        elif messages := [m for m in c["messages"] if before(m["at"], as_of)]:
            known.append(c | {"messages": messages, "ended_at": None, "outcome": "open"})
    return known


def past_checkout(store: Store, key: LineKey) -> Record:
    """A past order line as if it were a test order at the moment it was placed. `checkout_id` is "order_id/line_id".

    Whatever happened at that moment is unknown, so the rest of the same order is not seen.
    """
    order, line = store.lines[key]
    return {"checkout_id": "/".join(key), "customer_id": order["customer_id"], "as_of": order["ordered_at"],
            "gift_option": order["gift_option"], "ship_to": order["ship_to"],
            "line": {k: line[k] for k in CHECKOUT_LINE.split()}}  # fmt: skip


def days_between(early: str, late: str) -> int:
    return (date.fromisoformat(late[:10]) - date.fromisoformat(early[:10])).days


# --- the track record of products -------------------------------------------------------------------


@cache
def month_number(month: str) -> int:
    """Months since year 0, from 2026-09 or any longer ISO date."""
    return int(month[:4]) * 12 + int(month[5:7]) - 1


def month_name(number: int) -> str:
    return f"{number // 12}-{number % 12 + 1:02}"


@dataclass
class _Month:
    """One product's sales in one month, by any customer, and what came back of them. Holds the future."""

    number: int
    units: int = 0
    returned: Counter[int] = field(default_factory=Counter)  # by month of return
    reasons: Counter[str] = field(default_factory=Counter)  # not dated: see _track_record_of
    dated_reasons: list[tuple[int, str, int]] = field(default_factory=list)  # month of return, reason, units


def _months_by_product(store: Store) -> dict[str, list[_Month]]:
    """Per SKU, oldest first. Adds the customers whose single orders we hold to all the others."""
    months: dict[tuple[str, int], _Month] = {}

    def month_of(sku: str, number: int) -> _Month:
        return months.get((sku, number)) or months.setdefault((sku, number), _Month(number))

    for r in store.product_months:
        m = month_of(r["sku"], month_number(r["month"]))
        m.units += r["units_sold"]
        m.reasons.update(r["reasons"])
        for name, units in r["returned_by_month"].items():
            m.returned[month_number(name)] += units
    for lines in store.sales.values():
        for s in lines:
            units = s.line["qty"]
            m = month_of(s.product["sku"], month_number(s.order["ordered_at"][:7]))
            m.units += units
            if s.case and s.case["returned_at"] is not None:
                back = month_number(s.case["returned_at"][:7])
                m.returned[back] += units
                m.dated_reasons.append((back, s.case["reason"], units))

    out: dict[str, list[_Month]] = {sku: [] for sku in store.products}
    for (sku, _), m in sorted(months.items(), key=lambda pair: pair[0]):
        if m.units:
            out[sku].append(m)
    return out


@dataclass(frozen=True)
class TrackRecord:
    """One product, all customers, from the full months before some moment."""

    units: int
    returned: int  # so far, of all units
    rated: tuple[int, int]  # units old enough for returns to have arrived, and how many came back
    latest: tuple[int, int] | None  # the same for the latest 3 rated months, if there are more than 3
    reasons: Counter[str]


def track_records(store: Store, as_of: str) -> dict[str, TrackRecord]:
    """Of every product, by SKU, up to the end of the month before `as_of`."""
    today = month_number(as_of[:7])
    if today not in store.track_records:
        store.track_records[today] = {sku: _track_record_of(ms, today) for sku, ms in store.months.items()}
    return store.track_records[today]


def _track_record_of(months: list[_Month], today: int) -> TrackRecord:
    """Reasons are booked per month of sale with no return date, so those of a month that can still
    see returns would give away the future. They are withheld until it is closed."""
    units = returned = 0
    rated: list[tuple[int, int]] = []
    reasons: Counter[str] = Counter()
    for m in months:
        if m.number >= today:
            break
        back = sum(n for month, n in m.returned.items() if month < today)
        units += m.units
        returned += back
        age = today - 1 - m.number  # full months since the month of sale
        if age >= MONTHS_TO_RATE:
            rated.append((m.units, back))
        if age >= MONTHS_TO_LAST_RETURN:
            reasons.update(m.reasons)
            for month, reason, n in m.dated_reasons:
                reasons[reason] += n if month < today else 0
    latest = added(rated[-3:]) if len(rated) > 3 else None
    return TrackRecord(units, returned, added(rated), latest, +reasons)


def added(pairs: Iterable[tuple[int, int]]) -> tuple[int, int]:
    pairs = list(pairs)
    return sum(units for units, _ in pairs), sum(back for _, back in pairs)
