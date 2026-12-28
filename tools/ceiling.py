"""How much could a perfect reader of the conversations gain over the GBM? Reads the hidden truth and prints; writes nothing, and no model uses it.

    python tools/ceiling.py

Only past orders are compared with the truth: test orders are scored once, at the end. Everyday orders run into something told more often than past ones,
so past orders with such a clash are weighted until their share is the same. From the everyday orders only that share is taken.
"""

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from gd2.shop import models, power
from gd2.shop.curve import rank_correlation, resamples
from gd2.shop.estimates import ESTIMATES, load
from gd2.shop.store import STORE_DIR


def main() -> None:
    truth = {r["id"]: r for r in map(json.loads, models.TRUTH.read_text(encoding="utf-8").splitlines())}
    past = power.orders(load(ESTIMATES, STORE_DIR), models.TRUTH, "past")
    told = {k: len(set(r["clash"]) & set(r["told"])) for k, r in truth.items()}
    here = np.array([told[k] > 0 for k in past.keys])
    effect = np.array([truth[k]["terms"]["clash"] * told[k] / max(1, len(truth[k]["clash"])) for k in past.keys])
    share = np.mean([told[k] > 0 for k, r in truth.items() if r["set"] == "everyday"])
    weight = np.where(here, share / here.mean(), (1 - share) / (1 - here.mean()))
    line = {name: models.logit(p) for name, p in past.p.items()}
    line |= {"gbm_tables, clashes known": line["gbm_tables"] + effect, "gbm, clashes known": line["gbm"] + effect}
    print(f"{len(here):,} past orders, {here.sum()} run into something told ({here.mean():.2%}; everyday orders {share:.2%}). Ranking score, and difference to gbm.")
    for title, w in (("as they are", np.ones(len(here))), ("weighted to the everyday share", weight)):
        counts = resamples(past.customers, 2000) * w
        score = {name: rank_correlation(x, past.odds, counts) for name, x in line.items()}
        print(title)
        for name, s in score.items():
            low, high = np.quantile((s - score["gbm"])[1:], (0.025, 0.975))
            print(f"  {name:<27}{s[0]:.4f}  {s[0] - score['gbm'][0]:+.4f} [{low:+.4f}, {high:+.4f}]")


if __name__ == "__main__":
    main()
