"""What an agent can say when somebody asks, in passing, about something else the shop sells: one product that is on sale that day, and the
part of its listing that answers the question. It knows the words of the question, the listings and the date, and nothing about the customer
beyond what the question says; in particular no order, past or later."""

from __future__ import annotations

import re
from dataclasses import dataclass, replace
from datetime import date
from functools import lru_cache
from random import Random

from .goods import Product, load_catalogue, load_circumstances, safe_for
from .phrases import plants, spoken_name

ALSO = {  # words of the questions for things that listings call something else
    "rucksack": "backpack", "washing powder": "detergent", "tracker": "tracker", "comforter": "comforter|duvet", "duvet": "comforter|duvet", "couch": "sofa", "sofa": "sofa|couch|loveseat|sectional",
    "candy": "candy|candies|chocolate|gummies|gummy", "sweet": "candy|chocolate|gummies", "novel": "novel", "pan": "pan|skillet|cookware", "pot": "pot|saucepan|dutch oven|cookware", "grill": "grill", "light": "light|lights|lamp",
    "charger": "charger", "heater": "heater", "speaker": "speaker", "headphone": "headphones|headphone", "earbud": "earbuds", "shoe": "shoe|shoes|sneaker|sneakers", "sneaker": "sneaker|sneakers",
    "boot": "boot|boots", "slipper": "slippers|slipper", "bookcase": "bookcase|bookshelf", "bookshelf": "bookcase|bookshelf", "shelf": "shelf|shelves", "trash can": "trash can", "box": "box|boxes|bin|bins", "ornament": "ornament|ornaments",
    "pant": "pants|trousers|chinos|slacks", "trouser": "pants|trousers|chinos", "glove": "gloves|glove", "tee": "t-shirt|tee", "vacuum": "vacuum", "coffee": "coffee", "tea": "tea", "treat": "treats", "chew": "chew",
    "food": "food|kibble", "earring": "earrings", "necklace": "necklace", "watch": "watch", "bed": "bed", "lamp": "lamp", "candle": "candle|candles", "soap": "soap", "shampoo": "shampoo", "blender": "blender",
    "kettle": "kettle", "fan": "fan", "desk": "desk", "table": "table", "chair": "chair", "stool": "stool", "wardrobe": "wardrobe|armoire", "dresser": "dresser", "mattress": "mattress", "pillow": "pillow|pillows",
    "sheet": "sheet|sheets", "sweater": "sweater|pullover|cardigan", "coat": "coat|parka", "suit": "suit", "hat": "hat|cap|beanie", "helmet": "helmet", "toy": "toy|toys", "puzzle": "puzzle", "camera": "camera", "phone case": "case"}
_SMALL = frozenset("a an the and or of for with to in on at by is are it its your our my i we you do does have has got any that this one ones some which what how there them they can could would will be not no "
                   "s t re ll ve m d don from as so if but then than too very just also more most all if when who whose where me us he she his her out up off over under set pack inch in".split())
_ADJECTIVES = frozenset("small large big light warm warmest strong strongest quiet heavy glass wooden wood leather metal steel cordless battery-powered folding tall narrow wide short deep "
                        "thick thin soft bright dark loud fast copper cast-iron linen silk cotton wool down feather black white red blue green gray brown pink wall ceiling".split())
_AFTER = frozenset("made without instead only here now big good nice right along again anyway either please available at around near next while like about between though today sometime someday".split())  # may follow a noun that is complete
_FAMILIAR = frozenset("good nice decent new plain pretty soft real little simple normal regular fun cheap sturdy comfortable favorite cute cozy everyday proper".split())
_WHO = {"Women": "him|his|he|husband|brother|father|dad|son", "Men": "her|she|wife|sister|mother|mom|daughter"}  # not for these
_VAGUE = frozenset("kit mix box set pack machine case stick fryer gift tool bag".split())  # say too little without the word before
_WORDS = re.compile(r"[a-z][a-z'-]*[a-z]|[a-z]")


@dataclass(frozen=True)
class Offer:
    """A product to name: what the question called it, the product's name, price, and an entry of its listing, if one bears on the question."""

    thing: str
    name: str
    price: str
    detail: str
    sku: str


def _stem(word: str) -> str:
    return word[:-2] if word.endswith(("shes", "ches", "sses", "xes")) else word if word.endswith("ss") or len(word) < 4 else word.removesuffix("s")


def _stems(text: str) -> set[str]:
    return {_stem(w) for w in _WORDS.findall(text.lower())} - {_stem(w) for w in _SMALL}


def _question(text: str) -> str:
    asked = [s for s in re.split(r"(?<=[.?!]) ", text) if s.endswith("?")]
    return asked[-1] if asked else text


def _named(words: list[str], ends: frozenset[int], product: Product) -> tuple[int, int] | None:
    """Where the question names this kind of thing: positions in its words. `ends`: where a noun can end, for a toy robot is no toy."""
    title = product.title.lower()
    head = [_stem(w) for w in _WORDS.findall(spoken_name(product.store).lower())]
    for i, word in enumerate(words):
        stem, pair = _stem(word), " ".join((word, _stem(words[i + 1]))) if i + 1 < len(words) else ""
        if stem in _VAGUE and not (i and _stem(words[i - 1]) in {_stem(w) for w in _WORDS.findall(title)}):
            continue
        if pair in ALSO and re.search(rf"\b({ALSO[pair]})\b", title):
            return i, i + 2
        if stem in _SMALL or len(stem) < 3 or i not in ends or stem == "food" and words[i + 1:i + 2] == ["processor"]:
            continue
        before = _stem(words[i - 1]) if i and i - 1 not in ends else ""  # hand soap is no dish soap
        if before and before not in _stems(product.listing.text) and before not in {_stem(w) for w in _SMALL | _ADJECTIVES | _FAMILIAR}:
            continue
        if head and stem == head[-1] or stem in ALSO and re.search(rf"\b({ALSO[stem]})\b", title.split(",")[0]):
            first = i - 1 if i and _stem(words[i - 1]) in head[:-1] else i
            return first, i + 1
    return None


@lru_cache(maxsize=None)
def _shown_safe(sku: str, kind: str) -> str | None:
    """The entry of the listing without which it would not be known to suit this kind."""
    listing = load_catalogue()[sku].listing
    rule = load_circumstances()[kind].safe
    for detail in listing.details:
        if not rule(replace(listing, details=tuple(d for d in listing.details if d != detail)), None):
            return detail
    return None if rule(replace(listing, title=spoken_name({"title": listing.title}).split()[-1]), None) else ""  # the title says it


@lru_cache(maxsize=None)
def _candidates(text: str, goods: frozenset[str], kind: str | None) -> tuple[tuple[int, Offer], ...]:
    question, asked, found = _question(text).lower(), _stems(text), []
    at_ = list(_WORDS.finditer(question))
    words = [m[0] for m in at_]
    ends = frozenset(i for i, m in enumerate(at_) if i + 1 == len(at_) or question[m.end():at_[i + 1].start()] != " " or words[i + 1] in _SMALL | _ADJECTIVES | _AFTER)
    for p in load_catalogue().values():
        if p.subcategory not in goods or kind and kind not in safe_for(p) or not (at := _named(words, ends, p)):
            continue
        wanted, shown = {w for w in words if w in _ADJECTIVES or re.search(r"-(pound|foot|inch|piece|ounce)", w)}, _stems(p.listing.text)
        if not kind and not {_stem(w).removesuffix("est") for w in wanted} <= shown:  # the page must say what they ask for
            continue
        if any(re.search(rf"\b{whose}'s\b", p.title) and re.search(rf"\b({who})\b", question) for whose, who in _WHO.items()):
            continue
        if not kind and not plants(p.title) <= plants(text):  # "petite" is no answer to somebody who did not say so
            continue
        near = {d: len(_stems(d) & asked) for d in p.listing.details if 3 < len(d) < 90 and not re.match(r"not?\b", d, re.IGNORECASE)}
        best = max(near, key=near.get, default="")
        detail = _shown_safe(p.sku, kind) if kind else best if near and near[best] else ""
        if detail is None:
            continue
        price = f"${p.price:,.2f}".removesuffix(".00")
        title = re.split(r"[,(:]", p.title)[0].strip()
        found.append((at[1], len(_stems(p.title) & asked) * 2 + near.get(detail, 0), Offer(" ".join(words[at[0]:at[1]]), title, price, detail, p.sku)))
    first = min((end for end, _, _ in found), default=0)  # "a tripod for a camera" is about the tripod
    return tuple((score, o) for end, score, o in found if end == first)


def offers(text: str, goods: frozenset[str], kind: str | None, day: date) -> list[Offer]:
    """The products that fit a question best among those on sale that day. `kind`: a circumstance that the question names and that holds now."""
    there = [(score, o) for score, o in _candidates(text, goods, kind) if load_catalogue()[o.sku].on_sale(day)]
    top = max((score for score, _ in there), default=0)
    return [o for score, o in there if score == top]


def offer(rng: Random, text: str, goods: frozenset[str], kind: str | None, day: date) -> Offer | None:
    found = offers(text, goods, kind, day)
    return rng.choice(found) if found else None
