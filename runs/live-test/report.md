# Report: live-test

> **PROVISIONAL: 2,564 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 1,275 of 9,410 past orders.**

Made 2026-12-29 09:33 UTC from 2,564 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.079 (-0.093 to -0.065), n = 2,198 of 1,572 customers<br>What M1 can show is limited: 41 of these orders (1.9% (1.3% to 2.5%)) run into something the customer had told. Knowing all of that perfectly adds 0.016 (0.009 to 0.023) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.077 (-0.092 to -0.062), n = 2,198 of 1,572 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.005 (-0.007 to -0.002), n = 2,198 of 1,572 customers<br>With doubt about the formula's weights: -0.005 (-0.049 to +0.039). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.035 to -0.013), n = 2,198 of 1,572 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.2% (80.9% to 92.6%), n = 149<br>Google minus GBM, hard twins: right twins +8.7 (+1.2 to +16.3) points, n = 149<br>Hard pairs whose other customer told of something harmless here, 88: Google 84.1% (75.0% to 90.9%), GBM 78.4% (68.7% to 86.4%).<br>Hard pairs whose other customer told of something over, and said so, 34: Google 94.1% (80.9% to 100.0%), GBM 79.4% (63.2% to 91.2%).<br>Of these, an agent answered that it does not stand in the way (few), 21: Google 90.5% (71.1% to 100.0%), GBM 71.4% (50.0% to 90.5%).<br>Of these, an agent did not answer that it does not stand in the way (few), 13: Google 100.0% (77.2% to 100.0%), GBM 92.3% (66.7% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem (few), 27: Google 88.9% (71.9% to 100.0%), GBM 77.8% (59.2% to 92.6%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (3.0 to 4.1) points, n = 2,198 of 1,572 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+3.0 to +4.1) points, n = 2,198 of 1,572 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 75.0% (56.6% to 89.3%), n = 28<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 60.7% (42.4% to 78.6%), n = 28<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +14.3 (-2.1 to +32.1) points, n = 28<br>Too few customers or pairs for a verdict.<br>These 28 pairs (few): 75.0% (56.6% to 89.3%) with photos, 60.7% (42.4% to 78.6%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 17 pairs (few) remain without the 11 in which a customer's words describe another view than the picture: 76.5% (52.7% to 94.1%) with photos, 64.7% (41.2% to 88.2%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 31 hard pairs told by photo only: 77.4% (60.2% to 90.3%) with photos, 64.5% (46.9% to 80.7%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.8% (37.8% to 70.8%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.096 (-0.284 to 0.095), n = 34 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.002 (-0.002 to +0.005), n = 2,198 of 1,572 customers<br>The gain is too small to matter. |

## Everyday orders: 2,198, of 1,572 customers

Orders of one customer are alike, so they tell as much as 1,938 independent orders would about the true odds, and as 2,198 about what came back.

13.4% (12.1% to 14.8%) came back. Saying that of every order would give a log loss of 0.394 (0.369 to 0.419).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.832 (0.816 to 0.847) | 0.745 (0.713 to 0.773) | 0.347 (0.324 to 0.372) | 0.4 (0.3 to 1.0) | +0.4 (-0.1 to +0.9) |
| GBM | 0.844 (0.829 to 0.857) | 0.745 (0.713 to 0.773) | 0.347 (0.324 to 0.372) | 0.4 (0.3 to 1.0) | +0.3 (-0.2 to +0.8) |
| Google | 0.765 (0.745 to 0.784) | 0.720 (0.688 to 0.750) | 0.369 (0.346 to 0.394) | 3.5 (3.0 to 4.1) | +3.5 (+3.0 to +4.1) |
| GBM + Google | 0.839 (0.823 to 0.853) | 0.743 (0.713 to 0.772) | 0.348 (0.325 to 0.374) | 1.2 (0.8 to 1.7) | -0.8 (-1.3 to -0.3) |
| GBM, same formula without Google | 0.844 (0.829 to 0.857) | 0.745 (0.713 to 0.773) | 0.348 (0.325 to 0.373) | 1.2 (0.8 to 1.7) | -0.7 (-1.2 to -0.2) |
| GBM, tables only | 0.842 (0.827 to 0.856) | 0.741 (0.709 to 0.770) | 0.349 (0.326 to 0.374) | 0.5 (0.4 to 1.1) | +0.4 (-0.1 to +0.9) |
| GBM told the facts by hand | 0.847 (0.833 to 0.861) | 0.749 (0.718 to 0.777) | 0.345 (0.323 to 0.370) | 0.5 (0.3 to 1.0) | +0.3 (-0.2 to +0.7) |
| Google, tables only | 0.788 (0.770 to 0.806) | 0.728 (0.696 to 0.758) | 0.357 (0.334 to 0.383) | 1.4 (1.0 to 1.9) | +1.2 (+0.7 to +1.7) |
| Average of GBM and Google | 0.820 (0.803 to 0.836) | 0.737 (0.705 to 0.766) | 0.353 (0.331 to 0.377) | 1.9 (1.5 to 2.4) | +1.9 (+1.4 to +2.4) |
| The product's past return rate | 0.770 (0.749 to 0.789) | 0.720 (0.689 to 0.751) | 0.357 (0.334 to 0.383) | 0.3 (0.3 to 1.0) | +0.3 (-0.3 to +0.8) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.806 (0.777 to 0.832) | 0.309 (0.285 to 0.335) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.016 to -0.006) | +0.000 (-0.006 to +0.006) | +0.000 (-0.002 to +0.003) |
| Regression minus Google | +0.068 (+0.052 to +0.082) | +0.025 (+0.008 to +0.041) | -0.022 (-0.030 to -0.013) |
| Regression minus GBM + Google | -0.007 (-0.012 to -0.001) | +0.002 (-0.005 to +0.007) | -0.001 (-0.004 to +0.002) |
| GBM minus Google | +0.079 (+0.065 to +0.093) | +0.025 (+0.009 to +0.040) | -0.022 (-0.030 to -0.013) |
| GBM minus GBM + Google | +0.005 (+0.002 to +0.007) | +0.001 (-0.002 to +0.004) | -0.001 (-0.004 to +0.001) |
| Google minus GBM + Google | -0.074 (-0.090 to -0.059) | -0.023 (-0.041 to -0.005) | +0.021 (+0.011 to +0.031) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 16.0% (14.5% to 17.5%) | 28.4% (26.4% to 30.0%) | 45.9% (44.1% to 48.2%) |
| GBM | 16.2% (14.7% to 17.6%) | 28.6% (26.7% to 30.5%) | 47.4% (45.4% to 49.2%) |
| Google | 14.0% (12.4% to 15.4%) | 25.4% (23.6% to 27.2%) | 43.9% (41.6% to 45.8%) |
| GBM + Google | 15.8% (14.2% to 17.1%) | 28.4% (26.4% to 30.3%) | 47.7% (45.6% to 49.5%) |
| GBM, same formula without Google | 16.2% (14.7% to 17.6%) | 28.6% (26.7% to 30.5%) | 47.4% (45.4% to 49.2%) |
| GBM, tables only | 15.8% (14.5% to 17.3%) | 27.8% (25.9% to 29.7%) | 46.8% (44.6% to 48.6%) |
| GBM told the facts by hand | 16.8% (15.4% to 18.5%) | 28.9% (27.0% to 30.8%) | 47.5% (45.5% to 49.3%) |
| Google, tables only | 15.0% (13.4% to 16.4%) | 26.3% (24.5% to 28.1%) | 44.5% (42.0% to 46.3%) |
| Average of GBM and Google | 15.2% (13.6% to 16.6%) | 27.0% (25.1% to 28.7%) | 46.4% (44.4% to 48.5%) |
| The product's past return rate | 12.6% (11.0% to 14.2%) | 23.6% (21.6% to 25.5%) | 42.6% (40.3% to 44.8%) |
| True odds (the ceiling) | 25.1% (23.9% to 26.1%) | 38.9% (37.5% to 40.3%) | 56.4% (54.9% to 57.7%) |

## Twin orders: 366, of 366 customers

27.3% (23.5% to 31.4%) came back. Saying that of every order would give a log loss of 0.586 (0.549 to 0.626).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.530 (0.460 to 0.588) | 0.586 (0.527 to 0.646) | 0.633 (0.561 to 0.706) | 8.8 (7.8 to 10.0) | -8.8 (-9.9 to -7.8) |
| GBM | 0.650 (0.593 to 0.698) | 0.622 (0.561 to 0.682) | 0.603 (0.538 to 0.670) | 7.4 (6.3 to 8.5) | -7.4 (-8.5 to -6.3) |
| Google | 0.611 (0.551 to 0.665) | 0.651 (0.587 to 0.711) | 0.638 (0.577 to 0.700) | 9.6 (8.1 to 12.1) | +9.1 (+6.8 to +11.6) |
| GBM + Google | 0.587 (0.524 to 0.639) | 0.599 (0.538 to 0.660) | 0.632 (0.559 to 0.707) | 10.2 (9.2 to 11.3) | -10.2 (-11.3 to -9.2) |
| GBM, same formula without Google | 0.650 (0.593 to 0.698) | 0.622 (0.561 to 0.682) | 0.611 (0.543 to 0.681) | 9.2 (8.1 to 10.2) | -9.2 (-10.2 to -8.1) |
| GBM, tables only | 0.533 (0.464 to 0.592) | 0.586 (0.527 to 0.648) | 0.633 (0.560 to 0.705) | 9.3 (8.3 to 10.3) | -9.3 (-10.3 to -8.3) |
| GBM told the facts by hand | 0.773 (0.731 to 0.811) | 0.670 (0.609 to 0.730) | 0.557 (0.504 to 0.612) | 2.1 (1.3 to 3.4) | -1.9 (-3.0 to -0.7) |
| Google, tables only | 0.545 (0.480 to 0.604) | 0.606 (0.546 to 0.669) | 0.616 (0.548 to 0.684) | 7.2 (6.1 to 8.4) | -7.2 (-8.4 to -6.1) |
| Average of GBM and Google | 0.669 (0.616 to 0.717) | 0.658 (0.597 to 0.719) | 0.564 (0.516 to 0.616) | 3.5 (2.4 to 5.2) | +0.9 (-0.7 to +2.5) |
| The product's past return rate | 0.473 (0.405 to 0.533) | 0.567 (0.510 to 0.626) | 0.640 (0.569 to 0.714) | 9.1 (8.1 to 10.3) | -9.1 (-10.3 to -8.1) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.778 (0.720 to 0.830) | 0.486 (0.433 to 0.540) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.120 (-0.156 to -0.088) | -0.035 (-0.063 to -0.009) | +0.030 (+0.016 to +0.044) |
| Regression minus Google | -0.081 (-0.160 to -0.004) | -0.064 (-0.134 to +0.006) | -0.005 (-0.084 to +0.078) |
| Regression minus GBM + Google | -0.057 (-0.089 to -0.026) | -0.013 (-0.037 to +0.011) | +0.002 (-0.011 to +0.014) |
| GBM minus Google | +0.039 (-0.027 to +0.103) | -0.029 (-0.089 to +0.032) | -0.035 (-0.108 to +0.041) |
| GBM minus GBM + Google | +0.062 (+0.048 to +0.078) | +0.023 (+0.009 to +0.038) | -0.029 (-0.042 to -0.016) |
| Google minus GBM + Google | +0.023 (-0.048 to +0.100) | +0.052 (-0.019 to +0.122) | +0.007 (-0.080 to +0.090) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.1% (8.8% to 11.5%) | 18.3% (15.5% to 20.6%) | 32.0% (29.2% to 35.1%) |
| GBM | 10.7% (9.5% to 12.4%) | 20.9% (18.3% to 22.8%) | 36.1% (32.8% to 39.1%) |
| Google | 7.1% (5.3% to 9.1%) | 16.0% (13.5% to 18.3%) | 29.1% (26.2% to 32.1%) |
| GBM + Google | 10.0% (8.9% to 11.8%) | 20.0% (17.3% to 22.1%) | 34.4% (31.5% to 37.8%) |
| GBM, same formula without Google | 10.7% (9.5% to 12.4%) | 20.9% (18.3% to 22.8%) | 36.1% (32.8% to 39.1%) |
| GBM, tables only | 9.6% (8.2% to 11.3%) | 18.7% (15.6% to 21.1%) | 32.5% (29.7% to 35.5%) |
| GBM told the facts by hand | 11.4% (10.0% to 13.1%) | 22.3% (20.4% to 24.5%) | 38.4% (36.0% to 41.5%) |
| Google, tables only | 10.1% (8.7% to 11.6%) | 19.0% (16.8% to 21.5%) | 34.4% (31.2% to 36.8%) |
| Average of GBM and Google | 11.5% (9.6% to 12.9%) | 19.1% (16.7% to 21.6%) | 33.0% (29.8% to 35.7%) |
| The product's past return rate | 8.9% (7.9% to 9.9%) | 16.7% (15.2% to 18.1%) | 30.7% (28.1% to 32.5%) |
| True odds (the ceiling) | 14.5% (13.6% to 15.4%) | 26.7% (25.2% to 28.1%) | 46.2% (44.2% to 48.2%) |

## Twins: 183 pairs, 149 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 149 | All pairs, 183 | The other customer told something that is no problem with this product, 88 | The other customer told only of something that is over, and said so, 34 | The other customer told only of somebody else's problem (few), 27 | The other customer told nothing on the subject, 34 |
|---|---|---|---|---|---|---|
| Regression | 59.1% (51.0% to 67.1%) | 55.2% (47.9% to 62.8%) | 61.4% (50.9% to 70.9%) | 61.8% (44.1% to 76.5%) | 48.1% (29.6% to 66.7%) | 38.2% (23.5% to 55.9%) |
| GBM | 78.5% (71.3% to 84.6%) | 72.7% (65.8% to 78.7%) | 78.4% (68.7% to 86.4%) | 79.4% (63.2% to 91.2%) | 77.8% (59.2% to 92.6%) | 47.1% (29.4% to 64.7%) |
| Google | 87.2% (80.9% to 92.6%) | 86.3% (80.6% to 91.3%) | 84.1% (75.0% to 90.9%) | 94.1% (80.9% to 100.0%) | 88.9% (71.9% to 100.0%) | 82.3% (66.5% to 94.1%) |
| GBM + Google | 68.5% (60.6% to 75.8%) | 63.4% (56.2% to 70.5%) | 68.2% (57.9% to 77.3%) | 70.6% (53.8% to 85.3%) | 66.7% (47.8% to 85.2%) | 41.2% (23.5% to 58.8%) |
| GBM, same formula without Google | 78.5% (71.3% to 84.6%) | 72.7% (65.8% to 78.7%) | 78.4% (68.7% to 86.4%) | 79.4% (63.2% to 91.2%) | 77.8% (59.2% to 92.6%) | 47.1% (29.4% to 64.7%) |
| GBM, tables only | 60.4% (52.4% to 67.9%) | 55.2% (47.9% to 62.3%) | 60.2% (49.8% to 70.5%) | 61.8% (44.1% to 76.5%) | 59.3% (40.7% to 77.8%) | 32.4% (17.6% to 50.0%) |
| GBM told the facts by hand | 92.0% (86.5% to 96.0%) | 90.2% (85.0% to 94.5%) | 97.7% (92.1% to 100.0%) | 73.5% (56.9% to 88.2%) | 96.3% (81.7% to 100.0%) | 82.3% (66.5% to 94.1%) |
| Google, tables only | 62.4% (54.4% to 70.5%) | 56.8% (49.2% to 63.9%) | 59.1% (48.6% to 69.3%) | 73.5% (56.9% to 88.2%) | 59.3% (40.7% to 77.8%) | 32.4% (17.6% to 50.0%) |
| Average of GBM and Google | 89.9% (84.0% to 94.0%) | 87.4% (81.8% to 91.8%) | 87.5% (79.0% to 93.2%) | 91.2% (77.0% to 100.0%) | 96.3% (81.7% to 100.0%) | 76.5% (60.0% to 91.2%) |
| The product's past return rate | 50.0% (42.1% to 57.9%) | 50.0% (42.8% to 57.2%) | 50.0% (39.8% to 60.2%) | 50.0% (34.1% to 65.9%) | 50.0% (32.4% to 67.7%) | 50.0% (34.1% to 65.9%) |
| True odds (the ceiling) | 97.3% (93.3% to 99.3%) | 97.3% (93.8% to 99.5%) | 96.6% (90.5% to 100.0%) | 100.0% (89.8% to 100.0%) | 96.3% (81.7% to 100.0%) | 97.1% (85.1% to 100.0%) |
| Google, no photos | 84.6% (77.9% to 89.9%) | 81.4% (75.2% to 86.9%) | 79.5% (70.0% to 87.5%) | 94.1% (80.9% to 100.0%) | 88.9% (71.9% to 100.0%) | 67.7% (50.8% to 82.3%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.3% (42.4% to 58.2%) | 50.3% (43.1% to 57.4%) |
| More returns refused | 49.7% (41.8% to 57.6%) | 49.7% (42.6% to 56.9%) |
| More text by the customer | 56.4% (48.3% to 64.5%) | 54.4% (47.1% to 61.5%) |
| More conversations | 51.7% (43.7% to 59.6%) | 50.5% (43.4% to 57.7%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 41 | 0.78 (0.58 to 0.90) | 0.81 (0.63 to 0.90) | 0.41 (0.11 to 0.67) | 0.82 (0.64 to 0.91) |
| Runs into something told in words only | 36 | 0.78 (0.52 to 0.91) | 0.80 (0.58 to 0.91) | 0.32 (-0.01 to 0.63) | 0.80 (0.56 to 0.91) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 4 | 1.00 | 1.00 | 1.00 | 1.00 |
| Runs into something never told | 50 | 0.71 (0.50 to 0.84) | 0.71 (0.49 to 0.84) | 0.66 (0.44 to 0.81) | 0.71 (0.50 to 0.85) |
| Runs into nothing | 2,107 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.86) |
| False lead: told, but said to be over, or no problem here | 194 | 0.88 (0.82 to 0.92) | 0.86 (0.80 to 0.91) | 0.75 (0.67 to 0.82) | 0.86 (0.79 to 0.90) |
| Last contact by email | 790 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.78 (0.74 to 0.80) | 0.85 (0.83 to 0.87) |
| Last contact by chat | 541 | 0.80 (0.76 to 0.84) | 0.81 (0.77 to 0.84) | 0.73 (0.68 to 0.77) | 0.80 (0.76 to 0.84) |
| Last contact by phone | 867 | 0.84 (0.82 to 0.86) | 0.86 (0.83 to 0.88) | 0.78 (0.74 to 0.81) | 0.85 (0.83 to 0.87) |
| 1 conversation | 356 | 0.77 (0.72 to 0.81) | 0.79 (0.74 to 0.83) | 0.75 (0.69 to 0.79) | 0.78 (0.74 to 0.82) |
| 2 or 3 conversations | 620 | 0.83 (0.80 to 0.86) | 0.84 (0.80 to 0.86) | 0.78 (0.73 to 0.81) | 0.83 (0.80 to 0.86) |
| 4 to 7 conversations | 628 | 0.83 (0.80 to 0.85) | 0.84 (0.81 to 0.86) | 0.75 (0.71 to 0.79) | 0.84 (0.81 to 0.86) |
| 8 or more conversations | 594 | 0.87 (0.85 to 0.89) | 0.88 (0.86 to 0.90) | 0.78 (0.74 to 0.81) | 0.88 (0.85 to 0.90) |
| Was denied a return before | 415 | 0.84 (0.80 to 0.87) | 0.84 (0.80 to 0.87) | 0.73 (0.68 to 0.78) | 0.84 (0.81 to 0.87) |
| Told the shop a fact while being denied a return (few) | 2 | -1.00 | 1.00 | 1.00 | -1.00 |
| Never denied a return | 1,783 | 0.83 (0.81 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.82 to 0.85) |
| Had an approved return that was never sent | 449 | 0.83 (0.79 to 0.86) | 0.85 (0.81 to 0.88) | 0.79 (0.75 to 0.83) | 0.84 (0.80 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| No approved return left unsent | 1,749 | 0.83 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| Customer for less than a year | 282 | 0.76 (0.71 to 0.81) | 0.77 (0.72 to 0.82) | 0.68 (0.61 to 0.75) | 0.77 (0.72 to 0.82) |
| Customer for a year or more | 1,916 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| On sale for less than 3 months | 127 | 0.78 (0.69 to 0.85) | 0.81 (0.73 to 0.87) | 0.68 (0.57 to 0.76) | 0.81 (0.73 to 0.87) |
| On sale for 3 months or more | 2,071 | 0.83 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.82 to 0.85) |
| No photo in any conversation | 1,359 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.73 to 0.78) | 0.82 (0.80 to 0.84) |
| At least one photo | 839 | 0.85 (0.83 to 0.87) | 0.87 (0.84 to 0.88) | 0.77 (0.74 to 0.80) | 0.86 (0.84 to 0.88) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 169 | 78.7% (71.9% to 84.7%) | 135 | 91.1% (85.1% to 95.6%) | 83.0% (75.7% to 89.6%) |
| told by photo only | 45 | 37.8% (22.2% to 52.4%) | 44 | 72.7% (58.1% to 86.4%) | 43.2% (29.5% to 59.1%) |
| told in words and by photo (few) | 8 | 50.0% | 4 | 75.0% | 50.0% |
| never told | 48 | 4.2% (0.0% to 14.0%) | 0 | - | - |
| told less than 3 months ago (few) | 15 | 60.0% (33.3% to 80.2%) | 3 | 100.0% | 66.7% |
| told 3 to 12 months ago | 52 | 73.1% (59.6% to 84.6%) | 43 | 90.7% (78.4% to 97.7%) | 62.8% (47.9% to 76.7%) |
| told 1 to 2 years ago | 42 | 66.7% (51.5% to 81.0%) | 36 | 83.3% (68.1% to 94.4%) | 86.1% (71.3% to 97.2%) |
| told more than 2 years ago | 113 | 69.9% (60.7% to 77.9%) | 101 | 85.2% (76.9% to 92.1%) | 72.3% (62.8% to 80.2%) |
| told by email | 88 | 67.0% (56.7% to 76.1%) | 74 | 85.1% (75.3% to 93.2%) | 67.6% (56.3% to 77.1%) |
| told by chat | 62 | 67.7% (55.3% to 79.0%) | 51 | 80.4% (67.5% to 90.2%) | 66.7% (53.0% to 78.4%) |
| told by phone | 72 | 73.6% (62.4% to 83.3%) | 58 | 93.1% (83.6% to 98.3%) | 84.5% (73.1% to 93.1%) |
| told no fact while being denied a return | 217 | 69.1% (62.7% to 75.0%) | 178 | 87.1% (81.4% to 91.6%) | 72.5% (65.2% to 78.6%) |
| told a fact while being denied a return (few) | 5 | 80.0% | 5 | 60.0% | 80.0% |
| told no fact about a return approved but never sent | 220 | 69.5% (63.2% to 75.4%) | 182 | 86.3% (80.5% to 91.2%) | 72.5% (65.6% to 79.7%) |
| told a fact about a return approved but never sent (few) | 2 | 50.0% | 1 | 100.0% | 100.0% |
| 1 conversation | 36 | 72.2% (55.6% to 86.1%) | 32 | 84.4% (68.2% to 96.9%) | 75.0% (57.9% to 90.6%) |
| 2 or 3 conversations | 71 | 71.8% (60.5% to 81.7%) | 62 | 82.3% (71.0% to 90.3%) | 71.0% (58.7% to 80.8%) |
| 4 to 7 conversations | 67 | 67.2% (55.2% to 77.6%) | 58 | 87.9% (77.1% to 94.8%) | 81.0% (69.2% to 91.4%) |
| 8 or more conversations | 48 | 66.7% (52.4% to 79.6%) | 31 | 93.5% (79.3% to 100.0%) | 58.1% (38.7% to 74.2%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 17 | 52.9% (29.4% to 76.5%) | 14 | 78.6% (52.4% to 92.9%) | 64.3% (38.8% to 85.7%) | 11 | 0.0% (0.0% to 25.9%) |
| petite (few) | 16 | 43.8% (18.8% to 68.8%) | 12 | 83.3% (55.2% to 100.0%) | 75.0% (46.8% to 100.0%) | 17 | 5.9% (0.0% to 27.0%) |
| hates_assembly (few) | 14 | 50.0% (26.8% to 73.2%) | 13 | 69.2% (38.5% to 92.3%) | 53.8% (29.1% to 76.9%) | 2 | 0.0% |
| iphone_home (few) | 14 | 85.7% (60.1% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 100.0% (75.8% to 100.0%) | 19 | 0.0% (0.0% to 16.8%) |
| orders_to_compare (few) | 13 | 0.0% (0.0% to 22.8%) | 9 | 100.0% | 88.9% | 34 | 0.0% (0.0% to 11.0%) |
| wide_feet (few) | 10 | 100.0% (72.2% to 100.0%) | 6 | 100.0% | 83.3% | 7 | 14.3% |
| android_home (few) | 9 | 100.0% | 8 | 100.0% | 100.0% | 15 | 0.0% (0.0% to 20.4%) |
| no_apps (few) | 9 | 100.0% | 9 | 100.0% | 88.9% | 6 | 0.0% |
| helps_parent (few) | 7 | 14.3% | 5 | 60.0% | 40.0% | 13 | 0.0% (0.0% to 24.2%) |
| low_sugar (few) | 7 | 71.4% | 4 | 100.0% | 75.0% | 5 | 0.0% |
| sleeps_hot (few) | 7 | 100.0% | 6 | 100.0% | 100.0% | 3 | 33.3% |
| tiny_counter (few) | 7 | 85.7% | 7 | 85.7% | 57.1% | 10 | 0.0% (0.0% to 27.8%) |
| vegan (few) | 7 | 100.0% | 4 | 100.0% | 100.0% | 13 | 15.4% (0.0% to 42.2%) |
| wool_itch (few) | 7 | 100.0% | 6 | 83.3% | 66.7% | 17 | 0.0% (0.0% to 18.4%) |
| induction_hob (few) | 6 | 100.0% | 6 | 100.0% | 66.7% | 7 | 0.0% |
| no_plastic_food (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| between_sizes (few) | 5 | 60.0% | 3 | 66.7% | 66.7% | 23 | 13.0% (0.0% to 32.1%) |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 4 | 0.0% |
| hates_synthetics (few) | 5 | 60.0% | 3 | 100.0% | 66.7% | 26 | 7.7% (0.0% to 24.2%) |
| no_outdoor_space (few) | 5 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| partner_vetoes (few) | 5 | 80.0% | 4 | 100.0% | 50.0% | 13 | 0.0% (0.0% to 24.2%) |
| small_hands (few) | 5 | 60.0% | 5 | 60.0% | 60.0% | 3 | 0.0% |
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
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 2,107 | 39 | 0.958 (0.921 to 0.985) | 64.1% (48.2% to 79.0%) | 1.1% (0.6% to 1.6%) |
| twins | 366 | 183 | 0.917 (0.887 to 0.943) | 70.5% (63.4% to 76.6%) | 2.7% (0.5% to 6.2%) |

### What the photos add

Everyday orders with a photo in view, 838: ranking score 0.773 (0.737 to 0.802) with photos, 0.783 (0.750 to 0.812) without, difference -0.010 (-0.021 to -0.001).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 135 | 91.1% (85.1% to 95.6%) | 91.1% (85.1% to 95.6%) | +0.0 (-2.3 to +2.3) |
| told by photo only | 44 | 72.7% (58.1% to 86.4%) | 52.3% (37.9% to 66.2%) | +20.4 (+6.7 to +34.1) |
| told in words and by photo (few) | 4 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 61 | 34 | -0.10 (-0.28 to +0.09) | -0.02 (-0.18 to +0.14) | -0.08 (-0.25 to +0.08) |
| twins, over or somebody else's, against all others | 61 | 122 | -0.24 (-0.41 to -0.09) | -0.07 (-0.20 to +0.06) | -0.13 (-0.25 to +0.00) |
| twins, over | 34 | 34 | -0.08 (-0.33 to +0.15) | +0.04 (-0.15 to +0.22) | -0.06 (-0.24 to +0.11) |
| twins, somebody else's | 27 | 34 | -0.11 (-0.33 to +0.06) | -0.08 (-0.29 to +0.12) | -0.10 (-0.31 to +0.10) |
| twins, no problem with this product | 88 | 34 | +0.17 (-0.04 to +0.37) | +0.05 (-0.11 to +0.22) | +0.05 (-0.12 to +0.21) |
| everyday, any | 178 | 1842 | +0.10 (-0.01 to +0.21) | +0.04 (-0.04 to +0.12) | +0.04 (-0.04 to +0.12) |
| everyday, over | 3 | 1842 | -0.38 (-2.18 to +0.99) | +0.01 (-1.03 to +0.81) | -0.19 (-1.03 to +0.50) |
| everyday, no problem with this product | 175 | 1842 | +0.11 (+0.01 to +0.21) | +0.04 (-0.05 to +0.11) | +0.04 (-0.05 to +0.12) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 2,565 | 0 | 0 | 17,701,304 | 5,298 | 41,484 | 0.64 |
| test | tables | 2,567 | 0 | 0 | 10,655,737 | 3,261 | 24,889 | 0.48 |
| test | no_photos | 979 | 0 | 0 | 8,740,044 | 7,615 | 39,844 | 0.58 |
| past | messy | 1,275 | 0 | 0 | 5,387,496 | 3,165 | 27,240 | 0.52 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KSW64QEAMMW | High-Speed Blender, 64 oz | 12% | 18% | 54% | 14% | 36% | no |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 28% | 71% | yes |
| Twins: told something that is no problem with this product | KQQ6RAM4P59 | Petite Knit Pajama Set | 21% | 22% | 20% | 20% | 13% | no |
| Twins: told only old news or somebody else's problem | K93ZBJBVXJ2 | Fleece Donut Dog Bed, 30 in | 11% | 10% | 16% | 10% | 6% | no |
| Twins: told nothing on the subject | KAM9JGRTNMD | Tufted Chaise Lounge | 13% | 13% | 17% | 12% | 3% | yes |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 29% | 70% | yes |
| Everyday: runs into something a photo showed | KCJYYG6G93F | Plastic Food Container Set, 40 Pieces | 10% | 14% | 15% | 14% | 23% | no |
| Everyday: runs into something never told | KKMFKY9F5VM | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 25% | 90% | yes |
| Everyday: a false lead | KMQ22566G7S | Leather Wallet Case for 6.1 in Phones | 13% | 11% | 12% | 11% | 7% | no |
| Everyday: runs into nothing and came back | KQN9A3N368N | Electric One-Hand Pruner, Cordless | 15% | 16% | 19% | 15% | 12% | yes |
| Everyday: runs into nothing and was kept | KWBGD4H3G48 | Magnetic Clasp Bracelet, Easy On | 12% | 10% | 11% | 10% | 8% | no |
| All test orders: the customer told a fact while being denied a return | KP7K9TY22FN | Giant Breed Orthopedic Bed, 54 in | 18% | 23% | 21% | 21% | 28% | no |
