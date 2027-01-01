# Report: live-test

> **PROVISIONAL: 13,865 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 7,101 of 9,410 past orders.**

Made 2027-01-01 19:10 UTC from 13,865 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.089 to -0.076), n = 11,805 of 4,094 customers<br>What M1 can show is limited: 229 of these orders (1.9% (1.6% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.011 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.083 (-0.089 to -0.076), n = 11,805 of 4,094 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.001 to +0.000), n = 11,805 of 4,094 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.003 to +0.002). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.020), n = 11,805 of 4,094 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.1% (83.5% to 88.4%), n = 812<br>Google minus GBM, hard twins: right twins +8.4 (+5.2 to +11.6) points, n = 812<br>Hard pairs whose other customer told of something harmless here, 521: Google 84.1% (80.7% to 87.3%), GBM 75.6% (71.8% to 79.3%).<br>Hard pairs whose other customer told of something over, and said so, 144: Google 91.7% (86.0% to 95.8%), GBM 81.2% (74.1% to 87.5%).<br>Of these, an agent answered that it does not stand in the way, 76: Google 89.5% (80.6% to 96.0%), GBM 73.7% (62.8% to 82.9%).<br>Of these, an agent did not answer that it does not stand in the way, 68: Google 94.1% (85.8% to 98.5%), GBM 89.7% (80.2% to 95.6%).<br>Hard pairs whose other customer told of somebody else's problem, 147: Google 87.8% (81.5% to 92.5%), GBM 81.6% (74.6% to 87.8%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (3.0 to 3.6) points, n = 11,805 of 4,094 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+3.0 to +3.6) points, n = 11,805 of 4,094 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.7% (71.0% to 85.3%), n = 136<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.0% (52.6% to 69.1%), n = 136<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.6 (+10.3 to +25.0) points, n = 136<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 136 pairs: 78.7% (71.0% to 85.3%) with photos, 61.0% (52.6% to 69.1%) without. The photos move Google from the wrong customer to the right one in 26 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 95 pairs remain without the 41 in which a customer's words describe another view than the picture: 79.0% (69.7% to 86.3%) with photos, 59.0% (48.4% to 68.4%) without. The photos move Google from the wrong customer to the right one in 20 pairs and from the right one to the wrong one in 1.<br>All 149 hard pairs told by photo only: 79.2% (72.0% to 85.2%) with photos, 61.1% (53.0% to 68.5%) without. The photos move Google from the wrong customer to the right one in 29 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.4% (46.4% to 62.2%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.024 (-0.068 to 0.117), n = 218 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 11,805 of 4,094 customers<br>The gain is too small to matter. |

## Everyday orders: 11,805, of 4,094 customers

Orders of one customer are alike, so they tell as much as 6,614 independent orders would about the true odds, and as 10,357 about what came back.

13.9% (13.2% to 14.5%) came back. Saying that of every order would give a log loss of 0.403 (0.391 to 0.415).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.822 to 0.838) | 0.746 (0.733 to 0.758) | 0.354 (0.344 to 0.365) | 0.3 (0.2 to 0.6) | +0.3 (+0.1 to +0.5) |
| GBM | 0.839 (0.831 to 0.847) | 0.750 (0.738 to 0.763) | 0.353 (0.342 to 0.364) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google | 0.757 (0.747 to 0.767) | 0.725 (0.712 to 0.738) | 0.372 (0.362 to 0.383) | 3.3 (3.0 to 3.6) | +3.3 (+3.0 to +3.6) |
| GBM + Google | 0.839 (0.831 to 0.846) | 0.750 (0.737 to 0.762) | 0.353 (0.342 to 0.364) | 0.5 (0.4 to 0.8) | -0.1 (-0.3 to +0.2) |
| GBM, same formula without Google | 0.839 (0.831 to 0.847) | 0.750 (0.738 to 0.763) | 0.353 (0.342 to 0.364) | 0.4 (0.3 to 0.7) | -0.0 (-0.3 to +0.2) |
| GBM, tables only | 0.839 (0.832 to 0.847) | 0.748 (0.736 to 0.761) | 0.354 (0.343 to 0.365) | 0.4 (0.3 to 0.7) | +0.3 (+0.1 to +0.5) |
| GBM told the facts by hand | 0.841 (0.833 to 0.848) | 0.753 (0.740 to 0.765) | 0.351 (0.340 to 0.362) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google, tables only | 0.781 (0.772 to 0.791) | 0.728 (0.715 to 0.741) | 0.363 (0.352 to 0.375) | 1.1 (0.9 to 1.4) | +1.1 (+0.8 to +1.3) |
| Average of GBM and Google | 0.814 (0.806 to 0.822) | 0.742 (0.730 to 0.755) | 0.358 (0.347 to 0.368) | 1.8 (1.5 to 2.0) | +1.8 (+1.5 to +2.0) |
| The product's past return rate | 0.768 (0.758 to 0.778) | 0.720 (0.708 to 0.733) | 0.365 (0.354 to 0.377) | 0.3 (0.2 to 0.6) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.798 to 0.821) | 0.313 (0.302 to 0.324) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.011 to -0.007) | -0.004 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.066 to +0.080) | +0.021 (+0.014 to +0.027) | -0.018 (-0.021 to -0.014) |
| Regression minus GBM + Google | -0.009 (-0.011 to -0.006) | -0.004 (-0.007 to -0.002) | +0.002 (+0.000 to +0.003) |
| GBM minus Google | +0.082 (+0.076 to +0.089) | +0.025 (+0.019 to +0.032) | -0.020 (-0.023 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.001) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.082 (-0.088 to -0.076) | -0.025 (-0.031 to -0.020) | +0.019 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.3% to 16.6%) | 28.3% (27.5% to 29.1%) | 46.6% (45.6% to 47.4%) |
| GBM | 16.6% (15.9% to 17.2%) | 28.8% (28.0% to 29.6%) | 47.5% (46.6% to 48.3%) |
| Google | 14.4% (13.6% to 15.0%) | 26.0% (25.2% to 26.9%) | 43.8% (42.9% to 44.8%) |
| GBM + Google | 16.7% (16.0% to 17.3%) | 28.9% (28.1% to 29.7%) | 47.5% (46.6% to 48.5%) |
| GBM, same formula without Google | 16.6% (15.9% to 17.2%) | 28.8% (28.0% to 29.6%) | 47.5% (46.6% to 48.3%) |
| GBM, tables only | 16.3% (15.6% to 16.9%) | 28.5% (27.6% to 29.3%) | 46.9% (46.0% to 47.8%) |
| GBM told the facts by hand | 16.9% (16.3% to 17.5%) | 29.0% (28.2% to 29.9%) | 47.7% (46.8% to 48.5%) |
| Google, tables only | 14.9% (14.3% to 15.6%) | 26.5% (25.6% to 27.3%) | 44.5% (43.5% to 45.4%) |
| Average of GBM and Google | 16.0% (15.3% to 16.7%) | 27.8% (27.0% to 28.6%) | 46.2% (45.3% to 47.2%) |
| The product's past return rate | 13.1% (12.4% to 13.8%) | 24.3% (23.6% to 25.2%) | 42.8% (41.9% to 43.8%) |
| True odds (the ceiling) | 25.1% (24.6% to 25.6%) | 39.1% (38.5% to 39.8%) | 56.7% (56.0% to 57.3%) |

## Twin orders: 2,060, of 2,060 customers

25.6% (23.9% to 27.3%) came back. Saying that of every order would give a log loss of 0.569 (0.550 to 0.587).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.538 (0.510 to 0.563) | 0.647 (0.620 to 0.672) | 0.576 (0.545 to 0.606) | 8.7 (8.3 to 9.2) | -8.6 (-9.0 to -8.2) |
| GBM | 0.670 (0.648 to 0.691) | 0.686 (0.660 to 0.711) | 0.543 (0.516 to 0.573) | 6.9 (6.5 to 7.3) | -6.9 (-7.3 to -6.5) |
| Google | 0.660 (0.638 to 0.682) | 0.671 (0.645 to 0.697) | 0.604 (0.578 to 0.628) | 8.7 (8.1 to 9.7) | +8.6 (+7.6 to +9.5) |
| GBM + Google | 0.707 (0.687 to 0.727) | 0.697 (0.671 to 0.722) | 0.535 (0.509 to 0.563) | 6.4 (5.9 to 6.8) | -6.4 (-6.8 to -5.9) |
| GBM, same formula without Google | 0.670 (0.648 to 0.691) | 0.686 (0.660 to 0.711) | 0.545 (0.518 to 0.574) | 7.2 (6.8 to 7.7) | -7.2 (-7.7 to -6.8) |
| GBM, tables only | 0.543 (0.515 to 0.569) | 0.643 (0.616 to 0.668) | 0.578 (0.548 to 0.610) | 8.9 (8.5 to 9.4) | -8.9 (-9.3 to -8.5) |
| GBM told the facts by hand | 0.795 (0.778 to 0.810) | 0.728 (0.702 to 0.752) | 0.505 (0.483 to 0.530) | 1.8 (1.3 to 2.2) | -1.7 (-2.1 to -1.3) |
| Google, tables only | 0.524 (0.497 to 0.551) | 0.637 (0.609 to 0.662) | 0.578 (0.549 to 0.610) | 7.6 (7.0 to 8.2) | -6.9 (-7.4 to -6.4) |
| Average of GBM and Google | 0.712 (0.691 to 0.731) | 0.690 (0.664 to 0.716) | 0.526 (0.504 to 0.549) | 2.8 (2.2 to 3.4) | +0.8 (+0.2 to +1.4) |
| The product's past return rate | 0.492 (0.465 to 0.519) | 0.628 (0.601 to 0.653) | 0.584 (0.553 to 0.616) | 9.1 (8.6 to 9.5) | -9.1 (-9.5 to -8.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.785 (0.762 to 0.808) | 0.466 (0.444 to 0.491) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.132 (-0.147 to -0.119) | -0.040 (-0.051 to -0.028) | +0.032 (+0.026 to +0.039) |
| Regression minus Google | -0.123 (-0.153 to -0.094) | -0.024 (-0.052 to +0.001) | -0.028 (-0.059 to +0.003) |
| Regression minus GBM + Google | -0.170 (-0.185 to -0.155) | -0.050 (-0.064 to -0.037) | +0.040 (+0.033 to +0.048) |
| GBM minus Google | +0.010 (-0.016 to +0.034) | +0.015 (-0.010 to +0.038) | -0.060 (-0.088 to -0.032) |
| GBM minus GBM + Google | -0.037 (-0.042 to -0.033) | -0.011 (-0.015 to -0.006) | +0.008 (+0.006 to +0.011) |
| Google minus GBM + Google | -0.047 (-0.069 to -0.024) | -0.026 (-0.045 to -0.004) | +0.068 (+0.042 to +0.094) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.5% (7.9% to 9.7%) | 17.6% (16.4% to 18.6%) | 31.4% (30.1% to 32.9%) |
| GBM | 10.1% (9.3% to 10.9%) | 19.7% (18.6% to 20.8%) | 35.9% (34.6% to 37.0%) |
| Google | 8.4% (7.7% to 9.1%) | 17.2% (16.2% to 18.2%) | 32.3% (31.1% to 33.6%) |
| GBM + Google | 10.6% (9.7% to 11.3%) | 20.0% (19.0% to 21.1%) | 36.8% (35.5% to 37.9%) |
| GBM, same formula without Google | 10.1% (9.3% to 10.9%) | 19.7% (18.6% to 20.8%) | 35.9% (34.6% to 37.0%) |
| GBM, tables only | 8.6% (7.8% to 9.4%) | 17.1% (16.1% to 18.3%) | 31.9% (30.6% to 33.3%) |
| GBM told the facts by hand | 11.9% (11.3% to 12.5%) | 22.7% (21.8% to 23.6%) | 39.7% (38.6% to 40.8%) |
| Google, tables only | 8.4% (7.6% to 9.3%) | 16.8% (15.8% to 18.1%) | 31.8% (30.4% to 33.1%) |
| Average of GBM and Google | 11.1% (10.4% to 11.8%) | 19.7% (18.9% to 20.9%) | 34.4% (33.2% to 35.7%) |
| The product's past return rate | 8.6% (8.1% to 9.2%) | 16.6% (15.8% to 17.3%) | 30.1% (29.2% to 31.3%) |
| True odds (the ceiling) | 14.7% (14.3% to 15.1%) | 26.7% (26.1% to 27.3%) | 46.3% (45.4% to 47.1%) |

## Twins: 1,030 pairs, 812 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 812 | All pairs, 1,030 | The other customer told something that is no problem with this product, 521 | The other customer told only of something that is over, and said so, 144 | The other customer told only of somebody else's problem, 147 | The other customer told nothing on the subject, 218 |
|---|---|---|---|---|---|---|
| Regression | 53.2% (49.8% to 56.6%) | 50.7% (47.6% to 53.7%) | 51.8% (47.4% to 56.4%) | 53.5% (45.1% to 61.8%) | 57.8% (49.7% to 65.5%) | 41.3% (34.8% to 48.6%) |
| GBM | 77.7% (74.7% to 80.5%) | 74.3% (71.5% to 77.1%) | 75.6% (71.8% to 79.3%) | 81.2% (74.1% to 87.5%) | 81.6% (74.6% to 87.8%) | 61.5% (54.9% to 67.9%) |
| Google | 86.1% (83.5% to 88.4%) | 85.8% (83.6% to 88.0%) | 84.1% (80.7% to 87.5%) | 91.7% (86.0% to 95.8%) | 87.8% (81.5% to 92.5%) | 84.9% (79.5% to 89.5%) |
| GBM + Google | 85.2% (82.6% to 87.7%) | 82.9% (80.5% to 85.2%) | 83.7% (80.3% to 87.0%) | 86.8% (80.3% to 92.4%) | 89.1% (83.0% to 93.9%) | 74.3% (68.1% to 79.8%) |
| GBM, same formula without Google | 77.7% (74.7% to 80.5%) | 74.3% (71.5% to 77.1%) | 75.6% (71.8% to 79.3%) | 81.2% (74.1% to 87.5%) | 81.6% (74.6% to 87.8%) | 61.5% (54.9% to 67.9%) |
| GBM, tables only | 53.3% (49.9% to 56.8%) | 50.1% (46.9% to 53.2%) | 50.3% (46.0% to 54.7%) | 57.6% (49.5% to 66.0%) | 59.9% (51.7% to 67.4%) | 38.1% (31.6% to 45.0%) |
| GBM told the facts by hand | 93.3% (91.4% to 95.0%) | 93.5% (91.8% to 95.0%) | 96.5% (94.6% to 98.1%) | 77.1% (69.6% to 83.3%) | 98.0% (94.2% to 100.0%) | 94.0% (90.1% to 96.8%) |
| Google, tables only | 53.9% (50.4% to 57.4%) | 51.8% (48.7% to 54.9%) | 50.5% (46.2% to 54.9%) | 61.8% (53.7% to 69.4%) | 58.5% (49.7% to 66.1%) | 44.0% (37.2% to 50.9%) |
| Average of GBM and Google | 87.9% (85.5% to 90.1%) | 87.1% (84.9% to 89.1%) | 86.0% (82.7% to 89.1%) | 92.4% (86.8% to 96.5%) | 90.5% (84.7% to 94.6%) | 83.9% (78.5% to 88.5%) |
| The product's past return rate | 50.0% (46.6% to 53.4%) | 50.0% (46.9% to 53.0%) | 50.0% (45.7% to 54.3%) | 50.0% (41.9% to 58.1%) | 50.0% (42.0% to 58.0%) | 50.0% (43.4% to 56.6%) |
| True odds (the ceiling) | 98.2% (97.0% to 99.0%) | 98.2% (97.2% to 98.9%) | 98.5% (97.0% to 99.4%) | 99.3% (96.2% to 100.0%) | 95.9% (91.4% to 98.6%) | 98.6% (96.0% to 100.0%) |
| Google, no photos | 82.6% (79.9% to 85.2%) | 81.8% (79.3% to 84.0%) | 80.0% (76.4% to 83.7%) | 90.3% (84.3% to 95.1%) | 84.4% (77.6% to 89.8%) | 78.4% (72.5% to 83.5%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.7% to 53.5%) | 50.1% (47.1% to 53.2%) |
| More returns refused | 49.9% (46.5% to 53.4%) | 50.0% (47.0% to 53.1%) |
| More text by the customer | 50.1% (46.6% to 53.5%) | 50.0% (46.9% to 53.0%) |
| More conversations | 49.6% (46.1% to 53.0%) | 49.4% (46.4% to 52.5%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 229 | 0.69 (0.60 to 0.77) | 0.72 (0.63 to 0.79) | 0.35 (0.21 to 0.48) | 0.74 (0.65 to 0.80) |
| Runs into something told in words only | 191 | 0.69 (0.57 to 0.78) | 0.70 (0.59 to 0.79) | 0.30 (0.14 to 0.45) | 0.71 (0.61 to 0.80) |
| Runs into something told by photo only (few) | 7 | 0.46 | 0.36 | 0.18 | 0.36 |
| Runs into something told in words and by photo (few) | 31 | 0.69 (0.40 to 0.87) | 0.76 (0.53 to 0.90) | 0.59 (0.28 to 0.77) | 0.77 (0.57 to 0.89) |
| Runs into something never told | 306 | 0.76 (0.70 to 0.81) | 0.76 (0.70 to 0.81) | 0.69 (0.62 to 0.75) | 0.76 (0.70 to 0.81) |
| Runs into nothing | 11,270 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 990 | 0.85 (0.83 to 0.87) | 0.85 (0.83 to 0.88) | 0.72 (0.69 to 0.76) | 0.85 (0.82 to 0.87) |
| Last contact by email | 4,198 | 0.83 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 2,912 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by phone | 4,695 | 0.84 (0.83 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| 1 conversation | 2,006 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 3,189 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,391 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 3,219 | 0.86 (0.85 to 0.87) | 0.87 (0.86 to 0.88) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.88) |
| Was denied a return before | 2,392 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.84 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 51 | 0.65 (0.41 to 0.80) | 0.75 (0.54 to 0.87) | 0.58 (0.33 to 0.75) | 0.74 (0.53 to 0.87) |
| Never denied a return | 9,413 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,434 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 23 | 0.73 (0.30 to 0.92) | 0.82 (0.49 to 0.95) | 0.84 (0.56 to 0.96) | 0.83 (0.51 to 0.95) |
| No approved return left unsent | 9,371 | 0.83 (0.82 to 0.84) | 0.83 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.83 to 0.84) |
| Customer for less than a year | 1,512 | 0.77 (0.74 to 0.79) | 0.77 (0.74 to 0.80) | 0.72 (0.69 to 0.75) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 10,293 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 728 | 0.69 (0.64 to 0.73) | 0.72 (0.67 to 0.76) | 0.60 (0.55 to 0.65) | 0.72 (0.67 to 0.75) |
| On sale for 3 months or more | 11,077 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 7,247 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.81 to 0.84) |
| At least one photo | 4,558 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 955 | 75.0% (72.0% to 78.0%) | 779 | 87.5% (85.0% to 89.7%) | 81.1% (78.2% to 83.8%) |
| told by photo only | 217 | 45.2% (38.7% to 51.8%) | 211 | 77.7% (71.6% to 83.4%) | 47.4% (40.8% to 54.5%) |
| told in words and by photo | 70 | 81.4% (70.8% to 89.6%) | 40 | 95.0% (83.5% to 100.0%) | 82.5% (68.0% to 92.5%) |
| never told | 298 | 1.7% (0.3% to 3.9%) | 0 | - | - |
| told less than 3 months ago | 82 | 67.1% (55.9% to 77.1%) | 45 | 95.6% (85.2% to 100.0%) | 75.6% (61.3% to 86.7%) |
| told 3 to 12 months ago | 283 | 71.7% (65.8% to 77.2%) | 231 | 88.7% (84.0% to 93.1%) | 71.9% (65.7% to 77.5%) |
| told 1 to 2 years ago | 270 | 70.0% (64.3% to 75.3%) | 229 | 85.2% (80.0% to 90.0%) | 78.6% (72.8% to 83.4%) |
| told more than 2 years ago | 607 | 69.8% (66.1% to 73.6%) | 525 | 84.0% (80.6% to 86.9%) | 73.3% (69.3% to 76.9%) |
| told by email | 493 | 68.0% (63.6% to 72.1%) | 421 | 85.3% (81.6% to 88.4%) | 70.8% (66.3% to 75.1%) |
| told by chat | 341 | 65.7% (60.4% to 70.8%) | 275 | 84.7% (80.0% to 89.1%) | 70.9% (65.3% to 76.0%) |
| told by phone | 408 | 76.5% (72.1% to 80.5%) | 334 | 87.4% (83.4% to 90.7%) | 81.4% (76.9% to 85.6%) |
| told no fact while being denied a return | 1,179 | 69.8% (67.1% to 72.6%) | 977 | 86.1% (83.8% to 88.2%) | 74.1% (71.3% to 76.9%) |
| told a fact while being denied a return | 63 | 76.2% (64.3% to 85.9%) | 53 | 81.1% (68.6% to 90.6%) | 77.4% (64.5% to 88.7%) |
| told no fact about a return approved but never sent | 1,220 | 70.2% (67.6% to 72.8%) | 1,014 | 86.3% (84.0% to 88.4%) | 74.2% (71.3% to 76.8%) |
| told a fact about a return approved but never sent (few) | 22 | 63.6% (42.4% to 82.6%) | 16 | 56.2% (31.2% to 81.2%) | 81.2% (57.0% to 100.0%) |
| 1 conversation | 199 | 75.9% (69.3% to 81.8%) | 179 | 88.8% (83.4% to 93.3%) | 80.5% (74.0% to 86.0%) |
| 2 or 3 conversations | 392 | 72.5% (67.8% to 76.7%) | 355 | 83.9% (79.8% to 87.6%) | 73.2% (68.4% to 78.0%) |
| 4 to 7 conversations | 396 | 68.4% (63.7% to 72.8%) | 325 | 86.8% (82.7% to 90.2%) | 76.0% (71.1% to 80.9%) |
| 8 or more conversations | 255 | 64.7% (58.1% to 70.6%) | 171 | 84.8% (78.6% to 90.1%) | 66.7% (59.3% to 73.7%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 97 | 8.2% (3.1% to 15.5%) | 50 | 64.0% (50.0% to 76.0%) | 84.0% (71.5% to 92.0%) | 197 | 1.0% (0.0% to 5.5%) |
| petite | 78 | 64.1% (53.0% to 74.4%) | 57 | 84.2% (72.6% to 93.0%) | 64.9% (51.9% to 77.2%) | 104 | 8.6% (3.7% to 15.8%) |
| tall | 78 | 64.1% (52.4% to 75.3%) | 49 | 81.6% (68.6% to 91.8%) | 73.5% (59.7% to 85.7%) | 67 | 3.0% (0.0% to 10.3%) |
| iphone_home | 62 | 79.0% (67.4% to 88.7%) | 54 | 87.0% (75.6% to 94.5%) | 96.3% (87.5% to 100.0%) | 104 | 1.0% (0.0% to 5.2%) |
| hates_assembly | 58 | 53.4% (40.8% to 65.7%) | 56 | 75.0% (62.3% to 85.7%) | 66.1% (53.0% to 78.6%) | 24 | 0.0% (0.0% to 13.8%) |
| android_home | 57 | 84.2% (72.6% to 93.0%) | 51 | 94.1% (84.1% to 100.0%) | 98.0% (89.7% to 100.0%) | 69 | 0.0% (0.0% to 5.5%) |
| hates_synthetics | 57 | 75.4% (62.9% to 86.2%) | 47 | 91.5% (80.1% to 97.9%) | 87.2% (74.8% to 95.7%) | 137 | 3.6% (0.8% to 8.3%) |
| wool_itch | 48 | 93.8% (83.2% to 100.0%) | 34 | 94.1% (80.9% to 100.0%) | 55.9% (38.2% to 73.5%) | 102 | 2.0% (0.0% to 6.9%) |
| no_apps | 47 | 93.6% (82.8% to 100.0%) | 47 | 97.9% (88.9% to 100.0%) | 97.9% (88.9% to 100.0%) | 33 | 3.0% (0.0% to 15.3%) |
| wide_feet | 46 | 100.0% (92.0% to 100.0%) | 35 | 91.4% (77.6% to 100.0%) | 60.0% (42.9% to 77.1%) | 53 | 9.4% (1.9% to 20.4%) |
| tiny_counter | 42 | 59.5% (44.5% to 73.8%) | 40 | 75.0% (59.8% to 87.5%) | 65.0% (49.5% to 80.0%) | 48 | 2.1% (0.0% to 10.9%) |
| partner_vetoes | 38 | 23.7% (10.8% to 39.5%) | 27 | 92.6% (76.6% to 100.0%) | 81.5% (63.3% to 92.7%) | 78 | 0.0% (0.0% to 5.4%) |
| vegan | 36 | 94.4% (81.8% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 61 | 6.6% (1.6% to 15.7%) |
| induction_hob | 34 | 100.0% (89.8% to 100.0%) | 33 | 100.0% (89.6% to 100.0%) | 63.6% (45.5% to 78.8%) | 44 | 2.3% (0.0% to 11.8%) |
| between_sizes | 33 | 63.6% (45.5% to 78.8%) | 29 | 72.4% (54.3% to 86.2%) | 75.9% (57.9% to 89.7%) | 97 | 11.3% (5.1% to 19.8%) |
| helps_parent | 33 | 9.1% (0.0% to 23.6%) | 31 | 61.3% (43.8% to 77.4%) | 51.6% (34.8% to 71.0%) | 58 | 1.7% (0.0% to 9.2%) |
| no_drilling | 32 | 100.0% (89.3% to 100.0%) | 30 | 96.7% (83.3% to 100.0%) | 76.7% (59.1% to 90.0%) | 38 | 0.0% (0.0% to 9.2%) |
| sleeps_hot (few) | 29 | 96.5% (82.8% to 100.0%) | 27 | 96.3% (81.7% to 100.0%) | 77.8% (59.2% to 92.6%) | 20 | 10.0% (0.0% to 30.1%) |
| small_hands (few) | 29 | 75.9% (57.9% to 89.7%) | 28 | 85.7% (68.5% to 96.4%) | 57.1% (39.1% to 75.0%) | 12 | 0.0% (0.0% to 24.2%) |
| low_sugar (few) | 28 | 89.3% (72.8% to 100.0%) | 22 | 100.0% (85.1% to 100.0%) | 68.2% (47.3% to 86.4%) | 30 | 0.0% (0.0% to 12.9%) |
| fragrance_sensitive (few) | 26 | 96.2% (81.1% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 66.7% (42.9% to 85.7%) | 27 | 0.0% (0.0% to 13.8%) |
| no_outdoor_space (few) | 22 | 100.0% (85.1% to 100.0%) | 18 | 94.4% (74.2% to 100.0%) | 83.3% (60.8% to 100.0%) | 29 | 0.0% (0.0% to 11.7%) |
| big_dog (few) | 21 | 90.5% (71.1% to 100.0%) | 19 | 79.0% (56.7% to 94.7%) | 63.2% (41.0% to 84.2%) | 22 | 0.0% (0.0% to 16.8%) |
| no_plastic_food (few) | 21 | 100.0% (84.5% to 100.0%) | 20 | 90.0% (69.9% to 100.0%) | 90.0% (69.9% to 100.0%) | 18 | 0.0% (0.0% to 17.6%) |
| back_injury (few) | 19 | 89.5% (68.6% to 100.0%) | 18 | 83.3% (60.8% to 100.0%) | 55.6% (33.3% to 77.8%) | 30 | 10.0% (0.0% to 25.7%) |
| nickel_allergy (few) | 19 | 94.7% (75.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 58.8% (35.3% to 82.3%) | 14 | 0.0% (0.0% to 21.5%) |
| heavy_chewer (few) | 18 | 77.8% (54.8% to 94.4%) | 18 | 88.9% (67.2% to 100.0%) | 66.7% (43.8% to 88.9%) | 23 | 4.3% (0.0% to 21.0%) |
| picky_cat (few) | 18 | 50.0% (27.8% to 72.2%) | 17 | 76.5% (52.7% to 94.1%) | 82.3% (59.0% to 100.0%) | 17 | 11.8% (0.0% to 35.2%) |
| low_vision (few) | 16 | 75.0% (50.0% to 93.8%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 22 | 0.0% (0.0% to 15.5%) |
| narrow_feet (few) | 16 | 81.2% (56.2% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (26.7% to 80.0%) | 28 | 3.6% (0.0% to 17.7%) |
| small_apartment (few) | 15 | 80.0% (54.8% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 29 | 3.5% (0.0% to 17.2%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 24 | 0.0% (0.0% to 14.3%) |
| one_event (few) | 14 | 14.3% (0.0% to 39.9%) | 14 | 78.6% (52.4% to 100.0%) | 42.9% (21.4% to 71.4%) | 30 | 0.0% (0.0% to 12.9%) |
| old_wiring (few) | 13 | 38.5% (15.4% to 64.5%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 19 | 21.1% (5.3% to 43.3%) |
| noise_sensitive (few) | 10 | 80.0% (49.0% to 100.0%) | 9 | 88.9% | 66.7% | 17 | 0.0% (0.0% to 19.4%) |
| weak_wifi (few) | 10 | 80.0% (49.0% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 80.0% (49.0% to 100.0%) | 13 | 7.7% (0.0% to 33.3%) |
| mouthing_toddler (few) | 8 | 50.0% | 8 | 62.5% | 75.0% | 19 | 0.0% (0.0% to 19.4%) |
| big_head (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 4 | 0.0% |
| no_caffeine (few) | 6 | 83.3% | 5 | 60.0% | 80.0% | 8 | 0.0% |
| narrow_stairs (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 9 | 33.3% |
| old_tv (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 12 | 0.0% (0.0% to 24.2%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 4 | 25.0% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 11 | 9.1% (0.0% to 37.7%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 10 | 0.0% (0.0% to 27.8%) |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 11,206 | 212 | 0.939 (0.921 to 0.955) | 58.5% (51.1% to 65.5%) | 1.1% (0.9% to 1.3%) |
| twins | 2,060 | 1,030 | 0.931 (0.920 to 0.941) | 72.5% (69.7% to 75.2%) | 2.8% (1.9% to 4.0%) |

### What the photos add

Everyday orders with a photo in view, 4,557: ranking score 0.764 (0.749 to 0.779) with photos, 0.775 (0.760 to 0.789) without, difference -0.011 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 779 | 87.5% (85.0% to 89.7%) | 87.4% (84.9% to 89.6%) | +0.1 (-0.6 to +0.9) |
| told by photo only | 211 | 77.7% (71.6% to 83.0%) | 58.3% (51.5% to 64.9%) | +19.4 (+13.4 to +25.3) |
| told in words and by photo | 40 | 95.0% (83.5% to 100.0%) | 95.0% (83.5% to 100.0%) | +0.0 (-10.3 to +10.3) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 291 | 218 | +0.02 (-0.07 to +0.12) | -0.01 (-0.09 to +0.07) | -0.05 (-0.13 to +0.02) |
| twins, over or somebody else's, against all others | 291 | 739 | -0.06 (-0.13 to +0.01) | -0.07 (-0.14 to -0.01) | -0.11 (-0.17 to -0.06) |
| twins, over | 144 | 218 | -0.02 (-0.13 to +0.09) | +0.02 (-0.07 to +0.11) | -0.06 (-0.14 to +0.03) |
| twins, somebody else's | 147 | 218 | +0.07 (-0.04 to +0.18) | -0.04 (-0.13 to +0.05) | -0.05 (-0.14 to +0.04) |
| twins, no problem with this product | 521 | 218 | +0.12 (+0.04 to +0.20) | +0.09 (+0.01 to +0.17) | +0.08 (+0.01 to +0.17) |
| everyday, any | 919 | 9777 | +0.09 (+0.04 to +0.14) | +0.03 (-0.02 to +0.07) | +0.03 (-0.01 to +0.07) |
| everyday, over | 39 | 9777 | +0.10 (-0.08 to +0.30) | +0.17 (+0.04 to +0.31) | +0.14 (+0.03 to +0.26) |
| everyday, no problem with this product | 884 | 9777 | +0.09 (+0.04 to +0.14) | +0.02 (-0.02 to +0.06) | +0.03 (-0.01 to +0.07) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 13,867 | 0 | 0 | 96,637,520 | 5,319 | 41,527 | 0.63 |
| test | tables | 13,867 | 0 | 0 | 57,842,079 | 3,315 | 25,240 | 0.48 |
| test | no_photos | 5,375 | 0 | 0 | 49,040,435 | 7,842 | 39,887 | 0.58 |
| past | messy | 7,101 | 0 | 0 | 30,197,806 | 3,190 | 29,529 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KVN5B3MJAZW | TV Stand for up to 65 in, Storage Cabinets | 24% | 28% | 46% | 30% | 36% | no |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 30% | 71% | yes |
| Twins: told something that is no problem with this product | KHN3H8VNR2B | Women's Chunky Open-Front Cardigan | 13% | 13% | 19% | 13% | 11% | no |
| Twins: told only old news or somebody else's problem | K6QR59BDR3J | Suction-Free Bath Grab Bars, 2-Pack | 8% | 6% | 15% | 6% | 4% | no |
| Twins: told nothing on the subject | KQEYN5D5CFW | Nonstick Griddle Pan, 11 in | 15% | 17% | 15% | 16% | 8% | no |
| Everyday: runs into something told in words | K4M6RG9JAT5 | Men's Shawl Collar Tuxedo Jacket | 44% | 42% | 42% | 41% | 82% | no |
| Everyday: runs into something a photo showed | KBSWX529BQV | Women's Fine Merino Turtleneck | 17% | 20% | 40% | 20% | 18% | no |
| Everyday: runs into something never told | KDDJ4RQEK6Z | Low-Top Canvas Sneakers | 20% | 20% | 25% | 20% | 88% | no |
| Everyday: a false lead | K2ZX43ZBZRD | Men's Corduroy Overshirt | 15% | 13% | 13% | 13% | 6% | no |
| Everyday: runs into nothing and came back | KPD6CDRZ9DS | Hungarian Goose Down Comforter, Queen | 16% | 19% | 20% | 19% | 87% | yes |
| Everyday: runs into nothing and was kept | KY7EBSJA4CF | Smart Indoor Trainer, Direct Drive | 13% | 11% | 11% | 11% | 7% | no |
| All test orders: the customer told a fact while being denied a return | KART745TNSY | Petite Wrap Dress, 3/4 Sleeve | 27% | 28% | 28% | 26% | 10% | no |
