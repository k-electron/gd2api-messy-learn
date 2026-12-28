from random import Random

import pytest
from fake_shop import fake_people, fake_world

from gd2.shop import build, chains
from gd2.shop.shopping import CHANNEL_CHAIN, Shopper, World


def moves(n, chain, rng, **given):
    for _ in range(n):
        yield "email", chain.step(rng, "email", **given), given


def test_the_right_chain_passes_and_a_wrong_one_does_not():
    good = chains.report(chains.tallied(CHANNEL_CHAIN, moves(20_000, CHANNEL_CHAIN, Random(4), age="18-34", went="well"))["all"])
    assert good["gap"] < 0.02 and good["p"] > 0.001
    wrong = ((a, b, {"age": "65+"}) for a, b, _ in moves(20_000, CHANNEL_CHAIN, Random(4), age="18-34"))
    bad = chains.report(chains.tallied(CHANNEL_CHAIN, wrong)["all"])
    assert bad["gap"] > 0.1 and bad["p"] < 1e-6


def test_strata_are_kept_apart():
    mixed = [*moves(3000, CHANNEL_CHAIN, Random(1), age="18-34"), *moves(3000, CHANNEL_CHAIN, Random(2), age="65+")]
    found = chains._strata(chains.tallied(CHANNEL_CHAIN, mixed))
    assert set(found["strata"]) == {"age=18-34", "age=65+"} and found["moves"] == 6000


@pytest.fixture(scope="module")
def hidden(tmp_path_factory):
    out = tmp_path_factory.mktemp("hidden")
    shared = fake_world()  # with tallies of its own, which no other test adds to or empties
    world = World(shared.shelf, shared.agents, shared.converse, shared.defects, shared.can_end)
    lives = [Shopper(p, world).live() for p in fake_people(260, world.shelf.kinds)]
    build.write(out / "relationship.jsonl", ({"first_month": h.first_month, "fickle": h.fickle, "states": h.states, "kicks": h.kicks} for h in lives), True)
    build.write(out / "channels.jsonl", ({"from": a, "to": b, "given": g} for h in lives for a, b, g in h.contacts), True)
    tally = world.tallies["shopping"]
    build.write(out / "moves.jsonl", ({"chain": "shopping", "from": a, "to": b, "n": tally.counts[a][b], "expected": e} for a, row in tally.expected.items()
                                         for b, e in row.items()), True)  # fmt: skip
    return out


def test_chains_of_a_small_shop_agree(hidden):
    for name in ("relationship", "channel", "shopping"):
        found = chains.CHAINS[name](hidden)
        assert found["moves"] > 200 and not found["impossible_moves"]
        assert found["p"] > 1e-4, (name, found["where"])


def test_a_row_fails_when_it_is_off_by_more_than_chance_explains():
    from gd2.shop.markov import Tally

    def off(n, seen, want):
        tally = Tally()
        tally.counts["a"].update({"b": round(n * seen), "c": n - round(n * seen)})
        tally.expected["a"].update({"b": n * want, "c": n * (1 - want)})
        found = chains.summary(tally.compare())
        return found["gap"] > chains.WIDEST, found["rows_off"]

    assert off(1143, 0.2513, 0.231) == (True, [])  # as wide as chance makes it with so few
    assert off(1143, 0.29, 0.231) == (True, ["a"])
    assert off(20_000, 0.2513, 0.231) == (True, ["a"])  # the same gap with many moves is no chance
    assert off(20_000, 0.24, 0.231) == (False, [])
