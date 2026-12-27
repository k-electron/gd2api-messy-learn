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
