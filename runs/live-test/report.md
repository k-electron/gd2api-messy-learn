# Report: live-test

> **PROVISIONAL: 2,496 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 1,238 of 9,410 past orders.**

Made 2026-12-29 09:12 UTC from 2,496 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.080 (-0.096 to -0.065), n = 2,136 of 1,540 customers<br>What M1 can show is limited: 41 of these orders (1.9% (1.4% to 2.6%)) run into something the customer had told. Knowing all of that perfectly adds 0.016 (0.010 to 0.024) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.078 (-0.095 to -0.062), n = 2,136 of 1,540 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.012 (-0.017 to -0.007), n = 2,136 of 1,540 customers<br>With doubt about the formula's weights: -0.012 (-0.040 to +0.016). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.035 to -0.012), n = 2,136 of 1,540 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.7% (81.3% to 93.2%), n = 146<br>Google minus GBM, hard twins: right twins +9.6 (+2.1 to +17.2) points, n = 146<br>Hard pairs whose other customer told of something harmless here, 86: Google 84.9% (75.8% to 91.9%), GBM 77.9% (68.0% to 87.2%).<br>Hard pairs whose other customer told of something over, and said so, 33: Google 93.9% (80.4% to 100.0%), GBM 78.8% (62.3% to 90.9%).<br>Of these, an agent answered that it does not stand in the way (few), 20: Google 90.0% (69.9% to 100.0%), GBM 70.0% (48.1% to 90.0%).<br>Of these, an agent did not answer that it does not stand in the way (few), 13: Google 100.0% (77.2% to 100.0%), GBM 92.3% (66.7% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem (few), 27: Google 88.9% (71.9% to 100.0%), GBM 77.8% (59.2% to 92.6%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (3.0 to 4.1) points, n = 2,136 of 1,540 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+2.9 to +4.1) points, n = 2,136 of 1,540 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 75.0% (56.6% to 89.3%), n = 28<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 60.7% (42.4% to 78.6%), n = 28<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +14.3 (-2.1 to +32.1) points, n = 28<br>Too few customers or pairs for a verdict.<br>These 28 pairs (few): 75.0% (56.6% to 89.3%) with photos, 60.7% (42.4% to 78.6%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 17 pairs (few) remain without the 11 in which a customer's words describe another view than the picture: 76.5% (52.7% to 94.1%) with photos, 64.7% (41.2% to 88.2%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 31 hard pairs told by photo only: 77.4% (60.2% to 90.3%) with photos, 64.5% (46.9% to 80.7%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.8% (37.8% to 70.8%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.107 (-0.314 to 0.089), n = 34 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.002 (-0.002 to +0.006), n = 2,136 of 1,540 customers<br>The gain is too small to matter. |

## Everyday orders: 2,136, of 1,540 customers

Orders of one customer are alike, so they tell as much as 1,889 independent orders would about the true odds, and as 2,136 about what came back.

13.3% (11.9% to 14.8%) came back. Saying that of every order would give a log loss of 0.392 (0.365 to 0.420).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.831 (0.815 to 0.846) | 0.743 (0.713 to 0.773) | 0.347 (0.322 to 0.373) | 0.5 (0.3 to 1.0) | +0.4 (-0.0 to +0.9) |
| GBM | 0.842 (0.827 to 0.856) | 0.742 (0.712 to 0.773) | 0.347 (0.322 to 0.373) | 0.4 (0.3 to 1.0) | +0.3 (-0.1 to +0.8) |
| Google | 0.763 (0.741 to 0.782) | 0.718 (0.687 to 0.749) | 0.369 (0.345 to 0.394) | 3.5 (3.0 to 4.1) | +3.5 (+2.9 to +4.1) |
| GBM + Google | 0.830 (0.815 to 0.846) | 0.739 (0.709 to 0.770) | 0.348 (0.323 to 0.376) | 1.1 (0.7 to 1.6) | -0.7 (-1.2 to -0.2) |
| GBM, same formula without Google | 0.842 (0.827 to 0.856) | 0.742 (0.712 to 0.773) | 0.347 (0.323 to 0.374) | 1.2 (0.8 to 1.7) | -0.6 (-1.1 to -0.1) |
| GBM, tables only | 0.841 (0.825 to 0.856) | 0.739 (0.709 to 0.769) | 0.348 (0.324 to 0.375) | 0.5 (0.4 to 1.1) | +0.4 (-0.1 to +0.9) |
| GBM told the facts by hand | 0.846 (0.831 to 0.860) | 0.747 (0.716 to 0.777) | 0.344 (0.320 to 0.370) | 0.5 (0.4 to 1.0) | +0.3 (-0.1 to +0.8) |
| Google, tables only | 0.786 (0.768 to 0.804) | 0.726 (0.695 to 0.756) | 0.357 (0.332 to 0.384) | 1.4 (1.0 to 1.9) | +1.2 (+0.7 to +1.7) |
| Average of GBM and Google | 0.818 (0.801 to 0.835) | 0.735 (0.703 to 0.765) | 0.352 (0.329 to 0.377) | 1.9 (1.5 to 2.4) | +1.9 (+1.4 to +2.4) |
| The product's past return rate | 0.768 (0.748 to 0.788) | 0.717 (0.685 to 0.748) | 0.357 (0.332 to 0.384) | 0.3 (0.3 to 1.0) | +0.3 (-0.3 to +0.8) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.804 (0.775 to 0.831) | 0.310 (0.285 to 0.335) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.017 to -0.006) | +0.000 (-0.006 to +0.006) | +0.000 (-0.003 to +0.003) |
| Regression minus Google | +0.068 (+0.052 to +0.085) | +0.025 (+0.008 to +0.042) | -0.022 (-0.032 to -0.013) |
| Regression minus GBM + Google | +0.001 (-0.006 to +0.007) | +0.004 (-0.004 to +0.011) | -0.002 (-0.005 to +0.002) |
| GBM minus Google | +0.080 (+0.065 to +0.096) | +0.024 (+0.008 to +0.040) | -0.022 (-0.031 to -0.014) |
| GBM minus GBM + Google | +0.012 (+0.007 to +0.017) | +0.003 (-0.002 to +0.009) | -0.002 (-0.005 to +0.001) |
| Google minus GBM + Google | -0.068 (-0.087 to -0.049) | -0.021 (-0.041 to -0.001) | +0.021 (+0.009 to +0.031) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 16.1% (14.6% to 17.8%) | 28.7% (26.5% to 30.4%) | 46.0% (44.1% to 48.4%) |
| GBM | 16.3% (14.8% to 17.9%) | 28.9% (26.8% to 30.8%) | 47.5% (45.2% to 49.4%) |
| Google | 13.9% (12.5% to 15.6%) | 25.4% (23.5% to 27.3%) | 44.1% (41.6% to 45.9%) |
| GBM + Google | 15.2% (13.8% to 16.9%) | 28.2% (26.3% to 30.2%) | 47.5% (45.3% to 49.4%) |
| GBM, same formula without Google | 16.3% (14.8% to 17.9%) | 28.9% (26.8% to 30.8%) | 47.5% (45.2% to 49.4%) |
| GBM, tables only | 16.1% (14.6% to 17.6%) | 28.3% (26.2% to 30.0%) | 46.8% (44.5% to 48.8%) |
| GBM told the facts by hand | 17.1% (15.5% to 18.8%) | 29.2% (27.2% to 31.1%) | 47.6% (45.3% to 49.5%) |
| Google, tables only | 15.0% (13.5% to 16.4%) | 26.7% (24.6% to 28.3%) | 44.5% (42.1% to 46.6%) |
| Average of GBM and Google | 15.2% (13.7% to 16.7%) | 27.1% (25.1% to 28.9%) | 46.8% (44.5% to 48.6%) |
| The product's past return rate | 12.6% (11.1% to 14.2%) | 23.8% (21.7% to 25.7%) | 42.6% (40.2% to 44.9%) |
| True odds (the ceiling) | 25.1% (24.0% to 26.1%) | 39.1% (37.6% to 40.5%) | 56.5% (55.1% to 57.9%) |

## Twin orders: 360, of 360 customers

27.8% (23.6% to 31.7%) came back. Saying that of every order would give a log loss of 0.591 (0.551 to 0.628).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.532 (0.467 to 0.592) | 0.592 (0.530 to 0.650) | 0.637 (0.564 to 0.710) | 8.8 (7.8 to 10.0) | -8.8 (-10.0 to -7.8) |
| GBM | 0.649 (0.590 to 0.700) | 0.628 (0.567 to 0.689) | 0.606 (0.538 to 0.675) | 7.4 (6.3 to 8.5) | -7.4 (-8.5 to -6.3) |
| Google | 0.615 (0.556 to 0.668) | 0.658 (0.594 to 0.718) | 0.633 (0.573 to 0.696) | 9.4 (7.9 to 11.8) | +8.9 (+6.6 to +11.3) |
| GBM + Google | 0.511 (0.438 to 0.576) | 0.581 (0.519 to 0.642) | 0.663 (0.579 to 0.746) | 11.1 (10.0 to 12.2) | -11.1 (-12.2 to -10.0) |
| GBM, same formula without Google | 0.649 (0.590 to 0.700) | 0.628 (0.567 to 0.689) | 0.614 (0.543 to 0.684) | 9.1 (8.0 to 10.2) | -9.1 (-10.2 to -8.0) |
| GBM, tables only | 0.534 (0.467 to 0.592) | 0.592 (0.531 to 0.651) | 0.638 (0.562 to 0.712) | 9.3 (8.2 to 10.3) | -9.3 (-10.3 to -8.2) |
| GBM told the facts by hand | 0.772 (0.730 to 0.809) | 0.676 (0.616 to 0.737) | 0.556 (0.502 to 0.610) | 2.1 (1.3 to 3.5) | -1.9 (-3.1 to -0.8) |
| Google, tables only | 0.545 (0.477 to 0.608) | 0.613 (0.551 to 0.673) | 0.620 (0.548 to 0.691) | 7.2 (6.2 to 8.5) | -7.2 (-8.4 to -6.1) |
| Average of GBM and Google | 0.670 (0.615 to 0.719) | 0.667 (0.602 to 0.728) | 0.564 (0.513 to 0.618) | 3.5 (2.5 to 5.2) | +0.8 (-0.8 to +2.3) |
| The product's past return rate | 0.473 (0.408 to 0.534) | 0.574 (0.518 to 0.630) | 0.645 (0.567 to 0.718) | 9.2 (8.1 to 10.4) | -9.2 (-10.3 to -8.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.782 (0.728 to 0.834) | 0.483 (0.430 to 0.540) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.117 (-0.149 to -0.085) | -0.036 (-0.062 to -0.008) | +0.031 (+0.016 to +0.046) |
| Regression minus Google | -0.082 (-0.160 to -0.005) | -0.066 (-0.134 to +0.003) | +0.004 (-0.078 to +0.085) |
| Regression minus GBM + Google | +0.021 (-0.012 to +0.053) | +0.011 (-0.013 to +0.035) | -0.025 (-0.042 to -0.008) |
| GBM minus Google | +0.034 (-0.032 to +0.101) | -0.030 (-0.092 to +0.032) | -0.027 (-0.102 to +0.048) |
| GBM minus GBM + Google | +0.138 (+0.110 to +0.170) | +0.047 (+0.023 to +0.072) | -0.057 (-0.077 to -0.035) |
| Google minus GBM + Google | +0.103 (+0.020 to +0.191) | +0.077 (-0.001 to +0.157) | -0.030 (-0.123 to +0.064) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.2% (8.6% to 11.6%) | 18.2% (15.4% to 20.6%) | 31.8% (28.8% to 34.8%) |
| GBM | 10.8% (9.4% to 12.4%) | 21.1% (18.3% to 22.9%) | 35.5% (32.6% to 38.9%) |
| Google | 7.3% (5.5% to 9.3%) | 16.0% (13.5% to 18.4%) | 29.4% (26.7% to 32.5%) |
| GBM + Google | 9.4% (7.9% to 11.3%) | 19.3% (16.2% to 21.2%) | 33.0% (29.8% to 36.2%) |
| GBM, same formula without Google | 10.8% (9.4% to 12.4%) | 21.1% (18.3% to 22.9%) | 35.5% (32.6% to 38.9%) |
| GBM, tables only | 9.6% (8.1% to 11.5%) | 18.8% (15.6% to 20.9%) | 32.4% (29.3% to 35.2%) |
| GBM told the facts by hand | 11.6% (10.1% to 13.4%) | 22.5% (20.4% to 24.6%) | 38.3% (35.8% to 41.5%) |
| Google, tables only | 10.0% (8.6% to 11.6%) | 18.9% (16.5% to 21.4%) | 33.9% (31.0% to 36.6%) |
| Average of GBM and Google | 11.8% (9.8% to 13.0%) | 18.9% (16.5% to 21.2%) | 33.1% (29.7% to 35.6%) |
| The product's past return rate | 8.6% (7.8% to 9.5%) | 16.5% (15.2% to 17.8%) | 30.4% (28.0% to 32.4%) |
| True odds (the ceiling) | 14.4% (13.6% to 15.3%) | 26.6% (25.1% to 28.0%) | 46.2% (44.2% to 48.1%) |

## Twins: 180 pairs, 146 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 146 | All pairs, 180 | The other customer told something that is no problem with this product, 86 | The other customer told only of something that is over, and said so, 33 | The other customer told only of somebody else's problem (few), 27 | The other customer told nothing on the subject, 34 |
|---|---|---|---|---|---|---|
| Regression | 58.9% (50.7% to 67.1%) | 55.0% (47.7% to 62.2%) | 61.6% (51.1% to 72.1%) | 60.6% (42.4% to 75.8%) | 48.1% (29.6% to 66.7%) | 38.2% (23.5% to 55.9%) |
| GBM | 78.1% (70.7% to 84.3%) | 72.2% (65.3% to 78.3%) | 77.9% (68.0% to 86.1%) | 78.8% (62.3% to 90.9%) | 77.8% (59.2% to 92.6%) | 47.1% (29.4% to 64.7%) |
| Google | 87.7% (81.3% to 93.2%) | 86.7% (80.9% to 91.7%) | 84.9% (75.8% to 91.9%) | 93.9% (80.4% to 100.0%) | 88.9% (71.9% to 100.0%) | 82.3% (66.5% to 94.1%) |
| GBM + Google | 55.5% (47.3% to 63.7%) | 52.2% (45.0% to 59.4%) | 57.0% (46.4% to 66.9%) | 54.5% (36.4% to 72.7%) | 51.8% (33.3% to 70.4%) | 38.2% (23.5% to 55.9%) |
| GBM, same formula without Google | 78.1% (70.7% to 84.3%) | 72.2% (65.3% to 78.3%) | 77.9% (68.0% to 86.1%) | 78.8% (62.3% to 90.9%) | 77.8% (59.2% to 92.6%) | 47.1% (29.4% to 64.7%) |
| GBM, tables only | 60.3% (52.0% to 68.5%) | 55.0% (47.7% to 62.1%) | 60.5% (48.8% to 70.9%) | 60.6% (42.4% to 75.8%) | 59.3% (40.7% to 77.8%) | 32.4% (17.6% to 50.0%) |
| GBM told the facts by hand | 91.8% (86.2% to 95.9%) | 90.0% (84.8% to 93.9%) | 97.7% (91.9% to 100.0%) | 72.7% (55.8% to 87.9%) | 96.3% (81.7% to 100.0%) | 82.3% (66.5% to 94.1%) |
| Google, tables only | 61.6% (53.5% to 69.2%) | 56.1% (48.8% to 63.3%) | 58.1% (46.5% to 68.6%) | 72.7% (55.8% to 87.9%) | 59.3% (40.7% to 77.8%) | 32.4% (17.6% to 50.0%) |
| Average of GBM and Google | 89.7% (83.7% to 94.5%) | 87.2% (81.6% to 91.7%) | 87.2% (78.5% to 94.2%) | 90.9% (76.4% to 100.0%) | 96.3% (81.7% to 100.0%) | 76.5% (60.0% to 91.2%) |
| The product's past return rate | 50.0% (42.0% to 58.0%) | 50.0% (42.8% to 57.2%) | 50.0% (39.7% to 60.3%) | 50.0% (33.9% to 66.1%) | 50.0% (32.4% to 67.7%) | 50.0% (34.1% to 65.9%) |
| True odds (the ceiling) | 97.3% (93.2% to 99.3%) | 97.2% (93.7% to 99.4%) | 96.5% (90.2% to 100.0%) | 100.0% (89.6% to 100.0%) | 96.3% (81.7% to 100.0%) | 97.1% (85.1% to 100.0%) |
| Google, no photos | 84.9% (78.2% to 90.4%) | 81.7% (75.4% to 87.2%) | 80.2% (70.6% to 88.4%) | 93.9% (80.4% to 100.0%) | 88.9% (71.9% to 100.0%) | 67.7% (50.8% to 82.3%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.3% (42.3% to 58.3%) | 50.3% (43.0% to 57.5%) |
| More returns refused | 49.7% (41.7% to 57.7%) | 49.7% (42.5% to 57.0%) |
| More text by the customer | 56.9% (48.6% to 65.1%) | 54.7% (47.4% to 61.9%) |
| More conversations | 51.4% (43.3% to 59.3%) | 50.3% (43.0% to 57.5%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 41 | 0.78 (0.58 to 0.90) | 0.81 (0.63 to 0.90) | 0.41 (0.11 to 0.67) | 0.78 (0.57 to 0.90) |
| Runs into something told in words only | 36 | 0.78 (0.52 to 0.91) | 0.80 (0.58 to 0.91) | 0.32 (-0.01 to 0.63) | 0.78 (0.52 to 0.89) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 4 | 1.00 | 1.00 | 1.00 | 0.80 |
| Runs into something never told | 49 | 0.69 (0.48 to 0.84) | 0.69 (0.48 to 0.83) | 0.65 (0.42 to 0.80) | 0.69 (0.49 to 0.83) |
| Runs into nothing | 2,046 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.73 to 0.78) | 0.84 (0.82 to 0.85) |
| False lead: told, but said to be over, or no problem here | 190 | 0.88 (0.82 to 0.92) | 0.86 (0.79 to 0.91) | 0.75 (0.65 to 0.82) | 0.85 (0.78 to 0.90) |
| Last contact by email | 771 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.78 (0.74 to 0.81) | 0.84 (0.81 to 0.86) |
| Last contact by chat | 528 | 0.80 (0.76 to 0.83) | 0.81 (0.77 to 0.84) | 0.73 (0.68 to 0.77) | 0.80 (0.76 to 0.83) |
| Last contact by phone | 837 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.88) | 0.77 (0.73 to 0.80) | 0.84 (0.82 to 0.86) |
| 1 conversation | 342 | 0.77 (0.71 to 0.81) | 0.79 (0.74 to 0.83) | 0.74 (0.68 to 0.79) | 0.77 (0.72 to 0.82) |
| 2 or 3 conversations | 604 | 0.83 (0.80 to 0.86) | 0.83 (0.80 to 0.86) | 0.78 (0.74 to 0.81) | 0.83 (0.79 to 0.85) |
| 4 to 7 conversations | 608 | 0.82 (0.79 to 0.85) | 0.84 (0.81 to 0.86) | 0.75 (0.71 to 0.79) | 0.83 (0.80 to 0.86) |
| 8 or more conversations | 582 | 0.87 (0.85 to 0.89) | 0.88 (0.86 to 0.90) | 0.78 (0.74 to 0.81) | 0.87 (0.84 to 0.89) |
| Was denied a return before | 404 | 0.84 (0.80 to 0.87) | 0.84 (0.81 to 0.87) | 0.73 (0.68 to 0.78) | 0.84 (0.80 to 0.87) |
| Told the shop a fact while being denied a return (few) | 2 | -1.00 | 1.00 | 1.00 | -1.00 |
| Never denied a return | 1,732 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.86) | 0.77 (0.75 to 0.79) | 0.83 (0.81 to 0.84) |
| Had an approved return that was never sent | 441 | 0.82 (0.78 to 0.86) | 0.84 (0.80 to 0.87) | 0.79 (0.74 to 0.83) | 0.83 (0.79 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| No approved return left unsent | 1,695 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.76 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| Customer for less than a year | 275 | 0.76 (0.69 to 0.81) | 0.77 (0.71 to 0.82) | 0.67 (0.59 to 0.74) | 0.77 (0.70 to 0.81) |
| Customer for a year or more | 1,861 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.84 (0.82 to 0.85) |
| On sale for less than 3 months | 124 | 0.78 (0.67 to 0.85) | 0.80 (0.71 to 0.87) | 0.67 (0.55 to 0.77) | 0.81 (0.72 to 0.87) |
| On sale for 3 months or more | 2,012 | 0.83 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.74 to 0.79) | 0.83 (0.81 to 0.85) |
| No photo in any conversation | 1,313 | 0.82 (0.79 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.73 to 0.78) | 0.82 (0.80 to 0.84) |
| At least one photo | 823 | 0.85 (0.83 to 0.87) | 0.87 (0.84 to 0.88) | 0.77 (0.74 to 0.81) | 0.85 (0.83 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 166 | 78.9% (72.1% to 84.9%) | 132 | 91.7% (85.7% to 96.2%) | 82.6% (75.2% to 88.6%) |
| told by photo only | 45 | 37.8% (22.2% to 52.4%) | 44 | 72.7% (58.1% to 86.4%) | 43.2% (29.5% to 59.1%) |
| told in words and by photo (few) | 8 | 50.0% | 4 | 75.0% | 50.0% |
| never told | 47 | 4.3% (0.0% to 14.3%) | 0 | - | - |
| told less than 3 months ago (few) | 15 | 60.0% (33.3% to 80.2%) | 3 | 100.0% | 66.7% |
| told 3 to 12 months ago | 52 | 73.1% (59.6% to 84.6%) | 43 | 90.7% (78.4% to 97.7%) | 62.8% (47.9% to 76.7%) |
| told 1 to 2 years ago | 42 | 66.7% (51.5% to 81.0%) | 36 | 83.3% (68.1% to 94.4%) | 86.1% (71.3% to 97.2%) |
| told more than 2 years ago | 110 | 70.0% (60.6% to 78.9%) | 98 | 85.7% (77.4% to 92.9%) | 71.4% (61.2% to 79.6%) |
| told by email | 85 | 67.1% (56.5% to 76.5%) | 71 | 85.9% (76.0% to 93.0%) | 66.2% (54.6% to 76.1%) |
| told by chat | 62 | 67.7% (55.3% to 79.0%) | 51 | 80.4% (67.5% to 90.2%) | 66.7% (53.0% to 78.4%) |
| told by phone | 72 | 73.6% (62.4% to 83.3%) | 58 | 93.1% (83.6% to 98.3%) | 84.5% (73.1% to 93.1%) |
| told no fact while being denied a return | 214 | 69.2% (62.7% to 75.0%) | 175 | 87.4% (81.7% to 92.0%) | 72.0% (64.9% to 78.3%) |
| told a fact while being denied a return (few) | 5 | 80.0% | 5 | 60.0% | 80.0% |
| told no fact about a return approved but never sent | 217 | 69.6% (63.1% to 75.3%) | 179 | 86.6% (80.8% to 91.1%) | 72.1% (65.1% to 78.2%) |
| told a fact about a return approved but never sent (few) | 2 | 50.0% | 1 | 100.0% | 100.0% |
| 1 conversation | 35 | 71.4% (54.3% to 85.7%) | 31 | 87.1% (71.2% to 96.8%) | 74.2% (56.8% to 90.3%) |
| 2 or 3 conversations | 70 | 72.9% (61.5% to 82.9%) | 61 | 82.0% (70.5% to 91.8%) | 70.5% (58.1% to 82.0%) |
| 4 to 7 conversations | 66 | 66.7% (54.5% to 77.3%) | 57 | 87.7% (76.8% to 94.7%) | 80.7% (68.4% to 89.5%) |
| 8 or more conversations | 48 | 66.7% (52.4% to 79.6%) | 31 | 93.5% (79.3% to 100.0%) | 58.1% (38.7% to 74.2%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| petite (few) | 16 | 43.8% (18.8% to 68.8%) | 12 | 83.3% (55.2% to 100.0%) | 75.0% (46.8% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| tall (few) | 16 | 50.0% (25.0% to 75.0%) | 13 | 84.6% (57.8% to 100.0%) | 61.5% (30.8% to 84.6%) | 11 | 0.0% (0.0% to 25.9%) |
| iphone_home (few) | 14 | 85.7% (60.1% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 100.0% (75.8% to 100.0%) | 19 | 0.0% (0.0% to 16.8%) |
| hates_assembly (few) | 13 | 46.2% (23.1% to 70.9%) | 12 | 66.7% (39.1% to 91.7%) | 50.0% (25.0% to 75.0%) | 2 | 0.0% |
| orders_to_compare (few) | 12 | 0.0% (0.0% to 24.2%) | 8 | 100.0% | 87.5% | 34 | 0.0% (0.0% to 11.0%) |
| wide_feet (few) | 10 | 100.0% (72.2% to 100.0%) | 6 | 100.0% | 83.3% | 7 | 14.3% |
| android_home (few) | 9 | 100.0% | 8 | 100.0% | 100.0% | 15 | 0.0% (0.0% to 20.4%) |
| no_apps (few) | 9 | 100.0% | 9 | 100.0% | 88.9% | 6 | 0.0% |
| helps_parent (few) | 7 | 14.3% | 5 | 60.0% | 40.0% | 13 | 0.0% (0.0% to 24.2%) |
| low_sugar (few) | 7 | 71.4% | 4 | 100.0% | 75.0% | 5 | 0.0% |
| sleeps_hot (few) | 7 | 100.0% | 6 | 100.0% | 100.0% | 3 | 33.3% |
| tiny_counter (few) | 7 | 85.7% | 7 | 85.7% | 57.1% | 10 | 0.0% (0.0% to 27.8%) |
| vegan (few) | 7 | 100.0% | 4 | 100.0% | 100.0% | 12 | 8.3% (0.0% to 35.4%) |
| wool_itch (few) | 7 | 100.0% | 6 | 83.3% | 66.7% | 16 | 0.0% (0.0% to 19.4%) |
| induction_hob (few) | 6 | 100.0% | 6 | 100.0% | 66.7% | 6 | 0.0% |
| no_plastic_food (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 4 | 0.0% |
| hates_synthetics (few) | 5 | 60.0% | 3 | 100.0% | 66.7% | 25 | 8.0% (0.0% to 25.0%) |
| no_outdoor_space (few) | 5 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| partner_vetoes (few) | 5 | 80.0% | 4 | 100.0% | 50.0% | 12 | 0.0% (0.0% to 25.9%) |
| small_hands (few) | 5 | 60.0% | 5 | 60.0% | 60.0% | 3 | 0.0% |
| between_sizes (few) | 4 | 75.0% | 2 | 50.0% | 50.0% | 22 | 13.6% (0.0% to 33.3%) |
| nickel_allergy (few) | 4 | 100.0% | 4 | 75.0% | 25.0% | 3 | 0.0% |
| no_drilling (few) | 4 | 100.0% | 4 | 100.0% | 50.0% | 6 | 0.0% |
| one_event (few) | 4 | 0.0% | 4 | 75.0% | 50.0% | 7 | 0.0% |
| back_injury (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| fragrance_sensitive (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 7 | 0.0% |
| low_vision (few) | 3 | 66.7% | 3 | 66.7% | 66.7% | 6 | 0.0% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 6 | 0.0% |
| gluten_free (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 4 | 0.0% |
| heavy_chewer (few) | 2 | 50.0% | 2 | 100.0% | 50.0% | 6 | 16.7% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 2 | 50.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 7 | 0.0% |
| no_caffeine (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 3 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| picky_cat (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 5 | 0.0% |
| small_apartment (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 6 | 16.7% |
| weak_wifi (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 2,048 | 39 | 0.958 (0.920 to 0.984) | 64.1% (48.2% to 79.0%) | 1.1% (0.7% to 1.7%) |
| twins | 360 | 180 | 0.922 (0.892 to 0.949) | 70.6% (63.5% to 76.7%) | 1.7% (0.0% to 4.8%) |

### What the photos add

Everyday orders with a photo in view, 823: ranking score 0.773 (0.737 to 0.805) with photos, 0.784 (0.748 to 0.813) without, difference -0.010 (-0.021 to -0.000).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 132 | 91.7% (85.7% to 96.2%) | 91.7% (85.7% to 96.2%) | +0.0 (-2.4 to +2.4) |
| told by photo only | 44 | 72.7% (58.1% to 86.4%) | 52.3% (37.9% to 66.2%) | +20.4 (+6.7 to +34.1) |
| told in words and by photo (few) | 4 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 60 | 34 | -0.11 (-0.31 to +0.08) | -0.03 (-0.21 to +0.12) | -0.10 (-0.27 to +0.05) |
| twins, over or somebody else's, against all others | 60 | 120 | -0.22 (-0.38 to -0.07) | -0.08 (-0.20 to +0.04) | -0.14 (-0.25 to -0.01) |
| twins, over | 33 | 34 | -0.10 (-0.35 to +0.13) | +0.01 (-0.16 to +0.18) | -0.09 (-0.25 to +0.08) |
| twins, somebody else's | 27 | 34 | -0.11 (-0.33 to +0.06) | -0.08 (-0.29 to +0.12) | -0.10 (-0.31 to +0.10) |
| twins, no problem with this product | 86 | 34 | +0.13 (-0.07 to +0.32) | +0.04 (-0.13 to +0.21) | +0.04 (-0.14 to +0.21) |
| everyday, any | 174 | 1788 | +0.11 (+0.00 to +0.22) | +0.03 (-0.04 to +0.11) | +0.04 (-0.04 to +0.11) |
| everyday, over | 3 | 1788 | -0.37 (-2.19 to +0.99) | +0.01 (-1.03 to +0.80) | -0.18 (-1.02 to +0.49) |
| everyday, no problem with this product | 171 | 1788 | +0.12 (+0.01 to +0.22) | +0.04 (-0.04 to +0.11) | +0.04 (-0.04 to +0.12) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 2,497 | 0 | 0 | 17,300,731 | 5,304 | 41,484 | 0.64 |
| test | tables | 2,496 | 0 | 0 | 10,393,087 | 3,270 | 24,889 | 0.48 |
| test | no_photos | 965 | 0 | 0 | 8,629,010 | 7,615 | 39,844 | 0.58 |
| past | messy | 1,238 | 0 | 0 | 5,239,416 | 3,162 | 27,240 | 0.52 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KGFSHR8VVB4 | Down Alternative Comforter, King | 14% | 22% | 53% | 14% | 17% | no |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 28% | 71% | yes |
| Twins: told something that is no problem with this product | KDNTER7CX7V | Video Doorbell, 2K, Battery Powered | 11% | 9% | 19% | 7% | 3% | no |
| Twins: told only old news or somebody else's problem | KYAGTHHBF54 | Magnetic Battery Pack for iPhone, 5,000 mAh | 10% | 10% | 16% | 9% | 4% | no |
| Twins: told nothing on the subject | KAM9JGRTNMD | Tufted Chaise Lounge | 13% | 13% | 17% | 12% | 3% | yes |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 30% | 70% | yes |
| Everyday: runs into something a photo showed | KCJYYG6G93F | Plastic Food Container Set, 40 Pieces | 10% | 14% | 15% | 13% | 23% | no |
| Everyday: runs into something never told | K5N6VMXJBBE | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 25% | 54% | yes |
| Everyday: a false lead | KAVGF5CGNEW | Cotton Waffle Blanket, Queen | 16% | 11% | 12% | 10% | 13% | no |
| Everyday: runs into nothing and came back | K2Q8GGMW3AX | Extending Dining Table, Seats 4-6 | 16% | 14% | 19% | 12% | 9% | yes |
| Everyday: runs into nothing and was kept | K4NDZ2CNYHQ | Heated Throw Blanket, 50 x 60 in | 13% | 11% | 11% | 11% | 7% | no |
| All test orders: the customer told a fact while being denied a return | KP7K9TY22FN | Giant Breed Orthopedic Bed, 54 in | 18% | 23% | 21% | 20% | 28% | no |
