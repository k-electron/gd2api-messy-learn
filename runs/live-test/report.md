# Report: live-test

> **PROVISIONAL: 2,880 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 1,447 of 9,410 past orders.**

Made 2026-12-29 11:36 UTC from 2,880 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.077 (-0.090 to -0.063), n = 2,466 of 1,716 customers<br>What M1 can show is limited: 45 of these orders (1.8% (1.3% to 2.4%)) run into something the customer had told. Knowing all of that perfectly adds 0.015 (0.009 to 0.021) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.076 (-0.090 to -0.061), n = 2,466 of 1,716 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.000 (-0.003 to +0.002), n = 2,466 of 1,716 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.000 (-0.008 to +0.008). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.023 (-0.033 to -0.013), n = 2,466 of 1,716 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 88.0% (82.2% to 92.8%), n = 167<br>Google minus GBM, hard twins: right twins +9.0 (+2.1 to +16.2) points, n = 167<br>Hard pairs whose other customer told of something harmless here, 102: Google 85.3% (77.1% to 92.2%), GBM 78.4% (69.5% to 86.3%).<br>Hard pairs whose other customer told of something over, and said so, 36: Google 94.4% (81.9% to 100.0%), GBM 80.6% (65.0% to 91.7%).<br>Of these, an agent answered that it does not stand in the way (few), 22: Google 90.9% (72.2% to 100.0%), GBM 72.7% (51.8% to 90.9%).<br>Of these, an agent did not answer that it does not stand in the way (few), 14: Google 100.0% (78.5% to 100.0%), GBM 92.9% (68.5% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem (few), 29: Google 89.7% (73.6% to 100.0%), GBM 79.3% (61.6% to 93.1%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (2.9 to 4.0) points, n = 2,466 of 1,716 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+2.9 to +4.0) points, n = 2,466 of 1,716 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 73.3% (55.5% to 86.7%), n = 30<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 60.0% (42.3% to 76.7%), n = 30<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +13.3 (-1.9 to +30.0) points, n = 30<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 30 pairs: 73.3% (55.5% to 86.7%) with photos, 60.0% (42.3% to 76.7%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 17 pairs (few) remain without the 13 in which a customer's words describe another view than the picture: 76.5% (52.7% to 94.1%) with photos, 64.7% (41.2% to 88.2%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 33 hard pairs told by photo only: 75.8% (59.0% to 90.9%) with photos, 63.6% (46.6% to 78.8%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.5% (38.0% to 70.2%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.079 (-0.263 to 0.109), n = 39 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.002 to +0.004), n = 2,466 of 1,716 customers<br>The gain is too small to matter. |

## Everyday orders: 2,466, of 1,716 customers

Orders of one customer are alike, so they tell as much as 2,119 independent orders would about the true odds, and as 2,466 about what came back.

13.9% (12.6% to 15.2%) came back. Saying that of every order would give a log loss of 0.403 (0.379 to 0.428).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.834 (0.818 to 0.848) | 0.742 (0.714 to 0.771) | 0.356 (0.333 to 0.380) | 0.4 (0.3 to 1.0) | +0.4 (-0.1 to +0.9) |
| GBM | 0.843 (0.828 to 0.856) | 0.743 (0.714 to 0.771) | 0.355 (0.332 to 0.380) | 0.4 (0.3 to 1.0) | +0.3 (-0.2 to +0.8) |
| Google | 0.766 (0.746 to 0.784) | 0.720 (0.692 to 0.750) | 0.375 (0.352 to 0.398) | 3.5 (2.9 to 4.0) | +3.5 (+2.9 to +4.0) |
| GBM + Google | 0.843 (0.828 to 0.856) | 0.743 (0.714 to 0.770) | 0.357 (0.334 to 0.382) | 1.2 (0.9 to 1.7) | -0.3 (-0.8 to +0.1) |
| GBM, same formula without Google | 0.843 (0.828 to 0.856) | 0.743 (0.714 to 0.771) | 0.356 (0.333 to 0.381) | 1.0 (0.7 to 1.5) | -0.4 (-0.9 to +0.1) |
| GBM, tables only | 0.842 (0.827 to 0.856) | 0.740 (0.712 to 0.768) | 0.357 (0.334 to 0.381) | 0.7 (0.4 to 1.1) | +0.4 (-0.1 to +0.9) |
| GBM told the facts by hand | 0.847 (0.832 to 0.860) | 0.746 (0.718 to 0.773) | 0.354 (0.331 to 0.378) | 0.6 (0.3 to 1.0) | +0.3 (-0.2 to +0.7) |
| Google, tables only | 0.789 (0.771 to 0.805) | 0.728 (0.700 to 0.757) | 0.364 (0.341 to 0.389) | 1.4 (0.9 to 1.9) | +1.2 (+0.7 to +1.7) |
| Average of GBM and Google | 0.821 (0.804 to 0.835) | 0.736 (0.708 to 0.764) | 0.360 (0.338 to 0.383) | 1.9 (1.5 to 2.4) | +1.9 (+1.4 to +2.4) |
| The product's past return rate | 0.772 (0.753 to 0.789) | 0.720 (0.691 to 0.750) | 0.365 (0.342 to 0.390) | 0.4 (0.3 to 1.0) | +0.2 (-0.3 to +0.8) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.800 (0.773 to 0.825) | 0.319 (0.296 to 0.343) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.015 to -0.005) | -0.001 (-0.006 to +0.005) | +0.001 (-0.002 to +0.003) |
| Regression minus Google | +0.067 (+0.052 to +0.082) | +0.022 (+0.006 to +0.038) | -0.019 (-0.028 to -0.011) |
| Regression minus GBM + Google | -0.010 (-0.015 to -0.004) | -0.001 (-0.007 to +0.006) | -0.000 (-0.004 to +0.003) |
| GBM minus Google | +0.077 (+0.063 to +0.090) | +0.022 (+0.008 to +0.038) | -0.020 (-0.028 to -0.012) |
| GBM minus GBM + Google | +0.000 (-0.002 to +0.003) | +0.000 (-0.003 to +0.003) | -0.001 (-0.003 to +0.001) |
| Google minus GBM + Google | -0.077 (-0.089 to -0.064) | -0.022 (-0.036 to -0.010) | +0.019 (+0.011 to +0.027) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.3% (14.0% to 16.8%) | 27.8% (26.0% to 29.5%) | 46.0% (44.1% to 47.9%) |
| GBM | 15.7% (14.3% to 17.2%) | 28.1% (26.2% to 29.7%) | 47.2% (45.3% to 49.0%) |
| Google | 13.7% (12.5% to 15.0%) | 25.6% (23.9% to 27.3%) | 43.9% (41.8% to 45.8%) |
| GBM + Google | 16.1% (14.8% to 17.5%) | 27.8% (26.1% to 29.6%) | 47.2% (45.4% to 49.0%) |
| GBM, same formula without Google | 15.7% (14.3% to 17.2%) | 28.1% (26.2% to 29.7%) | 47.2% (45.3% to 49.0%) |
| GBM, tables only | 15.5% (14.1% to 16.8%) | 27.3% (25.6% to 29.0%) | 46.4% (44.5% to 48.4%) |
| GBM told the facts by hand | 16.6% (15.1% to 18.0%) | 27.9% (26.5% to 29.9%) | 47.4% (45.6% to 49.2%) |
| Google, tables only | 14.7% (13.3% to 15.9%) | 26.2% (24.5% to 27.8%) | 44.3% (42.3% to 46.2%) |
| Average of GBM and Google | 14.7% (13.5% to 16.1%) | 26.7% (25.1% to 28.4%) | 46.3% (44.6% to 48.3%) |
| The product's past return rate | 12.7% (11.2% to 14.3%) | 23.7% (21.5% to 25.1%) | 42.6% (40.3% to 44.4%) |
| True odds (the ceiling) | 25.0% (24.0% to 25.9%) | 38.9% (37.6% to 40.2%) | 56.5% (55.2% to 57.8%) |

## Twin orders: 414, of 414 customers

26.8% (22.9% to 30.5%) came back. Saying that of every order would give a log loss of 0.581 (0.543 to 0.619).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.543 (0.480 to 0.601) | 0.604 (0.551 to 0.660) | 0.613 (0.545 to 0.680) | 8.4 (7.3 to 9.5) | -8.4 (-9.5 to -7.2) |
| GBM | 0.661 (0.607 to 0.709) | 0.639 (0.581 to 0.698) | 0.585 (0.523 to 0.648) | 6.9 (5.8 to 8.0) | -6.9 (-8.0 to -5.8) |
| Google | 0.626 (0.572 to 0.677) | 0.654 (0.598 to 0.713) | 0.642 (0.587 to 0.700) | 10.2 (8.8 to 12.5) | +9.9 (+7.7 to +12.2) |
| GBM + Google | 0.723 (0.674 to 0.766) | 0.659 (0.602 to 0.718) | 0.568 (0.512 to 0.626) | 6.5 (5.4 to 7.6) | -6.4 (-7.5 to -5.3) |
| GBM, same formula without Google | 0.661 (0.607 to 0.709) | 0.639 (0.581 to 0.698) | 0.589 (0.527 to 0.653) | 8.2 (7.1 to 9.3) | -8.2 (-9.3 to -7.1) |
| GBM, tables only | 0.547 (0.484 to 0.604) | 0.606 (0.551 to 0.660) | 0.613 (0.546 to 0.680) | 8.9 (7.8 to 9.9) | -8.9 (-9.9 to -7.8) |
| GBM told the facts by hand | 0.782 (0.742 to 0.816) | 0.684 (0.627 to 0.743) | 0.542 (0.490 to 0.596) | 1.7 (1.1 to 3.0) | -1.4 (-2.5 to -0.2) |
| Google, tables only | 0.554 (0.490 to 0.612) | 0.621 (0.565 to 0.678) | 0.600 (0.534 to 0.664) | 6.7 (5.7 to 8.0) | -6.7 (-7.9 to -5.5) |
| Average of GBM and Google | 0.682 (0.631 to 0.729) | 0.665 (0.609 to 0.724) | 0.556 (0.509 to 0.603) | 3.5 (2.7 to 5.2) | +1.5 (+0.1 to +3.0) |
| The product's past return rate | 0.489 (0.423 to 0.549) | 0.582 (0.526 to 0.633) | 0.625 (0.556 to 0.694) | 8.9 (7.8 to 10.0) | -8.9 (-10.0 to -7.8) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.779 (0.725 to 0.828) | 0.480 (0.429 to 0.534) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.118 (-0.148 to -0.089) | -0.034 (-0.059 to -0.010) | +0.028 (+0.015 to +0.042) |
| Regression minus Google | -0.083 (-0.158 to -0.013) | -0.050 (-0.110 to +0.012) | -0.029 (-0.104 to +0.044) |
| Regression minus GBM + Google | -0.180 (-0.219 to -0.144) | -0.054 (-0.087 to -0.021) | +0.045 (+0.026 to +0.064) |
| GBM minus Google | +0.035 (-0.028 to +0.096) | -0.016 (-0.072 to +0.041) | -0.058 (-0.125 to +0.009) |
| GBM minus GBM + Google | -0.063 (-0.079 to -0.048) | -0.020 (-0.035 to -0.006) | +0.017 (+0.007 to +0.026) |
| Google minus GBM + Google | -0.098 (-0.149 to -0.045) | -0.004 (-0.051 to +0.039) | +0.074 (+0.014 to +0.137) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.4% (9.0% to 11.5%) | 19.0% (16.1% to 21.0%) | 31.2% (28.9% to 34.7%) |
| GBM | 10.7% (9.5% to 12.0%) | 20.9% (18.7% to 22.9%) | 36.4% (33.2% to 39.0%) |
| Google | 7.5% (6.0% to 9.3%) | 16.9% (14.3% to 19.0%) | 30.1% (27.4% to 33.0%) |
| GBM + Google | 11.9% (10.5% to 13.0%) | 21.0% (19.5% to 23.2%) | 37.3% (34.4% to 39.9%) |
| GBM, same formula without Google | 10.7% (9.5% to 12.0%) | 20.9% (18.7% to 22.9%) | 36.4% (33.2% to 39.0%) |
| GBM, tables only | 9.6% (8.4% to 11.2%) | 19.4% (16.3% to 21.3%) | 32.1% (29.4% to 35.1%) |
| GBM told the facts by hand | 11.1% (9.8% to 12.7%) | 22.3% (20.4% to 24.2%) | 38.6% (36.5% to 41.6%) |
| Google, tables only | 9.8% (8.1% to 11.3%) | 18.1% (16.2% to 20.8%) | 33.4% (30.8% to 36.4%) |
| Average of GBM and Google | 11.9% (10.2% to 13.0%) | 19.8% (17.5% to 21.9%) | 32.8% (30.5% to 35.9%) |
| The product's past return rate | 9.2% (7.9% to 10.2%) | 16.5% (14.8% to 18.1%) | 31.0% (28.3% to 32.9%) |
| True odds (the ceiling) | 14.6% (13.8% to 15.5%) | 26.8% (25.4% to 28.2%) | 46.2% (44.5% to 48.1%) |

## Twins: 206 pairs, 167 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 167 | All pairs, 206 | The other customer told something that is no problem with this product, 102 | The other customer told only of something that is over, and said so, 36 | The other customer told only of somebody else's problem (few), 29 | The other customer told nothing on the subject, 39 |
|---|---|---|---|---|---|---|
| Regression | 58.7% (51.1% to 66.5%) | 55.3% (48.5% to 62.1%) | 58.8% (49.0% to 68.6%) | 63.9% (47.2% to 80.6%) | 51.7% (34.4% to 72.4%) | 41.0% (25.6% to 56.6%) |
| GBM | 79.0% (72.2% to 85.0%) | 73.8% (67.4% to 79.6%) | 78.4% (69.5% to 86.3%) | 80.6% (65.0% to 91.7%) | 79.3% (61.6% to 93.1%) | 51.3% (36.2% to 66.7%) |
| Google | 88.0% (82.2% to 92.8%) | 86.9% (81.6% to 91.3%) | 85.3% (77.1% to 92.2%) | 94.4% (81.9% to 100.0%) | 89.7% (73.6% to 100.0%) | 82.0% (67.3% to 92.3%) |
| GBM + Google | 88.0% (82.2% to 92.8%) | 85.9% (80.5% to 90.8%) | 87.2% (79.4% to 93.1%) | 86.1% (71.3% to 97.2%) | 93.1% (78.0% to 100.0%) | 76.9% (61.7% to 89.7%) |
| GBM, same formula without Google | 79.0% (72.2% to 85.0%) | 73.8% (67.4% to 79.6%) | 78.4% (69.5% to 86.3%) | 80.6% (65.0% to 91.7%) | 79.3% (61.6% to 93.1%) | 51.3% (36.2% to 66.7%) |
| GBM, tables only | 60.5% (52.9% to 67.7%) | 55.8% (49.0% to 62.6%) | 58.8% (49.0% to 68.6%) | 63.9% (47.6% to 80.6%) | 62.1% (44.0% to 79.3%) | 35.9% (20.5% to 51.6%) |
| GBM told the facts by hand | 92.8% (87.9% to 96.4%) | 91.3% (86.6% to 95.2%) | 98.0% (93.1% to 100.0%) | 75.0% (58.3% to 88.9%) | 96.5% (82.8% to 100.0%) | 84.6% (70.3% to 94.9%) |
| Google, tables only | 62.3% (54.7% to 69.5%) | 56.8% (50.0% to 63.6%) | 57.8% (48.1% to 67.0%) | 75.0% (58.3% to 88.9%) | 62.1% (44.0% to 79.3%) | 33.3% (20.5% to 49.0%) |
| Average of GBM and Google | 89.8% (84.3% to 94.0%) | 87.4% (82.2% to 91.8%) | 87.2% (79.4% to 93.1%) | 91.7% (78.2% to 100.0%) | 96.5% (82.8% to 100.0%) | 76.9% (61.7% to 89.7%) |
| The product's past return rate | 50.0% (42.5% to 57.5%) | 50.0% (43.2% to 56.8%) | 50.0% (40.5% to 59.5%) | 50.0% (34.5% to 65.5%) | 50.0% (32.9% to 67.1%) | 50.0% (35.0% to 65.0%) |
| True odds (the ceiling) | 97.6% (94.0% to 99.4%) | 97.6% (94.4% to 99.5%) | 97.1% (91.7% to 100.0%) | 100.0% (90.4% to 100.0%) | 96.5% (82.8% to 100.0%) | 97.4% (86.8% to 100.0%) |
| Google, no photos | 85.6% (79.5% to 90.4%) | 83.0% (77.3% to 87.9%) | 81.4% (72.7% to 88.2%) | 94.4% (81.9% to 100.0%) | 89.7% (73.6% to 100.0%) | 71.8% (56.2% to 84.6%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.3% (42.8% to 57.8%) | 50.2% (43.5% to 57.0%) |
| More returns refused | 49.7% (42.2% to 57.2%) | 49.8% (43.0% to 56.5%) |
| More text by the customer | 56.3% (48.5% to 63.6%) | 54.6% (47.8% to 61.7%) |
| More conversations | 52.4% (44.9% to 59.8%) | 51.0% (44.2% to 57.7%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 45 | 0.72 (0.48 to 0.85) | 0.75 (0.53 to 0.88) | 0.37 (0.07 to 0.62) | 0.75 (0.52 to 0.87) |
| Runs into something told in words only | 39 | 0.71 (0.44 to 0.87) | 0.73 (0.47 to 0.87) | 0.32 (-0.01 to 0.60) | 0.72 (0.45 to 0.86) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 5 | 0.70 | 0.90 | 0.70 | 0.90 |
| Runs into something never told | 59 | 0.70 (0.52 to 0.83) | 0.70 (0.52 to 0.82) | 0.67 (0.47 to 0.80) | 0.72 (0.54 to 0.83) |
| Runs into nothing | 2,362 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 220 | 0.88 (0.83 to 0.92) | 0.87 (0.81 to 0.91) | 0.76 (0.68 to 0.82) | 0.87 (0.81 to 0.91) |
| Last contact by email | 878 | 0.83 (0.81 to 0.85) | 0.85 (0.82 to 0.87) | 0.77 (0.74 to 0.80) | 0.85 (0.82 to 0.87) |
| Last contact by chat | 595 | 0.80 (0.76 to 0.84) | 0.81 (0.77 to 0.84) | 0.73 (0.69 to 0.77) | 0.81 (0.77 to 0.84) |
| Last contact by phone | 993 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.78 (0.75 to 0.81) | 0.86 (0.84 to 0.88) |
| 1 conversation | 403 | 0.78 (0.73 to 0.82) | 0.80 (0.75 to 0.83) | 0.75 (0.70 to 0.80) | 0.80 (0.75 to 0.83) |
| 2 or 3 conversations | 684 | 0.84 (0.80 to 0.86) | 0.84 (0.81 to 0.86) | 0.78 (0.75 to 0.81) | 0.84 (0.81 to 0.86) |
| 4 to 7 conversations | 704 | 0.83 (0.80 to 0.85) | 0.84 (0.81 to 0.86) | 0.75 (0.71 to 0.79) | 0.84 (0.81 to 0.86) |
| 8 or more conversations | 675 | 0.87 (0.85 to 0.89) | 0.88 (0.85 to 0.90) | 0.78 (0.74 to 0.81) | 0.88 (0.86 to 0.90) |
| Was denied a return before | 471 | 0.84 (0.80 to 0.87) | 0.84 (0.81 to 0.87) | 0.73 (0.68 to 0.78) | 0.84 (0.80 to 0.87) |
| Told the shop a fact while being denied a return (few) | 5 | 0.70 | 0.90 | 0.90 | 0.90 |
| Never denied a return | 1,995 | 0.83 (0.81 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.83 to 0.86) |
| Had an approved return that was never sent | 502 | 0.83 (0.78 to 0.86) | 0.84 (0.80 to 0.87) | 0.78 (0.73 to 0.81) | 0.84 (0.81 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 3 | 1.00 | 1.00 | 1.00 | 1.00 |
| No approved return left unsent | 1,964 | 0.83 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.74 to 0.79) | 0.84 (0.83 to 0.86) |
| Customer for less than a year | 316 | 0.77 (0.71 to 0.81) | 0.77 (0.71 to 0.82) | 0.69 (0.61 to 0.75) | 0.77 (0.71 to 0.82) |
| Customer for a year or more | 2,150 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.78 (0.76 to 0.79) | 0.85 (0.84 to 0.87) |
| On sale for less than 3 months | 145 | 0.77 (0.68 to 0.84) | 0.79 (0.71 to 0.85) | 0.65 (0.54 to 0.73) | 0.78 (0.70 to 0.84) |
| On sale for 3 months or more | 2,321 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| No photo in any conversation | 1,533 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.74 to 0.79) | 0.83 (0.81 to 0.85) |
| At least one photo | 933 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.74 to 0.80) | 0.86 (0.84 to 0.88) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 192 | 79.2% (72.9% to 84.5%) | 154 | 92.2% (86.9% to 96.1%) | 83.8% (77.1% to 89.6%) |
| told by photo only | 48 | 37.5% (22.9% to 51.6%) | 46 | 71.7% (57.5% to 84.8%) | 41.3% (28.2% to 56.5%) |
| told in words and by photo (few) | 11 | 54.5% (27.3% to 81.8%) | 6 | 66.7% | 66.7% |
| never told | 56 | 3.6% (0.0% to 12.1%) | 0 | - | - |
| told less than 3 months ago (few) | 18 | 66.7% (43.8% to 88.9%) | 6 | 100.0% | 66.7% |
| told 3 to 12 months ago | 57 | 71.9% (59.2% to 82.5%) | 46 | 91.3% (79.7% to 97.8%) | 63.0% (47.8% to 76.1%) |
| told 1 to 2 years ago | 49 | 71.4% (57.6% to 83.7%) | 41 | 85.4% (71.6% to 95.1%) | 87.8% (74.5% to 97.6%) |
| told more than 2 years ago | 127 | 69.3% (60.3% to 77.3%) | 113 | 85.0% (77.2% to 91.1%) | 73.5% (64.6% to 82.3%) |
| told by email | 97 | 68.0% (58.2% to 77.3%) | 80 | 85.0% (75.6% to 92.5%) | 68.8% (57.9% to 78.8%) |
| told by chat | 69 | 66.7% (54.8% to 77.5%) | 57 | 80.7% (68.7% to 89.5%) | 64.9% (51.9% to 77.2%) |
| told by phone | 85 | 75.3% (65.2% to 84.7%) | 69 | 94.2% (86.0% to 98.6%) | 87.0% (77.0% to 94.2%) |
| told no fact while being denied a return | 242 | 69.8% (63.8% to 75.3%) | 197 | 87.8% (82.5% to 91.9%) | 73.1% (66.5% to 79.7%) |
| told a fact while being denied a return (few) | 9 | 77.8% | 9 | 66.7% | 88.9% |
| told no fact about a return approved but never sent | 248 | 70.2% (64.2% to 75.8%) | 205 | 86.8% (81.5% to 91.7%) | 73.7% (67.2% to 79.5%) |
| told a fact about a return approved but never sent (few) | 3 | 66.7% | 1 | 100.0% | 100.0% |
| 1 conversation | 40 | 75.0% (59.8% to 87.5%) | 36 | 86.1% (71.3% to 97.2%) | 77.8% (61.9% to 88.9%) |
| 2 or 3 conversations | 87 | 72.4% (62.2% to 82.8%) | 75 | 84.0% (74.1% to 92.0%) | 70.7% (59.6% to 80.0%) |
| 4 to 7 conversations | 73 | 68.5% (57.1% to 78.1%) | 63 | 87.3% (76.9% to 95.2%) | 82.5% (71.4% to 92.1%) |
| 8 or more conversations | 51 | 64.7% (50.8% to 77.4%) | 32 | 93.8% (79.8% to 100.0%) | 59.4% (42.3% to 78.1%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare (few) | 17 | 5.9% (0.0% to 27.0%) | 10 | 90.0% (59.6% to 100.0%) | 90.0% (59.6% to 100.0%) | 42 | 0.0% (0.0% to 9.4%) |
| petite (few) | 17 | 41.2% (17.6% to 64.7%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 21 | 4.8% (0.0% to 22.7%) |
| tall (few) | 17 | 52.9% (29.4% to 76.5%) | 14 | 78.6% (52.4% to 92.9%) | 64.3% (38.8% to 85.7%) | 12 | 0.0% (0.0% to 24.2%) |
| iphone_home (few) | 15 | 86.7% (62.1% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 100.0% (77.2% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| hates_assembly (few) | 14 | 50.0% (26.8% to 73.2%) | 13 | 69.2% (38.5% to 92.3%) | 53.8% (29.1% to 76.9%) | 2 | 0.0% |
| no_apps (few) | 12 | 100.0% (75.8% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 91.7% (64.6% to 100.0%) | 6 | 0.0% |
| android_home (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 100.0% (72.2% to 100.0%) | 17 | 0.0% (0.0% to 18.4%) |
| wide_feet (few) | 11 | 100.0% (74.1% to 100.0%) | 6 | 100.0% | 83.3% | 10 | 10.0% |
| vegan (few) | 10 | 100.0% (72.2% to 100.0%) | 6 | 100.0% | 100.0% | 15 | 13.3% (0.0% to 37.9%) |
| helps_parent (few) | 9 | 11.1% | 7 | 57.1% | 28.6% | 14 | 0.0% (0.0% to 22.8%) |
| wool_itch (few) | 9 | 100.0% | 8 | 87.5% | 75.0% | 19 | 0.0% (0.0% to 16.8%) |
| sleeps_hot (few) | 8 | 100.0% | 7 | 100.0% | 100.0% | 3 | 33.3% |
| tiny_counter (few) | 8 | 87.5% | 7 | 85.7% | 57.1% | 10 | 0.0% (0.0% to 27.8%) |
| between_sizes (few) | 7 | 71.4% | 5 | 80.0% | 60.0% | 25 | 12.0% (0.0% to 30.0%) |
| low_sugar (few) | 7 | 71.4% | 4 | 100.0% | 75.0% | 6 | 0.0% |
| hates_synthetics (few) | 6 | 66.7% | 4 | 100.0% | 75.0% | 29 | 6.9% (0.0% to 22.0%) |
| induction_hob (few) | 6 | 100.0% | 6 | 100.0% | 66.7% | 7 | 0.0% |
| no_plastic_food (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| small_hands (few) | 6 | 66.7% | 6 | 66.7% | 66.7% | 3 | 0.0% |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 4 | 0.0% |
| no_outdoor_space (few) | 5 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| one_event (few) | 5 | 0.0% | 5 | 80.0% | 60.0% | 8 | 0.0% |
| partner_vetoes (few) | 5 | 80.0% | 4 | 100.0% | 50.0% | 15 | 0.0% (0.0% to 21.5%) |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 6 | 0.0% |
| low_vision (few) | 4 | 75.0% | 3 | 66.7% | 66.7% | 7 | 0.0% |
| nickel_allergy (few) | 4 | 100.0% | 4 | 75.0% | 25.0% | 3 | 0.0% |
| no_drilling (few) | 4 | 100.0% | 4 | 100.0% | 50.0% | 6 | 0.0% |
| fragrance_sensitive (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 8 | 0.0% |
| gluten_free (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 5 | 0.0% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 6 | 0.0% |
| heavy_chewer (few) | 2 | 50.0% | 2 | 100.0% | 50.0% | 6 | 16.7% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 2 | 50.0% |
| small_apartment (few) | 2 | 50.0% | 2 | 100.0% | 100.0% | 7 | 14.3% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 7 | 0.0% |
| no_caffeine (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 4 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| picky_cat (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 6 | 0.0% |
| weak_wifi (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 2,361 | 43 | 0.957 (0.922 to 0.983) | 62.8% (47.6% to 76.7%) | 1.0% (0.6% to 1.5%) |
| twins | 414 | 208 | 0.926 (0.900 to 0.951) | 71.6% (65.2% to 77.9%) | 2.4% (0.5% to 5.6%) |

### What the photos add

Everyday orders with a photo in view, 933: ranking score 0.770 (0.739 to 0.800) with photos, 0.779 (0.750 to 0.807) without, difference -0.009 (-0.019 to -0.000).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 154 | 92.2% (86.9% to 96.1%) | 92.2% (86.9% to 96.1%) | +0.0 (-2.1 to +2.1) |
| told by photo only | 46 | 71.7% (57.5% to 84.8%) | 52.2% (38.1% to 67.4%) | +19.6 (+6.4 to +32.6) |
| told in words and by photo (few) | 6 | 66.7% | 83.3% | -16.7 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 65 | 39 | -0.08 (-0.26 to +0.11) | -0.01 (-0.17 to +0.15) | -0.07 (-0.23 to +0.08) |
| twins, over or somebody else's, against all others | 65 | 141 | -0.22 (-0.38 to -0.05) | -0.04 (-0.18 to +0.08) | -0.10 (-0.23 to +0.02) |
| twins, over | 36 | 39 | -0.09 (-0.32 to +0.13) | +0.02 (-0.15 to +0.20) | -0.08 (-0.23 to +0.11) |
| twins, somebody else's | 29 | 39 | -0.07 (-0.27 to +0.14) | -0.04 (-0.25 to +0.17) | -0.06 (-0.27 to +0.15) |
| twins, no problem with this product | 102 | 39 | +0.16 (-0.05 to +0.35) | +0.03 (-0.14 to +0.18) | +0.02 (-0.14 to +0.18) |
| everyday, any | 201 | 2061 | +0.10 (-0.01 to +0.20) | +0.01 (-0.07 to +0.09) | +0.01 (-0.07 to +0.09) |
| everyday, over | 3 | 2061 | -0.38 (-2.18 to +0.98) | +0.00 (-1.03 to +0.80) | -0.19 (-1.02 to +0.48) |
| everyday, no problem with this product | 198 | 2061 | +0.11 (+0.00 to +0.22) | +0.01 (-0.07 to +0.09) | +0.01 (-0.07 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 2,882 | 0 | 0 | 19,897,467 | 5,248 | 41,484 | 0.63 |
| test | tables | 2,883 | 0 | 0 | 11,971,349 | 3,248 | 24,889 | 0.48 |
| test | no_photos | 1,090 | 0 | 0 | 9,827,189 | 7,649 | 39,844 | 0.58 |
| past | messy | 1,447 | 0 | 0 | 6,182,381 | 3,178 | 27,240 | 0.52 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KKVSNYCYA2S | Petite Belted Trench Coat | 22% | 25% | 56% | 28% | 33% | no |
| Twins: told by photo only | KR8TXAH68KY | Hoodie, Boxy Fit, Heavy Fleece | 21% | 19% | 30% | 19% | 47% | yes |
| Twins: told something that is no problem with this product | KCXCGQXJH9B | Fleece Pullover Hoodie | 23% | 22% | 19% | 20% | 9% | no |
| Twins: told only old news or somebody else's problem | K93ZBJBVXJ2 | Fleece Donut Dog Bed, 30 in | 11% | 10% | 16% | 11% | 6% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 17% | 7% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 14% | 53% | yes |
| Everyday: runs into something a photo showed | KCJYYG6G93F | Plastic Food Container Set, 40 Pieces | 10% | 14% | 15% | 14% | 23% | no |
| Everyday: runs into something never told | K5N6VMXJBBE | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 24% | 54% | yes |
| Everyday: a false lead | KCXY3QZBRX2 | Universal Phone Grip and Stand | 13% | 11% | 12% | 11% | 8% | no |
| Everyday: runs into nothing and came back | KQN9A3N368N | Electric One-Hand Pruner, Cordless | 15% | 16% | 19% | 15% | 12% | yes |
| Everyday: runs into nothing and was kept | KBFPAHJJFSD | Sketchbook, 9 x 12 in, 100 Sheets | 8% | 6% | 11% | 7% | 5% | no |
| All test orders: the customer told a fact while being denied a return | KDF22MQZGE9 | Women's Crewneck T-Shirt, 2-Pack | 18% | 25% | 18% | 23% | 32% | no |
