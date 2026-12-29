# Report: live-test

> **PROVISIONAL: 3,495 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 1,803 of 9,410 past orders.**

Made 2026-12-29 15:44 UTC from 3,495 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.080 (-0.093 to -0.069), n = 2,987 of 1,953 customers<br>What M1 can show is limited: 58 of these orders (1.9% (1.4% to 2.5%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.009 to 0.020) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.079 (-0.092 to -0.067), n = 2,987 of 1,953 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.000 (-0.001 to +0.000), n = 2,987 of 1,953 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.000 (-0.008 to +0.007). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.026 (-0.036 to -0.018), n = 2,987 of 1,953 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.0% (79.5% to 89.4%), n = 207<br>Google minus GBM, hard twins: right twins +7.2 (+0.7 to +13.8) points, n = 207<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 58.5%).<br>Hard pairs whose other customer told of something harmless here, 128: Google 82.0% (74.5% to 88.3%), GBM 75.8% (67.7% to 83.6%).<br>Hard pairs whose other customer told of something over, and said so, 41: Google 95.1% (83.9% to 100.0%), GBM 80.5% (66.0% to 92.7%).<br>Of these, an agent answered that it does not stand in the way (few), 24: Google 91.7% (74.2% to 100.0%), GBM 70.8% (50.8% to 87.5%).<br>Of these, an agent did not answer that it does not stand in the way (few), 17: Google 100.0% (81.6% to 100.0%), GBM 94.1% (73.0% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 38: Google 84.2% (69.6% to 94.7%), GBM 81.6% (66.6% to 92.1%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (2.9 to 3.9) points, n = 2,987 of 1,953 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+2.9 to +3.9) points, n = 2,987 of 1,953 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 71.4% (54.9% to 85.7%), n = 35<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 60.0% (42.9% to 74.5%), n = 35<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +11.4 (-1.7 to +25.7) points, n = 35<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 35 pairs: 71.4% (54.9% to 85.7%) with photos, 60.0% (42.9% to 74.5%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 20 pairs (few) remain without the 15 in which a customer's words describe another view than the picture: 70.0% (48.1% to 90.0%) with photos, 60.0% (38.7% to 80.0%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 40 hard pairs told by photo only: 75.0% (59.8% to 87.5%) with photos, 65.0% (49.5% to 80.0%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 56.2% (41.0% to 70.4%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.141 (-0.317 to 0.023), n = 47 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.002 to +0.004), n = 2,987 of 1,953 customers<br>The gain is too small to matter. |

## Everyday orders: 2,987, of 1,953 customers

Orders of one customer are alike, so they tell as much as 2,505 independent orders would about the true odds, and as 2,987 about what came back.

13.9% (12.7% to 15.2%) came back. Saying that of every order would give a log loss of 0.404 (0.382 to 0.426).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.837 (0.824 to 0.850) | 0.751 (0.727 to 0.775) | 0.354 (0.333 to 0.374) | 0.4 (0.3 to 0.9) | +0.3 (-0.2 to +0.7) |
| GBM | 0.846 (0.833 to 0.858) | 0.751 (0.727 to 0.775) | 0.353 (0.332 to 0.373) | 0.4 (0.3 to 0.9) | +0.2 (-0.3 to +0.6) |
| Google | 0.765 (0.747 to 0.782) | 0.727 (0.702 to 0.752) | 0.374 (0.353 to 0.394) | 3.4 (2.9 to 3.9) | +3.4 (+2.9 to +3.9) |
| GBM + Google | 0.845 (0.833 to 0.857) | 0.751 (0.727 to 0.775) | 0.354 (0.333 to 0.375) | 1.3 (0.9 to 1.8) | -1.1 (-1.5 to -0.6) |
| GBM, same formula without Google | 0.846 (0.833 to 0.858) | 0.751 (0.727 to 0.775) | 0.354 (0.333 to 0.375) | 1.2 (0.9 to 1.7) | -1.1 (-1.6 to -0.7) |
| GBM, tables only | 0.845 (0.831 to 0.857) | 0.748 (0.724 to 0.771) | 0.355 (0.334 to 0.375) | 0.5 (0.3 to 1.0) | +0.3 (-0.2 to +0.7) |
| GBM told the facts by hand | 0.849 (0.836 to 0.860) | 0.755 (0.731 to 0.778) | 0.351 (0.330 to 0.371) | 0.4 (0.3 to 0.9) | +0.2 (-0.3 to +0.6) |
| Google, tables only | 0.792 (0.776 to 0.807) | 0.736 (0.711 to 0.760) | 0.362 (0.342 to 0.383) | 1.2 (0.8 to 1.7) | +1.1 (+0.6 to +1.6) |
| Average of GBM and Google | 0.822 (0.806 to 0.835) | 0.744 (0.719 to 0.768) | 0.358 (0.339 to 0.378) | 1.8 (1.4 to 2.2) | +1.8 (+1.3 to +2.2) |
| The product's past return rate | 0.777 (0.760 to 0.794) | 0.728 (0.704 to 0.754) | 0.363 (0.343 to 0.384) | 0.3 (0.2 to 0.9) | +0.2 (-0.3 to +0.7) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.786 to 0.833) | 0.314 (0.293 to 0.336) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.013 to -0.005) | -0.001 (-0.005 to +0.004) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.071 (+0.059 to +0.084) | +0.024 (+0.010 to +0.037) | -0.020 (-0.027 to -0.012) |
| Regression minus GBM + Google | -0.009 (-0.013 to -0.004) | -0.001 (-0.006 to +0.004) | -0.001 (-0.003 to +0.002) |
| GBM minus Google | +0.080 (+0.069 to +0.093) | +0.025 (+0.012 to +0.037) | -0.021 (-0.028 to -0.013) |
| GBM minus GBM + Google | +0.000 (-0.000 to +0.001) | +0.000 (-0.001 to +0.001) | -0.001 (-0.003 to +0.000) |
| Google minus GBM + Google | -0.080 (-0.093 to -0.068) | -0.024 (-0.037 to -0.012) | +0.019 (+0.012 to +0.027) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.3% (14.1% to 16.7%) | 28.0% (26.4% to 29.7%) | 46.4% (44.6% to 48.3%) |
| GBM | 15.7% (14.5% to 17.1%) | 28.6% (26.8% to 30.1%) | 47.5% (45.7% to 49.3%) |
| Google | 13.7% (12.5% to 14.9%) | 25.9% (24.3% to 27.6%) | 44.1% (42.0% to 46.0%) |
| GBM + Google | 16.1% (14.8% to 17.4%) | 28.5% (26.9% to 30.3%) | 47.7% (46.0% to 49.3%) |
| GBM, same formula without Google | 15.7% (14.5% to 17.1%) | 28.6% (26.8% to 30.1%) | 47.5% (45.7% to 49.3%) |
| GBM, tables only | 15.6% (14.1% to 16.7%) | 27.7% (26.2% to 29.4%) | 46.9% (45.2% to 48.7%) |
| GBM told the facts by hand | 16.6% (15.2% to 17.9%) | 28.5% (27.0% to 30.2%) | 47.5% (45.9% to 49.4%) |
| Google, tables only | 14.7% (13.3% to 15.9%) | 26.3% (24.8% to 28.0%) | 44.6% (42.8% to 46.6%) |
| Average of GBM and Google | 15.1% (13.8% to 16.4%) | 27.0% (25.5% to 28.7%) | 46.6% (44.9% to 48.5%) |
| The product's past return rate | 13.3% (11.9% to 14.7%) | 24.1% (22.4% to 25.9%) | 42.8% (41.1% to 44.9%) |
| True odds (the ceiling) | 25.5% (24.6% to 26.3%) | 39.7% (38.5% to 40.9%) | 57.1% (55.9% to 58.3%) |

## Twin orders: 508, of 508 customers

26.4% (23.2% to 29.7%) came back. Saying that of every order would give a log loss of 0.577 (0.545 to 0.611).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.524 (0.468 to 0.579) | 0.603 (0.553 to 0.653) | 0.604 (0.548 to 0.666) | 8.3 (7.4 to 9.3) | -8.3 (-9.3 to -7.3) |
| GBM | 0.652 (0.606 to 0.696) | 0.638 (0.584 to 0.692) | 0.575 (0.523 to 0.633) | 6.9 (5.9 to 7.8) | -6.9 (-7.8 to -5.9) |
| Google | 0.625 (0.576 to 0.672) | 0.649 (0.596 to 0.704) | 0.638 (0.584 to 0.691) | 9.5 (8.1 to 11.5) | +9.1 (+7.1 to +11.1) |
| GBM + Google | 0.668 (0.623 to 0.712) | 0.644 (0.589 to 0.698) | 0.579 (0.525 to 0.637) | 8.5 (7.5 to 9.4) | -8.5 (-9.4 to -7.5) |
| GBM, same formula without Google | 0.652 (0.606 to 0.696) | 0.638 (0.584 to 0.692) | 0.584 (0.529 to 0.645) | 8.9 (7.9 to 9.8) | -8.9 (-9.8 to -7.9) |
| GBM, tables only | 0.532 (0.476 to 0.586) | 0.602 (0.551 to 0.651) | 0.606 (0.550 to 0.669) | 8.9 (7.9 to 9.8) | -8.9 (-9.8 to -7.9) |
| GBM told the facts by hand | 0.784 (0.750 to 0.815) | 0.690 (0.632 to 0.745) | 0.532 (0.488 to 0.581) | 1.8 (1.0 to 2.9) | -1.5 (-2.5 to -0.5) |
| Google, tables only | 0.529 (0.470 to 0.587) | 0.608 (0.556 to 0.658) | 0.602 (0.546 to 0.660) | 6.8 (6.0 to 8.1) | -6.4 (-7.5 to -5.3) |
| Average of GBM and Google | 0.678 (0.634 to 0.720) | 0.661 (0.609 to 0.714) | 0.553 (0.511 to 0.598) | 3.5 (2.6 to 4.9) | +1.1 (-0.2 to +2.4) |
| The product's past return rate | 0.481 (0.423 to 0.537) | 0.576 (0.527 to 0.624) | 0.615 (0.559 to 0.677) | 8.9 (7.9 to 9.9) | -8.9 (-9.9 to -7.9) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.785 (0.737 to 0.831) | 0.471 (0.428 to 0.519) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.128 (-0.157 to -0.100) | -0.035 (-0.059 to -0.012) | +0.028 (+0.016 to +0.041) |
| Regression minus Google | -0.100 (-0.163 to -0.035) | -0.046 (-0.103 to +0.010) | -0.035 (-0.100 to +0.033) |
| Regression minus GBM + Google | -0.144 (-0.175 to -0.115) | -0.041 (-0.065 to -0.017) | +0.025 (+0.014 to +0.037) |
| GBM minus Google | +0.028 (-0.025 to +0.083) | -0.011 (-0.061 to +0.039) | -0.063 (-0.123 to -0.004) |
| GBM minus GBM + Google | -0.016 (-0.021 to -0.011) | -0.006 (-0.010 to -0.002) | -0.003 (-0.008 to +0.001) |
| Google minus GBM + Google | -0.044 (-0.098 to +0.008) | +0.005 (-0.044 to +0.054) | +0.060 (-0.001 to +0.121) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.1% (8.4% to 10.9%) | 18.9% (16.5% to 20.7%) | 31.0% (28.7% to 33.7%) |
| GBM | 10.9% (9.4% to 11.9%) | 20.4% (18.0% to 22.2%) | 35.8% (33.3% to 38.4%) |
| Google | 7.1% (6.0% to 8.8%) | 16.6% (14.4% to 18.6%) | 30.1% (27.6% to 32.6%) |
| GBM + Google | 11.2% (9.7% to 12.4%) | 20.4% (18.4% to 22.1%) | 36.5% (33.8% to 38.9%) |
| GBM, same formula without Google | 10.9% (9.4% to 11.9%) | 20.4% (18.0% to 22.2%) | 35.8% (33.3% to 38.4%) |
| GBM, tables only | 9.4% (8.0% to 10.6%) | 18.5% (16.0% to 20.4%) | 31.5% (29.2% to 34.3%) |
| GBM told the facts by hand | 11.2% (10.0% to 12.6%) | 22.4% (20.8% to 24.1%) | 38.5% (36.6% to 40.9%) |
| Google, tables only | 8.3% (7.1% to 10.1%) | 17.5% (15.4% to 19.4%) | 32.6% (30.0% to 35.0%) |
| Average of GBM and Google | 11.6% (9.9% to 12.6%) | 19.1% (17.2% to 21.0%) | 32.9% (30.4% to 35.4%) |
| The product's past return rate | 9.2% (8.0% to 10.0%) | 16.2% (14.7% to 17.9%) | 30.2% (27.9% to 32.1%) |
| True odds (the ceiling) | 14.4% (13.6% to 15.1%) | 26.4% (25.2% to 27.6%) | 45.8% (44.2% to 47.5%) |

## Twins: 254 pairs, 207 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 207 | All pairs, 254 | The other customer told something that is no problem with this product, 128 | The other customer told only of something that is over, and said so, 41 | The other customer told only of somebody else's problem, 38 | The other customer told nothing on the subject, 47 |
|---|---|---|---|---|---|---|
| Regression | 54.6% (47.8% to 61.4%) | 52.0% (45.7% to 58.3%) | 54.7% (46.1% to 63.3%) | 61.0% (45.7% to 75.6%) | 47.4% (31.6% to 63.2%) | 40.4% (27.6% to 54.7%) |
| GBM | 77.8% (71.6% to 83.1%) | 73.2% (67.5% to 78.7%) | 75.8% (67.7% to 83.6%) | 80.5% (66.0% to 92.7%) | 81.6% (66.6% to 92.1%) | 53.2% (38.3% to 68.1%) |
| Google | 85.0% (79.5% to 89.4%) | 84.2% (79.3% to 88.6%) | 82.0% (74.5% to 88.3%) | 95.1% (83.9% to 100.0%) | 84.2% (69.6% to 94.8%) | 80.8% (67.5% to 91.5%) |
| GBM + Google | 82.6% (76.9% to 87.4%) | 79.1% (73.7% to 83.9%) | 81.2% (73.6% to 87.5%) | 80.5% (66.0% to 92.7%) | 89.5% (75.9% to 97.4%) | 63.8% (49.5% to 76.6%) |
| GBM, same formula without Google | 77.8% (71.6% to 83.1%) | 73.2% (67.5% to 78.7%) | 75.8% (67.7% to 83.6%) | 80.5% (66.0% to 92.7%) | 81.6% (66.6% to 92.1%) | 53.2% (38.3% to 68.1%) |
| GBM, tables only | 56.5% (49.7% to 63.1%) | 52.4% (46.2% to 58.7%) | 54.7% (46.1% to 63.3%) | 61.0% (45.7% to 75.6%) | 57.9% (42.1% to 73.7%) | 34.0% (21.3% to 48.3%) |
| GBM told the facts by hand | 93.7% (89.5% to 96.6%) | 92.5% (88.6% to 95.7%) | 98.4% (94.5% to 100.0%) | 75.6% (60.7% to 87.8%) | 97.4% (86.5% to 100.0%) | 87.2% (74.8% to 95.7%) |
| Google, tables only | 58.5% (51.6% to 65.2%) | 53.5% (47.4% to 59.8%) | 53.9% (45.3% to 62.5%) | 70.7% (55.5% to 85.4%) | 60.5% (44.7% to 76.3%) | 31.9% (19.1% to 46.2%) |
| Average of GBM and Google | 86.5% (81.1% to 90.8%) | 84.7% (79.7% to 89.0%) | 83.6% (76.2% to 89.8%) | 92.7% (80.6% to 100.0%) | 89.5% (75.9% to 97.4%) | 76.6% (62.8% to 89.4%) |
| The product's past return rate | 50.0% (43.2% to 56.8%) | 50.0% (43.9% to 56.1%) | 50.0% (41.5% to 58.5%) | 50.0% (35.4% to 64.6%) | 50.0% (34.8% to 65.1%) | 50.0% (36.3% to 63.7%) |
| True odds (the ceiling) | 97.6% (94.5% to 99.5%) | 97.6% (94.9% to 99.2%) | 97.7% (93.3% to 100.0%) | 100.0% (91.4% to 100.0%) | 94.7% (82.7% to 100.0%) | 97.9% (88.9% to 100.0%) |
| Google, no photos | 83.1% (77.4% to 87.9%) | 80.3% (75.0% to 85.0%) | 78.1% (70.2% to 85.2%) | 95.1% (83.9% to 100.0%) | 86.8% (72.7% to 97.4%) | 68.1% (53.8% to 80.8%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.5% (43.7% to 57.2%) | 50.6% (44.5% to 56.7%) |
| More returns refused | 49.8% (43.0% to 56.5%) | 49.8% (43.7% to 55.9%) |
| More text by the customer, clearly above 50% | 58.5% (51.6% to 65.2%) | 56.5% (50.3% to 62.5%) |
| More conversations | 53.9% (47.1% to 60.5%) | 52.2% (46.0% to 58.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 58 | 0.73 (0.54 to 0.85) | 0.78 (0.60 to 0.88) | 0.38 (0.10 to 0.59) | 0.78 (0.62 to 0.88) |
| Runs into something told in words only | 52 | 0.72 (0.51 to 0.86) | 0.76 (0.56 to 0.88) | 0.34 (0.07 to 0.57) | 0.76 (0.56 to 0.88) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 5 | 0.70 | 0.90 | 0.70 | 0.90 |
| Runs into something never told | 74 | 0.71 (0.55 to 0.83) | 0.71 (0.56 to 0.82) | 0.69 (0.52 to 0.80) | 0.72 (0.57 to 0.83) |
| Runs into nothing | 2,855 | 0.84 (0.83 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.86) |
| False lead: told, but said to be over, or no problem here | 264 | 0.89 (0.85 to 0.92) | 0.88 (0.83 to 0.91) | 0.75 (0.68 to 0.81) | 0.88 (0.83 to 0.91) |
| Last contact by email | 1,066 | 0.84 (0.81 to 0.86) | 0.85 (0.83 to 0.87) | 0.78 (0.75 to 0.80) | 0.85 (0.83 to 0.87) |
| Last contact by chat | 727 | 0.81 (0.78 to 0.84) | 0.82 (0.79 to 0.85) | 0.74 (0.71 to 0.78) | 0.82 (0.79 to 0.85) |
| Last contact by phone | 1,194 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.87) | 0.77 (0.74 to 0.79) | 0.86 (0.84 to 0.87) |
| 1 conversation | 490 | 0.78 (0.74 to 0.82) | 0.79 (0.75 to 0.83) | 0.75 (0.71 to 0.79) | 0.79 (0.75 to 0.83) |
| 2 or 3 conversations | 818 | 0.84 (0.81 to 0.86) | 0.84 (0.81 to 0.86) | 0.78 (0.75 to 0.81) | 0.84 (0.81 to 0.86) |
| 4 to 7 conversations | 851 | 0.83 (0.80 to 0.86) | 0.85 (0.82 to 0.87) | 0.75 (0.72 to 0.79) | 0.85 (0.82 to 0.87) |
| 8 or more conversations | 828 | 0.87 (0.85 to 0.89) | 0.88 (0.86 to 0.90) | 0.78 (0.75 to 0.81) | 0.88 (0.86 to 0.90) |
| Was denied a return before | 574 | 0.84 (0.80 to 0.87) | 0.84 (0.81 to 0.87) | 0.74 (0.69 to 0.78) | 0.84 (0.81 to 0.87) |
| Told the shop a fact while being denied a return (few) | 7 | 0.75 | 0.86 | 0.82 | 0.86 |
| Never denied a return | 2,413 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| Had an approved return that was never sent | 618 | 0.83 (0.80 to 0.86) | 0.84 (0.81 to 0.87) | 0.77 (0.73 to 0.80) | 0.84 (0.81 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 4 | 0.40 | 0.40 | 0.40 | 0.40 |
| No approved return left unsent | 2,369 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.83 to 0.86) |
| Customer for less than a year | 374 | 0.75 (0.70 to 0.80) | 0.76 (0.70 to 0.80) | 0.68 (0.62 to 0.74) | 0.76 (0.70 to 0.80) |
| Customer for a year or more | 2,613 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.78 (0.76 to 0.79) | 0.86 (0.84 to 0.87) |
| On sale for less than 3 months | 168 | 0.77 (0.69 to 0.83) | 0.78 (0.71 to 0.84) | 0.66 (0.55 to 0.74) | 0.78 (0.71 to 0.84) |
| On sale for 3 months or more | 2,819 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| No photo in any conversation | 1,839 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.79) | 0.84 (0.82 to 0.85) |
| At least one photo | 1,148 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.74 to 0.80) | 0.86 (0.84 to 0.88) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 237 | 76.8% (71.0% to 81.9%) | 189 | 88.9% (83.6% to 93.1%) | 83.1% (77.1% to 87.8%) |
| told by photo only | 58 | 37.9% (26.6% to 50.8%) | 57 | 70.2% (57.3% to 80.7%) | 40.4% (28.1% to 53.3%) |
| told in words and by photo (few) | 13 | 61.5% (30.8% to 84.6%) | 8 | 75.0% | 75.0% |
| never told | 71 | 2.8% (0.0% to 9.7%) | 0 | - | - |
| told less than 3 months ago (few) | 20 | 70.0% (48.1% to 85.5%) | 7 | 100.0% | 71.4% |
| told 3 to 12 months ago | 71 | 70.4% (59.0% to 80.3%) | 57 | 89.5% (78.9% to 96.5%) | 64.9% (50.9% to 77.2%) |
| told 1 to 2 years ago | 65 | 69.2% (57.2% to 81.5%) | 53 | 81.1% (68.6% to 90.6%) | 86.8% (75.2% to 94.3%) |
| told more than 2 years ago | 152 | 67.8% (60.0% to 75.0%) | 137 | 82.5% (75.3% to 88.3%) | 71.5% (63.5% to 78.8%) |
| told by email | 121 | 63.6% (54.5% to 71.9%) | 102 | 80.4% (71.6% to 87.2%) | 66.7% (55.9% to 75.5%) |
| told by chat | 88 | 67.0% (56.6% to 76.4%) | 71 | 81.7% (71.2% to 90.1%) | 69.0% (57.5% to 80.3%) |
| told by phone | 99 | 76.8% (67.5% to 84.9%) | 81 | 91.4% (83.2% to 97.5%) | 85.2% (75.9% to 92.6%) |
| told no fact while being denied a return | 295 | 68.8% (63.3% to 73.8%) | 241 | 85.5% (80.5% to 89.6%) | 72.2% (66.2% to 77.6%) |
| told a fact while being denied a return (few) | 13 | 69.2% (38.5% to 92.3%) | 13 | 61.5% (35.5% to 84.6%) | 92.3% (66.7% to 100.0%) |
| told no fact about a return approved but never sent | 304 | 68.8% (63.3% to 73.8%) | 252 | 84.1% (79.1% to 88.5%) | 73.0% (67.2% to 78.2%) |
| told a fact about a return approved but never sent (few) | 4 | 75.0% | 2 | 100.0% | 100.0% |
| 1 conversation | 50 | 72.0% (58.3% to 84.0%) | 44 | 86.4% (73.3% to 95.5%) | 77.3% (63.0% to 88.6%) |
| 2 or 3 conversations | 98 | 72.5% (62.9% to 80.6%) | 87 | 81.6% (72.2% to 89.7%) | 70.1% (59.8% to 78.7%) |
| 4 to 7 conversations | 97 | 67.0% (57.2% to 76.3%) | 81 | 85.2% (75.9% to 92.6%) | 82.7% (73.0% to 90.1%) |
| 8 or more conversations | 63 | 63.5% (51.0% to 75.0%) | 42 | 85.7% (72.2% to 95.2%) | 57.1% (42.2% to 71.4%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 25 | 52.0% (33.5% to 72.0%) | 19 | 73.7% (51.2% to 94.7%) | 68.4% (46.0% to 89.5%) | 15 | 0.0% (0.0% to 20.4%) |
| orders_to_compare (few) | 20 | 5.0% (0.0% to 23.6%) | 12 | 83.3% (55.2% to 100.0%) | 83.3% (55.2% to 100.0%) | 52 | 1.9% (0.0% to 10.2%) |
| petite (few) | 20 | 45.0% (25.0% to 65.8%) | 16 | 81.2% (57.0% to 100.0%) | 68.8% (43.8% to 87.5%) | 27 | 7.4% (0.0% to 23.4%) |
| iphone_home (few) | 19 | 89.5% (68.6% to 100.0%) | 17 | 100.0% (81.6% to 100.0%) | 94.1% (73.0% to 100.0%) | 27 | 0.0% (0.0% to 12.5%) |
| hates_assembly (few) | 16 | 43.8% (18.8% to 68.8%) | 15 | 66.7% (40.0% to 86.7%) | 53.3% (26.7% to 80.0%) | 3 | 0.0% |
| wide_feet (few) | 15 | 100.0% (79.6% to 100.0%) | 11 | 81.8% (52.3% to 100.0%) | 72.7% (43.4% to 100.0%) | 12 | 8.3% (0.0% to 35.6%) |
| no_apps (few) | 13 | 92.3% (66.7% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 92.3% (66.7% to 100.0%) | 7 | 0.0% |
| android_home (few) | 12 | 91.7% (64.6% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 100.0% (74.1% to 100.0%) | 19 | 0.0% (0.0% to 16.8%) |
| vegan (few) | 12 | 100.0% (75.8% to 100.0%) | 8 | 100.0% | 100.0% | 18 | 16.7% (0.0% to 39.2%) |
| wool_itch (few) | 12 | 100.0% (75.8% to 100.0%) | 9 | 88.9% | 66.7% | 21 | 0.0% (0.0% to 15.5%) |
| hates_synthetics (few) | 10 | 70.0% | 7 | 85.7% | 85.7% | 40 | 5.0% (0.0% to 16.6%) |
| helps_parent (few) | 10 | 10.0% (0.0% to 40.4%) | 8 | 50.0% | 37.5% | 19 | 0.0% (0.0% to 18.4%) |
| tiny_counter (few) | 9 | 77.8% | 9 | 77.8% | 55.6% | 13 | 0.0% (0.0% to 22.8%) |
| low_sugar (few) | 8 | 75.0% | 5 | 100.0% | 60.0% | 8 | 0.0% |
| sleeps_hot (few) | 8 | 100.0% | 7 | 100.0% | 100.0% | 3 | 33.3% |
| between_sizes (few) | 7 | 71.4% | 5 | 80.0% | 60.0% | 29 | 13.8% (3.2% to 30.6%) |
| induction_hob (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 8 | 0.0% |
| nickel_allergy (few) | 7 | 100.0% | 6 | 83.3% | 50.0% | 5 | 0.0% |
| no_plastic_food (few) | 7 | 100.0% | 7 | 100.0% | 85.7% | 4 | 0.0% |
| partner_vetoes (few) | 7 | 57.1% | 4 | 100.0% | 50.0% | 17 | 0.0% (0.0% to 20.4%) |
| one_event (few) | 6 | 0.0% | 6 | 83.3% | 50.0% | 11 | 0.0% (0.0% to 27.8%) |
| small_hands (few) | 6 | 66.7% | 6 | 66.7% | 66.7% | 3 | 0.0% |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 5 | 0.0% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 8 | 0.0% |
| no_drilling (few) | 5 | 100.0% | 5 | 100.0% | 60.0% | 8 | 0.0% |
| no_outdoor_space (few) | 5 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 7 | 0.0% |
| gluten_free (few) | 4 | 100.0% | 3 | 100.0% | 66.7% | 6 | 0.0% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 7 | 14.3% |
| fragrance_sensitive (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 9 | 0.0% |
| heavy_chewer (few) | 3 | 66.7% | 3 | 100.0% | 33.3% | 6 | 16.7% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 6 | 0.0% |
| old_wiring (few) | 3 | 0.0% | 3 | 66.7% | 33.3% | 4 | 0.0% |
| picky_cat (few) | 3 | 66.7% | 3 | 66.7% | 100.0% | 7 | 14.3% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 3 | 33.3% |
| weak_wifi (few) | 2 | 100.0% | 2 | 50.0% | 100.0% | 2 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 11 | 0.0% (0.0% to 25.9%) |
| no_caffeine (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 4 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 5 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 2,854 | 54 | 0.958 (0.929 to 0.981) | 61.1% (47.6% to 73.6%) | 1.0% (0.7% to 1.5%) |
| twins | 508 | 254 | 0.917 (0.891 to 0.940) | 70.5% (64.6% to 76.0%) | 2.8% (1.2% to 5.6%) |

### What the photos add

Everyday orders with a photo in view, 1,145: ranking score 0.769 (0.740 to 0.795) with photos, 0.781 (0.754 to 0.805) without, difference -0.012 (-0.021 to -0.004).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 189 | 88.9% (83.6% to 93.1%) | 88.9% (83.6% to 93.1%) | +0.0 (-2.1 to +2.1) |
| told by photo only | 57 | 70.2% (57.3% to 80.7%) | 52.6% (39.9% to 65.0%) | +17.5 (+6.4 to +29.8) |
| told in words and by photo (few) | 8 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 79 | 47 | -0.14 (-0.32 to +0.02) | -0.02 (-0.16 to +0.14) | -0.07 (-0.21 to +0.08) |
| twins, over or somebody else's, against all others | 79 | 175 | -0.25 (-0.39 to -0.11) | -0.08 (-0.19 to +0.04) | -0.13 (-0.24 to -0.02) |
| twins, over | 41 | 47 | -0.18 (-0.37 to +0.04) | +0.01 (-0.13 to +0.16) | -0.09 (-0.23 to +0.06) |
| twins, somebody else's | 38 | 47 | -0.10 (-0.31 to +0.10) | -0.04 (-0.22 to +0.15) | -0.05 (-0.23 to +0.15) |
| twins, no problem with this product | 128 | 47 | +0.13 (-0.04 to +0.30) | +0.07 (-0.07 to +0.20) | +0.06 (-0.08 to +0.20) |
| everyday, any | 245 | 2484 | +0.11 (+0.02 to +0.21) | +0.03 (-0.05 to +0.10) | +0.02 (-0.05 to +0.10) |
| everyday, over | 7 | 2484 | -0.09 (-0.59 to +0.53) | +0.11 (-0.17 to +0.49) | +0.01 (-0.23 to +0.35) |
| everyday, no problem with this product | 239 | 2484 | +0.12 (+0.03 to +0.22) | +0.02 (-0.05 to +0.09) | +0.02 (-0.05 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 3,497 | 0 | 0 | 24,284,583 | 5,325 | 41,484 | 0.64 |
| test | tables | 3,496 | 0 | 0 | 14,584,158 | 3,282 | 24,889 | 0.48 |
| test | no_photos | 1,344 | 0 | 0 | 12,153,924 | 7,766 | 39,844 | 0.58 |
| past | messy | 1,803 | 0 | 0 | 7,764,168 | 3,177 | 27,240 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KX2N3MZ8DCD | Fleece Blanket, Full/Queen | 16% | 12% | 51% | 12% | 39% | no |
| Twins: told by photo only | K6FRS63PH64 | Ergonomic Mesh Office Chair with Headrest | 20% | 19% | 30% | 17% | 43% | no |
| Twins: told something that is no problem with this product | KXDBCVVP5F9 | Solid Oak Coffee Table | 21% | 18% | 22% | 16% | 21% | no |
| Twins: told only old news or somebody else's problem | KH44CZAYRKH | Wet Cat Food Variety Pack, 24 x 3 oz | 4% | 4% | 15% | 4% | 2% | no |
| Twins: told nothing on the subject | KAM9JGRTNMD | Tufted Chaise Lounge | 13% | 13% | 17% | 12% | 3% | yes |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 11% | 53% | yes |
| Everyday: runs into something a photo showed | KCJYYG6G93F | Plastic Food Container Set, 40 Pieces | 10% | 14% | 15% | 14% | 23% | no |
| Everyday: runs into something never told | K5N6VMXJBBE | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 24% | 54% | yes |
| Everyday: a false lead | K8STEEWAG5J | Men's Cargo Shorts, 10 in Inseam | 14% | 13% | 13% | 12% | 15% | no |
| Everyday: runs into nothing and came back | KQN9A3N368N | Electric One-Hand Pruner, Cordless | 15% | 16% | 19% | 14% | 12% | yes |
| Everyday: runs into nothing and was kept | KM38FRAVK73 | Long-Spout Watering Can, 1 qt | 11% | 12% | 11% | 11% | 11% | no |
| All test orders: the customer told a fact while being denied a return | KDF22MQZGE9 | Women's Crewneck T-Shirt, 2-Pack | 18% | 25% | 18% | 23% | 32% | no |
