# Report: live-test

> **PROVISIONAL: 609 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 300 of 9,410 past orders.**

Made 2026-12-28 21:15 UTC from 609 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.071 (-0.105 to -0.041), n = 519 of 481 customers<br>What M1 can show is limited: 11 of these orders (2.1% (1.0% to 3.8%)) run into something the customer had told. Knowing all of that perfectly adds 0.028 (0.009 to 0.049) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.066 (-0.101 to -0.031), n = 519 of 481 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.025 (-0.043 to -0.007), n = 519 of 481 customers<br>With doubt about the formula's weights: -0.025 (-0.147 to +0.097). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.018 (-0.039 to +0.003), n = 519 of 481 customers<br>The gain is too small to matter. |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | undecided, so far | Google, hard twins: right twins 89.5% (75.9% to 97.4%), n = 38<br>Google minus GBM, hard twins: right twins +15.8 (-0.2 to +31.6) points, n = 38<br>Hard pairs whose other customer told of something harmless here (few), 24: Google 83.3% (64.1% to 95.8%), GBM 70.8% (50.8% to 87.5%).<br>Hard pairs whose other customer told of something over, and said so (few), 5: Google 100.0%, GBM 80.0%.<br>Of these, an agent answered that it does not stand in the way (few), 4: Google 100.0%, GBM 75.0%.<br>Of these, an agent did not answer that it does not stand in the way (few), 1: Google 100.0%, GBM 100.0%.<br>Hard pairs whose other customer told of somebody else's problem (few), 9: Google 100.0%, GBM 77.8%. |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.6 (2.6 to 4.6) points, n = 519 of 481 customers<br>Google, everyday: too high (+) or too low (-) by +3.6 (+2.6 to +4.6) points, n = 519 of 481 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 87.5%, n = 8<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 75.0%, n = 8<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +12.5 points, n = 8<br>Too few customers or pairs for a verdict.<br>These 8 pairs (few): 87.5% with photos, 75.0% without. The photos move Google from the wrong customer to the right one in 1 pairs and from the right one to the wrong one in 0.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 5 pairs (few) remain without the 3 in which a customer's words describe another view than the picture: 100.0% with photos, 100.0% without. The photos move Google from the wrong customer to the right one in 0 pairs and from the right one to the wrong one in 0.<br>All 8 hard pairs told by photo only (few): 87.5% with photos, 75.0% without. The photos move Google from the wrong customer to the right one in 1 pairs and from the right one to the wrong one in 0. Merely noticing who sent a photo of some circumstance is right in 50.0% of them. |
| 7 | Is it fooled by old news and other people's problems? | undecided, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.224 (-0.566 to 0.138), n = 7<br>Too few customers or pairs for a verdict. |
| 8 | Is it worth turning conversations into columns for the GBM? | undecided, so far | GBM minus GBM, tables only, everyday: ranking score +0.006 (-0.003 to +0.016), n = 519 of 481 customers |

## Everyday orders: 519, of 481 customers

Orders of one customer are alike, so they tell as much as 495 independent orders would about the true odds, and as 517 about what came back.

14.4% (11.4% to 17.4%) came back. Saying that of every order would give a log loss of 0.413 (0.359 to 0.466).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.805 (0.764 to 0.838) | 0.719 (0.651 to 0.782) | 0.374 (0.319 to 0.427) | 0.7 (0.5 to 1.7) | +0.6 (-0.4 to +1.5) |
| GBM | 0.824 (0.791 to 0.852) | 0.713 (0.648 to 0.775) | 0.377 (0.321 to 0.431) | 0.6 (0.5 to 1.7) | +0.6 (-0.3 to +1.5) |
| Google | 0.753 (0.706 to 0.791) | 0.686 (0.617 to 0.752) | 0.393 (0.340 to 0.443) | 3.6 (2.6 to 4.6) | +3.6 (+2.6 to +4.6) |
| GBM + Google | 0.799 (0.759 to 0.832) | 0.695 (0.625 to 0.760) | 0.398 (0.335 to 0.459) | 3.7 (2.8 to 4.8) | -3.0 (-4.1 to -2.0) |
| GBM, same formula without Google | 0.824 (0.791 to 0.852) | 0.713 (0.648 to 0.775) | 0.392 (0.333 to 0.452) | 4.1 (3.1 to 5.1) | -2.8 (-3.9 to -1.8) |
| GBM, tables only | 0.818 (0.782 to 0.849) | 0.714 (0.647 to 0.776) | 0.377 (0.322 to 0.430) | 0.8 (0.6 to 1.8) | +0.7 (-0.3 to +1.5) |
| GBM told the facts by hand | 0.831 (0.797 to 0.858) | 0.721 (0.656 to 0.781) | 0.374 (0.319 to 0.427) | 0.7 (0.6 to 1.8) | +0.5 (-0.3 to +1.4) |
| Google, tables only | 0.771 (0.728 to 0.807) | 0.708 (0.639 to 0.771) | 0.381 (0.326 to 0.434) | 2.2 (1.4 to 3.1) | +1.6 (+0.7 to +2.6) |
| Average of GBM and Google | 0.807 (0.769 to 0.839) | 0.702 (0.634 to 0.764) | 0.381 (0.328 to 0.432) | 2.2 (1.4 to 3.1) | +2.1 (+1.2 to +3.0) |
| The product's past return rate | 0.733 (0.684 to 0.774) | 0.702 (0.634 to 0.766) | 0.381 (0.325 to 0.436) | 1.0 (0.6 to 2.0) | +0.5 (-0.4 to +1.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.774 (0.719 to 0.828) | 0.350 (0.295 to 0.405) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.019 (-0.032 to -0.007) | +0.006 (-0.008 to +0.019) | -0.003 (-0.008 to +0.002) |
| Regression minus Google | +0.053 (+0.020 to +0.086) | +0.033 (-0.004 to +0.070) | -0.019 (-0.035 to -0.003) |
| Regression minus GBM + Google | +0.006 (-0.014 to +0.025) | +0.024 (-0.003 to +0.050) | -0.023 (-0.043 to -0.004) |
| GBM minus Google | +0.071 (+0.041 to +0.105) | +0.028 (-0.006 to +0.060) | -0.015 (-0.030 to +0.000) |
| GBM minus GBM + Google | +0.025 (+0.007 to +0.043) | +0.018 (-0.004 to +0.040) | -0.020 (-0.040 to -0.001) |
| Google minus GBM + Google | -0.047 (-0.075 to -0.022) | -0.010 (-0.036 to +0.017) | -0.004 (-0.029 to +0.020) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 14.8% (11.4% to 17.8%) | 25.7% (21.8% to 29.2%) | 44.7% (40.2% to 48.1%) |
| GBM | 14.8% (11.2% to 17.4%) | 26.9% (22.0% to 29.9%) | 45.3% (41.5% to 49.2%) |
| Google | 13.0% (9.9% to 16.7%) | 25.2% (20.4% to 28.8%) | 44.6% (40.5% to 48.4%) |
| GBM + Google | 14.9% (11.6% to 18.2%) | 26.3% (22.4% to 30.0%) | 45.0% (40.9% to 48.5%) |
| GBM, same formula without Google | 14.8% (11.2% to 17.4%) | 26.9% (22.0% to 29.9%) | 45.3% (41.5% to 49.2%) |
| GBM, tables only | 14.2% (11.6% to 17.6%) | 26.6% (22.8% to 30.2%) | 44.6% (40.8% to 48.7%) |
| GBM told the facts by hand | 14.6% (11.9% to 18.0%) | 26.4% (22.7% to 30.4%) | 45.6% (41.7% to 49.4%) |
| Google, tables only | 14.7% (11.5% to 17.8%) | 26.7% (22.8% to 30.7%) | 44.5% (40.8% to 48.7%) |
| Average of GBM and Google | 14.3% (11.1% to 18.0%) | 27.3% (22.7% to 30.6%) | 44.6% (40.7% to 48.8%) |
| The product's past return rate | 14.5% (11.0% to 18.1%) | 25.0% (20.9% to 28.8%) | 42.1% (38.2% to 46.4%) |
| True odds (the ceiling) | 23.1% (20.8% to 25.1%) | 36.6% (33.8% to 39.3%) | 54.9% (52.1% to 57.5%) |

## Twin orders: 90, of 90 customers

30.0% (21.1% to 37.8%) came back. Saying that of every order would give a log loss of 0.611 (0.535 to 0.677).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.448 (0.277 to 0.591) | 0.541 (0.424 to 0.657) | 0.704 (0.549 to 0.858) | 9.2 (7.2 to 11.7) | -9.2 (-11.4 to -7.0) |
| GBM | 0.566 (0.403 to 0.704) | 0.602 (0.483 to 0.726) | 0.665 (0.521 to 0.813) | 8.0 (5.9 to 10.1) | -8.0 (-10.1 to -5.8) |
| Google | 0.548 (0.420 to 0.672) | 0.727 (0.620 to 0.841) | 0.561 (0.452 to 0.675) | 8.6 (6.1 to 14.2) | +5.9 (+1.4 to +11.0) |
| GBM + Google | 0.473 (0.303 to 0.621) | 0.648 (0.528 to 0.772) | 0.728 (0.553 to 0.897) | 14.7 (11.8 to 17.7) | -14.7 (-17.7 to -11.8) |
| GBM, same formula without Google | 0.566 (0.403 to 0.704) | 0.602 (0.483 to 0.726) | 0.717 (0.550 to 0.884) | 13.7 (11.1 to 16.4) | -13.7 (-16.4 to -11.0) |
| GBM, tables only | 0.461 (0.280 to 0.606) | 0.538 (0.421 to 0.652) | 0.710 (0.554 to 0.868) | 9.7 (7.8 to 12.2) | -9.7 (-11.9 to -7.5) |
| GBM told the facts by hand | 0.736 (0.624 to 0.827) | 0.673 (0.555 to 0.791) | 0.583 (0.476 to 0.697) | 3.8 (2.3 to 6.4) | -3.0 (-5.1 to -0.8) |
| Google, tables only | 0.508 (0.356 to 0.632) | 0.579 (0.450 to 0.710) | 0.672 (0.519 to 0.829) | 8.8 (6.7 to 11.5) | -8.7 (-10.9 to -6.4) |
| Average of GBM and Google | 0.583 (0.455 to 0.702) | 0.703 (0.593 to 0.819) | 0.561 (0.461 to 0.665) | 3.9 (2.3 to 7.5) | -1.0 (-4.0 to +2.3) |
| The product's past return rate | 0.462 (0.300 to 0.593) | 0.560 (0.444 to 0.677) | 0.690 (0.538 to 0.843) | 8.9 (6.6 to 11.3) | -8.9 (-11.3 to -6.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.716 to 0.894) | 0.482 (0.397 to 0.583) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.118 (-0.200 to -0.059) | -0.061 (-0.122 to -0.005) | +0.039 (+0.011 to +0.067) |
| Regression minus Google | -0.100 (-0.288 to +0.074) | -0.186 (-0.321 to -0.059) | +0.143 (+0.000 to +0.286) |
| Regression minus GBM + Google | -0.025 (-0.147 to +0.083) | -0.107 (-0.205 to -0.020) | -0.024 (-0.078 to +0.029) |
| GBM minus Google | +0.018 (-0.147 to +0.175) | -0.125 (-0.254 to +0.001) | +0.103 (-0.026 to +0.234) |
| GBM minus GBM + Google | +0.093 (-0.007 to +0.182) | -0.046 (-0.128 to +0.035) | -0.063 (-0.127 to -0.004) |
| Google minus GBM + Google | +0.075 (-0.053 to +0.207) | +0.079 (-0.019 to +0.184) | -0.167 (-0.310 to -0.016) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.6% (3.6% to 12.8%) | 14.7% (9.2% to 20.0%) | 27.9% (21.2% to 35.6%) |
| GBM | 10.1% (5.6% to 14.2%) | 19.3% (12.4% to 24.8%) | 32.2% (25.2% to 39.6%) |
| Google | 3.8% (2.5% to 7.6%) | 11.4% (7.3% to 16.3%) | 31.2% (24.3% to 36.0%) |
| GBM + Google | 9.2% (5.6% to 13.3%) | 21.6% (15.1% to 24.8%) | 33.6% (27.8% to 40.6%) |
| GBM, same formula without Google | 10.1% (5.6% to 14.2%) | 19.3% (12.4% to 24.8%) | 32.2% (25.2% to 39.6%) |
| GBM, tables only | 8.1% (3.1% to 11.9%) | 14.0% (9.1% to 20.2%) | 29.1% (22.2% to 35.4%) |
| GBM told the facts by hand | 11.7% (8.8% to 14.6%) | 22.0% (17.4% to 26.4%) | 39.3% (33.1% to 44.4%) |
| Google, tables only | 11.3% (7.3% to 14.1%) | 18.0% (11.9% to 24.1%) | 28.8% (24.0% to 35.4%) |
| Average of GBM and Google | 7.8% (4.7% to 10.8%) | 14.4% (10.3% to 19.6%) | 32.6% (25.6% to 37.3%) |
| The product's past return rate | 8.6% (6.9% to 9.8%) | 16.0% (12.7% to 18.3%) | 26.9% (22.7% to 32.4%) |
| True odds (the ceiling) | 13.9% (12.1% to 15.5%) | 25.6% (22.7% to 28.5%) | 44.6% (40.4% to 48.6%) |

## Twins: 45 pairs, 38 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 38 | All pairs, 45 | The other customer told something that is no problem with this product (few), 24 | The other customer told only of something that is over, and said so (few), 5 | The other customer told only of somebody else's problem (few), 9 | The other customer told nothing on the subject (few), 7 |
|---|---|---|---|---|---|---|
| Regression | 52.6% (36.8% to 68.4%) | 44.4% (28.9% to 60.0%) | 54.2% (33.3% to 75.0%) | 80.0% | 33.3% | 0.0% |
| GBM | 73.7% (57.9% to 86.8%) | 64.4% (49.8% to 77.8%) | 70.8% (50.0% to 87.5%) | 80.0% | 77.8% | 14.3% |
| Google | 89.5% (75.9% to 97.4%) | 84.4% (71.2% to 93.3%) | 83.3% (64.1% to 95.8%) | 100.0% | 100.0% | 57.1% |
| GBM + Google | 68.4% (52.5% to 81.6%) | 62.2% (47.6% to 77.8%) | 66.7% (45.8% to 83.3%) | 80.0% | 66.7% | 28.6% |
| GBM, same formula without Google | 73.7% (57.9% to 86.8%) | 64.4% (49.8% to 77.8%) | 70.8% (50.0% to 87.5%) | 80.0% | 77.8% | 14.3% |
| GBM, tables only | 57.9% (42.1% to 73.7%) | 48.9% (33.3% to 64.4%) | 58.3% (37.5% to 79.2%) | 80.0% | 44.4% | 0.0% |
| GBM told the facts by hand | 94.7% (82.7% to 100.0%) | 91.1% (79.3% to 97.8%) | 95.8% (79.8% to 100.0%) | 80.0% | 100.0% | 71.4% |
| Google, tables only | 63.2% (47.3% to 76.6%) | 53.3% (37.8% to 67.1%) | 62.5% (41.7% to 79.2%) | 80.0% | 55.6% | 0.0% |
| Average of GBM and Google | 92.1% (79.2% to 100.0%) | 84.4% (71.2% to 93.3%) | 87.5% (69.0% to 100.0%) | 100.0% | 100.0% | 42.9% |
| The product's past return rate | 50.0% (34.8% to 65.1%) | 50.0% (36.0% to 64.0%) | 50.0% (31.4% to 68.6%) | 50.0% | 50.0% | 50.0% |
| True odds (the ceiling) | 100.0% (90.8% to 100.0%) | 100.0% (92.1% to 100.0%) | 100.0% (86.2% to 100.0%) | 100.0% | 100.0% | 100.0% |
| Google, no photos | 86.8% (72.7% to 97.4%) | 75.6% (61.3% to 86.7%) | 79.2% (59.5% to 95.8%) | 100.0% | 100.0% | 14.3% |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 51.3% (36.0% to 66.3%) | 51.1% (37.0% to 65.0%) |
| More returns refused | 50.0% (34.8% to 65.1%) | 50.0% (36.0% to 64.0%) |
| More text by the customer | 63.2% (47.3% to 76.6%) | 62.2% (46.7% to 77.8%) |
| More conversations | 50.0% (34.8% to 65.1%) | 51.1% (37.0% to 65.0%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told (few) | 11 | 0.83 (0.37 to 0.97) | 0.81 (0.31 to 0.97) | 0.51 (-0.09 to 0.91) | 0.73 (0.13 to 0.94) |
| Runs into something told in words only (few) | 9 | 0.87 | 0.83 | 0.43 | 0.75 |
| Runs into something told by photo only (few) | 0 | - | - | - | - |
| Runs into something told in words and by photo (few) | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| Runs into something never told (few) | 14 | 0.85 (0.58 to 0.96) | 0.82 (0.51 to 0.97) | 0.81 (0.50 to 0.96) | 0.82 (0.48 to 0.95) |
| Runs into nothing | 494 | 0.81 (0.77 to 0.85) | 0.83 (0.79 to 0.86) | 0.75 (0.70 to 0.79) | 0.81 (0.77 to 0.84) |
| False lead: told, but said to be over, or no problem here | 38 | 0.84 (0.63 to 0.94) | 0.86 (0.66 to 0.96) | 0.72 (0.45 to 0.88) | 0.85 (0.63 to 0.95) |
| Last contact by email | 195 | 0.82 (0.75 to 0.87) | 0.83 (0.77 to 0.87) | 0.78 (0.71 to 0.84) | 0.83 (0.77 to 0.87) |
| Last contact by chat | 134 | 0.72 (0.60 to 0.81) | 0.76 (0.66 to 0.84) | 0.71 (0.60 to 0.78) | 0.73 (0.61 to 0.81) |
| Last contact by phone | 190 | 0.84 (0.79 to 0.88) | 0.86 (0.81 to 0.89) | 0.75 (0.67 to 0.81) | 0.82 (0.77 to 0.86) |
| 1 conversation | 91 | 0.71 (0.58 to 0.82) | 0.75 (0.62 to 0.84) | 0.75 (0.62 to 0.84) | 0.75 (0.62 to 0.84) |
| 2 or 3 conversations | 143 | 0.86 (0.80 to 0.90) | 0.85 (0.79 to 0.89) | 0.79 (0.71 to 0.85) | 0.84 (0.77 to 0.88) |
| 4 to 7 conversations | 154 | 0.75 (0.66 to 0.83) | 0.80 (0.72 to 0.85) | 0.70 (0.60 to 0.78) | 0.75 (0.67 to 0.82) |
| 8 or more conversations | 131 | 0.86 (0.80 to 0.90) | 0.87 (0.81 to 0.90) | 0.76 (0.66 to 0.83) | 0.83 (0.75 to 0.88) |
| Was denied a return before | 95 | 0.84 (0.75 to 0.90) | 0.85 (0.77 to 0.90) | 0.73 (0.59 to 0.83) | 0.80 (0.70 to 0.87) |
| Told the shop a fact while being denied a return (few) | 0 | - | - | - | - |
| Never denied a return | 424 | 0.79 (0.75 to 0.83) | 0.81 (0.77 to 0.85) | 0.75 (0.71 to 0.80) | 0.79 (0.75 to 0.83) |
| Had an approved return that was never sent | 122 | 0.73 (0.60 to 0.82) | 0.76 (0.65 to 0.84) | 0.71 (0.59 to 0.80) | 0.75 (0.63 to 0.84) |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent | 397 | 0.82 (0.79 to 0.86) | 0.84 (0.81 to 0.87) | 0.77 (0.72 to 0.81) | 0.81 (0.77 to 0.85) |
| Customer for less than a year | 61 | 0.73 (0.56 to 0.84) | 0.73 (0.56 to 0.85) | 0.72 (0.54 to 0.84) | 0.71 (0.53 to 0.83) |
| Customer for a year or more | 458 | 0.81 (0.77 to 0.85) | 0.83 (0.80 to 0.86) | 0.76 (0.71 to 0.80) | 0.81 (0.77 to 0.84) |
| On sale for less than 3 months | 38 | 0.63 (0.38 to 0.79) | 0.70 (0.46 to 0.83) | 0.55 (0.25 to 0.75) | 0.58 (0.29 to 0.78) |
| On sale for 3 months or more | 481 | 0.82 (0.78 to 0.85) | 0.83 (0.80 to 0.86) | 0.77 (0.72 to 0.80) | 0.81 (0.78 to 0.85) |
| No photo in any conversation | 312 | 0.80 (0.75 to 0.85) | 0.82 (0.77 to 0.86) | 0.74 (0.67 to 0.79) | 0.78 (0.72 to 0.82) |
| At least one photo | 207 | 0.80 (0.73 to 0.85) | 0.82 (0.77 to 0.87) | 0.75 (0.68 to 0.81) | 0.81 (0.74 to 0.86) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 39 | 79.5% (64.5% to 92.3%) | 30 | 90.0% (74.4% to 100.0%) | 80.0% (62.7% to 93.3%) |
| told by photo only (few) | 14 | 21.4% (0.0% to 47.6%) | 14 | 71.4% (45.4% to 92.9%) | 28.6% (7.1% to 54.6%) |
| told in words and by photo (few) | 3 | 33.3% | 1 | 100.0% | 100.0% |
| never told (few) | 14 | 7.1% (0.0% to 31.5%) | 0 | - | - |
| told less than 3 months ago (few) | 5 | 60.0% | 1 | 100.0% | 0.0% |
| told 3 to 12 months ago (few) | 12 | 58.3% (31.9% to 83.3%) | 11 | 81.8% (52.3% to 100.0%) | 45.5% (18.2% to 72.7%) |
| told 1 to 2 years ago (few) | 7 | 42.9% | 6 | 100.0% | 83.3% |
| told more than 2 years ago | 32 | 68.8% (50.0% to 84.4%) | 27 | 81.5% (63.3% to 92.7%) | 70.4% (51.5% to 85.2%) |
| told by email (few) | 23 | 60.9% (39.1% to 78.4%) | 21 | 81.0% (60.0% to 95.2%) | 57.1% (33.3% to 76.2%) |
| told by chat (few) | 14 | 42.9% (21.4% to 71.4%) | 11 | 81.8% (52.3% to 100.0%) | 54.5% (27.3% to 81.8%) |
| told by phone (few) | 19 | 79.0% (56.7% to 94.7%) | 13 | 92.3% (66.7% to 100.0%) | 84.6% (57.8% to 100.0%) |
| told no fact while being denied a return | 56 | 62.5% (49.4% to 74.0%) | 45 | 84.4% (71.1% to 95.6%) | 64.4% (49.8% to 77.8%) |
| told a fact while being denied a return (few) | 0 | - | 0 | - | - |
| told no fact about a return approved but never sent | 56 | 62.5% (49.4% to 74.0%) | 45 | 84.4% (71.1% to 95.6%) | 64.4% (49.8% to 77.8%) |
| told a fact about a return approved but never sent (few) | 0 | - | 0 | - | - |
| 1 conversation (few) | 10 | 60.0% (30.0% to 90.0%) | 9 | 77.8% | 66.7% |
| 2 or 3 conversations (few) | 18 | 72.2% (49.1% to 88.9%) | 18 | 77.8% (54.8% to 94.4%) | 55.6% (33.3% to 77.8%) |
| 4 to 7 conversations (few) | 20 | 60.0% (38.7% to 80.0%) | 14 | 92.9% (68.5% to 100.0%) | 71.4% (45.4% to 92.9%) |
| 8 or more conversations (few) | 8 | 50.0% | 4 | 100.0% | 75.0% |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare (few) | 5 | 0.0% | 3 | 100.0% | 66.7% | 6 | 0.0% |
| tall (few) | 5 | 40.0% | 5 | 80.0% | 80.0% | 2 | 0.0% |
| big_dog (few) | 3 | 100.0% | 3 | 66.7% | 100.0% | 1 | 0.0% |
| hates_assembly (few) | 3 | 66.7% | 3 | 66.7% | 66.7% | 0 | - |
| iphone_home (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 7 | 0.0% |
| low_sugar (few) | 3 | 33.3% | 0 | - | - | 0 | - |
| no_apps (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 0 | - |
| android_home (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| between_sizes (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 3 | 0.0% |
| fragrance_sensitive (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 0 | - |
| one_event (few) | 2 | 0.0% | 2 | 50.0% | 0.0% | 0 | - |
| petite (few) | 2 | 0.0% | 0 | - | - | 7 | 0.0% |
| sleeps_hot (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| tiny_counter (few) | 2 | 100.0% | 2 | 100.0% | 50.0% | 2 | 0.0% |
| wide_feet (few) | 2 | 100.0% | 2 | 100.0% | 50.0% | 0 | - |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| gluten_free (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 1 | 0.0% |
| hates_synthetics (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 9 | 22.2% |
| heavy_chewer (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 3 | 0.0% |
| helps_parent (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 5 | 0.0% |
| induction_hob (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| mouthing_toddler (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| nickel_allergy (few) | 1 | 100.0% | 1 | 0.0% | 0.0% | 2 | 0.0% |
| no_drilling (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 1 | 0.0% |
| no_plastic_food (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 0 | - |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 0 | - |
| partner_vetoes (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 5 | 0.0% |
| small_apartment (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| small_hands (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| vegan (few) | 1 | 100.0% | 0 | - | - | 1 | 0.0% |
| wool_itch (few) | 1 | 100.0% | 0 | - | - | 3 | 0.0% |
| back_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| narrow_stairs (few) | 0 | - | 0 | - | - | 1 | 100.0% |
| no_caffeine (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| no_outdoor_space (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| noise_sensitive (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| old_tv (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| picky_cat (few) | 0 | - | 0 | - | - | 0 | - |
| sleeping_baby (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 495 | 11 | 0.921 (0.792 to 0.995) | 45.5% (18.2% to 72.7%) | 0.6% (0.0% to 1.8%) |
| twins | 90 | 45 | 0.900 (0.832 to 0.957) | 66.7% (52.1% to 80.0%) | 6.7% (0.0% to 17.9%) |

### What the photos add

Everyday orders with a photo in view, 206: ranking score 0.757 (0.687 to 0.816) with photos, 0.770 (0.702 to 0.826) without, difference -0.013 (-0.032 to +0.004).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 30 | 90.0% (74.4% to 100.0%) | 90.0% (74.4% to 100.0%) | +0.0 (-9.1 to +9.1) |
| told by photo only (few) | 14 | 71.4% (45.4% to 92.9%) | 42.9% (21.4% to 71.4%) | +28.6 (+4.5 to +50.0) |
| told in words and by photo (few) | 1 | 100.0% | 100.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 14 | 7 | -0.22 (-0.56 to +0.15) | -0.19 (-0.48 to +0.17) | -0.26 (-0.54 to +0.09) |
| twins, over or somebody else's, against all others | 14 | 31 | -0.23 (-0.55 to +0.10) | -0.20 (-0.47 to +0.08) | -0.27 (-0.54 to +0.01) |
| twins, over | 5 | 7 | -0.39 (-0.85 to +0.09) | -0.17 (-0.45 to +0.10) | -0.29 (-0.55 to -0.01) |
| twins, somebody else's | 9 | 7 | -0.14 (-0.54 to +0.30) | -0.20 (-0.54 to +0.31) | -0.24 (-0.59 to +0.25) |
| twins, no problem with this product | 24 | 7 | +0.00 (-0.33 to +0.37) | +0.01 (-0.28 to +0.32) | +0.01 (-0.27 to +0.31) |
| everyday, any | 32 | 438 | +0.13 (-0.06 to +0.32) | +0.12 (-0.08 to +0.32) | +0.12 (-0.08 to +0.33) |
| everyday, over | 0 | 438 | - | - | - |
| everyday, no problem with this product | 32 | 438 | +0.13 (-0.06 to +0.32) | +0.12 (-0.08 to +0.32) | +0.12 (-0.08 to +0.33) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 610 | 0 | 0 | 4,060,447 | 5,034 | 41,484 | 0.65 |
| test | tables | 616 | 0 | 0 | 2,449,200 | 3,152 | 22,357 | 0.47 |
| test | no_photos | 243 | 0 | 0 | 2,017,950 | 7,375 | 39,844 | 0.57 |
| past | messy | 300 | 0 | 0 | 1,353,422 | 3,564 | 24,806 | 0.53 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KVN5B3MJAZW | TV Stand for up to 65 in, Storage Cabinets | 24% | 28% | 46% | 13% | 36% | no |
| Twins: told by photo only | KR8TXAH68KY | Hoodie, Boxy Fit, Heavy Fleece | 21% | 19% | 30% | 11% | 47% | yes |
| Twins: told something that is no problem with this product | K3F83G4VMP8 | Raised Chew-Proof Cot Bed, 50 in | 11% | 8% | 16% | 8% | 4% | no |
| Twins: told only old news or somebody else's problem | KKGJVG2V6Q5 | Countertop Convection Oven, 10 Functions | 15% | 12% | 15% | 10% | 12% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 10% | 7% | no |
| Everyday: runs into something told in words | KQTH45GSFZH | Salted Caramels in Tin, 1 lb | 8% | 8% | 30% | 7% | 31% | no |
| Everyday: runs into something a photo showed | KC8EH7RKCEH | Bed Pillows, Standard, 2-Pack | 7% | 6% | 6% | 7% | 10% | yes |
| Everyday: runs into something never told | KK8XDE84Y5M | Men's Cashmere Half-Zip Sweater | 35% | 35% | 37% | 17% | 55% | no |
| Everyday: a false lead | KCXY3QZBRX2 | Universal Phone Grip and Stand | 13% | 11% | 12% | 9% | 8% | no |
| Everyday: runs into nothing and came back | KQKCFVRDAJZ | Kids' School Polo Shirts, 3-Pack | 32% | 28% | 16% | 13% | 20% | yes |
| Everyday: runs into nothing and was kept | KMB8S4JN9WS | Lick Mat and Slow Feeder Set | 12% | 12% | 11% | 10% | 3% | no |
