# Report: live-test

> **PROVISIONAL: 1,490 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 719 of 9,410 past orders.**

Made 2026-12-29 02:42 UTC from 1,490 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.079 (-0.099 to -0.061), n = 1,283 of 1,050 customers<br>What M1 can show is limited: 28 of these orders (2.2% (1.5% to 3.1%)) run into something the customer had told. Knowing all of that perfectly adds 0.022 (0.013 to 0.035) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.074 (-0.095 to -0.054), n = 1,283 of 1,050 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.039 (-0.053 to -0.025), n = 1,283 of 1,050 customers<br>With doubt about the formula's weights: -0.039 (-0.106 to +0.028). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.017 (-0.030 to -0.004), n = 1,283 of 1,050 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 84.3% (75.0% to 91.6%), n = 83<br>Google minus GBM, hard twins: right twins +12.0 (+1.1 to +22.9) points, n = 83<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 63.9%).<br>Hard pairs whose other customer told of something harmless here, 50: Google 78.0% (64.8% to 88.0%), GBM 68.0% (54.0% to 80.0%).<br>Hard pairs whose other customer told of something over, and said so (few), 15: Google 93.3% (70.2% to 100.0%), GBM 80.0% (54.8% to 100.0%).<br>Of these, an agent answered that it does not stand in the way (few), 8: Google 87.5%, GBM 75.0%.<br>Of these, an agent did not answer that it does not stand in the way (few), 7: Google 100.0%, GBM 85.7%.<br>Hard pairs whose other customer told of somebody else's problem (few), 18: Google 94.4% (74.2% to 100.0%), GBM 77.8% (54.8% to 94.4%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (2.8 to 4.2) points, n = 1,283 of 1,050 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+2.8 to +4.2) points, n = 1,283 of 1,050 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 75.0% (53.1% to 95.0%), n = 20<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 60.0% (38.7% to 80.0%), n = 20<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +15.0 (-5.8 to +35.0) points, n = 20<br>Too few customers or pairs for a verdict.<br>These 20 pairs (few): 75.0% (53.1% to 95.0%) with photos, 60.0% (38.7% to 80.0%) without. The photos move Google from the wrong customer to the right one in 4 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 12 pairs (few) remain without the 8 in which a customer's words describe another view than the picture: 75.0% (46.8% to 100.0%) with photos, 66.7% (39.1% to 91.7%) without. The photos move Google from the wrong customer to the right one in 2 pairs and from the right one to the wrong one in 1.<br>All 20 hard pairs told by photo only (few): 75.0% (53.1% to 95.0%) with photos, 60.0% (38.7% to 80.0%) without. The photos move Google from the wrong customer to the right one in 4 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 50.0% (29.9% to 70.1%) of them. |
| 7 | Is it fooled by old news and other people's problems? | undecided, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.223 (-0.446 to -0.000), n = 20<br>Too few customers or pairs for a verdict. |
| 8 | Is it worth turning conversations into columns for the GBM? | **holds up**, so far | GBM minus GBM, tables only, everyday: ranking score +0.005 (+0.000 to +0.011), n = 1,283 of 1,050 customers<br>With products redrawn instead of customers: undecided. |

## Everyday orders: 1,283, of 1,050 customers

Orders of one customer are alike, so they tell as much as 1,166 independent orders would about the true odds, and as 1,280 about what came back.

14.0% (12.2% to 16.0%) came back. Saying that of every order would give a log loss of 0.406 (0.372 to 0.441).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.825 (0.802 to 0.844) | 0.727 (0.687 to 0.765) | 0.365 (0.331 to 0.401) | 0.4 (0.4 to 1.2) | +0.3 (-0.3 to +0.9) |
| GBM | 0.841 (0.821 to 0.859) | 0.726 (0.687 to 0.764) | 0.366 (0.333 to 0.402) | 0.3 (0.3 to 1.1) | +0.2 (-0.4 to +0.8) |
| Google | 0.762 (0.735 to 0.786) | 0.703 (0.661 to 0.745) | 0.385 (0.352 to 0.417) | 3.5 (2.8 to 4.2) | +3.5 (+2.8 to +4.2) |
| GBM + Google | 0.802 (0.776 to 0.825) | 0.715 (0.674 to 0.754) | 0.378 (0.341 to 0.416) | 3.1 (2.5 to 3.8) | -2.7 (-3.4 to -2.1) |
| GBM, same formula without Google | 0.841 (0.821 to 0.859) | 0.726 (0.687 to 0.764) | 0.374 (0.337 to 0.412) | 3.4 (2.8 to 4.0) | -2.4 (-3.1 to -1.8) |
| GBM, tables only | 0.836 (0.815 to 0.854) | 0.722 (0.682 to 0.761) | 0.367 (0.334 to 0.402) | 0.7 (0.4 to 1.3) | +0.3 (-0.3 to +0.9) |
| GBM told the facts by hand | 0.846 (0.827 to 0.864) | 0.732 (0.695 to 0.772) | 0.364 (0.330 to 0.399) | 0.5 (0.4 to 1.2) | +0.2 (-0.4 to +0.8) |
| Google, tables only | 0.779 (0.754 to 0.802) | 0.705 (0.664 to 0.746) | 0.377 (0.343 to 0.412) | 1.6 (1.1 to 2.3) | +1.3 (+0.6 to +1.9) |
| Average of GBM and Google | 0.820 (0.797 to 0.839) | 0.720 (0.680 to 0.760) | 0.370 (0.338 to 0.403) | 1.9 (1.4 to 2.5) | +1.9 (+1.2 to +2.5) |
| The product's past return rate | 0.755 (0.728 to 0.780) | 0.704 (0.661 to 0.744) | 0.373 (0.339 to 0.409) | 0.8 (0.4 to 1.5) | +0.2 (-0.5 to +0.8) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.797 (0.762 to 0.831) | 0.327 (0.294 to 0.361) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.017 (-0.024 to -0.010) | +0.001 (-0.008 to +0.010) | -0.001 (-0.004 to +0.003) |
| Regression minus Google | +0.062 (+0.043 to +0.083) | +0.023 (-0.000 to +0.048) | -0.019 (-0.032 to -0.007) |
| Regression minus GBM + Google | +0.022 (+0.009 to +0.036) | +0.012 (-0.004 to +0.028) | -0.013 (-0.022 to -0.003) |
| GBM minus Google | +0.079 (+0.061 to +0.099) | +0.022 (+0.000 to +0.045) | -0.018 (-0.030 to -0.007) |
| GBM minus GBM + Google | +0.039 (+0.025 to +0.053) | +0.011 (-0.005 to +0.028) | -0.012 (-0.021 to -0.002) |
| Google minus GBM + Google | -0.040 (-0.062 to -0.016) | -0.011 (-0.038 to +0.016) | +0.007 (-0.010 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.0% (13.2% to 16.9%) | 26.8% (24.4% to 28.9%) | 44.6% (42.5% to 47.6%) |
| GBM | 14.4% (12.9% to 16.3%) | 27.1% (24.7% to 29.3%) | 46.0% (43.8% to 48.5%) |
| Google | 14.1% (12.1% to 15.8%) | 26.0% (23.6% to 28.1%) | 44.3% (41.6% to 46.8%) |
| GBM + Google | 14.8% (13.2% to 16.7%) | 27.0% (24.3% to 29.0%) | 44.8% (42.3% to 47.3%) |
| GBM, same formula without Google | 14.4% (12.9% to 16.3%) | 27.1% (24.7% to 29.3%) | 46.0% (43.8% to 48.5%) |
| GBM, tables only | 14.5% (13.0% to 16.2%) | 26.0% (24.0% to 28.6%) | 45.4% (42.8% to 47.8%) |
| GBM told the facts by hand | 15.4% (13.6% to 17.5%) | 27.4% (25.1% to 29.6%) | 46.2% (43.9% to 48.6%) |
| Google, tables only | 14.2% (12.6% to 16.0%) | 26.7% (24.1% to 28.8%) | 44.5% (41.5% to 46.9%) |
| Average of GBM and Google | 15.4% (13.2% to 16.8%) | 27.1% (24.6% to 29.1%) | 45.0% (42.7% to 47.7%) |
| The product's past return rate | 13.0% (10.9% to 15.0%) | 23.4% (21.1% to 25.7%) | 41.5% (38.9% to 44.2%) |
| True odds (the ceiling) | 24.3% (22.9% to 25.4%) | 38.4% (36.6% to 40.0%) | 56.2% (54.6% to 57.9%) |

## Twin orders: 207, of 207 customers

28.5% (23.3% to 33.8%) came back. Saying that of every order would give a log loss of 0.598 (0.550 to 0.646).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.462 (0.367 to 0.551) | 0.570 (0.492 to 0.645) | 0.654 (0.559 to 0.754) | 9.2 (7.8 to 10.7) | -9.2 (-10.6 to -7.8) |
| GBM | 0.588 (0.501 to 0.666) | 0.610 (0.529 to 0.688) | 0.624 (0.535 to 0.716) | 8.1 (6.6 to 9.4) | -8.1 (-9.4 to -6.6) |
| Google | 0.558 (0.480 to 0.636) | 0.638 (0.559 to 0.720) | 0.634 (0.554 to 0.722) | 8.7 (7.0 to 12.0) | +7.1 (+3.9 to +10.3) |
| GBM + Google | 0.282 (0.154 to 0.399) | 0.549 (0.468 to 0.624) | 0.735 (0.619 to 0.859) | 15.6 (13.7 to 17.4) | -15.6 (-17.4 to -13.7) |
| GBM, same formula without Google | 0.588 (0.501 to 0.666) | 0.610 (0.529 to 0.688) | 0.657 (0.560 to 0.760) | 12.6 (10.9 to 14.2) | -12.5 (-14.2 to -10.9) |
| GBM, tables only | 0.466 (0.370 to 0.556) | 0.568 (0.493 to 0.639) | 0.658 (0.560 to 0.759) | 9.7 (8.3 to 11.3) | -9.7 (-11.2 to -8.3) |
| GBM told the facts by hand | 0.752 (0.689 to 0.806) | 0.657 (0.575 to 0.733) | 0.571 (0.498 to 0.646) | 3.1 (2.2 to 4.8) | -2.9 (-4.2 to -1.4) |
| Google, tables only | 0.476 (0.378 to 0.561) | 0.571 (0.492 to 0.648) | 0.649 (0.556 to 0.747) | 8.0 (6.6 to 9.6) | -8.0 (-9.5 to -6.5) |
| Average of GBM and Google | 0.609 (0.535 to 0.682) | 0.648 (0.568 to 0.727) | 0.579 (0.511 to 0.652) | 4.3 (2.8 to 6.4) | -0.5 (-2.6 to +1.7) |
| The product's past return rate | 0.427 (0.336 to 0.511) | 0.576 (0.502 to 0.648) | 0.650 (0.558 to 0.747) | 9.3 (7.8 to 10.9) | -9.3 (-10.9 to -7.8) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.767 (0.695 to 0.832) | 0.500 (0.430 to 0.579) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.126 (-0.175 to -0.084) | -0.040 (-0.077 to -0.006) | +0.030 (+0.013 to +0.049) |
| Regression minus Google | -0.097 (-0.209 to +0.014) | -0.068 (-0.159 to +0.020) | +0.020 (-0.076 to +0.118) |
| Regression minus GBM + Google | +0.179 (+0.115 to +0.251) | +0.021 (-0.020 to +0.068) | -0.081 (-0.116 to -0.047) |
| GBM minus Google | +0.029 (-0.068 to +0.122) | -0.028 (-0.110 to +0.052) | -0.010 (-0.099 to +0.077) |
| GBM minus GBM + Google | +0.305 (+0.241 to +0.387) | +0.062 (+0.013 to +0.116) | -0.111 (-0.155 to -0.070) |
| Google minus GBM + Google | +0.276 (+0.152 to +0.413) | +0.089 (-0.007 to +0.191) | -0.101 (-0.218 to +0.013) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.8% (7.4% to 12.5%) | 17.6% (13.6% to 21.1%) | 31.2% (26.7% to 34.4%) |
| GBM | 11.8% (9.5% to 13.7%) | 21.1% (17.9% to 24.4%) | 34.2% (30.1% to 39.4%) |
| Google | 7.0% (4.9% to 10.6%) | 16.3% (12.3% to 18.9%) | 30.4% (26.0% to 34.5%) |
| GBM + Google | 8.6% (5.6% to 10.6%) | 15.6% (12.4% to 19.1%) | 29.3% (24.6% to 33.4%) |
| GBM, same formula without Google | 11.8% (9.5% to 13.7%) | 21.1% (17.9% to 24.4%) | 34.2% (30.1% to 39.4%) |
| GBM, tables only | 10.3% (7.4% to 12.6%) | 17.2% (13.5% to 21.3%) | 30.3% (26.5% to 34.6%) |
| GBM told the facts by hand | 13.3% (11.3% to 14.5%) | 23.7% (20.6% to 25.9%) | 39.6% (36.0% to 43.0%) |
| Google, tables only | 10.3% (8.0% to 12.3%) | 18.9% (15.7% to 22.0%) | 31.4% (27.4% to 35.4%) |
| Average of GBM and Google | 11.3% (8.4% to 13.5%) | 17.2% (14.4% to 21.1%) | 32.3% (28.4% to 36.5%) |
| The product's past return rate | 8.9% (7.6% to 10.0%) | 16.5% (14.3% to 18.1%) | 29.4% (25.8% to 32.2%) |
| True odds (the ceiling) | 14.4% (13.3% to 15.4%) | 26.4% (24.6% to 28.1%) | 45.9% (43.3% to 48.4%) |

## Twins: 103 pairs, 83 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 83 | All pairs, 103 | The other customer told something that is no problem with this product, 50 | The other customer told only of something that is over, and said so (few), 15 | The other customer told only of somebody else's problem (few), 18 | The other customer told nothing on the subject (few), 20 |
|---|---|---|---|---|---|---|
| Regression | 55.4% (44.6% to 66.3%) | 51.5% (41.8% to 61.2%) | 56.0% (42.0% to 70.0%) | 66.7% (41.7% to 86.7%) | 44.4% (22.2% to 66.7%) | 35.0% (15.0% to 56.7%) |
| GBM | 72.3% (61.8% to 81.9%) | 67.0% (57.4% to 75.7%) | 68.0% (54.2% to 80.0%) | 80.0% (54.8% to 100.0%) | 77.8% (54.8% to 94.4%) | 45.0% (25.0% to 65.8%) |
| Google | 84.3% (75.0% to 91.6%) | 82.5% (74.1% to 89.3%) | 78.0% (64.8% to 90.0%) | 93.3% (70.2% to 100.0%) | 94.4% (74.2% to 100.0%) | 75.0% (53.1% to 90.1%) |
| GBM + Google | 41.0% (30.1% to 51.8%) | 35.9% (26.2% to 45.5%) | 42.0% (28.0% to 56.0%) | 53.3% (30.1% to 80.0%) | 27.8% (11.1% to 50.9%) | 15.0% (0.0% to 36.0%) |
| GBM, same formula without Google | 72.3% (61.8% to 81.9%) | 67.0% (57.4% to 75.7%) | 68.0% (54.2% to 80.0%) | 80.0% (54.8% to 100.0%) | 77.8% (54.8% to 94.4%) | 45.0% (25.0% to 65.8%) |
| GBM, tables only | 56.6% (45.8% to 67.5%) | 51.5% (41.8% to 61.2%) | 54.0% (40.0% to 68.0%) | 66.7% (41.7% to 86.7%) | 55.6% (33.3% to 77.8%) | 30.0% (10.0% to 51.9%) |
| GBM told the facts by hand | 94.0% (86.7% to 98.8%) | 90.3% (83.0% to 95.2%) | 98.0% (89.5% to 100.0%) | 73.3% (48.0% to 93.3%) | 100.0% (82.4% to 100.0%) | 75.0% (53.1% to 95.0%) |
| Google, tables only | 59.0% (48.2% to 69.0%) | 52.4% (42.7% to 62.1%) | 52.0% (38.0% to 66.0%) | 80.0% (54.8% to 100.0%) | 61.1% (38.6% to 83.3%) | 25.0% (5.0% to 46.9%) |
| Average of GBM and Google | 87.9% (79.2% to 94.0%) | 83.5% (75.1% to 90.3%) | 82.0% (69.2% to 92.0%) | 93.3% (70.2% to 100.0%) | 100.0% (82.4% to 100.0%) | 65.0% (43.3% to 85.0%) |
| The product's past return rate | 50.0% (39.5% to 60.5%) | 50.0% (40.5% to 59.5%) | 50.0% (36.6% to 63.4%) | 50.0% (27.4% to 72.6%) | 50.0% (29.0% to 71.0%) | 50.0% (29.9% to 70.1%) |
| True odds (the ceiling) | 97.6% (91.6% to 100.0%) | 97.1% (91.8% to 100.0%) | 96.0% (86.5% to 100.0%) | 100.0% (79.6% to 100.0%) | 100.0% (82.4% to 100.0%) | 95.0% (76.4% to 100.0%) |
| Google, no photos | 80.7% (71.0% to 87.9%) | 74.8% (65.6% to 82.5%) | 72.0% (58.3% to 84.0%) | 93.3% (70.2% to 100.0%) | 94.4% (74.2% to 100.0%) | 50.0% (29.9% to 70.1%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.6% (40.1% to 61.1%) | 50.5% (41.0% to 60.0%) |
| More returns refused | 49.4% (38.9% to 59.9%) | 49.5% (40.1% to 59.0%) |
| More text by the customer, clearly above 50% | 63.9% (53.0% to 74.7%) | 60.7% (51.0% to 69.9%) |
| More conversations | 51.2% (40.6% to 61.7%) | 50.5% (41.0% to 60.0%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told (few) | 28 | 0.76 (0.48 to 0.92) | 0.79 (0.52 to 0.92) | 0.38 (0.00 to 0.71) | 0.68 (0.38 to 0.86) |
| Runs into something told in words only (few) | 24 | 0.73 (0.39 to 0.92) | 0.76 (0.46 to 0.91) | 0.25 (-0.22 to 0.63) | 0.67 (0.31 to 0.87) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 3 | 1.00 | 1.00 | 1.00 | 1.00 |
| Runs into something never told | 34 | 0.67 (0.40 to 0.86) | 0.69 (0.43 to 0.87) | 0.67 (0.42 to 0.83) | 0.66 (0.39 to 0.85) |
| Runs into nothing | 1,221 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.76 (0.73 to 0.78) | 0.82 (0.80 to 0.84) |
| False lead: told, but said to be over, or no problem here | 105 | 0.88 (0.79 to 0.93) | 0.86 (0.77 to 0.93) | 0.77 (0.65 to 0.86) | 0.84 (0.73 to 0.91) |
| Last contact by email | 458 | 0.84 (0.81 to 0.87) | 0.85 (0.82 to 0.88) | 0.78 (0.73 to 0.81) | 0.81 (0.77 to 0.85) |
| Last contact by chat | 326 | 0.78 (0.72 to 0.83) | 0.80 (0.75 to 0.84) | 0.73 (0.66 to 0.78) | 0.77 (0.71 to 0.82) |
| Last contact by phone | 499 | 0.84 (0.81 to 0.87) | 0.86 (0.82 to 0.88) | 0.77 (0.72 to 0.81) | 0.82 (0.78 to 0.85) |
| 1 conversation | 216 | 0.77 (0.70 to 0.82) | 0.79 (0.72 to 0.84) | 0.75 (0.68 to 0.81) | 0.77 (0.70 to 0.82) |
| 2 or 3 conversations | 367 | 0.86 (0.82 to 0.89) | 0.86 (0.83 to 0.89) | 0.80 (0.76 to 0.84) | 0.83 (0.79 to 0.87) |
| 4 to 7 conversations | 365 | 0.79 (0.74 to 0.84) | 0.82 (0.78 to 0.86) | 0.72 (0.66 to 0.77) | 0.78 (0.73 to 0.83) |
| 8 or more conversations | 335 | 0.85 (0.82 to 0.88) | 0.86 (0.83 to 0.89) | 0.77 (0.72 to 0.81) | 0.82 (0.76 to 0.86) |
| Was denied a return before | 237 | 0.84 (0.78 to 0.88) | 0.85 (0.81 to 0.89) | 0.73 (0.66 to 0.79) | 0.82 (0.77 to 0.86) |
| Told the shop a fact while being denied a return (few) | 1 | - | - | - | - |
| Never denied a return | 1,046 | 0.82 (0.80 to 0.84) | 0.84 (0.82 to 0.86) | 0.77 (0.74 to 0.79) | 0.80 (0.76 to 0.82) |
| Had an approved return that was never sent | 266 | 0.80 (0.74 to 0.86) | 0.83 (0.77 to 0.87) | 0.77 (0.71 to 0.82) | 0.79 (0.72 to 0.85) |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent | 1,017 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.76 (0.73 to 0.79) | 0.80 (0.78 to 0.83) |
| Customer for less than a year | 171 | 0.77 (0.70 to 0.83) | 0.80 (0.73 to 0.85) | 0.70 (0.61 to 0.77) | 0.77 (0.70 to 0.84) |
| Customer for a year or more | 1,112 | 0.83 (0.81 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.74 to 0.80) | 0.81 (0.78 to 0.83) |
| On sale for less than 3 months | 89 | 0.80 (0.69 to 0.86) | 0.82 (0.73 to 0.87) | 0.69 (0.55 to 0.79) | 0.79 (0.67 to 0.87) |
| On sale for 3 months or more | 1,194 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.86) | 0.77 (0.74 to 0.79) | 0.80 (0.78 to 0.83) |
| No photo in any conversation | 799 | 0.82 (0.79 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.71 to 0.78) | 0.80 (0.76 to 0.82) |
| At least one photo | 484 | 0.84 (0.80 to 0.86) | 0.85 (0.82 to 0.88) | 0.78 (0.74 to 0.81) | 0.82 (0.78 to 0.85) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 92 | 77.2% (67.6% to 85.9%) | 70 | 88.6% (79.0% to 95.7%) | 80.0% (69.2% to 88.6%) |
| told by photo only | 31 | 32.3% (16.1% to 51.6%) | 30 | 70.0% (52.1% to 86.7%) | 40.0% (23.3% to 57.7%) |
| told in words and by photo (few) | 6 | 33.3% | 3 | 66.7% | 33.3% |
| never told | 32 | 3.1% (0.0% to 15.8%) | 0 | - | - |
| told less than 3 months ago (few) | 10 | 70.0% (39.7% to 90.0%) | 1 | 100.0% | 0.0% |
| told 3 to 12 months ago | 31 | 67.7% (50.1% to 83.9%) | 25 | 84.0% (65.3% to 96.0%) | 52.0% (32.0% to 72.0%) |
| told 1 to 2 years ago (few) | 26 | 57.7% (38.5% to 76.9%) | 22 | 77.3% (56.6% to 90.9%) | 81.8% (61.5% to 95.5%) |
| told more than 2 years ago | 62 | 64.5% (51.6% to 77.4%) | 55 | 83.6% (71.7% to 92.7%) | 69.1% (56.0% to 80.0%) |
| told by email | 49 | 67.3% (53.4% to 79.6%) | 41 | 82.9% (68.7% to 92.7%) | 68.3% (53.0% to 82.9%) |
| told by chat | 38 | 47.4% (31.6% to 63.2%) | 30 | 73.3% (55.5% to 86.7%) | 53.3% (36.1% to 73.3%) |
| told by phone | 42 | 76.2% (61.5% to 88.1%) | 32 | 90.6% (75.8% to 100.0%) | 78.1% (61.3% to 90.6%) |
| told no fact while being denied a return | 127 | 64.6% (55.9% to 72.5%) | 101 | 83.2% (74.7% to 90.1%) | 67.3% (57.7% to 76.2%) |
| told a fact while being denied a return (few) | 2 | 50.0% | 2 | 50.0% | 50.0% |
| told no fact about a return approved but never sent | 128 | 64.1% (55.5% to 72.7%) | 102 | 82.3% (73.8% to 89.2%) | 66.7% (57.1% to 75.5%) |
| told a fact about a return approved but never sent (few) | 1 | 100.0% | 1 | 100.0% | 100.0% |
| 1 conversation (few) | 23 | 60.9% (40.8% to 78.3%) | 20 | 80.0% (58.4% to 95.0%) | 75.0% (53.1% to 90.0%) |
| 2 or 3 conversations | 40 | 72.5% (57.2% to 85.0%) | 34 | 76.5% (60.0% to 91.2%) | 64.7% (47.9% to 79.4%) |
| 4 to 7 conversations | 38 | 57.9% (42.1% to 73.7%) | 31 | 87.1% (71.2% to 96.8%) | 74.2% (56.8% to 90.3%) |
| 8 or more conversations (few) | 28 | 64.3% (42.9% to 82.1%) | 18 | 88.9% (67.2% to 100.0%) | 50.0% (27.8% to 72.2%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 14 | 42.9% (14.3% to 71.4%) | 11 | 81.8% (52.3% to 100.0%) | 63.6% (27.3% to 90.9%) | 4 | 0.0% |
| iphone_home (few) | 10 | 90.0% (59.6% to 100.0%) | 8 | 100.0% | 100.0% | 11 | 0.0% (0.0% to 25.9%) |
| hates_assembly (few) | 8 | 50.0% | 7 | 71.4% | 57.1% | 0 | - |
| orders_to_compare (few) | 8 | 0.0% | 5 | 100.0% | 80.0% | 17 | 0.0% (0.0% to 18.4%) |
| wide_feet (few) | 7 | 100.0% | 5 | 100.0% | 80.0% | 6 | 16.7% |
| petite (few) | 6 | 50.0% | 4 | 75.0% | 50.0% | 13 | 0.0% (0.0% to 22.8%) |
| helps_parent (few) | 5 | 0.0% | 4 | 50.0% | 50.0% | 8 | 0.0% |
| no_apps (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 2 | 0.0% |
| sleeps_hot (few) | 5 | 100.0% | 4 | 100.0% | 100.0% | 2 | 0.0% |
| big_dog (few) | 4 | 100.0% | 4 | 75.0% | 100.0% | 3 | 0.0% |
| low_sugar (few) | 4 | 50.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| one_event (few) | 4 | 0.0% | 4 | 75.0% | 50.0% | 2 | 0.0% |
| tiny_counter (few) | 4 | 100.0% | 4 | 75.0% | 25.0% | 7 | 0.0% |
| android_home (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 7 | 0.0% |
| between_sizes (few) | 3 | 66.7% | 2 | 50.0% | 50.0% | 9 | 0.0% |
| nickel_allergy (few) | 3 | 100.0% | 3 | 66.7% | 33.3% | 3 | 0.0% |
| no_outdoor_space (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| no_plastic_food (few) | 3 | 100.0% | 3 | 100.0% | 66.7% | 2 | 0.0% |
| small_hands (few) | 3 | 66.7% | 3 | 33.3% | 66.7% | 1 | 0.0% |
| wool_itch (few) | 3 | 100.0% | 2 | 100.0% | 0.0% | 8 | 0.0% |
| fragrance_sensitive (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 3 | 0.0% |
| hates_synthetics (few) | 2 | 50.0% | 2 | 100.0% | 50.0% | 15 | 13.3% (0.0% to 38.2%) |
| induction_hob (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 2 | 0.0% |
| mouthing_toddler (few) | 2 | 0.0% | 2 | 50.0% | 50.0% | 4 | 0.0% |
| no_drilling (few) | 2 | 100.0% | 2 | 100.0% | 50.0% | 3 | 0.0% |
| partner_vetoes (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 9 | 0.0% |
| vegan (few) | 2 | 100.0% | 0 | - | - | 6 | 0.0% |
| back_injury (few) | 1 | 100.0% | 0 | - | - | 3 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| gluten_free (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| heavy_chewer (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 5 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| picky_cat (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 0 | - |
| small_apartment (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| weak_wifi (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| low_vision (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| narrow_stairs (few) | 0 | - | 0 | - | - | 1 | 100.0% |
| no_caffeine (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 1,232 | 26 | 0.946 (0.893 to 0.987) | 61.5% (42.3% to 80.8%) | 0.7% (0.2% to 1.3%) |
| twins | 207 | 103 | 0.894 (0.848 to 0.933) | 65.0% (55.5% to 73.6%) | 2.9% (0.0% to 8.1%) |

### What the photos add

Everyday orders with a photo in view, 484: ranking score 0.778 (0.738 to 0.813) with photos, 0.785 (0.746 to 0.820) without, difference -0.007 (-0.018 to +0.003).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 70 | 88.6% (79.0% to 95.7%) | 88.6% (79.0% to 95.7%) | +0.0 (-4.0 to +4.0) |
| told by photo only | 30 | 70.0% (52.1% to 86.7%) | 43.3% (26.7% to 60.8%) | +26.7 (+7.7 to +46.7) |
| told in words and by photo (few) | 3 | 66.7% | 66.7% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 33 | 20 | -0.22 (-0.45 to +0.01) | -0.12 (-0.30 to +0.07) | -0.19 (-0.37 to -0.01) |
| twins, over or somebody else's, against all others | 33 | 70 | -0.29 (-0.50 to -0.09) | -0.12 (-0.29 to +0.04) | -0.18 (-0.35 to -0.01) |
| twins, over | 15 | 20 | -0.35 (-0.65 to -0.04) | -0.17 (-0.38 to +0.06) | -0.28 (-0.48 to -0.03) |
| twins, somebody else's | 18 | 20 | -0.12 (-0.35 to +0.10) | -0.09 (-0.30 to +0.13) | -0.13 (-0.35 to +0.09) |
| twins, no problem with this product | 50 | 20 | +0.09 (-0.14 to +0.33) | -0.00 (-0.18 to +0.19) | -0.02 (-0.19 to +0.17) |
| everyday, any | 93 | 1081 | +0.15 (+0.03 to +0.28) | +0.07 (-0.04 to +0.17) | +0.07 (-0.04 to +0.18) |
| everyday, over | 1 | 1081 | -0.00 | +0.19 | -0.08 |
| everyday, no problem with this product | 92 | 1081 | +0.16 (+0.04 to +0.29) | +0.06 (-0.05 to +0.19) | +0.07 (-0.05 to +0.20) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 1,493 | 0 | 0 | 10,167,669 | 5,248 | 41,484 | 0.64 |
| test | tables | 1,494 | 0 | 0 | 6,123,388 | 3,260 | 24,359 | 0.47 |
| test | no_photos | 567 | 0 | 0 | 4,952,141 | 7,469 | 39,844 | 0.57 |
| past | messy | 719 | 0 | 0 | 3,093,732 | 3,248 | 27,149 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KX2N3MZ8DCD | Fleece Blanket, Full/Queen | 16% | 12% | 51% | 10% | 39% | no |
| Twins: told by photo only | KR8TXAH68KY | Hoodie, Boxy Fit, Heavy Fleece | 21% | 19% | 30% | 11% | 47% | yes |
| Twins: told something that is no problem with this product | KQQ6RAM4P59 | Petite Knit Pajama Set | 21% | 22% | 20% | 13% | 13% | no |
| Twins: told only old news or somebody else's problem | K93ZBJBVXJ2 | Fleece Donut Dog Bed, 30 in | 11% | 10% | 16% | 8% | 6% | no |
| Twins: told nothing on the subject | K9M5DCE5HXW | Full-Motion TV Wall Mount, 32-65 in | 11% | 11% | 18% | 12% | 8% | yes |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 22% | 70% | yes |
| Everyday: runs into something a photo showed | K2ZQ2PHW4RT | Women's Satin Pajama Set, Notch Collar | 9% | 11% | 9% | 8% | 27% | yes |
| Everyday: runs into something never told | KKMFKY9F5VM | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 19% | 90% | yes |
| Everyday: a false lead | KJ55M2SH2BV | World Spice Collection, 20 Jars | 4% | 3% | 12% | 4% | 3% | no |
| Everyday: runs into nothing and came back | KK4C7RPVSGR | Women's Snap-Front House Dress | 26% | 23% | 18% | 12% | 74% | yes |
| Everyday: runs into nothing and was kept | KKM3X8BEBFM | Large Button Universal Remote | 9% | 10% | 11% | 9% | 14% | no |
| All test orders: the customer told a fact while being denied a return | KR9Z4YCDCWS | Men's Side-Elastic Relaxed Pants | 20% | 23% | 38% | 12% | 27% | no |
