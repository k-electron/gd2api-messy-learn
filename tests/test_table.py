"""The columns of the trained models agree with the as-of functions, and the future changes none of them."""

import copy
import re
import math

import numpy as np
import pytest

pytest.importorskip("pandas")

from random_store import OPEN, random_tables

from gd2.schema import ROOT
from gd2.shop import listing, table, view
from gd2.shop import store as st

MINI = ROOT / "tests" / "fixtures" / "ministore"


@pytest.fixture(scope="module")
def tables():
    return random_tables(60, seed=4)[0]


@pytest.fixture(scope="module")
def world(tables):
    store = st.make_store(tables)
    return store, table.build(store)


def orders(store, t, step):
    """(row, order in the form of a test order), for some past lines and all test orders."""
    rows = [*range(0, len(t.keys) - len(store.checkouts), step), *t.test]
    return [(i, store.checkouts.get(t.keys[i]) or st.past_checkout(store, tuple(t.keys[i].split("/")))) for i in rows]


@pytest.mark.parametrize("which", ["mini", "random"])
def test_agrees_with_the_figures_that_google_sees(which, world):
    store, t = world
    if which == "mini":
        store = st.load_store(MINI)
        t = table.build(store)
    rows = orders(store, t, 1 if which == "mini" else 7)
    assert len(rows) >= 20
    for i, order in rows:
        got = t.frame.iloc[i]
        mine, talks, product = view.customer_figures(store, order), view.contact_figures(store, order), view.product_figures(store, order)
        assert (got["orders"], got["items"], got["returns"]) == (mine["orders"], *mine["all"]), t.keys[i]
        assert (got["category_items"], got["subcategory_items"], got["same_product_items"]) == (mine["category"][0], mine["subcategory"][0], mine["same_product"][0])
        if mine["highest_price"] is not None:
            assert math.isclose(got["highest_price"], math.log(mine["highest_price"]), rel_tol=1e-4)
            assert abs(got["days_since_order"] - mine["days_since_last_order"]) <= 1
        assert (got["contacts"], got["messages"], got["customer_messages"], got["photos_sent"]) == (talks["contacts"], talks["messages"], talks["customer_messages"], talks["photos"])
        for name, k in (("channels", "contacts_"), ("topics", "contacts_"), ("requested_via", "via_"), ("reasons", "reason_")):
            assert {v: got[k + v] for v in talks[name]} == talks[name]
        assert {k: n for k in st.CASE_STATES if (n := got[f"contact_ended_{k}"])} == {k: n for k, n in talks["outcomes"].items() if k != "open"}
        assert (got["cases"], got["refused"], got["cases_open"]) == (talks["return_requests"], talks["refused"], talks["open"])
        record = product["product"]
        assert (got["product_units"], got["product_units_rated"], got["product_returns"]) == (record.units, *record.rated)
        if "sizes_kept" in mine:
            settled = got["same_size_returned"]
            assert settled == mine["sizes_returned"].get(order["line"]["size"], 0)
            assert got["sizes_kept"] <= sum(mine["sizes_kept"].values())  # the table waits until a line counts as kept


def test_the_future_changes_nothing(tables, world):
    """Planted after one moment: a return, a refusal, a conversation, messages, an order and a product month. Every row up to then stays."""
    store, before = world
    now = "2026-10-01T00:00:00"
    late = copy.deepcopy(tables)
    known = {(r["order_id"], r["line_id"]) for r in late["returns"]}
    open_lines = [(o, x) for o in late["orders"] for x in o["lines"] if (o["order_id"], x["line_id"]) not in known and o["ordered_at"] < now][-60:]
    for n, (o, x) in enumerate(open_lines):
        refused = n % 3 == 0
        late["returns"].append({"order_id": o["order_id"], "line_id": x["line_id"], "opened_at": "2026-10-02T08:00:00", "returned_at": None if refused else "2026-10-09",
                                "reason": "too_small", "via": "form", "outcome": "refused" if refused else "refunded"} | OPEN)  # fmt: skip
        late["conversations"].append({**late["conversations"][0], "conversation_id": f"late{n}", "customer_id": o["customer_id"], "order_id": o["order_id"], "line_id": x["line_id"], "sku": x["sku"],
                                      "started_at": now, "ended_at": now, "messages": [{"at": now, "from": "customer", "text": "late", "photos": []}]})  # fmt: skip
        late["orders"].append({**o, "order_id": f"late{n}", "ordered_at": now})
    for r in late["product_months"]:
        if r["month"] >= "2026-10":
            r |= {"units_sold": 9000, "units_returned": 9000, "reasons": {"defective": 9000}, "returned_by_month": {r["month"]: 9000}}
    after = table.build(st.make_store(late))
    rows = [i for i in range(len(before.keys)) if before.at[i] <= table.asked_at([now])[0]]
    assert len(rows) > 500 and any(before.is_test[rows])
    other = after.frame.iloc[[after.row_of[before.keys[i]] for i in rows]]
    changed = [c for c in before.frame if not np.array_equal(before.frame[c].to_numpy()[rows], other[c].to_numpy(), equal_nan=True)]
    assert not changed
    later = [i for i in range(len(before.keys)) if before.at[i] > table.asked_at([now])[0] + 40 * table.DAY]
    moved = after.frame.iloc[[after.row_of[before.keys[i]] for i in later]]
    assert not np.array_equal(before.frame["returns"].to_numpy()[later], moved["returns"].to_numpy())  # and the plants would show


def test_a_return_shows_from_the_moment_after(tables):
    store = st.make_store(tables)
    key, case = next((k, r) for k, r in store.returns.items() if r["returned_at"] and r["returned_at"] < "2026-01-01")
    customer = store.orders[key[0]]["customer_id"]
    seen = []
    for at in (case["returned_at"], case["returned_at"][:-2] + "59"):
        t = copy.deepcopy(tables)
        t["checkouts"] = [{**t["checkouts"][0], "customer_id": customer, "as_of": at}]
        built = table.build(st.make_store(t))
        seen.append(built.frame["returns"].iloc[built.test[0]])
    assert seen[1] == seen[0] + (case["returned_at"][-2:] != "59")


def lines_with(tables, **case):
    """The table when one line of a customer with a test order gets this case, and the row of that order."""
    t = copy.deepcopy(tables)
    known = {(r["order_id"], r["line_id"]) for r in t["returns"]}
    c = t["checkouts"][0]
    o, x = next((o, x) for o in t["orders"] for x in o["lines"] if o["customer_id"] == c["customer_id"] and (o["order_id"], x["line_id"]) not in known and o["ordered_at"] < "2026-07-01")
    c["as_of"] = "2026-09-20T12:00:00"
    t["returns"].append({"order_id": o["order_id"], "line_id": x["line_id"], "opened_at": "2026-08-10T10:00:00", "reason": "changed_mind", "via": "form"} | OPEN | case)
    store = object.__new__(st.Store)  # past the checks: this is about the table
    built = st.make_store(t | {"returns": t["returns"][:-1]})
    for name in ("products", "customers", "orders", "conversations", "agents", "checkouts", "past", "product_months", "photo_dir"):
        object.__setattr__(store, name, getattr(built, name))
    object.__setattr__(store, "returns", built.returns | {(o["order_id"], x["line_id"]): t["returns"][-1]})
    made = table.build(store)
    return made, made.row_of[c["checkout_id"]], made.row_of[f"{o['order_id']}/{x['line_id']}"]


def test_approved_and_never_sent(tables):
    """Open like any other until it lapses, then a state of its own, and never a return."""
    waiting, row, _ = lines_with(tables, returned_at="2026-10-15T09:00:00", outcome="refunded")
    unknown, same, _ = lines_with(tables, returned_at=None, outcome="not_sent", closed_at="2026-09-21T10:00:00")
    lapsed, _, line = lines_with(tables, returned_at=None, outcome="not_sent", closed_at="2026-09-09T10:00:00")
    assert row == same and waiting.frame.iloc[row].equals(unknown.frame.iloc[row])  # no hint before it lapses
    before, after = unknown.frame.iloc[row], lapsed.frame.iloc[row]
    assert (after["not_sent"] - before["not_sent"], after["unhappy"] - before["unhappy"], after["cases_open"] - before["cases_open"]) == (1, 1, -1)
    assert after["days_since_not_sent"] == pytest.approx(11.08, abs=0.01)
    assert (after["cases"], after["returns"], after["refused"], after["product_returns"], after["product_rate"]) == tuple(before[["cases", "returns", "refused", "product_returns", "product_rate"]])
    rows, back = lapsed.settled()
    assert not back[list(rows).index(line)]


def test_refused_requests_count_but_not_as_returns(tables):
    waiting, row, _ = lines_with(tables, returned_at="2026-10-15T09:00:00", outcome="refunded")
    refused, _, line = lines_with(tables, returned_at=None, outcome="refused")
    before, after = waiting.frame.iloc[row], refused.frame.iloc[row]
    assert [after[c] - before[c] for c in ("refused", "refused_reason_changed_mind", "unhappy", "cases_open", "returns", "not_sent")] == [1, 1, 1, -1, 0, 0]
    assert after["unhappy_rate"] > before["unhappy_rate"] and after["refused_share"] == after["refused"] / after["cases"]
    assert after["days_since_refused"] == pytest.approx(41.08, abs=0.01)
    rows, back = refused.settled()
    assert not back[list(rows).index(line)]


def test_settled_lines_are_known_and_before_the_test_period(world):
    _, t = world
    rows, back = t.settled()
    assert (t.at[rows] <= t.cutoff - table.SETTLED * table.DAY).all() and not t.is_test[rows].any()
    assert t.cutoff == t.at[t.test].min() and 0 < back.mean() < 0.5


def test_same_store_same_table_and_no_words(tables, world):
    _, t = world
    muted = copy.deepcopy(tables)
    for c in muted["conversations"]:
        for m in c["messages"]:
            m["text"] = "x"
    assert table.build(st.make_store(muted)).frame.equals(t.frame)
    assert t.frame.shape[1] > 300 and set(table.KINDS) <= set(t.frame)
    assert not np.isinf(t.frame.to_numpy()).any()


def test_listing_columns():
    products = [{"title": "Skillet, 12 in", "attributes": {"material": "aluminum"}, "details": ["Not for induction", "Weighs 5.2 lb", "Between 20 and 1,350 minutes"]},
                {"title": "Candle", "attributes": {"material": "wax", "sizes": ["S"]}, "details": ["80% cotton"]}, {"title": "Rug", "attributes": {}, "details": ["Works on induction"]}]  # fmt: skip
    amounts, fields, terms = listing.amounts(products), listing.fields(products), listing.terms(products)
    assert (amounts["lb"][0], amounts["minutes"][0], amounts["% cotton"][1]) == (5.2, 1350, 80) and np.isnan(amounts["lb"][1])
    assert fields["material: wax"].tolist() == [0, 1, 0] and fields["sizes: s"].tolist() == [0, 1, 0]
    assert [1, 0, 0] in [v.tolist() for v in terms.values()] and len({tuple(v) for v in terms.values()}) == len(terms)
    assert listing.places(products).shape == (3, listing.CLOSE)


def test_no_word_of_a_listing_was_chosen_by_hand(monkeypatch):
    """Patterns by an author who had seen the hidden list were here once (docs/models.md). Now a listing in a made-up language gives the same columns."""
    from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

    assert not {"FLAGS", "NUMBERS", "facts"} & set(vars(listing))
    odd = lambda text: re.sub(r"[A-Za-z]+", lambda m: m[0] if m[0].lower() in ENGLISH_STOP_WORDS else "zq" + m[0], text)  # noqa: E731
    products = list(st.load_store(MINI).products.values())
    columns = lambda made: sorted(tuple(np.nan_to_num(v, nan=-1)) for v in made.values())  # noqa: E731
    make = lambda: (columns(listing.terms(products, 10**6)), columns(listing.amounts(products, 10**6)))  # noqa: E731
    plain, original = make(), listing.words
    monkeypatch.setattr(listing, "words", lambda p: odd(original(p)))
    assert "zq" in listing.words(products[0]) and make() == plain
