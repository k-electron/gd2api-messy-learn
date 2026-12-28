"""The phrase bank: loading, picking a line, filling its slots, and joining the parts. `talk.py` decides what is said, this file how it reads."""

from __future__ import annotations

import json
import re
from collections import Counter
from collections.abc import Callable, Collection, Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from itertools import accumulate
from pathlib import Path
from random import Random
from typing import Any

BANK = Path("data/source/bank")
SLOT = re.compile(r"\{(\w+)\}")
PARTS = ("lead", "core", "tail", "whole")
KEYS = {"who", "act", "topic", "part", "detail", "voices", "channels", "moods", "text",  # every line
        "item", "subs", "fits", "listing", "unless", "on", "months",  # what it is about
        "needs", "forbids", "sets", "facets", "asks", "answers", "pair", "path",  # what is known, asked and answered; `facets` is the old `sets`
        "link", "kind", "shows", "goods",  # circumstances; `goods` is what a question about something else is about
        "if", "assumes", "about_item", "starts", "rare", "number", "near", "defect", "fault", "when"}  # customers, problems.jsonl
LINKS = ("reason", "matter", "aside", "side", "note")


class BankError(LookupError):
    pass


# --- what a line takes for granted ------------------------------------------------------------------------------------
# (topic pattern, fact, value, text pattern). The first value of a fact that matches counts. Customers' lines set a fact, agents' lines need it.

_FACTS = [(re.compile(topic), fact, value, re.compile(text, re.IGNORECASE)) for topic, fact, value, text in (
    (r".", "used", "no", r"never (used|opened)|\bunused|\bunopened|not used|haven't (touched|used)|hasn't been (opened|used)|\bsealed\b|(not|never|haven't|hasn't) opened|did not use it"
                         r"|tags are still on|haven't even broken the seal|put it right back|still closed|never cooked in it|as good as new|only opened the box|still in the box|stayed in the box$"),
    (r".", "used", "yes", r"used once|halfway across a parking|the first night|in the first wash|washed it the first|after (two uses|three runs)|in the middle of (a (cup|game|shave)|using|my back)|when I rinsed|\bused it\b|I've used|lasted|stopped working after|ordinary use|stopped day|couple of times|wore (it|them)"),
    (r".", "opened", "no", r"still in (the|its) box|hasn't been opened|\bunopened|never (been )?opened|never got around to|still (sealed|closed)|the seal\b.*\b(on|intact|unbroken|has not been broken)\b|haven't even (opened|broken)|didn't even open"
                            r"|not (been )?opened|did(n't| not) open|^\[?(it's |it is |yes, )?sealed\b"),
    (r".", "opened", "yes", r"only opened|got it out\b|put it right back|took it out|tried (it|them)\b|\bopen(ed)? (it|the (box|package|bag|jar|can|tin|bottle|wrapping|\{item\})|them|only)\b"
                             r"|out of (the|its) (box|bag|package|wrapping)|had (it|them) (out|on)\b|unpacked|I've opened|used (it|once)\b|I've used|wore (it|them)|trying it out|opened, (but|not)|seal has been broken"
                             r"|^\[?opened\b|laid (it )?flat|washed"),
    # Where it is too small or too big. Who said "too short" does not say "tight all over" a moment later.
    (r"^misfit|to/ask_detail/(tight|snug|big_where)", "fit", "all", r"everywhere|all over|all of it\b|all the way (a)?round|throughout|\boverall\b|every direction|\beverything\b|the length and the width|^both$"),
    (r"^misfit|to/ask_detail/(tight|snug|big_where)", "fit", "length", r"\b(too|really|way too|much too) (short|long)\b|shorter|hits? the front|sleeves? (end|stop|cover|hang)|sleeves (cover|hang)|above the wrist|in the leg\b|don't reach|fold up twice|long and floppy|past the hands"
                                                                    r"|cuffs shoot|hem is|toes, mainly|^toes$|chin$|in the body\b"),
    (r"^misfit|to/ask_detail/(tight|snug|big_where)", "fit", "width", r"\b(too |really |so |just )?(tight|snug|narrow|loose|roomy|baggy|wide)\b|shoulders?\b|\bwaist|\bhips\b|chest|\bribs\b|won't close|can't (close|get it closed|move|get into)|zipper past|pull(s|ed)? across|pinch"
                                                                   r"|dig in|digs in|cuts in|gapes|slides off|slips?\b|like a sausage|in the pictures?$|across the toes|spare fabric"),
    (r"defect|any|to/", "noticed", "first", r"day one|from the start|right out of the box|first (day|use|time)|before I even|(came|arrived) (damaged|broken|defective)"
                                            r"|with a (crack|flaw|defect)|on arrival|pre-broken|opened the package|the whole time|from the beginning"),
    (r"defect|any|to/", "noticed", "later", r"after about a week|\{days\} days|worked fine at first|acting up|day \{days\}|worse every day|first it was|halfway across a parking|the first night|in the first wash|washed it the first|after (two uses|three runs)|in the middle of (a (cup|game|shave)|using|my back)|when I rinsed"),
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
    (r"^exchange", "swap", "size", r"\{size_other\}|other size|\{size\}"),
    (r"^exchange", "swap", "colour", r"other color|different color"),
    (r"^misfit", "want", "swap", r"\{size_other\}"),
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
    ("sealed", r"\bseal(ed|'s)?\b"), ("consumable", r"\b(half|most|nearly all|practically) (of it|full|still)\b"),
    ("breakable", r"\b(shatter|cracked)"), ("worn", r"\b(wear|wearing|try (it|them) on|tried (it|them) on)\b"), ("clothing", r"tailor|hemmed|closet full"),
    ("placed", r"living room|(place|space) for it"), ("powered", r"warranty|reset|\bapp\b|\bswitch"), ("hard", r"\b(manual|booklet)\b"),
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
    ("wrist_injury", r"\bwrist"), ("hates_assembly", r"(\bhate|don't like|not up for).*(assembl|putting)"), ("hates_synthetics", r"polyester|synthetic"),
    ("no_plastic_food", r"plastic"), ("partner_vetoes", r"your (partner|husband|wife|spouse)"), ("orders_to_compare", r"(order|bought) (two|both).*(compare|keep)"),
    ("one_event", r"wedding|one (night|evening|event)|just for the (event|party)"),
)]


def plants(text: str) -> frozenset[str]:
    """The circumstances that a text of the agent's would bring up."""
    return frozenset(kind for kind, pattern in PLANTS if pattern.search(text))


def _facts(line: dict[str, Any]) -> dict[str, str]:
    found = dict(line.get("sets") or line.get("facets") or {})
    if line.get("pair") or line.get("path"):
        return found
    if line.get("fault"):
        found["fault"] = line["fault"]
    if line["topic"] not in ("red_herring", "subject") and line["act"] not in ("accept", "decline", "ask_policy", "give_circumstance", "explain_policy", "ask_detail"):
        about = line["topic"].removeprefix("subject/")
        for topic, fact, value, text in _FACTS:
            if fact not in found and topic.search(about) and text.search(line["text"]):
                found[fact] = value
    if (line["act"] == "give_circumstance" and line.get("link") != "side" or line["act"] == "ask_policy" and line["who"] == "customer") and "used" not in found:
        found |= {fact: value for topic, fact, value, text in _FACTS if fact == "opened" and value == "yes" and text.search(line["text"])}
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


# --- registers --------------------------------------------------------------------------------------------------------------

CUSTOMERS = ("plain", "terse", "chatty", "formal", "blunt", "anxious", "warm", "second_language")
AGENTS = ("warm", "brisk", "scripted", "expert", "weary", "formal")
_NEIGHBOURS = {  # whose lines a speaker can also say without sounding like somebody else
    "plain": {"plain", "terse"}, "terse": {"terse"}, "blunt": {"blunt", "terse"}, "chatty": {"chatty"}, "warm": {"warm"}, "anxious": {"anxious"},
    "formal": {"formal"}, "second_language": {"second_language"}, "brisk": {"brisk"}, "scripted": {"scripted"}, "expert": {"expert"}, "weary": {"weary"}}
_LOOSE = re.compile(
    r"\b(yeah|yep|yup|nope|nah|gonna|gotta|kinda|wanna|lol|haha|ugh|oof|hey|y'all|'cause|um|uh|uhh|ok|okay|stuff|guys?|folks|darn|shoot|heck|junk|awesome|cool|super|totally"
    r"|i get it|get this moving|btw|fyi|fwiw|brb|pic|sec|bummer|stinks?|lousy|dumb|sucks|bless|anyhow|honey|hon|dear|dang|oops|welp|whatever|a bunch|no biggie|you know|picky|stuck|toss(ed)?|grab"
    r"|sooo*|huh|aw|oh|well|sure|so|anyway|bucks?|a lot of|pretty (much|sure)|kind of|sort of|way (too|more|less)|tops|squared away|poor thing|gut|crazy|nuts|hate|mad)\b|:\)|\.\.\.|!!", re.IGNORECASE)
_TURNED = re.compile(r"n't (you|I|it|they|we|he|she|that|this|there|your|my|the)\b|'d've|\bain't\b|\bwhat're\b", re.IGNORECASE)
_WHOLE = [(re.compile(a, re.IGNORECASE), b) for a, b in (
    (r"\bcan't\b", "cannot"), (r"\bwon't\b", "will not"), (r"n't\b", " not"), (r"\blet's\b", "let us"), (r"\bI'm\b", "I am"), (r"'ve\b", " have"), (r"'ll\b", " will"), (r"'re\b", " are"),
    (r"'d (?=(better|been|had|gone|got|bought|ordered|thought|hoped|expected|planned|left|seen|used|already|just|taped|unpacked|packed|opened|measured|tried|worn|read|looked|asked)\b)", " had "), (r"'d\b", " would"),
    (r"\b(it|that|there|he|she|what|who|where|here|nobody|somebody|everything|something|nothing)'s (?=(been|got|gone|had|come|arrived|started|taken|always been|just come|never been)\b)", r"\1 has "),
    (r"\b(it|that|there|he|she|what|who|where|here|how|when|nobody|somebody|everything|something|nothing|one|this)'s\b", r"\1 is"))]


def spell_out(text: str) -> str:
    """The same without contractions."""
    for pattern, whole in _WHOLE:
        text = pattern.sub(lambda m, w=whole: upper_first(m.expand(w)) if m[0][0].isupper() else m.expand(w), text)
    return text


def _whole_sentence(text: str) -> bool:
    return len(text.split()) >= 4


def foreign(text: str, rng: Random) -> str:
    """Correct, simple English loses some of its articles and its contractions, no more: words, numbers and names stay."""
    text = spell_out(text)
    return _ARTICLE.sub(lambda m: "" if rng.random() < .3 else m[0], text)


_BASIC = frozenset("a an the and or but i you he she it we they me my your his her its our their this that these those is are was were be been am do does did have has had will would can could should not no yes in on at to"
                   " of for from with by as if then when where what which who how why very too more less much many also only please thank thanks one two three".split())
_ARTICLE = re.compile(r"(?<=[a-z] )(the|a|an) (?=[a-z{])(?!(few|lot|little|bit|day|week|month|year|whole|same|first|second|last|next|one|other)\b)")


# --- product conditions -----------------------------------------------------------------------------------------------------

_FOOD = {"Coffee & Tea", "Snacks & Sweets", "Pantry", "Vitamins & Supplements"}
_CARE = {"Skincare", "Makeup", "Haircare", "Shaving & Grooming", "Fragrance", "Personal & Oral Care"}
_CLOTHES = {"Tops & T-Shirts", "Knitwear & Sweatshirts", "Dresses & Skirts", "Pants & Jeans", "Suits & Formalwear", "Coats & Jackets", "Work & Safety Clothing", "Underwear & Sleepwear",
            "Maternity", "Baby Clothing", "Kids' Clothing"}
_ELECTRONICS = {"Audio", "TV & Streaming", "Gaming", "Computers & Accessories", "Phones & Accessories", "Smart Home", "Cameras", "Wearables", "Kitchen Appliances", "Vacuums & Cleaning Tools"}
_UNPOWERED = re.compile(r"\b(cases?|cables?|stand|mount|filters?|bags?|mugs?|sleeve|covers?|protectors?|tripod|sling|film|chair|pour-over|teapot|cup|saucer|press|moka|mop|broom|dustpan|cloths?|lens|strap|infuser"
                        r"|dripper|organizer|tumblers?|skin)\b", re.IGNORECASE)
_PLUG = re.compile(r"electric|cordless|rechargeable|\bLED\b|\blamp|smart|wireless|\bV\b|bluetooth|speaker|powered|toothbrush|dryer|heater|\bfan\b|monitor|flosser|espresso|grinder|kettle|pod machine|mixer|digital|projector"
                   r"|trimmer|styler|breast pump|sterilizer|sound machine|noise machine|light-up|string lights|pre-lit|karaoke|sewing machine|remote control|robot|jump starter|inflator|dash cam|rangefinder"
                   r"|fish finder|trainer|keyboard with|microphone|tuner|calculator|light therapy|vanity mirror|saw\b|scale\b|video|pellet smoker|self-cleaning|nail grinder|submersible|with app\b|automatic coffee|coffee maker", re.IGNORECASE)
_CORDLESS = re.compile(r"cordless|rechargeable|portable|wireless|earbuds|headphones|watch|band\b|controller|toothbrush|flosser|drill|remote control|light-up|toy\b|robot|scale|tuner|rangefinder|thermometer|calculator|phone\b|laptop|tablet|reader|power bank", re.IGNORECASE)
_ONLINE = re.compile(r"smart|wi-?fi|bluetooth|wireless|with app\b|streaming|robot vacuum|tracker|gps", re.IGNORECASE)
_BREAKS = re.compile(r"glass(?!es)|ceramic(?! (flat|nonstick))|porcelain|china\b|mirror|mug|bowl|lamp|stoneware|enamel|\btv\b|monitor|phone\b|tablet|laptop|lens|camera|watch|aquarium|ornament|nativity|photo frame|framed|dispenser|jar|dripper|teapot|turntable"
                     r"|projector|reader|console|speaker|perfume|parfum|toilette|blender|scale|light bulb|bulbs", re.IGNORECASE)
_LIQUID = re.compile(r"\b(shampoo|serum|cream|oil|cleaner|detergent|liquid|spray|mist|parfum|toilette|gel\b|lotion|cleanser|foundation|body wash|car wash|paint|sauce|extract|vinegar|milk|drops|conditioner|sunscreen|soap|antifreeze|wax|remover)\b(?! roller)", re.IGNORECASE)
_SHOE = re.compile(r"\b(shoes?|boots?|sneakers?|sandals?|loafers?|heels|slippers|clogs|cleats|flats|pumps|oxfords|trainers|waders)\b", re.IGNORECASE)
_CLOTH = re.compile(r"\b(shirts?|t-shirts?|tee|sweater|pullover|hoodie|cardigan|dress|coat|jacket|parka|blouse|top|vest|suit|blazer|polo|pajamas?|bodysuits?|robe|bra|sweatshirt|tunic|jersey|gown|romper|fleece|raincoat"
                    r"|pants|jeans|shorts|leggings|skirt|trousers|chinos|joggers|tights|trunks|briefs?|slacks|socks|gloves|beanie|hat|swimsuit|jammers|overalls|scrub|sleepers|snowsuit|tie)\b", re.IGNORECASE)
_KITCHEN = {"Cookware", "Bakeware", "Coffee & Tea Equipment", "Kitchen Appliances"}
_ROOM = {"Furniture", "Kitchen Appliances", "Decor & Lighting", "Coffee & Tea Equipment"}
_HARD = _ELECTRONICS | _KITCHEN | {"Furniture", "Tools & Hardware", "Grills & Outdoor Cooking", "Strollers & Car Seats", "Jewelry & Watches", "Golf", "Musical Instruments", "Games & Building Toys",
                                   "Storage & Laundry", "Health & Mobility Aids", "Lawn & Outdoor Living", "Cycling", "Baby & Preschool Toys"}
_GROUPS = {"book": {"Fiction", "Nonfiction", "Business & Careers"}, "game": {"Games & Puzzles", "Gaming"}, "toy": {"Baby & Preschool Toys", "Games & Building Toys"}, "craft": {"Crafts & Art Supplies"},
           "instrument": {"Musical Instruments"}, "kitchen": _KITCHEN, "tool": {"Tools & Hardware"}, "car": {"Car Care & Accessories"}, "pets": {"Dogs", "Cats", "Fish & Aquatics", "Birds", "Pet Health & Grooming"},
           "outdoor": {"Gardening", "Lawn & Outdoor Living", "Grills & Outdoor Cooking", "Camping & Hiking", "Fishing", "Golf", "Cycling", "Team Sports"},
           "sport": {"Running", "Cycling", "Team Sports", "Golf", "Strength Training", "Swimming", "Yoga & Pilates"},
           "baby": {"Nursery", "Feeding", "Diapers & Bathing", "Strollers & Car Seats", "Baby Clothing"},
           "kids": {"Kids' Clothing", "Kids' Shoes", "Baby & Preschool Toys", "Games & Building Toys", "School & Study"}}
CONDITIONS = frozenset(_GROUPS) | {"powered", "mains", "battery", "wireless", "food", "feed", "care", "sealed", "liquid", "consumable", "clothing", "shoes", "worn", "sized", "textile", "breakable", "hard",
                                   "placed", "mounted", "bulky", "assembly", "set"}


def product_tags(product: Mapping[str, Any]) -> frozenset[str]:
    """What is certain of a product, from its store record: the conditions of "Tags, version 2" in docs/spec.md."""
    sub, title, attributes = product["subcategory"], product["title"], product.get("attributes") or {}
    head = re.split(r",| with | for ", title)[0]
    tags = {name for name, subs in _GROUPS.items() if sub in subs}
    if sub in _FOOD or sub == "Feeding" and re.search(r"formula|puree", title, re.IGNORECASE) or sub == "Grills & Outdoor Cooking" and "Rub" in title:
        tags |= {"food", "sealed", "consumable"}
    if "pets" in tags and re.search(r"\b(food|treats?|chews|flakes|seed|blend|gel)\b", title, re.IGNORECASE) and "Toy" not in title:
        tags |= {"feed", "sealed", "consumable"}
    powered = sub in _ELECTRONICS and not _UNPOWERED.search(head) or bool(_PLUG.search(title)) and not re.search(r"\b(cases?|covers?|protectors?|filters?|refills?|cartridges|flour|sleeve)\b", head, re.IGNORECASE) and "book" not in tags
    if sub in _CARE and not powered and not re.search(r"mirror|brush set|razor\b|first aid|razors|cartridges", title, re.IGNORECASE):
        tags |= {"care", "sealed", "consumable"}
    if powered:
        tags |= {"powered", "battery" if attributes.get("battery") or _CORDLESS.search(title) else "mains"}
        if _ONLINE.search(title) or attributes.get("connectivity"):
            tags.add("wireless")
    if _LIQUID.search(head) and not powered:
        tags.add("liquid")
    if sub in ("Household Supplies", "Diapers & Bathing") and not re.search(r"tub|bucket|bin\b", title, re.IGNORECASE) or re.search(r"\b(filters?|bulbs?|batteries|paper|storage bags|litter(?! box)|seeds|potting mix|charcoal|motor oil)\b", head, re.IGNORECASE):
        tags.add("consumable")
    if _SHOE.search(head) and sub not in ("Car Care & Accessories",):
        tags |= {"shoes", "worn"}
    elif sub in _CLOTHES or sub in ("Running", "Cycling", "Golf", "Swimming", "Yoga & Pilates", "Team Sports", "Coats & Jackets") and _CLOTH.search(head):
        tags |= {"clothing", "worn"}
    elif sub in ("Jewelry & Watches", "Wearables") or sub == "Maternity":
        tags.add("worn")
    if attributes.get("sizes"):
        tags.add("sized")
    if sub == "Bedding & Bath" or re.search(r"\b(rug|towels?|blankets?|sheet set|pillow covers|curtains?|comforter)\b", title, re.IGNORECASE):
        tags.add("textile")
    if (_BREAKS.search(head) or tags & {"mains"} and sub in _ELECTRONICS | _KITCHEN) and not tags & {"clothing", "shoes", "textile", "book"} and "Chair" not in head:
        tags.add("breakable")
    if sub in _HARD and not tags & {"clothing", "shoes", "textile", "food", "liquid"} or "breakable" in tags:
        tags.add("hard")
    if sub in _ROOM and "consumable" not in tags or re.search(r"\b(desk|crib|bassinet|tv\b|monitor|loft bed|rack|office chair|gaming chair|cat tree|rower|rowing machine|reformer|piano)", title, re.IGNORECASE):
        tags.add("placed")
    if re.search(r"wall mount|wall-mounted|shelf\b|prints|thermostat|doorbell|light fixture|pull-up bar", title, re.IGNORECASE):
        tags.add("mounted")
    if sub == "Furniture" and product.get("price", 0) > 120:
        tags.add("bulky")
    if sub == "Furniture" or re.search(r"\b(crib|desk|loft bed|rack|chair|grill|smoker|bike|hoop|cat tree|bed frame|rowing machine|high chair|play kitchen|trampoline|raised garden bed)\b", title, re.IGNORECASE):
        tags.add("assembly")
    if re.search(r"\b(set|kit|pack|bundle|collection|trio)\b", title, re.IGNORECASE) or (attributes.get("pieces") or 0) and str(attributes["pieces"]).isdigit() and int(attributes["pieces"]) > 1:
        tags.add("set")
    return frozenset(tags)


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
    serves: frozenset[str]  # the registers it can be said in
    bars: frozenset[str]  # none of these may hold
    wants: tuple[tuple[str, frozenset[str]], ...]  # facts that must be known to be so
    avoids: tuple[tuple[str, frozenset[str]], ...]
    subs: frozenset[str] | None
    on: frozenset[str] | None
    listing: re.Pattern[str] | None
    unless: re.Pattern[str] | None
    link: str | None  # circumstance lines: reason (for the return), matter (for this product), side (for a question about another one), note (for the account)
    placed: bool  # says itself which products it belongs to
    goods: frozenset[str]  # subcategories that a question about something else, or the answer, is about
    pair: str | None
    path: str | None
    answers: str | None
    shows: str | None
    kin: str | None  # whose present it was, if the words say so
    rare: bool = False  # a striking line, which nobody should read twice
    takes: int = 0  # days that the customer must have had the thing to say this


def _known(facts: Mapping[str, str], wants: Sequence[tuple[str, frozenset[str]]]) -> bool:
    return all(facts.get(fact) in values for fact, values in wants)


FIELD = re.compile(r"^[a-z]+(_[a-z]+)*: ")  # an attribute is quoted by its value: customers do not see field names


@dataclass
class Setting:
    """What a line must fit. One per person and conversation; the engine keeps it up to date. For a customer `facts` is how things are, for
    an agent only what the record shows or somebody has said."""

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
    sub: str = ""
    on: str = ""  # return, refused, exchange, refund, advice, delivery
    listing: tuple[str, ...] = ()  # title, details and attributes, one entry each
    owned: int = 99  # days since it was delivered
    taste: int = 0  # of the speaker: everybody has favourites, and two people seldom the same
    rng: Random = field(default_factory=Random)
    home: Random = field(default_factory=Random)

    def allows(self, line: Line) -> bool:
        if line.subs and self.sub not in line.subs or line.number in self.used or line.detail > self.most or not line.needs <= self.holds or line.bars & self.holds:
            return False
        if line.channels and self.channel not in line.channels or line.months and self.month not in line.months:
            return False
        if line.moods and not line.moods & _MOODS[self.mood]:
            return False
        if line.near and line.near in self.circumstances or line.defect and self.defect and line.defect != self.defect:
            return False
        if self.defect and not (drawn(line) if line.defect else not line.topic.startswith("not_as_described/")):  # the picture shows one thing, and these words are about another
            return False
        if line.fits and not any(word in self.title for word in line.fits) or line.on and self.on not in line.on:
            return False
        if line.takes > self.owned:
            return False
        if line.kin and line.kin != self.slots.get("relative", line.kin):
            return False
        if not _known(self.facts, line.wants) or line.avoids and any(self.facts.get(fact) in values for fact, values in line.avoids):
            return False
        if line.listing and not self.match(line) or line.unless and any(line.unless.search(entry) for entry in self.listing):
            return False
        if not line.slots <= self.slots.keys() and not line.slots <= self.slots.keys() | (self.match(line) or {}).keys():
            return False
        if line.who == "agent":
            if line.kinds is not None and not line.kinds & self.told:
                return False
            return all(self.facts.get(fact) == value for fact, value in line.facts)
        return all(self.facts.get(fact, value) == value for fact, value in line.facts)

    def match(self, line: Line) -> dict[str, str] | None:
        """The slots that the product's listing fills."""
        if line.listing is None:
            return None
        for entry in self.listing:
            if found := line.listing.search(entry):
                return {k: FIELD.sub("", v) for k, v in {"detail": entry, **found.groupdict()}.items() if v}
        return None

    def weight(self, line: Line) -> tuple[float, bool]:
        voiced = self.voice in line.serves
        w = (1.0, 0.35, 0.05)[min(2, round(abs(line.detail - self.detail)))]
        if line.voices:
            w *= 2.5 if self.voice in line.voices else 0.5
        if line.moods:
            w *= 1.6
        if line.rare:
            w *= .06
        if line.number in self.heard:
            w *= 0.02
        if line.opening in self.openings:
            w *= 0.08
        if self.plural and line.awkward:
            w *= 0.1
        favour = (line.number * 2654435761 ^ self.taste) * 40503 & 0xFFFF
        return w * (.4 + favour / 0xFFFF), voiced

    def say(self, line: Line) -> str:
        """Fill the line and remember it."""
        self.used.add(line.number)
        listed = self.match(line) or {}
        slots = self.slots | listed
        text = _CHOICE.sub(lambda m: self.rng.choice(m[1].split("|")), line.text)
        text = re.sub(r" +(?=[ ,.?!]|$)", "", text).strip()
        if self.voice in ("formal", "scripted", "second_language") and not (line.voices and self.voice in line.voices):
            text = foreign(text, self.rng) if self.voice == "second_language" else spell_out(text)
        for name, value in listed.items():  # quoted as it stands, otherwise fitted into the sentence
            if value[1:2].islower():
                text = re.sub(r"(?<![\"“])(?<=\S )\{" + name + r"\}", lambda _, v=value: lower_first(v), text)
        self.openings.append(opening(text))
        return fill(text, slots)


_MOODS = {"calm": frozenset(("calm", "relieved")), "relieved": frozenset(("relieved", "calm")), "confused": frozenset(("confused",)), "annoyed": frozenset(("annoyed", "angry")), "angry": frozenset(("angry", "annoyed"))}
_CHOICE = re.compile(r"\[([^\[\]]*\|[^\[\]]*)\]")


def _names(value: Sequence[str] | None) -> frozenset[str] | None:
    return frozenset(value) if value else None


def opening(text: str) -> str:
    return " ".join(re.findall(r"[a-z'{}]+", text.lower())[:2])


_AWKWARD = re.compile(r"\b(a|an|this|that|another|one) \{(item|subcat)\}|\{item\}.*\b(it|it's|its)\b", re.IGNORECASE)
_ADJECTIVE = re.compile(r"\b(a|an|another) ([a-z]+ )+?\{(item|subcat)\}", re.IGNORECASE)  # "a decent {item}" cannot be put in the plural
_NUMBER = re.compile(r"\d|\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|dozen|twenty|thirty|forty|fifty|sixty|seventy|hundred|twice|once)\b", re.IGNORECASE)


def _wants(raw: Any) -> tuple[tuple[str, frozenset[str]], ...]:
    return tuple((fact, frozenset([value] if isinstance(value, str) else value)) for fact, value in (raw or {}).items())


def _serves(raw: dict[str, Any], text: str, basic: frozenset[str]) -> frozenset[str]:
    """The registers a line can be said in: those it names, their neighbours, and, if its words are plain enough, the formal ones and simple English."""
    everybody, voices = (CUSTOMERS if raw["who"] == "customer" else AGENTS), set(raw.get("voices") or ())
    plain = not voices or voices & {"plain", "brisk"}
    serves = set(voices)
    for voice in everybody:
        if voice in ("formal", "scripted", "second_language"):
            if plain and not _LOOSE.search(text) and not _TURNED.search(text) and voice not in serves:
                if voice != "second_language" and _whole_sentence(text):
                    serves.add(voice)
                elif voice == "second_language":
                    strange = [w for w in re.findall(r"[a-z']+", spell_out(re.sub(r"\{\w+\}", "", text)).lower()) if w not in basic]
                    if len(strange) <= (2 if raw["topic"].partition("/")[2] or raw["act"] == "give_circumstance" else 0) and len(text.split()) <= 16:
                        serves.add(voice)
        elif not voices or voices & _NEIGHBOURS[voice] or voices & {"plain"} and voice in ("chatty", "warm", "anxious", "blunt"):
            serves.add(voice)
    if voices == {"formal"}:
        serves |= {"scripted"} & set(everybody)
    return frozenset(serves)


_KIN = re.compile(r"\bmy (sister|brother|mom|dad|mother|father|cousin|neighbor|aunt|uncle|friend|coworker|niece|nephew|husband|wife|son|daughter|grandson|granddaughter|grandmother|grandfather|goddaughter|godson|boss)\b", re.IGNORECASE)


_ALOUD = re.compile(r"^\[?(hang on|hold on|one sec|one moment, I|let me (look|see|check)[,.])|\bhang on\b[.,]|\bhold on[.,]", re.IGNORECASE)  # nobody writes this in a letter
_BYE = re.compile(r"\bbye\b|that settles it|good, that's that", re.IGNORECASE)


def _line(number: int, raw: dict[str, Any], basic: frozenset[str] = frozenset()) -> Line:
    if unknown := raw.keys() - KEYS:
        raise BankError(f"unknown keys {sorted(unknown)} in {raw}")
    if raw.get("part") not in PARTS or raw.get("who") not in ("customer", "agent") or not str(raw.get("text", "")).strip():
        raise BankError(f"bad line: {raw}")
    text, who, act = raw["text"].strip(), raw["who"], raw["act"]
    item = raw.get("item") or ()
    if strange := {tag.removeprefix("!") for tag in item} - CONDITIONS:
        raise BankError(f"unknown product conditions {sorted(strange)} in {raw}")
    needs = {*raw.get("if", ()), *raw.get("assumes", ()), *(tag for tag in item if tag[0] != "!")}
    link = raw.get("link") or ("reason" if raw.get("about_item") else None)
    if act == "give_circumstance" and who == "customer" and not raw["topic"].endswith(("/ended", "/photo")):
        link = link or "aside"
    if link not in (None, *LINKS):
        raise BankError(f"unknown link in {raw}")
    if link == "reason":
        needs.add(f"clash:{raw['topic']}")
    if raw.get("number"):
        needs.add(raw["number"])
    if raw.get("when"):
        needs.add(raw["when"])
    if raw.get("shows"):
        needs.add(f"has:{raw['shows']}")
    if act != "give_circumstance" and raw["topic"] != "red_herring" and not raw["topic"].startswith("side/"):
        needs |= {need for need, pattern in _FEATURES if pattern.search(text)}
    if _ADJECTIVE.search(text):
        needs.add("sg")
    if act == "give_circumstance" and who == "customer" and "leather" in text and raw["topic"] == "hates_synthetics":
        needs.add("not:vegan")
    kinds = None
    if who == "agent" and act != "give_circumstance":
        kind = raw.get("kind")
        kinds = frozenset([kind] if isinstance(kind, str) else kind) if kind else None if raw.get("pair") or raw.get("path") or raw["topic"].startswith("side/") else plants(text) or None
    listing, unless = (re.compile(raw[key], re.IGNORECASE) if raw.get(key) else None for key in ("listing", "unless"))
    slots = frozenset(SLOT.findall(text))
    asks = raw.get("asks")
    asks = (asks,) if isinstance(asks, str) else ("denial",) if act == "ask_detail" and raw["topic"].startswith("denied/") else questions(act, text)
    channels = _names(raw.get("channels"))
    if _ALOUD.search(text) or who == "agent" and act == "close" and _BYE.search(text):
        channels = (channels or frozenset({"email", "chat", "phone"})) - {"email"} or channels
    return Line(number, who, act, raw["topic"], raw["part"], int(raw.get("detail") or 2), _names(raw.get("voices")), channels,
                _names(raw.get("moods")), text, slots, kinds, frozenset(needs), tuple(_facts(raw).items()),
                frozenset(raw["months"]) if raw.get("months") else None, raw.get("near"), tuple(raw["fits"]) if raw.get("fits") else None,
                raw.get("defect"), raw.get("fault"), asks, opening(text), bool(raw.get("starts")), bool(_AWKWARD.search(text)), bool(_NUMBER.search(text)),
                _serves(raw, text, basic), frozenset(tag[1:] for tag in item if tag[0] == "!"), _wants(raw.get("needs")), _wants(raw.get("forbids")),
                _names(raw.get("subs")), frozenset([raw["on"]] if isinstance(raw["on"], str) else raw["on"]) if raw.get("on") else None, listing, unless,
                link, bool(raw.get("item") or raw.get("fits") or raw.get("subs") or raw.get("on") or raw.get("listing")), frozenset(raw.get("goods") or ()), raw.get("pair"), raw.get("path"), raw.get("answers"), raw.get("shows"),
                m[1].lower() if who == "customer" and raw["topic"].startswith(("gift", "to/ask_detail")) and (m := _KIN.search(text)) else None, bool(raw.get("rare")),
                time_needed(who, text) if raw["topic"].split("/")[0] in _OWNED else 0)


class Bank:
    """All lines by who, act, topic and part. `heard` remembers which lines each customer has met,
    so make one customer's conversations in order of time and with the same bank."""

    def __init__(self, lines: Iterable[dict[str, Any]]) -> None:
        self.lines: list[Line] = []
        self.index: dict[tuple[str, str, str, str], list[Line]] = {}
        self.pairs: dict[tuple[str, str, str], list[Line]] = {}  # the lines of advice and deliveries by who, act and pair or path
        self.heard: dict[str, set[int]] = {}
        self.bent: Counter[tuple[str, ...]] = Counter()  # where no line in the speaker's own register was left
        rows = list(lines)
        basic = _BASIC | {w for raw in rows if (raw.get("voices") or [""])[0] == "second_language" for w in re.findall(r"[a-z']+", spell_out(str(raw.get("text"))).lower())}
        for raw in rows:
            line = _line(len(self.lines), raw, frozenset(basic))
            self.lines.append(line)
            if line.who == "agent" and (AGENT_NEVER.search(line.text) or line.act == "ask_detail" and line.part == "core" and not line.asks):
                continue
            self.index.setdefault((line.who, line.act, line.topic, line.part), []).append(line)
            if key := line.pair or line.path:
                self.pairs.setdefault((line.who, line.act, key), []).append(line)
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
        return sorted({line.defect for line in lines if line.defect and drawn(line) and (not line.fits or any(word in title for word in line.fits))
                       and not (line.unless and line.unless.search(title))})

    def has(self, who: str, act: str, topic: str) -> bool:
        return (who, act, topic) in self.topics

    def pick(self, rng: Random, setting: Setting, who: str, act: str, topics: Sequence[str], parts: Sequence[str] = ("core", "whole"),
             where: Callable[[Line], bool] | None = None, thin: int = 4, among: Sequence[Line] | None = None) -> Line | None:
        """The most specific topic wins; a topic with fewer than `thin` fitting lines is mixed with the next one. First the register must
        fit, then another register is let in, which `bent` counts. What cannot be bent: product, channel, mood, facts, and that a line is used once."""
        found: list[tuple[Line, float, bool]] = []
        for topic in topics:
            before = len(found)
            for part in parts:
                for line in self.index.get((who, act, topic, part), ()) if among is None else [x for x in among if x.part == part]:
                    if setting.allows(line) and (where is None or where(line)):
                        found.append((line, *setting.weight(line)))
            if sum(fits for _, _, fits in found[before:]) >= thin:
                break
        for strict in (True, False):
            chosen = [(line, w) for line, w, fits in found if fits or not strict]
            if chosen:
                if not strict:
                    own = [(line, w) for line, w in chosen if line.voices is None or line.voices != _FOREIGN]
                    if own or act in _SPARE:  # nobody turns into a beginner of English for one sentence
                        chosen = own
                    if not chosen:
                        return None
                    self.bent[who, act, topics[0], setting.voice] += 1
                return rng.choices([line for line, _ in chosen], cum_weights=list(accumulate(w for _, w in chosen)))[0]
        return None


_OWNED = {"defect", "not_as_described", "regret", "gift", "misfit_small", "misfit_large", "to", "denied", "any"}
_TIMES = [  # (words of a customer, days that they must have had the thing)
    (r"two weeks of|first week of school|full number of days|three weekends", 14), (r"nine evenings", 10),
    (r"after about a week|about a week in\b|(?<!cart )(?<!coming )for a week|ran out in a week|in the first week|a week later|an honest week|all week hoping", 8),
    (r"after (a )?few days|(a )?few days (in\b|to show|before I saw)|some days after|after some days|about four days|lasted one weekend|past the weekend|very inspired weekend", 5),
    (r"for three days|two evenings around", 4), (r"two days (in\b|straight)|a couple of days|second day", 3)]


def time_needed(who: str, text: str) -> int:
    return next((days for pattern, days in _TIMES if re.search(pattern, text, re.IGNORECASE)), 0) if who == "customer" else 0


_TOO_BIG = re.compile(  # said of the thing itself, not of its picture ("it looked a lot bigger online")
    r"it's (a lot |way |twice as )?(bigger|big as) |way bigger|cut a lot wider|it's (wider|longer) than|(two|four|three|five) (inches )?more than|(inches|a third) longer than|higher than the page|it's fifteen|hangs past"
    r"|says 11\b|it's 31 inches|^54, with|tub's huge|bottle's huge|\d and a bit, I laid|standing next to it|over a sweater", re.IGNORECASE)
_QUITE_ANOTHER = re.compile(  # "it's another shade" would be the same thing once more
    r"(isn't|not) (the (one|book)|what) I ordered(?!.*\b(model|type|name)\b)|something else|different one from the one I ordered|another product|isn't what's written|inside is wrong|what's inside is another|what's in it isn't"
    r"|label says one thing, and there's another|garden pond|contents aren't(?!.*model)", re.IGNORECASE)


def drawn(line: Line) -> bool:
    """Whether a photo of this defect can show what the line says: `size_off` is always drawn too small, `wrong_item` as another thing altogether."""
    return not (line.defect == "size_off" and _TOO_BIG.search(line.text) or line.defect == "wrong_item" and not _QUITE_ANOTHER.search(line.text))


_FOREIGN = frozenset({"second_language"})
_SPARE = {"ask_policy", "give_detail", "vent", "push_back"}  # what a customer can also leave unsaid


# --- the name of a product in ordinary speech ---------------------------------------------------------------------------

_BOOKS = {"Fiction", "Nonfiction", "Business & Careers"}
_WHOSE = re.compile(r"^(women's|men's|kids'|boys'|girls'|toddler|baby|infant|teen|adult|unisex)\s+", re.IGNORECASE)
_KEEP = {"TV", "GPS", "LED", "USB", "HDMI", "USB-C", "PC", "UV", "SPF", "HEPA", "T-Shirt", "T-Shirts", "ARC", "BBQ", "RC"}
_SINGULAR_S = ("ss", "us", "is", "lens", "gps", "canvas", "atlas", "series")
_BUNDLE = {"set", "kit", "pack", "trio", "bundle", "assortment", "concentrate"}
_HALF = {"leg", "toe", "neck", "rise", "sleeve", "heel", "waist", "fit", "free", "wall", "arm", "top", "knit", "size", "down", "zip", "door", "iron", "bag", "tip"}  # "straight leg jeans", never "leg jeans"
_STOCK = {("cast", "iron"), ("cold", "brew"), ("moc", "toe"), ("rope", "toys")}  # words that stay together


_CALLED = {name: name for name in (  # where the last two or three words would be nonsense: "chip cookies", "the fun"
    "down alternative comforter", "oat bars", "whole bean coffee", "paddle board", "building bricks", "chocolate chip cookies", "hairball gel", "curl cream", "cat dry food",
    "internal frame backpack", "watercolor half pans", "buckwheat hull pillow", "stretch mark cream", "walking pad treadmill", "blood pressure monitor", "diaper rash cream", "meal replacement shakes",
    "barbecue rub sampler", "marble run construction set", "shawl collar cardigan")} | {
    "multivitamin": "multivitamin", "OLED 4K TV": "OLED TV", "QLED 4K": "QLED TV", "paddle board": "paddle board set", "vitamin c serum": "vitamin C serum", "noise cancelling headphones": "noise cancelling headphones",
    "hairball control gel": "hairball gel", "curl defining cream": "curl cream", "dress derby": "derby shoes", "first flush darjeeling": "Darjeeling tea", "cu ft microwave": "microwave", "fun size candy": "candy mix",
    "ceremonial grade matcha": "matcha", "loose leaf tin": "loose leaf tea", "low-light houseplant trio": "houseplant trio", "salted caramels": "salted caramels", "smartphone pro": "smartphone",
    "surround system": "surround sound system", "travel system stroller": "stroller", "2-person tent": "tent", "kettle chips": "kettle chips", "canned soup": "canned soup", "vitamin c 1000": "vitamin C tablets",
    "vitamin d3": "vitamin D", "sparkling water": "sparkling water", "oat bars": "oat bars", "varr": "game"}
_CALLS = re.compile("|".join(map(re.escape, sorted(_CALLED, key=len, reverse=True))), re.IGNORECASE)
_BY_WORDS = {key.lower(): name for key, name in _CALLED.items()}


def spoken_name(product: dict[str, Any]) -> str:
    """What a person would call it: "Women's Half-Zip Fleece Pullover" is "fleece pullover"."""
    title = product.get("title") or ""
    if product.get("subcategory") in _BOOKS:
        return "book"
    if product.get("subcategory") == "Games & Puzzles" and re.search(r"\bGame\b", title):
        return "game"
    if known := _CALLS.search(title):
        return _BY_WORDS[known[0].lower()]
    name = re.split(r",| with | - |:|\(| for | in (?=Four|Three|Two)", title)[0]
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
        long = words[-1].lower() in _BUNDLE or len(words) > 2 and (words[-2].lower() in _HALF or (words[-3].lower(), words[-2].lower()) in _STOCK)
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
                     r"|Wi-Fi|Hollis|O[0-9A-Z]{7,}\b|Android|HDMI|Bluetooth|T-shirt)")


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
    if first.endswith(" that") and re.match(r"(wore|used|paid|got|returned|sent|opened|tried|bought|ordered|never|still|no|not|just|refund)\b", second, re.IGNORECASE):
        return second  # "part of it is that wore it once"
    if ended(first):
        return f"{first} {upper_first(second)}"
    if first[-1] in ",:;-" or first.endswith((" that", " but", " and", " that is")) or len(second) < 2:
        return f"{first} {lower_first(second)}"
    return f"{first}, {lower_first(second)}"


def words(text: str) -> int:
    return len(text.split())
