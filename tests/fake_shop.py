"""Stand-ins for the people and the dialogue engine, so that the shopping can be tested by itself."""

from __future__ import annotations

from datetime import date, timedelta
from functools import lru_cache
from random import Random

from gd2.shop.types import Brief, Circumstance, Message, Person, Scene, Talk

TAGS = ("cooking", "running", "gaming", "gardening", "fiction", "skincare", "diy", "coffee", "hiking", "crafts")


def fake_people(n: int, kinds: dict, seed: int = 3) -> list[Person]:
    out = []
    for i in range(n):
        rng = Random(f"{seed}:{i}")
        opened = date(2019, 1, 1) + timedelta(days=rng.randrange(2600))
        traits = {t: rng.betavariate(2, 2.5) for t in ("return_habit", "impulsive", "thrift", "status", "brand_loyal", "novelty", "indecisive", "bulk",
                                                       "burst", "patience", "openness", "gift_giver")}  # fmt: skip
        gender = rng.choice(("woman", "man"))
        circumstances = []
        for k in kinds.values():
            if rng.random() < k.rate:
                since = date(2010, 1, 1) if rng.random() < 0.7 else date(2021, 1, 1) + timedelta(days=rng.randrange(1800))
                until = since + timedelta(days=rng.randrange(3000, 6200)) if k.ends["chance"] > 0 and rng.random() < 0.5 else None
                circumstances.append(Circumstance(k.id, since, until, None if k.known_after == "bad_buy" and rng.random() < 0.6 else since))
        child = {"relation": "child", "born": date(2012, 1, 1) + timedelta(days=rng.randrange(5000)), "from": None, "until": None}
        out.append(Person(
            person_id=f"p{i:05}", name="Jo", gender=gender, born=date(1945, 1, 1) + timedelta(days=rng.randrange(20000)),
            demography={"region": "West", "income": rng.lognormvariate(11, 0.6)}, household=[child] if rng.random() < 0.35 else [],
            pets=[{"kind": rng.choice(("dog", "cat")), "size": "medium", "from": None, "until": None}] if rng.random() < 0.5 else [],
            traits=traits, orders_per_year=rng.lognormvariate(1.0, 0.6), interests=[(date(2021, 1, 1), {t: 0.8 for t in rng.sample(TAGS, 3)})],
            sizes={"top": rng.choice("SMML"), "bottom": rng.choice("SMML"), "shoe": str(rng.randint(38, 41) if gender == "woman" else rng.randint(41, 46))},
            life=[], states={}, circumstances=circumstances, voice="plain", detail=0.5, typing=0.2,
            channel_taste={"email": rng.random(), "chat": rng.random(), "phone": rng.random()}, account_opened=opened,
        ))  # fmt: skip
    return out


def fake_converse(brief: Brief) -> Talk:
    rng, at = Random(brief.seed), brief.started_at
    messages = [Message(at, "customer", f"about {brief.product['title']}: " + " ".join(k for k, how in brief.tells if how != "photo"),
                        [brief.photo.photo_id] if brief.photo else [], "state_problem", brief.mood),
                Message(at + timedelta(minutes=9), "agent", "noted", [], "confirm" if brief.refundable else "refuse", brief.mood)]  # fmt: skip
    outcome = "closed" if brief.topic in ("advice", "delivery") else "refused" if not brief.refundable else "replaced" if brief.topic == "exchange" else "refunded"
    satisfaction = rng.uniform(0.0, 0.5) if outcome == "refused" else rng.uniform(0.3, 1.0)
    told = [(k, {"now": "text"}.get(how, how), 0) for k, how in brief.tells]
    return Talk(messages, outcome, ["opened", outcome], "changed_mind", satisfaction, told)


def fake_scene(rng: Random, photo_id: str, product, shows: str, subject: str) -> Scene:
    return Scene(photo_id, product.sku, product.subcategory, "red", shows, subject or "crack", rng.randrange(10**6), rng.random())


@lru_cache(maxsize=1)
def fake_world():
    from gd2.shop.build import load_agents
    from gd2.shop.goods import load_catalogue, load_circumstances
    from gd2.shop.shopping import World
    from gd2.shop.wants import Shelf

    return World(Shelf(load_catalogue(), load_circumstances()), load_agents(), fake_converse, fake_scene)


@lru_cache(maxsize=1)
def fake_lives(n: int = 260):
    from gd2.shop.shopping import Shopper

    world = fake_world()
    return {p.person_id: Shopper(p, world).live() for p in fake_people(n, world.shelf.kinds)}
