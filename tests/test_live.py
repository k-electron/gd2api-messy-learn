"""Which requests a run sends, in what order, and the command line. Nothing here is sent."""

import json
import random
import re
import time
from collections import Counter

import pytest

from gd2 import cli
from gd2 import run as run_module
from gd2.quota import Quota, day_start
from gd2.run import load_run, sent_lately
from gd2.schema import ROOT, Result
from gd2.shop import live, view
from gd2.shop import store as st

MINI = ROOT / "tests" / "fixtures" / "ministore"


@pytest.fixture(scope="module")
def store():
    return st.load_store(MINI)


@pytest.fixture(scope="module")
def crowd(store):
    """300 test orders, 100 of them in pairs of the same product, price and day."""
    rng = random.Random(4)
    template, orders = store.checkouts["k30517"], []
    skus = list(store.products)
    for n in range(250):
        line = template["line"] | {"sku": rng.choice(skus), "unit_price": 10.0 + n}
        day = f"2026-{rng.randint(9, 12):02}-{rng.randint(1, 28):02}"
        for twin in range(2 if n < 50 else 1):
            orders.append(template | {"checkout_id": f"k{n}{'ab'[twin]}", "as_of": f"{day}T{rng.randint(10, 20)}:00:00", "line": line})
    rng.shuffle(orders)
    return st.Store(store.products, store.customers, store.orders, store.returns, store.conversations, store.agents,
                    {c["checkout_id"]: c for c in orders}, store.past, store.product_months, store.photo_dir)  # fmt: skip


def test_all_conditions_of_an_order_together_and_twins_side_by_side(crowd):
    ids = [c["checkout_id"] for c in live.checkout_orders(crowd)]
    for n in range(50):
        assert abs(ids.index(f"k{n}a") - ids.index(f"k{n}b")) == 1
    asked = [i.meta["of"] for i in live.requests(crowd)]
    assert [k for k, prev in zip(asked, [None, *asked]) if k != prev] == ids


def test_any_first_part_is_a_fair_sample(crowd):
    ids = [c["checkout_id"] for c in live.checkout_orders(crowd)]
    paired = sum(int(k[1:-1]) < 50 for k in ids[:150])
    assert 30 <= paired <= 70  # 50 expected
    assert ids != sorted(ids) and [c["checkout_id"] for c in live.checkout_orders(crowd)] == ids


def test_order_does_not_depend_on_the_other_orders(crowd):
    ids = [c["checkout_id"] for c in live.checkout_orders(crowd)]
    fewer = {k: c for k, c in crowd.checkouts.items() if int(k[1:-1]) % 3}
    part = st.Store(*(getattr(crowd, f) if f != "checkouts" else fewer for f in st.Store.__dataclass_fields__))
    assert [c["checkout_id"] for c in live.checkout_orders(part)] == [k for k in ids if k in fewer]


def test_limit_and_conditions(store):
    every = live.requests(store)
    assert Counter(i.meta["condition"] for i in every) == {"tables": 4, "messy": 4, "no_photos": 1}
    assert len({i.meta["of"] for i in live.requests(store, limit=2)}) == 2
    assert [i.id for i in live.requests(store, limit=2)] == [i.id for i in every][: len(live.requests(store, limit=2))]
    assert {i.suite for i in live.requests(store, conditions=["messy"])} == {"messy"}
    past = live.requests(store, past=True)
    assert sorted(i.meta["of"] for i in past) == ["o420939/l1", "o420939/l2", "o433378/l1", "o448801/l1"]
    assert {i.meta["set"] for i in past} == {"past"}
    assert Counter(i.meta["condition"] for i in live.requests(store, past=True, conditions=view.CONDITIONS)) == {"messy": 4, "tables": 4}
    with pytest.raises(SystemExit):
        live.requests(store, conditions=["full"])


def test_what_the_review_took_out_is_never_asked(store, monkeypatch):
    monkeypatch.setattr(live, "LEFT_OUT", {"k30517", "o433378/l1"})
    asked = {c["checkout_id"] for past in (False, True) for c, _ in live.requests(store, past=past).asked}
    assert asked == {*store.checkouts, *("/".join(key) for key in store.past)} - live.LEFT_OUT and len(asked) == 6
    assert sum(row["requests"] for row in live.plan(live.requests(store)).values()) == len(live.requests(store))


def test_a_share_of_tables_is_drawn_by_pairs(crowd):
    asked = live.requests(crowd, tables_share=0.3).asked
    drawn, all_ = {c["checkout_id"] for c, k in asked if k == "tables"}, {c["checkout_id"] for c, _ in asked}
    assert len(all_) == 300 and 60 < len(drawn) < 120
    assert all((f"k{n}a" in drawn) == (f"k{n}b" in drawn) for n in range(50))
    assert drawn < {c["checkout_id"] for c, k in live.requests(crowd, tables_share=0.5).asked if k == "tables"}  # it can grow


def test_everything_is_mixed(crowd):
    """Past orders spread over the whole run, the conditions of an order side by side, no condition always first."""
    parts = [live.requests(crowd), live.Requests(crowd, ((c, "messy") for c in live.past_orders(crowd)))]
    order = live.mixed(parts)
    assert sorted(order) == [(p, n) for p in (0, 1) for n in range(len(parts[p]))] and order == live.mixed(parts)
    asked = [parts[p].asked[n] for p, n in order]
    names = [c["checkout_id"] for c, _ in asked]
    assert len([a for a, b in zip(names, [None, *names]) if a != b]) == len(set(names))
    first = Counter(k for (c, k), before in zip(asked, [None, *names]) if c["checkout_id"] != before and c["checkout_id"] in crowd.checkouts)
    assert min(first["tables"], first["messy"]) > 70
    at = [n / len(names) for n, name in enumerate(names) if name not in crowd.checkouts]
    assert len(at) == len(crowd.past) and min(at) < 0.5  # not all at the end


def test_expected_tokens_leave_out_the_margin(store):
    item = view.build(store, store.checkouts["k30517"], "messy")
    text = live.expected_tokens(view.build(store, store.checkouts["k30517"], "no_photos"))
    assert live.expected_tokens(item) == pytest.approx(text + 560, abs=30)


# --- command line --------------------------------------------------------------------------------


@pytest.fixture
def gd2(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(run_module, "RUNS_DIR", tmp_path / "runs")
    monkeypatch.setattr(cli, "RUNS_DIR", tmp_path / "runs")

    def gd2(*args):
        cli.main([str(a) for a in args])
        return capsys.readouterr().out

    return gd2


def test_plan_sends_nothing(gd2, monkeypatch):
    monkeypatch.setattr(cli, "Client", None)
    out = gd2("plan", "--store", MINI)
    assert re.search(r"^total +13 +1 ", out, re.M) and "past messy" in out and "days" in out
    assert "past" not in gd2("plan", "--store", MINI, "--condition", "tables")


def test_run_continue_and_status(gd2, tmp_path):
    out = gd2("run", "--mock", "--wait", "--limit", 1, "--store", MINI)
    folder, = (tmp_path / "runs").iterdir()
    assert folder.name.startswith("mock-test-") and "MOCK" in out
    meta, first = load_run(folder)
    assert meta["finished"] and meta["recipe"] == {"past": False, "conditions": None, "limit": 1, "tables_share": None, "store": str(MINI)}
    gd2("run", "--mock", "--run-dir", folder, "--limit", 4)  # knows its store, and grows
    meta, results = load_run(folder)
    assert meta["answered"] == len(results) == 9 and results.keys() > first.keys()
    assert {"text", "image"} == set(meta["input_tokens_by_modality"])
    assert results["messy:k30517"].meta["condition"] == "messy" and set(results["messy:k30517"].response["answers"]) == {"returned", "return_risk", "clash"}
    assert "9 of 9 settled" in gd2("status")
    assert b"base64" not in (folder / "results.jsonl").read_bytes() and {p.name for p in folder.iterdir()} == {"results.jsonl", "meta.json"}


def test_past_runs_have_their_own_folder(gd2, tmp_path):
    gd2("run", "--mock", "--past", "--store", MINI)
    folder, = (tmp_path / "runs").iterdir()
    assert folder.name.startswith("mock-past-") and load_run(folder)[1].keys() == {f"messy:{k}" for k in ("o420939/l1", "o420939/l2", "o433378/l1", "o448801/l1")}


def test_everything_in_one_run_after_a_pilot(gd2, tmp_path):
    runs = tmp_path / "runs"
    pilot = ("run", "--mock", "--past", "--condition", "messy", "--condition", "tables", "--limit", 2, "--name", "pilot", "--store", MINI)
    gd2(*pilot)
    assert "MOCK" in gd2("pilot", "--run-dir", runs / "mock-pilot")
    assert "Nothing left to ask" in gd2(*pilot)
    everything = ("run", "--mock", "--all", "--pilot", runs / "mock-pilot", "--store", MINI)
    gd2(*everything)
    (test, asked), (past, known) = load_run(runs / "mock-test"), load_run(runs / "mock-past")
    assert (test["answered"], test["requests_sent"], past["answered"], past["requests_sent"], past["answers_from_cache"]) == (9, 9, 4, 2, 2)
    assert test["finished"] and past["finished"] and test["recipe"]["past"] is False and past["recipe"]["past"] is True
    paid = [r for r in load_run(runs / "mock-pilot")[1].values() if r.meta["condition"] == "messy"]
    assert len(paid) == 2 and all(known[r.item_id].response == r.response and known[r.item_id].cached for r in paid)
    before = (runs / "mock-test" / "results.jsonl").read_bytes()
    assert "Nothing left to ask" in gd2(*everything) and (runs / "mock-test" / "results.jsonl").read_bytes() == before


def test_the_ledger_is_made_again_from_the_runs(gd2, tmp_path, monkeypatch):
    now = time.time()
    folder = tmp_path / "runs" / "live-x"
    folder.mkdir(parents=True)
    rows = [Result(f"i{n}", "messy", "m", {"usage": {"total_input_tokens": 100 + n}}, ts=now - n, cached=n == 5) for n in range(6)]
    (folder / "results.jsonl").write_text("".join(json.dumps(r.__dict__) + "\n" for r in rows))
    quota = Quota(tmp_path / "q", clock=lambda: now)
    quota.settle(quota.reserve(7), 7)
    sent = sent_lately(tmp_path / "runs")
    assert len(sent) == 5
    new = quota.recall(sent)
    assert quota.usage()["day"]["requests"] == max(1, sum(ts >= day_start(now) for ts, _ in sent)) == new + 1
    assert quota.recall(sent) == 0


def test_show(gd2):
    assert "Copper-Core" in gd2("show", "k30517", "--store", MINI)
    assert "[photo attached]" in gd2("show", "k30517", "--condition", "no_photos", "--store", MINI)
    assert '"set": "past"' in gd2("show", "o433378/l1", "--store", MINI)


@pytest.mark.parametrize("args, why", [
    (["show", "k0", "--store", MINI], "no test order"),
    (["show", "k51940", "--condition", "no_photos", "--store", MINI], "no photo"),
    (["run", "--mock", "--run-dir", "/nowhere", "--store", MINI], "not a run that can be continued"),
    (["run", "--mock", "--all", "--past", "--store", MINI], "--all is about all orders"),
    (["run", "--mock", "--pilot", "x", "--store", MINI], "goes with --all"),
])  # fmt: skip
def test_unclear_commands_are_refused(gd2, args, why):
    with pytest.raises(SystemExit, match=why):
        gd2(*args)
