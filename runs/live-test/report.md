# Report: live-test

> **PROVISIONAL: 2,083 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 1,032 of 9,410 past orders.**

Made 2026-12-29 06:28 UTC from 2,083 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.078 (-0.093 to -0.063), n = 1,781 of 1,348 customers<br>What M1 can show is limited: 34 of these orders (1.9% (1.3% to 2.7%)) run into something the customer had told. Knowing all of that perfectly adds 0.019 (0.011 to 0.027) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.075 (-0.091 to -0.059), n = 1,781 of 1,348 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.002 (-0.006 to +0.002), n = 1,781 of 1,348 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.002 (-0.035 to +0.031). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.021 (-0.032 to -0.010), n = 1,781 of 1,348 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.0% (79.9% to 92.7%), n = 123<br>Google minus GBM, hard twins: right twins +10.6 (+2.1 to +19.1) points, n = 123<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 59.4%).<br>Hard pairs whose other customer told of something harmless here, 69: Google 81.2% (70.4% to 89.9%), GBM 73.9% (62.5% to 84.1%).<br>Hard pairs whose other customer told of something over, and said so (few), 28: Google 96.4% (82.3% to 100.0%), GBM 82.1% (64.4% to 92.9%).<br>Of these, an agent answered that it does not stand in the way (few), 17: Google 94.1% (73.0% to 100.0%), GBM 76.5% (52.7% to 94.1%).<br>Of these, an agent did not answer that it does not stand in the way (few), 11: Google 100.0% (74.1% to 100.0%), GBM 90.9% (62.3% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem (few), 26: Google 92.3% (75.9% to 100.0%), GBM 76.9% (58.0% to 92.3%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (2.9 to 4.0) points, n = 1,781 of 1,348 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+2.9 to +4.0) points, n = 1,781 of 1,348 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 76.0% (56.6% to 92.0%), n = 25<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 60.0% (40.0% to 80.0%), n = 25<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +16.0 (-2.2 to +36.0) points, n = 25<br>Too few customers or pairs for a verdict.<br>These 25 pairs (few): 76.0% (56.6% to 92.0%) with photos, 60.0% (40.0% to 80.0%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 16 pairs (few) remain without the 9 in which a customer's words describe another view than the picture: 75.0% (50.0% to 93.8%) with photos, 62.5% (37.5% to 87.5%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 26 hard pairs told by photo only (few): 76.9% (58.0% to 92.3%) with photos, 61.5% (42.3% to 80.8%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 51.9% (33.8% to 69.6%) of them. |
| 7 | Is it fooled by old news and other people's problems? | undecided, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.109 (-0.315 to 0.097), n = 28<br>Too few customers or pairs for a verdict. |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.003 (-0.001 to +0.007), n = 1,781 of 1,348 customers<br>The gain is too small to matter. |

## Everyday orders: 1,781, of 1,348 customers

Orders of one customer are alike, so they tell as much as 1,608 independent orders would about the true odds, and as 1,781 about what came back.

13.0% (11.4% to 14.6%) came back. Saying that of every order would give a log loss of 0.386 (0.356 to 0.416).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.831 (0.814 to 0.847) | 0.736 (0.701 to 0.768) | 0.344 (0.318 to 0.373) | 0.5 (0.4 to 1.1) | +0.5 (-0.1 to +1.0) |
| GBM | 0.844 (0.828 to 0.858) | 0.736 (0.701 to 0.769) | 0.344 (0.318 to 0.373) | 0.4 (0.3 to 1.0) | +0.4 (-0.2 to +0.8) |
| Google | 0.766 (0.744 to 0.787) | 0.712 (0.675 to 0.745) | 0.365 (0.339 to 0.392) | 3.5 (2.9 to 4.0) | +3.5 (+2.9 to +4.0) |
| GBM + Google | 0.842 (0.826 to 0.856) | 0.736 (0.701 to 0.768) | 0.348 (0.322 to 0.376) | 2.1 (1.7 to 2.7) | -0.3 (-0.9 to +0.2) |
| GBM, same formula without Google | 0.844 (0.828 to 0.858) | 0.736 (0.701 to 0.769) | 0.345 (0.318 to 0.374) | 1.2 (0.8 to 1.7) | -0.2 (-0.8 to +0.3) |
| GBM, tables only | 0.841 (0.824 to 0.856) | 0.732 (0.697 to 0.764) | 0.346 (0.320 to 0.374) | 0.5 (0.4 to 1.1) | +0.5 (-0.1 to +0.9) |
| GBM told the facts by hand | 0.848 (0.833 to 0.863) | 0.742 (0.706 to 0.774) | 0.342 (0.315 to 0.370) | 0.5 (0.4 to 1.0) | +0.3 (-0.2 to +0.8) |
| Google, tables only | 0.787 (0.767 to 0.805) | 0.718 (0.682 to 0.752) | 0.355 (0.328 to 0.382) | 1.4 (1.0 to 2.0) | +1.3 (+0.8 to +1.8) |
| Average of GBM and Google | 0.824 (0.807 to 0.840) | 0.730 (0.694 to 0.762) | 0.350 (0.325 to 0.376) | 1.9 (1.5 to 2.4) | +1.9 (+1.4 to +2.4) |
| The product's past return rate | 0.765 (0.742 to 0.785) | 0.711 (0.673 to 0.746) | 0.354 (0.327 to 0.383) | 0.5 (0.3 to 1.2) | +0.4 (-0.2 to +1.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.800 (0.765 to 0.832) | 0.307 (0.281 to 0.335) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.013 (-0.019 to -0.007) | -0.001 (-0.008 to +0.006) | +0.000 (-0.003 to +0.003) |
| Regression minus Google | +0.065 (+0.049 to +0.080) | +0.024 (+0.003 to +0.044) | -0.021 (-0.031 to -0.011) |
| Regression minus GBM + Google | -0.011 (-0.017 to -0.004) | -0.000 (-0.009 to +0.008) | -0.004 (-0.009 to +0.001) |
| GBM minus Google | +0.078 (+0.063 to +0.093) | +0.025 (+0.006 to +0.043) | -0.021 (-0.031 to -0.012) |
| GBM minus GBM + Google | +0.002 (-0.002 to +0.006) | +0.001 (-0.005 to +0.006) | -0.004 (-0.008 to +0.001) |
| Google minus GBM + Google | -0.076 (-0.089 to -0.063) | -0.024 (-0.040 to -0.008) | +0.017 (+0.007 to +0.027) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.6% (13.8% to 17.2%) | 27.6% (25.4% to 29.5%) | 45.7% (43.3% to 48.0%) |
| GBM | 15.4% (13.9% to 17.1%) | 28.0% (25.9% to 30.0%) | 46.5% (44.3% to 48.6%) |
| Google | 13.6% (11.9% to 15.3%) | 25.9% (23.5% to 27.6%) | 43.2% (40.8% to 45.6%) |
| GBM + Google | 15.4% (13.9% to 17.2%) | 27.9% (25.7% to 29.7%) | 46.3% (44.1% to 48.4%) |
| GBM, same formula without Google | 15.4% (13.9% to 17.1%) | 28.0% (25.9% to 30.0%) | 46.5% (44.3% to 48.6%) |
| GBM, tables only | 15.3% (13.8% to 16.9%) | 27.3% (25.1% to 29.2%) | 45.8% (43.6% to 48.0%) |
| GBM told the facts by hand | 16.0% (14.4% to 17.7%) | 28.5% (26.3% to 30.4%) | 46.7% (44.4% to 48.7%) |
| Google, tables only | 14.9% (13.2% to 16.4%) | 26.4% (24.3% to 28.3%) | 43.9% (41.6% to 46.4%) |
| Average of GBM and Google | 15.0% (13.3% to 16.6%) | 26.9% (24.9% to 28.9%) | 45.9% (43.5% to 47.8%) |
| The product's past return rate | 12.7% (11.2% to 14.6%) | 23.9% (21.6% to 25.9%) | 42.5% (40.1% to 44.8%) |
| True odds (the ceiling) | 24.6% (23.3% to 25.7%) | 38.4% (36.7% to 39.9%) | 56.0% (54.4% to 57.4%) |

## Twin orders: 302, of 302 customers

27.2% (22.9% to 31.8%) came back. Saying that of every order would give a log loss of 0.585 (0.542 to 0.630).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.509 (0.433 to 0.575) | 0.585 (0.521 to 0.649) | 0.628 (0.550 to 0.708) | 8.9 (7.8 to 10.1) | -8.9 (-10.1 to -7.7) |
| GBM | 0.628 (0.559 to 0.688) | 0.622 (0.557 to 0.688) | 0.598 (0.525 to 0.673) | 7.4 (6.2 to 8.6) | -7.4 (-8.6 to -6.2) |
| Google | 0.610 (0.542 to 0.674) | 0.652 (0.583 to 0.718) | 0.628 (0.562 to 0.697) | 8.9 (7.5 to 11.5) | +8.2 (+5.8 to +10.8) |
| GBM + Google | 0.610 (0.536 to 0.673) | 0.626 (0.558 to 0.691) | 0.607 (0.532 to 0.682) | 9.9 (8.6 to 11.2) | -9.9 (-11.2 to -8.6) |
| GBM, same formula without Google | 0.628 (0.559 to 0.688) | 0.622 (0.557 to 0.688) | 0.602 (0.528 to 0.678) | 8.9 (7.7 to 10.1) | -8.9 (-10.1 to -7.7) |
| GBM, tables only | 0.507 (0.429 to 0.574) | 0.587 (0.523 to 0.652) | 0.627 (0.548 to 0.709) | 9.3 (8.2 to 10.6) | -9.3 (-10.5 to -8.2) |
| GBM told the facts by hand | 0.762 (0.711 to 0.805) | 0.667 (0.601 to 0.733) | 0.554 (0.494 to 0.616) | 2.1 (1.4 to 3.7) | -1.9 (-3.2 to -0.5) |
| Google, tables only | 0.524 (0.441 to 0.593) | 0.607 (0.540 to 0.673) | 0.611 (0.536 to 0.686) | 7.2 (6.1 to 8.6) | -7.2 (-8.5 to -6.0) |
| Average of GBM and Google | 0.663 (0.600 to 0.721) | 0.661 (0.591 to 0.727) | 0.561 (0.506 to 0.618) | 3.2 (2.2 to 5.1) | +0.4 (-1.2 to +2.0) |
| The product's past return rate | 0.449 (0.370 to 0.516) | 0.575 (0.511 to 0.634) | 0.630 (0.552 to 0.712) | 9.3 (8.0 to 10.6) | -9.2 (-10.5 to -7.9) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.767 (0.704 to 0.826) | 0.490 (0.430 to 0.553) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.118 (-0.158 to -0.083) | -0.037 (-0.067 to -0.005) | +0.030 (+0.015 to +0.046) |
| Regression minus Google | -0.100 (-0.194 to -0.021) | -0.067 (-0.144 to +0.011) | -0.000 (-0.087 to +0.084) |
| Regression minus GBM + Google | -0.101 (-0.144 to -0.062) | -0.040 (-0.074 to -0.008) | +0.021 (+0.003 to +0.039) |
| GBM minus Google | +0.018 (-0.063 to +0.086) | -0.030 (-0.098 to +0.039) | -0.031 (-0.108 to +0.045) |
| GBM minus GBM + Google | +0.018 (-0.005 to +0.040) | -0.004 (-0.022 to +0.014) | -0.009 (-0.024 to +0.005) |
| Google minus GBM + Google | -0.000 (-0.065 to +0.072) | +0.026 (-0.032 to +0.086) | +0.022 (-0.054 to +0.100) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.8% (8.2% to 11.6%) | 18.0% (15.1% to 20.8%) | 31.6% (28.2% to 34.5%) |
| GBM | 10.7% (9.3% to 12.5%) | 20.7% (17.7% to 22.8%) | 35.4% (31.8% to 38.7%) |
| Google | 7.4% (5.6% to 9.6%) | 16.9% (13.6% to 19.1%) | 29.3% (26.5% to 32.8%) |
| GBM + Google | 10.7% (9.0% to 12.3%) | 20.1% (17.4% to 22.4%) | 35.2% (31.5% to 38.5%) |
| GBM, same formula without Google | 10.7% (9.3% to 12.5%) | 20.7% (17.7% to 22.8%) | 35.4% (31.8% to 38.7%) |
| GBM, tables only | 9.6% (8.1% to 11.7%) | 18.8% (15.2% to 21.0%) | 31.4% (28.3% to 34.6%) |
| GBM told the facts by hand | 11.6% (9.9% to 13.2%) | 21.8% (19.6% to 24.3%) | 37.4% (34.8% to 40.7%) |
| Google, tables only | 10.0% (8.3% to 11.8%) | 18.9% (16.1% to 21.3%) | 33.5% (30.4% to 36.4%) |
| Average of GBM and Google | 11.0% (9.2% to 12.9%) | 18.5% (15.9% to 20.8%) | 32.8% (29.5% to 36.0%) |
| The product's past return rate | 8.6% (7.8% to 9.7%) | 16.6% (15.2% to 18.1%) | 30.0% (27.2% to 32.3%) |
| True odds (the ceiling) | 14.3% (13.3% to 15.2%) | 26.2% (24.7% to 27.7%) | 45.4% (43.3% to 47.4%) |

## Twins: 151 pairs, 123 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 123 | All pairs, 151 | The other customer told something that is no problem with this product, 69 | The other customer told only of something that is over, and said so (few), 28 | The other customer told only of somebody else's problem (few), 26 | The other customer told nothing on the subject (few), 28 |
|---|---|---|---|---|---|---|
| Regression | 56.1% (47.1% to 65.0%) | 53.0% (44.4% to 60.9%) | 56.5% (44.8% to 68.1%) | 64.3% (45.8% to 79.3%) | 46.2% (26.9% to 65.4%) | 39.3% (21.4% to 57.6%) |
| GBM | 76.4% (68.2% to 83.7%) | 70.2% (62.5% to 77.5%) | 73.9% (62.3% to 84.1%) | 82.1% (64.4% to 92.9%) | 76.9% (58.0% to 92.3%) | 42.9% (25.0% to 60.9%) |
| Google | 87.0% (79.9% to 92.7%) | 86.1% (79.7% to 91.4%) | 81.2% (70.4% to 89.9%) | 96.4% (82.3% to 100.0%) | 92.3% (75.9% to 100.0%) | 82.1% (64.4% to 96.4%) |
| GBM + Google | 75.6% (67.3% to 83.7%) | 71.5% (63.9% to 78.8%) | 72.5% (61.0% to 82.6%) | 78.6% (60.5% to 92.9%) | 80.8% (62.1% to 96.2%) | 53.6% (35.7% to 71.4%) |
| GBM, same formula without Google | 76.4% (68.2% to 83.7%) | 70.2% (62.5% to 77.5%) | 73.9% (62.3% to 84.1%) | 82.1% (64.4% to 92.9%) | 76.9% (58.0% to 92.3%) | 42.9% (25.0% to 60.9%) |
| GBM, tables only | 58.5% (49.7% to 67.5%) | 53.6% (45.7% to 61.6%) | 56.5% (43.5% to 68.1%) | 64.3% (45.8% to 82.1%) | 57.7% (38.5% to 76.9%) | 32.1% (14.3% to 50.7%) |
| GBM told the facts by hand | 92.7% (86.7% to 96.8%) | 90.7% (85.0% to 95.4%) | 97.1% (90.0% to 100.0%) | 78.6% (60.5% to 92.9%) | 96.2% (81.1% to 100.0%) | 82.1% (64.4% to 96.4%) |
| Google, tables only | 60.2% (51.2% to 68.4%) | 55.0% (47.0% to 62.9%) | 52.2% (40.6% to 63.8%) | 78.6% (60.5% to 92.9%) | 61.5% (42.3% to 80.8%) | 32.1% (14.3% to 50.7%) |
| Average of GBM and Google | 90.2% (83.7% to 95.1%) | 87.4% (81.2% to 92.7%) | 84.1% (73.7% to 92.8%) | 96.4% (82.3% to 100.0%) | 100.0% (87.1% to 100.0%) | 75.0% (56.6% to 89.3%) |
| The product's past return rate | 50.0% (41.3% to 58.7%) | 50.0% (42.1% to 57.9%) | 50.0% (38.5% to 61.5%) | 50.0% (32.6% to 67.4%) | 50.0% (32.1% to 67.9%) | 50.0% (32.6% to 67.4%) |
| True odds (the ceiling) | 96.8% (91.9% to 99.2%) | 96.7% (92.5% to 99.3%) | 95.7% (88.0% to 100.0%) | 100.0% (87.9% to 100.0%) | 96.2% (81.1% to 100.0%) | 96.4% (82.3% to 100.0%) |
| Google, no photos | 83.7% (76.2% to 90.2%) | 80.1% (73.1% to 86.1%) | 75.4% (64.0% to 85.5%) | 96.4% (82.3% to 100.0%) | 92.3% (75.9% to 100.0%) | 64.3% (45.8% to 82.1%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.4% (41.7% to 59.1%) | 50.3% (42.4% to 58.2%) |
| More returns refused | 49.6% (40.9% to 58.3%) | 49.7% (41.8% to 57.6%) |
| More text by the customer, clearly above 50% | 59.4% (50.4% to 67.6%) | 56.0% (48.0% to 63.9%) |
| More conversations | 51.6% (42.9% to 60.3%) | 51.0% (43.1% to 58.8%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 34 | 0.81 (0.58 to 0.93) | 0.84 (0.64 to 0.94) | 0.48 (0.18 to 0.74) | 0.81 (0.59 to 0.92) |
| Runs into something told in words only (few) | 29 | 0.81 (0.58 to 0.94) | 0.83 (0.61 to 0.94) | 0.38 (-0.00 to 0.68) | 0.78 (0.54 to 0.91) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 4 | 1.00 | 1.00 | 1.00 | 1.00 |
| Runs into something never told | 43 | 0.66 (0.43 to 0.82) | 0.67 (0.42 to 0.83) | 0.64 (0.38 to 0.82) | 0.67 (0.41 to 0.84) |
| Runs into nothing | 1,704 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.85 (0.83 to 0.86) |
| False lead: told, but said to be over, or no problem here | 152 | 0.87 (0.80 to 0.91) | 0.86 (0.77 to 0.91) | 0.76 (0.66 to 0.83) | 0.85 (0.77 to 0.90) |
| Last contact by email | 630 | 0.84 (0.81 to 0.86) | 0.85 (0.83 to 0.88) | 0.78 (0.75 to 0.82) | 0.85 (0.83 to 0.87) |
| Last contact by chat | 455 | 0.79 (0.75 to 0.83) | 0.80 (0.76 to 0.84) | 0.72 (0.68 to 0.77) | 0.80 (0.76 to 0.83) |
| Last contact by phone | 696 | 0.84 (0.81 to 0.86) | 0.86 (0.83 to 0.88) | 0.78 (0.74 to 0.81) | 0.86 (0.83 to 0.88) |
| 1 conversation | 291 | 0.77 (0.71 to 0.81) | 0.79 (0.73 to 0.83) | 0.75 (0.69 to 0.80) | 0.79 (0.74 to 0.83) |
| 2 or 3 conversations | 510 | 0.85 (0.81 to 0.87) | 0.85 (0.82 to 0.88) | 0.79 (0.75 to 0.82) | 0.85 (0.82 to 0.88) |
| 4 to 7 conversations | 502 | 0.82 (0.78 to 0.85) | 0.83 (0.80 to 0.86) | 0.74 (0.69 to 0.78) | 0.83 (0.80 to 0.86) |
| 8 or more conversations | 478 | 0.86 (0.83 to 0.89) | 0.88 (0.85 to 0.90) | 0.78 (0.73 to 0.81) | 0.87 (0.84 to 0.89) |
| Was denied a return before | 327 | 0.84 (0.80 to 0.88) | 0.85 (0.81 to 0.88) | 0.73 (0.67 to 0.78) | 0.84 (0.80 to 0.88) |
| Told the shop a fact while being denied a return (few) | 2 | -1.00 | 1.00 | 1.00 | 1.00 |
| Never denied a return | 1,454 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.82 to 0.86) |
| Had an approved return that was never sent | 365 | 0.82 (0.76 to 0.86) | 0.84 (0.79 to 0.87) | 0.78 (0.73 to 0.82) | 0.84 (0.80 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| No approved return left unsent | 1,416 | 0.83 (0.81 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.74 to 0.79) | 0.84 (0.82 to 0.86) |
| Customer for less than a year | 236 | 0.76 (0.69 to 0.82) | 0.78 (0.71 to 0.84) | 0.69 (0.61 to 0.77) | 0.77 (0.70 to 0.83) |
| Customer for a year or more | 1,545 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.80) | 0.85 (0.83 to 0.86) |
| On sale for less than 3 months | 112 | 0.80 (0.71 to 0.86) | 0.82 (0.74 to 0.88) | 0.68 (0.56 to 0.78) | 0.81 (0.72 to 0.87) |
| On sale for 3 months or more | 1,669 | 0.83 (0.81 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.83 to 0.86) |
| No photo in any conversation | 1,105 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.73 to 0.79) | 0.83 (0.81 to 0.85) |
| At least one photo | 676 | 0.85 (0.82 to 0.87) | 0.86 (0.84 to 0.88) | 0.78 (0.75 to 0.81) | 0.86 (0.84 to 0.88) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 136 | 77.2% (69.5% to 83.8%) | 109 | 90.8% (83.9% to 95.4%) | 80.7% (72.3% to 88.1%) |
| told by photo only | 39 | 38.5% (23.1% to 54.1%) | 38 | 73.7% (58.0% to 86.8%) | 42.1% (26.3% to 57.9%) |
| told in words and by photo (few) | 8 | 50.0% | 4 | 75.0% | 50.0% |
| never told | 41 | 2.4% (0.0% to 12.6%) | 0 | - | - |
| told less than 3 months ago (few) | 12 | 66.7% (39.1% to 91.7%) | 2 | 100.0% | 50.0% |
| told 3 to 12 months ago | 42 | 69.0% (54.0% to 81.0%) | 35 | 88.6% (74.1% to 97.1%) | 60.0% (42.9% to 77.1%) |
| told 1 to 2 years ago | 36 | 63.9% (47.2% to 80.6%) | 31 | 83.9% (67.4% to 96.8%) | 87.1% (71.2% to 96.8%) |
| told more than 2 years ago | 93 | 68.8% (58.8% to 77.4%) | 83 | 85.5% (76.4% to 92.8%) | 68.7% (58.1% to 78.3%) |
| told by email | 74 | 70.3% (59.1% to 79.7%) | 63 | 87.3% (76.9% to 95.2%) | 68.2% (56.0% to 79.4%) |
| told by chat | 49 | 59.2% (44.9% to 73.5%) | 40 | 77.5% (62.5% to 90.0%) | 57.5% (42.2% to 72.5%) |
| told by phone | 60 | 71.7% (59.2% to 83.3%) | 48 | 91.7% (80.5% to 97.9%) | 83.3% (70.4% to 93.8%) |
| told no fact while being denied a return | 179 | 67.6% (60.4% to 74.0%) | 147 | 86.4% (79.9% to 91.8%) | 70.1% (62.2% to 76.9%) |
| told a fact while being denied a return (few) | 4 | 75.0% | 4 | 75.0% | 75.0% |
| told no fact about a return approved but never sent | 181 | 68.0% (60.9% to 74.6%) | 150 | 86.0% (79.5% to 91.3%) | 70.0% (62.2% to 76.8%) |
| told a fact about a return approved but never sent (few) | 2 | 50.0% | 1 | 100.0% | 100.0% |
| 1 conversation (few) | 29 | 69.0% (50.8% to 82.8%) | 25 | 84.0% (65.3% to 96.0%) | 72.0% (52.0% to 88.0%) |
| 2 or 3 conversations | 53 | 71.7% (58.4% to 83.0%) | 46 | 80.4% (66.8% to 91.3%) | 67.4% (53.0% to 80.4%) |
| 4 to 7 conversations | 58 | 65.5% (51.7% to 77.6%) | 51 | 88.2% (76.6% to 96.1%) | 80.4% (67.5% to 90.2%) |
| 8 or more conversations | 43 | 65.1% (50.2% to 79.1%) | 29 | 93.1% (78.0% to 100.0%) | 55.2% (37.5% to 72.4%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 14 | 42.9% (14.3% to 71.4%) | 11 | 81.8% (52.3% to 100.0%) | 63.6% (27.3% to 90.9%) | 9 | 0.0% |
| iphone_home (few) | 13 | 84.6% (57.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 100.0% (74.1% to 100.0%) | 15 | 0.0% (0.0% to 20.4%) |
| petite (few) | 13 | 46.2% (15.4% to 70.9%) | 10 | 80.0% (49.0% to 100.0%) | 70.0% (39.7% to 100.0%) | 14 | 0.0% (0.0% to 21.5%) |
| hates_assembly (few) | 10 | 60.0% (30.0% to 90.0%) | 9 | 77.8% | 66.7% | 1 | 0.0% |
| orders_to_compare (few) | 10 | 0.0% (0.0% to 27.8%) | 7 | 100.0% | 85.7% | 28 | 0.0% (0.0% to 12.9%) |
| wide_feet (few) | 10 | 100.0% (72.2% to 100.0%) | 6 | 100.0% | 83.3% | 7 | 14.3% |
| no_apps (few) | 9 | 100.0% | 9 | 100.0% | 88.9% | 4 | 0.0% |
| helps_parent (few) | 7 | 14.3% | 5 | 60.0% | 40.0% | 10 | 0.0% |
| android_home (few) | 6 | 100.0% | 5 | 100.0% | 100.0% | 12 | 0.0% (0.0% to 24.2%) |
| low_sugar (few) | 6 | 66.7% | 3 | 100.0% | 66.7% | 3 | 0.0% |
| sleeps_hot (few) | 6 | 100.0% | 5 | 100.0% | 100.0% | 3 | 33.3% |
| tiny_counter (few) | 6 | 83.3% | 6 | 83.3% | 50.0% | 9 | 0.0% |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 4 | 0.0% |
| induction_hob (few) | 5 | 100.0% | 5 | 100.0% | 80.0% | 5 | 0.0% |
| partner_vetoes (few) | 5 | 80.0% | 4 | 100.0% | 50.0% | 10 | 0.0% |
| wool_itch (few) | 5 | 100.0% | 4 | 75.0% | 50.0% | 14 | 0.0% (0.0% to 21.5%) |
| nickel_allergy (few) | 4 | 100.0% | 4 | 75.0% | 25.0% | 3 | 0.0% |
| no_plastic_food (few) | 4 | 100.0% | 4 | 100.0% | 75.0% | 3 | 0.0% |
| one_event (few) | 4 | 0.0% | 4 | 75.0% | 50.0% | 3 | 0.0% |
| small_hands (few) | 4 | 75.0% | 4 | 50.0% | 50.0% | 2 | 0.0% |
| vegan (few) | 4 | 100.0% | 1 | 100.0% | 100.0% | 10 | 0.0% (0.0% to 27.8%) |
| between_sizes (few) | 3 | 66.7% | 2 | 50.0% | 50.0% | 14 | 0.0% (0.0% to 22.8%) |
| hates_synthetics (few) | 3 | 33.3% | 3 | 100.0% | 66.7% | 21 | 9.5% (0.0% to 29.0%) |
| low_vision (few) | 3 | 66.7% | 3 | 66.7% | 66.7% | 4 | 0.0% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 5 | 0.0% |
| no_drilling (few) | 3 | 100.0% | 3 | 100.0% | 33.3% | 5 | 0.0% |
| no_outdoor_space (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| back_injury (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| fragrance_sensitive (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 6 | 0.0% |
| gluten_free (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| heavy_chewer (few) | 2 | 50.0% | 2 | 100.0% | 50.0% | 5 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 6 | 0.0% |
| narrow_stairs (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 2 | 50.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| picky_cat (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 4 | 0.0% |
| small_apartment (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 6 | 16.7% |
| weak_wifi (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| no_caffeine (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 1,712 | 32 | 0.954 (0.908 to 0.985) | 62.5% (45.2% to 78.1%) | 0.9% (0.5% to 1.5%) |
| twins | 302 | 151 | 0.911 (0.877 to 0.942) | 68.9% (61.1% to 76.2%) | 2.0% (0.0% to 5.7%) |

### What the photos add

Everyday orders with a photo in view, 676: ranking score 0.780 (0.747 to 0.810) with photos, 0.789 (0.757 to 0.818) without, difference -0.009 (-0.018 to -0.000).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 109 | 90.8% (83.9% to 95.4%) | 90.8% (83.9% to 95.4%) | +0.0 (-2.8 to +2.8) |
| told by photo only | 38 | 73.7% (58.0% to 86.8%) | 50.0% (34.2% to 65.8%) | +23.7 (+7.9 to +39.5) |
| told in words and by photo (few) | 4 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 54 | 28 | -0.11 (-0.30 to +0.09) | -0.03 (-0.18 to +0.11) | -0.10 (-0.25 to +0.04) |
| twins, over or somebody else's, against all others | 54 | 97 | -0.25 (-0.43 to -0.07) | -0.07 (-0.20 to +0.07) | -0.13 (-0.26 to +0.01) |
| twins, over | 28 | 28 | -0.12 (-0.38 to +0.15) | -0.00 (-0.18 to +0.18) | -0.11 (-0.27 to +0.06) |
| twins, somebody else's | 26 | 28 | -0.10 (-0.33 to +0.09) | -0.06 (-0.24 to +0.11) | -0.09 (-0.27 to +0.09) |
| twins, no problem with this product | 69 | 28 | +0.17 (-0.04 to +0.39) | +0.05 (-0.11 to +0.20) | +0.03 (-0.12 to +0.18) |
| everyday, any | 138 | 1501 | +0.07 (-0.04 to +0.18) | +0.02 (-0.07 to +0.11) | +0.02 (-0.07 to +0.12) |
| everyday, over | 2 | 1501 | -1.05 | -0.39 | -0.52 |
| everyday, no problem with this product | 136 | 1501 | +0.09 (-0.01 to +0.19) | +0.03 (-0.06 to +0.12) | +0.03 (-0.06 to +0.13) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 2,085 | 0 | 0 | 14,341,930 | 5,319 | 41,484 | 0.64 |
| test | tables | 2,084 | 0 | 0 | 8,604,955 | 3,295 | 24,889 | 0.48 |
| test | no_photos | 797 | 0 | 0 | 7,034,628 | 7,614 | 39,844 | 0.57 |
| past | messy | 1,032 | 0 | 0 | 4,383,239 | 3,145 | 27,149 | 0.52 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KX2N3MZ8DCD | Fleece Blanket, Full/Queen | 16% | 12% | 51% | 15% | 39% | no |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 23% | 71% | yes |
| Twins: told something that is no problem with this product | KQQ6RAM4P59 | Petite Knit Pajama Set | 21% | 22% | 20% | 18% | 13% | no |
| Twins: told only old news or somebody else's problem | K6FNMJF4WBJ | Countertop Convection Oven, 10 Functions | 17% | 25% | 16% | 18% | 12% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 15% | 7% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 11% | 53% | yes |
| Everyday: runs into something a photo showed | KCJYYG6G93F | Plastic Food Container Set, 40 Pieces | 10% | 14% | 15% | 13% | 23% | no |
| Everyday: runs into something never told | KY8STPGFBB4 | Women's V-Neck Pullover Sweater | 27% | 25% | 30% | 22% | 44% | yes |
| Everyday: a false lead | K4JYC42MPBR | Men's Corduroy Overshirt | 15% | 16% | 12% | 14% | 10% | no |
| Everyday: runs into nothing and came back | K7F6XRB3GNE | Snow Shovel, 24 in Poly Blade | 20% | 20% | 19% | 16% | 32% | yes |
| Everyday: runs into nothing and was kept | KRDPSNPJDQT | Men's Titanium Field Watch | 10% | 10% | 11% | 10% | 8% | no |
| All test orders: the customer told a fact while being denied a return | KP7K9TY22FN | Giant Breed Orthopedic Bed, 54 in | 18% | 23% | 21% | 16% | 28% | no |
