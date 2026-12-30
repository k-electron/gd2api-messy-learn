# Report: live-test

> **PROVISIONAL: 5,619 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 2,874 of 9,410 past orders.**

Made 2026-12-30 08:20 UTC from 5,619 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.083 (-0.093 to -0.073), n = 4,777 of 2,612 customers<br>What M1 can show is limited: 90 of these orders (1.9% (1.5% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.009 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.092 to -0.071), n = 4,777 of 2,612 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.003 (-0.005 to -0.002), n = 4,777 of 2,612 customers<br>With doubt about the formula's weights: -0.003 (-0.017 to +0.011). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.033 to -0.018), n = 4,777 of 2,612 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.5% (82.5% to 90.0%), n = 341<br>Google minus GBM, hard twins: right twins +8.2 (+2.9 to +13.4) points, n = 341<br>Hard pairs whose other customer told of something harmless here, 222: Google 83.8% (78.4% to 88.3%), GBM 76.6% (70.6% to 82.0%).<br>Hard pairs whose other customer told of something over, and said so, 60: Google 96.7% (88.6% to 100.0%), GBM 80.0% (68.2% to 90.0%).<br>Of these, an agent answered that it does not stand in the way, 33: Google 93.9% (80.4% to 100.0%), GBM 72.7% (55.8% to 87.9%).<br>Of these, an agent did not answer that it does not stand in the way (few), 27: Google 100.0% (87.5% to 100.0%), GBM 88.9% (71.9% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 59: Google 86.4% (75.5% to 94.9%), GBM 83.0% (71.5% to 91.5%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (2.9 to 3.8) points, n = 4,777 of 2,612 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+2.9 to +3.8) points, n = 4,777 of 2,612 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.0% (64.8% to 88.0%), n = 50<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 68.0% (54.0% to 80.0%), n = 50<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +10.0 (-0.1 to +20.2) points, n = 50<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 50 pairs: 78.0% (64.8% to 88.0%) with photos, 68.0% (54.0% to 80.0%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 29 pairs (few) remain without the 21 in which a customer's words describe another view than the picture: 75.9% (57.9% to 89.7%) with photos, 65.5% (47.3% to 82.8%) without. The photos move Google from the wrong customer to the right one in 4 pairs and from the right one to the wrong one in 1.<br>All 56 hard pairs told by photo only: 80.4% (68.2% to 89.3%) with photos, 71.4% (58.5% to 82.1%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.4% (42.4% to 67.6%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.031 (-0.179 to 0.121), n = 80 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.001 to +0.004), n = 4,777 of 2,612 customers<br>The gain is too small to matter. |

## Everyday orders: 4,777, of 2,612 customers

Orders of one customer are alike, so they tell as much as 3,629 independent orders would about the true odds, and as 4,602 about what came back.

13.7% (12.8% to 14.7%) came back. Saying that of every order would give a log loss of 0.400 (0.382 to 0.418).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.825 (0.814 to 0.836) | 0.746 (0.725 to 0.765) | 0.352 (0.336 to 0.369) | 0.3 (0.2 to 0.7) | +0.3 (-0.0 to +0.7) |
| GBM | 0.835 (0.824 to 0.845) | 0.749 (0.729 to 0.768) | 0.351 (0.334 to 0.367) | 0.4 (0.3 to 0.8) | +0.2 (-0.1 to +0.5) |
| Google | 0.752 (0.737 to 0.766) | 0.722 (0.702 to 0.742) | 0.371 (0.355 to 0.387) | 3.4 (2.9 to 3.8) | +3.4 (+2.9 to +3.8) |
| GBM + Google | 0.831 (0.820 to 0.842) | 0.748 (0.729 to 0.767) | 0.351 (0.335 to 0.368) | 0.7 (0.5 to 1.1) | -0.6 (-0.9 to -0.2) |
| GBM, same formula without Google | 0.835 (0.824 to 0.845) | 0.749 (0.729 to 0.768) | 0.351 (0.335 to 0.368) | 0.9 (0.6 to 1.2) | -0.7 (-1.0 to -0.4) |
| GBM, tables only | 0.834 (0.822 to 0.845) | 0.746 (0.725 to 0.764) | 0.353 (0.336 to 0.369) | 0.4 (0.3 to 0.8) | +0.3 (-0.1 to +0.6) |
| GBM told the facts by hand | 0.836 (0.826 to 0.847) | 0.753 (0.733 to 0.772) | 0.348 (0.332 to 0.364) | 0.4 (0.3 to 0.8) | +0.2 (-0.1 to +0.5) |
| Google, tables only | 0.777 (0.764 to 0.791) | 0.726 (0.705 to 0.746) | 0.362 (0.345 to 0.380) | 1.3 (0.9 to 1.7) | +1.1 (+0.7 to +1.4) |
| Average of GBM and Google | 0.809 (0.796 to 0.821) | 0.740 (0.720 to 0.760) | 0.356 (0.340 to 0.371) | 1.8 (1.4 to 2.1) | +1.8 (+1.4 to +2.1) |
| The product's past return rate | 0.761 (0.746 to 0.775) | 0.722 (0.702 to 0.743) | 0.362 (0.345 to 0.379) | 0.4 (0.2 to 0.8) | +0.1 (-0.3 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.807 (0.788 to 0.826) | 0.314 (0.296 to 0.331) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.014 to -0.006) | -0.003 (-0.007 to +0.001) | +0.001 (-0.000 to +0.003) |
| Regression minus Google | +0.073 (+0.063 to +0.084) | +0.024 (+0.013 to +0.035) | -0.019 (-0.025 to -0.013) |
| Regression minus GBM + Google | -0.007 (-0.011 to -0.003) | -0.003 (-0.007 to +0.002) | +0.001 (-0.002 to +0.003) |
| GBM minus Google | +0.083 (+0.073 to +0.093) | +0.027 (+0.017 to +0.038) | -0.020 (-0.026 to -0.015) |
| GBM minus GBM + Google | +0.003 (+0.002 to +0.005) | +0.001 (-0.002 to +0.002) | -0.001 (-0.002 to +0.001) |
| Google minus GBM + Google | -0.079 (-0.091 to -0.069) | -0.026 (-0.038 to -0.015) | +0.020 (+0.013 to +0.026) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (14.7% to 16.6%) | 28.1% (26.8% to 29.3%) | 46.2% (44.8% to 47.6%) |
| GBM | 16.3% (15.2% to 17.3%) | 28.8% (27.5% to 30.0%) | 47.1% (45.8% to 48.5%) |
| Google | 14.1% (13.2% to 15.3%) | 26.1% (24.8% to 27.5%) | 43.3% (42.0% to 44.9%) |
| GBM + Google | 16.0% (14.8% to 17.0%) | 28.4% (27.1% to 29.8%) | 47.4% (46.1% to 48.8%) |
| GBM, same formula without Google | 16.3% (15.2% to 17.3%) | 28.8% (27.5% to 30.0%) | 47.1% (45.8% to 48.5%) |
| GBM, tables only | 16.1% (14.9% to 17.0%) | 28.2% (26.9% to 29.4%) | 46.7% (45.3% to 48.1%) |
| GBM told the facts by hand | 16.8% (15.7% to 17.8%) | 29.0% (27.8% to 30.3%) | 47.4% (46.1% to 48.9%) |
| Google, tables only | 15.4% (14.2% to 16.2%) | 26.3% (25.0% to 27.6%) | 44.2% (42.8% to 45.7%) |
| Average of GBM and Google | 16.1% (15.0% to 17.1%) | 27.2% (26.0% to 28.5%) | 45.9% (44.6% to 47.5%) |
| The product's past return rate | 13.3% (12.3% to 14.4%) | 23.7% (22.5% to 25.1%) | 42.8% (41.3% to 44.3%) |
| True odds (the ceiling) | 25.2% (24.5% to 25.8%) | 39.3% (38.3% to 40.2%) | 56.6% (55.6% to 57.6%) |

## Twin orders: 842, of 842 customers

27.1% (24.2% to 29.8%) came back. Saying that of every order would give a log loss of 0.584 (0.556 to 0.611).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.510 (0.462 to 0.553) | 0.619 (0.579 to 0.656) | 0.607 (0.556 to 0.657) | 8.7 (7.9 to 9.4) | -8.7 (-9.4 to -7.9) |
| GBM | 0.651 (0.612 to 0.685) | 0.660 (0.619 to 0.698) | 0.575 (0.529 to 0.620) | 7.1 (6.4 to 7.8) | -7.1 (-7.8 to -6.4) |
| Google | 0.614 (0.575 to 0.650) | 0.667 (0.627 to 0.704) | 0.620 (0.581 to 0.660) | 9.6 (8.4 to 11.1) | +9.1 (+7.5 to +10.6) |
| GBM + Google | 0.656 (0.617 to 0.689) | 0.661 (0.620 to 0.700) | 0.579 (0.532 to 0.627) | 8.0 (7.3 to 8.7) | -8.0 (-8.7 to -7.3) |
| GBM, same formula without Google | 0.651 (0.612 to 0.685) | 0.660 (0.619 to 0.698) | 0.582 (0.535 to 0.629) | 8.5 (7.7 to 9.2) | -8.5 (-9.2 to -7.7) |
| GBM, tables only | 0.514 (0.465 to 0.556) | 0.613 (0.571 to 0.650) | 0.612 (0.560 to 0.663) | 9.2 (8.4 to 9.9) | -9.2 (-9.9 to -8.4) |
| GBM told the facts by hand | 0.785 (0.758 to 0.809) | 0.713 (0.673 to 0.752) | 0.529 (0.493 to 0.568) | 1.9 (1.2 to 2.7) | -1.8 (-2.5 to -1.0) |
| Google, tables only | 0.508 (0.459 to 0.554) | 0.619 (0.577 to 0.657) | 0.605 (0.555 to 0.654) | 7.3 (6.5 to 8.3) | -6.6 (-7.5 to -5.8) |
| Average of GBM and Google | 0.671 (0.636 to 0.703) | 0.682 (0.643 to 0.721) | 0.546 (0.511 to 0.580) | 3.1 (2.4 to 4.2) | +1.0 (-0.0 to +2.0) |
| The product's past return rate | 0.465 (0.415 to 0.508) | 0.593 (0.552 to 0.629) | 0.618 (0.568 to 0.669) | 8.9 (8.1 to 9.7) | -8.9 (-9.7 to -8.1) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.788 (0.752 to 0.822) | 0.477 (0.441 to 0.515) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.141 (-0.165 to -0.120) | -0.041 (-0.059 to -0.022) | +0.032 (+0.022 to +0.041) |
| Regression minus Google | -0.104 (-0.155 to -0.053) | -0.047 (-0.091 to -0.005) | -0.013 (-0.064 to +0.037) |
| Regression minus GBM + Google | -0.146 (-0.172 to -0.122) | -0.042 (-0.063 to -0.021) | +0.028 (+0.018 to +0.037) |
| GBM minus Google | +0.037 (-0.004 to +0.080) | -0.006 (-0.044 to +0.033) | -0.045 (-0.090 to +0.001) |
| GBM minus GBM + Google | -0.004 (-0.013 to +0.003) | -0.001 (-0.008 to +0.006) | -0.004 (-0.008 to -0.000) |
| Google minus GBM + Google | -0.042 (-0.087 to +0.003) | +0.006 (-0.036 to +0.048) | +0.041 (-0.008 to +0.088) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.4% (8.2% to 10.5%) | 17.5% (15.8% to 19.3%) | 30.0% (27.9% to 31.8%) |
| GBM | 10.2% (9.2% to 11.3%) | 20.4% (18.8% to 21.8%) | 34.7% (32.5% to 36.4%) |
| Google | 7.8% (6.6% to 8.7%) | 16.5% (14.9% to 18.0%) | 30.5% (28.5% to 32.4%) |
| GBM + Google | 10.8% (9.8% to 11.8%) | 20.0% (18.5% to 21.3%) | 35.2% (33.3% to 37.0%) |
| GBM, same formula without Google | 10.2% (9.2% to 11.3%) | 20.4% (18.8% to 21.8%) | 34.7% (32.5% to 36.4%) |
| GBM, tables only | 9.4% (8.3% to 10.6%) | 17.4% (15.4% to 19.0%) | 29.6% (27.9% to 32.0%) |
| GBM told the facts by hand | 11.4% (10.4% to 12.5%) | 22.1% (20.8% to 23.4%) | 38.7% (37.2% to 40.5%) |
| Google, tables only | 8.1% (6.8% to 9.5%) | 16.8% (15.1% to 18.4%) | 31.6% (29.5% to 33.5%) |
| Average of GBM and Google | 11.4% (10.1% to 12.2%) | 19.4% (17.7% to 20.8%) | 33.3% (31.3% to 35.1%) |
| The product's past return rate | 8.7% (7.9% to 9.5%) | 16.3% (15.1% to 17.3%) | 30.2% (28.4% to 31.4%) |
| True odds (the ceiling) | 14.3% (13.8% to 14.9%) | 26.1% (25.2% to 27.0%) | 45.3% (44.1% to 46.6%) |

## Twins: 421 pairs, 341 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 341 | All pairs, 421 | The other customer told something that is no problem with this product, 222 | The other customer told only of something that is over, and said so, 60 | The other customer told only of somebody else's problem, 59 | The other customer told nothing on the subject, 80 |
|---|---|---|---|---|---|---|
| Regression | 52.2% (46.9% to 57.5%) | 49.4% (44.7% to 54.2%) | 52.2% (45.7% to 58.7%) | 55.0% (41.7% to 68.3%) | 49.1% (35.6% to 62.7%) | 37.5% (27.5% to 48.8%) |
| GBM | 78.3% (73.6% to 82.4%) | 72.7% (68.2% to 76.7%) | 76.6% (70.6% to 82.0%) | 80.0% (68.2% to 90.0%) | 83.0% (71.5% to 91.5%) | 48.8% (37.5% to 59.5%) |
| Google | 86.5% (82.5% to 90.0%) | 85.3% (81.6% to 88.6%) | 83.8% (78.4% to 88.3%) | 96.7% (88.6% to 100.0%) | 86.4% (75.5% to 94.9%) | 80.0% (70.0% to 88.8%) |
| GBM + Google | 78.3% (73.6% to 82.4%) | 74.1% (69.7% to 78.1%) | 78.8% (73.0% to 84.2%) | 75.0% (62.8% to 85.0%) | 79.7% (67.7% to 88.1%) | 56.2% (45.0% to 67.5%) |
| GBM, same formula without Google | 78.3% (73.6% to 82.4%) | 72.7% (68.2% to 76.7%) | 76.6% (70.6% to 82.0%) | 80.0% (68.2% to 90.0%) | 83.0% (71.5% to 91.5%) | 48.8% (37.5% to 59.5%) |
| GBM, tables only | 54.0% (48.6% to 59.2%) | 50.1% (45.4% to 54.9%) | 51.8% (45.2% to 58.3%) | 58.3% (45.7% to 71.7%) | 57.6% (44.1% to 69.5%) | 33.8% (23.8% to 44.6%) |
| GBM told the facts by hand | 94.4% (91.5% to 96.8%) | 93.6% (90.8% to 95.7%) | 98.7% (96.1% to 100.0%) | 75.0% (62.8% to 86.7%) | 98.3% (91.0% to 100.0%) | 90.0% (81.5% to 96.2%) |
| Google, tables only | 56.3% (51.0% to 61.6%) | 52.5% (47.7% to 57.2%) | 50.9% (44.4% to 57.4%) | 71.7% (58.3% to 83.3%) | 61.0% (48.3% to 72.9%) | 36.2% (26.2% to 47.5%) |
| Average of GBM and Google | 88.6% (84.8% to 91.8%) | 86.5% (82.9% to 89.5%) | 86.5% (81.4% to 91.0%) | 95.0% (86.3% to 100.0%) | 89.8% (79.5% to 96.6%) | 77.5% (67.2% to 86.2%) |
| The product's past return rate | 50.0% (44.7% to 55.3%) | 50.0% (45.2% to 54.8%) | 50.0% (43.5% to 56.5%) | 50.0% (37.7% to 62.3%) | 50.0% (37.6% to 62.4%) | 50.0% (39.3% to 60.7%) |
| True odds (the ceiling) | 97.4% (95.1% to 98.8%) | 97.6% (95.7% to 99.1%) | 98.2% (95.5% to 99.6%) | 98.3% (91.1% to 100.0%) | 93.2% (83.8% to 98.3%) | 98.8% (93.2% to 100.0%) |
| Google, no photos | 84.8% (80.5% to 88.6%) | 82.2% (78.2% to 85.8%) | 81.1% (75.4% to 85.7%) | 96.7% (88.6% to 100.0%) | 86.4% (75.5% to 94.9%) | 71.2% (60.5% to 80.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (44.9% to 55.4%) | 50.2% (45.5% to 55.0%) |
| More returns refused | 49.9% (44.6% to 55.1%) | 50.0% (45.2% to 54.8%) |
| More text by the customer | 52.3% (47.0% to 57.6%) | 51.2% (46.2% to 55.9%) |
| More conversations | 51.5% (46.2% to 56.7%) | 49.5% (44.8% to 54.3%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 90 | 0.72 (0.58 to 0.83) | 0.75 (0.62 to 0.86) | 0.47 (0.27 to 0.65) | 0.73 (0.57 to 0.83) |
| Runs into something told in words only | 76 | 0.74 (0.58 to 0.85) | 0.76 (0.63 to 0.87) | 0.42 (0.19 to 0.60) | 0.73 (0.58 to 0.84) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 13 | 0.58 (-0.02 to 0.93) | 0.64 (0.06 to 0.95) | 0.68 (0.08 to 0.95) | 0.62 (0.05 to 0.96) |
| Runs into something never told | 121 | 0.72 (0.61 to 0.82) | 0.74 (0.63 to 0.83) | 0.71 (0.59 to 0.79) | 0.73 (0.62 to 0.82) |
| Runs into nothing | 4,566 | 0.83 (0.82 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.73 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 395 | 0.86 (0.82 to 0.89) | 0.85 (0.82 to 0.89) | 0.73 (0.66 to 0.78) | 0.85 (0.81 to 0.88) |
| Last contact by email | 1,705 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| Last contact by chat | 1,171 | 0.80 (0.78 to 0.83) | 0.82 (0.79 to 0.84) | 0.74 (0.70 to 0.77) | 0.81 (0.79 to 0.84) |
| Last contact by phone | 1,901 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.73 to 0.78) | 0.84 (0.83 to 0.86) |
| 1 conversation | 820 | 0.78 (0.74 to 0.81) | 0.79 (0.76 to 0.82) | 0.74 (0.71 to 0.78) | 0.79 (0.75 to 0.81) |
| 2 or 3 conversations | 1,287 | 0.82 (0.80 to 0.84) | 0.82 (0.80 to 0.85) | 0.75 (0.72 to 0.78) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 1,356 | 0.82 (0.80 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.72 to 0.78) | 0.83 (0.81 to 0.85) |
| 8 or more conversations | 1,314 | 0.86 (0.84 to 0.88) | 0.87 (0.85 to 0.89) | 0.77 (0.74 to 0.80) | 0.87 (0.85 to 0.88) |
| Was denied a return before | 941 | 0.84 (0.82 to 0.87) | 0.85 (0.82 to 0.87) | 0.74 (0.71 to 0.78) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return (few) | 16 | 0.79 (0.44 to 0.94) | 0.82 (0.42 to 0.96) | 0.56 (-0.02 to 0.89) | 0.83 (0.46 to 0.96) |
| Never denied a return | 3,836 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.81 to 0.84) |
| Had an approved return that was never sent | 993 | 0.83 (0.80 to 0.85) | 0.84 (0.81 to 0.86) | 0.76 (0.73 to 0.79) | 0.84 (0.81 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 7 | 0.54 | 0.57 | 0.75 | 0.54 |
| No approved return left unsent | 3,784 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.84) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 600 | 0.76 (0.72 to 0.80) | 0.76 (0.72 to 0.80) | 0.70 (0.65 to 0.74) | 0.76 (0.72 to 0.80) |
| Customer for a year or more | 4,177 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 290 | 0.72 (0.66 to 0.78) | 0.76 (0.70 to 0.81) | 0.62 (0.54 to 0.69) | 0.76 (0.70 to 0.81) |
| On sale for 3 months or more | 4,487 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| No photo in any conversation | 2,951 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.76) | 0.82 (0.80 to 0.83) |
| At least one photo | 1,826 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.74 to 0.79) | 0.85 (0.83 to 0.86) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 386 | 76.2% (71.6% to 80.5%) | 318 | 87.4% (83.3% to 90.9%) | 80.2% (75.5% to 84.6%) |
| told by photo only | 85 | 42.4% (32.4% to 53.0%) | 84 | 76.2% (66.1% to 84.5%) | 44.0% (33.9% to 54.8%) |
| told in words and by photo | 32 | 78.1% (61.1% to 90.9%) | 19 | 89.5% (68.6% to 100.0%) | 73.7% (51.2% to 94.7%) |
| never told | 117 | 2.6% (0.0% to 7.3%) | 0 | - | - |
| told less than 3 months ago | 42 | 69.0% (53.7% to 81.4%) | 21 | 100.0% (84.5% to 100.0%) | 81.0% (60.0% to 95.2%) |
| told 3 to 12 months ago | 112 | 75.0% (66.0% to 83.0%) | 93 | 88.2% (80.0% to 94.6%) | 71.0% (61.1% to 79.6%) |
| told 1 to 2 years ago | 116 | 69.0% (60.1% to 76.7%) | 98 | 85.7% (77.4% to 91.8%) | 81.6% (72.8% to 88.8%) |
| told more than 2 years ago | 233 | 69.5% (63.3% to 75.2%) | 209 | 82.3% (76.5% to 87.6%) | 68.4% (61.8% to 74.3%) |
| told by email | 199 | 66.8% (60.0% to 73.4%) | 173 | 83.2% (77.0% to 88.4%) | 68.8% (61.5% to 75.7%) |
| told by chat | 139 | 69.8% (61.5% to 77.1%) | 110 | 84.5% (76.6% to 90.9%) | 69.1% (59.9% to 77.3%) |
| told by phone | 165 | 75.8% (68.7% to 81.8%) | 138 | 88.4% (82.0% to 93.5%) | 80.4% (73.0% to 87.0%) |
| told no fact while being denied a return | 479 | 70.3% (66.1% to 74.4%) | 398 | 85.9% (82.2% to 89.5%) | 72.4% (67.8% to 76.6%) |
| told a fact while being denied a return (few) | 24 | 75.0% (55.1% to 91.7%) | 23 | 73.9% (53.5% to 91.3%) | 78.3% (58.1% to 95.7%) |
| told no fact about a return approved but never sent | 495 | 70.7% (66.5% to 74.7%) | 417 | 85.4% (81.7% to 88.7%) | 72.7% (68.2% to 77.0%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 77 | 71.4% (60.5% to 80.5%) | 67 | 86.6% (76.4% to 94.0%) | 74.6% (63.1% to 85.1%) |
| 2 or 3 conversations | 167 | 74.2% (67.1% to 80.8%) | 154 | 83.8% (77.1% to 89.0%) | 70.8% (63.2% to 77.9%) |
| 4 to 7 conversations | 155 | 69.7% (62.0% to 76.4%) | 128 | 86.7% (79.8% to 92.2%) | 80.5% (72.8% to 86.7%) |
| 8 or more conversations | 104 | 65.4% (55.6% to 74.3%) | 72 | 84.7% (74.7% to 93.1%) | 61.1% (49.6% to 72.2%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall | 39 | 61.5% (45.1% to 78.1%) | 28 | 78.6% (60.5% to 92.9%) | 64.3% (45.8% to 82.1%) | 27 | 0.0% (0.0% to 13.3%) |
| orders_to_compare | 38 | 7.9% (0.0% to 20.8%) | 25 | 64.0% (44.0% to 80.0%) | 84.0% (65.3% to 96.0%) | 73 | 1.4% (0.0% to 7.4%) |
| petite | 38 | 60.5% (44.5% to 76.3%) | 28 | 85.7% (68.5% to 96.4%) | 64.3% (45.8% to 82.1%) | 45 | 6.7% (0.0% to 17.9%) |
| iphone_home (few) | 29 | 72.4% (54.3% to 89.7%) | 27 | 92.6% (76.6% to 100.0%) | 96.3% (81.7% to 100.0%) | 45 | 0.0% (0.0% to 7.9%) |
| android_home (few) | 23 | 91.3% (73.2% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 32 | 0.0% (0.0% to 10.7%) |
| hates_assembly (few) | 23 | 43.5% (21.7% to 65.2%) | 22 | 68.2% (47.3% to 86.4%) | 54.5% (31.8% to 73.1%) | 6 | 0.0% |
| hates_synthetics (few) | 22 | 72.7% (51.5% to 90.5%) | 19 | 94.7% (75.4% to 100.0%) | 89.5% (68.6% to 100.0%) | 65 | 3.1% (0.0% to 10.6%) |
| wide_feet (few) | 22 | 100.0% (85.1% to 100.0%) | 18 | 88.9% (67.2% to 100.0%) | 72.2% (49.1% to 88.9%) | 21 | 4.8% (0.0% to 22.7%) |
| no_apps (few) | 21 | 95.2% (77.3% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 95.2% (77.3% to 100.0%) | 10 | 0.0% (0.0% to 27.8%) |
| wool_itch (few) | 19 | 100.0% (83.2% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 40 | 0.0% (0.0% to 8.8%) |
| low_sugar (few) | 15 | 86.7% (62.1% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 63.6% (35.4% to 90.9%) | 10 | 0.0% (0.0% to 27.8%) |
| tiny_counter (few) | 15 | 80.0% (54.8% to 100.0%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 19 | 0.0% (0.0% to 16.8%) |
| no_drilling (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 76.9% (49.7% to 100.0%) | 15 | 0.0% (0.0% to 20.4%) |
| sleeps_hot (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 76.9% (49.7% to 100.0%) | 10 | 10.0% (0.0% to 40.4%) |
| vegan (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 100.0% | 100.0% | 20 | 15.0% (0.0% to 36.0%) |
| between_sizes (few) | 12 | 66.7% (39.1% to 91.7%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 42 | 11.9% (2.4% to 25.0%) |
| helps_parent (few) | 12 | 8.3% (0.0% to 35.4%) | 10 | 50.0% (20.0% to 80.0%) | 50.0% (20.0% to 80.0%) | 26 | 0.0% (0.0% to 13.8%) |
| induction_hob (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 60.0% (30.0% to 90.0%) | 14 | 0.0% (0.0% to 22.8%) |
| nickel_allergy (few) | 11 | 90.9% (62.3% to 100.0%) | 9 | 88.9% | 55.6% | 7 | 0.0% |
| partner_vetoes (few) | 10 | 50.0% (20.0% to 80.0%) | 5 | 100.0% | 60.0% | 32 | 0.0% (0.0% to 11.7%) |
| small_hands (few) | 10 | 70.0% (39.7% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 5 | 0.0% |
| fragrance_sensitive (few) | 9 | 100.0% | 7 | 100.0% | 57.1% | 12 | 0.0% (0.0% to 25.9%) |
| no_plastic_food (few) | 9 | 100.0% | 9 | 88.9% | 77.8% | 8 | 0.0% |
| one_event (few) | 9 | 11.1% | 9 | 88.9% | 44.4% | 17 | 0.0% (0.0% to 21.5%) |
| big_dog (few) | 8 | 100.0% | 7 | 71.4% | 57.1% | 9 | 0.0% |
| no_outdoor_space (few) | 8 | 100.0% | 5 | 100.0% | 80.0% | 9 | 0.0% |
| back_injury (few) | 6 | 100.0% | 5 | 80.0% | 60.0% | 10 | 10.0% (0.0% to 40.4%) |
| heavy_chewer (few) | 6 | 83.3% | 6 | 100.0% | 50.0% | 8 | 12.5% |
| old_wiring (few) | 6 | 33.3% | 6 | 66.7% | 66.7% | 6 | 0.0% |
| gluten_free (few) | 5 | 100.0% | 4 | 100.0% | 75.0% | 10 | 0.0% (0.0% to 27.8%) |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 10 | 0.0% (0.0% to 27.8%) |
| mouthing_toddler (few) | 4 | 0.0% | 4 | 75.0% | 75.0% | 8 | 0.0% |
| narrow_feet (few) | 4 | 75.0% | 4 | 75.0% | 25.0% | 16 | 0.0% (0.0% to 19.4%) |
| picky_cat (few) | 4 | 75.0% | 4 | 75.0% | 100.0% | 8 | 12.5% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 11 | 9.1% (0.0% to 37.7%) |
| noise_sensitive (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 11 | 0.0% (0.0% to 25.9%) |
| weak_wifi (few) | 3 | 100.0% | 3 | 66.7% | 100.0% | 3 | 0.0% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 5 | 20.0% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 4 | 0.0% |
| latex_allergy (few) | 1 | 100.0% | 0 | - | - | 2 | 50.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 4 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 5 | 20.0% |
| wrist_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 4,548 | 82 | 0.955 (0.932 to 0.973) | 62.2% (50.9% to 72.6%) | 0.9% (0.7% to 1.3%) |
| twins | 842 | 421 | 0.923 (0.903 to 0.940) | 72.2% (67.7% to 76.7%) | 2.9% (1.4% to 4.9%) |

### What the photos add

Everyday orders with a photo in view, 1,826: ranking score 0.765 (0.742 to 0.787) with photos, 0.774 (0.752 to 0.795) without, difference -0.009 (-0.017 to -0.003).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 318 | 87.4% (83.3% to 90.9%) | 87.4% (83.3% to 90.9%) | +0.0 (-1.5 to +1.5) |
| told by photo only | 84 | 76.2% (66.1% to 84.5%) | 60.7% (50.0% to 70.5%) | +15.5 (+6.4 to +25.0) |
| told in words and by photo (few) | 19 | 89.5% (68.6% to 100.0%) | 89.5% (68.6% to 100.0%) | +0.0 (-18.8 to +18.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 119 | 80 | -0.03 (-0.18 to +0.13) | +0.03 (-0.09 to +0.15) | -0.01 (-0.13 to +0.11) |
| twins, over or somebody else's, against all others | 119 | 302 | -0.15 (-0.27 to -0.02) | -0.04 (-0.14 to +0.06) | -0.08 (-0.19 to +0.02) |
| twins, over | 60 | 80 | -0.11 (-0.27 to +0.05) | +0.04 (-0.08 to +0.17) | -0.04 (-0.16 to +0.09) |
| twins, somebody else's | 59 | 80 | +0.05 (-0.15 to +0.25) | +0.02 (-0.15 to +0.19) | +0.01 (-0.16 to +0.18) |
| twins, no problem with this product | 222 | 80 | +0.16 (+0.03 to +0.29) | +0.10 (-0.01 to +0.21) | +0.09 (-0.02 to +0.21) |
| everyday, any | 366 | 3983 | +0.09 (+0.01 to +0.17) | +0.03 (-0.03 to +0.10) | +0.03 (-0.04 to +0.10) |
| everyday, over | 12 | 3983 | -0.09 (-0.45 to +0.32) | +0.14 (-0.11 to +0.44) | +0.05 (-0.19 to +0.34) |
| everyday, no problem with this product | 356 | 3983 | +0.09 (+0.02 to +0.18) | +0.03 (-0.03 to +0.09) | +0.03 (-0.03 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 5,619 | 0 | 0 | 39,082,002 | 5,256 | 41,484 | 0.63 |
| test | tables | 5,621 | 0 | 0 | 23,453,976 | 3,277 | 24,889 | 0.48 |
| test | no_photos | 2,156 | 0 | 0 | 19,698,758 | 7,892 | 39,844 | 0.58 |
| past | messy | 2,874 | 0 | 0 | 12,186,624 | 3,177 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KEG54S7CXTE | Women's Long Cotton Nightgown | 40% | 43% | 48% | 43% | 69% | yes |
| Twins: told by photo only | KC6MJ8KWT9E | Balloon Garland Kit, 110 Pieces | 21% | 24% | 31% | 22% | 59% | no |
| Twins: told something that is no problem with this product | KZ75P7SPM5T | Women's Narrow-Width Lace-Up Oxfords | 31% | 27% | 22% | 26% | 10% | no |
| Twins: told only old news or somebody else's problem | KMAPSCTG4TF | Giant Breed Orthopedic Bed, 54 in | 12% | 9% | 15% | 10% | 3% | no |
| Twins: told nothing on the subject | KN9SJPDGXPC | Metal Platform Bed Frame, Full | 9% | 10% | 16% | 10% | 6% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 11% | 53% | yes |
| Everyday: runs into something a photo showed | KBMQFGM5AJE | Gold-Tone Hoop Earrings, 3 Pairs | 6% | 6% | 37% | 6% | 16% | no |
| Everyday: runs into something never told | K6B87P5HHHX | Women's Pleated Midi Skirt, Elastic Waist | 23% | 25% | 26% | 23% | 61% | no |
| Everyday: a false lead | KEQK4SJ6XWY | 3-in-1 Magnetic Wireless Charging Stand | 14% | 12% | 13% | 12% | 8% | no |
| Everyday: runs into nothing and came back | K7B67PMJC46 | Doorway Pull-Up Bar | 14% | 16% | 20% | 15% | 85% | yes |
| Everyday: runs into nothing and was kept | K27VHRYH3F3 | Men's Crew T-Shirts, 5-Pack | 11% | 10% | 11% | 11% | 5% | no |
| All test orders: the customer told a fact while being denied a return | KP7K9TY22FN | Giant Breed Orthopedic Bed, 54 in | 18% | 23% | 21% | 26% | 28% | no |
