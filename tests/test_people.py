"""People: the same twice, lives that add up, a cross-section like the census, chains that move as their tables say, and backstories that agree
with the data. Needs data/source/population.jsonl.gz and circumstances.jsonl, nothing from the network."""

from __future__ import annotations

import itertools
import re
from collections import Counter
from datetime import date, timedelta
from functools import lru_cache
from statistics import median

import pytest

from gd2.shop import names, people
from gd2.shop.people import LAST_DAY, MINOR, MONTHS, age_on, month_of, month_start

N = 3000
YEAR = 365.25


@lru_cache(maxsize=1)
def crowd():
    return people.build_people(N, seed=5, processes=2)


def years(a: date, b: date) -> float:
    return (b - a).days / YEAR


# --- the same twice --------------------------------------------------------------------------------------------------


def test_same_seed_same_people_whatever_the_processes():
    one, two = people.build_people(300, seed=9, processes=1), people.build_people(300, seed=9, processes=2)
    assert one == two
    assert [p.name for p in people.build_people(300, seed=10, processes=1)] != [p.name for p in one]


def test_records_are_complete():
    for p in crowd():
        assert {k: len(v) for k, v in p.states.items()} == dict.fromkeys(("work", "partnership", "home", "family", "health"), MONTHS)
        assert set(p.states["work"]) <= {*people.WORK, MINOR} and set(p.states["partnership"]) <= {*people.UNION, MINOR}
        assert set(p.states["home"]) <= {*people.PLACES, MINOR} and set(p.states["health"]) <= {*people.HEALTH, MINOR}
        assert set(p.states["family"]) <= {*people.FAMILY, MINOR}
        assert {e.event for e in p.life} <= set(people.EVENTS)
        assert p.life == sorted(p.life, key=lambda e: e.when)
        assert set(p.traits) == set(people.TRAITS) and all(0 <= x <= 1 for x in p.traits.values())
        assert all(set(w) <= set(people.TAGS) and all(0 < x <= 1 for x in w.values()) for _, w in p.interests)
        assert 1 <= p.orders_per_year <= 80 and set(p.channel_taste) == {"email", "chat", "phone"}


# --- calendar logic --------------------------------------------------------------------------------------------------


def test_everybody_is_an_adult_when_the_account_opens():
    for p in crowd():
        assert age_on(p.born, p.account_opened) >= 18
        assert date(2018, 1, 1) <= p.account_opened <= date(2026, 10, 31)
        grown = p.born.replace(year=p.born.year + 18, day=min(28, p.born.day))
        assert all((s == MINOR) == (t < month_of(grown)) or abs(t - month_of(grown)) <= 1 for t, s in enumerate(p.states["work"]))


def test_children_are_younger_and_parents_older():
    for p in crowd():
        for m in {id(m): m for m in (*p.household, *p.demography["family"])}.values():
            assert m["until"] is None or m["until"] >= m["from"] >= m["born"] or m["until"] < m["born"], m  # the last: parted before the birth
            if m["relation"] == "child" and not m.get("step"):
                assert years(p.born, m["born"]) > 15, (p.person_id, m)
            if m["relation"] == "parent":
                assert years(m["born"], p.born) > 15, (p.person_id, m)
            if m.get("died"):
                assert m["until"] == m["died"]
                assert not any(x["name"] == m["name"] and x["born"] == m["born"] and x["until"] is None for x in p.household)


def test_partners_and_partings():
    for p in crowd():
        states = p.states["partnership"]
        for before, now, t in zip(states, states[1:], range(1, MONTHS)):
            events = {e.event for e in p.life if month_of(e.when) == t}
            if now == "divorced" and before != "divorced":
                assert before in ("married", "partnered") and events & {"divorced", "separated"}
            if now == "widowed" and before != "widowed":
                assert before == "married" and "widowed" in events
            if before in ("single", "divorced", "widowed") and now == "single":
                assert before == "single"
        for e in p.life:
            if e.event == "divorced":
                assert states[month_of(e.when) - 1] == "married"
        for day in (month_start(20), LAST_DAY):
            there = [m for m in p.household if m["relation"] == "partner" and m["from"] <= day and (m["until"] is None or m["until"] > day)]
            assert len(there) <= 1
            if there and people.state_on(p, "partnership", day) != MINOR and day == LAST_DAY:
                assert states[-1] in ("married", "partnered")


def test_dead_pets_stay_dead_and_pets_do_not_outlive_their_kind():
    for p in crowd():
        for e in p.life:
            if e.event == "pet_died":
                kind, name = e.note.split(" ", 1)
                pet = next(x for x in p.pets if x["kind"] == kind and x["name"] == name)
                assert pet["until"] == e.when == pet["died"]
        for x in p.pets:
            assert x["born"] <= x["from"] <= (x["until"] or LAST_DAY)
            assert years(x["born"], x["until"] or LAST_DAY) < 25


def test_births_fit_the_mother():
    births = 0
    for p in crowd():
        mine = sorted({m["born"] for m in (*p.household, *p.demography["family"]) if m["relation"] == "child" and not m.get("step")})
        births += sum(b >= date(2021, 1, 1) for b in mine)
        assert all((b - a).days > 270 for a, b in itertools.pairwise(mine)), p.person_id
        if p.demography["sex"] == "woman":
            assert all(years(p.born, b) < 51 for b in mine if b >= date(2021, 1, 1))
    assert births > 100


def test_income_and_homes_have_a_history():
    for p in crowd():
        for spells in ([d for d, _ in p.demography["incomes"]], [h["from"] for h in p.demography["homes"]], [d for d, _ in p.demography["schooling"]], [d for d, _ in p.interests]):
            assert spells and spells == sorted(spells)
        assert p.demography["income"] == p.demography["incomes"][-1][1] >= 0
        assert p.demography["home_type"] == p.demography["homes"][-1]["home_type"]
        moves = [e.when for e in p.life if e.event == "moved_home"]
        assert moves == [h["from"] for h in p.demography["homes"][1:]]
        assert people.month_of(p.demography["homes"][0]["from"]) <= max(0, min(t for t in range(MONTHS) if p.states["home"][t] != MINOR))


# --- like the census -------------------------------------------------------------------------------------------------


def test_july_2024_looks_like_the_census():
    """Tolerance: 2 points plus three standard errors of the sample for all adults, 5 points plus three within an age group."""
    for r in people.against_census(crowd()):
        noise = 3 * (r["target"] * (1 - r["target"]) / max(1, r["n"])) ** 0.5
        assert abs(r["result"] - r["target"]) < (0.02 if r["age"] == "all" else 0.05) + noise, r


def test_cells_hold_nothing_that_could_name_a_place_or_a_record():
    head, cells = people.census()
    assert 38_000 < len(cells) < 42_000
    allowed = {"age", "sex", "region", "group", "language", "english", "foreign", "years_here", "edu", "enrolled", "work", "occupation", "self_employed", "partnership", "apart", "married_years", "place", "home", "tenure", "bedrooms", "built", "land", "years_in_home", "vehicles", "income", "own_income", "difficulties", "sight", "walking", "internet", "smartphone", "household", "w"}
    assert set().union(*cells[:5000]) <= allowed
    assert {c["region"] for c in cells} == {"Northeast", "Midwest", "Southeast", "Southwest", "West"}
    assert "Census Bureau" in head["source"]


def test_events_come_at_the_census_rate():
    """Moves, weddings, divorces and births per year, against the events of the past 12 months in the census file."""
    count, exposed = Counter(), Counter()
    rates = people.census()[0]["rates"]
    expected = Counter()
    for p in crowd():
        for year in (2022, 2023, 2024, 2025):
            day = date(year, 7, 1)
            age = age_on(p.born, day)
            if age < 19:
                continue
            band, sex, t = people.band_of(age), p.demography["sex"], month_of(day)
            happened = Counter(e.event for e in p.life if day - timedelta(days=365) <= e.when < day)
            exposed["people"] += 1
            count["moved"] += happened["moved_home"] > 0
            expected["moved"] += rates["moved"][str(band)]
            if p.states["partnership"][t - 12] in ("married",):
                count["divorced"] += happened["divorced"] > 0
                expected["divorced"] += rates["divorced"][str(band)]
                count["widowed"] += happened["widowed"] > 0
                expected["widowed"] += rates["widowed"][f"{band}|{sex}"]
            elif p.states["partnership"][t - 12] != MINOR:
                count["married"] += happened["married"] > 0
                expected["married"] += rates["married"][f"{band}|{sex}"]
            if sex == "woman" and 20 <= age < 40:
                count["birth"] += happened["birth"] > 0
                expected["birth"] += rates["birth"][str(band)]
    assert exposed["people"] > 9000
    for event in expected:
        slack = 0.22 + 3 / expected[event] ** 0.5
        assert 1 - slack < count[event] / expected[event] < 1 + slack, (event, count[event], round(expected[event]))


# --- the chains ------------------------------------------------------------------------------------------------------


def test_moves_follow_the_rows_they_were_drawn_from():
    for name, found in people.check_chains(700, seed=6).items():
        assert not found.impossible, name
        assert found.p > 1e-4, (name, found.p, found.where, found.gap)
        assert all(r.gap < 0.02 for r in found.rows if r.n > 5000), (name, found.where)


def test_unemployment_has_no_constant_hazard():
    """Drawn, long-tailed spells: many end in the first months, some last a year and more."""
    spells: list[int] = []
    for p in crowd():
        run = 0
        for before, state in zip(p.states["work"], p.states["work"][1:]):
            if state == "unemployed" != before:
                run = 1
            elif state == "unemployed" and run:
                run += 1
            elif run:
                spells.append(run)
                run = 0
    assert len(spells) > 400
    assert 1 <= median(spells) <= 3 and sum(s >= 12 for s in spells) / len(spells) > 0.02


# --- temperament -----------------------------------------------------------------------------------------------------


def _correlation(a: list[float], b: list[float]) -> float:
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    cov = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    return cov / (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5


def test_traits_are_nearly_independent_and_wide_in_every_group():
    crew = crowd()
    columns = {t: [p.traits[t] for p in crew] for t in people.TRAITS}
    columns |= {"age": [years(p.born, LAST_DAY) for p in crew], "woman": [float(p.gender == "woman") for p in crew], "income": [float(p.demography["income"]) for p in crew],
                "orders": [p.orders_per_year for p in crew]}
    for a in columns:
        for b in columns:
            if a < b and not {a, b} <= {"age", "woman", "income", "orders"}:
                assert abs(_correlation(columns[a], columns[b])) < 0.4, (a, b)
    for low, high in ((18, 30), (30, 45), (45, 62), (62, 120)):
        for sex in ("man", "woman"):
            group = [p for p in crew if low <= years(p.born, LAST_DAY) < high and p.demography["sex"] == sex]
            for t in people.TRAITS:
                values = [p.traits[t] for p in group]
                mean = sum(values) / len(values)
                assert (sum((x - mean) ** 2 for x in values) / len(values)) ** 0.5 > 0.17, (low, sex, t)
            assert max(p.orders_per_year for p in group) / min(p.orders_per_year for p in group) > 13


def test_a_turned_knob_moves_that_trait_and_leaves_the_lives_alone(monkeypatch):
    before = people.build_people(250, seed=4, processes=1)
    middle, *rest = people.TEMPERAMENT["patience"]
    monkeypatch.setitem(people.TEMPERAMENT, "patience", (middle + 0.2, *rest))
    after = people.build_people(250, seed=4, processes=1)
    for a, b in zip(before, after):
        assert (a.name, a.born, a.demography, a.states, a.orders_per_year, a.interests) == (b.name, b.born, b.demography, b.states, b.orders_per_year, b.interests)
        assert {t for t in people.TRAITS if a.traits[t] != b.traits[t]} <= {"patience"} and b.traits["patience"] >= a.traits["patience"]
    assert sum(a.circumstances != b.circumstances or a.life != b.life for a, b in zip(before, after)) < 0.05 * 250  # a few circumstances lean on temperament
    assert 0.02 < sum(b.traits["patience"] - a.traits["patience"] for a, b in zip(before, after)) / 250 < 0.06


def test_orders_are_heavy_tailed_and_a_quarter_of_accounts_recent():
    pace = sorted(p.orders_per_year for p in crowd())
    assert 6 <= median(pace) <= 8 and pace[int(0.95 * len(pace))] > 25 and pace[int(0.05 * len(pace))] < 2.5
    recent = sum(p.account_opened >= date(2025, 7, 1) for p in crowd()) / N
    assert 0.2 < recent < 0.31


# --- circumstances ---------------------------------------------------------------------------------------------------


def test_circumstances_have_the_rates_of_the_file():
    kinds, seen = people.kinds(), Counter(c.kind for p in crowd() for c in p.circumstances)
    for name, kind in kinds.items():
        noise = 3.5 * (kind["rate"] / N) ** 0.5
        assert abs(seen[name] / N - kind["rate"]) < 0.15 * kind["rate"] + noise, (name, seen[name] / N, kind["rate"])
    ever = sum(seen.values()) / N
    assert abs(ever - sum(k["rate"] for k in kinds.values())) < 0.4


def test_circumstances_hold_only_where_they_can():
    kinds = people.kinds()
    for p in crowd():
        mine = {c.kind for c in p.circumstances}
        assert len(mine) == len(p.circumstances) <= people.MOST
        for c in p.circumstances:
            kind = kinds[c.kind]
            assert not mine & set(kind["needs"].get("not_with", ()))
            assert c.until is None or c.until > c.since
            assert c.known_from is None or c.since <= c.known_from
            middle = max(c.since, month_start(0), p.born.replace(year=p.born.year + 18, day=min(p.born.day, 28))) + timedelta(days=5)
            for need, value in kind["needs"].items():
                if need != "not_with":
                    assert any(a <= middle and (b is None or middle < b) for a, b in people._need(p, need, value)), (p.person_id, c, need)
            if kind["ends"]["event"] == "child_grew" and c.until:
                assert c.until <= LAST_DAY + timedelta(days=1200)


ENDINGS = {  # what the file calls the end -> how it shows in the life. None: read off the birth dates.
    "moved_home": {"moved_home"}, "bought_home": {"bought_home", "moved_home"}, "child_grew": None, "pet_died": {"pet_died", "divorced", "separated"}, "healed": {"recovered", "limitation"},
    "parent_gone": {"bereavement"}, "separated": {"divorced", "separated", "widowed"}, "switched_phone": {"switched_phone"}, "weight_change": {"weight_change"},
    "doctor_cleared": {"doctor_cleared"}, "new_provider": {"new_provider"}, "new_tv": {"new_tv"}, "operation": {"operation"}, "faded": {"faded"},
}


def test_every_way_to_end_occurs_and_is_backed_by_an_event():
    kinds, seen = people.kinds(), Counter()
    assert {k["ends"]["event"] for k in kinds.values()} <= {*ENDINGS, "never"}
    for p in crowd():
        for c in p.circumstances:
            event = kinds[c.kind]["ends"]["event"]
            if c.until is None or c.until > LAST_DAY:
                continue
            assert event != "never", c
            seen[event] += 1
            if ENDINGS[event] is not None:
                near = {e.event for e in p.life if abs((e.when - c.until).days) <= 12}
                assert near & ENDINGS[event], (p.person_id, c, near)
    assert {k["ends"]["event"] for k in kinds.values()} - {"never"} == set(seen), seen


# --- backstories -----------------------------------------------------------------------------------------------------

ORDINARY = {"The", "There", "They", "She", "He", "It", "Its", "At", "In", "On", "Her", "His", "Their", "Nothing", "Nobody", "Something", "Everything", "If", "Once", "Every", "Ask", "Choosing", "Orders", "Presents", "Sundays", "Mornings", "Weekends", "Friday", "From", "Half", "Returning", "Hunting", "Paying", "Sales", "Store", "New", "Small", "Scented", "Perfume", "Wool", "Cheap", "Loud", "Everybody", "Anything", "Church", "Picking", "Retirement", "Walking", "Tagalog", "Spanish", "Chinese", "Vietnamese", "Korean", "Japanese", "Arabic", "Haitian", "Creole", "Portuguese", "After", "Since", "Home", "Hardly", "Online", "Sunday", "Saturday", "Thursday", "Christmas", "February", "September", "May", "October", "April", "March", "January", "June", "July", "August", "November", "December", "Northeast", "Northeastern", "Midwest", "Midwestern", "Southern", "South", "Southeast", "Southwest", "Southwestern", "West", "Western", "Northwest", "Coast", "Texas", "Florida", "California", "Oklahoma", "Carolinas", "England", "Great", "Lakes", "Mountain", "Plains", "Appalachian", "Deep", "Tennessee", "Gulf", "Northwestern", "US", "TV", "Wi-Fi", "Wi", "Fi", "GHz", "EMT", "HVAC", "Army", "Navy", "Y", "iPhone", "Android", "A", "An", "No", "Nice", "Pneumonia", "Gallbladder", "Heart", "Kidney", "Cancer", "And", "For", "To", "Of", "With", "Besides", "Near", "Down", "Out", "Close", "By", "Off"}


def _words_about(p) -> set[str]:
    known = {p.name, *(m["name"] for m in (*p.household, *p.demography["family"])), *(x["name"] for x in p.pets if x["name"])}
    return known | {e.note.split(" ", 1)[-1] for e in p.life if e.event in ("pet_died", "new_pet")} | {e.note for e in p.life if e.event in ("grandchild", "divorced", "widowed")}


def test_backstories_name_only_people_who_exist():
    for p in crowd():
        found = set(re.findall(r"\b[A-Z][A-Za-z]+", p.backstory)) - ORDINARY
        assert found <= {w for name in _words_about(p) for w in name.split()}, (p.person_id, found - _words_about(p), p.backstory)


def test_backstories_agree_with_the_data():
    for p in crowd():
        text, d = p.backstory, p.demography
        assert 3 <= len(re.findall(r"[.!?](?= |$)", text)) <= 6, text
        assert "{" not in text and "[" not in text and "  " not in text and ",." not in text and "None" not in text, text
        assert p.name in text and re.search(rf"\b{age_on(p.born, LAST_DAY)}\b", text), text
        status, there = p.states["partnership"], [m for m in p.household if m["until"] is None and m["from"] <= LAST_DAY]
        partner = next((m for m in there if m["relation"] == "partner"), None)
        events = {e.event for e in p.life}
        for word, sex in (("husband", "man"), ("wife", "woman")):
            if re.search(rf"\b(?:her|his|their) {word}\b", text, re.IGNORECASE):
                assert (partner and partner["sex"] == sex and status[-1] == "married") or "widowed" in events, text
        if re.search(r"\b(alone|to (?:him|her|them)self)\b", text):
            assert not there, text
        if re.search(r"divorce|marriage to", text):
            assert "divorced" in events, text
        if re.search(r"\bretired\b|Retirement", text):
            assert p.states["work"][-1] == "retired", text
        if "first home" in text:
            assert "bought_home" in events and d["place"] == "owning" or "bought_home" in events, text
        years_said = {int(y) for y in re.findall(r"\b(20\d\d)\b", text)}
        allowed = {e.when.year for e in p.life} | {m["born"].year for m in p.household if m["relation"] == "child"}
        assert years_said <= allowed, (years_said - allowed, text)
        for name, age in re.findall(r"([A-Z][A-Za-z]+) \((\d+)\)", text):
            assert any(m["name"] == name and age_on(m["born"], LAST_DAY) == int(age) for m in there), text
        for kind in ("dog", "cat"):
            for name in re.findall(rf"{kind} named ([A-Z][a-z]+)", text):
                assert any(x["name"] == name and x["kind"] == kind and x["until"] is None for x in p.pets), text


def test_backstories_differ():
    """Not one template: the first ten words without names and ages rarely repeat, and no sentence is everywhere."""
    crew = crowd()
    starts, sentences = Counter(), Counter()
    for p in crew:
        bare = re.sub(r"\d+", "#", p.backstory.replace(p.name, "N"))
        starts[" ".join(bare.split()[:14])] += 1
        sentences.update(set(re.split(r"(?<=[.!?]) ", bare)))
    assert starts.most_common(1)[0][1] < 0.01 * N
    assert sentences.most_common(1)[0][1] < 0.04 * N, sentences.most_common(3)


@pytest.mark.parametrize("words, article", [("one-bedroom house", "a"), ("81-year-old", "an"), ("18-year-old", "an"), ("old house", "an"), ("electrician", "an"), ("EMT", "an"), ("university lecturer", "a")])
def test_articles(words, article):
    assert names._a(words).split()[0] == article
