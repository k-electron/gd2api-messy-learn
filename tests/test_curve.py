"""The learning curve: samples, resumable learning, measures that agree with the plain ones, and the reading."""

import numpy as np
import pytest

pytest.importorskip("lightgbm")

from random_store import random_tables, write

from gd2 import metrics
from gd2.shop import curve, models

GRID = (models.Settings(2, 5, 0.3, 10, 0.1, codes=False, trees=60), models.Settings(8, 50, 0.3, 10, 0.1, trees=60))


@pytest.fixture(scope="module")
def shop(tmp_path_factory):
    folder = tmp_path_factory.mktemp("curve")
    store, truth = write(folder / "a", *random_tables(150, seed=6))
    keys, learned = curve.learn_all(store, folder / "cache", (50, 400, 10**6), 2, GRID, workers=2)
    return folder, store, truth, keys, learned


def test_learns_all_sizes_and_goes_on_where_it_stopped(shop):
    folder, store, truth, keys, learned = shop
    sizes = sorted(learned)
    assert sizes[:2] == [50, 400] and len(sizes) == 3 and [len(learned[s]) for s in sizes] == [2, 2, 1]
    assert all(len(d[m]) == len(keys) for draws in learned.values() for d in draws for m in curve.MODELS)
    saved = next((folder / "cache").rglob("400-1.npz"))
    saved.unlink()
    said = []
    again = curve.learn_all(store, folder / "cache", (50, 400, 10**6), 2, GRID, workers=2, say=said.append)[1]
    assert len(said) == 1 and all(np.array_equal(again[400][1][m], learned[400][1][m]) for m in curve.MODELS)


def test_comparison_with_and_without_google(shop):
    _, _, truth, keys, learned = shop
    odds = models.true_odds(truth)
    alone = curve.compare(keys, learned, odds)
    assert alone["google"] is None and alone["reading"] is None
    perfect = {k: odds[k]["p_return"] for k in keys}
    beside = curve.compare(keys, learned, odds, perfect, n_boot=200)
    assert beside["google"]["spearman"] == pytest.approx(1)
    for name in curve.MODELS:
        assert [r["spearman"] for r in beside["curves"][name]] == [r["spearman"] for r in alone["curves"][name]]
        assert beside["reading"][name]["spearman"]["google_clearly_ahead_up_to"] == max(learned)
    del perfect[keys[0]]
    with pytest.raises(ValueError, match="no answer from Google"):
        curve.compare(keys, learned, odds, perfect)


def test_samples_hold_both_outcomes_and_repeat():
    returned = np.zeros(500, bool)
    returned[:12] = True
    for draw in range(20):
        rows = curve.sample(returned, 50, draw)
        assert len(set(rows)) == 50 and returned[rows].sum() >= curve.LEAST
        assert np.array_equal(rows, curve.sample(returned, 50, draw))


def test_measures_agree_with_the_plain_ones():
    from scipy.stats import spearmanr

    r = np.random.default_rng(1)
    x, odds = np.round(r.random(80), 1), r.random(80)
    hit = r.random(80) < odds
    counts = curve.resamples([f"c{i // 2}" for i in range(80)], 5)
    ranked, areas = curve.rank_correlation(x, odds, counts), curve.area(x, hit, counts)
    for i, c in enumerate(counts.astype(int)):
        at = np.repeat(np.arange(80), c)
        assert ranked[i] == pytest.approx(spearmanr(x[at], odds[at])[0])
        assert areas[i] == pytest.approx(metrics.auroc(x[at].tolist(), hit[at].tolist()))
    assert (counts[:, ::2] == counts[:, 1::2]).all() and (counts[0] == 1).all()
    assert (curve.rank_correlation(np.ones(80), odds, counts) == 0).all()


def test_reading():
    made = lambda *cis: [{"value": sum(c) / 2, "ci": list(c)} for c in cis]  # noqa: E731
    got = curve.read([50, 100, 200, 500], made((-0.3, -0.1), (-0.2, -0.05), (-0.03, 0.05), (0.02, 0.1)))
    assert got == {"google_clearly_ahead_up_to": 100, "averages_cross_between": [100, 200], "model_clearly_ahead_from": 500}
    odd = curve.read([50, 100, 200], made((-0.1, 0.1), (-0.2, -0.1), (-0.3, -0.001)))
    assert odd["google_clearly_ahead_up_to"] is None and "Google is also clearly ahead" in odd["note"] and "too close" in odd["note"]
