"""How many orders the live run needs, worked out on the finished store before the first request.

    python -m gd2.shop.power        prints the tables and a recommendation, writes data/models/power.json

Three questions:

1. **Everyday orders.** How many until a true difference of 0.01 in ranking score is found 4 times in 5? The standard error of a difference between
   two contestants is taken from redrawn customers, for invented rivals that agree with the GBM to a chosen degree and rank exactly 0.01 better. The more
   two contestants agree, the fewer orders it takes. No estimate of a trained model for a test order is used: a stand-in that ranks everyday orders as well
   as the GBM ranks past ones takes its place. The pairs of models that we have are compared on past orders.
2. **Past orders.** How many until GBM + Google, with weights learned on them, ranks nearly as well as with the best weights there are? Google's answers
   are invented here too, and what happened is drawn anew from the true odds each time.
3. **Twins.** How large must a share of right pairs be to show, with the pairs there are? No contestant's score is needed: the least certain case is taken.

It reads the truth. It prints and saves only sizes, standard errors and agreement: no order, and no score of a contestant on the test set.
"""

from __future__ import annotations

import argparse
import json
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np

from ..run import write_atomic
from . import models
from .curve import centred, rank_correlation, resamples
from .estimates import ESTIMATES, MODELS_DIR, load
from .models import facts_told, fit_logistic, logit, stack
from .store import STORE_DIR
from .table import Array

EFFECT, POWER = 0.01, 0.8
REACH = 1.959964 + 0.841621  # standard errors between zero and a true difference that is found 4 times in 5
AGREEMENT = (0.5, 0.6, 0.7, 0.8, 0.85, 0.9, 0.95, 0.98, 0.99)
EXPECTED = {"M1": 0.80, "M2": 0.95}  # how far the two may agree, on the careful side. In gd2api-learn: Google and GBM 0.91, GBM + Google and its control 0.99
PAIRS = (("gbm", "gbm_facts"), ("gbm", "gbm_tables"), ("gbm", "regression"), ("gbm", "product_rate"))
FLOORS = {"everyday": 3_000, "past": 6_000}
PAST = (500, 1_000, 2_000, 3_000, 4_000, 6_000, 8_000, 12_000, 16_000)
REGRET = 0.002  # so much ranking score may imperfect weights cost on average, a fifth of the effect. First asked of 19 samples in 20: not even 16,000 orders do that
N_BOOT = 1_000


@dataclass(frozen=True)
class Shared:
    """Noise that the orders of a customer share by half: a stand-in for a rival that misjudges people, not only orders."""

    rng: np.random.Generator
    whose: Array

    def standard_normal(self, n: int) -> Array:
        return 0.5**0.5 * (self.rng.standard_normal(self.whose.max() + 1)[self.whose] + self.rng.standard_normal(n))


@dataclass(frozen=True)
class Orders:
    keys: list[str]
    customers: Array
    odds: Array
    p: dict[str, Array]  # by contestant


def orders(estimates: Mapping[str, Any], truth: Path, which: str) -> Orders:
    odds = {k: v for k, v in models.true_odds(truth).items() if v["set"] == which}
    side = estimates["past" if which == "past" else "test"]
    keys = sorted(odds)
    return Orders(keys, np.array([odds[k]["person_id"] for k in keys]), np.array([odds[k]["p_return"] for k in keys]), {name: np.array([p[k] for k in keys]) for name, p in side.items()})


def spearman(a: Array, b: Array) -> float:
    return float(rank_correlation(a, b, np.ones((1, len(a))))[0])


def needed(error: float, orders: int, effect: float = EFFECT) -> int:
    """Orders for the wanted power, given the standard error with so many orders. It shrinks with the root of their number."""
    return int(np.ceil(orders * (REACH * error / effect) ** 2))


# --- invented rivals ------------------------------------------------------------------------------------


def normal(values: Array) -> Array:
    """The same order on a normal scale; ties share their place."""
    from scipy.stats import norm, rankdata

    return norm.ppf((rankdata(values) - 0.5) / len(values))


def rival(ours: Array, odds: Array, agreement: float, better: float, rng: np.random.Generator) -> Array | None:
    """Estimates (on a normal scale) with this rank correlation to `ours` that rank the orders `better` than `ours` do, on average. None if there are no such."""
    u, t = normal(ours), normal(odds)
    u, t = u / u.std(), t / t.std()
    close = float(np.mean(u * t))
    beyond = (t - close * u) / np.sqrt(max(1 - close**2, 1e-12))  # what the truth holds that `ours` does not know
    noise = rng.standard_normal(len(u))
    target, low, high = spearman(ours, odds) + better, -1.0, 1.0
    for _ in range(18):
        middle = (low + high) / 2
        rest = 1 - agreement**2 - middle**2
        if rest < 0 or spearman(agreement * u + middle * beyond + np.sqrt(rest) * noise, odds) > target:
            low, high = (low, middle) if middle > 0 or rest >= 0 else (middle, high)
        else:
            low = middle
    share = (low + high) / 2
    made = agreement * u + share * beyond + np.sqrt(max(0.0, 1 - agreement**2 - share**2)) * noise
    return made if abs(spearman(made, odds) - target) < 0.002 else None


def errors(pool: Orders, a: Array, b: Array, counts: Array, target: Array) -> float:
    """The standard error of the difference in ranking score. `target`: the centred ranks of the odds in each resample."""
    return float(np.std(_fast(a, target, counts) - _fast(b, target, counts), ddof=1))


def _fast(p: Array, target: Array, counts: Array) -> Array:
    x = centred(p, counts)
    return (counts * x * target).sum(axis=1) / np.sqrt((counts * x * x).sum(axis=1) * (counts * target * target).sum(axis=1))


def numbers(names: Array) -> Array:
    return np.unique(names, return_inverse=True)[1]


def stand_in(truth: Path, which: str, past: Orders, seed: int = models.SEED) -> Orders:
    """The orders of a test set with invented estimates in place of the GBM's, which are not to be scored before the end. They rank as well as the GBM
    ranks past orders, and misjudge customers as much as orders."""
    odds = {k: v for k, v in models.true_odds(truth).items() if v["set"] == which}
    keys = sorted(odds)
    true, customers = np.array([odds[k]["p_return"] for k in keys]), np.array([odds[k]["person_id"] for k in keys])
    close = 2 * np.sin(np.pi / 6 * spearman(past.p["gbm"], past.odds))  # the correlation on a normal scale that belongs to this rank correlation
    made = close * normal(true) + np.sqrt(1 - close**2) * Shared(np.random.default_rng((seed, 99)), numbers(customers)).standard_normal(len(keys))
    return Orders(keys, customers, true, {"gbm": models.sigmoid(made)})


def model_pairs(past: Orders, n_boot: int = N_BOOT, seed: int = models.SEED) -> list[dict[str, Any]]:
    counts = resamples(past.customers, n_boot, seed, whole=False)
    target, n = centred(past.odds, counts), len(past.keys)
    return [{"pair": f"{a} - {b}"} | _row(spearman(past.p[a], past.p[b]), errors(past, past.p[a], past.p[b], counts, target), n) for a, b in PAIRS if a in past.p and b in past.p]


def _row(agreement: float, error: float, orders: int) -> dict[str, Any]:
    return {"agreement": round(agreement, 3), "standard_error": round(error, 5), "found": round(REACH * error, 4), "orders_needed": needed(error, orders)}


def everyday(pool: Orders, n_boot: int = N_BOOT, seed: int = models.SEED) -> dict[str, Any]:
    """For each agreement: the difference found with these orders, and the orders needed with as many for each customer as here, and with one for each."""
    counts, single = (resamples(who, n_boot, seed, whole=False) for who in (pool.customers, np.arange(len(pool.keys))))
    target, alone = centred(pool.odds, counts), centred(pool.odds, single)
    n, ours, whose, rivals = len(pool.keys), pool.p["gbm"], numbers(pool.customers), []
    for agreement in AGREEMENT:
        made = [rival(ours, pool.odds, agreement, EFFECT, Shared(np.random.default_rng((seed, k)), whose)) for k in range(5)]
        if made := [m for m in made if m is not None]:
            one_each = needed(float(np.mean([errors(pool, m, ours, single, alone) for m in made])), n)
            rivals.append(_row(agreement, float(np.mean([errors(pool, m, ours, counts, target) for m in made])), n) | {"needed_one_each": one_each})
    return {"orders": n, "customers": len(set(pool.customers)), "rivals": rivals}


def alike(pool: Orders, a: Array, b: Array) -> float:
    """How alike two orders of one customer are in what they add to the difference in ranking score, as a correlation. Each further order of a customer
    who has k orders is worth less by this much: k orders count as k / (1 + (k - 1) * alike) customers with one."""
    t = normal(pool.odds)
    adds = lambda x: x * t - np.mean(x * t) * (x * x + t * t) / 2  # noqa: E731  (first-order effect of an order on a correlation)
    d = adds(normal(a)) - adds(normal(b))
    d = d - d.mean()
    _, whose, many = np.unique(pool.customers, return_inverse=True, return_counts=True)
    together = np.bincount(whose, d) ** 2 - np.bincount(whose, d * d)
    return float(together.sum() / (many * (many - 1)).sum() / np.mean(d * d))


def clustered(single: int, correlation: float, most: int = 4) -> dict[str, int]:
    """Orders needed when each customer has 1, 2, ... of them, given the number with one each."""
    return {str(k): int(np.ceil(single * (1 + (k - 1) * max(0.0, correlation)))) for k in range(1, most + 1)}


def by_customer(past: Orders, rivals: Sequence[Mapping[str, float]], agreements: Sequence[float] = (0.8, 0.9), draws: int = 8, seed: int = models.SEED) -> list[dict[str, Any]]:
    """Orders needed with 1 to 4 for each customer. How alike the orders of one customer are is taken from past orders, since the everyday set has one each."""
    whose, out = numbers(past.customers), []
    for agreement in agreements:
        made = [rival(past.p["gbm"], past.odds, agreement, EFFECT, Shared(np.random.default_rng((seed, k)), whose)) for k in range(draws)]
        found = [alike(past, r, past.p["gbm"]) for r in made if r is not None]
        if found and np.bincount(whose).max() > 1:
            out.append({"agreement": agreement, "alike": round(float(np.mean(found)), 3), "orders_needed": clustered(at_agreement(rivals, agreement, "needed_one_each"), float(np.mean(found)))})
    return out


def at_agreement(rivals: Sequence[Mapping[str, float]], agreement: float, what: str = "orders_needed") -> int:
    """Orders needed at this agreement, read between the neighbours in the table."""
    known = sorted((r["agreement"], r[what]) for r in rivals)
    return int(np.ceil(np.interp(agreement, *zip(*known))))


def found_share(pool: Orders, size: int, agreement: float, tries: int = 200, n_boot: int = 300, seed: int = models.SEED) -> float:
    """The check: play the experiment out. Customers are drawn until there are so many orders, a rival that is truly 0.01 better answers them, and customers are redrawn as in the
    report. How often does the 95% interval exclude zero, on the right side?"""
    hits, whose = 0, numbers(pool.customers)
    of, lines = np.split(np.argsort(whose, kind="stable"), np.cumsum(np.bincount(whose))[:-1]), np.bincount(whose)
    for k in range(tries):
        rng = np.random.default_rng((seed, k, size))
        made = rival(pool.p["gbm"], pool.odds, agreement, EFFECT, Shared(rng, whose))
        if made is None:
            return float("nan")
        drawn = rng.integers(0, len(of), 1 + int(2 * size / lines.mean()) + 20)
        drawn = drawn[: 1 + int(np.searchsorted(np.cumsum(lines[drawn]), size))]
        at = np.concatenate([of[i] for i in drawn])
        counts = resamples(np.repeat(np.arange(len(drawn)), lines[drawn]), n_boot, seed + k, whole=False)
        target = centred(pool.odds[at], counts)
        hits += np.quantile(_fast(made[at], target, counts) - _fast(pool.p["gbm"][at], target, counts), 0.025) > 0
    return hits / tries


# --- weights of the combination ---------------------------------------------------------------------------


def invented_answers(pool: Orders, told: Array, agreement: float, rng: np.random.Generator) -> Array:
    """Inputs of GBM + Google: the logit of the GBM, and a stand-in for `returned`, `return_risk` and `clash`."""
    general = rival(pool.p["gbm"], pool.odds, agreement, 0.0, rng)
    if general is None:
        raise ValueError(f"no stand-in for Google agrees with the GBM to {agreement}")
    risk = 0.97 * general + np.sqrt(1 - 0.97**2) * rng.standard_normal(len(general))
    clash = np.where(told, rng.normal(1.0, 1.5, len(told)), rng.normal(-2.5, 1.2, len(told)))  # reads well, but not perfectly
    return np.c_[logit(pool.p["gbm"]), 0.8 * general - 1.8, 0.6 + 0.5 * risk, clash]


def weights(past: Orders, facts: Mapping[str, Sequence[float]], sizes: Sequence[int] = PAST, tries: int = 60, agreement: float = 0.85, seed: int = models.SEED) -> list[dict[str, Any]]:
    """Learn on so many past orders, judge on all of them against the best weights, learned from the odds themselves. Customers are drawn with replacement.
    Single weights are not shown: two of Google's answers say nearly the same, so their weights trade places without any harm."""
    told = np.array([facts[k][0] > 0 for k in past.keys])
    names, whose = np.unique(past.customers, return_inverse=True)
    of = [np.flatnonzero(whose == i) for i in range(len(names))]
    lines = np.array([len(r) for r in of])
    x = invented_answers(past, told, agreement, np.random.default_rng(seed))
    limits = [fit_logistic(x, past.odds, ridge) for ridge in models.STACK_RIDGES]
    ranked = [spearman(m.predict(x), past.odds) for m in limits]
    best, limit = max(ranked), logit(limits[int(np.argmax(ranked))].predict(x))
    alone = spearman(past.p["gbm"], past.odds)
    out = []
    for size in sizes:
        lost, moved = [], []
        for k in range(tries):
            rng = np.random.default_rng((seed, k, size))
            order = rng.integers(0, len(names), 1 + int(1.5 * size / lines.mean()) + 20)
            order = order[: 1 + int(np.searchsorted(np.cumsum(lines[order]), size))]
            rows = np.concatenate([of[i] for i in order])
            who = np.repeat(np.arange(len(order)), lines[order]).astype(str)
            model, _ = stack(x[rows], rng.random(len(rows)) < past.odds[rows], who)
            lost.append(best - spearman(model.predict(x), past.odds))
            moved.append(np.sqrt(np.mean((logit(model.predict(x)) - limit) ** 2)))
        out.append({"past_orders": size, "lost_on_average": round(float(np.mean(lost)), 5), "lost_19_of_20": round(float(np.quantile(lost, 0.95)), 5),
                    "estimates_move": round(float(np.mean(moved)), 4), "worse_than_gbm_alone": round(float(np.mean(np.array(lost) > best - alone)), 3)})  # fmt: skip
    return out


# --- twins ------------------------------------------------------------------------------------------------


def twins(truth: Path) -> list[dict[str, Any]]:
    """By group of pairs: the lead over guessing (50%), and over another contestant, that is found 4 times in 5. Two contestants that are right half the time and err
    independently differ on half the pairs. Any agreement makes the difference easier to see."""
    rows = [json.loads(line) for line in Path(truth).read_text(encoding="utf-8").splitlines()]
    sides = [r for r in rows if r["set"] == "twin"]
    told = {r["twin_id"]: r["told_how"] for r in sides if set(r["clash"]) & set(r["told"])}
    hard = {r["twin_id"] for r in sides if r.get("partner") not in (None, "silent")}  # both customers told something that sounds relevant
    photo = {k for k, how in told.items() if how == "photo"}
    lead = lambda n, spread: round(REACH * spread / n**0.5, 4)  # noqa: E731
    return [{"pairs": name, "number": n, "over_guessing": lead(n, 0.5), "over_another": lead(n, 0.5**0.5)}
            for name, n in (("all", len(told)), ("hard", len(hard)), ("told by photo only", len(photo)), ("hard, by photo only", len(hard & photo))) if n]  # fmt: skip


# --- the answer -------------------------------------------------------------------------------------------


def build(estimates: Mapping[str, Any], truth: Path = models.TRUTH, which: str = "everyday", tries: int = 200, past_sizes: Sequence[int] = PAST, redraws: int = 60) -> dict[str, Any]:
    past = orders(estimates, truth, "past")
    pool = past if which == "past" else stand_in(truth, which, past)
    wanted = everyday(pool)
    by_question = {q: at_agreement(wanted["rivals"], a) for q, a in EXPECTED.items()}
    size = max(FLOORS["everyday"], int(np.ceil(max(by_question.values()) / 500) * 500))
    stability = weights(past, facts_told(truth), past_sizes, redraws)
    stable = next((r["past_orders"] for i, r in enumerate(stability) if all(s["lost_on_average"] <= REGRET for s in stability[i:])), None)
    m1 = next(r for r in wanted["rivals"] if r["agreement"] == EXPECTED["M1"])
    smallest = lambda n: round(REACH * m1["standard_error"] * (wanted["orders"] / n) ** 0.5, 4)  # noqa: E731
    return {
        "effect": EFFECT, "power": POWER, "drawn_from": which, "past_orders": len(past.keys), "pairs": model_pairs(past), "everyday": wanted, "expected_agreement": EXPECTED, "needed_by_question": by_question,
        "found_when_played_out": {"orders": size, "agreement": EXPECTED["M1"], "share": found_share(pool, size, EXPECTED["M1"], tries)},
        "smallest_difference_found": {str(n): smallest(n) for n in sorted({1_000, 2_000, 4_000, 8_000, 12_000, 16_000, len(pool.keys), size})},
        "by_customer": by_customer(past, wanted["rivals"]), "past": stability, "twins": twins(truth), "recommendation": {"everyday": size, "past": None if stable is None else max(FLOORS["past"], stable)},
    }  # fmt: skip


def show(made: Mapping[str, Any]) -> str:
    e = made["everyday"]
    head = f"{'compared':<22}{'agreement':>10}{'std. error':>12}{'found':>8}{'needed':>9}"
    row = lambda name, r: f"{name:<22}{r['agreement']:>10.3f}{r['standard_error']:>12.4f}{r['found']:>8.4f}{r['orders_needed']:>9,}"  # noqa: E731
    lines = [f"{e['orders']:,} orders ({made['drawn_from']}) of {e['customers']:,} customers, customers redrawn. Found: the true difference that these orders show 4 times in 5.",
             f"Needed: orders to find {made['effect']} as often, with as many for each customer.", "", head, *(row("invented rival - gbm", r) for r in e["rivals"]), "",
             f"The models we have, on {made['past_orders']:,} past orders:", head, *(row(r["pair"], r) for r in made["pairs"])]  # fmt: skip
    lines += ["", f"Smallest difference found 4 times in 5, by number of everyday orders, at agreement {made['expected_agreement']['M1']}: " + ", ".join(f"{int(n):,}: {d:.3f}" for n, d in made["smallest_difference_found"].items())]
    lines += [f"With 1, 2, 3, 4 orders per customer, agreement {r['agreement']}: " + ", ".join(f"{n:,}" for n in r["orders_needed"].values()) for r in made["by_customer"]]
    p = made["found_when_played_out"]
    lines += [f"Played out with {p['orders']:,} orders at agreement {p['agreement']}: found in {p['share']:.0%} of the tries.", "",
              f"{'past orders':<14}{'lost, mean':>11}{'19 of 20':>10}{'log-odds move by':>18}{'worse than GBM':>16}"]  # fmt: skip
    lines += [f"{r['past_orders']:<14,}{r['lost_on_average']:>11.4f}{r['lost_19_of_20']:>10.4f}{r['estimates_move']:>18.3f}{r['worse_than_gbm_alone']:>16.0%}" for r in made["past"]]
    lines += ["", f"{'twins':<22}{'pairs':>7}{'lead over 50%':>15}{'over another':>14}   (found 4 times in 5, in points)"]
    lines += [f"{r['pairs']:<22}{r['number']:>7,}{100 * r['over_guessing']:>15.1f}{100 * r['over_another']:>14.1f}" for r in made["twins"]]
    want = made["recommendation"]
    past = f"{want['past']:,}" if want["past"] else f"more than {made['past'][-1]['past_orders']:,}"
    return "\n".join([*lines, "", f"Recommendation: {want['everyday']:,} everyday orders and {past} past orders."])


def main() -> None:
    parser = argparse.ArgumentParser(description="How many everyday and past orders the live run needs. Run after gd2.shop.models, before the first request.")
    parser.add_argument("--store", type=Path, default=STORE_DIR)
    parser.add_argument("--truth", type=Path, default=models.TRUTH)
    parser.add_argument("--estimates", type=Path, default=ESTIMATES)
    parser.add_argument("--set", choices=("everyday", "past"), default="everyday", help="the orders that errors are taken from; everyday ones with invented estimates")
    parser.add_argument("--out", type=Path, default=MODELS_DIR / "power.json")
    args = parser.parse_args()
    made = build(load(args.estimates, args.store), args.truth, args.set)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    write_atomic(args.out, json.dumps(made, indent=1) + "\n")
    print(show(made))


if __name__ == "__main__":
    main()
