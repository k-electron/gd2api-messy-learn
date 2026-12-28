"""Facts from conversations: what counts, what does not, and that nothing said after an order reaches its row."""

from __future__ import annotations

from types import SimpleNamespace
from typing import Any

import numpy as np
import pandas as pd
import pytest

from gd2.shop.said import FACTS, Said, clashes_of, facts_in
from gd2.shop.table import asked_at

HOLDS = [
    ("Wool makes me itch like crazy.", "wool"),
    ("Hi, I broke out in hives from the merino one.", "wool"),
    ("uh I'm, I'm six foot five so, you know, sleeves never reach my wrists", "tall"),
    ("I'm 4'11 and regular pants drag on the floor.", "petite"),
    ("My feet are wide, regular width shoes always pinch.", "wide_feet"),
    ("We rent. The landlord does not allow any holes in the walls.", "no_drill"),
    ("There is no elevator and the stairs are very narrow.", "narrow_way"),
    ("My mother has arthritis and can't open jars.", "arthritis"),
    ("I was diagnosed with celiac disease last year", "gluten"),
    ("I'm diabetic, so no sweets for me", "sugar"),
    ("everyone in our house has an iPhone", "iphone"),
    ("We're all on Android here, nobody has an iPhone.", "android"),
    ("I dont want anything that needs an app", "no_app"),
    ("Our dog weighs a hundred and thirty pounds, he's a mastiff.", "big_dog"),
    ("My cat won't touch any new food.", "fussy_cat"),
    ("Our toddler puts everything in his mouth.", "toddler"),
    ("I always order two sizes and send one back.", "tries_several"),
    ("My husband sends back anything expensive that I buy without asking.", "partner_veto"),
    ("My cooktop is induction, only magnetic pans work on it.", "induction"),
    ("Perfume gives me a migraine.", "scent"),
]  # fmt: skip


@pytest.mark.parametrize(("text", "fact"), HOLDS)
def test_a_fact_is_heard(text: str, fact: str) -> None:
    assert facts_in(text).get(fact) == 1


@pytest.mark.parametrize(
    "text",
    [
        "Hi, where is my package? It was due on Monday.",
        "The jacket is nice but the color is not what I expected, so I want to return it.",
        "Thanks, that's everything. Have a great day!",
        "I used to recommend you guys to people.",
        "My sister can't wear wool, poor thing, it all comes to me.",
        "By the way, my friend is allergic to latex.",
        "A lady at work is diabetic so we do a fruit plate for her birthday.",
        "My cousin's sofa has been stuck in her stairwell since Sunday.",
        "Maria wrote on May 3:\n> I am allergic to wool and we rent, no holes in the walls.\nWhere is my refund?",
    ],
)
def test_other_people_and_small_talk_say_nothing(text: str) -> None:
    assert not [fact for fact, sign in facts_in(text).items() if sign > 0]


@pytest.mark.parametrize(
    ("text", "fact"),
    [
        ("Forget what I said about the narrow stairs, we live in a house now.", "narrow_way"),
        ("We bought a house, so I can drill all I want.", "no_drill"),
        ("We all switched to Android phones when the contract ran out.", "iphone"),
        ("My back finally healed, so heavy things are fine again.", "weak_back"),
        ("The tiny counter isn't a problem anymore.", "small_counter"),
    ],
)
def test_a_fact_can_be_over(text: str, fact: str) -> None:
    assert facts_in(text).get(fact) == -1


def product(sku: str, title: str, category: str, subcategory: str, details: list[str], price: float = 40.0, **attributes: Any) -> dict[str, Any]:
    return {"sku": sku, "title": title, "category": category, "subcategory": subcategory, "price": price, "attributes": attributes, "details": details}


PRODUCTS = [
    product("SWEATER", "Merino crewneck", "Clothing & Shoes", "Knitwear", ["100% merino wool"], material="merino wool", sizes=["S", "M", "L"]),
    product("TEE", "Cotton tee", "Clothing & Shoes", "Tops", ["100% cotton", "Regular length"], sizes=["S", "M", "L"]),
    product("SHELF", "Floating wall shelf", "Home & Kitchen", "Decor", ["Screws into the wall, drill needed"]),
    product("STICKY", "Picture ledge", "Home & Kitchen", "Decor", ["Peel-and-stick back, no drilling, no screws"]),
    product("CANDLE", "Candle", "Home & Kitchen", "Decor", ["Unscented, fragrance-free"]),
]


def test_a_listing_is_read_with_its_negations() -> None:
    clashes = {p["sku"]: set(clashes_of(p)) for p in PRODUCTS}
    assert "wool" in clashes["SWEATER"] and "wool" not in clashes["TEE"]
    assert "no_drill" in clashes["SHELF"] and "no_drill" not in clashes["STICKY"]
    assert "scent" not in clashes["CANDLE"]
    assert "tall" in clashes["TEE"]


def talk(customer: str, *messages: tuple[str, str, str]) -> dict[str, Any]:
    return {"customer_id": customer, "outcome": "POISON", "messages": [{"at": at, "from": who, "text": text, "photos": []} for at, who, text in messages]}


ORDERS = [  # customer, product, moment
    ("ann", "SWEATER", "2026-03-01T10:00:00"),
    ("ann", "SWEATER", "2026-05-01T10:00:00"),
    ("ann", "TEE", "2026-05-01T10:00:00"),
    ("bob", "SHELF", "2026-03-01T10:00:00"),
    ("bob", "SHELF", "2026-07-01T10:00:00"),
    ("cat", "SWEATER", "2026-07-01T10:00:00"),
]
TALKS = [
    talk("ann", ("2026-04-01T09:00:00", "customer", "Wool makes me itch. I'm usually an M."), ("2026-04-01T09:05:00", "agent", "I'll make a note of the itching you get from wool.")),
    talk("bob", ("2026-02-01T09:00:00", "customer", "My lease says no holes in the walls.")),
    talk("bob", ("2026-06-01T09:00:00", "customer", "We bought a house, I can drill all I want now.")),
    talk("cat", ("2026-06-01T09:00:00", "customer", "My sister is allergic to wool.")),
]


def frame(talks: list[dict[str, Any]], rows: list[int] | None = None) -> pd.DataFrame:
    store = SimpleNamespace(products={p["sku"]: p for p in PRODUCTS}, conversations=dict(enumerate(talks)), base_sku=lambda sku: sku)
    n = len(ORDERS)
    table = SimpleNamespace(
        customers=np.array([o[0] for o in ORDERS], dtype=object), skus=np.array([o[1] for o in ORDERS], dtype=object), at=asked_at([o[2] for o in ORDERS]),
        frame=pd.DataFrame({"price": np.full(n, 40.0), "size": np.full(n, 3.0)}))  # fmt: skip
    return Said(store, table).columns(np.arange(n) if rows is None else np.array(rows))  # type: ignore[arg-type]


def test_a_row_knows_what_was_said_before_it() -> None:
    f = frame(TALKS)
    assert f["said_has_wool"].tolist() == [0, 1, 1, 0, 0, 0]
    assert f["said_clash_wool"].tolist() == [0, 1, 0, 0, 0, 0]
    assert f["said_clash_noted"].tolist() == [0, 1, 0, 0, 0, 0]
    assert f["said_clash_no_drill"].tolist() == [0, 0, 0, 1, 0, 0], "over once they bought a house"
    assert np.isnan(f["said_size_minus_usual"][0]) and f["said_size_minus_usual"][1] == 0


def test_what_is_said_after_the_order_changes_nothing() -> None:
    late = talk("ann", ("2026-04-30T09:00:00", "customer", "Hello, one question."), ("2026-05-01T10:00:00", "customer", "I can't have perfume, it gives me migraines. Forget what I said about wool."),
                ("2026-05-02T09:00:00", "agent", "I'll make a note of your sensitivity to fragrance."))  # fmt: skip
    pd.testing.assert_frame_equal(frame(TALKS), frame([*TALKS, late]))


def test_columns_are_plain_numbers_in_the_order_asked() -> None:
    f = frame(TALKS)
    assert len(f.columns) <= 150 and all(c.startswith("said_") for c in f.columns) and f.columns.is_unique
    assert all(np.issubdtype(t, np.floating) for t in f.dtypes) and not np.isinf(f.to_numpy()).any()
    pd.testing.assert_frame_equal(frame(TALKS, [4, 1]), f.iloc[[4, 1]].reset_index(drop=True))
    assert len(frame(TALKS, [])) == 0 and list(frame(TALKS, []).columns) == list(f.columns)
    assert len({fact.name for fact in FACTS}) == len(FACTS)
