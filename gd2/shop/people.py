"""The customers: who they are, how their lives go from January 2021 to December 2026, and what does not suit them. Hidden side of the wall.

    people = build_people(12_000, seed=1)

A census cell (data/source/population.jsonl.gz, see tools/build_population.py) is a person's state in January 2021, or at 18 if they come of age
later. From there five chains run side by side, a month at a time: work, partnership, home, family, health. Their rows come from the event rates
and the shares by age in the same census file (`Life tables` below), so that July 2024 still looks like the census. `docs/population.md` compares.
"""

from __future__ import annotations

import gzip
import json
import math
import os
from bisect import bisect_right
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from datetime import date, timedelta
from functools import lru_cache
from pathlib import Path
from random import Random
from typing import Any, Iterable, Mapping

from . import names
from .markov import Chain, Comparison, Tally, lognormal, table
from .types import CHANNELS, Circumstance, LifeEvent, Person

SOURCE = Path(__file__).resolve().parents[2] / "data" / "source"
MONTHS, FIRST_YEAR, CENSUS_MONTH = 72, 2021, 42  # January 2021 to December 2026; the census month is July 2024
LAST_DAY = date(2026, 12, 31)
MINOR = "minor"  # state of the five chains before the 18th birthday
BANDS = (18, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80)
MIDDLE = dict(zip(BANDS, (19, 22.5, 27.5, 32.5, 37.5, 42.5, 47.5, 52.5, 57.5, 62.5, 67.5, 72.5, 77.5, 86)))
WORK = ("student", "full_time", "part_time", "unemployed", "at_home", "disabled", "retired")
UNION = ("single", "partnered", "married", "divorced", "widowed")
PLACES = ("with_family", "sharing", "renting", "owning")
HEALTH = ("well", "ill", "injured", "limited", "disabled")
FAMILY = ("no_children", "expecting", "small_children", "school_children", "grown_children_home", "empty_nest")
EVENTS = ("birth moved_home bought_home married separated divorced widowed bereavement moved_in_together new_job job_loss retired started_school graduated "
          "stopped_work back_to_work partner_job_loss partner_new_job partner_retired child_left_home child_returned grandchild became_carer relative_moved_in "
          "illness injury limitation recovered new_pet pet_died new_hobby dropped_hobby income_up income_down expecting").split()
TAGS = ("cooking baking coffee tea barbecue snacks gardening diy home_decor furniture bedding cleaning kitchen_appliances audio gaming computing phone "
        "smart_home photography tv running cycling yoga strength hiking swimming team_sports fishing golf skincare makeup haircare shaving fragrance "
        "vitamins mobility womenswear menswear formalwear outerwear workwear jewellery fiction nonfiction business_books crafts painting music_making "
        "board_games puzzles stationery home_office travel car dog cat fish_tank bird party religious_festive").split()
TRAITS = ("return_habit", "impulsive", "thrift", "status", "brand_loyal", "novelty", "indecisive", "bulk", "burst", "patience", "openness", "gift_giver")


# --- time ------------------------------------------------------------------------------------------------------------

def month_start(t: int) -> date:
    return date(FIRST_YEAR + t // 12, t % 12 + 1, 1)


def month_of(day: date) -> int:
    return (day.year - FIRST_YEAR) * 12 + day.month - 1


def years_before(day: date, years: float) -> date:
    return day - timedelta(days=round(years * 365.25))


def age_on(born: date, day: date) -> int:
    return day.year - born.year - ((day.month, day.day) < (born.month, born.day))


def band_of(age: float) -> int:
    return BANDS[max(0, bisect_right(BANDS, age) - 1)]


# --- the census file -------------------------------------------------------------------------------------------------

@lru_cache(maxsize=1)
def census() -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """The head (rates and targets) and the cells."""
    with gzip.open(SOURCE / "population.jsonl.gz", "rt") as lines:
        head = json.loads(next(lines))
        return head, [json.loads(line) for line in lines]


# --- life tables -----------------------------------------------------------------------------------------------------
# Most of the rows are not written down but solved for: what must happen each month, so that people who are 42 now stand, five years on, where
# people of 47 stand in the census, given the events that the census counts (moves, weddings, divorces, deaths, births)?

Table = dict[str, dict[str, float]]
TINY = 1e-7
# NCHS, provisional births per woman and year, 2025. The census question gives similar numbers, but too many births after 40.
BIRTHS = {18: 0.0219, 20: 0.0522, 25: 0.0856, 30: 0.0962, 35: 0.0551, 40: 0.0128, 45: 0.0011}
COHABITING_WEDS = 5.0  # a couple living together marries this many times more often than someone living alone (ours)
BREAKUPS = {18: 0.22, 20: 0.2, 25: 0.15, 30: 0.13, 35: 0.12, 40: 0.11, 45: 0.1, 50: 0.09, 55: 0.08, 60: 0.07, 65: 0.06, 70: 0.05, 75: 0.05, 80: 0.04}  # a year (ours)
RECOVERS = {18: 0.33, 65: 0.18, 75: 0.1}  # share of people with a moderate limitation who lose it in a year (after Laditka; ours above 65)
ILLNESS = {18: 0.005, 45: 0.007, 65: 0.015}  # hospital-size illness, a month (NHIS)
INJURY = 0.0035  # a back, wrist, knee or shoulder out of use for weeks, a month (ours)
NEW_JOB = {18: 0.034, 30: 0.013, 45: 0.009, 55: 0.006}  # from job to job without a gap, a month
JOB_CLIMATE = {2021: 1.0, 2022: 1.1, 2023: 0.95, 2024: 0.95, 2025: 0.9, 2026: 0.85}  # quits by year (JOLTS), scaled
OLD_AGE = {"man": (0.019, 0.0865), "woman": (0.012, 0.0955)}  # yearly risk of death at 65 and its growth per year (approximate, for relatives)


def at_band(steps: Mapping[int, float], band: int) -> float:
    return steps[max(k for k in steps if k <= band)]


def monthly(yearly: float) -> float:
    return 1 - (1 - min(yearly, 0.98)) ** (1 / 12)


def _drift(stock: dict[int, dict[str, float]], band: int, state: str) -> float:
    """Change of a state's share per month of growing older."""
    i = BANDS.index(band)
    a, b = BANDS[max(0, i - 1)], BANDS[min(len(BANDS) - 1, i + 1)]
    return (stock[b].get(state, 0) - stock[a].get(state, 0)) / (MIDDLE[b] - MIDDLE[a]) / 12


def _balance(seed: Table, stock: dict[str, float], drift: dict[str, float], exits: Mapping[str, float]) -> Table:
    """Scales the columns of a table of monthly moves until inflow minus outflow of every state equals its drift. States in `exits` leave at a given
    total rate, only their destinations move."""
    scale = {s: 1.0 for s in seed}

    def rows() -> Table:
        out = {}
        for s, row in seed.items():
            moved = {to: p * scale[to] for to, p in row.items()}
            total = sum(moved.values())
            wanted = exits.get(s)
            out[s] = {to: p * wanted / total for to, p in moved.items()} if wanted and total else moved
        return out

    for _ in range(400):
        now = rows()
        for s in seed:
            inflow = sum(stock.get(o, 0) * row.get(s, 0) for o, row in now.items() if o != s)
            outflow = stock.get(s, 0) * sum(now[s].values())
            if inflow > 0:
                scale[s] = min(8.0, max(0.05, scale[s] * (max(outflow + drift[s], 0.1 * outflow, 1e-9) / inflow) ** 0.3))
    return rows()


def _with_stay(moves: Table, never_stay: Iterable[str] = ()) -> Table:
    out = {}
    for s, row in moves.items():
        if s in never_stay:
            total = sum(row.values())
            out[s] = {to: p / total for to, p in row.items()}
        else:
            out[s] = {**row, s: 1 - sum(row.values())}
    return out


def _by_band(tables: dict[Any, Table]) -> tuple[Table, dict[Any, Table]]:
    """One table as the base and the others as log multipliers, which is what `Chain` wants."""
    middle = tables[40 if 40 in tables else next(iter(tables))]
    states = {s: sorted({to for t in tables.values() for to in t[s]}) for s in middle}
    full = {k: {s: _floored(t[s], states[s]) for s in t} for k, t in tables.items()}
    base = full[40 if 40 in tables else next(iter(tables))]
    logs = {k: {s: {to: math.log(p / base[s][to]) for to, p in row.items()} for s, row in t.items()} for k, t in full.items()}
    return base, logs


def _floored(row: Mapping[str, float], targets: Iterable[str]) -> dict[str, float]:
    weights = {to: max(row.get(to, 0.0), TINY) for to in targets}
    total = sum(weights.values())
    return {to: w / total for to, w in weights.items()}


def _stocks(head: dict[str, Any], what: str) -> dict[int, dict[str, float]]:
    return {int(b): shares for b, shares in head["rates"]["stock"][what].items()}


def _union_chain(head: dict[str, Any]) -> Chain:
    """Weddings, divorces and deaths of a partner are counted by the census; how many start to live together is what is left to explain."""
    stock, rates = _stocks(head, "partnership"), head["rates"]
    ages, tables = rates["divorce"]["age"], {}
    sexes: dict[str, dict[int, Table]] = {"man": {}, "woman": {}}
    for b in BANDS:
        s = stock[b]
        free = 1 - s["married"]
        wed = {x: rates["married"][f"{b}|{x}"] for x in ("man", "woman")}
        slow = (wed["man"] + wed["woman"]) / 2 * free / (COHABITING_WEDS * s["partnered"] + free - s["partnered"])
        fast = min(0.6, COHABITING_WEDS * slow)
        pairs_up = max(0.004, (_drift(stock, b, "partnered") * 12 + s["partnered"] * (BREAKUPS[b] + fast)) / (free - s["partnered"]))
        lost = {x: max(0.0002, rates["widowed"][f"{b}|{x}"]) for x in ("man", "woman")}
        both = (lost["man"] + lost["woman"]) / 2
        alone = {"partnered": monthly(pairs_up), "married": monthly(slow)}
        split = monthly(BREAKUPS[b])
        tables[b] = _with_stay({"single": alone, "divorced": alone, "widowed": {k: v * 0.4 for k, v in alone.items()},
                                "partnered": {"married": monthly(fast), "single": split / 2, "divorced": split / 2},
                                "married": {"divorced": monthly(ages[str(b)]), "widowed": monthly(both)}})
        for x in ("man", "woman"):
            sexes[x][b] = {"married": {"widowed": math.log(lost[x] / both)}, "single": {"married": math.log(max(wed[x], 1e-3) / max((wed["man"] + wed["woman"]) / 2, 1e-3))}}
    rows, by_band = _by_band(tables)
    years = {int(y): {"married": {"divorced": math.log(max(f, 0.05))}} for y, f in rates["divorce"]["years"].items()}
    return Chain("partnership", UNION, rows, by={
        "band": by_band, "years": years,
        "sex_band": {f"{x}|{b}": t for x, per in sexes.items() for b, t in per.items()},
        # A couple that parts goes back to what each was before.
        "before": {"single": {"partnered": {"divorced": -20.0, "single": math.log(2)}}, "divorced": {"partnered": {"single": -20.0, "divorced": math.log(2)}}},
        "strain": {"job_loss": {"married": {"divorced": 0.3}, "partnered": {"single": 0.3, "divorced": 0.3}}}})


WORK_MOVES: Table = {  # a month; only the pattern matters, `_balance` sets the size
    "student": {"full_time": 0.62, "part_time": 0.14, "unemployed": 0.15, "at_home": 0.09},
    "full_time": {"part_time": 0.004, "unemployed": 0.010, "at_home": 0.002, "student": 0.0006, "disabled": 0.0004, "retired": 0.002},
    "part_time": {"full_time": 0.03, "unemployed": 0.012, "at_home": 0.01, "student": 0.002, "disabled": 0.001, "retired": 0.004},
    "unemployed": {"full_time": 0.72, "part_time": 0.14, "at_home": 0.1, "student": 0.01, "disabled": 0.01, "retired": 0.02},
    "at_home": {"full_time": 0.018, "part_time": 0.014, "unemployed": 0.012, "student": 0.003, "disabled": 0.001, "retired": 0.004},
    "disabled": {"part_time": 0.003, "full_time": 0.001, "at_home": 0.002, "retired": 0.004},
    "retired": {"part_time": 0.0018, "full_time": 0.0007},
}
UNEMPLOYED_MONTHS, STUDENT_MONTHS = 3.5, 26.0  # means of the drawn durations


def _work_chain(head: dict[str, Any]) -> Chain:
    stock, tables = _stocks(head, "work"), {}
    for b in BANDS:
        seed = {s: {to: p for to, p in row.items() if (to != "retired" or b >= 50) and (to != "student" or b <= 30)} for s, row in WORK_MOVES.items()}
        drift = {s: _drift(stock, b, s) for s in WORK}
        moves = _balance(seed, stock[b], drift, {"unemployed": 1 / UNEMPLOYED_MONTHS, "student": 1 / STUDENT_MONTHS})
        tables[b] = _with_stay(moves, never_stay=("unemployed", "student"))
    rows, by_band = _by_band(tables)
    stop = {"full_time": {"retired": 0.7}, "part_time": {"retired": 0.7}, "unemployed": {"retired": 0.7}}
    over = {s: {"retired": 12.0} for s in ("at_home", "disabled")}  # from 62 on, the census file calls everybody without work retired
    never = {s: {"disabled": -12.0, "at_home": -12.0} for s in ("full_time", "part_time", "unemployed", "retired")}
    old = {s: {**over.get(s, {}), **never.get(s, {})} for s in {*over, *never}}
    peak = {s: {**old.get(s, {}), **stop.get(s, {})} for s in {*old, *stop}}
    home = {s: {"at_home": 1.0} for s in ("full_time", "part_time", "unemployed")}
    return Chain("work", WORK, rows, by={
        "band": by_band, "point": {"peak": peak, "old": old},
        "sex": {"woman": {s: {"at_home": 0.3} for s in home} | {"at_home": {"full_time": -0.2}}, "man": {s: {"at_home": -0.4} for s in home} | {"at_home": {"full_time": 0.3}}},
        "baby": {"woman": {s: {"at_home": 1.7} for s in home}},
        "means": {0: {"full_time": {"unemployed": 0.4}, "at_home": {"full_time": -0.2}}, 2: {"full_time": {"unemployed": -0.4}}},
        "health": {"disabled": {s: {"disabled": 2.0, "retired": 1.0, "at_home": 1.0} for s in ("full_time", "part_time", "unemployed")},
                   "limited": {s: {"disabled": 1.0, "retired": 0.3} for s in ("full_time", "part_time", "unemployed")}},
    }, durations={"unemployed": lognormal(2, 1.05, high=36), "student": table({m: 1 for m in range(6, 47)})})


MOVE_SEED: Table = {  # where movers go, before the census margins
    "with_family": {"with_family": 0.15, "sharing": 0.2, "renting": 0.45, "owning": 0.2}, "sharing": {"with_family": 0.15, "sharing": 0.45, "renting": 0.35, "owning": 0.05},
    "renting": {"with_family": 0.07, "sharing": 0.06, "renting": 0.6, "owning": 0.27}, "owning": {"with_family": 0.03, "sharing": 0.02, "renting": 0.3, "owning": 0.65},
}
PUSHES = {"break_up": 1.5, "couple": 1.5, "new_job": 0.6, "birth": 0.5, "job_loss": 0.4, "retired": 0.4}  # log, on moving, for six months


def _home_chains(head: dict[str, Any]) -> tuple[Chain, Chain]:
    """Who moves, and where to. Inflow: the movers of the last year as the census finds them. Outflow: the same, minus the growth with age."""
    stock, arrived = _stocks(head, "place"), head["rates"]["moved_by_place"]
    stays, leads = {}, {}
    for b in BANDS:
        s = stock[b]
        inflow = {p: s[p] * arrived[f"{b}|{p}"] for p in PLACES}
        outflow = {p: max(0.25 * inflow[p], inflow[p] - 12 * _drift(stock, b, p)) for p in PLACES}
        total = sum(inflow.values()) / sum(outflow.values())
        flow = {p: dict(MOVE_SEED[p]) for p in PLACES}
        for _ in range(200):
            for p in PLACES:
                size = sum(flow[p].values())
                flow[p] = {to: f * outflow[p] * total / size for to, f in flow[p].items()}
            for to in PLACES:
                size = sum(flow[p][to] for p in PLACES)
                for p in PLACES:
                    flow[p][to] *= inflow[to] / size
        for p in PLACES:
            chance = monthly(min(0.75, sum(flow[p].values()) / s[p])) * 0.9  # the pushes add the rest
            stays[f"{p}|{b}"] = {"stay": {"move": chance, "stay": 1 - chance}, "move": {"stay": 1.0}}
        leads[b] = {p: {to: f / sum(row.values()) for to, f in row.items()} for p, row in flow.items()}
    rows, by = _by_band(stays)
    move = Chain("move", ("stay", "move"), rows, by={"from_band": by, "push": {k: {"stay": {"move": v}} for k, v in PUSHES.items()}})
    rows, by = _by_band(leads)
    destination = Chain("home", PLACES, rows, by={
        "band": by,
        "couple": {True: {"*": {"sharing": -4.0, "with_family": -1.0, "owning": 0.35}}, False: {"*": {"owning": -0.45, "with_family": 0.3}}},
        "kids": {True: {"*": {"sharing": -1.5, "owning": 0.2}}},
        "means": {0: {"*": {"owning": -1.0, "with_family": 0.2}}, 2: {"*": {"owning": 0.7, "sharing": -0.4}}}})
    return move, destination


def _fertility_chain(head: dict[str, Any]) -> Chain:
    """`open` -> `expecting` for 7 months (as long as the household knows) -> `resting` for a year. Counted for the woman in the couple."""
    census_rate, by_couple = head["rates"]["birth"], head["rates"]["birth_by_couple"]
    tables = {}
    for b in BIRTHS:
        for couple in ("couple", "alone"):
            yearly = by_couple[f"{b}|{couple}"] * BIRTHS[b] / census_rate[str(b)]
            chance = yearly / (12 - 19 * yearly)  # nobody conceives during the 19 months of `expecting` and `resting`
            tables[f"{couple}|{b}"] = {"open": {"expecting": chance, "open": 1 - chance}, "expecting": {"resting": 1.0}, "resting": {"open": 1.0}}
    rows, by = _by_band(tables)
    parity = {0: -0.1, 1: 0.4, 2: -0.5, 3: -0.8}
    return Chain("fertility", ("open", "expecting", "resting"), rows,
                 by={"couple_band": by, "children": {k: {"open": {"expecting": v}} for k, v in parity.items()}},
                 durations={"expecting": table({7: 1}), "resting": table({m: 1 for m in range(9, 16)})})


def _health_chain(head: dict[str, Any]) -> Chain:
    raw, tables = _stocks(head, "limits"), {}
    stock = {b: {"well": s["0"], "limited": s["1"], "disabled": s["2"]} for b, s in raw.items()}
    for b in BANDS:
        better = monthly(at_band(RECOVERS, b))
        seed = {"well": {"limited": 0.003, "disabled": 0.0006}, "limited": {"well": better, "disabled": 0.006}, "disabled": {"limited": 0.006, "well": 0.002}}
        moves = _balance(seed, stock[b], {s: _drift(stock, b, s) for s in seed}, {})
        ill = at_band(ILLNESS, b)
        moves["well"] |= {"ill": ill, "injured": INJURY}
        moves["limited"] |= {"ill": ill * 1.5, "injured": INJURY}
        moves["disabled"] |= {"ill": ill * 1.5}
        moves["ill"] = {"well": 0.94, "limited": 0.045, "disabled": 0.015}
        moves["injured"] = {"well": 0.94, "limited": 0.055, "disabled": 0.005}
        tables[b] = _with_stay(moves, never_stay=("ill", "injured"))
    rows, by_band = _by_band(tables)
    back = {"limited": {"well": -5.0, "limited": 3.0}, "disabled": {"well": -5.0, "limited": -2.0, "disabled": 4.0}}  # an illness does not cure what was there before
    return Chain("health", HEALTH, rows, by={"band": by_band, "before": {k: {"ill": v, "injured": v} for k, v in back.items()}},
                 durations={"ill": lognormal(2, 0.7, high=18), "injured": lognormal(2.5, 0.6, high=14)})


def _child_chain(head: dict[str, Any]) -> Chain:
    """Children leave home at the pace at which people of their age stop living with family, and some come back."""
    years = {17: 0.05, 18: 0.24, 19: 0.22, 20: 0.2, 21: 0.2, 22: 0.22, 23: 0.24, 24: 0.24, 25: 0.22, 26: 0.2, 27: 0.18, 30: 0.12, 40: 0.06}
    back = {a: 0.08 if a < 24 else 0.05 if a < 28 else 0.015 if a < 35 else 0.003 for a in years}
    tables = {a: _with_stay({"home": {"away": monthly(p)}, "away": {"home": monthly(back[a])}}) for a, p in years.items()}
    rows, by = _by_band(tables)
    return Chain("child", ("home", "away"), rows, by={"age": by})


def _pet_chain() -> Chain:
    """One step a month: does an animal join? Set against the deaths, so that ownership stays level (61.7% dog or cat, 45% dog, 33% cat)."""
    rows = {"none": {"dog": 0.0042, "cat": 0.0024, "other": 0.0007, "none": 0.9927}, **{s: {"none": 1.0} for s in ("dog", "cat", "other")}}
    return Chain("pet", ("none", "dog", "cat", "other"), rows, by={
        "has": {"dog": {"none": {"dog": 0.25, "cat": 0.0}}, "cat": {"none": {"dog": -0.2, "cat": 1.0}}, "both": {"none": {"dog": 0.1, "cat": 0.5}}},
        "home": {"small": {"none": {"dog": -0.9, "cat": 0.0}}, "house": {"none": {"dog": 0.25}}, "shared": {"none": {"dog": -1.6, "cat": -1.0}}},
        "age": {"old": {"none": {"dog": -0.7, "cat": -0.6}}, "kids": {"none": {"dog": 0.35, "cat": 0.2, "other": 1.0}}}})


@lru_cache(maxsize=1)
def life_chains() -> dict[str, Chain]:
    """Every chain that moves a life. The states of `work`, `partnership`, `home` and `health` are the ones in `Person.states`; the family state is
    read off the children, whom `fertility` and `child` bring and take."""
    head = census()[0]
    move, destination = _home_chains(head)
    return {"work": _work_chain(head), "partnership": _union_chain(head), "move": move, "home": destination, "fertility": _fertility_chain(head),
            "child": _child_chain(head), "health": _health_chain(head), "pet": _pet_chain()}


# --- one life --------------------------------------------------------------------------------------------------------

SETTINGS = ("urban", "suburban", "rural")
HOUSES = ("detached", "attached", "mobile_home")
DOG_SIZES = {"small": 0.42, "medium": 0.28, "large": 0.23, "giant": 0.07}
DOG_YEARS = {"small": 13.5, "medium": 12.0, "large": 10.5, "giant": 8.5}
LIMITS = {"walking": 0.42, "hands": 0.2, "sight": 0.08, "hearing": 0.12, "energy": 0.18}
INJURIES = {"back": 0.36, "wrist": 0.2, "knee": 0.18, "shoulder": 0.14, "ankle": 0.12}


@lru_cache(maxsize=1)
def donors() -> dict[Any, list[dict[str, Any]]]:
    """Cells to take a home, a job or a partner from, so that new parts of a life hang together too."""
    index: dict[Any, list[dict[str, Any]]] = defaultdict(list)
    for c in census()[1]:
        size, rich = min(4, 1 + len(c["household"])), means_of(c["income"], 1 + len(c["household"]))
        place = c["place"]
        index["home", place, size, rich, c["region"]].append(c)
        index["home", place, size].append(c)
        index["home", place].append(c)
        if c["work"] in ("full_time", "part_time"):
            index["job", c["work"], c["sex"], c["edu"], min(6, c["age"] // 10)].append(c)
            index["job", c["work"], c["sex"]].append(c)
        index["adult", c["sex"], c["edu"], c["age"] // 5].append(c)
        index["adult", c["sex"]].append(c)
    return dict(index)


def donor(rng: Random, *keys: tuple[Any, ...]) -> dict[str, Any]:
    index = donors()
    options = next(index[k] for k in keys if len(index.get(k, ())) >= (8 if k is not keys[-1] else 1))
    return options[int(rng.random() * len(options))]


def means_of(income: float, size: int) -> int:
    """0 low, 1 middle, 2 high: household income per head on the usual square root scale, thirds of the census adults."""
    each = income / math.sqrt(size)
    return 0 if each < 40_000 else 1 if each < 76_000 else 2


def pick(rng: Random, weights: Mapping[Any, float]) -> Any:
    return rng.choices(list(weights), list(weights.values()))[0]


def death_day(rng: Random, sex: str, born: date, alive_on: date) -> date:
    """Gompertz: the risk grows by a fixed share every year."""
    at65, growth = OLD_AGE[sex]
    now = (alive_on - born).days / 365.25
    hazard = at65 * math.exp(growth * (now - 65))
    years = math.log(1 - growth * math.log(1 - rng.random()) / hazard) / growth
    return alive_on + timedelta(days=int(min(years, 80) * 365.25) + 1)


class Life:
    """Moves one person from their first month to December 2026."""

    def __init__(self, cell: Mapping[str, Any], start: int, rng: Random, tallies: Mapping[str, Tally] | None = None) -> None:
        self.rng, self.cell, self.t, self.chains = rng, cell, start, life_chains()
        self.tally = tallies or {}
        self.sex, self.region = cell["sex"], cell["region"]
        today = self.today = month_start(start)
        age = cell["age"] if start == 0 else 18
        self.born = years_before(today, age + (rng.random() if start == 0 else rng.random() / 12))
        self.taken: set[str] = set()
        self.name = self._name(self.sex, self.born.year)
        self.events: list[LifeEvent] = []
        self.states: dict[str, list[str]] = {k: [MINOR] * start for k in ("work", "partnership", "home", "family", "health")}
        self.edu, self.work, self.occupation = cell["edu"], cell["work"], cell["occupation"]
        self.enrolled = bool(cell["enrolled"]) and age < 35
        self.union, self.place = cell["partnership"], cell["place"]
        self.pushes: list[tuple[int, str]] = []
        self._people(age)
        self._health()
        self._money()
        self._pets()
        rich = means_of(cell["income"], 1 + len(cell["household"]))
        self.homes = [{"from": years_before(today, cell["years_in_home"] + rng.random()), "place": self.place, **self._home_of(cell, rich)}]
        self.settled = 0
        self.fertility, self.fertility_left = "open", 0
        if (young := self._youngest()) and (today - young["born"]).days < 330:
            self.fertility, self.fertility_left = "resting", 9
        self.work_left = 0
        if self.work in self.chains["work"].durations:
            full = self.chains["work"].durations[self.work](rng)
            self.work_left = max(1, round(full * rng.random())) if self.work == "student" else full  # a spell met on the way is a long one
        if self.enrolled and self.work != "student":
            self.degree_month: int | None = start + rng.randint(3, 40)
        else:
            self.degree_month = None

    # setting up

    def _name(self, sex: str, year: int, own: bool = True) -> str:
        c = self.cell
        if not own and self.rng.random() < 0.15:
            return names.first_name(self.rng, sex, year, taken=self.taken)
        return names.first_name(self.rng, sex, year, c["group"], c["language"], bool(c["foreign"]) and year < 2005, self.taken)

    def _member(self, relation: str, sex: str, born: date, since: date, **more: Any) -> dict[str, Any]:
        return {"relation": relation, "name": self._name(sex, born.year, own=relation != "housemate"), "sex": sex, "born": born, "from": max(since, born),
                "until": None, **more}

    def _people(self, age: int) -> None:
        rng, cell, today = self.rng, self.cell, self.today
        self.household: list[dict[str, Any]] = []
        self.kin: list[dict[str, Any]] = []  # close family elsewhere
        self.partner: dict[str, Any] | None = None
        self.before = "divorced" if self.union == "partnered" and cell["married_years"] is not None else "single"
        together = 0.0
        if self.union == "married":
            together = min(age - 17, cell["married_years"] or 0) + rng.random()
        elif self.union == "partnered":
            together = min(age - 17.0, rng.expovariate(1 / 4)) + rng.random() * 0.5
        self.since = years_before(today, max(0.1, together))
        for relation, other, sex, works in cell["household"]:
            born = years_before(today, other + rng.random())
            if relation == "partner":
                self.partner = self._member("partner", sex, born, years_before(self.since, 0 if self.union == "partnered" else rng.random() * 2))
                self.partner |= {"work": "full_time" if works else "retired" if other >= 62 else "at_home", "work_left": 0}
                self.household.append(self.partner)
                continue
            if relation == "child":
                limit = date(self.born.year + 16, self.born.month, 15)
                born = max(born, limit)
            if relation == "parent":
                born = min(born, date(self.born.year - 16, self.born.month, 15))
                if any(m["relation"] == "parent" and m["sex"] == sex for m in self.household):
                    relation = "relative"
            since = self.born if relation in ("parent", "sibling", "grandparent") else born if relation == "child" else years_before(today, rng.random() * 6)
            self.household.append(self._member(relation, sex, born, since))
        if self.union in ("married", "partnered") and not self.partner:
            sex = "man" if self.sex == "woman" else "woman"
            self.partner = self._member("partner", sex, years_before(today, max(18, age + rng.gauss(0, 4))), self.since) | {"work": "full_time", "work_left": 0, "apart": True}
        self._parents(age)
        self._grown_children(age)

    def _parents(self, age: int) -> None:
        rng = self.rng
        have = {m["sex"]: m for m in self.household if m["relation"] == "parent"}
        mother_at = min(44.0, max(16.0, rng.gauss(27 if self.born.year > 1975 else 26, 5.5)))
        for sex, older in (("woman", 0.0), ("man", rng.gauss(2.5, 3.5))):
            if sex in have:
                have[sex]["dies"] = death_day(rng, sex, have[sex]["born"], self.today)
                self.kin.append(have[sex])
                continue
            born = years_before(self.born, max(16.5, mother_at + older))
            dies = death_day(rng, sex, born, self.born)
            if dies > self.today and not (sex == "man" and rng.random() < 0.08):  # some never knew him
                self.kin.append(self._member("parent", sex, born, born) | {"dies": dies})
        for m in self.household:
            if m["relation"] in ("grandparent", "relative", "sibling") and (self.today - m["born"]).days > 50 * 365:
                m["dies"] = death_day(rng, m["sex"], m["born"], self.today)

    def _grown_children(self, age: int) -> None:
        """The census file knows only the children at home. The others are drawn: about 84% of women past 45 have any."""
        rng, at_home = self.rng, [m for m in self.household if m["relation"] == "child"]
        ever = self.union in ("married", "divorced", "widowed")
        if age >= 40 and (at_home or rng.random() < (0.86 if ever else 0.38)):
            total = pick(rng, {1: 0.24, 2: 0.42, 3: 0.21, 4: 0.09, 5: 0.04})
            first = rng.gauss(25.5 if self.sex == "woman" else 27.5, 4.5)
            for i in range(total - len(at_home)):
                child_age = age - max(18.0, first + i * rng.uniform(1.8, 3.6))
                if child_age >= 19 + 5 * rng.random():
                    born = years_before(self.today, child_age)
                    self.kin.append(self._member("child", rng.choice(("man", "woman")), born, born))
        elif 26 <= age < 50 and self.union in ("divorced", "single") and self.sex == "man" and rng.random() < (0.35 if self.union == "divorced" else 0.08):
            for _ in range(rng.choice((1, 1, 2))):  # they live with their mother
                born = years_before(self.today, rng.uniform(1, min(17, age - 19)))
                self.kin.append(self._member("child", rng.choice(("man", "woman")), born, born))
        for child in [m for m in self.kin if m["relation"] == "child"]:
            years = (self.today - child["born"]).days / 365.25
            for _ in range(sum(rng.random() < 0.75 for _ in range(2))):
                if years > 27 and rng.random() < min(0.9, (years - 25) / 18):
                    born = years_before(self.today, rng.uniform(0, min(years - 21, 24)))
                    self.kin.append(self._member("grandchild", rng.choice(("man", "woman")), born, born))

    def _health(self) -> None:
        rng, n = self.rng, self.cell["difficulties"]
        self.health = "well" if n == 0 else "limited" if n == 1 else "disabled"
        self.health_left, self.health_before = 0, self.health
        self.complaints: list[dict[str, Any]] = []  # {"what", "kind", "from", "until"}
        if n:
            what = "sight" if self.cell["sight"] else "walking" if self.cell["walking"] else pick(rng, {k: v for k, v in LIMITS.items() if k not in ("walking", "sight")})
            self.complaints.append({"what": "limitation", "kind": what, "from": years_before(self.today, rng.expovariate(1 / 5)), "until": None})

    def _money(self) -> None:
        cell = self.cell
        self.own = float(min(cell["own_income"], cell["income"]))
        rest = max(0.0, cell["income"] - self.own)
        works = self.partner and self.partner["work"] in ("full_time", "retired") and not self.partner.get("apart")
        adults = sum(m["relation"] != "partner" and self.years(m) >= 18 for m in self.household)
        share = 0.0 if not self.partner or self.partner.get("apart") else (1.0 if not adults else 0.7 if works else 0.1)
        self.theirs, self.others = rest * share, rest * (1 - share)
        self.wage = max(self.own, 16_000.0) if self.work == "full_time" else None
        self.partner_wage = self.theirs if works else None
        self.incomes: list[tuple[date, int]] = []
        self._book(self.today, silent=True)

    def _pets(self) -> None:
        """At the start: 45% have a dog and 33% a cat (Ipsos for ASPCA, 2021), more in houses and with children, fewer among the old and in shared flats."""
        rng, cell = self.rng, self.cell
        self.pets: list[dict[str, Any]] = []
        house, age = cell["home"] in HOUSES, self.age
        tilt = (0.45 if house else -0.75) + (0.3 if self._children() else 0) - (0.75 if age >= 72 else 0.25 if age >= 62 else 0) - (0.6 if self.place == "sharing" else 0)
        dog = rng.random() < 1 / (1 + math.exp(0.33 - tilt))
        cat = rng.random() < 1 / (1 + math.exp(0.72 - 0.5 * tilt - (0.35 if dog else 0)))
        for kind, has in (("dog", dog), ("dog", dog and rng.random() < 0.28), ("cat", cat), ("cat", cat and rng.random() < 0.4), ("other", rng.random() < 0.08)):
            if has:
                self._get_pet(kind, self.today, old=True)

    def _get_pet(self, kind: str, day: date, old: bool = False) -> dict[str, Any]:
        rng = self.rng
        if kind == "other":
            kind = pick(rng, {"fish_tank": 0.45, "bird": 0.25, "rabbit": 0.15, "hamster": 0.15})
        size = pick(rng, DOG_SIZES) if kind == "dog" else None
        span = {"dog": DOG_YEARS.get(size or "", 12), "cat": 14.5, "fish_tank": 6, "bird": 12, "rabbit": 8, "hamster": 2.3}[kind]
        lives = max(0.5, rng.gauss(span, span * 0.2))
        years = rng.random() * lives * 0.95 if old else (0.2 if rng.random() < 0.6 else rng.random() * lives * 0.5)
        born = years_before(day, years)
        since = years_before(day, years * (1 if rng.random() < 0.7 else rng.random())) if old else day
        name = None if kind == "fish_tank" else rng.choice([x for x in names.PETS if x not in self.taken])
        self.taken.add(name or "")
        pet = {"kind": kind, "size": size, "name": name, "born": born, "from": since, "until": None, "dies": born + timedelta(days=int(lives * 365.25))}
        pet["dies"] = max(pet["dies"], day + timedelta(days=20))
        self.pets.append(pet)
        return pet

    # looking

    @property
    def age(self) -> float:
        return (self.today - self.born).days / 365.25

    def years(self, m: Mapping[str, Any]) -> float:
        return (self.today - m["born"]).days / 365.25

    def _children(self, under: float = 18) -> list[dict[str, Any]]:
        return [m for m in self.household if m["relation"] == "child" and m["until"] is None and m["born"] <= self.today and self.years(m) < under]

    def _youngest(self) -> dict[str, Any] | None:
        return max(self._children(), key=lambda m: m["born"], default=None)

    def _present(self) -> list[dict[str, Any]]:
        return [m for m in self.household if m["until"] is None and m["from"] <= self.today]

    @property
    def income(self) -> float:
        return self.own + self.theirs + self.others

    @property
    def means(self) -> int:
        return means_of(self.income, 1 + len(self._present()))

    def _push(self) -> str | None:
        live = [k for t, k in self.pushes if self.t - t <= 6]
        return max(live, key=lambda k: PUSHES.get(k, 0), default=None)

    # happenings

    def _happens(self, day: date, event: str, note: str = "") -> None:
        self.events.append(LifeEvent(day, event, note))

    def _step(self, chain: str, state: str, **given: Any) -> str:
        return self.chains[chain].step(self.rng, state, tally=self.tally.get(chain), **given)

    def _day(self) -> date:
        return self.today + timedelta(days=self.rng.randrange(28))

    def run(self) -> None:
        self._record()
        while self.t < MONTHS - 1:
            self.t += 1
            self.today = month_start(self.t)
            self._health_month()
            self._union_month()
            self._birth_month()
            self._children_month()
            self._relatives_month()
            self._work_month()
            self._home_month()
            self._pets_month()
            if self.today.month == 1:
                self._raise()
            self._record()
        for pet in self.pets:
            pet.pop("dies")

    def _record(self) -> None:
        for chain, state in (("work", self.work), ("partnership", self.union), ("home", self.place), ("health", self.health), ("family", self._family())):
            self.states[chain].append(state)

    def _family(self) -> str:
        if self.fertility == "expecting" and self._due():
            return "expecting"
        if young := self._youngest():
            return "small_children" if self.years(young) < 6 else "school_children"
        if self._children(under=99):
            return "grown_children_home"
        return "empty_nest" if any(m["relation"] == "child" for m in self.kin) else "no_children"

    def _due(self) -> dict[str, Any] | None:
        return next((m for m in self.household if m["relation"] == "child" and m["until"] is None and m["born"] > self.today), None)

    def _health_month(self) -> None:
        if self.health_left > 1:
            self.health_left -= 1
            return
        before = {"limited": "limited", "disabled": "disabled"}.get(self.health_before) if self.health in ("ill", "injured") else None
        old, new = self.health, self._step("health", self.health, band=band_of(self.age), before=before)
        if new == old:
            return
        rng, day = self.rng, self._day()
        durations = self.chains["health"].durations
        if new in durations:
            self.health_before, self.health_left = old, durations[new](rng)
            kind = pick(rng, INJURIES) if new == "injured" else pick(rng, names.ILLNESSES)
            self.complaints.append({"what": "injury" if new == "injured" else "illness", "kind": kind, "from": day, "until": None})
            self._happens(day, "injury" if new == "injured" else "illness", kind)
        else:
            lasting = next((c for c in self.complaints if c["what"] == "limitation" and c["until"] is None), None)
            for c in self.complaints:
                if c["until"] is None and (c["what"] != "limitation" or new == "well"):
                    c["until"] = max(day, c["from"] + timedelta(days=9))
            if new in ("limited", "disabled") and not lasting:
                weights = LIMITS | ({"walking": 0.7} if self.age > 65 else {})
                kind = pick(rng, weights)
                self.complaints.append({"what": "limitation", "kind": kind, "from": day, "until": None})
                self._happens(day, "limitation", kind)
            elif new == "well":
                self._happens(day, "recovered", next(c for c in reversed(self.complaints))["kind"])
        self.health = new

    def _union_month(self) -> None:
        band = band_of(self.age)
        given: dict[str, Any] = {"band": band, "sex_band": f"{self.sex}|{band}"}
        if self.union == "married":
            given["years"] = max(y for y in (0, 2, 4, 6, 8, 11, 16, 21, 31) if y <= (self.today - self.since).days / 365.25)
        if self.union == "partnered":
            given["before"] = self.before
        if any(k == "job_loss" and self.t - t <= 6 for t, k in self.pushes):
            given["strain"] = "job_loss"
        old, new = self.union, self._step("partnership", self.union, **given)
        if new == old:
            return
        day, partner = self._day(), self.partner
        self.union = new
        if new == "widowed":
            assert partner
            partner["until"] = partner["died"] = day
            self._happens(day, "widowed", partner["name"])
            self._partner_leaves()
        elif old in ("married", "partnered") and new in ("single", "divorced"):
            assert partner
            self._part(day, "divorced" if old == "married" else "separated")
        elif old == "partnered":
            assert partner
            self.since = day
            self._happens(day, "married", partner["name"])
        else:
            self.before = "single" if old == "single" else "divorced"
            self._meet(day, new)

    def _meet(self, day: date, new: str) -> None:
        rng = self.rng
        same = rng.random() < 0.05
        sex = self.sex if same else "man" if self.sex == "woman" else "woman"
        gap = rng.gauss(2 if self.sex == "woman" else -2, 3 + self.age / 15)
        years = max(19.0 if self.age >= 21 else 18.0, self.age / 2 + 7, self.age + gap)
        like = donor(rng, ("adult", sex, self.edu, int(years) // 5), ("adult", sex))
        working = like["work"] in ("full_time", "part_time")
        self.partner = self._member("partner", sex, years_before(day, years), day) | {"work": "full_time" if working else "retired" if years >= 62 else "at_home", "work_left": 0}
        self.household.append(self.partner)
        self.theirs = float(like["own_income"])
        self.partner_wage = max(self.theirs, 12_000.0) if working else None
        self.since = day
        self._happens(day, "married" if new == "married" else "moved_in_together", self.partner["name"])
        if 27 <= years <= 48 and rng.random() < 0.16:
            for _ in range(rng.choice((1, 1, 2))):
                born = years_before(day, rng.uniform(2, min(16, years - 20)))
                self.household.append(self._member("child", rng.choice(("man", "woman")), born, day, step=True))
        if self.place in ("with_family", "sharing"):
            self._relocate(day, self._destination())
        else:
            self.pushes.append((self.t, "couple"))
        self._book(day)

    def _partner_leaves(self) -> None:
        self.partner, self.theirs, self.partner_wage = None, 0.0, None
        self._book(self.today, silent=True)

    def _part(self, day: date, event: str) -> None:
        rng, partner = self.rng, self.partner
        assert partner
        partner["until"] = day
        self._happens(day, event, partner["name"])
        with_me = rng.random() < (0.78 if self.sex == "woman" else 0.4)
        for m in self.household:
            if m["relation"] == "child" and m["until"] is None and (m.get("step") or (not with_me and (day - m["born"]).days < 18 * 365)):
                m["until"] = day
                if not m.get("step"):
                    self.kin.append({**m, "until": None})
        for pet in self.pets:
            if pet["until"] is None and pet["kind"] in ("dog", "cat") and rng.random() < 0.35:
                pet["until"], pet["left"] = day, "went with " + partner["name"]
        self._partner_leaves()
        if self.place == "with_family" or rng.random() < 0.4:
            self._relocate(day, self._destination())
        else:
            self.pushes.append((self.t, "break_up"))

    def _birth_month(self) -> None:
        mother = self if self.sex == "woman" else self.partner if self.partner and self.partner["sex"] == "woman" and not self.partner.get("apart") else None
        if mother is None or self.fertility != "open":
            self.fertility_left -= 1
            if self.fertility == "expecting":
                due = self._due_soon()
                if due is None:  # the parents have parted
                    self.fertility = "open"
                elif due["born"] < month_start(self.t + 1):
                    self.fertility = self._step("fertility", "expecting")
                    self.fertility_left = self.chains["fertility"].durations["resting"](self.rng)
                    self._happens(due["born"], "birth", due["name"])
                    self.pushes.append((self.t, "birth"))
            elif self.fertility == "resting" and self.fertility_left <= 0:
                self.fertility = self._step("fertility", "resting")
            return
        years = (self.today - mother.born).days / 365.25 if mother is self else self.years(mother)  # type: ignore[arg-type,union-attr]
        if years >= 50 or years < 18:
            return
        if mother is self and self.partner and self.partner["sex"] == "woman" and self.rng.random() < 0.6:
            return
        couple = "couple" if self.partner else "alone"
        children = sum(m["relation"] == "child" and not m.get("step") for m in self.household) + sum(m["relation"] == "child" and m["until"] is None for m in self.kin)
        band = max(b for b in BIRTHS if b <= years)
        self.fertility = self._step("fertility", "open", couple_band=f"{couple}|{band}", children=min(3, children))
        if self.fertility == "expecting":
            born = month_start(self.t + self.chains["fertility"].durations["expecting"](self.rng)) + timedelta(days=self.rng.randrange(28))
            child = self._member("child", self.rng.choice(("man", "woman")), born, born)
            self.household.append(child)
            self._happens(self._day(), "expecting", f"due {born:%B %Y}")

    def _due_soon(self) -> dict[str, Any] | None:
        return next((m for m in self.household if m["relation"] == "child" and m["until"] is None and m["born"] >= self.today), None)

    def _children_month(self) -> None:
        for m in [m for m in self.household if m["relation"] == "child" and m["until"] is None and self.years(m) >= 17]:
            if self.place == "with_family" and self.years(m) - self.age > -15:
                continue
            if self._step("child", "home", age=self._leaving_age(m)) == "away":
                day = self._day()
                m["until"] = day
                self.kin.append({**m, "until": None})
                self._happens(day, "child_left_home", m["name"])
        if self.place in ("renting", "owning"):
            for m in [m for m in self.kin if m["relation"] == "child" and 18 <= self.years(m) < 40]:
                if self._step("child", "away", age=self._leaving_age(m)) == "home":
                    day = self._day()
                    self.kin.remove(m)
                    self.household.append({**m, "from": day, "until": None})
                    self._happens(day, "child_returned", m["name"])
        for m in [m for m in self.kin if m["relation"] == "child" and 24 <= self.years(m) < 42]:
            if self.rng.random() < 0.0045:
                born = self._day()
                child = self._member("grandchild", self.rng.choice(("man", "woman")), born, born)
                self.kin.append(child)
                self._happens(born, "grandchild", child["name"])

    def _leaving_age(self, m: Mapping[str, Any]) -> int:
        years = int(self.years(m))
        return max(17, years if years <= 27 else 27 if years < 30 else 30 if years < 40 else 40)

    def _relatives_month(self) -> None:
        end = month_start(self.t + 1)
        for m in [m for m in {id(x): x for x in (*self.kin, *self.household)}.values() if m.get("dies") and not m.get("died") and m["dies"] < end and m["until"] is None]:
            day = max(m["dies"], self.today)
            m["until"] = m["died"] = day
            if m in self.kin:
                self.kin.remove(m)
            self._happens(day, "bereavement", {"woman": "mother", "man": "father"}[m["sex"]] if m["relation"] == "parent" else m["relation"])
        if self.rng.random() < 0.0014 and self.age > 30:
            frail = [m for m in self.kin if m["relation"] == "parent" and self.years(m) >= 74 and m not in self.household]
            if frail:
                m, day = self.rng.choice(frail), self._day()
                self._happens(day, "became_carer", {"woman": "mother", "man": "father"}[m["sex"]])
                if self.place in ("renting", "owning") and self.rng.random() < 0.4:
                    m["from"] = day
                    self.household.append(m)
                    self._happens(day, "relative_moved_in", {"woman": "mother", "man": "father"}[m["sex"]])
        if self.place == "sharing":
            for m in [m for m in self.household if m["relation"] == "housemate" and m["until"] is None and self.rng.random() < 0.03]:
                day = self._day()
                m["until"] = day
                self._housemate(day)

    def _housemate(self, day: date) -> None:
        self.household.append(self._member("housemate", self.rng.choice(("man", "woman")), years_before(day, max(18, self.age + self.rng.gauss(1, 5))), day))

    # work and money

    def _work_state(self, state: str, left: int, age: float, sex: str, baby: bool, health: str | None) -> tuple[str, int]:
        if left > 1:
            return state, left - 1
        point = "peak" if int(age) in (62, 65) else "old" if age >= 62 else None
        new = self._step("work", state, band=band_of(age), point=point, sex=sex, baby=sex if baby else None, means=self.means, health=health)
        durations = self.chains["work"].durations
        if new not in durations:
            return new, 0
        months = durations[new](self.rng)
        return new, round(months * 1.6) if new == "unemployed" and self.today.year == 2021 else months  # spells were longer that year

    def _work_month(self) -> None:
        rng, young = self.rng, self._youngest()
        baby = bool(young and self.years(young) < 1)
        if self.degree_month == self.t:
            self._graduate(self._day())
            self.degree_month = None
        old = self.work
        self.work, self.work_left = self._work_state(self.work, self.work_left, self.age, self.sex, baby, self.health)
        if self.work != old:
            self._new_work(old)
        elif self.work in ("full_time", "part_time"):
            if rng.random() < at_band(NEW_JOB, max(18, int(self.age))) * JOB_CLIMATE[self.today.year]:
                self._new_job(self._day())
        if self.partner and not self.partner.get("apart"):
            self._partner_work(baby)

    def _new_job(self, day: date) -> None:
        """Without a gap. One in four is another line of work."""
        rng = self.rng
        if rng.random() < 0.25:
            self.occupation = self._like("full_time")["occupation"]
        change = rng.lognormvariate(0.05, 0.13)
        self.own *= change
        self.wage = self.own if self.work == "full_time" else self.wage
        self._happens(day, "new_job", self.occupation or "")
        self.pushes.append((self.t, "new_job"))
        self._book(day)

    def _like(self, work: str) -> dict[str, Any]:
        return donor(self.rng, ("job", work, self.sex, self.edu, min(6, int(self.age) // 10)), ("job", work, self.sex))

    def _graduate(self, day: date) -> None:
        rng, old = self.rng, self.edu
        if self.edu == 0:
            self.edu = 1
        elif self.edu < 4 and rng.random() < (0.72 if self.edu == 2 else 0.85):
            self.edu = pick(rng, {2: 0.45, 3: 0.55}) if self.edu == 1 else self.edu + 1
        self.enrolled = False
        if self.edu != old:
            self._happens(day, "graduated", names.DEGREES[self.edu])

    def _new_work(self, old: str) -> None:
        rng, day, new = self.rng, self._day(), self.work
        if old == "student":
            stays = self.edu == 0 or (self.edu == 1 and rng.random() < 0.25 and self.age < 21)
            self._graduate(day)
            if stays and self.edu == 1 and rng.random() < 0.6 and self.age < 21:  # from high school straight on to college
                self.work, self.work_left, self.enrolled = "student", rng.randint(18, 50), True
                self._happens(day + timedelta(days=60 if self.t < MONTHS - 3 else 0), "started_school", "college")
                return
        if old == "full_time":
            self.wage = self.own
        if new in ("full_time", "part_time"):
            if self.wage is None or not self.occupation:
                like = self._like(new)
                self.occupation, wage = like["occupation"] or self.occupation or "SAL", max(14_000.0, float(like["own_income"]) * (1 if new == "full_time" else 2))
                self.wage = wage if self.wage is None else max(self.wage, wage * 0.8)
            self.own = self.wage * rng.lognormvariate(-0.02, 0.13) * (1 if new == "full_time" else 0.48)
            if old in ("part_time", "full_time"):
                pass  # other hours, same place
            elif old == "retired":
                self._happens(day, "back_to_work", self.occupation or "")
            else:
                self._happens(day, "new_job", self.occupation or "")
                self.pushes.append((self.t, "new_job"))
        elif new == "unemployed":
            if old != "student":
                self._happens(day, "job_loss" if old in ("full_time", "part_time") else "back_to_work", "" if old in ("full_time", "part_time") else "looking")
                self.pushes.append((self.t, "job_loss"))
            self.own *= 0.45
        elif new == "retired":
            self._happens(day, "retired", self.occupation or "")
            self.pushes.append((self.t, "retired"))
            self.own = max(15_000.0, (self.wage or self.own) * rng.uniform(0.35, 0.75)) if self.wage or self.own > 15_000 else self.own
        elif new == "student":
            self.enrolled = True
            self._happens(day, "started_school", "college" if self.edu < 3 else "graduate school")
            self.own *= 0.3
        elif new == "disabled":
            self._happens(day, "stopped_work", "health")
            self.own = max(12_000.0, 0.35 * (self.wage or self.own))
        elif new == "at_home":
            if old != "student":
                self._happens(day, "stopped_work", "children" if self._children(6) else "carer" if any(e.event == "became_carer" for e in self.events) else "")
            self.own *= 0.12
        self._book(day)

    def _partner_work(self, baby: bool) -> None:
        p = self.partner
        assert p
        old = p["work"]
        p["work"], p["work_left"] = self._work_state(old, p["work_left"], self.years(p), p["sex"], baby, None)
        new = p["work"]
        if new == old:
            return
        day = self._day()
        if new in ("full_time", "part_time"):
            if self.partner_wage is None:
                self.partner_wage = max(14_000.0, float(donor(self.rng, ("job", "full_time", p["sex"], self.edu, min(6, int(self.years(p)) // 10)), ("job", "full_time", p["sex"]))["own_income"]))
            self.theirs = self.partner_wage * (1 if new == "full_time" else 0.48)
            if old == "unemployed":
                self._happens(day, "partner_new_job", p["name"])
        else:
            if old == "full_time":
                self.partner_wage = self.theirs
            self.theirs = (self.partner_wage or self.theirs) * {"unemployed": 0.45, "retired": self.rng.uniform(0.35, 0.75), "disabled": 0.35, "student": 0.2}.get(new, 0.1)
            if new == "unemployed" and old in ("full_time", "part_time"):
                self._happens(day, "partner_job_loss", p["name"])
            elif new == "retired" and old in ("full_time", "part_time"):
                self._happens(day, "partner_retired", p["name"])
        self._book(day)

    def _raise(self) -> None:
        """Prices taken out. The young climb, the old stand still."""
        age = self.age
        rate = 0.035 if age < 30 else 0.02 if age < 40 else 0.008 if age < 50 else 0.0
        self.own *= self.rng.lognormvariate(rate, 0.05)
        self.theirs *= self.rng.lognormvariate(rate, 0.05)
        self._book(self.today, silent=True)

    def _book(self, day: date, silent: bool = False) -> None:
        now = int(round(max(0.0, self.income), -2))
        last = self.incomes[-1][1] if self.incomes else None
        if last is None or abs(now - last) > 0.02 * last:
            if self.incomes and self.incomes[-1][0] >= day:
                day = self.incomes[-1][0]
                self.incomes.pop()
            self.incomes.append((day, now))
            if not silent and last and not (0.72 * last < now < 1.38 * last) and max(now, last) > 20_000:
                self._happens(day, "income_up" if now > last else "income_down", f"{last} to {now}")

    # home and animals

    def _home_of(self, cell: Mapping[str, Any], rich: int) -> dict[str, Any]:
        rng = self.rng
        kind, land = cell["home"], cell["land"]
        weights = {"detached": (0.22, 0.61, 0.17), "attached": (0.4, 0.56, 0.04), "mobile_home": (0.12, 0.38, 0.5)}.get(kind, (0.58, 0.38, 0.04))
        if land >= 2:
            weights = (0.02, 0.33, 0.65)
        return {"tenure": cell["tenure"], "home_type": kind, "bedrooms": cell["bedrooms"], "built": cell["built"], "land": land,
                "setting": pick(rng, dict(zip(SETTINGS, weights))), "region": self.region}

    def _destination(self) -> str:
        return self._step("home", self.place, band=band_of(self.age), couple=self.partner is not None, kids=bool(self._children()), means=self.means)

    def _home_month(self) -> None:
        if self.t - self.settled < 3 and self.settled:
            return
        if self._step("move", "stay", from_band=f"{self.place}|{band_of(self.age)}", push=self._push()) == "move":
            self._relocate(self._day(), self._destination())

    def _relocate(self, day: date, to: str) -> None:
        rng, old = self.rng, self.place
        far = pick(rng, {"near": 0.52, "same_state": 0.283, "same_region": 0.076, "other_region": 0.121})
        if far == "other_region":
            self.region = pick(rng, census()[0]["rates"]["to_region"][self.region])
        self._company(day, old, to)
        self.place = to
        size = min(4, 1 + len(self._present()))
        cell = donor(rng, ("home", to, size, self.means, self.region), ("home", to, size), ("home", to))
        home = self._home_of(cell, self.means)
        if rng.random() < 0.55 and far in ("near", "same_state") and home["land"] < 2:
            home["setting"] = self.homes[-1]["setting"]
        self.homes.append({"from": day, "place": to, **home})
        self._happens(day, "moved_home", far)
        if to == "owning" and old != "owning":
            self._happens(day, "bought_home", "first home" if self.age < 45 and all(h["place"] != "owning" for h in self.homes[:-1]) else "")
        self.settled = self.t
        self.pushes = [(t, k) for t, k in self.pushes if k not in ("couple", "break_up", "birth")]
        self._book(day, silent=True)

    def _company(self, day: date, old: str, to: str) -> None:
        """Who stays behind and who is there already."""
        rng = self.rng
        moves_too = {"partner", "child"} | ({"parent", "relative", "sibling", "grandchild", "grandparent"} if old in ("renting", "owning") else set())
        if old == "with_family" == to:
            moves_too |= {"parent", "relative", "sibling", "grandparent", "grandchild", "housemate"}
        for m in self.household:
            if m["until"] is None and m["relation"] not in moves_too and m["from"] <= self.today:
                m["until"] = day
                if m["relation"] == "parent":
                    self.kin = [k for k in self.kin if k is not m] + [{**m, "until": None}]
        if old == "with_family" != to:
            self.others = 0.0
        if to == "sharing" and old != "sharing":
            for _ in range(rng.choice((1, 1, 2, 2, 3))):
                self._housemate(day)
        elif to == "sharing":
            for _ in range(rng.choice((1, 2))):
                self._housemate(day)
        elif to == "with_family" and old != "with_family":
            hosts = [m for m in self.kin if m["relation"] == "parent"]
            if not hosts:
                hosts = [m for m in self.kin if m["relation"] == "child" and self.years(m) >= 25][:1]
            for m in hosts:
                self.kin = [k for k in self.kin if k is not m]
                m = {**m, "from": day, "until": None}
                self.household.append(m)
                if m["relation"] == "parent":
                    self.kin.append(m)
            if not hosts:
                self.household.append(self._member("sibling", rng.choice(("man", "woman")), years_before(day, max(19, self.age + rng.gauss(0, 5))), day))
            self.others = rng.lognormvariate(math.log(60_000), 0.6)

    def _pets_month(self) -> None:
        end = month_start(self.t + 1)
        for pet in self.pets:
            if pet["until"] is None and pet["dies"] < end:
                pet["until"] = pet["died"] = max(pet["dies"], self.today)
                if pet["kind"] != "fish_tank":
                    self._happens(pet["until"], "pet_died", f"{pet['kind']} {pet['name']}")
        have = {p["kind"] for p in self.pets if p["until"] is None}
        count = sum(p["until"] is None for p in self.pets)
        home = "shared" if self.place == "sharing" else "house" if self.homes[-1]["home_type"] in HOUSES else "small"
        new = self._step("pet", "none", has="both" if {"dog", "cat"} <= have else "dog" if "dog" in have else "cat" if "cat" in have else None, home=home,
                         age="old" if self.age >= 70 else "kids" if self._children(16) else None)
        if new != "none":
            if count < 4:
                day = self._day()
                pet = self._get_pet(new, day)
                self._happens(day, "new_pet", f"{pet['kind']} {pet['name'] or ''}".strip())


# --- the sample ------------------------------------------------------------------------------------------------------

def _starts(n: int, seed: int) -> list[tuple[dict[str, Any], int]]:
    """A cell and a first month for each person. The cells are taken as people of January 2021, weighted so that the ages in July 2024 are the
    census ages. Those who come of age between 2021 and mid-2026 start at 18."""
    head, cells = census()
    rng = Random(f"{seed}|sample")
    ages = {int(a): share for a, share in head["targets"]["single_year"].items()}
    later = CENSUS_MONTH / 12
    young = [c for c in cells if c["age"] <= 19]
    teens, after = ages[18] * 0.5 + ages[18] + ages[19] + ages[20], 2.0 * ages[18]
    newcomers = round(n * (teens + after) / (1 + after))
    count = defaultdict(int)
    for c in cells:
        count[c["age"]] += 1
    smooth = {a: sum(count.get(a + d, 0) for d in (-1, 0, 1)) / 3 for a in count}
    weights = []
    for c in cells:
        a = c["age"] + 0.5 + later
        low = int(a - 0.5)
        there = ages.get(min(low, 91), 0) * 0.5 + ages.get(min(low + 1, 91), 0) * 0.5 if a < 92 else ages[92] / 8
        weights.append(c.get("w", 1.0) * there / smooth[c["age"]])
    order = sorted(range(len(cells)), key=lambda i: -math.log(1 - rng.random()) / max(weights[i], 1e-12))  # weighted, without replacement
    starts = [(cells[i], 0) for i in order[:n - newcomers]]
    months = 5.5 * 12
    starts += [(rng.choice(young), 1 + int(rng.random() * (months - 1))) for _ in range(newcomers)]
    rng.shuffle(starts)
    return starts
