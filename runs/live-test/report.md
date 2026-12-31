# Report: live-test

> **PROVISIONAL: 9,074 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 4,667 of 9,410 past orders.**

Made 2026-12-31 09:26 UTC from 9,074 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.089 to -0.073), n = 7,714 of 3,405 customers<br>What M1 can show is limited: 150 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.089 to -0.073), n = 7,714 of 3,405 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.003 to +0.000), n = 7,714 of 3,405 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.005 to +0.002). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.030 to -0.019), n = 7,714 of 3,405 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.1% (84.0% to 89.9%), n = 536<br>Google minus GBM, hard twins: right twins +8.4 (+4.5 to +12.3) points, n = 536<br>Hard pairs whose other customer told of something harmless here, 352: Google 85.5% (81.5% to 88.9%), GBM 77.6% (72.9% to 81.8%).<br>Hard pairs whose other customer told of something over, and said so, 93: Google 91.4% (83.9% to 96.8%), GBM 80.7% (71.5% to 88.2%).<br>Of these, an agent answered that it does not stand in the way, 50: Google 90.0% (78.6% to 98.0%), GBM 74.0% (60.5% to 86.0%).<br>Of these, an agent did not answer that it does not stand in the way, 43: Google 93.0% (81.4% to 100.0%), GBM 88.4% (75.5% to 97.7%).<br>Hard pairs whose other customer told of somebody else's problem, 91: Google 89.0% (80.9% to 94.5%), GBM 81.3% (72.1% to 89.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.1 to 3.8) points, n = 7,714 of 3,405 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.1 to +3.8) points, n = 7,714 of 3,405 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 80.4% (71.4% to 87.6%), n = 97<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 65.0% (55.0% to 74.2%), n = 97<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +15.5 (+7.7 to +23.7) points, n = 97<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 97 pairs: 80.4% (71.4% to 87.6%) with photos, 65.0% (55.0% to 74.2%) without. The photos move Google from the wrong customer to the right one in 16 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 62 pairs remain without the 35 in which a customer's words describe another view than the picture: 79.0% (67.4% to 88.7%) with photos, 61.3% (48.4% to 72.6%) without. The photos move Google from the wrong customer to the right one in 12 pairs and from the right one to the wrong one in 1.<br>All 107 hard pairs told by photo only: 81.3% (72.9% to 88.8%) with photos, 66.4% (57.0% to 74.8%) without. The photos move Google from the wrong customer to the right one in 17 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.7% (45.2% to 63.8%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.010 (-0.126 to 0.108), n = 144 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.000 (-0.002 to +0.002), n = 7,714 of 3,405 customers<br>The gain is too small to matter. |

## Everyday orders: 7,714, of 3,405 customers

Orders of one customer are alike, so they tell as much as 5,149 independent orders would about the true odds, and as 7,121 about what came back.

14.0% (13.2% to 14.8%) came back. Saying that of every order would give a log loss of 0.406 (0.391 to 0.420).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.828 (0.819 to 0.837) | 0.747 (0.732 to 0.762) | 0.357 (0.343 to 0.370) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM | 0.838 (0.829 to 0.846) | 0.751 (0.735 to 0.766) | 0.355 (0.341 to 0.368) | 0.5 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google | 0.757 (0.745 to 0.768) | 0.725 (0.709 to 0.741) | 0.375 (0.362 to 0.389) | 3.4 (3.1 to 3.8) | +3.4 (+3.1 to +3.8) |
| GBM + Google | 0.837 (0.828 to 0.845) | 0.751 (0.735 to 0.766) | 0.355 (0.342 to 0.368) | 0.6 (0.4 to 0.9) | +0.2 (-0.1 to +0.5) |
| GBM, same formula without Google | 0.838 (0.829 to 0.846) | 0.751 (0.735 to 0.766) | 0.355 (0.341 to 0.369) | 0.6 (0.4 to 0.9) | +0.0 (-0.2 to +0.3) |
| GBM, tables only | 0.838 (0.829 to 0.846) | 0.748 (0.733 to 0.764) | 0.356 (0.342 to 0.370) | 0.4 (0.3 to 0.7) | +0.4 (+0.1 to +0.6) |
| GBM told the facts by hand | 0.839 (0.830 to 0.848) | 0.754 (0.739 to 0.769) | 0.353 (0.339 to 0.366) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google, tables only | 0.781 (0.770 to 0.791) | 0.728 (0.711 to 0.744) | 0.366 (0.352 to 0.380) | 1.2 (1.0 to 1.6) | +1.1 (+0.8 to +1.5) |
| Average of GBM and Google | 0.813 (0.803 to 0.822) | 0.742 (0.726 to 0.758) | 0.360 (0.347 to 0.373) | 1.8 (1.5 to 2.1) | +1.8 (+1.5 to +2.1) |
| The product's past return rate | 0.765 (0.752 to 0.776) | 0.722 (0.706 to 0.737) | 0.368 (0.353 to 0.382) | 0.3 (0.2 to 0.7) | +0.2 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.796 to 0.824) | 0.317 (0.303 to 0.330) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.013 to -0.007) | -0.004 (-0.007 to -0.001) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.071 (+0.063 to +0.079) | +0.022 (+0.014 to +0.030) | -0.018 (-0.023 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.012 to -0.005) | -0.004 (-0.007 to -0.001) | +0.002 (+0.000 to +0.003) |
| GBM minus Google | +0.081 (+0.073 to +0.089) | +0.026 (+0.018 to +0.033) | -0.020 (-0.025 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.003) | -0.000 (-0.002 to +0.001) | -0.000 (-0.001 to +0.001) |
| Google minus GBM + Google | -0.080 (-0.087 to -0.073) | -0.026 (-0.032 to -0.019) | +0.020 (+0.016 to +0.024) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.7% (14.9% to 16.4%) | 28.1% (27.1% to 29.0%) | 46.3% (45.2% to 47.4%) |
| GBM | 16.4% (15.6% to 17.2%) | 28.6% (27.7% to 29.6%) | 47.3% (46.2% to 48.3%) |
| Google | 14.2% (13.5% to 15.0%) | 26.2% (25.1% to 27.2%) | 43.8% (42.7% to 45.0%) |
| GBM + Google | 16.4% (15.6% to 17.2%) | 28.7% (27.7% to 29.6%) | 47.1% (46.1% to 48.2%) |
| GBM, same formula without Google | 16.4% (15.6% to 17.2%) | 28.6% (27.7% to 29.6%) | 47.3% (46.2% to 48.3%) |
| GBM, tables only | 16.1% (15.3% to 16.9%) | 28.2% (27.3% to 29.2%) | 46.8% (45.6% to 47.8%) |
| GBM told the facts by hand | 16.9% (16.1% to 17.7%) | 28.8% (27.9% to 29.9%) | 47.5% (46.4% to 48.5%) |
| Google, tables only | 15.0% (14.2% to 15.7%) | 26.2% (25.3% to 27.3%) | 44.4% (43.3% to 45.6%) |
| Average of GBM and Google | 15.9% (15.1% to 16.6%) | 27.7% (26.7% to 28.7%) | 46.3% (45.2% to 47.4%) |
| The product's past return rate | 13.1% (12.2% to 14.0%) | 24.1% (23.1% to 25.2%) | 42.8% (41.6% to 44.1%) |
| True odds (the ceiling) | 25.0% (24.4% to 25.5%) | 39.1% (38.3% to 39.8%) | 56.6% (55.8% to 57.4%) |

## Twin orders: 1,360, of 1,360 customers

25.1% (23.0% to 27.3%) came back. Saying that of every order would give a log loss of 0.564 (0.541 to 0.587).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.533 (0.500 to 0.568) | 0.627 (0.596 to 0.660) | 0.576 (0.536 to 0.613) | 8.4 (7.9 to 9.1) | -8.4 (-9.0 to -7.8) |
| GBM | 0.666 (0.637 to 0.694) | 0.668 (0.636 to 0.701) | 0.545 (0.509 to 0.580) | 6.7 (6.1 to 7.3) | -6.7 (-7.3 to -6.1) |
| Google | 0.654 (0.625 to 0.680) | 0.667 (0.635 to 0.700) | 0.599 (0.568 to 0.630) | 8.6 (7.8 to 9.9) | +8.5 (+7.3 to +9.7) |
| GBM + Google | 0.729 (0.703 to 0.752) | 0.689 (0.658 to 0.722) | 0.527 (0.495 to 0.559) | 5.0 (4.4 to 5.5) | -5.0 (-5.5 to -4.4) |
| GBM, same formula without Google | 0.666 (0.637 to 0.694) | 0.668 (0.636 to 0.701) | 0.546 (0.510 to 0.581) | 7.1 (6.6 to 7.7) | -7.1 (-7.7 to -6.6) |
| GBM, tables only | 0.539 (0.504 to 0.575) | 0.624 (0.592 to 0.657) | 0.578 (0.538 to 0.617) | 8.8 (8.3 to 9.4) | -8.8 (-9.3 to -8.2) |
| GBM told the facts by hand | 0.791 (0.772 to 0.811) | 0.712 (0.680 to 0.743) | 0.510 (0.481 to 0.539) | 1.5 (0.9 to 2.1) | -1.5 (-2.1 to -0.8) |
| Google, tables only | 0.532 (0.497 to 0.567) | 0.625 (0.592 to 0.657) | 0.575 (0.537 to 0.612) | 7.1 (6.4 to 7.8) | -6.6 (-7.2 to -5.9) |
| Average of GBM and Google | 0.703 (0.675 to 0.726) | 0.683 (0.651 to 0.715) | 0.527 (0.498 to 0.554) | 2.8 (2.1 to 3.5) | +0.9 (+0.1 to +1.7) |
| The product's past return rate | 0.487 (0.451 to 0.519) | 0.608 (0.575 to 0.638) | 0.584 (0.545 to 0.622) | 8.8 (8.2 to 9.4) | -8.8 (-9.4 to -8.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.777 (0.747 to 0.805) | 0.470 (0.440 to 0.499) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.132 (-0.149 to -0.116) | -0.041 (-0.055 to -0.027) | +0.030 (+0.023 to +0.038) |
| Regression minus Google | -0.121 (-0.157 to -0.083) | -0.039 (-0.072 to -0.007) | -0.024 (-0.061 to +0.013) |
| Regression minus GBM + Google | -0.195 (-0.215 to -0.174) | -0.062 (-0.080 to -0.044) | +0.049 (+0.037 to +0.060) |
| GBM minus Google | +0.011 (-0.019 to +0.044) | +0.002 (-0.029 to +0.031) | -0.054 (-0.087 to -0.021) |
| GBM minus GBM + Google | -0.063 (-0.071 to -0.055) | -0.021 (-0.029 to -0.014) | +0.018 (+0.013 to +0.023) |
| Google minus GBM + Google | -0.074 (-0.101 to -0.049) | -0.023 (-0.046 to +0.001) | +0.072 (+0.043 to +0.101) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.0% (7.9% to 9.9%) | 17.5% (16.2% to 18.8%) | 31.1% (29.4% to 32.7%) |
| GBM | 10.0% (9.3% to 11.1%) | 20.1% (18.8% to 21.3%) | 36.0% (34.3% to 37.4%) |
| Google | 8.4% (7.5% to 9.2%) | 17.4% (16.1% to 18.4%) | 31.9% (30.4% to 33.5%) |
| GBM + Google | 11.5% (10.7% to 12.3%) | 20.6% (19.6% to 21.8%) | 37.1% (35.6% to 38.6%) |
| GBM, same formula without Google | 10.0% (9.3% to 11.1%) | 20.1% (18.8% to 21.3%) | 36.0% (34.3% to 37.4%) |
| GBM, tables only | 8.8% (8.0% to 9.8%) | 17.5% (16.1% to 18.8%) | 31.6% (29.9% to 33.2%) |
| GBM told the facts by hand | 11.6% (10.8% to 12.4%) | 22.7% (21.7% to 23.8%) | 39.4% (38.1% to 40.9%) |
| Google, tables only | 8.2% (7.3% to 9.3%) | 17.3% (16.1% to 18.8%) | 32.4% (30.8% to 34.0%) |
| Average of GBM and Google | 11.3% (10.4% to 12.2%) | 19.6% (18.5% to 21.0%) | 34.3% (32.7% to 35.8%) |
| The product's past return rate | 8.5% (8.0% to 9.2%) | 16.4% (15.5% to 17.3%) | 30.0% (28.8% to 31.3%) |
| True odds (the ceiling) | 14.5% (14.1% to 15.0%) | 26.5% (25.7% to 27.3%) | 46.0% (45.0% to 46.9%) |

## Twins: 680 pairs, 536 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 536 | All pairs, 680 | The other customer told something that is no problem with this product, 352 | The other customer told only of something that is over, and said so, 93 | The other customer told only of somebody else's problem, 91 | The other customer told nothing on the subject, 144 |
|---|---|---|---|---|---|---|
| Regression | 54.9% (50.6% to 59.1%) | 51.2% (47.4% to 54.9%) | 54.8% (49.6% to 60.2%) | 54.8% (44.7% to 65.6%) | 54.9% (44.7% to 64.8%) | 37.5% (29.9% to 45.6%) |
| GBM | 78.7% (75.1% to 82.1%) | 73.7% (70.2% to 77.1%) | 77.6% (72.9% to 81.8%) | 80.7% (71.5% to 88.2%) | 81.3% (72.1% to 89.0%) | 54.9% (46.5% to 63.2%) |
| Google | 87.1% (84.0% to 89.9%) | 86.3% (83.5% to 88.8%) | 85.5% (81.5% to 89.2%) | 91.4% (83.9% to 96.8%) | 89.0% (80.9% to 94.5%) | 83.3% (76.4% to 88.9%) |
| GBM + Google | 88.6% (85.7% to 91.2%) | 86.2% (83.4% to 88.7%) | 87.2% (83.3% to 90.6%) | 90.3% (82.6% to 95.7%) | 92.3% (85.0% to 97.8%) | 77.1% (69.6% to 83.3%) |
| GBM, same formula without Google | 78.7% (75.1% to 82.1%) | 73.7% (70.2% to 77.1%) | 77.6% (72.9% to 81.8%) | 80.7% (71.5% to 88.2%) | 81.3% (72.1% to 89.0%) | 54.9% (46.5% to 63.2%) |
| GBM, tables only | 55.2% (51.0% to 59.4%) | 50.7% (47.0% to 54.5%) | 53.4% (48.2% to 58.6%) | 60.2% (50.0% to 69.9%) | 57.1% (46.9% to 67.0%) | 34.0% (26.4% to 42.1%) |
| GBM told the facts by hand | 93.8% (91.5% to 95.7%) | 93.2% (91.1% to 94.9%) | 96.9% (94.5% to 98.6%) | 77.4% (67.7% to 86.0%) | 98.9% (94.0% to 100.0%) | 91.0% (85.2% to 95.1%) |
| Google, tables only | 56.2% (51.9% to 60.5%) | 52.3% (48.5% to 56.1%) | 52.6% (47.3% to 57.7%) | 65.6% (54.8% to 75.3%) | 60.4% (50.2% to 70.3%) | 38.2% (30.6% to 46.3%) |
| Average of GBM and Google | 88.6% (85.7% to 91.2%) | 87.1% (84.3% to 89.4%) | 86.9% (83.0% to 90.3%) | 92.5% (85.3% to 96.8%) | 91.2% (83.6% to 96.7%) | 81.2% (74.1% to 86.8%) |
| The product's past return rate | 50.0% (45.8% to 54.2%) | 50.0% (46.2% to 53.8%) | 50.0% (44.8% to 55.2%) | 50.0% (40.0% to 60.0%) | 50.0% (39.9% to 60.1%) | 50.0% (41.9% to 58.1%) |
| True odds (the ceiling) | 97.8% (96.1% to 98.9%) | 97.8% (96.4% to 98.8%) | 98.3% (96.3% to 99.4%) | 98.9% (94.2% to 100.0%) | 94.5% (87.8% to 98.9%) | 97.9% (94.0% to 100.0%) |
| Google, no photos | 84.0% (80.6% to 86.9%) | 82.2% (79.1% to 85.2%) | 81.5% (77.1% to 85.2%) | 90.3% (82.6% to 95.7%) | 86.8% (78.3% to 93.4%) | 75.7% (68.1% to 82.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (45.9% to 54.3%) | 50.1% (46.4% to 53.9%) |
| More returns refused | 49.9% (45.7% to 54.1%) | 50.0% (46.2% to 53.8%) |
| More text by the customer | 50.8% (46.6% to 55.1%) | 50.2% (46.5% to 54.1%) |
| More conversations | 50.7% (46.5% to 55.0%) | 50.0% (46.2% to 53.8%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 150 | 0.71 (0.59 to 0.80) | 0.73 (0.62 to 0.83) | 0.38 (0.21 to 0.53) | 0.75 (0.64 to 0.84) |
| Runs into something told in words only | 127 | 0.70 (0.57 to 0.81) | 0.72 (0.59 to 0.82) | 0.34 (0.15 to 0.51) | 0.72 (0.59 to 0.82) |
| Runs into something told by photo only (few) | 3 | -1.00 | -1.00 | -1.00 | -1.00 |
| Runs into something told in words and by photo (few) | 20 | 0.65 (0.24 to 0.88) | 0.73 (0.34 to 0.92) | 0.60 (0.22 to 0.83) | 0.80 (0.44 to 0.97) |
| Runs into something never told | 200 | 0.71 (0.61 to 0.79) | 0.72 (0.63 to 0.79) | 0.69 (0.59 to 0.77) | 0.72 (0.63 to 0.80) |
| Runs into nothing | 7,364 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.84) |
| False lead: told, but said to be over, or no problem here | 628 | 0.84 (0.81 to 0.87) | 0.84 (0.81 to 0.87) | 0.73 (0.68 to 0.77) | 0.84 (0.80 to 0.87) |
| Last contact by email | 2,738 | 0.82 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.84) |
| Last contact by chat | 1,912 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by phone | 3,064 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,309 | 0.78 (0.76 to 0.81) | 0.80 (0.77 to 0.82) | 0.74 (0.71 to 0.77) | 0.79 (0.77 to 0.82) |
| 2 or 3 conversations | 2,098 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 2,198 | 0.82 (0.80 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,109 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.75 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,548 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return (few) | 38 | 0.65 (0.37 to 0.82) | 0.73 (0.47 to 0.88) | 0.58 (0.28 to 0.76) | 0.73 (0.48 to 0.88) |
| Never denied a return | 6,166 | 0.82 (0.81 to 0.83) | 0.84 (0.83 to 0.84) | 0.76 (0.75 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,606 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 12 | 0.61 | 0.64 | 0.78 | 0.69 |
| No approved return left unsent | 6,108 | 0.83 (0.82 to 0.84) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 984 | 0.76 (0.73 to 0.79) | 0.76 (0.73 to 0.79) | 0.71 (0.67 to 0.74) | 0.76 (0.73 to 0.79) |
| Customer for a year or more | 6,730 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 470 | 0.71 (0.65 to 0.76) | 0.74 (0.69 to 0.79) | 0.62 (0.56 to 0.68) | 0.74 (0.69 to 0.78) |
| On sale for 3 months or more | 7,244 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 4,744 | 0.82 (0.80 to 0.83) | 0.83 (0.81 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.81 to 0.84) |
| At least one photo | 2,970 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.76 (0.75 to 0.78) | 0.85 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 619 | 75.9% (72.3% to 79.4%) | 503 | 88.5% (85.4% to 91.0%) | 81.5% (77.9% to 84.9%) |
| told by photo only | 151 | 43.0% (35.4% to 51.7%) | 148 | 77.7% (70.3% to 84.5%) | 46.6% (38.5% to 54.7%) |
| told in words and by photo | 48 | 77.1% (63.3% to 88.7%) | 29 | 93.1% (78.0% to 100.0%) | 75.9% (57.9% to 89.7%) |
| never told | 194 | 2.6% (0.5% to 5.9%) | 0 | - | - |
| told less than 3 months ago | 57 | 68.4% (55.3% to 80.0%) | 30 | 96.7% (83.3% to 100.0%) | 86.7% (70.3% to 96.7%) |
| told 3 to 12 months ago | 190 | 72.1% (65.1% to 78.2%) | 157 | 89.2% (83.3% to 93.6%) | 71.3% (63.8% to 78.3%) |
| told 1 to 2 years ago | 182 | 70.3% (63.3% to 77.2%) | 157 | 85.4% (79.0% to 90.5%) | 79.0% (72.0% to 84.7%) |
| told more than 2 years ago | 389 | 68.9% (64.1% to 73.6%) | 336 | 84.5% (80.3% to 88.4%) | 71.1% (65.8% to 75.9%) |
| told by email | 332 | 67.5% (62.2% to 72.4%) | 291 | 85.6% (81.1% to 89.3%) | 68.7% (63.2% to 73.8%) |
| told by chat | 223 | 64.6% (57.9% to 70.8%) | 174 | 84.5% (78.4% to 89.7%) | 69.5% (62.3% to 76.4%) |
| told by phone | 263 | 77.6% (72.0% to 82.7%) | 215 | 88.8% (83.9% to 93.0%) | 83.7% (78.2% to 88.4%) |
| told no fact while being denied a return | 772 | 69.8% (66.4% to 73.1%) | 640 | 86.7% (83.9% to 89.4%) | 73.4% (69.8% to 76.9%) |
| told a fact while being denied a return | 46 | 71.7% (57.5% to 84.8%) | 40 | 80.0% (65.2% to 92.5%) | 77.5% (62.5% to 87.7%) |
| told no fact about a return approved but never sent | 807 | 70.0% (66.7% to 73.2%) | 673 | 86.6% (83.9% to 89.0%) | 73.6% (70.1% to 76.8%) |
| told a fact about a return approved but never sent (few) | 11 | 63.6% (30.0% to 90.9%) | 7 | 57.1% | 85.7% |
| 1 conversation | 134 | 70.2% (61.9% to 77.6%) | 120 | 86.7% (79.4% to 92.5%) | 77.5% (69.2% to 85.0%) |
| 2 or 3 conversations | 264 | 75.8% (70.2% to 80.7%) | 243 | 86.4% (81.5% to 90.5%) | 72.0% (65.8% to 77.4%) |
| 4 to 7 conversations | 247 | 68.8% (62.7% to 74.8%) | 202 | 87.1% (81.8% to 92.1%) | 79.2% (73.1% to 84.7%) |
| 8 or more conversations | 173 | 62.4% (54.6% to 69.8%) | 115 | 84.4% (76.6% to 90.4%) | 63.5% (53.9% to 71.7%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 65 | 9.2% (3.0% to 18.7%) | 39 | 66.7% (51.0% to 79.5%) | 87.2% (73.3% to 97.4%) | 133 | 1.5% (0.0% to 8.0%) |
| petite | 62 | 58.1% (45.5% to 71.0%) | 45 | 86.7% (73.8% to 95.6%) | 66.7% (51.1% to 80.0%) | 68 | 11.8% (4.4% to 21.6%) |
| tall | 55 | 63.6% (49.9% to 76.8%) | 36 | 83.3% (68.1% to 94.4%) | 72.2% (56.0% to 86.1%) | 45 | 2.2% (0.0% to 11.6%) |
| iphone_home | 44 | 77.3% (63.0% to 88.6%) | 40 | 87.5% (73.9% to 97.5%) | 95.0% (83.5% to 100.0%) | 60 | 1.7% (0.0% to 8.9%) |
| hates_assembly | 41 | 53.7% (36.6% to 68.3%) | 40 | 75.0% (59.8% to 87.5%) | 67.5% (52.0% to 80.0%) | 14 | 0.0% (0.0% to 21.5%) |
| hates_synthetics | 35 | 71.4% (54.8% to 86.1%) | 29 | 93.1% (78.0% to 100.0%) | 86.2% (69.4% to 96.5%) | 91 | 4.4% (1.0% to 10.9%) |
| android_home | 32 | 90.6% (75.8% to 100.0%) | 29 | 96.5% (82.8% to 100.0%) | 96.5% (82.8% to 100.0%) | 48 | 0.0% (0.0% to 7.4%) |
| no_apps | 31 | 93.5% (79.3% to 100.0%) | 31 | 100.0% (89.0% to 100.0%) | 96.8% (83.8% to 100.0%) | 19 | 5.3% (0.0% to 24.6%) |
| wool_itch | 31 | 93.5% (79.3% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 56.5% (36.8% to 78.3%) | 70 | 1.4% (0.0% to 7.7%) |
| wide_feet (few) | 30 | 100.0% (88.3% to 100.0%) | 23 | 91.3% (73.2% to 100.0%) | 65.2% (44.9% to 82.6%) | 39 | 10.3% (2.4% to 23.7%) |
| tiny_counter (few) | 25 | 60.0% (40.0% to 80.0%) | 24 | 75.0% (55.1% to 91.7%) | 70.8% (50.0% to 87.5%) | 27 | 0.0% (0.0% to 12.5%) |
| sleeps_hot (few) | 24 | 95.8% (79.8% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 78.3% (58.1% to 91.3%) | 14 | 7.1% (0.0% to 31.5%) |
| low_sugar (few) | 22 | 86.4% (66.7% to 100.0%) | 17 | 100.0% (81.6% to 100.0%) | 64.7% (41.2% to 88.2%) | 17 | 0.0% (0.0% to 19.4%) |
| vegan (few) | 22 | 95.5% (78.2% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 100.0% (79.6% to 100.0%) | 35 | 8.6% (0.0% to 22.4%) |
| between_sizes (few) | 21 | 71.4% (50.0% to 90.5%) | 18 | 83.3% (60.8% to 100.0%) | 72.2% (49.1% to 88.9%) | 67 | 13.4% (4.8% to 24.4%) |
| helps_parent (few) | 21 | 9.5% (0.0% to 28.9%) | 19 | 57.9% (36.3% to 79.0%) | 52.6% (31.6% to 73.7%) | 36 | 0.0% (0.0% to 10.4%) |
| no_drilling (few) | 21 | 100.0% (84.5% to 100.0%) | 19 | 94.7% (75.4% to 100.0%) | 73.7% (51.2% to 89.5%) | 21 | 0.0% (0.0% to 15.5%) |
| partner_vetoes (few) | 21 | 38.1% (18.2% to 60.1%) | 13 | 92.3% (66.7% to 100.0%) | 69.2% (42.4% to 92.3%) | 49 | 0.0% (0.0% to 8.2%) |
| small_hands (few) | 18 | 83.3% (60.8% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 64.7% (41.2% to 88.2%) | 9 | 0.0% |
| induction_hob (few) | 16 | 100.0% (80.6% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 53.3% (26.7% to 80.0%) | 22 | 0.0% (0.0% to 15.5%) |
| fragrance_sensitive (few) | 15 | 100.0% (79.6% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 58.3% (31.9% to 83.3%) | 17 | 0.0% (0.0% to 19.4%) |
| nickel_allergy (few) | 14 | 92.9% (68.5% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 41.7% (16.7% to 68.0%) | 10 | 0.0% (0.0% to 27.8%) |
| no_outdoor_space (few) | 14 | 100.0% (78.5% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| no_plastic_food (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 84.6% (57.8% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| back_injury (few) | 12 | 91.7% (64.6% to 100.0%) | 11 | 81.8% (52.3% to 100.0%) | 54.5% (27.3% to 81.8%) | 18 | 11.1% (0.0% to 32.8%) |
| gluten_free (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 81.8% (52.3% to 100.0%) | 12 | 0.0% (0.0% to 24.2%) |
| one_event (few) | 12 | 16.7% (0.0% to 44.8%) | 12 | 75.0% (46.8% to 100.0%) | 41.7% (16.7% to 75.0%) | 24 | 0.0% (0.0% to 15.5%) |
| big_dog (few) | 11 | 90.9% (62.3% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 13 | 0.0% (0.0% to 24.2%) |
| old_wiring (few) | 11 | 45.5% (18.2% to 72.7%) | 11 | 81.8% (52.3% to 100.0%) | 63.6% (35.4% to 90.9%) | 13 | 0.0% (0.0% to 22.8%) |
| heavy_chewer (few) | 10 | 70.0% (39.7% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 50.0% (20.0% to 80.0%) | 16 | 6.2% (0.0% to 28.3%) |
| picky_cat (few) | 9 | 55.6% | 8 | 75.0% | 75.0% | 15 | 13.3% (0.0% to 38.7%) |
| small_apartment (few) | 9 | 77.8% | 8 | 100.0% | 100.0% | 18 | 5.6% (0.0% to 25.8%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 4 | 0.0% |
| narrow_feet (few) | 8 | 75.0% | 8 | 87.5% | 50.0% | 21 | 0.0% (0.0% to 16.1%) |
| low_vision (few) | 7 | 71.4% | 6 | 66.7% | 50.0% | 14 | 0.0% (0.0% to 22.8%) |
| noise_sensitive (few) | 7 | 71.4% | 6 | 83.3% | 66.7% | 14 | 0.0% (0.0% to 21.5%) |
| mouthing_toddler (few) | 6 | 33.3% | 6 | 66.7% | 83.3% | 14 | 0.0% (0.0% to 22.8%) |
| big_head (few) | 5 | 100.0% | 5 | 100.0% | 80.0% | 4 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 7 | 42.9% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 10 | 0.0% (0.0% to 27.8%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 9 | 11.1% |
| wrist_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 7,319 | 138 | 0.949 (0.931 to 0.965) | 58.0% (48.9% to 67.6%) | 1.0% (0.8% to 1.3%) |
| twins | 1,360 | 680 | 0.928 (0.913 to 0.941) | 72.4% (68.9% to 75.6%) | 3.1% (1.9% to 4.7%) |

### What the photos add

Everyday orders with a photo in view, 2,970: ranking score 0.764 (0.747 to 0.782) with photos, 0.774 (0.756 to 0.790) without, difference -0.009 (-0.015 to -0.004).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 503 | 88.5% (85.4% to 91.0%) | 88.5% (85.4% to 91.0%) | +0.0 (-1.0 to +1.0) |
| told by photo only | 148 | 77.7% (70.3% to 84.5%) | 58.8% (50.7% to 66.4%) | +18.9 (+11.7 to +25.9) |
| told in words and by photo (few) | 29 | 93.1% (78.0% to 100.0%) | 93.1% (78.0% to 100.0%) | +0.0 (-13.5 to +13.5) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 184 | 144 | -0.01 (-0.13 to +0.10) | +0.02 (-0.08 to +0.12) | -0.03 (-0.13 to +0.07) |
| twins, over or somebody else's, against all others | 184 | 496 | -0.10 (-0.19 to -0.01) | -0.05 (-0.13 to +0.02) | -0.10 (-0.17 to -0.02) |
| twins, over | 93 | 144 | -0.05 (-0.19 to +0.09) | +0.06 (-0.06 to +0.16) | -0.03 (-0.14 to +0.07) |
| twins, somebody else's | 91 | 144 | +0.03 (-0.10 to +0.19) | -0.01 (-0.12 to +0.10) | -0.02 (-0.14 to +0.10) |
| twins, no problem with this product | 352 | 144 | +0.13 (+0.03 to +0.24) | +0.11 (+0.02 to +0.21) | +0.10 (+0.01 to +0.20) |
| everyday, any | 583 | 6404 | +0.09 (+0.03 to +0.15) | +0.05 (-0.00 to +0.10) | +0.05 (+0.00 to +0.10) |
| everyday, over | 21 | 6404 | +0.04 (-0.24 to +0.30) | +0.22 (-0.02 to +0.45) | +0.16 (-0.03 to +0.35) |
| everyday, no problem with this product | 565 | 6404 | +0.09 (+0.03 to +0.16) | +0.04 (-0.00 to +0.10) | +0.05 (-0.00 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 9,074 | 0 | 0 | 63,164,204 | 5,255 | 41,510 | 0.63 |
| test | tables | 9,077 | 0 | 0 | 37,823,026 | 3,282 | 25,240 | 0.48 |
| test | no_photos | 3,516 | 0 | 0 | 32,006,538 | 7,789 | 39,870 | 0.58 |
| past | messy | 4,667 | 0 | 0 | 19,675,521 | 3,164 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KFH6AWMSPGK | Men's Pleated Wool Trousers | 40% | 43% | 46% | 41% | 50% | yes |
| Twins: told by photo only | KHVEFHVE8H8 | Women's Faux Leather Biker Jacket | 22% | 19% | 31% | 20% | 54% | no |
| Twins: told something that is no problem with this product | KZGBDCEFJTA | Smartwatch for Android, 1.4 in | 25% | 19% | 20% | 19% | 10% | no |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 17% | 26% | no |
| Twins: told nothing on the subject | KAE85DXY9R6 | Learning Thermostat, Color Display | 17% | 17% | 16% | 17% | 10% | no |
| Everyday: runs into something told in words | KJF5GXE4EB6 | Vegan Leather Lace-Up Boots | 29% | 30% | 39% | 30% | 53% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 28% | 31% | yes |
| Everyday: runs into something never told | K9QRFSH2DDE | Women's Snap-Front House Dress | 29% | 23% | 27% | 22% | 47% | yes |
| Everyday: a false lead | KEQK4SJ6XWY | 3-in-1 Magnetic Wireless Charging Stand | 14% | 12% | 13% | 12% | 8% | no |
| Everyday: runs into nothing and came back | KA6TK4H8958 | Women's Mohair-Blend Cardigan | 23% | 22% | 20% | 21% | 19% | yes |
| Everyday: runs into nothing and was kept | KAPCBK7A5YF | Broom and Dustpan Set | 9% | 7% | 11% | 8% | 3% | no |
| All test orders: the customer told a fact while being denied a return | KBW3CM79J4V | World Spice Collection, 20 Jars | 5% | 3% | 26% | 4% | 2% | no |
