# Report: live-test

> **PROVISIONAL: 1,764 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 862 of 9,410 past orders.**

Made 2026-12-29 04:25 UTC from 1,764 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.078 (-0.094 to -0.061), n = 1,514 of 1,203 customers<br>What M1 can show is limited: 30 of these orders (2.0% (1.3% to 2.8%)) run into something the customer had told. Knowing all of that perfectly adds 0.020 (0.011 to 0.030) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.075 (-0.092 to -0.057), n = 1,514 of 1,203 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.010 (-0.017 to -0.003), n = 1,514 of 1,203 customers<br>With doubt about the formula's weights: -0.010 (-0.045 to +0.025). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.019 (-0.031 to -0.007), n = 1,514 of 1,203 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.1% (78.1% to 93.1%), n = 101<br>Google minus GBM, hard twins: right twins +10.9 (+1.3 to +20.8) points, n = 101<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 61.4%).<br>Hard pairs whose other customer told of something harmless here, 61: Google 82.0% (70.5% to 91.8%), GBM 73.8% (61.6% to 83.6%).<br>Hard pairs whose other customer told of something over, and said so (few), 19: Google 94.7% (75.4% to 100.0%), GBM 79.0% (56.7% to 94.7%).<br>Of these, an agent answered that it does not stand in the way (few), 11: Google 90.9% (62.3% to 100.0%), GBM 72.7% (43.4% to 91.1%).<br>Of these, an agent did not answer that it does not stand in the way (few), 8: Google 100.0%, GBM 87.5%.<br>Hard pairs whose other customer told of somebody else's problem (few), 21: Google 90.5% (71.1% to 100.0%), GBM 76.2% (54.9% to 95.2%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (2.8 to 4.2) points, n = 1,514 of 1,203 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+2.8 to +4.2) points, n = 1,514 of 1,203 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 77.3% (56.6% to 95.5%), n = 22<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 63.6% (40.9% to 81.8%), n = 22<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +13.6 (-5.5 to +31.8) points, n = 22<br>Too few customers or pairs for a verdict.<br>These 22 pairs (few): 77.3% (56.6% to 95.5%) with photos, 63.6% (40.9% to 81.8%) without. The photos move Google from the wrong customer to the right one in 4 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 13 pairs (few) remain without the 9 in which a customer's words describe another view than the picture: 76.9% (49.7% to 100.0%) with photos, 69.2% (38.5% to 92.3%) without. The photos move Google from the wrong customer to the right one in 2 pairs and from the right one to the wrong one in 1.<br>All 23 hard pairs told by photo only (few): 78.3% (58.1% to 91.3%) with photos, 65.2% (43.5% to 82.6%) without. The photos move Google from the wrong customer to the right one in 4 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 52.2% (33.0% to 70.8%) of them. |
| 7 | Is it fooled by old news and other people's problems? | undecided, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.115 (-0.335 to 0.114), n = 24<br>Too few customers or pairs for a verdict. |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.004 (-0.001 to +0.008), n = 1,514 of 1,203 customers<br>The gain is too small to matter. |

## Everyday orders: 1,514, of 1,203 customers

Orders of one customer are alike, so they tell as much as 1,374 independent orders would about the true odds, and as 1,514 about what came back.

13.3% (11.7% to 15.0%) came back. Saying that of every order would give a log loss of 0.393 (0.362 to 0.424).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.809 to 0.848) | 0.734 (0.698 to 0.770) | 0.351 (0.322 to 0.382) | 0.5 (0.4 to 1.2) | +0.5 (-0.0 to +1.1) |
| GBM | 0.842 (0.823 to 0.859) | 0.734 (0.698 to 0.770) | 0.351 (0.322 to 0.382) | 0.4 (0.3 to 1.1) | +0.4 (-0.2 to +0.9) |
| Google | 0.764 (0.740 to 0.785) | 0.711 (0.674 to 0.750) | 0.372 (0.343 to 0.401) | 3.5 (2.8 to 4.2) | +3.5 (+2.8 to +4.2) |
| GBM + Google | 0.832 (0.812 to 0.849) | 0.733 (0.698 to 0.768) | 0.358 (0.327 to 0.388) | 2.8 (2.2 to 3.4) | -1.0 (-1.6 to -0.4) |
| GBM, same formula without Google | 0.842 (0.823 to 0.859) | 0.734 (0.698 to 0.770) | 0.354 (0.324 to 0.385) | 2.1 (1.5 to 2.6) | -1.0 (-1.5 to -0.4) |
| GBM, tables only | 0.839 (0.819 to 0.855) | 0.731 (0.695 to 0.767) | 0.353 (0.323 to 0.383) | 0.5 (0.4 to 1.2) | +0.5 (-0.1 to +1.1) |
| GBM told the facts by hand | 0.847 (0.829 to 0.863) | 0.740 (0.704 to 0.776) | 0.349 (0.320 to 0.380) | 0.5 (0.4 to 1.1) | +0.4 (-0.2 to +0.9) |
| Google, tables only | 0.783 (0.760 to 0.803) | 0.715 (0.679 to 0.752) | 0.362 (0.332 to 0.393) | 1.5 (1.0 to 2.1) | +1.3 (+0.7 to +1.9) |
| Average of GBM and Google | 0.823 (0.803 to 0.840) | 0.729 (0.692 to 0.765) | 0.356 (0.328 to 0.386) | 1.9 (1.5 to 2.5) | +1.9 (+1.4 to +2.5) |
| The product's past return rate | 0.758 (0.733 to 0.781) | 0.711 (0.674 to 0.750) | 0.360 (0.331 to 0.391) | 0.7 (0.4 to 1.4) | +0.4 (-0.2 to +1.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.804 (0.771 to 0.836) | 0.312 (0.283 to 0.343) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.013 (-0.019 to -0.007) | -0.000 (-0.008 to +0.008) | -0.001 (-0.004 to +0.003) |
| Regression minus Google | +0.066 (+0.048 to +0.083) | +0.022 (-0.000 to +0.044) | -0.021 (-0.032 to -0.009) |
| Regression minus GBM + Google | -0.003 (-0.011 to +0.006) | +0.001 (-0.012 to +0.012) | -0.007 (-0.014 to -0.000) |
| GBM minus Google | +0.078 (+0.061 to +0.094) | +0.023 (+0.002 to +0.043) | -0.020 (-0.030 to -0.010) |
| GBM minus GBM + Google | +0.010 (+0.003 to +0.017) | +0.001 (-0.009 to +0.010) | -0.006 (-0.013 to -0.000) |
| Google minus GBM + Google | -0.068 (-0.082 to -0.054) | -0.022 (-0.037 to -0.006) | +0.014 (+0.003 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.4% (13.7% to 17.2%) | 27.2% (25.0% to 29.3%) | 45.3% (42.8% to 47.8%) |
| GBM | 15.1% (13.6% to 16.9%) | 27.7% (25.4% to 29.8%) | 46.3% (43.9% to 48.6%) |
| Google | 13.6% (11.9% to 15.4%) | 25.7% (23.2% to 27.7%) | 43.3% (40.9% to 45.9%) |
| GBM + Google | 15.1% (13.5% to 17.1%) | 27.1% (25.0% to 29.4%) | 46.1% (43.7% to 48.4%) |
| GBM, same formula without Google | 15.1% (13.6% to 16.9%) | 27.7% (25.4% to 29.8%) | 46.3% (43.9% to 48.6%) |
| GBM, tables only | 15.2% (13.5% to 16.8%) | 27.0% (24.9% to 29.1%) | 45.6% (43.2% to 48.2%) |
| GBM told the facts by hand | 15.8% (14.1% to 17.6%) | 28.1% (25.8% to 30.0%) | 46.5% (44.1% to 48.7%) |
| Google, tables only | 14.4% (12.9% to 16.3%) | 26.4% (24.0% to 28.3%) | 43.9% (41.2% to 46.4%) |
| Average of GBM and Google | 14.8% (13.0% to 16.6%) | 26.8% (24.5% to 29.0%) | 45.8% (43.0% to 48.1%) |
| The product's past return rate | 12.4% (10.7% to 14.5%) | 23.1% (20.8% to 25.5%) | 41.8% (39.3% to 44.3%) |
| True odds (the ceiling) | 24.5% (23.2% to 25.6%) | 38.4% (36.6% to 40.0%) | 56.1% (54.5% to 57.7%) |

## Twin orders: 250, of 250 customers

27.6% (23.2% to 32.4%) came back. Saying that of every order would give a log loss of 0.589 (0.547 to 0.635).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.457 (0.368 to 0.533) | 0.588 (0.517 to 0.661) | 0.632 (0.545 to 0.723) | 9.0 (7.8 to 10.3) | -9.0 (-10.2 to -7.8) |
| GBM | 0.579 (0.498 to 0.652) | 0.625 (0.554 to 0.699) | 0.603 (0.524 to 0.686) | 7.8 (6.5 to 9.0) | -7.8 (-9.0 to -6.5) |
| Google | 0.561 (0.488 to 0.637) | 0.654 (0.583 to 0.725) | 0.619 (0.550 to 0.691) | 8.9 (7.4 to 11.8) | +7.5 (+4.9 to +10.4) |
| GBM + Google | 0.537 (0.451 to 0.618) | 0.633 (0.564 to 0.709) | 0.622 (0.539 to 0.711) | 11.0 (9.5 to 12.5) | -11.0 (-12.5 to -9.5) |
| GBM, same formula without Google | 0.579 (0.498 to 0.652) | 0.625 (0.554 to 0.699) | 0.617 (0.536 to 0.704) | 10.3 (9.0 to 11.7) | -10.3 (-11.6 to -8.9) |
| GBM, tables only | 0.455 (0.365 to 0.534) | 0.583 (0.512 to 0.656) | 0.635 (0.547 to 0.729) | 9.5 (8.3 to 10.7) | -9.5 (-10.7 to -8.3) |
| GBM told the facts by hand | 0.739 (0.680 to 0.794) | 0.675 (0.600 to 0.749) | 0.551 (0.485 to 0.617) | 2.7 (1.9 to 4.4) | -2.5 (-3.8 to -1.1) |
| Google, tables only | 0.470 (0.380 to 0.549) | 0.611 (0.537 to 0.684) | 0.614 (0.533 to 0.702) | 7.7 (6.5 to 9.1) | -7.7 (-9.0 to -6.5) |
| Average of GBM and Google | 0.615 (0.545 to 0.685) | 0.665 (0.594 to 0.740) | 0.559 (0.500 to 0.623) | 3.7 (2.5 to 5.6) | -0.1 (-1.9 to +1.7) |
| The product's past return rate | 0.420 (0.338 to 0.495) | 0.591 (0.525 to 0.658) | 0.631 (0.547 to 0.722) | 9.3 (7.9 to 10.6) | -9.3 (-10.6 to -7.9) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.783 (0.711 to 0.844) | 0.478 (0.415 to 0.544) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.122 (-0.164 to -0.084) | -0.036 (-0.069 to -0.005) | +0.029 (+0.013 to +0.047) |
| Regression minus Google | -0.105 (-0.210 to -0.008) | -0.066 (-0.156 to +0.017) | +0.013 (-0.077 to +0.107) |
| Regression minus GBM + Google | -0.081 (-0.139 to -0.027) | -0.045 (-0.096 to -0.000) | +0.009 (-0.012 to +0.032) |
| GBM minus Google | +0.018 (-0.074 to +0.100) | -0.029 (-0.108 to +0.048) | -0.016 (-0.099 to +0.067) |
| GBM minus GBM + Google | +0.042 (-0.004 to +0.083) | -0.009 (-0.048 to +0.026) | -0.019 (-0.040 to +0.002) |
| Google minus GBM + Google | +0.024 (-0.047 to +0.102) | +0.020 (-0.037 to +0.077) | -0.003 (-0.087 to +0.080) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.9% (8.5% to 12.9%) | 18.1% (14.6% to 21.6%) | 32.2% (28.2% to 35.4%) |
| GBM | 11.9% (10.0% to 13.8%) | 21.3% (18.4% to 24.4%) | 33.7% (30.1% to 38.5%) |
| Google | 7.6% (5.4% to 10.2%) | 16.1% (12.7% to 19.1%) | 29.3% (25.5% to 32.9%) |
| GBM + Google | 11.1% (9.0% to 13.2%) | 18.9% (16.5% to 22.8%) | 34.8% (31.0% to 38.7%) |
| GBM, same formula without Google | 11.9% (10.0% to 13.8%) | 21.3% (18.4% to 24.4%) | 33.7% (30.1% to 38.5%) |
| GBM, tables only | 10.9% (8.5% to 12.9%) | 17.9% (14.6% to 21.9%) | 31.4% (28.1% to 35.1%) |
| GBM told the facts by hand | 13.4% (11.4% to 14.4%) | 23.4% (20.5% to 25.7%) | 38.6% (35.4% to 42.2%) |
| Google, tables only | 10.0% (8.1% to 12.3%) | 19.8% (16.6% to 22.3%) | 32.6% (29.1% to 36.4%) |
| Average of GBM and Google | 11.1% (8.5% to 13.6%) | 17.7% (14.6% to 20.8%) | 32.0% (28.7% to 35.9%) |
| The product's past return rate | 8.8% (7.8% to 9.9%) | 16.8% (14.9% to 18.3%) | 29.1% (26.9% to 32.3%) |
| True odds (the ceiling) | 14.6% (13.7% to 15.5%) | 26.8% (25.2% to 28.3%) | 46.1% (43.7% to 48.1%) |

## Twins: 125 pairs, 101 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 101 | All pairs, 125 | The other customer told something that is no problem with this product, 61 | The other customer told only of something that is over, and said so (few), 19 | The other customer told only of somebody else's problem (few), 21 | The other customer told nothing on the subject (few), 24 |
|---|---|---|---|---|---|---|
| Regression | 55.5% (45.5% to 65.3%) | 51.2% (42.4% to 60.0%) | 59.0% (45.9% to 72.1%) | 63.2% (41.0% to 84.2%) | 38.1% (19.1% to 59.1%) | 33.3% (16.7% to 54.2%) |
| GBM | 75.2% (66.0% to 83.2%) | 68.0% (59.2% to 76.0%) | 73.8% (61.6% to 83.6%) | 79.0% (56.7% to 94.7%) | 76.2% (54.9% to 90.5%) | 37.5% (20.8% to 58.3%) |
| Google | 86.1% (78.1% to 93.1%) | 84.8% (77.5% to 90.4%) | 82.0% (70.5% to 91.8%) | 94.7% (75.4% to 100.0%) | 90.5% (71.1% to 100.0%) | 79.2% (59.5% to 95.8%) |
| GBM + Google | 77.2% (68.1% to 85.2%) | 71.2% (62.4% to 79.2%) | 77.0% (65.1% to 86.9%) | 79.0% (56.7% to 94.7%) | 76.2% (54.9% to 90.5%) | 45.8% (25.0% to 66.7%) |
| GBM, same formula without Google | 75.2% (66.0% to 83.2%) | 68.0% (59.2% to 76.0%) | 73.8% (61.6% to 83.6%) | 79.0% (56.7% to 94.7%) | 76.2% (54.9% to 90.5%) | 37.5% (20.8% to 58.3%) |
| GBM, tables only | 58.4% (48.5% to 67.5%) | 52.0% (43.2% to 60.8%) | 59.0% (45.9% to 70.5%) | 63.2% (41.0% to 84.2%) | 52.4% (32.4% to 71.7%) | 25.0% (8.3% to 44.9%) |
| GBM told the facts by hand | 93.1% (86.4% to 97.0%) | 90.4% (84.0% to 95.2%) | 98.4% (91.3% to 100.0%) | 73.7% (51.2% to 89.5%) | 95.2% (77.3% to 100.0%) | 79.2% (59.5% to 95.8%) |
| Google, tables only | 59.4% (49.6% to 69.3%) | 53.6% (44.8% to 62.4%) | 54.1% (41.0% to 66.0%) | 79.0% (56.7% to 94.7%) | 57.1% (36.5% to 76.2%) | 29.2% (12.5% to 49.2%) |
| Average of GBM and Google | 90.1% (82.7% to 95.0%) | 86.4% (79.3% to 92.0%) | 85.2% (74.3% to 93.4%) | 94.7% (75.4% to 100.0%) | 100.0% (84.5% to 100.0%) | 70.8% (50.8% to 87.5%) |
| The product's past return rate | 50.0% (40.4% to 59.6%) | 50.0% (41.4% to 58.6%) | 50.0% (37.8% to 62.2%) | 50.0% (29.5% to 70.5%) | 50.0% (30.3% to 69.7%) | 50.0% (31.4% to 68.6%) |
| True odds (the ceiling) | 96.0% (90.3% to 99.0%) | 96.0% (91.0% to 99.2%) | 95.1% (86.5% to 100.0%) | 100.0% (83.2% to 100.0%) | 95.2% (77.3% to 100.0%) | 95.8% (79.8% to 100.0%) |
| Google, no photos | 83.2% (74.7% to 90.1%) | 78.4% (70.4% to 85.6%) | 77.0% (65.1% to 88.5%) | 94.7% (75.4% to 100.0%) | 90.5% (71.1% to 100.0%) | 58.3% (37.5% to 79.2%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.5% (40.9% to 60.1%) | 50.4% (41.8% to 59.0%) |
| More returns refused | 49.5% (40.0% to 59.1%) | 49.6% (41.0% to 58.2%) |
| More text by the customer, clearly above 50% | 61.4% (51.6% to 70.3%) | 58.0% (49.2% to 67.2%) |
| More conversations | 53.5% (43.8% to 62.9%) | 52.4% (43.7% to 61.0%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 30 | 0.80 (0.57 to 0.94) | 0.83 (0.61 to 0.94) | 0.43 (0.08 to 0.71) | 0.77 (0.53 to 0.90) |
| Runs into something told in words only (few) | 26 | 0.79 (0.49 to 0.94) | 0.81 (0.54 to 0.94) | 0.33 (-0.12 to 0.67) | 0.73 (0.40 to 0.88) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 3 | 1.00 | 1.00 | 1.00 | 1.00 |
| Runs into something never told | 38 | 0.60 (0.35 to 0.79) | 0.61 (0.36 to 0.79) | 0.57 (0.29 to 0.78) | 0.59 (0.32 to 0.79) |
| Runs into nothing | 1,446 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.73 to 0.78) | 0.84 (0.82 to 0.85) |
| False lead: told, but said to be over, or no problem here | 129 | 0.87 (0.80 to 0.92) | 0.86 (0.79 to 0.92) | 0.76 (0.66 to 0.84) | 0.85 (0.77 to 0.91) |
| Last contact by email | 530 | 0.84 (0.81 to 0.87) | 0.85 (0.83 to 0.88) | 0.78 (0.74 to 0.82) | 0.85 (0.82 to 0.87) |
| Last contact by chat | 394 | 0.78 (0.74 to 0.83) | 0.80 (0.75 to 0.84) | 0.71 (0.66 to 0.76) | 0.78 (0.73 to 0.82) |
| Last contact by phone | 590 | 0.85 (0.82 to 0.87) | 0.86 (0.84 to 0.88) | 0.78 (0.74 to 0.81) | 0.85 (0.82 to 0.87) |
| 1 conversation | 254 | 0.76 (0.70 to 0.81) | 0.78 (0.73 to 0.83) | 0.75 (0.68 to 0.80) | 0.79 (0.73 to 0.83) |
| 2 or 3 conversations | 427 | 0.85 (0.81 to 0.88) | 0.85 (0.82 to 0.88) | 0.79 (0.75 to 0.83) | 0.85 (0.81 to 0.87) |
| 4 to 7 conversations | 434 | 0.81 (0.77 to 0.85) | 0.83 (0.79 to 0.86) | 0.73 (0.68 to 0.78) | 0.81 (0.78 to 0.85) |
| 8 or more conversations | 399 | 0.87 (0.83 to 0.89) | 0.88 (0.85 to 0.90) | 0.78 (0.73 to 0.82) | 0.86 (0.83 to 0.89) |
| Was denied a return before | 284 | 0.85 (0.80 to 0.88) | 0.86 (0.81 to 0.89) | 0.74 (0.66 to 0.79) | 0.84 (0.79 to 0.88) |
| Told the shop a fact while being denied a return (few) | 2 | -1.00 | 1.00 | 1.00 | 1.00 |
| Never denied a return | 1,230 | 0.82 (0.80 to 0.84) | 0.84 (0.82 to 0.86) | 0.77 (0.74 to 0.79) | 0.83 (0.81 to 0.85) |
| Had an approved return that was never sent | 313 | 0.82 (0.77 to 0.87) | 0.84 (0.79 to 0.88) | 0.78 (0.72 to 0.82) | 0.83 (0.78 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent | 1,201 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.76 (0.74 to 0.79) | 0.83 (0.81 to 0.85) |
| Customer for less than a year | 200 | 0.77 (0.70 to 0.83) | 0.79 (0.72 to 0.84) | 0.70 (0.61 to 0.77) | 0.78 (0.70 to 0.83) |
| Customer for a year or more | 1,314 | 0.84 (0.81 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.74 to 0.79) | 0.84 (0.82 to 0.86) |
| On sale for less than 3 months | 100 | 0.80 (0.72 to 0.87) | 0.83 (0.75 to 0.88) | 0.69 (0.56 to 0.79) | 0.80 (0.71 to 0.87) |
| On sale for 3 months or more | 1,414 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.77 (0.74 to 0.79) | 0.83 (0.81 to 0.85) |
| No photo in any conversation | 943 | 0.82 (0.79 to 0.85) | 0.83 (0.81 to 0.85) | 0.76 (0.72 to 0.78) | 0.82 (0.80 to 0.85) |
| At least one photo | 571 | 0.84 (0.81 to 0.87) | 0.85 (0.83 to 0.88) | 0.77 (0.74 to 0.81) | 0.85 (0.82 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 111 | 78.4% (69.8% to 85.6%) | 87 | 89.7% (81.5% to 95.4%) | 79.3% (69.7% to 87.4%) |
| told by photo only | 36 | 36.1% (19.4% to 52.8%) | 35 | 74.3% (57.1% to 88.6%) | 42.9% (28.0% to 60.0%) |
| told in words and by photo (few) | 6 | 33.3% | 3 | 66.7% | 33.3% |
| never told | 36 | 2.8% (0.0% to 14.2%) | 0 | - | - |
| told less than 3 months ago (few) | 10 | 70.0% (39.7% to 90.0%) | 1 | 100.0% | 0.0% |
| told 3 to 12 months ago | 36 | 69.4% (52.8% to 83.3%) | 30 | 86.7% (70.3% to 96.7%) | 53.3% (36.1% to 73.3%) |
| told 1 to 2 years ago | 32 | 62.5% (43.8% to 78.1%) | 27 | 81.5% (63.3% to 96.3%) | 85.2% (67.5% to 96.3%) |
| told more than 2 years ago | 75 | 66.7% (55.4% to 77.3%) | 67 | 85.1% (74.7% to 92.5%) | 68.7% (56.7% to 79.1%) |
| told by email | 60 | 68.3% (55.8% to 80.0%) | 50 | 86.0% (73.8% to 94.0%) | 68.0% (54.0% to 80.0%) |
| told by chat | 44 | 54.5% (38.6% to 68.3%) | 36 | 77.8% (61.9% to 88.9%) | 55.6% (38.9% to 72.2%) |
| told by phone | 49 | 75.5% (61.9% to 87.8%) | 39 | 89.7% (76.4% to 97.4%) | 79.5% (64.5% to 92.3%) |
| told no fact while being denied a return | 149 | 66.4% (58.5% to 74.5%) | 121 | 85.1% (77.7% to 91.7%) | 67.8% (59.0% to 76.0%) |
| told a fact while being denied a return (few) | 4 | 75.0% | 4 | 75.0% | 75.0% |
| told no fact about a return approved but never sent | 152 | 66.5% (58.6% to 73.7%) | 124 | 84.7% (77.3% to 90.3%) | 67.7% (58.9% to 75.8%) |
| told a fact about a return approved but never sent (few) | 1 | 100.0% | 1 | 100.0% | 100.0% |
| 1 conversation (few) | 27 | 66.7% (47.8% to 85.2%) | 23 | 82.6% (62.9% to 95.7%) | 69.6% (47.8% to 87.0%) |
| 2 or 3 conversations | 48 | 70.8% (56.8% to 83.3%) | 42 | 78.6% (64.1% to 90.5%) | 66.7% (51.5% to 81.0%) |
| 4 to 7 conversations | 44 | 63.6% (48.9% to 77.3%) | 37 | 89.2% (75.3% to 97.3%) | 78.4% (62.8% to 91.9%) |
| 8 or more conversations | 34 | 64.7% (47.9% to 79.4%) | 23 | 91.3% (73.2% to 100.0%) | 52.2% (30.4% to 73.9%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 14 | 42.9% (14.3% to 71.4%) | 11 | 81.8% (52.3% to 100.0%) | 63.6% (27.3% to 90.9%) | 6 | 0.0% |
| iphone_home (few) | 10 | 90.0% (59.6% to 100.0%) | 8 | 100.0% | 100.0% | 12 | 0.0% (0.0% to 24.2%) |
| petite (few) | 9 | 44.4% | 7 | 85.7% | 71.4% | 13 | 0.0% (0.0% to 22.8%) |
| hates_assembly (few) | 8 | 50.0% | 7 | 71.4% | 57.1% | 1 | 0.0% |
| orders_to_compare (few) | 8 | 0.0% | 5 | 100.0% | 80.0% | 20 | 0.0% (0.0% to 16.1%) |
| wide_feet (few) | 8 | 100.0% | 6 | 100.0% | 83.3% | 6 | 16.7% |
| no_apps (few) | 7 | 100.0% | 7 | 100.0% | 100.0% | 3 | 0.0% |
| sleeps_hot (few) | 6 | 100.0% | 5 | 100.0% | 100.0% | 2 | 0.0% |
| android_home (few) | 5 | 100.0% | 4 | 100.0% | 100.0% | 9 | 0.0% |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 4 | 0.0% |
| helps_parent (few) | 5 | 0.0% | 4 | 50.0% | 50.0% | 8 | 0.0% |
| tiny_counter (few) | 5 | 100.0% | 5 | 80.0% | 40.0% | 9 | 0.0% |
| low_sugar (few) | 4 | 50.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| nickel_allergy (few) | 4 | 100.0% | 4 | 75.0% | 25.0% | 3 | 0.0% |
| one_event (few) | 4 | 0.0% | 4 | 75.0% | 50.0% | 3 | 0.0% |
| partner_vetoes (few) | 4 | 75.0% | 3 | 100.0% | 66.7% | 9 | 0.0% |
| small_hands (few) | 4 | 75.0% | 4 | 50.0% | 50.0% | 2 | 0.0% |
| vegan (few) | 4 | 100.0% | 1 | 100.0% | 100.0% | 9 | 0.0% |
| between_sizes (few) | 3 | 66.7% | 2 | 50.0% | 50.0% | 11 | 0.0% (0.0% to 27.8%) |
| induction_hob (few) | 3 | 100.0% | 3 | 100.0% | 66.7% | 3 | 0.0% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 5 | 0.0% |
| no_drilling (few) | 3 | 100.0% | 3 | 100.0% | 33.3% | 4 | 0.0% |
| no_outdoor_space (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| no_plastic_food (few) | 3 | 100.0% | 3 | 100.0% | 66.7% | 2 | 0.0% |
| wool_itch (few) | 3 | 100.0% | 2 | 100.0% | 0.0% | 12 | 0.0% (0.0% to 24.2%) |
| fragrance_sensitive (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 5 | 0.0% |
| gluten_free (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| hates_synthetics (few) | 2 | 50.0% | 2 | 100.0% | 50.0% | 20 | 10.0% (0.0% to 30.2%) |
| heavy_chewer (few) | 2 | 50.0% | 2 | 100.0% | 50.0% | 5 | 0.0% |
| low_vision (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 3 | 0.0% |
| back_injury (few) | 1 | 100.0% | 0 | - | - | 3 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 6 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| picky_cat (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| small_apartment (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| weak_wifi (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| narrow_stairs (few) | 0 | - | 0 | - | - | 1 | 100.0% |
| no_caffeine (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 1,451 | 28 | 0.950 (0.902 to 0.987) | 64.3% (45.8% to 82.1%) | 0.7% (0.3% to 1.3%) |
| twins | 250 | 125 | 0.907 (0.868 to 0.942) | 67.2% (58.4% to 75.2%) | 2.4% (0.0% to 6.8%) |

### What the photos add

Everyday orders with a photo in view, 571: ranking score 0.775 (0.739 to 0.808) with photos, 0.784 (0.749 to 0.815) without, difference -0.010 (-0.019 to +0.000).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 87 | 89.7% (81.5% to 95.4%) | 89.7% (81.5% to 95.4%) | +0.0 (-3.4 to +3.4) |
| told by photo only | 35 | 74.3% (57.9% to 88.6%) | 51.4% (34.3% to 68.6%) | +22.9 (+6.5 to +40.0) |
| told in words and by photo (few) | 3 | 66.7% | 66.7% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 40 | 24 | -0.11 (-0.33 to +0.12) | -0.03 (-0.19 to +0.14) | -0.11 (-0.26 to +0.06) |
| twins, over or somebody else's, against all others | 40 | 85 | -0.20 (-0.39 to -0.02) | -0.07 (-0.22 to +0.08) | -0.13 (-0.29 to +0.02) |
| twins, over | 19 | 24 | -0.20 (-0.50 to +0.08) | -0.02 (-0.22 to +0.19) | -0.13 (-0.34 to +0.06) |
| twins, somebody else's | 21 | 24 | -0.04 (-0.26 to +0.18) | -0.05 (-0.24 to +0.15) | -0.09 (-0.28 to +0.10) |
| twins, no problem with this product | 61 | 24 | +0.12 (-0.10 to +0.34) | +0.05 (-0.11 to +0.20) | +0.03 (-0.13 to +0.19) |
| everyday, any | 115 | 1272 | +0.10 (-0.02 to +0.21) | +0.06 (-0.05 to +0.17) | +0.07 (-0.04 to +0.18) |
| everyday, over | 2 | 1272 | -1.03 | -0.38 | -0.51 |
| everyday, no problem with this product | 113 | 1272 | +0.12 (+0.01 to +0.23) | +0.06 (-0.03 to +0.17) | +0.08 (-0.03 to +0.19) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 1,765 | 0 | 0 | 12,053,619 | 5,289 | 41,484 | 0.64 |
| test | tables | 1,770 | 0 | 0 | 7,276,597 | 3,270 | 24,359 | 0.48 |
| test | no_photos | 671 | 0 | 0 | 5,898,258 | 7,586 | 39,844 | 0.58 |
| past | messy | 862 | 0 | 0 | 3,663,936 | 3,198 | 27,149 | 0.52 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KNMDEAVBZR3 | Men's Polyester Suit Jacket and Pants Set | 34% | 37% | 50% | 28% | 77% | yes |
| Twins: told by photo only | KHVEFHVE8H8 | Women's Faux Leather Biker Jacket | 22% | 19% | 31% | 16% | 54% | no |
| Twins: told something that is no problem with this product | KDNTER7CX7V | Video Doorbell, 2K, Battery Powered | 11% | 9% | 19% | 10% | 3% | no |
| Twins: told only old news or somebody else's problem | KYWE6ETZ9VK | Tempered Glass Screen Protector, 3-Pack | 9% | 12% | 16% | 10% | 6% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 13% | 7% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 26% | 70% | yes |
| Everyday: runs into something a photo showed | K2ZQ2PHW4RT | Women's Satin Pajama Set, Notch Collar | 9% | 11% | 9% | 9% | 27% | yes |
| Everyday: runs into something never told | KKMFKY9F5VM | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 22% | 90% | yes |
| Everyday: a false lead | KJ55M2SH2BV | World Spice Collection, 20 Jars | 4% | 3% | 12% | 6% | 3% | no |
| Everyday: runs into nothing and came back | KJK2RWPH6CY | Doll House with Furniture, 3 Stories | 18% | 23% | 18% | 15% | 22% | yes |
| Everyday: runs into nothing and was kept | KWHGM3249JQ | Cast Iron Kettlebell, 35 lb | 11% | 10% | 11% | 10% | 10% | no |
| All test orders: the customer told a fact while being denied a return | KP7K9TY22FN | Giant Breed Orthopedic Bed, 54 in | 18% | 23% | 21% | 13% | 28% | no |
