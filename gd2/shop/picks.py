"""Which orders are predicted: `everyday`, `twins` and `past` (docs/spec.md, The test).

Customers are split at random first, so that no set takes what another one needs: past customers are never test customers, and the everyday
draw does not miss those whom the twins would have used up. Every pool is in a fixed random order, kept in hidden/draw.json: the first N of
it are a random draw of size N, except that twins told by photo alone or in a denied return come early (`EARLY`), so that a run has enough of them.
"""

from __future__ import annotations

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
from .wants import stream

TEST = (date(2026, 9, 1), date(2027, 1, 1))  # the test period, end not included
PAST = (date(2025, 9, 1), date(2026, 9, 1))
SETTLED = timedelta(days=45)  # after so long an order is kept or back, whatever the day of the week
SIZES = {"everyday": 6000, "twin": 1500, "past": 12000}  # what a full build tries for; twins in pairs
SHARES = {"past": 0.36, "twin": 0.15}  # of customers, at random; the rest are for everyday orders
SHOWN = {"past": 0.0, "twin": 0.85}  # the same for the few who showed something in a photo and never said it: twins are a designed set, and a third of
# them are to be told by photo only. Everyday rows of such customers weigh more in return (`weight`)
SAME_PRODUCT = 8  # pairs about one product
EARLY = {"photo": 1 / 3, "denied": 0.18}  # told by a photo alone; told while a return was turned down
SAME_SUBJECT = 0.62  # how often the other twin is first sought among those who told something on the same subject; about half are found there
SIMILAR = 2.0  # twins have orders and conversations within this factor of each other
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
    weight: float = 1.0  # one everyday order is drawn per customer, so it stands for all that this customer placed in the period


def showed_only(h: History) -> bool:
    """Something true of them that the shop has seen in a photo and was never told in words."""
    told, start = told_by(h, datetime.combine(TWIN_DAYS[0], datetime.min.time())), TWIN_DAYS[1]
    return any(hows == {"photo"} and still(h, k, start) for k, hows in told.items())


def group_of(h: History) -> str:
    luck, shares = stream(h.person.person_id, "group").random(), SHOWN if showed_only(h) else SHARES
    return "past" if luck < shares["past"] else "twin" if luck < shares["past"] + shares["twin"] else "everyday"


def talked_before(h: History, at: datetime) -> bool:
    return any(t["ended_at"] < at.isoformat() for t in h.talks)


# --- everyday and past -------------------------------------------------------------------------------------------------------------------


def _lines(histories: Iterable[History], begin: date, end: date) -> list[tuple[History, Order, Line]]:
    out = [(h, o, x) for h in histories for o in h.orders if begin <= o.at.date() < end for x in o.lines]
    out.sort(key=lambda t: (t[1].order_id, t[2].line_id))
    return out


def everyday(histories: Iterable[History], most: int) -> list[Pick]:
    """A plain draw from the orders that customers with an earlier conversation placed in the test period, one per customer."""
    lines = [t for t in _lines(histories, *TEST) if talked_before(t[0], t[1].at)]
    stream("draw", "everyday").shuffle(lines)
    out, seen, placed = [], set(), Counter(t[0].person.person_id for t in lines)
    rarer = (1 - sum(SHARES.values())) / (1 - sum(SHOWN.values()))
    for h, o, x in lines:
        if h.person.person_id not in seen and len(out) < most:
            seen.add(h.person.person_id)
            out.append(Pick(opaque("K", h.person.person_id), "everyday", h, o.at, x, o.gift_option, o.ship_to, o.state,
                            weight=round(placed[h.person.person_id] * (rarer if showed_only(h) else 1.0), 4)))  # fmt: skip
    return out


def past(histories: Iterable[History], most: int) -> list[Pick]:
    lines = [t for t in _lines(histories, *PAST) if t[1].at.date() + SETTLED < PAST[1]]
    stream("draw", "past").shuffle(lines)
    out: list[Pick] = []
    taken: Counter[str] = Counter()
    for h, o, x in lines:
        if taken[h.person.person_id] < 2 and len(out) < most:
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


class Side:
    """A customer who may get a twin order."""

    def __init__(self, h: History, world: World) -> None:
        self.h, self.shopper = h, Shopper(h.person, world)
        start = datetime.combine(TWIN_DAYS[0], datetime.min.time())
        self.orders = sum(o.at < start for o in h.orders)
        self.talks = sum(t["ended_at"] < start.isoformat() for t in h.talks)
        self.had = {x.i for o in h.orders for x in o.lines if o.at < start}
        fit = self.shopper.wants.fit(TWIN_DAYS[0])
        s = world.shelf
        fine = (fit >= 0.13) & (s.price < 4 * self.shopper.wants.comfort) & np.array([k != "child" for k in s.size_kind])
        fine[list(self.had)] = False
        self.fine = fine
        self.told = told_by(h, start)

    def size(self, i: int, day: date) -> tuple[bool, str | None]:
        if self.shopper.shelf.size_kind[i] is None:
            return True, None
        size = self.shopper.size(i, day)
        return size is not None, size


def twins(histories: Iterable[History], world: World, most: int) -> list[tuple[Pick, Pick]]:
    """Two customers place the same order on the same day. For the first it runs into something they told the shop, for the second it does not."""
    rng = stream("draw", "twins")
    sides = [Side(h, world) for h in sorted(histories, key=lambda h: h.person.person_id) if h.states[-1] not in ("gone",)]
    sides = [x for x in sides if x.talks and x.orders >= 2]
    if not sides:
        return []
    others = _Others(sides, world)
    clashing = [x for x in sides if any("ended" not in hows for hows in x.told.values())]
    rng.shuffle(clashing)
    by_photo = [x for x in clashing if any(hows == {"photo"} and still(x.h, k, TWIN_DAYS[1]) for k, hows in x.told.items())]
    rest = sorted((x for x in clashing if x not in by_photo), key=lambda x: not in_denied(x.h, x.told, datetime.combine(TWIN_DAYS[0], datetime.min.time())))
    used: set[str] = set()
    count: Counter[int] = Counter()
    pairs: list[tuple[Pick, Pick]] = []
    for queue, photo in ((by_photo, True), (rest, False)):
        for a in queue:
            if len(pairs) < most and a.h.person.person_id not in used and (pair := _pair(rng, a, others, used, count, world, photo)):
                pairs.append(pair)
                used |= {x.history.person.person_id for x in pair}
                count[pair[0].line.i] += 1
    return _mixed(rng, pairs)


def _mixed(rng: Random, pairs: list[tuple[Pick, Pick]]) -> list[tuple[Pick, Pick]]:
    """The first N pairs are what a run asks about, so the two rarer ways to have told it come early, in the shares of `EARLY`, while there are any."""
    rng.shuffle(pairs)
    groups: dict[str, list[tuple[Pick, Pick]]] = {k: [] for k in (*EARLY, "")}
    for pair in pairs:
        a = pair[0]
        told = told_by(a.history, a.as_of)
        only = all(told[k] == {"photo"} for k in a.line.clash if k in told)
        groups["photo" if only else "denied" if in_denied(a.history, a.line.clash, a.as_of) else ""].append(pair)
    out = []
    while left := {k: EARLY.get(k, 1 - sum(EARLY.values())) for k, those in groups.items() if those}:
        out.append(groups[rng.choices(list(left), list(left.values()))[0]].pop())
    return out


class _Others:
    def __init__(self, sides: list[Side], world: World) -> None:
        self.sides, s = sides, world.shelf
        self.orders, self.talks = np.array([x.orders for x in sides]), np.array([x.talks for x in sides])
        self.fine = np.array([x.fine for x in sides])
        for n, x in enumerate(sides):  # nothing that clashes with anything true of them, told or not
            for c in x.h.person.circumstances:
                if c.until is None or c.until > TWIN_DAYS[0]:
                    self.fine[n] &= ~s.clash_of[c.kind]
        safe = {k: np.array([k in s.verdict(i, _any_size(s, i))[1] for i in range(len(s.products))]) for k in s.kinds}
        nothing = np.zeros(len(s.products), dtype=bool)
        self.near, self.subject = [], []
        for x in sides:
            near, subject = nothing.copy(), nothing.copy()
            for k, hows in x.told.items():
                subject |= safe[k] | s.clash_of[k]
                if "ended" in hows:
                    near |= s.clash_of[k] | safe[k]
                elif still(x.h, k, TWIN_DAYS[1]):
                    near |= safe[k]
            self.near.append(near)
            self.subject.append(subject)
        self.near, self.subject = np.array(self.near), np.array(self.subject)


def _any_size(s: Any, i: int) -> str | None:
    sizes = s.products[i].sizes
    return sizes[len(sizes) // 2] if sizes else None


def _pair(rng: Random, a: Side, others: _Others, used: set[str], count: Counter[int], world: World, photo: bool) -> tuple[Pick, Pick] | None:
    s, h = world.shelf, a.h
    days = [TWIN_DAYS[0] + timedelta(days=n) for n in range((TWIN_DAYS[1] - TWIN_DAYS[0]).days + 1)]
    day = rng.choices(days, [busy_day(d) for d in days])[0]
    told = told_by(h, datetime.combine(day, datetime.min.time()))
    kinds = [k for k, hows in told.items() if "ended" not in hows and still(h, k, day) and (hows == {"photo"}) == photo]
    if not kinds:
        return None
    kinds = [k for k in kinds if in_denied(h, {k}, datetime.combine(day, datetime.min.time()))] or kinds  # the rarer way to learn it comes first
    wanted = np.zeros(len(s.products))
    for k in kinds:
        wanted = np.maximum(wanted, s.clash_of[k])
    wanted = wanted * a.fine * s.on_sale(day) * np.sqrt(a.shopper.wants.base(day) * s.season(day, 1.0, 0.0))
    wanted *= np.array([count[i] < SAME_PRODUCT for i in range(len(wanted))])
    alike = _similar(others.orders, a.orders) & (_similar(others.talks, a.talks) | (abs(others.talks - a.talks) <= 1))
    alike &= np.array([x.h.person.person_id not in used and x is not a for x in others.sides])
    want_near = rng.random() < SAME_SUBJECT
    for attempt in range(12):
        if not wanted.sum() > 0:
            return None
        i = rng.choices(range(len(wanted)), wanted.tolist())[0]
        ok, size = a.size(i, day)
        clash, _ = a.shopper.bearing(i, size, day) if ok else ((), ())
        hit = [k for k in clash if k in kinds]
        subject = others.near[:, i] if want_near else ~others.subject[:, i]
        takers = np.flatnonzero(alike & others.fine[:, i] & subject)
        if hit and len(takers):
            order = takers.tolist()
            rng.shuffle(order)
            for n in order[:25]:
                b = others.sides[n]
                fits, theirs = b.size(i, day)
                if fits and _nothing_against(b, i, theirs, day, want_near):
                    return _place(rng, a, b, i, size, theirs, day, world)
        wanted[i] = 0.0
        if attempt == 8:  # better a pair of the other sort than none
            want_near = not want_near
    return None


def _similar(values: np.ndarray, value: int) -> np.ndarray:
    return (values <= value * SIMILAR) & (values >= value / SIMILAR)


def _nothing_against(b: Side, i: int, size: str | None, day: date, want_near: bool) -> bool:
    """Checked again for the day and the size."""
    if b.shopper.bearing(i, size, day)[0]:
        return False
    near, ended = on_subject(b.h, b.shopper, i, size, datetime.combine(day, datetime.min.time()))
    return bool(near or ended) == want_near


def _place(rng: Random, a: Side, b: Side, i: int, size: str | None, theirs: str | None, day: date, world: World) -> tuple[Pick, Pick]:
    """One extra order each, with odds from the same function as every other order."""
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
        out.append(Pick(opaque("K", h.person.person_id), "twin", h, at, line, False, "home", state, twin_id))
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
    return {
        "id": pick.id, "set": pick.set, "person_id": h.person.person_id, "p_return": round(x.p, 6), "returned": x.returned,
        "cause": x.cause if x.returned else None, "clash": sorted(x.clash), "told": sorted(k for k, how in told.items() if how - {"ended"}),
        "told_how": how, "told_in_denied": in_denied(h, subject, pick.as_of), "told_in_unsent": in_unsent(h, subject, pick.as_of),
        "ended": ended, "near_miss": near, "relationship": pick.state, "twin_id": pick.twin_id, "weight": pick.weight,
        "terms": {k: round(v, 5) for k, v in x.terms.items()},
    }  # fmt: skip


def choose_all(histories: Mapping[str, History], world: World, sizes: Mapping[str, int] = SIZES) -> tuple[list[Pick], list[tuple[Pick, Pick]], list[Pick]]:
    groups: dict[str, list[History]] = {"past": [], "twin": [], "everyday": []}
    for h in histories.values():
        groups[group_of(h)].append(h)
    daily = everyday(groups["everyday"], sizes["everyday"])
    taken = {x.history.person.person_id for x in daily}
    spare = [h for h in groups["everyday"] if h.person.person_id not in taken]
    return daily, twins(groups["twin"] + spare, world, sizes["twin"]), past(groups["past"], sizes["past"])
