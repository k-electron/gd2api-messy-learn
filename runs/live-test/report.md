# Report: live-test

> **PROVISIONAL: 3,684 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 1,885 of 9,410 past orders.**

Made 2026-12-29 16:46 UTC from 3,684 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.079 (-0.092 to -0.068), n = 3,156 of 2,029 customers<br>What M1 can show is limited: 60 of these orders (1.9% (1.4% to 2.5%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.009 to 0.019) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.078 (-0.091 to -0.066), n = 3,156 of 2,029 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.000 (-0.001 to +0.001), n = 3,156 of 2,029 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.000 (-0.006 to +0.006). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.026 (-0.034 to -0.017), n = 3,156 of 2,029 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.1% (79.7% to 89.8%), n = 215<br>Google minus GBM, hard twins: right twins +7.9 (+1.5 to +14.4) points, n = 215<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 56.7%).<br>Hard pairs whose other customer told of something harmless here, 134: Google 82.8% (75.6% to 88.8%), GBM 75.4% (67.2% to 82.8%).<br>Hard pairs whose other customer told of something over, and said so, 41: Google 95.1% (83.9% to 100.0%), GBM 80.5% (66.0% to 92.7%).<br>Of these, an agent answered that it does not stand in the way (few), 24: Google 91.7% (74.2% to 100.0%), GBM 70.8% (50.8% to 87.5%).<br>Of these, an agent did not answer that it does not stand in the way (few), 17: Google 100.0% (81.6% to 100.0%), GBM 94.1% (73.0% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 40: Google 82.5% (68.0% to 92.5%), GBM 80.0% (65.2% to 92.5%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (2.9 to 3.9) points, n = 3,156 of 2,029 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+2.9 to +3.9) points, n = 3,156 of 2,029 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 71.0% (55.2% to 84.2%), n = 38<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 60.5% (44.7% to 74.4%), n = 38<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +10.5 (-1.6 to +23.7) points, n = 38<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 38 pairs: 71.0% (55.2% to 84.2%) with photos, 60.5% (44.7% to 74.4%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 22 pairs (few) remain without the 16 in which a customer's words describe another view than the picture: 68.2% (45.5% to 86.4%) with photos, 59.1% (36.4% to 77.3%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 43 hard pairs told by photo only: 74.4% (59.8% to 86.1%) with photos, 65.1% (50.2% to 79.1%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.8% (41.1% to 69.6%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.129 (-0.318 to 0.046), n = 49 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.002 (-0.001 to +0.004), n = 3,156 of 2,029 customers<br>The gain is too small to matter. |

## Everyday orders: 3,156, of 2,029 customers

Orders of one customer are alike, so they tell as much as 2,595 independent orders would about the true odds, and as 3,147 about what came back.

14.0% (12.8% to 15.2%) came back. Saying that of every order would give a log loss of 0.405 (0.383 to 0.426).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.838 (0.825 to 0.850) | 0.754 (0.731 to 0.777) | 0.353 (0.333 to 0.373) | 0.4 (0.3 to 0.9) | +0.3 (-0.1 to +0.7) |
| GBM | 0.848 (0.835 to 0.859) | 0.754 (0.730 to 0.777) | 0.352 (0.332 to 0.372) | 0.5 (0.3 to 0.9) | +0.2 (-0.2 to +0.6) |
| Google | 0.768 (0.751 to 0.785) | 0.731 (0.706 to 0.756) | 0.372 (0.353 to 0.392) | 3.4 (2.9 to 3.9) | +3.4 (+2.9 to +3.9) |
| GBM + Google | 0.847 (0.835 to 0.858) | 0.754 (0.730 to 0.777) | 0.354 (0.333 to 0.375) | 1.4 (1.0 to 1.8) | -1.2 (-1.6 to -0.8) |
| GBM, same formula without Google | 0.848 (0.835 to 0.859) | 0.754 (0.730 to 0.777) | 0.354 (0.333 to 0.375) | 1.4 (1.1 to 1.9) | -1.2 (-1.6 to -0.8) |
| GBM, tables only | 0.846 (0.833 to 0.858) | 0.751 (0.727 to 0.773) | 0.354 (0.334 to 0.374) | 0.5 (0.4 to 1.0) | +0.3 (-0.1 to +0.7) |
| GBM told the facts by hand | 0.851 (0.838 to 0.862) | 0.757 (0.734 to 0.780) | 0.350 (0.330 to 0.370) | 0.5 (0.3 to 0.9) | +0.1 (-0.2 to +0.6) |
| Google, tables only | 0.794 (0.778 to 0.809) | 0.740 (0.715 to 0.764) | 0.361 (0.340 to 0.381) | 1.2 (0.8 to 1.7) | +1.1 (+0.7 to +1.6) |
| Average of GBM and Google | 0.824 (0.809 to 0.837) | 0.747 (0.722 to 0.771) | 0.357 (0.338 to 0.377) | 1.8 (1.4 to 2.2) | +1.8 (+1.4 to +2.2) |
| The product's past return rate | 0.779 (0.762 to 0.794) | 0.732 (0.707 to 0.756) | 0.363 (0.342 to 0.383) | 0.3 (0.2 to 0.9) | +0.2 (-0.3 to +0.7) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.811 (0.788 to 0.833) | 0.314 (0.293 to 0.335) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.014 to -0.006) | +0.000 (-0.004 to +0.005) | +0.001 (-0.002 to +0.003) |
| Regression minus Google | +0.070 (+0.057 to +0.083) | +0.023 (+0.010 to +0.036) | -0.019 (-0.027 to -0.012) |
| Regression minus GBM + Google | -0.010 (-0.014 to -0.005) | +0.000 (-0.005 to +0.005) | -0.001 (-0.004 to +0.002) |
| GBM minus Google | +0.079 (+0.068 to +0.092) | +0.023 (+0.011 to +0.036) | -0.020 (-0.027 to -0.013) |
| GBM minus GBM + Google | +0.000 (-0.001 to +0.001) | +0.000 (-0.001 to +0.001) | -0.002 (-0.004 to +0.000) |
| Google minus GBM + Google | -0.079 (-0.092 to -0.068) | -0.022 (-0.035 to -0.011) | +0.018 (+0.010 to +0.026) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (14.5% to 17.0%) | 28.5% (26.9% to 30.0%) | 46.7% (44.9% to 48.4%) |
| GBM | 16.3% (15.0% to 17.6%) | 29.0% (27.3% to 30.5%) | 47.8% (46.0% to 49.5%) |
| Google | 13.5% (12.4% to 14.9%) | 26.3% (24.6% to 27.8%) | 44.2% (42.4% to 46.1%) |
| GBM + Google | 16.6% (15.2% to 17.8%) | 29.2% (27.4% to 30.6%) | 48.0% (46.2% to 49.6%) |
| GBM, same formula without Google | 16.3% (15.0% to 17.6%) | 29.0% (27.3% to 30.5%) | 47.8% (46.0% to 49.5%) |
| GBM, tables only | 16.0% (14.5% to 17.1%) | 28.3% (26.7% to 29.8%) | 47.1% (45.5% to 48.9%) |
| GBM told the facts by hand | 17.2% (15.7% to 18.3%) | 28.9% (27.5% to 30.6%) | 47.8% (46.2% to 49.6%) |
| Google, tables only | 15.0% (13.5% to 16.0%) | 26.4% (25.0% to 28.1%) | 44.8% (43.0% to 46.7%) |
| Average of GBM and Google | 15.4% (14.0% to 16.6%) | 27.4% (25.9% to 29.0%) | 46.8% (45.1% to 48.6%) |
| The product's past return rate | 13.8% (12.4% to 15.2%) | 24.5% (22.9% to 26.2%) | 43.1% (41.2% to 45.0%) |
| True odds (the ceiling) | 25.5% (24.6% to 26.2%) | 39.7% (38.5% to 40.8%) | 57.2% (56.0% to 58.3%) |

## Twin orders: 528, of 528 customers

26.3% (23.1% to 29.7%) came back. Saying that of every order would give a log loss of 0.576 (0.543 to 0.612).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.534 (0.477 to 0.586) | 0.607 (0.560 to 0.653) | 0.601 (0.543 to 0.661) | 8.3 (7.4 to 9.3) | -8.3 (-9.2 to -7.4) |
| GBM | 0.657 (0.609 to 0.702) | 0.641 (0.593 to 0.691) | 0.573 (0.518 to 0.631) | 7.0 (6.0 to 7.9) | -7.0 (-7.9 to -6.0) |
| Google | 0.622 (0.572 to 0.669) | 0.650 (0.598 to 0.702) | 0.638 (0.587 to 0.689) | 9.6 (8.4 to 11.7) | +9.3 (+7.4 to +11.3) |
| GBM + Google | 0.680 (0.633 to 0.724) | 0.648 (0.599 to 0.699) | 0.575 (0.520 to 0.633) | 8.5 (7.6 to 9.4) | -8.5 (-9.4 to -7.6) |
| GBM, same formula without Google | 0.657 (0.609 to 0.702) | 0.641 (0.593 to 0.691) | 0.583 (0.526 to 0.644) | 9.2 (8.2 to 10.0) | -9.2 (-10.0 to -8.2) |
| GBM, tables only | 0.539 (0.482 to 0.590) | 0.605 (0.558 to 0.652) | 0.604 (0.544 to 0.666) | 8.9 (8.0 to 9.8) | -8.9 (-9.8 to -8.0) |
| GBM told the facts by hand | 0.787 (0.753 to 0.817) | 0.692 (0.642 to 0.746) | 0.530 (0.485 to 0.575) | 1.8 (1.1 to 2.8) | -1.6 (-2.5 to -0.6) |
| Google, tables only | 0.536 (0.474 to 0.591) | 0.610 (0.562 to 0.660) | 0.600 (0.541 to 0.659) | 6.7 (6.0 to 8.0) | -6.4 (-7.4 to -5.3) |
| Average of GBM and Google | 0.677 (0.632 to 0.722) | 0.662 (0.611 to 0.716) | 0.551 (0.509 to 0.595) | 3.4 (2.5 to 4.8) | +1.2 (-0.1 to +2.5) |
| The product's past return rate | 0.488 (0.430 to 0.541) | 0.579 (0.535 to 0.625) | 0.613 (0.555 to 0.675) | 8.9 (8.0 to 9.9) | -8.9 (-9.8 to -8.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.787 (0.744 to 0.831) | 0.470 (0.426 to 0.513) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.122 (-0.151 to -0.098) | -0.034 (-0.058 to -0.011) | +0.028 (+0.016 to +0.041) |
| Regression minus Google | -0.087 (-0.151 to -0.026) | -0.043 (-0.099 to +0.009) | -0.037 (-0.102 to +0.030) |
| Regression minus GBM + Google | -0.146 (-0.177 to -0.119) | -0.042 (-0.067 to -0.016) | +0.026 (+0.014 to +0.038) |
| GBM minus Google | +0.035 (-0.019 to +0.088) | -0.009 (-0.061 to +0.038) | -0.065 (-0.123 to -0.004) |
| GBM minus GBM + Google | -0.024 (-0.030 to -0.018) | -0.008 (-0.012 to -0.003) | -0.002 (-0.006 to +0.003) |
| Google minus GBM + Google | -0.059 (-0.110 to -0.006) | +0.002 (-0.043 to +0.051) | +0.063 (+0.001 to +0.122) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.9% (8.4% to 10.9%) | 19.1% (16.7% to 20.8%) | 31.4% (28.8% to 33.9%) |
| GBM | 10.7% (9.3% to 11.8%) | 20.6% (18.2% to 22.4%) | 35.6% (33.2% to 38.4%) |
| Google | 7.2% (6.1% to 8.8%) | 16.4% (14.5% to 18.4%) | 29.7% (27.4% to 32.3%) |
| GBM + Google | 11.2% (9.8% to 12.3%) | 20.3% (18.5% to 22.4%) | 36.4% (33.8% to 38.8%) |
| GBM, same formula without Google | 10.7% (9.3% to 11.8%) | 20.6% (18.2% to 22.4%) | 35.6% (33.2% to 38.4%) |
| GBM, tables only | 9.3% (8.1% to 10.7%) | 18.8% (16.1% to 20.5%) | 31.8% (29.2% to 34.5%) |
| GBM told the facts by hand | 11.2% (10.0% to 12.5%) | 22.6% (20.8% to 24.2%) | 38.6% (36.6% to 41.0%) |
| Google, tables only | 8.7% (7.1% to 10.3%) | 17.8% (15.6% to 19.7%) | 32.9% (30.2% to 35.4%) |
| Average of GBM and Google | 11.7% (10.2% to 12.6%) | 19.1% (17.3% to 21.1%) | 33.1% (30.6% to 35.5%) |
| The product's past return rate | 9.1% (8.0% to 9.9%) | 16.4% (14.7% to 17.9%) | 30.5% (28.1% to 32.1%) |
| True odds (the ceiling) | 14.4% (13.6% to 15.1%) | 26.5% (25.2% to 27.7%) | 46.1% (44.4% to 47.6%) |

## Twins: 264 pairs, 215 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 215 | All pairs, 264 | The other customer told something that is no problem with this product, 134 | The other customer told only of something that is over, and said so, 41 | The other customer told only of somebody else's problem, 40 | The other customer told nothing on the subject, 49 |
|---|---|---|---|---|---|---|
| Regression | 54.4% (47.7% to 60.9%) | 51.9% (45.8% to 58.0%) | 55.2% (46.3% to 63.4%) | 61.0% (45.7% to 75.6%) | 45.0% (30.0% to 60.2%) | 40.8% (26.5% to 55.1%) |
| GBM | 77.2% (71.2% to 82.8%) | 72.7% (67.0% to 78.0%) | 75.4% (67.4% to 82.8%) | 80.5% (66.0% to 92.7%) | 80.0% (65.2% to 90.1%) | 53.1% (38.8% to 67.3%) |
| Google | 85.1% (79.7% to 89.8%) | 84.5% (79.6% to 88.6%) | 82.8% (75.6% to 88.3%) | 95.1% (83.9% to 100.0%) | 82.5% (68.0% to 92.5%) | 81.6% (68.6% to 91.8%) |
| GBM + Google | 82.8% (77.2% to 87.5%) | 79.9% (74.7% to 84.5%) | 81.3% (73.9% to 88.1%) | 82.9% (68.7% to 92.7%) | 87.5% (73.9% to 97.5%) | 67.3% (53.1% to 79.6%) |
| GBM, same formula without Google | 77.2% (71.2% to 82.8%) | 72.7% (67.0% to 78.0%) | 75.4% (67.4% to 82.8%) | 80.5% (66.0% to 92.7%) | 80.0% (65.2% to 90.1%) | 53.1% (38.8% to 67.3%) |
| GBM, tables only | 55.8% (49.1% to 62.3%) | 51.9% (45.8% to 57.9%) | 54.5% (46.0% to 62.7%) | 61.0% (45.7% to 75.6%) | 55.0% (37.5% to 70.0%) | 34.7% (20.4% to 49.0%) |
| GBM told the facts by hand | 94.0% (89.9% to 97.2%) | 92.8% (89.0% to 95.8%) | 98.5% (94.7% to 100.0%) | 75.6% (60.7% to 87.8%) | 97.5% (87.1% to 100.0%) | 87.8% (75.8% to 95.9%) |
| Google, tables only | 58.6% (51.6% to 65.1%) | 53.8% (47.7% to 59.9%) | 54.5% (46.0% to 62.7%) | 70.7% (55.5% to 85.4%) | 60.0% (44.6% to 75.0%) | 32.6% (20.4% to 46.6%) |
| Average of GBM and Google | 86.5% (81.3% to 91.2%) | 84.9% (80.0% to 89.0%) | 84.3% (77.2% to 89.6%) | 92.7% (80.6% to 100.0%) | 87.5% (73.9% to 97.5%) | 77.5% (64.1% to 89.8%) |
| The product's past return rate | 50.0% (43.4% to 56.6%) | 50.0% (44.0% to 56.0%) | 50.0% (41.6% to 58.4%) | 50.0% (35.4% to 64.6%) | 50.0% (35.2% to 64.8%) | 50.0% (36.5% to 63.5%) |
| True odds (the ceiling) | 97.2% (94.0% to 99.1%) | 97.4% (94.6% to 98.9%) | 97.0% (92.6% to 99.2%) | 100.0% (91.4% to 100.0%) | 95.0% (83.5% to 100.0%) | 98.0% (89.3% to 100.0%) |
| Google, no photos | 83.3% (77.7% to 87.9%) | 80.7% (75.5% to 85.2%) | 79.1% (71.5% to 85.1%) | 95.1% (83.9% to 100.0%) | 85.0% (70.9% to 95.0%) | 69.4% (55.5% to 81.6%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.5% (43.8% to 57.1%) | 50.6% (44.6% to 56.5%) |
| More returns refused | 49.8% (43.1% to 56.4%) | 49.8% (43.8% to 55.8%) |
| More text by the customer, clearly above 50% | 56.7% (50.1% to 63.3%) | 54.7% (48.7% to 61.0%) |
| More conversations | 53.5% (46.8% to 60.0%) | 51.7% (45.7% to 57.7%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 60 | 0.75 (0.56 to 0.86) | 0.79 (0.63 to 0.89) | 0.34 (0.07 to 0.56) | 0.79 (0.64 to 0.88) |
| Runs into something told in words only | 54 | 0.74 (0.57 to 0.87) | 0.78 (0.60 to 0.88) | 0.29 (0.01 to 0.55) | 0.78 (0.60 to 0.88) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 5 | 0.70 | 0.90 | 0.70 | 0.90 |
| Runs into something never told | 79 | 0.71 (0.58 to 0.82) | 0.71 (0.58 to 0.81) | 0.69 (0.55 to 0.79) | 0.72 (0.59 to 0.82) |
| Runs into nothing | 3,017 | 0.84 (0.83 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.85 (0.83 to 0.86) |
| False lead: told, but said to be over, or no problem here | 276 | 0.89 (0.85 to 0.92) | 0.88 (0.84 to 0.91) | 0.76 (0.69 to 0.81) | 0.88 (0.84 to 0.91) |
| Last contact by email | 1,127 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.87) | 0.78 (0.75 to 0.80) | 0.85 (0.83 to 0.87) |
| Last contact by chat | 771 | 0.81 (0.78 to 0.84) | 0.82 (0.79 to 0.85) | 0.75 (0.71 to 0.78) | 0.82 (0.79 to 0.85) |
| Last contact by phone | 1,258 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.75 to 0.80) | 0.86 (0.84 to 0.88) |
| 1 conversation | 525 | 0.78 (0.74 to 0.82) | 0.80 (0.76 to 0.83) | 0.76 (0.71 to 0.80) | 0.80 (0.76 to 0.83) |
| 2 or 3 conversations | 869 | 0.84 (0.81 to 0.86) | 0.84 (0.82 to 0.86) | 0.78 (0.75 to 0.81) | 0.84 (0.82 to 0.86) |
| 4 to 7 conversations | 892 | 0.83 (0.81 to 0.86) | 0.85 (0.82 to 0.87) | 0.75 (0.72 to 0.79) | 0.85 (0.82 to 0.87) |
| 8 or more conversations | 870 | 0.87 (0.85 to 0.89) | 0.88 (0.86 to 0.90) | 0.78 (0.75 to 0.81) | 0.88 (0.86 to 0.90) |
| Was denied a return before | 605 | 0.84 (0.81 to 0.86) | 0.84 (0.81 to 0.87) | 0.74 (0.70 to 0.78) | 0.84 (0.81 to 0.87) |
| Told the shop a fact while being denied a return (few) | 8 | 0.83 | 0.88 | 0.83 | 0.93 |
| Never denied a return | 2,551 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.78 (0.76 to 0.79) | 0.85 (0.83 to 0.86) |
| Had an approved return that was never sent | 649 | 0.83 (0.80 to 0.86) | 0.85 (0.82 to 0.87) | 0.77 (0.74 to 0.80) | 0.85 (0.82 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 4 | 0.40 | 0.40 | 0.40 | 0.40 |
| No approved return left unsent | 2,507 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| Customer for less than a year | 393 | 0.77 (0.72 to 0.81) | 0.77 (0.72 to 0.81) | 0.70 (0.64 to 0.75) | 0.77 (0.72 to 0.81) |
| Customer for a year or more | 2,763 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.78 (0.76 to 0.79) | 0.86 (0.84 to 0.87) |
| On sale for less than 3 months | 179 | 0.75 (0.67 to 0.82) | 0.78 (0.70 to 0.84) | 0.65 (0.55 to 0.73) | 0.78 (0.69 to 0.84) |
| On sale for 3 months or more | 2,977 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.76 to 0.79) | 0.85 (0.84 to 0.86) |
| No photo in any conversation | 1,958 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.77 (0.75 to 0.79) | 0.84 (0.82 to 0.85) |
| At least one photo | 1,198 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.74 to 0.80) | 0.86 (0.84 to 0.88) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 245 | 77.1% (71.5% to 82.5%) | 195 | 89.2% (84.1% to 93.3%) | 82.0% (76.1% to 87.2%) |
| told by photo only | 62 | 37.1% (25.8% to 49.5%) | 61 | 70.5% (58.1% to 80.4%) | 42.6% (29.5% to 55.1%) |
| told in words and by photo (few) | 13 | 61.5% (30.8% to 84.6%) | 8 | 75.0% | 75.0% |
| never told | 76 | 2.6% (0.0% to 9.1%) | 0 | - | - |
| told less than 3 months ago (few) | 22 | 68.2% (47.3% to 86.4%) | 8 | 100.0% | 62.5% |
| told 3 to 12 months ago | 74 | 71.6% (60.5% to 81.1%) | 60 | 90.0% (79.8% to 96.7%) | 65.0% (51.7% to 76.7%) |
| told 1 to 2 years ago | 69 | 68.1% (56.4% to 79.7%) | 57 | 82.5% (70.6% to 91.2%) | 86.0% (74.7% to 94.7%) |
| told more than 2 years ago | 155 | 67.7% (60.0% to 74.8%) | 139 | 82.0% (74.8% to 88.5%) | 71.2% (63.2% to 79.1%) |
| told by email | 126 | 62.7% (54.0% to 71.4%) | 107 | 80.4% (71.9% to 86.9%) | 67.3% (57.9% to 75.7%) |
| told by chat | 93 | 68.8% (58.7% to 77.9%) | 75 | 82.7% (72.6% to 90.7%) | 66.7% (55.4% to 76.3%) |
| told by phone | 101 | 76.2% (67.1% to 84.2%) | 82 | 91.5% (83.4% to 96.3%) | 85.4% (76.1% to 92.7%) |
| told no fact while being denied a return | 306 | 68.6% (63.2% to 74.3%) | 250 | 85.6% (80.7% to 89.6%) | 72.0% (66.1% to 77.2%) |
| told a fact while being denied a return (few) | 14 | 71.4% (45.4% to 92.9%) | 14 | 64.3% (35.7% to 85.7%) | 85.7% (60.1% to 100.0%) |
| told no fact about a return approved but never sent | 316 | 68.7% (63.2% to 73.5%) | 262 | 84.4% (79.5% to 88.2%) | 72.5% (66.8% to 77.6%) |
| told a fact about a return approved but never sent (few) | 4 | 75.0% | 2 | 100.0% | 100.0% |
| 1 conversation | 53 | 69.8% (56.5% to 81.1%) | 46 | 87.0% (74.3% to 95.7%) | 76.1% (62.1% to 89.1%) |
| 2 or 3 conversations | 105 | 72.4% (63.1% to 80.0%) | 93 | 81.7% (72.7% to 89.2%) | 69.9% (59.9% to 79.6%) |
| 4 to 7 conversations | 98 | 67.3% (57.6% to 76.5%) | 82 | 85.4% (76.1% to 92.7%) | 81.7% (72.0% to 89.0%) |
| 8 or more conversations | 64 | 64.1% (51.7% to 75.4%) | 43 | 86.1% (72.7% to 95.3%) | 58.1% (41.9% to 72.1%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 26 | 50.0% (30.8% to 69.2%) | 20 | 75.0% (53.1% to 90.0%) | 70.0% (48.1% to 90.0%) | 16 | 0.0% (0.0% to 19.4%) |
| orders_to_compare (few) | 21 | 4.8% (0.0% to 22.7%) | 12 | 83.3% (55.2% to 100.0%) | 83.3% (55.2% to 100.0%) | 57 | 1.8% (0.0% to 9.3%) |
| petite (few) | 21 | 42.9% (19.1% to 66.7%) | 17 | 76.5% (52.7% to 94.1%) | 64.7% (41.2% to 88.2%) | 29 | 6.9% (0.0% to 22.0%) |
| iphone_home (few) | 20 | 90.0% (69.9% to 100.0%) | 18 | 100.0% (82.4% to 100.0%) | 94.4% (74.2% to 100.0%) | 27 | 0.0% (0.0% to 12.5%) |
| hates_assembly (few) | 17 | 47.1% (23.5% to 70.6%) | 16 | 68.8% (43.8% to 87.5%) | 56.2% (31.2% to 81.2%) | 3 | 0.0% |
| wide_feet (few) | 16 | 100.0% (80.6% to 100.0%) | 12 | 83.3% (55.2% to 100.0%) | 75.0% (46.8% to 100.0%) | 12 | 8.3% (0.0% to 35.6%) |
| no_apps (few) | 13 | 92.3% (66.7% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 92.3% (66.7% to 100.0%) | 7 | 0.0% |
| android_home (few) | 12 | 91.7% (64.6% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 100.0% (74.1% to 100.0%) | 21 | 0.0% (0.0% to 15.5%) |
| vegan (few) | 12 | 100.0% (75.8% to 100.0%) | 8 | 100.0% | 100.0% | 18 | 16.7% (0.0% to 39.2%) |
| wool_itch (few) | 12 | 100.0% (75.8% to 100.0%) | 9 | 88.9% | 66.7% | 21 | 0.0% (0.0% to 15.5%) |
| helps_parent (few) | 11 | 9.1% (0.0% to 37.7%) | 9 | 55.6% | 44.4% | 19 | 0.0% (0.0% to 18.4%) |
| hates_synthetics (few) | 10 | 70.0% | 7 | 85.7% | 85.7% | 41 | 4.9% (0.0% to 16.2%) |
| low_sugar (few) | 10 | 80.0% (49.0% to 100.0%) | 7 | 100.0% | 57.1% | 8 | 0.0% |
| tiny_counter (few) | 9 | 77.8% | 9 | 77.8% | 55.6% | 13 | 0.0% (0.0% to 22.8%) |
| induction_hob (few) | 8 | 100.0% | 7 | 100.0% | 71.4% | 8 | 0.0% |
| sleeps_hot (few) | 8 | 100.0% | 7 | 100.0% | 100.0% | 3 | 33.3% |
| between_sizes (few) | 7 | 71.4% | 5 | 80.0% | 60.0% | 32 | 15.6% (3.1% to 31.8%) |
| nickel_allergy (few) | 7 | 100.0% | 6 | 83.3% | 50.0% | 6 | 0.0% |
| no_plastic_food (few) | 7 | 100.0% | 7 | 100.0% | 85.7% | 4 | 0.0% |
| partner_vetoes (few) | 7 | 57.1% | 4 | 100.0% | 50.0% | 17 | 0.0% (0.0% to 20.4%) |
| small_hands (few) | 7 | 71.4% | 7 | 71.4% | 57.1% | 3 | 0.0% |
| one_event (few) | 6 | 0.0% | 6 | 83.3% | 50.0% | 11 | 0.0% (0.0% to 27.8%) |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 5 | 0.0% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 8 | 0.0% |
| no_drilling (few) | 5 | 100.0% | 5 | 100.0% | 60.0% | 8 | 0.0% |
| no_outdoor_space (few) | 5 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 7 | 0.0% |
| gluten_free (few) | 4 | 100.0% | 3 | 100.0% | 66.7% | 7 | 0.0% |
| heavy_chewer (few) | 4 | 75.0% | 4 | 100.0% | 25.0% | 6 | 16.7% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 8 | 12.5% |
| fragrance_sensitive (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 9 | 0.0% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 6 | 0.0% |
| old_wiring (few) | 3 | 0.0% | 3 | 66.7% | 33.3% | 4 | 0.0% |
| picky_cat (few) | 3 | 66.7% | 3 | 66.7% | 100.0% | 7 | 14.3% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 25.0% |
| weak_wifi (few) | 2 | 100.0% | 2 | 50.0% | 100.0% | 2 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 11 | 0.0% (0.0% to 25.9%) |
| no_caffeine (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 4 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 6 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 3,014 | 56 | 0.956 (0.926 to 0.978) | 60.7% (47.3% to 72.5%) | 1.0% (0.7% to 1.4%) |
| twins | 528 | 264 | 0.918 (0.893 to 0.940) | 70.5% (64.7% to 76.1%) | 3.0% (1.1% to 5.9%) |

### What the photos add

Everyday orders with a photo in view, 1,198: ranking score 0.771 (0.742 to 0.795) with photos, 0.782 (0.755 to 0.806) without, difference -0.012 (-0.020 to -0.004).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 195 | 89.2% (84.1% to 93.3%) | 89.2% (84.1% to 93.3%) | +0.0 (-2.1 to +2.1) |
| told by photo only | 61 | 70.5% (58.1% to 82.0%) | 54.1% (41.7% to 66.0%) | +16.4 (+5.9 to +26.2) |
| told in words and by photo (few) | 8 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 81 | 49 | -0.13 (-0.32 to +0.04) | -0.03 (-0.18 to +0.11) | -0.08 (-0.23 to +0.06) |
| twins, over or somebody else's, against all others | 81 | 183 | -0.22 (-0.37 to -0.06) | -0.06 (-0.18 to +0.06) | -0.11 (-0.23 to +0.00) |
| twins, over | 41 | 49 | -0.19 (-0.40 to +0.01) | -0.01 (-0.16 to +0.15) | -0.10 (-0.24 to +0.05) |
| twins, somebody else's | 40 | 49 | -0.06 (-0.28 to +0.17) | -0.05 (-0.22 to +0.14) | -0.06 (-0.24 to +0.14) |
| twins, no problem with this product | 134 | 49 | +0.11 (-0.06 to +0.26) | +0.03 (-0.09 to +0.16) | +0.03 (-0.10 to +0.16) |
| everyday, any | 256 | 2626 | +0.11 (+0.02 to +0.21) | +0.02 (-0.05 to +0.10) | +0.02 (-0.05 to +0.10) |
| everyday, over | 7 | 2626 | -0.09 (-0.58 to +0.51) | +0.11 (-0.18 to +0.49) | +0.00 (-0.24 to +0.33) |
| everyday, no problem with this product | 250 | 2626 | +0.12 (+0.03 to +0.21) | +0.02 (-0.05 to +0.09) | +0.02 (-0.06 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 3,684 | 0 | 0 | 25,465,909 | 5,262 | 41,484 | 0.63 |
| test | tables | 3,690 | 0 | 0 | 15,321,282 | 3,270 | 24,889 | 0.48 |
| test | no_photos | 1,410 | 0 | 0 | 12,710,097 | 7,779 | 39,844 | 0.57 |
| past | messy | 1,885 | 0 | 0 | 8,061,182 | 3,170 | 27,240 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KX2N3MZ8DCD | Fleece Blanket, Full/Queen | 16% | 12% | 51% | 12% | 39% | no |
| Twins: told by photo only | KC6MJ8KWT9E | Balloon Garland Kit, 110 Pieces | 21% | 24% | 31% | 20% | 59% | no |
| Twins: told something that is no problem with this product | KZ75P7SPM5T | Women's Narrow-Width Lace-Up Oxfords | 31% | 27% | 22% | 24% | 10% | no |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 16% | 26% | no |
| Twins: told nothing on the subject | KY6DXBK5Q4Q | Electric Standing Desk, 55 x 28 in | 13% | 13% | 18% | 12% | 28% | no |
| Everyday: runs into something told in words | KPP2RFW93J5 | Expedition Down Parka, 800 Fill | 21% | 27% | 43% | 25% | 46% | no |
| Everyday: runs into something a photo showed | KCJYYG6G93F | Plastic Food Container Set, 40 Pieces | 10% | 14% | 15% | 14% | 23% | no |
| Everyday: runs into something never told | K5N6VMXJBBE | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 24% | 54% | yes |
| Everyday: a false lead | KEN9X63HSN3 | Rice Cooker, 6 Cup | 9% | 10% | 12% | 9% | 6% | no |
| Everyday: runs into nothing and came back | K7B67PMJC46 | Doorway Pull-Up Bar | 14% | 16% | 20% | 14% | 85% | yes |
| Everyday: runs into nothing and was kept | K6HQMDREYWY | Bed Pillows, Standard, 2-Pack | 6% | 6% | 11% | 6% | 6% | no |
| All test orders: the customer told a fact while being denied a return | KDF22MQZGE9 | Women's Crewneck T-Shirt, 2-Pack | 18% | 25% | 18% | 23% | 32% | no |
