# Report: live-test

> **PROVISIONAL: 13,229 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 6,815 of 9,410 past orders.**

Made 2027-01-01 15:11 UTC from 13,229 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.089 to -0.075), n = 11,275 of 4,030 customers<br>What M1 can show is limited: 219 of these orders (1.9% (1.7% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.011 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.089 to -0.075), n = 11,275 of 4,030 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.001 to +0.000), n = 11,275 of 4,030 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.003 to +0.002). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.019), n = 11,275 of 4,030 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.2% (83.6% to 88.7%), n = 767<br>Google minus GBM, hard twins: right twins +7.6 (+4.3 to +10.8) points, n = 767<br>Hard pairs whose other customer told of something harmless here, 498: Google 84.1% (80.7% to 87.4%), GBM 76.9% (73.0% to 80.5%).<br>Hard pairs whose other customer told of something over, and said so, 135: Google 91.8% (86.0% to 96.3%), GBM 82.2% (74.9% to 88.9%).<br>Of these, an agent answered that it does not stand in the way, 71: Google 90.1% (81.0% to 97.2%), GBM 74.7% (63.4% to 84.5%).<br>Of these, an agent did not answer that it does not stand in the way, 64: Google 93.8% (85.0% to 98.4%), GBM 90.6% (81.0% to 96.9%).<br>Hard pairs whose other customer told of somebody else's problem, 134: Google 88.1% (81.5% to 93.3%), GBM 81.3% (73.9% to 88.1%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (3.0 to 3.6) points, n = 11,275 of 4,030 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+3.0 to +3.6) points, n = 11,275 of 4,030 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 80.0% (72.3% to 86.9%), n = 130<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.5% (53.0% to 69.5%), n = 130<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +18.5 (+11.1 to +26.2) points, n = 130<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 130 pairs: 80.0% (72.3% to 86.9%) with photos, 61.5% (53.0% to 69.5%) without. The photos move Google from the wrong customer to the right one in 26 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 90 pairs remain without the 40 in which a customer's words describe another view than the picture: 80.0% (70.6% to 87.8%) with photos, 58.9% (48.6% to 68.9%) without. The photos move Google from the wrong customer to the right one in 20 pairs and from the right one to the wrong one in 1.<br>All 141 hard pairs told by photo only: 80.8% (73.6% to 87.2%) with photos, 62.4% (53.9% to 70.2%) without. The photos move Google from the wrong customer to the right one in 28 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 53.9% (45.7% to 61.9%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.019 (-0.080 to 0.116), n = 210 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.002), n = 11,275 of 4,030 customers<br>The gain is too small to matter. |

## Everyday orders: 11,275, of 4,030 customers

Orders of one customer are alike, so they tell as much as 6,459 independent orders would about the true odds, and as 9,903 about what came back.

13.9% (13.2% to 14.6%) came back. Saying that of every order would give a log loss of 0.403 (0.391 to 0.416).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.831 (0.823 to 0.839) | 0.745 (0.733 to 0.758) | 0.355 (0.344 to 0.367) | 0.3 (0.2 to 0.6) | +0.3 (+0.0 to +0.5) |
| GBM | 0.840 (0.832 to 0.847) | 0.750 (0.737 to 0.762) | 0.353 (0.342 to 0.365) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google | 0.758 (0.747 to 0.768) | 0.724 (0.710 to 0.737) | 0.373 (0.362 to 0.385) | 3.3 (3.0 to 3.6) | +3.3 (+3.0 to +3.6) |
| GBM + Google | 0.839 (0.831 to 0.847) | 0.750 (0.737 to 0.762) | 0.353 (0.342 to 0.365) | 0.4 (0.3 to 0.7) | -0.0 (-0.3 to +0.2) |
| GBM, same formula without Google | 0.840 (0.832 to 0.847) | 0.750 (0.737 to 0.762) | 0.353 (0.342 to 0.365) | 0.3 (0.2 to 0.6) | -0.0 (-0.3 to +0.2) |
| GBM, tables only | 0.840 (0.832 to 0.847) | 0.748 (0.736 to 0.760) | 0.354 (0.342 to 0.366) | 0.4 (0.3 to 0.7) | +0.3 (+0.0 to +0.5) |
| GBM told the facts by hand | 0.841 (0.833 to 0.849) | 0.753 (0.740 to 0.765) | 0.351 (0.340 to 0.363) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google, tables only | 0.782 (0.772 to 0.791) | 0.728 (0.714 to 0.740) | 0.364 (0.352 to 0.376) | 1.1 (0.9 to 1.4) | +1.0 (+0.8 to +1.3) |
| Average of GBM and Google | 0.815 (0.806 to 0.824) | 0.742 (0.728 to 0.754) | 0.358 (0.347 to 0.370) | 1.7 (1.5 to 2.0) | +1.7 (+1.5 to +2.0) |
| The product's past return rate | 0.768 (0.758 to 0.778) | 0.721 (0.707 to 0.734) | 0.366 (0.354 to 0.378) | 0.2 (0.1 to 0.5) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.798 to 0.821) | 0.314 (0.302 to 0.325) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.011 to -0.006) | -0.004 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.066 to +0.080) | +0.021 (+0.015 to +0.028) | -0.018 (-0.022 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.011 to -0.006) | -0.004 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.082 (+0.075 to +0.089) | +0.026 (+0.020 to +0.032) | -0.020 (-0.024 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.001) | +0.000 (-0.001 to +0.001) | -0.000 (-0.000 to +0.000) |
| Google minus GBM + Google | -0.082 (-0.088 to -0.075) | -0.026 (-0.032 to -0.020) | +0.020 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.2% to 16.6%) | 28.3% (27.4% to 29.1%) | 46.6% (45.7% to 47.6%) |
| GBM | 16.5% (15.8% to 17.2%) | 28.8% (28.0% to 29.7%) | 47.6% (46.6% to 48.5%) |
| Google | 14.4% (13.7% to 15.0%) | 26.0% (25.1% to 27.0%) | 43.9% (42.8% to 44.8%) |
| GBM + Google | 16.5% (15.9% to 17.2%) | 28.8% (28.0% to 29.7%) | 47.6% (46.7% to 48.6%) |
| GBM, same formula without Google | 16.5% (15.8% to 17.2%) | 28.8% (28.0% to 29.7%) | 47.6% (46.6% to 48.5%) |
| GBM, tables only | 16.2% (15.5% to 16.9%) | 28.5% (27.7% to 29.4%) | 47.0% (46.1% to 47.9%) |
| GBM told the facts by hand | 16.8% (16.2% to 17.5%) | 29.0% (28.2% to 29.9%) | 47.8% (46.8% to 48.7%) |
| Google, tables only | 14.9% (14.2% to 15.6%) | 26.5% (25.6% to 27.3%) | 44.5% (43.5% to 45.5%) |
| Average of GBM and Google | 16.0% (15.3% to 16.7%) | 27.7% (26.9% to 28.6%) | 46.3% (45.4% to 47.3%) |
| The product's past return rate | 13.0% (12.4% to 13.7%) | 24.3% (23.4% to 25.2%) | 42.9% (41.9% to 43.9%) |
| True odds (the ceiling) | 25.1% (24.6% to 25.6%) | 39.2% (38.6% to 39.8%) | 56.7% (56.1% to 57.4%) |

## Twin orders: 1,954, of 1,954 customers

25.4% (23.5% to 27.2%) came back. Saying that of every order would give a log loss of 0.567 (0.547 to 0.586).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.546 (0.519 to 0.573) | 0.648 (0.621 to 0.674) | 0.572 (0.539 to 0.603) | 8.5 (8.1 to 9.1) | -8.5 (-9.0 to -8.0) |
| GBM | 0.677 (0.655 to 0.699) | 0.687 (0.661 to 0.712) | 0.540 (0.511 to 0.570) | 6.8 (6.3 to 7.2) | -6.8 (-7.2 to -6.3) |
| Google | 0.663 (0.638 to 0.685) | 0.669 (0.642 to 0.695) | 0.604 (0.578 to 0.629) | 8.6 (8.0 to 9.7) | +8.5 (+7.6 to +9.5) |
| GBM + Google | 0.717 (0.696 to 0.737) | 0.698 (0.673 to 0.723) | 0.531 (0.503 to 0.558) | 6.0 (5.6 to 6.5) | -6.0 (-6.5 to -5.6) |
| GBM, same formula without Google | 0.677 (0.655 to 0.699) | 0.687 (0.661 to 0.712) | 0.542 (0.512 to 0.571) | 7.1 (6.6 to 7.5) | -7.1 (-7.5 to -6.6) |
| GBM, tables only | 0.552 (0.525 to 0.579) | 0.644 (0.619 to 0.670) | 0.575 (0.542 to 0.606) | 8.8 (8.4 to 9.3) | -8.8 (-9.3 to -8.3) |
| GBM told the facts by hand | 0.801 (0.784 to 0.816) | 0.728 (0.703 to 0.753) | 0.503 (0.479 to 0.528) | 1.7 (1.2 to 2.2) | -1.6 (-2.1 to -1.1) |
| Google, tables only | 0.533 (0.504 to 0.561) | 0.638 (0.612 to 0.664) | 0.574 (0.542 to 0.605) | 7.3 (6.8 to 7.9) | -6.8 (-7.4 to -6.3) |
| Average of GBM and Google | 0.715 (0.694 to 0.735) | 0.689 (0.663 to 0.715) | 0.525 (0.503 to 0.548) | 2.7 (2.2 to 3.4) | +0.9 (+0.2 to +1.5) |
| The product's past return rate | 0.497 (0.469 to 0.525) | 0.629 (0.603 to 0.656) | 0.580 (0.547 to 0.612) | 9.0 (8.5 to 9.4) | -9.0 (-9.4 to -8.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.786 (0.763 to 0.807) | 0.464 (0.440 to 0.489) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.132 (-0.145 to -0.118) | -0.039 (-0.051 to -0.027) | +0.032 (+0.025 to +0.038) |
| Regression minus Google | -0.117 (-0.146 to -0.087) | -0.022 (-0.049 to +0.005) | -0.033 (-0.064 to -0.003) |
| Regression minus GBM + Google | -0.171 (-0.187 to -0.156) | -0.051 (-0.064 to -0.036) | +0.041 (+0.033 to +0.049) |
| GBM minus Google | +0.015 (-0.010 to +0.040) | +0.018 (-0.006 to +0.041) | -0.064 (-0.092 to -0.037) |
| GBM minus GBM + Google | -0.039 (-0.044 to -0.035) | -0.011 (-0.015 to -0.007) | +0.010 (+0.007 to +0.012) |
| Google minus GBM + Google | -0.054 (-0.077 to -0.032) | -0.029 (-0.049 to -0.008) | +0.074 (+0.049 to +0.100) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.8% (8.0% to 9.9%) | 17.9% (16.6% to 18.9%) | 31.6% (30.3% to 33.0%) |
| GBM | 10.2% (9.4% to 11.0%) | 19.9% (18.8% to 21.0%) | 36.3% (34.8% to 37.5%) |
| Google | 8.3% (7.6% to 9.0%) | 17.2% (16.1% to 18.1%) | 32.1% (30.8% to 33.5%) |
| GBM + Google | 10.6% (9.9% to 11.5%) | 20.3% (19.2% to 21.3%) | 37.1% (35.8% to 38.3%) |
| GBM, same formula without Google | 10.2% (9.4% to 11.0%) | 19.9% (18.8% to 21.0%) | 36.3% (34.8% to 37.5%) |
| GBM, tables only | 8.7% (8.0% to 9.6%) | 17.5% (16.3% to 18.6%) | 32.1% (30.8% to 33.5%) |
| GBM told the facts by hand | 11.9% (11.2% to 12.5%) | 22.9% (22.0% to 23.7%) | 40.0% (38.9% to 41.1%) |
| Google, tables only | 8.6% (7.7% to 9.5%) | 17.2% (16.1% to 18.5%) | 32.2% (30.8% to 33.5%) |
| Average of GBM and Google | 11.1% (10.4% to 11.9%) | 19.8% (18.8% to 20.9%) | 34.5% (33.2% to 35.7%) |
| The product's past return rate | 8.6% (8.1% to 9.2%) | 16.7% (15.9% to 17.4%) | 30.2% (29.3% to 31.4%) |
| True odds (the ceiling) | 14.7% (14.3% to 15.1%) | 26.8% (26.1% to 27.4%) | 46.3% (45.5% to 47.2%) |

## Twins: 977 pairs, 767 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 767 | All pairs, 977 | The other customer told something that is no problem with this product, 498 | The other customer told only of something that is over, and said so, 135 | The other customer told only of somebody else's problem, 134 | The other customer told nothing on the subject, 210 |
|---|---|---|---|---|---|---|
| Regression | 53.6% (50.0% to 57.1%) | 51.0% (47.8% to 54.1%) | 52.8% (48.0% to 57.2%) | 54.1% (45.7% to 62.3%) | 56.0% (47.5% to 64.2%) | 41.4% (34.8% to 48.2%) |
| GBM | 78.6% (75.6% to 81.5%) | 74.7% (71.9% to 77.3%) | 76.9% (73.0% to 80.4%) | 82.2% (74.9% to 88.9%) | 81.3% (73.9% to 88.1%) | 60.5% (53.7% to 67.1%) |
| Google | 86.2% (83.6% to 88.7%) | 86.0% (83.7% to 88.2%) | 84.1% (80.7% to 87.4%) | 91.8% (86.0% to 96.3%) | 88.1% (81.5% to 93.3%) | 85.2% (79.8% to 90.0%) |
| GBM + Google | 86.1% (83.4% to 88.5%) | 83.7% (81.3% to 86.0%) | 84.7% (81.3% to 87.9%) | 87.4% (80.8% to 92.6%) | 89.5% (83.2% to 94.8%) | 75.2% (69.0% to 81.0%) |
| GBM, same formula without Google | 78.6% (75.6% to 81.5%) | 74.7% (71.9% to 77.3%) | 76.9% (73.0% to 80.4%) | 82.2% (74.9% to 88.9%) | 81.3% (73.9% to 88.1%) | 60.5% (53.7% to 67.1%) |
| GBM, tables only | 53.8% (50.3% to 57.4%) | 50.5% (47.3% to 53.6%) | 51.2% (46.8% to 55.6%) | 59.3% (50.4% to 67.4%) | 58.2% (49.2% to 66.4%) | 38.1% (31.4% to 44.8%) |
| GBM told the facts by hand | 94.1% (92.2% to 95.7%) | 94.1% (92.4% to 95.5%) | 97.2% (95.3% to 98.6%) | 79.3% (71.7% to 85.9%) | 97.8% (93.6% to 100.0%) | 93.8% (89.7% to 96.7%) |
| Google, tables only | 54.5% (51.0% to 58.0%) | 52.3% (49.2% to 55.4%) | 51.4% (46.8% to 55.8%) | 63.0% (54.6% to 71.1%) | 57.5% (49.0% to 65.7%) | 44.3% (37.1% to 51.0%) |
| Average of GBM and Google | 87.9% (85.4% to 90.1%) | 87.0% (84.8% to 89.0%) | 86.1% (82.8% to 89.0%) | 92.6% (86.9% to 96.3%) | 89.5% (83.2% to 94.8%) | 83.8% (78.2% to 88.6%) |
| The product's past return rate | 50.0% (46.5% to 53.5%) | 50.0% (46.9% to 53.1%) | 50.0% (45.6% to 54.4%) | 50.0% (41.7% to 58.3%) | 50.0% (41.6% to 58.4%) | 50.0% (43.3% to 56.7%) |
| True odds (the ceiling) | 98.0% (96.8% to 99.0%) | 98.2% (97.1% to 98.9%) | 98.4% (96.9% to 99.4%) | 99.3% (95.9% to 100.0%) | 95.5% (90.6% to 98.5%) | 98.6% (95.9% to 100.0%) |
| Google, no photos | 82.7% (79.8% to 85.4%) | 81.8% (79.2% to 84.1%) | 80.1% (76.4% to 83.7%) | 90.4% (84.2% to 94.8%) | 84.3% (77.2% to 90.3%) | 78.6% (72.5% to 84.3%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.5% to 53.6%) | 50.1% (47.0% to 53.2%) |
| More returns refused | 49.9% (46.4% to 53.5%) | 50.0% (46.9% to 53.1%) |
| More text by the customer | 50.6% (47.1% to 54.3%) | 50.5% (47.4% to 53.6%) |
| More conversations | 50.1% (46.5% to 53.6%) | 50.0% (46.8% to 53.1%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 219 | 0.70 (0.60 to 0.78) | 0.72 (0.63 to 0.80) | 0.34 (0.21 to 0.47) | 0.73 (0.65 to 0.81) |
| Runs into something told in words only | 182 | 0.69 (0.58 to 0.79) | 0.70 (0.59 to 0.80) | 0.29 (0.14 to 0.44) | 0.71 (0.60 to 0.80) |
| Runs into something told by photo only (few) | 6 | 0.49 | 0.49 | -0.09 | 0.49 |
| Runs into something told in words and by photo (few) | 31 | 0.69 (0.40 to 0.87) | 0.76 (0.53 to 0.90) | 0.59 (0.28 to 0.77) | 0.77 (0.57 to 0.89) |
| Runs into something never told | 292 | 0.76 (0.69 to 0.81) | 0.76 (0.69 to 0.81) | 0.69 (0.61 to 0.76) | 0.76 (0.69 to 0.81) |
| Runs into nothing | 10,764 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 943 | 0.85 (0.82 to 0.87) | 0.85 (0.82 to 0.87) | 0.73 (0.69 to 0.76) | 0.85 (0.82 to 0.87) |
| Last contact by email | 4,005 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| Last contact by chat | 2,793 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by phone | 4,477 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,911 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 3,051 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,235 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 3,078 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 2,284 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.84 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 48 | 0.67 (0.42 to 0.81) | 0.74 (0.51 to 0.86) | 0.57 (0.29 to 0.74) | 0.75 (0.52 to 0.86) |
| Never denied a return | 8,991 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,318 | 0.84 (0.82 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 22 | 0.69 (0.29 to 0.90) | 0.80 (0.47 to 0.95) | 0.82 (0.53 to 0.95) | 0.81 (0.50 to 0.95) |
| No approved return left unsent | 8,957 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.84) |
| Customer for less than a year | 1,442 | 0.77 (0.74 to 0.79) | 0.77 (0.74 to 0.79) | 0.71 (0.68 to 0.74) | 0.77 (0.74 to 0.79) |
| Customer for a year or more | 9,833 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 683 | 0.70 (0.65 to 0.74) | 0.73 (0.68 to 0.76) | 0.61 (0.55 to 0.65) | 0.73 (0.68 to 0.76) |
| On sale for 3 months or more | 10,592 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| No photo in any conversation | 6,924 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 4,351 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.77 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 907 | 75.2% (72.2% to 78.1%) | 740 | 87.4% (84.9% to 89.7%) | 81.5% (78.5% to 84.2%) |
| told by photo only | 206 | 45.1% (37.9% to 52.0%) | 201 | 79.1% (73.0% to 84.6%) | 48.8% (41.8% to 55.7%) |
| told in words and by photo | 66 | 80.3% (69.2% to 89.2%) | 36 | 94.4% (81.9% to 100.0%) | 80.6% (65.0% to 91.7%) |
| never told | 285 | 1.8% (0.4% to 4.0%) | 0 | - | - |
| told less than 3 months ago | 78 | 68.0% (56.8% to 77.6%) | 43 | 95.3% (84.5% to 100.0%) | 76.7% (62.3% to 88.4%) |
| told 3 to 12 months ago | 270 | 71.1% (65.1% to 76.8%) | 222 | 88.3% (83.3% to 92.3%) | 72.1% (65.8% to 78.4%) |
| told 1 to 2 years ago | 259 | 70.7% (64.8% to 75.9%) | 220 | 85.5% (80.2% to 90.0%) | 80.0% (74.2% to 85.5%) |
| told more than 2 years ago | 572 | 69.9% (66.0% to 73.7%) | 492 | 84.4% (80.9% to 87.4%) | 73.4% (69.3% to 77.4%) |
| told by email | 464 | 67.2% (62.8% to 71.4%) | 396 | 84.6% (80.7% to 87.9%) | 71.2% (66.6% to 75.8%) |
| told by chat | 326 | 66.6% (61.2% to 71.8%) | 264 | 85.6% (80.9% to 89.4%) | 71.6% (65.9% to 76.9%) |
| told by phone | 389 | 76.9% (72.4% to 81.5%) | 317 | 88.0% (84.0% to 91.5%) | 81.7% (77.1% to 85.8%) |
| told no fact while being denied a return | 1,117 | 69.9% (67.1% to 72.9%) | 924 | 86.3% (83.9% to 88.3%) | 74.6% (71.7% to 77.4%) |
| told a fact while being denied a return | 62 | 75.8% (63.8% to 85.5%) | 53 | 81.1% (68.6% to 90.6%) | 77.4% (64.5% to 88.7%) |
| told no fact about a return approved but never sent | 1,157 | 70.3% (67.6% to 73.0%) | 961 | 86.5% (84.2% to 88.5%) | 74.6% (71.8% to 77.3%) |
| told a fact about a return approved but never sent (few) | 22 | 63.6% (42.4% to 82.6%) | 16 | 56.2% (31.2% to 81.2%) | 81.2% (57.0% to 100.0%) |
| 1 conversation | 193 | 75.6% (69.0% to 81.5%) | 173 | 89.0% (83.5% to 93.6%) | 79.8% (73.2% to 85.5%) |
| 2 or 3 conversations | 371 | 72.5% (67.7% to 77.3%) | 336 | 84.8% (80.6% to 88.4%) | 73.8% (68.9% to 78.3%) |
| 4 to 7 conversations | 373 | 68.9% (64.0% to 73.7%) | 305 | 86.6% (82.3% to 90.2%) | 77.0% (71.8% to 81.6%) |
| 8 or more conversations | 242 | 64.5% (57.7% to 70.7%) | 163 | 84.0% (77.6% to 89.6%) | 66.9% (59.3% to 74.2%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 89 | 7.9% (2.3% to 15.4%) | 47 | 66.0% (51.1% to 78.7%) | 87.2% (74.8% to 95.7%) | 191 | 1.1% (0.0% to 5.7%) |
| petite | 74 | 63.5% (52.1% to 74.3%) | 53 | 86.8% (75.2% to 94.3%) | 67.9% (54.5% to 81.1%) | 98 | 8.2% (3.1% to 15.4%) |
| tall | 71 | 63.4% (51.6% to 74.3%) | 44 | 79.5% (65.5% to 90.9%) | 75.0% (60.6% to 86.4%) | 63 | 3.2% (0.0% to 10.9%) |
| iphone_home | 60 | 78.3% (66.4% to 88.3%) | 53 | 86.8% (75.2% to 94.4%) | 96.2% (87.2% to 100.0%) | 98 | 1.0% (0.0% to 5.6%) |
| hates_synthetics | 56 | 76.8% (64.2% to 87.5%) | 47 | 91.5% (80.1% to 97.9%) | 87.2% (74.8% to 95.7%) | 131 | 3.8% (0.8% to 8.6%) |
| android_home | 55 | 83.6% (71.7% to 92.7%) | 49 | 93.9% (83.5% to 100.0%) | 98.0% (89.3% to 100.0%) | 66 | 0.0% (0.0% to 5.8%) |
| hates_assembly | 54 | 55.6% (40.7% to 68.5%) | 52 | 76.9% (63.9% to 88.5%) | 69.2% (55.7% to 82.7%) | 22 | 0.0% (0.0% to 14.9%) |
| wool_itch | 48 | 93.8% (83.2% to 100.0%) | 34 | 94.1% (80.9% to 100.0%) | 55.9% (38.2% to 73.5%) | 100 | 2.0% (0.0% to 7.0%) |
| wide_feet | 46 | 100.0% (92.0% to 100.0%) | 35 | 91.4% (77.6% to 100.0%) | 60.0% (42.9% to 77.1%) | 52 | 9.6% (2.0% to 20.7%) |
| no_apps | 41 | 95.1% (83.9% to 100.0%) | 41 | 100.0% (91.4% to 100.0%) | 97.6% (87.4% to 100.0%) | 32 | 3.1% (0.0% to 15.7%) |
| tiny_counter | 41 | 58.5% (43.4% to 73.2%) | 39 | 74.4% (58.9% to 87.2%) | 66.7% (51.0% to 79.5%) | 47 | 2.1% (0.0% to 11.1%) |
| partner_vetoes | 35 | 25.7% (11.4% to 42.4%) | 24 | 91.7% (74.2% to 100.0%) | 79.2% (59.5% to 95.8%) | 75 | 0.0% (0.0% to 5.6%) |
| between_sizes | 33 | 63.6% (45.5% to 78.8%) | 29 | 72.4% (54.3% to 86.2%) | 75.9% (57.9% to 89.7%) | 95 | 11.6% (5.3% to 20.2%) |
| vegan | 33 | 93.9% (80.4% to 100.0%) | 20 | 100.0% (83.9% to 100.0%) | 100.0% (83.9% to 100.0%) | 59 | 6.8% (1.7% to 16.2%) |
| helps_parent | 32 | 9.4% (0.0% to 24.2%) | 30 | 60.0% (42.3% to 76.7%) | 53.3% (36.1% to 70.0%) | 58 | 1.7% (0.0% to 9.2%) |
| no_drilling | 31 | 100.0% (89.0% to 100.0%) | 29 | 96.5% (82.8% to 100.0%) | 75.9% (57.9% to 89.7%) | 32 | 0.0% (0.0% to 10.7%) |
| induction_hob (few) | 28 | 100.0% (87.9% to 100.0%) | 27 | 100.0% (87.5% to 100.0%) | 66.7% (47.8% to 85.2%) | 37 | 0.0% (0.0% to 9.6%) |
| low_sugar (few) | 28 | 89.3% (72.8% to 100.0%) | 22 | 100.0% (85.1% to 100.0%) | 68.2% (47.3% to 86.4%) | 29 | 0.0% (0.0% to 13.3%) |
| sleeps_hot (few) | 28 | 96.4% (82.3% to 100.0%) | 26 | 96.2% (81.1% to 100.0%) | 76.9% (58.0% to 92.3%) | 16 | 12.5% (0.0% to 36.0%) |
| small_hands (few) | 28 | 75.0% (56.6% to 89.3%) | 27 | 85.2% (67.5% to 96.3%) | 59.3% (40.7% to 77.8%) | 12 | 0.0% (0.0% to 24.2%) |
| fragrance_sensitive (few) | 26 | 96.2% (81.1% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 66.7% (42.9% to 85.7%) | 25 | 0.0% (0.0% to 14.9%) |
| no_plastic_food (few) | 21 | 100.0% (84.5% to 100.0%) | 20 | 90.0% (69.9% to 100.0%) | 90.0% (69.9% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| big_dog (few) | 20 | 90.0% (69.9% to 100.0%) | 18 | 77.8% (54.8% to 94.4%) | 61.1% (38.6% to 83.3%) | 22 | 0.0% (0.0% to 16.8%) |
| no_outdoor_space (few) | 19 | 100.0% (83.2% to 100.0%) | 15 | 93.3% (70.2% to 100.0%) | 86.7% (62.1% to 100.0%) | 25 | 0.0% (0.0% to 13.3%) |
| nickel_allergy (few) | 18 | 94.4% (74.2% to 100.0%) | 16 | 87.5% (64.0% to 100.0%) | 56.2% (31.2% to 81.2%) | 14 | 0.0% (0.0% to 21.5%) |
| back_injury (few) | 17 | 88.2% (65.7% to 100.0%) | 16 | 81.2% (57.0% to 100.0%) | 56.2% (31.2% to 76.9%) | 23 | 8.7% (0.0% to 26.9%) |
| heavy_chewer (few) | 17 | 76.5% (52.7% to 94.1%) | 17 | 88.2% (65.7% to 100.0%) | 64.7% (41.2% to 88.2%) | 23 | 4.3% (0.0% to 21.0%) |
| narrow_feet (few) | 16 | 81.2% (56.2% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (26.7% to 80.0%) | 27 | 3.7% (0.0% to 18.3%) |
| picky_cat (few) | 16 | 50.0% (25.0% to 75.0%) | 15 | 80.0% (54.8% to 100.0%) | 80.0% (54.8% to 100.0%) | 17 | 11.8% (0.0% to 35.2%) |
| low_vision (few) | 15 | 73.3% (48.0% to 93.3%) | 14 | 78.6% (52.4% to 100.0%) | 57.1% (28.6% to 85.7%) | 21 | 0.0% (0.0% to 16.1%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| one_event (few) | 14 | 14.3% (0.0% to 39.9%) | 14 | 78.6% (52.4% to 100.0%) | 42.9% (21.4% to 71.4%) | 29 | 0.0% (0.0% to 13.3%) |
| small_apartment (few) | 14 | 78.6% (52.4% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 84.6% (57.8% to 100.0%) | 27 | 3.7% (0.0% to 18.3%) |
| old_wiring (few) | 13 | 38.5% (15.4% to 64.5%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 18 | 16.7% (0.0% to 39.2%) |
| noise_sensitive (few) | 10 | 80.0% (49.0% to 100.0%) | 9 | 88.9% | 66.7% | 17 | 0.0% (0.0% to 19.4%) |
| weak_wifi (few) | 10 | 80.0% (49.0% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 80.0% (49.0% to 100.0%) | 11 | 9.1% |
| mouthing_toddler (few) | 8 | 50.0% | 8 | 62.5% | 75.0% | 18 | 0.0% (0.0% to 20.4%) |
| big_head (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 4 | 0.0% |
| no_caffeine (few) | 6 | 83.3% | 5 | 60.0% | 80.0% | 7 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 9 | 33.3% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 11 | 0.0% (0.0% to 25.9%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 11 | 9.1% (0.0% to 37.7%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 10 | 0.0% (0.0% to 27.8%) |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 10,709 | 202 | 0.940 (0.920 to 0.956) | 59.4% (52.0% to 66.8%) | 1.1% (0.9% to 1.3%) |
| twins | 1,954 | 977 | 0.932 (0.921 to 0.943) | 72.5% (69.6% to 75.5%) | 2.8% (1.8% to 4.0%) |

### What the photos add

Everyday orders with a photo in view, 4,351: ranking score 0.765 (0.749 to 0.780) with photos, 0.775 (0.759 to 0.789) without, difference -0.010 (-0.015 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 740 | 87.4% (84.9% to 89.7%) | 87.3% (84.7% to 89.6%) | +0.1 (-0.7 to +0.9) |
| told by photo only | 201 | 79.1% (73.0% to 84.2%) | 59.2% (52.2% to 65.8%) | +19.9 (+13.7 to +26.0) |
| told in words and by photo | 36 | 94.4% (81.9% to 100.0%) | 94.4% (81.9% to 100.0%) | +0.0 (-11.3 to +11.3) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 269 | 210 | +0.02 (-0.08 to +0.11) | -0.01 (-0.09 to +0.06) | -0.05 (-0.13 to +0.03) |
| twins, over or somebody else's, against all others | 269 | 708 | -0.07 (-0.14 to +0.01) | -0.08 (-0.14 to -0.01) | -0.11 (-0.17 to -0.05) |
| twins, over | 135 | 210 | -0.02 (-0.13 to +0.09) | +0.01 (-0.07 to +0.10) | -0.06 (-0.15 to +0.02) |
| twins, somebody else's | 134 | 210 | +0.06 (-0.06 to +0.17) | -0.04 (-0.13 to +0.06) | -0.04 (-0.14 to +0.06) |
| twins, no problem with this product | 498 | 210 | +0.11 (+0.03 to +0.20) | +0.09 (+0.01 to +0.16) | +0.08 (+0.00 to +0.16) |
| everyday, any | 875 | 9347 | +0.08 (+0.03 to +0.13) | +0.03 (-0.01 to +0.07) | +0.03 (-0.01 to +0.07) |
| everyday, over | 35 | 9347 | +0.11 (-0.07 to +0.32) | +0.19 (+0.05 to +0.34) | +0.16 (+0.03 to +0.28) |
| everyday, no problem with this product | 844 | 9347 | +0.08 (+0.03 to +0.14) | +0.03 (-0.02 to +0.07) | +0.03 (-0.01 to +0.07) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 13,229 | 0 | 0 | 92,193,205 | 5,315 | 41,527 | 0.63 |
| test | tables | 13,236 | 0 | 0 | 55,216,202 | 3,312 | 25,240 | 0.48 |
| test | no_photos | 5,121 | 0 | 0 | 46,762,818 | 7,848 | 39,887 | 0.58 |
| past | messy | 6,815 | 0 | 0 | 29,031,093 | 3,214 | 29,529 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KVZVJRXE5TA | Wool Dryer Balls, 6-Pack | 6% | 9% | 46% | 11% | 17% | no |
| Twins: told by photo only | K6FRS63PH64 | Ergonomic Mesh Office Chair with Headrest | 20% | 19% | 30% | 19% | 43% | no |
| Twins: told something that is no problem with this product | KHN3H8VNR2B | Women's Chunky Open-Front Cardigan | 13% | 13% | 19% | 13% | 11% | no |
| Twins: told only old news or somebody else's problem | KCYRKDWVQAG | Cast Iron Skillet, 12 in | 10% | 8% | 15% | 9% | 4% | no |
| Twins: told nothing on the subject | KE44JMT7S8A | Kettle Charcoal Grill, 22 in | 16% | 15% | 15% | 15% | 13% | no |
| Everyday: runs into something told in words | K4M6RG9JAT5 | Men's Shawl Collar Tuxedo Jacket | 44% | 42% | 42% | 42% | 82% | no |
| Everyday: runs into something a photo showed | KSH3J3NEF6Y | Women's V-Neck Pullover Sweater | 33% | 39% | 43% | 38% | 69% | no |
| Everyday: runs into something never told | KQVR9FZ27PF | Low-Top Canvas Sneakers | 19% | 19% | 26% | 20% | 24% | no |
| Everyday: a false lead | K2ZX43ZBZRD | Men's Corduroy Overshirt | 15% | 13% | 13% | 13% | 6% | no |
| Everyday: runs into nothing and came back | KP9668N9H6A | Over-Ear Noise Cancelling Headphones, Series 2 | 14% | 15% | 20% | 15% | 17% | yes |
| Everyday: runs into nothing and was kept | KZY6D8TVXEE | Banneton Proofing Basket and Lame Set | 8% | 8% | 11% | 8% | 8% | no |
| All test orders: the customer told a fact while being denied a return | KBW3CM79J4V | World Spice Collection, 20 Jars | 5% | 3% | 26% | 4% | 2% | no |
