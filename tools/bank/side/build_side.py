"""Write data/source/bank/side.jsonl and answers.jsonl from the text files beside this script.

side.jsonl: at the end of a talk the customer asks about another product, and the question holds a fact (or a near miss, or nothing). The agent answers.
answers.jsonl: facts and near misses for the product at hand. They take their goods from the kind's own lines in circumstances_*.jsonl.

A line is `voice goods | text`. Before it: `>` agent, `~` the fact has ended, `~>` agent on that, `*` an answer to the agent, `=` about the product at hand but no advice,
`^` about any parcel, `%` about a parcel with such goods; these go to answers.jsonl. `+` what the shop should put in its notes, `~+` the same once it has ended. Goods are the codes below; an agent's line has
them only if it does not fit every question of its kind, and every question must have two answers that fit."""

import json
import re
from pathlib import Path

HERE, BANK = Path(__file__).parent, Path("data/source/bank")
GOODS = dict(pair.split("=") for pair in (
    "TT=Tops & T-Shirts;KN=Knitwear & Sweatshirts;DR=Dresses & Skirts;PJ=Pants & Jeans;SU=Suits & Formalwear;CO=Coats & Jackets;WK=Work & Safety Clothing;SH=Shoes;"
    "UN=Underwear & Sleepwear;JW=Jewelry & Watches;BG=Bags & Luggage;NU=Nursery;FE=Feeding;DI=Diapers & Bathing;BC=Baby Clothing;KC=Kids' Clothing;KS=Kids' Shoes;"
    "TO=Baby & Preschool Toys;GB=Games & Building Toys;AU=Audio;TV=TV & Streaming;GA=Gaming;PC=Computers & Accessories;PH=Phones & Accessories;SM=Smart Home;CA=Cameras;"
    "WE=Wearables;CW=Cookware;BK=Bakeware;CT=Coffee & Tea Equipment;KA=Kitchen Appliances;FU=Furniture;DE=Decor & Lighting;BE=Bedding & Bath;VA=Vacuums & Cleaning Tools;"
    "PA=Party & Seasonal;GD=Gardening;LA=Lawn & Outdoor Living;GR=Grills & Outdoor Cooking;TL=Tools & Hardware;CC=Car Care & Accessories;RU=Running;CY=Cycling;"
    "YO=Yoga & Pilates;SG=Strength Training;CP=Camping & Hiking;SW=Swimming;TS=Team Sports;GO=Golf;SK=Skincare;MK=Makeup;HA=Haircare;FR=Fragrance;VT=Vitamins & Supplements;"
    "HM=Health & Mobility Aids;FC=Fiction;NF=Nonfiction;CR=Crafts & Art Supplies;MU=Musical Instruments;GP=Games & Puzzles;OF=Office & Stationery;DO=Dogs;CS=Cats;"
    "FQ=Fish & Aquatics;BD=Birds;CF=Coffee & Tea;SN=Snacks & Sweets;PN=Pantry;HS=Household Supplies;LS=Storage & Laundry;PO=Personal & Oral Care;"
    "PG=Pet Health & Grooming").split(";"))
CUSTOMER = dict(p="plain", t="terse", c="chatty", f="formal", b="blunt", a="anxious", w="warm", e="second_language")
AGENT = dict(w="warm", b="brisk", s="scripted", x="expert", y="weary", f="formal")
TALKS = {"*": {}, "=": {"on": ["return", "exchange", "refund", "refused", "delivery"]}, "^": {"on": ["delivery"]}, "%": {"on": ["delivery"]}}
PRONOUN = re.compile(r"\b(he|she|him|her|his|hers|he's|she's|we)\b", re.IGNORECASE)


def slotted(text: str) -> str:
    if not PRONOUN.search(text):
        text = re.sub(r"\bmy (sister|brother|cousin|aunt|uncle)\b(?!-)(?!')", "my {relative}", text, count=1)
    return re.sub(r"\bon (Monday|Tuesday|Sunday)\b", "on {weekday}", text, count=1)


def record(who: str, act: str, topic: str, voice: str, text: str, **more: object) -> dict[str, object]:
    voices = None if voice == "-" else [(AGENT if who == "agent" else CUSTOMER)[voice]]
    long = len(re.sub(r"\[([^|\]]*)\|[^\]]*\]", r"\1", text))  # with the first of each choice
    size = 1 if long < 60 else 2 if long < 190 else 3
    return {"who": who, "act": act, "topic": topic, "part": "whole", "detail": size, "voices": voices, "channels": None, "moods": None,
            "text": slotted(text) if who == "customer" else text, **more}


def own_goods() -> dict[str, dict[str, object]]:
    """What the circumstance lines about the product at hand say of the product, by kind."""
    found: dict[str, dict[str, object]] = {}
    for name in ("circumstances_1", "circumstances_2"):
        for line in (BANK / f"{name}.jsonl").read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            goods = {k: r[k] for k in ("item", "subs", "listing", "unless") if r.get(k)}
            if r.get("link") == "matter" and "/" not in r["topic"] and not r.get("on") and goods:
                found.setdefault(r["topic"], goods)
    return found


def main() -> None:
    side, answers, goods_of, topic = [], [], own_goods(), ""
    for path in sorted(HERE.glob("[1-9]_*.txt")):
        for row in path.read_text(encoding="utf-8").splitlines():
            if row.startswith("# "):
                topic = row[2:]
                continue
            head, text = row.split(" | ", 1)
            words = head.split()
            if topic == "agents":
                side.append(record("agent", "advise", "side/red_herring", words[0], text))
            elif topic in ("near", "plain") and "+" in words:
                more = {"near": words[0]} if topic == "near" else {}
                side.append(record("customer", "give_detail", "red_herring", words[-1], text, link="note", **more))
            elif words[0] in ("+", "~+"):
                side.append(record("customer", "give_circumstance", topic + "/ended" * (words[0] == "~+"), words[1], text, link="note"))
            elif topic in ("near", "plain", "plain matter"):
                more = {"near": words.pop(0)} if topic == "near" else {}
                if topic == "plain matter" or words[0] in TALKS:
                    about = {} if words[0] == "^" else goods_of.get(more.get("near", ""), {})
                    line = record("customer", "give_detail", "red_herring", words[-1], text, link="matter", **more, **about, **TALKS.get(words[0], {}))
                    answers.append(line | {"part": "core"})
                else:
                    side.append(record("customer", "give_detail", "red_herring", words[0], text, link="side", goods=[GOODS[g] for g in words[1].split(",")], **more))
            elif words[0] in (">", "~>"):
                about = {"goods": [GOODS[g] for g in words[2].split(",")]} if words[2:] else {}
                side.append(record("agent", "advise", f"side/{topic}" + "/ended" * (words[0] == "~>"), words[1], text, **about))
            elif words[0] in TALKS:
                about = {} if words[0] == "^" else goods_of[topic]
                answers.append(record("customer", "give_circumstance", topic, words[1], text, link="matter", **about, **TALKS[words[0]]) | {"part": "core"})
            else:
                ended = words[0] == "~"
                voice, goods = words[ended:]
                side.append(record("customer", "give_circumstance", topic + "/ended" * ended, voice, text, link="side", goods=[GOODS[g] for g in goods.split(",")]))
    for q in (r for r in side if r.get("link") == "side" and r["act"] == "give_circumstance"):
        fit = [r for r in side if r["topic"] == f"side/{q['topic']}" and ("goods" not in r or set(r["goods"]) & set(q["goods"]))]
        assert len(fit) >= 2, q["text"]
    texts = [r["text"] for r in side + answers if r["who"] == "customer"]
    assert len(texts) == len(set(texts)), "a sentence twice"
    for name, rows in (("side", side), ("answers", answers)):
        (BANK / f"{name}.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
        print(name, len(rows))


if __name__ == "__main__":
    main()
