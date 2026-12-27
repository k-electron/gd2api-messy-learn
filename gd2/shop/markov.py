"""Markov chains for the shop, and the tools that check generated data against the intended chain. Standard library only.

    chain = Chain("mood", ("calm", "angry"), {"calm": {"calm": .9, "angry": .1}, "angry": {"calm": .3, "angry": .7}},
                  by={"act": {"refuse": {"*": {"angry": 1.2}}}},      # added to log weight when act == "refuse"
                  slope={"temper": {"calm": {"angry": 2.0}}})         # added to log weight, times the value of `temper`
    chain.step(rng, "calm", act="refuse", temper=0.4)

Rows are probabilities and must sum to 1. Covariates then multiply them, and the row is scaled back to 1.
A state in `durations` lasts a drawn number of steps instead of a memoryless one (semi-Markov), and must not lead to itself.
"""

from __future__ import annotations

import math
from bisect import bisect_right
from collections import Counter, defaultdict
from collections.abc import Callable, Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from itertools import accumulate
from random import Random
from typing import Any

Row = Mapping[str, float]
Matrix = Mapping[str, Row]
Duration = Callable[[Random], int]
Adjust = Callable[[str, dict[str, float], Mapping[str, Any]], Mapping[str, float]]
ANY = "*"


class ChainError(ValueError):
    pass


# --- durations -------------------------------------------------------------------------------------------------------

def fixed(steps: int) -> Duration:
    return lambda rng: steps


def geometric(mean: float) -> Duration:
    """The memoryless wait, for comparison."""
    if mean < 1:
        raise ChainError("a mean duration is at least 1")
    if mean == 1:
        return lambda rng: 1
    scale = math.log1p(-1 / mean)
    return lambda rng: 1 + int(math.log(1.0 - rng.random()) / scale)


def lognormal(median: float, sigma: float, low: int = 1, high: int | None = None) -> Duration:
    """Long-tailed spells: jobs, homes, marriages."""
    def draw(rng: Random) -> int:
        steps = max(low, 1, round(median * math.exp(rng.gauss(0, sigma))))
        return min(steps, high) if high else steps
    return draw


def table(weights: Mapping[int, float]) -> Duration:
    """An empirical distribution: {steps: weight}."""
    if not weights or min(weights) < 1 or min(weights.values()) < 0 or not sum(weights.values()) > 0:
        raise ChainError("durations are at least 1, weights are not negative and not all 0")
    steps, cumulative = list(weights), list(accumulate(weights.values()))
    return lambda rng: steps[min(bisect_right(cumulative, rng.random() * cumulative[-1]), len(steps) - 1)]


# --- the chain -------------------------------------------------------------------------------------------------------

@dataclass
class Chain:
    """See the module's text. `by` is {covariate: {value: {from or "*": {to: log multiplier}}}}, `slope` is
    {covariate: {from or "*": {to: log multiplier per unit}}}. `adjust(state, weights, covariates)` is for what a table cannot say, such as
    forbidding a move: it returns new weights. A move whose base weight is 0 stays impossible whatever `by` and `slope` say."""

    name: str
    states: tuple[str, ...]
    rows: Matrix
    by: Mapping[str, Mapping[Any, Matrix]] = field(default_factory=dict)
    slope: Mapping[str, Matrix] = field(default_factory=dict)
    durations: Mapping[str, Duration] = field(default_factory=dict)
    absorbing: tuple[str, ...] = ()
    adjust: Adjust | None = None
    extra: tuple[str, ...] = ()  # names of covariates that only `adjust` reads

    def __post_init__(self) -> None:
        self.states = tuple(self.states)
        self._known = set(self.by) | set(self.slope) | set(self.extra)
        self._cache: dict[Any, tuple[list[str], list[float]]] = {}
        self._validate()

    def _fail(self, why: str) -> None:
        raise ChainError(f"chain {self.name!r}: {why}")

    def _validate(self) -> None:
        states = set(self.states)
        if len(states) != len(self.states) or not states:
            self._fail("states are empty or repeated")
        if ANY in states:
            self._fail(f"{ANY!r} is reserved")
        for what, names in (("absorbing", self.absorbing), ("rows", self.rows), ("durations", self.durations)):
            if unknown := set(names) - states:
                self._fail(f"unknown states in {what}: {sorted(unknown)}")
        if missing := states - set(self.rows) - set(self.absorbing):
            self._fail(f"no row for {sorted(missing)}")
        for state, row in self.rows.items():
            if state in self.absorbing:
                self._fail(f"{state!r} is absorbing and has a row")
            if unknown := set(row) - states:
                self._fail(f"row {state!r} leads to unknown states {sorted(unknown)}")
            if any(not math.isfinite(w) or w < 0 for w in row.values()):
                self._fail(f"row {state!r} has a weight that is negative or not finite")
            if abs(sum(row.values()) - 1) > 1e-6:
                self._fail(f"row {state!r} sums to {sum(row.values()):.6f}, not 1")
            if state in self.durations and row.get(state, 0) > 0:
                self._fail(f"{state!r} has a drawn duration and must not lead to itself")
        tables = [(f"by {c}={v}", t) for c, values in self.by.items() for v, t in values.items()]
        for where, effects in tables + [(f"slope {c}", t) for c, t in self.slope.items()]:
            for start, row in effects.items():
                if start != ANY and start not in states:
                    self._fail(f"{where}: unknown state {start!r}")
                if unknown := set(row) - states:
                    self._fail(f"{where}: unknown targets {sorted(unknown)}")
                if any(not math.isfinite(w) for w in row.values()):
                    self._fail(f"{where}: an effect is not finite")

    def probabilities(self, state: str, **covariates: Any) -> dict[str, float]:
        """The row of `state` under these covariates. A covariate that is None or not given has no effect; a name that the chain does not
        know is an error. A value without a row in its `by` table does nothing."""
        if state in self.absorbing:
            return {state: 1.0}
        if state not in self.rows:
            self._fail(f"unknown state {state!r}")
        if unknown := covariates.keys() - self._known:
            self._fail(f"unknown covariates {sorted(unknown)}")
        weights = {to: w for to, w in self.rows[state].items() if w > 0}
        logs: dict[str, float] = {}
        for name, value in covariates.items():
            if value is None:
                continue
            if name in self.by and value in self.by[name]:
                self._collect(logs, self.by[name][value], state, 1.0)
            if name in self.slope:
                self._collect(logs, self.slope[name], state, float(value))
        for to, effect in logs.items():
            if to in weights:
                weights[to] *= math.exp(effect)
        if self.adjust:
            weights = {to: w for to, w in self.adjust(state, weights, covariates).items() if w > 0}
        total = sum(weights.values())
        if not total > 0 or not math.isfinite(total):
            self._fail(f"no way out of {state!r} with {covariates}")
        return {to: w / total for to, w in weights.items()}

    @staticmethod
    def _collect(logs: dict[str, float], effects: Matrix, state: str, times: float) -> None:
        for start in (ANY, state):
            for to, effect in effects.get(start, {}).items():
                logs[to] = logs.get(to, 0.0) + times * effect

    def step(self, rng: Random, state: str, *, tally: Tally | None = None, **covariates: Any) -> str:
        """Draw the next state. Rows without numbers and without `adjust` are kept, so that long runs are fast."""
        if state in self.absorbing:
            return state
        if self.adjust or any(name in self.slope for name in covariates):
            row = self.probabilities(state, **covariates)
            targets, cumulative = list(row), list(accumulate(row.values()))
        else:
            key = (state, *sorted(covariates.items(), key=lambda pair: pair[0])) if covariates else state
            if key not in self._cache:
                row = self.probabilities(state, **covariates)
                self._cache[key] = (list(row), list(accumulate(row.values())))
            targets, cumulative = self._cache[key]
        chosen = targets[min(bisect_right(cumulative, rng.random() * cumulative[-1]), len(targets) - 1)]
        if tally is not None:
            tally.add(state, chosen, self.probabilities(state, **covariates))
        return chosen

    def walk(self, rng: Random, start: str, steps: int, covariates: Mapping[str, Any] | Callable[[int, str], Mapping[str, Any]] | None = None,
             tally: Tally | None = None) -> list[str]:
        """The states at times 0..steps, so `steps + 1` of them. Stops early in an absorbing state. `covariates` is a fixed mapping or a
        function of time and state. A state with a duration keeps its place for the drawn time, counted from its entry."""
        if start not in self.states:
            self._fail(f"unknown state {start!r}")
        path, state = [start], start
        left = self._stay(rng, state)
        while len(path) <= steps and state not in self.absorbing:
            if left > 1:
                left -= 1
            else:
                given = covariates(len(path) - 1, state) if callable(covariates) else covariates or {}
                state = self.step(rng, state, tally=tally, **given)
                left = self._stay(rng, state)
            path.append(state)
        return path

    def _stay(self, rng: Random, state: str) -> int:
        return max(1, int(self.durations[state](rng))) if state in self.durations else 1

    def matrix(self, **covariates: Any) -> dict[str, dict[str, float]]:
        """The full square table under these covariates."""
        full = {}
        for state in self.states:
            row = self.probabilities(state, **covariates)
            full[state] = {to: row.get(to, 0.0) for to in self.states}
        return full


# --- estimation ------------------------------------------------------------------------------------------------------

class Tally:
    """Counts of moves, with what the chain expected at each of them. This is how a chain with covariates is checked: every visit adds its
    own expected row."""

    def __init__(self) -> None:
        self.counts: dict[str, Counter[str]] = defaultdict(Counter)
        self.expected: dict[str, defaultdict[str, float]] = defaultdict(lambda: defaultdict(float))

    def add(self, state: str, to: str, probabilities: Row) -> None:
        self.counts[state][to] += 1
        row = self.expected[state]
        for target, p in probabilities.items():
            row[target] += p

    def merge(self, other: Tally) -> None:
        for state, row in other.counts.items():
            self.counts[state].update(row)
        for state, row in other.expected.items():
            for to, value in row.items():
                self.expected[state][to] += value

    def compare(self, min_expected: float = 5.0) -> Comparison:
        return _compare(self.counts, self.expected, min_expected)


def count_moves(sequences: Iterable[Sequence[str]]) -> dict[str, Counter[str]]:
    counts: dict[str, Counter[str]] = defaultdict(Counter)
    for sequence in sequences:
        for a, b in zip(sequence, sequence[1:]):
            counts[a][b] += 1
    return dict(counts)


def estimate(sequences: Iterable[Sequence[str]], states: Sequence[str] | None = None) -> tuple[dict[str, dict[str, float]], dict[str, Counter[str]]]:
    """The transition matrix by counting, and the counts. A state that was never left has an empty row."""
    counts = count_moves(sequences)
    seen = set(counts) | {b for row in counts.values() for b in row}
    names = list(states or sorted(seen))
    if unknown := seen - set(names):
        raise ChainError(f"unknown states in the sequences: {sorted(unknown)}")
    matrix = {}
    for state in names:
        row = counts.get(state, Counter())
        total = sum(row.values())
        matrix[state] = {to: row[to] / total for to in names} if total else {}
    return matrix, counts


@dataclass
class RowCheck:
    state: str
    n: int
    gap: float  # largest absolute difference of a share
    gap_to: str
    chi2: float
    df: int
    p: float


@dataclass
class Comparison:
    """`p` is over all rows together. With covariates the test errs on the side of "no difference"."""

    rows: list[RowCheck]
    gap: float
    where: tuple[str, str]
    chi2: float
    df: int
    p: float
    impossible: list[tuple[str, str, int]]  # moves that were seen but have probability 0


def compare(counts: Mapping[str, Mapping[str, int]], intended: Matrix, min_expected: float = 5.0) -> Comparison:
    """Seen moves against an intended matrix."""
    expected = {}
    for state, row in counts.items():
        if state not in intended:
            raise ChainError(f"no intended row for {state!r}")
        n = sum(row.values())
        expected[state] = {to: n * p for to, p in intended[state].items()}
    return _compare(counts, expected, min_expected)


def _compare(counts: Mapping[str, Mapping[str, int]], expected: Matrix, min_expected: float) -> Comparison:
    rows, impossible = [], []
    for state, seen in counts.items():
        n = sum(seen.values())
        if not n:
            continue
        want = {to: e for to, e in expected[state].items() if e > 0}
        impossible += [(state, to, k) for to, k in seen.items() if k and to not in want]
        gaps = {to: abs(seen.get(to, 0) - want.get(to, 0.0)) / n for to in {*seen, *want}}
        worst = max(sorted(gaps), key=lambda to: gaps[to])
        chi2, cells = _pooled_chi2(seen, want, min_expected)
        rows.append(RowCheck(state, n, gaps[worst], worst, chi2, cells - 1, chi2_tail(chi2, cells - 1)))
    if not rows:
        raise ChainError("nothing to compare")
    widest = max(rows, key=lambda r: r.gap)
    chi2, df = sum(r.chi2 for r in rows), sum(r.df for r in rows)
    return Comparison(rows, widest.gap, (widest.state, widest.gap_to), chi2, df, chi2_tail(chi2, df) if not impossible else 0.0, impossible)


def _pooled_chi2(seen: Mapping[str, int], want: Row, min_expected: float) -> tuple[float, int]:
    """Cells with little expected are pooled; the pool takes in the next smallest cell until it is large enough itself."""
    cells, pool = [], [0.0, 0.0]
    for to, e in sorted(want.items(), key=lambda pair: pair[1]):
        if e < min_expected or 0 < pool[1] < min_expected:
            pool = [pool[0] + seen.get(to, 0), pool[1] + e]
        else:
            cells.append((seen.get(to, 0), e))
    if pool[1]:
        cells.append((pool[0], pool[1]))
    return sum((o - e) ** 2 / e for o, e in cells), len(cells)


@dataclass
class OrderTest:
    g2: float
    df: int
    p: float
    bic_gain: float  # above 0: the second-order chain is worth its extra numbers


def order_test(sequences: Iterable[Sequence[str]]) -> OrderTest:
    """Likelihood ratio of a second-order against a first-order chain. Small p: the state before the last one still matters."""
    triples: Counter[tuple[str, str, str]] = Counter()
    for s in sequences:
        triples.update(zip(s, s[1:], s[2:]))
    n_ij, n_jk, n_j = Counter(), Counter(), Counter()
    for (i, j, k), n in triples.items():
        n_ij[i, j] += n
        n_jk[j, k] += n
        n_j[j] += n
    g2 = 2 * sum(n * math.log(n * n_j[j] / (n_ij[i, j] * n_jk[j, k])) for (i, j, k), n in triples.items())
    before, after = Counter(j for _, j in n_ij), Counter(j for j, _ in n_jk)
    df = sum((before[j] - 1) * (after[j] - 1) for j in n_j)
    total = sum(triples.values())
    return OrderTest(g2, df, chi2_tail(g2, df), g2 - df * math.log(total) if total else 0.0)


def spells(sequences: Iterable[Sequence[str]], censored: bool = False) -> dict[str, Counter[int]]:
    """How long each state lasts: {state: {steps: how often}}. The first and last spell of a sequence are cut off by the window and are left
    out unless `censored`."""
    lengths: dict[str, Counter[int]] = defaultdict(Counter)
    for sequence in sequences:
        runs: list[list[Any]] = []
        for state in sequence:
            if runs and runs[-1][0] == state:
                runs[-1][1] += 1
            else:
                runs.append([state, 1])
        for state, length in runs if censored else runs[1:-1]:
            lengths[state][length] += 1
    return dict(lengths)


def stationary(matrix: Matrix) -> dict[str, float]:
    """The long-run share of each state. Fails if the chain falls apart into several closed parts. For a semi-Markov chain, weight the
    result by the mean durations."""
    names = list(matrix)
    size = len(names)
    # pi (P - I) = 0, with the last equation replaced by sum(pi) = 1.
    rows = [[matrix[names[j]].get(names[i], 0.0) - (i == j) for j in range(size)] + [0.0] for i in range(size - 1)]
    rows.append([1.0] * (size + 1))
    for column in range(size):
        pivot = max(range(column, size), key=lambda r: abs(rows[r][column]))
        if abs(rows[pivot][column]) < 1e-12:
            raise ChainError("no single stationary distribution")
        rows[column], rows[pivot] = rows[pivot], rows[column]
        for r in range(size):
            if r != column and rows[r][column]:
                factor = rows[r][column] / rows[column][column]
                rows[r] = [x - factor * y for x, y in zip(rows[r], rows[column])]
    return {name: max(0.0, rows[i][size] / rows[i][i]) for i, name in enumerate(names)}


def chi2_tail(x: float, df: int) -> float:
    """P(chi-square with df degrees of freedom > x): the regularised upper incomplete gamma function."""
    if df <= 0 or x <= 0:
        return 1.0
    a, x = df / 2, x / 2
    front = math.exp(a * math.log(x) - x - math.lgamma(a))
    if x < a + 1:
        term = total = 1 / a
        n = a
        while abs(term) > abs(total) * 1e-14:
            n += 1
            term *= x / n
            total += term
        return max(0.0, 1 - front * total)
    b = x + 1 - a
    c, d = 1e300, 1 / b
    h = d
    for i in range(1, 10_000):  # Lentz's continued fraction
        an = -i * (i - a)
        b += 2
        d = 1 / ((an * d + b) or 1e-300)
        c = (b + an / c) or 1e-300
        h *= d * c
        if abs(d * c - 1) < 1e-14:
            break
    return min(1.0, front * h)
