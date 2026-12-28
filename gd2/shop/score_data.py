"""Everything the report is made from, brought together order by order. The only place where answers meet the hidden truth."""

from __future__ import annotations

import gzip
import json
import re
from collections import Counter, defaultdict
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from statistics import median
from typing import Any

import numpy as np

from ..metrics import SEED
from ..run import answered, load_run
from ..schema import ROOT, Result
from . import estimates as trained
from .live import LEFT_OUT
from .store import STORE_DIR, Store, before, days_between, known_sales, known_talks, load_store

TRAINED = ("regression", "gbm", "gbm_tables", "gbm_facts", "product_rate")
CONDITIONS = {"messy": "google", "tables": "google_tables", "no_photos": "google_no_photos"}
REFITS = 10
MISMATCHED = ROOT / "docs" / "reviews" / "mismatched-photos.json"
LEARNABLE = 10  # past orders that came back and that Google has rated, before GBM + Google is learned at all

# An agent's answer that something is no problem. The list of the leak review (docs/reviews/leaks-v3.md): the shop's nine stock lines, and four turns of phrase.
NO_OBSTACLE = re.compile("|".join(line.replace("'", "['’]") for line in (
    "Then that shouldn't get in the way here", "Okay, so that one doesn't stand in the way", "Then there's nothing to watch out for on that side",
    "Oh, good, then that's nothing to worry about with this one", "Then that's no obstacle", "Then that doesn't matter for this one", r"Good\. One thing less to look out for",
    r"Thank you\. Then that should not be an obstacle", "Then that should not stand in the way",
    "not(?:hing)? (?:be )?in the way", "stand in the way", "no obstacle",
)), re.IGNORECASE)  # fmt: skip
REPLY = 5  # messages after the remark in which an answer to it is looked for

Record = dict[str, Any]


@dataclass
class Mention:
    """Where a customer last told the shop of a circumstance that bears on the order."""

    conversation: Record
    message: int
    kind: str
    days_ago: int


@dataclass
class Case:
    """One test order that every needed condition has answered."""

    id: str
    truth: Record
    said: dict[str, float]  # likelihood of a return, by contestant and reference
    risk: float | None  # Google's second question, as a chance
    clash: float | None  # "has the customer told the shop something that makes this a bad fit?"
    clash_no_photos: float | None
    photos: int
    conversations: int
    customer_age: int  # days since the account was opened
    orders_before: int
    product_age: int  # days since it was listed
    talks: list[Record] = field(repr=False, default_factory=list)
    mention: Mention | None = None  # of what the order clashes with, or else of the false lead
    denied: bool = False  # the shop has turned down a return of this customer before
    denied_mention: Mention | None = None  # a circumstance told while a return was being denied
    unsent: bool = False  # an approved return of this customer has lapsed before, because the item never came
    refusals: int = 0
    settled: bool = False  # the customer said that something is over, and an agent answered that it doesn't stand in the way
    customer_text: int = 0  # characters the customer has written or said to the shop

    @property
    def customer(self) -> str:
        return self.truth["person_id"]

    @property
    def cluster(self) -> str:
        """What is redrawn as a whole: a pair of twins, or else a customer with all of his or her orders."""
        return self.truth["twin_id"] or self.customer

    @property
    def told(self) -> bool:
        """The order runs into something that the customer has told the shop."""
        return self.truth["told_how"] is not None

    @property
    def over(self) -> list[str]:
        """Kinds that the customer told the shop of, and also that they are over."""
        return said_over(self.truth)

    @property
    def lead(self) -> bool:
        """Something told is on the subject but is no reason to send the order back: the customer said it is over, or the product is fine with it."""
        return bool(self.over or self.truth["near_miss"])

    @property
    def unsaid(self) -> bool:
        """Something told is over, but the shop has not heard so. To any reader this looks like a clash, so it is neither a false lead nor silence."""
        return not self.told and len(self.over) < len(self.truth["ended"])

    @property
    def murky(self) -> bool:
        """What was told doesn't settle whether there is a clash, so nobody is judged on finding one here."""
        return self.unclear or self.unsaid

    @property
    def unclear(self) -> bool:
        """Sensible readers would disagree whether something told makes this product a bad buy."""
        return bool(self.truth.get("unclear"))

    @property
    def partner(self) -> str | None:
        """What the twin without a clash told the shop on the subject: harmless | ended | other_person | silent (nothing)."""
        return None if self.told else self.truth.get("partner")

    @property
    def shown_photo(self) -> bool | None:
        """The customer had sent a photo of some circumstance, whether or not it bears on the order. None: the truth doesn't say."""
        return self.truth.get("shown_photo")

    @property
    def told_in_denied(self) -> bool:
        return bool(self.truth.get("told_in_denied"))

    @property
    def told_in_unsent(self) -> bool:
        return self.unsent and bool(self.truth.get("told_in_unsent"))


@dataclass
class Material:
    mock: bool
    cases: list[Case]
    pairs: list[tuple[Case, Case]]  # (runs into something told, does not)
    progress: Record
    use: list[Record]
    combination: Record | None  # how GBM + Google was made, or None
    refits: list[dict[str, dict[str, float]]]  # the combination learned again, each time without a tenth of the past customers
    missing: list[str]  # why some contestants are not here
    curve: Record | None
    store: Store
    power: Record | None = None  # what the test can find, by agreement: `everyday` of data/models/power.json, with its `power`
    mismatched: frozenset[str] | None = None  # twins in which the words of some photo of a circumstance describe another view than the picture


# --- files -------------------------------------------------------------------------------------------------------------------------------


def read_rows(path: Path) -> Iterable[Record]:
    packed = path.with_name(path.name + ".gz")
    with gzip.open(packed, "rt", encoding="utf-8") if packed.exists() else path.open(encoding="utf-8") as f:
        yield from map(json.loads, f)


def shuffle(values: Mapping[str, float], name: str) -> dict[str, float]:
    """The same numbers, swapped among the orders."""
    order = np.random.default_rng([SEED, *name.encode()]).permutation(len(values))
    kept = list(values.values())
    return {k: kept[n] for k, n in zip(values, order)}


def shuffled(estimates: Record) -> Record:
    return estimates | {part: {k: shuffle(v, f"{part} {k}") for k, v in estimates[part].items()} for part in ("test", "past")}


# --- the run -----------------------------------------------------------------------------------------------------------------------------


def noul(r: Result, question: str) -> float | None:
    answer = r.response["answers"].get(question) if r.response else None
    return None if answer is None else answer["noul"]


def chance_of_risk(r: Result) -> float | None:
    """The five levels are steps of 20 points, so a level stands for its middle."""
    answer = r.response["answers"].get("return_risk") if r.response else None
    return None if answer is None else 0.1 + 0.2 * answer["score"]


def usage(results: Iterable[Result], label: str) -> list[Record]:
    """Tokens and time by condition. Answers from the cache cost neither."""
    by: dict[str, list[Result]] = defaultdict(list)
    for r in results:
        by[r.meta.get("condition", r.suite)].append(r)
    out = []
    for condition, rows in by.items():
        good = [r for r in rows if answered(r)]
        tokens = [r.response["usage"].get("total_input_tokens") or 0 for r in good]
        parts: Counter[str] = Counter()
        for r in good:
            for part in r.response["usage"].get("input_tokens_by_modality") or ():
                parts[part["modality"]] += part["tokens"]
        waits = sorted(r.latency_ms for r in good if r.latency_ms is not None)
        out.append({
            "run": label, "condition": condition, "answered": len(good), "blocked": sum(bool(r.blocked) for r in rows),
            "failed": sum(not answered(r) and not r.blocked for r in rows), "tokens": sum(tokens),
            "tokens_median": median(tokens) if tokens else None, "tokens_most": max(tokens, default=None), "tokens_by": dict(parts),
            "photos": sum(r.meta.get("photos", 0) for r in good), "order_lines_left_out": sum(r.meta.get("order_lines_left_out", 0) > 0 for r in good),
            "seconds_median": round(median(waits) / 1000, 2) if waits else None,
            "seconds_slow": round(waits[int(0.95 * (len(waits) - 1))] / 1000, 2) if waits else None,
            "days": len({datetime.fromtimestamp(r.ts, timezone.utc).date() for r in good if r.ts}),
        })  # fmt: skip
    return sorted(out, key=lambda row: list(CONDITIONS).index(row["condition"]) if row["condition"] in CONDITIONS else 9)


def _open(run_dir: Path, past: bool) -> tuple[Record, dict[str, Result]]:
    meta, results = load_run(run_dir)
    if "recipe" not in meta:
        raise SystemExit(f"{run_dir} is not a run")
    if bool(meta["recipe"]["past"]) != past:
        raise SystemExit("--run-dir takes the run on the test orders, --past-run the one on past orders")
    return meta, results


def is_mock(run_dir: Path, meta: Record) -> bool:
    return meta["mock"] is not False or Path(run_dir).name.startswith("mock-")


# --- bringing it together ----------------------------------------------------------------------------------------------------------------


def said_over(truth: Record) -> list[str]:
    """Truth files before v3 don't tell which ends were said. That is unknown, so none counts as said."""
    unsaid = truth.get("ended_unsaid", truth["ended"])
    return [k for k in truth["ended"] if k not in unsaid]


def _mentions(store: Store, hidden: Path, customers: set[str]) -> dict[str, list[tuple[str, int, str]]]:
    """By conversation: (kind, message, "now" or "ended" or "photo"), as noted when the conversation was made."""
    wanted = {t["conversation_id"] for c in customers for t in store.talks[c]}
    path = hidden / "talks.jsonl"
    if not path.exists() and not path.with_name(path.name + ".gz").exists():
        return {}
    return {n["conversation_id"]: [(kind, at, how) for kind, how, at in n["told"]] for n in read_rows(path) if n["conversation_id"] in wanted}


def _mention(truth: Record, talks: list[Record], notes: Mapping[str, list[tuple[str, int, str]]], as_of: str) -> Mention | None:
    """The latest one of a kind that the order clashes with; without a clash, of a kind that is a false lead."""
    clash = set(truth["clash"]) & set(truth["told"])
    kinds = clash or {*said_over(truth), *truth["near_miss"]}
    for talk in reversed(talks):
        for kind, at, how in notes.get(talk["conversation_id"], ()):
            if kind in kinds and at < len(talk["messages"]) and not (clash and how == "ended"):
                return Mention(talk, at, kind, days_between(talk["started_at"], as_of))
    return None


def _settled(truth: Record, talks: list[Record], notes: Mapping[str, list[tuple[str, int, str]]]) -> bool:
    """The notes only say which message to look behind; what the agent answered is read in the store."""
    over = set(said_over(truth))
    return any(m["from"] == "agent" and NO_OBSTACLE.search(m["text"]) for talk in talks for kind, at, how in notes.get(talk["conversation_id"], ())
               if kind in over and how == "ended" for m in talk["messages"][at + 1 : at + 1 + REPLY])  # fmt: skip


def never_sent(store: Store, customer: str, as_of: str) -> bool:
    """Whether an approved return of the customer had lapsed by then. Until it lapses, the shop only knows of an open request."""
    return any(s.case and s.case["outcome"] == "not_sent" and before(s.case["closed_at"], as_of) for s in store.sales[customer])


def _denied_mention(talks: list[Record], notes: Mapping[str, list[tuple[str, int, str]]], as_of: str) -> Mention | None:
    for talk in reversed(talks):
        for kind, at, _ in notes.get(talk["conversation_id"], ()) if talk["outcome"] == "refused" else ():
            if at < len(talk["messages"]):
                return Mention(talk, at, kind, days_between(talk["started_at"], as_of))
    return None


def _case(store: Store, truth: Record, said: dict[str, float], got: Mapping[str, Result], notes: Mapping[str, Any]) -> Case:
    order = store.checkouts[truth["id"]]
    customer, as_of = order["customer_id"], order["as_of"]
    talks = known_talks(store, customer, as_of)
    messy, bare, sales = got["messy"], got.get("no_photos"), known_sales(store, customer, as_of)
    refusals = sum(s.case is not None and s.case.status == "refused" for s in sales)
    return Case(
        id=truth["id"], truth=truth, said=said, risk=chance_of_risk(messy), clash=noul(messy, "clash"),
        clash_no_photos=noul(bare or messy, "clash"), photos=sum(len(m["photos"]) for t in talks for m in t["messages"]),
        conversations=len(talks), customer_age=days_between(store.customers[customer]["account_opened"], as_of),
        orders_before=len({s.order["order_id"] for s in sales}),
        product_age=days_between(store.product(order["line"]["sku"])["listed_on"], as_of), talks=talks, mention=_mention(truth, talks, notes, as_of),
        denied=refusals > 0, refusals=refusals, denied_mention=_denied_mention(talks, notes, as_of),
        unsent=never_sent(store, customer, as_of), settled=_settled(truth, talks, notes),
        customer_text=sum(len(m["text"]) for t in talks for m in t["messages"] if m["from"] == "customer"),
    )  # fmt: skip


def pairs_of(cases: Sequence[Case]) -> list[tuple[Case, Case]]:
    by: dict[str, list[Case]] = defaultdict(list)
    for c in cases:
        if c.truth["twin_id"] is not None:
            by[c.truth["twin_id"]].append(c)
    out = []
    for name, two in sorted(by.items()):
        if len(two) == 2:
            right, other = sorted(two, key=lambda c: not c.told)
            if not right.told or other.told:
                raise ValueError(f"twins {name}: exactly one of them must run into something told")
            out.append((right, other))
    return out


def _combine(estimates: Record, past: Mapping[str, Result], test: Mapping[str, Result]) -> Record:
    from . import models

    plain = lambda rs: {r.meta["of"]: {k: r.response["answers"][k].get("noul", r.response["answers"][k].get("score")) for k in  # noqa: E731
                                       ("returned", "return_risk", "clash")} for r in rs if answered(r) and r.meta["condition"] == "messy"}  # fmt: skip
    return models.combine(estimates, plain(past.values()), plain(test.values()))


def _refits(estimates: Record, past: Mapping[str, Result], test: Mapping[str, Result]) -> list[Record]:
    """For a jackknife: how much the combination owes to which past customers it learned from."""
    customer = estimates["past_customer"]
    names = np.array(sorted({customer[r.meta["of"]] for r in past.values() if answered(r)}))
    if len(names) < 100:
        return []
    fold = dict(zip(names, np.random.default_rng(SEED).permutation(len(names)) % REFITS))
    parts = ({k: r for k, r in past.items() if fold.get(customer[r.meta["of"]]) != n} for n in range(REFITS))
    return [{k: v for k, v in _combine(estimates, part, test).items() if k != "meta"} for part in parts]


def gather(run_dir: Path, past_run: Path | None = None, *, store_dir: Path | None = None, hidden_dir: Path | None = None,
           estimates_file: Path | None = None, curve_file: Path | None = None, power_file: Path | None = None,
           mismatched_file: Path | None = None) -> Material:  # fmt: skip
    estimates_file, curve_file = estimates_file or trained.ESTIMATES, curve_file or trained.CURVE
    meta, results = _open(run_dir, past=False)
    store_dir = store_dir or Path(meta["recipe"]["store"] or STORE_DIR)
    hidden_dir = hidden_dir or store_dir.parent / "hidden"
    store = load_store(store_dir, photos=False)
    past_meta, past_results = _open(past_run, past=True) if past_run else (None, {})
    results, past_results = ({k: r for k, r in rs.items() if r.meta["of"] not in LEFT_OUT} for rs in (results, past_results))
    mock = is_mock(run_dir, meta)
    if past_meta and is_mock(past_run, past_meta) != mock:
        raise SystemExit("one of the two runs is a mock run and the other is not")

    missing, estimates, combination = [], None, None
    if estimates_file.exists():
        try:
            estimates = trained.load(estimates_file, store_dir)
        except ValueError as e:
            raise SystemExit(str(e)) from None
        estimates = shuffled(estimates) if mock else estimates
    else:
        missing.append(f"The trained models have made no estimates yet ({estimates_file.name}), so M1, M2 and question 8 wait, and question 4 shows Google alone.")
    n_past = sum(answered(r) for r in past_results.values())
    n_back = sum(answered(r) and r.meta["of"] in estimates["past_returned"] for r in past_results.values()) if estimates else 0
    refits = []
    if estimates and n_back >= LEARNABLE:
        combination = _combine(estimates, past_results, results)
        refits = _refits(estimates, past_results, results)
    elif estimates:
        missing.append("GBM + Google needs Google's answers on past orders (--past-run), so M2 waits." if not n_past else
                       f"GBM + Google needs more past orders: of those answered, only {n_back} came back. So M2 waits.")  # fmt: skip

    truth = {t["id"]: t for t in read_rows(hidden_dir / "truth.jsonl") if t["set"] != "past"}
    power = power_of(power_file or trained.MODELS_DIR / "power.json", sum(t["set"] == "everyday" for t in truth.values()))
    mismatched = mismatched_of(mismatched_file or MISMATCHED, truth.values())
    truth = {k: t for k, t in truth.items() if k not in LEFT_OUT}
    if any(t["set"] == "twin" and not t["told_how"] and not t.get("partner") for t in truth.values()):
        missing.append("The truth does not say what the other twin told, so questions 4, 6 and 7 cannot be asked.")
    if any("unclear" not in t for t in truth.values()):
        missing.append("The truth does not mark unclear cases, so they still count where finding a clash is judged.")
    if any(t["ended"] and "ended_unsaid" not in t for t in truth.values()):
        missing.append("The truth does not say whether customers told the shop that something is over, so such orders are left out of questions 4 and 7 and of the false leads.")
    if any(t["set"] == "twin" and "shown_photo" not in t for t in truth.values()):
        missing.append("The truth does not say who sent a photo of a circumstance, so question 6 waits: it rests on pairs in which both did.")
    if absent := [k for k in ("told_in_denied", "told_in_unsent") if any(k not in t for t in truth.values())]:
        missing.append(f"The truth does not say {' or '.join(absent)}, so those groups are empty.")
    if truth.keys() != store.checkouts.keys() - LEFT_OUT:
        raise ValueError(f"{hidden_dir}/truth.jsonl is not about the test orders of {store_dir}")
    by_order: dict[str, dict[str, Result]] = defaultdict(dict)
    for r in results.values():
        by_order[r.meta["of"]][r.meta["condition"]] = r
    needed = [k for k in ("messy", "tables") if k in (meta["recipe"]["conditions"] or ("messy", "tables"))]
    if (some := meta["recipe"].get("tables_share")) is not None and "tables" in needed:
        needed.remove("tables")
        missing.append(f"Only {some:.0%} of the orders were asked in the condition tables, drawn by lot. Question 3 rests on these.")
    if "messy" not in needed:
        raise SystemExit(f"{run_dir} does not ask in the condition messy, so there is nothing to compare")
    have = {of: got for of, got in by_order.items() if all(k in got and answered(got[k]) for k in needed)}
    blocked = sum(any(got[k].blocked for k in needed if k in got) for got in by_order.values())
    notes = _mentions(store, hidden_dir, {store.checkouts[of]["customer_id"] for of in have})
    cases = [_case(store, truth[of], _said(of, truth[of], have[of], store, estimates, combination), have[of], notes) for of in sorted(have)]

    n_lines = sum("/".join(key) not in LEFT_OUT for key in store.past)
    done = bool(meta["finished"]) and len(cases) + blocked >= len(truth)
    past_done = bool(past_meta and past_meta["finished"] and n_past + past_meta["blocked"] >= n_lines)
    progress = {
        "finished": done, "scored": len(cases), "test_orders": len(truth), "blocked": blocked, "conditions": needed,
        "planned": meta["planned_items"], "answered": meta["answered"], "failed": meta["errors"], "updated": meta["updated"],
        "past": {"finished": past_done, "answered": n_past, "past_orders": n_lines} if past_meta else None,
        "run": Path(run_dir).name, "past_run": Path(past_run).name if past_run else None, "model": meta["model"], "requests_sent": meta["requests_sent"],
    }  # fmt: skip
    use = usage(results.values(), "test") + usage(past_results.values(), "past")
    return Material(mock, cases, pairs_of(cases), progress, use, combination and combination["meta"], refits, missing,
                    None if mock else curve_of(Path(run_dir), curve_file, store_dir), store, power, mismatched)  # fmt: skip


def power_of(path: Path, orders: int) -> Record | None:
    """The power analysis made before the run, if it is about a shop with as many everyday orders as this one."""
    if not path.exists():
        return None
    made = json.loads(path.read_text(encoding="utf-8"))
    return made["everyday"] | {"power": made["power"]} if made["everyday"]["orders"] == orders else None


def mismatched_of(path: Path, truth: Iterable[Record]) -> frozenset[str] | None:
    """The list from the check of the real photos. It is about this shop if every twin on it is a pair that question 6 rests on."""
    if not path.exists():
        return None
    listed = frozenset(json.loads(path.read_text(encoding="utf-8"))["pairs_any_photo"])
    rows = [t for t in truth if t["twin_id"] in listed]
    photo_only = {t["twin_id"] for t in rows if t["told_how"] == "photo"}
    return listed if photo_only == listed and all(t.get("shown_photo") for t in rows) else None


def _said(of: str, truth: Record, got: Mapping[str, Result], store: Store, estimates: Record | None, combination: Record | None) -> dict[str, float]:
    said = {name: noul(got[k], "returned") for k, name in CONDITIONS.items() if k in got and answered(got[k])}
    if "no_photos" not in got and not any(m["photos"] for t in known_talks(store, store.checkouts[of]["customer_id"], store.checkouts[of]["as_of"]) for m in t["messages"]):
        said["google_no_photos"] = said["google"]  # there was no photo to leave out
    if estimates:
        said |= {k: estimates["test"][k][of] for k in TRAINED if k in estimates["test"]}
        if "gbm" in said:
            said["average"] = (said["google"] + said["gbm"]) / 2
    if combination:
        said |= {"gbm_google": combination["gbm_google"][of], "control": combination["control"][of]}
    return said | {"true_odds": truth["p_return"]}


def curve_of(run_dir: Path, curve_file: Path, store_dir: Path) -> Record | None:
    """The learning curve as curve.py left it, the draws of each size summed up. The one made with this run comes first."""
    path = next((p for p in (run_dir / "curve.json", curve_file) if p.exists()), None)
    if path is None:
        return None
    curve = json.loads(path.read_text(encoding="utf-8"))
    if curve["meta"].get("store_hash") not in (None, trained.store_hash(store_dir)):
        return None
    spread = lambda xs: [round(float(x), 4) for x in (np.mean(xs), *np.percentile(xs, (10, 90)))]  # noqa: E731
    return {
        "with_google": path.parent == run_dir, "sizes": curve["sizes"], "draws": curve["draws"], "google": curve.get("google"), "reading": curve.get("reading"),
        "curves": {model: [{"n": row["n"], "returns": row["returns"], "rank": spread(row["spearman"]), "auroc": spread(row["auroc"]),
                            "minus_google": row.get("minus_google")} for row in rows] for model, rows in curve["curves"].items()},
    }  # fmt: skip
