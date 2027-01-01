# Report: live-test

> **PROVISIONAL: 13,593 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 6,989 of 9,410 past orders.**

Made 2027-01-01 17:21 UTC from 13,593 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.089 to -0.075), n = 11,577 of 4,066 customers<br>What M1 can show is limited: 224 of these orders (1.9% (1.7% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.011 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.089 to -0.075), n = 11,577 of 4,066 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 11,577 of 4,066 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.003 to +0.001). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.019), n = 11,577 of 4,066 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.2% (83.5% to 88.5%), n = 795<br>Google minus GBM, hard twins: right twins +7.5 (+4.3 to +10.7) points, n = 795<br>Hard pairs whose other customer told of something harmless here, 512: Google 84.2% (80.8% to 87.3%), GBM 76.4% (72.5% to 80.1%).<br>Hard pairs whose other customer told of something over, and said so, 140: Google 92.1% (86.5% to 96.4%), GBM 82.9% (75.8% to 88.6%).<br>Of these, an agent answered that it does not stand in the way, 73: Google 90.4% (81.5% to 95.9%), GBM 75.3% (64.4% to 84.9%).<br>Of these, an agent did not answer that it does not stand in the way, 67: Google 94.0% (85.6% to 98.5%), GBM 91.0% (81.8% to 97.0%).<br>Hard pairs whose other customer told of somebody else's problem, 143: Google 87.4% (81.0% to 92.3%), GBM 82.5% (75.5% to 88.1%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (3.0 to 3.6) points, n = 11,577 of 4,066 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+3.0 to +3.6) points, n = 11,577 of 4,066 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 79.0% (71.3% to 85.7%), n = 133<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 60.9% (52.4% to 69.2%), n = 133<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +18.1 (+10.5 to +25.1) points, n = 133<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 133 pairs: 79.0% (71.3% to 85.7%) with photos, 60.9% (52.4% to 69.2%) without. The photos move Google from the wrong customer to the right one in 26 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 92 pairs remain without the 41 in which a customer's words describe another view than the picture: 79.3% (70.0% to 87.0%) with photos, 58.7% (48.5% to 68.5%) without. The photos move Google from the wrong customer to the right one in 20 pairs and from the right one to the wrong one in 1.<br>All 145 hard pairs told by photo only: 80.0% (72.8% to 86.2%) with photos, 61.4% (53.3% to 69.0%) without. The photos move Google from the wrong customer to the right one in 29 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.1% (46.0% to 62.0%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.015 (-0.073 to 0.107), n = 213 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 11,577 of 4,066 customers<br>The gain is too small to matter. |

## Everyday orders: 11,577, of 4,066 customers

Orders of one customer are alike, so they tell as much as 6,566 independent orders would about the true odds, and as 10,111 about what came back.

13.9% (13.2% to 14.5%) came back. Saying that of every order would give a log loss of 0.403 (0.390 to 0.414).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.822 to 0.838) | 0.745 (0.733 to 0.758) | 0.355 (0.343 to 0.366) | 0.3 (0.2 to 0.6) | +0.3 (+0.1 to +0.5) |
| GBM | 0.839 (0.831 to 0.846) | 0.750 (0.737 to 0.762) | 0.353 (0.341 to 0.364) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google | 0.757 (0.747 to 0.767) | 0.724 (0.711 to 0.738) | 0.373 (0.362 to 0.383) | 3.3 (3.0 to 3.6) | +3.3 (+3.0 to +3.6) |
| GBM + Google | 0.838 (0.830 to 0.846) | 0.749 (0.737 to 0.762) | 0.353 (0.342 to 0.364) | 0.5 (0.4 to 0.7) | -0.1 (-0.4 to +0.1) |
| GBM, same formula without Google | 0.839 (0.831 to 0.846) | 0.750 (0.737 to 0.762) | 0.353 (0.341 to 0.364) | 0.4 (0.3 to 0.6) | -0.1 (-0.3 to +0.1) |
| GBM, tables only | 0.839 (0.831 to 0.847) | 0.748 (0.735 to 0.760) | 0.354 (0.342 to 0.365) | 0.4 (0.3 to 0.7) | +0.3 (+0.0 to +0.5) |
| GBM told the facts by hand | 0.840 (0.832 to 0.848) | 0.752 (0.740 to 0.765) | 0.351 (0.340 to 0.362) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google, tables only | 0.781 (0.771 to 0.791) | 0.727 (0.714 to 0.741) | 0.364 (0.352 to 0.375) | 1.1 (0.9 to 1.4) | +1.1 (+0.8 to +1.3) |
| Average of GBM and Google | 0.814 (0.805 to 0.822) | 0.742 (0.729 to 0.754) | 0.358 (0.347 to 0.368) | 1.7 (1.5 to 2.0) | +1.7 (+1.5 to +2.0) |
| The product's past return rate | 0.767 (0.757 to 0.777) | 0.721 (0.708 to 0.733) | 0.365 (0.353 to 0.377) | 0.3 (0.2 to 0.6) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.796 to 0.821) | 0.314 (0.302 to 0.325) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.011 to -0.007) | -0.004 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.066 to +0.080) | +0.021 (+0.015 to +0.028) | -0.018 (-0.022 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.011 to -0.006) | -0.004 (-0.007 to -0.001) | +0.002 (+0.000 to +0.003) |
| GBM minus Google | +0.082 (+0.075 to +0.089) | +0.025 (+0.019 to +0.032) | -0.020 (-0.023 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.081 (-0.087 to -0.075) | -0.025 (-0.031 to -0.020) | +0.019 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.2% to 16.6%) | 28.2% (27.4% to 29.1%) | 46.5% (45.6% to 47.4%) |
| GBM | 16.5% (15.8% to 17.2%) | 28.8% (28.0% to 29.6%) | 47.5% (46.5% to 48.3%) |
| Google | 14.3% (13.6% to 15.0%) | 26.0% (25.1% to 26.9%) | 43.8% (42.8% to 44.7%) |
| GBM + Google | 16.7% (16.0% to 17.3%) | 28.9% (28.0% to 29.7%) | 47.5% (46.6% to 48.4%) |
| GBM, same formula without Google | 16.5% (15.8% to 17.2%) | 28.8% (28.0% to 29.6%) | 47.5% (46.5% to 48.3%) |
| GBM, tables only | 16.2% (15.6% to 16.9%) | 28.5% (27.7% to 29.3%) | 46.9% (46.0% to 47.8%) |
| GBM told the facts by hand | 16.8% (16.2% to 17.5%) | 29.0% (28.2% to 29.9%) | 47.7% (46.7% to 48.5%) |
| Google, tables only | 14.9% (14.3% to 15.6%) | 26.5% (25.6% to 27.3%) | 44.5% (43.5% to 45.4%) |
| Average of GBM and Google | 16.0% (15.3% to 16.7%) | 27.7% (27.0% to 28.6%) | 46.2% (45.3% to 47.1%) |
| The product's past return rate | 13.1% (12.4% to 13.7%) | 24.3% (23.5% to 25.2%) | 42.8% (41.8% to 43.7%) |
| True odds (the ceiling) | 25.1% (24.6% to 25.6%) | 39.1% (38.5% to 39.8%) | 56.7% (56.0% to 57.3%) |

## Twin orders: 2,016, of 2,016 customers

25.5% (23.7% to 27.4%) came back. Saying that of every order would give a log loss of 0.568 (0.548 to 0.588).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.544 (0.516 to 0.571) | 0.647 (0.621 to 0.672) | 0.574 (0.542 to 0.606) | 8.6 (8.2 to 9.1) | -8.5 (-9.0 to -8.1) |
| GBM | 0.675 (0.654 to 0.696) | 0.686 (0.660 to 0.712) | 0.542 (0.514 to 0.572) | 6.8 (6.4 to 7.3) | -6.8 (-7.3 to -6.4) |
| Google | 0.663 (0.640 to 0.684) | 0.670 (0.645 to 0.697) | 0.604 (0.578 to 0.630) | 8.6 (8.0 to 9.6) | +8.6 (+7.6 to +9.5) |
| GBM + Google | 0.714 (0.694 to 0.733) | 0.697 (0.671 to 0.722) | 0.534 (0.507 to 0.562) | 6.3 (5.9 to 6.8) | -6.3 (-6.8 to -5.9) |
| GBM, same formula without Google | 0.675 (0.654 to 0.696) | 0.686 (0.660 to 0.712) | 0.544 (0.516 to 0.574) | 7.2 (6.8 to 7.7) | -7.2 (-7.7 to -6.8) |
| GBM, tables only | 0.550 (0.522 to 0.576) | 0.643 (0.618 to 0.668) | 0.577 (0.545 to 0.609) | 8.8 (8.5 to 9.4) | -8.8 (-9.3 to -8.4) |
| GBM told the facts by hand | 0.799 (0.783 to 0.815) | 0.727 (0.702 to 0.752) | 0.505 (0.481 to 0.529) | 1.7 (1.3 to 2.2) | -1.6 (-2.1 to -1.2) |
| Google, tables only | 0.530 (0.502 to 0.559) | 0.637 (0.611 to 0.663) | 0.577 (0.546 to 0.608) | 7.4 (6.9 to 8.0) | -6.8 (-7.4 to -6.3) |
| Average of GBM and Google | 0.715 (0.695 to 0.734) | 0.690 (0.664 to 0.716) | 0.526 (0.504 to 0.549) | 2.8 (2.3 to 3.4) | +0.9 (+0.2 to +1.5) |
| The product's past return rate | 0.496 (0.467 to 0.523) | 0.628 (0.603 to 0.653) | 0.583 (0.551 to 0.615) | 9.0 (8.5 to 9.5) | -9.0 (-9.5 to -8.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.785 (0.762 to 0.807) | 0.466 (0.441 to 0.491) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.132 (-0.145 to -0.118) | -0.040 (-0.051 to -0.028) | +0.032 (+0.026 to +0.039) |
| Regression minus Google | -0.119 (-0.149 to -0.092) | -0.024 (-0.050 to +0.003) | -0.029 (-0.059 to +0.001) |
| Regression minus GBM + Google | -0.170 (-0.186 to -0.155) | -0.050 (-0.064 to -0.036) | +0.041 (+0.033 to +0.049) |
| GBM minus Google | +0.013 (-0.013 to +0.039) | +0.016 (-0.009 to +0.040) | -0.061 (-0.089 to -0.033) |
| GBM minus GBM + Google | -0.038 (-0.044 to -0.033) | -0.011 (-0.016 to -0.006) | +0.008 (+0.006 to +0.011) |
| Google minus GBM + Google | -0.051 (-0.074 to -0.029) | -0.027 (-0.046 to -0.006) | +0.070 (+0.043 to +0.095) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.6% (8.0% to 9.8%) | 17.7% (16.5% to 18.7%) | 31.6% (30.2% to 33.0%) |
| GBM | 10.2% (9.4% to 10.9%) | 19.8% (18.7% to 20.9%) | 36.1% (34.7% to 37.3%) |
| Google | 8.2% (7.5% to 8.9%) | 17.1% (16.1% to 18.0%) | 32.1% (30.9% to 33.4%) |
| GBM + Google | 10.6% (10.0% to 11.5%) | 20.1% (19.1% to 21.1%) | 36.9% (35.6% to 38.1%) |
| GBM, same formula without Google | 10.2% (9.4% to 10.9%) | 19.8% (18.7% to 20.9%) | 36.1% (34.7% to 37.3%) |
| GBM, tables only | 8.7% (7.9% to 9.5%) | 17.3% (16.2% to 18.5%) | 32.1% (30.8% to 33.5%) |
| GBM told the facts by hand | 11.9% (11.3% to 12.5%) | 22.8% (21.8% to 23.6%) | 39.9% (38.7% to 41.0%) |
| Google, tables only | 8.5% (7.8% to 9.4%) | 17.0% (16.0% to 18.3%) | 32.0% (30.7% to 33.4%) |
| Average of GBM and Google | 11.1% (10.4% to 11.7%) | 19.7% (18.8% to 20.8%) | 34.4% (33.1% to 35.5%) |
| The product's past return rate | 8.7% (8.2% to 9.2%) | 16.6% (15.9% to 17.4%) | 30.2% (29.2% to 31.4%) |
| True odds (the ceiling) | 14.7% (14.3% to 15.1%) | 26.8% (26.1% to 27.4%) | 46.3% (45.4% to 47.1%) |

## Twins: 1,008 pairs, 795 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 795 | All pairs, 1,008 | The other customer told something that is no problem with this product, 512 | The other customer told only of something that is over, and said so, 140 | The other customer told only of somebody else's problem, 143 | The other customer told nothing on the subject, 213 |
|---|---|---|---|---|---|---|
| Regression | 53.6% (50.1% to 57.2%) | 51.0% (47.9% to 54.2%) | 52.1% (47.8% to 56.4%) | 54.3% (45.7% to 62.9%) | 58.0% (49.6% to 66.4%) | 41.3% (34.7% to 48.0%) |
| GBM | 78.6% (75.6% to 81.5%) | 74.8% (72.0% to 77.5%) | 76.4% (72.5% to 80.1%) | 82.9% (75.8% to 88.6%) | 82.5% (75.5% to 88.1%) | 60.6% (53.9% to 67.1%) |
| Google | 86.2% (83.5% to 88.5%) | 85.9% (83.6% to 88.0%) | 84.2% (80.8% to 87.3%) | 92.1% (86.5% to 96.4%) | 87.4% (81.0% to 93.0%) | 85.0% (79.6% to 89.7%) |
| GBM + Google | 85.8% (83.2% to 88.2%) | 83.3% (80.8% to 85.6%) | 84.4% (81.0% to 87.5%) | 87.9% (81.4% to 92.9%) | 88.8% (82.6% to 93.0%) | 74.2% (67.9% to 79.8%) |
| GBM, same formula without Google | 78.6% (75.6% to 81.5%) | 74.8% (72.0% to 77.5%) | 76.4% (72.5% to 80.1%) | 82.9% (75.8% to 88.6%) | 82.5% (75.5% to 88.1%) | 60.6% (53.9% to 67.1%) |
| GBM, tables only | 53.8% (50.2% to 57.4%) | 50.5% (47.4% to 53.8%) | 50.6% (46.3% to 54.9%) | 59.3% (51.0% to 67.9%) | 60.1% (51.7% to 68.5%) | 38.0% (31.5% to 44.7%) |
| GBM told the facts by hand | 93.8% (91.9% to 95.5%) | 93.8% (92.2% to 95.2%) | 96.9% (95.0% to 98.4%) | 78.6% (71.1% to 85.0%) | 97.9% (94.0% to 100.0%) | 93.9% (89.8% to 96.7%) |
| Google, tables only | 54.3% (50.9% to 57.9%) | 52.2% (49.1% to 55.4%) | 50.8% (46.5% to 55.1%) | 62.9% (54.3% to 70.7%) | 58.7% (50.3% to 67.1%) | 44.1% (37.6% to 50.8%) |
| Average of GBM and Google | 88.0% (85.6% to 90.3%) | 87.1% (84.9% to 89.2%) | 86.1% (82.8% to 89.1%) | 92.9% (87.4% to 97.1%) | 90.2% (84.2% to 94.4%) | 83.6% (77.9% to 88.3%) |
| The product's past return rate | 50.0% (46.5% to 53.5%) | 50.0% (46.9% to 53.1%) | 50.0% (45.7% to 54.3%) | 50.0% (41.8% to 58.2%) | 50.0% (41.9% to 58.1%) | 50.0% (43.4% to 56.6%) |
| True odds (the ceiling) | 98.1% (96.9% to 99.0%) | 98.2% (97.2% to 99.0%) | 98.4% (97.0% to 99.4%) | 99.3% (96.1% to 100.0%) | 95.8% (91.1% to 98.6%) | 98.6% (95.9% to 100.0%) |
| Google, no photos | 82.6% (79.8% to 85.3%) | 81.8% (79.2% to 84.1%) | 80.1% (76.4% to 83.6%) | 90.7% (84.8% to 95.0%) | 83.9% (77.0% to 89.5%) | 78.4% (72.4% to 84.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.7% to 53.6%) | 50.1% (47.1% to 53.2%) |
| More returns refused | 49.9% (46.5% to 53.4%) | 50.0% (46.9% to 53.1%) |
| More text by the customer | 50.1% (46.7% to 53.6%) | 50.0% (47.0% to 53.3%) |
| More conversations | 49.9% (46.4% to 53.3%) | 49.8% (46.7% to 52.9%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 224 | 0.69 (0.59 to 0.77) | 0.72 (0.63 to 0.79) | 0.35 (0.21 to 0.47) | 0.73 (0.64 to 0.80) |
| Runs into something told in words only | 187 | 0.69 (0.58 to 0.78) | 0.70 (0.59 to 0.79) | 0.30 (0.14 to 0.44) | 0.71 (0.60 to 0.79) |
| Runs into something told by photo only (few) | 6 | 0.49 | 0.49 | -0.09 | 0.49 |
| Runs into something told in words and by photo (few) | 31 | 0.69 (0.40 to 0.87) | 0.76 (0.53 to 0.90) | 0.59 (0.28 to 0.77) | 0.78 (0.58 to 0.90) |
| Runs into something never told | 303 | 0.75 (0.69 to 0.80) | 0.76 (0.69 to 0.81) | 0.69 (0.61 to 0.75) | 0.76 (0.69 to 0.81) |
| Runs into nothing | 11,050 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 966 | 0.85 (0.82 to 0.87) | 0.85 (0.82 to 0.87) | 0.73 (0.69 to 0.76) | 0.85 (0.82 to 0.87) |
| Last contact by email | 4,114 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| Last contact by chat | 2,862 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by phone | 4,601 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| 1 conversation | 1,971 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 3,143 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,312 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 3,151 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 2,343 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.84 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 51 | 0.65 (0.41 to 0.80) | 0.75 (0.54 to 0.87) | 0.58 (0.33 to 0.75) | 0.74 (0.53 to 0.87) |
| Never denied a return | 9,234 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,380 | 0.84 (0.82 to 0.86) | 0.85 (0.84 to 0.87) | 0.78 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 23 | 0.73 (0.30 to 0.92) | 0.82 (0.49 to 0.95) | 0.84 (0.56 to 0.96) | 0.83 (0.52 to 0.96) |
| No approved return left unsent | 9,197 | 0.83 (0.82 to 0.84) | 0.83 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 1,481 | 0.76 (0.73 to 0.79) | 0.77 (0.74 to 0.79) | 0.71 (0.68 to 0.74) | 0.77 (0.74 to 0.79) |
| Customer for a year or more | 10,096 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 705 | 0.69 (0.64 to 0.73) | 0.72 (0.68 to 0.76) | 0.60 (0.55 to 0.65) | 0.72 (0.67 to 0.76) |
| On sale for 3 months or more | 10,872 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 7,110 | 0.82 (0.81 to 0.83) | 0.83 (0.81 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.81 to 0.84) |
| At least one photo | 4,467 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 937 | 75.0% (72.1% to 78.0%) | 765 | 87.6% (85.1% to 89.9%) | 81.8% (78.9% to 84.6%) |
| told by photo only | 211 | 45.0% (38.5% to 51.8%) | 206 | 78.2% (72.0% to 83.5%) | 47.6% (40.3% to 54.4%) |
| told in words and by photo | 67 | 80.6% (69.6% to 89.4%) | 37 | 94.6% (82.3% to 100.0%) | 81.1% (65.8% to 91.9%) |
| never told | 295 | 1.7% (0.3% to 3.9%) | 0 | - | - |
| told less than 3 months ago | 79 | 67.1% (56.0% to 77.2%) | 43 | 95.3% (84.5% to 100.0%) | 76.7% (62.3% to 88.4%) |
| told 3 to 12 months ago | 278 | 71.6% (65.4% to 77.3%) | 228 | 88.6% (83.8% to 92.5%) | 72.4% (66.2% to 78.1%) |
| told 1 to 2 years ago | 263 | 70.7% (64.9% to 75.9%) | 224 | 85.3% (80.0% to 89.7%) | 79.5% (73.7% to 84.4%) |
| told more than 2 years ago | 595 | 69.6% (65.7% to 73.3%) | 513 | 84.2% (80.8% to 87.1%) | 73.7% (69.4% to 77.6%) |
| told by email | 481 | 67.6% (63.2% to 71.8%) | 411 | 84.9% (81.0% to 88.1%) | 71.3% (66.7% to 75.4%) |
| told by chat | 335 | 65.7% (60.3% to 70.7%) | 270 | 85.2% (80.5% to 89.3%) | 71.1% (65.4% to 76.3%) |
| told by phone | 399 | 76.9% (72.4% to 80.9%) | 327 | 87.8% (83.8% to 91.1%) | 82.3% (77.7% to 86.2%) |
| told no fact while being denied a return | 1,152 | 69.8% (67.0% to 72.4%) | 955 | 86.2% (83.8% to 88.3%) | 74.7% (71.8% to 77.4%) |
| told a fact while being denied a return | 63 | 76.2% (64.3% to 85.9%) | 53 | 81.1% (68.6% to 90.6%) | 77.4% (64.5% to 88.7%) |
| told no fact about a return approved but never sent | 1,193 | 70.2% (67.3% to 72.8%) | 992 | 86.4% (84.1% to 88.4%) | 74.7% (71.9% to 77.3%) |
| told a fact about a return approved but never sent (few) | 22 | 63.6% (42.4% to 82.6%) | 16 | 56.2% (31.2% to 81.2%) | 81.2% (57.0% to 100.0%) |
| 1 conversation | 197 | 75.6% (69.1% to 81.7%) | 177 | 88.7% (83.2% to 93.2%) | 80.2% (73.7% to 85.9%) |
| 2 or 3 conversations | 383 | 72.3% (67.6% to 76.6%) | 347 | 84.4% (80.2% to 87.9%) | 73.8% (68.9% to 78.1%) |
| 4 to 7 conversations | 385 | 68.8% (64.0% to 73.5%) | 316 | 86.7% (82.5% to 90.2%) | 76.9% (72.0% to 81.3%) |
| 8 or more conversations | 250 | 64.4% (57.8% to 70.9%) | 168 | 84.5% (78.3% to 89.9%) | 67.3% (59.9% to 74.4%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 92 | 7.6% (3.2% to 14.9%) | 49 | 65.3% (51.0% to 77.5%) | 85.7% (73.3% to 95.9%) | 195 | 1.0% (0.0% to 5.6%) |
| petite | 76 | 63.2% (51.9% to 73.3%) | 55 | 85.5% (73.8% to 94.5%) | 65.5% (52.2% to 78.2%) | 101 | 8.9% (3.9% to 16.2%) |
| tall | 75 | 62.7% (50.7% to 74.1%) | 47 | 80.8% (67.5% to 91.5%) | 74.5% (60.5% to 87.2%) | 65 | 3.1% (0.0% to 10.6%) |
| iphone_home | 62 | 79.0% (67.4% to 88.7%) | 54 | 87.0% (75.6% to 94.5%) | 96.3% (87.5% to 100.0%) | 101 | 1.0% (0.0% to 5.4%) |
| hates_synthetics | 57 | 75.4% (62.9% to 86.2%) | 47 | 91.5% (80.1% to 97.9%) | 87.2% (74.8% to 95.7%) | 136 | 3.7% (0.8% to 8.3%) |
| hates_assembly | 56 | 55.4% (42.4% to 67.9%) | 54 | 75.9% (63.0% to 87.0%) | 68.5% (55.3% to 79.6%) | 23 | 0.0% (0.0% to 14.3%) |
| android_home | 55 | 83.6% (71.7% to 92.7%) | 49 | 93.9% (83.5% to 100.0%) | 98.0% (89.3% to 100.0%) | 67 | 0.0% (0.0% to 5.7%) |
| wool_itch | 48 | 93.8% (83.2% to 100.0%) | 34 | 94.1% (80.9% to 100.0%) | 55.9% (38.2% to 73.5%) | 101 | 2.0% (0.0% to 7.0%) |
| no_apps | 46 | 93.5% (82.5% to 100.0%) | 46 | 97.8% (88.7% to 100.0%) | 97.8% (88.7% to 100.0%) | 33 | 3.0% (0.0% to 15.3%) |
| wide_feet | 46 | 100.0% (92.0% to 100.0%) | 35 | 91.4% (77.6% to 100.0%) | 60.0% (42.9% to 77.1%) | 53 | 9.4% (1.9% to 20.4%) |
| tiny_counter | 42 | 59.5% (44.5% to 73.8%) | 40 | 75.0% (59.8% to 87.5%) | 65.0% (49.5% to 80.0%) | 47 | 2.1% (0.0% to 11.1%) |
| partner_vetoes | 38 | 23.7% (10.8% to 39.5%) | 27 | 92.6% (76.6% to 100.0%) | 81.5% (63.3% to 92.7%) | 77 | 0.0% (0.0% to 5.5%) |
| vegan | 35 | 94.3% (81.4% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 61 | 6.6% (1.6% to 15.7%) |
| between_sizes | 33 | 63.6% (45.5% to 78.8%) | 29 | 72.4% (54.3% to 86.2%) | 75.9% (57.9% to 89.7%) | 97 | 11.3% (5.1% to 19.8%) |
| helps_parent | 32 | 9.4% (0.0% to 24.2%) | 30 | 60.0% (42.3% to 76.7%) | 53.3% (36.1% to 70.0%) | 58 | 1.7% (0.0% to 9.2%) |
| no_drilling | 32 | 100.0% (89.3% to 100.0%) | 30 | 96.7% (83.3% to 100.0%) | 76.7% (59.1% to 90.0%) | 35 | 0.0% (0.0% to 9.9%) |
| induction_hob | 31 | 100.0% (89.0% to 100.0%) | 30 | 100.0% (88.6% to 100.0%) | 66.7% (48.8% to 83.3%) | 40 | 0.0% (0.0% to 9.0%) |
| sleeps_hot (few) | 29 | 96.5% (82.8% to 100.0%) | 27 | 96.3% (81.7% to 100.0%) | 77.8% (59.2% to 92.6%) | 19 | 10.5% (0.0% to 31.4%) |
| low_sugar (few) | 28 | 89.3% (72.8% to 100.0%) | 22 | 100.0% (85.1% to 100.0%) | 68.2% (47.3% to 86.4%) | 30 | 0.0% (0.0% to 12.9%) |
| small_hands (few) | 28 | 75.0% (56.6% to 89.3%) | 27 | 85.2% (67.5% to 96.3%) | 59.3% (40.7% to 77.8%) | 12 | 0.0% (0.0% to 24.2%) |
| fragrance_sensitive (few) | 26 | 96.2% (81.1% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 66.7% (42.9% to 85.7%) | 25 | 0.0% (0.0% to 14.9%) |
| big_dog (few) | 21 | 90.5% (71.1% to 100.0%) | 19 | 79.0% (56.7% to 94.7%) | 63.2% (41.0% to 84.2%) | 22 | 0.0% (0.0% to 16.8%) |
| no_outdoor_space (few) | 21 | 100.0% (84.5% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 88.2% (65.7% to 100.0%) | 27 | 0.0% (0.0% to 12.5%) |
| no_plastic_food (few) | 21 | 100.0% (84.5% to 100.0%) | 20 | 90.0% (69.9% to 100.0%) | 90.0% (69.9% to 100.0%) | 18 | 0.0% (0.0% to 17.6%) |
| back_injury (few) | 18 | 88.9% (67.2% to 100.0%) | 17 | 82.3% (59.0% to 100.0%) | 58.8% (35.3% to 82.3%) | 27 | 7.4% (0.0% to 23.4%) |
| heavy_chewer (few) | 18 | 77.8% (54.8% to 94.4%) | 18 | 88.9% (67.2% to 100.0%) | 66.7% (43.8% to 88.9%) | 23 | 4.3% (0.0% to 21.0%) |
| nickel_allergy (few) | 18 | 94.4% (74.2% to 100.0%) | 16 | 87.5% (64.0% to 100.0%) | 56.2% (31.2% to 81.2%) | 14 | 0.0% (0.0% to 21.5%) |
| low_vision (few) | 16 | 75.0% (50.0% to 93.8%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 22 | 0.0% (0.0% to 15.5%) |
| narrow_feet (few) | 16 | 81.2% (56.2% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (26.7% to 80.0%) | 27 | 3.7% (0.0% to 18.3%) |
| picky_cat (few) | 16 | 50.0% (25.0% to 75.0%) | 15 | 80.0% (54.8% to 100.0%) | 80.0% (54.8% to 100.0%) | 17 | 11.8% (0.0% to 35.2%) |
| small_apartment (few) | 15 | 80.0% (54.8% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 28 | 3.6% (0.0% to 17.7%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| one_event (few) | 14 | 14.3% (0.0% to 39.9%) | 14 | 78.6% (52.4% to 100.0%) | 42.9% (21.4% to 71.4%) | 30 | 0.0% (0.0% to 12.9%) |
| old_wiring (few) | 13 | 38.5% (15.4% to 64.5%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 19 | 21.1% (5.3% to 43.3%) |
| noise_sensitive (few) | 10 | 80.0% (49.0% to 100.0%) | 9 | 88.9% | 66.7% | 17 | 0.0% (0.0% to 19.4%) |
| weak_wifi (few) | 10 | 80.0% (49.0% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 80.0% (49.0% to 100.0%) | 12 | 8.3% |
| mouthing_toddler (few) | 8 | 50.0% | 8 | 62.5% | 75.0% | 18 | 0.0% (0.0% to 20.4%) |
| big_head (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 4 | 0.0% |
| no_caffeine (few) | 6 | 83.3% | 5 | 60.0% | 80.0% | 7 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 9 | 33.3% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 11 | 0.0% (0.0% to 25.9%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 4 | 25.0% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 11 | 9.1% (0.0% to 37.7%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 10 | 0.0% (0.0% to 27.8%) |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 10,995 | 207 | 0.940 (0.921 to 0.956) | 58.9% (51.5% to 65.9%) | 1.1% (0.9% to 1.3%) |
| twins | 2,016 | 1,008 | 0.931 (0.920 to 0.942) | 72.4% (69.6% to 75.2%) | 2.8% (1.8% to 4.0%) |

### What the photos add

Everyday orders with a photo in view, 4,467: ranking score 0.764 (0.749 to 0.779) with photos, 0.775 (0.760 to 0.789) without, difference -0.011 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 765 | 87.6% (85.1% to 89.9%) | 87.5% (84.9% to 89.8%) | +0.1 (-0.6 to +0.9) |
| told by photo only | 206 | 78.2% (72.0% to 83.5%) | 58.2% (51.0% to 65.0%) | +19.9 (+13.8 to +26.2) |
| told in words and by photo | 37 | 94.6% (82.3% to 100.0%) | 94.6% (82.3% to 100.0%) | +0.0 (-11.0 to +11.0) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 283 | 213 | +0.02 (-0.07 to +0.10) | -0.01 (-0.08 to +0.07) | -0.05 (-0.13 to +0.02) |
| twins, over or somebody else's, against all others | 283 | 725 | -0.07 (-0.14 to +0.01) | -0.07 (-0.14 to -0.01) | -0.11 (-0.18 to -0.05) |
| twins, over | 140 | 213 | -0.02 (-0.12 to +0.09) | +0.02 (-0.07 to +0.10) | -0.06 (-0.14 to +0.02) |
| twins, somebody else's | 143 | 213 | +0.05 (-0.06 to +0.16) | -0.04 (-0.13 to +0.06) | -0.05 (-0.14 to +0.05) |
| twins, no problem with this product | 512 | 213 | +0.11 (+0.02 to +0.20) | +0.09 (+0.01 to +0.17) | +0.08 (-0.00 to +0.16) |
| everyday, any | 898 | 9595 | +0.08 (+0.03 to +0.13) | +0.03 (-0.01 to +0.06) | +0.03 (-0.01 to +0.07) |
| everyday, over | 38 | 9595 | +0.11 (-0.09 to +0.31) | +0.18 (+0.03 to +0.33) | +0.14 (+0.02 to +0.27) |
| everyday, no problem with this product | 864 | 9595 | +0.08 (+0.03 to +0.14) | +0.02 (-0.01 to +0.07) | +0.03 (-0.01 to +0.07) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 13,593 | 0 | 0 | 94,587,421 | 5,302 | 41,527 | 0.63 |
| test | tables | 13,598 | 0 | 0 | 56,636,707 | 3,309 | 25,240 | 0.48 |
| test | no_photos | 5,261 | 0 | 0 | 47,986,456 | 7,840 | 39,887 | 0.58 |
| past | messy | 6,989 | 0 | 0 | 29,729,595 | 3,200 | 29,529 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KGQBVNCNXGW | Women's Button-Front Knit Top, 3/4 Sleeve | 14% | 21% | 46% | 24% | 49% | no |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 30% | 71% | yes |
| Twins: told something that is no problem with this product | KHN3H8VNR2B | Women's Chunky Open-Front Cardigan | 13% | 13% | 19% | 13% | 11% | no |
| Twins: told only old news or somebody else's problem | K6QR59BDR3J | Suction-Free Bath Grab Bars, 2-Pack | 8% | 6% | 15% | 7% | 4% | no |
| Twins: told nothing on the subject | KWCE5DM6BXS | Bluetooth Item Trackers for Android, 4-Pack | 13% | 11% | 15% | 11% | 6% | no |
| Everyday: runs into something told in words | K93GKA725SR | Women's Cotton Leggings, 2-Pack | 43% | 47% | 42% | 44% | 71% | no |
| Everyday: runs into something a photo showed | KSH3J3NEF6Y | Women's V-Neck Pullover Sweater | 33% | 39% | 43% | 37% | 69% | no |
| Everyday: runs into something never told | KBMWNH9RYFM | Petite Wrap Dress, 3/4 Sleeve | 21% | 20% | 25% | 21% | 28% | no |
| Everyday: a false lead | KH4ABM2NGHH | Inflatable Paddle Board Package, 10 ft 6 in | 11% | 10% | 13% | 10% | 9% | no |
| Everyday: runs into nothing and came back | KA6TK4H8958 | Women's Mohair-Blend Cardigan | 23% | 22% | 20% | 22% | 19% | yes |
| Everyday: runs into nothing and was kept | KAPCBK7A5YF | Broom and Dustpan Set | 9% | 7% | 11% | 7% | 3% | no |
| All test orders: the customer told a fact while being denied a return | KART745TNSY | Petite Wrap Dress, 3/4 Sleeve | 27% | 28% | 28% | 26% | 10% | no |
