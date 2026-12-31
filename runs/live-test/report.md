# Report: live-test

> **PROVISIONAL: 8,179 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 4,202 of 9,410 past orders.**

Made 2026-12-31 00:45 UTC from 8,179 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.089 to -0.073), n = 6,965 of 3,243 customers<br>What M1 can show is limited: 134 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.011 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.089 to -0.072), n = 6,965 of 3,243 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 6,965 of 3,243 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.002). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.030 to -0.018), n = 6,965 of 3,243 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.1% (83.8% to 90.0%), n = 481<br>Google minus GBM, hard twins: right twins +8.7 (+4.6 to +12.8) points, n = 481<br>Hard pairs whose other customer told of something harmless here, 319: Google 85.6% (81.3% to 89.0%), GBM 77.1% (72.2% to 81.5%).<br>Hard pairs whose other customer told of something over, and said so, 80: Google 91.2% (83.0% to 97.5%), GBM 80.0% (70.0% to 88.8%).<br>Of these, an agent answered that it does not stand in the way, 46: Google 89.1% (77.0% to 97.8%), GBM 73.9% (59.7% to 87.0%).<br>Of these, an agent did not answer that it does not stand in the way, 34: Google 94.1% (80.9% to 100.0%), GBM 88.2% (73.4% to 97.1%).<br>Hard pairs whose other customer told of somebody else's problem, 82: Google 89.0% (80.4% to 95.1%), GBM 81.7% (72.0% to 90.2%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (3.1 to 3.8) points, n = 6,965 of 3,243 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+3.1 to +3.8) points, n = 6,965 of 3,243 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 81.2% (71.6% to 89.4%), n = 85<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 68.2% (57.7% to 77.6%), n = 85<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +12.9 (+5.1 to +21.2) points, n = 85<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 85 pairs: 81.2% (71.6% to 89.4%) with photos, 68.2% (57.7% to 77.6%) without. The photos move Google from the wrong customer to the right one in 12 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 52 pairs remain without the 33 in which a customer's words describe another view than the picture: 78.8% (66.0% to 88.5%) with photos, 65.4% (51.8% to 78.8%) without. The photos move Google from the wrong customer to the right one in 8 pairs and from the right one to the wrong one in 1.<br>All 94 hard pairs told by photo only: 83.0% (74.1% to 90.4%) with photos, 70.2% (60.3% to 78.7%) without. The photos move Google from the wrong customer to the right one in 13 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.8% (44.7% to 64.5%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.019 (-0.144 to 0.100), n = 126 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.000 (-0.002 to +0.002), n = 6,965 of 3,243 customers<br>The gain is too small to matter. |

## Everyday orders: 6,965, of 3,243 customers

Orders of one customer are alike, so they tell as much as 4,732 independent orders would about the true odds, and as 6,448 about what came back.

14.2% (13.4% to 15.1%) came back. Saying that of every order would give a log loss of 0.409 (0.394 to 0.424).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.827 (0.817 to 0.837) | 0.745 (0.728 to 0.761) | 0.360 (0.346 to 0.374) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM | 0.837 (0.828 to 0.846) | 0.749 (0.732 to 0.765) | 0.359 (0.344 to 0.372) | 0.4 (0.3 to 0.7) | +0.3 (-0.0 to +0.6) |
| Google | 0.757 (0.745 to 0.768) | 0.722 (0.704 to 0.739) | 0.380 (0.366 to 0.394) | 3.5 (3.1 to 3.8) | +3.5 (+3.1 to +3.8) |
| GBM + Google | 0.836 (0.826 to 0.845) | 0.748 (0.732 to 0.764) | 0.359 (0.345 to 0.373) | 0.7 (0.5 to 1.0) | +0.0 (-0.2 to +0.3) |
| GBM, same formula without Google | 0.837 (0.828 to 0.846) | 0.749 (0.732 to 0.765) | 0.359 (0.344 to 0.373) | 0.6 (0.4 to 0.9) | -0.1 (-0.4 to +0.2) |
| GBM, tables only | 0.837 (0.827 to 0.846) | 0.747 (0.730 to 0.763) | 0.360 (0.345 to 0.374) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM told the facts by hand | 0.839 (0.830 to 0.848) | 0.752 (0.735 to 0.768) | 0.357 (0.342 to 0.371) | 0.4 (0.3 to 0.7) | +0.3 (-0.0 to +0.5) |
| Google, tables only | 0.781 (0.769 to 0.792) | 0.726 (0.708 to 0.743) | 0.370 (0.355 to 0.385) | 1.3 (1.0 to 1.6) | +1.2 (+0.8 to +1.5) |
| Average of GBM and Google | 0.812 (0.802 to 0.823) | 0.740 (0.722 to 0.756) | 0.364 (0.350 to 0.378) | 1.9 (1.6 to 2.2) | +1.9 (+1.6 to +2.2) |
| The product's past return rate | 0.765 (0.752 to 0.776) | 0.722 (0.705 to 0.739) | 0.370 (0.355 to 0.385) | 0.2 (0.2 to 0.6) | +0.1 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.793 to 0.823) | 0.320 (0.306 to 0.335) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.014 to -0.008) | -0.004 (-0.007 to -0.001) | +0.002 (+0.000 to +0.003) |
| Regression minus Google | +0.070 (+0.062 to +0.079) | +0.023 (+0.015 to +0.031) | -0.020 (-0.025 to -0.015) |
| Regression minus GBM + Google | -0.009 (-0.013 to -0.006) | -0.004 (-0.007 to +0.000) | +0.001 (-0.001 to +0.003) |
| GBM minus Google | +0.081 (+0.073 to +0.089) | +0.027 (+0.019 to +0.035) | -0.021 (-0.026 to -0.017) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.002) | -0.001 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.080 (-0.087 to -0.072) | -0.027 (-0.034 to -0.019) | +0.021 (+0.016 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.5% (14.7% to 16.3%) | 27.9% (26.8% to 28.9%) | 46.2% (44.9% to 47.3%) |
| GBM | 16.3% (15.4% to 17.2%) | 28.3% (27.4% to 29.4%) | 47.0% (45.9% to 48.3%) |
| Google | 14.0% (13.2% to 14.9%) | 25.9% (24.8% to 27.0%) | 43.5% (42.1% to 44.6%) |
| GBM + Google | 16.2% (15.5% to 17.1%) | 28.5% (27.3% to 29.4%) | 47.0% (45.8% to 48.1%) |
| GBM, same formula without Google | 16.3% (15.4% to 17.2%) | 28.3% (27.4% to 29.4%) | 47.0% (45.9% to 48.3%) |
| GBM, tables only | 16.0% (15.1% to 16.8%) | 27.9% (26.9% to 29.0%) | 46.6% (45.3% to 47.8%) |
| GBM told the facts by hand | 16.7% (16.0% to 17.6%) | 28.6% (27.6% to 29.7%) | 47.3% (46.2% to 48.5%) |
| Google, tables only | 14.9% (14.1% to 15.7%) | 26.1% (25.1% to 27.2%) | 44.4% (43.1% to 45.6%) |
| Average of GBM and Google | 15.8% (14.9% to 16.5%) | 27.3% (26.2% to 28.4%) | 46.0% (44.8% to 47.2%) |
| The product's past return rate | 12.9% (12.0% to 13.8%) | 23.9% (22.9% to 25.0%) | 42.7% (41.4% to 43.9%) |
| True odds (the ceiling) | 24.9% (24.3% to 25.4%) | 39.0% (38.2% to 39.7%) | 56.5% (55.7% to 57.3%) |

## Twin orders: 1,214, of 1,214 customers

25.3% (22.9% to 27.8%) came back. Saying that of every order would give a log loss of 0.566 (0.540 to 0.592).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.537 (0.501 to 0.569) | 0.625 (0.590 to 0.657) | 0.579 (0.538 to 0.622) | 8.6 (8.0 to 9.3) | -8.6 (-9.2 to -7.9) |
| GBM | 0.673 (0.643 to 0.700) | 0.668 (0.634 to 0.701) | 0.547 (0.511 to 0.585) | 6.9 (6.3 to 7.5) | -6.9 (-7.5 to -6.3) |
| Google | 0.650 (0.619 to 0.678) | 0.669 (0.634 to 0.704) | 0.601 (0.569 to 0.635) | 8.6 (7.9 to 10.0) | +8.4 (+7.2 to +9.7) |
| GBM + Google | 0.734 (0.707 to 0.757) | 0.690 (0.655 to 0.723) | 0.530 (0.496 to 0.565) | 5.6 (5.0 to 6.2) | -5.6 (-6.1 to -5.0) |
| GBM, same formula without Google | 0.673 (0.643 to 0.700) | 0.668 (0.634 to 0.701) | 0.549 (0.512 to 0.588) | 7.6 (7.0 to 8.1) | -7.6 (-8.1 to -7.0) |
| GBM, tables only | 0.544 (0.508 to 0.576) | 0.622 (0.585 to 0.655) | 0.581 (0.540 to 0.625) | 8.9 (8.4 to 9.6) | -8.9 (-9.5 to -8.3) |
| GBM told the facts by hand | 0.800 (0.779 to 0.819) | 0.713 (0.679 to 0.746) | 0.511 (0.480 to 0.541) | 1.7 (1.2 to 2.3) | -1.7 (-2.3 to -1.1) |
| Google, tables only | 0.539 (0.502 to 0.574) | 0.624 (0.589 to 0.659) | 0.578 (0.539 to 0.619) | 7.2 (6.5 to 8.0) | -6.7 (-7.4 to -6.0) |
| Average of GBM and Google | 0.702 (0.674 to 0.727) | 0.686 (0.650 to 0.720) | 0.527 (0.498 to 0.557) | 2.9 (2.2 to 3.8) | +0.8 (-0.1 to +1.6) |
| The product's past return rate | 0.487 (0.451 to 0.521) | 0.603 (0.570 to 0.635) | 0.587 (0.545 to 0.631) | 8.9 (8.2 to 9.5) | -8.9 (-9.5 to -8.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.777 (0.747 to 0.806) | 0.471 (0.440 to 0.501) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.135 (-0.153 to -0.119) | -0.043 (-0.058 to -0.029) | +0.031 (+0.023 to +0.040) |
| Regression minus Google | -0.112 (-0.150 to -0.076) | -0.044 (-0.081 to -0.009) | -0.022 (-0.066 to +0.018) |
| Regression minus GBM + Google | -0.196 (-0.218 to -0.177) | -0.065 (-0.085 to -0.045) | +0.049 (+0.037 to +0.061) |
| GBM minus Google | +0.023 (-0.010 to +0.055) | -0.001 (-0.034 to +0.031) | -0.054 (-0.092 to -0.018) |
| GBM minus GBM + Google | -0.061 (-0.069 to -0.053) | -0.022 (-0.030 to -0.013) | +0.017 (+0.012 to +0.023) |
| Google minus GBM + Google | -0.084 (-0.111 to -0.056) | -0.021 (-0.046 to +0.006) | +0.071 (+0.040 to +0.106) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.0% (7.9% to 10.0%) | 17.4% (15.9% to 18.9%) | 30.9% (29.2% to 32.5%) |
| GBM | 10.2% (9.1% to 11.1%) | 20.2% (19.0% to 21.7%) | 36.1% (34.3% to 37.7%) |
| Google | 8.2% (7.3% to 9.2%) | 17.1% (15.8% to 18.2%) | 31.6% (30.0% to 33.2%) |
| GBM + Google | 11.5% (10.6% to 12.3%) | 20.7% (19.6% to 22.1%) | 37.4% (35.9% to 39.0%) |
| GBM, same formula without Google | 10.2% (9.1% to 11.1%) | 20.2% (19.0% to 21.7%) | 36.1% (34.3% to 37.7%) |
| GBM, tables only | 8.9% (7.9% to 10.0%) | 17.4% (15.9% to 18.9%) | 31.3% (29.5% to 33.1%) |
| GBM told the facts by hand | 11.6% (10.8% to 12.5%) | 23.0% (21.9% to 24.0%) | 39.8% (38.4% to 41.3%) |
| Google, tables only | 8.1% (7.1% to 9.3%) | 17.1% (15.9% to 18.7%) | 32.2% (30.6% to 34.0%) |
| Average of GBM and Google | 11.4% (10.3% to 12.3%) | 19.6% (18.4% to 21.0%) | 34.2% (32.4% to 35.6%) |
| The product's past return rate | 8.6% (8.0% to 9.3%) | 16.3% (15.3% to 17.2%) | 29.9% (28.4% to 31.2%) |
| True odds (the ceiling) | 14.5% (14.0% to 15.0%) | 26.5% (25.7% to 27.3%) | 46.0% (44.9% to 47.1%) |

## Twins: 607 pairs, 481 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 481 | All pairs, 607 | The other customer told something that is no problem with this product, 319 | The other customer told only of something that is over, and said so, 80 | The other customer told only of somebody else's problem, 82 | The other customer told nothing on the subject, 126 |
|---|---|---|---|---|---|---|
| Regression | 54.9% (50.3% to 59.3%) | 51.4% (47.3% to 55.4%) | 54.9% (49.4% to 60.2%) | 53.8% (42.5% to 65.0%) | 56.1% (45.3% to 67.1%) | 38.1% (29.4% to 46.8%) |
| GBM | 78.4% (74.5% to 82.1%) | 73.8% (70.2% to 77.3%) | 77.1% (72.2% to 81.4%) | 80.0% (70.0% to 88.8%) | 81.7% (72.0% to 89.0%) | 56.4% (47.6% to 65.1%) |
| Google | 87.1% (83.8% to 90.0%) | 86.2% (83.2% to 88.8%) | 85.6% (81.3% to 89.0%) | 91.2% (83.0% to 97.5%) | 89.0% (80.4% to 95.1%) | 82.5% (75.0% to 88.9%) |
| GBM + Google | 87.7% (84.5% to 90.6%) | 85.5% (82.5% to 88.3%) | 86.5% (82.3% to 90.0%) | 87.5% (78.5% to 95.0%) | 92.7% (84.9% to 97.6%) | 77.0% (68.9% to 83.5%) |
| GBM, same formula without Google | 78.4% (74.5% to 82.1%) | 73.8% (70.2% to 77.3%) | 77.1% (72.2% to 81.4%) | 80.0% (70.0% to 88.8%) | 81.7% (72.0% to 89.0%) | 56.4% (47.6% to 65.1%) |
| GBM, tables only | 55.5% (51.0% to 59.9%) | 51.4% (47.4% to 55.5%) | 53.3% (47.8% to 58.9%) | 60.0% (48.8% to 72.5%) | 59.8% (48.9% to 70.7%) | 35.7% (27.8% to 44.4%) |
| GBM told the facts by hand | 94.0% (91.5% to 96.0%) | 93.2% (91.0% to 95.2%) | 97.2% (94.7% to 98.8%) | 76.2% (65.9% to 85.0%) | 98.8% (93.4% to 100.0%) | 90.5% (84.1% to 95.2%) |
| Google, tables only | 56.8% (52.3% to 61.1%) | 52.9% (48.8% to 57.2%) | 53.3% (47.6% to 59.3%) | 63.7% (52.5% to 73.8%) | 63.4% (52.6% to 74.4%) | 38.1% (29.4% to 46.8%) |
| Average of GBM and Google | 88.6% (85.4% to 91.5%) | 86.8% (83.9% to 89.5%) | 86.8% (82.7% to 90.3%) | 92.5% (84.6% to 97.5%) | 91.5% (83.4% to 96.3%) | 80.2% (72.4% to 87.3%) |
| The product's past return rate | 50.0% (45.6% to 54.4%) | 50.0% (46.0% to 54.0%) | 50.0% (44.5% to 55.5%) | 50.0% (39.3% to 60.7%) | 50.0% (39.4% to 60.6%) | 50.0% (41.4% to 58.6%) |
| True odds (the ceiling) | 97.7% (96.0% to 99.0%) | 97.7% (96.2% to 98.9%) | 98.4% (96.4% to 99.7%) | 98.8% (93.2% to 100.0%) | 93.9% (86.5% to 98.8%) | 97.6% (93.2% to 100.0%) |
| Google, no photos | 84.4% (80.9% to 87.5%) | 82.2% (79.0% to 85.3%) | 81.8% (77.2% to 86.2%) | 90.0% (81.5% to 96.2%) | 89.0% (80.4% to 95.1%) | 73.8% (65.5% to 81.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (45.8% to 54.7%) | 50.2% (46.3% to 54.2%) |
| More returns refused | 49.9% (45.5% to 54.4%) | 50.0% (46.0% to 54.0%) |
| More text by the customer | 51.0% (46.5% to 55.7%) | 50.5% (46.5% to 54.5%) |
| More conversations | 50.9% (46.5% to 55.4%) | 50.0% (46.0% to 54.0%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 134 | 0.71 (0.59 to 0.81) | 0.73 (0.62 to 0.82) | 0.39 (0.20 to 0.55) | 0.74 (0.64 to 0.83) |
| Runs into something told in words only | 112 | 0.70 (0.57 to 0.82) | 0.71 (0.58 to 0.82) | 0.34 (0.15 to 0.53) | 0.72 (0.59 to 0.82) |
| Runs into something told by photo only (few) | 3 | -1.00 | -1.00 | -1.00 | -1.00 |
| Runs into something told in words and by photo (few) | 19 | 0.63 (0.17 to 0.88) | 0.69 (0.25 to 0.92) | 0.63 (0.21 to 0.84) | 0.77 (0.39 to 0.96) |
| Runs into something never told | 181 | 0.71 (0.61 to 0.78) | 0.72 (0.62 to 0.79) | 0.67 (0.58 to 0.75) | 0.72 (0.63 to 0.79) |
| Runs into nothing | 6,650 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.83 (0.83 to 0.84) |
| False lead: told, but said to be over, or no problem here | 578 | 0.84 (0.80 to 0.87) | 0.84 (0.81 to 0.87) | 0.73 (0.69 to 0.77) | 0.84 (0.80 to 0.87) |
| Last contact by email | 2,477 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 1,726 | 0.81 (0.79 to 0.84) | 0.83 (0.80 to 0.85) | 0.74 (0.72 to 0.77) | 0.83 (0.80 to 0.85) |
| Last contact by phone | 2,762 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,172 | 0.78 (0.76 to 0.81) | 0.80 (0.77 to 0.82) | 0.75 (0.71 to 0.77) | 0.80 (0.77 to 0.82) |
| 2 or 3 conversations | 1,910 | 0.82 (0.81 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 1,987 | 0.82 (0.80 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.82 to 0.85) |
| 8 or more conversations | 1,896 | 0.87 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.78 (0.75 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,376 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.71 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return (few) | 35 | 0.64 (0.31 to 0.83) | 0.73 (0.43 to 0.88) | 0.59 (0.29 to 0.78) | 0.73 (0.44 to 0.88) |
| Never denied a return | 5,589 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.85) | 0.76 (0.75 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,463 | 0.83 (0.82 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 11 | 0.59 | 0.66 | 0.84 | 0.71 |
| No approved return left unsent | 5,502 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 887 | 0.76 (0.72 to 0.79) | 0.76 (0.73 to 0.79) | 0.70 (0.66 to 0.74) | 0.76 (0.73 to 0.79) |
| Customer for a year or more | 6,078 | 0.83 (0.82 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 418 | 0.70 (0.63 to 0.75) | 0.74 (0.68 to 0.78) | 0.62 (0.55 to 0.68) | 0.73 (0.68 to 0.78) |
| On sale for 3 months or more | 6,547 | 0.83 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 4,275 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 2,690 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 552 | 75.9% (72.1% to 79.5%) | 450 | 88.0% (84.7% to 90.9%) | 81.3% (77.5% to 84.7%) |
| told by photo only | 133 | 41.3% (33.3% to 49.9%) | 130 | 78.5% (70.6% to 85.4%) | 46.2% (37.7% to 54.7%) |
| told in words and by photo | 45 | 77.8% (63.5% to 89.1%) | 27 | 92.6% (76.6% to 100.0%) | 81.5% (63.3% to 96.3%) |
| never told | 176 | 2.8% (0.6% to 6.5%) | 0 | - | - |
| told less than 3 months ago | 55 | 67.3% (53.9% to 79.6%) | 28 | 96.4% (82.3% to 100.0%) | 85.7% (68.5% to 96.4%) |
| told 3 to 12 months ago | 167 | 73.0% (65.6% to 80.1%) | 140 | 89.3% (83.1% to 94.3%) | 72.9% (65.0% to 80.7%) |
| told 1 to 2 years ago | 161 | 69.6% (62.1% to 77.0%) | 139 | 84.9% (78.0% to 90.6%) | 77.7% (70.1% to 84.2%) |
| told more than 2 years ago | 347 | 68.6% (63.5% to 73.6%) | 300 | 84.3% (79.8% to 88.3%) | 71.3% (66.0% to 76.2%) |
| told by email | 299 | 66.9% (61.1% to 72.0%) | 260 | 85.4% (80.6% to 89.6%) | 69.2% (63.4% to 74.6%) |
| told by chat | 200 | 64.5% (57.6% to 71.3%) | 156 | 84.6% (78.1% to 89.7%) | 70.5% (62.8% to 77.6%) |
| told by phone | 231 | 77.9% (72.1% to 83.3%) | 191 | 88.5% (83.2% to 92.7%) | 82.7% (76.7% to 88.0%) |
| told no fact while being denied a return | 693 | 69.5% (66.0% to 73.1%) | 575 | 86.6% (83.6% to 89.4%) | 73.4% (69.4% to 76.8%) |
| told a fact while being denied a return | 37 | 73.0% (56.8% to 86.5%) | 32 | 78.1% (61.3% to 90.6%) | 81.2% (64.7% to 93.8%) |
| told no fact about a return approved but never sent | 721 | 69.8% (66.1% to 73.0%) | 602 | 86.4% (83.4% to 89.0%) | 73.8% (70.1% to 77.1%) |
| told a fact about a return approved but never sent (few) | 9 | 66.7% | 5 | 60.0% | 80.0% |
| 1 conversation | 116 | 70.7% (61.9% to 78.5%) | 103 | 87.4% (79.6% to 93.2%) | 77.7% (68.7% to 85.4%) |
| 2 or 3 conversations | 234 | 75.2% (69.3% to 80.3%) | 215 | 85.1% (79.7% to 89.8%) | 72.1% (65.8% to 78.1%) |
| 4 to 7 conversations | 224 | 68.3% (61.9% to 74.2%) | 183 | 88.0% (82.5% to 92.3%) | 79.8% (73.4% to 85.2%) |
| 8 or more conversations | 156 | 62.8% (54.7% to 70.9%) | 106 | 84.0% (75.8% to 90.6%) | 63.2% (53.7% to 71.8%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 59 | 8.5% (1.7% to 18.4%) | 35 | 68.6% (52.0% to 82.9%) | 85.7% (70.6% to 97.1%) | 122 | 1.6% (0.0% to 8.7%) |
| petite | 55 | 58.2% (44.4% to 71.4%) | 41 | 85.4% (71.6% to 95.1%) | 68.3% (53.0% to 82.9%) | 65 | 12.3% (4.7% to 22.6%) |
| tall | 51 | 60.8% (46.7% to 73.3%) | 35 | 82.9% (67.3% to 94.3%) | 71.4% (54.9% to 85.7%) | 41 | 0.0% (0.0% to 9.0%) |
| iphone_home | 40 | 75.0% (59.8% to 87.5%) | 36 | 88.9% (74.7% to 97.2%) | 94.4% (81.9% to 100.0%) | 55 | 0.0% (0.0% to 6.5%) |
| hates_assembly | 34 | 52.9% (35.3% to 68.5%) | 33 | 72.7% (54.5% to 87.9%) | 63.6% (46.6% to 78.8%) | 11 | 0.0% (0.0% to 25.9%) |
| hates_synthetics | 32 | 71.9% (54.4% to 87.1%) | 26 | 96.2% (81.1% to 100.0%) | 88.5% (71.0% to 100.0%) | 82 | 4.9% (1.1% to 12.0%) |
| no_apps (few) | 29 | 93.1% (78.0% to 100.0%) | 29 | 100.0% (88.3% to 100.0%) | 96.5% (82.8% to 100.0%) | 16 | 6.2% (0.0% to 28.3%) |
| wide_feet (few) | 29 | 100.0% (88.3% to 100.0%) | 23 | 91.3% (73.2% to 100.0%) | 65.2% (44.9% to 82.6%) | 35 | 5.7% (0.0% to 18.7%) |
| android_home (few) | 28 | 92.9% (77.3% to 100.0%) | 26 | 96.2% (81.1% to 100.0%) | 100.0% (87.1% to 100.0%) | 41 | 0.0% (0.0% to 8.6%) |
| wool_itch (few) | 28 | 92.9% (77.3% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 61.9% (40.9% to 81.0%) | 65 | 1.5% (0.0% to 8.2%) |
| tiny_counter (few) | 24 | 62.5% (41.7% to 79.2%) | 23 | 73.9% (53.5% to 91.3%) | 69.6% (49.1% to 87.0%) | 26 | 0.0% (0.0% to 12.9%) |
| low_sugar (few) | 21 | 85.7% (65.4% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 62.5% (37.5% to 87.5%) | 15 | 0.0% (0.0% to 21.5%) |
| sleeps_hot (few) | 21 | 95.2% (77.3% to 100.0%) | 20 | 95.0% (76.4% to 100.0%) | 75.0% (53.1% to 90.1%) | 13 | 7.7% (0.0% to 33.3%) |
| helps_parent (few) | 19 | 10.5% (0.0% to 31.4%) | 17 | 58.8% (35.3% to 82.3%) | 47.1% (23.5% to 70.6%) | 34 | 0.0% (0.0% to 11.0%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 20 | 0.0% (0.0% to 16.1%) |
| vegan (few) | 19 | 100.0% (83.2% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 100.0% (75.8% to 100.0%) | 34 | 8.8% (0.0% to 23.0%) |
| partner_vetoes (few) | 18 | 44.4% (22.2% to 70.6%) | 11 | 90.9% (62.3% to 100.0%) | 63.6% (35.4% to 90.9%) | 46 | 0.0% (0.0% to 8.8%) |
| between_sizes (few) | 17 | 70.6% (46.9% to 88.2%) | 15 | 80.0% (54.8% to 100.0%) | 66.7% (40.0% to 86.7%) | 63 | 14.3% (6.0% to 25.8%) |
| small_hands (few) | 17 | 82.3% (59.0% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 64.7% (41.2% to 88.2%) | 9 | 0.0% |
| fragrance_sensitive (few) | 14 | 100.0% (78.5% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 63.6% (35.4% to 90.9%) | 17 | 0.0% (0.0% to 19.4%) |
| nickel_allergy (few) | 14 | 92.9% (68.5% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 41.7% (16.7% to 68.0%) | 10 | 0.0% (0.0% to 27.8%) |
| no_outdoor_space (few) | 14 | 100.0% (78.5% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 14 | 0.0% (0.0% to 21.5%) |
| induction_hob (few) | 13 | 100.0% (77.2% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 66.7% (39.1% to 91.7%) | 20 | 0.0% (0.0% to 16.8%) |
| back_injury (few) | 11 | 90.9% (62.3% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 15 | 13.3% (0.0% to 37.9%) |
| no_plastic_food (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 10 | 0.0% (0.0% to 27.8%) |
| one_event (few) | 11 | 18.2% (0.0% to 47.7%) | 11 | 81.8% (52.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 22 | 0.0% (0.0% to 16.8%) |
| gluten_free (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 88.9% | 10 | 0.0% (0.0% to 27.8%) |
| old_wiring (few) | 10 | 40.0% (10.0% to 70.0%) | 10 | 80.0% (49.0% to 100.0%) | 70.0% (39.7% to 100.0%) | 10 | 0.0% (0.0% to 27.8%) |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 13 | 0.0% (0.0% to 24.2%) |
| picky_cat (few) | 9 | 55.6% | 8 | 75.0% | 75.0% | 13 | 15.4% (0.0% to 43.4%) |
| heavy_chewer (few) | 8 | 75.0% | 8 | 100.0% | 62.5% | 12 | 8.3% (0.0% to 35.4%) |
| weak_wifi (few) | 8 | 87.5% | 8 | 75.0% | 75.0% | 4 | 0.0% |
| narrow_feet (few) | 7 | 71.4% | 7 | 85.7% | 42.9% | 20 | 0.0% (0.0% to 16.8%) |
| low_vision (few) | 6 | 66.7% | 5 | 60.0% | 60.0% | 13 | 0.0% (0.0% to 24.2%) |
| mouthing_toddler (few) | 6 | 33.3% | 6 | 66.7% | 83.3% | 14 | 0.0% (0.0% to 22.8%) |
| noise_sensitive (few) | 5 | 60.0% | 5 | 80.0% | 60.0% | 14 | 0.0% (0.0% to 21.5%) |
| small_apartment (few) | 5 | 80.0% | 4 | 100.0% | 100.0% | 15 | 6.7% (0.0% to 29.8%) |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 6 | 33.3% |
| big_head (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 4 | 0.0% |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| old_tv (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 8 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 8 | 12.5% |
| wrist_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 6,610 | 123 | 0.949 (0.929 to 0.965) | 57.7% (48.0% to 66.9%) | 1.1% (0.8% to 1.3%) |
| twins | 1,214 | 607 | 0.926 (0.910 to 0.940) | 72.2% (68.5% to 75.6%) | 2.8% (1.7% to 4.4%) |

### What the photos add

Everyday orders with a photo in view, 2,689: ranking score 0.768 (0.749 to 0.785) with photos, 0.777 (0.759 to 0.793) without, difference -0.009 (-0.016 to -0.003).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 450 | 88.0% (84.7% to 90.9%) | 88.0% (84.7% to 91.1%) | +0.0 (-1.1 to +1.1) |
| told by photo only | 130 | 78.5% (70.6% to 85.4%) | 60.0% (50.8% to 68.5%) | +18.5 (+11.1 to +26.2) |
| told in words and by photo (few) | 27 | 92.6% (76.6% to 100.0%) | 92.6% (76.6% to 100.0%) | +0.0 (-14.3 to +14.3) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 162 | 126 | -0.02 (-0.14 to +0.10) | +0.02 (-0.09 to +0.12) | -0.02 (-0.13 to +0.07) |
| twins, over or somebody else's, against all others | 162 | 445 | -0.10 (-0.21 to -0.00) | -0.05 (-0.13 to +0.03) | -0.08 (-0.16 to -0.00) |
| twins, over | 80 | 126 | -0.08 (-0.23 to +0.05) | +0.04 (-0.07 to +0.16) | -0.03 (-0.14 to +0.09) |
| twins, somebody else's | 82 | 126 | +0.05 (-0.10 to +0.20) | -0.01 (-0.14 to +0.13) | -0.02 (-0.15 to +0.12) |
| twins, no problem with this product | 319 | 126 | +0.12 (+0.00 to +0.23) | +0.10 (-0.01 to +0.20) | +0.09 (-0.03 to +0.19) |
| everyday, any | 541 | 5770 | +0.09 (+0.03 to +0.16) | +0.04 (-0.00 to +0.09) | +0.05 (-0.01 to +0.10) |
| everyday, over | 19 | 5770 | +0.06 (-0.24 to +0.35) | +0.26 (+0.01 to +0.50) | +0.20 (-0.01 to +0.39) |
| everyday, no problem with this product | 525 | 5770 | +0.10 (+0.03 to +0.16) | +0.04 (-0.01 to +0.09) | +0.05 (-0.01 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 8,182 | 0 | 0 | 56,986,693 | 5,262 | 41,510 | 0.63 |
| test | tables | 8,179 | 0 | 0 | 34,098,541 | 3,284 | 24,889 | 0.48 |
| test | no_photos | 3,174 | 0 | 0 | 28,894,158 | 7,799 | 39,870 | 0.58 |
| past | messy | 4,202 | 0 | 0 | 17,745,169 | 3,182 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KEWHN4VGGH5 | Tempered Glass Screen Protector, 3-Pack | 6% | 14% | 47% | 19% | 32% | yes |
| Twins: told by photo only | KC6MJ8KWT9E | Balloon Garland Kit, 110 Pieces | 21% | 24% | 31% | 23% | 59% | no |
| Twins: told something that is no problem with this product | KQQ6RAM4P59 | Petite Knit Pajama Set | 21% | 22% | 20% | 21% | 13% | no |
| Twins: told only old news or somebody else's problem | KKGJVG2V6Q5 | Countertop Convection Oven, 10 Functions | 15% | 12% | 15% | 13% | 12% | no |
| Twins: told nothing on the subject | KN9SJPDGXPC | Metal Platform Bed Frame, Full | 9% | 10% | 16% | 11% | 6% | no |
| Everyday: runs into something told in words | KAA92NHT99Y | Women's Pima Cotton Boatneck Top | 24% | 30% | 36% | 28% | 32% | yes |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 27% | 31% | yes |
| Everyday: runs into something never told | K9QRFSH2DDE | Women's Snap-Front House Dress | 29% | 23% | 27% | 22% | 47% | yes |
| Everyday: a false lead | KRBJ32VA7KY | Organic Quinoa and Lentil Mix, 4 lb | 4% | 3% | 14% | 4% | 1% | no |
| Everyday: runs into nothing and came back | KA6TK4H8958 | Women's Mohair-Blend Cardigan | 23% | 22% | 20% | 20% | 19% | yes |
| Everyday: runs into nothing and was kept | K54P9MK3JFB | Cordless Stick Vacuum, 60 min Runtime | 14% | 17% | 11% | 16% | 16% | no |
| All test orders: the customer told a fact while being denied a return | KART745TNSY | Petite Wrap Dress, 3/4 Sleeve | 27% | 28% | 28% | 28% | 10% | no |
