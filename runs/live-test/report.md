# Report: live-test

> **PROVISIONAL: 9,027 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 4,648 of 9,410 past orders.**

Made 2026-12-31 09:10 UTC from 9,027 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.089 to -0.073), n = 7,678 of 3,397 customers<br>What M1 can show is limited: 148 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.090 to -0.072), n = 7,678 of 3,397 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 7,678 of 3,397 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.005 to +0.003). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.030 to -0.019), n = 7,678 of 3,397 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.4% (84.3% to 90.0%), n = 532<br>Google minus GBM, hard twins: right twins +8.5 (+4.5 to +12.4) points, n = 532<br>Hard pairs whose other customer told of something harmless here, 350: Google 85.7% (81.7% to 89.1%), GBM 77.7% (73.1% to 82.0%).<br>Hard pairs whose other customer told of something over, and said so, 92: Google 91.3% (83.8% to 96.7%), GBM 80.4% (71.2% to 88.0%).<br>Of these, an agent answered that it does not stand in the way, 49: Google 89.8% (78.2% to 98.0%), GBM 73.5% (59.7% to 85.7%).<br>Of these, an agent did not answer that it does not stand in the way, 43: Google 93.0% (81.4% to 100.0%), GBM 88.4% (75.5% to 97.7%).<br>Hard pairs whose other customer told of somebody else's problem, 90: Google 90.0% (82.1% to 95.6%), GBM 82.2% (73.1% to 88.9%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.1 to 3.8) points, n = 7,678 of 3,397 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.1 to +3.8) points, n = 7,678 of 3,397 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 81.0% (72.0% to 88.4%), n = 95<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 65.3% (55.3% to 74.7%), n = 95<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +15.8 (+7.9 to +23.8) points, n = 95<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 95 pairs: 81.0% (72.0% to 88.4%) with photos, 65.3% (55.3% to 74.7%) without. The photos move Google from the wrong customer to the right one in 16 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 61 pairs remain without the 34 in which a customer's words describe another view than the picture: 78.7% (66.9% to 88.5%) with photos, 60.7% (47.5% to 73.8%) without. The photos move Google from the wrong customer to the right one in 12 pairs and from the right one to the wrong one in 1.<br>All 104 hard pairs told by photo only: 82.7% (74.3% to 89.4%) with photos, 67.3% (56.7% to 76.0%) without. The photos move Google from the wrong customer to the right one in 17 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.3% (44.8% to 63.6%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.011 (-0.123 to 0.109), n = 142 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.000 (-0.002 to +0.002), n = 7,678 of 3,397 customers<br>The gain is too small to matter. |

## Everyday orders: 7,678, of 3,397 customers

Orders of one customer are alike, so they tell as much as 5,124 independent orders would about the true odds, and as 7,079 about what came back.

14.1% (13.2% to 14.9%) came back. Saying that of every order would give a log loss of 0.406 (0.391 to 0.421).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.829 (0.819 to 0.837) | 0.746 (0.731 to 0.761) | 0.357 (0.344 to 0.371) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM | 0.838 (0.830 to 0.847) | 0.750 (0.735 to 0.765) | 0.355 (0.342 to 0.370) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google | 0.757 (0.746 to 0.769) | 0.724 (0.708 to 0.740) | 0.376 (0.362 to 0.389) | 3.4 (3.1 to 3.8) | +3.4 (+3.1 to +3.8) |
| GBM + Google | 0.837 (0.829 to 0.846) | 0.750 (0.736 to 0.765) | 0.355 (0.342 to 0.369) | 0.5 (0.4 to 0.8) | +0.2 (-0.1 to +0.5) |
| GBM, same formula without Google | 0.838 (0.830 to 0.847) | 0.750 (0.735 to 0.765) | 0.356 (0.342 to 0.370) | 0.5 (0.4 to 0.8) | +0.0 (-0.2 to +0.3) |
| GBM, tables only | 0.838 (0.829 to 0.846) | 0.748 (0.733 to 0.762) | 0.357 (0.343 to 0.370) | 0.4 (0.3 to 0.7) | +0.4 (+0.1 to +0.6) |
| GBM told the facts by hand | 0.840 (0.831 to 0.848) | 0.753 (0.739 to 0.769) | 0.353 (0.340 to 0.367) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google, tables only | 0.782 (0.771 to 0.792) | 0.727 (0.712 to 0.743) | 0.367 (0.353 to 0.381) | 1.2 (1.0 to 1.5) | +1.1 (+0.8 to +1.5) |
| Average of GBM and Google | 0.814 (0.804 to 0.823) | 0.742 (0.727 to 0.757) | 0.361 (0.347 to 0.374) | 1.8 (1.5 to 2.1) | +1.8 (+1.5 to +2.1) |
| The product's past return rate | 0.765 (0.753 to 0.776) | 0.721 (0.705 to 0.737) | 0.368 (0.354 to 0.382) | 0.3 (0.2 to 0.7) | +0.2 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.796 to 0.823) | 0.317 (0.303 to 0.331) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.013 to -0.007) | -0.004 (-0.007 to -0.001) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.071 (+0.062 to +0.080) | +0.022 (+0.014 to +0.030) | -0.018 (-0.023 to -0.014) |
| Regression minus GBM + Google | -0.009 (-0.012 to -0.006) | -0.004 (-0.008 to -0.001) | +0.002 (+0.000 to +0.004) |
| GBM minus Google | +0.081 (+0.073 to +0.089) | +0.026 (+0.018 to +0.034) | -0.020 (-0.025 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | -0.000 (-0.002 to +0.001) | -0.000 (-0.001 to +0.001) |
| Google minus GBM + Google | -0.080 (-0.088 to -0.072) | -0.026 (-0.033 to -0.019) | +0.020 (+0.016 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.7% (14.8% to 16.4%) | 28.1% (27.1% to 29.0%) | 46.3% (45.2% to 47.4%) |
| GBM | 16.3% (15.5% to 17.2%) | 28.6% (27.7% to 29.6%) | 47.2% (46.2% to 48.3%) |
| Google | 14.1% (13.4% to 15.1%) | 26.2% (25.0% to 27.2%) | 43.8% (42.6% to 44.9%) |
| GBM + Google | 16.2% (15.5% to 17.1%) | 28.6% (27.6% to 29.5%) | 47.2% (46.2% to 48.3%) |
| GBM, same formula without Google | 16.3% (15.5% to 17.2%) | 28.6% (27.7% to 29.6%) | 47.2% (46.2% to 48.3%) |
| GBM, tables only | 16.1% (15.3% to 16.8%) | 28.2% (27.2% to 29.1%) | 46.8% (45.6% to 47.8%) |
| GBM told the facts by hand | 16.8% (16.1% to 17.6%) | 28.8% (27.9% to 29.8%) | 47.4% (46.4% to 48.5%) |
| Google, tables only | 15.0% (14.2% to 15.7%) | 26.2% (25.2% to 27.3%) | 44.4% (43.3% to 45.6%) |
| Average of GBM and Google | 15.8% (15.0% to 16.6%) | 27.7% (26.7% to 28.7%) | 46.3% (45.1% to 47.3%) |
| The product's past return rate | 13.1% (12.2% to 14.0%) | 24.0% (22.9% to 25.0%) | 42.8% (41.6% to 44.0%) |
| True odds (the ceiling) | 25.0% (24.4% to 25.5%) | 39.1% (38.3% to 39.8%) | 56.6% (55.8% to 57.3%) |

## Twin orders: 1,349, of 1,349 customers

25.1% (23.0% to 27.3%) came back. Saying that of every order would give a log loss of 0.564 (0.540 to 0.588).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.534 (0.498 to 0.566) | 0.626 (0.596 to 0.657) | 0.576 (0.538 to 0.615) | 8.4 (7.9 to 9.1) | -8.4 (-9.0 to -7.8) |
| GBM | 0.668 (0.638 to 0.695) | 0.667 (0.638 to 0.700) | 0.545 (0.510 to 0.581) | 6.7 (6.1 to 7.2) | -6.7 (-7.2 to -6.1) |
| Google | 0.654 (0.625 to 0.682) | 0.666 (0.635 to 0.697) | 0.600 (0.571 to 0.631) | 8.6 (7.8 to 9.8) | +8.5 (+7.3 to +9.6) |
| GBM + Google | 0.728 (0.703 to 0.750) | 0.688 (0.658 to 0.720) | 0.528 (0.496 to 0.560) | 5.0 (4.4 to 5.6) | -5.0 (-5.6 to -4.4) |
| GBM, same formula without Google | 0.668 (0.638 to 0.695) | 0.667 (0.638 to 0.700) | 0.546 (0.512 to 0.582) | 7.0 (6.5 to 7.6) | -7.0 (-7.6 to -6.5) |
| GBM, tables only | 0.539 (0.502 to 0.572) | 0.622 (0.591 to 0.653) | 0.579 (0.541 to 0.619) | 8.7 (8.2 to 9.3) | -8.7 (-9.3 to -8.2) |
| GBM told the facts by hand | 0.793 (0.773 to 0.812) | 0.711 (0.681 to 0.742) | 0.511 (0.483 to 0.539) | 1.5 (1.0 to 2.1) | -1.4 (-2.0 to -0.9) |
| Google, tables only | 0.532 (0.494 to 0.565) | 0.624 (0.593 to 0.655) | 0.575 (0.538 to 0.613) | 7.1 (6.5 to 7.8) | -6.6 (-7.2 to -6.0) |
| Average of GBM and Google | 0.703 (0.677 to 0.728) | 0.682 (0.651 to 0.714) | 0.527 (0.501 to 0.554) | 2.7 (2.1 to 3.5) | +0.9 (+0.1 to +1.6) |
| The product's past return rate | 0.487 (0.451 to 0.522) | 0.606 (0.575 to 0.636) | 0.584 (0.546 to 0.624) | 8.8 (8.2 to 9.4) | -8.8 (-9.4 to -8.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.775 (0.747 to 0.802) | 0.471 (0.442 to 0.501) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.134 (-0.152 to -0.118) | -0.042 (-0.056 to -0.027) | +0.031 (+0.023 to +0.039) |
| Regression minus Google | -0.120 (-0.160 to -0.081) | -0.040 (-0.073 to -0.007) | -0.024 (-0.062 to +0.015) |
| Regression minus GBM + Google | -0.194 (-0.216 to -0.175) | -0.062 (-0.080 to -0.044) | +0.048 (+0.037 to +0.059) |
| GBM minus Google | +0.014 (-0.020 to +0.047) | +0.002 (-0.029 to +0.030) | -0.055 (-0.089 to -0.020) |
| GBM minus GBM + Google | -0.060 (-0.068 to -0.052) | -0.020 (-0.028 to -0.013) | +0.017 (+0.012 to +0.022) |
| Google minus GBM + Google | -0.074 (-0.103 to -0.046) | -0.022 (-0.045 to +0.003) | +0.072 (+0.042 to +0.102) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.0% (7.9% to 9.9%) | 17.4% (16.2% to 18.8%) | 31.1% (29.4% to 32.6%) |
| GBM | 10.0% (9.2% to 11.1%) | 20.1% (18.8% to 21.4%) | 36.0% (34.2% to 37.5%) |
| Google | 8.4% (7.4% to 9.2%) | 17.3% (16.0% to 18.5%) | 31.9% (30.4% to 33.5%) |
| GBM + Google | 11.6% (10.6% to 12.3%) | 20.5% (19.5% to 21.8%) | 37.4% (35.8% to 38.8%) |
| GBM, same formula without Google | 10.0% (9.2% to 11.1%) | 20.1% (18.8% to 21.4%) | 36.0% (34.2% to 37.5%) |
| GBM, tables only | 8.8% (8.0% to 9.9%) | 17.4% (16.1% to 18.8%) | 31.6% (29.9% to 33.2%) |
| GBM told the facts by hand | 11.5% (10.8% to 12.4%) | 22.8% (21.8% to 23.8%) | 39.6% (38.2% to 41.0%) |
| Google, tables only | 8.3% (7.3% to 9.4%) | 17.3% (16.1% to 18.8%) | 32.4% (30.7% to 33.9%) |
| Average of GBM and Google | 11.3% (10.3% to 12.2%) | 19.6% (18.4% to 21.0%) | 34.3% (32.7% to 35.7%) |
| The product's past return rate | 8.5% (8.0% to 9.2%) | 16.4% (15.5% to 17.3%) | 29.9% (28.7% to 31.3%) |
| True odds (the ceiling) | 14.6% (14.1% to 15.0%) | 26.6% (25.8% to 27.3%) | 46.0% (45.0% to 47.0%) |

## Twins: 674 pairs, 532 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 532 | All pairs, 674 | The other customer told something that is no problem with this product, 350 | The other customer told only of something that is over, and said so, 92 | The other customer told only of somebody else's problem, 90 | The other customer told nothing on the subject, 142 |
|---|---|---|---|---|---|---|
| Regression | 54.9% (50.6% to 59.2%) | 51.2% (47.3% to 54.9%) | 54.9% (49.6% to 60.3%) | 54.4% (43.5% to 64.2%) | 55.6% (45.3% to 65.6%) | 37.3% (29.6% to 45.5%) |
| GBM | 79.0% (75.3% to 82.3%) | 73.9% (70.3% to 77.1%) | 77.7% (73.1% to 82.0%) | 80.4% (71.2% to 88.0%) | 82.2% (73.1% to 90.0%) | 54.9% (46.5% to 63.4%) |
| Google | 87.4% (84.3% to 90.0%) | 86.5% (83.7% to 88.9%) | 85.7% (81.7% to 89.1%) | 91.3% (83.8% to 95.7%) | 90.0% (82.1% to 95.6%) | 83.1% (76.1% to 88.7%) |
| GBM + Google | 88.3% (85.3% to 91.0%) | 85.9% (83.1% to 88.4%) | 86.9% (82.9% to 90.3%) | 89.1% (81.1% to 94.6%) | 93.3% (86.2% to 98.9%) | 76.8% (69.2% to 83.8%) |
| GBM, same formula without Google | 79.0% (75.3% to 82.3%) | 73.9% (70.3% to 77.1%) | 77.7% (73.1% to 82.0%) | 80.4% (71.2% to 88.0%) | 82.2% (73.1% to 90.0%) | 54.9% (46.5% to 63.4%) |
| GBM, tables only | 55.3% (50.9% to 59.4%) | 50.7% (46.7% to 54.5%) | 53.4% (48.2% to 58.6%) | 59.8% (48.9% to 69.2%) | 57.8% (47.5% to 67.8%) | 33.8% (26.5% to 41.9%) |
| GBM told the facts by hand | 94.0% (91.6% to 95.9%) | 93.3% (91.2% to 95.1%) | 97.1% (94.8% to 98.9%) | 77.2% (67.6% to 85.9%) | 98.9% (94.0% to 100.0%) | 90.8% (85.0% to 95.1%) |
| Google, tables only | 56.2% (51.9% to 60.4%) | 52.5% (48.8% to 56.5%) | 52.6% (46.9% to 58.0%) | 65.2% (54.4% to 75.0%) | 61.1% (50.0% to 71.1%) | 38.7% (31.0% to 46.9%) |
| Average of GBM and Google | 88.9% (86.0% to 91.5%) | 87.2% (84.5% to 89.6%) | 87.1% (83.2% to 90.6%) | 92.4% (85.1% to 96.7%) | 92.2% (84.8% to 97.8%) | 81.0% (73.8% to 87.3%) |
| The product's past return rate | 50.0% (45.8% to 54.2%) | 50.0% (46.2% to 53.8%) | 50.0% (44.8% to 55.2%) | 50.0% (40.0% to 60.0%) | 50.0% (39.9% to 60.1%) | 50.0% (41.9% to 58.1%) |
| True odds (the ceiling) | 97.7% (96.1% to 98.9%) | 97.8% (96.4% to 98.8%) | 98.3% (96.3% to 99.4%) | 98.9% (94.1% to 100.0%) | 94.4% (87.6% to 97.8%) | 97.9% (94.0% to 100.0%) |
| Google, no photos | 84.2% (80.9% to 87.4%) | 82.5% (79.4% to 85.3%) | 81.7% (77.1% to 85.7%) | 90.2% (82.4% to 95.7%) | 87.8% (79.4% to 93.3%) | 76.1% (68.4% to 82.4%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (46.0% to 54.4%) | 50.2% (46.5% to 54.0%) |
| More returns refused | 49.9% (45.7% to 54.1%) | 50.0% (46.2% to 53.8%) |
| More text by the customer | 51.0% (46.7% to 55.3%) | 50.2% (46.4% to 54.0%) |
| More conversations | 50.6% (46.3% to 54.8%) | 49.9% (46.1% to 53.6%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 148 | 0.70 (0.59 to 0.80) | 0.73 (0.62 to 0.82) | 0.38 (0.21 to 0.53) | 0.74 (0.64 to 0.83) |
| Runs into something told in words only | 126 | 0.70 (0.56 to 0.80) | 0.72 (0.58 to 0.82) | 0.34 (0.15 to 0.51) | 0.72 (0.58 to 0.83) |
| Runs into something told by photo only (few) | 3 | -1.00 | -1.00 | -1.00 | -1.00 |
| Runs into something told in words and by photo (few) | 19 | 0.63 (0.17 to 0.88) | 0.69 (0.25 to 0.92) | 0.63 (0.21 to 0.84) | 0.76 (0.38 to 0.95) |
| Runs into something never told | 199 | 0.72 (0.63 to 0.79) | 0.73 (0.64 to 0.80) | 0.69 (0.60 to 0.77) | 0.73 (0.64 to 0.80) |
| Runs into nothing | 7,331 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 628 | 0.84 (0.81 to 0.87) | 0.84 (0.81 to 0.87) | 0.73 (0.68 to 0.77) | 0.84 (0.80 to 0.87) |
| Last contact by email | 2,726 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.84) |
| Last contact by chat | 1,903 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by phone | 3,049 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,303 | 0.78 (0.76 to 0.81) | 0.80 (0.77 to 0.82) | 0.74 (0.71 to 0.77) | 0.79 (0.77 to 0.82) |
| 2 or 3 conversations | 2,086 | 0.82 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.75 (0.73 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 2,187 | 0.82 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,102 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,542 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.85 (0.83 to 0.86) |
| Told the shop a fact while being denied a return (few) | 37 | 0.65 (0.33 to 0.83) | 0.74 (0.46 to 0.88) | 0.59 (0.27 to 0.78) | 0.73 (0.47 to 0.88) |
| Never denied a return | 6,136 | 0.82 (0.81 to 0.83) | 0.84 (0.83 to 0.84) | 0.76 (0.75 to 0.77) | 0.83 (0.83 to 0.84) |
| Had an approved return that was never sent | 1,602 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 12 | 0.61 | 0.64 | 0.78 | 0.67 |
| No approved return left unsent | 6,076 | 0.83 (0.81 to 0.84) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 981 | 0.76 (0.72 to 0.79) | 0.76 (0.73 to 0.79) | 0.71 (0.67 to 0.74) | 0.76 (0.73 to 0.79) |
| Customer for a year or more | 6,697 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.78) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 470 | 0.71 (0.65 to 0.76) | 0.74 (0.69 to 0.79) | 0.62 (0.56 to 0.68) | 0.74 (0.69 to 0.78) |
| On sale for 3 months or more | 7,208 | 0.84 (0.83 to 0.85) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 4,724 | 0.82 (0.80 to 0.83) | 0.83 (0.81 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.81 to 0.84) |
| At least one photo | 2,954 | 0.84 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.77 (0.75 to 0.78) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 616 | 76.0% (72.4% to 79.3%) | 501 | 88.4% (85.3% to 91.2%) | 81.6% (78.0% to 84.8%) |
| told by photo only | 147 | 42.9% (35.1% to 51.0%) | 144 | 78.5% (71.1% to 84.7%) | 46.5% (38.2% to 54.9%) |
| told in words and by photo | 47 | 78.7% (64.9% to 89.6%) | 29 | 93.1% (78.0% to 100.0%) | 75.9% (57.9% to 89.7%) |
| never told | 193 | 2.6% (0.5% to 5.9%) | 0 | - | - |
| told less than 3 months ago | 57 | 68.4% (55.3% to 80.0%) | 30 | 96.7% (83.3% to 100.0%) | 86.7% (70.3% to 96.7%) |
| told 3 to 12 months ago | 186 | 72.6% (65.5% to 78.7%) | 154 | 89.6% (83.8% to 94.2%) | 72.1% (64.5% to 79.2%) |
| told 1 to 2 years ago | 181 | 70.2% (63.1% to 76.4%) | 156 | 85.3% (78.8% to 91.0%) | 78.8% (71.8% to 84.6%) |
| told more than 2 years ago | 386 | 69.2% (64.4% to 73.8%) | 334 | 84.7% (80.5% to 88.3%) | 71.3% (66.2% to 76.0%) |
| told by email | 328 | 67.7% (62.3% to 72.6%) | 288 | 85.8% (81.3% to 89.6%) | 68.8% (63.2% to 74.3%) |
| told by chat | 220 | 64.5% (57.9% to 70.7%) | 171 | 84.8% (78.6% to 90.1%) | 70.2% (62.9% to 76.6%) |
| told by phone | 262 | 77.9% (72.4% to 82.8%) | 215 | 88.8% (83.9% to 93.0%) | 83.7% (78.2% to 88.4%) |
| told no fact while being denied a return | 765 | 69.9% (66.5% to 73.3%) | 634 | 86.9% (84.1% to 89.6%) | 73.7% (69.9% to 77.0%) |
| told a fact while being denied a return | 45 | 73.3% (59.0% to 84.4%) | 40 | 80.0% (65.2% to 92.5%) | 77.5% (62.5% to 87.7%) |
| told no fact about a return approved but never sent | 799 | 70.2% (66.9% to 73.3%) | 667 | 86.8% (84.0% to 89.2%) | 73.8% (70.3% to 77.0%) |
| told a fact about a return approved but never sent (few) | 11 | 63.6% (30.0% to 90.9%) | 7 | 57.1% | 85.7% |
| 1 conversation | 132 | 70.5% (62.1% to 78.0%) | 119 | 86.6% (79.3% to 93.3%) | 78.1% (69.9% to 85.7%) |
| 2 or 3 conversations | 263 | 75.7% (70.1% to 81.0%) | 242 | 86.4% (81.5% to 90.5%) | 71.9% (65.9% to 77.7%) |
| 4 to 7 conversations | 244 | 68.8% (62.7% to 75.1%) | 199 | 87.4% (82.1% to 92.0%) | 79.4% (73.2% to 84.9%) |
| 8 or more conversations | 171 | 63.2% (55.3% to 70.9%) | 114 | 85.1% (77.4% to 91.2%) | 64.0% (54.9% to 72.8%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 64 | 9.4% (3.1% to 19.0%) | 39 | 66.7% (51.0% to 79.5%) | 87.2% (73.3% to 97.4%) | 133 | 1.5% (0.0% to 8.0%) |
| petite | 61 | 59.0% (46.4% to 71.4%) | 45 | 86.7% (73.8% to 95.6%) | 66.7% (51.1% to 80.0%) | 67 | 11.9% (4.4% to 21.9%) |
| tall | 55 | 63.6% (49.9% to 76.8%) | 36 | 83.3% (68.1% to 94.4%) | 72.2% (56.0% to 86.1%) | 45 | 2.2% (0.0% to 11.6%) |
| iphone_home | 44 | 77.3% (63.0% to 88.6%) | 40 | 87.5% (73.9% to 97.5%) | 95.0% (83.5% to 100.0%) | 60 | 1.7% (0.0% to 8.9%) |
| hates_assembly | 41 | 53.7% (36.6% to 68.3%) | 40 | 75.0% (59.8% to 87.5%) | 67.5% (52.0% to 80.0%) | 14 | 0.0% (0.0% to 21.5%) |
| hates_synthetics | 35 | 71.4% (54.8% to 86.1%) | 29 | 93.1% (78.0% to 100.0%) | 86.2% (69.4% to 96.5%) | 91 | 4.4% (1.0% to 10.9%) |
| android_home | 32 | 90.6% (75.8% to 100.0%) | 29 | 96.5% (82.8% to 100.0%) | 96.5% (82.8% to 100.0%) | 48 | 0.0% (0.0% to 7.4%) |
| no_apps | 31 | 93.5% (79.3% to 100.0%) | 31 | 100.0% (89.0% to 100.0%) | 96.8% (83.8% to 100.0%) | 19 | 5.3% (0.0% to 24.6%) |
| wool_itch | 31 | 93.5% (79.3% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 56.5% (36.8% to 78.3%) | 70 | 1.4% (0.0% to 7.7%) |
| wide_feet (few) | 30 | 100.0% (88.3% to 100.0%) | 23 | 91.3% (73.2% to 100.0%) | 65.2% (44.9% to 82.6%) | 39 | 10.3% (2.4% to 23.7%) |
| tiny_counter (few) | 25 | 60.0% (40.0% to 80.0%) | 24 | 75.0% (55.1% to 91.7%) | 70.8% (50.0% to 87.5%) | 27 | 0.0% (0.0% to 12.5%) |
| sleeps_hot (few) | 24 | 95.8% (79.8% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 78.3% (58.1% to 91.3%) | 14 | 7.1% (0.0% to 31.5%) |
| low_sugar (few) | 22 | 86.4% (66.7% to 100.0%) | 17 | 100.0% (81.6% to 100.0%) | 64.7% (41.2% to 88.2%) | 17 | 0.0% (0.0% to 19.4%) |
| vegan (few) | 22 | 95.5% (78.2% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 100.0% (79.6% to 100.0%) | 35 | 8.6% (0.0% to 22.4%) |
| helps_parent (few) | 21 | 9.5% (0.0% to 28.9%) | 19 | 57.9% (36.3% to 79.0%) | 52.6% (31.6% to 73.7%) | 36 | 0.0% (0.0% to 10.4%) |
| partner_vetoes (few) | 21 | 38.1% (18.2% to 60.1%) | 13 | 92.3% (66.7% to 100.0%) | 69.2% (42.4% to 92.3%) | 49 | 0.0% (0.0% to 8.2%) |
| between_sizes (few) | 20 | 70.0% (48.1% to 85.5%) | 17 | 82.3% (59.0% to 100.0%) | 70.6% (46.9% to 94.1%) | 66 | 13.6% (5.9% to 24.8%) |
| no_drilling (few) | 20 | 100.0% (83.9% to 100.0%) | 18 | 94.4% (74.2% to 100.0%) | 72.2% (49.1% to 94.4%) | 21 | 0.0% (0.0% to 15.5%) |
| small_hands (few) | 18 | 83.3% (60.8% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 64.7% (41.2% to 88.2%) | 9 | 0.0% |
| induction_hob (few) | 16 | 100.0% (80.6% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 53.3% (26.7% to 80.0%) | 22 | 0.0% (0.0% to 15.5%) |
| fragrance_sensitive (few) | 15 | 100.0% (79.6% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 58.3% (31.9% to 83.3%) | 17 | 0.0% (0.0% to 19.4%) |
| nickel_allergy (few) | 14 | 92.9% (68.5% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 41.7% (16.7% to 68.0%) | 10 | 0.0% (0.0% to 27.8%) |
| no_outdoor_space (few) | 14 | 100.0% (78.5% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| no_plastic_food (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 84.6% (57.8% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| gluten_free (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 81.8% (52.3% to 100.0%) | 12 | 0.0% (0.0% to 24.2%) |
| back_injury (few) | 11 | 90.9% (62.3% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 18 | 11.1% (0.0% to 32.8%) |
| big_dog (few) | 11 | 90.9% (62.3% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 13 | 0.0% (0.0% to 24.2%) |
| old_wiring (few) | 11 | 45.5% (18.2% to 72.7%) | 11 | 81.8% (52.3% to 100.0%) | 63.6% (35.4% to 90.9%) | 13 | 0.0% (0.0% to 22.8%) |
| one_event (few) | 11 | 18.2% (0.0% to 47.7%) | 11 | 81.8% (52.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 24 | 0.0% (0.0% to 15.5%) |
| heavy_chewer (few) | 9 | 77.8% | 9 | 88.9% | 55.6% | 15 | 6.7% (0.0% to 29.8%) |
| picky_cat (few) | 9 | 55.6% | 8 | 75.0% | 75.0% | 15 | 13.3% (0.0% to 38.7%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 4 | 0.0% |
| narrow_feet (few) | 8 | 75.0% | 8 | 87.5% | 50.0% | 21 | 0.0% (0.0% to 16.1%) |
| small_apartment (few) | 8 | 75.0% | 7 | 100.0% | 100.0% | 18 | 5.6% (0.0% to 25.8%) |
| low_vision (few) | 7 | 71.4% | 6 | 66.7% | 50.0% | 14 | 0.0% (0.0% to 22.8%) |
| noise_sensitive (few) | 7 | 71.4% | 6 | 83.3% | 66.7% | 14 | 0.0% (0.0% to 21.5%) |
| mouthing_toddler (few) | 6 | 33.3% | 6 | 66.7% | 83.3% | 14 | 0.0% (0.0% to 22.8%) |
| big_head (few) | 5 | 100.0% | 5 | 100.0% | 80.0% | 4 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 7 | 42.9% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 10 | 0.0% (0.0% to 27.8%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 9 | 11.1% |
| wrist_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 7,283 | 136 | 0.949 (0.931 to 0.966) | 58.8% (49.6% to 67.7%) | 1.1% (0.8% to 1.3%) |
| twins | 1,349 | 674 | 0.928 (0.915 to 0.942) | 72.4% (68.9% to 75.6%) | 3.1% (1.9% to 4.7%) |

### What the photos add

Everyday orders with a photo in view, 2,953: ranking score 0.765 (0.746 to 0.781) with photos, 0.774 (0.756 to 0.791) without, difference -0.009 (-0.015 to -0.004).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 501 | 88.4% (85.3% to 91.2%) | 88.4% (85.3% to 91.0%) | +0.0 (-1.0 to +1.0) |
| told by photo only | 144 | 78.5% (71.1% to 84.7%) | 59.7% (51.4% to 67.4%) | +18.8 (+11.5 to +25.8) |
| told in words and by photo (few) | 29 | 93.1% (78.0% to 100.0%) | 93.1% (78.0% to 100.0%) | +0.0 (-13.5 to +13.5) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 182 | 142 | -0.01 (-0.13 to +0.11) | +0.02 (-0.08 to +0.11) | -0.03 (-0.12 to +0.06) |
| twins, over or somebody else's, against all others | 182 | 492 | -0.10 (-0.20 to -0.00) | -0.06 (-0.13 to +0.02) | -0.10 (-0.17 to -0.02) |
| twins, over | 92 | 142 | -0.06 (-0.19 to +0.09) | +0.05 (-0.06 to +0.15) | -0.04 (-0.14 to +0.06) |
| twins, somebody else's | 90 | 142 | +0.04 (-0.10 to +0.20) | -0.01 (-0.13 to +0.11) | -0.02 (-0.14 to +0.10) |
| twins, no problem with this product | 350 | 142 | +0.13 (+0.03 to +0.24) | +0.11 (+0.01 to +0.21) | +0.10 (+0.00 to +0.20) |
| everyday, any | 583 | 6371 | +0.09 (+0.03 to +0.15) | +0.05 (-0.00 to +0.09) | +0.05 (-0.00 to +0.10) |
| everyday, over | 21 | 6371 | +0.04 (-0.22 to +0.30) | +0.22 (-0.00 to +0.45) | +0.16 (-0.03 to +0.36) |
| everyday, no problem with this product | 565 | 6371 | +0.09 (+0.03 to +0.16) | +0.04 (-0.01 to +0.10) | +0.05 (-0.00 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 9,028 | 0 | 0 | 62,855,681 | 5,254 | 41,510 | 0.63 |
| test | tables | 9,032 | 0 | 0 | 37,652,707 | 3,282 | 25,240 | 0.48 |
| test | no_photos | 3,494 | 0 | 0 | 31,827,274 | 7,805 | 39,870 | 0.58 |
| past | messy | 4,648 | 0 | 0 | 19,604,176 | 3,167 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KGQBVNCNXGW | Women's Button-Front Knit Top, 3/4 Sleeve | 14% | 21% | 46% | 26% | 49% | no |
| Twins: told by photo only | KQHD3EFPE88 | Women's Chunky Open-Front Cardigan | 31% | 33% | 31% | 33% | 83% | no |
| Twins: told something that is no problem with this product | KZGBDCEFJTA | Smartwatch for Android, 1.4 in | 25% | 19% | 20% | 19% | 10% | no |
| Twins: told only old news or somebody else's problem | KH44CZAYRKH | Wet Cat Food Variety Pack, 24 x 3 oz | 4% | 4% | 15% | 5% | 2% | no |
| Twins: told nothing on the subject | KSGHKRY7AMZ | Ergonomic Mesh Office Chair with Headrest | 13% | 12% | 15% | 12% | 9% | no |
| Everyday: runs into something told in words | KJF5GXE4EB6 | Vegan Leather Lace-Up Boots | 29% | 30% | 39% | 30% | 53% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 28% | 31% | yes |
| Everyday: runs into something never told | K9QRFSH2DDE | Women's Snap-Front House Dress | 29% | 23% | 27% | 22% | 47% | yes |
| Everyday: a false lead | KEQK4SJ6XWY | 3-in-1 Magnetic Wireless Charging Stand | 14% | 12% | 13% | 12% | 8% | no |
| Everyday: runs into nothing and came back | KA6TK4H8958 | Women's Mohair-Blend Cardigan | 23% | 22% | 20% | 21% | 19% | yes |
| Everyday: runs into nothing and was kept | K2TYP6P7Z5K | Scented Candle Trio, Amber, Fig Leaf, Smoke | 9% | 10% | 11% | 10% | 12% | no |
| All test orders: the customer told a fact while being denied a return | KBW3CM79J4V | World Spice Collection, 20 Jars | 5% | 3% | 26% | 4% | 2% | no |
