# Report: live-test

> **PROVISIONAL: 10,876 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 5,568 of 9,410 past orders.**

Made 2026-12-31 21:03 UTC from 10,876 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.083 (-0.090 to -0.075), n = 9,280 of 3,718 customers<br>What M1 can show is limited: 174 of these orders (1.9% (1.6% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.083 (-0.090 to -0.075), n = 9,280 of 3,718 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 9,280 of 3,718 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.006 to +0.004). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.019), n = 9,280 of 3,718 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.6% (83.7% to 89.3%), n = 628<br>Google minus GBM, hard twins: right twins +7.6 (+4.0 to +11.2) points, n = 628<br>Hard pairs whose other customer told of something harmless here, 409: Google 84.6% (80.8% to 88.0%), GBM 78.0% (73.7% to 82.2%).<br>Hard pairs whose other customer told of something over, and said so, 112: Google 91.1% (84.3% to 95.6%), GBM 81.2% (73.0% to 88.4%).<br>Of these, an agent answered that it does not stand in the way, 58: Google 89.7% (79.2% to 96.5%), GBM 74.1% (61.6% to 86.2%).<br>Of these, an agent did not answer that it does not stand in the way, 54: Google 92.6% (82.5% to 98.2%), GBM 88.9% (77.8% to 96.3%).<br>Hard pairs whose other customer told of somebody else's problem, 107: Google 89.7% (82.5% to 95.3%), GBM 80.4% (71.9% to 87.8%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (3.0 to 3.6) points, n = 9,280 of 3,718 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+3.0 to +3.6) points, n = 9,280 of 3,718 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.7% (70.1% to 86.1%), n = 108<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 63.0% (53.6% to 72.2%), n = 108<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +15.7 (+8.3 to +23.2) points, n = 108<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 108 pairs: 78.7% (70.1% to 86.1%) with photos, 63.0% (53.6% to 72.2%) without. The photos move Google from the wrong customer to the right one in 18 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 73 pairs remain without the 35 in which a customer's words describe another view than the picture: 76.7% (65.8% to 86.3%) with photos, 58.9% (47.4% to 69.9%) without. The photos move Google from the wrong customer to the right one in 14 pairs and from the right one to the wrong one in 1.<br>All 118 hard pairs told by photo only: 79.7% (71.5% to 86.4%) with photos, 64.4% (55.1% to 72.9%) without. The photos move Google from the wrong customer to the right one in 19 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.2% (45.3% to 62.9%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.012 (-0.120 to 0.089), n = 170 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.002), n = 9,280 of 3,718 customers<br>The gain is too small to matter. |

## Everyday orders: 9,280, of 3,718 customers

Orders of one customer are alike, so they tell as much as 5,684 independent orders would about the true odds, and as 8,301 about what came back.

14.0% (13.2% to 14.7%) came back. Saying that of every order would give a log loss of 0.404 (0.390 to 0.418).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.829 (0.820 to 0.837) | 0.743 (0.729 to 0.758) | 0.357 (0.344 to 0.369) | 0.3 (0.2 to 0.6) | +0.3 (+0.0 to +0.6) |
| GBM | 0.839 (0.831 to 0.847) | 0.748 (0.734 to 0.763) | 0.355 (0.342 to 0.367) | 0.5 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google | 0.756 (0.745 to 0.767) | 0.723 (0.708 to 0.738) | 0.374 (0.362 to 0.386) | 3.3 (3.0 to 3.6) | +3.3 (+3.0 to +3.6) |
| GBM + Google | 0.838 (0.830 to 0.846) | 0.747 (0.734 to 0.762) | 0.355 (0.342 to 0.367) | 0.5 (0.4 to 0.8) | +0.0 (-0.2 to +0.3) |
| GBM, same formula without Google | 0.839 (0.831 to 0.847) | 0.748 (0.734 to 0.763) | 0.355 (0.342 to 0.367) | 0.4 (0.3 to 0.7) | +0.0 (-0.2 to +0.3) |
| GBM, tables only | 0.839 (0.832 to 0.847) | 0.746 (0.732 to 0.760) | 0.356 (0.343 to 0.368) | 0.4 (0.3 to 0.7) | +0.3 (-0.0 to +0.5) |
| GBM told the facts by hand | 0.841 (0.832 to 0.848) | 0.750 (0.736 to 0.765) | 0.353 (0.340 to 0.366) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google, tables only | 0.780 (0.770 to 0.790) | 0.726 (0.711 to 0.742) | 0.366 (0.352 to 0.379) | 1.1 (0.9 to 1.4) | +1.0 (+0.8 to +1.3) |
| Average of GBM and Google | 0.814 (0.804 to 0.823) | 0.740 (0.725 to 0.755) | 0.360 (0.347 to 0.371) | 1.7 (1.4 to 2.0) | +1.7 (+1.4 to +2.0) |
| The product's past return rate | 0.767 (0.756 to 0.778) | 0.718 (0.704 to 0.733) | 0.367 (0.354 to 0.380) | 0.2 (0.2 to 0.6) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.807 (0.793 to 0.820) | 0.317 (0.304 to 0.330) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.013 to -0.008) | -0.005 (-0.008 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.065 to +0.080) | +0.020 (+0.013 to +0.027) | -0.017 (-0.022 to -0.013) |
| Regression minus GBM + Google | -0.009 (-0.012 to -0.007) | -0.005 (-0.008 to -0.001) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.083 (+0.075 to +0.090) | +0.025 (+0.018 to +0.031) | -0.019 (-0.024 to -0.015) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.082 (-0.089 to -0.075) | -0.025 (-0.030 to -0.018) | +0.019 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 16.0% (15.2% to 16.6%) | 28.3% (27.4% to 29.3%) | 46.7% (45.6% to 47.7%) |
| GBM | 16.6% (15.8% to 17.3%) | 28.9% (28.0% to 29.8%) | 47.7% (46.6% to 48.7%) |
| Google | 14.5% (13.6% to 15.2%) | 26.4% (25.4% to 27.4%) | 44.1% (43.0% to 45.1%) |
| GBM + Google | 16.8% (16.0% to 17.5%) | 28.9% (27.9% to 29.8%) | 47.6% (46.6% to 48.7%) |
| GBM, same formula without Google | 16.6% (15.8% to 17.3%) | 28.9% (28.0% to 29.8%) | 47.7% (46.6% to 48.7%) |
| GBM, tables only | 16.3% (15.5% to 17.0%) | 28.5% (27.6% to 29.5%) | 47.2% (46.1% to 48.2%) |
| GBM told the facts by hand | 16.8% (16.1% to 17.6%) | 29.0% (28.1% to 30.0%) | 47.9% (46.8% to 48.9%) |
| Google, tables only | 15.1% (14.3% to 15.8%) | 26.7% (25.8% to 27.7%) | 44.7% (43.7% to 45.8%) |
| Average of GBM and Google | 16.1% (15.3% to 16.8%) | 27.9% (26.9% to 28.8%) | 46.4% (45.4% to 47.5%) |
| The product's past return rate | 13.0% (12.3% to 13.8%) | 24.5% (23.6% to 25.5%) | 43.2% (42.1% to 44.3%) |
| True odds (the ceiling) | 25.1% (24.6% to 25.6%) | 39.2% (38.5% to 40.0%) | 56.8% (56.0% to 57.5%) |

## Twin orders: 1,596, of 1,596 customers

25.9% (23.8% to 27.9%) came back. Saying that of every order would give a log loss of 0.572 (0.550 to 0.593).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.540 (0.511 to 0.570) | 0.643 (0.615 to 0.671) | 0.581 (0.545 to 0.616) | 8.5 (8.0 to 9.1) | -8.4 (-9.0 to -7.9) |
| GBM | 0.671 (0.647 to 0.696) | 0.682 (0.653 to 0.710) | 0.550 (0.517 to 0.583) | 6.8 (6.3 to 7.3) | -6.8 (-7.3 to -6.3) |
| Google | 0.663 (0.637 to 0.688) | 0.673 (0.643 to 0.701) | 0.600 (0.572 to 0.630) | 8.5 (7.8 to 9.6) | +8.5 (+7.4 to +9.5) |
| GBM + Google | 0.714 (0.692 to 0.736) | 0.695 (0.665 to 0.723) | 0.538 (0.507 to 0.569) | 5.8 (5.3 to 6.3) | -5.8 (-6.3 to -5.3) |
| GBM, same formula without Google | 0.671 (0.647 to 0.696) | 0.682 (0.653 to 0.710) | 0.551 (0.518 to 0.584) | 7.0 (6.5 to 7.5) | -7.0 (-7.5 to -6.5) |
| GBM, tables only | 0.547 (0.517 to 0.577) | 0.639 (0.610 to 0.668) | 0.585 (0.548 to 0.620) | 8.8 (8.4 to 9.4) | -8.8 (-9.3 to -8.3) |
| GBM told the facts by hand | 0.794 (0.776 to 0.811) | 0.725 (0.696 to 0.752) | 0.511 (0.484 to 0.538) | 1.6 (1.1 to 2.1) | -1.6 (-2.1 to -1.1) |
| Google, tables only | 0.535 (0.505 to 0.565) | 0.637 (0.608 to 0.667) | 0.582 (0.546 to 0.616) | 7.3 (6.7 to 8.0) | -6.7 (-7.3 to -6.2) |
| Average of GBM and Google | 0.711 (0.689 to 0.733) | 0.691 (0.662 to 0.720) | 0.529 (0.504 to 0.555) | 2.7 (2.1 to 3.4) | +0.9 (+0.2 to +1.5) |
| The product's past return rate | 0.489 (0.459 to 0.519) | 0.621 (0.594 to 0.649) | 0.591 (0.555 to 0.627) | 8.9 (8.4 to 9.4) | -8.9 (-9.4 to -8.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.785 (0.758 to 0.809) | 0.469 (0.442 to 0.497) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.131 (-0.146 to -0.116) | -0.039 (-0.052 to -0.026) | +0.032 (+0.024 to +0.039) |
| Regression minus Google | -0.123 (-0.155 to -0.090) | -0.030 (-0.059 to +0.001) | -0.018 (-0.052 to +0.016) |
| Regression minus GBM + Google | -0.173 (-0.192 to -0.157) | -0.052 (-0.068 to -0.036) | +0.043 (+0.034 to +0.052) |
| GBM minus Google | +0.008 (-0.021 to +0.037) | +0.009 (-0.017 to +0.036) | -0.050 (-0.082 to -0.019) |
| GBM minus GBM + Google | -0.043 (-0.049 to -0.037) | -0.013 (-0.019 to -0.007) | +0.012 (+0.008 to +0.016) |
| Google minus GBM + Google | -0.051 (-0.076 to -0.026) | -0.022 (-0.045 to -0.001) | +0.062 (+0.034 to +0.090) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.9% (7.9% to 9.8%) | 17.5% (16.3% to 18.8%) | 31.2% (29.9% to 32.8%) |
| GBM | 10.1% (9.2% to 11.0%) | 19.8% (18.6% to 21.1%) | 36.1% (34.4% to 37.4%) |
| Google | 8.4% (7.6% to 9.2%) | 17.4% (16.4% to 18.5%) | 32.0% (30.5% to 33.4%) |
| GBM + Google | 10.9% (10.1% to 11.8%) | 20.3% (19.3% to 21.5%) | 36.8% (35.4% to 38.2%) |
| GBM, same formula without Google | 10.1% (9.2% to 11.0%) | 19.8% (18.6% to 21.1%) | 36.1% (34.4% to 37.4%) |
| GBM, tables only | 8.7% (7.8% to 9.7%) | 17.4% (16.1% to 18.7%) | 31.9% (30.4% to 33.5%) |
| GBM told the facts by hand | 11.8% (11.0% to 12.5%) | 22.8% (21.9% to 23.8%) | 39.8% (38.4% to 40.9%) |
| Google, tables only | 8.5% (7.6% to 9.5%) | 17.3% (16.0% to 18.5%) | 32.5% (30.8% to 33.7%) |
| Average of GBM and Google | 11.2% (10.5% to 12.0%) | 19.7% (18.6% to 20.9%) | 34.5% (33.1% to 35.9%) |
| The product's past return rate | 8.6% (8.0% to 9.2%) | 16.5% (15.7% to 17.4%) | 30.1% (28.9% to 31.4%) |
| True odds (the ceiling) | 14.7% (14.2% to 15.1%) | 26.7% (26.0% to 27.4%) | 46.3% (45.4% to 47.2%) |

## Twins: 798 pairs, 628 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 628 | All pairs, 798 | The other customer told something that is no problem with this product, 409 | The other customer told only of something that is over, and said so, 112 | The other customer told only of somebody else's problem, 107 | The other customer told nothing on the subject, 170 |
|---|---|---|---|---|---|---|
| Regression | 54.6% (50.7% to 58.5%) | 51.4% (47.9% to 54.8%) | 53.8% (48.9% to 58.6%) | 56.2% (46.4% to 66.1%) | 56.1% (46.6% to 65.4%) | 39.4% (31.8% to 47.1%) |
| GBM | 79.0% (75.6% to 82.2%) | 74.6% (71.4% to 77.6%) | 78.0% (73.7% to 82.2%) | 81.2% (73.0% to 88.4%) | 80.4% (71.9% to 87.8%) | 58.2% (50.6% to 65.4%) |
| Google | 86.6% (83.7% to 89.3%) | 86.2% (83.7% to 88.5%) | 84.6% (80.8% to 88.0%) | 91.1% (84.3% to 96.4%) | 89.7% (82.5% to 95.3%) | 84.7% (78.5% to 90.0%) |
| GBM + Google | 86.5% (83.6% to 89.0%) | 84.0% (81.2% to 86.5%) | 85.3% (81.6% to 88.8%) | 85.7% (78.0% to 92.0%) | 91.6% (84.8% to 96.3%) | 74.7% (67.7% to 81.2%) |
| GBM, same formula without Google | 79.0% (75.6% to 82.2%) | 74.6% (71.4% to 77.6%) | 78.0% (73.7% to 82.2%) | 81.2% (73.0% to 88.4%) | 80.4% (71.9% to 87.8%) | 58.2% (50.6% to 65.4%) |
| GBM, tables only | 54.8% (50.9% to 58.6%) | 50.7% (47.2% to 54.2%) | 52.1% (47.2% to 56.9%) | 60.7% (50.9% to 69.7%) | 58.9% (49.4% to 68.2%) | 35.9% (28.2% to 43.3%) |
| GBM told the facts by hand | 94.1% (92.0% to 95.9%) | 93.7% (91.8% to 95.2%) | 97.3% (95.2% to 98.8%) | 77.7% (69.1% to 84.8%) | 99.1% (94.9% to 100.0%) | 92.3% (87.4% to 96.5%) |
| Google, tables only | 55.6% (51.6% to 59.4%) | 52.4% (48.9% to 55.8%) | 52.1% (46.9% to 56.9%) | 63.4% (54.2% to 71.7%) | 60.8% (51.3% to 70.1%) | 40.6% (32.9% to 48.2%) |
| Average of GBM and Google | 88.4% (85.6% to 90.8%) | 87.2% (84.7% to 89.4%) | 86.6% (82.9% to 89.7%) | 92.0% (85.4% to 96.4%) | 91.6% (84.8% to 96.3%) | 82.9% (76.6% to 88.8%) |
| The product's past return rate | 50.0% (46.1% to 53.9%) | 50.0% (46.5% to 53.5%) | 50.0% (45.2% to 54.8%) | 50.0% (40.9% to 59.1%) | 50.0% (40.7% to 59.3%) | 50.0% (42.6% to 57.4%) |
| True odds (the ceiling) | 97.6% (96.1% to 98.7%) | 97.7% (96.5% to 98.8%) | 98.0% (96.2% to 99.3%) | 99.1% (95.1% to 100.0%) | 94.4% (88.3% to 98.1%) | 98.2% (94.9% to 100.0%) |
| Google, no photos | 83.6% (80.5% to 86.3%) | 82.5% (79.7% to 84.9%) | 80.9% (76.8% to 84.6%) | 89.3% (82.2% to 94.6%) | 87.8% (80.3% to 93.5%) | 78.2% (71.5% to 84.1%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.2% to 54.0%) | 50.1% (46.7% to 53.6%) |
| More returns refused | 49.9% (46.0% to 53.8%) | 50.0% (46.5% to 53.5%) |
| More text by the customer | 51.5% (47.6% to 55.4%) | 50.7% (47.0% to 54.1%) |
| More conversations | 50.2% (46.3% to 54.1%) | 49.9% (46.5% to 53.4%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 174 | 0.71 (0.60 to 0.78) | 0.73 (0.62 to 0.81) | 0.36 (0.20 to 0.48) | 0.74 (0.64 to 0.81) |
| Runs into something told in words only | 145 | 0.69 (0.56 to 0.79) | 0.71 (0.58 to 0.81) | 0.30 (0.12 to 0.47) | 0.71 (0.59 to 0.81) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 25 | 0.71 (0.40 to 0.88) | 0.76 (0.49 to 0.92) | 0.65 (0.34 to 0.82) | 0.82 (0.59 to 0.94) |
| Runs into something never told | 245 | 0.74 (0.66 to 0.80) | 0.75 (0.67 to 0.80) | 0.71 (0.62 to 0.77) | 0.75 (0.67 to 0.81) |
| Runs into nothing | 8,861 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 770 | 0.85 (0.81 to 0.87) | 0.85 (0.82 to 0.87) | 0.73 (0.68 to 0.76) | 0.84 (0.81 to 0.87) |
| Last contact by email | 3,293 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 2,300 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by phone | 3,687 | 0.84 (0.83 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,565 | 0.78 (0.76 to 0.80) | 0.80 (0.77 to 0.82) | 0.74 (0.72 to 0.77) | 0.80 (0.77 to 0.82) |
| 2 or 3 conversations | 2,512 | 0.82 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.73 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 2,654 | 0.82 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.73 to 0.78) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,549 | 0.87 (0.85 to 0.88) | 0.88 (0.86 to 0.89) | 0.78 (0.76 to 0.80) | 0.88 (0.86 to 0.89) |
| Was denied a return before | 1,881 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.75 (0.72 to 0.77) | 0.85 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 43 | 0.66 (0.39 to 0.81) | 0.74 (0.49 to 0.86) | 0.59 (0.32 to 0.76) | 0.74 (0.49 to 0.86) |
| Never denied a return | 7,399 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 1,931 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.87) | 0.78 (0.75 to 0.80) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 15 | 0.65 (0.13 to 0.93) | 0.74 (0.29 to 0.96) | 0.82 (0.51 to 0.99) | 0.76 (0.37 to 0.97) |
| No approved return left unsent | 7,349 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 1,161 | 0.76 (0.73 to 0.79) | 0.77 (0.74 to 0.80) | 0.71 (0.68 to 0.74) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 8,119 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 552 | 0.70 (0.64 to 0.74) | 0.73 (0.69 to 0.77) | 0.61 (0.55 to 0.66) | 0.73 (0.68 to 0.77) |
| On sale for 3 months or more | 8,728 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 5,692 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 3,588 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 733 | 75.4% (72.1% to 78.5%) | 600 | 88.2% (85.3% to 90.5%) | 81.8% (78.5% to 85.0%) |
| told by photo only | 170 | 42.9% (35.7% to 50.6%) | 166 | 77.7% (70.8% to 83.7%) | 47.6% (40.1% to 55.2%) |
| told in words and by photo | 56 | 76.8% (64.2% to 87.5%) | 32 | 93.8% (79.8% to 100.0%) | 78.1% (61.3% to 90.6%) |
| never told | 239 | 2.1% (0.4% to 4.8%) | 0 | - | - |
| told less than 3 months ago | 65 | 69.2% (57.0% to 80.3%) | 33 | 97.0% (84.7% to 100.0%) | 84.9% (69.1% to 97.0%) |
| told 3 to 12 months ago | 223 | 72.7% (66.2% to 78.3%) | 185 | 90.3% (85.2% to 94.6%) | 73.5% (66.7% to 79.5%) |
| told 1 to 2 years ago | 211 | 69.7% (63.1% to 75.5%) | 181 | 85.1% (79.2% to 90.1%) | 80.1% (73.7% to 85.6%) |
| told more than 2 years ago | 460 | 68.5% (64.0% to 72.7%) | 399 | 84.0% (80.0% to 87.5%) | 71.7% (67.1% to 75.9%) |
| told by email | 380 | 67.1% (62.1% to 72.0%) | 328 | 84.5% (80.1% to 88.7%) | 70.4% (65.2% to 75.3%) |
| told by chat | 264 | 64.8% (58.7% to 70.8%) | 209 | 85.7% (80.2% to 90.0%) | 71.3% (64.8% to 77.0%) |
| told by phone | 315 | 77.1% (72.1% to 81.5%) | 261 | 88.9% (84.5% to 92.7%) | 82.4% (77.3% to 87.0%) |
| told no fact while being denied a return | 907 | 69.6% (66.4% to 72.5%) | 753 | 86.5% (83.8% to 88.8%) | 74.2% (71.0% to 77.4%) |
| told a fact while being denied a return | 52 | 73.1% (59.6% to 84.6%) | 45 | 82.2% (68.7% to 91.1%) | 80.0% (66.2% to 91.1%) |
| told no fact about a return approved but never sent | 945 | 69.8% (66.7% to 72.7%) | 788 | 86.6% (84.0% to 89.0%) | 74.4% (71.2% to 77.3%) |
| told a fact about a return approved but never sent (few) | 14 | 64.3% (37.9% to 86.7%) | 10 | 60.0% (30.0% to 90.0%) | 90.0% (59.6% to 100.0%) |
| 1 conversation | 157 | 72.0% (64.3% to 78.8%) | 139 | 86.3% (79.6% to 91.4%) | 79.1% (71.6% to 85.6%) |
| 2 or 3 conversations | 307 | 74.6% (69.4% to 79.4%) | 281 | 85.8% (81.2% to 89.7%) | 71.9% (66.4% to 77.2%) |
| 4 to 7 conversations | 293 | 67.6% (62.0% to 72.7%) | 241 | 87.5% (82.8% to 91.7%) | 79.7% (74.1% to 84.3%) |
| 8 or more conversations | 202 | 63.9% (56.6% to 70.6%) | 137 | 84.7% (77.7% to 90.5%) | 66.4% (58.2% to 74.5%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 75 | 9.3% (2.7% to 18.1%) | 42 | 69.0% (54.0% to 81.0%) | 88.1% (75.0% to 97.6%) | 159 | 1.3% (0.0% to 6.8%) |
| petite | 67 | 59.7% (47.0% to 71.2%) | 48 | 87.5% (75.3% to 95.8%) | 66.7% (52.1% to 79.2%) | 83 | 9.6% (3.6% to 18.0%) |
| tall | 61 | 63.9% (50.8% to 75.1%) | 39 | 82.0% (67.3% to 94.9%) | 74.4% (58.9% to 87.2%) | 51 | 2.0% (0.0% to 10.3%) |
| iphone_home | 51 | 78.4% (65.4% to 88.2%) | 46 | 89.1% (77.0% to 97.8%) | 95.7% (85.5% to 100.0%) | 76 | 1.3% (0.0% to 7.1%) |
| hates_assembly | 46 | 54.4% (39.1% to 69.6%) | 45 | 75.6% (61.3% to 86.7%) | 68.9% (54.3% to 82.2%) | 18 | 0.0% (0.0% to 17.6%) |
| hates_synthetics | 41 | 70.7% (55.4% to 85.0%) | 34 | 91.2% (77.0% to 100.0%) | 85.3% (69.9% to 97.1%) | 106 | 4.7% (1.0% to 10.6%) |
| android_home | 39 | 87.2% (73.3% to 97.4%) | 35 | 91.4% (77.6% to 100.0%) | 97.1% (85.5% to 100.0%) | 59 | 0.0% (0.0% to 6.3%) |
| wide_feet | 37 | 100.0% (90.4% to 100.0%) | 28 | 92.9% (77.3% to 100.0%) | 64.3% (45.8% to 82.1%) | 45 | 8.9% (2.0% to 20.9%) |
| wool_itch | 37 | 91.9% (78.7% to 100.0%) | 27 | 96.3% (81.7% to 100.0%) | 55.6% (37.0% to 74.1%) | 79 | 1.3% (0.0% to 6.8%) |
| no_apps | 35 | 94.3% (81.4% to 100.0%) | 35 | 100.0% (90.1% to 100.0%) | 97.1% (85.5% to 100.0%) | 22 | 4.5% (0.0% to 21.8%) |
| tiny_counter (few) | 29 | 62.1% (44.0% to 79.3%) | 27 | 77.8% (59.2% to 92.6%) | 74.1% (55.3% to 88.9%) | 34 | 2.9% (0.0% to 14.9%) |
| vegan (few) | 27 | 92.6% (76.6% to 100.0%) | 18 | 100.0% (82.4% to 100.0%) | 100.0% (82.4% to 100.0%) | 43 | 9.3% (2.3% to 21.6%) |
| partner_vetoes (few) | 26 | 30.8% (14.8% to 52.0%) | 18 | 94.4% (74.2% to 100.0%) | 77.8% (54.8% to 94.4%) | 60 | 0.0% (0.0% to 6.8%) |
| sleeps_hot (few) | 26 | 96.2% (81.1% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 75.0% (54.2% to 91.7%) | 15 | 6.7% (0.0% to 29.8%) |
| between_sizes (few) | 25 | 64.0% (44.0% to 80.0%) | 22 | 77.3% (56.6% to 90.9%) | 72.7% (51.8% to 90.9%) | 78 | 12.8% (5.3% to 22.8%) |
| helps_parent (few) | 24 | 8.3% (0.0% to 25.9%) | 22 | 54.5% (31.8% to 77.3%) | 54.5% (31.8% to 73.1%) | 43 | 0.0% (0.0% to 9.0%) |
| small_hands (few) | 24 | 75.0% (55.1% to 91.7%) | 23 | 87.0% (67.9% to 100.0%) | 65.2% (44.9% to 82.6%) | 12 | 0.0% (0.0% to 24.2%) |
| low_sugar (few) | 23 | 87.0% (67.9% to 100.0%) | 18 | 100.0% (82.4% to 100.0%) | 66.7% (43.8% to 88.9%) | 25 | 0.0% (0.0% to 14.9%) |
| no_drilling (few) | 23 | 100.0% (85.7% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 76.2% (54.9% to 90.5%) | 25 | 0.0% (0.0% to 13.3%) |
| induction_hob (few) | 22 | 100.0% (85.1% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 57.1% (36.5% to 76.2%) | 28 | 0.0% (0.0% to 12.5%) |
| fragrance_sensitive (few) | 20 | 95.0% (76.4% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 62.5% (37.5% to 81.5%) | 22 | 0.0% (0.0% to 16.1%) |
| no_outdoor_space (few) | 17 | 100.0% (81.6% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 84.6% (57.8% to 100.0%) | 20 | 0.0% (0.0% to 16.1%) |
| no_plastic_food (few) | 17 | 100.0% (81.6% to 100.0%) | 16 | 93.8% (71.7% to 100.0%) | 87.5% (64.0% to 100.0%) | 13 | 0.0% (0.0% to 22.8%) |
| back_injury (few) | 16 | 87.5% (64.0% to 100.0%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 21 | 9.5% (0.0% to 28.9%) |
| big_dog (few) | 15 | 86.7% (62.1% to 100.0%) | 14 | 71.4% (42.9% to 92.9%) | 64.3% (35.7% to 85.7%) | 16 | 0.0% (0.0% to 20.4%) |
| nickel_allergy (few) | 15 | 93.3% (70.2% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 46.2% (23.1% to 70.9%) | 11 | 0.0% (0.0% to 25.9%) |
| heavy_chewer (few) | 13 | 76.9% (49.7% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 53.8% (29.1% to 77.1%) | 20 | 5.0% (0.0% to 23.6%) |
| picky_cat (few) | 13 | 53.8% (29.1% to 84.6%) | 12 | 75.0% (46.8% to 100.0%) | 83.3% (55.2% to 100.0%) | 16 | 12.5% (0.0% to 37.0%) |
| small_apartment (few) | 13 | 76.9% (49.7% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 91.7% (64.6% to 100.0%) | 24 | 4.2% (0.0% to 20.2%) |
| gluten_free (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 81.8% (52.3% to 100.0%) | 17 | 0.0% (0.0% to 18.4%) |
| low_vision (few) | 12 | 75.0% (46.8% to 100.0%) | 11 | 81.8% (52.3% to 100.0%) | 54.5% (27.3% to 81.8%) | 18 | 0.0% (0.0% to 18.4%) |
| old_wiring (few) | 12 | 41.7% (16.7% to 68.0%) | 12 | 83.3% (55.2% to 100.0%) | 66.7% (39.1% to 91.7%) | 13 | 0.0% (0.0% to 22.8%) |
| one_event (few) | 12 | 16.7% (0.0% to 44.8%) | 12 | 75.0% (46.8% to 100.0%) | 41.7% (16.7% to 75.0%) | 24 | 0.0% (0.0% to 15.5%) |
| narrow_feet (few) | 10 | 70.0% (39.7% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 50.0% (20.0% to 80.0%) | 23 | 0.0% (0.0% to 14.9%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 5 | 0.0% |
| noise_sensitive (few) | 8 | 75.0% | 7 | 85.7% | 57.1% | 14 | 0.0% (0.0% to 21.5%) |
| mouthing_toddler (few) | 7 | 42.9% | 7 | 71.4% | 85.7% | 17 | 0.0% (0.0% to 21.5%) |
| big_head (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 8 | 37.5% |
| no_caffeine (few) | 3 | 66.7% | 3 | 33.3% | 66.7% | 6 | 0.0% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 10 | 0.0% (0.0% to 27.8%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 10 | 10.0% (0.0% to 40.4%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 6 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 8,808 | 161 | 0.947 (0.930 to 0.963) | 57.8% (49.4% to 65.8%) | 1.0% (0.8% to 1.2%) |
| twins | 1,596 | 798 | 0.931 (0.918 to 0.943) | 72.2% (68.8% to 75.2%) | 2.8% (1.6% to 4.1%) |

### What the photos add

Everyday orders with a photo in view, 3,587: ranking score 0.763 (0.746 to 0.779) with photos, 0.772 (0.756 to 0.787) without, difference -0.010 (-0.015 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 600 | 88.2% (85.3% to 90.5%) | 88.2% (85.3% to 90.7%) | +0.0 (-0.9 to +0.9) |
| told by photo only | 166 | 77.7% (70.8% to 83.8%) | 59.6% (52.0% to 66.9%) | +18.1 (+11.5 to +24.5) |
| told in words and by photo | 32 | 93.8% (79.8% to 100.0%) | 93.8% (79.8% to 100.0%) | +0.0 (-12.4 to +12.4) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 219 | 170 | -0.01 (-0.12 to +0.09) | -0.01 (-0.09 to +0.09) | -0.05 (-0.14 to +0.04) |
| twins, over or somebody else's, against all others | 219 | 579 | -0.09 (-0.17 to -0.00) | -0.07 (-0.15 to -0.00) | -0.11 (-0.18 to -0.04) |
| twins, over | 112 | 170 | -0.02 (-0.15 to +0.10) | +0.04 (-0.06 to +0.13) | -0.04 (-0.14 to +0.05) |
| twins, somebody else's | 107 | 170 | -0.00 (-0.12 to +0.12) | -0.05 (-0.16 to +0.06) | -0.06 (-0.17 to +0.05) |
| twins, no problem with this product | 409 | 170 | +0.10 (+0.01 to +0.20) | +0.09 (+0.00 to +0.18) | +0.08 (-0.01 to +0.17) |
| everyday, any | 712 | 7696 | +0.09 (+0.04 to +0.14) | +0.04 (-0.00 to +0.08) | +0.05 (+0.00 to +0.09) |
| everyday, over | 29 | 7696 | +0.15 (-0.07 to +0.39) | +0.24 (+0.07 to +0.41) | +0.19 (+0.04 to +0.33) |
| everyday, no problem with this product | 687 | 7696 | +0.09 (+0.03 to +0.15) | +0.04 (-0.01 to +0.09) | +0.04 (-0.00 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 10,876 | 0 | 0 | 75,890,173 | 5,302 | 41,510 | 0.63 |
| test | tables | 10,877 | 0 | 0 | 45,444,591 | 3,309 | 25,240 | 0.48 |
| test | no_photos | 4,218 | 0 | 0 | 38,534,884 | 7,882 | 39,870 | 0.58 |
| past | messy | 5,568 | 0 | 0 | 23,544,624 | 3,188 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KDJ8RN9GN3T | Plastic Sports Bottles, 24 oz, 4-Pack | 15% | 27% | 45% | 28% | 48% | no |
| Twins: told by photo only | KHVEFHVE8H8 | Women's Faux Leather Biker Jacket | 22% | 19% | 31% | 20% | 54% | no |
| Twins: told something that is no problem with this product | KZSVMXHC2FM | Fair Isle Alpaca Sweater | 12% | 12% | 19% | 13% | 20% | no |
| Twins: told only old news or somebody else's problem | KCYRKDWVQAG | Cast Iron Skillet, 12 in | 10% | 8% | 15% | 9% | 4% | no |
| Twins: told nothing on the subject | K3HGKNNVYK6 | Wireless All-in-One Inkjet Printer | 10% | 9% | 15% | 10% | 6% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 33% | 70% | yes |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 25% | 31% | yes |
| Everyday: runs into something never told | K9QRFSH2DDE | Women's Snap-Front House Dress | 29% | 23% | 27% | 23% | 47% | yes |
| Everyday: a false lead | KSJC5Y5BP28 | Men's Corduroy Overshirt | 33% | 25% | 13% | 22% | 67% | yes |
| Everyday: runs into nothing and came back | K8BSCPMBPNM | Men's Corduroy Overshirt | 16% | 16% | 20% | 16% | 6% | yes |
| Everyday: runs into nothing and was kept | K23DC243Y36 | Upholstered Entry Bench with Storage | 8% | 8% | 11% | 8% | 3% | no |
| All test orders: the customer told a fact while being denied a return | K2DC4HMRVAP | Women's Lightweight Puffer Vest | 16% | 24% | 26% | 24% | 30% | no |
