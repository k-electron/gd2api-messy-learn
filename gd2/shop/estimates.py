"""Where the trained models leave their estimates, and how to read them. Needs no ML library, so that reports can use it."""

from __future__ import annotations

import gzip
import hashlib
import json
from pathlib import Path
from typing import Any

from ..schema import DATA_DIR
from .store import FIELDS, STORE_DIR

MODELS_DIR = DATA_DIR / "models"
ESTIMATES = MODELS_DIR / "estimates.json"
CURVE = MODELS_DIR / "curve.json"


def store_hash(store_dir: Path = STORE_DIR) -> str:
    """Of all tables, packed or not. Photos are left out: no trained model sees them."""
    digest = hashlib.sha256()
    for name in FIELDS:
        plain = Path(store_dir) / f"{name}.jsonl"
        content = plain.read_bytes() if plain.exists() else gzip.decompress(plain.with_name(plain.name + ".gz").read_bytes())
        digest.update(f"{name} {len(content)}\n".encode() + content)
    return digest.hexdigest()


def code_hash() -> str:
    """Of the files that decide what the models learn from and how."""
    digest = hashlib.sha256()
    for name in ("store", "listing", "table", "words", "said", "models", "curve"):
        digest.update((Path(__file__).with_name(f"{name}.py")).read_bytes())
    return digest.hexdigest()


def load(path: Path = ESTIMATES, store_dir: Path = STORE_DIR) -> dict[str, Any]:
    """{"meta", "test": {contestant: {checkout_id: p}}, "past": {contestant: {"order_id/line_id": p}}, "past_returned": [keys],
    "past_customer": {key: customer_id}}. The estimates for past lines come from copies that never saw that customer."""
    saved = json.loads(Path(path).read_text(encoding="utf-8"))
    if saved["meta"]["store_hash"] != store_hash(store_dir):
        raise ValueError(f"{path} was built from another version of the store; run python -m gd2.shop.models")
    return saved
