# Report: live-test

> **PROVISIONAL: 5,095 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 2,591 of 9,410 past orders.**

Made 2026-12-30 01:45 UTC from 5,095 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.084 (-0.094 to -0.073), n = 4,337 of 2,477 customers<br>What M1 can show is limited: 82 of these orders (1.9% (1.5% to 2.4%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.009 to 0.018) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.093 to -0.072), n = 4,337 of 2,477 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.001 to +0.000), n = 4,337 of 2,477 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.006 to +0.005). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.026 (-0.034 to -0.018), n = 4,337 of 2,477 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.1% (80.7% to 89.0%), n = 308<br>Google minus GBM, hard twins: right twins +6.2 (+0.7 to +11.6) points, n = 308<br>Hard pairs whose other customer told of something harmless here, 199: Google 81.9% (76.0% to 86.9%), GBM 76.9% (70.5% to 82.4%).<br>Hard pairs whose other customer told of something over, and said so, 54: Google 96.3% (87.5% to 100.0%), GBM 83.3% (71.3% to 92.6%).<br>Of these, an agent answered that it does not stand in the way, 30: Google 93.3% (78.7% to 100.0%), GBM 76.7% (59.1% to 90.0%).<br>Of these, an agent did not answer that it does not stand in the way (few), 24: Google 100.0% (86.2% to 100.0%), GBM 91.7% (74.2% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 55: Google 85.5% (73.8% to 94.5%), GBM 81.8% (69.7% to 90.9%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (2.9 to 3.8) points, n = 4,337 of 2,477 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+2.9 to +3.8) points, n = 4,337 of 2,477 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 76.6% (62.8% to 87.3%), n = 47<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 68.1% (53.8% to 80.8%), n = 47<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +8.5 (-1.5 to +19.1) points, n = 47<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 47 pairs: 76.6% (62.8% to 87.3%) with photos, 68.1% (53.8% to 80.8%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 27 pairs (few) remain without the 20 in which a customer's words describe another view than the picture: 74.1% (55.3% to 88.9%) with photos, 66.7% (47.8% to 85.2%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 53 hard pairs told by photo only: 79.2% (66.5% to 90.6%) with photos, 71.7% (58.4% to 83.0%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.7% (42.4% to 68.2%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.025 (-0.184 to 0.118), n = 71 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.002 (-0.001 to +0.004), n = 4,337 of 2,477 customers<br>The gain is too small to matter. |

## Everyday orders: 4,337, of 2,477 customers

Orders of one customer are alike, so they tell as much as 3,297 independent orders would about the true odds, and as 4,273 about what came back.

14.0% (12.9% to 15.0%) came back. Saying that of every order would give a log loss of 0.404 (0.385 to 0.422).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.826 (0.814 to 0.837) | 0.748 (0.728 to 0.769) | 0.354 (0.337 to 0.371) | 0.3 (0.2 to 0.7) | +0.3 (-0.1 to +0.6) |
| GBM | 0.837 (0.826 to 0.847) | 0.750 (0.729 to 0.771) | 0.354 (0.336 to 0.371) | 0.4 (0.3 to 0.8) | +0.2 (-0.2 to +0.5) |
| Google | 0.753 (0.738 to 0.768) | 0.724 (0.702 to 0.745) | 0.374 (0.357 to 0.390) | 3.4 (2.9 to 3.8) | +3.4 (+2.9 to +3.8) |
| GBM + Google | 0.836 (0.825 to 0.846) | 0.750 (0.729 to 0.771) | 0.355 (0.336 to 0.372) | 1.1 (0.8 to 1.5) | -1.0 (-1.3 to -0.6) |
| GBM, same formula without Google | 0.837 (0.826 to 0.847) | 0.750 (0.729 to 0.771) | 0.355 (0.336 to 0.372) | 1.1 (0.8 to 1.5) | -1.0 (-1.4 to -0.7) |
| GBM, tables only | 0.835 (0.824 to 0.846) | 0.748 (0.727 to 0.768) | 0.355 (0.338 to 0.372) | 0.4 (0.3 to 0.8) | +0.3 (-0.1 to +0.6) |
| GBM told the facts by hand | 0.839 (0.828 to 0.849) | 0.755 (0.733 to 0.775) | 0.351 (0.333 to 0.368) | 0.4 (0.3 to 0.8) | +0.1 (-0.2 to +0.5) |
| Google, tables only | 0.779 (0.765 to 0.791) | 0.730 (0.708 to 0.751) | 0.364 (0.346 to 0.381) | 1.2 (0.9 to 1.6) | +1.0 (+0.7 to +1.4) |
| Average of GBM and Google | 0.811 (0.798 to 0.823) | 0.742 (0.721 to 0.763) | 0.359 (0.342 to 0.375) | 1.8 (1.4 to 2.1) | +1.8 (+1.4 to +2.1) |
| The product's past return rate | 0.764 (0.749 to 0.778) | 0.724 (0.703 to 0.746) | 0.365 (0.347 to 0.383) | 0.4 (0.2 to 0.8) | +0.2 (-0.2 to +0.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.790 to 0.830) | 0.316 (0.298 to 0.334) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.015 to -0.007) | -0.002 (-0.007 to +0.002) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.062 to +0.083) | +0.024 (+0.013 to +0.036) | -0.019 (-0.025 to -0.013) |
| Regression minus GBM + Google | -0.011 (-0.015 to -0.007) | -0.002 (-0.007 to +0.002) | -0.000 (-0.002 to +0.002) |
| GBM minus Google | +0.084 (+0.073 to +0.094) | +0.026 (+0.016 to +0.037) | -0.020 (-0.026 to -0.014) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.001) | +0.000 (-0.001 to +0.001) | -0.001 (-0.002 to +0.000) |
| Google minus GBM + Google | -0.083 (-0.094 to -0.072) | -0.026 (-0.038 to -0.015) | +0.019 (+0.012 to +0.026) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (14.8% to 16.8%) | 28.0% (26.7% to 29.2%) | 46.3% (44.8% to 47.7%) |
| GBM | 16.2% (15.1% to 17.2%) | 28.7% (27.3% to 29.9%) | 47.1% (45.7% to 48.6%) |
| Google | 13.7% (12.7% to 14.9%) | 25.9% (24.4% to 27.2%) | 43.3% (41.8% to 44.9%) |
| GBM + Google | 16.3% (15.3% to 17.4%) | 28.5% (27.2% to 30.0%) | 47.3% (45.9% to 48.8%) |
| GBM, same formula without Google | 16.2% (15.1% to 17.2%) | 28.7% (27.3% to 29.9%) | 47.1% (45.7% to 48.6%) |
| GBM, tables only | 16.1% (14.9% to 17.1%) | 28.0% (26.8% to 29.4%) | 46.8% (45.3% to 48.2%) |
| GBM told the facts by hand | 16.7% (15.6% to 17.8%) | 28.8% (27.6% to 30.2%) | 47.4% (46.0% to 48.9%) |
| Google, tables only | 15.1% (14.0% to 16.0%) | 26.1% (24.8% to 27.5%) | 44.0% (42.6% to 45.6%) |
| Average of GBM and Google | 15.7% (14.6% to 16.7%) | 26.8% (25.6% to 28.2%) | 45.9% (44.6% to 47.5%) |
| The product's past return rate | 13.1% (12.0% to 14.3%) | 23.7% (22.4% to 25.2%) | 42.6% (41.1% to 44.3%) |
| True odds (the ceiling) | 25.1% (24.4% to 25.8%) | 39.2% (38.2% to 40.2%) | 56.7% (55.7% to 57.6%) |

## Twin orders: 758, of 758 customers

27.4% (24.5% to 30.3%) came back. Saying that of every order would give a log loss of 0.588 (0.559 to 0.616).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.521 (0.471 to 0.565) | 0.622 (0.581 to 0.665) | 0.612 (0.560 to 0.662) | 8.6 (7.8 to 9.4) | -8.6 (-9.4 to -7.8) |
| GBM | 0.655 (0.614 to 0.690) | 0.661 (0.621 to 0.704) | 0.580 (0.532 to 0.626) | 7.1 (6.3 to 7.9) | -7.1 (-7.9 to -6.3) |
| Google | 0.614 (0.574 to 0.654) | 0.663 (0.623 to 0.706) | 0.625 (0.584 to 0.667) | 9.7 (8.5 to 11.2) | +9.3 (+7.6 to +10.9) |
| GBM + Google | 0.667 (0.628 to 0.702) | 0.665 (0.625 to 0.709) | 0.585 (0.537 to 0.633) | 8.5 (7.7 to 9.2) | -8.5 (-9.2 to -7.7) |
| GBM, same formula without Google | 0.655 (0.614 to 0.690) | 0.661 (0.621 to 0.704) | 0.590 (0.541 to 0.640) | 8.9 (8.1 to 9.7) | -8.9 (-9.7 to -8.1) |
| GBM, tables only | 0.522 (0.473 to 0.567) | 0.614 (0.573 to 0.658) | 0.617 (0.565 to 0.670) | 9.1 (8.3 to 9.9) | -9.1 (-9.9 to -8.3) |
| GBM told the facts by hand | 0.788 (0.759 to 0.812) | 0.713 (0.673 to 0.757) | 0.533 (0.494 to 0.571) | 2.0 (1.3 to 2.9) | -1.8 (-2.6 to -1.0) |
| Google, tables only | 0.515 (0.463 to 0.561) | 0.621 (0.580 to 0.666) | 0.609 (0.557 to 0.658) | 7.2 (6.3 to 8.3) | -6.6 (-7.5 to -5.7) |
| Average of GBM and Google | 0.673 (0.637 to 0.709) | 0.680 (0.639 to 0.723) | 0.550 (0.515 to 0.587) | 3.2 (2.5 to 4.4) | +1.1 (+0.1 to +2.2) |
| The product's past return rate | 0.474 (0.424 to 0.519) | 0.595 (0.555 to 0.636) | 0.624 (0.572 to 0.675) | 8.9 (8.0 to 9.7) | -8.9 (-9.7 to -8.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.794 (0.758 to 0.830) | 0.475 (0.435 to 0.515) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.134 (-0.157 to -0.112) | -0.040 (-0.059 to -0.021) | +0.032 (+0.022 to +0.043) |
| Regression minus Google | -0.093 (-0.146 to -0.040) | -0.042 (-0.087 to +0.005) | -0.014 (-0.067 to +0.040) |
| Regression minus GBM + Google | -0.146 (-0.170 to -0.122) | -0.044 (-0.064 to -0.024) | +0.027 (+0.017 to +0.037) |
| GBM minus Google | +0.041 (-0.003 to +0.085) | -0.002 (-0.044 to +0.038) | -0.046 (-0.095 to +0.002) |
| GBM minus GBM + Google | -0.012 (-0.016 to -0.009) | -0.004 (-0.007 to -0.001) | -0.006 (-0.009 to -0.003) |
| Google minus GBM + Google | -0.053 (-0.098 to -0.009) | -0.002 (-0.043 to +0.040) | +0.040 (-0.009 to +0.091) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.7% (8.4% to 10.9%) | 18.1% (16.0% to 19.9%) | 30.5% (28.5% to 32.7%) |
| GBM | 10.5% (9.3% to 11.6%) | 20.5% (18.8% to 22.2%) | 35.2% (32.8% to 37.1%) |
| Google | 7.3% (6.3% to 8.5%) | 15.9% (14.4% to 17.6%) | 30.1% (28.1% to 32.2%) |
| GBM + Google | 10.8% (9.6% to 12.1%) | 20.8% (19.0% to 22.3%) | 35.7% (33.4% to 37.6%) |
| GBM, same formula without Google | 10.5% (9.3% to 11.6%) | 20.5% (18.8% to 22.2%) | 35.2% (32.8% to 37.1%) |
| GBM, tables only | 9.5% (8.3% to 10.9%) | 17.6% (15.5% to 19.6%) | 30.4% (28.3% to 32.8%) |
| GBM told the facts by hand | 11.4% (10.4% to 12.6%) | 22.3% (21.0% to 23.7%) | 38.9% (37.2% to 40.8%) |
| Google, tables only | 8.1% (6.8% to 9.7%) | 17.2% (15.2% to 18.9%) | 31.9% (29.8% to 33.9%) |
| Average of GBM and Google | 11.4% (10.1% to 12.3%) | 19.2% (17.5% to 20.6%) | 33.0% (31.1% to 35.2%) |
| The product's past return rate | 8.8% (8.0% to 9.7%) | 16.3% (15.1% to 17.6%) | 30.3% (28.6% to 31.8%) |
| True odds (the ceiling) | 14.5% (13.8% to 15.1%) | 26.3% (25.3% to 27.3%) | 45.7% (44.3% to 47.1%) |

## Twins: 379 pairs, 308 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 308 | All pairs, 379 | The other customer told something that is no problem with this product, 199 | The other customer told only of something that is over, and said so, 54 | The other customer told only of somebody else's problem, 55 | The other customer told nothing on the subject, 71 |
|---|---|---|---|---|---|---|
| Regression | 52.6% (47.0% to 58.1%) | 50.1% (44.9% to 55.4%) | 51.8% (44.7% to 58.6%) | 61.1% (47.8% to 73.0%) | 47.3% (32.7% to 60.2%) | 39.4% (28.2% to 51.1%) |
| GBM | 78.9% (74.0% to 83.4%) | 73.6% (69.0% to 78.1%) | 76.9% (70.5% to 82.4%) | 83.3% (71.3% to 92.6%) | 81.8% (69.7% to 90.9%) | 50.7% (39.3% to 62.0%) |
| Google | 85.1% (80.7% to 89.0%) | 84.7% (80.7% to 88.1%) | 81.9% (76.0% to 87.0%) | 96.3% (87.5% to 100.0%) | 85.5% (73.8% to 94.5%) | 83.1% (72.7% to 91.5%) |
| GBM + Google | 82.1% (77.5% to 86.4%) | 78.1% (73.6% to 82.3%) | 80.9% (74.9% to 85.9%) | 83.3% (71.3% to 92.6%) | 85.5% (73.8% to 94.5%) | 60.6% (48.9% to 71.8%) |
| GBM, same formula without Google | 78.9% (74.0% to 83.4%) | 73.6% (69.0% to 78.1%) | 76.9% (70.5% to 82.4%) | 83.3% (71.3% to 92.6%) | 81.8% (69.7% to 90.9%) | 50.7% (39.3% to 62.0%) |
| GBM, tables only | 54.5% (49.0% to 60.1%) | 50.7% (45.4% to 55.7%) | 51.3% (44.2% to 58.3%) | 64.8% (51.5% to 76.2%) | 56.4% (41.8% to 69.1%) | 33.8% (22.5% to 45.4%) |
| GBM told the facts by hand | 95.5% (92.5% to 97.4%) | 94.2% (91.4% to 96.3%) | 99.0% (96.4% to 100.0%) | 79.6% (67.1% to 88.9%) | 98.2% (90.4% to 100.0%) | 88.7% (79.3% to 95.8%) |
| Google, tables only | 57.1% (51.3% to 62.5%) | 53.6% (48.5% to 58.5%) | 51.3% (44.2% to 58.3%) | 74.1% (61.1% to 85.2%) | 61.8% (48.6% to 74.6%) | 38.0% (26.8% to 49.7%) |
| Average of GBM and Google | 87.7% (83.5% to 91.2%) | 86.3% (82.5% to 89.7%) | 85.4% (79.8% to 90.0%) | 94.4% (84.9% to 100.0%) | 89.1% (78.2% to 96.4%) | 80.3% (69.6% to 90.1%) |
| The product's past return rate | 50.0% (44.5% to 55.5%) | 50.0% (45.0% to 55.0%) | 50.0% (43.1% to 56.9%) | 50.0% (37.1% to 62.9%) | 50.0% (37.2% to 62.8%) | 50.0% (38.7% to 61.3%) |
| True odds (the ceiling) | 97.4% (95.0% to 99.0%) | 97.6% (95.5% to 98.9%) | 98.0% (95.0% to 99.5%) | 100.0% (93.4% to 100.0%) | 92.7% (82.7% to 98.2%) | 98.6% (92.4% to 100.0%) |
| Google, no photos | 83.8% (79.2% to 87.7%) | 81.8% (77.6% to 85.5%) | 79.4% (73.2% to 84.9%) | 96.3% (87.5% to 100.0%) | 87.3% (76.0% to 96.4%) | 73.2% (62.0% to 83.1%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (44.6% to 55.7%) | 50.3% (45.2% to 55.3%) |
| More returns refused | 49.8% (44.3% to 55.4%) | 50.0% (45.0% to 55.0%) |
| More text by the customer | 54.7% (49.0% to 60.6%) | 53.3% (48.0% to 58.6%) |
| More conversations | 52.1% (46.5% to 57.6%) | 50.3% (45.2% to 55.3%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 82 | 0.72 (0.58 to 0.83) | 0.75 (0.61 to 0.85) | 0.44 (0.24 to 0.61) | 0.75 (0.61 to 0.85) |
| Runs into something told in words only | 70 | 0.72 (0.54 to 0.84) | 0.75 (0.60 to 0.86) | 0.38 (0.16 to 0.57) | 0.75 (0.59 to 0.85) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 11 | 0.66 (0.08 to 0.94) | 0.75 (0.16 to 0.98) | 0.70 (0.06 to 0.97) | 0.75 (0.09 to 1.00) |
| Runs into something never told | 109 | 0.70 (0.57 to 0.80) | 0.71 (0.59 to 0.81) | 0.68 (0.55 to 0.79) | 0.71 (0.59 to 0.81) |
| Runs into nothing | 4,146 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.73 to 0.76) | 0.84 (0.82 to 0.85) |
| False lead: told, but said to be over, or no problem here | 362 | 0.86 (0.82 to 0.89) | 0.86 (0.81 to 0.89) | 0.73 (0.67 to 0.79) | 0.86 (0.81 to 0.89) |
| Last contact by email | 1,535 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by chat | 1,060 | 0.81 (0.78 to 0.84) | 0.82 (0.80 to 0.85) | 0.74 (0.71 to 0.77) | 0.82 (0.80 to 0.85) |
| Last contact by phone | 1,742 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 750 | 0.78 (0.74 to 0.81) | 0.79 (0.76 to 0.82) | 0.75 (0.71 to 0.78) | 0.79 (0.75 to 0.82) |
| 2 or 3 conversations | 1,176 | 0.83 (0.80 to 0.85) | 0.83 (0.81 to 0.85) | 0.76 (0.73 to 0.79) | 0.83 (0.81 to 0.85) |
| 4 to 7 conversations | 1,217 | 0.82 (0.79 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.71 to 0.77) | 0.83 (0.81 to 0.85) |
| 8 or more conversations | 1,194 | 0.87 (0.85 to 0.88) | 0.87 (0.85 to 0.89) | 0.77 (0.74 to 0.80) | 0.87 (0.85 to 0.89) |
| Was denied a return before | 847 | 0.84 (0.81 to 0.87) | 0.85 (0.82 to 0.87) | 0.74 (0.70 to 0.78) | 0.85 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 16 | 0.79 (0.44 to 0.94) | 0.82 (0.42 to 0.96) | 0.56 (-0.02 to 0.89) | 0.83 (0.45 to 0.96) |
| Never denied a return | 3,490 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.85) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Had an approved return that was never sent | 891 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.87) | 0.76 (0.72 to 0.79) | 0.84 (0.82 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 7 | 0.54 | 0.57 | 0.75 | 0.54 |
| No approved return left unsent | 3,446 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Customer for less than a year | 540 | 0.75 (0.70 to 0.79) | 0.76 (0.71 to 0.80) | 0.69 (0.63 to 0.74) | 0.76 (0.71 to 0.80) |
| Customer for a year or more | 3,797 | 0.83 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.85 (0.83 to 0.86) |
| On sale for less than 3 months | 255 | 0.73 (0.65 to 0.78) | 0.76 (0.70 to 0.81) | 0.63 (0.54 to 0.69) | 0.76 (0.70 to 0.81) |
| On sale for 3 months or more | 4,082 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 2,685 | 0.81 (0.80 to 0.83) | 0.83 (0.81 to 0.84) | 0.75 (0.72 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 1,652 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.74 to 0.79) | 0.85 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 352 | 75.8% (71.1% to 80.1%) | 289 | 87.2% (82.8% to 91.0%) | 81.7% (76.8% to 86.2%) |
| told by photo only | 80 | 42.5% (31.2% to 53.8%) | 79 | 75.9% (65.5% to 84.8%) | 43.0% (31.6% to 54.4%) |
| told in words and by photo (few) | 22 | 77.3% (56.3% to 95.5%) | 11 | 81.8% (52.3% to 100.0%) | 81.8% (52.3% to 100.0%) |
| never told | 105 | 1.9% (0.0% to 6.7%) | 0 | - | - |
| told less than 3 months ago | 37 | 67.6% (51.2% to 82.9%) | 16 | 100.0% (80.6% to 100.0%) | 75.0% (50.0% to 93.8%) |
| told 3 to 12 months ago | 101 | 74.3% (65.0% to 82.2%) | 84 | 89.3% (80.9% to 95.2%) | 70.2% (59.5% to 79.8%) |
| told 1 to 2 years ago | 108 | 69.4% (60.2% to 77.8%) | 92 | 84.8% (76.1% to 91.3%) | 82.6% (73.6% to 90.2%) |
| told more than 2 years ago | 208 | 68.8% (62.1% to 75.0%) | 187 | 81.3% (75.1% to 86.6%) | 70.6% (63.7% to 76.6%) |
| told by email | 182 | 65.9% (58.8% to 72.5%) | 158 | 82.3% (75.6% to 88.0%) | 70.9% (63.4% to 77.4%) |
| told by chat | 123 | 69.1% (60.4% to 76.6%) | 98 | 82.7% (74.0% to 90.8%) | 66.3% (56.1% to 75.5%) |
| told by phone | 149 | 75.8% (68.4% to 82.5%) | 123 | 89.4% (82.8% to 95.1%) | 82.9% (75.3% to 89.4%) |
| told no fact while being denied a return | 434 | 69.8% (65.3% to 74.0%) | 360 | 85.3% (81.2% to 88.9%) | 73.1% (68.2% to 77.8%) |
| told a fact while being denied a return (few) | 20 | 75.0% (53.1% to 90.1%) | 19 | 73.7% (51.2% to 94.7%) | 84.2% (62.4% to 100.0%) |
| told no fact about a return approved but never sent | 446 | 70.2% (65.8% to 74.3%) | 375 | 84.8% (80.8% to 88.3%) | 73.6% (68.9% to 78.4%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 73 | 69.9% (58.6% to 80.8%) | 63 | 85.7% (75.0% to 93.7%) | 76.2% (64.4% to 85.7%) |
| 2 or 3 conversations | 152 | 73.7% (66.2% to 80.3%) | 139 | 83.5% (76.4% to 89.2%) | 71.2% (63.2% to 78.4%) |
| 4 to 7 conversations | 137 | 67.9% (59.7% to 75.2%) | 114 | 86.0% (78.4% to 92.1%) | 82.5% (74.5% to 89.5%) |
| 8 or more conversations | 92 | 67.4% (57.2% to 76.9%) | 63 | 84.1% (73.2% to 92.1%) | 60.3% (47.6% to 71.5%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| petite | 35 | 57.1% (40.0% to 72.3%) | 26 | 84.6% (66.5% to 96.2%) | 65.4% (46.2% to 84.6%) | 40 | 5.0% (0.0% to 16.5%) |
| orders_to_compare | 34 | 5.9% (0.0% to 19.1%) | 22 | 59.1% (36.4% to 77.3%) | 81.8% (61.5% to 95.5%) | 69 | 1.5% (0.0% to 7.8%) |
| tall | 34 | 58.8% (42.2% to 73.6%) | 26 | 76.9% (58.0% to 92.3%) | 65.4% (46.2% to 80.8%) | 24 | 0.0% (0.0% to 14.9%) |
| iphone_home (few) | 29 | 72.4% (54.3% to 89.7%) | 27 | 92.6% (76.6% to 100.0%) | 96.3% (81.7% to 100.0%) | 39 | 0.0% (0.0% to 9.0%) |
| hates_assembly (few) | 20 | 45.0% (25.0% to 65.8%) | 19 | 68.4% (46.0% to 89.5%) | 57.9% (36.3% to 79.0%) | 5 | 0.0% |
| no_apps (few) | 20 | 95.0% (76.4% to 100.0%) | 20 | 100.0% (83.9% to 100.0%) | 95.0% (76.4% to 100.0%) | 8 | 0.0% |
| wide_feet (few) | 20 | 100.0% (83.9% to 100.0%) | 16 | 87.5% (64.0% to 100.0%) | 75.0% (50.5% to 93.8%) | 18 | 5.6% (0.0% to 25.9%) |
| android_home (few) | 19 | 89.5% (68.6% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 100.0% (81.6% to 100.0%) | 31 | 0.0% (0.0% to 11.0%) |
| hates_synthetics (few) | 19 | 79.0% (55.6% to 94.7%) | 16 | 93.8% (71.7% to 100.0%) | 87.5% (64.0% to 100.0%) | 60 | 3.3% (0.0% to 11.4%) |
| wool_itch (few) | 17 | 100.0% (81.6% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 69.2% (38.5% to 92.3%) | 37 | 0.0% (0.0% to 9.4%) |
| low_sugar (few) | 14 | 85.7% (60.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 70.0% (39.7% to 100.0%) | 9 | 0.0% |
| no_drilling (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 76.9% (49.7% to 100.0%) | 15 | 0.0% (0.0% to 20.4%) |
| sleeps_hot (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 76.9% (49.7% to 100.0%) | 9 | 11.1% |
| tiny_counter (few) | 13 | 76.9% (49.7% to 100.0%) | 13 | 76.9% (49.7% to 100.0%) | 53.8% (23.1% to 76.9%) | 18 | 0.0% (0.0% to 17.6%) |
| vegan (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 100.0% | 100.0% | 20 | 15.0% (0.0% to 36.0%) |
| helps_parent (few) | 12 | 8.3% (0.0% to 35.4%) | 10 | 50.0% (20.0% to 80.0%) | 50.0% (20.0% to 80.0%) | 23 | 0.0% (0.0% to 15.5%) |
| induction_hob (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 66.7% | 12 | 0.0% (0.0% to 25.9%) |
| nickel_allergy (few) | 10 | 90.0% (59.6% to 100.0%) | 8 | 87.5% | 50.0% | 7 | 0.0% |
| between_sizes (few) | 9 | 66.7% | 7 | 85.7% | 71.4% | 42 | 11.9% (2.4% to 25.0%) |
| fragrance_sensitive (few) | 9 | 100.0% | 7 | 100.0% | 57.1% | 11 | 0.0% (0.0% to 27.8%) |
| partner_vetoes (few) | 9 | 44.4% | 4 | 100.0% | 50.0% | 25 | 0.0% (0.0% to 14.3%) |
| small_hands (few) | 9 | 66.7% | 9 | 77.8% | 55.6% | 4 | 0.0% |
| big_dog (few) | 8 | 100.0% | 7 | 71.4% | 57.1% | 8 | 0.0% |
| no_outdoor_space (few) | 8 | 100.0% | 5 | 100.0% | 80.0% | 9 | 0.0% |
| no_plastic_food (few) | 8 | 100.0% | 8 | 100.0% | 87.5% | 7 | 0.0% |
| one_event (few) | 6 | 0.0% | 6 | 83.3% | 50.0% | 16 | 0.0% (0.0% to 22.8%) |
| gluten_free (few) | 5 | 100.0% | 4 | 100.0% | 75.0% | 10 | 0.0% (0.0% to 27.8%) |
| heavy_chewer (few) | 5 | 80.0% | 5 | 100.0% | 40.0% | 7 | 14.3% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 10 | 0.0% (0.0% to 27.8%) |
| old_wiring (few) | 5 | 20.0% | 5 | 60.0% | 60.0% | 4 | 0.0% |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 8 | 12.5% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 9 | 11.1% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 8 | 0.0% |
| narrow_feet (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 15 | 0.0% (0.0% to 20.4%) |
| picky_cat (few) | 3 | 66.7% | 3 | 66.7% | 100.0% | 7 | 14.3% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 5 | 20.0% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| noise_sensitive (few) | 2 | 50.0% | 2 | 50.0% | 0.0% | 8 | 0.0% |
| weak_wifi (few) | 2 | 100.0% | 2 | 50.0% | 100.0% | 3 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 4 | 25.0% |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| wrist_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 4,134 | 75 | 0.952 (0.926 to 0.972) | 61.3% (49.8% to 72.6%) | 0.9% (0.7% to 1.3%) |
| twins | 758 | 379 | 0.922 (0.901 to 0.940) | 71.8% (67.0% to 76.1%) | 2.4% (1.1% to 4.5%) |

### What the photos add

Everyday orders with a photo in view, 1,651: ranking score 0.765 (0.741 to 0.787) with photos, 0.776 (0.754 to 0.797) without, difference -0.011 (-0.019 to -0.004).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 289 | 87.2% (82.8% to 91.0%) | 87.5% (83.2% to 91.0%) | -0.4 (-1.9 to +1.1) |
| told by photo only | 79 | 75.9% (65.5% to 84.8%) | 60.8% (49.4% to 70.9%) | +15.2 (+6.5 to +24.1) |
| told in words and by photo (few) | 11 | 81.8% (52.3% to 100.0%) | 81.8% (52.3% to 100.0%) | +0.0 (-27.3 to +27.3) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 109 | 71 | -0.03 (-0.18 to +0.12) | +0.03 (-0.09 to +0.15) | -0.02 (-0.13 to +0.09) |
| twins, over or somebody else's, against all others | 109 | 270 | -0.15 (-0.28 to -0.02) | -0.03 (-0.12 to +0.08) | -0.07 (-0.16 to +0.03) |
| twins, over | 54 | 71 | -0.12 (-0.28 to +0.06) | +0.02 (-0.10 to +0.15) | -0.06 (-0.17 to +0.06) |
| twins, somebody else's | 55 | 71 | +0.07 (-0.12 to +0.28) | +0.03 (-0.12 to +0.19) | +0.02 (-0.14 to +0.18) |
| twins, no problem with this product | 199 | 71 | +0.17 (+0.03 to +0.32) | +0.08 (-0.03 to +0.20) | +0.07 (-0.04 to +0.19) |
| everyday, any | 335 | 3619 | +0.09 (+0.00 to +0.17) | +0.03 (-0.04 to +0.09) | +0.03 (-0.04 to +0.09) |
| everyday, over | 11 | 3619 | -0.17 (-0.52 to +0.20) | +0.11 (-0.15 to +0.40) | +0.01 (-0.24 to +0.28) |
| everyday, no problem with this product | 326 | 3619 | +0.10 (+0.01 to +0.18) | +0.03 (-0.04 to +0.09) | +0.03 (-0.04 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 5,095 | 0 | 0 | 35,263,661 | 5,220 | 41,484 | 0.63 |
| test | tables | 5,103 | 0 | 0 | 21,205,943 | 3,257 | 24,889 | 0.48 |
| test | no_photos | 1,947 | 0 | 0 | 17,759,955 | 7,895 | 39,844 | 0.58 |
| past | messy | 2,591 | 0 | 0 | 11,039,078 | 3,218 | 27,240 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KNMDEAVBZR3 | Men's Polyester Suit Jacket and Pants Set | 34% | 37% | 50% | 33% | 77% | yes |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 21% | 26% | no |
| Twins: told something that is no problem with this product | KSCMM697BD5 | Streaming Stick 4K+, Voice Remote | 7% | 9% | 22% | 8% | 11% | no |
| Twins: told only old news or somebody else's problem | KMAPSCTG4TF | Giant Breed Orthopedic Bed, 54 in | 12% | 9% | 15% | 9% | 3% | no |
| Twins: told nothing on the subject | KAMDVJS62EF | Bluetooth Item Trackers for Android, 4-Pack | 13% | 14% | 17% | 13% | 10% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 30% | 70% | yes |
| Everyday: runs into something a photo showed | KCP9WZ9Y36A | Women's Single-Breasted Blazer | 28% | 29% | 36% | 26% | 40% | yes |
| Everyday: runs into something never told | K3Q89SDP355 | Wool Watch Cap | 14% | 14% | 27% | 13% | 62% | no |
| Everyday: a false lead | KPJ6KV3RGWC | Easy-Read Watch, Expansion Band | 9% | 17% | 13% | 16% | 4% | no |
| Everyday: runs into nothing and came back | K5MGXYYANMB | High-Visibility Safety Vest, Class 2 | 14% | 15% | 20% | 14% | 20% | yes |
| Everyday: runs into nothing and was kept | K96B5HNNYNM | Fashion Watch, Rose Gold Tone | 8% | 6% | 11% | 6% | 5% | no |
| All test orders: the customer told a fact while being denied a return | KX2XHACWW5G | Laundry Detergent Sheets, 120 Loads | 5% | 5% | 21% | 5% | 8% | no |
