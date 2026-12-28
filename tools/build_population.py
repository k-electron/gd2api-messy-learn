"""Builds data/source/population.jsonl.gz from the Census Bureau's ACS 2024 1-year public use microdata (PUMS).

    python tools/build_population.py WORK_DIR   # WORK_DIR holds csv_pus.zip and csv_hus.zip; about 3 minutes, 6 GB of memory
    python tools/build_population.py fit        # only the sampling weights again, after a change of the chains

Needs pandas and pyarrow (not part of the package). The files come from
https://www2.census.gov/programs-surveys/acs/data/pums/2024/1-Year/. Two things are kept:

1. `cells`: about 40,000 adults in households, drawn by person weight. Only coarse and blurred fields, no identifiers, no place below five regions.
2. `rates` and `targets`: weighted tables over all adults, from which the life chains are calibrated and against which they are checked.

Census asks users of these files never to try to identify anyone. The blur is there so that nobody could with ours.
"""

from __future__ import annotations

import gzip
import json
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.csv as pacsv

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
OUT = Path(__file__).resolve().parents[1] / "data" / "source" / "population.jsonl.gz"
CELLS = 40_000
SEED = 20240701
PERSON = ["SERIALNO", "SPORDER", "PWGTP", "STATE", "REGION", "ADJINC", "AGEP", "SEX", "MAR", "MARHM", "MARHD", "MARHW", "MARHYP", "MIG", "MIGSP", "FER", "ENG", "LANP", "LANX", "NATIVITY", "YOEP", "SCH", "SCHL", "ESR", "COW", "WKHP", "WKL", "OCCP", "PINCP", "SSP", "RETP", "DIS", "DEAR", "DEYE", "DPHY", "DOUT", "DREM", "DDRS", "HISP", "RAC1P", "RELSHIPP", "SFN", "SFR"]
HOUSE = ["SERIALNO", "WGTP", "HINCP", "TEN", "BLD", "BDSP", "ACR", "YRBLT", "MV", "NP", "VEH", "ACCESSINET", "SMARTPHONE", "HUPAC"]
SOUTHWEST = {4, 35, 40, 48}  # AZ NM OK TX, as in the old project; the rest of the Census South is Southeast
AGE_EDGES = [18, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 200]
BANDS = [f"{a}" for a in AGE_EDGES[:-1]]
YEAR_EDGES = [0, 2, 4, 6, 8, 11, 16, 21, 31, 61]  # years married
HOME = {1: "mobile_home", 2: "detached", 3: "attached", 4: "small_building", 5: "small_building", 6: "apartment_block", 7: "apartment_block",
        8: "large_building", 9: "large_building", 10: "mobile_home"}
INCOME_EDGES = [-1e9, 25e3, 50e3, 75e3, 100e3, 150e3, 200e3, 1e12]
OCCUPATIONS = ((500, "MGR"), (800, "BUS"), (1000, "FIN"), (1300, "CMM"), (1600, "ENG"), (2000, "SCI"), (2100, "CMS"), (2200, "LGL"), (2600, "EDU"),
               (3000, "ENT"), (3600, "MED"), (3700, "HLS"), (4000, "PRT"), (4200, "EAT"), (4330, "CLN"), (4700, "PRS"), (5000, "SAL"),
               (6000, "OFF"), (6200, "FFF"), (6800, "CON"), (7000, "EXT"), (7700, "RPR"), (9000, "PRD"), (9800, "TRN"), (9900, "MIL"))


# --- reading ---------------------------------------------------------------------------------------------------------

def read(archive: Path, columns: list[str]) -> pd.DataFrame:
    parts = []
    with zipfile.ZipFile(archive) as z:
        for name in sorted(n for n in z.namelist() if n.endswith(".csv")):
            with z.open(name) as handle:
                table = pacsv.read_csv(handle, convert_options=pacsv.ConvertOptions(
                    include_columns=columns, column_types={"SERIALNO": "string"}))
                parts.append(table.to_pandas())
    return pd.concat(parts, ignore_index=True)


def load(work: Path) -> pd.DataFrame:
    cache = work / "joined.parquet"
    if cache.exists():
        return pd.read_parquet(cache)
    people, houses = read(work / "csv_pus.zip", PERSON), read(work / "csv_hus.zip", HOUSE)
    frame = people.merge(houses, on="SERIALNO", how="left", validate="many_to_one")
    frame = frame[frame.TEN.notna()].reset_index(drop=True)  # people in group quarters have no home to furnish
    frame.to_parquet(cache)
    return frame


# --- coarse fields ---------------------------------------------------------------------------------------------------

def language(code: float) -> str:
    if code != code:
        return "english"
    c = int(code)
    for low, high, name in ((1200, 1200, "spanish"), (1055, 1055, "haitian"), (1000, 1069, "caribbean"), (1210, 1210, "portuguese"), (1250, 1283, "slavic"),
                            (1288, 1327, "persian"), (1340, 1540, "south_asian"), (1730, 1765, "south_asian"), (1960, 1960, "vietnamese"),
                            (1970, 2050, "chinese"), (2575, 2575, "korean"), (2560, 2560, "japanese"), (2910, 3190, "filipino"),
                            (1900, 2850, "southeast_asian"), (4500, 4516, "arabic"), (4590, 6795, "african"), (6800, 7124, "native")):
        if low <= c <= high:
            return name
    return "european" if c < 1700 else "other"


def occupation(code: float) -> str | None:
    if code != code or code >= 9900:
        return None
    return next(name for top, name in OCCUPATIONS if code < top)


def derive(f: pd.DataFrame) -> pd.DataFrame:
    f["band"] = pd.cut(f.AGEP, AGE_EDGES, right=False, labels=BANDS)
    f["region"] = np.where(f.STATE.isin(SOUTHWEST), "Southwest", f.REGION.map({1: "Northeast", 2: "Midwest", 3: "Southeast", 4: "West"}))
    race = f.RAC1P.map({1: "white", 2: "black", 3: "native", 4: "native", 5: "native", 6: "asian", 7: "pacific", 8: "other", 9: "multi"})
    f["group"] = race.where(f.HISP == 1, "hispanic")
    f["home"] = f.BLD.map(HOME)
    f["owns"] = f.TEN.isin([1, 2])
    f["hinc"] = f.HINCP * f.ADJINC / 1e6
    f["pinc"] = f.PINCP * f.ADJINC / 1e6
    f["edu"] = np.select([f.SCHL <= 15, f.SCHL <= 17, f.SCHL <= 20, f.SCHL == 21], [0, 1, 2, 3], 4)
    f["married"] = f.MAR == 1
    key = f.SERIALNO
    partner_line = f.RELSHIPP.isin([21, 22, 23, 24])
    has_partner = key.isin(set(key[partner_line]))
    # In a couple at home: the reference person and their spouse or partner, or a married couple in a subfamily.
    f["couple"] = (has_partner & ((f.RELSHIPP == 20) | partner_line)) | f.SFR.isin([1, 2])
    f["cohabiting"] = f.couple & ~f.married
    f["working"] = f.ESR.isin([1, 2, 4, 5])
    f["difficulties"] = (f[["DEAR", "DEYE", "DPHY", "DOUT", "DREM", "DDRS"]] == 1).sum(axis=1)
    f["child_of_householder"] = f.RELSHIPP.isin([25, 26, 27])
    f["work"] = np.select(
        [(f.SCH > 1) & (f.AGEP < 35) & (~f.working | (f.WKHP < 25)), f.working & (f.WKHP < 30), f.working, f.ESR == 3,
         (f.AGEP >= 62) | ((f.AGEP >= 50) & (f.RETP > 0)), (f.difficulties >= 1) & (f.WKL != 1)],
        ["student", "part_time", "full_time", "unemployed", "retired", "disabled"], "at_home")
    f["partnership"] = np.select([f.married, f.cohabiting, f.MAR == 2, f.MAR.isin([3, 4])], ["married", "partnered", "widowed", "divorced"], "single")
    f["place"] = np.select([f.RELSHIPP.isin([34, 36]), f.RELSHIPP.isin([25, 26, 27, 28, 29, 30, 31, 32, 33, 35]), f.owns], ["sharing", "with_family", "owning"], "renting")
    # A household of people who share: its reference person shares too.
    sharers = set(key[f.RELSHIPP == 34])
    f.loc[(f.RELSHIPP == 20) & key.isin(sharers) & ~has_partner & ~f.owns, "place"] = "sharing"
    f["kids"] = key.map(f[f.AGEP < 18].groupby("SERIALNO").size()).fillna(0).astype(int)
    return f


# --- rates and targets -----------------------------------------------------------------------------------------------

def share(rows: pd.DataFrame, mask: pd.Series, by: list[str]) -> dict:
    w = rows.PWGTP
    table = (w * mask).groupby([rows[b] for b in by], observed=True).sum() / w.groupby([rows[b] for b in by], observed=True).sum()
    return {"|".join(map(str, k if isinstance(k, tuple) else (k,))): round(float(v), 5) for k, v in table.items() if v == v}


def spread(rows: pd.DataFrame, field: str, by: list[str] | None = None) -> dict:
    if by:
        return {str(k): spread(part, field) for k, part in rows.groupby(by[0], observed=True)}
    total = rows.groupby(field, observed=True).PWGTP.sum()
    return {str(k): round(float(v), 5) for k, v in (total / total.sum()).items()}


def divorce(a: pd.DataFrame) -> dict:
    """Yearly risk = age factor times factor of the years married, fitted by turns. Someone who divorced and married again within the year is left out:
    the file gives only the year of the new wedding."""
    wed = a[(a.married | (a.MARHD == 1)) & a.MARHYP.notna() & ~(a.married & (a.MARHD == 1))]
    years = pd.cut((2024 - wed.MARHYP).clip(0, 60), YEAR_EDGES, right=False, labels=[str(y) for y in YEAR_EDGES[:-1]])
    events = (wed.PWGTP * (wed.MARHD == 1)).groupby([wed.band, years], observed=False).sum().unstack().to_numpy(float)
    risk = wed.PWGTP.groupby([wed.band, years], observed=False).sum().unstack().to_numpy(float)
    by_age, by_years = np.full(len(BANDS), events.sum() / risk.sum()), np.ones(len(YEAR_EDGES) - 1)
    for _ in range(200):
        by_years = events.sum(0) / np.maximum(by_age @ risk, 1)
        by_years /= (by_years * risk.sum(0)).sum() / risk.sum()
        by_age = events.sum(1) / np.maximum(risk @ by_years, 1)
    return {"age": dict(zip(BANDS, by_age.round(5).tolist())), "years": dict(zip(map(str, YEAR_EDGES[:-1]), by_years.round(4).tolist()))}


def distance(a: pd.DataFrame) -> dict:
    """How far movers inside the US went, and which regions gained them."""
    movers = a[(a.MIG == 3) & (a.MIGSP <= 56)]
    old = movers.MIGSP.astype(int)
    census = {c: r for r, codes in {"Northeast": [9, 23, 25, 33, 34, 36, 42, 44, 50], "Midwest": [17, 18, 19, 20, 26, 27, 29, 31, 38, 39, 46, 55],
                                    "Southwest": sorted(SOUTHWEST), "West": [2, 6, 8, 15, 16, 30, 32, 41, 49, 53, 56]}.items() for c in codes}
    before = old.map(lambda c: census.get(c, "Southeast"))
    kind = np.select([old == movers.STATE, before == movers.region], ["same_state", "same_region"], "other_region")
    far = movers.assign(before=before)[kind == "other_region"]
    return {"distance": spread(movers.assign(kind=kind), "kind"), "to_region": spread(far, "region", ["before"])}


def rates(a: pd.DataFrame) -> dict:
    """Events of the 12 months before the interview, per person at risk. The interviews ran through 2024, so the events fall in 2023 and 2024."""
    a = a.assign(sex=a.SEX.map({1: "man", 2: "woman"}), tenure=np.where(a.owns, "own", "rent"))
    single = a[~a.married | (a.MARHM == 1)]
    wed = a[a.married | (a.MARHD == 1) | (a.MARHW == 1)]
    women = a[(a.SEX == 2) & a.FER.notna()]
    return {
        "moved": share(a, a.MIG != 1, ["band"]), "moved_by_tenure": share(a, a.MIG != 1, ["band", "tenure"]),
        "moved_abroad": share(a, a.MIG == 2, ["band"]),
        "moved_by_place": share(a, a.MIG != 1, ["band", "place"]),
        "married": share(single, single.MARHM == 1, ["band", "sex"]),
        "divorced": share(wed, wed.MARHD == 1, ["band"]), "divorce": divorce(a),
        "widowed": share(wed, wed.MARHW == 1, ["band", "sex"]),
        "birth": share(women, women.FER == 1, ["band"]),
        "birth_by_couple": share(women.assign(c=np.where(women.couple, "couple", "alone")), women.FER == 1, ["band", "c"]),
        **distance(a),
        # Where people of each age stand. The chains are balanced so that growing older leads from one band's shares to the next.
        "stock": {f: spread(a.assign(limits=a.difficulties.clip(upper=2)), f, ["band"]) for f in ("place", "partnership", "work", "limits")},
    }


def targets(a: pd.DataFrame) -> dict:
    a = a.assign(sex=a.SEX.map({1: "man", 2: "woman"}), income=pd.cut(a.hinc, INCOME_EDGES, labels=["0", "25", "50", "75", "100", "150", "200"]),
                 lang=a.LANP.map(lambda c: "english" if c != c else "spanish" if c == 1200 else "other"),
                 disability=np.where(a.difficulties > 0, "yes", "no"), young=np.where(a.kids > 0, "yes", "no"),
                 alone=np.where(a.NP == 1, "yes", "no"), foreign=np.where(a.NATIVITY == 2, "yes", "no"), ages=pd.cut(a.AGEP, [18, 25, 35, 45, 55, 65, 75, 200], right=False, labels=["18", "25", "35", "45", "55", "65", "75"]))
    fields = ["ages", "sex", "region", "group", "lang", "partnership", "work", "place", "home", "income", "edu", "disability", "young", "alone", "foreign"]
    out = {f: spread(a, f) for f in fields}
    for f in ("partnership", "work", "place", "disability", "young", "income", "edu", "alone"):
        out[f"{f}_by_age"] = spread(a, f, ["ages"])
    out["single_year"] = spread(a.assign(y=a.AGEP.clip(upper=92)), "y")
    return out


# --- cells -----------------------------------------------------------------------------------------------------------

UP = {"self": 0, "partner": 0, "child": -1, "parent": 1, "sibling": 0, "grandchild": -2}


def role(code: float) -> str:
    return {20: "self", 21: "partner", 22: "partner", 23: "partner", 24: "partner", 25: "child", 26: "child", 27: "child", 28: "sibling", 29: "parent",
            30: "grandchild", 31: "parent_in_law", 32: "child_in_law", 33: "relative", 34: "housemate", 35: "child", 36: "housemate"}[int(code)]


SEEN_FROM = {  # (who the customer is to the reference person, who the other is to the reference person) -> what the other is to the customer
    "partner": {"self": "partner", "child": "child", "grandchild": "grandchild", "parent": "parent", "parent_in_law": "parent"},
    "child": {"self": "parent", "partner": "parent", "child": "sibling", "parent": "grandparent", "parent_in_law": "grandparent"},
    "sibling": {"self": "sibling", "sibling": "sibling", "parent": "parent"},
    "parent": {"self": "child", "child": "grandchild", "parent": "partner"},
    "parent_in_law": {"partner": "child", "child": "grandchild", "parent_in_law": "partner"},
    "grandchild": {"self": "grandparent", "partner": "grandparent", "child": "parent", "grandchild": "sibling"},
    "child_in_law": {"child_in_law": "relative", "child": "relative"},
    "self": {"child_in_law": "relative", "parent_in_law": "parent"},
}


def relation(me: pd.Series, other: pd.Series) -> str:
    mine, theirs = role(me.RELSHIPP), role(other.RELSHIPP)
    if me.SFN == other.SFN and me.SFN == me.SFN:  # same subfamily: the only sure link between people who are not the reference person
        parents = (1, 2, 3)
        if me.SFR in parents and other.SFR in parents:
            return "partner"
        if me.SFR in parents and other.SFR in (4, 5, 6):
            return "child"
        if me.SFR in (4, 5, 6):
            return "parent" if other.SFR in parents else "sibling"
    if theirs == "housemate" or mine == "housemate":
        return "housemate"
    seen = SEEN_FROM.get(mine, {}).get(theirs)
    if seen is None:
        seen = theirs if mine == "self" else "relative"
    if seen == "partner" and not (me.couple or me.married):
        seen = "relative"
    if seen == "child" and me.AGEP - other.AGEP < 14 or seen == "parent" and other.AGEP - me.AGEP < 14:
        seen = "child" if seen == "child" and other.AGEP < 18 and me.AGEP - other.AGEP >= 8 else "relative"
    return seen


def blur(rng: np.random.Generator, age: int, wide: int = 2) -> int:
    """Up to two years either way; children by less, so that a baby stays a baby. Nobody crosses 18."""
    span = 0 if age < 3 else 1 if age < 25 else wide
    new = int(age + rng.integers(-span, span + 1))
    return max(18, new) if age >= 18 else min(17, new)


def rounded(value: float) -> int:
    """Two significant digits."""
    if abs(value) < 100:
        return 0
    digits = int(np.floor(np.log10(abs(value)))) - 1
    return int(round(value / 10 ** digits) * 10 ** digits)


def cell(rng: np.random.Generator, me: pd.Series, others: list[pd.Series]) -> dict:
    noise = float(rng.uniform(0.94, 1.06))
    since = {1: 0, 2: 1, 3: 3, 4: 7, 5: 14, 6: 24, 7: 35}[int(me.MV)] if me.MV == me.MV else 3
    household = sorted(([relation(me, o), blur(rng, int(o.AGEP)), "man" if o.SEX == 1 else "woman", int(o.working)] for o in others), key=lambda m: (m[0], -m[1]))
    if sum(m[0] == "partner" for m in household) > 1:
        household = [m if m[0] != "partner" or m is household[[x[0] for x in household].index("partner")] else ["relative", *m[1:]] for m in household]
    paired = any(m[0] == "partner" for m in household)
    partnership = me.partnership if me.partnership != "partnered" or paired else "single"
    record = {
        "age": blur(rng, int(me.AGEP)), "sex": "man" if me.SEX == 1 else "woman", "region": me.region, "group": me.group, "language": language(me.LANP),
        "english": 0 if me.ENG != me.ENG else int(me.ENG), "foreign": int(me.NATIVITY == 2),
        "years_here": None if me.YOEP != me.YOEP else int(5 * round((2024 - me.YOEP + rng.integers(-1, 2)) / 5)),
        "edu": int(me.edu), "enrolled": int(me.SCH > 1), "work": me.work, "occupation": occupation(me.OCCP), "self_employed": int(me.COW in (6, 7)),
        "partnership": partnership, "apart": int(partnership == "married" and not paired),
        "married_years": None if me.MARHYP != me.MARHYP else max(0, int(2024 - me.MARHYP + rng.integers(-1, 2))),
        "place": me.place, "home": me.home, "tenure": "own" if me.owns else "rent", "bedrooms": min(6, int(me.BDSP)), "built": int(min(2020, me.YRBLT)),
        "land": 0 if me.ACR != me.ACR else int(me.ACR), "years_in_home": since, "vehicles": min(3, int(me.VEH)),
        "income": max(0, rounded(me.hinc * noise)), "own_income": max(0, rounded(me.pinc * noise)),
        "difficulties": min(3, int(me.difficulties)), "sight": int(me.DEYE == 1), "walking": int(me.DPHY == 1),
        "internet": int(me.ACCESSINET != 3), "smartphone": int(me.SMARTPHONE == 1), "household": household[:9],
    }
    return record


def draw(f: pd.DataFrame) -> list[dict]:
    """Systematic sampling on a sorted list: every group gets its share, with less noise than independent draws."""
    rng = np.random.default_rng(SEED)
    adults = f[f.AGEP >= 18].sort_values(["AGEP", "sex_", "region", "group", "owns", "married", "hinc"], kind="stable")
    edges = np.cumsum(adults.PWGTP.to_numpy())
    chosen = adults.iloc[np.searchsorted(edges, (np.arange(CELLS) + rng.random()) * edges[-1] / CELLS)]
    homes = f[f.SERIALNO.isin(set(chosen.SERIALNO))]
    by_home = {k: [row for _, row in part.iterrows()] for k, part in homes.groupby("SERIALNO")}
    cells = [cell(rng, me, [o for o in by_home[me.SERIALNO] if o.SPORDER != me.SPORDER]) for _, me in chosen.iterrows()]
    return [cells[i] for i in rng.permutation(len(cells))]  # the file's order says nothing


# --- the last correction ---------------------------------------------------------------------------------------------

FITTED = ("partnership", "place", "work", "young", "alone", "income", "disability", "edu")  # by age group
FITTED_WHOLE = ("sex", "group", "foreign")  # over all ages


def _outcome(job: tuple[int, dict, int]) -> dict[str, str] | None:
    from gd2.shop import people

    return people.snapshot(people._person(job[0], SEED, job[1], job[2]), people.date(2024, 7, 1))


def fit(cells: list[dict]) -> list[float]:
    """Sampling weights for the cells. A cell is the state in January 2021, the census describes July 2024. In between the chains drift a little.
    Every cell is walked once; then each start group (say, married at 45 to 54) gets a factor, moved until the walked sample meets the census.
    The factors belong to groups at the start, never to what became of a person, so no kind of luck is selected."""
    from concurrent.futures import ProcessPoolExecutor

    from gd2.shop import people

    young = [(c, t) for c, t in people._starts(len(cells), SEED) if t > 0]
    people.life_chains(), people.donors()
    jobs = [(i, c, t) for i, (c, t) in enumerate([(c, 0) for c in cells] + young)]
    with ProcessPoolExecutor() as pool:
        after = list(pool.map(_outcome, jobs, chunksize=200))
    base = np.array(people._age_weights(cells))
    base *= (len(cells) - len(young)) / base.sum()
    weight0 = np.concatenate([base, np.ones(len(young))]) * np.array([o is not None for o in after])
    group = lambda a: str(max(x for x in (18, 25, 35, 45, 55, 65, 75) if x <= a))
    before = [{"ages": group(c["age"] + 4), "sex": c["sex"], "group": c["group"], "foreign": "yes" if c["foreign"] else "no", "edu": str(c["edu"]),
                   "partnership": c["partnership"], "place": c["place"], "work": c["work"], "alone": "no" if c["household"] else "yes",
                   "young": "yes" if any(m[1] < 18 for m in c["household"]) else "no", "disability": "yes" if c["difficulties"] else "no", "income": str(max(x for x in (0, 25, 50, 75, 100, 150, 200) if x * 1000 <= c["income"]))}
              for c in cells]
    wanted = census_targets()
    key = lambda who, f: f"{'all' if f in FITTED_WHOLE else who['ages']}|{who[f]}" if who else ""
    end = {f: np.array([key(o, f) for o in after]) for f in wanted}
    start = {f: np.array([key(b, f) for b in before]) for f in wanted}
    masks = {(f, k): (start[f] == k, end[f] == k) for f in wanted for k in wanted[f]}
    of_age = {a: np.char.startswith(end["work"], a + "|") for a in ("18", "25", "35", "45", "55", "65", "75")} | {"all": end["work"] != ""}
    factors = {k: 1.0 for k in masks}
    third = np.array([c["age"] // 3 for c in cells])
    ages = [third == a for a in np.unique(third)]
    for _ in range(150):
        w = np.ones(len(cells))
        for k, (mine, _there) in masks.items():
            w[mine] *= factors[k]
        for mine in ages:  # the ages are right already
            w[mine] /= np.average(w[mine], weights=base[mine])
        full = weight0 * np.concatenate([w, np.ones(len(young))])
        for (f, k), (_mine, there) in masks.items():
            now = full[there].sum() / full[of_age[k.split("|")[0]]].sum()
            factors[f, k] = float(np.clip(factors[f, k] * (max(wanted[f][k], 1e-4) / max(now, 1e-4)) ** 0.15, 0.75, 1.33))
    size = (base * w).sum() ** 2 / ((base * w) ** 2).sum() / (base.sum() ** 2 / (base**2).sum())
    print(f"fitted weights from {w.min():.2f} to {w.max():.2f}, effective sample {size:.0%}")
    return w.round(3).tolist()


def census_targets() -> dict[str, dict[str, float]]:
    from gd2.shop import people

    t = people.census()[0]["targets"]
    return {f: {f"{a}|{v}": s for a, row in t[f"{f}_by_age"].items() for v, s in row.items()} for f in FITTED} | {
        f: {f"all|{v}": s for v, s in t[f].items()} for f in FITTED_WHOLE}


def write(head: dict, cells: list[dict]) -> None:
    with open(OUT, "wb") as raw, gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as out:
        for record in [head, *cells]:
            out.write((json.dumps(record, separators=(",", ":")) + "\n").encode())


def refit() -> None:
    """Needed again whenever the chains change; does not need the census files."""
    from gd2.shop import people

    head, cells = people.census()
    for c in cells:
        c.pop("w", None)
    write(head, [{**c, "w": w} for c, w in zip(cells, fit(cells))])


def main() -> None:
    if sys.argv[1:] == ["fit"]:
        return refit()
    work = Path(sys.argv[1])
    f = derive(load(work)).assign(sex_=lambda d: d.SEX)
    adults = f[f.AGEP >= 18]
    head = {"source": "U.S. Census Bureau, 2024 American Community Survey 1-year Public Use Microdata Sample; coarsened and blurred by us",
            "adults": int(adults.PWGTP.sum()), "records": len(adults), "rates": rates(adults), "targets": targets(adults)}
    cells = draw(f)
    write(head, cells)
    refit()
    print(f"{len(cells):,} cells from {len(adults):,} records, {OUT.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
