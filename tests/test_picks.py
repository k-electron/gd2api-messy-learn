from collections import Counter

import pytest
from fake_shop import fake_lives, fake_world

from gd2.shop import picks
from gd2.shop.shopping import Shopper


@pytest.fixture(scope="module")
def chosen():
    return picks.choose_all(fake_lives(), fake_world(), {"everyday": 60, "twin": 20, "past": 80})


def person(x):
    return x.history.person.person_id


def test_no_customer_is_in_two_sets(chosen):
    daily, pairs, past = chosen
    tests = [person(x) for x in daily] + [person(x) for pair in pairs for x in pair]
    assert len(tests) == len(set(tests))
    assert not set(tests) & {person(x) for x in past}
    assert max(Counter(person(x) for x in past).values()) <= 2


def test_everyday_orders_are_real_ones_after_a_talk(chosen):
    for x in chosen[0]:
        assert picks.TEST[0] <= x.as_of.date() < picks.TEST[1]
        assert any(x.line in o.lines and o.at == x.as_of for o in x.history.orders)
        assert picks.talked_before(x.history, x.as_of)


def test_a_smaller_draw_is_the_start_of_a_larger_one(chosen):
    smaller, _, _ = picks.choose_all(fake_lives(), fake_world(), {"everyday": 25, "twin": 0, "past": 30})
    assert [x.id for x in smaller] == [x.id for x in chosen[0][:25]]


def test_twins_differ_only_in_the_customer(chosen):
    shelf = fake_world().shelf
    assert len(chosen[1]) >= 5
    for a, b in chosen[1]:
        assert (a.line.i, a.line.price, a.line.discount, a.as_of.date()) == (b.line.i, b.line.price, b.line.discount, b.as_of.date())
        assert a.twin_id == b.twin_id and a.line.clash and not b.line.clash
        told = picks.told_by(a.history, a.as_of)
        assert any("ended" not in told.get(k, {"ended"}) for k in a.line.clash)
        for x in (a, b):
            assert picks.talked_before(x.history, x.as_of)
            assert all(y.i != a.line.i for o in x.history.orders if o.at < x.as_of for y in o.lines)
            assert (x.line.size is None) == (shelf.size_kind[a.line.i] is None)


def test_truth_says_what_was_told(chosen):
    daily, pairs, _ = chosen
    world = fake_world()
    for x in daily + [y for pair in pairs for y in pair]:
        t = picks.truth_of(x, Shopper(x.history.person, world))
        assert (t["told_how"] is not None) == bool(set(t["clash"]) & set(t["told"]))
        assert not set(t["clash"]) & set(t["near_miss"])
        assert t["returned"] == x.line.returned and (t["cause"] is None) == (not t["returned"])
        assert sum(t["terms"].values()) == pytest.approx(sum(x.line.terms.values()), abs=1e-3)
