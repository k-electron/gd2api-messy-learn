# Report: live-test

> **PROVISIONAL: 13,973 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 7,156 of 9,410 past orders.**

Made 2027-01-01 19:53 UTC from 13,973 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.089 to -0.076), n = 11,897 of 4,110 customers<br>What M1 can show is limited: 232 of these orders (1.9% (1.7% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.011 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.089 to -0.076), n = 11,897 of 4,110 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 11,897 of 4,110 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.002). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.028 to -0.020), n = 11,897 of 4,110 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.1% (83.6% to 88.5%), n = 820<br>Google minus GBM, hard twins: right twins +8.3 (+5.1 to +11.5) points, n = 820<br>Hard pairs whose other customer told of something harmless here, 525: Google 84.2% (80.8% to 87.2%), GBM 75.8% (72.0% to 79.4%).<br>Hard pairs whose other customer told of something over, and said so, 146: Google 91.1% (85.4% to 95.2%), GBM 81.5% (74.4% to 87.7%).<br>Of these, an agent answered that it does not stand in the way, 76: Google 89.5% (80.6% to 96.0%), GBM 73.7% (62.8% to 82.9%).<br>Of these, an agent did not answer that it does not stand in the way, 70: Google 92.9% (84.3% to 98.6%), GBM 90.0% (80.8% to 97.1%).<br>Hard pairs whose other customer told of somebody else's problem, 149: Google 87.9% (81.7% to 93.3%), GBM 81.2% (74.2% to 87.2%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (3.0 to 3.6) points, n = 11,897 of 4,110 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+3.0 to +3.6) points, n = 11,897 of 4,110 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.8% (71.2% to 85.4%), n = 137<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.3% (53.0% to 69.3%), n = 137<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.5 (+10.5 to +24.4) points, n = 137<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 137 pairs: 78.8% (71.2% to 85.4%) with photos, 61.3% (53.0% to 69.3%) without. The photos move Google from the wrong customer to the right one in 26 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 96 pairs remain without the 41 in which a customer's words describe another view than the picture: 79.2% (70.0% to 87.5%) with photos, 59.4% (49.4% to 68.8%) without. The photos move Google from the wrong customer to the right one in 20 pairs and from the right one to the wrong one in 1.<br>All 150 hard pairs told by photo only: 79.3% (72.2% to 86.0%) with photos, 61.3% (53.3% to 69.3%) without. The photos move Google from the wrong customer to the right one in 29 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.3% (46.4% to 62.1%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.024 (-0.067 to 0.117), n = 218 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 11,897 of 4,110 customers<br>The gain is too small to matter. |

## Everyday orders: 11,897, of 4,110 customers

Orders of one customer are alike, so they tell as much as 6,690 independent orders would about the true odds, and as 10,464 about what came back.

13.8% (13.2% to 14.5%) came back. Saying that of every order would give a log loss of 0.402 (0.390 to 0.414).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.822 to 0.838) | 0.745 (0.732 to 0.758) | 0.354 (0.343 to 0.365) | 0.3 (0.2 to 0.6) | +0.3 (+0.1 to +0.6) |
| GBM | 0.839 (0.831 to 0.846) | 0.750 (0.737 to 0.762) | 0.352 (0.341 to 0.363) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google | 0.757 (0.747 to 0.766) | 0.725 (0.711 to 0.738) | 0.372 (0.361 to 0.382) | 3.3 (3.0 to 3.6) | +3.3 (+3.0 to +3.6) |
| GBM + Google | 0.838 (0.831 to 0.846) | 0.749 (0.737 to 0.762) | 0.352 (0.341 to 0.363) | 0.5 (0.4 to 0.7) | -0.1 (-0.3 to +0.2) |
| GBM, same formula without Google | 0.839 (0.831 to 0.846) | 0.750 (0.737 to 0.762) | 0.352 (0.341 to 0.363) | 0.4 (0.3 to 0.6) | -0.0 (-0.2 to +0.2) |
| GBM, tables only | 0.839 (0.832 to 0.847) | 0.748 (0.735 to 0.761) | 0.353 (0.342 to 0.364) | 0.4 (0.3 to 0.7) | +0.3 (+0.1 to +0.5) |
| GBM told the facts by hand | 0.840 (0.833 to 0.848) | 0.752 (0.740 to 0.765) | 0.351 (0.340 to 0.361) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.4) |
| Google, tables only | 0.781 (0.771 to 0.790) | 0.728 (0.714 to 0.742) | 0.363 (0.352 to 0.374) | 1.1 (0.9 to 1.4) | +1.1 (+0.8 to +1.3) |
| Average of GBM and Google | 0.814 (0.806 to 0.822) | 0.742 (0.729 to 0.755) | 0.357 (0.347 to 0.367) | 1.8 (1.5 to 2.0) | +1.8 (+1.5 to +2.0) |
| The product's past return rate | 0.768 (0.758 to 0.778) | 0.720 (0.707 to 0.733) | 0.365 (0.354 to 0.376) | 0.3 (0.2 to 0.6) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.799 to 0.822) | 0.312 (0.301 to 0.323) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.011 to -0.007) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.067 to +0.080) | +0.020 (+0.014 to +0.027) | -0.018 (-0.021 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.011 to -0.006) | -0.004 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.082 (+0.076 to +0.089) | +0.025 (+0.019 to +0.031) | -0.019 (-0.023 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.081 (-0.088 to -0.075) | -0.025 (-0.030 to -0.019) | +0.019 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 16.0% (15.3% to 16.6%) | 28.2% (27.4% to 29.0%) | 46.5% (45.6% to 47.4%) |
| GBM | 16.5% (15.9% to 17.2%) | 28.8% (28.0% to 29.6%) | 47.4% (46.5% to 48.3%) |
| Google | 14.3% (13.7% to 15.0%) | 25.9% (25.1% to 26.9%) | 43.8% (42.8% to 44.7%) |
| GBM + Google | 16.7% (16.0% to 17.4%) | 28.9% (28.0% to 29.7%) | 47.4% (46.6% to 48.3%) |
| GBM, same formula without Google | 16.5% (15.9% to 17.2%) | 28.8% (28.0% to 29.6%) | 47.4% (46.5% to 48.3%) |
| GBM, tables only | 16.3% (15.6% to 16.9%) | 28.4% (27.6% to 29.3%) | 46.8% (46.0% to 47.8%) |
| GBM told the facts by hand | 16.9% (16.3% to 17.6%) | 29.0% (28.2% to 29.9%) | 47.6% (46.7% to 48.5%) |
| Google, tables only | 14.9% (14.2% to 15.6%) | 26.4% (25.6% to 27.2%) | 44.4% (43.5% to 45.3%) |
| Average of GBM and Google | 16.0% (15.3% to 16.7%) | 27.7% (26.9% to 28.6%) | 46.2% (45.3% to 47.2%) |
| The product's past return rate | 13.1% (12.4% to 13.7%) | 24.3% (23.4% to 25.1%) | 42.8% (41.9% to 43.8%) |
| True odds (the ceiling) | 25.1% (24.6% to 25.6%) | 39.1% (38.5% to 39.8%) | 56.6% (56.0% to 57.3%) |

## Twin orders: 2,076, of 2,076 customers

25.5% (23.8% to 27.3%) came back. Saying that of every order would give a log loss of 0.568 (0.549 to 0.587).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.538 (0.510 to 0.563) | 0.645 (0.618 to 0.670) | 0.576 (0.543 to 0.608) | 8.7 (8.2 to 9.2) | -8.6 (-9.0 to -8.1) |
| GBM | 0.671 (0.648 to 0.691) | 0.685 (0.659 to 0.709) | 0.544 (0.514 to 0.573) | 6.9 (6.4 to 7.3) | -6.9 (-7.3 to -6.4) |
| Google | 0.660 (0.637 to 0.681) | 0.671 (0.647 to 0.696) | 0.603 (0.579 to 0.629) | 8.7 (8.1 to 9.7) | +8.5 (+7.6 to +9.5) |
| GBM + Google | 0.706 (0.685 to 0.725) | 0.695 (0.668 to 0.719) | 0.536 (0.508 to 0.564) | 6.4 (5.9 to 6.9) | -6.4 (-6.9 to -5.9) |
| GBM, same formula without Google | 0.671 (0.648 to 0.691) | 0.685 (0.659 to 0.709) | 0.545 (0.515 to 0.574) | 7.2 (6.7 to 7.6) | -7.2 (-7.6 to -6.7) |
| GBM, tables only | 0.544 (0.516 to 0.569) | 0.641 (0.615 to 0.667) | 0.579 (0.545 to 0.610) | 8.9 (8.5 to 9.4) | -8.9 (-9.3 to -8.4) |
| GBM told the facts by hand | 0.795 (0.779 to 0.810) | 0.727 (0.701 to 0.750) | 0.506 (0.482 to 0.529) | 1.7 (1.3 to 2.2) | -1.7 (-2.2 to -1.2) |
| Google, tables only | 0.524 (0.495 to 0.551) | 0.635 (0.610 to 0.661) | 0.579 (0.547 to 0.610) | 7.6 (7.0 to 8.1) | -6.9 (-7.4 to -6.4) |
| Average of GBM and Google | 0.712 (0.692 to 0.731) | 0.690 (0.666 to 0.714) | 0.526 (0.504 to 0.549) | 2.8 (2.3 to 3.4) | +0.8 (+0.2 to +1.5) |
| The product's past return rate | 0.493 (0.464 to 0.520) | 0.626 (0.601 to 0.651) | 0.585 (0.551 to 0.617) | 9.0 (8.6 to 9.6) | -9.0 (-9.6 to -8.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.784 (0.763 to 0.806) | 0.466 (0.443 to 0.490) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.133 (-0.147 to -0.120) | -0.040 (-0.052 to -0.028) | +0.032 (+0.026 to +0.039) |
| Regression minus Google | -0.122 (-0.152 to -0.092) | -0.027 (-0.053 to -0.002) | -0.027 (-0.057 to +0.002) |
| Regression minus GBM + Google | -0.168 (-0.184 to -0.153) | -0.050 (-0.063 to -0.036) | +0.040 (+0.033 to +0.048) |
| GBM minus Google | +0.011 (-0.014 to +0.035) | +0.013 (-0.009 to +0.036) | -0.059 (-0.087 to -0.034) |
| GBM minus GBM + Google | -0.035 (-0.040 to -0.030) | -0.010 (-0.014 to -0.005) | +0.008 (+0.005 to +0.010) |
| Google minus GBM + Google | -0.046 (-0.068 to -0.024) | -0.023 (-0.043 to -0.003) | +0.067 (+0.043 to +0.092) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.6% (8.0% to 9.7%) | 17.6% (16.5% to 18.6%) | 31.4% (30.2% to 32.8%) |
| GBM | 10.1% (9.3% to 10.9%) | 19.7% (18.6% to 20.8%) | 35.8% (34.5% to 37.0%) |
| Google | 8.5% (7.8% to 9.2%) | 17.2% (16.3% to 18.1%) | 32.3% (31.0% to 33.6%) |
| GBM + Google | 10.5% (9.8% to 11.3%) | 20.0% (18.9% to 21.0%) | 36.7% (35.3% to 37.8%) |
| GBM, same formula without Google | 10.1% (9.3% to 10.9%) | 19.7% (18.6% to 20.8%) | 35.8% (34.5% to 37.0%) |
| GBM, tables only | 8.6% (7.9% to 9.4%) | 17.1% (16.1% to 18.3%) | 32.0% (30.7% to 33.3%) |
| GBM told the facts by hand | 11.9% (11.3% to 12.5%) | 22.7% (21.8% to 23.6%) | 39.7% (38.5% to 40.8%) |
| Google, tables only | 8.4% (7.6% to 9.4%) | 16.9% (15.8% to 18.1%) | 31.8% (30.5% to 33.0%) |
| Average of GBM and Google | 11.1% (10.4% to 11.9%) | 19.7% (18.9% to 20.9%) | 34.4% (33.1% to 35.6%) |
| The product's past return rate | 8.6% (8.1% to 9.2%) | 16.5% (15.8% to 17.3%) | 30.1% (29.2% to 31.3%) |
| True odds (the ceiling) | 14.7% (14.3% to 15.1%) | 26.7% (26.1% to 27.4%) | 46.3% (45.4% to 47.1%) |

## Twins: 1,038 pairs, 820 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 820 | All pairs, 1,038 | The other customer told something that is no problem with this product, 525 | The other customer told only of something that is over, and said so, 146 | The other customer told only of somebody else's problem, 149 | The other customer told nothing on the subject, 218 |
|---|---|---|---|---|---|---|
| Regression | 53.4% (50.0% to 57.0%) | 50.9% (47.7% to 53.9%) | 52.2% (47.9% to 56.4%) | 53.4% (45.2% to 61.3%) | 57.7% (49.7% to 65.4%) | 41.3% (34.8% to 48.6%) |
| GBM | 77.8% (74.8% to 80.6%) | 74.4% (71.6% to 77.2%) | 75.8% (72.0% to 79.4%) | 81.5% (74.4% to 87.7%) | 81.2% (74.2% to 87.2%) | 61.5% (54.9% to 67.9%) |
| Google | 86.1% (83.6% to 88.5%) | 85.8% (83.6% to 88.0%) | 84.2% (80.8% to 87.1%) | 91.1% (85.4% to 95.2%) | 87.9% (81.7% to 93.3%) | 84.9% (79.5% to 89.5%) |
| GBM + Google | 84.8% (82.1% to 87.1%) | 82.5% (80.0% to 84.9%) | 83.4% (80.0% to 86.5%) | 87.0% (80.6% to 91.8%) | 87.2% (80.9% to 92.6%) | 73.9% (67.6% to 79.4%) |
| GBM, same formula without Google | 77.8% (74.8% to 80.6%) | 74.4% (71.6% to 77.2%) | 75.8% (72.0% to 79.4%) | 81.5% (74.4% to 87.7%) | 81.2% (74.2% to 87.2%) | 61.5% (54.9% to 67.9%) |
| GBM, tables only | 53.4% (50.0% to 56.8%) | 50.2% (47.1% to 53.3%) | 50.7% (46.4% to 54.9%) | 56.9% (48.7% to 64.6%) | 59.7% (51.7% to 67.3%) | 38.1% (31.6% to 45.0%) |
| GBM told the facts by hand | 93.4% (91.5% to 95.0%) | 93.5% (91.9% to 94.9%) | 96.6% (94.7% to 97.9%) | 77.4% (70.0% to 83.6%) | 98.0% (94.2% to 100.0%) | 94.0% (90.1% to 96.8%) |
| Google, tables only | 53.9% (50.5% to 57.4%) | 51.8% (48.6% to 54.9%) | 50.7% (46.4% to 54.9%) | 61.0% (52.9% to 69.2%) | 58.4% (50.4% to 66.4%) | 44.0% (37.2% to 50.9%) |
| Average of GBM and Google | 87.9% (85.5% to 90.0%) | 87.1% (84.9% to 89.2%) | 86.1% (82.9% to 88.9%) | 91.8% (86.2% to 95.9%) | 90.6% (84.9% to 94.6%) | 83.9% (78.5% to 88.5%) |
| The product's past return rate | 50.0% (46.6% to 53.4%) | 50.0% (47.0% to 53.0%) | 50.0% (45.7% to 54.3%) | 50.0% (42.0% to 58.0%) | 50.0% (42.1% to 57.9%) | 50.0% (43.4% to 56.6%) |
| True odds (the ceiling) | 98.2% (97.0% to 99.0%) | 98.3% (97.3% to 99.0%) | 98.5% (97.0% to 99.4%) | 99.3% (96.2% to 100.0%) | 96.0% (91.5% to 98.7%) | 98.6% (96.0% to 100.0%) |
| Google, no photos | 82.7% (79.9% to 85.2%) | 81.8% (79.3% to 84.1%) | 80.2% (76.6% to 83.4%) | 89.7% (83.7% to 94.5%) | 84.6% (77.9% to 89.9%) | 78.4% (72.5% to 83.5%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.7% to 53.5%) | 50.1% (47.1% to 53.2%) |
| More returns refused | 49.9% (46.5% to 53.3%) | 50.0% (47.0% to 53.1%) |
| More text by the customer | 50.2% (46.8% to 53.7%) | 50.0% (47.0% to 53.2%) |
| More conversations | 49.5% (46.0% to 52.9%) | 49.3% (46.3% to 52.4%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 232 | 0.68 (0.59 to 0.76) | 0.71 (0.62 to 0.78) | 0.34 (0.21 to 0.46) | 0.72 (0.63 to 0.79) |
| Runs into something told in words only | 194 | 0.68 (0.57 to 0.77) | 0.69 (0.58 to 0.78) | 0.29 (0.14 to 0.43) | 0.70 (0.59 to 0.78) |
| Runs into something told by photo only (few) | 7 | 0.46 | 0.36 | 0.18 | 0.36 |
| Runs into something told in words and by photo (few) | 31 | 0.69 (0.40 to 0.87) | 0.76 (0.53 to 0.90) | 0.59 (0.28 to 0.77) | 0.77 (0.57 to 0.89) |
| Runs into something never told | 307 | 0.76 (0.69 to 0.81) | 0.76 (0.70 to 0.81) | 0.69 (0.61 to 0.75) | 0.76 (0.69 to 0.81) |
| Runs into nothing | 11,358 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 998 | 0.85 (0.83 to 0.87) | 0.85 (0.83 to 0.88) | 0.72 (0.69 to 0.76) | 0.85 (0.82 to 0.87) |
| Last contact by email | 4,222 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 2,939 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by phone | 4,736 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| 1 conversation | 2,029 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 3,207 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,419 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 3,242 | 0.86 (0.85 to 0.87) | 0.87 (0.86 to 0.88) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.88) |
| Was denied a return before | 2,407 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.74 (0.72 to 0.77) | 0.84 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 52 | 0.67 (0.43 to 0.80) | 0.76 (0.56 to 0.87) | 0.58 (0.33 to 0.74) | 0.75 (0.54 to 0.87) |
| Never denied a return | 9,490 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,451 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.87) | 0.77 (0.76 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 23 | 0.73 (0.30 to 0.92) | 0.82 (0.49 to 0.95) | 0.84 (0.56 to 0.96) | 0.83 (0.52 to 0.96) |
| No approved return left unsent | 9,446 | 0.83 (0.82 to 0.84) | 0.83 (0.83 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.83 to 0.84) |
| Customer for less than a year | 1,526 | 0.77 (0.74 to 0.79) | 0.77 (0.74 to 0.79) | 0.72 (0.68 to 0.74) | 0.77 (0.74 to 0.79) |
| Customer for a year or more | 10,371 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 735 | 0.69 (0.65 to 0.73) | 0.72 (0.68 to 0.76) | 0.60 (0.55 to 0.64) | 0.71 (0.67 to 0.75) |
| On sale for 3 months or more | 11,162 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 7,305 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 4,592 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 964 | 75.0% (72.1% to 77.8%) | 785 | 87.5% (85.0% to 89.8%) | 81.3% (78.4% to 84.1%) |
| told by photo only | 218 | 45.4% (38.9% to 52.8%) | 212 | 77.8% (71.7% to 83.0%) | 47.6% (40.6% to 54.4%) |
| told in words and by photo | 71 | 81.7% (71.2% to 90.4%) | 41 | 95.1% (83.9% to 100.0%) | 80.5% (66.0% to 92.7%) |
| never told | 299 | 1.7% (0.3% to 3.9%) | 0 | - | - |
| told less than 3 months ago | 84 | 67.9% (56.8% to 77.6%) | 45 | 95.6% (85.2% to 100.0%) | 75.6% (61.3% to 86.7%) |
| told 3 to 12 months ago | 284 | 71.8% (66.0% to 77.7%) | 232 | 88.8% (84.0% to 92.2%) | 72.0% (65.9% to 78.0%) |
| told 1 to 2 years ago | 274 | 70.1% (64.4% to 75.5%) | 232 | 84.9% (79.7% to 88.9%) | 78.5% (72.7% to 84.0%) |
| told more than 2 years ago | 611 | 69.9% (66.1% to 73.5%) | 529 | 84.1% (80.8% to 87.2%) | 73.5% (69.6% to 77.7%) |
| told by email | 498 | 67.9% (63.6% to 72.1%) | 425 | 85.2% (81.5% to 88.5%) | 71.1% (66.6% to 75.3%) |
| told by chat | 343 | 65.9% (60.6% to 71.2%) | 277 | 84.8% (80.1% to 89.2%) | 70.8% (65.1% to 76.2%) |
| told by phone | 412 | 76.7% (72.3% to 80.7%) | 336 | 87.5% (83.5% to 90.8%) | 81.5% (77.0% to 85.7%) |
| told no fact while being denied a return | 1,190 | 69.9% (67.2% to 72.5%) | 985 | 86.1% (83.8% to 88.1%) | 74.2% (71.4% to 76.8%) |
| told a fact while being denied a return | 63 | 76.2% (64.3% to 85.9%) | 53 | 81.1% (68.6% to 90.6%) | 77.4% (64.5% to 88.7%) |
| told no fact about a return approved but never sent | 1,231 | 70.3% (67.7% to 73.1%) | 1,022 | 86.3% (84.1% to 88.3%) | 74.3% (71.5% to 76.8%) |
| told a fact about a return approved but never sent (few) | 22 | 63.6% (42.4% to 82.6%) | 16 | 56.2% (31.2% to 81.2%) | 81.2% (57.0% to 100.0%) |
| 1 conversation | 201 | 76.1% (69.7% to 81.6%) | 181 | 88.9% (83.5% to 93.4%) | 80.7% (74.3% to 86.2%) |
| 2 or 3 conversations | 397 | 72.5% (67.9% to 76.8%) | 358 | 84.1% (79.9% to 87.7%) | 73.5% (68.7% to 77.9%) |
| 4 to 7 conversations | 398 | 68.6% (63.8% to 73.2%) | 327 | 86.5% (82.4% to 89.9%) | 76.1% (71.2% to 80.7%) |
| 8 or more conversations | 257 | 64.6% (58.2% to 70.5%) | 172 | 84.9% (78.8% to 90.1%) | 66.3% (58.7% to 72.9%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 97 | 8.2% (3.1% to 15.5%) | 50 | 64.0% (50.0% to 76.0%) | 84.0% (71.5% to 92.0%) | 197 | 1.0% (0.0% to 5.5%) |
| petite | 78 | 64.1% (53.0% to 74.4%) | 57 | 84.2% (72.6% to 93.0%) | 64.9% (51.9% to 77.2%) | 106 | 8.5% (3.7% to 15.5%) |
| tall | 78 | 64.1% (52.4% to 75.3%) | 49 | 81.6% (68.6% to 91.8%) | 73.5% (59.7% to 85.7%) | 67 | 3.0% (0.0% to 10.3%) |
| iphone_home | 63 | 79.4% (67.8% to 88.9%) | 55 | 87.3% (76.0% to 94.5%) | 96.4% (87.7% to 100.0%) | 105 | 0.9% (0.0% to 5.2%) |
| hates_assembly | 58 | 53.4% (40.8% to 65.7%) | 56 | 75.0% (62.3% to 85.7%) | 66.1% (53.0% to 78.6%) | 24 | 0.0% (0.0% to 13.8%) |
| android_home | 57 | 84.2% (72.6% to 93.0%) | 51 | 94.1% (84.1% to 100.0%) | 98.0% (89.7% to 100.0%) | 69 | 0.0% (0.0% to 5.5%) |
| hates_synthetics | 57 | 75.4% (62.9% to 86.2%) | 47 | 91.5% (80.1% to 97.9%) | 87.2% (74.8% to 95.7%) | 137 | 3.6% (0.8% to 8.3%) |
| wool_itch | 48 | 93.8% (83.2% to 100.0%) | 34 | 94.1% (80.9% to 100.0%) | 55.9% (38.2% to 73.5%) | 102 | 2.0% (0.0% to 6.9%) |
| no_apps | 47 | 93.6% (82.8% to 100.0%) | 47 | 97.9% (88.9% to 100.0%) | 97.9% (88.9% to 100.0%) | 34 | 2.9% (0.0% to 14.9%) |
| wide_feet | 47 | 100.0% (92.1% to 100.0%) | 36 | 91.7% (78.2% to 100.0%) | 61.1% (44.4% to 77.8%) | 53 | 9.4% (1.9% to 20.4%) |
| tiny_counter | 42 | 59.5% (44.5% to 73.8%) | 40 | 75.0% (59.8% to 87.5%) | 65.0% (49.5% to 80.0%) | 50 | 2.0% (0.0% to 10.5%) |
| partner_vetoes | 39 | 23.1% (10.5% to 38.6%) | 27 | 92.6% (76.6% to 100.0%) | 81.5% (63.3% to 92.7%) | 79 | 0.0% (0.0% to 5.3%) |
| vegan | 36 | 94.4% (81.8% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 61 | 6.6% (1.6% to 15.7%) |
| helps_parent | 34 | 8.8% (0.0% to 23.0%) | 32 | 62.5% (43.8% to 78.2%) | 53.1% (34.4% to 69.1%) | 59 | 1.7% (0.0% to 9.0%) |
| induction_hob | 34 | 100.0% (89.8% to 100.0%) | 33 | 100.0% (89.6% to 100.0%) | 63.6% (45.5% to 78.8%) | 45 | 2.2% (0.0% to 11.6%) |
| between_sizes | 33 | 63.6% (45.5% to 78.8%) | 29 | 72.4% (54.3% to 86.2%) | 75.9% (57.9% to 89.7%) | 98 | 11.2% (5.0% to 19.6%) |
| no_drilling | 33 | 100.0% (89.6% to 100.0%) | 31 | 96.8% (83.8% to 100.0%) | 77.4% (60.2% to 90.3%) | 38 | 0.0% (0.0% to 9.2%) |
| sleeps_hot | 30 | 96.7% (83.3% to 100.0%) | 28 | 96.4% (82.3% to 100.0%) | 78.6% (60.5% to 92.9%) | 20 | 10.0% (0.0% to 30.1%) |
| small_hands | 30 | 76.7% (59.1% to 90.0%) | 29 | 86.2% (69.4% to 96.5%) | 58.6% (37.9% to 75.9%) | 12 | 0.0% (0.0% to 24.2%) |
| low_sugar (few) | 28 | 89.3% (72.8% to 100.0%) | 22 | 100.0% (85.1% to 100.0%) | 68.2% (47.3% to 86.4%) | 30 | 0.0% (0.0% to 12.9%) |
| fragrance_sensitive (few) | 26 | 96.2% (81.1% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 66.7% (42.9% to 85.7%) | 27 | 0.0% (0.0% to 13.8%) |
| big_dog (few) | 23 | 91.3% (73.1% to 100.0%) | 19 | 79.0% (56.7% to 94.7%) | 63.2% (41.0% to 84.2%) | 22 | 0.0% (0.0% to 16.8%) |
| no_outdoor_space (few) | 22 | 100.0% (85.1% to 100.0%) | 18 | 94.4% (74.2% to 100.0%) | 83.3% (60.8% to 100.0%) | 29 | 0.0% (0.0% to 11.7%) |
| no_plastic_food (few) | 21 | 100.0% (84.5% to 100.0%) | 20 | 90.0% (69.9% to 100.0%) | 90.0% (69.9% to 100.0%) | 18 | 0.0% (0.0% to 17.6%) |
| back_injury (few) | 19 | 89.5% (68.6% to 100.0%) | 18 | 83.3% (60.8% to 100.0%) | 55.6% (33.3% to 77.8%) | 30 | 10.0% (0.0% to 25.7%) |
| heavy_chewer (few) | 19 | 79.0% (56.7% to 94.7%) | 19 | 89.5% (68.6% to 100.0%) | 63.2% (36.8% to 84.2%) | 24 | 4.2% (0.0% to 20.2%) |
| nickel_allergy (few) | 19 | 94.7% (75.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 58.8% (35.3% to 82.3%) | 14 | 0.0% (0.0% to 21.5%) |
| picky_cat (few) | 18 | 50.0% (27.8% to 72.2%) | 17 | 76.5% (52.7% to 94.1%) | 82.3% (59.0% to 100.0%) | 17 | 11.8% (0.0% to 35.2%) |
| low_vision (few) | 16 | 75.0% (50.0% to 93.8%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 22 | 0.0% (0.0% to 15.5%) |
| narrow_feet (few) | 16 | 81.2% (56.2% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (26.7% to 80.0%) | 29 | 3.5% (0.0% to 17.2%) |
| small_apartment (few) | 15 | 80.0% (54.8% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 29 | 3.5% (0.0% to 17.2%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 24 | 0.0% (0.0% to 14.3%) |
| one_event (few) | 14 | 14.3% (0.0% to 39.9%) | 14 | 78.6% (52.4% to 100.0%) | 42.9% (21.4% to 71.4%) | 30 | 0.0% (0.0% to 12.9%) |
| old_wiring (few) | 13 | 38.5% (15.4% to 64.5%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 19 | 21.1% (5.3% to 43.3%) |
| noise_sensitive (few) | 10 | 80.0% (49.0% to 100.0%) | 9 | 88.9% | 66.7% | 18 | 0.0% (0.0% to 18.4%) |
| weak_wifi (few) | 10 | 80.0% (49.0% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 80.0% (49.0% to 100.0%) | 13 | 7.7% (0.0% to 33.3%) |
| mouthing_toddler (few) | 9 | 55.6% | 9 | 55.6% | 77.8% | 20 | 0.0% (0.0% to 18.4%) |
| big_head (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 4 | 0.0% |
| no_caffeine (few) | 6 | 83.3% | 5 | 60.0% | 80.0% | 8 | 0.0% |
| narrow_stairs (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 10 | 30.0% (10.0% to 60.3%) |
| old_tv (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 12 | 0.0% (0.0% to 24.2%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 4 | 25.0% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 11 | 9.1% (0.0% to 37.7%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 10 | 0.0% (0.0% to 27.8%) |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 11,295 | 215 | 0.939 (0.921 to 0.956) | 58.6% (51.3% to 65.5%) | 1.1% (0.9% to 1.3%) |
| twins | 2,076 | 1,038 | 0.931 (0.921 to 0.942) | 72.6% (69.8% to 75.3%) | 2.8% (1.8% to 4.0%) |

### What the photos add

Everyday orders with a photo in view, 4,592: ranking score 0.764 (0.747 to 0.778) with photos, 0.774 (0.758 to 0.789) without, difference -0.010 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 785 | 87.5% (85.0% to 89.8%) | 87.4% (84.9% to 89.7%) | +0.1 (-0.6 to +0.9) |
| told by photo only | 212 | 77.8% (71.8% to 83.0%) | 58.5% (51.8% to 65.1%) | +19.3 (+13.4 to +25.5) |
| told in words and by photo | 41 | 95.1% (83.9% to 100.0%) | 95.1% (83.9% to 100.0%) | +0.0 (-10.1 to +10.1) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 295 | 218 | +0.02 (-0.07 to +0.12) | -0.01 (-0.09 to +0.07) | -0.05 (-0.12 to +0.03) |
| twins, over or somebody else's, against all others | 295 | 743 | -0.06 (-0.14 to +0.01) | -0.07 (-0.13 to -0.01) | -0.11 (-0.17 to -0.05) |
| twins, over | 146 | 218 | -0.02 (-0.13 to +0.09) | +0.02 (-0.06 to +0.11) | -0.05 (-0.13 to +0.03) |
| twins, somebody else's | 149 | 218 | +0.07 (-0.04 to +0.18) | -0.04 (-0.12 to +0.05) | -0.05 (-0.13 to +0.04) |
| twins, no problem with this product | 525 | 218 | +0.12 (+0.03 to +0.21) | +0.09 (+0.01 to +0.17) | +0.08 (+0.01 to +0.16) |
| everyday, any | 926 | 9855 | +0.09 (+0.03 to +0.14) | +0.03 (-0.01 to +0.07) | +0.03 (-0.01 to +0.07) |
| everyday, over | 40 | 9855 | +0.10 (-0.08 to +0.30) | +0.18 (+0.05 to +0.33) | +0.15 (+0.04 to +0.26) |
| everyday, no problem with this product | 890 | 9855 | +0.09 (+0.04 to +0.14) | +0.03 (-0.02 to +0.07) | +0.03 (-0.01 to +0.07) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 13,973 | 0 | 0 | 97,382,501 | 5,313 | 41,527 | 0.63 |
| test | tables | 13,974 | 0 | 0 | 58,299,874 | 3,312 | 25,240 | 0.48 |
| test | no_photos | 5,415 | 0 | 0 | 49,459,692 | 7,843 | 39,887 | 0.58 |
| past | messy | 7,156 | 0 | 0 | 30,423,084 | 3,196 | 29,529 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KFH6AWMSPGK | Men's Pleated Wool Trousers | 40% | 43% | 46% | 41% | 50% | yes |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 30% | 71% | yes |
| Twins: told something that is no problem with this product | KDNTER7CX7V | Video Doorbell, 2K, Battery Powered | 11% | 9% | 19% | 10% | 3% | no |
| Twins: told only old news or somebody else's problem | K6QR59BDR3J | Suction-Free Bath Grab Bars, 2-Pack | 8% | 6% | 15% | 7% | 4% | no |
| Twins: told nothing on the subject | KQEYN5D5CFW | Nonstick Griddle Pan, 11 in | 15% | 17% | 15% | 16% | 8% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 13% | 53% | yes |
| Everyday: runs into something a photo showed | KBSWX529BQV | Women's Fine Merino Turtleneck | 17% | 20% | 40% | 20% | 18% | no |
| Everyday: runs into something never told | KDDJ4RQEK6Z | Low-Top Canvas Sneakers | 20% | 20% | 25% | 20% | 88% | no |
| Everyday: a false lead | KH4ABM2NGHH | Inflatable Paddle Board Package, 10 ft 6 in | 11% | 10% | 13% | 10% | 9% | no |
| Everyday: runs into nothing and came back | K6JGVYNKRGE | Removable Peel-and-Stick Wallpaper, 33 sq ft | 11% | 12% | 20% | 12% | 16% | yes |
| Everyday: runs into nothing and was kept | KFEV9CY2VNB | Chef's Knife, 8 in, High-Carbon Steel | 6% | 6% | 11% | 6% | 7% | no |
| All test orders: the customer told a fact while being denied a return | KART745TNSY | Petite Wrap Dress, 3/4 Sleeve | 27% | 28% | 28% | 26% | 10% | no |
