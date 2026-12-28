"""Numbers with 95% intervals for the report. Pure: arrays in, numbers out.

A `Sample` redraws customers (or pairs of twins) with replacement. Every measure is computed on the orders as they are and on each redraw, always
on the same redraws, so a difference between two contestants is the difference of two such series, and its interval allows for both
having rated the same orders.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from functools import lru_cache
from math import sqrt
from typing import Any

import numpy as np

from ..metrics import MIN_BOOTSTRAP_CLUSTERS, SEED, Interval, wilson

DRAWS = 2000
CHUNK = 400_000  # numbers handled at once
CLIP = 0.001  # likelihoods are held within 0.1% and 99.9% before a logarithm is taken
EDGES = np.array([0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.6, 0.8, 1])  # ranges of likelihood; each holds its lower edge, the last one both


@dataclass(frozen=True)
class Stat:
    """`series[0]` is the measured value, the rest are the values on the redraws (none if there are too few customers)."""

    series: np.ndarray
    least: Interval | None = None  # the interval is at least this wide

    @property
    def value(self) -> float | None:
        return float(self.series[0]) if np.isfinite(self.series[0]) else None

    @property
    def ci(self) -> Interval | None:
        known = self.series[1:][np.isfinite(self.series[1:])]
        if self.value is None or not len(known) or len(known) < 0.9 * (len(self.series) - 1):
            return None
        low, high = map(float, np.percentile(known, (2.5, 97.5)))
        return (min(low, self.least[0]), max(high, self.least[1])) if self.least else (low, high)

    def __sub__(self, other: Stat) -> Stat:
        return Stat(self.series - other.series)

    def side(self, of: float = 0.0) -> int:
        """1 or -1 when the whole interval lies above or below `of`, else 0."""
        ci = self.ci
        return 0 if ci is None else 1 if ci[0] > of else -1 if ci[1] < of else 0


@lru_cache(maxsize=8)
def _redraws(clusters: int, draws: int, seed: int) -> np.ndarray:
    drawn = np.random.default_rng(seed).multinomial(clusters, np.full(clusters, 1 / clusters), size=draws) if draws else np.zeros((0, clusters))
    return np.vstack([np.ones(clusters), drawn]).astype(np.uint16)


class Sample:
    """How often each customer, with all of his or her orders, is in each redraw. Row 0 is the sample itself."""

    def __init__(self, clusters: Sequence[Any] | np.ndarray, draws: int = DRAWS, seed: int = SEED) -> None:
        names, self.at = np.unique(np.asarray(clusters), return_inverse=True)
        self.n, self.clusters = len(self.at), len(names)
        self.times = _redraws(self.clusters, draws if self.clusters >= MIN_BOOTSTRAP_CLUSTERS else 0, seed)

    def each(self, measure: Callable[[np.ndarray], np.ndarray]) -> np.ndarray:
        """`measure` gets redraws x orders and gives one value (or one row) per redraw. In parts that fit into the processor's cache."""
        step = max(1, CHUNK // max(1, self.n))
        parts = range(0, len(self.times), step)
        return np.concatenate([measure(self.times[k : k + step, self.at].astype(float)) for k in parts])

    def by_cluster(self, table: np.ndarray) -> np.ndarray:
        return np.column_stack([np.bincount(self.at, column, self.clusters) for column in table.T])

    def sums(self, table: np.ndarray) -> np.ndarray:
        """Totals of each column over the orders in each redraw: `each` for whatever only adds up, and much faster."""
        per_cluster, step = self.by_cluster(table), max(1, CHUNK // max(1, self.clusters))
        return np.concatenate([self.times[k : k + step].astype(float) @ per_cluster for k in range(0, len(self.times), step)])

    def mean(self, xs: np.ndarray, weights: np.ndarray | None = None) -> Stat:
        weights = np.ones(self.n) if weights is None else np.asarray(weights, float)
        sums = self.sums(np.column_stack([np.asarray(xs, float) * weights, weights]))
        return Stat(_ratio(sums[:, 0], sums[:, 1]))


def _ratio(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(b > 0, a / b, np.nan)


def _ties(xs: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """(order from low to high, for each run of equal values where it begins)."""
    order = np.argsort(xs, kind="stable")
    return order, np.flatnonzero(np.r_[True, np.diff(xs[order]) != 0]) if len(xs) else np.zeros(0, int)


class _Ranker:
    """Rank of each order within each redraw, less one half; equal values share the middle rank."""

    def __init__(self, xs: np.ndarray) -> None:
        self.order, self.begins = _ties(xs)
        self.sizes = np.diff(np.r_[self.begins, len(xs)])

    def __call__(self, times: np.ndarray) -> np.ndarray:
        amount = np.add.reduceat(times[:, self.order], self.begins, axis=1)
        middle = np.cumsum(amount, axis=1) - amount / 2
        out = np.empty_like(times)
        out[:, self.order] = np.repeat(middle, self.sizes, axis=1)
        return out


NOTHING = Stat(np.full(1, np.nan))


def rankings(s: Sample, said: Mapping[str, np.ndarray], odds: np.ndarray, returned: np.ndarray) -> dict[str, dict[str, Stat]]:
    """`rank`: Spearman correlation with the true odds. Somebody who says the same of every order ranks nothing and gets 0.
    `auroc`: the chance that an order that came back was rated above one that did not."""
    if not s.n:
        return {k: {"rank": NOTHING, "auroc": NOTHING} for k in said}
    rank_odds, rankers = _Ranker(odds), [_Ranker(xs) for xs in said.values()]

    def measure(times: np.ndarray) -> np.ndarray:
        total, truth = times.sum(axis=1), rank_odds(times)
        half = total**3 / 4  # the middle ranks always average total / 2
        weighted = times * truth
        spread = np.einsum("ij,ij->i", weighted, truth) - half
        back = times[:, returned]
        n_back = back.sum(axis=1)
        out = []
        for ranker in rankers:
            mine = ranker(times)
            own = np.einsum("ij,ij,ij->i", times, mine, mine) - half
            shared = np.einsum("ij,ij->i", weighted, mine) - half
            ranks = np.where(own > 1e-9 * half, shared / np.sqrt(np.maximum(own * spread, 1e-300)), 0.0)
            out.append(np.where(spread > 1e-9 * half, ranks, np.nan))
            out.append(_ratio(np.einsum("ij,ij->i", back, mine[:, returned]) - n_back**2 / 2, n_back * (total - n_back)))
        return np.column_stack(out)

    found = s.each(measure)
    return {name: {"rank": Stat(found[:, 2 * k]), "auroc": Stat(found[:, 2 * k + 1])} for k, name in enumerate(said)}


def captures(s: Sample, xs: np.ndarray, worth: np.ndarray, shares: Sequence[float]) -> list[Stat]:
    """Share of all `worth` (returns, or expected returns) among the orders rated riskiest, for each of `shares` of all orders.
    Of equally rated orders at the limit, a part counts."""
    if not s.n:
        return [NOTHING for _ in shares]
    order, begins = _ties(-xs)

    def measure(times: np.ndarray) -> np.ndarray:
        times = times[:, order]
        start, rows = np.zeros((len(times), 1)), np.arange(len(times))
        seen = np.hstack([start, np.cumsum(np.add.reduceat(times, begins, axis=1), axis=1)])
        got = np.hstack([start, np.cumsum(np.add.reduceat(times * worth[order], begins, axis=1), axis=1)])
        out = []
        for part in shares:
            limit = part * seen[:, -1]
            after = np.clip((seen < limit[:, None]).sum(axis=1), 1, seen.shape[1] - 1)
            a, b = seen[rows, after - 1], seen[rows, after]
            out.append(_ratio(got[rows, after - 1] + _ratio(limit - a, b - a) * (got[rows, after] - got[rows, after - 1]), got[:, -1]))
        return np.column_stack(out)

    found = s.each(measure)
    return [Stat(found[:, k]) for k in range(len(shares))]


def held(ps: np.ndarray) -> np.ndarray:
    return np.clip(ps, CLIP, 1 - CLIP)


def logit(ps: np.ndarray) -> np.ndarray:
    ps = held(ps)
    return np.log(ps / (1 - ps))


def log_loss(s: Sample, ps: np.ndarray, returned: np.ndarray) -> Stat:
    return s.mean(-np.log(np.where(returned, held(ps), 1 - held(ps))))


def range_of(ps: np.ndarray) -> np.ndarray:
    return np.clip(np.searchsorted(EDGES, ps, side="right") - 1, 0, len(EDGES) - 2)


def calibration_gap(s: Sample, ps: np.ndarray, odds: np.ndarray, weights: np.ndarray) -> Stat:
    """How far average likelihood and average true odds lie apart within each range of likelihood, averaged over orders.

    Never below zero, so chance adds a little: about 0.004 with 6,000 orders, 0.02 with 200."""
    at, off = range_of(ps), (ps - odds) * weights
    table = np.column_stack([np.where(at == b, off, 0.0) for b in range(len(EDGES) - 1)] + [weights])
    sums = s.sums(table)
    return Stat(_ratio(np.abs(sums[:, :-1]).sum(axis=1), sums[:, -1]))


# --- shares ------------------------------------------------------------------------------------------------------------------------------
# When 40 of 40 are right, every redraw is all right too, and its interval shrinks to a point. The Wilson interval does not: it asks which true
# shares could have given this one. So shares, and differences of two on the same pairs, get at least that width.


def independent(s: Sample, xs: np.ndarray, on: np.ndarray) -> float:
    """How many independent orders would say as much about the mean of xs among the orders `on`. Orders of one customer are alike, so it takes fewer."""
    n = float(on.sum())
    misses = np.where(on, xs - (xs @ on) / n, 0.0)
    alone = float(misses @ misses)
    if alone < 1e-12:  # all the same, so nothing shows how alike they are: count customers
        return float(len(np.unique(s.at[on])))
    together = s.by_cluster(misses[:, None])[:, 0]
    return n / max(1.0, float(together @ together) / alone)


def worth(s: Sample, xs: np.ndarray) -> int:
    """`independent` over all orders, as a whole number for a report."""
    return round(independent(s, np.asarray(xs, float), np.ones(s.n, bool))) if s.n else 0


def share(s: Sample, xs: np.ndarray, on: np.ndarray | None = None) -> Stat:
    """Mean of values from 0 to 1, among the orders `on` if given."""
    xs, on = np.asarray(xs, float), np.ones(s.n, bool) if on is None else on
    found = s.mean(xs, on)
    if found.value is None:
        return found
    n = independent(s, xs, on)
    return Stat(found.series, wilson(found.value * n, n))


def share_difference(s: Sample, xs: np.ndarray, ys: np.ndarray) -> Stat:
    """Mean of xs minus mean of ys on the same rows, at least as wide as Newcombe's interval for paired shares (1998, method 10)."""
    a, b = share(s, xs), share(s, ys)
    if a.least is None or b.least is None or a.value is None or b.value is None:
        return a - b
    alike = float(np.corrcoef(xs, ys)[0, 1]) if np.ptp(xs) and np.ptp(ys) else 0.0
    side = lambda x, y: sqrt(max(0.0, x * x - 2 * alike * x * y + y * y))  # noqa: E731
    gap = a.value - b.value
    least = gap - side(a.value - a.least[0], b.least[1] - b.value), gap + side(a.least[1] - a.value, b.value - b.least[0])
    return Stat(a.series - b.series, least)


def extra(s: Sample, ys: np.ndarray, marked: np.ndarray, *alike: np.ndarray) -> Stat:
    """By how much y is higher for the marked rows than for the others at equal values of `alike` (least squares on all of them)."""
    if not marked.any() or marked.all():
        return Stat(np.full(1, np.nan))
    table = np.column_stack([marked.astype(float), np.ones(s.n), *alike])
    k = table.shape[1]
    products = np.column_stack([(table[:, :, None] * table[:, None, :]).reshape(s.n, k * k), table * ys[:, None]])
    sums = s.sums(products)
    left, right = sums[:, : k * k].reshape(-1, k, k), sums[:, k * k :]
    good = np.linalg.cond(left) < 1e12
    out = np.full(len(left), np.nan)
    out[good] = np.linalg.solve(left[good], right[good][..., None])[:, 0, 0]
    return Stat(out)
