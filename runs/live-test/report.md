# Report: live-test

> **PROVISIONAL: 7,892 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 4,060 of 9,410 past orders.**

Made 2026-12-30 23:00 UTC from 7,892 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.080 (-0.088 to -0.072), n = 6,726 of 3,195 customers<br>What M1 can show is limited: 130 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.011 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.080 (-0.088 to -0.071), n = 6,726 of 3,195 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.003 (-0.005 to -0.001), n = 6,726 of 3,195 customers<br>With doubt about the formula's weights: -0.003 (-0.007 to +0.001). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.030 to -0.018), n = 6,726 of 3,195 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.6% (83.1% to 89.6%), n = 461<br>Google minus GBM, hard twins: right twins +8.2 (+4.0 to +12.5) points, n = 461<br>Hard pairs whose other customer told of something harmless here, 303: Google 84.8% (80.3% to 88.8%), GBM 77.2% (72.2% to 82.2%).<br>Hard pairs whose other customer told of something over, and said so, 78: Google 91.0% (82.6% to 96.2%), GBM 79.5% (69.2% to 87.2%).<br>Of these, an agent answered that it does not stand in the way, 44: Google 88.6% (76.0% to 97.7%), GBM 72.7% (58.1% to 84.1%).<br>Of these, an agent did not answer that it does not stand in the way, 34: Google 94.1% (80.9% to 100.0%), GBM 88.2% (73.4% to 97.1%).<br>Hard pairs whose other customer told of somebody else's problem, 80: Google 88.8% (80.0% to 95.0%), GBM 81.2% (71.3% to 90.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (3.1 to 3.8) points, n = 6,726 of 3,195 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+3.1 to +3.8) points, n = 6,726 of 3,195 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | cannot be asked yet | Without a say in the verdict: 46 pairs remain without the 30 in which a customer's words describe another view than the picture: 76.1% (62.1% to 87.0%) with photos, 65.2% (50.8% to 78.3%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.029 (-0.159 to 0.088), n = 122 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.000 (-0.002 to +0.002), n = 6,726 of 3,195 customers<br>The gain is too small to matter. |

## Everyday orders: 6,726, of 3,195 customers

Orders of one customer are alike, so they tell as much as 4,658 independent orders would about the true odds, and as 6,257 about what came back.

14.3% (13.4% to 15.1%) came back. Saying that of every order would give a log loss of 0.410 (0.395 to 0.425).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.827 (0.817 to 0.836) | 0.745 (0.728 to 0.761) | 0.362 (0.347 to 0.376) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM | 0.838 (0.828 to 0.846) | 0.749 (0.732 to 0.765) | 0.360 (0.345 to 0.374) | 0.4 (0.3 to 0.7) | +0.3 (-0.0 to +0.5) |
| Google | 0.758 (0.745 to 0.769) | 0.722 (0.705 to 0.739) | 0.381 (0.367 to 0.394) | 3.5 (3.1 to 3.8) | +3.5 (+3.1 to +3.8) |
| GBM + Google | 0.835 (0.825 to 0.844) | 0.747 (0.731 to 0.763) | 0.361 (0.347 to 0.375) | 0.9 (0.7 to 1.2) | +0.1 (-0.2 to +0.4) |
| GBM, same formula without Google | 0.838 (0.828 to 0.846) | 0.749 (0.732 to 0.765) | 0.360 (0.346 to 0.375) | 0.6 (0.4 to 0.9) | -0.0 (-0.3 to +0.3) |
| GBM, tables only | 0.837 (0.828 to 0.846) | 0.746 (0.730 to 0.762) | 0.361 (0.347 to 0.375) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM told the facts by hand | 0.839 (0.830 to 0.848) | 0.752 (0.735 to 0.768) | 0.358 (0.343 to 0.372) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google, tables only | 0.781 (0.770 to 0.792) | 0.726 (0.709 to 0.742) | 0.371 (0.357 to 0.386) | 1.2 (1.0 to 1.6) | +1.2 (+0.8 to +1.5) |
| Average of GBM and Google | 0.813 (0.803 to 0.823) | 0.740 (0.723 to 0.756) | 0.365 (0.352 to 0.379) | 1.9 (1.6 to 2.2) | +1.9 (+1.5 to +2.2) |
| The product's past return rate | 0.765 (0.753 to 0.777) | 0.722 (0.705 to 0.739) | 0.371 (0.356 to 0.386) | 0.2 (0.2 to 0.6) | +0.1 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.794 to 0.823) | 0.321 (0.306 to 0.336) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.014 to -0.008) | -0.004 (-0.007 to -0.001) | +0.002 (+0.000 to +0.003) |
| Regression minus Google | +0.069 (+0.061 to +0.078) | +0.023 (+0.014 to +0.031) | -0.019 (-0.024 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.012 to -0.004) | -0.003 (-0.007 to +0.001) | +0.001 (-0.001 to +0.002) |
| GBM minus Google | +0.080 (+0.072 to +0.088) | +0.027 (+0.019 to +0.035) | -0.021 (-0.026 to -0.016) |
| GBM minus GBM + Google | +0.003 (+0.001 to +0.005) | +0.001 (-0.001 to +0.004) | -0.001 (-0.002 to -0.000) |
| Google minus GBM + Google | -0.077 (-0.084 to -0.071) | -0.025 (-0.032 to -0.019) | +0.020 (+0.015 to +0.024) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.6% (14.6% to 16.3%) | 27.8% (26.7% to 28.8%) | 46.1% (45.0% to 47.3%) |
| GBM | 16.2% (15.4% to 17.1%) | 28.4% (27.4% to 29.4%) | 47.1% (46.1% to 48.3%) |
| Google | 14.0% (13.3% to 14.9%) | 26.1% (24.9% to 27.1%) | 43.4% (42.2% to 44.6%) |
| GBM + Google | 16.3% (15.4% to 17.1%) | 28.3% (27.3% to 29.4%) | 46.9% (45.7% to 48.0%) |
| GBM, same formula without Google | 16.2% (15.4% to 17.1%) | 28.4% (27.4% to 29.4%) | 47.1% (46.1% to 48.3%) |
| GBM, tables only | 15.9% (15.0% to 16.8%) | 27.9% (26.9% to 29.0%) | 46.7% (45.5% to 47.8%) |
| GBM told the facts by hand | 16.8% (15.9% to 17.6%) | 28.7% (27.6% to 29.7%) | 47.3% (46.2% to 48.5%) |
| Google, tables only | 15.0% (14.1% to 15.7%) | 26.2% (25.1% to 27.3%) | 44.3% (43.2% to 45.5%) |
| Average of GBM and Google | 15.8% (14.9% to 16.6%) | 27.3% (26.2% to 28.3%) | 46.0% (44.8% to 47.2%) |
| The product's past return rate | 12.8% (12.0% to 13.8%) | 24.0% (22.9% to 25.1%) | 42.6% (41.4% to 43.9%) |
| True odds (the ceiling) | 24.9% (24.3% to 25.4%) | 39.0% (38.2% to 39.8%) | 56.5% (55.7% to 57.3%) |

## Twin orders: 1,166, of 1,166 customers

25.7% (23.3% to 28.1%) came back. Saying that of every order would give a log loss of 0.570 (0.545 to 0.596).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.535 (0.497 to 0.571) | 0.622 (0.588 to 0.655) | 0.587 (0.548 to 0.629) | 8.6 (8.0 to 9.3) | -8.6 (-9.2 to -8.0) |
| GBM | 0.672 (0.642 to 0.700) | 0.664 (0.631 to 0.697) | 0.555 (0.519 to 0.593) | 6.9 (6.3 to 7.5) | -6.9 (-7.5 to -6.3) |
| Google | 0.649 (0.619 to 0.678) | 0.664 (0.631 to 0.699) | 0.610 (0.576 to 0.642) | 8.9 (8.0 to 10.2) | +8.6 (+7.4 to +9.8) |
| GBM + Google | 0.737 (0.711 to 0.761) | 0.687 (0.655 to 0.720) | 0.535 (0.502 to 0.569) | 5.0 (4.4 to 5.6) | -5.0 (-5.6 to -4.3) |
| GBM, same formula without Google | 0.672 (0.642 to 0.700) | 0.664 (0.631 to 0.697) | 0.557 (0.520 to 0.595) | 7.4 (6.8 to 8.0) | -7.4 (-8.0 to -6.8) |
| GBM, tables only | 0.541 (0.503 to 0.577) | 0.619 (0.585 to 0.653) | 0.590 (0.550 to 0.632) | 9.0 (8.4 to 9.6) | -9.0 (-9.6 to -8.4) |
| GBM told the facts by hand | 0.799 (0.779 to 0.819) | 0.708 (0.675 to 0.741) | 0.518 (0.488 to 0.549) | 1.7 (1.2 to 2.4) | -1.7 (-2.3 to -1.1) |
| Google, tables only | 0.538 (0.500 to 0.576) | 0.620 (0.586 to 0.655) | 0.587 (0.548 to 0.628) | 7.2 (6.5 to 8.0) | -6.7 (-7.4 to -6.0) |
| Average of GBM and Google | 0.702 (0.674 to 0.728) | 0.680 (0.649 to 0.714) | 0.535 (0.506 to 0.564) | 2.9 (2.2 to 3.8) | +0.9 (+0.0 to +1.7) |
| The product's past return rate | 0.488 (0.447 to 0.525) | 0.603 (0.569 to 0.636) | 0.595 (0.554 to 0.637) | 9.0 (8.3 to 9.6) | -9.0 (-9.6 to -8.3) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.774 (0.744 to 0.804) | 0.477 (0.446 to 0.510) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.137 (-0.155 to -0.120) | -0.042 (-0.058 to -0.028) | +0.032 (+0.023 to +0.041) |
| Regression minus Google | -0.114 (-0.153 to -0.074) | -0.041 (-0.079 to -0.006) | -0.022 (-0.062 to +0.019) |
| Regression minus GBM + Google | -0.202 (-0.227 to -0.180) | -0.065 (-0.088 to -0.044) | +0.052 (+0.039 to +0.066) |
| GBM minus Google | +0.023 (-0.010 to +0.058) | +0.000 (-0.033 to +0.033) | -0.054 (-0.090 to -0.017) |
| GBM minus GBM + Google | -0.065 (-0.077 to -0.053) | -0.023 (-0.036 to -0.010) | +0.020 (+0.013 to +0.028) |
| Google minus GBM + Google | -0.088 (-0.114 to -0.064) | -0.023 (-0.045 to -0.002) | +0.074 (+0.044 to +0.103) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.2% (8.0% to 10.2%) | 17.5% (16.1% to 19.0%) | 30.6% (28.8% to 32.3%) |
| GBM | 10.2% (9.3% to 11.3%) | 20.4% (19.0% to 21.8%) | 36.0% (34.2% to 37.5%) |
| Google | 8.2% (7.3% to 9.2%) | 17.2% (15.9% to 18.5%) | 31.8% (30.0% to 33.4%) |
| GBM + Google | 11.6% (10.5% to 12.4%) | 20.9% (19.6% to 22.1%) | 36.8% (35.5% to 38.5%) |
| GBM, same formula without Google | 10.2% (9.3% to 11.3%) | 20.4% (19.0% to 21.8%) | 36.0% (34.2% to 37.5%) |
| GBM, tables only | 8.9% (8.0% to 10.2%) | 17.3% (15.8% to 18.9%) | 30.8% (29.1% to 32.7%) |
| GBM told the facts by hand | 11.6% (10.8% to 12.5%) | 22.8% (21.7% to 23.9%) | 39.6% (38.2% to 41.2%) |
| Google, tables only | 8.1% (7.0% to 9.3%) | 17.2% (15.8% to 18.8%) | 32.0% (30.3% to 33.9%) |
| Average of GBM and Google | 11.5% (10.4% to 12.3%) | 19.7% (18.3% to 21.0%) | 34.3% (32.4% to 35.7%) |
| The product's past return rate | 8.6% (8.0% to 9.4%) | 16.3% (15.4% to 17.3%) | 29.8% (28.4% to 31.3%) |
| True odds (the ceiling) | 14.5% (13.9% to 15.0%) | 26.5% (25.6% to 27.3%) | 45.9% (44.9% to 47.0%) |

## Twins: 583 pairs, 461 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 461 | All pairs, 583 | The other customer told something that is no problem with this product, 303 | The other customer told only of something that is over, and said so, 78 | The other customer told only of somebody else's problem, 80 | The other customer told nothing on the subject, 122 |
|---|---|---|---|---|---|---|
| Regression | 54.0% (49.5% to 58.6%) | 50.6% (46.6% to 54.7%) | 54.1% (48.5% to 59.7%) | 52.6% (41.0% to 63.3%) | 55.0% (43.8% to 65.4%) | 37.7% (29.5% to 46.7%) |
| GBM | 78.3% (74.3% to 82.0%) | 73.6% (69.9% to 77.0%) | 77.2% (72.0% to 82.2%) | 79.5% (69.2% to 88.5%) | 81.2% (71.3% to 90.0%) | 55.7% (46.7% to 64.2%) |
| Google | 86.6% (83.1% to 89.6%) | 85.6% (82.5% to 88.2%) | 84.8% (80.3% to 88.8%) | 91.0% (82.6% to 96.2%) | 88.8% (80.0% to 95.0%) | 82.0% (74.2% to 88.5%) |
| GBM + Google | 88.9% (85.8% to 91.5%) | 86.3% (83.2% to 89.0%) | 87.5% (83.2% to 91.1%) | 91.0% (82.6% to 97.4%) | 92.5% (84.6% to 97.5%) | 76.2% (68.0% to 82.9%) |
| GBM, same formula without Google | 78.3% (74.3% to 82.0%) | 73.6% (69.9% to 77.0%) | 77.2% (72.0% to 82.2%) | 79.5% (69.2% to 88.5%) | 81.2% (71.3% to 90.0%) | 55.7% (46.7% to 64.2%) |
| GBM, tables only | 54.7% (50.1% to 59.2%) | 50.6% (46.6% to 54.6%) | 52.5% (46.5% to 58.1%) | 59.0% (47.4% to 69.2%) | 58.8% (47.5% to 68.9%) | 35.2% (27.1% to 44.1%) |
| GBM told the facts by hand | 93.9% (91.4% to 96.1%) | 93.1% (90.8% to 95.2%) | 97.4% (94.9% to 99.0%) | 75.6% (65.1% to 84.6%) | 98.8% (93.2% to 100.0%) | 90.2% (83.6% to 95.1%) |
| Google, tables only | 56.6% (52.1% to 61.1%) | 52.7% (48.6% to 56.7%) | 52.8% (46.9% to 58.4%) | 64.1% (53.0% to 74.4%) | 63.7% (52.5% to 73.8%) | 37.7% (29.5% to 46.6%) |
| Average of GBM and Google | 88.3% (85.0% to 91.1%) | 86.5% (83.4% to 89.4%) | 86.5% (82.2% to 90.4%) | 92.3% (84.2% to 97.4%) | 91.2% (83.0% to 96.2%) | 79.5% (71.5% to 86.1%) |
| The product's past return rate | 50.0% (45.5% to 54.5%) | 50.0% (46.0% to 54.0%) | 50.0% (44.4% to 55.6%) | 50.0% (39.2% to 60.8%) | 50.0% (39.3% to 60.7%) | 50.0% (41.3% to 58.7%) |
| True odds (the ceiling) | 97.6% (95.8% to 98.9%) | 97.6% (96.0% to 98.8%) | 98.4% (96.2% to 99.7%) | 98.7% (93.1% to 100.0%) | 93.8% (86.2% to 98.8%) | 97.5% (93.0% to 100.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (45.6% to 54.6%) | 50.2% (46.1% to 54.2%) |
| More returns refused | 49.9% (45.4% to 54.4%) | 50.0% (46.0% to 54.0%) |
| More text by the customer | 51.7% (47.2% to 56.3%) | 50.9% (46.8% to 55.1%) |
| More conversations | 50.9% (46.3% to 55.4%) | 49.8% (45.8% to 53.9%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 130 | 0.70 (0.59 to 0.80) | 0.73 (0.61 to 0.82) | 0.38 (0.20 to 0.53) | 0.73 (0.62 to 0.81) |
| Runs into something told in words only | 108 | 0.69 (0.54 to 0.80) | 0.71 (0.57 to 0.81) | 0.34 (0.14 to 0.52) | 0.70 (0.56 to 0.80) |
| Runs into something told by photo only (few) | 3 | -1.00 | -1.00 | -1.00 | -1.00 |
| Runs into something told in words and by photo (few) | 19 | 0.63 (0.17 to 0.88) | 0.69 (0.25 to 0.92) | 0.63 (0.21 to 0.84) | 0.78 (0.41 to 0.95) |
| Runs into something never told | 172 | 0.71 (0.61 to 0.79) | 0.72 (0.62 to 0.80) | 0.67 (0.56 to 0.75) | 0.73 (0.63 to 0.80) |
| Runs into nothing | 6,424 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 563 | 0.84 (0.80 to 0.86) | 0.84 (0.80 to 0.87) | 0.73 (0.68 to 0.77) | 0.83 (0.80 to 0.86) |
| Last contact by email | 2,395 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by chat | 1,665 | 0.81 (0.79 to 0.83) | 0.83 (0.80 to 0.85) | 0.74 (0.72 to 0.77) | 0.82 (0.80 to 0.84) |
| Last contact by phone | 2,666 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,139 | 0.78 (0.75 to 0.81) | 0.80 (0.77 to 0.82) | 0.75 (0.71 to 0.77) | 0.79 (0.77 to 0.82) |
| 2 or 3 conversations | 1,838 | 0.82 (0.81 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 1,914 | 0.82 (0.80 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| 8 or more conversations | 1,835 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.78 (0.75 to 0.80) | 0.87 (0.85 to 0.88) |
| Was denied a return before | 1,326 | 0.84 (0.82 to 0.86) | 0.84 (0.82 to 0.86) | 0.75 (0.71 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return (few) | 33 | 0.64 (0.30 to 0.83) | 0.71 (0.39 to 0.89) | 0.56 (0.20 to 0.77) | 0.69 (0.36 to 0.86) |
| Never denied a return | 5,400 | 0.82 (0.81 to 0.83) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,414 | 0.84 (0.81 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.80) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 10 | 0.58 | 0.64 | 0.85 | 0.68 |
| No approved return left unsent | 5,312 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 855 | 0.76 (0.71 to 0.79) | 0.76 (0.72 to 0.79) | 0.70 (0.66 to 0.74) | 0.76 (0.72 to 0.79) |
| Customer for a year or more | 5,871 | 0.83 (0.82 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 397 | 0.69 (0.63 to 0.75) | 0.73 (0.68 to 0.78) | 0.62 (0.55 to 0.67) | 0.72 (0.67 to 0.77) |
| On sale for 3 months or more | 6,329 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 4,129 | 0.81 (0.80 to 0.83) | 0.83 (0.81 to 0.84) | 0.75 (0.74 to 0.77) | 0.82 (0.81 to 0.83) |
| At least one photo | 2,597 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 534 | 76.4% (72.6% to 80.0%) | 436 | 87.6% (84.2% to 90.4%) | 81.0% (76.8% to 84.6%) |
| told by photo only | 124 | 39.5% (30.6% to 48.4%) | 121 | 76.9% (68.6% to 84.3%) | 45.5% (36.4% to 54.5%) |
| told in words and by photo | 44 | 77.3% (62.8% to 88.9%) | 26 | 92.3% (75.9% to 100.0%) | 80.8% (62.1% to 92.3%) |
| never told | 167 | 3.0% (0.6% to 6.8%) | 0 | - | - |
| told less than 3 months ago | 51 | 68.6% (54.7% to 80.8%) | 26 | 96.2% (81.1% to 100.0%) | 84.6% (66.5% to 96.2%) |
| told 3 to 12 months ago | 159 | 74.8% (67.3% to 81.7%) | 133 | 88.7% (82.2% to 93.2%) | 72.2% (63.9% to 79.7%) |
| told 1 to 2 years ago | 157 | 68.8% (61.2% to 75.8%) | 135 | 84.4% (77.4% to 89.6%) | 77.8% (70.0% to 84.4%) |
| told more than 2 years ago | 335 | 68.4% (63.2% to 73.6%) | 289 | 83.7% (79.0% to 87.9%) | 71.3% (65.7% to 76.5%) |
| told by email | 285 | 66.7% (60.9% to 72.2%) | 247 | 84.6% (79.6% to 89.1%) | 69.6% (63.6% to 75.7%) |
| told by chat | 189 | 64.5% (57.5% to 71.3%) | 148 | 83.8% (77.0% to 89.9%) | 68.9% (61.1% to 76.3%) |
| told by phone | 228 | 78.5% (72.7% to 83.8%) | 188 | 88.3% (82.9% to 92.5%) | 82.5% (76.4% to 87.8%) |
| told no fact while being denied a return | 669 | 69.7% (66.0% to 73.2%) | 554 | 86.1% (83.0% to 89.0%) | 73.3% (69.5% to 76.9%) |
| told a fact while being denied a return | 33 | 75.8% (59.0% to 87.9%) | 29 | 75.9% (57.9% to 89.7%) | 79.3% (61.6% to 93.1%) |
| told no fact about a return approved but never sent | 693 | 70.0% (66.4% to 73.6%) | 578 | 85.8% (82.7% to 88.6%) | 73.5% (69.5% to 77.2%) |
| told a fact about a return approved but never sent (few) | 9 | 66.7% | 5 | 60.0% | 80.0% |
| 1 conversation | 114 | 71.9% (63.1% to 79.8%) | 102 | 87.2% (79.4% to 93.1%) | 77.5% (68.4% to 85.3%) |
| 2 or 3 conversations | 225 | 76.0% (70.0% to 81.8%) | 207 | 84.5% (79.0% to 89.4%) | 72.0% (65.5% to 77.8%) |
| 4 to 7 conversations | 215 | 67.9% (61.3% to 74.2%) | 175 | 87.4% (81.7% to 91.5%) | 79.4% (72.8% to 85.7%) |
| 8 or more conversations | 148 | 62.2% (53.4% to 70.2%) | 99 | 82.8% (74.2% to 89.9%) | 62.6% (52.8% to 71.7%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 57 | 8.8% (1.8% to 19.0%) | 33 | 66.7% (49.6% to 81.8%) | 84.9% (69.1% to 97.0%) | 116 | 1.7% (0.0% to 9.1%) |
| petite | 52 | 59.6% (45.1% to 72.5%) | 39 | 84.6% (70.3% to 94.9%) | 66.7% (51.0% to 82.0%) | 63 | 12.7% (4.8% to 23.2%) |
| tall | 51 | 60.8% (46.7% to 73.3%) | 35 | 82.9% (67.3% to 94.3%) | 71.4% (54.9% to 85.7%) | 39 | 0.0% (0.0% to 9.4%) |
| iphone_home | 39 | 74.4% (58.9% to 87.2%) | 35 | 88.6% (74.1% to 97.1%) | 94.3% (81.4% to 100.0%) | 54 | 0.0% (0.0% to 6.6%) |
| hates_assembly | 34 | 52.9% (35.3% to 68.5%) | 33 | 72.7% (54.5% to 87.9%) | 63.6% (46.6% to 78.8%) | 11 | 0.0% (0.0% to 25.9%) |
| hates_synthetics (few) | 30 | 76.7% (58.9% to 90.3%) | 24 | 95.8% (79.8% to 100.0%) | 87.5% (69.0% to 100.0%) | 78 | 5.1% (1.2% to 12.6%) |
| android_home (few) | 28 | 92.9% (77.3% to 100.0%) | 26 | 96.2% (81.1% to 100.0%) | 100.0% (87.1% to 100.0%) | 40 | 0.0% (0.0% to 8.8%) |
| no_apps (few) | 28 | 92.9% (77.3% to 100.0%) | 28 | 100.0% (87.9% to 100.0%) | 96.4% (82.3% to 100.0%) | 16 | 6.2% (0.0% to 28.3%) |
| wide_feet (few) | 28 | 100.0% (87.9% to 100.0%) | 22 | 90.9% (72.2% to 100.0%) | 63.6% (40.9% to 81.8%) | 35 | 5.7% (0.0% to 18.7%) |
| wool_itch (few) | 24 | 91.7% (74.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 64.7% (41.2% to 88.2%) | 60 | 1.7% (0.0% to 8.9%) |
| low_sugar (few) | 21 | 85.7% (65.4% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 62.5% (37.5% to 87.5%) | 15 | 0.0% (0.0% to 21.5%) |
| tiny_counter (few) | 21 | 71.4% (50.0% to 90.5%) | 21 | 71.4% (50.0% to 90.5%) | 66.7% (45.4% to 85.7%) | 26 | 0.0% (0.0% to 12.9%) |
| sleeps_hot (few) | 20 | 95.0% (76.4% to 100.0%) | 19 | 94.7% (75.4% to 100.0%) | 73.7% (51.2% to 89.5%) | 13 | 7.7% (0.0% to 33.3%) |
| helps_parent (few) | 19 | 10.5% (0.0% to 31.4%) | 17 | 58.8% (35.3% to 82.3%) | 47.1% (23.5% to 70.6%) | 33 | 0.0% (0.0% to 11.3%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 20 | 0.0% (0.0% to 16.1%) |
| partner_vetoes (few) | 18 | 44.4% (22.2% to 70.6%) | 11 | 90.9% (62.3% to 100.0%) | 63.6% (35.4% to 90.9%) | 44 | 0.0% (0.0% to 9.0%) |
| vegan (few) | 18 | 100.0% (82.4% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 100.0% (75.8% to 100.0%) | 32 | 9.4% (0.0% to 24.2%) |
| between_sizes (few) | 16 | 68.8% (43.8% to 87.5%) | 14 | 78.6% (52.4% to 100.0%) | 64.3% (35.7% to 85.7%) | 59 | 15.2% (6.6% to 27.3%) |
| small_hands (few) | 15 | 80.0% (54.8% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 60.0% (33.3% to 86.7%) | 9 | 0.0% |
| no_outdoor_space (few) | 14 | 100.0% (78.5% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 12 | 0.0% (0.0% to 24.2%) |
| fragrance_sensitive (few) | 13 | 100.0% (77.2% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 70.0% (39.7% to 90.0%) | 17 | 0.0% (0.0% to 19.4%) |
| nickel_allergy (few) | 13 | 92.3% (66.7% to 100.0%) | 11 | 90.9% (62.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 10 | 0.0% (0.0% to 27.8%) |
| induction_hob (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 63.6% (35.4% to 90.9%) | 18 | 0.0% (0.0% to 18.4%) |
| one_event (few) | 11 | 18.2% (0.0% to 47.7%) | 11 | 81.8% (52.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 22 | 0.0% (0.0% to 16.8%) |
| back_injury (few) | 10 | 90.0% (59.6% to 100.0%) | 9 | 77.8% | 66.7% | 15 | 13.3% (0.0% to 37.9%) |
| gluten_free (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 88.9% | 10 | 0.0% (0.0% to 27.8%) |
| no_plastic_food (few) | 10 | 100.0% (72.2% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 10 | 0.0% (0.0% to 27.8%) |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 13 | 0.0% (0.0% to 24.2%) |
| old_wiring (few) | 9 | 44.4% | 9 | 77.8% | 66.7% | 10 | 0.0% (0.0% to 27.8%) |
| picky_cat (few) | 9 | 55.6% | 8 | 75.0% | 75.0% | 13 | 15.4% (0.0% to 43.4%) |
| heavy_chewer (few) | 8 | 75.0% | 8 | 100.0% | 62.5% | 12 | 8.3% (0.0% to 35.4%) |
| weak_wifi (few) | 8 | 87.5% | 8 | 75.0% | 75.0% | 4 | 0.0% |
| narrow_feet (few) | 7 | 71.4% | 7 | 85.7% | 42.9% | 19 | 0.0% (0.0% to 17.6%) |
| low_vision (few) | 6 | 66.7% | 5 | 60.0% | 60.0% | 13 | 0.0% (0.0% to 24.2%) |
| mouthing_toddler (few) | 6 | 33.3% | 6 | 66.7% | 83.3% | 13 | 0.0% (0.0% to 24.2%) |
| noise_sensitive (few) | 5 | 60.0% | 5 | 80.0% | 60.0% | 13 | 0.0% (0.0% to 22.8%) |
| small_apartment (few) | 5 | 80.0% | 4 | 100.0% | 100.0% | 14 | 7.1% (0.0% to 31.5%) |
| big_head (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 4 | 0.0% |
| narrow_stairs (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 6 | 33.3% |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| old_tv (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 8 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 8 | 12.5% |
| wrist_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 6,382 | 119 | 0.947 (0.927 to 0.963) | 58.0% (47.9% to 67.5%) | 1.1% (0.8% to 1.4%) |
| twins | 1,166 | 583 | 0.926 (0.911 to 0.941) | 72.4% (68.6% to 76.2%) | 2.9% (1.5% to 4.6%) |

### What the photos add

Everyday orders with a photo in view, 2,595: ranking score 0.769 (0.750 to 0.787) with photos, 0.778 (0.760 to 0.796) without, difference -0.009 (-0.015 to -0.003).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 436 | 87.6% (84.2% to 90.6%) | 87.6% (84.2% to 90.6%) | +0.0 (-1.1 to +1.1) |
| told by photo only | 120 | 77.5% (69.2% to 85.0%) | 60.0% (50.8% to 69.2%) | +17.5 (+9.9 to +25.0) |
| told in words and by photo (few) | 26 | 92.3% (75.9% to 100.0%) | 92.3% (75.9% to 100.0%) | +0.0 (-14.8 to +14.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 158 | 122 | -0.03 (-0.16 to +0.08) | +0.02 (-0.09 to +0.12) | -0.03 (-0.14 to +0.07) |
| twins, over or somebody else's, against all others | 158 | 425 | -0.12 (-0.22 to -0.01) | -0.04 (-0.13 to +0.03) | -0.08 (-0.16 to -0.00) |
| twins, over | 78 | 122 | -0.09 (-0.23 to +0.05) | +0.04 (-0.08 to +0.16) | -0.03 (-0.14 to +0.08) |
| twins, somebody else's | 80 | 122 | +0.04 (-0.11 to +0.20) | -0.01 (-0.14 to +0.11) | -0.02 (-0.15 to +0.11) |
| twins, no problem with this product | 303 | 122 | +0.13 (+0.02 to +0.24) | +0.09 (-0.01 to +0.19) | +0.08 (-0.02 to +0.18) |
| everyday, any | 526 | 5570 | +0.09 (+0.02 to +0.16) | +0.04 (-0.02 to +0.09) | +0.04 (-0.01 to +0.10) |
| everyday, over | 18 | 5570 | +0.08 (-0.22 to +0.36) | +0.26 (+0.00 to +0.50) | +0.20 (-0.02 to +0.41) |
| everyday, no problem with this product | 511 | 5570 | +0.09 (+0.02 to +0.17) | +0.04 (-0.02 to +0.09) | +0.04 (-0.01 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 7,892 | 0 | 0 | 55,028,720 | 5,258 | 41,510 | 0.64 |
| test | tables | 7,894 | 0 | 0 | 32,969,844 | 3,284 | 24,889 | 0.48 |
| test | no_photos | 3,054 | 0 | 0 | 27,880,099 | 7,772 | 39,870 | 0.58 |
| past | messy | 4,060 | 0 | 0 | 17,138,145 | 3,180 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K85TYEAJZDR | Laundry Detergent Pods, 112 Count | 3% | 4% | 47% | 9% | 34% | yes |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 23% | 26% | no |
| Twins: told something that is no problem with this product | KP3EZYBN94Z | Silk Tie and Pocket Square Set | 17% | 17% | 20% | 17% | 6% | no |
| Twins: told only old news or somebody else's problem | KMJH5W4GEE7 | Aluminum Moka Pot, 6 Cup | 10% | 11% | 15% | 11% | 12% | no |
| Twins: told nothing on the subject | KAMDVJS62EF | Bluetooth Item Trackers for Android, 4-Pack | 13% | 14% | 17% | 14% | 10% | no |
| Everyday: runs into something told in words | K695T3K8K44 | Women's Lightweight Puffer Vest | 28% | 34% | 38% | 32% | 47% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 27% | 31% | yes |
| Everyday: runs into something never told | K8KPGJE668T | Bagless Upright Vacuum | 15% | 14% | 28% | 15% | 77% | yes |
| Everyday: a false lead | KRBJ32VA7KY | Organic Quinoa and Lentil Mix, 4 lb | 4% | 3% | 14% | 5% | 1% | no |
| Everyday: runs into nothing and came back | KKWHFZ7CEYA | Kids' Slip-On Play Shoes | 21% | 19% | 20% | 19% | 38% | yes |
| Everyday: runs into nothing and was kept | KGNZCAKHT84 | Folding Storage Ottoman Cube | 9% | 9% | 11% | 9% | 9% | no |
| All test orders: the customer told a fact while being denied a return | KHEPFQW248M | Packable Rain Jacket, Taped Seams | 35% | 33% | 23% | 28% | 4% | no |
