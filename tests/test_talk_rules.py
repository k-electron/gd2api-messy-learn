"""Rules of a conversation that a reader of single talks would only see broken: days, one state, claims in a no, and remarks that must not be known by their form."""
import random
import re
from collections import Counter, defaultdict
from datetime import datetime, timedelta

import pytest
from test_talk import make_brief, many, person, setup

from gd2.shop import talk as talk_module
from gd2.shop.goods import clashes, load_circumstances, safe_for, unclear_for
from gd2.shop.talk import OPPOSITE, OUR_FAULT, converse

MONTHS = "January February March April May June July August September October November December".split()


def own(message):
    return re.split(r"\n\n\w+ wrote on", message.text)[0]


def on_day(rng, number, people, days, **fixed):
    """A brief about something that was delivered this many days ago."""
    brief = make_brief(rng, number, people, **fixed)
    brief.order |= {"ordered_at": (brief.started_at - timedelta(days=days + 4)).isoformat(), "delivered_at": (brief.started_at - timedelta(days=days)).isoformat()}
    return brief


def test_days_are_counted_on_the_day_of_writing():
    rng, said = random.Random(3), Counter()
    people = [person(rng, i) for i in range(30)]
    for i in range(120):
        brief = on_day(rng, i, people, 41, topic=rng.choice(("defect", "regret", "clash", "price")), channel="email", deny="window")
        for m in converse(brief, setup()[0], rng).messages:
            if m.who == "agent":
                for n in map(int, re.findall(r"\b([34]\d|5\d)(?= days\b)", own(m))):
                    if n != 30:
                        said["right" if n == (m.at.date() - brief.started_at.date()).days + 41 else "frozen"] += 1
    assert said["right"] > 30 and not said["frozen"], said


def test_who_wrote_in_time_is_not_refused_because_the_shop_was_slow():
    rng, waited = random.Random(4), 0
    people = [person(rng, i) for i in range(30)]
    for i in range(90):
        brief = on_day(rng, i, people, 29, topic=rng.choice(("defect", "regret", "clash", "misfit_small")), channel="email")
        if brief.denial:
            continue
        talk = converse(brief, setup()[0], rng)
        assert talk.outcome == "approved"
        wrote = f"{MONTHS[brief.started_at.month - 1]} {brief.started_at.day}"
        for m in talk.messages:
            if m.who == "agent" and (m.at.date() - brief.started_at.date()).days > 1:
                assert not re.search(r"still (inside|within) (the|your)|you're (well )?(inside|within)|plenty of time", own(m), re.I), m.text
                waited += wrote in own(m) and "in time" in m.text
    assert waited > 5


def test_a_missing_part_is_no_reason_against_something_faulty():
    rng = random.Random(5)
    for topic in sorted(OUR_FAULT):
        with pytest.raises(ValueError, match="part is gone"):
            converse(make_brief(rng, 1, [person(rng, 1)], topic=topic, deny="incomplete"), setup()[0], rng)


def test_packaging_never_decides_and_there_is_no_holiday_period():
    for line in setup()[0].lines:
        if "incomplete" in line.topic and line.who == "customer":
            assert not re.search(r"packag|cardboard|recycl|the box\b", line.text, re.I), line.text
        if line.who == "agent":
            assert not re.search(r"January 31|holiday (return|purchase|order)s?|(only|must|have to) .{0,30}original (packaging|box)", line.text, re.I) or "not required" in line.text, line.text


def test_a_complaint_is_answered_even_in_a_no():
    rng, seen = random.Random(6), Counter()
    people = [person(rng, i) for i in range(30)]
    for i in range(80):
        brief = make_brief(rng, i, people, topic=rng.choice(("defect", "not_as_described", "price", "late")), deny="window")
        acts = [act for m in converse(brief, setup()[0], rng).messages if m.who == "agent" for act in m.act.split("+")]
        seen["answered" if "explain_policy" in acts[acts.index("refuse"):] else "not"] += 1
    assert seen["answered"] == 80, seen


@pytest.fixture(scope="module")
def told():
    """What the customers of many talks say about themselves and others: sort, line, text with its lead."""
    real, out = talk_module._Conversation._tell, []

    def spy(self, act):
        near = next((a for a in self.asides if a["kind"] is None), None)
        found = real(self, act)
        if found and found[1] is not None and found[1].act in ("give_circumstance", "give_detail"):
            line = found[1]
            sort = ("near" if line.near else "small talk") if line.act == "give_detail" else "ended" if line.topic.endswith("/ended") else "now"
            if line.link in (None, "matter", "aside") and (line.act == "give_circumstance" or near):
                out.append((sort, line, found[0]))
        return found

    talk_module._Conversation._tell = spy
    try:
        rng = random.Random(77)
        people = [person(rng, i) for i in range(120)]
        for i in range(700):
            brief = make_brief(rng, i, people, topic="advice")
            sku = brief.product["sku"]
            if near := sorted(clashes(sku) | safe_for(sku) | unclear_for(sku)):
                kind = rng.choice(near)
                ways = ["now"] + ["ended"] * setup()[0].has("customer", "give_circumstance", f"{kind}/ended") + ["near"] * all(c.kind != kind for c in brief.person.circumstances)
                how = rng.choice(ways + ["nothing"])
                brief.tells, brief.remark = [(kind, how)] if how in ("now", "ended") else [], kind if how == "near" else None
            converse(brief, setup()[0], rng)
    finally:
        talk_module._Conversation._tell = real
    return out


def test_remarks_are_led_in_alike_whatever_they_are_worth(told):
    leads = [line.text.rstrip(",: ").lower() for line in setup()[0].lines if line.topic == "bridge"]
    rate = defaultdict(list)
    for sort, line, text in told:
        if not talk_module.LINKED.search(line.text) and not line.starts:
            rate[sort].append(any(text.lower().startswith(lead) for lead in leads))
    share = {sort: sum(x) / len(x) for sort, x in rate.items() if len(x) > 25}
    assert {"now", "ended", "near"} <= set(share) and max(share.values()) - min(share.values()) < .2, (share, {k: len(v) for k, v in rate.items()})


def test_what_is_over_comes_as_part_of_the_matter(told):
    over = [line for sort, line, _ in told if sort == "ended"]
    assert len(over) > 15 and sum(line.link == "matter" for line in over) > .8 * len(over)


def judgements(kinds_as):
    """What agents make of a need in advice talks, by whose it is. `kinds_as(kind)` gives the ways to tell it."""
    real, out = talk_module._Conversation._judge, defaultdict(dict)

    def spy(self, kind, how):
        found = real(self, kind, how)
        out[how][self.b.product["sku"], kind] = found[1].topic.split("/")[1]
        return found

    talk_module._Conversation._judge = spy
    try:
        rng = random.Random(41)
        people = [person(rng, i) for i in range(60)]
        for i in range(260):
            brief = make_brief(rng, i, people, topic="advice")
            sku = brief.product["sku"]
            if near := sorted(clashes(sku) | safe_for(sku) | unclear_for(sku)):
                kind = rng.choice(near)
                for brief.tells, brief.remark in kinds_as(kind):
                    if brief.remark and any(c.kind == kind for c in brief.person.circumstances):
                        continue
                    converse(brief, setup()[0], random.Random(i))
    finally:
        talk_module._Conversation._judge = real
    return out


def test_the_answer_depends_on_the_page_and_not_on_whose_need_it_is():
    """"The page doesn't say" for other people's needs and a verdict for the customer's own would give away who is who."""
    rule = {k for k in load_circumstances() if setup()[0].has("agent", "advise", f"verdict/rule/{k}")} | {"partner_vetoes"}
    out = judgements(lambda kind: (([(kind, "now")], None), ([], kind)))
    same = [(out["now"][at], out["near_miss"][at]) for at in out["now"].keys() & out["near_miss"].keys() if at[1] not in rule]
    said_before = {"unclear", "open"}  # an unclear entry is not read out twice, and who had read it out by then is chance
    assert len(same) > 25 and all(own == other or {own, other} == said_before for own, other in same), same
    assert sum(own != other for own, other in same) < .05 * len(same), same
    silent = {how: sum(v == "open" for (_, kind), v in found.items() if kind not in rule) / max(1, len(found)) for how, found in out.items()}
    assert abs(silent["now"] - silent["near_miss"]) < .04, silent


def test_who_changed_phones_is_advised_for_the_new_one():
    talk = object.__new__(talk_module._Conversation)
    assert set(OPPOSITE) == {"iphone_home", "android_home"} and all(OPPOSITE[OPPOSITE[k]] == k for k in OPPOSITE) and talk is not None
    out = judgements(lambda kind: (([(kind, "ended")], None),) if kind in OPPOSITE else ())
    for (sku, kind), verdict in out["ended"].items():
        new = OPPOSITE[kind]
        assert verdict == ("clash" if new in clashes(sku) else "safe" if new in safe_for(sku) else "unclear" if new in unclear_for(sku) else "open"), (sku, kind, verdict)


def test_words_about_a_fault_agree_with_the_photo_of_it(monkeypatch):
    """`size_off` is always drawn too small, `wrong_item` as another thing altogether. Words of another fault, or of a bigger item, must not go with such a picture."""
    bank, rng, said, shown = setup()[0], random.Random(8), defaultdict(set), Counter()
    heard = talk_module._Conversation._heard
    monkeypatch.setattr(talk_module._Conversation, "_heard", lambda self, line: (said[self.b.conversation_id].add(line), heard(self, line))[1])
    people = [person(rng, i) for i in range(30)]
    for i in range(400):
        brief = make_brief(rng, i, people, topic=rng.choice(("defect", "not_as_described")))
        if not brief.photo or brief.photo.shows != "defect":
            continue
        subject = brief.photo.subject
        converse(brief, bank, rng)
        told = [line for line in said[brief.conversation_id] if line.act in ("state_problem", "give_detail")]
        assert {line.defect for line in told} <= {None, subject}, (subject, [line.text for line in told])
        words = " ".join(line.text for line in told)
        assert subject != "size_off" or not re.search(r"a lot bigger than|more than that|wider than the", words), words
        assert subject != "wrong_item" or not re.search(r"another (shade|size|scent|flavor|style)|two (left|different)", words), words
        assert subject == "colour_off" or not re.search(r"not the color", words), words
        shown[subject] += 1
    assert shown["size_off"] and shown["wrong_item"] and shown.total() > 60, shown


def test_no_reply_quotes_a_field_name():
    """Over all products and all lines that read from their page: an attribute is quoted by its value."""
    lines, products = [l for l in setup()[0].lines if l.listing and l.who == "agent" and '"{' in l.text], [p.store for p in setup()[1]]
    seen = 0
    for store in products:
        attributes, title = store.get("attributes") or {}, store["title"].lower()
        listing = (*(store.get("details") or ()), *(f"{k}: {', '.join(map(str, v)) if isinstance(v, list) else v}" for k, v in attributes.items()), store["title"])
        reader = talk_module.Setting("plain", "chat", "calm", 2, {}, set(), 5, frozenset(), listing=listing)
        for line in lines:
            if line.subs and store["subcategory"] not in line.subs or line.fits and not any(word in title for word in line.fits):
                continue
            for value in (reader.match(line) or {}).values():
                seen += 1
                assert not re.search(r"\w_\w", value) and not any(value.startswith(f"{key}:") for key in attributes), (line.text, value)
    assert seen > 10_000


WRONG_ITEM = re.compile(r"\b(broken|broke|damaged?|defect\w*|faulty|repair\w*|stopped working)\b", re.I)


def test_a_wrong_item_is_not_called_broken_by_anybody():
    rng, seen, broken = random.Random(8), Counter(), []
    people = [person(rng, i) for i in range(40)]
    bank = setup()[0]
    for i in range(1000):
        brief = make_brief(rng, i, people, topic="defect")
        if brief.denial or brief.photo and brief.photo.subject != "wrong_item":
            continue
        conversation = talk_module._Conversation(brief, bank, rng, {})
        talk = conversation.run()
        if not conversation.mixed_up:
            continue
        seen["talks"] += 1
        seen["confirmed"] += any(m.who == "agent" and re.search(r"wrong (item|one|thing)|you (didn't )?order", own(m), re.I) for m in talk.messages)
        broken += [m.text for m in talk.messages if WRONG_ITEM.search(own(m))]
    assert seen["talks"] > 40 and seen["confirmed"] == seen["talks"] and not broken, (seen, broken[:3])


def test_nobody_is_refused_over_a_claim_about_the_page():
    """What clashes stands on the page, so a customer who says otherwise would be wrong, and a no that passes over it would be, too."""
    rng, claim = random.Random(9), re.compile(r"looked like cotton|than the dimensions given|\b(the|your) (page|listing|description|size chart|chart)\b", re.I)
    people = [person(rng, i) for i in range(40)]
    for i in range(500):
        brief = make_brief(rng, i, people, topic=rng.choice(("clash", "misfit_small", "misfit_large", "regret")), deny=True)
        for m in converse(brief, setup()[0], rng).messages:
            if m.who == "customer" and re.search("state_problem|give_", m.act) and not re.search("ask_policy|push_back", m.act):
                assert not claim.search(own(m)), m.text


def test_who_writes_about_a_lower_price_hears_whether_it_is_paid():
    rng = random.Random(10)
    people = [person(rng, i) for i in range(30)]
    for i in range(120):
        talk = converse(make_brief(rng, i, people, topic="price"), setup()[0], rng)
        ours = " ".join(own(m) for m in talk.messages if m.who == "agent")
        assert talk.outcome != "approved" or re.search(r"difference|match|adjust", ours), ours


def test_a_present_was_not_worn_by_the_giver():
    rng, used = random.Random(11), 0
    people = [person(rng, i) for i in range(30)]
    for i in range(120):
        for m in converse(make_brief(rng, i, people, topic="gift", deny=rng.choice(("worn", "hygiene"))), setup()[0], rng).messages:
            if m.who == "customer":
                used += "by me" in own(m) or "from me" in own(m)
                assert not re.search(r"\bI('ve| have)? ?(only )?(wore|worn|used|had it on|tried)\b", own(m)), m.text
    assert used > 20


def test_a_supervisor_is_not_back_in_a_few_seconds():
    rng, waits = random.Random(12), []
    people = [person(rng, i) for i in range(30)]
    for i in range(500):
        talk = converse(make_brief(rng, i, people, topic=rng.choice(("clash", "regret", "misfit_small")), channel=rng.choice(("chat", "phone")), deny=True), setup()[0], rng)
        asked = next((n for n, m in enumerate(talk.messages) if "escalate" in m.act), None)
        if asked is not None and (after := next((m for m in talk.messages[asked + 1:] if m.who == "agent" and re.search("refuse|confirm", m.act)), None)):
            waits.append((after.at - talk.messages[asked].at).total_seconds())
    assert len(waits) > 15 and min(waits) >= 60, sorted(waits)[:5]


def test_that_is_past_the_date_only_answers_who_spoke_of_one():
    for brief, talk in many()[0]:
        if brief.topic == "delivery":
            for before, m in zip(talk.messages, talk.messages[1:]):
                if m.who == "agent" and "past the date, you're right" in m.text:
                    assert talk_module.DATED.search(" ".join(x.text for x in talk.messages[:talk.messages.index(m)] if x.who == "customer")), before.text
