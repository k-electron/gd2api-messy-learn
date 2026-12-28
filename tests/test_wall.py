"""The wall between what the simulation knows and what Google and the trained models are shown.

Runs on the small store, and on the generated one when it exists.
"""

import ast
import gc
import json
import random
import re
import shutil
import subprocess
import sys
from functools import cache

import pytest

from gd2.client import cache_key
from gd2.schema import ROOT
from gd2.shop import live, types, view
from gd2.shop import store as st

MINI = ROOT / "tests" / "fixtures" / "ministore"
REAL = pytest.mark.skipif(not (any(st.STORE_DIR.glob("conversations.jsonl*")) and any(st.STORE_DIR.glob("photos/*.jpg"))),
                          reason="data/store has not been generated with its photos")  # fmt: skip
OPEN_SIDE = {"store", "view", "live"}


# One process runs all tests on the generated store, because loading it takes longer than most of them.
@pytest.fixture(scope="module", params=["mini", pytest.param("real", marks=[REAL, pytest.mark.xdist_group("real")])])
def world(request):
    """(store, orders to look at: test and past, drawn at random)"""
    gc.disable()  # it would walk through millions of rows again and again
    store = st.load_store(MINI if request.param == "mini" else st.STORE_DIR)
    yield store, some(live.checkout_orders(store), 400) + some(live.past_orders(store), 150)
    gc.enable()


@pytest.fixture(scope="module")
def items(world):
    store, orders = world
    return [view.build(store, c, k) for c in orders for k in view.conditions_of(store, c)]


def some(rows, n):
    """The same ones in every run."""
    return random.Random(20261228).sample(rows, min(n, len(rows)))


def spoken(item):
    """Everything Google gets, except the pixels."""
    return json.dumps([item.input, item.questions], ensure_ascii=False)


# --- only the store is needed ----------------------------------------------------------------------

SEALED = """
import sys
from pathlib import Path

class Blocker:
    def find_spec(self, name, path=None, target=None):
        if name.startswith("gd2.shop.") and name.split(".")[2] not in {"store", "view", "live"}:
            raise ImportError("wall: " + name)

def no_peeking(event, args):
    if event in ("open", "os.listdir", "os.scandir") and {"hidden", "source"} & set(Path(str(args[0])).parts):
        raise PermissionError("wall: " + str(args[0]))

sys.meta_path.insert(0, Blocker())
sys.addaudithook(no_peeking)
from gd2.client import cache_key
from gd2.shop import live, store
s = store.load_store(Path(sys.argv[1]))
for past in (False, True):
    for item in live.requests(s, past=past):
        print(item.id, cache_key(item.request("m")))
"""


def test_builds_from_a_lone_store_directory(tmp_path):
    shutil.copytree(MINI, tmp_path / "store")
    done = subprocess.run([sys.executable, "-c", SEALED, str(tmp_path / "store")], cwd=ROOT, capture_output=True, text=True)
    assert done.returncode == 0, done.stderr
    here = st.load_store(MINI)
    want = [f"{i.id} {cache_key(i.request('m'))}" for past in (False, True) for i in live.requests(here, past=past)]
    assert done.stdout.splitlines() == want and len(want) == 13


ASKING = """
import sys
from pathlib import Path

def no_peeking(event, args):
    if event in ("open", "os.listdir", "os.scandir") and {"hidden", "source"} & set(Path(str(args[0])).parts):
        raise PermissionError("wall: " + str(args[0]))

sys.addaudithook(no_peeking)
from gd2 import cli, run
run.RUNS_DIR = cli.RUNS_DIR = Path(sys.argv[1])
cli.main(sys.argv[2:])
print("LOADED", *sorted(m for m in sys.modules if m.startswith("gd2") or m in ("numpy", "lightgbm")))
"""


@pytest.mark.parametrize("command", ["plan", "show k30517", "run --mock", "run --mock --past", "status", "quota"])
def test_commands_that_ask_never_load_the_scoring(tmp_path, command):
    store = [] if command in ("status", "quota") else ["--store", str(MINI)]
    done = subprocess.run([sys.executable, "-c", ASKING, str(tmp_path), *command.split(), *store], cwd=ROOT, capture_output=True, text=True)
    assert done.returncode == 0, done.stderr
    loaded = done.stdout.splitlines()[-1].split()
    assert loaded[0] == "LOADED" and "gd2.shop.view" in loaded
    asking = {"cli", "client", "quota", "run", "schema", "mock", "shop", "shop.store", "shop.view", "shop.live"}
    assert {m.removeprefix("gd2.") for m in loaded[1:]} - {"gd2"} <= asking


@pytest.mark.parametrize("path", ["shop/store.py", "shop/view.py", "shop/live.py", "client.py", "run.py", "schema.py", "quota.py", "cli.py"])
def test_no_module_on_this_side_imports_the_other(path):
    code = (ROOT / "gd2" / path).read_text(encoding="utf-8")
    for node in ast.walk(ast.parse(code)):
        if isinstance(node, ast.ImportFrom):
            names = [f"{'.' * node.level}{node.module or ''}.{a.name}" for a in node.names]
        elif isinstance(node, ast.Import):
            names = [a.name for a in node.names]
        else:
            continue
        for name in names:
            assert "scoring" not in name.split(".") and "metrics" not in name.split("."), f"{path} imports {name}"
            parts = [p for p in name.split(".") if p]
            if "shop" in parts:
                parts = parts[parts.index("shop") + 1 :]
            elif not (path.startswith("shop/") and name.startswith(".") and not name.startswith("..")):
                continue
            assert not parts or parts[0] in OPEN_SIDE | {"STORE_DIR"}, f"{path} imports {name}"
    strings = [n.value for n in ast.walk(ast.parse(code)) if isinstance(n, ast.Constant) and isinstance(n.value, str)]
    assert not any(re.fullmatch(r".*\b(hidden|source)/?", s) for s in strings if len(s) < 60)


# --- nothing hidden is said -------------------------------------------------------------------------


def hidden_words():
    kinds = re.findall(r"^\| `(\w+)` \|.*?\| (?:`(\w+)`|-) \| [^|]* \|$", (ROOT / "docs" / "circumstances.md").read_text(encoding="utf-8"), re.M)
    assert len(kinds) == 44
    words = {w for pair in kinds for w in pair if w}
    words |= {*types.CUSTOMER_ACTS, *types.AGENT_ACTS, *types.CAUSES, *types.VOICES, "p_return", "person_id", "twin_id", "near_miss", "told_how"}
    return {w for w in words if "_" in w} - set(st.RETURN_REASONS) - set(st.CASE_STATES)  # words without _ are ordinary English


def test_no_hidden_word_in_any_request(items):
    words = re.compile(rf"\b({'|'.join(sorted(hidden_words()))})\b")
    for item in items:
        assert not words.search(spoken(item)), item.id


CODES = {*st.RETURN_REASONS, *st.RETURN_OUTCOMES, *st.CASE_STATES, *st.TOPIC_CODES}


def test_every_code_outside_quotes_is_one_of_the_shops(items):
    """A new field or value of the simulation would show up here as an unknown code."""
    for item in items:
        text = view.readable(item)
        own = re.sub(r"(?m)^.*?(?<![\w`])>( .*)?$|<<.*?>>", "", text)
        codes = set(re.findall(r"\b[a-z]+(?:_[a-z]+)+\b", own))
        assert codes <= CODES | {"return_risk", "true_description", "false_description"}, item.id


def test_names_of_items_and_photos_are_not_sent(items):
    from gd2.client import _with_photos

    for item in items:
        sent = json.dumps(_with_photos({"input": item.input, "questions": item.questions}))
        assert item.meta["of"] not in sent or item.meta["set"] == "past"
        for block in item.input if isinstance(item.input, list) else []:
            if block["type"] == "image":
                assert block["path"].rsplit("/", 1)[-1] not in sent


# --- nothing later than the order -------------------------------------------------------------------

LATE = "2027-01-02T10:00:00"
MARK = "planted"


@cache
def rows_by_product(store):
    out = {sku: [] for sku in store.products}
    for m in store.product_months:
        out[m["sku"]].append(m)
    return out


def tables_of(store, checkouts):
    """The rows of these customers, with the products that a request about these orders can touch. No test orders:
    the order asked about is handed to `build`, so it need not be in the store."""
    customers = sorted({c["customer_id"] for c in checkouts})
    categories = {store.product(c["line"]["sku"])["category"] for c in checkouts}
    skus = {p["sku"] for p in store.products.values() if p["category"] in categories}
    skus |= {s.product["sku"] for c in customers for s in store.sales[c]} | {store.base_sku(t["sku"]) for c in customers for t in store.talks[c]}
    skus |= {p["sku"] for sku in skus for p in view.earlier_versions(store, store.products[sku])}
    orders = {s.order["order_id"]: s.order for c in customers for s in store.sales[c]}
    return {
        "products": [p for p in store.products.values() if p["sku"] in skus],
        "product_months": [m for sku in sorted(skus) for m in rows_by_product(store)[sku]], "customers": [store.customers[c] for c in customers],
        "orders": sorted(orders.values(), key=lambda o: o["ordered_at"]), "returns": [s.case for c in customers for s in store.sales[c] if s.case],
        "conversations": sorted((t for c in customers for t in store.talks[c]), key=lambda t: t["started_at"]), "agents": list(store.agents.values()),
        "checkouts": [], "past": [],
    }  # fmt: skip


@pytest.fixture(scope="module")
def cohorts(world):
    """[(moment, tables, orders, a store of these tables, its requests)]: at the moment of a test or past order, that order and others of its category as if placed just then."""
    store, orders = world
    tests, past = ([c for c in orders if (c["checkout_id"] in store.checkouts) == wanted] for wanted in (True, False))
    out = []
    for c in tests[:4] + past[:4]:
        category, as_of = store.product(c["line"]["sku"])["category"], c["as_of"]
        others = [x for x in orders if x["customer_id"] != c["customer_id"] and (p := store.product(x["line"]["sku"]))["category"] == category
                  and st.before(p["listed_on"], as_of) and store.customers[x["customer_id"]]["account_opened"] < as_of[:10]]  # fmt: skip
        asked = [c, *({x["customer_id"]: x | {"as_of": as_of} for x in others[:40]}.values())]
        t = tables_of(store, asked)
        base = make(t, store)
        out.append((as_of, t, asked, base, requests(base, asked)))
    return out


def requests(store, orders):
    return [spoken(view.build(store, c, k)) for c in orders for k in view.conditions_of(store, c)]


def make(tables, store):
    photos = {f"{p}.jpg" for c in tables["conversations"] for m in c["messages"] for p in m["photos"]}
    return st.make_store(tables, photos, store.photo_dir)


def month_after(as_of, n):
    return st.month_name(st.month_number(as_of) + n)


def without_future(t, as_of, sku):
    known = lambda at: st.before(at, as_of)  # noqa: E731
    out = dict(t)
    out["orders"] = [o for o in t["orders"] if known(o["ordered_at"])]
    ids = {o["order_id"] for o in out["orders"]}
    out["returns"] = [r for r in t["returns"] if r["order_id"] in ids and known(r["opened_at"])]
    out["conversations"] = [c | {"messages": [m for m in c["messages"] if known(m["at"])]} for c in t["conversations"] if known(c["started_at"])]
    out["conversations"] = [c for c in out["conversations"] if c["messages"]]
    out["product_months"] = []
    for m in t["product_months"]:
        if m["month"] < as_of[:7]:
            by = {k: n for k, n in m["returned_by_month"].items() if k < as_of[:7]}
            reasons = m["reasons"] if by == m["returned_by_month"] else {"no_reason_given": sum(by.values())}
            out["product_months"].append(m | {"returned_by_month": by, "units_returned": sum(by.values()), "reasons": reasons})
    out["past"] = [p for p in t["past"] if p["order_id"] in ids]
    return out


def with_other_future(t, as_of, sku):
    """Everything that is still undecided at `as_of` ends differently, and much else happens."""
    t = without_future(t, as_of, sku)
    still_open = {c["conversation_id"] for c in t["conversations"] if not st.before(c["ended_at"], as_of)}
    undecided = {(c["order_id"], c["line_id"]) for c in t["conversations"] if c["conversation_id"] in still_open}
    agent = t["agents"][0]["agent_id"]
    shout = lambda who, i: {"at": LATE, "from": who, "text": f"{MARK} text", "photos": [f"{i}{who}"]}  # noqa: E731
    t["conversations"] = [
        c if c["conversation_id"] not in still_open
        else c | {"messages": [*c["messages"], {"at": as_of, "from": "agent", "text": MARK, "photos": []}], "ended_at": LATE, "outcome": "escalated"}
        for c in t["conversations"]
    ]  # fmt: skip
    returns = []
    for r in t["returns"]:
        if r["outcome"] == "refused" or st.before(r["returned_at"] or r["closed_at"], as_of):
            returns.append(r)
        else:
            returns.append(r | {"returned_at": LATE, "outcome": "store_credit", "closed_at": None} | ({"reason": "arrived_late"} if (r["order_id"], r["line_id"]) in undecided else {}))
    done = {(r["order_id"], r["line_id"]) for r in returns}
    returns += [{"order_id": o["order_id"], "line_id": x["line_id"], "opened_at": as_of, "returned_at": LATE, "reason": "defective", "via": "form",
                 "outcome": "refunded", "closed_at": None} for o in t["orders"] for x in o["lines"] if (o["order_id"], x["line_id"]) not in done]  # fmt: skip
    line = {"line_id": "f1", "sku": sku, "size": None, "qty": 9, "unit_price": 999.0, "discount_pct": 0}
    new = {f"{MARK}{c['customer_id']}": c["customer_id"] for c in t["customers"]}
    t["orders"] = [*t["orders"], *({"order_id": i, "customer_id": c, "ordered_at": as_of, "gift_option": True, "ship_to": "other", "lines": [line]} for i, c in new.items())]
    t["returns"] = [*returns, *({"order_id": i, "line_id": "f1", "opened_at": as_of, "returned_at": LATE, "reason": "defective", "via": "chat", "outcome": "refunded", "closed_at": None} for i in new)]
    t["conversations"] += [{"conversation_id": i, "customer_id": c, "agent_id": agent, "channel": "chat", "topic_code": "advice",
                               "started_at": as_of, "ended_at": LATE, "order_id": None, "line_id": None, "sku": sku, "outcome": "closed",
                               "messages": [shout("customer", i), shout("agent", i)]} for i, c in new.items()]  # fmt: skip
    for i, m in enumerate(t["product_months"]):  # everything that can still come back does
        late = [k for k in (st.month_name(st.month_number(m["month"]) + n) for n in range(3)) if k >= as_of[:7]]
        if late:
            by = m["returned_by_month"] | {late[0]: m["units_sold"] - m["units_returned"]}
            t["product_months"][i] = m | {"returned_by_month": by, "units_returned": m["units_sold"], "reasons": {"defective": m["units_sold"]}}
    t["product_months"] += [{"sku": p["sku"], "month": month_after(as_of, n), "units_sold": 500, "units_returned": 400, "reasons": {"defective": 400},
                             "returned_by_month": {month_after(as_of, n): 400}} for p in t["products"] for n in range(2)]  # fmt: skip
    return t


@pytest.mark.parametrize("change", [without_future, with_other_future])
def test_the_future_changes_no_request(world, cohorts, change):
    store, _ = world
    for as_of, t, orders, base, want in cohorts:
        changed = make(change(t, as_of, store.base_sku(orders[0]["line"]["sku"])), store)
        assert requests(changed, orders) == want, as_of
        assert not any(MARK in w for w in want)
        assert [view.contact_figures(changed, c) for c in orders] == [view.contact_figures(base, c) for c in orders]


def test_a_small_store_gives_the_same_requests(world, cohorts):
    """The tests around this one use stores of a few customers. All others are in the product figures only."""
    store, _ = world
    for _, _, orders, small, _ in cohorts:
        own = lambda s, c: [view.customer_figures(s, c), view.contact_figures(s, c)]  # noqa: E731
        assert [own(small, c) for c in orders] == [own(store, c) for c in orders]


def test_nothing_tells_early_that_an_approved_item_will_never_be_sent(world, cohorts):
    """Two shops that differ only in this: in one every parcel arrives at a late moment, in the other every request lapses then."""
    store, _ = world
    looked = told = 0
    for _, t, orders, *_ in cohorts[2:6:2]:  # one of a test order, one of a past order
        sent = [r if r["outcome"] == "refused" else r | {"returned_at": LATE, "outcome": "refunded", "closed_at": None} for r in t["returns"]]
        unsent = [r if r["outcome"] == "refused" else r | {"returned_at": None, "outcome": "not_sent", "closed_at": LATE} for r in t["returns"]]
        a, b = make(t | {"returns": sent}, store), make(t | {"returns": unsent}, store)
        for c in orders:
            cases = {(r["order_id"], r["line_id"]) for r in t["returns"] if r["outcome"] != "refused"}
            moments = [m["at"] for x in a.talks[c["customer_id"]] if (x["order_id"], x["line_id"]) in cases for m in x["messages"]][-3:]
            for as_of in (*moments, c["as_of"], LATE):
                asked = c | {"as_of": as_of}
                if st.before(store.product(c["line"]["sku"])["listed_on"], as_of):
                    looked += 1
                    assert requests(a, [asked]) == requests(b, [asked]), (c["checkout_id"], as_of)
                    assert view.contact_figures(a, asked) == view.contact_figures(b, asked)
            after = c | {"as_of": "2027-01-03T10:00:00"}
            told += view.contact_figures(a, after) != view.contact_figures(b, after)
    assert looked > 5 and told  # and afterwards it is told


def test_no_conversation_tells_that_an_item_will_come(world):
    """One that ends before the item is back says "approved", whatever was promised. "refunded" would tell it from one never sent."""
    store, _ = world
    for c in store.conversations.values():
        case = store.returns.get((c["order_id"], c["line_id"]))
        if case and case["outcome"] != "refused" and st.before(c["ended_at"], case["returned_at"] or case["closed_at"]):
            assert c["outcome"] not in ("refunded", "replaced"), c["conversation_id"]


def test_the_end_of_a_product_is_never_told(world, cohorts):
    store, _ = world
    for _, t, orders, _, want in cohorts:
        ended = t | {"products": [p | {"discontinued_on": LATE[:10]} for p in t["products"]]}
        assert requests(make(ended, store), orders) == want


def test_no_date_in_a_request_is_later_than_the_order(items):
    """Quoted text may name any date; everything else may not."""
    for item in items:
        text = view.readable(item).split("\n--- ")[0]
        today = re.match(r"# Today\n(\S+)", text)[1]
        own = re.sub(r"(?m)>( .*)?$", "", text)
        assert max(re.findall(r"\b20\d\d-\d\d-\d\d\b", own)) <= today, item.id


def test_the_own_order_of_a_past_line_is_not_shown(world):
    store, orders = world
    for c in orders:
        if c["checkout_id"] not in store.checkouts:
            assert c["checkout_id"].split("/")[0] not in view.readable(view.build(store, c, "messy"))
