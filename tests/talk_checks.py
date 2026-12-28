"""What a reader would call a break in a conversation, looked for in the finished text. It knows the brief, not how the text was made."""

import re
from datetime import datetime

from gd2.shop.phrases import product_tags

I = re.IGNORECASE
UNUSED = re.compile(r"(\bnever|\bnot|(?<!wo)(?<!ca)(?<!do)n't)( been| even)? ((?<!will not )use (it|them|this|these)|used|worn|wore|opened)\b(?! to| at all)|\bunused\b|\bunworn\b|still (sealed|closed)|stayed in the box$", I)
USED = re.compile(r"\b(I|we|he|she)('ve| have)? (used|wore|washed|worn|cooked|slept|rode) (it|them|this|these)\b(?! to)|\bafter (two|three|a few|a couple of|\d+) (uses|washes|wears)|\bused (once|twice)\b|pan's full", I)
FIRST = re.compile(r"right out of the box|on arrival|came (like that|broken|damaged|cracked)|the day it came|hadn't even|\bthe first (night|time|day|use|wash|wear)", I)
LATER = re.compile(r"worked fine (at first|for)|after (about )?(a|one|two|three|\d+) (week|month)s?\b|\bstopped (working )?after", I)
REFUND = {"late": re.compile(r"hasn't turned up|haven't seen the refund|no refund\b|nothing (back so far|yet)|got stuck in the queue|wasn't triggered|not (yet )?been registered|isn't checked in|hasn't been (checked|scanned) in|have not received the refund", I),
          "short": re.compile(r"less than the|a little short|deduct|off a refund|for shipping|cut the amount|\bexpress shipping|amount's right|back,? and (it should be|I paid)", I),
          "credit": re.compile(r"store credit|taken the credit off|credit was all|credit be (changed|converted)", I)}
APPROVED = re.compile(r"(return|exchange|refund)('s| is| has been) (now )?(approved|arranged|authorized|in\b)|I('ve| have) approved|^approved", I)
NO = re.compile(r"\b(can't|cannot|can not|unable to|not able to|won't) (approve|take (it|them|this|that) back|accept|refund (it|this|that)|return it)|has closed, and|not eligible|isn't returnable|aren't returnable|not returnable", I)
RIGHT = re.compile(r"^(yes|yeah|yep|mm-hm)\b.{0,12}(that's (right|it|the one)|correct)", I)
CASE_ARGUMENT = re.compile(r"make a fair case|follow your point|see your point|appreciate your point", I)

WISH = re.compile(r"\bre\w{0,3}urn|\br[retun]{3,6}\b|se+nd|(can't|cannot) keep|\bba(\w?k|kc|cck)\b|package|(drop|pick) it\W.{0,12}(off|up)|refund|send|back|exchange|swap|replac|money|label|another|new one|size|get rid|instead|\bneed\b", I)
CHANGED_MIND = {"regret", "gift", "spare", "price"}
NO_USE = re.compile(r"(cannot|can't|can not) (use|wear|afford) (it|them|this)|a product I cannot use", I)
OFF = {"color": re.compile(r"wrong color|color is (other|off|wrong)|color on the page|not the color", I), "size": re.compile(r"measurements? (are|is) off|smaller than (it|they) look|so much smaller", I),
       "quality": re.compile(r"cheap|flims|the quality", I), "dirt": re.compile(r"stain(?!less)|smudge|makeup", I), "break": re.compile(r"came apart|bad seam|cracked|snapped", I)}

SEALED = re.compile(r"never opened|not opened|unopened|hasn't been opened|haven't opened|still (sealed|in the box, closed)", I)
SECOND_PARCEL = re.compile(r"both (come|show up)|if I get two|which box\?|with the first box|charged for two|pay shipping t(wice|wo times)|the first one (arrives|shows)", I)


def acts_of(talk):
    return [(m.who, act, i) for i, m in enumerate(talk.messages) for act in m.act.split("+")]


def own(message):
    """Without the mail it quotes."""
    return re.split(r"\n\n\w+ wrote on", message.text)[0]


def breaks(brief, talk):
    """Names of what is wrong, with the place."""
    found = []
    acts = acts_of(talk)
    theirs = [(i, own(m)) for i, m in enumerate(talk.messages) if m.who == "customer"]
    ours = [(i, own(m)) for i, m in enumerate(talk.messages) if m.who == "agent"]
    said = " \n ".join(t for i, t in theirs if "push_back" not in talk.messages[i].act)  # "You want me to buy things and not use them?" is no report
    returns = brief.topic not in ("advice", "delivery", "refund_dispute")

    # one story
    if returns and UNUSED.search(said) and USED.search(said) and brief.topic != "gift":
        found.append(("used and unused", UNUSED.search(said)[0], USED.search(said)[0]))
    if brief.topic in ("defect", "not_as_described") and FIRST.search(said) and LATER.search(said):
        found.append(("first and later", FIRST.search(said)[0], LATER.search(said)[0]))
    if brief.topic == "refund_dispute":
        text = said + " \n " + " \n ".join(t for _, t in ours)
        kinds = [k for k, pattern in REFUND.items() if pattern.search(text)]
        if len(kinds) > 1:
            found.append(("two kinds of refund trouble", *kinds))

    # one verdict, on what is known, and nothing asked after it
    verdict = next((i for who, act, i in acts if who == "agent" and act == "refuse"), None)
    refusals, pushes = sum(act == "refuse" for _, act, _ in acts), sum(act == "push_back" for _, act, _ in acts)
    if refusals > 1 + pushes + sum(act == "escalate" for who, act, _ in acts if who == "agent"):
        found.append(("refused again unasked",))
    if verdict is not None and talk.outcome == "refused":
        late = [act for who, act, i in acts if who == "agent" and i > verdict and act in ("ask_detail", "ask_photo", "ask_order")]
        found += [("asked after the verdict", act) for act in late]
        promised = [t for i, t in ours if APPROVED.search(t)]
        found += [("approved and refused", t) for t in promised]
    if talk.outcome == "approved":
        found += [("refused and approved", NO.search(t)[0]) for i, t in ours if NO.search(t) and "difference" not in t]
        if product_tags(brief.product) & {"food", "care"} and brief.topic not in ("defect", "not_as_described") and re.search(r"it's (been )?opened|I opened it|had a taste", said):
            found.append(("opened food taken back",))
        if any(re.search(r"if (it|they|you)[^.!?]{0,25}(isn't|aren't|haven't|hasn't).{0,12}(used|worn)|as long as (it|they)('s| is|'re| are)? ?(not|un)", t) and APPROVED.search(t) for _, t in ours):
            found.append(("approved on a condition",))

        if brief.denial == "window" and not any(re.search(r"\d+ days|January|February|March|April|May|June|July|August|September|October|November|December", talk.messages[i].text) for who, act, i in acts if act == "refuse"):
            found.append(("too late without a date",))
    if brief.denial and any(act in ("offer_credit", "offer_refund", "offer_exchange") for _, act, _ in acts):
        found.append(("an offer after a no",))
    if brief.topic in CHANGED_MIND and (m := NO_USE.search(said)):
        found.append(("changed their mind, cannot use it", m[0]))
    if brief.topic in ("defect", "not_as_described") and not brief.denial and len(off := [k for k, pattern in OFF.items() if pattern.search(said)]) > 1:
        found.append(("two complaints", *off))
    if returns and talk.outcome == "approved":
        yes = next((i for who, act, i in acts if who == "agent" and (act.startswith("offer_") or APPROVED.search(talk.messages[i].text))), len(talk.messages))
        if not any(WISH.search(t) for i, t in theirs if i < yes) and not any(re.search(r"(send|sent) (it|that|this|them)?.{0,8}back|return (it|the|this|these|them)\b|refund it|a return|refund|money back", t, I) for i, t in ours if i < yes) and not any(act == "offer_exchange" or re.search(r"\bexchange\b|\bswap", talk.messages[i].text, I) for who, act, i in acts if who == "agent"):  # a swap is asked for by its size
            found.append(("approved unasked",))
        price = brief.order.get("unit_price") or brief.product["price"]
        if brief.topic in ("defect", "not_as_described") and brief.channel != "phone" and price >= 75 and not any(act in ("ask_photo", "send_photo") for _, act, _ in acts):
            found.append(("no photo asked for", price))

    # what is asked is answered
    closing = next((i for who, act, i in acts if who == "agent" and act == "close"), len(talk.messages))
    questions = [(n, i) for n, (who, act, i) in enumerate(acts) if who == "customer" and act == "ask_policy"]
    for n, i in questions:
        if not any(who == "agent" and act in ("explain_policy", "advise", "refuse", "escalate") for who, act, _ in acts[n + 1:]):
            found.append(("question left open", talk.messages[i].text[-120:]))
    if brief.topic == "price" and re.search(r"\bthe difference\b(?!, I know)", said.split(" \n ")[0]) and not any("difference" in t or "adjustment" in t or "match prices" in t for _, t in ours):
        found.append(("difference never answered",))
    for who, act, i in acts:
        if who == "customer" and act == "goodbye" and i < closing and talk.messages[i + 1:]:
            found.append(("goodbye too early",))

    # a reply fits what was said just before
    for (i, text), before in ((x, own(talk.messages[x[0] - 1])) for x in theirs if x[0] and talk.messages[x[0] - 1].who == "agent"):
        if RIGHT.search(text) and "?" not in before:
            found.append(("yes to no question", before[-80:], text[:60]))
        if RIGHT.search(text) and re.search(r"(let me|I'll just) [^.?!]*look[^.?!]*[.?!]*$", before, I):
            found.append(("yes to a look", before[-80:], text[:60]))
    for who, act, i in acts:
        if who == "agent" and CASE_ARGUMENT.search(talk.messages[i].text) and not any(a == "push_back" for w, a, j in acts if j < i):
            found.append(("fair case without a case", talk.messages[i].text[:80]))
            break

        if who == "customer" and act.startswith("give_") and i and talk.messages[i - 1].who == "agent" and "close" in talk.messages[i - 1].act and "?" not in own(talk.messages[i - 1]):
            found.append(("an answer to no question", own(talk.messages[i - 1])[-80:], talk.messages[i].text[:60]))
    if returns and any(m.photos for m in talk.messages) and SEALED.search(said) and "sealed" not in product_tags(brief.product):
        found.append(("a photo of what nobody opened", SEALED.search(said)[0]))
    if brief.topic.startswith("misfit") and SEALED.search(said):
        found.append(("does not fit, never opened", SEALED.search(said)[0]))
    if brief.topic == "delivery" and SECOND_PARCEL.search(theirs[0][1]):
        found.append(("asks about news still to come", SECOND_PARCEL.search(theirs[0][1])[0]))

    for i, text in theirs[:-1]:
        after = own(talk.messages[i + 1]) if i + 1 < len(talk.messages) and talk.messages[i + 1].who == "agent" else ""
        if re.match(r"(no|nope|nothing at all|not a thing|nothing)\b(,? (dear|thanks?|thank you|like|really|all good|i can think of|you've been.*|for the notes|notes needed|we're done|that's .*))*[.!]?$", text, I) \
                and re.search(r"^[^.?]*\b(saved|written|wrote|added|noted|in your notes|on file|in there)\b[^?]*$", after.split("?")[0] if "?" not in after.split(". ")[0] else "?", I):
            found.append(("wrote down nothing", text, after[:60]))

    # days
    if brief.order.get("ordered_at"):
        began = datetime.fromisoformat(str(brief.order["ordered_at"])).date()
        for i, text in ours:
            for m in re.finditer(r"(?:with you|used|delivered) (\d+) days", text, I):
                if int(m[1]) > (talk.messages[i].at.date() - began).days:
                    found.append(("more days than there were", m[0]))
    return found
