"""The records that the parts of the generator hand to each other. Everything here is hidden from the shop unless
`docs/spec.md` lists it under `store/`. Dates are ISO strings in files and `date`/`datetime` in memory."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime
from typing import Any

CATEGORIES = ("Baby & Kids", "Beauty & Health", "Books & Hobbies", "Clothing & Shoes", "Electronics", "Garden, DIY & Car",
              "Grocery & Household", "Home & Kitchen", "Pets", "Sports & Outdoors")
REASON_CODES = ("too_small", "too_large", "defective", "not_as_described", "changed_mind", "arrived_late", "no_reason_given")
CHANNELS = ("email", "chat", "phone")
MOODS = ("calm", "confused", "annoyed", "angry", "relieved")
RELATIONSHIP = ("trying", "regular", "loyal", "wary", "annoyed", "lapsed", "gone")
CUSTOMER_ACTS = ("greet", "state_problem", "give_detail", "give_circumstance", "send_photo", "answer", "ack", "ask_policy", "push_back",
                 "accept", "decline", "thank", "vent", "goodbye")
AGENT_ACTS = ("greet", "empathise", "ask_detail", "ask_photo", "ask_order", "explain_policy", "offer_refund", "offer_exchange",
              "offer_credit", "advise", "refuse", "hold", "escalate", "confirm", "close")
VOICES = ("plain", "terse", "chatty", "formal", "blunt", "anxious", "warm", "second_language")
AGENT_STYLES = ("warm", "brisk", "scripted", "expert", "weary", "formal")
CAUSES = ("misfit_small", "misfit_large", "defect", "not_as_described", "regret", "price", "late", "gift", "spare", "clash")
# Conversations that are not about sending something back.
OTHER_TOPICS = ("refund_dispute", "advice", "delivery", "exchange")
DENIALS = ("window", "worn", "hygiene", "opened_food", "final_sale", "customer_damage", "incomplete")
CASE_STATES = ("opened", "info_asked", "photo_asked", "approved", "refused", "escalated", "replaced", "refunded", "closed")


@dataclass
class Circumstance:
    """One person's instance of a kind in source/circumstances.jsonl."""

    kind: str
    since: date
    until: date | None = None  # None: still true at the end of the clock
    known_from: date | None = None  # when the person became aware of it, usually through a bad buy


@dataclass
class LifeEvent:
    when: date
    event: str
    note: str = ""


@dataclass
class Person:
    person_id: str
    name: str  # first name, invented; appears only where a customer signs or gives it
    gender: str
    born: date
    demography: dict[str, Any]  # from the census cell: region, home_type, tenure, income, education, language, ...
    household: list[dict[str, Any]]  # {"relation", "born", "from", "until"}
    pets: list[dict[str, Any]]  # {"kind", "size", "from", "until"}
    traits: dict[str, float]  # 0-1: return_habit impulsive thrift status brand_loyal novelty indecisive bulk burst patience openness
    orders_per_year: float
    interests: list[tuple[date, dict[str, float]]]  # weights from each date on
    sizes: dict[str, Any]
    life: list[LifeEvent]
    states: dict[str, list[str]]  # life chain -> its state for each month from 2021-01 to 2026-12
    circumstances: list[Circumstance]
    voice: str
    detail: float  # 0 terse to 1 tells everything
    typing: float  # 0 clean to 1 full of slips
    channel_taste: dict[str, float]
    account_opened: date
    backstory: str = ""


@dataclass
class ServiceAgent:
    agent_id: str
    name: str
    backstory: str
    style: str
    patience: float
    strictness: float
    listening: float  # how often they pick up and repeat a circumstance
    accuracy: float  # how often the reason they tick is the right one
    channels: list[str]
    hired: date
    left: date | None = None
    habits: list[dict[str, Any]] = field(default_factory=list)  # own phrases: {"act", "text", optional topics subcats channels months}


@dataclass
class Scene:
    """What a photo shows. `photos` renders it; only the image reaches the store."""

    photo_id: str
    sku: str
    subcategory: str
    colour: str
    shows: str  # "defect" | "circumstance" | "fine" | "useless"
    subject: str  # defect kind, or the circumstance's `photo` value, or ""
    seed: int
    quality: float  # 0 dark and blurred to 1 clean
    params: dict[str, Any] = field(default_factory=dict)


@dataclass
class Brief:
    """What the shopping simulation asks the dialogue engine to turn into a conversation."""

    conversation_id: str
    person: Person
    agent: ServiceAgent
    channel: str
    started_at: datetime
    topic: str  # one of CAUSES or OTHER_TOPICS
    true_cause: str  # may differ from the topic: people do not always say
    product: dict[str, Any]  # store record
    order: dict[str, Any]  # order_id, line_id, ordered_at, size, qty, unit_price
    tells: list[tuple[str, str]]  # (circumstance kind, "now" | "ended" | "photo"): must come up. "photo": only the picture shows it
    mood: str
    refundable: bool  # inside the window and allowed by policy
    denial: str | None  # why the policy says no, one of DENIALS; None when refundable
    photo: Scene | None
    seed: str
    gift: str | None = None  # whom it was bought for: "sister", "nephew". The customer is always the buyer
    before: list[dict[str, Any]] = field(default_factory=list)  # earlier contacts, oldest first: topic, at, channel, sku, order_id, agent, told
    delivery: dict[str, Any] | None = None  # for topic "delivery": path, days_late, photo ("own", "other" or None: the driver's photo of the door)
    compares: dict[str, Any] | None = None  # advice: the other product they cannot choose between
    condition: str | None = None  # returns and exchanges: unused, tried, opened, used or damaged
    remark: str | None = None  # advice: a kind that is not true of the customer. If they speak of somebody else's circumstance, it is this; the product fits it


@dataclass
class Message:
    at: datetime
    who: str  # "customer" | "agent"
    text: str
    photos: list[str]
    act: str  # hidden
    mood: str  # hidden, the customer's


@dataclass
class Talk:
    messages: list[Message]
    outcome: str  # a CASE_STATES value
    states: list[str]  # path of the case chain, hidden
    reason_code: str  # what the agent ticked
    satisfaction: float  # 0-1, hidden; moves the relationship chain
    told: list[tuple[str, str, int]]  # (kind, how, message index): hidden record of what really came up
