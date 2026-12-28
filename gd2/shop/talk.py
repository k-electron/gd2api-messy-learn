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

import logging
import math
import re
import zlib
from collections.abc import Collection, Mapping, Sequence
from dataclasses import replace
from datetime import datetime, timedelta
from random import Random
from typing import Any

from .goods import clashes, load_catalogue, load_circumstances, safe_for, unclear_for
from .markov import ANY, Chain, Tally
from .phrases import (
    Bank,
    BankError,
    Line,
    Setting,
    attach,
    close_sentence,
    ended,
    is_plural,
    lower_first,
    plants,
    product_tags,
    spoken_name,
    upper_first,
    words,
)
from .suggest import Offer, Verdict, offers, verdict
from .types import AGENT_ACTS, CUSTOMER_ACTS, DENIALS, MOODS, Brief, Message, Talk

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
    moods = {mood: {ANY: {C + act: math.log(f) for act, f in (("vent", v), ("push_back", p), ("decline", p), ("accept", a), ("ask_policy", q), ("goodbye", b))}}
             for mood, (v, p, a, q, b) in MOOD_ON_ACTS.items()}
    styles = {style: {ANY: {A + act: math.log(f) for act, f in factors.items()}} for style, factors in STYLE_ON_ACTS.items()}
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
    smooth = {kind: {mood: {to: (p / 100 + .002) / 1.01 for to, p in zip(MOODS, row, strict=True)} for mood, row in rows.items()} for kind, rows in _MOVES.items()}
    base = smooth["neutral"]
    return Chain("mood", MOODS, base, by={"act": {kind: {m: {to: math.log(w / base[m][to]) for to, w in row.items()} for m, row in rows.items()}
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
    "approved": {"closed": .9, "refunded": .1},  # a refund is made only for a dispute: there the item is back already
    "refused": {"refused": .40, "escalated": .25, "closed": .35},
    "escalated": {"approved": .30, "refused": .45, "closed": .25},
    "refunded": {"closed": 1.0},
}
CASE = Chain("case", tuple(CASE_ROWS) + ("closed",), CASE_ROWS, absorbing=("closed",), adjust=_only, extra=("allowed",),
             by={"channel": {"email": {ANY: {"info_asked": -.55}}, "chat": {ANY: {"info_asked": 1.3}}, "phone": {ANY: {"info_asked": 2.0}}},
                 "evidence": {True: {ANY: {"photo_asked": 1.2}}}, "settled": {True: {ANY: {"info_asked": -.6}}}},
             slope={"strictness": {ANY: {"info_asked": .6, "escalated": -1.0}}, "detail": {ANY: {"info_asked": -.8}}})

PATHS = ("late", "stuck", "not_there", "wrong_door", "damaged_box", "address_before", "address_after", "signature", "split", "holiday")
FAULTS = {"defect", "not_as_described"}  # used or not, these go back
PRIVATE = {"friend", "neighbor", "street", "city", "place", "number", "years", "weekday"}  # what only the customer can say
FRIENDS = tuple("Dana Marcy Rob Teresa Glen Yolanda Pete Carla Vince Joanne Luis Bev Nate Corinne Ray Tanya Stu Marisol Greg Lorna Andre Patty Hugh Simone".split())
NEIGHBORS = ("Mrs. Ortiz", "Mr. Kowalski", "Mrs. Bell", "Mr. Tran", "Mrs. Hadley", "Mr. Osei", "Mrs. Fontaine", "Mr. Brandt", "Mrs. Nakamura", "Mr. Doyle", "Mrs. Pruitt", "Mr. Salas")
STREETS = ("Maple Street", "Harbor Road", "Linden Avenue", "Third Street", "Quarry Lane", "Willow Court", "Garfield Avenue", "Mill Road", "Dogwood Drive", "Union Street", "Prospect Avenue", "Creek Road")
PLACES = ("the hardware store", "the library", "the farmers market", "the laundromat", "the diner", "the feed store", "the community center", "the post office", "the garden center", "church", "the gym", "the thrift store")
NUMBERS = ("two", "three", "four", "five", "six", "eight", "ten", "a dozen")
WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

# --- what the shop's rules say about a product --------------------------------------------------------------------------------------

POWERED = {"Audio", "Phones & Accessories", "Computers & Accessories", "Smart Home", "TV & Streaming", "Wearables", "Cameras", "Gaming",
           "Kitchen Appliances", "Coffee & Tea Equipment", "Vacuums & Cleaning Tools"}
HARD = POWERED | {"Cookware", "Bakeware", "Furniture", "Tools & Hardware", "Grills & Outdoor Cooking", "Storage & Organization", "Strollers & Car Seats", "Jewelry & Watches"}
SOFT = {"Bedding & Bath", "Knitwear & Sweatshirts", "Tops & T-Shirts", "Coats & Jackets", "Pants & Jeans", "Dresses & Skirts", "Kids' Clothing"}
_SHOES = re.compile(r"\b(shoes?|boots?|sneakers?|sandals?|loafers?|heels|slippers|clogs|cleats|flats)\b", re.IGNORECASE)
_BOTTOM = re.compile(r"\b(pants|jeans|shorts|leggings|skirt|trousers|chinos|joggers|tights|trunks|briefs?|slacks)\b", re.IGNORECASE)
_CLOTH = re.compile(r"\b(shirt|t-shirt|tee|sweater|pullover|hoodie|cardigan|dress|coat|jacket|parka|blouse|top|vest|suit|blazer|polo|pajamas?|bodysuit|robe|bra"
                    r"|sweatshirt|tunic|jersey|gown|romper|fleece|raincoat)s?\b", re.IGNORECASE)
_CORD = re.compile(r"electric|cordless|rechargeable|\bLED\b|\blamp|smart|wireless|\bV\b|bluetooth|speaker|powered|toothbrush|dryer|heater|\bfan\b", re.IGNORECASE)
CITIES = {"Northeast": ("Albany", "Worcester", "Scranton", "Syracuse", "Allentown", "Nashua"), "Midwest": ("Dayton", "Peoria", "Duluth", "Omaha", "Lansing", "Wichita"),
          "South": ("Knoxville", "Macon", "Tulsa", "Shreveport", "Greensboro", "Waco"), "West": ("Boise", "Fresno", "Spokane", "Tucson", "Reno", "Salem")}
RELATIVES = ("sister", "brother", "mom", "dad", "cousin", "neighbor", "aunt", "friend")
REASON = {"misfit_small": "too_small", "misfit_large": "too_large", "defect": "defective", "not_as_described": "not_as_described", "late": "arrived_late",
          "regret": "changed_mind", "price": "changed_mind", "gift": "changed_mind", "spare": "changed_mind"}
RETURNS = frozenset(REASON) | {"clash", "exchange"}
ASKS = {  # what an agent may ask, by topic. Condition and "refund or another one?" are asked on the way to a yes.
    "defect": "wrong when tried every_time box part", "not_as_described": "differs went_by", "misfit_small": "tight usual snug",
    "misfit_large": "how_big big_where usual", "regret": "reason kind", "price": "cheaper_where price_now", "clash": "reason kind", "late": "needed", "gift": "",
    "spare": "which", "exchange": "instead colour usual", "delivery": "", "refund_dispute": "amount dropoff pending", "advice": ""}
ASKS = {topic: frozenset(names.split()) | {"told"} for topic, names in ASKS.items()}
MANAGER = re.compile(r"supervisor|manager|somebody who can", re.IGNORECASE)
AFTERWARDS = frozenset({"later", "charged", "return", "place", "sure"})  # questions about a parcel that make sense once they know what is done about it
ROUTES = {"matter": 72, "side": 13, "note": 15}  # how a fact comes up, where there is a choice
MATTERS = {"misfit_small", "misfit_large", "exchange", "clash", "regret", "gift", "advice", "not_as_described"}  # where a fact about the person can bear on the item
ASKED = ("side", "note")
KEEP = {"matter": 1.0, "side": .2, "note": .3}  # and how often it then comes up at all: few customers ask about something else, or are asked what to write down
PHOTO_FROM = 75  # dollars: for a fault in anything dearer the shop asks for a picture, except on the phone
WISH = re.compile(r"\b(return(ing)?|refund|send(ing)? (it|them|this|that|one|these|those|the [\w' -]{2,30}?) back|sending|(go|goes|going) back|give .{0,20}back|take .{0,20} back|exchange|swap|replace(d|ment)?|money back|label"
                  r"|(?<!into )(a|the) (new|smaller|bigger|larger|different) (one|size)(?! from| than)|(?<!there's )(?<!it's )(?<!it is )another (one|size)(?! than| in)|next size|size (up|down)|get rid|instead|(?<!for )(smaller|bigger) ones|(where|how) (do|can|should)? ?I (bring|send|ship|mail)|drop it off)", re.IGNORECASE)  # they have said what they want
WISHED_BACK = re.compile(r"\b(return(ing)?|refund|exchange|replacement|replace (it|them)|money back|send(ing)? (it|them|this|these|the [\w' -]{2,30}?) back|(goes|going) back(?! to| on)|take (it|them) back|get rid|send me (a )?new)\b", re.IGNORECASE)  # in a complaint, "the label says" and "it's another one" are no wish
CARRIER = re.compile(r"\b(called|phoned|asked|talked to|tried) (the carrier|their number|them)|carrier (says?|said|sent)|from the carrier", re.IGNORECASE)
NO_USE = re.compile(r"(cannot|can't|can not) (use|wear|afford)|no use to me|useless", re.IGNORECASE)  # not after "I changed my mind"
QUICKLY = re.compile(r"\b(one|a single) (email|message|reply)\b|that was (quick|fast)", re.IGNORECASE)
TELLS_AGAIN = re.compile(r"\b(order|record|entry|pull (that|it) up|account)\b", re.IGNORECASE)  # the order has been found already
READS_PAGE = re.compile(r"spec sheet|drawing|with the listing|open the listing", re.IGNORECASE)
REACTS = [(re.compile(line, re.IGNORECASE), acts, words_ and re.compile(words_, re.IGNORECASE)) for line, acts, words_ in (  # agents' words that take up something: what the customer must have done, or said
    (r"apology needed|no need to explain|explain yourself|stop apologizing", (), r"sorry|apolog|my (own )?fault|feel (bad|silly)|embarrass"),
    (r"^(yeah\. )?i hear that a lot|can't say it's wrong|you make a fair", ("push_back",), None),
    (r"^(oh, )?(that's fair|fair\b|fair enough|that is fair)", ("push_back", "vent", "decline", "ack"), None),
    (r"^(yeah\. )?(no, )?i (hear you|get it)|^you're (angry|right)|^i get why|^understood\.|frustration|to be mad", ("push_back", "vent"), None),
    (r"be (so )?(angry|mad|annoyed)|how angry", ("push_back", "vent"), None),
    (r"why it has to go back", (), r"return|back|refund"),
    (r"asked for a manager", (), r"manager|supervisor|somebody (else|who)"),
    (r"makes sense to try both", (), r"\btwo\b|\bboth\b"),
    (r"^thanks, that helps|^good to have your answer|quick answer", ("answer", "send_photo"), None))]
GRACE = re.compile(r"being decent|for not yelling|really nice about|cool about it|more than patient|been patient", re.IGNORECASE)  # only to those who have not complained
UNKNOWN = re.compile(r"not listed|isn't listed|silent on|doesn't say|does not say|not stated|don't know|nothing (on|about)|I'll ask|find out|inquire", re.IGNORECASE)
TO_THE_POINT = [(re.compile(asked, re.IGNORECASE), re.compile(told, re.IGNORECASE)) for asked, told in (  # what a quote must speak of to answer the question
    (r"dishwasher", r"dishwasher|wash|wipe|rinse"),
    (r"elastic|stretch", r"elastic|stretch|elastane|spandex|pull-on|draw(string|cord)|\bgive\b|button|zip|snap|smocked"),
    (r"\b(clean|wash)\b", r"wash|clean|wipe|rinse|launder|boil|soap|zips? off|comes? off|lifts? (off|out)|detach|remov"),
    (r"\b(loud|noisy|noise|quiet)\b", r"\bdB\b|quiet|silent|loud|hum|noise|soft|rattle|sounds?"),
    (r"how heavy|weigh", r"weigh|\blbs?\b|\boz\b|light|heavy to|gsm"),
)]
ENDURED = re.compile(r"patience|bearing with|sticking with|make it easy|hearing me out|on the order|valued customer", re.IGNORECASE)  # not to somebody who only asked something
HELPED = re.compile(r"helps|answers your|covers it|decide|there you go", re.IGNORECASE)
EITHER_OR = re.compile(r"\bor\b[^.?!]*\?\s*$", re.IGNORECASE)
YES_NO = re.compile(r"^(no|nope|yes|yeah|yep)\b", re.IGNORECASE)
MISLEADING = {"opened", "try", "judged_used", "how", "box", "can_swap", "swap_first", "swap_stock", "label", "pickup", "shipping", "method", "refund_time", "two_boxes",
              "papers", "gift_quiet", "broken_ship"}  # the shop's usual answer to these takes it for granted that the return will work
PROMISES = re.compile(  # said before the agent has looked, these would promise a return
    r"window's for|no harm done|explain yourself|easy one|no problem at all|no apology needed|keep it simple|don't worry|good news is|fix(ed| it|\?)|sort it\b|to sort out"
    r"|make (it|this) right|done right|less thing on your list|wasn't so bad|have kept that either|see to it|percent on us|(need|have) a reason|justify it|have to prove"
    r"|giving a reason|not give a reason|for any reason|no quiz|no trick|get your money|we're good|you're fine|entitled|take it back|we take it|happy to|changes things"
    r"|actually do something|off you\b", re.IGNORECASE)
OUTCOME = {"refunded": "outcome/refund", "replaced": "outcome/exchange", "store_credit": "outcome/credit"}
DONE = re.compile(r"^done|not there in a week|taken care of|sorted|all done|all set", re.IGNORECASE)  # agents' habits: nothing is done before the item is back
NOT_THEIR_FAULT = re.compile(  # out of place when the customer has broken it
    r"something you caused|everything right|doing anything wrong|caught (it )?before|already broken|one that works|came like that|left the building|supposed to work|deserved better"
    r"|what you paid for|duds|good faith|should(n't| not) (have )?happen", re.IGNORECASE)
EITHER = re.compile(r"^me$|\bboth\b", re.IGNORECASE)  # makes sense only after "this or that?"
DAYTIME = re.compile(r"\bgood (morning|afternoon|evening)", re.IGNORECASE)
HABIT_ODD = re.compile(r"plug it in, or")
ARGUED = re.compile(r"\b(fair case|your point|you've got a point|fair point)\b", re.IGNORECASE)  # only once they have made one
TELLS_OF = (  # general words that still name a kind of fault, and the pictures they go with
    (re.compile(r"\bcolou?r\b|\{colour\} (at all|I ordered)|(if this|photo it's|sad) \{?", re.IGNORECASE), {"colour_off"}),
    (re.compile(r"measurements|dimensions", re.IGNORECASE), {"size_off"}),
    (re.compile(r"\bmaterial\b|\bfinish\b|\bthinner\b|flims|look cheap|it looks cheap|cheap version", re.IGNORECASE), set()),
    (re.compile(r"\bstopped\b|\bstop\b|\bquits?\b|\bworking\b|doesn't work|worked fine|retire|\bdead on|\bfailed\b|\blasted\b|acting up|same thing|the manual|instructions|off and on|click\?|go for a minute|cannot be used|couldn't use", re.IGNORECASE), {"dead"}),
    (re.compile(r"(fell|falling|came|coming) apart|a piece of it|gave out", re.IGNORECASE), {"loose_part", "tear", "frayed", "peeling"}))
NEVER_RIGHT = {"wrong_item", "missing_part", "size_off", "colour_off"}
UNBROKEN = {"size_off", "wrong_item", "colour_off", "missing_part", "dead", "leak", "broken_zip", "crushed_box", "mold", "peeling"}
QUICK = {"Books & Hobbies", "Grocery & Household", "Beauty & Health"}  # things nobody sets up somewhere or replaces an old one with
TROUBLE = {"defect", "not_as_described", "late", "delivery", "refund_dispute", "misfit_small", "misfit_large"}  # somebody or something let them down
PAIRED = {"advice", "delivery"}  # whose lines come in small exchanges, see "Tags, version 2" in docs/spec.md
KNOWN = {"differs": "off", "wrong": "off", "tight": "fit", "snug": "fit", "big_where": "fit", "used": "used", "sealed": "used", "when": "noticed", "instead": "swap", "want": "want", "cheaper_where": "cheaper", "gift_role": "gift", "box": "outside", "neighbors": "asked_around"}
NOTHING = re.compile(r"^\[?(no|nope|nothing|not a thing)\b(?!.*(calls|emails|receipt|slip|ads\b|advertis|address|morning|stairs))|^leave it", re.IGNORECASE)  # to "anything for your notes?"
CONDITION = {"used", "worn", "like_new", "state", "sealed", "tags"}  # one question in other words
TELLING = {"reason", "wrong", "where", "kind", "hoped", "suits", "used", "use", "now", "who", "before"}  # questions that invite a circumstance
INVITES = re.compile(r"\b(what|how) (can|may|do|are)\b|\?|ask away|go ahead|tell me|what's|take your time|I'm listening", re.IGNORECASE)
CHEERFUL = re.compile(r"glad|pleasure|you got it|enjoy|all set|sorted|happy|great|some water|earned it|awesome|wonderful|good to go|should do it|covers it|gives you|literally|calling the shots|rate this|survey|a million|for shopping|nice to yourself", re.IGNORECASE)
LATER = re.compile(r"send|model number|for you\?$", re.IGNORECASE)
GONE = "photo"  # a tell that only the picture makes
BLAME = re.compile(r"our (fault|mistake|error)|shouldn't have (happened|left)|let you down|on us\b|that's on me|we got it wrong|that isn't right", re.IGNORECASE)
REQUEST = re.compile(r"\bplease\b|\b(tell|ask) (him|them|this one|the driver)\b|\b(could|can|may|must|has to|should|needs to|can't|doesn't have to) (he|the driver)\b|\b(he|the driver) (can|could|may|must|has to|should|needs to)\b|^(leave|put|ring|don't)\b|\b(it|this) (can|may|should) (go|come|be left|be placed)\b", re.IGNORECASE)  # a wish for the driver
REASONED = re.compile(r"called off|on a whim|going to use|just isn't|\b(like|use) (it|them)\b|reconsider|nothing.{0,14}wrong|shouldn't have|decided|(will not|won't) use|not me\b|still me\b|carried away|in love|in the closet|glass of wine|'cause it was there|a (fine|decent)|cancel|mind|\b(don't|do not|didn't|no longer|not) (really )?(need|want)|too (fast|quick)|impulse|\bnot for me|regret", re.IGNORECASE)
WENT_BY = re.compile(r"\b(pictures?|photos?|pics?|page|website|site|online|description|listing|says?)\b", re.IGNORECASE)
MISSED = re.compile(r"(needed|wanted) (it|them)|too late (for|to)|birthday|party|wedding|occasion|the day|christmas|holiday|event", re.IGNORECASE)
SMALL_TALK = re.compile(r"how your day|tell me", re.IGNORECASE)
GREET_ODD = re.compile(r"\blast (chat|time)|again|half an hour|queue|menu thing|callback", re.IGNORECASE)
BYE_ODD = re.compile(r"got this|email|waiting|I wait\b|look(ing)? forward|expect an answer|fix it|let me know|remain at your|just wait now", re.IGNORECASE)
EXPLAINS = re.compile(r"situation|into account|helps|before I ordered|in your notes|whole thing|have it|the story|off my chest|end of story", re.IGNORECASE)
GRUFF = re.compile(r"whatever|nothing more to say|we done", re.IGNORECASE)
HELD = re.compile(r"\b(use|used|box|boxes|tags?|opened|worn|wore|returned|still have|kept|packaging|here in|arrived|came)\b", re.IGNORECASE)  # details of an item that they have at home
HARM = re.compile(r"broken|damage|crack|apart|flaw", re.IGNORECASE)
FAULTY = re.compile(r"broke|damag|defect|\bfault|flaw|crack|chip|scratch|lemon\b|\bduds?\b|repair|glue|bad (spot|unit|ones?|on arrival)|(one|it) (that )?works|out of the box|lasted|\bfail|g[ai]ve out|not normal|get worse|came off|\bmaker"
                    r"|warranty|another one of those|you got it\b|quality team|safety|(stopped|not|n't|quit) work|(still|do|does|did) (it|that|this) (too|again|at all|after|this soon)|too soon|the next should|another one\?", re.IGNORECASE)  # not of a wrong item: it may be a good one
DATED = re.compile(r"\blate\b|\bdate\b|supposed|\bdue\b|promis|should|said|days?\b|week|\bby (now|\w+ \d)|was (for|to)\b|(January|February|March|April|May|June|July|August|September|October|November|December) \d", re.IGNORECASE)  # what "that's past the date, you're right" answers
TINKERED = re.compile(r"\bfix|things to last|had a go|gave up", re.IGNORECASE)
OUR_PAGE = re.compile(r"\b(the|your) (page|listing|description|website|site)\b|(photos?|pictures?) of the .* looked|\bdimensions given|it said regular|in the picture|\b(the|your) (size )?chart|on the page", re.IGNORECASE)  # held against what we showed
WORE_IT = re.compile(r"\bI('ve| have|'d| had)?( \w+)? (wore|worn|wear|had|used?|tried|put|open(ed)?|wash(ed)?|walk(ed)?|took|gave|went)\b", re.IGNORECASE)
NOT_SEEN = re.compile(r"rattl|nois|sound|click|buzz|\bhum|smell|inside|\b(one|left|right|other) side|corner|edge|\bon the (back|front|top|bottom|side|handle|lid|base)|won't|doesn't|stop(s|ped)|\bdead", re.IGNORECASE)  # nothing to point at, or they have pointed at it
DISLIKE = re.compile(r"agree with you|liking the taste|your taste", re.IGNORECASE)
BROKE = re.compile(r"broke|damage|crack|apart|quit|stopped|flaw|loose|last", re.IGNORECASE)
SUBJECT_ODD = re.compile(r"won't print|not working|can't open|charged twice|wrong \{item\}|someone else's|two problems|clarification|thank you|different size", re.IGNORECASE)
LISTING = re.compile(r"listing|this kind of thing|easy one", re.IGNORECASE)
ODD_VENT = re.compile(r"this delivery|send something back|spent more time", re.IGNORECASE)
ASIDE_LEAD = re.compile(r"by the way|\balso\b|^oh,|btw|fyi|fun fact|side note|funny thing|random|not that you asked|laugh|nobody asked|get this|too much information|secret|between|picture:"
                        r"|thing about me|backstory|gonna say|if I may add|sharing|just so you know|silly|life in one", re.IGNORECASE)
FULL = {"email": 7, "chat": 3, "phone": 4}


def PLAIN_LEAD(line: Line) -> bool:
    """Leads to an explanation that need nothing said before them."""
    return not _SECOND.search(line.text) and not ASIDE_LEAD.search(line.text)


_SECOND = re.compile(r"\b(also|other thing|left out|forgot|said before|didn't say|haven't mentioned|have said|first message|should add|nobody asked|asking|kind enough|other guy|again|"
                     r"changing|by the way|and,|oh,|oh and|side note|not that you asked|my {relative}|typed this|and I didn't)", re.IGNORECASE)


def topic_changes(topic: str) -> bool:
    """Is it going back only because they think differently now?"""
    return topic in ("regret", "gift", "spare", "price")


def settlement(talk: Talk) -> str | None:
    """What was agreed: refunded, replaced or store_credit, or it was refused. None: nothing was settled, or there was nothing to settle.
    After an approval it holds for the day the item arrives, if it ever does: the conversation does not know."""
    if talk.outcome != "approved":
        return talk.outcome if talk.outcome in ("refunded", "refused") else None
    offers = [act for m in talk.messages for act in m.act.split("+") if act.startswith("offer_")]
    return {"offer_exchange": "replaced", "offer_credit": "store_credit"}.get(offers[-1] if offers else "", "refunded")


OUR_FAULT = {"defect", "not_as_described", "late"}  # of these nothing is missing because of the customer
OPPOSITE = {"iphone_home": "android_home", "android_home": "iphone_home"}  # when one ends, the other begins
WEIGHED = {"window": {"defect", "not_as_described", "price", "late"}, "customer_damage": {"not_as_described"}}  # denial -> what the customer said that the agent must answer, not only refuse
ONLY = re.compile(r"\b(only|just|well inside|plenty|haven't missed|close enough|recent)\b", re.IGNORECASE)  # not on day 28
BOX = re.compile(r"\b(any|another|suitable|whatever|same|original) ([a-z]+ )?box\b|box (it|they) came in|as long as it's sturdy", re.IGNORECASE)
SAID = ((re.compile(r"\b(your|the|same) card\b|original (form of )?payment", re.IGNORECASE), ("method",)), (BOX, ("box",)), (re.compile(r"\blabel\b", re.IGNORECASE), ("label", "how")),
        (re.compile(r"\bdrop (it|them|the box) off|drop-off|post office|drop off the box", re.IGNORECASE), ("pickup",)),
        (re.compile(r"prepaid|\b(won't|doesn't|not) (pay|cost)|cost(s)? you (nothing|anything)|\bno (cost|charge)\b|at our cost|\bwe pay\b|postage paid", re.IGNORECASE), ("shipping",)),
        (re.compile(r"five to seven|5 ?(-|to) ?7|\b(a|in a|within a) week\b", re.IGNORECASE), ("refund_time",)),
        (re.compile(r"thirty days (to (get|send|mail)|from today|in which)|(good|valid|works|scans|holds) (for )?thirty days|within thirty days,? after that", re.IGNORECASE), ("send_by",)))  # words of an agent that answer a customer's question before it is asked
BRIDGE = .5  # how often something about the person is led in with "in case it matters"
LINKED = re.compile(r"^\[?(so|and|also|but|or|by the way|the reason|i('m| am)? ask|because|since|if|is|are|was|does|do|did|can|could|would|will|has|have|what|how|which|any|no\b,|yes|please|for what)\b|^[^.!]*\?", re.IGNORECASE)  # joins on by itself
KIND_WORDS = re.compile(r"\bkind\b|\bdoll\b|\bso nice\b|you're the best|been a (great |big |real )?help|you helped|wonderful|lifesaver", re.IGNORECASE)  # only to somebody who could help

TRIES = 12
LOG = logging.getLogger(__name__)


class Endless(RuntimeError):
    """A talk that finds no end."""


def converse(brief: Brief, bank: Bank, rng: Random, tally: Mapping[str, Tally] | None = None) -> Talk:
    """The whole conversation. `tally` may hold a Tally for "dialogue", "mood" and "case", which then count the moves and the odds of each.

    A request with a `denial` is refused, and the customer keeps the item: a denial never turns into a return, nor into a credit.

    Once in thousands of talks every fitting line is used up. Then it starts afresh with other luck, later with lines that may be said twice,
    and at last without what the customer would have told, which `told` then does not hold. A shop is never lost for want of a sentence."""
    missing: Exception | None = None
    for attempt in range(3 * TRIES):
        again, counted = attempt >= TRIES, {name: Tally() for name in tally or {}}
        silent = replace(brief, tells=[], remark=None) if attempt >= 2 * TRIES else brief
        try:
            talk = _Conversation(silent, bank, rng, counted, again).run()
        except (BankError, Endless) as error:
            missing = missing or error
            continue
        if attempt:
            LOG.warning("%s: attempt %d%s, %s", brief.conversation_id, attempt + 1, " without the tells" if silent is not brief else " with repeated lines" if again else "", missing)
        for name, t in counted.items():
            tally[name].merge(t)
        return talk
    raise missing


class _Conversation:
    def __init__(self, b: Brief, bank: Bank, rng: Random, tally: Mapping[str, Tally], again: bool = False) -> None:
        self.again = again  # lines may be said twice
        if b.refundable != (b.denial is None) or b.denial and b.denial not in DENIALS:
            raise ValueError(f"{b.conversation_id}: refundable is {b.refundable}, but the denial is {b.denial!r}")
        if b.denial and b.topic not in RETURNS:
            raise ValueError(f"{b.conversation_id}: denied {b.denial!r}, but {b.topic!r} asks for no return")
        if b.denial == "incomplete" and {b.topic, b.true_cause} & OUR_FAULT:
            raise ValueError(f"{b.conversation_id}: a part is gone, but the cause is {b.true_cause!r}, which is ours")
        self.b, self.bank, self.rng, self.tally = b, bank, rng, tally
        self.email, self.chat, self.phone = (b.channel == c for c in ("email", "chat", "phone"))
        self.topic, self.sub, self.mood, self.case, self.states = b.topic, b.product["subcategory"], b.mood, "opened", ["opened"]
        self.temper = 1 - b.person.traits.get("patience", .5)
        self.messages: list[Message] = []
        self.told: list[tuple[str, str, int]] = []
        self.clock, self.act, self.speaker = b.started_at, "", ""
        self.now = b.started_at  # when the message in the making is sent; by mail that can be days after the last one
        self.turn: list[tuple[str, str]] = []  # (act, text) of the message in the making
        self.turn_told: list[tuple[str, str]] = []
        self.turn_photos: list[str] = []
        self.queue: list[tuple[str, dict[str, Any]]] = []  # what the speaker must say before anything else
        self.due: tuple[str, Any] | None = None  # what the customer must react to
        self.policy: tuple[str, ...] | None = None  # the customer's open question
        self.goal: str | None = None  # the act the agent's turn is for
        self.greeted = {"customer": False, "agent": False}
        self.problem = self.photo_sent = self.photo_asked = self.closed = False
        self.order_known = b.order.get("order_id") is None
        self.seen = self.explained = False  # what the tracking says was read out; the customer said more than that there is a problem
        self.said: dict[str, set[str]] = {"agent": set(), "customer": set()}
        self.asked: set[str] = set()
        self.passed: set[str] = set()  # questions there were no words for
        self.count: dict[str, int] = {}
        self.spoken = 0
        self.first_problem: Line | None = None
        self.stage = "talk"  # talk, offered, settled, refused
        self.outcome = self.form = self.offer = self.just = ""
        self.offers, self.agrees, self.pending = 0, None, None
        self.heard: list[str] = []  # the acts of the customer's last turn
        self.last: list[str] = []  # and of the agent's
        self.answered_once = self.waiting = self.held = self.escalating = self.escalated = self.checked = self.photo_later = False
        self.curious, self.skipped = True, False
        self.heat = False  # has the customer let their anger show?
        self.receipt: tuple[str, str] | None = None  # what the agent acknowledges first
        self.news: tuple[str, bool] | None = None  # a circumstance just told, and whether it was only an aside
        self.verdicts: list[tuple[str, str]] = []  # what they told in an advice talk, and how ("now", "ended", "near_miss"), until the agent has held it against the page
        self.judged = ""  # how the last of them came out
        self.habits: set[str] = set()
        self.goal_with: dict[str, Any] = {}
        self.later: list[tuple[str, dict[str, Any]]] = []  # what the agent still has to say once all is settled
        self.tried: Sequence[str] = ()
        self.denial = b.denial
        self.established = b.denial is None  # does the agent know what the policy turns on?
        self.repeated = self.checked_case = False
        self.path = ""  # what happened to a parcel
        self.open: list[str] = []  # the questions of an advice talk that have no answer yet, in the order they were asked
        self.replied = ""  # the question that a reply belongs to
        self.admits = self.manager = False
        self._gap: timedelta | None = None
        self.noted = False  # has the agent asked what to put in the notes?
        self.asked_last: list[tuple[str, str]] = []  # the agent's last message, act by act
        self.chats = False  # is the answer to come small talk?
        self.elsewhere: list[Offer] = []  # what to answer to a question about something else
        self.wished = self.warmed = False  # have they said in words that it should go back; has the agent said how the order was found?
        self.heard_text = ""  # the customer's last message
        self.texts: list[str] = []  # all that was said
        self.unknown = False  # the page did not have the answer
        self.questions: dict[str, str] = {}  # what they asked about the page, by the pair it belongs to
        self.quoted: set[str] = set()  # what the agent has read out from the page
        self.mixed_up = b.topic == "defect" and bool(b.photo) and b.photo.shows == "defect" and b.photo.subject == "wrong_item"  # another item came: then nothing is broken, in nobody's words
        self.fetched = self.price_told = False  # has somebody been asked upstairs; have they heard that no difference is paid
        self.paused = self.bargains = False  # did they have to wait; did they ask for the difference in price?
        self._people(b)
        self._plan(b)
        # Whether it was used decides about anything that is not faulty. Many say so of their own accord, above all in a letter.
        self.vouches = self.topic in RETURNS - FAULTS and not b.denial and self.facts.get("used") == "no" and rng.random() < (.7 if self.email else .25)

    # --- setting the scene ---

    def _people(self, b: Brief) -> None:
        rng, p, day = self.rng, b.person, b.started_at.date()
        self.home = Random(p.person_id)  # what stays the same in all conversations of this person
        self.home_noise, self.home_quotes = .4 + 1.2 * self.home.random(), self.home.random() < .22
        name, attributes = spoken_name(b.product), b.product.get("attributes") or {}
        order, price = b.order, b.order.get("unit_price") or b.product["price"]
        self.delivered = day
        slots = {"item": name, "subcat": _short(self.sub), "price": f"${price:,.2f}".removesuffix(".00"), "name": p.name, "agent": b.agent.name,
                 "brand": b.product.get("brand") or "", "sku": b.product["sku"], "colour": attributes.get("colour") or "", "size": order.get("size") or "",
                 "city": self.home.choice(CITIES.get(p.demography.get("region"), CITIES["Midwest"])), "relative": self.home.choice(RELATIVES), "month": ""}
        self.late, self.counted, self.overdue = 0, None, 0
        if order.get("order_id") and order.get("ordered_at"):
            at = datetime.fromisoformat(str(order["ordered_at"]))
            gone, shipping = max(0, (day - at.date()).days), rng.randint(2, 5)
            if self.topic == "late" or b.true_cause == "late":
                shipping = max(6, gone - rng.randint(1, 3))
            shipping = min(shipping, max(1, gone - (31 if b.denial == "window" else 1)))
            if order.get("delivered_at"):
                shipping = max(0, (datetime.fromisoformat(str(order["delivered_at"])).date() - at.date()).days)
            self.late = gone - shipping
            self.delivered = at.date() + timedelta(days=shipping)
            days = {"late": shipping, "delivery": gone, "price": max(2, min(gone, rng.randint(3, 12))), "refund_dispute": rng.randint(8, 16)}.get(self.topic, self.late)
            slots |= {"order_id": order["order_id"], "order_date": f"{at:%B} {at.day}", "month": f"{at:%B}" if at.month != day.month else "", "days": str(days) if days >= 2 else ""}
            self.shipping = shipping
            self.counted = int(days) if self.topic not in ("late", "price") else None  # days that go on running while they write to each other
            if b.denial == "window" and self.late < 31:
                raise ValueError(f"{b.conversation_id}: denied for the window, but ordered only {gone} days before")
        size, sizes = order.get("size"), attributes.get("sizes") or []
        if size in sizes and len(sizes) > 1:
            i, step = sizes.index(size), {"misfit_small": 1, "misfit_large": -1}.get(b.true_cause) or rng.choice((1, -1))
            j = i + step if 0 <= i + step < len(sizes) else i - step
            if b.true_cause not in ("misfit_small", "misfit_large") or j == i + step:
                slots["size_other"] = str(sizes[j])
        voice = p.voice
        self.casual = voice in ("terse", "chatty", "blunt") and p.typing > .35 or p.typing > .75 and voice != "formal"
        ever, now = frozenset(c.kind for c in p.circumstances), {k for k, how in b.tells if how != "ended"}
        tags = product_tags(b.product)
        holds = _person_facts(p, day) | _product_facts(b.product, name) | tags | {"after" if order.get("order_id") else "before"} | {f"has:{k}" for k in now}
        if "vegan" not in ever:
            holds.add("not:vegan")
        slots |= {"friend": self.home.choice(FRIENDS), "neighbor": self.home.choice(NEIGHBORS), "street": self.home.choice(STREETS), "place": self.home.choice(PLACES),
                  "number": self.home.choice(NUMBERS), "years": str(self.home.randint(4, 23)), "weekday": self.home.choice(WEEKDAYS)}
        if b.gift:
            slots["relative"] = b.gift
        if b.compares:
            slots["item2"] = spoken_name(b.compares)
        slots["title"] = re.split(r"[:,(]", b.product["title"])[0].strip()
        slots = {k: str(v) for k, v in slots.items() if v}
        listing = [*(b.product.get("details") or ()), *(f"{key}: {', '.join(map(str, value)) if isinstance(value, list) else value}" for key, value in attributes.items()), b.product["title"]]
        family = {"advice": "advice", "delivery": "delivery", "refund_dispute": "refund", "exchange": "exchange"}.get(self.topic, "refused" if b.denial else "return")
        common = dict(channel=b.channel, mood=self.mood, month=day.month, circumstances=ever, title=b.product["title"].lower(), plural=is_plural(name), sub=self.sub, on=family,
                      listing=tuple(listing), rng=rng, holds=holds, owned=max(0, self.late) if order.get("order_id") else 99)
        self.days_had = self.late  # days since the delivery, by now
        self.bulky = "bulky" in tags
        level = 1 + 2 * p.detail + {"email": .4, "chat": -.5, "phone": 0}[b.channel]
        theirs = {k: v for k, v in slots.items() if k != "agent"}  # nobody knows a name before it is given
        self.customer = Setting(voice=voice, detail=min(3, max(1, level)), heard=self.bank.heard.setdefault(p.person_id, set()), slots=theirs, taste=zlib.crc32(p.person_id.encode()), **common)
        ours = {k: v for k, v in slots.items() if k not in PRIVATE}
        if order.get("order_id"):
            ours |= {"days": str(self.late) if self.late > 1 else "", "delivered": f"{self.delivered:%B} {self.delivered.day}", "wrote": f"{day:%B} {day.day}"}
        self.agent = Setting(voice=b.agent.style, detail=1.6 + (.4 if self.email else 0), slots={k: v for k, v in ours.items() if v}, taste=zlib.crc32(b.agent.agent_id.encode()), **common)
        self.facts, self.known = self.customer.facts, self.agent.facts  # how things are, and what the agent knows of it
        self._scene(b, tags)
        if b.photo and b.photo.shows == "defect":
            self.customer.defect = b.photo.subject or None
            self.customer.holds.add(f"defect:{b.photo.subject}")

    def _scene(self, b: Brief, tags: frozenset[str]) -> None:
        """How things are, settled before anybody speaks, so that no line can say otherwise."""
        rng, facts, topic, denial = self.rng, self.facts, self.topic, b.denial
        condition = b.condition
        if condition is None and topic in RETURNS:
            faulty = topic in FAULTS
            condition = {"worn": "used", "hygiene": "opened", "opened_food": "opened", "customer_damage": "damaged"}.get(denial or "") or (
                "used" if faulty and rng.random() < .55 else "tried" if faulty or topic.startswith("misfit") or topic in ("exchange", "clash") and not tags & {"sealed", "book"} else "unused")
        if condition:
            facts["condition"] = condition
            facts["used"] = "yes" if condition in ("used", "damaged") or denial in ("hygiene", "opened_food") else "no"
            facts["opened"] = "no" if condition == "unused" and topic in ("regret", "price", "gift", "spare", "late") and rng.random() < .45 else "yes"  # the others have looked inside
        if b.photo and topic in RETURNS and facts["opened"] == "no":  # there is no picture of a thing that nobody took out
            facts["opened"] = "yes"
        if topic in RETURNS - FAULTS and not denial and "sealed" in tags:  # food and personal care only come back unopened
            facts |= {"condition": "unused", "used": "no", "opened": "no"}
        if topic in FAULTS or denial == "customer_damage":
            late = denial == "customer_damage" or facts.get("used") == "yes" and self.late > 2 and rng.random() < .7
            facts["noticed"] = "later" if late else "first"
            facts["outside"] = "bad" if not late and not denial and rng.random() < .25 else "fine"
        if topic in RETURNS:
            facts["box"] = "no" if topic in FAULTS and rng.random() < .15 else "yes"  # it never decides anything
            if denial == "incomplete":
                facts["gap"] = "part"
            facts["dropped"] = "yes" if denial == "customer_damage" else "no"
        facts["gift"] = "giver" if b.gift or topic == "gift" else "none"
        facts["before"] = self.known["before"] = "yes" if any(x.get("order_id") and x.get("order_id") == b.order.get("order_id") for x in b.before or ()) else "no"
        facts["bought"] = self.known["bought"] = "yes" if b.order.get("order_id") else "no"
        if topic == "price":
            facts["cheaper"] = "here" if rng.random() < .6 else "else"
        elif topic == "exchange":
            facts["swap"] = "size" if b.true_cause.startswith("misfit") and "size_other" in self.customer.slots else "other"
        elif topic == "delivery":
            self._parcel(b)
        elif topic == "refund_dispute":
            facts["refund"] = self.known["refund"] = rng.choices(("late", "short", "credit"), (70, 20, 10))[0]
            paid = float(b.order.get("unit_price") or b.product["price"])
            gap = rng.choice((5.99, 7.95, 9.99))
            if facts["refund"] == "short" and paid < 2.5 * gap:
                facts["refund"] = self.known["refund"] = "late"
            if facts["refund"] == "short":
                for person in (self.customer, self.agent):
                    person.slots |= {"gap": f"${gap:.2f}", "got": f"${paid - gap:,.2f}".removesuffix(".00")}
        elif topic == "late":
            facts["want"] = "refund"
        if self.late > 14:
            facts["came"] = "long ago"

    def _parcel(self, b: Brief) -> None:
        """What happened to the parcel, and what the driver's photo shows."""
        given = b.delivery or {}
        self.path = given.get("path") or self.rng.choices(PATHS, (30, 14, 14, 6, 8, 4, 6, 6, 8, 4))[0]
        door = given.get("photo", "other" if self.path == "wrong_door" else None)
        days, promised = given.get("days_late"), b.order.get("promised_by")
        for person in (self.customer, self.agent):
            person.facts |= {"path": self.path, "door": door or "none"}
            if days:
                person.slots["days_late"], self.overdue = str(days), int(days)
            if promised:
                at = datetime.fromisoformat(str(promised))
                person.slots["promised"] = f"{at:%B} {at.day}"

    def _plan(self, b: Brief) -> None:
        rng, topic = self.rng, self.topic
        now = [k for k, how in b.tells if how != "ended"]
        self.clashing: set[str] = set()
        if b.true_cause == "clash":
            known = clashes(b.product["sku"], b.order.get("size")) if b.product["sku"] in load_catalogue() else frozenset(now)
            self.clashing = set(now) & known  # who keeps the reason to themselves may still mention something else, and that is not why
        for kind in self.clashing:
            self.customer.holds |= {f"clash:{kind}", f"clash:{kind}/photo"}
        sku, size = b.product["sku"], b.order.get("size")
        self.domain = clashes(sku, size) | safe_for(sku, size) | unclear_for(sku, size) if sku in load_catalogue() else None  # the circumstances that this product has to do with
        self.by_photo = [k for k, how in b.tells if how == GONE]
        self.pleads = set(now) & clashes(sku, size) - self.clashing if b.denial and self.domain is not None else set()  # it is not why they send it back, but against a no it counts
        self.customer.holds |= {f"clash:{kind}" for kind in self.pleads}
        asides: list[dict[str, Any]] = []
        for kind, how in b.tells:
            if how != GONE:
                main = kind in self.clashing
                place = "open" if b.denial else rng.choices(("open", "asked"), (45, 55))[0]
                asides.append({"kind": kind, "how": how, "main": True, "place": place} if main else self._place(kind, how, {a["place"] for a in asides}))
        # Red herrings do not know whether there is something to tell. The furious do not chat.
        if topic == "advice" and b.remark and any(l.near == b.remark and l.link not in ASKED and self._bears(l) and self.customer.allows(l) for part in ("core", "whole")
                                                  for l in self.bank.index.get(("customer", "give_detail", "red_herring", part), ())):  # somebody else's circumstance is why they ask
            asides.append({"kind": None, "how": "", "main": False, "place": "open", "route": "matter", "near": b.remark})
        elif rng.random() < .16 + .22 * b.person.detail and self.mood != "angry" and len(asides) < 2:
            asides.append(self._place(None, "", {a["place"] for a in asides}))
        asides = [a for a in asides if a["main"] or a["route"] and rng.random() < KEEP[a["route"]]]
        rng.shuffle(asides)
        self.asides = asides
        facts = self.facts
        facts["own_doing"] = "yes" if b.denial in ("customer_damage", "incomplete") else "no"  # then nothing was missing from the start
        if topic == "defect":  # nobody asks how damage came about that they have not heard of
            facts["broken"] = self.known["broken"] = "yes"
        self.want = "swap" if topic == "exchange" else "refund"
        if topic in ("misfit_small", "misfit_large", "defect", "not_as_described") and rng.random() < (.25 if topic == "not_as_described" else .32):
            self.want = "swap"
        if topic.startswith("misfit") and "size_other" not in self.customer.slots:
            self.want = "refund"
        if self.want == "swap":
            facts.setdefault("swap", "size" if topic.startswith("misfit") else "other")
        if topic in RETURNS:
            facts["want"] = self.want
        self.flexible = rng.random() < .55
        budget = b.person.detail
        self.left = {"give_detail": rng.choices((1, 2, 3), (1.7 - 1.5 * budget, 2, 1.2 + 2 * budget))[0], "ask_policy": rng.choices((0, 1, 2), (18, 47, 35))[0],
                     "vent": 2 if b.denial or self.mood == "angry" else 1, "push_back": rng.choices((1, 2, 3), (45, 35, 20))[0], "empathise": 2, "explain": 1, "advise": 1, "tip": rng.random() < .15}
        self.tryable = topic == "defect" and rng.random() < .25 and self.bank.has("agent", "advise", f"defect/{self.sub}")
        self.credit_first = topic in ("regret", "price", "spare") and rng.random() < .13
        self.why = b.denial or ""
        if b.denial:
            facts["verdict"] = "no"
            self._plan_denial(b.agent)
        self.ask_order = not self.order_known and rng.random() < {"phone": 1.0, "chat": .95, "email": .3}[b.channel]
        self.agent.slots.pop("month", None)
        if not self.ask_order and b.order.get("order_id"):
            self.known["order"] = "given"

    def _plan_denial(self, agent: Any) -> None:
        """How the no comes about, and what may follow it. It depends on both people."""
        rng, kind = self.rng, (1 - agent.strictness) * (.5 + agent.patience)
        self.left["push_back"] = rng.choices((0, 1, 2), (.2, .55, .25))[0]
        self.left["explain"] = 0  # the refusal names the rule, once
        self.left["advise"] = int(rng.random() < .15 + .4 * kind)
        self.admits = rng.random() < (.5 if self.email else .3)
        if self.why in ("window", "final_sale") and rng.random() < .5:
            self.established = True  # it says so on the screen

    # --- the run ---

    def run(self) -> Talk:
        """One act after the other. The chain draws from the speaker's own acts and, once nothing more must be said, from the other's: then
        the turn ends and the draw is made again among what the other can sensibly do."""
        self.speaker = "agent" if self.phone else "customer"
        self.act = ""
        self._begin()
        for _ in range(500):
            own = self._options()
            if self._may_yield():
                if len(self.turn) >= FULL[self.b.channel]:
                    own = {}
                theirs = AGENT_ACTS if self.speaker == "customer" else CUSTOMER_ACTS
                other = A if self.speaker == "customer" else C
                if not own or self._step({self._name(a): f for a, f in own.items()} | {other + a: 1.0 for a in theirs}, None)[0] == other[0]:
                    if self._hand_over():
                        break
                    continue
            if not own:
                if self.closed and self.speaker == "customer":
                    break  # all is said, and the last mail stays without an answer
                self._fail("anything", (self.topic, self.stage, self.act))
            while own:
                act = self._step({self._name(a): f for a, f in own.items()}, self.tally.get("dialogue")) if self.act else self._name(next(iter(own)))
                if self._perform(act[2:]):
                    self.act = act
                    break
                if self.skipped:
                    self.skipped = False  # the next in the queue
                    break
                del own[act[2:]]
                if act[2:] == self.goal == "advise" and self.speaker == "agent" and self.stage == "refused":  # no tip for such a thing
                    self.goal = None
                    self.queue.append(("close", {}))
                    break
                if act[2:] == self.goal and self.speaker == "agent" and (act[2:].startswith("ask_") or "try" in self.goal_with):
                    self.curious = self.curious and "try" in self.goal_with  # nothing left that fits: decide instead
                    if self.goal_with.get("again"):
                        self.pending = self.goal_with["again"]
                        self.passed |= set(self.goal_with.get("topics", ()))
                    self._decide()
                    break
            else:
                if not self._may_yield():
                    self._fail(act[2:], self.tried)
                if self._hand_over():
                    break
        else:
            raise Endless(f"{self.b.conversation_id} does not end")
        self._after_call()
        return self._finish()

    def _name(self, act: str) -> str:
        return (C if self.speaker == "customer" else A) + act

    def _step(self, allowed: dict[str, float], tally: Tally | None) -> str:
        agent = self.b.agent
        return DIALOGUE.step(self.rng, self.act, tally=tally, channel=self.b.channel, mood=self.mood, style=agent.style, strictness=agent.strictness, allowed=allowed)

    def _fail(self, act: str, topics: Sequence[str]) -> None:
        raise BankError(f"the bank has no line for {self.speaker} {act!r} on {'/'.join(topics)} by {self.b.channel} ({self.b.conversation_id})")

    def _acts(self) -> list[str]:
        return [act for act, _ in self.turn]

    def _hand_over(self) -> bool:
        """End the message and give the floor to the other. True: the conversation is over."""
        acts, said = self._acts(), self.turn
        self._flush()
        if self.speaker == "customer":
            self.heard = acts
            self.asides = [a for a in self.asides if not a.get("again")]  # that moment has gone
            self.speaker = "agent"
        else:
            self.last = acts
            self.asked_last = said
            self.answered_once = self.answered_once or self.problem
            if self.waiting and self.email:  # the next mail is the agent's too
                self._gap = timedelta(hours=self.rng.uniform(4, 30))
            else:
                self.speaker = "customer"
        if self._over():
            return True
        self._begin()
        return False

    def _over(self) -> bool:
        if self.asides or self.due or not self.closed:
            return False
        if self.speaker == "agent":  # the customer has had the last word
            return True
        return self.rng.random() < {"email": .72, "chat": .35, "phone": .12}[self.b.channel]

    def _begin(self) -> None:
        self.queue, self.goal = [], None
        self.now = self._next_mail() if self.email and self.messages else self.clock
        self._date()
        if self.speaker == "agent":
            self.judged = ""
            self._plan_agent()

    def _next_mail(self) -> datetime:
        """When the next letter is written. It is drawn before the words are chosen, so that every count of days is right on that day."""
        rng = self.rng
        step = self._gap or timedelta(hours=min(96, rng.lognormvariate(2.0 if self.speaker == "agent" else 1.6, .9)))
        self._gap = None
        then = self.clock + step
        if self.speaker == "agent" and not 8 <= then.hour < 19:
            then += timedelta(hours=(8 - then.hour) % 24 + rng.random() * 3)
        elif self.speaker == "customer" and 0 <= then.hour < 6:
            then += timedelta(hours=7 + rng.random() * 3)
        return then

    def _date(self) -> None:
        """Days since the delivery, on the day of this message. Whether a return is in time was settled on the day of the customer's first."""
        if not (self.b.order.get("order_id") and self.email):
            return
        waited = (self.now.date() - self.b.started_at.date()).days
        self.days_had = self.late + waited
        self.agent.slots["days"] = str(self.days_had)
        if self.days_had < 2:
            del self.agent.slots["days"]
        if self.counted is not None and self.counted + waited > 1:
            self.customer.slots["days"] = str(self.counted + waited)
        if self.overdue and self.path in ("late", "stuck", "holiday"):
            self.customer.slots["days_late"] = self.agent.slots["days_late"] = str(self.overdue + waited)
        self.customer.owned = max(0, self.days_had)

    def _may_yield(self) -> bool:
        if not self.turn or self.queue or self.goal:
            return False
        if self.speaker == "agent":
            return True
        if self.due:
            return False
        if not self.problem:
            return self.chat and not self.greeted["agent"]
        if (self.topic in PAIRED or self.denial) and self.by_photo and not self.photo_sent and not self.phone:
            return False
        aside = self._aside()
        return aside is None or aside[1] < 20

    # --- what the customer can sensibly do ---

    def _aside(self) -> tuple[dict[str, Any], float] | None:
        """The next thing to be told in passing, if this is a moment for it, and how pressing it is. Never in the place of an answer."""
        if not self.problem or self.due:
            return None
        opening = not self.answered_once
        settled = self.stage in ("settled", "refused")
        if self.stage == "refused":  # after a no, nobody goes on about something else; but what speaks against keeping the item they may say now, or again
            self.asides = [a for a in self.asides if a["main"] or a.get("again") or a["kind"] and a["route"] == "matter" and not self.closed]
        if self.stage == "settled" and self.topic in RETURNS:  # the item goes back, so what it would have been like at home no longer matters
            self.asides = [a for a in self.asides if a["main"] or a["route"] != "matter"]
        if self.email and self.closed:  # no new matters once the last letter is written
            self.asides = [a for a in self.asides if a["main"]]
        for a in self.asides:
            if a["place"] == "asked" and not a["main"] and (settled or self.closed or self.email):
                a["place"] = "late"  # nobody has asked
            if a["place"] == "note":  # when they are asked
                if self.closed:
                    return a, 40.0
                continue
            if a["place"] == "side":  # another matter: once this one is done, or in the same letter
                if self.email or self.closed or settled and self._last() != "refuse":
                    return a, 40.0
                continue
            if a.get("again") or opening and (a["place"] == "open" or self.email):
                return a, 40.0
            if not opening and a["place"] == "asked" and a["main"]:
                return a, 40.0
            if not opening and a["place"] != "asked":
                last_chance = self.closed or self.email or self.last[-1:] == ["close"] or self.stage in ("settled", "refused")
                if last_chance or self.waiting or a.get("route") == "matter" and self.topic in RETURNS:
                    return a, 40.0 if last_chance else 6.0
        return None

    def _routes(self, kind: str | None, how: str) -> dict[str, bool]:
        """How a fact can come up when it is not the reason for the return: because it has to do with this product and this problem,
        as the reason for a question about something else, or for the notes on the account. Small talk goes the same ways."""
        s, topic = self.customer, "red_herring" if kind is None else kind + ("/ended" if how == "ended" else "")
        lines = self.bank.index.get(("customer", "give_detail" if kind is None else "give_circumstance", topic, "core"), []) \
            + self.bank.index.get(("customer", "give_detail" if kind is None else "give_circumstance", topic, "whole"), [])
        matter = any(l.link in ("matter", "reason", None) and self._bears(l) and s.allows(l) for l in lines)
        return {"matter": matter} | {link: any(l.link == link and s.allows(l) and (link == "note" or self._offers(l, kind if how != "ended" else None)) for l in lines) for link in ("side", "note")}

    def _offers(self, line: Line, kind: str | None) -> list[Offer]:
        """What the shop has that answers a question about something else. One that has no answer is not asked."""
        return offers(line.text, line.goods, kind or line.near, self.b.started_at.date())

    def _bears(self, line: Line) -> bool:
        """Does it have to do with this product, and with what the talk is about? Short sleeves are no news in a complaint about a zipper."""
        kind = line.near if line.topic == "red_herring" else line.topic.partition("/")[0]
        if line.link == "reason":
            return kind in self.pleads
        if not line.placed or self.topic not in MATTERS and line.on is None and not (self.denial and kind in (self.domain or ())):
            return False
        return kind is None or self.domain is None or kind in self.domain or self.topic == "delivery" and not (line.fits or line.subs or line.listing or line.needs)

    def _place(self, kind: str | None, how: str, taken: Collection[str] = ()) -> dict[str, Any]:
        """The way in which something is told that did not cause the return, drawn alike for facts and for small talk."""
        can = self._routes(kind, how)
        if kind is None:  # as if there were some fact to tell, so that the way says nothing
            like = self._routes(self.rng.choice(list(load_circumstances())), "now")
            can = {route: yes and like[route] for route, yes in can.items()} if any(yes and like[route] for route, yes in can.items()) else can
        can["note"] &= not self.denial and (can["matter"] or self.topic.startswith("misfit"))  # what they buy here must give a reason for a note, and nobody asks after a no
        can["side"] &= not self.denial and self.topic != "refund_dispute"
        if any(can[route] and route not in taken for route in can):  # not two of a sort in one talk
            can = {route: yes and route not in taken for route, yes in can.items()}
        weights = [w * can[route] for route, w in ROUTES.items()]
        route = self.rng.choices(list(ROUTES), weights)[0] if any(weights) else ""
        place = "open" if route == "matter" and (self.topic == "advice" or self.email) else self.rng.choices(("open", "asked"), (55, 45))[0] if route == "matter" else route or self.rng.choice(("open", "late"))
        return {"kind": kind, "how": how, "main": False, "place": place, "route": route}

    def _options(self) -> dict[str, float]:
        if self.speaker == "agent":
            return self._agent_options()
        if self.due:
            return self._reply()
        said, left, last = self._acts(), self.left, self._last()
        if self.topic in PAIRED and self.by_photo and self.problem and not self.photo_sent and not self.phone:
            return {"send_photo": 1}  # nobody would ask for one
        if not self.greeted["customer"] and not (self.phone and self.rng.random() < .3):
            return {"greet": 1}
        if not self.problem:
            return {"state_problem": 1}
        if self.denial and self.by_photo and not self.photo_sent and not self.phone:
            return {"send_photo": 1}  # before the answer, which may come at once
        o: dict[str, float] = {}
        opening, bad = not self.answered_once, self.mood in ("annoyed", "angry")
        settled = self.stage in ("settled", "refused") or self.closed
        if aside := self._aside():
            o["give_detail" if aside[0]["kind"] is None else "give_circumstance"] = aside[1]
            if self.closed and aside[1] >= 20:
                return o
        if self.stage == "talk" and left["give_detail"] and "give_detail" not in o and (opening or self.topic not in PAIRED) and (opening or last not in ("hold", "escalate")):
            o["give_detail"] = 1.0
        if self.vouches and opening and "give_detail" not in o and not self.due:
            o["give_detail"], left["give_detail"] = 8.0, max(1, left["give_detail"])
        if self.admits and not self.established and self.stage == "talk" and "give_detail" not in said and opening:
            o.setdefault("give_detail", 6.0)
            left["give_detail"] = max(1, left["give_detail"])
        if left["ask_policy"] and not self.policy and not (self.topic == "advice" and self.open and not self.email) and "goodbye" not in said and "ask_policy" not in said and last not in ("close", "hold", "escalate"):
            o["ask_policy"] = .5 if opening or self.stage == "refused" else 1.0
        if left["vent"] and "vent" not in said and self.topic != "advice" and (bad or opening and self.topic in TROUBLE and self.rng.random() < .1) and not (self.stage == "settled" and last != "refuse") and last != "close":
            o["vent"] = 1.0
        if last == "refuse" and left["push_back"] and not said:
            o["push_back"] = 6.0 if self.denial else 3.0
        if self.b.photo and not self.photo_sent and not self.phone and opening and "send_photo" not in said:
            o["send_photo"] = 30.0  # who has taken a picture sends it
        if self.answered_once and not said and last != "close":
            o["ack"] = 1.0
        if self.answered_once and "thank" not in said and self.count.get("thank", 0) < 2 and (settled or last == "advise") and "vent" not in said and "push_back" not in said:
            o["thank"] = 1.0 if self.mood != "angry" else .2
        if self.closed and not self.email and "goodbye" not in said and not (aside and aside[1] >= 20):
            o["goodbye"] = 4.0
        if self.closed and "goodbye" in said:
            return {}
        return o

    def _reply(self) -> dict[str, float]:
        kind, what = self.due
        told = next((a for a in self.asides if a["main"] or a["place"] == "asked"), None)
        if kind == "question":
            if told and TELLING & set(what):
                self.chats = told["kind"] is None
                return {"give_circumstance" if told["kind"] else "give_detail": 1}
            if what[0] in ("differs", "went_by", "wrong"):
                self.explained = True
            if what[0] == "reason" and self.left["give_detail"] and self.topic != "clash":
                return {"give_detail": 1.0, "answer": .02}
        elif kind == "photo" and self.b.photo and not self.photo_sent and not self.phone:
            return {"send_photo": 1}
        elif kind == "photo" and not self.phone and self.mood in ("annoyed", "angry") and self.left["push_back"]:
            return {"push_back": 1}
        elif kind in ("else", "notes") and (more := next((a for a in self.asides if a["place"] == ("side" if kind == "else" else "note")), None)):
            self.chats = more["kind"] is None
            return {"give_circumstance" if more["kind"] else "give_detail": 1}
        elif kind == "offer":
            return {"accept" if self._agrees(what) else "decline": 1}
        return {"answer": 1}

    def _last(self) -> str:
        """What the agent's turn came down to. "hold" only if the customer really has to wait."""
        last = self.last[-1] if self.last else ""
        return "confirm" if last == "hold" and not self.waiting else last

    def _agrees(self, offer: str) -> bool:
        if self.offers >= 2:
            return True
        if self.agrees is None:
            wanted = "swap" if offer == "offer_exchange" else "refund"
            self.agrees = wanted == self.want and offer != "offer_credit" or self.flexible and self.mood not in ("angry",)
        return self.agrees

    # --- what the agent sets out to do ---

    def _case(self, allowed: dict[str, float]) -> str:
        b = self.b
        new = CASE.step(self.rng, self.case if self.case in CASE_ROWS else "opened", tally=self.tally.get("case"), channel=b.channel, evidence=bool(b.photo),
                        settled=self.photo_sent, strictness=b.agent.strictness, detail=b.person.detail, allowed=allowed)
        self.case = new
        self.states.append(new)
        return new

    def _plan_agent(self) -> None:
        rng, b, q = self.rng, self.b, self.queue
        if not self.greeted["agent"]:
            q.append(("greet", {}))
            if self.phone or not self.problem:
                return
        elif self.email and not self.waiting and rng.random() < .85 or self.email and self.waiting:
            q.append(("greet", {"topics": ["reply"], "again": self.waiting}))
        if self.waiting and not self.email and not self.escalating and rng.random() < .55:
            q.append(("hold", {"topics": ["back"]}))
        if self.receipt:
            act, topic = self.receipt
            if rng.random() < {"found": .8, "gotphoto": 1.0 if self.topic in PAIRED else .75, "noted": 1.0, "passed_on": .95}.get(topic, .6):
                if topic == "found" and rng.random() < .6:
                    act = "confirm"
                q.append((act, {"topics": [topic]}))
            self.receipt = None
        if self.news:
            off = self.news[1]
            self.news = None
            if self.stage == "talk" and rng.random() < b.agent.listening * ((.9 if self.topic in PAIRED else .2) if off else .4):
                q.append(("empathise", {"topics": ["heard/aside" if off else "heard"], "may": True}))
        asked_first = self.policy and "ask_policy" in self.heard and not any(a.startswith("give_") for a in self.heard[:self.heard.index("ask_policy")])
        if asked_first:
            q.append(("explain_policy", {}))
        if self.elsewhere and not self.email:  # in a letter their own matter comes first
            q += [("advise", {"offer": o}) for o in self.elsewhere]
            self.elsewhere = []
        if self.email and not self.warmed and not self.ask_order and self.b.order.get("order_id") and self.b.order["order_id"] not in " ".join(self.texts) and self.topic != "advice":
            q.append(("confirm", {"topics": ["byemail"], "may": True}))
        self.warmed = True
        if asked_first:
            pass
        elif self.policy:
            q.append(("explain_policy", {}))
        elif self.open and self.stage != "talk":
            q += [("explain_policy", {})] * len(self.open)
        self.paused, self.waiting = self.waiting, False
        self._decide()
        if self.verdicts and not self.open:  # otherwise after the answer
            at = next((i for i, (act, _) in enumerate(q) if act == "close"), len(q))
            q[at:at] = self._verdicts()

    def _decide(self) -> None:
        """The goal of the agent's turn, from the case chain and what has been settled."""
        self.goal = None
        rng, b, q, heard, topic = self.rng, self.b, self.queue, self.heard, self.topic
        if self.closed:
            return
        if self.escalating:
            return self._answer_from_above()
        if self.stage == "offered":
            if "accept" in heard or self.offers >= 3:
                return self._settle("replaced" if self.offer == "offer_exchange" else "refunded")
            other = "offer_refund" if self.offer != "offer_refund" else "offer_exchange"
            self.goal, self.goal_with = other, {"topics": ["after_decline", topic, "any"]}
            return None
        if self.denial and self.stage == "refused" and self._soften(heard):
            return None
        if "send_by" in self.asked:  # said already
            self.later = [x for x in self.later if not str(x[1].get("topics", [""])[0]).startswith("outcome/send_by")]
        if self.later and "goodbye" not in heard:
            q.append(self.later.pop(0))
            return None
        if self.stage == "settled" or self.stage == "refused" and "push_back" not in heard:
            if self.stage == "refused" and self.policy and not self.email:
                return None
            if not self.email and not any(a["place"] == "side" for a in self.asides) and self._asks_for_notes():
                q.append(("confirm", {"topics": ["notes"], "due": ("notes", ())}))
                return None
            if not self.email and not self.checked and self.stage == "settled" and "goodbye" not in heard and rng.random() < .25 or not self.email and any(a["place"] == "side" for a in self.asides):
                self.checked = True
                q.append(("confirm", {"topics": ["else"], "due": ("else", ())}))
            else:
                q.append(("close", {}))
            return None
        decision = self.pending
        self.pending = None
        if not decision:
            decision = self._case(self._gates())
        if decision in ("approved", "refused") and self.stage == "talk" and not self.held and rng.random() < {"chat": .42, "phone": .6, "email": .04}[b.channel]:
            self.held = self.waiting = True
            self.pending = decision
            q.append(("hold", {}))
            return None
        if decision == "info_asked":
            if self.ask_order:
                self.goal, self.goal_with = "ask_order", {}
            elif not self.established:
                self.goal, self.goal_with = "ask_detail", {"topics": [f"denied/{self.why}"]}
            elif self.facts.get("refund") == "late" and "dropoff" not in self.asked:
                self.asked.add("dropoff")
                self.goal, self.goal_with = "ask_detail", {"where": ("dropoff",)}
            else:
                self.goal, self.goal_with = "ask_detail", {}
                if self.topic in PAIRED:
                    return self._inform(ask=True)
                if self.tryable and self.first_problem and self.first_problem.defect == "dead" and self._answerable("tried") and "tried" not in self.asked:
                    self.tryable = False
                    self.goal, self.goal_with = "advise", {"topics": [f"defect/{self.sub}"], "due": ("question", ("tried",)), "try": True}
        elif decision == "photo_asked":
            self.goal, self.goal_with = "ask_photo", {}
        elif decision == "escalated" and self.facts.get("refund") == "late" and not self.escalated and rng.random() < .7:
            self.goal, self.goal_with = "escalate", {"topics": ["case/pending"], "settles": "escalated"}  # the box is not checked in yet
        elif decision == "escalated":
            self.goal, self.goal_with = "escalate", {"topics": [f"policy/{self.why}", "answered", topic, "any"] if self.stage == "refused" else [topic, "any"]}
        elif decision == "refused":
            again = self.stage == "refused"
            if topic == "refund_dispute":
                self.goal_with = {"topics": ["again"] if again else ["case/refund_dispute"]}
            else:
                self.goal_with = {"topics": [f"denied/again/{self.why}", "denied/again", "again"] if again
                                  else [f"policy/{self.why}"]}  # the rule must be named once
            if not again and topic in WEIGHED.get(self.why, ()):
                ours = topic == "defect" and (self.mixed_up and "wrong_item" or self.first_problem and self.first_problem.defect or self.b.photo and self.b.photo.subject) in NEVER_RIGHT  # no maker repairs a wrong parcel
                q += [("refuse", self.goal_with), ("explain_policy", {"topics": [f"denied/claim/{'damage' if self.why != 'window' else 'ours' if ours else topic}"]})]
            else:
                self.goal = "refuse"
        elif decision == "approved":
            if topic == "refund_dispute":
                self.goal, self.goal_with = "advise", {"topics": ["case/refund_dispute"], "settles": "refunded"}
            else:
                self._approve()
        elif topic in PAIRED:  # closed: a question was answered
            self._inform()
        else:
            q.append(("close", {}))
        return None

    def _verdicts(self) -> list[tuple[str, dict[str, Any]]]:
        told, self.verdicts = self.verdicts, []
        return [("advise", {"verdict": fact, "may": True}) for fact in told]

    def _judge(self, kind: str, how: str) -> tuple[str, Line] | None:
        """What they need, held against the page of the product they ask about: that it clashes, that it suits, or that the page does not say.
        It says nothing of what they buy later. Somebody else's need is judged in the same way and the same words: the answer depends on what the page says,
        not on whose need it is. What has ended does not stand in the way."""
        s, sku = self.agent, self.b.product["sku"]
        if sku not in load_catalogue():
            return None
        if how == "ended" and kind in OPPOSITE:  # who has changed phones needs what fits the new one
            kind, how = OPPOSITE[kind], "now"
        rule = self.bank.has("agent", "advise", f"verdict/rule/{kind}")
        judged = how == "now" or how == "near_miss" and not rule and kind != "partner_vetoes"
        found = verdict(sku, self.b.order.get("size"), kind) if judged else Verdict("clear")
        if how == "now" and rule:  # not the product decides, but the return policy
            found = Verdict("rule")
        self.judged = {"clear": "safe", "unclear": "open", "rule": "clash" if kind == "one_event" else "safe"}.get(found.sort, found.sort)
        topics, slots = [f"verdict/{found.sort}/{kind}"], s.slots
        quoted = found.quote and (found.quote in self.quoted or found.quote.lower() in " ".join(self.texts + [t for _, t in self.turn]).lower())
        if not self.bank.has("agent", "advise", topics[0]):
            if found.sort == "open" or found.sort == "unclear" and (quoted or not found.quote):
                topics = ["verdict/open" if found.claim else "verdict/open/rest"]
            elif found.sort == "clear" or found.sort in ("clash", "safe") and not found.claim:  # the rules have nothing to add
                topics = ["verdict/clear"]
            elif found.quote and not quoted:
                topics = [f"verdict/{found.sort}"]
                self.quoted.add(found.quote)
            else:
                topics = [f"verdict/{found.sort}/again"]
        s.slots = slots | {"claim": found.claim, "found_detail": found.quote}
        line = self._pick("advise", topics, ("core",), thin=1)
        text = s.say(line) if line else ""
        s.slots = slots
        return (text, line) if line else None

    def _asks_for_notes(self) -> bool:
        """What the shop should know next time: asked now and then, whether or not there is something to tell."""
        if self.noted or not self.bank.has("agent", "confirm", "notes"):
            return False
        self.noted = any(a["place"] == "note" for a in self.asides) or self.topic.startswith("misfit") and not self.denial and self.rng.random() < .015
        return self.noted

    def _soften(self, heard: Sequence[str]) -> bool:
        """After the no, a word of advice, if this agent is the kind. Nobody is offered a credit: it would be a second verdict, for those who ask twice."""
        asked = "push_back" in heard
        if self.closed or "goodbye" in heard:
            return False
        if not asked and self.left["advise"]:
            self.left["advise"] = 0
            self.goal, self.goal_with = "advise", {"topics": [f"denied/advice/{self.why}", "denied/advice"]}
            return True
        return False

    def _approve(self) -> None:
        """The way to a yes: the condition is known, date and condition are held against the policy where the customer can hear it, and it is
        clear whether they want the money or another one."""
        rng, topic, known, email = self.rng, self.topic, self.known, self.email
        if topic == "price" and not self.price_told and "price" not in (self.policy or ()):  # the lower price is why they write, asked or not
            self.price_told = True
            self.queue.append(("explain_policy", {"topics": ["to/ask_policy/price"]}))
        if topic == "defect" and "wrong" not in self.passed | self.asked and self._answerable("wrong"):  # nobody has said yet what it is
            self.passed.add("wrong")
            self.goal, self.goal_with = "ask_detail", {"again": "approved"}
            return
        if topic == "not_as_described" and "differs" not in self.passed | self.asked and self._answerable("differs") and "off" not in known:
            self.passed.add("differs")
            self.goal, self.goal_with = "ask_detail", {"where": ("differs",), "again": "approved"}
            return
        if topic not in FAULTS and "used" not in known and "condition" not in self.passed:
            self.goal, self.goal_with = "ask_detail", {"topics": ["condition"], "again": "approved"}
            return
        swappable = topic == "exchange" or topic in FAULTS or topic.startswith("misfit") and "size_other" in self.customer.slots
        wanted = known.get("want") or ("swap" if topic == "exchange" else None)
        if not self.wished and not swappable and "wish" not in self.passed | self.asked:  # nobody sends back what they were not asked about
            self.goal, self.goal_with = "ask_detail", {"topics": ["wish"], "again": "approved"}
            return
        if wanted == "swap" and self.facts.get("swap") == "size" and "new_size" not in self.passed | self.asked and not self._size_said():
            self.goal, self.goal_with = "ask_detail", {"topics": ["new_size"], "again": "approved"}
            return
        if not self.checked_case:
            self.checked_case = True
            self.queue.append(("confirm", {"topics": ["check"]}))
        if wanted is None and swappable and "want" not in self.passed and (not self.wished or not email and rng.random() < .55):
            self.goal, self.goal_with = "ask_detail", {"topics": ["want"], "again": "approved"}
        elif wanted == "swap" or wanted is None and swappable and self.want == "swap" and rng.random() < .7:
            if wanted and (topic != "exchange" or rng.random() < .6):
                self.queue.append(("offer_exchange", {"topics": ["chosen"]}))
                self.offer = "offer_exchange"
                self._settle("replaced")
            else:
                self.goal, self.goal_with = "offer_exchange", {}
        elif self.bargains:  # they asked for the difference, not to send it back
            self.goal, self.goal_with = "offer_refund", {}
        elif self.credit_first:
            self.goal, self.goal_with = "offer_credit", {}
        elif wanted == "refund" or rng.random() < (.65 if email else .4):
            self._settle("refunded")
        else:
            self.goal, self.goal_with = "offer_refund", {}

    def _size_said(self) -> bool:
        size = self.customer.slots.get("size_other")
        return size is None or any(re.search(rf"(?<![\w.]){re.escape(size)}(?![\w.])", text) for text in (*self.texts, *(t for _, t in self.turn)))

    def _inform(self, ask: bool = False) -> None:
        """Advice and deliveries: perhaps one question back, then the answer. Nothing is answered twice, and nothing stays open."""
        self.curious = False
        if (ask and not self.count.get("explain_policy") or self.path == "not_there" and "asked_around" not in self.known or self.topic == "advice" and not self._paired("answer")) and self._paired("ask_back") and self.replied != self._about():
            self.goal, self.goal_with = "ask_detail", {"say": "ask_back", "due": ("question", ("reply",))}
        elif self.topic == "delivery":
            if not self.seen:
                self.seen = True
                at = next((i for i, (act, _) in enumerate(self.queue) if act == "explain_policy" and "call" not in (self.policy or ())), len(self.queue))
                self.queue.insert(at, ("confirm", {"say": "seen"}))
            self.goal, self.goal_with = "advise", {"say": "do", "settles": "closed"}
        else:
            self.queue += [("explain_policy", {})] * (len(self.open) - 1)
            self.goal, self.goal_with = "advise", {"say": "answer", "settles": "closed"}

    def _paired(self, act: str) -> bool:
        """Does the bank have such a line of the agent's for this question or parcel?"""
        return any(self.agent.allows(l) for l in self.bank.pairs.get(("agent", act, self._about()), ()))

    def _about(self) -> str:
        return self.path or (self.open[0] if self.open else self.replied)

    def _gates(self) -> dict[str, float]:
        """Which steps of the case are open now, and how pressing."""
        b, topic, limit = self.b, self.topic, {"email": 1, "chat": 5, "phone": 5}[self.b.channel]
        if self.stage == "refused":
            gates = {"refused": 1.0}
            if not self.escalated:
                gates["escalated"] = 12.0 if self.manager else 1.0 if self.denial else 2.0
            if self.states.count("refused") > 2 and not self.escalated:
                gates.pop("refused")
            return gates
        if self.denial and (self.ask_order or not self.established):
            return {"info_asked": 1.0}  # no refusal before it is clear what for
        if self.denial:
            return {"refused": 1.0}  # the fact that decides is on the table, so the answer follows at once
        if self.facts.get("refund") == "late" and "dropoff" not in self.asked and not self.ask_order:
            return {"info_asked": 1.0}  # nobody can look for a box without the day
        gates = {}
        if self.curious and self.count.get("asked", 0) < limit + self.ask_order:
            gates["info_asked"] = 1.0
            if self.ask_order:
                gates["info_asked"] = 6.0
            elif topic in PAIRED:
                gates["info_asked"] = 8.0
        if gates and any(a["main"] for a in self.asides):
            gates["info_asked"] = 9.0  # they have not said yet what is wrong: ask
        if self.ask_order and not self.email and topic not in PAIRED:
            return {"info_asked": 1.0}  # which order it is comes before any decision
        if topic in FAULTS and not self.phone and not self.photo_sent and not self.photo_asked and (b.order.get("unit_price") or b.product["price"]) >= PHOTO_FROM:
            return {"photo_asked": 1.0} if not self.ask_order else {"info_asked": 1.0}
        if self.phone and b.photo and topic in FAULTS and not self.photo_asked:
            gates["photo_asked"] = 2.4
        if self.by_photo and not self.photo_sent and not self.photo_asked and not self.phone:
            return {k: v for k, v in gates.items() if k != "info_asked" or self.ask_order} | {"photo_asked": 5.0}
        if topic in PAIRED:
            gates["closed"] = 10.0
        elif topic == "refund_dispute":
            gates |= {"late": {"approved": 1.0, "escalated": 4.0}, "short": {"approved": 1.0, "refused": 2.0, "escalated": 2.0}, "credit": {"approved": 1.0}}[self.facts["refund"]]
        else:
            gates["approved" if b.refundable else "refused"] = 1.0 if b.refundable else 6.0
        return gates

    def _settle(self, form: str) -> None:
        """A yes. Whether the item is sent is decided elsewhere, so nobody may speak as if it, or the money, were on its way."""
        rng, q = self.rng, self.queue
        if self.case != "approved":
            self._case({"approved": 1.0})
        self.outcome, self.stage, self.form = "approved", "settled", "store_credit" if self.offer == "offer_credit" else form
        self.known["form"] = self.form
        credit = self.form == "store_credit"
        size = self.form == "replaced" and self.facts.get("swap") == "size" and "size_other" in self.agent.slots and self.b.order.get("size")
        q.append(("confirm", {"topics": ["outcome/exchange/size"] if size else [OUTCOME[self.form]]}))
        more: list[tuple[str, dict[str, Any]]] = []
        if self.bulky:
            more.append(("confirm", {"topics": ["policy/bulky", "outcome/label"]}))
        elif (self.email or rng.random() < .7) and not credit and not {"label", "pickup"} & self.asked:
            more.append(("confirm", {"topics": ["outcome/label"]}))
        if rng.random() < .35:
            more.append(("confirm", {"topics": ["outcome/send_by_bulky" if self.bulky else "outcome/send_by"]}))
        if self.left["tip"] and self.form == "refunded" and self.topic not in ("defect", "exchange", "clash", "regret"):
            more.append(("advise", {"topics": [f"{self.topic}/{self.sub}", self.topic], "may": True}))
        if self.email:
            q += [*more, ("close", {})]
        elif more and rng.random() < .3:
            q += more
        else:
            self.later = more  # one thing at a time

    def _answer_from_above(self) -> None:
        """After an escalation: the supervisor's word, or none yet."""
        self.escalating, self.fetched, q = False, True, self.queue
        if self.topic == "refund_dispute" and self.rng.random() < .75:
            self._case({"approved": 1.0})
            q.append(("confirm", {"topics": ["above"]}))
            q.append(("advise", {"topics": ["case/refund_dispute"]}))
            if self.email:
                q.append(("close", {}))
            self._case({"refunded": 1.0})
            self.outcome, self.stage = "refunded", "settled"
        elif self.facts.get("refund") != "late" and self.rng.random() < (.85 if self.denial else .68):
            self._case({"refused": 1.0})
            q.append(("refuse", {"topics": ["above"]}))
            self.outcome, self.stage = "refused", "refused"
            self.left["push_back"] = min(1, self.left["push_back"])
        else:
            self.outcome, self.stage = "escalated", "settled"
            q.append(("confirm", {"topics": ["outcome/escalated"]}))

    def _agent_options(self) -> dict[str, float]:
        said, o = self._acts(), {}
        upset = {"vent", "push_back"} & set(self.heard) or self.mood in ("annoyed", "angry")
        if self.left["empathise"] and self._last_said() not in ("ask_policy", "accept", "thank") and not set(said) - {"greet"} and self.problem and self.topic != "advice" and (self.queue or self.goal) \
                and not (self.queue and (self.queue[0][0] in ("greet", "close") or self.queue[0][1].get("topics") == ["back"])) and self.stage in ("talk", "refused") and (upset or not self.count.get("empathise")):
            o["empathise"] = 2.0 if upset else 1.2
        if self.queue:
            return o | {self.queue[0][0]: 3.0}
        if self.goal:
            if self.goal == "refuse" and self.left["explain"] and self.stage == "talk" and self.topic != "refund_dispute":
                o["explain_policy"] = 1.0
            return o | {self.goal: 3.0}
        return {}

    def _last_said(self) -> str:
        return self.heard[-1] if self.heard else ""

    # --- saying it ---

    def _perform(self, act: str) -> bool:
        """Find words for an act, add them to the message, and note what follows from it."""
        with_: dict[str, Any] = {}
        if self.speaker == "agent":
            if act == "close" and self.email and self._asks_for_notes():  # in the last letter there is no other moment
                self.queue.insert(0, ("confirm", {"topics": ["notes"], "due": ("notes", ())}))
                self.skipped = True
                return False
            if act == "close" and self.email and self.elsewhere:  # their own matter first, then the other one
                self.queue[:0] = [("advise", {"offer": o}) for o in self.elsewhere]
                self.elsewhere, self.skipped = [], True
                return False
            if self.queue and self.queue[0][0] == act:
                with_ = self.queue[0][1]
            elif self.goal == act:
                with_ = self.goal_with
            spoken = self._agent_says(act, with_)
        else:
            spoken = self._customer_says(act)
        if not spoken:
            if with_ and self.queue and self.queue[0][1] is with_ and (with_.get("may") or act in ("hold", "confirm", "greet", "explain_policy") and len(self.queue) + bool(self.goal) > 1):
                self.queue.pop(0)  # it can do without
                self.skipped = True
            return False
        text, line = self._unsaid(spoken[0]), spoken[1]
        self.turn.append((act, text))
        self.spoken += words(text)
        self.count[act] = self.count.get(act, 0) + 1
        if self.speaker == "agent":
            self._after_agent(act, with_, line)
        return True

    def _fits_picture(self, line: Line) -> bool:
        """What they say of a fault is what their picture shows, also in words that name no fault."""
        shown = self.customer.defect
        return not shown or line.defect is not None or line.topic not in ("defect", "not_as_described") or not any(says.search(line.text) and shown not in fits for says, fits in TELLS_OF)

    def _unsaid(self, text: str) -> str:
        """Without a first or last sentence that this speaker has used before, if anything is left. "I hear you. No." once is enough."""
        said, parts = self.said[self.speaker], re.split(r"(?<=[.!?]) ", text)
        if '"' not in text:
            if len(parts) > 1 and parts[0] in said and len(parts[0].split()) > 1:
                parts = parts[1:]
            elif len(parts) > 1 and parts[-1] in said and len(parts[-1].split()) > 1:
                parts = parts[:-1]
        said.update(parts)
        return " ".join(parts)

    def _sober(self, text: str) -> bool:
        """No word of a return that works out, as long as nobody has looked, or if it will not."""
        return not PROMISES.search(text) and not (self.denial == "customer_damage" and NOT_THEIR_FAULT.search(text))

    def _openings(self) -> set[str]:
        """How the sentences of this turn begin: "I know, I'm sorry. I know, and ..." is one "I know" too many."""
        return {opening(part) for _, text in self.turn for part in re.split(r"(?<=[.!?]) ", text)}

    def _pick(self, act: str, topics: Sequence[str], parts: Sequence[str] = ("core", "whole"), where: Any = None, thin: int = 4) -> Line | None:
        if self.speaker == "agent" and act in ("empathise", "refuse", "close") and self.turn:
            used, suits = self._openings(), where
            fresh = lambda l: opening(l.text) not in used and (suits is None or suits(l))
            if line := self._choose(act, topics, parts, fresh, thin):
                return line
        return self._choose(act, topics, parts, where, thin)

    def _choose(self, act: str, topics: Sequence[str], parts: Sequence[str], where: Any, thin: int) -> Line | None:
        if self.speaker == "agent" and act not in ("refuse", "escalate") and not str(topics[0]).startswith("side/") and (self.denial or self.stage == "talk" and self.ask_order and act != "explain_policy"):
            fits = where
            where = lambda l: self._sober(l.text) and (fits is None or fits(l))
        self.tried = topics
        if self.speaker == "agent" and act in ("empathise", "refuse", "close") and "push_back" not in self.heard:
            any_ = where
            where = lambda l: not ARGUED.search(l.text) and (any_ is None or any_(l))
        if self.speaker == "agent" and act == "confirm" and len(self.queue) > 1 and topics not in (["else"], ["notes"]):  # no question if they go on talking
            all_ = where
            where = lambda l: not l.text.endswith("?") and (all_ is None or all_(l))
        if self.speaker == "agent":
            others = where
            where = lambda l: self._takes_up(l.text) and not (self.mixed_up and FAULTY.search(l.text)) and (others is None or others(l))
        else:
            others, own_mind, late_reply = where, topic_changes(self.topic), sum(m.who == "agent" for m in self.messages) > 1
            sound = self.customer.defect in ("wrong_item", "size_off", "colour_off", "missing_part") and act in ("state_problem", "give_detail")  # then nothing is broken
            has_other = own_mind or self.topic == "late"
            claims = self.denial and self.topic not in FAULTS | {"price"} and act in ("state_problem", "give_detail", "give_circumstance", "vent")  # the page says what it is, so a no that passes over this would be wrong
            theirs = self.denial and self.topic == "gift"  # the present was with somebody else
            broken = self.first_problem is not None and self.topic == "defect" and bool(BROKE.search(self.first_problem.text) or any(FAULTY.search(x) for x in (*(m.text for m in self.messages), *(x for _, x in self.turn))))
            suits = lambda l: not (self.mixed_up and l.defect is None and (FAULTY.search(l.text) or TINKERED.search(l.text) or {"warranty", "broken_ship"} & set(l.asks or ()))) and not (claims and OUR_PAGE.search(l.text)) and not (theirs and WORE_IT.search(l.text)) and not (broken and l.defect == "wrong_item" and not self.mixed_up)
            where = lambda l: suits(l) and not (own_mind and NO_USE.search(l.text)) and not (has_other and "buy another" in l.text) and not (sound and l.defect is None and HARM.search(l.text)) and self._fits_picture(l) and not (late_reply and QUICKLY.search(l.text)) and (others is None or others(l))
        hour, base = self.now.hour, where
        now = "morning" if hour < 12 else "afternoon" if hour < 18 else "evening"
        where = lambda l: (not (m := DAYTIME.search(l.text)) or m[1].lower() == now) and (base is None or base(l))
        setting = self._set(self.customer if self.speaker == "customer" else self.agent)
        return self.bank.pick(self.rng, setting, self.speaker, act, topics, parts, where, thin)

    def _takes_up(self, text: str) -> bool:
        """Does it go with what the customer has just said? "No apology needed" needs an apology."""
        if GRACE.search(text) and self.count.get("vent", 0) + self.count.get("push_back", 0):
            return False
        return all(set(acts) & set(self.heard) or said and said.search(self.heard_text) for line, acts, said in REACTS if line.search(text))

    def _agent_says(self, act: str, with_: dict[str, Any]) -> tuple[str, Line] | None:
        rng, s, topic, sub = self.rng, self.agent, self.topic, self.sub
        topics, where, thin = with_.get("topics"), None, 3
        parts = ("core", "whole")
        if o := with_.get("offer"):
            s.slots |= {"thing": o.thing, "found": o.name, "found_price": o.price} | ({"found_detail": o.detail.rstrip(".")} if o.detail else {})
            s.facts["offer"] = "quote" if o.detail else "plain"
            topics, thin = ["side/shop"], 1
        if topics == ["check"]:
            return self._check()
        if with_.get("verdict"):
            return self._judge(*with_["verdict"])
        if say := with_.get("say") or (topic == "delivery" and act == "empathise" and "sorry") or (topic in PAIRED and act == "explain_policy" and ("answer" if topic == "advice" else "do")):
            return self._say_paired(say)
        if act == "greet" and not topics:
            topics = [topic, "any"] if topic in ("advice", "delivery", "exchange", "refund_dispute") and self.problem else ["any"]
            invites = not self.problem
            where = lambda l: (invites or not INVITES.search(l.text)) and (self.problem or not l.slots & {"item", "order_id"}) and (not self.ask_order or not l.slots & {"item", "order_id", "order_date"}) and (topic in RETURNS or not LISTING.search(l.text)) \
                and not (topic == "advice" and self.problem and re.search(r"\border\b(?! it)|did to you", l.text) and "before you order" not in l.text)
        elif act == "greet":
            where = lambda l: not (self.stage != "talk" and re.search(r"next step|where we are", l.text)) and not (with_.get("again") and re.search(r"back|reply|answer|message|received|[Tt]hanks", l.text)) and ("answer" in self.heard or not re.search(r"\bhelps|\banswer(?!s)", l.text))
        elif act == "ask_detail":
            topics = [f"{topic}/{sub}", topic, "any"] if topic != "exchange" else ["exchange"]
            fits = lambda l: l.asks and not set(l.asks) & self.asked and not any(KNOWN.get(a, a) in self.known for a in l.asks) and all(self._answerable(a) for a in l.asks)
            open_ = any(a["main"] for a in self.asides)
            where = lambda l: fits(l) and (not open_ or TELLING & set(l.asks))
            if with_.get("topics"):
                topics, where = with_["topics"], (lambda l: "size_other" not in l.slots) if topic in FAULTS else lambda l: "fault" not in l.text
            elif with_.get("where"):
                where = lambda l: l.asks == with_["where"]
        elif act == "ask_photo":
            topics = [f"{topic}/{sub}", topic, "any"]
        elif act == "ask_order":
            topics = [topic, "any"]
        elif act == "explain_policy" and self.policy and not topics and self.queue and self.queue[0][0] == act:
            intents = self.policy
            topics = [f"policy/{i}" if i == "refund_time" else "any" if i == "window" else "policy/bulky" if i in ("label", "box") and self.bulky else f"to/ask_policy/{i}" for i in intents]
            if "window" in intents:
                where = lambda l: "hirty" in l.text or "30" in l.text or l.topic != "any"
        elif act == "explain_policy":
            topics = topics or ([f"policy/{self.why}"] if self.goal == "refuse" else [topic, "any"])
        elif act == "refuse" and self.denial and self.stage == "refused" and topics:
            thin = 3
        elif act == "refuse" and topics and topics[0] == "policy/window":  # the date is part of the reason
            where, thin = lambda l: "{days}" in l.text or "{delivered}" in l.text, 1
        elif act == "refuse" and topic != "clash":
            where = lambda l: not DISLIKE.search(l.text)
        elif act in ("offer_refund", "offer_exchange", "offer_credit") and not topics:
            topics = [f"{topic}/{sub}", topic, "any"]
            if topic == "gift" and act == "offer_exchange":
                topics = ["any"]
            if self.bulky and act != "offer_credit" and rng.random() < .5:
                topics.insert(0, "policy/bulky")
        elif act == "empathise":
            if not topics and self.stage == "refused":
                topics = ["after_no"]
            elif not topics and self.heat and self.mood in ("annoyed", "angry"):  # they have let it show
                topics = ["upset/angry" if self.mood == "angry" else "upset"]
            topics = topics or [topic, "any" if topic in TROUBLE else "mild"]
            thin = 9
            refusing = not self.b.refundable
            where = lambda l: not (refusing and BLAME.search(l.text)) and not (self.phone and "note" in l.text)
        elif act == "close":
            if self.outcome in ("refused", "escalated"):
                topics = ["case/pending"] if topic == "refund_dispute" and self.outcome == "escalated" else [f"outcome/{self.outcome}", "any"]
                if self.denial and self.outcome == "refused":
                    topics = ["denied", "outcome/refused"] if rng.random() < .6 else ["outcome/refused", "denied"]
            elif topic in ("advice", "delivery"):
                topics = [topic, "any"]
            else:
                topics = ([OUTCOME[self.form]] if self.form else []) + ["any"]
            thin = 40 if self.outcome != "refused" else 3
            unhappy = self.outcome in ("refused", "escalated") or self.mood in ("annoyed", "angry")
            thanked = self.phone and self.greeted["agent"]
            where = lambda l: not (thanked and "for calling Hollis" in l.text) and not (unhappy and CHEERFUL.search(l.text)) and not (self.checked and "?" in l.text) and not (topic in PAIRED and ENDURED.search(l.text)) and not (self.unknown and HELPED.search(l.text)) and not LATER.search(l.text) and not (topic == "delivery" and self.path in ("damaged_box", "address_after") and "porch" in l.text)
        elif act == "advise" and with_.get("where"):
            where, thin = with_["where"], 1
        elif act == "hold" and not topics:
            topics = [topic, "any"]
            found = self.count.get("confirm") or self.count.get("hold") or not self.ask_order and self.count.get("ask_order")
            where = lambda l: not SMALL_TALK.search(l.text) and not ("still here" in l.text and not self.count.get("hold")) and not (found and TELLS_AGAIN.search(l.text)) and not (topic not in FAULTS | {"advice"} and READS_PAGE.search(l.text))
        elif act == "confirm" and topics == ["outcome/refund"] and topic != "refund_dispute":
            thin = 1
        elif act == "confirm" and topics and topics[-1] == "outcome/label" and "box" in self.asked:
            where = lambda l: not BOX.search(l.text)
        if act == "confirm" and str((topics or [""])[0]).startswith("outcome/send_by"):
            self.asked.add("send_by")
        habit = self._habit(act, topics)
        if habit:
            line = None
            text = habit
        else:
            if self.known.get("parcel") and act in ("empathise", "ask_photo", "offer_refund", "offer_exchange", "advise") and topics and topics[-1] in ("any", "defect") and self.stage != "refused":
                topics, thin = ["defect/sent", *topics], 1 if act != "empathise" else 9
            line = self._pick(act, topics or ["any"], parts, where, thin)
            if line is None:
                return None
            text = s.say(line)
            if line.part == "core" and "any" in (topics or ()) and line.detail < 3 and words(text) < 22:
                extra = rng.random()
                if extra < .10 and act != "greet" and (lead := self._pick(act, ["any"], ("lead",))) and not text.startswith(("Okay", "Alright")):
                    text = attach(s.say(lead), text)
                elif extra > .88 and act not in ("greet", "ask_photo", "close") and (tail := self._pick(act, ["any"], ("tail",))) and not (act == "ask_order" and ("number" not in text or "email" in text)) and not (tail.text.endswith("?") and text.endswith("?")) \
                        and ("guess" not in tail.text or re.search(r"\b(when|how (long|much|many))\b", text, re.IGNORECASE)):
                    text = attach(close_sentence(text), s.say(tail))
        if line is not None and line.slots & {"order_id", "item", "order_date"} and act != "ask_order":
            self.ask_order = False
        return text, line

    def _check(self) -> tuple[str, Line] | None:
        """Date and condition against the policy, aloud."""
        known, topic = self.known, self.topic
        waited_out = self.days_had > 30 >= self.late  # they wrote in time, and that counts, however long the answer took
        suits = lambda l: not (self.days_had > 20 and ONLY.search(l.text)) and not (waited_out and "{days}" in l.text)
        date = self._pick("confirm", ["check/date/wrote" if waited_out else "check/date"], ("core",), suits, 1 if waited_out else 4)
        state = {"defect": "sent" if "parcel" in known else "fault", "not_as_described": "wrong"}.get(topic) or ("" if "used" not in known else "tried" if topic.startswith("misfit") or topic == "exchange" else "unused")
        if topic == "defect" and "noticed" in known and state != "sent":
            state = known["noticed"]
        if state and not waited_out and self.rng.random() < .55 and (both := self._pick("confirm", [f"check/both/{state}"], ("whole",), suits, thin=1)):
            return self.agent.say(both), both
        if date is None:
            return None
        if not state:  # nobody has said, and nobody guesses
            return self.agent.say(date), date
        line = self._pick("confirm", [f"check/{state}"], ("core",), suits, thin=1)
        if line is None:
            return None
        first, second = self.agent.say(date), self.agent.say(line)
        return (attach(first, second) if first.endswith(",") else f"{close_sentence(first)} {upper_first(second)}"), line

    def _say_paired(self, act: str) -> tuple[str, Line] | None:
        """A line of advice.jsonl or delivery.jsonl: from the same pair or path, and an answer to what was asked."""
        s, me, open_ = self.agent if self.speaker == "agent" else self.customer, self.speaker, self.policy
        advice, asks, about = self.topic == "advice", open_ if self.speaker == "agent" else None, self._about()
        aside = s.facts.pop("reply", None) if advice and act == "answer" and self.replied != about else None  # that was about something else

        def fits(l: Line) -> bool:
            if "past the date, you're right" in l.text and not DATED.search(self.heard_text):
                return False
            if act == "ask_back" and CARRIER.search(l.text) and CARRIER.search(" ".join(self.texts)):  # they have called already
                return False
            return advice or act not in ("do", "seen") or (l.answers in asks if asks and act == "do" else l.answers is None)
        quote = lambda l: (self.agent.match(l) or {}).get("detail") if l.listing and self.speaker == "agent" else None
        if advice and act == "answer" and (told := next((want for what, want in TO_THE_POINT if what.search(self.questions.get(about, ""))), None)):
            of_pair = fits  # the question decides what may be read out, or the agent says that the page does not tell
            fits = lambda l: of_pair(l) and (not quote(l) or bool(told.search(quote(l))))
        new = lambda l: fits(l) and quote(l) not in self.quoted
        found, among = None, self.bank.pairs.get((me, act, about), ())
        replied = (lambda l: fits(l) and any(f == "reply" for f, _ in l.wants)) if "reply" in s.facts else None  # what they just said matters most
        for where in filter(None, (replied, new, fits)):
            if line := self.bank.pick(self.rng, self._set(s), me, act, [self.topic], where=where, thin=1, among=among):
                found = s.say(line), line
                self.quoted |= {quote(line)} - {None}
                break
        if not found and me == "agent" and act in ("answer", "do"):  # all is said, or there are no words: better once more, or an honest "I'll ask", than nothing
            before, s.used = s.used, set()
            line = self.bank.pick(self.rng, self._set(s), me, act, [self.topic], where=fits, thin=1, among=among) or advice and self._pick("advise", ["advice/open"], thin=1)
            s.used = before
            found = (s.say(line), line) if line else None
        if aside:
            s.facts["reply"] = aside
        if found and advice and act == "answer":
            self.open.pop(0)
            self.unknown = bool(UNKNOWN.search(found[0]))
        return found

    def _set(self, setting: Setting) -> Setting:
        setting.mood = self.mood
        if self.again:
            setting.used = set()
        setting.most = 2 if self.spoken > 420 or self.chat and self.speaker == "agent" and self.rng.random() < .8 else 3
        return setting

    def _habit(self, act: str, topics: Sequence[str] | None) -> str | None:
        if act not in ("greet", "close", "ask_order") or self.rng.random() > .25:
            return None
        if act == "greet" and topics and topics[0] == "reply":
            return None
        month, unhappy, found = self.agent.month, self.outcome in ("refused", "escalated"), []
        for h in self.b.agent.habits:
            text = h["text"]
            if h["act"] != act or text in self.habits or h.get("channels") and self.b.channel not in h["channels"] or h.get("months") and month not in h["months"]:
                continue
            if h.get("subcats") and self.sub not in h["subcats"] or h.get("topics") and not {self.topic, f"policy/{self.why}"} & set(h["topics"]):
                continue
            if plants(text) or "{" in text or act == "ask_order" and "number" not in text:
                continue
            if (self.denial or self.ask_order) and not self._sober(text) or self.topic in RETURNS and DONE.search(text):
                continue
            if HABIT_ODD.search(text) or self.topic not in RETURNS and "comes back" in text or "long one" in text and self.spoken < 90:
                continue
            if act == "greet" and (self.email and re.search(r"typing|speaking|line|dog|here,", text) or self.problem and INVITES.search(text)):
                continue
            if act == "close" and (unhappy or self.topic in ("delivery", "advice")) and CHEERFUL.search(text):
                continue
            found.append(text)
        if not found:
            return None
        text = self.rng.choice(found)
        self.habits.add(text)
        return text

    def _answerable(self, ask: str) -> bool:
        if ask not in ASKS[self.topic] or ask == "needed" and self.explained:
            return False
        first = self.first_problem.text if self.first_problem else ""
        if ask == "differs" and (self.explained or self.first_problem is not None and "/" in self.first_problem.topic or self.photo_sent and self.b.photo.shows == "defect"):
            return False  # the subcategory's own lines say it, and so does a picture
        if ask == "kind" and (self.photo_sent and self.b.photo.shows == "defect" or self.first_problem is not None and "/" in self.first_problem.topic):
            return False
        if ask == "part" and ("hard" not in self.customer.holds or NOT_SEEN.search(" ".join([m.text for m in self.messages if m.who == "customer"]))):
            return False
        if ask in ("reason", "kind") and self.topic == "regret" and REASONED.search(first) or ask == "went_by" and WENT_BY.search(" ".join(m.text for m in self.messages if m.who == "customer")) or ask == "needed" and MISSED.search(first):
            return False  # they have said it
        vague = self.topic == "defect" and not (self.photo_sent and self.b.photo.shows == "defect") and not self.explained and self.first_problem is not None and self.first_problem.topic == "defect" and self.first_problem.defect is None and "harm" not in self.facts
        if ask == "wrong" or vague and "wrong" not in self.asked:  # first of all, what is it?
            return ask == "wrong" and vague
        if ask == "amount" and self.first_problem and "{price}" in self.first_problem.text:
            return False  # they have said it
        if ask == "reason":
            return self.topic == "clash" or not self.explained and not (self.topic == "regret" and self.first_problem and words(self.first_problem.text) > 5) and not self.count.get("give_detail") and not (self.first_problem and "/" in self.first_problem.topic)
        fault = self.first_problem.defect if self.first_problem else None
        if ask == "part" and (fault in UNBROKEN or self.first_problem is None or words(self.first_problem.text) > 6 or fault is None and not HARM.search(self.first_problem.text)) or ask in ("every_time", "tried") and (fault not in (None, "dead", "leak", "loose_part") or fault is None and self.first_problem is not None and HARM.search(self.first_problem.text)):
            return False
        if ask in ("when", "box") and fault in NEVER_RIGHT or ask == "box" and fault == "crushed_box":  # it was wrong from the start, and the parcel has nothing to do with it
            return False
        if ask == "every_time" and "powered" not in self.customer.holds:
            return False
        if ask in ("where", "now", "use", "before", "every_time", "tried") and (self.b.product["category"] in QUICK or "hard" not in self.customer.holds or ask == "where" and self.facts.get("used") == "no"):
            return False
        return self.bank.has("customer", "answer", f"to/ask_detail/{ask}")

    def _establish(self) -> None:
        """The agent knows now which rule applies, and does not ask about it once more."""
        self.established, self.admits = True, False
        self.asked |= {"worn": {"used", "sealed"}, "hygiene": {"used", "sealed"}, "opened_food": {"used", "sealed"}, "customer_damage": {"part", "when", "box", "kind", "used", "sealed"},
                       "incomplete": {"sealed"}}.get(self.why, set())

    def _after_agent(self, act: str, with_: dict[str, Any], line: Line | None) -> None:
        if self.queue and self.queue[0][1] is with_ and self.queue[0][0] == act:
            self.queue.pop(0)
        elif self.goal == act:
            self.goal = None
        self.price_told = self.price_told or line is not None and line.topic == "to/ask_policy/price"
        self.asked |= {ask for said, asks in SAID for ask in asks if said.search(self.turn[-1][1])}  # nobody asks what they have just been told
        if act == "explain_policy" and not with_.get("topics"):
            if self.policy:
                self.policy = None
            else:
                self.left["explain"] = 0
        if act == "greet":
            self.greeted["agent"] = True
            if line is None or "agent" in line.slots or self.email:
                self.customer.slots["agent"] = self.b.agent.name
        elif act == "empathise":
            self.left["empathise"] -= 1
        elif act == "ask_detail" and line and line.asks == ("denial",):
            self._establish()
            self.due = ("question", line.asks)
            self.count["asked"] = self.count.get("asked", 0) + 1
        elif act == "ask_detail":
            asks = line.asks if line else ("reason",)
            self.asked |= set(asks) | (CONDITION if CONDITION & set(asks) else set())
            self.due = ("question", asks)
            self.count["asked"] = self.count.get("asked", 0) + 1
        elif act == "ask_order":
            self.ask_order, self.due = False, ("question", ("told",)) if line and line.slots & {"order_id", "order_date"} and "number" not in line.text else ("order", ())
            self.count["asked"] = self.count.get("asked", 0) + 1
        elif act == "ask_photo":
            self.photo_asked, self.due = True, ("photo", ())
        elif act.startswith("offer_") and with_.get("topics") == ["chosen"]:
            pass  # they have said what they want
        elif act.startswith("offer_"):
            self.offer, self.stage, self.offers, self.agrees = act, "offered", self.offers + 1, None
            self.due = ("offer", act)
        elif act == "refuse":
            self.stage, self.outcome = "refused", "refused"
        elif act == "escalate" and with_.get("settles"):
            self.escalated = True
        elif act == "escalate":
            self.escalated = self.escalating = self.waiting = True
        elif act == "close":
            self.closed = True
        if with_.get("say") == "answer" or self.topic == "advice" and act == "explain_policy":
            self.queue[:0] = self._verdicts() if not self.open else []
        if with_.get("again"):
            self.pending = with_["again"]
        if with_.get("due"):
            self.due = with_["due"]
            self.asked |= set(with_["due"][1])
        if with_.get("settles"):
            self.outcome, self.stage = with_["settles"], "settled"
            if self.outcome == "refunded":
                self._case({"refunded": 1.0})
            if self.email:
                self.queue.append(("close", {}))
        if act == "confirm" and line is not None and not self.due and line.text.rstrip().endswith("?") and self.stage == "talk":
            self.due = ("question", ("told",))  # "Is that right?"
        if self.goal and self.stage == "talk" and not self.email and not self.queue and act in ("confirm", "hold", "explain_policy", "empathise") \
                and (self.due or with_.get("topics") != ["back"] and self.rng.random() < (.75 if self.phone else .5)):
            self.pending, self.goal = self.case, None  # that is enough for one turn; the rest comes in the next
        feel = FEEL.get(act)
        if feel == "good" and act == "confirm" and not str(with_.get("topics", [""])[0]).startswith("outcome"):
            feel = None
        if feel:
            self.mood = MOOD.step(self.rng, self.mood, act=feel, temper=self.temper, tally=self.tally.get("mood"))

    def _customer_says(self, act: str) -> tuple[str, Line] | None:
        rng, s, topic, sub, due = self.rng, self.customer, self.topic, self.sub, self.due
        specific, last = f"{topic}/{sub}", self._last()
        refused = self.outcome in ("refused",) and self.stage == "refused"
        lead = ""
        if act == "give_detail" and due and self.chats:
            self.chats = False
            return self._tell(act)
        if act == "give_circumstance" or act == "give_detail" and not due and (aside := self._aside()) and aside[0]["kind"] is None:
            return self._tell(act)
        if act == "greet":
            if self.greeted["agent"] and self.email:
                line = self._pick(act, ["reply"], ("whole",))
            else:
                known = bool(self.b.order.get("order_id")) and topic != "advice"
                line = self._pick(act, ["any"], ("whole",), lambda l: not GREET_ODD.search(l.text) and not (topic == "advice" and "dreading" in l.text) and (topic in RETURNS or "too late" not in l.text) and (known or not re.search(r"order|purchase|bought", l.text)) and (topic in RETURNS or "return" not in l.text.lower()))
                if line and "order_id" in line.slots:
                    self.ask_order = False
            self.greeted["customer"] = True
        elif topic in PAIRED and act in ("state_problem", "ask_policy", "answer", "ack") and (act != "ack" or topic == "delivery" and self.seen) and (act != "answer" or due and due[1] == ("reply",)):
            return self._customer_paired(act)
        elif act == "state_problem":
            topics = [topic]
            if self.bank.has("customer", act, specific) and rng.random() < .8:
                topics = [specific, topic]
            line = None
            if s.defect and topic in ("defect", "not_as_described"):
                line = self._pick(act, [specific], where=lambda l: l.defect == s.defect, thin=1)
            line = line or self._pick(act, topics)
            if line is None:
                return None
            self.problem, self.first_problem, self.greeted["customer"] = True, line, True
            if line.defect == "crack":
                self.agent.holds.add("cracked")
            if m := re.search(r"\bmy (sister|brother|mom|dad|cousin|neighbor|aunt|uncle|friend|niece|nephew|husband|wife|mother|father)\b", line.text):
                s.slots["relative"] = m[1]
        elif act == "give_detail":
            story, admitted = self.first_problem is not None and "/" in self.first_problem.topic, False
            topics = [topic, "any"]
            fault = self.facts.get("fault")
            if story and topic in ("defect", "not_as_described"):
                topics = [specific, "any"]
            elif story and topic.startswith("misfit") or not story and topic == "advice":
                topics = [specific, topic, "any"] if story else [topic]
            elif story and topic in ("gift", "regret", "advice"):
                topics = ["any"] if topic != "advice" else ["advice"]
            if due:
                topics = [t for t in topics if t != "any"] or [topic]
            if self.admits and not due:
                topics, story, self.admits, admitted = ["denied/gift"] * (topic == "gift" and self.why in ("worn", "hygiene", "opened_food")) + [f"denied/{self.why}"], True, False, True
            where = (lambda l: not l.fault or l.fault == fault) if fault else (lambda l: not l.fault)
            if topic in PAIRED:  # nothing has come yet
                where = lambda l: not l.facts and not l.fault and not HELD.search(l.text)
            line = None
            if self.vouches and not due and not admitted and "used" not in self.known:
                self.vouches = False
                line = self._pick(act, ["any"], where=lambda l: ("used", "no") in l.facts)
            new = lambda l: where(l) and not (l.topic == "any" and l.facts and all(fact in self.known for fact, _ in l.facts))  # "unused. It hasn't been used"
            line = line or self._pick(act, topics, where=new, thin=1 if story else 3)
            self.left["give_detail"] -= 1
            if admitted and line:
                self._establish()
            self.explained = self.explained or line is not None and line.topic != "any" and (topic not in FAULTS or bool(line.defect) or "harm" in self.facts or topic == "not_as_described" and ("/" in line.topic or "off" in self.facts))
        elif act == "answer":
            line = self._answer(due)
        elif act == "send_photo":
            line = None
            if self.b.photo and self.b.photo.shows == "circumstance":
                shown = [k.id for k in load_circumstances().values() if k.photo == self.b.photo.subject]
                for which in ("/photo/subject", "/photo"):  # they say what is in the picture, if there are words for it
                    line = line or self._pick("give_circumstance", [k + which for k in shown], thin=1)
            elif self.b.photo and self.b.photo.shows == "defect" and self.first_problem and self.first_problem.defect == self.b.photo.subject and rng.random() < .7:  # the fault that they described
                line = self._pick(act, [f"shown/{self.b.photo.subject}"], ("whole",), thin=1)
            line = line or self._pick(act, ["to/ask_photo", "any"] if due else ["any"], thin=8)
            self._photo()
        elif act == "ask_policy":
            said_no = self.outcome in ("refused", "escalated")
            deadline = self.form and not self.bulky and "send_by" not in self.asked and rng.random() < .3
            line = self._pick(act, ["denied"] if self.denial and said_no and rng.random() < .85 else ["approved"] if deadline else [topic, "any"], where=lambda l: l.asks and not set(l.asks) & self.asked and (self.ask_order or "gift_number" not in l.asks) and not (self.outcome and set(l.asks) & {"window", "try", "opened", "how"})
                              and not ((self.want == "swap" or topic == "exchange") and set(l.asks) & {"method", "refund_time"}) and not (self.denial and (set(l.asks) & MISLEADING or "window" in l.asks and self.denial != "window"))
                              and ("refund_time" not in l.asks or self.offer != "offer_exchange" and (self.outcome in ("", "refunded") or self.form == "refunded")) and (said_no and set(l.asks) <= {"fine_print", "warranty", "appeal"} or not said_no and "fine_print" not in l.asks) and (topic in RETURNS or l.topic == topic))
            if line:
                self.policy = line.asks
                self.asked |= set(line.asks)
            self.left["ask_policy"] -= 1
        elif act == "vent":
            self.left["vent"] -= 1
            line = self._pick(act, ["denied"]) if self.denial and refused else self._pick(act, [topic, "any"] + (["again"] if topic in ("refund_dispute", "delivery") else []),
                              where=lambda l: "send" not in l.text and "project" not in l.text if topic == "delivery" else topic == "late" or topic in RETURNS and "delivery" not in l.text or not ODD_VENT.search(l.text), thin=30)
        elif act == "push_back":
            self.left["push_back"] -= 1
            if due and due[0] == "photo":
                line = self._pick(act, ["to/ask_photo"])
                self.receipt = ("hold", "nophoto")
            else:
                line = self._object() if self.denial else self._pick(act, ["to/refuse", topic] if self.count.get(act) else [topic, "to/refuse"], thin=8)
        elif act == "decline":
            line = self._pick(act, [f"to/{due[1]}"], thin=1)
        elif act == "accept":
            line = self._pick(act, [f"to/{due[1]}", "any"], thin=20)
        elif act == "ack":
            where = f"to/verdict/{self.judged}" if last == "advise" and self.judged and topic == "advice" else {"refuse": "to/refuse", "hold": "to/hold", "escalate": "to/hold", "explain_policy": "to/explain_policy", "empathise": "to/empathise"}.get(last)
            if where == "to/refuse" and self.denial and rng.random() < .6:
                where = "denied"
            no = where == "to/explain_policy" and self.denial and not self.left["explain"]  # they have just heard the rule that decides it
            line = self._pick(act, [where], where=lambda l: bool(l.wants)) if no else self._pick(act, [where] if where in ("denied", "to/refuse", "to/hold", "to/empathise") or self.judged and where else [where, "any"] if where else ["any"], where=lambda l: not l.wants, thin=12)
        elif act == "thank":
            helpless = self.unknown or self.judged in ("open", "clash") or refused or self.outcome == "escalated"  # nothing came of it
            line = self._pick(act, ["to/refuse"] if refused or self.outcome == "escalated" else ["to/advise", "any"] if last in ("advise", "explain_policy") and topic not in PAIRED else ["any"], where=lambda l: not (helpless and KIND_WORDS.search(l.text)), thin=12)
        elif act == "goodbye" and self.denial and refused and rng.random() < .75:
            line = self._pick(act, ["denied"], ("whole",))
        else:
            line = self._pick(act, ["any"], where=lambda l: not l.text.endswith(",") and not BYE_ODD.search(l.text)
                              and not (refused and CHEERFUL.search(l.text)) and (refused or self.mood == "angry" or not GRUFF.search(l.text)))
        if line is None:
            return None
        if due:
            self.just = due[0]
            self.due = None
        elif act != "give_detail":
            self.just = ""
        slots = s.slots
        if self.denial and line.topic.startswith(("denied/", "to/refuse")):
            s.slots = slots | {"days": str(self.days_had)}  # since it was delivered, whatever else the talk is about
        text = s.say(line)
        s.slots = slots
        self._heard(line)
        if act == "give_detail" and line.part == "core" and not line.starts and line.topic != "any" and rng.random() < .22 and (first := self._pick(act, ["any"], ("lead",), PLAIN_LEAD)):
            lead = s.say(first)
        return attach(lead, text) if lead else text, line

    def _heard(self, line: Line) -> None:
        """Remember what a customer's line has made known."""
        self.bank.heard[self.b.person.person_id].add(line.number)
        if line.defect == "wrong_item" or line.topic == "to/ask_detail/wrong" and "altogether" in line.text or line.act == "send_photo" and self.mixed_up:
            self.mixed_up, self.known["parcel"] = True, "mixed up"
        if line.asks and line.act in ("state_problem", "give_detail") and self.topic in RETURNS and self.stage == "talk":
            self.policy = line.asks  # a request in passing is a question too
            self.asked |= set(line.asks)
            self.bargains = self.bargains or "price" in line.asks
        if ("want", "swap") in line.facts:
            self.want = "swap"
        self.heat = self.heat or line.act in ("vent", "push_back") or bool(line.moods and not line.moods & {"calm", "relieved"} and "confused" not in line.moods)
        for fact, value in line.facts:
            self.facts.setdefault(fact, value)
            self.known[fact] = value

    def _customer_paired(self, act: str) -> tuple[str, Line] | None:
        """Advice and deliveries: the question or the report, a second question, a reply, and what they say to the outcome."""
        s, advice = self._set(self.customer), self.topic == "advice"
        say, where = {"state_problem": "ask" if advice else "tell", "ask_policy": "ask", "answer": "reply", "ack": "react"}[act], None
        if advice and act == "state_problem":
            where = lambda l: l.starts and self._has_answer(l)
        elif advice and act == "ask_policy":
            read_out = lambda x: x.listing and (self.agent.match(x) or {}).get("detail") in self.quoted  # the same line of the page twice
            where = lambda l: l.pair not in self.asked and any(self.agent.allows(x) and not read_out(x) for x in self.bank.pairs.get(("agent", "answer", l.pair or ""), ()))
        elif not advice:
            early = AFTERWARDS if self.stage != "settled" else frozenset()
            where = lambda l: act != "ask_policy" or bool(l.asks) and not set(l.asks) & (self.asked | early) and self._has_answer(l)
        if act == "ask_policy":
            self.left["ask_policy"] -= 1
        among, line = None if advice and say == "ask" else self.bank.pairs.get(("customer", say, self._about()), ()), None
        if advice and act == "ask_policy":
            line = self.bank.pick(self.rng, s, "customer", say, [self.topic], where=lambda l: not l.starts and where(l), thin=1)
        line = line or self.bank.pick(self.rng, s, "customer", say, [self.topic], where=where, thin=1, among=among)
        if line is None:
            return None
        if act == "state_problem":
            self.problem, self.first_problem, self.greeted["customer"] = True, line, True
        if advice and say == "ask":
            self.questions[line.pair or ""] = line.text
            self.open.append(line.pair or "")
            self.asked.add(line.pair or "")
        elif act == "ask_policy":
            self.policy = line.asks
            self.asked |= set(line.asks)
        if line.shows:
            self.turn_told.append((line.shows, "now"))
            self.asides = [a for a in self.asides if a["kind"] != line.shows]
            self.agent.told.add(line.shows)
        if act == "answer":
            self.due, self.just, self.replied = None, "question", self._about()
            for facts in (self.facts, self.known):
                facts.pop("reply", None)
        text = s.say(line)
        self._heard(line)
        return text, line

    def _has_answer(self, line: Line) -> bool:
        advice = self.topic == "advice"
        return any((advice or l.answers in line.asks) and self._could(l) for a in (("answer",) if advice else ("do",))
                   for l in self.bank.pairs.get(("agent", a, line.pair or line.path or ""), ()))

    def _could(self, line: Line) -> bool:
        """Can the agent say it, now or once the question back is answered?"""
        return self.agent.allows(line) or any(f == "reply" for f, _ in line.wants) and line.needs <= self.agent.holds and not line.bars & self.agent.holds

    def _object(self) -> Line | None:
        """What they say to a no: argue about the rule, plead, or ask for somebody else. Those who plead may come back to what is behind it."""
        rng, upset = self.rng, self.mood in ("annoyed", "angry")
        kinds = {f"denied/{self.why}": 3 if not self.count.get("push_back") else 1.2, "denied/plead": 1 if upset else 2, "denied/manager": 0 if self.escalated else .9 if upset else .4,
                 "to/refuse": .8 if self.why == "window" or not upset else .5}
        first = rng.choices(list(kinds), list(kinds.values()))[0]
        rest = [f"denied/{self.why}", "denied/plead"]
        line = self._pick("push_back", [first, *(k for k in rest if k != first)], ("whole",), lambda l: (self.why == "window" or "{days}" not in l.text)
                          and not (self.escalated and MANAGER.search(l.text)), 1)
        self.manager = bool(line and MANAGER.search(line.text))
        told = [k for k, how, _ in self.told if how == "now" and k in self.clashing]
        if told and not self.repeated and rng.random() < (.55 if first == "denied/plead" else .35):
            self.repeated = True
            self.asides.insert(0, {"kind": told[0], "how": "now", "main": False, "place": "open", "again": True})
        return line

    def _answer(self, due: tuple[str, Any] | None) -> Line | None:
        kind, asks = due or ("question", ("reason",))
        whole = ("whole",)
        chooses = bool(EITHER_OR.search(next((text for _, text in reversed(self.asked_last)), "")))  # "used, or like new?" is not answered with yes or no
        if kind == "order":
            self.receipt = ("hold", "found")
            return self._pick("answer", ["to/ask_order"], whole)
        if kind == "photo":
            if self.phone:
                self.photo_later = bool(self.b.photo)
                self.receipt = ("hold", "photolater" if self.photo_later else "nophoto")
                return self._pick("answer", ["photolater" if self.photo_later else "nophoto"], whole)
            self.receipt = ("hold", "nophoto")
            return self._pick("answer", ["nophoto"], whole)
        if kind == "notes":
            return self._pick("answer", ["to/notes"], whole)
        if kind == "else":
            return self._pick("answer", ["no_more"], whole)
        ask = asks[0]
        if ask in ("wish", "new_size"):
            return self._pick("answer", [f"to/ask_detail/{ask}"], whole, thin=1)
        if ask == "told":
            return self._pick("answer", ["to/yes"], whole)
        if ask == "wrong":
            self.explained = True
            whole_ = self.first_problem is None or not BROKE.search(self.first_problem.text)
            line = self._pick("state_problem", [f"defect/{self.sub}"], where=lambda l: whole_ or l.defect != "missing_part", thin=1)
            self.first_problem = line or self.first_problem
            return line or self._pick("answer", ["to/ask_detail/wrong"], whole)
        if ask == "differs" and (line := self._pick("state_problem", [f"not_as_described/{self.sub}"], where=lambda l: words(l.text) < 25, thin=1)):
            self.explained, self.first_problem = True, line
            return line
        if ask == "denial" and self.topic == "gift" and (line := self._pick("answer", ["denied/gift"], whole, lambda l: not (chooses and YES_NO.search(l.text)), 1)):
            return line
        if ask == "denial":
            return self._pick("answer", [f"denied/{self.why}"], whole, lambda l: not (chooses and YES_NO.search(l.text)), 1) or self._pick("answer", [f"denied/{self.why}"], whole)
        group = "misfit" if self.topic.startswith("misfit") else self.topic
        topics = [f"to/ask_detail/kind/{group}", "to/ask_detail/kind"] if ask == "kind" else [f"to/ask_detail/{ask}"]
        if ask == "reason":
            if self.topic == "clash":
                self.asked.add("suits")
                return self._pick("answer", ["to/ask_detail/suits"], whole, lambda l: not EITHER.search(l.text), 1)
            topics = ["to/ask_detail"]
        return self._pick("answer", topics, whole, lambda l: not (chooses and YES_NO.search(l.text)), 1) or self._pick("answer", topics, whole, thin=1) or self._pick("answer", ["to/ask_detail"], whole)

    def _photo(self) -> None:
        if self.photo_sent or not self.b.photo:
            return
        self.photo_sent = True
        self.turn_photos.append(self.b.photo.photo_id)
        self.turn_told += [(k, GONE) for k in self.by_photo]
        self.receipt = ("hold", "gotphoto")

    def _tell(self, act: str) -> tuple[str, Line] | None:
        """A circumstance, or a red herring told in just the same way."""
        rng, s, b = self.rng, self.customer, self.b
        found = self._aside()
        aside = found[0] if found and (found[0]["kind"] is None) == (act == "give_detail") else next(
            a for a in self.asides if (a["kind"] is None) == (act == "give_detail") and (a["main"] or a["place"] in ("asked", "side", "note")))
        self.asides.remove(aside)
        kind, how, lead = aside["kind"], aside["how"], ""
        answering, self.due = self.due, None
        if answering:
            self.just = answering[0]
        side, note = aside["place"] == "side", aside["place"] == "note"
        if kind is None:
            suits = (lambda l: l.link == aside["place"] and (note or bool(self._offers(l, None)))) if side or note else lambda l: l.link not in ASKED and self._bears(l)
            others = suits
            suits = lambda l: others(l) and (l.near == aside["near"] if aside.get("near") else self.topic != "advice" or l.near is None or side or note)
            line = self._pick(act, ["red_herring"], ("core", "whole"), suits)
            if line is None and answering:
                self.due = answering
                return self._customer_says("answer")
            if line is None:
                self.skipped = True  # nothing that fits: leave it unsaid
                return None
            if line.near:
                self.turn_told.append((line.near, "near_miss"))
                if self.topic == "advice" and not side and not note:
                    self.verdicts.append((line.near, "near_miss"))
        else:
            topic = kind + ("/ended" if how == "ended" else "")
            links = (aside["place"],) if side or note else ("reason",) if aside["main"] else ("matter", "reason") if kind in self.pleads else ("matter",)
            told = topic in {k for x in b.before or () for k in x.get("told") or ()}
            fits = (lambda l: not l.counted and l.detail < 3) if aside.get("again") else (lambda l: True)
            line = self._pick(act, [topic], ("core", "whole"), lambda l: l.link in links and fits(l) and (l.link not in ("matter", "reason") or aside["main"] or self._bears(l)) and (not side or bool(self._offers(l, None if how == "ended" else kind))), 1)
            if line is None and aside["main"]:
                line = self._pick(act, [topic], ("core", "whole"), lambda l: l.link not in (*ASKED, "aside") and (l.link != "matter" or self._bears(l)) and fits(l), 1)
                if line is None:
                    self._fail(act, (topic,))
            if line is None and answering:
                self.due = answering
                return self._customer_says("answer")
            if line is None:
                self.skipped = True  # nothing that fits this product: better unsaid
                return None
            if aside.get("again"):
                if again := self._pick("give_detail", ["denied/repeat"], ("lead",)):
                    lead = s.say(again)
            elif told and not line.starts and rng.random() < .4 and (again := self._pick("give_detail", ["repeat"], ("lead",))):
                lead = s.say(again)
            self.turn_told.append((kind, how))
            if aside["main"]:
                self.asked |= {"reason", "kind", "suits", "hoped"}
            if self.topic == "advice" and not side and not note:
                self.verdicts.append((kind, how))
            if (side or note) and how != "ended":
                self.agent.told.add(kind)
                self.customer.told.add(kind)
            elif not aside.get("again"):
                self.news = None if self.topic == "advice" else (kind, not aside["main"] and kind not in self.pleads)
                if how != "ended":
                    self.agent.told.add(kind)
                    self.customer.told.add(kind)
        if note:  # one answer is enough
            self.asides = [a for a in self.asides if a["place"] != "note"]
        if note and not (kind is None and not line.near and NOTHING.search(line.text)):
            self.receipt = ("hold", "noted")
        if side:
            self.elsewhere.append(rng.choice(self._offers(line, None if kind is None or how == "ended" else kind)))
        if self.topic == "delivery" and not side and not note and REQUEST.search(line.text):  # said for the driver, so the agent sees to it, whatever it is worth
            self.receipt, self.news = ("hold", "passed_on"), None
        text = s.say(line)
        self._heard(line)
        if answering and answering[0] == "question" and "used" in answering[1] and not dict(line.facts).get("used"):  # that was no answer yet
            self.due = answering
        links = not note and not answering and not lead and not line.starts and not LINKED.search(line.text)
        if side:
            if (self.email or answering or rng.random() < .55) and (first := self._pick("give_detail", ["side/yes" if answering else "side"], ("lead",))):
                lead = s.say(first)
        elif links and rng.random() < BRIDGE and (first := self._pick("give_detail", ["bridge"], ("lead",))):  # the same words and odds for a fact, one that has ended, somebody else's and small talk
            lead = s.say(first)
        if lead:  # a name at the start keeps its capital
            text = attach(lead, text)[:-len(text)] + text if line.text.startswith("{") else attach(lead, text)
        if line.detail < 3 and rng.random() < .04 and links and not line.text.endswith("?") and (tail := self._pick("give_detail", ["any"], ("tail",), lambda l: not EXPLAINS.search(l.text))):
            text = attach(text if tail.text[0].islower() else close_sentence(text), s.say(tail))
        return text, line

    # --- turning acts into messages ---

    def _flush(self) -> None:
        if not self.turn:
            return
        rng, customer = self.rng, self.speaker == "customer"
        parts = [text for _, text in self.turn]
        self.texts += parts
        if customer:
            self.heard_text = " ".join(parts)
            self.wished = self.wished or any((WISHED_BACK if self.topic in FAULTS and act in ("state_problem", "give_detail") else WISH).search(part) for act, part in self.turn)
        acts, groups = [act for act, _ in self.turn], [list(range(len(parts)))]
        if self.chat and len(parts) > 1 and rng.random() < (.75 if customer else .5):
            groups = [[i] for i in groups[0]]
        photo_at = next((i for i, act in enumerate(acts) if act == "send_photo"), len(parts) - 1)
        for n, group in enumerate(groups):
            text = self._email(group) if self.email else self._spoken([parts[i] for i in group])
            self._tick(text, n > 0)
            photos = self.turn_photos if photo_at in group else []
            self.messages.append(Message(self.clock, self.speaker, text, list(photos), "+".join(acts[i] for i in group), self.mood))
            for kind, how, i in self._places(acts):
                if i in group:
                    self.told.append((kind, how, len(self.messages) - 1))
        self.turn, self.turn_told, self.turn_photos = [], [], []

    def _places(self, acts: list[str]) -> list[tuple[str, str, int]]:
        """At which part of the turn each circumstance came up."""
        words_at = [i for i, act in enumerate(acts) if act in ("give_circumstance", "give_detail")]
        placed = []
        for kind, how in self.turn_told:
            if how == GONE:
                at = acts.index("send_photo")
            else:
                wanted = "give_detail" if how == "near_miss" else "give_circumstance"
                at = next((i for i in words_at if acts[i] == wanted and (i, wanted) not in [(x[2], wanted) for x in placed]), words_at[-1] if words_at else 0)
            placed.append((kind, how, at))
        return placed

    def _tick(self, text: str, same: bool) -> None:
        """Move the clock: seconds in a chat, as long as it takes to speak on the phone, hours or days by mail."""
        rng, n = self.rng, words(text)
        if not self.messages:
            return
        if self.phone:
            step = timedelta(seconds=.6 + words(self.messages[-1].text) / 2.6 + rng.random() * 2)
            if self.fetched and self.speaker == "agent":  # nobody finds a supervisor in five seconds
                step += timedelta(seconds=rng.uniform(60, 150))
                self.fetched = False
            elif self.last[-1:] == ["hold"] and self.speaker == "agent" and self.paused:
                step += timedelta(seconds=rng.uniform(20, 60))
            elif self.speaker == "agent" and self.topic == "refund_dispute" and self.stage == "settled" and not self.closed or self.speaker == "customer" and re.search(r"it's open|opened it|open now", text):
                step += timedelta(seconds=rng.uniform(25, 80))  # somebody looks, or cuts the tape
        elif self.chat:
            step = timedelta(seconds=(2 if same else rng.uniform(4, 35)) + n * rng.uniform(.7, 1.8))
            if self.fetched and self.speaker == "agent":
                step += timedelta(seconds=rng.uniform(60, 150))
                self.fetched = False
        else:
            step = self.now - self.clock
        self.clock += step

    def _spoken(self, parts: list[str]) -> str:
        rng = self.rng
        if self.speaker == "agent":
            text = " ".join(upper_first(close_sentence(p)) if self.phone or self.b.agent.style in ("formal", "scripted", "expert") else p for p in _closed(parts))
            return hear(text, rng, .25 * self.home_noise, self.b.agent.style in ("formal", "scripted")) if self.phone else text
        if self.phone:
            return hear(_capitals(" ".join(upper_first(close_sentence(p)) for p in parts)), rng, self.home_noise, self.b.person.voice == "formal")
        return mistype(self._typed(parts), rng, self.b.person.typing, self.b.person.person_id)

    def _typed(self, parts: list[str]) -> str:
        if self.casual:
            return " ".join(_closed(parts))
        done = [_capitals(upper_first(close_sentence(p))) for p in parts]
        if self.chat and self.b.person.voice != "formal" and done[-1].endswith(".") and self.b.person.typing > .15:
            done[-1] = done[-1][:-1]
        return " ".join(done)

    def _email(self, group: list[int]) -> str:
        rng, customer, top = self.rng, self.speaker == "customer", []
        turn = [self.turn[i] for i in group]
        head = [text for act, text in turn if act == "greet"]
        body = [text for act, text in turn if act != "greet"]
        blocks: list[list[str]] = [[]]
        for text in body:
            if blocks[-1] and (rng.random() < .45 or sum(map(words, blocks[-1])) > 45):
                blocks.append([])
            blocks[-1].append(text)
        join = self._typed if customer else lambda ps: " ".join(upper_first(close_sentence(p)) for p in ps)
        noisy = (lambda t: mistype(t, rng, self.b.person.typing, self.b.person.person_id)) if customer else (lambda t: t)
        if head:
            top.append(head[0] if head[0].endswith((",", ":", "!")) else upper_first(close_sentence(head[0])) if not self.casual or not customer else head[0])
        paragraphs = top + [noisy(join(block)) for block in blocks if block]
        name = self.b.person.name if customer else self.b.agent.name
        if not customer:
            paragraphs.append(f"{name}\nHollis & Finch")
        else:
            thanked, long = "thank" in " ".join(body[-1:]).lower(), sum(map(words, body)) > 60
            sign = self._pick("goodbye", ["any"], ("whole",), lambda l: (l.text.endswith(",") or "{name}" in l.text and words(l.text) <= 6) and not (thanked and "hank" in l.text)
                              and (long or not re.search(r"long email|reading all|novel", l.text)))
            if sign and (self.b.person.voice not in ("terse", "blunt") or rng.random() < .4):
                text = self.customer.say(sign)
                paragraphs.append(text if name in text else f"{text}\n{name}")
            elif rng.random() < .8:
                paragraphs.append(name)
        text = "\n\n".join(paragraphs)
        if customer and not self.messages:
            subject = self._subject()
            text = f"Subject: {subject}\n\n{text}"
            self.wished = self.wished or bool(WISH.search(subject))
            self.texts.append(text)
        elif customer and self.home_quotes and (before := next((m for m in reversed(self.messages) if m.who == "agent"), None)):
            quoted = " ".join(line for line in before.text.split("\n")[:-2] if line)
            cut = quoted.split()
            text += f"\n\n{self.b.agent.name} wrote on {before.at:%B} {before.at.day}:\n> {' '.join(cut[:28])}" + (" ..." if len(cut) > 28 else "")
        return text

    def _subject(self) -> str:
        topic = self.topic
        topics = [f"subject/{topic}"] + (["subject/misfit"] if topic.startswith("misfit") else []) + (["subject/return"] if topic in RETURNS - {"exchange"} else [])
        if self.turn_photos and self.rng.random() < .3:
            topics.insert(0, "subject/photo")
        line = self._pick("greet", topics + ([] if topic == "advice" else ["subject"]), ("whole",), lambda l: not SUBJECT_ODD.search(l.text)
                          and not (self.late < 27 and re.search(r"too late|window", l.text)) and not ("receipt" in l.text and (not self.ask_order or self.facts.get("gift") == "giver")) and not (self.ask_order and "order_id" in l.slots), thin=9)
        if line is None:
            self._fail("subject", topics)
        return self.customer.say(line)

    def _after_call(self) -> None:
        """A picture promised on the phone comes by mail, or never."""
        if not (self.phone and self.b.photo and not self.photo_sent and (self.by_photo or self.photo_later and self.rng.random() < .7)):
            return
        self.speaker = "customer"
        s = self.customer
        s.channel = "email"
        line = self._pick("send_photo", ["aftercall"], ("whole",), thin=1)
        if line is None:
            self._fail("send_photo", ("aftercall",))
        self._photo()
        self.clock += timedelta(minutes=self.rng.uniform(6, 400))
        text = f"{upper_first(s.say(line))}\n\n{self.b.person.name}"
        self.messages.append(Message(self.clock, "customer", text, self.turn_photos, "send_photo", self.mood))
        self.told += [(kind, how, len(self.messages) - 1) for kind, how in self.turn_told]

    # --- how it ended ---

    def _finish(self) -> Talk:
        outcome = self.outcome or "closed"
        if self.states[-1] != "closed":
            if outcome != self.states[-1] and outcome in CASE_ROWS:
                self.states.append(outcome)
            if outcome != "escalated":
                self.states.append("closed")
        base = {"approved": .73, "refunded": .72, "closed": .66, "escalated": .34, "refused": .22}[outcome]
        base += {"calm": .05, "confused": -.05, "annoyed": -.16, "angry": -.3, "relieved": .16}[self.mood]
        if self.denial:  # a kind no hurts less
            base += .07 + .06 * self.count.get("advise", 0) + {"warm": .08, "scripted": -.04, "brisk": -.04}.get(self.b.agent.style, 0)
        base += .1 * (self.b.agent.patience - .5) + .05 * self.count.get("empathise", 0) - .03 * self.count.get("push_back", 0) - .004 * len(self.messages)
        return Talk(self.messages, outcome, self.states, self._reason(), min(1.0, max(0.0, base + self.rng.gauss(0, .08))), self.told)

    def _reason(self) -> str:
        rng, topic, b = self.rng, self.topic, self.b
        if topic == "exchange":
            topic = b.true_cause
        if topic not in REASON and topic != "clash":
            return "no_reason_given"
        spoken = [k for k, how, _ in self.told if how == "now" and k in self.clashing]
        if topic == "clash" and spoken:
            odds = load_circumstances()[spoken[0]].reason_codes
            return rng.choices(list(odds), list(odds.values()))[0]
        if topic == "clash":
            return rng.choices(("changed_mind", "no_reason_given", "not_as_described"), (50, 44, 6))[0]
        if rng.random() < b.agent.accuracy:
            return REASON[topic]
        return rng.choices(("changed_mind", "no_reason_given", "not_as_described", "defective"), (45, 35, 12, 8))[0]


# --- noise ---------------------------------------------------------------------------------------------------------------------------
# Both kinds touch only the fixed lists of harmless words below. A number, a size, a product or a circumstance is never changed, and how much
# noise there is depends on the person and the channel, never on what the message says.

TYPOS = {"the": "teh", "that": "taht", "and": "adn", "with": "wiht", "just": "jsut", "because": "becuase", "really": "realy", "received": "recieved",
         "definitely": "definately", "until": "untill", "which": "wich", "should": "shoud", "tomorrow": "tommorow", "already": "alredy", "something": "somthing",
         "probably": "probly", "believe": "beleive", "their": "thier", "before": "befor", "separate": "seperate", "again": "agian"}
SWAPPED = {"their": "there", "there": "their", "your": "you're", "you're": "your", "too": "to", "then": "than", "than": "then", "its": "it's", "definitely": "defiantly", "were": "where",
           "quite": "quiet", "from": "form", "lose": "loose", "whole": "hole", "through": "threw", "of": "off", "we're": "were"}  # what a phone's correction does
SAFE = frozenset(re.findall(  # words that can lose or gain a letter without anybody missing anything
    r"\w+", "that this with just because really about would could should thought there their they them what when where which while after before until again already always something everything anything probably"
    " please thanks thank want wanted need needed looks looked look seems seemed think figured tried trying said says tell told send sent sending back come came comes going gone great good right still"
    " maybe other another people know from have been were some much more very than then into only even also here every little problem happened happens really actually pretty waiting working started"
    " returned return refund order ordered exchange package picture photo website somebody nobody together through around since though either else keep kept make made being doing having called"))
KEYBOARD = {"a": "s", "e": "r", "i": "o", "o": "i", "t": "r", "n": "m", "r": "t", "s": "a", "h": "j", "l": "k", "u": "y", "d": "f", "g": "h", "c": "v", "m": "n", "w": "e", "y": "t", "b": "v", "p": "o", "k": "l"}
SMALL = {"the", "a", "to", "it", "is", "I", "of", "for"}  # words that hurried people leave out
SLIPS = ("known", "drop", "double", "swap", "neighbour", "missing", "corrected")
REPEATED = {"I", "it", "the", "a", "and", "so", "we", "my", "you", "that", "is", "but", "to", "in"}
LOST = {"just", "really", "actually", "maybe", "probably", "honestly", "well", "okay"}
_START = re.compile(r"(I|I'm|I've|It|It's|The|That|This|My|We|You|They|There|What|How|Is|Can|Do|When|If|But)\b")
_WORD = re.compile(r"[A-Za-z']+")
_STUMBLES = re.compile(r"(^|[.?!,] )\||\| [A-Za-z]{6,}")  # at the start of a sentence, or on the way to a long word


def mistype(text: str, rng: Random, typing: float, hand: str = "") -> str:
    """Slips of the keyboard. `hand` is whose: everybody has their own two or three kinds. Careful writers make none."""
    rate = .15 * typing ** 2
    if rate < .006:
        return text
    own = Random(hand)
    habits = own.sample(SLIPS, 3)
    apostrophes = own.random() < .5

    def slip(m: re.Match[str]) -> str:
        word = m[0]
        if "'" in word and word not in ("we're", "you're", "I'll", "we'll", "it's", "she'll", "he'll"):
            return word.replace("'", "") if rng.random() < (.55 * typing if apostrophes else rate) else word
        if rng.random() >= rate:
            return word
        return _slip(word, rng.choice(habits), rng)
    out = _WORD.sub(slip, text)
    if rng.random() < rate:
        out = re.sub(r"(?<=[a-z])([.,]) (?=[a-z])", r"\1", out, count=1)
    return re.sub(r" (?=[,.!?])", "", re.sub(r"(?<=\S)  +", " ", out)).strip()


def _slip(word: str, kind: str, rng: Random) -> str:
    if kind == "known":
        return TYPOS.get(word, word)
    if kind == "corrected":
        return SWAPPED.get(word, word)
    if kind == "missing":
        return "" if word in SMALL and rng.random() < .5 else word
    if word not in SAFE or len(word) < 4:
        return word
    at = rng.randrange(1, len(word) - 1)
    if kind == "drop":
        return word[:at] + word[at + 1:]
    if kind == "double":
        return word[:at] + word[at] + word[at:]
    if kind == "swap":
        return word[:at] + word[at + 1] + word[at] + word[at + 2:]
    return word[:at] + KEYBOARD.get(word[at], word[at]) + word[at + 1:]


def hear(text: str, rng: Random, noise: float, proper: bool = False) -> str:
    """What the automatic transcript makes of it. Those who speak `proper` do not begin with "Yeah, so"."""
    def slip(m: re.Match[str]) -> str:
        word, x = m[0], rng.random()
        if word in REPEATED and x > 1 - .07 * noise and _STUMBLES.search(text[:m.start()] + "|" + text[m.end():]):
            return f"{word}, {word[0].lower() + word[1:] if word != 'I' else word}"
        if word in LOST and .4 < x < .4 + .05 * noise:
            return rng.choice(("[inaudible]", "[inaudible]", "[crosstalk]", ""))
        if word in SAFE and len(word) > 3 and .6 < x < .6 + .012 * noise:
            return f"{word[:rng.randint(1, 3)]}-- {word}"
        return word
    text = re.sub(r"  +", " ", re.sub(r" ([.,?!])", r"\1", _WORD.sub(slip, text))).strip()
    if rng.random() < .2 * noise and _START.match(text) and len(text) > 25:
        text = f"{rng.choice(('Uh', 'Um', 'So', 'Well', 'Um, so') if proper else ('Uh', 'Um', 'So', 'Yeah', 'Well', 'Yeah, so', 'I mean', 'Right, so', 'Okay, so'))}, {lower_first(text)}"
    pauses = [m.start() for m in re.finditer(r", (?!uh|um|I mean)", text) if text[:m.start()].count('"') % 2 == 0]  # nobody stumbles in the middle of a quote
    if pauses and rng.random() < .25 * noise:
        at = rng.choice(pauses)
        text = f"{text[:at]}, {rng.choice(('uh', 'um', 'you know', 'like'))}{text[at:]}"
    if rng.random() < .12 * noise:  # it misses where a sentence ends
        text = re.sub(r"(?<=[a-z])\. ([A-Z])(?=[a-z' ])", lambda m: " " + (m[1] if m[1] == "I" else m[1].lower()), text, count=1)
    return text


def _capitals(text: str) -> str:
    return _AFTER_STOP.sub(lambda m: m[0].upper(), text)


_AFTER_STOP = re.compile(r"(?<=[a-z][.?!] )[a-z]")


def opening(text: str) -> str:
    """The first two words, without punctuation."""
    return " ".join(re.findall(r"[\w']+", text.lower())[:2])


def _closed(parts: Sequence[str]) -> list[str]:
    """In loose typing only the last sentence goes without its full stop."""
    return [p if i == len(parts) - 1 or ended(p) or p.endswith(",") else p + "." for i, p in enumerate(parts)]


# --- who and what a line takes for granted -------------------------------------------------------------------------------------------

def _short(sub: str) -> str:
    return sub.split(" & ")[0].lower() if sub not in ("Tops & T-Shirts", "TV & Streaming") else {"Tops & T-Shirts": "tops", "TV & Streaming": "TV"}[sub]


def _product_facts(product: Mapping[str, Any], name: str) -> set[str]:
    sub, title, facts = product["subcategory"], product["title"], {"pl" if is_plural(name) else "sg"}
    if sub in POWERED and not re.search(r"\b(case|cable|stand|mount|filter|bag|mug|sleeve|cover)s?\b", title, re.IGNORECASE) or _CORD.search(title):
        facts.add("powered")
    if _SHOES.search(title) or sub in ("Shoes", "Kids' Shoes"):
        facts |= {"shoes", "wearable", "pair"}
    elif _BOTTOM.search(title):
        facts |= {"bottom", "clothes", "wearable", "soft", "pair"}
    elif _CLOTH.search(title):
        facts |= {"top", "clothes", "wearable", "soft"}
    elif (product.get("attributes") or {}).get("sizes") or sub in ("Jewelry & Watches", "Wearables"):
        facts.add("wearable")
    if re.search(r"\b(gloves|socks|earrings|earbuds|headphones|mittens)\b", title, re.IGNORECASE):
        facts.add("pair")
    if sub in HARD and "soft" not in facts:
        facts.add("hard")
    if sub in SOFT:
        facts.add("soft")
    return facts


def _person_facts(p: Any, day: Any) -> set[str]:
    """What is true of this person on this day. Unknown counts as untrue."""
    age = (day - p.born).days / 365.25
    facts = {"woman" if str(p.gender).startswith(("w", "f")) else "man" if str(p.gender).startswith("m") else ""}
    facts |= {name for name, true in (("older", age >= 62), ("younger", age < 35), ("young", age < 30), ("age_30_50", 30 <= age < 51)) if true}
    work = (p.states or {}).get("work") or []
    at = (day.year - 2021) * 12 + day.month - 1
    now = work[min(max(at, 0), len(work) - 1)] if work else ""
    facts |= {"full_time": {"works", "employed"}, "part_time": {"works", "employed"}, "student": {"student"}, "retired": {"retired"}}.get(now, set())
    for h in p.household:
        if str(h.get("from") or "") > str(day) or h.get("until") and str(h["until"]) <= str(day):
            continue
        born = h.get("born")
        old = (day - _date(born)).days / 365.25 if born else None
        relation = h.get("relation")
        if relation in ("child", "grandchild") and old is not None:
            facts |= {"kids"} if 0 <= old < 16 else {"grown_children"} if old > 21 else set()
        elif relation in ("partner", "spouse"):
            facts.add("partner")
        elif relation == "parent":
            facts.add("parent_at_home")
    if (p.demography.get("tenure") or "") in ("own", "owner", "owned"):
        facts.add("owner")
    if "house" in str(p.demography.get("home_type") or p.demography.get("home") or ""):
        facts.add("house")
    return facts - {""}


def _date(value: Any) -> Any:
    return value if hasattr(value, "year") else datetime.fromisoformat(str(value)).date()
