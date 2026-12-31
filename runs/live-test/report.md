# Report: live-test

> **PROVISIONAL: 8,226 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 4,228 of 9,410 past orders.**

Made 2026-12-31 01:06 UTC from 8,226 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.089 to -0.073), n = 7,002 of 3,250 customers<br>What M1 can show is limited: 134 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.010 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.089 to -0.072), n = 7,002 of 3,250 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 7,002 of 3,250 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.007 to +0.004). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.030 to -0.019), n = 7,002 of 3,250 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.2% (83.9% to 90.1%), n = 484<br>Google minus GBM, hard twins: right twins +8.9 (+4.8 to +13.0) points, n = 484<br>Hard pairs whose other customer told of something harmless here, 321: Google 85.7% (81.4% to 89.4%), GBM 77.3% (72.4% to 81.9%).<br>Hard pairs whose other customer told of something over, and said so, 80: Google 91.2% (83.0% to 97.5%), GBM 80.0% (70.0% to 88.8%).<br>Of these, an agent answered that it does not stand in the way, 46: Google 89.1% (77.0% to 97.8%), GBM 73.9% (59.7% to 87.0%).<br>Of these, an agent did not answer that it does not stand in the way, 34: Google 94.1% (80.9% to 100.0%), GBM 88.2% (73.4% to 97.1%).<br>Hard pairs whose other customer told of somebody else's problem, 83: Google 89.2% (80.7% to 95.2%), GBM 80.7% (71.0% to 89.2%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (3.1 to 3.8) points, n = 7,002 of 3,250 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+3.1 to +3.8) points, n = 7,002 of 3,250 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 81.6% (72.2% to 89.7%), n = 87<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 66.7% (56.2% to 77.0%), n = 87<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +14.9 (+6.8 to +23.2) points, n = 87<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 87 pairs: 81.6% (72.2% to 89.7%) with photos, 66.7% (56.2% to 77.0%) without. The photos move Google from the wrong customer to the right one in 14 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 54 pairs remain without the 33 in which a customer's words describe another view than the picture: 79.6% (67.1% to 88.9%) with photos, 63.0% (49.6% to 75.9%) without. The photos move Google from the wrong customer to the right one in 10 pairs and from the right one to the wrong one in 1.<br>All 96 hard pairs told by photo only: 83.3% (74.6% to 90.6%) with photos, 68.8% (58.9% to 77.1%) without. The photos move Google from the wrong customer to the right one in 15 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.7% (44.7% to 64.3%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.024 (-0.144 to 0.103), n = 128 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.000 (-0.002 to +0.002), n = 7,002 of 3,250 customers<br>The gain is too small to matter. |

## Everyday orders: 7,002, of 3,250 customers

Orders of one customer are alike, so they tell as much as 4,750 independent orders would about the true odds, and as 6,481 about what came back.

14.2% (13.4% to 15.0%) came back. Saying that of every order would give a log loss of 0.408 (0.394 to 0.424).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.827 (0.817 to 0.837) | 0.745 (0.729 to 0.761) | 0.360 (0.346 to 0.374) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM | 0.838 (0.828 to 0.846) | 0.749 (0.732 to 0.765) | 0.358 (0.344 to 0.372) | 0.4 (0.3 to 0.8) | +0.3 (-0.0 to +0.6) |
| Google | 0.757 (0.744 to 0.768) | 0.722 (0.705 to 0.739) | 0.379 (0.365 to 0.394) | 3.5 (3.1 to 3.8) | +3.5 (+3.1 to +3.8) |
| GBM + Google | 0.837 (0.827 to 0.845) | 0.749 (0.732 to 0.764) | 0.358 (0.344 to 0.373) | 0.6 (0.4 to 0.9) | +0.1 (-0.2 to +0.4) |
| GBM, same formula without Google | 0.838 (0.828 to 0.846) | 0.749 (0.732 to 0.765) | 0.358 (0.344 to 0.373) | 0.6 (0.4 to 0.9) | -0.1 (-0.4 to +0.2) |
| GBM, tables only | 0.837 (0.828 to 0.846) | 0.747 (0.730 to 0.763) | 0.359 (0.345 to 0.373) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM told the facts by hand | 0.839 (0.830 to 0.848) | 0.752 (0.736 to 0.768) | 0.356 (0.342 to 0.370) | 0.4 (0.3 to 0.7) | +0.3 (-0.0 to +0.5) |
| Google, tables only | 0.781 (0.770 to 0.792) | 0.727 (0.710 to 0.743) | 0.369 (0.355 to 0.385) | 1.3 (1.0 to 1.6) | +1.2 (+0.9 to +1.5) |
| Average of GBM and Google | 0.813 (0.802 to 0.822) | 0.740 (0.723 to 0.756) | 0.364 (0.350 to 0.378) | 1.9 (1.6 to 2.2) | +1.9 (+1.6 to +2.2) |
| The product's past return rate | 0.765 (0.752 to 0.778) | 0.722 (0.706 to 0.738) | 0.370 (0.355 to 0.385) | 0.2 (0.2 to 0.6) | +0.2 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.794 to 0.823) | 0.319 (0.305 to 0.334) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.013 to -0.007) | -0.004 (-0.007 to -0.001) | +0.002 (+0.000 to +0.003) |
| Regression minus Google | +0.070 (+0.062 to +0.079) | +0.023 (+0.015 to +0.032) | -0.020 (-0.025 to -0.015) |
| Regression minus GBM + Google | -0.009 (-0.013 to -0.006) | -0.004 (-0.007 to -0.000) | +0.001 (-0.000 to +0.003) |
| GBM minus Google | +0.081 (+0.073 to +0.089) | +0.027 (+0.019 to +0.035) | -0.021 (-0.026 to -0.017) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.002) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.080 (-0.087 to -0.072) | -0.027 (-0.034 to -0.019) | +0.021 (+0.017 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.5% (14.7% to 16.3%) | 27.9% (26.8% to 28.9%) | 46.2% (45.0% to 47.3%) |
| GBM | 16.3% (15.5% to 17.2%) | 28.3% (27.3% to 29.4%) | 47.1% (45.9% to 48.2%) |
| Google | 14.0% (13.2% to 14.9%) | 25.9% (24.8% to 27.0%) | 43.5% (42.1% to 44.6%) |
| GBM + Google | 16.2% (15.4% to 17.1%) | 28.4% (27.3% to 29.5%) | 47.2% (46.0% to 48.3%) |
| GBM, same formula without Google | 16.3% (15.5% to 17.2%) | 28.3% (27.3% to 29.4%) | 47.1% (45.9% to 48.2%) |
| GBM, tables only | 16.0% (15.1% to 16.8%) | 28.0% (26.9% to 29.1%) | 46.6% (45.4% to 47.8%) |
| GBM told the facts by hand | 16.7% (16.0% to 17.6%) | 28.6% (27.6% to 29.7%) | 47.3% (46.2% to 48.5%) |
| Google, tables only | 14.9% (14.1% to 15.7%) | 26.2% (25.2% to 27.3%) | 44.4% (43.2% to 45.6%) |
| Average of GBM and Google | 15.8% (14.9% to 16.6%) | 27.4% (26.3% to 28.4%) | 46.0% (44.8% to 47.1%) |
| The product's past return rate | 12.9% (12.1% to 13.8%) | 23.9% (22.8% to 25.1%) | 42.8% (41.5% to 44.0%) |
| True odds (the ceiling) | 24.9% (24.3% to 25.5%) | 39.0% (38.1% to 39.8%) | 56.5% (55.7% to 57.3%) |

## Twin orders: 1,224, of 1,224 customers

25.2% (23.1% to 27.6%) came back. Saying that of every order would give a log loss of 0.565 (0.542 to 0.591).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.537 (0.502 to 0.573) | 0.625 (0.591 to 0.658) | 0.578 (0.540 to 0.621) | 8.5 (8.0 to 9.2) | -8.5 (-9.1 to -8.0) |
| GBM | 0.672 (0.643 to 0.701) | 0.669 (0.634 to 0.702) | 0.547 (0.513 to 0.586) | 6.9 (6.3 to 7.4) | -6.9 (-7.4 to -6.3) |
| Google | 0.650 (0.619 to 0.679) | 0.669 (0.635 to 0.703) | 0.601 (0.569 to 0.636) | 8.7 (7.8 to 9.9) | +8.5 (+7.3 to +9.7) |
| GBM + Google | 0.728 (0.703 to 0.753) | 0.689 (0.655 to 0.722) | 0.531 (0.499 to 0.567) | 5.6 (5.1 to 6.2) | -5.6 (-6.2 to -5.1) |
| GBM, same formula without Google | 0.672 (0.643 to 0.701) | 0.669 (0.634 to 0.702) | 0.549 (0.514 to 0.589) | 7.5 (7.0 to 8.1) | -7.5 (-8.1 to -7.0) |
| GBM, tables only | 0.544 (0.508 to 0.579) | 0.622 (0.587 to 0.654) | 0.581 (0.543 to 0.624) | 8.9 (8.4 to 9.6) | -8.9 (-9.5 to -8.3) |
| GBM told the facts by hand | 0.799 (0.779 to 0.819) | 0.714 (0.679 to 0.746) | 0.510 (0.481 to 0.544) | 1.7 (1.2 to 2.4) | -1.7 (-2.3 to -1.1) |
| Google, tables only | 0.539 (0.502 to 0.575) | 0.625 (0.589 to 0.656) | 0.577 (0.541 to 0.619) | 7.1 (6.5 to 7.9) | -6.7 (-7.4 to -6.1) |
| Average of GBM and Google | 0.702 (0.675 to 0.727) | 0.685 (0.651 to 0.719) | 0.527 (0.500 to 0.558) | 3.0 (2.2 to 3.8) | +0.8 (-0.0 to +1.6) |
| The product's past return rate | 0.488 (0.451 to 0.523) | 0.604 (0.570 to 0.636) | 0.587 (0.547 to 0.629) | 8.9 (8.3 to 9.5) | -8.9 (-9.5 to -8.3) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.778 (0.750 to 0.806) | 0.470 (0.442 to 0.501) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.135 (-0.153 to -0.118) | -0.043 (-0.057 to -0.028) | +0.032 (+0.023 to +0.039) |
| Regression minus Google | -0.113 (-0.153 to -0.073) | -0.044 (-0.078 to -0.007) | -0.023 (-0.063 to +0.016) |
| Regression minus GBM + Google | -0.191 (-0.213 to -0.171) | -0.063 (-0.081 to -0.045) | +0.047 (+0.036 to +0.058) |
| GBM minus Google | +0.022 (-0.011 to +0.058) | -0.001 (-0.032 to +0.032) | -0.054 (-0.090 to -0.019) |
| GBM minus GBM + Google | -0.057 (-0.064 to -0.050) | -0.020 (-0.026 to -0.014) | +0.016 (+0.011 to +0.020) |
| Google minus GBM + Google | -0.078 (-0.111 to -0.049) | -0.019 (-0.048 to +0.009) | +0.070 (+0.039 to +0.103) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.0% (7.9% to 10.0%) | 17.4% (16.0% to 18.8%) | 30.9% (29.2% to 32.5%) |
| GBM | 10.2% (9.1% to 11.1%) | 20.2% (18.8% to 21.6%) | 36.1% (34.3% to 37.8%) |
| Google | 8.2% (7.4% to 9.2%) | 17.1% (15.8% to 18.2%) | 31.5% (30.0% to 33.2%) |
| GBM + Google | 11.4% (10.4% to 12.3%) | 20.7% (19.7% to 22.0%) | 37.4% (35.8% to 38.9%) |
| GBM, same formula without Google | 10.2% (9.1% to 11.1%) | 20.2% (18.8% to 21.6%) | 36.1% (34.3% to 37.8%) |
| GBM, tables only | 8.8% (7.8% to 10.0%) | 17.4% (15.8% to 18.9%) | 31.4% (29.4% to 33.1%) |
| GBM told the facts by hand | 11.7% (10.8% to 12.5%) | 23.0% (21.9% to 24.0%) | 39.8% (38.4% to 41.3%) |
| Google, tables only | 8.2% (7.1% to 9.3%) | 17.1% (15.8% to 18.6%) | 32.2% (30.5% to 33.9%) |
| Average of GBM and Google | 11.4% (10.4% to 12.3%) | 19.6% (18.4% to 21.0%) | 34.2% (32.3% to 35.6%) |
| The product's past return rate | 8.6% (8.0% to 9.3%) | 16.3% (15.4% to 17.2%) | 29.9% (28.5% to 31.2%) |
| True odds (the ceiling) | 14.5% (14.0% to 15.0%) | 26.5% (25.7% to 27.3%) | 46.1% (45.0% to 47.1%) |

## Twins: 612 pairs, 484 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 484 | All pairs, 612 | The other customer told something that is no problem with this product, 321 | The other customer told only of something that is over, and said so, 80 | The other customer told only of somebody else's problem, 83 | The other customer told nothing on the subject, 128 |
|---|---|---|---|---|---|---|
| Regression | 54.8% (50.2% to 59.1%) | 51.1% (47.2% to 55.1%) | 54.8% (49.2% to 60.2%) | 53.8% (42.5% to 65.0%) | 55.4% (44.6% to 66.3%) | 37.5% (28.9% to 46.1%) |
| GBM | 78.3% (74.4% to 82.0%) | 73.5% (69.9% to 77.0%) | 77.3% (72.3% to 81.6%) | 80.0% (70.0% to 88.8%) | 80.7% (71.0% to 89.2%) | 55.5% (46.8% to 64.8%) |
| Google | 87.2% (83.9% to 90.1%) | 86.1% (83.2% to 88.9%) | 85.7% (81.4% to 89.1%) | 91.2% (83.0% to 97.5%) | 89.2% (80.7% to 95.2%) | 82.0% (74.5% to 89.1%) |
| GBM + Google | 86.6% (83.2% to 89.7%) | 84.6% (81.6% to 87.4%) | 85.4% (81.0% to 89.1%) | 86.2% (77.0% to 93.8%) | 91.6% (83.6% to 97.6%) | 77.3% (69.4% to 84.4%) |
| GBM, same formula without Google | 78.3% (74.4% to 82.0%) | 73.5% (69.9% to 77.0%) | 77.3% (72.3% to 81.6%) | 80.0% (70.0% to 88.8%) | 80.7% (71.0% to 89.2%) | 55.5% (46.8% to 64.8%) |
| GBM, tables only | 55.4% (50.8% to 59.7%) | 51.1% (47.2% to 55.1%) | 53.3% (47.8% to 58.7%) | 60.0% (48.8% to 72.5%) | 59.0% (48.2% to 69.9%) | 35.2% (27.3% to 43.8%) |
| GBM told the facts by hand | 94.0% (91.5% to 96.1%) | 93.1% (90.8% to 95.3%) | 97.2% (94.8% to 98.8%) | 76.2% (65.9% to 85.0%) | 98.8% (93.5% to 100.0%) | 89.8% (83.4% to 94.5%) |
| Google, tables only | 56.6% (52.1% to 61.0%) | 52.6% (48.5% to 56.7%) | 53.3% (47.8% to 58.7%) | 63.7% (52.5% to 73.8%) | 62.6% (51.8% to 72.3%) | 37.5% (29.6% to 46.9%) |
| Average of GBM and Google | 88.6% (85.5% to 91.3%) | 86.8% (83.9% to 89.5%) | 86.9% (82.8% to 90.6%) | 92.5% (84.6% to 97.5%) | 91.6% (83.6% to 96.4%) | 79.7% (71.9% to 86.7%) |
| The product's past return rate | 50.0% (45.6% to 54.4%) | 50.0% (46.1% to 53.9%) | 50.0% (44.6% to 55.4%) | 50.0% (39.3% to 60.7%) | 50.0% (39.5% to 60.5%) | 50.0% (41.5% to 58.5%) |
| True odds (the ceiling) | 97.7% (96.0% to 99.0%) | 97.7% (96.2% to 98.9%) | 98.4% (96.4% to 99.7%) | 98.8% (93.2% to 100.0%) | 94.0% (86.7% to 98.8%) | 97.7% (93.3% to 100.0%) |
| Google, no photos | 84.1% (80.6% to 87.2%) | 81.9% (78.6% to 84.8%) | 81.6% (77.0% to 85.5%) | 90.0% (81.5% to 96.2%) | 87.9% (79.2% to 95.2%) | 73.4% (65.2% to 81.2%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (45.8% to 54.6%) | 50.2% (46.3% to 54.2%) |
| More returns refused | 49.9% (45.5% to 54.3%) | 50.0% (46.1% to 53.9%) |
| More text by the customer | 51.1% (46.6% to 55.6%) | 50.6% (46.6% to 54.5%) |
| More conversations | 51.1% (46.7% to 55.6%) | 50.1% (46.1% to 54.0%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 134 | 0.71 (0.59 to 0.81) | 0.73 (0.62 to 0.82) | 0.39 (0.20 to 0.55) | 0.74 (0.63 to 0.82) |
| Runs into something told in words only | 112 | 0.70 (0.57 to 0.82) | 0.71 (0.58 to 0.82) | 0.34 (0.15 to 0.53) | 0.72 (0.58 to 0.82) |
| Runs into something told by photo only (few) | 3 | -1.00 | -1.00 | -1.00 | -1.00 |
| Runs into something told in words and by photo (few) | 19 | 0.63 (0.17 to 0.88) | 0.69 (0.25 to 0.92) | 0.63 (0.21 to 0.84) | 0.74 (0.34 to 0.94) |
| Runs into something never told | 182 | 0.71 (0.61 to 0.78) | 0.72 (0.62 to 0.79) | 0.68 (0.57 to 0.76) | 0.72 (0.62 to 0.79) |
| Runs into nothing | 6,686 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.84) |
| False lead: told, but said to be over, or no problem here | 580 | 0.84 (0.80 to 0.87) | 0.84 (0.81 to 0.87) | 0.73 (0.68 to 0.77) | 0.84 (0.81 to 0.87) |
| Last contact by email | 2,487 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 1,736 | 0.81 (0.79 to 0.83) | 0.83 (0.81 to 0.85) | 0.74 (0.72 to 0.77) | 0.83 (0.80 to 0.85) |
| Last contact by phone | 2,779 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,180 | 0.78 (0.76 to 0.81) | 0.80 (0.77 to 0.82) | 0.75 (0.72 to 0.78) | 0.80 (0.77 to 0.82) |
| 2 or 3 conversations | 1,917 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 1,997 | 0.82 (0.80 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.82 to 0.85) |
| 8 or more conversations | 1,908 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.78 (0.75 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,386 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.74 (0.72 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return (few) | 36 | 0.64 (0.34 to 0.82) | 0.73 (0.46 to 0.89) | 0.59 (0.26 to 0.78) | 0.74 (0.48 to 0.89) |
| Never denied a return | 5,616 | 0.82 (0.81 to 0.83) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,474 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 11 | 0.59 | 0.66 | 0.84 | 0.70 |
| No approved return left unsent | 5,528 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 892 | 0.76 (0.72 to 0.79) | 0.76 (0.73 to 0.79) | 0.71 (0.67 to 0.74) | 0.76 (0.73 to 0.79) |
| Customer for a year or more | 6,110 | 0.83 (0.83 to 0.84) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 421 | 0.70 (0.64 to 0.76) | 0.74 (0.68 to 0.79) | 0.62 (0.55 to 0.68) | 0.74 (0.68 to 0.78) |
| On sale for 3 months or more | 6,581 | 0.84 (0.82 to 0.84) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 4,300 | 0.82 (0.80 to 0.83) | 0.83 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 2,702 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 555 | 75.9% (72.1% to 79.4%) | 453 | 87.9% (84.5% to 90.7%) | 81.0% (77.1% to 84.4%) |
| told by photo only | 135 | 41.5% (32.6% to 49.9%) | 132 | 78.8% (71.0% to 85.6%) | 46.2% (37.1% to 54.7%) |
| told in words and by photo | 45 | 77.8% (63.5% to 89.1%) | 27 | 92.6% (76.6% to 100.0%) | 81.5% (63.3% to 96.3%) |
| never told | 177 | 2.8% (0.6% to 6.4%) | 0 | - | - |
| told less than 3 months ago | 55 | 67.3% (53.9% to 79.6%) | 28 | 96.4% (82.3% to 100.0%) | 85.7% (68.5% to 96.4%) |
| told 3 to 12 months ago | 169 | 73.4% (66.0% to 79.8%) | 142 | 89.4% (83.3% to 94.4%) | 72.5% (64.7% to 79.6%) |
| told 1 to 2 years ago | 161 | 69.6% (62.1% to 77.0%) | 139 | 84.9% (78.0% to 90.6%) | 77.7% (70.1% to 84.2%) |
| told more than 2 years ago | 350 | 68.3% (63.2% to 73.4%) | 303 | 84.2% (79.6% to 88.1%) | 71.0% (65.6% to 75.9%) |
| told by email | 301 | 67.1% (61.5% to 72.5%) | 262 | 85.5% (80.7% to 89.7%) | 69.1% (63.2% to 74.4%) |
| told by chat | 203 | 64.0% (56.9% to 70.6%) | 159 | 84.3% (77.8% to 89.3%) | 69.8% (62.3% to 76.7%) |
| told by phone | 231 | 77.9% (72.1% to 83.3%) | 191 | 88.5% (83.2% to 92.7%) | 82.7% (76.7% to 88.0%) |
| told no fact while being denied a return | 696 | 69.5% (66.0% to 72.9%) | 578 | 86.7% (83.7% to 89.3%) | 73.4% (69.6% to 76.8%) |
| told a fact while being denied a return | 39 | 71.8% (56.2% to 84.6%) | 34 | 76.5% (60.0% to 88.2%) | 76.5% (60.0% to 91.2%) |
| told no fact about a return approved but never sent | 726 | 69.7% (66.0% to 73.3%) | 607 | 86.3% (83.4% to 89.0%) | 73.5% (69.8% to 76.8%) |
| told a fact about a return approved but never sent (few) | 9 | 66.7% | 5 | 60.0% | 80.0% |
| 1 conversation | 117 | 70.9% (62.2% to 78.6%) | 104 | 87.5% (79.8% to 93.3%) | 77.9% (69.0% to 85.6%) |
| 2 or 3 conversations | 235 | 75.3% (69.4% to 80.8%) | 216 | 85.2% (79.8% to 89.8%) | 71.8% (65.4% to 77.8%) |
| 4 to 7 conversations | 226 | 67.7% (61.2% to 73.5%) | 185 | 87.6% (82.0% to 91.9%) | 79.5% (73.1% to 85.4%) |
| 8 or more conversations | 157 | 63.1% (54.7% to 70.8%) | 107 | 84.1% (75.7% to 90.6%) | 62.6% (53.2% to 72.0%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 59 | 8.5% (1.7% to 18.4%) | 35 | 68.6% (52.0% to 82.9%) | 85.7% (70.6% to 97.1%) | 122 | 1.6% (0.0% to 8.7%) |
| petite | 55 | 58.2% (44.4% to 71.4%) | 41 | 85.4% (71.6% to 95.1%) | 68.3% (53.0% to 82.9%) | 65 | 12.3% (4.7% to 22.6%) |
| tall | 51 | 60.8% (46.7% to 73.3%) | 35 | 82.9% (67.3% to 94.3%) | 71.4% (54.9% to 85.7%) | 41 | 0.0% (0.0% to 9.0%) |
| iphone_home | 40 | 75.0% (59.8% to 87.5%) | 36 | 88.9% (74.7% to 97.2%) | 94.4% (81.9% to 100.0%) | 55 | 0.0% (0.0% to 6.5%) |
| hates_assembly | 34 | 52.9% (35.3% to 68.5%) | 33 | 72.7% (54.5% to 87.9%) | 63.6% (46.6% to 78.8%) | 12 | 0.0% (0.0% to 24.2%) |
| hates_synthetics | 33 | 69.7% (52.4% to 85.3%) | 27 | 92.6% (76.6% to 100.0%) | 85.2% (67.5% to 96.3%) | 83 | 4.8% (1.1% to 11.9%) |
| no_apps (few) | 29 | 93.1% (78.0% to 100.0%) | 29 | 100.0% (88.3% to 100.0%) | 96.5% (82.8% to 100.0%) | 16 | 6.2% (0.0% to 28.3%) |
| wide_feet (few) | 29 | 100.0% (88.3% to 100.0%) | 23 | 91.3% (73.2% to 100.0%) | 65.2% (44.9% to 82.6%) | 35 | 5.7% (0.0% to 18.7%) |
| android_home (few) | 28 | 92.9% (77.3% to 100.0%) | 26 | 96.2% (81.1% to 100.0%) | 100.0% (87.1% to 100.0%) | 42 | 0.0% (0.0% to 8.4%) |
| wool_itch (few) | 28 | 92.9% (77.3% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 61.9% (40.9% to 81.0%) | 65 | 1.5% (0.0% to 8.2%) |
| tiny_counter (few) | 24 | 62.5% (41.7% to 79.2%) | 23 | 73.9% (53.5% to 91.3%) | 69.6% (49.1% to 87.0%) | 26 | 0.0% (0.0% to 12.9%) |
| low_sugar (few) | 21 | 85.7% (65.4% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 62.5% (37.5% to 87.5%) | 15 | 0.0% (0.0% to 21.5%) |
| sleeps_hot (few) | 21 | 95.2% (77.3% to 100.0%) | 20 | 95.0% (76.4% to 100.0%) | 75.0% (53.1% to 90.1%) | 13 | 7.7% (0.0% to 33.3%) |
| helps_parent (few) | 19 | 10.5% (0.0% to 31.4%) | 17 | 58.8% (35.3% to 82.3%) | 47.1% (23.5% to 70.6%) | 34 | 0.0% (0.0% to 11.0%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 20 | 0.0% (0.0% to 16.1%) |
| vegan (few) | 19 | 100.0% (83.2% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 100.0% (75.8% to 100.0%) | 34 | 8.8% (0.0% to 23.0%) |
| partner_vetoes (few) | 18 | 44.4% (22.2% to 70.6%) | 11 | 90.9% (62.3% to 100.0%) | 63.6% (35.4% to 90.9%) | 46 | 0.0% (0.0% to 8.8%) |
| between_sizes (few) | 17 | 70.6% (46.9% to 88.2%) | 15 | 80.0% (54.8% to 100.0%) | 66.7% (40.0% to 86.7%) | 63 | 14.3% (6.0% to 25.8%) |
| small_hands (few) | 17 | 82.3% (59.0% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 64.7% (41.2% to 88.2%) | 9 | 0.0% |
| fragrance_sensitive (few) | 15 | 100.0% (79.6% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 58.3% (31.9% to 83.3%) | 17 | 0.0% (0.0% to 19.4%) |
| induction_hob (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 61.5% (30.8% to 84.6%) | 21 | 0.0% (0.0% to 16.1%) |
| nickel_allergy (few) | 14 | 92.9% (68.5% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 41.7% (16.7% to 68.0%) | 10 | 0.0% (0.0% to 27.8%) |
| no_outdoor_space (few) | 14 | 100.0% (78.5% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 14 | 0.0% (0.0% to 21.5%) |
| back_injury (few) | 11 | 90.9% (62.3% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 15 | 13.3% (0.0% to 37.9%) |
| no_plastic_food (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 10 | 0.0% (0.0% to 27.8%) |
| one_event (few) | 11 | 18.2% (0.0% to 47.7%) | 11 | 81.8% (52.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 22 | 0.0% (0.0% to 16.8%) |
| gluten_free (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 88.9% | 10 | 0.0% (0.0% to 27.8%) |
| old_wiring (few) | 10 | 40.0% (10.0% to 70.0%) | 10 | 80.0% (49.0% to 100.0%) | 70.0% (39.7% to 100.0%) | 10 | 0.0% (0.0% to 27.8%) |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 13 | 0.0% (0.0% to 24.2%) |
| picky_cat (few) | 9 | 55.6% | 8 | 75.0% | 75.0% | 13 | 15.4% (0.0% to 43.4%) |
| heavy_chewer (few) | 8 | 75.0% | 8 | 100.0% | 62.5% | 12 | 8.3% (0.0% to 35.4%) |
| weak_wifi (few) | 8 | 87.5% | 8 | 75.0% | 75.0% | 4 | 0.0% |
| narrow_feet (few) | 7 | 71.4% | 7 | 85.7% | 42.9% | 20 | 0.0% (0.0% to 16.8%) |
| small_apartment (few) | 7 | 71.4% | 6 | 100.0% | 100.0% | 15 | 6.7% (0.0% to 29.8%) |
| low_vision (few) | 6 | 66.7% | 5 | 60.0% | 60.0% | 13 | 0.0% (0.0% to 24.2%) |
| mouthing_toddler (few) | 6 | 33.3% | 6 | 66.7% | 83.3% | 14 | 0.0% (0.0% to 22.8%) |
| noise_sensitive (few) | 5 | 60.0% | 5 | 80.0% | 60.0% | 14 | 0.0% (0.0% to 21.5%) |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 7 | 42.9% |
| big_head (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 4 | 0.0% |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| old_tv (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 8 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 8 | 12.5% |
| wrist_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 6,647 | 123 | 0.949 (0.930 to 0.965) | 57.7% (48.0% to 66.9%) | 1.1% (0.8% to 1.4%) |
| twins | 1,224 | 612 | 0.926 (0.911 to 0.940) | 72.1% (68.3% to 75.5%) | 2.9% (1.6% to 4.6%) |

### What the photos add

Everyday orders with a photo in view, 2,702: ranking score 0.767 (0.748 to 0.785) with photos, 0.776 (0.758 to 0.793) without, difference -0.009 (-0.015 to -0.003).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 453 | 87.9% (84.5% to 90.7%) | 87.9% (84.5% to 90.7%) | +0.0 (-1.1 to +1.1) |
| told by photo only | 132 | 78.8% (71.0% to 85.6%) | 59.1% (50.6% to 67.4%) | +19.7 (+12.1 to +27.3) |
| told in words and by photo (few) | 27 | 92.6% (76.6% to 100.0%) | 92.6% (76.6% to 100.0%) | +0.0 (-14.3 to +14.3) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 163 | 128 | -0.02 (-0.14 to +0.11) | +0.01 (-0.09 to +0.12) | -0.03 (-0.13 to +0.08) |
| twins, over or somebody else's, against all others | 163 | 449 | -0.11 (-0.21 to -0.01) | -0.05 (-0.13 to +0.03) | -0.08 (-0.17 to -0.01) |
| twins, over | 80 | 128 | -0.09 (-0.23 to +0.06) | +0.04 (-0.07 to +0.16) | -0.03 (-0.14 to +0.08) |
| twins, somebody else's | 83 | 128 | +0.04 (-0.11 to +0.19) | -0.01 (-0.14 to +0.12) | -0.02 (-0.15 to +0.10) |
| twins, no problem with this product | 321 | 128 | +0.12 (+0.01 to +0.23) | +0.09 (-0.00 to +0.19) | +0.08 (-0.01 to +0.18) |
| everyday, any | 543 | 5804 | +0.09 (+0.03 to +0.16) | +0.05 (-0.00 to +0.10) | +0.05 (-0.00 to +0.10) |
| everyday, over | 19 | 5804 | +0.06 (-0.24 to +0.31) | +0.26 (+0.02 to +0.49) | +0.20 (-0.01 to +0.39) |
| everyday, no problem with this product | 527 | 5804 | +0.10 (+0.03 to +0.17) | +0.04 (-0.01 to +0.10) | +0.05 (-0.01 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 8,228 | 0 | 0 | 57,336,867 | 5,266 | 41,510 | 0.63 |
| test | tables | 8,229 | 0 | 0 | 34,316,408 | 3,282 | 24,889 | 0.48 |
| test | no_photos | 3,196 | 0 | 0 | 29,129,044 | 7,818 | 39,870 | 0.58 |
| past | messy | 4,228 | 0 | 0 | 17,866,469 | 3,182 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KV7GP9QKGQF | Glass Simmer Pot with Lid, 3 qt | 9% | 10% | 47% | 14% | 51% | no |
| Twins: told by photo only | KC6MJ8KWT9E | Balloon Garland Kit, 110 Pieces | 21% | 24% | 31% | 23% | 59% | no |
| Twins: told something that is no problem with this product | KZMWHS67HMC | Women's Tall Bootcut Jeans | 26% | 23% | 20% | 22% | 10% | no |
| Twins: told only old news or somebody else's problem | KKGJVG2V6Q5 | Countertop Convection Oven, 10 Functions | 15% | 12% | 15% | 13% | 12% | no |
| Twins: told nothing on the subject | KN9SJPDGXPC | Metal Platform Bed Frame, Full | 9% | 10% | 16% | 10% | 6% | no |
| Everyday: runs into something told in words | KAA92NHT99Y | Women's Pima Cotton Boatneck Top | 24% | 30% | 36% | 29% | 32% | yes |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 28% | 31% | yes |
| Everyday: runs into something never told | K9QRFSH2DDE | Women's Snap-Front House Dress | 29% | 23% | 27% | 22% | 47% | yes |
| Everyday: a false lead | K48NPRZA6GQ | Enameled Steel Saucepan, 2.5 qt | 13% | 9% | 14% | 10% | 13% | no |
| Everyday: runs into nothing and came back | K6JGVYNKRGE | Removable Peel-and-Stick Wallpaper, 33 sq ft | 11% | 12% | 20% | 12% | 16% | yes |
| Everyday: runs into nothing and was kept | KAPCBK7A5YF | Broom and Dustpan Set | 9% | 7% | 11% | 8% | 3% | no |
| All test orders: the customer told a fact while being denied a return | K2DC4HMRVAP | Women's Lightweight Puffer Vest | 16% | 24% | 26% | 26% | 30% | no |
