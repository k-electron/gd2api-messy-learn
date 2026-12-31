# Report: live-test

> **PROVISIONAL: 8,503 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 4,370 of 9,410 past orders.**

Made 2026-12-31 02:51 UTC from 8,503 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.089 to -0.072), n = 7,237 of 3,301 customers<br>What M1 can show is limited: 137 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.089 to -0.072), n = 7,237 of 3,301 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 7,237 of 3,301 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.002). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.030 to -0.019), n = 7,237 of 3,301 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.2% (84.0% to 90.0%), n = 502<br>Google minus GBM, hard twins: right twins +8.6 (+4.4 to +12.6) points, n = 502<br>Hard pairs whose other customer told of something harmless here, 328: Google 85.4% (81.1% to 89.0%), GBM 77.7% (72.9% to 82.0%).<br>Hard pairs whose other customer told of something over, and said so, 88: Google 92.0% (84.5% to 97.7%), GBM 79.5% (70.0% to 87.5%).<br>Of these, an agent answered that it does not stand in the way, 48: Google 89.6% (77.8% to 97.9%), GBM 72.9% (59.0% to 83.4%).<br>Of these, an agent did not answer that it does not stand in the way, 40: Google 95.0% (83.5% to 100.0%), GBM 87.5% (73.9% to 97.5%).<br>Hard pairs whose other customer told of somebody else's problem, 86: Google 89.5% (81.3% to 95.3%), GBM 81.4% (71.9% to 89.5%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.1 to 3.8) points, n = 7,237 of 3,301 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.1 to +3.8) points, n = 7,237 of 3,301 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 80.9% (71.5% to 88.8%), n = 89<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 66.3% (56.0% to 75.3%), n = 89<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +14.6 (+6.6 to +22.7) points, n = 89<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 89 pairs: 80.9% (71.5% to 88.8%) with photos, 66.3% (56.0% to 75.3%) without. The photos move Google from the wrong customer to the right one in 14 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 56 pairs remain without the 33 in which a customer's words describe another view than the picture: 78.6% (66.2% to 89.3%) with photos, 62.5% (49.4% to 75.0%) without. The photos move Google from the wrong customer to the right one in 10 pairs and from the right one to the wrong one in 1.<br>All 98 hard pairs told by photo only: 82.7% (74.0% to 89.8%) with photos, 68.4% (58.6% to 77.5%) without. The photos move Google from the wrong customer to the right one in 15 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.6% (44.8% to 64.1%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.021 (-0.140 to 0.093), n = 131 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.000 (-0.002 to +0.002), n = 7,237 of 3,301 customers<br>The gain is too small to matter. |

## Everyday orders: 7,237, of 3,301 customers

Orders of one customer are alike, so they tell as much as 4,936 independent orders would about the true odds, and as 6,729 about what came back.

14.2% (13.4% to 15.0%) came back. Saying that of every order would give a log loss of 0.408 (0.393 to 0.423).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.827 (0.818 to 0.836) | 0.744 (0.728 to 0.760) | 0.360 (0.347 to 0.374) | 0.4 (0.3 to 0.7) | +0.4 (+0.1 to +0.7) |
| GBM | 0.837 (0.828 to 0.846) | 0.748 (0.732 to 0.764) | 0.358 (0.344 to 0.372) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google | 0.757 (0.745 to 0.768) | 0.721 (0.704 to 0.739) | 0.380 (0.366 to 0.393) | 3.4 (3.1 to 3.8) | +3.4 (+3.1 to +3.8) |
| GBM + Google | 0.837 (0.827 to 0.845) | 0.748 (0.732 to 0.764) | 0.359 (0.345 to 0.373) | 0.7 (0.5 to 1.0) | +0.1 (-0.2 to +0.3) |
| GBM, same formula without Google | 0.837 (0.828 to 0.846) | 0.748 (0.732 to 0.764) | 0.359 (0.345 to 0.372) | 0.6 (0.4 to 0.9) | -0.1 (-0.3 to +0.2) |
| GBM, tables only | 0.837 (0.828 to 0.846) | 0.746 (0.730 to 0.762) | 0.360 (0.346 to 0.373) | 0.4 (0.3 to 0.7) | +0.4 (+0.1 to +0.6) |
| GBM told the facts by hand | 0.839 (0.830 to 0.847) | 0.751 (0.736 to 0.767) | 0.357 (0.343 to 0.370) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.5) |
| Google, tables only | 0.781 (0.770 to 0.791) | 0.726 (0.709 to 0.743) | 0.370 (0.355 to 0.384) | 1.2 (1.0 to 1.5) | +1.1 (+0.8 to +1.5) |
| Average of GBM and Google | 0.813 (0.802 to 0.822) | 0.739 (0.723 to 0.756) | 0.364 (0.351 to 0.378) | 1.8 (1.5 to 2.1) | +1.8 (+1.5 to +2.1) |
| The product's past return rate | 0.765 (0.753 to 0.777) | 0.721 (0.704 to 0.738) | 0.370 (0.356 to 0.385) | 0.3 (0.2 to 0.6) | +0.1 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.808 (0.794 to 0.823) | 0.320 (0.306 to 0.334) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.013 to -0.007) | -0.004 (-0.007 to -0.001) | +0.002 (+0.000 to +0.003) |
| Regression minus Google | +0.071 (+0.062 to +0.079) | +0.023 (+0.015 to +0.031) | -0.019 (-0.024 to -0.015) |
| Regression minus GBM + Google | -0.009 (-0.012 to -0.006) | -0.004 (-0.007 to +0.000) | +0.001 (-0.000 to +0.003) |
| GBM minus Google | +0.081 (+0.072 to +0.089) | +0.027 (+0.019 to +0.035) | -0.021 (-0.026 to -0.017) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.002) | -0.001 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.080 (-0.087 to -0.072) | -0.027 (-0.034 to -0.019) | +0.021 (+0.016 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.5% (14.7% to 16.3%) | 27.9% (26.9% to 28.9%) | 46.2% (45.0% to 47.3%) |
| GBM | 16.3% (15.4% to 17.1%) | 28.4% (27.4% to 29.4%) | 47.1% (46.0% to 48.3%) |
| Google | 14.0% (13.2% to 14.9%) | 25.9% (24.8% to 27.0%) | 43.6% (42.3% to 44.7%) |
| GBM + Google | 16.2% (15.4% to 17.0%) | 28.5% (27.4% to 29.4%) | 47.0% (46.0% to 48.2%) |
| GBM, same formula without Google | 16.3% (15.4% to 17.1%) | 28.4% (27.4% to 29.4%) | 47.1% (46.0% to 48.3%) |
| GBM, tables only | 16.0% (15.1% to 16.8%) | 28.0% (26.9% to 29.0%) | 46.7% (45.5% to 47.8%) |
| GBM told the facts by hand | 16.7% (15.9% to 17.5%) | 28.6% (27.7% to 29.7%) | 47.4% (46.2% to 48.5%) |
| Google, tables only | 14.9% (14.1% to 15.7%) | 26.1% (25.1% to 27.1%) | 44.3% (43.1% to 45.5%) |
| Average of GBM and Google | 15.7% (14.8% to 16.4%) | 27.4% (26.3% to 28.4%) | 46.1% (44.9% to 47.2%) |
| The product's past return rate | 13.1% (12.2% to 14.0%) | 24.0% (22.9% to 25.0%) | 42.8% (41.6% to 44.0%) |
| True odds (the ceiling) | 24.9% (24.3% to 25.5%) | 39.0% (38.2% to 39.8%) | 56.5% (55.7% to 57.2%) |

## Twin orders: 1,266, of 1,266 customers

25.3% (23.0% to 27.6%) came back. Saying that of every order would give a log loss of 0.565 (0.540 to 0.590).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.535 (0.500 to 0.566) | 0.629 (0.595 to 0.662) | 0.577 (0.538 to 0.618) | 8.5 (8.0 to 9.2) | -8.5 (-9.1 to -7.9) |
| GBM | 0.672 (0.643 to 0.697) | 0.674 (0.641 to 0.706) | 0.544 (0.509 to 0.580) | 6.8 (6.2 to 7.4) | -6.8 (-7.4 to -6.2) |
| Google | 0.652 (0.622 to 0.679) | 0.671 (0.637 to 0.703) | 0.598 (0.568 to 0.629) | 8.7 (7.8 to 9.9) | +8.5 (+7.3 to +9.7) |
| GBM + Google | 0.728 (0.703 to 0.750) | 0.693 (0.660 to 0.725) | 0.528 (0.496 to 0.562) | 5.5 (5.0 to 6.1) | -5.5 (-6.1 to -5.0) |
| GBM, same formula without Google | 0.672 (0.643 to 0.697) | 0.674 (0.641 to 0.706) | 0.546 (0.510 to 0.583) | 7.3 (6.8 to 7.9) | -7.3 (-7.9 to -6.8) |
| GBM, tables only | 0.542 (0.507 to 0.574) | 0.627 (0.592 to 0.661) | 0.579 (0.539 to 0.621) | 8.9 (8.3 to 9.5) | -8.9 (-9.4 to -8.3) |
| GBM told the facts by hand | 0.796 (0.776 to 0.814) | 0.717 (0.684 to 0.749) | 0.509 (0.479 to 0.538) | 1.5 (1.1 to 2.2) | -1.5 (-2.1 to -1.0) |
| Google, tables only | 0.538 (0.502 to 0.571) | 0.629 (0.593 to 0.662) | 0.575 (0.537 to 0.615) | 7.1 (6.5 to 7.8) | -6.7 (-7.3 to -6.0) |
| Average of GBM and Google | 0.704 (0.678 to 0.728) | 0.689 (0.655 to 0.719) | 0.525 (0.498 to 0.552) | 2.9 (2.2 to 3.6) | +0.8 (+0.1 to +1.6) |
| The product's past return rate | 0.485 (0.450 to 0.519) | 0.607 (0.575 to 0.640) | 0.586 (0.545 to 0.626) | 8.8 (8.2 to 9.5) | -8.8 (-9.5 to -8.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.777 (0.746 to 0.805) | 0.471 (0.441 to 0.502) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.137 (-0.155 to -0.120) | -0.045 (-0.060 to -0.030) | +0.033 (+0.024 to +0.041) |
| Regression minus Google | -0.118 (-0.157 to -0.082) | -0.042 (-0.076 to -0.007) | -0.021 (-0.063 to +0.019) |
| Regression minus GBM + Google | -0.194 (-0.215 to -0.174) | -0.064 (-0.082 to -0.046) | +0.048 (+0.037 to +0.060) |
| GBM minus Google | +0.019 (-0.013 to +0.051) | +0.003 (-0.028 to +0.034) | -0.054 (-0.090 to -0.018) |
| GBM minus GBM + Google | -0.057 (-0.064 to -0.050) | -0.019 (-0.027 to -0.012) | +0.016 (+0.011 to +0.021) |
| Google minus GBM + Google | -0.076 (-0.103 to -0.048) | -0.022 (-0.047 to +0.003) | +0.070 (+0.038 to +0.102) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.1% (8.1% to 10.1%) | 17.4% (16.0% to 18.9%) | 31.0% (29.2% to 32.6%) |
| GBM | 10.3% (9.3% to 11.2%) | 20.2% (19.0% to 21.6%) | 36.1% (34.3% to 37.5%) |
| Google | 8.4% (7.4% to 9.2%) | 17.2% (15.8% to 18.4%) | 31.7% (30.2% to 33.4%) |
| GBM + Google | 11.5% (10.5% to 12.3%) | 20.6% (19.6% to 22.0%) | 37.3% (35.8% to 38.7%) |
| GBM, same formula without Google | 10.3% (9.3% to 11.2%) | 20.2% (19.0% to 21.6%) | 36.1% (34.3% to 37.5%) |
| GBM, tables only | 8.8% (7.9% to 9.9%) | 17.4% (16.0% to 18.8%) | 31.5% (29.6% to 33.2%) |
| GBM told the facts by hand | 11.6% (10.9% to 12.5%) | 22.9% (21.8% to 23.9%) | 39.8% (38.3% to 41.2%) |
| Google, tables only | 8.3% (7.3% to 9.5%) | 17.2% (15.9% to 18.7%) | 32.3% (30.6% to 34.0%) |
| Average of GBM and Google | 11.5% (10.4% to 12.3%) | 19.7% (18.5% to 21.1%) | 34.3% (32.5% to 35.7%) |
| The product's past return rate | 8.5% (7.9% to 9.3%) | 16.3% (15.3% to 17.3%) | 29.9% (28.5% to 31.3%) |
| True odds (the ceiling) | 14.5% (14.0% to 15.0%) | 26.5% (25.7% to 27.3%) | 46.0% (44.9% to 47.1%) |

## Twins: 633 pairs, 502 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 502 | All pairs, 633 | The other customer told something that is no problem with this product, 328 | The other customer told only of something that is over, and said so, 88 | The other customer told only of somebody else's problem, 86 | The other customer told nothing on the subject, 131 |
|---|---|---|---|---|---|---|
| Regression | 54.4% (49.8% to 58.7%) | 50.9% (46.9% to 54.8%) | 54.6% (49.2% to 60.4%) | 53.4% (42.0% to 63.7%) | 54.6% (44.2% to 65.1%) | 37.4% (29.6% to 46.6%) |
| GBM | 78.7% (74.9% to 82.3%) | 73.9% (70.4% to 77.2%) | 77.7% (72.9% to 82.3%) | 79.5% (70.0% to 87.5%) | 81.4% (71.9% to 89.5%) | 55.7% (47.2% to 64.1%) |
| Google | 87.2% (84.0% to 90.0%) | 86.3% (83.4% to 88.9%) | 85.4% (81.1% to 89.0%) | 92.0% (84.5% to 96.6%) | 89.5% (81.3% to 95.3%) | 82.4% (75.0% to 89.3%) |
| GBM + Google | 87.6% (84.5% to 90.4%) | 85.0% (82.0% to 87.7%) | 86.3% (82.1% to 89.9%) | 87.5% (79.0% to 94.3%) | 93.0% (85.6% to 97.7%) | 74.8% (66.7% to 82.4%) |
| GBM, same formula without Google | 78.7% (74.9% to 82.3%) | 73.9% (70.4% to 77.2%) | 77.7% (72.9% to 82.3%) | 79.5% (70.0% to 87.5%) | 81.4% (71.9% to 89.5%) | 55.7% (47.2% to 64.1%) |
| GBM, tables only | 55.2% (50.8% to 59.5%) | 51.0% (46.9% to 54.9%) | 53.3% (47.9% to 59.2%) | 59.1% (48.6% to 69.3%) | 58.1% (47.6% to 68.6%) | 35.1% (27.5% to 44.3%) |
| GBM told the facts by hand | 93.8% (91.4% to 95.8%) | 93.0% (90.8% to 95.0%) | 97.3% (94.9% to 98.8%) | 76.1% (65.9% to 85.2%) | 98.8% (93.7% to 100.0%) | 90.1% (83.8% to 94.7%) |
| Google, tables only | 56.4% (52.0% to 60.8%) | 52.4% (48.5% to 56.3%) | 52.4% (47.0% to 57.9%) | 64.8% (54.4% to 75.0%) | 62.8% (52.2% to 73.3%) | 37.4% (29.0% to 46.6%) |
| Average of GBM and Google | 88.6% (85.6% to 91.4%) | 86.9% (84.0% to 89.4%) | 86.6% (82.5% to 90.2%) | 93.2% (85.9% to 97.7%) | 91.9% (84.1% to 97.7%) | 80.2% (72.5% to 87.0%) |
| The product's past return rate | 50.0% (45.6% to 54.4%) | 50.0% (46.1% to 53.9%) | 50.0% (44.6% to 55.4%) | 50.0% (39.8% to 60.2%) | 50.0% (39.7% to 60.3%) | 50.0% (41.6% to 58.4%) |
| True odds (the ceiling) | 97.8% (96.1% to 99.0%) | 97.8% (96.3% to 98.9%) | 98.5% (96.5% to 99.7%) | 98.9% (93.8% to 100.0%) | 94.2% (87.1% to 98.8%) | 97.7% (93.5% to 100.0%) |
| Google, no photos | 84.3% (80.8% to 87.5%) | 82.2% (79.0% to 85.2%) | 81.4% (76.8% to 85.4%) | 90.9% (83.1% to 96.6%) | 88.4% (79.9% to 95.3%) | 74.1% (65.9% to 80.9%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (45.8% to 54.5%) | 50.2% (46.4% to 54.1%) |
| More returns refused | 49.9% (45.5% to 54.3%) | 50.0% (46.1% to 53.9%) |
| More text by the customer | 51.7% (47.3% to 56.1%) | 51.1% (47.2% to 55.0%) |
| More conversations | 51.1% (46.7% to 55.4%) | 50.1% (46.2% to 54.0%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 137 | 0.70 (0.58 to 0.80) | 0.73 (0.62 to 0.82) | 0.39 (0.23 to 0.55) | 0.75 (0.65 to 0.83) |
| Runs into something told in words only | 115 | 0.69 (0.54 to 0.80) | 0.72 (0.57 to 0.81) | 0.35 (0.16 to 0.53) | 0.72 (0.58 to 0.83) |
| Runs into something told by photo only (few) | 3 | -1.00 | -1.00 | -1.00 | -1.00 |
| Runs into something told in words and by photo (few) | 19 | 0.63 (0.17 to 0.88) | 0.69 (0.25 to 0.92) | 0.63 (0.21 to 0.84) | 0.77 (0.39 to 0.96) |
| Runs into something never told | 191 | 0.72 (0.63 to 0.80) | 0.73 (0.65 to 0.80) | 0.69 (0.60 to 0.77) | 0.73 (0.65 to 0.81) |
| Runs into nothing | 6,909 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.84) |
| False lead: told, but said to be over, or no problem here | 593 | 0.84 (0.81 to 0.87) | 0.84 (0.81 to 0.87) | 0.73 (0.69 to 0.77) | 0.84 (0.80 to 0.87) |
| Last contact by email | 2,569 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 1,795 | 0.81 (0.79 to 0.83) | 0.83 (0.81 to 0.84) | 0.74 (0.72 to 0.77) | 0.83 (0.80 to 0.84) |
| Last contact by phone | 2,873 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,232 | 0.78 (0.76 to 0.81) | 0.80 (0.77 to 0.82) | 0.74 (0.71 to 0.77) | 0.80 (0.77 to 0.82) |
| 2 or 3 conversations | 1,966 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.84) | 0.75 (0.73 to 0.78) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 2,065 | 0.82 (0.80 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.73 to 0.78) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 1,974 | 0.87 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.78 (0.75 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,437 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.75 (0.71 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return (few) | 36 | 0.64 (0.34 to 0.82) | 0.73 (0.46 to 0.89) | 0.59 (0.26 to 0.78) | 0.74 (0.47 to 0.89) |
| Never denied a return | 5,800 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.75 to 0.77) | 0.83 (0.82 to 0.85) |
| Had an approved return that was never sent | 1,527 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 12 | 0.61 | 0.64 | 0.78 | 0.68 |
| No approved return left unsent | 5,710 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 926 | 0.76 (0.73 to 0.79) | 0.77 (0.73 to 0.80) | 0.71 (0.67 to 0.74) | 0.76 (0.73 to 0.79) |
| Customer for a year or more | 6,311 | 0.83 (0.82 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 438 | 0.71 (0.65 to 0.76) | 0.74 (0.69 to 0.79) | 0.63 (0.56 to 0.68) | 0.74 (0.69 to 0.79) |
| On sale for 3 months or more | 6,799 | 0.84 (0.83 to 0.84) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 4,454 | 0.82 (0.80 to 0.83) | 0.83 (0.81 to 0.84) | 0.75 (0.74 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 2,783 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.77 (0.75 to 0.78) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 577 | 76.1% (72.4% to 79.5%) | 472 | 88.1% (84.9% to 90.8%) | 81.1% (77.4% to 84.5%) |
| told by photo only | 137 | 40.9% (32.1% to 49.6%) | 134 | 78.4% (70.7% to 85.1%) | 47.0% (38.1% to 56.0%) |
| told in words and by photo | 45 | 77.8% (63.5% to 89.1%) | 27 | 92.6% (76.6% to 100.0%) | 81.5% (63.3% to 96.3%) |
| never told | 185 | 2.7% (0.5% to 6.2%) | 0 | - | - |
| told less than 3 months ago | 55 | 67.3% (53.9% to 79.6%) | 28 | 96.4% (82.3% to 100.0%) | 85.7% (68.5% to 96.4%) |
| told 3 to 12 months ago | 175 | 73.1% (65.9% to 79.8%) | 145 | 89.0% (82.8% to 93.8%) | 71.7% (63.9% to 79.3%) |
| told 1 to 2 years ago | 167 | 69.5% (62.1% to 76.0%) | 145 | 85.5% (78.9% to 91.0%) | 78.6% (71.2% to 84.8%) |
| told more than 2 years ago | 362 | 68.8% (63.8% to 73.5%) | 315 | 84.4% (80.0% to 88.2%) | 71.8% (66.5% to 76.4%) |
| told by email | 309 | 67.0% (61.4% to 72.1%) | 270 | 85.6% (80.9% to 89.6%) | 70.0% (64.3% to 75.6%) |
| told by chat | 207 | 64.7% (58.0% to 71.3%) | 162 | 84.6% (78.2% to 89.5%) | 69.8% (62.3% to 76.5%) |
| told by phone | 243 | 77.8% (72.0% to 82.7%) | 201 | 88.6% (83.4% to 93.0%) | 82.6% (76.8% to 87.6%) |
| told no fact while being denied a return | 718 | 69.6% (66.1% to 73.0%) | 597 | 86.8% (83.8% to 89.3%) | 73.7% (70.0% to 77.4%) |
| told a fact while being denied a return | 41 | 73.2% (58.1% to 85.4%) | 36 | 77.8% (61.9% to 91.7%) | 77.8% (61.9% to 91.7%) |
| told no fact about a return approved but never sent | 750 | 69.9% (66.5% to 73.3%) | 628 | 86.5% (83.6% to 89.0%) | 73.9% (70.3% to 77.4%) |
| told a fact about a return approved but never sent (few) | 9 | 66.7% | 5 | 60.0% | 80.0% |
| 1 conversation | 120 | 70.8% (62.2% to 79.2%) | 107 | 86.9% (79.2% to 92.5%) | 78.5% (69.8% to 86.0%) |
| 2 or 3 conversations | 242 | 75.6% (69.8% to 81.0%) | 223 | 85.7% (80.4% to 90.1%) | 71.8% (65.5% to 77.6%) |
| 4 to 7 conversations | 233 | 67.8% (61.5% to 73.8%) | 191 | 87.4% (82.0% to 92.2%) | 79.6% (73.3% to 84.8%) |
| 8 or more conversations | 164 | 63.4% (55.4% to 70.7%) | 112 | 84.8% (77.0% to 91.1%) | 64.3% (55.1% to 73.2%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 61 | 9.8% (3.3% to 19.9%) | 37 | 70.3% (54.2% to 83.8%) | 86.5% (72.0% to 97.3%) | 126 | 1.6% (0.0% to 8.4%) |
| petite | 57 | 57.9% (44.8% to 71.2%) | 42 | 85.7% (72.2% to 95.2%) | 69.0% (54.0% to 83.3%) | 65 | 12.3% (4.7% to 22.6%) |
| tall | 52 | 61.5% (47.1% to 75.0%) | 36 | 83.3% (68.1% to 94.4%) | 72.2% (56.0% to 86.1%) | 41 | 0.0% (0.0% to 9.0%) |
| iphone_home | 41 | 75.6% (60.7% to 87.8%) | 37 | 89.2% (75.3% to 97.3%) | 94.6% (82.3% to 100.0%) | 57 | 0.0% (0.0% to 6.3%) |
| hates_assembly | 38 | 52.6% (36.8% to 68.4%) | 37 | 73.0% (57.0% to 86.6%) | 67.6% (51.3% to 81.1%) | 13 | 0.0% (0.0% to 22.8%) |
| hates_synthetics | 34 | 70.6% (53.6% to 85.3%) | 28 | 92.9% (77.3% to 100.0%) | 85.7% (68.5% to 96.4%) | 86 | 4.7% (1.1% to 11.5%) |
| android_home | 31 | 93.5% (79.3% to 100.0%) | 28 | 96.4% (82.3% to 100.0%) | 96.4% (82.3% to 100.0%) | 45 | 0.0% (0.0% to 7.9%) |
| no_apps | 30 | 93.3% (78.7% to 100.0%) | 30 | 100.0% (88.6% to 100.0%) | 96.7% (83.3% to 100.0%) | 18 | 5.6% (0.0% to 25.8%) |
| wide_feet (few) | 29 | 100.0% (88.3% to 100.0%) | 23 | 91.3% (73.2% to 100.0%) | 65.2% (44.9% to 82.6%) | 36 | 5.6% (0.0% to 18.2%) |
| wool_itch (few) | 28 | 92.9% (77.3% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 61.9% (40.9% to 81.0%) | 66 | 1.5% (0.0% to 8.1%) |
| tiny_counter (few) | 24 | 62.5% (41.7% to 79.2%) | 23 | 73.9% (53.5% to 91.3%) | 69.6% (49.1% to 87.0%) | 26 | 0.0% (0.0% to 12.9%) |
| sleeps_hot (few) | 23 | 95.7% (79.0% to 100.0%) | 22 | 95.5% (78.2% to 100.0%) | 77.3% (56.6% to 91.0%) | 14 | 7.1% (0.0% to 31.5%) |
| low_sugar (few) | 21 | 85.7% (65.4% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 62.5% (37.5% to 87.5%) | 15 | 0.0% (0.0% to 21.5%) |
| helps_parent (few) | 20 | 10.0% (0.0% to 30.1%) | 18 | 55.6% (33.3% to 77.8%) | 50.0% (27.8% to 72.2%) | 34 | 0.0% (0.0% to 11.0%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 20 | 0.0% (0.0% to 16.1%) |
| partner_vetoes (few) | 19 | 42.1% (22.2% to 65.0%) | 12 | 91.7% (64.6% to 100.0%) | 66.7% (39.1% to 91.7%) | 46 | 0.0% (0.0% to 8.8%) |
| vegan (few) | 19 | 100.0% (83.2% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 100.0% (75.8% to 100.0%) | 34 | 8.8% (0.0% to 23.0%) |
| between_sizes (few) | 18 | 72.2% (49.1% to 88.9%) | 15 | 80.0% (54.8% to 100.0%) | 66.7% (40.0% to 86.7%) | 64 | 14.1% (5.9% to 25.4%) |
| small_hands (few) | 17 | 82.3% (59.0% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 64.7% (41.2% to 88.2%) | 9 | 0.0% |
| fragrance_sensitive (few) | 15 | 100.0% (79.6% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 58.3% (31.9% to 83.3%) | 17 | 0.0% (0.0% to 19.4%) |
| induction_hob (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 61.5% (30.8% to 84.6%) | 21 | 0.0% (0.0% to 16.1%) |
| nickel_allergy (few) | 14 | 92.9% (68.5% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 41.7% (16.7% to 68.0%) | 10 | 0.0% (0.0% to 27.8%) |
| no_outdoor_space (few) | 14 | 100.0% (78.5% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 15 | 0.0% (0.0% to 20.4%) |
| no_plastic_food (few) | 13 | 100.0% (77.2% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 83.3% (55.2% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| back_injury (few) | 11 | 90.9% (62.3% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 16 | 12.5% (0.0% to 36.0%) |
| one_event (few) | 11 | 18.2% (0.0% to 47.7%) | 11 | 81.8% (52.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 22 | 0.0% (0.0% to 16.8%) |
| gluten_free (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 88.9% | 10 | 0.0% (0.0% to 27.8%) |
| old_wiring (few) | 10 | 40.0% (10.0% to 70.0%) | 10 | 80.0% (49.0% to 100.0%) | 70.0% (39.7% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 13 | 0.0% (0.0% to 24.2%) |
| picky_cat (few) | 9 | 55.6% | 8 | 75.0% | 75.0% | 15 | 13.3% (0.0% to 38.7%) |
| heavy_chewer (few) | 8 | 75.0% | 8 | 100.0% | 62.5% | 13 | 7.7% (0.0% to 33.3%) |
| weak_wifi (few) | 8 | 87.5% | 8 | 75.0% | 75.0% | 4 | 0.0% |
| low_vision (few) | 7 | 71.4% | 6 | 66.7% | 50.0% | 14 | 0.0% (0.0% to 22.8%) |
| narrow_feet (few) | 7 | 71.4% | 7 | 85.7% | 42.9% | 20 | 0.0% (0.0% to 16.8%) |
| small_apartment (few) | 7 | 71.4% | 6 | 100.0% | 100.0% | 16 | 6.2% (0.0% to 28.3%) |
| mouthing_toddler (few) | 6 | 33.3% | 6 | 66.7% | 83.3% | 14 | 0.0% (0.0% to 22.8%) |
| noise_sensitive (few) | 5 | 60.0% | 5 | 80.0% | 60.0% | 14 | 0.0% (0.0% to 21.5%) |
| big_head (few) | 4 | 100.0% | 4 | 100.0% | 75.0% | 4 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 7 | 42.9% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 9 | 0.0% |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 9 | 11.1% |
| wrist_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 6,870 | 126 | 0.949 (0.932 to 0.966) | 57.9% (48.6% to 68.0%) | 1.1% (0.8% to 1.4%) |
| twins | 1,266 | 633 | 0.927 (0.913 to 0.941) | 72.2% (68.6% to 75.7%) | 2.8% (1.7% to 4.5%) |

### What the photos add

Everyday orders with a photo in view, 2,783: ranking score 0.766 (0.747 to 0.783) with photos, 0.776 (0.758 to 0.792) without, difference -0.009 (-0.016 to -0.004).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 472 | 88.1% (84.9% to 90.9%) | 88.1% (84.9% to 91.1%) | +0.0 (-1.0 to +1.0) |
| told by photo only | 134 | 78.4% (70.7% to 85.1%) | 59.0% (50.5% to 66.9%) | +19.4 (+12.0 to +26.9) |
| told in words and by photo (few) | 27 | 92.6% (76.6% to 100.0%) | 92.6% (76.6% to 100.0%) | +0.0 (-14.3 to +14.3) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 174 | 131 | -0.02 (-0.13 to +0.09) | +0.03 (-0.07 to +0.13) | -0.02 (-0.12 to +0.07) |
| twins, over or somebody else's, against all others | 174 | 459 | -0.11 (-0.20 to -0.01) | -0.04 (-0.12 to +0.04) | -0.08 (-0.16 to -0.01) |
| twins, over | 88 | 131 | -0.08 (-0.21 to +0.06) | +0.06 (-0.05 to +0.17) | -0.03 (-0.13 to +0.08) |
| twins, somebody else's | 86 | 131 | +0.04 (-0.11 to +0.20) | -0.00 (-0.13 to +0.13) | -0.01 (-0.14 to +0.12) |
| twins, no problem with this product | 328 | 131 | +0.12 (+0.02 to +0.23) | +0.10 (-0.00 to +0.19) | +0.09 (-0.01 to +0.18) |
| everyday, any | 554 | 6005 | +0.09 (+0.02 to +0.16) | +0.05 (-0.00 to +0.10) | +0.05 (-0.00 to +0.10) |
| everyday, over | 20 | 6005 | +0.07 (-0.22 to +0.34) | +0.24 (+0.02 to +0.47) | +0.19 (-0.01 to +0.39) |
| everyday, no problem with this product | 537 | 6005 | +0.10 (+0.03 to +0.16) | +0.05 (-0.01 to +0.10) | +0.05 (-0.01 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 8,507 | 0 | 0 | 59,293,082 | 5,273 | 41,510 | 0.63 |
| test | tables | 8,505 | 0 | 0 | 35,481,755 | 3,292 | 24,889 | 0.48 |
| test | no_photos | 3,289 | 0 | 0 | 29,983,445 | 7,830 | 39,870 | 0.58 |
| past | messy | 4,370 | 0 | 0 | 18,490,400 | 3,184 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KV7GP9QKGQF | Glass Simmer Pot with Lid, 3 qt | 9% | 10% | 47% | 14% | 51% | no |
| Twins: told by photo only | KQHD3EFPE88 | Women's Chunky Open-Front Cardigan | 31% | 33% | 31% | 31% | 83% | no |
| Twins: told something that is no problem with this product | KZMWHS67HMC | Women's Tall Bootcut Jeans | 26% | 23% | 20% | 21% | 10% | no |
| Twins: told only old news or somebody else's problem | KMJH5W4GEE7 | Aluminum Moka Pot, 6 Cup | 10% | 11% | 15% | 11% | 12% | no |
| Twins: told nothing on the subject | KAMDVJS62EF | Bluetooth Item Trackers for Android, 4-Pack | 13% | 14% | 17% | 14% | 10% | no |
| Everyday: runs into something told in words | KZG8TD5Y9ZM | Women's Pleated Midi Skirt, Elastic Waist | 28% | 39% | 38% | 39% | 53% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 27% | 31% | yes |
| Everyday: runs into something never told | K9QRFSH2DDE | Women's Snap-Front House Dress | 29% | 23% | 27% | 22% | 47% | yes |
| Everyday: a false lead | KRKPSEVFZCA | Petite Knit Pajama Set | 13% | 13% | 13% | 13% | 10% | no |
| Everyday: runs into nothing and came back | KA6TK4H8958 | Women's Mohair-Blend Cardigan | 23% | 22% | 20% | 21% | 19% | yes |
| Everyday: runs into nothing and was kept | KETKWGYR4F4 | Picture Frames, 8 x 10 in, 6-Pack | 9% | 10% | 11% | 10% | 17% | no |
| All test orders: the customer told a fact while being denied a return | KBW3CM79J4V | World Spice Collection, 20 Jars | 5% | 3% | 26% | 4% | 2% | no |
