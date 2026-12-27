"""The dialogue engine: a small bank for how lines are chosen, and the real bank for what whole conversations are like."""

import random
import re
from collections import Counter
from datetime import date, datetime, timedelta
from functools import cache

import pytest

from gd2.shop.build import load_agents
from gd2.shop.goods import clashes, load_catalogue, load_circumstances
from gd2.shop.markov import Tally
from gd2.shop.phrases import (
    Bank,
    BankError,
    attach,
    fill,
    is_plural,
    plants,
    spoken_name,
)
from gd2.shop.talk import ACTS, ASKS, CASE, converse, hear, mistype, settlement
from gd2.shop.types import (
    CASE_STATES,
    CHANNELS,
    DENIALS,
    MOODS,
    OTHER_TOPICS,
    Brief,
    Circumstance,
    Person,
    Scene,
)

VOICES = ("plain", "terse", "chatty", "formal", "blunt", "anxious", "warm", "second_language")
TOPICS = ("defect", "not_as_described", "misfit_small", "misfit_large", "regret", "price", "late", "gift", "spare", "clash", "exchange", "delivery", "refund_dispute", "advice")
START = date(2020, 1, 1)


# --- invented briefs ---------------------------------------------------------------------------------------------------

def person(rng, number):
    kinds = rng.sample(sorted(load_circumstances()), 3)
    return Person(
        person_id=f"P{number}", name=rng.choice(("Maria", "Kevin", "Rosa", "Glenn", "Tasha", "Owen")), gender=rng.choice(("woman", "man")),
        born=date(rng.randint(1940, 2003), 5, 5), demography={"region": rng.choice(("South", "West", "Midwest", "Northeast")), "tenure": "rent", "home_type": "house"},
        household=[], pets=[], traits={"patience": rng.random(), "openness": rng.random()}, orders_per_year=10, interests=[], sizes={}, life=[],
        states={"work": ["full_time"] * 72}, circumstances=[Circumstance(k, START) for k in kinds], voice=rng.choice(VOICES), detail=rng.random(),
        typing=rng.random(), channel_taste={}, account_opened=START)


@cache
def setup():
    bank, products = Bank.load(), list(load_catalogue().values())
    return bank, products, [(p, sorted(clashes(p.sku, None))) for p in products if clashes(p.sku, None)], load_agents()


def pick_denial(rng, topic, product):
    """The reasons that the shop may have for this product and this complaint."""
    reasons = ["window", "incomplete", "final_sale"] + ["customer_damage"] * (topic in ("defect", "not_as_described", "regret", "clash"))
    if topic not in ("defect", "not_as_described", "late", "spare"):
        reasons.append("hygiene" if product.category == "Beauty & Health" else "opened_food" if product.category == "Grocery & Household" else "worn")
    return rng.choice(reasons)


def make_brief(rng, number, people, topic=None, channel=None, deny=False):
    bank, products, clashing, agents = setup()
    kinds = load_circumstances()
    p, topic, channel, tells, photo = rng.choice(people), topic or rng.choice(TOPICS), channel or rng.choice(CHANNELS), {}, None
    sized = [x for x in products if (x.store.get("attributes") or {}).get("sizes")]
    product = rng.choice(sized if topic in ("misfit_small", "misfit_large", "exchange") else products)
    if topic == "clash":
        product, which = rng.choice(clashing)
        kind = rng.choice(which)
        if not any(c.kind == kind for c in p.circumstances):
            p.circumstances.append(Circumstance(kind, START))
        tells[kind] = "now"
        if channel != "phone" and kinds[kind].photo and rng.random() < .5:
            tells[kind], photo = "photo", Scene(f"F{number}", product.sku, "", "", "circumstance", kinds[kind].photo, 1, .8)
    if rng.random() < .4:
        kind = p.circumstances[0].kind
        tells.setdefault(kind, "ended" if bank.has("customer", "give_circumstance", f"{kind}/ended") and rng.random() < .5 else "now")
    store = dict(product.store)
    if topic in ("defect", "not_as_described") and channel != "phone" and (shown := bank.defects(store, topic)) and rng.random() < .5:
        photo = Scene(f"F{number}", product.sku, "", "", "defect", rng.choice(shown), 1, .8)
    at = datetime(rng.randint(2021, 2026), rng.randint(1, 12), rng.randint(1, 27), rng.randint(9, 18), rng.randint(0, 59))
    denial = deny if deny in DENIALS else pick_denial(rng, topic, product) if deny or topic not in OTHER_TOPICS and rng.random() < .25 else None
    in_time = denial != "window"
    sizes = (store.get("attributes") or {}).get("sizes")
    order = {"order_id": f"O{rng.randint(10**7, 10**8 - 1)}", "line_id": "L1", "ordered_at": (at - timedelta(days=rng.uniform(8, 26) if in_time else rng.uniform(37, 60))).isoformat(),
             "size": rng.choice(sizes) if sizes else None, "qty": 1, "unit_price": store["price"]}
    if topic == "advice":
        order |= {"order_id": None, "line_id": None, "ordered_at": None, "size": None}
    cause = rng.choice(("misfit_small", "misfit_large")) if topic == "exchange" else topic
    agent = rng.choice([a for a in agents if channel in a.channels])
    return Brief(f"V{number}", p, agent, channel, at, topic, cause, store, order, list(tells.items()), rng.choice(MOODS), denial is None, denial, photo, f"s{number}")


def talks(n, seed, bank, tally=None, **fixed):
    rng = random.Random(seed)
    people = [person(rng, i) for i in range(n // 6 + 1)]
    for i in range(n):
        brief = make_brief(rng, i, people, **fixed)
        yield brief, converse(brief, bank, random.Random(f"{brief.seed}/{seed}"), tally)


@cache
def many():
    """The same conversations for all the tests that only read them, and the moves that led to them."""
    tally = {"dialogue": Tally(), "mood": Tally(), "case": Tally()}
    return list(talks(1500, 11, Bank.load(), tally)), tally


# --- a small bank ------------------------------------------------------------------------------------------------------

def line(who, act, topic, text, **more):
    return {"who": who, "act": act, "topic": topic, "part": "core", "detail": 2, "voices": None, "channels": None, "moods": None, "text": text} | more


def small_bank():
    c, a = "customer", "agent"
    lines = [
        line(c, "greet", "any", "hello there", part="whole"), line(c, "state_problem", "regret", "I changed my mind about the {item}"), line(c, "give_detail", "any", "it came last week"),
        line(c, "answer", "to/ask_order", "it's {order_id}", part="whole"), line(c, "answer", "to/ask_detail", "nothing is wrong with it", part="whole"),
        line(c, "answer", "to/yes", "yes, that's right", part="whole"), line(c, "answer", "no_more", "no, that's everything", part="whole"),
        line(c, "answer", "nophoto", "I can't take one now", part="whole"), line(c, "vent", "any", "this is no fun"), line(c, "ack", "any", "okay", part="whole"),
        line(c, "ack", "to/hold", "I'll wait", part="whole"), line(c, "ack", "to/refuse", "that's a pity", part="whole"), line(c, "push_back", "any", "please look once more", part="whole"),
        line(c, "accept", "any", "yes, do that", part="whole"), line(c, "decline", "any", "no, not that", part="whole"), line(c, "thank", "any", "thank you", part="whole"),
        line(c, "goodbye", "any", "bye", part="whole"), line(c, "red_herring", "red_herring", "it rained all week"),
        line(a, "greet", "any", "Hello {name}, {agent} here."), line(a, "ask_order", "any", "What is the order number?"), line(a, "ask_detail", "any", "What's wrong with it?"),
        line(a, "ask_detail", "any", "Has it been used yet?"), line(a, "ask_photo", "any", "Can you send a photo?"), line(a, "hold", "any", "One moment."),
        line(a, "hold", "found", "I found it."), line(a, "hold", "back", "I'm back."), line(a, "hold", "nophoto", "Never mind the photo."), line(a, "empathise", "any", "I'm sorry to hear it."),
        line(a, "explain_policy", "any", "You have thirty days."), line(a, "offer_refund", "any", "Shall I refund it?"), line(a, "offer_exchange", "any", "Shall I send another?"),
        line(a, "offer_refund", "after_decline", "A refund, then?"), line(a, "offer_exchange", "after_decline", "Another one, then?"),
        line(a, "refuse", "any", "I can't take it back."), line(a, "refuse", "again", "It's still no."), line(a, "refuse", "above", "My lead says no too."),
        line(a, "escalate", "any", "I'll ask my lead."), line(a, "confirm", "outcome/refund", "The refund is on its way."), line(a, "confirm", "outcome/exchange", "The new one is on its way."),
        line(a, "confirm", "outcome/label", "The label is in your email."), line(a, "confirm", "outcome/escalated", "My lead will write to you."), line(a, "confirm", "found", "Got the order."),
        line(a, "confirm", "else", "Anything else?"), line(a, "close", "any", "Take care."),
    ]
    return [x for x in lines if x["act"] != "red_herring"]


def small_brief(rng, number=0, **more):
    brief = make_brief(rng, number, [person(rng, number)], topic="regret", channel="chat")
    brief.tells, brief.refundable, brief.denial, brief.agent.habits = [], True, None, []
    for name, value in more.items():
        setattr(brief, name, value)
    return brief


def test_a_small_bank_is_enough_for_a_conversation():
    texts = Counter()
    for i in range(60):
        rng = random.Random(i)
        talk = converse(small_brief(rng, i), Bank(small_bank()), rng)
        assert talk.outcome in ("refunded", "replaced") and talk.states[-1] == "closed"
        texts.update(m.text for m in talk.messages)
    assert len(texts) > 20


def test_an_act_without_any_line_is_an_error():
    short = [x for x in small_bank() if not x["act"].startswith("offer_")]
    with pytest.raises(BankError, match="no line for agent 'offer_"):
        for i in range(20):
            rng = random.Random(i)
            converse(small_brief(rng, i), Bank(short), rng)


def test_a_tell_without_a_line_is_an_error():
    rng = random.Random(1)
    with pytest.raises(BankError, match="give_circumstance"):
        converse(small_brief(rng, tells=[("tall", "now")]), Bank(small_bank()), rng)


def test_unknown_keys_in_a_line_are_an_error():
    with pytest.raises(BankError, match="surprise"):
        Bank([line("customer", "greet", "any", "hello", surprise=1)])


# --- whole conversations -------------------------------------------------------------------------------------------------

def test_the_chains_are_followed():
    """Every move is drawn from its row, so within each row the moves must look like the sum of the rows that were expected."""
    for name, tally in many()[1].items():
        result = tally.compare()
        assert not result.impossible, name
        assert result.p > 1e-4, (name, result.where, result.gap, result.p)


def test_the_same_seed_gives_the_same_conversation():
    runs = [[t for _, t in talks(60, 3, Bank.load())] for _ in range(2)]
    assert runs[0] == runs[1]
    assert runs[0] != [t for _, t in talks(60, 4, Bank.load())]


def test_everything_to_be_told_is_told():
    places = Counter()
    for brief, talk in many()[0]:
        told = [(kind, how) for kind, how, _ in talk.told if how != "near_miss"]
        assert sorted(told) == sorted(brief.tells), brief.conversation_id
        own = {c.kind for c in brief.person.circumstances}
        assert not own & {kind for kind, how, _ in talk.told if how == "near_miss"}
        for kind, how, at in talk.told:
            assert talk.messages[at].who == "customer"
            if how == "photo":
                assert talk.messages[at].photos == [brief.photo.photo_id]
                assert not [k for k, h, _ in talk.told if k == kind and h != "photo"]
            elif how == "now":
                places[min(9, 10 * at // len(talk.messages))] += 1
    assert len(places) >= 8 and max(places.values()) < .5 * places.total()


def test_agents_never_bring_up_what_they_were_not_told():
    for brief, talk in many()[0]:
        about = plants(brief.product["title"]) | plants(spoken_name(brief.product))
        known = set()
        for i, message in enumerate(talk.messages):
            if message.who == "agent" and not known:  # after a tell, its own noun may name another kind too: "what latex does to your skin"
                assert plants(message.text) <= about, message.text
            known |= {kind for kind, how, at in talk.told if at == i and how in ("now", "ended")}


def test_the_noise_does_not_know_whether_something_matters():
    """Red herrings are as frequent with something to tell as without."""
    bank, rate = Bank.load(), {}
    for tells in (True, False):
        rng, near, n = random.Random(5), 0, 500
        people = [person(rng, i) for i in range(80)]
        for i in range(n):
            brief = make_brief(rng, i, people, topic="regret")
            kind = brief.person.circumstances[0].kind
            brief.tells = [(kind, "now")] if tells else []
            near += any(how == "near_miss" for _, how, _ in converse(brief, bank, rng).told)
        rate[tells] = near / n
    assert .03 < rate[False] and abs(rate[True] - rate[False]) < .07


def test_conversations_make_sense():
    for brief, talk in many()[0]:
        acts = [act for m in talk.messages for act in m.act.split("+")]
        assert talk.states[0] == "opened" and talk.states[-1] == ("escalated" if talk.outcome == "escalated" else "closed") and set(talk.states) <= set(CASE_STATES) | set(CASE.states)
        assert all(a.at <= b.at for a, b in zip(talk.messages, talk.messages[1:], strict=False))
        assert "close" in acts and acts.count("state_problem") == 1 and 0 <= talk.satisfaction <= 1
        if not brief.refundable:
            assert settlement(talk) in ("refused", None) and not {"accept", "offer_refund", "offer_exchange", "offer_credit"} & set(acts)
        if "refuse" in acts and talk.outcome == "refunded":
            assert "escalate" in acts[acts.index("refuse"):] or acts.index("refuse") > acts.index("offer_refund")
        if talk.outcome in ("refunded", "replaced") and brief.topic != "refund_dispute" and brief.channel != "email":
            assert "accept" in acts and acts.index("accept") < len(acts) - 1 - acts[::-1].index("confirm")
        for before, after in zip(talk.messages, talk.messages[1:], strict=False):
            if before.who == "agent" and "ask_order" in before.act.split("+")[-1:]:
                assert after.who == "customer" and "answer" in after.act, (brief.conversation_id, before.text, after.text)


HIDDEN = re.compile(r"[{}]|\w_\w|\b(red herring|misfit|near miss|clash)\b|\bNone\b| [,.;](?!\.)|(?<!\.)\.\.(?!\.)|  ")


def test_nothing_hidden_shows_in_the_text():
    kinds = set(load_circumstances())
    acts = {act[2:] for act in ACTS}
    for brief, talk in many()[0]:
        for m in talk.messages:
            text = m.text.replace(brief.product["title"], "Item").replace("Hollis & Finch", "Store")
            assert not HIDDEN.search(text), m.text
            assert not (kinds | acts) & {w for w in re.findall(r"\w+_\w+", text)}, m.text
            assert m.text.strip() and set(m.act.split("+")) <= acts and m.mood in MOODS
            assert not m.photos or brief.channel != "phone" or "\n" in m.text  # by mail after the call


def test_nobody_says_the_same_thing_twice():
    repeated = 0
    for _, talk in many()[0]:
        said = Counter(s for m in talk.messages for s in set(re.split(r"(?<=[.!?])\s+|\n+", re.split(r"\n\n\w+ wrote on", m.text)[0])) if len(s.split()) > 4)
        repeated += any(n > 1 for n in said.values())
    assert repeated <= 8


def test_every_question_of_an_agent_has_an_answer():
    bank = setup()[0]
    for topic, asks in ASKS.items():
        for ask in asks - {"told", "reason", "kind"}:
            assert bank.has("customer", "answer", f"to/ask_detail/{ask}"), (topic, ask)


def test_lengths():
    words, turns = {c: [] for c in CHANNELS}, {c: [] for c in CHANNELS}
    for brief, talk in many()[0]:
        words[brief.channel].append(sum(len(m.text.split()) for m in talk.messages))
        turns[brief.channel].append(len(talk.messages))
    middle = {c: sorted(x)[len(x) // 2] for c, x in turns.items()}
    assert 16 <= middle["chat"] <= 26 and 16 <= middle["phone"] <= 30 and 3 <= middle["email"] <= 8
    together = sorted(w for x in words.values() for w in x)
    assert 180 <= together[len(together) // 2] <= 290 and together[-1] <= 700


# --- noise ---------------------------------------------------------------------------------------------------------------

def test_noise_leaves_the_facts_alone():
    text = "The order number is O12345678 and I paid $24.99 on July 12 for the one in 9.5. I can't use it, because I'm not able to lift it. Is it 30 days?"
    facts = re.compile(r"O\d+|\$[\d.]+|\b\d[\d.]*\b|\b(?:not|cant|July)\b")

    def kept(t):
        return [f.rstrip(".") for f in facts.findall(t.replace("'", ""))]  # "cant" still says no

    rng, changed = random.Random(1), 0
    for noise in (lambda t: mistype(t, rng, 1.0), lambda t: hear(t, rng, 1.0)):
        for _ in range(400):
            noisy = noise(text)
            changed += noisy != text
            assert kept(noisy) == kept(text), noisy
    assert changed > 300


def test_words_are_fitted_to_the_item():
    assert is_plural("wireless earbuds") and not is_plural("dress")
    assert fill("this {item} doesn't work", {"item": "wool socks"}) == "these wool socks don't work"
    assert fill("a {item} in a {size}", {"item": "umbrella", "size": "XL"}) == "an umbrella in an XL"
    assert attach("by the way,", "It rained") == "by the way, it rained"


def test_the_defects_a_picture_may_show_can_all_be_told():
    bank, products, _, _ = setup()
    found = Counter()
    for product in products:
        for defect in bank.defects(product.store):
            found[defect] += 1
    assert len(found) >= 8 and sum(bool(bank.defects(p.store)) for p in products) > .8 * len(products)
