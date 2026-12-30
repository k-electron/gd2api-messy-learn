# Report: live-test

> **PROVISIONAL: 5,410 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 2,762 of 9,410 past orders.**

Made 2026-12-30 03:49 UTC from 5,410 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.083 (-0.094 to -0.073), n = 4,607 of 2,564 customers<br>What M1 can show is limited: 86 of these orders (1.9% (1.5% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.009 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.093 to -0.071), n = 4,607 of 2,564 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.002 (-0.003 to -0.001), n = 4,607 of 2,564 customers<br>With doubt about the formula's weights: -0.002 (-0.009 to +0.005). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.026 (-0.033 to -0.019), n = 4,607 of 2,564 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.9% (81.7% to 89.6%), n = 326<br>Google minus GBM, hard twins: right twins +7.7 (+2.1 to +13.2) points, n = 326<br>Hard pairs whose other customer told of something harmless here, 211: Google 82.9% (77.3% to 87.7%), GBM 76.8% (70.6% to 82.5%).<br>Hard pairs whose other customer told of something over, and said so, 58: Google 96.5% (88.3% to 100.0%), GBM 79.3% (67.2% to 89.7%).<br>Of these, an agent answered that it does not stand in the way, 33: Google 93.9% (80.4% to 100.0%), GBM 72.7% (55.8% to 87.9%).<br>Of these, an agent did not answer that it does not stand in the way (few), 25: Google 100.0% (86.7% to 100.0%), GBM 88.0% (70.0% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 57: Google 86.0% (74.7% to 94.7%), GBM 82.5% (70.6% to 91.2%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (2.9 to 3.8) points, n = 4,607 of 2,564 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+2.9 to +3.8) points, n = 4,607 of 2,564 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 77.5% (64.1% to 89.8%), n = 49<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 67.3% (53.1% to 79.6%), n = 49<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +10.2 (-0.1 to +20.6) points, n = 49<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 49 pairs: 77.5% (64.1% to 89.8%) with photos, 67.3% (53.1% to 79.6%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 28 pairs (few) remain without the 21 in which a customer's words describe another view than the picture: 75.0% (56.6% to 89.3%) with photos, 64.3% (45.8% to 82.1%) without. The photos move Google from the wrong customer to the right one in 4 pairs and from the right one to the wrong one in 1.<br>All 55 hard pairs told by photo only: 80.0% (67.6% to 89.1%) with photos, 70.9% (57.9% to 81.8%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.5% (42.4% to 67.8%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.049 (-0.191 to 0.098), n = 75 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.001 to +0.004), n = 4,607 of 2,564 customers<br>The gain is too small to matter. |

## Everyday orders: 4,607, of 2,564 customers

Orders of one customer are alike, so they tell as much as 3,531 independent orders would about the true odds, and as 4,517 about what came back.

13.8% (12.8% to 14.8%) came back. Saying that of every order would give a log loss of 0.401 (0.382 to 0.419).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.823 (0.812 to 0.834) | 0.748 (0.727 to 0.767) | 0.352 (0.335 to 0.369) | 0.3 (0.2 to 0.7) | +0.3 (-0.1 to +0.7) |
| GBM | 0.834 (0.823 to 0.845) | 0.751 (0.731 to 0.770) | 0.351 (0.334 to 0.369) | 0.4 (0.2 to 0.8) | +0.2 (-0.2 to +0.5) |
| Google | 0.750 (0.735 to 0.765) | 0.724 (0.703 to 0.745) | 0.371 (0.354 to 0.388) | 3.4 (2.9 to 3.8) | +3.4 (+2.9 to +3.8) |
| GBM + Google | 0.832 (0.821 to 0.843) | 0.751 (0.730 to 0.770) | 0.351 (0.334 to 0.369) | 0.7 (0.4 to 1.1) | -0.6 (-1.0 to -0.3) |
| GBM, same formula without Google | 0.834 (0.823 to 0.845) | 0.751 (0.731 to 0.770) | 0.351 (0.334 to 0.369) | 0.8 (0.5 to 1.2) | -0.7 (-1.1 to -0.4) |
| GBM, tables only | 0.833 (0.822 to 0.843) | 0.748 (0.728 to 0.767) | 0.352 (0.336 to 0.370) | 0.4 (0.3 to 0.8) | +0.3 (-0.1 to +0.7) |
| GBM told the facts by hand | 0.836 (0.824 to 0.846) | 0.755 (0.735 to 0.775) | 0.348 (0.331 to 0.366) | 0.4 (0.3 to 0.8) | +0.2 (-0.2 to +0.5) |
| Google, tables only | 0.776 (0.762 to 0.789) | 0.729 (0.707 to 0.749) | 0.362 (0.344 to 0.379) | 1.3 (1.0 to 1.7) | +1.1 (+0.7 to +1.5) |
| Average of GBM and Google | 0.808 (0.795 to 0.820) | 0.742 (0.721 to 0.762) | 0.356 (0.339 to 0.373) | 1.8 (1.4 to 2.1) | +1.8 (+1.4 to +2.1) |
| The product's past return rate | 0.761 (0.746 to 0.774) | 0.725 (0.703 to 0.745) | 0.362 (0.344 to 0.380) | 0.4 (0.2 to 0.8) | +0.2 (-0.2 to +0.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.790 to 0.827) | 0.313 (0.296 to 0.331) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.014 to -0.007) | -0.003 (-0.007 to +0.001) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.062 to +0.084) | +0.023 (+0.013 to +0.034) | -0.018 (-0.024 to -0.013) |
| Regression minus GBM + Google | -0.009 (-0.013 to -0.004) | -0.003 (-0.007 to +0.001) | +0.001 (-0.002 to +0.003) |
| GBM minus Google | +0.083 (+0.073 to +0.094) | +0.026 (+0.017 to +0.037) | -0.020 (-0.025 to -0.014) |
| GBM minus GBM + Google | +0.002 (+0.001 to +0.003) | +0.000 (-0.001 to +0.002) | -0.001 (-0.002 to +0.000) |
| Google minus GBM + Google | -0.081 (-0.092 to -0.070) | -0.026 (-0.037 to -0.016) | +0.019 (+0.013 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.7% (14.6% to 16.6%) | 27.8% (26.6% to 29.2%) | 46.0% (44.5% to 47.5%) |
| GBM | 16.1% (15.1% to 17.1%) | 28.6% (27.3% to 29.9%) | 47.0% (45.5% to 48.4%) |
| Google | 13.9% (12.9% to 15.1%) | 25.9% (24.5% to 27.3%) | 43.1% (41.6% to 44.7%) |
| GBM + Google | 15.9% (14.8% to 17.0%) | 28.5% (27.1% to 29.7%) | 47.3% (45.9% to 48.6%) |
| GBM, same formula without Google | 16.1% (15.1% to 17.1%) | 28.6% (27.3% to 29.9%) | 47.0% (45.5% to 48.4%) |
| GBM, tables only | 16.0% (14.8% to 16.9%) | 28.0% (26.7% to 29.2%) | 46.6% (45.1% to 48.0%) |
| GBM told the facts by hand | 16.6% (15.6% to 17.6%) | 28.8% (27.6% to 30.1%) | 47.3% (45.9% to 48.8%) |
| Google, tables only | 15.1% (14.0% to 16.0%) | 26.1% (24.8% to 27.4%) | 43.9% (42.5% to 45.5%) |
| Average of GBM and Google | 15.7% (14.7% to 16.8%) | 26.9% (25.7% to 28.4%) | 45.8% (44.3% to 47.3%) |
| The product's past return rate | 13.1% (12.0% to 14.3%) | 23.6% (22.4% to 25.0%) | 42.5% (41.0% to 44.1%) |
| True odds (the ceiling) | 25.2% (24.5% to 25.9%) | 39.3% (38.2% to 40.2%) | 56.6% (55.5% to 57.5%) |

## Twin orders: 803, of 803 customers

27.4% (24.6% to 30.3%) came back. Saying that of every order would give a log loss of 0.587 (0.560 to 0.615).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.514 (0.466 to 0.559) | 0.624 (0.583 to 0.663) | 0.609 (0.561 to 0.659) | 8.7 (8.0 to 9.5) | -8.7 (-9.5 to -7.9) |
| GBM | 0.652 (0.614 to 0.688) | 0.663 (0.621 to 0.704) | 0.578 (0.534 to 0.624) | 7.1 (6.4 to 7.9) | -7.1 (-7.9 to -6.4) |
| Google | 0.615 (0.577 to 0.653) | 0.665 (0.625 to 0.704) | 0.623 (0.584 to 0.663) | 9.7 (8.5 to 11.2) | +9.2 (+7.6 to +10.8) |
| GBM + Google | 0.663 (0.626 to 0.698) | 0.667 (0.625 to 0.709) | 0.580 (0.536 to 0.627) | 8.0 (7.3 to 8.8) | -8.0 (-8.8 to -7.3) |
| GBM, same formula without Google | 0.652 (0.614 to 0.688) | 0.663 (0.621 to 0.704) | 0.585 (0.539 to 0.633) | 8.5 (7.8 to 9.3) | -8.5 (-9.3 to -7.8) |
| GBM, tables only | 0.514 (0.466 to 0.559) | 0.616 (0.574 to 0.656) | 0.615 (0.565 to 0.666) | 9.2 (8.5 to 9.9) | -9.2 (-9.9 to -8.4) |
| GBM told the facts by hand | 0.786 (0.760 to 0.810) | 0.714 (0.671 to 0.756) | 0.532 (0.495 to 0.571) | 1.9 (1.3 to 2.8) | -1.8 (-2.7 to -1.1) |
| Google, tables only | 0.509 (0.457 to 0.555) | 0.622 (0.581 to 0.662) | 0.607 (0.560 to 0.656) | 7.3 (6.4 to 8.3) | -6.6 (-7.4 to -5.7) |
| Average of GBM and Google | 0.673 (0.636 to 0.707) | 0.682 (0.641 to 0.723) | 0.548 (0.515 to 0.583) | 3.1 (2.4 to 4.2) | +1.1 (-0.0 to +2.1) |
| The product's past return rate | 0.468 (0.420 to 0.513) | 0.598 (0.556 to 0.638) | 0.621 (0.571 to 0.669) | 8.9 (8.1 to 9.7) | -8.9 (-9.7 to -8.1) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.790 (0.753 to 0.826) | 0.478 (0.442 to 0.517) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.138 (-0.161 to -0.117) | -0.039 (-0.058 to -0.019) | +0.032 (+0.021 to +0.042) |
| Regression minus Google | -0.101 (-0.154 to -0.050) | -0.042 (-0.086 to +0.004) | -0.014 (-0.066 to +0.038) |
| Regression minus GBM + Google | -0.149 (-0.174 to -0.126) | -0.043 (-0.064 to -0.022) | +0.029 (+0.018 to +0.040) |
| GBM minus Google | +0.037 (-0.007 to +0.080) | -0.003 (-0.042 to +0.036) | -0.046 (-0.092 to +0.001) |
| GBM minus GBM + Google | -0.011 (-0.017 to -0.005) | -0.004 (-0.010 to +0.001) | -0.003 (-0.006 to +0.000) |
| Google minus GBM + Google | -0.048 (-0.092 to -0.003) | -0.002 (-0.043 to +0.040) | +0.043 (-0.005 to +0.091) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.7% (8.3% to 10.6%) | 18.0% (16.0% to 19.6%) | 30.0% (28.0% to 32.1%) |
| GBM | 10.2% (9.3% to 11.5%) | 20.4% (18.9% to 21.9%) | 34.7% (32.5% to 36.5%) |
| Google | 7.6% (6.4% to 8.6%) | 16.3% (14.5% to 17.8%) | 30.5% (28.5% to 32.6%) |
| GBM + Google | 10.6% (9.7% to 11.9%) | 20.5% (18.7% to 21.8%) | 35.5% (33.4% to 37.3%) |
| GBM, same formula without Google | 10.2% (9.3% to 11.5%) | 20.4% (18.9% to 21.9%) | 34.7% (32.5% to 36.5%) |
| GBM, tables only | 9.4% (8.3% to 10.8%) | 17.7% (15.6% to 19.3%) | 29.7% (27.8% to 32.2%) |
| GBM told the facts by hand | 11.3% (10.4% to 12.5%) | 22.0% (20.8% to 23.5%) | 38.8% (37.2% to 40.7%) |
| Google, tables only | 7.9% (6.7% to 9.5%) | 16.9% (15.1% to 18.5%) | 31.6% (29.4% to 33.5%) |
| Average of GBM and Google | 11.3% (10.1% to 12.2%) | 19.2% (17.7% to 20.8%) | 33.2% (31.2% to 35.1%) |
| The product's past return rate | 8.6% (7.9% to 9.5%) | 16.2% (15.0% to 17.2%) | 30.2% (28.3% to 31.5%) |
| True odds (the ceiling) | 14.3% (13.7% to 15.0%) | 26.1% (25.2% to 27.1%) | 45.4% (44.1% to 46.8%) |

## Twins: 401 pairs, 326 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 326 | All pairs, 401 | The other customer told something that is no problem with this product, 211 | The other customer told only of something that is over, and said so, 58 | The other customer told only of somebody else's problem, 57 | The other customer told nothing on the subject, 75 |
|---|---|---|---|---|---|---|
| Regression | 52.4% (47.0% to 57.8%) | 49.9% (45.0% to 54.9%) | 52.1% (45.4% to 58.8%) | 56.9% (43.1% to 69.0%) | 49.1% (35.1% to 63.2%) | 38.7% (28.0% to 50.0%) |
| GBM | 78.2% (73.4% to 82.5%) | 72.8% (68.3% to 77.1%) | 76.8% (70.6% to 82.0%) | 79.3% (67.2% to 88.0%) | 82.5% (70.6% to 91.2%) | 49.3% (37.3% to 60.4%) |
| Google | 85.9% (81.7% to 89.6%) | 84.8% (80.9% to 88.3%) | 82.9% (77.3% to 87.7%) | 96.5% (88.3% to 100.0%) | 86.0% (74.7% to 94.7%) | 80.0% (69.6% to 89.3%) |
| GBM + Google | 81.6% (77.0% to 85.6%) | 77.3% (73.0% to 81.1%) | 81.0% (75.2% to 85.8%) | 79.3% (67.2% to 88.0%) | 86.0% (74.7% to 94.7%) | 58.7% (46.7% to 69.3%) |
| GBM, same formula without Google | 78.2% (73.4% to 82.5%) | 72.8% (68.3% to 77.1%) | 76.8% (70.6% to 82.0%) | 79.3% (67.2% to 88.0%) | 82.5% (70.6% to 91.2%) | 49.3% (37.3% to 60.4%) |
| GBM, tables only | 54.0% (48.6% to 59.5%) | 50.1% (45.1% to 55.0%) | 51.2% (44.5% to 57.9%) | 60.3% (46.6% to 72.4%) | 57.9% (43.9% to 71.9%) | 33.3% (22.7% to 44.6%) |
| GBM told the facts by hand | 94.8% (91.8% to 96.9%) | 93.8% (91.0% to 96.0%) | 99.1% (96.6% to 100.0%) | 75.9% (63.5% to 86.2%) | 98.2% (90.7% to 100.0%) | 89.3% (80.3% to 96.0%) |
| Google, tables only | 56.8% (51.2% to 62.3%) | 53.1% (48.1% to 58.0%) | 50.7% (43.6% to 57.4%) | 72.4% (59.8% to 84.5%) | 63.2% (49.1% to 75.4%) | 37.3% (26.7% to 48.6%) |
| Average of GBM and Google | 88.3% (84.4% to 91.7%) | 86.3% (82.6% to 89.5%) | 86.3% (81.0% to 90.5%) | 94.8% (85.9% to 100.0%) | 89.5% (78.9% to 96.5%) | 77.3% (66.7% to 85.4%) |
| The product's past return rate | 50.0% (44.6% to 55.4%) | 50.0% (45.1% to 54.9%) | 50.0% (43.3% to 56.7%) | 50.0% (37.5% to 62.5%) | 50.0% (37.4% to 62.6%) | 50.0% (39.0% to 61.0%) |
| True odds (the ceiling) | 97.2% (94.8% to 98.8%) | 97.5% (95.5% to 98.8%) | 98.1% (95.2% to 99.5%) | 98.3% (90.9% to 100.0%) | 93.0% (83.3% to 98.2%) | 98.7% (92.8% to 100.0%) |
| Google, no photos | 84.4% (80.0% to 88.3%) | 81.8% (77.7% to 85.5%) | 80.6% (74.7% to 85.8%) | 96.5% (88.3% to 100.0%) | 86.0% (74.7% to 94.7%) | 70.7% (59.6% to 80.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.3% (44.9% to 55.7%) | 50.4% (45.5% to 55.2%) |
| More returns refused | 49.9% (44.5% to 55.2%) | 50.0% (45.1% to 54.9%) |
| More text by the customer | 53.5% (48.1% to 58.9%) | 51.9% (47.0% to 56.7%) |
| More conversations | 51.8% (46.4% to 57.2%) | 49.9% (45.0% to 54.8%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 86 | 0.72 (0.57 to 0.83) | 0.75 (0.61 to 0.86) | 0.46 (0.27 to 0.63) | 0.74 (0.59 to 0.85) |
| Runs into something told in words only | 74 | 0.73 (0.57 to 0.84) | 0.75 (0.60 to 0.86) | 0.41 (0.18 to 0.60) | 0.74 (0.58 to 0.85) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 11 | 0.66 (0.08 to 0.94) | 0.75 (0.16 to 0.98) | 0.70 (0.06 to 0.97) | 0.71 (0.09 to 0.96) |
| Runs into something never told | 113 | 0.71 (0.59 to 0.80) | 0.72 (0.61 to 0.81) | 0.69 (0.58 to 0.79) | 0.71 (0.59 to 0.80) |
| Runs into nothing | 4,408 | 0.83 (0.82 to 0.84) | 0.83 (0.82 to 0.85) | 0.74 (0.73 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 382 | 0.86 (0.82 to 0.89) | 0.85 (0.81 to 0.89) | 0.73 (0.66 to 0.78) | 0.85 (0.81 to 0.88) |
| Last contact by email | 1,632 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by chat | 1,136 | 0.80 (0.78 to 0.83) | 0.82 (0.79 to 0.84) | 0.74 (0.70 to 0.77) | 0.82 (0.79 to 0.84) |
| Last contact by phone | 1,839 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.73 to 0.78) | 0.84 (0.83 to 0.86) |
| 1 conversation | 795 | 0.77 (0.74 to 0.80) | 0.79 (0.75 to 0.82) | 0.74 (0.71 to 0.77) | 0.78 (0.75 to 0.81) |
| 2 or 3 conversations | 1,253 | 0.82 (0.80 to 0.84) | 0.82 (0.80 to 0.85) | 0.75 (0.72 to 0.78) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 1,295 | 0.82 (0.79 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| 8 or more conversations | 1,264 | 0.86 (0.85 to 0.88) | 0.87 (0.85 to 0.89) | 0.77 (0.74 to 0.80) | 0.87 (0.85 to 0.89) |
| Was denied a return before | 906 | 0.84 (0.81 to 0.86) | 0.85 (0.82 to 0.87) | 0.74 (0.70 to 0.78) | 0.85 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 16 | 0.79 (0.44 to 0.94) | 0.82 (0.42 to 0.96) | 0.56 (-0.02 to 0.89) | 0.82 (0.45 to 0.95) |
| Never denied a return | 3,701 | 0.82 (0.80 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.81 to 0.84) |
| Had an approved return that was never sent | 954 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.86) | 0.76 (0.72 to 0.79) | 0.84 (0.81 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 7 | 0.54 | 0.57 | 0.75 | 0.54 |
| No approved return left unsent | 3,653 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 578 | 0.75 (0.71 to 0.79) | 0.76 (0.72 to 0.80) | 0.69 (0.64 to 0.74) | 0.76 (0.71 to 0.80) |
| Customer for a year or more | 4,029 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 281 | 0.72 (0.65 to 0.78) | 0.76 (0.70 to 0.81) | 0.62 (0.54 to 0.69) | 0.76 (0.70 to 0.81) |
| On sale for 3 months or more | 4,326 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| No photo in any conversation | 2,850 | 0.81 (0.79 to 0.82) | 0.82 (0.81 to 0.84) | 0.74 (0.72 to 0.76) | 0.82 (0.80 to 0.83) |
| At least one photo | 1,757 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.76 (0.74 to 0.79) | 0.85 (0.83 to 0.86) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 371 | 75.7% (71.1% to 80.2%) | 305 | 86.9% (82.6% to 90.8%) | 80.3% (75.5% to 84.9%) |
| told by photo only | 82 | 41.5% (30.5% to 52.4%) | 81 | 76.5% (66.2% to 85.2%) | 44.4% (33.3% to 55.3%) |
| told in words and by photo (few) | 26 | 80.8% (61.9% to 96.0%) | 15 | 86.7% (62.1% to 100.0%) | 73.3% (48.0% to 93.3%) |
| never told | 109 | 2.8% (0.0% to 7.8%) | 0 | - | - |
| told less than 3 months ago | 39 | 66.7% (50.8% to 80.5%) | 18 | 100.0% (82.4% to 100.0%) | 77.8% (54.8% to 94.4%) |
| told 3 to 12 months ago | 109 | 74.3% (65.1% to 82.4%) | 91 | 87.9% (79.6% to 94.5%) | 70.3% (60.3% to 79.1%) |
| told 1 to 2 years ago | 112 | 68.8% (59.7% to 76.8%) | 96 | 85.4% (77.0% to 92.7%) | 82.3% (73.5% to 89.6%) |
| told more than 2 years ago | 219 | 69.4% (63.0% to 75.4%) | 196 | 81.6% (75.6% to 86.8%) | 68.9% (62.1% to 75.5%) |
| told by email | 190 | 66.8% (59.5% to 73.2%) | 166 | 83.1% (76.7% to 89.2%) | 69.3% (61.9% to 75.9%) |
| told by chat | 131 | 68.7% (60.0% to 77.7%) | 103 | 83.5% (75.1% to 90.3%) | 68.0% (58.4% to 76.7%) |
| told by phone | 158 | 75.3% (68.0% to 82.3%) | 132 | 87.9% (81.2% to 93.2%) | 81.1% (73.5% to 87.9%) |
| told no fact while being denied a return | 458 | 69.9% (65.3% to 74.2%) | 381 | 85.6% (81.7% to 89.0%) | 72.4% (67.8% to 76.9%) |
| told a fact while being denied a return (few) | 21 | 76.2% (54.9% to 95.2%) | 20 | 70.0% (48.1% to 90.0%) | 80.0% (58.4% to 95.0%) |
| told no fact about a return approved but never sent | 471 | 70.3% (66.0% to 74.4%) | 397 | 84.9% (81.0% to 88.4%) | 72.8% (68.2% to 77.1%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 74 | 70.3% (59.1% to 79.7%) | 64 | 85.9% (75.4% to 93.8%) | 75.0% (63.2% to 85.9%) |
| 2 or 3 conversations | 161 | 74.5% (67.3% to 80.8%) | 148 | 83.8% (77.0% to 89.2%) | 71.0% (62.8% to 78.4%) |
| 4 to 7 conversations | 145 | 68.3% (60.3% to 75.7%) | 120 | 85.8% (78.5% to 91.7%) | 81.7% (73.8% to 88.3%) |
| 8 or more conversations | 99 | 65.7% (55.6% to 75.5%) | 69 | 84.1% (73.7% to 92.8%) | 59.4% (47.6% to 71.0%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall | 38 | 60.5% (43.6% to 78.4%) | 27 | 77.8% (59.2% to 92.6%) | 66.7% (47.8% to 85.2%) | 26 | 0.0% (0.0% to 13.8%) |
| petite | 36 | 58.3% (41.7% to 74.3%) | 27 | 85.2% (67.5% to 96.3%) | 63.0% (44.2% to 81.5%) | 43 | 7.0% (0.0% to 18.6%) |
| orders_to_compare | 35 | 8.6% (0.0% to 22.4%) | 23 | 60.9% (40.8% to 82.6%) | 82.6% (62.9% to 95.7%) | 71 | 1.4% (0.0% to 7.6%) |
| iphone_home (few) | 29 | 72.4% (54.3% to 89.7%) | 27 | 92.6% (76.6% to 100.0%) | 96.3% (81.7% to 100.0%) | 42 | 0.0% (0.0% to 8.4%) |
| hates_assembly (few) | 22 | 45.5% (22.7% to 68.2%) | 21 | 71.4% (50.0% to 90.5%) | 57.1% (36.5% to 76.2%) | 5 | 0.0% |
| hates_synthetics (few) | 22 | 72.7% (51.5% to 90.5%) | 19 | 94.7% (75.4% to 100.0%) | 89.5% (68.6% to 100.0%) | 61 | 3.3% (0.0% to 11.3%) |
| no_apps (few) | 21 | 95.2% (77.3% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 95.2% (77.3% to 100.0%) | 10 | 0.0% (0.0% to 27.8%) |
| wide_feet (few) | 21 | 100.0% (84.5% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 76.5% (52.7% to 94.1%) | 21 | 4.8% (0.0% to 22.7%) |
| android_home (few) | 20 | 90.0% (69.9% to 100.0%) | 18 | 94.4% (74.2% to 100.0%) | 100.0% (82.4% to 100.0%) | 32 | 0.0% (0.0% to 10.7%) |
| wool_itch (few) | 18 | 100.0% (82.4% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 39 | 0.0% (0.0% to 9.0%) |
| low_sugar (few) | 14 | 85.7% (60.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 70.0% (39.7% to 100.0%) | 10 | 0.0% (0.0% to 27.8%) |
| no_drilling (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 76.9% (49.7% to 100.0%) | 15 | 0.0% (0.0% to 20.4%) |
| sleeps_hot (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 76.9% (49.7% to 100.0%) | 9 | 11.1% |
| tiny_counter (few) | 13 | 76.9% (49.7% to 100.0%) | 13 | 76.9% (49.7% to 100.0%) | 53.8% (23.1% to 76.9%) | 19 | 0.0% (0.0% to 16.8%) |
| vegan (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 100.0% | 100.0% | 20 | 15.0% (0.0% to 36.0%) |
| between_sizes (few) | 12 | 66.7% (39.1% to 91.7%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 42 | 11.9% (2.4% to 25.0%) |
| helps_parent (few) | 12 | 8.3% (0.0% to 35.4%) | 10 | 50.0% (20.0% to 80.0%) | 50.0% (20.0% to 80.0%) | 26 | 0.0% (0.0% to 13.8%) |
| induction_hob (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 60.0% (30.0% to 90.0%) | 14 | 0.0% (0.0% to 22.8%) |
| nickel_allergy (few) | 10 | 90.0% (59.6% to 100.0%) | 8 | 87.5% | 50.0% | 7 | 0.0% |
| fragrance_sensitive (few) | 9 | 100.0% | 7 | 100.0% | 57.1% | 11 | 0.0% (0.0% to 27.8%) |
| no_plastic_food (few) | 9 | 100.0% | 9 | 88.9% | 77.8% | 7 | 0.0% |
| partner_vetoes (few) | 9 | 44.4% | 4 | 100.0% | 50.0% | 31 | 0.0% (0.0% to 11.7%) |
| small_hands (few) | 9 | 66.7% | 9 | 77.8% | 55.6% | 4 | 0.0% |
| big_dog (few) | 8 | 100.0% | 7 | 71.4% | 57.1% | 8 | 0.0% |
| no_outdoor_space (few) | 8 | 100.0% | 5 | 100.0% | 80.0% | 9 | 0.0% |
| one_event (few) | 8 | 12.5% | 8 | 87.5% | 50.0% | 16 | 0.0% (0.0% to 22.8%) |
| back_injury (few) | 6 | 100.0% | 5 | 80.0% | 60.0% | 9 | 11.1% |
| old_wiring (few) | 6 | 33.3% | 6 | 66.7% | 66.7% | 4 | 0.0% |
| gluten_free (few) | 5 | 100.0% | 4 | 100.0% | 75.0% | 10 | 0.0% (0.0% to 27.8%) |
| heavy_chewer (few) | 5 | 80.0% | 5 | 100.0% | 40.0% | 8 | 12.5% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 10 | 0.0% (0.0% to 27.8%) |
| mouthing_toddler (few) | 4 | 0.0% | 4 | 75.0% | 75.0% | 8 | 0.0% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 11 | 9.1% (0.0% to 37.7%) |
| narrow_feet (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 16 | 0.0% (0.0% to 19.4%) |
| picky_cat (few) | 3 | 66.7% | 3 | 66.7% | 100.0% | 8 | 12.5% |
| weak_wifi (few) | 3 | 100.0% | 3 | 66.7% | 100.0% | 3 | 0.0% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 5 | 20.0% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| noise_sensitive (few) | 2 | 50.0% | 2 | 50.0% | 0.0% | 10 | 0.0% (0.0% to 27.8%) |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 4 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 4 | 25.0% |
| latex_allergy (few) | 0 | - | 0 | - | - | 2 | 50.0% |
| wrist_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 4,387 | 78 | 0.953 (0.929 to 0.973) | 61.5% (50.0% to 72.2%) | 0.9% (0.7% to 1.3%) |
| twins | 803 | 401 | 0.922 (0.902 to 0.940) | 71.8% (67.2% to 76.3%) | 3.0% (1.2% to 5.1%) |

### What the photos add

Everyday orders with a photo in view, 1,755: ranking score 0.764 (0.741 to 0.786) with photos, 0.774 (0.752 to 0.795) without, difference -0.010 (-0.017 to -0.003).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 305 | 86.9% (82.6% to 90.5%) | 87.2% (83.0% to 90.8%) | -0.3 (-1.8 to +1.1) |
| told by photo only | 81 | 76.5% (66.2% to 85.2%) | 60.5% (49.4% to 70.4%) | +16.1 (+7.3 to +24.7) |
| told in words and by photo (few) | 15 | 86.7% (62.1% to 100.0%) | 86.7% (62.1% to 100.0%) | +0.0 (-22.3 to +22.3) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 115 | 75 | -0.05 (-0.20 to +0.09) | +0.03 (-0.09 to +0.15) | -0.02 (-0.13 to +0.10) |
| twins, over or somebody else's, against all others | 115 | 286 | -0.16 (-0.29 to -0.03) | -0.03 (-0.13 to +0.06) | -0.08 (-0.17 to +0.02) |
| twins, over | 58 | 75 | -0.13 (-0.30 to +0.05) | +0.03 (-0.10 to +0.17) | -0.06 (-0.17 to +0.08) |
| twins, somebody else's | 57 | 75 | +0.03 (-0.15 to +0.24) | +0.03 (-0.12 to +0.19) | +0.02 (-0.14 to +0.18) |
| twins, no problem with this product | 211 | 75 | +0.16 (+0.03 to +0.30) | +0.09 (-0.02 to +0.20) | +0.08 (-0.03 to +0.19) |
| everyday, any | 353 | 3847 | +0.08 (-0.00 to +0.17) | +0.03 (-0.03 to +0.09) | +0.03 (-0.04 to +0.09) |
| everyday, over | 11 | 3847 | -0.17 (-0.51 to +0.21) | +0.11 (-0.14 to +0.42) | +0.01 (-0.23 to +0.29) |
| everyday, no problem with this product | 344 | 3847 | +0.09 (+0.01 to +0.17) | +0.03 (-0.03 to +0.10) | +0.03 (-0.03 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 5,411 | 0 | 0 | 37,543,394 | 5,238 | 41,484 | 0.63 |
| test | tables | 5,415 | 0 | 0 | 22,544,052 | 3,266 | 24,889 | 0.48 |
| test | no_photos | 2,067 | 0 | 0 | 18,868,017 | 7,853 | 39,844 | 0.58 |
| past | messy | 2,762 | 0 | 0 | 11,738,855 | 3,193 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KJ5EKSRSS2H | Smartphone, 6.6 in, 256 GB, Unlocked, 2026 Model | 20% | 37% | 49% | 38% | 52% | yes |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 21% | 26% | no |
| Twins: told something that is no problem with this product | KN2GNHHFM8P | Women's Faux Leather Biker Jacket | 20% | 21% | 22% | 21% | 13% | no |
| Twins: told only old news or somebody else's problem | KCYRKDWVQAG | Cast Iron Skillet, 12 in | 10% | 8% | 15% | 8% | 4% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 18% | 7% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 30% | 70% | yes |
| Everyday: runs into something a photo showed | KCP9WZ9Y36A | Women's Single-Breasted Blazer | 28% | 29% | 36% | 27% | 40% | yes |
| Everyday: runs into something never told | K3Q89SDP355 | Wool Watch Cap | 14% | 14% | 27% | 13% | 62% | no |
| Everyday: a false lead | K3NA2PE9TK9 | Digital Sports Watch, Water Resistant | 9% | 9% | 13% | 9% | 8% | no |
| Everyday: runs into nothing and came back | K3YF4F74NBV | Women's Half-Zip Fleece Pullover | 36% | 34% | 20% | 34% | 22% | yes |
| Everyday: runs into nothing and was kept | KSYR8W3GYT7 | Console Charging Dock with Cooling Fan | 7% | 7% | 11% | 7% | 4% | no |
| All test orders: the customer told a fact while being denied a return | KX2XHACWW5G | Laundry Detergent Sheets, 120 Loads | 5% | 5% | 21% | 5% | 8% | no |
