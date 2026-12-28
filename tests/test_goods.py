"""The catalogue and the kinds of circumstances: both files load, and the rules say what a careful reader of the listing would say."""

import copy
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from gd2.shop import goods
from gd2.shop.goods import SOURCE, Listing, clashes, compile_rule, judge, load_catalogue, load_circumstances, load_kinds, load_products, safe_for, unclear_for

ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = [json.loads(line) for line in (SOURCE / "catalogue.jsonl").read_text(encoding="utf-8").splitlines()]
KINDS = [json.loads(line) for line in (SOURCE / "circumstances.jsonl").read_text(encoding="utf-8").splitlines()]


def variants():
    """Every product without a size and in each of its sizes."""
    for p in load_catalogue().values():
        for size in (None, *p.sizes):
            yield p, size


def find(title, brand_code=""):
    found = [p for p in load_catalogue().values() if p.title == title and brand_code in p.sku]
    assert len(found) == 1, f"{title}: {len(found)} products"
    return found[0]


def write(path, records):
    path.write_text("".join(json.dumps(r) + "\n" for r in records), encoding="utf-8")
    return path


def test_both_files_load():
    assert 1000 <= len(load_catalogue()) <= 1130
    named = [line.split("`")[1] for line in (ROOT / "docs" / "circumstances.md").read_text(encoding="utf-8").splitlines() if line.startswith("| `")]
    assert list(load_circumstances()) == named and len(named) == 44


@pytest.mark.parametrize("kind", [k["id"] for k in KINDS])
def test_enough_products_on_both_sides(kind):
    assert len({p.sku for p, size in variants() if kind in clashes(p, size)}) >= 6
    assert len({p.sku for p, size in variants() if kind in safe_for(p, size)}) >= 6


def test_no_product_has_two_verdicts_in_any_size():
    for p, size in variants():
        clash, unclear, safe = clashes(p, size), unclear_for(p, size), safe_for(p, size)
        assert len(clash | unclear | safe) == len(clash) + len(unclear) + len(safe)


def test_the_documented_counts_hold():
    text = (ROOT / "docs" / "circumstances.md").read_text(encoding="utf-8").split("| ID | Clash before |")[1]
    rows = [[cell.strip() for cell in line.split("|")[1:6]] for line in text.splitlines() if line.startswith("| ")]
    count = lambda verdict, kind: str(len({p.sku for p, size in variants() if kind in verdict(p, size)}))
    assert [row[0] for row in rows] == [k["id"] for k in KINDS]
    for kind, _, *numbers in rows:
        assert numbers == [count(verdict, kind) for verdict in (clashes, unclear_for, safe_for)], kind


CLASH = [
    ("Men's Chelsea Boots", None, "wide_feet"),
    ("Women's Fine Merino Turtleneck", None, "wool_itch"),  # "merino wool" also contains "no wool"
    ("Men's Merino Quarter-Zip Pullover", None, "wool_itch"),
    ("Men's Shawl Collar Cardigan", None, "vegan"),  # lambswool, with leather-look buttons
    ("Stacking Rings, Gold Tone, Set of 9", None, "nickel_allergy"),
    ("Pretzel Twists, 3 lb Tub", None, "gluten_free"),
    ("Aluminum Stockpot, 16 qt", None, "induction_hob"),
    ("Solid Wood Wardrobe, Two Doors", None, "narrow_stairs"),
    ("Full-Length Wall Mirror, 48 in", None, "no_drilling"),
    ("Rugged Case for Android Phones, 6.5 in", None, "iphone_home"),
    ("Lightning Cables, 6 ft, 3-Pack", None, "android_home"),
    ("Slim Soundbar, eARC, 3.1 Channel", None, "old_tv"),
    ("Squeaky Plush Toys, 5-Pack", None, "heavy_chewer"),
    ("Heavy-Duty Harness", "M", "big_dog"),
    ("Wool Felt Fedora", "S/M", "big_head"),
    ("Food Processor, 14 Cup", None, "wrist_injury"),
    ("Adult Pirate Costume, 5 Pieces", None, "one_event"),
    ("Clay Litter, 50 lb", None, "back_injury"),
    ("Floor Futon Mattress, Full", None, "back_injury"),  # low
    ("Mid-Century Sofa, 3 Seater", None, "partner_vetoes"),
    # A sensible reader who knows the fact would call these a bad buy (28 December 2026).
    ("Women's Pointed Toe Pumps, 3 in Heel", None, "narrow_feet"),
    ("Men's Polyester Suit Jacket and Pants Set", None, "tall"),
    ("Men's Polyester Suit Jacket and Pants Set", None, "between_sizes"),
    ("Silk Crepe Shift Dress", None, "petite"),
    ("Oatmeal Pet Shampoo, 1 gal", None, "fragrance_sensitive"),
    ("Whistling Stovetop Kettle, 2.5 qt", None, "noise_sensitive"),
    ("Solid Maple Kitchen Island", None, "small_apartment"),
    ("Under-Cabinet Coffee Maker", None, "no_drilling"),
    ("Wet/Dry Shop Vacuum, 6 gal", None, "sleeping_baby"),
    ("Waterproof Dog Coat, Medium", None, "big_dog"),
    ("Basmati Rice, Aged, 20 lb", None, "back_injury"),
    ("Hybrid Commuter Bike, 21 Speed", None, "hates_assembly"),
    ("Women's Cycling Jersey, Full Zip", None, "hates_synthetics"),
    ("Hydration Vest, 5 L, Two Soft Flasks", None, "no_plastic_food"),
    ("Stand Mixer, 5.5 qt, Tilt Head", None, "partner_vetoes"),
    ("Hungarian Goose Down Comforter, Queen", None, "partner_vetoes"),
]
SAFE = [
    ("Women's Wide Walking Shoes, Adjustable Strap", None, "wide_feet"),
    ("Women's V-Neck Pullover Sweater", None, "wool_itch"),
    ("Vitamin C 1000 mg, 300 Tablets", None, "vegan"),
    ("Titanium Mesh Watch, 36 mm", None, "nickel_allergy"),
    ("Cast Iron Skillet, 12 in", None, "induction_hob"),
    ("Picture Hanging Strips, 44 Pairs", None, "no_drilling"),
    ("USB-C Earbuds for Android", None, "android_home"),
    ("Heavy-Duty Harness", "XL", "big_dog"),
    ("Trapper Hat with Ear Flaps", "L/XL", "big_head"),
    ("Electric Can Opener", None, "wrist_injury"),
    ("Decaf Ground Coffee, 30 oz", None, "no_caffeine"),
]
UNCLEAR = [
    ("Wool Felt Fedora", "L/XL", "big_head"),  # up to 62 cm, stiff, no give
    ("Wool-Filled Comforter, Queen", None, "wool_itch"),
    ("Mid-Century Sofa, 3 Seater", None, "back_injury"),  # the carrier puts it in the room
    ("55 in OLED 4K TV", None, "back_injury"),
    ("Moissanite Halo Ring, Adjustable Band", None, "one_event"),
    ("Aged Balsamic Vinegar, 8.5 oz", None, "low_sugar"),
    ("Women's Cork Footbed Sandals", None, "latex_allergy"),
    ("Streaming Stick 4K+, Voice Remote", None, "old_tv"),
    ("Hybrid Mattress, Queen, 12 in", None, "narrow_stairs"),  # comes rolled up, but is heavy
    ("4-Burner Propane Gas Grill", None, "partner_vetoes"),  # not for inside the home
    ("Quiet Blender with Sound Shield", None, "sleeping_baby"),
]
NEITHER = [
    ("Sugar-Free Hard Candy, 2 lb", None, "gluten_free"),  # isomalt is no malt
    ("Hoodie, Boxy Fit, Heavy Fleece", None, "small_hands"),  # the body is wide, not a grip
    ("Amplified Cordless Phone with Answering Machine", None, "wrist_injury"),  # two handsets
    ("Recycled Golf Balls, 48 Pack", None, "low_vision"),
    ("Quilted Dog Coat", "M", "heavy_chewer"),
    ("Cordless Lawn Mower, 40 V, 16 in", None, "small_apartment"),
    ("Heavy-Duty Harness", None, "big_dog"),  # it depends on the size
    # A sensible reader who knows the fact would not call these a bad buy (28 December 2026).
    ("Kids' Merino Base Layer Set", None, "wool_itch"),
    ("Wool-Filled Comforter, Queen", None, "wool_itch"),
    ("Moissanite Halo Ring, Adjustable Band", None, "one_event"),
    ("Folding High Chair, 5 Recline Positions", None, "no_plastic_food"),
    ("Legends of Varr, Cooperative Campaign Box", None, "hates_assembly"),
    ("Men's Selvedge Denim Jeans", None, "helps_parent"),
    ("Kids' Vitamin Gummies, 120 Count", None, "helps_parent"),
    ("Pro Controller with Metal Paddles", None, "helps_parent"),
    ("Mid-Century Sofa, 3 Seater", None, "back_injury"),  # the carrier puts it in the room
    ("55 in OLED 4K TV", None, "back_injury"),
    ("Over-Ear Noise Cancelling Headphones", None, "partner_vetoes"),
    ("Women's Cork Footbed Sandals", None, "latex_allergy"),
    ("Permanent Hair Color, Dark Brown", None, "latex_allergy"),
    ("Aged Balsamic Vinegar, 8.5 oz", None, "low_sugar"),
    ("Wool Felt Fedora", None, "big_head"),
]


@pytest.mark.parametrize(("title", "size", "kind"), CLASH)
def test_clashes(title, size, kind):
    assert kind in clashes(find(title), size)


@pytest.mark.parametrize(("title", "size", "kind"), SAFE)
def test_safe(title, size, kind):
    assert kind in safe_for(find(title), size)


@pytest.mark.parametrize(("title", "size", "kind"), UNCLEAR)
def test_unclear(title, size, kind):
    p = find(title)
    assert kind in unclear_for(p, size) and kind not in clashes(p, size) | safe_for(p, size)


@pytest.mark.parametrize(("title", "size", "kind"), NEITHER)
def test_neither(title, size, kind):
    p = find(title)
    assert kind not in clashes(p, size) | safe_for(p, size)


def test_rules_do_not_depend_on_hidden_fields(tmp_path):
    """Scrambled hidden fields change no verdict, and a listing has no way to them."""
    scrambled = copy.deepcopy(CATALOGUE)
    for r in scrambled:
        r["hidden"] |= {"tags": {"scrambled": 1.0}, "defect_rate": 0.2, "fit_bias": 1, "giftable": 0.0, "child_age": [1, 2], "family": "other",
                        "photo_colour": "#123456", "consumable_days": 7}  # fmt: skip
    other = load_products(write(tmp_path / "catalogue.jsonl", scrambled))
    for p, size in variants():
        assert judge(other[p.sku].listing, size) == (clashes(p, size), safe_for(p, size))
        assert goods.doubts(other[p.sku].listing, size) == unclear_for(p, size)
    assert set(Listing.__dataclass_fields__) == {"title", "category", "subcategory", "price", "attributes", "details"}


def test_same_verdicts_in_a_fresh_process():
    code = ("import hashlib; from gd2.shop.goods import *; print(hashlib.sha256(repr([(p.sku, s, sorted(clashes(p, s)), sorted(unclear_for(p, s)), sorted(safe_for(p, s)))"
            " for p in load_catalogue().values() for s in (None, *p.sizes)]).encode()).hexdigest())")  # fmt: skip
    runs = {subprocess.run([sys.executable, "-c", code], cwd=ROOT, env=os.environ | {"PYTHONHASHSEED": seed}, capture_output=True, text=True,
                           check=True).stdout for seed in ("1", "2")}  # fmt: skip
    assert len(runs) == 1


def test_details_read_like_a_listing():
    ids = {k["id"] for k in KINDS}
    for r in CATALOGUE:
        details = r["store"]["details"]
        assert len(set(details)) == len(details)
        assert not any(i in d for d in details for i in ids if "_" in i)


BAD_PRODUCTS = {
    "needs 2 to 5 details": lambda r: r["store"].update(details=["one"]),
    "odd detail": lambda r: r["store"].update(details=["fine", " "]),
    "hidden fields": lambda r: r["hidden"].pop("family"),
    "store fields": lambda r: r["store"].update(defect_rate=0.1),
    "unknown family": lambda r: r["hidden"].update(family="spaceship"),
    "unknown category": lambda r: r["store"].update(category="Weapons"),
    "photo_colour": lambda r: r["hidden"].update(photo_colour="red"),
    "discontinued before": lambda r: r["store"].update(discontinued_on="2015-01-01"),
    "bad predecessor": lambda r: r["store"].update(predecessor_sku="HOME-NONE-NONE-0000"),
}


@pytest.mark.parametrize("message", BAD_PRODUCTS)
def test_bad_products_are_refused(message, tmp_path):
    record = copy.deepcopy(CATALOGUE[0])
    BAD_PRODUCTS[message](record)
    with pytest.raises(ValueError, match=message):
        load_products(write(tmp_path / "catalogue.jsonl", [record]))


def test_the_same_sku_twice_is_refused(tmp_path):
    with pytest.raises(ValueError, match="twice"):
        load_products(write(tmp_path / "catalogue.jsonl", [CATALOGUE[0]] * 2))


BAD_KINDS = {
    "effect": lambda k: k.update(effect=3.0),
    "rate": lambda k: k.update(rate=0.0),
    "unknown needs": lambda k: k.update(needs={"shoe_size": 9}),
    "add up to 1": lambda k: k.update(reason_codes={"changed_mind": 0.5}),
    "ends": lambda k: k.update(ends={"event": "never", "chance": 0.5}),
    "basis": lambda k: k.update(basis="trust me"),
    "unknown keys": lambda k: k["clash"].update(tags="shoe"),
    "no such category": lambda k: k["safe"].update({"in": ["Shoos"]}),
    r"unclear.*unknown keys": lambda k: k["unclear"].update(maybe="shoe"),
    "bad pattern": lambda k: k["clash"].update(says="("),
    "unknown kind": lambda k: k.update(needs={"not_with": ["two_left_feet"]}),
}


@pytest.mark.parametrize("message", BAD_KINDS)
def test_bad_kinds_are_refused(message, tmp_path):
    records = copy.deepcopy(KINDS)
    BAD_KINDS[message](records[0])
    with pytest.raises(ValueError, match=message):
        load_kinds(write(tmp_path / "circumstances.jsonl", records))


def test_a_product_that_is_both_is_an_error():
    listing = Listing("Mug", "Home & Kitchen", "Cookware", 9.0, {}, ("Stoneware", "12 oz"))
    kind = load_circumstances()["vegan"]
    both = goods.Kind(**{f: getattr(kind, f) for f in kind.__dataclass_fields__} | {"clash": lambda *_: True, "safe": lambda *_: True})
    with pytest.raises(ValueError, match="both clash and safe"):
        judge(listing, None, {"vegan": both})


def test_unclear_comes_after_clash_and_before_safe():
    listing = Listing("Mug", "Home & Kitchen", "Cookware", 9.0, {}, ("Stoneware", "12 oz"))
    kind, yes, no = load_circumstances()["vegan"], lambda *_: True, lambda *_: False
    made = lambda **rules: {"vegan": goods.Kind(**{f: getattr(kind, f) for f in kind.__dataclass_fields__} | rules)}
    for clash, safe in ((yes, no), (no, yes), (no, no)):
        kinds = made(clash=clash, unclear=yes, safe=safe)
        assert judge(listing, None, kinds) == (frozenset(kinds) if clash is yes else frozenset(), frozenset())
        assert goods.doubts(listing, None, kinds) == (frozenset() if clash is yes else frozenset(kinds))


def test_a_load_is_not_a_weight():
    listing = Listing("Shelf", "Home & Kitchen", "Furniture", 50.0, {}, ("Weighs 12 lb", "Holds 300 lb", "1,500 W", "24 dB on low, 52 dB on high"))
    assert (listing.amounts["lb"], listing.amounts["watts"], listing.amounts["dB"]) == (12, 1500, 52)
    assert not compile_rule({"over": {"lb": 45}})(listing, None)
    assert not compile_rule({"under": {"in_wide": 45}})(listing, None)  # not stated
