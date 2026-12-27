"""How many past orders does a trained model need to rank the everyday orders as well as Google, which was trained on none of them?

    python -m gd2.shop.curve                      learn from samples of 50 to all settled past lines, write data/models/curve.json
    python -m gd2.shop.curve --run-dir runs/...   the same beside Google's answers, write curve.json into that run

The regression, the GBM and `gbm_text` learn from random samples, 20 per size, and all of them choose their settings inside the sample, on customers
left out. Only the labels are scarce: the figures in the columns, and the vocabulary of the text columns, come from the whole store, since a shop has
those from the first day it looks. Learning needs no truth and no run and is kept in `.gd2/curve/`, so it can be stopped and continued. The true
odds are used for the comparison only.
"""

from __future__ import annotations

import argparse
import json
import time
from collections import Counter
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from ..run import read_meta, write_atomic
from ..schema import ROOT
from . import models
from .estimates import CURVE, store_hash
from .models import RIDGES, Design, Settings, boosted, estimate, fit_logistic, log_loss
from .store import STORE_DIR, load_store
from .table import Array, Table
from .table import build as build_table
from .words import Words, customer_folds

SIZES = (50, 100, 200, 500, 1_000, 2_000, 5_000, 10_000, 20_000, 50_000, 100_000, 200_000)  # and all; larger ones than there are fall away
DRAWS = 20
LEAST = 2  # a sample needs this many returned and this many kept lines
CAREFUL = 5_000  # up to this size settings are judged on 5 groups of customers in turn, above it on one of the 5
MODELS = ("regression", "gbm", "gbm_text")
GRID = tuple(Settings(leaves, rows, 0.2, 10.0, 0.05, codes=codes, trees=1500) for leaves, rows, codes in
             ((2, 5, False), (4, 5, False), (4, 20, False), (8, 20, False), (8, 100, True), (15, 100, True), (31, 100, True)))  # fmt: skip
N_BOOT = 1000
CLOSE = 0.002  # an interval that ends this near zero could have fallen on either side with other random numbers
CACHE = ROOT / ".gd2" / "curve"


# --- learning -----------------------------------------------------------------------------------------


def sample(returned: Array, size: int, draw: int) -> Array:
    """Places of one random sample. Drawn again while it holds too few returned or too few kept lines."""
    rng = np.random.default_rng((models.SEED, size, draw))
    while True:
        rows = np.sort(rng.choice(len(returned), size, replace=False))
        if LEAST <= returned[rows].sum() <= size - LEAST:
            return rows


def parts_of(customers: Array, hit: Array) -> list[tuple[Array, Array]]:
    """(learn from, judge on), by customers, without parts that hold only one outcome."""
    fold = customer_folds(customers, models.FOLDS)
    parts = [(np.flatnonzero(fold != k), np.flatnonzero(fold == k)) for k in range(models.FOLDS if len(hit) <= CAREFUL else 1)]
    return [(a, b) for a, b in parts if len(b) and len(a) and 0 < hit[a].sum() < len(a)]


def learned_trees(frame: pd.DataFrame, known: Array, hit: Array, customers: Array, asked: Array, grid: Sequence[Settings], threads: int) -> tuple[Array, Settings]:
    """The first settings of the grid that no others beat, on customers left out."""
    parts, best = parts_of(customers, hit), None
    for settings in grid:
        if best is not None and settings.min_data_in_leaf * 4 > len(known):
            continue
        fits = [boosted(frame, known[a], hit[a], settings, (known[b], hit[b]), threads=threads) for a, b in parts]
        longest = max(len(m.losses) for m in fits)
        mean = np.average([np.r_[m.losses, np.full(longest - len(m.losses), m.losses[-1])] for m in fits], axis=0, weights=[len(b) for _, b in parts])
        if best is None or mean.min() < best[0] - 1e-9:
            best = mean.min(), replace(settings, trees=int(mean.argmin()) + 1)
    model = boosted(frame, known, hit, best[1], threads=threads)
    return estimate([model], frame, asked, best[1]), best[1]


def learned_regression(frame: pd.DataFrame, known: Array, hit: Array, customers: Array, asked: Array) -> tuple[Array, float]:
    design = Design(frame, known)
    x, parts, loss = design(frame, known), parts_of(customers, hit), dict.fromkeys(RIDGES, 0.0)
    for a, b in parts:
        start = None
        for ridge in sorted(RIDGES, reverse=True):
            model = fit_logistic(x[a], hit[a], ridge, start)
            start = model.weights
            loss[ridge] += log_loss(model.predict(x[b]), hit[b]) * len(b)
    ridge = min(loss, key=lambda r: (loss[r], -r))
    return fit_logistic(x, hit, ridge).predict(design(frame, asked)), ridge


def learn(table: Table, words: Words, size: int, draw: int, grid: Sequence[Settings] = GRID, threads: int = 0) -> dict[str, Any]:
    """The three models trained on one sample: their estimates for all test orders."""
    rows, returned = table.settled()
    at = sample(returned, size, draw)
    known, hit, customers = rows[at], returned[at], table.customers[rows[at]]
    line, ridge = learned_regression(table.frame, known, hit, customers, table.test)
    trees, settings = learned_trees(table.frame, known, hit, customers, table.test, grid, threads)
    joined, w = models._with_words(table.frame, words, known, hit, table.test)
    reader, text_settings = learned_trees(joined, w.rows, hit, customers, w.asked, grid, threads)
    return {"regression": line, "gbm": trees, "gbm_text": reader, "returns": int(hit.sum()), "ridge": ridge, "leaves": settings.num_leaves, "trees": settings.trees,
            "text_leaves": text_settings.num_leaves, "text_trees": text_settings.trees}  # fmt: skip


def learn_all(store_dir: Path, cache: Path = CACHE, sizes: Sequence[int] = SIZES, draws: int = DRAWS, grid: Sequence[Settings] = GRID, threads: int = 0,
              say: Callable[[str], Any] = lambda text: None) -> tuple[list[str], dict[int, list[dict[str, Any]]]]:  # fmt: skip
    """(checkout_ids, by size what `learn` gives for each draw). All lines can be drawn in one way only, so that is trained once."""
    folder = Path(cache) / store_hash(store_dir)[:16]
    folder.mkdir(parents=True, exist_ok=True)
    table = build_table(load := load_store(store_dir))
    whole = len(table.settled()[0])
    words, out = None, {}
    for size in [*(s for s in sizes if s < whole), whole]:
        out[size] = []
        for draw in range(1 if size == whole else draws):
            path = folder / f"{size}-{draw}.npz"
            if not path.exists():
                words = words or Words(load, table)
                began = time.time()
                with (half := path.with_name(f".{path.name}.tmp")).open("wb") as f:
                    np.savez_compressed(f, **learn(table, words, size, draw, grid, threads))
                half.replace(path)
                say(f"{size:,} lines, sample {draw + 1}: {time.time() - began:.0f} s")
            with np.load(path) as saved:
                out[size].append({k: saved[k] if saved[k].ndim else saved[k].item() for k in saved.files})
    return [table.keys[i] for i in table.test], out


# --- measures, for all resamples of the customers at once -----------------------------------------------
#
# `counts` says how often each order (column) is in each resample (row).


def ranks(xs: Array, counts: Array) -> Array:
    """The rank of each order in each resample; ties share the middle rank."""
    order = np.argsort(xs, kind="stable")
    starts = np.flatnonzero(np.r_[True, np.diff(xs[order]) != 0])
    held = np.add.reduceat(counts[:, order], starts, axis=1)
    middle = np.cumsum(held, axis=1) - held + (held + 1) / 2
    out = np.empty(counts.shape)
    out[:, order] = np.repeat(middle, np.diff(np.r_[starts, len(xs)]), axis=1)
    return out


def centred(xs: Array, counts: Array) -> Array:
    r = ranks(xs, counts)
    return r - (counts * r).sum(axis=1, keepdims=True) / counts.sum(axis=1, keepdims=True)


def rank_correlation(xs: Array, target: Array, counts: Array) -> Array:
    """0 where one of the two is the same for every order: such an estimate ranks nothing."""
    a, b = centred(xs, counts), centred(target, counts)
    spread = np.sqrt((counts * a * a).sum(axis=1) * (counts * b * b).sum(axis=1))
    return np.divide((counts * a * b).sum(axis=1), spread, out=np.zeros(len(counts)), where=spread > 1e-9)


def area(xs: Array, hits: Array, counts: Array) -> Array:
    pos = (counts * hits).sum(axis=1)
    neg = counts.sum(axis=1) - pos
    return ((counts * hits * ranks(xs, counts)).sum(axis=1) - pos * (pos + 1) / 2) / np.maximum(pos * neg, 1)


def resamples(customers: Sequence[str], n_boot: int, seed: int = models.SEED, whole: bool = True) -> Array:
    """How often each order is in each resample of the customers. With `whole` the first row is the orders as they are."""
    names, whose = np.unique(np.asarray(customers), return_inverse=True)
    drawn = np.random.default_rng(seed).multinomial(len(names), np.full(len(names), 1 / len(names)), size=n_boot)[:, whose.ravel()].astype(float)
    return np.concatenate([np.ones((1, len(whose))), drawn]) if whole else drawn


# --- the comparison -------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Everyday:
    keys: list[str]
    odds: Array
    returned: Array
    counts: Array

    def measure(self, name: str, p: Array) -> Array:
        """The value first, then its value on every resample."""
        return rank_correlation(p, self.odds, self.counts) if name == "spearman" else area(p, self.returned, self.counts)


MEASURES = ("spearman", "auroc")


def against(got: Array, google: Array) -> dict[str, Any]:
    """One size: `got` holds a row for each sample. The interval lets the customers and the sample of past lines vary together, since a shop has only one."""
    low, high = np.quantile(got[:, 1:] - google[1:], (0.025, 0.975))
    return {"value": float(got[:, 0].mean() - google[0]), "ci": [float(low), float(high)]}


def compare(keys: Sequence[str], learned: Mapping[int, Sequence[Mapping[str, Any]]], truth: Mapping[str, Mapping[str, Any]], google: Mapping[str, float] | None = None, n_boot: int = N_BOOT) -> dict[str, Any]:
    """curve.json without its meta. `google`: its chance of a return for each everyday order."""
    at = [i for i, k in enumerate(keys) if truth[k]["set"] == "everyday"]
    chosen = [keys[i] for i in at]
    if google is not None and (missing := [k for k in chosen if k not in google]):
        raise ValueError(f"{len(missing)} everyday orders have no answer from Google, such as {missing[0]}")
    odds, returned = (np.array([float(truth[k][f]) for k in chosen]) for f in ("p_return", "returned"))
    counts = resamples([truth[k]["person_id"] for k in chosen], n_boot) if google is not None else np.ones((1, len(at)))
    world = Everyday(chosen, odds, returned, counts)
    theirs = {m: world.measure(m, np.array([google[k] for k in chosen])) for m in MEASURES} if google is not None else None
    sizes, curves = sorted(learned), {}
    for model in MODELS:
        curves[model] = []
        for size in sizes:
            draws = learned[size]
            got = {m: np.array([world.measure(m, d[model][at]) for d in draws]) for m in MEASURES}
            curves[model].append({"n": size, "returns": round(float(np.mean([d["returns"] for d in draws])), 1), "draws": len(draws)} | {m: got[m][:, 0].round(5).tolist() for m in MEASURES}
                                 | {"minus_google": {m: against(got[m], theirs[m]) for m in MEASURES} if theirs else None})  # fmt: skip
    return {
        "sizes": sizes, "draws": max(len(d) for d in learned.values()), "orders": len(at), "google": {m: float(v[0]) for m, v in theirs.items()} if theirs else None, "curves": curves,
        "reading": {name: {m: read(sizes, [r["minus_google"][m] for r in rows]) for m in MEASURES} for name, rows in curves.items()} if theirs else None,
        "chosen": [{"n": s, "ridge": _often(learned[s], "ridge"), "leaves": _often(learned[s], "leaves"), "trees": float(np.median([d["trees"] for d in learned[s]])),
                    "text_leaves": _often(learned[s], "text_leaves"), "text_trees": float(np.median([d["text_trees"] for d in learned[s]]))} for s in sizes],
    }  # fmt: skip


def _often(draws: Sequence[Mapping[str, Any]], key: str) -> dict[str, int]:
    return {str(k): n for k, n in sorted(Counter(d[key] for d in draws).items())}


def read(sizes: Sequence[int], found: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Up to where Google is clearly ahead, where the averages cross, and from where the model is clearly ahead.

    "Up to" holds at every smaller size too, and "from" at every larger one. What does not fit that pattern is in `note`."""
    behind, ahead = [d["ci"][1] < 0 for d in found], [d["ci"][0] > 0 for d in found]
    first = next((i for i, b in enumerate(behind) if not b), len(sizes))  # Google is clearly ahead at all sizes before this one
    last = next((i for i in reversed(range(len(sizes))) if not ahead[i]), -1) + 1  # the model from this one on
    crossed = [i for i in range(1, len(sizes)) if (found[i - 1]["value"] < 0) != (found[i]["value"] < 0)]
    notes = [f"{who} is also clearly ahead at {', '.join(f'{s:,}' for s in stray)}, but not at all {side} sizes" for who, side, stray in (
        ("Google", "smaller", [s for i, s in enumerate(sizes) if behind[i] and i >= first]),
        ("the model", "larger", [s for i, s in enumerate(sizes) if ahead[i] and i < last])) if stray]  # fmt: skip
    if close := [s for s, d in zip(sizes, found) if min(map(abs, d["ci"])) < CLOSE]:
        notes.append(f"too close to call at {', '.join(f'{s:,}' for s in close)}: the interval ends within {CLOSE} of zero")
    if len(crossed) > 1:
        notes.append(f"the averages cross {len(crossed)} times")
    return {"google_clearly_ahead_up_to": sizes[first - 1] if first else None, "averages_cross_between": [sizes[crossed[0] - 1], sizes[crossed[0]]] if len(crossed) == 1 else None,
            "model_clearly_ahead_from": sizes[last] if last < len(sizes) else None} | ({"note": "; ".join(notes)} if notes else {})  # fmt: skip


def main() -> None:
    parser = argparse.ArgumentParser(description="The learning curve of the trained models, alone or beside a finished run. Needs pip install -e '.[ml]'")
    parser.add_argument("--run-dir", type=Path, help="a finished live run")
    parser.add_argument("--store", type=Path, default=STORE_DIR)
    parser.add_argument("--truth", type=Path, default=models.TRUTH)
    parser.add_argument("--draws", type=int, default=DRAWS)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    google = {k: a["returned"] for k, a in models.answers(args.run_dir).items()} if args.run_dir else None
    keys, learned = learn_all(args.store, draws=args.draws, say=lambda text: print(text, flush=True))
    made = {"meta": {"store_hash": store_hash(args.store), "run": args.run_dir and args.run_dir.name, "mock": read_meta(args.run_dir).get("mock") if args.run_dir else None}}
    made |= compare(keys, learned, models.true_odds(args.truth), google)
    out = args.out or (args.run_dir / CURVE.name if args.run_dir else CURVE)
    out.parent.mkdir(parents=True, exist_ok=True)
    write_atomic(out, json.dumps(made, indent=1) + "\n")
    print(out)
    for name, rows in made["curves"].items():
        print(f"\n{name}" + (f": {made['reading'][name]['spearman']}" if google else ""))
        for r in rows:
            versus = "" if not google else "  {value:+.3f} [{ci[0]:+.3f}, {ci[1]:+.3f}]".format(**r["minus_google"]["spearman"])
            print(f"{r['n']:>8,}  {np.mean(r['spearman']):.3f} ({np.quantile(r['spearman'], 0.1):.3f}-{np.quantile(r['spearman'], 0.9):.3f}){versus}")


if __name__ == "__main__":
    main()
