"""The phrase bank: loading, picking a line, filling its slots, and joining the parts. `talk.py` decides what is said, this file how it reads."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from itertools import accumulate
from pathlib import Path
from random import Random
from typing import Any, Collection, Iterable, Sequence

BANK = Path("data/source/bank")
SLOT = re.compile(r"\{(\w+)\}")
PARTS = ("lead", "core", "tail", "whole")


class BankError(LookupError):
    pass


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
    opening: str  # its first two words, to keep neighbours from starting alike
    awkward: bool  # reads badly when the item is a plural


def _names(value: Sequence[str] | None) -> frozenset[str] | None:
    return frozenset(value) if value else None


def opening(text: str) -> str:
    return " ".join(re.findall(r"[a-z'{}]+", text.lower())[:2])


class Bank:
    """All lines by who, act, topic and part. `heard` remembers which lines each customer has met, so that the next conversation prefers others:
    make one customer's conversations in order and with the same bank."""

    def __init__(self, lines: Iterable[dict[str, Any]]) -> None:
        self.lines: list[Line] = []
        self.index: dict[tuple[str, str, str, str], list[Line]] = {}
        self.heard: dict[str, set[int]] = {}
        for raw in lines:
            if raw["part"] not in PARTS or raw["who"] not in ("customer", "agent") or not raw["text"].strip():
                raise BankError(f"bad line: {raw}")
            text = raw["text"].strip()
            line = Line(len(self.lines), raw["who"], raw["act"], raw["topic"], raw["part"], int(raw.get("detail") or 2), _names(raw.get("voices")),
                        _names(raw.get("channels")), _names(raw.get("moods")), text, frozenset(SLOT.findall(text)), opening(text),
                        bool(re.search(r"\b(a|an|this|that|another|one) \{(item|subcat)\}|\{item\}.*\b(it|it's|its)\b", text, re.I)))
            self.lines.append(line)
            self.index.setdefault((line.who, line.act, line.topic, line.part), []).append(line)
        self.topics = {(who, act, topic) for who, act, topic, _ in self.index}

    @classmethod
    def load(cls, directory: Path | str = BANK) -> "Bank":
        files = sorted(Path(directory).glob("*.jsonl"))
        if not files:
            raise BankError(f"no phrase bank in {directory}")
        return cls(json.loads(row) for file in files for row in file.read_text().splitlines() if row.strip())

    def has(self, who: str, act: str, topic: str) -> bool:
        return (who, act, topic) in self.topics

    def pick(self, rng: Random, who: str, act: str, topics: Sequence[str], parts: Sequence[str], *, voice: str, channel: str, mood: str,
             detail: float, slots: Collection[str], used: Collection[int] = (), heard: Collection[int] = (), openings: Collection[str] = (),
             plural: bool = False, most: int = 3) -> Line | None:
        """The most specific topic that has a fitting line wins. `detail` is 1 to 3. First everything must fit; then other voices and moods
        are let in. A line whose channel or slots do not fit, or that was used in this conversation, is never picked."""
        for relaxed in (False, True):
            for topic in topics:
                found, weights = [], []
                for part in parts:
                    for line in self.index.get((who, act, topic, part), ()):
                        if line.number in used or not line.slots <= slots or line.detail > most:
                            continue
                        if line.channels and channel not in line.channels:
                            continue
                        voiced, moody = not line.voices or voice in line.voices, not line.moods or mood in line.moods
                        if not relaxed and not (voiced and moody):
                            continue
                        w = (1.0, 0.35, 0.05)[min(2, round(abs(line.detail - detail)))]
                        if line.voices and voiced:
                            w *= 2.5
                        if line.moods and moody:
                            w *= 1.6
                        if not voiced or not moody:
                            w *= 0.2
                        if line.number in heard:
                            w *= 0.03
                        if line.opening in openings:
                            w *= 0.1
                        if plural and line.awkward:
                            w *= 0.1
                        found.append(line)
                        weights.append(w)
                if found:
                    return rng.choices(found, cum_weights=list(accumulate(weights)))[0]
        return None


# --- the name of a product in ordinary speech ---------------------------------------------------------------------------

_BOOKS = {"Fiction", "Nonfiction", "Business & Careers"}
_WHOSE = re.compile(r"^(women's|men's|kids'|boys'|girls'|toddler|baby|infant|teen|adult|unisex)\s+", re.I)
_KEEP = {"TV", "GPS", "LED", "USB", "HDMI", "USB-C", "PC", "UV", "SPF", "HEPA", "T-Shirt", "T-Shirts", "ARC", "BBQ", "RC"}
_SINGULAR_S = ("ss", "us", "is", "lens", "gps", "canvas", "atlas", "series")
_BUNDLE = {"set", "kit", "pack", "trio", "bundle"}


def spoken_name(product: dict[str, Any]) -> str:
    """What a person would call it: "Women's Half-Zip Fleece Pullover" is "fleece pullover"."""
    title = product.get("title") or ""
    if product.get("subcategory") in _BOOKS:
        return "book"
    name = re.split(r",| with | - |:|\(| for ", title)[0]
    name = _WHOSE.sub("", _WHOSE.sub("", name.strip()))
    words = name.split()
    while words and re.search(r"\d", words[0]):  # "12 V Compact Drill"
        words = words[2:] if len(words) > 2 and re.fullmatch(r"[\d.x-]+", words[0]) and len(words[1]) <= 6 else words[1:]
    for i, word in enumerate(words):
        if i and (re.search(r"\d", word) or re.fullmatch(r"II|III|IV|V", word)):
            words = words[:i]
            break
    if not words:
        return (product.get("subcategory") or "order").split(" & ")[0].lower()
    small = {"and", "by", "of", "de", "in", "to", "the", "&", "on", "or"}
    if small & {w.lower() for w in words}:
        words = words if len(words) <= 6 else words[:next(i for i, w in enumerate(words) if w.lower() in small)]
    else:
        words = words[-3:] if words[-1].lower() in _BUNDLE else words[-2:]
    return " ".join(w if w in _KEEP or w.isupper() and len(w) > 1 else w.lower() for w in words)


def is_plural(name: str) -> bool:
    last = name.split()[-1].lower()
    return last.endswith("s") and not last.endswith(_SINGULAR_S) or last in ("feet", "people")


_VERBS = {"is": "are", "was": "were", "has": "have", "isn't": "aren't", "wasn't": "weren't", "hasn't": "haven't", "doesn't": "don't",
          "does": "do", "looks": "look", "fits": "fit", "feels": "feel", "smells": "smell", "comes": "come", "needs": "need", "runs": "run",
          "works": "work", "arrives": "arrive", "seems": "seem", "goes": "go", "sits": "sit", "keeps": "keep", "makes": "make",
          "weighs": "weigh", "takes": "take", "says": "say", "stays": "stay", "wants": "want"}
_AGREE = re.compile(r"\{(item|subcat)\}(( (?:just|still|really|only|never|also|already|itself))? )(" + "|".join(sorted(_VERBS, key=len, reverse=True)) + r")(?![\w'])")
_CONTRACT = re.compile(r"\{(item|subcat)\}'s (?=(?:a|an|the|not|too|so|just|been|never|still|way|really|only|already|gone|got|in|on)\b)")
_DETERMINER = re.compile(r"\b(a|an|this|that) ((?:[a-z]+ )?)\{(item|subcat)\}", re.I)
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
    return SLOT.sub(lambda m: slots[m[1]], text)


# --- joining ----------------------------------------------------------------------------------------------------------

_PROPER = re.compile(r"^(I\b|I'|[A-Z]{2,}|[A-Z][a-z]+(?:day|uary|ember|tober)\b|March\b|April\b|June\b|July\b|August\b|Mr|Mrs|Ms|Dr|Christmas|Easter|Thanksgiving"
                     r"|Wi-Fi|Android|HDMI|Bluetooth|T-shirt)")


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
    if first[-1] in ",:;-":
        return f"{first} {lower_first(second)}"
    return f"{first}, {lower_first(second)}"


def sentences(parts: Iterable[str], tidy: bool = True) -> str:
    """Several things said one after the other."""
    done = []
    for part in parts:
        if part := part.strip():
            done.append(upper_first(close_sentence(part)) if tidy else part)
    return " ".join(done)


def words(text: str) -> int:
    return len(text.split())
