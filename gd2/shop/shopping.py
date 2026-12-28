"""One person's years with the shop: orders, returns, contacts, and how they feel about the shop.

`Shopper(person, world).live()` steps month by month. Four chains run here (docs/spec.md): relationship, shopping, channel and, through
`talk.converse`, everything inside a conversation. Every return has its true odds, from one table and one function, `return_terms`.
The outcome is one draw. All numbers are our judgement unless they name a source in docs/research.md.
"""

from __future__ import annotations

import hashlib
import heapq
import math
import re
from collections.abc import Callable, Collection, Mapping
from dataclasses import dataclass, field
from datetime import date, datetime, time, timedelta
from itertools import accumulate
from random import Random
from typing import Any

import numpy as np

from .markov import ANY, Chain, Tally
from .seasons import day_of
from .talk import settlement
from .types import Brief, Circumstance, Person, Scene, ServiceAgent, Talk
from .wants import (
    FIRST_DAY,
    LAST_DAY,
    SEED,
    THINGS,
    Shelf,
    Wants,
    age_in,
    child_size,
    month_index,
    month_start,
    size_table,
    stream,
)

# --- the true odds ------------------------------------------------------------------------------------------------------------------------

RETURN_ODDS = {  # log-odds that the customer wants to send an order line back. Tuned to plausible return rates only, never to what a model can predict
    "intercept": -2.10,  # with everything else, and what the policy then turns down, about 15% of lines come back (spec)
    "habit": 2.4,  # times (return_habit - 0.4). A fixed personal level matters more than memory (research 6b)
    "defect": 8.0,  # times the product's defect rate, which is 0.01 to 0.2
    "listing": 0.3,  # times how far the listing oversells the product: standard normal, one per product
    "misfit": 1.05,  # per size step between what arrives and what fits
    "price": 0.6,  # times ln(price / the person's comfortable price), when above it
    "gift": 0.35,  # chosen for somebody else
    "impulse": 0.8,  # bought on a whim, outside the person's interests
    "consumable": -0.5,  # used up before anyone thinks of returning it
    "spare": 3.6,  # the second size or the runner-up, ordered to be compared and sent back
    "clash": 1.0,  # times the `effect` of each circumstance that the product runs into (source/circumstances.jsonl), 3.2 at most in all
    "relationship": 1.0,  # times MOOD_OF_STATE. Kept small, or the state would become the answer (research 6b)
}
CATEGORY_ODDS = {  # facts about goods, set once from docs/research.md: apparel 22-28%, electronics 12, home 10, accessories 10, beauty 5, pets, toys, food 3-8
    "Clothing & Shoes": 0.06, "Electronics": -0.42, "Sports & Outdoors": -0.20, "Home & Kitchen": -0.42, "Baby & Kids": -0.15,
    "Jewelry & Watches": -0.45, "Bags & Luggage": -0.45, "Beauty & Health": -0.60, "Garden, DIY & Car": -0.10, "Books & Hobbies": -0.55, "Pets": -0.45, "Grocery & Household": -0.75,
}  # fmt: skip
STATE_ODDS = {"wary": 0.15, "annoyed": 0.35, "loyal": -0.10}
MOST_CLASH = 3.2
BIAS_STEPS = 0.6  # a product that runs small or large is this many sizes off


def return_terms(shelf: Shelf, i: int, *, habit: float, comfort: float, off: float, gift: bool = False, whim: bool = False, spare: bool = False,
                 clash: tuple[str, ...] = (), state: str = "regular") -> dict[str, float]:  # fmt: skip
    """Every term of the log-odds of a return. `off`: size steps between what arrives and what fits, minus if too small."""
    c = RETURN_ODDS
    return {
        "intercept": c["intercept"] + CATEGORY_ODDS.get(shelf.products[i].subcategory, CATEGORY_ODDS[shelf.products[i].category]),
        "habit": c["habit"] * (habit - 0.4),
        "consumable": c["consumable"] * bool(shelf.days[i]),
        "defect": c["defect"] * float(shelf.defect[i]),
        "listing": c["listing"] * float(shelf.oversold[i]),
        "misfit": 0.0 if spare else c["misfit"] * abs(off),
        "price": c["price"] * max(0.0, math.log(float(shelf.price[i]) / comfort)),
        "gift": c["gift"] * gift,
        "impulse": c["impulse"] * whim,
        "spare": c["spare"] * spare,
        "clash": min(MOST_CLASH, c["clash"] * sum(shelf.kinds[k].effect for k in clash)),
        "relationship": c["relationship"] * STATE_ODDS.get(state, 0.0),
    }


def chance(terms: Mapping[str, float]) -> float:
    return 1 / (1 + math.exp(-sum(terms.values())))


# What a return would be due to if nothing special happened to the order.
ORDINARY = {"defect": 0.36, "not_as_described": 0.17, "regret": 0.35, "late": 0.12}
CAUSE_OF_TERM = {"defect": "defect", "listing": "not_as_described", "price": "price", "gift": "gift", "impulse": "regret", "spare": "spare",
                 "clash": "clash"}  # fmt: skip


def cause_weights(terms: Mapping[str, float], off: float) -> dict[str, float]:
    """The odds are a product, so a term of t explains exp(t) - 1 returns for each one that would have come back anyway."""
    weights = {cause: math.exp(terms[term]) - 1 for term, cause in CAUSE_OF_TERM.items() if terms[term] > 0}
    if terms["misfit"] > 0:
        weights["misfit_small" if off < 0 else "misfit_large"] = 1.6 * (math.exp(terms["misfit"]) - 1)
    for cause, w in ORDINARY.items():
        weights[cause] = weights.get(cause, 0.0) + w
    return weights


# --- what the policy turns down ------------------------------------------------------------------------------------------------------------

# Chances that a wish to return ends in a no, given why the thing should go back. Our judgement, set so that 4-6% of all attempts are denied, about a
# third each for being late, for goods that cannot go back, and for the condition they are in (docs/research.md). `final_sale` never happens: neither listing nor order has a place to say it.
OUR_FAULT = {"defect", "not_as_described", "late"}  # then it does not matter that it was opened or used
WINDOW = 30  # days from the delivery
TOO_LATE = {"base": 0.004, "burst": 0.018, "indecisive": 0.011}  # those who buy in bursts or cannot decide sit on things past the 30 days
HOLIDAYS = 1.7  # times that for what was ordered from Black Friday to Christmas
WORN = {"Clothing & Shoes": 0.021, "Sports & Outdoors": 0.021, "Garden, DIY & Car": 0.016, "Home & Kitchen": 0.013, "Baby & Kids": 0.012, "Electronics": 0.008,
        "Books & Hobbies": 0.008, "Pets": 0.012, "Beauty & Health": 0.010}  # fmt: skip
FOUND_IN_USE = 2.0  # times that where the thing clashes with the person, which often shows only in use
HYGIENE = {"Skincare", "Makeup", "Underwear & Sleepwear", "Personal & Oral Care", "Fragrance", "Haircare", "Shaving & Grooming", "Swimming"}
NOT_SEALED = re.compile(  # neighbors on the shelf that have no seal, and are worn or used like anything else
    r"Pajama|Night(shirt|gown)|[Rr]obe|Socks|Bonnet|Paddle Board|Kickboard|Goggles|Swim Vest|Reed Diffuser|First Aid|Flat Iron|Hair Dryer|Styler")
OPENED = 0.50  # of personal care and food that is not wanted, the part that was opened
FOOD = {"Pantry", "Snacks & Sweets", "Coffee & Tea", "Vitamins & Supplements"}
OWN_DAMAGE = {"defect": 0.022, "not_as_described": 0.005}  # they say it is broken; it looks dropped
PARTS = {"Electronics": 0.027, "Books & Hobbies": 0.027, "Baby & Kids": 0.027, "Home & Kitchen": 0.0165}  # a part that came with it is gone, where nothing is wrong with the thing
LESSONS = {"sooner": 0.35, "silent": 0.22}  # after a denial: asks sooner from then on, or often does not ask any more. The rest shrug
SOONER, SILENT = 0.3, 0.35  # those who ask sooner are late this much as often; those who gave up asking do not ask in this share of cases
DENIED_BY_TALK = 0.80  # the other denials are a form that comes back with "refused"


def denials(shelf: Shelf, i: int, cause: str, late: float, clash: bool) -> dict[str, float]:
    """Chance of each reason for a no. All of it is known when the order is placed, so the odds of a completed return are exact."""
    p = shelf.products[i]
    personal = p.subcategory in HYGIENE and not NOT_SEALED.search(p.store["title"])
    out = {"window": late, "customer_damage": 0.0 if personal or p.subcategory in FOOD else OWN_DAMAGE.get(cause, 0.0)}
    if cause not in OUR_FAULT and shelf.has_parts[i]:
        out["incomplete"] = PARTS.get(p.category, 0.0)
    if cause not in OUR_FAULT and cause != "spare":
        if personal:
            out["hygiene"] = OPENED
        elif p.subcategory in FOOD:
            out["opened_food"] = OPENED
        else:
            out["worn"] = WORN.get(p.category, 0.0) * (FOUND_IN_USE if clash else 1.0)
    return {k: v for k, v in out.items() if v}


# Approved, and never sent: the parcel is a bother, they forget, they get used to the thing. The request lapses and the order counts as kept.
# Fixed when the order is placed, like the denials, so the odds stay exact. No word of it reaches the conversation. Our judgement: 4-8% of what is approved.
NEVER_SENT = {"base": 0.012, "indecisive": 0.07, "impatient": 0.05}
UNSENT_CAUSE = {"defect": 0.5, "not_as_described": 0.75, "spare": 0.7, "price": 0.7, "clash": 0.85, "regret": 1.3, "gift": 1.2, "late": 1.3}  # else 1
BULKY = {"chair", "table", "shelf", "sofa", "rug", "vacuum", "cat_tree", "aquarium", "cage", "grill", "crib", "stroller", "car_seat", "appliance_box"}
UNWIELDY = 1.7  # times that for a parcel nobody likes to carry
LAPSES = 30  # days after the approval
DAWDLES = 0.15  # share of parcels that do arrive, but only after one to four weeks


def unsent(shelf: Shelf, i: int, cause: str, traits: Mapping[str, float]) -> float:
    """Chance that an approved return is never sent. The dearer the thing, the surer they are to go to the post office."""
    person = NEVER_SENT["base"] + NEVER_SENT["indecisive"] * traits["indecisive"] + NEVER_SENT["impatient"] * (1 - traits["patience"])
    price = min(1.5, max(0.25, (45 / float(shelf.price[i])) ** 0.4))
    return person * price * UNSENT_CAUSE.get(cause, 1.0) * (UNWIELDY if shelf.products[i].family in BULKY else 1.0)


FORM_REASONS = {  # what people tick on the form: coarse, and partly wrong
    "misfit_small": {"too_small": 82, "not_as_described": 6, "changed_mind": 4, "no_reason_given": 8},
    "misfit_large": {"too_large": 82, "not_as_described": 6, "changed_mind": 4, "no_reason_given": 8},
    "defect": {"defective": 78, "not_as_described": 14, "no_reason_given": 8},
    "not_as_described": {"not_as_described": 70, "changed_mind": 16, "defective": 4, "no_reason_given": 10},
    "regret": {"changed_mind": 62, "no_reason_given": 28, "not_as_described": 10},
    "price": {"changed_mind": 66, "no_reason_given": 26, "not_as_described": 8},
    "late": {"arrived_late": 74, "changed_mind": 14, "no_reason_given": 12},
    "gift": {"changed_mind": 46, "no_reason_given": 40, "not_as_described": 14},
    "spare": {"changed_mind": 58, "no_reason_given": 34, "not_as_described": 8},
}
SPARE_SIZE = {"too_small": 24, "too_large": 24, "changed_mind": 30, "no_reason_given": 22}  # the pair was two sizes of one thing
CLASH_SILENT = 0.12  # of clash returns on the form, no reason given at all


def form_reasons(cause: str, sized_spare: bool, codes: Mapping[str, float] | None) -> dict[str, float]:
    if cause == "clash" and codes:
        out = {k: v * (1 - CLASH_SILENT) for k, v in codes.items()}
        out["no_reason_given"] = out.get("no_reason_given", 0.0) + CLASH_SILENT
        return out
    return SPARE_SIZE if cause == "spare" and sized_spare else FORM_REASONS["regret" if cause == "clash" else cause]


# --- the relationship with the shop --------------------------------------------------------------------------------------------------------

# Per month, after research 6b, whose table lets half of all newcomers order only once. Our customers are chosen to have a history, so
# fewer of them lapse and more come back. That is a decision, not a finding.
RELATIONSHIP_CHAIN = Chain(
    "relationship",
    ("trying", "regular", "loyal", "wary", "annoyed", "lapsed", "gone"),
    {
        "trying": {"trying": 0.62, "regular": 0.27, "loyal": 0.02, "wary": 0.02, "annoyed": 0.01, "lapsed": 0.055, "gone": 0.005},
        "regular": {"regular": 0.936, "loyal": 0.03, "wary": 0.012, "annoyed": 0.004, "lapsed": 0.018},
        "loyal": {"regular": 0.03, "loyal": 0.962, "wary": 0.004, "annoyed": 0.001, "lapsed": 0.003},
        "wary": {"regular": 0.10, "loyal": 0.01, "wary": 0.81, "annoyed": 0.03, "lapsed": 0.045, "gone": 0.005},
        "annoyed": {"regular": 0.05, "wary": 0.17, "annoyed": 0.68, "lapsed": 0.08, "gone": 0.02},
        "lapsed": {"regular": 0.05, "loyal": 0.005, "wary": 0.005, "lapsed": 0.93, "gone": 0.01},
        "gone": {"lapsed": 0.002, "gone": 0.998},
    },
    by={  # log multipliers, research 6b
        "solved": {True: {ANY: {"regular": 0.7, "loyal": 0.7, "wary": -0.7, "annoyed": -1.5, "lapsed": -0.5, "gone": -0.5}}},
        "problem": {True: {ANY: {"loyal": -0.5, "wary": 1.5, "annoyed": 1.2, "lapsed": 0.3}}},
        "rebuffed": {True: {ANY: {"regular": -0.3, "loyal": -1.5, "wary": 2.2, "annoyed": 3.0, "lapsed": 0.5, "gone": 1.0}}},
        "fickle": {-1: {ANY: {"lapsed": -0.6, "annoyed": -0.4}}, 1: {ANY: {"lapsed": 0.6, "annoyed": 0.4}}},  # a trait of the person
    },
)
NEW, OLD = {"trying": 0.42, "regular": 0.48, "loyal": 0.10}, {"regular": 0.62, "loyal": 0.29, "wary": 0.04, "lapsed": 0.05}
HERE = (3.1, 6.75, 0.65)  # orders a year here = first * (orders_per_year / second) ** third: `orders_per_year` counts all shops of this kind, and
# those who order most spread it over more of them. About 280,000 lines in all (spec)
PACE = {"trying": 0.55, "regular": 1.0, "loyal": 1.55, "wary": 0.5, "annoyed": 0.25, "lapsed": 0.03, "gone": 0.0}  # of the person's own pace
CONTACT = {"trying": 1.1, "regular": 1.0, "loyal": 0.95, "wary": 1.25, "annoyed": 1.45}  # how readily they write rather than click

# --- what to buy next ------------------------------------------------------------------------------------------------------------------------

KIN = (  # subcategories that lead to each other
    {"Cookware", "Bakeware", "Kitchen Appliances", "Coffee & Tea Equipment", "Coffee & Tea", "Pantry"},
    {"Furniture", "Decor & Lighting", "Bedding & Bath", "Storage & Laundry"}, {"Vacuums & Cleaning Tools", "Household Supplies", "Storage & Laundry"},
    {"Phones & Accessories", "Audio", "Wearables", "Computers & Accessories"}, {"TV & Streaming", "Audio", "Gaming", "Smart Home"},
    {"Tools & Hardware", "Car Care & Accessories", "Smart Home"}, {"Gardening", "Lawn & Outdoor Living", "Grills & Outdoor Cooking"},
    {"Running", "Strength Training", "Yoga & Pilates", "Swimming", "Cycling", "Wearables"}, {"Camping & Hiking", "Fishing", "Bags & Luggage"},
    {"Skincare", "Makeup", "Haircare", "Fragrance", "Personal & Oral Care"}, {"Vitamins & Supplements", "Health & Mobility Aids"},
    {"Dresses & Skirts", "Shoes", "Jewelry & Watches", "Suits & Formalwear"}, {"Tops & T-Shirts", "Pants & Jeans", "Knitwear & Sweatshirts"},
    {"Coats & Jackets", "Shoes", "Knitwear & Sweatshirts"}, {"Nursery", "Feeding", "Diapers & Bathing", "Baby Clothing", "Strollers & Car Seats"},
    {"Kids' Clothing", "Kids' Shoes", "School & Study"}, {"Games & Building Toys", "Games & Puzzles", "Party & Seasonal"},
    {"Dogs", "Pet Health & Grooming"}, {"Cats", "Pet Health & Grooming"}, {"Fiction", "Nonfiction", "Office & Stationery"},
)  # fmt: skip
SAME_SUBCATEGORY, SAME_CATEGORY, KINDRED = 1.5, 1.5, 2.2


def shopping_chain(shelf: Shelf) -> Chain:
    """The next kind of product given the last. The row says only what follows from what; `pull` holds how much this person wants each
    kind today: interests, season, life, means, what they own and what they know to avoid."""
    category = {p.subcategory: p.category for p in shelf.products}

    def lift(a: str, b: str) -> float:
        if a == b:
            return SAME_SUBCATEGORY
        return (KINDRED if any({a, b} <= kin for kin in KIN) else 1.0) * (SAME_CATEGORY if category[a] == category[b] else 1.0)

    rows = {a: {b: lift(a, b) for b in shelf.subs} for a in shelf.subs} | {"start": dict.fromkeys(shelf.subs, 1.0)}
    rows = {a: {b: w / sum(row.values()) for b, w in row.items()} for a, row in rows.items()}
    return Chain("shopping", ("start", *shelf.subs), rows, extra=("pull",),
                 adjust=lambda state, weights, given: {b: w * given["pull"][b] for b, w in weights.items()})  # fmt: skip


# --- how to reach the shop ------------------------------------------------------------------------------------------------------------------

_FIRST = {"email": 0.36, "chat": 0.30, "phone": 0.34}
_AGES = {"18-34": (37, 41, 22), "35-54": (36, 33, 31), "55-64": (35, 24, 41), "65+": (33, 15, 52)}  # research 6c, step 5
CHANNEL_CHAIN = Chain(
    "channel",
    ("first", "email", "chat", "phone"),
    dict.fromkeys(("first", "email", "chat", "phone"), _FIRST),
    by={
        "age": {a: {ANY: {c: math.log(n / 100 / _FIRST[c]) for c, n in zip(_FIRST, shares)}} for a, shares in _AGES.items()},
        "went": {"well": {c: {c: 1.0} for c in _FIRST}, "badly": {c: {c: -0.7} for c in _FIRST}},
        "urgent": {True: {ANY: {"phone": 0.7}}},
        "likes": {c: {ANY: {c: 0.8}} for c in _FIRST},  # the channel this person favours beyond what their age says
    },
)


def age_band(age: float) -> str:
    return "18-34" if age < 35 else "35-54" if age < 55 else "55-64" if age < 65 else "65+"


START_MOOD = {"calm": 45, "confused": 20, "annoyed": 27, "angry": 8}  # research 6c, step 3
WORSE = {"wary": 0.35, "annoyed": 0.7}  # chance to arrive one step worse in these states
ONE_WORSE = {"calm": "annoyed", "confused": "annoyed", "annoyed": "angry", "angry": "angry"}
KINDER = {"advice": {"calm": 62, "confused": 36, "annoyed": 2}, "spare": {"calm": 75, "confused": 20, "annoyed": 5}}

# --- contacts --------------------------------------------------------------------------------------------------------------------------------

BY_TALK = {  # share of returns that go through a conversation; about 40% over all (spec; no public figure exists)
    "defect": 0.56, "not_as_described": 0.46, "late": 0.50, "misfit_small": 0.34, "misfit_large": 0.34, "regret": 0.30, "price": 0.28,
    "gift": 0.36, "spare": 0.16, "clash": 0.50,
}  # fmt: skip
DELIVERY = 0.05  # chance per order of a question about the parcel
PATHS = {"late": 28, "stuck": 14, "not_there": 16, "wrong_door": 8, "damaged_box": 8, "address_before": 5, "address_after": 5, "signature": 8, "split": 8,
         "holiday": 25}  # what it is about, as far as it can be true of the order
TORN = 1 / 6  # of those who ask for advice, the ones who hesitate between two things
RELATIVES = {"kids": ("nephew", "niece", "godson", "goddaughter"), "womens": ("sister", "cousin", "friend", "coworker"),
             "mens": ("brother", "cousin", "friend", "coworker")}  # fmt: skip
ADVICE = {"wary": 0.19}  # chance per order that they ask before buying; elsewhere:
ADVICE_ELSE = 0.10
ASIDE = 0.35  # of those who ask and bring up nothing of their own, the ones who ask about something that would concern others
ADVISED = (0.55, 0.12)  # chance that they then buy what they asked about; the second where they know of a circumstance that it clashes with
DISPUTE = 0.03  # chance per return by form that they have to ask where the money is
EXCHANGE = 0.35  # of misfits in a conversation, those that want the other size
TELL = {"cause": (0.60, 0.32), "refused": (0.55, 0.40), "asked": (0.55, 0.40), "near": (0.50, 0.45), "passing": (0.08, 0.28), "ended": (0.15, 0.40),
        "over": (0.70, 0.25), "over_passing": 0.30}
# chance to bring a circumstance up: base, plus this times openness. "cause": it is why the thing goes back. "asked": advice on a product it
# bears on. "near": the talk is about a product it bears on, or about a parcel and it is about the home. "passing": about anything else.
# "refused": it bears on the product and the return is being turned down: people argue, and then the real reason comes out.
# "over": the shop had been told, it is over, and the talk is about a product it bears on: "we have gas now, so". "over_passing": the same about
# anything else. Set so that about half of what people know about themselves comes up over the years
AT_THE_DOOR = {"home", "family"}  # groups that bear on a delivery
AGAIN = 0.35  # times this for what the shop was told before
PHOTO = {"defect": 0.52, "not_as_described": 0.34, "shown": 0.85, "asked": 0.60, "beside": 0.25, "misfit_small": 0.05, "misfit_large": 0.05, "else": 0.03}  # in email and chat.
# "shown": where a circumstance that a camera can show is the matter; "asked": where it bears on what they ask about; "beside": on what goes back
A_WIDTH = re.compile(r"\b(2\d|3\d|[Tt]hirty)[ -]inch")
OURS = {"wrong_item", "missing_part", "size_off", "colour_off"}  # faults that no customer can have caused
PHOTO_ROLE = {"repeats": 0.35, "only": 0.35, "off": 0.30}  # off: looks fine, contradicts, or shows nothing useful

# --- shopping habits ------------------------------------------------------------------------------------------------------------------------

BASKET = (0.08, 0.50)  # chance of one more line in an order: base, plus this times `bulk`
WHIM = (0.01, 0.09)  # chance of a whim: base, plus this times `impulsive`
GIFTS = (0.03, 0.18)  # share of orders that are presents, over the year: base, plus this times `gift_giver`
SPARE = (0.70, 0.10)  # chance to add a second size, or a similar thing, times `indecisive` ** 1.5
COMPARES = 0.40  # chance that someone who orders to compare does so with clothes, shoes and bedding
SLIP, CHILD_SLIP, GIFT_SLIP = 0.19, 0.25, 0.32  # chance to order one size off
DISCOUNT = (0.02, 0.60)
OFFERS, DEALS = (5, 10, 10, 15, 20, 20, 25, 30), (15, 20, 20, 25, 30, 30, 35, 40, 50)
SWING, PACE_LASTS = (0.10, 0.70), 0.88  # the pace of buying wanders: log-normal, correlated from quarter to quarter
BUSY = {"moved_home": 2.0, "bought_home": 2.2, "birth": 1.5, "new_pet": 1.4, "married": 1.3}  # for four months
CARE = (0.70, 0.85)  # people who know a circumstance buy this much less of what clashes with it
AGAIN_BUY = 0.45  # chance that something used up is bought here again
NEWS = 3.0  # a change in what the shop was told is this much likelier to be why they ask than anything else
ON_THE_MIND = 1.5  # demand for goods that a circumstance bears on, badly or well
LEARN_KEPT = 0.25  # chance to notice a circumstance from a bad buy that was kept
SELF_ONLY = {"body", "taste", "habit"}  # groups that concern what people buy for themselves
PRICE_CAP = 6.0  # nobody pays more than this many times their comfortable price


@dataclass
class Line:
    line_id: str
    i: int
    size: str | None
    source: str  # own | again | gift | whim | spare | twin
    off: float
    qty: int
    discount: int
    price: float
    clash: tuple[str, ...]
    terms: dict[str, float]
    p: float  # chance of a completed return: they want it, ask for it, the shop accepts, and they send it
    returned: bool
    cause: str
    wants: bool = False  # wants to send it back
    denied: str | None = None  # asked, and the policy said no: one of DENIALS
    safe: tuple[str, ...] = ()  # the person's circumstances that the product is made for, or is fine with
    unsent: bool = False  # asked, the shop said yes, and it never came back
    opened: datetime | None = None  # when they ask for the return

    @property
    def asked(self) -> bool:
        return self.returned or self.unsent or self.denied is not None


@dataclass
class Order:
    order_id: str
    at: datetime
    gift_option: bool
    ship_to: str
    state: str
    lines: list[Line]
    gift_for: str | None = None
    delivered: datetime | None = None  # None: it never came
    promised: datetime | None = None
    trouble: str | None = None  # what the talk about the delivery is about, if there is one: a key of PATHS


@dataclass
class Told:
    at: datetime  # the end of the conversation
    kind: str
    how: str  # text | photo | both | ended
    conversation_id: str


@dataclass
class History:
    """All that a life in the shop leaves behind: store records and hidden notes, still together."""

    person: Person
    customer: dict[str, Any]
    comfort: float
    orders: list[Order] = field(default_factory=list)
    returns: list[dict[str, Any]] = field(default_factory=list)
    talks: list[dict[str, Any]] = field(default_factory=list)  # store records
    notes: list[dict[str, Any]] = field(default_factory=list)  # hidden side of each talk
    scenes: list[Scene] = field(default_factory=list)
    told: list[Told] = field(default_factory=list)
    hearsay: list[Told] = field(default_factory=list)  # what they told of others, which sounds alike
    states: list[str] = field(default_factory=list)  # one per month since `first_month`
    first_month: int = 0
    kicks: list[tuple[bool, bool, bool]] = field(default_factory=list)  # solved, problem, rebuffed: what moved states[n] to states[n + 1]
    fickle: int = 0
    contacts: list[tuple[str, str, dict[str, Any]]] = field(default_factory=list)  # steps of the channel chain
    learned: dict[str, date] = field(default_factory=dict)
    lessons: list[tuple[datetime, str]] = field(default_factory=list)  # what denials taught them, from when: a key of LESSONS

    def state_at(self, day: date) -> str:
        return self.states[min(max(0, month_index(day) - self.first_month), len(self.states) - 1)]

    def learned_to(self, lesson: str, at: datetime) -> bool:
        return any(what == lesson and when < at for when, what in self.lessons)


class World:
    """What all shoppers share. One per process."""

    def __init__(self, shelf: Shelf, agents: list[ServiceAgent], converse: Callable[[Brief], Talk],
                 defects: Callable[[dict[str, Any], str], list[str]], can_end: Collection[str]) -> None:  # fmt: skip
        """`defects(product, cause)`: what can be wrong with it, among what customers have words for. `can_end`: kinds with words for "not any more"."""
        self.shelf, self.agents, self.converse, self.defects, self.can_end = shelf, agents, converse, defects, can_end
        self.names = {a.agent_id: a.name for a in agents}
        self.chain = shopping_chain(shelf)
        self.tallies: dict[str, Tally] = {"shopping": Tally()}

    def photograph(self, rng: Random, photo_id: str, i: int, size: str | None, price: float, shows: str, subject: str, person: Person) -> Scene:
        """The scene behind a photo; docs/photos.md lists what each subject reads from `params`. What belongs to the person stays the same."""
        p, own = self.shelf.products[i], stream(person.person_id, "photos")
        params: dict[str, Any] = {"family": p.family, "hex": p.photo_colour, "title": p.title, "skin": own.randrange(5), "inches": own.randint(25, 29)}
        if p.sizes and size in p.sizes:
            at = p.sizes.index(size)
            params["sizes"] = [size, p.sizes[at + 1] if at + 1 < len(p.sizes) else p.sizes[at - 1]]
        params["price"] = price
        colour = str(p.listing.attributes.get("colour") or "")
        quality = min(1.0, max(0.05, rng.betavariate(2.6, 1.6)))
        return Scene(photo_id, p.sku, p.subcategory, colour, shows, subject, rng.randrange(1 << 31), round(quality, 3), params)

    def agent(self, rng: Random, channel: str, day: date) -> ServiceAgent:
        there = [a for a in self.agents if channel in a.channels and a.hired <= day and (a.left is None or day < a.left)]
        return rng.choice(there or [a for a in self.agents if channel in a.channels])


def door_photo(number: str) -> str | None:
    """Whether the driver took a photo of the right door, where nothing was found."""
    return "own" if stream(number, "door").random() < 0.4 else None


def opaque(prefix: str, *parts: Any, length: int = 10) -> str:
    """An ID that says nothing. 30^10 are enough that no two of a million are the same."""
    digest = hashlib.sha256(":".join(map(str, (SEED, prefix, *parts))).encode()).digest()
    return prefix + "".join("23456789ABCDEFGHJKMNPQRSTVWXYZ"[b % 30] for b in digest[:length])


def dents(p: Any) -> bool:
    """Metal cookware does not crack, it dents."""
    metal = re.search(r"steel|alumin|copper", p.title, re.IGNORECASE) and not re.search(r"cast iron|enamel", p.title, re.IGNORECASE)
    return bool(metal) and p.family in ("pan", "pot", "baking_tin", "kettle")


def active(c: Circumstance, day: date) -> bool:
    return c.since <= day and (c.until is None or day < c.until)


def concerns_self(shelf: Shelf, kind: str) -> bool:
    return shelf.kinds[kind].group in SELF_ONLY and kind != "orders_to_compare"


def clock(rng: Random, day: date) -> datetime:
    by_hour = (1, 1, 0, 0, 0, 1, 2, 4, 5, 6, 7, 7, 8, 7, 6, 6, 6, 7, 8, 10, 11, 10, 6, 3)
    return datetime(day.year, day.month, day.day, rng.choices(range(24), by_hour)[0], rng.randrange(60), rng.randrange(60))


def draw(rng: Random, weights: np.ndarray) -> int | None:
    total = np.cumsum(weights)
    if not total[-1] > 0:
        return None
    return min(int(np.searchsorted(total, rng.random() * total[-1], side="right")), int(np.flatnonzero(weights)[-1]))


def choose(rng: Random, weights: Mapping[Any, float]) -> Any:
    return rng.choices(list(weights), list(weights.values()))[0]


class Shopper:
    def __init__(self, person: Person, world: World) -> None:
        self.p, self.world, self.shelf, self.t = person, world, world.shelf, person.traits
        self.id = person.person_id
        self.rng = stream(self.id, "orders")
        self.wants = Wants(person, self.shelf)
        self.sizes = size_table(person)
        rng = stream(self.id, "account")
        self.opened = person.account_opened
        self.h = History(person, self._customer(rng), self.wants.comfort)
        self.start = max(self.opened, FIRST_DAY)
        self.h.first_month = month_index(self.start)
        self.h.fickle = rng.choices((-1, 0, 1), (30, 40, 30))[0]
        self.giving = GIFTS[0] + GIFTS[1] * self.t["gift_giver"]
        self.state = choose(rng, NEW if self.opened >= FIRST_DAY else OLD)
        self.care = {c.kind: rng.uniform(*CARE) for c in person.circumstances}
        self.known: dict[str, date] = {c.kind: c.known_from for c in person.circumstances if c.known_from}
        self.recipients = [self._recipient(rng, n) for n in range(rng.choice((1, 2, 2, 3)))]
        self.partner_size = {"top": rng.choice("SMML"), "bottom": rng.choice("SMML"), "shoe": None}
        self.partner_foot = rng.randint(0, 4)
        taste = person.channel_taste
        usual = dict(zip(CHANNEL_CHAIN.rows["first"], _AGES[age_band(age_in(person.born, date(2024, 1, 1)))]))
        self.likes_channel = max(taste, key=lambda c: (taste[c] / usual[c], c)) if taste else None
        self.channel, self.went = "first", None
        self.last_sub = "start"
        n = len(self.shelf.products)
        self.block = np.ones(n)  # factor on demand from what was bought: 0 for what was bought already, OWNED for a thing that still serves
        self.until = np.zeros(n)  # the day from which that factor no longer counts
        self.had = np.zeros(n, dtype=bool)
        self.recent: list[tuple[int, int, float]] = []  # (day, subcategory, factor) of durable purchases
        self.brands = np.zeros(len(self.shelf.brand_id), dtype=bool)
        self.due: list[tuple[date, int, str | None, float, str]] = []  # from when, what, size, size offset, source
        self.has = {c.kind for c in person.circumstances}
        self.kick = [False, False, False]
        self.queue: list[tuple[datetime, int, Callable[[datetime], None]]] = []
        self.n = 0

    # --- set-up ---

    def _customer(self, rng: Random) -> dict[str, Any]:
        """The region is that of the day the account was opened: nobody tells the shop of a move, and a later one would be news from the future."""
        homes = self.p.demography.get("homes") or [self.p.demography]
        then = [x for x in homes if str(x.get("from") or "") <= self.opened.isoformat()] or homes[:1]
        return {"customer_id": opaque("C", self.id), "account_opened": self.opened.isoformat(), "region": str(then[-1]["region"]),
                "marketing_opt_in": rng.random() < 0.3 + 0.4 * self.t["thrift"]}  # fmt: skip

    def _recipient(self, rng: Random, number: int) -> tuple[np.ndarray, str]:
        """What a relative or friend would be glad of, and who that is."""
        who = lambda group: stream(self.id, "recipient", number).choice(RELATIVES[group])
        s = self.shelf
        if rng.random() < 0.3:
            age = rng.uniform(1, 14)
            fit = np.where(s.for_child & (s.child_low <= age) & (age <= s.child_high), 0.8, 0.0)
            return np.where(np.array([k is not None for k in s.size_kind]), 0.3, 1.0) * fit, who("kids")
        department, other = rng.choice((("womens", "mens"), ("mens", "womens")))
        tags = set(rng.sample(s.tag_names, 6))
        fit = np.array([max([w for t, w in p.tags.items() if t in tags], default=0.0) for p in s.products])
        fit = np.where(s.is_wear[department], np.maximum(fit, 0.35), fit)
        return np.where(s.is_wear[other] | s.is_wear["kids"] | s.pets, 0.0, fit), who(department)

    # --- the years ---

    def live(self) -> History:
        rng, h = self.rng, self.h
        pace, chain_rng = self._pace(), stream(self.id, "relationship")
        yearly = HERE[0] * (self.p.orders_per_year / HERE[1]) ** HERE[2]
        burst = 0.35 * (1.6 / 0.35) ** self.t["burst"]  # spread of the gaps between orders over their mean
        need = 0.0 if self.opened >= FIRST_DAY else rng.random()  # an account is opened to buy something
        for month in range(h.first_month, month_index(LAST_DAY) + 1):
            if h.states:
                solved, problem, rebuffed = self.kick
                h.kicks.append((solved, problem, rebuffed))
                self.state = RELATIONSHIP_CHAIN.step(chain_rng, self.state, solved=solved, problem=problem, rebuffed=rebuffed, fickle=h.fickle)
                self.kick = [False, False, False]
            h.states.append(self.state)
            own, gifts = self.shelf.rush(month, self.wants.keen, self.wants.waits)
            daily = (1 - self.giving) * own + self.giving * gifts
            if month == h.first_month:
                daily = np.where(np.arange(1, len(daily) + 1) < self.start.day, 0.0, daily)
            rate = np.cumsum(daily) * yearly / 365.25 * PACE[self.state] * pace[month - h.first_month]
            passed = 0.0
            while rate[-1] - passed >= need:
                passed += need
                day = month_start(month) + timedelta(days=int(np.searchsorted(rate, passed, side="left")))
                share = self.giving * gifts[day.day - 1] / daily[day.day - 1] if daily[day.day - 1] else 0.0
                self._at(clock(rng, max(day, self.start)), lambda at, share=share: self._order(at, share))
                need = rng.gammavariate(burst**-2, burst**2) * 1.0
            need -= rate[-1] - passed
            self._run_until(datetime.combine(month_start(month + 1), time()))
        h.learned = dict(self.known)
        h.orders.sort(key=lambda o: o.at)
        return h

    def _at(self, when: datetime, what: Callable[[datetime], None]) -> None:
        self.n += 1
        heapq.heappush(self.queue, (when, self.n, what))

    def _run_until(self, end: datetime) -> None:
        while self.queue and self.queue[0][0] < end:
            when, _, what = heapq.heappop(self.queue)
            what(when)

    def _pace(self) -> list[float]:
        """By month: wandering without a reason, and busy months after events in life."""
        rng, t = stream(self.id, "pace"), self.t
        months = month_index(LAST_DAY) - self.h.first_month + 1
        swing = min(0.6, SWING[0] + SWING[1] * (0.5 * t["burst"] + 0.25 * t["novelty"] + 0.25 * t["impulsive"]) * rng.uniform(0.3, 2.0))
        values = [rng.gauss(0, 1)]
        while len(values) < months // 3 + 2:
            values.append(PACE_LASTS * values[-1] + math.sqrt(1 - PACE_LASTS**2) * rng.gauss(0, 1))
        out = []
        for m in range(months):
            x = m / 3
            between = values[int(x)] + (x - int(x)) * (values[int(x) + 1] - values[int(x)])
            out.append(math.exp(swing * between - swing**2 / 2))
        for e in self.p.life:
            first = month_index(e.when) - self.h.first_month
            for m in range(max(0, first), min(months, first + 4)):
                out[m] *= BUSY.get(e.event, 1.0)
        return out

    # --- an order ---

    def _order(self, at: datetime, gift_share: float) -> None:
        rng, day, t = self.rng, at.date(), self.t
        size, more = 1, BASKET[0] + BASKET[1] * t["bulk"]
        while size < 6 and rng.random() < more:
            size += 1
        gift = rng.random() < gift_share
        order_id = opaque("O", self.id, at.isoformat())
        picked: list[tuple[int, str | None, str, float]] = []  # (product, size, source, size steps off)
        if gift:
            fit, gift_for = rng.choice(self.recipients)
            for _ in range(min(size, 2)):
                if found := self._gift(rng, day, fit, picked):
                    picked.append(found)
        if not picked:
            gift = False
            if rng.random() < ADVICE.get(self.state, ADVICE_ELSE):
                self._ask_advice(at)
            picked = self._basket(rng, day, size)
            if picked and (spare := self._spare(rng, day, picked)):
                picked.append(spare)
        if not picked:
            return
        rng.shuffle(picked)
        compared = {self.shelf.products[i].subcategory for i, _, source, _ in picked if source == "spare"}
        lines = [self._line(rng, f"L{n}", at, *x, compared) for n, x in enumerate(picked, 1)]
        option, other = gift and rng.random() < 0.6, rng.random() < (0.5 if gift else 0.04)
        order = Order(order_id, at, option, "other" if other else "home", self.state, lines, gift_for if gift else None)
        self.h.orders.append(order)
        for line in lines:
            self._after(order, line)
        call = at + timedelta(days=rng.uniform(4, 12)) if rng.random() < DELIVERY else None
        if found := self._deliver(order, call):
            self._at(found[0], lambda when: self._parcel(when, order, found[1]))

    def _deliver(self, order: Order, call: datetime | None) -> tuple[datetime, Line] | None:
        """When the parcel comes, and what the customer who calls about it at `call` has to say: (when they do, about which line).

        Whoever sends something back has got it before, and the policy counts its 30 days from the delivery. So the returns come first here."""
        rng, days = stream(self.id, "parcel", order.order_id), lambda n: timedelta(days=n)
        asked = [x for x in order.lines if x.opened]
        due = min((x.opened - days(WINDOW + 1.2 if x.denied == "window" else 1.0) for x in asked), default=None)  # it is there by then
        order.promised, order.delivered = order.at + days(rng.uniform(2.5, 5)), order.at + days(rng.triangular(1.2, 5, 2.8))
        if slow := [x for x in asked if x.cause == "late"]:
            order.delivered = max(order.at + days(rng.uniform(7, 16)), min(x.opened for x in slow) - days(rng.uniform(1, 3)))
        if due:
            order.delivered = min(order.delivered, due)
        if slow:
            order.promised = min(order.promised, order.delivered - days(1))
        found = self._trouble(rng, order, call, due, bool(slow)) if call else None
        if order.delivered:
            day = max(order.delivered.date(), order.at.date() + days(1))
            order.delivered = datetime.combine(day, datetime.min.time()) + timedelta(minutes=rng.randint(9 * 60, 19 * 60))
        return found

    def _trouble(self, rng: Random, order: Order, call: datetime, due: datetime | None, slow: bool) -> tuple[datetime, Line] | None:
        days, free = lambda n: timedelta(days=n), [x for x in order.lines if not x.opened]
        waits = due is None or due > call + days(1)
        if not waits and slow and due > order.at + days(5):  # they ask where it is before it comes, and send it back after
            call, waits = order.at + (due - order.at) * rng.uniform(0.6, 0.8), True
        can = dict.fromkeys(("late", "stuck", "signature", "address_before"), waits) | dict.fromkeys(("not_there", "wrong_door", "address_after"), due is None)
        can |= {"holiday": waits and (11, 22) <= (order.at.month, order.at.day) <= (12, 24), "damaged_box": bool(free) and not slow,
                "split": bool(free) and len(order.lines) > 1 and not slow}  # fmt: skip
        if slow:
            can |= dict.fromkeys(("signature", "address_before"), False)
        if not (paths := {k: w for k, w in PATHS.items() if can[k]}):
            return None
        order.trouble = path = choose(rng, paths)
        line = rng.choice(free or order.lines)
        if path in ("late", "stuck", "holiday", "signature", "address_before"):
            if path == "address_before":
                call = order.at + days(rng.uniform(0.1, 1.2))
            order.promised = min(order.promised, call - days(0.5)) if path != "address_before" else order.promised
            if not slow:
                order.delivered = max(order.delivered, call + days(rng.uniform(1, 6)))
                order.delivered = min(order.delivered, due) if due else order.delivered
        elif path in ("not_there", "wrong_door", "address_after"):
            order.delivered = None
        else:
            order.delivered = min(order.delivered, call - days(1))
        return call, line

    def _line(self, rng: Random, line_id: str, at: datetime, i: int, size: str | None, source: str, off: float, compared: set[str]) -> Line:
        s, day = self.shelf, at.date()
        sale = day_of(day).sale
        discount, qty = 0, 1
        if rng.random() < 0.9 * sale * (1 - 1 / s.calendars[s.calendar[i]].sale):
            discount = rng.choice(DEALS)
        elif rng.random() < DISCOUNT[0] + DISCOUNT[1] * self.t["thrift"]:
            discount = rng.choice(OFFERS)
        if s.days[i] and not size:
            bulk = self.t["bulk"]
            qty = rng.choices((1, 2, 3, 4), (100 - 60 * bulk, 8 + 30 * bulk, 2 + 15 * bulk, 15 * bulk**2))[0]
        clash, safe = ((), ()) if source == "gift" else self.bearing(i, size, day, bool(compared & {s.products[i].subcategory}))
        return self.settle(rng, line_id, at, i, size, source, off, qty, discount, clash, safe, self.state)

    def settle(self, rng: Random, line_id: str, at: datetime, i: int, size: str | None, source: str, off: float, qty: int, discount: int,
               clash: tuple[str, ...], safe: tuple[str, ...], state: str) -> Line:  # fmt: skip
        """The true odds, and then the draws. In `terms`, "policy" is what silence, denials and parcels never sent take off the log-odds of wanting to return it."""
        terms = return_terms(self.shelf, i, habit=self.t["return_habit"], comfort=self.wants.comfort, off=off, gift=source == "gift",
                             whim=source == "whim", spare=source == "spare", clash=clash, state=state)  # fmt: skip
        wish, weights = chance(terms), cause_weights(terms, off)
        late, asks = self._too_late(at), 1 - SILENT * self.h.learned_to("silent", at)
        no = {cause: denials(self.shelf, i, cause, late, cause == "clash") for cause in weights}
        lost = {cause: unsent(self.shelf, i, cause, self.t) for cause in weights}
        p = wish * asks * sum(w * (1 - sum(no[cause].values())) * (1 - lost[cause]) for cause, w in weights.items()) / sum(weights.values())
        terms["policy"] = math.log(p / (1 - p)) - math.log(wish / (1 - wish))
        cause = choose(rng, weights)
        wants, spoke, luck = rng.random() < wish, rng.random() < asks, rng.random()
        reasons, bounds = list(no[cause]), [*accumulate(no[cause].values())]
        denied = next((k for k, bound in zip(reasons, bounds) if luck < bound), None) if wants and spoke else None
        approved = wants and spoke and denied is None
        never = stream(self.id, "sends", line_id, at.isoformat()).random() < lost[cause] and approved  # a stream of its own: nothing else can hang on it
        price = round(float(self.shelf.price[i]) * (1 - discount / 100), 2)
        return Line(line_id, i, size, source, off, qty, discount, price, clash, terms, p, approved and not never, cause, wants, denied, safe, never)

    def _too_late(self, at: datetime) -> float:
        """Chance that a return is only asked for once the window has closed."""
        late = TOO_LATE["base"] + TOO_LATE["burst"] * self.t["burst"] + TOO_LATE["indecisive"] * self.t["indecisive"]
        return late * (HOLIDAYS if (11, 20) <= (at.month, at.day) <= (12, 25) else 1) * (SOONER if self.h.learned_to("sooner", at) else 1)

    def bearing(self, i: int, size: str | None, day: date, compared: bool = False) -> tuple[tuple[str, ...], tuple[str, ...]]:
        """(circumstances that hold on that day and that this product runs into, those that it is safe for)."""
        holds = [c.kind for c in self.p.circumstances if active(c, day)]
        if not holds:
            return (), ()
        clash, safe = self.shelf.verdict(i, size)
        mine = self._for_self(i, day)
        fits = lambda k: (mine or not concerns_self(self.shelf, k)) and not (compared and k == "orders_to_compare")
        return tuple(k for k in holds if k in clash and fits(k)), tuple(k for k in holds if k in safe and fits(k))

    def _for_self(self, i: int, day: date) -> bool:
        department = self.shelf.wear[i]
        own, _ = self.wants._departments(day)
        return department != "kids" and (department not in ("womens", "mens") or department in own) and self.wants.whose(day)[i] < 0

    def _demand(self, day: date, minding: bool = True) -> np.ndarray:
        """`minding`: whether they keep away from what they know would not do."""
        s, n = self.shelf, day.toordinal()
        want = self.wants.base(day) * s.season(day, self.wants.keen, self.wants.waits) * s.on_sale(day)
        want *= np.where(self.until > n, self.block, np.where(self.had, 0.6, 1.0))
        want *= np.where(self.brands[s.brands], self.wants.loyal, 1.0)
        want *= np.where(s.listed > n - 120, 1 + self.t["novelty"] + self.t["status"], 1.0)
        for old, new in s.newer.items():
            if s.listed[new] <= n:
                want[old] *= 0.3
        if self.recent:
            tired = np.ones(len(s.subs))
            self.recent = [r for r in self.recent if n - r[0] < 400]
            for _, sub, factor in self.recent:
                tired[sub] *= factor
            want *= np.where(s.days > 0, 1.0, tired[s.sub])
        for kind, special in s.made_for.items():
            if kind not in self.has:
                want = np.where(special, 0.1 * want, want)
        for c in self.p.circumstances if minding else ():
            if active(c, day):
                want = self._mind(c.kind, self._knows(c, day), day, want)
        return want

    def _mind(self, kind: str, knows: bool, day: date, want: np.ndarray) -> np.ndarray:
        """What a circumstance does to demand. Its subject is on people's minds and what serves badly is replaced sooner. Who knows of it avoids
        what clashes, most of the time. Wide feet need shoes all the same, so a part of what is avoided goes to other goods of the kind."""
        s = self.shelf
        clash, subject = s.clash_of[kind], s.subject_of[kind]
        if concerns_self(s, kind):
            own = self.wants.whose(day) < 0
            clash, subject = clash & own, subject & own
        want = np.where(subject, want * ON_THE_MIND, want)
        if not knows:
            return want
        left = np.where(clash, want * (1 - self.care[kind]), want)
        if s.kinds[kind].group == "home":  # without a yard nobody needs a grill
            return left
        n = len(s.subs)
        before, after = np.bincount(s.sub, want, n), np.bincount(s.sub, left, n)
        return left * np.where(after > 0, np.sqrt(before / np.where(after > 0, after, 1.0)), 1.0)[s.sub]

    def _basket(self, rng: Random, day: date, size: int) -> list[tuple[int, str | None, str, float]]:
        picked: list[tuple[int, str | None, str, float]] = []
        for item in sorted(d for d in self.due if d[0] <= day)[: min(size, 2)]:
            self.due.remove(item)
            _, i, wears, off, source = item
            while i in self.shelf.newer and not self.shelf.on_sale(day)[i]:
                i = self.shelf.newer[i]
            sizes = self.shelf.products[i].sizes
            if self.shelf.on_sale(day)[i] and self.wants.fit(day)[i] >= 0.1 and (not wears or wears in sizes) and i not in {x[0] for x in picked}:
                picked.append((i, wears, source, off))
        want = None
        while len(picked) < size:
            if rng.random() < WHIM[0] + WHIM[1] * self.t["impulsive"] * (1 + 2 * day_of(day).sale * bool(self.wants.keen)):
                if found := self._whim(rng, day):
                    picked.append(found)
                    continue
            want = self._demand(day) if want is None else want
            for x in picked:
                want[x[0]] = 0.0
            if not (found := self._wanted(rng, day, want)):
                break
            picked.append(found)
        return picked

    def _wanted(self, rng: Random, day: date, want: np.ndarray) -> tuple[int, str | None, str, float] | None:
        """First the kind of product, by the shopping chain, then the product."""
        s = self.shelf
        for _ in range(8):
            pull = np.bincount(s.sub, want, len(s.subs))
            if not pull.sum() > 0:
                return None
            pulls = dict(zip(s.subs, (pull / pull.sum()).tolist()))
            sub = self.world.chain.step(rng, self.last_sub, tally=self.world.tallies["shopping"], pull=pulls)
            self.last_sub = sub
            i = draw(rng, np.where(s.sub == s.subs.index(sub), want, 0.0))
            if s.size_kind[i] is None:
                return i, None, "own", 0.0
            if size := self.size(i, day):
                return i, *self._slipped(rng, i, size, CHILD_SLIP if s.size_kind[i] == "child" else SLIP, "own")
            want[i] = 0.0
        return None

    def size(self, i: int, day: date) -> str | None:
        """The right size of this product for whoever in the household it is for. None: it does not come in theirs."""
        s, kind = self.shelf, self.shelf.size_kind[i]
        sizes, child = s.products[i].sizes, self.wants.whose(day)[i]
        if child >= 0:
            return child_size(age_in(self.wants.born(day, child), day), sizes)
        if kind == "child":
            return None
        own, _ = self.wants._departments(day)
        if s.wear[i] in ("womens", "mens") and s.wear[i] not in own:
            size = str((37 if s.wear[i] == "womens" else 41) + self.partner_foot) if kind == "shoe" else self.partner_size.get(kind)
        else:
            size = self.sizes.get(kind) or self.sizes.get("top")
        if kind == "other":
            return sizes[min(len(sizes) - 1, ("XS", "S", "M", "L", "XL", "XXL").index(size) * len(sizes) // 6)] if size in ("XS", "S", "M", "L", "XL", "XXL") else sizes[0]
        return size if size in sizes else None

    def _slipped(self, rng: Random, i: int, size: str, risk: float, source: str) -> tuple[str, str, float]:
        """(size ordered, source, steps between what arrives and what fits)."""
        bias, sizes = BIAS_STEPS * self.shelf.products[i].fit_bias, self.shelf.products[i].sizes
        step = rng.choices((-2, -1, 1, 2), (6, 44, 44, 6))[0] if rng.random() < risk else 0
        at = sizes.index(size) + step
        if step and 0 <= at < len(sizes):
            return sizes[at], source, step + bias
        return size, source, bias

    def _whim(self, rng: Random, day: date) -> tuple[int, str | None, str, float] | None:
        s = self.shelf
        fit = self.wants.fit(day)
        odd = (fit < 0.12) & ~s.pets & ~s.is_wear["womens"] & ~s.is_wear["mens"] & ~s.is_wear["kids"] & ~s.maternity & s.on_sale(day)
        weights = np.where(odd, s.popularity * s.season(day, self.wants.keen, self.wants.waits), 0.0)
        weights *= np.where(s.for_child, 0.15, 1.0) * np.minimum(1.0, self.wants.comfort / s.price) ** 1.5 * (self.until <= day.toordinal())
        i = draw(rng, weights)
        return (i, None, "whim", 0.0) if i is not None and s.size_kind[i] is None else None

    def _gift(self, rng: Random, day: date, fit: np.ndarray, picked: list[Any]) -> tuple[int, str | None, str, float] | None:
        s = self.shelf
        over = np.maximum(0.0, np.log(s.price / (0.8 * self.wants.comfort)))
        weights = fit * s.gift * s.popularity * s.season(day, self.wants.keen, self.wants.waits) * np.exp(-0.5 * (over / 0.7) ** 2) * s.on_sale(day)
        weights *= ~self.had
        for x in picked:
            weights[x[0]] = 0.0
        if (i := draw(rng, weights)) is None:
            return None
        sizes = s.products[i].sizes
        if not sizes:
            return i, None, "gift", 0.0
        middle = len(sizes) // 2
        size = sizes[max(0, min(len(sizes) - 1, middle + rng.choice((-1, 0, 0, 1))))]
        return i, *self._slipped(rng, i, size, GIFT_SLIP, "gift")

    def _spare(self, rng: Random, day: date, picked: list[Any]) -> tuple[int, str | None, str, float] | None:
        """The undecided add a second size of something, or a second thing like it."""
        s, doubt = self.shelf, self.t["indecisive"] ** 1.5
        i, size, source, off = rng.choice(picked)
        if source == "whim" or s.days[i]:
            return None
        compares = "orders_to_compare" in self.bearing(i, size, day)[0]
        if size and s.size_kind[i] in ("top", "bottom", "shoe"):
            if rng.random() < max(SPARE[0] * doubt, COMPARES * compares):
                sizes, step = s.products[i].sizes, rng.choice((-1, 1))
                at = sizes.index(size)
                step = step if 0 <= at + step < len(sizes) else -step
                return i, sizes[at + step], "spare", off + step
        elif not size and s.price[i] > 15 and rng.random() < max(SPARE[1] * doubt, COMPARES * compares):
            alike = (s.sub == s.sub[i]) & (s.price > 0.5 * s.price[i]) & (s.price < 2 * s.price[i]) & (s.days == 0)
            alike &= np.array([k is None for k in s.size_kind])
            alike[i] = False
            if (other := draw(rng, np.where(alike, self._demand(day), 0.0))) is not None:
                return other, None, "spare", 0.0
        return None

    # --- after the order ---

    def _after(self, order: Order, line: Line) -> None:
        """What this purchase changes, and what will come of it."""
        rng, s, i, n = self.rng, self.shelf, line.i, order.at.toordinal()
        self._remember(line, n)
        if line.asked:
            line.opened = opened = self._opened(rng, order, line)
            self._at(opened, lambda when: self._send_back(when, order, line))
        else:
            for k in line.clash:
                if k not in self.known and rng.random() < LEARN_KEPT:
                    self.known[k] = order.at.date() + timedelta(days=14)
        if not line.wants and line.source != "gift" and s.days[i] and rng.random() < AGAIN_BUY * (0.15 if line.clash else 1):
            self.due.append((order.at.date() + timedelta(days=int(s.days[i] * line.qty * rng.uniform(0.8, 1.2))), i, line.size, line.off, "again"))

    def _remember(self, line: Line, n: int) -> None:
        s, i = self.shelf, line.i
        if line.source == "gift":
            self.had[i] = True
            return
        if s.days[i]:
            self.block[i], self.until[i] = 0.0, n + 0.8 * s.days[i]
            return
        self.had[i] = True
        self.block[i], self.until[i] = 0.0, n + 500
        self.recent.append((n, int(s.sub[i]), 0.35 if s.price[i] > 60 else 0.7))
        if not line.wants:
            self.brands[s.brands[i]] = True
        if not line.returned and not line.unsent:  # until it lapses, a request that comes to nothing changes no more than any other
            if s.thing[i] >= 0:
                same = (s.thing == s.thing[i]) & (np.arange(len(s.thing)) != i)
                self.block[same] = 0.03
                self.until[same] = np.maximum(self.until[same], n + 365 * THINGS[s.thing[i]][1])

    def _opened(self, rng: Random, order: Order, line: Line) -> datetime:
        """When they ask to send it back: within 30 days, but presents are only looked at on Christmas Day."""
        if line.denied == "window":
            return order.at + timedelta(days=rng.triangular(50, 105, 58) if line.cause == "late" else rng.triangular(36, 95, 42))
        wait = rng.triangular(2.5, 26, 7) if line.cause != "late" else rng.triangular(5, 18, 8)
        christmas = (date(order.at.year, 12, 26) - order.at.date()).days
        presents = line.source == "gift" or self.shelf.calendars[self.shelf.calendar[line.i]].december > 2.3
        if presents and 3 < christmas < 26:
            wait = min(christmas + wait * (1 - christmas / 40), WINDOW)
        return order.at + timedelta(days=wait)

    def _send_back(self, at: datetime, order: Order, line: Line) -> None:
        rng = self.rng
        for k in line.clash:
            if line.cause == "clash":
                self.known.setdefault(k, at.date())
        if line.denied:
            return self._turned_down(at, order, line)
        willing = CONTACT.get(self.state, 1.0) * (0.75 + 0.5 * self.t["openness"])
        problem = line.cause in ("defect", "late", "not_as_described")
        if rng.random() < BY_TALK[line.cause] * willing:
            topic = "gift" if line.source == "gift" and line.cause.startswith("misfit") else "exchange" if line.cause.startswith("misfit") and rng.random() < EXCHANGE else line.cause
            talk, record = self._talk(at, topic, order, line)
            opened, ended = datetime.fromisoformat(record["started_at"]), datetime.fromisoformat(record["ended_at"])
            via, reason = record["channel"], talk.reason_code
            outcome = settlement(talk) or "refunded"
        else:
            opened = ended = at
            via, outcome = "form", rng.choices(("refunded", "replaced", "store_credit"), (86, 7, 7))[0]
            kind = self.shelf.kinds[line.clash[0]] if line.clash else None
            reason = choose(rng, form_reasons(line.cause, line.size is not None, kind.reason_codes if kind else None))
        later = stream(self.id, "later", order.order_id, line.line_id)  # so that nobody's next steps shift when a parcel is not sent
        back = ended + timedelta(days=later.triangular(6, 27, 9) if later.random() < DAWDLES else later.triangular(1.5, 7, 3))
        lapse = ended + timedelta(days=LAPSES)
        self.h.returns.append({"order_id": order.order_id, "line_id": line.line_id, "opened_at": opened.isoformat(timespec="seconds"),
                               "returned_at": None if line.unsent else back.isoformat(timespec="seconds"), "reason": reason, "via": via,
                               "outcome": "not_sent" if line.unsent else outcome,
                               "closed_at": lapse.isoformat(timespec="seconds") if line.unsent else None})  # fmt: skip
        self.kick[1] |= problem
        if line.unsent:
            return self._at(lapse, self._lapsed)
        if line.cause.startswith("misfit") and outcome != "replaced" and later.random() < 0.4 and self.shelf.size_kind[line.i] in ("top", "bottom", "shoe"):
            sizes, step = self.shelf.products[line.i].sizes, 1 if line.cause == "misfit_small" else -1
            if line.size in sizes and 0 <= sizes.index(line.size) + step < len(sizes):
                self.due.append((back.date(), line.i, sizes[sizes.index(line.size) + step], line.off + step, "again"))
        if via == "form" and later.random() < DISPUTE:
            self._at(back + timedelta(days=later.uniform(6, 16)), lambda when: self._dispute(when, order, line))

    def _turned_down(self, at: datetime, order: Order, line: Line) -> None:
        """They ask, and the policy says no. The thing stays with them, and so does what they have found out."""
        rng = self.rng
        if rng.random() < DENIED_BY_TALK:
            topic = "gift" if line.source == "gift" and line.cause.startswith("misfit") else line.cause
            talk, record = self._talk(at, topic, order, line, denial=line.denied)
            opened, over, via, reason = record["started_at"], datetime.fromisoformat(record["ended_at"]), record["channel"], talk.reason_code
        else:
            kind = self.shelf.kinds[line.clash[0]] if line.clash else None
            opened, over, via = at.isoformat(timespec="seconds"), at, "form"
            reason = choose(rng, form_reasons(line.cause, line.size is not None, kind.reason_codes if kind else None))
            self.kick[2] = True
        lesson = choose(rng, LESSONS | {"": 1 - sum(LESSONS.values())})
        if lesson:
            self.h.lessons.append((over, lesson))
        self.h.returns.append({"order_id": order.order_id, "line_id": line.line_id, "opened_at": opened, "returned_at": None, "reason": reason,
                               "via": via, "outcome": "refused", "closed_at": None})  # fmt: skip

    def _lapsed(self, at: datetime) -> None:
        """No parcel, no refund. Some hold it against the shop."""
        self.kick[1] |= self.rng.random() < 0.25

    def _parcel(self, at: datetime, order: Order, line: Line) -> None:
        self._talk(at, "delivery", order, line)

    def _dispute(self, at: datetime, order: Order, line: Line) -> None:
        self._talk(at, "refund_dispute", order, line)

    def _ask_advice(self, at: datetime) -> None:
        """Before an order, about something they might buy. Often a circumstance is why they ask, and then it concerns the product:
        it may be fine with it or clash with it, whichever they would look at without knowing. What they order later plays no part."""
        rng, when, day = self.rng, at, at.date()
        luck = stream(self.id, "asks about", len(self.h.talks))
        mention, remark = self._on_their_mind(luck, day), None
        if not mention and luck.random() < ASIDE:
            remark = luck.choice(sorted(set(self.shelf.kinds) - {c.kind for c in self.p.circumstances}))
        i = None
        if about := mention[0] if mention else remark:
            over = bool(mention) and mention[1] == "ended"  # nobody asks for an iPhone case and says that they have Android now
            i = draw(luck, self._demand(day, minding=False) * self.shelf.subject_of[about] * (~self.shelf.after[about] if over else 1))
        if i is None:
            mention, remark, want = None, None, self._demand(day)
            # A question is more likely where a circumstance bears on the product.
            for c in self.p.circumstances:
                if self._knows(c, day):
                    want = want * np.where(self.shelf.clash_of[c.kind], 3.0, 1.0)
            i = draw(rng, want)
        if i is not None:
            size = self.size(i, at.date()) if self.shelf.size_kind[i] else None
            self._talk(when - timedelta(minutes=rng.uniform(40, 600)), "advice", None, (i, size), mention=mention, remark=remark)
            clash, _ = self.bearing(i, size, at.date())  # whoever has asked about it buys it now or soon, unless it would not do
            if rng.random() < (ADVISED[1] if any(k in self.known for k in clash) else ADVISED[0]):
                self.due.append((at.date() + timedelta(days=rng.choice((0, 0, 0, 4, 12))), i, size, 0.0, "asked"))

    def _on_their_mind(self, rng: Random, day: date) -> tuple[str, str] | None:
        """One circumstance of their own that may be why they ask, and whether they say so: (kind, "now" or "ended")."""
        open_ = [c for c in self.p.circumstances if self._knows(c, day) or self._outlived(c, day)]
        if not open_:
            return None
        told = {x.kind for x in self.h.told if x.how != "ended"}
        c = rng.choices(open_, [NEWS if c.kind in told and self._outlived(c, day) else 1.0 for c in open_])[0]
        how = "now" if self._knows(c, day) else "ended"
        chance = lambda what: TELL[what][0] + TELL[what][1] * self.t["openness"]
        p = chance("asked") * (AGAIN if c.kind in told else 1) if how == "now" else chance("over" if c.kind in told else "ended")
        return (c.kind, how) if rng.random() < p else None

    # --- talking to the shop ---

    def _outlived(self, c: Circumstance, day: date) -> bool:
        """Over by now, they knew of it, there are words for it, and they have not said so yet."""
        return bool(c.until and c.until <= day and c.kind in self.world.can_end and c.kind in self.known) and not any(
            x.kind == c.kind and x.how == "ended" for x in self.h.told)  # fmt: skip

    def _knows(self, c: Circumstance, day: date) -> bool:
        return active(c, day) and c.kind in self.known and self.known[c.kind] <= day

    def _talk(self, at: datetime, topic: str, order: Order | None, line: Any, denial: str | None = None,
              mention: tuple[str, str] | None = None, remark: str | None = None) -> tuple[Talk, dict[str, Any]]:
        rng = self.rng
        i, size = line if order is None else (line.i, line.size)
        cause = topic if order is None or topic in ("delivery", "refund_dispute") else line.cause
        channel = self._channel(at, urgent=cause in ("defect", "late", "delivery", "refund_dispute"))
        if channel != "email" and not 8 <= at.hour < 20:  # phones and chat are staffed by day
            at = at.replace(hour=rng.randint(9, 19))
        product, number = self.shelf.products[i], opaque("V", self.id, len(self.h.talks))
        clash = () if order is None else line.clash
        paid = product.price if order is None else line.price
        photo, role = self._photo(rng, number, at.date(), channel, order, cause, i, size, paid, clash, denial)
        tells = self._tells(stream(number, "tells"), at.date(), topic, cause, i, size, clash, photo, role, mention, denial is not None)
        facts = {"order_id": None, "line_id": None, "ordered_at": None, "size": size, "qty": 1, "unit_price": product.price}
        about: dict[str, Any] = {"before": self._before()}
        if topic == "advice":
            about["remark"] = remark
            about["compares"] = self._torn(stream(number, "torn"), i, at.date())
        if order is not None:
            facts = {"order_id": order.order_id, "line_id": line.line_id, "ordered_at": order.at.isoformat(timespec="seconds"), "size": size,
                     "qty": line.qty, "unit_price": line.price}  # fmt: skip
            facts |= self._delivery(order, topic, cause, at)
            about["gift"] = order.gift_for if line.source == "gift" else None
            if topic == "delivery":
                late = max(0, (at.date() - order.promised.date()).days) if order.trouble in ("late", "stuck", "holiday", "signature") else 0
                photo_of_door = {"wrong_door": "other", "not_there": door_photo(number)}.get(order.trouble)
                about["delivery"] = {"path": order.trouble, "days_late": late, "photo": photo_of_door}
            elif topic != "refund_dispute":
                about["condition"] = self._condition(stream(number, "condition"), line)
        brief = Brief(number, self.p, self.world.agent(rng, channel, at.date()), channel, at, topic, cause, self._shown(i), facts, tells,
                      self._mood(rng, topic), denial is None, denial, photo, f"{SEED}:{number}", **about)  # fmt: skip
        talk = self.world.converse(brief)
        record = self._keep(brief, talk, role)
        self.went = "well" if talk.satisfaction >= 0.5 else "badly"
        self.kick[0] |= talk.satisfaction >= 0.6 and topic != "advice"
        self.kick[2] |= talk.satisfaction < (0.45 if denial else 0.25)  # a kind agent softens a no
        return talk, record

    def _shown(self, i: int) -> dict[str, Any]:
        return dict(self.shelf.products[i].store) | {"family": self.shelf.products[i].family}

    def _delivery(self, order: Order, topic: str, cause: str, at: datetime) -> dict[str, Any]:
        """What the agent sees of the parcel on that day."""
        there = order.delivered if order.delivered and order.delivered < at else None
        slow = cause == "late" or topic == "delivery" and order.trouble in ("late", "holiday")
        return {"delivered_at": there and there.isoformat(timespec="seconds"), "promised_by": order.promised.isoformat(timespec="seconds") if slow else None}

    def _before(self) -> list[dict[str, Any]]:
        names = self.world.names
        return [{"topic": n["topic"], "at": t["started_at"], "channel": t["channel"], "sku": t["sku"], "order_id": t["order_id"], "agent": names[t["agent_id"]],
                 "told": [k for k, _, _ in n["told"]]} for t, n in zip(self.h.talks, self.h.notes, strict=True)]  # fmt: skip

    def _torn(self, rng: Random, i: int, day: date) -> dict[str, Any] | None:
        """The other one that they look at: of the same kind, on sale, for the same people, and at a price not far off."""
        s = self.shelf
        near = (s.sub == s.sub[i]) & s.on_sale(day) & (self.wants.fit(day) > 0) & (abs(np.log(s.price / s.price[i])) < 0.8)
        near[i] = False
        if rng.random() >= TORN or (other := draw(rng, near * s.popularity)) is None:
            return None
        return self._shown(other)

    def _condition(self, rng: Random, line: Line) -> str:
        if line.denied in ("worn", "opened_food", "hygiene", "customer_damage"):
            return {"worn": "used", "customer_damage": "damaged"}.get(line.denied, "opened")
        if line.cause in ("defect", "not_as_described"):
            return rng.choices(("unused", "tried", "used"), (2, 5, 3))[0]
        p = self.shelf.products[line.i]
        sealed = p.subcategory in FOOD or p.subcategory in HYGIENE or line.cause == "late"
        return "unused" if sealed or rng.random() < 0.6 else "tried"

    def _channel(self, at: datetime, urgent: bool) -> str:
        given = {"age": age_band(age_in(self.p.born, at.date())), "went": self.went, "urgent": urgent, "likes": self.likes_channel}
        before = self.channel
        self.channel = CHANNEL_CHAIN.step(self.rng, before, **given)
        self.h.contacts.append((before, self.channel, given))
        return self.channel

    def _mood(self, rng: Random, topic: str) -> str:
        mood = choose(rng, KINDER.get(topic, START_MOOD))
        return ONE_WORSE[mood] if topic != "advice" and rng.random() < WORSE.get(self.state, 0.0) else mood

    def _photo(self, rng: Random, number: str, day: date, channel: str, order: Order | None, cause: str, i: int, size: str | None, price: float,
               clash: tuple[str, ...], denial: str | None = None) -> tuple[Scene | None, str]:  # fmt: skip
        """(scene, role). Role "repeats": words and picture say the same. "only": the picture alone does. "off": it shows nothing of the kind."""
        s = self.shelf
        if channel == "phone":
            return None, ""
        if cause == "delivery":  # there is nothing to show but a crushed box
            if order.trouble != "damaged_box" or rng.random() > PHOTO["not_as_described"]:
                return None, ""
            return self.world.photograph(stream(number, "photo"), opaque("P", number), i, size, price, "defect", "crushed_box", self.p), "repeats"
        likely, subjects = PHOTO.get(cause, PHOTO["else"]), []
        if cause == "clash":
            subjects = [k for k in clash if s.kinds[k].photo]
            likely = PHOTO["shown"] if subjects else likely
        elif cause not in ("defect", "not_as_described", "late"):  # "would it fit through this?", or what else is the matter besides
            bears = frozenset().union(*s.verdict(i, size)) - ({"orders_to_compare"} if order is None else set())
            subjects = [c.kind for c in self.p.circumstances if c.kind in bears and s.kinds[c.kind].photo and self._knows(c, day)]
            likely = likely if not subjects else PHOTO["asked"] if order is None else PHOTO["beside"]
        if rng.random() > likely:
            return None, ""
        role = choose(rng, PHOTO_ROLE)
        faults = self.world.defects(dict(s.products[i].store), cause) if cause in ("defect", "not_as_described") else []
        if dents(s.products[i]):  # photos/defects.js would draw a dent for it
            faults = [x for x in faults if x != "crack"]
        if denial == "customer_damage":
            faults = [x for x in faults if x not in OURS]
        if role != "off" and not subjects and not faults:
            role = "off"
        if role == "off":
            shows, subject = rng.choice(("fine", "useless")), ""
        elif subjects:
            shows, subject = "circumstance", s.kinds[subjects[0]].photo
        else:
            shows, subject = "defect", rng.choice(faults)
        return self.world.photograph(stream(number, "photo"), opaque("P", number), i, size, price, shows, subject, self.p), role

    def _tells(self, rng: Random, day: date, topic: str, cause: str, i: int, size: str | None, clash: tuple[str, ...], photo: Scene | None,
               role: str, mention: tuple[str, str] | None = None, denied: bool = False) -> list[tuple[str, str]]:  # fmt: skip
        """Which circumstances come up. It depends on what the talk is about and how open the person is, never on what they will order."""
        openness, tells = self.t["openness"], []
        chance_of = lambda what: TELL[what][0] + TELL[what][1] * openness
        shown = next((c.kind for c in self.p.circumstances if photo and photo.shows == "circumstance" and self.shelf.kinds[c.kind].photo == photo.subject), None)
        if shown:
            tells.append((shown, "photo" if role == "only" else "now"))
        if mention and mention[0] != shown:
            tells.append(mention)
        if cause == "clash":
            for n, k in enumerate(clash):
                if not shown and rng.random() < chance_of("cause") * (0.3 if n else 1):
                    tells.append((k, "now"))
        near = frozenset().union(*self.shelf.verdict(i, size))
        if denied and cause != "clash" and not tells:
            bad, fine = self.shelf.verdict(i, size)
            mine = [c.kind for c in self.p.circumstances if self._knows(c, day)]
            if (fits := [k for k in mine if k in bad] or [k for k in mine if k in fine]) and rng.random() < chance_of("refused"):
                tells.append((rng.choice(fits), "now"))
        told = {x.kind for x in self.h.told if x.how != "ended"}
        others = [c for c in self.p.circumstances if c.kind not in {k for k, _ in tells} and c.kind not in clash]
        rng.shuffle(others)
        others.sort(key=lambda c: not (c.kind in told and c.kind in near and self._outlived(c, day)))  # news first
        for c in others:
            if sum(how != "photo" for _, how in tells) >= 2 or (tells and rng.random() < 0.4):
                break
            if self._knows(c, day):
                bears = c.kind in near or (topic == "delivery" and self.shelf.kinds[c.kind].group in AT_THE_DOOR)
                p = chance_of("passing" if not bears else "asked" if topic == "advice" else "near")
                how, p = "now", p * (AGAIN if c.kind in told else 1)
            elif self._outlived(c, day):
                how, bears = "ended", c.kind in near
                p = (chance_of("over") if bears else TELL["over_passing"]) if c.kind in told else chance_of("ended") if bears else 0.02
            else:
                continue
            if rng.random() < p:
                tells.append((c.kind, how))
        return tells

    def _keep(self, brief: Brief, talk: Talk, role: str) -> dict[str, Any]:
        """Split a talk into what the shop has on record and what only we know."""
        stamp = lambda t: t.isoformat(timespec="seconds")
        begun, ended = talk.messages[0].at, talk.messages[-1].at
        code = {"exchange": "exchange", "advice": "advice", "delivery": "delivery"}.get(brief.topic, "return")
        used = {photo for m in talk.messages for photo in m.photos}
        record = {
            "conversation_id": brief.conversation_id, "customer_id": self.h.customer["customer_id"], "agent_id": brief.agent.agent_id,
            "channel": brief.channel, "topic_code": code, "started_at": stamp(begun), "ended_at": stamp(ended),
            "order_id": brief.order["order_id"], "line_id": brief.order["line_id"], "sku": brief.product["sku"], "outcome": talk.outcome,
            "messages": [{"at": stamp(m.at), "from": m.who, "text": m.text, "photos": list(m.photos)} for m in talk.messages],
        }  # fmt: skip
        self.h.talks.append(record)
        for m in talk.messages if brief.photo and brief.photo.subject == "tape_door" else ():
            if m.who == "customer" and (found := A_WIDTH.search(m.text)):  # the tape shows what they say
                brief.photo.params["inches"] = 30 if found[1].isalpha() else int(found[1])
        if brief.photo and brief.photo.photo_id in used:
            self.h.scenes.append(brief.photo)
        self.h.notes.append({
            "conversation_id": brief.conversation_id, "person_id": self.id, "topic": brief.topic, "true_cause": brief.true_cause, "tells": brief.tells,
            "told": [list(x) for x in talk.told], "acts": [m.act for m in talk.messages], "moods": [m.mood for m in talk.messages],
            "states": talk.states, "satisfaction": round(talk.satisfaction, 3), "start_mood": brief.mood, "photo_role": role if used else "",
            "denial": brief.denial, "condition": brief.condition, "path": brief.delivery and brief.delivery["path"], "relationship": self.state,
        })  # fmt: skip
        ways: dict[str, set[str]] = {}
        for kind, how, _ in talk.told:
            if how == "near_miss":  # "my sister can't wear wool": somebody else's
                self.h.hearsay.append(Told(ended, kind, how, brief.conversation_id))
                continue
            ways.setdefault(kind, set()).add(how)
        for kind, hows in ways.items():
            if "ended" in hows:
                how = "ended"
            elif brief.photo and brief.photo.photo_id in used and brief.photo.shows == "circumstance" and self.shelf.kinds[kind].photo == brief.photo.subject:
                how = "photo" if hows == {"photo"} else "both"
            else:
                how = "text"
            self.h.told.append(Told(ended, kind, how, brief.conversation_id))
        return record
