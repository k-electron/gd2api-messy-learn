"""Conversations between a customer and a service agent.

    bank = Bank.load()
    talk = converse(brief, bank, stream(brief.seed))

Three chains run together. The agent's side first moves the *case* (what the agent sets out to do next), then the *dialogue* chain draws
one speech act after the other, with the last act as its state, and each act of the agent's moves the customer's *mood*, which bends the
next draws. An agenda decides which acts make sense right now and how pressing each is (`allowed`); the chain only chooses among them, so a
question gets its answer and no refund is confirmed that nobody approved. The words come from the phrase bank (phrases.py).

Tables are in percent and follow docs/research.md (c) where it has numbers. The rest is our judgement.
"""

from __future__ import annotations

import re
from collections.abc import Mapping, Sequence
from datetime import datetime, timedelta
from random import Random
from typing import Any

from .goods import clashes, load_catalogue, load_circumstances
from .markov import ANY, Chain, Tally
from .phrases import Bank, BankError, Line, Setting, attach, close_sentence, ended, is_plural, lower_first, spoken_name, upper_first, words
from .types import AGENT_ACTS, CUSTOMER_ACTS, MOODS, Brief, Message, Talk

# --- the dialogue chain -----------------------------------------------------------------------------------------------------------

C, A, END = "c.", "a.", "end"
ACTS = tuple(C + act for act in CUSTOMER_ACTS) + tuple(A + act for act in AGENT_ACTS)
_ASK, _FEEL, _TELL, _OFFER, _CONFIRM, _HOLD, _CLOSE = (
    {"ask_detail": .6, "ask_photo": .2, "ask_order": .2}, {"empathise": 1}, {"explain_policy": .5, "advise": .25, "refuse": .25},
    {"offer_refund": .5, "offer_exchange": .35, "offer_credit": .15}, {"confirm": 1}, {"hold": .7, "escalate": .3}, {"close": 1})
_GIVE, _POLICY, _VENT, _PUSH, _ACCEPT, _ACK, _BYE = (
    {"answer": .4, "give_detail": .3, "give_circumstance": .2, "send_photo": .1}, {"ask_policy": 1}, {"vent": 1}, {"push_back": .7, "decline": .3},
    {"accept": 1}, {"ack": 1}, {"thank": .6, "goodbye": .4})
_TO_AGENT = {  # last act of the customer -> what the agent does, percent: ask, empathise, tell, offer, confirm, hold, close
    "greet state_problem": (45, 30, 15, 5, 0, 5, 0), "give_detail answer send_photo give_circumstance": (38, 4, 20, 20, 6, 12, 0),
    "ask_policy": (8, 4, 70, 8, 4, 6, 0), "vent": (12, 48, 14, 18, 2, 6, 0), "push_back decline": (6, 18, 30, 28, 3, 15, 0),
    "accept": (6, 1, 10, 0, 65, 10, 8), "ack": (22, 3, 20, 20, 15, 8, 12), "thank goodbye": (2, 0, 4, 0, 14, 2, 78),
}
_TO_CUSTOMER = {  # last act of the agent -> what the customer does: give, ask about policy, vent, push back, accept, ack, thank or leave
    "greet": (70, 8, 8, 0, 0, 10, 4), "ask_detail ask_photo ask_order": (84, 7, 5, 2, 0, 2, 0), "empathise": (28, 14, 20, 8, 0, 28, 2),
    "explain_policy advise refuse": (8, 24, 10, 13, 10, 31, 4), "offer_refund offer_exchange offer_credit": (2, 17, 6, 17, 52, 5, 1),
    "confirm": (3, 17, 2, 3, 0, 35, 40), "hold escalate": (4, 8, 10, 3, 0, 75, 0), "close": (0, 8, 2, 2, 0, 5, 83),
}
_ON = {  # after this act: percent chance that the same person goes on, and with what
    "c.greet": (60, {"state_problem": 80, "vent": 6, "ask_policy": 4, "give_detail": 10}),
    "c.state_problem": (48, {"give_detail": 46, "give_circumstance": 16, "vent": 9, "ask_policy": 16, "send_photo": 13}),
    "c.give_detail": (32, {"give_detail": 25, "give_circumstance": 22, "ask_policy": 26, "vent": 12, "send_photo": 15}),
    "c.give_circumstance": (28, {"give_detail": 32, "ask_policy": 40, "vent": 10, "send_photo": 18}),
    "c.send_photo": (25, {"give_detail": 45, "ask_policy": 30, "give_circumstance": 25}),
    "c.answer": (34, {"give_detail": 40, "give_circumstance": 30, "ask_policy": 20, "vent": 10}),
    "c.ack": (22, {"ask_policy": 45, "give_detail": 18, "give_circumstance": 17, "vent": 8, "thank": 12}),
    "c.ask_policy": (12, {"give_detail": 40, "vent": 25, "give_circumstance": 35}),
    "c.push_back": (28, {"vent": 45, "give_detail": 40, "ask_policy": 15}),
    "c.accept": (30, {"ask_policy": 45, "thank": 40, "give_circumstance": 15}),
    "c.decline": (20, {"give_circumstance": 40, "give_detail": 40, "ask_policy": 20}),
    "c.thank": (35, {"goodbye": 70, "ask_policy": 15, "give_circumstance": 15}),
    "c.vent": (30, {"ask_policy": 40, "give_detail": 40, "push_back": 20}),
    "c.goodbye": (2, {"thank": 100}),
    "a.greet": (55, {"empathise": 32, "ask_detail": 26, "ask_order": 14, "hold": 10, "ask_photo": 6, "explain_policy": 4, "advise": 4, "confirm": 4}),
    "a.empathise": (72, {"ask_detail": 34, "ask_photo": 12, "ask_order": 14, "explain_policy": 10, "offer_refund": 10, "offer_exchange": 8, "hold": 8, "refuse": 4}),
    "a.ask_detail": (4, {"empathise": 100}), "a.ask_photo": (4, {"empathise": 100}), "a.ask_order": (4, {"empathise": 100}),
    "a.explain_policy": (45, {"offer_refund": 26, "offer_exchange": 16, "offer_credit": 6, "refuse": 22, "ask_detail": 12, "confirm": 10, "advise": 8}),
    "a.offer_refund": (4, {"explain_policy": 100}), "a.offer_exchange": (4, {"explain_policy": 100}), "a.offer_credit": (4, {"explain_policy": 100}),
    "a.advise": (22, {"confirm": 50, "explain_policy": 20, "close": 30}),
    "a.refuse": (22, {"explain_policy": 60, "empathise": 20, "close": 20}),
    "a.hold": (40, {"ask_detail": 30, "confirm": 20, "offer_refund": 20, "ask_photo": 10, "explain_policy": 20}),
    "a.escalate": (4, {"hold": 100}),
    "a.confirm": (45, {"ask_detail": 26, "confirm": 24, "explain_policy": 12, "offer_refund": 14, "offer_exchange": 8, "close": 10, "ask_photo": 6}),
    "a.close": (2, {"confirm": 100}),
}
FLOOR = 0.004  # of every move, so that what the agenda demands can always happen
MOOD_ON_ACTS = {  # factors on the customer's acts (research): vent, push back or decline, accept, ask about policy, leave
    "confused": (1, 1, .9, 1.8, .8), "annoyed": (2.2, 1.8, .8, 1, .8), "angry": (3.5, 3, .5, .8, 1.2), "relieved": (.2, .3, 1.3, .8, 1.5)}
STYLE_ON_ACTS = {"warm": {"empathise": 2}, "brisk": {"empathise": .4, "close": 2}, "weary": {"empathise": .8, "close": 1.3},
                 "scripted": {"empathise": 1.3, "explain_policy": 1.3}, "expert": {"ask_detail": 1.5, "advise": 1.5}, "formal": {"explain_policy": 1.2}}
ONE_BREATH = {"email": 1.15, "phone": -0.1, "chat": -0.45}  # log odds, roughly, of one more act in the same message


def _spread(groups: Sequence[Mapping[str, float]], shares: Sequence[float], who: str) -> dict[str, float]:
    return {who + act: share / 100 * part for group, share in zip(groups, shares, strict=True) for act, part in group.items()}


def _dialogue() -> Chain:
    logs = __import__("math").log
    rows = {}
    replies = [(C, _TO_AGENT, A, (_ASK, _FEEL, _TELL, _OFFER, _CONFIRM, _HOLD, _CLOSE)), (A, _TO_CUSTOMER, C, (_GIVE, _POLICY, _VENT, _PUSH, _ACCEPT, _ACK, _BYE))]
    for me, table, other, groups in replies:
        for names, shares in table.items():
            for act in names.split():
                on, own = _ON[me + act]
                row = dict.fromkeys(ACTS, FLOOR)
                for to, w in _spread(groups, shares, other).items():
                    row[to] += (1 - on / 100) * w
                for to, share in own.items():
                    row[me + to] += on / 100 * share / 100
                total = sum(row.values())
                rows[me + act] = {to: w / total for to, w in row.items()}
    talkative = {channel: {me + act: {me + to: size for to in acts} for me, acts in ((C, CUSTOMER_ACTS), (A, AGENT_ACTS)) for act in acts}
                 for channel, size in ONE_BREATH.items()}
    moods = {mood: {ANY: {C + act: logs(f) for act, f in (("vent", v), ("push_back", p), ("decline", p), ("accept", a), ("ask_policy", q), ("goodbye", b))}}
             for mood, (v, p, a, q, b) in MOOD_ON_ACTS.items()}
    styles = {style: {ANY: {A + act: logs(f) for act, f in factors.items()}} for style, factors in STYLE_ON_ACTS.items()}
    return Chain("dialogue", ACTS, rows, by={"channel": talkative, "mood": moods, "style": styles},
                 slope={"strictness": {ANY: {A + "refuse": 1.0, A + "explain_policy": .4}}}, adjust=_only, extra=("allowed",))


def _only(state: str, weights: dict[str, float], covariates: Mapping[str, Any]) -> dict[str, float]:
    allowed = covariates.get("allowed")
    return weights if allowed is None else {to: w * allowed[to] for to, w in weights.items() if to in allowed}


DIALOGUE = _dialogue()

# --- the mood chain ---------------------------------------------------------------------------------------------------------------

_MOVES = {  # mood -> percent to calm, confused, annoyed, angry, relieved after what the agent did
    "neutral": {"calm": (88, 5, 6, 0, 1), "confused": (10, 80, 8, 1, 1), "annoyed": (6, 3, 82, 8, 1), "angry": (1, 1, 14, 84, 0), "relieved": (10, 2, 2, 0, 86)},
    "good": {"calm": (70, 2, 1, 0, 27), "confused": (35, 40, 2, 0, 23), "annoyed": (35, 5, 45, 1, 14), "angry": (8, 3, 42, 43, 4), "relieved": (5, 0, 0, 0, 95)},
    "bad": {"calm": (50, 10, 36, 4, 0), "confused": (6, 50, 34, 10, 0), "annoyed": (2, 2, 60, 36, 0), "angry": (0, 0, 5, 95, 0), "relieved": (25, 10, 55, 5, 5)},
    "empathy": {"calm": (90, 4, 2, 0, 4), "confused": (35, 58, 3, 0, 4), "annoyed": (32, 5, 60, 2, 1), "angry": (5, 2, 38, 55, 0), "relieved": (8, 0, 0, 0, 92)},
}


def _mood() -> Chain:
    logs = __import__("math").log
    smooth = {kind: {mood: {to: (p / 100 + .002) / 1.01 for to, p in zip(MOODS, row, strict=True)} for mood, row in rows.items()} for kind, rows in _MOVES.items()}
    base = smooth["neutral"]
    return Chain("mood", MOODS, base, by={"act": {kind: {m: {to: logs(w / base[m][to]) for to, w in row.items()} for m, row in rows.items()}
                                                  for kind, rows in smooth.items() if kind != "neutral"}},
                 slope={"temper": {ANY: {"angry": 1.5}}})


MOOD = _mood()
FEEL = {"refuse": "bad", "escalate": "neutral", "offer_refund": "good", "offer_exchange": "good", "offer_credit": "neutral", "confirm": "good",
        "advise": "good", "empathise": "empathy"}

# --- the case chain ---------------------------------------------------------------------------------------------------------------

CASE_ROWS = {
    "opened": {"info_asked": .58, "photo_asked": .08, "approved": .24, "refused": .06, "escalated": .02, "closed": .02},
    "info_asked": {"info_asked": .34, "photo_asked": .13, "approved": .42, "refused": .07, "escalated": .02, "closed": .02},
    "photo_asked": {"info_asked": .16, "photo_asked": .01, "approved": .72, "refused": .07, "escalated": .02, "closed": .02},
    "approved": {"refunded": .70, "replaced": .25, "closed": .05},
    "refused": {"refused": .40, "escalated": .25, "closed": .35},
    "escalated": {"approved": .30, "refused": .45, "closed": .25},
    "replaced": {"closed": 1.0}, "refunded": {"closed": 1.0},
}
CASE = Chain("case", tuple(CASE_ROWS) + ("closed",), CASE_ROWS, absorbing=("closed",), adjust=_only, extra=("allowed",),
             by={"channel": {"email": {ANY: {"info_asked": -.55}}, "phone": {ANY: {"info_asked": .35}}},
                 "evidence": {True: {ANY: {"photo_asked": 1.2}}}, "settled": {True: {ANY: {"info_asked": -1.2}}}},
             slope={"strictness": {ANY: {"info_asked": .6, "escalated": -1.0}}, "detail": {ANY: {"info_asked": -.8}}})

# --- what the shop's rules say about a product --------------------------------------------------------------------------------------

POWERED = {"Audio", "Phones & Accessories", "Computers & Accessories", "Smart Home", "TV & Streaming", "Wearables", "Cameras", "Gaming",
           "Kitchen Appliances", "Coffee & Tea Equipment", "Vacuums & Cleaning Tools"}
HARD = POWERED | {"Cookware", "Bakeware", "Furniture", "Tools & Hardware", "Grills & Outdoor Cooking", "Storage & Organization", "Strollers & Car Seats", "Jewelry & Watches"}
SOFT = {"Bedding & Bath", "Knitwear & Sweatshirts", "Tops & T-Shirts", "Coats & Jackets", "Pants & Jeans", "Dresses & Skirts", "Kids' Clothing"}
_SHOES = re.compile(r"\b(shoes?|boots?|sneakers?|sandals?|loafers?|heels|slippers|clogs|cleats|flats)\b", re.I)
_BOTTOM = re.compile(r"\b(pants|jeans|shorts|leggings|skirt|trousers|chinos|joggers|tights|trunks|briefs?|slacks)\b", re.I)
_CLOTH = re.compile(r"\b(shirt|t-shirt|tee|sweater|pullover|hoodie|cardigan|dress|coat|jacket|parka|blouse|top|vest|suit|blazer|polo|pajamas?|bodysuit|robe|bra"
                    r"|sweatshirt|tunic|jersey|gown|romper|fleece|raincoat)s?\b", re.I)
_CORD = re.compile(r"electric|cordless|rechargeable|\bLED\b|\blamp|smart|wireless|\bV\b|bluetooth|speaker|powered|toothbrush|dryer|heater|\bfan\b", re.I)
WHY = {"Skincare": "hygiene", "Makeup": "hygiene", "Haircare": "hygiene", "Fragrance": "hygiene", "Oral Care": "hygiene", "Vitamins": "hygiene",
       "Underwear & Socks": "hygiene"}
CITIES = {"Northeast": ("Albany", "Worcester", "Scranton", "Syracuse", "Allentown", "Nashua"), "Midwest": ("Dayton", "Peoria", "Duluth", "Omaha", "Lansing", "Wichita"),
          "South": ("Knoxville", "Macon", "Tulsa", "Shreveport", "Greensboro", "Waco"), "West": ("Boise", "Fresno", "Spokane", "Tucson", "Reno", "Salem")}
RELATIVES = ("sister", "brother", "mom", "dad", "cousin", "neighbor", "aunt", "friend")
REASON = {"misfit_small": "too_small", "misfit_large": "too_large", "defect": "defective", "not_as_described": "not_as_described", "late": "arrived_late",
          "regret": "changed_mind", "price": "changed_mind", "gift": "changed_mind", "spare": "changed_mind"}
RETURNS = frozenset(REASON) | {"clash", "exchange"}
FITS_WITHOUT_ORDER = {"advice"}
KNOWN = {"used": "used", "sealed": "used", "when": "noticed", "instead": "swap", "still_want": "want", "cheaper_where": "cheaper", "gift_role": "gift"}
TELLING = {"reason", "where", "kind", "hoped", "suits", "used", "use", "now", "who", "before"}  # questions that invite a circumstance
NOTICED = {"gift": {"gift": "giver"}, "delivery": {"parcel": "moving"}, "refund_dispute": {"refund": "late"}, "price": {"cheaper": "here"}, "late": {"want": "refund"}}
INVITES = re.compile(r"\b(what|how) (can|may|do|are)\b|\?|ask away|go ahead|tell me|what's|take your time|I'm listening", re.I)
CHEERFUL = re.compile(r"glad|enjoy|all set|sorted|happy|great|earned it|awesome|wonderful|good to go|should do it|covers it|gives you|literally|calling the shots|rate this|survey", re.I)
LATER = re.compile(r"send|model number|for you\?$", re.I)
GONE = "photo"


def settlement(talk: Talk) -> str | None:
    """How a request ended: refunded, replaced, store_credit or refused. None: nothing was settled, or there was nothing to settle."""
    if talk.outcome != "refunded":
        return talk.outcome if talk.outcome in ("replaced", "refused") else None
    acts = [act for m in talk.messages for act in m.act.split("+")]
    offers = [act for act in acts if act.startswith("offer_")]
    return "store_credit" if offers and offers[-1] == "offer_credit" else "refunded"


def converse(brief: Brief, bank: Bank, rng: Random, tally: Mapping[str, Tally] | None = None) -> Talk:
    """The whole conversation. `tally` may hold a Tally for "dialogue", "mood" and "case", which then count the moves and the odds of each."""
    return _Conversation(brief, bank, rng, tally or {}).run()


class _Conversation:
    def __init__(self, b: Brief, bank: Bank, rng: Random, tally: Mapping[str, Tally]) -> None:
        self.b, self.bank, self.rng, self.tally = b, bank, rng, tally
        self.email, self.chat, self.phone = (b.channel == c for c in ("email", "chat", "phone"))
        self.topic, self.sub, self.mood, self.case, self.states = b.topic, b.product["subcategory"], b.mood, "opened", ["opened"]
        self.temper = 1 - b.person.traits.get("patience", .5)
        self.messages: list[Message] = []
        self.told: list[tuple[str, str, int]] = []
        self.clock, self.act, self.speaker = b.started_at, "", ""
        self.turn: list[tuple[str, str]] = []  # (act, text) of the message in the making
        self.turn_told: list[tuple[str, str]] = []
        self.turn_photos: list[str] = []
        self.queue: list[tuple[str, dict[str, Any]]] = []  # what the speaker must say before anything else
        self.due: tuple[str, Any] | None = None  # what the customer must react to
        self.policy: tuple[str, ...] | None = None  # the customer's open question
        self.goal: str | None = None  # the act the agent's turn is for
        self.greeted = {"customer": False, "agent": False}
        self.problem = self.order_known = self.photo_sent = self.photo_asked = self.closed = self.gone = self.bulky_said = False
        self.order_known = b.order.get("order_id") is None
        self.asked: set[str] = set()
        self.count: dict[str, int] = {}
        self.spoken = 0
        self.first_problem: Line | None = None
        self.stage = "talk"  # talk -> offered -> settled -> closing
        self._people(b)
        self._plan(b)

    # --- setting the scene ---

    def _people(self, b: Brief) -> None:
        rng, p, day = self.rng, b.person, b.started_at.date()
        self.home = Random(p.person_id)  # what stays the same in all conversations of this person
        name, attributes = spoken_name(b.product), b.product.get("attributes") or {}
        order, price = b.order, b.order.get("unit_price") or b.product["price"]
        slots = {"item": name, "subcat": _short(self.sub), "price": f"${price:,.2f}".removesuffix(".00"), "name": p.name, "agent": b.agent.name,
                 "brand": b.product.get("brand") or "", "sku": b.product["sku"], "colour": attributes.get("colour") or "", "size": order.get("size") or "",
                 "city": self.home.choice(CITIES.get(p.demography.get("region"), CITIES["Midwest"])), "relative": self.home.choice(RELATIVES), "month": ""}
        self.late = 0
        if order.get("order_id") and order.get("ordered_at"):
            at = datetime.fromisoformat(str(order["ordered_at"]))
            gone, shipping = max(0, (day - at.date()).days), rng.randint(2, 5)
            if self.topic == "late" or b.true_cause == "late":
                shipping = max(6, gone - rng.randint(1, 3))
            shipping = min(shipping, max(1, gone - 1))
            self.late = gone - shipping
            days = {"late": shipping, "delivery": gone, "price": max(2, min(gone, rng.randint(3, 12))), "refund_dispute": rng.randint(8, 16)}.get(self.topic, self.late)
            slots |= {"order_id": order["order_id"], "order_date": f"{at:%B} {at.day}", "month": f"{at:%B}", "days": str(days) if days >= 2 else ""}
            self.shipping = shipping
        size, sizes = order.get("size"), attributes.get("sizes") or []
        if size in sizes and len(sizes) > 1:
            i, step = sizes.index(size), {"misfit_small": 1, "misfit_large": -1}.get(b.true_cause) or rng.choice((1, -1))
            j = i + step if 0 <= i + step < len(sizes) else i - step
            if b.true_cause not in ("misfit_small", "misfit_large") or j == i + step:
                slots["size_other"] = str(sizes[j])
        voice = p.voice
        self.casual = voice in ("terse", "chatty", "blunt") and p.typing > .35 or p.typing > .75 and voice != "formal"
        ever = frozenset(c.kind for c in p.circumstances)
        holds = _person_facts(p, day) | _product_facts(b.product, name) | {"after" if order.get("order_id") else "before"}
        if "vegan" not in ever:
            holds.add("not:vegan")
        common = dict(month=day.month, circumstances=ever, title=b.product["title"].lower(), plural=is_plural(name), slots={k: str(v) for k, v in slots.items() if v},
                      facts={"gift": "none"}, told=set(), openings=[], used=set())
        self.bulky = self.sub == "Furniture" and price > 120
        level = 1 + 2 * p.detail + {"email": .4, "chat": -.5, "phone": 0}[b.channel]
        seen = self.bank.heard.setdefault(p.person_id, set())
        self.customer = Setting(voice=voice, channel=b.channel, mood=self.mood, detail=min(3, max(1, level)), holds=holds, heard=seen, **common)
        self.agent = Setting(voice=b.agent.style, channel=b.channel, mood=self.mood, detail=1.6 + (.4 if self.email else 0), holds=holds, **common)
        facts = common["facts"]
        if self.topic == "gift":
            facts["gift"] = "receiver" if rng.random() < .2 else "giver"
        elif self.topic == "exchange":
            facts["swap"] = "size" if b.true_cause.startswith("misfit") and "size_other" in slots else "other"
        elif self.topic == "delivery":
            facts["parcel"] = rng.choices(("moving", "delivered", "address", "hold", "partial", "exception"), (52, 28, 5, 5, 5, 5))[0]
        elif self.topic == "refund_dispute":
            facts["refund"] = rng.choices(("late", "short", "credit"), (70, 20, 10))[0]
        elif self.topic == "late":
            facts["want"] = "refund"
        self.facts = facts
        if b.photo and b.photo.shows == "defect":
            self.customer.defect = b.photo.subject or None

    def _plan(self, b: Brief) -> None:
        rng, topic = self.rng, self.topic
        now = [k for k, how in b.tells if how != "ended"]
        self.clashing: set[str] = set()
        if b.true_cause == "clash":
            known = clashes(b.product["sku"], b.order.get("size")) if b.product["sku"] in load_catalogue() else frozenset(now)
            self.clashing = set(now) & known or set(now)
        for kind in self.clashing:
            self.customer.holds |= {f"clash:{kind}", f"clash:{kind}/photo"}
        self.by_photo = [k for k, how in b.tells if how == GONE]
        asides: list[dict[str, Any]] = []
        for kind, how in b.tells:
            if how != GONE:
                main = kind in self.clashing
                place = rng.choices(("open", "asked", "aside", "late"), (40, 40, 18, 2) if main else (18, 28, 38, 16))[0]
                asides.append({"kind": kind, "how": how, "main": main, "place": place})
        # Red herrings do not know whether there is something to tell.
        chance = .18 + .34 * b.person.detail
        while rng.random() < chance and sum(a["kind"] is None for a in asides) < 2:
            asides.append({"kind": None, "how": "", "main": False, "place": rng.choices(("open", "asked", "aside", "late"), (18, 28, 38, 16))[0]})
            chance *= .4
        rng.shuffle(asides)
        self.asides = asides
        facts = self.facts
        self.want = "swap" if topic == "exchange" else "refund"
        if topic in ("misfit_small", "misfit_large", "defect", "not_as_described") and rng.random() < (.25 if topic == "not_as_described" else .32):
            self.want = "swap"
        if topic.startswith("misfit") and "size_other" not in self.customer.slots:
            self.want = "refund"
        if self.want == "swap":
            facts.setdefault("swap", "size" if topic.startswith("misfit") else "other")
        self.flexible = rng.random() < .55
        budget = b.person.detail
        self.left = {"give_detail": rng.choices((1, 2, 3), (3 - 2 * budget, 2, .4 + 2 * budget))[0], "ask_policy": rng.choices((0, 1, 2), (35, 48, 17))[0],
                     "vent": 2, "push_back": rng.choices((1, 2, 3), (45, 35, 20))[0], "empathise": 2, "explain": 1, "advise": 1, "tip": rng.random() < .15}
        if topic == "defect" and rng.random() < .22:
            self.queue_try = True
        else:
            self.queue_try = False
        self.credit_first = topic == "gift" and facts["gift"] == "receiver" or topic in ("regret", "price", "spare") and rng.random() < .13
        self.why = "window" if self.late > 30 else WHY.get(self.sub) or ("opened_food" if b.product["category"] == "Grocery & Household" else "worn")
        self.ask_order = not self.order_known and rng.random() < {"phone": .8, "chat": .6, "email": .25}[b.channel]
        self.agent.slots.pop("month", None)

    # --- the run ---

    def run(self) -> Talk:
        first = A + "greet" if self.phone else C + "greet"
        self.speaker = "agent" if self.phone else "customer"
        self._perform(first[2:]) or self._fail(first[2:], ("any",))
        self.act = first
        banned: set[str] = set()
        for _ in range(400):
            allowed = {a: f for a, f in self._allowed().items() if a not in banned}
            if not allowed:
                if banned and self.turn and self.speaker == "customer" and not self.due:
                    banned = set()
                    self._flush()
                    self._pass_floor()
                    continue
                if self.gone:
                    break
                self._fail(", ".join(sorted(banned)) or "anything", (self.topic,))
            if END in allowed and self.rng.random() < allowed.pop(END) or not allowed:
                break
            act = DIALOGUE.step(self.rng, self.act, tally=self.tally.get("dialogue"), channel=self.b.channel, mood=self.mood, style=self.b.agent.style,
                                strictness=self.b.agent.strictness, allowed=allowed)
            who = "customer" if act.startswith(C) else "agent"
            if who != self.speaker:
                self._flush()
                self._pass_floor()
                banned = set()
                if act not in self._allowed():
                    continue
            if self._perform(act[2:]):
                self.act = act
            else:
                banned.add(act)
        self._flush()
        self._after_call()
        return self._finish()

    def _fail(self, act: str, topics: Sequence[str]) -> None:
        raise BankError(f"the bank has no line for {act!r} about {'/'.join(topics)} on {self.b.channel} ({self.b.conversation_id}, {self.speaker})")

    def _allowed(self) -> dict[str, float]:
        """The acts that make sense now, each with a factor for how pressing it is. Those of the other speaker mean: the turn ends."""
        mine = self._customer_acts() if self.speaker == "customer" else self._agent_acts()
        prefix, other = (C, A) if self.speaker == "customer" else (A, C)
        allowed = {prefix + act: f for act, f in mine.items() if act != END}
        full = len(self.turn) >= {"email": 6, "chat": 3, "phone": 4}[self.b.channel]
        if self._may_yield(mine, full):
            if self.gone or END in mine:
                return allowed | {END: mine.get(END, 1.0)}
            if full:
                allowed = {}
            there = self.speaker
            state = (self.queue, self.goal, self.due)
            self.speaker = "agent" if there == "customer" else "customer"
            if there == "customer":
                self.queue, self.goal = self._agent_duties(), None
                peek = {a: 1.0 for a in AGENT_ACTS}
            else:
                peek = self._customer_acts(fresh=True)
            self.speaker = there
            self.queue, self.goal, self.due = state
            allowed |= {other + act: f for act, f in peek.items() if act != END}
        return allowed
