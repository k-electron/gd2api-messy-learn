"""The phrase bank: loading, picking a line, filling its slots, and joining the parts. `talk.py` decides what is said, this file how it reads."""

from __future__ import annotations

import json
import re
from collections.abc import Callable, Collection, Iterable, Sequence
from dataclasses import dataclass, field
from itertools import accumulate
from pathlib import Path
from random import Random
from typing import Any

BANK = Path("data/source/bank")
SLOT = re.compile(r"\{(\w+)\}")
PARTS = ("lead", "core", "tail", "whole")
KEYS = {"who", "act", "topic", "part", "detail", "voices", "channels", "moods", "text",  # every line
        "if", "assumes", "about_item", "starts", "number", "near", "months",  # customer
        "fits", "defect", "fault", "when",  # problems.jsonl
        "kind",  # agent: only when the customer has told this circumstance
        "facets"}  # a fact that the line fixes: a later line must not say otherwise


class BankError(LookupError):
    pass


# --- what a line takes for granted ------------------------------------------------------------------------------------
# (topic pattern, fact, value, text pattern). The first value of a fact that matches counts. Customers' lines set a fact, agents' lines need it.

_FACTS = [(re.compile(topic), fact, value, re.compile(text, re.IGNORECASE)) for topic, fact, value, text in (
    (r".", "used", "no", r"never (used|opened)|\bunused|\bunopened|not used|haven't (touched|used)|hasn't been (opened|used)|\bsealed\b|(not|never|haven't|hasn't) opened|did not use it"
                         r"|tags are still on|haven't even broken the seal|put it right back|still closed|never cooked in it|as good as new|only opened the box|still in the box"),
    (r".", "used", "yes", r"used once|\bused it\b|I've used|lasted|stopped working after|ordinary use|stopped day|couple of times|wore (it|them)"),
    (r"defect|any|to/", "noticed", "first", r"day one|from the start|right out of the box|first (day|use|time)|before I even|(came|arrived) (damaged|broken|defective)"
                                            r"|with a (crack|flaw|defect)|on arrival|pre-broken|opened the package|the whole time|from the beginning"),
    (r"defect|any|to/", "noticed", "later", r"after about a week|\{days\} days|worked fine at first|acting up|day \{days\}|worse every day|first it was"),
    (r".", "box", "no", r"box is gone|threw out the box|breaks? down a box|no box"),
    (r".", "box", "yes", r"still have (the|all the) (box|packaging)|kept the (receipt and the )?box|back in the box|(?<!no longer )have the original packaging|in its original packaging|good I've been about this box|silica packets|have the box|still in the box|in the box by"),
    (r"defect", "outside", "bad", r"\b(box|package|parcel|packaging)\b[^.]*\b(dent|crush|squash|split|wreck|boot print|open|torn|ripped|wet|stood on)|dent in one corner"
                             r"|bottom of the truck"),
    (r"defect", "outside", "fine", r"(box|package|packaging) (was|is|looked|showed) (just |perfectly )?(fine|good|okay|gorgeous|no damage|perfect)|I think the box was okay"),
    (r"^delivery", "asked_around", "yes", r"neighbor|front desk|side door"),
    (r"^(regret|defect|any|misfit|not_as|price|gift|late|to/)", "came", "lately", r"by Saturday it was back|just (came|arrived)|\bit came (today|yesterday)|this week"),
    (r"^denied/(again/)?incomplete", "gap", "packaging", r"packaging|cardboard|recycling|keep all that"),
    (r"^denied/(again/)?incomplete", "gap", "part", r"\b(part|parts|piece|bit|bag|thing)\b"),
    (r"^gift", "gift", "receiver", r"(gave|given) (me|to me)|from my friend|got it as a gift|not the one who paid|use for it, bless|returning it|already been unwrapped"),
    (r"^gift", "gift", "giver", r"for my|\bI (bought|got|gave|brought|should have|wrapped)|my \{relative\}|he's|she's|\bhe\b|\bshe\b|purchased as a gift|present"),
    (r"^delivery", "parcel", "address", r"change the address|change of address"),
    (r"^delivery", "parcel", "hold", r"will be away"),
    (r"^delivery", "parcel", "partial", r"two boxes"),
    (r"^delivery", "parcel", "exception", r"exception"),
    (r"^delivery", "parcel", "delivered", r"(say|says|said|show|marked)[^.]*delivered|at my door|left out front|delivery picture|photo they took|somebody else's|mailboxes"
                                          r"|didn't see it|scan is not|sign for a package"),
    (r"^delivery", "parcel", "moving", r"tracking|waiting|where|supposed to be here|map|road trip|on its way|still coming|not arrive|label created|out for delivery|last scan"
                                       r"|not here|truck|attempted|seen more|never moves|crawling|whole week around|turn up"),
    (r"^refund_dispute", "refund", "credit", r"store credit"),
    (r"^refund_dispute", "refund", "short", r"less than|short|took shipping|does not match|cut the refund|wrong amount|other amount|one amount|separately|deduction"
                                            r"|take money off|figure|outstanding balance|refund is wrong|amount is"),
    (r"^refund_dispute", "refund", "late", r"haven't seen|nothing|no refund|still|every morning|hide and seek|lost|did not come|didn't put|waiting|isn't there|not on there"
                                           r"|where|would take|not all set|different date|under review|have my money|take a month|few more days|this long|found me|not received"
                                           r"|money hasn't|never went through|clock for|own money|see it land|pick one"),
    (r"^exchange", "swap", "size", r"\{size_other\}|other size|\{size\}"),
    (r"^exchange", "swap", "colour", r"other color|different color"),
    (r"^exchange", "swap", "other", r"one that works|the right one"),
    (r"^advice$", "about", "sale", r"go on sale"),
    (r"^advice$", "about", "same", r"you sold last year"),
    (r"^advice$", "about", "worth", r"any good|worth \{price\}|miracle"),
    (r"^advice$", "about", "more", r"a bit more about|page tells me nothing|a question first"),
    (r"^advice$", "choice", "two", r"between (two|these|the two)|\bboth\b|either one|middle one|cheaper one|simpler one|smaller of"),
    (r"^price", "cheaper", "else", r"other store|three stores|three other|buy it elsewhere|another store"),
    (r"^price", "cheaper", "here", r"your own|on sale|now listed|you lowered|your site|website|same page|\bsale\b|dropped|sale starts"),
)]
_FEATURES = [(need, re.compile(text, re.IGNORECASE)) for need, text in (
    # Generic lines that only make sense for some goods. Problem lines carry their own `if`.
    ("powered", r"\bplug|stopped working|unplug|outlet|off and on|turn(s|ed)? (it )?on\b|from off|charging|\bbattery|firmware|sparks|serial number|only acts up|error code|out of the box\. I'm sorry it"),
    ("clothes", r"shoulders|\bwaist|tags off|tags on\b|the tags|through the wash|washed or worn|no face needed|the cut's|hot wash|garment|unworn|\bpetite\b|the label inside"),
    ("hard", r"measure twice|measure the spot|old one lasted|most durable|bells and whistles|held together with|durability"),
    ("cracked", r"cracked when"),
    ("shoes", r"\bsocks\b|\bshoes?\b|your foot|your toes"),
    ("hard", r"(all the|every|any) parts?\b|\bscrews?\b|\bbolts?\b|model number"),
    ("shoes", r"across the toe|living room, fine"),
    ("wearable", r"signs of wear|(been|clearly|or) worn\b|\bworn (or|items|a bit|pair)|It's worn|Worn or|have been outside|size tag|size label|the tag\b|with it on"),
)]
AGENT_NEVER = re.compile(  # lines that claim what this shop cannot know, or that no answer fits
    r"last four|size in between|What came back wasn't|have a signature|has a signature|was sent to the card you paid|went out in full|pending charge"
    r"|condition\. I'm sorry|this version|gray button|take a wide|your trip|I have \{city\}|as \{city\}|part you put in parentheses|you were looking forward"
    r"|that's a good question|Glad that helps|creasing across|I can see they've|tell by where it is|down to two|first while the first|the big one|For a first one|skip the standard questions|sorry this took a couple|two or three you like|for what you're describing", re.IGNORECASE)


PLANTS = [(kind, re.compile(text, re.IGNORECASE)) for kind, text in (
    # Words of an agent that would put a circumstance into the record. Such a line needs that the customer has just told that very thing.
    ("wide_feet", r"\b(extra[- ])?wide (feet|foot|width|fit)|\bwider (fit|width)"), ("narrow_feet", r"\bnarrow(er)? (feet|foot|width|fit)|heels? (slip|lift)"),
    ("tall", r"\b(you're|being|for) (so |very )?tall\b|long arms"), ("petite", r"\bpetite\b|you're short\b"), ("between_sizes", r"between (two )?sizes"),
    ("small_hands", r"small(er)? hands"), ("big_head", r"(big|large)(ger|r)? head"), ("fragrance_sensitive", r"fragrance|perfume|scent"),
    ("wool_itch", r"\bwool\b|\bitch|your skin"), ("nickel_allergy", r"nickel"), ("latex_allergy", r"latex"), ("sleeps_hot", r"sleep(s|ing)? (hot|warm)|night sweats"),
    ("noise_sensitive", r"too loud|loud noise|sensitive to (noise|sound)"), ("gluten_free", r"gluten|celiac"), ("no_caffeine", r"caffeine|decaf"),
    ("low_sugar", r"\bsugar\b|diabet"), ("vegan", r"vegan|animal products"), ("induction_hob", r"induction|cooktop|your stove"), ("narrow_stairs", r"\bstairs|staircase|doorway"),
    ("small_apartment", r"small(er)? (apartment|place|room)|studio apartment"), ("tiny_counter", r"counter space|under your cabinets|little counter"),
    ("no_drilling", r"\bdrill|landlord|\brenting\b"), ("no_outdoor_space", r"\b(balcony|yard|patio)\b"), ("old_wiring", r"wiring|neutral wire|breaker|two-prong"),
    ("weak_wifi", r"(weak|bad|slow|spotty) (wi-?fi|internet)"), ("iphone_home", r"iphone"), ("android_home", r"android"), ("old_tv", r"old(er)? tv|your tv is"),
    ("no_apps", r"without an app|don't (want|use) apps"), ("mouthing_toddler", r"toddler|chok(e|ing)|in (his|her|their) mouth"), ("sleeping_baby", r"\bbaby\b|\bnap(s|ping)?\b"),
    ("heavy_chewer", r"chewer|(he|she|your dog) chews"), ("big_dog", r"(big|large) dog"), ("picky_cat", r"(picky|fussy) cat|your cat"),
    ("helps_parent", r"your (mother|father|mom|dad|parents?)\b"), ("low_vision", r"eyesight|large print|your eyes|low vision"), ("back_injury", r"your back\b|bad back"),
    ("wrist_injury", r"\bwrist"), ("hates_assembly", r"(hate|don't like|not up for).*(assembl|putting)"), ("hates_synthetics", r"polyester|synthetic"),
    ("no_plastic_food", r"plastic"), ("partner_vetoes", r"your (partner|husband|wife|spouse)"), ("orders_to_compare", r"(order|bought) (two|both).*(compare|keep)"),
    ("one_event", r"wedding|one (night|evening|event)|just for the (event|party)"),
)]


def plants(text: str) -> frozenset[str]:
    """The circumstances that a text of the agent's would bring up."""
    return frozenset(kind for kind, pattern in PLANTS if pattern.search(text))


def _facts(line: dict[str, Any]) -> dict[str, str]:
    found = dict(line.get("facets") or {})
    if line.get("fault"):
        found["fault"] = line["fault"]
    if line["topic"] not in ("red_herring", "subject") and line["act"] not in ("accept", "decline", "ask_policy", "give_circumstance", "explain_policy", "ask_detail"):
        about = line["topic"].removeprefix("subject/")
        for topic, fact, value, text in _FACTS:
            if fact not in found and topic.search(about) and text.search(line["text"]):
                found[fact] = value
    if line["who"] == "agent" and line["act"] == "advise" and line["topic"] == "advice":
        found.setdefault("about", "which")
    return found


# --- which question a line asks ----------------------------------------------------------------------------------------

_QUESTIONS = {act: [(name, re.compile(text, re.IGNORECASE)) for name, text in table] for act, table in {
    "ask_detail": (
        ("told", r"\{told\}"),
        ("kind", r"doesn't work, doesn't fit|broken, wrong|just not for you\?|whether it's broken"),
        ("reason", r"what's wrong|what is wrong|what happened(?! with the)|(tell me|need|know|know) a (little|bit) more|a bit more\b|the issue|short version|reason for (your|the) return"
                   r"|what's it doing|didn't work for you|the whole thing if|the difficulty|describe the problem|fill me in|the main issue|then what|happened then|reason to put"
                   r"|little more (information )?about what went"),
        ("used", r"been used|used yet|using it yet|it been used|what condition|current condition|is unused"),
        ("when", r"first notice|did you notice|ever work|like that when|on arrival|when you opened it, or|first time you used|noticed the problem"),
        ("where", r"it set up|are you using it\b|do you use it|how and where|how or where|intended to use|what's around it|doing with it when"),
        ("tried", r"already tried|have you tried"),
        ("who", r"for you or|who's it for"),
        ("hoped", r"hoping it'd|hoped it would"),
        ("before", r"before this one"),
        ("tight", r"where's it tight|just in one spot|which part is too"),
        ("usual", r"usually wear|normally wear|wear in most"),
        ("snug", r"is it snug"),
        ("how_big", r"how much too big|next one down"),
        ("big_where", r"big all over|length or the width that"),
        ("every_time", r"every time, or"),
        ("box", r"box look"),
        ("part", r"which part is damaged"),
        ("differs", r"what did the listing|color, the size, or the material|part of the description"),
        ("went_by", r"go by the photo"),
        ("sealed", r"still sealed"),
        ("cheaper_where", r"cheaper with us"),
        ("price_now", r"price you're seeing"),
        ("arrived", r"finally show up"),
        ("needed", r"particular date"),
        ("still_want", r"still want it"),
        ("gift_role", r"the one who bought it"),
        ("gift_receipt", r"gift receipt"),
        ("which", r"are you keeping"),
        ("amount", r"how much did you get"),
        ("dropoff", r"dropped it off"),
        ("pending", r"pending charges"),
        ("use", r"use it for, mostly"),
        ("now", r"what do you have now"),
        ("neighbors", r"with the neighbors"),
        ("delivery_photo", r"delivery photo"),
        ("instead", r"like in its place|another size, or"),
        ("colour", r"same color"),
        ("suits", r"doesn't suit your place"),
    ),
    "ask_policy": (
        ("box", r"original box|need the box|deal with the box|breaks down a box"),
        ("two_boxes", r"two returns"),
        ("restocking", r"restocking"),
        ("shipping", r"pays shipping$|pay for the return ship|free return|at my expense|pay for the package|return is free|cost me to send"),
        ("refund_time", r"how long does the refund|refund ordinarily|how long's that take|for the money"),
        ("method", r"store credit\?"),
        ("store", r"to a store"),
        ("label", r"drop it off somewhere|print (a|something)|without going to the post"),
        ("lost", r"gets lost on the way"),
        ("judged_used", r"decide it was used"),
        ("opened", r"opened the box|opened items|been opened|after I've tried"),
        ("papers", r"what papers"),
        ("pickup", r"miss the pickup"),
        ("appeal", r"\bfinal\b|appeal|last word|no no|the same answer|do I write to|else I could write"),
        ("fine_print", r"where exactly|where (does|do|was|would|is|these|this|I can|it says|that)|(?<!t )written|which page|one of the emails"),
        ("how", r"my options|how returns work|right way to do|how y'all do|policy on something|break any rules|normal words|actual rule"),
        ("send_by", r"how long do I (have|get) to (get it in|send)|send it by|label good for|deadline on the label|label (run|remain)|date must the package|which day I must"),
        ("window", r"how many days|how long do I have(?! to (get it in|send))|return window|inside the window|too late|thirty days|time limit|window start|yes or no, can I send"),
        ("gift_quiet", r"being told"),
        ("gift_number", r"order number to return a gift|not know the order number|no receipt"),
        ("gift_money", r"who gets the money"),
        ("price", r"price adjust|lower price or not|price match|price reduction"),
        ("rebuy", r"buy it again"),
        ("late", r"shipping cost back|promise worth|compensation"),
        ("warranty", r"warranty|guarantee"),
        ("broken_ship", r"came broken"),
        ("can_swap", r"instead of returning"),
        ("swap_first", r"send mine back first"),
        ("swap_stock", r"hold a \{|sold out"),
        ("parcel_lost", r"counts as lost"),
        ("parcel_duty", r"who's responsible"),
        ("parcel_later", r"turn up later"),
        ("refund_slow", r"take this long"),
        ("deduction", r"take money off|deduction"),
        ("try", r"don't like it, can I|if it's wrong for me|after I've tried"),
    ),
}.items()}


def questions(act: str, text: str) -> tuple[str, ...]:
    """What a question wants to know, by the names that answers use in `to/ask_detail/<name>`. Empty: nobody has an answer, so it is not asked."""
    return tuple(name for name, pattern in _QUESTIONS.get(act, ()) if pattern.search(text))


# --- lines and picking -------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Line:
    number: int
    who: str
    act: str
    topic: str
    part: str
    detail: int
    voices: frozenset[str] | None
    channels: frozenset[str] | None
    moods: frozenset[str] | None
    text: str
    slots: frozenset[str]
    kinds: frozenset[str] | None  # agent: only when the customer has told one of these
    needs: frozenset[str]  # all of them must hold for the person, the product or the talk so far
    facts: tuple[tuple[str, str], ...]
    months: frozenset[int] | None
    near: str | None
    fits: tuple[str, ...] | None
    defect: str | None
    fault: str | None  # lines of the same fault belong together
    asks: tuple[str, ...]
    opening: str  # its first two words, to keep neighbours from starting alike
    starts: bool
    awkward: bool  # reads badly when the item is a plural
    counted: bool  # names a number, so it can be told only once


@dataclass
class Setting:
    """What a line must fit. One per conversation; the engine keeps it up to date."""

    voice: str
    channel: str
    mood: str
    detail: float  # 1 to 3
    slots: dict[str, str]
    holds: set[str]
    month: int
    circumstances: frozenset[str]  # kinds this person has or ever had
    title: str = ""
    plural: bool = False
    defect: str | None = None
    told: set[str] = field(default_factory=set)  # circumstances that came up in words so far, and hold now
    facts: dict[str, str] = field(default_factory=dict)
    used: set[int] = field(default_factory=set)
    openings: list[str] = field(default_factory=list)
    heard: Collection[int] = ()
    most: int = 3

    def allows(self, line: Line) -> bool:
        if line.number in self.used or line.detail > self.most or not line.slots <= self.slots.keys() or not line.needs <= self.holds:
            return False
        if line.channels and self.channel not in line.channels or line.months and self.month not in line.months:
            return False
        if line.near and line.near in self.circumstances or line.defect and self.defect and line.defect != self.defect:
            return False
        if line.fits and not any(word in self.title for word in line.fits):
            return False
        if line.who == "agent":
            if line.kinds is not None and not line.kinds & self.told:
                return False
            return all(self.facts.get(fact) == value for fact, value in line.facts)
        return all(self.facts.get(fact, value) == value for fact, value in line.facts)

    def weight(self, line: Line) -> tuple[float, bool]:
        voiced, moody = not line.voices or self.voice in line.voices, not line.moods or self.mood in line.moods
        w = (1.0, 0.35, 0.05)[min(2, round(abs(line.detail - self.detail)))]
        if line.voices:
            w *= 2.5 if voiced else 0.2
        if line.moods:
            w *= 1.6 if moody else 0.1
        if line.number in self.heard:
            w *= 0.03
        if line.opening in self.openings:
            w *= 0.08
        if self.plural and line.awkward:
            w *= 0.1
        return w, voiced and moody

    def say(self, line: Line) -> str:
        """Fill the line and remember it."""
        self.used.add(line.number)
        self.openings.append(line.opening)
        if line.who == "customer":
            for fact, value in line.facts:
                self.facts.setdefault(fact, value)
        return fill(line.text, self.slots)


def _names(value: Sequence[str] | None) -> frozenset[str] | None:
    return frozenset(value) if value else None


def opening(text: str) -> str:
    return " ".join(re.findall(r"[a-z'{}]+", text.lower())[:2])


_AWKWARD = re.compile(r"\b(a|an|this|that|another|one) \{(item|subcat)\}|\{item\}.*\b(it|it's|its)\b", re.IGNORECASE)
_ADJECTIVE = re.compile(r"\b(a|an|another) ([a-z]+ )+?\{(item|subcat)\}", re.IGNORECASE)  # "a decent {item}" cannot be put in the plural
_NUMBER = re.compile(r"\d|\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|dozen|twenty|thirty|forty|fifty|sixty|seventy|hundred|twice|once)\b", re.IGNORECASE)


def _line(number: int, raw: dict[str, Any]) -> Line:
    if unknown := raw.keys() - KEYS:
        raise BankError(f"unknown keys {sorted(unknown)} in {raw}")
    if raw.get("part") not in PARTS or raw.get("who") not in ("customer", "agent") or not str(raw.get("text", "")).strip():
        raise BankError(f"bad line: {raw}")
    text, who, act = raw["text"].strip(), raw["who"], raw["act"]
    needs = {*raw.get("if", ()), *raw.get("assumes", ())}
    if raw.get("about_item"):
        needs.add(f"clash:{raw['topic']}")
    if raw.get("number"):
        needs.add(raw["number"])
    if raw.get("when"):
        needs.add(raw["when"])
    if raw["topic"] in ("any", "advice") or raw["topic"].startswith(("policy/", "outcome/")) or who == "agent" and "/" not in raw["topic"]:
        needs |= {need for need, pattern in _FEATURES if pattern.search(text)}
    if _ADJECTIVE.search(text):
        needs.add("sg")
    if act == "give_circumstance" and who == "customer" and "leather" in text and raw["topic"] == "hates_synthetics":
        needs.add("not:vegan")
    kinds = None
    if who == "agent" and act != "give_circumstance":
        kind = raw.get("kind")
        kinds = frozenset([kind] if isinstance(kind, str) else kind) if kind else plants(text) or None
    return Line(number, who, act, raw["topic"], raw["part"], int(raw.get("detail") or 2), _names(raw.get("voices")), _names(raw.get("channels")),
                _names(raw.get("moods")), text, frozenset(SLOT.findall(text)), kinds, frozenset(needs), tuple(_facts(raw).items()),
                frozenset(raw["months"]) if raw.get("months") else None, raw.get("near"), tuple(raw["fits"]) if raw.get("fits") else None,
                raw.get("defect"), raw.get("fault"), ("denial",) if act == "ask_detail" and raw["topic"].startswith("denied/") else questions(act, text), opening(text), bool(raw.get("starts")), bool(_AWKWARD.search(text)), bool(_NUMBER.search(text)))


class Bank:
    """All lines by who, act, topic and part. `heard` remembers which lines each customer has met, and `kept` which line tells which
    circumstance, so make one customer's conversations in order of time and with the same bank."""

    def __init__(self, lines: Iterable[dict[str, Any]]) -> None:
        self.lines: list[Line] = []
        self.index: dict[tuple[str, str, str, str], list[Line]] = {}
        self.heard: dict[str, set[int]] = {}
        self.kept: dict[tuple[str, str], int] = {}
        for raw in lines:
            line = _line(len(self.lines), raw)
            self.lines.append(line)
            if line.who == "agent" and (AGENT_NEVER.search(line.text) or line.act == "ask_detail" and line.part == "core" and not line.asks):
                continue
            self.index.setdefault((line.who, line.act, line.topic, line.part), []).append(line)
        self.topics = {(who, act, topic) for who, act, topic, _ in self.index}

    @classmethod
    def load(cls, directory: Path | str = BANK) -> Bank:
        files = sorted(Path(directory).glob("*.jsonl"))
        if not files:
            raise BankError(f"no phrase bank in {directory}")
        return cls(json.loads(row) for file in files for row in file.read_text(encoding="utf-8").splitlines() if row.strip())

    def defects(self, product: dict[str, Any], cause: str = "defect") -> list[str]:
        """Which kinds of defect the customers can put into words for this product (`Scene.subject` when a photo shows a defect)."""
        title, lines = product["title"].lower(), self.index.get(("customer", "state_problem", f"{cause}/{product['subcategory']}", "core"), ())
        return sorted({line.defect for line in lines if line.defect and (not line.fits or any(word in title for word in line.fits))})

    def has(self, who: str, act: str, topic: str) -> bool:
        return (who, act, topic) in self.topics

    def pick(self, rng: Random, setting: Setting, who: str, act: str, topics: Sequence[str], parts: Sequence[str] = ("core", "whole"),
             where: Callable[[Line], bool] | None = None, thin: int = 4) -> Line | None:
        """The most specific topic wins; a topic with fewer than `thin` fitting lines is mixed with the next one. First voice and mood must
        fit, then others are let in. What cannot be bent: channel, slots, facts, and that a line is used once in a conversation."""
        found: list[tuple[Line, float, bool]] = []
        for topic in topics:
            before = len(found)
            for part in parts:
                for line in self.index.get((who, act, topic, part), ()):
                    if setting.allows(line) and (where is None or where(line)):
                        found.append((line, *setting.weight(line)))
            if len(found) - before >= thin:
                break
        for strict in (True, False):
            chosen = [(line, w) for line, w, fits in found if fits or not strict]
            if chosen:
                return rng.choices([line for line, _ in chosen], cum_weights=list(accumulate(w for _, w in chosen)))[0]
        return None


# --- the name of a product in ordinary speech ---------------------------------------------------------------------------

_BOOKS = {"Fiction", "Nonfiction", "Business & Careers"}
_WHOSE = re.compile(r"^(women's|men's|kids'|boys'|girls'|toddler|baby|infant|teen|adult|unisex)\s+", re.IGNORECASE)
_KEEP = {"TV", "GPS", "LED", "USB", "HDMI", "USB-C", "PC", "UV", "SPF", "HEPA", "T-Shirt", "T-Shirts", "ARC", "BBQ", "RC"}
_SINGULAR_S = ("ss", "us", "is", "lens", "gps", "canvas", "atlas", "series")
_BUNDLE = {"set", "kit", "pack", "trio", "bundle", "assortment", "concentrate"}
_STOCK = {("cast", "iron"), ("cold", "brew"), ("moc", "toe"), ("rope", "toys")}  # words that stay together


def spoken_name(product: dict[str, Any]) -> str:
    """What a person would call it: "Women's Half-Zip Fleece Pullover" is "fleece pullover"."""
    title = product.get("title") or ""
    if product.get("subcategory") in _BOOKS:
        return "book"
    if product.get("subcategory") == "Games & Puzzles" and re.search(r"\bGame\b", title):
        return "game"
    name = re.split(r",| with | - |:|\(| for ", title)[0]
    name = _WHOSE.sub("", _WHOSE.sub("", name.strip()))
    words = name.split()
    while words and re.search(r"\d", words[0]):  # "12 V Compact Drill"
        words = words[2:] if len(words) > 2 and re.fullmatch(r"[\d.x-]+", words[0]) and len(words[1]) <= 6 else words[1:]
    for i, word in enumerate(words):
        if i and (re.search(r"\d", word) or re.fullmatch(r"II|III|IV|V|No\.?|Size", word)):
            words = words[:i]
            break
    if not words:
        return (product.get("subcategory") or "order").split(" & ")[0].lower()
    small = {"and", "by", "of", "de", "in", "to", "the", "&", "on", "or"}
    if small & {w.lower() for w in words}:
        words = words if len(words) <= 6 else words[:next(i for i, w in enumerate(words) if w.lower() in small)]
    else:
        long = words[-1].lower() in _BUNDLE or len(words) > 2 and (words[-3].lower(), words[-2].lower()) in _STOCK
        words = words[-3:] if long else words[-2:]
    return " ".join(w if w in _KEEP or w.isupper() and len(w) > 1 else w.lower() for w in words)


def is_plural(name: str) -> bool:
    last = name.split()[-1].lower()
    return last.endswith("s") and not last.endswith(_SINGULAR_S) or last in ("feet", "people")


_VERBS = {"is": "are", "was": "were", "has": "have", "isn't": "aren't", "wasn't": "weren't", "hasn't": "haven't", "doesn't": "don't",
          "does": "do", "looks": "look", "fits": "fit", "feels": "feel", "smells": "smell", "comes": "come", "needs": "need", "runs": "run",
          "works": "work", "arrives": "arrive", "seems": "seem", "goes": "go", "reaches": "reach", "pulls": "pull", "proves": "prove", "sits": "sit", "keeps": "keep", "makes": "make",
          "weighs": "weigh", "takes": "take", "says": "say", "stays": "stay", "wants": "want"}
_AGREE = re.compile(r"\{(item|subcat)\}(( (?:just|still|really|only|never|also|already|itself))? )(" + "|".join(sorted(_VERBS, key=len, reverse=True)) + r")(?![\w'])")
_CONTRACT = re.compile(r"\{(item|subcat)\}'s (?=(?:a|an|the|not|too|so|just|been|never|still|way|really|only|already|gone|got|in|on)\b)")
_DETERMINER = re.compile(r"\b(a|an|this|that) ((?:[a-z]+ )?)\{(item|subcat)\}", re.IGNORECASE)
_SIZE = re.compile(r"\b(a) \{(size|size_other)\}", re.IGNORECASE)
_PLURAL_DETERMINER = {"this": "these", "that": "those", "a": "some", "an": "some"}


def fill(text: str, slots: dict[str, str]) -> str:
    """Put the values in, with verbs and articles to match the item."""
    if "{item}" in text or "{subcat}" in text:
        def determiner(m: re.Match[str]) -> str:
            word, adjective, slot = m.groups()
            if is_plural(slots[slot]) and word.lower() in _PLURAL_DETERMINER and not (adjective and word.lower() in ("a", "an")):
                new = _PLURAL_DETERMINER[word.lower()]
                word = new.capitalize() if word[0].isupper() else new
            elif word.lower() in ("a", "an") and not adjective:
                word = word[0] + ("n" if slots[slot][0].lower() in "aeiou" else "")
            return f"{word} {adjective}{{{slot}}}"
        text = _DETERMINER.sub(determiner, text)
        text = _AGREE.sub(lambda m: f"{{{m[1]}}}{m[2]}{_VERBS[m[4]]}" if is_plural(slots[m[1]]) else m[0], text)
        text = _CONTRACT.sub(lambda m: f"{{{m[1]}}} are " if is_plural(slots[m[1]]) else m[0], text)
    if "{size" in text:
        text = _SIZE.sub(lambda m: f"{m[1]}n {{{m[2]}}}" if re.match(r"[AEFHILMNOSX]|8|11$|18$", slots[m[2]]) else m[0], text)
    return SLOT.sub(lambda m: slots[m[1]], text)


# --- joining ----------------------------------------------------------------------------------------------------------

_PROPER = re.compile(r"^(I\b|I'|[A-Z]{2,}|[A-Z][a-z]+(?:day|uary|ember|tober)\b|March\b|April\b|June\b|July\b|August\b|Mr|Mrs|Ms|Dr|Christmas|Easter|Thanksgiving"
                     r"|Wi-Fi|Hollis|O\d{4}|Android|HDMI|Bluetooth|T-shirt)")


def lower_first(text: str) -> str:
    return text if not text or _PROPER.match(text) else text[0].lower() + text[1:]


def upper_first(text: str) -> str:
    return text[:1].upper() + text[1:]


def ended(text: str) -> bool:
    return text.rstrip("\"')")[-1:] in tuple(".!?…") or text.endswith(("haha", "lol", ":)", ":("))


def close_sentence(text: str) -> str:
    text = text.rstrip().rstrip(",;:-")
    return text if ended(text) else text + "."


def attach(first: str, second: str) -> str:
    """A lead with its core, or a core with its tail: one flowing sentence if the first part is left open, two if it is closed."""
    if not first or not second:
        return first or second
    if ended(first):
        return f"{first} {upper_first(second)}"
    if first[-1] in ",:;-" or first.endswith((" that", " but", " and", " that is")) or len(second) < 2:
        return f"{first} {lower_first(second)}"
    return f"{first}, {lower_first(second)}"


def words(text: str) -> int:
    return len(text.split())
