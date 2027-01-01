# Report: live-test

> **PROVISIONAL: 14,214 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 7,279 of 9,410 past orders.**

Made 2027-01-01 21:19 UTC from 14,214 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.088 to -0.075), n = 12,106 of 4,138 customers<br>What M1 can show is limited: 236 of these orders (1.9% (1.7% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.011 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.089 to -0.076), n = 12,106 of 4,138 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to -0.000), n = 12,106 of 4,138 customers<br>With doubt about the formula's weights: -0.001 (-0.003 to +0.001). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.020), n = 12,106 of 4,138 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.2% (83.7% to 88.4%), n = 834<br>Google minus GBM, hard twins: right twins +8.5 (+5.4 to +11.7) points, n = 834<br>Hard pairs whose other customer told of something harmless here, 533: Google 84.4% (81.1% to 87.4%), GBM 75.6% (71.8% to 79.4%).<br>Hard pairs whose other customer told of something over, and said so, 147: Google 91.2% (85.5% to 95.2%), GBM 81.6% (74.6% to 87.8%).<br>Of these, an agent answered that it does not stand in the way, 76: Google 89.5% (80.6% to 96.0%), GBM 73.7% (62.8% to 82.9%).<br>Of these, an agent did not answer that it does not stand in the way, 71: Google 93.0% (84.5% to 98.6%), GBM 90.1% (81.0% to 97.2%).<br>Hard pairs whose other customer told of somebody else's problem, 154: Google 87.7% (81.5% to 92.9%), GBM 81.2% (74.3% to 87.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (3.0 to 3.6) points, n = 12,106 of 4,138 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+3.0 to +3.6) points, n = 12,106 of 4,138 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 79.0% (71.5% to 85.5%), n = 138<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.6% (52.9% to 69.6%), n = 138<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.4 (+10.4 to +24.6) points, n = 138<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 138 pairs: 79.0% (71.5% to 85.5%) with photos, 61.6% (52.9% to 69.6%) without. The photos move Google from the wrong customer to the right one in 26 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 97 pairs remain without the 41 in which a customer's words describe another view than the picture: 79.4% (70.3% to 86.6%) with photos, 59.8% (49.5% to 69.1%) without. The photos move Google from the wrong customer to the right one in 20 pairs and from the right one to the wrong one in 1.<br>All 151 hard pairs told by photo only: 79.5% (72.3% to 85.4%) with photos, 61.6% (53.6% to 69.5%) without. The photos move Google from the wrong customer to the right one in 29 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.3% (46.4% to 62.0%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.019 (-0.071 to 0.107), n = 220 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 12,106 of 4,138 customers<br>The gain is too small to matter. |

## Everyday orders: 12,106, of 4,138 customers

Orders of one customer are alike, so they tell as much as 6,747 independent orders would about the true odds, and as 10,680 about what came back.

13.9% (13.2% to 14.5%) came back. Saying that of every order would give a log loss of 0.403 (0.391 to 0.414).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.822 to 0.838) | 0.745 (0.732 to 0.757) | 0.355 (0.344 to 0.366) | 0.3 (0.2 to 0.6) | +0.3 (+0.1 to +0.6) |
| GBM | 0.839 (0.832 to 0.847) | 0.749 (0.737 to 0.762) | 0.353 (0.342 to 0.364) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.4) |
| Google | 0.757 (0.747 to 0.767) | 0.724 (0.711 to 0.737) | 0.372 (0.362 to 0.384) | 3.3 (3.0 to 3.6) | +3.3 (+3.0 to +3.6) |
| GBM + Google | 0.838 (0.831 to 0.846) | 0.749 (0.737 to 0.762) | 0.353 (0.342 to 0.365) | 0.5 (0.4 to 0.8) | -0.0 (-0.3 to +0.2) |
| GBM, same formula without Google | 0.839 (0.832 to 0.847) | 0.749 (0.737 to 0.762) | 0.353 (0.342 to 0.364) | 0.4 (0.3 to 0.7) | +0.0 (-0.2 to +0.3) |
| GBM, tables only | 0.839 (0.832 to 0.847) | 0.747 (0.735 to 0.760) | 0.354 (0.343 to 0.365) | 0.4 (0.3 to 0.7) | +0.3 (+0.1 to +0.5) |
| GBM told the facts by hand | 0.840 (0.833 to 0.848) | 0.752 (0.740 to 0.764) | 0.351 (0.340 to 0.362) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.4) |
| Google, tables only | 0.781 (0.772 to 0.790) | 0.728 (0.715 to 0.740) | 0.364 (0.353 to 0.376) | 1.2 (0.9 to 1.4) | +1.1 (+0.8 to +1.4) |
| Average of GBM and Google | 0.814 (0.806 to 0.822) | 0.742 (0.729 to 0.754) | 0.358 (0.347 to 0.369) | 1.8 (1.5 to 2.0) | +1.8 (+1.5 to +2.0) |
| The product's past return rate | 0.768 (0.758 to 0.778) | 0.720 (0.708 to 0.733) | 0.365 (0.354 to 0.377) | 0.3 (0.2 to 0.6) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.798 to 0.821) | 0.313 (0.302 to 0.325) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.011 to -0.007) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.066 to +0.080) | +0.021 (+0.014 to +0.027) | -0.018 (-0.021 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.011 to -0.006) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.082 (+0.075 to +0.088) | +0.025 (+0.019 to +0.032) | -0.019 (-0.023 to -0.016) |
| GBM minus GBM + Google | +0.001 (+0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.081 (-0.087 to -0.075) | -0.025 (-0.031 to -0.020) | +0.019 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 16.0% (15.2% to 16.6%) | 28.2% (27.4% to 29.0%) | 46.6% (45.6% to 47.4%) |
| GBM | 16.5% (15.8% to 17.2%) | 28.8% (27.9% to 29.6%) | 47.4% (46.5% to 48.3%) |
| Google | 14.4% (13.6% to 15.0%) | 26.0% (25.1% to 26.9%) | 43.9% (42.9% to 44.7%) |
| GBM + Google | 16.7% (15.9% to 17.3%) | 28.8% (28.0% to 29.7%) | 47.4% (46.6% to 48.4%) |
| GBM, same formula without Google | 16.5% (15.8% to 17.2%) | 28.8% (27.9% to 29.6%) | 47.4% (46.5% to 48.3%) |
| GBM, tables only | 16.3% (15.5% to 16.9%) | 28.4% (27.6% to 29.3%) | 46.9% (46.0% to 47.8%) |
| GBM told the facts by hand | 17.0% (16.3% to 17.6%) | 29.0% (28.2% to 29.9%) | 47.6% (46.7% to 48.5%) |
| Google, tables only | 14.9% (14.3% to 15.6%) | 26.5% (25.5% to 27.3%) | 44.5% (43.5% to 45.4%) |
| Average of GBM and Google | 16.0% (15.3% to 16.7%) | 27.8% (26.9% to 28.7%) | 46.2% (45.3% to 47.1%) |
| The product's past return rate | 13.0% (12.4% to 13.7%) | 24.3% (23.5% to 25.1%) | 42.9% (41.9% to 43.8%) |
| True odds (the ceiling) | 25.1% (24.6% to 25.6%) | 39.1% (38.4% to 39.7%) | 56.6% (56.0% to 57.2%) |

## Twin orders: 2,108, of 2,108 customers

25.6% (23.9% to 27.4%) came back. Saying that of every order would give a log loss of 0.569 (0.550 to 0.588).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.535 (0.508 to 0.561) | 0.644 (0.619 to 0.669) | 0.578 (0.550 to 0.608) | 8.7 (8.3 to 9.3) | -8.6 (-9.1 to -8.1) |
| GBM | 0.670 (0.648 to 0.690) | 0.685 (0.660 to 0.711) | 0.545 (0.518 to 0.573) | 6.9 (6.4 to 7.3) | -6.9 (-7.3 to -6.4) |
| Google | 0.658 (0.635 to 0.680) | 0.671 (0.646 to 0.696) | 0.603 (0.578 to 0.627) | 8.7 (8.1 to 9.7) | +8.5 (+7.6 to +9.5) |
| GBM + Google | 0.710 (0.691 to 0.729) | 0.697 (0.672 to 0.721) | 0.535 (0.510 to 0.562) | 6.2 (5.8 to 6.7) | -6.2 (-6.7 to -5.8) |
| GBM, same formula without Google | 0.670 (0.648 to 0.690) | 0.685 (0.660 to 0.711) | 0.546 (0.519 to 0.575) | 7.2 (6.8 to 7.7) | -7.2 (-7.7 to -6.8) |
| GBM, tables only | 0.541 (0.513 to 0.567) | 0.641 (0.617 to 0.667) | 0.580 (0.552 to 0.611) | 9.0 (8.6 to 9.5) | -8.9 (-9.4 to -8.5) |
| GBM told the facts by hand | 0.795 (0.780 to 0.811) | 0.728 (0.704 to 0.752) | 0.506 (0.484 to 0.529) | 1.8 (1.3 to 2.2) | -1.7 (-2.2 to -1.3) |
| Google, tables only | 0.523 (0.493 to 0.551) | 0.635 (0.610 to 0.661) | 0.580 (0.551 to 0.610) | 7.6 (7.0 to 8.2) | -6.9 (-7.4 to -6.4) |
| Average of GBM and Google | 0.711 (0.690 to 0.729) | 0.690 (0.665 to 0.715) | 0.527 (0.505 to 0.548) | 2.8 (2.3 to 3.4) | +0.8 (+0.2 to +1.5) |
| The product's past return rate | 0.490 (0.464 to 0.516) | 0.626 (0.602 to 0.651) | 0.586 (0.557 to 0.618) | 9.1 (8.6 to 9.6) | -9.1 (-9.6 to -8.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.785 (0.763 to 0.807) | 0.467 (0.444 to 0.489) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.135 (-0.148 to -0.122) | -0.041 (-0.053 to -0.030) | +0.033 (+0.027 to +0.040) |
| Regression minus Google | -0.123 (-0.152 to -0.096) | -0.027 (-0.054 to -0.001) | -0.026 (-0.055 to +0.006) |
| Regression minus GBM + Google | -0.175 (-0.191 to -0.160) | -0.053 (-0.067 to -0.040) | +0.043 (+0.035 to +0.051) |
| GBM minus Google | +0.011 (-0.013 to +0.037) | +0.014 (-0.010 to +0.037) | -0.059 (-0.085 to -0.030) |
| GBM minus GBM + Google | -0.041 (-0.046 to -0.036) | -0.012 (-0.017 to -0.007) | +0.010 (+0.007 to +0.013) |
| Google minus GBM + Google | -0.052 (-0.075 to -0.031) | -0.026 (-0.045 to -0.006) | +0.068 (+0.042 to +0.093) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.5% (7.9% to 9.7%) | 17.6% (16.4% to 18.5%) | 31.3% (30.0% to 32.7%) |
| GBM | 10.1% (9.3% to 10.9%) | 19.7% (18.6% to 20.8%) | 35.7% (34.4% to 36.9%) |
| Google | 8.5% (7.7% to 9.2%) | 17.2% (16.2% to 18.1%) | 32.2% (31.0% to 33.5%) |
| GBM + Google | 10.7% (9.8% to 11.5%) | 20.1% (19.1% to 21.1%) | 36.7% (35.4% to 37.9%) |
| GBM, same formula without Google | 10.1% (9.3% to 10.9%) | 19.7% (18.6% to 20.8%) | 35.7% (34.4% to 36.9%) |
| GBM, tables only | 8.6% (7.9% to 9.4%) | 17.1% (16.0% to 18.2%) | 31.7% (30.4% to 33.1%) |
| GBM told the facts by hand | 11.9% (11.3% to 12.5%) | 22.7% (21.9% to 23.6%) | 39.6% (38.5% to 40.8%) |
| Google, tables only | 8.4% (7.7% to 9.4%) | 16.8% (15.7% to 18.0%) | 31.8% (30.4% to 33.1%) |
| Average of GBM and Google | 11.1% (10.4% to 11.8%) | 19.7% (18.8% to 20.8%) | 34.4% (33.1% to 35.6%) |
| The product's past return rate | 8.6% (8.1% to 9.1%) | 16.5% (15.9% to 17.3%) | 30.0% (29.1% to 31.2%) |
| True odds (the ceiling) | 14.7% (14.3% to 15.0%) | 26.7% (26.1% to 27.3%) | 46.2% (45.3% to 47.1%) |

## Twins: 1,054 pairs, 834 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 834 | All pairs, 1,054 | The other customer told something that is no problem with this product, 533 | The other customer told only of something that is over, and said so, 147 | The other customer told only of somebody else's problem, 154 | The other customer told nothing on the subject, 220 |
|---|---|---|---|---|---|---|
| Regression | 53.2% (49.6% to 56.6%) | 50.7% (47.6% to 53.7%) | 52.0% (47.6% to 56.3%) | 53.7% (45.7% to 61.9%) | 57.1% (49.2% to 64.9%) | 40.9% (34.1% to 47.5%) |
| GBM | 77.7% (74.8% to 80.5%) | 74.3% (71.6% to 76.9%) | 75.6% (71.8% to 79.5%) | 81.6% (74.6% to 87.8%) | 81.2% (74.3% to 87.0%) | 61.4% (54.8% to 67.7%) |
| Google | 86.2% (83.7% to 88.4%) | 85.9% (83.6% to 87.9%) | 84.4% (81.0% to 87.4%) | 91.2% (85.5% to 95.2%) | 87.7% (81.5% to 92.9%) | 84.5% (79.2% to 89.1%) |
| GBM + Google | 85.2% (82.7% to 87.5%) | 83.3% (80.9% to 85.6%) | 84.0% (80.7% to 87.1%) | 87.1% (80.7% to 92.5%) | 87.7% (81.5% to 92.9%) | 75.9% (69.5% to 81.1%) |
| GBM, same formula without Google | 77.7% (74.8% to 80.5%) | 74.3% (71.6% to 76.9%) | 75.6% (71.8% to 79.5%) | 81.6% (74.6% to 87.8%) | 81.2% (74.3% to 87.0%) | 61.4% (54.8% to 67.7%) |
| GBM, tables only | 53.5% (49.9% to 56.8%) | 50.2% (47.2% to 53.2%) | 50.8% (46.5% to 55.2%) | 57.1% (49.1% to 65.3%) | 59.1% (51.2% to 66.9%) | 37.7% (31.4% to 44.5%) |
| GBM told the facts by hand | 93.5% (91.6% to 95.2%) | 93.6% (92.0% to 95.1%) | 96.6% (94.7% to 98.1%) | 77.5% (70.2% to 84.4%) | 98.0% (94.4% to 100.0%) | 94.1% (90.1% to 96.8%) |
| Google, tables only | 53.8% (50.2% to 57.3%) | 51.7% (48.7% to 54.8%) | 50.8% (46.5% to 55.1%) | 61.2% (53.1% to 69.4%) | 57.1% (49.2% to 64.9%) | 43.6% (36.8% to 50.2%) |
| Average of GBM and Google | 88.0% (85.6% to 90.2%) | 87.1% (84.9% to 89.1%) | 86.3% (83.1% to 89.3%) | 91.8% (86.3% to 95.9%) | 90.3% (84.5% to 94.8%) | 83.6% (78.2% to 88.2%) |
| The product's past return rate | 50.0% (46.6% to 53.4%) | 50.0% (47.0% to 53.0%) | 50.0% (45.8% to 54.2%) | 50.0% (42.0% to 58.0%) | 50.0% (42.2% to 57.8%) | 50.0% (43.5% to 56.5%) |
| True odds (the ceiling) | 98.1% (96.9% to 98.9%) | 98.2% (97.2% to 99.1%) | 98.5% (97.1% to 99.4%) | 99.3% (96.2% to 100.0%) | 95.5% (90.9% to 98.1%) | 98.6% (96.1% to 100.0%) |
| Google, no photos | 82.8% (80.2% to 85.4%) | 81.9% (79.4% to 84.2%) | 80.5% (76.9% to 83.7%) | 89.8% (83.9% to 94.6%) | 84.4% (77.9% to 89.6%) | 78.2% (72.3% to 83.2%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.7% to 53.5%) | 50.1% (47.1% to 53.1%) |
| More returns refused | 49.9% (46.6% to 53.3%) | 50.0% (47.0% to 53.1%) |
| More text by the customer | 50.4% (47.0% to 53.8%) | 50.2% (47.2% to 53.2%) |
| More conversations | 49.6% (46.3% to 53.0%) | 49.5% (46.5% to 52.5%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 236 | 0.69 (0.58 to 0.77) | 0.71 (0.62 to 0.78) | 0.35 (0.21 to 0.46) | 0.72 (0.64 to 0.79) |
| Runs into something told in words only | 196 | 0.68 (0.57 to 0.78) | 0.69 (0.57 to 0.78) | 0.30 (0.14 to 0.43) | 0.70 (0.59 to 0.79) |
| Runs into something told by photo only (few) | 7 | 0.46 | 0.36 | 0.18 | 0.36 |
| Runs into something told in words and by photo (few) | 33 | 0.68 (0.42 to 0.85) | 0.75 (0.51 to 0.89) | 0.56 (0.23 to 0.75) | 0.77 (0.57 to 0.88) |
| Runs into something never told | 310 | 0.76 (0.70 to 0.81) | 0.76 (0.70 to 0.81) | 0.69 (0.61 to 0.76) | 0.76 (0.70 to 0.81) |
| Runs into nothing | 11,560 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 1,014 | 0.85 (0.83 to 0.88) | 0.85 (0.83 to 0.88) | 0.72 (0.69 to 0.76) | 0.85 (0.82 to 0.87) |
| Last contact by email | 4,285 | 0.83 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 2,998 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by phone | 4,823 | 0.84 (0.83 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| 1 conversation | 2,072 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 3,260 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,481 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 3,293 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.88) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.88) |
| Was denied a return before | 2,449 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.74 (0.72 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return | 52 | 0.67 (0.43 to 0.80) | 0.76 (0.56 to 0.87) | 0.58 (0.33 to 0.74) | 0.75 (0.54 to 0.87) |
| Never denied a return | 9,657 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.84) |
| Had an approved return that was never sent | 2,490 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.87) | 0.78 (0.76 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 23 | 0.73 (0.30 to 0.92) | 0.82 (0.49 to 0.95) | 0.84 (0.56 to 0.96) | 0.83 (0.52 to 0.97) |
| No approved return left unsent | 9,616 | 0.83 (0.82 to 0.84) | 0.83 (0.83 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 1,552 | 0.77 (0.74 to 0.79) | 0.77 (0.74 to 0.79) | 0.72 (0.68 to 0.74) | 0.77 (0.74 to 0.79) |
| Customer for a year or more | 10,554 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 747 | 0.69 (0.64 to 0.73) | 0.72 (0.68 to 0.75) | 0.60 (0.55 to 0.65) | 0.71 (0.67 to 0.75) |
| On sale for 3 months or more | 11,359 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 7,440 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.81 to 0.84) |
| At least one photo | 4,666 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 981 | 75.0% (72.1% to 77.8%) | 800 | 87.5% (85.0% to 89.8%) | 81.1% (78.3% to 83.8%) |
| told by photo only | 219 | 45.7% (39.2% to 52.5%) | 213 | 77.9% (71.9% to 83.6%) | 47.4% (40.8% to 54.1%) |
| told in words and by photo | 73 | 82.2% (71.9% to 90.4%) | 41 | 95.1% (83.9% to 100.0%) | 80.5% (66.0% to 92.7%) |
| never told | 302 | 1.7% (0.3% to 3.8%) | 0 | - | - |
| told less than 3 months ago | 87 | 66.7% (55.7% to 77.1%) | 47 | 93.6% (82.8% to 100.0%) | 76.6% (62.8% to 87.2%) |
| told 3 to 12 months ago | 289 | 72.0% (66.2% to 77.5%) | 237 | 89.0% (84.4% to 92.8%) | 72.2% (66.1% to 78.1%) |
| told 1 to 2 years ago | 278 | 70.5% (64.9% to 75.7%) | 236 | 85.2% (80.1% to 89.8%) | 78.4% (72.7% to 83.5%) |
| told more than 2 years ago | 619 | 70.1% (66.4% to 73.8%) | 534 | 84.1% (80.7% to 87.1%) | 73.2% (69.3% to 77.1%) |
| told by email | 503 | 68.0% (63.7% to 72.0%) | 429 | 85.3% (81.7% to 88.3%) | 71.1% (66.6% to 75.5%) |
| told by chat | 346 | 66.2% (60.9% to 71.2%) | 279 | 85.0% (80.3% to 88.9%) | 71.0% (65.2% to 76.0%) |
| told by phone | 424 | 76.6% (72.3% to 80.7%) | 346 | 87.3% (83.4% to 90.5%) | 80.9% (76.3% to 84.7%) |
| told no fact while being denied a return | 1,210 | 70.1% (67.4% to 72.7%) | 1,001 | 86.1% (83.8% to 88.1%) | 74.1% (71.3% to 76.8%) |
| told a fact while being denied a return | 63 | 76.2% (64.3% to 85.9%) | 53 | 81.1% (68.6% to 90.6%) | 77.4% (64.5% to 88.7%) |
| told no fact about a return approved but never sent | 1,251 | 70.5% (67.8% to 73.1%) | 1,038 | 86.3% (84.1% to 88.5%) | 74.2% (71.4% to 76.8%) |
| told a fact about a return approved but never sent (few) | 22 | 63.6% (42.4% to 82.6%) | 16 | 56.2% (31.2% to 81.2%) | 81.2% (57.0% to 100.0%) |
| 1 conversation | 203 | 75.9% (69.3% to 81.8%) | 183 | 88.5% (83.1% to 92.4%) | 80.9% (74.6% to 86.9%) |
| 2 or 3 conversations | 407 | 72.7% (68.1% to 77.2%) | 366 | 84.2% (80.1% to 87.7%) | 73.5% (68.6% to 77.9%) |
| 4 to 7 conversations | 402 | 68.7% (63.9% to 73.1%) | 331 | 86.7% (82.6% to 90.0%) | 75.8% (70.9% to 80.1%) |
| 8 or more conversations | 261 | 65.1% (58.8% to 71.5%) | 174 | 85.1% (79.0% to 90.2%) | 66.1% (58.8% to 73.0%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 97 | 8.2% (3.1% to 15.5%) | 50 | 64.0% (50.0% to 76.0%) | 84.0% (71.5% to 92.0%) | 199 | 1.0% (0.0% to 5.5%) |
| petite | 80 | 65.0% (54.1% to 74.6%) | 58 | 84.5% (73.1% to 93.1%) | 65.5% (52.7% to 77.6%) | 110 | 8.2% (3.7% to 14.9%) |
| tall | 80 | 65.0% (53.4% to 75.9%) | 50 | 82.0% (69.2% to 92.0%) | 72.0% (58.3% to 84.0%) | 67 | 3.0% (0.0% to 10.3%) |
| iphone_home | 66 | 78.8% (67.5% to 87.9%) | 58 | 87.9% (77.1% to 94.8%) | 96.5% (88.3% to 100.0%) | 107 | 0.9% (0.0% to 5.1%) |
| android_home | 58 | 84.5% (73.1% to 93.1%) | 52 | 94.2% (84.4% to 100.0%) | 98.1% (89.9% to 100.0%) | 71 | 0.0% (0.0% to 5.3%) |
| hates_assembly | 58 | 53.4% (40.8% to 65.7%) | 56 | 75.0% (62.3% to 85.7%) | 66.1% (53.0% to 78.6%) | 24 | 0.0% (0.0% to 13.8%) |
| hates_synthetics | 57 | 75.4% (62.9% to 86.2%) | 47 | 91.5% (80.1% to 97.9%) | 87.2% (74.8% to 95.7%) | 140 | 3.6% (0.7% to 8.1%) |
| wool_itch | 50 | 94.0% (83.8% to 100.0%) | 35 | 94.3% (81.4% to 100.0%) | 54.3% (37.1% to 71.4%) | 104 | 1.9% (0.0% to 6.8%) |
| wide_feet | 48 | 100.0% (92.3% to 100.0%) | 37 | 91.9% (78.7% to 100.0%) | 59.5% (43.2% to 75.7%) | 53 | 9.4% (1.9% to 20.4%) |
| no_apps | 47 | 93.6% (82.8% to 100.0%) | 47 | 97.9% (88.9% to 100.0%) | 97.9% (88.9% to 100.0%) | 34 | 2.9% (0.0% to 14.9%) |
| tiny_counter | 44 | 61.4% (46.6% to 75.0%) | 42 | 76.2% (61.5% to 88.1%) | 64.3% (49.2% to 78.6%) | 51 | 2.0% (0.0% to 10.3%) |
| partner_vetoes | 41 | 21.9% (9.5% to 37.0%) | 28 | 92.9% (77.3% to 100.0%) | 82.1% (64.4% to 96.4%) | 83 | 0.0% (0.0% to 5.2%) |
| vegan | 37 | 94.6% (82.3% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 61 | 6.6% (1.6% to 15.7%) |
| helps_parent | 35 | 8.6% (0.0% to 22.4%) | 33 | 60.6% (42.4% to 78.8%) | 54.5% (36.4% to 72.7%) | 61 | 1.6% (0.0% to 8.7%) |
| induction_hob | 34 | 100.0% (89.8% to 100.0%) | 33 | 100.0% (89.6% to 100.0%) | 63.6% (45.5% to 78.8%) | 45 | 2.2% (0.0% to 11.6%) |
| between_sizes | 33 | 63.6% (45.5% to 78.8%) | 29 | 72.4% (54.3% to 86.2%) | 75.9% (57.9% to 89.7%) | 100 | 12.0% (5.1% to 21.0%) |
| no_drilling | 33 | 100.0% (89.6% to 100.0%) | 31 | 96.8% (83.8% to 100.0%) | 77.4% (60.2% to 90.3%) | 38 | 0.0% (0.0% to 9.2%) |
| sleeps_hot | 31 | 96.8% (83.8% to 100.0%) | 29 | 93.1% (78.0% to 100.0%) | 75.9% (57.9% to 89.7%) | 21 | 9.5% (0.0% to 28.9%) |
| small_hands | 31 | 77.4% (60.2% to 90.3%) | 30 | 86.7% (70.3% to 96.7%) | 60.0% (40.0% to 76.7%) | 12 | 0.0% (0.0% to 24.2%) |
| low_sugar (few) | 28 | 89.3% (72.8% to 100.0%) | 22 | 100.0% (85.1% to 100.0%) | 68.2% (47.3% to 86.4%) | 30 | 0.0% (0.0% to 12.9%) |
| fragrance_sensitive (few) | 26 | 96.2% (81.1% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 66.7% (42.9% to 85.7%) | 28 | 0.0% (0.0% to 13.3%) |
| big_dog (few) | 23 | 91.3% (73.1% to 100.0%) | 19 | 79.0% (56.7% to 94.7%) | 63.2% (41.0% to 84.2%) | 22 | 0.0% (0.0% to 16.8%) |
| no_outdoor_space (few) | 22 | 100.0% (85.1% to 100.0%) | 18 | 94.4% (74.2% to 100.0%) | 83.3% (60.8% to 100.0%) | 29 | 0.0% (0.0% to 11.7%) |
| no_plastic_food (few) | 22 | 100.0% (85.1% to 100.0%) | 21 | 90.5% (71.1% to 100.0%) | 90.5% (71.1% to 100.0%) | 20 | 0.0% (0.0% to 16.1%) |
| back_injury (few) | 19 | 89.5% (68.6% to 100.0%) | 18 | 83.3% (60.8% to 100.0%) | 55.6% (33.3% to 77.8%) | 30 | 10.0% (0.0% to 25.7%) |
| heavy_chewer (few) | 19 | 79.0% (56.7% to 94.7%) | 19 | 89.5% (68.6% to 100.0%) | 63.2% (36.8% to 84.2%) | 24 | 4.2% (0.0% to 20.2%) |
| nickel_allergy (few) | 19 | 94.7% (75.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 58.8% (35.3% to 82.3%) | 14 | 0.0% (0.0% to 21.5%) |
| picky_cat (few) | 18 | 50.0% (27.8% to 72.2%) | 17 | 76.5% (52.7% to 94.1%) | 82.3% (59.0% to 100.0%) | 18 | 11.1% (0.0% to 33.5%) |
| low_vision (few) | 16 | 75.0% (50.0% to 93.8%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 22 | 0.0% (0.0% to 15.5%) |
| narrow_feet (few) | 16 | 81.2% (56.2% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (26.7% to 80.0%) | 29 | 3.5% (0.0% to 17.2%) |
| small_apartment (few) | 15 | 80.0% (54.8% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 29 | 3.5% (0.0% to 17.2%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 24 | 0.0% (0.0% to 14.3%) |
| one_event (few) | 14 | 14.3% (0.0% to 39.9%) | 14 | 78.6% (52.4% to 100.0%) | 42.9% (21.4% to 71.4%) | 30 | 0.0% (0.0% to 12.9%) |
| old_wiring (few) | 13 | 38.5% (15.4% to 64.5%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 20 | 20.0% (5.0% to 41.6%) |
| noise_sensitive (few) | 10 | 80.0% (49.0% to 100.0%) | 9 | 88.9% | 66.7% | 18 | 0.0% (0.0% to 18.4%) |
| weak_wifi (few) | 10 | 80.0% (49.0% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 80.0% (49.0% to 100.0%) | 13 | 7.7% (0.0% to 33.3%) |
| mouthing_toddler (few) | 9 | 55.6% | 9 | 55.6% | 77.8% | 20 | 0.0% (0.0% to 18.4%) |
| big_head (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 4 | 0.0% |
| no_caffeine (few) | 6 | 83.3% | 5 | 60.0% | 80.0% | 8 | 0.0% |
| narrow_stairs (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 10 | 30.0% (10.0% to 60.3%) |
| old_tv (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 13 | 0.0% (0.0% to 22.8%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 4 | 25.0% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 11 | 9.1% (0.0% to 37.7%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 10 | 0.0% (0.0% to 27.8%) |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 11,495 | 219 | 0.939 (0.920 to 0.956) | 58.9% (51.7% to 66.1%) | 1.1% (0.9% to 1.3%) |
| twins | 2,108 | 1,054 | 0.932 (0.921 to 0.942) | 72.8% (70.0% to 75.4%) | 2.8% (1.8% to 3.9%) |

### What the photos add

Everyday orders with a photo in view, 4,666: ranking score 0.764 (0.749 to 0.778) with photos, 0.775 (0.760 to 0.788) without, difference -0.011 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 800 | 87.5% (85.0% to 89.8%) | 87.4% (84.9% to 89.6%) | +0.1 (-0.6 to +0.9) |
| told by photo only | 213 | 77.9% (71.8% to 83.1%) | 58.7% (52.0% to 65.7%) | +19.2 (+13.2 to +25.1) |
| told in words and by photo | 41 | 95.1% (83.9% to 100.0%) | 95.1% (83.9% to 100.0%) | +0.0 (-10.1 to +10.1) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 301 | 220 | +0.02 (-0.07 to +0.11) | -0.02 (-0.09 to +0.06) | -0.06 (-0.13 to +0.02) |
| twins, over or somebody else's, against all others | 301 | 753 | -0.07 (-0.14 to +0.01) | -0.08 (-0.14 to -0.02) | -0.12 (-0.17 to -0.06) |
| twins, over | 147 | 220 | -0.02 (-0.12 to +0.08) | +0.02 (-0.06 to +0.11) | -0.06 (-0.14 to +0.03) |
| twins, somebody else's | 154 | 220 | +0.06 (-0.05 to +0.19) | -0.05 (-0.14 to +0.05) | -0.06 (-0.15 to +0.04) |
| twins, no problem with this product | 533 | 220 | +0.12 (+0.03 to +0.20) | +0.09 (+0.02 to +0.16) | +0.08 (+0.01 to +0.16) |
| everyday, any | 942 | 10032 | +0.09 (+0.04 to +0.13) | +0.03 (-0.01 to +0.07) | +0.03 (-0.00 to +0.07) |
| everyday, over | 40 | 10032 | +0.10 (-0.07 to +0.32) | +0.18 (+0.04 to +0.32) | +0.15 (+0.02 to +0.27) |
| everyday, no problem with this product | 906 | 10032 | +0.09 (+0.03 to +0.14) | +0.03 (-0.01 to +0.07) | +0.03 (-0.01 to +0.07) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 14,215 | 0 | 0 | 98,981,105 | 5,307 | 41,527 | 0.63 |
| test | tables | 14,219 | 0 | 0 | 59,278,838 | 3,312 | 25,240 | 0.48 |
| test | no_photos | 5,493 | 0 | 0 | 50,199,773 | 7,847 | 39,887 | 0.58 |
| past | messy | 7,279 | 0 | 0 | 30,919,904 | 3,189 | 29,529 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KGQBVNCNXGW | Women's Button-Front Knit Top, 3/4 Sleeve | 14% | 21% | 46% | 24% | 49% | no |
| Twins: told by photo only | K7JXSFW47J7 | Slip-On Kitchen Clogs, Non-Slip Sole | 24% | 23% | 30% | 24% | 54% | no |
| Twins: told something that is no problem with this product | KDNTER7CX7V | Video Doorbell, 2K, Battery Powered | 11% | 9% | 19% | 10% | 3% | no |
| Twins: told only old news or somebody else's problem | KVZ8CN753S6 | Upholstered Platform Bed Frame, Queen | 12% | 11% | 15% | 11% | 7% | no |
| Twins: told nothing on the subject | KQEYN5D5CFW | Nonstick Griddle Pan, 11 in | 15% | 17% | 15% | 16% | 8% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 13% | 53% | yes |
| Everyday: runs into something a photo showed | KBSWX529BQV | Women's Fine Merino Turtleneck | 17% | 20% | 40% | 20% | 18% | no |
| Everyday: runs into something never told | KC7C87XFEKJ | Multi-Styler with 5 Attachments | 17% | 17% | 25% | 16% | 37% | yes |
| Everyday: a false lead | KH4ABM2NGHH | Inflatable Paddle Board Package, 10 ft 6 in | 11% | 10% | 13% | 11% | 9% | no |
| Everyday: runs into nothing and came back | KA6TK4H8958 | Women's Mohair-Blend Cardigan | 23% | 22% | 20% | 22% | 19% | yes |
| Everyday: runs into nothing and was kept | KNMVABJN2CY | Wired Keyboard and Mouse Combo | 15% | 15% | 11% | 14% | 9% | no |
| All test orders: the customer told a fact while being denied a return | KART745TNSY | Petite Wrap Dress, 3/4 Sleeve | 27% | 28% | 28% | 26% | 10% | no |
