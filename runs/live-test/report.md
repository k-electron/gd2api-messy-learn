# Report: live-test

> **PROVISIONAL: 2,927 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 1,481 of 9,410 past orders.**

Made 2026-12-29 11:57 UTC from 2,927 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.077 (-0.090 to -0.063), n = 2,505 of 1,734 customers<br>What M1 can show is limited: 45 of these orders (1.8% (1.3% to 2.4%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.009 to 0.021) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.076 (-0.090 to -0.061), n = 2,505 of 1,734 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.000 (-0.002 to +0.002), n = 2,505 of 1,734 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.000 (-0.018 to +0.017). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.033 to -0.014), n = 2,505 of 1,734 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.8% (82.1% to 92.4%), n = 172<br>Google minus GBM, hard twins: right twins +8.1 (+1.2 to +15.0) points, n = 172<br>Hard pairs whose other customer told of something harmless here, 104: Google 85.6% (77.6% to 92.3%), GBM 78.8% (70.0% to 86.5%).<br>Hard pairs whose other customer told of something over, and said so, 37: Google 94.6% (82.3% to 100.0%), GBM 81.1% (65.8% to 91.9%).<br>Of these, an agent answered that it does not stand in the way (few), 22: Google 90.9% (72.2% to 100.0%), GBM 72.7% (51.8% to 90.9%).<br>Of these, an agent did not answer that it does not stand in the way (few), 15: Google 100.0% (79.6% to 100.0%), GBM 93.3% (70.2% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 31: Google 87.1% (71.2% to 96.8%), GBM 80.7% (63.7% to 93.5%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (2.9 to 4.0) points, n = 2,505 of 1,734 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+2.9 to +4.0) points, n = 2,505 of 1,734 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 73.3% (55.5% to 86.7%), n = 30<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 60.0% (42.3% to 76.7%), n = 30<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +13.3 (-1.9 to +30.0) points, n = 30<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 30 pairs: 73.3% (55.5% to 86.7%) with photos, 60.0% (42.3% to 76.7%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 17 pairs (few) remain without the 13 in which a customer's words describe another view than the picture: 76.5% (52.7% to 94.1%) with photos, 64.7% (41.2% to 88.2%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 34 hard pairs told by photo only: 76.5% (60.0% to 88.2%) with photos, 64.7% (47.1% to 79.4%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.9% (39.5% to 71.1%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.058 (-0.241 to 0.118), n = 39 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.002 to +0.004), n = 2,505 of 1,734 customers<br>The gain is too small to matter. |

## Everyday orders: 2,505, of 1,734 customers

Orders of one customer are alike, so they tell as much as 2,154 independent orders would about the true odds, and as 2,505 about what came back.

13.9% (12.5% to 15.2%) came back. Saying that of every order would give a log loss of 0.402 (0.377 to 0.428).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.832 (0.817 to 0.846) | 0.740 (0.713 to 0.767) | 0.356 (0.332 to 0.381) | 0.4 (0.3 to 0.9) | +0.4 (-0.1 to +0.8) |
| GBM | 0.841 (0.827 to 0.855) | 0.741 (0.714 to 0.767) | 0.356 (0.332 to 0.380) | 0.4 (0.3 to 0.9) | +0.3 (-0.2 to +0.7) |
| Google | 0.764 (0.745 to 0.783) | 0.720 (0.692 to 0.748) | 0.375 (0.352 to 0.399) | 3.4 (2.9 to 4.0) | +3.4 (+2.9 to +4.0) |
| GBM + Google | 0.841 (0.827 to 0.855) | 0.741 (0.713 to 0.767) | 0.357 (0.333 to 0.382) | 1.3 (0.9 to 1.8) | -0.6 (-1.1 to -0.1) |
| GBM, same formula without Google | 0.841 (0.827 to 0.855) | 0.741 (0.714 to 0.767) | 0.357 (0.332 to 0.382) | 1.2 (0.8 to 1.7) | -0.7 (-1.2 to -0.3) |
| GBM, tables only | 0.841 (0.826 to 0.854) | 0.738 (0.711 to 0.765) | 0.357 (0.334 to 0.382) | 0.6 (0.4 to 1.1) | +0.4 (-0.1 to +0.8) |
| GBM told the facts by hand | 0.845 (0.831 to 0.858) | 0.744 (0.717 to 0.771) | 0.354 (0.331 to 0.378) | 0.5 (0.3 to 1.0) | +0.2 (-0.2 to +0.7) |
| Google, tables only | 0.788 (0.770 to 0.804) | 0.728 (0.701 to 0.755) | 0.364 (0.341 to 0.389) | 1.3 (1.0 to 1.8) | +1.2 (+0.7 to +1.7) |
| Average of GBM and Google | 0.819 (0.803 to 0.834) | 0.735 (0.708 to 0.762) | 0.361 (0.338 to 0.384) | 1.8 (1.4 to 2.3) | +1.8 (+1.4 to +2.3) |
| The product's past return rate | 0.771 (0.752 to 0.788) | 0.719 (0.690 to 0.746) | 0.365 (0.342 to 0.390) | 0.4 (0.3 to 1.0) | +0.2 (-0.3 to +0.7) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.802 (0.775 to 0.826) | 0.318 (0.293 to 0.343) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.014 to -0.004) | -0.001 (-0.006 to +0.005) | +0.001 (-0.002 to +0.003) |
| Regression minus Google | +0.068 (+0.053 to +0.082) | +0.021 (+0.006 to +0.036) | -0.019 (-0.028 to -0.010) |
| Regression minus GBM + Google | -0.009 (-0.015 to -0.004) | -0.000 (-0.007 to +0.006) | -0.001 (-0.004 to +0.003) |
| GBM minus Google | +0.077 (+0.063 to +0.090) | +0.021 (+0.007 to +0.035) | -0.019 (-0.028 to -0.011) |
| GBM minus GBM + Google | +0.000 (-0.002 to +0.002) | +0.000 (-0.003 to +0.003) | -0.001 (-0.004 to +0.001) |
| Google minus GBM + Google | -0.077 (-0.089 to -0.064) | -0.021 (-0.034 to -0.009) | +0.018 (+0.010 to +0.026) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.1% (13.8% to 16.5%) | 27.5% (25.8% to 29.2%) | 45.5% (43.7% to 47.6%) |
| GBM | 15.5% (14.2% to 16.9%) | 27.8% (26.0% to 29.4%) | 46.8% (44.8% to 48.6%) |
| Google | 13.6% (12.3% to 15.0%) | 25.3% (23.6% to 27.0%) | 43.5% (41.4% to 45.5%) |
| GBM + Google | 15.8% (14.4% to 17.2%) | 27.6% (25.9% to 29.3%) | 46.7% (44.8% to 48.5%) |
| GBM, same formula without Google | 15.5% (14.2% to 16.9%) | 27.8% (26.0% to 29.4%) | 46.8% (44.8% to 48.6%) |
| GBM, tables only | 15.3% (13.9% to 16.6%) | 27.0% (25.5% to 28.8%) | 46.0% (44.1% to 48.0%) |
| GBM told the facts by hand | 16.4% (14.9% to 17.8%) | 27.8% (26.2% to 29.6%) | 46.9% (45.1% to 48.8%) |
| Google, tables only | 14.7% (13.2% to 15.9%) | 25.9% (24.2% to 27.5%) | 43.8% (41.8% to 45.8%) |
| Average of GBM and Google | 14.6% (13.3% to 16.0%) | 26.5% (24.9% to 28.1%) | 45.8% (44.0% to 47.9%) |
| The product's past return rate | 12.6% (11.2% to 14.2%) | 23.5% (21.5% to 24.9%) | 42.1% (39.9% to 44.2%) |
| True odds (the ceiling) | 25.0% (24.0% to 25.9%) | 38.9% (37.5% to 40.2%) | 56.5% (55.1% to 57.8%) |

## Twin orders: 422, of 422 customers

26.8% (23.0% to 30.6%) came back. Saying that of every order would give a log loss of 0.581 (0.543 to 0.619).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.546 (0.483 to 0.605) | 0.610 (0.555 to 0.666) | 0.609 (0.543 to 0.674) | 8.3 (7.3 to 9.4) | -8.3 (-9.4 to -7.2) |
| GBM | 0.664 (0.609 to 0.711) | 0.645 (0.588 to 0.705) | 0.580 (0.518 to 0.642) | 6.8 (5.8 to 7.9) | -6.8 (-7.9 to -5.8) |
| Google | 0.629 (0.574 to 0.678) | 0.660 (0.602 to 0.715) | 0.636 (0.578 to 0.694) | 10.0 (8.5 to 12.3) | +9.8 (+7.5 to +12.0) |
| GBM + Google | 0.725 (0.678 to 0.768) | 0.665 (0.607 to 0.724) | 0.565 (0.508 to 0.624) | 6.9 (5.8 to 8.0) | -6.8 (-7.9 to -5.7) |
| GBM, same formula without Google | 0.664 (0.609 to 0.711) | 0.645 (0.588 to 0.705) | 0.587 (0.523 to 0.651) | 8.6 (7.5 to 9.6) | -8.6 (-9.6 to -7.5) |
| GBM, tables only | 0.550 (0.487 to 0.608) | 0.611 (0.555 to 0.668) | 0.609 (0.541 to 0.677) | 8.8 (7.8 to 9.9) | -8.8 (-9.9 to -7.8) |
| GBM told the facts by hand | 0.785 (0.746 to 0.820) | 0.690 (0.632 to 0.747) | 0.537 (0.486 to 0.588) | 1.6 (1.1 to 3.0) | -1.4 (-2.5 to -0.2) |
| Google, tables only | 0.556 (0.494 to 0.614) | 0.625 (0.567 to 0.684) | 0.597 (0.531 to 0.660) | 6.7 (5.7 to 7.9) | -6.7 (-7.9 to -5.5) |
| Average of GBM and Google | 0.686 (0.637 to 0.733) | 0.672 (0.613 to 0.729) | 0.551 (0.504 to 0.597) | 3.3 (2.5 to 4.9) | +1.5 (-0.1 to +2.9) |
| The product's past return rate | 0.489 (0.423 to 0.547) | 0.585 (0.531 to 0.639) | 0.623 (0.555 to 0.692) | 8.9 (7.8 to 10.0) | -8.9 (-10.0 to -7.8) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.784 (0.732 to 0.835) | 0.474 (0.423 to 0.527) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.118 (-0.148 to -0.091) | -0.035 (-0.059 to -0.011) | +0.029 (+0.016 to +0.043) |
| Regression minus Google | -0.083 (-0.154 to -0.016) | -0.050 (-0.112 to +0.014) | -0.027 (-0.104 to +0.047) |
| Regression minus GBM + Google | -0.179 (-0.218 to -0.147) | -0.055 (-0.086 to -0.023) | +0.044 (+0.026 to +0.061) |
| GBM minus Google | +0.035 (-0.025 to +0.093) | -0.015 (-0.066 to +0.042) | -0.056 (-0.127 to +0.011) |
| GBM minus GBM + Google | -0.062 (-0.077 to -0.049) | -0.020 (-0.034 to -0.005) | +0.014 (+0.006 to +0.024) |
| Google minus GBM + Google | -0.096 (-0.146 to -0.046) | -0.005 (-0.052 to +0.037) | +0.070 (+0.010 to +0.136) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.4% (8.9% to 11.5%) | 19.3% (16.8% to 21.6%) | 31.7% (29.1% to 34.8%) |
| GBM | 10.9% (9.8% to 12.3%) | 21.2% (18.9% to 23.3%) | 36.9% (33.8% to 39.6%) |
| Google | 7.4% (6.0% to 9.2%) | 17.0% (14.4% to 19.1%) | 30.3% (27.4% to 33.2%) |
| GBM + Google | 12.0% (10.7% to 13.3%) | 21.6% (19.8% to 23.6%) | 38.0% (35.0% to 40.5%) |
| GBM, same formula without Google | 10.9% (9.8% to 12.3%) | 21.2% (18.9% to 23.3%) | 36.9% (33.8% to 39.6%) |
| GBM, tables only | 9.9% (8.3% to 11.4%) | 19.6% (16.7% to 21.5%) | 32.6% (29.9% to 35.5%) |
| GBM told the facts by hand | 11.6% (10.1% to 12.9%) | 22.7% (20.7% to 24.6%) | 39.1% (36.9% to 42.0%) |
| Google, tables only | 9.8% (8.2% to 11.4%) | 18.4% (16.4% to 21.2%) | 33.7% (31.0% to 36.4%) |
| Average of GBM and Google | 12.0% (10.4% to 13.1%) | 20.0% (17.9% to 22.1%) | 33.2% (31.0% to 36.5%) |
| The product's past return rate | 9.1% (7.9% to 10.2%) | 16.4% (14.7% to 18.0%) | 31.0% (28.3% to 32.7%) |
| True odds (the ceiling) | 14.7% (13.8% to 15.5%) | 27.0% (25.5% to 28.2%) | 46.5% (44.6% to 48.2%) |

## Twins: 211 pairs, 172 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 172 | All pairs, 211 | The other customer told something that is no problem with this product, 104 | The other customer told only of something that is over, and said so, 37 | The other customer told only of somebody else's problem, 31 | The other customer told nothing on the subject, 39 |
|---|---|---|---|---|---|---|
| Regression | 59.9% (52.3% to 66.9%) | 56.4% (49.6% to 63.0%) | 59.6% (50.0% to 69.2%) | 64.9% (48.6% to 81.1%) | 54.8% (37.8% to 71.0%) | 41.0% (25.6% to 56.6%) |
| GBM | 79.7% (73.0% to 85.5%) | 74.4% (68.1% to 80.1%) | 78.8% (70.0% to 86.5%) | 81.1% (65.8% to 91.9%) | 80.7% (63.7% to 93.5%) | 51.3% (36.2% to 66.7%) |
| Google | 87.8% (82.1% to 92.4%) | 86.7% (81.5% to 91.5%) | 85.6% (77.6% to 92.3%) | 94.6% (82.3% to 100.0%) | 87.1% (71.2% to 96.8%) | 82.0% (67.3% to 92.3%) |
| GBM + Google | 88.4% (82.7% to 93.0%) | 86.3% (81.0% to 91.0%) | 87.5% (79.8% to 93.3%) | 86.5% (72.0% to 97.3%) | 93.5% (79.3% to 100.0%) | 76.9% (61.7% to 89.7%) |
| GBM, same formula without Google | 79.7% (73.0% to 85.5%) | 74.4% (68.1% to 80.1%) | 78.8% (70.0% to 86.5%) | 81.1% (65.8% to 91.9%) | 80.7% (63.7% to 93.5%) | 51.3% (36.2% to 66.7%) |
| GBM, tables only | 61.6% (54.2% to 68.6%) | 56.9% (50.1% to 63.5%) | 59.6% (50.0% to 69.2%) | 64.9% (48.6% to 81.1%) | 64.5% (46.9% to 80.7%) | 35.9% (20.5% to 51.6%) |
| GBM told the facts by hand | 93.0% (88.2% to 96.5%) | 91.5% (86.9% to 94.8%) | 98.1% (93.3% to 100.0%) | 75.7% (59.9% to 89.2%) | 96.8% (83.8% to 100.0%) | 84.6% (70.3% to 94.9%) |
| Google, tables only | 62.8% (55.2% to 69.8%) | 57.4% (50.6% to 64.0%) | 57.7% (48.1% to 66.8%) | 75.7% (59.9% to 89.2%) | 64.5% (45.2% to 80.7%) | 33.3% (20.5% to 49.0%) |
| Average of GBM and Google | 89.5% (84.1% to 94.2%) | 87.2% (82.0% to 91.9%) | 87.5% (79.8% to 93.3%) | 91.9% (78.7% to 100.0%) | 93.5% (79.3% to 100.0%) | 76.9% (61.7% to 89.7%) |
| The product's past return rate | 50.0% (42.6% to 57.4%) | 50.0% (43.3% to 56.7%) | 50.0% (40.6% to 59.4%) | 50.0% (34.7% to 65.3%) | 50.0% (33.4% to 66.6%) | 50.0% (35.0% to 65.0%) |
| True odds (the ceiling) | 97.7% (94.2% to 99.4%) | 97.6% (94.6% to 99.5%) | 97.1% (91.9% to 100.0%) | 100.0% (90.6% to 100.0%) | 96.8% (83.8% to 100.0%) | 97.4% (86.8% to 100.0%) |
| Google, no photos | 85.5% (79.4% to 90.7%) | 82.9% (77.3% to 87.7%) | 81.7% (73.2% to 88.5%) | 94.6% (82.3% to 100.0%) | 87.1% (71.2% to 96.8%) | 71.8% (56.2% to 84.6%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.3% (42.9% to 57.7%) | 50.2% (43.5% to 56.9%) |
| More returns refused | 49.7% (42.3% to 57.1%) | 49.8% (43.1% to 56.5%) |
| More text by the customer | 56.4% (48.8% to 63.6%) | 54.7% (48.0% to 61.3%) |
| More conversations | 52.0% (44.6% to 59.4%) | 50.7% (44.0% to 57.4%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 45 | 0.72 (0.48 to 0.85) | 0.75 (0.53 to 0.88) | 0.37 (0.07 to 0.62) | 0.75 (0.52 to 0.87) |
| Runs into something told in words only | 39 | 0.71 (0.44 to 0.87) | 0.73 (0.47 to 0.87) | 0.32 (-0.01 to 0.60) | 0.72 (0.44 to 0.86) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 5 | 0.70 | 0.90 | 0.70 | 0.90 |
| Runs into something never told | 60 | 0.70 (0.53 to 0.83) | 0.70 (0.53 to 0.83) | 0.67 (0.48 to 0.81) | 0.72 (0.55 to 0.84) |
| Runs into nothing | 2,400 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| False lead: told, but said to be over, or no problem here | 222 | 0.88 (0.84 to 0.92) | 0.87 (0.82 to 0.91) | 0.75 (0.67 to 0.82) | 0.87 (0.82 to 0.91) |
| Last contact by email | 890 | 0.83 (0.81 to 0.85) | 0.85 (0.82 to 0.86) | 0.77 (0.74 to 0.80) | 0.85 (0.83 to 0.86) |
| Last contact by chat | 603 | 0.80 (0.76 to 0.83) | 0.80 (0.77 to 0.84) | 0.73 (0.69 to 0.77) | 0.81 (0.77 to 0.84) |
| Last contact by phone | 1,012 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.87) | 0.77 (0.74 to 0.80) | 0.86 (0.83 to 0.87) |
| 1 conversation | 410 | 0.78 (0.74 to 0.82) | 0.80 (0.75 to 0.84) | 0.75 (0.70 to 0.80) | 0.80 (0.76 to 0.84) |
| 2 or 3 conversations | 693 | 0.83 (0.81 to 0.86) | 0.84 (0.81 to 0.86) | 0.78 (0.74 to 0.81) | 0.84 (0.81 to 0.86) |
| 4 to 7 conversations | 718 | 0.82 (0.79 to 0.85) | 0.83 (0.81 to 0.86) | 0.75 (0.71 to 0.79) | 0.83 (0.80 to 0.85) |
| 8 or more conversations | 684 | 0.87 (0.85 to 0.89) | 0.88 (0.86 to 0.90) | 0.78 (0.74 to 0.81) | 0.88 (0.86 to 0.90) |
| Was denied a return before | 482 | 0.83 (0.79 to 0.86) | 0.83 (0.80 to 0.87) | 0.73 (0.67 to 0.77) | 0.83 (0.79 to 0.86) |
| Told the shop a fact while being denied a return (few) | 6 | 0.60 | 0.89 | 0.77 | 0.94 |
| Never denied a return | 2,023 | 0.83 (0.81 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.83 to 0.86) |
| Had an approved return that was never sent | 514 | 0.83 (0.79 to 0.86) | 0.84 (0.81 to 0.87) | 0.77 (0.73 to 0.81) | 0.84 (0.81 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 3 | 1.00 | 1.00 | 1.00 | 1.00 |
| No approved return left unsent | 1,991 | 0.83 (0.82 to 0.85) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| Customer for less than a year | 318 | 0.77 (0.71 to 0.81) | 0.77 (0.72 to 0.82) | 0.69 (0.62 to 0.75) | 0.77 (0.71 to 0.82) |
| Customer for a year or more | 2,187 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| On sale for less than 3 months | 145 | 0.77 (0.68 to 0.84) | 0.79 (0.71 to 0.85) | 0.65 (0.54 to 0.73) | 0.78 (0.70 to 0.85) |
| On sale for 3 months or more | 2,360 | 0.83 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.83 to 0.86) |
| No photo in any conversation | 1,557 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.85) |
| At least one photo | 948 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.74 to 0.80) | 0.86 (0.84 to 0.88) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 195 | 79.5% (73.3% to 85.0%) | 158 | 91.8% (86.4% to 95.6%) | 84.2% (77.7% to 89.2%) |
| told by photo only | 48 | 37.5% (22.9% to 51.6%) | 47 | 72.3% (58.2% to 85.1%) | 42.5% (27.7% to 57.5%) |
| told in words and by photo (few) | 11 | 54.5% (27.3% to 81.8%) | 6 | 66.7% | 66.7% |
| never told | 57 | 3.5% (0.0% to 11.9%) | 0 | - | - |
| told less than 3 months ago (few) | 18 | 66.7% (43.8% to 88.9%) | 6 | 100.0% | 66.7% |
| told 3 to 12 months ago | 57 | 71.9% (59.2% to 82.5%) | 47 | 91.5% (80.1% to 97.9%) | 63.8% (48.9% to 76.6%) |
| told 1 to 2 years ago | 50 | 72.0% (58.0% to 84.0%) | 42 | 85.7% (72.2% to 95.2%) | 88.1% (75.0% to 97.6%) |
| told more than 2 years ago | 129 | 69.8% (61.3% to 77.7%) | 116 | 84.5% (76.8% to 90.5%) | 74.1% (65.5% to 82.8%) |
| told by email | 98 | 68.4% (58.2% to 77.5%) | 82 | 85.4% (76.1% to 92.7%) | 69.5% (58.9% to 79.3%) |
| told by chat | 70 | 67.1% (55.4% to 78.3%) | 58 | 81.0% (69.2% to 91.4%) | 65.5% (52.7% to 77.6%) |
| told by phone | 86 | 75.6% (65.5% to 83.8%) | 71 | 93.0% (84.5% to 98.6%) | 87.3% (77.6% to 94.4%) |
| told no fact while being denied a return | 245 | 70.2% (64.1% to 75.8%) | 202 | 87.6% (82.4% to 92.1%) | 73.8% (67.3% to 80.2%) |
| told a fact while being denied a return (few) | 9 | 77.8% | 9 | 66.7% | 88.9% |
| told no fact about a return approved but never sent | 251 | 70.5% (64.6% to 76.1%) | 210 | 86.7% (81.4% to 91.0%) | 74.3% (68.0% to 80.0%) |
| told a fact about a return approved but never sent (few) | 3 | 66.7% | 1 | 100.0% | 100.0% |
| 1 conversation | 40 | 75.0% (59.8% to 87.5%) | 36 | 86.1% (71.3% to 97.2%) | 77.8% (61.9% to 88.9%) |
| 2 or 3 conversations | 89 | 73.0% (63.0% to 81.2%) | 78 | 83.3% (73.1% to 91.0%) | 71.8% (61.0% to 82.0%) |
| 4 to 7 conversations | 73 | 68.5% (57.1% to 78.1%) | 63 | 87.3% (76.9% to 95.2%) | 82.5% (71.4% to 92.1%) |
| 8 or more conversations | 52 | 65.4% (51.7% to 77.4%) | 34 | 94.1% (80.9% to 100.0%) | 61.8% (44.1% to 76.5%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare (few) | 17 | 5.9% (0.0% to 27.0%) | 10 | 90.0% (59.6% to 100.0%) | 90.0% (59.6% to 100.0%) | 42 | 0.0% (0.0% to 9.4%) |
| petite (few) | 17 | 41.2% (17.6% to 64.7%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 21 | 4.8% (0.0% to 22.7%) |
| tall (few) | 17 | 52.9% (29.4% to 76.5%) | 14 | 78.6% (52.4% to 92.9%) | 64.3% (38.8% to 85.7%) | 12 | 0.0% (0.0% to 24.2%) |
| iphone_home (few) | 16 | 87.5% (64.0% to 100.0%) | 14 | 100.0% (78.5% to 100.0%) | 100.0% (78.5% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| hates_assembly (few) | 14 | 50.0% (26.8% to 73.2%) | 13 | 69.2% (38.5% to 92.3%) | 53.8% (29.1% to 76.9%) | 2 | 0.0% |
| no_apps (few) | 12 | 100.0% (75.8% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 91.7% (64.6% to 100.0%) | 6 | 0.0% |
| android_home (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 100.0% (72.2% to 100.0%) | 18 | 0.0% (0.0% to 17.6%) |
| wide_feet (few) | 11 | 100.0% (74.1% to 100.0%) | 7 | 100.0% | 85.7% | 10 | 10.0% |
| vegan (few) | 10 | 100.0% (72.2% to 100.0%) | 6 | 100.0% | 100.0% | 16 | 18.8% (0.0% to 43.0%) |
| helps_parent (few) | 9 | 11.1% | 7 | 57.1% | 28.6% | 14 | 0.0% (0.0% to 22.8%) |
| wool_itch (few) | 9 | 100.0% | 8 | 87.5% | 75.0% | 19 | 0.0% (0.0% to 16.8%) |
| sleeps_hot (few) | 8 | 100.0% | 7 | 100.0% | 100.0% | 3 | 33.3% |
| tiny_counter (few) | 8 | 87.5% | 8 | 87.5% | 62.5% | 11 | 0.0% (0.0% to 25.9%) |
| between_sizes (few) | 7 | 71.4% | 5 | 80.0% | 60.0% | 25 | 12.0% (0.0% to 30.0%) |
| hates_synthetics (few) | 7 | 71.4% | 5 | 100.0% | 80.0% | 30 | 6.7% (0.0% to 21.4%) |
| low_sugar (few) | 7 | 71.4% | 4 | 100.0% | 75.0% | 7 | 0.0% |
| induction_hob (few) | 6 | 100.0% | 6 | 100.0% | 66.7% | 7 | 0.0% |
| no_plastic_food (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| small_hands (few) | 6 | 66.7% | 6 | 66.7% | 66.7% | 3 | 0.0% |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 4 | 0.0% |
| no_outdoor_space (few) | 5 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| one_event (few) | 5 | 0.0% | 5 | 80.0% | 60.0% | 8 | 0.0% |
| partner_vetoes (few) | 5 | 80.0% | 4 | 100.0% | 50.0% | 15 | 0.0% (0.0% to 21.5%) |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 6 | 0.0% |
| low_vision (few) | 4 | 75.0% | 3 | 66.7% | 66.7% | 7 | 0.0% |
| nickel_allergy (few) | 4 | 100.0% | 4 | 75.0% | 25.0% | 3 | 0.0% |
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
| everyday | 2,397 | 43 | 0.958 (0.920 to 0.983) | 62.8% (47.6% to 76.7%) | 1.0% (0.6% to 1.5%) |
| twins | 422 | 211 | 0.924 (0.896 to 0.946) | 72.0% (65.6% to 77.7%) | 3.3% (0.9% to 6.7%) |

### What the photos add

Everyday orders with a photo in view, 948: ranking score 0.768 (0.735 to 0.796) with photos, 0.778 (0.746 to 0.805) without, difference -0.010 (-0.020 to -0.001).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 158 | 91.8% (86.4% to 95.6%) | 91.8% (86.4% to 95.6%) | +0.0 (-2.0 to +2.0) |
| told by photo only | 47 | 72.3% (58.2% to 85.1%) | 53.2% (38.3% to 68.1%) | +19.1 (+6.3 to +31.9) |
| told in words and by photo (few) | 6 | 66.7% | 83.3% | -16.7 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 68 | 39 | -0.06 (-0.23 to +0.12) | -0.01 (-0.16 to +0.15) | -0.07 (-0.22 to +0.09) |
| twins, over or somebody else's, against all others | 68 | 143 | -0.21 (-0.37 to -0.05) | -0.05 (-0.18 to +0.08) | -0.10 (-0.23 to +0.02) |
| twins, over | 37 | 39 | -0.09 (-0.32 to +0.12) | +0.02 (-0.15 to +0.19) | -0.08 (-0.24 to +0.09) |
| twins, somebody else's | 31 | 39 | -0.02 (-0.23 to +0.18) | -0.03 (-0.23 to +0.18) | -0.04 (-0.25 to +0.17) |
| twins, no problem with this product | 104 | 39 | +0.17 (-0.03 to +0.37) | +0.03 (-0.12 to +0.19) | +0.03 (-0.13 to +0.19) |
| everyday, any | 203 | 2094 | +0.10 (-0.00 to +0.20) | +0.01 (-0.06 to +0.09) | +0.01 (-0.06 to +0.09) |
| everyday, over | 3 | 2094 | -0.37 (-2.17 to +0.97) | +0.01 (-1.01 to +0.79) | -0.18 (-1.01 to +0.48) |
| everyday, no problem with this product | 200 | 2094 | +0.10 (+0.01 to +0.20) | +0.01 (-0.07 to +0.09) | +0.01 (-0.07 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 2,928 | 0 | 0 | 20,253,076 | 5,248 | 41,484 | 0.63 |
| test | tables | 2,928 | 0 | 0 | 12,179,749 | 3,248 | 24,889 | 0.48 |
| test | no_photos | 1,104 | 0 | 0 | 9,994,719 | 7,664 | 39,844 | 0.58 |
| past | messy | 1,481 | 0 | 0 | 6,303,473 | 3,178 | 27,240 | 0.52 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KKVSNYCYA2S | Petite Belted Trench Coat | 22% | 25% | 56% | 27% | 33% | no |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 27% | 71% | yes |
| Twins: told something that is no problem with this product | KDNTER7CX7V | Video Doorbell, 2K, Battery Powered | 11% | 9% | 19% | 10% | 3% | no |
| Twins: told only old news or somebody else's problem | K93ZBJBVXJ2 | Fleece Donut Dog Bed, 30 in | 11% | 10% | 16% | 11% | 6% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 17% | 7% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 14% | 53% | yes |
| Everyday: runs into something a photo showed | KCJYYG6G93F | Plastic Food Container Set, 40 Pieces | 10% | 14% | 15% | 14% | 23% | no |
| Everyday: runs into something never told | K5N6VMXJBBE | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 24% | 54% | yes |
| Everyday: a false lead | KZXM3YPN6NB | Men's Trucker Jacket, Sherpa Lined | 19% | 20% | 12% | 18% | 86% | yes |
| Everyday: runs into nothing and came back | K228Z9WGR6P | Double-Six Domino Set in Tin | 13% | 14% | 19% | 14% | 20% | yes |
| Everyday: runs into nothing and was kept | KJXMC8Q36R4 | Home Tool Kit, 148 Pieces | 10% | 10% | 11% | 10% | 12% | no |
| All test orders: the customer told a fact while being denied a return | KDF22MQZGE9 | Women's Crewneck T-Shirt, 2-Pack | 18% | 25% | 18% | 22% | 32% | no |
