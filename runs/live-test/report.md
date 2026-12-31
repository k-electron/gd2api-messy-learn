# Report: live-test

> **PROVISIONAL: 10,046 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 5,139 of 9,410 past orders.**

Made 2026-12-31 15:46 UTC from 10,046 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.084 (-0.092 to -0.076), n = 8,556 of 3,590 customers<br>What M1 can show is limited: 164 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.011 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.084 (-0.092 to -0.076), n = 8,556 of 3,590 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 8,556 of 3,590 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.003). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.019), n = 8,556 of 3,590 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.1% (84.1% to 89.8%), n = 587<br>Google minus GBM, hard twins: right twins +8.2 (+4.4 to +11.8) points, n = 587<br>Hard pairs whose other customer told of something harmless here, 385: Google 85.2% (81.3% to 88.6%), GBM 77.1% (72.5% to 81.3%).<br>Hard pairs whose other customer told of something over, and said so, 107: Google 91.6% (84.8% to 96.3%), GBM 82.2% (73.8% to 89.7%).<br>Of these, an agent answered that it does not stand in the way, 55: Google 89.1% (78.2% to 96.4%), GBM 74.6% (61.7% to 85.5%).<br>Of these, an agent did not answer that it does not stand in the way, 52: Google 94.2% (84.4% to 100.0%), GBM 90.4% (79.4% to 98.1%).<br>Hard pairs whose other customer told of somebody else's problem, 95: Google 89.5% (81.7% to 94.7%), GBM 82.1% (73.2% to 89.5%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (2.9 to 3.6) points, n = 8,556 of 3,590 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+2.9 to +3.6) points, n = 8,556 of 3,590 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.3% (69.5% to 85.9%), n = 106<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 62.3% (52.8% to 70.9%), n = 106<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +16.0 (+8.5 to +23.6) points, n = 106<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 106 pairs: 78.3% (69.5% to 85.9%) with photos, 62.3% (52.8% to 70.9%) without. The photos move Google from the wrong customer to the right one in 18 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 71 pairs remain without the 35 in which a customer's words describe another view than the picture: 76.1% (64.8% to 85.9%) with photos, 57.8% (46.2% to 69.0%) without. The photos move Google from the wrong customer to the right one in 14 pairs and from the right one to the wrong one in 1.<br>All 116 hard pairs told by photo only: 79.3% (71.1% to 87.1%) with photos, 63.8% (54.3% to 72.4%) without. The photos move Google from the wrong customer to the right one in 19 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.3% (45.2% to 63.1%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.001 (-0.107 to 0.109), n = 157 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.000 (-0.002 to +0.002), n = 8,556 of 3,590 customers<br>The gain is too small to matter. |

## Everyday orders: 8,556, of 3,590 customers

Orders of one customer are alike, so they tell as much as 5,375 independent orders would about the true odds, and as 7,638 about what came back.

14.0% (13.2% to 14.8%) came back. Saying that of every order would give a log loss of 0.405 (0.391 to 0.420).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.828 (0.819 to 0.836) | 0.746 (0.731 to 0.760) | 0.357 (0.344 to 0.370) | 0.4 (0.3 to 0.7) | +0.3 (+0.0 to +0.6) |
| GBM | 0.838 (0.830 to 0.847) | 0.750 (0.735 to 0.765) | 0.354 (0.342 to 0.368) | 0.5 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google | 0.754 (0.743 to 0.766) | 0.723 (0.708 to 0.738) | 0.375 (0.363 to 0.388) | 3.3 (2.9 to 3.6) | +3.3 (+2.9 to +3.6) |
| GBM + Google | 0.838 (0.829 to 0.846) | 0.750 (0.736 to 0.765) | 0.355 (0.342 to 0.368) | 0.5 (0.4 to 0.8) | +0.1 (-0.2 to +0.4) |
| GBM, same formula without Google | 0.838 (0.830 to 0.847) | 0.750 (0.735 to 0.765) | 0.355 (0.342 to 0.368) | 0.5 (0.4 to 0.8) | -0.0 (-0.3 to +0.3) |
| GBM, tables only | 0.838 (0.830 to 0.847) | 0.748 (0.733 to 0.762) | 0.356 (0.343 to 0.369) | 0.4 (0.3 to 0.7) | +0.3 (-0.0 to +0.5) |
| GBM told the facts by hand | 0.840 (0.832 to 0.848) | 0.753 (0.739 to 0.768) | 0.353 (0.339 to 0.366) | 0.5 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google, tables only | 0.779 (0.768 to 0.789) | 0.726 (0.710 to 0.742) | 0.366 (0.354 to 0.381) | 1.2 (0.9 to 1.5) | +1.1 (+0.7 to +1.4) |
| Average of GBM and Google | 0.812 (0.803 to 0.821) | 0.741 (0.726 to 0.756) | 0.360 (0.348 to 0.372) | 1.7 (1.4 to 2.0) | +1.7 (+1.4 to +2.0) |
| The product's past return rate | 0.765 (0.754 to 0.777) | 0.721 (0.706 to 0.736) | 0.367 (0.354 to 0.381) | 0.3 (0.2 to 0.6) | +0.1 (-0.3 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.808 (0.794 to 0.822) | 0.317 (0.304 to 0.329) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.013 to -0.008) | -0.005 (-0.008 to -0.002) | +0.002 (+0.001 to +0.004) |
| Regression minus Google | +0.073 (+0.066 to +0.081) | +0.022 (+0.015 to +0.030) | -0.018 (-0.023 to -0.014) |
| Regression minus GBM + Google | -0.010 (-0.013 to -0.007) | -0.005 (-0.008 to -0.001) | +0.002 (+0.001 to +0.004) |
| GBM minus Google | +0.084 (+0.076 to +0.092) | +0.027 (+0.020 to +0.035) | -0.021 (-0.025 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | -0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.083 (-0.090 to -0.076) | -0.027 (-0.034 to -0.021) | +0.020 (+0.016 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (15.0% to 16.5%) | 28.2% (27.3% to 29.2%) | 46.5% (45.5% to 47.5%) |
| GBM | 16.4% (15.7% to 17.2%) | 28.9% (27.9% to 29.8%) | 47.7% (46.6% to 48.7%) |
| Google | 14.4% (13.5% to 15.0%) | 26.1% (25.1% to 27.1%) | 43.8% (42.7% to 44.9%) |
| GBM + Google | 16.4% (15.7% to 17.2%) | 28.7% (27.8% to 29.7%) | 47.7% (46.7% to 48.7%) |
| GBM, same formula without Google | 16.4% (15.7% to 17.2%) | 28.9% (27.9% to 29.8%) | 47.7% (46.6% to 48.7%) |
| GBM, tables only | 16.2% (15.3% to 16.9%) | 28.3% (27.5% to 29.4%) | 47.0% (46.0% to 48.2%) |
| GBM told the facts by hand | 16.9% (16.1% to 17.6%) | 29.0% (28.1% to 30.0%) | 47.8% (46.8% to 48.9%) |
| Google, tables only | 15.0% (14.2% to 15.7%) | 26.5% (25.5% to 27.5%) | 44.4% (43.4% to 45.5%) |
| Average of GBM and Google | 16.0% (15.2% to 16.7%) | 27.7% (26.8% to 28.7%) | 46.3% (45.2% to 47.4%) |
| The product's past return rate | 13.2% (12.3% to 13.9%) | 24.3% (23.4% to 25.4%) | 42.8% (41.7% to 44.0%) |
| True odds (the ceiling) | 25.0% (24.5% to 25.6%) | 39.1% (38.4% to 39.9%) | 56.7% (55.9% to 57.4%) |

## Twin orders: 1,490, of 1,490 customers

25.6% (23.5% to 27.8%) came back. Saying that of every order would give a log loss of 0.569 (0.547 to 0.592).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.529 (0.497 to 0.560) | 0.635 (0.605 to 0.664) | 0.581 (0.545 to 0.618) | 8.5 (8.0 to 9.2) | -8.5 (-9.0 to -7.9) |
| GBM | 0.664 (0.638 to 0.689) | 0.674 (0.644 to 0.705) | 0.550 (0.517 to 0.584) | 6.8 (6.2 to 7.3) | -6.8 (-7.3 to -6.2) |
| Google | 0.657 (0.628 to 0.683) | 0.668 (0.637 to 0.699) | 0.601 (0.571 to 0.630) | 8.5 (7.8 to 9.7) | +8.5 (+7.4 to +9.5) |
| GBM + Google | 0.715 (0.691 to 0.737) | 0.691 (0.661 to 0.721) | 0.535 (0.504 to 0.567) | 5.5 (5.0 to 6.0) | -5.5 (-6.0 to -5.0) |
| GBM, same formula without Google | 0.664 (0.638 to 0.689) | 0.674 (0.644 to 0.705) | 0.551 (0.518 to 0.585) | 7.1 (6.6 to 7.6) | -7.1 (-7.6 to -6.6) |
| GBM, tables only | 0.536 (0.504 to 0.568) | 0.630 (0.599 to 0.660) | 0.585 (0.548 to 0.622) | 8.8 (8.3 to 9.4) | -8.8 (-9.3 to -8.3) |
| GBM told the facts by hand | 0.788 (0.769 to 0.806) | 0.718 (0.688 to 0.748) | 0.512 (0.485 to 0.540) | 1.6 (1.1 to 2.1) | -1.5 (-2.1 to -1.0) |
| Google, tables only | 0.527 (0.493 to 0.558) | 0.629 (0.599 to 0.660) | 0.582 (0.547 to 0.617) | 7.3 (6.7 to 8.0) | -6.7 (-7.4 to -6.1) |
| Average of GBM and Google | 0.703 (0.677 to 0.727) | 0.686 (0.656 to 0.716) | 0.530 (0.503 to 0.557) | 2.8 (2.2 to 3.6) | +0.9 (+0.1 to +1.6) |
| The product's past return rate | 0.480 (0.448 to 0.511) | 0.612 (0.582 to 0.642) | 0.591 (0.554 to 0.629) | 8.8 (8.3 to 9.4) | -8.8 (-9.4 to -8.3) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.779 (0.752 to 0.804) | 0.472 (0.444 to 0.500) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.135 (-0.151 to -0.119) | -0.039 (-0.054 to -0.025) | +0.031 (+0.023 to +0.039) |
| Regression minus Google | -0.128 (-0.165 to -0.094) | -0.034 (-0.064 to -0.002) | -0.020 (-0.056 to +0.015) |
| Regression minus GBM + Google | -0.186 (-0.205 to -0.168) | -0.056 (-0.073 to -0.039) | +0.046 (+0.035 to +0.056) |
| GBM minus Google | +0.007 (-0.024 to +0.036) | +0.005 (-0.022 to +0.034) | -0.051 (-0.082 to -0.019) |
| GBM minus GBM + Google | -0.051 (-0.057 to -0.046) | -0.017 (-0.023 to -0.012) | +0.015 (+0.011 to +0.018) |
| Google minus GBM + Google | -0.058 (-0.085 to -0.031) | -0.023 (-0.047 to +0.000) | +0.065 (+0.037 to +0.094) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.8% (7.8% to 9.7%) | 17.3% (16.1% to 18.6%) | 30.9% (29.4% to 32.4%) |
| GBM | 10.0% (9.1% to 10.9%) | 19.8% (18.6% to 21.1%) | 35.8% (34.1% to 37.3%) |
| Google | 8.5% (7.6% to 9.3%) | 17.4% (16.2% to 18.5%) | 31.8% (30.4% to 33.4%) |
| GBM + Google | 11.0% (10.1% to 11.9%) | 20.4% (19.2% to 21.6%) | 36.9% (35.5% to 38.3%) |
| GBM, same formula without Google | 10.0% (9.1% to 10.9%) | 19.8% (18.6% to 21.1%) | 35.8% (34.1% to 37.3%) |
| GBM, tables only | 8.7% (7.9% to 9.7%) | 17.4% (15.9% to 18.6%) | 31.6% (30.0% to 33.1%) |
| GBM told the facts by hand | 11.7% (10.9% to 12.4%) | 22.6% (21.6% to 23.6%) | 39.4% (38.0% to 40.7%) |
| Google, tables only | 8.3% (7.3% to 9.4%) | 17.3% (15.8% to 18.4%) | 32.3% (30.7% to 33.8%) |
| Average of GBM and Google | 11.3% (10.4% to 12.1%) | 19.5% (18.3% to 20.9%) | 34.3% (32.7% to 35.7%) |
| The product's past return rate | 8.5% (7.9% to 9.1%) | 16.4% (15.6% to 17.2%) | 29.9% (28.7% to 31.1%) |
| True odds (the ceiling) | 14.6% (14.2% to 15.1%) | 26.6% (25.9% to 27.4%) | 46.1% (45.1% to 47.1%) |

## Twins: 744 pairs, 587 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 587 | All pairs, 744 | The other customer told something that is no problem with this product, 385 | The other customer told only of something that is over, and said so, 107 | The other customer told only of somebody else's problem, 95 | The other customer told nothing on the subject, 157 |
|---|---|---|---|---|---|---|
| Regression | 55.2% (51.1% to 59.3%) | 51.5% (47.9% to 55.2%) | 54.3% (49.3% to 60.0%) | 57.0% (46.7% to 66.0%) | 56.8% (46.8% to 66.3%) | 37.6% (29.9% to 45.9%) |
| GBM | 78.9% (75.4% to 82.1%) | 74.1% (70.8% to 77.1%) | 77.1% (72.5% to 81.6%) | 82.2% (73.8% to 89.7%) | 82.1% (73.2% to 89.5%) | 56.0% (48.2% to 64.3%) |
| Google | 87.1% (84.1% to 89.8%) | 86.4% (83.8% to 88.8%) | 85.2% (81.3% to 88.8%) | 91.6% (84.8% to 96.3%) | 89.5% (81.7% to 94.8%) | 84.1% (77.5% to 89.8%) |
| GBM + Google | 86.9% (83.9% to 89.6%) | 84.5% (81.8% to 87.1%) | 85.5% (81.6% to 88.8%) | 87.8% (80.3% to 93.5%) | 91.6% (84.2% to 96.8%) | 75.8% (68.5% to 82.8%) |
| GBM, same formula without Google | 78.9% (75.4% to 82.1%) | 74.1% (70.8% to 77.1%) | 77.1% (72.5% to 81.6%) | 82.2% (73.8% to 89.7%) | 82.1% (73.2% to 89.5%) | 56.0% (48.2% to 64.3%) |
| GBM, tables only | 55.5% (51.5% to 59.5%) | 51.2% (47.6% to 54.8%) | 52.7% (47.7% to 58.4%) | 62.6% (52.3% to 71.2%) | 59.0% (48.4% to 69.5%) | 35.0% (28.0% to 42.8%) |
| GBM told the facts by hand | 94.2% (92.0% to 96.1%) | 93.7% (91.7% to 95.3%) | 97.1% (95.0% to 98.7%) | 79.4% (70.8% to 86.9%) | 99.0% (94.3% to 100.0%) | 91.7% (86.4% to 95.5%) |
| Google, tables only | 55.5% (51.3% to 59.5%) | 52.0% (48.4% to 55.6%) | 51.9% (47.0% to 57.1%) | 63.5% (54.1% to 72.9%) | 61.1% (51.0% to 70.5%) | 38.9% (31.6% to 46.7%) |
| Average of GBM and Google | 88.6% (85.8% to 91.1%) | 87.2% (84.6% to 89.6%) | 86.8% (83.0% to 89.9%) | 92.5% (85.9% to 97.2%) | 91.6% (84.2% to 96.8%) | 82.2% (75.4% to 87.9%) |
| The product's past return rate | 50.0% (46.0% to 54.0%) | 50.0% (46.4% to 53.6%) | 50.0% (45.0% to 55.0%) | 50.0% (40.7% to 59.3%) | 50.0% (40.1% to 59.9%) | 50.0% (42.3% to 57.7%) |
| True odds (the ceiling) | 97.6% (96.0% to 98.8%) | 97.7% (96.4% to 98.7%) | 97.9% (96.0% to 99.2%) | 99.1% (94.9% to 100.0%) | 94.7% (88.3% to 99.0%) | 98.1% (94.5% to 100.0%) |
| Google, no photos | 83.7% (80.4% to 86.7%) | 82.3% (79.3% to 85.0%) | 81.0% (76.8% to 84.9%) | 89.7% (82.5% to 95.3%) | 87.4% (79.2% to 93.7%) | 77.1% (69.9% to 83.4%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.1% to 54.1%) | 50.1% (46.6% to 53.7%) |
| More returns refused | 49.9% (45.9% to 53.9%) | 50.0% (46.4% to 53.6%) |
| More text by the customer | 51.5% (47.5% to 55.5%) | 50.7% (47.1% to 54.3%) |
| More conversations | 51.0% (47.0% to 55.0%) | 50.3% (46.8% to 53.9%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 164 | 0.71 (0.59 to 0.79) | 0.74 (0.63 to 0.82) | 0.35 (0.18 to 0.50) | 0.75 (0.65 to 0.82) |
| Runs into something told in words only | 139 | 0.70 (0.57 to 0.80) | 0.73 (0.61 to 0.82) | 0.30 (0.12 to 0.46) | 0.73 (0.61 to 0.83) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 21 | 0.65 (0.24 to 0.87) | 0.73 (0.35 to 0.92) | 0.60 (0.22 to 0.81) | 0.76 (0.42 to 0.94) |
| Runs into something never told | 223 | 0.73 (0.65 to 0.80) | 0.74 (0.66 to 0.81) | 0.71 (0.62 to 0.78) | 0.74 (0.66 to 0.81) |
| Runs into nothing | 8,169 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 703 | 0.84 (0.81 to 0.87) | 0.84 (0.81 to 0.87) | 0.72 (0.68 to 0.77) | 0.84 (0.81 to 0.87) |
| Last contact by email | 3,037 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.76) | 0.83 (0.82 to 0.84) |
| Last contact by chat | 2,111 | 0.81 (0.79 to 0.83) | 0.83 (0.81 to 0.84) | 0.74 (0.72 to 0.76) | 0.83 (0.81 to 0.84) |
| Last contact by phone | 3,408 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,450 | 0.78 (0.75 to 0.80) | 0.79 (0.77 to 0.82) | 0.74 (0.71 to 0.77) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 2,324 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 2,430 | 0.82 (0.80 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| 8 or more conversations | 2,352 | 0.87 (0.85 to 0.88) | 0.88 (0.86 to 0.89) | 0.78 (0.75 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,716 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.75 (0.72 to 0.77) | 0.85 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 41 | 0.66 (0.36 to 0.81) | 0.74 (0.47 to 0.87) | 0.60 (0.30 to 0.77) | 0.74 (0.47 to 0.87) |
| Never denied a return | 6,840 | 0.82 (0.81 to 0.83) | 0.84 (0.83 to 0.84) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.84) |
| Had an approved return that was never sent | 1,776 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 14 | 0.57 (0.09 to 0.88) | 0.67 (0.23 to 0.94) | 0.78 (0.49 to 0.99) | 0.70 (0.30 to 0.94) |
| No approved return left unsent | 6,780 | 0.83 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 1,083 | 0.76 (0.73 to 0.79) | 0.77 (0.74 to 0.80) | 0.71 (0.67 to 0.74) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 7,473 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 516 | 0.71 (0.66 to 0.75) | 0.75 (0.70 to 0.78) | 0.62 (0.56 to 0.67) | 0.74 (0.70 to 0.78) |
| On sale for 3 months or more | 8,040 | 0.84 (0.83 to 0.84) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 5,246 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 3,310 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.76 (0.74 to 0.78) | 0.85 (0.84 to 0.86) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 682 | 75.5% (72.0% to 78.8%) | 554 | 88.8% (85.9% to 91.3%) | 82.0% (78.5% to 85.2%) |
| told by photo only | 164 | 42.7% (34.8% to 50.6%) | 160 | 76.9% (69.8% to 83.1%) | 46.2% (38.7% to 54.4%) |
| told in words and by photo | 50 | 76.0% (62.6% to 87.5%) | 30 | 93.3% (78.7% to 100.0%) | 76.7% (59.1% to 90.0%) |
| never told | 217 | 2.3% (0.5% to 5.3%) | 0 | - | - |
| told less than 3 months ago | 60 | 68.3% (55.6% to 80.3%) | 30 | 96.7% (83.3% to 100.0%) | 86.7% (70.3% to 96.7%) |
| told 3 to 12 months ago | 209 | 71.8% (65.1% to 77.6%) | 174 | 89.7% (84.2% to 93.7%) | 73.0% (66.0% to 79.9%) |
| told 1 to 2 years ago | 199 | 69.8% (63.1% to 76.4%) | 171 | 84.8% (78.4% to 90.6%) | 79.0% (72.2% to 84.8%) |
| told more than 2 years ago | 428 | 68.5% (63.9% to 73.2%) | 369 | 84.8% (80.8% to 88.3%) | 71.3% (66.1% to 75.9%) |
| told by email | 360 | 67.5% (62.4% to 72.5%) | 312 | 85.3% (80.9% to 88.8%) | 69.5% (64.1% to 74.7%) |
| told by chat | 241 | 63.9% (57.6% to 69.8%) | 190 | 85.3% (79.5% to 90.5%) | 70.0% (63.1% to 76.3%) |
| told by phone | 295 | 76.6% (71.4% to 81.2%) | 242 | 88.8% (84.2% to 93.0%) | 83.1% (77.8% to 87.6%) |
| told no fact while being denied a return | 847 | 69.4% (66.1% to 72.5%) | 701 | 86.7% (84.0% to 89.2%) | 73.8% (70.4% to 76.9%) |
| told a fact while being denied a return | 49 | 71.4% (57.6% to 83.7%) | 43 | 81.4% (67.4% to 93.0%) | 79.1% (64.8% to 90.7%) |
| told no fact about a return approved but never sent | 883 | 69.7% (66.5% to 72.6%) | 735 | 86.8% (84.2% to 89.3%) | 73.9% (70.6% to 77.0%) |
| told a fact about a return approved but never sent (few) | 13 | 61.5% (33.3% to 85.7%) | 9 | 55.6% | 88.9% |
| 1 conversation | 148 | 71.0% (63.2% to 77.7%) | 132 | 86.4% (79.5% to 91.7%) | 78.8% (71.0% to 85.6%) |
| 2 or 3 conversations | 289 | 74.4% (69.1% to 79.4%) | 264 | 86.4% (81.7% to 90.5%) | 72.0% (66.3% to 77.0%) |
| 4 to 7 conversations | 269 | 68.0% (62.2% to 73.8%) | 219 | 87.7% (82.7% to 91.8%) | 78.5% (72.6% to 84.0%) |
| 8 or more conversations | 190 | 63.2% (55.7% to 70.4%) | 129 | 84.5% (77.3% to 90.7%) | 65.9% (57.4% to 73.7%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 71 | 8.5% (2.8% to 17.3%) | 41 | 68.3% (53.0% to 80.5%) | 87.8% (74.5% to 97.6%) | 150 | 1.3% (0.0% to 7.2%) |
| petite | 65 | 58.5% (46.2% to 70.6%) | 47 | 87.2% (74.8% to 95.7%) | 68.1% (53.2% to 80.8%) | 76 | 10.5% (4.0% to 19.5%) |
| tall | 56 | 62.5% (48.2% to 75.0%) | 36 | 83.3% (68.1% to 94.4%) | 72.2% (56.0% to 86.1%) | 49 | 2.0% (0.0% to 10.7%) |
| iphone_home | 51 | 78.4% (65.4% to 88.2%) | 46 | 89.1% (77.0% to 97.8%) | 95.7% (85.5% to 100.0%) | 70 | 1.4% (0.0% to 7.7%) |
| hates_assembly | 44 | 54.5% (40.1% to 68.3%) | 43 | 74.4% (59.8% to 86.1%) | 67.4% (52.5% to 81.4%) | 16 | 0.0% (0.0% to 19.4%) |
| hates_synthetics | 39 | 69.2% (53.4% to 82.5%) | 33 | 90.9% (76.4% to 100.0%) | 84.9% (69.1% to 97.0%) | 99 | 4.0% (0.9% to 10.0%) |
| android_home | 36 | 88.9% (74.7% to 97.2%) | 32 | 93.8% (79.8% to 100.0%) | 96.9% (84.3% to 100.0%) | 55 | 0.0% (0.0% to 6.5%) |
| wool_itch | 35 | 91.4% (77.6% to 100.0%) | 26 | 96.2% (81.1% to 100.0%) | 53.8% (34.6% to 73.1%) | 74 | 1.4% (0.0% to 7.3%) |
| no_apps | 34 | 94.1% (80.9% to 100.0%) | 34 | 100.0% (89.8% to 100.0%) | 97.1% (85.1% to 100.0%) | 20 | 5.0% (0.0% to 23.6%) |
| wide_feet | 34 | 100.0% (89.6% to 100.0%) | 26 | 92.3% (75.9% to 100.0%) | 65.4% (46.2% to 84.6%) | 43 | 9.3% (2.2% to 21.8%) |
| tiny_counter (few) | 27 | 59.3% (40.7% to 77.8%) | 26 | 76.9% (58.0% to 92.3%) | 73.1% (53.9% to 88.5%) | 32 | 0.0% (0.0% to 10.7%) |
| sleeps_hot (few) | 26 | 96.2% (81.1% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 75.0% (54.2% to 91.7%) | 15 | 6.7% (0.0% to 29.8%) |
| vegan (few) | 24 | 91.7% (74.2% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 100.0% (80.6% to 100.0%) | 41 | 9.8% (2.4% to 22.6%) |
| helps_parent (few) | 23 | 8.7% (0.0% to 26.8%) | 21 | 57.1% (36.5% to 81.0%) | 52.4% (32.4% to 71.7%) | 40 | 0.0% (0.0% to 9.6%) |
| low_sugar (few) | 23 | 87.0% (67.9% to 100.0%) | 18 | 100.0% (82.4% to 100.0%) | 66.7% (43.8% to 88.9%) | 20 | 0.0% (0.0% to 16.8%) |
| no_drilling (few) | 22 | 100.0% (85.1% to 100.0%) | 20 | 95.0% (76.4% to 100.0%) | 75.0% (53.1% to 90.0%) | 24 | 0.0% (0.0% to 13.8%) |
| partner_vetoes (few) | 22 | 36.4% (16.7% to 59.1%) | 14 | 92.9% (68.5% to 100.0%) | 71.4% (42.9% to 92.9%) | 57 | 0.0% (0.0% to 7.1%) |
| between_sizes (few) | 21 | 71.4% (50.0% to 90.5%) | 18 | 83.3% (60.8% to 100.0%) | 72.2% (49.1% to 88.9%) | 72 | 12.5% (5.4% to 22.9%) |
| small_hands (few) | 21 | 81.0% (60.0% to 95.2%) | 20 | 90.0% (69.9% to 100.0%) | 65.0% (43.3% to 85.0%) | 10 | 0.0% (0.0% to 27.8%) |
| induction_hob (few) | 20 | 100.0% (83.9% to 100.0%) | 18 | 100.0% (82.4% to 100.0%) | 55.6% (33.3% to 77.8%) | 24 | 0.0% (0.0% to 14.3%) |
| fragrance_sensitive (few) | 18 | 94.4% (74.2% to 100.0%) | 14 | 100.0% (78.5% to 100.0%) | 64.3% (38.8% to 85.7%) | 18 | 0.0% (0.0% to 18.4%) |
| no_plastic_food (few) | 16 | 100.0% (80.6% to 100.0%) | 15 | 93.3% (70.2% to 100.0%) | 86.7% (62.1% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| no_outdoor_space (few) | 15 | 100.0% (79.6% to 100.0%) | 11 | 90.9% (62.3% to 100.0%) | 81.8% (52.3% to 100.0%) | 18 | 0.0% (0.0% to 17.6%) |
| back_injury (few) | 14 | 92.9% (68.5% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 61.5% (30.8% to 84.6%) | 19 | 10.5% (0.0% to 31.4%) |
| nickel_allergy (few) | 14 | 92.9% (68.5% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 41.7% (16.7% to 68.0%) | 10 | 0.0% (0.0% to 27.8%) |
| big_dog (few) | 12 | 83.3% (55.2% to 100.0%) | 11 | 72.7% (43.4% to 100.0%) | 54.5% (27.3% to 81.8%) | 13 | 0.0% (0.0% to 24.2%) |
| gluten_free (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 81.8% (52.3% to 100.0%) | 15 | 0.0% (0.0% to 20.4%) |
| old_wiring (few) | 12 | 41.7% (16.7% to 68.0%) | 12 | 83.3% (55.2% to 100.0%) | 66.7% (39.1% to 91.7%) | 13 | 0.0% (0.0% to 22.8%) |
| one_event (few) | 12 | 16.7% (0.0% to 44.8%) | 12 | 75.0% (46.8% to 100.0%) | 41.7% (16.7% to 75.0%) | 24 | 0.0% (0.0% to 15.5%) |
| picky_cat (few) | 11 | 54.5% (27.3% to 81.8%) | 10 | 70.0% (39.7% to 100.0%) | 80.0% (49.0% to 100.0%) | 16 | 12.5% (0.0% to 37.0%) |
| heavy_chewer (few) | 10 | 70.0% (39.7% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 50.0% (20.0% to 80.0%) | 17 | 5.9% (0.0% to 27.0%) |
| low_vision (few) | 10 | 70.0% (39.7% to 100.0%) | 9 | 77.8% | 55.6% | 16 | 0.0% (0.0% to 20.4%) |
| narrow_feet (few) | 10 | 70.0% (39.7% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 50.0% (20.0% to 80.0%) | 22 | 0.0% (0.0% to 15.5%) |
| small_apartment (few) | 10 | 70.0% (39.7% to 100.0%) | 9 | 88.9% | 88.9% | 19 | 5.3% (0.0% to 24.6%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 5 | 0.0% |
| noise_sensitive (few) | 8 | 75.0% | 7 | 85.7% | 57.1% | 14 | 0.0% (0.0% to 21.5%) |
| mouthing_toddler (few) | 7 | 42.9% | 7 | 71.4% | 85.7% | 16 | 0.0% (0.0% to 21.5%) |
| big_head (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 8 | 37.5% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 10 | 0.0% (0.0% to 27.8%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 9 | 11.1% |
| wrist_injury (few) | 0 | - | 0 | - | - | 6 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 8,122 | 151 | 0.948 (0.932 to 0.964) | 56.3% (47.2% to 64.5%) | 1.0% (0.8% to 1.2%) |
| twins | 1,490 | 745 | 0.930 (0.917 to 0.942) | 72.2% (68.9% to 75.4%) | 2.9% (1.9% to 4.4%) |

### What the photos add

Everyday orders with a photo in view, 3,310: ranking score 0.760 (0.741 to 0.778) with photos, 0.770 (0.753 to 0.787) without, difference -0.010 (-0.016 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 554 | 88.8% (85.9% to 91.3%) | 88.6% (85.7% to 91.2%) | +0.2 (-0.8 to +1.1) |
| told by photo only | 160 | 76.9% (69.8% to 83.1%) | 58.1% (50.4% to 65.6%) | +18.8 (+11.9 to +25.6) |
| told in words and by photo | 30 | 93.3% (78.7% to 100.0%) | 93.3% (78.7% to 100.0%) | +0.0 (-13.1 to +13.1) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 202 | 157 | -0.00 (-0.11 to +0.11) | +0.01 (-0.09 to +0.11) | -0.03 (-0.13 to +0.06) |
| twins, over or somebody else's, against all others | 202 | 542 | -0.09 (-0.18 to +0.01) | -0.06 (-0.13 to +0.01) | -0.10 (-0.17 to -0.03) |
| twins, over | 107 | 157 | -0.03 (-0.15 to +0.10) | +0.05 (-0.05 to +0.15) | -0.03 (-0.12 to +0.07) |
| twins, somebody else's | 95 | 157 | +0.03 (-0.10 to +0.17) | -0.02 (-0.14 to +0.10) | -0.03 (-0.15 to +0.10) |
| twins, no problem with this product | 385 | 157 | +0.13 (+0.03 to +0.23) | +0.11 (+0.02 to +0.20) | +0.10 (+0.01 to +0.19) |
| everyday, any | 652 | 7102 | +0.08 (+0.01 to +0.14) | +0.04 (-0.01 to +0.09) | +0.04 (-0.01 to +0.09) |
| everyday, over | 26 | 7102 | +0.09 (-0.15 to +0.33) | +0.18 (-0.01 to +0.38) | +0.15 (-0.02 to +0.32) |
| everyday, no problem with this product | 630 | 7102 | +0.08 (+0.02 to +0.14) | +0.04 (-0.01 to +0.09) | +0.04 (-0.01 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 10,047 | 0 | 0 | 70,094,268 | 5,281 | 41,510 | 0.63 |
| test | tables | 10,049 | 0 | 0 | 41,952,814 | 3,287 | 25,240 | 0.48 |
| test | no_photos | 3,904 | 0 | 0 | 35,677,977 | 7,861 | 39,870 | 0.58 |
| past | messy | 5,139 | 0 | 0 | 21,735,343 | 3,178 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KGQBVNCNXGW | Women's Button-Front Knit Top, 3/4 Sleeve | 14% | 21% | 46% | 25% | 49% | no |
| Twins: told by photo only | K6FRS63PH64 | Ergonomic Mesh Office Chair with Headrest | 20% | 19% | 30% | 19% | 43% | no |
| Twins: told something that is no problem with this product | KZSVMXHC2FM | Fair Isle Alpaca Sweater | 12% | 12% | 19% | 13% | 20% | no |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 17% | 26% | no |
| Twins: told nothing on the subject | KSGHKRY7AMZ | Ergonomic Mesh Office Chair with Headrest | 13% | 12% | 15% | 12% | 9% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 32% | 70% | yes |
| Everyday: runs into something a photo showed | KBMQFGM5AJE | Gold-Tone Hoop Earrings, 3 Pairs | 6% | 6% | 37% | 8% | 16% | no |
| Everyday: runs into something never told | K8KPGJE668T | Bagless Upright Vacuum | 15% | 14% | 28% | 13% | 77% | yes |
| Everyday: a false lead | KEQK4SJ6XWY | 3-in-1 Magnetic Wireless Charging Stand | 14% | 12% | 13% | 12% | 8% | no |
| Everyday: runs into nothing and came back | K3YF4F74NBV | Women's Half-Zip Fleece Pullover | 36% | 34% | 20% | 33% | 22% | yes |
| Everyday: runs into nothing and was kept | K54P9MK3JFB | Cordless Stick Vacuum, 60 min Runtime | 14% | 17% | 11% | 17% | 16% | no |
| All test orders: the customer told a fact while being denied a return | K2DC4HMRVAP | Women's Lightweight Puffer Vest | 16% | 24% | 26% | 26% | 30% | no |
