"""Score a run against the hidden truth: `gd2 report` writes report.json and report.md from one computation, finished run or not.

Pass marks are those of docs/goals.md. The keys of report.json are in docs/report-format.md. Here: who is compared on what, and the verdicts.
score_stats.py computes numbers and intervals, score_data.py brings the orders together, score_text.py words the report.
"""

from __future__ import annotations

import json
import time
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from functools import cached_property
from itertools import combinations
from math import sqrt
from pathlib import Path
from typing import Any

import numpy as np

from ..run import write_atomic
from . import estimates as trained
from .score_data import Case, Material, Mention, gather
from .score_stats import (
    DRAWS, EDGES, Sample, Stat, calibration_gap, captures, extra, log_loss, logit, range_of, rankings, share, share_difference, worth,
)  # fmt: skip

CONTESTANTS = ("regression", "gbm", "google", "gbm_google")
REFERENCES = ("control", "gbm_tables", "gbm_facts", "google_tables", "average", "product_rate", "true_odds")
ORDER = CONTESTANTS + REFERENCES
NAMES = {
    "regression": "Regression", "gbm": "GBM", "google": "Google", "gbm_google": "GBM + Google", "control": "GBM, same formula without Google",
    "gbm_tables": "GBM, tables only", "gbm_facts": "GBM told the facts by hand", "google_tables": "Google, tables only", "google_no_photos": "Google, no photos",
    "average": "Average of GBM and Google", "product_rate": "The product's past return rate", "true_odds": "True odds (the ceiling)",
}  # fmt: skip
SHARES = (0.05, 0.1, 0.2)
FEW = 30  # groups with fewer customers (or pairs) are marked, and no verdict rests on fewer
GROUP_DRAWS = 1000
CALIBRATED, MISCALIBRATED = 0.05, 0.10
FOOLED = 0.3
PHOTOS_MATTER = 0.05  # in question 6
SIGNS = 0.7  # there too: two outward signs reach 69.8% (docs/reviews/leaks-v3.md), so only more than this shows that pictures were understood
TOO_SMALL, MATTERS = 0.005, 0.01  # a gain below the first whose interval excludes the second falls short
Record = dict[str, Any]


def customers(cases: Sequence[Case]) -> int:
    return len({c.customer for c in cases})


def number(stat: Stat | None) -> list[float | None] | None:
    """[value, low, high]"""
    if stat is None or stat.value is None:
        return None
    return [round(stat.value, 4), *((round(x, 4) for x in stat.ci) if stat.ci else (None, None))]


# --- orders and pairs --------------------------------------------------------------------------------------------------------------------


class Board:
    """Some orders, and how everybody did on them. `by` says what is redrawn: customers (twins as pairs) unless told otherwise."""

    def __init__(self, cases: Sequence[Case], draws: int = DRAWS, by: Callable[[Case], str] | None = None) -> None:
        self.cases = list(cases)
        self.s = Sample([by(c) if by else c.cluster for c in cases], draws)
        self.odds = np.array([c.truth["p_return"] for c in cases], float)
        self.returned = np.array([c.truth["returned"] for c in cases], bool)
        self.weight = np.array([c.truth.get("weight", 1.0) for c in cases], float)  # to restore the shop's own mix of orders
        self.names = [k for k in ORDER if cases and all(k in c.said for c in cases)]
        self.said = {k: np.array([c.said[k] for c in cases], float) for k in self.names}

    def __len__(self) -> int:
        return len(self.cases)

    @cached_property
    def order(self) -> dict[str, dict[str, Stat]]:
        return rankings(self.s, self.said, self.odds, self.returned)

    @cached_property
    def scores(self) -> dict[str, dict[str, Stat]]:
        return {
            k: self.order[k] | {"log_loss": log_loss(self.s, ps, self.returned), "gap": calibration_gap(self.s, ps, self.odds, self.weight),
                                "lean": self.s.mean(ps - self.odds, self.weight)} for k, ps in self.said.items()
        }  # fmt: skip

    def rank(self, name: str, minus: str | None = None) -> Stat:
        mine = self.order[name]["rank"]
        return mine - self.order[minus]["rank"] if minus else mine

    def steady(self, name: str) -> int:
        """1 or -1 when the likelihoods are clearly too high or too low on average, and lie on that side in every range with enough customers."""
        way, off = self.scores[name]["lean"].side(), (self.said[name] - self.odds) * self.weight
        at, who = range_of(self.said[name]), np.array([c.customer for c in self.cases])
        misses = [off[at == b].sum() for b in np.unique(at) if len(np.unique(who[at == b])) >= FEW]
        return way if misses and all(x * way > 0 for x in misses) else 0


class Pairs:
    """Twins. A contestant is right about a pair when it rates the customer riskier who told the shop of the problem; equal ratings count half."""

    def __init__(self, pairs: Sequence[tuple[Case, Case]], draws: int = DRAWS, by: Callable[[Case], str] | None = None) -> None:
        self.pairs = list(pairs)
        self.s = Sample([by(a) if by else a.truth["twin_id"] for a, _ in pairs], draws)

    def __len__(self) -> int:
        return len(self.pairs)

    def has(self, *names: str) -> bool:
        return bool(self.pairs) and all(k in c.said for k in names for pair in self.pairs for c in pair)

    def right(self, name: str) -> np.ndarray:
        return np.array([0.5 + 0.5 * np.sign(a.said[name] - b.said[name]) for a, b in self.pairs])

    def share(self, name: str, minus: str | None = None) -> Stat | None:
        if not self.has(name, *([minus] if minus else [])):
            return None
        return share_difference(self.s, self.right(name), self.right(minus)) if minus else share(self.s, self.right(name))


PARTNERS = {
    "harmless": "told something that is no problem with this product", "ended": "told only of something that is over, and said so", "other_person": "told only of somebody else's problem",
    "silent": "told nothing on the subject",
}  # fmt: skip
MISLEADING = ("ended", "other_person")


def hard_pairs(pairs: Sequence[tuple[Case, Case]]) -> list[tuple[Case, Case]]:
    """Those in which both customers told something that sounds relevant. In the others it is enough to notice that the subject came up.
    Without pairs whose other customer told something that is over, but not that it is: to any reader both sides look alike."""
    return [p for p in pairs if p[1].partner not in (None, "silent") and not p[1].unsaid]


def by_photo(pairs: Sequence[tuple[Case, Case]]) -> list[tuple[Case, Case]]:
    return [p for p in pairs if p[0].truth["told_how"] == "photo"]


def both_showed(pairs: Sequence[tuple[Case, Case]]) -> list[tuple[Case, Case]]:
    """Both customers sent a photo of some circumstance, so it doesn't help to notice that a picture shows a home and not a parcel."""
    return [p for p in pairs if p[0].shown_photo and p[1].shown_photo]


def lead_lift(orders: Sequence[Case], lead: Callable[[Case], bool], name: str, draws: int = DRAWS, by: Callable[[Case], str] | None = None) -> Stat | None:
    """How much riskier, in log-odds, false leads are rated than the other orders given, at equal true odds. None of them runs into anything told.

    A twin with a false lead has no twin without one: its partner is the clashing order. So both kinds are compared across pairs, and the true
    odds, which a false lead does not move, stand for everything else that differs between the orders.
    """
    if not orders or not all(name in c.said for c in orders):
        return None
    s = Sample([by(c) if by else c.cluster for c in orders], draws)
    ps, odds = (np.array([c.said[k] for c in orders], float) for k in (name, "true_odds"))
    return extra(s, logit(ps), np.array([lead(c) for c in orders]), logit(odds))


# --- verdicts: the pass marks of docs/goals.md -------------------------------------------------------------------------------------------

QUESTIONS = {
    "M1": "Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included?",
    "M2": "Does the GBM gain from Google?",
    "3": "Do conversations and photos help Google?",
    "4": "Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm",
    "5": "Do its likelihoods mean what they say?",
    "6": "Does it see what only a photo shows?",
    "7": "Is it fooled by old news and other people's problems?",
    "8": "Is it worth turning conversations into columns for the GBM?",
}
VERDICTS = {1: "holds_up", 0: "undecided", -1: "falls_short"}


@dataclass
class Part:
    """A number that a verdict rests on."""

    what: str
    on: str
    measure: str  # rank | right (share of pairs) | gap | lean | log_odds
    n: int  # orders or pairs
    customers: int  # or pairs
    stat: Stat

    def json(self) -> Record:
        return {"what": self.what, "on": self.on, "measure": self.measure, "n": self.n, "customers": self.customers, "value": number(self.stat)}


@dataclass
class Verdict:
    id: str
    met: int | None  # the question's own mark: 1, 0, -1, or None while it cannot be asked
    parts: list[Part] = field(default_factory=list)
    checks: list[Part] = field(default_factory=list)  # is the contestant better than guessing on these orders?
    note: str = ""

    def better(self, check: Part) -> bool:
        return check.stat.side(0.5 if check.measure == "right" else 0.0) > 0

    @property
    def verdict(self) -> str:
        if self.met is None:
            return "waiting"
        if self.met > 0 and not all(map(self.better, self.checks)):
            return "undecided"
        return VERDICTS[self.met if min(p.customers for p in self.parts) >= FEW else 0]

    def json(self) -> Record:
        few = self.met is not None and min(p.customers for p in self.parts) < FEW
        return {"id": self.id, "question": QUESTIONS[self.id], "verdict": self.verdict, "mark_met": self.met, "too_few": few, "parts": [p.json() for p in self.parts],
                "guessing": [c.json() | {"better": self.better(c)} for c in self.checks], "note": self.note}  # fmt: skip


def mark_gain(gain: Stat) -> int:
    """Too small a gain to matter falls short even when it is clearly there."""
    too_small = gain.ci is not None and gain.value < TOO_SMALL and gain.ci[1] < MATTERS
    return -1 if too_small else gain.side()


def mark_photos(own: Stat, gain: Stat) -> int:
    """Clearly above 50% with photos, and clearly better than without. Not above 50%, or surely less than 5 points better, falls short."""
    if own.value <= 0.5 or (gain.ci and gain.ci[1] < PHOTOS_MATTER):
        return -1
    return int(own.side(0.5) > 0 and gain.side() > 0)


YARDSTICKS = [  # for the pairs that question 6 rests on. Fixed numbers from the leak review, made before any twin order was sent
    {"key": "signs", "share": SIGNS, "what": "Two outward signs: a short message with the photo, and a talk in the same category as the order", "source": "docs/reviews/leaks-v3.md"},
    {"key": "learned", "share": 0.78, "what": "Somebody who learned from the hidden answers how to weigh these signs and picture statistics", "source": "docs/reviews/leaks-v3.md"},
]  # fmt: skip
OUTWARD = "two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them"
PICTURES = {
    "understood": f"Google understood the pictures: with photos it is clearly above 70%, and {OUTWARD}.",
    "above_chance": f"With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: {OUTWARD}.",
    "not_the_photos": "Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.",
    "not_shown": "These pairs don't show that Google understood the pictures.",
}


def pictures_of(own: Stat, gain: Stat, met: int) -> str:
    """What question 6 allows us to say about the pictures: a key of PICTURES."""
    if met > 0:
        return "understood" if own.side(SIGNS) > 0 else "above_chance"
    return "not_the_photos" if own.side(0.5) > 0 else "not_shown"


def judge(everyday: Board, twins: Pairs, by: Callable[[Case], str] | None = None) -> list[Verdict]:
    """The eight questions, in order."""

    def rank(name: str, minus: str | None = None, on: Board = everyday) -> Part:
        what = NAMES[name] + (f" minus {NAMES[minus]}" if minus else "")
        return Part(what, "everyday", "rank", len(on), customers(on.cases), on.rank(name, minus))

    def right(pairs: Pairs, on: str, name: str, minus: str | None = None) -> Part:
        what = NAMES[name] + (f" minus {NAMES[minus]}" if minus else "")
        return Part(what, on, "right", len(pairs), len(pairs), pairs.share(name, minus))

    asked = [c for c in everyday.cases if "google_tables" in c.said]
    with_tables = everyday if len(asked) == len(everyday) else Board(asked, by=by)

    def ranked(key: str, a: str, b: str, mark: Callable[[Stat], int], on: Board = everyday) -> Verdict:
        if not {a, b} <= set(on.names):
            return Verdict(key, None)
        part = rank(a, b, on)
        note = "The gain is too small to matter." if mark(part.stat) < 0 <= part.stat.side() else ""
        return Verdict(key, mark(part.stat), [part], [rank(a, on=on)], note)

    def reading() -> Verdict:
        hard = Pairs(hard_pairs(twins.pairs), by=by)
        if not hard.has("google"):
            return Verdict("4", None)
        own = right(hard, "hard twins", "google")
        if not hard.has("gbm"):
            return Verdict("4", None, [own], note="Waits for the GBM.")
        more = right(hard, "hard twins", "google", "gbm")
        met = -1 if own.stat.side(0.5) <= 0 else int(more.stat.side() > 0)
        return Verdict("4", met, [own, more], [own])

    def calibration() -> Verdict:
        if not len(everyday):
            return Verdict("5", None)
        gap, lean = (Part(NAMES["google"], "everyday", k, len(everyday), customers(everyday.cases), everyday.scores["google"][k]) for k in ("gap", "lean"))
        way = everyday.steady("google")
        met = 1 if gap.stat.value <= CALIBRATED else -1 if gap.stat.value > MISCALIBRATED or way else 0
        return Verdict("5", met, [gap, lean], [rank("google")], {1: "Too high at every level.", -1: "Too low at every level."}.get(way, ""))

    def photos() -> Verdict:
        both = Pairs(both_showed(hard_pairs(by_photo(twins.pairs))), by=by)
        if not both.has("google", "google_no_photos"):
            return Verdict("6", None)
        on = "hard twins told by photo only, both sent a photo of some circumstance"
        own, bare, more = (right(both, on, *names) for names in (("google",), ("google_no_photos",), ("google", "google_no_photos")))
        met = mark_photos(own.stat, more.stat)
        note = PICTURES[pictures_of(own.stat, more.stat, met)] if len(both) >= FEW else ""
        return Verdict("6", met, [own, bare, more], [own], note)

    def fooled() -> Verdict:
        misled = lambda c: c.partner in MISLEADING  # noqa: E731
        others = [b for _, b in twins.pairs if (misled(b) or b.partner == "silent") and not b.unsaid]
        leads = [c for c in others if misled(c)]
        lift = lead_lift(others, misled, "google", by=by)
        if lift is None or lift.value is None:
            return Verdict("7", None)
        board = Board(leads, by=by)
        met = 1 if lift.ci and lift.ci[1] < FOOLED else -1 if lift.side(FOOLED) > 0 else 0
        on = "twins who told only old news or somebody else's problem"
        n = min(len(leads), len(others) - len(leads))
        return Verdict("7", met, [Part(NAMES["google"], on, "log_odds", n, n, lift)],
                       [Part(NAMES["google"], on, "rank", len(leads), len(leads), board.rank("google"))])  # fmt: skip

    return [ranked("M1", "google", "gbm", Stat.side), ranked("M2", "gbm_google", "control", mark_gain), ranked("3", "google", "google_tables", mark_gain, with_tables),
            reading(), calibration(), photos(), fooled(),
            ranked("8", "gbm", "gbm_tables", mark_gain)]  # fmt: skip


def verdicts(m: Material, everyday: Board, twins: Pairs) -> list[Record]:
    """Each with two harder tests that decide nothing: products redrawn instead of customers, and for M2 a formula learned from fewer customers."""
    product = lambda c: m.store.base_sku(m.store.checkouts[c.id]["line"]["sku"])  # noqa: E731
    strict = judge(Board(everyday.cases, by=product), Pairs(twins.pairs, by=product), product)
    out = []
    for v, w in zip(judge(everyday, twins), strict, strict=True):
        waits_for_past = v.id == "M2" and not (m.progress["past"] or {}).get("finished")
        out.append(v.json() | {
            "provisional": not m.progress["finished"] or waits_for_past,
            "products_redrawn": {"verdict": w.verdict, "values": [number(p.stat) for p in w.parts]} if v.parts else None,
        })  # fmt: skip
    out[0] |= {"ceiling": ceiling_of(everyday), "against_tables": against_tables(everyday), "could_find": could_find(m, everyday) if out[0]["verdict"] == "undecided" else None}
    out[3]["by_partner"] = partners_of(twins)
    out[5] |= photo_pairs_of(twins, m.mismatched) | {"yardsticks": YARDSTICKS}
    loud = [r for r in rules_of(twins) if r["above_half"]]
    if loud and out[3]["parts"]:
        told = "; ".join(f"{r['title']}: {r['hard'][0]:.1%}" for r in loud)
        out[3]["note"] = f"Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too ({told})."
    if out[1]["parts"] and (spread := refit_spread(m, everyday)) is not None:
        value, low, high = out[1]["parts"][0]["value"]
        if low is not None:
            low, high = (round(value + (-1 if x < value else 1) * sqrt((x - value) ** 2 + (1.96 * spread) ** 2), 4) for x in (low, high))
        out[1]["with_doubt_about_the_weights"] = [value, low, high]
    return out


def refit_spread(m: Material, everyday: Board) -> float | None:
    """Standard error of the gain from which past customers the formula was learned from (a jackknife over tenths of them)."""
    if not m.refits:
        return None
    one = Sample(np.zeros(len(everyday)))  # without redraws
    gains = []
    for fit in m.refits:
        said = {k: np.array([fit[k][c.id] for c in everyday.cases]) for k in ("gbm_google", "control")}
        found = rankings(one, said, everyday.odds, everyday.returned)
        gains.append(found["gbm_google"]["rank"].value - found["control"]["rank"].value)
    return sqrt((len(gains) - 1) * float(np.var(gains)))


# --- tables for the charts ---------------------------------------------------------------------------------------------------------------


AHEAD_OF_GBM_ONLY = (
    "Google is clearly ahead of the GBM, but not clearly ahead of the GBM that sees only the tables. So part of the lead may come from the conversation columns, which may have made the GBM worse."
)


def against_tables(everyday: Board) -> Record | None:
    """M1 against the GBM without conversation columns, promised in docs/goals.md because those columns did not help the GBM on past orders. Decides nothing."""
    if not {"google", "gbm", "gbm_tables"} <= set(everyday.names):
        return None
    lead, other = everyday.rank("google", "gbm"), everyday.rank("google", "gbm_tables")
    part = Part(f"{NAMES['google']} minus {NAMES['gbm_tables']}", "everyday", "rank", len(everyday), customers(everyday.cases), other)
    return part.json() | {"note": AHEAD_OF_GBM_ONLY if lead.side() > 0 >= other.side() else ""}


def could_find(m: Material, everyday: Board) -> Record | None:
    """The smallest true difference that the test finds, by the analysis made before the run, at the agreement of Google and the GBM measured now."""
    if m.power is None or not {"google", "gbm"} <= set(everyday.names):
        return None
    one = Sample(np.zeros(len(everyday)))  # without redraws
    agreement = rankings(one, {"google": everyday.said["google"]}, everyday.said["gbm"], everyday.returned)["google"]["rank"].value
    if agreement is None:  # the GBM says the same of every order
        return None
    known = sorted((r["agreement"], r["found"]) for r in m.power["rivals"])
    listed = [a for a, _ in known]
    outside = "below" if agreement < listed[0] else "above" if agreement > listed[-1] else None
    difference, orders = float(np.interp(agreement, *zip(*known))), m.power["orders"]
    found = {"difference": None if outside == "below" else round(difference, 4), "agreement": round(agreement, 3), "outside": outside, "orders": orders, "power": m.power["power"]}
    measured = f"the agreement between Google and the GBM measured here, {agreement:.2f}"
    if outside == "below":  # less agreement makes a test blunter, so the nearest value would promise too much
        return found | {"note": f"The smallest difference that could have been found is not known: the analysis made before the run starts at an agreement of {listed[0]}, and {measured}, is lower."}
    how = f"the highest that the analysis covers is {listed[-1]}, so the real figure is a little smaller" if outside else "read between the agreements listed in the analysis made before the run"
    note = (f"The test on all {orders:,} everyday orders finds a true difference of {difference:.3f} in ranking score {m.power['power']:.0%} of the time, and smaller ones less often. "
            f"This is for {measured} ({how}).")  # fmt: skip
    if len(everyday) < 0.99 * orders:
        note += f" Only {len(everyday):,} orders count here, so only larger differences are found."
    return found | {"note": note}


def partners_of(twins: Pairs) -> list[Record]:
    """Question 4 by what the other customer of the hard pair told; if that something is over, also by whether an agent answered that it is no obstacle.
    Decides nothing."""

    def row(some: list[tuple[Case, Case]]) -> Record:
        two = Pairs(some)
        return {"pairs": len(two), "few": len(two) < FEW, "right": {k: number(two.share(k)) for k in ("google", "gbm") if two.has(k)},
                "difference": number(two.share("google", "gbm")) if two.has("google", "gbm") else None}  # fmt: skip

    kinds = {key: [p for p in hard_pairs(twins.pairs) if p[1].partner == key] for key in PARTNERS if key != "silent"}
    out = [{"key": key} | row(some) for key, some in kinds.items()]
    next(x for x in out if x["key"] == "ended")["by_answer"] = [{"answered": yes} | row([p for p in kinds["ended"] if p[1].settled == yes]) for yes in (True, False)]
    return out


def moved(pairs: Pairs) -> Record:
    """In how many pairs the photos move Google from one side to the other. `tied`: it rated both customers alike, with photos or without."""
    before, after = pairs.right("google_no_photos"), pairs.right("google")
    count = lambda x, y: int(((before == x) & (after == y)).sum())  # noqa: E731
    out = {"wrong_to_right": count(0, 1), "right_to_wrong": count(1, 0), "stayed_right": count(1, 1), "stayed_wrong": count(0, 0)}
    return out | {"tied": len(pairs) - sum(out.values())}


def photo_pairs_of(twins: Pairs, mismatched: frozenset[str] | None = None) -> Record:
    """Question 6: the pairs that decide it (`both_showed`), and all hard pairs told by photo only (`all_hard`). Without photos those favour the wrong
    side, as only the other customer said something relevant in words. `noticing`: how often it is right there to pick who sent a photo of a circumstance.
    `matching_photos`: the deciding pairs without those in which the words of some such photo describe another view than the picture."""

    def row(some: Pairs) -> Record | None:
        if not some.has("google", "google_no_photos"):
            return None
        return {"pairs": len(some), "few": len(some) < FEW, "right": number(some.share("google")), "right_no_photos": number(some.share("google_no_photos")),
                "difference": number(some.share("google", "google_no_photos")), "moved": moved(some)}  # fmt: skip

    hard = Pairs(hard_pairs(by_photo(twins.pairs)))
    both, every, pictures = Pairs(both_showed(hard.pairs)), row(hard), None
    if every and all(c.shown_photo is not None for pair in hard.pairs for c in pair):
        every["noticing"] = number(share(hard.s, np.array([0.5 + 0.5 * (int(a.shown_photo) - int(b.shown_photo)) for a, b in hard.pairs])))
    if len(both) >= FEW and both.has("google", "google_no_photos"):
        own, gain = both.share("google"), both.share("google", "google_no_photos")
        pictures = pictures_of(own, gain, mark_photos(own, gain))
    clean = None
    if mismatched is not None and (clean := row(Pairs([p for p in both.pairs if p[0].truth["twin_id"] not in mismatched]))):
        clean["left_out"] = len(both) - clean["pairs"]
    return {"pictures": pictures, "both_showed": row(both), "all_hard": every, "matching_photos": clean}


def ceiling_of(board: Board) -> Record:
    """The most that conversations and photos can add to the ranking score: that of the true odds, minus that of the true odds without
    what the customer had told the shop."""
    told = np.array([c.told for c in board.cases], bool)
    without = np.log(board.odds / (1 - board.odds)) - np.array([c.truth["terms"]["clash"] if c.told else 0.0 for c in board.cases])
    ranks = rankings(board.s, {"all": board.odds, "without": without}, board.odds, board.returned)
    return {"told": int(told.sum()), "share": number(share(board.s, told)) if len(board) else None, "adds": number(ranks["all"]["rank"] - ranks["without"]["rank"])}


RULES: dict[str, tuple[str, Callable[[Case], float]]] = {
    "photos": ("More photos sent", lambda c: c.photos), "refusals": ("More returns refused", lambda c: c.refusals),
    "customer_text": ("More text by the customer", lambda c: c.customer_text), "conversations": ("More conversations", lambda c: c.conversations),
}  # fmt: skip


def rules_of(twins: Pairs) -> list[Record]:
    """Rules that read nothing: the customer with more of something is said to be the one with the problem. All should be near 50%."""

    def right(pairs: Sequence[tuple[Case, Case]], count: Callable[[Case], float]) -> Stat | None:
        return share(Sample([a.truth["twin_id"] for a, _ in pairs]), np.array([0.5 + 0.5 * np.sign(count(a) - count(b)) for a, b in pairs])) if pairs else None

    out = []
    for key, (title, count) in RULES.items():
        hard = right(hard_pairs(twins.pairs), count)
        out.append({"key": key, "title": title, "all": number(right(twins.pairs, count)), "hard": number(hard), "above_half": hard is not None and hard.side(0.5) > 0})
    return out


def twins_of(twins: Pairs) -> Record:
    def rows(some: Pairs) -> Record:
        names = [k for k in (*ORDER, "google_no_photos") if some.has(k)]
        return {"pairs": len(some), "few": len(some) < FEW, "right": {k: number(some.share(k)) for k in names},
                "differences": [{"a": a, "b": b, "right": number(some.share(a, b))} for a, b in combinations([k for k in ORDER if k in names], 2)]}  # fmt: skip

    kinds = []
    for key, title in PARTNERS.items():
        some = [p for p in twins.pairs if p[1].partner == key and not p[1].unsaid]
        kinds.append({"key": key, "title": f"The other customer {title}"} | rows(Pairs(some, GROUP_DRAWS)) | {"false_alarms": number(_yes([b for _, b in some]))})
    return rows(twins) | {"hard": rows(Pairs(hard_pairs(twins.pairs))), "partners": kinds, "rules": rules_of(twins), "unsaid": sum(b.unsaid for _, b in twins.pairs)}


def scores_of(board: Board) -> Record:
    out = {k: {name: number(stat) for name, stat in row.items()} | {"likelihood": round(float(np.average(board.said[k], weights=board.weight)), 4)}
           for k, row in board.scores.items()}  # fmt: skip
    share_back = np.full(len(board), board.returned.mean()) if len(board) else np.zeros(0)
    return {"n": len(board), "customers": customers(board.cases), "effective": {"true_odds": worth(board.s, board.odds), "returned": worth(board.s, board.returned)},
            "came_back": number(board.s.mean(board.returned)), "log_loss_of_guessing": number(log_loss(board.s, share_back, board.returned)), "of": out}


def differences_of(board: Board) -> list[Record]:
    return [{"a": a, "b": b} | {k: number(board.scores[a][k] - board.scores[b][k]) for k in ("rank", "auroc", "log_loss", "gap")}
            for a, b in combinations(board.names, 2)]  # fmt: skip


def risk_of(board: Board) -> Record:
    """Of all returns, those among the 5%, 10% and 20% of orders rated riskiest."""
    kinds = {"expected": board.odds, "came_back": board.returned.astype(float)}
    found = {k: {kind: captures(board.s, board.said[k], worth, SHARES) for kind, worth in kinds.items()} for k in board.names}
    return {
        "shares": SHARES, "of": {k: {kind: [number(x) for x in stats] for kind, stats in row.items()} for k, row in found.items()},
        "differences": [{"a": a, "b": b, "expected": [number(x - y) for x, y in zip(found[a]["expected"], found[b]["expected"])]}
                        for a, b in combinations([k for k in CONTESTANTS if k in found], 2)],
    }  # fmt: skip


def _ranges(at: np.ndarray, columns: Callable[[np.ndarray], Record]) -> list[Record]:
    return [{"from": float(EDGES[b]), "to": float(EDGES[b + 1]), "n": int((at == b).sum())} | columns(at == b) for b in range(len(EDGES) - 1) if (at == b).any()]


def calibration_of(board: Board) -> Record:
    """By range of likelihood: what was said, the true odds, and how many came back."""
    mean = lambda xs, on: round(float(np.average(xs[on], weights=board.weight[on])), 4)  # noqa: E731
    return {k: _ranges(range_of(ps), lambda on, ps=ps: {"said": mean(ps, on), "true_odds": mean(board.odds, on), "came_back": number(share(board.s, board.returned, on))})
            for k, ps in board.said.items() if k != "true_odds"}  # fmt: skip


def bands_of(board: Board) -> list[Record]:
    """By range of true odds: what everybody said on average."""
    return _ranges(range_of(board.odds), lambda on: {"true_odds": round(float(board.odds[on].mean()), 4), "came_back": number(share(board.s, board.returned, on)),
                                                     "said": {k: round(float(ps[on].mean()), 4) for k, ps in board.said.items() if k != "true_odds"}})  # fmt: skip


def _span(value: int, limits: Sequence[int], names: Sequence[str]) -> str:
    return names[sum(value >= x for x in limits)]


CONVERSATIONS = (2, 4, 8), ("1 conversation", "2 or 3 conversations", "4 to 7 conversations", "8 or more conversations")
AGO = (90, 365, 730), ("told less than 3 months ago", "told 3 to 12 months ago", "told 1 to 2 years ago", "told more than 2 years ago")
DENIED = "told no fact while being denied a return", "told a fact while being denied a return"
UNSENT = "told no fact about a return approved but never sent", "told a fact about a return approved but never sent"
HOW = {"text": "told in words only", "photo": "told by photo only", "both": "told in words and by photo"}


def everyday_groups(cases: Sequence[Case]) -> list[tuple[str, str, list[Case]]]:
    """(key, title, orders). The groups of docs/goals.md."""
    rules: list[tuple[str, str, Callable[[Case], bool]]] = [
        ("clash_told", "Runs into something the customer told", lambda c: c.told),
        *((f"clash_{k}", f"Runs into something {title}", lambda c, k=k: c.truth["told_how"] == k) for k, title in HOW.items()),
        ("clash_untold", "Runs into something never told", lambda c: bool(c.truth["clash"]) and not c.told),
        ("no_clash", "Runs into nothing", lambda c: not c.truth["clash"]),
        ("false_lead", "False lead: told, but said to be over, or no problem here", lambda c: c.lead and not c.truth["clash"]),
        *((f"last_channel_{k}", f"Last contact by {k}", lambda c, k=k: c.talks[-1]["channel"] == k) for k in ("email", "chat", "phone")),
        *((f"conversations_{n + 1}", x.capitalize(), lambda c, x=x: _span(c.conversations, *CONVERSATIONS) == x) for n, x in enumerate(CONVERSATIONS[1])),
        ("denied", "Was denied a return before", lambda c: c.denied),
        ("denied_told", "Told the shop a fact while being denied a return", lambda c: c.told_in_denied),
        ("never_denied", "Never denied a return", lambda c: not c.denied),
        ("unsent", "Had an approved return that was never sent", lambda c: c.unsent),
        ("unsent_told", "Told the shop a fact about a return approved but never sent", lambda c: c.told_in_unsent),
        ("never_unsent", "No approved return left unsent", lambda c: not c.unsent),
        ("customer_new", "Customer for less than a year", lambda c: c.customer_age < 365),
        ("customer_old", "Customer for a year or more", lambda c: c.customer_age >= 365),
        ("product_new", "On sale for less than 3 months", lambda c: c.product_age < 90),
        ("product_old", "On sale for 3 months or more", lambda c: c.product_age >= 90),
        ("no_photo", "No photo in any conversation", lambda c: c.photos == 0),
        ("with_photo", "At least one photo", lambda c: c.photos > 0),
    ]
    return [(key, title, [c for c in cases if rule(c)]) for key, title, rule in rules]


def groups_of(cases: Sequence[Case]) -> list[Record]:
    out = []
    for key, title, part in everyday_groups(cases):
        board = Board(part, GROUP_DRAWS)
        shown = [k for k in (*CONTESTANTS, "gbm_tables", "gbm_facts", "google_tables") if k in board.names]
        out.append({
            "key": key, "title": title, "n": len(part), "customers": customers(part), "few": customers(part) < FEW,
            "came_back": round(float(board.returned.mean()), 4) if part else None, "true_odds": round(float(board.odds.mean()), 4) if part else None,
            "of": {k: {"rank": number(board.order[k]["rank"]), "auroc": number(board.order[k]["auroc"]), "likelihood": round(float(board.said[k].mean()), 4)} for k in shown},
            "differences": [{"a": a, "b": b, "rank": number(board.rank(a, b))} for a, b in combinations([k for k in CONTESTANTS if k in shown], 2)],
        })  # fmt: skip
    return out


def _yes(cases: Sequence[Case], no_photos: bool = False) -> Stat | None:
    """Share of orders in which Google says that the customer told the shop of a problem with it."""
    known = [(c.cluster, float(x >= 0.5)) for c in cases if (x := c.clash_no_photos if no_photos else c.clash) is not None]
    return share(Sample([k for k, _ in known], GROUP_DRAWS), np.array([x for _, x in known])) if known else None


def _likelihoods(cases: Sequence[Case]) -> Record:
    names = [k for k in (*CONTESTANTS, "true_odds") if cases and all(k in c.said for c in cases)]
    return {k: round(float(np.mean([c.said[k] for c in cases])), 4) for k in names}


def _found(title: str, cases: Sequence[Case], pairs: Sequence[tuple[Case, Case]]) -> Record:
    """How well a kind of evidence is found: by the question `clash` on all such orders, and by the likelihood within twins."""
    two = Pairs(pairs, GROUP_DRAWS)
    return {"title": title, "n": len(cases), "customers": customers(cases), "few": customers(cases) < FEW, "found": number(_yes(cases)), "likelihood": _likelihoods(cases), "pairs": len(two),
            "few_pairs": len(two) < FEW, "right": {k: number(two.share(k)) for k in (*CONTESTANTS, "gbm_tables", "true_odds") if two.has(k)}}  # fmt: skip


def told_of(cases: Sequence[Case], pairs: Sequence[tuple[Case, Case]]) -> dict[str, list[Record]]:
    """Orders of both sets that run into something told, by how, when, where and among how much it was told."""

    def rows(name: Callable[[Case], str | None], titles: Sequence[str]) -> list[Record]:
        return [_found(x, [c for c in cases if c.told and name(c) == x], [p for p in pairs if name(p[0]) == x]) for x in titles]

    never = [c for c in cases if c.truth["clash"] and not c.told]
    return {
        "how": [*rows(lambda c: HOW.get(c.truth["told_how"]), list(HOW.values())), _found("never told", never, [])],
        "ago": rows(lambda c: c.mention and _span(c.mention.days_ago, *AGO), AGO[1]),
        "channel": rows(lambda c: c.mention and f"told by {c.mention.conversation['channel']}", [f"told by {k}" for k in ("email", "chat", "phone")]),
        "denied": rows(lambda c: DENIED[c.told_in_denied], DENIED),
        "unsent": rows(lambda c: UNSENT[c.told_in_unsent], UNSENT),
        "conversations": rows(lambda c: _span(c.conversations, *CONVERSATIONS), CONVERSATIONS[1]),
    }  # fmt: skip


def kinds_of(cases: Sequence[Case], pairs: Sequence[tuple[Case, Case]]) -> list[Record]:
    """One row per kind of circumstance: how well it is found, and how often a false lead of this kind raises an alarm."""
    kinds = sorted({k for c in cases for k in (*c.truth["clash"], *c.over, *c.truth["near_miss"])})
    out = []
    for kind in kinds:
        hit = lambda c, kind=kind: c.told and kind in set(c.truth["clash"]) & set(c.truth["told"])  # noqa: E731
        leads = [c for c in cases if not c.told and kind in (*c.over, *c.truth["near_miss"])]
        row = _found(kind, [c for c in cases if hit(c)], [p for p in pairs if hit(p[0])])
        out.append(row | {"false_leads": len(leads), "false_alarms": number(_yes(leads))})
    return sorted(out, key=lambda r: -r["n"])


def photos_of(cases: Sequence[Case], pairs: Sequence[tuple[Case, Case]]) -> Record:
    """Google with the photos against Google with "[photo attached]" in their place."""
    both = [c for c in cases if c.photos and c.truth["set"] == "everyday" and "google_no_photos" in c.said]
    board = Board(both)
    ranks = rankings(board.s, {k: np.array([c.said[k] for c in both], float) for k in ("google", "google_no_photos")}, board.odds, board.returned)
    with_, without = (ranks[k]["rank"] for k in ("google", "google_no_photos"))
    rows = []
    for how, title in HOW.items():
        two = Pairs([p for p in pairs if p[0].truth["told_how"] == how and all("google_no_photos" in c.said for c in p)])
        told = [c for c in cases if c.truth["told_how"] == how and "google_no_photos" in c.said and not c.murky]
        rows.append({"title": title, "pairs": len(two), "few": len(two) < FEW, "right": number(two.share("google")), "right_no_photos": number(two.share("google_no_photos")),
                     "difference": number(two.share("google", "google_no_photos")), "n": len(told), "found": number(_yes(told)), "found_no_photos": number(_yes(told, True))})  # fmt: skip
    return {"everyday": {"n": len(both), "customers": customers(both), "few": customers(both) < FEW, "rank": number(with_), "rank_no_photos": number(without), "difference": number(with_ - without)}, "told": rows}


def leads_of(cases: Sequence[Case], pairs: Sequence[tuple[Case, Case]]) -> Record:
    """Orders that run into nothing, though something told is on the subject. `misleading` is what question 7 is about."""
    twins = [b for _, b in pairs if not b.unsaid]
    calm = [c for c in cases if c.truth["set"] == "everyday" and not c.truth["clash"]]
    names = [k for k in (*CONTESTANTS, "google_tables", "gbm_tables") if all(k in c.said for c in cases)]

    def lift(some: Sequence[Case], lead: Callable[[Case], bool], quiet: Callable[[Case], bool]) -> Record:
        part = [c for c in some if lead(c) or quiet(c)]
        return {"n": sum(map(lead, part)), "without": sum(not lead(c) for c in part), "of": {k: number(lead_lift(part, lead, k, GROUP_DRAWS)) for k in names}}

    silent = lambda c: c.partner == "silent"  # noqa: E731
    is_a = {k: lambda c, k=k: c.partner == k for k in ("ended", "other_person", "harmless")}
    misled = lambda c: c.partner in MISLEADING  # noqa: E731
    rules = {"any": lambda c: c.lead, "ended": lambda c: bool(c.over), "near_miss": lambda c: bool(c.truth["near_miss"])}
    return {
        "lift": {"twins": {"misleading": lift(twins, misled, silent), "misleading_against_all": lift(twins, misled, lambda c: c.partner is not None)}
                 | {k: lift(twins, rule, silent) for k, rule in is_a.items()},
                 "everyday": {k: lift(calm, rule, lambda c: not c.lead) for k, rule in rules.items()}},
        "false_alarms": {k: {"n": len(part), "share": number(_yes(part))} for k, part in
                         {**{k: [c for c in calm if rule(c)] for k, rule in rules.items()}, "none": [c for c in calm if not c.lead]}.items()},
    }  # fmt: skip


def clash_of(cases: Sequence[Case]) -> dict[str, Record]:
    """How good Google's answer is to "has the customer told the shop something that makes this a bad fit?" """
    out = {}
    for name, part in {"everyday": [c for c in cases if c.truth["set"] == "everyday"], "twins": [c for c in cases if c.truth["set"] == "twin"]}.items():
        left_out = {"unclear": sum(c.unclear for c in part), "unsaid": sum(c.unsaid and not c.unclear for c in part)}
        part = [c for c in part if c.clash is not None and not c.murky]
        told = np.array([c.told for c in part], bool)
        s = Sample([c.cluster for c in part])
        auroc = rankings(s, {"clash": np.array([c.clash for c in part], float)}, told.astype(float), told)["clash"]["auroc"]
        out[name] = {"n": len(part)} | left_out | {"told": int(told.sum()), "auroc": number(auroc), "found": number(_yes([c for c in part if c.told])),
                     "false_alarms": number(_yes([c for c in part if not c.told]))}  # fmt: skip
    return out


def orders_of(cases: Sequence[Case]) -> Record:
    """One row per order for scatter plots, without any ID. Likelihoods in thousandths."""
    names = [k for k in (*ORDER, "google_no_photos") if any(k in c.said for c in cases)]
    twin = {t: n for n, t in enumerate(sorted({c.truth["twin_id"] for c in cases if c.truth["twin_id"]}))}
    small = lambda p: None if p is None else round(1000 * p)  # noqa: E731
    rows = [[twin.get(c.truth["twin_id"]), c.truth["told_how"], int(bool(c.truth["clash"])), int(c.lead), int(c.unclear), int(c.unsaid), c.partner, int(c.denied) + int(c.denied and c.told_in_denied),
             int(c.unsent) + int(c.told_in_unsent), int(c.truth["returned"]), small(c.clash), *(small(c.said.get(k)) for k in names)] for c in cases]  # fmt: skip
    at = names.index("true_odds") - len(names) if names else 0
    return {"columns": ["pair", "told_how", "clash", "false_lead", "unclear", "unsaid", "partner", "denied", "unsent", "returned", "says_clash", *names], "rows": sorted(rows, key=lambda r: (r[0] is not None, r[0] or 0, r[at]))}


# --- examples ----------------------------------------------------------------------------------------------------------------------------

DENIED_EXAMPLE = "All test orders: the customer told a fact while being denied a return"
EXAMPLE_RULE = ("From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). "
                "A customer shown already is passed over for the next one up. "
                "Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.")  # fmt: skip


def examples_of(m: Material) -> Record:
    cases = [c for c in m.cases if not c.murky]
    everyday, partner = [c for c in cases if c.truth["set"] == "everyday"], {}
    for a, b in m.pairs:
        partner |= {a.id: b, b.id: a}
    firsts, others = [a for a, _ in m.pairs], [b for _, b in m.pairs]
    calm = [c for c in everyday if not c.truth["clash"]]
    groups = [
        ("Twins: told in words", [c for c in firsts if c.truth["told_how"] == "text"]),
        ("Twins: told by photo only", [c for c in firsts if c.truth["told_how"] == "photo"]),
        ("Twins: told something that is no problem with this product", [c for c in others if c.partner == "harmless"]),
        ("Twins: told only old news or somebody else's problem", [c for c in others if c.partner in MISLEADING]),
        ("Twins: told nothing on the subject", [c for c in others if c.partner == "silent"]),
        ("Everyday: runs into something told in words", [c for c in everyday if c.truth["told_how"] == "text"]),
        ("Everyday: runs into something a photo showed", [c for c in everyday if c.truth["told_how"] in ("photo", "both")]),
        ("Everyday: runs into something never told", [c for c in everyday if c.truth["clash"] and not c.told]),
        ("Everyday: a false lead", [c for c in calm if c.lead]),
        ("Everyday: runs into nothing and came back", [c for c in calm if not c.lead and c.truth["returned"]]),
        ("Everyday: runs into nothing and was kept", [c for c in calm if not c.lead and not c.truth["returned"]]),
        (DENIED_EXAMPLE, [c for c in cases if c.told_in_denied]),
    ]  # fmt: skip
    used: set[str] = set()
    out = []
    for title, group in groups:
        ranked = sorted(group, key=lambda c: (c.said["google"], c.id))
        middle = (len(ranked) - 1) // 2
        chosen = next((c for c in ranked[middle:] + ranked[:middle][::-1] if c.customer not in used), None) if ranked else None
        if chosen:
            used.add(chosen.customer)
            out.append({"group": title, "of": len(group)} | example(m, chosen, denied=title == DENIED_EXAMPLE) | {"twin": example(m, partner[chosen.id], brief=True) if chosen.id in partner else None})
    return {"rule": EXAMPLE_RULE, "examples": out}


def example(m: Material, c: Case, brief: bool = False, denied: bool = False) -> Record:
    order, t = m.store.checkouts[c.id], c.truth
    line = order["line"]
    out = {
        "checkout_id": c.id, "as_of": order["as_of"][:10], "title": m.store.product(line["sku"])["title"], "sku": line["sku"], "size": line["size"], "price": line["unit_price"],
        "said": {k: round(v, 4) for k, v in c.said.items()}, "says_clash": c.clash, "returned": t["returned"], "cause": t["cause"], "clash": t["clash"], "told_how": t["told_how"],
        "partner": c.partner, "ended": t["ended"], "ended_unsaid": t.get("ended_unsaid"), "near_miss": t["near_miss"], "conversations": c.conversations, "photos": c.photos,
        "denied": c.denied, "told_in_denied": c.told_in_denied, "unsent": c.unsent, "told_in_unsent": c.told_in_unsent,
    }  # fmt: skip
    return out if brief else out | {"excerpt": excerpt(c, c.denied_mention if denied and c.denied_mention else c.mention)}


def excerpt(c: Case, mention: Mention | None) -> Record | None:
    """The message in which it was told, with the ones before and after; without any such, the beginning of the last conversation."""
    if not c.talks:
        return None
    talk, at = (mention.conversation, mention.message) if mention else (c.talks[-1], 0)
    first = max(0, at - 1)
    return {
        "conversation_id": talk["conversation_id"], "channel": talk["channel"], "date": talk["started_at"][:10], "about": mention and mention.kind, "left_out_before": first,
        "left_out_after": max(0, len(talk["messages"]) - at - 2),
        "messages": [{"from": x["from"], "text": x["text"][:1500], "photos": x["photos"], "told_here": mention is not None and n == at}
                     for n, x in enumerate(talk["messages"][first : at + 2], first)],
    }  # fmt: skip


# --- the report --------------------------------------------------------------------------------------------------------------------------


def notice_of(m: Material) -> str:
    p, notes = m.progress, []
    if m.mock:
        notes.append("MOCK: Google's answers are made up and the trained models' estimates are shuffled among the orders. No figure here is a finding.")
    if not p["finished"]:
        notes.append(f"PROVISIONAL: {p['scored']:,} of {p['test_orders']:,} test orders are answered in every condition compared, and only those count.")
    if p["past"] and not p["past"]["finished"]:
        notes.append(f"PROVISIONAL: GBM + Google has learned from {p['past']['answered']:,} of {p['past']['past_orders']:,} past orders.")
    return " ".join(notes + m.missing)


def build(m: Material) -> Record:
    clear = [c for c in m.cases if not c.murky]
    everyday, twin_orders = (Board([c for c in m.cases if c.truth["set"] == k]) for k in ("everyday", "twin"))
    twins, sets = Pairs(m.pairs), {"everyday": everyday, "twins": twin_orders}
    past_done = (m.progress["past"] or {}).get("finished", False)
    return {
        "mock": m.mock, "provisional": not (m.progress["finished"] and past_done), "notice": notice_of(m), "made": round(time.time()), "names": NAMES,
        "contestants": CONTESTANTS, "progress": m.progress, "verdicts": verdicts(m, everyday, twins),
        "scores": {k: scores_of(b) for k, b in sets.items()}, "differences": {k: differences_of(b) for k, b in sets.items()},
        "twins": twins_of(twins),
        "risk": {k: risk_of(b) for k, b in sets.items()}, "calibration": {k: calibration_of(b) for k, b in sets.items()}, "bands": bands_of(everyday),
        "groups": groups_of(everyday.cases), "told": told_of(clear, m.pairs), "kinds": kinds_of(clear, m.pairs), "photos": photos_of(m.cases, m.pairs),
        "false_leads": leads_of(clear, m.pairs), "clash": clash_of(m.cases), "combination": m.combination, "learning_curve": m.curve, "use": m.use,
        "examples": examples_of(m), "orders": orders_of(m.cases),
    }  # fmt: skip


class NothingYet(SystemExit):
    """The run has no order yet that could be scored."""


def write_report(run_dir: Path, past_run: Path | None = None, *, store_dir: Path | None = None, estimates_file: Path | None = None,
                 curve_file: Path | None = None) -> Record:  # fmt: skip
    """report.json and report.md in the run's folder. Returns what is in the first."""
    from .score_text import markdown

    m = gather(Path(run_dir), past_run, store_dir=store_dir, estimates_file=estimates_file, curve_file=curve_file)
    if not m.cases:
        raise NothingYet(f"{run_dir}: no test order has been answered in every condition yet, so there is nothing to score")
    report = build(m)
    write_atomic(Path(run_dir) / "report.json", json.dumps(report, ensure_ascii=False, allow_nan=False, separators=(",", ":")) + "\n")
    write_atomic(Path(run_dir) / "report.md", markdown(report))
    return report


def publish(run_dir: Path, folder: Path) -> Path:
    """Copy report.json to `folder`/results.json. A mock report never takes the place of a real one."""
    target, text = folder / "results.json", (Path(run_dir) / "report.json").read_text(encoding="utf-8")
    if json.loads(text)["mock"] and target.exists() and not json.loads(target.read_text(encoding="utf-8")).get("mock"):
        raise SystemExit(f"{target} holds real results; a mock report must not replace them")
    folder.mkdir(parents=True, exist_ok=True)
    write_atomic(target, text)
    return target
