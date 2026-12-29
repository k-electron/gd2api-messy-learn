# Report: live-test

> **PROVISIONAL: 3,851 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 1,967 of 9,410 past orders.**

Made 2026-12-29 17:48 UTC from 3,851 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.080 (-0.092 to -0.068), n = 3,297 of 2,079 customers<br>What M1 can show is limited: 64 of these orders (1.9% (1.5% to 2.5%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.010 to 0.019) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.079 (-0.091 to -0.066), n = 3,297 of 2,079 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 3,297 of 2,079 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.006 to +0.005). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.026 (-0.034 to -0.018), n = 3,297 of 2,079 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 84.5% (79.2% to 88.9%), n = 226<br>Google minus GBM, hard twins: right twins +7.1 (+0.9 to +13.7) points, n = 226<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 56.6%).<br>Hard pairs whose other customer told of something harmless here, 139: Google 82.0% (74.8% to 87.8%), GBM 75.5% (67.8% to 82.7%).<br>Hard pairs whose other customer told of something over, and said so, 43: Google 95.3% (84.5% to 100.0%), GBM 81.4% (67.4% to 93.0%).<br>Of these, an agent answered that it does not stand in the way (few), 25: Google 92.0% (75.0% to 100.0%), GBM 72.0% (52.4% to 88.0%).<br>Of these, an agent did not answer that it does not stand in the way (few), 18: Google 100.0% (82.4% to 100.0%), GBM 94.4% (74.2% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 44: Google 81.8% (68.0% to 93.2%), GBM 79.5% (65.5% to 90.9%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (2.8 to 3.8) points, n = 3,297 of 2,079 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+2.8 to +3.8) points, n = 3,297 of 2,079 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 71.8% (56.2% to 84.6%), n = 39<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.5% (45.9% to 76.9%), n = 39<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +10.3 (-1.6 to +23.1) points, n = 39<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 39 pairs: 71.8% (56.2% to 84.6%) with photos, 61.5% (45.9% to 76.9%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 23 pairs (few) remain without the 16 in which a customer's words describe another view than the picture: 69.6% (49.1% to 87.0%) with photos, 60.9% (40.8% to 78.3%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 44 hard pairs told by photo only: 75.0% (60.6% to 86.4%) with photos, 65.9% (51.1% to 79.5%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.7% (41.1% to 69.3%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.110 (-0.283 to 0.070), n = 51 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.002 (-0.001 to +0.004), n = 3,297 of 2,079 customers<br>The gain is too small to matter. |

## Everyday orders: 3,297, of 2,079 customers

Orders of one customer are alike, so they tell as much as 2,644 independent orders would about the true odds, and as 3,223 about what came back.

14.3% (13.1% to 15.6%) came back. Saying that of every order would give a log loss of 0.411 (0.389 to 0.433).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.835 (0.822 to 0.847) | 0.753 (0.729 to 0.776) | 0.358 (0.338 to 0.380) | 0.4 (0.3 to 0.9) | +0.3 (-0.1 to +0.7) |
| GBM | 0.846 (0.833 to 0.857) | 0.754 (0.731 to 0.777) | 0.357 (0.337 to 0.379) | 0.5 (0.3 to 0.9) | +0.1 (-0.3 to +0.5) |
| Google | 0.766 (0.749 to 0.782) | 0.729 (0.703 to 0.753) | 0.378 (0.358 to 0.400) | 3.3 (2.8 to 3.8) | +3.3 (+2.8 to +3.8) |
| GBM + Google | 0.845 (0.832 to 0.857) | 0.754 (0.730 to 0.777) | 0.359 (0.338 to 0.382) | 1.2 (0.8 to 1.7) | -1.2 (-1.6 to -0.7) |
| GBM, same formula without Google | 0.846 (0.833 to 0.857) | 0.754 (0.731 to 0.777) | 0.359 (0.338 to 0.381) | 1.3 (0.9 to 1.7) | -1.2 (-1.6 to -0.8) |
| GBM, tables only | 0.844 (0.831 to 0.856) | 0.751 (0.727 to 0.773) | 0.359 (0.339 to 0.380) | 0.4 (0.3 to 0.9) | +0.2 (-0.2 to +0.7) |
| GBM told the facts by hand | 0.848 (0.836 to 0.860) | 0.758 (0.734 to 0.781) | 0.355 (0.335 to 0.377) | 0.4 (0.3 to 0.9) | +0.1 (-0.3 to +0.5) |
| Google, tables only | 0.792 (0.777 to 0.806) | 0.738 (0.713 to 0.761) | 0.367 (0.345 to 0.389) | 1.2 (0.8 to 1.7) | +1.1 (+0.6 to +1.5) |
| Average of GBM and Google | 0.821 (0.807 to 0.835) | 0.746 (0.721 to 0.769) | 0.362 (0.343 to 0.383) | 1.7 (1.3 to 2.2) | +1.7 (+1.3 to +2.2) |
| The product's past return rate | 0.777 (0.761 to 0.792) | 0.732 (0.707 to 0.755) | 0.368 (0.348 to 0.390) | 0.3 (0.2 to 0.9) | +0.1 (-0.4 to +0.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.788 to 0.831) | 0.319 (0.298 to 0.342) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.015 to -0.007) | -0.001 (-0.005 to +0.004) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.070 (+0.057 to +0.082) | +0.025 (+0.013 to +0.037) | -0.020 (-0.027 to -0.013) |
| Regression minus GBM + Google | -0.010 (-0.014 to -0.006) | -0.000 (-0.005 to +0.004) | -0.001 (-0.004 to +0.002) |
| GBM minus Google | +0.080 (+0.068 to +0.092) | +0.026 (+0.014 to +0.037) | -0.021 (-0.028 to -0.014) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.002) | -0.002 (-0.004 to -0.000) |
| Google minus GBM + Google | -0.080 (-0.091 to -0.068) | -0.025 (-0.037 to -0.013) | +0.019 (+0.011 to +0.027) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (14.7% to 17.0%) | 28.6% (27.0% to 30.2%) | 46.6% (44.9% to 48.3%) |
| GBM | 16.5% (15.2% to 17.7%) | 29.2% (27.5% to 30.6%) | 47.7% (46.0% to 49.4%) |
| Google | 13.6% (12.4% to 15.0%) | 26.3% (24.6% to 27.8%) | 44.2% (42.2% to 46.0%) |
| GBM + Google | 16.4% (15.3% to 17.7%) | 29.3% (27.5% to 30.8%) | 47.9% (46.2% to 49.5%) |
| GBM, same formula without Google | 16.5% (15.2% to 17.7%) | 29.2% (27.5% to 30.6%) | 47.7% (46.0% to 49.4%) |
| GBM, tables only | 16.2% (14.8% to 17.2%) | 28.4% (26.9% to 30.0%) | 47.1% (45.4% to 48.8%) |
| GBM told the facts by hand | 17.2% (15.8% to 18.3%) | 29.0% (27.7% to 30.7%) | 47.8% (46.2% to 49.6%) |
| Google, tables only | 15.0% (13.7% to 16.2%) | 26.6% (25.1% to 28.3%) | 44.7% (42.9% to 46.6%) |
| Average of GBM and Google | 15.6% (14.3% to 16.8%) | 27.4% (25.9% to 29.0%) | 46.6% (44.9% to 48.3%) |
| The product's past return rate | 13.7% (12.3% to 15.0%) | 24.6% (22.9% to 26.2%) | 43.2% (41.4% to 45.0%) |
| True odds (the ceiling) | 25.5% (24.6% to 26.2%) | 39.7% (38.5% to 40.8%) | 57.3% (56.0% to 58.4%) |

## Twin orders: 554, of 554 customers

26.7% (23.5% to 30.1%) came back. Saying that of every order would give a log loss of 0.580 (0.548 to 0.615).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.540 (0.486 to 0.590) | 0.610 (0.560 to 0.659) | 0.608 (0.547 to 0.673) | 8.4 (7.5 to 9.3) | -8.4 (-9.2 to -7.5) |
| GBM | 0.663 (0.618 to 0.704) | 0.641 (0.590 to 0.692) | 0.580 (0.525 to 0.639) | 7.0 (6.1 to 7.9) | -7.0 (-7.9 to -6.1) |
| Google | 0.621 (0.571 to 0.666) | 0.647 (0.598 to 0.696) | 0.640 (0.594 to 0.691) | 9.7 (8.4 to 11.8) | +9.2 (+7.2 to +11.1) |
| GBM + Google | 0.683 (0.639 to 0.722) | 0.648 (0.598 to 0.699) | 0.583 (0.526 to 0.644) | 8.4 (7.5 to 9.3) | -8.4 (-9.3 to -7.5) |
| GBM, same formula without Google | 0.663 (0.618 to 0.704) | 0.641 (0.590 to 0.692) | 0.590 (0.532 to 0.653) | 8.9 (8.0 to 9.8) | -8.9 (-9.8 to -8.0) |
| GBM, tables only | 0.544 (0.491 to 0.594) | 0.606 (0.555 to 0.654) | 0.611 (0.551 to 0.677) | 8.9 (8.1 to 9.8) | -8.9 (-9.8 to -8.1) |
| GBM told the facts by hand | 0.790 (0.757 to 0.819) | 0.689 (0.639 to 0.739) | 0.537 (0.491 to 0.585) | 1.9 (1.2 to 2.9) | -1.7 (-2.6 to -0.8) |
| Google, tables only | 0.537 (0.480 to 0.588) | 0.610 (0.558 to 0.661) | 0.607 (0.548 to 0.671) | 6.9 (6.0 to 8.1) | -6.5 (-7.5 to -5.4) |
| Average of GBM and Google | 0.679 (0.635 to 0.721) | 0.662 (0.611 to 0.711) | 0.555 (0.514 to 0.599) | 3.3 (2.4 to 4.6) | +1.1 (-0.2 to +2.3) |
| The product's past return rate | 0.496 (0.441 to 0.548) | 0.585 (0.536 to 0.634) | 0.619 (0.559 to 0.686) | 8.9 (8.0 to 9.9) | -8.9 (-9.9 to -8.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.783 (0.739 to 0.827) | 0.476 (0.432 to 0.521) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.123 (-0.150 to -0.099) | -0.032 (-0.052 to -0.010) | +0.028 (+0.016 to +0.040) |
| Regression minus Google | -0.080 (-0.141 to -0.016) | -0.037 (-0.091 to +0.015) | -0.033 (-0.099 to +0.029) |
| Regression minus GBM + Google | -0.143 (-0.173 to -0.117) | -0.038 (-0.061 to -0.015) | +0.025 (+0.013 to +0.037) |
| GBM minus Google | +0.043 (-0.007 to +0.095) | -0.006 (-0.054 to +0.043) | -0.060 (-0.121 to -0.004) |
| GBM minus GBM + Google | -0.020 (-0.026 to -0.014) | -0.007 (-0.011 to -0.002) | -0.003 (-0.007 to +0.001) |
| Google minus GBM + Google | -0.062 (-0.114 to -0.013) | -0.001 (-0.049 to +0.046) | +0.058 (+0.001 to +0.118) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.8% (8.5% to 10.8%) | 19.4% (16.7% to 20.9%) | 31.5% (29.3% to 34.1%) |
| GBM | 10.7% (9.4% to 11.7%) | 20.7% (18.3% to 22.4%) | 35.9% (33.5% to 38.5%) |
| Google | 7.5% (6.2% to 8.8%) | 16.3% (14.3% to 18.3%) | 29.5% (27.1% to 32.1%) |
| GBM + Google | 10.9% (9.8% to 12.3%) | 20.4% (18.7% to 22.3%) | 36.5% (34.2% to 38.9%) |
| GBM, same formula without Google | 10.7% (9.4% to 11.7%) | 20.7% (18.3% to 22.4%) | 35.9% (33.5% to 38.5%) |
| GBM, tables only | 9.3% (8.1% to 10.6%) | 19.0% (16.4% to 20.6%) | 32.3% (29.7% to 34.7%) |
| GBM told the facts by hand | 11.3% (10.1% to 12.6%) | 22.7% (21.1% to 24.3%) | 38.8% (37.0% to 41.1%) |
| Google, tables only | 8.6% (7.2% to 10.3%) | 17.7% (15.6% to 19.6%) | 33.4% (30.6% to 35.5%) |
| Average of GBM and Google | 11.7% (10.0% to 12.5%) | 19.2% (17.1% to 20.9%) | 32.8% (30.4% to 35.2%) |
| The product's past return rate | 9.1% (8.2% to 9.8%) | 16.7% (15.0% to 17.9%) | 30.8% (28.5% to 32.3%) |
| True odds (the ceiling) | 14.5% (13.7% to 15.2%) | 26.6% (25.4% to 27.8%) | 46.1% (44.5% to 47.7%) |

## Twins: 277 pairs, 226 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 226 | All pairs, 277 | The other customer told something that is no problem with this product, 139 | The other customer told only of something that is over, and said so, 43 | The other customer told only of somebody else's problem, 44 | The other customer told nothing on the subject, 51 |
|---|---|---|---|---|---|---|
| Regression | 54.0% (47.3% to 60.4%) | 52.0% (46.1% to 57.8%) | 55.4% (47.1% to 63.4%) | 60.5% (45.6% to 74.4%) | 43.2% (29.5% to 59.1%) | 43.1% (29.4% to 56.9%) |
| GBM | 77.4% (71.5% to 82.7%) | 73.3% (67.8% to 78.3%) | 75.5% (67.8% to 82.7%) | 81.4% (67.4% to 93.0%) | 79.5% (65.5% to 90.9%) | 54.9% (41.2% to 68.6%) |
| Google | 84.5% (79.2% to 88.9%) | 84.1% (79.3% to 88.4%) | 82.0% (74.8% to 87.8%) | 95.3% (84.5% to 100.0%) | 81.8% (68.0% to 93.2%) | 82.3% (69.8% to 92.2%) |
| GBM + Google | 83.2% (77.8% to 88.0%) | 80.1% (75.0% to 84.5%) | 82.0% (74.8% to 88.5%) | 81.4% (67.4% to 93.0%) | 88.6% (76.0% to 97.7%) | 66.7% (52.9% to 78.4%) |
| GBM, same formula without Google | 77.4% (71.5% to 82.7%) | 73.3% (67.8% to 78.3%) | 75.5% (67.8% to 82.7%) | 81.4% (67.4% to 93.0%) | 79.5% (65.5% to 90.9%) | 54.9% (41.2% to 68.6%) |
| GBM, tables only | 55.3% (48.7% to 61.7%) | 52.0% (46.1% to 58.1%) | 54.7% (46.4% to 62.7%) | 60.5% (44.2% to 74.4%) | 52.3% (37.9% to 68.2%) | 37.2% (23.5% to 51.0%) |
| GBM told the facts by hand | 94.2% (90.4% to 96.9%) | 93.1% (89.5% to 96.0%) | 98.6% (94.9% to 100.0%) | 76.7% (62.3% to 88.4%) | 97.7% (88.2% to 100.0%) | 88.2% (76.6% to 96.1%) |
| Google, tables only | 58.0% (51.4% to 64.2%) | 53.8% (47.9% to 59.6%) | 53.2% (44.6% to 61.3%) | 72.1% (57.3% to 86.1%) | 59.1% (43.2% to 72.7%) | 35.3% (21.6% to 49.0%) |
| Average of GBM and Google | 86.3% (81.2% to 90.7%) | 84.8% (80.1% to 88.8%) | 84.2% (77.2% to 89.9%) | 93.0% (81.4% to 100.0%) | 86.4% (73.3% to 95.5%) | 78.4% (65.4% to 88.2%) |
| The product's past return rate | 50.0% (43.5% to 56.5%) | 50.0% (44.1% to 55.9%) | 50.0% (41.8% to 58.2%) | 50.0% (35.7% to 64.3%) | 50.0% (35.8% to 64.2%) | 50.0% (36.8% to 63.2%) |
| True odds (the ceiling) | 96.9% (93.8% to 99.1%) | 97.1% (94.4% to 98.9%) | 97.1% (92.8% to 99.3%) | 100.0% (91.8% to 100.0%) | 93.2% (81.8% to 100.0%) | 98.0% (89.7% to 100.0%) |
| Google, no photos | 82.7% (77.3% to 87.6%) | 80.5% (75.4% to 84.8%) | 78.4% (70.9% to 84.9%) | 95.3% (84.5% to 100.0%) | 84.1% (70.6% to 93.2%) | 70.6% (56.9% to 81.3%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.4% (44.0% to 56.9%) | 50.5% (44.7% to 56.4%) |
| More returns refused | 49.8% (43.3% to 56.2%) | 49.8% (44.0% to 55.7%) |
| More text by the customer, clearly above 50% | 56.6% (50.1% to 63.3%) | 54.7% (48.7% to 60.8%) |
| More conversations | 54.0% (47.5% to 60.4%) | 52.2% (46.3% to 58.0%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 64 | 0.72 (0.52 to 0.84) | 0.76 (0.57 to 0.86) | 0.35 (0.11 to 0.57) | 0.76 (0.58 to 0.87) |
| Runs into something told in words only | 56 | 0.73 (0.53 to 0.85) | 0.76 (0.56 to 0.87) | 0.30 (0.01 to 0.55) | 0.76 (0.56 to 0.87) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 7 | 0.75 | 0.86 | 0.75 | 0.86 |
| Runs into something never told | 84 | 0.69 (0.53 to 0.80) | 0.69 (0.54 to 0.80) | 0.68 (0.51 to 0.79) | 0.70 (0.54 to 0.81) |
| Runs into nothing | 3,149 | 0.84 (0.83 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 282 | 0.88 (0.84 to 0.91) | 0.87 (0.83 to 0.91) | 0.75 (0.68 to 0.81) | 0.87 (0.83 to 0.91) |
| Last contact by email | 1,184 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.77 (0.74 to 0.80) | 0.84 (0.82 to 0.86) |
| Last contact by chat | 814 | 0.81 (0.78 to 0.84) | 0.82 (0.79 to 0.85) | 0.75 (0.71 to 0.78) | 0.82 (0.79 to 0.85) |
| Last contact by phone | 1,299 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.75 to 0.80) | 0.86 (0.84 to 0.88) |
| 1 conversation | 562 | 0.78 (0.74 to 0.81) | 0.80 (0.76 to 0.83) | 0.75 (0.71 to 0.79) | 0.80 (0.76 to 0.83) |
| 2 or 3 conversations | 905 | 0.84 (0.81 to 0.86) | 0.84 (0.81 to 0.86) | 0.78 (0.75 to 0.81) | 0.84 (0.81 to 0.86) |
| 4 to 7 conversations | 924 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.75 (0.71 to 0.78) | 0.84 (0.82 to 0.86) |
| 8 or more conversations | 906 | 0.87 (0.85 to 0.89) | 0.88 (0.86 to 0.90) | 0.78 (0.75 to 0.81) | 0.88 (0.86 to 0.90) |
| Was denied a return before | 634 | 0.84 (0.81 to 0.87) | 0.84 (0.81 to 0.87) | 0.74 (0.70 to 0.78) | 0.84 (0.81 to 0.87) |
| Told the shop a fact while being denied a return (few) | 9 | 0.83 | 0.87 | 0.72 | 0.87 |
| Never denied a return | 2,663 | 0.83 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| Had an approved return that was never sent | 679 | 0.83 (0.80 to 0.86) | 0.85 (0.82 to 0.87) | 0.77 (0.73 to 0.80) | 0.85 (0.82 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 4 | 0.40 | 0.40 | 0.40 | 0.40 |
| No approved return left unsent | 2,618 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.83 to 0.86) |
| Customer for less than a year | 410 | 0.76 (0.71 to 0.80) | 0.77 (0.72 to 0.81) | 0.69 (0.63 to 0.75) | 0.77 (0.72 to 0.81) |
| Customer for a year or more | 2,887 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| On sale for less than 3 months | 194 | 0.75 (0.67 to 0.82) | 0.78 (0.71 to 0.84) | 0.65 (0.56 to 0.73) | 0.78 (0.71 to 0.84) |
| On sale for 3 months or more | 3,103 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| No photo in any conversation | 2,043 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| At least one photo | 1,254 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.74 to 0.79) | 0.86 (0.84 to 0.88) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 257 | 76.6% (71.1% to 81.7%) | 206 | 88.3% (83.2% to 92.7%) | 82.0% (76.2% to 86.9%) |
| told by photo only | 64 | 35.9% (23.4% to 48.2%) | 63 | 71.4% (59.3% to 82.5%) | 44.4% (31.8% to 57.1%) |
| told in words and by photo (few) | 15 | 66.7% (41.7% to 86.7%) | 8 | 75.0% | 75.0% |
| never told | 81 | 2.5% (0.0% to 8.6%) | 0 | - | - |
| told less than 3 months ago (few) | 23 | 69.6% (47.8% to 87.0%) | 9 | 100.0% | 66.7% |
| told 3 to 12 months ago | 77 | 72.7% (61.9% to 83.1%) | 62 | 90.3% (80.5% to 96.8%) | 66.1% (53.2% to 77.4%) |
| told 1 to 2 years ago | 76 | 65.8% (54.6% to 75.5%) | 63 | 82.5% (71.4% to 92.1%) | 85.7% (75.0% to 93.7%) |
| told more than 2 years ago | 160 | 67.5% (59.9% to 74.4%) | 143 | 81.1% (73.9% to 86.7%) | 71.3% (62.9% to 78.3%) |
| told by email | 135 | 63.0% (54.6% to 70.6%) | 115 | 81.7% (73.7% to 87.8%) | 69.6% (60.6% to 78.3%) |
| told by chat | 95 | 68.4% (58.5% to 78.1%) | 76 | 81.6% (71.4% to 89.5%) | 67.1% (55.3% to 76.6%) |
| told by phone | 106 | 75.5% (66.5% to 83.0%) | 86 | 89.5% (81.3% to 95.3%) | 83.7% (74.5% to 91.9%) |
| told no fact while being denied a return | 322 | 68.3% (62.9% to 73.2%) | 263 | 85.2% (80.4% to 89.3%) | 72.6% (66.9% to 78.0%) |
| told a fact while being denied a return (few) | 14 | 71.4% (45.4% to 92.9%) | 14 | 64.3% (35.7% to 85.7%) | 85.7% (60.1% to 100.0%) |
| told no fact about a return approved but never sent | 332 | 68.4% (63.1% to 73.2%) | 275 | 84.0% (79.2% to 88.0%) | 73.1% (67.6% to 78.2%) |
| told a fact about a return approved but never sent (few) | 4 | 75.0% | 2 | 100.0% | 100.0% |
| 1 conversation | 56 | 71.4% (58.5% to 83.9%) | 48 | 87.5% (75.3% to 95.8%) | 77.1% (63.5% to 87.5%) |
| 2 or 3 conversations | 109 | 72.5% (63.4% to 81.7%) | 97 | 81.4% (72.6% to 88.7%) | 70.1% (60.4% to 78.3%) |
| 4 to 7 conversations | 105 | 65.7% (56.2% to 74.3%) | 87 | 85.1% (76.1% to 92.0%) | 81.6% (72.2% to 89.7%) |
| 8 or more conversations | 66 | 63.6% (51.5% to 75.8%) | 45 | 84.4% (71.2% to 93.3%) | 60.0% (45.5% to 75.6%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 27 | 51.8% (33.3% to 70.4%) | 20 | 75.0% (53.1% to 90.0%) | 70.0% (48.1% to 90.0%) | 17 | 0.0% (0.0% to 18.4%) |
| orders_to_compare (few) | 23 | 4.3% (0.0% to 21.0%) | 13 | 76.9% (49.7% to 100.0%) | 76.9% (49.7% to 100.0%) | 58 | 1.7% (0.0% to 9.2%) |
| iphone_home (few) | 22 | 81.8% (61.5% to 95.5%) | 20 | 95.0% (76.4% to 100.0%) | 95.0% (76.4% to 100.0%) | 27 | 0.0% (0.0% to 12.5%) |
| petite (few) | 21 | 42.9% (19.1% to 66.7%) | 17 | 76.5% (52.7% to 94.1%) | 64.7% (41.2% to 88.2%) | 30 | 6.7% (0.0% to 21.3%) |
| hates_assembly (few) | 18 | 44.4% (22.2% to 66.7%) | 17 | 70.6% (46.9% to 94.1%) | 58.8% (35.3% to 82.3%) | 3 | 0.0% |
| wide_feet (few) | 16 | 100.0% (80.6% to 100.0%) | 12 | 83.3% (55.2% to 100.0%) | 75.0% (46.8% to 100.0%) | 14 | 7.1% (0.0% to 31.6%) |
| no_apps (few) | 15 | 93.3% (70.2% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 93.3% (70.2% to 100.0%) | 7 | 0.0% |
| wool_itch (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 88.9% | 66.7% | 22 | 0.0% (0.0% to 14.9%) |
| android_home (few) | 12 | 91.7% (64.6% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 100.0% (74.1% to 100.0%) | 23 | 0.0% (0.0% to 14.3%) |
| vegan (few) | 12 | 100.0% (75.8% to 100.0%) | 8 | 100.0% | 100.0% | 18 | 16.7% (0.0% to 39.2%) |
| helps_parent (few) | 11 | 9.1% (0.0% to 37.7%) | 9 | 55.6% | 44.4% | 19 | 0.0% (0.0% to 18.4%) |
| hates_synthetics (few) | 10 | 70.0% | 7 | 85.7% | 85.7% | 44 | 4.5% (0.0% to 15.2%) |
| low_sugar (few) | 10 | 80.0% (49.0% to 100.0%) | 7 | 100.0% | 57.1% | 8 | 0.0% |
| tiny_counter (few) | 10 | 80.0% (49.0% to 100.0%) | 10 | 70.0% (39.7% to 100.0%) | 50.0% (20.0% to 80.0%) | 14 | 0.0% (0.0% to 21.5%) |
| induction_hob (few) | 9 | 100.0% | 8 | 100.0% | 75.0% | 8 | 0.0% |
| sleeps_hot (few) | 9 | 100.0% | 8 | 100.0% | 100.0% | 3 | 33.3% |
| small_hands (few) | 8 | 62.5% | 8 | 75.0% | 62.5% | 3 | 0.0% |
| between_sizes (few) | 7 | 71.4% | 5 | 80.0% | 60.0% | 33 | 15.2% (3.2% to 30.9%) |
| nickel_allergy (few) | 7 | 100.0% | 6 | 83.3% | 50.0% | 6 | 0.0% |
| no_plastic_food (few) | 7 | 100.0% | 7 | 100.0% | 85.7% | 4 | 0.0% |
| partner_vetoes (few) | 7 | 57.1% | 4 | 100.0% | 50.0% | 19 | 0.0% (0.0% to 18.4%) |
| no_drilling (few) | 6 | 100.0% | 6 | 100.0% | 66.7% | 10 | 0.0% (0.0% to 27.8%) |
| one_event (few) | 6 | 0.0% | 6 | 83.3% | 50.0% | 11 | 0.0% (0.0% to 27.8%) |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 5 | 0.0% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 8 | 0.0% |
| no_outdoor_space (few) | 5 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 7 | 0.0% |
| fragrance_sensitive (few) | 4 | 100.0% | 3 | 100.0% | 66.7% | 10 | 0.0% |
| gluten_free (few) | 4 | 100.0% | 3 | 100.0% | 66.7% | 7 | 0.0% |
| heavy_chewer (few) | 4 | 75.0% | 4 | 100.0% | 25.0% | 6 | 16.7% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 8 | 12.5% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 6 | 0.0% |
| old_wiring (few) | 3 | 0.0% | 3 | 66.7% | 33.3% | 4 | 0.0% |
| picky_cat (few) | 3 | 66.7% | 3 | 66.7% | 100.0% | 7 | 14.3% |
| narrow_feet (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 12 | 0.0% (0.0% to 24.2%) |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 25.0% |
| weak_wifi (few) | 2 | 100.0% | 2 | 50.0% | 100.0% | 2 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| no_caffeine (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 4 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 6 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 3,150 | 59 | 0.957 (0.928 to 0.978) | 61.0% (48.1% to 73.8%) | 0.9% (0.6% to 1.3%) |
| twins | 554 | 277 | 0.920 (0.896 to 0.942) | 70.0% (64.3% to 75.4%) | 2.9% (1.1% to 5.6%) |

### What the photos add

Everyday orders with a photo in view, 1,253: ranking score 0.769 (0.742 to 0.794) with photos, 0.780 (0.754 to 0.804) without, difference -0.011 (-0.019 to -0.003).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 206 | 88.3% (83.2% to 92.7%) | 88.3% (83.2% to 92.7%) | +0.0 (-1.9 to +1.9) |
| told by photo only | 63 | 71.4% (59.3% to 82.5%) | 55.6% (42.9% to 68.2%) | +15.9 (+5.7 to +27.0) |
| told in words and by photo (few) | 8 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 87 | 51 | -0.11 (-0.28 to +0.07) | -0.03 (-0.17 to +0.11) | -0.08 (-0.21 to +0.06) |
| twins, over or somebody else's, against all others | 87 | 190 | -0.20 (-0.36 to -0.05) | -0.06 (-0.18 to +0.06) | -0.10 (-0.22 to +0.01) |
| twins, over | 43 | 51 | -0.20 (-0.42 to -0.00) | -0.01 (-0.17 to +0.14) | -0.10 (-0.25 to +0.04) |
| twins, somebody else's | 44 | 51 | -0.03 (-0.24 to +0.20) | -0.05 (-0.21 to +0.13) | -0.05 (-0.21 to +0.12) |
| twins, no problem with this product | 139 | 51 | +0.11 (-0.06 to +0.28) | +0.03 (-0.11 to +0.17) | +0.02 (-0.12 to +0.16) |
| everyday, any | 262 | 2748 | +0.11 (+0.01 to +0.21) | +0.03 (-0.04 to +0.10) | +0.03 (-0.04 to +0.10) |
| everyday, over | 8 | 2748 | -0.07 (-0.49 to +0.50) | +0.21 (-0.10 to +0.66) | +0.12 (-0.18 to +0.53) |
| everyday, no problem with this product | 256 | 2748 | +0.11 (+0.01 to +0.20) | +0.03 (-0.04 to +0.10) | +0.03 (-0.04 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 3,852 | 0 | 0 | 26,608,401 | 5,254 | 41,484 | 0.64 |
| test | tables | 3,853 | 0 | 0 | 15,980,815 | 3,262 | 24,889 | 0.48 |
| test | no_photos | 1,478 | 0 | 0 | 13,309,850 | 7,747 | 39,844 | 0.57 |
| past | messy | 1,967 | 0 | 0 | 8,398,085 | 3,170 | 27,240 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KNMDEAVBZR3 | Men's Polyester Suit Jacket and Pants Set | 34% | 37% | 50% | 32% | 77% | yes |
| Twins: told by photo only | KHVEFHVE8H8 | Women's Faux Leather Biker Jacket | 22% | 19% | 31% | 17% | 54% | no |
| Twins: told something that is no problem with this product | KZ75P7SPM5T | Women's Narrow-Width Lace-Up Oxfords | 31% | 27% | 22% | 25% | 10% | no |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 16% | 26% | no |
| Twins: told nothing on the subject | KAM9JGRTNMD | Tufted Chaise Lounge | 13% | 13% | 17% | 12% | 3% | yes |
| Everyday: runs into something told in words | KB6EACBFDJV | Rolling Laundry Hamper, 3 Section | 8% | 13% | 44% | 13% | 17% | yes |
| Everyday: runs into something a photo showed | KCJYYG6G93F | Plastic Food Container Set, 40 Pieces | 10% | 14% | 15% | 14% | 23% | no |
| Everyday: runs into something never told | K5N6VMXJBBE | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 24% | 54% | yes |
| Everyday: a false lead | KMAWCEY6XFT | Compact Soundbar, HDMI ARC | 11% | 10% | 12% | 9% | 7% | no |
| Everyday: runs into nothing and came back | K7B67PMJC46 | Doorway Pull-Up Bar | 14% | 16% | 20% | 14% | 85% | yes |
| Everyday: runs into nothing and was kept | KJXMC8Q36R4 | Home Tool Kit, 148 Pieces | 10% | 10% | 11% | 10% | 12% | no |
| All test orders: the customer told a fact while being denied a return | KDF22MQZGE9 | Women's Crewneck T-Shirt, 2-Pack | 18% | 25% | 18% | 24% | 32% | no |
