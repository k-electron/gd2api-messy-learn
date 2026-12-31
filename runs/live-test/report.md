# Report: live-test

> **PROVISIONAL: 10,831 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 5,532 of 9,410 past orders.**

Made 2026-12-31 20:41 UTC from 10,831 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.083 (-0.090 to -0.076), n = 9,239 of 3,711 customers<br>What M1 can show is limited: 174 of these orders (1.9% (1.6% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.083 (-0.090 to -0.076), n = 9,239 of 3,711 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 9,239 of 3,711 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.002). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.028 to -0.019), n = 9,239 of 3,711 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.8% (83.9% to 89.3%), n = 627<br>Google minus GBM, hard twins: right twins +7.8 (+4.2 to +11.4) points, n = 627<br>Hard pairs whose other customer told of something harmless here, 408: Google 84.8% (81.0% to 88.2%), GBM 77.9% (73.7% to 81.9%).<br>Hard pairs whose other customer told of something over, and said so, 112: Google 91.1% (84.3% to 95.6%), GBM 81.2% (73.0% to 88.4%).<br>Of these, an agent answered that it does not stand in the way, 58: Google 89.7% (79.2% to 96.5%), GBM 74.1% (61.6% to 86.2%).<br>Of these, an agent did not answer that it does not stand in the way, 54: Google 92.6% (82.5% to 98.2%), GBM 88.9% (77.8% to 96.3%).<br>Hard pairs whose other customer told of somebody else's problem, 107: Google 89.7% (82.5% to 95.3%), GBM 80.4% (71.9% to 87.8%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (3.0 to 3.6) points, n = 9,239 of 3,711 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+3.0 to +3.6) points, n = 9,239 of 3,711 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.7% (70.1% to 86.1%), n = 108<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 63.0% (53.6% to 72.2%), n = 108<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +15.7 (+8.3 to +23.2) points, n = 108<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 108 pairs: 78.7% (70.1% to 86.1%) with photos, 63.0% (53.6% to 72.2%) without. The photos move Google from the wrong customer to the right one in 18 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 73 pairs remain without the 35 in which a customer's words describe another view than the picture: 76.7% (65.8% to 86.3%) with photos, 58.9% (47.4% to 69.9%) without. The photos move Google from the wrong customer to the right one in 14 pairs and from the right one to the wrong one in 1.<br>All 118 hard pairs told by photo only: 79.7% (71.5% to 86.4%) with photos, 64.4% (55.1% to 72.9%) without. The photos move Google from the wrong customer to the right one in 19 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.2% (45.3% to 62.9%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.014 (-0.113 to 0.090), n = 169 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.002), n = 9,239 of 3,711 customers<br>The gain is too small to matter. |

## Everyday orders: 9,239, of 3,711 customers

Orders of one customer are alike, so they tell as much as 5,667 independent orders would about the true odds, and as 8,275 about what came back.

14.0% (13.3% to 14.8%) came back. Saying that of every order would give a log loss of 0.405 (0.392 to 0.419).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.829 (0.821 to 0.838) | 0.743 (0.728 to 0.757) | 0.358 (0.345 to 0.370) | 0.3 (0.2 to 0.6) | +0.3 (+0.0 to +0.6) |
| GBM | 0.840 (0.832 to 0.848) | 0.747 (0.733 to 0.762) | 0.355 (0.343 to 0.368) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google | 0.757 (0.746 to 0.767) | 0.722 (0.708 to 0.738) | 0.375 (0.363 to 0.388) | 3.3 (3.0 to 3.6) | +3.3 (+3.0 to +3.6) |
| GBM + Google | 0.839 (0.831 to 0.847) | 0.747 (0.733 to 0.762) | 0.356 (0.343 to 0.369) | 0.6 (0.4 to 0.8) | +0.1 (-0.2 to +0.4) |
| GBM, same formula without Google | 0.840 (0.832 to 0.848) | 0.747 (0.733 to 0.762) | 0.356 (0.343 to 0.368) | 0.5 (0.3 to 0.7) | +0.1 (-0.2 to +0.4) |
| GBM, tables only | 0.840 (0.832 to 0.848) | 0.745 (0.731 to 0.761) | 0.357 (0.344 to 0.369) | 0.4 (0.3 to 0.7) | +0.3 (+0.0 to +0.5) |
| GBM told the facts by hand | 0.841 (0.833 to 0.849) | 0.750 (0.736 to 0.765) | 0.354 (0.341 to 0.367) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google, tables only | 0.780 (0.770 to 0.790) | 0.725 (0.710 to 0.741) | 0.367 (0.354 to 0.380) | 1.1 (0.9 to 1.4) | +1.1 (+0.8 to +1.4) |
| Average of GBM and Google | 0.814 (0.805 to 0.823) | 0.739 (0.725 to 0.755) | 0.360 (0.349 to 0.373) | 1.7 (1.4 to 2.0) | +1.7 (+1.4 to +2.0) |
| The product's past return rate | 0.767 (0.756 to 0.778) | 0.718 (0.704 to 0.733) | 0.368 (0.355 to 0.381) | 0.2 (0.2 to 0.6) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.806 (0.793 to 0.819) | 0.317 (0.305 to 0.331) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.013 to -0.008) | -0.005 (-0.008 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.072 (+0.065 to +0.080) | +0.020 (+0.013 to +0.027) | -0.018 (-0.022 to -0.013) |
| Regression minus GBM + Google | -0.009 (-0.012 to -0.007) | -0.004 (-0.008 to -0.001) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.083 (+0.076 to +0.090) | +0.025 (+0.018 to +0.032) | -0.020 (-0.024 to -0.015) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.082 (-0.088 to -0.076) | -0.025 (-0.031 to -0.019) | +0.019 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.2% to 16.6%) | 28.3% (27.4% to 29.2%) | 46.6% (45.6% to 47.7%) |
| GBM | 16.5% (15.8% to 17.3%) | 28.9% (28.0% to 29.8%) | 47.6% (46.6% to 48.7%) |
| Google | 14.5% (13.7% to 15.2%) | 26.4% (25.4% to 27.4%) | 44.1% (43.0% to 45.2%) |
| GBM + Google | 16.8% (16.0% to 17.5%) | 28.9% (28.0% to 29.8%) | 47.6% (46.6% to 48.6%) |
| GBM, same formula without Google | 16.5% (15.8% to 17.3%) | 28.9% (28.0% to 29.8%) | 47.6% (46.6% to 48.7%) |
| GBM, tables only | 16.3% (15.6% to 17.0%) | 28.4% (27.6% to 29.5%) | 47.1% (46.2% to 48.2%) |
| GBM told the facts by hand | 16.8% (16.2% to 17.6%) | 29.0% (28.2% to 30.0%) | 47.8% (46.9% to 48.9%) |
| Google, tables only | 15.1% (14.4% to 15.8%) | 26.7% (25.8% to 27.6%) | 44.7% (43.7% to 45.8%) |
| Average of GBM and Google | 16.1% (15.3% to 16.8%) | 27.8% (26.9% to 28.8%) | 46.4% (45.4% to 47.4%) |
| The product's past return rate | 13.0% (12.3% to 13.8%) | 24.5% (23.5% to 25.5%) | 43.1% (42.1% to 44.2%) |
| True odds (the ceiling) | 25.1% (24.6% to 25.6%) | 39.2% (38.5% to 39.9%) | 56.7% (56.0% to 57.5%) |

## Twin orders: 1,592, of 1,592 customers

25.9% (23.9% to 28.0%) came back. Saying that of every order would give a log loss of 0.573 (0.551 to 0.594).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.539 (0.508 to 0.569) | 0.642 (0.614 to 0.669) | 0.583 (0.547 to 0.618) | 8.5 (8.0 to 9.1) | -8.5 (-9.0 to -7.9) |
| GBM | 0.670 (0.645 to 0.694) | 0.681 (0.652 to 0.708) | 0.551 (0.520 to 0.584) | 6.8 (6.3 to 7.3) | -6.8 (-7.3 to -6.3) |
| Google | 0.662 (0.637 to 0.687) | 0.672 (0.642 to 0.701) | 0.601 (0.571 to 0.630) | 8.5 (7.8 to 9.7) | +8.5 (+7.5 to +9.6) |
| GBM + Google | 0.715 (0.691 to 0.735) | 0.695 (0.666 to 0.722) | 0.538 (0.508 to 0.569) | 5.7 (5.1 to 6.2) | -5.7 (-6.2 to -5.1) |
| GBM, same formula without Google | 0.670 (0.645 to 0.694) | 0.681 (0.652 to 0.708) | 0.552 (0.520 to 0.584) | 6.9 (6.4 to 7.4) | -6.9 (-7.4 to -6.4) |
| GBM, tables only | 0.546 (0.515 to 0.575) | 0.638 (0.609 to 0.667) | 0.586 (0.551 to 0.622) | 8.8 (8.3 to 9.4) | -8.8 (-9.3 to -8.3) |
| GBM told the facts by hand | 0.793 (0.775 to 0.810) | 0.725 (0.697 to 0.753) | 0.512 (0.486 to 0.539) | 1.6 (1.1 to 2.1) | -1.6 (-2.1 to -1.0) |
| Google, tables only | 0.534 (0.500 to 0.565) | 0.636 (0.608 to 0.664) | 0.583 (0.549 to 0.616) | 7.3 (6.7 to 7.9) | -6.7 (-7.3 to -6.1) |
| Average of GBM and Google | 0.711 (0.687 to 0.733) | 0.690 (0.661 to 0.717) | 0.530 (0.504 to 0.555) | 2.7 (2.2 to 3.4) | +0.9 (+0.2 to +1.6) |
| The product's past return rate | 0.488 (0.456 to 0.520) | 0.620 (0.592 to 0.648) | 0.592 (0.557 to 0.627) | 8.9 (8.4 to 9.5) | -8.9 (-9.5 to -8.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.784 (0.758 to 0.810) | 0.470 (0.443 to 0.497) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.131 (-0.147 to -0.116) | -0.039 (-0.053 to -0.025) | +0.032 (+0.024 to +0.039) |
| Regression minus Google | -0.123 (-0.156 to -0.092) | -0.030 (-0.061 to -0.000) | -0.018 (-0.052 to +0.016) |
| Regression minus GBM + Google | -0.175 (-0.194 to -0.158) | -0.053 (-0.069 to -0.037) | +0.044 (+0.035 to +0.054) |
| GBM minus Google | +0.008 (-0.021 to +0.036) | +0.009 (-0.018 to +0.035) | -0.050 (-0.080 to -0.019) |
| GBM minus GBM + Google | -0.044 (-0.051 to -0.038) | -0.014 (-0.020 to -0.008) | +0.013 (+0.009 to +0.017) |
| Google minus GBM + Google | -0.052 (-0.077 to -0.028) | -0.023 (-0.044 to -0.001) | +0.062 (+0.035 to +0.090) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.9% (7.9% to 9.8%) | 17.5% (16.3% to 18.6%) | 31.2% (29.8% to 32.8%) |
| GBM | 10.1% (9.3% to 10.9%) | 19.8% (18.6% to 21.1%) | 36.1% (34.5% to 37.4%) |
| Google | 8.4% (7.5% to 9.1%) | 17.4% (16.2% to 18.5%) | 31.9% (30.5% to 33.5%) |
| GBM + Google | 11.0% (10.2% to 11.8%) | 20.4% (19.3% to 21.5%) | 36.9% (35.4% to 38.2%) |
| GBM, same formula without Google | 10.1% (9.3% to 10.9%) | 19.8% (18.6% to 21.1%) | 36.1% (34.5% to 37.4%) |
| GBM, tables only | 8.6% (7.8% to 9.6%) | 17.4% (16.1% to 18.6%) | 31.9% (30.4% to 33.4%) |
| GBM told the facts by hand | 11.8% (11.0% to 12.4%) | 22.8% (21.9% to 23.7%) | 39.7% (38.3% to 40.9%) |
| Google, tables only | 8.5% (7.6% to 9.5%) | 17.3% (16.0% to 18.5%) | 32.5% (30.8% to 33.8%) |
| Average of GBM and Google | 11.2% (10.5% to 12.1%) | 19.6% (18.6% to 20.9%) | 34.5% (33.0% to 35.8%) |
| The product's past return rate | 8.6% (8.0% to 9.2%) | 16.5% (15.7% to 17.3%) | 30.1% (28.8% to 31.3%) |
| True odds (the ceiling) | 14.6% (14.2% to 15.1%) | 26.7% (25.9% to 27.4%) | 46.3% (45.3% to 47.2%) |

## Twins: 796 pairs, 627 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 627 | All pairs, 796 | The other customer told something that is no problem with this product, 408 | The other customer told only of something that is over, and said so, 112 | The other customer told only of somebody else's problem, 107 | The other customer told nothing on the subject, 169 |
|---|---|---|---|---|---|---|
| Regression | 54.5% (50.6% to 58.4%) | 51.3% (47.6% to 54.7%) | 53.7% (48.8% to 58.6%) | 56.2% (46.4% to 66.1%) | 56.1% (46.6% to 65.4%) | 39.1% (31.9% to 46.8%) |
| GBM | 79.0% (75.6% to 82.1%) | 74.5% (71.4% to 77.5%) | 77.9% (73.5% to 81.9%) | 81.2% (73.0% to 88.4%) | 80.4% (71.9% to 87.8%) | 58.0% (50.4% to 65.2%) |
| Google | 86.8% (83.9% to 89.3%) | 86.3% (83.7% to 88.7%) | 84.8% (81.0% to 88.2%) | 91.1% (84.3% to 96.4%) | 89.7% (82.5% to 95.3%) | 84.6% (78.4% to 89.9%) |
| GBM + Google | 86.6% (83.7% to 89.3%) | 84.0% (81.3% to 86.4%) | 85.3% (81.5% to 88.5%) | 86.6% (79.1% to 92.9%) | 91.6% (84.8% to 96.3%) | 74.6% (67.5% to 81.1%) |
| GBM, same formula without Google | 79.0% (75.6% to 82.1%) | 74.5% (71.4% to 77.5%) | 77.9% (73.5% to 81.9%) | 81.2% (73.0% to 88.4%) | 80.4% (71.9% to 87.8%) | 58.0% (50.4% to 65.2%) |
| GBM, tables only | 54.9% (50.9% to 58.9%) | 50.7% (47.0% to 54.4%) | 52.2% (47.3% to 57.1%) | 60.7% (50.9% to 69.7%) | 58.9% (49.4% to 68.2%) | 35.5% (28.4% to 43.2%) |
| GBM told the facts by hand | 94.1% (92.0% to 95.9%) | 93.7% (91.8% to 95.5%) | 97.3% (95.2% to 98.8%) | 77.7% (69.1% to 84.8%) | 99.1% (94.9% to 100.0%) | 92.3% (87.3% to 96.5%) |
| Google, tables only | 55.5% (51.5% to 59.4%) | 52.3% (48.7% to 55.7%) | 52.0% (47.1% to 56.9%) | 63.4% (54.2% to 71.7%) | 60.8% (51.3% to 70.1%) | 40.2% (32.5% to 47.9%) |
| Average of GBM and Google | 88.5% (85.8% to 90.8%) | 87.3% (84.8% to 89.5%) | 86.8% (83.1% to 90.0%) | 92.0% (85.4% to 96.4%) | 91.6% (84.8% to 96.3%) | 82.8% (76.4% to 88.2%) |
| The product's past return rate | 50.0% (46.1% to 53.9%) | 50.0% (46.5% to 53.5%) | 50.0% (45.2% to 54.8%) | 50.0% (40.9% to 59.1%) | 50.0% (40.7% to 59.3%) | 50.0% (42.5% to 57.5%) |
| True odds (the ceiling) | 97.6% (96.1% to 98.7%) | 97.7% (96.5% to 98.7%) | 98.0% (96.2% to 99.3%) | 99.1% (95.1% to 100.0%) | 94.4% (88.3% to 98.1%) | 98.2% (94.9% to 100.0%) |
| Google, no photos | 83.7% (80.6% to 86.4%) | 82.5% (79.7% to 85.0%) | 81.1% (77.0% to 84.6%) | 89.3% (82.2% to 94.6%) | 87.8% (80.3% to 93.5%) | 78.1% (71.3% to 84.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.2% to 54.0%) | 50.1% (46.7% to 53.6%) |
| More returns refused | 49.9% (46.0% to 53.8%) | 50.0% (46.5% to 53.5%) |
| More text by the customer | 51.4% (47.4% to 55.4%) | 50.6% (47.1% to 54.2%) |
| More conversations | 50.2% (46.3% to 54.1%) | 49.9% (46.4% to 53.3%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 174 | 0.71 (0.60 to 0.78) | 0.73 (0.62 to 0.81) | 0.36 (0.20 to 0.48) | 0.74 (0.64 to 0.81) |
| Runs into something told in words only | 145 | 0.69 (0.56 to 0.79) | 0.71 (0.58 to 0.81) | 0.30 (0.12 to 0.47) | 0.71 (0.59 to 0.81) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 25 | 0.71 (0.40 to 0.88) | 0.76 (0.49 to 0.92) | 0.65 (0.34 to 0.82) | 0.82 (0.59 to 0.94) |
| Runs into something never told | 244 | 0.74 (0.67 to 0.80) | 0.75 (0.67 to 0.81) | 0.71 (0.63 to 0.78) | 0.75 (0.68 to 0.81) |
| Runs into nothing | 8,821 | 0.83 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 767 | 0.85 (0.82 to 0.87) | 0.85 (0.82 to 0.87) | 0.73 (0.68 to 0.76) | 0.84 (0.81 to 0.87) |
| Last contact by email | 3,273 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| Last contact by chat | 2,294 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.74 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by phone | 3,672 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,562 | 0.78 (0.76 to 0.80) | 0.80 (0.77 to 0.82) | 0.74 (0.72 to 0.77) | 0.80 (0.77 to 0.82) |
| 2 or 3 conversations | 2,502 | 0.82 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.73 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 2,639 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.73 to 0.77) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,536 | 0.87 (0.85 to 0.88) | 0.88 (0.86 to 0.89) | 0.78 (0.76 to 0.80) | 0.88 (0.86 to 0.89) |
| Was denied a return before | 1,871 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.85 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 43 | 0.66 (0.39 to 0.81) | 0.74 (0.49 to 0.86) | 0.59 (0.32 to 0.76) | 0.74 (0.49 to 0.86) |
| Never denied a return | 7,368 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 1,917 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.87) | 0.78 (0.75 to 0.80) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 15 | 0.65 (0.13 to 0.93) | 0.74 (0.29 to 0.96) | 0.82 (0.51 to 0.99) | 0.76 (0.37 to 0.97) |
| No approved return left unsent | 7,322 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 1,158 | 0.76 (0.74 to 0.79) | 0.77 (0.74 to 0.80) | 0.71 (0.68 to 0.74) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 8,081 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 548 | 0.70 (0.64 to 0.74) | 0.73 (0.68 to 0.78) | 0.61 (0.55 to 0.66) | 0.73 (0.68 to 0.77) |
| On sale for 3 months or more | 8,691 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 5,671 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 3,568 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 731 | 75.4% (72.0% to 78.5%) | 598 | 88.3% (85.5% to 90.8%) | 81.8% (78.5% to 84.8%) |
| told by photo only | 170 | 42.9% (35.7% to 50.6%) | 166 | 77.7% (70.8% to 83.7%) | 47.6% (40.1% to 55.2%) |
| told in words and by photo | 56 | 76.8% (64.2% to 87.5%) | 32 | 93.8% (79.8% to 100.0%) | 78.1% (61.3% to 90.6%) |
| never told | 238 | 2.1% (0.4% to 4.8%) | 0 | - | - |
| told less than 3 months ago | 65 | 69.2% (57.0% to 80.3%) | 33 | 97.0% (84.7% to 100.0%) | 84.9% (69.1% to 97.0%) |
| told 3 to 12 months ago | 222 | 72.5% (66.0% to 78.5%) | 184 | 90.2% (85.1% to 94.0%) | 73.4% (66.5% to 79.3%) |
| told 1 to 2 years ago | 211 | 69.7% (63.1% to 75.5%) | 181 | 85.1% (79.2% to 90.1%) | 80.1% (73.7% to 85.6%) |
| told more than 2 years ago | 459 | 68.4% (64.0% to 72.5%) | 398 | 84.2% (80.3% to 87.7%) | 71.6% (67.0% to 75.9%) |
| told by email | 380 | 67.1% (62.1% to 72.0%) | 328 | 84.5% (80.1% to 88.7%) | 70.4% (65.2% to 75.3%) |
| told by chat | 263 | 64.6% (58.5% to 70.3%) | 208 | 85.6% (80.2% to 89.9%) | 71.2% (64.7% to 77.4%) |
| told by phone | 314 | 77.1% (72.0% to 81.6%) | 260 | 89.2% (84.9% to 93.1%) | 82.3% (77.2% to 87.3%) |
| told no fact while being denied a return | 905 | 69.5% (66.3% to 72.5%) | 751 | 86.6% (83.9% to 88.9%) | 74.2% (70.9% to 77.2%) |
| told a fact while being denied a return | 52 | 73.1% (59.6% to 84.6%) | 45 | 82.2% (68.7% to 91.1%) | 80.0% (66.2% to 91.1%) |
| told no fact about a return approved but never sent | 943 | 69.8% (66.7% to 72.9%) | 786 | 86.6% (84.1% to 88.9%) | 74.3% (71.1% to 77.2%) |
| told a fact about a return approved but never sent (few) | 14 | 64.3% (37.9% to 86.7%) | 10 | 60.0% (30.0% to 90.0%) | 90.0% (59.6% to 100.0%) |
| 1 conversation | 156 | 71.8% (64.1% to 78.7%) | 138 | 87.0% (80.3% to 92.8%) | 79.0% (71.5% to 85.5%) |
| 2 or 3 conversations | 307 | 74.6% (69.4% to 79.4%) | 281 | 85.8% (81.2% to 89.7%) | 71.9% (66.4% to 77.2%) |
| 4 to 7 conversations | 292 | 67.5% (61.5% to 72.9%) | 240 | 87.5% (82.7% to 91.2%) | 79.6% (74.0% to 84.6%) |
| 8 or more conversations | 202 | 63.9% (56.6% to 70.6%) | 137 | 84.7% (77.7% to 90.5%) | 66.4% (58.2% to 74.5%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 75 | 9.3% (2.7% to 18.1%) | 42 | 69.0% (54.0% to 81.0%) | 88.1% (75.0% to 97.6%) | 158 | 1.3% (0.0% to 6.8%) |
| petite | 67 | 59.7% (47.0% to 71.2%) | 48 | 87.5% (75.3% to 95.8%) | 66.7% (52.1% to 79.2%) | 82 | 9.8% (3.7% to 18.1%) |
| tall | 61 | 63.9% (50.8% to 75.1%) | 39 | 82.0% (67.3% to 94.9%) | 74.4% (58.9% to 87.2%) | 51 | 2.0% (0.0% to 10.3%) |
| iphone_home | 51 | 78.4% (65.4% to 88.2%) | 46 | 89.1% (77.0% to 97.8%) | 95.7% (85.5% to 100.0%) | 76 | 1.3% (0.0% to 7.1%) |
| hates_assembly | 46 | 54.4% (39.1% to 69.6%) | 45 | 75.6% (61.3% to 86.7%) | 68.9% (54.3% to 82.2%) | 18 | 0.0% (0.0% to 17.6%) |
| hates_synthetics | 41 | 70.7% (55.4% to 85.0%) | 34 | 91.2% (77.0% to 100.0%) | 85.3% (69.9% to 97.1%) | 106 | 4.7% (1.0% to 10.6%) |
| android_home | 39 | 87.2% (73.3% to 97.4%) | 35 | 91.4% (77.6% to 100.0%) | 97.1% (85.5% to 100.0%) | 59 | 0.0% (0.0% to 6.3%) |
| wide_feet | 37 | 100.0% (90.4% to 100.0%) | 28 | 92.9% (77.3% to 100.0%) | 64.3% (45.8% to 82.1%) | 45 | 8.9% (2.0% to 20.9%) |
| wool_itch | 37 | 91.9% (78.7% to 100.0%) | 27 | 96.3% (81.7% to 100.0%) | 55.6% (37.0% to 74.1%) | 79 | 1.3% (0.0% to 6.8%) |
| no_apps | 35 | 94.3% (81.4% to 100.0%) | 35 | 100.0% (90.1% to 100.0%) | 97.1% (85.5% to 100.0%) | 22 | 4.5% (0.0% to 21.8%) |
| tiny_counter (few) | 29 | 62.1% (44.0% to 79.3%) | 27 | 77.8% (59.2% to 92.6%) | 74.1% (55.3% to 88.9%) | 34 | 2.9% (0.0% to 14.9%) |
| vegan (few) | 27 | 92.6% (76.6% to 100.0%) | 18 | 100.0% (82.4% to 100.0%) | 100.0% (82.4% to 100.0%) | 43 | 9.3% (2.3% to 21.6%) |
| partner_vetoes (few) | 26 | 30.8% (14.8% to 52.0%) | 18 | 94.4% (74.2% to 100.0%) | 77.8% (54.8% to 94.4%) | 60 | 0.0% (0.0% to 6.8%) |
| sleeps_hot (few) | 26 | 96.2% (81.1% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 75.0% (54.2% to 91.7%) | 15 | 6.7% (0.0% to 29.8%) |
| between_sizes (few) | 25 | 64.0% (44.0% to 80.0%) | 22 | 77.3% (56.6% to 90.9%) | 72.7% (51.8% to 90.9%) | 78 | 12.8% (5.3% to 22.8%) |
| helps_parent (few) | 24 | 8.3% (0.0% to 25.9%) | 22 | 54.5% (31.8% to 77.3%) | 54.5% (31.8% to 73.1%) | 42 | 0.0% (0.0% to 9.2%) |
| small_hands (few) | 24 | 75.0% (55.1% to 91.7%) | 23 | 87.0% (67.9% to 100.0%) | 65.2% (44.9% to 82.6%) | 12 | 0.0% (0.0% to 24.2%) |
| low_sugar (few) | 23 | 87.0% (67.9% to 100.0%) | 18 | 100.0% (82.4% to 100.0%) | 66.7% (43.8% to 88.9%) | 25 | 0.0% (0.0% to 14.9%) |
| no_drilling (few) | 23 | 100.0% (85.7% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 76.2% (54.9% to 90.5%) | 25 | 0.0% (0.0% to 13.3%) |
| induction_hob (few) | 22 | 100.0% (85.1% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 57.1% (36.5% to 76.2%) | 28 | 0.0% (0.0% to 12.5%) |
| fragrance_sensitive (few) | 20 | 95.0% (76.4% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 62.5% (37.5% to 81.5%) | 22 | 0.0% (0.0% to 16.1%) |
| no_outdoor_space (few) | 17 | 100.0% (81.6% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 84.6% (57.8% to 100.0%) | 20 | 0.0% (0.0% to 16.1%) |
| no_plastic_food (few) | 17 | 100.0% (81.6% to 100.0%) | 16 | 93.8% (71.7% to 100.0%) | 87.5% (64.0% to 100.0%) | 13 | 0.0% (0.0% to 22.8%) |
| back_injury (few) | 16 | 87.5% (64.0% to 100.0%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 21 | 9.5% (0.0% to 28.9%) |
| nickel_allergy (few) | 15 | 93.3% (70.2% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 46.2% (23.1% to 70.9%) | 11 | 0.0% (0.0% to 25.9%) |
| big_dog (few) | 14 | 85.7% (60.1% to 100.0%) | 13 | 76.9% (49.7% to 100.0%) | 61.5% (35.5% to 92.3%) | 16 | 0.0% (0.0% to 20.4%) |
| heavy_chewer (few) | 13 | 76.9% (49.7% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 53.8% (29.1% to 77.1%) | 19 | 5.3% (0.0% to 24.6%) |
| small_apartment (few) | 13 | 76.9% (49.7% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 91.7% (64.6% to 100.0%) | 24 | 4.2% (0.0% to 20.2%) |
| gluten_free (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 81.8% (52.3% to 100.0%) | 17 | 0.0% (0.0% to 18.4%) |
| low_vision (few) | 12 | 75.0% (46.8% to 100.0%) | 11 | 81.8% (52.3% to 100.0%) | 54.5% (27.3% to 81.8%) | 18 | 0.0% (0.0% to 18.4%) |
| old_wiring (few) | 12 | 41.7% (16.7% to 68.0%) | 12 | 83.3% (55.2% to 100.0%) | 66.7% (39.1% to 91.7%) | 13 | 0.0% (0.0% to 22.8%) |
| one_event (few) | 12 | 16.7% (0.0% to 44.8%) | 12 | 75.0% (46.8% to 100.0%) | 41.7% (16.7% to 75.0%) | 24 | 0.0% (0.0% to 15.5%) |
| picky_cat (few) | 12 | 50.0% (25.0% to 75.2%) | 11 | 72.7% (43.4% to 100.0%) | 81.8% (52.3% to 100.0%) | 16 | 12.5% (0.0% to 37.0%) |
| narrow_feet (few) | 10 | 70.0% (39.7% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 50.0% (20.0% to 80.0%) | 23 | 0.0% (0.0% to 14.9%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 5 | 0.0% |
| noise_sensitive (few) | 8 | 75.0% | 7 | 85.7% | 57.1% | 14 | 0.0% (0.0% to 21.5%) |
| mouthing_toddler (few) | 7 | 42.9% | 7 | 71.4% | 85.7% | 17 | 0.0% (0.0% to 21.5%) |
| big_head (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 8 | 37.5% |
| no_caffeine (few) | 3 | 66.7% | 3 | 33.3% | 66.7% | 6 | 0.0% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 10 | 0.0% (0.0% to 27.8%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 10 | 10.0% (0.0% to 40.4%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 6 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 8,768 | 161 | 0.947 (0.928 to 0.962) | 57.8% (49.4% to 65.8%) | 1.0% (0.8% to 1.2%) |
| twins | 1,592 | 796 | 0.931 (0.919 to 0.943) | 72.1% (68.9% to 75.4%) | 2.8% (1.6% to 4.2%) |

### What the photos add

Everyday orders with a photo in view, 3,568: ranking score 0.764 (0.746 to 0.779) with photos, 0.774 (0.757 to 0.788) without, difference -0.010 (-0.015 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 598 | 88.3% (85.5% to 90.8%) | 88.3% (85.5% to 90.8%) | +0.0 (-0.9 to +0.9) |
| told by photo only | 166 | 77.7% (70.8% to 83.8%) | 59.6% (52.0% to 66.9%) | +18.1 (+11.5 to +24.5) |
| told in words and by photo | 32 | 93.8% (79.8% to 100.0%) | 93.8% (79.8% to 100.0%) | +0.0 (-12.4 to +12.4) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 219 | 169 | -0.01 (-0.11 to +0.09) | -0.01 (-0.09 to +0.08) | -0.05 (-0.14 to +0.03) |
| twins, over or somebody else's, against all others | 219 | 577 | -0.09 (-0.18 to +0.00) | -0.07 (-0.15 to -0.00) | -0.11 (-0.18 to -0.04) |
| twins, over | 112 | 169 | -0.03 (-0.14 to +0.12) | +0.03 (-0.06 to +0.13) | -0.05 (-0.14 to +0.05) |
| twins, somebody else's | 107 | 169 | -0.00 (-0.13 to +0.13) | -0.05 (-0.16 to +0.06) | -0.06 (-0.17 to +0.05) |
| twins, no problem with this product | 408 | 169 | +0.10 (+0.01 to +0.20) | +0.09 (+0.01 to +0.17) | +0.08 (-0.00 to +0.17) |
| everyday, any | 709 | 7660 | +0.09 (+0.03 to +0.15) | +0.05 (+0.00 to +0.09) | +0.05 (+0.01 to +0.09) |
| everyday, over | 29 | 7660 | +0.15 (-0.06 to +0.39) | +0.24 (+0.08 to +0.41) | +0.19 (+0.06 to +0.33) |
| everyday, no problem with this product | 684 | 7660 | +0.09 (+0.03 to +0.15) | +0.04 (-0.00 to +0.09) | +0.05 (-0.00 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 10,834 | 0 | 0 | 75,578,942 | 5,300 | 41,510 | 0.63 |
| test | tables | 10,835 | 0 | 0 | 45,238,286 | 3,305 | 25,240 | 0.48 |
| test | no_photos | 4,200 | 0 | 0 | 38,350,508 | 7,870 | 39,870 | 0.58 |
| past | messy | 5,532 | 0 | 0 | 23,386,098 | 3,186 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K92XX2DGYRB | Petite Wrap Dress, 3/4 Sleeve | 38% | 45% | 45% | 42% | 39% | yes |
| Twins: told by photo only | KHVEFHVE8H8 | Women's Faux Leather Biker Jacket | 22% | 19% | 31% | 20% | 54% | no |
| Twins: told something that is no problem with this product | KZSVMXHC2FM | Fair Isle Alpaca Sweater | 12% | 12% | 19% | 13% | 20% | no |
| Twins: told only old news or somebody else's problem | KCYRKDWVQAG | Cast Iron Skillet, 12 in | 10% | 8% | 15% | 9% | 4% | no |
| Twins: told nothing on the subject | KSGHKRY7AMZ | Ergonomic Mesh Office Chair with Headrest | 13% | 12% | 15% | 12% | 9% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 33% | 70% | yes |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 26% | 31% | yes |
| Everyday: runs into something never told | K3Q89SDP355 | Wool Watch Cap | 14% | 14% | 27% | 15% | 62% | no |
| Everyday: a false lead | KSJC5Y5BP28 | Men's Corduroy Overshirt | 33% | 25% | 13% | 22% | 67% | yes |
| Everyday: runs into nothing and came back | KWNBJ38P3DZ | Budget Smart Band, Android App | 12% | 14% | 20% | 14% | 14% | yes |
| Everyday: runs into nothing and was kept | K3E76G8KKWX | Women's Half-Zip Fleece Pullover | 26% | 23% | 11% | 20% | 12% | no |
| All test orders: the customer told a fact while being denied a return | K2DC4HMRVAP | Women's Lightweight Puffer Vest | 16% | 24% | 26% | 24% | 30% | no |
