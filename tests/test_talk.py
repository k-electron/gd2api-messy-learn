"""The dialogue engine: a small bank for how lines are chosen, and the real bank for what whole conversations are like."""

import random
import re
from collections import Counter
from dataclasses import fields, replace
from datetime import date, datetime, timedelta
from functools import cache

import pytest
from talk_checks import breaks

from gd2.shop import talk as talk_module
from gd2.shop.build import load_agents
from gd2.shop.goods import clashes, load_catalogue, load_circumstances, safe_for, unclear_for
from gd2.shop.markov import Tally
from gd2.shop.phrases import (
    Bank,
    BankError,
    attach,
    fill,
    is_plural,
    plants,
    spoken_name,
    time_needed,
)
from gd2.shop.suggest import CLAIMS, offers, verdict
from gd2.shop.talk import ACTS, ASKS, CASE, OUR_FAULT, converse, hear, mistype, settlement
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
    reasons = ["window", "final_sale"] + ["incomplete"] * (topic not in OUR_FAULT) + ["customer_damage"] * (topic in ("defect", "not_as_described", "regret", "clash"))
    if topic not in ("defect", "not_as_described", "late", "spare"):
        reasons.append("hygiene" if product.category == "Beauty & Health" else "opened_food" if product.category == "Grocery & Household" else "worn")
    return rng.choice(reasons)


def make_brief(rng, number, people, topic=None, channel=None, deny=False):
    bank, products, clashing, agents = setup()
    kinds = load_circumstances()
    p, topic, channel, tells, photo = rng.choice(people), topic or rng.choice(TOPICS[:10] if deny else TOPICS), channel or rng.choice(CHANNELS), {}, None
    p = replace(p, circumstances=list(p.circumstances))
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
        line(c, "give_detail", "any", "I only opened it"), line(c, "give_detail", "regret", "it was a whim"), line(c, "give_detail", "regret", "I have one like it"),
        line(c, "answer", "to/ask_order", "it's {order_id}", part="whole"), line(c, "answer", "to/ask_detail", "nothing is wrong with it", part="whole"),
        line(c, "answer", "to/yes", "yes, that's right", part="whole"), line(c, "answer", "no_more", "no, that's everything", part="whole"),
        line(c, "answer", "nophoto", "I can't take one now", part="whole"), line(c, "vent", "any", "this is no fun"), line(c, "ack", "any", "okay", part="whole"),
        line(c, "ack", "any", "I see", part="whole"), line(c, "ack", "any", "good to know", part="whole"), line(c, "ack", "any", "all right", part="whole"),
        line(c, "ack", "to/hold", "I'll wait", part="whole"), line(c, "ack", "to/refuse", "that's a pity", part="whole"), line(c, "push_back", "any", "please look once more", part="whole"),
        line(c, "accept", "any", "yes, do that", part="whole"), line(c, "decline", "any", "no, not that", part="whole"), line(c, "decline", "to/offer_credit", "no credit, please", part="whole"), line(c, "thank", "any", "thank you", part="whole"),
        line(c, "goodbye", "any", "bye", part="whole"),
        line(c, "ask_policy", "any", "How many days do I have?"), line(c, "ask_policy", "any", "Is there a warranty on it?"), line(a, "explain_policy", "to/ask_policy/warranty", "One year."),
        line(a, "explain_policy", "any", "It is thirty days."), line(a, "explain_policy", "any", "Thirty days from delivery."),
        line(c, "give_detail", "red_herring", "it rained all week"), line(c, "give_detail", "red_herring", "the bus was late"), line(c, "give_detail", "red_herring", "my team lost"),
        line(a, "greet", "any", "Hello {name}, {agent} here."), line(a, "ask_order", "any", "What is the order number?"), line(a, "ask_detail", "any", "What's wrong with it?"),
        line(a, "ask_detail", "any", "Has it been used yet?"), line(a, "ask_photo", "any", "Can you send a photo?"), line(a, "hold", "any", "One moment."),
        line(a, "hold", "found", "I found it."), line(a, "hold", "back", "I'm back."), line(a, "hold", "nophoto", "Never mind the photo."), line(a, "empathise", "any", "I'm sorry to hear it."),
        line(a, "explain_policy", "any", "You have thirty days."), line(a, "offer_refund", "any", "Shall I refund it?"), line(a, "offer_exchange", "any", "Shall I send another?"),
        line(a, "offer_refund", "after_decline", "A refund, then?"), line(a, "offer_exchange", "after_decline", "Another one, then?"),
        line(a, "refuse", "any", "I can't take it back."), line(a, "refuse", "again", "It's still no."), line(a, "refuse", "above", "My lead says no too."),
        line(a, "escalate", "any", "I'll ask my lead."), line(a, "confirm", "outcome/refund", "The refund comes when it is here."), line(a, "confirm", "outcome/exchange", "The new one goes out when yours is here."),
        line(a, "confirm", "outcome/label", "The label is in your email."), line(a, "confirm", "outcome/send_by", "You have thirty days to send it."),
        line(a, "confirm", "outcome/send_by_bulky", "They come within thirty days."), line(c, "ask_policy", "approved", "How long do I have to send it?"), line(a, "explain_policy", "to/ask_policy/send_by", "Thirty days."),
        line(a, "confirm", "outcome/escalated", "My lead will write to you."), line(a, "confirm", "found", "Got the order."),
        line(a, "confirm", "else", "Anything else?"),
        line(a, "offer_credit", "any", "Shall I give you store credit?"), line(a, "offer_credit", "after_decline", "Store credit, then?"),
        line(a, "confirm", "outcome/credit", "The credit is added when it is here."), line(a, "advise", "regret", "Sleep on it next time."), line(a, "close", "any", "Take care."),
    ]
    return lines


def small_brief(rng, number=0, **more):
    brief = make_brief(rng, number, [person(rng, number)], topic="regret", channel="chat")
    brief.tells, brief.refundable, brief.denial, brief.agent.habits = [], True, None, []
    for name, value in more.items():
        setattr(brief, name, value)
    return brief


def test_a_small_bank_is_enough_for_a_conversation():
    texts = Counter()
    for i in range(200):
        rng = random.Random(i)
        talk = converse(small_brief(rng, i), Bank(small_bank()), rng)
        assert talk.outcome == "approved" and settlement(talk) in ("refunded", "replaced", "store_credit") and talk.states[-1] == "closed"
        texts.update(m.text for m in talk.messages)
    assert len(texts) > 20


def test_an_act_without_any_line_is_an_error():
    short = [x for x in small_bank() if x["act"] != "close"]
    with pytest.raises(BankError, match="no line for agent 'close'"):
        for i in range(20):
            rng = random.Random(i)
            converse(small_brief(rng, i), Bank(short), rng)


def test_a_missing_line_never_stops_a_shop(caplog):
    """The reason cannot be told, so the talk does without it, does not claim that it was told, and the log says so."""
    rng = random.Random(1)
    product, kinds = setup()[2][0]
    talk = converse(small_brief(rng, tells=[(kinds[0], "now")], true_cause="clash", product=dict(product.store), order=small_brief(rng).order | {"size": None}), Bank(small_bank()), rng)
    assert talk.messages and not talk.told
    assert "without the tells" in caplog.text and "give_circumstance" in caplog.text


def test_there_are_words_enough(caplog):
    """The real bank needs no second try more than once in hundreds of talks, and never leaves out a tell."""
    many.__wrapped__()
    assert "without the tells" not in caplog.text and len(caplog.records) <= 3, caplog.text


def test_nobody_tells_of_a_week_with_something_that_came_yesterday():
    week, plain = "it started acting up after about a week", "it hums and nothing happens"
    assert time_needed("customer", week) == 8 and not time_needed("customer", plain) and not time_needed("agent", week)
    rng, bank, people = random.Random(5), Bank.load(), [person(random.Random(i), i) for i in range(30)]
    for i in range(240):
        brief = make_brief(rng, i, people, topic=("defect", "not_as_described", "regret", "misfit_small")[i % 4])
        if brief.denial == "window":
            continue
        brief.order["ordered_at"], brief.order["delivered_at"] = ((brief.started_at - timedelta(days=d)).isoformat() for d in (4, i // 4 % 2))
        texts = [m.text for m in converse(brief, bank, rng).messages if m.who == "customer"]
        assert max(time_needed("customer", x) for x in texts) <= 1, texts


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
        told = {(kind, how) for kind, how, _ in talk.told if how != "near_miss"}  # when pleading, they may come back to it
        assert told <= set(brief.tells), brief.conversation_id  # what has nothing to do with the matter mostly stays unsaid
        if brief.true_cause == "clash":
            assert told or not brief.tells, brief.conversation_id
        own = {c.kind for c in brief.person.circumstances}
        assert not own & {kind for kind, how, _ in talk.told if how == "near_miss"}
        for kind, how, at in talk.told:
            assert talk.messages[at].who == "customer"
            if how == "photo":
                assert talk.messages[at].photos == [brief.photo.photo_id]
                assert not [k for k, h, _ in talk.told if k == kind and h != "photo"]
            elif how == "now" and brief.channel != "email":  # a letter says it all at once
                places[min(9, 10 * at // len(talk.messages))] += 1
    assert len(places) >= 8 and max(places.values()) < .5 * places.total()


FACTUAL = re.compile(  # what the page says about the thing itself, not about the person
    r"not plastic|synthetic|\b(need|no|then) (a )?drill|scented|\bno (scent|perfume)|fragrance[- ]free|listed scent|getting a baby used", re.IGNORECASE)


def test_agents_never_bring_up_what_they_were_not_told():
    for brief, talk in many()[0]:
        listing = [*(brief.product.get("details") or ()), *(f"{k}: {v}" for k, v in (brief.product.get("attributes") or {}).items())]  # they may read it out
        about = plants(brief.product["title"]) | plants(spoken_name(brief.product)) | {kind for entry in listing for kind in plants(entry)}
        known = set()
        for i, message in enumerate(talk.messages):
            if message.who == "agent" and not known:  # after a tell, its own noun may name another kind too: "what latex does to your skin"
                text = re.sub(r'"[^"]*"|(?<= )[Tt]he [A-Z].*?, \$', "", message.text) if "advise" in message.act else message.text  # name and listing of another product they asked for
                assert plants(text) <= about or brief.topic == "advice" and FACTUAL.search(message.text), message.text
            known |= {kind for kind, how, at in talk.told if at == i and how in ("now", "ended", "near_miss")}


def test_the_noise_does_not_know_whether_something_matters():
    """Red herrings are as frequent with something to tell as without. Measured where there are enough of them: in returns they are too rare (under 1%) to compare."""
    bank, rate = Bank.load(), {}
    for topic, tells in (("delivery", True), ("delivery", False), ("regret", True), ("regret", False)):
        rng, near, n = random.Random(5), 0, 1200
        people = [person(rng, i) for i in range(80)]
        for i in range(n):
            brief = make_brief(rng, i, people, topic=topic)
            kind = brief.person.circumstances[0].kind
            brief.tells = [(kind, "now")] if tells else []
            near += any(how == "near_miss" for _, how, _ in converse(brief, bank, rng).told)
        rate[topic, tells] = near / n
    assert rate["delivery", False] > .02 and abs(rate["delivery", True] - rate["delivery", False]) < .03, rate
    assert abs(rate["regret", True] - rate["regret", False]) < .015, rate


def test_conversations_make_sense():
    for brief, talk in many()[0]:
        acts = [act for m in talk.messages for act in m.act.split("+")]
        assert talk.states[0] == "opened" and talk.states[-1] == ("escalated" if talk.outcome == "escalated" else "closed") and set(talk.states) <= set(CASE_STATES) | set(CASE.states)
        assert all(a.at <= b.at for a, b in zip(talk.messages, talk.messages[1:], strict=False))
        assert "close" in acts and acts.count("state_problem") == 1 and 0 <= talk.satisfaction <= 1
        if brief.denial:
            assert talk.outcome in ("refused", "escalated") and settlement(talk) in ("refused", None)
            assert "refuse" in acts and not {"offer_refund", "offer_exchange"} & set(acts) and not {"approved", "refunded", "replaced"} & set(talk.states)
        elif brief.topic not in ("advice", "delivery", "refund_dispute"):
            assert talk.outcome == "approved" and "approved" in talk.states and "refunded" not in talk.states and settlement(talk) in ("refunded", "replaced", "store_credit")
        if "refuse" in acts and talk.outcome in ("approved", "refunded"):
            assert "escalate" in acts[acts.index("refuse"):]
        if talk.outcome == "approved" and brief.channel != "email":
            assert "confirm" in acts and ("accept" not in acts or acts.index("accept") < len(acts) - 1 - acts[::-1].index("confirm"))
        for before, after in zip(talk.messages, talk.messages[1:], strict=False):
            if before.who == "agent" and "ask_order" in before.act.split("+")[-1:]:
                assert after.who == "customer" and "answer" in after.act, (brief.conversation_id, before.text, after.text)


# --- approved, and perhaps never sent ---------------------------------------------------------------------------------------

TOO_EARLY = re.compile(  # it comes once the item is back, and nobody in the conversation can know whether it will be
    r"went through(?! it| this)|in the works|ships? (today|tomorrow|now|first)|(shipped|sent|goes) out (today|tomorrow|already)|available now|have it today|been (ordered|shipped|credited|refunded)"
    r"|(refund|credit|money|replacement|new one)('s| is| has been) (on (its|the) way|on your account|in\b(?!, and| order)|on there|out|done|submitted|completed|ordered)"
    r"|(refund|credit|money|replacement|new one|exchange) has been (issued|sent|added|processed|completed)"
    r"|(issued|processed|sent|released) (your|the) (refund|money|credit|replacement)|refunded you|swapped\.|i've (refunded|credited|shipped|(added|sent) (you )?(the|your|a) (credit|refund|money|new|replacement))|hang on to the old"
    r"|before (you send|the old one)|(?<!'ll )\b(got|have|see) (my|the) (money|refund|credit)|thank(s| you) for the (refund|money|credit|new one)|(decided|going) to keep it"
    r"|(credit|refund|money|replacement).* (right away|at once)|not there in a week", re.IGNORECASE)
AFTER_ALL = re.compile(r"return went through", re.IGNORECASE)


def test_an_approval_holds_whether_or_not_the_item_is_sent():
    seen, approved, styles = Counter(), [(b, t) for b, t in many()[0] if t.outcome == "approved"], set()
    for brief, talk in approved:
        for m in talk.messages:
            if m.who == "agent" and "ask_detail" not in m.act or "thank" in m.act or "goodbye" in m.act:
                # a customer's "when would I see the money?" asks about later and claims nothing; what they state is still checked
                said = m.text if m.who == "agent" else re.sub(r"[^.!?\n]*\?", "", m.text)
                assert not TOO_EARLY.search(AFTER_ALL.sub("", said)), (brief.conversation_id, m.act, m.text)
            seen["deadline"] += m.who == "agent" and bool(re.search(r"(30|thirty) days?\b.*(send|mail|label|drop|today|approval)|(send|ship|label|drop|mail|pickup|approval).*(30|thirty)", m.text))
            if m.who == "agent" and re.search(r"label.*(30|thirty)", m.text):
                styles.add(brief.agent.style)
        seen[settlement(talk)] += 1
    assert .15 < seen["deadline"] / len(approved) < .6 and len(styles) == 6, seen
    assert all(seen[form] > 5 for form in ("refunded", "replaced", "store_credit")), seen


def test_no_line_of_an_approval_comes_too_early():
    for line in Bank.load().lines:
        if line.who == "agent" and (line.act.startswith("offer_") and line.topic not in ("refund_dispute", "delivery") and not line.topic.startswith("denied")
                                    or line.topic in ("outcome/refund", "outcome/exchange", "outcome/credit", "outcome/label", "outcome/send_by", "policy/refund_time", "policy/bulky")):
            assert not TOO_EARLY.search(AFTER_ALL.sub("", line.text)), (line.act, line.topic, line.text)


# --- denied returns ------------------------------------------------------------------------------------------------------

HOPES = (  # what an agent must not say if the answer is going to be no, or while nobody knows which order it is
    "that's what the return window's for", "no harm done", "no need to explain yourself", "no problem at all", "i think it's an easy one", "let's get it fixed", "let's fix it",
    "we'll sort it", "on us to sort out", "would like to make it right", "we'll keep it simple", "happy to take it back", "you're fine", "we're good", "you don't need a reason",
    "you get your money", "you are entitled to", "no quiz at the end", "good news is", "get you fixed up", "the label's prepaid", "i email you a label", "same card you used")


@cache
def denied():
    return list(talks(700, 21, Bank.load(), deny=True))


def spoken(wanted):
    """Texts of the bank by the last part of their topic, as they appear in a message, and only where nothing has to be filled in."""
    texts = {}
    for item in Bank.load().lines:
        if wanted(item) and not item.slots:
            texts.setdefault(item.topic.split("/")[-1], set()).add(item.text.rstrip(".").lower())
    return texts


def before_no(talk):
    """What the agent said before the first refusal."""
    first = next(i for i, m in enumerate(talk.messages) if "refuse" in m.act.split("+"))
    return [m.text.lower() for m in talk.messages[:first + 1] if m.who == "agent"]


def test_no_false_hopes():
    for brief, talk in denied():
        for text in before_no(talk):
            assert not [h for h in HOPES if h in text], (brief.conversation_id, brief.denial, text)
    for brief, talk in many()[0]:
        if brief.topic == "delivery":  # "let's fix it before it goes anywhere" is about the address
            continue
        acts = [m.act.split("+") for m in talk.messages]
        if (asked := next((i for i, a in enumerate(acts) if "ask_order" in a), None)) is not None:
            for m, act in zip(talk.messages[:asked], acts, strict=False):
                assert m.who == "customer" or "explain_policy" in act or not [h for h in HOPES if h in m.text.lower()], m.text


def test_nobody_asks_for_a_number_that_is_on_the_page():
    for brief, talk in denied():
        asked = next((i for i, m in enumerate(talk.messages) if "ask_order" in m.act.split("+")), 0)
        assert not any(brief.order["order_id"] in m.text for m in talk.messages[:asked]) or brief.channel != "email", brief.conversation_id


def test_the_rule_that_is_named_fits_the_reason():
    rules, named = spoken(lambda x: x.who == "agent" and x.act in ("explain_policy", "refuse") and x.topic.startswith("policy/")), Counter()
    for brief, talk in denied():
        if brief.channel == "phone":  # the transcript is not exact
            continue
        said = [m.text.lower() for m in talk.messages if m.who == "agent"]
        for reason in DENIALS:
            hit = any(rule in text for text in said for rule in rules[reason])
            named[reason == brief.denial] += hit
            assert not hit or reason == brief.denial, (brief.conversation_id, brief.denial, reason)
        if brief.denial == "worn" and brief.product["category"] in ("Home & Kitchen", "Garden, DIY & Car"):
            assert not [text for text in said if re.search(r"\b(unworn|unwashed|living room|toe)\b", text)]
    assert named[True] > 200


def test_the_agent_finds_out_what_the_rule_turns_on():
    known = spoken(lambda x: x.act in ("ask_detail", "answer", "give_detail") and x.topic.startswith("denied/"))
    checked = 0
    for brief, talk in denied():
        if brief.channel == "phone" or brief.denial in ("window", "final_sale") or brief.person.typing > .15:
            continue
        text = " ".join(m.text.lower() for m in talk.messages)
        checked += 1
        assert any(t in text for t in known[brief.denial]), brief.conversation_id
    assert checked > 25


def test_the_dates_of_a_late_request_agree():
    for brief, talk in denied():
        if brief.denial == "window":
            ordered = datetime.fromisoformat(str(brief.order["ordered_at"])).date()
            days = {int(n) - (m.at.date() - brief.started_at.date()).days for m in talk.messages if m.who == "agent" for n in re.findall(r"\b(\d\d) days", m.text.split(" wrote on ")[0]) if int(n) > 30}
            assert len(days) <= 1 and all(n < (brief.started_at.date() - ordered).days for n in days), days


def test_people_take_a_no_in_different_ways():
    n, seen = len(denied()), Counter()  # "advise" is a tip about the item, or the answer to a question about another one
    for _, talk in denied():
        seen.update({act for m in talk.messages for act in m.act.split("+")})
        seen["told again"] += len(talk.told) > len({(kind, how) for kind, how, _ in talk.told})
    for act, low, high in (("push_back", .3, .7), ("escalate", .08, .35), ("advise", .15, .75), ("told again", .008, .15)):
        assert low < seen[act] / n < high, (act, seen[act] / n)


def test_a_denial_must_fit_the_brief():
    rng, bank = random.Random(1), Bank.load()
    brief = make_brief(rng, 1, [person(rng, 1)], topic="regret", deny="worn")
    for refundable, denial in ((True, "worn"), (False, None), (False, "bad mood"), (False, "window")):  # ordered too recently for the last
        brief.refundable, brief.denial = refundable, denial
        with pytest.raises(ValueError, match="denia|denied"):
            converse(brief, bank, rng)


HIDDEN = re.compile(r"[{}]|\w_\w|\b(red herring|misfit|near miss|clash)\b|\bNone\b(?!, sorry)| [,.;](?!\.)|(?<!\.)\.\.(?!\.)|  ")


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


# --- what follows from what: conditions, open questions, facts, repetition -------------------------------------------------

DISPUTES = {  # words that belong to one kind of trouble with a refund only
    "late": r"refund hasn't turned up|haven't seen the refund|hide and seek|take this long|got stuck in the queue|wasn't triggered|had not been released|not (yet )?been registered|hasn't been checked in|nothing (back so far|yet)",
    "short": r"less than the|a little short|less than that back|deduction|off a refund|took the shipping|in error\. the difference|cut the amount|express shipping charge|amount's right",
    "credit": r"store credit|taken the credit off|credit was all|the credit be changed"}


def test_a_refund_dispute_is_about_one_thing():
    """Not arrived, too little, or credit in place of money: opening, answers and outcome follow one of them."""
    kinds = Counter()
    for brief, talk in talks(400, 31, Bank.load(), topic="refund_dispute"):
        if brief.channel == "phone":  # the transcript is not exact
            continue
        text = " ".join(m.text.lower() for m in talk.messages)
        found = {kind for kind, words in DISPUTES.items() if re.search(words, text)}
        assert len(found) <= 1, (brief.conversation_id, found, text)
        kinds.update(found)
    assert set(kinds) == set(DISPUTES)


def test_every_line_of_a_dispute_that_names_a_kind_is_tagged():
    for item in Bank.load().lines:
        if item.topic.split("/")[-1] == "refund_dispute":
            for kind, words in DISPUTES.items():
                assert not re.search(words, item.text.lower()) or kind in dict(item.wants).get("refund", ()) or item.topic.startswith("to/ask_policy/"), (item.topic, item.text)


PROMISED = re.compile(  # money or a label promised, not a question ("would you rather have the money back?") and not a rule
    r"\bI('ll| will| am going to|'m going to|'ve| have) (now |just )?(refund(ed)?|approved?) (you|it|this|that|your|the)\b"
    r"|\bI('ll| will|'m| am|'ve| have) (now |just )?(sen[dt]|sending|email|emailing|emailed|issued?|issuing) (you )?(the |a |your )?(full |prepaid |return )*(refund|money|label|replacement)\b"
    r"|your (return|refund|exchange) is approved|you'll (get|have) (your|the) (money|refund)", re.IGNORECASE)


def test_nobody_promises_money_and_then_refuses():
    """"Would you rather have the money back?" is a question and no promise. "I'll refund you" is one."""
    assert PROMISED.search("Okay, I'll refund you.") and PROMISED.search("I've approved the return.") and not PROMISED.search("Would you rather have the money back?")
    for brief, talk in denied():
        if talk.outcome != "refused":
            continue
        for m in talk.messages:
            for sentence in re.split(r"(?<=[.!?])\s+|\n+", m.text) if m.who == "agent" else ():
                assert sentence.endswith("?") or not PROMISED.search(sentence) or "credit" in m.text, (brief.conversation_id, m.act, sentence)


def test_a_line_is_only_said_of_products_that_it_fits():
    bank, products, _, _ = setup()
    known = {}
    for item in bank.lines:
        if item.subs:
            known.setdefault(item.text, set()).update(item.subs)
    checked = 0
    for brief, talk in many()[0] + denied():
        if brief.channel != "chat" or brief.person.typing > .3:
            continue
        for m in talk.messages:
            for text in (t for t in (m.text, m.text.rstrip(".")) if t in known):
                checked += 1
                assert brief.product["subcategory"] in known[text], (brief.product["title"], text)
    assert checked


def test_no_agent_asks_the_same_thing_twice():
    asks = {}
    for item in Bank.load().lines:
        if item.act == "ask_detail" and item.who == "agent" and not item.slots:
            asks.setdefault(item.text.lower().rstrip("?."), item.asks)
    for brief, talk in many()[0]:
        asked = Counter(a for m in talk.messages if m.who == "agent" for s in re.split(r"(?<=[.!?])\s+|\n+", re.split(r"\n\n\w+ wrote on", m.text)[0]) for a in asks.get(s.lower().rstrip("?."), ()) or ())
        assert not [a for a, n in asked.items() if n > 1 and a not in ("told", "denial")], (brief.conversation_id, asked)


def test_a_question_about_a_product_is_answered_before_the_goodbye():
    for brief, talk in talks(250, 41, Bank.load(), topic="advice"):
        acts = [(m.who, act) for m in talk.messages for act in m.act.split("+")]
        questions = [i for i, (who, act) in enumerate(acts) if who == "customer" and act in ("state_problem", "ask")]
        answered = [i for i, (who, act) in enumerate(acts) if who == "agent" and act in ("explain_policy", "advise", "answer", "escalate", "refuse")]
        assert questions and answered and answered[-1] > questions[-1], (brief.conversation_id, acts)


def test_damage_is_not_refused_before_somebody_has_said_how_it_came():
    """The verdict rests on a fact that is on the page."""
    said = 0
    for brief, talk in talks(250, 51, Bank.load(), deny="customer_damage", topic="defect"):
        acts = [(m.who, act) for m in talk.messages for act in m.act.split("+")]
        no = next(i for i, (_, act) in enumerate(acts) if act == "refuse")
        said += any(who == "customer" and act in ("answer", "give_detail", "state_problem") for who, act in acts[:no])
    assert said == 250


def test_there_is_one_goodbye_and_nothing_about_oneself_after_it():
    for brief, talk in many()[0]:
        acts = [(m.who, act) for m in talk.messages for act in m.act.split("+")]
        assert acts.count(("agent", "close")) == 1, (brief.conversation_id, acts)
        i = next(i for i, m in enumerate(talk.messages) if "close" in m.act.split("+"))
        asked = brief.channel == "email" and "?" in talk.messages[i].text  # "anything for your notes?" in the last letter
        assert asked or ("customer", "give_circumstance") not in acts[acts.index(("agent", "close")):], (brief.conversation_id, acts)


def test_no_sentence_is_everywhere():
    """The bound for a sentence over 32 characters is 1.5% of all talks. A small sample needs some room."""
    found, n = Counter(), 0
    for _, talk in many()[0]:
        n += 1
        found.update({(m.who, s) for m in talk.messages for s in re.split(r"(?<=[.!?])\s+|\n+", re.split(r"\n\n\w+ wrote on", m.text)[0]) if len(s) > 32})
    assert found.most_common(1)[0][1] / n < .03, found.most_common(3)


def test_a_reader_finds_no_break():
    """One story, one verdict on what is known, answers to what was asked: see talk_checks.py. A run over 3,000 talks belongs to every change of the engine."""
    for brief, talk in many()[0]:
        assert not breaks(brief, talk), (brief.conversation_id, breaks(brief, talk))


def test_a_fact_and_small_talk_come_up_in_the_same_ways():
    """The way something is told (about this product, with a question about another, for the notes) must not say whether it matters."""
    routes = {"fact": Counter(), "small talk": Counter()}
    real, rng = talk_module._Conversation._place, random.Random(4)

    def spy(self, kind, how, taken=()):
        aside = real(self, kind, how, taken)
        routes["fact" if kind else "small talk"]["matter" if aside["place"] in ("open", "asked", "late") else aside["place"]] += 1
        return aside

    talk_module._Conversation._place = spy
    try:
        people = [person(rng, i) for i in range(100)]
        for i in range(700):
            brief = make_brief(rng, i, people)
            brief.tells = [(brief.person.circumstances[0].kind, "now")] if brief.topic != "clash" else brief.tells
            converse(brief, setup()[0], rng)
    finally:
        talk_module._Conversation._place = real
    share = {who: {route: n / c.total() for route, n in c.items()} for who, c in routes.items()}
    for route in ("matter", "side", "note"):
        assert abs(share["fact"][route] - share["small talk"][route]) < .12, share


def misplaced(n, seed):
    """The facts of a person that were told as the reason or as bearing on the product, and how many of them have nothing to do with it."""
    real, told, wrong = talk_module._Conversation._tell, 0, []

    def spy(self, act):
        nonlocal told
        found = real(self, act)
        line = found and found[1]
        if line and line.act == "give_circumstance" and line.link in (None, "matter", "reason", "aside"):
            kind, sku, size = line.topic.partition("/")[0], self.b.product["sku"], self.b.order.get("size")
            told += 1
            at_home = self.topic == "delivery" and line.on  # "nobody was home, I sleep in the day" is about the parcel
            if line.link == "aside" or not at_home and kind not in clashes(sku, size) | safe_for(sku, size) | unclear_for(sku, size):
                wrong.append((self.b.conversation_id, self.b.product["title"], line.text))
        return found

    talk_module._Conversation._tell = spy
    try:
        list(talks(n, seed, setup()[0]))
    finally:
        talk_module._Conversation._tell = real
    return told, wrong


def test_a_fact_told_as_a_reason_has_to_do_with_the_product():
    """No big head in the return of a cropped tank. A run over 5,000 talks belongs to every change of the engine."""
    told, wrong = misplaced(700, 23)
    assert told > 30 and not wrong, wrong[:5]


def test_a_need_is_held_against_the_page_of_the_product():
    """In advice the agent says whether the product suits what the customer told, as the rules have it, and quotes only what the page says."""
    kinds = load_circumstances()
    assert set(CLAIMS) | {"partner_vetoes", "orders_to_compare", "one_event"} == set(kinds)
    for p in random.Random(3).sample(setup()[1], 120):
        listing = [*p.listing.details, *map(str, p.listing.attributes.values())]
        for kind in kinds:
            found = verdict(p.sku, None, kind)
            of = {"clash": clashes, "safe": safe_for, "unclear": unclear_for}
            assert [sort for sort, rule in of.items() if kind in rule(p.sku, None)][:1] == [found.sort] * (found.sort != "open")
            assert not found.quote or any(found.quote == entry.rstrip(".") for entry in listing)
    real, judged = talk_module._Conversation._judge, Counter()

    def spy(self, kind, how):
        found = real(self, kind, how)
        page = " ".join([self.b.product["title"], *(self.b.product.get("details") or ()), *map(str, (self.b.product.get("attributes") or {}).values())])
        assert found, (kind, how, self.b.product["title"])
        assert how != "now" or all(q.lower() in page.lower() for q in re.findall(r'"([^"]+)"', found[0]))
        judged[how] += 1
        return found

    talk_module._Conversation._judge = spy
    try:
        rng = random.Random(29)
        people = [person(rng, i) for i in range(90)]
        for i in range(250):  # each of them has a need that the product meets, or does not
            brief = make_brief(rng, i, people, topic="advice")
            sku = brief.product["sku"]
            if near := sorted(clashes(sku) | safe_for(sku) | unclear_for(sku)):
                brief.tells = [(rng.choice(near), "now")]
                converse(brief, setup()[0], rng)
    finally:
        talk_module._Conversation._judge = real
    assert judged["now"] > 100


def test_against_a_no_people_say_what_speaks_for_them():
    """Whoever is refused, and cannot use the thing because of what they are or have at home, says so, whatever else the return is about."""
    rng, told, n, refused = random.Random(31), 0, 0, 0
    people = [person(rng, i) for i in range(60)]
    for i in range(160):
        brief = make_brief(rng, i, people, deny=True)
        if brief.topic != "clash" and (against := sorted(clashes(brief.product["sku"], brief.order["size"]))):
            brief.tells, n = [(rng.choice(against), "now")], n + 1
            talk = converse(brief, setup()[0], rng)
            told += bool(talk.told)
            refused += talk.outcome != "approved"
    assert n > 40 and told > .85 * n and refused == n


def test_a_picture_has_a_subject():
    bank = setup()[0]
    assert all(bank.has("customer", "give_circumstance", f"{k.id}/photo/subject") for k in load_circumstances().values() if k.photo)
    named = [m.act for brief, talk in many()[0] for m in talk.messages if m.photos and brief.photo.shows == "circumstance"]
    assert len(named) > 10


def test_the_photo_of_a_fault_is_named_only_as_the_fault_described():
    """No "it came apart", and then "I took a picture of the stain"."""
    real, seen = talk_module._Conversation._pick, []

    def spy(self, act, topics, *args, **more):
        line = real(self, act, topics, *args, **more)
        if line and line.topic.startswith("shown/"):
            seen.append((line.topic.removeprefix("shown/"), self.first_problem and self.first_problem.defect))
        return line

    talk_module._Conversation._pick = spy
    try:
        list(talks(500, 41, setup()[0], topic="defect"))
    finally:
        talk_module._Conversation._pick = real
    assert len(seen) > 10 and all(shown == told for shown, told in seen), seen


def test_nobody_stumbles_over_a_word_and_the_next():
    rng = random.Random(8)
    for _ in range(3000):
        assert not re.search(r"(Thank you, you|is, is it|for the, the box)", hear("Thank you for the box. So is it in the mail, and will you look?", rng, 1.6))


def test_a_question_about_something_else_says_nothing_about_later_orders():
    """A conversation is made from the brief, and a brief holds nothing that comes later."""
    allowed = {"conversation_id", "person", "agent", "channel", "started_at", "topic", "true_cause", "product", "order", "tells", "mood", "refundable", "denial",
               "photo", "seed", "gift", "before", "delivery", "compares", "condition", "remark"}  # remark: a circumstance of somebody else, drawn without regard to any order
    assert {f.name for f in fields(Brief)} <= allowed
    for item in Bank.load().lines:
        if item.who == "customer" and item.link == "side":
            assert item.goods, item.text


def test_the_answer_about_something_else_comes_from_a_listing_on_sale():
    day, shelf, answered = date(2025, 6, 1), load_catalogue(), 0
    for item in Bank.load().lines:
        if item.who != "customer" or item.link != "side":
            continue
        kind = item.topic if item.act == "give_circumstance" and "/" not in item.topic else None
        for o in offers(item.text, item.goods, kind, day):
            p, answered = shelf[o.sku], answered + 1
            assert p.on_sale(day) and p.subcategory in item.goods and o.thing in item.text.lower().replace(",", "")
            assert not o.detail or o.detail in p.listing.details
            assert kind is None or kind in safe_for(p)  # never something that would come back
    assert answered > 200


def test_few_ask_about_something_else_and_nobody_after_a_no():
    offered = lambda talk: any(m.who == "agent" and "advise" in m.act and re.search(r"[A-Z][\w'-]+,? .*\$\d", m.text) for m in talk.messages)  # only this answer names a price
    assert not [brief.conversation_id for brief, talk in denied() if offered(talk)]
    talks = [talk for _, talk in many()[0]]
    assert .01 < sum(map(offered, talks)) / len(talks) < .16


def test_nobody_mishears_a_word_for_another_on_the_phone():
    """The transcript stumbles, repeats and leaves out. It does not write "wood" for "would"."""
    text = "I would wait here, and then their whole order came by mail"
    for i in range(300):
        words_ = set(re.findall(r"[a-z]+", hear(text, random.Random(i), 1.0).lower()))
        assert not words_ & {"wood", "weight", "hear", "hole", "bin", "male", "than", "there"}


def test_the_reader_does_see_breaks():
    """The checker is worth something only if it finds what is put in on purpose."""
    brief, talk = next((b, t) for b, t in many()[0] if b.topic == "regret" and t.outcome == "approved" and b.channel == "chat")

    def with_(*said):
        """The same talk with two sentences put in after the first message of the customer."""
        first = next(i for i, m in enumerate(talk.messages) if m.who == "customer")
        new = [replace(talk.messages[first], who=who, text=text, act="answer" if who == "customer" else "confirm") for who, text in said]
        return {found[0] for found in breaks(brief, replace(talk, messages=[*talk.messages[: first + 1], *new, *talk.messages[first + 1 :]]))}

    assert "used and unused" in with_(("customer", "I didn't use it."), ("customer", "I used it twice."))
    assert "wrote down nothing" in with_(("customer", "Not a thing, you've been so kind."), ("agent", "It's in there."))
    assert "yes to no question" in with_(("agent", "The date is fine."), ("customer", "Yes, that's right."))
