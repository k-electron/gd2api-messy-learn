"""The goods and the circumstances that make some of them a bad buy.

Source side. `clashes`, `unclear_for` and `safe_for` decide from the *listing* alone (title, category, attributes, details, price, ordered
size), so a careful reader of the same listing can come to the same answer. Hidden fields of a product cannot reach a rule: rules get a `Listing`.
Where such readers would disagree, the product is unclear for the kind: it is no clash, and it is not called safe either.

A rule is a JSON object. All its keys must hold:

| Key | Holds when |
|---|---|
| `in`, `not_in` | the category or subcategory is (not) in the list |
| `says`, `unless` | the pattern is (not) found in title, attributes or details, ignoring case |
| `title`, `not_title` | the pattern is (not) found in the title |
| `attr` | each named attribute exists and matches its pattern |
| `over`, `under` | a quantity the listing states is at least / at most the number: `{"dB": 75}`. No statement, no match |
| `size` | the ordered size is in the list. Without a size the rule does not hold |
| `any` | at least one of these rules holds |
"""

from __future__ import annotations

import json
import re
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass
from datetime import date
from functools import cached_property, lru_cache
from pathlib import Path
from types import MappingProxyType
from typing import Any

from gd2.shop.types import CATEGORIES, CAUSES, REASON_CODES

SOURCE = Path(__file__).resolve().parents[2] / "data" / "source"

FAMILIES = frozenset(
    "shoe boot top pants dress coat hat glove jewelry watch bag suitcase bed_linen pillow towel pan pot baking_tin kettle coffee_machine "
    "blender appliance_box vacuum chair table shelf sofa lamp decor rug storage_box phone_case cable headphones speaker screen camera "
    "controller keyboard gadget toy plush building_set board_game book stationery instrument paint_craft bottle jar tube box_pack pouch can "
    "bag_of_food dog_bed dog_toy leash cat_tree cat_litter aquarium cage tool power_tool hose planter grill tent backpack bike_part ball "
    "racket dumbbell mat swim fishing_rod golf stroller car_seat crib baby_bottle diaper mobility_aid other".split())

STORE_FIELDS = {"sku", "title", "brand", "category", "subcategory", "price", "listed_on", "attributes", "details"}
STORE_OPTIONAL = {"predecessor_sku", "discontinued_on"}
HIDDEN_FIELDS = {"tags", "child_age", "defect_rate", "fit_bias", "consumable_days", "giftable", "family", "photo_colour"}

GROUPS = ("body", "home", "diet", "tech", "family", "taste", "habit")
KNOWN_AFTER = ("always", "bad_buy", "diagnosis", "event")  # event: it starts with something that happens (a move, a birth, an injury)
# Who can have it. Every key must hold. Ages in years; `child_age` and `parent_age` are of a relative, who need not live there.
NEEDS = {"age", "gender", "pet", "pet_size", "child_age", "tenure", "home_type", "phone", "partnered", "parent_age", "not_with"}
ENDS = ("never", "moved_home", "bought_home", "child_grew", "pet_died", "healed", "parent_gone", "separated", "switched_phone", "weight_change",
        "doctor_cleared", "new_provider", "new_tv", "operation", "faded")  # fmt: skip
CIRCUMSTANCE_FIELDS = {"id", "group", "meaning", "rate", "needs", "clash", "unclear", "safe", "effect", "known_after", "ends", "photo", "reason_codes",
                       "topics", "basis"}  # fmt: skip

_N = r"(\d[\d,]*(?:\.\d+)?)"
QUANTITIES: dict[str, re.Pattern[str]] = {
    "dB": re.compile(rf"{_N} dB\b"),
    "watts": re.compile(rf"{_N} ?W\b(?! equivalent)", re.I),
    # The weight of the thing itself. A load, a wearer's or a dog's weight is written without these words.
    "lb": re.compile(rf"(?:weigh(?:s|t:?)|filled|pack size:) (?:about )?{_N} lb|{_N} lb (?:bag|box|sack|jug|tub|of cast iron|in total)", re.I),
    "in_wide": re.compile(rf"{_N} in wide", re.I),
    "in_long_side": re.compile(rf"{_N} in (?:wide|long in use)|{_N} x [\d.]+(?: x [\d.]+)? in\b", re.I),
    "inseam": re.compile(rf"{_N} in inseam|inseam {_N} in", re.I),
    "g_sugar": re.compile(rf"{_N} g (?:added )?sugar", re.I),
    "head_cm": re.compile(rf"(?:to |-){_N} cm", re.I),
    "dog_lb": re.compile(rf"dogs? (?:of |up to |over |from |about )*(?:{_N} ?(?:to|-) ?)?{_N} lb", re.I),
    "screen_in": re.compile(rf"{_N} in (?:screen|display)", re.I),
}
RULE_KEYS = {"in", "not_in", "says", "unless", "title", "not_title", "attr", "over", "under", "size", "any"}

Test = Callable[["Listing", "str | None"], bool]


@dataclass(frozen=True)
class Listing:
    """What a shopper sees. The only thing a rule is given."""

    title: str
    category: str
    subcategory: str
    price: float
    attributes: Mapping[str, Any]
    details: tuple[str, ...]

    @cached_property
    def text(self) -> str:
        attributes = (f"{k.replace('_', ' ')}: {v}" for k, v in self.attributes.items() if k != "sizes")
        return " | ".join((self.title, *attributes, *self.details))

    @cached_property
    def amounts(self) -> dict[str, float]:
        """The largest value stated for each quantity."""
        found = {name: [float(g.replace(",", "")) for m in rx.finditer(self.text) for g in m.groups() if g] for name, rx in QUANTITIES.items()}
        return {"price": self.price} | {name: max(values) for name, values in found.items() if values}


@dataclass(frozen=True, eq=False)
class Product:
    sku: str
    brand: str
    listing: Listing
    listed_on: date
    discontinued_on: date | None
    predecessor_sku: str | None
    # hidden from the shop
    tags: Mapping[str, float]
    child_age: tuple[float, float] | None
    defect_rate: float
    fit_bias: int
    consumable_days: int | None
    giftable: float
    family: str
    photo_colour: str
    store: Mapping[str, Any]  # the store record as in the file

    @property
    def title(self) -> str:
        return self.listing.title

    @property
    def category(self) -> str:
        return self.listing.category

    @property
    def subcategory(self) -> str:
        return self.listing.subcategory

    @property
    def price(self) -> float:
        return self.listing.price

    @property
    def sizes(self) -> tuple[str, ...]:
        return tuple(self.listing.attributes.get("sizes", ()))

    def on_sale(self, day: date) -> bool:
        return self.listed_on <= day and (self.discontinued_on is None or day < self.discontinued_on)


@dataclass(frozen=True, eq=False)
class Kind:
    """One of the kinds in circumstances.jsonl."""

    id: str
    group: str
    meaning: str
    rate: float
    needs: Mapping[str, Any]
    effect: float
    known_after: str
    ends: Mapping[str, Any]
    photo: str | None
    reason_codes: Mapping[str, float]
    topics: tuple[str, ...]
    basis: str
    clash: Test
    unclear: Test
    safe: Test
    rules: Mapping[str, Any]  # {"clash", "unclear", "safe"} as written, for documentation


# --- rules -------------------------------------------------------------------------------------------------------------------------------


def compile_rule(rule: Mapping[str, Any], where: str = "rule", places: Iterable[str] = ()) -> Test:
    if not isinstance(rule, Mapping) or not rule:
        raise ValueError(f"{where}: a rule is a non-empty object")
    if unknown := set(rule) - RULE_KEYS:
        raise ValueError(f"{where}: unknown keys {sorted(unknown)}")
    known = set(places)
    tests = [_compile_key(key, value, f"{where}.{key}", known) for key, value in rule.items()]
    return lambda listing, size: all(test(listing, size) for test in tests)


def _compile_key(key: str, value: Any, where: str, places: set[str]) -> Test:
    if key in ("in", "not_in"):
        names = frozenset(value)
        if places and (stray := names - places):
            raise ValueError(f"{where}: no such category or subcategory {sorted(stray)}")
        wanted = key == "in"
        return lambda x, _: (x.category in names or x.subcategory in names) is wanted
    if key in ("says", "unless"):
        rx, wanted = _pattern(value, where), key == "says"
        return lambda x, _: (rx.search(x.text) is not None) is wanted
    if key in ("title", "not_title"):
        rx, wanted = _pattern(value, where), key == "title"
        return lambda x, _: (rx.search(x.title) is not None) is wanted
    if key == "attr":
        patterns = [(name, _pattern(p, where)) for name, p in value.items()]
        return lambda x, _: all(name in x.attributes and rx.search(str(x.attributes[name])) for name, rx in patterns)
    if key in ("over", "under"):
        limits = [(name, float(limit)) for name, limit in value.items()]
        if stray := {name for name, _ in limits} - set(QUANTITIES) - {"price"}:
            raise ValueError(f"{where}: unknown quantity {sorted(stray)}")
        if key == "over":
            return lambda x, _: all(name in x.amounts and x.amounts[name] >= limit for name, limit in limits)
        return lambda x, _: all(name in x.amounts and x.amounts[name] <= limit for name, limit in limits)
    if key == "size":
        sizes = frozenset(value)
        return lambda _, size: size in sizes
    options = [compile_rule(r, f"{where}[{i}]", places) for i, r in enumerate(value)]
    return lambda x, size: any(option(x, size) for option in options)


def _pattern(value: Any, where: str) -> re.Pattern[str]:
    try:
        return re.compile(value, re.I)
    except (re.error, TypeError) as e:
        raise ValueError(f"{where}: bad pattern {value!r}: {e}") from e


# --- loading ----------------------------------------------------------------------------------------------------------------------------


def _need(ok: Any, message: str) -> None:
    if not ok:
        raise ValueError(message)


def _lines(path: Path) -> list[tuple[str, dict[str, Any]]]:
    with path.open(encoding="utf-8") as f:
        return [(f"{path.name}:{n}", json.loads(line)) for n, line in enumerate(f, 1) if line.strip()]


def _product(record: dict[str, Any], where: str) -> Product:
    _need(set(record) == {"store", "hidden"}, f"{where}: needs exactly store and hidden")
    s, h = record["store"], record["hidden"]
    _need(STORE_FIELDS <= set(s) <= STORE_FIELDS | STORE_OPTIONAL, f"{where}: store fields {sorted(set(s) ^ STORE_FIELDS)}")
    _need(set(h) == HIDDEN_FIELDS, f"{where}: hidden fields {sorted(set(h) ^ HIDDEN_FIELDS)}")
    where = f"{where} {s['sku']}"
    _need(re.fullmatch(r"[A-Z]{4}-[A-Z]{4}-[A-Z]{4}-\d{4}", s["sku"]), f"{where}: odd SKU")
    _need(s["category"] in CATEGORIES, f"{where}: unknown category {s['category']!r}")
    _need(all(isinstance(s[k], str) and s[k].strip() for k in ("title", "brand", "subcategory")), f"{where}: empty text")
    _need(isinstance(s["price"], int | float) and 1 <= s["price"] <= 5000, f"{where}: price {s['price']!r}")
    details = s["details"]
    _need(isinstance(details, list) and 2 <= len(details) <= 5, f"{where}: needs 2 to 5 details")
    _need(all(isinstance(d, str) and 0 < len(d) <= 120 and d == d.strip() for d in details), f"{where}: odd detail")
    _need(isinstance(s["attributes"], dict), f"{where}: attributes")
    sizes = s["attributes"].get("sizes", [])
    _need(isinstance(sizes, list) and len(set(sizes)) == len(sizes) and all(isinstance(x, str) for x in sizes), f"{where}: sizes")
    listed, ended = date.fromisoformat(s["listed_on"]), s.get("discontinued_on")
    _need(2016 <= listed.year <= 2026, f"{where}: listed on {listed}")
    ended = date.fromisoformat(ended) if ended else None
    _need(ended is None or ended > listed, f"{where}: discontinued before it was listed")
    _need(0 <= h["defect_rate"] <= 0.2 and 0 <= h["giftable"] <= 1 and h["fit_bias"] in (-1, 0, 1), f"{where}: hidden numbers")
    _need(all(0 < w <= 1 for w in h["tags"].values()), f"{where}: tag weights")
    _need(h["consumable_days"] is None or h["consumable_days"] > 0, f"{where}: consumable_days")
    age = h["child_age"]
    _need(age is None or len(age) == 2 and age[0] < age[1], f"{where}: child_age")
    _need(h["family"] in FAMILIES, f"{where}: unknown family {h['family']!r}")
    _need(re.fullmatch(r"#[0-9a-f]{6}", h["photo_colour"]), f"{where}: photo_colour")
    listing = Listing(s["title"], s["category"], s["subcategory"], float(s["price"]), MappingProxyType(s["attributes"]), tuple(details))
    return Product(s["sku"], s["brand"], listing, listed, ended, s.get("predecessor_sku"), MappingProxyType(h["tags"]), tuple(age) if age else None,
                   h["defect_rate"], h["fit_bias"], h["consumable_days"], h["giftable"], h["family"], h["photo_colour"],
                   MappingProxyType(s))  # fmt: skip


def load_products(path: Path | None = None) -> dict[str, Product]:
    products: dict[str, Product] = {}
    for where, record in _lines(path or SOURCE / "catalogue.jsonl"):
        p = _product(record, where)
        _need(p.sku not in products, f"{where}: {p.sku} twice")
        products[p.sku] = p
    for p in products.values():
        if p.predecessor_sku is not None:
            old = products.get(p.predecessor_sku)
            _need(old and old.listed_on < p.listed_on and old.subcategory == p.subcategory, f"{p.sku}: bad predecessor {p.predecessor_sku}")
    return products


def _kind(r: dict[str, Any], where: str, places: set[str]) -> Kind:
    _need(set(r) == CIRCUMSTANCE_FIELDS, f"{where}: fields {sorted(set(r) ^ CIRCUMSTANCE_FIELDS)}")
    where = f"{where} {r['id']}"
    _need(re.fullmatch(r"[a-z_]+", r["id"]), f"{where}: odd id")
    _need(r["group"] in GROUPS, f"{where}: group {r['group']!r}")
    _need(0 < r["rate"] <= 0.5, f"{where}: rate {r['rate']}")
    _need(1.0 <= r["effect"] <= 2.4, f"{where}: effect {r['effect']}")
    _need(set(r["needs"]) <= NEEDS, f"{where}: unknown needs {sorted(set(r['needs']) - NEEDS)}")
    _need(r["known_after"] in KNOWN_AFTER, f"{where}: known_after {r['known_after']!r}")
    _need(set(r["ends"]) == {"event", "chance"} and r["ends"]["event"] in ENDS and 0 <= r["ends"]["chance"] <= 1, f"{where}: ends")
    _need((r["ends"]["event"] == "never") == (r["ends"]["chance"] == 0), f"{where}: ends")
    _need(r["photo"] is None or re.fullmatch(r"[a-z_]+", r["photo"]), f"{where}: photo")
    codes = r["reason_codes"]
    _need(codes and set(codes) <= set(REASON_CODES) and abs(sum(codes.values()) - 1) < 1e-9, f"{where}: reason_codes must add up to 1")
    _need(r["topics"] and set(r["topics"]) <= set(CAUSES), f"{where}: topics")
    _need(isinstance(r["basis"], str) and re.match(r"(judged|sourced)\b", r["basis"]), f"{where}: basis starts with judged or sourced")
    return Kind(r["id"], r["group"], r["meaning"], r["rate"], MappingProxyType(r["needs"]), r["effect"], r["known_after"],
                MappingProxyType(r["ends"]), r["photo"], MappingProxyType(codes), tuple(r["topics"]), r["basis"],
                *(compile_rule(r[name], f"{where}.{name}", places) for name in ("clash", "unclear", "safe")),
                MappingProxyType({name: r[name] for name in ("clash", "unclear", "safe")}))  # fmt: skip


def load_kinds(path: Path | None = None, products: Mapping[str, Product] | None = None) -> dict[str, Kind]:
    products = load_catalogue() if products is None else products
    places = {p.category for p in products.values()} | {p.subcategory for p in products.values()}
    kinds: dict[str, Kind] = {}
    for where, record in _lines(path or SOURCE / "circumstances.jsonl"):
        k = _kind(record, where, places)
        _need(k.id not in kinds, f"{where}: {k.id} twice")
        kinds[k.id] = k
    for k in kinds.values():
        _need(set(k.needs.get("not_with", ())) <= set(kinds) - {k.id}, f"{k.id}: not_with names an unknown kind")
    return kinds


@lru_cache(maxsize=1)
def load_catalogue() -> Mapping[str, Product]:
    return MappingProxyType(load_products())


@lru_cache(maxsize=1)
def load_circumstances() -> Mapping[str, Kind]:
    return MappingProxyType(load_kinds())


# --- the question the simulation asks ---------------------------------------------------------------------------------------------------


def judge(listing: Listing, size: str | None = None, kinds: Mapping[str, Kind] | None = None) -> tuple[frozenset[str], frozenset[str]]:
    """The kinds a product clashes with, and those it is safe for. A product that both rules claim is an error in the rules.
    A kind for which it is unclear is in neither, see `doubts`."""
    kinds = load_circumstances() if kinds is None else kinds
    clash = frozenset(k.id for k in kinds.values() if k.clash(listing, size))
    safe = frozenset(k.id for k in kinds.values() if k.safe(listing, size))
    _need(not clash & safe, f"{listing.title!r}, size {size}: both clash and safe for {sorted(clash & safe)}")
    return clash, safe - doubts(listing, size, kinds)


def doubts(listing: Listing, size: str | None = None, kinds: Mapping[str, Kind] | None = None) -> frozenset[str]:
    """The kinds for which sensible readers would disagree whether the product is a bad buy. Never one that it clashes with."""
    kinds = load_circumstances() if kinds is None else kinds
    return frozenset(k.id for k in kinds.values() if k.unclear(listing, size) and not k.clash(listing, size))


@lru_cache(maxsize=None)
def _verdict(sku: str, size: str | None) -> tuple[frozenset[str], frozenset[str]]:
    return judge(load_catalogue()[sku].listing, size)


def clashes(product: Product | str, size: str | None = None) -> frozenset[str]:
    """Circumstances under which this product, in this size, is a bad buy."""
    return _verdict(product if isinstance(product, str) else product.sku, size)[0]


def safe_for(product: Product | str, size: str | None = None) -> frozenset[str]:
    """Circumstances for which it is the same kind of product, but fine. Kinds in no set: the product has nothing to do with them."""
    return _verdict(product if isinstance(product, str) else product.sku, size)[1]


@lru_cache(maxsize=None)
def _doubts(sku: str, size: str | None) -> frozenset[str]:
    return doubts(load_catalogue()[sku].listing, size)


def unclear_for(product: Product | str, size: str | None = None) -> frozenset[str]:
    """Circumstances for which it is open to debate. No twin pair may rest on them: neither side may have one."""
    return _doubts(product if isinstance(product, str) else product.sku, size)
