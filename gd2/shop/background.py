"""Everybody else's purchases: for each product and month, units sold and returned by all customers whose lives are not simulated.

A product comes back from the crowd as often as from our own shoppers on average: `Crowd` adds up their true odds, never what came of
them, and never an order of the test period. Products with few such orders lean on their subcategory and on their own faults.
"""

from __future__ import annotations

import math
from collections import Counter
from collections.abc import Iterable, Iterator
from datetime import date, datetime, timedelta
from functools import lru_cache
from typing import Any

import numpy as np

from .seasons import Calendar, day_of
from .shopping import BIAS_STEPS, CATEGORY_ODDS, RETURN_ODDS, History, cause_weights, form_reasons
from .types import REASON_CODES
from .wants import FIRST_DAY, LAST_DAY, Shelf, month_index, month_start, stream

UNITS, UNITS_SPREAD = 26, 1.1  # median units a month of a product at a middling price, and their spread (log)
MIDDLING = 40.0
WAIT = (4, 32, 11)  # days from order to return: least, most, most common. Follows `Shopper._opened`
LEAN = 25  # how many orders the estimate from subcategory and faults counts for
LAUNCH_MONTHS = 4  # sales of a new product build up over about so long


class Crowd:
    """Sums over our shoppers' order lines: what the average customer makes of each product."""

    def __init__(self, products: int, until: datetime) -> None:
        self.until = until
        self.lines, self.risk = np.zeros(products), np.zeros(products)
        self.reasons = np.zeros((products, len(REASON_CODES)))

    def add(self, history: History, shelf: Shelf) -> None:
        for order in history.orders:
            if order.at >= self.until:
                continue
            for x in order.lines:
                self.lines[x.i] += 1
                self.risk[x.i] += x.p
                weights = cause_weights(x.terms, x.off)
                scale = x.p / sum(weights.values())
                codes = shelf.kinds[x.clash[0]].reason_codes if x.clash else None
                for cause, w in weights.items():
                    given = form_reasons(cause, x.size is not None, codes)
                    each = scale * w / sum(given.values())
                    for code, n in given.items():
                        self.reasons[x.i, REASON_CODES.index(code)] += each * n

    def merge(self, other: "Crowd") -> None:
        self.lines += other.lines
        self.risk += other.risk
        self.reasons += other.reasons

    def average(self, shelf: Shelf) -> tuple[np.ndarray, np.ndarray]:
        """(chance of a return, shares of the reasons), by product."""
        c = RETURN_ODDS
        category = np.array([CATEGORY_ODDS[p.category] for p in shelf.products])
        bias = np.array([abs(p.fit_bias) * bool(p.sizes) for p in shelf.products])
        logit = c["intercept"] + category + c["defect"] * shelf.defect + c["listing"] * shelf.oversold + c["misfit"] * BIAS_STEPS * bias + 0.3
        plain = 1 / (1 + np.exp(-logit))
        n = len(shelf.subs)
        ratio = (np.bincount(shelf.sub, self.risk, n) + 5 * 0.12) / (np.bincount(shelf.sub, self.lines * plain, n) + 5 * 0.12)
        lean = np.minimum(0.6, plain * ratio[shelf.sub])
        risk = (self.risk + LEAN * lean) / (self.lines + LEAN)
        whole = np.vstack([np.bincount(shelf.sub, self.reasons[:, k], n) for k in range(len(REASON_CODES))]).T + 0.02
        whole /= whole.sum(axis=1, keepdims=True)
        reasons = self.reasons + 2 * whole[shelf.sub]
        return risk, reasons / reasons.sum(axis=1, keepdims=True)


def product_months(shelf: Shelf, crowd: Crowd) -> Iterator[dict[str, Any]]:
    """The rows of `product_months`, by SKU and month."""
    risk, reasons = crowd.average(shelf)
    last = month_index(LAST_DAY)
    for i, p in enumerate(shelf.products):
        rng = stream("market", p.sku)
        level = UNITS * math.exp(UNITS_SPREAD * float(shelf.fame[i])) * (MIDDLING / p.price) ** 0.3 * (2 if p.consumable_days else 1)
        calendar = shelf.calendars[shelf.calendar[i]]
        presents = 0.9 if calendar.december > 2.3 else 0.4 * p.giftable
        newer = shelf.products[shelf.newer[i]].listed_on if i in shelf.newer else None
        for month in range(month_index(max(FIRST_DAY, p.listed_on)), last + 1):
            begin, stop = (d if d and month_index(d) == month else None for d in (p.listed_on, p.discontinued_on))
            if p.discontinued_on and month_index(p.discontinued_on) < month:
                break
            demand, now = _demand(calendar, month, begin, stop, presents)
            rate = level * demand * (1 - math.exp(-(month - month_index(p.listed_on) + 0.7) / LAUNCH_MONTHS))
            if newer and month >= month_index(newer):
                rate *= max(0.15, math.exp(-(month - month_index(newer)) / 3))
            if not (sold := poisson(rng, rate)):
                continue
            returned = binomial(rng, sold, float(risk[i]))
            soon = binomial(rng, returned, now)
            back = {m: n for m, n in ((month, soon), (month + 1, returned - soon)) if n and m <= last}
            why = Counter(rng.choices(REASON_CODES, reasons[i].tolist(), k=sum(back.values()))) if back else {}
            yield {"sku": p.sku, "month": _name(month), "units_sold": sold, "units_returned": sum(back.values()),
                   "reasons": dict(sorted(why.items())), "returned_by_month": {_name(m): n for m, n in back.items()}}  # fmt: skip


def _name(month: int) -> str:
    return month_start(month).isoformat()[:7]


@lru_cache(maxsize=None)
def _back_within(days: float) -> float:
    """Share of returns that arrive within so many days, see `WAIT`."""
    low, high, mode = WAIT
    if days <= low or days >= high:
        return float(days >= high)
    if days <= mode:
        return (days - low) ** 2 / ((high - low) * (mode - low))
    return 1 - (high - days) ** 2 / ((high - low) * (high - mode))


@lru_cache(maxsize=None)
def _demand(calendar: Calendar, month: int, listed: date | None, gone: date | None, presents: float) -> tuple[float, float]:
    """(demand in a month over an average month, share of its returns that arrive before the month is over)."""
    first, after = month_start(month), month_start(month + 1)
    total = soon = 0.0
    for day in (first + timedelta(days=i) for i in range((after - first).days)):
        if (listed and day < listed) or (gone and gone <= day):
            continue
        rate, left, christmas = calendar.on(day_of(day)), (after - day).days, (date(day.year, 12, 26) - day).days
        back = _back_within(left)
        if 3 < christmas < 26:
            back += presents * (_back_within((left - christmas) / (1 - christmas / 40)) - back)
        total, soon = total + rate, soon + rate * back
    return total / 30.4, soon / (total or 1)


def binomial(rng: Any, n: int, p: float) -> int:
    if n * p * (1 - p) > 12:
        return min(n, max(0, round(rng.gauss(n * p, math.sqrt(n * p * (1 - p))))))
    return sum(rng.random() < p for _ in range(n))


def poisson(rng: Any, rate: float) -> int:
    if rate > 15:
        return max(0, round(rng.gauss(rate, math.sqrt(rate))))
    n, left, stop = 0, rng.random(), math.exp(-rate)
    while left > stop:
        n, left = n + 1, left * rng.random()
    return n


def totals(rows: Iterable[dict[str, Any]]) -> tuple[int, int]:
    rows = list(rows)
    return sum(r["units_sold"] for r in rows), sum(r["units_returned"] for r in rows)
