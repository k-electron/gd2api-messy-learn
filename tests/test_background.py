from datetime import datetime

import numpy as np
import pytest
from fake_shop import fake_lives, fake_world

from gd2.shop.background import Crowd, product_months, totals
from gd2.shop.store import MONTHS_TO_LAST_RETURN, month_number
from gd2.shop.types import REASON_CODES


@pytest.fixture(scope="module")
def crowd():
    shelf = fake_world().shelf
    out = Crowd(len(shelf.products), datetime(2026, 9, 1))
    for h in fake_lives().values():
        out.add(h, shelf)
    return out


@pytest.fixture(scope="module")
def rows(crowd):
    return list(product_months(fake_world().shelf, crowd))


def test_same_rows_again(rows, crowd):
    assert rows == list(product_months(fake_world().shelf, crowd))


def test_rows_add_up(rows):
    shelf = fake_world().shelf
    for r in rows:
        assert r["units_returned"] == sum(r["reasons"].values()) == sum(r["returned_by_month"].values()) <= r["units_sold"]
        assert set(r["reasons"]) <= set(REASON_CODES)
        assert all(0 <= month_number(m) - month_number(r["month"]) <= MONTHS_TO_LAST_RETURN for m in r["returned_by_month"])
        p = shelf.products[shelf.index[r["sku"]]]
        assert r["month"] >= p.listed_on.isoformat()[:7] and (not p.discontinued_on or r["month"] <= p.discontinued_on.isoformat()[:7])


def test_the_crowd_returns_what_our_shoppers_return(rows, crowd):
    shelf = fake_world().shelf
    risk, reasons = crowd.average(shelf)
    assert np.allclose(reasons.sum(axis=1), 1)
    sold, back = totals(rows)
    expected = sum(r["units_sold"] * risk[shelf.index[r["sku"]]] for r in rows) / sold
    assert back / sold == pytest.approx(expected, abs=0.006)
    assert risk[shelf.defect > 0.05].mean() > risk[shelf.defect < 0.01].mean()


def test_test_period_teaches_the_crowd_nothing():
    shelf = fake_world().shelf
    late = Crowd(len(shelf.products), datetime(2021, 1, 1))
    for h in fake_lives().values():
        late.add(h, shelf)
    assert late.lines.sum() == 0
