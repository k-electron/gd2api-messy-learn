# Report: live-test

> **PROVISIONAL: 3,905 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 1,987 of 9,410 past orders.**

Made 2026-12-29 18:09 UTC from 3,905 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.092 to -0.070), n = 3,339 of 2,097 customers<br>What M1 can show is limited: 64 of these orders (1.9% (1.5% to 2.5%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.009 to 0.020) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.079 (-0.091 to -0.068), n = 3,339 of 2,097 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 3,339 of 2,097 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.006 to +0.005). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.026 (-0.034 to -0.018), n = 3,339 of 2,097 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 84.4% (79.2% to 88.7%), n = 231<br>Google minus GBM, hard twins: right twins +6.9 (+0.7 to +13.1) points, n = 231<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 57.6%).<br>Hard pairs whose other customer told of something harmless here, 144: Google 81.9% (74.9% to 88.2%), GBM 75.7% (68.1% to 82.6%).<br>Hard pairs whose other customer told of something over, and said so, 43: Google 95.3% (84.5% to 100.0%), GBM 81.4% (67.4% to 93.0%).<br>Of these, an agent answered that it does not stand in the way (few), 25: Google 92.0% (75.0% to 100.0%), GBM 72.0% (52.4% to 88.0%).<br>Of these, an agent did not answer that it does not stand in the way (few), 18: Google 100.0% (82.4% to 100.0%), GBM 94.4% (74.2% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 44: Google 81.8% (68.0% to 93.2%), GBM 79.5% (65.5% to 90.9%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (2.8 to 3.8) points, n = 3,339 of 2,097 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+2.8 to +3.8) points, n = 3,339 of 2,097 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 72.5% (57.2% to 85.0%), n = 40<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 62.5% (47.0% to 77.5%), n = 40<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +10.0 (-1.6 to +22.5) points, n = 40<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 40 pairs: 72.5% (57.2% to 85.0%) with photos, 62.5% (47.0% to 77.5%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 23 pairs (few) remain without the 17 in which a customer's words describe another view than the picture: 69.6% (49.1% to 87.0%) with photos, 60.9% (40.8% to 78.3%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 45 hard pairs told by photo only: 75.6% (61.3% to 88.9%) with photos, 66.7% (52.1% to 80.0%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.6% (41.2% to 69.1%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.102 (-0.279 to 0.068), n = 52 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.001 to +0.004), n = 3,339 of 2,097 customers<br>The gain is too small to matter. |

## Everyday orders: 3,339, of 2,097 customers

Orders of one customer are alike, so they tell as much as 2,662 independent orders would about the true odds, and as 3,257 about what came back.

14.3% (13.1% to 15.6%) came back. Saying that of every order would give a log loss of 0.411 (0.389 to 0.433).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.835 (0.822 to 0.847) | 0.753 (0.730 to 0.776) | 0.358 (0.337 to 0.379) | 0.4 (0.3 to 0.9) | +0.3 (-0.1 to +0.7) |
| GBM | 0.846 (0.833 to 0.857) | 0.755 (0.731 to 0.777) | 0.357 (0.336 to 0.378) | 0.5 (0.3 to 0.9) | +0.1 (-0.3 to +0.6) |
| Google | 0.765 (0.747 to 0.781) | 0.729 (0.704 to 0.752) | 0.378 (0.358 to 0.398) | 3.3 (2.8 to 3.8) | +3.3 (+2.8 to +3.8) |
| GBM + Google | 0.845 (0.832 to 0.856) | 0.754 (0.731 to 0.777) | 0.359 (0.337 to 0.380) | 1.2 (0.8 to 1.6) | -1.1 (-1.5 to -0.7) |
| GBM, same formula without Google | 0.846 (0.833 to 0.857) | 0.755 (0.731 to 0.777) | 0.358 (0.337 to 0.380) | 1.2 (0.8 to 1.6) | -1.1 (-1.5 to -0.7) |
| GBM, tables only | 0.844 (0.831 to 0.856) | 0.752 (0.729 to 0.775) | 0.359 (0.338 to 0.379) | 0.4 (0.3 to 0.9) | +0.3 (-0.2 to +0.7) |
| GBM told the facts by hand | 0.848 (0.835 to 0.860) | 0.758 (0.734 to 0.780) | 0.355 (0.334 to 0.375) | 0.4 (0.3 to 0.9) | +0.1 (-0.3 to +0.5) |
| Google, tables only | 0.791 (0.776 to 0.806) | 0.738 (0.713 to 0.761) | 0.367 (0.346 to 0.388) | 1.2 (0.8 to 1.7) | +1.1 (+0.6 to +1.5) |
| Average of GBM and Google | 0.821 (0.806 to 0.834) | 0.746 (0.721 to 0.768) | 0.362 (0.343 to 0.382) | 1.7 (1.3 to 2.2) | +1.7 (+1.3 to +2.2) |
| The product's past return rate | 0.777 (0.761 to 0.792) | 0.732 (0.707 to 0.755) | 0.368 (0.347 to 0.389) | 0.3 (0.2 to 0.9) | +0.2 (-0.3 to +0.7) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.811 (0.788 to 0.833) | 0.319 (0.298 to 0.340) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.015 to -0.007) | -0.001 (-0.006 to +0.003) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.070 (+0.058 to +0.082) | +0.025 (+0.012 to +0.036) | -0.020 (-0.027 to -0.013) |
| Regression minus GBM + Google | -0.010 (-0.014 to -0.006) | -0.001 (-0.005 to +0.004) | -0.001 (-0.004 to +0.002) |
| GBM minus Google | +0.081 (+0.070 to +0.092) | +0.026 (+0.014 to +0.037) | -0.021 (-0.028 to -0.014) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.002) | -0.002 (-0.003 to -0.000) |
| Google minus GBM + Google | -0.080 (-0.092 to -0.069) | -0.025 (-0.037 to -0.014) | +0.019 (+0.012 to +0.027) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (14.6% to 17.0%) | 28.5% (27.0% to 30.1%) | 46.7% (44.9% to 48.4%) |
| GBM | 16.4% (15.2% to 17.6%) | 29.1% (27.5% to 30.6%) | 47.7% (46.0% to 49.4%) |
| Google | 13.5% (12.5% to 14.9%) | 26.2% (24.5% to 27.8%) | 44.1% (42.3% to 45.9%) |
| GBM + Google | 16.3% (15.1% to 17.6%) | 29.2% (27.6% to 30.7%) | 47.8% (46.1% to 49.4%) |
| GBM, same formula without Google | 16.4% (15.2% to 17.6%) | 29.1% (27.5% to 30.6%) | 47.7% (46.0% to 49.4%) |
| GBM, tables only | 16.1% (14.7% to 17.2%) | 28.4% (27.0% to 30.0%) | 47.1% (45.4% to 48.8%) |
| GBM told the facts by hand | 17.1% (15.8% to 18.3%) | 29.1% (27.6% to 30.9%) | 47.8% (46.2% to 49.5%) |
| Google, tables only | 15.1% (13.7% to 16.2%) | 26.5% (25.1% to 28.2%) | 44.6% (42.9% to 46.5%) |
| Average of GBM and Google | 15.6% (14.2% to 16.8%) | 27.4% (25.9% to 29.0%) | 46.5% (44.8% to 48.3%) |
| The product's past return rate | 13.7% (12.4% to 15.2%) | 24.6% (22.9% to 26.4%) | 43.1% (41.3% to 45.1%) |
| True odds (the ceiling) | 25.4% (24.6% to 26.2%) | 39.7% (38.4% to 40.8%) | 57.2% (56.0% to 58.4%) |

## Twin orders: 566, of 566 customers

26.9% (23.5% to 30.2%) came back. Saying that of every order would give a log loss of 0.582 (0.548 to 0.616).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.544 (0.488 to 0.597) | 0.611 (0.560 to 0.658) | 0.609 (0.549 to 0.672) | 8.4 (7.6 to 9.4) | -8.4 (-9.3 to -7.5) |
| GBM | 0.668 (0.625 to 0.710) | 0.645 (0.595 to 0.695) | 0.580 (0.525 to 0.637) | 7.0 (6.2 to 7.9) | -7.0 (-7.9 to -6.2) |
| Google | 0.619 (0.572 to 0.665) | 0.649 (0.598 to 0.700) | 0.640 (0.590 to 0.689) | 9.6 (8.2 to 11.5) | +9.1 (+7.2 to +10.9) |
| GBM + Google | 0.681 (0.638 to 0.722) | 0.649 (0.599 to 0.699) | 0.585 (0.528 to 0.644) | 8.5 (7.6 to 9.4) | -8.5 (-9.4 to -7.6) |
| GBM, same formula without Google | 0.668 (0.625 to 0.710) | 0.645 (0.595 to 0.695) | 0.590 (0.532 to 0.650) | 8.8 (7.9 to 9.7) | -8.8 (-9.7 to -7.9) |
| GBM, tables only | 0.548 (0.491 to 0.598) | 0.607 (0.557 to 0.655) | 0.613 (0.552 to 0.677) | 9.0 (8.2 to 9.9) | -9.0 (-9.9 to -8.2) |
| GBM told the facts by hand | 0.794 (0.763 to 0.822) | 0.692 (0.640 to 0.740) | 0.537 (0.494 to 0.585) | 2.0 (1.2 to 3.0) | -1.8 (-2.7 to -0.8) |
| Google, tables only | 0.545 (0.486 to 0.596) | 0.616 (0.566 to 0.666) | 0.606 (0.547 to 0.666) | 6.9 (6.1 to 8.1) | -6.5 (-7.5 to -5.5) |
| Average of GBM and Google | 0.680 (0.637 to 0.721) | 0.664 (0.612 to 0.713) | 0.555 (0.513 to 0.599) | 3.2 (2.3 to 4.5) | +1.1 (-0.2 to +2.2) |
| The product's past return rate | 0.499 (0.443 to 0.553) | 0.587 (0.536 to 0.634) | 0.621 (0.562 to 0.683) | 9.0 (8.1 to 9.9) | -9.0 (-9.9 to -8.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.786 (0.741 to 0.828) | 0.474 (0.430 to 0.522) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.124 (-0.150 to -0.100) | -0.034 (-0.055 to -0.014) | +0.029 (+0.018 to +0.041) |
| Regression minus Google | -0.074 (-0.141 to -0.018) | -0.038 (-0.090 to +0.014) | -0.031 (-0.093 to +0.032) |
| Regression minus GBM + Google | -0.137 (-0.167 to -0.111) | -0.038 (-0.061 to -0.017) | +0.024 (+0.013 to +0.036) |
| GBM minus Google | +0.050 (-0.005 to +0.101) | -0.004 (-0.052 to +0.042) | -0.060 (-0.117 to -0.003) |
| GBM minus GBM + Google | -0.013 (-0.019 to -0.008) | -0.004 (-0.008 to +0.000) | -0.005 (-0.009 to -0.001) |
| Google minus GBM + Google | -0.063 (-0.115 to -0.008) | -0.000 (-0.046 to +0.048) | +0.055 (-0.003 to +0.114) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.7% (8.4% to 10.9%) | 19.6% (16.9% to 21.1%) | 31.6% (29.4% to 34.2%) |
| GBM | 10.6% (9.5% to 11.8%) | 20.9% (18.6% to 22.7%) | 36.0% (33.6% to 38.6%) |
| Google | 7.6% (6.2% to 8.9%) | 16.4% (14.3% to 18.4%) | 29.6% (27.1% to 32.1%) |
| GBM + Google | 10.9% (9.8% to 12.4%) | 20.7% (18.8% to 22.4%) | 36.8% (34.1% to 38.9%) |
| GBM, same formula without Google | 10.6% (9.5% to 11.8%) | 20.9% (18.6% to 22.7%) | 36.0% (33.6% to 38.6%) |
| GBM, tables only | 9.3% (8.2% to 10.8%) | 19.2% (16.7% to 20.9%) | 32.4% (29.8% to 34.8%) |
| GBM told the facts by hand | 11.5% (10.3% to 12.7%) | 22.9% (21.3% to 24.6%) | 39.1% (37.2% to 41.5%) |
| Google, tables only | 8.5% (7.2% to 10.2%) | 18.0% (15.8% to 19.9%) | 33.5% (30.9% to 35.9%) |
| Average of GBM and Google | 11.9% (10.2% to 12.7%) | 19.4% (17.3% to 21.1%) | 33.2% (30.6% to 35.5%) |
| The product's past return rate | 9.1% (8.2% to 10.0%) | 16.9% (15.2% to 18.1%) | 30.9% (28.5% to 32.5%) |
| True odds (the ceiling) | 14.5% (13.8% to 15.3%) | 26.7% (25.5% to 27.9%) | 46.3% (44.7% to 47.9%) |

## Twins: 283 pairs, 231 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 231 | All pairs, 283 | The other customer told something that is no problem with this product, 144 | The other customer told only of something that is over, and said so, 43 | The other customer told only of somebody else's problem, 44 | The other customer told nothing on the subject, 52 |
|---|---|---|---|---|---|---|
| Regression | 54.5% (48.0% to 61.5%) | 52.6% (46.6% to 58.4%) | 56.2% (47.9% to 64.1%) | 60.5% (45.6% to 74.4%) | 43.2% (29.5% to 59.1%) | 44.2% (30.8% to 59.6%) |
| GBM | 77.5% (71.7% to 82.7%) | 73.5% (68.1% to 78.5%) | 75.7% (68.1% to 82.6%) | 81.4% (67.4% to 93.0%) | 79.5% (65.5% to 90.9%) | 55.8% (42.3% to 69.2%) |
| Google | 84.4% (79.2% to 88.7%) | 84.1% (79.4% to 88.0%) | 81.9% (74.9% to 88.2%) | 95.3% (84.5% to 100.0%) | 81.8% (68.0% to 93.2%) | 82.7% (70.3% to 92.3%) |
| GBM + Google | 83.5% (78.2% to 88.3%) | 80.2% (75.2% to 84.8%) | 82.6% (75.6% to 88.9%) | 81.4% (67.4% to 93.0%) | 88.6% (76.0% to 97.7%) | 65.4% (51.8% to 76.9%) |
| GBM, same formula without Google | 77.5% (71.7% to 82.7%) | 73.5% (68.1% to 78.5%) | 75.7% (68.1% to 82.6%) | 81.4% (67.4% to 93.0%) | 79.5% (65.5% to 90.9%) | 55.8% (42.3% to 69.2%) |
| GBM, tables only | 55.4% (49.0% to 61.9%) | 52.3% (46.5% to 58.3%) | 54.9% (46.5% to 62.8%) | 60.5% (44.2% to 74.4%) | 52.3% (37.9% to 68.2%) | 38.5% (25.0% to 53.8%) |
| GBM told the facts by hand | 94.4% (90.6% to 97.0%) | 93.3% (89.8% to 96.1%) | 98.6% (95.1% to 100.0%) | 76.7% (62.3% to 88.4%) | 97.7% (88.2% to 100.0%) | 88.5% (77.0% to 96.2%) |
| Google, tables only | 58.9% (52.4% to 65.4%) | 54.8% (48.8% to 60.8%) | 54.9% (46.7% to 62.8%) | 72.1% (57.3% to 86.1%) | 59.1% (43.2% to 72.7%) | 36.5% (23.1% to 50.1%) |
| Average of GBM and Google | 86.2% (81.1% to 90.5%) | 84.8% (80.2% to 88.7%) | 84.0% (77.2% to 89.6%) | 93.0% (81.4% to 100.0%) | 86.4% (73.3% to 95.5%) | 78.8% (66.0% to 90.4%) |
| The product's past return rate | 50.0% (43.6% to 56.4%) | 50.0% (44.2% to 55.8%) | 50.0% (41.9% to 58.1%) | 50.0% (35.7% to 64.3%) | 50.0% (35.8% to 64.2%) | 50.0% (36.9% to 63.1%) |
| True odds (the ceiling) | 97.0% (93.9% to 98.7%) | 97.2% (94.5% to 98.9%) | 97.2% (93.1% to 99.3%) | 100.0% (91.8% to 100.0%) | 93.2% (81.8% to 100.0%) | 98.1% (89.9% to 100.0%) |
| Google, no photos | 82.7% (77.3% to 87.5%) | 80.6% (75.6% to 84.8%) | 78.5% (71.1% to 85.4%) | 95.3% (84.5% to 100.0%) | 84.1% (70.6% to 93.2%) | 71.2% (57.7% to 82.7%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.4% (44.0% to 56.8%) | 50.5% (44.7% to 56.3%) |
| More returns refused | 49.8% (43.4% to 56.2%) | 49.8% (44.0% to 55.6%) |
| More text by the customer, clearly above 50% | 57.6% (51.1% to 64.1%) | 55.6% (49.8% to 61.5%) |
| More conversations | 53.9% (47.5% to 60.2%) | 52.1% (46.3% to 57.9%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 64 | 0.72 (0.52 to 0.84) | 0.76 (0.57 to 0.86) | 0.35 (0.11 to 0.57) | 0.76 (0.58 to 0.86) |
| Runs into something told in words only | 56 | 0.73 (0.53 to 0.85) | 0.76 (0.56 to 0.87) | 0.30 (0.01 to 0.55) | 0.75 (0.56 to 0.87) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 7 | 0.75 | 0.86 | 0.75 | 0.86 |
| Runs into something never told | 85 | 0.69 (0.53 to 0.81) | 0.70 (0.54 to 0.81) | 0.68 (0.52 to 0.80) | 0.70 (0.54 to 0.81) |
| Runs into nothing | 3,190 | 0.84 (0.83 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.86) |
| False lead: told, but said to be over, or no problem here | 285 | 0.89 (0.85 to 0.91) | 0.88 (0.83 to 0.91) | 0.75 (0.68 to 0.81) | 0.87 (0.83 to 0.91) |
| Last contact by email | 1,197 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.77 (0.74 to 0.80) | 0.84 (0.82 to 0.86) |
| Last contact by chat | 827 | 0.81 (0.77 to 0.84) | 0.82 (0.79 to 0.85) | 0.74 (0.71 to 0.78) | 0.82 (0.79 to 0.85) |
| Last contact by phone | 1,315 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.75 to 0.80) | 0.86 (0.84 to 0.88) |
| 1 conversation | 569 | 0.78 (0.74 to 0.82) | 0.80 (0.76 to 0.83) | 0.75 (0.70 to 0.79) | 0.80 (0.76 to 0.83) |
| 2 or 3 conversations | 917 | 0.83 (0.81 to 0.86) | 0.84 (0.81 to 0.86) | 0.78 (0.74 to 0.81) | 0.84 (0.81 to 0.86) |
| 4 to 7 conversations | 935 | 0.83 (0.80 to 0.85) | 0.85 (0.82 to 0.87) | 0.75 (0.72 to 0.78) | 0.84 (0.82 to 0.86) |
| 8 or more conversations | 918 | 0.87 (0.85 to 0.89) | 0.88 (0.86 to 0.90) | 0.78 (0.75 to 0.81) | 0.88 (0.86 to 0.90) |
| Was denied a return before | 641 | 0.84 (0.81 to 0.87) | 0.85 (0.81 to 0.87) | 0.75 (0.70 to 0.79) | 0.84 (0.81 to 0.87) |
| Told the shop a fact while being denied a return (few) | 9 | 0.83 | 0.87 | 0.72 | 0.82 |
| Never denied a return | 2,698 | 0.83 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.83 to 0.86) |
| Had an approved return that was never sent | 690 | 0.83 (0.80 to 0.86) | 0.85 (0.81 to 0.87) | 0.77 (0.73 to 0.80) | 0.85 (0.81 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 4 | 0.40 | 0.40 | 0.40 | 0.40 |
| No approved return left unsent | 2,649 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.83 to 0.86) |
| Customer for less than a year | 416 | 0.76 (0.70 to 0.80) | 0.76 (0.72 to 0.80) | 0.69 (0.62 to 0.74) | 0.76 (0.71 to 0.80) |
| Customer for a year or more | 2,923 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.76 to 0.79) | 0.85 (0.84 to 0.87) |
| On sale for less than 3 months | 196 | 0.75 (0.66 to 0.81) | 0.78 (0.70 to 0.84) | 0.64 (0.54 to 0.72) | 0.77 (0.69 to 0.83) |
| On sale for 3 months or more | 3,143 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.86) |
| No photo in any conversation | 2,066 | 0.82 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.83 (0.82 to 0.85) |
| At least one photo | 1,273 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.74 to 0.80) | 0.86 (0.84 to 0.88) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 262 | 76.7% (71.2% to 81.4%) | 211 | 88.1% (83.1% to 92.4%) | 82.0% (76.2% to 86.7%) |
| told by photo only | 65 | 36.9% (26.2% to 49.2%) | 64 | 71.9% (59.9% to 81.4%) | 45.3% (32.8% to 57.8%) |
| told in words and by photo (few) | 15 | 66.7% (41.7% to 86.7%) | 8 | 75.0% | 75.0% |
| never told | 82 | 2.4% (0.0% to 8.5%) | 0 | - | - |
| told less than 3 months ago (few) | 23 | 69.6% (47.8% to 87.0%) | 9 | 100.0% | 66.7% |
| told 3 to 12 months ago | 78 | 73.1% (62.3% to 83.3%) | 63 | 90.5% (80.7% to 96.8%) | 66.7% (54.0% to 79.4%) |
| told 1 to 2 years ago | 80 | 66.2% (55.4% to 76.2%) | 67 | 82.1% (71.2% to 91.0%) | 85.1% (74.7% to 94.0%) |
| told more than 2 years ago | 161 | 67.7% (60.1% to 74.5%) | 144 | 81.2% (74.1% to 87.5%) | 71.5% (63.7% to 79.2%) |
| told by email | 137 | 63.5% (55.2% to 71.5%) | 117 | 82.0% (74.1% to 88.9%) | 70.1% (61.3% to 77.8%) |
| told by chat | 98 | 68.4% (58.6% to 77.8%) | 79 | 81.0% (71.0% to 88.6%) | 68.3% (57.0% to 78.5%) |
| told by phone | 107 | 75.7% (66.8% to 83.2%) | 87 | 89.7% (81.5% to 95.4%) | 82.8% (73.5% to 89.7%) |
| told no fact while being denied a return | 328 | 68.6% (63.0% to 73.9%) | 269 | 85.1% (80.4% to 89.6%) | 72.9% (67.2% to 78.1%) |
| told a fact while being denied a return (few) | 14 | 71.4% (45.4% to 92.9%) | 14 | 64.3% (35.7% to 85.7%) | 85.7% (60.1% to 100.0%) |
| told no fact about a return approved but never sent | 338 | 68.6% (63.5% to 73.9%) | 281 | 84.0% (79.2% to 87.9%) | 73.3% (67.6% to 78.3%) |
| told a fact about a return approved but never sent (few) | 4 | 75.0% | 2 | 100.0% | 100.0% |
| 1 conversation | 56 | 71.4% (58.5% to 83.9%) | 48 | 87.5% (75.3% to 95.8%) | 77.1% (63.5% to 87.5%) |
| 2 or 3 conversations | 112 | 73.2% (64.3% to 81.2%) | 100 | 82.0% (73.3% to 89.0%) | 71.0% (61.5% to 80.0%) |
| 4 to 7 conversations | 106 | 65.1% (55.6% to 73.6%) | 88 | 84.1% (75.0% to 90.9%) | 81.8% (72.5% to 89.8%) |
| 8 or more conversations | 68 | 64.7% (52.7% to 76.1%) | 47 | 85.1% (72.3% to 93.6%) | 59.6% (44.7% to 74.5%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 27 | 51.8% (33.3% to 70.4%) | 20 | 75.0% (53.1% to 90.0%) | 70.0% (48.1% to 90.0%) | 17 | 0.0% (0.0% to 18.4%) |
| orders_to_compare (few) | 23 | 4.3% (0.0% to 21.0%) | 13 | 76.9% (49.7% to 100.0%) | 76.9% (49.7% to 100.0%) | 59 | 1.7% (0.0% to 9.0%) |
| iphone_home (few) | 22 | 81.8% (61.5% to 95.5%) | 20 | 95.0% (76.4% to 100.0%) | 95.0% (76.4% to 100.0%) | 29 | 0.0% (0.0% to 11.7%) |
| petite (few) | 22 | 45.5% (22.7% to 65.3%) | 18 | 77.8% (54.8% to 94.4%) | 66.7% (43.8% to 88.9%) | 30 | 6.7% (0.0% to 21.3%) |
| hates_assembly (few) | 18 | 44.4% (22.2% to 66.7%) | 17 | 70.6% (46.9% to 94.1%) | 58.8% (35.3% to 82.3%) | 3 | 0.0% |
| wide_feet (few) | 16 | 100.0% (80.6% to 100.0%) | 12 | 83.3% (55.2% to 100.0%) | 75.0% (46.8% to 100.0%) | 14 | 7.1% (0.0% to 31.6%) |
| no_apps (few) | 15 | 93.3% (70.2% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 93.3% (70.2% to 100.0%) | 7 | 0.0% |
| android_home (few) | 14 | 85.7% (60.1% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 100.0% (77.2% to 100.0%) | 24 | 0.0% (0.0% to 13.8%) |
| wool_itch (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 88.9% | 66.7% | 23 | 0.0% (0.0% to 14.3%) |
| vegan (few) | 12 | 100.0% (75.8% to 100.0%) | 8 | 100.0% | 100.0% | 18 | 16.7% (0.0% to 39.2%) |
| helps_parent (few) | 11 | 9.1% (0.0% to 37.7%) | 9 | 55.6% | 44.4% | 19 | 0.0% (0.0% to 18.4%) |
| hates_synthetics (few) | 10 | 70.0% | 7 | 85.7% | 85.7% | 44 | 4.5% (0.0% to 15.2%) |
| low_sugar (few) | 10 | 80.0% (49.0% to 100.0%) | 7 | 100.0% | 57.1% | 9 | 0.0% |
| sleeps_hot (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 88.9% | 3 | 33.3% |
| tiny_counter (few) | 10 | 80.0% (49.0% to 100.0%) | 10 | 70.0% (39.7% to 100.0%) | 50.0% (20.0% to 80.0%) | 14 | 0.0% (0.0% to 21.5%) |
| induction_hob (few) | 9 | 100.0% | 8 | 100.0% | 75.0% | 8 | 0.0% |
| small_hands (few) | 8 | 62.5% | 8 | 75.0% | 62.5% | 3 | 0.0% |
| between_sizes (few) | 7 | 71.4% | 5 | 80.0% | 60.0% | 34 | 14.7% (3.0% to 30.1%) |
| nickel_allergy (few) | 7 | 100.0% | 6 | 83.3% | 50.0% | 6 | 0.0% |
| no_drilling (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 10 | 0.0% (0.0% to 27.8%) |
| no_plastic_food (few) | 7 | 100.0% | 7 | 100.0% | 85.7% | 4 | 0.0% |
| partner_vetoes (few) | 7 | 57.1% | 4 | 100.0% | 50.0% | 20 | 0.0% (0.0% to 17.6%) |
| one_event (few) | 6 | 0.0% | 6 | 83.3% | 50.0% | 11 | 0.0% (0.0% to 27.8%) |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 6 | 0.0% |
| gluten_free (few) | 5 | 100.0% | 4 | 100.0% | 75.0% | 7 | 0.0% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 8 | 0.0% |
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
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 6 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 3,189 | 59 | 0.957 (0.929 to 0.978) | 61.0% (48.1% to 73.8%) | 0.9% (0.6% to 1.3%) |
| twins | 566 | 283 | 0.921 (0.896 to 0.943) | 70.3% (64.3% to 75.6%) | 2.8% (1.1% to 5.5%) |

### What the photos add

Everyday orders with a photo in view, 1,273: ranking score 0.770 (0.744 to 0.796) with photos, 0.781 (0.756 to 0.805) without, difference -0.011 (-0.019 to -0.004).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 211 | 88.1% (83.1% to 92.4%) | 88.1% (83.1% to 92.4%) | +0.0 (-1.9 to +1.9) |
| told by photo only | 64 | 71.9% (59.9% to 82.8%) | 56.2% (43.8% to 68.8%) | +15.6 (+5.7 to +25.1) |
| told in words and by photo (few) | 8 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 87 | 52 | -0.10 (-0.28 to +0.07) | -0.03 (-0.16 to +0.10) | -0.08 (-0.21 to +0.05) |
| twins, over or somebody else's, against all others | 87 | 196 | -0.20 (-0.35 to -0.04) | -0.05 (-0.17 to +0.06) | -0.10 (-0.21 to +0.01) |
| twins, over | 43 | 52 | -0.19 (-0.41 to +0.01) | -0.01 (-0.16 to +0.14) | -0.10 (-0.24 to +0.04) |
| twins, somebody else's | 44 | 52 | -0.02 (-0.23 to +0.21) | -0.04 (-0.21 to +0.14) | -0.05 (-0.22 to +0.13) |
| twins, no problem with this product | 144 | 52 | +0.11 (-0.06 to +0.30) | +0.02 (-0.10 to +0.17) | +0.01 (-0.11 to +0.16) |
| everyday, any | 265 | 2783 | +0.10 (+0.01 to +0.20) | +0.03 (-0.04 to +0.09) | +0.02 (-0.05 to +0.09) |
| everyday, over | 8 | 2783 | -0.06 (-0.50 to +0.47) | +0.21 (-0.11 to +0.63) | +0.12 (-0.18 to +0.51) |
| everyday, no problem with this product | 259 | 2783 | +0.10 (+0.00 to +0.20) | +0.03 (-0.05 to +0.09) | +0.02 (-0.05 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 3,907 | 0 | 0 | 26,999,609 | 5,256 | 41,484 | 0.64 |
| test | tables | 3,909 | 0 | 0 | 16,218,915 | 3,261 | 24,889 | 0.48 |
| test | no_photos | 1,504 | 0 | 0 | 13,538,624 | 7,747 | 39,844 | 0.57 |
| past | messy | 1,987 | 0 | 0 | 8,473,489 | 3,170 | 27,240 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KNMDEAVBZR3 | Men's Polyester Suit Jacket and Pants Set | 34% | 37% | 50% | 31% | 77% | yes |
| Twins: told by photo only | KHVEFHVE8H8 | Women's Faux Leather Biker Jacket | 22% | 19% | 31% | 17% | 54% | no |
| Twins: told something that is no problem with this product | KBT6XSVGKGM | Indoor Herb Garden Kit with Grow Light | 27% | 25% | 22% | 23% | 23% | no |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 16% | 26% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 17% | 7% | no |
| Everyday: runs into something told in words | KB6EACBFDJV | Rolling Laundry Hamper, 3 Section | 8% | 13% | 44% | 13% | 17% | yes |
| Everyday: runs into something a photo showed | KCJYYG6G93F | Plastic Food Container Set, 40 Pieces | 10% | 14% | 15% | 14% | 23% | no |
| Everyday: runs into something never told | KKMFKY9F5VM | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 24% | 90% | yes |
| Everyday: a false lead | KEN9X63HSN3 | Rice Cooker, 6 Cup | 9% | 10% | 12% | 9% | 6% | no |
| Everyday: runs into nothing and came back | K7B67PMJC46 | Doorway Pull-Up Bar | 14% | 16% | 20% | 14% | 85% | yes |
| Everyday: runs into nothing and was kept | K7FJ4G76QP4 | Kids' Bike with Training Wheels, 16 in | 12% | 12% | 11% | 12% | 12% | no |
| All test orders: the customer told a fact while being denied a return | KDF22MQZGE9 | Women's Crewneck T-Shirt, 2-Pack | 18% | 25% | 18% | 24% | 32% | no |
