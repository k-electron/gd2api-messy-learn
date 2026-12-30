# Report: live-test

> **PROVISIONAL: 5,310 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 2,706 of 9,410 past orders.**

Made 2026-12-30 03:08 UTC from 5,310 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.084 (-0.094 to -0.073), n = 4,520 of 2,542 customers<br>What M1 can show is limited: 86 of these orders (1.9% (1.5% to 2.4%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.009 to 0.018) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.093 to -0.072), n = 4,520 of 2,542 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.002 (-0.003 to -0.001), n = 4,520 of 2,542 customers<br>With doubt about the formula's weights: -0.002 (-0.013 to +0.008). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.026 (-0.033 to -0.019), n = 4,520 of 2,542 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.7% (81.4% to 89.4%), n = 321<br>Google minus GBM, hard twins: right twins +6.9 (+1.6 to +12.2) points, n = 321<br>Hard pairs whose other customer told of something harmless here, 209: Google 82.8% (77.1% to 87.6%), GBM 77.0% (70.9% to 82.8%).<br>Hard pairs whose other customer told of something over, and said so, 56: Google 96.4% (87.9% to 100.0%), GBM 82.1% (70.2% to 91.1%).<br>Of these, an agent answered that it does not stand in the way, 32: Google 93.8% (79.8% to 100.0%), GBM 75.0% (57.9% to 90.6%).<br>Of these, an agent did not answer that it does not stand in the way (few), 24: Google 100.0% (86.2% to 100.0%), GBM 91.7% (74.2% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 56: Google 85.7% (74.3% to 94.6%), GBM 82.1% (70.2% to 91.1%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (2.9 to 3.8) points, n = 4,520 of 2,542 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+2.9 to +3.8) points, n = 4,520 of 2,542 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 77.1% (63.5% to 87.5%), n = 48<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 68.8% (54.7% to 81.2%), n = 48<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +8.3 (-1.5 to +18.8) points, n = 48<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 48 pairs: 77.1% (63.5% to 87.5%) with photos, 68.8% (54.7% to 81.2%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 27 pairs (few) remain without the 21 in which a customer's words describe another view than the picture: 74.1% (55.3% to 88.9%) with photos, 66.7% (47.8% to 85.2%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 54 hard pairs told by photo only: 79.6% (67.1% to 90.7%) with photos, 72.2% (59.1% to 83.3%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.6% (42.4% to 68.0%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.062 (-0.211 to 0.083), n = 74 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.001 to +0.004), n = 4,520 of 2,542 customers<br>The gain is too small to matter. |

## Everyday orders: 4,520, of 2,542 customers

Orders of one customer are alike, so they tell as much as 3,451 independent orders would about the true odds, and as 4,429 about what came back.

14.0% (13.0% to 15.0%) came back. Saying that of every order would give a log loss of 0.405 (0.386 to 0.424).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.824 (0.811 to 0.835) | 0.747 (0.726 to 0.766) | 0.355 (0.338 to 0.373) | 0.3 (0.2 to 0.7) | +0.3 (-0.1 to +0.7) |
| GBM | 0.834 (0.823 to 0.845) | 0.750 (0.729 to 0.770) | 0.354 (0.337 to 0.372) | 0.4 (0.2 to 0.8) | +0.2 (-0.2 to +0.5) |
| Google | 0.751 (0.736 to 0.765) | 0.724 (0.702 to 0.744) | 0.374 (0.357 to 0.391) | 3.4 (2.9 to 3.8) | +3.4 (+2.9 to +3.8) |
| GBM + Google | 0.832 (0.820 to 0.843) | 0.750 (0.729 to 0.769) | 0.355 (0.338 to 0.373) | 0.7 (0.4 to 1.1) | -0.6 (-0.9 to -0.2) |
| GBM, same formula without Google | 0.834 (0.823 to 0.845) | 0.750 (0.729 to 0.770) | 0.355 (0.337 to 0.373) | 0.8 (0.5 to 1.2) | -0.7 (-1.0 to -0.3) |
| GBM, tables only | 0.833 (0.821 to 0.844) | 0.747 (0.726 to 0.767) | 0.356 (0.339 to 0.373) | 0.4 (0.3 to 0.8) | +0.3 (-0.1 to +0.7) |
| GBM told the facts by hand | 0.837 (0.825 to 0.847) | 0.755 (0.734 to 0.774) | 0.351 (0.335 to 0.369) | 0.4 (0.3 to 0.8) | +0.2 (-0.2 to +0.5) |
| Google, tables only | 0.777 (0.763 to 0.790) | 0.729 (0.707 to 0.749) | 0.365 (0.348 to 0.382) | 1.2 (0.9 to 1.7) | +1.1 (+0.7 to +1.5) |
| Average of GBM and Google | 0.809 (0.796 to 0.821) | 0.742 (0.721 to 0.761) | 0.359 (0.343 to 0.376) | 1.8 (1.4 to 2.1) | +1.8 (+1.4 to +2.1) |
| The product's past return rate | 0.761 (0.745 to 0.776) | 0.724 (0.702 to 0.745) | 0.365 (0.348 to 0.383) | 0.4 (0.2 to 0.8) | +0.2 (-0.3 to +0.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.790 to 0.828) | 0.316 (0.298 to 0.334) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.015 to -0.007) | -0.003 (-0.007 to +0.001) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.062 to +0.083) | +0.024 (+0.013 to +0.035) | -0.018 (-0.025 to -0.012) |
| Regression minus GBM + Google | -0.009 (-0.013 to -0.005) | -0.003 (-0.007 to +0.002) | +0.000 (-0.002 to +0.003) |
| GBM minus Google | +0.084 (+0.073 to +0.094) | +0.026 (+0.016 to +0.037) | -0.020 (-0.025 to -0.013) |
| GBM minus GBM + Google | +0.002 (+0.001 to +0.003) | +0.000 (-0.001 to +0.002) | -0.001 (-0.002 to +0.000) |
| Google minus GBM + Google | -0.082 (-0.092 to -0.070) | -0.026 (-0.037 to -0.015) | +0.019 (+0.012 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.6% (14.5% to 16.6%) | 27.9% (26.6% to 29.2%) | 46.0% (44.6% to 47.5%) |
| GBM | 16.1% (15.0% to 17.2%) | 28.6% (27.2% to 29.8%) | 47.0% (45.6% to 48.5%) |
| Google | 13.8% (12.8% to 15.0%) | 25.8% (24.5% to 27.2%) | 43.1% (41.7% to 44.7%) |
| GBM + Google | 15.9% (14.8% to 17.0%) | 28.4% (27.0% to 29.6%) | 47.2% (45.9% to 48.7%) |
| GBM, same formula without Google | 16.1% (15.0% to 17.2%) | 28.6% (27.2% to 29.8%) | 47.0% (45.6% to 48.5%) |
| GBM, tables only | 16.0% (14.8% to 16.9%) | 27.9% (26.6% to 29.3%) | 46.6% (45.1% to 48.2%) |
| GBM told the facts by hand | 16.6% (15.5% to 17.6%) | 28.7% (27.5% to 30.1%) | 47.4% (46.0% to 48.8%) |
| Google, tables only | 15.0% (13.9% to 15.9%) | 26.0% (24.7% to 27.3%) | 44.0% (42.6% to 45.7%) |
| Average of GBM and Google | 15.7% (14.7% to 16.8%) | 26.8% (25.7% to 28.3%) | 45.7% (44.5% to 47.4%) |
| The product's past return rate | 13.2% (12.1% to 14.4%) | 23.7% (22.4% to 25.2%) | 42.5% (41.1% to 44.2%) |
| True odds (the ceiling) | 25.2% (24.5% to 25.9%) | 39.2% (38.2% to 40.3%) | 56.6% (55.5% to 57.6%) |

## Twin orders: 790, of 790 customers

27.5% (24.8% to 30.4%) came back. Saying that of every order would give a log loss of 0.588 (0.562 to 0.616).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.514 (0.467 to 0.559) | 0.622 (0.584 to 0.662) | 0.611 (0.562 to 0.661) | 8.7 (8.0 to 9.5) | -8.7 (-9.4 to -7.9) |
| GBM | 0.652 (0.613 to 0.689) | 0.660 (0.620 to 0.701) | 0.580 (0.534 to 0.625) | 7.1 (6.4 to 7.9) | -7.1 (-7.9 to -6.4) |
| Google | 0.616 (0.577 to 0.657) | 0.665 (0.625 to 0.708) | 0.625 (0.584 to 0.664) | 9.7 (8.5 to 11.3) | +9.3 (+7.7 to +10.9) |
| GBM + Google | 0.660 (0.623 to 0.698) | 0.663 (0.624 to 0.704) | 0.583 (0.537 to 0.629) | 8.0 (7.2 to 8.7) | -8.0 (-8.7 to -7.2) |
| GBM, same formula without Google | 0.652 (0.613 to 0.689) | 0.660 (0.620 to 0.701) | 0.587 (0.540 to 0.634) | 8.4 (7.7 to 9.2) | -8.4 (-9.2 to -7.7) |
| GBM, tables only | 0.514 (0.468 to 0.560) | 0.614 (0.575 to 0.655) | 0.617 (0.566 to 0.667) | 9.2 (8.5 to 9.9) | -9.2 (-9.9 to -8.5) |
| GBM told the facts by hand | 0.787 (0.760 to 0.812) | 0.711 (0.670 to 0.752) | 0.534 (0.495 to 0.572) | 2.0 (1.3 to 2.8) | -1.8 (-2.6 to -1.0) |
| Google, tables only | 0.510 (0.459 to 0.558) | 0.621 (0.581 to 0.665) | 0.608 (0.559 to 0.657) | 7.3 (6.5 to 8.3) | -6.6 (-7.5 to -5.8) |
| Average of GBM and Google | 0.674 (0.639 to 0.710) | 0.681 (0.641 to 0.723) | 0.549 (0.513 to 0.584) | 3.0 (2.4 to 4.2) | +1.1 (+0.1 to +2.1) |
| The product's past return rate | 0.468 (0.423 to 0.514) | 0.595 (0.556 to 0.636) | 0.623 (0.573 to 0.673) | 8.9 (8.1 to 9.7) | -8.9 (-9.7 to -8.1) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.788 (0.750 to 0.823) | 0.480 (0.442 to 0.519) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.139 (-0.162 to -0.117) | -0.039 (-0.057 to -0.020) | +0.032 (+0.021 to +0.042) |
| Regression minus Google | -0.102 (-0.154 to -0.049) | -0.043 (-0.088 to -0.001) | -0.014 (-0.064 to +0.040) |
| Regression minus GBM + Google | -0.146 (-0.172 to -0.122) | -0.042 (-0.061 to -0.021) | +0.028 (+0.018 to +0.038) |
| GBM minus Google | +0.036 (-0.009 to +0.081) | -0.005 (-0.043 to +0.035) | -0.045 (-0.092 to +0.002) |
| GBM minus GBM + Google | -0.008 (-0.014 to -0.001) | -0.003 (-0.008 to +0.002) | -0.003 (-0.007 to -0.000) |
| Google minus GBM + Google | -0.044 (-0.089 to +0.003) | +0.002 (-0.040 to +0.043) | +0.042 (-0.008 to +0.090) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.7% (8.3% to 10.6%) | 18.1% (16.1% to 19.7%) | 30.2% (27.9% to 32.2%) |
| GBM | 10.2% (9.3% to 11.4%) | 20.4% (18.8% to 21.9%) | 34.8% (32.6% to 36.7%) |
| Google | 7.5% (6.3% to 8.6%) | 16.3% (14.5% to 17.8%) | 30.6% (28.5% to 32.6%) |
| GBM + Google | 10.6% (9.7% to 11.9%) | 20.4% (18.7% to 21.8%) | 35.6% (33.3% to 37.4%) |
| GBM, same formula without Google | 10.2% (9.3% to 11.4%) | 20.4% (18.8% to 21.9%) | 34.8% (32.6% to 36.7%) |
| GBM, tables only | 9.3% (8.3% to 10.7%) | 17.7% (15.6% to 19.5%) | 29.7% (27.9% to 32.4%) |
| GBM told the facts by hand | 11.3% (10.4% to 12.4%) | 22.2% (20.9% to 23.5%) | 38.9% (37.3% to 40.7%) |
| Google, tables only | 8.0% (6.8% to 9.6%) | 17.1% (15.2% to 18.7%) | 31.8% (29.5% to 33.8%) |
| Average of GBM and Google | 11.4% (10.1% to 12.2%) | 19.2% (17.6% to 20.8%) | 33.2% (31.2% to 35.3%) |
| The product's past return rate | 8.7% (7.9% to 9.6%) | 16.3% (15.1% to 17.3%) | 30.3% (28.4% to 31.6%) |
| True odds (the ceiling) | 14.4% (13.7% to 15.0%) | 26.2% (25.2% to 27.2%) | 45.5% (44.2% to 46.9%) |

## Twins: 395 pairs, 321 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 321 | All pairs, 395 | The other customer told something that is no problem with this product, 209 | The other customer told only of something that is over, and said so, 56 | The other customer told only of somebody else's problem, 56 | The other customer told nothing on the subject, 74 |
|---|---|---|---|---|---|---|
| Regression | 52.6% (47.2% to 58.3%) | 50.1% (45.1% to 55.0%) | 52.1% (45.4% to 58.9%) | 58.9% (45.9% to 73.2%) | 48.2% (35.7% to 61.0%) | 39.2% (28.4% to 50.6%) |
| GBM | 78.8% (74.0% to 83.2%) | 73.4% (68.8% to 77.7%) | 77.0% (70.9% to 82.8%) | 82.1% (70.2% to 92.9%) | 82.1% (70.2% to 91.1%) | 50.0% (38.9% to 61.1%) |
| Google | 85.7% (81.4% to 89.4%) | 84.8% (80.9% to 88.1%) | 82.8% (77.1% to 87.6%) | 96.4% (87.9% to 100.0%) | 85.7% (74.3% to 94.6%) | 81.1% (70.7% to 90.5%) |
| GBM + Google | 81.0% (76.3% to 85.4%) | 77.0% (72.6% to 81.0%) | 80.9% (75.0% to 86.1%) | 80.4% (68.2% to 91.1%) | 82.1% (70.2% to 91.1%) | 59.5% (48.1% to 70.3%) |
| GBM, same formula without Google | 78.8% (74.0% to 83.2%) | 73.4% (68.8% to 77.7%) | 77.0% (70.9% to 82.8%) | 82.1% (70.2% to 92.9%) | 82.1% (70.2% to 91.1%) | 50.0% (38.9% to 61.1%) |
| GBM, tables only | 54.2% (48.7% to 59.6%) | 50.4% (45.5% to 55.3%) | 51.2% (44.0% to 57.9%) | 62.5% (49.4% to 76.8%) | 57.1% (44.1% to 69.6%) | 33.8% (23.0% to 45.1%) |
| GBM told the facts by hand | 95.3% (92.4% to 97.5%) | 94.2% (91.4% to 96.5%) | 99.0% (96.6% to 100.0%) | 78.6% (66.2% to 89.3%) | 98.2% (90.5% to 100.0%) | 89.2% (80.1% to 96.0%) |
| Google, tables only | 57.0% (51.5% to 62.6%) | 53.4% (48.5% to 58.3%) | 51.2% (44.5% to 57.9%) | 73.2% (60.4% to 84.0%) | 62.5% (49.4% to 75.0%) | 37.8% (27.0% to 49.2%) |
| Average of GBM and Google | 88.2% (84.2% to 91.6%) | 86.3% (82.6% to 89.6%) | 86.1% (80.8% to 90.4%) | 94.6% (85.4% to 100.0%) | 89.3% (78.5% to 96.4%) | 78.4% (67.7% to 87.8%) |
| The product's past return rate | 50.0% (44.6% to 55.4%) | 50.0% (45.1% to 54.9%) | 50.0% (43.3% to 56.7%) | 50.0% (37.3% to 62.7%) | 50.0% (37.3% to 62.7%) | 50.0% (38.9% to 61.1%) |
| True odds (the ceiling) | 97.5% (95.2% to 99.1%) | 97.7% (95.7% to 99.0%) | 98.1% (95.2% to 99.5%) | 100.0% (93.6% to 100.0%) | 92.9% (83.0% to 98.2%) | 98.7% (92.7% to 100.0%) |
| Google, no photos | 84.4% (80.0% to 88.2%) | 82.0% (77.9% to 85.6%) | 80.4% (74.5% to 85.2%) | 96.4% (87.9% to 100.0%) | 87.5% (76.4% to 96.4%) | 71.6% (60.5% to 81.1%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.3% (44.9% to 55.8%) | 50.4% (45.5% to 55.3%) |
| More returns refused | 49.8% (44.4% to 55.3%) | 50.0% (45.1% to 54.9%) |
| More text by the customer | 53.7% (48.3% to 59.1%) | 52.1% (47.2% to 57.0%) |
| More conversations | 52.0% (46.6% to 57.4%) | 50.0% (45.1% to 54.9%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 86 | 0.72 (0.57 to 0.83) | 0.75 (0.61 to 0.86) | 0.46 (0.27 to 0.63) | 0.74 (0.58 to 0.85) |
| Runs into something told in words only | 74 | 0.73 (0.57 to 0.84) | 0.75 (0.60 to 0.86) | 0.41 (0.18 to 0.60) | 0.74 (0.57 to 0.84) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 11 | 0.66 (0.08 to 0.94) | 0.75 (0.16 to 0.98) | 0.70 (0.06 to 0.97) | 0.71 (0.09 to 0.96) |
| Runs into something never told | 110 | 0.70 (0.58 to 0.80) | 0.71 (0.59 to 0.80) | 0.68 (0.57 to 0.78) | 0.70 (0.58 to 0.80) |
| Runs into nothing | 4,324 | 0.83 (0.82 to 0.84) | 0.84 (0.82 to 0.85) | 0.74 (0.73 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 375 | 0.86 (0.82 to 0.89) | 0.85 (0.81 to 0.88) | 0.73 (0.66 to 0.78) | 0.85 (0.80 to 0.88) |
| Last contact by email | 1,601 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by chat | 1,117 | 0.81 (0.78 to 0.83) | 0.82 (0.79 to 0.84) | 0.74 (0.71 to 0.77) | 0.82 (0.79 to 0.84) |
| Last contact by phone | 1,802 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.86) |
| 1 conversation | 777 | 0.77 (0.74 to 0.80) | 0.79 (0.76 to 0.82) | 0.74 (0.70 to 0.78) | 0.78 (0.75 to 0.81) |
| 2 or 3 conversations | 1,227 | 0.82 (0.80 to 0.84) | 0.83 (0.80 to 0.85) | 0.76 (0.73 to 0.78) | 0.82 (0.80 to 0.85) |
| 4 to 7 conversations | 1,274 | 0.82 (0.79 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| 8 or more conversations | 1,242 | 0.86 (0.85 to 0.88) | 0.87 (0.85 to 0.89) | 0.77 (0.74 to 0.79) | 0.87 (0.85 to 0.89) |
| Was denied a return before | 887 | 0.84 (0.81 to 0.86) | 0.85 (0.82 to 0.87) | 0.74 (0.70 to 0.77) | 0.85 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 16 | 0.79 (0.44 to 0.94) | 0.82 (0.42 to 0.96) | 0.56 (-0.02 to 0.89) | 0.83 (0.46 to 0.96) |
| Never denied a return | 3,633 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.81 to 0.84) |
| Had an approved return that was never sent | 933 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.86) | 0.76 (0.72 to 0.79) | 0.84 (0.81 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 7 | 0.54 | 0.57 | 0.75 | 0.54 |
| No approved return left unsent | 3,587 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.84) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 567 | 0.75 (0.70 to 0.79) | 0.76 (0.71 to 0.80) | 0.69 (0.64 to 0.74) | 0.76 (0.71 to 0.79) |
| Customer for a year or more | 3,953 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 277 | 0.71 (0.64 to 0.78) | 0.75 (0.68 to 0.81) | 0.61 (0.53 to 0.69) | 0.75 (0.68 to 0.81) |
| On sale for 3 months or more | 4,243 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 2,789 | 0.81 (0.79 to 0.83) | 0.82 (0.81 to 0.84) | 0.74 (0.72 to 0.76) | 0.82 (0.80 to 0.83) |
| At least one photo | 1,731 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.76 (0.74 to 0.79) | 0.85 (0.83 to 0.86) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 367 | 75.8% (71.1% to 80.3%) | 301 | 87.0% (82.8% to 90.7%) | 81.1% (76.3% to 85.1%) |
| told by photo only | 81 | 42.0% (31.8% to 52.8%) | 80 | 76.2% (65.9% to 85.0%) | 43.8% (33.4% to 55.0%) |
| told in words and by photo (few) | 25 | 80.0% (60.7% to 95.8%) | 14 | 85.7% (60.1% to 100.0%) | 78.6% (52.4% to 100.0%) |
| never told | 106 | 1.9% (0.0% to 6.6%) | 0 | - | - |
| told less than 3 months ago | 39 | 66.7% (50.8% to 80.5%) | 18 | 100.0% (82.4% to 100.0%) | 77.8% (54.8% to 94.4%) |
| told 3 to 12 months ago | 108 | 74.1% (64.8% to 81.6%) | 90 | 88.9% (80.7% to 94.4%) | 71.1% (61.0% to 80.0%) |
| told 1 to 2 years ago | 110 | 69.1% (59.9% to 77.3%) | 94 | 85.1% (76.5% to 92.5%) | 83.0% (74.1% to 89.4%) |
| told more than 2 years ago | 216 | 69.4% (63.0% to 75.7%) | 193 | 81.3% (75.3% to 86.5%) | 69.4% (62.6% to 75.6%) |
| told by email | 186 | 66.7% (59.6% to 73.7%) | 162 | 82.7% (75.9% to 88.3%) | 70.4% (62.9% to 77.2%) |
| told by chat | 130 | 69.2% (60.6% to 77.1%) | 102 | 83.3% (74.9% to 90.2%) | 67.7% (57.8% to 77.5%) |
| told by phone | 157 | 75.2% (67.8% to 81.5%) | 131 | 88.5% (82.0% to 93.2%) | 81.7% (74.2% to 87.8%) |
| told no fact while being denied a return | 453 | 70.0% (65.6% to 74.1%) | 376 | 85.4% (81.4% to 88.8%) | 72.9% (68.2% to 77.1%) |
| told a fact while being denied a return (few) | 20 | 75.0% (53.1% to 90.1%) | 19 | 73.7% (51.2% to 94.7%) | 84.2% (62.4% to 100.0%) |
| told no fact about a return approved but never sent | 465 | 70.3% (66.0% to 74.6%) | 391 | 84.9% (81.0% to 88.2%) | 73.4% (68.8% to 77.8%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 74 | 70.3% (59.1% to 79.7%) | 64 | 85.9% (75.4% to 93.8%) | 75.0% (63.2% to 85.9%) |
| 2 or 3 conversations | 159 | 74.2% (66.9% to 80.5%) | 146 | 84.2% (77.5% to 89.7%) | 71.9% (64.1% to 78.8%) |
| 4 to 7 conversations | 144 | 68.8% (60.8% to 76.4%) | 119 | 85.7% (78.3% to 91.6%) | 81.5% (73.6% to 88.2%) |
| 8 or more conversations | 96 | 65.6% (55.4% to 74.8%) | 66 | 83.3% (72.6% to 92.4%) | 60.6% (48.5% to 72.7%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall | 38 | 60.5% (43.6% to 78.4%) | 27 | 77.8% (59.2% to 92.6%) | 66.7% (47.8% to 85.2%) | 25 | 0.0% (0.0% to 14.3%) |
| orders_to_compare | 35 | 8.6% (0.0% to 22.4%) | 23 | 60.9% (40.8% to 82.6%) | 82.6% (62.9% to 95.7%) | 69 | 1.5% (0.0% to 7.8%) |
| petite | 35 | 57.1% (40.0% to 72.3%) | 26 | 84.6% (66.5% to 96.2%) | 65.4% (46.2% to 84.6%) | 43 | 7.0% (0.0% to 18.6%) |
| iphone_home (few) | 29 | 72.4% (54.3% to 89.7%) | 27 | 92.6% (76.6% to 100.0%) | 96.3% (81.7% to 100.0%) | 42 | 0.0% (0.0% to 8.4%) |
| hates_assembly (few) | 21 | 42.9% (23.8% to 66.7%) | 20 | 70.0% (48.1% to 90.0%) | 60.0% (38.7% to 80.0%) | 5 | 0.0% |
| hates_synthetics (few) | 21 | 76.2% (54.6% to 92.1%) | 18 | 94.4% (74.2% to 100.0%) | 88.9% (67.2% to 100.0%) | 61 | 3.3% (0.0% to 11.3%) |
| no_apps (few) | 21 | 95.2% (77.3% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 95.2% (77.3% to 100.0%) | 10 | 0.0% (0.0% to 27.8%) |
| wide_feet (few) | 21 | 100.0% (84.5% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 76.5% (52.7% to 94.1%) | 19 | 5.3% (0.0% to 24.7%) |
| android_home (few) | 20 | 90.0% (69.9% to 100.0%) | 18 | 94.4% (74.2% to 100.0%) | 100.0% (82.4% to 100.0%) | 32 | 0.0% (0.0% to 10.7%) |
| wool_itch (few) | 18 | 100.0% (82.4% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 38 | 0.0% (0.0% to 9.2%) |
| low_sugar (few) | 14 | 85.7% (60.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 70.0% (39.7% to 100.0%) | 9 | 0.0% |
| no_drilling (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 76.9% (49.7% to 100.0%) | 15 | 0.0% (0.0% to 20.4%) |
| sleeps_hot (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 76.9% (49.7% to 100.0%) | 9 | 11.1% |
| tiny_counter (few) | 13 | 76.9% (49.7% to 100.0%) | 13 | 76.9% (49.7% to 100.0%) | 53.8% (23.1% to 76.9%) | 19 | 0.0% (0.0% to 16.8%) |
| vegan (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 100.0% | 100.0% | 20 | 15.0% (0.0% to 36.0%) |
| between_sizes (few) | 12 | 66.7% (39.1% to 91.7%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 42 | 11.9% (2.4% to 25.0%) |
| helps_parent (few) | 12 | 8.3% (0.0% to 35.4%) | 10 | 50.0% (20.0% to 80.0%) | 50.0% (20.0% to 80.0%) | 26 | 0.0% (0.0% to 13.8%) |
| induction_hob (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 60.0% (30.0% to 90.0%) | 13 | 0.0% (0.0% to 24.2%) |
| nickel_allergy (few) | 10 | 90.0% (59.6% to 100.0%) | 8 | 87.5% | 50.0% | 7 | 0.0% |
| fragrance_sensitive (few) | 9 | 100.0% | 7 | 100.0% | 57.1% | 11 | 0.0% (0.0% to 27.8%) |
| no_plastic_food (few) | 9 | 100.0% | 9 | 88.9% | 77.8% | 7 | 0.0% |
| partner_vetoes (few) | 9 | 44.4% | 4 | 100.0% | 50.0% | 30 | 0.0% (0.0% to 12.1%) |
| small_hands (few) | 9 | 66.7% | 9 | 77.8% | 55.6% | 4 | 0.0% |
| big_dog (few) | 8 | 100.0% | 7 | 71.4% | 57.1% | 8 | 0.0% |
| no_outdoor_space (few) | 8 | 100.0% | 5 | 100.0% | 80.0% | 9 | 0.0% |
| one_event (few) | 8 | 12.5% | 8 | 87.5% | 50.0% | 16 | 0.0% (0.0% to 22.8%) |
| old_wiring (few) | 6 | 33.3% | 6 | 66.7% | 66.7% | 4 | 0.0% |
| gluten_free (few) | 5 | 100.0% | 4 | 100.0% | 75.0% | 10 | 0.0% (0.0% to 27.8%) |
| heavy_chewer (few) | 5 | 80.0% | 5 | 100.0% | 40.0% | 8 | 12.5% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 10 | 0.0% (0.0% to 27.8%) |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 8 | 12.5% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 10 | 10.0% (0.0% to 40.4%) |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 8 | 0.0% |
| narrow_feet (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 16 | 0.0% (0.0% to 19.4%) |
| picky_cat (few) | 3 | 66.7% | 3 | 66.7% | 100.0% | 7 | 14.3% |
| weak_wifi (few) | 3 | 100.0% | 3 | 66.7% | 100.0% | 3 | 0.0% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 5 | 20.0% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| noise_sensitive (few) | 2 | 50.0% | 2 | 50.0% | 0.0% | 9 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 4 | 25.0% |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| wrist_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 4,303 | 78 | 0.953 (0.928 to 0.972) | 61.5% (50.0% to 72.2%) | 0.9% (0.6% to 1.3%) |
| twins | 790 | 395 | 0.922 (0.902 to 0.940) | 71.9% (67.1% to 76.5%) | 2.8% (1.3% to 4.9%) |

### What the photos add

Everyday orders with a photo in view, 1,730: ranking score 0.764 (0.741 to 0.785) with photos, 0.775 (0.752 to 0.795) without, difference -0.010 (-0.018 to -0.003).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 301 | 87.0% (82.8% to 90.7%) | 87.4% (83.2% to 91.0%) | -0.3 (-1.8 to +1.1) |
| told by photo only | 80 | 76.2% (65.9% to 85.0%) | 61.3% (50.0% to 72.5%) | +15.0 (+6.2 to +23.8) |
| told in words and by photo (few) | 14 | 85.7% (60.1% to 100.0%) | 85.7% (60.1% to 100.0%) | +0.0 (-23.3 to +23.3) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 112 | 74 | -0.06 (-0.21 to +0.08) | +0.02 (-0.10 to +0.13) | -0.04 (-0.15 to +0.08) |
| twins, over or somebody else's, against all others | 112 | 283 | -0.17 (-0.31 to -0.04) | -0.04 (-0.13 to +0.07) | -0.08 (-0.18 to +0.02) |
| twins, over | 56 | 74 | -0.15 (-0.33 to +0.02) | +0.01 (-0.13 to +0.14) | -0.08 (-0.21 to +0.05) |
| twins, somebody else's | 56 | 74 | +0.03 (-0.16 to +0.23) | +0.02 (-0.14 to +0.17) | +0.00 (-0.16 to +0.16) |
| twins, no problem with this product | 209 | 74 | +0.15 (+0.02 to +0.29) | +0.07 (-0.04 to +0.18) | +0.06 (-0.06 to +0.17) |
| everyday, any | 347 | 3772 | +0.09 (+0.01 to +0.18) | +0.03 (-0.03 to +0.10) | +0.03 (-0.04 to +0.10) |
| everyday, over | 11 | 3772 | -0.17 (-0.51 to +0.26) | +0.11 (-0.15 to +0.46) | +0.01 (-0.24 to +0.32) |
| everyday, no problem with this product | 338 | 3772 | +0.09 (+0.01 to +0.18) | +0.03 (-0.03 to +0.10) | +0.03 (-0.04 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 5,310 | 0 | 0 | 36,781,059 | 5,238 | 41,484 | 0.63 |
| test | tables | 5,311 | 0 | 0 | 22,069,418 | 3,264 | 24,889 | 0.48 |
| test | no_photos | 2,036 | 0 | 0 | 18,521,537 | 7,846 | 39,844 | 0.58 |
| past | messy | 2,706 | 0 | 0 | 11,522,226 | 3,211 | 27,240 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K8Y2Z2NM58A | Streaming Stick 4K+, Voice Remote | 9% | 17% | 50% | 18% | 38% | no |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 21% | 26% | no |
| Twins: told something that is no problem with this product | KN2GNHHFM8P | Women's Faux Leather Biker Jacket | 20% | 21% | 22% | 21% | 13% | no |
| Twins: told only old news or somebody else's problem | KH44CZAYRKH | Wet Cat Food Variety Pack, 24 x 3 oz | 4% | 4% | 15% | 4% | 2% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 18% | 7% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 30% | 70% | yes |
| Everyday: runs into something a photo showed | KCP9WZ9Y36A | Women's Single-Breasted Blazer | 28% | 29% | 36% | 27% | 40% | yes |
| Everyday: runs into something never told | K3Q89SDP355 | Wool Watch Cap | 14% | 14% | 27% | 13% | 62% | no |
| Everyday: a false lead | K3NA2PE9TK9 | Digital Sports Watch, Water Resistant | 9% | 9% | 13% | 9% | 8% | no |
| Everyday: runs into nothing and came back | K3YF4F74NBV | Women's Half-Zip Fleece Pullover | 36% | 34% | 20% | 34% | 22% | yes |
| Everyday: runs into nothing and was kept | KSYR8W3GYT7 | Console Charging Dock with Cooling Fan | 7% | 7% | 11% | 7% | 4% | no |
| All test orders: the customer told a fact while being denied a return | KX2XHACWW5G | Laundry Detergent Sheets, 120 Loads | 5% | 5% | 21% | 5% | 8% | no |
