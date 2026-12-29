# Report: live-test

> **PROVISIONAL: 4,006 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 2,041 of 9,410 past orders.**

Made 2026-12-29 18:50 UTC from 4,006 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.094 to -0.070), n = 3,432 of 2,142 customers<br>What M1 can show is limited: 68 of these orders (2.0% (1.5% to 2.5%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.009 to 0.019) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.080 (-0.093 to -0.068), n = 3,432 of 2,142 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.000 (-0.001 to +0.001), n = 3,432 of 2,142 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.000 (-0.004 to +0.003). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.027 (-0.035 to -0.019), n = 3,432 of 2,142 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | undecided, so far | Google, hard twins: right twins 84.2% (79.0% to 88.5%), n = 234<br>Google minus GBM, hard twins: right twins +6.4 (+0.0 to +12.6) points, n = 234<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 56.8%).<br>Hard pairs whose other customer told of something harmless here, 147: Google 81.6% (74.6% to 87.8%), GBM 76.2% (68.7% to 83.0%).<br>Hard pairs whose other customer told of something over, and said so, 43: Google 95.3% (84.5% to 100.0%), GBM 81.4% (67.4% to 93.0%).<br>Of these, an agent answered that it does not stand in the way (few), 25: Google 92.0% (75.0% to 100.0%), GBM 72.0% (52.4% to 88.0%).<br>Of these, an agent did not answer that it does not stand in the way (few), 18: Google 100.0% (82.4% to 100.0%), GBM 94.4% (74.2% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 44: Google 81.8% (68.0% to 93.2%), GBM 79.5% (65.5% to 90.9%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (2.9 to 3.8) points, n = 3,432 of 2,142 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+2.9 to +3.8) points, n = 3,432 of 2,142 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 72.5% (57.2% to 85.0%), n = 40<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 62.5% (47.0% to 77.5%), n = 40<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +10.0 (-1.6 to +22.5) points, n = 40<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 40 pairs: 72.5% (57.2% to 85.0%) with photos, 62.5% (47.0% to 77.5%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 23 pairs (few) remain without the 17 in which a customer's words describe another view than the picture: 69.6% (49.1% to 87.0%) with photos, 60.9% (40.8% to 78.3%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 45 hard pairs told by photo only: 75.6% (61.3% to 88.9%) with photos, 66.7% (52.1% to 80.0%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.6% (41.2% to 69.1%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.098 (-0.278 to 0.084), n = 53 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.001 to +0.004), n = 3,432 of 2,142 customers<br>The gain is too small to matter. |

## Everyday orders: 3,432, of 2,142 customers

Orders of one customer are alike, so they tell as much as 2,694 independent orders would about the true odds, and as 3,361 about what came back.

14.2% (13.1% to 15.3%) came back. Saying that of every order would give a log loss of 0.408 (0.388 to 0.429).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.836 (0.822 to 0.847) | 0.753 (0.730 to 0.775) | 0.356 (0.337 to 0.376) | 0.4 (0.3 to 0.9) | +0.3 (-0.1 to +0.7) |
| GBM | 0.846 (0.834 to 0.857) | 0.755 (0.732 to 0.777) | 0.355 (0.336 to 0.375) | 0.4 (0.3 to 0.9) | +0.1 (-0.3 to +0.5) |
| Google | 0.765 (0.747 to 0.780) | 0.729 (0.703 to 0.752) | 0.376 (0.357 to 0.396) | 3.3 (2.9 to 3.8) | +3.3 (+2.9 to +3.8) |
| GBM + Google | 0.846 (0.834 to 0.857) | 0.755 (0.731 to 0.777) | 0.357 (0.337 to 0.378) | 1.4 (1.0 to 1.8) | -1.4 (-1.8 to -0.9) |
| GBM, same formula without Google | 0.846 (0.834 to 0.857) | 0.755 (0.732 to 0.777) | 0.357 (0.336 to 0.378) | 1.4 (1.0 to 1.8) | -1.3 (-1.7 to -0.9) |
| GBM, tables only | 0.845 (0.832 to 0.856) | 0.752 (0.729 to 0.774) | 0.357 (0.338 to 0.377) | 0.4 (0.3 to 0.9) | +0.2 (-0.2 to +0.7) |
| GBM told the facts by hand | 0.848 (0.836 to 0.859) | 0.759 (0.735 to 0.780) | 0.353 (0.334 to 0.373) | 0.4 (0.3 to 0.9) | +0.1 (-0.3 to +0.5) |
| Google, tables only | 0.792 (0.777 to 0.805) | 0.737 (0.713 to 0.761) | 0.365 (0.346 to 0.386) | 1.2 (0.8 to 1.7) | +1.0 (+0.6 to +1.5) |
| Average of GBM and Google | 0.821 (0.807 to 0.834) | 0.746 (0.722 to 0.769) | 0.360 (0.342 to 0.380) | 1.7 (1.3 to 2.2) | +1.7 (+1.3 to +2.2) |
| The product's past return rate | 0.777 (0.760 to 0.792) | 0.732 (0.708 to 0.754) | 0.366 (0.346 to 0.386) | 0.2 (0.2 to 0.8) | +0.1 (-0.4 to +0.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.811 (0.789 to 0.833) | 0.317 (0.297 to 0.338) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.015 to -0.007) | -0.002 (-0.007 to +0.002) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.071 (+0.059 to +0.083) | +0.024 (+0.013 to +0.036) | -0.020 (-0.027 to -0.013) |
| Regression minus GBM + Google | -0.011 (-0.015 to -0.006) | -0.002 (-0.007 to +0.003) | -0.001 (-0.003 to +0.002) |
| GBM minus Google | +0.081 (+0.070 to +0.094) | +0.026 (+0.016 to +0.038) | -0.021 (-0.028 to -0.014) |
| GBM minus GBM + Google | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.001) | -0.002 (-0.004 to -0.000) |
| Google minus GBM + Google | -0.081 (-0.093 to -0.070) | -0.026 (-0.037 to -0.016) | +0.019 (+0.012 to +0.027) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (14.7% to 17.0%) | 28.5% (27.1% to 30.0%) | 46.8% (45.1% to 48.5%) |
| GBM | 16.4% (15.2% to 17.7%) | 29.1% (27.5% to 30.5%) | 47.8% (46.1% to 49.5%) |
| Google | 13.8% (12.6% to 15.1%) | 26.3% (24.6% to 27.8%) | 44.0% (42.1% to 45.7%) |
| GBM + Google | 16.2% (15.1% to 17.6%) | 29.0% (27.5% to 30.5%) | 48.1% (46.3% to 49.7%) |
| GBM, same formula without Google | 16.4% (15.2% to 17.7%) | 29.1% (27.5% to 30.5%) | 47.8% (46.1% to 49.5%) |
| GBM, tables only | 16.1% (14.8% to 17.2%) | 28.4% (26.9% to 29.9%) | 47.3% (45.6% to 49.0%) |
| GBM told the facts by hand | 17.1% (15.7% to 18.2%) | 29.0% (27.6% to 30.8%) | 48.0% (46.4% to 49.8%) |
| Google, tables only | 15.1% (13.8% to 16.3%) | 26.4% (25.0% to 28.1%) | 44.6% (42.9% to 46.5%) |
| Average of GBM and Google | 15.7% (14.3% to 16.8%) | 27.4% (25.9% to 29.1%) | 46.5% (44.9% to 48.3%) |
| The product's past return rate | 13.6% (12.3% to 15.0%) | 24.4% (22.8% to 26.2%) | 43.1% (41.3% to 45.0%) |
| True odds (the ceiling) | 25.5% (24.7% to 26.3%) | 39.8% (38.6% to 40.9%) | 57.4% (56.2% to 58.5%) |

## Twin orders: 574, of 574 customers

27.0% (23.7% to 30.3%) came back. Saying that of every order would give a log loss of 0.583 (0.550 to 0.616).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.543 (0.490 to 0.590) | 0.612 (0.566 to 0.658) | 0.611 (0.551 to 0.671) | 8.4 (7.5 to 9.3) | -8.4 (-9.3 to -7.5) |
| GBM | 0.669 (0.624 to 0.709) | 0.647 (0.598 to 0.695) | 0.581 (0.524 to 0.638) | 7.0 (6.0 to 7.9) | -7.0 (-7.9 to -6.0) |
| Google | 0.619 (0.574 to 0.664) | 0.650 (0.598 to 0.701) | 0.639 (0.588 to 0.688) | 9.6 (8.2 to 11.5) | +9.1 (+7.2 to +10.9) |
| GBM + Google | 0.687 (0.645 to 0.727) | 0.652 (0.604 to 0.700) | 0.587 (0.529 to 0.646) | 8.7 (7.8 to 9.6) | -8.7 (-9.6 to -7.8) |
| GBM, same formula without Google | 0.669 (0.624 to 0.709) | 0.647 (0.598 to 0.695) | 0.593 (0.533 to 0.654) | 9.1 (8.1 to 10.0) | -9.1 (-10.0 to -8.1) |
| GBM, tables only | 0.546 (0.493 to 0.594) | 0.607 (0.562 to 0.653) | 0.615 (0.554 to 0.676) | 9.0 (8.1 to 9.8) | -9.0 (-9.8 to -8.1) |
| GBM told the facts by hand | 0.795 (0.763 to 0.822) | 0.693 (0.644 to 0.742) | 0.538 (0.492 to 0.585) | 1.9 (1.2 to 2.9) | -1.7 (-2.7 to -0.7) |
| Google, tables only | 0.543 (0.486 to 0.592) | 0.616 (0.566 to 0.664) | 0.608 (0.550 to 0.669) | 6.9 (6.0 to 8.0) | -6.5 (-7.5 to -5.4) |
| Average of GBM and Google | 0.680 (0.637 to 0.721) | 0.664 (0.614 to 0.714) | 0.556 (0.514 to 0.600) | 3.1 (2.3 to 4.5) | +1.1 (-0.2 to +2.3) |
| The product's past return rate | 0.496 (0.440 to 0.544) | 0.586 (0.542 to 0.632) | 0.623 (0.562 to 0.683) | 8.9 (8.0 to 9.9) | -8.9 (-9.9 to -8.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.784 (0.739 to 0.827) | 0.477 (0.432 to 0.525) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.126 (-0.153 to -0.102) | -0.035 (-0.055 to -0.015) | +0.030 (+0.018 to +0.041) |
| Regression minus Google | -0.077 (-0.138 to -0.019) | -0.038 (-0.088 to +0.017) | -0.028 (-0.091 to +0.035) |
| Regression minus GBM + Google | -0.145 (-0.174 to -0.120) | -0.040 (-0.062 to -0.018) | +0.024 (+0.012 to +0.035) |
| GBM minus Google | +0.050 (-0.001 to +0.099) | -0.003 (-0.050 to +0.046) | -0.058 (-0.115 to -0.001) |
| GBM minus GBM + Google | -0.019 (-0.025 to -0.012) | -0.005 (-0.010 to -0.000) | -0.006 (-0.011 to -0.002) |
| Google minus GBM + Google | -0.068 (-0.117 to -0.020) | -0.002 (-0.048 to +0.041) | +0.051 (-0.006 to +0.110) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.7% (8.5% to 10.9%) | 19.5% (17.1% to 21.0%) | 31.5% (29.3% to 34.0%) |
| GBM | 10.5% (9.5% to 11.8%) | 20.9% (18.7% to 22.8%) | 36.1% (33.7% to 38.7%) |
| Google | 7.6% (6.2% to 8.9%) | 16.5% (14.5% to 18.4%) | 29.7% (27.3% to 32.2%) |
| GBM + Google | 10.8% (9.7% to 12.1%) | 20.6% (18.9% to 22.5%) | 36.5% (34.0% to 38.7%) |
| GBM, same formula without Google | 10.5% (9.5% to 11.8%) | 20.9% (18.7% to 22.8%) | 36.1% (33.7% to 38.7%) |
| GBM, tables only | 9.2% (8.2% to 10.9%) | 19.1% (16.7% to 20.8%) | 32.1% (29.7% to 34.5%) |
| GBM told the facts by hand | 11.5% (10.3% to 12.7%) | 22.9% (21.3% to 24.6%) | 39.1% (37.2% to 41.3%) |
| Google, tables only | 8.4% (7.0% to 10.2%) | 17.7% (15.7% to 19.7%) | 33.2% (30.8% to 35.6%) |
| Average of GBM and Google | 11.8% (10.2% to 12.7%) | 19.4% (17.5% to 21.2%) | 33.2% (30.8% to 35.6%) |
| The product's past return rate | 9.1% (8.3% to 10.0%) | 16.9% (15.2% to 18.0%) | 30.8% (28.5% to 32.4%) |
| True odds (the ceiling) | 14.5% (13.8% to 15.2%) | 26.7% (25.5% to 27.8%) | 46.2% (44.5% to 47.8%) |

## Twins: 287 pairs, 234 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 234 | All pairs, 287 | The other customer told something that is no problem with this product, 147 | The other customer told only of something that is over, and said so, 43 | The other customer told only of somebody else's problem, 44 | The other customer told nothing on the subject, 53 |
|---|---|---|---|---|---|---|
| Regression | 54.3% (47.9% to 60.7%) | 52.6% (46.8% to 58.5%) | 55.8% (47.6% to 63.6%) | 60.5% (45.6% to 74.4%) | 43.2% (29.5% to 59.1%) | 45.3% (32.1% to 58.6%) |
| GBM | 77.8% (72.0% to 82.9%) | 73.9% (68.5% to 79.1%) | 76.2% (68.7% to 82.3%) | 81.4% (67.4% to 93.0%) | 79.5% (65.5% to 90.9%) | 56.6% (43.3% to 69.8%) |
| Google | 84.2% (79.0% to 88.5%) | 84.0% (79.3% to 88.1%) | 81.6% (74.6% to 87.8%) | 95.3% (84.5% to 100.0%) | 81.8% (68.0% to 93.2%) | 83.0% (70.8% to 92.5%) |
| GBM + Google | 84.2% (79.0% to 88.9%) | 81.2% (76.3% to 85.7%) | 81.6% (74.6% to 87.8%) | 86.1% (72.7% to 95.3%) | 90.9% (78.8% to 97.7%) | 67.9% (54.5% to 79.2%) |
| GBM, same formula without Google | 77.8% (72.0% to 82.9%) | 73.9% (68.5% to 79.1%) | 76.2% (68.7% to 82.3%) | 81.4% (67.4% to 93.0%) | 79.5% (65.5% to 90.9%) | 56.6% (43.3% to 69.8%) |
| GBM, tables only | 55.1% (48.7% to 61.5%) | 52.3% (46.5% to 58.2%) | 54.4% (46.4% to 62.6%) | 60.5% (44.2% to 74.4%) | 52.3% (37.9% to 68.2%) | 39.6% (26.4% to 53.1%) |
| GBM told the facts by hand | 94.4% (90.7% to 97.0%) | 93.4% (89.9% to 96.2%) | 98.6% (95.2% to 100.0%) | 76.7% (62.3% to 88.4%) | 97.7% (88.2% to 100.0%) | 88.7% (77.4% to 96.2%) |
| Google, tables only | 58.6% (52.1% to 65.0%) | 54.7% (48.9% to 60.6%) | 54.4% (45.6% to 62.6%) | 72.1% (57.3% to 86.1%) | 59.1% (43.2% to 72.7%) | 37.7% (24.5% to 51.2%) |
| Average of GBM and Google | 85.9% (80.9% to 90.2%) | 84.7% (80.0% to 88.8%) | 83.7% (76.9% to 89.1%) | 93.0% (81.4% to 100.0%) | 86.4% (73.3% to 95.5%) | 79.2% (66.5% to 88.7%) |
| The product's past return rate | 50.0% (43.6% to 56.4%) | 50.0% (44.2% to 55.8%) | 50.0% (42.0% to 58.0%) | 50.0% (35.7% to 64.3%) | 50.0% (35.8% to 64.2%) | 50.0% (37.0% to 63.0%) |
| True odds (the ceiling) | 97.0% (94.0% to 99.2%) | 97.2% (94.6% to 99.0%) | 97.3% (93.2% to 99.3%) | 100.0% (91.8% to 100.0%) | 93.2% (81.8% to 100.0%) | 98.1% (90.1% to 100.0%) |
| Google, no photos | 82.5% (77.1% to 87.2%) | 80.5% (75.5% to 85.4%) | 78.2% (70.9% to 85.0%) | 95.3% (84.5% to 100.0%) | 84.1% (70.6% to 93.2%) | 71.7% (58.4% to 83.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.4% (44.1% to 56.8%) | 50.5% (44.8% to 56.3%) |
| More returns refused | 49.8% (43.4% to 56.1%) | 49.8% (44.1% to 55.6%) |
| More text by the customer, clearly above 50% | 56.8% (50.4% to 63.7%) | 55.2% (49.4% to 61.0%) |
| More conversations | 53.6% (47.2% to 59.9%) | 51.9% (46.2% to 57.6%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 68 | 0.71 (0.51 to 0.83) | 0.74 (0.56 to 0.85) | 0.39 (0.13 to 0.58) | 0.75 (0.57 to 0.85) |
| Runs into something told in words only | 57 | 0.72 (0.52 to 0.85) | 0.75 (0.57 to 0.86) | 0.30 (0.02 to 0.54) | 0.75 (0.57 to 0.86) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 10 | 0.56 | 0.68 | 0.77 | 0.65 |
| Runs into something never told | 87 | 0.69 (0.55 to 0.80) | 0.69 (0.56 to 0.80) | 0.66 (0.50 to 0.78) | 0.69 (0.56 to 0.80) |
| Runs into nothing | 3,277 | 0.84 (0.83 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.86) |
| False lead: told, but said to be over, or no problem here | 293 | 0.89 (0.85 to 0.92) | 0.88 (0.84 to 0.91) | 0.76 (0.70 to 0.81) | 0.88 (0.84 to 0.91) |
| Last contact by email | 1,231 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.77 (0.74 to 0.79) | 0.84 (0.82 to 0.86) |
| Last contact by chat | 854 | 0.81 (0.78 to 0.84) | 0.82 (0.79 to 0.85) | 0.74 (0.71 to 0.78) | 0.82 (0.79 to 0.85) |
| Last contact by phone | 1,347 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.74 to 0.80) | 0.86 (0.84 to 0.88) |
| 1 conversation | 583 | 0.78 (0.73 to 0.81) | 0.79 (0.75 to 0.83) | 0.75 (0.70 to 0.78) | 0.80 (0.75 to 0.83) |
| 2 or 3 conversations | 936 | 0.83 (0.81 to 0.86) | 0.84 (0.81 to 0.86) | 0.78 (0.74 to 0.80) | 0.84 (0.81 to 0.86) |
| 4 to 7 conversations | 965 | 0.83 (0.80 to 0.85) | 0.85 (0.82 to 0.86) | 0.75 (0.72 to 0.78) | 0.84 (0.82 to 0.86) |
| 8 or more conversations | 948 | 0.88 (0.86 to 0.89) | 0.88 (0.87 to 0.90) | 0.79 (0.76 to 0.82) | 0.88 (0.87 to 0.90) |
| Was denied a return before | 661 | 0.85 (0.81 to 0.87) | 0.85 (0.82 to 0.87) | 0.75 (0.71 to 0.79) | 0.85 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 9 | 0.83 | 0.87 | 0.72 | 0.92 |
| Never denied a return | 2,771 | 0.83 (0.82 to 0.84) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| Had an approved return that was never sent | 715 | 0.83 (0.80 to 0.86) | 0.85 (0.82 to 0.88) | 0.77 (0.73 to 0.80) | 0.85 (0.82 to 0.88) |
| Told the shop a fact about a return approved but never sent (few) | 6 | 0.37 | 0.43 | 0.60 | 0.43 |
| No approved return left unsent | 2,717 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.75 to 0.78) | 0.84 (0.83 to 0.86) |
| Customer for less than a year | 422 | 0.75 (0.70 to 0.79) | 0.76 (0.71 to 0.80) | 0.68 (0.61 to 0.74) | 0.76 (0.71 to 0.80) |
| Customer for a year or more | 3,010 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.77 (0.76 to 0.79) | 0.86 (0.84 to 0.87) |
| On sale for less than 3 months | 202 | 0.75 (0.67 to 0.81) | 0.78 (0.70 to 0.83) | 0.64 (0.55 to 0.73) | 0.77 (0.70 to 0.83) |
| On sale for 3 months or more | 3,230 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.86) |
| No photo in any conversation | 2,126 | 0.82 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| At least one photo | 1,306 | 0.85 (0.83 to 0.87) | 0.86 (0.85 to 0.88) | 0.77 (0.75 to 0.80) | 0.86 (0.84 to 0.88) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 267 | 76.8% (71.4% to 81.6%) | 215 | 87.9% (82.9% to 92.1%) | 82.3% (76.7% to 87.0%) |
| told by photo only | 65 | 36.9% (26.2% to 49.2%) | 64 | 71.9% (59.9% to 81.4%) | 45.3% (32.8% to 57.8%) |
| told in words and by photo (few) | 18 | 72.2% (48.6% to 90.0%) | 8 | 75.0% | 75.0% |
| never told | 84 | 2.4% (0.0% to 8.3%) | 0 | - | - |
| told less than 3 months ago (few) | 26 | 73.1% (53.6% to 89.3%) | 9 | 100.0% | 66.7% |
| told 3 to 12 months ago | 80 | 73.8% (62.5% to 83.8%) | 64 | 89.1% (79.1% to 96.9%) | 67.2% (54.7% to 78.1%) |
| told 1 to 2 years ago | 81 | 66.7% (55.9% to 76.5%) | 68 | 82.3% (71.6% to 91.2%) | 85.3% (75.0% to 94.1%) |
| told more than 2 years ago | 163 | 67.5% (59.9% to 74.9%) | 146 | 81.5% (74.0% to 87.7%) | 71.9% (64.1% to 78.8%) |
| told by email | 139 | 64.0% (55.8% to 71.9%) | 118 | 81.4% (73.4% to 88.1%) | 70.3% (61.6% to 78.0%) |
| told by chat | 101 | 69.3% (59.6% to 78.0%) | 79 | 81.0% (71.0% to 88.6%) | 68.3% (57.0% to 78.5%) |
| told by phone | 110 | 75.4% (66.4% to 83.6%) | 90 | 90.0% (82.1% to 95.6%) | 83.3% (74.3% to 90.0%) |
| told no fact while being denied a return | 336 | 69.0% (63.9% to 73.8%) | 273 | 85.0% (80.3% to 89.4%) | 73.3% (67.7% to 78.4%) |
| told a fact while being denied a return (few) | 14 | 71.4% (45.4% to 92.9%) | 14 | 64.3% (35.7% to 85.7%) | 85.7% (60.1% to 100.0%) |
| told no fact about a return approved but never sent | 344 | 68.9% (63.8% to 73.6%) | 285 | 83.9% (79.1% to 88.1%) | 73.7% (68.3% to 78.6%) |
| told a fact about a return approved but never sent (few) | 6 | 83.3% | 2 | 100.0% | 100.0% |
| 1 conversation | 57 | 71.9% (59.2% to 82.5%) | 48 | 87.5% (75.3% to 95.8%) | 77.1% (63.5% to 87.5%) |
| 2 or 3 conversations | 115 | 73.0% (64.3% to 80.9%) | 103 | 81.5% (73.0% to 89.3%) | 71.8% (62.5% to 80.6%) |
| 4 to 7 conversations | 108 | 65.7% (56.4% to 74.1%) | 89 | 84.3% (75.3% to 91.0%) | 82.0% (72.8% to 88.8%) |
| 8 or more conversations | 70 | 65.7% (53.6% to 76.1%) | 47 | 85.1% (72.3% to 93.6%) | 59.6% (44.7% to 74.5%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 28 | 53.6% (35.7% to 75.0%) | 20 | 75.0% (53.1% to 90.0%) | 70.0% (48.1% to 90.0%) | 20 | 0.0% (0.0% to 16.8%) |
| petite (few) | 24 | 50.0% (29.2% to 70.4%) | 18 | 77.8% (54.8% to 94.4%) | 66.7% (43.8% to 88.9%) | 30 | 6.7% (0.0% to 21.3%) |
| orders_to_compare (few) | 23 | 4.3% (0.0% to 21.0%) | 13 | 76.9% (49.7% to 100.0%) | 76.9% (49.7% to 100.0%) | 59 | 1.7% (0.0% to 9.0%) |
| iphone_home (few) | 22 | 81.8% (61.5% to 95.5%) | 20 | 95.0% (76.4% to 100.0%) | 95.0% (76.4% to 100.0%) | 30 | 0.0% (0.0% to 11.3%) |
| hates_assembly (few) | 19 | 47.4% (26.3% to 68.4%) | 18 | 72.2% (49.1% to 89.0%) | 61.1% (38.6% to 83.3%) | 3 | 0.0% |
| wide_feet (few) | 16 | 100.0% (80.6% to 100.0%) | 12 | 83.3% (55.2% to 100.0%) | 75.0% (46.8% to 100.0%) | 15 | 6.7% (0.0% to 30.0%) |
| no_apps (few) | 15 | 93.3% (70.2% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 93.3% (70.2% to 100.0%) | 7 | 0.0% |
| android_home (few) | 14 | 85.7% (60.1% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 100.0% (77.2% to 100.0%) | 24 | 0.0% (0.0% to 13.8%) |
| wool_itch (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 88.9% | 66.7% | 23 | 0.0% (0.0% to 14.3%) |
| vegan (few) | 12 | 100.0% (75.8% to 100.0%) | 8 | 100.0% | 100.0% | 18 | 16.7% (0.0% to 39.2%) |
| hates_synthetics (few) | 11 | 63.6% (30.0% to 90.9%) | 8 | 87.5% | 87.5% | 47 | 4.3% (0.0% to 14.3%) |
| helps_parent (few) | 11 | 9.1% (0.0% to 37.7%) | 9 | 55.6% | 44.4% | 19 | 0.0% (0.0% to 18.4%) |
| low_sugar (few) | 10 | 80.0% (49.0% to 100.0%) | 7 | 100.0% | 57.1% | 9 | 0.0% |
| sleeps_hot (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 88.9% | 3 | 33.3% |
| tiny_counter (few) | 10 | 80.0% (49.0% to 100.0%) | 10 | 70.0% (39.7% to 100.0%) | 50.0% (20.0% to 80.0%) | 14 | 0.0% (0.0% to 21.5%) |
| induction_hob (few) | 9 | 100.0% | 8 | 100.0% | 75.0% | 8 | 0.0% |
| no_drilling (few) | 9 | 100.0% | 8 | 87.5% | 75.0% | 10 | 0.0% (0.0% to 27.8%) |
| between_sizes (few) | 8 | 75.0% | 6 | 83.3% | 66.7% | 34 | 14.7% (3.0% to 30.1%) |
| small_hands (few) | 8 | 62.5% | 8 | 75.0% | 62.5% | 3 | 0.0% |
| nickel_allergy (few) | 7 | 100.0% | 6 | 83.3% | 50.0% | 6 | 0.0% |
| no_plastic_food (few) | 7 | 100.0% | 7 | 100.0% | 85.7% | 4 | 0.0% |
| partner_vetoes (few) | 7 | 57.1% | 4 | 100.0% | 50.0% | 21 | 0.0% (0.0% to 16.8%) |
| one_event (few) | 6 | 0.0% | 6 | 83.3% | 50.0% | 12 | 0.0% (0.0% to 25.9%) |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 6 | 0.0% |
| gluten_free (few) | 5 | 100.0% | 4 | 100.0% | 75.0% | 7 | 0.0% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 9 | 0.0% |
| no_outdoor_space (few) | 5 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 7 | 0.0% |
| fragrance_sensitive (few) | 4 | 100.0% | 3 | 100.0% | 66.7% | 10 | 0.0% |
| heavy_chewer (few) | 4 | 75.0% | 4 | 100.0% | 25.0% | 6 | 16.7% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 8 | 12.5% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 6 | 0.0% |
| old_wiring (few) | 3 | 0.0% | 3 | 66.7% | 33.3% | 4 | 0.0% |
| picky_cat (few) | 3 | 66.7% | 3 | 66.7% | 100.0% | 7 | 14.3% |
| narrow_feet (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 12 | 0.0% (0.0% to 24.2%) |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 25.0% |
| weak_wifi (few) | 2 | 100.0% | 2 | 50.0% | 100.0% | 2 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| no_caffeine (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 4 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 7 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 3,277 | 63 | 0.959 (0.932 to 0.979) | 63.5% (50.8% to 75.0%) | 0.9% (0.6% to 1.3%) |
| twins | 574 | 287 | 0.921 (0.897 to 0.942) | 70.4% (64.9% to 76.0%) | 2.8% (1.1% to 5.4%) |

### What the photos add

Everyday orders with a photo in view, 1,306: ranking score 0.773 (0.745 to 0.797) with photos, 0.784 (0.758 to 0.807) without, difference -0.011 (-0.020 to -0.004).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 215 | 87.9% (82.9% to 92.1%) | 87.9% (82.9% to 92.1%) | +0.0 (-1.8 to +1.8) |
| told by photo only | 64 | 71.9% (59.9% to 82.8%) | 56.2% (43.8% to 68.8%) | +15.6 (+5.7 to +25.1) |
| told in words and by photo (few) | 8 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 87 | 53 | -0.10 (-0.27 to +0.09) | -0.03 (-0.16 to +0.10) | -0.08 (-0.21 to +0.05) |
| twins, over or somebody else's, against all others | 87 | 200 | -0.20 (-0.36 to -0.05) | -0.06 (-0.17 to +0.07) | -0.10 (-0.21 to +0.01) |
| twins, over | 43 | 53 | -0.19 (-0.38 to +0.00) | -0.01 (-0.16 to +0.14) | -0.10 (-0.24 to +0.04) |
| twins, somebody else's | 44 | 53 | -0.01 (-0.22 to +0.22) | -0.04 (-0.21 to +0.13) | -0.05 (-0.22 to +0.13) |
| twins, no problem with this product | 147 | 53 | +0.12 (-0.04 to +0.31) | +0.02 (-0.11 to +0.15) | +0.02 (-0.11 to +0.15) |
| everyday, any | 272 | 2858 | +0.10 (+0.01 to +0.19) | +0.04 (-0.03 to +0.10) | +0.03 (-0.04 to +0.10) |
| everyday, over | 9 | 2858 | -0.11 (-0.53 to +0.39) | +0.21 (-0.11 to +0.54) | +0.09 (-0.18 to +0.42) |
| everyday, no problem with this product | 265 | 2858 | +0.11 (+0.01 to +0.20) | +0.04 (-0.03 to +0.11) | +0.03 (-0.04 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 4,008 | 0 | 0 | 27,766,092 | 5,273 | 41,484 | 0.64 |
| test | tables | 4,010 | 0 | 0 | 16,710,036 | 3,280 | 24,889 | 0.48 |
| test | no_photos | 1,537 | 0 | 0 | 13,870,641 | 7,765 | 39,844 | 0.58 |
| past | messy | 2,041 | 0 | 0 | 8,704,204 | 3,178 | 27,240 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K8Y2Z2NM58A | Streaming Stick 4K+, Voice Remote | 9% | 17% | 50% | 17% | 38% | no |
| Twins: told by photo only | KHVEFHVE8H8 | Women's Faux Leather Biker Jacket | 22% | 19% | 31% | 17% | 54% | no |
| Twins: told something that is no problem with this product | KZ75P7SPM5T | Women's Narrow-Width Lace-Up Oxfords | 31% | 27% | 22% | 24% | 10% | no |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 15% | 26% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 16% | 7% | no |
| Everyday: runs into something told in words | KPP2RFW93J5 | Expedition Down Parka, 800 Fill | 21% | 27% | 43% | 25% | 46% | no |
| Everyday: runs into something a photo showed | KCP9WZ9Y36A | Women's Single-Breasted Blazer | 28% | 29% | 36% | 25% | 40% | yes |
| Everyday: runs into something never told | KY8STPGFBB4 | Women's V-Neck Pullover Sweater | 27% | 25% | 30% | 21% | 44% | yes |
| Everyday: a false lead | KMAWCEY6XFT | Compact Soundbar, HDMI ARC | 11% | 10% | 12% | 9% | 7% | no |
| Everyday: runs into nothing and came back | KQQKG89HY5S | Remote Control Off-Road Truck, Rechargeable | 16% | 17% | 20% | 16% | 41% | yes |
| Everyday: runs into nothing and was kept | KMB8S4JN9WS | Lick Mat and Slow Feeder Set | 12% | 12% | 11% | 10% | 3% | no |
| All test orders: the customer told a fact while being denied a return | KDF22MQZGE9 | Women's Crewneck T-Shirt, 2-Pack | 18% | 25% | 18% | 22% | 32% | no |
