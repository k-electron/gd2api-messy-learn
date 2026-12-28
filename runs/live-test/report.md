# Report: live-test

> **PROVISIONAL: 548 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 300 of 9,410 past orders.**

Made 2026-12-28 20:55 UTC from 548 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.071 (-0.105 to -0.040), n = 464 of 432 customers<br>What M1 can show is limited: 9 of these orders (1.9% (0.9% to 3.6%)) run into something the customer had told. Knowing all of that perfectly adds 0.029 (0.009 to 0.054) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.067 (-0.102 to -0.032), n = 464 of 432 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.025 (-0.045 to -0.006), n = 464 of 432 customers<br>With doubt about the formula's weights: -0.025 (-0.162 to +0.112). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.021 (-0.045 to +0.003), n = 464 of 432 customers<br>The gain is too small to matter. |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | undecided, so far | Google, hard twins: right twins 89.2% (75.3% to 97.3%), n = 37<br>Google minus GBM, hard twins: right twins +16.2 (-0.2 to +32.4) points, n = 37<br>Hard pairs whose other customer told of something harmless here (few), 24: Google 83.3% (64.1% to 95.8%), GBM 70.8% (50.8% to 87.5%).<br>Hard pairs whose other customer told of something over, and said so (few), 4: Google 100.0%, GBM 75.0%.<br>Of these, an agent answered that it does not stand in the way (few), 3: Google 100.0%, GBM 66.7%.<br>Of these, an agent did not answer that it does not stand in the way (few), 1: Google 100.0%, GBM 100.0%.<br>Hard pairs whose other customer told of somebody else's problem (few), 9: Google 100.0%, GBM 77.8%. |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (2.2 to 4.3) points, n = 464 of 432 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+2.2 to +4.3) points, n = 464 of 432 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 87.5%, n = 8<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 75.0%, n = 8<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +12.5 points, n = 8<br>Too few customers or pairs for a verdict.<br>These 8 pairs (few): 87.5% with photos, 75.0% without. The photos move Google from the wrong customer to the right one in 1 pairs and from the right one to the wrong one in 0.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 5 pairs (few) remain without the 3 in which a customer's words describe another view than the picture: 100.0% with photos, 100.0% without. The photos move Google from the wrong customer to the right one in 0 pairs and from the right one to the wrong one in 0.<br>All 8 hard pairs told by photo only (few): 87.5% with photos, 75.0% without. The photos move Google from the wrong customer to the right one in 1 pairs and from the right one to the wrong one in 0. Merely noticing who sent a photo of some circumstance is right in 50.0% of them. |
| 7 | Is it fooled by old news and other people's problems? | undecided, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.173 (-0.631 to 0.287), n = 5<br>Too few customers or pairs for a verdict. |
| 8 | Is it worth turning conversations into columns for the GBM? | undecided, so far | GBM minus GBM, tables only, everyday: ranking score +0.005 (-0.005 to +0.017), n = 464 of 432 customers |

## Everyday orders: 464, of 432 customers

Orders of one customer are alike, so they tell as much as 448 independent orders would about the true odds, and as 460 about what came back.

14.7% (11.5% to 18.0%) came back. Saying that of every order would give a log loss of 0.417 (0.361 to 0.476).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.811 (0.769 to 0.845) | 0.733 (0.662 to 0.798) | 0.371 (0.316 to 0.431) | 0.4 (0.4 to 1.6) | +0.4 (-0.5 to +1.3) |
| GBM | 0.826 (0.789 to 0.856) | 0.726 (0.655 to 0.791) | 0.375 (0.319 to 0.435) | 0.6 (0.4 to 1.7) | +0.3 (-0.6 to +1.2) |
| Google | 0.755 (0.705 to 0.795) | 0.695 (0.624 to 0.763) | 0.390 (0.338 to 0.447) | 3.3 (2.2 to 4.3) | +3.3 (+2.2 to +4.3) |
| GBM + Google | 0.801 (0.760 to 0.835) | 0.703 (0.630 to 0.771) | 0.400 (0.336 to 0.469) | 3.9 (3.0 to 5.0) | -3.3 (-4.4 to -2.2) |
| GBM, same formula without Google | 0.826 (0.789 to 0.856) | 0.726 (0.655 to 0.791) | 0.394 (0.331 to 0.460) | 4.3 (3.3 to 5.5) | -3.1 (-4.2 to -2.0) |
| GBM, tables only | 0.821 (0.784 to 0.853) | 0.728 (0.657 to 0.793) | 0.374 (0.318 to 0.434) | 0.6 (0.5 to 1.8) | +0.4 (-0.5 to +1.3) |
| GBM told the facts by hand | 0.833 (0.798 to 0.862) | 0.733 (0.668 to 0.796) | 0.372 (0.315 to 0.431) | 0.7 (0.5 to 1.8) | +0.3 (-0.7 to +1.1) |
| Google, tables only | 0.776 (0.730 to 0.813) | 0.718 (0.648 to 0.783) | 0.379 (0.323 to 0.441) | 1.9 (1.1 to 2.9) | +1.3 (+0.3 to +2.3) |
| Average of GBM and Google | 0.812 (0.772 to 0.843) | 0.713 (0.642 to 0.778) | 0.379 (0.326 to 0.437) | 1.9 (1.2 to 2.8) | +1.8 (+0.9 to +2.7) |
| The product's past return rate | 0.735 (0.684 to 0.778) | 0.711 (0.640 to 0.778) | 0.381 (0.324 to 0.441) | 0.8 (0.5 to 2.0) | +0.3 (-0.7 to +1.3) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.776 (0.718 to 0.832) | 0.351 (0.295 to 0.411) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.015 (-0.029 to -0.003) | +0.007 (-0.006 to +0.021) | -0.004 (-0.009 to +0.002) |
| Regression minus Google | +0.056 (+0.022 to +0.091) | +0.038 (+0.001 to +0.079) | -0.019 (-0.035 to -0.002) |
| Regression minus GBM + Google | +0.009 (-0.011 to +0.030) | +0.030 (+0.004 to +0.059) | -0.028 (-0.050 to -0.008) |
| GBM minus Google | +0.071 (+0.040 to +0.105) | +0.031 (-0.005 to +0.067) | -0.015 (-0.031 to +0.001) |
| GBM minus GBM + Google | +0.025 (+0.006 to +0.045) | +0.022 (-0.000 to +0.047) | -0.025 (-0.045 to -0.005) |
| Google minus GBM + Google | -0.047 (-0.075 to -0.018) | -0.008 (-0.038 to +0.023) | -0.009 (-0.037 to +0.016) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (12.1% to 18.8%) | 26.2% (22.1% to 30.1%) | 44.8% (40.8% to 48.9%) |
| GBM | 15.4% (12.0% to 18.3%) | 27.9% (22.9% to 30.8%) | 46.0% (41.7% to 49.8%) |
| Google | 13.5% (10.5% to 17.4%) | 25.9% (21.7% to 29.6%) | 46.0% (41.0% to 49.3%) |
| GBM + Google | 15.5% (12.5% to 19.2%) | 27.3% (23.5% to 31.1%) | 45.9% (41.5% to 49.6%) |
| GBM, same formula without Google | 15.4% (12.0% to 18.3%) | 27.9% (22.9% to 30.8%) | 46.0% (41.7% to 49.8%) |
| GBM, tables only | 15.0% (12.3% to 18.6%) | 27.6% (23.6% to 31.2%) | 45.4% (41.4% to 49.5%) |
| GBM told the facts by hand | 15.4% (12.3% to 18.7%) | 27.4% (23.2% to 31.1%) | 46.2% (41.9% to 49.9%) |
| Google, tables only | 15.5% (12.3% to 18.7%) | 28.0% (24.0% to 31.6%) | 45.4% (41.4% to 49.8%) |
| Average of GBM and Google | 15.1% (12.0% to 18.7%) | 28.3% (23.9% to 31.5%) | 45.3% (41.1% to 49.5%) |
| The product's past return rate | 14.9% (11.0% to 18.4%) | 25.5% (20.8% to 29.1%) | 42.7% (38.4% to 46.9%) |
| True odds (the ceiling) | 23.4% (21.1% to 25.4%) | 37.2% (34.3% to 39.6%) | 55.2% (52.3% to 58.0%) |

## Twin orders: 84, of 84 customers

30.9% (22.6% to 39.3%) came back. Saying that of every order would give a log loss of 0.619 (0.552 to 0.686).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.487 (0.317 to 0.615) | 0.556 (0.434 to 0.681) | 0.711 (0.560 to 0.875) | 8.9 (6.7 to 11.6) | -8.9 (-11.2 to -6.5) |
| GBM | 0.611 (0.458 to 0.731) | 0.617 (0.486 to 0.747) | 0.670 (0.529 to 0.820) | 7.6 (5.5 to 10.0) | -7.6 (-9.9 to -5.3) |
| Google | 0.576 (0.458 to 0.694) | 0.755 (0.654 to 0.861) | 0.543 (0.436 to 0.661) | 8.7 (5.7 to 14.3) | +6.2 (+1.4 to +11.3) |
| GBM + Google | 0.522 (0.360 to 0.661) | 0.677 (0.550 to 0.797) | 0.741 (0.566 to 0.923) | 14.6 (11.6 to 17.9) | -14.6 (-17.9 to -11.6) |
| GBM, same formula without Google | 0.611 (0.458 to 0.731) | 0.617 (0.486 to 0.747) | 0.731 (0.564 to 0.904) | 13.5 (10.8 to 16.4) | -13.5 (-16.4 to -10.7) |
| GBM, tables only | 0.497 (0.322 to 0.628) | 0.554 (0.429 to 0.680) | 0.719 (0.560 to 0.883) | 9.4 (7.5 to 12.1) | -9.4 (-11.7 to -7.0) |
| GBM told the facts by hand | 0.775 (0.670 to 0.858) | 0.691 (0.566 to 0.815) | 0.585 (0.473 to 0.701) | 3.3 (2.0 to 6.0) | -2.7 (-4.8 to -0.5) |
| Google, tables only | 0.548 (0.405 to 0.660) | 0.602 (0.466 to 0.737) | 0.679 (0.525 to 0.843) | 8.6 (6.4 to 11.6) | -8.5 (-10.9 to -6.0) |
| Average of GBM and Google | 0.617 (0.491 to 0.729) | 0.729 (0.626 to 0.838) | 0.554 (0.453 to 0.663) | 3.6 (1.8 to 7.1) | -0.7 (-3.9 to +2.6) |
| The product's past return rate | 0.484 (0.324 to 0.619) | 0.568 (0.443 to 0.691) | 0.703 (0.543 to 0.864) | 8.5 (6.1 to 10.8) | -8.5 (-10.8 to -6.1) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.807 (0.711 to 0.895) | 0.492 (0.399 to 0.593) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.124 (-0.211 to -0.057) | -0.062 (-0.126 to -0.004) | +0.042 (+0.013 to +0.073) |
| Regression minus Google | -0.089 (-0.296 to +0.084) | -0.199 (-0.342 to -0.065) | +0.168 (+0.022 to +0.315) |
| Regression minus GBM + Google | -0.035 (-0.161 to +0.077) | -0.121 (-0.224 to -0.030) | -0.030 (-0.093 to +0.028) |
| GBM minus Google | +0.034 (-0.134 to +0.184) | -0.137 (-0.276 to -0.010) | +0.127 (-0.003 to +0.255) |
| GBM minus GBM + Google | +0.088 (-0.012 to +0.186) | -0.060 (-0.148 to +0.030) | -0.071 (-0.137 to -0.005) |
| Google minus GBM + Google | +0.054 (-0.078 to +0.190) | +0.078 (-0.023 to +0.187) | -0.198 (-0.344 to -0.048) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.4% (3.1% to 13.0%) | 14.5% (9.4% to 20.3%) | 29.0% (21.5% to 35.9%) |
| GBM | 10.4% (5.5% to 14.5%) | 18.8% (12.4% to 24.9%) | 33.0% (25.6% to 40.4%) |
| Google | 3.4% (2.2% to 8.3%) | 11.6% (7.3% to 17.4%) | 31.8% (24.4% to 37.0%) |
| GBM + Google | 10.5% (6.6% to 14.3%) | 22.5% (15.9% to 25.9%) | 35.9% (28.7% to 41.8%) |
| GBM, same formula without Google | 10.4% (5.5% to 14.5%) | 18.8% (12.4% to 24.9%) | 33.0% (25.6% to 40.4%) |
| GBM, tables only | 8.7% (2.6% to 12.3%) | 14.1% (9.0% to 20.9%) | 29.9% (22.1% to 35.9%) |
| GBM told the facts by hand | 11.7% (8.5% to 14.9%) | 22.7% (17.7% to 26.5%) | 40.5% (34.0% to 45.8%) |
| Google, tables only | 11.3% (7.5% to 14.5%) | 19.1% (12.5% to 24.6%) | 29.6% (24.5% to 36.2%) |
| Average of GBM and Google | 8.0% (4.5% to 11.2%) | 14.9% (10.4% to 20.1%) | 33.3% (26.0% to 38.9%) |
| The product's past return rate | 8.7% (7.1% to 10.0%) | 16.2% (13.0% to 18.6%) | 28.1% (23.3% to 33.0%) |
| True odds (the ceiling) | 14.0% (12.2% to 15.7%) | 25.9% (22.9% to 28.9%) | 45.2% (40.7% to 49.4%) |

## Twins: 42 pairs, 37 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 37 | All pairs, 42 | The other customer told something that is no problem with this product (few), 24 | The other customer told only of something that is over, and said so (few), 4 | The other customer told only of somebody else's problem (few), 9 | The other customer told nothing on the subject (few), 5 |
|---|---|---|---|---|---|---|
| Regression | 51.3% (35.1% to 67.6%) | 45.2% (30.9% to 60.1%) | 54.2% (33.3% to 75.0%) | 75.0% | 33.3% | 0.0% |
| GBM | 73.0% (57.0% to 86.5%) | 66.7% (51.5% to 81.0%) | 70.8% (50.0% to 87.5%) | 75.0% | 77.8% | 20.0% |
| Google | 89.2% (75.3% to 97.3%) | 88.1% (75.0% to 97.6%) | 83.3% (64.1% to 95.8%) | 100.0% | 100.0% | 80.0% |
| GBM + Google | 67.6% (51.3% to 81.1%) | 64.3% (49.2% to 78.6%) | 66.7% (45.8% to 83.3%) | 75.0% | 66.7% | 40.0% |
| GBM, same formula without Google | 73.0% (57.0% to 86.5%) | 66.7% (51.5% to 81.0%) | 70.8% (50.0% to 87.5%) | 75.0% | 77.8% | 20.0% |
| GBM, tables only | 56.8% (40.5% to 73.0%) | 50.0% (35.5% to 64.5%) | 58.3% (37.5% to 79.2%) | 75.0% | 44.4% | 0.0% |
| GBM told the facts by hand | 94.6% (82.3% to 100.0%) | 92.9% (81.0% to 100.0%) | 95.8% (79.8% to 100.0%) | 75.0% | 100.0% | 80.0% |
| Google, tables only | 62.2% (46.0% to 78.4%) | 54.8% (40.0% to 69.0%) | 62.5% (41.7% to 79.2%) | 75.0% | 55.6% | 0.0% |
| Average of GBM and Google | 91.9% (78.7% to 100.0%) | 88.1% (75.0% to 97.6%) | 87.5% (69.0% to 100.0%) | 100.0% | 100.0% | 60.0% |
| The product's past return rate | 50.0% (34.7% to 65.3%) | 50.0% (35.5% to 64.5%) | 50.0% (31.4% to 68.6%) | 50.0% | 50.0% | 50.0% |
| True odds (the ceiling) | 100.0% (90.6% to 100.0%) | 100.0% (91.6% to 100.0%) | 100.0% (86.2% to 100.0%) | 100.0% | 100.0% | 100.0% |
| Google, no photos | 86.5% (72.0% to 97.3%) | 78.6% (64.1% to 90.5%) | 79.2% (59.5% to 95.8%) | 100.0% | 100.0% | 20.0% |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 51.3% (35.9% to 66.5%) | 51.2% (36.6% to 65.6%) |
| More returns refused | 50.0% (34.7% to 65.3%) | 50.0% (35.5% to 64.5%) |
| More text by the customer | 62.2% (46.0% to 78.4%) | 61.9% (45.2% to 76.2%) |
| More conversations | 50.0% (34.7% to 65.3%) | 50.0% (35.5% to 64.5%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told (few) | 9 | 0.88 | 0.87 | 0.58 | 0.80 |
| Runs into something told in words only (few) | 8 | 0.90 | 0.88 | 0.52 | 0.81 |
| Runs into something told by photo only (few) | 0 | - | - | - | - |
| Runs into something told in words and by photo (few) | 1 | - | - | - | - |
| Runs into something never told (few) | 14 | 0.85 (0.58 to 0.96) | 0.82 (0.51 to 0.97) | 0.81 (0.50 to 0.96) | 0.82 (0.48 to 0.95) |
| Runs into nothing | 441 | 0.82 (0.78 to 0.85) | 0.83 (0.80 to 0.86) | 0.75 (0.70 to 0.79) | 0.82 (0.77 to 0.85) |
| False lead: told, but said to be over, or no problem here | 34 | 0.80 (0.56 to 0.93) | 0.83 (0.60 to 0.95) | 0.66 (0.35 to 0.86) | 0.80 (0.55 to 0.94) |
| Last contact by email | 171 | 0.82 (0.74 to 0.87) | 0.82 (0.75 to 0.88) | 0.78 (0.70 to 0.84) | 0.83 (0.75 to 0.87) |
| Last contact by chat | 120 | 0.75 (0.62 to 0.84) | 0.78 (0.66 to 0.86) | 0.73 (0.61 to 0.81) | 0.75 (0.63 to 0.83) |
| Last contact by phone | 173 | 0.84 (0.78 to 0.88) | 0.85 (0.80 to 0.89) | 0.74 (0.65 to 0.81) | 0.82 (0.76 to 0.86) |
| 1 conversation | 85 | 0.73 (0.58 to 0.84) | 0.75 (0.61 to 0.85) | 0.75 (0.62 to 0.84) | 0.75 (0.61 to 0.85) |
| 2 or 3 conversations | 127 | 0.87 (0.81 to 0.91) | 0.86 (0.80 to 0.90) | 0.79 (0.71 to 0.85) | 0.85 (0.78 to 0.89) |
| 4 to 7 conversations | 135 | 0.77 (0.67 to 0.84) | 0.81 (0.74 to 0.87) | 0.72 (0.61 to 0.81) | 0.77 (0.67 to 0.84) |
| 8 or more conversations | 117 | 0.84 (0.77 to 0.89) | 0.85 (0.78 to 0.89) | 0.74 (0.64 to 0.82) | 0.81 (0.72 to 0.87) |
| Was denied a return before | 88 | 0.82 (0.71 to 0.89) | 0.83 (0.72 to 0.88) | 0.68 (0.53 to 0.80) | 0.77 (0.64 to 0.86) |
| Told the shop a fact while being denied a return (few) | 0 | - | - | - | - |
| Never denied a return | 376 | 0.81 (0.76 to 0.84) | 0.82 (0.78 to 0.86) | 0.76 (0.71 to 0.81) | 0.80 (0.75 to 0.84) |
| Had an approved return that was never sent | 110 | 0.71 (0.56 to 0.81) | 0.75 (0.61 to 0.83) | 0.70 (0.58 to 0.79) | 0.74 (0.61 to 0.83) |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent | 354 | 0.83 (0.79 to 0.87) | 0.84 (0.81 to 0.88) | 0.77 (0.71 to 0.81) | 0.82 (0.77 to 0.85) |
| Customer for less than a year | 55 | 0.74 (0.54 to 0.87) | 0.74 (0.56 to 0.87) | 0.72 (0.51 to 0.85) | 0.72 (0.53 to 0.85) |
| Customer for a year or more | 409 | 0.82 (0.77 to 0.85) | 0.83 (0.80 to 0.87) | 0.76 (0.70 to 0.80) | 0.81 (0.76 to 0.85) |
| On sale for less than 3 months | 35 | 0.60 (0.30 to 0.78) | 0.67 (0.41 to 0.82) | 0.52 (0.21 to 0.75) | 0.56 (0.26 to 0.79) |
| On sale for 3 months or more | 429 | 0.82 (0.78 to 0.86) | 0.84 (0.80 to 0.87) | 0.77 (0.72 to 0.81) | 0.82 (0.77 to 0.85) |
| No photo in any conversation | 283 | 0.80 (0.74 to 0.85) | 0.82 (0.76 to 0.86) | 0.74 (0.67 to 0.80) | 0.78 (0.71 to 0.83) |
| At least one photo | 181 | 0.81 (0.74 to 0.86) | 0.82 (0.76 to 0.87) | 0.76 (0.67 to 0.82) | 0.82 (0.75 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 37 | 81.1% (65.8% to 91.9%) | 29 | 89.7% (73.6% to 100.0%) | 79.3% (61.6% to 93.1%) |
| told by photo only (few) | 12 | 16.7% (0.0% to 44.8%) | 12 | 83.3% (55.2% to 100.0%) | 33.3% (8.3% to 60.9%) |
| told in words and by photo (few) | 2 | 50.0% | 1 | 100.0% | 100.0% |
| never told (few) | 14 | 7.1% (0.0% to 31.5%) | 0 | - | - |
| told less than 3 months ago (few) | 4 | 75.0% | 1 | 100.0% | 0.0% |
| told 3 to 12 months ago (few) | 12 | 58.3% (31.9% to 83.3%) | 11 | 81.8% (52.3% to 100.0%) | 45.5% (18.2% to 72.7%) |
| told 1 to 2 years ago (few) | 7 | 42.9% | 6 | 100.0% | 83.3% |
| told more than 2 years ago (few) | 28 | 71.4% (52.9% to 85.7%) | 24 | 87.5% (69.0% to 100.0%) | 75.0% (55.1% to 91.7%) |
| told by email (few) | 20 | 60.0% (38.7% to 80.0%) | 19 | 84.2% (62.4% to 100.0%) | 57.9% (36.3% to 79.0%) |
| told by chat (few) | 13 | 46.2% (22.9% to 76.9%) | 10 | 90.0% (59.6% to 100.0%) | 60.0% (30.0% to 90.0%) |
| told by phone (few) | 18 | 83.3% (60.8% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 84.6% (57.8% to 100.0%) |
| told no fact while being denied a return | 51 | 64.7% (51.0% to 76.5%) | 42 | 88.1% (75.0% to 97.6%) | 66.7% (51.5% to 81.0%) |
| told a fact while being denied a return (few) | 0 | - | 0 | - | - |
| told no fact about a return approved but never sent | 51 | 64.7% (51.0% to 76.5%) | 42 | 88.1% (75.0% to 97.6%) | 66.7% (51.5% to 81.0%) |
| told a fact about a return approved but never sent (few) | 0 | - | 0 | - | - |
| 1 conversation (few) | 10 | 60.0% (30.0% to 90.0%) | 9 | 77.8% | 66.7% |
| 2 or 3 conversations (few) | 17 | 70.6% (46.9% to 88.2%) | 17 | 82.3% (59.0% to 100.0%) | 58.8% (35.3% to 82.3%) |
| 4 to 7 conversations (few) | 18 | 61.1% (38.6% to 83.3%) | 12 | 100.0% (75.8% to 100.0%) | 75.0% (46.8% to 100.0%) |
| 8 or more conversations (few) | 6 | 66.7% | 4 | 100.0% | 75.0% |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 5 | 40.0% | 5 | 80.0% | 80.0% | 2 | 0.0% |
| orders_to_compare (few) | 4 | 0.0% | 3 | 100.0% | 66.7% | 5 | 0.0% |
| big_dog (few) | 3 | 100.0% | 3 | 66.7% | 100.0% | 1 | 0.0% |
| iphone_home (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 7 | 0.0% |
| low_sugar (few) | 3 | 33.3% | 0 | - | - | 0 | - |
| no_apps (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 0 | - |
| android_home (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| between_sizes (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 3 | 0.0% |
| fragrance_sensitive (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 0 | - |
| hates_assembly (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 0 | - |
| one_event (few) | 2 | 0.0% | 2 | 50.0% | 0.0% | 0 | - |
| sleeps_hot (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| tiny_counter (few) | 2 | 100.0% | 2 | 100.0% | 50.0% | 1 | 0.0% |
| wide_feet (few) | 2 | 100.0% | 2 | 100.0% | 50.0% | 0 | - |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| gluten_free (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 1 | 0.0% |
| hates_synthetics (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 9 | 22.2% |
| heavy_chewer (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 3 | 0.0% |
| helps_parent (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 4 | 0.0% |
| induction_hob (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| mouthing_toddler (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| no_drilling (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 1 | 0.0% |
| no_plastic_food (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 0 | - |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 0 | - |
| petite (few) | 1 | 0.0% | 0 | - | - | 7 | 0.0% |
| small_apartment (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 0 | - |
| small_hands (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| vegan (few) | 1 | 100.0% | 0 | - | - | 1 | 0.0% |
| wool_itch (few) | 1 | 100.0% | 0 | - | - | 3 | 0.0% |
| back_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| narrow_stairs (few) | 0 | - | 0 | - | - | 1 | 100.0% |
| nickel_allergy (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| no_caffeine (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| no_outdoor_space (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| noise_sensitive (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| old_tv (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| partner_vetoes (few) | 0 | - | 0 | - | - | 5 | 0.0% |
| picky_cat (few) | 0 | - | 0 | - | - | 0 | - |
| sleeping_baby (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 442 | 9 | 0.924 (0.766 to 0.998) | 55.6% | 0.7% (0.0% to 2.0%) |
| twins | 84 | 42 | 0.902 (0.828 to 0.960) | 66.7% (50.0% to 81.0%) | 7.1% (0.0% to 19.0%) |

### What the photos add

Everyday orders with a photo in view, 181: ranking score 0.757 (0.677 to 0.820) with photos, 0.771 (0.696 to 0.830) without, difference -0.015 (-0.036 to +0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only (few) | 29 | 89.7% (73.6% to 100.0%) | 89.7% (73.6% to 100.0%) | +0.0 (-9.3 to +9.3) |
| told by photo only (few) | 12 | 83.3% (55.2% to 100.0%) | 50.0% (25.0% to 75.0%) | +33.3 (+5.4 to +58.3) |
| told in words and by photo (few) | 1 | 100.0% | 100.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 13 | 5 | -0.17 (-0.64 to +0.29) | -0.25 (-0.61 to +0.18) | -0.32 (-0.65 to +0.10) |
| twins, over or somebody else's, against all others | 13 | 29 | -0.21 (-0.54 to +0.14) | -0.20 (-0.48 to +0.10) | -0.27 (-0.56 to +0.04) |
| twins, over | 4 | 5 | -0.31 | -0.17 | -0.30 |
| twins, somebody else's | 9 | 5 | -0.11 (-0.62 to +0.61) | -0.28 (-0.71 to +0.53) | -0.32 (-0.71 to +0.61) |
| twins, no problem with this product | 24 | 5 | +0.04 (-0.41 to +0.46) | -0.06 (-0.42 to +0.28) | -0.05 (-0.38 to +0.29) |
| everyday, any | 29 | 390 | +0.14 (-0.05 to +0.34) | +0.13 (-0.07 to +0.32) | +0.13 (-0.09 to +0.33) |
| everyday, over | 0 | 390 | - | - | - |
| everyday, no problem with this product | 29 | 390 | +0.14 (-0.05 to +0.34) | +0.13 (-0.07 to +0.32) | +0.13 (-0.09 to +0.33) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 548 | 0 | 0 | 3,631,373 | 5,004 | 41,484 | 0.64 |
| test | tables | 552 | 0 | 0 | 2,187,349 | 3,110 | 22,357 | 0.47 |
| test | no_photos | 213 | 0 | 0 | 1,790,298 | 7,470 | 39,844 | 0.57 |
| past | messy | 300 | 0 | 0 | 1,353,422 | 3,564 | 24,806 | 0.53 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KVN5B3MJAZW | TV Stand for up to 65 in, Storage Cabinets | 24% | 28% | 46% | 13% | 36% | no |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 14% | 71% | yes |
| Twins: told something that is no problem with this product | K3F83G4VMP8 | Raised Chew-Proof Cot Bed, 50 in | 11% | 8% | 16% | 8% | 4% | no |
| Twins: told only old news or somebody else's problem | K93ZBJBVXJ2 | Fleece Donut Dog Bed, 30 in | 11% | 10% | 16% | 9% | 6% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 10% | 7% | no |
| Everyday: runs into something told in words | KQTH45GSFZH | Salted Caramels in Tin, 1 lb | 8% | 8% | 30% | 7% | 31% | no |
| Everyday: runs into something a photo showed | KC8EH7RKCEH | Bed Pillows, Standard, 2-Pack | 7% | 6% | 6% | 7% | 10% | yes |
| Everyday: runs into something never told | KK8XDE84Y5M | Men's Cashmere Half-Zip Sweater | 35% | 35% | 37% | 17% | 55% | no |
| Everyday: a false lead | K3NA2PE9TK9 | Digital Sports Watch, Water Resistant | 9% | 9% | 13% | 8% | 8% | no |
| Everyday: runs into nothing and came back | K6VMFQS2HB4 | E-Reader, 6.8 in Glare-Free, 16 GB | 14% | 13% | 17% | 10% | 14% | yes |
| Everyday: runs into nothing and was kept | K4NDZ2CNYHQ | Heated Throw Blanket, 50 x 60 in | 13% | 11% | 11% | 9% | 7% | no |
