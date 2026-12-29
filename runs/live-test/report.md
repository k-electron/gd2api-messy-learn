# Report: live-test

> **PROVISIONAL: 2,726 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 1,362 of 9,410 past orders.**

Made 2026-12-29 10:34 UTC from 2,726 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.077 (-0.092 to -0.064), n = 2,336 of 1,642 customers<br>What M1 can show is limited: 45 of these orders (1.9% (1.4% to 2.6%)) run into something the customer had told. Knowing all of that perfectly adds 0.015 (0.009 to 0.022) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.076 (-0.091 to -0.061), n = 2,336 of 1,642 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score +0.001 (-0.001 to +0.002), n = 2,336 of 1,642 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: +0.001 (-0.009 to +0.010). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.023 (-0.033 to -0.013), n = 2,336 of 1,642 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.4% (81.4% to 92.5%), n = 159<br>Google minus GBM, hard twins: right twins +8.2 (+0.6 to +15.3) points, n = 159<br>Hard pairs whose other customer told of something harmless here, 95: Google 84.2% (75.6% to 91.6%), GBM 79.0% (69.7% to 87.4%).<br>Hard pairs whose other customer told of something over, and said so, 36: Google 94.4% (81.9% to 100.0%), GBM 80.6% (65.0% to 91.7%).<br>Of these, an agent answered that it does not stand in the way (few), 22: Google 90.9% (72.2% to 100.0%), GBM 72.7% (51.8% to 90.9%).<br>Of these, an agent did not answer that it does not stand in the way (few), 14: Google 100.0% (78.5% to 100.0%), GBM 92.9% (68.5% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem (few), 28: Google 89.3% (72.8% to 100.0%), GBM 78.6% (60.5% to 92.9%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (2.9 to 4.0) points, n = 2,336 of 1,642 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+2.9 to +4.0) points, n = 2,336 of 1,642 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 72.4% (54.3% to 86.2%), n = 29<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 58.6% (40.7% to 75.9%), n = 29<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +13.8 (-1.9 to +31.0) points, n = 29<br>Too few customers or pairs for a verdict.<br>These 29 pairs (few): 72.4% (54.3% to 86.2%) with photos, 58.6% (40.7% to 75.9%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 17 pairs (few) remain without the 12 in which a customer's words describe another view than the picture: 76.5% (52.7% to 94.1%) with photos, 64.7% (41.2% to 88.2%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 32 hard pairs told by photo only: 75.0% (57.9% to 90.6%) with photos, 62.5% (45.2% to 78.1%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.7% (37.9% to 70.5%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.080 (-0.280 to 0.111), n = 36 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.002 (-0.002 to +0.005), n = 2,336 of 1,642 customers<br>The gain is too small to matter. |

## Everyday orders: 2,336, of 1,642 customers

Orders of one customer are alike, so they tell as much as 2,003 independent orders would about the true odds, and as 2,336 about what came back.

13.9% (12.5% to 15.3%) came back. Saying that of every order would give a log loss of 0.403 (0.378 to 0.429).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.837 (0.823 to 0.851) | 0.744 (0.715 to 0.772) | 0.355 (0.332 to 0.381) | 0.4 (0.3 to 0.9) | +0.3 (-0.2 to +0.8) |
| GBM | 0.848 (0.834 to 0.861) | 0.745 (0.717 to 0.773) | 0.354 (0.331 to 0.380) | 0.4 (0.3 to 1.0) | +0.2 (-0.2 to +0.7) |
| Google | 0.771 (0.752 to 0.788) | 0.721 (0.691 to 0.751) | 0.375 (0.352 to 0.399) | 3.5 (2.9 to 4.0) | +3.5 (+2.9 to +4.0) |
| GBM + Google | 0.849 (0.835 to 0.861) | 0.745 (0.717 to 0.774) | 0.357 (0.333 to 0.382) | 1.7 (1.3 to 2.2) | -0.8 (-1.3 to -0.3) |
| GBM, same formula without Google | 0.848 (0.834 to 0.861) | 0.745 (0.717 to 0.773) | 0.356 (0.332 to 0.381) | 1.4 (1.0 to 1.9) | -0.7 (-1.2 to -0.2) |
| GBM, tables only | 0.846 (0.832 to 0.860) | 0.742 (0.713 to 0.769) | 0.356 (0.332 to 0.381) | 0.5 (0.4 to 1.1) | +0.4 (-0.1 to +0.8) |
| GBM told the facts by hand | 0.852 (0.838 to 0.864) | 0.749 (0.721 to 0.777) | 0.352 (0.329 to 0.377) | 0.5 (0.4 to 1.0) | +0.2 (-0.2 to +0.7) |
| Google, tables only | 0.794 (0.776 to 0.810) | 0.730 (0.701 to 0.759) | 0.364 (0.340 to 0.390) | 1.3 (0.9 to 1.8) | +1.2 (+0.7 to +1.7) |
| Average of GBM and Google | 0.826 (0.810 to 0.840) | 0.738 (0.709 to 0.767) | 0.359 (0.337 to 0.383) | 1.8 (1.4 to 2.3) | +1.8 (+1.4 to +2.3) |
| The product's past return rate | 0.776 (0.756 to 0.794) | 0.722 (0.692 to 0.752) | 0.365 (0.341 to 0.391) | 0.3 (0.2 to 0.9) | +0.2 (-0.4 to +0.7) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.805 (0.779 to 0.831) | 0.317 (0.293 to 0.343) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.016 to -0.006) | -0.002 (-0.007 to +0.004) | +0.001 (-0.001 to +0.004) |
| Regression minus Google | +0.066 (+0.052 to +0.082) | +0.022 (+0.005 to +0.038) | -0.020 (-0.028 to -0.011) |
| Regression minus GBM + Google | -0.012 (-0.017 to -0.006) | -0.002 (-0.008 to +0.004) | -0.001 (-0.005 to +0.002) |
| GBM minus Google | +0.077 (+0.064 to +0.092) | +0.024 (+0.009 to +0.038) | -0.021 (-0.029 to -0.012) |
| GBM minus GBM + Google | -0.001 (-0.002 to +0.001) | -0.000 (-0.002 to +0.002) | -0.002 (-0.005 to +0.000) |
| Google minus GBM + Google | -0.078 (-0.091 to -0.065) | -0.024 (-0.037 to -0.011) | +0.018 (+0.010 to +0.027) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.4% (14.1% to 17.0%) | 28.2% (26.6% to 30.0%) | 46.5% (44.6% to 48.6%) |
| GBM | 15.9% (14.5% to 17.4%) | 28.7% (26.8% to 30.4%) | 47.7% (46.0% to 49.6%) |
| Google | 13.9% (12.4% to 15.3%) | 25.8% (24.0% to 27.7%) | 44.2% (42.1% to 46.2%) |
| GBM + Google | 15.7% (14.5% to 17.3%) | 28.3% (26.7% to 30.3%) | 47.6% (46.0% to 49.7%) |
| GBM, same formula without Google | 15.9% (14.5% to 17.4%) | 28.7% (26.8% to 30.4%) | 47.7% (46.0% to 49.6%) |
| GBM, tables only | 15.7% (14.3% to 17.0%) | 27.8% (26.2% to 29.7%) | 46.9% (45.1% to 48.9%) |
| GBM told the facts by hand | 16.9% (15.3% to 18.3%) | 28.5% (27.0% to 30.6%) | 47.9% (46.1% to 49.9%) |
| Google, tables only | 14.8% (13.3% to 16.1%) | 26.5% (24.7% to 28.2%) | 44.8% (42.8% to 46.8%) |
| Average of GBM and Google | 14.9% (13.6% to 16.4%) | 27.0% (25.4% to 28.8%) | 46.8% (45.1% to 49.0%) |
| The product's past return rate | 12.9% (11.4% to 14.6%) | 24.0% (21.9% to 25.6%) | 43.2% (40.9% to 45.2%) |
| True odds (the ceiling) | 25.2% (24.1% to 26.1%) | 39.1% (37.7% to 40.5%) | 56.7% (55.4% to 58.1%) |

## Twin orders: 390, of 390 customers

26.4% (22.6% to 30.3%) came back. Saying that of every order would give a log loss of 0.577 (0.538 to 0.617).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.541 (0.475 to 0.601) | 0.601 (0.544 to 0.658) | 0.611 (0.541 to 0.679) | 8.4 (7.4 to 9.7) | -8.4 (-9.6 to -7.3) |
| GBM | 0.659 (0.603 to 0.708) | 0.634 (0.575 to 0.697) | 0.583 (0.518 to 0.645) | 6.9 (5.9 to 8.1) | -6.9 (-8.1 to -5.9) |
| Google | 0.623 (0.572 to 0.675) | 0.657 (0.597 to 0.715) | 0.632 (0.577 to 0.693) | 9.8 (8.2 to 12.2) | +9.6 (+7.2 to +11.8) |
| GBM + Google | 0.677 (0.622 to 0.726) | 0.643 (0.585 to 0.707) | 0.583 (0.519 to 0.646) | 8.6 (7.5 to 9.7) | -8.5 (-9.7 to -7.4) |
| GBM, same formula without Google | 0.659 (0.603 to 0.708) | 0.634 (0.575 to 0.697) | 0.589 (0.523 to 0.653) | 8.7 (7.6 to 9.8) | -8.7 (-9.8 to -7.6) |
| GBM, tables only | 0.545 (0.476 to 0.605) | 0.601 (0.545 to 0.660) | 0.611 (0.540 to 0.679) | 8.9 (7.9 to 10.1) | -8.9 (-10.0 to -7.8) |
| GBM told the facts by hand | 0.778 (0.735 to 0.816) | 0.681 (0.623 to 0.744) | 0.539 (0.487 to 0.591) | 1.8 (1.1 to 3.2) | -1.5 (-2.6 to -0.3) |
| Google, tables only | 0.557 (0.489 to 0.618) | 0.620 (0.559 to 0.681) | 0.595 (0.530 to 0.660) | 6.8 (5.7 to 8.0) | -6.8 (-8.0 to -5.6) |
| Average of GBM and Google | 0.680 (0.631 to 0.727) | 0.666 (0.606 to 0.726) | 0.551 (0.505 to 0.597) | 3.4 (2.5 to 5.0) | +1.3 (-0.2 to +2.9) |
| The product's past return rate | 0.488 (0.418 to 0.548) | 0.581 (0.526 to 0.639) | 0.620 (0.550 to 0.688) | 8.8 (7.7 to 10.0) | -8.8 (-10.0 to -7.7) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.783 (0.728 to 0.834) | 0.474 (0.423 to 0.526) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.118 (-0.151 to -0.089) | -0.034 (-0.058 to -0.009) | +0.029 (+0.015 to +0.042) |
| Regression minus Google | -0.082 (-0.159 to -0.008) | -0.056 (-0.122 to +0.015) | -0.021 (-0.103 to +0.060) |
| Regression minus GBM + Google | -0.136 (-0.173 to -0.103) | -0.043 (-0.070 to -0.014) | +0.028 (+0.013 to +0.042) |
| GBM minus Google | +0.036 (-0.028 to +0.097) | -0.022 (-0.082 to +0.038) | -0.050 (-0.123 to +0.021) |
| GBM minus GBM + Google | -0.018 (-0.028 to -0.008) | -0.009 (-0.020 to +0.002) | -0.000 (-0.009 to +0.008) |
| Google minus GBM + Google | -0.054 (-0.110 to +0.006) | +0.013 (-0.040 to +0.066) | +0.049 (-0.022 to +0.121) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.9% (8.6% to 11.4%) | 18.2% (15.3% to 20.6%) | 31.7% (28.8% to 34.6%) |
| GBM | 10.6% (9.4% to 12.2%) | 20.9% (18.4% to 22.9%) | 36.0% (32.8% to 38.9%) |
| Google | 7.4% (5.6% to 9.4%) | 16.4% (13.8% to 18.8%) | 29.5% (26.9% to 32.5%) |
| GBM + Google | 10.4% (9.4% to 12.1%) | 20.6% (18.8% to 22.9%) | 35.9% (32.9% to 39.1%) |
| GBM, same formula without Google | 10.6% (9.4% to 12.2%) | 20.9% (18.4% to 22.9%) | 36.0% (32.8% to 38.9%) |
| GBM, tables only | 9.4% (8.1% to 11.2%) | 18.5% (15.6% to 21.1%) | 32.6% (29.3% to 35.1%) |
| GBM told the facts by hand | 11.1% (9.7% to 13.0%) | 22.1% (20.3% to 24.4%) | 38.7% (36.2% to 41.5%) |
| Google, tables only | 10.0% (8.6% to 11.6%) | 18.1% (16.1% to 21.1%) | 34.0% (30.6% to 36.4%) |
| Average of GBM and Google | 11.6% (9.8% to 12.8%) | 19.4% (17.0% to 21.6%) | 33.3% (30.3% to 36.0%) |
| The product's past return rate | 9.0% (7.8% to 10.0%) | 16.4% (14.7% to 18.0%) | 30.6% (28.1% to 32.6%) |
| True odds (the ceiling) | 14.7% (13.8% to 15.6%) | 27.0% (25.5% to 28.4%) | 46.4% (44.4% to 48.4%) |

## Twins: 195 pairs, 159 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 159 | All pairs, 195 | The other customer told something that is no problem with this product, 95 | The other customer told only of something that is over, and said so, 36 | The other customer told only of somebody else's problem (few), 28 | The other customer told nothing on the subject, 36 |
|---|---|---|---|---|---|---|
| Regression | 58.5% (50.3% to 66.7%) | 54.4% (47.2% to 61.5%) | 59.0% (48.4% to 69.5%) | 63.9% (47.2% to 80.6%) | 50.0% (32.1% to 67.9%) | 36.1% (22.1% to 52.8%) |
| GBM | 79.2% (72.3% to 85.5%) | 73.3% (66.7% to 79.5%) | 79.0% (69.7% to 86.3%) | 80.6% (65.0% to 91.7%) | 78.6% (60.5% to 92.9%) | 47.2% (30.6% to 63.9%) |
| Google | 87.4% (81.4% to 92.5%) | 86.2% (80.6% to 90.8%) | 84.2% (75.6% to 91.6%) | 94.4% (81.9% to 100.0%) | 89.3% (72.8% to 100.0%) | 80.6% (65.0% to 91.7%) |
| GBM + Google | 82.4% (75.7% to 88.0%) | 78.5% (72.2% to 83.7%) | 81.0% (72.0% to 88.4%) | 83.3% (68.1% to 94.4%) | 85.7% (68.5% to 96.4%) | 61.1% (44.4% to 77.8%) |
| GBM, same formula without Google | 79.2% (72.3% to 85.5%) | 73.3% (66.7% to 79.5%) | 79.0% (69.7% to 86.3%) | 80.6% (65.0% to 91.7%) | 78.6% (60.5% to 92.9%) | 47.2% (30.6% to 63.9%) |
| GBM, tables only | 60.4% (52.6% to 67.9%) | 54.9% (47.7% to 62.1%) | 59.0% (48.9% to 68.5%) | 63.9% (47.6% to 80.6%) | 60.7% (42.4% to 78.6%) | 30.6% (16.7% to 47.2%) |
| GBM told the facts by hand | 92.5% (87.3% to 96.2%) | 90.8% (85.9% to 94.4%) | 97.9% (92.7% to 100.0%) | 75.0% (58.3% to 88.9%) | 96.4% (82.3% to 100.0%) | 83.3% (68.1% to 94.4%) |
| Google, tables only | 62.3% (54.5% to 70.4%) | 56.4% (49.4% to 63.6%) | 57.9% (47.9% to 68.4%) | 75.0% (58.3% to 88.9%) | 60.7% (42.4% to 78.6%) | 30.6% (16.7% to 46.9%) |
| Average of GBM and Google | 89.9% (84.3% to 94.3%) | 87.2% (81.8% to 91.8%) | 87.4% (79.2% to 93.7%) | 91.7% (78.2% to 100.0%) | 96.4% (82.3% to 100.0%) | 75.0% (58.3% to 88.9%) |
| The product's past return rate | 50.0% (42.3% to 57.7%) | 50.0% (43.0% to 57.0%) | 50.0% (40.1% to 59.9%) | 50.0% (34.5% to 65.5%) | 50.0% (32.6% to 67.4%) | 50.0% (34.5% to 65.5%) |
| True odds (the ceiling) | 97.5% (93.7% to 99.4%) | 97.4% (94.1% to 99.5%) | 96.8% (91.1% to 100.0%) | 100.0% (90.4% to 100.0%) | 96.4% (82.3% to 100.0%) | 97.2% (85.8% to 100.0%) |
| Google, no photos | 84.9% (78.5% to 90.6%) | 82.0% (76.1% to 87.2%) | 80.0% (70.9% to 87.4%) | 94.4% (81.9% to 100.0%) | 89.3% (72.8% to 100.0%) | 69.4% (53.1% to 83.3%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.3% (42.6% to 58.0%) | 50.3% (43.3% to 57.2%) |
| More returns refused | 49.7% (42.0% to 57.4%) | 49.7% (42.8% to 56.7%) |
| More text by the customer | 56.6% (48.8% to 64.8%) | 54.6% (47.4% to 61.5%) |
| More conversations | 51.9% (44.2% to 59.5%) | 50.5% (43.5% to 57.5%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 45 | 0.72 (0.48 to 0.85) | 0.75 (0.53 to 0.88) | 0.37 (0.07 to 0.62) | 0.73 (0.50 to 0.85) |
| Runs into something told in words only | 39 | 0.71 (0.44 to 0.87) | 0.73 (0.47 to 0.87) | 0.32 (-0.01 to 0.60) | 0.71 (0.44 to 0.86) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 5 | 0.70 | 0.90 | 0.70 | 0.90 |
| Runs into something never told | 56 | 0.71 (0.52 to 0.83) | 0.70 (0.50 to 0.83) | 0.66 (0.44 to 0.80) | 0.71 (0.52 to 0.83) |
| Runs into nothing | 2,235 | 0.84 (0.83 to 0.86) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.85 (0.83 to 0.86) |
| False lead: told, but said to be over, or no problem here | 209 | 0.89 (0.84 to 0.92) | 0.87 (0.82 to 0.91) | 0.76 (0.69 to 0.82) | 0.87 (0.82 to 0.92) |
| Last contact by email | 828 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.78 (0.75 to 0.81) | 0.86 (0.83 to 0.87) |
| Last contact by chat | 571 | 0.80 (0.76 to 0.83) | 0.81 (0.77 to 0.84) | 0.73 (0.68 to 0.77) | 0.81 (0.77 to 0.84) |
| Last contact by phone | 937 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.79 (0.75 to 0.81) | 0.86 (0.84 to 0.88) |
| 1 conversation | 383 | 0.78 (0.74 to 0.82) | 0.80 (0.76 to 0.83) | 0.75 (0.70 to 0.80) | 0.80 (0.76 to 0.84) |
| 2 or 3 conversations | 653 | 0.84 (0.81 to 0.86) | 0.84 (0.81 to 0.86) | 0.78 (0.75 to 0.82) | 0.84 (0.81 to 0.87) |
| 4 to 7 conversations | 661 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.86) | 0.75 (0.71 to 0.79) | 0.84 (0.82 to 0.86) |
| 8 or more conversations | 639 | 0.88 (0.86 to 0.90) | 0.89 (0.87 to 0.91) | 0.79 (0.75 to 0.82) | 0.89 (0.87 to 0.91) |
| Was denied a return before | 441 | 0.85 (0.81 to 0.88) | 0.85 (0.81 to 0.88) | 0.74 (0.69 to 0.79) | 0.85 (0.81 to 0.88) |
| Told the shop a fact while being denied a return (few) | 3 | 0.50 | 1.00 | 1.00 | 1.00 |
| Never denied a return | 1,895 | 0.83 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.78 (0.76 to 0.80) | 0.85 (0.83 to 0.86) |
| Had an approved return that was never sent | 472 | 0.83 (0.79 to 0.87) | 0.85 (0.81 to 0.88) | 0.79 (0.74 to 0.82) | 0.85 (0.81 to 0.88) |
| Told the shop a fact about a return approved but never sent (few) | 3 | 1.00 | 1.00 | 1.00 | 1.00 |
| No approved return left unsent | 1,864 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.74 to 0.79) | 0.85 (0.83 to 0.86) |
| Customer for less than a year | 299 | 0.77 (0.71 to 0.82) | 0.78 (0.73 to 0.83) | 0.69 (0.62 to 0.75) | 0.78 (0.73 to 0.83) |
| Customer for a year or more | 2,037 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.78 (0.76 to 0.80) | 0.86 (0.84 to 0.87) |
| On sale for less than 3 months | 131 | 0.78 (0.68 to 0.84) | 0.81 (0.72 to 0.86) | 0.67 (0.55 to 0.76) | 0.80 (0.71 to 0.86) |
| On sale for 3 months or more | 2,205 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.86) | 0.78 (0.76 to 0.79) | 0.85 (0.84 to 0.86) |
| No photo in any conversation | 1,451 | 0.83 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.77 (0.74 to 0.79) | 0.84 (0.82 to 0.85) |
| At least one photo | 885 | 0.86 (0.83 to 0.88) | 0.87 (0.85 to 0.89) | 0.78 (0.74 to 0.80) | 0.87 (0.85 to 0.89) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 182 | 78.6% (72.0% to 84.7%) | 145 | 91.7% (86.1% to 95.9%) | 83.5% (76.5% to 89.0%) |
| told by photo only | 46 | 37.0% (23.9% to 51.4%) | 45 | 71.1% (56.6% to 84.4%) | 42.2% (26.7% to 57.8%) |
| told in words and by photo (few) | 10 | 50.0% (20.0% to 80.0%) | 5 | 60.0% | 60.0% |
| never told | 54 | 3.7% (0.0% to 12.6%) | 0 | - | - |
| told less than 3 months ago (few) | 16 | 62.5% (37.5% to 87.5%) | 4 | 100.0% | 75.0% |
| told 3 to 12 months ago | 54 | 72.2% (59.1% to 83.4%) | 44 | 90.9% (78.8% to 97.7%) | 63.6% (47.7% to 77.3%) |
| told 1 to 2 years ago | 45 | 68.9% (54.3% to 82.2%) | 37 | 83.8% (68.9% to 94.6%) | 86.5% (72.0% to 97.3%) |
| told more than 2 years ago | 123 | 69.1% (60.4% to 77.8%) | 110 | 84.5% (76.6% to 90.9%) | 72.7% (63.7% to 80.9%) |
| told by email | 93 | 66.7% (55.9% to 76.3%) | 77 | 84.4% (74.7% to 90.9%) | 67.5% (56.5% to 76.9%) |
| told by chat | 65 | 66.1% (53.9% to 76.9%) | 53 | 79.2% (66.5% to 88.7%) | 66.0% (52.6% to 77.4%) |
| told by phone | 80 | 75.0% (64.5% to 83.8%) | 65 | 93.8% (85.2% to 98.5%) | 86.2% (75.7% to 93.8%) |
| told no fact while being denied a return | 231 | 69.3% (63.0% to 75.2%) | 188 | 87.2% (81.7% to 91.5%) | 72.9% (66.1% to 79.3%) |
| told a fact while being denied a return (few) | 7 | 71.4% | 7 | 57.1% | 85.7% |
| told no fact about a return approved but never sent | 235 | 69.4% (63.2% to 75.2%) | 194 | 86.1% (80.5% to 90.7%) | 73.2% (66.6% to 78.9%) |
| told a fact about a return approved but never sent (few) | 3 | 66.7% | 1 | 100.0% | 100.0% |
| 1 conversation | 38 | 73.7% (58.0% to 86.8%) | 34 | 85.3% (69.9% to 97.1%) | 76.5% (60.0% to 91.2%) |
| 2 or 3 conversations | 79 | 70.9% (60.1% to 81.0%) | 68 | 82.3% (71.6% to 91.2%) | 70.6% (58.9% to 80.9%) |
| 4 to 7 conversations | 72 | 68.1% (56.6% to 79.2%) | 62 | 87.1% (76.5% to 95.2%) | 82.3% (71.0% to 90.3%) |
| 8 or more conversations | 49 | 65.3% (51.2% to 78.0%) | 31 | 93.5% (79.3% to 100.0%) | 58.1% (38.7% to 74.2%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare (few) | 17 | 5.9% (0.0% to 27.0%) | 10 | 90.0% (59.6% to 100.0%) | 90.0% (59.6% to 100.0%) | 40 | 0.0% (0.0% to 9.6%) |
| tall (few) | 17 | 52.9% (29.4% to 76.5%) | 14 | 78.6% (52.4% to 92.9%) | 64.3% (38.8% to 85.7%) | 12 | 0.0% (0.0% to 24.2%) |
| petite (few) | 16 | 43.8% (18.8% to 68.8%) | 12 | 83.3% (55.2% to 100.0%) | 75.0% (46.8% to 100.0%) | 18 | 5.6% (0.0% to 25.8%) |
| hates_assembly (few) | 14 | 50.0% (26.8% to 73.2%) | 13 | 69.2% (38.5% to 92.3%) | 53.8% (29.1% to 76.9%) | 2 | 0.0% |
| iphone_home (few) | 14 | 85.7% (60.1% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 100.0% (75.8% to 100.0%) | 21 | 0.0% (0.0% to 15.5%) |
| android_home (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 100.0% | 16 | 0.0% (0.0% to 19.4%) |
| no_apps (few) | 10 | 100.0% (72.2% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 90.0% (59.6% to 100.0%) | 6 | 0.0% |
| vegan (few) | 10 | 100.0% (72.2% to 100.0%) | 6 | 100.0% | 100.0% | 14 | 14.3% (0.0% to 39.9%) |
| wide_feet (few) | 10 | 100.0% (72.2% to 100.0%) | 6 | 100.0% | 83.3% | 8 | 12.5% |
| helps_parent (few) | 9 | 11.1% | 7 | 57.1% | 28.6% | 13 | 0.0% (0.0% to 24.2%) |
| wool_itch (few) | 8 | 100.0% | 7 | 85.7% | 71.4% | 17 | 0.0% (0.0% to 18.4%) |
| low_sugar (few) | 7 | 71.4% | 4 | 100.0% | 75.0% | 6 | 0.0% |
| sleeps_hot (few) | 7 | 100.0% | 6 | 100.0% | 100.0% | 3 | 33.3% |
| tiny_counter (few) | 7 | 85.7% | 7 | 85.7% | 57.1% | 10 | 0.0% (0.0% to 27.8%) |
| between_sizes (few) | 6 | 66.7% | 4 | 75.0% | 75.0% | 24 | 12.5% (0.0% to 31.0%) |
| induction_hob (few) | 6 | 100.0% | 6 | 100.0% | 66.7% | 7 | 0.0% |
| no_plastic_food (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 4 | 0.0% |
| hates_synthetics (few) | 5 | 60.0% | 3 | 100.0% | 66.7% | 27 | 7.4% (0.0% to 23.4%) |
| no_outdoor_space (few) | 5 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| partner_vetoes (few) | 5 | 80.0% | 4 | 100.0% | 50.0% | 13 | 0.0% (0.0% to 24.2%) |
| small_hands (few) | 5 | 60.0% | 5 | 60.0% | 60.0% | 3 | 0.0% |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 6 | 0.0% |
| low_vision (few) | 4 | 75.0% | 3 | 66.7% | 66.7% | 7 | 0.0% |
| nickel_allergy (few) | 4 | 100.0% | 4 | 75.0% | 25.0% | 3 | 0.0% |
| no_drilling (few) | 4 | 100.0% | 4 | 100.0% | 50.0% | 6 | 0.0% |
| one_event (few) | 4 | 0.0% | 4 | 75.0% | 50.0% | 8 | 0.0% |
| fragrance_sensitive (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 8 | 0.0% |
| gluten_free (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 5 | 0.0% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 6 | 0.0% |
| heavy_chewer (few) | 2 | 50.0% | 2 | 100.0% | 50.0% | 6 | 16.7% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 2 | 50.0% |
| small_apartment (few) | 2 | 50.0% | 2 | 100.0% | 100.0% | 7 | 14.3% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 7 | 0.0% |
| no_caffeine (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 4 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| picky_cat (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 5 | 0.0% |
| weak_wifi (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 2,234 | 43 | 0.958 (0.924 to 0.982) | 62.8% (47.6% to 76.7%) | 1.0% (0.6% to 1.5%) |
| twins | 390 | 195 | 0.922 (0.893 to 0.946) | 70.8% (64.0% to 76.9%) | 2.6% (0.5% to 5.9%) |

### What the photos add

Everyday orders with a photo in view, 885: ranking score 0.776 (0.743 to 0.805) with photos, 0.786 (0.754 to 0.813) without, difference -0.010 (-0.020 to -0.001).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 145 | 91.7% (86.1% to 95.9%) | 91.7% (86.1% to 95.9%) | +0.0 (-2.1 to +2.1) |
| told by photo only | 45 | 71.1% (56.6% to 84.4%) | 51.1% (35.6% to 66.7%) | +20.0 (+6.6 to +33.3) |
| told in words and by photo (few) | 5 | 60.0% | 80.0% | -20.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 64 | 36 | -0.08 (-0.28 to +0.12) | -0.01 (-0.18 to +0.17) | -0.07 (-0.24 to +0.10) |
| twins, over or somebody else's, against all others | 64 | 131 | -0.21 (-0.38 to -0.05) | -0.03 (-0.16 to +0.10) | -0.09 (-0.22 to +0.05) |
| twins, over | 36 | 36 | -0.09 (-0.32 to +0.12) | +0.02 (-0.15 to +0.20) | -0.08 (-0.25 to +0.10) |
| twins, somebody else's | 28 | 36 | -0.06 (-0.29 to +0.15) | -0.04 (-0.27 to +0.18) | -0.05 (-0.27 to +0.17) |
| twins, no problem with this product | 95 | 36 | +0.15 (-0.05 to +0.34) | +0.01 (-0.15 to +0.18) | +0.01 (-0.15 to +0.18) |
| everyday, any | 190 | 1947 | +0.09 (-0.01 to +0.20) | +0.01 (-0.07 to +0.09) | +0.01 (-0.07 to +0.09) |
| everyday, over | 3 | 1947 | -0.38 (-2.22 to +0.98) | +0.00 (-1.04 to +0.80) | -0.19 (-1.04 to +0.49) |
| everyday, no problem with this product | 187 | 1947 | +0.10 (+0.00 to +0.20) | +0.01 (-0.07 to +0.09) | +0.01 (-0.07 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 2,726 | 0 | 0 | 18,811,660 | 5,267 | 41,484 | 0.64 |
| test | tables | 2,727 | 0 | 0 | 11,321,997 | 3,253 | 24,889 | 0.48 |
| test | no_photos | 1,029 | 0 | 0 | 9,245,236 | 7,661 | 39,844 | 0.58 |
| past | messy | 1,362 | 0 | 0 | 5,812,727 | 3,174 | 27,240 | 0.52 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KSW64QEAMMW | High-Speed Blender, 64 oz | 12% | 18% | 54% | 17% | 36% | no |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 26% | 71% | yes |
| Twins: told something that is no problem with this product | KDNTER7CX7V | Video Doorbell, 2K, Battery Powered | 11% | 9% | 19% | 10% | 3% | no |
| Twins: told only old news or somebody else's problem | KYAGTHHBF54 | Magnetic Battery Pack for iPhone, 5,000 mAh | 10% | 10% | 16% | 10% | 4% | no |
| Twins: told nothing on the subject | KAM9JGRTNMD | Tufted Chaise Lounge | 13% | 13% | 17% | 13% | 3% | yes |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 11% | 53% | yes |
| Everyday: runs into something a photo showed | KCJYYG6G93F | Plastic Food Container Set, 40 Pieces | 10% | 14% | 15% | 13% | 23% | no |
| Everyday: runs into something never told | KPP7HNFMNM4 | Men's Side-Elastic Relaxed Pants | 23% | 23% | 32% | 21% | 37% | no |
| Everyday: a false lead | KMQ22566G7S | Leather Wallet Case for 6.1 in Phones | 13% | 11% | 12% | 11% | 7% | no |
| Everyday: runs into nothing and came back | KMYKJEC9R9C | Cooling Bamboo Viscose Nightshirt | 23% | 25% | 19% | 21% | 72% | yes |
| Everyday: runs into nothing and was kept | KWBGD4H3G48 | Magnetic Clasp Bracelet, Easy On | 12% | 10% | 11% | 10% | 8% | no |
| All test orders: the customer told a fact while being denied a return | KDF22MQZGE9 | Women's Crewneck T-Shirt, 2-Pack | 18% | 25% | 18% | 20% | 32% | no |
