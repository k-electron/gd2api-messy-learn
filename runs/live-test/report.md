# Report: live-test

> **PROVISIONAL: 14,023 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 7,195 of 9,410 past orders.**

Made 2027-01-01 20:14 UTC from 14,023 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.089 to -0.076), n = 11,945 of 4,118 customers<br>What M1 can show is limited: 234 of these orders (2.0% (1.7% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.011 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.089 to -0.076), n = 11,945 of 4,118 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 11,945 of 4,118 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.003). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.020), n = 11,945 of 4,118 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.1% (83.6% to 88.4%), n = 821<br>Google minus GBM, hard twins: right twins +8.3 (+5.1 to +11.5) points, n = 821<br>Hard pairs whose other customer told of something harmless here, 526: Google 84.2% (80.9% to 87.3%), GBM 75.9% (72.0% to 79.5%).<br>Hard pairs whose other customer told of something over, and said so, 146: Google 91.1% (85.4% to 95.2%), GBM 81.5% (74.4% to 87.7%).<br>Of these, an agent answered that it does not stand in the way, 76: Google 89.5% (80.6% to 96.0%), GBM 73.7% (62.8% to 82.9%).<br>Of these, an agent did not answer that it does not stand in the way, 70: Google 92.9% (84.3% to 98.6%), GBM 90.0% (80.8% to 97.1%).<br>Hard pairs whose other customer told of somebody else's problem, 149: Google 87.9% (81.7% to 93.3%), GBM 81.2% (74.2% to 87.2%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (3.0 to 3.6) points, n = 11,945 of 4,118 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+3.0 to +3.6) points, n = 11,945 of 4,118 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.8% (71.2% to 85.4%), n = 137<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.3% (53.0% to 69.3%), n = 137<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.5 (+10.5 to +24.4) points, n = 137<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 137 pairs: 78.8% (71.2% to 85.4%) with photos, 61.3% (53.0% to 69.3%) without. The photos move Google from the wrong customer to the right one in 26 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 96 pairs remain without the 41 in which a customer's words describe another view than the picture: 79.2% (70.0% to 87.5%) with photos, 59.4% (49.4% to 68.8%) without. The photos move Google from the wrong customer to the right one in 20 pairs and from the right one to the wrong one in 1.<br>All 150 hard pairs told by photo only: 79.3% (72.2% to 86.0%) with photos, 61.3% (53.3% to 69.3%) without. The photos move Google from the wrong customer to the right one in 29 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.3% (46.4% to 62.1%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.024 (-0.067 to 0.117), n = 218 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 11,945 of 4,118 customers<br>The gain is too small to matter. |

## Everyday orders: 11,945, of 4,118 customers

Orders of one customer are alike, so they tell as much as 6,730 independent orders would about the true odds, and as 10,522 about what came back.

13.8% (13.2% to 14.5%) came back. Saying that of every order would give a log loss of 0.402 (0.390 to 0.414).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.823 to 0.838) | 0.745 (0.733 to 0.758) | 0.354 (0.343 to 0.365) | 0.3 (0.2 to 0.6) | +0.3 (+0.1 to +0.6) |
| GBM | 0.839 (0.832 to 0.846) | 0.750 (0.738 to 0.763) | 0.352 (0.341 to 0.363) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.4) |
| Google | 0.757 (0.747 to 0.767) | 0.725 (0.712 to 0.738) | 0.372 (0.361 to 0.382) | 3.3 (3.0 to 3.6) | +3.3 (+3.0 to +3.6) |
| GBM + Google | 0.839 (0.831 to 0.846) | 0.750 (0.737 to 0.763) | 0.352 (0.341 to 0.363) | 0.5 (0.4 to 0.8) | -0.0 (-0.3 to +0.2) |
| GBM, same formula without Google | 0.839 (0.832 to 0.846) | 0.750 (0.738 to 0.763) | 0.352 (0.341 to 0.363) | 0.4 (0.3 to 0.7) | +0.0 (-0.2 to +0.3) |
| GBM, tables only | 0.839 (0.832 to 0.847) | 0.748 (0.736 to 0.761) | 0.353 (0.342 to 0.364) | 0.4 (0.3 to 0.7) | +0.3 (+0.1 to +0.5) |
| GBM told the facts by hand | 0.841 (0.833 to 0.848) | 0.753 (0.741 to 0.766) | 0.350 (0.339 to 0.361) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google, tables only | 0.781 (0.772 to 0.790) | 0.728 (0.715 to 0.742) | 0.363 (0.351 to 0.375) | 1.1 (0.9 to 1.4) | +1.1 (+0.8 to +1.3) |
| Average of GBM and Google | 0.814 (0.806 to 0.822) | 0.742 (0.730 to 0.755) | 0.357 (0.346 to 0.368) | 1.8 (1.5 to 2.0) | +1.8 (+1.5 to +2.0) |
| The product's past return rate | 0.768 (0.758 to 0.778) | 0.720 (0.708 to 0.735) | 0.364 (0.353 to 0.376) | 0.3 (0.2 to 0.6) | +0.1 (-0.2 to +0.5) |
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
| Regression | 15.9% (15.3% to 16.6%) | 28.1% (27.3% to 29.0%) | 46.5% (45.6% to 47.4%) |
| GBM | 16.5% (15.8% to 17.2%) | 28.7% (27.9% to 29.5%) | 47.4% (46.5% to 48.2%) |
| Google | 14.3% (13.7% to 15.0%) | 25.9% (25.1% to 26.9%) | 43.8% (42.8% to 44.7%) |
| GBM + Google | 16.7% (16.0% to 17.3%) | 28.8% (28.0% to 29.6%) | 47.4% (46.5% to 48.3%) |
| GBM, same formula without Google | 16.5% (15.8% to 17.2%) | 28.7% (27.9% to 29.5%) | 47.4% (46.5% to 48.2%) |
| GBM, tables only | 16.2% (15.5% to 16.9%) | 28.4% (27.6% to 29.2%) | 46.8% (45.9% to 47.7%) |
| GBM told the facts by hand | 16.9% (16.2% to 17.6%) | 29.0% (28.2% to 29.8%) | 47.6% (46.7% to 48.4%) |
| Google, tables only | 14.9% (14.3% to 15.6%) | 26.4% (25.5% to 27.2%) | 44.4% (43.4% to 45.4%) |
| Average of GBM and Google | 16.0% (15.3% to 16.7%) | 27.7% (26.9% to 28.6%) | 46.2% (45.3% to 47.1%) |
| The product's past return rate | 13.1% (12.4% to 13.7%) | 24.2% (23.4% to 25.1%) | 42.8% (41.9% to 43.8%) |
| True odds (the ceiling) | 25.1% (24.6% to 25.5%) | 39.1% (38.4% to 39.7%) | 56.6% (56.0% to 57.2%) |

## Twin orders: 2,078, of 2,078 customers

25.5% (23.6% to 27.3%) came back. Saying that of every order would give a log loss of 0.568 (0.548 to 0.587).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.538 (0.512 to 0.564) | 0.645 (0.619 to 0.670) | 0.575 (0.544 to 0.607) | 8.7 (8.2 to 9.2) | -8.6 (-9.0 to -8.1) |
| GBM | 0.671 (0.649 to 0.692) | 0.685 (0.660 to 0.710) | 0.543 (0.514 to 0.572) | 6.9 (6.4 to 7.3) | -6.9 (-7.3 to -6.4) |
| Google | 0.660 (0.638 to 0.682) | 0.671 (0.645 to 0.696) | 0.603 (0.578 to 0.629) | 8.7 (8.1 to 9.7) | +8.6 (+7.6 to +9.5) |
| GBM + Google | 0.702 (0.682 to 0.722) | 0.694 (0.668 to 0.718) | 0.536 (0.508 to 0.564) | 6.5 (6.0 to 7.0) | -6.5 (-7.0 to -6.0) |
| GBM, same formula without Google | 0.671 (0.649 to 0.692) | 0.685 (0.660 to 0.710) | 0.544 (0.515 to 0.573) | 7.1 (6.7 to 7.6) | -7.1 (-7.6 to -6.7) |
| GBM, tables only | 0.544 (0.517 to 0.571) | 0.642 (0.616 to 0.667) | 0.578 (0.546 to 0.610) | 8.9 (8.5 to 9.4) | -8.9 (-9.3 to -8.4) |
| GBM told the facts by hand | 0.795 (0.780 to 0.810) | 0.727 (0.702 to 0.751) | 0.505 (0.481 to 0.529) | 1.7 (1.3 to 2.2) | -1.7 (-2.2 to -1.2) |
| Google, tables only | 0.524 (0.496 to 0.552) | 0.635 (0.609 to 0.660) | 0.578 (0.547 to 0.610) | 7.5 (7.0 to 8.2) | -6.9 (-7.4 to -6.4) |
| Average of GBM and Google | 0.713 (0.693 to 0.731) | 0.690 (0.664 to 0.715) | 0.526 (0.503 to 0.548) | 2.7 (2.3 to 3.4) | +0.8 (+0.2 to +1.5) |
| The product's past return rate | 0.493 (0.465 to 0.520) | 0.626 (0.600 to 0.652) | 0.584 (0.551 to 0.617) | 9.0 (8.6 to 9.5) | -9.0 (-9.5 to -8.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.784 (0.761 to 0.807) | 0.466 (0.442 to 0.490) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.133 (-0.147 to -0.120) | -0.040 (-0.052 to -0.029) | +0.032 (+0.025 to +0.038) |
| Regression minus Google | -0.122 (-0.152 to -0.093) | -0.026 (-0.053 to +0.001) | -0.028 (-0.059 to +0.002) |
| Regression minus GBM + Google | -0.164 (-0.180 to -0.150) | -0.049 (-0.062 to -0.035) | +0.039 (+0.032 to +0.046) |
| GBM minus Google | +0.011 (-0.015 to +0.036) | +0.014 (-0.010 to +0.037) | -0.060 (-0.087 to -0.033) |
| GBM minus GBM + Google | -0.031 (-0.036 to -0.027) | -0.009 (-0.013 to -0.004) | +0.007 (+0.004 to +0.009) |
| Google minus GBM + Google | -0.042 (-0.065 to -0.020) | -0.022 (-0.043 to -0.002) | +0.067 (+0.041 to +0.092) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.6% (7.9% to 9.7%) | 17.6% (16.5% to 18.6%) | 31.4% (30.2% to 32.8%) |
| GBM | 10.1% (9.3% to 10.8%) | 19.7% (18.7% to 20.7%) | 35.8% (34.5% to 37.0%) |
| Google | 8.5% (7.7% to 9.2%) | 17.2% (16.3% to 18.2%) | 32.3% (31.0% to 33.5%) |
| GBM + Google | 10.3% (9.6% to 11.1%) | 20.0% (18.9% to 21.0%) | 36.6% (35.3% to 37.7%) |
| GBM, same formula without Google | 10.1% (9.3% to 10.8%) | 19.7% (18.7% to 20.7%) | 35.8% (34.5% to 37.0%) |
| GBM, tables only | 8.6% (7.9% to 9.4%) | 17.1% (16.1% to 18.3%) | 32.0% (30.6% to 33.2%) |
| GBM told the facts by hand | 11.9% (11.3% to 12.5%) | 22.7% (21.9% to 23.6%) | 39.7% (38.6% to 40.8%) |
| Google, tables only | 8.4% (7.6% to 9.4%) | 16.9% (15.8% to 18.1%) | 31.8% (30.5% to 33.1%) |
| Average of GBM and Google | 11.1% (10.4% to 11.8%) | 19.7% (18.9% to 20.9%) | 34.4% (33.1% to 35.6%) |
| The product's past return rate | 8.6% (8.1% to 9.1%) | 16.6% (15.8% to 17.3%) | 30.1% (29.2% to 31.3%) |
| True odds (the ceiling) | 14.7% (14.3% to 15.1%) | 26.7% (26.1% to 27.3%) | 46.3% (45.5% to 47.1%) |

## Twins: 1,039 pairs, 821 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 821 | All pairs, 1,039 | The other customer told something that is no problem with this product, 526 | The other customer told only of something that is over, and said so, 146 | The other customer told only of somebody else's problem, 149 | The other customer told nothing on the subject, 218 |
|---|---|---|---|---|---|---|
| Regression | 53.3% (49.9% to 56.7%) | 50.8% (47.8% to 53.9%) | 52.1% (47.8% to 56.5%) | 53.4% (45.2% to 61.3%) | 57.7% (49.7% to 65.4%) | 41.3% (34.8% to 48.6%) |
| GBM | 77.8% (74.9% to 80.6%) | 74.4% (71.7% to 77.1%) | 75.9% (72.0% to 79.5%) | 81.5% (74.4% to 87.7%) | 81.2% (74.2% to 87.2%) | 61.5% (54.9% to 67.9%) |
| Google | 86.1% (83.6% to 88.4%) | 85.9% (83.6% to 88.0%) | 84.2% (80.9% to 87.3%) | 91.1% (85.4% to 95.2%) | 87.9% (81.7% to 93.3%) | 84.9% (79.5% to 89.5%) |
| GBM + Google | 84.8% (82.2% to 87.2%) | 82.4% (80.0% to 84.6%) | 83.5% (80.0% to 86.5%) | 87.0% (80.6% to 91.8%) | 87.2% (80.9% to 92.6%) | 73.4% (67.2% to 78.9%) |
| GBM, same formula without Google | 77.8% (74.9% to 80.6%) | 74.4% (71.7% to 77.1%) | 75.9% (72.0% to 79.5%) | 81.5% (74.4% to 87.7%) | 81.2% (74.2% to 87.2%) | 61.5% (54.9% to 67.9%) |
| GBM, tables only | 53.3% (49.9% to 56.7%) | 50.1% (47.1% to 53.3%) | 50.6% (46.3% to 54.8%) | 56.9% (48.7% to 64.6%) | 59.7% (51.7% to 67.3%) | 38.1% (31.6% to 45.0%) |
| GBM told the facts by hand | 93.4% (91.5% to 95.0%) | 93.5% (91.9% to 95.0%) | 96.6% (94.7% to 98.1%) | 77.4% (70.0% to 83.6%) | 98.0% (94.2% to 100.0%) | 94.0% (90.1% to 96.8%) |
| Google, tables only | 54.0% (50.5% to 57.4%) | 51.9% (48.8% to 54.9%) | 50.8% (46.4% to 55.1%) | 61.0% (52.9% to 69.2%) | 58.4% (50.4% to 66.4%) | 44.0% (37.2% to 50.9%) |
| Average of GBM and Google | 87.9% (85.5% to 90.1%) | 87.1% (84.9% to 89.0%) | 86.1% (82.9% to 89.2%) | 91.8% (86.2% to 95.9%) | 90.6% (84.9% to 94.6%) | 83.9% (78.5% to 88.5%) |
| The product's past return rate | 50.0% (46.6% to 53.4%) | 50.0% (47.0% to 53.0%) | 50.0% (45.7% to 54.3%) | 50.0% (42.0% to 58.0%) | 50.0% (42.1% to 57.9%) | 50.0% (43.4% to 56.6%) |
| True odds (the ceiling) | 98.2% (97.0% to 99.0%) | 98.3% (97.3% to 99.0%) | 98.5% (97.0% to 99.4%) | 99.3% (96.2% to 100.0%) | 96.0% (91.5% to 98.7%) | 98.6% (96.0% to 100.0%) |
| Google, no photos | 82.7% (80.0% to 85.3%) | 81.8% (79.3% to 84.1%) | 80.2% (76.6% to 83.5%) | 89.7% (83.7% to 94.5%) | 84.6% (77.9% to 89.9%) | 78.4% (72.5% to 83.5%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.7% to 53.5%) | 50.1% (47.1% to 53.2%) |
| More returns refused | 49.9% (46.5% to 53.3%) | 50.0% (47.0% to 53.1%) |
| More text by the customer | 50.1% (46.6% to 53.5%) | 50.0% (47.0% to 53.0%) |
| More conversations | 49.5% (46.0% to 52.9%) | 49.3% (46.3% to 52.4%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 234 | 0.68 (0.58 to 0.77) | 0.71 (0.61 to 0.78) | 0.34 (0.20 to 0.46) | 0.72 (0.63 to 0.79) |
| Runs into something told in words only | 195 | 0.68 (0.56 to 0.78) | 0.68 (0.57 to 0.78) | 0.29 (0.13 to 0.42) | 0.69 (0.58 to 0.79) |
| Runs into something told by photo only (few) | 7 | 0.46 | 0.36 | 0.18 | 0.36 |
| Runs into something told in words and by photo (few) | 32 | 0.68 (0.40 to 0.86) | 0.75 (0.51 to 0.89) | 0.54 (0.17 to 0.75) | 0.77 (0.57 to 0.89) |
| Runs into something never told | 307 | 0.76 (0.69 to 0.81) | 0.76 (0.70 to 0.81) | 0.69 (0.61 to 0.75) | 0.76 (0.69 to 0.81) |
| Runs into nothing | 11,404 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 1,002 | 0.85 (0.83 to 0.88) | 0.85 (0.83 to 0.88) | 0.72 (0.69 to 0.76) | 0.85 (0.83 to 0.87) |
| Last contact by email | 4,234 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 2,958 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by phone | 4,753 | 0.84 (0.83 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| 1 conversation | 2,040 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 3,222 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,426 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 3,257 | 0.86 (0.85 to 0.87) | 0.87 (0.86 to 0.88) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.88) |
| Was denied a return before | 2,415 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.84 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 52 | 0.67 (0.43 to 0.80) | 0.76 (0.56 to 0.87) | 0.58 (0.33 to 0.74) | 0.76 (0.54 to 0.87) |
| Never denied a return | 9,530 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.84) |
| Had an approved return that was never sent | 2,460 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.87) | 0.78 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 23 | 0.73 (0.30 to 0.92) | 0.82 (0.49 to 0.95) | 0.84 (0.56 to 0.96) | 0.83 (0.52 to 0.96) |
| No approved return left unsent | 9,485 | 0.83 (0.82 to 0.84) | 0.83 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.83 to 0.84) |
| Customer for less than a year | 1,530 | 0.77 (0.74 to 0.79) | 0.77 (0.74 to 0.79) | 0.72 (0.68 to 0.75) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 10,415 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 737 | 0.69 (0.64 to 0.73) | 0.72 (0.68 to 0.76) | 0.60 (0.54 to 0.65) | 0.71 (0.67 to 0.75) |
| On sale for 3 months or more | 11,208 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.76 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 7,336 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 4,609 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 966 | 75.0% (72.1% to 77.8%) | 786 | 87.5% (85.0% to 89.7%) | 81.3% (78.4% to 84.1%) |
| told by photo only | 218 | 45.4% (38.9% to 52.8%) | 212 | 77.8% (71.7% to 83.0%) | 47.6% (40.6% to 54.4%) |
| told in words and by photo | 72 | 81.9% (71.5% to 90.3%) | 41 | 95.1% (83.9% to 100.0%) | 80.5% (66.0% to 92.7%) |
| never told | 299 | 1.7% (0.3% to 3.9%) | 0 | - | - |
| told less than 3 months ago | 84 | 67.9% (56.8% to 77.6%) | 45 | 95.6% (85.2% to 100.0%) | 75.6% (61.3% to 86.7%) |
| told 3 to 12 months ago | 284 | 71.8% (66.0% to 77.7%) | 232 | 88.8% (84.0% to 92.2%) | 72.0% (65.9% to 78.0%) |
| told 1 to 2 years ago | 275 | 70.2% (64.3% to 75.4%) | 233 | 85.0% (79.8% to 89.3%) | 78.5% (72.8% to 83.7%) |
| told more than 2 years ago | 613 | 70.0% (66.2% to 73.5%) | 529 | 84.1% (80.8% to 87.2%) | 73.5% (69.6% to 77.7%) |
| told by email | 499 | 67.9% (63.6% to 72.0%) | 425 | 85.2% (81.5% to 88.5%) | 71.1% (66.6% to 75.3%) |
| told by chat | 345 | 66.1% (60.8% to 71.0%) | 278 | 84.9% (80.2% to 89.2%) | 70.9% (65.3% to 75.9%) |
| told by phone | 412 | 76.7% (72.3% to 80.7%) | 336 | 87.5% (83.5% to 90.8%) | 81.5% (77.0% to 85.7%) |
| told no fact while being denied a return | 1,193 | 70.0% (67.1% to 72.6%) | 986 | 86.1% (83.8% to 88.1%) | 74.2% (71.4% to 77.0%) |
| told a fact while being denied a return | 63 | 76.2% (64.3% to 85.9%) | 53 | 81.1% (68.6% to 90.6%) | 77.4% (64.5% to 88.7%) |
| told no fact about a return approved but never sent | 1,234 | 70.4% (67.7% to 73.2%) | 1,023 | 86.3% (84.1% to 88.3%) | 74.3% (71.5% to 76.9%) |
| told a fact about a return approved but never sent (few) | 22 | 63.6% (42.4% to 82.6%) | 16 | 56.2% (31.2% to 81.2%) | 81.2% (57.0% to 100.0%) |
| 1 conversation | 201 | 76.1% (69.7% to 81.6%) | 181 | 88.9% (83.5% to 93.4%) | 80.7% (74.3% to 86.2%) |
| 2 or 3 conversations | 399 | 72.7% (68.1% to 76.8%) | 359 | 84.1% (80.0% to 87.5%) | 73.5% (68.7% to 78.0%) |
| 4 to 7 conversations | 398 | 68.6% (63.8% to 73.2%) | 327 | 86.5% (82.4% to 89.9%) | 76.1% (71.2% to 80.7%) |
| 8 or more conversations | 258 | 64.7% (58.4% to 71.0%) | 172 | 84.9% (78.8% to 90.1%) | 66.3% (58.7% to 72.9%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 97 | 8.2% (3.1% to 15.5%) | 50 | 64.0% (50.0% to 76.0%) | 84.0% (71.5% to 92.0%) | 197 | 1.0% (0.0% to 5.5%) |
| tall | 79 | 64.6% (52.9% to 75.9%) | 49 | 81.6% (68.6% to 91.8%) | 73.5% (59.7% to 85.7%) | 67 | 3.0% (0.0% to 10.3%) |
| petite | 78 | 64.1% (53.0% to 74.4%) | 57 | 84.2% (72.6% to 93.0%) | 64.9% (51.9% to 77.2%) | 108 | 8.3% (3.7% to 15.2%) |
| iphone_home | 64 | 79.7% (68.3% to 89.1%) | 56 | 87.5% (76.4% to 96.4%) | 96.4% (87.9% to 100.0%) | 105 | 0.9% (0.0% to 5.2%) |
| hates_assembly | 58 | 53.4% (40.8% to 65.7%) | 56 | 75.0% (62.3% to 85.7%) | 66.1% (53.0% to 78.6%) | 24 | 0.0% (0.0% to 13.8%) |
| android_home | 57 | 84.2% (72.6% to 93.0%) | 51 | 94.1% (84.1% to 100.0%) | 98.0% (89.7% to 100.0%) | 69 | 0.0% (0.0% to 5.5%) |
| hates_synthetics | 57 | 75.4% (62.9% to 86.2%) | 47 | 91.5% (80.1% to 97.9%) | 87.2% (74.8% to 95.7%) | 138 | 3.6% (0.7% to 8.2%) |
| wool_itch | 48 | 93.8% (83.2% to 100.0%) | 34 | 94.1% (80.9% to 100.0%) | 55.9% (38.2% to 73.5%) | 102 | 2.0% (0.0% to 6.9%) |
| no_apps | 47 | 93.6% (82.8% to 100.0%) | 47 | 97.9% (88.9% to 100.0%) | 97.9% (88.9% to 100.0%) | 34 | 2.9% (0.0% to 14.9%) |
| wide_feet | 47 | 100.0% (92.1% to 100.0%) | 36 | 91.7% (78.2% to 100.0%) | 61.1% (44.4% to 77.8%) | 53 | 9.4% (1.9% to 20.4%) |
| tiny_counter | 42 | 59.5% (44.5% to 73.8%) | 40 | 75.0% (59.8% to 87.5%) | 65.0% (49.5% to 80.0%) | 50 | 2.0% (0.0% to 10.5%) |
| partner_vetoes | 39 | 23.1% (10.5% to 38.6%) | 27 | 92.6% (76.6% to 100.0%) | 81.5% (63.3% to 92.7%) | 80 | 0.0% (0.0% to 5.3%) |
| vegan | 37 | 94.6% (82.3% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 61 | 6.6% (1.6% to 15.7%) |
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
| picky_cat (few) | 18 | 50.0% (27.8% to 72.2%) | 17 | 76.5% (52.7% to 94.1%) | 82.3% (59.0% to 100.0%) | 18 | 11.1% (0.0% to 33.5%) |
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
| everyday | 11,339 | 217 | 0.940 (0.922 to 0.957) | 59.0% (51.8% to 66.5%) | 1.1% (0.9% to 1.3%) |
| twins | 2,078 | 1,039 | 0.931 (0.920 to 0.942) | 72.7% (69.9% to 75.3%) | 2.8% (1.8% to 4.0%) |

### What the photos add

Everyday orders with a photo in view, 4,609: ranking score 0.764 (0.748 to 0.779) with photos, 0.774 (0.759 to 0.789) without, difference -0.010 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 786 | 87.5% (85.0% to 89.7%) | 87.4% (84.9% to 89.5%) | +0.1 (-0.6 to +0.9) |
| told by photo only | 212 | 77.8% (71.8% to 83.0%) | 58.5% (51.8% to 65.1%) | +19.3 (+13.4 to +25.5) |
| told in words and by photo | 41 | 95.1% (83.9% to 100.0%) | 95.1% (83.9% to 100.0%) | +0.0 (-10.1 to +10.1) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 295 | 218 | +0.02 (-0.07 to +0.12) | -0.01 (-0.09 to +0.07) | -0.05 (-0.12 to +0.03) |
| twins, over or somebody else's, against all others | 295 | 744 | -0.06 (-0.14 to +0.02) | -0.07 (-0.13 to -0.01) | -0.11 (-0.17 to -0.05) |
| twins, over | 146 | 218 | -0.02 (-0.13 to +0.09) | +0.02 (-0.06 to +0.11) | -0.05 (-0.13 to +0.03) |
| twins, somebody else's | 149 | 218 | +0.07 (-0.04 to +0.18) | -0.04 (-0.12 to +0.05) | -0.05 (-0.13 to +0.04) |
| twins, no problem with this product | 526 | 218 | +0.12 (+0.03 to +0.20) | +0.09 (+0.01 to +0.16) | +0.08 (+0.00 to +0.16) |
| everyday, any | 930 | 9893 | +0.09 (+0.04 to +0.14) | +0.03 (-0.01 to +0.07) | +0.03 (-0.01 to +0.07) |
| everyday, over | 40 | 9893 | +0.10 (-0.08 to +0.31) | +0.18 (+0.04 to +0.32) | +0.15 (+0.03 to +0.27) |
| everyday, no problem with this product | 894 | 9893 | +0.09 (+0.04 to +0.14) | +0.03 (-0.02 to +0.06) | +0.03 (-0.01 to +0.07) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 14,026 | 0 | 0 | 97,746,692 | 5,312 | 41,527 | 0.63 |
| test | tables | 14,024 | 0 | 0 | 58,504,023 | 3,314 | 25,240 | 0.48 |
| test | no_photos | 5,432 | 0 | 0 | 49,640,031 | 7,846 | 39,887 | 0.58 |
| past | messy | 7,195 | 0 | 0 | 30,620,097 | 3,209 | 29,529 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KFH6AWMSPGK | Men's Pleated Wool Trousers | 40% | 43% | 46% | 40% | 50% | yes |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 30% | 71% | yes |
| Twins: told something that is no problem with this product | KZ7YNYTBA8A | Women's Suede Ankle Boots, Side Zip | 27% | 25% | 19% | 24% | 11% | no |
| Twins: told only old news or somebody else's problem | K6QR59BDR3J | Suction-Free Bath Grab Bars, 2-Pack | 8% | 6% | 15% | 7% | 4% | no |
| Twins: told nothing on the subject | KQEYN5D5CFW | Nonstick Griddle Pan, 11 in | 15% | 17% | 15% | 16% | 8% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 12% | 53% | yes |
| Everyday: runs into something a photo showed | KBSWX529BQV | Women's Fine Merino Turtleneck | 17% | 20% | 40% | 20% | 18% | no |
| Everyday: runs into something never told | KDDJ4RQEK6Z | Low-Top Canvas Sneakers | 20% | 20% | 25% | 20% | 88% | no |
| Everyday: a false lead | KH4ABM2NGHH | Inflatable Paddle Board Package, 10 ft 6 in | 11% | 10% | 13% | 10% | 9% | no |
| Everyday: runs into nothing and came back | KPD6CDRZ9DS | Hungarian Goose Down Comforter, Queen | 16% | 19% | 20% | 19% | 87% | yes |
| Everyday: runs into nothing and was kept | K3E76G8KKWX | Women's Half-Zip Fleece Pullover | 26% | 23% | 11% | 21% | 12% | no |
| All test orders: the customer told a fact while being denied a return | KART745TNSY | Petite Wrap Dress, 3/4 Sleeve | 27% | 28% | 28% | 26% | 10% | no |
