# Report: live-test

> **PROVISIONAL: 1,442 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 702 of 9,410 past orders.**

Made 2026-12-29 02:22 UTC from 1,442 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.101 to -0.062), n = 1,243 of 1,021 customers<br>What M1 can show is limited: 27 of these orders (2.2% (1.4% to 3.1%)) run into something the customer had told. Knowing all of that perfectly adds 0.023 (0.013 to 0.035) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.076 (-0.097 to -0.055), n = 1,243 of 1,021 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.031 (-0.043 to -0.019), n = 1,243 of 1,021 customers<br>With doubt about the formula's weights: -0.031 (-0.170 to +0.108). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.017 (-0.031 to -0.004), n = 1,243 of 1,021 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.0% (75.6% to 92.5%), n = 80<br>Google minus GBM, hard twins: right twins +12.5 (+1.2 to +23.8) points, n = 80<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 62.5%).<br>Hard pairs whose other customer told of something harmless here, 50: Google 78.0% (64.8% to 88.0%), GBM 68.0% (54.0% to 80.0%).<br>Hard pairs whose other customer told of something over, and said so (few), 13: Google 100.0% (77.2% to 100.0%), GBM 84.6% (57.8% to 100.0%).<br>Of these, an agent answered that it does not stand in the way (few), 7: Google 100.0%, GBM 85.7%.<br>Of these, an agent did not answer that it does not stand in the way (few), 6: Google 100.0%, GBM 83.3%.<br>Hard pairs whose other customer told of somebody else's problem (few), 17: Google 94.1% (73.0% to 100.0%), GBM 76.5% (52.7% to 94.1%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.6 (2.9 to 4.3) points, n = 1,243 of 1,021 customers<br>Google, everyday: too high (+) or too low (-) by +3.6 (+2.9 to +4.3) points, n = 1,243 of 1,021 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 75.0% (53.1% to 95.0%), n = 20<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 60.0% (38.7% to 80.0%), n = 20<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +15.0 (-5.8 to +35.0) points, n = 20<br>Too few customers or pairs for a verdict.<br>These 20 pairs (few): 75.0% (53.1% to 95.0%) with photos, 60.0% (38.7% to 80.0%) without. The photos move Google from the wrong customer to the right one in 4 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 12 pairs (few) remain without the 8 in which a customer's words describe another view than the picture: 75.0% (46.8% to 100.0%) with photos, 66.7% (39.1% to 91.7%) without. The photos move Google from the wrong customer to the right one in 2 pairs and from the right one to the wrong one in 1.<br>All 20 hard pairs told by photo only (few): 75.0% (53.1% to 95.0%) with photos, 60.0% (38.7% to 80.0%) without. The photos move Google from the wrong customer to the right one in 4 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 50.0% (29.9% to 70.1%) of them. |
| 7 | Is it fooled by old news and other people's problems? | undecided, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.239 (-0.457 to -0.018), n = 19<br>Too few customers or pairs for a verdict. |
| 8 | Is it worth turning conversations into columns for the GBM? | undecided, so far | GBM minus GBM, tables only, everyday: ranking score +0.005 (-0.000 to +0.011), n = 1,243 of 1,021 customers |

## Everyday orders: 1,243, of 1,021 customers

Orders of one customer are alike, so they tell as much as 1,122 independent orders would about the true odds, and as 1,241 about what came back.

13.9% (12.2% to 15.9%) came back. Saying that of every order would give a log loss of 0.404 (0.372 to 0.440).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.823 (0.800 to 0.843) | 0.724 (0.683 to 0.761) | 0.365 (0.333 to 0.399) | 0.5 (0.4 to 1.2) | +0.4 (-0.3 to +1.0) |
| GBM | 0.841 (0.821 to 0.859) | 0.724 (0.685 to 0.761) | 0.365 (0.334 to 0.400) | 0.3 (0.3 to 1.1) | +0.3 (-0.3 to +0.9) |
| Google | 0.760 (0.731 to 0.785) | 0.703 (0.659 to 0.742) | 0.383 (0.354 to 0.416) | 3.6 (2.9 to 4.3) | +3.6 (+2.9 to +4.3) |
| GBM + Google | 0.810 (0.786 to 0.831) | 0.716 (0.675 to 0.753) | 0.377 (0.343 to 0.415) | 3.6 (2.9 to 4.2) | -2.2 (-2.9 to -1.5) |
| GBM, same formula without Google | 0.841 (0.821 to 0.859) | 0.724 (0.685 to 0.761) | 0.372 (0.338 to 0.409) | 3.2 (2.6 to 3.9) | -2.0 (-2.7 to -1.3) |
| GBM, tables only | 0.836 (0.815 to 0.854) | 0.719 (0.680 to 0.757) | 0.367 (0.336 to 0.401) | 0.7 (0.4 to 1.3) | +0.4 (-0.2 to +1.0) |
| GBM told the facts by hand | 0.847 (0.827 to 0.864) | 0.731 (0.691 to 0.768) | 0.363 (0.331 to 0.398) | 0.6 (0.4 to 1.3) | +0.3 (-0.3 to +0.9) |
| Google, tables only | 0.777 (0.750 to 0.800) | 0.704 (0.661 to 0.743) | 0.376 (0.346 to 0.411) | 1.7 (1.2 to 2.4) | +1.3 (+0.7 to +1.9) |
| Average of GBM and Google | 0.819 (0.797 to 0.840) | 0.719 (0.677 to 0.758) | 0.369 (0.340 to 0.402) | 1.9 (1.4 to 2.5) | +1.9 (+1.3 to +2.5) |
| The product's past return rate | 0.755 (0.727 to 0.780) | 0.702 (0.661 to 0.740) | 0.372 (0.340 to 0.408) | 0.9 (0.5 to 1.6) | +0.2 (-0.5 to +0.9) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.796 (0.759 to 0.830) | 0.327 (0.295 to 0.362) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.018 (-0.025 to -0.010) | +0.000 (-0.009 to +0.009) | -0.001 (-0.004 to +0.003) |
| Regression minus Google | +0.063 (+0.044 to +0.084) | +0.021 (-0.003 to +0.046) | -0.018 (-0.032 to -0.006) |
| Regression minus GBM + Google | +0.013 (+0.001 to +0.026) | +0.008 (-0.007 to +0.024) | -0.012 (-0.023 to -0.003) |
| GBM minus Google | +0.081 (+0.062 to +0.101) | +0.021 (-0.001 to +0.043) | -0.018 (-0.029 to -0.006) |
| GBM minus GBM + Google | +0.031 (+0.019 to +0.043) | +0.008 (-0.008 to +0.024) | -0.011 (-0.021 to -0.002) |
| Google minus GBM + Google | -0.050 (-0.070 to -0.030) | -0.013 (-0.035 to +0.009) | +0.006 (-0.010 to +0.022) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.4% (13.5% to 17.2%) | 27.0% (24.4% to 29.0%) | 45.0% (41.9% to 47.4%) |
| GBM | 14.8% (13.1% to 16.7%) | 27.3% (24.9% to 29.4%) | 45.9% (43.1% to 48.2%) |
| Google | 14.3% (12.3% to 16.0%) | 26.0% (23.7% to 28.4%) | 44.4% (41.9% to 47.1%) |
| GBM + Google | 14.9% (13.3% to 17.1%) | 27.1% (24.5% to 29.2%) | 45.4% (42.8% to 47.9%) |
| GBM, same formula without Google | 14.8% (13.1% to 16.7%) | 27.3% (24.9% to 29.4%) | 45.9% (43.1% to 48.2%) |
| GBM, tables only | 14.7% (12.9% to 16.5%) | 26.2% (24.1% to 28.8%) | 44.9% (42.2% to 47.5%) |
| GBM told the facts by hand | 15.6% (13.8% to 17.8%) | 27.5% (25.1% to 29.8%) | 45.8% (43.2% to 48.4%) |
| Google, tables only | 14.4% (12.5% to 16.1%) | 26.7% (24.4% to 29.0%) | 44.4% (41.7% to 46.9%) |
| Average of GBM and Google | 15.7% (13.6% to 17.3%) | 27.2% (24.7% to 29.3%) | 45.5% (42.8% to 48.0%) |
| The product's past return rate | 13.4% (11.2% to 15.5%) | 23.8% (21.2% to 26.1%) | 41.2% (38.6% to 44.0%) |
| True odds (the ceiling) | 24.2% (22.9% to 25.4%) | 38.2% (36.4% to 39.8%) | 56.0% (54.2% to 57.7%) |

## Twin orders: 199, of 199 customers

29.1% (23.6% to 34.7%) came back. Saying that of every order would give a log loss of 0.604 (0.554 to 0.653).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.458 (0.353 to 0.552) | 0.563 (0.485 to 0.639) | 0.668 (0.571 to 0.773) | 9.3 (8.0 to 10.9) | -9.3 (-10.7 to -7.9) |
| GBM | 0.585 (0.491 to 0.667) | 0.600 (0.519 to 0.677) | 0.638 (0.549 to 0.738) | 8.2 (6.8 to 9.6) | -8.2 (-9.6 to -6.8) |
| Google | 0.562 (0.478 to 0.650) | 0.639 (0.561 to 0.717) | 0.641 (0.557 to 0.727) | 8.7 (7.1 to 12.2) | +7.4 (+4.2 to +10.8) |
| GBM + Google | 0.385 (0.263 to 0.500) | 0.580 (0.496 to 0.656) | 0.710 (0.596 to 0.831) | 14.6 (12.7 to 16.4) | -14.6 (-16.4 to -12.7) |
| GBM, same formula without Google | 0.585 (0.491 to 0.667) | 0.600 (0.519 to 0.677) | 0.667 (0.568 to 0.775) | 12.4 (10.8 to 14.1) | -12.4 (-14.1 to -10.8) |
| GBM, tables only | 0.468 (0.365 to 0.561) | 0.562 (0.483 to 0.638) | 0.671 (0.572 to 0.778) | 9.9 (8.5 to 11.3) | -9.9 (-11.3 to -8.5) |
| GBM told the facts by hand | 0.752 (0.685 to 0.808) | 0.649 (0.568 to 0.728) | 0.583 (0.511 to 0.663) | 3.3 (2.3 to 5.1) | -3.1 (-4.5 to -1.6) |
| Google, tables only | 0.481 (0.381 to 0.571) | 0.571 (0.486 to 0.652) | 0.658 (0.564 to 0.763) | 8.0 (6.7 to 9.7) | -8.0 (-9.5 to -6.6) |
| Average of GBM and Google | 0.605 (0.523 to 0.685) | 0.643 (0.566 to 0.723) | 0.588 (0.520 to 0.665) | 4.4 (2.8 to 6.5) | -0.4 (-2.5 to +1.8) |
| The product's past return rate | 0.438 (0.339 to 0.529) | 0.574 (0.501 to 0.650) | 0.661 (0.564 to 0.764) | 9.4 (7.8 to 11.0) | -9.4 (-11.0 to -7.8) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.760 (0.683 to 0.832) | 0.512 (0.442 to 0.594) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.127 (-0.178 to -0.083) | -0.037 (-0.077 to -0.001) | +0.030 (+0.012 to +0.049) |
| Regression minus Google | -0.104 (-0.229 to +0.011) | -0.076 (-0.169 to +0.012) | +0.027 (-0.079 to +0.132) |
| Regression minus GBM + Google | +0.072 (+0.001 to +0.139) | -0.017 (-0.068 to +0.028) | -0.042 (-0.074 to -0.012) |
| GBM minus Google | +0.023 (-0.077 to +0.117) | -0.039 (-0.122 to +0.037) | -0.003 (-0.098 to +0.088) |
| GBM minus GBM + Google | +0.199 (+0.141 to +0.264) | +0.020 (-0.020 to +0.066) | -0.072 (-0.108 to -0.037) |
| Google minus GBM + Google | +0.176 (+0.061 to +0.295) | +0.059 (-0.019 to +0.143) | -0.069 (-0.176 to +0.046) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 11.0% (7.6% to 12.5%) | 17.7% (13.5% to 21.0%) | 30.4% (26.2% to 34.4%) |
| GBM | 11.5% (9.5% to 13.7%) | 21.1% (17.6% to 24.3%) | 33.7% (29.4% to 38.9%) |
| Google | 7.2% (4.9% to 10.4%) | 16.3% (12.0% to 18.8%) | 29.8% (25.6% to 34.2%) |
| GBM + Google | 8.7% (6.4% to 11.6%) | 19.2% (15.1% to 22.3%) | 33.1% (28.5% to 37.6%) |
| GBM, same formula without Google | 11.5% (9.5% to 13.7%) | 21.1% (17.6% to 24.3%) | 33.7% (29.4% to 38.9%) |
| GBM, tables only | 10.1% (7.4% to 12.5%) | 17.3% (13.5% to 21.2%) | 30.5% (26.5% to 34.6%) |
| GBM told the facts by hand | 13.3% (11.2% to 14.5%) | 23.4% (20.2% to 25.9%) | 39.2% (35.7% to 42.9%) |
| Google, tables only | 10.1% (8.0% to 12.3%) | 18.6% (15.4% to 22.0%) | 31.6% (27.5% to 35.7%) |
| Average of GBM and Google | 11.5% (8.3% to 13.4%) | 17.3% (14.4% to 21.1%) | 31.4% (28.1% to 36.4%) |
| The product's past return rate | 8.9% (7.5% to 10.0%) | 16.4% (14.4% to 18.1%) | 29.3% (26.1% to 32.2%) |
| True odds (the ceiling) | 14.3% (13.2% to 15.4%) | 26.3% (24.5% to 28.2%) | 45.7% (43.0% to 48.2%) |

## Twins: 99 pairs, 80 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 80 | All pairs, 99 | The other customer told something that is no problem with this product, 50 | The other customer told only of something that is over, and said so (few), 13 | The other customer told only of somebody else's problem (few), 17 | The other customer told nothing on the subject (few), 19 |
|---|---|---|---|---|---|---|
| Regression | 55.0% (43.8% to 65.4%) | 50.5% (40.4% to 60.6%) | 56.0% (42.0% to 70.0%) | 69.2% (42.4% to 92.3%) | 41.2% (17.6% to 64.7%) | 31.6% (10.5% to 54.0%) |
| GBM | 72.5% (61.9% to 82.5%) | 67.7% (58.0% to 76.8%) | 68.0% (54.2% to 80.0%) | 84.6% (57.8% to 100.0%) | 76.5% (52.7% to 94.1%) | 47.4% (26.3% to 68.4%) |
| Google | 85.0% (75.6% to 92.5%) | 82.8% (74.2% to 89.9%) | 78.0% (64.8% to 90.0%) | 100.0% (77.2% to 100.0%) | 94.1% (73.0% to 100.0%) | 73.7% (51.2% to 89.5%) |
| GBM + Google | 53.8% (42.5% to 65.0%) | 47.5% (37.9% to 57.2%) | 54.0% (40.0% to 68.0%) | 69.2% (42.4% to 92.3%) | 41.2% (17.6% to 64.7%) | 21.1% (5.3% to 43.3%) |
| GBM, same formula without Google | 72.5% (61.9% to 82.5%) | 67.7% (58.0% to 76.8%) | 68.0% (54.2% to 80.0%) | 84.6% (57.8% to 100.0%) | 76.5% (52.7% to 94.1%) | 47.4% (26.3% to 68.4%) |
| GBM, tables only | 56.2% (45.0% to 66.6%) | 51.5% (41.8% to 61.6%) | 54.0% (40.0% to 68.0%) | 69.2% (42.4% to 92.3%) | 52.9% (29.4% to 76.5%) | 31.6% (10.5% to 54.0%) |
| GBM told the facts by hand | 95.0% (87.8% to 98.8%) | 90.9% (83.6% to 96.0%) | 98.0% (89.5% to 100.0%) | 76.9% (49.7% to 100.0%) | 100.0% (81.6% to 100.0%) | 73.7% (51.2% to 89.5%) |
| Google, tables only | 58.8% (47.5% to 70.0%) | 52.5% (42.4% to 62.6%) | 52.0% (38.0% to 66.0%) | 84.6% (57.8% to 100.0%) | 58.8% (35.3% to 82.3%) | 26.3% (10.5% to 48.8%) |
| Average of GBM and Google | 88.8% (80.0% to 95.0%) | 83.8% (75.3% to 90.9%) | 82.0% (69.2% to 92.0%) | 100.0% (77.2% to 100.0%) | 100.0% (81.6% to 100.0%) | 63.2% (41.0% to 84.2%) |
| The product's past return rate | 50.0% (39.3% to 60.7%) | 50.0% (40.3% to 59.7%) | 50.0% (36.6% to 63.4%) | 50.0% (26.1% to 73.9%) | 50.0% (28.5% to 71.5%) | 50.0% (29.5% to 70.5%) |
| True odds (the ceiling) | 97.5% (91.3% to 100.0%) | 97.0% (91.5% to 100.0%) | 96.0% (86.5% to 100.0%) | 100.0% (77.2% to 100.0%) | 100.0% (81.6% to 100.0%) | 94.7% (75.4% to 100.0%) |
| Google, no photos | 81.2% (71.3% to 90.0%) | 74.8% (65.4% to 82.8%) | 72.0% (58.3% to 84.0%) | 100.0% (77.2% to 100.0%) | 94.1% (73.0% to 100.0%) | 47.4% (26.3% to 68.4%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.6% (39.9% to 61.3%) | 50.5% (40.8% to 60.2%) |
| More returns refused | 50.0% (39.3% to 60.7%) | 50.0% (40.3% to 59.7%) |
| More text by the customer, clearly above 50% | 62.5% (51.5% to 73.8%) | 60.1% (50.2% to 69.7%) |
| More conversations | 50.0% (39.3% to 60.7%) | 49.0% (39.4% to 58.7%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told (few) | 27 | 0.77 (0.46 to 0.92) | 0.81 (0.55 to 0.92) | 0.37 (-0.02 to 0.71) | 0.71 (0.41 to 0.87) |
| Runs into something told in words only (few) | 23 | 0.74 (0.35 to 0.92) | 0.77 (0.43 to 0.92) | 0.24 (-0.20 to 0.62) | 0.67 (0.29 to 0.86) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 3 | 1.00 | 1.00 | 1.00 | 1.00 |
| Runs into something never told | 33 | 0.67 (0.38 to 0.86) | 0.69 (0.42 to 0.86) | 0.67 (0.40 to 0.84) | 0.66 (0.38 to 0.85) |
| Runs into nothing | 1,183 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.75 (0.73 to 0.78) | 0.82 (0.80 to 0.84) |
| False lead: told, but said to be over, or no problem here | 101 | 0.87 (0.79 to 0.93) | 0.86 (0.77 to 0.93) | 0.76 (0.65 to 0.85) | 0.84 (0.74 to 0.91) |
| Last contact by email | 440 | 0.84 (0.80 to 0.87) | 0.85 (0.82 to 0.88) | 0.77 (0.72 to 0.81) | 0.82 (0.78 to 0.85) |
| Last contact by chat | 313 | 0.77 (0.72 to 0.82) | 0.80 (0.75 to 0.84) | 0.73 (0.67 to 0.78) | 0.77 (0.71 to 0.82) |
| Last contact by phone | 490 | 0.84 (0.81 to 0.87) | 0.86 (0.83 to 0.88) | 0.77 (0.72 to 0.81) | 0.83 (0.79 to 0.86) |
| 1 conversation | 209 | 0.76 (0.68 to 0.81) | 0.78 (0.71 to 0.83) | 0.74 (0.66 to 0.80) | 0.77 (0.69 to 0.82) |
| 2 or 3 conversations | 351 | 0.85 (0.82 to 0.88) | 0.86 (0.82 to 0.89) | 0.80 (0.75 to 0.84) | 0.84 (0.80 to 0.87) |
| 4 to 7 conversations | 357 | 0.79 (0.74 to 0.84) | 0.83 (0.78 to 0.86) | 0.72 (0.66 to 0.77) | 0.79 (0.74 to 0.83) |
| 8 or more conversations | 326 | 0.86 (0.82 to 0.89) | 0.87 (0.83 to 0.89) | 0.77 (0.71 to 0.81) | 0.83 (0.77 to 0.87) |
| Was denied a return before | 232 | 0.84 (0.79 to 0.88) | 0.85 (0.81 to 0.89) | 0.73 (0.64 to 0.79) | 0.82 (0.77 to 0.87) |
| Told the shop a fact while being denied a return (few) | 1 | - | - | - | - |
| Never denied a return | 1,011 | 0.82 (0.79 to 0.84) | 0.84 (0.81 to 0.86) | 0.77 (0.73 to 0.79) | 0.80 (0.77 to 0.83) |
| Had an approved return that was never sent | 263 | 0.81 (0.74 to 0.86) | 0.83 (0.77 to 0.88) | 0.77 (0.71 to 0.83) | 0.80 (0.74 to 0.85) |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent | 980 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.86) | 0.76 (0.73 to 0.79) | 0.81 (0.78 to 0.83) |
| Customer for less than a year | 166 | 0.77 (0.69 to 0.83) | 0.79 (0.72 to 0.85) | 0.70 (0.60 to 0.77) | 0.76 (0.68 to 0.83) |
| Customer for a year or more | 1,077 | 0.83 (0.81 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.74 to 0.79) | 0.82 (0.79 to 0.84) |
| On sale for less than 3 months | 88 | 0.81 (0.70 to 0.87) | 0.83 (0.74 to 0.88) | 0.70 (0.56 to 0.80) | 0.79 (0.66 to 0.87) |
| On sale for 3 months or more | 1,155 | 0.82 (0.80 to 0.84) | 0.84 (0.82 to 0.86) | 0.76 (0.73 to 0.79) | 0.81 (0.79 to 0.83) |
| No photo in any conversation | 776 | 0.81 (0.78 to 0.84) | 0.83 (0.80 to 0.85) | 0.74 (0.70 to 0.78) | 0.80 (0.77 to 0.83) |
| At least one photo | 467 | 0.84 (0.80 to 0.87) | 0.86 (0.83 to 0.88) | 0.78 (0.74 to 0.82) | 0.83 (0.79 to 0.86) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 88 | 79.5% (70.0% to 87.5%) | 67 | 89.5% (80.0% to 97.0%) | 80.6% (69.6% to 89.5%) |
| told by photo only | 31 | 32.3% (16.1% to 51.6%) | 29 | 69.0% (50.8% to 86.2%) | 41.4% (24.1% to 59.3%) |
| told in words and by photo (few) | 6 | 33.3% | 3 | 66.7% | 33.3% |
| never told | 31 | 3.2% (0.0% to 16.2%) | 0 | - | - |
| told less than 3 months ago (few) | 10 | 70.0% (39.7% to 90.0%) | 1 | 100.0% | 0.0% |
| told 3 to 12 months ago (few) | 29 | 69.0% (50.8% to 86.2%) | 23 | 82.6% (62.9% to 95.7%) | 52.2% (33.0% to 70.8%) |
| told 1 to 2 years ago (few) | 25 | 60.0% (40.0% to 80.0%) | 21 | 81.0% (60.0% to 95.2%) | 85.7% (65.4% to 100.0%) |
| told more than 2 years ago | 61 | 65.6% (52.5% to 77.0%) | 54 | 83.3% (71.3% to 92.6%) | 68.5% (55.3% to 81.5%) |
| told by email | 49 | 67.3% (53.4% to 79.6%) | 41 | 82.9% (68.7% to 92.7%) | 68.3% (53.0% to 82.9%) |
| told by chat | 38 | 47.4% (31.6% to 63.2%) | 29 | 72.4% (54.3% to 89.7%) | 55.2% (37.5% to 72.4%) |
| told by phone | 38 | 81.6% (66.6% to 92.1%) | 29 | 93.1% (78.0% to 100.0%) | 79.3% (61.6% to 93.1%) |
| told no fact while being denied a return | 123 | 65.8% (57.1% to 74.0%) | 97 | 83.5% (74.9% to 90.7%) | 68.0% (58.2% to 77.3%) |
| told a fact while being denied a return (few) | 2 | 50.0% | 2 | 50.0% | 50.0% |
| told no fact about a return approved but never sent | 124 | 65.3% (56.6% to 73.4%) | 98 | 82.7% (74.0% to 89.8%) | 67.3% (57.6% to 76.5%) |
| told a fact about a return approved but never sent (few) | 1 | 100.0% | 1 | 100.0% | 100.0% |
| 1 conversation (few) | 23 | 60.9% (40.8% to 78.3%) | 20 | 80.0% (58.4% to 95.0%) | 75.0% (53.1% to 90.0%) |
| 2 or 3 conversations | 40 | 72.5% (57.2% to 85.0%) | 34 | 76.5% (60.0% to 91.2%) | 64.7% (47.9% to 79.4%) |
| 4 to 7 conversations | 36 | 61.1% (44.4% to 75.2%) | 29 | 89.7% (73.6% to 100.0%) | 75.9% (57.9% to 89.7%) |
| 8 or more conversations (few) | 26 | 65.4% (46.2% to 80.8%) | 16 | 87.5% (64.0% to 100.0%) | 50.0% (25.0% to 75.0%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 14 | 42.9% (14.3% to 71.4%) | 11 | 81.8% (52.3% to 100.0%) | 63.6% (27.3% to 90.9%) | 4 | 0.0% |
| iphone_home (few) | 9 | 100.0% | 7 | 100.0% | 100.0% | 10 | 0.0% (0.0% to 27.8%) |
| hates_assembly (few) | 8 | 50.0% | 7 | 71.4% | 57.1% | 0 | - |
| orders_to_compare (few) | 8 | 0.0% | 5 | 100.0% | 80.0% | 16 | 0.0% (0.0% to 19.4%) |
| wide_feet (few) | 7 | 100.0% | 5 | 100.0% | 80.0% | 4 | 25.0% |
| petite (few) | 6 | 50.0% | 4 | 75.0% | 50.0% | 13 | 0.0% (0.0% to 22.8%) |
| helps_parent (few) | 5 | 0.0% | 4 | 50.0% | 50.0% | 8 | 0.0% |
| no_apps (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 2 | 0.0% |
| sleeps_hot (few) | 5 | 100.0% | 4 | 100.0% | 100.0% | 1 | 0.0% |
| big_dog (few) | 4 | 100.0% | 4 | 75.0% | 100.0% | 3 | 0.0% |
| low_sugar (few) | 4 | 50.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| one_event (few) | 4 | 0.0% | 4 | 75.0% | 50.0% | 2 | 0.0% |
| tiny_counter (few) | 4 | 100.0% | 4 | 75.0% | 25.0% | 7 | 0.0% |
| android_home (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 7 | 0.0% |
| between_sizes (few) | 3 | 66.7% | 2 | 50.0% | 50.0% | 8 | 0.0% |
| nickel_allergy (few) | 3 | 100.0% | 2 | 50.0% | 50.0% | 3 | 0.0% |
| no_outdoor_space (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| no_plastic_food (few) | 3 | 100.0% | 3 | 100.0% | 66.7% | 2 | 0.0% |
| small_hands (few) | 3 | 66.7% | 3 | 33.3% | 66.7% | 1 | 0.0% |
| wool_itch (few) | 3 | 100.0% | 2 | 100.0% | 0.0% | 8 | 0.0% |
| fragrance_sensitive (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 3 | 0.0% |
| induction_hob (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 2 | 0.0% |
| no_drilling (few) | 2 | 100.0% | 2 | 100.0% | 50.0% | 3 | 0.0% |
| partner_vetoes (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 9 | 0.0% |
| vegan (few) | 2 | 100.0% | 0 | - | - | 6 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| gluten_free (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| hates_synthetics (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 15 | 13.3% (0.0% to 38.2%) |
| heavy_chewer (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 5 | 0.0% |
| mouthing_toddler (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| picky_cat (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 0 | - |
| small_apartment (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| weak_wifi (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| back_injury (few) | 0 | - | 0 | - | - | 3 | 0.0% |
| low_vision (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| narrow_stairs (few) | 0 | - | 0 | - | - | 1 | 100.0% |
| no_caffeine (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 1,192 | 25 | 0.944 (0.888 to 0.986) | 60.0% (40.0% to 80.0%) | 0.7% (0.3% to 1.4%) |
| twins | 199 | 100 | 0.893 (0.846 to 0.932) | 67.0% (57.3% to 76.0%) | 3.0% (0.0% to 8.5%) |

### What the photos add

Everyday orders with a photo in view, 465: ranking score 0.778 (0.735 to 0.815) with photos, 0.784 (0.743 to 0.819) without, difference -0.006 (-0.018 to +0.004).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 67 | 89.5% (80.0% to 97.0%) | 89.5% (80.0% to 97.0%) | +0.0 (-4.3 to +4.3) |
| told by photo only (few) | 29 | 69.0% (50.8% to 86.2%) | 41.4% (24.1% to 59.3%) | +27.6 (+8.0 to +48.3) |
| told in words and by photo (few) | 3 | 66.7% | 66.7% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 30 | 19 | -0.24 (-0.46 to -0.02) | -0.13 (-0.32 to +0.05) | -0.21 (-0.40 to -0.03) |
| twins, over or somebody else's, against all others | 30 | 69 | -0.30 (-0.51 to -0.09) | -0.14 (-0.30 to +0.02) | -0.20 (-0.36 to -0.04) |
| twins, over | 13 | 19 | -0.37 (-0.70 to -0.08) | -0.20 (-0.44 to +0.02) | -0.31 (-0.54 to -0.09) |
| twins, somebody else's | 17 | 19 | -0.15 (-0.38 to +0.09) | -0.09 (-0.32 to +0.14) | -0.14 (-0.37 to +0.09) |
| twins, no problem with this product | 50 | 19 | +0.08 (-0.17 to +0.31) | +0.01 (-0.17 to +0.19) | -0.01 (-0.20 to +0.17) |
| everyday, any | 89 | 1047 | +0.15 (+0.03 to +0.28) | +0.05 (-0.06 to +0.17) | +0.06 (-0.06 to +0.18) |
| everyday, over | 0 | 1047 | - | - | - |
| everyday, no problem with this product | 89 | 1047 | +0.15 (+0.03 to +0.28) | +0.05 (-0.06 to +0.17) | +0.06 (-0.06 to +0.18) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 1,442 | 0 | 0 | 9,805,933 | 5,244 | 41,484 | 0.64 |
| test | tables | 1,444 | 0 | 0 | 5,901,824 | 3,250 | 24,359 | 0.48 |
| test | no_photos | 544 | 0 | 0 | 4,734,703 | 7,460 | 39,844 | 0.57 |
| past | messy | 702 | 0 | 0 | 3,006,267 | 3,228 | 27,149 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KBE6VN5H7FT | Dialogue Speaker for TV, ARC | 13% | 17% | 55% | 12% | 57% | no |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 16% | 71% | yes |
| Twins: told something that is no problem with this product | KQQ6RAM4P59 | Petite Knit Pajama Set | 21% | 22% | 20% | 13% | 13% | no |
| Twins: told only old news or somebody else's problem | K93ZBJBVXJ2 | Fleece Donut Dog Bed, 30 in | 11% | 10% | 16% | 9% | 6% | no |
| Twins: told nothing on the subject | KESP6929SBM | Arc Floor Lamp with Marble Base | 13% | 10% | 18% | 11% | 8% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 21% | 70% | yes |
| Everyday: runs into something a photo showed | K2ZQ2PHW4RT | Women's Satin Pajama Set, Notch Collar | 9% | 11% | 9% | 9% | 27% | yes |
| Everyday: runs into something never told | K5N6VMXJBBE | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 19% | 54% | yes |
| Everyday: a false lead | KJ55M2SH2BV | World Spice Collection, 20 Jars | 4% | 3% | 12% | 6% | 3% | no |
| Everyday: runs into nothing and came back | KC2GW7ERS4A | Kids' Merino Base Layer Set | 26% | 22% | 18% | 14% | 14% | yes |
| Everyday: runs into nothing and was kept | K6HQMDREYWY | Bed Pillows, Standard, 2-Pack | 6% | 6% | 11% | 8% | 6% | no |
| All test orders: the customer told a fact while being denied a return | KR9Z4YCDCWS | Men's Side-Elastic Relaxed Pants | 20% | 23% | 38% | 14% | 27% | no |
