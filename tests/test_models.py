"""The trained models: learned from the shop's side only, the same each time, and the combination finds weights that are known."""

import ast
import json
import subprocess
import sys
from dataclasses import asdict

import numpy as np
import pandas as pd
import pytest

pytest.importorskip("lightgbm")

from random_store import random_tables, write

from gd2.schema import ROOT, Result
from gd2.shop import estimates, models, said, table, words
from gd2.shop import store as st

GRID = (models.Settings(4, 30, 0.3, 10, 0.1, trees=150), models.Settings(8, 60, 0.3, 30, 0.1, codes=False, trees=150))


@pytest.fixture(scope="module", autouse=True)
def one_thread():
    """Matrix libraries with many threads are many times slower while other tests run."""
    import scipy.linalg, sklearn.decomposition  # noqa: E401, F401
    from threadpoolctl import threadpool_limits

    with threadpool_limits(1):
        yield


@pytest.fixture(scope="module")
def shop(tmp_path_factory):
    folder = tmp_path_factory.mktemp("shop")
    return write(folder / "a", *random_tables(200, seed=2))


@pytest.fixture(scope="module")
def made(shop):
    folder = shop[0].parents[1] / "cache"
    first = models.build(shop[0], GRID, (30.0, 300.0), bag=1, cache=folder)
    next(folder.rglob("copy-3.pickle")).unlink()
    assert models.build(shop[0], GRID, (30.0, 300.0), bag=1, cache=folder) == first
    return first


def test_build_needs_no_hidden_side_and_repeats(shop, made):
    """In a fresh process that may not open anything under hidden/ or source/."""
    code = f"""
import json, sys
from pathlib import Path
def no_peeking(event, args):
    if event in ("open", "os.listdir", "os.scandir") and {{"hidden", "source"}} & set(Path(str(args[0])).parts):
        raise PermissionError("wall: " + str(args[0]))
sys.addaudithook(no_peeking)
from gd2.shop import models
grid = tuple(models.Settings(**g) for g in json.loads({json.dumps([asdict(g) for g in GRID])!r}))
print(json.dumps(models.build(Path({str(shop[0])!r}), grid, (30.0, 300.0), bag=1, workers=2)))
"""
    done = subprocess.run([sys.executable, "-c", code], cwd=ROOT, capture_output=True, text=True)
    assert done.returncode == 0, done.stderr[-2000:]
    assert json.loads(done.stdout) == json.loads(json.dumps(made))


def test_only_named_functions_touch_the_hidden_side():
    """`facts_told` and `true_odds` are the only readers, and nothing that trains calls them."""
    code = {name: ast.parse((ROOT / "gd2" / "shop" / f"{name}.py").read_text(encoding="utf-8")) for name in ("table", "listing", "words", "said", "models", "estimates")}
    users = {}
    for name, tree in code.items():
        for f in ast.walk(tree):
            if isinstance(f, (ast.FunctionDef, ast.AsyncFunctionDef)):
                used = {n.id for n in ast.walk(f) if isinstance(n, ast.Name)} | {n.attr for n in ast.walk(f) if isinstance(n, ast.Attribute)}
                users[f"{name}.{f.name}"] = used
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom):
                assert not {node.module, *(a.name for a in node.names)} & {"goods", "people", "shopping", "types", "build", "background"}, name
    assert {f for f, used in users.items() if "facts_told" in used} == {"models.add_facts"}
    assert {f for f, used in users.items() if "true_odds" in used} == {"models.evaluate"}
    assert {f for f, used in users.items() if used & {"TRUTH", "truth_path"}} <= {"models.facts_told", "models.add_facts", "models.true_odds", "models.evaluate", "models.main"}
    assert {f for f, used in users.items() if "add_facts" in used} == {"models.main"}
    told_in_denied = [name for name in code if "told_in_denied" in (ROOT / "gd2" / "shop" / f"{name}.py").read_text(encoding="utf-8")]
    assert set(told_in_denied) <= {"models"}


def test_what_the_file_holds(shop, made, tmp_path):
    truth = [json.loads(line) for line in shop[1].read_text().splitlines()]
    tests, past = ({r["id"] for r in truth if (r["set"] == "past") == side} for side in (False, True))
    full = models.add_facts(json.loads(json.dumps(made)), shop[1])
    for name in models.CONTESTANTS:
        assert full["test"][name].keys() == tests and full["past"][name].keys() == past
        assert all(0 < p < 1 for side in ("test", "past") for p in full[side][name].values())
    assert set(full["past_returned"]) == {r["id"] for r in truth if r["set"] == "past" and r["returned"]}
    path = tmp_path / "estimates.json"
    path.write_text(json.dumps(full))
    assert estimates.load(path, shop[0])["test"] == full["test"]
    with pytest.raises(ValueError, match="another version"):
        estimates.load(path, ROOT / "tests" / "fixtures" / "ministore")


def test_a_stopped_run_goes_on_after_the_last_stage(tmp_path):
    seen = []
    make = lambda: seen.append(1) or {"a": np.arange(3)}  # noqa: E731
    first, again = (models.kept(tmp_path / "x", "stage", make) for _ in range(2))
    assert len(seen) == 1 and np.array_equal(first["a"], again["a"]) and models.kept(None, "stage", make) and len(seen) == 2


def test_models_rank(shop, made):
    rank = {name: s["rank"] for name, s in models.evaluate(made, "past", shop[1]).items()}
    assert min(rank[m] for m in ("regression", "gbm", "gbm_tables")) > 0.3  # this shop is too small to say which of them is best


def test_the_facts_help_where_they_matter(tmp_path):
    r, n = np.random.default_rng(4), 20_000
    gbm, told, clash = r.normal(-2, 0.7, n), r.random(n) < 0.5, r.random(n) < 0.2
    odds = models.sigmoid(gbm + 2.0 * (told & clash))
    keys, hit = [f"o{i}/l1" for i in range(n)], r.random(n) < odds
    truth = tmp_path / "truth.jsonl"
    truth.write_text("".join(json.dumps({"id": k, "set": "past", "person_id": k, "p_return": float(o), "returned": bool(h), "clash": ["a"] * int(c), "told": ["a"] * int(t), "ended": [], "near_miss": []}) + "\n" for k, o, h, c, t in zip(keys, odds, hit, clash, told)))
    p = dict(zip(keys, models.sigmoid(gbm).tolist()))
    full = models.add_facts({"meta": {"settings": {}}, "past": {"gbm": p}, "test": {"gbm": {k: p[k] for k in keys[:500]}}, "past_returned": [k for k, h in zip(keys, hit) if h], "past_customer": {k: k for k in keys}}, truth)
    rank = {name: s["rank"] for name, s in models.evaluate(full, "past", truth).items()}
    assert rank["gbm_facts"] > rank["gbm"] + 0.02 and rank["gbm_facts"] > 0.98


def test_halving_keeps_the_best_and_gives_estimates_for_all():
    r = np.random.default_rng(0)
    n = 6000
    frame = pd.DataFrame(r.normal(size=(n, 4)), columns=list("abcd"), dtype=np.float32)
    hit, customers = r.random(n) < models.sigmoid(2 * frame["a"] * frame["b"]).to_numpy(), np.array([f"c{i % 1500}" for i in range(n)])
    part = models.Window(np.arange(4000), hit[:4000], np.arange(4000, n), hit[4000:])
    grid = tuple(models.Settings(leaves, 20, 1.0, 1.0, 0.1, codes=False, trees=60) for leaves in (2, 3, 6, 12, 20))  # two leaves cannot see a product of two columns
    seen = []

    def make(parts):
        seen.append([len(w.rows) for w in parts])
        return [frame] * len(parts)

    chosen, tried, p = models.choose_by_halving(make, [part], customers, grid, rungs=((1 / 4, 3), (1 / 2, 2)))
    assert [t["customers"] for t in tried] == [0.25] * 5 + [0.5] * 3 + [1] * 2 and chosen.num_leaves > 3 and len(p) == 2000
    assert seen[0][0] < seen[1][0] < seen[2][0] == 4000


def test_what_columns_add_is_judged_on_the_past(shop):
    made = models.what_columns_add(shop[0], (models.Settings(4, 30, 0.3, 10, 0.1, trees=30),))
    assert set(made["models"]) == {"tables", "words", "said", "both"} and made["columns"]["words"] > made["columns"]["tables"]
    d = made["models"]["words"]["all"]
    assert d["low"] <= d["difference"] <= d["high"]
    assert d["difference"] == pytest.approx(made["models"]["words"]["log_loss"] - made["models"]["tables"]["log_loss"])


def test_words_find_the_term_that_goes_with_a_kind_of_product(shop):
    store = st.load_store(shop[0])
    t = table.build(store)
    w = words.Words(store, t)
    rows, back = t.settled()
    kinds = [p["category"] + p["subcategory"] for p in store.products.values()]
    cookware = sorted(set(kinds)).index("Home & KitchenCookware")
    assert "induction" in " ".join(w.terms(rows, back, cookware, 25))
    columns = w.columns(rows, back, t.test)
    assert columns.shape == (len(rows) + len(t.test), w.width())
    fact = columns["text_telling_listing"].to_numpy()[: len(rows)]
    assert fact[back].mean() > fact[~back].mean()  # on rows judged by a copy that did not see the customer


def test_words_after_the_moment_change_nothing(shop):
    tables, _ = random_tables(60, seed=5)
    now = "2026-10-01T00:00:00"
    store = st.make_store(tables)
    t = table.build(store)
    rows, back = t.settled(int(table.asked_at(["2026-08-31"])[0]))
    asked = t.test[t.at[t.test] <= table.asked_at([now])[0]]
    first = words.Words(store, t).columns(rows, back, asked)
    for c in tables["conversations"]:
        for m in c["messages"]:
            if m["at"] >= now:
                m["text"] = "induction elevator woollen " * 5
    changed = st.make_store(tables)
    again = table.build(changed)
    assert len(asked) and words.Words(changed, again).columns(rows, back, asked).equals(first)
    both = np.r_[rows, asked]  # whatever rules said.py holds by now
    assert said.Said(changed, again).columns(both).equals(said.Said(store, t).columns(both))


def test_facts_found_by_rule_become_columns(shop, monkeypatch):
    store = st.load_store(shop[0])
    t = table.build(store)
    rows, back = t.settled()

    def with_columns(frame):
        monkeypatch.setattr(said.Said, "columns", lambda self, rows: frame(len(rows)))
        return words.Words(store, t)

    none = with_columns(lambda n: pd.DataFrame(index=range(n))).columns(rows, back, t.test)
    some = with_columns(lambda n: pd.DataFrame({"said_place": np.arange(n)})).columns(rows, back, t.test)
    assert some.drop(columns="said_place").equals(none) and np.array_equal(some["said_place"], np.r_[rows, t.test])
    for wrong, why in ((lambda n: pd.DataFrame({"place": np.zeros(n)}), "said_"), (lambda n: pd.DataFrame({"said_x": np.zeros(n - 1)}), "rows"), (lambda n: pd.DataFrame({"said_x": np.full(n, np.inf)}), "infinite")):
        with pytest.raises(ValueError, match=why):
            with_columns(wrong)


def answered_orders(n, weights, seed=3):
    """Orders whose odds follow a known formula of the GBM's logit and three answers."""
    r = np.random.default_rng(seed)
    gbm, said, risk, clash = r.normal(-2, 1, n), r.normal(-1.5, 1, n), r.uniform(0, 4, n), r.normal(-2, 1.5, n)
    chance = models.sigmoid(weights[0] + weights[1] * gbm + weights[2] * said + weights[3] * risk + weights[4] * clash)
    keys = [f"o{i}/l1" for i in range(n)]
    answers = {k: {"returned": float(models.sigmoid(a)), "return_risk": float(b), "clash": float(models.sigmoid(c))} for k, a, b, c in zip(keys, said, risk, clash)}
    saved = {"past": {"gbm": dict(zip(keys, models.sigmoid(gbm).tolist()))}, "past_returned": [k for k, y in zip(keys, r.random(n) < chance) if y], "past_customer": {k: f"c{i // 2}" for i, k in enumerate(keys)}}
    return saved, answers, dict(zip(keys, chance))


def test_combination_recovers_known_weights():
    want = (0.3, 0.6, 0.5, 0.2, 0.4)
    saved, answers, chance = answered_orders(40_000, want)
    saved["test"] = {"gbm": {k: saved["past"]["gbm"][k] for k in list(answers)[:500]}}
    out = models.combine(saved, answers, {k: answers[k] for k in saved["test"]["gbm"]})
    m = out["meta"]["gbm_google"]
    assert np.allclose(np.array(m["weights"][1:]) / m["sd"], want[1:], atol=0.06)
    assert out["meta"]["inputs"] == ["gbm", "returned", "return_risk", "clash"]
    assert max(abs(p - chance[k]) for k, p in out["gbm_google"].items()) < 0.05
    off = {name: np.mean([abs(p - chance[k]) for k, p in out[name].items()]) for name in ("gbm_google", "control")}
    assert off["gbm_google"] < off["control"] / 3


def test_combination_without_an_answer_and_with_strangers():
    saved, answers, _ = answered_orders(600, (0, 1, 0, 0, 0))
    saved["test"] = saved["past"]
    some = {k: {q: v for q, v in a.items() if q != "clash"} for k, a in list(answers.items())[:300]}
    assert models.combine(saved, some, some)["meta"]["inputs"] == ["gbm", "returned", "return_risk"]
    with pytest.raises(ValueError, match="no estimate"):
        models.combine(saved, answers | {"o9999/l1": answers["o1/l1"]}, some)


def test_answers_of_a_run(tmp_path):
    good = {"answers": {"returned": {"noul": 0.2}, "return_risk": {"score": 0.7}, "clash": {"noul": 0.1}}}
    rows = [Result(i, i.split(":")[0], "m", r, error=e) for i, r, e in (("messy:k1", good, None), ("messy:o1/l1", good, None), ("tables:k1", good, None), ("messy:k2", None, "500"))]
    (tmp_path / "results.jsonl").write_text("".join(json.dumps(asdict(r)) + "\n" for r in rows))
    assert models.answers(tmp_path) == {k: {"returned": 0.2, "return_risk": 0.7, "clash": 0.1} for k in ("k1", "o1/l1")}


def test_logistic_agrees_with_sklearn_and_calibration_with_the_truth():
    from sklearn.linear_model import LogisticRegression

    r = np.random.default_rng(0)
    x = r.normal(size=(3000, 4)) * (1, 5, 0.1, 2)
    hit = r.random(3000) < models.sigmoid(x @ (0.5, 0.1, 3, 0) - 1)
    ours = models.fit_logistic(x, hit, 10.0)
    theirs = LogisticRegression(C=0.1, tol=1e-9, max_iter=1000).fit((x - x.mean(0)) / x.std(0), hit)
    assert np.allclose(ours.weights[1:], theirs.coef_[0], atol=1e-3)
    p = r.uniform(0.02, 0.9, 50_000)
    fix = models.calibrate(p, r.random(50_000) < models.sigmoid(-0.5 + 0.8 * models.logit(p)))
    assert abs(fix.shift + 0.5) < 0.05 and abs(fix.slope - 0.8) < 0.05


def test_windows_are_later_and_about_other_customers(shop):
    t = table.build(st.load_store(shop[0]))
    for w in models.windows(t):
        assert t.at[w.rows].max() + table.SETTLED * table.DAY <= t.at[w.asked].min()
        assert not set(t.customers[w.rows]) & set(t.customers[w.asked]) and len(w.asked) > 20
        assert t.at[w.asked].max() < t.cutoff
