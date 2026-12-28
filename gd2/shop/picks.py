"""Which orders are predicted: `everyday`, `twins` and `past` (docs/spec.md, The test).

Customers are split at random first, so that no set takes what another one needs: past customers are never test customers, and the everyday
draw does not miss those whom the twins would have used up. In what order a run asks about them is up to live.py.
"""

from __future__ import annotations

import math
from collections import Counter
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from random import Random
from typing import Any

import numpy as np

from .seasons import busy_day, day_of
from .shopping import (
    DEALS,
    OFFERS,
    History,
    Line,
    Order,
    Shopper,
    World,
    active,
    clock,
    opaque,
)
from .wants import SAME_ROOF, Shelf, stream

TEST = (date(2026, 9, 1), date(2027, 1, 1))  # the test period, end not included
PAST = (date(2025, 9, 1), date(2026, 9, 1))
SETTLED = timedelta(days=45)  # after so long an order is kept or back, whatever the day of the week
PAST_EACH = 4  # past lines per customer at most
SIZES = {"everyday": 16_000, "twin": 1500, "past": 12000}  # what a full build tries for; twins in pairs
SHARES = {"past": 0.265, "twin": 0.165}  # of customers, at random; the rest are for everyday orders. Twins also get those of the rest who have none
SAME_PRODUCT = 8  # pairs about one product
SIMILAR = 2.0  # twins have orders and conversations within this factor of each other
HARD = 0.8  # share of the pairs whose partner told something that sounds relevant too, if there are enough of them; the spec asks for 0.6
HARMLESS = 0.65  # how often such a partner is first sought among those for whom it is true and harmless, and not somebody else's problem
KIND_TELLS = 0.54  # how well the kind of circumstance alone may tell the sides of the hard pairs apart (AUROC); pairs are dropped until it is so,
LOPSIDED = 0.75  # and until no kind (of 8 or more) is on one side more often than this
PICTURED = 1.0  # cost of a partner who differs in whether they ever sent a photo of a circumstance
TRIED, LOOKED_AT = 25, 40  # products per customer, and candidates checked in detail
TWIN_DAYS = (date(2026, 9, 5), date(2026, 12, 20))


@dataclass
class Pick:
    id: str  # checkout_id, or order_id/line_id
    set: str
    history: History
    as_of: datetime
    line: Line
    gift_option: bool
    ship_to: str
    state: str
    twin_id: str | None = None
    weight: float = 1.0  # every order counts the same; kept for the readers of truth.jsonl
    partner: str | None = None  # twins: what the customer without the clash had told on the subject, see `partner_of`


def twin_day(h: History) -> date:
    """The day on which this customer would place a twin order."""
    days = [TWIN_DAYS[0] + timedelta(days=n) for n in range((TWIN_DAYS[1] - TWIN_DAYS[0]).days + 1)]
    return stream(h.person.person_id, "twin day").choices(days, [busy_day(d) for d in days])[0]


def showed_only(h: History) -> bool:
    """Something true of them that the shop has seen in a photo and was never told in words, by the day of their twin order."""
    if all(x.how != "photo" for x in h.told):
        return False
    day = twin_day(h)
    told = told_by(h, datetime.combine(day, datetime.min.time()))
    return any(hows == {"photo"} and still(h, k, day) for k, hows in told.items())


def pictures(h: History) -> list[str]:
    """When they sent a photo that shows a circumstance of theirs, whatever it bears on: the ends of those conversations."""
    shows = {x.photo_id for x in h.scenes if x.shows == "circumstance"}
    return sorted(t["ended_at"] for t in h.talks if any(shows & {*m["photos"]} for m in t["messages"]))


def told_when_refused(h: History) -> list[str]:
    """Kinds still true of them on the day of their twin order that they had told while a return was being turned down."""
    day = twin_day(h)
    at = datetime.combine(day, datetime.min.time())
    return [k for k, hows in told_by(h, at).items() if "ended" not in hows and still(h, k, day) and in_denied(h, [k], at)]


def group_of(h: History) -> str:
    """By lot. Only the past gives up its few customers who said something by a photo alone (about 1 in 80): the twins need them."""
    luck = stream(h.person.person_id, "group").random()
    if luck < SHARES["past"] and showed_only(h):
        return "twin"
    return "past" if luck < SHARES["past"] else "twin" if luck < SHARES["past"] + SHARES["twin"] else "everyday"


def talked_before(h: History, at: datetime) -> bool:
    return any(t["ended_at"] < at.isoformat() for t in h.talks)


# --- everyday and past -------------------------------------------------------------------------------------------------------------------


def _lines(histories: Iterable[History], begin: date, end: date) -> list[tuple[History, Order, Line]]:
    out = [(h, o, x) for h in histories for o in h.orders if begin <= o.at.date() < end for x in o.lines]
    out.sort(key=lambda t: (t[1].order_id, t[2].line_id))
    return out


def everyday(histories: Iterable[History], most: int) -> list[Pick]:
    """A plain draw from the order lines that customers with an earlier conversation bought in the test period: each is as likely as any other,
    so who buys often is in it often. Each stands on its own day, and only what came before that day is known."""
    lines = [t for t in _lines(histories, *TEST) if talked_before(t[0], t[1].at)]
    stream("draw", "everyday").shuffle(lines)
    return [Pick(opaque("K", h.person.person_id, o.order_id, x.line_id), "everyday", h, o.at, x, o.gift_option, o.ship_to, o.state) for h, o, x in lines[:most]]


def past(histories: Iterable[History], most: int) -> list[Pick]:
    lines = [t for t in _lines(histories, *PAST) if t[1].at.date() + SETTLED < PAST[1]]
    stream("draw", "past").shuffle(lines)
    out: list[Pick] = []
    taken: Counter[str] = Counter()
    for h, o, x in lines:
        if taken[h.person.person_id] < PAST_EACH and len(out) < most:
            taken[h.person.person_id] += 1
            out.append(Pick(f"{o.order_id}/{x.line_id}", "past", h, o.at, x, o.gift_option, o.ship_to, o.state))
    return out


# --- twins --------------------------------------------------------------------------------------------------------------------------------


def told_by(h: History, at: datetime) -> dict[str, set[str]]:
    """What the customer had told the shop by then: kind -> how. "ended": they said that it no longer holds."""
    out: dict[str, set[str]] = {}
    for x in h.told:
        if x.at < at:
            out.setdefault(x.kind, set()).add(x.how)
    return out


def still(h: History, kind: str, day: date) -> bool:
    return any(c.kind == kind and active(c, day) for c in h.person.circumstances)


def unsaid(h: History, at: datetime) -> list[str]:
    """What the shop had been told and is over by then, without a word that it is: nobody who reads the store can know."""
    return [k for k, hows in told_by(h, at).items() if "ended" not in hows and not still(h, k, at.date())]


def over(h: History, at: datetime) -> list[str]:
    """What they have said is over. Some products are no good buy for that very reason: `Shelf.after`."""
    return [k for k, hows in told_by(h, at).items() if "ended" in hows]


def shaky(h: History, at: datetime) -> list[str]:
    """True of them, but whoever reads on may think it is over: they have since said that they moved, or that the dog died, and not come back to it."""
    said = [x for x in h.told if x.at < at]
    last = {k: max((x.at for x in said if x.kind == k and x.how != "ended"), default=None) for k in {x.kind for x in said}}
    out = {k for group in SAME_ROOF for k in group & last.keys() if last[k] and any(x.how == "ended" and x.kind in group and x.at > last[k] for x in said)}
    return sorted(k for k in out if still(h, k, at.date()))


def in_doubt(h: History, shelf: Shelf, at: datetime) -> np.ndarray:
    """Products on which no pair with this customer may rest, because what the store says of them does not settle whether it is a bad buy."""
    out = np.zeros(len(shelf.products), dtype=bool)
    for k in (*unsaid(h, at), *shaky(h, at)):
        out |= shelf.concerns[k]
    for k in over(h, at):
        out |= shelf.after[k]
    return out


def _days(at: datetime | str) -> float:
    return (datetime.fromisoformat(at) if isinstance(at, str) else at).timestamp() / 86400


class Side:
    """A customer who may get a twin order."""

    def __init__(self, h: History, world: World) -> None:
        s = world.shelf
        self.h, self.shopper, start = h, Shopper(h.person, world), datetime.combine(TWIN_DAYS[0], datetime.min.time())
        fit = self.shopper.wants.fit(TWIN_DAYS[0])
        fine = (fit >= 0.13) & (s.price < 4 * self.shopper.wants.comfort) & np.array([k != "child" for k in s.size_kind])
        self.late = datetime.combine(TWIN_DAYS[1], datetime.max.time())
        fine &= ~(in_doubt(h, s, start) & in_doubt(h, s, self.late))  # roughly; `_match` looks at the day itself
        fine[list({x.i for o in h.orders for x in o.lines if o.at < start})] = False
        self.fine = fine
        self.told, self.pictures = told_by(h, start), pictures(h)
        now = {c.kind for c in h.person.circumstances if c.until is None or c.until > TWIN_DAYS[0]}
        self.touchy = now | set(told_by(h, datetime(2100, 1, 1))) | {x.kind for x in h.hearsay}  # every kind that is true of them or that they spoke of

    def size(self, i: int, day: date) -> tuple[bool, str | None]:
        if self.shopper.shelf.size_kind[i] is None:
            return True, None
        size = self.shopper.size(i, day)
        return size is not None, size


@dataclass
class Look:
    """What can be counted in the tables of every customer, on one day."""

    photos: np.ndarray  # 0, 1, 2, 3 or more
    refused: np.ndarray  # 0, 1, 2 or more
    size: np.ndarray  # per customer: logs of orders, conversations, letters written, days since the last order, lines bought, each divided by its usual spread
    bought: np.ndarray  # lines by subcategory, up to 3
    asked: np.ndarray  # whether they talked about something in the subcategory, or sent something back
    near: np.ndarray  # by subcategory: whether they talked about something in its category


class _Crowd:
    """All customers who may get a twin order, side by side."""

    def __init__(self, sides: list[Side], world: World) -> None:
        self.sides, s = sides, world.shelf
        self.shelf, sub_of = s, {p.sku: int(s.sub[i]) for i, p in enumerate(s.products)}
        self.fine = np.array([x.fine for x in sides])
        for n, x in enumerate(sides):  # nothing that clashes with anything true of them, told or not
            for c in x.h.person.circumstances:
                if c.until is None or c.until > TWIN_DAYS[0]:
                    self.fine[n] &= ~s.clash_of[c.kind]
        unclear = {k: np.array([k in s.unclear(i, _any_size(s, i)) for i in range(len(s.products))]) for k in s.kinds}
        for n, x in enumerate(sides):
            for k in x.touchy:
                self.fine[n] &= ~unclear[k]
        safe = {k: np.array([k in s.verdict(i, _any_size(s, i))[1] for i in range(len(s.products))]) for k in s.kinds}
        category = {int(s.sub[i]): p.category for i, p in enumerate(s.products)}
        self.kin = np.array([[float(category.get(a) == category.get(b)) for b in range(len(s.subs))] for a in range(len(s.subs))])  # same category
        self.offers = {what: np.zeros_like(self.fine) for what in ("harmless", "ended", "other_person", "subject")}  # roughly: `partner_of` decides
        for n, x in enumerate(sides):
            for k in over(x.h, x.late):
                self.offers["ended"][n] |= safe[k] | s.clash_of[k]
            for k, hows in x.told.items():
                if "ended" not in hows and still(x.h, k, TWIN_DAYS[1]):
                    self.offers["harmless"][n] |= safe[k]
                self.offers["subject"][n] |= safe[k] | s.clash_of[k]
            for x_ in x.h.hearsay:
                self.offers["other_person"][n] |= safe[x_.kind] | s.clash_of[x_.kind]
                self.offers["subject"][n] |= safe[x_.kind] | s.clash_of[x_.kind]
        table = lambda rows, width: np.array(rows, dtype=float).reshape(-1, width)
        self.orders = table([(n, _days(o.at)) for n, x in enumerate(sides) for o in x.h.orders], 2)
        self.lines = table([(n, _days(o.at), int(s.sub[y.i])) for n, x in enumerate(sides) for o in x.h.orders for y in o.lines], 3)
        self.talks = table([(n, _days(t["ended_at"]), sub_of[t["sku"]], sum(len(m["photos"]) for m in t["messages"]),
                             sum(len(m["text"]) for m in t["messages"] if m["from"] == "customer")) for n, x in enumerate(sides) for t in x.h.talks], 5)  # fmt: skip
        sold = [{(o.order_id, y.line_id): int(s.sub[y.i]) for o in x.h.orders for y in o.lines} for x in sides]
        self.back = table([(n, _days(r["opened_at"]), sold[n][r["order_id"], r["line_id"]]) for n, x in enumerate(sides) for r in x.h.returns], 3)
        self.noes = table([(n, _days(r["opened_at"])) for n, x in enumerate(sides) for r in x.h.returns if r["outcome"] == "refused"], 2)

    def look(self, day: date) -> Look:
        now, n = _days(datetime.combine(day, datetime.min.time())), len(self.sides)
        by = lambda rows, column=None: np.bincount(rows[rows[:, 1] < now, 0].astype(int), None if column is None else rows[rows[:, 1] < now, column], n)
        last = np.full(n, now - 3000)
        seen = self.orders[self.orders[:, 1] < now]
        np.maximum.at(last, seen[:, 0].astype(int), seen[:, 1])
        grid = {}
        for name, rows in (("bought", self.lines), ("asked", np.concatenate([self.talks[:, :3], self.back]))):
            grid[name] = np.zeros((n, len(self.shelf.subs)))
            then = rows[rows[:, 1] < now]
            np.add.at(grid[name], (then[:, 0].astype(int), then[:, 2].astype(int)), 1)
        near = np.zeros_like(grid["asked"])
        said = self.talks[self.talks[:, 1] < now]
        np.add.at(near, (said[:, 0].astype(int), said[:, 2].astype(int)), 1)
        near = np.minimum(1, near @ self.kin)
        size = np.stack([np.log1p(by(self.orders)) / 0.8, np.log1p(by(self.talks)) / 0.5, np.log1p(by(self.talks, 4)) / 0.9, np.log1p(now - last) / 1.0,
                         np.log1p(by(self.lines)) / 0.9], 1)  # fmt: skip
        return Look(np.minimum(3, by(self.talks, 3)), np.minimum(2, by(self.noes)), size, np.minimum(3, grid["bought"]), np.minimum(1, grid["asked"]), near)


def _any_size(s: Any, i: int) -> str | None:
    sizes = s.products[i].sizes
    return sizes[len(sizes) // 2] if sizes else None


@dataclass
class Match:
    a: Side
    b: Side
    i: int
    sizes: tuple[str | None, str | None]
    day: date
    partner: str
    shown: bool  # told by a photo alone
    clash: tuple[str, ...]
    theirs: tuple[str, ...]  # the partner's kinds that sound relevant


def twins(histories: Iterable[History], world: World, most: int) -> list[tuple[Pick, Pick]]:
    """Two customers place the same order on the same day. For the first it runs into something they told the shop, for the second it does not.

    The partner is sought first among those with nothing but old news on the subject; then among those who told something true and harmless,
    or somebody else's problem; and last, for the rest, among those who never came near it. A product is left out if it is open to debate
    whether it suits a kind that is true of either, or that either spoke of,
    or if it has to do with something they told that is over without their having said so: see `in_doubt`.
    Who told by a photo alone first seeks a partner who has also sent a photo of a circumstance, or the mere sight of a home among the photos would give the side away. No count may give the sides away: see `_costs`."""
    rng, everyone = stream("draw", "twins"), sorted(histories, key=lambda h: h.person.person_id)
    sides = [x for x in (Side(h, world) for h in everyone if h.states[-1] != "gone") if x.h.talks and len(x.h.orders) >= 2]
    if not sides:
        return []
    maker = _Maker(rng, _Crowd(sides, world))
    queue = [x for x in sides if any("ended" not in hows for hows in x.told.values())]
    rng.shuffle(queue)
    queue.sort(key=lambda x: 0 if showed_only(x.h) else 1 if told_when_refused(x.h) else 2)  # the rarest choose first
    first = {id(x): rng.random() < HARMLESS for x in queue}
    shown = [x for x in queue if showed_only(x.h)]
    for spend in (False, True):  # in the end even on those who could have had a pair of their own by a photo alone
        for what in ("ended", "harmless", "other_person"):
            maker.go(shown, what, pictured=True, spend=spend)
    maker.go(queue, "ended")
    for turn in (True, False):
        maker.go([x for x in queue if first[id(x)]], "harmless" if turn else "other_person")
        maker.go([x for x in queue if not first[id(x)]], "other_person" if turn else "harmless")
    maker.even_out(int(HARD * most))
    maker.go(queue, "silent", int(len(maker.found) / HARD))
    found = [_place(rng, m, world) for m in maker.found]
    rng.shuffle(found)
    return found


class _Maker:
    def __init__(self, rng: Random, crowd: _Crowd) -> None:
        self.rng, self.crowd, self.found = rng, crowd, []
        self.number = {id(x): n for n, x in enumerate(crowd.sides)}
        self.used = np.zeros(len(crowd.sides), dtype=bool)
        self.count: Counter[int] = Counter()
        self.lean: Counter[str] = Counter()  # by kind: clash sides minus partners, among the hard pairs
        self.drift: dict[Any, np.ndarray] = {}  # by group: how often the clash side had more of something, minus how often it had less
        self.looks: dict[date, Look] = {}
        self.pleaded = np.array([bool(told_when_refused(x.h)) for x in crowd.sides])
        self.rare = self.pleaded | np.array([showed_only(x.h) for x in crowd.sides])  # too few to be spent as partners

    def go(self, queue: list[Side], what: str, most: float = math.inf, pictured: bool = False, spend: bool = False) -> None:
        for a in queue:
            if len(self.found) >= most:
                return
            if not self.used[self.number[id(a)]] and (m := self._match(a, what, pictured, spend)):
                self.found.append(m)
                self.used[[self.number[id(m.a)], self.number[id(m.b)]]] = True
                self.count[m.i] += 1
                if what != "silent":
                    self.lean.update(m.clash)
                    self.lean.subtract(m.theirs)

    def _match(self, a: Side, what: str, pictured: bool, spend: bool) -> Match | None:
        """`pictured`: only for what a photo alone told, and only with somebody who has sent a photo of a circumstance too."""
        rng, crowd, s = self.rng, self.crowd, self.crowd.shelf
        day = twin_day(a.h)
        start = datetime.combine(day, datetime.min.time())
        told = told_by(a.h, start)
        kinds = [k for k, hows in told.items() if "ended" not in hows and still(a.h, k, day)]
        if shown := [k for k in kinds if told[k] == {"photo"}]:
            kinds = shown
        elif refused := [k for k in told_when_refused(a.h) if k in kinds and (s.clash_of[k] & a.fine & s.on_sale(day) & ~in_doubt(a.h, s, start)).any()]:
            kinds = refused
        if not kinds:
            return None
        if day not in self.looks:
            self.looks[day] = crowd.look(day)
        look = self.looks[day]
        open_ = ~in_doubt(a.h, s, start)
        wanted = np.max([s.clash_of[k] for k in kinds], axis=0) * a.fine * open_ * s.on_sale(day) * np.sqrt(a.shopper.wants.base(day) * s.season(day, 1.0, 0.0))
        goods = []
        while wanted.sum() > 0 and len(goods) < TRIED:
            i = rng.choices(range(len(wanted)), wanted.tolist())[0]
            wanted[i] = 0.0
            ok, size = a.size(i, day)
            clash = a.shopper.bearing(i, size, day)[0] if ok else ()
            if self.count[i] < SAME_PRODUCT and set(clash) & set(kinds) and not s.unclear(i, size) & a.touchy:
                goods.append((i, size, clash))
        if not goods:
            return None
        n, columns = self.number[id(a)], np.array([g[0] for g in goods])
        counts = np.expm1(look.size[:, :2] * (0.8, 0.5))
        has = np.array([bool(x.pictures) and x.pictures[0] < start.isoformat() for x in crowd.sides])
        alike = ~self.used & ~(self.pleaded if spend else self.rare) & (look.photos == look.photos[n]) & (look.refused == look.refused[n])
        alike &= _similar(counts[:, 0], counts[n, 0]) & (_similar(counts[:, 1], counts[n, 1]) | (abs(counts[:, 1] - counts[n, 1]) <= 1)) & (counts[:, 1] > 0.5)
        if pictured:
            if not shown:
                return None
            alike &= has
        alike[n] = False
        rows = np.flatnonzero(alike)
        spots = np.ix_(rows, columns)
        can = crowd.fine[spots] & (~crowd.offers["subject"][spots] if what == "silent" else crowd.offers[what][spots])
        if what in ("ended", "other_person"):  # with nothing of their own besides
            can &= ~crowd.offers["harmless"][spots]
        group = what, bool(shown), bool(look.refused[n])
        drift = self.drift.setdefault(group, np.zeros(look.size.shape[1] + 3))
        costs, more = _costs(look, n, rows, s.sub[columns], drift)
        costs += PICTURED * (has[rows] != has[n])[:, None]
        costs = np.where(can, costs, np.inf) + 0.3 * np.arange(len(columns)) / len(columns)  # what they want most came first
        best: tuple[float, Match, np.ndarray] | None = None
        for spot in np.argsort(costs, axis=None)[:LOOKED_AT]:
            r, c = np.unravel_index(spot, costs.shape)
            if not np.isfinite(costs[r, c]):
                break
            (i, size, clash), b = goods[c], crowd.sides[rows[r]]
            fits, theirs = b.size(i, day)
            if not fits or b.shopper.bearing(i, theirs, day)[0] or (s.unclear(i, size) | s.unclear(i, theirs)) & (a.touchy | b.touchy):
                continue
            partner, heard = partner_of(b.h, b.shopper, i, theirs, start)
            if partner != what or in_doubt(b.h, s, start)[i]:
                continue
            tilt = np.mean([self.lean[k] for k in clash]) - (np.mean([self.lean[k] for k in heard]) if heard else 0)
            cost = costs[r, c] + (0.0 if what == "silent" else 0.35 * float(np.clip(tilt, -12, 12)))
            if best is None or cost < best[0]:
                best = cost, Match(a, b, i, (size, theirs), day, partner, bool(shown), tuple(sorted(clash)), tuple(heard)), more[r, c]
        if best is None:
            return None
        drift += best[2]
        return best[1]

    def even_out(self, most: int) -> None:
        """Drops hard pairs of lopsided kinds until the kind alone says little, and further until there are no more than `most`."""
        while len(self.found) > 30:
            sides = Counter(m.clash[0] for m in self.found), Counter(m.theirs[0] for m in self.found)
            share = {k: sides[0][k] / (sides[0][k] + sides[1][k]) for k in sides[0] | sides[1]}
            tilted = {k for k, x in share.items() if abs(x - 0.5) > LOPSIDED - 0.5 and sides[0][k] + sides[1][k] >= 8}
            even = not tilted and kind_tells(*sides) <= KIND_TELLS
            if even and len(self.found) <= most:
                return
            can = [n for n, m in enumerate(self.found) if not tilted or m.clash[0] in tilted or m.theirs[0] in tilted]
            if even:  # only too many: the rare ones stay
                can = [n for n in can if not self.found[n].shown and self.found[n].partner != "ended"] or can
            gone = self.found.pop(max(can, key=lambda n: share[self.found[n].clash[0]] - share[self.found[n].theirs[0]]))
            self.used[[self.number[id(gone.a)], self.number[id(gone.b)]]] = False
            self.count[gone.i] -= 1


def kind_tells(clash: Counter[str], partner: Counter[str]) -> float:
    """AUROC of the best guess from the kind of circumstance alone, each customer left out of the shares that judge them."""
    share = lambda k, mine: 0.5 if clash[k] + partner[k] < 2 else (clash[k] - mine) / (clash[k] + partner[k] - 1)
    ours, theirs = ([(share(k, mine), n) for k, n in side.items() if n] for side, mine in ((clash, 1), (partner, 0)))
    won = sum(n * m * ((x > y) + 0.5 * (x == y)) for x, n in ours for y, m in theirs)
    return won / (clash.total() * partner.total())


def _costs(look: Look, n: int, rows: np.ndarray, subs: np.ndarray, drift: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """How unlike customer `n` the others are, by other customer and product; and the signs of the differences. What leaned one way so far is made up for."""
    apart = np.repeat((look.size[n] - look.size[rows])[:, None], len(subs), axis=1)
    near = np.stack([look.bought[n, subs] - look.bought[np.ix_(rows, subs)], look.asked[n, subs] - look.asked[np.ix_(rows, subs)],
                     look.near[n, subs] - look.near[np.ix_(rows, subs)]], axis=2)  # fmt: skip
    apart = np.concatenate([apart, near], axis=2)
    more = np.sign(np.where(abs(apart) < 1e-9, 0, apart))
    return abs(apart) @ np.array([0.5, 0.8, 0.7, 0.2, 0.5, 0.6, 1.0, 0.6]) + more @ np.clip(0.08 * drift, -0.8, 0.8), more


def _similar(values: np.ndarray, value: float) -> np.ndarray:
    return (values <= value * SIMILAR) & (values >= value / SIMILAR)


def _place(rng: Random, m: Match, world: World) -> tuple[Pick, Pick]:
    """One extra order each, with odds from the same function as every other order."""
    a, b, i, (size, theirs), day = m.a, m.b, m.i, m.sizes, m.day
    s, sale = world.shelf, day_of(day).sale
    discount = rng.choice(DEALS) if rng.random() < 0.6 * sale else rng.choice(OFFERS) if rng.random() < 0.3 else 0
    twin_id = opaque("T", a.h.person.person_id, b.h.person.person_id)
    out = []
    for side, wears in ((a, size), (b, theirs)):
        h, own = side.h, stream(side.h.person.person_id, "twin")
        clash, safe = side.shopper.bearing(i, wears, day)
        bias = 0.6 * s.products[i].fit_bias if wears else 0.0
        state = h.state_at(day)
        side.shopper.h, at = h, clock(own, day)
        line = side.shopper.settle(own, "L1", at, i, wears, "twin", bias, 1, discount, clash, safe, state)
        out.append(Pick(opaque("K", h.person.person_id), "twin", h, at, line, False, "home", state, twin_id, partner=m.partner))
    return out[0], out[1]


# --- the truth ---------------------------------------------------------------------------------------------------------------------------


def on_subject(h: History, shopper: Shopper, i: int, size: str | None, at: datetime) -> tuple[list[str], list[str]]:
    """(told and true but the product is fine with it, or told of somebody else; told, but over by now), as far as it bears on this product."""
    told, day = told_by(h, at), at.date()
    clash, safe = shopper.shelf.verdict(i, size)
    near = {k for k, hows in told.items() if k in safe and "ended" not in hows and still(h, k, day)}
    near |= {x.kind for x in h.hearsay if x.at < at and x.kind in clash | safe and x.kind not in told}
    ended = [k for k in told if k in clash | safe and not still(h, k, day)]
    return sorted(near), sorted(ended)


def partner_of(h: History, shopper: Shopper, i: int, size: str | None, at: datetime) -> tuple[str, list[str]]:
    """What somebody for whom the product is fine had told that sounds relevant to it, and the kinds. The first that holds:
    harmless: true of them, but no problem here. ended: over by now, and they said so. other_person: somebody else's. silent: nothing."""
    near, ended = on_subject(h, shopper, i, size, at)
    told = told_by(h, at)
    if own := [k for k in near if k in told]:
        return "harmless", own
    ended = [k for k in ended if "ended" in told[k]]
    return ("ended", ended) if ended else ("other_person", near) if near else ("silent", [])


def in_denied(h: History, kinds: Iterable[str], at: datetime) -> bool:
    """Whether they told one of these while a return was being turned down."""
    refused = {n["conversation_id"] for n in h.notes if n["denial"]}
    return any(x.kind in kinds and x.how != "ended" and x.at < at and x.conversation_id in refused for x in h.told)


def in_unsent(h: History, kinds: Iterable[str], at: datetime) -> bool:
    """Whether they told one of these when a return was approved that they then never sent."""
    kept = {(o.order_id, x.line_id) for o in h.orders for x in o.lines if x.unsent}
    talks = {t["conversation_id"] for t in h.talks if t["topic_code"] in ("return", "exchange") and (t["order_id"], t["line_id"]) in kept}
    return any(x.kind in kinds and x.how != "ended" and x.at < at and x.conversation_id in talks for x in h.told)


def truth_of(pick: Pick, shopper: Shopper) -> dict[str, Any]:
    h, x, told = pick.history, pick.line, told_by(pick.history, pick.as_of)
    near, ended = on_subject(h, shopper, x.i, x.size, pick.as_of)
    hows = set().union(*(told[k] - {"ended"} for k in x.clash if k in told)) if any(k in told for k in x.clash) else set()
    how = None if not hows else "both" if len(hows) > 1 or "both" in hows else next(iter(hows))
    subject = set(x.clash) or set(near)
    shelf = shopper.shelf
    unclear = {k for k in shelf.unclear(x.i, x.size) if told.get(k, set()) - {"ended"} and still(h, k, pick.as_of.date())}
    unclear |= {k for k in over(h, pick.as_of) if shelf.after[k][x.i]} | {k for k in shaky(h, pick.as_of) if shelf.concerns[k][x.i]}
    return {
        "id": pick.id, "set": pick.set, "person_id": h.person.person_id, "p_return": round(x.p, 6), "returned": x.returned,
        "cause": x.cause if x.returned else None, "clash": sorted(x.clash), "told": sorted(k for k, how in told.items() if how - {"ended"}),
        "told_how": how, "shown_photo": any(t < pick.as_of.isoformat() for t in pictures(h)), "told_in_denied": in_denied(h, subject, pick.as_of), "told_in_unsent": in_unsent(h, subject, pick.as_of),
        "ended": ended, "ended_unsaid": [k for k in ended if "ended" not in told[k]], "near_miss": near, "unclear": sorted(unclear), "relationship": pick.state, "twin_id": pick.twin_id, "partner": pick.partner,
        "weight": pick.weight, "terms": {k: round(v, 5) for k, v in x.terms.items()},
    }  # fmt: skip


def choose_all(histories: Mapping[str, History], world: World, sizes: Mapping[str, int] = SIZES) -> tuple[list[Pick], list[tuple[Pick, Pick]], list[Pick]]:
    groups: dict[str, list[History]] = {"past": [], "twin": [], "everyday": []}
    for h in histories.values():
        groups[group_of(h)].append(h)
    daily = everyday(groups["everyday"], sizes["everyday"])
    taken = {x.history.person.person_id for x in daily}
    spare = [h for h in groups["everyday"] if h.person.person_id not in taken]
    return daily, twins(groups["twin"] + spare, world, sizes["twin"]), past(groups["past"], sizes["past"])
