"""The power analysis: standard errors that agree with the plain bootstrap, invented rivals that are what they claim, and nothing printed about an order."""

import json

import numpy as np
import pytest

pytest.importorskip("scipy")

from gd2.shop import models, power


@pytest.fixture(scope="module", autouse=True)
def one_thread():
    """Matrix libraries with many threads are many times slower while other tests run."""
    import scipy.linalg, sklearn.decomposition  # noqa: E401, F401
    from threadpoolctl import threadpool_limits

    with threadpool_limits(1):
        yield


def pool(n=1500, seed=1, name="everyday"):
    r = np.random.default_rng(seed)
    true = r.normal(-2, 1.2, n)
    gbm = models.sigmoid(true + r.normal(0, 1.0, n))
    return power.Orders([f"{name}{i}" for i in range(n)], np.array([f"{name}c{i // 2}" for i in range(n)]), models.sigmoid(true), {"gbm": gbm, "gbm_tables": models.sigmoid(models.logit(gbm) + r.normal(0, 0.3, n))})


def test_standard_error_and_orders_needed():
    from scipy.stats import spearmanr

    p = pool(400)
    got = power.model_pairs(p, 400)[0]
    r, names = np.random.default_rng(5), np.unique(p.customers)
    diffs = []
    for _ in range(400):
        at = np.concatenate([np.flatnonzero(p.customers == c) for c in r.choice(names, len(names))])
        diffs.append(spearmanr(p.p["gbm"][at], p.odds[at])[0] - spearmanr(p.p["gbm_tables"][at], p.odds[at])[0])
    assert got["standard_error"] == pytest.approx(np.std(diffs), rel=0.2)
    assert power.needed(0.01, 1000) == pytest.approx(1000 * 2.8016**2, rel=1e-3)
    assert power.needed(0.02, 1000) == pytest.approx(4 * power.needed(0.01, 1000), rel=1e-3)


@pytest.mark.parametrize("agreement", [0.7, 0.9, 0.98])
def test_rivals_are_what_they_claim(agreement):
    p = pool(4000)
    made = power.rival(p.p["gbm"], p.odds, agreement, 0.01, np.random.default_rng(3))
    assert power.spearman(made, p.odds) - power.spearman(p.p["gbm"], p.odds) == pytest.approx(0.01, abs=0.002)
    assert power.spearman(made, p.p["gbm"]) == pytest.approx(agreement, abs=0.03)


def test_the_more_they_agree_the_fewer_orders():
    rivals = power.everyday(pool(1500), 300)["rivals"]
    wanted = [r["orders_needed"] for r in rivals]
    assert len(wanted) >= 6 and wanted == sorted(wanted, reverse=True)
    assert wanted[-1] <= power.at_agreement(rivals, 0.97) <= wanted[0]


def test_played_out_it_finds_the_difference_as_often_as_promised():
    p = pool(2000)
    size = power.at_agreement(power.everyday(p, 400)["rivals"], 0.95)
    assert 0.6 < power.found_share(p, size, 0.95, tries=40, n_boot=150) < 0.97


def test_more_past_orders_lose_less():
    p = pool(3000, name="past")
    facts = {k: (float(i % 20 == 0), 0, 0, 0) for i, k in enumerate(p.keys)}
    few, many = power.weights(p, facts, (200, 6000), tries=12)
    assert many["lost_19_of_20"] < few["lost_19_of_20"] and many["estimates_move"] < few["estimates_move"]


def test_recommends_and_says_nothing_about_single_orders(tmp_path):
    every, past = pool(1200), pool(1200, 2, "past")
    rows = [{"id": k, "set": s, "person_id": c, "p_return": float(o), "returned": False, "clash": ["a"] if i % 25 == 0 else [], "told": ["a"], "ended": [], "near_miss": []}
            for s, p in (("everyday", every), ("past", past)) for i, (k, c, o) in enumerate(zip(p.keys, p.customers, p.odds))]  # fmt: skip
    truth = tmp_path / "truth.jsonl"
    truth.write_text("".join(json.dumps(r) + "\n" for r in rows))
    side = lambda p: {name: dict(zip(p.keys, v.tolist())) for name, v in p.p.items()}  # noqa: E731
    made = power.build({"test": {}, "past": side(past)}, truth, tries=5, past_sizes=(300, 1200), redraws=5)
    assert [r["agreement"] for r in made["by_customer"]] == [0.8, 0.9]
    assert made["recommendation"]["everyday"] >= power.FLOORS["everyday"]
    text = power.show(made) + json.dumps(made)
    assert made["twins"] == []
    assert "Recommendation" in text and "everyday1" not in text and "past1" not in text and "p_return" not in text


def test_the_stand_in_ranks_as_well_as_the_gbm_on_past_orders(tmp_path):
    past, every = pool(3000, 2, "past"), pool(3000)
    truth = tmp_path / "truth.jsonl"
    truth.write_text("".join(json.dumps({"id": k, "set": "everyday", "person_id": c, "p_return": float(o), "returned": False}) + "\n" for k, c, o in zip(every.keys, every.customers, every.odds)))
    made = power.stand_in(truth, "everyday", past)
    assert len(made.keys) == 3000 and power.spearman(made.p["gbm"], made.odds) == pytest.approx(power.spearman(past.p["gbm"], past.odds), abs=0.03)


def test_many_orders_of_a_customer_need_more_orders():
    p = pool(1600)
    crowded = power.Orders(p.keys, np.repeat(np.arange(200), 8), p.odds, p.p)
    of = lambda q: next(r for r in power.everyday(q, 300)["rivals"] if r["agreement"] == 0.8)  # noqa: E731
    assert of(crowded)["orders_needed"] > 1.2 * of(crowded)["needed_one_each"] and of(crowded)["orders_needed"] > of(p)["orders_needed"]


def test_leads_that_show_with_so_many_pairs(tmp_path):
    truth = tmp_path / "truth.jsonl"
    rows = []
    for i in range(400):
        rows += [{"set": "twin", "twin_id": f"T{i}", "clash": ["a"], "told": ["a"], "told_how": "photo" if i < 100 else "text", "partner": None},
                 {"set": "twin", "twin_id": f"T{i}", "clash": [], "told": [], "told_how": None, "partner": "silent" if i % 4 else "ended"}]  # fmt: skip
    truth.write_text("".join(json.dumps(r) + "\n" for r in rows))
    every, hard, photo, both = power.twins(truth)
    assert [r["number"] for r in (every, hard, photo, both)] == [400, 100, 100, 25] and photo["over_guessing"] == pytest.approx(2 * every["over_guessing"], abs=2e-4)
    hits = np.random.default_rng(1).binomial(400, 0.5 + every["over_guessing"], 20_000) / 400
    assert abs(np.mean(hits - 1.96 * np.sqrt(hits * (1 - hits) / 400) > 0.5) - 0.8) < 0.04


def test_orders_of_one_customer_count_for_less():
    r = np.random.default_rng(2)
    n, whose = 6000, np.repeat(np.arange(3000), 2)
    odds, own = r.normal(size=n), r.normal(size=3000)[whose]
    ours = odds + r.normal(size=n)
    pool = power.Orders([str(i) for i in range(n)], whose, models.sigmoid(odds), {})
    apart, together = odds + r.normal(size=n), odds + own
    assert abs(power.alike(pool, apart, ours)) < 0.05
    counts = [power.resamples(who, 400, 1, whole=False) for who in (whose, np.arange(n))]
    by_customer, by_order = (power.errors(pool, together, ours, c, power.centred(pool.odds, c)) for c in counts)
    assert (by_customer / by_order) ** 2 == pytest.approx(1 + power.alike(pool, together, ours), abs=0.2)
    assert power.clustered(1000, 0.1) == {"1": 1000, "2": 1100, "3": 1200, "4": 1300}
