# Report: live-test

> **PROVISIONAL: 13,634 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 7,007 of 9,410 past orders.**

Made 2027-01-01 17:43 UTC from 13,634 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.088 to -0.075), n = 11,609 of 4,067 customers<br>What M1 can show is limited: 224 of these orders (1.9% (1.7% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.011 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.088 to -0.075), n = 11,609 of 4,067 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 11,609 of 4,067 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.003 to +0.002). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.028 to -0.020), n = 11,609 of 4,067 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.1% (83.5% to 88.6%), n = 798<br>Google minus GBM, hard twins: right twins +7.5 (+4.4 to +10.7) points, n = 798<br>Hard pairs whose other customer told of something harmless here, 512: Google 84.2% (80.8% to 87.3%), GBM 76.4% (72.5% to 80.1%).<br>Hard pairs whose other customer told of something over, and said so, 141: Google 91.5% (85.7% to 95.7%), GBM 82.3% (75.1% to 88.6%).<br>Of these, an agent answered that it does not stand in the way, 74: Google 89.2% (80.1% to 96.0%), GBM 74.3% (63.3% to 83.8%).<br>Of these, an agent did not answer that it does not stand in the way, 67: Google 94.0% (85.6% to 98.5%), GBM 91.0% (81.8% to 97.0%).<br>Hard pairs whose other customer told of somebody else's problem, 145: Google 87.6% (81.2% to 92.4%), GBM 82.8% (75.8% to 89.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (3.0 to 3.6) points, n = 11,609 of 4,067 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+3.0 to +3.6) points, n = 11,609 of 4,067 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 79.1% (71.5% to 85.8%), n = 134<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.2% (52.7% to 69.4%), n = 134<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.9 (+10.7 to +25.4) points, n = 134<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 134 pairs: 79.1% (71.5% to 85.8%) with photos, 61.2% (52.7% to 69.4%) without. The photos move Google from the wrong customer to the right one in 26 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 93 pairs remain without the 41 in which a customer's words describe another view than the picture: 79.6% (70.3% to 88.2%) with photos, 59.1% (49.0% to 68.8%) without. The photos move Google from the wrong customer to the right one in 20 pairs and from the right one to the wrong one in 1.<br>All 147 hard pairs told by photo only: 79.6% (72.4% to 85.7%) with photos, 61.2% (53.1% to 68.7%) without. The photos move Google from the wrong customer to the right one in 29 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.4% (46.4% to 62.3%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.019 (-0.072 to 0.111), n = 214 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 11,609 of 4,067 customers<br>The gain is too small to matter. |

## Everyday orders: 11,609, of 4,067 customers

Orders of one customer are alike, so they tell as much as 6,556 independent orders would about the true odds, and as 10,139 about what came back.

13.9% (13.2% to 14.6%) came back. Saying that of every order would give a log loss of 0.402 (0.390 to 0.415).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.822 to 0.838) | 0.745 (0.732 to 0.758) | 0.355 (0.343 to 0.366) | 0.3 (0.2 to 0.6) | +0.3 (+0.1 to +0.6) |
| GBM | 0.839 (0.831 to 0.846) | 0.749 (0.736 to 0.762) | 0.353 (0.341 to 0.364) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google | 0.757 (0.747 to 0.767) | 0.724 (0.710 to 0.737) | 0.373 (0.361 to 0.384) | 3.3 (3.0 to 3.6) | +3.3 (+3.0 to +3.6) |
| GBM + Google | 0.838 (0.831 to 0.846) | 0.749 (0.736 to 0.762) | 0.353 (0.341 to 0.365) | 0.5 (0.4 to 0.7) | -0.1 (-0.4 to +0.1) |
| GBM, same formula without Google | 0.839 (0.831 to 0.846) | 0.749 (0.736 to 0.762) | 0.353 (0.341 to 0.364) | 0.4 (0.3 to 0.7) | -0.1 (-0.3 to +0.1) |
| GBM, tables only | 0.839 (0.832 to 0.847) | 0.747 (0.734 to 0.760) | 0.354 (0.342 to 0.365) | 0.4 (0.3 to 0.7) | +0.3 (+0.1 to +0.5) |
| GBM told the facts by hand | 0.840 (0.833 to 0.848) | 0.752 (0.739 to 0.765) | 0.351 (0.340 to 0.363) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google, tables only | 0.781 (0.772 to 0.791) | 0.727 (0.714 to 0.740) | 0.364 (0.352 to 0.375) | 1.1 (0.9 to 1.4) | +1.1 (+0.8 to +1.4) |
| Average of GBM and Google | 0.814 (0.806 to 0.823) | 0.741 (0.728 to 0.754) | 0.358 (0.346 to 0.369) | 1.8 (1.5 to 2.0) | +1.8 (+1.5 to +2.0) |
| The product's past return rate | 0.767 (0.757 to 0.778) | 0.720 (0.707 to 0.734) | 0.365 (0.353 to 0.377) | 0.3 (0.2 to 0.6) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.797 to 0.821) | 0.313 (0.302 to 0.325) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.011 to -0.006) | -0.004 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.072 (+0.066 to +0.079) | +0.021 (+0.015 to +0.028) | -0.018 (-0.022 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.011 to -0.006) | -0.004 (-0.007 to -0.001) | +0.002 (+0.000 to +0.003) |
| GBM minus Google | +0.082 (+0.075 to +0.088) | +0.025 (+0.019 to +0.032) | -0.020 (-0.023 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.081 (-0.087 to -0.075) | -0.025 (-0.031 to -0.019) | +0.020 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.3% to 16.6%) | 28.2% (27.4% to 29.1%) | 46.5% (45.6% to 47.4%) |
| GBM | 16.5% (15.8% to 17.2%) | 28.8% (28.0% to 29.6%) | 47.5% (46.5% to 48.4%) |
| Google | 14.3% (13.6% to 15.0%) | 26.0% (25.1% to 26.9%) | 43.8% (42.8% to 44.7%) |
| GBM + Google | 16.7% (16.0% to 17.4%) | 28.9% (28.0% to 29.7%) | 47.5% (46.6% to 48.4%) |
| GBM, same formula without Google | 16.5% (15.8% to 17.2%) | 28.8% (28.0% to 29.6%) | 47.5% (46.5% to 48.4%) |
| GBM, tables only | 16.3% (15.6% to 16.9%) | 28.5% (27.7% to 29.3%) | 46.9% (46.0% to 47.8%) |
| GBM told the facts by hand | 16.8% (16.2% to 17.5%) | 29.0% (28.2% to 29.9%) | 47.7% (46.7% to 48.5%) |
| Google, tables only | 14.9% (14.3% to 15.6%) | 26.5% (25.6% to 27.3%) | 44.5% (43.5% to 45.5%) |
| Average of GBM and Google | 16.0% (15.3% to 16.7%) | 27.7% (27.0% to 28.7%) | 46.2% (45.3% to 47.1%) |
| The product's past return rate | 13.1% (12.5% to 13.7%) | 24.3% (23.5% to 25.2%) | 42.8% (41.8% to 43.8%) |
| True odds (the ceiling) | 25.1% (24.6% to 25.6%) | 39.1% (38.5% to 39.8%) | 56.7% (56.0% to 57.3%) |

## Twin orders: 2,025, of 2,025 customers

25.5% (23.8% to 27.3%) came back. Saying that of every order would give a log loss of 0.568 (0.549 to 0.587).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.543 (0.517 to 0.569) | 0.646 (0.620 to 0.671) | 0.575 (0.544 to 0.607) | 8.6 (8.2 to 9.2) | -8.6 (-9.1 to -8.1) |
| GBM | 0.675 (0.653 to 0.696) | 0.687 (0.660 to 0.712) | 0.543 (0.516 to 0.573) | 6.9 (6.4 to 7.3) | -6.9 (-7.3 to -6.4) |
| Google | 0.663 (0.639 to 0.685) | 0.672 (0.646 to 0.696) | 0.602 (0.577 to 0.628) | 8.7 (8.1 to 9.6) | +8.5 (+7.6 to +9.5) |
| GBM + Google | 0.712 (0.692 to 0.731) | 0.697 (0.671 to 0.722) | 0.534 (0.509 to 0.563) | 6.4 (5.9 to 6.9) | -6.4 (-6.9 to -5.9) |
| GBM, same formula without Google | 0.675 (0.653 to 0.696) | 0.687 (0.660 to 0.712) | 0.545 (0.517 to 0.575) | 7.3 (6.8 to 7.8) | -7.3 (-7.8 to -6.8) |
| GBM, tables only | 0.549 (0.521 to 0.575) | 0.643 (0.617 to 0.668) | 0.578 (0.547 to 0.610) | 8.9 (8.5 to 9.4) | -8.9 (-9.4 to -8.4) |
| GBM told the facts by hand | 0.798 (0.782 to 0.814) | 0.728 (0.703 to 0.752) | 0.505 (0.482 to 0.529) | 1.7 (1.3 to 2.2) | -1.7 (-2.2 to -1.2) |
| Google, tables only | 0.529 (0.500 to 0.556) | 0.637 (0.611 to 0.662) | 0.577 (0.547 to 0.609) | 7.5 (7.0 to 8.1) | -6.9 (-7.4 to -6.4) |
| Average of GBM and Google | 0.715 (0.695 to 0.735) | 0.692 (0.666 to 0.716) | 0.525 (0.504 to 0.548) | 2.7 (2.2 to 3.4) | +0.8 (+0.2 to +1.5) |
| The product's past return rate | 0.495 (0.468 to 0.522) | 0.628 (0.601 to 0.653) | 0.584 (0.552 to 0.616) | 9.0 (8.5 to 9.5) | -9.0 (-9.5 to -8.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.785 (0.762 to 0.807) | 0.466 (0.442 to 0.491) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.132 (-0.145 to -0.119) | -0.040 (-0.053 to -0.029) | +0.032 (+0.026 to +0.039) |
| Regression minus Google | -0.120 (-0.148 to -0.090) | -0.026 (-0.053 to +0.001) | -0.027 (-0.059 to +0.004) |
| Regression minus GBM + Google | -0.169 (-0.184 to -0.155) | -0.051 (-0.065 to -0.037) | +0.041 (+0.033 to +0.048) |
| GBM minus Google | +0.012 (-0.013 to +0.038) | +0.014 (-0.009 to +0.038) | -0.060 (-0.088 to -0.032) |
| GBM minus GBM + Google | -0.038 (-0.043 to -0.033) | -0.011 (-0.016 to -0.006) | +0.008 (+0.005 to +0.011) |
| Google minus GBM + Google | -0.050 (-0.073 to -0.028) | -0.025 (-0.045 to -0.005) | +0.068 (+0.042 to +0.094) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.6% (8.0% to 9.7%) | 17.7% (16.5% to 18.7%) | 31.6% (30.3% to 32.9%) |
| GBM | 10.2% (9.3% to 10.9%) | 19.8% (18.7% to 20.8%) | 36.1% (34.7% to 37.3%) |
| Google | 8.3% (7.6% to 9.0%) | 17.1% (16.1% to 18.1%) | 32.2% (30.9% to 33.5%) |
| GBM + Google | 10.6% (9.9% to 11.4%) | 20.1% (19.1% to 21.1%) | 36.8% (35.5% to 38.0%) |
| GBM, same formula without Google | 10.2% (9.3% to 10.9%) | 19.8% (18.7% to 20.8%) | 36.1% (34.7% to 37.3%) |
| GBM, tables only | 8.7% (7.9% to 9.5%) | 17.2% (16.1% to 18.4%) | 32.0% (30.6% to 33.4%) |
| GBM told the facts by hand | 11.9% (11.2% to 12.5%) | 22.8% (21.9% to 23.6%) | 39.8% (38.6% to 40.9%) |
| Google, tables only | 8.5% (7.7% to 9.4%) | 17.0% (15.9% to 18.2%) | 31.9% (30.6% to 33.2%) |
| Average of GBM and Google | 11.1% (10.3% to 11.8%) | 19.7% (18.8% to 20.9%) | 34.4% (33.1% to 35.7%) |
| The product's past return rate | 8.6% (8.1% to 9.2%) | 16.6% (15.9% to 17.4%) | 30.1% (29.1% to 31.3%) |
| True odds (the ceiling) | 14.7% (14.3% to 15.1%) | 26.7% (26.1% to 27.4%) | 46.3% (45.5% to 47.2%) |

## Twins: 1,012 pairs, 798 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 798 | All pairs, 1,012 | The other customer told something that is no problem with this product, 512 | The other customer told only of something that is over, and said so, 141 | The other customer told only of somebody else's problem, 145 | The other customer told nothing on the subject, 214 |
|---|---|---|---|---|---|---|
| Regression | 53.6% (50.1% to 57.1%) | 51.0% (47.9% to 54.1%) | 52.1% (47.8% to 56.4%) | 53.9% (45.4% to 62.4%) | 58.6% (50.5% to 66.3%) | 41.1% (34.6% to 47.8%) |
| GBM | 78.6% (75.6% to 81.3%) | 74.8% (72.0% to 77.4%) | 76.4% (72.5% to 80.1%) | 82.3% (75.1% to 87.9%) | 82.8% (75.8% to 89.0%) | 60.8% (54.1% to 67.3%) |
| Google | 86.1% (83.5% to 88.6%) | 85.9% (83.6% to 87.9%) | 84.2% (80.8% to 87.3%) | 91.5% (85.7% to 95.7%) | 87.6% (81.2% to 92.4%) | 85.0% (79.7% to 89.7%) |
| GBM + Google | 85.7% (83.1% to 88.0%) | 83.2% (80.8% to 85.4%) | 84.4% (81.0% to 87.5%) | 87.2% (80.7% to 92.2%) | 89.0% (82.8% to 93.8%) | 73.8% (67.6% to 79.9%) |
| GBM, same formula without Google | 78.6% (75.6% to 81.3%) | 74.8% (72.0% to 77.4%) | 76.4% (72.5% to 80.1%) | 82.3% (75.1% to 87.9%) | 82.8% (75.8% to 89.0%) | 60.8% (54.1% to 67.3%) |
| GBM, tables only | 53.9% (50.4% to 57.4%) | 50.5% (47.3% to 53.7%) | 50.6% (46.3% to 54.9%) | 58.9% (50.6% to 67.4%) | 60.7% (51.7% to 69.0%) | 37.9% (31.6% to 44.5%) |
| GBM told the facts by hand | 93.7% (91.8% to 95.4%) | 93.8% (92.1% to 95.2%) | 96.9% (95.0% to 98.4%) | 78.0% (70.5% to 84.4%) | 97.9% (94.1% to 100.0%) | 93.9% (89.9% to 97.2%) |
| Google, tables only | 54.4% (50.7% to 57.8%) | 52.2% (49.1% to 55.2%) | 50.8% (46.5% to 55.1%) | 62.4% (53.9% to 70.2%) | 59.3% (51.2% to 67.0%) | 43.9% (37.4% to 50.6%) |
| Average of GBM and Google | 88.0% (85.5% to 90.2%) | 87.1% (84.9% to 89.0%) | 86.1% (82.8% to 89.1%) | 92.2% (86.6% to 96.5%) | 90.3% (84.5% to 95.2%) | 83.6% (78.1% to 88.8%) |
| The product's past return rate | 50.0% (46.5% to 53.5%) | 50.0% (46.9% to 53.1%) | 50.0% (45.7% to 54.3%) | 50.0% (41.9% to 58.1%) | 50.0% (42.0% to 58.0%) | 50.0% (43.4% to 56.6%) |
| True odds (the ceiling) | 98.1% (96.9% to 99.0%) | 98.2% (97.2% to 99.0%) | 98.4% (97.0% to 99.4%) | 99.3% (96.1% to 100.0%) | 95.9% (91.3% to 98.6%) | 98.6% (96.0% to 100.0%) |
| Google, no photos | 82.6% (79.8% to 85.3%) | 81.7% (79.2% to 84.1%) | 80.1% (76.4% to 83.6%) | 90.1% (84.0% to 95.0%) | 84.1% (77.3% to 89.7%) | 78.5% (72.5% to 84.1%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.7% to 53.6%) | 50.1% (47.1% to 53.2%) |
| More returns refused | 49.9% (46.5% to 53.4%) | 50.0% (46.9% to 53.1%) |
| More text by the customer | 50.2% (46.7% to 53.6%) | 50.0% (47.0% to 53.1%) |
| More conversations | 49.9% (46.5% to 53.4%) | 49.9% (46.8% to 52.9%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 224 | 0.69 (0.59 to 0.77) | 0.72 (0.63 to 0.79) | 0.35 (0.21 to 0.47) | 0.73 (0.64 to 0.80) |
| Runs into something told in words only | 187 | 0.69 (0.58 to 0.78) | 0.70 (0.59 to 0.79) | 0.30 (0.14 to 0.44) | 0.71 (0.60 to 0.79) |
| Runs into something told by photo only (few) | 6 | 0.49 | 0.49 | -0.09 | 0.49 |
| Runs into something told in words and by photo (few) | 31 | 0.69 (0.40 to 0.87) | 0.76 (0.53 to 0.90) | 0.59 (0.28 to 0.77) | 0.77 (0.57 to 0.89) |
| Runs into something never told | 304 | 0.76 (0.69 to 0.81) | 0.76 (0.70 to 0.81) | 0.69 (0.61 to 0.76) | 0.76 (0.69 to 0.81) |
| Runs into nothing | 11,081 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 970 | 0.85 (0.82 to 0.87) | 0.85 (0.82 to 0.87) | 0.73 (0.69 to 0.76) | 0.85 (0.82 to 0.87) |
| Last contact by email | 4,119 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| Last contact by chat | 2,872 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by phone | 4,618 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| 1 conversation | 1,974 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 3,146 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,323 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 3,166 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.76 to 0.79) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 2,351 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.84 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 51 | 0.65 (0.41 to 0.80) | 0.75 (0.54 to 0.87) | 0.58 (0.33 to 0.75) | 0.74 (0.53 to 0.87) |
| Never denied a return | 9,258 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,387 | 0.84 (0.82 to 0.86) | 0.85 (0.84 to 0.87) | 0.78 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 23 | 0.73 (0.30 to 0.92) | 0.82 (0.49 to 0.95) | 0.84 (0.56 to 0.96) | 0.83 (0.52 to 0.96) |
| No approved return left unsent | 9,222 | 0.83 (0.82 to 0.84) | 0.83 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 1,486 | 0.76 (0.74 to 0.79) | 0.77 (0.74 to 0.79) | 0.71 (0.68 to 0.74) | 0.77 (0.74 to 0.79) |
| Customer for a year or more | 10,123 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 711 | 0.69 (0.65 to 0.73) | 0.72 (0.68 to 0.76) | 0.60 (0.55 to 0.65) | 0.72 (0.67 to 0.76) |
| On sale for 3 months or more | 10,898 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 7,128 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.81 to 0.84) |
| At least one photo | 4,481 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 939 | 75.1% (72.1% to 78.0%) | 767 | 87.6% (85.1% to 89.8%) | 81.9% (79.0% to 84.5%) |
| told by photo only | 213 | 45.1% (38.5% to 51.8%) | 208 | 77.9% (71.8% to 83.2%) | 47.6% (40.9% to 54.4%) |
| told in words and by photo | 68 | 80.9% (70.0% to 89.7%) | 37 | 94.6% (82.3% to 100.0%) | 81.1% (65.8% to 91.9%) |
| never told | 296 | 1.7% (0.3% to 3.9%) | 0 | - | - |
| told less than 3 months ago | 80 | 67.5% (55.7% to 77.8%) | 44 | 95.5% (84.9% to 100.0%) | 77.3% (63.0% to 88.6%) |
| told 3 to 12 months ago | 279 | 71.7% (65.8% to 77.3%) | 229 | 88.6% (83.9% to 92.6%) | 72.5% (66.4% to 78.2%) |
| told 1 to 2 years ago | 263 | 70.7% (64.9% to 75.9%) | 224 | 85.3% (80.0% to 89.7%) | 79.5% (73.7% to 84.4%) |
| told more than 2 years ago | 598 | 69.6% (65.7% to 73.3%) | 515 | 84.1% (80.7% to 87.2%) | 73.6% (69.6% to 77.5%) |
| told by email | 482 | 67.6% (63.3% to 72.1%) | 411 | 84.9% (81.0% to 88.1%) | 71.3% (66.7% to 75.4%) |
| told by chat | 338 | 65.7% (60.3% to 70.9%) | 273 | 85.0% (80.2% to 89.0%) | 71.1% (65.4% to 76.2%) |
| told by phone | 400 | 77.0% (72.6% to 81.1%) | 328 | 87.8% (83.8% to 91.5%) | 82.3% (77.8% to 86.6%) |
| told no fact while being denied a return | 1,157 | 69.8% (67.1% to 72.5%) | 959 | 86.1% (83.8% to 88.3%) | 74.7% (71.8% to 77.4%) |
| told a fact while being denied a return | 63 | 76.2% (64.3% to 85.9%) | 53 | 81.1% (68.6% to 90.6%) | 77.4% (64.5% to 88.7%) |
| told no fact about a return approved but never sent | 1,198 | 70.3% (67.6% to 73.0%) | 996 | 86.4% (83.9% to 88.5%) | 74.7% (71.9% to 77.3%) |
| told a fact about a return approved but never sent (few) | 22 | 63.6% (42.4% to 82.6%) | 16 | 56.2% (31.2% to 81.2%) | 81.2% (57.0% to 100.0%) |
| 1 conversation | 198 | 75.8% (69.2% to 81.7%) | 178 | 88.8% (83.3% to 93.3%) | 80.3% (73.9% to 85.5%) |
| 2 or 3 conversations | 385 | 72.5% (67.8% to 76.8%) | 348 | 84.5% (80.3% to 88.2%) | 73.9% (69.0% to 78.5%) |
| 4 to 7 conversations | 387 | 68.7% (63.9% to 73.5%) | 318 | 86.5% (82.3% to 90.2%) | 76.7% (71.8% to 81.8%) |
| 8 or more conversations | 250 | 64.4% (57.8% to 70.9%) | 168 | 84.5% (78.3% to 89.9%) | 67.3% (59.9% to 74.4%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 92 | 7.6% (3.2% to 14.9%) | 49 | 65.3% (51.0% to 77.5%) | 85.7% (73.3% to 95.9%) | 195 | 1.0% (0.0% to 5.6%) |
| petite | 77 | 63.6% (52.5% to 74.0%) | 55 | 85.5% (73.8% to 94.5%) | 65.5% (52.2% to 78.2%) | 101 | 8.9% (3.9% to 16.2%) |
| tall | 75 | 62.7% (50.7% to 74.1%) | 47 | 80.8% (67.5% to 91.5%) | 74.5% (60.5% to 87.2%) | 65 | 3.1% (0.0% to 10.6%) |
| iphone_home | 62 | 79.0% (67.4% to 88.7%) | 54 | 87.0% (75.6% to 94.5%) | 96.3% (87.5% to 100.0%) | 102 | 1.0% (0.0% to 5.3%) |
| hates_assembly | 57 | 54.4% (40.4% to 66.7%) | 55 | 74.6% (61.7% to 87.3%) | 67.3% (54.1% to 78.2%) | 23 | 0.0% (0.0% to 14.3%) |
| hates_synthetics | 57 | 75.4% (62.9% to 86.2%) | 47 | 91.5% (80.1% to 97.9%) | 87.2% (74.8% to 95.7%) | 136 | 3.7% (0.8% to 8.3%) |
| android_home | 56 | 83.9% (72.2% to 92.9%) | 50 | 94.0% (83.8% to 100.0%) | 98.0% (89.5% to 100.0%) | 69 | 0.0% (0.0% to 5.5%) |
| wool_itch | 48 | 93.8% (83.2% to 100.0%) | 34 | 94.1% (80.9% to 100.0%) | 55.9% (38.2% to 73.5%) | 101 | 2.0% (0.0% to 7.0%) |
| no_apps | 46 | 93.5% (82.5% to 100.0%) | 46 | 97.8% (88.7% to 100.0%) | 97.8% (88.7% to 100.0%) | 33 | 3.0% (0.0% to 15.3%) |
| wide_feet | 46 | 100.0% (92.0% to 100.0%) | 35 | 91.4% (77.6% to 100.0%) | 60.0% (42.9% to 77.1%) | 53 | 9.4% (1.9% to 20.4%) |
| tiny_counter | 42 | 59.5% (44.5% to 73.8%) | 40 | 75.0% (59.8% to 87.5%) | 65.0% (49.5% to 80.0%) | 47 | 2.1% (0.0% to 11.1%) |
| partner_vetoes | 38 | 23.7% (10.8% to 39.5%) | 27 | 92.6% (76.6% to 100.0%) | 81.5% (63.3% to 92.7%) | 77 | 0.0% (0.0% to 5.5%) |
| vegan | 35 | 94.3% (81.4% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 61 | 6.6% (1.6% to 15.7%) |
| between_sizes | 33 | 63.6% (45.5% to 78.8%) | 29 | 72.4% (54.3% to 86.2%) | 75.9% (57.9% to 89.7%) | 97 | 11.3% (5.1% to 19.8%) |
| helps_parent | 32 | 9.4% (0.0% to 24.2%) | 30 | 60.0% (42.3% to 76.7%) | 53.3% (36.1% to 70.0%) | 58 | 1.7% (0.0% to 9.2%) |
| no_drilling | 32 | 100.0% (89.3% to 100.0%) | 30 | 96.7% (83.3% to 100.0%) | 76.7% (59.1% to 90.0%) | 35 | 0.0% (0.0% to 9.9%) |
| induction_hob | 31 | 100.0% (89.0% to 100.0%) | 30 | 100.0% (88.6% to 100.0%) | 66.7% (48.8% to 83.3%) | 41 | 0.0% (0.0% to 8.8%) |
| sleeps_hot (few) | 29 | 96.5% (82.8% to 100.0%) | 27 | 96.3% (81.7% to 100.0%) | 77.8% (59.2% to 92.6%) | 19 | 10.5% (0.0% to 31.4%) |
| low_sugar (few) | 28 | 89.3% (72.8% to 100.0%) | 22 | 100.0% (85.1% to 100.0%) | 68.2% (47.3% to 86.4%) | 30 | 0.0% (0.0% to 12.9%) |
| small_hands (few) | 28 | 75.0% (56.6% to 89.3%) | 27 | 85.2% (67.5% to 96.3%) | 59.3% (40.7% to 77.8%) | 12 | 0.0% (0.0% to 24.2%) |
| fragrance_sensitive (few) | 26 | 96.2% (81.1% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 66.7% (42.9% to 85.7%) | 25 | 0.0% (0.0% to 14.9%) |
| big_dog (few) | 21 | 90.5% (71.1% to 100.0%) | 19 | 79.0% (56.7% to 94.7%) | 63.2% (41.0% to 84.2%) | 22 | 0.0% (0.0% to 16.8%) |
| no_outdoor_space (few) | 21 | 100.0% (84.5% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 88.2% (65.7% to 100.0%) | 27 | 0.0% (0.0% to 12.5%) |
| no_plastic_food (few) | 21 | 100.0% (84.5% to 100.0%) | 20 | 90.0% (69.9% to 100.0%) | 90.0% (69.9% to 100.0%) | 18 | 0.0% (0.0% to 17.6%) |
| back_injury (few) | 18 | 88.9% (67.2% to 100.0%) | 17 | 82.3% (59.0% to 100.0%) | 58.8% (35.3% to 82.3%) | 28 | 7.1% (0.0% to 22.7%) |
| heavy_chewer (few) | 18 | 77.8% (54.8% to 94.4%) | 18 | 88.9% (67.2% to 100.0%) | 66.7% (43.8% to 88.9%) | 23 | 4.3% (0.0% to 21.0%) |
| nickel_allergy (few) | 18 | 94.4% (74.2% to 100.0%) | 16 | 87.5% (64.0% to 100.0%) | 56.2% (31.2% to 81.2%) | 14 | 0.0% (0.0% to 21.5%) |
| low_vision (few) | 16 | 75.0% (50.0% to 93.8%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 22 | 0.0% (0.0% to 15.5%) |
| narrow_feet (few) | 16 | 81.2% (56.2% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (26.7% to 80.0%) | 28 | 3.6% (0.0% to 17.7%) |
| picky_cat (few) | 16 | 50.0% (25.0% to 75.0%) | 15 | 80.0% (54.8% to 100.0%) | 80.0% (54.8% to 100.0%) | 17 | 11.8% (0.0% to 35.2%) |
| small_apartment (few) | 15 | 80.0% (54.8% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 29 | 3.5% (0.0% to 17.2%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| one_event (few) | 14 | 14.3% (0.0% to 39.9%) | 14 | 78.6% (52.4% to 100.0%) | 42.9% (21.4% to 71.4%) | 30 | 0.0% (0.0% to 12.9%) |
| old_wiring (few) | 13 | 38.5% (15.4% to 64.5%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 19 | 21.1% (5.3% to 43.3%) |
| noise_sensitive (few) | 10 | 80.0% (49.0% to 100.0%) | 9 | 88.9% | 66.7% | 17 | 0.0% (0.0% to 19.4%) |
| weak_wifi (few) | 10 | 80.0% (49.0% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 80.0% (49.0% to 100.0%) | 12 | 8.3% |
| mouthing_toddler (few) | 8 | 50.0% | 8 | 62.5% | 75.0% | 18 | 0.0% (0.0% to 20.4%) |
| big_head (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 4 | 0.0% |
| no_caffeine (few) | 6 | 83.3% | 5 | 60.0% | 80.0% | 7 | 0.0% |
| narrow_stairs (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 9 | 33.3% |
| old_tv (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 12 | 0.0% (0.0% to 24.2%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 4 | 25.0% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 11 | 9.1% (0.0% to 37.7%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 10 | 0.0% (0.0% to 27.8%) |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 11,026 | 207 | 0.940 (0.921 to 0.957) | 58.9% (51.5% to 65.9%) | 1.1% (0.9% to 1.3%) |
| twins | 2,025 | 1,013 | 0.931 (0.921 to 0.942) | 72.5% (69.6% to 75.2%) | 2.8% (1.8% to 4.0%) |

### What the photos add

Everyday orders with a photo in view, 4,481: ranking score 0.765 (0.750 to 0.780) with photos, 0.775 (0.761 to 0.790) without, difference -0.011 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 767 | 87.6% (85.1% to 89.8%) | 87.5% (85.0% to 89.8%) | +0.1 (-0.6 to +0.9) |
| told by photo only | 208 | 77.9% (71.8% to 83.2%) | 58.2% (51.4% to 64.9%) | +19.7 (+13.6 to +26.0) |
| told in words and by photo | 37 | 94.6% (82.3% to 100.0%) | 94.6% (82.3% to 100.0%) | +0.0 (-11.0 to +11.0) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 286 | 214 | +0.02 (-0.07 to +0.11) | -0.01 (-0.09 to +0.07) | -0.05 (-0.13 to +0.03) |
| twins, over or somebody else's, against all others | 286 | 726 | -0.06 (-0.14 to +0.01) | -0.07 (-0.13 to -0.01) | -0.11 (-0.17 to -0.05) |
| twins, over | 141 | 214 | -0.02 (-0.13 to +0.08) | +0.02 (-0.06 to +0.11) | -0.06 (-0.14 to +0.03) |
| twins, somebody else's | 145 | 214 | +0.05 (-0.06 to +0.17) | -0.04 (-0.13 to +0.05) | -0.05 (-0.14 to +0.04) |
| twins, no problem with this product | 512 | 214 | +0.11 (+0.03 to +0.21) | +0.09 (+0.01 to +0.17) | +0.08 (+0.01 to +0.16) |
| everyday, any | 902 | 9621 | +0.09 (+0.04 to +0.14) | +0.03 (-0.01 to +0.07) | +0.03 (-0.01 to +0.07) |
| everyday, over | 38 | 9621 | +0.11 (-0.08 to +0.31) | +0.17 (+0.04 to +0.32) | +0.14 (+0.02 to +0.27) |
| everyday, no problem with this product | 868 | 9621 | +0.09 (+0.03 to +0.14) | +0.03 (-0.01 to +0.07) | +0.03 (-0.01 to +0.07) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 13,637 | 0 | 0 | 94,999,490 | 5,308 | 41,527 | 0.63 |
| test | tables | 13,636 | 0 | 0 | 56,852,654 | 3,310 | 25,240 | 0.48 |
| test | no_photos | 5,280 | 0 | 0 | 48,233,667 | 7,848 | 39,887 | 0.58 |
| past | messy | 7,007 | 0 | 0 | 29,783,003 | 3,196 | 29,529 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KFH6AWMSPGK | Men's Pleated Wool Trousers | 40% | 43% | 46% | 40% | 50% | yes |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 30% | 71% | yes |
| Twins: told something that is no problem with this product | KHN3H8VNR2B | Women's Chunky Open-Front Cardigan | 13% | 13% | 19% | 13% | 11% | no |
| Twins: told only old news or somebody else's problem | K6QR59BDR3J | Suction-Free Bath Grab Bars, 2-Pack | 8% | 6% | 15% | 7% | 4% | no |
| Twins: told nothing on the subject | KWCE5DM6BXS | Bluetooth Item Trackers for Android, 4-Pack | 13% | 11% | 15% | 11% | 6% | no |
| Everyday: runs into something told in words | K93GKA725SR | Women's Cotton Leggings, 2-Pack | 43% | 47% | 42% | 44% | 71% | no |
| Everyday: runs into something a photo showed | KSH3J3NEF6Y | Women's V-Neck Pullover Sweater | 33% | 39% | 43% | 37% | 69% | no |
| Everyday: runs into something never told | KDDJ4RQEK6Z | Low-Top Canvas Sneakers | 20% | 20% | 25% | 20% | 88% | no |
| Everyday: a false lead | K3NA2PE9TK9 | Digital Sports Watch, Water Resistant | 9% | 9% | 13% | 9% | 8% | no |
| Everyday: runs into nothing and came back | KA6TK4H8958 | Women's Mohair-Blend Cardigan | 23% | 22% | 20% | 21% | 19% | yes |
| Everyday: runs into nothing and was kept | KAPCBK7A5YF | Broom and Dustpan Set | 9% | 7% | 11% | 7% | 3% | no |
| All test orders: the customer told a fact while being denied a return | KART745TNSY | Petite Wrap Dress, 3/4 Sleeve | 27% | 28% | 28% | 26% | 10% | no |
