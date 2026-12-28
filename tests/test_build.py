import gzip
import json

import pytest
from fake_shop import fake_people, fake_world
from PIL import Image

from gd2.shop import build
from gd2.shop.store import known_sales, known_talks, make_store


def draw(scenes, folder, workers=1, resume=False):
    folder.mkdir(exist_ok=True)
    for s in scenes:
        Image.new("RGB", (8, 8), s.params["hex"]).save(folder / f"{s.photo_id}.jpg")


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    build._world, was = fake_world(), build._world
    build._start, start = (lambda: None), build._start
    people = fake_people(150, fake_world().shelf.kinds, seed=11)
    out = [tmp_path_factory.mktemp(name) for name in ("one", "two")]
    (out[1] / "store" / "photos").mkdir(parents=True)
    (out[1] / "store" / "photos" / "STRANGER1.jpg").write_bytes(b"of a shop that is gone")
    render = build.camera.render
    build.camera.render = draw
    results = [build.build(people, path, processes=1, photos=True, sizes={"everyday": 30, "twin": 8, "past": 30}, say=lambda _: None) for path in out]
    build.camera.render = render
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
    last = {c["customer_id"]: c["as_of"] for c in sorted(store.checkouts.values(), key=lambda c: c["as_of"])}
    for who, end in last.items():  # the records stop at the last test order
        assert all(s.order["ordered_at"] < end for s in store.sales[who])
    for c in store.checkouts.values():
        assert all(s.order["ordered_at"] < c["as_of"] for s in known_sales(store, c["customer_id"], c["as_of"]))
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
    text = "".join(gzip.decompress(p.read_bytes()).decode() if p.suffix == ".gz" else p.read_text() for p in (one / "store").glob("*.jsonl*"))
    assert not any(f'"{p}"' in text for p in people)
    for word in ("p_return", "twin", "everyday", "satisfaction", "defect_rate"):
        assert f'"{word}"' not in text


def test_a_parcel_that_never_comes_looks_like_any_other_until_the_request_lapses(built):
    """Give each such case the ending that others have: at no moment before that does the store show a difference."""
    _, result = built
    tables = result["tables"]
    never = [r for r in tables["returns"] if r["outcome"] == "not_sent"]
    assert len(never) >= 5
    arrives = [r if r["outcome"] != "not_sent" else r | {"returned_at": r["closed_at"], "closed_at": None, "outcome": "refunded"} for r in tables["returns"]]
    photos = {f"{p}.jpg" for c in tables["conversations"] for m in c["messages"] for p in m["photos"]}
    here, there = make_store(tables, photos), make_store(tables | {"returns": arrives}, photos)
    buyer = {o["order_id"]: o["customer_id"] for o in tables["orders"]}
    this = lambda store, r, as_of: [s.case for s in known_sales(store, buyer[r["order_id"]], as_of) if (s.order["order_id"], s.line["line_id"]) == (r["order_id"], r["line_id"])]
    for r in never:
        who, days = buyer[r["order_id"]], (r["opened_at"], r["closed_at"][:10] + "T00:00:00", r["closed_at"])
        for as_of in days:
            assert this(here, r, as_of) == this(there, r, as_of) and known_talks(here, who, as_of) == known_talks(there, who, as_of)
        late = f"{int(r['closed_at'][:4]) + 1}{r['closed_at'][4:].replace('-02-29', '-02-28')}"
        assert this(here, r, late) != this(there, r, late)
    assert {t["outcome"] for t in tables["conversations"]} <= {"approved", "refused", "closed"}  # nobody is told of money before it moves


def test_photos_can_be_rendered_from_the_files_alone(built, monkeypatch):
    (one, _), result = built
    asked = []
    monkeypatch.setattr(build.camera, "render", lambda scenes, folder, workers, resume: asked.extend(scenes))
    assert build.render(one, say=lambda _: None) == len(result["scenes"])
    assert asked == result["scenes"]


def test_the_real_shop_can_be_built(tmp_path):
    """With the real catalogue, agents and phrases: a small one, from the command line's own parts."""
    assert len(build.load_agents()) >= 5
    result = build.build(build.trial_people(40, seed=9), tmp_path, processes=1, say=lambda _: None)
    assert len(result["histories"]) == 40
    assert (tmp_path / "hidden" / "truth.jsonl").exists()
