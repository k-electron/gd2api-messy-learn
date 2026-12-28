"""A small random shop in the exact store schema, with the hidden odds that made it. For the tests of the trained models."""

from __future__ import annotations

import json
import math
from datetime import datetime, timedelta
from random import Random

from gd2.shop.store import FIELDS

KINDS = {  # what a customer may have told: (words in a listing that clash, what they say)
    "hob": ("Not for induction", "we cook on an induction hob now, so half my pans went to my sister"),
    "wool": ("100% wool", "anything woollen makes my skin itch for days"),
    "walkup": ("Weighs 80 lb", "we live on the fourth floor and the building has no elevator"),
}
SHELVES = [("Home & Kitchen", "Cookware", "Pan", "Not for induction", "Works on all cooktops"), ("Clothing & Shoes", "Knitwear", "Sweater", "100% wool", "100% cotton"),
           ("Home & Kitchen", "Furniture", "Bookcase", "Weighs 80 lb", "Weighs 12 lb"), ("Pets", "Dogs", "Dog Bed", "Machine washable", "Holds 60 lb")]  # fmt: skip
SMALL_TALK = ("it snowed all week here", "the parcel sat with a neighbour", "please hurry, I need this soon", "the box was dented on one side", "my order number is on the slip")
# A request that was approved and never sent, once the store knows such cases.
OPEN = {"closed_at": None} if "closed_at" in FIELDS["returns"] else {}
REASONS = ("defective", "not_as_described", "changed_mind", "no_reason_given")


def random_tables(customers: int = 120, seed: int = 1, tell: float = 0.6, effect: float = 2.2, noise: float = 0.5) -> tuple[dict[str, list], list[dict]]:
    """(the store's tables by name, hidden truth). Ends in December 2026, with test orders from September on."""
    r = Random(seed)
    stamp = lambda t: t.isoformat(timespec="seconds")  # noqa: E731
    products = []
    for i in range(48):
        category, sub, noun, bad, good = SHELVES[i % 4]
        clash = i % 8 < 4
        attributes = {"material": r.choice(("steel", "oak", "cotton")), "colour": "blue"} | ({"department": r.choice(("mens", "womens", "unisex")), "sizes": ["S", "M", "L", "XL"]} if noun == "Sweater" else {})
        products.append({"sku": f"{category[:4].upper()}-{sub[:4].upper()}-B{i % 5}-{1000 + i}", "title": f"{noun} {i}", "brand": f"B{i % 5}", "category": category, "subcategory": sub,
                         "price": round(r.uniform(10, 150), 2), "listed_on": "2022-01-01" if i < 40 else "2024-05-01", "attributes": attributes, "details": [bad if clash else good, r.choice(("Two-year warranty", "Gift box", "Ships flat"))]}
                        | ({"predecessor_sku": products[i - 40]["sku"]} if i >= 44 else {}))  # fmt: skip
    quality = [r.gauss(0, noise) for _ in products]
    t = {k: [] for k in ("product_months", "customers", "orders", "returns", "conversations", "checkouts", "past")} | {"products": products, "agents": [{"agent_id": "a1", "first_name": "Ann", "team": "desk"}]}
    truth, talks, unsent = [], 0, bool(OPEN)

    def odds(habit, has, i, size, usual):
        clash = [k for k in has if KINDS[k][0] in products[i]["details"][0]]
        return 1 / (1 + math.exp(2.2 - habit - quality[i] - effect * len(clash) - (0.7 if size and size != usual else 0))), clash

    def fact(key, name, c, p, back, clash, told, at):
        known = sorted(k for k, when in told.items() if when < at)
        truth.append({"id": key, "set": name, "person_id": c, "p_return": p, "returned": back, "cause": None, "clash": clash, "told": known, "told_how": "text" if known else None,
                      "ended": [], "near_miss": [], "relationship": "regular", "twin_id": None, "terms": {}})  # fmt: skip

    def talk(c, at, topic, order, line, sku, outcome, says):
        nonlocal talks
        talks += 1
        end = at + timedelta(minutes=r.randint(20, 4000))
        messages = [{"at": stamp(at), "from": "customer", "text": " ".join(["about this one:", *says, r.choice(SMALL_TALK)]), "photos": []}, {"at": stamp(end), "from": "agent", "text": "thanks, noted", "photos": []}]
        t["conversations"].append({"conversation_id": f"v{talks}", "customer_id": c, "agent_id": "a1", "channel": r.choice(("email", "chat", "phone")), "topic_code": topic, "started_at": stamp(at),
                                   "ended_at": stamp(end), "order_id": order, "line_id": line, "sku": sku, "outcome": outcome, "messages": messages})  # fmt: skip
        return end

    for n in range(customers):
        c, opened = f"c{n}", datetime(2023, 1, 1) + timedelta(days=r.randrange(900))
        has, habit, usual, told, seen = [k for k in KINDS if r.random() < 0.35], r.gauss(0, noise), r.choice("SMLL"), {}, 0
        t["customers"].append({"customer_id": c, "account_opened": stamp(opened)[:10], "region": r.choice(("West", "South")), "marketing_opt_in": r.random() < 0.5})
        at, tested = opened, datetime(2026, 9, 1) + timedelta(days=r.random() * 100) if n % 2 else None
        while (at := at + timedelta(days=r.expovariate(1 / 45), hours=1)) < datetime(2026, 12, 15):
            order, lines = f"o{len(t['orders'])}", []
            for k in range(r.choice((1, 1, 2, 3))):
                i = r.randrange(48 if at > datetime(2024, 6, 1) else 40)
                size = (usual if r.random() < 0.8 else r.choice(("S", "M", "L", "XL"))) if "sizes" in products[i]["attributes"] else None
                off, line = r.choice((0, 0, 10, 25)), f"l{k + 1}"
                lines.append({"line_id": line, "sku": products[i]["sku"], "size": size, "qty": 1, "unit_price": round(products[i]["price"] * (1 - off / 100), 2), "discount_pct": off})
                p, clash = odds(habit, has, i, size, usual)
                back = r.random() < p
                if not n % 2 and datetime(2025, 9, 1) < at < datetime(2026, 7, 1) and seen < 2:
                    seen += 1
                    t["past"].append({"order_id": order, "line_id": line})
                    fact(f"{order}/{line}", "past", c, p, back, clash, told, at)
                asked = at + timedelta(days=r.uniform(2, 25))
                if back:
                    done, via = asked, "form"
                    if r.random() < tell:
                        told |= {k: min(asked, told.get(k, asked)) for k in clash}
                        done = talk(c, asked, "return", order, line, products[i]["sku"], "refunded", [KINDS[k][1] for k in clash])
                        via = t["conversations"][-1]["channel"]
                    reason = r.choice(("too_small", "too_large")) if size and size != usual else r.choice(REASONS)
                    t["returns"].append({"order_id": order, "line_id": line, "opened_at": stamp(asked), "returned_at": stamp(done + timedelta(days=r.uniform(1, 6))), "reason": reason, "via": via, "outcome": r.choice(("refunded", "replaced"))} | OPEN)  # fmt: skip
                elif r.random() < 0.05:
                    t["returns"].append({"order_id": order, "line_id": line, "opened_at": stamp(at + timedelta(days=40)), "returned_at": None, "reason": "changed_mind", "via": "form", "outcome": "refused"} | OPEN)
                elif unsent and r.random() < 0.05:
                    t["returns"].append({"order_id": order, "line_id": line, "opened_at": stamp(asked), "returned_at": None, "reason": r.choice(REASONS), "via": "form", "outcome": "not_sent", "closed_at": stamp(asked + timedelta(days=30))})
                elif r.random() < 0.1:
                    talk(c, asked, r.choice(("delivery", "advice")), order, line, products[i]["sku"], "closed", [])
            t["orders"].append({"order_id": order, "customer_id": c, "ordered_at": stamp(at), "gift_option": r.random() < 0.1, "ship_to": r.choice(("home", "home", "other")), "lines": lines})
        if tested and any(x["customer_id"] == c for x in t["conversations"]):
            i = r.randrange(48)
            size = usual if "sizes" in products[i]["attributes"] else None
            t["checkouts"].append({"checkout_id": f"k{n}", "customer_id": c, "as_of": stamp(tested), "gift_option": False, "ship_to": "home", "line": {"sku": products[i]["sku"], "size": size, "qty": 1, "unit_price": products[i]["price"], "discount_pct": 0}})  # fmt: skip
            p, clash = odds(habit, has, i, size, usual)
            fact(f"k{n}", "everyday", c, p, r.random() < p, clash, told, tested)
    for i, p in enumerate(products):
        for month in range(2023 * 12, 2026 * 12 + 12):
            name = lambda m: f"{m // 12}-{m % 12 + 1:02}"  # noqa: E731
            if name(month) >= p["listed_on"][:7]:
                sold = r.randint(5, 30)
                back = sum(r.random() < 1 / (1 + math.exp(1.9 - quality[i])) for _ in range(sold))
                now = r.randint(0, back)
                t["product_months"].append({"sku": p["sku"], "month": name(month), "units_sold": sold, "units_returned": back, "reasons": {"changed_mind": back} if back else {},
                                            "returned_by_month": {m: k for m, k in ((name(month), now), (name(month + 1), back - now)) if k}})  # fmt: skip
    return t, truth


def write(folder, tables, truth):
    (folder / "store").mkdir(parents=True)
    (folder / "hidden").mkdir()
    for name, rows in tables.items():
        (folder / "store" / f"{name}.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    (folder / "hidden" / "truth.jsonl").write_text("".join(json.dumps(r) + "\n" for r in truth), encoding="utf-8")
    return folder / "store", folder / "hidden" / "truth.jsonl"
