# Report: live-test

> **PROVISIONAL: 5,471 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 2,793 of 9,410 past orders.**

Made 2026-12-30 04:10 UTC from 5,471 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.083 (-0.094 to -0.072), n = 4,661 of 2,585 customers<br>What M1 can show is limited: 86 of these orders (1.8% (1.4% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.009 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.093 to -0.071), n = 4,661 of 2,585 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.000 (-0.001 to +0.001), n = 4,661 of 2,585 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.000 (-0.011 to +0.010). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.026 (-0.033 to -0.019), n = 4,661 of 2,585 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.9% (81.8% to 89.6%), n = 327<br>Google minus GBM, hard twins: right twins +8.0 (+2.6 to +13.3) points, n = 327<br>Hard pairs whose other customer told of something harmless here, 212: Google 83.0% (77.4% to 87.7%), GBM 76.4% (70.3% to 82.1%).<br>Hard pairs whose other customer told of something over, and said so, 58: Google 96.5% (88.3% to 100.0%), GBM 79.3% (67.2% to 89.7%).<br>Of these, an agent answered that it does not stand in the way, 33: Google 93.9% (80.4% to 100.0%), GBM 72.7% (55.8% to 87.9%).<br>Of these, an agent did not answer that it does not stand in the way (few), 25: Google 100.0% (86.7% to 100.0%), GBM 88.0% (70.0% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 57: Google 86.0% (74.7% to 94.7%), GBM 82.5% (70.6% to 91.2%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (2.9 to 3.8) points, n = 4,661 of 2,585 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+2.9 to +3.8) points, n = 4,661 of 2,585 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.0% (64.8% to 88.0%), n = 50<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 68.0% (54.0% to 80.0%), n = 50<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +10.0 (-0.1 to +20.2) points, n = 50<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 50 pairs: 78.0% (64.8% to 88.0%) with photos, 68.0% (54.0% to 80.0%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 29 pairs (few) remain without the 21 in which a customer's words describe another view than the picture: 75.9% (57.9% to 89.7%) with photos, 65.5% (47.3% to 82.8%) without. The photos move Google from the wrong customer to the right one in 4 pairs and from the right one to the wrong one in 1.<br>All 56 hard pairs told by photo only: 80.4% (68.2% to 89.3%) with photos, 71.4% (58.5% to 82.1%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.4% (42.4% to 67.6%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.018 (-0.169 to 0.128), n = 78 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.001 to +0.004), n = 4,661 of 2,585 customers<br>The gain is too small to matter. |

## Everyday orders: 4,661, of 2,585 customers

Orders of one customer are alike, so they tell as much as 3,567 independent orders would about the true odds, and as 4,554 about what came back.

13.7% (12.8% to 14.7%) came back. Saying that of every order would give a log loss of 0.399 (0.382 to 0.417).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.824 (0.812 to 0.835) | 0.747 (0.726 to 0.767) | 0.351 (0.335 to 0.368) | 0.3 (0.2 to 0.7) | +0.3 (-0.0 to +0.7) |
| GBM | 0.834 (0.823 to 0.845) | 0.750 (0.729 to 0.770) | 0.350 (0.333 to 0.367) | 0.4 (0.2 to 0.8) | +0.2 (-0.2 to +0.5) |
| Google | 0.751 (0.735 to 0.766) | 0.723 (0.701 to 0.744) | 0.370 (0.354 to 0.387) | 3.4 (2.9 to 3.8) | +3.4 (+2.9 to +3.8) |
| GBM + Google | 0.833 (0.822 to 0.844) | 0.751 (0.729 to 0.770) | 0.350 (0.334 to 0.368) | 0.9 (0.6 to 1.2) | -0.6 (-1.0 to -0.3) |
| GBM, same formula without Google | 0.834 (0.823 to 0.845) | 0.750 (0.729 to 0.770) | 0.350 (0.333 to 0.368) | 0.8 (0.5 to 1.2) | -0.7 (-1.1 to -0.4) |
| GBM, tables only | 0.833 (0.822 to 0.844) | 0.747 (0.726 to 0.767) | 0.351 (0.335 to 0.368) | 0.4 (0.3 to 0.8) | +0.3 (-0.1 to +0.7) |
| GBM told the facts by hand | 0.836 (0.824 to 0.846) | 0.755 (0.734 to 0.774) | 0.347 (0.331 to 0.364) | 0.4 (0.3 to 0.8) | +0.2 (-0.2 to +0.5) |
| Google, tables only | 0.776 (0.763 to 0.789) | 0.728 (0.706 to 0.748) | 0.361 (0.344 to 0.378) | 1.3 (1.0 to 1.7) | +1.1 (+0.7 to +1.4) |
| Average of GBM and Google | 0.808 (0.795 to 0.820) | 0.741 (0.720 to 0.761) | 0.355 (0.339 to 0.371) | 1.8 (1.4 to 2.1) | +1.8 (+1.4 to +2.1) |
| The product's past return rate | 0.761 (0.746 to 0.776) | 0.725 (0.704 to 0.745) | 0.360 (0.343 to 0.378) | 0.4 (0.2 to 0.8) | +0.2 (-0.3 to +0.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.808 (0.790 to 0.827) | 0.313 (0.296 to 0.330) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.014 to -0.007) | -0.003 (-0.007 to +0.001) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.062 to +0.084) | +0.024 (+0.013 to +0.035) | -0.019 (-0.025 to -0.013) |
| Regression minus GBM + Google | -0.010 (-0.014 to -0.006) | -0.003 (-0.008 to +0.001) | +0.001 (-0.001 to +0.003) |
| GBM minus Google | +0.083 (+0.072 to +0.094) | +0.027 (+0.017 to +0.038) | -0.020 (-0.026 to -0.015) |
| GBM minus GBM + Google | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.001) | -0.001 (-0.002 to +0.001) |
| Google minus GBM + Google | -0.083 (-0.093 to -0.072) | -0.028 (-0.038 to -0.017) | +0.020 (+0.014 to +0.026) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.6% (14.6% to 16.6%) | 27.8% (26.7% to 29.2%) | 45.9% (44.5% to 47.3%) |
| GBM | 16.1% (15.1% to 17.2%) | 28.6% (27.3% to 29.8%) | 46.9% (45.5% to 48.4%) |
| Google | 13.9% (12.9% to 15.1%) | 25.8% (24.5% to 27.3%) | 43.1% (41.6% to 44.7%) |
| GBM + Google | 16.2% (15.1% to 17.2%) | 28.5% (27.3% to 29.9%) | 47.2% (45.8% to 48.7%) |
| GBM, same formula without Google | 16.1% (15.1% to 17.2%) | 28.6% (27.3% to 29.8%) | 46.9% (45.5% to 48.4%) |
| GBM, tables only | 16.0% (14.8% to 16.9%) | 27.9% (26.7% to 29.3%) | 46.5% (45.1% to 47.9%) |
| GBM told the facts by hand | 16.5% (15.5% to 17.6%) | 28.7% (27.6% to 30.1%) | 47.2% (45.8% to 48.7%) |
| Google, tables only | 15.1% (14.1% to 16.0%) | 26.1% (24.9% to 27.4%) | 43.8% (42.5% to 45.5%) |
| Average of GBM and Google | 15.7% (14.7% to 16.8%) | 26.8% (25.7% to 28.3%) | 45.7% (44.4% to 47.3%) |
| The product's past return rate | 13.1% (12.0% to 14.3%) | 23.6% (22.3% to 25.0%) | 42.5% (41.0% to 44.2%) |
| True odds (the ceiling) | 25.1% (24.5% to 25.8%) | 39.2% (38.1% to 40.2%) | 56.5% (55.5% to 57.5%) |

## Twin orders: 810, of 810 customers

27.3% (24.4% to 30.1%) came back. Saying that of every order would give a log loss of 0.586 (0.558 to 0.614).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.519 (0.471 to 0.563) | 0.624 (0.585 to 0.662) | 0.608 (0.561 to 0.656) | 8.7 (7.9 to 9.5) | -8.7 (-9.4 to -7.9) |
| GBM | 0.654 (0.617 to 0.689) | 0.663 (0.621 to 0.703) | 0.577 (0.533 to 0.622) | 7.1 (6.3 to 7.8) | -7.1 (-7.8 to -6.3) |
| Google | 0.616 (0.575 to 0.651) | 0.664 (0.622 to 0.704) | 0.623 (0.584 to 0.664) | 9.7 (8.5 to 11.2) | +9.2 (+7.6 to +10.8) |
| GBM + Google | 0.684 (0.648 to 0.717) | 0.674 (0.633 to 0.715) | 0.573 (0.531 to 0.618) | 7.7 (6.9 to 8.4) | -7.7 (-8.4 to -6.9) |
| GBM, same formula without Google | 0.654 (0.617 to 0.689) | 0.663 (0.621 to 0.703) | 0.584 (0.540 to 0.631) | 8.5 (7.7 to 9.2) | -8.5 (-9.2 to -7.7) |
| GBM, tables only | 0.519 (0.470 to 0.563) | 0.616 (0.576 to 0.656) | 0.614 (0.566 to 0.663) | 9.2 (8.4 to 9.9) | -9.2 (-9.9 to -8.4) |
| GBM told the facts by hand | 0.787 (0.761 to 0.811) | 0.714 (0.672 to 0.755) | 0.531 (0.496 to 0.568) | 2.0 (1.3 to 2.8) | -1.8 (-2.6 to -1.0) |
| Google, tables only | 0.514 (0.463 to 0.560) | 0.621 (0.580 to 0.661) | 0.607 (0.560 to 0.654) | 7.3 (6.5 to 8.3) | -6.6 (-7.4 to -5.7) |
| Average of GBM and Google | 0.674 (0.638 to 0.707) | 0.680 (0.639 to 0.720) | 0.548 (0.516 to 0.583) | 3.1 (2.4 to 4.2) | +1.0 (+0.0 to +2.1) |
| The product's past return rate | 0.473 (0.425 to 0.517) | 0.598 (0.558 to 0.637) | 0.619 (0.572 to 0.668) | 8.9 (8.1 to 9.7) | -8.9 (-9.7 to -8.1) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.790 (0.756 to 0.824) | 0.477 (0.442 to 0.514) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.135 (-0.160 to -0.114) | -0.039 (-0.058 to -0.021) | +0.032 (+0.022 to +0.042) |
| Regression minus Google | -0.097 (-0.147 to -0.047) | -0.040 (-0.083 to +0.002) | -0.015 (-0.065 to +0.039) |
| Regression minus GBM + Google | -0.165 (-0.192 to -0.141) | -0.050 (-0.071 to -0.030) | +0.035 (+0.025 to +0.045) |
| GBM minus Google | +0.038 (-0.003 to +0.081) | -0.001 (-0.038 to +0.038) | -0.046 (-0.091 to +0.001) |
| GBM minus GBM + Google | -0.029 (-0.035 to -0.024) | -0.011 (-0.015 to -0.008) | +0.003 (+0.001 to +0.006) |
| Google minus GBM + Google | -0.068 (-0.108 to -0.028) | -0.010 (-0.050 to +0.025) | +0.050 (+0.003 to +0.095) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.7% (8.3% to 10.6%) | 18.0% (16.0% to 19.6%) | 30.2% (28.0% to 32.3%) |
| GBM | 10.3% (9.3% to 11.5%) | 20.5% (18.9% to 22.0%) | 34.7% (32.5% to 36.5%) |
| Google | 7.6% (6.5% to 8.6%) | 16.2% (14.7% to 17.7%) | 30.6% (28.4% to 32.5%) |
| GBM + Google | 10.8% (9.7% to 12.0%) | 20.7% (19.1% to 22.0%) | 35.3% (33.7% to 37.4%) |
| GBM, same formula without Google | 10.3% (9.3% to 11.5%) | 20.5% (18.9% to 22.0%) | 34.7% (32.5% to 36.5%) |
| GBM, tables only | 9.4% (8.5% to 10.7%) | 17.6% (15.6% to 19.3%) | 29.7% (27.9% to 32.2%) |
| GBM told the facts by hand | 11.3% (10.4% to 12.5%) | 22.1% (20.9% to 23.5%) | 38.9% (37.3% to 40.7%) |
| Google, tables only | 8.0% (6.6% to 9.4%) | 17.0% (15.0% to 18.6%) | 31.7% (29.4% to 33.7%) |
| Average of GBM and Google | 11.4% (10.1% to 12.2%) | 19.2% (17.6% to 20.7%) | 33.1% (31.2% to 35.1%) |
| The product's past return rate | 8.7% (7.9% to 9.5%) | 16.3% (15.0% to 17.3%) | 30.4% (28.4% to 31.6%) |
| True odds (the ceiling) | 14.4% (13.8% to 15.0%) | 26.2% (25.2% to 27.2%) | 45.5% (44.2% to 46.8%) |

## Twins: 405 pairs, 327 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 327 | All pairs, 405 | The other customer told something that is no problem with this product, 212 | The other customer told only of something that is over, and said so, 58 | The other customer told only of somebody else's problem, 57 | The other customer told nothing on the subject, 78 |
|---|---|---|---|---|---|---|
| Regression | 52.3% (46.8% to 57.8%) | 49.6% (44.7% to 54.6%) | 51.9% (45.2% to 58.5%) | 56.9% (43.1% to 69.0%) | 49.1% (35.1% to 63.2%) | 38.5% (28.2% to 49.6%) |
| GBM | 78.0% (73.2% to 82.3%) | 72.4% (67.8% to 76.5%) | 76.4% (70.3% to 82.1%) | 79.3% (67.2% to 88.0%) | 82.5% (70.6% to 91.2%) | 48.7% (37.2% to 60.3%) |
| Google | 85.9% (81.8% to 89.6%) | 84.7% (80.9% to 88.1%) | 83.0% (77.4% to 88.2%) | 96.5% (88.3% to 100.0%) | 86.0% (74.7% to 94.7%) | 79.5% (69.2% to 87.2%) |
| GBM + Google | 83.8% (79.4% to 87.5%) | 80.2% (76.1% to 84.0%) | 82.5% (76.9% to 87.7%) | 82.8% (71.1% to 91.4%) | 89.5% (78.9% to 96.5%) | 65.4% (54.3% to 75.6%) |
| GBM, same formula without Google | 78.0% (73.2% to 82.3%) | 72.4% (67.8% to 76.5%) | 76.4% (70.3% to 82.1%) | 79.3% (67.2% to 88.0%) | 82.5% (70.6% to 91.2%) | 48.7% (37.2% to 60.3%) |
| GBM, tables only | 53.8% (48.3% to 59.2%) | 49.9% (44.9% to 54.8%) | 50.9% (43.9% to 57.6%) | 60.3% (46.6% to 72.4%) | 57.9% (43.9% to 71.9%) | 33.3% (23.1% to 44.4%) |
| GBM told the facts by hand | 94.8% (91.8% to 97.2%) | 93.8% (91.0% to 96.0%) | 99.1% (96.6% to 100.0%) | 75.9% (63.5% to 86.2%) | 98.2% (90.7% to 100.0%) | 89.7% (81.0% to 96.2%) |
| Google, tables only | 56.6% (50.8% to 62.1%) | 52.8% (47.6% to 58.0%) | 50.5% (43.4% to 57.1%) | 72.4% (59.8% to 84.5%) | 63.2% (49.1% to 75.4%) | 37.2% (26.9% to 48.7%) |
| Average of GBM and Google | 88.4% (84.5% to 91.7%) | 86.2% (82.5% to 89.4%) | 86.3% (81.0% to 91.0%) | 94.8% (85.9% to 100.0%) | 89.5% (78.9% to 96.5%) | 76.9% (66.4% to 85.9%) |
| The product's past return rate | 50.0% (44.6% to 55.4%) | 50.0% (45.1% to 54.9%) | 50.0% (43.3% to 56.7%) | 50.0% (37.5% to 62.5%) | 50.0% (37.4% to 62.6%) | 50.0% (39.2% to 60.8%) |
| True odds (the ceiling) | 97.2% (94.8% to 98.8%) | 97.5% (95.5% to 99.0%) | 98.1% (95.2% to 99.5%) | 98.3% (90.9% to 100.0%) | 93.0% (83.3% to 98.2%) | 98.7% (93.1% to 100.0%) |
| Google, no photos | 84.4% (80.1% to 88.1%) | 82.0% (77.9% to 85.4%) | 80.7% (74.8% to 85.9%) | 96.5% (88.3% to 100.0%) | 86.0% (74.7% to 94.7%) | 71.8% (61.0% to 82.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.3% (44.9% to 55.7%) | 50.4% (45.5% to 55.2%) |
| More returns refused | 49.9% (44.5% to 55.2%) | 50.0% (45.1% to 54.9%) |
| More text by the customer | 53.4% (47.9% to 58.9%) | 52.0% (47.1% to 56.8%) |
| More conversations | 51.8% (46.4% to 57.2%) | 49.8% (44.9% to 54.6%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 86 | 0.72 (0.57 to 0.83) | 0.75 (0.61 to 0.86) | 0.46 (0.27 to 0.63) | 0.76 (0.61 to 0.86) |
| Runs into something told in words only | 74 | 0.73 (0.57 to 0.84) | 0.75 (0.60 to 0.86) | 0.41 (0.18 to 0.60) | 0.75 (0.60 to 0.86) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 11 | 0.66 (0.08 to 0.94) | 0.75 (0.16 to 0.98) | 0.70 (0.06 to 0.97) | 0.72 (0.04 to 0.99) |
| Runs into something never told | 117 | 0.72 (0.61 to 0.81) | 0.73 (0.62 to 0.81) | 0.70 (0.58 to 0.79) | 0.73 (0.62 to 0.82) |
| Runs into nothing | 4,458 | 0.83 (0.82 to 0.84) | 0.83 (0.82 to 0.85) | 0.74 (0.73 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 388 | 0.86 (0.82 to 0.89) | 0.85 (0.81 to 0.89) | 0.73 (0.66 to 0.78) | 0.85 (0.81 to 0.88) |
| Last contact by email | 1,655 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| Last contact by chat | 1,143 | 0.80 (0.78 to 0.83) | 0.82 (0.79 to 0.84) | 0.74 (0.70 to 0.76) | 0.82 (0.79 to 0.84) |
| Last contact by phone | 1,863 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.73 to 0.78) | 0.85 (0.83 to 0.86) |
| 1 conversation | 804 | 0.77 (0.74 to 0.80) | 0.79 (0.76 to 0.82) | 0.74 (0.71 to 0.78) | 0.79 (0.76 to 0.82) |
| 2 or 3 conversations | 1,268 | 0.82 (0.80 to 0.84) | 0.82 (0.80 to 0.85) | 0.75 (0.72 to 0.78) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 1,312 | 0.82 (0.79 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.72 to 0.78) | 0.83 (0.81 to 0.85) |
| 8 or more conversations | 1,277 | 0.86 (0.84 to 0.88) | 0.87 (0.85 to 0.89) | 0.77 (0.74 to 0.79) | 0.87 (0.85 to 0.89) |
| Was denied a return before | 915 | 0.84 (0.81 to 0.86) | 0.85 (0.82 to 0.87) | 0.74 (0.70 to 0.78) | 0.85 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 16 | 0.79 (0.44 to 0.94) | 0.82 (0.42 to 0.96) | 0.56 (-0.02 to 0.89) | 0.82 (0.45 to 0.97) |
| Never denied a return | 3,746 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 963 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.86) | 0.76 (0.73 to 0.79) | 0.84 (0.82 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 7 | 0.54 | 0.57 | 0.75 | 0.54 |
| No approved return left unsent | 3,698 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.84) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 583 | 0.76 (0.71 to 0.79) | 0.76 (0.72 to 0.80) | 0.70 (0.65 to 0.74) | 0.76 (0.72 to 0.80) |
| Customer for a year or more | 4,078 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 287 | 0.72 (0.65 to 0.78) | 0.76 (0.70 to 0.81) | 0.63 (0.55 to 0.70) | 0.76 (0.70 to 0.81) |
| On sale for 3 months or more | 4,374 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 2,886 | 0.81 (0.79 to 0.83) | 0.82 (0.81 to 0.84) | 0.74 (0.73 to 0.76) | 0.82 (0.81 to 0.84) |
| At least one photo | 1,775 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.76 (0.74 to 0.78) | 0.85 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 372 | 75.8% (71.0% to 80.2%) | 306 | 86.9% (82.7% to 90.5%) | 80.1% (75.2% to 84.3%) |
| told by photo only | 84 | 41.7% (31.7% to 52.4%) | 83 | 75.9% (65.7% to 84.3%) | 43.4% (32.5% to 54.2%) |
| told in words and by photo (few) | 27 | 81.5% (63.1% to 92.9%) | 16 | 87.5% (64.0% to 100.0%) | 75.0% (50.0% to 93.8%) |
| never told | 113 | 2.6% (0.0% to 7.5%) | 0 | - | - |
| told less than 3 months ago | 40 | 67.5% (51.8% to 81.0%) | 19 | 100.0% (83.2% to 100.0%) | 79.0% (56.7% to 94.7%) |
| told 3 to 12 months ago | 109 | 74.3% (65.1% to 82.4%) | 91 | 87.9% (79.6% to 94.5%) | 70.3% (60.3% to 79.1%) |
| told 1 to 2 years ago | 113 | 69.0% (60.0% to 77.0%) | 97 | 85.6% (77.2% to 91.8%) | 81.4% (72.6% to 88.7%) |
| told more than 2 years ago | 221 | 69.2% (62.7% to 75.2%) | 198 | 81.3% (75.3% to 86.9%) | 68.2% (61.4% to 74.8%) |
| told by email | 191 | 66.5% (59.2% to 72.8%) | 167 | 82.6% (76.2% to 88.0%) | 68.9% (61.5% to 76.0%) |
| told by chat | 133 | 69.2% (60.7% to 77.4%) | 105 | 83.8% (75.6% to 90.5%) | 67.6% (58.2% to 76.2%) |
| told by phone | 159 | 75.5% (68.2% to 81.8%) | 133 | 88.0% (81.3% to 94.0%) | 80.5% (72.9% to 86.5%) |
| told no fact while being denied a return | 462 | 69.9% (65.5% to 74.2%) | 385 | 85.5% (81.6% to 88.8%) | 72.0% (67.3% to 76.6%) |
| told a fact while being denied a return (few) | 21 | 76.2% (54.9% to 95.2%) | 20 | 70.0% (48.1% to 90.0%) | 80.0% (58.4% to 95.0%) |
| told no fact about a return approved but never sent | 475 | 70.3% (66.0% to 74.3%) | 401 | 84.8% (80.9% to 88.0%) | 72.3% (67.7% to 76.5%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 75 | 70.7% (59.6% to 81.3%) | 65 | 86.2% (75.7% to 93.8%) | 73.9% (62.1% to 83.1%) |
| 2 or 3 conversations | 163 | 74.2% (67.0% to 81.0%) | 150 | 83.3% (76.5% to 88.7%) | 70.7% (62.9% to 78.7%) |
| 4 to 7 conversations | 146 | 68.5% (60.5% to 75.9%) | 121 | 86.0% (78.6% to 91.0%) | 81.0% (73.1% to 87.6%) |
| 8 or more conversations | 99 | 65.7% (55.6% to 75.5%) | 69 | 84.1% (73.7% to 92.8%) | 59.4% (47.6% to 71.0%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall | 38 | 60.5% (43.6% to 78.4%) | 27 | 77.8% (59.2% to 92.6%) | 66.7% (47.8% to 85.2%) | 26 | 0.0% (0.0% to 13.8%) |
| petite | 36 | 58.3% (41.7% to 74.3%) | 27 | 85.2% (67.5% to 96.3%) | 63.0% (44.2% to 81.5%) | 43 | 7.0% (0.0% to 18.6%) |
| orders_to_compare | 35 | 8.6% (0.0% to 22.4%) | 23 | 60.9% (40.8% to 82.6%) | 82.6% (62.9% to 95.7%) | 71 | 1.4% (0.0% to 7.6%) |
| iphone_home (few) | 29 | 72.4% (54.3% to 89.7%) | 27 | 92.6% (76.6% to 100.0%) | 96.3% (81.7% to 100.0%) | 42 | 0.0% (0.0% to 8.4%) |
| hates_assembly (few) | 23 | 43.5% (21.7% to 65.2%) | 22 | 68.2% (47.3% to 86.4%) | 54.5% (31.8% to 73.1%) | 5 | 0.0% |
| hates_synthetics (few) | 22 | 72.7% (51.5% to 90.5%) | 19 | 94.7% (75.4% to 100.0%) | 89.5% (68.6% to 100.0%) | 61 | 3.3% (0.0% to 11.3%) |
| no_apps (few) | 21 | 95.2% (77.3% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 95.2% (77.3% to 100.0%) | 10 | 0.0% (0.0% to 27.8%) |
| wide_feet (few) | 21 | 100.0% (84.5% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 76.5% (52.7% to 94.1%) | 21 | 4.8% (0.0% to 22.7%) |
| android_home (few) | 20 | 90.0% (69.9% to 100.0%) | 18 | 94.4% (74.2% to 100.0%) | 100.0% (82.4% to 100.0%) | 32 | 0.0% (0.0% to 10.7%) |
| wool_itch (few) | 18 | 100.0% (82.4% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 40 | 0.0% (0.0% to 8.8%) |
| low_sugar (few) | 15 | 86.7% (62.1% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 63.6% (35.4% to 90.9%) | 10 | 0.0% (0.0% to 27.8%) |
| no_drilling (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 76.9% (49.7% to 100.0%) | 15 | 0.0% (0.0% to 20.4%) |
| sleeps_hot (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 76.9% (49.7% to 100.0%) | 9 | 11.1% |
| tiny_counter (few) | 13 | 76.9% (49.7% to 100.0%) | 13 | 76.9% (49.7% to 100.0%) | 53.8% (23.1% to 76.9%) | 19 | 0.0% (0.0% to 16.8%) |
| vegan (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 100.0% | 100.0% | 20 | 15.0% (0.0% to 36.0%) |
| between_sizes (few) | 12 | 66.7% (39.1% to 91.7%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 42 | 11.9% (2.4% to 25.0%) |
| helps_parent (few) | 12 | 8.3% (0.0% to 35.4%) | 10 | 50.0% (20.0% to 80.0%) | 50.0% (20.0% to 80.0%) | 26 | 0.0% (0.0% to 13.8%) |
| induction_hob (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 60.0% (30.0% to 90.0%) | 14 | 0.0% (0.0% to 22.8%) |
| nickel_allergy (few) | 10 | 90.0% (59.6% to 100.0%) | 8 | 87.5% | 50.0% | 7 | 0.0% |
| fragrance_sensitive (few) | 9 | 100.0% | 7 | 100.0% | 57.1% | 12 | 0.0% (0.0% to 25.9%) |
| no_plastic_food (few) | 9 | 100.0% | 9 | 88.9% | 77.8% | 7 | 0.0% |
| partner_vetoes (few) | 9 | 44.4% | 4 | 100.0% | 50.0% | 32 | 0.0% (0.0% to 11.7%) |
| small_hands (few) | 9 | 66.7% | 9 | 77.8% | 55.6% | 4 | 0.0% |
| big_dog (few) | 8 | 100.0% | 7 | 71.4% | 57.1% | 8 | 0.0% |
| no_outdoor_space (few) | 8 | 100.0% | 5 | 100.0% | 80.0% | 9 | 0.0% |
| one_event (few) | 8 | 12.5% | 8 | 87.5% | 50.0% | 16 | 0.0% (0.0% to 22.8%) |
| back_injury (few) | 6 | 100.0% | 5 | 80.0% | 60.0% | 9 | 11.1% |
| old_wiring (few) | 6 | 33.3% | 6 | 66.7% | 66.7% | 5 | 0.0% |
| gluten_free (few) | 5 | 100.0% | 4 | 100.0% | 75.0% | 10 | 0.0% (0.0% to 27.8%) |
| heavy_chewer (few) | 5 | 80.0% | 5 | 100.0% | 40.0% | 8 | 12.5% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 10 | 0.0% (0.0% to 27.8%) |
| mouthing_toddler (few) | 4 | 0.0% | 4 | 75.0% | 75.0% | 8 | 0.0% |
| narrow_feet (few) | 4 | 75.0% | 4 | 75.0% | 25.0% | 16 | 0.0% (0.0% to 19.4%) |
| picky_cat (few) | 4 | 75.0% | 4 | 75.0% | 100.0% | 8 | 12.5% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 11 | 9.1% (0.0% to 37.7%) |
| weak_wifi (few) | 3 | 100.0% | 3 | 66.7% | 100.0% | 3 | 0.0% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 5 | 20.0% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| noise_sensitive (few) | 2 | 50.0% | 2 | 50.0% | 0.0% | 11 | 0.0% (0.0% to 25.9%) |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 4 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 4 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 4 | 25.0% |
| latex_allergy (few) | 0 | - | 0 | - | - | 2 | 50.0% |
| wrist_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 4,440 | 78 | 0.953 (0.930 to 0.971) | 61.5% (50.0% to 72.2%) | 0.9% (0.6% to 1.2%) |
| twins | 810 | 405 | 0.922 (0.902 to 0.939) | 71.9% (67.2% to 76.0%) | 3.0% (1.5% to 5.1%) |

### What the photos add

Everyday orders with a photo in view, 1,775: ranking score 0.763 (0.739 to 0.784) with photos, 0.773 (0.750 to 0.794) without, difference -0.010 (-0.018 to -0.003).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 306 | 86.9% (82.7% to 90.5%) | 87.2% (83.0% to 90.8%) | -0.3 (-1.8 to +1.1) |
| told by photo only | 83 | 75.9% (65.7% to 84.3%) | 61.5% (50.6% to 72.3%) | +14.5 (+5.5 to +24.1) |
| told in words and by photo (few) | 16 | 87.5% (64.0% to 100.0%) | 87.5% (64.0% to 100.0%) | +0.0 (-21.3 to +21.3) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 115 | 78 | -0.02 (-0.17 to +0.12) | +0.05 (-0.07 to +0.17) | +0.00 (-0.12 to +0.12) |
| twins, over or somebody else's, against all others | 115 | 290 | -0.15 (-0.28 to -0.03) | -0.03 (-0.13 to +0.07) | -0.07 (-0.17 to +0.02) |
| twins, over | 58 | 78 | -0.10 (-0.27 to +0.08) | +0.05 (-0.09 to +0.18) | -0.03 (-0.16 to +0.09) |
| twins, somebody else's | 57 | 78 | +0.06 (-0.13 to +0.26) | +0.05 (-0.11 to +0.20) | +0.04 (-0.12 to +0.19) |
| twins, no problem with this product | 212 | 78 | +0.18 (+0.05 to +0.33) | +0.11 (+0.01 to +0.24) | +0.10 (-0.01 to +0.23) |
| everyday, any | 359 | 3890 | +0.08 (+0.00 to +0.16) | +0.03 (-0.04 to +0.09) | +0.03 (-0.04 to +0.09) |
| everyday, over | 12 | 3890 | -0.09 (-0.45 to +0.30) | +0.14 (-0.12 to +0.43) | +0.05 (-0.21 to +0.33) |
| everyday, no problem with this product | 349 | 3890 | +0.09 (+0.01 to +0.17) | +0.03 (-0.04 to +0.09) | +0.03 (-0.04 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 5,471 | 0 | 0 | 37,910,495 | 5,236 | 41,484 | 0.63 |
| test | tables | 5,472 | 0 | 0 | 22,750,414 | 3,261 | 24,889 | 0.48 |
| test | no_photos | 2,092 | 0 | 0 | 19,100,480 | 7,871 | 39,844 | 0.58 |
| past | messy | 2,793 | 0 | 0 | 11,840,975 | 3,178 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K5DQ9X3Y89W | Electric Kettle, 1.7 L | 7% | 10% | 48% | 11% | 23% | no |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 21% | 26% | no |
| Twins: told something that is no problem with this product | K764Y9D7ES7 | Compact Digital Camera, 20 MP | 15% | 14% | 22% | 14% | 8% | no |
| Twins: told only old news or somebody else's problem | KCYRKDWVQAG | Cast Iron Skillet, 12 in | 10% | 8% | 15% | 8% | 4% | no |
| Twins: told nothing on the subject | KN9SJPDGXPC | Metal Platform Bed Frame, Full | 9% | 10% | 16% | 10% | 6% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 30% | 70% | yes |
| Everyday: runs into something a photo showed | KCP9WZ9Y36A | Women's Single-Breasted Blazer | 28% | 29% | 36% | 27% | 40% | yes |
| Everyday: runs into something never told | KKQC7228WK5 | Action Camera, 4K60, Waterproof | 19% | 21% | 27% | 20% | 64% | no |
| Everyday: a false lead | K5W7FSE6XD8 | Women's Tall Long Sleeve Tee | 24% | 19% | 13% | 17% | 10% | no |
| Everyday: runs into nothing and came back | K7B67PMJC46 | Doorway Pull-Up Bar | 14% | 16% | 20% | 15% | 85% | yes |
| Everyday: runs into nothing and was kept | K96B5HNNYNM | Fashion Watch, Rose Gold Tone | 8% | 6% | 11% | 6% | 5% | no |
| All test orders: the customer told a fact while being denied a return | KX2XHACWW5G | Laundry Detergent Sheets, 120 Loads | 5% | 5% | 21% | 6% | 8% | no |
