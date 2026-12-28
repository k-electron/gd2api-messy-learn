"""Holds the finished shop against the bands of docs/spec.md, "Calibration": `python -m gd2.shop.benchmarks [--dir data]`.

It only measures. A number out of its band is a reason to look at what the personas do (docs/calibration.md), never to correct the odds.
Measured on orders placed up to mid-July 2026: all of them are settled before the first test order, after which a test customer's records stop.
"""

from __future__ import annotations

import argparse
import gzip
import json
from collections import Counter
from collections.abc import Callable
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from ..schema import DATA_DIR
from .goods import load_catalogue

UNTIL, YEAR_FROM = "2026-07-15", "2025-07-15"
DENIED_FOR = {"window": {"window"}, "forbidden": {"hygiene", "opened_food", "final_sale"}, "condition": {"worn", "customer_damage", "incomplete"}}
ACCESSORIES = {"Jewelry & Watches", "Bags & Luggage"}
TOYS = {"Baby & Preschool Toys", "Games & Building Toys", "Games & Puzzles"}
AISLES = {"Clothing & Shoes": "apparel", "Electronics": "electronics", "Home & Kitchen": "home", "Beauty & Health": "beauty", "Pets": "low",
          "Grocery & Household": "low"}  # fmt: skip
OF_FIT = {"wide_feet", "narrow_feet", "tall", "petite", "between_sizes", "small_hands", "big_head"}
SAID_AS = {"defect": "damaged", "not_as_described": "not_as_described", "regret": "changed_mind", "clash": "changed_mind", "spare": "changed_mind"}

BANDS: list[tuple[str, str, str, float, float, str]] = [  # id, group, title, low, high, basis
    ("returned_lines", "overall", "Completed returns, share of order lines", 0.13, 0.17, "judged"),
    ("returned_value", "overall", "Completed returns, share of sales value", 0.16, 0.20, "sourced"),
    ("attempted_lines", "overall", "Attempts to return, share of order lines", 0.145, 0.19, "worked_out"),
    ("not_sent", "overall", "Approved but never sent, share of approved", 0.04, 0.08, "judged"),
    ("contacted", "overall", "Returns with a conversation, share of returns", 0.35, 0.45, "judged"),
    ("photos", "overall", "Emails and chats about a return that hold a photo", 0.20, 0.30, "judged"),
    ("denied", "denied", "Denied, share of attempts", 0.04, 0.06, "worked_out"),
    ("denied_window", "denied", "Denied because it was too late", 0.28, 0.42, "sourced"),
    ("denied_forbidden", "denied", "Denied because such goods cannot go back", 0.23, 0.37, "sourced"),
    ("denied_condition", "denied", "Denied for its condition: worn, damaged, incomplete", 0.28, 0.42, "judged"),
    ("apparel", "category", "Clothing and shoes, share of lines returned", 0.22, 0.28, "worked_out"),
    ("electronics", "category", "Electronics", 0.10, 0.14, "worked_out"),
    ("accessories", "category", "Jewelry, watches, bags", 0.08, 0.12, "worked_out"),
    ("home", "category", "Home and furniture", 0.08, 0.12, "judged"),
    ("beauty", "category", "Beauty and health", 0.035, 0.065, "worked_out"),
    ("low", "category", "Pets, toys and grocery", 0.03, 0.08, "judged"),
    ("fit", "reason", "Does not fit", 0.25, 0.35, "judged"),
    ("damaged", "reason", "Damaged or defective", 0.20, 0.30, "judged"),
    ("not_as_described", "reason", "Not as described", 0.11, 0.19, "judged"),
    ("changed_mind", "reason", "Changed mind, or unsuitable at home", 0.15, 0.25, "judged"),
    ("other", "reason", "Other: late, price, a present", 0.05, 0.15, "judged"),
    ("heaviest", "returners", "Heaviest 10% of a year's returners, share of its returns", 0.20, 0.30, "sourced"),
]


@dataclass
class Row:
    id: str
    group: str
    title: str
    value: float
    low: float
    high: float
    n: int
    basis: str

    @property
    def passes(self) -> bool:
        return self.low <= self.value <= self.high


def read(path: Path) -> list[dict[str, Any]]:
    packed = path.with_name(path.name + ".gz")
    text = gzip.decompress(packed.read_bytes()).decode() if packed.exists() else path.read_text(encoding="utf-8")
    return [json.loads(x) for x in text.splitlines()]


def aisle(category: str, subcategory: str) -> str | None:
    """The groups for which docs/research.md names a rate."""
    return "accessories" if subcategory in ACCESSORIES else "low" if subcategory in TOYS else AISLES.get(category)


def why(line: dict[str, Any], sized: bool) -> str:
    """The true cause in the words of the surveys. A second size, or feet too wide for the shoe, is a matter of fit."""
    cause = line["cause"]
    if cause.startswith("misfit") or (cause == "spare" and sized) or (cause == "clash" and OF_FIT & set(line["clash"])):
        return "fit"
    return SAID_AS.get(cause, "other")


def share(part: float, whole: float) -> float:
    return round(part / whole, 4) if whole else 0.0


def measure(folder: Path) -> dict[str, Any]:
    store, hidden = folder / "store", folder / "hidden"
    products = load_catalogue()
    sold = {(o["order_id"], x["line_id"]): (o["customer_id"], o["ordered_at"], x) for o in read(store / "orders.jsonl") if o["ordered_at"] < UNTIL
            for x in o["lines"]}  # fmt: skip
    cases = {k: r for r in read(store / "returns.jsonl") if (k := (r["order_id"], r["line_id"])) in sold}
    known = {k: x for x in read(hidden / "lines.jsonl") if (k := (x["order_id"], x["line_id"])) in sold}
    goods = {k: products[x["sku"]] for k, x in known.items()}
    aisles = {k: aisle(p.category, p.subcategory) for k, p in goods.items()}
    back = {k for k, r in cases.items() if r["returned_at"]}
    denied = {k for k, r in cases.items() if r["outcome"] == "refused"}
    unsent = {k for k, r in cases.items() if r["outcome"] == "not_sent"}

    def value(keys: Any) -> float:
        return sum(sold[k][2]["unit_price"] * sold[k][2]["qty"] for k in keys)

    reasons = Counter(why(known[k], sold[k][2]["size"] is not None) for k in back)
    noes = Counter(known[k]["denied"] for k in denied)
    year = sorted(Counter(sold[k][0] for k in back if sold[k][1] >= YEAR_FROM).values(), reverse=True)
    talks = [t for t in read(store / "conversations.jsonl") if t["topic_code"] == "return" and (t["order_id"], t["line_id"]) in sold]
    written = [t for t in talks if t["channel"] != "phone"]

    parts: dict[str, tuple[float, float]] = {
        "returned_lines": (len(back), len(sold)), "returned_value": (value(back), value(sold)), "attempted_lines": (len(cases), len(sold)),
        "contacted": (sum(cases[k]["via"] != "form" for k in back), len(back)), "photos": (sum(any(m["photos"] for m in t["messages"]) for t in written), len(written)),
        "denied": (len(denied), len(cases)), "not_sent": (len(unsent), len(cases) - len(denied)), "heaviest": (sum(year[: round(len(year) / 10)]), sum(year)),
    }  # fmt: skip
    parts |= {f"denied_{name}": (sum(noes[k] for k in group), len(denied)) for name, group in DENIED_FOR.items()}
    for name in ("apparel", "electronics", "accessories", "home", "beauty", "low"):
        parts[name] = sum(aisles[k] == name for k in back), sum(a == name for a in aisles.values())
    parts |= {name: (reasons[name], len(back)) for name in ("fit", "damaged", "not_as_described", "changed_mind", "other")}
    rows = [Row(name, group, title, share(*parts[name]), low, high, len(sold) if name == "returned_value" else round(parts[name][1]), basis)
            for name, group, title, low, high, basis in BANDS]  # fmt: skip

    wanted = [x for x in known.values() if x["wanted"]]
    often = [c for c, n in Counter(c for c, _, _ in sold.values()).items() if n >= 10]
    returners = {sold[k][0] for k in back}
    categories = Counter(p.category for p in goods.values())
    also = {
        "attempted_value": share(value(cases), value(sold)),
        "wanted_but_never_asked": share(sum(not (x["returned"] or x["denied"] or x["unsent"]) for x in wanted), len(wanted)),
        "never_returned_with_10_lines_or_more": share(sum(c not in returners for c in often), len(often)),
        "orders_with_a_return": share(len({k[0] for k in back}), len({k[0] for k in sold})),
        "denied_in_a_conversation": share(sum(cases[k]["via"] != "form" for k in denied), len(denied)),
        "return_conversations_denied": share(sum((t["order_id"], t["line_id"]) in denied for t in talks), len(talks)),
        "clash_lines": share(sum(bool(x["clash"]) for x in known.values()), len(sold)),
        "denied_for": {k: share(n, len(denied)) for k, n in sorted(noes.items())},
        "causes": {k: share(n, len(back)) for k, n in sorted(Counter(known[k]["cause"] for k in back).items())},
        "outcomes": {k: share(n, len(cases)) for k, n in sorted(Counter(r["outcome"] for r in cases.values()).items())},
        "categories": {c: share(sum(goods[k].category == c for k in back), n) for c, n in sorted(categories.items())},
    }
    return {"people": len(read(store / "customers.jsonl")), "lines": len(sold), "rows": rows, "also": also}


def show(found: dict[str, Any], say: Callable[[str], Any] = print) -> None:
    say(f"{found['people']:,} customers, {found['lines']:,} settled order lines")
    for r in found["rows"]:
        say(f"{'in ' if r.passes else 'OUT'} {r.title:58} {r.value:6.1%}  band {r.low:.1%} to {r.high:.1%}  n {r.n:,}  {r.basis}")
    for name, value in found["also"].items():
        say(f"    {name}: {value}")


def main() -> None:
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--dir", type=Path, default=DATA_DIR, help="holds store/ and hidden/")
    args.add_argument("--seed", type=int, default=1, help="the population's seed, for the record")
    a = args.parse_args()
    found = measure(a.dir)
    show(found)
    record = {"seed": a.seed, **found, "rows": [asdict(r) for r in found["rows"]]}
    (a.dir / "hidden" / "benchmarks.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
