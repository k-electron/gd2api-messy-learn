"""The report, on orders whose answers are planted. A contestant that knows everything must pass, one that knows nothing must not."""

import json
import random
import shutil
import sys
from dataclasses import replace
from types import SimpleNamespace

import numpy as np
import pytest

from gd2 import cli
from gd2.metrics import auroc
from gd2.mock import mock_client
from gd2.run import load_run, stream
from gd2.schema import ROOT
from gd2.shop import live, score, score_data
from gd2.shop import store as st
from gd2.shop.score_data import Case, Material, Mention
from gd2.shop.score_stats import Sample, Stat, captures, extra, independent, rankings, share, share_difference
from gd2.shop.score_text import markdown

MINI = ROOT / "tests" / "fixtures" / "ministore"
TALK = {"conversation_id": "v1", "channel": "email", "started_at": "2026-01-05T10:00:00", "messages": [
    {"at": "2026-01-05T10:00:00", "from": "customer", "text": "we moved to induction", "photos": ["ph1"]}]}  # fmt: skip

REFUSED = TALK | {"conversation_id": "v0", "outcome": "refused"}


def chance(x):
    return 1 / (1 + np.exp(-np.asarray(x, float)))


def material(google, *, n=1500, pairs=300, seed=0, each=1, **others) -> Material:
    """Orders with known odds. `google(sees, rng, how)` turns what an order's odds are made of into a likelihood; `gbm` never sees what was told."""
    rng = np.random.default_rng(seed)
    mini, template = st.load_store(MINI), st.load_store(MINI).checkouts["k30517"]
    skus, checkouts, cases = list(mini.products), {}, []

    def add(name, kind, twin, base, how, lead, partner=None):
        checkouts[name] = template | {"checkout_id": name, "line": template["line"] | {"sku": skus[int(rng.integers(len(skus)))]}}
        full, tables = base + 1.8 * (how is not None), base + rng.normal(0, 0.8)
        p = float(chance(full))
        truth = {"id": name, "person_id": name if kind == "twin" else f"p{int(name[1:]) // each}", "set": kind, "p_return": p, "returned": bool(rng.random() < p), "cause": None, "clash": ["induction_hob"] if how else [],
                 "told": ["induction_hob"] if how or lead else [], "told_how": how, "ended": ["induction_hob"] if lead else [], "ended_unsaid": [], "near_miss": [], "shown_photo": True, "twin_id": twin, "told_in_denied": how == "text" and len(cases) % 2 == 0,
                 "told_in_unsent": how == "photo", "partner": partner, "terms": {"clash": 1.8 * (how is not None)}}  # fmt: skip
        says = {"google": google(full, rng, how), "google_tables": float(chance(tables)), "google_no_photos": google(base if how == "photo" else full, rng, how),
                "gbm": float(chance(tables)), "regression": float(chance(tables + rng.normal(0, 0.5))), "true_odds": p}  # fmt: skip
        says |= {k: f(full, tables, rng) for k, f in others.items()}
        return Case(name, truth, says, 0.5, 0.9 if how else 0.1, 0.1, 1, int(rng.integers(1, 12)), 700, 9, 200, [TALK], Mention(TALK, 0, "induction_hob", 200) if how else None,
                    truth["told_in_denied"] or len(cases) % 5 == 0, Mention(REFUSED, 0, "induction_hob", 300) if truth["told_in_denied"] else None, len(cases) % 3 == 0)  # fmt: skip

    for k in range(n):
        cases.append(add(f"e{k}", "everyday", None, rng.normal(-2, 1), rng.choice(["text", "photo"]) if rng.random() < 0.1 else None, rng.random() < 0.1))
    for k in range(pairs):
        base = rng.normal(-1.5, 0.7)
        cases.append(add(f"a{k}", "twin", f"t{k}", base + rng.normal(0, 0.3), "photo" if k % 3 == 0 else "text", False))
        cases.append(add(f"b{k}", "twin", f"t{k}", base + rng.normal(0, 0.3), None, k % 2 == 0, ("ended", "harmless", "other_person", "silent")[k % 4]))
    store = st.Store(mini.products, mini.customers, mini.orders, mini.returns, mini.conversations, mini.agents, checkouts, mini.past, mini.product_months, mini.photo_dir)
    progress = {"finished": True, "scored": len(cases), "test_orders": len(cases), "blocked": 0, "conditions": ["messy", "tables"], "planned": 1, "answered": 1, "failed": 0,
                "updated": 0.0, "past": {"finished": True, "answered": 10, "past_orders": 10}, "run": "live-planted", "past_run": "p", "model": "m", "requests_sent": 1}  # fmt: skip
    return Material(False, cases, score_data.pairs_of(cases), progress, [], None, [], [], None, store)


def verdicts(m: Material) -> dict[str, str]:
    everyday = score.Board([c for c in m.cases if c.truth["set"] == "everyday"])
    return {v["id"]: v["verdict"] for v in score.verdicts(m, everyday, score.Pairs(m.pairs))}


HELPED = {"gbm_tables": lambda full, tables, rng: float(chance(tables + rng.normal(0, 0.6))), "control": lambda full, tables, rng: float(chance(tables)),
          "gbm_google": lambda full, tables, rng: float(chance(full))}  # fmt: skip


# --- verdicts ----------------------------------------------------------------------------------------------------------------------------


def test_who_knows_everything_passes_everything():
    assert set(verdicts(material(lambda full, rng, how: float(chance(full)), **HELPED)).values()) == {"holds_up"}


@pytest.mark.parametrize("seed", range(3))
def test_who_guesses_passes_nothing(seed):
    said = {k: lambda full, tables, rng: float(rng.random()) for k in HELPED} | {"gbm_tables": lambda full, tables, rng: float(chance(full))}
    found = verdicts(material(lambda full, rng, how: float(rng.random()), seed=seed, **said))
    assert "holds_up" not in found.values()
    assert found["M1"] == found["4"] == found["5"] == "falls_short"


@pytest.mark.parametrize("level", [0.0, 0.2, 1.0])
def test_who_always_says_the_same_passes_nothing(level):
    said = {k: lambda full, tables, rng: level for k in HELPED} | {"gbm_tables": lambda full, tables, rng: float(chance(full))}
    m = material(lambda full, rng, how: level, n=600, pairs=150, **said)
    assert "holds_up" not in verdicts(m).values()
    if level == 0.2:
        json.dumps(score.build(m), allow_nan=False)


def test_a_constant_is_not_fooled_but_that_is_no_pass():
    everyday = material(lambda full, rng, how: 0.2, **HELPED)
    seventh = score.judge(score.Board([c for c in everyday.cases if c.truth["set"] == "everyday"]), score.Pairs(everyday.pairs))[6]
    assert seventh.met == 1 and seventh.verdict == "undecided"


def test_columns_from_conversations_are_judged_by_what_the_gbm_gains():
    same = {"gbm_tables": lambda full, tables, rng: float(chance(tables))}
    assert verdicts(material(lambda full, rng, how: 0.2, **HELPED))["8"] == "holds_up"  # whatever Google does
    assert verdicts(material(lambda full, rng, how: 0.2, **same))["8"] == "falls_short"
    guesses = {k: lambda full, tables, rng: float(rng.random()) for k in ("gbm", "gbm_tables")}
    assert verdicts(material(lambda full, rng, how: 0.2, **guesses))["8"] != "holds_up"


def test_being_fooled_is_found_and_measured():
    m = material(lambda full, rng, how: 0.0)
    for c in m.cases:
        c.said["google"] = float(chance(np.log(c.truth["p_return"] / (1 - c.truth["p_return"])) + 0.8 * (c.partner in ("ended", "other_person"))))
    lift = score.leads_of(m.cases, m.pairs)["lift"]["twins"]
    assert lift["misleading"]["of"]["google"][0] == pytest.approx(0.8, abs=0.02) and (lift["misleading"]["n"], lift["misleading"]["without"]) == (150, 75)
    assert lift["misleading_against_all"]["without"] == 150
    assert lift["harmless"]["of"]["google"][0] == pytest.approx(0, abs=0.02)
    assert verdicts(m)["7"] == "falls_short"


def test_false_alarms_over_harmless_facts_do_not_count_as_old_news():
    m = material(lambda full, rng, how: 0.0)
    for c in m.cases:
        c.said["google"] = float(chance(np.log(c.truth["p_return"] / (1 - c.truth["p_return"])) + 0.8 * (c.partner == "harmless")))
    lift = score.leads_of(m.cases, m.pairs)["lift"]["twins"]
    assert lift["misleading_against_all"]["of"]["google"][0] < -0.3 and lift["misleading"]["of"]["google"][0] == pytest.approx(0, abs=0.02)
    assert verdicts(m)["7"] == "holds_up"


def test_seeing_photos_must_beat_guessing_on_hard_pairs():
    """Photos help a lot, but only to notice that the subject came up."""
    m = material(lambda full, rng, how: 0.0, pairs=900)
    rng = np.random.default_rng(6)
    for c in m.cases:
        c.said["google_no_photos"] = float(rng.random())
        c.said["google"] = 0.5 + 0.4 * (c.told or c.partner != "silent") + 0.01 * float(rng.random())
    everyday = score.Board([c for c in m.cases if c.truth["set"] == "everyday"])
    sixth = score.judge(everyday, score.Pairs(m.pairs))[5]
    assert sixth.met < 1 and {p.n for p in sixth.parts} == {225} and sixth.verdict != "holds_up"


def test_noticing_a_picture_is_not_understanding_it():
    """Rates everybody riskier who sent a photo of anything about themselves: helps on photo-only pairs, but not where both did."""
    m = material(lambda full, rng, how: 0.0, pairs=1200)
    rng = np.random.default_rng(8)
    for a, b in m.pairs:
        a.truth["shown_photo"], b.truth["shown_photo"] = a.truth["told_how"] == "photo", bool(rng.random() < 0.5)
    for c in m.cases:
        c.said["google_no_photos"] = float(rng.random())
        c.said["google"] = 0.3 + 0.4 * c.truth["shown_photo"] + 0.01 * float(rng.random())
    r = score.build(m)
    sixth = r["verdicts"][5]
    both = sixth["both_showed"]
    every = sixth["all_hard"]
    assert sixth["verdict"] != "holds_up" and sixth["pictures"] == "not_shown" and every["pairs"] == 300 and 110 < both["pairs"] < 190
    assert both["right"][1] < 0.5 < both["right"][2] and every["noticing"][0] == pytest.approx(1 - both["pairs"] / 600, abs=1e-4) and every["right"][1] > 0.5
    assert "don't show that Google understood" in markdown(r) and "Merely noticing" in markdown(r)
    for c in m.cases:
        del c.truth["shown_photo"]
    old = score.photo_pairs_of(score.Pairs(m.pairs))
    assert verdicts(m)["6"] == "waiting" and old["both_showed"] is None and "noticing" not in old["all_hard"]


@pytest.mark.parametrize(("with_photos", "without", "pictures", "verdict"), [
    (0.95, 0.2, "understood", "holds_up"), (0.66, 0.2, "above_chance", "holds_up"), (0.5, 0.1, "not_shown", "not"), (0.95, 0.94, "not_the_photos", "not"),
])  # fmt: skip
def test_what_photo_pairs_let_us_say(with_photos, without, pictures, verdict):
    """A large gain alone says little: without photos, the customer who said something harmless in words looks riskier."""
    m = material(lambda full, rng, how: 0.0, n=100, pairs=1200)
    photo = [p for p in m.pairs if p[0].truth["told_how"] == "photo" and p[1].partner != "silent"]
    for a, b in m.pairs:
        a.said |= {"google": 0.5, "google_no_photos": 0.5}
        b.said |= {"google": 0.4, "google_no_photos": 0.4}
    for n, (a, b) in enumerate(photo):
        a.said["google"], a.said["google_no_photos"] = (0.5 if n < share * len(photo) else 0.3 for share in (with_photos, without))
    r = score.build(m)
    sixth, moved = r["verdicts"][5], r["verdicts"][5]["both_showed"]["moved"]
    assert sixth["pictures"] == pictures and (sixth["verdict"] == "holds_up") == (verdict == "holds_up") and sixth["note"] == score.PICTURES[pictures]
    assert [p["value"][0] for p in sixth["parts"]] == pytest.approx([with_photos, without, with_photos - without], abs=0.01)
    assert moved["wrong_to_right"] == pytest.approx((with_photos - without) * len(photo), abs=1) and moved["right_to_wrong"] == 0 == moved["tied"]
    assert f"to the right one in {moved['wrong_to_right']:,} pairs" in markdown(r)


def test_question_6_without_pairs_whose_words_do_not_match_the_picture(tmp_path):
    m = material(lambda full, rng, how: 0.0, n=100, pairs=600)
    photo = [p for p in m.pairs if p[0].truth["told_how"] == "photo" and p[1].partner != "silent"]
    bad = [a.truth["twin_id"] for a, _ in photo[:40]]
    for n, (a, b) in enumerate(photo):  # wrong on the listed pairs, right on all others
        a.said["google"], b.said["google"] = 0.4 if n < 40 else 0.6, 0.5
    before = score.build(m)["verdicts"][5]
    assert before["matching_photos"] is None and [(y["key"], y["share"]) for y in before["yardsticks"]] == [("signs", 0.7), ("learned", 0.78)]
    m.mismatched = frozenset(bad)
    r = score.build(m)
    after = r["verdicts"][5]
    clean = after.pop("matching_photos")
    assert clean["pairs"] == len(photo) - 40 == 110 and clean["left_out"] == 40 and clean["right"][0] == 1 and clean["right_no_photos"][1] is not None
    assert after == {k: v for k, v in before.items() if k != "matching_photos"} and after["parts"][0]["value"][0] == pytest.approx(110 / 150, abs=1e-4)
    text = markdown(score.build(m))
    assert "110 pairs remain without the 40" in text and "picture statistics, 78% (docs/reviews/leaks-v3.md)" in text

    path, truth = tmp_path / "mismatched.json", [c.truth for c in m.cases]
    assert score_data.mismatched_of(path, truth) is None
    path.write_text(json.dumps({"pairs_any_photo": bad}))
    assert score_data.mismatched_of(path, truth) == set(bad)
    path.write_text(json.dumps({"pairs_any_photo": [*bad, "another"]}))
    assert score_data.mismatched_of(path, truth) is None
    path.write_text(json.dumps({"pairs_any_photo": [next(a.truth["twin_id"] for a, _ in m.pairs if a.truth["told_how"] == "text")]}))
    assert score_data.mismatched_of(path, truth) is None


def test_ended_pairs_are_split_by_the_agents_answer():
    m = material(lambda full, rng, how: 0.0, n=100, pairs=600)
    for a, b in m.pairs:
        b.settled = b.partner == "ended" and int(b.truth["twin_id"][1:]) % 8 == 0
        a.said["google"], b.said["google"] = 0.5, 0.4 if b.settled else 0.6
    r = score.build(m)
    ended = next(x for x in r["verdicts"][3]["by_partner"] if x["key"] == "ended")
    assert [(x["answered"], x["pairs"], x["right"]["google"][0]) for x in ended["by_answer"]] == [(True, 75, 1), (False, 75, 0)]
    assert "an agent did not answer" in markdown(r)


def test_the_answer_is_looked_for_right_behind_the_remark():
    say = lambda who, text: {"from": who, "text": text}  # noqa: E731
    talk = {"conversation_id": "c", "messages": [say("agent", "Then that’s no obstacle."), say("customer", "The dog died."), say("customer", "It doesn't stand in the way?"), say("agent", "OK")]}
    truth, notes = {"ended": ["dog"], "ended_unsaid": []}, {"c": [("dog", 1, "ended")]}
    assert not score_data._settled(truth, [talk], notes)
    talk["messages"].append(say("agent", "I see. Then that shouldn’t get in the way here."))
    assert score_data._settled(truth, [talk], notes) and not score_data._settled(truth | {"ended_unsaid": ["dog"]}, [talk], notes)
    talk["messages"][3:3] = [say("customer", "...")] * 4
    assert not score_data._settled(truth, [talk], notes)


def test_without_estimates_reading_shows_google_alone():
    m = material(lambda full, rng, how: float(chance(full)))
    for c in m.cases:
        for k in ("gbm", "gbm_tables", "regression", "gbm_google", "control"):
            c.said.pop(k, None)
    r = score.build(m)
    found = {v["id"]: v for v in r["verdicts"]}
    assert {k for k, v in found.items() if v["verdict"] == "waiting"} == {"M1", "M2", "4", "8"}
    assert [p["what"] for p in found["4"]["parts"]] == ["Google"] and "Waits for the GBM" in markdown(r)


POWER = {"orders": 1500, "power": 0.8, "rivals": [{"agreement": 0.9, "found": 0.02}, {"agreement": 0.5, "found": 0.05}, {"agreement": 0.7, "found": 0.04}]}


def first(m: Material) -> dict:
    return score.verdicts(m, score.Board([c for c in m.cases if c.truth["set"] == "everyday"]), score.Pairs(m.pairs))[0]


def test_m1_is_shown_against_the_gbm_with_tables_only():
    worse = {"gbm": lambda full, tables, rng: float(chance(tables + rng.normal(0, 1))), "gbm_tables": lambda full, tables, rng: float(chance(tables))}
    m = material(lambda full, rng, how: float(chance(full + rng.normal(0, 0.8))), pairs=50, **worse)
    v = first(m)
    beside = v["against_tables"]
    assert v["verdict"] == "holds_up" and v["could_find"] is None and len(v["parts"]) == 1 and v["parts"][0]["what"] == "Google minus GBM"
    everyday = score.Board([c for c in m.cases if c.truth["set"] == "everyday"])
    assert beside["what"] == "Google minus GBM, tables only" and beside["value"] == score.number(everyday.rank("google", "gbm_tables")) and beside["n"] == 1500
    assert (beside["note"] == score.AHEAD_OF_GBM_ONLY) == (beside["value"][1] <= 0)
    for c in m.cases:
        c.said["gbm_tables"] = c.said["google"]  # surely not ahead of this one
    assert first(m)["against_tables"]["note"] == score.AHEAD_OF_GBM_ONLY and first(m)["verdict"] == "holds_up"
    assert f"**{score.AHEAD_OF_GBM_ONLY}**" in markdown(score.build(m))
    for c in m.cases:
        c.said["gbm_tables"] = 0.2
    assert first(m)["against_tables"]["note"] == ""
    for c in m.cases:
        del c.said["gbm_tables"]
    assert first(m)["against_tables"] is None and first(m)["verdict"] == "holds_up" and "tables only, everyday" not in markdown(score.build(m)).split("| M2")[0]


def test_an_undecided_m1_says_what_could_have_been_found():
    m = material(lambda full, rng, how: 0.0, pairs=50)
    rng = np.random.default_rng(3)
    for c in m.cases:
        c.said["google"] = float(chance(np.log(c.said["gbm"] / (1 - c.said["gbm"])) + rng.normal(0, 0.9)))
    for c in m.cases:  # as good as the other, on average
        c.said["google"], c.said["gbm"] = (c.said["google"], c.said["gbm"]) if rng.random() < 0.5 else (c.said["gbm"], c.said["google"])
    assert first(m)["verdict"] == "undecided" and first(m)["could_find"] is None and "no power analysis" in markdown(score.build(m))
    m.power = POWER
    x = first(m)["could_find"]
    cases = [c for c in m.cases if c.truth["set"] == "everyday"]
    agreement = np.corrcoef(*(np.argsort(np.argsort([c.said[k] for c in cases])) for k in ("google", "gbm")))[0, 1]
    assert 0.7 < agreement < 0.9 and x["agreement"] == pytest.approx(agreement, abs=1e-3) and x["outside"] is None
    assert x["difference"] == pytest.approx(0.04 - 0.02 * (agreement - 0.7) / 0.2, abs=1e-4)
    assert "read between" in x["note"] and "count here" not in x["note"] and x["note"] in markdown(score.build(m))
    m.power = POWER | {"orders": 4000, "rivals": POWER["rivals"][:1]}
    x = first(m)["could_find"]
    assert x["outside"] == "below" and x["difference"] is None and "is not known" in x["note"] and x["note"] in markdown(score.build(m))
    m.power["rivals"] = POWER["rivals"][1:2]
    x = first(m)["could_find"]
    assert x["outside"] == "above" and x["difference"] == 0.05 and "a little smaller" in x["note"] and "Only 1,500 orders count here" in x["note"]
    for c in m.cases:
        c.said["gbm"] = 0.2
    assert first(m)["could_find"] is None


def test_the_power_analysis_must_be_about_this_shop(tmp_path):
    path = tmp_path / "power.json"
    assert score_data.power_of(path, 1500) is None
    path.write_text(json.dumps({"power": 0.8, "everyday": {"orders": 1500, "rivals": POWER["rivals"]}}))
    assert score_data.power_of(path, 1500) == POWER and score_data.power_of(path, 4) is None


def test_question_3_can_rest_on_a_share_of_the_orders():
    m = material(lambda full, rng, how: float(chance(full)), **HELPED)
    for c in m.cases:
        if int((c.truth["twin_id"] or c.id)[1:]) % 3:
            del c.said["google_tables"]
    asked = sum("google_tables" in c.said for c in m.cases if c.truth["set"] == "everyday")
    found = {v["id"]: v for v in score.build(m)["verdicts"]}
    assert found["3"]["parts"][0]["n"] == asked < 1500 == found["M1"]["parts"][0]["n"] and found["3"]["verdict"] == "holds_up"


def test_question_4_by_partner_and_without_pairs_nobody_can_tell_apart():
    m = material(lambda full, rng, how: 0.0, n=200, pairs=400)
    for c in m.cases:  # reads all but what is over, and takes that for a clash
        c.said["google"] = 0.9 if c.told or c.partner == "ended" else 0.1
    for b in [b for _, b in m.pairs if b.partner == "ended"][:60]:
        b.truth["ended"] = b.truth["ended_unsaid"] = ["induction_hob"]
    r = score.build(m)
    rows = {x["key"]: x for x in r["verdicts"][3]["by_partner"]}
    assert {k: x["pairs"] for k, x in rows.items()} == {"harmless": 100, "ended": 40, "other_person": 100} and r["twins"]["unsaid"] == 60
    assert rows["harmless"]["right"]["google"][0] == 1 and rows["ended"]["right"]["google"][0] == 0.5
    assert r["verdicts"][3]["parts"][0]["n"] == 240 == r["twins"]["hard"]["pairs"] and r["twins"]["pairs"] == 400
    assert "60 pairs whose other customer" in markdown(r)


def test_noticing_the_subject_is_not_reading():
    """Rates every order riskier whose customer told anything on the subject: right in silent pairs, a coin toss in hard ones."""
    m = material(lambda full, rng, how: 0.0, pairs=600)
    rng = np.random.default_rng(5)
    for c in m.cases:
        c.said["google"] = float(chance(-1 + rng.normal(0, 0.1) + 2 * (c.told or c.partner in ("ended", "other_person", "harmless"))))
    t = score.twins_of(score.Pairs(m.pairs))
    assert t["right"]["google"][1] > 0.55 and t["partners"][3]["key"] == "silent" and t["partners"][3]["right"]["google"][0] == 1
    assert t["hard"]["pairs"] == 450 and t["hard"]["right"]["google"][1] < 0.5 < t["hard"]["right"]["google"][2]
    assert verdicts(m)["4"] == "falls_short"


def test_a_rule_that_reads_nothing_is_called_out():
    m = material(lambda full, rng, how: float(chance(full)), n=100)
    everyday, twins = score.Board([c for c in m.cases if c.truth["set"] == "everyday"]), score.Pairs(m.pairs)
    assert "Careful" not in score.verdicts(m, everyday, twins)[3]["note"]
    for a, b in m.pairs:
        a.refusals, b.refusals = 1, int(a.id.endswith("0"))
    fourth = score.verdicts(m, everyday, twins)[3]
    assert "More returns refused: 9" in fourth["note"] and fourth["verdict"] == "holds_up"
    assert [r["key"] for r in score.rules_of(twins) if r["above_half"]] == ["refusals"]


def test_the_ceiling_of_what_was_told():
    m = material(lambda full, rng, how: 0.0, pairs=0)
    c = score.ceiling_of(score.Board(m.cases))
    base = np.array([np.log(x.truth["p_return"] / (1 - x.truth["p_return"])) - 1.8 * x.told for x in m.cases])
    ranks = lambda xs: np.argsort(np.argsort(xs))  # noqa: E731
    assert c["told"] == sum(x.told for x in m.cases) and c["share"][0] == pytest.approx(c["told"] / 1500, abs=1e-4)
    assert c["adds"][0] == pytest.approx(1 - np.corrcoef(ranks(base), ranks([x.truth["p_return"] for x in m.cases]))[0, 1], abs=1e-4)


@pytest.mark.parametrize(("value", "low", "high", "mark"), [
    (0.2, 0.1, 0.3, 1), (0.03, 0.01, 0.045, -1), (0.01, -0.02, 0.04, -1), (0.04, -0.02, 0.1, 0), (-0.2, -0.3, -0.1, -1), (0.06, 0.02, 0.1, 1),
])  # fmt: skip
def test_photos_that_add_too_little(value, low, high, mark):
    gain, clear, unclear, wrong = Stat(np.r_[value, np.linspace(low, high, 2001)]), *(Stat(np.r_[x, np.linspace(x - 0.05, x + 0.05, 2001)]) for x in (0.6, 0.52, 0.49))
    assert score.mark_photos(clear, gain) == mark
    assert score.mark_photos(unclear, gain) == min(mark, 0) and score.mark_photos(wrong, gain) == -1


def test_photo_only_evidence_counts_only_when_photos_make_the_difference():
    blind = material(lambda full, rng, how: float(chance(full - 1.8 * (how == "photo"))))
    for c in blind.cases:
        c.said["google_no_photos"] = c.said["google"]
    assert verdicts(blind)["6"] != "holds_up"


def test_too_few_orders_give_no_verdict():
    found = verdicts(material(lambda full, rng, how: float(chance(full)), n=25, pairs=20, **HELPED))
    assert set(found.values()) == {"undecided"}


def test_unclear_cases_are_not_judged_on_finding_a_clash():
    m = material(lambda full, rng, how: float(chance(full)), n=400, pairs=40)
    puzzling = [c for c in m.cases if c.truth["set"] == "everyday" and not c.told][:100]
    for c in puzzling:
        c.truth["unclear"], c.clash = ["tall"], 0.9
    r = score.build(m)
    assert r["clash"]["everyday"]["unclear"] == 100 and r["clash"]["everyday"]["n"] == 300 and r["clash"]["everyday"]["false_alarms"][0] == 0
    assert all(x["share"][0] == 0 for x in r["false_leads"]["false_alarms"].values() if x["n"])
    assert r["scores"]["everyday"]["n"] == 400 == r["verdicts"][0]["parts"][0]["n"]
    assert not {x["checkout_id"] for x in r["examples"]["examples"]} & {c.id for c in puzzling}


@pytest.mark.parametrize("known", [True, False])
def test_an_end_that_nobody_told_the_shop_of_is_no_false_lead(known):
    """Google rightly takes such orders for clashes. That must not look like being fooled."""
    m = material(lambda full, rng, how: 0.0, n=800, pairs=400)
    calm = [c for c in m.cases if c.truth["set"] == "everyday" and not c.told]
    ended = [c for c in calm if c.truth["ended"]]
    for c in m.cases:
        hidden = c in ended[:40] or c.partner == "ended"
        c.truth["ended"], c.truth["ended_unsaid"] = (["induction_hob"], ["induction_hob"] * hidden) if hidden or c in ended else ([], [])
        c.said["google"] = float(chance(np.log(c.truth["p_return"] / (1 - c.truth["p_return"])) + 2 * hidden))
        c.clash = 0.9 if hidden else c.clash
        if not known:
            del c.truth["ended_unsaid"]
    r = score.build(m)
    leads, seven = r["false_leads"], next(v for v in r["verdicts"] if v["id"] == "7")
    assert leads["false_alarms"]["ended"]["n"] == (len(ended) - 40 if known else 0) and leads["false_alarms"]["none"]["n"] == len(calm) - len(ended)
    assert r["clash"]["everyday"]["unsaid"] == (40 if known else len(ended)) and r["clash"]["everyday"]["false_alarms"][0] == 0
    assert seven["verdict"] == "holds_up" and seven["parts"][0]["n"] == 100 and abs(seven["parts"][0]["value"][0]) < 0.05  # somebody else's only
    assert leads["lift"]["twins"]["ended"]["n"] == 0 and r["scores"]["everyday"]["n"] == 800
    assert not {x["checkout_id"] for x in r["examples"]["examples"]} & {c.id for c in m.cases if c.unsaid}
    assert "False leads" in markdown(r)


def test_few_customers_are_few_however_many_orders_they_have():
    knows = lambda full, rng, how: float(chance(full))  # noqa: E731
    many, few = material(knows, each=3, **HELPED), material(knows, n=600, each=25, **HELPED)
    r, s = score.build(many), score.build(few)
    assert set(v["verdict"] for v in r["verdicts"]) == {"holds_up"}
    assert r["verdicts"][0]["parts"][0]["n"] == 1500 and r["verdicts"][0]["parts"][0]["customers"] == 500 == r["scores"]["everyday"]["customers"]
    assert s["verdicts"][0]["parts"][0]["customers"] == 24 and s["verdicts"][0]["too_few"] and s["verdicts"][0]["verdict"] == "undecided"
    assert s["verdicts"][3]["verdict"] == "holds_up" and all(g["few"] for g in s["groups"])  # twins are enough, everyday customers are not
    assert "of 24 customers" in markdown(s)
    alone = score.build(material(knows, n=200, pairs=0))["scores"]["everyday"]
    assert alone["effective"] == {"true_odds": 200, "returned": 200}
    for c in few.cases:
        c.truth["p_return"] = c.said["true_odds"] = 0.1 + 0.01 * (int(c.truth["person_id"][1:]) % 40) if c.truth["set"] == "everyday" else 0.2
    assert score.build(few)["scores"]["everyday"]["effective"]["true_odds"] == 24
    shown = {c.id: c.customer for c in many.cases}
    named = [shown[x["checkout_id"]] for x in r["examples"]["examples"]]
    assert len(set(named)) == len(named)


def test_missing_partner_types_wait():
    m = material(lambda full, rng, how: float(chance(full)))
    for c in m.cases:
        del c.truth["partner"]
    found = verdicts(m)
    assert found["4"] == found["6"] == found["7"] == "waiting" and found["M1"] == "holds_up"


def test_missing_contestants_wait():
    m = material(lambda full, rng, how: float(chance(full)))
    found = verdicts(m)
    assert found["M2"] == found["8"] == "waiting" and found["M1"] == "holds_up"


@pytest.mark.parametrize(("value", "low", "high", "mark"), [
    (0.02, 0.01, 0.03, 1), (0.003, 0.001, 0.005, -1), (0.003, -0.002, 0.008, -1), (0.004, -0.004, 0.012, 0), (-0.02, -0.03, -0.01, -1), (0.02, -0.01, 0.05, 0),
])  # fmt: skip
def test_gains_too_small_to_matter(value, low, high, mark):
    assert score.mark_gain(Stat(np.r_[value, np.linspace(low, high, 2001)])) == mark


# --- numbers -----------------------------------------------------------------------------------------------------------------------------


def test_measures_agree_with_their_plain_definitions():
    rng = np.random.default_rng(3)
    odds, xs = rng.random(300), np.round(rng.random(300), 1)
    back = rng.random(300) < odds
    s = Sample(np.arange(300), 50)
    found = rankings(s, {"x": xs}, odds, back)["x"]
    middle = lambda v: np.array([(v < a).sum() + ((v == a).sum() + 1) / 2 for a in v])  # noqa: E731
    for r in (0, 7, 50):
        rows = np.repeat(np.arange(300), s.times[r])
        assert found["rank"].series[r] == pytest.approx(np.corrcoef(middle(xs[rows]), middle(odds[rows]))[0, 1])
        assert found["auroc"].series[r] == pytest.approx(auroc(xs[rows], back[rows]))


def test_capture_counts_a_part_of_equal_ratings():
    s = Sample(np.arange(20), 10)
    worth = np.r_[np.ones(5), np.zeros(15)]
    assert captures(s, np.full(20, 0.3), worth, (0.1, 0.2))[1].value == pytest.approx(0.2)
    assert captures(s, worth, worth, (0.1, 0.25))[0].value == pytest.approx(0.4)
    assert captures(s, worth, worth, (0.1, 0.25))[1].value == pytest.approx(1)


def test_known_differences_are_recovered():
    m = material(lambda full, rng, how: float(chance(full - 0.7)), n=3000, pairs=0, **HELPED)
    board = score.Board(m.cases)
    of, odds = score.scores_of(board)["of"], board.odds
    lean = of["google"]["lean"]
    assert lean[0] == pytest.approx(float(np.mean(chance(np.log(odds / (1 - odds)) - 0.7) - odds)), abs=1e-3)
    assert lean[1] < lean[0] < lean[2]
    d = next(x for x in score.differences_of(board) if (x["a"], x["b"]) == ("gbm", "google"))
    assert d["rank"][0] == pytest.approx(of["gbm"]["rank"][0] - of["google"]["rank"][0], abs=2e-4) and d["rank"][2] < 0


def test_a_perfect_score_still_has_doubt():
    s = Sample(np.arange(40), 200)
    low, high = share(s, np.ones(40)).ci
    assert low == pytest.approx(0.912, abs=0.005) and high == 1
    low, high = share_difference(s, np.ones(40), np.full(40, 0.5)).ci
    assert low < 0.5 < high or high - low > 0.1


def test_few_customers_have_no_interval():
    assert Sample(np.arange(9)).mean(np.arange(9)).ci is None
    assert extra(Sample(np.arange(30)), np.arange(30.0), np.zeros(30, bool), np.arange(30.0)).value is None


def test_orders_of_one_customer_count_for_less():
    same = np.repeat(np.arange(100) % 4 == 0, 5)
    s = Sample(np.repeat(np.arange(100), 5))
    assert independent(s, same.astype(float), np.ones(500, bool)) == pytest.approx(100)
    assert independent(s, np.arange(500) % 2.0, np.ones(500, bool)) == 500
    assert independent(s, np.ones(500), same) == 25  # nothing shows how alike they are
    low, high = share(s, same).ci
    assert high - low > 0.15 > np.subtract(*reversed(share(Sample(np.arange(500)), same).ci))
    assert share(s, same, np.arange(500) < 100).value == 0.25


def test_twins_are_redrawn_together():
    rng = np.random.default_rng(1)
    shared = np.repeat(rng.normal(size=200), 2)
    width = lambda s: np.subtract(*reversed(s.mean(shared).ci))  # noqa: E731
    assert width(Sample(np.repeat(np.arange(200), 2))) > 1.25 * width(Sample(np.arange(400)))


def test_intervals_hold_the_truth_when_customers_have_several_orders():
    """As below, with 80 customers of 1 to 12 orders each. Their orders are alike in odds and in how each contestant misjudges them."""
    rng = np.random.default_rng(4)

    def draw(customers):
        times = np.minimum(rng.geometric(0.3, customers), 12)
        who = np.repeat(np.arange(customers), times)
        own = lambda sd: np.repeat(rng.normal(0, sd, customers), times)  # noqa: E731
        z = -2 + own(0.7) + rng.normal(0, 0.7, len(who))
        return who, chance(z), rng.random(len(who)) < chance(z), *(chance(z + own(sd) + rng.normal(0, sd, len(who))) for sd in (0.3, 0.6))

    def measures(who, odds, back, a, b, draws=400, seed=0):
        s = Sample(who, draws, seed)
        found = rankings(s, {"a": a, "b": b}, odds, back)
        return [found["a"]["rank"] - found["b"]["rank"], s.mean(a - odds), share(s, odds > 0.2), share(s, back, a > 0.2)]

    truth = [x.value for x in measures(*draw(60_000), draws=1)]
    hits = np.zeros(4)
    for seed in range(200):
        hits += [x.ci[0] <= t <= x.ci[1] for x, t in zip(measures(*draw(80), seed=seed), truth)]
    assert (hits > 177).all(), hits


def test_intervals_hold_the_truth_about_as_often_as_they_say():
    """200 simulated shops, 150 orders each. With 95% coverage, 180 or fewer hits would come once in 1,000 times."""
    rng = np.random.default_rng(8)

    def draw(n):
        odds = chance(rng.normal(-2, 1, n))
        return odds, rng.random(n) < odds, *(odds * np.exp(rng.normal(0, sd, n)) for sd in (0.4, 0.8))

    def measures(s, odds, back, a, b):
        found = rankings(s, {"a": a, "b": b}, odds, back)
        yield found["a"]["rank"] - found["b"]["rank"]
        yield found["a"]["auroc"] - found["b"]["auroc"]
        yield share(s, back)
        yield share_difference(s, (a > odds).astype(float), (b > odds).astype(float))

    truth = [x.value for x in measures(Sample(np.zeros(200_000)), *draw(200_000))]
    hits = np.zeros(4)
    for seed in range(200):
        for k, x in enumerate(measures(Sample(np.arange(150), 400, seed), *draw(150))):
            hits[k] += x.ci[0] <= truth[k] <= x.ci[1]
    assert (hits > 180).all() and (hits < 200).any(), hits


# --- the report --------------------------------------------------------------------------------------------------------------------------


@pytest.fixture(scope="module")
def planted():
    m = material(lambda full, rng, how: float(chance(full + rng.normal(0, 0.5))), n=400, pairs=60, **HELPED)
    return m, score.build(m)


def test_report_is_plain_json_and_reads_as_text(planted):
    m, r = planted
    assert json.loads(json.dumps(r, allow_nan=False))["verdicts"][0]["id"] == "M1"
    text = markdown(r)
    assert "MOCK" not in text and "PROVISIONAL" not in text and "nan" not in text.lower() and "None" not in text
    assert "## Examples" in text


def test_ids_only_in_the_examples(planted):
    m, r = planted
    names = {c.id for c in m.cases} | {c.truth["twin_id"] for c in m.cases}
    rest = json.dumps({k: v for k, v in r.items() if k != "examples"})
    assert not any(f'"{x}"' in rest for x in names)
    assert len(r["orders"]["rows"]) == len(m.cases) and len(r["orders"]["rows"][0]) == len(r["orders"]["columns"])


def test_examples_are_the_middle_ones(planted):
    m, r = planted
    first = r["examples"]["examples"][0]
    group = sorted((a.said["google"], a.id) for a, _ in m.pairs if a.truth["told_how"] == "text")
    assert first["checkout_id"] == group[(len(group) - 1) // 2][1]
    assert first["twin"]["told_how"] is None and first["excerpt"]["messages"][0]["told_here"]
    assert len({x["checkout_id"] for x in r["examples"]["examples"]}) == len(r["examples"]["examples"])


def test_denied_returns_have_groups_and_an_example(planted):
    m, r = planted
    told = [c for c in m.cases if c.truth["told_in_denied"]]
    groups = {g["key"]: g["n"] for g in r["groups"]}
    assert groups["denied_told"] == sum(c.truth["set"] == "everyday" for c in told) < groups["denied"] == 400 - groups["never_denied"]
    assert [x["n"] for x in r["told"]["denied"]] == [sum(c.told for c in m.cases) - len(told), len(told)]
    at = r["orders"]["columns"].index("denied")
    assert sum(row[at] == 2 for row in r["orders"]["rows"]) == len(told)
    shown = r["examples"]["examples"][-1]
    assert "denied" in shown["group"] and shown["told_in_denied"] and shown["excerpt"]["conversation_id"] == "v0"


def test_returns_never_sent_have_groups(planted):
    m, r = planted
    told = [c for c in m.cases if c.unsent and c.truth["told_in_unsent"]]
    groups = {g["key"]: g["n"] for g in r["groups"]}
    assert 0 < groups["unsent_told"] == sum(c.truth["set"] == "everyday" for c in told) < groups["unsent"] == 400 - groups["never_unsent"]
    assert [x["n"] for x in r["told"]["unsent"]] == [sum(c.told for c in m.cases) - len(told), len(told)]
    at = r["orders"]["columns"].index("unsent")
    assert sum(row[at] == 2 for row in r["orders"]["rows"]) == len(told)


@pytest.mark.parametrize(("closed_at", "known"), [("2026-09-30T10:00:00", True), ("2026-10-03T09:30:00", False), ("2026-11-01T10:00:00", False)])
def test_an_approved_return_counts_only_once_it_has_lapsed(closed_at, known):
    store, name = st.load_store(MINI), "k30517"  # ordered on 2026-10-03 at 09:30
    line = store.sales[store.checkouts[name]["customer_id"]][0]
    object.__setattr__(line, "case", {"opened_at": "2026-08-20T10:00:00", "returned_at": None, "reason": None, "via": "form", "outcome": "not_sent", "closed_at": closed_at})
    assert score_data.never_sent(store, store.checkouts[name]["customer_id"], store.checkouts[name]["as_of"]) is known


def test_groups_split_the_orders(planted):
    _, r = planted
    n = {g["key"]: g["n"] for g in r["groups"]}
    assert n["clash_told"] + n["clash_untold"] + n["no_clash"] == 400 == n["customer_new"] + n["customer_old"]
    assert n["clash_text"] + n["clash_photo"] + n["clash_both"] == n["clash_told"]
    assert all(g["few"] == (g["customers"] < 30) and g["customers"] <= g["n"] for g in r["groups"])


def test_refits_widen_the_gain(planted):
    m, r = planted
    noisy = [{k: {c.id: c.said[k] * random.Random(f"{c.id}{n}").uniform(0.5, 2) for c in m.cases} for k in ("gbm_google", "control")} for n in range(10)]
    everyday = score.Board([c for c in m.cases if c.truth["set"] == "everyday"])
    value, low, high = score.verdicts(replace(m, refits=noisy), everyday, score.Pairs(m.pairs))[1]["with_doubt_about_the_weights"]
    assert r["verdicts"][1]["parts"][0]["value"][0] == value
    assert low < r["verdicts"][1]["parts"][0]["value"][1] and high > r["verdicts"][1]["parts"][0]["value"][2]


# --- from files --------------------------------------------------------------------------------------------------------------------------


@pytest.fixture(scope="module")
def mock_run(tmp_path_factory):
    """A mock run on the tiny shop, with a truth and estimates made up here."""
    home = tmp_path_factory.mktemp("shop")
    shutil.copytree(MINI, home / "store")
    store = st.load_store(home / "store")
    ids = list(store.checkouts)
    row = {"person_id": "p", "clash": [], "told": [], "told_how": None, "ended": [], "near_miss": [], "twin_id": None, "cause": None, "returned": False, "p_return": 0.1, "set": "everyday"}
    told = {"set": "twin", "twin_id": "t"}
    rows = [row | {"id": k} for k in ids[2:]] + [row | told | {"id": ids[1]}, row | told | {
        "id": ids[0], "clash": ["induction_hob"], "told": ["induction_hob"], "told_how": "photo", "returned": True, "p_return": 0.5}]  # fmt: skip
    (home / "hidden").mkdir()
    (home / "hidden" / "truth.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    talk = store.talks[store.checkouts[ids[0]]["customer_id"]][0]["conversation_id"]
    (home / "hidden" / "talks.jsonl").write_text(json.dumps({"conversation_id": talk, "told": [["induction_hob", "now", 1]]}) + "\n")
    past = ["/".join(k) for k in store.past]
    each = {k: {x: 0.01 * n + 0.001 * i for n, x in enumerate(ids, 1)} for i, k in enumerate(score_data.TRAINED)}
    estimates = {"meta": {"store_hash": score.trained.store_hash(home / "store")}, "test": each, "past": {k: dict.fromkeys(past, 0.2) for k in each},
                 "past_returned": past[:1], "past_customer": {"/".join(k): store.lines[k][0]["customer_id"] for k in store.past}}  # fmt: skip
    (home / "estimates.json").write_text(json.dumps(estimates))
    run = home / "mock-test-1"
    recipe = {"past": False, "conditions": None, "limit": None, "store": str(home / "store")}
    stream(mock_client(), live.requests(store), run, recipe)
    return home, run


def test_mock_report_shouts_and_hides_the_models(mock_run):
    home, run = mock_run
    r = score.write_report(run, estimates_file=home / "estimates.json", curve_file=home / "none.json")
    assert r["mock"] and r["notice"].startswith("MOCK") and r["learning_curve"] is None
    assert (run / "report.md").read_text().startswith("# MOCK report")
    assert json.loads((run / "report.json").read_text())["progress"]["scored"] == 4
    m = score_data.gather(run, estimates_file=home / "estimates.json", curve_file=home / "none.json")
    real = json.loads((home / "estimates.json").read_text())["test"]["gbm"]
    assert {c.id: c.said["gbm"] for c in m.cases} != real and sorted(c.said["gbm"] for c in m.cases) == sorted(real.values())
    first = next(c for c in m.cases if c.told)
    assert first.mention.message == 1 and first.mention.kind == "induction_hob"


def test_combination_learns_from_the_past_run(mock_run, tmp_path, monkeypatch):
    home, run = mock_run
    store = st.load_store(home / "store")
    recipe = {"past": True, "conditions": None, "limit": None, "store": str(home / "store")}
    stream(mock_client(), live.requests(store, past=True), tmp_path / "mock-past", recipe)
    got = {}

    def combine(estimates, past, test):
        got.update(estimates=estimates, past=past, test=test)
        return {"gbm_google": dict.fromkeys(test, 0.4), "control": dict.fromkeys(test, 0.3), "meta": {"weights": {}}}

    monkeypatch.setitem(sys.modules, "gd2.shop.models", SimpleNamespace(combine=combine))
    monkeypatch.setattr("gd2.shop.models", sys.modules["gd2.shop.models"], raising=False)
    files = {"estimates_file": home / "estimates.json", "curve_file": home / "none.json"}
    early = score.write_report(run, tmp_path / "mock-past", **files)
    assert "needs more past orders" in early["notice"] and early["verdicts"][1]["verdict"] == "waiting" and not got
    monkeypatch.setattr(score_data, "LEARNABLE", 1)
    r = score.write_report(run, tmp_path / "mock-past", **files)
    assert got["past"].keys() == {"/".join(k) for k in store.past} and got["test"].keys() == store.checkouts.keys()
    assert all(x.keys() == {"returned", "return_risk", "clash"} for x in got["past"].values())
    assert r["scores"]["everyday"]["of"]["gbm_google"]["likelihood"] == 0.4 and not r["provisional"] and r["progress"]["past"]["finished"]
    with pytest.raises(SystemExit, match="--past-run"):
        score_data.gather(tmp_path / "mock-past", **files)


def test_unfinished_run_compares_only_complete_orders(mock_run, tmp_path):
    home, run = mock_run
    part = tmp_path / "mock-part"
    shutil.copytree(run, part)
    lines = [x for x in (part / "results.jsonl").read_text().splitlines() if '"item_id": "tables:k51940"' not in x]
    (part / "results.jsonl").write_text("\n".join(lines) + "\n")
    m = score_data.gather(part, estimates_file=home / "none.json", curve_file=home / "none.json")
    assert len(load_run(part)[1]) > len(m.cases) == 3 and not m.progress["finished"]
    assert "PROVISIONAL: 3 of 4" in score.notice_of(m)


def test_requests_left_out_are_not_scored_nor_waited_for(mock_run, tmp_path, monkeypatch):
    home, run = mock_run
    store = st.load_store(home / "store")
    out = {next(k for k, c in store.checkouts.items() if k in json.loads((home / "estimates.json").read_text())["test"]["gbm"]), "/".join(next(iter(store.past)))}
    stream(mock_client(), live.requests(store, past=True), tmp_path / "mock-past", {"past": True, "conditions": None, "limit": None, "store": str(home / "store")})
    monkeypatch.setattr(score_data, "LEFT_OUT", frozenset(out))
    m = score_data.gather(run, tmp_path / "mock-past", estimates_file=home / "none.json", curve_file=home / "none.json")
    assert not out & {c.id for c in m.cases} and m.progress["finished"] and m.progress["test_orders"] == len(m.cases) == 3
    assert m.progress["past"]["finished"] and m.progress["past"]["past_orders"] == len(store.past) - 1
    assert "M1, M2 and question 8 wait" in score.notice_of(m)


def test_a_share_of_tables_keeps_the_other_orders(mock_run, tmp_path):
    home, run = mock_run
    part = tmp_path / "mock-share"
    shutil.copytree(run, part)
    meta = json.loads((part / "meta.json").read_text())
    meta["recipe"]["tables_share"] = 0.3
    (part / "meta.json").write_text(json.dumps(meta))
    lines = [x for x in (part / "results.jsonl").read_text().splitlines() if '"item_id": "tables:k51940"' not in x]
    (part / "results.jsonl").write_text("\n".join(lines) + "\n")
    m = score_data.gather(part, estimates_file=home / "none.json", curve_file=home / "none.json")
    assert len(m.cases) == 4 and sum("google_tables" in c.said for c in m.cases) == 3 and "Only 30% of the orders" in score.notice_of(m)


def test_mock_never_replaces_real_results(mock_run, tmp_path):
    home, run = mock_run
    score.write_report(run, estimates_file=home / "none.json", curve_file=home / "none.json")
    assert score.publish(run, tmp_path / "site").exists()
    (tmp_path / "site" / "results.json").write_text('{"mock": false}')
    with pytest.raises(SystemExit, match="mock"):
        score.publish(run, tmp_path / "site")


def test_command_line(mock_run, capsys, monkeypatch):
    home, run = mock_run
    monkeypatch.setattr(score.trained, "ESTIMATES", home / "none.json")
    cli.main(["report", "--run-dir", str(run)])
    assert "MOCK" in capsys.readouterr().out
    cli.main(["watch", "--run-dir", str(run), "--every", "1s", "--to", str(home / "site"), "--once"])
    assert json.loads((home / "site" / "results.json").read_text())["mock"]
    for text in ("15", "0m", "x", "5d"):
        with pytest.raises(SystemExit):
            cli.main(["watch", "--run-dir", str(run), "--every", text, "--to", str(home)])


def test_learning_curve_comes_from_the_run_first(tmp_path):
    row = {"n": 50, "returns": 7.5, "draws": 3, "spearman": [0.1, 0.2, 0.3], "auroc": [0.5, 0.5, 0.5], "minus_google": None}
    curve = {"meta": {"store_hash": score.trained.store_hash(MINI)}, "sizes": [50], "draws": 3, "google": None, "reading": None, "curves": {"gbm": [row]}}
    general, run = tmp_path / "curve.json", tmp_path / "run"
    run.mkdir()
    general.write_text(json.dumps(curve))
    got = score_data.curve_of(run, general, MINI)
    assert got["curves"]["gbm"][0]["rank"] == [0.2, 0.12, 0.28] and not got["with_google"]
    (run / "curve.json").write_text(json.dumps(curve | {"google": {"spearman": 0.4, "auroc": 0.6}}))
    assert score_data.curve_of(run, general, MINI)["google"]["spearman"] == 0.4
    general.write_text(json.dumps(curve | {"meta": {"store_hash": "other"}}))
    assert score_data.curve_of(tmp_path, general, MINI) is None
