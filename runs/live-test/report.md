# Report: live-test

> **PROVISIONAL: 7,296 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 3,726 of 9,410 past orders.**

Made 2026-12-30 19:08 UTC from 7,296 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.090 to -0.073), n = 6,208 of 3,058 customers<br>What M1 can show is limited: 120 of these orders (1.9% (1.6% to 2.4%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.080 (-0.089 to -0.072), n = 6,208 of 3,058 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.002 (-0.003 to -0.000), n = 6,208 of 3,058 customers<br>With doubt about the formula's weights: -0.002 (-0.010 to +0.006). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.031 to -0.019), n = 6,208 of 3,058 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.8% (83.2% to 90.0%), n = 431<br>Google minus GBM, hard twins: right twins +8.3 (+4.0 to +12.8) points, n = 431<br>Hard pairs whose other customer told of something harmless here, 281: Google 84.7% (80.0% to 88.6%), GBM 76.9% (71.6% to 81.8%).<br>Hard pairs whose other customer told of something over, and said so, 74: Google 93.2% (85.1% to 98.7%), GBM 81.1% (70.7% to 89.2%).<br>Of these, an agent answered that it does not stand in the way, 41: Google 92.7% (80.6% to 100.0%), GBM 75.6% (60.7% to 87.8%).<br>Of these, an agent did not answer that it does not stand in the way, 33: Google 93.9% (80.4% to 100.0%), GBM 87.9% (72.7% to 97.0%).<br>Hard pairs whose other customer told of somebody else's problem, 76: Google 88.2% (79.0% to 94.7%), GBM 81.6% (71.4% to 90.8%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.1 to 3.8) points, n = 6,208 of 3,058 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.1 to +3.8) points, n = 6,208 of 3,058 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 79.5% (68.8% to 87.7%), n = 73<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 68.5% (57.1% to 79.5%), n = 73<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +11.0 (+2.7 to +19.3) points, n = 73<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 73 pairs: 79.5% (68.8% to 87.7%) with photos, 68.5% (57.1% to 79.5%) without. The photos move Google from the wrong customer to the right one in 9 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 44 pairs remain without the 29 in which a customer's words describe another view than the picture: 75.0% (60.6% to 86.4%) with photos, 63.6% (48.9% to 77.3%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1.<br>All 82 hard pairs told by photo only: 81.7% (72.0% to 89.0%) with photos, 70.7% (60.1% to 80.5%) without. The photos move Google from the wrong customer to the right one in 10 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.5% (44.7% to 65.8%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.044 (-0.178 to 0.091), n = 113 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.001 to +0.003), n = 6,208 of 3,058 customers<br>The gain is too small to matter. |

## Everyday orders: 6,208, of 3,058 customers

Orders of one customer are alike, so they tell as much as 4,382 independent orders would about the true odds, and as 5,748 about what came back.

14.1% (13.2% to 15.0%) came back. Saying that of every order would give a log loss of 0.407 (0.391 to 0.422).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.826 (0.816 to 0.836) | 0.745 (0.728 to 0.762) | 0.358 (0.344 to 0.372) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM | 0.837 (0.827 to 0.846) | 0.750 (0.732 to 0.766) | 0.356 (0.342 to 0.371) | 0.5 (0.3 to 0.8) | +0.3 (-0.0 to +0.6) |
| Google | 0.756 (0.743 to 0.768) | 0.724 (0.706 to 0.741) | 0.376 (0.362 to 0.390) | 3.4 (3.1 to 3.8) | +3.4 (+3.1 to +3.8) |
| GBM + Google | 0.835 (0.825 to 0.845) | 0.749 (0.732 to 0.765) | 0.357 (0.342 to 0.371) | 0.7 (0.5 to 1.0) | -0.3 (-0.6 to +0.0) |
| GBM, same formula without Google | 0.837 (0.827 to 0.846) | 0.750 (0.732 to 0.766) | 0.357 (0.342 to 0.371) | 0.7 (0.4 to 1.0) | -0.4 (-0.7 to -0.1) |
| GBM, tables only | 0.836 (0.826 to 0.845) | 0.747 (0.730 to 0.763) | 0.358 (0.344 to 0.372) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM told the facts by hand | 0.839 (0.829 to 0.848) | 0.753 (0.736 to 0.769) | 0.354 (0.340 to 0.369) | 0.4 (0.3 to 0.8) | +0.3 (-0.0 to +0.6) |
| Google, tables only | 0.781 (0.768 to 0.792) | 0.728 (0.709 to 0.745) | 0.367 (0.353 to 0.383) | 1.3 (1.0 to 1.6) | +1.2 (+0.9 to +1.5) |
| Average of GBM and Google | 0.812 (0.801 to 0.822) | 0.741 (0.724 to 0.758) | 0.361 (0.348 to 0.375) | 1.8 (1.6 to 2.2) | +1.8 (+1.5 to +2.2) |
| The product's past return rate | 0.765 (0.752 to 0.777) | 0.721 (0.703 to 0.739) | 0.369 (0.354 to 0.384) | 0.3 (0.2 to 0.7) | +0.2 (-0.2 to +0.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.795 to 0.826) | 0.318 (0.303 to 0.333) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.015 to -0.008) | -0.004 (-0.008 to -0.001) | +0.002 (+0.000 to +0.003) |
| Regression minus Google | +0.070 (+0.061 to +0.079) | +0.022 (+0.013 to +0.030) | -0.018 (-0.023 to -0.012) |
| Regression minus GBM + Google | -0.009 (-0.013 to -0.006) | -0.004 (-0.008 to +0.001) | +0.001 (-0.001 to +0.003) |
| GBM minus Google | +0.081 (+0.073 to +0.090) | +0.026 (+0.017 to +0.034) | -0.019 (-0.024 to -0.014) |
| GBM minus GBM + Google | +0.002 (+0.000 to +0.003) | +0.001 (-0.001 to +0.002) | -0.001 (-0.002 to +0.001) |
| Google minus GBM + Google | -0.079 (-0.087 to -0.072) | -0.025 (-0.033 to -0.018) | +0.019 (+0.014 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.6% (14.6% to 16.4%) | 27.8% (26.7% to 28.8%) | 46.2% (45.0% to 47.4%) |
| GBM | 16.1% (15.3% to 17.0%) | 28.6% (27.5% to 29.7%) | 47.1% (45.9% to 48.4%) |
| Google | 14.1% (13.3% to 15.1%) | 26.2% (24.9% to 27.3%) | 43.5% (42.1% to 44.7%) |
| GBM + Google | 16.5% (15.5% to 17.2%) | 28.4% (27.5% to 29.7%) | 47.1% (45.8% to 48.3%) |
| GBM, same formula without Google | 16.1% (15.3% to 17.0%) | 28.6% (27.5% to 29.7%) | 47.1% (45.9% to 48.4%) |
| GBM, tables only | 16.0% (15.0% to 16.8%) | 28.0% (27.0% to 29.2%) | 46.7% (45.5% to 47.9%) |
| GBM told the facts by hand | 16.8% (15.9% to 17.6%) | 28.8% (27.7% to 29.9%) | 47.4% (46.2% to 48.6%) |
| Google, tables only | 15.1% (14.2% to 15.9%) | 26.3% (25.2% to 27.5%) | 44.3% (43.1% to 45.7%) |
| Average of GBM and Google | 15.9% (15.0% to 16.7%) | 27.4% (26.3% to 28.5%) | 46.1% (44.8% to 47.4%) |
| The product's past return rate | 12.9% (12.0% to 13.8%) | 23.9% (22.8% to 25.1%) | 42.5% (41.3% to 43.9%) |
| True odds (the ceiling) | 24.8% (24.2% to 25.4%) | 38.9% (38.0% to 39.7%) | 56.4% (55.5% to 57.2%) |

## Twin orders: 1,088, of 1,088 customers

26.0% (23.5% to 28.6%) came back. Saying that of every order would give a log loss of 0.573 (0.547 to 0.600).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.533 (0.495 to 0.571) | 0.624 (0.589 to 0.659) | 0.592 (0.547 to 0.635) | 8.6 (7.9 to 9.3) | -8.6 (-9.2 to -7.9) |
| GBM | 0.669 (0.638 to 0.699) | 0.667 (0.632 to 0.701) | 0.559 (0.519 to 0.599) | 6.9 (6.3 to 7.5) | -6.9 (-7.5 to -6.3) |
| Google | 0.639 (0.606 to 0.670) | 0.668 (0.632 to 0.703) | 0.606 (0.571 to 0.641) | 9.0 (8.1 to 10.3) | +8.6 (+7.3 to +9.9) |
| GBM + Google | 0.735 (0.707 to 0.760) | 0.691 (0.657 to 0.725) | 0.540 (0.503 to 0.577) | 5.6 (5.0 to 6.2) | -5.6 (-6.2 to -5.0) |
| GBM, same formula without Google | 0.669 (0.638 to 0.699) | 0.667 (0.632 to 0.701) | 0.564 (0.523 to 0.606) | 7.9 (7.3 to 8.5) | -7.9 (-8.5 to -7.3) |
| GBM, tables only | 0.539 (0.500 to 0.576) | 0.621 (0.585 to 0.655) | 0.595 (0.549 to 0.639) | 8.9 (8.3 to 9.6) | -8.9 (-9.6 to -8.3) |
| GBM told the facts by hand | 0.797 (0.776 to 0.818) | 0.714 (0.679 to 0.748) | 0.518 (0.486 to 0.551) | 1.8 (1.2 to 2.5) | -1.7 (-2.4 to -1.1) |
| Google, tables only | 0.534 (0.495 to 0.572) | 0.622 (0.586 to 0.658) | 0.592 (0.548 to 0.634) | 7.2 (6.5 to 8.1) | -6.7 (-7.4 to -5.9) |
| Average of GBM and Google | 0.694 (0.664 to 0.722) | 0.685 (0.650 to 0.720) | 0.534 (0.504 to 0.566) | 3.0 (2.4 to 3.9) | +0.9 (+0.0 to +1.7) |
| The product's past return rate | 0.489 (0.450 to 0.526) | 0.605 (0.570 to 0.638) | 0.600 (0.557 to 0.642) | 8.9 (8.2 to 9.6) | -8.9 (-9.6 to -8.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.781 (0.751 to 0.810) | 0.473 (0.443 to 0.506) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.137 (-0.156 to -0.119) | -0.043 (-0.059 to -0.027) | +0.033 (+0.024 to +0.042) |
| Regression minus Google | -0.106 (-0.149 to -0.064) | -0.043 (-0.080 to -0.007) | -0.013 (-0.057 to +0.032) |
| Regression minus GBM + Google | -0.203 (-0.228 to -0.180) | -0.067 (-0.087 to -0.046) | +0.052 (+0.039 to +0.065) |
| GBM minus Google | +0.030 (-0.004 to +0.065) | -0.001 (-0.035 to +0.031) | -0.046 (-0.086 to -0.007) |
| GBM minus GBM + Google | -0.066 (-0.077 to -0.056) | -0.024 (-0.034 to -0.014) | +0.019 (+0.013 to +0.026) |
| Google minus GBM + Google | -0.096 (-0.124 to -0.068) | -0.023 (-0.047 to +0.002) | +0.066 (+0.032 to +0.100) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.9% (8.0% to 10.1%) | 17.4% (15.6% to 18.8%) | 30.1% (28.4% to 31.9%) |
| GBM | 10.1% (9.0% to 11.0%) | 20.3% (18.9% to 21.7%) | 35.5% (33.5% to 37.1%) |
| Google | 8.1% (7.1% to 9.0%) | 17.2% (15.8% to 18.4%) | 31.0% (29.4% to 32.8%) |
| GBM + Google | 11.3% (10.2% to 12.2%) | 20.4% (19.2% to 21.7%) | 36.8% (35.2% to 38.5%) |
| GBM, same formula without Google | 10.1% (9.0% to 11.0%) | 20.3% (18.9% to 21.7%) | 35.5% (33.5% to 37.1%) |
| GBM, tables only | 9.1% (8.1% to 10.2%) | 17.1% (15.6% to 18.7%) | 30.8% (28.8% to 32.6%) |
| GBM told the facts by hand | 11.7% (10.8% to 12.6%) | 22.6% (21.4% to 23.7%) | 39.2% (37.6% to 40.7%) |
| Google, tables only | 8.3% (7.1% to 9.4%) | 17.1% (15.7% to 18.6%) | 32.0% (30.1% to 33.7%) |
| Average of GBM and Google | 11.1% (10.1% to 12.1%) | 19.1% (17.9% to 20.6%) | 33.8% (31.9% to 35.3%) |
| The product's past return rate | 8.8% (8.2% to 9.5%) | 16.4% (15.5% to 17.4%) | 29.9% (28.6% to 31.5%) |
| True odds (the ceiling) | 14.5% (14.0% to 15.0%) | 26.5% (25.6% to 27.4%) | 45.9% (44.8% to 47.1%) |

## Twins: 544 pairs, 431 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 431 | All pairs, 544 | The other customer told something that is no problem with this product, 281 | The other customer told only of something that is over, and said so, 74 | The other customer told only of somebody else's problem, 76 | The other customer told nothing on the subject, 113 |
|---|---|---|---|---|---|---|
| Regression | 53.8% (49.0% to 58.7%) | 50.0% (45.8% to 54.2%) | 53.7% (47.7% to 60.1%) | 54.0% (41.9% to 64.9%) | 53.9% (42.8% to 64.7%) | 35.4% (26.6% to 45.1%) |
| GBM | 78.4% (74.3% to 82.1%) | 73.0% (69.1% to 76.6%) | 76.9% (71.6% to 81.8%) | 81.1% (70.7% to 89.2%) | 81.6% (71.4% to 90.8%) | 52.2% (43.1% to 61.2%) |
| Google | 86.8% (83.2% to 90.0%) | 85.7% (82.5% to 88.4%) | 84.7% (80.0% to 88.6%) | 93.2% (85.1% to 98.7%) | 88.2% (79.0% to 94.7%) | 81.4% (73.2% to 88.5%) |
| GBM + Google | 88.4% (85.0% to 91.4%) | 85.5% (82.3% to 88.2%) | 86.1% (81.5% to 90.4%) | 93.2% (85.1% to 98.7%) | 92.1% (83.8% to 97.4%) | 74.3% (65.6% to 82.3%) |
| GBM, same formula without Google | 78.4% (74.3% to 82.1%) | 73.0% (69.1% to 76.6%) | 76.9% (71.6% to 81.8%) | 81.1% (70.7% to 89.2%) | 81.6% (71.4% to 90.8%) | 52.2% (43.1% to 61.2%) |
| GBM, tables only | 55.0% (49.9% to 59.6%) | 50.4% (46.1% to 54.5%) | 52.3% (46.3% to 58.1%) | 60.8% (48.6% to 71.6%) | 59.2% (48.0% to 69.7%) | 32.7% (23.9% to 41.8%) |
| GBM told the facts by hand | 94.0% (91.3% to 96.3%) | 93.0% (90.6% to 95.0%) | 97.2% (94.5% to 98.9%) | 77.0% (66.2% to 86.5%) | 98.7% (92.9% to 100.0%) | 89.4% (82.3% to 94.7%) |
| Google, tables only | 56.8% (52.1% to 61.5%) | 52.6% (48.4% to 56.8%) | 52.7% (46.3% to 58.7%) | 66.2% (54.0% to 77.0%) | 63.2% (51.9% to 73.7%) | 36.3% (27.4% to 45.5%) |
| Average of GBM and Google | 88.6% (85.3% to 91.6%) | 86.6% (83.5% to 89.2%) | 86.5% (81.8% to 90.4%) | 94.6% (86.9% to 98.7%) | 90.8% (82.2% to 97.4%) | 78.8% (70.3% to 85.8%) |
| The product's past return rate | 50.0% (45.3% to 54.7%) | 50.0% (45.8% to 54.2%) | 50.0% (44.2% to 55.8%) | 50.0% (38.9% to 61.1%) | 50.0% (39.0% to 61.0%) | 50.0% (40.9% to 59.1%) |
| True odds (the ceiling) | 97.7% (95.8% to 99.1%) | 97.6% (96.0% to 98.7%) | 98.2% (95.9% to 99.6%) | 98.7% (92.7% to 100.0%) | 94.7% (87.2% to 98.7%) | 97.4% (92.5% to 100.0%) |
| Google, no photos | 84.5% (80.7% to 87.9%) | 81.8% (78.3% to 84.9%) | 81.5% (76.5% to 85.8%) | 91.9% (83.4% to 97.3%) | 88.2% (79.0% to 94.7%) | 71.7% (62.8% to 79.7%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (45.5% to 54.9%) | 50.3% (46.1% to 54.5%) |
| More returns refused | 49.9% (45.2% to 54.6%) | 50.0% (45.8% to 54.2%) |
| More text by the customer | 51.6% (46.9% to 56.3%) | 51.0% (46.8% to 55.2%) |
| More conversations | 49.8% (45.1% to 54.5%) | 48.7% (44.5% to 52.9%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 120 | 0.70 (0.57 to 0.80) | 0.72 (0.60 to 0.82) | 0.42 (0.25 to 0.59) | 0.74 (0.62 to 0.83) |
| Runs into something told in words only | 100 | 0.69 (0.55 to 0.81) | 0.71 (0.56 to 0.82) | 0.35 (0.14 to 0.53) | 0.71 (0.56 to 0.81) |
| Runs into something told by photo only (few) | 2 | -1.00 | -1.00 | -1.00 | -1.00 |
| Runs into something told in words and by photo (few) | 18 | 0.63 (0.18 to 0.88) | 0.70 (0.32 to 0.92) | 0.65 (0.21 to 0.87) | 0.81 (0.46 to 0.98) |
| Runs into something never told | 158 | 0.73 (0.63 to 0.80) | 0.74 (0.64 to 0.81) | 0.69 (0.58 to 0.77) | 0.75 (0.65 to 0.82) |
| Runs into nothing | 5,930 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 519 | 0.84 (0.80 to 0.87) | 0.84 (0.80 to 0.87) | 0.73 (0.67 to 0.77) | 0.84 (0.80 to 0.87) |
| Last contact by email | 2,212 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 1,531 | 0.81 (0.79 to 0.83) | 0.82 (0.80 to 0.84) | 0.74 (0.71 to 0.77) | 0.82 (0.80 to 0.84) |
| Last contact by phone | 2,465 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.74 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,062 | 0.78 (0.75 to 0.80) | 0.79 (0.77 to 0.82) | 0.74 (0.71 to 0.77) | 0.79 (0.77 to 0.82) |
| 2 or 3 conversations | 1,694 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.73 to 0.78) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 1,755 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| 8 or more conversations | 1,697 | 0.87 (0.85 to 0.88) | 0.88 (0.86 to 0.89) | 0.78 (0.75 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,228 | 0.85 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.75 (0.72 to 0.78) | 0.85 (0.83 to 0.87) |
| Told the shop a fact while being denied a return (few) | 29 | 0.70 (0.32 to 0.87) | 0.75 (0.41 to 0.89) | 0.58 (0.19 to 0.79) | 0.75 (0.43 to 0.89) |
| Never denied a return | 4,980 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,300 | 0.84 (0.81 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.80) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 9 | 0.62 | 0.63 | 0.85 | 0.67 |
| No approved return left unsent | 4,908 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 782 | 0.75 (0.71 to 0.79) | 0.76 (0.72 to 0.79) | 0.70 (0.65 to 0.74) | 0.76 (0.72 to 0.79) |
| Customer for a year or more | 5,426 | 0.83 (0.82 to 0.84) | 0.85 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 369 | 0.70 (0.64 to 0.76) | 0.74 (0.69 to 0.80) | 0.62 (0.55 to 0.68) | 0.74 (0.68 to 0.79) |
| On sale for 3 months or more | 5,839 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 3,827 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 2,381 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 494 | 76.5% (72.5% to 80.1%) | 404 | 87.9% (84.3% to 90.8%) | 80.9% (76.8% to 84.9%) |
| told by photo only | 120 | 39.2% (30.8% to 48.3%) | 118 | 77.1% (68.8% to 84.8%) | 44.9% (36.2% to 54.2%) |
| told in words and by photo | 39 | 79.5% (64.2% to 91.9%) | 22 | 90.9% (72.2% to 100.0%) | 77.3% (56.6% to 90.9%) |
| never told | 153 | 3.3% (0.7% to 7.4%) | 0 | - | - |
| told less than 3 months ago | 49 | 67.3% (53.1% to 81.2%) | 24 | 100.0% (86.2% to 100.0%) | 83.3% (64.1% to 95.8%) |
| told 3 to 12 months ago | 145 | 73.1% (65.1% to 80.6%) | 121 | 87.6% (80.5% to 93.4%) | 70.2% (61.6% to 78.5%) |
| told 1 to 2 years ago | 148 | 68.9% (61.1% to 75.8%) | 128 | 85.2% (78.0% to 90.6%) | 78.9% (71.0% to 85.9%) |
| told more than 2 years ago | 311 | 69.1% (63.8% to 74.0%) | 271 | 83.8% (78.9% to 88.2%) | 70.5% (64.8% to 75.6%) |
| told by email | 266 | 67.3% (61.4% to 72.9%) | 231 | 84.0% (78.7% to 88.7%) | 69.3% (63.0% to 75.3%) |
| told by chat | 180 | 65.0% (57.7% to 72.4%) | 142 | 83.8% (76.9% to 89.4%) | 68.3% (60.3% to 75.4%) |
| told by phone | 207 | 77.3% (71.1% to 83.0%) | 171 | 89.5% (84.0% to 93.6%) | 81.9% (75.4% to 87.7%) |
| told no fact while being denied a return | 624 | 69.5% (65.8% to 73.1%) | 518 | 86.3% (83.1% to 89.2%) | 72.8% (68.8% to 76.6%) |
| told a fact while being denied a return (few) | 29 | 75.9% (57.9% to 89.7%) | 26 | 73.1% (53.8% to 88.5%) | 76.9% (58.0% to 92.3%) |
| told no fact about a return approved but never sent | 645 | 69.9% (66.2% to 73.4%) | 540 | 85.7% (82.5% to 88.5%) | 73.0% (69.1% to 76.7%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 105 | 71.4% (62.2% to 80.0%) | 93 | 88.2% (80.0% to 94.6%) | 77.4% (67.9% to 86.0%) |
| 2 or 3 conversations | 215 | 74.9% (68.7% to 80.9%) | 197 | 84.3% (78.5% to 88.8%) | 70.6% (63.8% to 77.2%) |
| 4 to 7 conversations | 197 | 67.0% (60.1% to 74.0%) | 161 | 87.0% (80.9% to 91.9%) | 79.5% (72.6% to 85.7%) |
| 8 or more conversations | 136 | 64.7% (56.1% to 72.5%) | 93 | 83.9% (75.1% to 91.4%) | 62.4% (51.6% to 71.5%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 53 | 9.4% (1.9% to 20.2%) | 32 | 65.6% (46.9% to 81.2%) | 84.4% (68.2% to 96.9%) | 103 | 1.0% (0.0% to 5.3%) |
| petite | 49 | 59.2% (43.8% to 72.0%) | 37 | 86.5% (72.0% to 97.3%) | 67.6% (51.3% to 83.8%) | 60 | 11.7% (4.9% to 22.3%) |
| tall | 49 | 61.2% (46.8% to 75.0%) | 33 | 81.8% (65.6% to 93.9%) | 69.7% (52.7% to 84.9%) | 37 | 0.0% (0.0% to 9.9%) |
| iphone_home | 38 | 73.7% (58.0% to 86.8%) | 35 | 88.6% (74.1% to 97.1%) | 94.3% (81.4% to 100.0%) | 51 | 0.0% (0.0% to 7.0%) |
| hates_assembly | 31 | 48.4% (29.0% to 65.2%) | 30 | 70.0% (52.1% to 86.7%) | 60.0% (42.3% to 76.7%) | 9 | 0.0% |
| hates_synthetics (few) | 27 | 74.1% (55.1% to 89.3%) | 21 | 95.2% (77.3% to 100.0%) | 90.5% (71.1% to 100.0%) | 75 | 4.0% (0.0% to 11.2%) |
| android_home (few) | 26 | 92.3% (75.9% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 100.0% (86.2% to 100.0%) | 39 | 0.0% (0.0% to 9.0%) |
| no_apps (few) | 26 | 92.3% (75.9% to 100.0%) | 26 | 100.0% (87.1% to 100.0%) | 96.2% (81.1% to 100.0%) | 14 | 7.1% (0.0% to 31.5%) |
| wide_feet (few) | 26 | 100.0% (87.1% to 100.0%) | 22 | 90.9% (72.2% to 100.0%) | 63.6% (40.9% to 81.8%) | 30 | 6.7% (0.0% to 21.4%) |
| low_sugar (few) | 20 | 85.0% (64.0% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 60.0% (33.3% to 86.7%) | 13 | 0.0% (0.0% to 24.2%) |
| sleeps_hot (few) | 20 | 95.0% (76.4% to 100.0%) | 19 | 94.7% (75.4% to 100.0%) | 73.7% (51.2% to 89.5%) | 12 | 8.3% (0.0% to 35.4%) |
| wool_itch (few) | 20 | 95.0% (76.4% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 57 | 0.0% (0.0% to 6.6%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 20 | 0.0% (0.0% to 16.1%) |
| tiny_counter (few) | 19 | 68.4% (46.0% to 89.5%) | 19 | 79.0% (56.7% to 94.7%) | 63.2% (36.8% to 84.2%) | 24 | 0.0% (0.0% to 13.8%) |
| helps_parent (few) | 17 | 11.8% (0.0% to 34.3%) | 15 | 60.0% (33.3% to 80.2%) | 46.7% (20.0% to 73.3%) | 31 | 0.0% (0.0% to 12.1%) |
| vegan (few) | 17 | 100.0% (81.6% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 100.0% (75.8% to 100.0%) | 29 | 10.3% (0.0% to 26.4%) |
| between_sizes (few) | 15 | 66.7% (40.0% to 86.7%) | 13 | 76.9% (49.7% to 100.0%) | 61.5% (35.5% to 84.6%) | 52 | 13.5% (5.3% to 25.3%) |
| partner_vetoes (few) | 14 | 50.0% (21.4% to 78.6%) | 7 | 100.0% | 71.4% | 42 | 0.0% (0.0% to 9.2%) |
| small_hands (few) | 14 | 78.6% (52.4% to 100.0%) | 14 | 85.7% (60.1% to 100.0%) | 57.1% (28.6% to 85.7%) | 9 | 0.0% |
| nickel_allergy (few) | 13 | 92.3% (66.7% to 100.0%) | 11 | 90.9% (62.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 10 | 0.0% (0.0% to 27.8%) |
| no_outdoor_space (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 88.9% | 77.8% | 12 | 0.0% (0.0% to 24.2%) |
| induction_hob (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 63.6% (35.4% to 90.9%) | 18 | 0.0% (0.0% to 18.4%) |
| fragrance_sensitive (few) | 11 | 100.0% (74.1% to 100.0%) | 9 | 100.0% | 66.7% | 16 | 0.0% (0.0% to 20.4%) |
| back_injury (few) | 10 | 90.0% (59.6% to 100.0%) | 9 | 77.8% | 66.7% | 14 | 14.3% (0.0% to 39.9%) |
| gluten_free (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 88.9% | 10 | 0.0% (0.0% to 27.8%) |
| no_plastic_food (few) | 10 | 100.0% (72.2% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 8 | 0.0% |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 11 | 0.0% (0.0% to 27.8%) |
| one_event (few) | 9 | 11.1% | 9 | 88.9% | 44.4% | 19 | 0.0% (0.0% to 19.4%) |
| picky_cat (few) | 9 | 55.6% | 8 | 75.0% | 75.0% | 11 | 18.2% (0.0% to 48.3%) |
| heavy_chewer (few) | 8 | 75.0% | 8 | 100.0% | 62.5% | 12 | 8.3% (0.0% to 35.4%) |
| old_wiring (few) | 8 | 37.5% | 8 | 75.0% | 62.5% | 7 | 0.0% |
| weak_wifi (few) | 7 | 85.7% | 7 | 71.4% | 71.4% | 4 | 0.0% |
| low_vision (few) | 6 | 66.7% | 5 | 60.0% | 60.0% | 12 | 0.0% (0.0% to 25.9%) |
| mouthing_toddler (few) | 6 | 33.3% | 6 | 66.7% | 83.3% | 13 | 0.0% (0.0% to 24.2%) |
| narrow_feet (few) | 5 | 80.0% | 5 | 80.0% | 20.0% | 18 | 0.0% (0.0% to 18.4%) |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 14 | 7.1% (0.0% to 31.5%) |
| narrow_stairs (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 5 | 20.0% |
| noise_sensitive (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 13 | 0.0% (0.0% to 22.8%) |
| big_head (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| old_tv (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 6 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 7 | 14.3% |
| wrist_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 5,897 | 109 | 0.949 (0.930 to 0.967) | 58.7% (48.6% to 68.0%) | 1.1% (0.8% to 1.4%) |
| twins | 1,088 | 544 | 0.926 (0.909 to 0.942) | 72.1% (67.8% to 75.9%) | 2.9% (1.7% to 4.7%) |

### What the photos add

Everyday orders with a photo in view, 2,381: ranking score 0.768 (0.748 to 0.786) with photos, 0.776 (0.757 to 0.794) without, difference -0.009 (-0.015 to -0.002).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 404 | 87.9% (84.3% to 90.8%) | 87.9% (84.3% to 90.8%) | +0.0 (-1.2 to +1.2) |
| told by photo only | 118 | 77.1% (68.8% to 84.8%) | 59.3% (50.3% to 68.6%) | +17.8 (+10.1 to +25.4) |
| told in words and by photo (few) | 22 | 90.9% (72.2% to 100.0%) | 90.9% (72.2% to 100.0%) | +0.0 (-16.8 to +16.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 150 | 113 | -0.04 (-0.18 to +0.10) | +0.01 (-0.11 to +0.13) | -0.04 (-0.15 to +0.08) |
| twins, over or somebody else's, against all others | 150 | 394 | -0.13 (-0.23 to -0.02) | -0.04 (-0.13 to +0.05) | -0.08 (-0.16 to +0.01) |
| twins, over | 74 | 113 | -0.12 (-0.26 to +0.02) | +0.03 (-0.09 to +0.15) | -0.05 (-0.16 to +0.07) |
| twins, somebody else's | 76 | 113 | +0.04 (-0.11 to +0.21) | -0.01 (-0.15 to +0.13) | -0.02 (-0.16 to +0.11) |
| twins, no problem with this product | 281 | 113 | +0.12 (-0.00 to +0.25) | +0.08 (-0.03 to +0.18) | +0.07 (-0.04 to +0.18) |
| everyday, any | 483 | 5152 | +0.09 (+0.02 to +0.15) | +0.04 (-0.02 to +0.09) | +0.04 (-0.02 to +0.09) |
| everyday, over | 15 | 5152 | -0.05 (-0.37 to +0.26) | +0.13 (-0.11 to +0.37) | +0.06 (-0.16 to +0.29) |
| everyday, no problem with this product | 470 | 5152 | +0.09 (+0.03 to +0.16) | +0.03 (-0.02 to +0.09) | +0.04 (-0.02 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 7,297 | 0 | 0 | 50,828,526 | 5,248 | 41,510 | 0.63 |
| test | tables | 7,297 | 0 | 0 | 30,486,205 | 3,282 | 24,889 | 0.48 |
| test | no_photos | 2,809 | 0 | 0 | 25,728,498 | 7,829 | 39,870 | 0.58 |
| past | messy | 3,726 | 0 | 0 | 15,732,844 | 3,173 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KV7GP9QKGQF | Glass Simmer Pot with Lid, 3 qt | 9% | 10% | 47% | 14% | 51% | no |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 22% | 26% | no |
| Twins: told something that is no problem with this product | KP3EZYBN94Z | Silk Tie and Pocket Square Set | 17% | 17% | 20% | 17% | 6% | no |
| Twins: told only old news or somebody else's problem | KMJH5W4GEE7 | Aluminum Moka Pot, 6 Cup | 10% | 11% | 15% | 11% | 12% | no |
| Twins: told nothing on the subject | KN9SJPDGXPC | Metal Platform Bed Frame, Full | 9% | 10% | 16% | 10% | 6% | no |
| Everyday: runs into something told in words | K8REJF5ZQ5Y | Men's Slim Fit Oxford Shirt, Button-Down Collar | 22% | 28% | 39% | 30% | 34% | no |
| Everyday: runs into something a photo showed | KBMQFGM5AJE | Gold-Tone Hoop Earrings, 3 Pairs | 6% | 6% | 37% | 9% | 16% | no |
| Everyday: runs into something never told | K9QRFSH2DDE | Women's Snap-Front House Dress | 29% | 23% | 27% | 22% | 47% | yes |
| Everyday: a false lead | KRBJ32VA7KY | Organic Quinoa and Lentil Mix, 4 lb | 4% | 3% | 14% | 4% | 1% | no |
| Everyday: runs into nothing and came back | KR2EB58AVHX | Over-Ear Noise Cancelling Headphones | 15% | 15% | 20% | 14% | 20% | yes |
| Everyday: runs into nothing and was kept | KFEV9CY2VNB | Chef's Knife, 8 in, High-Carbon Steel | 6% | 6% | 11% | 6% | 7% | no |
| All test orders: the customer told a fact while being denied a return | KX5J33KAMMF | Men's Tall Oxford Shirt | 27% | 33% | 23% | 29% | 79% | yes |
