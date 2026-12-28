"""The trained contestants and the reference lines: regression, GBM, GBM on the tables alone, GBM told the facts, and GBM + Google.

The GBM learns from the tables (table.py) and from conversations turned into columns (words.py, and said.py for facts found by rule). `gbm_tables` is the same without
the conversations. The regression stays on the tables, as the simple baseline.

    python -m gd2.shop.models               train on the store, write data/models/estimates.json
    python -m gd2.shop.models --columns     on past orders only: what do the columns made from conversations add?
    python -m gd2.shop.models --look SET    compare the saved estimates with the truth (SET: past, everyday, twin)

Everything that learns, learns from lines whose outcome the shop knew before the first test order. Only two functions read `data/hidden/`:
`facts_told`, for the reference line `gbm_facts`, and `true_odds`, for scoring. Training calls neither of them.

Importing this file needs no ML library; everything but `answers` needs the extra `ml`.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import pickle
import time
from collections.abc import Callable, Iterable, Mapping, Sequence
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass, replace
from functools import partial, wraps
from importlib.metadata import version
from itertools import count
from pathlib import Path
from threading import Lock
from typing import TYPE_CHECKING, Any

from ..run import answered, load_run, write_atomic
from ..schema import DATA_DIR, ROOT
from .estimates import ESTIMATES, code_hash, load, store_hash
from .store import STORE_DIR, load_store

try:
    import numpy as np
except ImportError:  # reports only read files
    np = None  # type: ignore[assignment]
if TYPE_CHECKING:
    import pandas as pd

    from .table import Array, Table
    from .words import Words

TRUTH = DATA_DIR / "hidden" / "truth.jsonl"
SEED = 1
FOLDS = 5  # for estimates of past lines from copies that never saw the customer
BAG = 3  # boosters that share the final settings and are averaged
WINDOWS = 4  # stretches of the last year on which settings are judged
WINDOW_DAYS = 90
CACHE = ROOT / ".gd2" / "models"  # finished stages of a training run
RUNGS = ((1 / 8, 6), (1 / 3, 3))  # share of the customers that settings are first tried on, and how many go on
MOST_TREES, PATIENCE = 3000, 100
CLIP = 0.001  # chances are moved this far from 0 and 1 before taking the logit
RIDGES = (30.0, 100.0, 300.0, 1000.0, 3000.0, 10_000.0, 30_000.0)
STACK_RIDGES = (0.3, 1.0, 3.0, 10.0, 30.0, 100.0)
CONTESTANTS = ("regression", "gbm", "gbm_tables", "gbm_facts", "product_rate")


def logit(p: Any) -> Array:
    p = np.clip(np.asarray(p, dtype=float), CLIP, 1 - CLIP)
    return np.log(p / (1 - p))


def sigmoid(z: Array) -> Array:
    return 1 / (1 + np.exp(-np.clip(z, -35, 35)))


def log_loss(p: Array, hit: Array) -> float:
    p = np.clip(p, 1e-6, 1 - 1e-6)
    return float(-np.log(np.where(hit, p, 1 - p)).mean())


# --- logistic regression ----------------------------------------------------------------------------


@dataclass(frozen=True)
class Logistic:
    mean: Array
    sd: Array
    weights: Array  # per standard deviation, the intercept first

    def predict(self, x: Array) -> Array:
        return sigmoid(np.concatenate([self.weights[0] + standard(x[i : i + 20_000], self.mean, self.sd) @ self.weights[1:] for i in range(0, max(1, len(x)), 20_000)]))


def standard(x: Array, mean: Array, sd: Array) -> Array:
    """Values beyond 6 standard deviations are pulled in: a straight line should not follow them."""
    return np.clip((np.asarray(x, dtype=float) - mean) / sd, -6, 6)


def fit_logistic(x: Array, hit: Array, ridge: float, start: Array | None = None, steps: int = 25) -> Logistic:
    """Newton's method, with a penalty on standardised weights and none on the intercept."""
    x, hit = np.asarray(x), np.asarray(hit, dtype=float)
    mean = x.mean(axis=0, dtype=float)
    sd = np.sqrt(sum(((x[i : i + 20_000] - mean) ** 2).sum(axis=0) for i in range(0, len(x), 20_000)) / len(x))  # x.std() would copy all of x
    sd = np.where(sd < 1e-9, 1.0, sd)
    width = x.shape[1] + 1
    penalty = np.full(width, float(ridge))
    penalty[0] = 1e-6
    weights = np.zeros(width) if start is None else start.copy()
    for _ in range(steps):
        gradient, curvature = -penalty * weights, np.diag(penalty)
        for i in range(0, len(x), 20_000):
            z = np.concatenate([np.ones((len(x[i : i + 20_000]), 1)), standard(x[i : i + 20_000], mean, sd)], axis=1)
            p = sigmoid(z @ weights)
            gradient += z.T @ (hit[i : i + 20_000] - p)
            half = (z * np.sqrt(p * (1 - p))[:, None]).astype(np.float32)  # steers the steps only, the gradient decides where they end
            curvature += half.T @ half
        step = np.linalg.solve(curvature, gradient)
        weights = weights + step
        if np.abs(step).max() < 1e-5:
            break
    return Logistic(mean, sd, weights)


class Design:
    """The table in the form that a regression needs: a column for each code, long-tailed amounts on a log scale, gaps filled with the
    average and marked. What to do with a column is decided on the rows that are learned from."""

    def __init__(self, frame: pd.DataFrame, rows: Array) -> None:
        from .table import KINDS

        self.kinds, self.amounts, seen = {}, [], set()
        for name in frame.columns:
            values = frame[name].to_numpy()[rows]
            if name in KINDS:
                level, count = np.unique(values, return_counts=True)
                self.kinds[name] = level[count >= max(20, len(rows) // 2000)]
                continue
            there = ~np.isnan(values)
            if not there.any() or np.ptp(values[there]) == 0 and there.all():
                continue
            low, high = values[there].min(), values[there].max()
            long = low >= 0 and high > 10
            gaps = (~there).tobytes()
            marked = not there.all() and gaps not in seen
            seen.add(gaps)
            self.amounts.append((name, long, float((np.log1p(values[there]) if long else values[there]).mean(dtype=float)), marked))

    def __call__(self, frame: pd.DataFrame, rows: Array) -> Array:
        width = sum(1 + marked for *_, marked in self.amounts) + sum(map(len, self.kinds.values()))
        out, columns = np.empty((len(rows), width), np.float32, order="F"), count()
        for name, long, mean, marked in self.amounts:
            values = frame[name].to_numpy()[rows]
            gap = np.isnan(values)
            out[:, next(columns)] = np.where(gap, mean, np.log1p(np.maximum(values, 0)) if long else values)
            if marked:
                out[:, next(columns)] = gap
        for name, levels in self.kinds.items():
            values = frame[name].to_numpy()[rows]
            for level in levels:
                out[:, next(columns)] = values == level
        return out


def regression(frame: pd.DataFrame, rows: Array, hit: Array, asked: Array, ridge: float) -> Array:
    design = Design(frame, rows)
    return fit_logistic(design(frame, rows), hit, ridge).predict(design(frame, asked))


# --- boosted trees ------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Settings:
    """Named as in LightGBM, except `codes`: whether names (category, brand and the like) are offered as such, beside their figures."""

    num_leaves: int = 15
    min_data_in_leaf: int = 100
    feature_fraction: float = 0.2  # columns drawn for each tree
    lambda_l2: float = 10.0
    learning_rate: float = 0.04
    bagging_fraction: float = 0.7
    codes: bool = True
    trees: int = MOST_TREES


GRID = tuple(Settings(leaves, rows, columns, l2, codes=codes) for leaves, rows, columns, l2, codes in (
    (4, 100, 0.2, 10, True), (8, 100, 0.2, 10, True), (15, 100, 0.2, 10, True), (31, 100, 0.2, 10, True), (63, 200, 0.2, 30, True),
    (8, 100, 0.05, 10, True), (15, 100, 0.05, 10, True), (31, 200, 0.05, 30, True), (8, 100, 0.6, 10, True), (15, 300, 0.6, 100, True),
    (15, 500, 0.2, 100, True), (31, 1000, 0.1, 100, True), (8, 100, 0.2, 10, False), (15, 100, 0.2, 10, False), (31, 300, 0.1, 30, False),
))  # fmt: skip


def matrix(frame: pd.DataFrame, rows: Array, names: Sequence[str]) -> Array:
    """These rows and columns, without a copy of the whole table on the way."""
    out = np.empty((len(rows), len(names)), np.float32, order="F")
    for j, name in enumerate(names):
        out[:, j] = frame[name].to_numpy()[rows]
    return out


def dataset(frame: pd.DataFrame, rows: Array, hit: Array, codes: bool, reference: Any = None) -> Any:
    """Rows of the table as LightGBM wants them. Binning is most of the work, so one is used for many settings."""
    import lightgbm

    from .table import KINDS

    names = columns_for(frame, codes)
    return lightgbm.Dataset(matrix(frame, rows, names), np.asarray(hit, dtype=float), reference=reference, params=dict(_FIXED), categorical_feature=[names.index(k) for k in KINDS if k in names]).construct()


# LightGBM writes into the params that it is given, so hand it copies.
_FIXED = {"objective": "binary", "metric": "binary_logloss", "bagging_freq": 1, "deterministic": True, "force_row_wise": True, "num_threads": 1, "verbosity": -1,
          "cat_smooth": 50, "cat_l2": 30, "min_data_per_group": 100, "max_bin": 127, "feature_pre_filter": False}  # fmt: skip


def boosted(data: Any, settings: Settings, watch: Any = None, seed: int = SEED) -> Any:
    """A LightGBM booster, the same for the same input. With `watch` it stops 100 trees after the lowest log loss there and keeps the losses in `.losses`.
    One thread each: many boosters side by side are faster than one with many threads, by far on a busy machine."""
    import lightgbm

    params = _FIXED | {k: v for k, v in asdict(settings).items() if k not in ("trees", "codes")} | {"seed": seed}
    if watch is None:
        return lightgbm.train(params, data, settings.trees)
    losses: dict[str, Any] = {}
    model = lightgbm.train(params, data, settings.trees, valid_sets=[watch],
                           callbacks=[lightgbm.early_stopping(PATIENCE, verbose=False), lightgbm.record_evaluation(losses)])  # fmt: skip
    model.losses = losses["valid_0"]["binary_logloss"]
    return model


def side_by_side(function: Callable[..., Any], *items: Iterable[Any], workers: int = 0) -> list[Any]:
    """Like map. Threads will do, since training runs outside Python."""
    with ThreadPoolExecutor(workers or os.cpu_count()) as pool:
        return list(pool.map(function, *items))


def columns_for(frame: pd.DataFrame, codes: bool) -> list[str]:
    from .table import KINDS

    return [c for c in frame.columns if codes or c not in KINDS]


def estimate(models: Sequence[Any], frame: pd.DataFrame, rows: Array, settings: Settings) -> Array:
    """The average of the boosters, on the logit scale."""
    return average(models, matrix(frame, rows, columns_for(frame, settings.codes)), settings)


def average(models: Sequence[Any], x: Array, settings: Settings) -> Array:
    return sigmoid(np.mean([m.predict(x, raw_score=True, num_iteration=settings.trees, num_threads=1) for m in models], axis=0))


# --- choosing settings on the past --------------------------------------------------------------------


@dataclass(frozen=True)
class Window:
    """Settings are judged on `asked`: the lines that one group of customers ordered in some months. `rows` is what the shop could learn
    from when those months began, without these customers."""

    rows: Array
    hit: Array
    asked: Array
    truth: Array


def windows(table: Table, count: int = WINDOWS, days: int = WINDOW_DAYS) -> list[Window]:
    """The last year of settled lines in equal stretches, each with another group of customers."""
    from .table import DAY, SETTLED
    from .words import customer_folds

    group = customer_folds(table.customers, count, seed=2)
    end = table.cutoff - SETTLED * DAY
    out = []
    for i in range(count):
        start = end - (count - i) * days * DAY
        rows, hit = table.settled(start)
        keep = group[rows] != i
        later, truth = table.settled(since=start)
        here = (table.at[later] < start + days * DAY) & (group[later] == i)
        out.append(Window(rows[keep], hit[keep], later[here], truth[here]))
    return out


def choose_settings(frames: Sequence[Any], parts: Sequence[Window], grid: Sequence[Settings] = GRID, workers: int = 0) -> tuple[Settings, list[dict[str, Any]], Array]:
    """The settings and number of trees with the lowest log loss over all windows (the first of the grid if level), everything tried, and the winner's estimates.
    Instead of a table, `frames` may hold a function that makes it and its window. Tables are made one at a time and dropped once binned, and the boosters of a
    window share its data. That, and few windows at once, saves memory."""
    making, threads = Lock(), workers or os.cpu_count() or 1
    at_once = max(1, threads // len(grid))

    def one(frame: Any, w: Window) -> tuple[list[Any], dict[bool, Array]]:
        data, asked = {}, {}
        with making:
            if callable(frame):
                frame, w = frame()
            for codes in sorted({s.codes for s in grid}):
                known = dataset(frame, w.rows, w.hit, codes)
                data[codes] = known, dataset(frame, w.asked, w.truth, codes, known)
                asked[codes] = matrix(frame, w.asked, columns_for(frame, codes))
            del frame
        return side_by_side(lambda s: boosted(data[s.codes][0], s, data[s.codes][1]), grid, workers=max(1, threads // at_once)), asked

    by_window, sizes = side_by_side(one, frames, parts, workers=at_once), [len(w.asked) for w in parts]
    tried, best = [], None
    for i, settings in enumerate(grid):
        curves = [models[i].losses for models, _ in by_window]
        longest = max(map(len, curves))
        mean = np.average([np.r_[c, np.full(longest - len(c), c[-1])] for c in curves], axis=0, weights=sizes)
        done = replace(settings, trees=int(mean.argmin()) + 1)
        tried.append(asdict(done) | {"log_loss": round(float(mean.min()), 6)})
        if best is None or mean.min() < best[0] - 1e-9:
            best = mean.min(), done, i
    _, settings, i = best
    return settings, tried, np.concatenate([average([models[i]], asked[settings.codes], settings) for models, asked in by_window])


def choose_by_halving(make: Callable[[Sequence[Window]], Sequence[Any]], parts: Sequence[Window], customers: Array, grid: Sequence[Settings] = GRID, workers: int = 0,
                      rungs: Sequence[tuple[float, int]] = RUNGS) -> tuple[Settings, list[dict[str, Any]], Array]:  # fmt: skip
    """Successive halving: all settings learn from few customers, the best of them from more, and the last few from all. `make` gives the frames for windows."""
    from .words import customer_folds

    place, tried = customer_folds(customers, 24, seed=3), []
    for share, keep in rungs:
        if len(grid) <= keep:
            continue
        some = [replace(w, rows=w.rows[inside], hit=w.hit[inside]) for w in parts for inside in [place[w.rows] < 24 * share]]
        _, now, _ = choose_settings(make(some), some, grid, workers)
        tried += [t | {"customers": round(share, 3)} for t in now]
        best = sorted(range(len(grid)), key=lambda i: now[i]["log_loss"])[:keep]
        grid = tuple(grid[i] for i in sorted(best))
    settings, now, p = choose_settings(make(parts), parts, grid, workers)
    return settings, tried + [t | {"customers": 1} for t in now], p


def choose_ridge(frame: pd.DataFrame, parts: Sequence[Window], ridges: Sequence[float] = RIDGES, workers: int = 0) -> tuple[float, list[dict[str, Any]], Array]:
    def one(w: Window) -> dict[float, Array]:
        design, start, out = Design(frame, w.rows), None, {}
        known, asked = design(frame, w.rows), design(frame, w.asked)
        for ridge in sorted(ridges, reverse=True):
            model = fit_logistic(known, w.hit, ridge, start)
            start = model.weights
            out[ridge] = model.predict(asked)
        return out

    by_window = side_by_side(one, parts, workers=min(workers or os.cpu_count(), 2))  # each holds a matrix of its own, of half a gigabyte
    found = {r: np.concatenate([w[r] for w in by_window]) for r in ridges}
    truth = np.concatenate([w.truth for w in parts])
    tried = [{"ridge": r, "log_loss": round(log_loss(found[r], truth), 6)} for r in ridges]
    best = min(tried, key=lambda t: t["log_loss"])["ridge"]
    return best, tried, found[best]


@dataclass(frozen=True)
class Calibration:
    """Learned on the windows, a year of orders that the models had not seen: chance = sigmoid(shift + slope * logit)."""

    shift: float
    slope: float

    def __call__(self, p: Array) -> Array:
        return sigmoid(self.shift + self.slope * logit(p))


def calibrate(p: Array, hit: Array) -> Calibration:
    m = fit_logistic(logit(p)[:, None], hit, 1e-6)
    slope = float(m.weights[1] / m.sd[0])
    return Calibration(float(m.weights[0] - slope * m.mean[0]), slope)


# --- training -----------------------------------------------------------------------------------------


def one_thread_each(function: Callable[..., Any]) -> Callable[..., Any]:
    """Matrix libraries get one thread inside, so that a result does not depend on the machine and side_by_side is not slowed down."""

    @wraps(function)
    def inside(*args: Any, **more: Any) -> Any:
        # The limit reaches only libraries that are loaded by then.
        import lightgbm, scipy.linalg, sklearn.decomposition, sklearn.feature_extraction.text  # noqa: E401, F401
        from threadpoolctl import threadpool_limits

        with threadpool_limits(1):
            return function(*args, **more)

    return inside


def kept(folder: Path | None, name: str, make: Callable[[], Any]) -> Any:
    """What `make` gives, from the folder if it is there already."""
    if folder is None:
        return make()
    path = folder / f"{name}.pickle"
    if not path.exists():
        folder.mkdir(parents=True, exist_ok=True)
        half = path.with_suffix(".tmp")
        half.write_bytes(pickle.dumps(make()))
        half.replace(path)
    return pickle.loads(path.read_bytes())  # noqa: S301  (written by this function)


@one_thread_each
def build(store_dir: Path = STORE_DIR, grid: Sequence[Settings] = GRID, ridges: Sequence[float] = RIDGES, bag: int = BAG, workers: int = 0, say=lambda *a: None, cache: Path | None = None) -> dict[str, Any]:  # noqa: ANN001
    """Everything in estimates.json but `gbm_facts`. Reads the store only. With `cache`, a run that was stopped goes on after the last finished stage."""
    from . import table as tables
    from .words import Words, customer_folds

    began = time.time()
    tell = lambda text: say(f"{time.time() - began:6.0f} s  {text}")  # noqa: E731
    store = load_store(store_dir, photos=False)
    table = tables.build(store)
    frame, (rows, hit), test = table.frame, table.settled(), table.test
    past = np.array([table.row_of["/".join(k)] for k in store.past], dtype=int)
    if set(table.customers[past]) & set(table.customers[test]):
        raise ValueError("a customer is in both the test and the past set")
    if not np.isin(past, rows).all():
        raise ValueError("a past line was not settled before the first test order")
    tell(f"table: {frame.shape[1]} columns, {len(rows):,} settled lines, {hit.mean():.1%} came back")
    words = Words(store, table)
    del store  # the text of all conversations
    tell("words read")

    parts = windows(table)
    truth = np.concatenate([w.truth for w in parts])
    folder = cache and Path(cache) / hashlib.sha256(repr((store_hash(store_dir), code_hash(), grid, ridges, bag)).encode()).hexdigest()[:16]
    ridge, ridges_tried, by_line = kept(folder, "regression", lambda: choose_ridge(frame, parts, ridges, workers))
    tell(f"regression: penalty {ridge:g}")
    plain, plain_tried, by_tables = kept(folder, "gbm_tables", lambda: choose_by_halving(lambda some: [frame] * len(some), parts, table.customers, grid, workers))
    tell(f"gbm_tables: {plain}")
    settings, tried, by_gbm = kept(folder, "gbm", lambda: choose_by_halving(lambda some: with_conversations(frame, words, some), parts, table.customers, grid, workers))
    tell(f"gbm: {settings}")
    judged = {"regression": by_line, "gbm": by_gbm, "gbm_tables": by_tables}
    fixes = {name: calibrate(p, truth) for name, p in judged.items()}

    def fit(rows: Array, hit: Array, asked: Array) -> tuple[dict[str, Array], dict[str, float]]:
        """All three, learned from `rows`, for `asked`, and what the GBM gained from each column. One after the other, to save memory."""
        bags = lambda data, s: side_by_side(lambda i: boosted(data, s, seed=SEED + i), range(bag), workers=workers)  # noqa: E731
        out = {"regression": regression(frame, rows, hit, asked, ridge)}
        joined, w = _with_words(frame, words, rows, hit, asked)
        names = columns_for(joined, settings.codes)
        data, wanted = dataset(joined, w.rows, w.hit, settings.codes), matrix(joined, w.asked, names)
        del joined
        trees = bags(data, settings)
        del data
        gain = _importance(trees, names)
        out["gbm"] = average(trees, wanted, settings)
        out["gbm_tables"] = estimate(bags(dataset(frame, rows, hit, plain.codes), plain), frame, asked, plain)
        return out, gain

    final, gain = kept(folder, "final", lambda: fit(rows, hit, test))
    tell("final models")
    held_out = {name: np.zeros(len(past)) for name in final}
    fold = dict(zip(table.customers, customer_folds(table.customers, FOLDS)))
    fold_of_rows, fold_of_past = (np.array([fold[c] for c in table.customers[r]]) for r in (rows, past))
    for k in range(FOLDS):
        mine = fold_of_past == k
        if mine.any():
            others = fold_of_rows != k
            for name, p in kept(folder, f"copy-{k + 1}", lambda: fit(rows[others], hit[others], past[mine]))[0].items():  # noqa: B023
                held_out[name][mine] = p
        tell(f"copy {k + 1} of {FOLDS}")
    came_back = dict(zip(rows, hit))
    keys = lambda at, p: {table.keys[i]: round(float(v), 6) for i, v in zip(at, p)}  # noqa: E731
    rate = frame["product_rate"].to_numpy()
    return {
        "meta": {
            "store_hash": store_hash(store_dir), "code_hash": code_hash(), "seed": SEED, "cutoff": str(np.datetime64(table.cutoff, "s")), "learned_lines": len(rows), "learned_returns": int(hit.sum()),
            "columns": {"tables": frame.shape[1], "words": words.width(("words",)), "said": words.width(("said",))},
            "made_with": {k: version(k) for k in ("lightgbm", "numpy", "pandas", "scikit-learn")},
            "settings": {"regression": {"ridge": ridge}, "gbm": asdict(settings) | {"bag": bag}, "gbm_tables": asdict(plain) | {"bag": bag}},
            "validation": {
                "windows": [{"learned": len(w.rows), "judged": len(w.asked), "returns": int(w.truth.sum())} for w in parts],
                "models": {name: {"log_loss": round(log_loss(p, truth), 6), "log_loss_calibrated": round(log_loss(fixes[name](p), truth), 6), "auroc": round(auroc(p, truth), 5)} for name, p in judged.items()}
                | {"product_rate": {"log_loss": round(log_loss(np.concatenate([rate[w.asked] for w in parts]), truth), 6), "auroc": round(auroc(np.concatenate([rate[w.asked] for w in parts]), truth), 5)}},
                "tried": {"regression": ridges_tried, "gbm": tried, "gbm_tables": plain_tried},
            },
            "calibration": {name: asdict(c) for name, c in fixes.items()}, "importance": gain,
        },
        "test": {name: keys(test, fixes[name](p)) for name, p in final.items()} | {"product_rate": keys(test, rate[test])},
        "past": {name: keys(past, fixes[name](p)) for name, p in held_out.items()} | {"product_rate": keys(past, rate[past])},
        "past_returned": [table.keys[i] for i in past if came_back[i]],
        "past_customer": {table.keys[i]: str(table.customers[i]) for i in past},
    }  # fmt: skip


def _with_words(frame: pd.DataFrame, words: Words, rows: Array, hit: Array, asked: Array, parts: Sequence[str] = ("words", "said")) -> tuple[pd.DataFrame, Window]:
    """A smaller table with the columns from conversations, for `rows` and then `asked`, and where they are in it."""
    import pandas as pd

    both = np.r_[rows, asked]
    joined = pd.concat([frame.iloc[both].reset_index(drop=True), words.columns(rows, hit, asked, parts)], axis=1)
    return joined, Window(np.arange(len(rows)), hit, np.arange(len(rows), len(both)), np.zeros(0, bool))


def with_conversations(frame: pd.DataFrame, words: Words, windows: Sequence[Window], parts: Sequence[str] = ("words", "said")) -> list[Callable[[], tuple[pd.DataFrame, Window]]]:
    """For choose_settings: a function for each window that makes its table."""

    def make(w: Window) -> tuple[pd.DataFrame, Window]:
        joined, here = _with_words(frame, words, w.rows, w.hit, w.asked, parts)
        return joined, replace(here, truth=w.truth)

    return [partial(make, w) for w in windows]


@one_thread_each
def what_columns_add(store_dir: Path = STORE_DIR, settings: Sequence[Settings] = (Settings(), Settings(8, 100, 0.6)), workers: int = 0) -> dict[str, Any]:
    """On the windows of the last year before the test period: the GBM on the tables, with the words, with the facts of said.py, and with both. Differences are in log loss
    per order (below zero: better), with a 95% interval that redraws customers, over all orders and over those with an earlier conversation. Looks at no test order."""
    from . import table as tables
    from .words import Words

    store = load_store(store_dir, photos=False)
    table = tables.build(store)
    words, parts = Words(store, table), windows(table)
    truth, asked = np.concatenate([w.truth for w in parts]), np.concatenate([w.asked for w in parts])
    losses, out = {}, {"orders": len(asked), "with_conversation": int(words.has_text[asked].sum()), "columns": {}, "models": {}}
    for name, some in (("tables", ()), ("words", ("words",)), ("said", ("said",)), ("both", ("words", "said"))):
        chosen, _, p = choose_settings(with_conversations(table.frame, words, parts, some), parts, settings, workers)
        losses[name] = -np.log(np.clip(np.where(truth, p, 1 - p), 1e-6, 1))
        out["columns"][name] = table.frame.shape[1] + words.width(some)
        out["models"][name] = {"log_loss": float(losses[name].mean()), "auroc": auroc(p, truth), "trees": chosen.trees, "leaves": chosen.num_leaves}
        if name != "tables":
            for who, keep in (("all", np.ones(len(asked), bool)), ("with_conversation", words.has_text[asked])):
                out["models"][name][who] = _mean_and_interval((losses[name] - losses["tables"])[keep], table.customers[asked][keep])
    if words.said.shape[1]:
        found = words.said.iloc[parts[-1].rows]
        joined, w = _with_words(table.frame, words, parts[-1].rows, parts[-1].hit, parts[-1].asked, ("said",))
        booster = boosted(dataset(joined, w.rows, w.hit, True), replace(settings[0], trees=300))
        share = _importance([booster], columns_for(joined, True), joined.shape[1])
        out["said"] = {c: {"share_of_gain": share[c], "orders_with_a_value": round(float((found[c].fillna(0) != 0).mean()), 4)} for c in sorted(found, key=lambda c: -share[c])}
    return out


def _mean_and_interval(values: Array, customers: Array, n_boot: int = 2000) -> dict[str, float]:
    names, whose = np.unique(customers, return_inverse=True)
    if not len(names):
        return {"difference": 0.0, "low": 0.0, "high": 0.0}
    total, count = np.bincount(whose, values), np.bincount(whose)
    drawn = np.random.default_rng(SEED).integers(0, len(names), (n_boot, len(names)))
    low, high = np.quantile(total[drawn].sum(axis=1) / count[drawn].sum(axis=1), (0.025, 0.975))
    return {"difference": float(values.mean()), "low": float(low), "high": float(high)}


def _importance(models: Sequence[Any], names: list[str], most: int = 40) -> dict[str, float]:
    gain = np.mean([m.feature_importance("gain") for m in models], axis=0)
    share = gain / max(gain.sum(), 1e-9)
    return {names[i]: round(float(share[i]), 4) for i in np.argsort(-share, kind="stable")[:most]}


def auroc(p: Array, hit: Array) -> float:
    from scipy.stats import rankdata

    hit = np.asarray(hit, dtype=bool)
    n = hit.sum()
    return float((rankdata(p)[hit].sum() - n * (n + 1) / 2) / (n * (len(hit) - n)))


# --- with Google's answers ------------------------------------------------------------------------------

Answers = Mapping[str, Mapping[str, float]]


def answers(run_dir: Path, condition: str = "messy") -> dict[str, dict[str, float]]:
    """{checkout_id or "order_id/line_id": {"returned", "return_risk", "clash"}}, without failed requests."""
    out = {}
    for item_id, result in load_run(run_dir)[1].items():
        name, _, key = item_id.partition(":")
        if name == condition and answered(result):
            given = result.response["answers"]
            out[key] = {q: float(a["noul"] if "noul" in a else a["score"]) for q, a in given.items()}
    return out


def combine(estimates: Mapping[str, Any], past_answers: Answers, test_answers: Answers) -> dict[str, Any]:
    """GBM + Google, and the same formula without Google: two penalised logistic regressions, learned on the past lines that Google answered.
    Inputs are the logit of the GBM's estimate (for past lines from a copy that never saw the customer), the logits of Google's `returned`
    and `clash`, and its `return_risk`."""
    known, asked = sorted(past_answers), sorted(test_answers)
    past, test = estimates["past"]["gbm"], estimates["test"]["gbm"]
    if unknown := [k for k in known if k not in past] + [k for k in asked if k not in test]:
        raise ValueError(f"no estimate of the GBM for {len(unknown)} answered orders, such as {unknown[0]}")
    returned = set(estimates["past_returned"])
    hit = np.array([k in returned for k in known])
    customers = [estimates["past_customer"][k] for k in known]
    questions = [q for q in ("returned", "return_risk", "clash") if all(q in a for a in (*past_answers.values(), *test_answers.values()))]
    scale = lambda q, v: v if q == "return_risk" else float(logit(v))  # noqa: E731
    row = lambda p, a: [float(logit(p)), *(scale(q, a[q]) for q in questions)]  # noqa: E731
    x, z = np.array([row(past[k], past_answers[k]) for k in known]), np.array([row(test[k], test_answers[k]) for k in asked]).reshape(len(asked), 1 + len(questions))
    out: dict[str, Any] = {"meta": {"learned_lines": len(known), "learned_returns": int(hit.sum()), "inputs": ["gbm", *questions]}}
    for name, width in (("gbm_google", x.shape[1]), ("control", 1)):
        model, ridge = stack(x[:, :width], hit, customers)
        out[name] = {k: round(float(p), 6) for k, p in zip(asked, model.predict(z[:, :width]))}
        out["meta"][name] = {"penalty": ridge, "weights": [round(float(w), 5) for w in model.weights], "mean": model.mean.round(5).tolist(), "sd": model.sd.round(5).tolist()}
    return out


def stack(x: Array, hit: Array, customers: Sequence[str]) -> tuple[Logistic, float]:
    """The regression with the penalty that does best on customers left out."""
    from .words import customer_folds

    fold = customer_folds(customers, FOLDS)
    loss = {}
    for ridge in STACK_RIDGES:
        guess = np.zeros(len(hit))
        for k in range(FOLDS):
            if (fold == k).any():
                guess[fold == k] = fit_logistic(x[fold != k], hit[fold != k], ridge).predict(x[fold == k])
        loss[ridge] = log_loss(guess, hit)
    best = min(loss, key=lambda r: (loss[r], r))
    return fit_logistic(x, hit, best), best


# --- the hidden side: a reference line and the scoring ---------------------------------------------------


def facts_told(truth: Path = TRUTH) -> dict[str, tuple[float, float, float, float]]:
    """HIDDEN. Per order: does the listing clash with something this customer had told the shop, with how many such things, with something that has
    ended since, or with what was somebody else's problem? Only for `gbm_facts`."""
    out = {}
    for r in map(json.loads, truth.read_text(encoding="utf-8").splitlines()):
        clash = len(set(r["clash"]) & set(r["told"]))
        out[r["id"]] = float(clash > 0), float(max(0, clash - 1)), float(bool(r["ended"])), float(bool(r["near_miss"]))
    return out


def add_facts(estimates: dict[str, Any], truth: Path = TRUTH) -> dict[str, Any]:
    """Adds `gbm_facts`: what a perfect reader of the conversations could add to the GBM. Learned like GBM + Google, on the past lines, since
    the facts are on record only for past and test orders."""
    from .words import customer_folds

    facts, past, test = facts_told(truth), estimates["past"]["gbm"], estimates["test"]["gbm"]
    known, asked = sorted(past), sorted(test)
    if missing := (past.keys() | test.keys()) - facts.keys():
        raise ValueError(f"{truth} says nothing about {len(missing)} orders, such as {min(missing)}")
    returned = set(estimates["past_returned"])
    hit, customers = np.array([k in returned for k in known]), [estimates["past_customer"][k] for k in known]
    x, z = (np.array([[float(logit(p[k])), *facts[k]] for k in keys]) for keys, p in ((known, past), (asked, test)))
    model, ridge = stack(x, hit, customers)
    fold, held_out = customer_folds(customers, FOLDS), np.zeros(len(known))
    for k in range(FOLDS):
        held_out[fold == k] = fit_logistic(x[fold != k], hit[fold != k], ridge).predict(x[fold == k])
    estimates["test"]["gbm_facts"] = {k: round(float(p), 6) for k, p in zip(asked, model.predict(z))}
    estimates["past"]["gbm_facts"] = {k: round(float(p), 6) for k, p in zip(known, held_out)}
    estimates["meta"]["settings"]["gbm_facts"] = {"ridge": ridge, "weights": [round(float(w), 5) for w in model.weights], "inputs": ["gbm", "clash", "more clashes", "ended", "near miss"]}
    return estimates


def true_odds(truth: Path = TRUTH) -> dict[str, dict[str, Any]]:
    """HIDDEN. {id: {"set", "p_return", "returned", "person_id"}}. Only for scoring."""
    return {r["id"]: {k: r[k] for k in ("set", "p_return", "returned", "person_id")} for r in map(json.loads, truth.read_text(encoding="utf-8").splitlines())}


def evaluate(estimates: Mapping[str, Any], which: str = "past", truth: Path = TRUTH) -> dict[str, dict[str, float]]:
    """Log loss, AUROC and rank correlation with the true odds for each model on one set. The test sets are meant to be scored once, by the report."""
    from scipy.stats import spearmanr

    odds = {k: v for k, v in true_odds(truth).items() if v["set"] == which}
    side = estimates["past" if which == "past" else "test"]
    out = {}
    for name in [c for c in CONTESTANTS if c in side]:
        p, hit, true = (np.array([f(k) for k in sorted(odds)]) for f in (side[name].__getitem__, lambda k: odds[k]["returned"], lambda k: odds[k]["p_return"]))
        out[name] = {"log_loss": log_loss(p, hit), "auroc": auroc(p, hit), "rank": float(spearmanr(p, true)[0]), "mean": float(p.mean()), "came_back": float(hit.mean())}
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Train the shop's models on past orders and save their estimates. Needs pip install -e '.[ml]'")
    parser.add_argument("--store", type=Path, default=STORE_DIR)
    parser.add_argument("--truth", type=Path, default=TRUTH)
    parser.add_argument("--out", type=Path, default=ESTIMATES)
    parser.add_argument("--look", choices=("past", "everyday", "twin"), help="only compare saved estimates with the truth")
    parser.add_argument("--columns", action="store_true", help="only try, on past orders, what the columns made from conversations add")
    parser.add_argument("--workers", type=int, default=0, help="how many models learn side by side, one core each (all cores)")
    args = parser.parse_args()
    if args.columns:
        made = what_columns_add(args.store, workers=args.workers)
        print(f"{made['orders']:,} past orders, {made['with_conversation']:,} of them after a conversation. Difference in log loss to the tables alone, below zero is better.")
        for name, m in made["models"].items():
            versus = "".join(f"  {who}: {m[who]['difference']:+.5f} [{m[who]['low']:+.5f}, {m[who]['high']:+.5f}]" for who in ("all", "with_conversation") if who in m)
            print(f"{name:<7} {made['columns'][name]:>4} columns  log loss {m['log_loss']:.5f}  AUROC {m['auroc']:.4f}{versus}")
        for name, m in made.get("said", {}).items():
            print(f"  {name:<50} {m['share_of_gain']:.2%} of the gain, {m['orders_with_a_value']:.1%} of orders")
        return
    if args.look:
        for name, scores in evaluate(load(args.out, args.store), args.look, args.truth).items():
            print(f"{name:<13}", *(f"{k} {v:.4f}" for k, v in scores.items()), sep="  ")
        return
    made = add_facts(build(args.store, workers=args.workers, say=lambda text: print(text, flush=True), cache=CACHE), args.truth)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    write_atomic(args.out, json.dumps(made, indent=1) + "\n")
    meta = made["meta"]
    print(args.out, json.dumps({k: meta[k] for k in ("settings", "calibration")} | meta["validation"]["models"], indent=1), sep="\n")


if __name__ == "__main__":
    main()
