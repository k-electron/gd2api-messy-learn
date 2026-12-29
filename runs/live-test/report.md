# Report: live-test

> **PROVISIONAL: 4,172 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 2,110 of 9,410 past orders.**

Made 2026-12-29 19:52 UTC from 4,172 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.092 to -0.070), n = 3,566 of 2,197 customers<br>What M1 can show is limited: 70 of these orders (2.0% (1.5% to 2.5%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.009 to 0.018) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.080 (-0.091 to -0.069), n = 3,566 of 2,197 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score +0.000 (-0.001 to +0.001), n = 3,566 of 2,197 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: +0.000 (-0.004 to +0.004). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.027 (-0.035 to -0.019), n = 3,566 of 2,197 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 84.7% (79.7% to 89.1%), n = 248<br>Google minus GBM, hard twins: right twins +6.0 (+0.1 to +12.1) points, n = 248<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 57.7%).<br>Hard pairs whose other customer told of something harmless here, 156: Google 82.0% (75.3% to 87.8%), GBM 76.9% (69.7% to 83.3%).<br>Hard pairs whose other customer told of something over, and said so, 46: Google 95.7% (85.5% to 100.0%), GBM 82.6% (69.3% to 93.5%).<br>Of these, an agent answered that it does not stand in the way (few), 28: Google 92.9% (77.3% to 100.0%), GBM 75.0% (56.6% to 89.3%).<br>Of these, an agent did not answer that it does not stand in the way (few), 18: Google 100.0% (82.4% to 100.0%), GBM 94.4% (74.2% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 46: Google 82.6% (69.3% to 93.5%), GBM 80.4% (66.8% to 91.3%).<br>With products redrawn instead of customers: undecided. |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (2.9 to 3.8) points, n = 3,566 of 2,197 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+2.9 to +3.8) points, n = 3,566 of 2,197 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 73.2% (58.1% to 85.4%), n = 41<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 63.4% (48.1% to 78.0%), n = 41<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +9.8 (-1.6 to +21.9) points, n = 41<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 41 pairs: 73.2% (58.1% to 85.4%) with photos, 63.4% (48.1% to 78.0%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 23 pairs (few) remain without the 18 in which a customer's words describe another view than the picture: 69.6% (49.1% to 87.0%) with photos, 60.9% (40.8% to 78.3%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 47 hard pairs told by photo only: 76.6% (62.8% to 87.2%) with photos, 68.1% (53.8% to 80.8%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 56.4% (42.3% to 69.5%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.087 (-0.255 to 0.091), n = 55 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.001 to +0.004), n = 3,566 of 2,197 customers<br>The gain is too small to matter. |

## Everyday orders: 3,566, of 2,197 customers

Orders of one customer are alike, so they tell as much as 2,753 independent orders would about the true odds, and as 3,477 about what came back.

14.2% (13.0% to 15.3%) came back. Saying that of every order would give a log loss of 0.408 (0.387 to 0.429).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.835 (0.822 to 0.846) | 0.754 (0.731 to 0.776) | 0.356 (0.336 to 0.376) | 0.4 (0.3 to 0.8) | +0.3 (-0.1 to +0.7) |
| GBM | 0.846 (0.833 to 0.857) | 0.755 (0.732 to 0.778) | 0.355 (0.336 to 0.374) | 0.4 (0.3 to 0.9) | +0.1 (-0.2 to +0.6) |
| Google | 0.764 (0.748 to 0.779) | 0.730 (0.706 to 0.754) | 0.375 (0.356 to 0.394) | 3.3 (2.9 to 3.8) | +3.3 (+2.9 to +3.8) |
| GBM + Google | 0.846 (0.833 to 0.857) | 0.755 (0.732 to 0.778) | 0.357 (0.337 to 0.378) | 1.5 (1.1 to 1.9) | -1.4 (-1.8 to -1.0) |
| GBM, same formula without Google | 0.846 (0.833 to 0.857) | 0.755 (0.732 to 0.778) | 0.357 (0.336 to 0.377) | 1.4 (1.0 to 1.8) | -1.4 (-1.8 to -0.9) |
| GBM, tables only | 0.844 (0.831 to 0.855) | 0.753 (0.729 to 0.775) | 0.356 (0.337 to 0.376) | 0.4 (0.3 to 0.9) | +0.2 (-0.1 to +0.7) |
| GBM told the facts by hand | 0.848 (0.835 to 0.859) | 0.759 (0.736 to 0.781) | 0.353 (0.334 to 0.372) | 0.4 (0.3 to 0.9) | +0.1 (-0.2 to +0.5) |
| Google, tables only | 0.791 (0.776 to 0.804) | 0.738 (0.714 to 0.761) | 0.365 (0.345 to 0.384) | 1.2 (0.9 to 1.7) | +1.0 (+0.6 to +1.5) |
| Average of GBM and Google | 0.821 (0.807 to 0.833) | 0.747 (0.724 to 0.770) | 0.360 (0.342 to 0.379) | 1.7 (1.4 to 2.2) | +1.7 (+1.3 to +2.2) |
| The product's past return rate | 0.776 (0.759 to 0.791) | 0.732 (0.708 to 0.754) | 0.366 (0.346 to 0.386) | 0.2 (0.2 to 0.8) | +0.1 (-0.3 to +0.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.789 to 0.830) | 0.318 (0.298 to 0.338) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.015 to -0.007) | -0.002 (-0.006 to +0.003) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.070 (+0.059 to +0.082) | +0.024 (+0.012 to +0.036) | -0.019 (-0.027 to -0.013) |
| Regression minus GBM + Google | -0.011 (-0.015 to -0.006) | -0.002 (-0.007 to +0.003) | -0.001 (-0.004 to +0.001) |
| GBM minus Google | +0.081 (+0.070 to +0.092) | +0.026 (+0.015 to +0.037) | -0.020 (-0.027 to -0.014) |
| GBM minus GBM + Google | -0.000 (-0.001 to +0.001) | -0.000 (-0.002 to +0.002) | -0.002 (-0.004 to -0.000) |
| Google minus GBM + Google | -0.082 (-0.092 to -0.071) | -0.026 (-0.036 to -0.016) | +0.018 (+0.011 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (14.6% to 16.9%) | 28.4% (26.9% to 29.8%) | 46.6% (44.9% to 48.3%) |
| GBM | 16.4% (15.2% to 17.5%) | 29.0% (27.4% to 30.5%) | 47.6% (46.0% to 49.3%) |
| Google | 13.8% (12.6% to 15.0%) | 26.3% (24.7% to 27.8%) | 44.0% (42.2% to 45.7%) |
| GBM + Google | 16.3% (15.2% to 17.6%) | 29.0% (27.4% to 30.4%) | 47.9% (46.3% to 49.6%) |
| GBM, same formula without Google | 16.4% (15.2% to 17.5%) | 29.0% (27.4% to 30.5%) | 47.6% (46.0% to 49.3%) |
| GBM, tables only | 16.1% (14.8% to 17.2%) | 28.4% (26.9% to 29.9%) | 47.1% (45.5% to 48.8%) |
| GBM told the facts by hand | 17.0% (15.7% to 18.1%) | 29.0% (27.7% to 30.7%) | 47.8% (46.3% to 49.5%) |
| Google, tables only | 15.2% (13.9% to 16.2%) | 26.5% (25.0% to 28.1%) | 44.5% (42.9% to 46.4%) |
| Average of GBM and Google | 15.7% (14.4% to 16.7%) | 27.5% (25.9% to 29.0%) | 46.3% (44.8% to 48.2%) |
| The product's past return rate | 13.5% (12.2% to 14.7%) | 24.3% (22.7% to 26.0%) | 43.1% (41.2% to 44.9%) |
| True odds (the ceiling) | 25.3% (24.6% to 26.1%) | 39.6% (38.4% to 40.6%) | 57.2% (56.0% to 58.3%) |

## Twin orders: 606, of 606 customers

27.7% (24.4% to 31.0%) came back. Saying that of every order would give a log loss of 0.590 (0.559 to 0.622).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.549 (0.496 to 0.595) | 0.620 (0.576 to 0.663) | 0.619 (0.560 to 0.680) | 8.5 (7.6 to 9.4) | -8.5 (-9.3 to -7.6) |
| GBM | 0.674 (0.632 to 0.711) | 0.655 (0.610 to 0.699) | 0.588 (0.534 to 0.644) | 7.1 (6.2 to 8.0) | -7.1 (-8.0 to -6.2) |
| Google | 0.619 (0.573 to 0.662) | 0.652 (0.605 to 0.698) | 0.641 (0.596 to 0.688) | 9.8 (8.5 to 11.6) | +9.3 (+7.5 to +11.2) |
| GBM + Google | 0.709 (0.669 to 0.745) | 0.665 (0.620 to 0.709) | 0.590 (0.535 to 0.646) | 8.4 (7.6 to 9.4) | -8.4 (-9.4 to -7.6) |
| GBM, same formula without Google | 0.674 (0.632 to 0.711) | 0.655 (0.610 to 0.699) | 0.602 (0.545 to 0.663) | 9.2 (8.3 to 10.1) | -9.2 (-10.1 to -8.3) |
| GBM, tables only | 0.550 (0.496 to 0.595) | 0.613 (0.569 to 0.657) | 0.625 (0.565 to 0.687) | 9.1 (8.2 to 9.9) | -9.1 (-9.9 to -8.2) |
| GBM told the facts by hand | 0.798 (0.767 to 0.824) | 0.702 (0.654 to 0.747) | 0.541 (0.498 to 0.587) | 2.0 (1.3 to 2.9) | -1.8 (-2.7 to -0.9) |
| Google, tables only | 0.547 (0.490 to 0.595) | 0.623 (0.576 to 0.668) | 0.615 (0.556 to 0.675) | 6.9 (6.2 to 8.1) | -6.5 (-7.5 to -5.5) |
| Average of GBM and Google | 0.682 (0.641 to 0.720) | 0.668 (0.622 to 0.712) | 0.560 (0.519 to 0.604) | 3.2 (2.4 to 4.5) | +1.1 (-0.1 to +2.4) |
| The product's past return rate | 0.497 (0.444 to 0.544) | 0.591 (0.547 to 0.634) | 0.634 (0.575 to 0.697) | 9.0 (8.2 to 10.0) | -9.0 (-10.0 to -8.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.792 (0.752 to 0.832) | 0.477 (0.435 to 0.523) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.125 (-0.152 to -0.102) | -0.035 (-0.054 to -0.015) | +0.031 (+0.020 to +0.043) |
| Regression minus Google | -0.070 (-0.131 to -0.015) | -0.032 (-0.083 to +0.017) | -0.022 (-0.081 to +0.042) |
| Regression minus GBM + Google | -0.160 (-0.192 to -0.134) | -0.045 (-0.069 to -0.022) | +0.029 (+0.017 to +0.042) |
| GBM minus Google | +0.055 (+0.007 to +0.102) | +0.003 (-0.043 to +0.047) | -0.053 (-0.107 to +0.003) |
| GBM minus GBM + Google | -0.035 (-0.045 to -0.027) | -0.010 (-0.018 to -0.002) | -0.002 (-0.007 to +0.004) |
| Google minus GBM + Google | -0.090 (-0.133 to -0.046) | -0.013 (-0.051 to +0.027) | +0.051 (-0.004 to +0.103) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.8% (8.5% to 10.9%) | 19.1% (16.8% to 20.8%) | 31.3% (29.2% to 33.8%) |
| GBM | 10.5% (9.5% to 11.8%) | 20.8% (18.8% to 22.8%) | 36.2% (33.7% to 38.6%) |
| Google | 7.5% (6.3% to 8.9%) | 16.2% (14.5% to 18.3%) | 29.7% (27.5% to 32.3%) |
| GBM + Google | 11.3% (10.2% to 12.3%) | 20.4% (18.9% to 22.4%) | 36.6% (34.2% to 38.6%) |
| GBM, same formula without Google | 10.5% (9.5% to 11.8%) | 20.8% (18.8% to 22.8%) | 36.2% (33.7% to 38.6%) |
| GBM, tables only | 9.3% (8.3% to 10.8%) | 18.7% (16.4% to 20.6%) | 31.7% (29.4% to 34.4%) |
| GBM told the facts by hand | 11.5% (10.3% to 12.6%) | 22.8% (21.3% to 24.3%) | 39.0% (37.1% to 41.2%) |
| Google, tables only | 8.4% (7.1% to 10.1%) | 17.6% (15.6% to 19.5%) | 33.4% (30.8% to 35.5%) |
| Average of GBM and Google | 11.8% (10.3% to 12.6%) | 19.4% (17.5% to 21.2%) | 33.1% (30.7% to 35.4%) |
| The product's past return rate | 9.2% (8.2% to 10.0%) | 16.6% (15.1% to 17.9%) | 30.4% (28.2% to 32.1%) |
| True odds (the ceiling) | 14.5% (13.8% to 15.2%) | 26.6% (25.4% to 27.7%) | 46.2% (44.6% to 47.7%) |

## Twins: 303 pairs, 248 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 248 | All pairs, 303 | The other customer told something that is no problem with this product, 156 | The other customer told only of something that is over, and said so, 46 | The other customer told only of somebody else's problem, 46 | The other customer told nothing on the subject, 55 |
|---|---|---|---|---|---|---|
| Regression | 56.0% (49.8% to 62.1%) | 53.8% (48.2% to 59.4%) | 57.0% (48.7% to 64.6%) | 63.0% (47.8% to 78.3%) | 45.6% (32.1% to 60.9%) | 43.6% (30.9% to 56.7%) |
| GBM | 78.6% (73.1% to 83.5%) | 74.6% (69.4% to 79.5%) | 76.9% (69.7% to 83.3%) | 82.6% (69.3% to 93.5%) | 80.4% (66.8% to 91.3%) | 56.4% (41.8% to 69.1%) |
| Google | 84.7% (79.7% to 89.1%) | 84.2% (79.6% to 88.1%) | 82.0% (75.3% to 87.8%) | 95.7% (85.5% to 100.0%) | 82.6% (69.3% to 91.3%) | 81.8% (69.7% to 90.9%) |
| GBM + Google | 86.7% (81.9% to 90.7%) | 84.2% (79.6% to 88.1%) | 85.3% (78.8% to 90.4%) | 87.0% (74.3% to 95.7%) | 91.3% (79.7% to 97.8%) | 72.7% (59.8% to 83.6%) |
| GBM, same formula without Google | 78.6% (73.1% to 83.5%) | 74.6% (69.4% to 79.5%) | 76.9% (69.7% to 83.3%) | 82.6% (69.3% to 93.5%) | 80.4% (66.8% to 91.3%) | 56.4% (41.8% to 69.1%) |
| GBM, tables only | 56.9% (50.6% to 62.9%) | 53.5% (47.8% to 59.4%) | 55.8% (47.9% to 63.5%) | 63.0% (48.6% to 76.1%) | 54.4% (40.2% to 69.6%) | 38.2% (25.4% to 51.4%) |
| GBM told the facts by hand | 94.8% (91.2% to 97.2%) | 93.7% (90.4% to 96.4%) | 98.7% (95.5% to 100.0%) | 78.3% (64.4% to 91.3%) | 97.8% (88.7% to 100.0%) | 89.1% (78.2% to 96.4%) |
| Google, tables only | 59.7% (53.5% to 65.7%) | 55.5% (49.8% to 61.1%) | 55.1% (47.3% to 62.7%) | 73.9% (59.7% to 87.0%) | 60.9% (45.6% to 73.9%) | 36.4% (23.6% to 49.6%) |
| Average of GBM and Google | 86.7% (81.9% to 90.7%) | 85.5% (81.1% to 89.4%) | 84.6% (78.1% to 90.4%) | 93.5% (82.5% to 100.0%) | 87.0% (74.3% to 95.7%) | 80.0% (67.6% to 89.1%) |
| The product's past return rate | 50.0% (43.8% to 56.2%) | 50.0% (44.4% to 55.6%) | 50.0% (42.2% to 57.8%) | 50.0% (36.1% to 63.9%) | 50.0% (36.1% to 63.9%) | 50.0% (37.2% to 62.8%) |
| True odds (the ceiling) | 97.2% (94.3% to 99.2%) | 97.4% (94.9% to 99.0%) | 97.4% (93.6% to 99.4%) | 100.0% (92.3% to 100.0%) | 93.5% (82.5% to 100.0%) | 98.2% (90.4% to 100.0%) |
| Google, no photos | 83.1% (77.9% to 87.5%) | 81.2% (76.4% to 85.5%) | 78.8% (71.8% to 85.3%) | 95.7% (85.5% to 100.0%) | 84.8% (71.8% to 93.5%) | 72.7% (59.8% to 83.6%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (44.0% to 56.4%) | 50.3% (44.7% to 55.9%) |
| More returns refused | 49.8% (43.6% to 56.0%) | 49.8% (44.2% to 55.4%) |
| More text by the customer, clearly above 50% | 57.7% (51.4% to 63.7%) | 55.6% (50.0% to 61.2%) |
| More conversations | 54.4% (48.2% to 60.5%) | 52.6% (47.0% to 58.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 70 | 0.69 (0.51 to 0.83) | 0.73 (0.56 to 0.85) | 0.40 (0.16 to 0.60) | 0.74 (0.58 to 0.85) |
| Runs into something told in words only | 59 | 0.70 (0.51 to 0.84) | 0.74 (0.57 to 0.87) | 0.31 (0.05 to 0.56) | 0.74 (0.56 to 0.86) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 10 | 0.56 | 0.68 | 0.77 | 0.70 |
| Runs into something never told | 88 | 0.70 (0.55 to 0.80) | 0.70 (0.56 to 0.80) | 0.67 (0.50 to 0.77) | 0.71 (0.57 to 0.81) |
| Runs into nothing | 3,408 | 0.84 (0.83 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 308 | 0.88 (0.84 to 0.91) | 0.88 (0.83 to 0.91) | 0.75 (0.69 to 0.81) | 0.87 (0.83 to 0.91) |
| Last contact by email | 1,276 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.77 (0.74 to 0.79) | 0.84 (0.82 to 0.86) |
| Last contact by chat | 883 | 0.81 (0.78 to 0.84) | 0.82 (0.79 to 0.85) | 0.75 (0.71 to 0.78) | 0.82 (0.79 to 0.85) |
| Last contact by phone | 1,407 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.74 to 0.79) | 0.86 (0.84 to 0.88) |
| 1 conversation | 603 | 0.78 (0.74 to 0.81) | 0.80 (0.76 to 0.83) | 0.75 (0.70 to 0.79) | 0.80 (0.76 to 0.83) |
| 2 or 3 conversations | 969 | 0.83 (0.81 to 0.85) | 0.84 (0.81 to 0.86) | 0.77 (0.74 to 0.80) | 0.84 (0.81 to 0.86) |
| 4 to 7 conversations | 1,003 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.86) | 0.75 (0.72 to 0.78) | 0.84 (0.82 to 0.86) |
| 8 or more conversations | 991 | 0.88 (0.86 to 0.89) | 0.88 (0.86 to 0.90) | 0.79 (0.76 to 0.81) | 0.88 (0.86 to 0.90) |
| Was denied a return before | 690 | 0.85 (0.82 to 0.87) | 0.85 (0.82 to 0.88) | 0.75 (0.71 to 0.79) | 0.85 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 10 | 0.84 | 0.87 | 0.75 | 0.90 |
| Never denied a return | 2,876 | 0.83 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.83 to 0.86) |
| Had an approved return that was never sent | 736 | 0.83 (0.80 to 0.86) | 0.85 (0.82 to 0.87) | 0.77 (0.73 to 0.80) | 0.85 (0.82 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 7 | 0.54 | 0.57 | 0.75 | 0.57 |
| No approved return left unsent | 2,830 | 0.83 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.86) |
| Customer for less than a year | 434 | 0.75 (0.70 to 0.80) | 0.76 (0.71 to 0.80) | 0.68 (0.62 to 0.74) | 0.76 (0.71 to 0.80) |
| Customer for a year or more | 3,132 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.76 to 0.79) | 0.85 (0.84 to 0.87) |
| On sale for less than 3 months | 209 | 0.75 (0.67 to 0.82) | 0.78 (0.71 to 0.84) | 0.65 (0.56 to 0.73) | 0.78 (0.70 to 0.84) |
| On sale for 3 months or more | 3,357 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.86) |
| No photo in any conversation | 2,211 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| At least one photo | 1,355 | 0.85 (0.84 to 0.87) | 0.86 (0.85 to 0.88) | 0.77 (0.75 to 0.79) | 0.86 (0.85 to 0.88) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 283 | 76.0% (70.7% to 80.9%) | 229 | 87.8% (82.9% to 91.7%) | 82.5% (77.1% to 87.3%) |
| told by photo only | 67 | 37.3% (26.7% to 49.3%) | 66 | 72.7% (61.0% to 83.3%) | 47.0% (34.8% to 59.1%) |
| told in words and by photo (few) | 18 | 72.2% (48.6% to 90.0%) | 8 | 75.0% | 75.0% |
| never told | 85 | 2.4% (0.0% to 8.2%) | 0 | - | - |
| told less than 3 months ago (few) | 30 | 66.7% (48.5% to 83.3%) | 11 | 100.0% (74.1% to 100.0%) | 72.7% (43.4% to 100.0%) |
| told 3 to 12 months ago | 84 | 72.6% (62.3% to 81.0%) | 68 | 88.2% (78.5% to 95.6%) | 69.1% (57.4% to 79.4%) |
| told 1 to 2 years ago | 83 | 67.5% (56.8% to 77.1%) | 70 | 82.9% (72.4% to 91.4%) | 85.7% (75.7% to 92.9%) |
| told more than 2 years ago | 171 | 67.8% (60.5% to 75.4%) | 154 | 81.8% (75.0% to 87.7%) | 72.1% (64.5% to 79.2%) |
| told by email | 145 | 63.4% (55.4% to 71.7%) | 123 | 81.3% (73.5% to 87.8%) | 71.5% (63.0% to 78.9%) |
| told by chat | 103 | 69.9% (60.4% to 78.2%) | 81 | 81.5% (71.6% to 90.1%) | 67.9% (57.1% to 77.8%) |
| told by phone | 120 | 74.2% (65.7% to 82.5%) | 99 | 89.9% (82.4% to 96.0%) | 83.8% (75.3% to 90.9%) |
| told no fact while being denied a return | 354 | 68.6% (63.6% to 73.5%) | 289 | 85.1% (80.6% to 88.9%) | 74.1% (68.7% to 78.9%) |
| told a fact while being denied a return (few) | 14 | 71.4% (45.4% to 92.9%) | 14 | 64.3% (35.7% to 85.7%) | 85.7% (60.1% to 100.0%) |
| told no fact about a return approved but never sent | 361 | 68.7% (63.7% to 73.3%) | 300 | 84.0% (79.4% to 88.3%) | 74.3% (69.1% to 79.0%) |
| told a fact about a return approved but never sent (few) | 7 | 71.4% | 3 | 100.0% | 100.0% |
| 1 conversation | 61 | 70.5% (58.1% to 80.4%) | 51 | 88.2% (76.6% to 96.1%) | 76.5% (63.2% to 88.2%) |
| 2 or 3 conversations | 120 | 72.5% (63.9% to 80.0%) | 108 | 81.5% (73.1% to 88.0%) | 72.2% (63.1% to 80.6%) |
| 4 to 7 conversations | 114 | 65.8% (56.7% to 74.6%) | 95 | 84.2% (75.6% to 91.6%) | 83.2% (74.4% to 90.5%) |
| 8 or more conversations | 73 | 65.8% (54.2% to 75.7%) | 49 | 85.7% (73.3% to 93.9%) | 61.2% (46.9% to 75.5%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 28 | 53.6% (35.7% to 75.0%) | 20 | 75.0% (53.1% to 90.0%) | 70.0% (48.1% to 90.0%) | 20 | 0.0% (0.0% to 16.8%) |
| petite (few) | 26 | 50.0% (30.8% to 69.3%) | 19 | 79.0% (56.7% to 94.7%) | 63.2% (41.0% to 84.2%) | 30 | 6.7% (0.0% to 21.3%) |
| orders_to_compare (few) | 25 | 4.0% (0.0% to 19.5%) | 14 | 78.6% (52.4% to 100.0%) | 78.6% (52.4% to 100.0%) | 63 | 1.6% (0.0% to 8.5%) |
| iphone_home (few) | 24 | 75.0% (55.1% to 91.7%) | 22 | 90.9% (72.2% to 100.0%) | 95.5% (78.2% to 100.0%) | 31 | 0.0% (0.0% to 11.0%) |
| hates_assembly (few) | 19 | 47.4% (26.3% to 68.4%) | 18 | 72.2% (49.1% to 89.0%) | 61.1% (38.6% to 83.3%) | 3 | 0.0% |
| no_apps (few) | 17 | 94.1% (73.0% to 100.0%) | 17 | 100.0% (81.6% to 100.0%) | 94.1% (73.0% to 100.0%) | 8 | 0.0% |
| wide_feet (few) | 16 | 100.0% (80.6% to 100.0%) | 12 | 83.3% (55.2% to 100.0%) | 75.0% (46.8% to 100.0%) | 16 | 6.2% (0.0% to 28.4%) |
| android_home (few) | 14 | 85.7% (60.1% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 100.0% (77.2% to 100.0%) | 25 | 0.0% (0.0% to 13.3%) |
| wool_itch (few) | 14 | 100.0% (78.5% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 70.0% (39.7% to 100.0%) | 25 | 0.0% (0.0% to 13.3%) |
| hates_synthetics (few) | 12 | 66.7% (36.4% to 92.3%) | 9 | 88.9% | 88.9% | 50 | 4.0% (0.0% to 13.5%) |
| helps_parent (few) | 12 | 8.3% (0.0% to 35.4%) | 10 | 50.0% (20.0% to 80.0%) | 50.0% (20.0% to 80.0%) | 19 | 0.0% (0.0% to 18.4%) |
| low_sugar (few) | 12 | 83.3% (55.2% to 100.0%) | 9 | 100.0% | 66.7% | 9 | 0.0% |
| tiny_counter (few) | 12 | 75.0% (46.8% to 100.0%) | 12 | 75.0% (46.8% to 100.0%) | 58.3% (31.9% to 83.5%) | 15 | 0.0% (0.0% to 20.4%) |
| vegan (few) | 12 | 100.0% (75.8% to 100.0%) | 8 | 100.0% | 100.0% | 18 | 16.7% (0.0% to 39.2%) |
| sleeps_hot (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 90.0% (59.6% to 100.0%) | 5 | 20.0% |
| induction_hob (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 66.7% | 9 | 0.0% |
| no_drilling (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 88.9% | 77.8% | 13 | 0.0% (0.0% to 22.8%) |
| between_sizes (few) | 8 | 75.0% | 6 | 83.3% | 66.7% | 36 | 13.9% (2.9% to 28.7%) |
| small_hands (few) | 8 | 62.5% | 8 | 75.0% | 62.5% | 3 | 0.0% |
| nickel_allergy (few) | 7 | 100.0% | 6 | 83.3% | 50.0% | 6 | 0.0% |
| no_plastic_food (few) | 7 | 100.0% | 7 | 100.0% | 85.7% | 5 | 0.0% |
| partner_vetoes (few) | 7 | 57.1% | 4 | 100.0% | 50.0% | 21 | 0.0% (0.0% to 16.8%) |
| one_event (few) | 6 | 0.0% | 6 | 83.3% | 50.0% | 12 | 0.0% (0.0% to 25.9%) |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 6 | 0.0% |
| gluten_free (few) | 5 | 100.0% | 4 | 100.0% | 75.0% | 8 | 0.0% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 9 | 0.0% |
| no_outdoor_space (few) | 5 | 100.0% | 2 | 100.0% | 100.0% | 7 | 0.0% |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 7 | 0.0% |
| fragrance_sensitive (few) | 4 | 100.0% | 3 | 100.0% | 66.7% | 11 | 0.0% (0.0% to 27.8%) |
| heavy_chewer (few) | 4 | 75.0% | 4 | 100.0% | 25.0% | 6 | 16.7% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 8 | 12.5% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 7 | 0.0% |
| old_wiring (few) | 3 | 0.0% | 3 | 66.7% | 33.3% | 4 | 0.0% |
| picky_cat (few) | 3 | 66.7% | 3 | 66.7% | 100.0% | 7 | 14.3% |
| narrow_feet (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 12 | 0.0% (0.0% to 24.2%) |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 25.0% |
| weak_wifi (few) | 2 | 100.0% | 2 | 50.0% | 100.0% | 3 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| no_caffeine (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 4 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 7 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 3,404 | 65 | 0.956 (0.929 to 0.976) | 61.5% (49.1% to 73.4%) | 0.9% (0.6% to 1.3%) |
| twins | 606 | 303 | 0.923 (0.901 to 0.943) | 70.3% (64.9% to 75.6%) | 2.6% (1.0% to 5.1%) |

### What the photos add

Everyday orders with a photo in view, 1,355: ranking score 0.772 (0.746 to 0.795) with photos, 0.783 (0.759 to 0.805) without, difference -0.011 (-0.020 to -0.004).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 229 | 87.8% (82.9% to 91.7%) | 88.2% (83.4% to 92.1%) | -0.4 (-2.4 to +1.5) |
| told by photo only | 66 | 72.7% (61.0% to 82.0%) | 57.6% (45.5% to 69.7%) | +15.2 (+5.5 to +25.8) |
| told in words and by photo (few) | 8 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 92 | 55 | -0.09 (-0.25 to +0.10) | -0.03 (-0.16 to +0.10) | -0.08 (-0.21 to +0.05) |
| twins, over or somebody else's, against all others | 92 | 211 | -0.19 (-0.33 to -0.04) | -0.05 (-0.16 to +0.07) | -0.09 (-0.19 to +0.02) |
| twins, over | 46 | 55 | -0.18 (-0.39 to +0.01) | -0.02 (-0.17 to +0.13) | -0.11 (-0.25 to +0.03) |
| twins, somebody else's | 46 | 55 | +0.00 (-0.20 to +0.22) | -0.04 (-0.21 to +0.13) | -0.05 (-0.22 to +0.12) |
| twins, no problem with this product | 156 | 55 | +0.13 (-0.02 to +0.30) | +0.01 (-0.11 to +0.14) | +0.01 (-0.12 to +0.14) |
| everyday, any | 287 | 2967 | +0.09 (-0.00 to +0.18) | +0.03 (-0.04 to +0.09) | +0.02 (-0.05 to +0.09) |
| everyday, over | 9 | 2967 | -0.11 (-0.49 to +0.38) | +0.21 (-0.08 to +0.59) | +0.09 (-0.18 to +0.46) |
| everyday, no problem with this product | 280 | 2967 | +0.09 (-0.00 to +0.18) | +0.03 (-0.04 to +0.10) | +0.02 (-0.05 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 4,173 | 0 | 0 | 28,949,155 | 5,266 | 41,484 | 0.63 |
| test | tables | 4,175 | 0 | 0 | 17,435,585 | 3,282 | 24,889 | 0.48 |
| test | no_photos | 1,593 | 0 | 0 | 14,430,869 | 7,845 | 39,844 | 0.58 |
| past | messy | 2,110 | 0 | 0 | 8,967,806 | 3,178 | 27,240 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K7SBDPM29E7 | Men's Side-Elastic Relaxed Pants | 22% | 34% | 50% | 31% | 55% | no |
| Twins: told by photo only | KHVEFHVE8H8 | Women's Faux Leather Biker Jacket | 22% | 19% | 31% | 17% | 54% | no |
| Twins: told something that is no problem with this product | K43SDYRFHKA | Hungarian Goose Down Comforter, Queen | 18% | 17% | 22% | 15% | 13% | yes |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 15% | 26% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 16% | 7% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 12% | 53% | yes |
| Everyday: runs into something a photo showed | KCP9WZ9Y36A | Women's Single-Breasted Blazer | 28% | 29% | 36% | 25% | 40% | yes |
| Everyday: runs into something never told | KY8STPGFBB4 | Women's V-Neck Pullover Sweater | 27% | 25% | 30% | 21% | 44% | yes |
| Everyday: a false lead | KMAWCEY6XFT | Compact Soundbar, HDMI ARC | 11% | 10% | 12% | 9% | 7% | no |
| Everyday: runs into nothing and came back | K3YF4F74NBV | Women's Half-Zip Fleece Pullover | 36% | 34% | 20% | 29% | 22% | yes |
| Everyday: runs into nothing and was kept | KDXYT257H68 | Leather Conditioner and Detailing Set | 10% | 11% | 11% | 10% | 10% | no |
| All test orders: the customer told a fact while being denied a return | KQXB96J62N4 | Collagen Peptides, Unflavored, 20 oz | 3% | 5% | 17% | 5% | 6% | no |
