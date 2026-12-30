# Report: live-test

> **PROVISIONAL: 6,468 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 3,287 of 9,410 past orders.**

Made 2026-12-30 13:33 UTC from 6,468 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.080 (-0.089 to -0.071), n = 5,506 of 2,848 customers<br>What M1 can show is limited: 107 of these orders (1.9% (1.6% to 2.4%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.010 to 0.018) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.079 (-0.089 to -0.070), n = 5,506 of 2,848 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.002 (-0.003 to -0.001), n = 5,506 of 2,848 customers<br>With doubt about the formula's weights: -0.002 (-0.008 to +0.004). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.030 to -0.018), n = 5,506 of 2,848 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.3% (83.6% to 90.7%), n = 386<br>Google minus GBM, hard twins: right twins +9.3 (+4.5 to +14.1) points, n = 386<br>Hard pairs whose other customer told of something harmless here, 251: Google 84.5% (79.5% to 88.8%), GBM 76.5% (70.9% to 81.7%).<br>Hard pairs whose other customer told of something over, and said so, 70: Google 97.1% (90.2% to 100.0%), GBM 81.4% (70.8% to 90.0%).<br>Of these, an agent answered that it does not stand in the way, 40: Google 95.0% (83.5% to 100.0%), GBM 75.0% (59.8% to 87.5%).<br>Of these, an agent did not answer that it does not stand in the way, 30: Google 100.0% (88.6% to 100.0%), GBM 90.0% (74.4% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 65: Google 87.7% (77.5% to 95.4%), GBM 80.0% (68.7% to 89.2%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (2.9 to 3.7) points, n = 5,506 of 2,848 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+2.9 to +3.7) points, n = 5,506 of 2,848 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.3% (66.4% to 88.3%), n = 60<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 66.7% (54.1% to 78.3%), n = 60<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +11.7 (+2.3 to +21.7) points, n = 60<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 60 pairs: 78.3% (66.4% to 88.3%) with photos, 66.7% (54.1% to 78.3%) without. The photos move Google from the wrong customer to the right one in 8 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 36 pairs remain without the 24 in which a customer's words describe another view than the picture: 75.0% (58.9% to 86.2%) with photos, 63.9% (47.2% to 77.8%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>All 69 hard pairs told by photo only: 81.2% (70.4% to 89.9%) with photos, 69.6% (57.9% to 79.7%) without. The photos move Google from the wrong customer to the right one in 9 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 56.5% (44.8% to 67.6%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.038 (-0.175 to 0.102), n = 95 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.001 to +0.003), n = 5,506 of 2,848 customers<br>The gain is too small to matter. |

## Everyday orders: 5,506, of 2,848 customers

Orders of one customer are alike, so they tell as much as 4,018 independent orders would about the true odds, and as 5,155 about what came back.

14.1% (13.1% to 14.9%) came back. Saying that of every order would give a log loss of 0.406 (0.389 to 0.422).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.825 (0.815 to 0.835) | 0.747 (0.730 to 0.765) | 0.357 (0.342 to 0.372) | 0.4 (0.3 to 0.7) | +0.3 (-0.1 to +0.6) |
| GBM | 0.835 (0.825 to 0.845) | 0.751 (0.734 to 0.769) | 0.355 (0.339 to 0.370) | 0.4 (0.2 to 0.7) | +0.2 (-0.2 to +0.5) |
| Google | 0.755 (0.741 to 0.768) | 0.724 (0.707 to 0.743) | 0.376 (0.360 to 0.390) | 3.4 (2.9 to 3.7) | +3.4 (+2.9 to +3.7) |
| GBM + Google | 0.833 (0.823 to 0.843) | 0.752 (0.735 to 0.770) | 0.356 (0.340 to 0.371) | 0.9 (0.7 to 1.3) | -0.7 (-1.0 to -0.3) |
| GBM, same formula without Google | 0.835 (0.825 to 0.845) | 0.751 (0.734 to 0.769) | 0.356 (0.340 to 0.372) | 1.2 (0.9 to 1.5) | -0.9 (-1.3 to -0.6) |
| GBM, tables only | 0.834 (0.824 to 0.844) | 0.748 (0.732 to 0.767) | 0.357 (0.341 to 0.372) | 0.4 (0.3 to 0.7) | +0.3 (-0.1 to +0.6) |
| GBM told the facts by hand | 0.837 (0.826 to 0.847) | 0.755 (0.739 to 0.773) | 0.353 (0.337 to 0.368) | 0.4 (0.3 to 0.7) | +0.2 (-0.2 to +0.5) |
| Google, tables only | 0.779 (0.767 to 0.792) | 0.728 (0.710 to 0.748) | 0.367 (0.350 to 0.382) | 1.2 (0.9 to 1.6) | +1.1 (+0.7 to +1.4) |
| Average of GBM and Google | 0.811 (0.799 to 0.823) | 0.743 (0.725 to 0.761) | 0.360 (0.345 to 0.375) | 1.8 (1.4 to 2.1) | +1.8 (+1.4 to +2.1) |
| The product's past return rate | 0.764 (0.750 to 0.777) | 0.724 (0.706 to 0.743) | 0.367 (0.351 to 0.383) | 0.2 (0.2 to 0.7) | +0.1 (-0.3 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.812 (0.796 to 0.829) | 0.317 (0.300 to 0.332) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.013 to -0.007) | -0.005 (-0.009 to -0.001) | +0.002 (+0.000 to +0.004) |
| Regression minus Google | +0.070 (+0.061 to +0.080) | +0.022 (+0.013 to +0.032) | -0.018 (-0.024 to -0.013) |
| Regression minus GBM + Google | -0.008 (-0.012 to -0.004) | -0.005 (-0.009 to -0.001) | +0.001 (-0.001 to +0.004) |
| GBM minus Google | +0.080 (+0.071 to +0.089) | +0.027 (+0.017 to +0.037) | -0.020 (-0.026 to -0.015) |
| GBM minus GBM + Google | +0.002 (+0.001 to +0.003) | -0.000 (-0.002 to +0.001) | -0.001 (-0.002 to +0.001) |
| Google minus GBM + Google | -0.078 (-0.087 to -0.069) | -0.027 (-0.037 to -0.018) | +0.020 (+0.014 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.5% (14.6% to 16.4%) | 27.8% (26.7% to 28.9%) | 46.1% (44.9% to 47.5%) |
| GBM | 16.0% (15.1% to 17.0%) | 28.4% (27.3% to 29.6%) | 47.1% (45.8% to 48.4%) |
| Google | 14.2% (13.2% to 15.2%) | 26.1% (24.8% to 27.3%) | 43.6% (42.2% to 44.9%) |
| GBM + Google | 16.0% (15.0% to 16.9%) | 28.3% (27.3% to 29.6%) | 47.5% (46.1% to 48.8%) |
| GBM, same formula without Google | 16.0% (15.1% to 17.0%) | 28.4% (27.3% to 29.6%) | 47.1% (45.8% to 48.4%) |
| GBM, tables only | 15.9% (14.9% to 16.8%) | 28.0% (27.0% to 29.2%) | 46.8% (45.4% to 48.0%) |
| GBM told the facts by hand | 16.7% (15.7% to 17.6%) | 28.7% (27.6% to 29.8%) | 47.4% (46.1% to 48.7%) |
| Google, tables only | 15.2% (14.3% to 16.1%) | 26.3% (25.2% to 27.5%) | 44.5% (43.1% to 45.8%) |
| Average of GBM and Google | 16.0% (15.0% to 16.8%) | 27.2% (26.1% to 28.5%) | 46.1% (44.8% to 47.4%) |
| The product's past return rate | 13.1% (12.1% to 14.1%) | 23.8% (22.7% to 25.0%) | 42.7% (41.3% to 44.1%) |
| True odds (the ceiling) | 25.0% (24.3% to 25.6%) | 39.1% (38.3% to 40.0%) | 56.6% (55.7% to 57.5%) |

## Twin orders: 962, of 962 customers

26.4% (23.9% to 29.0%) came back. Saying that of every order would give a log loss of 0.577 (0.552 to 0.604).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.518 (0.474 to 0.559) | 0.623 (0.585 to 0.660) | 0.597 (0.553 to 0.641) | 8.6 (7.9 to 9.3) | -8.6 (-9.3 to -7.9) |
| GBM | 0.658 (0.622 to 0.691) | 0.666 (0.628 to 0.703) | 0.564 (0.522 to 0.606) | 6.9 (6.2 to 7.6) | -6.9 (-7.6 to -6.2) |
| Google | 0.633 (0.598 to 0.665) | 0.670 (0.635 to 0.704) | 0.613 (0.578 to 0.649) | 9.4 (8.3 to 10.9) | +9.1 (+7.7 to +10.5) |
| GBM + Google | 0.710 (0.678 to 0.739) | 0.685 (0.648 to 0.723) | 0.553 (0.512 to 0.593) | 6.8 (6.2 to 7.5) | -6.8 (-7.5 to -6.2) |
| GBM, same formula without Google | 0.658 (0.622 to 0.691) | 0.666 (0.628 to 0.703) | 0.573 (0.529 to 0.616) | 8.6 (7.9 to 9.3) | -8.6 (-9.3 to -7.9) |
| GBM, tables only | 0.522 (0.478 to 0.561) | 0.618 (0.580 to 0.657) | 0.601 (0.555 to 0.647) | 9.0 (8.3 to 9.7) | -9.0 (-9.7 to -8.3) |
| GBM told the facts by hand | 0.789 (0.765 to 0.811) | 0.714 (0.677 to 0.751) | 0.522 (0.487 to 0.556) | 1.7 (1.2 to 2.5) | -1.7 (-2.4 to -1.0) |
| Google, tables only | 0.516 (0.471 to 0.557) | 0.622 (0.583 to 0.661) | 0.595 (0.551 to 0.640) | 7.1 (6.3 to 8.0) | -6.6 (-7.4 to -5.8) |
| Average of GBM and Google | 0.685 (0.652 to 0.714) | 0.685 (0.650 to 0.721) | 0.538 (0.507 to 0.569) | 3.0 (2.4 to 4.0) | +1.1 (+0.2 to +2.0) |
| The product's past return rate | 0.476 (0.432 to 0.517) | 0.600 (0.563 to 0.636) | 0.607 (0.562 to 0.652) | 8.9 (8.2 to 9.6) | -8.9 (-9.6 to -8.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.783 (0.750 to 0.816) | 0.475 (0.442 to 0.510) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.139 (-0.161 to -0.120) | -0.043 (-0.059 to -0.026) | +0.032 (+0.023 to +0.042) |
| Regression minus Google | -0.114 (-0.165 to -0.070) | -0.047 (-0.088 to -0.009) | -0.016 (-0.063 to +0.027) |
| Regression minus GBM + Google | -0.192 (-0.217 to -0.168) | -0.062 (-0.081 to -0.042) | +0.044 (+0.033 to +0.054) |
| GBM minus Google | +0.025 (-0.015 to +0.063) | -0.004 (-0.039 to +0.030) | -0.049 (-0.091 to -0.010) |
| GBM minus GBM + Google | -0.052 (-0.060 to -0.045) | -0.019 (-0.026 to -0.014) | +0.011 (+0.008 to +0.015) |
| Google minus GBM + Google | -0.077 (-0.114 to -0.041) | -0.015 (-0.048 to +0.018) | +0.060 (+0.022 to +0.102) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.0% (8.0% to 10.4%) | 17.6% (16.0% to 19.1%) | 30.0% (28.2% to 32.0%) |
| GBM | 10.2% (9.2% to 11.3%) | 20.4% (18.9% to 21.7%) | 34.9% (32.8% to 36.6%) |
| Google | 7.8% (6.7% to 8.8%) | 16.8% (15.3% to 18.2%) | 31.0% (29.1% to 32.7%) |
| GBM + Google | 11.3% (10.3% to 12.3%) | 20.7% (19.3% to 21.9%) | 35.9% (34.3% to 37.8%) |
| GBM, same formula without Google | 10.2% (9.2% to 11.3%) | 20.4% (18.9% to 21.7%) | 34.9% (32.8% to 36.6%) |
| GBM, tables only | 9.5% (8.2% to 10.4%) | 17.4% (15.6% to 19.0%) | 30.3% (28.2% to 32.3%) |
| GBM told the facts by hand | 11.6% (10.5% to 12.6%) | 22.2% (20.9% to 23.4%) | 39.0% (37.4% to 40.6%) |
| Google, tables only | 8.6% (7.2% to 9.7%) | 17.1% (15.6% to 18.8%) | 31.4% (29.6% to 33.5%) |
| Average of GBM and Google | 11.5% (10.3% to 12.3%) | 19.5% (18.0% to 20.8%) | 33.8% (31.8% to 35.3%) |
| The product's past return rate | 8.6% (8.0% to 9.5%) | 16.2% (15.1% to 17.2%) | 29.5% (28.0% to 31.1%) |
| True odds (the ceiling) | 14.5% (13.9% to 15.0%) | 26.3% (25.4% to 27.2%) | 45.6% (44.4% to 46.9%) |

## Twins: 481 pairs, 386 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 386 | All pairs, 481 | The other customer told something that is no problem with this product, 251 | The other customer told only of something that is over, and said so, 70 | The other customer told only of somebody else's problem, 65 | The other customer told nothing on the subject, 95 |
|---|---|---|---|---|---|---|
| Regression | 51.8% (46.6% to 56.8%) | 48.9% (44.4% to 53.4%) | 51.8% (45.6% to 57.9%) | 54.3% (42.7% to 65.7%) | 49.2% (36.9% to 61.1%) | 36.8% (27.4% to 46.9%) |
| GBM | 78.0% (73.6% to 82.1%) | 72.6% (68.4% to 76.5%) | 76.5% (70.9% to 81.3%) | 81.4% (70.8% to 90.0%) | 80.0% (68.7% to 90.8%) | 50.5% (40.6% to 60.4%) |
| Google | 87.3% (83.6% to 90.7%) | 85.9% (82.5% to 89.0%) | 84.5% (79.5% to 88.8%) | 97.1% (90.2% to 100.0%) | 87.7% (77.5% to 95.4%) | 80.0% (70.9% to 87.4%) |
| GBM + Google | 84.7% (80.8% to 88.3%) | 82.5% (78.9% to 85.9%) | 83.3% (78.2% to 87.6%) | 85.7% (75.7% to 92.9%) | 89.2% (79.4% to 96.9%) | 73.7% (64.0% to 82.1%) |
| GBM, same formula without Google | 78.0% (73.6% to 82.1%) | 72.6% (68.4% to 76.5%) | 76.5% (70.9% to 81.3%) | 81.4% (70.8% to 90.0%) | 80.0% (68.7% to 90.8%) | 50.5% (40.6% to 60.4%) |
| GBM, tables only | 54.1% (49.2% to 59.1%) | 50.1% (45.5% to 54.7%) | 51.4% (45.2% to 57.5%) | 60.0% (48.3% to 72.9%) | 58.5% (46.2% to 69.6%) | 33.7% (24.2% to 43.7%) |
| GBM told the facts by hand | 94.3% (91.5% to 96.4%) | 93.6% (91.0% to 95.6%) | 98.0% (95.4% to 99.6%) | 77.1% (66.0% to 87.1%) | 98.5% (91.8% to 100.0%) | 90.5% (83.0% to 95.8%) |
| Google, tables only | 56.5% (51.5% to 61.4%) | 52.4% (47.9% to 56.8%) | 51.4% (45.2% to 57.5%) | 68.6% (57.0% to 78.6%) | 63.1% (50.8% to 75.4%) | 35.8% (26.3% to 46.3%) |
| Average of GBM and Google | 88.9% (85.3% to 92.0%) | 86.3% (82.9% to 89.4%) | 86.5% (81.7% to 90.8%) | 95.7% (88.1% to 100.0%) | 90.8% (81.3% to 96.9%) | 75.8% (66.3% to 84.2%) |
| The product's past return rate | 50.0% (45.0% to 55.0%) | 50.0% (45.6% to 54.4%) | 50.0% (43.9% to 56.1%) | 50.0% (38.6% to 61.4%) | 50.0% (38.2% to 61.8%) | 50.0% (40.1% to 59.9%) |
| True odds (the ceiling) | 97.4% (95.3% to 99.0%) | 97.7% (96.0% to 99.0%) | 98.0% (95.4% to 99.6%) | 98.6% (92.3% to 100.0%) | 93.8% (85.2% to 98.5%) | 99.0% (94.3% to 100.0%) |
| Google, no photos | 85.0% (81.1% to 88.6%) | 82.1% (78.4% to 85.7%) | 81.3% (76.0% to 86.1%) | 95.7% (88.1% to 100.0%) | 87.7% (77.5% to 95.4%) | 70.5% (60.7% to 80.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (45.2% to 55.1%) | 50.2% (45.8% to 54.7%) |
| More returns refused | 49.9% (44.9% to 54.8%) | 50.0% (45.6% to 54.4%) |
| More text by the customer | 51.7% (46.7% to 56.6%) | 51.0% (46.6% to 55.7%) |
| More conversations | 51.0% (46.1% to 56.0%) | 49.8% (45.3% to 54.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 107 | 0.70 (0.55 to 0.80) | 0.72 (0.58 to 0.81) | 0.42 (0.23 to 0.59) | 0.72 (0.58 to 0.81) |
| Runs into something told in words only | 91 | 0.70 (0.55 to 0.81) | 0.71 (0.56 to 0.83) | 0.37 (0.17 to 0.57) | 0.71 (0.55 to 0.82) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 15 | 0.59 (0.04 to 0.89) | 0.65 (0.16 to 0.91) | 0.61 (0.11 to 0.92) | 0.69 (0.23 to 0.94) |
| Runs into something never told | 140 | 0.71 (0.61 to 0.80) | 0.72 (0.63 to 0.81) | 0.69 (0.58 to 0.78) | 0.72 (0.62 to 0.81) |
| Runs into nothing | 5,259 | 0.83 (0.82 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.73 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 448 | 0.84 (0.80 to 0.88) | 0.84 (0.80 to 0.88) | 0.74 (0.68 to 0.79) | 0.84 (0.80 to 0.88) |
| Last contact by email | 1,956 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| Last contact by chat | 1,357 | 0.81 (0.78 to 0.83) | 0.82 (0.79 to 0.84) | 0.74 (0.71 to 0.77) | 0.82 (0.79 to 0.84) |
| Last contact by phone | 2,193 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.74 to 0.79) | 0.84 (0.83 to 0.86) |
| 1 conversation | 946 | 0.79 (0.76 to 0.81) | 0.80 (0.77 to 0.82) | 0.75 (0.72 to 0.78) | 0.80 (0.77 to 0.82) |
| 2 or 3 conversations | 1,500 | 0.82 (0.80 to 0.84) | 0.82 (0.80 to 0.84) | 0.75 (0.73 to 0.78) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 1,557 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| 8 or more conversations | 1,503 | 0.86 (0.85 to 0.88) | 0.87 (0.85 to 0.89) | 0.77 (0.75 to 0.80) | 0.87 (0.85 to 0.89) |
| Was denied a return before | 1,092 | 0.84 (0.81 to 0.86) | 0.85 (0.82 to 0.87) | 0.74 (0.71 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return (few) | 23 | 0.71 (0.34 to 0.88) | 0.78 (0.46 to 0.91) | 0.62 (0.19 to 0.86) | 0.78 (0.47 to 0.92) |
| Never denied a return | 4,414 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,149 | 0.83 (0.81 to 0.85) | 0.85 (0.82 to 0.86) | 0.77 (0.74 to 0.79) | 0.85 (0.82 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 9 | 0.62 | 0.63 | 0.85 | 0.62 |
| No approved return left unsent | 4,357 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 700 | 0.76 (0.72 to 0.79) | 0.76 (0.73 to 0.80) | 0.70 (0.65 to 0.74) | 0.76 (0.72 to 0.79) |
| Customer for a year or more | 4,806 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 332 | 0.71 (0.64 to 0.76) | 0.75 (0.69 to 0.80) | 0.61 (0.53 to 0.67) | 0.74 (0.69 to 0.80) |
| On sale for 3 months or more | 5,174 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 3,395 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 2,111 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.74 to 0.79) | 0.85 (0.83 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 440 | 76.6% (72.4% to 80.3%) | 359 | 88.3% (84.6% to 91.6%) | 81.1% (76.7% to 85.0%) |
| told by photo only | 103 | 42.7% (33.6% to 52.4%) | 102 | 76.5% (67.4% to 84.3%) | 42.2% (32.4% to 51.8%) |
| told in words and by photo | 34 | 79.4% (63.1% to 91.7%) | 20 | 90.0% (69.9% to 100.0%) | 75.0% (53.1% to 90.0%) |
| never told | 135 | 3.0% (0.7% to 7.4%) | 0 | - | - |
| told less than 3 months ago | 46 | 67.4% (52.7% to 80.8%) | 22 | 100.0% (85.1% to 100.0%) | 81.8% (61.5% to 95.5%) |
| told 3 to 12 months ago | 131 | 74.8% (66.5% to 82.3%) | 110 | 88.2% (80.8% to 93.6%) | 69.1% (59.9% to 77.3%) |
| told 1 to 2 years ago | 131 | 70.2% (61.9% to 77.9%) | 112 | 84.8% (77.0% to 91.1%) | 79.5% (71.1% to 87.5%) |
| told more than 2 years ago | 269 | 69.5% (63.7% to 74.8%) | 237 | 84.0% (78.8% to 88.6%) | 70.0% (63.9% to 75.5%) |
| told by email | 233 | 69.1% (62.9% to 74.7%) | 205 | 83.9% (78.3% to 88.8%) | 68.3% (61.6% to 75.1%) |
| told by chat | 163 | 66.9% (59.2% to 74.7%) | 127 | 85.0% (77.8% to 91.3%) | 68.5% (60.0% to 77.2%) |
| told by phone | 181 | 76.2% (69.5% to 82.3%) | 149 | 89.3% (83.3% to 94.0%) | 81.9% (74.9% to 87.9%) |
| told no fact while being denied a return | 550 | 70.5% (66.5% to 74.4%) | 457 | 86.4% (83.0% to 89.5%) | 72.2% (67.8% to 76.1%) |
| told a fact while being denied a return (few) | 27 | 74.1% (55.3% to 88.9%) | 24 | 75.0% (54.2% to 91.7%) | 79.2% (59.5% to 91.7%) |
| told no fact about a return approved but never sent | 569 | 70.8% (66.9% to 74.6%) | 477 | 86.0% (82.5% to 89.1%) | 72.5% (68.4% to 76.5%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 96 | 69.8% (60.0% to 78.1%) | 84 | 86.9% (78.0% to 94.0%) | 75.0% (64.8% to 83.3%) |
| 2 or 3 conversations | 188 | 74.5% (67.5% to 80.8%) | 172 | 84.3% (78.1% to 89.5%) | 70.3% (63.1% to 76.7%) |
| 4 to 7 conversations | 175 | 70.3% (62.5% to 77.1%) | 144 | 86.8% (80.3% to 91.7%) | 79.9% (72.6% to 86.1%) |
| 8 or more conversations | 118 | 66.1% (57.0% to 75.0%) | 81 | 86.4% (77.3% to 92.6%) | 61.7% (50.6% to 71.6%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 47 | 8.5% (2.1% to 19.9%) | 30 | 63.3% (45.5% to 80.0%) | 83.3% (66.4% to 96.7%) | 88 | 1.1% (0.0% to 6.2%) |
| tall | 43 | 65.1% (48.8% to 79.5%) | 30 | 80.0% (62.7% to 93.3%) | 66.7% (48.8% to 83.3%) | 30 | 0.0% (0.0% to 12.1%) |
| petite | 42 | 61.9% (46.6% to 76.2%) | 31 | 87.1% (71.2% to 96.8%) | 64.5% (46.9% to 80.7%) | 52 | 9.6% (2.0% to 20.7%) |
| iphone_home | 34 | 73.5% (56.9% to 88.2%) | 32 | 93.8% (79.8% to 100.0%) | 96.9% (84.3% to 100.0%) | 46 | 0.0% (0.0% to 7.7%) |
| hates_assembly (few) | 25 | 48.0% (28.0% to 68.0%) | 24 | 70.8% (50.8% to 87.5%) | 58.3% (37.5% to 75.5%) | 7 | 0.0% |
| hates_synthetics (few) | 25 | 72.0% (52.1% to 88.0%) | 20 | 95.0% (76.4% to 100.0%) | 90.0% (69.9% to 100.0%) | 68 | 2.9% (0.0% to 10.2%) |
| no_apps (few) | 24 | 95.8% (79.8% to 100.0%) | 24 | 100.0% (86.2% to 100.0%) | 95.8% (79.8% to 100.0%) | 12 | 0.0% (0.0% to 24.2%) |
| wide_feet (few) | 24 | 100.0% (86.2% to 100.0%) | 20 | 90.0% (69.9% to 100.0%) | 70.0% (48.1% to 90.0%) | 27 | 7.4% (0.0% to 23.5%) |
| android_home (few) | 23 | 91.3% (73.2% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 37 | 0.0% (0.0% to 9.4%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 19 | 0.0% (0.0% to 16.8%) |
| wool_itch (few) | 19 | 100.0% (83.2% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 46 | 0.0% (0.0% to 7.9%) |
| low_sugar (few) | 17 | 88.2% (65.7% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 58.3% (31.9% to 83.3%) | 10 | 0.0% (0.0% to 27.8%) |
| tiny_counter (few) | 16 | 75.0% (50.0% to 93.8%) | 16 | 81.2% (57.0% to 100.0%) | 62.5% (37.5% to 87.5%) | 19 | 0.0% (0.0% to 16.8%) |
| vegan (few) | 15 | 100.0% (79.6% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 100.0% (72.2% to 100.0%) | 25 | 12.0% (0.0% to 30.0%) |
| sleeps_hot (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 76.9% (49.7% to 100.0%) | 10 | 10.0% (0.0% to 40.4%) |
| between_sizes (few) | 13 | 61.5% (30.8% to 84.6%) | 11 | 81.8% (52.3% to 100.0%) | 63.6% (35.4% to 90.9%) | 48 | 12.5% (4.2% to 24.7%) |
| helps_parent (few) | 13 | 7.7% (0.0% to 33.3%) | 11 | 54.5% (27.3% to 81.8%) | 45.5% (18.2% to 72.7%) | 28 | 0.0% (0.0% to 13.3%) |
| no_outdoor_space (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 88.9% | 77.8% | 11 | 0.0% (0.0% to 25.9%) |
| partner_vetoes (few) | 13 | 53.8% (23.1% to 84.6%) | 7 | 100.0% | 71.4% | 40 | 0.0% (0.0% to 9.6%) |
| nickel_allergy (few) | 12 | 91.7% (64.6% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 50.0% (20.0% to 80.0%) | 9 | 0.0% |
| small_hands (few) | 12 | 75.0% (46.8% to 100.0%) | 12 | 83.3% (55.2% to 100.0%) | 50.0% (16.7% to 75.0%) | 5 | 0.0% |
| induction_hob (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 60.0% (30.0% to 90.0%) | 15 | 0.0% (0.0% to 21.5%) |
| fragrance_sensitive (few) | 10 | 100.0% (72.2% to 100.0%) | 8 | 100.0% | 62.5% | 14 | 0.0% (0.0% to 22.8%) |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 10 | 0.0% (0.0% to 27.8%) |
| no_plastic_food (few) | 9 | 100.0% | 9 | 88.9% | 77.8% | 8 | 0.0% |
| one_event (few) | 9 | 11.1% | 9 | 88.9% | 44.4% | 19 | 0.0% (0.0% to 19.4%) |
| back_injury (few) | 8 | 87.5% | 7 | 71.4% | 57.1% | 11 | 9.1% (0.0% to 37.7%) |
| gluten_free (few) | 8 | 100.0% | 7 | 100.0% | 85.7% | 10 | 0.0% (0.0% to 27.8%) |
| heavy_chewer (few) | 7 | 71.4% | 7 | 100.0% | 57.1% | 10 | 10.0% (0.0% to 40.4%) |
| picky_cat (few) | 7 | 42.9% | 7 | 71.4% | 71.4% | 10 | 20.0% |
| weak_wifi (few) | 7 | 85.7% | 7 | 71.4% | 71.4% | 4 | 0.0% |
| low_vision (few) | 6 | 66.7% | 5 | 60.0% | 60.0% | 11 | 0.0% (0.0% to 25.9%) |
| old_wiring (few) | 6 | 33.3% | 6 | 66.7% | 66.7% | 7 | 0.0% |
| mouthing_toddler (few) | 5 | 20.0% | 5 | 80.0% | 80.0% | 10 | 0.0% (0.0% to 27.8%) |
| narrow_feet (few) | 5 | 80.0% | 5 | 80.0% | 20.0% | 18 | 0.0% (0.0% to 18.4%) |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 13 | 7.7% (0.0% to 33.3%) |
| noise_sensitive (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 12 | 0.0% (0.0% to 24.2%) |
| big_head (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 5 | 20.0% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 5 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 5 | 20.0% |
| wrist_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 5,234 | 96 | 0.955 (0.934 to 0.972) | 61.5% (51.0% to 71.4%) | 1.1% (0.8% to 1.4%) |
| twins | 962 | 481 | 0.926 (0.908 to 0.942) | 72.6% (68.4% to 76.5%) | 2.7% (1.2% to 4.6%) |

### What the photos add

Everyday orders with a photo in view, 2,111: ranking score 0.767 (0.746 to 0.786) with photos, 0.773 (0.753 to 0.792) without, difference -0.006 (-0.013 to +0.000).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 359 | 88.3% (84.6% to 91.6%) | 88.3% (84.6% to 91.6%) | +0.0 (-1.4 to +1.4) |
| told by photo only | 102 | 76.5% (67.4% to 84.3%) | 58.8% (49.0% to 68.6%) | +17.6 (+9.2 to +26.5) |
| told in words and by photo (few) | 20 | 90.0% (69.9% to 100.0%) | 90.0% (69.9% to 100.0%) | +0.0 (-18.1 to +18.1) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 135 | 95 | -0.04 (-0.17 to +0.10) | +0.03 (-0.08 to +0.15) | -0.01 (-0.13 to +0.10) |
| twins, over or somebody else's, against all others | 135 | 346 | -0.15 (-0.26 to -0.04) | -0.04 (-0.13 to +0.04) | -0.08 (-0.17 to +0.00) |
| twins, over | 70 | 95 | -0.12 (-0.28 to +0.03) | +0.04 (-0.08 to +0.15) | -0.04 (-0.15 to +0.07) |
| twins, somebody else's | 65 | 95 | +0.05 (-0.13 to +0.24) | +0.03 (-0.11 to +0.18) | +0.02 (-0.13 to +0.16) |
| twins, no problem with this product | 251 | 95 | +0.15 (+0.03 to +0.28) | +0.11 (+0.00 to +0.22) | +0.10 (-0.01 to +0.20) |
| everyday, any | 417 | 4586 | +0.10 (+0.02 to +0.17) | +0.04 (-0.02 to +0.09) | +0.03 (-0.03 to +0.09) |
| everyday, over | 14 | 4586 | -0.08 (-0.38 to +0.26) | +0.10 (-0.11 to +0.35) | +0.03 (-0.17 to +0.26) |
| everyday, no problem with this product | 405 | 4586 | +0.10 (+0.03 to +0.18) | +0.04 (-0.03 to +0.10) | +0.04 (-0.03 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 6,468 | 0 | 0 | 44,796,585 | 5,244 | 41,484 | 0.63 |
| test | tables | 6,470 | 0 | 0 | 26,904,801 | 3,275 | 24,889 | 0.48 |
| test | no_photos | 2,493 | 0 | 0 | 22,546,874 | 7,753 | 39,844 | 0.58 |
| past | messy | 3,287 | 0 | 0 | 13,924,418 | 3,178 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KJ5EKSRSS2H | Smartphone, 6.6 in, 256 GB, Unlocked, 2026 Model | 20% | 37% | 49% | 39% | 52% | yes |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 21% | 26% | no |
| Twins: told something that is no problem with this product | K3TKAWAJCAG | Women's Faux Leather Biker Jacket | 26% | 29% | 21% | 27% | 19% | no |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 17% | 26% | no |
| Twins: told nothing on the subject | KN9SJPDGXPC | Metal Platform Bed Frame, Full | 9% | 10% | 16% | 10% | 6% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 12% | 53% | yes |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 27% | 31% | yes |
| Everyday: runs into something never told | K3Q89SDP355 | Wool Watch Cap | 14% | 14% | 27% | 13% | 62% | no |
| Everyday: a false lead | KSJC5Y5BP28 | Men's Corduroy Overshirt | 33% | 25% | 13% | 23% | 67% | yes |
| Everyday: runs into nothing and came back | K5MGXYYANMB | High-Visibility Safety Vest, Class 2 | 14% | 15% | 20% | 14% | 20% | yes |
| Everyday: runs into nothing and was kept | K5K93ZP3EFF | Soy Candle, Fig and Cedar, 11 oz | 9% | 11% | 11% | 11% | 3% | no |
| All test orders: the customer told a fact while being denied a return | KHEPFQW248M | Packable Rain Jacket, Taped Seams | 35% | 33% | 23% | 30% | 4% | no |
