import math
from collections import Counter
from random import Random

import pytest

from gd2.shop import markov
from gd2.shop.markov import Chain, ChainError, Tally

WEATHER = {"sun": {"sun": 0.7, "rain": 0.2, "fog": 0.1}, "rain": {"sun": 0.3, "rain": 0.6, "fog": 0.1}, "fog": {"sun": 0.5, "rain": 0.5}}


def weather(**more):
    return Chain("weather", ("sun", "rain", "fog"), WEATHER, **more)


def test_estimation_recovers_the_matrix():
    chain, rng = weather(), Random(1)
    walks = [chain.walk(rng, "sun", 50) for _ in range(800)]
    matrix, counts = markov.estimate(walks, chain.states)
    result = markov.compare(counts, chain.matrix())
    assert result.gap < 0.02 and result.p > 0.001 and not result.impossible
    assert matrix["fog"]["fog"] == 0
    wrong = {**WEATHER, "sun": {"sun": 0.6, "rain": 0.3, "fog": 0.1}}
    assert markov.compare(counts, wrong).p < 1e-6
    impossible = {**WEATHER, "sun": {"sun": 0.8, "rain": 0.2}}
    assert markov.compare(counts, impossible).impossible[0][:2] == ("sun", "fog")


def test_covariates_move_the_row_and_the_tally_follows():
    chain = weather(by={"month": {"may": {"*": {"sun": math.log(2)}}}}, slope={"wet": {"sun": {"rain": 1.0}}})
    row = chain.probabilities("sun", month="may")
    assert row["sun"] == pytest.approx(1.4 / 1.7)
    assert chain.probabilities("sun", wet=2.0)["rain"] == pytest.approx(0.2 * math.exp(2) / (0.8 + 0.2 * math.exp(2)))
    assert chain.probabilities("fog", month="may", wet=1)["rain"] == pytest.approx(1 / 3)
    rng, tally, state = Random(2), Tally(), "sun"
    for _ in range(30_000):
        state = chain.step(rng, state, tally=tally, month=rng.choice(["may", "june"]), wet=rng.random())
    result = tally.compare()
    assert result.gap < 0.02 and result.p > 0.001


def test_adjust_can_forbid():
    chain = weather(adjust=lambda state, w, given: {k: v for k, v in w.items() if k != given.get("not_")}, extra=("not_",))
    assert "rain" not in {chain.step(Random(i), "sun", not_="rain") for i in range(200)}
    with pytest.raises(ChainError):
        Chain("one", ("a", "b"), {"a": {"b": 1.0}, "b": {"a": 1.0}}, adjust=lambda s, w, g: {}).step(Random(1), "a")


@pytest.mark.parametrize("rows, more", [
    ({"a": {"a": 0.5, "b": 0.4}, "b": {"a": 1.0}}, {}),
    ({"a": {"a": 1.5, "b": -0.5}, "b": {"a": 1.0}}, {}),
    ({"a": {"a": float("nan"), "b": 1.0}, "b": {"a": 1.0}}, {}),
    ({"a": {"c": 1.0}, "b": {"a": 1.0}}, {}),
    ({"a": {"b": 1.0}}, {}),
    ({"a": {"b": 1.0}, "b": {"a": 1.0}}, {"absorbing": ("b",)}),
    ({"a": {"a": 0.5, "b": 0.5}, "b": {"a": 1.0}}, {"durations": {"a": markov.fixed(3)}}),
    ({"a": {"b": 1.0}, "b": {"a": 1.0}}, {"by": {"x": {1: {"q": {"a": 1.0}}}}}),
    ({"a": {"b": 1.0}, "b": {"a": 1.0}}, {"slope": {"x": {"a": {"q": 1.0}}}}),
])
def test_bad_rows_are_refused(rows, more):
    with pytest.raises(ChainError):
        Chain("bad", ("a", "b"), rows, **more)


def test_unknown_names_are_refused():
    with pytest.raises(ChainError):
        weather().step(Random(1), "sun", moon=1)
    with pytest.raises(ChainError):
        weather().step(Random(1), "snow")


def test_same_seed_same_walk():
    chain = weather()
    assert chain.walk(Random(5), "sun", 200) == chain.walk(Random(5), "sun", 200) != chain.walk(Random(6), "sun", 200)


def test_absorbing_state_ends_the_walk():
    chain = Chain("life", ("alive", "dead"), {"alive": {"alive": 0.5, "dead": 0.5}}, absorbing=("dead",))
    walk = chain.walk(Random(3), "alive", 500)
    assert walk[-1] == "dead" and walk.count("dead") == 1
    assert chain.step(Random(3), "dead") == "dead"


def test_drawn_durations():
    chain = Chain("job", ("work", "leave"), {"work": {"leave": 1.0}, "leave": {"work": 1.0}},
                  durations={"work": markov.table({4: 1, 8: 3}), "leave": markov.fixed(2)})
    rng = Random(4)
    lengths = markov.spells([chain.walk(rng, "work", 400) for _ in range(100)])
    assert set(lengths["leave"]) == {2} and set(lengths["work"]) == {4, 8}
    assert lengths["work"][8] / lengths["work"].total() == pytest.approx(0.75, abs=0.03)


def test_duration_helpers():
    rng = Random(9)
    draws = [markov.geometric(6)(rng) for _ in range(20_000)]
    assert sum(draws) / len(draws) == pytest.approx(6, rel=0.04) and min(draws) == 1
    logs = sorted(markov.lognormal(24, 0.6, high=100)(rng) for _ in range(5001))
    assert logs[2500] == pytest.approx(24, abs=2) and logs[-1] <= 100


def test_order_test_tells_first_from_second_order():
    chain, rng = weather(), Random(7)
    assert markov.order_test([chain.walk(rng, "sun", 60) for _ in range(300)]).p > 0.001
    memory = []
    for _ in range(300):
        s = ["a", "b"]
        for _ in range(60):
            s.append(s[-2] if rng.random() < 0.7 else rng.choice("ab"))
        memory.append(s)
    second = markov.order_test(memory)
    assert second.p < 1e-9 and second.bic_gain > 0


def test_stationary():
    share = markov.stationary(weather().matrix())
    seen = Counter(weather().walk(Random(8), "sun", 60_000))
    assert sum(share.values()) == pytest.approx(1)
    for state, p in share.items():
        assert seen[state] / 60_001 == pytest.approx(p, abs=0.01)
    with pytest.raises(ChainError):
        markov.stationary({"a": {"a": 1.0}, "b": {"b": 1.0}})


@pytest.mark.parametrize("x, df, p", [(3.841, 1, 0.05), (18.307, 10, 0.05), (124.342, 100, 0.05), (2.558, 10, 0.99), (0, 3, 1.0)])
def test_chi2_tail(x, df, p):
    assert markov.chi2_tail(x, df) == pytest.approx(p, abs=2e-4)
