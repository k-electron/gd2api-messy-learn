"""Loading is strict, and the as-of functions never look ahead."""

import gzip
import json
import shutil

import pytest

from gd2.schema import ROOT
from gd2.shop import store as st
from gd2.shop import types

MINI = ROOT / "tests" / "fixtures" / "ministore"
PAN, BOOT, BOOT2 = "HOME-COOK-TERR-3101", "CLTH-SHOE-STRY-4101", "CLTH-SHOE-STRY-4102"
PHOTOS = {"ph51902.jpg", "ph51977.jpg"}


def read_tables():
    return {name: [json.loads(line) for line in (MINI / f"{name}.jsonl").read_text(encoding="utf-8").splitlines()] for name in st.FIELDS}


@pytest.fixture
def tables():
    return read_tables()


@pytest.fixture(scope="module")
def store():
    return st.load_store(MINI)


def test_code_lists_are_those_of_the_contract():
    """store.py may not import types.py, which also describes the hidden side."""
    assert (st.CHANNELS, st.RETURN_REASONS, st.CASE_STATES) == (types.CHANNELS, types.REASON_CODES, types.CASE_STATES)


def test_fixture_loads_with_everything_in_order(store):
    assert (len(store.products), len(store.customers), len(store.conversations)) == (10, 6, 10)
    assert {c["channel"] for c in store.conversations.values()} == set(st.CHANNELS)
    assert {c["topic_code"] for c in store.conversations.values()} == set(st.TOPIC_CODES)
    moments = [o["ordered_at"] for o in store.orders.values()]
    assert moments == sorted(moments)
    st.check_photos(store)


def test_gzipped_and_plain_files_give_the_same(tmp_path, store):
    shutil.copytree(MINI, tmp_path / "s")
    for name in ("orders", "conversations"):
        path = tmp_path / "s" / f"{name}.jsonl"
        (tmp_path / "s" / f"{name}.jsonl.gz").write_bytes(gzip.compress(path.read_bytes()))
        with pytest.raises(ValueError, match="needs either"):
            st.load_store(tmp_path / "s")
        path.unlink()
    assert st.load_store(tmp_path / "s").conversations == store.conversations


def test_unknown_and_missing_files_are_errors(tmp_path):
    shutil.copytree(MINI, tmp_path / "s")
    (tmp_path / "s" / "truth.jsonl").write_text("")
    with pytest.raises(ValueError, match="unknown files.*truth"):
        st.load_store(tmp_path / "s")
    (tmp_path / "s" / "truth.jsonl").unlink()
    (tmp_path / "s" / "photos" / "ph51902.jpg").unlink()
    with pytest.raises(ValueError, match="ph51902"):
        st.load_store(tmp_path / "s")
    with pytest.raises(ValueError, match="without photos"):
        st.load_store(tmp_path / "s", photos=False).photo("ph51902")


def test_a_text_may_hold_odd_line_ends(tmp_path, tables):
    shutil.copytree(MINI, tmp_path / "s")
    tables["conversations"][0]["messages"][0]["text"] = "one\u2028two\x85three"
    rows = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in tables["conversations"])
    (tmp_path / "s" / "conversations.jsonl").write_text(rows, encoding="utf-8")
    loaded = st.load_store(tmp_path / "s").conversations
    assert loaded[tables["conversations"][0]["conversation_id"]]["messages"][0]["text"] == "one\u2028two\x85three"


def first(table, **where):
    return lambda t: next(r for r in t[table] if all(r[k] == v for k, v in where.items()))


@pytest.mark.parametrize("pick, change, message", [
    (first("customers"), {"loyalty_tier": "gold"}, "unknown fields"),  # it had no date, so it could tell the future
    (first("orders"), {"p_return": 0.3}, "unknown fields \\['p_return'\\]"),
    (first("orders"), {"customer_id": "nobody"}, "unknown customer"),
    (first("orders"), {"ship_to": "work"}, "unknown ship_to"),
    (first("orders"), {"ordered_at": "2024-13-01"}, "bad date"),
    (first("orders"), {"ordered_at": "2024-04-06T10:15:00+00:00"}, "bad date"),
    (first("orders"), {"ordered_at": "2022-01-08"}, "older than the customer"),
    (first("products", sku=PAN), {"listed_on": "2024-04-07"}, "not on sale yet"),
    (first("orders"), {"lines": []}, "no lines"),
    (lambda t: t["orders"][0]["lines"][0], {"sku": "A-B-C-1"}, "unknown product"),
    (lambda t: t["orders"][0]["lines"][0], {"qty": 0}, "impossible"),
    (lambda t: t["orders"][0]["lines"][0], {"line_id": "l2"}, "duplicate line_id"),
    (first("returns"), {"line_id": "l99"}, "no such order line"),
    (first("returns"), {"reason": "clash"}, "unknown reason"),
    (first("returns"), {"via": "fax"}, "unknown via"),
    (first("returns"), {"opened_at": "2020-01-01"}, "before its order"),
    (first("returns"), {"returned_at": None}, "null for cases refused"),
    (first("returns", outcome="refused"), {"returned_at": "2024-12-02"}, "null for cases refused"),
    (first("returns", outcome="not_sent"), {"returned_at": "2025-10-20"}, "null for cases refused"),
    (first("returns", outcome="not_sent"), {"closed_at": None}, "closed_at must be set"),
    (first("returns"), {"closed_at": "2025-04-01"}, "closed_at must be set"),
    (first("returns", outcome="not_sent"), {"closed_at": "2025-10-01"}, "over before it was opened"),
    (first("conversations"), {"mood": "angry"}, "unknown fields"),
    (first("conversations"), {"agent_id": "a99"}, "unknown agent"),
    (first("conversations"), {"customer_id": "c81355"}, "no order line"),
    (first("conversations"), {"sku": PAN}, "not that of its order line"),
    (first("conversations"), {"outcome": "happy"}, "unknown outcome"),
    (first("conversations"), {"order_id": None, "line_id": None}, "only advice"),
    (first("conversations"), {"ended_at": "2025-02-24T09:12:00"}, "ends before"),
    (first("conversations"), {"messages": []}, "no messages"),
    (lambda t: t["conversations"][0]["messages"][0], {"act": "vent"}, "unknown fields"),
    (lambda t: t["conversations"][0]["messages"][0], {"from": "Dana"}, "unknown from"),
    (lambda t: t["conversations"][0]["messages"][0], {"photos": ["../x"]}, "bad or repeated photo"),
    (lambda t: t["conversations"][0]["messages"][0], {"photos": []}, "in no conversation"),
    (lambda t: t["conversations"][0]["messages"][1], {"at": "2025-02-01T00:00:00"}, "out of order"),
    (first("checkouts"), {"twin_id": "k1"}, "unknown fields"),
    (first("checkouts"), {"checkout_id": "k88264"}, "duplicate"),
    (lambda t: t["checkouts"][0]["line"], {"line_id": "l1"}, "unknown fields"),
    (first("past"), {"line_id": "l7"}, "no such order line"),
    (first("past"), {"line_id": "l2"}, "listed twice"),
    (first("products"), {"tags": {}}, "unknown fields"),
    (first("products"), {"details": "Big"}, "list of texts"),
    (first("products", sku=BOOT2), {"predecessor_sku": "A-B-C-1"}, "unknown predecessor"),
    (first("products", sku=BOOT), {"predecessor_sku": BOOT2}, "loop"),
    (first("product_months"), {"units_returned": 40}, "disagree"),
    (first("product_months"), {"units_sold": 1}, "more units returned"),
    (first("product_months"), {"returned_by_month": {"2026-01": 7}}, "return window"),
    (first("product_months"), {"month": "2026-05", "returned_by_month": {"2026-05": 7}}, "listed twice"),
])  # fmt: skip
def test_loader_rejects(tables, pick, change, message):
    pick(tables).update(change)
    with pytest.raises(ValueError, match=message):
        st.make_store(tables, PHOTOS)


def test_versions_may_be_left_out(tables):
    for p in tables["products"]:
        del p["predecessor_sku"], p["discontinued_on"]
    assert st.make_store(tables, PHOTOS).products[BOOT2]["predecessor_sku"] is None


def test_variants_belong_to_their_product(tables):
    tables["orders"][0]["lines"][0]["sku"] = PAN + "-RED"
    s = st.make_store(tables, PHOTOS)
    assert s.product(PAN + "-RED")["sku"] == PAN


@pytest.mark.parametrize("event, as_of, known", [
    ("2026-10-01T09:00:00", "2026-10-01T09:00:01", True),
    ("2026-10-01T09:00:00", "2026-10-01T09:00:00", False),
    ("2026-10-01T09:00", "2026-10-01T09:00:00", False),
    ("2026-10-01T09:00:00", "2026-10-01T09:00", False),
    ("2026-10-01", "2026-10-01T23:59:59", False),  # it may have been later that day
    ("2026-10-01", "2026-10-01", False),
    ("2026-09-30", "2026-10-01", True),
    ("2026-10-01T00:00:00", "2026-10-01", False),
])  # fmt: skip
def test_before(event, as_of, known):
    assert st.before(event, as_of) is known


def case_of(store, customer_id, as_of, order_id, line_id="l1"):
    return next(s.case for s in st.known_sales(store, customer_id, as_of) if (s.order["order_id"], s.line["line_id"]) == (order_id, line_id))


def test_a_return_becomes_known_step_by_step(store):
    steps = [("2025-02-24T09:00", None), ("2025-02-24T12:00", ("open", None)), ("2025-02-26", ("open", "defective")),
             ("2025-03-03T15:00:00", ("open", "defective")), ("2025-03-04", ("returned", "defective"))]  # fmt: skip
    for as_of, want in steps:
        case = case_of(store, "c40718", as_of, "o355871")
        assert (case and (case.status, case.reason)) == want, as_of
        assert case is None or (case.returned_at is not None) == (case.status == "returned") == (case.outcome is not None)


def test_a_refusal_is_known_when_the_conversation_ends(store):
    assert case_of(store, "c26604", "2024-11-26T12:00", "o329917").status == "open"
    refused = case_of(store, "c26604", "2024-11-28", "o329917")
    assert (refused.status, refused.reason, refused.returned_at) == ("refused", "changed_mind", None)
    assert not any(s.returned for s in st.known_sales(store, "c26604", "2024-12-31"))


def test_an_approved_case_stays_open_until_it_lapses(store):
    steps = [("2025-10-09T12:15:00", None), ("2025-10-09T12:19:00", ("open", None)), ("2025-10-10", ("open", "changed_mind")),
             ("2025-11-08T12:19:00", ("open", "changed_mind")), ("2025-11-09", ("not_sent", "changed_mind"))]  # fmt: skip
    for as_of, want in steps:
        case = case_of(store, "c93172", as_of, "o390084", "l2")
        assert (case and (case.status, case.reason)) == want, as_of
        assert case is None or case.status == "not_sent" or (case.outcome, case.approved_at, case.closed_at) == (None, None, None)
    assert (case.approved_at, case.closed_at) == ("2025-10-09T12:19:00", "2025-11-08T12:19:00")
    assert [s.line["line_id"] for s in st.known_sales(store, "c93172", "2026-12-31") if s.returned] == ["l1", "l1"]


def test_open_conversations_are_cut(store):
    open_, = (t for t in st.known_talks(store, "c81355", "2026-10-03T18:05:00") if t["conversation_id"] == "v761204")
    assert (open_["outcome"], open_["ended_at"], len(open_["messages"])) == ("open", None, 2)
    assert not any(m["photos"] for m in open_["messages"])
    done = st.known_talks(store, "c81355", "2026-10-05")[-1]
    assert (done["outcome"], len(done["messages"])) == ("approved", 4)
    assert [t["conversation_id"] for t in st.known_talks(store, "c81355", "2026-10-02T17:41:00")] == ["v709561"]


def test_track_record_waits_for_returns_and_reasons(store):
    october, november = (st.track_records(store, m)[PAN] for m in ("2026-10-03", "2026-11-01"))
    # 240 units in four earlier months, 55 in August, and the pans of two customers here
    assert october.units == october.rated[0] == 240 + 55 + 2
    assert october.returned == 28 + 7 + 1  # 2 of August's 9 returns came in October
    assert october.reasons["changed_mind"] == 16 + 1  # and so its reasons are not shown yet
    assert november.returned == 28 + 9 + 1 + 2 and november.reasons["changed_mind"] == 16 + 9 + 1
    assert november.units - november.rated[0] == 30  # October's sales are too recent to rate


def test_past_checkout_leaves_out_its_own_order(store):
    c = st.past_checkout(store, ("o420939", "l1"))
    assert c["as_of"] == "2026-02-11T17:25:00" and set(c["line"]) == set(st.CHECKOUT_LINE.split())
    assert [s.order["order_id"] for s in st.known_sales(store, c["customer_id"], c["as_of"])] == ["o300412"]


def test_photos_with_metadata_are_rejected(tmp_path):
    from PIL import Image

    shutil.copytree(MINI, tmp_path / "s")
    path = tmp_path / "s" / "photos" / "ph51902.jpg"
    exif = Image.Exif()
    exif[0x010E] = "scratched pan"
    Image.open(path).copy().save(path, exif=exif)
    with pytest.raises(ValueError, match="ph51902.*exif"):
        st.check_photos(st.load_store(tmp_path / "s"))
