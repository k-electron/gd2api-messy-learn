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
    twins = [person(x) for pair in pairs for x in pair]
    assert len(twins) == len(set(twins))
    assert not set(twins) & {person(x) for x in daily}
    assert not {*twins, *(person(x) for x in daily)} & {person(x) for x in past}
    assert max(Counter(person(x) for x in past).values()) <= picks.PAST_EACH
    assert len({x.id for x in daily}) == len({(x.history.person.person_id, x.line.line_id, x.as_of) for x in daily}) == len(daily)


def test_every_everyday_line_is_as_likely_as_any_other():
    lives = fake_lives()
    daily, _, _ = picks.choose_all(lives, fake_world(), {"everyday": 10**6, "twin": 0, "past": 0})
    ours = [h for h in lives.values() if picks.group_of(h) == "everyday"]
    assert len(daily) == sum(picks.talked_before(h, o.at) for h, o, _ in picks._lines(ours, *picks.TEST))
    assert {x.weight for x in daily} == {1.0}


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
        assert set(t["unclear"]) <= set(t["told"]) - set(t["clash"]) - set(t["near_miss"])
        assert x.set == "everyday" or not t["unclear"]
        assert t["returned"] == x.line.returned and (t["cause"] is None) == (not t["returned"])
        assert sum(t["terms"].values()) == pytest.approx(sum(x.line.terms.values()), abs=1e-3)


def seen(x):
    """What the store shows of photos and refusals before the order."""
    at, h = x.as_of.isoformat(), x.history
    photos = sum(len(m["photos"]) for t in h.talks if t["ended_at"] < at for m in t["messages"])
    return min(3, photos), min(2, sum(r["outcome"] == "refused" and r["opened_at"] < at for r in h.returns))


def test_twins_cannot_be_told_apart_by_counting(chosen):
    same = [seen(a) == seen(b) for a, b in chosen[1]]
    assert sum(same) >= len(same) - 1  # something may still happen on the morning of the order itself


def test_partner_says_what_the_other_twin_had_told(chosen):
    world, found = fake_world(), Counter()
    for a, b in chosen[1]:
        t, mine = (picks.truth_of(x, Shopper(x.history.person, world)) for x in (b, a))
        assert t["partner"] == mine["partner"]
        found[t["partner"]] += 1
        own = set(t["near_miss"]) & set(t["told"])
        expect = "harmless" if own else "ended" if t["ended"] else "other_person" if t["near_miss"] else "silent"
        assert t["partner"] == expect
    assert found.total() - found["silent"] >= 0.6 * found.total()
    assert all(picks.truth_of(x, Shopper(x.history.person, world))["partner"] is None for x in chosen[0][:5])


def test_everyday_customers_are_drawn_without_a_look_at_what_they_told():
    lives = fake_lives().values()
    assert all((picks.group_of(h) == "everyday") == (picks.stream(h.person.person_id, "group").random() >= sum(picks.SHARES.values())) for h in lives)


def test_how_much_a_kind_tells():
    assert picks.kind_tells(Counter(a=50, b=50), Counter(a=50, b=50)) < 0.5  # each is left out of the shares that judge them
    assert picks.kind_tells(Counter(a=50), Counter(b=50)) == 1.0


def test_no_pair_rests_on_something_open_to_debate(chosen):
    shelf = fake_world().shelf
    for a, b in chosen[1]:
        kinds = {c.kind for x in (a, b) for c in x.history.person.circumstances if c.until is None or c.until > x.as_of.date()}
        kinds |= {k for x in (a, b) for k in picks.told_by(x.history, x.as_of)} | {y.kind for x in (a, b) for y in x.history.hearsay}
        assert not kinds & (shelf.unclear(a.line.i, a.line.size) | shelf.unclear(a.line.i, b.line.size))
