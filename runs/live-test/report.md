# Report: live-test

> **PROVISIONAL: 2,980 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 1,511 of 9,410 past orders.**

Made 2026-12-29 12:17 UTC from 2,980 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.077 (-0.091 to -0.064), n = 2,554 of 1,761 customers<br>What M1 can show is limited: 45 of these orders (1.8% (1.3% to 2.4%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.008 to 0.020) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.076 (-0.092 to -0.062), n = 2,554 of 1,761 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.002 (-0.004 to -0.000), n = 2,554 of 1,761 customers<br>With doubt about the formula's weights: -0.002 (-0.013 to +0.009). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.033 to -0.014), n = 2,554 of 1,761 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.8% (81.0% to 91.4%), n = 174<br>Google minus GBM, hard twins: right twins +7.5 (+0.7 to +14.4) points, n = 174<br>Hard pairs whose other customer told of something harmless here, 105: Google 84.8% (76.7% to 91.4%), GBM 78.1% (69.3% to 85.7%).<br>Hard pairs whose other customer told of something over, and said so, 37: Google 94.6% (82.3% to 100.0%), GBM 81.1% (65.8% to 91.9%).<br>Of these, an agent answered that it does not stand in the way (few), 22: Google 90.9% (72.2% to 100.0%), GBM 72.7% (51.8% to 90.9%).<br>Of these, an agent did not answer that it does not stand in the way (few), 15: Google 100.0% (79.6% to 100.0%), GBM 93.3% (70.2% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 32: Google 84.4% (68.2% to 96.9%), GBM 81.2% (64.7% to 93.8%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (2.9 to 4.0) points, n = 2,554 of 1,761 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+2.9 to +4.0) points, n = 2,554 of 1,761 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 73.3% (55.5% to 86.7%), n = 30<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 60.0% (42.3% to 76.7%), n = 30<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +13.3 (-1.9 to +30.0) points, n = 30<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 30 pairs: 73.3% (55.5% to 86.7%) with photos, 60.0% (42.3% to 76.7%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 17 pairs (few) remain without the 13 in which a customer's words describe another view than the picture: 76.5% (52.7% to 94.1%) with photos, 64.7% (41.2% to 88.2%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 34 hard pairs told by photo only: 76.5% (60.0% to 88.2%) with photos, 64.7% (47.1% to 79.4%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.9% (39.5% to 71.1%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.044 (-0.225 to 0.127), n = 39 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.003 to +0.004), n = 2,554 of 1,761 customers<br>The gain is too small to matter. |

## Everyday orders: 2,554, of 1,761 customers

Orders of one customer are alike, so they tell as much as 2,199 independent orders would about the true odds, and as 2,554 about what came back.

13.7% (12.4% to 15.1%) came back. Saying that of every order would give a log loss of 0.400 (0.376 to 0.424).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.833 (0.819 to 0.847) | 0.740 (0.714 to 0.766) | 0.355 (0.333 to 0.377) | 0.4 (0.3 to 0.9) | +0.4 (-0.0 to +0.9) |
| GBM | 0.842 (0.829 to 0.855) | 0.741 (0.714 to 0.767) | 0.354 (0.332 to 0.377) | 0.4 (0.3 to 0.9) | +0.3 (-0.1 to +0.8) |
| Google | 0.765 (0.745 to 0.784) | 0.719 (0.693 to 0.747) | 0.374 (0.352 to 0.395) | 3.4 (2.9 to 4.0) | +3.4 (+2.9 to +4.0) |
| GBM + Google | 0.840 (0.826 to 0.854) | 0.740 (0.713 to 0.767) | 0.355 (0.333 to 0.378) | 1.0 (0.6 to 1.4) | -0.6 (-1.0 to -0.1) |
| GBM, same formula without Google | 0.842 (0.829 to 0.855) | 0.741 (0.714 to 0.767) | 0.355 (0.333 to 0.378) | 1.0 (0.6 to 1.5) | -0.7 (-1.2 to -0.3) |
| GBM, tables only | 0.842 (0.828 to 0.855) | 0.738 (0.712 to 0.764) | 0.356 (0.334 to 0.378) | 0.6 (0.4 to 1.1) | +0.4 (-0.0 to +0.9) |
| GBM told the facts by hand | 0.846 (0.832 to 0.859) | 0.744 (0.718 to 0.770) | 0.353 (0.331 to 0.375) | 0.5 (0.3 to 1.0) | +0.2 (-0.2 to +0.7) |
| Google, tables only | 0.789 (0.772 to 0.806) | 0.728 (0.701 to 0.754) | 0.363 (0.341 to 0.385) | 1.3 (1.0 to 1.9) | +1.2 (+0.7 to +1.7) |
| Average of GBM and Google | 0.820 (0.804 to 0.835) | 0.734 (0.709 to 0.761) | 0.359 (0.338 to 0.381) | 1.9 (1.4 to 2.4) | +1.9 (+1.4 to +2.4) |
| The product's past return rate | 0.773 (0.756 to 0.791) | 0.720 (0.692 to 0.747) | 0.363 (0.341 to 0.387) | 0.4 (0.3 to 1.0) | +0.3 (-0.2 to +0.8) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.801 (0.775 to 0.826) | 0.317 (0.294 to 0.340) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.014 to -0.005) | -0.001 (-0.006 to +0.005) | +0.001 (-0.002 to +0.003) |
| Regression minus Google | +0.068 (+0.053 to +0.083) | +0.021 (+0.005 to +0.036) | -0.019 (-0.027 to -0.011) |
| Regression minus GBM + Google | -0.007 (-0.013 to -0.002) | -0.000 (-0.006 to +0.006) | -0.000 (-0.003 to +0.003) |
| GBM minus Google | +0.077 (+0.064 to +0.091) | +0.021 (+0.008 to +0.035) | -0.019 (-0.028 to -0.011) |
| GBM minus GBM + Google | +0.002 (+0.000 to +0.004) | +0.001 (-0.002 to +0.003) | -0.001 (-0.003 to +0.001) |
| Google minus GBM + Google | -0.075 (-0.089 to -0.062) | -0.021 (-0.035 to -0.007) | +0.018 (+0.010 to +0.028) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.2% (14.0% to 16.6%) | 27.6% (26.0% to 29.4%) | 45.6% (43.8% to 47.6%) |
| GBM | 15.5% (14.4% to 17.0%) | 27.9% (26.1% to 29.5%) | 46.8% (45.1% to 48.7%) |
| Google | 13.8% (12.4% to 15.0%) | 25.2% (23.7% to 27.1%) | 43.7% (41.5% to 45.5%) |
| GBM + Google | 15.7% (14.3% to 17.1%) | 28.0% (26.1% to 29.7%) | 47.1% (45.2% to 48.8%) |
| GBM, same formula without Google | 15.5% (14.4% to 17.0%) | 27.9% (26.1% to 29.5%) | 46.8% (45.1% to 48.7%) |
| GBM, tables only | 15.4% (14.1% to 16.7%) | 27.1% (25.5% to 28.9%) | 46.1% (44.4% to 48.2%) |
| GBM told the facts by hand | 16.4% (15.0% to 17.9%) | 28.0% (26.3% to 29.8%) | 47.1% (45.3% to 48.9%) |
| Google, tables only | 14.7% (13.4% to 16.0%) | 25.8% (24.3% to 27.6%) | 43.9% (41.9% to 45.9%) |
| Average of GBM and Google | 14.8% (13.5% to 16.2%) | 26.8% (25.0% to 28.3%) | 45.9% (44.1% to 47.9%) |
| The product's past return rate | 12.6% (11.2% to 14.2%) | 23.6% (21.6% to 25.0%) | 42.1% (40.0% to 44.1%) |
| True odds (the ceiling) | 25.0% (24.0% to 25.9%) | 38.9% (37.7% to 40.2%) | 56.5% (55.1% to 57.6%) |

## Twin orders: 426, of 426 customers

27.0% (23.5% to 30.8%) came back. Saying that of every order would give a log loss of 0.583 (0.548 to 0.621).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.543 (0.481 to 0.602) | 0.609 (0.553 to 0.660) | 0.613 (0.553 to 0.680) | 8.4 (7.3 to 9.5) | -8.4 (-9.4 to -7.3) |
| GBM | 0.661 (0.608 to 0.709) | 0.644 (0.586 to 0.699) | 0.583 (0.527 to 0.647) | 6.9 (5.8 to 7.9) | -6.9 (-7.9 to -5.8) |
| Google | 0.624 (0.572 to 0.676) | 0.656 (0.601 to 0.713) | 0.639 (0.584 to 0.696) | 10.1 (8.5 to 12.3) | +9.7 (+7.4 to +11.9) |
| GBM + Google | 0.701 (0.651 to 0.745) | 0.655 (0.597 to 0.710) | 0.576 (0.521 to 0.639) | 7.2 (6.2 to 8.3) | -7.2 (-8.2 to -6.1) |
| GBM, same formula without Google | 0.661 (0.608 to 0.709) | 0.644 (0.586 to 0.699) | 0.591 (0.533 to 0.655) | 8.6 (7.5 to 9.6) | -8.6 (-9.6 to -7.5) |
| GBM, tables only | 0.546 (0.484 to 0.604) | 0.610 (0.554 to 0.663) | 0.613 (0.551 to 0.681) | 8.9 (7.8 to 9.9) | -8.9 (-9.9 to -7.8) |
| GBM told the facts by hand | 0.783 (0.745 to 0.817) | 0.691 (0.631 to 0.746) | 0.539 (0.492 to 0.592) | 1.7 (1.1 to 3.0) | -1.4 (-2.5 to -0.2) |
| Google, tables only | 0.551 (0.490 to 0.609) | 0.622 (0.565 to 0.678) | 0.602 (0.543 to 0.667) | 6.7 (5.7 to 7.9) | -6.7 (-7.8 to -5.5) |
| Average of GBM and Google | 0.681 (0.631 to 0.728) | 0.669 (0.614 to 0.727) | 0.555 (0.512 to 0.603) | 3.2 (2.4 to 4.9) | +1.4 (-0.1 to +2.9) |
| The product's past return rate | 0.486 (0.422 to 0.545) | 0.584 (0.531 to 0.634) | 0.626 (0.564 to 0.695) | 9.0 (7.9 to 10.1) | -9.0 (-10.1 to -7.9) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.787 (0.734 to 0.836) | 0.474 (0.425 to 0.529) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.118 (-0.150 to -0.090) | -0.036 (-0.060 to -0.011) | +0.029 (+0.017 to +0.044) |
| Regression minus Google | -0.081 (-0.152 to -0.013) | -0.048 (-0.109 to +0.013) | -0.026 (-0.097 to +0.052) |
| Regression minus GBM + Google | -0.158 (-0.196 to -0.127) | -0.046 (-0.075 to -0.018) | +0.037 (+0.022 to +0.053) |
| GBM minus Google | +0.037 (-0.022 to +0.096) | -0.012 (-0.066 to +0.041) | -0.056 (-0.119 to +0.017) |
| GBM minus GBM + Google | -0.040 (-0.051 to -0.030) | -0.011 (-0.020 to -0.003) | +0.007 (+0.002 to +0.013) |
| Google minus GBM + Google | -0.077 (-0.137 to -0.021) | +0.001 (-0.050 to +0.053) | +0.063 (-0.007 to +0.125) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.4% (8.9% to 11.3%) | 19.4% (16.5% to 21.4%) | 31.4% (29.0% to 34.7%) |
| GBM | 10.9% (9.8% to 12.3%) | 21.2% (19.1% to 23.0%) | 36.5% (33.5% to 39.3%) |
| Google | 7.4% (6.0% to 9.2%) | 16.8% (14.4% to 19.1%) | 30.1% (27.4% to 33.1%) |
| GBM + Google | 12.0% (10.5% to 13.1%) | 21.2% (19.4% to 23.1%) | 37.3% (34.6% to 40.0%) |
| GBM, same formula without Google | 10.9% (9.8% to 12.3%) | 21.2% (19.1% to 23.0%) | 36.5% (33.5% to 39.3%) |
| GBM, tables only | 9.9% (8.4% to 11.2%) | 19.4% (16.5% to 21.6%) | 32.3% (29.6% to 35.3%) |
| GBM told the facts by hand | 11.5% (10.2% to 12.8%) | 22.6% (20.6% to 24.5%) | 39.1% (36.8% to 41.8%) |
| Google, tables only | 9.6% (7.9% to 11.1%) | 18.3% (16.1% to 20.8%) | 33.5% (30.5% to 36.3%) |
| Average of GBM and Google | 11.9% (10.3% to 13.0%) | 20.0% (17.8% to 22.1%) | 33.3% (30.8% to 36.4%) |
| The product's past return rate | 9.1% (7.9% to 10.2%) | 16.4% (14.6% to 17.9%) | 30.8% (28.2% to 32.5%) |
| True odds (the ceiling) | 14.6% (13.8% to 15.4%) | 26.9% (25.4% to 28.2%) | 46.3% (44.4% to 48.1%) |

## Twins: 213 pairs, 174 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 174 | All pairs, 213 | The other customer told something that is no problem with this product, 105 | The other customer told only of something that is over, and said so, 37 | The other customer told only of somebody else's problem, 32 | The other customer told nothing on the subject, 39 |
|---|---|---|---|---|---|---|
| Regression | 59.2% (51.1% to 66.2%) | 55.9% (48.8% to 62.4%) | 59.1% (49.5% to 68.6%) | 64.9% (48.6% to 81.1%) | 53.1% (36.4% to 69.1%) | 41.0% (25.6% to 56.6%) |
| GBM | 79.3% (72.7% to 85.1%) | 74.2% (67.9% to 79.8%) | 78.1% (69.3% to 85.7%) | 81.1% (65.8% to 91.9%) | 81.2% (64.7% to 93.8%) | 51.3% (36.2% to 66.7%) |
| Google | 86.8% (81.0% to 91.4%) | 85.9% (80.6% to 90.1%) | 84.8% (76.7% to 91.4%) | 94.6% (82.3% to 100.0%) | 84.4% (68.2% to 96.9%) | 82.0% (67.3% to 92.3%) |
| GBM + Google | 85.1% (79.0% to 90.2%) | 82.6% (77.0% to 87.3%) | 84.8% (76.7% to 91.4%) | 83.8% (68.9% to 94.6%) | 87.5% (71.9% to 96.9%) | 71.8% (56.2% to 84.6%) |
| GBM, same formula without Google | 79.3% (72.7% to 85.1%) | 74.2% (67.9% to 79.8%) | 78.1% (69.3% to 85.7%) | 81.1% (65.8% to 91.9%) | 81.2% (64.7% to 93.8%) | 51.3% (36.2% to 66.7%) |
| GBM, tables only | 60.9% (53.4% to 67.9%) | 56.3% (49.6% to 62.9%) | 59.1% (49.5% to 68.6%) | 64.9% (48.6% to 81.1%) | 62.5% (45.2% to 78.1%) | 35.9% (20.5% to 51.6%) |
| GBM told the facts by hand | 93.1% (88.3% to 96.5%) | 91.5% (87.0% to 95.3%) | 98.1% (93.3% to 100.0%) | 75.7% (59.9% to 89.2%) | 96.9% (84.3% to 100.0%) | 84.6% (70.3% to 94.9%) |
| Google, tables only | 62.1% (54.7% to 69.0%) | 56.8% (50.1% to 63.4%) | 57.1% (47.6% to 66.7%) | 75.7% (59.9% to 89.2%) | 62.5% (45.2% to 78.1%) | 33.3% (20.5% to 49.0%) |
| Average of GBM and Google | 88.5% (82.9% to 93.1%) | 86.4% (81.1% to 90.6%) | 86.7% (78.9% to 92.4%) | 91.9% (78.7% to 100.0%) | 90.6% (75.8% to 100.0%) | 76.9% (61.7% to 89.7%) |
| The product's past return rate | 50.0% (42.6% to 57.4%) | 50.0% (43.4% to 56.6%) | 50.0% (40.6% to 59.4%) | 50.0% (34.7% to 65.3%) | 50.0% (33.6% to 66.4%) | 50.0% (35.0% to 65.0%) |
| True odds (the ceiling) | 97.7% (94.2% to 99.4%) | 97.7% (94.6% to 99.5%) | 97.1% (91.9% to 100.0%) | 100.0% (90.6% to 100.0%) | 96.9% (84.3% to 100.0%) | 97.4% (86.8% to 100.0%) |
| Google, no photos | 84.5% (78.4% to 89.7%) | 82.2% (76.5% to 86.9%) | 81.0% (72.4% to 88.6%) | 94.6% (82.3% to 100.0%) | 84.4% (68.2% to 96.9%) | 71.8% (56.2% to 84.6%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.3% (42.9% to 57.6%) | 50.2% (43.6% to 56.9%) |
| More returns refused | 49.7% (42.4% to 57.1%) | 49.8% (43.1% to 56.4%) |
| More text by the customer | 56.9% (49.5% to 64.4%) | 55.2% (48.4% to 62.0%) |
| More conversations | 52.6% (45.2% to 59.9%) | 51.2% (44.5% to 57.8%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 45 | 0.72 (0.48 to 0.85) | 0.75 (0.53 to 0.88) | 0.37 (0.07 to 0.62) | 0.77 (0.56 to 0.89) |
| Runs into something told in words only | 39 | 0.71 (0.44 to 0.87) | 0.73 (0.47 to 0.87) | 0.32 (-0.01 to 0.60) | 0.73 (0.45 to 0.87) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 5 | 0.70 | 0.90 | 0.70 | 1.00 |
| Runs into something never told | 61 | 0.70 (0.51 to 0.83) | 0.70 (0.52 to 0.83) | 0.67 (0.48 to 0.80) | 0.71 (0.53 to 0.83) |
| Runs into nothing | 2,448 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 225 | 0.88 (0.84 to 0.92) | 0.87 (0.82 to 0.91) | 0.75 (0.68 to 0.82) | 0.87 (0.82 to 0.91) |
| Last contact by email | 909 | 0.83 (0.81 to 0.85) | 0.85 (0.82 to 0.86) | 0.77 (0.74 to 0.80) | 0.84 (0.82 to 0.86) |
| Last contact by chat | 613 | 0.80 (0.76 to 0.84) | 0.81 (0.77 to 0.84) | 0.73 (0.69 to 0.77) | 0.80 (0.77 to 0.84) |
| Last contact by phone | 1,032 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.78 (0.74 to 0.80) | 0.86 (0.84 to 0.87) |
| 1 conversation | 419 | 0.78 (0.74 to 0.82) | 0.80 (0.76 to 0.83) | 0.76 (0.71 to 0.80) | 0.80 (0.76 to 0.83) |
| 2 or 3 conversations | 709 | 0.84 (0.81 to 0.86) | 0.84 (0.81 to 0.87) | 0.78 (0.75 to 0.81) | 0.84 (0.81 to 0.86) |
| 4 to 7 conversations | 730 | 0.82 (0.79 to 0.85) | 0.83 (0.81 to 0.86) | 0.75 (0.71 to 0.78) | 0.83 (0.80 to 0.86) |
| 8 or more conversations | 696 | 0.87 (0.85 to 0.89) | 0.88 (0.86 to 0.90) | 0.78 (0.74 to 0.81) | 0.88 (0.86 to 0.90) |
| Was denied a return before | 492 | 0.83 (0.79 to 0.86) | 0.83 (0.79 to 0.86) | 0.72 (0.67 to 0.77) | 0.83 (0.79 to 0.86) |
| Told the shop a fact while being denied a return (few) | 6 | 0.60 | 0.89 | 0.77 | 0.89 |
| Never denied a return | 2,062 | 0.83 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.78 (0.75 to 0.79) | 0.84 (0.83 to 0.86) |
| Had an approved return that was never sent | 527 | 0.83 (0.79 to 0.86) | 0.84 (0.81 to 0.87) | 0.77 (0.73 to 0.81) | 0.84 (0.81 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 3 | 1.00 | 1.00 | 1.00 | 1.00 |
| No approved return left unsent | 2,027 | 0.83 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.74 to 0.79) | 0.84 (0.82 to 0.85) |
| Customer for less than a year | 324 | 0.77 (0.71 to 0.81) | 0.77 (0.72 to 0.82) | 0.69 (0.62 to 0.74) | 0.77 (0.71 to 0.81) |
| Customer for a year or more | 2,230 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| On sale for less than 3 months | 149 | 0.78 (0.69 to 0.85) | 0.80 (0.72 to 0.86) | 0.66 (0.55 to 0.75) | 0.79 (0.72 to 0.86) |
| On sale for 3 months or more | 2,405 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.83 to 0.86) |
| No photo in any conversation | 1,586 | 0.82 (0.80 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.74 to 0.79) | 0.83 (0.81 to 0.85) |
| At least one photo | 968 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.74 to 0.80) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 197 | 79.2% (73.0% to 84.3%) | 160 | 90.6% (85.1% to 95.0%) | 83.8% (77.2% to 89.4%) |
| told by photo only | 48 | 37.5% (22.9% to 51.6%) | 47 | 72.3% (58.2% to 85.1%) | 42.5% (27.7% to 57.5%) |
| told in words and by photo (few) | 11 | 54.5% (27.3% to 81.8%) | 6 | 66.7% | 66.7% |
| never told | 58 | 3.5% (0.0% to 11.7%) | 0 | - | - |
| told less than 3 months ago (few) | 18 | 66.7% (43.8% to 88.9%) | 6 | 100.0% | 66.7% |
| told 3 to 12 months ago | 57 | 71.9% (59.2% to 82.5%) | 47 | 91.5% (80.1% to 97.9%) | 63.8% (48.9% to 76.6%) |
| told 1 to 2 years ago | 50 | 72.0% (58.0% to 84.0%) | 42 | 85.7% (72.2% to 95.2%) | 88.1% (75.0% to 97.6%) |
| told more than 2 years ago | 131 | 69.5% (60.8% to 77.1%) | 118 | 83.0% (75.3% to 89.0%) | 73.7% (65.1% to 82.2%) |
| told by email | 99 | 67.7% (58.0% to 76.8%) | 83 | 84.3% (75.0% to 91.6%) | 68.7% (58.1% to 78.3%) |
| told by chat | 70 | 67.1% (55.4% to 78.3%) | 58 | 81.0% (69.2% to 91.4%) | 65.5% (52.7% to 77.6%) |
| told by phone | 87 | 75.9% (65.9% to 85.1%) | 72 | 91.7% (83.0% to 97.2%) | 87.5% (77.9% to 94.4%) |
| told no fact while being denied a return | 247 | 70.0% (64.0% to 75.7%) | 204 | 86.8% (81.4% to 91.7%) | 73.5% (67.1% to 79.4%) |
| told a fact while being denied a return (few) | 9 | 77.8% | 9 | 66.7% | 88.9% |
| told no fact about a return approved but never sent | 253 | 70.4% (64.5% to 75.8%) | 212 | 85.9% (80.5% to 90.6%) | 74.1% (67.8% to 80.2%) |
| told a fact about a return approved but never sent (few) | 3 | 66.7% | 1 | 100.0% | 100.0% |
| 1 conversation | 40 | 75.0% (59.8% to 87.5%) | 36 | 86.1% (71.3% to 97.2%) | 77.8% (61.9% to 88.9%) |
| 2 or 3 conversations | 89 | 73.0% (63.0% to 81.2%) | 78 | 83.3% (73.1% to 91.0%) | 71.8% (61.0% to 82.0%) |
| 4 to 7 conversations | 74 | 68.9% (57.7% to 79.7%) | 64 | 85.9% (75.4% to 93.8%) | 82.8% (71.8% to 92.2%) |
| 8 or more conversations | 53 | 64.1% (50.5% to 76.9%) | 35 | 91.4% (77.6% to 100.0%) | 60.0% (42.9% to 77.1%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare (few) | 17 | 5.9% (0.0% to 27.0%) | 10 | 90.0% (59.6% to 100.0%) | 90.0% (59.6% to 100.0%) | 43 | 0.0% (0.0% to 9.2%) |
| petite (few) | 17 | 41.2% (17.6% to 64.7%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 21 | 4.8% (0.0% to 22.7%) |
| tall (few) | 17 | 52.9% (29.4% to 76.5%) | 14 | 78.6% (52.4% to 92.9%) | 64.3% (38.8% to 85.7%) | 12 | 0.0% (0.0% to 24.2%) |
| iphone_home (few) | 16 | 87.5% (64.0% to 100.0%) | 14 | 100.0% (78.5% to 100.0%) | 100.0% (78.5% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| hates_assembly (few) | 14 | 50.0% (26.8% to 73.2%) | 13 | 69.2% (38.5% to 92.3%) | 53.8% (29.1% to 76.9%) | 2 | 0.0% |
| no_apps (few) | 12 | 100.0% (75.8% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 91.7% (64.6% to 100.0%) | 6 | 0.0% |
| wide_feet (few) | 12 | 100.0% (75.8% to 100.0%) | 8 | 87.5% | 87.5% | 11 | 9.1% (0.0% to 38.0%) |
| android_home (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 100.0% (72.2% to 100.0%) | 18 | 0.0% (0.0% to 17.6%) |
| vegan (few) | 10 | 100.0% (72.2% to 100.0%) | 6 | 100.0% | 100.0% | 17 | 17.6% (0.0% to 41.0%) |
| helps_parent (few) | 9 | 11.1% | 7 | 57.1% | 28.6% | 14 | 0.0% (0.0% to 22.8%) |
| wool_itch (few) | 9 | 100.0% | 8 | 87.5% | 75.0% | 19 | 0.0% (0.0% to 16.8%) |
| sleeps_hot (few) | 8 | 100.0% | 7 | 100.0% | 100.0% | 3 | 33.3% |
| tiny_counter (few) | 8 | 87.5% | 8 | 87.5% | 62.5% | 11 | 0.0% (0.0% to 25.9%) |
| between_sizes (few) | 7 | 71.4% | 5 | 80.0% | 60.0% | 25 | 12.0% (0.0% to 30.0%) |
| hates_synthetics (few) | 7 | 71.4% | 5 | 100.0% | 80.0% | 31 | 6.5% (0.0% to 20.8%) |
| low_sugar (few) | 7 | 71.4% | 4 | 100.0% | 75.0% | 8 | 0.0% |
| induction_hob (few) | 6 | 100.0% | 6 | 100.0% | 66.7% | 7 | 0.0% |
| no_plastic_food (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| small_hands (few) | 6 | 66.7% | 6 | 66.7% | 66.7% | 3 | 0.0% |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 4 | 0.0% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 7 | 0.0% |
| no_outdoor_space (few) | 5 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| one_event (few) | 5 | 0.0% | 5 | 80.0% | 60.0% | 8 | 0.0% |
| partner_vetoes (few) | 5 | 80.0% | 4 | 100.0% | 50.0% | 15 | 0.0% (0.0% to 21.5%) |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 6 | 0.0% |
| nickel_allergy (few) | 4 | 100.0% | 4 | 75.0% | 25.0% | 4 | 0.0% |
| no_drilling (few) | 4 | 100.0% | 4 | 100.0% | 50.0% | 6 | 0.0% |
| fragrance_sensitive (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 8 | 0.0% |
| gluten_free (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 5 | 0.0% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 6 | 0.0% |
| heavy_chewer (few) | 2 | 50.0% | 2 | 100.0% | 50.0% | 6 | 16.7% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 2 | 50.0% |
| picky_cat (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 7 | 14.3% |
| small_apartment (few) | 2 | 50.0% | 2 | 100.0% | 100.0% | 7 | 14.3% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 8 | 0.0% |
| no_caffeine (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 4 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| weak_wifi (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 2,446 | 43 | 0.958 (0.923 to 0.984) | 62.8% (47.6% to 76.7%) | 1.0% (0.6% to 1.4%) |
| twins | 426 | 213 | 0.923 (0.898 to 0.945) | 71.8% (65.4% to 77.5%) | 3.3% (0.9% to 6.6%) |

### What the photos add

Everyday orders with a photo in view, 967: ranking score 0.768 (0.737 to 0.797) with photos, 0.778 (0.747 to 0.806) without, difference -0.010 (-0.020 to -0.002).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 160 | 90.6% (85.1% to 95.0%) | 90.6% (85.1% to 95.0%) | +0.0 (-1.9 to +1.9) |
| told by photo only | 47 | 72.3% (58.2% to 85.1%) | 53.2% (38.3% to 68.1%) | +19.1 (+6.3 to +31.9) |
| told in words and by photo (few) | 6 | 66.7% | 83.3% | -16.7 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 69 | 39 | -0.04 (-0.21 to +0.13) | -0.00 (-0.17 to +0.15) | -0.06 (-0.22 to +0.09) |
| twins, over or somebody else's, against all others | 69 | 144 | -0.19 (-0.35 to -0.04) | -0.04 (-0.16 to +0.09) | -0.09 (-0.22 to +0.03) |
| twins, over | 37 | 39 | -0.09 (-0.32 to +0.12) | +0.02 (-0.15 to +0.19) | -0.08 (-0.24 to +0.09) |
| twins, somebody else's | 32 | 39 | +0.01 (-0.20 to +0.22) | -0.01 (-0.22 to +0.18) | -0.03 (-0.24 to +0.18) |
| twins, no problem with this product | 105 | 39 | +0.17 (-0.01 to +0.37) | +0.03 (-0.12 to +0.19) | +0.03 (-0.13 to +0.19) |
| everyday, any | 206 | 2139 | +0.09 (-0.01 to +0.20) | +0.01 (-0.07 to +0.09) | +0.01 (-0.07 to +0.09) |
| everyday, over | 3 | 2139 | -0.37 (-2.15 to +0.98) | +0.01 (-1.00 to +0.80) | -0.19 (-1.00 to +0.49) |
| everyday, no problem with this product | 203 | 2139 | +0.10 (+0.01 to +0.21) | +0.01 (-0.07 to +0.09) | +0.01 (-0.06 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 2,980 | 0 | 0 | 20,610,140 | 5,244 | 41,484 | 0.63 |
| test | tables | 2,984 | 0 | 0 | 12,400,963 | 3,250 | 24,889 | 0.48 |
| test | no_photos | 1,123 | 0 | 0 | 10,166,788 | 7,667 | 39,844 | 0.58 |
| past | messy | 1,511 | 0 | 0 | 6,464,250 | 3,196 | 27,240 | 0.52 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KBE6VN5H7FT | Dialogue Speaker for TV, ARC | 13% | 17% | 55% | 18% | 57% | no |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 29% | 71% | yes |
| Twins: told something that is no problem with this product | KQQ6RAM4P59 | Petite Knit Pajama Set | 21% | 22% | 20% | 21% | 13% | no |
| Twins: told only old news or somebody else's problem | K6FNMJF4WBJ | Countertop Convection Oven, 10 Functions | 17% | 25% | 16% | 23% | 12% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 17% | 7% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 12% | 53% | yes |
| Everyday: runs into something a photo showed | KCJYYG6G93F | Plastic Food Container Set, 40 Pieces | 10% | 14% | 15% | 15% | 23% | no |
| Everyday: runs into something never told | KKMFKY9F5VM | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 24% | 90% | yes |
| Everyday: a false lead | KAVGF5CGNEW | Cotton Waffle Blanket, Queen | 16% | 11% | 12% | 13% | 13% | no |
| Everyday: runs into nothing and came back | KQN9A3N368N | Electric One-Hand Pruner, Cordless | 15% | 16% | 19% | 15% | 12% | yes |
| Everyday: runs into nothing and was kept | KFHQX79PF5E | Down Sleeping Bag, 20 °F | 9% | 10% | 11% | 11% | 13% | no |
| All test orders: the customer told a fact while being denied a return | KDF22MQZGE9 | Women's Crewneck T-Shirt, 2-Pack | 18% | 25% | 18% | 25% | 32% | no |
