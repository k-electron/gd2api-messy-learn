"""The customers: who they are, how their lives go from January 2021 to December 2026, and what does not suit them. Hidden side of the wall.

    people = build_people(12_000, seed=1)

A census cell (data/source/population.jsonl.gz, see tools/build_population.py) is a person's state in January 2021, or at 18 if they come of age
later. From there five chains run side by side, a month at a time: work, partnership, home, family, health. Their rows come from the event rates
and the shares by age in the same census file (`Life tables` below), so that July 2024 still looks like the census. `docs/population.md` compares.
"""

from __future__ import annotations

import gzip
import itertools
import json
import math
import os
from bisect import bisect_right
from collections import defaultdict
from collections.abc import Iterable, Mapping
from concurrent.futures import ProcessPoolExecutor
from datetime import date, timedelta
from functools import lru_cache
from pathlib import Path
from random import Random
from typing import Any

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
EVENTS = ["birth", "moved_home", "bought_home", "married", "separated", "divorced", "widowed", "bereavement", "moved_in_together", "new_job", "job_loss", "retired", "started_school", "graduated", "stopped_work", "back_to_work", "partner_job_loss", "partner_new_job", "partner_retired", "child_left_home", "child_returned", "grandchild", "became_carer", "relative_moved_in", "illness", "injury", "limitation", "recovered", "new_pet", "pet_died", "new_hobby", "dropped_hobby", "income_up", "income_down", "expecting", "new_provider", "new_tv", "switched_phone", "weight_change", "doctor_cleared", "operation", "faded"]
TAGS = ["cooking", "baking", "coffee", "tea", "barbecue", "snacks", "gardening", "diy", "home_decor", "furniture", "bedding", "cleaning", "kitchen_appliances", "audio", "gaming", "computing", "phone", "smart_home", "photography", "tv", "running", "cycling", "yoga", "strength", "hiking", "swimming", "team_sports", "fishing", "golf", "skincare", "makeup", "haircare", "shaving", "fragrance", "vitamins", "mobility", "womenswear", "menswear", "formalwear", "outerwear", "workwear", "jewellery", "fiction", "nonfiction", "business_books", "crafts", "painting", "music_making", "board_games", "puzzles", "stationery", "home_office", "travel", "car", "dog", "cat", "fish_tank", "bird", "party", "religious_festive"]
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
# Births per woman and year: the census question from 25 to 39; NCHS (provisional, 2025) below 25 and from 45, where the census finds too many; in between for 40-44.
BIRTHS = {18: 0.0219, 20: 0.0522, 25: 0.0876, 30: 0.1015, 35: 0.0687, 40: 0.0200, 45: 0.0011}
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
        # Few start again within a year of parting, and next to nobody marries.
        "fresh": {"yes": {key: {"partnered": -1.2, "married": -3.0} for key in ("single", "divorced", "widowed")}},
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
UNEMPLOYED_MONTHS, STUDENT_MONTHS = 3.6, 30.0  # means of the drawn durations


def _work_stock(head: dict[str, Any], band: int) -> dict[int, dict[str, float]]:
    """From 62 on, the census file calls everybody without work retired. That is a change of name, not a move: up to 64 it is undone here (nobody
    is renamed), from 65 on the names are merged."""
    stock = {b: dict.fromkeys(WORK, 0.0) | s for b, s in _stocks(head, "work").items()}
    for b, s in stock.items():
        if band < 65 and b >= 60:
            for state in ("at_home", "disabled"):
                kept = stock[55][state] * (1.0 if b == 60 else 0.85)
                s["retired"] -= kept - s[state]
                s[state] = kept
        elif band >= 65:
            s["retired"] += s["at_home"] + s["disabled"]
            s["at_home"] = s["disabled"] = 0.0
    return stock


def _work_chain(head: dict[str, Any]) -> Chain:
    tables = {}
    for b in BANDS:
        stock = _work_stock(head, b)
        seed = {s: {to: p for to, p in row.items() if (to != "retired" or b >= 50) and (to != "student" or b <= 30)} for s, row in WORK_MOVES.items()}
        drift = {s: _drift(stock, b, s) for s in WORK}
        if b in (55, 60):
            drift["retired"] *= 0.8  # bad health and the peaks at 62 and 65 bring the rest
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
            chance = monthly(min(0.75, sum(flow[p].values()) / s[p])) * ((0.45 if p in ("with_family", "sharing") else 0.72) if b < 35 else 0.8)  # new couples and the pushes add the rest
            stays[f"{p}|{b}"] = {"stay": {"move": chance, "stay": 1 - chance}, "move": {"stay": 1.0}}
        leads[b] = {p: {to: f / sum(row.values()) for to, f in row.items()} for p, row in flow.items()}
    rows, by = _by_band(stays)
    move = Chain("move", ("stay", "move"), rows, by={"from_band": by, "push": {k: {"stay": {"move": v}} for k, v in PUSHES.items()}})
    rows, by = _by_band(leads)
    destination = Chain("home", PLACES, rows, by={
        "band": by,
        "couple": {True: {"*": {"sharing": -4.0, "with_family": -1.0, "owning": 0.35}}, False: {"*": {"owning": -0.45, "with_family": 0.3, "sharing": 0.45}}},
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
    parity = {0: 0.05, 1: 0.55, 2: -0.35, 3: -0.65}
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
    rows = {"none": {"dog": 0.0042, "cat": 0.0019, "other": 0.0007, "none": 0.9932}, **{s: {"none": 1.0} for s in ("dog", "cat", "other")}}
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
INJURIES = {"back": 0.34, "wrist": 0.3, "knee": 0.14, "shoulder": 0.12, "ankle": 0.1}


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
        self.gender = "nonbinary" if rng.random() < (0.02 if age < 30 else 0.004) else self.sex
        self.name = self._name(self.sex, self.born.year)
        self.events: list[LifeEvent] = []
        self.states: dict[str, list[str]] = {k: [MINOR] * start for k in ("work", "partnership", "home", "family", "health")}
        self.edu, self.work, self.occupation = cell["edu"], cell["work"], cell["occupation"]
        self.enrolled = bool(cell["enrolled"]) and age < 35
        self.schooling: list[tuple[date, int]] = [(self.born, self.edu)]
        self.union, self.place = cell["partnership"], cell["place"]
        self.parted: date | None = None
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
            # A spell met half-way through is longer than the average one, so a full one is still to come.
            self.work_left = self._study_months() if self.work == "student" else self.chains["work"].durations[self.work](rng)
        if self.enrolled and self.work != "student":
            self.degree_month: int | None = start + self._study_months()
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
        self._space_births()

    def _space_births(self) -> None:
        """Birthdays were drawn one by one. Two of the same age are twins; others lie at least ten months apart."""
        oldest = date(self.born.year + 16, self.born.month, 15)
        children = sorted((m for m in (*self.household, *self.kin) if m["relation"] == "child"), key=lambda m: m["born"], reverse=True)
        for younger, older in itertools.pairwise(children):
            gap = (younger["born"] - older["born"]).days
            if gap < 300:
                apart = younger["born"] - timedelta(days=300 + self.rng.randrange(200))
                older["born"] = older["from"] = younger["born"] if gap < 90 or apart < oldest else apart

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
        cat = rng.random() < 1 / (1 + math.exp(0.92 - 0.5 * tilt - (0.25 if dog else 0)))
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

    def _study_months(self) -> int:
        """Until the course that has already begun is over: high school, college from its start, college under way, graduate school."""
        return self.rng.randint(*{0: (1, 11), 1: (24, 50), 2: (20, 48) if self.age < 21 else (4, 36)}.get(self.edu, (6, 34)))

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
            else:
                self._happens(day, "recovered", self.complaints[-1]["kind"])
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
        if self.parted and (self.today - self.parted).days < 365:
            given["fresh"] = "yes"
        old, new = self.union, self._step("partnership", self.union, **given)
        if new == old:
            return
        day, partner = self._day(), self.partner
        self.union = new
        self.parted = day if old in ("married", "partnered") and new != "married" else self.parted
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
                m["until"] = day = max(day, m["from"])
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
        self.enrolled, title = False, None
        if self.edu == 0:
            self.edu = title = 1
        elif self.edu <= 2:
            title = pick(rng, {None: 0.3, 2: 0.2, 3: 0.5})
            self.edu = title or 2
        elif self.edu == 3 and rng.random() < 0.85:
            self.edu = title = 4
        if self.edu != old:
            self._school(day)
        if title:
            self._happens(day, "graduated", names.DEGREES[title])

    def _school(self, day: date) -> None:
        self.schooling.append((max(day, self.schooling[-1][0]), self.edu))

    def _new_work(self, old: str) -> None:
        rng, day, new = self.rng, self._day(), self.work
        if old == "student":
            stays = self.edu == 0 or (self.edu == 1 and rng.random() < 0.25 and self.age < 21)
            self._graduate(day)
            if stays and self.edu == 1 and rng.random() < 0.62 and self.age < 21:  # from high school straight on to college
                self.edu = 2  # the census says "some college" from the first term on
                self._school(day)
                self.work, self.work_left, self.enrolled = "student", rng.randint(22, 52), True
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
            if self.edu == 1:
                self.edu = 2
                self._school(day)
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
            known = {"new_job", "job_loss", "retired", "partner_job_loss", "partner_new_job", "partner_retired", "divorced", "separated", "widowed", "married",
                     "moved_in_together", "stopped_work", "started_school"}
            silent = silent or any(e.when == day and e.event in known for e in self.events[-4:])
            if not silent and last and not (0.72 * last < now < 1.38 * last) and max(now, last) > 20_000:
                self._happens(day, "income_up" if now > last else "income_down", f"{last} to {now}")

    # home and animals

    def _home_of(self, cell: Mapping[str, Any], rich: int) -> dict[str, Any]:
        rng = self.rng
        kind, land = cell["home"], cell["land"]
        weights = {"detached": (0.27, 0.65, 0.08), "attached": (0.44, 0.54, 0.02), "mobile_home": (0.15, 0.45, 0.4)}.get(kind, (0.64, 0.345, 0.015))
        if land >= 2:
            weights = (0.02, 0.5, 0.48)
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
                m["until"] = max(day, m["from"])
                if m["relation"] == "parent":
                    self.kin = [k for k in self.kin if k is not m] + [{**m, "until": None}]
        if old in ("with_family", "sharing") and to != old:
            self.others = 0.0
        if to == "sharing" and old != "sharing":
            for _ in range(rng.choice((1, 1, 2, 2, 3))):
                self._housemate(day)
                self.others += rng.lognormvariate(math.log(38_000), 0.5)
        elif to == "sharing":
            for _ in range(rng.choice((1, 2))):
                self._housemate(day)
        elif to in ("renting", "owning") and old in ("with_family", "sharing") and not self._present() and rng.random() < (0.5 if self.age < 40 else 0.2):
            self.household.append(self._member(pick(rng, {"housemate": 0.5, "sibling": 0.3, "relative": 0.2}), rng.choice(("man", "woman")),
                                               years_before(day, max(18, self.age + rng.gauss(1, 5))), day))
            self.others = rng.lognormvariate(math.log(36_000), 0.5)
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
        if new != "none" and count < 4:
            day = self._day()
            pet = self._get_pet(new, day)
            self._happens(day, "new_pet", f"{pet['kind']} {pet['name'] or ''}".strip())


# --- temperament, tastes, body ---------------------------------------------------------------------------------------

# THE KNOBS. If the shop's return or denial rates are out of band (docs/spec.md, Calibration), shift these a little and nothing else here.
# Each trait is 1 / (1 + exp(-x)), x normal with this middle and spread, plus `per_year` for every year of age above 47. Never by sex.
#   middle     moves everybody: +0.2 lifts the average by about 0.04. The good knob; keep a shift under about 0.4 at a time.
#   spread     how different people are, in every group: below about 0.95 test_people.py fails for lack of variety, above 1.6 they pile up at 0 and 1.
#   per_year   keep it within 0.015, or the trait starts to follow age.
# Traits and pace have their own random stream: a shift keeps the people, their states and their order of rank. It moves that trait and what is read off it:
# the voice of a few, and here and there a circumstance (hates_assembly leans on patience, orders_to_compare on indecisive) with the event that ends it.
TEMPERAMENT: dict[str, tuple[float, float, float]] = {
    #                middle spread per_year
    "return_habit": (-0.92, 1.25, -0.006),  # sends back what others would keep
    "indecisive":   (-0.80, 1.20, 0.0),     # orders two to compare, asks, changes the mind
    "impulsive":    (-0.45, 1.20, 0.0),     # buys on a whim
    "patience":     (0.20, 1.20, 0.008),    # with the shop and its agents
    "burst":        (-0.30, 1.15, 0.0),     # orders in waves
    "bulk":         (-0.40, 1.20, 0.0),     # several of a thing at once
    "thrift":       (0.10, 1.20, 0.0),      # watches the price
    "openness":     (0.00, 1.25, 0.0),      # tells the shop about themselves
    "status":       (-0.90, 1.20, 0.0),
    "brand_loyal":  (-0.10, 1.20, 0.008),
    "novelty":      (-0.35, 1.20, -0.012),
    "gift_giver":   (-0.20, 1.20, 0.0),
}  # fmt: skip
PACE = (7.0, 0.92, 0.08)  # orders a year: median, spread of the logarithm, and what each step of means (0 low, 1 middle, 2 high) adds to it
TRAIT_LINKS = {  # correlations of the normal draws; the test allows 0.4 at most between any two traits
    ("return_habit", "indecisive"): 0.22, ("return_habit", "impulsive"): 0.18, ("impulsive", "patience"): -0.25, ("thrift", "status"): -0.22,
    ("brand_loyal", "novelty"): -0.3, ("impulsive", "burst"): 0.22, ("thrift", "impulsive"): -0.15, ("novelty", "status"): 0.1,
    ("return_habit", "patience"): -0.08, ("bulk", "thrift"): 0.15,
}


@lru_cache(maxsize=1)
def _trait_mix() -> list[list[float]]:
    """Cholesky factor of the correlations."""
    n = len(TRAITS)
    links = {frozenset(k): v for k, v in TRAIT_LINKS.items()}
    c = [[1.0 if i == j else links.get(frozenset((TRAITS[i], TRAITS[j])), 0.0) for j in range(n)] for i in range(n)]
    low = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            rest = c[i][j] - sum(low[i][k] * low[j][k] for k in range(j))
            low[i][j] = math.sqrt(rest) if i == j else rest / low[j][j]
    return low


def _pace(rng: Random, means: int) -> float:
    median, spread, by_means = PACE
    return round(min(80.0, max(1.0, rng.lognormvariate(math.log(median) + by_means * (means - 1), spread))), 1)


def _traits(rng: Random, age: float) -> dict[str, float]:
    draws = [rng.gauss(0, 1) for _ in TRAITS]
    out = {}
    for row, name in zip(_trait_mix(), TRAITS):
        middle, spread, per_year = TEMPERAMENT[name]
        x = middle + spread * sum(a * b for a, b in zip(row, draws)) + per_year * (age - 47)
        out[name] = round(1 / (1 + math.exp(-x)), 3)
    return out


# tag: (weight, multipliers). w woman, m man, y under 35, o over 62, k children at home, h a house, r good income
INTERESTS: dict[str, tuple[float, dict[str, float]]] = {
    "cooking": (3.2, {"w": 1.2}), "baking": (1.8, {"w": 1.7, "k": 1.3}), "coffee": (2.6, {}), "tea": (1.2, {"w": 1.3}), "barbecue": (1.5, {"m": 2.0, "h": 1.6}),
    "snacks": (1.8, {"y": 1.4}), "gardening": (2.0, {"h": 2.0, "o": 1.5, "y": 0.6}), "diy": (1.9, {"m": 1.8, "h": 1.7}), "home_decor": (1.7, {"w": 1.8}),
    "furniture": (0.8, {}), "bedding": (0.8, {"w": 1.2}), "cleaning": (1.4, {"k": 1.3}), "kitchen_appliances": (1.2, {}), "audio": (1.0, {"m": 1.6}),
    "gaming": (2.0, {"m": 1.6, "y": 2.3, "o": 0.25}), "computing": (1.1, {"m": 1.7}), "phone": (1.2, {"y": 1.4}), "smart_home": (0.8, {"m": 1.3, "r": 1.4}),
    "photography": (0.8, {}), "tv": (1.8, {"o": 1.3}), "running": (1.2, {"o": 0.4, "r": 1.3}), "cycling": (0.9, {"m": 1.4}), "yoga": (1.0, {"w": 2.2}),
    "strength": (1.3, {"m": 1.4, "y": 1.6, "o": 0.5}), "hiking": (1.4, {}), "swimming": (0.7, {}), "team_sports": (0.8, {"m": 1.5, "y": 1.4, "k": 1.4, "o": 0.3}),
    "fishing": (1.0, {"m": 2.2}), "golf": (0.7, {"m": 1.9, "r": 1.7}), "skincare": (1.5, {"w": 2.4}), "makeup": (1.2, {"w": 3.0, "m": 0.15, "o": 0.6}),
    "haircare": (1.0, {"w": 1.9}), "shaving": (0.5, {"m": 1.8}), "fragrance": (0.9, {}), "vitamins": (1.5, {"o": 1.6}), "mobility": (0.35, {"o": 4.0, "y": 0.1}),
    "formalwear": (0.5, {}), "outerwear": (0.9, {}), "workwear": (0.7, {"m": 1.6, "o": 0.4}), "jewellery": (0.9, {"w": 2.0, "m": 0.5}),
    "fiction": (1.8, {"w": 1.4, "o": 1.3}), "nonfiction": (1.2, {}), "business_books": (0.6, {"r": 1.5}), "crafts": (1.6, {"w": 1.9, "o": 1.3, "m": 0.5}),
    "painting": (0.6, {}), "music_making": (0.8, {"m": 1.3}), "board_games": (0.9, {"k": 1.5}), "puzzles": (1.0, {"o": 1.6}), "stationery": (0.6, {"w": 1.5}),
    "home_office": (0.8, {"o": 0.4}), "travel": (1.6, {"r": 1.6}), "car": (1.3, {"m": 2.0}), "party": (0.8, {"w": 1.4, "k": 1.4}), "religious_festive": (0.9, {"o": 1.3}),
}
PET_TAGS = {"dog": "dog", "cat": "cat", "fish_tank": "fish_tank", "bird": "bird"}


def _interest_weights(life: Life, day: date) -> dict[str, float]:
    age = (day - life.born).days / 365.25
    home = _at(life.homes, day)
    marks = {"w" if life.sex == "woman" else "m", "y" if age < 35 else "o" if age >= 62 else "", "h" if home["home_type"] in HOUSES else "",
             "k" if any(m["relation"] == "child" and _there(m, day) for m in life.household) else "", "r" if means_of(_income_on(life.incomes, day), 2) == 2 else ""}
    # Damped, so that a person's sex or age says little about any one of their tastes.
    return {tag: base * math.prod(f**0.75 for mark, f in more.items() if mark in marks) for tag, (base, more) in INTERESTS.items()}


def _interests(rng: Random, life: Life, traits: Mapping[str, float], first: date) -> list[tuple[date, dict[str, float]]]:
    """Weights from each date on. Tastes drift: every year or so something is taken up or dropped, more often by those who like new things."""
    weights = _interest_weights(life, first)
    count = min(11, max(3, round(rng.gauss(6.2, 1.9))))
    mine: dict[str, float] = {}
    while len(mine) < count:
        tag = pick(rng, {t: w for t, w in weights.items() if t not in mine})
        mine[tag] = round(min(0.95, max(0.3, rng.gauss(0.62, 0.17))), 2)
    wear = {"woman": ("womenswear",), "man": ("menswear",)}.get(life.gender, ("womenswear", "menswear"))
    for tag in wear:
        mine[tag] = round(min(0.95, max(0.15, rng.gauss(0.55, 0.2))), 2)
    out = [(first, {**mine, **_pet_tags(life, first)})]
    day = first
    while True:
        day += timedelta(days=int(rng.expovariate(1 / 1.0) * 365 * (1.6 - 0.9 * traits["novelty"])) + 60)
        if day > LAST_DAY:
            break
        hobbies = [t for t in mine if t in names.HOBBIES]
        if rng.random() < 0.55 or len(hobbies) < 2:
            fresh = {t: w for t, w in _interest_weights(life, day).items() if t not in mine and t in names.HOBBIES}
            tag = pick(rng, fresh)
            mine[tag] = round(rng.uniform(0.5, 0.95), 2)
            life.events.append(LifeEvent(day, "new_hobby", tag))
        else:
            tag = rng.choice(hobbies)
            del mine[tag]
            life.events.append(LifeEvent(day, "dropped_hobby", tag))
        for t in rng.sample(sorted(mine), 2):
            mine[t] = round(min(0.95, max(0.15, mine[t] + rng.gauss(0, 0.13))), 2)
        out.append((day, {**mine, **_pet_tags(life, day)}))
    return out


def _pet_tags(life: Life, day: date) -> dict[str, float]:
    return {PET_TAGS[p["kind"]]: 0.8 for p in life.pets if p["kind"] in PET_TAGS and _there(p, day)}


def _body(rng: Random, life: Life) -> dict[str, Any]:
    """Sizes as the catalogue writes them: letters, and European shoe sizes."""
    woman = life.sex == "woman"
    height = rng.gauss(161.5, 6.7) if woman else rng.gauss(175.5, 7.2)
    height -= {"hispanic": 3.0, "asian": 3.0}.get(life.cell["group"], -0.6)
    bmi = min(48.0, max(17.5, rng.lognormvariate(math.log(28.4), 0.19)))
    girth = (bmi - 28.4) / 5.5 + (height - (161.5 if woman else 175.5)) / 14
    letters = ("XS", "S", "M", "L", "XL", "XXL")
    top = 2.5 + girth * 1.15 + rng.gauss(0, 0.35)
    bottom = top + rng.gauss(0.15 if woman else 0.0, 0.6)
    letter = lambda x: letters[min(5, max(0, round(x)))]
    shoe = rng.gauss(39.3 + (height - 161.5) * 0.11, 1.0) if woman else rng.gauss(43.6 + (height - 175.5) * 0.12, 1.1)
    low, high = (35, 43) if woman else (39, 48)
    return {"top": letter(top), "bottom": letter(bottom), "shoe": str(min(high, max(low, round(shoe)))), "height_cm": round(height), "weight_lb": round(bmi * (height / 100) ** 2 * 2.2046)}


def _voice(rng: Random, life: Life, traits: Mapping[str, float], age: float) -> tuple[str, float, float]:
    english = life.cell["english"]
    chance = {0: 0.0, 1: 0.25 if life.cell["foreign"] else 0.03, 2: 0.75, 3: 0.95, 4: 0.97}[english]
    if rng.random() < chance:
        voice = "second_language"
    else:
        voice = pick(rng, {"plain": 3.0, "terse": 2.2 - 1.4 * traits["openness"], "chatty": 0.4 + 1.9 * traits["openness"], "formal": 0.5 + max(0, age - 40) / 45,
                           "blunt": 1.7 - 1.1 * traits["patience"], "anxious": 0.9, "warm": 0.6 + 1.1 * traits["patience"]})
    middle = 0.15 + 0.6 * traits["openness"] + {"terse": -0.2, "chatty": 0.15, "blunt": -0.08}.get(voice, 0)
    detail = min(1.0, max(0.0, rng.gauss(middle, 0.16)))
    typing = min(1.0, max(0.0, rng.betavariate(1.5, 3.6) + (0.08 if voice == "second_language" else 0) + (0.06 if life.edu == 0 else 0)))
    return voice, round(detail, 3), round(typing, 3)


def _channels(rng: Random, age: float) -> dict[str, float]:
    """After YouGov 2025: the phone grows with age (25% of the youngest, 52% of the oldest prefer it). Shops see less of it than other firms do."""
    phone = 0.16 + 0.0045 * max(0.0, age - 20)
    chat = max(0.1, 0.42 - 0.005 * max(0.0, age - 20))
    raw = {"email": rng.gammavariate(1.6 * (1 - phone - chat) + 0.05, 1), "chat": rng.gammavariate(1.6 * chat + 0.05, 1), "phone": rng.gammavariate(1.6 * phone + 0.05, 1)}
    total = sum(raw.values()) + 1e-9
    return {c: round(0.04 + 0.88 * raw[c] / total, 3) for c in CHANNELS}


def _opened(rng: Random, life: Life) -> date:
    """A quarter of the accounts are from the last 16 months. Some were opened when something in life changed."""
    adult = max(date(2018, 1, 1), date(life.born.year + 18, life.born.month, min(life.born.day, 28)) + timedelta(days=4))
    recent = date(2025, 7, 1)
    low, high = (max(adult, recent), date(2026, 10, 31)) if rng.random() < 0.24 or adult >= recent else (adult, recent - timedelta(days=1))
    reasons = [e.when for e in life.events if low <= e.when <= high and e.event in ("moved_home", "birth", "new_pet", "injury", "bought_home", "new_job")]
    if reasons and rng.random() < 0.25:
        return min(high, rng.choice(reasons) + timedelta(days=rng.randrange(40)))
    return low + timedelta(days=int(rng.random() * ((high - low).days + 1)))


# --- looking things up -----------------------------------------------------------------------------------------------

def _there(entry: Mapping[str, Any], day: date) -> bool:
    return entry["from"] <= day and (entry["until"] is None or day < entry["until"])


def _at(spells: list[dict[str, Any]], day: date) -> dict[str, Any]:
    return next((s for s in reversed(spells) if s["from"] <= day), spells[0])


def _income_on(incomes: Iterable[tuple[date, int]], day: date) -> int:
    known = list(incomes)
    return next((x for since, x in reversed(known) if since <= day), known[0][1])


def state_on(person: Person, chain: str, day: date) -> str:
    """`chain` is work, partnership, home, family or health."""
    return person.states[chain][min(MONTHS - 1, max(0, month_of(day)))]


def household_on(person: Person, day: date) -> list[dict[str, Any]]:
    return [m for m in person.household if _there(m, day)]


def home_on(person: Person, day: date) -> dict[str, Any]:
    return _at(person.demography["homes"], day)


def income_on(person: Person, day: date) -> int:
    return _income_on(person.demography["incomes"], day)


def snapshot(person: Person, day: date) -> dict[str, str] | None:
    """The person on that day in the census file's own categories. None if under 18."""
    age = age_on(person.born, day)
    if age < 18:
        return None
    home, there, income = home_on(person, day), household_on(person, day), income_on(person, day)
    d = person.demography
    return {
        "ages": str(max(a for a in (18, 25, 35, 45, 55, 65, 75) if a <= age)), "sex": d["sex"], "region": home["region"], "group": d["group"],
        "lang": d["language"] if d["language"] in ("english", "spanish") else "other", "foreign": "yes" if d["born_abroad"] else "no",
        "partnership": state_on(person, "partnership", day), "work": state_on(person, "work", day), "place": state_on(person, "home", day),
        "home": home["home_type"], "income": str(max(x for x in (0, 25, 50, 75, 100, 150, 200) if x * 1000 <= income)),
        "edu": str(next(e for since, e in reversed(d["schooling"]) if since <= day)),
        "disability": "yes" if state_on(person, "health", day) in ("limited", "disabled") else "no",
        "young": "yes" if any(age_on(m["born"], day) < 18 for m in there) else "no", "alone": "no" if there else "yes",
    }


CHECKED = ("ages", "sex", "region", "group", "lang", "foreign", "partnership", "work", "place", "home", "income", "edu", "disability", "young", "alone")


def against_census(people: Iterable[Person], day: date = date(2024, 7, 1)) -> list[dict[str, Any]]:
    """Target and result for every category, over all adults and by age where the census head has it."""
    seen = [s for p in people if (s := snapshot(p, day))]
    targets, out = census()[0]["targets"], []
    for field_ in CHECKED:
        tables = [("all", targets[field_], seen)]
        tables += [(age, shares, [s for s in seen if s["ages"] == age]) for age, shares in targets.get(f"{field_}_by_age", {}).items()]
        for age, shares, rows in tables:
            for value, target in shares.items():
                out.append({"field": field_, "age": age, "value": value, "target": target, "result": sum(s[field_] == value for s in rows) / max(1, len(rows)), "n": len(rows)})
    return out


# --- circumstances ---------------------------------------------------------------------------------------------------
# `rate` in source/circumstances.jsonl is the share of all adults who have it at some time in the six years. Where `needs` lets only some have it,
# their chance is higher by as much. Who among them gets it follows a weight (`_leaning`); when it starts and stops follows the life.

MOST = 10
LONG_AGO = date(1920, 1, 1)
Span = tuple[date, date | None]
YEARLY = {"weight_change": 0.12, "new_provider": 0.13, "new_tv": 0.16, "switched_phone": 0.03, "doctor_cleared": 0.12, "operation": 0.16, "faded": 0.05}


@lru_cache(maxsize=1)
def kinds() -> dict[str, dict[str, Any]]:
    """As written in the file. `goods.load_circumstances` checks it; only who and when matter here."""
    with open(SOURCE / "circumstances.jsonl") as lines:
        return {k["id"]: k for line in lines if line.strip() for k in [json.loads(line)]}


def _years_on(day: date, years: float) -> date:
    return day + timedelta(days=round(years * 365.25))


def _both(a: list[Span], b: list[Span]) -> list[Span]:
    """Where two lists of spans overlap."""
    out = []
    for since, until in a:
        for start, end in b:
            low, high = max(since, start), min(until or date.max, end or date.max)
            if low < high:
                out.append((low, None if high == date.max else high))
    return out


def _relatives(person: Person, relation: str) -> list[dict[str, Any]]:
    seen = {(m["name"], m["born"]): m for m in (*person.demography["family"], *person.household) if m["relation"] == relation}
    return list(seen.values())


def _home_spans(person: Person, fits: Any) -> list[Span]:
    homes = person.demography["homes"]
    return [(h["from"], homes[i + 1]["from"] if i + 1 < len(homes) else None) for i, h in enumerate(homes) if fits(h)]


def _need(person: Person, need: str, value: Any) -> list[Span]:
    """When a need of the file holds for the person."""
    always: list[Span] = [(LONG_AGO, None)]
    if need == "not_with":
        return always
    if need == "gender":
        return always if {"female": "woman", "male": "man"}.get(value, value) == person.gender else []
    if need == "age":
        return [(_years_on(person.born, value[0]), _years_on(person.born, value[1]) if value[1] < 100 else None)]
    if need == "pet":
        return [(p["from"], p["until"]) for p in person.pets if p["kind"] == value]
    if need == "pet_size":
        wanted = {"large": ("large", "giant")}.get(value, (value,))
        return [(p["from"], p["until"]) for p in person.pets if p["size"] in wanted]
    if need == "child_age":
        there = [(m["from"], m["until"], m["born"]) for m in person.household if m["relation"] == "child"]
        return [x for since, until, born in there for x in _both([(since, until)], [(_years_on(born, value[0]), _years_on(born, value[1]))])]
    if need == "tenure":
        return _home_spans(person, (lambda h: h["tenure"] == "rent" and h["place"] != "with_family") if value == "renter" else lambda h: h["place"] == "owning")
    if need == "home_type":
        types = {t for v in value for t in {"apartment": ("small_building", "apartment_block", "large_building"), "mobile": ("mobile_home",),
                                            "house": ("detached", "attached")}[v]}
        return _home_spans(person, lambda h: h["home_type"] in types)
    if need == "phone":
        phones = person.demography["phones"]
        return [(since, phones[i + 1][0] if i + 1 < len(phones) else None) for i, (since, system) in enumerate(phones) if system == value]
    if need == "partnered":
        return [(m["from"], m["until"]) for m in person.household if m["relation"] == "partner"]
    if need == "parent_age":
        return [(_years_on(m["born"], value[0]), m.get("died")) for m in _relatives(person, "parent") if not (m.get("dies") and m["until"] and not m.get("died"))]
    raise ValueError(f"unknown need {need!r}")


def _complaints(person: Person, what: str, kind: str) -> list[Span]:
    return [(c["from"], c["until"]) for c in person.demography["complaints"] if c["what"] == what and c["kind"] == kind]


def _spans(person: Person, kind: Mapping[str, Any], first: date) -> list[Span]:
    """When the person can have it, cut to what touches the clock for at least two months."""
    spans: list[Span] = [(person.born, None)]
    for need, value in kind["needs"].items():
        spans = _both(spans, _need(person, need, value))
    if kind["id"] == "back_injury":
        spans = _both(spans, _complaints(person, "injury", "back") + _complaints(person, "limitation", "walking"))
    elif kind["id"] == "wrist_injury":
        spans = _both(spans, _complaints(person, "injury", "wrist"))
    elif kind["group"] == "home":
        spans = _both(spans, _home_spans(person, HOME_FITS.get(kind["id"], lambda h: True)))
    least = 21 if kind["id"].endswith("_injury") else 60
    return [(a, b) for a, b in spans if (min(b or LAST_DAY, LAST_DAY) - max(a, first)).days >= least]


HOME_FITS = {
    "small_apartment": lambda h: h["bedrooms"] <= 2, "tiny_counter": lambda h: h["bedrooms"] <= 3 and h["home_type"] != "detached" or h["built"] < 1970,
    "old_wiring": lambda h: h["built"] < 1980, "narrow_stairs": lambda h: h["built"] < 1990 and h["home_type"] != "mobile_home",
    "no_outdoor_space": lambda h: not h["land"], "induction_hob": lambda h: h["place"] != "sharing",
}


def _leaning(person: Person, kind: str) -> float:
    """How likely this person is to have it, against others who can."""
    t, sizes, age, woman = person.traits, person.sizes, age_on(person.born, date(2024, 1, 1)), person.demography["sex"] == "woman"
    likes = {tag for _, weights in person.interests for tag in weights}
    complaints = {c["kind"] for c in person.demography["complaints"]}
    height = (sizes["height_cm"] - (161.5 if woman else 175.5)) / 7
    letters = ["XS", "S", "M", "L", "XL", "XXL"]
    if kind == "tall":
        return math.exp(1.0 * height) if height > 0.4 else 0.0
    if kind == "petite":
        return math.exp(-0.7 * height) if height < -0.3 else 0.0
    if kind == "between_sizes":
        return 1.0 + 2.5 * abs(letters.index(sizes["top"]) - letters.index(sizes["bottom"]))
    if kind == "small_hands":
        return math.exp(-0.7 * height) * (1.8 if woman else 0.6)
    if kind == "big_head":
        return 1.6 if not woman else 0.6
    if kind == "low_sugar":
        return max(0.2, (age - 18) / 35)
    if kind == "no_caffeine":
        return (0.3 if "coffee" in likes else 1.0) * max(0.5, age / 50)
    if kind == "vegan":
        return 0.0 if likes & {"barbecue", "fishing"} else 1.5 if age < 40 else 0.8
    if kind == "sleeps_hot":
        return 2.0 if woman and 43 <= age <= 60 else 1.0
    if kind == "fragrance_sensitive":
        return 0.0 if likes & {"fragrance"} else 1.0
    if kind == "wool_itch":
        return 1.2 if woman else 0.8
    if kind == "nickel_allergy":
        return 1.6 if woman else 0.5
    if kind == "hates_assembly":
        return (0.15 if "diy" in likes else 1.0) * (1.5 - t["patience"])
    if kind == "no_apps":
        return (0.0 if likes & {"smart_home", "gaming"} else 1.0) * max(0.5, (age + 10) / 55)
    if kind == "old_tv":
        return (0.3 if likes & {"tv", "gaming", "audio"} else 1.0) * max(0.4, age / 50)
    if kind == "low_vision":
        return (8.0 if "sight" in complaints else 1.0) * max(0.1, (age - 40) / 25)
    if kind == "back_injury":
        return 1.0 if "back" in complaints else 0.15
    if kind == "orders_to_compare":
        return 0.2 + 2.5 * t["indecisive"]
    if kind == "one_event":
        return 0.3 + 1.5 * t["return_habit"]
    if kind == "partner_vetoes":
        return 0.6 + t["impulsive"]
    if kind == "noise_sensitive":
        return 1.0 + 0.8 * ("hearing" in complaints)
    return 1.0


def _begins(rng: Random, kind: Mapping[str, Any], person: Person, span: Span) -> date:
    since, until = span
    known, last = kind["known_after"], min(until or LAST_DAY, LAST_DAY)
    if kind["id"] in ("iphone_home", "android_home", "mouthing_toddler", "sleeping_baby", "back_injury", "wrist_injury"):
        return since
    if kind["id"] == "low_vision" and (seen := _complaints(person, "limitation", "sight")):
        return max(since, seen[0][0])
    if kind["id"] == "helps_parent" and (cares := [e.when for e in person.life if e.event == "became_carer" and since <= e.when < last]):
        return cares[0]
    if kind["group"] == "home" and (known != "event" or rng.random() < 0.6):
        return since
    if known in ("diagnosis", "event"):
        low = max(since, _years_on(last, -16))
        return low + timedelta(days=int(rng.random() ** 0.8 * max(1, (last - low).days - 60)))
    return since


def _ends(rng: Random, kind: Mapping[str, Any], person: Person, since: date, until: date | None, first: date) -> date | None:
    """`until` is when the needs stop holding. What the file calls the end can come sooner; for homes, the thing can also move along."""
    event, chance = kind["ends"]["event"], kind["ends"]["chance"]
    if event == "moved_home":
        fits = _spans(person, kind, date(2000, 1, 1))
        homes = [h["from"] for h in person.demography["homes"] if h["from"] > since]
        for moved in homes:
            if rng.random() < chance or not any(a <= moved and (b is None or moved < b) for a, b in fits):
                return moved
        return None
    if event == "healed":
        return until if until is None or rng.random() < chance else None
    if event in YEARLY:
        day = max(since, first)
        while True:
            day += timedelta(days=30 + int(rng.expovariate(YEARLY[event]) * 365.25))
            if day > min(until or LAST_DAY, LAST_DAY):
                return until
            if rng.random() < chance:
                person.life.append(LifeEvent(day, event, kind["id"]))
                return day
    return until


def _circumstances(rng: Random, person: Person, usual: Mapping[str, float]) -> list[Circumstance]:
    """`usual` is the mean leaning of each kind over everybody, those who cannot have it included."""
    first = max(month_start(0), _years_on(person.born, 18))
    out: dict[str, Circumstance] = {}
    for name in rng.sample(sorted(kinds()), len(kinds())):
        kind = kinds()[name]
        if len(out) >= MOST or usual[name] <= 0 or any(other in out for other in kind["needs"].get("not_with", ())):
            continue
        roll = rng.random()
        if roll >= min(0.92, kind["rate"] * _leaning(person, name) / usual[name]):  # cheap test first
            continue
        spans = _spans(person, kind, first)
        if not spans:
            continue
        span = rng.choices(spans, [(min(b or LAST_DAY, LAST_DAY) - max(a, first)).days for a, b in spans])[0]
        since = _begins(rng, kind, person, span)
        until = _ends(rng, kind, person, since, span[1], first)
        if until and (until <= first or until <= since):
            continue
        aware = since if kind["known_after"] != "bad_buy" else max(since, first - timedelta(days=rng.randrange(2200))) if rng.random() < 0.5 else None
        if aware and until and aware >= until:
            aware = since
        out[name] = Circumstance(name, since, until, aware)
    return sorted(out.values(), key=lambda c: (c.since, c.kind))


# --- putting a person together ---------------------------------------------------------------------------------------

EDUCATION = ("no high school diploma", "high school", "some college", "bachelor's degree", "graduate degree")


def _family(life: Life) -> list[dict[str, Any]]:
    """Children, parents and grandchildren who live elsewhere at the end, and parents who died on the way."""
    at_home = {id(m) for m in life.household if m["until"] is None}
    return [m for m in life.kin if id(m) not in at_home]


def _phones(rng: Random, life: Life, first: date) -> list[tuple[date, str]]:
    """iOS on 57% of phones (StatCounter), more among the young and the well-off."""
    x = 0.25 + (0.6 if life.age < 35 else 0) + 0.35 * (life.means - 1) - (0.25 if life.age > 65 else 0)
    had_one = max(_years_on(life.born, 13), date(2009, 1, 1) + timedelta(days=rng.randrange(2500)))
    phones = [(min(had_one, first), "ios" if rng.random() < 1 / (1 + math.exp(-x)) else "android")]
    day = first
    while (day := day + timedelta(days=int(rng.expovariate(0.03) * 365) + 1)) <= LAST_DAY:
        phones.append((day, "android" if phones[-1][1] == "ios" else "ios"))
        life.events.append(LifeEvent(day, "switched_phone", phones[-1][1]))
    return phones


def _wealth(rng: Random, life: Life) -> int:
    """1 to 5, not the same as income: an old owner on a pension, a high earner in debt."""
    x = {0: 1.6, 1: 2.7, 2: 3.8}[life.means] + (0.6 if life.place == "owning" else -0.5) + (life.age - 45) / 40 + rng.gauss(0, 0.7)
    return min(5, max(1, round(x)))


def _person(index: int, seed: int, cell: Mapping[str, Any], start: int, tallies: Mapping[str, Tally] | None = None) -> Person:
    rng = Random(f"{seed}|person|{index}")
    life = Life(cell, start, rng, tallies)
    life.run()
    first = month_start(start)
    own = {what: Random(f"{seed}|{what}|{index}") for what in ("traits", "pace", "interests", "voice")}
    traits = _traits(own["traits"], life.age)
    interests = _interests(own["interests"], life, traits, first)
    voice, detail, typing = _voice(own["voice"], life, traits, life.age)
    home = life.homes[-1]
    demography = {
        "sex": life.sex, "group": cell["group"], "language": cell["language"], "english": cell["english"], "born_abroad": bool(cell["foreign"]),
        "years_in_us": cell["years_here"], "region": home["region"], "setting": home["setting"], "home_type": home["home_type"], "tenure": home["tenure"],
        "place": life.place, "bedrooms": home["bedrooms"], "built": home["built"], "income": life.incomes[-1][1], "wealth": _wealth(rng, life),
        "education": EDUCATION[life.edu], "work": life.work, "occupation": life.occupation, "self_employed": bool(cell["self_employed"]),
        "internet": bool(cell["internet"]), "vehicles": cell["vehicles"], "phone": None, "phones": _phones(rng, life, first), "together_since": life.since if life.partner else None,
        "homes": life.homes, "incomes": life.incomes, "schooling": life.schooling, "complaints": life.complaints, "family": _family(life),
    }
    demography["phone"] = demography["phones"][-1][1]
    life.events.sort(key=lambda e: e.when)
    return Person(
        person_id=f"p{index:05d}", name=life.name, gender=life.gender, born=life.born, demography=demography, household=life.household, pets=life.pets,
        traits=traits, orders_per_year=_pace(own["pace"], life.means), interests=interests,
        sizes=_body(rng, life), life=life.events, states=life.states, circumstances=[], voice=voice, detail=detail, typing=typing,
        channel_taste=_channels(rng, life.age), account_opened=_opened(rng, life))


def _finish(person: Person, seed: int, usual: Mapping[str, float]) -> Person:
    rng = Random(f"{seed}|circumstances|{person.person_id}")
    person.circumstances = _circumstances(rng, person, usual)
    person.life.sort(key=lambda e: e.when)
    person.backstory = names.backstory(person, Random(f"{seed}|story|{person.person_id}"))
    return person


# --- the sample ------------------------------------------------------------------------------------------------------

def _age_weights(cells: list[dict[str, Any]]) -> list[float]:
    """How often to take each cell of January 2021, so that the ages in July 2024 are the census ages."""
    ages = {int(a): share for a, share in census()[0]["targets"]["single_year"].items()}
    count: dict[int, int] = defaultdict(int)
    for c in cells:
        count[c["age"]] += 1
    smooth = {a: sum(count.get(a + d, 0) for d in (-1, 0, 1)) / 3 for a in count}

    def there(age: float) -> float:
        low = int(age - 0.5)
        return (ages[min(low, 91)] + ages[min(low + 1, 91)]) / 2 if age < 92 else ages[92] / 8

    return [there(c["age"] + 0.5 + CENSUS_MONTH / 12) / smooth[c["age"]] for c in cells]


def _starts(n: int, seed: int) -> list[tuple[dict[str, Any], int]]:
    """A cell and a first month for each person. Those who come of age between 2021 and mid-2026 start at 18. `w` in the file corrects for what
    the chains drift in three and a half years (tools/build_population.py, `fit`)."""
    head, cells = census()
    rng = Random(f"{seed}|sample")
    ages = head["targets"]["single_year"]
    teens, after = ages["18"] * 1.5 + ages["19"] + ages["20"], 2.0 * ages["18"]
    newcomers = round(n * (teens + after) / (1 + after))
    weights = [w * c.get("w", 1.0) for w, c in zip(_age_weights(cells), cells)]
    order = sorted(range(len(cells)), key=lambda i: -math.log(1 - rng.random()) / max(weights[i], 1e-12))  # weighted, without replacement
    starts = [(cells[i], 0) for i in order[:n - newcomers]]
    young = [c for c in cells if c["age"] <= 19]
    fresh = [2.0 if c["edu"] == 0 else 1.0 for c in young]  # at the 18th birthday more are still in high school than at 18 to 19
    starts += [(c, 1 + int(rng.random() * 65)) for c in rng.choices(young, fresh, k=newcomers)]
    rng.shuffle(starts)
    return starts


def _first_half(job: tuple[int, int, list[tuple[dict[str, Any], int]]]) -> tuple[list[Person], dict[str, float]]:
    offset, seed, starts = job
    people = [_person(offset + i, seed, cell, start) for i, (cell, start) in enumerate(starts)]
    first = month_start(0)
    return people, {name: sum(_leaning(p, name) for p in people if _spans(p, kind, max(first, _years_on(p.born, 18)))) for name, kind in kinds().items()}


def _second_half(job: tuple[int, dict[str, float], list[Person]]) -> list[Person]:
    seed, usual, people = job
    return [_finish(p, seed, usual) for p in people]


CHUNK = 250


def build_people(n: int = 12_000, seed: int = 1, processes: int | None = None) -> list[Person]:
    """The same `n` and `seed` give the same people, whatever the number of processes."""
    starts = _starts(n, seed)
    jobs = [(i, seed, starts[i:i + CHUNK]) for i in range(0, n, CHUNK)]
    life_chains(), donors(), kinds()  # built once, before the processes are forked
    processes = processes or min(len(jobs), os.cpu_count() or 1)
    if processes == 1:
        halves = [_first_half(j) for j in jobs]
        usual = {name: sum(h[1][name] for h in halves) / n for name in kinds()}
        return [p for h in halves for p in _second_half((seed, usual, h[0]))]
    with ProcessPoolExecutor(processes) as pool:
        halves = list(pool.map(_first_half, jobs))
        usual = {name: sum(h[1][name] for h in halves) / n for name in kinds()}
        return [p for part in pool.map(_second_half, [(seed, usual, h[0]) for h in halves]) for p in part]


def check_chains(n: int = 1500, seed: int = 2) -> dict[str, Comparison]:
    """Walks `n` lives and holds every move of every chain against the row that it was drawn from."""
    tallies = {name: Tally() for name in life_chains()}
    for i, (cell, start) in enumerate(_starts(n, seed)):
        Life(cell, start, Random(f"{seed}|person|{i}"), tallies).run()
    return {name: tally.compare() for name, tally in tallies.items()}
