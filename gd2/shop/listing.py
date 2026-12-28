"""What a listing says, as columns, without anybody's choice of words: its most frequent words and pairs, the values of its catalogue fields, its amounts by
unit, and how alike two listings are. One row per product, from `store/products` only. Used by table.py and words.py.

Until 2026-12-28 this file held patterns written by hand. Their author had seen the hidden list of circumstances, so they are gone (docs/models.md).
"""

from __future__ import annotations

import re
from collections import Counter
from collections.abc import Mapping
from typing import Any

import numpy as np

WORDS = 200  # and pairs of words
UNITS = 25
CLOSE = 24  # dimensions in which listings are compared
SHOWN = 12  # of them, the ones that are columns
_AMOUNT = re.compile(r"(\d[\d,]*(?:\.\d+)?)[ -]?(% ?[a-z]+|[a-z]+)", re.I)


def least(products: list[Mapping[str, Any]]) -> int:
    """How many listings must share something before it becomes a column."""
    return min(8, 1 + len(products) // 50)


def words(product: Mapping[str, Any]) -> str:
    """All that the listing says, one fact per line."""
    attributes = [f"{k.replace('_', ' ')}: {' '.join(map(str, v)) if isinstance(v, list) else v}" for k, v in product["attributes"].items()
                  if k not in ("sizes", "colour") and v is not None]
    return "\n".join([product["title"], *attributes, *product["details"]])


def fields(products: list[Mapping[str, Any]]) -> dict[str, np.ndarray]:
    """1 where a catalogue field has a value that enough listings share, such as `material: cotton`."""
    values = [{f"{k}: {v}".lower() for k, many in p["attributes"].items() for v in (many if isinstance(many, list) else [many]) if v is not None} for p in products]
    count = Counter(v for some in values for v in some)
    return {name: np.array([name in some for some in values], dtype=float) for name in sorted(count) if least(products) <= count[name] < len(products)}


def terms(products: list[Mapping[str, Any]], most: int = WORDS) -> dict[str, np.ndarray]:
    """1 where a listing has one of the words and pairs that most listings share, short of half of them. Chosen by frequency alone."""
    from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, CountVectorizer

    stop = sorted(ENGLISH_STOP_WORDS - {"no", "not", "without"})  # "no batteries" is not "batteries"
    counter = CountVectorizer(ngram_range=(1, 2), min_df=least(products), max_df=0.5, stop_words=stop, token_pattern=r"(?u)\b[a-zA-Z][\w-]+\b", binary=True)
    found = counter.fit_transform(map(words, products)).toarray().astype(float)
    common = np.argsort(-found.sum(axis=0), kind="stable")
    different = np.sort(np.unique(found[:, common], axis=1, return_index=True)[1])[:most]  # a pair often marks the same listings as one of its words
    names = counter.get_feature_names_out()
    return {str(names[i]): found[:, i] for i in common[different]}


def amounts(products: list[Mapping[str, Any]], most: int = UNITS) -> dict[str, np.ndarray]:
    """The largest number that a listing gives in each of the most frequent units (a unit is whatever word follows a number). NaN for none."""
    found: list[dict[str, float]] = []
    for p in products:
        here: dict[str, float] = {}
        for value, unit in _AMOUNT.findall(words(p)):
            unit = " ".join(unit.lower().replace("%", "% ").split())
            here[unit] = max(here.get(unit, 0.0), float(value.replace(",", "")))
        found.append(here)
    count = Counter(unit for here in found for unit in here)
    common = [u for u, n in sorted(count.items(), key=lambda c: (-c[1], c[0])) if n >= least(products)][:most]
    return {u: np.array([here.get(u, np.nan) for here in found]) for u in common}


def places(products: list[Mapping[str, Any]]) -> np.ndarray:
    """Each product as a point (length 1): listings that use the same words lie close together."""
    from sklearn.decomposition import TruncatedSVD
    from sklearn.feature_extraction.text import TfidfVectorizer

    table = TfidfVectorizer(ngram_range=(1, 2), min_df=min(3, least(products)), sublinear_tf=True, stop_words="english").fit_transform(map(words, products))
    size = min(CLOSE, *(n - 1 for n in table.shape))
    points = TruncatedSVD(size, random_state=1).fit_transform(table)
    points = np.pad(points, ((0, 0), (0, CLOSE - size)))
    return points / np.maximum(np.linalg.norm(points, axis=1, keepdims=True), 1e-9)
