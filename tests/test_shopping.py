import math
from collections import Counter
from datetime import date, datetime
from random import Random

import pytest
from fake_shop import fake_lives, fake_people, fake_world

from gd2.shop import shopping
from gd2.shop.shopping import (
    CHANNEL_CHAIN,
    MOST_CLASH,
    RELATIONSHIP_CHAIN,
    Shopper,
    cause_weights,
    chance,
    dents,
    return_terms,
)
from gd2.shop.types import CAUSES, REASON_CODES


@pytest.fixture(scope="module")
def lines():
    return [(h, o, x) for h in fake_lives().values() for o in h.orders for x in o.lines]


def terms(i=0, **changes):
    return return_terms(fake_world().shelf, i, **({"habit": 0.4, "comfort": 1e9, "off": 0.0} | changes))


def test_odds_are_the_sum_of_their_terms():
    plain = terms()
    assert plain["habit"] == plain["misfit"] == plain["price"] == plain["clash"] == plain["relationship"] == 0
    assert chance(plain) == pytest.approx(1 / (1 + math.exp(-sum(plain.values()))))
    kind = fake_world().shelf.kinds["wide_feet"]
    assert terms(clash=("wide_feet",))["clash"] == pytest.approx(kind.effect)
    assert terms(clash=("wide_feet", "vegan", "tall"))["clash"] == MOST_CLASH
    assert terms(off=-1.6)["misfit"] == terms(off=1.6)["misfit"] > terms(off=0.6)["misfit"]
    assert terms(spare=True, off=1.0)["misfit"] == 0, "the second size is not a mistake"


def test_a_clash_is_what_most_clash_returns_are_put_down_to():
    weights = cause_weights(terms(clash=("wide_feet",)), 0.0)
    assert set(weights) <= set(CAUSES)
    assert weights["clash"] / sum(weights.values()) > 0.6
    assert "misfit_small" in cause_weights(terms(off=-1.0), -1.0)


def test_same_person_same_life():
    world = fake_world()
    person = fake_people(3, world.shelf.kinds)[2]
    a, b = Shopper(person, world).live(), Shopper(person, world).live()
    assert a == b


def test_orders_are_possible(lines):
    shelf = fake_world().shelf
    for h, o, x in lines:
        product = shelf.products[x.i]
        assert product.on_sale(o.at.date())
        assert h.person.account_opened <= o.at.date() <= date(2026, 12, 31)
        assert (x.size is None) == (not product.sizes) and (x.size is None or x.size in product.sizes)
        assert x.p == pytest.approx(chance(x.terms))
    assert len({o.order_id for _, o, _ in lines}) == sum(len(h.orders) for h in fake_lives().values())


def test_clashes_are_true_of_the_customer_that_day(lines):
    shelf = fake_world().shelf
    seen = 0
    for h, o, x in lines:
        for k in x.clash:
            seen += 1
            assert x.source != "gift"
            assert any(c.kind == k and shopping.active(c, o.at.date()) for c in h.person.circumstances)
            assert k in shelf.verdict(x.i, x.size)[0]
    assert seen > 20


def test_people_who_know_buy_less_of_what_clashes():
    world = fake_world()
    n = {True: [0.0, 0], False: [0.0, 0]}
    for person in fake_people(300, world.shelf.kinds, seed=8):
        s, day = Shopper(person, world), date(2025, 5, 5)
        for c in person.circumstances:
            if shopping.active(c, day) and c.kind == "vegan":
                for known in (True, False):
                    s.known = {"vegan": date(2020, 1, 1)} if known else {}
                    want = s._demand(day)
                    n[known][0] += want[world.shelf.clash_of["vegan"]].sum() / want.sum()
                    n[known][1] += 1
    assert 0.12 < n[True][0] / n[False][0] < 0.36


def test_returned_lines_have_one_return_and_refused_ones_stay(lines):
    for h in fake_lives().values():
        by_line = {(o.order_id, x.line_id): (o, x) for o in h.orders for x in o.lines}
        assert len({(r["order_id"], r["line_id"]) for r in h.returns}) == len(h.returns)
        for r in h.returns:
            order, line = by_line[r["order_id"], r["line_id"]]
            assert (r["returned_at"] is not None) == line.returned and (r["outcome"] == "refused") == (line.denied is not None)
            assert (r["outcome"] == "not_sent") == line.unsent == (r["closed_at"] is not None)
            assert r["reason"] in REASON_CODES
            assert datetime.fromisoformat(r["opened_at"]) > order.at


def test_whether_it_is_sent_shows_only_when_it_arrives_or_lapses(monkeypatch):
    """The same lives, once with every approved parcel sent and once with none: up to the first arrival, not a letter differs."""
    world, seen = fake_world(), 0
    for person in fake_people(60, world.shelf.kinds, seed=6):
        lives = []
        for never in (0.0, 1.0):
            monkeypatch.setattr(shopping, "unsent", lambda *_, never=never: never * 0.999)
            lives.append(Shopper(person, world).live())
        sent, kept = lives
        first = min((r["returned_at"] for r in sent.returns if r["returned_at"]), default="9")
        seen += first < "9"
        said = lambda h: [(t, n) for t, n in zip(h.talks, h.notes, strict=True) if t["ended_at"] < first]
        assert said(sent) == said(kept)
        hide = lambda h: [(r["order_id"], r["line_id"], r["opened_at"], r["reason"], r["via"]) for r in h.returns if r["opened_at"] < first]
        assert hide(sent) == hide(kept)
        buys = lambda h: [(o.at, [(x.i, x.size, x.price) for x in o.lines]) for o in h.orders if o.at.isoformat() < first]
        assert buys(sent) == buys(kept)
    assert seen > 30


def test_dear_things_are_sent_and_the_bulky_and_undecided_wait():
    shelf, calm = fake_world().shelf, {"indecisive": 0.1, "patience": 0.8}
    dear, cheap = int(shelf.price.argmax()), int(shelf.price.argmin())
    assert shopping.unsent(shelf, dear, "defect", calm) < 0.02 < shopping.unsent(shelf, cheap, "regret", {"indecisive": 0.8, "patience": 0.2})


def test_talks_mention_only_what_is_or_was_true():
    told = Counter()
    for h in fake_lives().values():
        for x in h.told:
            mine = [c for c in h.person.circumstances if c.kind == x.kind]
            assert any(shopping.active(c, x.at.date()) for c in mine) or x.how == "ended"
            told[x.how] += 1
        assert [t["started_at"] for t in h.talks] == sorted(t["started_at"] for t in h.talks) or len(h.talks) < 40
    assert told["text"] > 30 and told["ended"]


def test_telling_does_not_depend_on_what_comes_later():
    """Take away all orders after a day: everything said before it stays the same."""
    world = fake_world()
    for person in fake_people(12, world.shelf.kinds, seed=5):
        whole = Shopper(person, world).live()
        early = Shopper(person, world)
        early._order, cut = (lambda at, share, real=early._order: real(at, share) if at < datetime(2024, 6, 1) else None), "2024-06-01"
        half = early.live()
        assert [t for t in half.talks if t["ended_at"] < cut] == [t for t in whole.talks if t["ended_at"] < cut]


def test_chains_here_are_sound():
    assert RELATIONSHIP_CHAIN.probabilities("regular", rebuffed=True)["annoyed"] > 5 * RELATIONSHIP_CHAIN.probabilities("regular")["annoyed"]
    assert CHANNEL_CHAIN.probabilities("first", age="65+")["phone"] == pytest.approx(0.52)
    assert CHANNEL_CHAIN.probabilities("chat", went="well")["chat"] > CHANNEL_CHAIN.probabilities("chat", went="badly")["chat"]
    chain = fake_world().chain
    pull = dict.fromkeys(fake_world().shelf.subs, 1.0)
    row = chain.probabilities("Cookware", pull=pull)
    assert row["Bakeware"] > row["Fiction"]
    assert chain.probabilities("Cookware", pull=pull | {"Bakeware": 0.0}).get("Bakeware") is None


def test_relationship_reacts_to_a_refusal():
    rng, after = Random(1), Counter()
    for rebuffed in (False, True):
        after[rebuffed] = sum(RELATIONSHIP_CHAIN.step(rng, "loyal", rebuffed=rebuffed) in ("wary", "annoyed") for _ in range(4000))
    assert after[True] > 8 * after[False]


def test_briefs_agree_with_the_parcel_and_with_themselves():
    world, briefs = fake_world(), []
    spy = shopping.World(world.shelf, world.agents, lambda b: (briefs.append(b), world.converse(b))[1], world.defects, world.can_end)
    lives = [Shopper(p, spy).live() for p in fake_people(250, world.shelf.kinds, seed=12)]
    came, paths, torn = {}, Counter(), Counter()
    for b in briefs:
        there, at = b.order.get("delivered_at"), b.started_at
        assert [x["at"] for x in b.before] == [x["at"] for x in b.before if x["at"] <= at.isoformat()] or len(b.before) < 40
        if there:
            assert b.order["ordered_at"] < there < at.isoformat()
            assert came.setdefault(b.order["order_id"], there) == there
        if b.topic == "advice":
            torn[b.compares is not None] += 1
            assert b.compares is None or b.compares["subcategory"] == b.product["subcategory"] and b.compares["sku"] != b.product["sku"]
        elif b.topic == "delivery":
            paths[b.delivery["path"]] += 1
            assert (there is not None) == (b.delivery["path"] in ("damaged_box", "split"))
        elif b.topic != "refund_dispute":
            days = (at - datetime.fromisoformat(there)).total_seconds() / 86400
            assert days > 30 if b.denial == "window" else b.denial or days <= 30
            assert b.condition and (b.denial or b.true_cause in ("defect", "not_as_described") or b.condition in ("unused", "tried"))
            if b.true_cause == "late":
                assert b.order["promised_by"] < there
    assert len(paths) >= 9 and 0.05 < torn[True] / torn.total() < 0.25
    for h in lives:
        assert not any(o.delivered is None and any(x.asked for x in o.lines) for o in h.orders)


def test_region_is_that_of_the_day_the_account_was_opened():
    world, person = fake_world(), fake_people(1, fake_world().shelf.kinds, seed=2)[0]
    before, after = person.account_opened.replace(year=2005), person.account_opened.replace(year=2026, month=12)
    person.demography |= {"region": "West", "homes": [{"from": before, "region": "Midwest"}, {"from": after, "region": "West"}]}
    assert Shopper(person, world).h.customer["region"] == "Midwest"


def test_metal_pans_do_not_crack_in_photos():
    product = lambda title, family: type("P", (), {"title": title, "family": family})  # noqa: E731
    assert dents(product("Aluminum Skillet Set, 3 Pieces", "pan"))
    assert not dents(product("Enameled Steel Saucepan, 2.5 qt", "pot"))
    assert not dents(product("Stainless Steel Shelf", "shelf"))


def test_people_ask_about_products_that_their_facts_concern():
    world, briefs = fake_world(), []
    spy = shopping.World(world.shelf, world.agents, lambda b: (briefs.append(b), world.converse(b))[1], world.defects, world.can_end)
    for p in fake_people(150, world.shelf.kinds, seed=4):
        Shopper(p, spy).live()
    s, asked = world.shelf, [b for b in briefs if b.topic == "advice"]
    about = lambda b, kind: bool(s.subject_of[kind][s.index[b.product["sku"]]])
    own = [b for b in asked if b.tells and b.tells[0][1] != "photo"]
    assert len(own) > 20 and sum(about(b, b.tells[0][0]) for b in own) > 0.6 * len(own)  # the rest come up in passing
    others = [b for b in asked if b.remark]
    assert others and all(about(b, b.remark) and b.remark not in {c.kind for c in b.person.circumstances} for b in others)
    assert all(b.remark is None for b in briefs if b.topic != "advice")


def test_ids_are_long_enough_for_a_whole_shop():
    assert len({shopping.opaque("O", n) for n in range(200_000)}) == 200_000
    assert len(shopping.opaque("O", 1)) == 11


def test_a_missing_part_decides_only_where_nothing_is_wrong_with_the_thing():
    shelf = fake_world().shelf
    for i, p in enumerate(shelf.products):
        for cause in ("defect", "not_as_described", "late"):
            assert "incomplete" not in shopping.denials(shelf, i, cause, 0.0, False)
        assert ("incomplete" in shopping.denials(shelf, i, "regret", 0.0, False)) == (p.category in shopping.PARTS and shelf.has_parts[i])
    novel = next(i for i, p in enumerate(shelf.products) if p.subcategory == "Fiction")
    assert not shelf.has_parts[novel]


def test_news_is_told_far_more_often_than_what_the_shop_never_heard_of():
    assert shopping.TELL["over"][0] > shopping.TELL["ended"][0] + shopping.TELL["ended"][1] and shopping.TELL["over_passing"] < shopping.TELL["over"][0]


def test_a_photo_never_shows_our_mistake_where_the_customer_broke_it(monkeypatch):
    world, seen = fake_world(), Counter()
    monkeypatch.setattr(world, "defects", lambda product, cause: ["bent", "colour_off", "missing_part", "size_off", "wrong_item"])
    shopper = shopping.Shopper(fake_people(1, world.shelf.kinds)[0], world)
    for denial in ("customer_damage", None):
        for n in range(200):
            scene, _ = shopper._photo(Random(n), f"V{n}", date(2025, 5, 5), "email", None, "defect", 0, None, 20.0, (), denial)
            if scene and scene.shows == "defect":
                seen[denial, scene.subject in shopping.OURS] += 1
    assert seen["customer_damage", False] and not seen["customer_damage", True] and seen[None, True]
