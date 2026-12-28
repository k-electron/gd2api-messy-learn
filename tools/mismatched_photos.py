"""Lists circumstance photos whose customer describes another picture than the one drawn, and the hard photo-only twins they touch.

    python tools/mismatched_photos.py    # writes docs/reviews/mismatched-photos.json

Reads scenes, words and twins only, never what became of an order. Used to show question 6 without these pairs as well.
"""

from __future__ import annotations

import gzip
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs/reviews/mismatched-photos.json"
RULE = ("The customer writes of a hem or of standing up straight but the photo shows sleeves (hem_drag on a top or coat), of their arm but it shows trouser legs (short_sleeve on pants), "
        "or of wearing the thing but it lies on a bed (tag_tucked).")  # fmt: skip
SAYS = {
    "hem_drag": (("top", "coat"), re.compile(r"\bhem\b|stand up straight", re.IGNORECASE)),
    "short_sleeve": (("pants",), re.compile(r"my arm|arm out", re.IGNORECASE)),
    "tag_tucked": (None, re.compile(r"\bme with (one|it) on", re.IGNORECASE)),
}  # subject -> product families that are drawn otherwise than told (None: all), and the words


def rows(name: str) -> list[dict]:
    path = ROOT / "data" / name
    with gzip.open(path, "rt") if path.suffix == ".gz" else path.open() as f:
        return [json.loads(line) for line in f]


def mismatched(scene: dict, words: str) -> bool:
    if scene["shows"] != "circumstance" or scene["subject"] not in SAYS:
        return False
    families, says = SAYS[scene["subject"]]
    return (families is None or scene["params"]["family"] in families) and bool(says.search(words))


def main() -> None:
    scenes = {s["photo_id"]: s for s in rows("hidden/scenes.jsonl")}
    sent = defaultdict(list)  # customer -> (when, photo) of photos that show a circumstance
    bad = set()
    for talk in rows("store/conversations.jsonl.gz"):
        for m in talk["messages"]:
            for photo in m["photos"]:
                if scenes[photo]["shows"] == "circumstance":
                    sent[talk["customer_id"]].append((m["at"], photo))
                if mismatched(scenes[photo], m["text"]):
                    bad.add(photo)
    orders = {c["checkout_id"]: c for c in rows("store/checkouts.jsonl")}
    pairs = defaultdict(list)
    for t in rows("hidden/truth.jsonl"):
        if t["set"] == "twin" and t["partner"] != "silent":
            c = orders[t["id"]]
            pairs[t["twin_id"]].append((t, [p for at, p in sorted(sent[c["customer_id"]]) if at < c["as_of"]]))
    asked = {k: v for k, v in pairs.items() if any(t["clash"] and t["told_how"] == "photo" for t, _ in v) and all(photos for _, photos in v)}
    latest = sorted(k for k, v in asked.items() if any(photos[-1] in bad for _, photos in v))
    anywhere = sorted(k for k, v in asked.items() if any(bad & {*photos} for _, photos in v))
    out = {
        "rule": RULE,
        "subjects": dict(sorted(Counter(scenes[p]["subject"] for p in bad).items())),
        "photos": sorted(bad),
        "pair_field": "twin_id in data/hidden/truth.jsonl",
        "pairs_are": f"of the {len(asked)} hard pairs told by photo only in which both customers had sent a circumstance photo, those where the latest such photo of either customer is mismatched",
        "pairs": latest,
        "pairs_any_photo": anywhere,
    }
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(len(bad), "photos,", len(latest), "pairs by the latest photo,", len(anywhere), "by any photo, of", len(asked))


if __name__ == "__main__":
    main()
