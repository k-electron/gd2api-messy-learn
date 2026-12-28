"""What a pilot run on past orders shows before the real run starts: does it work, what does it cost, are the answers usable, do the conditions
differ. It does not look at what became of the orders."""

from __future__ import annotations

from collections import Counter
from collections.abc import Mapping, Sequence
from pathlib import Path

import numpy as np

from .client import estimate_tokens
from .run import answered, load_run
from .schema import Result
from .shop import live
from .shop.store import STORE_DIR, load_store


def show(run_dir: Path) -> None:
    meta, results = load_run(run_dir)
    if "recipe" not in meta:
        raise SystemExit(f"{run_dir} is not a run")
    if meta["mock"]:
        print("MOCK: the answers are made up. No figure here is a finding.")
    recipe = meta["recipe"]
    items = live.requests(load_store(recipe["store"] or STORE_DIR), **{k: recipe.get(k) for k in live.SELECTION})
    print("\n".join([*_state(meta, results), *_tokens(items, results), *_answers(results), *_agreement(results)]))


def _state(meta: Mapping, results: Mapping[str, Result]) -> list[str]:
    failures = Counter(r.error for r in results.values() if not answered(r))
    waits = [r.latency_ms for r in results.values() if r.latency_ms is not None]
    out = [f"{meta['answered']:,} of {meta['planned_items']:,} answered, {meta['blocked']} blocked, {meta['errors']} failed; "
           f"{meta['requests_sent']:,} requests sent, so {meta['requests_sent'] - len(results):,} retries"]  # fmt: skip
    out += [f"  {n}x {error}" for error, n in failures.most_common(10)]
    return out + ([f"Seconds per answer: median {np.median(waits) / 1000:.2f}, slowest {max(waits) / 1000:.2f}"] if waits else [])


def _tokens(items: live.Requests, results: Mapping[str, Result]) -> list[str]:
    ratios: dict[str, list[tuple[int, int, int]]] = {}
    for item in items:
        r = results.get(item.id)
        if r and answered(r):
            real = r.response["usage"]["total_input_tokens"]
            ratios.setdefault(item.meta["condition"], []).append((real, live.expected_tokens(item), estimate_tokens(item.request(""))))
    out = ["", "Tokens             mean   real/expected   lowest   highest   highest real/reserved (above 1 would break our cap)"]
    for name, rows in ratios.items():
        real, expected, reserved = np.array(rows, float).T
        out.append(f"  {name:<12}{real.mean():>9,.0f}{real.sum() / expected.sum():>16.3f}{(real / expected).min():>9.3f}{(real / expected).max():>10.3f}{(real / reserved).max():>10.3f}")
    return out


def _by_condition(results: Mapping[str, Result], question: str) -> dict[str, dict[str, float | None]]:
    """{condition: {order: answer}}. None if the answer is not a number in its range."""
    out: dict[str, dict[str, float | None]] = {}
    for r in results.values():
        if answered(r) and (a := r.response["answers"].get(question)):
            value, top = (a.get("noul"), 1) if a["type"] == "noul" else (a.get("score"), 4)
            good = isinstance(value, (int, float)) and 0 <= value <= top
            out.setdefault(r.meta["condition"], {})[r.meta["of"]] = float(value) if good else None
    return out


def _answers(results: Mapping[str, Result]) -> list[str]:
    out = ["", "Answers                         n  unusable  different    mean      5%     25%     50%     75%     95%   at most 0.01 or at least 0.99"]
    for question in ("returned", "return_risk", "clash"):
        for name, rows in _by_condition(results, question).items():
            good = np.array([v for v in rows.values() if v is not None])
            if len(good):
                spread = "".join(f"{x:>8.3f}" for x in (good.mean(), *np.percentile(good, (5, 25, 50, 75, 95))))
                edge = "" if question == "return_risk" else f"{np.mean((good <= 0.01) | (good >= 0.99)):>9.1%}"
                out.append(f"  {question:<12}{name:<12}{len(rows):>7}{len(rows) - len(good):>10}{len(np.unique(good)):>11}{spread}{edge}")
    return out


def _agreement(results: Mapping[str, Result]) -> list[str]:
    out = ["", "Agreement with messy on `returned`                n   rank correlation   95% range        mean difference   mean distance"]
    said = _by_condition(results, "returned")
    talked = {r.meta["of"] for r in results.values() if r.meta["condition"] == "messy" and r.meta.get("conversations")}
    for name, which in (("tables", None), ("tables", talked), ("no_photos", None)):
        a, b = said.get("messy", {}), said.get(name, {})
        both = [k for k in a if a[k] is not None and b.get(k) is not None and (which is None or k in which)]
        if len(both) > 3:
            x, y = np.array([a[k] for k in both]), np.array([b[k] for k in both])
            low, r, high = rank_correlation(x, y)
            label = name + (", customers with conversations" if which is not None else "")
            out.append(f"  {label:<42}{len(both):>7}{r:>13.3f}{low:>13.3f} to {high:.3f}{(x - y).mean():>+16.4f}{np.abs(x - y).mean():>16.4f}")
    return out


def rank_correlation(x: Sequence[float], y: Sequence[float], draws: int = 2000) -> tuple[float, float, float]:
    """Spearman's, as (low, estimate, high) with a bootstrap range."""
    rng, x, y = np.random.default_rng(1), np.asarray(x), np.asarray(y)
    drawn = [_spearman(x[i], y[i]) for i in rng.integers(0, len(x), (draws, len(x)))]
    return float(np.nanpercentile(drawn, 2.5)), _spearman(x, y), float(np.nanpercentile(drawn, 97.5))


def _spearman(x: np.ndarray, y: np.ndarray) -> float:
    a, b = _ranks(x), _ranks(y)
    return float(np.corrcoef(a, b)[0, 1]) if a.std() and b.std() else float("nan")


def _ranks(x: np.ndarray) -> np.ndarray:
    _, where, n = np.unique(x, return_inverse=True, return_counts=True)
    return (np.cumsum(n) - (n - 1) / 2)[where]  # ties share their mean rank
