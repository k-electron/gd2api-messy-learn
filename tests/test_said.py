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
        "Stu swells up from latex, poor thing, and I blow up all the balloons.",
        "Bev has to ask at home before he buys anything, I just buy it.",
        "Rob's little boy puts everything in his mouth, so I pick up the floor before they come.",
        "Marcy needs everything in extra wide, and I can put on any shoe in the store.",
        "Wool never bothered me, even the scratchy kind.",
        "Noise doesn't bother me.",
        "I don't have it on me, but it's under Mary, and the number I'm calling from is the one on the account.",
        "I stayed home, had my coffee on the porch and everything, and no truck.",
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
        ("I had an iPhone, and last month we've all switched from iPhone to Android.", "iphone"),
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
    product("CASE", "Phone case for iPhone", "Electronics", "Phones & Accessories", ["For iPhone, magnetic"]),
    product("CANDLE", "Candle", "Home & Kitchen", "Decor", ["Unscented, fragrance-free"]),
]


def test_a_listing_is_read_with_its_negations() -> None:
    clashes = {p["sku"]: set(clashes_of(p)) for p in PRODUCTS}
    assert "wool" in clashes["SWEATER"] and "wool" not in clashes["TEE"]
    assert "no_drill" in clashes["SHELF"] and "no_drill" not in clashes["STICKY"]
    assert "scent" not in clashes["CANDLE"]
    assert "tall" in clashes["TEE"]
    assert "android" in clashes["CASE"] and "iphone" not in clashes["CASE"]


def talk(customer: str, *messages: tuple[str, str, str], sku: str | None = None) -> dict[str, Any]:
    return {"customer_id": customer, "sku": sku, "outcome": "POISON", "messages": [{"at": at, "from": who, "text": text, "photos": []} for at, who, text in messages]}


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


def frame(talks: list[dict[str, Any]], rows: list[int] | None = None, orders: list[tuple[str, str, str]] = ORDERS) -> pd.DataFrame:
    store = SimpleNamespace(products={p["sku"]: p for p in PRODUCTS}, conversations=dict(enumerate(talks)), base_sku=lambda sku: sku)
    n = len(orders)
    table = SimpleNamespace(
        customers=np.array([o[0] for o in orders], dtype=object), skus=np.array([o[1] for o in orders], dtype=object), at=asked_at([o[2] for o in orders]),
        frame=pd.DataFrame({"price": np.full(n, 40.0), "size": np.full(n, 3.0)}))  # fmt: skip
    return Said(store, table).columns(np.arange(n) if rows is None else np.array(rows))  # type: ignore[arg-type]


def same(values: pd.Series, wanted: list[float]) -> bool:
    return np.array_equal(values.to_numpy(float), np.array(wanted, dtype=float), equal_nan=True)


NAN = float("nan")


def test_a_row_knows_what_was_said_before_it() -> None:
    f = frame(TALKS)
    assert same(f["said_fit_wool"], [NAN, -1, 1, NAN, NAN, NAN])
    assert same(f["said_clash_noted"], [0, 1, 0, 0, 0, 0])
    assert same(f["said_fit_no_drill"], [NAN, NAN, NAN, -1, NAN, NAN]), "over once they bought a house"
    assert np.isnan(f["said_size_minus_usual"][0]) and f["said_size_minus_usual"][1] == 0


def test_each_of_several_orders_of_a_customer_sees_its_own_past() -> None:
    orders = [("dan", "SWEATER", f"2026-0{month}-01T10:00:00") for month in (3, 5, 7, 9)]
    talks = [talk("dan", ("2026-04-01T10:00:00", "customer", "Wool makes me itch.")), talk("dan", ("2026-07-01T10:00:00", "customer", "Wool makes me itch, really.")),
             talk("dan", ("2026-08-01T10:00:00", "customer", "The wool allergy turned out to be the detergent, so wool is fine again."))]  # fmt: skip
    f = frame(talks, orders=orders)
    assert same(f["said_clash"], [0, 1, 1, 0]) and same(f["said_clash_times"], [0, 1, 1, 0]), "a message at the very moment of the order is not before it"
    for i, order in enumerate(orders):  # the same as if nothing later had been said and no other order existed
        before = [t | {"messages": [m for m in t["messages"] if m["at"] < order[2]]} for t in talks]
        pd.testing.assert_frame_equal(frame(before, orders=[order]), f.iloc[[i]].reset_index(drop=True))


def test_an_agent_who_judges_a_product_tells_the_need_too() -> None:
    orders = [("eve", "SWEATER", "2026-03-01T10:00:00"), ("eve", "SWEATER", "2026-05-01T10:00:00"), ("eve", "TEE", "2026-05-01T10:00:00")]
    asked = talk("eve", ("2026-04-01T09:00:00", "customer", "Would the crewneck be a good idea, given my skin?"),
                 ("2026-04-01T09:01:00", "agent", "I'd be careful, because there is wool or something close to it in it."), sku="SWEATER")  # fmt: skip
    f = frame([asked], orders=orders)
    assert same(f["said_fit_wool"], [NAN, -1, 1]) and same(f["said_told"], [NAN, -1, NAN])


def test_an_answer_meant_for_somebody_else_tells_nothing_of_the_customer() -> None:
    orders = [("eve", "SWEATER", "2026-05-01T10:00:00")]
    answer = ("2026-04-01T09:01:00", "agent", "I'd be careful, because there is wool or something close to it in it.")
    for said in ("My sister can't wear wool, and I can put on anything.", "Wool never bothered me, even the scratchy kind."):
        f = frame([talk("eve", ("2026-04-01T09:00:00", "customer", said), answer, sku="SWEATER")], orders=orders)
        assert np.isnan(f["said_fit_wool"][0]) and np.isnan(f["said_told"][0]), said
    f = frame([talk("eve", ("2026-04-01T09:00:00", "customer", "My sister loves it. Wool makes me itch."), answer, sku="SWEATER")], orders=orders)
    assert f["said_fit_wool"][0] == -1 and f["said_told"][0] == -1


def test_what_an_agent_reads_from_the_page_is_no_verdict() -> None:
    read = talk("eve", ("2026-04-01T09:00:00", "customer", "What is in the box?"), ("2026-04-01T09:01:00", "agent", 'It does say. "Works without an app". Have a good day.'), sku="TEE")
    assert frame([read], orders=[("eve", "TEE", "2026-05-01T10:00:00")])["said_facts"][0] == 0


@pytest.mark.parametrize(("text", "fact", "sign"), [
    ("We're done with Android, everybody has an iPhone.", "android", -1),
    ("We had all iPhones, but we have changed to Android.", "android", 1),
    ("We had all iPhones, but we have changed to Android.", "iphone", -1),
    ("There's no shortage of counter since we redid the kitchen.", "small_counter", -1),
    ("The narrow stairs are history, we're on the ground floor these days.", "narrow_way", -1),
    ("He hasn't put anything in his mouth since his third birthday.", "toddler", -1),
    ("I'm so tall that in length I was four inches short.", "petite", 0),
    ("There's a stain on the back, about as big as a quarter.", "weak_back", 0),
    ("One I keep, one I return.", "tries_several", 0),
    ("My dog's so heavy that my mechanic had to look at the suspension.", "big_dog", 1),
])
def test_wording_of_the_final_shop(text: str, fact: str, sign: int) -> None:
    assert facts_in(text).get(fact, 0) == sign


def test_an_agent_who_finds_no_answer_takes_back_what_the_listing_would_have_answered() -> None:
    orders = [("fay", "SWEATER", "2026-05-01T10:00:00")]
    ask, silent = ("2026-04-01T09:00:00", "customer", "Wool makes me itch."), ("2026-04-01T09:01:00", "agent", "The page doesn't say, so I can't promise.")
    assert frame([talk("fay", ask, silent, sku="SWEATER")], orders=orders)["said_clash"][0] == 0
    assert frame([talk("fay", ask, silent, sku="CANDLE")], orders=orders)["said_clash"][0] == 1, "a candle says nothing about wool"
    earlier = talk("fay", ("2026-02-01T09:00:00", "customer", "Wool makes me itch."))
    assert frame([earlier, talk("fay", ask, silent, sku="SWEATER")], orders=orders)["said_clash"][0] == 1


def test_of_two_phones_the_latest_counts() -> None:
    talks = [talk("gus", ("2026-02-01T09:00:00", "customer", "We all have iPhones.")), talk("gus", ("2026-04-01T09:00:00", "customer", "We're all on Android here."))]
    f = frame(talks, orders=[("gus", "CASE", "2026-03-01T10:00:00"), ("gus", "CASE", "2026-05-01T10:00:00")])
    assert same(f["said_fit_iphone"], [1, NAN]) and same(f["said_fit_android"], [NAN, -1])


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
