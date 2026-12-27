import pytest

from gd2.schema import DATA_DIR
from gd2.shop.benchmarks import BANDS, aisle, measure, why

BUILT = (DATA_DIR / "hidden" / "lines.jsonl.gz").exists() and (DATA_DIR / "store" / "orders.jsonl.gz").exists()


def test_every_band_is_sound():
    assert len({b[0] for b in BANDS}) == len(BANDS)
    for _, _, _, low, high, basis in BANDS:
        assert 0 < low < high < 1 and basis in ("sourced", "worked_out", "judged")


def test_causes_in_the_words_of_the_surveys():
    assert why({"cause": "misfit_small", "clash": []}, True) == "fit"
    assert why({"cause": "clash", "clash": ["wide_feet"]}, True) == "fit"
    assert why({"cause": "clash", "clash": ["vegan"]}, False) == "changed_mind"
    assert why({"cause": "spare", "clash": []}, True) == "fit" and why({"cause": "spare", "clash": []}, False) == "changed_mind"
    assert why({"cause": "gift", "clash": []}, False) == "other"
    assert aisle("Clothing & Shoes", "Bags & Luggage") == "accessories" and aisle("Garden, DIY & Car", "Gardening") is None


@pytest.mark.skipif(not BUILT, reason="the shop is not built")
def test_the_finished_shop_is_inside_every_band():
    out = [(r.title, r.value) for r in measure(DATA_DIR)["rows"] if not r.passes]
    assert not out
