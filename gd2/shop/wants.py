"""What a person wants from the catalogue on a given day, as one number per product. Source side; arrays, because it is asked for
every order line. The simulation in `shopping.py` draws from these numbers.

Demand = fit to the household x price against means x popularity x season x what is owned already x what the person knows to avoid.
All numbers are our judgement. Interests, seasons and price tilts follow the first experiment.
"""

from __future__ import annotations

import math
import re
from collections.abc import Iterable, Mapping
from datetime import date, timedelta
from functools import cache, cached_property
from random import Random
from statistics import median
from typing import Any

import numpy as np

from .goods import Kind, Product, doubts, judge
from .phrases import product_tags
from .seasons import GIFTS, Calendar, calendar_for, day_of
from .types import Person

SEED = "messy-1"
FIRST_DAY, LAST_DAY = date(2021, 1, 1), date(2026, 12, 31)
MONTHS = 72  # of the clock, from January 2021

MADE_FOR = {"tall": "tall", "petite": "petite", "wide_feet": "wide", "narrow_feet": "narrow"}  # a word in the title of clothes that others leave alone
STAPLES = {  # what anyone may buy, whatever their interests
    "cleaning": 0.32, "bedding": 0.24, "kitchen_appliances": 0.22, "phone": 0.27, "snacks": 0.24, "cooking": 0.24, "haircare": 0.22,
    "vitamins": 0.2, "skincare": 0.18, "outerwear": 0.27, "home_decor": 0.2, "stationery": 0.17, "furniture": 0.2, "tv": 0.18,
    "computing": 0.16, "coffee": 0.18, "party": 0.14, "diy": 0.17, "car": 0.15, "tea": 0.14, "fiction": 0.14, "nonfiction": 0.14,
    "travel": 0.15, "shaving": 0.15, "smart_home": 0.15, "audio": 0.18, "home_office": 0.15, "baking": 0.13, "fragrance": 0.12,
    "jewellery": 0.13, "gardening": 0.12, "barbecue": 0.11, "board_games": 0.13, "puzzles": 0.11, "crafts": 0.1, "hiking": 0.1,
    "running": 0.12, "strength": 0.1, "yoga": 0.1, "workwear": 0.13, "formalwear": 0.13, "makeup": 0.1, "gaming": 0.1, "mobility": 0.06,
}  # fmt: skip
PLAIN_CLOTHES = 0.42  # clothes of one's own department, without any love of fashion
PARTNER_CLOTHES = 0.16
CHILD_NEED, CHILD_LIKES, CHILD_OTHER = 0.8, 0.8, 0.15  # what every child needs; what this one is into, or not
PETS = {"dog": "dog", "cat": "cat", "fish": "fish_tank", "fish_tank": "fish_tank", "bird": "bird"}
AFTER_EVENT = {  # tags that matter to anyone for some months: event -> (months, weight, tags)
    "moved_home": (6, 0.5, ("furniture", "bedding", "home_decor", "kitchen_appliances", "cleaning", "diy")),
    "bought_home": (9, 0.55, ("furniture", "bedding", "home_decor", "kitchen_appliances", "cleaning", "diy", "gardening")),
    "married": (4, 0.35, ("formalwear", "jewellery", "party", "bedding", "kitchen_appliances")),
    "divorced": (5, 0.4, ("bedding", "kitchen_appliances", "furniture", "cooking")),
    "separated": (5, 0.4, ("bedding", "kitchen_appliances", "furniture", "cooking")),
    "new_job": (5, 0.35, ("workwear", "formalwear", "home_office")),
    "started_school": (8, 0.45, ("stationery", "computing", "home_office")),
    "birth": (8, 0.4, ("cleaning", "bedding")),
    "injury": (6, 0.45, ("mobility", "vitamins")),
    "illness": (6, 0.4, ("mobility", "vitamins")),
    "limitation": (12, 0.4, ("mobility",)),
}  # fmt: skip
SUITS = [  # titles that name the size of a dog: (pattern, sizes of dog it is for)
    (re.compile(r"Small Breed|Pet Bed, 24 in|\bSmall\b"), {"small"}),
    (re.compile(r"\bMedium\b|21-55 lb"), {"medium"}),
    (re.compile(r"Giant|Large Breed|\bXL\b|44 in|Extra Large"), {"large", "big", "giant", "very_big"}),
]
UNSUITED = 0.15
SHARPNESS = 1.8  # demand goes with fit to this power
PRICE_TILT = {"wealth": 1.0, "status": 1.8, "thrift": -1.6}  # demand goes with (price level) ** (sum of these)
SPREAD = 0.5  # of popularity, log
CATEGORY_DEMAND = {  # so that the baskets look like those of a general shop: clothes and home first, then groceries, beauty, electronics
    "Clothing & Shoes": 1.6, "Home & Kitchen": 1.3, "Electronics": 1.2, "Grocery & Household": 0.95, "Beauty & Health": 1.0, "Books & Hobbies": 1.0,
    "Baby & Kids": 0.8, "Garden, DIY & Car": 1.1, "Sports & Outdoors": 1.1, "Pets": 0.7,
}  # fmt: skip
LOYALTY, KNOWN_BRAND = 3.2, 0.3
OWNED = 0.03  # demand for a thing that the household has and that still serves
THINGS = [(re.compile(words), years) for words, years in (  # one per household, and the years it lasts
    (r"Smartphone|Flip Phone", 2.5), (r"Laptop(?! Backpack| Sleeve)|Gaming Desktop", 4), (r"Tablet, ", 4), (r"E-Reader", 5),
    (r"Smart TV|4K TV", 6), (r"Headphones|Earbuds|Headset", 2), (r"Speaker", 3), (r"Soundbar", 6), (r"Turntable", 8),
    (r"Multisport Watch|Tracker Band|Pedometer|Smartwatch", 3), (r"Printer", 5), (r"Office Chair|Gaming Chair", 5), (r"\bDesk\b(?! Lamp)", 6),
    (r"Monitor\b(?!.*Baby)", 5), (r"Wi-Fi|Router", 5), (r"Doorbell", 5), (r"Thermostat", 8), (r"Deadbolt|Lock\b", 8), (r"Streaming", 3),
    (r"Projector", 5), (r"Mattress(?! Pro| Top)", 8), (r"Bed Frame|Loft Bed", 8), (r"Sofa", 8), (r"Dining Table", 8), (r"Coffee Table", 8),
    (r"Recliner|Accent Chair|Armchair", 8), (r"Dresser", 8), (r"Bookcase|Bookshelf\b(?! Sp)", 5), (r"TV Stand", 8), (r"\bRug\b", 4),
    (r"Comforter|Duvet", 4), (r"Espresso|Pod Machine|Coffee Maker", 5), (r"Grinder", 6), (r"Kettle", 5), (r"Mixer", 7), (r"Blender", 4),
    (r"Air Fryer|Oven\b", 5), (r"Microwave", 7), (r"Refrigerator|Freezer", 8), (r"Pressure Cooker|Rice Cooker|Slow Cooker", 6),
    (r"Cookware Set|Pans? Set", 6), (r"Knife", 8), (r"Vacuum\b", 5), (r"Air Purifier (?!Rep)", 5), (r"Grill\b|Smoker|Griddle", 6),
    (r"Mower", 8), (r"Leaf Blower", 8), (r"Drill", 6), (r"Saw\b", 10), (r"Ladder", 10), (r"Tool Kit|Tool Set", 8), (r"Jack\b", 10),
    (r"Dash Cam", 5), (r"Jump Starter", 6), (r"Inflator", 6), (r"Stroller", 3), (r"Car Seat", 3), (r"Crib(?! Matt)|Bassinet", 4),
    (r"Baby Monitor", 4), (r"High Chair", 4), (r"Breast Pump", 3), (r"\bBike\b", 5), (r"Trainer|Treadmill|Rowing", 7), (r"Tent\b", 6),
    (r"Sleeping Bag", 6), (r"Hiking Boots", 2.5), (r"Suitcase|Carry-On", 5), (r"Camera", 5), (r"Piano|Keyboard with", 8), (r"Guitar(?!.*Strings)", 6),
    (r"Toothbrush|Flosser", 3), (r"Shaver|Trimmer", 4), (r"Hair Dryer|Multi-Styler|Flat Iron", 4), (r"(?<!Dog )Coat\b|Parka", 1.5),
    (r"\bSuit\b|Tuxedo", 4), (r"Rollator|Cane", 5), (r"Sewing Machine", 8), (r"Club Set", 8), (r"Rangefinder", 6), (r"Christmas Tree", 8),
    (r"Litter Box", 4), (r"Cat Tree", 4), (r"Dog Bed|Pet Bed|Orthopedic Bed", 2), (r"Tracking Collar", 3), (r"Aquarium|Tank\b", 6),
    (r"Backpack", 1.5), (r"Mirror", 6), (r"Humidifier", 4), (r"Fan\b", 4), (r"Heater", 5), (r"Lamp", 3), (r"Sheet Set", 2), (r"Pillow", 1.5),
)]  # fmt: skip
BOTTOMS = re.compile(r"\b(Pants|Jeans|Trousers|Chinos|Shorts|Skirt|Briefs?|Leggings|Tights|Joggers|Trunks|Knee|Slacks)\b")
LETTERS = ("XS", "S", "M", "L", "XL", "XXL")
KEEN = (0.0, 0.6, 1.0, 1.5)  # levels of caring about sales; people are put on the nearest
SHELF_LIFE = 120  # days for which a product counts as new


# What stops being a good buy once a circumstance is over, though the listing says nothing against it: a case for the iPhone they no longer have, food
# for the cat that died. "clash": also what clashes with that other kind. "subs" and "title": these goods.
AFTER: dict[str, dict[str, Any]] = {
    "iphone_home": {"clash": "android_home"},
    "android_home": {"clash": "iphone_home"},
    "big_dog": {"subs": {"Dogs", "Pet Health & Grooming"}},
    "heavy_chewer": {"subs": {"Dogs", "Pet Health & Grooming"}},
    "picky_cat": {"subs": {"Cats", "Pet Health & Grooming"}},
    "mouthing_toddler": {"subs": {"Nursery", "Feeding", "Diapers & Bathing", "Baby Clothing"}, "title": r"teeth|crinkle|soft blocks|stacking cups|push walker|play gym|puree|suction plate"},
    "sleeping_baby": {"subs": {"Nursery", "Feeding", "Baby Clothing", "Baby & Preschool Toys", "Games & Building Toys"}},  # a year old: things go in the mouth
    "helps_parent": {"title": r"easy|large|big button|arthritis|opener|grab|snap-front|side-elastic|magnetic clasp|lift recliner|50\+|pill organizer|blood pressure"},
    "old_tv": {"title": r"\d+ in .*\bTV\b|AV converter|antenna|universal remote"},  # they have just bought one
    "no_caffeine": {"title": r"decaf"},
    "low_vision": {"title": r"large (print|index|button)|big button|easy-read|talking|magnif|adults 50"},
    "back_injury": {"title": r"back brace|kneeler|lift recliner|easy rise"},
    "wrist_injury": {"title": r"one-hand|splint|jar opener|electric can opener|reacher|gel ice"},
    "sleeps_hot": {"title": r"cooling (bamboo|viscose)|gel cooling"},
    "no_outdoor_space": {"title": r"mower|blower|basketball|volleyball|raised garden|pathway|expandable hose|plant food"},  # some say yard, some only balcony
}
NO_PARTS = {"book", "clothing", "food", "shoes", "textile", "care", "liquid"}  # product_tags of goods that have nothing which could be missing
SAME_ROOF = ({"induction_hob", "narrow_stairs", "small_apartment", "tiny_counter", "no_outdoor_space", "old_wiring", "no_drilling"}, {"big_dog", "heavy_chewer"})
# who says that one of these is over has moved, or lost the dog: then the others are in doubt until they are told again


def stream(*parts: Any) -> Random:
    return Random(":".join(map(str, (SEED, *parts))))


def month_index(day: date) -> int:
    return (day.year - 2021) * 12 + day.month - 1


def month_start(index: int) -> date:
    return date(2021 + index // 12, index % 12 + 1, 1)


class Shelf:
    """The catalogue as arrays, in order of SKU."""

    def __init__(self, products: Mapping[str, Product], kinds: Mapping[str, Kind]) -> None:
        self.products = [products[k] for k in sorted(products)]
        self.index = {p.sku: i for i, p in enumerate(self.products)}
        self.kinds = dict(kinds)
        rows = self.products
        of = lambda f, kind=float: np.array([f(p) for p in rows], dtype=kind)
        self.price, self.defect, self.gift = of(lambda p: p.price), of(lambda p: p.defect_rate), of(lambda p: p.giftable)
        self.days = of(lambda p: p.consumable_days or 0)
        self.listed = of(lambda p: p.listed_on.toordinal(), int)
        self.gone = of(lambda p: (p.discontinued_on or date(2099, 1, 1)).toordinal(), int)
        self.subs = sorted({p.subcategory for p in rows})
        self.sub = of(lambda p: self.subs.index(p.subcategory), int)
        self.tag_names = sorted({t for p in rows for t in p.tags})
        self.tags = np.array([[p.tags.get(t, 0.0) for t in self.tag_names] for p in rows])
        self.tag_index = {t: i for i, t in enumerate(self.tag_names)}
        self.child_low = of(lambda p: p.child_age[0] if p.child_age else np.nan)
        self.child_high = of(lambda p: p.child_age[1] if p.child_age else np.nan)
        self.for_child = ~np.isnan(self.child_low)
        self.wear = [p.listing.attributes.get("department") for p in rows]
        self.is_wear = {w: of(lambda p, w=w: p.listing.attributes.get("department") == w, bool) for w in ("womens", "mens", "kids")}
        self.girls = of(lambda p: p.title.startswith("Girls'"), bool)
        self.boys = of(lambda p: p.title.startswith("Boys'"), bool)
        self.pets = of(lambda p: p.category == "Pets", bool)
        self.maternity = of(lambda p: p.subcategory == "Maternity", bool)
        self.size_kind = [_size_kind(p) for p in rows]
        self.made_for = {k: of(lambda p, w=w: p.listing.attributes.get("department") is not None and w in p.title.lower().replace("-", " ").split(), bool)
                         for k, w in MADE_FOR.items() if k in self.kinds}  # fmt: skip
        self.thing = of(lambda p: next((i for i, (words, _) in enumerate(THINGS) if words.search(p.title) and not p.consumable_days), -1), int)
        self.brand = [p.brand for p in rows]
        self.brand_id = {b: i for i, b in enumerate(sorted(set(self.brand)))}
        self.brands = of(lambda p: self.brand_id[p.brand], int)
        self.topic = [max(p.tags, key=lambda t, p=p: (p.tags[t], t), default=None) if p.child_age else None for p in rows]
        self._fame()
        usual = {s: median(p.price for p in rows if p.subcategory == s) for s in self.subs}
        self.level = of(lambda p: p.price / usual[p.subcategory])
        self.newer = {self.index[p.predecessor_sku]: i for i, p in enumerate(rows) if p.predecessor_sku}
        self.older = {new: old for old, new in self.newer.items()}
        self.has_parts = of(lambda p: not product_tags(p.store) & NO_PARTS, bool)
        self.calendars = list(dict.fromkeys(calendar_for(p.category, p.subcategory, p.title) for p in rows))
        self.calendar = of(lambda p: self.calendars.index(calendar_for(p.category, p.subcategory, p.title)), int)
        self.clash_of = {k: of(lambda p, k=k: k in self.verdict(self.index[p.sku], _middle(p))[0], bool) for k in self.kinds}
        self.subject_of = {k: self.clash_of[k] | of(lambda p, k=k: k in self.verdict(self.index[p.sku], _middle(p))[1], bool) for k in self.kinds}
        self.concerns = {k: of(lambda p, k=k: any(k in frozenset().union(*self.verdict(self.index[p.sku], z), self.unclear(self.index[p.sku], z))
                                                  for z in (None, *p.sizes)), bool) for k in self.kinds}  # fmt: skip
        self.after = {k: self._after(k) for k in self.kinds}
        self._seasons: dict[Any, np.ndarray] = {}

    def _after(self, kind: str) -> np.ndarray:
        """Products that a sensible reader may call a bad buy once this kind is over."""
        rule = AFTER.get(kind, {})
        named = re.compile(rule["title"], re.IGNORECASE) if "title" in rule else None
        out = np.array([p.subcategory in rule.get("subs", ()) or bool(named and named.search(p.title)) for p in self.products])
        return out | self.clash_of[rule["clash"]] if rule.get("clash") in self.kinds else out

    def _fame(self) -> None:
        rows = self.products
        self.fame = np.array([stream("fame", p.sku).gauss(0, 1) for p in rows])
        self.oversold = np.array([stream("listing", p.sku).gauss(0, 1) for p in rows])
        for p in sorted(rows, key=lambda p: (p.listed_on, p.sku)):
            if p.predecessor_sku:  # a new version of something popular is popular
                new, old = self.index[p.sku], self.index[p.predecessor_sku]
                for of in (self.fame, self.oversold):
                    of[new] = 0.7 * of[old] + 0.7 * of[new]
        self.popularity = np.exp(SPREAD * self.fame) * np.array([CATEGORY_DEMAND[p.category] for p in rows])

    @cache  # noqa: B019 - one shelf per process
    def verdict(self, i: int, size: str | None) -> tuple[frozenset[str], frozenset[str]]:
        """(kinds the product clashes with, kinds it is safe for), by its listing."""
        return judge(self.products[i].listing, size, self.kinds)

    @cache  # noqa: B019
    def unclear(self, i: int, size: str | None) -> frozenset[str]:
        """Kinds for which it is open to debate whether the product is a bad buy."""
        return doubts(self.products[i].listing, size, self.kinds)

    @cache  # noqa: B019
    def suits(self, size: str) -> np.ndarray:
        """1, or little where the title names another size of dog."""
        return np.array([UNSUITED if any(rx.search(p.title) and size not in fine for rx, fine in SUITS) else 1.0 for p in self.products])

    def on_sale(self, day: date) -> np.ndarray:
        n = day.toordinal()
        return (self.listed <= n) & (n < self.gone)

    def season(self, day: date, keen: float, waits: float) -> np.ndarray:
        key = day_of(day), keen, waits
        if key not in self._seasons:
            self._seasons[key] = np.array([c.on(key[0], keen, waits) for c in self.calendars])[self.calendar]
        return self._seasons[key]

    @cached_property
    def _mix(self) -> list[tuple[Calendar, float]]:
        shares = np.bincount(self.calendar, self.popularity * np.where(self.days > 0, 2.0, 1.0), len(self.calendars))
        return list(zip(self.calendars, (shares / shares.sum()).tolist()))

    @cache  # noqa: B019
    def rush(self, month: int, keen: float, waits: float) -> tuple[np.ndarray, np.ndarray]:
        """Of each day of a month: orders for oneself, and orders of presents, over an average day. Part of what people order knows no season."""
        first, after = month_start(month), month_start(month + 1)
        days = [day_of(first + timedelta(days=i)) for i in range((after - first).days)]
        rate = {d: 0.3 + 0.7 * sum(w * c.on(d, keen, waits) for c, w in self._mix) for d in set(days)}
        gift = {d: GIFTS.on(d, keen, waits) for d in set(days)}
        return np.array([rate[d] for d in days]), np.array([gift[d] for d in days])


def _middle(p: Product) -> str | None:
    return p.sizes[len(p.sizes) // 2] if p.sizes else None


def _size_kind(p: Product) -> str | None:
    if not p.sizes:
        return None
    if p.listing.attributes.get("department") == "kids":
        return "child"
    if p.sizes[0].isdigit():
        return "shoe"
    if p.sizes[0] in LETTERS:
        return "bottom" if BOTTOMS.search(p.title) else "top"
    return "other"


# --- one person --------------------------------------------------------------------------------------------------------------------------


def age_in(born: date, day: date) -> float:
    return (day - born).days / 365.25


def there(entry: Mapping[str, Any], day: date) -> bool:
    """Whether a member of the household or a pet was part of it on that day."""
    begin, end = entry.get("from"), entry.get("until")
    return (begin is None or _day(begin) <= day) and (end is None or day < _day(end))


def _day(value: Any) -> date:
    return value if isinstance(value, date) else date.fromisoformat(value)


class Wants:
    """One person's demand over time."""

    def __init__(self, person: Person, shelf: Shelf) -> None:
        self.p, self.shelf = person, shelf
        rng, t = stream(person.person_id, "wants"), person.traits
        income = float(person.demography.get("income") or 50_000)
        means = min(1.0, max(0.0, (math.log(max(income, 8_000)) - math.log(20_000)) / math.log(10)))  # 0 at 20,000 a year, 1 at 200,000
        self.comfort = 28 * 6.5**means * math.exp(rng.gauss(0, 0.2))  # a price that needs no second thought
        tilt = PRICE_TILT["wealth"] * (means - 0.5) + PRICE_TILT["status"] * (t["status"] - 0.35) + PRICE_TILT["thrift"] * (t["thrift"] - 0.5)
        dear = np.maximum(0.0, np.log(shelf.price / self.comfort))
        self.leaning = shelf.popularity * shelf.level**tilt * np.exp(-0.5 * (dear / 0.9) ** 2)
        ignores = rng.random() < 0.35 * (1 - t["thrift"])
        keen = 0.0 if ignores else 0.2 + 1.4 * t["thrift"] + 0.6 * t["impulsive"]
        self.keen = min(KEEN, key=lambda k: abs(k - keen))
        self.waits = 0.0 if ignores else round(0.8 * t["thrift"] * 2) / 2
        self.loyal = math.exp(LOYALTY * (t["brand_loyal"] - KNOWN_BRAND))
        self.likes: dict[Any, set[str]] = {}
        self._fits: dict[int, np.ndarray] = {}
        self._whose: dict[int, np.ndarray] = {}

    def fit(self, day: date) -> np.ndarray:
        """0 to 1: how well each product suits the household. Looked at anew every quarter."""
        key = month_index(day) // 3
        if key not in self._fits:
            self._fits[key], self._whose[key] = self._fit(month_start(key * 3 + 1))
        return self._fits[key]

    def whose(self, day: date) -> np.ndarray:
        """Which child each product would be for, counted as in `children` at the middle of the quarter; -1 for a grown-up."""
        self.fit(day)
        return self._whose[month_index(day) // 3]

    def born(self, day: date, child: int) -> date:
        return _day(self.children(month_start(month_index(day) // 3 * 3 + 1))[child]["born"])

    def _taste(self, day: date) -> np.ndarray:
        names = self.shelf.tag_index
        taste = np.zeros(len(names))
        for tag, w in STAPLES.items():
            if tag in names:
                taste[names[tag]] = w
        current: Mapping[str, float] = {}
        for since, weights in self.p.interests:
            if _day(since) <= day or not current:
                current = weights
        for tag, w in current.items():
            if tag in names:
                taste[names[tag]] = max(taste[names[tag]], w)
        for e in self.p.life:
            months, weight, tags = AFTER_EVENT.get(e.event, (0, 0.0, ()))
            if months and -30 <= (day - e.when).days < months * 30.4:
                for tag in tags:
                    taste[names[tag]] = max(taste[names[tag]], weight)
        own, _ = self._departments(day)
        for tag, department in (("womenswear", "womens"), ("menswear", "mens")):
            if department in own:
                taste[names[tag]] = max(taste[names[tag]], PLAIN_CLOTHES)
        return taste

    def _departments(self, day: date) -> tuple[set[str], str | None]:
        """What the person wears, and what a partner wears."""
        own = {"woman": {"womens"}, "man": {"mens"}}.get(self.p.gender, {"womens", "mens"})
        partner = next((h for h in self.p.household if h["relation"] in ("partner", "spouse") and there(h, day)), None)
        if not partner:
            return own, None
        theirs = {"woman": "womens", "man": "mens"}.get(partner.get("gender") or partner.get("sex") or "", None)
        return own, theirs or ("mens" if own == {"womens"} else "womens")

    def _fit(self, day: date) -> tuple[np.ndarray, np.ndarray]:
        s = self.shelf
        fit = (s.tags * self._taste(day)).max(axis=1)
        own, partner = self._departments(day)
        for department in ("womens", "mens"):
            if department not in own:
                fit = np.where(s.is_wear[department], PARTNER_CLOTHES if partner == department else 0.0, fit)
        fit = np.where(s.for_child & (s.tags.max(axis=1) < 0.4), 0.0, fit)
        fit = np.where(s.pets | s.maternity, 0.0, fit)
        animals = [a for a in self.p.pets if there(a, day)]
        for a in animals:
            tag = PETS.get(a["kind"])
            if tag in s.tag_index:
                fit = np.where(s.pets, np.maximum(fit, 0.7 * s.tags[:, s.tag_index[tag]] * self._suits(a)), fit)
        whose = np.full(len(fit), -1)
        for n, child in enumerate(self.children(day)):
            theirs = self._child_fit(child, day)
            whose = np.where(theirs > fit, n, whose)
            fit = np.maximum(fit, theirs)
        return fit, whose

    def _suits(self, animal: Mapping[str, Any]) -> np.ndarray:
        return self.shelf.suits(str(animal.get("size") or "medium")) if animal["kind"] == "dog" else np.ones(1)

    def children(self, day: date) -> list[Mapping[str, Any]]:
        """At home, or due within half a year."""
        return [h for h in self.p.household if h["relation"] in ("child", "grandchild") and h.get("born") and -0.5 < age_in(_day(h["born"]), day) < 18
                and (h.get("until") is None or day < _day(h["until"]))]  # fmt: skip

    def _child_fit(self, child: Mapping[str, Any], day: date) -> np.ndarray:
        s, born = self.shelf, _day(child["born"])
        age = age_in(born, day)
        gap = np.maximum(np.maximum(s.child_low - age, age - s.child_high), 0)
        fit = np.where(s.for_child, np.exp(-((np.nan_to_num(gap, nan=9.0) / (0.08 + 0.06 * max(age, 0))) ** 2)), 0.0)
        if born not in self.likes:  # drawn once, for good, and so visible in what is bought over the years
            rng, topics = stream(self.p.person_id, "likes", born), sorted({t for t in s.topic if t})
            self.likes[born] = set(rng.sample(topics, max(4, len(topics) // 4)))
        need = np.array([CHILD_NEED if t is None else CHILD_LIKES if t in self.likes[born] else CHILD_OTHER for t in s.topic])
        girl = (child.get("gender") or child.get("sex") or ("girl" if born.day % 2 else "boy")) in ("girl", "woman", "female", "f")
        return fit * need * np.where(s.boys if girl else s.girls, 0.0, 1.0)

    def base(self, day: date) -> np.ndarray:
        """Demand whatever the season, before anything owned or known. A strong interest counts for more than its share."""
        fit = self.fit(day)
        return np.where(fit >= 0.1, fit**SHARPNESS, 0.0) * self.leaning


def size_table(person: Person) -> dict[str, str]:
    return {k: str(v) for k, v in person.sizes.items() if isinstance(v, str | int)}


def child_size(age: float, sizes: Iterable[str]) -> str | None:
    """The size that a child of this age wears, from labels such as 6-9M, 5Y or European shoe sizes."""
    sizes = list(sizes)
    months = age * 12
    if sizes[0].endswith("M"):
        for s in sizes:
            low, high = map(float, s[:-1].split("-"))
            if low <= months < high:
                return s
        return None
    if sizes[0].endswith("Y"):
        years = {int(s[:-1]): s for s in sizes}
        return years.get(max(0, int(age))) or years.get(int(age) + 1)
    if sizes[0].isdigit():
        foot = str(round(18 + 1.65 * age + (1 if age > 3 else 1.5 * min(age, 1))))
        return foot if foot in sizes else None
    return sizes[min(len(sizes) - 1, max(0, int((age - 11) / 2)))] if age >= 11 else None
