"""Facts that customers told the shop in earlier conversations, found by rule and put into columns for the GBM.

What a careful colleague would write in the customer's file: wool itches, the stairs are narrow, the phones are iPhones, the dog weighs ninety
pounds. `FACTS` lists them. Each has rules for the customer's words (`says`), for words that take it back (`topic` with OVER, or `ended`), for the
notes agents read out (`noted`), and for listings: does this product run into the fact (`clash`), or was it made for it (`suits`)?

A sentence counts for the customer or the household, not for a cousin or a neighbor: see `_about_others`. The latest statement wins, so a
fact that is over stops counting. An agent's verdict on a product asked about (`_VERDICTS`) tells the need as well, and an agent who finds no answer
on the page takes the fact back. In the columns `said_fit_*` is -1 where the product runs into a fact of this customer, 1 where it suits it, 0 where it
does neither and NaN without the fact; `said_pool_*` is the same for a group of facts. Rules were written from conversations before the test period, of customers without a test order.
"""

from __future__ import annotations

import re
import warnings
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field
from functools import lru_cache
from typing import Any

import numpy as np
import pandas as pd

from .store import Store
from .table import Table, happened_at

DAY = 86_400
Record = dict[str, Any]


def _any(*parts: str) -> re.Pattern[str]:
    """Any of the patterns, never starting inside a word."""
    return re.compile(r"(?<![a-z])(?:" + "|".join(f"(?:{p})" for p in parts) + ")") if parts else re.compile(r"(?!)")


# --- the text of a message ---------------------------------------------------------------------------

_QUOTED = re.compile(r"(?m)^\s*>.*$|^.{0,60}\bwrote(?: on [^\n:]{0,40})?:\s*$|^subject:")
_BREAKS = re.compile(r"(?<=[.!?;])\s+|\n+")
_FILLERS = re.compile(r"\b(?:uh|um|er|erm|uhm|hmm)\b,?|\[inaudible\]|,? \byou know\b,(?= )")
_STUTTER = re.compile(r"\b(\w+(?:'\w*)?)-- (?=\1)|\[crosstalk\] ?|(?:(?<=[a-z]),|^) like,(?= )")
_TWICE = re.compile(r"\b(\w+(?:'\w+)?),? \1\b")
_SLIPS = {"teh": "the", "adn": "and", "taht": "that", "htis": "this", "wiht": "with", "ahve": "have", "konw": "know", "dont": "don't", "cant": "can't", "wont": "won't", "doesnt": "doesn't",
          "isnt": "isn't", "didnt": "didn't", "im": "i'm", "ive": "i've", "cannot": "can't", "wich": "which", "becuase": "because", "alot": "a lot", "abotu": "about"}  # fmt: skip


# Small talk that opens a sentence and says nothing itself, though "a little secret" and "broken record" sound like facts.
_LEAD_IN = re.compile(
    r"^(?:(?:oh|and|so|well|yeah|also|okay|ok|just so(?: you know)?|by the way|btw|fyi|it's also that|the thing is|not that you asked but|since nobody asked|(?:this is |it's )?probably too much information but|(?:broken record|sorry to repeat myself)(?: here| hear)? but|i feel (?:a little |a bit )?silly saying (?:it|this) but|"
    r"i'll tell you a (?:little )?secret|my life in one sentence|let me paint you a picture|here's a thing about me|(?:just )?between (?:us|you and me)|if you don't mind me sharing|if i may add something|you'll laugh at this but|this is (?:going to|gonna) sound (?:random|silly) but|like i told you people before|i(?:'m pretty sure i)? (?:think|know|said|mentioned)[^.]{0,40}?(?:before|already|sorry|one time)(?: sorry)? but|"
    r"you(?:'ve| have) heard this one from me before but|you may already have this in your notes but|you should know that|you will find this in an earlier message but|funny thing is|fun fact|long story short|oh and get this|for what it's worth|once more for the file|side note|same as last time|it's the same thing as before|i've told you this already|what was i gonna say oh yeah|other thing|(?:sorry )?one other question|(?:a )?separate question|something else|(?:just )?one more (?:thing|question)(?: please)?|while i have you|since you're here|(?:and )?if you(?:'ve| have) got another minute|completely different subject|on another matter|i have (?:a further|also other) question|before i let you go|just that|maybe that|only that|right|i mean|like|honestly|basically|looking back|in fairness|to be fair|let me explain|(?:the )?thing is|part of it is that|i should mention that|i ought to have mentioned that|(?:it|this) might help to know that|you (?:should|may) (?:probably )?(?:know|record) that|what you can't see from the order is that|to give you some background|in case it matters|i want to explain that|maybe it'?s? ?(?:is )?important|in my case|context|the short version is that)\s+)+(?=\S+ \S)")


# First names, so that "Stu swells up from latex" is about a friend. Without those that are also common words.
_NAMES = re.compile(
    r"(?<![a-z'])(?:ahmed|alex|alexander|amanda|amy|andre|andrea|andrew|angela|ankit|anna|annie|anthony|audrey|barbara|ben|benjamin|bernice|beth|betty|bev|bob|brandon|brenda|brian|carla|carlos|carol|carolyn|catherine|charles|cheryl|chris|christina|christine|connie|corinne|cynthia|dan|dana|daniel|danielle|dave|david|debra|dennis|diane|donna|doris|dorothy|edward|elena|elizabeth|emily|eric|evelyn|fatima|frank|gary|george|gina|glen|glenn|gloria|greg|gregory|hadley|hannah|heather|helen|henry|hugh|hugo|ingrid|irene|ivan|jack|jacob|james|janet|janice|jason|jeffrey|jen|jennifer|jerry|jessica|jim|joan|joanne|joe|jonathan|jorge|jose|joseph|joshua|joyce|juan|judith|julie|justin|karen|kate|katherine|kathleen|kathy|kelly|kenneth|kevin|kimberly|kyle|larry|laura|lauren|linda|lisa|liz|lois|loretta|lorna|louise|lucia|luis|marcy|maria|marie|marisol|martha|martin|mary|matt|matthew|meg|megan|mei|melissa|michael|michelle|miguel|mike|monica|nancy|nate|nicholas|nick|nicole|norma|olga|olivia|omar|pamela|patricia|patrick|patty|paul|pedro|peggy|pete|phyllis|priya|rachel|raj|ray|rebecca|richard|ricky|rita|rob|robert|ronald|rosa|ruben|ruth|ryan|sally|sam|samantha|samuel|sarah|scott|sharon|shirley|simone|stacy|stephanie|steve|steven|stu|susan|suzanne|sven|tanya|teresa|terri|theresa|thomas|tim|timothy|tina|tom|tony|tracy|tyrone|victor|victoria|vince|vivian|walter|wayne|wendy|william|yolanda|yusuf)"
    r"(?=(?:'s)? (?:has|have|had|can't|couldn't|is|was|needs|swells|doesn't|does|hasn't|loves|cooks|hands|little|buys|only|sleeps|and i\b|cat|dog|may|must|wears|gets|still|never|calls|itches|lives|house|mom|dad|coffee|son|daughter|always|won't|hates|eats|drinks|uses|orders|keeps|sends|kids?|baby|toddler|tv|phone|apartment|kitchen)\b)")


def _sentences(text: str) -> list[str]:
    """The message's own sentences: lower case, no quotes of earlier messages, no fillers or doubled words of a transcript."""
    text = _QUOTED.sub(" ", text.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').lower())
    out = []
    for part in _BREAKS.split(text):
        part = _TWICE.sub(r"\1", _FILLERS.sub("", _STUTTER.sub("", part)))
        part = " ".join(_SLIPS.get(w, w) for w in re.sub(r"[^a-z0-9'$/%.\-]+", " ", part).split())
        if part := _LEAD_IN.sub("", part.strip(" .-")):
            out.append(_LONG_FORMS.sub(lambda m: _SHORT_FORMS[m[0]], _NAMES.sub("my friend", part)))
    return out


_SHORT_FORMS = {"i am": "i'm", "it is": "it's", "do not": "don't", "does not": "doesn't", "is not": "isn't", "are not": "aren't", "will not": "won't", "would not": "wouldn't", "could not": "couldn't", "can not": "can't",
                "we are": "we're", "they are": "they're", "that is": "that's", "there is": "there's", "i have got": "i've got", "we have got": "we've got", "i would": "i'd", "she is": "she's", "he is": "he's", "did not": "didn't"}  # fmt: skip
_LONG_FORMS = re.compile(r"\b(?:" + "|".join(sorted(_SHORT_FORMS, key=len, reverse=True)) + r")\b")

# --- whose fact is it, and is it still so? --------------------------------------------------------------

# People whose habits say nothing about this customer's household. Parents are apart: customers shop for them.
_OUTSIDERS = (r"(?:(?:step|grand|great)?-?(?:sister|brother|nephew|niece|aunt|uncle|cousin|grandnephew)s?(?:-?in-?law)?|(?:mother|father|dad|mom)-?in-?law|friend|buddy|pal|neighbou?r|co-?worker|colleague|boss|roommate|"
              r"barber|dentist|teacher|guest|dad|father|grandmother|grandma|grandfather|son-in-law|mechanic|landlady|kid next door|guy|man|woman|lady|people|couple|family|dog|puppy|cat|baby|newborn|toddler|infant)")  # fmt: skip
# A sentence may open with a few words of small talk ("by the way", "not that you asked but") before it gets to whom it is about.
_OPENING = r"(?:(?!i can't|i don't|i have|i need|i've got|my )[\w' ,\-]{0,70}?\b(?:but|that|this|sharing|asked|asking|me|us|yeah|too|fyi|btw|way|know|backstory|secret|picture|before|sentence|information|random|also|case|is|and|so|oh|well|fact|file|story|mentioned|sorry|time|anyway|though|now|here|it|funny|look)\s+)?"
_ABOUT = (rf"(?:my|our|the|a|an|his|her|some|everybody at my)\s+(?:(?!and\b|has\b|is\b|my\b|or\b|to\b|for\b|of\b|with\b|when\b|because\b)[\w\-]+(?:'s)?\s+){{0,2}}?{_OUTSIDERS}s?(?:'s)?\b")
_OTHER_FIRST = re.compile(rf"^{_OPENING}(?:(?:i (?:went to|met|saw|sat (?:by|next to|with)|helped|heard|babysat|dogsat|visited)|we (?:had|visited|met)|watched)\s+)?{_ABOUT}")
_OTHER_THEN = re.compile(rf"(?<![a-z]){_ABOUT}\s+(?:is|was|can't|couldn't|has|had|gets|won't|doesn't|needs|wears|never|always)\b(?:(?!\bi\b|i'm|i've|\bme\b|\bwe\b|\bmy\b).)*$")
_THEIRS = _any(  # said of the customer to set them apart from somebody else, or of something passing by
    r"nothing to do with me", r"not me\b", r"i'm the opposite\b(?!.{0,12}\bno )", r"never had (?:that|this) (?:trouble|problem)", r"no trouble at all", r"not that (?:particular|fussy|picky)", r"mine(?:'s| is| are| come| comes) (?:off|new|fine|ok|working)",
    r"(?:quite |very )?happy with my", r"i couldn't live like that", r"i just had mine\b", r"not complaining", r"(?:light|eat|wear|buy|use|drink) (?:whatever|anything) (?:\w+ )?i (?:want|like)", r"the rest of us\b", r"thank goodness i own", r"just do my own",
    r"(?:glad|thankful) it's not me", r"gave (?:him|her|it) back", r"in my house we (?:like|love)", r"but (?:i|we) (?:cook|bake|eat|like|love)\b", r"at home it's fine", r"(?:asked|wanted to know) (?:me )?(?:if|whether) .{0,60}\b(?:i |we )?(?:said|told \w+) no\b", r"in a raffle", r"(?:someone|somebody)(?:'s| is) (?:\w+ )?(?:gluten|vegan|allergic|diabetic|celiac)", r"which is where you'll find me", r"wouldn't know which end")
_ALSO_MINE = _any(r"same (?:as|for|with) (?:me|mine|us|her|him)", r"same here", r"were the same", r"me too", r"so (?:am|do|have) i\b", r"on me\b", r"like me\b", r"mine too", r"me neither", r"with me\b", r"we both", r"both of us", r"all of us", r"we all\b", r"runs? in (?:the|our|my)", r"and i both", r"(?:hand|palm)s? .{0,40}bigger", r"is bigger than mine", r"my (?:feet|foot|head|order|hands|back|ears|sneakers|shoes|waist|hips|eyes|skin|mom's|mother's)\b")
_OWN_CLAUSE = re.compile(r"\b(?:and|but|so|because|when|where|while|since|until|me)\s+(?=(?:i|i'm|i've|i'd|we|we're|we've|my|our|mine)\b)")
_ELSEWHERE = _any(r"(?:at|in) (?:the|a|our|my) (?:community|hotel|airport|office|church|library|school|hospital|gym|museum|restaurant|store|shop|parking|dentist)\w*(?! crowd)", r"at work\b", r"at (?:my|the) (?:sister|friend|cousin|neighbor|aunt|uncle)'?s")

# Words that end the fact a sentence is about, and words that end it when the sentence does not state it at the same time.
_ENDED = _any(
    r"forget (?:what|the|that|about)\b", r"disregard\b", r"doesn't apply", r"(?:isn't|aren't|not|no) (?:a |an |much of a )?(?:problem|issue|trouble)s?(?: for (?:me|us))? any ?more", r"is (?:ancient )?history\b", r"(?<!the order )(?:is|are|that's|all) behind (?:us|me)\b", r"i'm sure i (?:bored|told) you", r"off (?:my|the|your) (?:list|file|notes)",
    r"(?<!so )that's (?:all )?over\b", r"i used to (?:tell|ask|complain|write|call)", r"so no more\b", r"free at last", r"took (?:the|my) (?:splint|cast|brace|stitches) off", r"(?:splint|cast|brace|stitches) (?:is|came|are) off", r"i'm out of (?:that|the old)", r"(?:she|he|cat|dog|boy|girl) (?:has )?(?:died|passed)\b", r"(?:surgery|operation)\b.{0,50}(?:wonderful|great|went well|worked|success\w*)", r"remember (?:when|my)\b", r"i know i (?:always )?(?:said|told)", r"last time we (?:talked|spoke)", r"no longer (?:applies|true|the case|a problem|an issue|matters?)", r"you (?:can|may) (?:delete|remove|drop|scratch)",
    r"(?:problem|trouble|thing|phase|rule) (?:is|has) (?:gone|passed)", r"past (?:all that|that(?! one)|the (?:stage|age|phase))", r"outgr[eo]w", r"grown out of", r"okay again", r"(?<!until it )(?<!until )(?:has |have |'s |finally |all )(?:healed|better now|back to normal|fine again)", r"healed up\b(?! after| since i threw)", r"cleared me\b",
    r"(?:is|are) (?:fine|ok|okay|no problem|allowed) (?:again|now)\b", r"(?:i'm|it's|he's|she's) not (?:really |actually )?(?:allergic|sensitive|diabetic|celiac|vegan|allergy)\b.{0,40}\b(?:after all|any ?more)", r"\bcan (?:wear|eat|have|drink|use|stand|take) (?:\w+ ){1,2}(?:again|these days|now)\b",
    r"i don't have (?:to|that|those)\b.{0,60}\bany ?more", r"(?:but )?that was a long time ago", r"used to (?:be|have|need|live|get|take|wear|sleep|buy)\b.{0,60}\b(?:but now|now i|now we|since|not any ?more|these days)\b")
_CANCEL = _any(  # takes back what the sentences just before it named
    r"(?:you (?:can|may|could)|please|could you|just) (?:\w+ )?(?:take|cross|scratch|strike) (?:that|it|those) (?:out|off)", r"you can (?:delete|forget|remove|drop|scratch|ignore) (?:that|it|those)", r"^(?:so |and )?that's (?:all |finally )?(?:over|done|behind us|history)\b", r"(?:that|it) (?:is )?no longer (?:true|the case|applies|matters)", r"that doesn't apply")
_NOT_SO_NOW = _any(
    r"(?:isn't|aren't|not|don't (?:need|have to|worry|mind)|doesn't (?:need|bother|mind))\b.{0,60}\bany ?more\b", r"no longer\b", r"used to\b(?! think| it\b| the\b| say| that).{0,80}\b(?:but|now|until|since|these days)\b",
    r"(?:finally|now|new \w+|since (?:we|i|the) mov\w*|these days|again)\b.{0,70}\b(?:plenty|lots of|so much|great|fine|perfect\w*|reach\w*|fits|has one|have one|whatever i want|for days|nobody minds|doesn't bother|no trouble|\w+ feet of it|excellent)", r"(?:all better|long gone|(?:is|are) gone|went away|cleared up)\b",
    r"in (?:another|a different) state now", r"on my own now")


def _about_others(s: str) -> bool:
    return bool(_THEIRS.search(s)) or bool(_OTHER_FIRST.search(s)) and not _ALSO_MINE.search(s)


def _own_part(s: str) -> str:
    """What a sentence that starts with somebody else goes on to say about the customer: "my friend rents a gown and I ..."."""
    other = None if _THEIRS.search(s) else _OTHER_FIRST.search(s)
    found = _OWN_CLAUSE.search(s, other.end()) if other else None
    return s[found.end() :] if found else ""


# --- the facts --------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Listing:
    """A product as the rules read it."""

    text: str  # title, attributes and details in lower case, apart with "; "
    kind: str  # "category/subcategory"
    title: str
    price: float
    sized: bool

    def has(self, pattern: str) -> bool:
        return re.search(pattern, self.text) is not None

    def of(self, *kinds: str) -> bool:
        return any(k in self.kind for k in kinds)

    def numbers(self, pattern: str) -> list[float]:
        return [float(x.replace(",", "")) for x in re.findall(pattern, self.text)]


def _listing(p: Record) -> Listing:
    facts = [f"{k}: {v}" for k, v in p["attributes"].items() if k not in ("sizes", "colour", "author", "department")]
    return Listing("; ".join([p["title"], *facts, *p["details"]]).lower(), f"{p['category']}/{p['subcategory']}", p["title"].lower(), float(p["price"]),
                   bool(p["attributes"].get("sizes")))  # fmt: skip


_NUM = r"(\d[\d,]*(?:\.\d+)?)"
Rule = Callable[[Listing], bool]
_NEVER: Rule = lambda p: False  # noqa: E731


@dataclass(frozen=True)
class Fact:
    name: str
    group: str
    says: re.Pattern[str]  # the customer's words, true of the customer as they stand
    topic: re.Pattern[str]  # what the fact is about. With words like "no longer" it is over
    noted: re.Pattern[str]  # an agent's note, once it is known to be one
    clash: Rule
    suits: Rule = _NEVER
    two: tuple[tuple[str, str], ...] = ()  # pairs of cues within three sentences, for stories
    ended: re.Pattern[str] = field(default_factory=_any)  # the opposite, said outright
    unless: re.Pattern[str] = field(default_factory=_any)  # words that make `says` mean something else
    shared: bool = False  # true of others at home too, so "my mother" or "my dog" is no reason to doubt


# Clothing and home, by what the listing says ---------------------------------------------------------

_WEAR = ("Clothing & Shoes/", "/Running", "/Cycling", "/Golf", "/Swimming", "/Yoga")
_SHOE = r"\bshoes?\b|sneaker|boots?\b(?! cover)|oxfords|derby|loafer|flats\b|pumps\b|sandal|slipper|clogs?\b|flip flop|cleats"
_FOOD = ("Grocery & Household/Pantry", "/Snacks", "/Coffee & Tea", "/Vitamins")
_ANIMAL_FIBER = r"\bwool|merino|cashmere|mohair|alpaca|lambswool|angora"


def _garment(p: Listing) -> bool:
    return p.of(*_WEAR) and p.sized and not re.search(_SHOE + r"|\bhat\b|fedora", p.title)


def _shoe(p: Listing) -> bool:
    return bool(re.search(_SHOE, p.title)) and p.of("Clothing", "Sports")


def _wool(p: Listing) -> bool:
    return p.has(_ANIMAL_FIBER) and p.of("Clothing", "Bedding", "/Yoga", "Hiking") or p.has(r"merino|" + _ANIMAL_FIBER) and p.of("Kids' Clothing", "Crafts")


def _no_wool(p: Listing) -> bool:
    return p.of("Clothing", "Bedding", "Kids' Clothing") and not p.of("Shoes/Shoes", "Jewelry", "Bags") and p.has(r"cotton|linen|polyester|fleece|acrylic|silk|viscose|nylon|bamboo|rayon|denim|modal") and not _wool(p)


def _natural(p: Listing) -> bool:
    return p.of("Clothing", "Bedding", "Kids' Clothing", "Furniture") and p.has(r"cotton|linen|\bwool\b|merino|cashmere|\bsilk\b|leather|solid (?:oak|maple|wood|walnut|pine|ash)|\bdown\b|denim|alpaca") and not _synthetic(p)


_SYNTHETIC = r"\bsatin (?:bonnet|cap)|polyester|acrylic|\bnylon|spandex, |polyurethane|faux (?:leather|fur|suede)|vegan leather|microfiber|synthetic|plush|\bpvc\b|poly-cotton|cotton-poly|poly-rayon|velvet|fleece"


def _synthetic(p: Listing) -> bool:
    text = re.sub(r"no (?:polyester|synthetics?)|cotton fleece", "", p.text)
    return p.of("Clothing", "Bedding", "Furniture", "Kids' Clothing", "/Running", "/Cycling", "/Golf", "/Swimming", "/Yoga", "Decor", "Nursery") and bool(re.search(_SYNTHETIC, text)) and not p.has(r"tie clips|lamp|frame, ")


def _inseam(p: Listing) -> float:
    return max(p.numbers(rf"{_NUM} in inseam"), default=np.nan)


def _too_short(p: Listing) -> bool:
    if not _garment(p) or p.has(r"\btall\b|unfinished|dragg?|over 6 ft"):
        return False
    return p.has(r"petite|regular (?:length|sleeve|sizing|size)|cropped|short length|knee length|hits at|inseam (?:on|30 in)") or _inseam(p) < 33 and not p.has("shorts")


def _too_long(p: Listing) -> bool:
    if not _garment(p) or p.has("petite"):
        return False
    return p.has(r"\btall\b|floor[- ]length|regular (?:length|sleeve|sizing)|maxi|midi|unfinished|long (?:shirttail|body)|made to drag|below the hip|knee[- ]length|hits at the knee|mid-thigh|\b4\d in long|\d\d in long\b") or _inseam(p) >= 29


def _no_give(p: Listing) -> bool:
    text = re.sub(r"elastic (?:cuffs|side|band)", "", p.text)
    return _garment(p) and not re.search(r"(?<!no )stretch(?!y? of)|elastane|spandex", text) and bool(re.search(r"no (?:stretch|give)|fitted|tailored|slim|rigid|same size|close fit|trim fit|straight (?:from|cut|leg)|snug|race fit|skinny|tapered|bias|flat front", text)) and not re.search(r"\bwrap\b|elastic waist|pull-on|loose|relaxed", text)


def _wide_shoe(p: Listing) -> bool:
    return _shoe(p) and p.has(r"extra[- ]wide|\bwide (?:foot|width|open|walking|slip|work|hiking)|\b[2-6]e\b|roomy|loose fit|extra room|wide, open|stretch knit") and not p.has("no wide sizes")


def _narrow_shoe(p: Listing) -> bool:
    return _shoe(p) and p.has(r"narrow|\bslim\b|snug|\b2a\b|locked-in|extra eyelet")


def _head(p: Listing) -> tuple[bool, float]:
    """Goes on the head, and the largest head it fits in inches: NaN when the listing does not say."""
    if not (re.search(r"\bhat\b|\bcap\b(?! toe)|beanie|helmet|fedora|headset|headphones|bonnet|face mask|costume", p.title) and not p.has(r"in-ear|insoles")) or p.of("Baby", "Bakeware", "Books"):
        return False, np.nan
    cm = [x / 2.54 for x in p.numbers(rf"{_NUM} cm")]
    inches = p.numbers(rf"(?:up to|heads? up to|to) {_NUM} in\b(?! wide)")
    return True, max(cm + [x for x in inches if 18 < x < 28], default=np.nan)


def _tight_on_head(p: Listing) -> bool:
    worn, most = _head(p)
    return worn and not _roomy_on_head(p) and (most < 24.2 or p.has(r"one size|small to medium heads|no give") or np.isnan(most) and not p.has("larger? heads"))


def _roomy_on_head(p: Listing) -> bool:
    worn, most = _head(p)
    return worn and (most >= 24.2 or p.has(r"larger? heads|big[- ]head"))


# Skin, food and air

_NICE_METAL = r"no plated metal|rubber|silicone|titanium|surgical steel|14k|platinum|sterling|nickel-free|hypoallergenic|316l|resin case"


def _cheap_metal(p: Listing) -> bool:
    return p.of("Jewelry") and p.has(r"plated|\balloy|\bbrass|base metal|nickel|gold[- ]tone|silver-tone") and not (p.has(_NICE_METAL) and not p.has(r"plated (?:base|alloy|brass|case)|nickel-plated"))


def _scented(p: Listing) -> bool:
    text = re.sub(r"(?:fragrance|perfume|scent|dye|odor)[- ]free|un-?scented|scent (?:tablet|added) (?:is )?optional|(?:no|free of|not?) (?:added )?(?:fragrance|perfume|scent|lotion,? no (?:perfume|fragrance)|perfume added)[^;]*|low[- ]odor|odorless|no lotion, no \w+|carries no[^;]*|pet odors|odor remover", "", p.text)
    return bool(re.search(r"scent|fragranc|perfum|\bsmells?\b|parfum|eau de|musk|cologne|incense|scented", text)) or p.of("/Fragrance")


def _latex(p: Listing) -> bool:
    text = re.sub(r"latex[- ]free|(?:no|free of|not made with|without)[^;]{0,25}latex|no lotion[^;]*", "", p.text)
    return bool(re.search(r"latex|natural rubber", text))


_WHEAT = r"wheat|barley|\brye\b|\bmalt|farro|\bpasta|noodles|cookies|pretzel|not gluten free|\boats?\b|crackers|\bflour|ramen"


def _gluten(p: Listing) -> bool:
    return p.of(*_FOOD) and p.has(_WHEAT) and not _gluten_free(p)


def _gluten_free(p: Listing) -> bool:
    return p.of(*_FOOD, "/Grills") and p.has(r"gluten[- ]free") and not p.has("not gluten free")


def _sugar(p: Listing) -> float:
    """Grams per serving, NaN where nothing is said and nothing sweet is named."""
    if not p.of(*_FOOD, "/Grills"):
        return np.nan
    grams = p.numbers(rf"{_NUM} g (?:added |cane )?sugar")
    if grams:
        return max(grams)
    if p.has(r"sugar[- ]free|no (?:added )?sugar|zero sugar"):
        return 0.0
    return 12.0 if p.has(r"candy|cookies|sweets|caramel|truffle|chocolate|honey|brownie|syrup|gummies|cane sugar") else np.nan


def _caffeine(p: Listing) -> bool:
    if p.has(r"decaf|caffeine[- ]free|no caffeine|herbal|caffeine removed") or not p.of("Grocery & Household/", "Vitamins"):
        return False
    return p.has(r"\d mg caffeine|\bcoffee\b|\btea\b|matcha|espresso|energy drink|sencha|darjeeling|chai|\bbeans\b|cold brew|\bcola\b")


_FROM_ANIMALS = (r"leather|suede|nubuck|wool\b|merino|cashmere|mohair|alpaca|\bsilk\b|\bdown\b|\bfur\b|feather|beeswax|lanolin|honey|\bmilk|butter|\beggs?\b|gelatin|whey|collagen|\bbeef|chicken|cheese|\bfish oil|cod liver|carmine|"
                 r"\bpearl|bone china|felt\b|cream\b(?=,| and butter)|badger")  # fmt: skip


def _from_animals(p: Listing) -> bool:
    if p.of("Pets/") or p.has(r"certified free of animal|no animal (?:materials|products|leather)|\bvegan\b(?! leather)"):
        return False
    text = re.sub(r"(?:faux|vegan|synthetic|leather-look|imitation) ?(?:leather|fur|suede|down)?|no (?:leather|down|feathers|wool)\b[^;]*|leather-look|leatherlike|down alternative|without down|leather scent|leatherette|cocoa butter|shea butter|peanut butter(?! cup)|folds? down|"
                  r"(?:sits?|lies|lying|turn|cut|fold\w*|pen|lay\w*|back folds) down|badger-style|butter flavor|with water or milk|jersey|cloth|cream cheese|comes down|changing down\w*|felt (?:tip|bases|surface)|water or milk|light milk smell", "", p.text)
    if not p.of(*_FOOD, "Feeding", "Beauty"):
        text = re.sub(r"\bmilk\w*|butter\w*|\beggs?\b|cheese|\bhoney\b|beef|chicken", "", text)
    return bool(re.search(_FROM_ANIMALS, re.sub(r"iris and suede|oud and \w+", "", text)))


_CONTACT = ("/Running", "Cookware", "Bakeware", "/Feeding", "Kitchen Appliances", "Coffee & Tea Equipment", "/School", "Party", "Hiking")


def _plastic(p: Listing) -> bool:
    text = re.sub(r"no plastic[^;]*|plastic[- ]free", "", p.text)
    return p.of(*_CONTACT) and bool(re.search(r"plastic|tritan|polypropylene|\bpvc\b", text)) and not (p.of("/Running") and not p.has("flask|bottle")) and not re.search(r"backpack|ornament|lights|calculator|paper towel", p.title)


# Rooms, walls, wires and hands


def _inches(p: Listing) -> float:
    """The widest side given, for things that stand somewhere."""
    found = p.numbers(rf"{_NUM}(?: in)? wide") + p.numbers(rf"{_NUM} x [\d.]+(?: x [\d.]+)? in\b") + p.numbers(rf"[\d.]+ x {_NUM}(?: x [\d.]+)? in\b") + p.numbers(rf"{_NUM} in (?:long in use|wide)")
    return max(found, default=np.nan)


def _pounds(p: Listing) -> float:
    """What must be carried: the weight stated for the thing itself or its bag, not what it holds."""
    if p.has("lift recliner|power lift"):
        return np.nan
    if p.of("Books & Hobbies/Office", "Crafts", "Fishing", "Swimming", "Pet Health", "Computers", "Strollers") and not p.has(r"cabinet|chair|desk"):
        return np.nan
    text = re.sub(r"(?:holds?|rated for|up to|dogs?|load|capacity|weight_range|range|for|over|under|to)[^;]{0,22}?\d[\d,.]*(?:(?:-| to )\d+)? ?lb\b[^;]*", "", p.text)
    return max((float(x.replace(",", "")) for x in re.findall(rf"{_NUM}[- ]lb\b", text)), default=np.nan)


_BIG_KINDS = ("Furniture", "Storage & Laundry", "Nursery", "School", "Office", "Strength", "Lawn", "Grills", "/Running", "Gaming", "/Yoga", "Musical", "Party", "Pets/Cats", "Pets/Dogs", "Pets/Birds", "Decor", "Bedding", "Toys", "TV &", "Tools", "Fish", "Team Sports", "Cycling")
_FOLDS = r"\bfold(?:s|ing)\b(?! dining chairs)|nest(?:s|ing)|tucks|rolls up|under[- ]bed|flat when|slim|stack|hangs|space[- ]saving"


def _bulky(p: Listing) -> bool:
    if p.has("kitchen island"):
        return True
    if not p.of(*_BIG_KINDS) or p.has(_FOLDS) or p.has(r"blanket|sheet|comforter|duvet|towel|canvas|jigsaw|curtain|wallpaper|\bmat\b|\brug\b|litter|charcoal|stair gate"):
        return False
    return _inches(p) >= 36 or _pounds(p) >= 60 or p.has(r"seats? \d|sectional|arc floor lamp")


def _one_piece(p: Listing) -> bool:
    if p.has(r"in (?:four|two|three|one flat) (?:boxes|box)|flat in one box|folds|rolled in|rolls up|three sections"):
        return False
    whole = p.has(r"(?:arrives|delivered|comes|ships) (?:fully )?(?:assembled|in one (?:piece|crate|box))|one[- ]piece|does not come apart")
    return p.has("kitchen island") or p.of("Furniture", "Storage", "Nursery", "Office", "Appliances", "Strength", "/Running", "Yoga", "Lawn", "TV &", "Grills", "Musical", "School", "Decor") and (whole and (_pounds(p) >= 30 or _inches(p) >= 30) or _pounds(p) >= 100)


def _apart(p: Listing) -> bool:
    return p.of("Furniture", "Storage", "Nursery", "Office", "Bedding", "School") and p.has(r"in (?:four|two|three) boxes|flat in one box|one flat box|assembly required|folds|rolled in")


def _on_the_counter(p: Listing) -> bool:
    return p.of("Kitchen Appliances", "Coffee & Tea Equipment", "Bakeware") and p.has(r"\d ?w\b|in wide|power") and not p.has(r"stores in a drawer|takes no counter|baking sheet|cake pans|refrigerator")


def _drill(p: Listing) -> bool:
    if p.has(r"no (?:screws|drilling|nails)|or (?:with )?the adhesive|adhesive or screws|adhesive (?:pads|plate|back|tabs)|works without screws"):
        return False
    return p.has(r"drill (?:needed|bit included)|screws? (?:in)?to (?:the |a )?(?:wall|studs?|door|banister)|bolts? into|hangs on two screws|screw into|brackets screw|wall plate|wired to the wall|nail hooks|hangs under a cabinet|hardware-mounted|screws? (?:per|and anchors included)|wall[- ]mount(?:ed)?\b(?!ing)")


def _assembly(p: Listing) -> bool:
    return p.has(r"assembly required|some assembly|assembly: |% assembled|bars and front wheel to fit") and not p.has(r"no assembly|arrives (?:fully )?assembled")


def _ready(p: Listing) -> bool:
    return p.has(r"no assembly|(?:arrives|delivered) (?:fully )?assembled|ready to use")


def _outdoors(p: Listing) -> bool:
    if p.of("Clothing", "Hiking", "Books", "Pets/Dogs", "Fishing", "Audio", "Vacuums") or p.has(r"indoor|no yard|windowsill|houseplant|no garden"):
        return p.has(r"outdoor use only") and not p.has("indoors, on")
    return p.has(r"outdoor use only|\byards?\b(?! line)|\blawns?\b|\bpatio\b|garden (?:beds?|paths?|bench|hand|kneeler)|outdoor tap|sits on soil|driveway|outdoors|\bhose\b|pruning|pruner|loppers|raised garden|snow shovel|natural grass") and not p.has(r"cleats|\bcar\b|500 yd")


def _watts(p: Listing) -> float:
    if p.of("Audio", "Phones", "Cycling", "Household", "Car Care"):
        return np.nan
    drawn = p.numbers(rf"draws {_NUM} w\b")
    return max(drawn or p.numbers(rf"{_NUM} w\b(?! equivalent)"), default=np.nan)


def _decibels(p: Listing) -> float:
    if p.has(r"db louder|white noise|smoke alarm|noise cancel"):
        return np.nan
    loud = max(p.numbers(rf"{_NUM} db\b"), default=np.nan)
    if np.isnan(loud):
        loud = 80.0 if p.has(r"\bloud\b(?! rooms)|cannot be switched off|clearly audible|horsepower|peak hp") else 35.0 if p.has(r"\bquiet\b|silent|no fan") else np.nan
    return loud


def _loud(p: Listing) -> bool:
    return _decibels(p) >= 68


def _app(p: Listing) -> bool:
    text = re.sub(r"no apps?\b[^;]*|(?:without|not) (?:an |the )?(?:app|account)[^;]*|app (?:is )?(?:not needed|optional)[^;]*|apps? optional[^;]*|works (?:with|from) the \w+ (?:alone|without)[^;]*|optional app|account to save[^;]*", "", p.text)
    return p.of("Electronics", "Baby", "Office", "Crafts", "Decor", "Pets", "Fishing", "Car", "Cycling", "Running", "Strength", "Health", "Appliances", "Cleaning", "Toys") and bool(re.search(r"\bapps?\b|account|subscription", text)) and not p.has("built-in streaming apps")


def _android_only(p: Listing) -> bool:
    return p.has(r"\bandroid\b|not (?:for|compatible with|pair with) iphone") and not p.has(r"(?:iphone|ios)(?:s)? (?:and|or) android|android and (?:iphone|ios)|any phone|(?<!not )for iphone|not (?:compatible with|for|pair with) android|does not work with android")


def _iphone_only(p: Listing) -> bool:
    return p.has(r"\biphones?\b|lightning (?:plug|cable|port|car)|\bipad\b") and not p.has(r"(?:iphone|ios)(?:s)? (?:and|or) android|for android|android phones|android only|not compatible with iphone|not pair with iphone|any phone|not for iphones|runs android")


def _any_phone(p: Listing) -> bool:
    return p.has(r"(?:iphones?|ios) (?:and|or) android|android (?:and|or) (?:iphones?|ios)|any phone|all phones|most phones") and not _android_only(p) and not _iphone_only(p)


def _old_tv(p: Listing) -> bool:
    if p.has(r"no smart tv needed|optical or|or optical|any tv|older tvs|old and new tvs|\brca\b"):
        return False
    return p.has(r"hdmi e?arc|\bearc\b|needs a smart tv|smart tvs? only|app on the smart tv") and not re.search(r"in (?:.{0,12})?(?:smart )?tv\b|oled|qled", p.title)


def _wifi(p: Listing) -> float:
    """1: needs a strong or a 5 GHz network, 0.5: needs Wi-Fi, 0: does not."""
    if p.has(r"no wi-?fi|without wi-?fi|not use your wi-?fi|no internet|bluetooth, no wi-fi"):
        return 0.0
    if p.has(r"5 ghz|strong (?:wi-?fi|signal)|good reception|\d mbps|wi-?fi 6|needs wi-?fi for most"):
        return 0.5 if p.has(r"2\.4 (?:and|or) 5 ghz") else 1.0
    return 0.5 if p.has(r"wi-?fi|streams|from the cloud") else 0.0


_KNOBS = (r"small(?: \w+)? buttons?|very small|tiny|pin buckle|(?:spring-ring|lobster|folding) clasp|screw(?: |-)?(?:lid|cap|backs)|caps are small|small caps|small screw caps|firm (?:twist|press|squeeze|grip|pull)|hard squeeze|steady squeeze|needs a squeeze|"
          r"child-resistant|press and twist|stiff|push down to|must be held|hold the button down|both hands|two hands|small keys|small dials|hard to pull|butterfly backs|\btweezers\b|trigger|button fly|buckles?\b|dropper|clamp")  # fmt: skip
_EASY = (r"easy[- ](?:on|open|grasp|pull|to (?:grasp|pick|hold|pull|read))|magnetic clasp|no clasp|no fiddling|one hand\b|one-hand(?:ed)?\b|hands-free|easy-to-grasp|arthritis|push-button|big (?:snaps|button|knob|rubber)|no (?:tiny|small) (?:hook|button)|no buttons|large (?:button|raised|lighted)|"
         r"light squeeze|pull apart|snaps instead|pull tabs?\b|weak grips|sore hands|slides over the hand|closes in front|elastic waist|need not hold|handles? .{0,12}easy|hook-and-loop|slip-on")  # fmt: skip


def _fiddly(p: Listing) -> bool:
    return p.has(_KNOBS) and not p.has(_EASY)


_SMALL_PRINT = (r"small (?:type|print|text|numbers?|symbols|on-screen|menu|writing|eyepiece|marks)|small, 0|print is fine|fine (?:print|lettering|line)|tiny (?:parts|dots|zoom|volume|buttons)|text on cards is small|names in small|no numerals|mass market|"
                r"\b(?:0\.96|1\.[0-9]|2\.7|3) in (?:rear |color )?(?:screen|display)|small mirror|lcd with small|dots are 0|(?:7|8|8\.5|9) pt|dense tables|small keys|partly in other languages|labels on the lids")  # fmt: skip
_TINY_VIEW = r"small eyepiece"
_LARGE_PRINT = r"large[- ]print|large (?:digits|black numerals|lit numerals|type|, clear|backlit|raised|colored)|large, clear|large (?:index|numbers)|extra-large numbers|easy to read|easy-read|text enlarges|aloud|1[68] pt|large lit|generous type|big help|magnification|bold line|icons larger|amplified"

# Dogs, cats and children


def _dog_pounds(p: Listing) -> float:
    """The heaviest dog the thing is for. NaN where nothing is said."""
    found = p.numbers(rf"(?:dogs?|breeds?|xl|up to|holds)[^;]{{0,30}}?(?:\d+ (?:to|-) )?{_NUM} lb") if p.of("Pets/Dogs", "Pet Health") and not p.has(r"\bcats?\b(?!.*dogs)") else []
    if not found and p.has(r"\bmedium\b|small and medium|small breed"):
        found = [50.0]
    text_max = p.numbers(rf"(?:to|-) ?{_NUM} lb")
    return max([x for x in found + (text_max if found else []) if x > 3], default=np.nan)


def _small_for_dog(p: Listing) -> bool:
    if p.has(r"dog food|dry food|biscuits|pads\b") and not p.has(r"small breeds?|small bites|puppy (?:dry )?food"):
        return False
    return p.of("Pets/Dogs", "Pet Health") and (_dog_pounds(p) < 90 and not p.has(r"over \d+ lb|large breed|per 30 lb") or p.has(r"\bmedium: |small breeds?|small bites|puppies|24 in|collar 14"))


def _chewable(p: Listing) -> bool:
    return p.of("Pets/Dogs") and p.has(r"plush|squeak|\brope\b|not for (?:aggressive|dogs that)|not a chew|\bbed\b|fleece|polyester|leash and collar|harness|frays|foam|coat") and not _chewproof(p)


def _chewproof(p: Listing) -> bool:
    return p.of("Pets/Dogs") and p.has(r"chew-proof|indestructible|power chew|tough chewers|strong jaws|strong chewers|solid (?:rubber|natural rubber|nylon)|aggressive chewers from|tear-resistant")


def _new_to_cat(p: Listing) -> bool:
    return p.of("Pets/Cats") and p.has(r"variety|assorted|four flavors|introduce|mix (?:in|with)|switch gradually|new food|covered|top-entry|self-cleaning|closed on all|fountain|pellets|tofu|hammock|tunnel|puree|grain[- ]free|tree|shelves|ball track|carrier|crystal") and not _same_to_cat(p)


def _same_to_cat(p: Listing) -> bool:
    return p.of("Pets/Cats") and p.has(r"same recipe|recipe unchanged|familiar|ordinary|one flavor|most cats grew up|plain (?:open|clay|scoopable)|any open pan")


def _small_parts(p: Listing) -> bool:
    text = re.sub(r"no (?:loose )?small parts|too big to swallow|nothing to swallow", "", p.text)
    return not p.has("too big to swallow|water-based paint") and p.of("Baby", "Books & Hobbies/", "Party", "/School", "Pets/Dogs") and bool(re.search(r"small parts|small balls|choking|not (?:for children )?under 3|tiny parts|\bbeads?\b|marbles|can be bitten|caps are small|ages 3 and up|age_range: [3-9]|1\d years", text)) and p.of("Baby", "Games", "Crafts", "Party")


def _safe_for_mouths(p: Listing) -> bool:
    return p.has(r"no (?:loose )?small parts|too big to swallow|nothing to swallow|made to be chewed|safe to chew|solid piece|in one piece; from")


_DRESSY = (r"evening|cocktail|\bgala|wedding|formal|black-tie|\bprom|\bparty\b|parties|costume|\bgown|tuxedo|bridesmaid|sequin|recital|special occasion")


def _dressy(p: Listing) -> bool:
    return p.of("Clothing", "Kids' Clothing", "Party") and p.has(_DRESSY) and not p.has(r"lights|dinnerware|game|balloon|\bbands?\b")


def _warm_bed(p: Listing) -> bool:
    return p.of("Bedding", "Underwear & Sleepwear") and p.has(r"\bwarm\b|memory foam|\bfoam\b|fleece|\bdown\b|flannel|plush|heated|fiberfill|polyester (?:fill|satin)|microfiber (?:cover|bedding)|wool|weighted|holds warmth|terry") and not _cool_bed(p) and not p.has(r"\bbras?\b|towel|socks")


def _cool_bed(p: Listing) -> bool:
    return p.of("Bedding", "Underwear & Sleepwear") and p.has(r"\bcool(?:ing)?\b|breath|percale|linen(?!-look)|waffle|light as a sheet|air (?:moves )?through|wicks")


def _hob(p: Listing) -> bool:
    return (p.of("Cookware") and bool(re.search(r"\bpans?\b|\bpots?\b|skillet|wok|cookware|griddle|saucepan|stockpot|dutch|saut", p.title)) or p.of("Coffee & Tea Equipment") and p.has(r"stovetop|moka|burners"))


def _on_induction(p: Listing) -> bool:
    return _hob(p) and p.has(r"induction|magnetic|every stovetop") and not p.has(r"not (?:for|suitable for|heat on) induction|will not heat")


def _big_grip(p: Listing) -> bool:
    return p.has(r"(?:latex|rubber|vinyl|nitrile) .{0,60}; medium\b|medium (?:and|to) large hands|large hands|for medium hands|handles for medium|wide (?:grip|body|1\.75|handle)|\bthick\b(?=.{0,14}(?:grip|handle))|fat rubber|oversized grips|full-size (?:grips?|handle|controller)|1\.7 in wide neck|heavy full-tang|6\.[5-9] in\b|3\.1 in wide|size m\b|firm grip|grip strength") and not _slim_grip(p)


def _slim_grip(p: Listing) -> bool:
    return p.has(r"small(?:er)? hands|slim(?:mer)? (?:handle|body|grip|barrel|,)|slim, one hand|compact grip|small neck|short handle|one extra small|fits in a palm|helps one-handed")


def _two_hands(p: Listing) -> bool:
    return p.has(r"two hands|both hands|two-handed|two people|hold with both|with both") and not p.has(r"\bone hand\b")


_BUYS_SETS = r"\b(?:sheet|towel|bedding|duvet|comforter|pillow)"

# What customers say --------------------------------------------------------------------------------------

_NOT = r"(?:can't|can not|cannot|don't|do not|won't|will not|not|never|no)"
_ILL = r"(?:itch\w*|rash\w*|hives|scratch\w*|blister\w*|welts?|break(?:s|ing)? out|broke out|flares?|red (?:bumps|patch|circle|mark\w*|ring)|swell\w*|swollen|puff\w* up|react\w*|allerg\w*|sores?|weepy|prickly|bumps|infected\w*|clawing|drives me nuts)"
_MOM = r"(?:my (?:mother|mom|ma|mum|moms|mothers)\b(?!-| in law)|\bmom(?:'s)?\b)"

_NONE = r"(?:nobody|none|no one|don't|doesn't|not|no|never|isn't|aren't|without|haven't|hasn't)\b"
_ANDROID_HERE = _any(r"with my android|green bubbles? they|androids? here|use an android|i show up with|we don't have the phone")

FACTS = (
    # --- the body and its clothes
    Fact("wool", "skin",
         _any(rf"(?:wool|merino|cashmere|mohair|lambswool|alpaca|sheep|knit from).{{0,60}}\b{_ILL}", rf"\b{_ILL}.{{0,60}}\b(?:wool|merino|cashmere|mohair|lambswool|alpaca|sheep)",
              rf"\b{_NOT} (?:\w+ ){{0,3}}(?:wool|merino|lambswool|cashmere|sheep|goat)\b", r"wool and (?:me|i)\b|finest \w*wool .{0,40}that's the trouble|scarf .{0,60}over my coat collar|sweater family .{0,60}calamine", r"any sheep or goat|sheep kind|cotton and fleece person|good wool doesn't itch", r"(?:unable to|can't|couldn't) (?:tolerate|stand|bear) (?:\w+ )?wool", r"wool is (?:too|so) (?:scratchy|itchy)",
              r"freeze than wear .{0,20}(?:sweater|knit)", r"scarf .{0,60}never (?:gets near|touches)|turtleneck under any sweater|sweater so it never touches me|sweaters had me scratching", r"no wool\b"),
         _any(_ANIMAL_FIBER), _any(r"wool"), _wool, _no_wool, unless=_any(r"(?:need|use|want|with) the \w+"), two=((r"\bwool|merino|sheep\w*|sweater|knitted|mohair", r"scratch\w*|itch\w*|\bhives|hydrocortisone|rubbing my|clawing|blotchy"),)),
    Fact("synthetic", "skin",
         _any(rf"(?:can't|don't|won't|wouldn't|hate|avoid|not) .{{0,40}}(?:polyester|synthetics?|acrylic|nylon|man-?made fib|plastic (?:clothes|fabric|on my skin))", r"(?:only|just) .{0,30}(?:natural (?:fib|fabric|material)|cotton (?:or|and|,) ?linen)", r"cotton (?:or|and) linen .{0,25}(?:all i|i can live|only|is all)|(?:say|says) cotton or linen",
              r"(?:polyester|acrylic|fake leather|synthetic|manmade).{0,50}(?:sticks to|crawl|drives|shower curtain|notice it|feel it|pick out|by the sound|peel myself|crackles|can't)", r"feel plastic|don't wear plastic|knows? plastic when|plastic on my skin|leftovers in cling wrap", r"nothing synthetic|synthetic stuff|manmade ones", r"give me a shock so i stick to cotton|if it squeaks when i rub",
              r"sixty percent something i can't pronounce", r"bring my own cotton|feeling every sleeve|man-?made ones .{0,20}blind|fingers know plastic|^(?:also )?cotton linen leather|slippery feeling", r"only natural material"),
         _any(r"polyester|synthetic|natural fib"), _any(r"natural (?:fab|fib)|polyester|synthetic|cotton[- ](?:and|or)[- ]linen|manmade"), _synthetic, _natural,
         two=((r"polyester|acrylic|vegan leather|satin feel|\bthread\b", r"melts into|makes a bead|it's plastic|breathe|touching me|until it's off me|reading? the labels"),)),
    Fact("hot_sleeper", "comfort",
         _any(r"\b(?:sleep|run|overheat|sweat\w*|roast)\b.{0,25}\b(?:hot|in bed|asleep|at night|in my sleep|while asleep)\b", r"(?:too|very|so|really|becoming (?:very )?) ?(?:hot|warm) (?:when i sleep|at night|in bed)|too warm when i sleep", r"night sweats|wak(?:e|ing) up (?:soaked|drenched|sweating|with a wet)|awake and sweating|asleep to drenched", r"furnace at night|next to a radiator|sleep in the oven",
              r"cold side|kick (?:off )?the (?:covers|blankets?)|one leg out of the blanket|sheets? .{0,30}(?:changing|damp|soaked)|swap .{0,25}pillowcase|damp right through", r"(?:foam|heavy bedding|fluffy|comforter).{0,50}(?:cook me|wasted on me|oven|closet)", r"fan on my face|window (?:open|cracked) .{0,30}(?:night|sleep|winter|january)|thin cotton sheet", r"bedding that breathes|bed .{0,30}light and cool|spare pillowcase|bare sheet on mine|bathroom tile to cool|like lying next to a radiator", r"in the night i .{0,20}hot"),
         _any(r"\b(?:sleep\w*|hot|sweats?|covers|overheat\w*)\b"), _any(r"\bhot\b|breathable|warm nights|overheat|sleep"), _warm_bed, _cool_bed, ended=_any(r"(?:i'm |i am )always cold|sweats (?:are|have) (?:gone|stopped)"),
         two=((r"wet neck|sweat\w*|covers|t-?shirt", r"mattresses|radiator|heat coming off|slept in her coat|tile to cool"),)),
    Fact("tall", "fit",
         _any(r"\bi'm (?:\w+ ){0,2}?(?:6|six)(?:'| ?ft| foot| feet)[ -]?(?:[2-9]|1[01]|two|three|four|five|six|seven)?\b", r"^(?:very )?tall$|nobody sees where the pants stop|stopped halfway down my shins|\b(?:very|considerably|really) tall\b|\bi'm taller|i am (?:\w+ )?taller|i am (?:a )?(?:very )?tall", r"(?:need|only|get|wear) .{0,30}\btall (?:size|version|length|or long)|\blong or tall sizes|tall sizes? or|doesn't come in (?:a )?tall|needs to be a tall|oblige\w* to order tall",
              r"(?:sleeves?|cuffs?|pants|jeans|hems?|legs?|shirts?|dress|robe)\b.{0,50}\b(?:too short|never reach|don't reach|stop(?:s|ped)? (?:short|halfway)|knee-?length dress|turn into capris|finish always too early|above my (?:wrist|ankle)|ankle length since|untucked|belly|stomach|strip of sock|basically a shirt)", r"arms and legs are (?:really |very )?long|all arms and legs|long (?:body|arms|torso)|most of it is torso|nearly all of it legs",
              r"(?:36|37|38) inch inseam|n inch inseam", r"duck (?:under|in|through)|hit my head on|play basketball|expecting a flood|sleep diagonally", r"(?:touched|reach) my shoes since|bare ankles|kneelength|size up and then .{0,30}(?:tent|short)|(?:sizing up|size up).{0,40}(?:baggy|wider|tent)|only makes it wider", r"whole back is out in the wind|made anything long enough"),
         _any(r"\btall\b|height|long enough"), _any(r"\btall\b|extra length|length you need in sleeves|short regular|come out (?:short|on you)|\bshort\b.*regular"), _too_short, lambda p: _garment(p) and p.has(r"\btall\b|over 6 ft|unfinished"), unless=_any(r"(?:dog|dane|mastiff|vet)\b", r"(?:four|five) (?:foot|feet)", r"(?:never|not) (?:very )?tall")),
    Fact("petite", "fit",
         _any(r"\bi'm (?:\w+ ){0,3}?(?:4|four|5|five)(?:'| ?ft| foot| feet)[ -]?(?:0|1|2|one|two|nothing|ten|eleven|1[01]|tall|nine|9)\b", r"(?:barely|just under|not even|only|under) (?:five|5) (?:feet|foot|ft)", r"\bpetites?\b(?! (?:pressed|wrap|cotton|belted|button|knit|straight|trench))", r"\bi'm (?:very |so |really |pretty )?short\b|i am (?:so |very )?small only|short legs and short arms",
              r"(?:sleeves?|pants|hems?|jeans|skirts?|dress|lengths?|coat|robe)\b.{0,50}(?:drag|puddle|to the floor on me|past my fingertips|cover\w* my (?:whole )?hands?|over my (?:fingers|hands)|walk on|too long for me|full length on me|followed me)", r"(?:take|takes|cut|cuts) (?:\w+ ){1,3}inches off|half my body disappeared|playing dress-up|hem (?:absolutely )?everything|everything i've had shortened|roll(?:ed)? up my waistband|cuffing them|ruined more hems|(?:pin|hem) .{0,20}every pair",
              r"step stool for the|feet don't reach the floor|what a nice dress|knees are at my shins|need (?:it|everything) hemmed|scared of long clothes|taking the hem up"),
         _any(r"petite|short lengths|hems?\b"), _any(r"hems that|petite|shorter cut|long regular|run long|height and the hem"), _too_long, lambda p: _garment(p) and (p.has("petite|cropped") or _inseam(p) <= 27),
         two=((r"hem\b|skirt|length", r"tripped|seamstress|off mine|fall on my face"),)),
    Fact("two_sizes", "fit",
         _any(r"pear[- ]shaped|bowling pin", r"(?:hips|thighs|bottom|rear|down(?:stairs)?|below).{0,60}(?:chest|waist|top|up(?:stairs)?|above|shoulders)\b.{0,40}(?:gap\w*|size|large|small|huge|curtain|loose|tight|apart)", r"(?:waist|top) .{0,50}(?:hips|thighs|rear|bottom)", r"(?:medium|small|narrow|large) .{0,12}(?:on top|up top|for the chest|up is).{0,50}(?:bottom|hips|below|down)",
              r"two sizes (?:apart|bigger on)|buy two sizes of any|two different people|nothing fits me both|no single size", r"need stretch|without (?:some|any) stretch|if it stretches|straight cut .{0,40}never|no give in them|clothes with no give", r"(?:in )?between (?:two )?sizes|(?:right |always )?in between on|between a \d+ and a \d+|between two sizes|chart gives me two|left with neither one|(?:the small one won't zip|too small and the next is too big)",
              r"(?:hips|bottom|thighs) (?:are|is) (?:\w+ )?sizes? bigger|as far as my hips|whichever size i pick|elastic hidden in the waistband|safety pin at the back of the waist|tailor takes in the waist|only thing i can close in both"),
         _any(r"between (?:two )?sizes|in-?between|top and bottom|hips"), _any(r"top and bottom|stretch|fitted cuts|between sizes|closer fit"), _no_give, lambda p: _garment(p) and p.has(r"stretch(?!y? of)|elastic waist|\bwrap\b|relaxed|loose|pull-on|adjusts|drawstring|elastane") and not p.has("no stretch"),
         unless=_any(r"(?:rolls|creeps|rides|slides) (?:down|up)", r"which (?:one|size)"),
         ended=_any(r"(?:one size all over|solid (?:large|medium|small)|plain (?:medium|small|large)|standard (?:medium|large|small)|ordinary size) ?(?:now|everywhere|top|fits)?")),
    Fact("wide_feet", "fit",
         _any(r"\b(?:wide|broad|thick) (?:feet|foot)\b|feet are (?:\w+ )?(?:wide|shaped like bricks|a double wide)|foot is (?:too )?(?:much )?wide|flat wide feet", r"\b(?:extra[- ]?wide|double wide|triple e|2e|3e|4e|6e|e width|\d+ wide|wide (?:width|one|fitting|\d+))\b", r"(?:regular|standard|normal) (?:width|shoes?|last)\b.{0,50}(?:pinch|cut|squash|numb|crush|not accommodate|kid's)", r"shoe .{0,20}(?:doesn't|not) come in wide|only wide shoes|wide ones now",
              r"(?:sides|outside|pinky toe|little toes?).{0,40}(?:hurt|split|flat|crush|seam|first)|crushing the outside|foot hangs over|just so the sides fit|sides pulled out|lost toenails", r"like (?:wearing )?(?:a pair of )?canoes|foot had nowhere to go|(?:room to wiggle|slides right in) and i'm|three straps you can let|boots in the men's section|closes over my foot|pair that some giant stretched"),
         _any(r"wide (?:feet|foot|width|shoes?)"), _any(r"wide|standard width|width you wear"), lambda p: _shoe(p) and not _wide_shoe(p) and (p.has(r"standard|medium|narrow|slim|snug|pointed|\bd width|no wide|sleek|\(b\)|stiff") or True), _wide_shoe,
         two=((r"\bshoes?\b|sneakers|size and a half", r"never been about the length|inch of empty toe|shoehorn"),)),
    Fact("narrow_feet", "fit",
         _any(r"\b(?:narrow|skinny|slim|ballerina) (?:feet|foot|heels?)\b|feet are (?:\w+ )?(?:narrow|skinny)|long and (?:skinny|very narrow)|in (?:a )?narrow width|need a narrow|(?:double|quadruple) a\b|\baa(?:aa)? width", r"heels? .{0,30}(?:slips?|slid\w*|comes? up|popping|lifts?)|feet .{0,20}(?:slosh|slid|swim)", r"cotton balls stuffed|slip-ons fall off me|(?:walk|step) right out of|heel grips|insoles stacked|two fingers beside my foot|(?:foot|feet) (?:was|were|keeps?) sliding|goes flying when i walk|come off on stairs|shoes that stayed on"),
         _any(r"narrow (?:feet|foot|width|shoes?)"), _any(r"closer fit you need in shoes|narrow (?:width|feet)|narrow|heels slip"), lambda p: _shoe(p) and not _narrow_shoe(p), _narrow_shoe,
         two=((r"\bshoes?\b|foot|sneaker", r"elastic straps around|laces .{0,30}(?:tight|loose)|empty .{0,12}toe"),)),
    Fact("large_head", "fit",
         _any(r"\b(?:big|huge|large|extra-?large|enormous|giant) heads?\b|head is (?:\w+ )?(?:big|huge|enormous|large)|head like a bucket|my head is \d+", r"(?:hats?|helmets?|caps?|beanies?|headphones|hard hat|glasses)\b.{0,60}(?:perch|squeeze|largest|biggest|doesn't fit|don't fit|wouldn't come down|last snap|red ring|too (?:small|tight)|never|slid out|stretched|special order|dents|headache)", r"(?:largest|biggest|xxl) .{0,40}(?:hats?|helmets?|goes on my head)|xxl in hats|size \d+ hat|hat size \d+|mine went on the dog|seven (?:and )?(?:in )?(?:five|seven) eighths",
              r"(?:one[- ]?size|onesize)[- ]?(?:fits[- ]?(?:most|all))? .{0,40}(?:never|leave|other guy|hook|stuff|doesn't)|elastic in the back of every beanie|last snap of the cap"),
         _any(r"(?:big|my|large) head|hats?\b"), _any(r"one[- ]?size|headwear|hat size|head size|\bhead\b"), _tight_on_head, _roomy_on_head),
    Fact("small_hands", "hands",
         _any(r"\b(?:small|tiny|little|child-?(?:size|sized)?|child's) hands?\b|hands? (?:are|is) (?:\w+ )*?(?:small|tiny|little)|hands like a child|how small my hands", r"(?:fingers?|thumbs?|hand) (?:\w+ )*?(?:don't|doesn't|won't|can't) (?:\w+ )*?(?:reach|meet|go around|get there|make it|close)|can't (?:reach (?:half|an octave|the)|get my fingers (?:around|over)|close my hand)", r"(?:thick|fat|big|large|full-?size) (?:grips?|handles?).{0,50}(?:turn|slip|tire|drop|awkward|don't work|not possible|beats me)",
              r"extra-?small glove|children's aisle|kids'? (?:gloves|size)|empty finger|cartoon penguins|both hands for a normal mug|short fingers|size of the grip|handle's too thick|palm basketballs", r"glove.{0,60}(?:empty|scarecrow)"),
         _any(r"(?:small|little|tiny|my) hands|grip"), _any(r"smaller hands|large handles|thick grips|compact grip|small hands"), _big_grip, _slim_grip, two=((r"\bhands?\b|fingers?", r"wedding ring|ring is a size|bigger and she loves it|guitar"),)),
    Fact("one_hand", "hands",
         _any(r"\b(?:my|this) (?:wrist|hand|arm|thumb)\b.{0,40}(?:splint|cast|sling|brace|strapped|broke|sprain\w*|surgery|wrapped)", r"\b(?:only|just)? ?(?:got )?(?:one|a) (?:good |working )?hand (?:to work with|right now|for now|only)|one good hand|(?:five|5) working fingers|typing with one hand|over this splint|eating with my left|(?:right|left) one's (?:strapped|wrapped)"),
         _any(r"wrist|both hands|splint|cast\b"), _any(r"wrist|hand being out|one hand"), lambda p: _two_hands(p) or p.has("firm (?:twist|squeeze|press|grip|pull)|hard squeeze"), lambda p: p.has(r"\bone[- ]hand"), ended=_any(r"wrist (?:is|has) .{0,12}(?:good as new|healed|fine)|both hands back|cast (?:is|came) off")),
    Fact("weak_back", "hands",
         _any(r"\b(?:my|the) (?:lower )?back\b.{0,40}(?:hurt|out|mess|bad|injur\w*|surgery|brace|went|killing|slipped|goes)|(?:hurt|threw|injured|put) my back", r"slipped dis[ck]|herniated|dis[ck]s?\b.{0,20}(?:went|slipped)|back brace|bad back", r"(?:not (?:allowed|supposed) to|can't|no|shouldn't|forbidden|mustn't|don't) (?:\w+ ){0,2}?(?:lift\w*|carry|bend\w*|take heavy|unload)\b", r"(?:lifting|heavy things?)\b.{0,30}(?:off limits|forbidden|not allowed)|anything heavy (?:just )?sits",
              r"(?:lift|carry) (?:anything )?(?:more|heavier) than|lift the wrong thing|scared to pick up|can't (?:get down to|lean over|bend)|sleeping in the recliner|socks on lying down|three tries .{0,20}couch|low couch takes me|trash can to the curb|lie on the kitchen floor for an hour|somebody (?:comes )?who can bend"),
         _any(r"my (?:lower )?back\b(?! door| yard)|lifting|heavy things|brace\b"), _any(r"lifting|your back|back injury|allowed to lift"), lambda p: _pounds(p) >= 13, lambda p: _pounds(p) <= 10 or p.has(r"lightweight|weighs (?:under|only|next to)"), ended=_any(r"back(?: is|'s) (?:fine|all better|better)|i can lift|carried my own groceries|lifting like i used to")),
    Fact("arthritis", "hands",
         _any(rf"{_MOM}.{{0,60}}(?:arthritis|arthrosis|knuckles|fingers|grip|hands? (?:are|have|don't)|stiff|swollen|can't (?:open|get|hold|push|turn|grip|pinch)|pinch|twist|jars?\b|lids?\b|zipper)", r"she has (?:arthritis|arthrosis)|my (?:mom|mother)'s buttons", r"(?:arthritis|arthrosis)\b.{0,60}\b(?:mother|mom|her|hands|grip)", r"(?:for|to|behalf of) my (?:mother|mom)\b.{0,40}(?:hands|arthritis|easy to (?:hold|open|grip))", r"i (?:have|'ve got) (?:arthritis|bad hands)|my (?:arthritis|knuckles)",
              r"(?:mother|mom)\b.{0,30}(?:drops a cup|turn her key|with pliers)|(?:she|her) .{0,40}(?:can't hold|won't close|hands don't close|drops a cup|can't thread|fingers will bend|milk with pliers|needs two hands and)", r"stiff lids|little clasps|big handles that she|loosen all the (?:bottle )?caps|tiny button my mother|when i buy something for her i look at the lid"),
         _any(r"my (?:mother|mom)\b(?!-)|mom's|arthritis"), _any(r"\b(?:mother|mom)\b|arthritis"), _fiddly, lambda p: p.has(_EASY), shared=True, two=((r"\bmy (?:mother|mom)\b|mom's", r"hammer|jars\b|pickles|pliers|\blids?\b|(?:small|tiny|little|her|the) buttons|doorknob|earrings in for her|turn her key|clasp"),), unless=_any(r"(?:friend|neighbou?r|cousin|co-?worker|boss)'s (?:mom|mother)"),
         ended=_any(r"assisted living|nursing home|she(?:'s| is)? (?:lives? with my|in a home|passed)|takes care of (?:all )?that(?: now)?")),
    Fact("poor_eyes", "eyes",
         _any(r"\b(?:cataracts?|glaucoma|macular|half blind|legally blind)\b", r"\bmy (?:eyes?|eyesight|sight|vision)\b.{0,50}(?:gone|going|bad|impaired|not good|failing|downhill|worse|started|are now)|how bad my eyes|where (?:we are|i am|we're at) with my eyes|other's not much better", r"(?:can't|can not|couldn't|unable to|hard for me to|never) (?:\w+ )?(?:read|make out)\b.{0,40}(?:small|fine|print|letters|displays?|label|second line|menu|numbers)|can't see (?:small|the (?:letters|numbers))", r"(?:small|fine|tiny) (?:print|letters|type).{0,40}(?:out of the question|can't|hard|blur|no use|not)",
              r"(?:my|a|the|without) magnif\w+|blow it up until|flashlight on and|took my driver's license|everything on a label is a blur|need (?:big|large) (?:numbers|print|letters)|reads? me (?:my mail|the)|instructions could be blank|look(?:s|ed)? the same to me|numbers wore out", r"waved at a mailbox|smiling .{0,20}couldn't tell"),
         _any(r"my (?:eyes?|sight|vision)\b|eyesight|magnif\w+|small print"), _any(r"eyesight|print|your eyes|large numbers"), lambda p: p.has(_SMALL_PRINT) and not p.has(_LARGE_PRINT) or p.has(_TINY_VIEW), lambda p: p.has(_LARGE_PRINT), ended=_any(r"eyes done|can read everything|cataracts out|no more magnif|without glasses|could be a pilot|(?:cataract|eye) (?:operation|surgery).{0,40}(?:read|see)"), unless=_any(r"you can (?:see|feel|certainly)")),
    Fact("cheap_metal", "skin",
         _any(rf"\b(?:nickel|plated|base metal|cheap (?:metal|earrings|rings|jewelry)|costume jewelry|metal (?:frames|case)|belt buckles?)\b.{{0,70}}(?:{_ILL}|raw|ooz\w*|patch|green)", rf"{_ILL}.{{0,60}}\b(?:nickel|plated|cheap (?:metal|earrings)|costume jewelry|button (?:of|on) my jeans|belt buckle|wristwatch|metal frames)", r"only wear (?:titanium|gold|real gold|surgical)|(?:titanium|surgical steel).{0,40}(?:for me|only|fine for)|nickel (?:allergy|square)",
              r"(?:tape|sew|paint)\b.{0,50}(?:button|snap|back of my watch)|ears (?:have expensive taste|swell)|rash from .{0,25}(?:watch|earrings)|every (?:wrist)?watch i tried|piercings closed|oozing spot|blisters under the button"),
         _any(r"nickel|metal|earrings"), _any(r"plated|nickel|titanium|cheap metal"), _cheap_metal, lambda p: p.of("Jewelry") and p.has(_NICE_METAL) and not _cheap_metal(p),
         two=((r"\bears? pierced|earrings|gold studs|watch\b", r"a mess for|healed up|red circle|right under the metal|metal case"),)),
    Fact("latex", "skin",
         _any(r"\b(?:latex|rubber (?:gloves|dish)|natural rubber)\b.{0,60}(?:hives|allerg\w*|react\w*|blister\w*|rash|can't|swollen|welts|serious kind|free|ambulance|not\b)", r"(?:allerg\w*|react\w*|hives|can't touch|blister\w*|swollen|puffed up|bad reaction).{0,60}\b(?:latex|rubber|balloons?)\b", r"\bnitrile\b|no balloons|latex[- ]free|the wrong gloves|without latex", r"frightened of anything stretchy|elastic in .{0,25}(?:welts|hives)"),
         _any(r"latex|rubber"), _any(r"latex|natural rubber"), _latex, lambda p: p.has(r"latex[- ]free|no latex|not made with natural rubber|vinyl|nitrile"),
         two=((r"balloons?|gloves?|allergy bracelet|bandage", r"eyes swollen|speech before|hives|welts|stripes of|print of a hand"),)),
    Fact("scent", "air",
         _any(r"\b(?:scent(?:s|ed)?|fragrances?|perfumes?|cologne|air freshener|smells?|scented|candles?|dryer sheets|incense|body spray)\b.{0,70}(?:migraines?|headaches?|asthma|wheez\w*|chest|splitting|pounding|trigger|sick|inhaler|can't (?:be|come|have|stand)|watering|sets? (?:me|them|off)|not come|out of the house|in bed)", r"(?:migraines?|headaches?|asthma|wheez\w*|inhaler|sick in the head|can't be around|sensitive|hold my breath|get away from|far away from).{0,70}\b(?:scent\w*|fragrance|perfumes?|cologne|smells?|candle|detergent aisle|air freshener|lavender|sprayed|hand cream)\b",
              r"(?:only|need|everything|all|use|be) (?:\w+ ){0,3}?(?:unscented|fragrance[- ]free|scent[- ]free|without smell)|things without smell|smells like nothing"),
         _any(r"scent|fragrance|perfume|smell"), _any(r"scent|fragrance|perfume|smell"), _scented, lambda p: p.has(r"unscented|(?:fragrance|perfume|scent)[- ]free|no (?:fragrance|perfume)|free of fragrance"),
         two=((r"spray\w*|scent\w*|perfume|candle store|lobby|hand cream|freshener", r"inhaler|splitting head|migraines?|head between my knees|wheez\w*|asthma|urgent care|one eye closed"),)),
    # --- food
    Fact("sugar", "food",
         _any(r"\bdiabet\w+|\bdiabetic|blood sugar|sugar disease|insulin|glucose|endocrinologist|\ba1c\b|test strips|type (?:1|2|one|two)\b.{0,20}(?:since|diabet)", r"(?:no|without|avoid\w*|can't (?:have|eat)|must not eat|not .{0,15}buy|haven't bought|don't (?:keep|buy)|watch my|off anything|nothing with) (?:\w+ ){0,3}?(?:sugar\w*|sweets?|candy|confectionery)\b", r"pancreas quit|sugar-?free or salty|sweets don't get past|prick my finger|read the carbs|sensors? on my arm|doughnut|counting units|could put me in the hospital"),
         _any(r"sugar|sweets|diabet\w+"), _any(r"sugar|diabet|sweets"), lambda p: _sugar(p) >= 5, lambda p: _sugar(p) <= 2, shared=True, two=((r"sweets|candy|cake|juice|cookies|soda", r"doctor|blood|nutritionist|diagnosis|paramedics|insulin"),),
         ended=_any(r"(?:my neighbor|he|she) had to give up sugar")),
    Fact("gluten", "food",
         _any(r"\bceliac\w*|\bcoeliac", r"(?:can't|can not|not|no|off|without|avoid|sick from|never|free of) (?:\w+ ){0,4}?(?:gluten|wheat|flour tortilla|regular bread)\b", r"\bgluten[- ]?free\b.{0,50}(?:for me|for life|package|only|diet|certified|has to)|eat gluten[- ]free|certified gluten|(?:has to|must) (?:say|be) (?:certified )?gluten", r"(?:wheat|barley|rye|malt|gluten).{0,50}(?:off the table|don't come in|medical|sick|ruin|not a fad|did that)", r"(?:bread|flour tortilla|croutons?|breading|crumbs|pizza crust|bagels|bun)\b.{0,60}(?:new plate|dream about|sick|days in bed|cost me|in ten years|i miss|ruin)|bring my own (?:bun|bread)|rice flour"),
         _any(r"gluten|wheat|bread"), _any(r"gluten|wheat|barley"), _gluten, _gluten_free, two=((r"wheat|gluten|flour|green beans|crumbs|envelope", r"celiac|bathroom floor|glue and|days in bed|sick|curled up|gastro\w+|scope"),)),
    Fact("caffeine", "food",
         _any(r"(?:no|off|without|can't (?:have|take)|not allowed|give up|gave up|cut out|avoid\w*|quit) (?:\w+ ){0,3}?(?:caffeine|coffee)\b(?! table| maker| machine| cup)", r"caffeine(?:'s| is)? off limits", r"\b(?:only|it's|need|drink|stay with|jar of) (?:\w+ ){0,3}?decaf\b|decaf (?:only|please)|^decaf$|decaf i'm allowed|decaf (?:and|or) herbal", r"(?:coffee|espresso|caffeine|regular stuff)\b(?! table| shop| cup| maker| machine).{0,70}(?:palpitations|heart|flutter|doctor|cardiologist|\ber\b|racing)|(?:my heart|cardiologist|doctor|blood pressure)\b.{0,70}(?:caffeine|coffees?\b(?! table)|decaf)", r"now i drink chamomile|peppermint tea or nothing|orange pot|hot water with lemon|pretend stuff"),
         _any(r"caffeine|coffee|decaf"), _any(r"decaf|caffeine"), _caffeine, lambda p: p.of("Grocery & Household/") and p.has(r"decaf|caffeine[- ]free|no caffeine|herbal|0 mg caffeine"), ended=_any(r"(?:can|back to) (?:\w+ )?(?:real |regular )coffee")),
    Fact("vegan", "food",
         _any(r"\b(?:i'm|i am|i've been|we're|we are|been|went|turned|stay\w*|a) (?:\w+ ){0,3}?vegan\b", r"(?:don't|do not|no|not|never|gave up|stopped) (?:\w+ ){0,4}?(?:anything|products?|nothing|stuff)? ?(?:from (?:an |the )?animals?|animal products?|leather wool|leather or|dead animals|had a mother)", r"(?:no|without) (?:whey|honey|leather|feathers|animal)\b.{0,20}(?:no|or)\b|made of beans|oat milk .{0,40}principle|protein powder is peas|leave it to the bees|(?:belt|shoes|dinner) are all plants", r"look differently at a wallet|glue is made from bones|goose in it|not even honey"),
         _any(r"vegan|animal"), _any(r"vegan|animal"), _from_animals, lambda p: p.has(r"\bvegan\b|no animal|animal materials|faux leather"), two=((r"leather|cheese|bacon|cow|animal\w*|feather", r"stopped eating|farm sanctuary|scratched her behind|gave away|vegan|canvas shoes|canvas boots"),)),
    Fact("plastic", "food",
         _any(r"(?:no|not|don't|never|won't|without|hate|threw out|got rid of|rather than|away from) (?:\w+ ){0,6}?plastic\b.{0,50}(?:food|kitchen|eat|container|meal|near|dinner|cup|tub|storage)", r"plastic.{0,60}(?:near (?:my )?food|leaches|went in the bin|not for food|gets into your food)", r"(?:food|leftovers|kitchen|eat|dinner|lunch)\b.{0,50}(?:in glass|glass (?:steel|jars|or|and)|no plastic|out of one of those tubs|jars)", r"everything .{0,30}(?:glass steel wood|glass and stainless)|spatulas are wood|own (?:tin|steel cup)|lunch .{0,20}clinks|mason jars|old pickle jars|leaches out|gets into your food when you heat|wouldn't use what they sell nowadays"),
         _any(r"plastic"), _any(r"plastic|glass or steel"), _plastic, lambda p: p.of(*_CONTACT) and p.has(r"no plastic|\bglass\b|stainless steel|stoneware|cast iron|carbon steel|beech|olive wood|bamboo|copper|enamel|porcelain|ceramic") and not _plastic(p), two=((r"plastic|tubs|containers?", r"eats? out of|no thank you|leaches|glass\b"),),
         ended=_any(r"(?:i've got|have) (?:\w+ )?(?:old )?plastic (?:containers|tubs)")),
    # --- the home
    Fact("iphone", "devices",
         _any(rf"(?:i|i'm|i've|we|we're|we've|us|our|my|mine|everyone|everybody|all)\b(?:(?!android|coworker|friend|{_NONE}).){{0,60}}\b(?:iphones?|i-phones?|ipads?)\b(?!.{{0,25}}(?:person|won't let|charger here))", rf"(?:our|my|we|every|all|always)\b(?:(?!{_NONE}).){{0,60}}lightning\b(?!.{{0,30}}(?:doesn't|not) fit)", r"(?:small|flat|little) lightning|charges? with lightning|blue bubbles?\b", rf"{_NONE}(?:(?!iphone).){{0,45}}androids?\b(?!.{{0,20}}iphone)", r"no android left|nobody .{0,40}green-?bubble|android (?:things|stuff) (?:are|is) (?:no good|in a drawer|useless)",
              r"^iphones?$|^all iphones?|iphones (?:all of us|in this|exclusively)|everybody else in the house has lightning|half-?eaten (?:fruit|apple)|hand me an android|won't work with an iphone|works on my coworker's android|(?:getting|with) an android (?:we had to|joking)|wouldn't know which end"),
         _any(r"iphones?|apple phone"), _any(r"iphones?(?! person)\b(?<!not having an iphone)(?<!without an iphone)|apple phones?"), _android_only, lambda p: _iphone_only(p) or _any_phone(p), shared=True,
         ended=_any(r"iphones? (?:are|is) gone", r"on android now", r"(?:switched|changed|moved|went) (?:\w+ ){0,4}?to (?:an )?android", r"no more iphones?", r"use an android", r"with my android", r"(?:always said|used to be) .{0,20}iphone"), unless=_ANDROID_HERE),
    Fact("android", "devices",
         _any(rf"(?:i|i'm|i've|we|we're|we've|our|my|mine|all|they|everyone|everybody|every phone)\b(?:(?!iphone|coworker|cousin|uncle|nephew|{_NONE}).){{0,60}}\bandroids?\b(?!.{{0,20}}(?:person|and i'm lost|for me|things are no))", r"been android|green bubble in every|set up for the little robot|come out as mush on my phone|androids? (?:people|house|household|family|here|for (?:\w+ )?years)", rf"{_NONE}(?:(?!android|friend).){{0,45}}(?:iphones?|phone with the apple|lightning cord)\b(?!.{{0,40}}(?:nobody in this family who|there's nobody|person))", r"lightning \w+ (?:doesn't|won't|does not) fit|things made only for iphones|the end of that for us", r"only comes on android|for iphones? .{0,50}androids? here"),
         _any(r"androids?"), _any(r"android|not having an iphone|without an iphone"), _iphone_only, lambda p: _android_only(p) or _any_phone(p), shared=True, unless=_any(r"in a raffle", r"works on my coworker's", r"hand me an android", r"won't work with an iphone", r"no android left", r"(?:have is|all on|have|only|all use) iphones", r"(?:getting|with) an android (?:we had to|joking)"),
         ended=_any(r"(?:switched|gave in|talked|moved|changed) (?:(?!android|from).){0,30}iphones?", r"got iphones", r"i(?:'ve got| have|'m on) an iphone now", r"no android left", r"android stuff is in a drawer", r"iphones? now\b", r"(?:always said|used to be) .{0,20}android"),
         two=((r"iphone (?:charger|person|one)|picture messages", r"none of us|email me|won't let us"), (r"video calls", r"iphone one won't"), (r"offered me his old one|his fancy one", r"same kind|iphone")),),
    Fact("small_counter", "home",
         _any(r"\b(?:counter(?:top)?s?|worktop)\b.{0,60}\b(?:small|tiny|no (?:room|space)|hardly|narrow|cookie sheet|cafeteria|sink takes|foot and a half|two feet|hang over|inches)", r"(?:small|tiny|no|hardly any|little|limited|two feet of|one strip of|no room on my|almost no place on the|foot and a half of|how little) (?:\w+ ){0,3}?counter", r"(?:wide|big|wider) (?:\w+ ){0,3}?(?:machine|appliances?|toaster).{0,40}(?:not|out|can't|put away|no space)|narrow appliances|slim appliances|anything wide just can't",
              r"(?:slow cooker|mixer|microwave|toaster|blender|kettle|coffee maker|sandwiches|cutting board|dough|vegetables).{0,60}(?:on the (?:ironing board|dresser|chair|windowsill|floor|fridge)|on top of the (?:fridge|stove)|over the sink|work in shifts|trade places|in the bedroom|dining table|nowhere)", r"room for a mug and an elbow|board across it|sliding tile puzzles|couldn't put down a dinner plate|on the ironing board|dish rack takes|nothing to stand it on"),
         _any(r"\bcounters?\b|countertop|kitchen"), _any(r"slim appl|counter|next to the sink|appliances"), lambda p: _on_the_counter(p) and not _inches(p) < 11, lambda p: p.of("Kitchen Appliances", "Coffee & Tea Equipment", "Bakeware", "Cookware") and (_inches(p) < 9 or p.has("no counter space|stores in a drawer|slim")),
         ended=_any(r"(?:so much|plenty of|lots of) (?:\w+ )?counter|counters on three sides|kitchen has an island|whatever i want on the counter|counter for days"), unless=_any(r"(?:sandwich|perfume|deli|lunch|front) counter", r"puddle")),
    Fact("small_home", "home",
         _any(r"(?:my|our|whole|this|the|an?) (?:\w+ )?(?:apartment|place|flat|studio|home|house|dorm)\b.{0,40}\b(?:tiny(?! holes)|very small|so small|quite small|really small|shoebox|cozy|feet by)", r"\b(?:tiny|small|one-?room|studio|shoebox) (?:\w+ ){0,2}?(?:apartment|place|flat|studio|home|room|dorm)\b", r"\d+ square f(?:ee|oo)t|next to no space|no (?:room|place|space) for (?:big|anything)|(?:in|only|a) one (?:small )?-?room\b|studio\b.{0,20}(?:no room|cozy|apartment)", r"bed (?:is also|that comes down|hangs)|bike hangs|board that folds down|over the bathtub|climb over the bed|one in one out|a chair has to leave|fold (?:up|flat) or|compact or fold|has to be small|bulky furniture",
              r"(?:my desk is my|bed is my|that's the dining room|turn around and that was the tour|vacuum stands in the shower|one closet|sweaters in the suitcase|had to go out in the hall|stuff along every wall|one more big thing)"),
         _any(r"\b(?:space|room|apartment|studio|place)\b"), _any(r"small apartment|compact pieces|limited space|floor space|small (?:place|home)"), _bulky, lambda p: p.of(*_BIG_KINDS, "Appliances", "Kitchen", "Vacuums") and (p.has(_FOLDS) or _inches(p) <= 32),
         ended=_any(r"plenty of (?:floor|room(?! in the)|space)|lots of room|rooms? (?:are|to) (?:empty|fill)|big(?:ger)? place|two bedrooms|whole upstairs|tiny houses"), two=((r"guests?|yoga|christmas tree|chair|lamp|friends", r"stand in the hallway|has to leave|on the ceiling|on the trash can|laundry basket had to go"),)),
    Fact("narrow_way", "home",
         _any(r"\b(?:stairs|staircase|stairwell|landing|hallway|door(?:way)?|steps)\b.{0,70}(?:narrow|tight|skinny|ladder|makes the turn|stuck|only \d+|\d+ inches|eats furniture|barely wider|sideways|corner|awful)", r"(?:narrow|tight|skinny|awful) (?:\w+ ){0,2}?(?:stairs|staircase|stairwell|hallway|door)", r"(?:2[4-9]|3[01]) inch door|one look at my stairs|nobody wants to climb those stairs|no elevator|walk-?up\b|(?:third|fourth|fifth) floor|flights in a building", r"(?:sofa|couch|loveseat|box spring|table|wardrobe|refrigerator|furniture|bookcase|piano).{0,70}(?:wouldn't (?:go|fit)|through the window|lobby|stairwell|stairs|wedged|said no|went back|second floor|couldn't get|banister|on the curb)", r"has to come in pieces|carry up in parts|comes? (?:in|flat) (?:four parts|a box|pieces)|big (?:things|boxes) .{0,25}(?:get in|get stuck)|one big piece stays"),
         _any(r"stairs|staircase|stairwell|elevator|\bdoor"), _any(r"staircase|stairs|elevator|tight way|comes in parts|in pieces"), _one_piece, _apart, ended=_any(r"wide front door|double doors|one level|movers got the .{0,12}in within")),
    Fact("no_drill", "home",
         _any(r"(?:landlord|lease|rent(?:ing|al)?|super|housing|owner|property manager|management|deposit)\b.{0,90}\b(?:holes?|drill\w*|screws?|nails?|leaves a mark|anything on (?:the|my) walls?)\b", r"(?:landlord|lease|owner)\b.{0,60}\bwalls\b|walls\b.{0,60}\b(?:landlord|owner|lease)\b", r"(?:holes?|drill\w*|screws?|nails?)\b.{0,90}\b(?:landlord|lease|deposit|super\b|management|back to the owner|move out)", r"(?:no|not allowed to|can't|won't let us|not permit\w*|nothing) (?:\w+ ){0,4}?(?:holes?|drill\w*|screws? (?:no|in)|nails?|screw anything|mounted here)\b", r"sticky hooks|suction cups and falls|peel-?off strips|tension rod|stands? (?:on its own feet|or sticks|by themselves)|lean(?:s|ing)? (?:against the wall|because)|freestanding|drill's been in storage|holds on by screws|of my deposit"),
         _any(r"drill\w*|holes?\b|landlord|lease\b|renting"), _any(r"drill|landlord|holes in|without screws|walls"), _drill, lambda p: p.has(r"no (?:screws|drilling|nails)|stands on its own|peel-|peels off|adhesive (?:back|tabs|pads)|suction"),
         ended=_any(r"(?:they're|it's) (?:my|our) (?:own )?walls?|own (?:this one|place|mine)|can drill|i've been drilling|real screws|bought a (?:house|little house|condo)"), two=((r"walls\b|stud finder|shelves|toothpaste|coat rack", r"lease|landlord|what we signed|deposit|walk-through"),)),
    Fact("no_yard", "home",
         _any(r"(?:no|not|don't|isn't|never|without|nor|gave up the|only windows no) (?:\w+ ){0,6}?(?:yard|patio|balcony|terrace|deck|porch|garden|outdoor space|outdoors|fire escape|place outside)\b", r"(?:condo|building|apartment|unit|hallway)\b.{0,60}(?:no (?:outdoor|balcony|yard)|air shaft|that's the whole outdoors)", r"there is no grill|none of the units have|^no outside space|closest i get to a garden|garden is one|windowsill|grass i walk on belongs|for a barbecue we have to|if i want to (?:grill|sit in the sun)|nowhere to go .{0,10}outdoor|anything for outdoors|patio stuff|tomatoes on the radiator|people keep giving me things for the garden|nothing outside that's mine|there is no outside"),
         _any(r"yard|patio|balcony|outdoor|garden|terrace"), _any(r"patio|yard|outdoor|balcony|garden"), _outdoors, lambda p: p.has(r"indoor|no yard|windowsill|houseplant|no garden"),
         ended=_any(r"(?:have|got|has|there's) (?:\w+ ){0,3}?(?:yard|balcony|patio|garden|backyard)\b(?: now| finally| at the new)|half an acre|patio new|apartment has one"), unless=_any(r"herb (?:kit|garden)"), two=((r"mower|seed racks|grill", r"no balcony|every spring|(?:condo|building) with"),)),
    Fact("induction", "home",
         _any(r"(?:our|my|new|an?|on|this|has the|we've got) (?:\w+ ){0,3}?induction\b(?! (?:stock|sauce|pan|pot|fry))|cooktop's induction|coil symbol|cook(?:ing)? on induction", r"(?:magnet|magnetic).{0,60}(?:pans?|pots?|cookware|bottom|stove|fridge)|(?:pans?|pots?|stove|cookware).{0,60}(?:magnet\w*|iron in it|coil symbol|steel or iron)", r"(?:stove|cooktop|stovetop|burner)\b.{0,70}(?:cool to the touch|ignores|only heats|beeps|won't (?:even )?see|glass itself|question mark|wrong pan|flash)", r"aluminum pans do nothing|normal pot is not going hot|paperweight|only two of my pots"),
         _any(r"induction|cooktop|\bstove\b|range"), _any(r"induction|cooktop"), lambda p: _hob(p) and not _on_induction(p), _on_induction, ended=_any(r"back on gas|cooking on gas|regular electric range|any old pan|old (?:apartment|house|place) had an induction|stayed with the old"),
         two=((r"stove\b|saucepan|skillet|cooktop|cast iron", r"magnet|raw egg|paper towel under|still on gas"),)),
    Fact("old_wiring", "home",
         _any(r"\b(?:breakers?|fuses?|fuse box|wiring|circuits?|electricity|(?:my|the|our) electric|outlets?|electrical panel|panel is)\b.{0,60}\b(?:goes|trips?|tripped|blow\w*|ancient|very old|old|full|fifties|landlord|two prongs|everybody fights|limited|one appliance|won't touch|reset|bad|\d+ watts|every week|everything goes off|shout|like me)", r"(?:can't|never|not) run (?:the|two|both|my).{0,40}(?:and|together|same time|at once)|two machines together|hair dryer on lights off|flipping switches|kitchen went dark|rewire the place|one appliance at a time|high wattage|same as .{0,8}wiring|wiring in this house|took out the whole (?:first )?floor|electric is from|won't touch the wiring|\d+ watts on (?:those|the|our) circuits|(?:two|one|few) (?:good )?outlets?\b.{0,30}(?:kitchen|both old)", r"off one power strip|fifteen-?amp|(?:kettle|microwave|toaster|hair dryer|space heater|coffee maker|waffle iron)\b.{0,60}(?:breaker|lights|dark|fuse|never both|overlap)"),
         _any(r"breaker|wiring|electric|outlets?|fuse"), _any(r"outlets|electric|wiring|breaker|fuse"), lambda p: _watts(p) >= 900, lambda p: _watts(p) <= 500, ended=_any(r"proper outlets|breaker hasn't gone|just because i could|rewired|in excellent order")),
    Fact("noise", "quiet",
         _any(r"\b(?:loud|noise|noisy|noises|racket|hum|decibels?|vacuum|motor|blender|machine)\b.{0,70}(?:hurts?|painful|pain|can't stand|sensitive|scream|nauseous|needle|physically|rattles|migraine|before the price|leave the house|can't be in the same room|shouting|ear defenders|earplugs|undo it|won't turn|unused)", r"hyperacusis|noise[- ]sensitive|sensitive to noise|can't (?:stand|bear|support) (?:\w+ )?(?:loud|noise|the racket)|(?:needs?|has) to be quiet|hardly make a sound|concussion", r"\b(?:baby|infant|daughter|she|crib|newborn|little one|month-?old)\b.{0,70}(?:wakes?|sleeps so lightly|hears|naps?\b|pin drops|won't sleep|light sleeper|whisper|rock her|asleep)", r"(?:wakes? (?:up )?(?:if|from|at)|naps? next to|not going to be the one who wakes|floorboards creak|haven't flushed|while she sleeps)",
              r"(?:hums? than|screams at me|quit running the dishwasher|batteries out of half|when somebody runs a blender|ear defenders|foam plugs|dryers in restrooms|baby who hears|rock her back to sleep)"),
         _any(r"noise|loud|quiet|asleep|sleeper|blender|crib"), _any(r"motors|quiet|noise|loud|machines affect|naps|baby waking"), _loud, lambda p: _decibels(p) <= 58, shared=True, ended=_any(r"sleeps like a (?:rock|log)|in preschool now|wonderful sleeper|she(?:'s| is) past all that|never moved|chainsaw next to|sleep through a parade"),
         two=((r"baby|crib|nap\b|newborn|refrigerator|vacuum|leaf blower", r"hum\b|wakes?|pillow over my head|windows up|sweep because|walk to the bathroom like|tiptoes|when the crying started"),)),
    Fact("no_app", "effort",
         _any(r"\b(?:no|don't (?:do|want|like|need|use)|won't (?:have|buy)|not|never|hate|without|refuse to|nothing .{0,20}gets|if it (?:needs|wants)|stay away from) (?:\w+ ){0,8}?(?:an? )?(?:apps?|accounts?|log-?ins?|download\w*|passwords?|profile)\b", r"(?:apps?|account|password|download our app|email before it turns on|login|profile)\b.{0,60}(?:not coming in|back on the shelf|goes back|don't need it|not getting|don't do|boil water|stay away|not for me)", r"doesn't have any of the apps|without their server|button that says on|light has a switch|call me a dinosaur|phone makes calls|a dial and a clock|agree to (?:new )?terms|update his doorbell|without telephone|everything i own has a switch|want to know my birthday|button on a wire|pull-chain", r"company knowing when i'm home|people's data"),
         _any(r"\bapps?\b|accounts?\b|gadgets?"), _any(r"\bapps?\b|\bno-?apps|account they make|app-?free"), _app, lambda p: p.has(r"no app|without an app|no wi-fi|app not needed"), unless=_any(r"(?:tv|television|telly|phones?) .{0,60}no apps"), two=((r"scale|thermometer|lights|lamp", r"their server|made a profile|sitting in the dark|a chain you pull|pull-?chain"),)),
    Fact("no_assembly", "effort",
         _any(r"\b(?:no|don't|do not|hate|won't|never|refuse|quit|done with|if it needs|not) (?:\w+ ){0,7}?(?:assembl\w+|put(?:ting)? (?:\w+ ){0,3}?together|building things|nightstand together|allen key)\b", r"(?:already (?:built|assembled|put together)|fully assembled|ready[- ]built|ready to use|comes? finished|in one piece|come out of the box and be|somebody else can put it together)", r"(?:hex|allen) keys?|(?:see|sight of) a bag of screws|no (?:screws|little bags)$|little bald man|wooden pegs|half a bookcase|leftover screws|four screws left|side b where|fifty-?five minutes .{0,20}nine|(?:hired|price of) (?:a|that) man .{0,20}(?:build|top)|leans to the left|weekend i'm not getting back|upside-?down desk|cried over a dresser|put everything together for me|say the words tv stand"),
         _any(r"assembl\w+|put(?:ting)? .{0,12}together"), _any(r"assembly|put things together|ready-?built|assembled"), _assembly, _ready, two=((r"wardrobe|crib|dresser|bookcase", r"nine hours|didn't speak for|quit building|held the door on|upside down|three in the morning"),),
         unless=_any(r"^(?:does|do|is|are|how|can|will)\b"),
         ended=_any(r"i (?:like|love|enjoy) (?:building|putting)|that's the fun part|put it together upstairs no problem")),
    Fact("old_tv", "devices",
         _any(r"\b(?:tv|television|telly)\b.{0,60}(?:ancient|old\b|older|years old|no apps|no wi-?fi|isn't (?:the arc|smart)|one hdmi|just a tv|antenna|dvd player on top|from (?:19|20)\d\d|the year the|can't do|weighs more than the stand|never replaced)|(?:big )?fat back on it|bought this tv the year", r"(?:old|ancient|uncle's|father's|no smart anything on our) (?:\w+ )?(?:tv|television|set)\b", r"(?:nothing|no hole|nowhere) .{0,30}(?:back there|to plug (?:into|it))|hole in the back that mine|\barc\b .{0,40}(?:mine|not|no)|isn't the arc|mine just says hdmi|volume channel and off|button for streaming|laptop up|comes out of the set and nowhere", r"the set can't do|what the antenna gives"),
         _any(r"tv\b|television|old ports"), _any(r"older tv|television|\btv\b|\barc\b|set you've"), _old_tv, lambda p: p.has(r"older tvs|old and new tvs|any tv|\brca\b|no smart tv needed"),
         ended=_any(r"(?:got|bought) a (?:new|smart) tv|we bought a smart|new tv|old set died|new one has hdmi")),
    Fact("weak_wifi", "devices",
         _any(r"\b(?:wi-?fi|internet|signal|router|modem|connection|network|reception)\b.{0,70}\b(?:terrible|dies|slow|weak|one bar|barely|freez\w*|hardly any|freeze|poor|doesn't (?:reach|make|have)|gives? up|oldest|bad|nothing stays|limited|only|cut\w* out|as far as|one slow band|spot with|somewhere around|2\.4)", r"(?:no|not have|doesn't have|without|gives? up on|only) (?:the |a )?(?:5 ?ghz|5g band|house internet|2\.4)|n ghz|(?:slow|poor|old|weak|terrible|landlord's) (?:\w+ )?(?:wi-?fi|internet|router|box|connection)", r"(?:hallway|driveway|washing machine|stairs)\b.{0,40}(?:to load|signal|tower)|nothing stays (?:connected|online)|slow band|one provider|just the old kind|walked around with a phone in the air|seventy bucks a month for internet|video calls freeze|spinning wheel|wrong with our internet|stops to load|hardly any wi-?fi"),
         _any(r"wi-?fi|internet|signal|router"), _any(r"wi-?fi|24-?only|2\.4|internet|signal|router"), lambda p: _wifi(p) >= 1, lambda p: _wifi(p) == 0 and p.has(r"no wi-?fi|no internet|not use your wi|offline"),
         ended=_any(r"got fiber|wi-?fi'?s? (?:is )?great|new line|both bands|switched companies|wi-?fi at the (?:airport|hotel)|hotel wi-?fi")),
    # --- who else lives there
    Fact("big_dog", "pets",
         _any(r"\b(?:my|our) (?:\w+ )?(?:dog|boy|girl|guy)\b.{0,60}(?:huge|giant|enormous|very big|two seats|whole back seat|extra[- ]?large|like a (?:small )?horse|chin on the kitchen|\d+ pounds|a hundred)", r"\b(?:great dane|mastiff|newfoundland|st\.? bernard|irish wolfhound|giant breed)\b", r"(?:my dog|he|she|him)\b.{0,50}(?:hundred and \w+ pounds|comes with a saddle|taller than my|front half was on it|size of (?:a pony|dog)|feet like coasters|people sit on the floor)", r"giving him the storage room|(?:largest|extra-?large|biggest|xl|xxl) .{0,30}(?:dog|for him|of everything|in dog)|regular sizes in dog|dog on the table anymore she sits|charges me for two dogs|fifty-?pound bags|we've got a giant dog|lie down beside a horse|buy the biggest|suspension .{0,30}dog|dog .{0,60}(?:chiropractor|climb over him)|room for (?:my|the) dog"),
         _any(r"\bdog|\bgiant\b|extralarge|\bbig guy\b"), _any(r"largest size|size of your dog|large dog|big your boy|\bdog\b(?!.*chew)"), _small_for_dog, lambda p: p.of("Pets/Dogs") and (_dog_pounds(p) >= 100 or p.has("giant|large breed|chew-proof cot")), shared=True, two=((r"\b(?:dog|vet|kennel|medium|bed)\b", r"saddle|front half|the rest of him|passed medium|storage room|you have to climb over|when he leans"),),
         ended=_any(r"(?:our|my|the) (?:giant|big guy|big boy|old boy) .{0,20}(?:passed|died|gone)|he died|take xl dog stuff off|lost our big")),
    Fact("chewer", "pets",
         _any(r"\b(?:dog|he|him|puppy|rescue|shepherd|shredder)\b.{0,70}(?:chews? (?:through|everything|like|up)|destroy\w*|shred\w*|ate (?:the|his) (?:leash|beds?)|jaws like|eats? (?:his )?beds|goes through a stuffed|can't break|bolt cutter|doesn't stand a chance)", r"(?:toys?|plush|squeaky|stuffed|squeaker|rope|teddy|dog beds?|dog's bed)\b.{0,70}(?:gone (?:in|before)|fluff|destroy\w*|murdered|record|pieces|sewing|surgery|x-?ray|solid rubber|birthday|chew\w*)", r"pulled a squeaker|strong chewer|(?:solid|hard black) rubber|stop buying things with seams|snowed in the living room|perfectly good mattress until|trail of foam|down to the wood on the dog's|drawer with what's left"),
         _any(r"chew\w*|ate (?:his|her) beds|shred\w*|destroy\w*"), _any(r"chew|gets through a toy|through a toy"), _chewable, _chewproof, shared=True, two=((r"\b(?:dog|puppy|vet|toy|toys|rescue)\b", r"fluff|x-?ray|surgery|squeaker|snowed in|leash on the ride|bare floor|teddy|broom"),),
         ended=_any(r"mellowed|used to be the one with the dog|same stuffed \w+ for a year|about six teeth left|carries his toys around")),
    Fact("fussy_cat", "pets",
         _any(r"\b(?:cat|she|he|her|mine)\b.{0,70}(?:hates? anything new|won't (?:eat|use|touch|have)|would starve|turns? (?:her|his) nose|stops? (?:eating|drinking)|refuses|same (?:\w+ )?food|only (?:eats|accepts|trusts)|fussy|fussiest|picky|particular|new things|not interested in change|trusts one|sniffs it once|next to the box|scared of anything she hasn't|sat with her back)", r"fuss(?:y|iest) (?:\w+ )?cat|(?:different|new|another|wrong) (?:litter|food|flavor|brand|can|bowl)\b.{0,60}(?:cat|she|burying|days|gave up|rug|wouldn't)", r"at it then at me|gone through a closed bag|what (?:she's|he's) used to|one bowl one blanket|cat accepts only|go back to (?:that|what she)"),
         _any(r"cat\b|fussy"), _any(r"\bcat\b|cat's|fussy girl|\bcat being"), _new_to_cat, _same_to_cat, shared=True, two=((r"\b(?:cat|litter|vet|bowl|fountains?)\b", r"when she's hungry|hungry|cereal bowl of tap|graveyard in my|gave each one a look|torn it open|bathtub until|came around|complaint"),),
         ended=_any(r"cat (?:died|passed)|lost our fussy|(?:she's|he's) gone now|passed away|nobody here minds what's in the bowl")),
    Fact("toddler", "child",
         _any(r"\b(?:toddler|two-?year-?old|one-?year-?old|baby|little (?:one|guy)|youngest|son|daughter|he|grandson|kid)\b.{0,80}(?:mouth\w*|swallow\w*|chok\w*|chews? on (?:things|whatever)|tastes? everything|licking|eats? everything|eat a rock|small (?:parts|pieces)|tooth marks|cheeks|sand all over|thinks they're snacks)|tooth marks on", r"(?:small|little|loose|tiny) (?:parts|pieces|buttons?|beads?).{0,60}(?:scared|can't have|no\b|anywhere|around|until he|careful|pull off)|(?:scared|no|can't have|thrown away).{0,40}(?:small parts|small pieces|little pieces|parts you can pull)", r"smaller than a toddler's fist|mouth with legs|refrigerator magnet|could choke on|mouthing things|googly eye|soap he's|ate a crayon the day|fourteen months|in one solid piece"),
         _any(r"small parts|(?:his|her|the) mouth|swallow\w*|ate everything|every little thing on the floor"), _any(r"toddler|little one putting|little boy|small parts"), _small_parts, _safe_for_mouths, shared=True, two=((r"\b(?:our|we|my) .{0,20}(?:toddler|little guy|little one|son|baby|youngest)", r"emergency room|battery cover|swallowed|on my hands and knees|in his mouth|careful about"),),
         ended=_any(r"small parts are (?:okay|fine)|stopped putting|he turned (?:three|four)|coin on the table|past the stage|in preschool now|toys came back out")),
    Fact("partner_veto", "money",
         _any(r"\b(?:ask|asking|permission|discussed?|vetted|vetoed|checking with|okay it with|talk)\b.{0,50}(?:before (?:you|i|we) (?:spend|buy|order)|at home|with my (?:partner|wife|husband|other half)|first and|without asking|agreed)", r"\b(?:partner|wife|husband|other half|better half|the one who asks|somebody in this house|at home|two votes|finance committee)\b.{0,90}(?:expensive|spend|money|costs?|hates surprises|big (?:orders?|for the house)|vetoed|outvoted|firm ideas|sends back|boxed up|pricey|without asking|give me the look|how much)", r"no more big orders|big box on the porch|text the second i spend|no such thing as a surprise with us|gadget usually loses|the rule at home|over a hundred bucks i need permission|packing tape handed to me|looking for the tape gun|thought we'd talked about|when i go over on stuff i hear|without checking with|two votes in this house|sticky note on it that said no|household finance|bring home something for (?:\w+ )?hundred|i'm told it has to go|no sneaking a|skip the negotiation|my partner's agreement|how much was that"),
         _any(r"partner|wife|husband|permission"), _any(r"partner|talk about it|talk at home|surprise that|wife|husband|checking with"), lambda p: p.price >= 150, lambda p: p.price <= 50, shared=True, two=((r"(?:partner|other half|wife|husband|expensive|gadget|surprise)\b", r"that look|the tape\b|never won|can't even say it's unfair|how much was that|small stuff is fine|boxed up"),),
         ended=_any(r"separated|divorced|live alone now|nobody (?:sends my stuff|blinked)|if i want an expensive .{0,30}i get")),
    # --- habits
    Fact("tries_several", "habit",
         _any(r"\b(?:order|buy|get|take|cart)\b.{0,40}\b(?:two|three|several|a (?:few|couple)|couple of|more than one|alternatives|five|versions|four)\b.{0,80}(?:keep|return|send|back|choose|pick|compare|loser|rest)", r"\b(?:keep) (?:one|the (?:best|one|winner))\b.{0,50}(?:rest|return|send|back|others|goes)|most of it's going back|rest (?:go|goes) back|loses goes back|losers go back", r"compare at home|(?:audition|is the fitting room|(?:i|home|compare) side by side|we vote|until there's a winner|sleep on it keep|store come to me|stores come to me|armful|ask the mirror|stack of return labels|number one then number two|one of them was never going to stay|one of them's going home|still got the other two)",
              r"i'll only need one of them|liked one of it|only (?:ever )?going to keep one|coming in and going straight out|order three|ordered three|can't decide from pictures|see which one (?:sits|fits)|in two sizes|how else do you try"),
         _any(r"\btwo sizes|several|a few of"), _any(r"choosing between|more than one to pick|to compare|a few at home|several at (?:once|home)"), lambda p: p.sized or p.of("Bedding") or p.of("Clothing"),
         ended=_any(r"just buy the one|only order one|stopped ordering|can't touch things")),
    Fact("one_event", "habit",
         _any(r"\b(?:wedding|gala|party|reunion|fancy|dressy|event|black tie|costume|photos|reception|toast|special occasion|ball gown|night|the day)\b.{0,90}(?:once|goes back|goes again|send it back|returns?\b|don't plan on keeping|no use to me|tag(?:s)? (?:in|inside|on|tucked)|don't need it|the next day|one night|safety pin|no job|as a loan|the end of it|on monday|never put it on again|comes around once)|(?:formal|dressy|fancy) .{0,40}(?:single occasions?|once\b)", r"(?:tags?|price tag)\b.{0,50}(?:tucked|inside|whole night|spots?|in it|careful|popped out)|free returns .{0,20}(?:cheaper|rent)|cheaper way it's called free returns", r"worn once|wear .{0,25}(?:just )?(?:the )?once\b(?! or| a)|(?:things|clothes) for one night|that one night|where would i wear .{0,40}twice|(?:back|out) .{0,20}like cinderella|leaving on monday|wedding's over it goes|dress up once a year|fancy clothes have no job"),
         _any(r"\bwedding|\bonce\b|event"), _any(r"\bevent\b|occasion|one evening|the once|single"), _dressy, two=((r"wedding|gala|country club|reunion|tux|gown", r"(?:it|dress|suit) goes back|leaving on monday|think of it as a loan|a cheaper way it's called"),)),
)  # fmt: skip

# The same facts by the words that meet in one sentence, in any order: a topic, what is wrong or needed, and somebody of this household.
_MINE = r"(?:i|i'm|i've|i'd|me|myself|my|mine|we|we're|we've|our|ours|us)\b"
_BODY = r"(?:i|i'm|i've|me|my)\b"
_LIMIT = (r"(?:can't|couldn't|won't|wouldn't|never|no|not|none|nothing|don't|doesn't|only|unable|allerg\w*|sensitive|intoleran\w*|too much|too many|worst|hates?|need\w*|must|avoid\w*|away from|refuse|gave up|give up|quit|cut out|told me|doctor|"
          r"trouble|problem|bother\w*|without|bad for|sick|react\w*|free|instead of|any)\b")  # fmt: skip
_BY_WORDS: dict[str, tuple[tuple[str, ...], ...]] = {
    "wool": ((r"wool\w*|merino|lambswool|cashmere|mohair|alpaca|angora", _ILL + r"|allerg\w*|against my skin|on my skin|can't wear|never wear|avoid\w*|stay away", _BODY),),
    "synthetic": ((r"polyester|acrylic|synthetics?|man-?made|nylon|microfiber|natural (?:fib\w+|fabrics?|materials?)", r"can't|won't|never|hate|avoid\w*|only|nothing|stay away|refuse|sweat\w*|skin|stick\w* to", _BODY),),
    "hot_sleeper": ((r"sleep\w*|asleep|at night|in bed|bedding|sheets?|blankets?|pillow\w*|mattress", r"(?:too|so|really|very|always|terribly|awfully|get|run\w*) (?:hot|warm)|sweat\w*|overheat\w*|drench\w*|soak\w*|boiling|hot flash\w*|burn\w* up|melt\w*", _BODY),),
    "tall": ((r"(?<!feet )(?<!foot )tall\b|six[- ](?:foot|feet|two|three|four|five|six|seven)|long (?:legs|arms|torso)|\b6'[2-9]", r"i'm|i am|i've got|i have|my (?:legs|arms|torso|height)|for me|on me"),
             (r"sleeves?|cuffs?|pants?|jeans|trousers|legs|hems?|shirts?", r"(?:always|never|every\w*|regular|normal|standard|most)\b", r"too short|short on me|above my|ankles|not long enough|come up short|ride up")),
    "petite": ((r"short|small person|tiny|petite|five (?:foot|feet)(?: nothing| flat| one| two)?|\b5'[0-2]\b|\b4'\d+", r"i'm|i am", r"hem\w*|sleeves?|pants|length|tall|feet|petite|clothes|dress\w*|legs"),
               (r"sleeves?|pants?|jeans|trousers|hems?|dress\w*|skirts?|coats?", r"(?:always|never|every\w*|regular|normal|standard|most)\b", r"too long|long on me|drag\w*|hemmed|shorten\w*|tailor|roll\w* up|trip\w*")),
    "two_sizes": ((r"suits?|jackets?|tops?|waist|chest|shoulders|upstairs", r"pants|bottoms?|hips|thighs|rear|butt|downstairs", r"(?:one|two|three|different|another|separate) (?:\w+ )?sizes?|sizes? (?:down|up|apart|bigger|smaller)|split a set|different racks", _BODY),
                  (r"in ?between (?:\w+ )?sizes|between (?:two )?sizes|no size (?:really )?fits|half a size", _BODY + "|always|never")),
    "wide_feet": ((r"feet|foot|toes|shoes?|sneakers|boots|podiatrist|bunions?", r"wide|(?<!narrow )widths?|broad|bunions?|[2-6]e\b|ee+\b|squish\w*|squeez\w*|pinch\w*", r"my|i'm|i've|told me|i (?:always|only|need|have|wear|take|can't)"),),
    "narrow_feet": ((r"feet|foot|heels?|ankles?|shoes?|sneakers|boots", r"narrow|skinny|slim|slip\w* (?:off|out)|fall\w* off|slid\w*|stuff\w*|flop\w*|extra insoles?|double socks|two pairs of socks|swim\w*", r"my (?:feet|foot|heels?|ankles?|shoes)|mine|i (?:always|have to|need|wear)"),),
    "large_head": ((r"heads?\b|skull|hats?|helmets?|caps?|beanies?|headbands?|headphones", r"(?:big|large|huge|giant|enormous|wide|xl|xxl|extra-?large) (?:\w+ )?(?:head|skull|hats?|helmets?|noggin)|never fit\w*|don't fit|won't go|too (?:tight|small)|headache|one[- ]size", r"my head|my skull|i've got|i have|i need|i can never|on me|never|fits? me"),),
    "small_hands": ((r"hands?|fingers|thumbs?|palms?|grip", r"(?:small|tiny|little|short|child-?sized?|kid-?sized?) (?:\w+ )?(?:hands?|fingers|thumbs?|palms?)|can't (?:\w+ )?(?:reach|get around|wrap)|too (?:big|wide|thick|fat) for my", _BODY),),
    "one_hand": ((r"hand|wrist|arm|finger|thumb|shoulder|elbow", r"splint|(?:in|a) cast\b|sling|broke|broken (?:hand|wrist|arm|finger)|fractur\w*|operation|sprain\w*|one-?handed|stitches", r"my (?:\w+ )?(?:hand|wrist|arm|finger|thumb|shoulder|elbow)|that hand|told me|i broke"),),
    "weak_back": ((r"my (?:\w+ )?back|spine|spinal|dis[ck]s?\b|hernia\w*|sciatica|hip replacement|knee replacement", r"hurt\w*|pain\w*|surgery|injur\w*|lift\w*|slipped|brace|threw|bad|operat\w*|went out|weigh\w*", r"my|i can't|i'm (?:not|supposed)|told me|i've"),
                  (r"back", r"with this back|back's (?:shot|gone|out|bad|killing)|back is (?:shot|gone|out|bad|killing)"), (r"lift\w*|carry|heavy", r"unable|not (?:allowed|supposed)|can't|mustn't|shouldn't|doctor|physical therap\w*|forbid\w*|nothing over|no more than", r"i|i'm|me\b")),
    "arthritis": ((r"arthritis|arthritic|rheumat\w*", r"my|mother|mom|her|hands|i"), (r"my (?:mother|mom)|mom's|mother's", r"hands|fingers|grip\w*|knuckles|wrists?", r"weak|stiff|hurt\w*|sore|can't|shak\w*|bad|trouble|pain\w*|swollen|not strong")),
    "poor_eyes": ((r"eyes|eyesight|sight|vision|glasses|print|letters|numbers|text|label", r"cataracts?|blur\w*|magnif\w*|half blind|failing|going bad|getting worse|weak eyes|bad eyes|too (?:small|tiny) (?:for me )?to read|large[- ]print|bigger (?:print|letters|numbers)|can't (?:read|see|make out)|poor (?:sight|eyesight|vision)|macular|glaucoma", r"my eyes?|my (?:eye)?sight|my vision|i can't|for me|i need|i have|i've got"),),
    "cheap_metal": ((r"nickel|cheap metal|base metal|plated|costume jewelry|fake gold|earrings|metal", _ILL + r"|allerg\w*|turns? (?:my|me)|green", _BODY), (r"gold|titanium|surgical steel|platinum", r"only (?:thing|metal|wear|ones?)|can only|nothing but", r"never made me|my skin|my ears|wear|on my")),
    "latex": ((r"latex|natural rubber|rubber gloves|balloons", r"allerg\w*|react\w*|hives|rash|can't|avoid\w*|sensitive|swell\w*|swollen|epipen|hospital|blister\w*|free", _MINE),),
    "scent": ((r"scent\w*|unscented|fragranc\w*|perfum\w*|cologne|air freshener\w*|smells?|candles?|incense", r"migraines?|headaches?|asthma\w*|wheez\w*|breathe|sneez\w*|allerg\w*|sensitive|nause\w*|sick|can't (?:be|stand|have|use|tolerate)|have to be|only use|need|chest|lungs", _MINE),),
    "sugar": ((r"diabet\w*|insulin|blood sugar|glucose|a1c|prediabet\w*", _MINE + r"|in (?:the|this) house|household"), (r"sugar\w*|sweets|candy|desserts?", r"doctor|can't have|not allowed|off limits|cut out|had to stop|not supposed to", _MINE)),
    "gluten": ((r"gluten|celiac|coeliac|wheat", r"can't|celiac|coeliac|allerg\w*|intoleran\w*|free|sick|avoid\w*|no\b|never|not allowed|off\b|disease", _MINE),),
    "caffeine": ((r"caffeine|decaf|coffees?(?! table| shop| maker| machine)", r"heart\w*|palpitations|doctor|cardiologist|can't have|not allowed|gave up|had to quit|cut out|off\b|only decaf|of decaf|arrhythmia|blood pressure|pregnan\w*|no more|jitter\w*", _BODY),),
    "vegan": ((r"vegan\w*|animal products?|(?:from|off) (?:an )?animals?|plant-based|animal-free|cruelty", r"i'm|i am|we're|we are|only|never|don't|no\b|nothing|avoid\w*|household|gone|went|years", _MINE),),
    "plastic": ((r"plastic\w*|microplastics?|tupperware|bpa", r"food|eat|drink|kitchen|cook\w*|leftovers|meals?|lunch|dinner|water", r"no\b|not|never|don't|won't|avoid\w*|got rid|threw|instead|stopped|glass|steel|scare\w*|away from", _MINE),),
    "small_counter": ((r"counters?\b|countertops?|worktop", r"tiny|small|narrow|no room|no space|little|barely|hardly|inches|squeeze|cramped|crowded|full|not much|run out", _MINE + r"|kitchen"),),
    "small_home": ((r"apartment|studio|flat\b|(?:my|our|this) place|house|condo|dorm|room", r"(?:is|so|too|really|very|pretty|quite) (?:tiny|small|cramped)|square feet|sq ft|cramped|no (?:room|space)|shoebox", r"my|our|we|i live|i'm in|i rent"),
                   (r"no (?:room|space)|not (?:much|enough|a lot of) (?:room|space|floor)|short on space|tight on space", r"here|home|apartment|place|for (?:anything|big|large|another)|we have|i have")),
    "narrow_way": ((r"stairs|staircase|stairwell|doorway|doorframe|hallway|elevator|landing|walk-?up|front door", r"narrow|tight|steep|spiral|too (?:big|wide)|won't fit|wouldn't fit|doesn't fit|didn't fit|no elevator|sharp turn|stuck|squeeze|inches wide|in pieces|floor walk-?up", _MINE),),
    "no_drill": ((r"drill\w*|holes?|nails?|screws?", r"landlord|landlady|lease|rent(?:ing|al|ers?)?|not allowed|deposit|apartment|building manag\w*|property manag\w*|dorm|super\b|evict\w*", _MINE),),
    "no_yard": ((r"yard|patio|balcony|garden(?! beds?)|terrace|deck|porch|lawn|outdoor space|outside space", r"no\b|not|don't|without|never had|none|lack|wish we had|wish i had", _MINE + r"|apartment|building|condo"),),
    "induction": ((r"induction", r"stove\w*|cooktop\w*|range|hob|kitchen|burner\w*|cook on|plate"), (r"magnet\w*", r"pans?|pots?|cookware|stove\w*|skillet", r"my|our|stick\w*|works?|won't|only")),
    "old_wiring": ((r"breakers?|fuses?|wiring|circuits?|electrical panel|outlets", r"trip\w*|blow\w*|blew|old|overload\w*|ancient|pops?|goes|can't|flip\w*|weak|not enough|original|every time", _MINE + r"|house|building|kitchen"),),
    "noise": ((r"loud\w*|nois\w*|quiet|silent|racket|decibels?", r"can't (?:stand|handle|take|bear|have)|too much for|worst|hurts?|pain\w*|need\w*|look\w* for|sensitive|bother\w*|migraine\w*|autis\w*|tinnitus|hyperacusis|ptsd|anxi\w*|overwhelm\w*|panic\w*|has to be|have to be|wakes?|light sleeper", _MINE),
              (r"baby|newborn|infant|twins", r"wak(?:es?|ing)|light(?:est)? sleeper|naps?\b|sleeps? (?:so |very )?light\w*|woke|hears", r"our|my|we|i\b|the baby")),
    "no_app": ((r"apps?|accounts?|log-?ins?|passwords?|bluetooth setup|smart (?:stuff|things|home|devices?|gadgets?)", r"don't (?:want|do|like|use|need|trust|have)|won't|refuse|hate|never|no more|sick of|without|not (?:signing|downloading|making|installing|putting)|tired of|just want|stay away|privacy", _MINE + r"|need\w* an app"),),
    "no_assembly": ((r"assembl\w*|put(?:ting)? (?:\w+ ){0,4}together|screwdriver|allen wrench|flat-?pack\w*|instructions|sheet of drawings|forty pieces", r"hate|can't|won't|never again|refuse|no patience|not doing|terrible at|hopeless|don't want|no good at|already|taped it shut|not handy|gave up|cried|nightmare", _MINE), (r"build|assemble|put together", r"furniture|shelf|desk|bed|it", r"don't want|by myself|can't|not going to", _BODY)),
    "old_tv": ((r"tv|television|telly", r"(?:is|so|really|very|an|our|my) (?:old|ancient)|older than|years old|no (?:arc|hdmi|smart|optical)|not (?:a )?smart|only has|doesn't have|one hdmi|tube|box set|from (?:19|20)\d\d|out of the ark", _MINE),),
    "weak_wifi": ((r"wi-?fi|internet|router|signal|broadband|connection", r"weak|slow|bad|drops?|dropping|lose|cuts out|dies|2\.4|terrible|awful|spotty|poor|barely|doesn't reach|can't reach|does not go|unreliable|patchy|crawl\w*|dead spots?|freez\w*", _MINE),),
    "big_dog": ((r"dogs?|puppy|mastiff|great dane|newfoundland|bernard|wolfhound|rottweiler|leonberger", r"(?:huge|giant|enormous|massive|very big|too big|biggest|xxl|xl|extra-?large)\b|(?:1[0-9]\d|9\d|8[5-9]) ?(?:lbs?|pounds)|hundred (?:and \w+ )?pounds|nothing in a large|size of a (?:pony|horse|calf|bear)", r"my|our|he|him|he's"),),
    "chewer": ((r"dogs?|puppy|pup\b|he|she|him", r"chew\w* (?:up|through|everything|on everything)|destroy\w*|shred\w*|rips? (?:up|apart)|tears? (?:up|apart|into)|apart|ate (?:the|his|her)|in pieces|stuffing", r"beds?|toys?|plush|ropes?|leash\w*|everything|cushions?|stuffing|couch|squeakers?|cloth", r"my|our|we|we've|i\b|i've|he's|he"),),
    "fussy_cat": ((r"cats?|kitty", r"won't (?:eat|touch|use|go near|have)|refus\w*|picky|fussy|finicky|only (?:eats|likes|uses|drinks)|hates? (?:new|change|anything)|turn\w* (?:up )?(?:her|his) nose|doesn't (?:like|know|trust)|scared of|same (?:food|litter|brand|kind)|particular", r"my|our|she|he"),),
    "toddler": ((r"toddler|son|daughter|grandson|granddaughter|baby|little (?:one|guy|boy|girl)|kid|he|she|year-?old", r"(?:in|into|to) (?:his|her|the|their|its) mouth|swallow\w*|chok\w*|small parts|mouths everything", _MINE + r"|his|her"),),
    "partner_veto": ((r"wife|husband|partner|spouse|fianc\w*|other half|better half|girlfriend|boyfriend", r"spen[dt]\w*|expensive|price\w*|cost\w*|money|budget|pricey|splurg\w*|purchases?|permission|without asking|sign off|approv\w*|veto\w*|over \$ ?\d+|say in", r"my|our|we"),),
    "tries_several": ((r"order\w*|buy|bought|get|pick up", r"two|three|both|several|a few|a couple|a bunch|multiple|more than one|different (?:sizes|colors)", r"keep|kept", r"return\w*|send\w*|back|rest|others?", r"i|i'll|we"),),
    "one_event": ((r"wedding|party|gala|event|occasion|prom|ball|graduation|evening|costume|gown|tux\w*|fancy|elegant|formal\w*|dressy", r"(?:only |just )?(?:for )?(?:one|a single) (?:evening|night|time|day|occasion|event)|(?:just|only|wear it) (?:the )?once|after (?:this|that) (?:i|it)|then (?:i |it )?(?:return|send|goes|bring)|never wear it again|won't (?:wear|need) it again", r"i|i'll|me|my"),),
}  # fmt: skip
# Whole phrases that carry the speaker with them, so nobody else can be meant ("my dad pins me up like a curtain"). They count wherever they stand.
_ALSO: dict[str, tuple[str, ...]] = {
    "wool": (r"take my wool \w+ off", r"clawing at my arms", r"nothing in wool\b", r"borrowed one for exactly one trip", r"skin can't take it", r"lined with silk because", r"lambswool in the state", r"\bi itch from (?:that|wool|merino|it)", r"(?:wool|merino|cashmere) (?:and i don't|doesn't) (?:mix|agree)", r"(?:sweater|scarf|wool|collar)\b.{0,40}(?:raw|on fire|scratching all)"),
    "synthetic": (r"no synthetics cotton", r"plastic material this i feel", r"natural fib(?:er|re)s? (?:exclusively|only)", r"slippery polyester feeling", r"if the label says sixty percent something synthetic", r"feels like silk means it isn't silk", r"natural fabrics only", r"anything but cotton gives me a rash", r"from a blend that didn't say so", r"synthetics feel awful", r"\bonce grew (?:somewhere|in a field)", r"still be plastic and i'm the one", r"all my skin (?:will|can) (?:put up with|take|stand)", r"feel plastic through", r"plastic material i can't have", r"(?:slick|shiny) man-?made stuff", r"plasticky", r"synthetic\b.{0,45}\b(?:touches|touching|against) (?:me|my)", r"wouldn't have them in my own home if you paid me", r"climb out of my skin", r"i only wear (?:natural|cotton|linen)", r"wanted (?:from|it in) cotton\b", r"(?:sticks|crackles) it (?:crackles|sweats|sticks)"),
    "hot_sleeper": (r"warm enough at night to heat", r"too warm for me i sweat every night", r"i sweat every night", r"those (?:tall|hot) ones that cook me", r"in the night i'm (?:\w+ )?hot", r"\bi (?:always )?overheat\b", r"something that breathes", r"ice pack in the pillowcase", r"washcloth .{0,40}sheet into the tub", r"steam coming off", r"whoever invented the comforter", r"human radiator", r"\bi'm (?:always )?(?:too )?hot (?:at|every) night", r"i(?:'m| am) always too hot", r"\bi (?:sweat|cook|boil|roast) (?:a lot )?(?:when i sleep|at night|under|in bed)"),
    "tall": (r"^need long sizes", r"regular lengths? (?:just )?(?:don't|doesn't) go far enough", r"on somebody half a foot shorter than me", r"arms legs and torso", r"i've got (?:\w+ ){1,2}inches on (?:anybody|everybody|everyone)", r"\bmy height (?:turns|makes|means)", r"\bi'm (?:nearly |almost |over )?(?:6'?[2-9]|six feet \w+)\b.{0,40}\b(?:most|so there's|and|nothing|everything)", r"cut for someone of ordinary height", r"\bi'm (?:almost |nearly |over )?two met", r"feet \w+ (?:inches tall|i depend)", r"built like a ladder", r"turned out to be belly shirts", r"pants in (?:a )?3[5-9] long", r"in length (?:i was|it's|it was) about \w+ inches short", r"nothing off the rack ever (?:reaches|covers)", r"hands me down everything and none of it reaches"),
    "petite": (r"it hits me at mid-thigh", r"i'm small only", r"regular lengths? (?:swallow|do that to|are too long|is too long|drown)", r"\bi'm (?:only )?(?:1|one) met(?:er|re) (?:\d\d|fifty|forty|and a half)\b", r"woman one met(?:er|re) (?:fifty|forty|\d\d)", r"made for small persons", r"pins me up like", r"half a foot too much", r"nothing off the rack ever stops at my ankles", r"what she cuts off mine", r"\bi'm (?:tiny|small|short) and (?:it's|they're|everything)", r"\bi'm (?:4'?1[01]|5'?[0-2]|four-?(?:ten|eleven)|five-?(?:one|two|nothing)|five feet)\b", r"cut half of it off", r"couldn't find my hands", r"clothes at five feet tall", r"normal length is too long", r"i'm small regular", r"i trip on it", r"petite sizes for (?:anything|everything) i"),
    "two_sizes": (r"anything trim or tailored ends in tears", r"one half of me fits the other half doesn't", r"my body isn't one size", r"ask him to split a set", r"digs in below or stands away from me on top", r"my suits come from two different racks", r"stuck between an? \w+ and an? ", r"if it doesn't (?:stretch|give) it doesn't fit", r"one size up top and", r"one for each half of me", r"wouldn't meet in the other", r"when i buy anything without stretch", r"(?:has|have) to have stretch in it", r"hips are their own size", r"two sizes in one\b", r"i have always two (?:different )?sizes", r"always two different sizes", r"i fall right between", r"half's an? \w+ and my bottom", r"sizes bigger on the bottom", r"needs to give somewhere", r"up and i've tried down"),
    "wide_feet": (r"skinny feet and mine are wide", r"it's the width with me", r"fold(?:s|ed)? out over the sides", r"\d+ long and about an? \d+ across", r"feet spill (?:out )?over", r"holes unlaced on every shoe", r"sides reach around my foot", r"come in a wide or", r"sides of my feet like", r"with a shoehorn and", r"on me they're snug", r"feet are a [2-6]e", r"shoes in [2-6e]?e\b", r"no space for (?:the|my) toes"),
    "narrow_feet": (r"my feet are very thin", r"my foot is very thin", r"straps around the middle of my foot to keep them on", r"my foot leaves without", r"not enough of me to fill", r"long (?:thin|skinny|narrow) feet", r"hold(?:s)? me about as well as a bucket", r"clop like a horse", r"that hold a narrow foot", r"slides around in a (?:normal|regular)", r"rulers long and skinny", r"when i step out of a shoe", r"loafers that come in narrow|shoes in narrow"),
    "large_head": (r"head was too big for every", r"if it goes on my head it has to", r"my head's \d+ inches", r"circumference of my head", r"my head was too big for every", r"my head's (?:just )?too big", r"heads too big for one-size", r"on the back of my head like a bonnet", r"inches just above the ears", r"meant for a regular head", r"one size fits (?:all|everybody|most) except me", r"my head's (?:\w+ )?(?:huge|big|enormous)", r"on top of my head like a lid", r"measured it twice and called", r"i'm a 2[4-7](?: and a half)? inch\b", r"anything labeled one size i leave"),
    "small_hands": (r"two of my fingers have nowhere to go", r"get my hand(?:s)? around it", r"mine are small and most things", r"have the hand to go around", r"hands are (?:about )?the size of", r"how thick a thing is in the hand", r"fingers twice as long as mine", r"big and sturdy is no use to me", r"can't close my fingers around", r"my hands are tiny"),
    "one_hand": (r"found out you need two hands", r"can't chop an onion", r"surgery on my (?:right|left) (?:wrist|hand|arm)", r"i'm not allowed to grip or twist", r"with both arms i can't", r"till this wrist", r"(?:my|this) (?:wrist|arm|hand)'?s? (?:is )?(?:in a|still in)", r"nothing that takes two hands"),
    "weak_back": (r"can't be low my back's bad", r"heavy articles aren't possible for me", r"moving a dresser and something popped", r"\bi (?:hurt|threw out|pulled) my back", r"what i'd have to pick up myself", r"my back (?:won't|can't|doesn't)", r"weighs next to nothing"),
    "arthritis": (r"work it for her", r"things she can work with her elbow", r"her hands are what i go by", r"she's the one i'm buying for these days", r"because her hands hurt", r"use her teeth on a", r"her fingers (?:won't|don't|can't) (?:bend|twist|pinch|close).{0,40}(?:so i do|any ?more|$)", r"i do her earrings", r"my mother can't do buttons"),
    "poor_eyes": (r"my eyes are weak", r"neighbor reads me the clues", r"not going to see it", r"eye doctor asked me", r"to read on it has to be large", r"\bi've got (?:poor|bad|weak) (?:sight|eyes|eyesight)", r"my (?:eye)?sight(?:'s| is|s) (?:poor|bad|weak)", r"read me the settings", r"didn't think of people like me", r"must know the size of the print", r"i can't read (?:the )?(?:little|small|tiny)"),
    "cheap_metal": (r"it's the nickel", r"the nickel gets to my skin", r"i've got a tube of cortisone", r"my belt collection isn't a fashion", r"actual gold or steel", r"my skin finds the cheap", r"my (?:neck|finger|wrist|ear)s? turns? (?:green|black|red)", r"nickel turns it", r"earrings without nickel", r"cheap metal gives me"),
    "latex": (r"from latex i get", r"before anything rubbery comes into the house", r"no latex (?:or .{0,20})?for me", r"rubber makes my (?:throat|hands|skin)", r"i (?:can't|don't) (?:touch|wear|use) (?:latex|rubber)", r"\bi swell up from latex"),
    "scent": (r"perfumed? things do that to me", r"(?:smell|scent|perfume) .{0,8}and i don't mix", r"from perfume i (?:get|have)", r"whoever picked that scent", r"(?:perfume|scent|smell) .{0,30}(?:pain in the head|i can't have it in the house)", r"reacted to the (?:smell|scent)"),
    "sugar": (r"counts every gram of sugar we", r"meter the pen", r"sharps box", r"walk past the cake", r"glass of juice does to me", r"diabetic at this table", r"we(?:'ve got| have) diabetes", r"diabetes in (?:the|my|our|this)? ?house"),
    "gluten": (r"if there's wheat because i'm the one", r"the one who ends up on the floor", r"flour will put me on the floor", r"bite of regular bread and i", r"i've got celiac", r"we(?:'ve got| have) celiac"),
    "caffeine": (r"as long as it doesn't wake my heart up", r"miss the ritual more than the kick", r"that orange pot", r"no caffeine for me", r"(?:doctor|cardiologist)(?:'s| has|) .{0,25}spies", r"i (?:can't|don't) do caffeine"),
    "vegan": (r"can't have a creature on my", r"it's plants to eat", r"^not vegan$", r"creature on my conscience", r"anything that had a mother", r"if an animal was involved", r"off or out of an animal", r"animal to have paid for my", r"an animal died for that", r"you're vegan and", r"without a single goose"),
    "plastic": (r"every plastic thing i cook with", r"trying to stop buying plastic", r"started with the plastic water bottles", r"if any of it(?:'s| is) plastic", r"soup in a plastic tub", r"gave up plastic", r"grandmother kept it in glass", r"nothing made of plastic should touch", r"no plastic near my food", r"i don't let plastic near", r"replacing my kitchen one piece"),
    "iphone": (r"android accessories are of no use", r"now it's (?:all )?iphones?", r"it's iphones all of them", r"iphones all around so it should", r"it should go with those iphones", r"has to work with iphones", r"it's iphones all of them", r"hand-me-downs are iphones", r"map with the little blue dots", r"by holding the phones together", r"iphones there wasn't one it was any use with", r"none of the phones at my house could", r"iphone family", r"iphones in this house", r"at home we have (?:all|only) iphones?", r"(?:ours|they're|mine) (?:are |is )?all lightning", r"switched the whole family to iphones", r"(?:we've|we have|i've) (?:all |only )?got (?:only )?iphones"),
    "android": (r"now i'm the android person", r"\d* ?androids so i need it", r"now it's (?:\w+ )?androids", r"swap pictures and i stand there", r"doesn't do that with theirs", r"androids all around at our", r"android phones and that's what we all", r"show up with my android", r"get it in the app store for iphone", r"for iphones and we don't have one", r"anything for an iphone is for my", r"only one at my office with an android", r"work with my android", r"(?:switched|changed|moved) from iphones? to android", r"we have only android", r"use an android", r"before i had iphone now i have android"),
    "small_counter": (r"^\d+ inches of counter", r"not on my counter$", r"one short stretch of counter", r"width is everything", r"all the counter (?:i've got|there is|we have|i have)", r"couldn't put down a dinner plate", r"could not put down a dinner plate", r"on my counter is no place", r"on the counter only half", r"kitchen without any counter", r"leave me somewhere to cut", r"^no counter space$", r"off my counter because there's so little"),
    "small_home": (r"i live in a shoebox", r"full size of anything is no use", r"my apartment's (?:basically )?a closet", r"used to be a walk-in closet", r"so small i can touch both walls", r"that's how small it(?:'s| is)$", r"two towels and a sheet and there's no room", r"my craft table is also where we eat", r"we had to agree on when to turn around", r"(?:little|small|tiny) apartment but it's", r"live in a studio", r"life in a studio", r"one on the trash can", r"one room one window", r"live along that path", r"feet of free wall in the entire", r"apartment is (?:exceedingly |very )?small", r"does two jobs or it goes", r"between the bed and the dresser", r"i have only one little room", r"just one little room here", r"i (?:only )?live in one room", r"need the floor back at night"),
    "narrow_way": (r"ask how it arrives", r"flights with a sharp turn", r"if it comes whole it isn't coming", r"the turn in my stairs", r"by my door goes nothing big", r"took off the banister", r"stairs (?:at my house |here |are |is )+(?:\w+ )?narrow"),
    "no_drill": (r"counts the nail holes", r"nothing here gets screwed to a wall", r"can't be something you screw in", r"\b(?:i|we) (?:may|can|must) not (?:make|drill|put) (?:any )?holes", r"\bi can't make holes", r"owner forbids it", r"if it needs a drill it's out", r"wanted it without screws", r"landlord checks the walls", r"only if the walls look", r"(?:i'm|we're) not allowed to drill", r"took pictures of every wall"),
    "no_yard": (r"no outside space at all", r"has to live indoors", r"nothing outside my door but", r"there's no outside\b", r"there's no grill\b", r"four walls and a fire door", r"only thing outside my place", r"string lights over a dumpster", r"windows don't even open all the way", r"if it needs sun rain or a hose", r"here (?:is|there's) no (?:garden|yard|balcony)", r"no yard and no (?:porch|balcony|patio)", r"shopping like i still have one"),
    "induction": (r"we've got induction\b", r"(?:hand|palm) flat on the glass and it was cold", r"dead on my stove", r"since we went to induction", r"got the fancy glass stove", r"everything else i owned went to my", r"\bi (?:have|cook on|'ve got) (?:an )?induction", r"our (?:cooktop|stove)(?:'s| is) induction", r"our induction stove", r"magnet off the fridge", r"only works with steel or iron"),
    "old_wiring": (r"(?:^|\b(?:me|you|should know|background) )our wiring'?s old", r"one circuit for the kitchen", r"anything that heats up fast blows", r"gentler it is on the electric", r"it's candles for everybody", r"asking if i did it again"),
    "noise": (r"i bought everything by how quiet", r"whine made my teeth", r"sleeps like she's on guard", r"the quieter the better", r"like a siren to me", r"quietest one wins", r"loud means i won't use it", r"loud machines are more than i", r"leaf blower .{0,40}i sat in my car", r"noise sensitivity", r"hands over my ears", r"i once walked out with wet hands", r"without foam plugs", r"feels like a drill behind"),
    "no_app": (r"too stubborn for passwords", r"won't put an app on my phone", r"with my phone switched off", r"has to go through my phone", r"i don't (?:put those on|do) (?:my phone|apps)", r"don't have any apps and don't want", r"nothing with an app", r"thing with a knob on it"),
    "no_assembly": (r"nothing to assemble please", r"come to me finished", r"until? two on a christmas eve with a screwdriver", r"that's why everything i own came finished", r"out of the box finished", r"everything i own came finished", r"rather have a tooth out", r"how many screws that(?:'s| is) my first", r"i only buy what comes put together", r"refuse to put a nightstand", r"some assembly means all evening", r"has to come assembled", r"\bi don't build\b", r"don't want to build (?:things|furniture)", r"i want it is ready", r"sworn off building", r"i see an allen key", r"words some assembly required", r"a sheet of drawings and taped it", r"garage for two years", r"already a side table", r"fully assembled (?:dresser|desk|bed|table)", r"bags with the letters on them"),
    "old_tv": (r"tv has the red white and yellow", r"it's a dumb tv", r"never replaced the tv", r"no arc one hdmi", r"nothing back there to plug into", r"none of the new holes", r"saying goodbye since", r"no hdmi arc or any", r"(?:set|tv)(?:'s| is) a real old-?timer", r"it belongs in a museum", r"a channel button and a volume button", r"what the antenna gives", r"poking at it waiting for it to", r"laptop around the couch", r"take a picture of it for his wife", r"needs a newer tv than mine", r"we(?:'ve got| have got| have) a faithful old tv"),
    "weak_wifi": (r"our wi-?fi'?s weak and slow", r"the internet gets here tired", r"my whole meeting turns into robots", r"doing payroll from the parking lot", r"right next to the router", r"\bmy wi-?fi(?:'s| is) (?:garbage|terrible|bad|slow|awful)", r"\bour wi-?fi(?:'s| is) (?:weak|slow|bad)"),
    "big_dog": (r"\d{3} lb dog", r"dog's so (?:big|heavy|large) that", r"(?:my|our) dog weighs more than i do", r"\d+ pounds of dog", r"a hundred and (?:twenty|thirty|forty|fifty|sixty)\b.{0,40}(?:filling out|pounds|normal dogs)", r"(?:a )?very large dog\b", r"only the largest size fits him", r"giant dog", r"a pony that barks", r"dog half the size of mine", r"\b(?:he|she|dog)(?:'s| is| was) (?:about |over |nearly )?1\d\d pounds", r"(?:all )?(?:a )?hundred and (?:\w+ )?pounds (?:long|of him|so)", r"dog(?:'s| is|s) as big as a", r"makes a labrador look like", r"horse section at the feed", r"that's how big my dog", r"big my dog is", r"dog is very big", r"\d\d kilo", r"needed a chiropractor", r"a very big dog", r"for a real big dog", r"hold a small horse"),
    "chewer": (r"my dog tears apart", r"the record for a squeaky", r"dog will have it gutted", r"it all ends up in the yard in bits", r"if it's soft at all please just tell me no", r"it'll be dropped sat on and licked", r"survives my dog", r"my dog (?:bites|chews|breaks|destroys|eats|shreds|tears|is breaking) (?:up )?(?:every|all|any)", r"rips up anything soft", r"tears up anything soft", r"he tears everything up", r"(?:his|her) record for a squeaky", r"mine goes through one a day", r"get apart with a saw", r"ear of a plush", r"rope is gone in an evening", r"ends up as fluff", r"never had a soft thing last", r"my dog(?:'ll| will) have it in pieces", r"leash he can't bite"),
    "fussy_cat": (r"cat hates new", r"new things my cat doesn't take", r"that's my cat with anything new", r"cat will have nothing to do with", r"takes any change as an insult", r"whatever's different she boycotts", r"accepts nothing which is new", r"(?:my|our) cat (?:objects to|tolerates|is afraid|hides|hates|won't|is difficult|walks away|runs from|is scared)", r"closer it is to what she already", r"exactly what she's used to she'd"),
    "toddler": (r"small child who puts everything in", r"toddler in the house with a habit of eating", r"it's the size to go in a mouth", r"(?:our|my) (?:\w+ ){0,2}(?:tests|puts) everything (?:with|in) (?:his|her) (?:teeth|mouth)", r"we've got a toddler", r"any object within reach into", r"i've fished out a", r"what's loose what's sharp", r"not two yet and", r"our toddler gets there first", r"small child puts all in the mouth", r"size to end up in a mouth", r"every new thing on my hands and knees"),
    "partner_veto": (r"expense must be agreed with my partner", r"my partner wants a say", r"big purchases ask partner first", r"didn't ask my partner before i bought", r"sent back .{0,60} that way and i've never won", r"big purchases as a couple", r"the big things i'm supposed to", r"we must decide together", r"(?:clear|check|discuss|agree) the price at home", r"must be agreed at home", r"starts a fight here", r"person i live with (?:doesn't|didn't|won't)", r"promised not to spend that much", r"my partner (?:saw the price|wants a vote|said it|reads)", r"partner who reads the", r"rule at home is ask", r"nobody at home would ask", r"keep the peace"),
    "tries_several": (r"made it to the finals", r"always order a bunch", r"one'?s staying and the rest", r"ordered more of them to compare", r"order a handful pick one", r"ordered several with the intention of keeping one", r"order \w+ judges and out of every", r"in two versions maybe three", r"one stays and the others (?:come|go)", r"fashion show at home", r"only one ever stays", r"more than one and return the (?:rest|remainder)", r"with two others to see which", r"get both and keep the better", r"got a few to pick from", r"lost out by a hair", r"send(?: back)? the losers", r"i order a few of the same", r"send back whatever i like less", r"how i shop$"),
    "one_event": (r"one party this year", r"for one party and then", r"clothes get worn once", r"one evening and that's it", r"only need for one night", r"wore it to the (?:wedding|party|gala) and"),
}  # fmt: skip
_ALSO_OVER: dict[str, tuple[str, ...]] = {  # the same, for what is no longer so
    "hot_sleeper": (r"don't overheat at night any ?more", r"not up all night with the sweating", r"sleep (?:cool|cold) now", r"i sleep (?:fine|cool) now",), "poor_eyes": (r"don't need (?:the )?large print", r"a year ago i'd have asked you how big", r"can read again since they did my eyes", r"no large print needed", r"sight has been restored", r"eyesight which was very poor has been restored", r"my eyes are good again", r"then i had both eyes done", r"since the operation i can see", r"can see small things again"), "noise": (r"there was a time i wouldn't run anything", r"lived on tiptoe", r"she'd wake up from that", r"baby used to wake", r"but now she sleeps deep", r"slept through the neighbor's", r"never mind the noise", r"woke up from every sound last year", r"don't need the quietest one", r"you could move furniture around her", r"past waking up", r"sleeps through (?:noise|anything|everything) now", r"i can finally use tools"),
    "toddler": (r"turned three", r"last year it all went in his mouth", r"hasn't put anything in his mouth since", r"only puts food in his mouth these days", r"(?:doesn't|don't) (?:put stuff|take everything|put toys|put things) in (?:his|her|the|your) mouth", r"took all in the mouth now not", r"past the age where", r"now he's bigger and he plays", r"quit eating everything", r"we're through that", r"he handed me a bead", r"went in his mouth .{0,20}(?:last year|back then)", r"if it would fit in his mouth because that's where it went", r"past the stage of putting", r"doesn't put things in (?:his|her) mouth"), "weak_wifi": (r"weak wi-?fi's history", r"got rid of the weak connection", r"we've got fiber", r"finally strong in every room", r"new internet (?:provider|company)", r"changed our internet"), "no_yard": (r"had no (?:balcony|garden|yard).{0,60}(?:but we|now|and now)", r"no yard at the old place", r"(?:garden|yard) of our own at last", r"out on our own lawn", r"old no-outdoor-space thing", r"without a balcony to a porch", r"(?:yard|patio|garden|balcony) (?:at last|now after)", r"big porch and a yard", r"we've got a (?:little )?yard"),
    "no_drill": (r"(?:now they're my walls|own our walls|own the place|my own flat|allowed to drill now|we own this one)", r"ban on drilling", r"never let me put up .{0,40}then we bought", r"lease .{0,40}(?:ran out|is behind us)", r"as i rented i couldn't drill", r"walls are ours", r"i can drill where i want", r"finally put holes in the wall"), "small_counter": (r"tiny counter's gone", r"(?:remodeled|remodel|redid the kitchen|tore the kitchen out)", r"no shortage of counter", r"the old kitchen had", r"used to balance the mixing bowl", r"counter (?:down the whole wall|on three walls)", r"tiny counter any ?more", r"had no counter", r"now there's an island", r"kitchen has counter for days"), "small_home": (r"out of (?:the|that|my) (?:one-room|shoebox|tiny|studio)", r"exchanged the one-room", r"one-room apartment was before", r"the old place was so small", r"my last apartment was so tiny", r"don't show me the compact version", r"we've got a whole house now", r"everything had to fold or go under the bed", r"a house with rooms that only have", r"we've got a house now", r"moved out of the studio", r"now i have a big (?:flat|apartment|house|place)", r"empty living room to fill"),
    "two_sizes": (r"until this year and then i lost", r"i'm not between sizes", r"i was between sizes then", r"formerly a size larger below", r"now take the same size throughout", r"i take one size now", r"one size all over now", r"not two different sizes", r"one size all over now", r"weight's gone and i'm an even"), "weak_back": (r"couldn't (?:pick up|lift) .{0,60}(?:over|heavy is fine)", r"last fall you'd have had to send somebody", r"now i'm lifting and bending", r"i can lift whatever", r"been hauling things around ever since", r"back(?:'s|s| is| has) healed", r"says i can lift again"), "one_hand": (r"spent the winter with my wrist in a splint", r"no more doing everything with one hand", r"came off three weeks ago and i've got my grip back", r"got both hands (?:back|again)", r"wrist has healed", r"splint (?:has been|is) (?:removed|off)", r"both hands again"), "big_dog": (r"big dog(?:'s| is|isn't| isn't) (?:not with us|not living|living any)", r"big dog(?:'s| is) gone", r"gentle giant(?:'s| is) gone", r"little scrap of a thing in his place"),
    "fussy_cat": (r"fussy cat (?:has )?(?:passed|died)",), "iphone": (r"(?:gave up|given up|done with|off|no more) (?:the |its |our )?iphones?", r"held on to my iphone", r"were all on iphones", r"had (?:an iphone for|all iphone)", r"to my old iphone", r"(?:gone|switched|changed) from iphones? to android", r"on android now", r"looked for things that work with an iphone because that's all there was", r"went over to android", r"now i'm the android person", r"has since changed to android", r"(?:switched|changed|moved) from iphones? to android", r"before i had iphone now i have android"), "android": (r"(?:gave up|done with|off|no more) (?:the )?android", r"android's over", r"had androids? (?:until|for)", r"to my old android", r"androids are in a drawer", r"no android phone more", r"(?:switched|changed|moved) from androids? to iphones?", r"had android phones for \w+ years and just got an iphone", r"before i had android now i have"),
    "old_tv": (r"goodbye to our old tv", r"old one without arc is at the dump", r"about my old television is no longer", r"my old tv couldn't take .{0,60}then i got", r"for years i told everybody my tv", r"the new one's got every connection", r"my son picked the new one and it has", r"got a new tv",), "induction": (r"when we had induction", r"(?:gave up|have sold) the induction", r"induction stove (?:went with|we have sold)", r"back to gas", r"for gas again", r"now we cook with gas", r"back on gas",),
    "arthritis": (r"mom died", r"my mother (?:died|passed)",),
    "chewer": (r"doesn't (?:destroy|chew) (?:things |anything )?any ?more", r"he's old now so the parcel",),
    "narrow_way": (r"(?:narrow stairs|staircase|walk-up).{0,60}(?:history|somebody else's problem)", r"moved out of the (?:walk-up|place) with", r"no more third floor", r"had to fold unscrew or roll up", r"there's an elevator here", r"we've got an elevator", r"all ground floor", r"front door you could ride a horse",),
    "partner_veto": (r"nobody has to sign off on the big things any", r"decide on the big things by myself", r"nobody but me decides what stays", r"my money and my living room now", r"nothing over a hundred dollars stayed in this house unless",),
}  # fmt: skip
_NOT_THAT: dict[str, tuple[str, ...]] = {  # sounds like the fact, but is about something else or somebody else
    "wool": (r"really need (?:the )?wool", r"not sure about the", r"don't buy leather wool", r"never bothered me", r"i could sleep in it", r"never bothered me", r"my (?:wool|merino|alpaca|cashmere|mohair)\b", r"vegan", r"no wool trousers yet"),
    "synthetic": (r"my \w+ only wears cotton", r"crinkly plastic", r"really need the", r"after all$"),
    "tall": (r"my brother's the tall one", r"i wear regular", r"the regular length and"),
    "petite": (r"(?:so|very|taller|unusually|considerably|really|too) tall\b(?! (?:sizes|version))", r"taller than", r"never had to think about it", r"hangs like a sack"),
    "two_sizes": (r"the same all the way down", r"knees are at my shins", r"fold up small", r"same size top and bottom"),
    "wide_feet": (r"feet of (?:counter|it)", r"\bfeet long\b", r"square feet", r"not a comfortable wide", r"twelve feet", r"put on any shoe", r"swimming", r"feet are narrow"),
    "narrow_feet": (r"first pair that looks good", r"feet are wide", r"mine are wide"),
    "large_head": (r"larger on the bottom", r"\bhe's got a head", r"ask what he eats", r"looks (?:better|good|fine) on the shelf", r"is every hat good"),
    "small_hands": (r"can palm a basketball", r"he wears an xl glove", r"i can palm", r"thumbs-?ups?"),
    "weak_back": (r"chop an onion", r"two hands for", r"stain on the back", r"bending back", r"flat on (?:his|her) back", r"because of (?:his|her) back", r"no lift$", r"\bwrist", r"regular (?:shirt|lengths?)", r"in my wallet", r"lift the arms", r"envelope said"),
    "arthritis": (r"i just open jars for", r"checking my own eyes"),
    "poor_eyes": (r"(?:brother|sister|friend|cousin|mom|dad|aunt|neighbor) can hardly read", r"checking my own eyes which are fine", r"brother needs large print", r"small print and all",),
    "cheap_metal": (r"i can wear everything",),
    "latex": (r"i blow up all the balloons",),
    "scent": (r"to my \w+ nothing scented", r"can't smell a thing", r"i can't smell a thing", r"(?:information about|i need) the smell", r"to my (?:sister|friend|cousin)"),
    "sugar": (r"i eat all sweet things", r"for my brother not me", r"i eat all sweet", r"glucose meter kit", r"i put sugar on"),
    "gluten": (r"more bread for me", r"more bread for me", r"i use the regular", r"are for my"),
    "caffeine": (r"cousin off coffee", r"told nothing of the sort", r"been drinking his share", r"could take paint off", r"like the real thing"),
    "vegan": (r"so her gifts are too", r"i roast a chicken",),
    "plastic": (r"plastic's fine", r"is in glass or in plastic",),
    "iphone": (r"niece plugged her iphone", r"usb-c and lightning", r"it's the iphone i'm asking about", r"on my android", r"only android", r"nothing but androids", r"end of that for us", r"where's my", r"were due", r"says iphone only", r"nobody in this house has one", r"just got a new iphone"),
    "android": (r"i got rid of the android", r"only talked to androids", r"i've got an iphone", r"everyone here has an iphone", r"turned out to be android", r"^doesn't work with", r"made for the android people", r"item trackers are android"),
    "small_counter": (r"counter's empty", r"at the counter", r"counter at the"),
    "small_home": (r"a gallon covers", r"more space than furniture", r"counter"),
    "narrow_way": (r"come right up to the door", r"leave it (?:by|at) the door our", r"you could drive through", r"no stairs or"),
    "no_yard": (r"garden (?:gloves|center|hose)", r"a window and no plan", r"big plans for the yard", r"the windowsill then", r"sits in our yard", r"not in the (?:garden|yard)", r"coffee on the porch", r"leave it in the yard", r"checked the yard"),
    "induction": (r"what stoves", r"we're still on gas", r"we have gas|we're still on gas|i'm on gas", r"it with my", r"the one with the fancy"),
    "old_wiring": (r"ours was redone", r"had ours checked", r"side panel", r"picture of the outlet", r"electric bill"),
    "noise": (r"my partner's quiet", r"information about the noise", r"hears everything i hear nothing", r"noise doesn't bother me", r"(?:information|question|know|ask\w*|tell me) (?:\w+ )?about (?:the )?(?:noise|how loud)", r"i hear nothing", r"noisy behind me", r"loud dog", r"against anything she", r"under the bed till"),
    "no_app": (r"on account of", r"on the account", r"number i'm calling", r"check my account", r"reached my account", r"the refund"),
    "no_assembly": (r"the page says no tools", r"not sure about assembly", r"nothing big in one piece", r"^no screws$", r"friend and i split", r"i actually like it", r"it's fun$", r"for me it is fun", r"when i put it together", r"no remote"),
    "old_tv": (r"it's my sister with", r"ours is brand new", r"ours is flat", r"ours is flat",),
    "weak_wifi": (r"the internet told me", r"my (?:brother|sister|cousin|friend|dad|mom|aunt|neighbor) (?:who|is|has)\b", r"by my cousin", r"we have fast internet", r"at home it's excellent", r"at home it(?:'s| is) excellent", r"any old box"),
    "big_dog": (r"only buy his birthday present", r"no dog here",),
    "chewer": (r"i'm told|i am told",),
    "toddler": (r"pick up the floor before", r"before they come", r"sleeps through", r"for my (?:sister|friend|cousin|neighbor)'s"),
    "partner_veto": (r"has to (?:ask|clear)", r"i just buy it$"),
    "tries_several": (r"one stays one goes", r"one i keep one i return", r"two sizes of the same thing", r"two hands and all", r"which one are you", r"the refund", r"to make one suit"),
    "one_event": (r"night cream", r"fancy gadget", r"wear mine till", r"movie night", r"^worn once$"),
    "hot_sleeper": (r"throw pillow", r"two blankets in july",),
    "no_drill": (r"no screws in the box",),
    "fussy_cat": (r"heavier than a cat",),
}  # fmt: skip
_WHOLE, _WHOLE_OVER, _NOT_MEANT = (tuple(_any(*table.get(f.name, ())) for f in FACTS) for table in (_ALSO, _ALSO_OVER, _NOT_THAT))
_LOOSE = tuple(tuple(tuple(_any(rf"(?:{p})(?![a-z])") for p in words) for words in _BY_WORDS.get(f.name, ())) for f in FACTS)
_OF_THE_ORDER = _any(  # about the thing bought rather than about the customer
    r"(?:this|the one|it) (?:is|was|came|arrived|doesn't|didn't|looks|feels)", r"(?:doesn't|does not|don't) match", r"(?:turned out|great idea bad match)", r"stopped working", r"the (?:\w+ ){1,3}(?:is|are|was|were|came|has|have) (?:\w+ )?(?:too|broken|torn|loose|coming|missing|stained|crooked)", r"refund|tracking|delivered|driver says",
    r"i (?:ordered|measured|opened|compared) (?:the|it|one|a) ", r"you sent", r"in the (?:photo|picture)", r"it (?:fit|lasted|worked|ran)", r"tried it", r"same (?:one|color|size) ", r"no longer need the|don't really need the", r"does (?:this|it)\b", r"how (?:long|many|much|do)\b", r"return for the|return request")


def _by_words(i: int, part: str) -> bool:
    return any(all(p.search(part) for p in words) for words in _LOOSE[i])


_PLACE = {f.name: i for i, f in enumerate(FACTS)}
POOLS = {"skin": ("skin",), "fit": ("fit",), "senses": ("comfort", "air", "eyes", "quiet"), "hands": ("hands",), "food": ("food",), "devices": ("devices", "effort"), "home": ("home",), "family": ("pets", "child")}
Amount = Callable[[Listing], float]
AMOUNTS: dict[str, tuple[Amount, Callable[[float], float]]] = {  # a number in the listing that matters to those with the fact, and how far it is beyond what they can take (0: at the limit)
    "small_counter": (_inches, lambda x: np.log(x / 11)), "small_home": (_inches, lambda x: np.log(x / 36)), "narrow_way": (_pounds, lambda x: np.log(x / 60)), "weak_back": (_pounds, lambda x: np.log(x / 13)),
    "old_wiring": (_watts, lambda x: np.log(x / 900)), "noise": (_decibels, lambda x: (x - 68) / 10), "sugar": (_sugar, lambda x: np.log((x + 1) / 6)), "partner_veto": (lambda p: p.price, lambda x: np.log(x / 150)),
    "big_dog": (_dog_pounds, lambda x: np.log(90 / x))}  # fmt: skip

_NOTE = re.compile(r"\b(?:make|made|making|take|leave|put(?:ting)?|add(?:ed|ing)?) (?:a |another )?(?:quick )?note\b|\bi'll (?:also )?note\b|\bnoted\b|\bnoting\b|(?:writ(?:e|ing|ten)|jot\w*|mark\w*|put(?:ting)?) (?:\w+ )?down\b|\bi'll (?:put|add|write)\b|\bin your (?:file|notes?|account)|\b(?:to|on|in) (?:your|the) (?:\w+ )?(?:file|account|record|profile|notes)\b|\bi(?:'ve| have) (?:also )?(?:added|recorded|put)\b|as the reason")


# --- reading one message --------------------------------------------------------------------------------


@lru_cache(maxsize=300_000)
def _read_sentence(s: str) -> tuple[tuple[int, int], ...]:
    """(fact, +1 it holds or -1 it is over) for one sentence of a customer."""
    if len(s) < 5:
        return ()
    others, over, changed, away = _about_others(s), _ENDED.search(s) is not None, _NOT_SO_NOW.search(s) is not None, _ELSEWHERE.search(s) is not None
    about_order = _OF_THE_ORDER.search(s) is not None or _SHOP_TALK.search(s) is not None
    not_home, own = _NOT_AT_HOME.search(s) is not None, _own_part(s) if others else s
    out = []
    for i, f in enumerate(FACTS):
        part = own if others and (not_home or not f.shared) else s
        if _NOT_MEANT[i].search(s):
            continue
        if _WHOLE_OVER[i].search(s) or _WHOLE[i].search(s):
            out.append((i, -1 if _WHOLE_OVER[i].search(s) else 1))
            continue
        if not part or away and f.group == "home":
            continue
        if f.ended.search(part):
            out.append((i, -1))
            continue
        found = f.says.search(part)
        holds = found is not None and (f.shared or not _OTHER_THEN.search(part[: found.end()])) or not about_order and _by_words(i, part) and (f.shared or not _OTHER_THEN.search(part))
        if f.unless.search(part):
            continue
        if over and (holds or f.topic.search(part)):
            out.append((i, -1))
        elif holds:
            out.append((i, 1))
        elif changed and f.topic.search(part):
            out.append((i, -1))
    return tuple(out)


# "My sister's dog" and "a friend's baby" are not at home here, whatever the fact.
_NOT_AT_HOME = re.compile(rf"^{_OPENING}(?:my|a|our|the)\s+(?:\w+ )?(?:sister|brother|friend|neighbou?r|cousin|co-?worker|colleague|boss|aunt|uncle|nephew|niece|roommate|guy|people|man|couple|lady|woman)(?:'s|s)?\b(?!.{{0,90}}\b(?:us|our (?:house|home|family)|the whole family|my (?:dog|cat|mother|mom|son|daughter|toddler|partner))\b)")


def _read(sentences: list[str]) -> dict[int, int]:
    """The facts in one message of a customer. What a later sentence says wins, and a story counts when its cues are close together."""
    found: dict[int, int] = {}
    for n, s in enumerate(sentences):
        found.update(_read_sentence(s))
        if _CANCEL.search(s):
            before = " . ".join(sentences[max(0, n - 3) : n])
            found.update({i: -1 for i, f in enumerate(FACTS) if f.topic.search(before) or f.says.search(before)})
    if len(sentences) > 1:
        own = [s if not (_about_others(s) or _NOT_AT_HOME.search(s) or _SHOP_TALK.search(s)) else "" for s in sentences]
        for at in range(len(own)):
            here = own[at]
            if here:
                near = " . ".join(own[max(0, at - 2) : at + 3])
                for i in _stories(here):
                    if i not in found and any(a.search(here) and b.search(near) for a, b in _CUES[i]) and not _ENDED.search(near) and not _NOT_MEANT[i].search(near):
                        found[i] = 1
    return found


_CUES = {i: [(_any(a), _any(b)) for a, b in f.two] for i, f in enumerate(FACTS) if f.two}
_STORY = tuple((i, _any(*(a for a, _ in f.two))) for i, f in enumerate(FACTS) if f.two)
_SHOP_TALK = _any(r"my (?:package|order|refund|box)\b", r"(?:a|the) package", r"help me (?:pick|choose)", r"before i order", r"i(?:'m| am) (?:thinking about|trying to decide|looking (?:at|for))", r"tell me (?:straight|a bit)", r"wiggle room", r"price\b", r"is the .{0,40} (?:any good|the same)", r"returns desk", r"i want to return")


@lru_cache(maxsize=300_000)
def _stories(s: str) -> tuple[int, ...]:
    return tuple(i for i, first in _STORY if first.search(s))


@lru_cache(maxsize=100_000)
def _read_note(s: str) -> tuple[int, ...]:
    """The facts that an agent says to have noted."""
    return tuple(i for i, f in enumerate(FACTS) if f.noted.search(s)) if _NOTE.search(s) else ()


# --- an agent's answer about a product -------------------------------------------------------------------

# Asked whether a product is right for this customer, an agent names what matters and says how the product does there. So the answer
# tells the customer's need as well as the product's: (words for "it does not suit", words for "it suits").
_VERDICTS: dict[str, tuple[str, str]] = {
    "wool": (r"wool or something close to it in", r"there is no wool in it|there's no wool in it"),
    "synthetic": (r"there is synthetic fiber in it|there's synthetic fiber in it|is synthetic fiber in it", r"it is a natural fiber|it's a natural fiber"),
    "hot_sleeper": (r"it holds the heat", r"stays on the cool side"),
    "tall": (r"comes up short on somebody tall|too short for somebody tall", r"enough length for somebody tall|long enough for somebody tall"),
    "petite": (r"long on somebody short|too long for somebody short", r"short enough for you|short enough for somebody short"),
    "two_sizes": (r"no give in it if you are between|no give in it between two sizes", r"some play in it if you are between|some play in it between two sizes"),
    "wide_feet": (r"runs tight on a wide foot", r"room in it for a wide foot"),
    "narrow_feet": (r"a narrow foot would slide", r"holds a narrow foot"),
    "large_head": (r"tight on a big head", r"room for a big head"),
    "small_hands": (r"big for small hands", r"suits a small hand"),
    "one_hand": (r"takes two good hands", r"done with one hand"),
    "weak_back": (r"not kind to a bad back", r"easy on a bad back"),
    "arthritis": (r"hard on stiff hands", r"easy on stiff hands"),
    "poor_eyes": (r"hard to read for weak eyes", r"it is easy to see|it's easy to see"),
    "cheap_metal": (r"cannot rule out nickel|(?:cannot|can't) rule out nickel", r"no nickel|nickel.free|nickel (?:should not|shouldn't) be a problem"),
    "latex": (r"can be latex in it", r"should be no latex"),
    "scent": (r"there is scent in it|there's scent in it", r"no scent added"),
    "sugar": (r"sugar is on the high side", r"next to no sugar in it"),
    "gluten": (r"it is not gluten free|it's not gluten free", r"there is no gluten in it|there's no gluten in it"),
    "caffeine": (r"there is caffeine in it|there's caffeine in it", r"no caffeine to speak of"),
    "vegan": (r"something from an animal in it", r"free of animal products"),
    "plastic": (r"there is plastic in it|there's plastic in it", r"no plastic where the food goes"),
    "iphone": (r"not made for an iphone|(?:not|isn't) made for an iphone", r"works with an iphone"),
    "android": (r"not made for android|(?:not|isn't) made for android", r"works with android"),
    "small_counter": (r"takes up a lot of counter|takes most of a small counter|takes up most of the counter", r"leaves you most of your counter|leaves most of a small counter"),
    "small_home": (r"takes up a lot of room", r"does not take up much room|doesn't take up much room"),
    "narrow_way": (r"hard on narrow stairs|won't go through a narrow door|will not go through a narrow door", r"get it through a narrow door|goes through a narrow door"),
    "no_drill": (r"will be holes to make|has to be screwed|needs holes", r"do not need to drill|don't need to drill|nothing to drill"),
    "no_yard": (r"needs a place outdoors", r"without a yard"),
    "induction": (r"will not work on induction|won't work on induction", r"it works on induction"),
    "old_wiring": (r"it pulls a lot of power", r"does not pull much power|doesn't pull much power"),
    "noise": (r"one of the loud ones|loud enough to wake", r"quiet enough for a sleeping|one of the quiet ones"),
    "no_app": (r"an app or an account you cannot get around|an app or an account you (?:cannot|can't) get around|no getting around an app", r"do not need an app|don't need an app|works without an app|works without one"),
    "no_assembly": (r"have to put it together|has to be put together", r"nothing to put together|comes put together|no putting together"),
    "old_tv": (r"older tv will not do|older tv won't do", r"works with an older tv"),
    "weak_wifi": (r"needs strong wi-fi", r"(?:do|will) with weak wi-fi|does not need (?:strong )?wi-fi|doesn't need (?:strong )?wi-fi|weak wi-?fi (?:won't|will not) bother"),
    "big_dog": (r"not made for a big dog|(?:not|isn't) made for a big dog", r"a big dog can have it"),
    "chewer": (r"dog that chews would have it in pieces", r"made for a dog that chews"),
    "fussy_cat": (r"picky cat may not go near", r"the kind that most cats know"),
    "toddler": (r"not for a child who puts", r"fine with a child who chews"),
    "partner_veto": (r"talk over at home first|(?:discuss it|show the page|ask) at home (?:first|before)", r"need to ask twice|little to discuss|shouldn't start a fight|nobody (?:has to|needs to) be asked"),
}  # fmt: skip
_JUDGED = [(_PLACE[name], sign, re.compile(words)) for name, pair in _VERDICTS.items() for sign, words in zip((-1, 1), pair) if words]
_JUDGED.append((_PLACE["tries_several"], 0, re.compile(r"if you take more than one,? keep")))  # says nothing about the product
_ANY_VERDICT = re.compile("|".join(w.pattern for _, _, w in _JUDGED))
_NO_ANSWER = _any(r"the page (?:doesn't|does not) (?:say|help)\b", r"page gives me nothing", r"not on the page \. i (?:can't|cannot) promise", r"(?:isn't|is not|not) stated so i")
_NOT_FOR_YOU = _any(r"(?:the )?wrong (?:kind|one|sort) for you", r"not the (?:one|right one|right kind) for you", r"(?:wouldn't|would not|don't|do not|can't|cannot) recommend (?:it|this|that)(?: one)? for you", r"i'd advise against it")
_FOR_YOU = _any(r"your dog is right in the range", r"(?:it|this one|that one) (?:should|would|will) (?:suit|work (?:well )?for|be (?:fine|good|right) for) you\b(?! better)", r"(?:a )?good (?:choice|fit|match) for you")


_QUOTE = re.compile(r'["\u201c][^"\u201c\u201d]{3,200}["\u201d]')  # what an agent reads from the page is no verdict
_SOMEBODY = _any(r"\bmy (?:\w+ )?(?:friend|sister|brother|cousin|aunt|uncle|niece|nephew|mom|mother|dad|father|neighbou?r|colleague|co-?worker|roommate|boss|landlady|grandmother|grandfather)", r"\b(?:a|the) (?:colleague|neighbou?rs?|coworker|friend|guy (?:next door|at work)|people upstairs)\b", r"\bupstairs they", r"\bsomebody (?:else|i know)", r"\bat my office\b",
                 r"(?:fine|okay|ok) (?:by|with) me\b", r"\b(?:doesn't|never|don't) bother(?:ed)? me\b", r"\bi don't mind\b", r"\bi've never had to\b", r"\bnothing of the sort\b")


def _of_somebody_else(i: int, talk: list[str]) -> bool:
    """Does this conversation speak of others, or of what is no trouble here? Then an agent's answer may be meant for them and tells nothing of this customer."""
    return any(_SOMEBODY.search(s) or _about_others(s) or _NOT_MEANT[i].search(s) for s in talk)


@lru_cache(maxsize=100_000)
def _judged(text: str) -> tuple[tuple[tuple[int, int], ...], float]:
    """((fact the agent takes to matter, does the product suit it: +1 or -1), ...), and the verdict on the product as a whole:
    +1, -1, 0 when the listing does not say, NaN when the message holds no verdict."""
    found = tuple((i, sign) for i, sign, words in _JUDGED if words.search(text)) if _ANY_VERDICT.search(text) else ()
    if found:
        return found, float(min((sign for _, sign in found if sign), default=np.nan))
    if _NOT_FOR_YOU.search(text):
        return (), -1.0
    if _NO_ANSWER.search(text):
        return (), 0.0
    return (), 1.0 if _FOR_YOU.search(text) else np.nan


# --- sizes and gifts -----------------------------------------------------------------------------------

_LETTER = {"xxs": 0, "xs": 1, "s": 2, "small": 2, "m": 3, "medium": 3, "l": 4, "large": 4, "xl": 5, "extra large": 5, "xxl": 6, "2xl": 6, "xxxl": 7, "3xl": 7}
_SIZE = r"(xxs|xs|xxl|xl|2xl|3xl|[sml]|small|medium|large|extra large|3[4-9]|4[0-9])"
_USUAL = _any(rf"(?:i'm|i am|i've been|i was) (?:always |usually |normally )?an? {_SIZE} (?:in (?:pretty much |nearly |almost )?everything|for years|usually|everywhere|in most)", rf"\ban? {_SIZE} (?:since forever|usually|nearly always|for years)", rf"(?:normally|usually|always|ordinarily) (?:i )?(?:(?:have|take|wear|get|buy|am|order) )?(?:an? )?(?:size )?{_SIZE}\b(?!')",
              rf"i (?:normally|usually|always|ordinarily|nearly always) (?:have|take|wear|get|buy|am|order)(?: an?)? (?:size )?{_SIZE}\b", rf"^{_SIZE} (?:nearly|almost) always")  # fmt: skip
_GIFT = re.compile(r"\b(?:it's|it is|it was|bought it|this is) (?:a (?:gift|present)|for my (?!own|self))|\bgift (?:for|receipt)|a present for")


def _usual_size(s: str) -> float:
    found = _USUAL.search(s)
    word = next((g for g in found.groups() if g), None) if found else None
    return np.nan if word is None else float(_LETTER.get(word, word))


# --- the columns -----------------------------------------------------------------------------------------


RARE: tuple[str, ...] = ("one_hand", "latex", "old_wiring", "old_tv", "weak_wifi", "chewer", "one_event")
_RIVALS = {_PLACE[a]: _PLACE[b] for x, y in (("iphone", "android"), ("tall", "petite"), ("wide_feet", "narrow_feet")) for a, b in ((x, y), (y, x))}  # one or the other


class Said:
    """Reads every conversation once. `columns` then looks up what had been said before each order."""

    def __init__(self, store: Store, table: Table) -> None:
        self.store, self.table = store, table
        self.place = {sku: i for i, sku in enumerate(store.products)}
        listings = [_listing(p) for p in store.products.values()]
        self.clash = np.array([[bool(f.clash(p)) for f in FACTS] for p in listings], dtype=bool).reshape(-1, len(FACTS))
        self.suits = np.array([[bool(f.suits(p)) for f in FACTS] for p in listings], dtype=bool).reshape(-1, len(FACTS)) & ~self.clash
        self.beyond = np.full((len(listings), len(FACTS)), np.nan)
        for name, (amount, beyond) in AMOUNTS.items():
            self.beyond[:, _PLACE[name]] = [beyond(x) if (x := amount(p)) > 0 or name == "sugar" and x == 0 else np.nan for p in listings]
        self.prices = np.array([p.price for p in listings], dtype=float)
        self.events, self.extras = self._read_all()

    def _read_all(self) -> tuple[dict[str, list[tuple[int, int, int, bool]]], dict[str, list[tuple[int, str, float]]]]:
        """Per customer, by time: (moment, fact, +1 it holds, -1 it is over or 0 take back what this conversation said of it, from an agent?), and
        (moment, what, number) for sizes, gifts and, under the product's sku, an agent's verdict on that product."""
        wanted = set(self.table.customers.tolist())
        events: dict[str, list[tuple[int, int, int, bool]]] = {}
        extras: dict[str, list[tuple[int, str, float]]] = {}
        for c in self.store.conversations.values():
            who = c["customer_id"]
            if who not in wanted:
                continue
            moments = happened_at([m["at"] for m in c["messages"]]).tolist()
            asked = self.store.base_sku(c["sku"]) if c.get("sku") else None
            place = self.place.get(asked) if asked else None
            told: dict[int, int] = {}  # what the customer has said of each fact so far in this conversation
            talk: list[str] = []
            for at, m in zip(moments, c["messages"]):
                sentences = _sentences(m["text"])
                if m["from"] == "agent":
                    needs, verdict = _judged(" . ".join(_sentences(_QUOTE.sub(" ", m["text"]))))
                    others = any(told.get(i, 0) <= 0 and (i in told or _of_somebody_else(i, talk)) for i, _ in needs)
                    needs = tuple((i, sign) for i, sign in needs if told.get(i, 0) > 0 or i not in told and not _of_somebody_else(i, talk))
                    if others and not needs:  # the answer was for a cousin or a neighbor
                        verdict = np.nan
                    facts = {i: 1 for s in sentences for i in _read_note(s)} | {i: 1 for i, _ in needs}
                    if verdict == 0 and place is not None:  # the listing would have answered this, so the agent did not see a need
                        facts |= {i: 0 for i, sign in told.items() if sign > 0 and i not in facts and (self.clash[place, i] or self.suits[place, i])}
                    events.setdefault(who, []).extend((at, i, sign, True) for i, sign in facts.items())
                    if asked and verdict == verdict:
                        extras.setdefault(who, []).append((at, asked, verdict))
                    continue
                read = _read(sentences)
                told.update(read)
                talk += sentences
                events.setdefault(who, []).extend((at, i, sign, False) for i, sign in read.items())
                for s in sentences:
                    if (size := _usual_size(s)) == size:
                        extras.setdefault(who, []).append((at, "size", size))
                    if _GIFT.search(s):
                        extras.setdefault(who, []).append((at, "gift", 1.0))
        for log in (*events.values(), *extras.values()):
            log.sort(key=lambda e: e[0])  # stable: what was said last in a message stays last
        return events, extras

    def columns(self, rows: np.ndarray) -> pd.DataFrame:
        """One row for each of `rows` (places in the table), in that order. Column names start with `said_`; values are numbers, NaN for unknown.
        A row uses only messages sent before `table.at[row]`, and no outcome of any order."""
        rows = np.asarray(rows, dtype=np.int64)
        n, k = len(rows), len(FACTS)
        state, times, noted, last = np.zeros((n, k), np.int8), np.zeros((n, k), np.float32), np.zeros((n, k), bool), np.full((n, k), np.nan)
        size, gifts, told = np.full(n, np.nan), np.zeros(n), np.full(n, np.nan)
        customers, at = self.table.customers[rows], np.asarray(self.table.at)[rows]
        skus = [self.store.base_sku(s) for s in self.table.skus[rows]]
        for out in range(n):
            now = int(at[out])
            for moment, i, sign, by_agent in self.events.get(customers[out], ()):
                if moment >= now:
                    break
                if sign == 0:
                    times[out, i] -= 1
                    if times[out, i] + noted[out, i] <= 0:
                        state[out, i], last[out, i] = 0, np.nan
                    continue
                if sign < 0:
                    state[out, i] = -1
                else:
                    state[out, i] = 1
                    times[out, i] += not by_agent
                    noted[out, i] |= by_agent
                    if (rival := _RIVALS.get(i)) is not None and state[out, rival] > 0:
                        state[out, rival] = -1
                last[out, i] = moment
            for moment, what, number in self.extras.get(customers[out], ()):
                if moment >= now:
                    break
                if what == "size":
                    size[out] = number
                elif what == "gift":
                    gifts[out] += 1
                elif what == skus[out]:
                    told[out] = number
        product = np.array([self.place[s] for s in skus], dtype=np.int64)
        return self._frame(rows, product, at, state, times, noted, last, size, gifts, told)

    def _frame(self, rows: np.ndarray, product: np.ndarray, at: np.ndarray, state: np.ndarray, times: np.ndarray, noted: np.ndarray, last: np.ndarray, size: np.ndarray, gifts: np.ndarray, told: np.ndarray) -> pd.DataFrame:  # fmt: skip
        holds, over = state > 0, state < 0
        clash, suits = holds & self.clash[product], holds & self.suits[product]
        age = (at[:, None] - last) / DAY
        out: dict[str, np.ndarray] = {
            "facts": holds.sum(1), "facts_over": over.sum(1), "clashes": clash.sum(1), "suits": suits.sum(1), "clash": clash.any(1), "clash_minus_suits": clash.sum(1) - suits.sum(1),
            "clash_noted": (clash & noted).any(1), "clash_times": np.where(clash, times + noted, 0).max(1),
            "clash_days": np.where(clash.any(1), np.where(clash, age, np.inf).min(1), np.nan), "gifts": gifts, "told": told,
        }  # fmt: skip
        for name, groups in POOLS.items():
            of = [i for i, f in enumerate(FACTS) if f.group in groups]
            out[f"pool_{name}"] = np.where(holds[:, of].any(1), np.where(clash[:, of].any(1), -1, suits[:, of].any(1)), np.nan)
        rare = np.full(len(rows), np.nan)
        for i, f in enumerate(FACTS):  # -1: the customer has this need and the product runs into it, 1: the product is made for it, 0: neither
            fit = np.where(holds[:, i], suits[:, i].astype(float) - clash[:, i], np.nan)
            if f.name in RARE:  # too few customers each: one column for all of them
                rare = np.fmin(rare, fit)
            else:
                out[f"fit_{f.name}"] = fit
        out["fit_rare"] = rare
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)  # rows without any such number
            out["beyond_limit"] = np.nanmax(np.where(holds, self.beyond[product], np.nan), axis=1) if len(rows) else np.zeros(0)
        out["price_for_partner_veto"] = np.where(holds[:, _PLACE["partner_veto"]], self.prices[product], np.nan)
        frame = self.table.frame
        ordered = frame["size"].to_numpy(float)[rows] if "size" in frame else np.full(len(rows), np.nan)
        same_scale = (ordered < 10) == (size < 10)
        out["size_minus_usual"] = np.where(same_scale & (np.abs(ordered - size) <= 6), ordered - size, np.nan)
        columns = pd.DataFrame({f"said_{name}": np.asarray(values, dtype=np.float32) for name, values in out.items()})
        return columns.replace([np.inf, -np.inf], np.nan)


def facts_in(text: str) -> dict[str, int]:
    """For tests and for reading: the facts in one message of a customer, 1 for true and -1 for over."""
    return {FACTS[i].name: sign for i, sign in _read(_sentences(text)).items()}


def clashes_of(product: Record) -> Iterable[str]:
    """The facts that this product runs into."""
    p = _listing(product)
    return [f.name for f in FACTS if f.clash(p)]
