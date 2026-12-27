import gzip
import json

import pytest
from fake_shop import fake_people, fake_world

from gd2.shop import build
from gd2.shop.store import known_sales, known_talks, make_store


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    build._world, was = fake_world(), build._world
    build._start, start = (lambda: None), build._start
    people = fake_people(150, fake_world().shelf.kinds, seed=11)
    out = [tmp_path_factory.mktemp(name) for name in ("one", "two")]
    results = [build.build(people, path, processes=1, sizes={"everyday": 30, "twin": 8, "past": 30}, say=lambda _: None) for path in out]
    yield out, results[0]
    build._world, build._start = was, start


def rows(path):
    plain = path if path.exists() else path.with_name(path.name + ".gz")
    text = gzip.decompress(plain.read_bytes()).decode() if plain.suffix == ".gz" else plain.read_text()
    return [json.loads(x) for x in text.splitlines()]


def test_same_people_same_files(built):
    (one, two), _ = built
    files = sorted(p.relative_to(one) for p in one.rglob("*") if p.is_file())
    assert files == sorted(p.relative_to(two) for p in two.rglob("*") if p.is_file())
    for name in files:
        assert (one / name).read_bytes() == (two / name).read_bytes(), name


def test_store_passes_its_own_checks_and_holds_no_future(built):
    _, result = built
    tables = result["tables"]
    photos = {f"{p}.jpg" for c in tables["conversations"] for m in c["messages"] for p in m["photos"]}
    store = make_store(tables, photos)
    assert store.checkouts
    for c in store.checkouts.values():
        assert all(s.order["ordered_at"] < c["as_of"] for s in store.sales[c["customer_id"]])
        assert len(known_sales(store, c["customer_id"], c["as_of"])) == len(store.sales[c["customer_id"]])
        assert known_talks(store, c["customer_id"], c["as_of"])


def test_truth_covers_exactly_the_test_and_past_orders(built):
    (one, _), _ = built
    truth = rows(one / "hidden" / "truth.jsonl")
    ids = {r["checkout_id"] for r in rows(one / "store" / "checkouts.jsonl")} | {
        f"{r['order_id']}/{r['line_id']}" for r in rows(one / "store" / "past.jsonl")}  # fmt: skip
    assert {t["id"] for t in truth} == ids and len(truth) == len(ids)
    assert [t["id"] for t in truth] == sorted(t["id"] for t in truth)


def test_nothing_hidden_in_the_store(built):
    (one, _), result = built
    people = {h.person.person_id for h in result["histories"].values()}
    text = "".join(gzip.decompress(p.read_bytes()).decode() if p.suffix == ".gz" else p.read_text() for p in (one / "store").iterdir())
    assert not any(f'"{p}"' in text for p in people)
    for word in ("p_return", "twin", "everyday", "satisfaction", "defect_rate"):
        assert f'"{word}"' not in text
