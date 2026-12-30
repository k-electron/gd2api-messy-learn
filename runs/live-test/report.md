# Report: live-test

> **PROVISIONAL: 5,576 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 2,843 of 9,410 past orders.**

Made 2026-12-30 06:15 UTC from 5,576 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.083 (-0.093 to -0.072), n = 4,744 of 2,606 customers<br>What M1 can show is limited: 88 of these orders (1.8% (1.5% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.009 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.092 to -0.071), n = 4,744 of 2,606 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.003 (-0.004 to -0.001), n = 4,744 of 2,606 customers<br>With doubt about the formula's weights: -0.003 (-0.013 to +0.008). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.032 to -0.018), n = 4,744 of 2,606 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.4% (82.3% to 89.9%), n = 337<br>Google minus GBM, hard twins: right twins +8.0 (+2.8 to +13.4) points, n = 337<br>Hard pairs whose other customer told of something harmless here, 219: Google 83.6% (78.1% to 88.1%), GBM 76.7% (70.7% to 82.2%).<br>Hard pairs whose other customer told of something over, and said so, 60: Google 96.7% (88.6% to 100.0%), GBM 80.0% (68.2% to 90.0%).<br>Of these, an agent answered that it does not stand in the way, 33: Google 93.9% (80.4% to 100.0%), GBM 72.7% (55.8% to 87.9%).<br>Of these, an agent did not answer that it does not stand in the way (few), 27: Google 100.0% (87.5% to 100.0%), GBM 88.9% (71.9% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 58: Google 86.2% (75.1% to 94.8%), GBM 82.8% (71.1% to 91.4%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (2.9 to 3.8) points, n = 4,744 of 2,606 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+2.9 to +3.8) points, n = 4,744 of 2,606 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.0% (64.8% to 88.0%), n = 50<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 68.0% (54.0% to 80.0%), n = 50<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +10.0 (-0.1 to +20.2) points, n = 50<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 50 pairs: 78.0% (64.8% to 88.0%) with photos, 68.0% (54.0% to 80.0%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 29 pairs (few) remain without the 21 in which a customer's words describe another view than the picture: 75.9% (57.9% to 89.7%) with photos, 65.5% (47.3% to 82.8%) without. The photos move Google from the wrong customer to the right one in 4 pairs and from the right one to the wrong one in 1.<br>All 56 hard pairs told by photo only: 80.4% (68.2% to 89.3%) with photos, 71.4% (58.5% to 82.1%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.4% (42.4% to 67.6%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.034 (-0.178 to 0.116), n = 79 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.001 to +0.003), n = 4,744 of 2,606 customers<br>The gain is too small to matter. |

## Everyday orders: 4,744, of 2,606 customers

Orders of one customer are alike, so they tell as much as 3,623 independent orders would about the true odds, and as 4,603 about what came back.

13.7% (12.7% to 14.7%) came back. Saying that of every order would give a log loss of 0.400 (0.382 to 0.417).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.825 (0.813 to 0.836) | 0.745 (0.725 to 0.766) | 0.352 (0.336 to 0.368) | 0.3 (0.2 to 0.7) | +0.3 (-0.0 to +0.7) |
| GBM | 0.835 (0.823 to 0.845) | 0.748 (0.728 to 0.769) | 0.351 (0.335 to 0.367) | 0.4 (0.2 to 0.8) | +0.2 (-0.2 to +0.5) |
| Google | 0.752 (0.737 to 0.766) | 0.721 (0.700 to 0.742) | 0.371 (0.355 to 0.387) | 3.4 (2.9 to 3.8) | +3.4 (+2.9 to +3.8) |
| GBM + Google | 0.832 (0.820 to 0.842) | 0.748 (0.728 to 0.768) | 0.352 (0.335 to 0.368) | 0.8 (0.5 to 1.1) | -0.6 (-1.0 to -0.2) |
| GBM, same formula without Google | 0.835 (0.823 to 0.845) | 0.748 (0.728 to 0.769) | 0.352 (0.335 to 0.368) | 0.9 (0.6 to 1.3) | -0.7 (-1.1 to -0.4) |
| GBM, tables only | 0.834 (0.822 to 0.844) | 0.745 (0.725 to 0.765) | 0.353 (0.337 to 0.369) | 0.4 (0.3 to 0.8) | +0.3 (-0.1 to +0.7) |
| GBM told the facts by hand | 0.836 (0.825 to 0.847) | 0.752 (0.732 to 0.774) | 0.348 (0.332 to 0.364) | 0.4 (0.3 to 0.8) | +0.2 (-0.2 to +0.5) |
| Google, tables only | 0.777 (0.763 to 0.790) | 0.725 (0.704 to 0.746) | 0.362 (0.346 to 0.379) | 1.3 (0.9 to 1.7) | +1.1 (+0.7 to +1.5) |
| Average of GBM and Google | 0.809 (0.797 to 0.821) | 0.739 (0.719 to 0.760) | 0.356 (0.341 to 0.371) | 1.8 (1.4 to 2.2) | +1.8 (+1.4 to +2.1) |
| The product's past return rate | 0.761 (0.747 to 0.775) | 0.722 (0.702 to 0.743) | 0.362 (0.345 to 0.378) | 0.4 (0.2 to 0.8) | +0.1 (-0.3 to +0.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.807 (0.788 to 0.826) | 0.314 (0.297 to 0.330) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.014 to -0.006) | -0.003 (-0.007 to +0.001) | +0.001 (-0.000 to +0.003) |
| Regression minus Google | +0.072 (+0.062 to +0.083) | +0.024 (+0.012 to +0.034) | -0.019 (-0.025 to -0.013) |
| Regression minus GBM + Google | -0.007 (-0.012 to -0.003) | -0.003 (-0.007 to +0.002) | +0.001 (-0.002 to +0.003) |
| GBM minus Google | +0.083 (+0.072 to +0.093) | +0.027 (+0.016 to +0.036) | -0.020 (-0.026 to -0.014) |
| GBM minus GBM + Google | +0.003 (+0.001 to +0.004) | +0.000 (-0.001 to +0.002) | -0.001 (-0.002 to +0.001) |
| Google minus GBM + Google | -0.080 (-0.091 to -0.069) | -0.027 (-0.038 to -0.015) | +0.019 (+0.013 to +0.026) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (14.8% to 16.7%) | 28.1% (26.8% to 29.4%) | 46.1% (44.8% to 47.6%) |
| GBM | 16.3% (15.2% to 17.2%) | 28.8% (27.5% to 30.0%) | 47.1% (45.7% to 48.5%) |
| Google | 14.1% (13.1% to 15.3%) | 26.0% (24.7% to 27.5%) | 43.2% (41.8% to 44.9%) |
| GBM + Google | 16.1% (15.0% to 17.1%) | 28.5% (27.2% to 29.8%) | 47.3% (46.0% to 48.7%) |
| GBM, same formula without Google | 16.3% (15.2% to 17.2%) | 28.8% (27.5% to 30.0%) | 47.1% (45.7% to 48.5%) |
| GBM, tables only | 16.1% (14.9% to 16.9%) | 28.2% (26.9% to 29.5%) | 46.7% (45.2% to 48.1%) |
| GBM told the facts by hand | 16.7% (15.6% to 17.7%) | 28.9% (27.8% to 30.3%) | 47.4% (46.1% to 48.8%) |
| Google, tables only | 15.3% (14.2% to 16.3%) | 26.3% (25.0% to 27.6%) | 44.1% (42.7% to 45.6%) |
| Average of GBM and Google | 16.0% (14.9% to 17.0%) | 27.1% (25.9% to 28.5%) | 45.9% (44.6% to 47.5%) |
| The product's past return rate | 13.3% (12.2% to 14.5%) | 23.8% (22.4% to 25.1%) | 42.8% (41.1% to 44.3%) |
| True odds (the ceiling) | 25.2% (24.5% to 25.8%) | 39.3% (38.3% to 40.2%) | 56.6% (55.6% to 57.6%) |

## Twin orders: 832, of 832 customers

27.0% (24.4% to 29.8%) came back. Saying that of every order would give a log loss of 0.584 (0.557 to 0.611).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.514 (0.466 to 0.559) | 0.622 (0.584 to 0.661) | 0.605 (0.559 to 0.653) | 8.7 (8.0 to 9.5) | -8.7 (-9.5 to -8.0) |
| GBM | 0.653 (0.616 to 0.689) | 0.662 (0.623 to 0.703) | 0.573 (0.531 to 0.618) | 7.1 (6.4 to 7.8) | -7.1 (-7.8 to -6.4) |
| Google | 0.614 (0.578 to 0.652) | 0.666 (0.626 to 0.706) | 0.620 (0.581 to 0.659) | 9.6 (8.4 to 11.0) | +9.1 (+7.5 to +10.7) |
| GBM + Google | 0.657 (0.621 to 0.694) | 0.663 (0.624 to 0.705) | 0.578 (0.534 to 0.623) | 8.2 (7.5 to 8.9) | -8.2 (-8.9 to -7.5) |
| GBM, same formula without Google | 0.653 (0.616 to 0.689) | 0.662 (0.623 to 0.703) | 0.581 (0.536 to 0.627) | 8.6 (7.8 to 9.3) | -8.6 (-9.3 to -7.8) |
| GBM, tables only | 0.516 (0.468 to 0.561) | 0.615 (0.576 to 0.654) | 0.610 (0.563 to 0.659) | 9.2 (8.5 to 9.9) | -9.2 (-9.9 to -8.5) |
| GBM told the facts by hand | 0.786 (0.761 to 0.811) | 0.714 (0.673 to 0.755) | 0.529 (0.495 to 0.564) | 1.9 (1.3 to 2.8) | -1.8 (-2.6 to -1.1) |
| Google, tables only | 0.510 (0.463 to 0.557) | 0.622 (0.582 to 0.662) | 0.603 (0.557 to 0.651) | 7.4 (6.6 to 8.4) | -6.7 (-7.5 to -5.8) |
| Average of GBM and Google | 0.673 (0.638 to 0.707) | 0.682 (0.642 to 0.723) | 0.545 (0.513 to 0.579) | 3.2 (2.4 to 4.2) | +1.0 (-0.0 to +2.0) |
| The product's past return rate | 0.467 (0.421 to 0.511) | 0.595 (0.555 to 0.633) | 0.616 (0.568 to 0.666) | 9.0 (8.2 to 9.8) | -9.0 (-9.8 to -8.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.790 (0.754 to 0.823) | 0.475 (0.440 to 0.512) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.139 (-0.165 to -0.118) | -0.040 (-0.059 to -0.022) | +0.032 (+0.022 to +0.042) |
| Regression minus Google | -0.101 (-0.152 to -0.049) | -0.044 (-0.088 to -0.002) | -0.015 (-0.066 to +0.035) |
| Regression minus GBM + Google | -0.143 (-0.171 to -0.119) | -0.042 (-0.061 to -0.021) | +0.027 (+0.018 to +0.037) |
| GBM minus Google | +0.039 (-0.005 to +0.080) | -0.004 (-0.044 to +0.033) | -0.047 (-0.092 to -0.001) |
| GBM minus GBM + Google | -0.004 (-0.011 to +0.003) | -0.001 (-0.008 to +0.005) | -0.005 (-0.009 to -0.001) |
| Google minus GBM + Google | -0.043 (-0.086 to +0.003) | +0.003 (-0.038 to +0.045) | +0.042 (-0.006 to +0.088) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.5% (8.1% to 10.5%) | 17.6% (15.8% to 19.4%) | 30.0% (28.0% to 32.0%) |
| GBM | 10.2% (9.1% to 11.3%) | 20.3% (18.7% to 21.8%) | 34.6% (32.5% to 36.5%) |
| Google | 7.7% (6.6% to 8.7%) | 16.4% (14.9% to 17.9%) | 30.5% (28.5% to 32.4%) |
| GBM + Google | 10.6% (9.7% to 11.8%) | 20.1% (18.4% to 21.5%) | 35.5% (33.1% to 37.1%) |
| GBM, same formula without Google | 10.2% (9.1% to 11.3%) | 20.3% (18.7% to 21.8%) | 34.6% (32.5% to 36.5%) |
| GBM, tables only | 9.3% (8.2% to 10.5%) | 17.3% (15.2% to 19.1%) | 29.5% (27.8% to 32.0%) |
| GBM told the facts by hand | 11.4% (10.4% to 12.4%) | 22.0% (20.8% to 23.4%) | 38.8% (37.0% to 40.6%) |
| Google, tables only | 8.0% (6.7% to 9.4%) | 16.6% (14.9% to 18.4%) | 31.5% (29.4% to 33.5%) |
| Average of GBM and Google | 11.3% (10.1% to 12.2%) | 19.3% (17.6% to 20.8%) | 33.0% (31.2% to 35.1%) |
| The product's past return rate | 8.7% (7.9% to 9.5%) | 16.3% (15.0% to 17.2%) | 30.2% (28.4% to 31.5%) |
| True odds (the ceiling) | 14.3% (13.7% to 14.9%) | 26.0% (25.1% to 27.0%) | 45.3% (44.0% to 46.6%) |

## Twins: 416 pairs, 337 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 337 | All pairs, 416 | The other customer told something that is no problem with this product, 219 | The other customer told only of something that is over, and said so, 60 | The other customer told only of somebody else's problem, 58 | The other customer told nothing on the subject, 79 |
|---|---|---|---|---|---|---|
| Regression | 52.2% (46.9% to 57.5%) | 49.5% (44.7% to 54.3%) | 52.0% (45.2% to 58.9%) | 55.0% (41.7% to 68.3%) | 50.0% (36.2% to 62.5%) | 38.0% (26.6% to 49.0%) |
| GBM | 78.3% (73.6% to 82.5%) | 72.6% (68.1% to 76.9%) | 76.7% (70.7% to 82.2%) | 80.0% (68.2% to 90.0%) | 82.8% (71.1% to 91.4%) | 48.1% (36.7% to 59.0%) |
| Google | 86.4% (82.3% to 89.9%) | 85.1% (81.3% to 88.5%) | 83.6% (78.1% to 88.1%) | 96.7% (88.6% to 100.0%) | 86.2% (75.1% to 94.8%) | 79.8% (69.6% to 88.6%) |
| GBM + Google | 78.6% (74.0% to 82.8%) | 74.3% (69.9% to 78.8%) | 79.5% (73.6% to 84.5%) | 75.0% (62.8% to 85.0%) | 79.3% (67.2% to 89.7%) | 55.7% (43.0% to 66.1%) |
| GBM, same formula without Google | 78.3% (73.6% to 82.5%) | 72.6% (68.1% to 76.9%) | 76.7% (70.7% to 82.2%) | 80.0% (68.2% to 90.0%) | 82.8% (71.1% to 91.4%) | 48.1% (36.7% to 59.0%) |
| GBM, tables only | 54.0% (48.7% to 59.4%) | 50.0% (45.2% to 55.0%) | 51.6% (44.7% to 58.5%) | 58.3% (45.7% to 71.7%) | 58.6% (45.8% to 70.7%) | 32.9% (22.8% to 43.9%) |
| GBM told the facts by hand | 94.4% (91.4% to 96.7%) | 93.5% (90.7% to 95.7%) | 98.6% (96.0% to 100.0%) | 75.0% (62.8% to 86.7%) | 98.3% (90.9% to 100.0%) | 89.9% (81.3% to 96.2%) |
| Google, tables only | 56.4% (51.0% to 61.7%) | 52.6% (47.8% to 57.4%) | 50.7% (43.8% to 57.5%) | 71.7% (58.3% to 83.3%) | 62.1% (49.2% to 74.1%) | 36.7% (26.6% to 47.7%) |
| Average of GBM and Google | 88.4% (84.6% to 91.7%) | 86.3% (82.7% to 89.4%) | 86.3% (81.1% to 90.4%) | 95.0% (86.3% to 100.0%) | 89.7% (79.2% to 96.5%) | 77.2% (66.8% to 87.3%) |
| The product's past return rate | 50.0% (44.7% to 55.3%) | 50.0% (45.2% to 54.8%) | 50.0% (43.4% to 56.6%) | 50.0% (37.7% to 62.3%) | 50.0% (37.5% to 62.5%) | 50.0% (39.2% to 60.8%) |
| True odds (the ceiling) | 97.3% (95.0% to 98.8%) | 97.6% (95.6% to 99.0%) | 98.2% (95.4% to 99.5%) | 98.3% (91.1% to 100.0%) | 93.1% (83.6% to 98.3%) | 98.7% (93.2% to 100.0%) |
| Google, no photos | 84.6% (80.3% to 88.4%) | 82.2% (78.2% to 85.6%) | 80.8% (75.1% to 85.8%) | 96.7% (88.6% to 100.0%) | 86.2% (75.1% to 94.8%) | 72.2% (61.4% to 81.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (44.8% to 55.5%) | 50.2% (45.5% to 55.0%) |
| More returns refused | 49.9% (44.5% to 55.2%) | 50.0% (45.2% to 54.8%) |
| More text by the customer | 52.4% (47.0% to 57.7%) | 51.1% (46.2% to 56.1%) |
| More conversations | 51.5% (46.2% to 56.8%) | 49.6% (44.9% to 54.4%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 88 | 0.73 (0.57 to 0.84) | 0.76 (0.62 to 0.86) | 0.47 (0.27 to 0.63) | 0.74 (0.59 to 0.84) |
| Runs into something told in words only | 75 | 0.73 (0.58 to 0.84) | 0.76 (0.61 to 0.86) | 0.41 (0.17 to 0.61) | 0.74 (0.59 to 0.85) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 12 | 0.67 (0.12 to 0.95) | 0.74 (0.29 to 0.97) | 0.67 (0.09 to 0.95) | 0.68 (0.17 to 0.97) |
| Runs into something never told | 119 | 0.72 (0.60 to 0.81) | 0.73 (0.62 to 0.82) | 0.70 (0.58 to 0.79) | 0.73 (0.61 to 0.82) |
| Runs into nothing | 4,537 | 0.83 (0.82 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.73 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 395 | 0.86 (0.82 to 0.89) | 0.85 (0.82 to 0.89) | 0.73 (0.66 to 0.78) | 0.85 (0.81 to 0.88) |
| Last contact by email | 1,697 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| Last contact by chat | 1,157 | 0.81 (0.78 to 0.83) | 0.82 (0.79 to 0.84) | 0.74 (0.70 to 0.77) | 0.81 (0.79 to 0.84) |
| Last contact by phone | 1,890 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.73 to 0.78) | 0.84 (0.83 to 0.86) |
| 1 conversation | 817 | 0.78 (0.74 to 0.80) | 0.79 (0.76 to 0.82) | 0.74 (0.70 to 0.78) | 0.79 (0.75 to 0.81) |
| 2 or 3 conversations | 1,281 | 0.82 (0.80 to 0.84) | 0.82 (0.80 to 0.85) | 0.75 (0.72 to 0.78) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 1,341 | 0.82 (0.80 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.72 to 0.78) | 0.83 (0.81 to 0.85) |
| 8 or more conversations | 1,305 | 0.87 (0.85 to 0.88) | 0.87 (0.85 to 0.89) | 0.77 (0.74 to 0.80) | 0.87 (0.85 to 0.88) |
| Was denied a return before | 937 | 0.84 (0.82 to 0.87) | 0.85 (0.82 to 0.87) | 0.74 (0.71 to 0.78) | 0.85 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 16 | 0.79 (0.44 to 0.94) | 0.82 (0.42 to 0.96) | 0.56 (-0.02 to 0.89) | 0.83 (0.46 to 0.96) |
| Never denied a return | 3,807 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 986 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.86) | 0.76 (0.73 to 0.79) | 0.84 (0.81 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 7 | 0.54 | 0.57 | 0.75 | 0.54 |
| No approved return left unsent | 3,758 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 598 | 0.76 (0.72 to 0.80) | 0.76 (0.72 to 0.80) | 0.70 (0.65 to 0.74) | 0.76 (0.72 to 0.80) |
| Customer for a year or more | 4,146 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 290 | 0.72 (0.66 to 0.78) | 0.76 (0.70 to 0.81) | 0.62 (0.54 to 0.69) | 0.76 (0.70 to 0.81) |
| On sale for 3 months or more | 4,454 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| No photo in any conversation | 2,933 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.76) | 0.82 (0.80 to 0.83) |
| At least one photo | 1,811 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.76 (0.74 to 0.79) | 0.85 (0.83 to 0.86) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 382 | 76.4% (71.9% to 80.7%) | 315 | 87.3% (83.2% to 91.1%) | 80.3% (75.6% to 84.4%) |
| told by photo only | 84 | 41.7% (31.7% to 52.4%) | 83 | 75.9% (65.7% to 84.3%) | 43.4% (32.5% to 54.2%) |
| told in words and by photo (few) | 30 | 80.0% (62.5% to 93.5%) | 18 | 88.9% (67.2% to 100.0%) | 72.2% (49.1% to 88.9%) |
| never told | 115 | 2.6% (0.0% to 7.4%) | 0 | - | - |
| told less than 3 months ago | 42 | 69.0% (53.7% to 81.4%) | 21 | 100.0% (84.5% to 100.0%) | 81.0% (60.0% to 95.2%) |
| told 3 to 12 months ago | 111 | 74.8% (65.7% to 82.7%) | 92 | 88.0% (79.8% to 94.6%) | 70.7% (60.7% to 80.4%) |
| told 1 to 2 years ago | 114 | 69.3% (60.3% to 78.1%) | 97 | 85.6% (77.2% to 91.8%) | 81.4% (72.6% to 88.7%) |
| told more than 2 years ago | 229 | 69.9% (63.6% to 76.1%) | 206 | 82.0% (76.2% to 86.9%) | 68.5% (61.8% to 74.8%) |
| told by email | 195 | 67.2% (60.3% to 73.4%) | 171 | 83.0% (76.7% to 88.9%) | 69.0% (61.7% to 76.0%) |
| told by chat | 137 | 69.3% (60.6% to 77.0%) | 108 | 84.3% (76.2% to 91.7%) | 68.5% (59.2% to 77.8%) |
| told by phone | 164 | 76.2% (69.2% to 82.9%) | 137 | 88.3% (81.9% to 93.4%) | 80.3% (72.8% to 86.9%) |
| told no fact while being denied a return | 473 | 70.4% (66.1% to 74.5%) | 394 | 85.8% (82.0% to 89.3%) | 72.3% (67.7% to 76.9%) |
| told a fact while being denied a return (few) | 23 | 78.3% (58.1% to 91.4%) | 22 | 72.7% (51.8% to 90.9%) | 77.3% (56.6% to 95.5%) |
| told no fact about a return approved but never sent | 488 | 70.9% (66.7% to 74.8%) | 412 | 85.2% (81.4% to 88.6%) | 72.6% (68.1% to 76.9%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 77 | 71.4% (60.5% to 80.5%) | 67 | 86.6% (76.4% to 94.0%) | 74.6% (63.1% to 85.1%) |
| 2 or 3 conversations | 166 | 74.7% (67.6% to 81.3%) | 153 | 83.7% (77.0% to 89.5%) | 71.2% (63.6% to 78.4%) |
| 4 to 7 conversations | 151 | 69.5% (61.8% to 76.3%) | 125 | 86.4% (79.3% to 92.0%) | 80.0% (72.1% to 86.4%) |
| 8 or more conversations | 102 | 65.7% (55.8% to 74.8%) | 71 | 84.5% (74.4% to 93.0%) | 60.6% (48.9% to 71.8%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall | 39 | 61.5% (45.1% to 78.1%) | 28 | 78.6% (60.5% to 92.9%) | 64.3% (45.8% to 82.1%) | 26 | 0.0% (0.0% to 13.8%) |
| petite | 38 | 60.5% (44.5% to 76.3%) | 28 | 85.7% (68.5% to 96.4%) | 64.3% (45.8% to 82.1%) | 45 | 6.7% (0.0% to 17.9%) |
| orders_to_compare | 36 | 8.3% (0.0% to 21.8%) | 24 | 62.5% (41.7% to 83.3%) | 83.3% (64.1% to 95.8%) | 73 | 1.4% (0.0% to 7.4%) |
| iphone_home (few) | 29 | 72.4% (54.3% to 89.7%) | 27 | 92.6% (76.6% to 100.0%) | 96.3% (81.7% to 100.0%) | 44 | 0.0% (0.0% to 8.0%) |
| hates_assembly (few) | 23 | 43.5% (21.7% to 65.2%) | 22 | 68.2% (47.3% to 86.4%) | 54.5% (31.8% to 73.1%) | 6 | 0.0% |
| android_home (few) | 22 | 90.9% (72.2% to 100.0%) | 20 | 95.0% (76.4% to 100.0%) | 100.0% (83.9% to 100.0%) | 32 | 0.0% (0.0% to 10.7%) |
| hates_synthetics (few) | 22 | 72.7% (51.5% to 90.5%) | 19 | 94.7% (75.4% to 100.0%) | 89.5% (68.6% to 100.0%) | 64 | 3.1% (0.0% to 10.8%) |
| wide_feet (few) | 22 | 100.0% (85.1% to 100.0%) | 18 | 88.9% (67.2% to 100.0%) | 72.2% (49.1% to 88.9%) | 21 | 4.8% (0.0% to 22.7%) |
| no_apps (few) | 21 | 95.2% (77.3% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 95.2% (77.3% to 100.0%) | 10 | 0.0% (0.0% to 27.8%) |
| wool_itch (few) | 18 | 100.0% (82.4% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 40 | 0.0% (0.0% to 8.8%) |
| low_sugar (few) | 15 | 86.7% (62.1% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 63.6% (35.4% to 90.9%) | 10 | 0.0% (0.0% to 27.8%) |
| tiny_counter (few) | 15 | 80.0% (54.8% to 100.0%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 19 | 0.0% (0.0% to 16.8%) |
| no_drilling (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 76.9% (49.7% to 100.0%) | 15 | 0.0% (0.0% to 20.4%) |
| sleeps_hot (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 76.9% (49.7% to 100.0%) | 10 | 10.0% (0.0% to 40.4%) |
| vegan (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 100.0% | 100.0% | 20 | 15.0% (0.0% to 36.0%) |
| between_sizes (few) | 12 | 66.7% (39.1% to 91.7%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 42 | 11.9% (2.4% to 25.0%) |
| helps_parent (few) | 12 | 8.3% (0.0% to 35.4%) | 10 | 50.0% (20.0% to 80.0%) | 50.0% (20.0% to 80.0%) | 26 | 0.0% (0.0% to 13.8%) |
| induction_hob (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 60.0% (30.0% to 90.0%) | 14 | 0.0% (0.0% to 22.8%) |
| nickel_allergy (few) | 10 | 90.0% (59.6% to 100.0%) | 8 | 87.5% | 50.0% | 7 | 0.0% |
| partner_vetoes (few) | 10 | 50.0% (20.0% to 80.0%) | 5 | 100.0% | 60.0% | 32 | 0.0% (0.0% to 11.7%) |
| fragrance_sensitive (few) | 9 | 100.0% | 7 | 100.0% | 57.1% | 12 | 0.0% (0.0% to 25.9%) |
| no_plastic_food (few) | 9 | 100.0% | 9 | 88.9% | 77.8% | 8 | 0.0% |
| small_hands (few) | 9 | 66.7% | 9 | 77.8% | 55.6% | 4 | 0.0% |
| big_dog (few) | 8 | 100.0% | 7 | 71.4% | 57.1% | 9 | 0.0% |
| no_outdoor_space (few) | 8 | 100.0% | 5 | 100.0% | 80.0% | 9 | 0.0% |
| one_event (few) | 8 | 12.5% | 8 | 87.5% | 50.0% | 17 | 0.0% (0.0% to 21.5%) |
| back_injury (few) | 6 | 100.0% | 5 | 80.0% | 60.0% | 10 | 10.0% (0.0% to 40.4%) |
| heavy_chewer (few) | 6 | 83.3% | 6 | 100.0% | 50.0% | 8 | 12.5% |
| old_wiring (few) | 6 | 33.3% | 6 | 66.7% | 66.7% | 6 | 0.0% |
| gluten_free (few) | 5 | 100.0% | 4 | 100.0% | 75.0% | 10 | 0.0% (0.0% to 27.8%) |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 10 | 0.0% (0.0% to 27.8%) |
| mouthing_toddler (few) | 4 | 0.0% | 4 | 75.0% | 75.0% | 8 | 0.0% |
| narrow_feet (few) | 4 | 75.0% | 4 | 75.0% | 25.0% | 16 | 0.0% (0.0% to 19.4%) |
| picky_cat (few) | 4 | 75.0% | 4 | 75.0% | 100.0% | 8 | 12.5% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 11 | 9.1% (0.0% to 37.7%) |
| noise_sensitive (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 11 | 0.0% (0.0% to 25.9%) |
| weak_wifi (few) | 3 | 100.0% | 3 | 66.7% | 100.0% | 3 | 0.0% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 5 | 20.0% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 4 | 0.0% |
| latex_allergy (few) | 1 | 100.0% | 0 | - | - | 2 | 50.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 4 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 5 | 20.0% |
| wrist_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 4,519 | 80 | 0.954 (0.930 to 0.974) | 62.5% (51.1% to 74.1%) | 0.9% (0.7% to 1.2%) |
| twins | 832 | 416 | 0.923 (0.904 to 0.941) | 72.4% (67.9% to 76.7%) | 2.9% (1.4% to 5.0%) |

### What the photos add

Everyday orders with a photo in view, 1,809: ranking score 0.765 (0.742 to 0.786) with photos, 0.775 (0.753 to 0.794) without, difference -0.010 (-0.018 to -0.003).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 315 | 87.3% (83.2% to 91.1%) | 87.3% (83.2% to 90.8%) | +0.0 (-1.5 to +1.5) |
| told by photo only | 83 | 75.9% (65.7% to 84.3%) | 61.5% (50.6% to 72.3%) | +14.5 (+5.5 to +24.1) |
| told in words and by photo (few) | 18 | 88.9% (67.2% to 100.0%) | 88.9% (67.2% to 100.0%) | +0.0 (-19.6 to +19.6) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 118 | 79 | -0.03 (-0.18 to +0.11) | +0.03 (-0.08 to +0.16) | -0.01 (-0.14 to +0.11) |
| twins, over or somebody else's, against all others | 118 | 298 | -0.15 (-0.28 to -0.02) | -0.03 (-0.13 to +0.07) | -0.07 (-0.18 to +0.03) |
| twins, over | 60 | 79 | -0.11 (-0.26 to +0.05) | +0.04 (-0.09 to +0.17) | -0.04 (-0.17 to +0.08) |
| twins, somebody else's | 58 | 79 | +0.05 (-0.13 to +0.24) | +0.03 (-0.13 to +0.18) | +0.01 (-0.15 to +0.17) |
| twins, no problem with this product | 219 | 79 | +0.16 (+0.02 to +0.29) | +0.09 (-0.03 to +0.21) | +0.09 (-0.04 to +0.20) |
| everyday, any | 366 | 3958 | +0.09 (+0.01 to +0.17) | +0.03 (-0.03 to +0.10) | +0.03 (-0.03 to +0.10) |
| everyday, over | 12 | 3958 | -0.09 (-0.44 to +0.29) | +0.14 (-0.11 to +0.42) | +0.05 (-0.19 to +0.31) |
| everyday, no problem with this product | 356 | 3958 | +0.09 (+0.01 to +0.17) | +0.03 (-0.03 to +0.09) | +0.03 (-0.03 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 5,577 | 0 | 0 | 38,764,890 | 5,246 | 41,484 | 0.63 |
| test | tables | 5,577 | 0 | 0 | 23,238,348 | 3,267 | 24,889 | 0.48 |
| test | no_photos | 2,134 | 0 | 0 | 19,520,191 | 7,886 | 39,844 | 0.58 |
| past | messy | 2,843 | 0 | 0 | 12,064,843 | 3,187 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K5DQ9X3Y89W | Electric Kettle, 1.7 L | 7% | 10% | 48% | 10% | 23% | no |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 21% | 26% | no |
| Twins: told something that is no problem with this product | KXDBCVVP5F9 | Solid Oak Coffee Table | 21% | 18% | 22% | 17% | 21% | no |
| Twins: told only old news or somebody else's problem | KMAPSCTG4TF | Giant Breed Orthopedic Bed, 54 in | 12% | 9% | 15% | 9% | 3% | no |
| Twins: told nothing on the subject | KAMDVJS62EF | Bluetooth Item Trackers for Android, 4-Pack | 13% | 14% | 17% | 13% | 10% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 10% | 53% | yes |
| Everyday: runs into something a photo showed | KBMQFGM5AJE | Gold-Tone Hoop Earrings, 3 Pairs | 6% | 6% | 37% | 6% | 16% | no |
| Everyday: runs into something never told | K6B87P5HHHX | Women's Pleated Midi Skirt, Elastic Waist | 23% | 25% | 26% | 23% | 61% | no |
| Everyday: a false lead | KEQK4SJ6XWY | 3-in-1 Magnetic Wireless Charging Stand | 14% | 12% | 13% | 12% | 8% | no |
| Everyday: runs into nothing and came back | K7B67PMJC46 | Doorway Pull-Up Bar | 14% | 16% | 20% | 15% | 85% | yes |
| Everyday: runs into nothing and was kept | KKEWYFGFAN6 | Wireless Screen Mirroring Dongle, 5 GHz | 7% | 7% | 11% | 7% | 5% | no |
| All test orders: the customer told a fact while being denied a return | KP7K9TY22FN | Giant Breed Orthopedic Bed, 54 in | 18% | 23% | 21% | 25% | 28% | no |
