# Report: live-test

> **PROVISIONAL: 6,925 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 3,543 of 9,410 past orders.**

Made 2026-12-30 16:42 UTC from 6,925 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.090 to -0.072), n = 5,889 of 2,961 customers<br>What M1 can show is limited: 111 of these orders (1.9% (1.5% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.080 (-0.089 to -0.071), n = 5,889 of 2,961 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.003 to +0.001), n = 5,889 of 2,961 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.007 to +0.005). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.031 to -0.019), n = 5,889 of 2,961 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.2% (83.6% to 90.3%), n = 414<br>Google minus GBM, hard twins: right twins +8.9 (+4.4 to +13.5) points, n = 414<br>Hard pairs whose other customer told of something harmless here, 269: Google 84.8% (79.9% to 88.8%), GBM 77.0% (71.6% to 81.8%).<br>Hard pairs whose other customer told of something over, and said so, 72: Google 95.8% (88.4% to 100.0%), GBM 80.6% (70.0% to 88.9%).<br>Of these, an agent answered that it does not stand in the way, 40: Google 95.0% (83.5% to 100.0%), GBM 75.0% (59.8% to 87.5%).<br>Of these, an agent did not answer that it does not stand in the way, 32: Google 96.9% (84.3% to 100.0%), GBM 87.5% (71.9% to 96.9%).<br>Hard pairs whose other customer told of somebody else's problem, 73: Google 87.7% (78.2% to 94.5%), GBM 80.8% (70.3% to 89.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.0 to 3.8) points, n = 5,889 of 2,961 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.0 to +3.8) points, n = 5,889 of 2,961 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 79.4% (68.4% to 88.2%), n = 68<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 67.7% (55.8% to 77.9%), n = 68<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +11.8 (+2.9 to +20.6) points, n = 68<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 68 pairs: 79.4% (68.4% to 88.2%) with photos, 67.7% (55.8% to 77.9%) without. The photos move Google from the wrong customer to the right one in 9 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 40 pairs remain without the 28 in which a customer's words describe another view than the picture: 75.0% (59.8% to 87.5%) with photos, 62.5% (47.0% to 77.5%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1.<br>All 77 hard pairs told by photo only: 81.8% (71.8% to 89.6%) with photos, 70.1% (59.2% to 79.2%) without. The photos move Google from the wrong customer to the right one in 10 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.8% (44.7% to 66.4%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.013 (-0.148 to 0.121), n = 104 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.002 to +0.003), n = 5,889 of 2,961 customers<br>The gain is too small to matter. |

## Everyday orders: 5,889, of 2,961 customers

Orders of one customer are alike, so they tell as much as 4,223 independent orders would about the true odds, and as 5,488 about what came back.

14.0% (13.1% to 14.9%) came back. Saying that of every order would give a log loss of 0.405 (0.389 to 0.422).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.826 (0.814 to 0.835) | 0.745 (0.727 to 0.763) | 0.357 (0.342 to 0.373) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM | 0.836 (0.825 to 0.845) | 0.749 (0.731 to 0.767) | 0.356 (0.340 to 0.371) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.5) |
| Google | 0.755 (0.742 to 0.768) | 0.723 (0.705 to 0.742) | 0.375 (0.360 to 0.390) | 3.4 (3.0 to 3.8) | +3.4 (+3.0 to +3.8) |
| GBM + Google | 0.835 (0.824 to 0.844) | 0.749 (0.731 to 0.766) | 0.356 (0.341 to 0.372) | 0.9 (0.6 to 1.2) | -0.5 (-0.8 to -0.2) |
| GBM, same formula without Google | 0.836 (0.825 to 0.845) | 0.749 (0.731 to 0.767) | 0.356 (0.340 to 0.372) | 0.9 (0.6 to 1.2) | -0.6 (-0.9 to -0.3) |
| GBM, tables only | 0.835 (0.825 to 0.845) | 0.747 (0.729 to 0.764) | 0.357 (0.342 to 0.372) | 0.4 (0.3 to 0.8) | +0.3 (+0.0 to +0.7) |
| GBM told the facts by hand | 0.838 (0.827 to 0.847) | 0.753 (0.735 to 0.770) | 0.353 (0.338 to 0.369) | 0.4 (0.3 to 0.8) | +0.2 (-0.1 to +0.5) |
| Google, tables only | 0.780 (0.767 to 0.792) | 0.727 (0.708 to 0.745) | 0.366 (0.351 to 0.383) | 1.2 (0.9 to 1.6) | +1.1 (+0.8 to +1.5) |
| Average of GBM and Google | 0.812 (0.800 to 0.822) | 0.741 (0.723 to 0.758) | 0.360 (0.346 to 0.375) | 1.8 (1.5 to 2.1) | +1.8 (+1.5 to +2.1) |
| The product's past return rate | 0.765 (0.751 to 0.778) | 0.722 (0.703 to 0.740) | 0.367 (0.352 to 0.383) | 0.2 (0.2 to 0.7) | +0.1 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.811 (0.795 to 0.827) | 0.317 (0.300 to 0.332) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.013 to -0.007) | -0.004 (-0.008 to -0.001) | +0.002 (+0.000 to +0.003) |
| Regression minus Google | +0.070 (+0.061 to +0.080) | +0.022 (+0.013 to +0.031) | -0.018 (-0.023 to -0.013) |
| Regression minus GBM + Google | -0.009 (-0.013 to -0.006) | -0.004 (-0.008 to +0.000) | +0.001 (-0.001 to +0.003) |
| GBM minus Google | +0.081 (+0.072 to +0.090) | +0.026 (+0.017 to +0.035) | -0.019 (-0.025 to -0.015) |
| GBM minus GBM + Google | +0.001 (-0.001 to +0.003) | +0.000 (-0.002 to +0.002) | -0.001 (-0.002 to +0.001) |
| Google minus GBM + Google | -0.080 (-0.087 to -0.072) | -0.025 (-0.033 to -0.018) | +0.019 (+0.014 to +0.024) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.5% (14.6% to 16.4%) | 27.8% (26.6% to 28.8%) | 46.2% (44.9% to 47.4%) |
| GBM | 16.0% (15.2% to 17.0%) | 28.5% (27.3% to 29.5%) | 47.0% (45.8% to 48.2%) |
| Google | 14.2% (13.3% to 15.1%) | 26.2% (24.9% to 27.3%) | 43.5% (42.1% to 44.8%) |
| GBM + Google | 16.4% (15.4% to 17.2%) | 28.5% (27.4% to 29.6%) | 47.1% (45.8% to 48.2%) |
| GBM, same formula without Google | 16.0% (15.2% to 17.0%) | 28.5% (27.3% to 29.5%) | 47.0% (45.8% to 48.2%) |
| GBM, tables only | 16.0% (15.0% to 16.8%) | 27.9% (26.8% to 29.1%) | 46.7% (45.4% to 47.9%) |
| GBM told the facts by hand | 16.7% (15.8% to 17.6%) | 28.7% (27.6% to 29.8%) | 47.4% (46.1% to 48.5%) |
| Google, tables only | 15.1% (14.2% to 15.9%) | 26.4% (25.2% to 27.5%) | 44.3% (43.1% to 45.7%) |
| Average of GBM and Google | 16.0% (15.0% to 16.8%) | 27.3% (26.2% to 28.5%) | 46.0% (44.8% to 47.3%) |
| The product's past return rate | 13.0% (12.1% to 14.0%) | 24.0% (22.9% to 25.2%) | 42.7% (41.4% to 44.1%) |
| True odds (the ceiling) | 24.9% (24.2% to 25.6%) | 39.0% (38.1% to 39.9%) | 56.5% (55.6% to 57.4%) |

## Twin orders: 1,036, of 1,036 customers

25.9% (23.5% to 28.2%) came back. Saying that of every order would give a log loss of 0.572 (0.546 to 0.596).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.536 (0.493 to 0.572) | 0.623 (0.586 to 0.659) | 0.590 (0.549 to 0.633) | 8.5 (7.9 to 9.2) | -8.5 (-9.2 to -7.8) |
| GBM | 0.671 (0.638 to 0.701) | 0.667 (0.629 to 0.702) | 0.557 (0.520 to 0.595) | 6.9 (6.2 to 7.5) | -6.9 (-7.5 to -6.2) |
| Google | 0.642 (0.607 to 0.673) | 0.674 (0.638 to 0.711) | 0.603 (0.569 to 0.639) | 9.1 (8.2 to 10.5) | +9.0 (+7.7 to +10.3) |
| GBM + Google | 0.733 (0.704 to 0.758) | 0.691 (0.654 to 0.725) | 0.540 (0.506 to 0.576) | 6.0 (5.4 to 6.7) | -6.0 (-6.7 to -5.4) |
| GBM, same formula without Google | 0.671 (0.638 to 0.701) | 0.667 (0.629 to 0.702) | 0.563 (0.525 to 0.602) | 8.1 (7.5 to 8.7) | -8.1 (-8.7 to -7.5) |
| GBM, tables only | 0.541 (0.498 to 0.577) | 0.620 (0.583 to 0.655) | 0.593 (0.552 to 0.635) | 8.9 (8.3 to 9.6) | -8.9 (-9.5 to -8.2) |
| GBM told the facts by hand | 0.798 (0.776 to 0.819) | 0.716 (0.678 to 0.751) | 0.515 (0.485 to 0.547) | 1.7 (1.2 to 2.5) | -1.7 (-2.3 to -1.0) |
| Google, tables only | 0.535 (0.492 to 0.572) | 0.621 (0.584 to 0.657) | 0.590 (0.549 to 0.631) | 7.0 (6.3 to 7.9) | -6.5 (-7.2 to -5.8) |
| Average of GBM and Google | 0.697 (0.666 to 0.724) | 0.689 (0.654 to 0.725) | 0.531 (0.502 to 0.560) | 2.8 (2.2 to 3.8) | +1.1 (+0.2 to +2.0) |
| The product's past return rate | 0.491 (0.448 to 0.527) | 0.603 (0.567 to 0.639) | 0.598 (0.556 to 0.642) | 8.8 (8.1 to 9.5) | -8.8 (-9.5 to -8.1) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.784 (0.751 to 0.815) | 0.470 (0.440 to 0.503) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.136 (-0.157 to -0.118) | -0.044 (-0.060 to -0.028) | +0.033 (+0.024 to +0.042) |
| Regression minus Google | -0.106 (-0.154 to -0.064) | -0.051 (-0.089 to -0.012) | -0.013 (-0.056 to +0.030) |
| Regression minus GBM + Google | -0.197 (-0.223 to -0.175) | -0.068 (-0.089 to -0.046) | +0.050 (+0.037 to +0.062) |
| GBM minus Google | +0.029 (-0.008 to +0.066) | -0.006 (-0.040 to +0.026) | -0.046 (-0.084 to -0.009) |
| GBM minus GBM + Google | -0.061 (-0.072 to -0.052) | -0.024 (-0.034 to -0.014) | +0.017 (+0.011 to +0.023) |
| Google minus GBM + Google | -0.091 (-0.121 to -0.060) | -0.017 (-0.042 to +0.009) | +0.063 (+0.030 to +0.097) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.0% (8.1% to 10.4%) | 17.8% (16.0% to 19.2%) | 30.2% (28.5% to 32.1%) |
| GBM | 10.2% (9.1% to 11.2%) | 20.6% (19.1% to 22.0%) | 35.5% (33.4% to 37.2%) |
| Google | 8.0% (6.9% to 8.9%) | 17.1% (15.7% to 18.5%) | 31.4% (29.5% to 33.2%) |
| GBM + Google | 11.2% (10.2% to 12.3%) | 20.5% (19.2% to 22.1%) | 37.0% (35.1% to 38.7%) |
| GBM, same formula without Google | 10.2% (9.1% to 11.2%) | 20.6% (19.1% to 22.0%) | 35.5% (33.4% to 37.2%) |
| GBM, tables only | 9.4% (8.2% to 10.4%) | 17.4% (15.7% to 18.9%) | 31.0% (29.0% to 32.8%) |
| GBM told the facts by hand | 11.7% (10.7% to 12.7%) | 22.6% (21.3% to 23.8%) | 39.3% (37.7% to 41.0%) |
| Google, tables only | 8.5% (7.3% to 9.6%) | 17.2% (15.7% to 18.9%) | 31.8% (30.1% to 33.8%) |
| Average of GBM and Google | 11.3% (10.1% to 12.2%) | 19.3% (18.0% to 20.8%) | 34.1% (32.1% to 35.6%) |
| The product's past return rate | 8.7% (8.1% to 9.5%) | 16.3% (15.4% to 17.4%) | 29.9% (28.4% to 31.4%) |
| True odds (the ceiling) | 14.6% (14.0% to 15.1%) | 26.5% (25.7% to 27.4%) | 46.0% (44.7% to 47.2%) |

## Twins: 518 pairs, 414 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 414 | All pairs, 518 | The other customer told something that is no problem with this product, 269 | The other customer told only of something that is over, and said so, 72 | The other customer told only of somebody else's problem, 73 | The other customer told nothing on the subject, 104 |
|---|---|---|---|---|---|---|
| Regression | 52.9% (47.8% to 57.7%) | 49.8% (45.4% to 54.1%) | 52.8% (46.8% to 59.1%) | 54.2% (42.7% to 66.7%) | 52.0% (40.8% to 63.1%) | 37.5% (27.9% to 48.1%) |
| GBM | 78.3% (74.0% to 82.1%) | 73.4% (69.4% to 77.0%) | 77.0% (71.6% to 81.6%) | 80.6% (70.0% to 88.9%) | 80.8% (70.3% to 89.0%) | 53.8% (43.3% to 63.5%) |
| Google | 87.2% (83.6% to 90.3%) | 86.1% (82.8% to 89.2%) | 84.8% (79.9% to 88.8%) | 95.8% (88.4% to 100.0%) | 87.7% (78.2% to 94.5%) | 81.7% (73.2% to 88.5%) |
| GBM + Google | 88.2% (84.7% to 91.3%) | 85.1% (81.8% to 88.0%) | 85.9% (81.2% to 89.6%) | 93.1% (84.8% to 98.6%) | 91.8% (83.2% to 97.3%) | 73.1% (63.5% to 81.7%) |
| GBM, same formula without Google | 78.3% (74.0% to 82.1%) | 73.4% (69.4% to 77.0%) | 77.0% (71.6% to 81.6%) | 80.6% (70.0% to 88.9%) | 80.8% (70.3% to 89.0%) | 53.8% (43.3% to 63.5%) |
| GBM, tables only | 54.6% (49.5% to 59.3%) | 50.6% (46.3% to 54.9%) | 52.0% (46.1% to 58.0%) | 59.7% (48.2% to 70.8%) | 58.9% (47.4% to 69.9%) | 34.6% (25.0% to 44.2%) |
| GBM told the facts by hand | 94.0% (91.2% to 96.1%) | 93.2% (90.8% to 95.4%) | 97.4% (94.7% to 99.3%) | 76.4% (65.4% to 86.1%) | 98.6% (92.6% to 100.0%) | 90.4% (83.2% to 95.2%) |
| Google, tables only | 56.8% (51.9% to 61.5%) | 52.9% (48.3% to 57.3%) | 52.0% (46.1% to 57.9%) | 68.1% (56.6% to 77.8%) | 63.0% (51.5% to 74.0%) | 37.5% (27.9% to 47.1%) |
| Average of GBM and Google | 88.6% (85.2% to 91.5%) | 86.5% (83.3% to 89.4%) | 86.6% (82.0% to 90.3%) | 94.4% (86.6% to 98.6%) | 90.4% (81.5% to 97.3%) | 77.9% (69.0% to 85.6%) |
| The product's past return rate | 50.0% (45.2% to 54.8%) | 50.0% (45.7% to 54.3%) | 50.0% (44.1% to 55.9%) | 50.0% (38.8% to 61.3%) | 50.0% (38.8% to 61.2%) | 50.0% (40.6% to 59.4%) |
| True odds (the ceiling) | 97.6% (95.6% to 99.0%) | 97.9% (96.2% to 99.0%) | 98.1% (95.7% to 99.6%) | 98.6% (92.5% to 100.0%) | 94.5% (86.7% to 98.6%) | 99.0% (94.8% to 100.0%) |
| Google, no photos | 84.8% (81.0% to 88.2%) | 82.2% (78.7% to 85.5%) | 81.4% (75.8% to 85.6%) | 94.4% (86.6% to 98.6%) | 87.7% (78.2% to 94.5%) | 72.1% (62.5% to 79.8%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (45.3% to 54.9%) | 50.2% (45.9% to 54.5%) |
| More returns refused | 49.9% (45.1% to 54.7%) | 50.0% (45.7% to 54.3%) |
| More text by the customer | 51.6% (46.8% to 56.4%) | 51.2% (46.7% to 55.6%) |
| More conversations | 50.0% (45.2% to 54.8%) | 48.8% (44.6% to 53.1%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 111 | 0.70 (0.56 to 0.80) | 0.71 (0.57 to 0.81) | 0.41 (0.22 to 0.57) | 0.72 (0.60 to 0.82) |
| Runs into something told in words only | 95 | 0.70 (0.54 to 0.81) | 0.71 (0.55 to 0.83) | 0.35 (0.14 to 0.54) | 0.70 (0.55 to 0.82) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 15 | 0.59 (0.04 to 0.89) | 0.65 (0.16 to 0.91) | 0.61 (0.11 to 0.92) | 0.76 (0.34 to 0.96) |
| Runs into something never told | 149 | 0.72 (0.62 to 0.80) | 0.73 (0.64 to 0.81) | 0.70 (0.59 to 0.77) | 0.74 (0.65 to 0.81) |
| Runs into nothing | 5,629 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 493 | 0.84 (0.80 to 0.87) | 0.84 (0.80 to 0.87) | 0.73 (0.67 to 0.77) | 0.84 (0.80 to 0.87) |
| Last contact by email | 2,091 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 1,459 | 0.81 (0.79 to 0.83) | 0.82 (0.80 to 0.84) | 0.74 (0.71 to 0.77) | 0.82 (0.80 to 0.84) |
| Last contact by phone | 2,339 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.74 to 0.78) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,013 | 0.78 (0.75 to 0.81) | 0.80 (0.77 to 0.82) | 0.74 (0.71 to 0.78) | 0.80 (0.77 to 0.82) |
| 2 or 3 conversations | 1,608 | 0.82 (0.80 to 0.84) | 0.83 (0.80 to 0.84) | 0.76 (0.73 to 0.78) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 1,657 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| 8 or more conversations | 1,611 | 0.87 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.78 (0.75 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,167 | 0.84 (0.82 to 0.87) | 0.85 (0.83 to 0.87) | 0.75 (0.71 to 0.78) | 0.85 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 25 | 0.67 (0.27 to 0.86) | 0.72 (0.33 to 0.90) | 0.54 (-0.00 to 0.82) | 0.71 (0.33 to 0.90) |
| Never denied a return | 4,722 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,230 | 0.83 (0.81 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.80) | 0.85 (0.82 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 9 | 0.62 | 0.63 | 0.85 | 0.67 |
| No approved return left unsent | 4,659 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 747 | 0.75 (0.71 to 0.78) | 0.76 (0.72 to 0.79) | 0.69 (0.65 to 0.73) | 0.75 (0.71 to 0.79) |
| Customer for a year or more | 5,142 | 0.83 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 348 | 0.72 (0.65 to 0.77) | 0.75 (0.69 to 0.80) | 0.62 (0.55 to 0.69) | 0.74 (0.68 to 0.79) |
| On sale for 3 months or more | 5,541 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 3,632 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 2,257 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 470 | 76.8% (72.7% to 80.5%) | 385 | 88.3% (84.7% to 91.4%) | 81.6% (77.4% to 85.7%) |
| told by photo only | 112 | 41.1% (32.1% to 50.3%) | 111 | 77.5% (68.9% to 84.7%) | 44.1% (35.3% to 53.4%) |
| told in words and by photo | 36 | 80.6% (64.9% to 92.1%) | 22 | 90.9% (72.2% to 100.0%) | 77.3% (56.6% to 90.9%) |
| never told | 144 | 2.8% (0.7% to 6.9%) | 0 | - | - |
| told less than 3 months ago | 48 | 68.8% (54.4% to 81.6%) | 24 | 100.0% (86.2% to 100.0%) | 83.3% (64.1% to 95.8%) |
| told 3 to 12 months ago | 140 | 75.0% (67.0% to 82.1%) | 119 | 88.2% (81.2% to 93.3%) | 69.8% (61.0% to 77.3%) |
| told 1 to 2 years ago | 139 | 69.8% (61.7% to 77.0%) | 119 | 85.7% (78.3% to 91.6%) | 79.8% (71.7% to 86.6%) |
| told more than 2 years ago | 291 | 69.1% (63.5% to 75.0%) | 256 | 84.0% (79.0% to 88.3%) | 71.1% (65.3% to 76.6%) |
| told by email | 249 | 68.3% (62.3% to 73.7%) | 220 | 84.1% (78.7% to 88.6%) | 69.1% (62.7% to 74.8%) |
| told by chat | 170 | 66.5% (58.9% to 73.4%) | 134 | 85.8% (78.9% to 91.0%) | 69.4% (61.2% to 76.9%) |
| told by phone | 199 | 76.9% (70.5% to 82.5%) | 164 | 89.0% (83.3% to 93.9%) | 82.3% (75.8% to 88.4%) |
| told no fact while being denied a return | 590 | 70.3% (66.5% to 74.1%) | 493 | 86.6% (83.3% to 89.7%) | 73.0% (68.9% to 76.9%) |
| told a fact while being denied a return (few) | 28 | 75.0% (56.6% to 89.3%) | 25 | 76.0% (56.0% to 92.0%) | 80.0% (60.9% to 92.0%) |
| told no fact about a return approved but never sent | 610 | 70.7% (66.9% to 74.2%) | 514 | 86.2% (82.9% to 89.1%) | 73.4% (69.4% to 77.0%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 103 | 70.9% (61.5% to 78.8%) | 91 | 87.9% (79.6% to 94.5%) | 76.9% (67.3% to 85.7%) |
| 2 or 3 conversations | 203 | 74.9% (68.5% to 80.8%) | 187 | 85.0% (79.1% to 89.8%) | 72.2% (65.2% to 78.6%) |
| 4 to 7 conversations | 185 | 69.2% (62.2% to 75.4%) | 153 | 86.3% (79.9% to 91.5%) | 79.1% (72.0% to 85.0%) |
| 8 or more conversations | 127 | 65.3% (56.5% to 73.4%) | 87 | 86.2% (77.4% to 93.1%) | 62.1% (51.6% to 72.4%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 51 | 9.8% (2.0% to 21.0%) | 31 | 64.5% (46.9% to 80.7%) | 83.9% (67.4% to 96.8%) | 98 | 1.0% (0.0% to 5.6%) |
| petite | 47 | 61.7% (45.6% to 74.5%) | 36 | 86.1% (71.3% to 97.2%) | 66.7% (50.0% to 80.6%) | 58 | 10.3% (3.4% to 20.9%) |
| tall | 46 | 60.9% (45.6% to 75.6%) | 33 | 81.8% (65.6% to 93.9%) | 69.7% (52.7% to 84.9%) | 35 | 0.0% (0.0% to 10.4%) |
| iphone_home | 35 | 74.3% (57.9% to 88.6%) | 33 | 93.9% (80.4% to 100.0%) | 97.0% (84.7% to 100.0%) | 47 | 0.0% (0.0% to 7.6%) |
| hates_assembly (few) | 27 | 51.8% (33.3% to 70.4%) | 26 | 73.1% (53.8% to 88.5%) | 61.5% (42.3% to 80.8%) | 9 | 0.0% |
| no_apps (few) | 26 | 92.3% (75.9% to 100.0%) | 26 | 100.0% (87.1% to 100.0%) | 96.2% (81.1% to 100.0%) | 14 | 7.1% (0.0% to 31.5%) |
| hates_synthetics (few) | 25 | 72.0% (52.1% to 88.0%) | 20 | 95.0% (76.4% to 100.0%) | 90.0% (69.9% to 100.0%) | 70 | 2.9% (0.0% to 9.9%) |
| android_home (few) | 24 | 91.7% (74.2% to 100.0%) | 22 | 95.5% (78.2% to 100.0%) | 100.0% (85.1% to 100.0%) | 38 | 0.0% (0.0% to 9.2%) |
| wide_feet (few) | 24 | 100.0% (86.2% to 100.0%) | 20 | 90.0% (69.9% to 100.0%) | 70.0% (48.1% to 90.0%) | 29 | 6.9% (0.0% to 22.1%) |
| low_sugar (few) | 19 | 89.5% (68.6% to 100.0%) | 14 | 100.0% (78.5% to 100.0%) | 64.3% (35.7% to 85.7%) | 13 | 0.0% (0.0% to 24.2%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 19 | 0.0% (0.0% to 16.8%) |
| wool_itch (few) | 19 | 100.0% (83.2% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 55 | 0.0% (0.0% to 6.9%) |
| sleeps_hot (few) | 18 | 94.4% (74.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 76.5% (52.7% to 94.1%) | 12 | 8.3% (0.0% to 35.4%) |
| tiny_counter (few) | 18 | 72.2% (49.1% to 88.9%) | 18 | 77.8% (54.8% to 94.4%) | 61.1% (38.6% to 83.3%) | 22 | 0.0% (0.0% to 14.9%) |
| helps_parent (few) | 16 | 12.5% (0.0% to 36.0%) | 14 | 57.1% (28.6% to 85.7%) | 42.9% (14.3% to 71.4%) | 29 | 0.0% (0.0% to 12.9%) |
| vegan (few) | 16 | 100.0% (80.6% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 100.0% (74.1% to 100.0%) | 28 | 10.7% (0.0% to 27.2%) |
| between_sizes (few) | 14 | 64.3% (35.7% to 85.7%) | 12 | 83.3% (55.2% to 100.0%) | 66.7% (39.1% to 91.7%) | 50 | 14.0% (5.5% to 26.2%) |
| nickel_allergy (few) | 13 | 92.3% (66.7% to 100.0%) | 11 | 90.9% (62.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 10 | 0.0% (0.0% to 27.8%) |
| no_outdoor_space (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 88.9% | 77.8% | 11 | 0.0% (0.0% to 25.9%) |
| partner_vetoes (few) | 13 | 53.8% (23.1% to 84.6%) | 7 | 100.0% | 71.4% | 42 | 0.0% (0.0% to 9.2%) |
| small_hands (few) | 13 | 76.9% (49.7% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 53.8% (23.1% to 76.9%) | 7 | 0.0% |
| induction_hob (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 63.6% (35.4% to 90.9%) | 18 | 0.0% (0.0% to 18.4%) |
| fragrance_sensitive (few) | 11 | 100.0% (74.1% to 100.0%) | 9 | 100.0% | 66.7% | 15 | 0.0% (0.0% to 21.5%) |
| back_injury (few) | 10 | 90.0% (59.6% to 100.0%) | 9 | 77.8% | 66.7% | 11 | 9.1% (0.0% to 37.7%) |
| no_plastic_food (few) | 10 | 100.0% (72.2% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 8 | 0.0% |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 10 | 0.0% (0.0% to 27.8%) |
| gluten_free (few) | 9 | 100.0% | 8 | 100.0% | 87.5% | 10 | 0.0% (0.0% to 27.8%) |
| one_event (few) | 9 | 11.1% | 9 | 88.9% | 44.4% | 19 | 0.0% (0.0% to 19.4%) |
| picky_cat (few) | 9 | 55.6% | 8 | 75.0% | 75.0% | 11 | 18.2% (0.0% to 48.3%) |
| heavy_chewer (few) | 7 | 71.4% | 7 | 100.0% | 57.1% | 11 | 9.1% (0.0% to 37.7%) |
| weak_wifi (few) | 7 | 85.7% | 7 | 71.4% | 71.4% | 4 | 0.0% |
| low_vision (few) | 6 | 66.7% | 5 | 60.0% | 60.0% | 12 | 0.0% (0.0% to 25.9%) |
| old_wiring (few) | 6 | 33.3% | 6 | 66.7% | 66.7% | 7 | 0.0% |
| mouthing_toddler (few) | 5 | 20.0% | 5 | 80.0% | 80.0% | 11 | 0.0% (0.0% to 25.9%) |
| narrow_feet (few) | 5 | 80.0% | 5 | 80.0% | 20.0% | 18 | 0.0% (0.0% to 18.4%) |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 13 | 7.7% (0.0% to 33.3%) |
| narrow_stairs (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 5 | 20.0% |
| noise_sensitive (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 12 | 0.0% (0.0% to 24.2%) |
| big_head (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| old_tv (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 6 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 7 | 14.3% |
| wrist_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 5,590 | 100 | 0.950 (0.929 to 0.968) | 60.0% (49.7% to 69.6%) | 1.0% (0.7% to 1.3%) |
| twins | 1,036 | 518 | 0.926 (0.910 to 0.942) | 72.6% (68.5% to 76.6%) | 3.1% (1.7% to 5.0%) |

### What the photos add

Everyday orders with a photo in view, 2,257: ranking score 0.768 (0.748 to 0.787) with photos, 0.775 (0.755 to 0.793) without, difference -0.006 (-0.013 to -0.000).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 385 | 88.3% (84.7% to 91.4%) | 88.3% (84.7% to 91.4%) | +0.0 (-1.3 to +1.3) |
| told by photo only | 111 | 77.5% (68.9% to 84.7%) | 59.5% (50.2% to 68.5%) | +18.0 (+9.9 to +27.0) |
| told in words and by photo (few) | 22 | 90.9% (72.2% to 100.0%) | 90.9% (72.2% to 100.0%) | +0.0 (-16.8 to +16.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 145 | 104 | -0.01 (-0.15 to +0.12) | +0.04 (-0.07 to +0.15) | -0.01 (-0.11 to +0.10) |
| twins, over or somebody else's, against all others | 145 | 373 | -0.13 (-0.24 to -0.01) | -0.04 (-0.13 to +0.05) | -0.08 (-0.17 to +0.01) |
| twins, over | 72 | 104 | -0.10 (-0.25 to +0.04) | +0.06 (-0.06 to +0.17) | -0.02 (-0.13 to +0.08) |
| twins, somebody else's | 73 | 104 | +0.08 (-0.08 to +0.26) | +0.02 (-0.11 to +0.17) | +0.01 (-0.13 to +0.16) |
| twins, no problem with this product | 269 | 104 | +0.16 (+0.03 to +0.29) | +0.11 (+0.00 to +0.21) | +0.09 (-0.01 to +0.20) |
| everyday, any | 458 | 4888 | +0.09 (+0.02 to +0.16) | +0.03 (-0.02 to +0.09) | +0.04 (-0.02 to +0.10) |
| everyday, over | 15 | 4888 | -0.05 (-0.37 to +0.26) | +0.13 (-0.10 to +0.37) | +0.07 (-0.16 to +0.31) |
| everyday, no problem with this product | 445 | 4888 | +0.09 (+0.02 to +0.17) | +0.03 (-0.02 to +0.09) | +0.04 (-0.02 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 6,925 | 0 | 0 | 48,118,582 | 5,231 | 41,501 | 0.64 |
| test | tables | 6,930 | 0 | 0 | 28,878,184 | 3,270 | 24,889 | 0.48 |
| test | no_photos | 2,669 | 0 | 0 | 24,340,671 | 7,756 | 39,861 | 0.58 |
| past | messy | 3,543 | 0 | 0 | 15,011,902 | 3,177 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KH2SKVRN35V | Bread Maker, 2 lb Loaf | 35% | 41% | 48% | 39% | 50% | yes |
| Twins: told by photo only | K2NFX4Q47H2 | Fleece Pullover Hoodie | 27% | 24% | 33% | 23% | 50% | yes |
| Twins: told something that is no problem with this product | KAKKECJCJTJ | Women's Petite Straight Jeans | 23% | 22% | 21% | 20% | 16% | no |
| Twins: told only old news or somebody else's problem | KKGJVG2V6Q5 | Countertop Convection Oven, 10 Functions | 15% | 12% | 15% | 12% | 12% | no |
| Twins: told nothing on the subject | KQEYN5D5CFW | Nonstick Griddle Pan, 11 in | 15% | 17% | 15% | 16% | 8% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 31% | 70% | yes |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 26% | 31% | yes |
| Everyday: runs into something never told | KKQC7228WK5 | Action Camera, 4K60, Waterproof | 19% | 21% | 27% | 20% | 64% | no |
| Everyday: a false lead | KSJC5Y5BP28 | Men's Corduroy Overshirt | 33% | 25% | 13% | 21% | 67% | yes |
| Everyday: runs into nothing and came back | KN8FGVYAHE3 | Women's Half-Zip Fleece Pullover | 26% | 23% | 20% | 20% | 23% | yes |
| Everyday: runs into nothing and was kept | KZNJX933732 | Women's Cotton Briefs, 10-Pack | 6% | 6% | 11% | 7% | 6% | no |
| All test orders: the customer told a fact while being denied a return | KP7K9TY22FN | Giant Breed Orthopedic Bed, 54 in | 18% | 23% | 21% | 22% | 28% | no |
