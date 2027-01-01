# Report: live-test

> **PROVISIONAL: 14,596 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 7,481 of 9,410 past orders.**

Made 2027-01-01 23:30 UTC from 14,596 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.088 to -0.075), n = 12,426 of 4,178 customers<br>What M1 can show is limited: 243 of these orders (2.0% (1.7% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.011 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.088 to -0.075), n = 12,426 of 4,178 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to -0.000), n = 12,426 of 4,178 customers<br>With doubt about the formula's weights: -0.001 (-0.005 to +0.003). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.028 to -0.020), n = 12,426 of 4,178 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.0% (83.5% to 88.2%), n = 858<br>Google minus GBM, hard twins: right twins +8.4 (+5.3 to +11.5) points, n = 858<br>Hard pairs whose other customer told of something harmless here, 548: Google 84.1% (80.8% to 87.0%), GBM 75.4% (71.6% to 78.8%).<br>Hard pairs whose other customer told of something over, and said so, 152: Google 91.5% (85.9% to 95.4%), GBM 81.6% (74.7% to 87.5%).<br>Of these, an agent answered that it does not stand in the way, 77: Google 89.6% (80.8% to 96.1%), GBM 74.0% (63.3% to 83.1%).<br>Of these, an agent did not answer that it does not stand in the way, 75: Google 93.3% (85.3% to 98.7%), GBM 89.3% (80.3% to 96.0%).<br>Hard pairs whose other customer told of somebody else's problem, 158: Google 87.3% (81.3% to 92.4%), GBM 81.7% (74.9% to 87.3%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.1 to 3.6) points, n = 12,426 of 4,178 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.1 to +3.6) points, n = 12,426 of 4,178 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.3% (70.9% to 84.6%), n = 143<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 60.8% (52.4% to 68.5%), n = 143<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.5 (+10.5 to +24.5) points, n = 143<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 143 pairs: 78.3% (70.9% to 84.6%) with photos, 60.8% (52.4% to 68.5%) without. The photos move Google from the wrong customer to the right one in 27 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 100 pairs remain without the 43 in which a customer's words describe another view than the picture: 78.0% (68.9% to 86.0%) with photos, 59.0% (49.0% to 68.1%) without. The photos move Google from the wrong customer to the right one in 20 pairs and from the right one to the wrong one in 1.<br>All 156 hard pairs told by photo only: 78.8% (71.8% to 85.3%) with photos, 60.9% (53.1% to 69.2%) without. The photos move Google from the wrong customer to the right one in 30 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.2% (46.3% to 61.8%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.025 (-0.061 to 0.115), n = 227 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 12,426 of 4,178 customers<br>The gain is too small to matter. |

## Everyday orders: 12,426, of 4,178 customers

Orders of one customer are alike, so they tell as much as 6,869 independent orders would about the true odds, and as 10,973 about what came back.

13.8% (13.2% to 14.5%) came back. Saying that of every order would give a log loss of 0.402 (0.390 to 0.413).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.822 to 0.837) | 0.744 (0.732 to 0.756) | 0.354 (0.343 to 0.365) | 0.4 (0.2 to 0.6) | +0.4 (+0.1 to +0.6) |
| GBM | 0.839 (0.831 to 0.846) | 0.749 (0.737 to 0.761) | 0.352 (0.341 to 0.364) | 0.5 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google | 0.757 (0.747 to 0.766) | 0.724 (0.711 to 0.737) | 0.372 (0.361 to 0.383) | 3.4 (3.1 to 3.6) | +3.4 (+3.1 to +3.6) |
| GBM + Google | 0.838 (0.830 to 0.844) | 0.749 (0.737 to 0.761) | 0.352 (0.341 to 0.364) | 0.5 (0.4 to 0.8) | -0.0 (-0.3 to +0.2) |
| GBM, same formula without Google | 0.839 (0.831 to 0.846) | 0.749 (0.737 to 0.761) | 0.352 (0.341 to 0.364) | 0.4 (0.3 to 0.7) | -0.0 (-0.2 to +0.2) |
| GBM, tables only | 0.839 (0.831 to 0.846) | 0.747 (0.735 to 0.759) | 0.353 (0.342 to 0.364) | 0.4 (0.3 to 0.7) | +0.3 (+0.1 to +0.6) |
| GBM told the facts by hand | 0.840 (0.833 to 0.847) | 0.752 (0.740 to 0.764) | 0.351 (0.340 to 0.362) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google, tables only | 0.781 (0.772 to 0.789) | 0.727 (0.714 to 0.740) | 0.363 (0.352 to 0.374) | 1.2 (1.0 to 1.4) | +1.1 (+0.8 to +1.4) |
| Average of GBM and Google | 0.814 (0.805 to 0.821) | 0.741 (0.729 to 0.753) | 0.357 (0.346 to 0.368) | 1.8 (1.5 to 2.1) | +1.8 (+1.5 to +2.1) |
| The product's past return rate | 0.768 (0.757 to 0.777) | 0.721 (0.708 to 0.733) | 0.364 (0.353 to 0.376) | 0.3 (0.2 to 0.6) | +0.2 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.799 to 0.821) | 0.312 (0.301 to 0.323) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.011 to -0.007) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.066 to +0.079) | +0.020 (+0.014 to +0.027) | -0.018 (-0.021 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.010 to -0.005) | -0.004 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.082 (+0.075 to +0.088) | +0.025 (+0.018 to +0.031) | -0.019 (-0.023 to -0.016) |
| GBM minus GBM + Google | +0.001 (+0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.081 (-0.087 to -0.075) | -0.025 (-0.030 to -0.019) | +0.019 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.3% to 16.5%) | 28.2% (27.4% to 29.1%) | 46.6% (45.6% to 47.4%) |
| GBM | 16.6% (15.9% to 17.2%) | 28.8% (28.0% to 29.6%) | 47.4% (46.5% to 48.3%) |
| Google | 14.4% (13.7% to 15.0%) | 26.0% (25.2% to 27.0%) | 43.9% (42.9% to 44.8%) |
| GBM + Google | 16.7% (16.0% to 17.3%) | 28.8% (28.0% to 29.7%) | 47.5% (46.5% to 48.3%) |
| GBM, same formula without Google | 16.6% (15.9% to 17.2%) | 28.8% (28.0% to 29.6%) | 47.4% (46.5% to 48.3%) |
| GBM, tables only | 16.2% (15.5% to 16.9%) | 28.5% (27.7% to 29.3%) | 46.9% (46.0% to 47.8%) |
| GBM told the facts by hand | 17.0% (16.3% to 17.6%) | 29.0% (28.2% to 29.9%) | 47.6% (46.7% to 48.5%) |
| Google, tables only | 14.9% (14.3% to 15.6%) | 26.6% (25.8% to 27.4%) | 44.5% (43.6% to 45.4%) |
| Average of GBM and Google | 16.0% (15.3% to 16.7%) | 27.8% (27.0% to 28.7%) | 46.2% (45.3% to 47.2%) |
| The product's past return rate | 13.1% (12.5% to 13.7%) | 24.3% (23.5% to 25.1%) | 42.9% (42.0% to 43.9%) |
| True odds (the ceiling) | 25.1% (24.6% to 25.6%) | 39.1% (38.4% to 39.8%) | 56.6% (55.9% to 57.3%) |

## Twin orders: 2,170, of 2,170 customers

25.4% (23.6% to 27.1%) came back. Saying that of every order would give a log loss of 0.567 (0.548 to 0.586).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.536 (0.509 to 0.560) | 0.643 (0.617 to 0.668) | 0.575 (0.545 to 0.605) | 8.7 (8.3 to 9.2) | -8.6 (-9.0 to -8.1) |
| GBM | 0.668 (0.647 to 0.688) | 0.684 (0.660 to 0.709) | 0.542 (0.516 to 0.571) | 6.9 (6.4 to 7.3) | -6.9 (-7.3 to -6.4) |
| Google | 0.658 (0.636 to 0.680) | 0.671 (0.646 to 0.694) | 0.601 (0.578 to 0.625) | 8.7 (8.1 to 9.6) | +8.5 (+7.5 to +9.3) |
| GBM + Google | 0.713 (0.693 to 0.731) | 0.697 (0.673 to 0.720) | 0.532 (0.506 to 0.558) | 6.1 (5.6 to 6.5) | -6.1 (-6.5 to -5.6) |
| GBM, same formula without Google | 0.668 (0.647 to 0.688) | 0.684 (0.660 to 0.709) | 0.544 (0.517 to 0.572) | 7.2 (6.8 to 7.6) | -7.2 (-7.6 to -6.8) |
| GBM, tables only | 0.541 (0.514 to 0.565) | 0.640 (0.613 to 0.665) | 0.578 (0.547 to 0.609) | 8.9 (8.5 to 9.4) | -8.9 (-9.3 to -8.4) |
| GBM told the facts by hand | 0.794 (0.778 to 0.808) | 0.726 (0.702 to 0.750) | 0.505 (0.483 to 0.528) | 1.7 (1.3 to 2.2) | -1.7 (-2.1 to -1.2) |
| Google, tables only | 0.522 (0.494 to 0.547) | 0.633 (0.607 to 0.659) | 0.578 (0.548 to 0.609) | 7.6 (7.1 to 8.2) | -6.9 (-7.4 to -6.4) |
| Average of GBM and Google | 0.709 (0.690 to 0.729) | 0.689 (0.665 to 0.712) | 0.525 (0.504 to 0.547) | 2.9 (2.4 to 3.5) | +0.8 (+0.2 to +1.4) |
| The product's past return rate | 0.491 (0.462 to 0.517) | 0.625 (0.598 to 0.650) | 0.584 (0.553 to 0.615) | 9.0 (8.6 to 9.5) | -9.0 (-9.5 to -8.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.784 (0.762 to 0.805) | 0.465 (0.442 to 0.488) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.133 (-0.146 to -0.120) | -0.041 (-0.052 to -0.030) | +0.032 (+0.026 to +0.039) |
| Regression minus Google | -0.122 (-0.151 to -0.095) | -0.027 (-0.054 to -0.002) | -0.027 (-0.056 to +0.003) |
| Regression minus GBM + Google | -0.177 (-0.193 to -0.163) | -0.054 (-0.068 to -0.041) | +0.043 (+0.035 to +0.051) |
| GBM minus Google | +0.011 (-0.015 to +0.034) | +0.013 (-0.010 to +0.035) | -0.059 (-0.085 to -0.032) |
| GBM minus GBM + Google | -0.044 (-0.050 to -0.039) | -0.013 (-0.019 to -0.008) | +0.011 (+0.008 to +0.014) |
| Google minus GBM + Google | -0.055 (-0.076 to -0.034) | -0.027 (-0.044 to -0.007) | +0.070 (+0.046 to +0.094) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.5% (7.9% to 9.6%) | 17.6% (16.4% to 18.6%) | 31.3% (30.1% to 32.6%) |
| GBM | 10.1% (9.3% to 10.9%) | 19.6% (18.6% to 20.7%) | 35.6% (34.2% to 36.8%) |
| Google | 8.4% (7.7% to 9.1%) | 17.2% (16.1% to 18.0%) | 32.1% (31.0% to 33.4%) |
| GBM + Google | 10.8% (10.0% to 11.5%) | 20.2% (19.2% to 21.1%) | 36.7% (35.4% to 37.8%) |
| GBM, same formula without Google | 10.1% (9.3% to 10.9%) | 19.6% (18.6% to 20.7%) | 35.6% (34.2% to 36.8%) |
| GBM, tables only | 8.6% (7.9% to 9.5%) | 17.1% (16.1% to 18.2%) | 31.8% (30.5% to 33.1%) |
| GBM told the facts by hand | 11.9% (11.3% to 12.5%) | 22.6% (21.8% to 23.5%) | 39.6% (38.5% to 40.7%) |
| Google, tables only | 8.4% (7.7% to 9.4%) | 16.8% (15.7% to 17.9%) | 31.8% (30.4% to 33.0%) |
| Average of GBM and Google | 11.0% (10.4% to 11.7%) | 19.6% (18.7% to 20.7%) | 34.2% (33.0% to 35.5%) |
| The product's past return rate | 8.6% (8.1% to 9.1%) | 16.6% (15.9% to 17.3%) | 30.1% (29.2% to 31.2%) |
| True odds (the ceiling) | 14.7% (14.3% to 15.0%) | 26.7% (26.1% to 27.3%) | 46.2% (45.3% to 47.0%) |

## Twins: 1,085 pairs, 858 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 858 | All pairs, 1,085 | The other customer told something that is no problem with this product, 548 | The other customer told only of something that is over, and said so, 152 | The other customer told only of somebody else's problem, 158 | The other customer told nothing on the subject, 227 |
|---|---|---|---|---|---|---|
| Regression | 53.0% (49.6% to 56.4%) | 50.6% (47.6% to 53.6%) | 51.5% (47.3% to 55.7%) | 54.6% (46.7% to 62.5%) | 57.0% (48.7% to 64.6%) | 41.4% (35.2% to 47.9%) |
| GBM | 77.6% (74.7% to 80.4%) | 74.3% (71.6% to 76.9%) | 75.4% (71.6% to 78.8%) | 81.6% (74.7% to 87.5%) | 81.7% (74.7% to 87.3%) | 61.7% (55.2% to 67.8%) |
| Google | 86.0% (83.5% to 88.2%) | 85.8% (83.6% to 87.8%) | 84.1% (80.8% to 87.0%) | 91.5% (85.9% to 95.4%) | 87.3% (81.3% to 92.4%) | 85.0% (79.8% to 89.4%) |
| GBM + Google | 85.9% (83.4% to 88.2%) | 84.2% (81.8% to 86.4%) | 84.1% (80.8% to 87.2%) | 88.2% (82.1% to 92.8%) | 89.9% (84.2% to 94.3%) | 77.5% (71.7% to 82.8%) |
| GBM, same formula without Google | 77.6% (74.7% to 80.4%) | 74.3% (71.6% to 76.9%) | 75.4% (71.6% to 78.8%) | 81.6% (74.7% to 87.5%) | 81.7% (74.7% to 87.3%) | 61.7% (55.2% to 67.8%) |
| GBM, tables only | 53.4% (50.0% to 56.8%) | 50.2% (47.3% to 53.2%) | 50.4% (46.2% to 54.5%) | 57.9% (50.0% to 65.8%) | 59.5% (51.3% to 67.1%) | 38.3% (32.2% to 44.8%) |
| GBM told the facts by hand | 93.6% (91.8% to 95.2%) | 93.7% (92.1% to 95.1%) | 96.7% (94.9% to 98.2%) | 77.6% (70.4% to 84.2%) | 98.1% (94.6% to 100.0%) | 94.3% (90.5% to 96.9%) |
| Google, tables only | 53.6% (50.0% to 57.0%) | 51.5% (48.5% to 54.5%) | 50.2% (45.8% to 54.6%) | 61.8% (53.9% to 69.7%) | 57.6% (49.8% to 65.2%) | 43.6% (37.3% to 50.2%) |
| Average of GBM and Google | 88.0% (85.7% to 90.1%) | 87.2% (85.1% to 89.1%) | 86.1% (83.0% to 89.0%) | 92.1% (86.7% to 96.0%) | 90.5% (84.9% to 94.9%) | 84.1% (78.8% to 88.5%) |
| The product's past return rate | 50.0% (46.7% to 53.3%) | 50.0% (47.0% to 53.0%) | 50.0% (45.8% to 54.2%) | 50.0% (42.1% to 57.9%) | 50.0% (42.3% to 57.7%) | 50.0% (43.5% to 56.5%) |
| True odds (the ceiling) | 98.0% (96.9% to 99.0%) | 98.2% (97.2% to 98.9%) | 98.4% (96.9% to 99.3%) | 99.3% (96.4% to 100.0%) | 95.6% (91.1% to 98.1%) | 98.7% (96.2% to 100.0%) |
| Google, no photos | 82.6% (80.0% to 85.1%) | 81.8% (79.4% to 84.1%) | 80.1% (76.6% to 83.2%) | 90.1% (84.4% to 94.7%) | 84.2% (77.7% to 89.9%) | 78.8% (73.1% to 83.7%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.8% to 53.4%) | 50.1% (47.2% to 53.1%) |
| More returns refused | 49.9% (46.6% to 53.3%) | 50.0% (47.1% to 53.0%) |
| More text by the customer | 50.3% (46.9% to 53.6%) | 50.2% (47.2% to 53.3%) |
| More conversations | 49.4% (46.0% to 52.7%) | 49.3% (46.3% to 52.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 243 | 0.68 (0.59 to 0.76) | 0.71 (0.62 to 0.78) | 0.34 (0.20 to 0.46) | 0.72 (0.64 to 0.79) |
| Runs into something told in words only | 200 | 0.68 (0.57 to 0.77) | 0.69 (0.58 to 0.77) | 0.30 (0.16 to 0.44) | 0.70 (0.59 to 0.78) |
| Runs into something told by photo only (few) | 8 | 0.62 | 0.55 | 0.26 | 0.55 |
| Runs into something told in words and by photo (few) | 35 | 0.65 (0.38 to 0.83) | 0.71 (0.46 to 0.86) | 0.49 (0.20 to 0.70) | 0.72 (0.47 to 0.87) |
| Runs into something never told | 314 | 0.76 (0.69 to 0.81) | 0.76 (0.69 to 0.82) | 0.69 (0.61 to 0.76) | 0.76 (0.69 to 0.81) |
| Runs into nothing | 11,869 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 1,035 | 0.85 (0.83 to 0.88) | 0.85 (0.83 to 0.88) | 0.72 (0.68 to 0.76) | 0.85 (0.82 to 0.87) |
| Last contact by email | 4,400 | 0.83 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 3,080 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by phone | 4,946 | 0.84 (0.83 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.78) | 0.84 (0.83 to 0.86) |
| 1 conversation | 2,124 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 3,355 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,580 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 3,367 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.88) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.88) |
| Was denied a return before | 2,499 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.74 (0.72 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return | 52 | 0.67 (0.43 to 0.80) | 0.76 (0.56 to 0.87) | 0.58 (0.33 to 0.74) | 0.76 (0.55 to 0.87) |
| Never denied a return | 9,927 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.84) |
| Had an approved return that was never sent | 2,545 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.87) | 0.78 (0.76 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 23 | 0.73 (0.30 to 0.92) | 0.82 (0.49 to 0.95) | 0.84 (0.56 to 0.96) | 0.83 (0.52 to 0.97) |
| No approved return left unsent | 9,881 | 0.83 (0.82 to 0.84) | 0.83 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.83 to 0.84) |
| Customer for less than a year | 1,594 | 0.76 (0.74 to 0.79) | 0.77 (0.74 to 0.79) | 0.72 (0.69 to 0.74) | 0.77 (0.74 to 0.79) |
| Customer for a year or more | 10,832 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 766 | 0.69 (0.65 to 0.73) | 0.72 (0.68 to 0.76) | 0.60 (0.55 to 0.65) | 0.71 (0.67 to 0.75) |
| On sale for 3 months or more | 11,660 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 7,639 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.76) | 0.83 (0.81 to 0.84) |
| At least one photo | 4,787 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 1,008 | 74.7% (71.8% to 77.5%) | 825 | 87.5% (85.1% to 89.6%) | 81.0% (78.1% to 83.8%) |
| told by photo only | 225 | 45.3% (39.0% to 52.0%) | 218 | 77.5% (71.5% to 83.0%) | 47.7% (41.2% to 54.3%) |
| told in words and by photo | 76 | 81.6% (71.4% to 89.5%) | 42 | 95.2% (84.2% to 100.0%) | 81.0% (66.7% to 92.9%) |
| never told | 306 | 1.6% (0.3% to 3.8%) | 0 | - | - |
| told less than 3 months ago | 90 | 65.6% (55.2% to 75.8%) | 48 | 93.8% (83.2% to 100.0%) | 77.1% (63.5% to 87.5%) |
| told 3 to 12 months ago | 297 | 71.7% (66.0% to 76.8%) | 244 | 88.9% (84.4% to 92.6%) | 73.0% (67.0% to 78.7%) |
| told 1 to 2 years ago | 285 | 69.8% (64.0% to 75.3%) | 241 | 85.1% (80.0% to 89.6%) | 78.4% (72.8% to 83.4%) |
| told more than 2 years ago | 637 | 70.0% (66.3% to 73.5%) | 552 | 84.1% (80.8% to 87.1%) | 72.8% (69.0% to 76.6%) |
| told by email | 522 | 68.2% (64.0% to 72.1%) | 445 | 85.4% (81.8% to 88.5%) | 70.8% (66.3% to 75.3%) |
| told by chat | 352 | 65.9% (60.7% to 71.0%) | 284 | 84.5% (79.8% to 88.7%) | 71.1% (65.6% to 76.1%) |
| told by phone | 435 | 75.6% (71.2% to 79.7%) | 356 | 87.4% (83.5% to 90.7%) | 81.2% (76.8% to 85.1%) |
| told no fact while being denied a return | 1,245 | 69.7% (67.0% to 72.3%) | 1,031 | 86.1% (83.9% to 88.2%) | 74.2% (71.4% to 77.0%) |
| told a fact while being denied a return | 64 | 76.6% (64.8% to 86.4%) | 54 | 79.6% (67.1% to 90.7%) | 75.9% (63.0% to 87.0%) |
| told no fact about a return approved but never sent | 1,287 | 70.2% (67.5% to 72.9%) | 1,069 | 86.2% (84.0% to 88.3%) | 74.2% (71.5% to 76.8%) |
| told a fact about a return approved but never sent (few) | 22 | 63.6% (42.4% to 82.6%) | 16 | 56.2% (31.2% to 81.2%) | 81.2% (57.0% to 100.0%) |
| 1 conversation | 207 | 76.3% (70.0% to 82.0%) | 187 | 88.8% (83.4% to 93.0%) | 81.3% (75.1% to 87.2%) |
| 2 or 3 conversations | 423 | 72.3% (67.8% to 76.4%) | 380 | 83.7% (79.6% to 87.4%) | 73.2% (68.4% to 77.6%) |
| 4 to 7 conversations | 412 | 68.2% (63.5% to 72.5%) | 341 | 87.1% (83.1% to 90.6%) | 75.9% (71.1% to 80.2%) |
| 8 or more conversations | 267 | 64.4% (58.1% to 70.3%) | 177 | 84.8% (78.7% to 89.8%) | 66.1% (58.9% to 72.9%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 100 | 8.0% (3.0% to 15.0%) | 51 | 64.7% (51.0% to 78.4%) | 84.3% (72.0% to 94.1%) | 205 | 1.0% (0.0% to 5.3%) |
| tall | 83 | 62.6% (51.1% to 73.2%) | 52 | 80.8% (68.1% to 90.4%) | 73.1% (59.6% to 84.6%) | 68 | 2.9% (0.0% to 10.1%) |
| petite | 82 | 64.6% (53.6% to 75.0%) | 59 | 84.8% (73.5% to 93.2%) | 66.1% (53.4% to 78.0%) | 111 | 8.1% (3.5% to 14.8%) |
| iphone_home | 68 | 79.4% (68.4% to 88.2%) | 60 | 88.3% (77.8% to 95.0%) | 96.7% (88.6% to 100.0%) | 110 | 0.9% (0.0% to 5.0%) |
| hates_assembly | 61 | 52.5% (40.2% to 65.6%) | 59 | 72.9% (60.4% to 83.0%) | 66.1% (53.4% to 78.0%) | 24 | 0.0% (0.0% to 13.8%) |
| android_home | 60 | 85.0% (73.9% to 93.3%) | 54 | 94.4% (84.9% to 100.0%) | 98.2% (90.2% to 100.0%) | 73 | 0.0% (0.0% to 5.2%) |
| hates_synthetics | 58 | 75.9% (63.5% to 85.0%) | 48 | 89.6% (77.8% to 97.9%) | 85.4% (72.8% to 95.8%) | 143 | 3.5% (0.7% to 7.9%) |
| wool_itch | 52 | 94.2% (84.4% to 100.0%) | 37 | 94.6% (82.3% to 100.0%) | 54.0% (37.8% to 70.3%) | 105 | 1.9% (0.0% to 6.7%) |
| wide_feet | 49 | 100.0% (92.4% to 100.0%) | 37 | 91.9% (78.7% to 100.0%) | 59.5% (43.2% to 75.7%) | 54 | 9.3% (1.9% to 20.0%) |
| no_apps | 48 | 93.8% (83.2% to 100.0%) | 48 | 97.9% (89.1% to 100.0%) | 97.9% (89.1% to 100.0%) | 36 | 2.8% (0.0% to 14.2%) |
| tiny_counter | 45 | 62.2% (47.6% to 75.6%) | 43 | 76.7% (62.3% to 88.4%) | 65.1% (50.2% to 79.1%) | 51 | 2.0% (0.0% to 10.3%) |
| partner_vetoes | 43 | 20.9% (9.5% to 35.5%) | 30 | 93.3% (78.7% to 100.0%) | 80.0% (62.7% to 93.3%) | 86 | 0.0% (0.0% to 5.1%) |
| vegan | 37 | 94.6% (82.3% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 61 | 6.6% (1.6% to 15.7%) |
| helps_parent | 36 | 8.3% (0.0% to 21.8%) | 34 | 58.8% (41.2% to 73.6%) | 55.9% (38.2% to 71.1%) | 61 | 1.6% (0.0% to 8.7%) |
| between_sizes | 34 | 64.7% (47.1% to 79.4%) | 30 | 73.3% (55.5% to 90.0%) | 73.3% (55.5% to 86.7%) | 103 | 12.6% (6.3% to 21.5%) |
| induction_hob | 34 | 100.0% (89.8% to 100.0%) | 33 | 100.0% (89.6% to 100.0%) | 63.6% (45.5% to 78.8%) | 46 | 2.2% (0.0% to 11.3%) |
| no_drilling | 33 | 100.0% (89.6% to 100.0%) | 31 | 96.8% (83.8% to 100.0%) | 77.4% (60.2% to 90.3%) | 44 | 0.0% (0.0% to 8.0%) |
| sleeps_hot | 32 | 96.9% (84.3% to 100.0%) | 30 | 93.3% (78.7% to 100.0%) | 76.7% (59.1% to 90.0%) | 23 | 8.7% (0.0% to 26.8%) |
| small_hands | 31 | 77.4% (60.2% to 90.3%) | 30 | 86.7% (70.3% to 96.7%) | 60.0% (40.0% to 76.7%) | 12 | 0.0% (0.0% to 24.2%) |
| low_sugar | 30 | 90.0% (74.4% to 100.0%) | 24 | 100.0% (86.2% to 100.0%) | 70.8% (50.8% to 87.5%) | 31 | 0.0% (0.0% to 12.9%) |
| fragrance_sensitive (few) | 26 | 96.2% (81.1% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 66.7% (42.9% to 85.7%) | 28 | 0.0% (0.0% to 13.3%) |
| big_dog (few) | 24 | 91.7% (74.1% to 100.0%) | 20 | 80.0% (58.4% to 95.0%) | 65.0% (43.3% to 85.0%) | 22 | 0.0% (0.0% to 16.8%) |
| no_outdoor_space (few) | 22 | 100.0% (85.1% to 100.0%) | 18 | 94.4% (74.2% to 100.0%) | 83.3% (60.8% to 100.0%) | 31 | 0.0% (0.0% to 11.0%) |
| no_plastic_food (few) | 22 | 100.0% (85.1% to 100.0%) | 21 | 90.5% (71.1% to 100.0%) | 90.5% (71.1% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| back_injury (few) | 21 | 90.5% (71.1% to 100.0%) | 20 | 85.0% (64.0% to 100.0%) | 50.0% (29.9% to 70.1%) | 31 | 9.7% (0.0% to 25.0%) |
| picky_cat (few) | 21 | 47.6% (28.3% to 67.6%) | 20 | 80.0% (58.4% to 95.0%) | 85.0% (64.0% to 100.0%) | 18 | 11.1% (0.0% to 33.5%) |
| heavy_chewer (few) | 19 | 79.0% (56.7% to 94.7%) | 19 | 89.5% (68.6% to 100.0%) | 63.2% (36.8% to 84.2%) | 24 | 4.2% (0.0% to 20.2%) |
| nickel_allergy (few) | 19 | 94.7% (75.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 58.8% (35.3% to 82.3%) | 14 | 0.0% (0.0% to 21.5%) |
| low_vision (few) | 16 | 75.0% (50.0% to 93.8%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 22 | 0.0% (0.0% to 15.5%) |
| narrow_feet (few) | 16 | 81.2% (56.2% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (26.7% to 80.0%) | 29 | 3.5% (0.0% to 17.2%) |
| one_event (few) | 15 | 13.3% (0.0% to 37.9%) | 15 | 80.0% (54.8% to 100.0%) | 40.0% (13.3% to 66.7%) | 31 | 0.0% (0.0% to 12.5%) |
| small_apartment (few) | 15 | 80.0% (54.8% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 31 | 3.2% (0.0% to 16.2%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 24 | 0.0% (0.0% to 14.3%) |
| old_wiring (few) | 14 | 42.9% (21.4% to 71.4%) | 14 | 85.7% (60.1% to 100.0%) | 71.4% (42.9% to 92.9%) | 20 | 20.0% (5.0% to 41.6%) |
| noise_sensitive (few) | 10 | 80.0% (49.0% to 100.0%) | 9 | 88.9% | 66.7% | 18 | 0.0% (0.0% to 18.4%) |
| weak_wifi (few) | 10 | 80.0% (49.0% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 80.0% (49.0% to 100.0%) | 13 | 7.7% (0.0% to 33.3%) |
| mouthing_toddler (few) | 9 | 55.6% | 9 | 55.6% | 77.8% | 21 | 0.0% (0.0% to 17.6%) |
| big_head (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 4 | 0.0% |
| no_caffeine (few) | 6 | 83.3% | 5 | 60.0% | 80.0% | 8 | 0.0% |
| narrow_stairs (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 12 | 25.0% (0.0% to 54.5%) |
| old_tv (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 13 | 0.0% (0.0% to 22.8%) |
| latex_allergy (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 4 | 25.0% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 11 | 9.1% (0.0% to 37.7%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 11 | 0.0% (0.0% to 25.9%) |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 11,799 | 224 | 0.939 (0.921 to 0.955) | 58.0% (50.9% to 64.8%) | 1.1% (0.9% to 1.3%) |
| twins | 2,170 | 1,085 | 0.930 (0.918 to 0.940) | 72.5% (69.8% to 75.1%) | 2.8% (1.8% to 3.9%) |

### What the photos add

Everyday orders with a photo in view, 4,787: ranking score 0.765 (0.749 to 0.779) with photos, 0.775 (0.760 to 0.788) without, difference -0.010 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 825 | 87.5% (85.1% to 89.7%) | 87.4% (85.0% to 89.6%) | +0.1 (-0.6 to +0.8) |
| told by photo only | 218 | 77.5% (71.5% to 83.0%) | 58.3% (51.6% to 65.1%) | +19.3 (+13.4 to +25.0) |
| told in words and by photo | 42 | 95.2% (84.2% to 100.0%) | 95.2% (84.2% to 100.0%) | +0.0 (-9.9 to +9.9) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 310 | 227 | +0.02 (-0.06 to +0.11) | -0.02 (-0.09 to +0.06) | -0.06 (-0.13 to +0.02) |
| twins, over or somebody else's, against all others | 310 | 775 | -0.06 (-0.13 to +0.01) | -0.08 (-0.14 to -0.03) | -0.12 (-0.18 to -0.06) |
| twins, over | 152 | 227 | -0.02 (-0.12 to +0.08) | +0.01 (-0.07 to +0.10) | -0.06 (-0.14 to +0.02) |
| twins, somebody else's | 158 | 227 | +0.07 (-0.04 to +0.18) | -0.04 (-0.14 to +0.05) | -0.05 (-0.15 to +0.04) |
| twins, no problem with this product | 548 | 227 | +0.12 (+0.04 to +0.20) | +0.09 (+0.01 to +0.16) | +0.08 (+0.01 to +0.15) |
| everyday, any | 963 | 10306 | +0.09 (+0.03 to +0.14) | +0.03 (-0.01 to +0.07) | +0.03 (-0.00 to +0.07) |
| everyday, over | 42 | 10306 | +0.07 (-0.13 to +0.27) | +0.16 (+0.04 to +0.29) | +0.13 (+0.02 to +0.24) |
| everyday, no problem with this product | 925 | 10306 | +0.09 (+0.04 to +0.14) | +0.03 (-0.01 to +0.07) | +0.03 (-0.01 to +0.07) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 14,596 | 0 | 0 | 101,443,827 | 5,302 | 41,527 | 0.63 |
| test | tables | 14,598 | 0 | 0 | 60,762,780 | 3,310 | 25,240 | 0.48 |
| test | no_photos | 5,635 | 0 | 0 | 51,328,243 | 7,826 | 39,887 | 0.58 |
| past | messy | 7,481 | 0 | 0 | 31,735,010 | 3,187 | 29,529 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KQ8AB7443BE | Indoor Herb Garden Kit with Grow Light | 24% | 21% | 46% | 24% | 46% | yes |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 30% | 71% | yes |
| Twins: told something that is no problem with this product | KCXCGQXJH9B | Fleece Pullover Hoodie | 23% | 22% | 19% | 21% | 9% | no |
| Twins: told only old news or somebody else's problem | KSZPGJ23BCE | GPS Multisport Watch 2, Heart Rate, 16 Day Battery | 19% | 14% | 15% | 14% | 9% | no |
| Twins: told nothing on the subject | KWCE5DM6BXS | Bluetooth Item Trackers for Android, 4-Pack | 13% | 11% | 15% | 11% | 6% | no |
| Everyday: runs into something told in words | K4M6RG9JAT5 | Men's Shawl Collar Tuxedo Jacket | 44% | 42% | 42% | 41% | 82% | no |
| Everyday: runs into something a photo showed | KBSWX529BQV | Women's Fine Merino Turtleneck | 17% | 20% | 40% | 20% | 18% | no |
| Everyday: runs into something never told | KDDJ4RQEK6Z | Low-Top Canvas Sneakers | 20% | 20% | 25% | 20% | 88% | no |
| Everyday: a false lead | KH4ABM2NGHH | Inflatable Paddle Board Package, 10 ft 6 in | 11% | 10% | 13% | 11% | 9% | no |
| Everyday: runs into nothing and came back | K6JGVYNKRGE | Removable Peel-and-Stick Wallpaper, 33 sq ft | 11% | 12% | 20% | 12% | 16% | yes |
| Everyday: runs into nothing and was kept | KY7EBSJA4CF | Smart Indoor Trainer, Direct Drive | 13% | 11% | 11% | 11% | 7% | no |
| All test orders: the customer told a fact while being denied a return | KART745TNSY | Petite Wrap Dress, 3/4 Sleeve | 27% | 28% | 28% | 26% | 10% | no |
