# Report: live-test

> **PROVISIONAL: 3,267 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 1,674 of 9,410 past orders.**

Made 2026-12-29 14:22 UTC from 3,267 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.094 to -0.068), n = 2,793 of 1,870 customers<br>What M1 can show is limited: 54 of these orders (1.9% (1.4% to 2.5%)) run into something the customer had told. Knowing all of that perfectly adds 0.015 (0.009 to 0.021) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.079 (-0.093 to -0.066), n = 2,793 of 1,870 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score +0.000 (-0.002 to +0.002), n = 2,793 of 1,870 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: +0.000 (-0.007 to +0.007). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.027 (-0.036 to -0.018), n = 2,793 of 1,870 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.5% (79.8% to 90.2%), n = 193<br>Google minus GBM, hard twins: right twins +7.8 (+1.0 to +14.5) points, n = 193<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 57.5%).<br>Hard pairs whose other customer told of something harmless here, 119: Google 82.3% (74.5% to 89.1%), GBM 76.5% (68.1% to 84.0%).<br>Hard pairs whose other customer told of something over, and said so, 40: Google 95.0% (83.5% to 100.0%), GBM 80.0% (65.2% to 92.5%).<br>Of these, an agent answered that it does not stand in the way (few), 24: Google 91.7% (74.2% to 100.0%), GBM 70.8% (50.8% to 87.5%).<br>Of these, an agent did not answer that it does not stand in the way (few), 16: Google 100.0% (80.6% to 100.0%), GBM 93.8% (71.7% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 34: Google 85.3% (69.9% to 97.1%), GBM 79.4% (63.2% to 91.2%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (2.9 to 4.0) points, n = 2,793 of 1,870 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+2.9 to +4.0) points, n = 2,793 of 1,870 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 71.0% (53.4% to 87.1%), n = 31<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 58.1% (40.8% to 74.2%), n = 31<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +12.9 (-1.8 to +29.0) points, n = 31<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 31 pairs: 71.0% (53.4% to 87.1%) with photos, 58.1% (40.8% to 74.2%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 18 pairs (few) remain without the 13 in which a customer's words describe another view than the picture: 72.2% (49.1% to 88.9%) with photos, 61.1% (38.6% to 83.3%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 36 hard pairs told by photo only: 75.0% (58.9% to 88.9%) with photos, 63.9% (47.2% to 77.8%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 56.9% (40.9% to 71.7%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.116 (-0.299 to 0.067), n = 44 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.002 to +0.004), n = 2,793 of 1,870 customers<br>The gain is too small to matter. |

## Everyday orders: 2,793, of 1,870 customers

Orders of one customer are alike, so they tell as much as 2,350 independent orders would about the true odds, and as 2,793 about what came back.

14.0% (12.8% to 15.3%) came back. Saying that of every order would give a log loss of 0.404 (0.382 to 0.428).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.834 (0.820 to 0.847) | 0.749 (0.723 to 0.774) | 0.355 (0.334 to 0.378) | 0.5 (0.3 to 1.0) | +0.4 (-0.1 to +0.8) |
| GBM | 0.843 (0.830 to 0.855) | 0.750 (0.724 to 0.775) | 0.354 (0.333 to 0.377) | 0.4 (0.3 to 0.9) | +0.2 (-0.2 to +0.7) |
| Google | 0.762 (0.744 to 0.780) | 0.728 (0.700 to 0.753) | 0.374 (0.353 to 0.395) | 3.5 (2.9 to 4.0) | +3.5 (+2.9 to +4.0) |
| GBM + Google | 0.843 (0.829 to 0.855) | 0.750 (0.723 to 0.775) | 0.356 (0.334 to 0.379) | 1.3 (0.9 to 1.8) | -0.8 (-1.2 to -0.4) |
| GBM, same formula without Google | 0.843 (0.830 to 0.855) | 0.750 (0.724 to 0.775) | 0.356 (0.334 to 0.379) | 1.1 (0.7 to 1.6) | -0.8 (-1.3 to -0.4) |
| GBM, tables only | 0.842 (0.828 to 0.855) | 0.747 (0.721 to 0.771) | 0.356 (0.335 to 0.379) | 0.7 (0.4 to 1.1) | +0.3 (-0.1 to +0.8) |
| GBM told the facts by hand | 0.846 (0.832 to 0.858) | 0.753 (0.727 to 0.778) | 0.353 (0.331 to 0.375) | 0.6 (0.3 to 1.0) | +0.2 (-0.2 to +0.7) |
| Google, tables only | 0.789 (0.773 to 0.805) | 0.737 (0.709 to 0.762) | 0.362 (0.341 to 0.385) | 1.2 (0.9 to 1.8) | +1.1 (+0.6 to +1.6) |
| Average of GBM and Google | 0.819 (0.803 to 0.833) | 0.743 (0.716 to 0.769) | 0.359 (0.339 to 0.380) | 1.8 (1.4 to 2.3) | +1.8 (+1.4 to +2.3) |
| The product's past return rate | 0.775 (0.757 to 0.792) | 0.728 (0.701 to 0.754) | 0.364 (0.342 to 0.387) | 0.2 (0.2 to 0.8) | +0.2 (-0.3 to +0.7) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.784 to 0.833) | 0.315 (0.294 to 0.338) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.013 to -0.005) | -0.001 (-0.005 to +0.004) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.071 (+0.058 to +0.085) | +0.021 (+0.007 to +0.036) | -0.019 (-0.027 to -0.011) |
| Regression minus GBM + Google | -0.009 (-0.014 to -0.004) | -0.001 (-0.006 to +0.005) | -0.001 (-0.004 to +0.002) |
| GBM minus Google | +0.081 (+0.068 to +0.094) | +0.022 (+0.009 to +0.036) | -0.019 (-0.027 to -0.012) |
| GBM minus GBM + Google | -0.000 (-0.002 to +0.002) | -0.000 (-0.002 to +0.002) | -0.002 (-0.003 to +0.001) |
| Google minus GBM + Google | -0.081 (-0.093 to -0.069) | -0.022 (-0.034 to -0.011) | +0.018 (+0.010 to +0.026) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.3% (14.1% to 16.7%) | 27.6% (26.1% to 29.3%) | 46.2% (44.5% to 48.2%) |
| GBM | 15.7% (14.5% to 17.1%) | 28.2% (26.6% to 29.9%) | 47.5% (45.6% to 49.2%) |
| Google | 13.7% (12.6% to 15.2%) | 25.6% (24.0% to 27.3%) | 43.9% (42.0% to 45.7%) |
| GBM + Google | 16.1% (14.9% to 17.5%) | 27.9% (26.5% to 29.9%) | 47.6% (45.8% to 49.3%) |
| GBM, same formula without Google | 15.7% (14.5% to 17.1%) | 28.2% (26.6% to 29.9%) | 47.5% (45.6% to 49.2%) |
| GBM, tables only | 15.4% (14.1% to 16.7%) | 27.4% (25.8% to 29.1%) | 46.9% (45.1% to 48.9%) |
| GBM told the facts by hand | 16.7% (15.3% to 18.1%) | 28.3% (26.9% to 30.1%) | 47.6% (45.8% to 49.3%) |
| Google, tables only | 14.9% (13.6% to 16.2%) | 26.1% (24.7% to 27.9%) | 44.4% (42.5% to 46.3%) |
| Average of GBM and Google | 15.1% (13.8% to 16.4%) | 26.6% (25.3% to 28.4%) | 46.4% (44.8% to 48.4%) |
| The product's past return rate | 13.0% (11.7% to 14.5%) | 23.9% (22.1% to 25.6%) | 42.9% (40.9% to 44.9%) |
| True odds (the ceiling) | 25.2% (24.3% to 26.1%) | 39.4% (38.1% to 40.6%) | 56.9% (55.7% to 58.2%) |

## Twin orders: 474, of 474 customers

27.2% (23.8% to 30.6%) came back. Saying that of every order would give a log loss of 0.585 (0.552 to 0.619).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.537 (0.476 to 0.591) | 0.604 (0.551 to 0.655) | 0.618 (0.556 to 0.681) | 8.2 (7.3 to 9.3) | -8.2 (-9.2 to -7.3) |
| GBM | 0.658 (0.607 to 0.702) | 0.641 (0.585 to 0.694) | 0.588 (0.530 to 0.648) | 6.9 (5.9 to 7.8) | -6.9 (-7.8 to -5.9) |
| Google | 0.620 (0.567 to 0.671) | 0.655 (0.600 to 0.709) | 0.637 (0.585 to 0.691) | 9.7 (8.3 to 11.9) | +9.3 (+7.1 to +11.4) |
| GBM + Google | 0.711 (0.663 to 0.752) | 0.660 (0.604 to 0.714) | 0.577 (0.521 to 0.634) | 7.3 (6.3 to 8.3) | -7.2 (-8.3 to -6.2) |
| GBM, same formula without Google | 0.658 (0.607 to 0.702) | 0.641 (0.585 to 0.694) | 0.596 (0.537 to 0.657) | 8.6 (7.6 to 9.6) | -8.6 (-9.6 to -7.6) |
| GBM, tables only | 0.543 (0.481 to 0.596) | 0.604 (0.551 to 0.656) | 0.620 (0.556 to 0.684) | 8.8 (7.9 to 9.8) | -8.8 (-9.8 to -7.9) |
| GBM told the facts by hand | 0.784 (0.747 to 0.816) | 0.691 (0.634 to 0.745) | 0.541 (0.495 to 0.589) | 1.7 (1.0 to 2.8) | -1.5 (-2.5 to -0.4) |
| Google, tables only | 0.539 (0.473 to 0.594) | 0.613 (0.561 to 0.666) | 0.610 (0.549 to 0.671) | 6.5 (5.8 to 7.8) | -6.5 (-7.6 to -5.5) |
| Average of GBM and Google | 0.676 (0.627 to 0.722) | 0.665 (0.611 to 0.720) | 0.558 (0.514 to 0.604) | 3.5 (2.6 to 5.0) | +1.2 (-0.2 to +2.6) |
| The product's past return rate | 0.486 (0.422 to 0.542) | 0.580 (0.529 to 0.631) | 0.630 (0.566 to 0.695) | 9.0 (8.0 to 10.0) | -9.0 (-10.0 to -8.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.788 (0.738 to 0.834) | 0.476 (0.429 to 0.526) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.121 (-0.148 to -0.096) | -0.037 (-0.060 to -0.015) | +0.030 (+0.017 to +0.043) |
| Regression minus Google | -0.083 (-0.148 to -0.019) | -0.051 (-0.111 to +0.008) | -0.018 (-0.089 to +0.049) |
| Regression minus GBM + Google | -0.174 (-0.208 to -0.144) | -0.056 (-0.086 to -0.027) | +0.041 (+0.026 to +0.057) |
| GBM minus Google | +0.038 (-0.015 to +0.092) | -0.015 (-0.068 to +0.036) | -0.049 (-0.111 to +0.011) |
| GBM minus GBM + Google | -0.053 (-0.066 to -0.041) | -0.019 (-0.031 to -0.007) | +0.011 (+0.004 to +0.019) |
| Google minus GBM + Google | -0.091 (-0.139 to -0.046) | -0.005 (-0.047 to +0.038) | +0.060 (+0.004 to +0.118) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.4% (8.7% to 11.2%) | 19.1% (16.5% to 21.1%) | 31.0% (28.8% to 34.1%) |
| GBM | 11.1% (9.6% to 12.1%) | 20.7% (18.5% to 22.9%) | 36.4% (33.5% to 39.0%) |
| Google | 7.2% (6.0% to 8.9%) | 16.4% (14.2% to 18.5%) | 29.7% (27.0% to 32.3%) |
| GBM + Google | 12.0% (10.7% to 13.1%) | 20.8% (19.1% to 22.8%) | 37.5% (34.6% to 39.8%) |
| GBM, same formula without Google | 11.1% (9.6% to 12.1%) | 20.7% (18.5% to 22.9%) | 36.4% (33.5% to 39.0%) |
| GBM, tables only | 9.7% (8.3% to 11.0%) | 18.8% (16.3% to 20.9%) | 31.7% (29.3% to 34.8%) |
| GBM told the facts by hand | 11.3% (10.2% to 12.9%) | 22.7% (21.0% to 24.5%) | 38.9% (36.9% to 41.5%) |
| Google, tables only | 8.9% (7.2% to 10.7%) | 18.0% (15.7% to 20.2%) | 33.1% (30.1% to 35.6%) |
| Average of GBM and Google | 11.8% (10.0% to 12.8%) | 19.1% (17.1% to 21.2%) | 32.8% (30.1% to 35.5%) |
| The product's past return rate | 9.2% (7.9% to 10.1%) | 16.4% (14.8% to 17.9%) | 30.5% (28.2% to 32.2%) |
| True odds (the ceiling) | 14.6% (13.8% to 15.3%) | 26.7% (25.4% to 28.0%) | 46.2% (44.4% to 47.9%) |

## Twins: 237 pairs, 193 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 193 | All pairs, 237 | The other customer told something that is no problem with this product, 119 | The other customer told only of something that is over, and said so, 40 | The other customer told only of somebody else's problem, 34 | The other customer told nothing on the subject, 44 |
|---|---|---|---|---|---|---|
| Regression | 57.5% (50.3% to 64.8%) | 54.9% (48.5% to 61.2%) | 57.1% (47.9% to 65.7%) | 62.5% (47.0% to 77.5%) | 52.9% (35.3% to 70.6%) | 43.2% (29.5% to 57.8%) |
| GBM | 77.7% (71.3% to 83.4%) | 73.0% (67.0% to 78.5%) | 76.5% (68.1% to 83.2%) | 80.0% (65.0% to 92.5%) | 79.4% (63.2% to 91.2%) | 52.3% (36.4% to 66.2%) |
| Google | 85.5% (79.8% to 90.2%) | 84.8% (79.7% to 89.5%) | 82.3% (74.5% to 89.9%) | 95.0% (83.5% to 100.0%) | 85.3% (69.9% to 97.1%) | 81.8% (68.0% to 93.2%) |
| GBM + Google | 85.5% (79.8% to 90.2%) | 83.5% (78.3% to 88.2%) | 82.3% (74.5% to 88.2%) | 87.5% (73.9% to 95.0%) | 94.1% (80.9% to 100.0%) | 75.0% (60.6% to 86.4%) |
| GBM, same formula without Google | 77.7% (71.3% to 83.4%) | 73.0% (67.0% to 78.5%) | 76.5% (68.1% to 83.2%) | 80.0% (65.0% to 92.5%) | 79.4% (63.2% to 91.2%) | 52.3% (36.4% to 66.2%) |
| GBM, tables only | 59.1% (52.0% to 66.3%) | 54.9% (48.5% to 61.2%) | 57.1% (47.9% to 65.7%) | 62.5% (47.0% to 77.5%) | 61.8% (44.1% to 76.5%) | 36.4% (22.7% to 51.1%) |
| GBM told the facts by hand | 93.3% (88.8% to 96.4%) | 92.0% (87.8% to 95.4%) | 98.3% (94.1% to 100.0%) | 75.0% (59.8% to 87.5%) | 97.1% (85.1% to 100.0%) | 86.4% (73.3% to 95.5%) |
| Google, tables only | 60.1% (53.1% to 66.8%) | 54.9% (48.5% to 61.1%) | 55.5% (46.2% to 64.1%) | 72.5% (57.2% to 85.0%) | 61.8% (45.0% to 76.5%) | 31.8% (18.2% to 46.6%) |
| Average of GBM and Google | 87.1% (81.6% to 91.7%) | 85.2% (80.2% to 89.5%) | 84.0% (76.4% to 90.8%) | 92.5% (80.1% to 100.0%) | 91.2% (77.0% to 100.0%) | 77.3% (63.0% to 88.6%) |
| The product's past return rate | 50.0% (43.0% to 57.0%) | 50.0% (43.7% to 56.3%) | 50.0% (41.2% to 58.8%) | 50.0% (35.2% to 64.8%) | 50.0% (34.1% to 65.9%) | 50.0% (35.8% to 64.2%) |
| True odds (the ceiling) | 97.4% (94.1% to 99.5%) | 97.5% (94.6% to 99.2%) | 97.5% (92.8% to 100.0%) | 100.0% (91.2% to 100.0%) | 94.1% (80.9% to 100.0%) | 97.7% (88.2% to 100.0%) |
| Google, no photos | 83.4% (77.5% to 88.6%) | 80.6% (75.1% to 85.7%) | 79.0% (70.8% to 86.6%) | 95.0% (83.5% to 100.0%) | 85.3% (69.9% to 97.1%) | 68.2% (53.4% to 81.8%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.3% (43.3% to 57.2%) | 50.4% (44.1% to 56.7%) |
| More returns refused | 49.7% (42.8% to 56.7%) | 49.8% (43.5% to 56.1%) |
| More text by the customer, clearly above 50% | 57.5% (50.3% to 64.8%) | 56.3% (50.0% to 62.7%) |
| More conversations | 53.1% (46.1% to 60.0%) | 51.9% (45.6% to 58.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 54 | 0.71 (0.50 to 0.84) | 0.78 (0.59 to 0.88) | 0.36 (0.08 to 0.59) | 0.76 (0.57 to 0.87) |
| Runs into something told in words only | 48 | 0.70 (0.45 to 0.85) | 0.76 (0.51 to 0.88) | 0.31 (0.01 to 0.54) | 0.73 (0.48 to 0.86) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 5 | 0.70 | 0.90 | 0.70 | 0.90 |
| Runs into something never told | 69 | 0.70 (0.55 to 0.82) | 0.70 (0.54 to 0.82) | 0.69 (0.53 to 0.80) | 0.72 (0.56 to 0.83) |
| Runs into nothing | 2,670 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.85) | 0.75 (0.73 to 0.77) | 0.84 (0.82 to 0.85) |
| False lead: told, but said to be over, or no problem here | 246 | 0.88 (0.84 to 0.91) | 0.87 (0.82 to 0.91) | 0.74 (0.65 to 0.80) | 0.87 (0.82 to 0.90) |
| Last contact by email | 997 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.77 (0.74 to 0.79) | 0.85 (0.82 to 0.86) |
| Last contact by chat | 673 | 0.80 (0.77 to 0.84) | 0.81 (0.77 to 0.84) | 0.74 (0.69 to 0.78) | 0.81 (0.77 to 0.84) |
| Last contact by phone | 1,123 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.74 to 0.80) | 0.86 (0.84 to 0.87) |
| 1 conversation | 464 | 0.78 (0.74 to 0.82) | 0.80 (0.76 to 0.83) | 0.75 (0.71 to 0.79) | 0.80 (0.76 to 0.83) |
| 2 or 3 conversations | 762 | 0.83 (0.81 to 0.86) | 0.84 (0.81 to 0.86) | 0.78 (0.74 to 0.81) | 0.84 (0.81 to 0.86) |
| 4 to 7 conversations | 789 | 0.83 (0.80 to 0.85) | 0.84 (0.81 to 0.86) | 0.75 (0.71 to 0.78) | 0.84 (0.81 to 0.86) |
| 8 or more conversations | 778 | 0.87 (0.85 to 0.89) | 0.88 (0.86 to 0.90) | 0.78 (0.75 to 0.81) | 0.88 (0.86 to 0.90) |
| Was denied a return before | 537 | 0.83 (0.80 to 0.87) | 0.84 (0.80 to 0.87) | 0.73 (0.68 to 0.77) | 0.83 (0.80 to 0.87) |
| Told the shop a fact while being denied a return (few) | 6 | 0.60 | 0.89 | 0.77 | 0.94 |
| Never denied a return | 2,256 | 0.83 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.83 to 0.86) |
| Had an approved return that was never sent | 578 | 0.83 (0.80 to 0.86) | 0.84 (0.81 to 0.87) | 0.77 (0.73 to 0.80) | 0.84 (0.81 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 4 | 0.40 | 0.40 | 0.40 | 0.40 |
| No approved return left unsent | 2,215 | 0.83 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.85) |
| Customer for less than a year | 350 | 0.76 (0.70 to 0.80) | 0.76 (0.70 to 0.81) | 0.68 (0.61 to 0.74) | 0.76 (0.70 to 0.81) |
| Customer for a year or more | 2,443 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.86) |
| On sale for less than 3 months | 159 | 0.77 (0.68 to 0.84) | 0.78 (0.70 to 0.85) | 0.65 (0.56 to 0.74) | 0.78 (0.69 to 0.84) |
| On sale for 3 months or more | 2,634 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| No photo in any conversation | 1,716 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.85) |
| At least one photo | 1,077 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.73 to 0.79) | 0.86 (0.84 to 0.88) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 221 | 78.3% (72.4% to 83.7%) | 177 | 89.3% (83.8% to 93.8%) | 81.9% (75.6% to 87.6%) |
| told by photo only | 53 | 37.7% (24.5% to 51.2%) | 52 | 71.2% (57.7% to 82.7%) | 42.3% (28.8% to 55.8%) |
| told in words and by photo (few) | 13 | 61.5% (30.8% to 84.6%) | 8 | 75.0% | 75.0% |
| never told | 66 | 3.0% (0.0% to 10.4%) | 0 | - | - |
| told less than 3 months ago (few) | 19 | 68.4% (46.0% to 89.5%) | 6 | 100.0% | 66.7% |
| told 3 to 12 months ago | 64 | 75.0% (63.2% to 85.9%) | 52 | 92.3% (81.8% to 98.1%) | 65.4% (51.8% to 76.9%) |
| told 1 to 2 years ago | 59 | 67.8% (55.1% to 79.7%) | 48 | 79.2% (65.7% to 89.6%) | 87.5% (75.3% to 95.8%) |
| told more than 2 years ago | 145 | 69.0% (61.0% to 77.1%) | 131 | 83.2% (75.9% to 89.3%) | 71.0% (62.7% to 78.6%) |
| told by email | 110 | 66.4% (57.1% to 74.6%) | 92 | 82.6% (73.6% to 90.2%) | 67.4% (57.3% to 77.2%) |
| told by chat | 82 | 67.1% (56.3% to 77.1%) | 67 | 80.6% (69.6% to 89.5%) | 67.2% (55.2% to 77.6%) |
| told by phone | 95 | 76.8% (67.4% to 85.3%) | 78 | 91.0% (82.6% to 96.2%) | 84.6% (75.0% to 92.3%) |
| told no fact while being denied a return | 275 | 69.8% (64.1% to 75.5%) | 225 | 85.8% (80.6% to 90.2%) | 72.0% (65.8% to 77.5%) |
| told a fact while being denied a return (few) | 12 | 75.0% (46.8% to 91.9%) | 12 | 66.7% (39.1% to 91.7%) | 91.7% (64.6% to 100.0%) |
| told no fact about a return approved but never sent | 284 | 70.1% (64.3% to 75.3%) | 236 | 84.8% (79.6% to 89.4%) | 72.9% (66.9% to 78.4%) |
| told a fact about a return approved but never sent (few) | 3 | 66.7% | 1 | 100.0% | 100.0% |
| 1 conversation | 48 | 70.8% (56.2% to 83.3%) | 42 | 85.7% (72.2% to 95.2%) | 76.2% (61.5% to 88.1%) |
| 2 or 3 conversations | 92 | 72.8% (63.0% to 82.6%) | 81 | 82.7% (73.0% to 90.1%) | 70.4% (59.7% to 80.3%) |
| 4 to 7 conversations | 87 | 70.1% (59.8% to 79.3%) | 74 | 85.1% (75.3% to 93.2%) | 82.4% (72.2% to 90.5%) |
| 8 or more conversations | 60 | 65.0% (52.2% to 76.7%) | 40 | 87.5% (73.9% to 97.5%) | 57.5% (42.2% to 72.5%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 23 | 56.5% (36.8% to 78.3%) | 18 | 77.8% (54.8% to 94.4%) | 66.7% (43.8% to 88.9%) | 13 | 0.0% (0.0% to 22.8%) |
| orders_to_compare (few) | 20 | 5.0% (0.0% to 23.6%) | 12 | 83.3% (55.2% to 100.0%) | 83.3% (55.2% to 100.0%) | 48 | 2.1% (0.0% to 10.9%) |
| iphone_home (few) | 18 | 88.9% (67.2% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 93.8% (71.7% to 100.0%) | 26 | 0.0% (0.0% to 12.9%) |
| petite (few) | 18 | 38.9% (16.7% to 61.4%) | 14 | 78.6% (52.4% to 100.0%) | 64.3% (35.7% to 85.7%) | 24 | 8.3% (0.0% to 25.9%) |
| hates_assembly (few) | 15 | 46.7% (20.0% to 73.3%) | 14 | 71.4% (42.9% to 92.9%) | 57.1% (28.6% to 78.6%) | 2 | 0.0% |
| wide_feet (few) | 14 | 100.0% (78.5% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 80.0% (49.0% to 100.0%) | 12 | 8.3% (0.0% to 35.6%) |
| no_apps (few) | 12 | 100.0% (75.8% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 91.7% (64.6% to 100.0%) | 6 | 0.0% |
| wool_itch (few) | 12 | 100.0% (75.8% to 100.0%) | 9 | 88.9% | 66.7% | 21 | 0.0% (0.0% to 15.5%) |
| android_home (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 100.0% (72.2% to 100.0%) | 18 | 0.0% (0.0% to 17.6%) |
| vegan (few) | 11 | 100.0% (74.1% to 100.0%) | 7 | 100.0% | 100.0% | 17 | 17.6% (0.0% to 41.0%) |
| hates_synthetics (few) | 9 | 66.7% | 6 | 83.3% | 83.3% | 38 | 5.3% (0.0% to 17.4%) |
| helps_parent (few) | 9 | 11.1% | 7 | 57.1% | 28.6% | 17 | 0.0% (0.0% to 19.4%) |
| low_sugar (few) | 8 | 75.0% | 5 | 100.0% | 60.0% | 8 | 0.0% |
| sleeps_hot (few) | 8 | 100.0% | 7 | 100.0% | 100.0% | 3 | 33.3% |
| tiny_counter (few) | 8 | 87.5% | 8 | 87.5% | 62.5% | 13 | 0.0% (0.0% to 22.8%) |
| between_sizes (few) | 7 | 71.4% | 5 | 80.0% | 60.0% | 26 | 15.4% (3.7% to 33.5%) |
| nickel_allergy (few) | 7 | 100.0% | 6 | 83.3% | 50.0% | 5 | 0.0% |
| induction_hob (few) | 6 | 100.0% | 6 | 100.0% | 66.7% | 7 | 0.0% |
| no_plastic_food (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| small_hands (few) | 6 | 66.7% | 6 | 66.7% | 66.7% | 3 | 0.0% |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 5 | 0.0% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 8 | 0.0% |
| no_outdoor_space (few) | 5 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| one_event (few) | 5 | 0.0% | 5 | 80.0% | 60.0% | 9 | 0.0% |
| partner_vetoes (few) | 5 | 80.0% | 4 | 100.0% | 50.0% | 16 | 0.0% (0.0% to 20.4%) |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 6 | 0.0% |
| gluten_free (few) | 4 | 100.0% | 3 | 100.0% | 66.7% | 6 | 0.0% |
| no_drilling (few) | 4 | 100.0% | 4 | 100.0% | 50.0% | 8 | 0.0% |
| fragrance_sensitive (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 9 | 0.0% |
| heavy_chewer (few) | 3 | 66.7% | 3 | 100.0% | 33.3% | 6 | 16.7% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 6 | 0.0% |
| old_wiring (few) | 3 | 0.0% | 3 | 66.7% | 33.3% | 2 | 0.0% |
| small_apartment (few) | 3 | 66.7% | 3 | 100.0% | 100.0% | 7 | 14.3% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 3 | 33.3% |
| picky_cat (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 7 | 14.3% |
| weak_wifi (few) | 2 | 100.0% | 2 | 50.0% | 100.0% | 0 | - |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 10 | 0.0% (0.0% to 27.8%) |
| no_caffeine (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 4 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 4 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 2,672 | 50 | 0.956 (0.925 to 0.980) | 64.0% (50.0% to 76.9%) | 1.1% (0.7% to 1.5%) |
| twins | 474 | 237 | 0.918 (0.892 to 0.942) | 71.3% (65.2% to 76.8%) | 2.9% (1.3% to 6.0%) |

### What the photos add

Everyday orders with a photo in view, 1,076: ranking score 0.766 (0.735 to 0.794) with photos, 0.779 (0.750 to 0.806) without, difference -0.013 (-0.023 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 177 | 89.3% (83.8% to 93.8%) | 89.3% (83.8% to 93.8%) | +0.0 (-1.7 to +1.7) |
| told by photo only | 52 | 71.2% (57.7% to 82.7%) | 51.9% (38.5% to 65.4%) | +19.2 (+7.1 to +30.8) |
| told in words and by photo (few) | 8 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 74 | 44 | -0.12 (-0.30 to +0.07) | -0.02 (-0.17 to +0.13) | -0.07 (-0.21 to +0.07) |
| twins, over or somebody else's, against all others | 74 | 163 | -0.24 (-0.39 to -0.08) | -0.08 (-0.20 to +0.04) | -0.13 (-0.25 to -0.01) |
| twins, over | 40 | 44 | -0.16 (-0.38 to +0.05) | +0.02 (-0.15 to +0.17) | -0.08 (-0.23 to +0.06) |
| twins, somebody else's | 34 | 44 | -0.07 (-0.30 to +0.16) | -0.05 (-0.24 to +0.15) | -0.06 (-0.25 to +0.14) |
| twins, no problem with this product | 119 | 44 | +0.14 (-0.04 to +0.33) | +0.07 (-0.08 to +0.22) | +0.06 (-0.09 to +0.22) |
| everyday, any | 227 | 2329 | +0.11 (+0.01 to +0.21) | +0.03 (-0.04 to +0.10) | +0.02 (-0.06 to +0.09) |
| everyday, over | 6 | 2329 | -0.18 (-1.09 to +0.53) | +0.07 (-0.43 to +0.50) | -0.07 (-0.53 to +0.32) |
| everyday, no problem with this product | 222 | 2329 | +0.11 (+0.01 to +0.22) | +0.02 (-0.05 to +0.10) | +0.02 (-0.06 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 3,269 | 0 | 0 | 22,783,732 | 5,304 | 41,484 | 0.64 |
| test | tables | 3,267 | 0 | 0 | 13,652,646 | 3,270 | 24,889 | 0.48 |
| test | no_photos | 1,256 | 0 | 0 | 11,449,275 | 7,795 | 39,844 | 0.58 |
| past | messy | 1,674 | 0 | 0 | 7,207,308 | 3,182 | 27,240 | 0.52 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K4DC59VPDSV | Women's Wide-Leg Trousers, Pressed Crease | 24% | 27% | 52% | 29% | 66% | yes |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 27% | 71% | yes |
| Twins: told something that is no problem with this product | KZ75P7SPM5T | Women's Narrow-Width Lace-Up Oxfords | 31% | 27% | 22% | 23% | 10% | no |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 16% | 26% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 16% | 7% | no |
| Everyday: runs into something told in words | KPP2RFW93J5 | Expedition Down Parka, 800 Fill | 21% | 27% | 43% | 26% | 46% | no |
| Everyday: runs into something a photo showed | KCJYYG6G93F | Plastic Food Container Set, 40 Pieces | 10% | 14% | 15% | 14% | 23% | no |
| Everyday: runs into something never told | KY8STPGFBB4 | Women's V-Neck Pullover Sweater | 27% | 25% | 30% | 21% | 44% | yes |
| Everyday: a false lead | KEN9X63HSN3 | Rice Cooker, 6 Cup | 9% | 10% | 12% | 10% | 6% | no |
| Everyday: runs into nothing and came back | K228Z9WGR6P | Double-Six Domino Set in Tin | 13% | 14% | 19% | 13% | 20% | yes |
| Everyday: runs into nothing and was kept | KG7H8PVKQSG | Kids' Insulated Winter Jacket | 8% | 8% | 11% | 8% | 6% | no |
| All test orders: the customer told a fact while being denied a return | KDF22MQZGE9 | Women's Crewneck T-Shirt, 2-Pack | 18% | 25% | 18% | 22% | 32% | no |
