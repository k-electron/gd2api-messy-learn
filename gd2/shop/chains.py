"""Estimates the Markov chains back from what they generated: `python -m gd2.shop.chains [--dir data/hidden]`.

Every move is compared with the row that applied to it, covariates included, so that people with different rows are never pooled
(docs/research.md, section 2). A gap is the largest difference of a share, over cells whose row was left at least 1,000 times.
A chain fails when such a row is off by more than 0.02 and chance does not explain that row either.
It shows that the code draws what we wrote. It does not show that our chains resemble life.
"""

from __future__ import annotations

import argparse
import gzip
import json
from collections import defaultdict
from collections.abc import Iterable, Iterator
from functools import partial
from pathlib import Path
from typing import Any

from ..schema import DATA_DIR
from .markov import Chain, Comparison, Tally, order_test
from .shopping import CHANNEL_CHAIN, RELATIONSHIP_CHAIN

ENOUGH, WIDEST = 1000, 0.02  # the pass mark of docs/research.md
LIVES = 60_000  # people walked afresh for the life chains
SURE = 0.01  # p-value, divided by the number of chains


def rows(path: Path) -> Iterator[dict[str, Any]]:
    with gzip.open(path, "rt", encoding="utf-8") as f:
        yield from map(json.loads, f)


def tallied(chain: Chain, moves: Iterable[tuple[str, str, dict[str, Any]]]) -> dict[str, Tally]:
    """One tally per stratum, and `all`: every move against its own row."""
    known: dict[Any, dict[str, float]] = {}
    out: dict[str, Tally] = defaultdict(Tally)
    for a, b, given in moves:
        given = {k: v for k, v in given.items() if v not in (None, False)}
        key = a, *sorted(given.items())
        if key not in known:
            known[key] = chain.probabilities(a, **given)
        out["all"].add(a, b, known[key])
        out[", ".join(f"{k}={v}" for k, v in sorted(given.items())) or "plain"].add(a, b, known[key])
    return dict(out)


def report(tally: Tally, sequences: Iterable[list[str]] | None = None) -> dict[str, Any]:
    """Intended and estimated shares per row, the widest gap, and whether chance explains it."""
    out = summary(tally.compare()) | {
        "intended": {a: {b: round(e / sum(row.values()), 4) for b, e in sorted(row.items()) if e} for a, row in sorted(tally.expected.items())},
        "estimated": {a: {b: round(n / sum(row.values()), 4) for b, n in sorted(row.items())} for a, row in sorted(tally.counts.items())},
    }
    if sequences is not None:
        t = order_test(sequences)
        out["second_order"] = {"g2": round(t.g2, 1), "df": t.df, "p": round(t.p, 4), "worth_it": t.bic_gain > 0}
    return out


def summary(found: Comparison) -> dict[str, Any]:
    enough = [r for r in found.rows if r.n >= ENOUGH] or found.rows
    widest = max(enough, key=lambda r: r.gap)
    # With 1,000 departures one standard error is up to 0.016, so 0.02 alone would fail sound chains now and then
    off = [r.state for r in enough if r.gap > WIDEST and r.p < SURE / len(enough)]
    return {
        "moves": sum(r.n for r in found.rows), "gap": round(widest.gap, 4), "where": f"{widest.state} -> {widest.gap_to}", "departures_there": widest.n,
        "chi2": round(found.chi2, 1), "df": found.df, "p": round(found.p, 4), "impossible_moves": len(found.impossible),
        "rows_off": off,
    }  # fmt: skip


def relationship(hidden: Path) -> dict[str, Any]:
    names = ("solved", "problem", "rebuffed")
    people = list(rows(hidden / "relationship.jsonl.gz"))
    moves = ((a, b, dict(zip(names, map(bool, kick))) | {"fickle": p["fickle"] or None})
             for p in people for a, b, kick in zip(p["states"], p["states"][1:], p["kicks"]))  # fmt: skip
    strata = tallied(RELATIONSHIP_CHAIN, moves)
    quiet = [p["states"] for p in people if not p["fickle"] and not any(map(any, p["kicks"]))]
    return _strata(strata, quiet)


def channel(hidden: Path) -> dict[str, Any]:
    return _strata(tallied(CHANNEL_CHAIN, ((r["from"], r["to"], r["given"]) for r in rows(hidden / "channels.jsonl.gz"))))


def counted(name: str, hidden: Path) -> dict[str, Any]:
    """Chains whose rows depend on more than fits in a file: the build adds up the odds of every move as it is drawn."""
    tally = Tally()
    for r in rows(hidden / "moves.jsonl.gz"):
        if r["chain"] != name:
            continue
        if r["n"]:
            tally.counts[r["from"]][r["to"]] = r["n"]
        tally.expected[r["from"]][r["to"]] = r["expected"]
    return _strata({"all": tally})


def _strata(strata: dict[str, Tally], sequences: list[list[str]] | None = None) -> dict[str, Any]:
    out = report(strata.pop("all"), sequences)
    large = {name: t for name, t in strata.items() if sum(sum(c.values()) for c in t.counts.values()) >= ENOUGH}
    if large:
        out["strata"] = {name: {k: v for k, v in report(t).items() if k not in ("intended", "estimated")} for name, t in sorted(large.items())}
    return out


CHAINS = {"relationship": relationship, "channel": channel} | {name: partial(counted, name) for name in ("shopping", "dialogue", "mood", "case")}


def check(hidden: Path) -> dict[str, Any]:
    """The life chains are checked on fresh lives: their rows depend on age, household and more, which people.py adds up while it walks."""
    from .people import check_chains

    out = {name: estimate(hidden) for name, estimate in CHAINS.items()} | {f"life/{name}": summary(found) for name, found in check_chains(LIVES).items()}
    for one in out.values():
        one["passes"] = not one["rows_off"] and one["p"] > SURE / len(out) and not one["impossible_moves"]
    return out


def main() -> None:
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--dir", type=Path, default=DATA_DIR / "hidden")
    hidden = args.parse_args().dir
    found = check(hidden)
    (hidden / "chains.json").write_text(json.dumps(found, indent=1) + "\n")
    for name, one in found.items():
        print(f"{name:16} {one['moves']:>9,} moves  widest gap {one['gap']:.3f} ({one['where']}, n {one['departures_there']:,})  p {one['p']:.3f}"
              f"  {'FAILS' if not one['passes'] else 'passes' if one['gap'] <= WIDEST else 'passes, wider than 0.02 by chance'}")  # fmt: skip


if __name__ == "__main__":
    main()
