"""Facts that a shop holds about its listings: numbers and yes/no facts read out of title, attributes and `details`, and how
alike two listings are. One row per product, from `store/products` only. Used by table.py.

The yes/no patterns (FLAGS) are not independent of the hidden side: their author had seen the list of circumstances, and several of them mark nearly the same
products as its rules do (docs/models.md). They describe listings, never what a customer said. `terms` is made without anybody's choice of words.
"""

from __future__ import annotations

import re
from collections.abc import Mapping
from typing import Any

import numpy as np

_N = r"(\d[\d,]*(?:\.\d+)?)"
MOST, LEAST = max, min
NUMBERS = {  # name: (pattern, which of several matches counts)
    "weighs_lb": (rf"weigh\w* (?:about )?{_N} lb|{_N} lb bag|weight: {_N} lb", MOST),
    "holds_lb": (rf"(?:holds|supports|up to|load:?) (?:up to )?{_N} lb", MOST),
    "largest_inches": (rf"{_N} ?in\b", MOST),
    "smallest_inches": (rf"{_N} ?in\b", LEAST),
    "wide_inches": (rf"{_N} in (?:wide|across|diameter)", MOST),
    "high_inches": (rf"{_N} in (?:tall|high|deep)", MOST),
    "feet": (rf"{_N} ?ft\b", MOST),
    "inseam": (rf"{_N} in inseam|inseam:? {_N}", MOST),
    "heel_inches": (rf"{_N} in (?:block |stiletto |kitten |wedge |stacked )?(?:heel|platform)", MOST),
    "minutes": (rf"{_N} minutes", MOST),
    "hours": (rf"{_N}(?: h| hours?)\b", MOST),
    "watts": (rf"{_N} ?w(?:atts?)?\b", MOST),
    "volts": (rf"{_N} ?v\b", MOST),
    "decibels": (rf"{_N} db\b", MOST),
    "ounces": (rf"{_N} (?:fl )?oz\b", MOST),
    "quarts": (rf"{_N} (?:qt|quarts?)\b", MOST),
    "gallons": (rf"{_N} gal", MOST),
    "gigabytes": (rf"{_N} gb\b", MOST),
    "milligrams": (rf"{_N} mg\b", MOST),
    "sugar_grams": (rf"{_N} g (?:of )?(?:added )?sugar", MOST),
    "pages": (rf"{_N} pages", MOST),
    "pieces": (rf"{_N} pieces|pieces: {_N}", MOST),
    "count": (rf"{_N}[ -](?:count|pack|sheets|rolls|bags)|pack size: {_N}$", MOST),
    "least_age": (rf"ages? {_N}|from {_N} (?:months|years)|age range: {_N}", LEAST),
    "elastane_pct": (rf"{_N}% (?:elastane|spandex)", MOST),
    "cotton_pct": (rf"{_N}% (?:organic |combed |brushed )*cotton", MOST),
    "polyester_pct": (rf"{_N}% (?:recycled )?polyester", MOST),
    "wool_pct": (rf"{_N}% (?:merino |lamb'?s)? ?wool", MOST),
}  # fmt: skip
FLAGS = {
    # putting it together, where it goes
    "assembly": r"assembly (?:required|needed|takes)|assembles|self-assembly|some tools|tools? (?:needed|required)", "assembled": r"\b(?:arrives|comes|fully) (?:fully )?assembled|no assembly",
    "no_tools": r"no tools|tool-free|without tools", "drilling": r"(?<!no )drill|(?:into|to) studs|wall anchor|wall mount|screws? (?:in)?to", "adhesive": r"adhesive|peel|suction|no drill",
    "two_people": r"two people|two-person|second person", "folds": r"\bfolds?\b|folding|collapsible", "outdoor": r"outdoor|patio|garden|yard|lawn", "indoor": r"indoor",
    "heavy": r"heavy|solid (?:oak|wood|teak)|cast iron", "freestanding": r"freestanding|stands on",
    # power and connections
    "corded": r"\bcord\b|plugs? in|outlet|wall plug", "cordless": r"cordless", "batteries": r"batter(?:y|ies)", "rechargeable": r"recharg|charges? (?:by|over|in)",
    "app": r"(?<!no )(?<!without an )\bapp\b(?! needed to)", "no_app": r"no app|without an app|works offline", "account": r"account", "wifi": r"wi-?fi", "ghz_24_only": r"2\.4 ghz",
    "bluetooth": r"bluetooth|wireless", "usb_c": r"usb-c", "lightning": r"lightning", "iphone": r"iphone|ipad|\bios\b|apple", "android": r"android|galaxy|pixel",
    "hdmi": r"hdmi", "screen": r"screen|display", "gas": r"\bgas\b|propane", "subscription": r"subscription|per month|monthly", "voice": r"voice|speaker|microphone",
    "loud": r"\bloud\b|alarm|siren", "quiet": r"quiet|silent", "small_controls": r"small (?:buttons|keys|print|text)|tiny", "large_print": r"large print|large (?:buttons|numbers|digits|keys)|big (?:buttons|numbers|digits)",
    # kitchen
    "induction": r"(?<!not for )(?<!not on )induction(?! excluded)", "not_induction": r"not (?:for|on|suited to|suitable for) induction|not magnetic|electric(?: coil)? and ceramic|induction excluded", "magnetic": r"(?<!not )magnetic",
    "nonstick": r"nonstick", "iron_or_steel": r"cast iron|carbon steel", "glass": r"\bglass\b", "dishwasher": r"dishwasher", "oven_safe": r"oven safe", "hand_wash": r"hand wash",
    # care and cloth
    "machine_wash": r"machine wash", "dry_clean": r"dry clean", "wool": r"\bwool|merino|cashmere|mohair|alpaca", "cotton": r"cotton", "polyester": r"polyester|fleece", "nylon": r"nylon",
    "leather": r"(?<!faux )(?<!vegan )leather|suede|nubuck", "faux_leather": r"faux|vegan leather", "silk_linen": r"silk|linen", "down": r"\bdown\b (?:fill|and|comforter|pillow)|goose|duck|feather",
    "latex": r"(?<!no )latex|natural rubber", "no_latex": r"no latex|latex.free|without latex", "nickel": r"nickel(?![ -]free)|plated|base.metal|alloy", "silver_gold": r"sterling|\bgold\b|titanium",
    # fit
    "slim": r"\bslim|fitted|snug|tight|narrow|skinny", "loose": r"loose|relaxed|roomy|oversized|\bfull cut", "regular_fit": r"regular fit|regular siz|classic fit", "regular_length": r"regular length",
    "no_stretch": r"no stretch|rigid|non-stretch|stiff", "stretch": r"(?<!no )(?<!non-)stretch|elastane|spandex|elastic", "wide_width": r"wide (?:width|foot|toe|open)|\b[246]e\b|extra wide",
    "standard_width": r"(?:standard|medium|regular) (?:\w )?width|width \(?[bd]\b", "tall": r"\btall\b(?! in)|long (?:tail|sleeve)", "petite": r"petite|cropped|short length", "high_waist": r"high (?:rise|waist)",
    "laces": r"lace-?up|laces", "slip_on": r"slip-on|pull-on|hook-and-loop|velcro", "buttons": r"buttons?\b|cufflink", "zipper": r"zip", "clasp": r"clasp|buckle|hook", "heel": r"heel(?! cup)", "sleeveless": r"sleeveless|strapless|tank",
    # what is in it
    "scented": r"scented(?<!unscented)|scent:|perfume|\bnotes? of|parfum|toilette|fragrance(?![ -]free)", "fragrance_free": r"fragrance[ -]free|unscented|no fragrance", "gluten": r"wheat|gluten(?![ -]free)|barley",
    "gluten_free": r"gluten[ -]free", "nuts": r"\bnuts?\b|almond|peanut|cashew|hazelnut|pecan|walnut", "milk": r"\bmilk|dairy|whey|cheese|butter|yogurt", "soy": r"\bsoy", "egg": r"\beggs?\b",
    "vegan": r"vegan|plant.based", "meat": r"chicken|beef|pork|turkey|gelatin|salmon|tuna", "sweet": r"sugar|syrup|honey|chocolate", "sugar_free": r"sugar[ -]free|no (?:added )?sugar|unsweetened",
    "caffeine": r"(?<!no )caffeine(?![ -]free)|dark roast|medium roast|espresso|black tea", "decaf": r"decaf|caffeine[ -]free|no caffeine", "alcohol_retinol": r"alcohol|retinol|acid", "bleach": r"bleach|ammonia|chlorine",
    "grain": r"grain", "spicy": r"spicy|chil[il]|hot sauce|pepper",
    # who it is for
    "small_parts": r"small parts|choking", "baby": r"\bbaby|infant|newborn|toddler", "kids": r"\bkids?|children|youth|boys|girls", "large_dog": r"large (?:dogs?|breeds?)|strong chewers|over \d+ lb", "small_dog": r"small (?:dogs?|breeds?)|puppy",
    "hard_to_chew": r"\bhard\b|hide\b|bone\b|crunchy", "adult_pet": r"adult|senior", "gift_box": r"gift (?:box|set)|boxed", "set_of": r"\bset\b|\bpack\b|bundle", "paper_format": r"paperback|hardcover", "one_size": r"one size",
}  # fmt: skip
CLOSE = 24  # dimensions in which listings are compared
SHOWN = 12  # of them, the ones that are columns
_NUMBERS = {name: (re.compile(p, re.I | re.M), pick) for name, (p, pick) in NUMBERS.items()}
_FLAGS = {name: re.compile(p, re.I) for name, p in FLAGS.items()}


def words(product: Mapping[str, Any]) -> str:
    """All that the listing says, one fact per line."""
    attributes = [f"{k.replace('_', ' ')}: {' '.join(map(str, v)) if isinstance(v, list) else v}" for k, v in product["attributes"].items()
                  if k not in ("sizes", "colour") and v is not None]
    return "\n".join([product["title"], *attributes, *product["details"]])


def number(text: str, name: str) -> float:
    pattern, pick = _NUMBERS[name]
    found = [float(next(g for g in m.groups() if g).replace(",", "")) for m in pattern.finditer(text)]
    return pick(found) if found else np.nan


def facts(products: list[Mapping[str, Any]]) -> tuple[dict[str, np.ndarray], np.ndarray]:
    """(numbers by name, a yes/no matrix with one column per flag)."""
    texts = [words(p) for p in products]
    numbers = {name: np.array([number(t, name) for t in texts]) for name in NUMBERS}
    return numbers, np.array([[bool(p.search(t)) for p in _FLAGS.values()] for t in texts], dtype=float)


def terms(products: list[Mapping[str, Any]], most: int = 200) -> np.ndarray:
    """A yes/no matrix: the words and pairs that most listings share, short of half of them. Chosen by frequency alone."""
    from sklearn.feature_extraction.text import CountVectorizer

    counter = CountVectorizer(ngram_range=(1, 2), min_df=min(8, 1 + len(products) // 50), max_df=0.5, stop_words="english", token_pattern=r"(?u)\b[a-zA-Z][\w-]+\b", binary=True)
    found = counter.fit_transform(map(words, products)).toarray().astype(float)
    found = found[:, np.argsort(-found.sum(axis=0), kind="stable")]
    different = np.sort(np.unique(found, axis=1, return_index=True)[1])  # a pair often marks the same listings as one of its words
    return found[:, different[:most]]


def places(products: list[Mapping[str, Any]]) -> np.ndarray:
    """Each product as a point (length 1): listings that use the same words lie close together."""
    from sklearn.decomposition import TruncatedSVD
    from sklearn.feature_extraction.text import TfidfVectorizer

    table = TfidfVectorizer(ngram_range=(1, 2), min_df=min(3, 1 + len(products) // 50), sublinear_tf=True, stop_words="english").fit_transform(map(words, products))
    size = min(CLOSE, *(n - 1 for n in table.shape))
    points = TruncatedSVD(size, random_state=1).fit_transform(table)
    points = np.pad(points, ((0, 0), (0, CLOSE - size)))
    return points / np.maximum(np.linalg.norm(points, axis=1, keepdims=True), 1e-9)
