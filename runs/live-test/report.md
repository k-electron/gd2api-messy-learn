# Report: live-test

> **PROVISIONAL: 10,719 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 5,470 of 9,410 past orders.**

Made 2026-12-31 19:59 UTC from 10,719 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.083 (-0.091 to -0.076), n = 9,141 of 3,699 customers<br>What M1 can show is limited: 173 of these orders (1.9% (1.6% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.083 (-0.091 to -0.076), n = 9,141 of 3,699 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 9,141 of 3,699 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.003). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.019), n = 9,141 of 3,699 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.7% (83.8% to 89.3%), n = 624<br>Google minus GBM, hard twins: right twins +7.8 (+4.3 to +11.5) points, n = 624<br>Hard pairs whose other customer told of something harmless here, 406: Google 84.7% (80.9% to 88.2%), GBM 77.8% (73.5% to 81.8%).<br>Hard pairs whose other customer told of something over, and said so, 112: Google 91.1% (84.3% to 95.6%), GBM 81.2% (73.0% to 88.4%).<br>Of these, an agent answered that it does not stand in the way, 58: Google 89.7% (79.2% to 96.5%), GBM 74.1% (61.6% to 86.2%).<br>Of these, an agent did not answer that it does not stand in the way, 54: Google 92.6% (82.5% to 98.2%), GBM 88.9% (77.8% to 96.3%).<br>Hard pairs whose other customer told of somebody else's problem, 106: Google 89.6% (82.4% to 95.3%), GBM 80.2% (71.6% to 87.7%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (3.0 to 3.6) points, n = 9,141 of 3,699 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+3.0 to +3.6) points, n = 9,141 of 3,699 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.7% (70.1% to 86.1%), n = 108<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 63.0% (53.6% to 72.2%), n = 108<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +15.7 (+8.3 to +23.2) points, n = 108<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 108 pairs: 78.7% (70.1% to 86.1%) with photos, 63.0% (53.6% to 72.2%) without. The photos move Google from the wrong customer to the right one in 18 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 73 pairs remain without the 35 in which a customer's words describe another view than the picture: 76.7% (65.8% to 86.3%) with photos, 58.9% (47.4% to 69.9%) without. The photos move Google from the wrong customer to the right one in 14 pairs and from the right one to the wrong one in 1.<br>All 118 hard pairs told by photo only: 79.7% (71.5% to 86.4%) with photos, 64.4% (55.1% to 72.9%) without. The photos move Google from the wrong customer to the right one in 19 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.2% (45.3% to 62.9%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.010 (-0.113 to 0.099), n = 165 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.002), n = 9,141 of 3,699 customers<br>The gain is too small to matter. |

## Everyday orders: 9,141, of 3,699 customers

Orders of one customer are alike, so they tell as much as 5,610 independent orders would about the true odds, and as 8,173 about what came back.

14.0% (13.2% to 14.8%) came back. Saying that of every order would give a log loss of 0.404 (0.391 to 0.419).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.829 (0.820 to 0.837) | 0.743 (0.729 to 0.758) | 0.357 (0.344 to 0.370) | 0.3 (0.2 to 0.6) | +0.3 (+0.0 to +0.6) |
| GBM | 0.839 (0.831 to 0.847) | 0.748 (0.734 to 0.762) | 0.355 (0.342 to 0.368) | 0.5 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google | 0.756 (0.745 to 0.767) | 0.723 (0.708 to 0.738) | 0.375 (0.363 to 0.388) | 3.3 (3.0 to 3.6) | +3.3 (+3.0 to +3.6) |
| GBM + Google | 0.838 (0.830 to 0.846) | 0.748 (0.734 to 0.762) | 0.355 (0.342 to 0.368) | 0.6 (0.4 to 0.8) | +0.1 (-0.1 to +0.4) |
| GBM, same formula without Google | 0.839 (0.831 to 0.847) | 0.748 (0.734 to 0.762) | 0.355 (0.342 to 0.368) | 0.5 (0.3 to 0.8) | +0.1 (-0.2 to +0.4) |
| GBM, tables only | 0.839 (0.831 to 0.847) | 0.746 (0.731 to 0.760) | 0.356 (0.343 to 0.369) | 0.4 (0.3 to 0.7) | +0.3 (+0.0 to +0.5) |
| GBM told the facts by hand | 0.841 (0.832 to 0.848) | 0.751 (0.736 to 0.765) | 0.353 (0.341 to 0.366) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google, tables only | 0.780 (0.770 to 0.789) | 0.726 (0.710 to 0.741) | 0.366 (0.353 to 0.380) | 1.2 (0.9 to 1.4) | +1.1 (+0.8 to +1.4) |
| Average of GBM and Google | 0.813 (0.804 to 0.822) | 0.740 (0.725 to 0.754) | 0.360 (0.348 to 0.373) | 1.7 (1.5 to 2.0) | +1.7 (+1.5 to +2.0) |
| The product's past return rate | 0.767 (0.755 to 0.778) | 0.719 (0.704 to 0.733) | 0.367 (0.354 to 0.381) | 0.3 (0.2 to 0.6) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.807 (0.793 to 0.821) | 0.317 (0.304 to 0.330) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.013 to -0.008) | -0.004 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.065 to +0.081) | +0.020 (+0.013 to +0.028) | -0.018 (-0.022 to -0.014) |
| Regression minus GBM + Google | -0.010 (-0.012 to -0.006) | -0.004 (-0.007 to -0.001) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.083 (+0.076 to +0.091) | +0.025 (+0.018 to +0.032) | -0.020 (-0.024 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.083 (-0.089 to -0.076) | -0.025 (-0.031 to -0.019) | +0.020 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.2% to 16.7%) | 28.3% (27.4% to 29.2%) | 46.6% (45.6% to 47.6%) |
| GBM | 16.6% (15.8% to 17.3%) | 28.9% (27.9% to 29.8%) | 47.6% (46.6% to 48.6%) |
| Google | 14.4% (13.7% to 15.2%) | 26.4% (25.4% to 27.4%) | 44.0% (42.9% to 45.1%) |
| GBM + Google | 16.7% (16.0% to 17.4%) | 28.9% (27.9% to 29.7%) | 47.5% (46.5% to 48.5%) |
| GBM, same formula without Google | 16.6% (15.8% to 17.3%) | 28.9% (27.9% to 29.8%) | 47.6% (46.6% to 48.6%) |
| GBM, tables only | 16.3% (15.6% to 17.0%) | 28.5% (27.6% to 29.4%) | 47.1% (46.1% to 48.1%) |
| GBM told the facts by hand | 16.9% (16.2% to 17.6%) | 29.1% (28.2% to 29.9%) | 47.8% (46.8% to 48.8%) |
| Google, tables only | 15.1% (14.3% to 15.8%) | 26.7% (25.7% to 27.6%) | 44.6% (43.6% to 45.7%) |
| Average of GBM and Google | 16.1% (15.4% to 16.8%) | 27.8% (27.0% to 28.8%) | 46.3% (45.4% to 47.4%) |
| The product's past return rate | 13.1% (12.3% to 13.8%) | 24.5% (23.5% to 25.5%) | 43.1% (41.9% to 44.1%) |
| True odds (the ceiling) | 25.1% (24.5% to 25.6%) | 39.2% (38.5% to 39.9%) | 56.7% (56.0% to 57.5%) |

## Twin orders: 1,578, of 1,578 customers

25.9% (23.8% to 27.9%) came back. Saying that of every order would give a log loss of 0.572 (0.550 to 0.593).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.536 (0.504 to 0.567) | 0.641 (0.613 to 0.669) | 0.583 (0.547 to 0.618) | 8.5 (8.0 to 9.1) | -8.5 (-9.0 to -7.9) |
| GBM | 0.669 (0.643 to 0.693) | 0.680 (0.652 to 0.709) | 0.551 (0.519 to 0.583) | 6.8 (6.2 to 7.3) | -6.8 (-7.3 to -6.2) |
| Google | 0.661 (0.635 to 0.686) | 0.671 (0.641 to 0.701) | 0.602 (0.571 to 0.631) | 8.5 (7.8 to 9.8) | +8.5 (+7.4 to +9.6) |
| GBM + Google | 0.715 (0.691 to 0.737) | 0.695 (0.667 to 0.723) | 0.538 (0.508 to 0.568) | 5.6 (5.0 to 6.1) | -5.6 (-6.1 to -5.0) |
| GBM, same formula without Google | 0.669 (0.643 to 0.693) | 0.680 (0.652 to 0.709) | 0.552 (0.519 to 0.584) | 6.9 (6.4 to 7.4) | -6.9 (-7.4 to -6.4) |
| GBM, tables only | 0.544 (0.512 to 0.574) | 0.637 (0.609 to 0.667) | 0.586 (0.549 to 0.622) | 8.8 (8.3 to 9.4) | -8.8 (-9.3 to -8.3) |
| GBM told the facts by hand | 0.792 (0.774 to 0.809) | 0.723 (0.697 to 0.752) | 0.512 (0.485 to 0.538) | 1.6 (1.1 to 2.1) | -1.5 (-2.1 to -1.0) |
| Google, tables only | 0.532 (0.499 to 0.563) | 0.635 (0.607 to 0.665) | 0.583 (0.548 to 0.617) | 7.3 (6.7 to 8.0) | -6.7 (-7.3 to -6.1) |
| Average of GBM and Google | 0.709 (0.684 to 0.732) | 0.689 (0.660 to 0.718) | 0.530 (0.505 to 0.556) | 2.8 (2.2 to 3.5) | +0.9 (+0.1 to +1.6) |
| The product's past return rate | 0.486 (0.453 to 0.518) | 0.620 (0.592 to 0.648) | 0.592 (0.556 to 0.628) | 8.9 (8.3 to 9.4) | -8.9 (-9.4 to -8.3) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.783 (0.757 to 0.808) | 0.471 (0.444 to 0.498) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.132 (-0.148 to -0.117) | -0.039 (-0.052 to -0.025) | +0.032 (+0.024 to +0.039) |
| Regression minus Google | -0.125 (-0.157 to -0.093) | -0.029 (-0.063 to +0.002) | -0.019 (-0.055 to +0.017) |
| Regression minus GBM + Google | -0.178 (-0.196 to -0.161) | -0.053 (-0.070 to -0.037) | +0.045 (+0.035 to +0.054) |
| GBM minus Google | +0.007 (-0.021 to +0.035) | +0.009 (-0.019 to +0.035) | -0.050 (-0.083 to -0.018) |
| GBM minus GBM + Google | -0.046 (-0.053 to -0.040) | -0.015 (-0.021 to -0.009) | +0.013 (+0.010 to +0.018) |
| Google minus GBM + Google | -0.053 (-0.078 to -0.029) | -0.024 (-0.045 to -0.001) | +0.064 (+0.036 to +0.093) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.9% (7.9% to 9.9%) | 17.3% (16.2% to 18.6%) | 30.9% (29.6% to 32.6%) |
| GBM | 10.1% (9.2% to 10.9%) | 19.7% (18.6% to 21.1%) | 35.9% (34.3% to 37.2%) |
| Google | 8.4% (7.5% to 9.1%) | 17.3% (16.2% to 18.4%) | 31.7% (30.3% to 33.2%) |
| GBM + Google | 11.0% (10.1% to 11.8%) | 20.4% (19.2% to 21.5%) | 36.7% (35.4% to 38.1%) |
| GBM, same formula without Google | 10.1% (9.2% to 10.9%) | 19.7% (18.6% to 21.1%) | 35.9% (34.3% to 37.2%) |
| GBM, tables only | 8.7% (7.8% to 9.7%) | 17.4% (16.0% to 18.6%) | 31.8% (30.2% to 33.3%) |
| GBM told the facts by hand | 11.7% (11.0% to 12.4%) | 22.7% (21.7% to 23.7%) | 39.6% (38.3% to 40.8%) |
| Google, tables only | 8.4% (7.5% to 9.4%) | 17.2% (15.8% to 18.4%) | 32.3% (30.6% to 33.6%) |
| Average of GBM and Google | 11.2% (10.3% to 12.0%) | 19.4% (18.4% to 20.7%) | 34.3% (32.8% to 35.7%) |
| The product's past return rate | 8.6% (8.1% to 9.3%) | 16.5% (15.7% to 17.4%) | 29.9% (28.7% to 31.2%) |
| True odds (the ceiling) | 14.6% (14.2% to 15.1%) | 26.6% (25.9% to 27.4%) | 46.2% (45.2% to 47.2%) |

## Twins: 789 pairs, 624 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 624 | All pairs, 789 | The other customer told something that is no problem with this product, 406 | The other customer told only of something that is over, and said so, 112 | The other customer told only of somebody else's problem, 106 | The other customer told nothing on the subject, 165 |
|---|---|---|---|---|---|---|
| Regression | 54.5% (50.6% to 58.7%) | 51.1% (47.6% to 54.5%) | 53.7% (48.8% to 58.9%) | 56.2% (46.4% to 66.1%) | 55.7% (46.2% to 65.1%) | 38.2% (30.9% to 45.8%) |
| GBM | 78.8% (75.5% to 81.9%) | 74.4% (71.2% to 77.3%) | 77.8% (73.5% to 81.8%) | 81.2% (73.0% to 88.4%) | 80.2% (71.6% to 86.8%) | 57.6% (50.0% to 64.9%) |
| Google | 86.7% (83.8% to 89.3%) | 86.2% (83.6% to 88.6%) | 84.7% (80.9% to 87.9%) | 91.1% (84.3% to 96.4%) | 89.6% (82.4% to 95.3%) | 84.2% (77.9% to 89.7%) |
| GBM + Google | 86.5% (83.6% to 89.1%) | 84.2% (81.4% to 86.6%) | 85.2% (81.3% to 88.7%) | 86.6% (79.1% to 92.9%) | 91.5% (84.7% to 96.2%) | 75.1% (68.0% to 81.8%) |
| GBM, same formula without Google | 78.8% (75.5% to 81.9%) | 74.4% (71.2% to 77.3%) | 77.8% (73.5% to 81.8%) | 81.2% (73.0% to 88.4%) | 80.2% (71.6% to 86.8%) | 57.6% (50.0% to 64.9%) |
| GBM, tables only | 55.0% (51.0% to 59.0%) | 50.8% (47.3% to 54.3%) | 52.5% (47.5% to 57.3%) | 60.7% (50.9% to 69.7%) | 58.5% (49.0% to 67.9%) | 35.1% (27.9% to 42.7%) |
| GBM told the facts by hand | 94.1% (91.9% to 95.8%) | 93.7% (91.7% to 95.3%) | 97.3% (95.2% to 98.8%) | 77.7% (69.1% to 84.8%) | 99.1% (94.8% to 100.0%) | 92.1% (87.0% to 95.8%) |
| Google, tables only | 55.5% (51.5% to 59.6%) | 52.0% (48.3% to 55.4%) | 52.0% (47.1% to 56.9%) | 63.4% (54.2% to 71.7%) | 60.4% (50.9% to 69.8%) | 38.8% (31.5% to 46.4%) |
| Average of GBM and Google | 88.5% (85.7% to 90.9%) | 87.2% (84.7% to 89.5%) | 86.7% (83.0% to 89.9%) | 92.0% (85.4% to 96.4%) | 91.5% (84.7% to 96.2%) | 82.4% (75.9% to 87.9%) |
| The product's past return rate | 50.0% (46.1% to 53.9%) | 50.0% (46.5% to 53.5%) | 50.0% (45.2% to 54.8%) | 50.0% (40.9% to 59.1%) | 50.0% (40.6% to 59.4%) | 50.0% (42.5% to 57.5%) |
| True odds (the ceiling) | 97.6% (96.1% to 98.7%) | 97.7% (96.4% to 98.6%) | 98.0% (96.2% to 99.3%) | 99.1% (95.1% to 100.0%) | 94.3% (88.2% to 98.1%) | 98.2% (94.8% to 100.0%) |
| Google, no photos | 83.7% (80.5% to 86.5%) | 82.4% (79.6% to 84.9%) | 81.0% (76.9% to 84.5%) | 89.3% (82.2% to 94.6%) | 87.7% (80.1% to 93.4%) | 77.6% (70.6% to 83.6%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.2% to 54.0%) | 50.1% (46.7% to 53.6%) |
| More returns refused | 49.9% (46.0% to 53.8%) | 50.0% (46.5% to 53.5%) |
| More text by the customer | 51.4% (47.4% to 55.3%) | 50.5% (46.9% to 54.0%) |
| More conversations | 50.1% (46.2% to 54.0%) | 49.7% (46.2% to 53.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 173 | 0.71 (0.60 to 0.79) | 0.73 (0.63 to 0.81) | 0.36 (0.19 to 0.48) | 0.74 (0.64 to 0.82) |
| Runs into something told in words only | 144 | 0.69 (0.56 to 0.79) | 0.71 (0.59 to 0.81) | 0.29 (0.12 to 0.47) | 0.71 (0.59 to 0.81) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 25 | 0.71 (0.40 to 0.88) | 0.76 (0.49 to 0.92) | 0.65 (0.34 to 0.82) | 0.82 (0.59 to 0.94) |
| Runs into something never told | 241 | 0.73 (0.65 to 0.79) | 0.74 (0.66 to 0.80) | 0.70 (0.62 to 0.77) | 0.74 (0.67 to 0.80) |
| Runs into nothing | 8,727 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 755 | 0.85 (0.81 to 0.87) | 0.85 (0.82 to 0.87) | 0.72 (0.68 to 0.76) | 0.84 (0.81 to 0.87) |
| Last contact by email | 3,238 | 0.82 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 2,266 | 0.82 (0.80 to 0.83) | 0.83 (0.81 to 0.85) | 0.74 (0.72 to 0.77) | 0.83 (0.81 to 0.84) |
| Last contact by phone | 3,637 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,541 | 0.78 (0.76 to 0.80) | 0.80 (0.77 to 0.82) | 0.74 (0.72 to 0.77) | 0.80 (0.77 to 0.82) |
| 2 or 3 conversations | 2,480 | 0.82 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.73 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 2,607 | 0.82 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,513 | 0.87 (0.85 to 0.88) | 0.88 (0.86 to 0.89) | 0.78 (0.76 to 0.80) | 0.88 (0.86 to 0.89) |
| Was denied a return before | 1,844 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.85 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 43 | 0.66 (0.39 to 0.81) | 0.74 (0.49 to 0.86) | 0.59 (0.32 to 0.76) | 0.74 (0.50 to 0.86) |
| Never denied a return | 7,297 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 1,898 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.87) | 0.78 (0.75 to 0.80) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 14 | 0.57 (0.09 to 0.88) | 0.67 (0.23 to 0.94) | 0.78 (0.49 to 0.99) | 0.71 (0.32 to 0.96) |
| No approved return left unsent | 7,243 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 1,148 | 0.77 (0.74 to 0.79) | 0.77 (0.74 to 0.80) | 0.71 (0.68 to 0.75) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 7,993 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 547 | 0.70 (0.64 to 0.74) | 0.73 (0.68 to 0.78) | 0.61 (0.55 to 0.66) | 0.73 (0.68 to 0.77) |
| On sale for 3 months or more | 8,594 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 5,610 | 0.82 (0.80 to 0.83) | 0.83 (0.81 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.81 to 0.84) |
| At least one photo | 3,531 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 726 | 75.3% (72.0% to 78.5%) | 594 | 88.2% (85.4% to 90.9%) | 81.7% (78.3% to 84.9%) |
| told by photo only | 168 | 42.9% (35.6% to 51.2%) | 164 | 77.4% (70.5% to 83.5%) | 47.6% (40.1% to 55.2%) |
| told in words and by photo | 55 | 76.4% (63.6% to 87.0%) | 31 | 93.5% (79.3% to 100.0%) | 77.4% (60.2% to 90.3%) |
| never told | 235 | 2.1% (0.4% to 4.9%) | 0 | - | - |
| told less than 3 months ago | 65 | 69.2% (57.0% to 80.3%) | 33 | 97.0% (84.7% to 100.0%) | 84.9% (69.1% to 97.0%) |
| told 3 to 12 months ago | 219 | 72.6% (66.2% to 78.6%) | 182 | 90.1% (84.9% to 94.5%) | 73.1% (66.2% to 79.7%) |
| told 1 to 2 years ago | 209 | 69.4% (62.8% to 75.6%) | 179 | 84.9% (78.9% to 89.9%) | 79.9% (73.4% to 86.0%) |
| told more than 2 years ago | 456 | 68.4% (64.0% to 72.8%) | 395 | 84.0% (80.1% to 87.6%) | 71.7% (67.0% to 76.2%) |
| told by email | 378 | 67.2% (62.2% to 71.8%) | 327 | 84.4% (80.1% to 88.4%) | 70.3% (65.1% to 75.0%) |
| told by chat | 259 | 64.5% (58.4% to 70.3%) | 204 | 85.3% (79.8% to 89.7%) | 71.1% (64.5% to 76.9%) |
| told by phone | 312 | 76.9% (71.9% to 81.7%) | 258 | 89.1% (84.8% to 92.6%) | 82.2% (77.0% to 86.4%) |
| told no fact while being denied a return | 898 | 69.5% (66.3% to 72.8%) | 745 | 86.4% (83.8% to 88.7%) | 74.1% (70.6% to 77.3%) |
| told a fact while being denied a return | 51 | 72.5% (58.8% to 82.9%) | 44 | 81.8% (68.0% to 93.2%) | 79.5% (65.5% to 90.9%) |
| told no fact about a return approved but never sent | 935 | 69.7% (66.7% to 72.6%) | 779 | 86.5% (83.9% to 88.8%) | 74.2% (71.0% to 77.1%) |
| told a fact about a return approved but never sent (few) | 14 | 64.3% (37.9% to 86.7%) | 10 | 60.0% (30.0% to 90.0%) | 90.0% (59.6% to 100.0%) |
| 1 conversation | 154 | 72.1% (64.5% to 79.9%) | 137 | 86.9% (80.2% to 92.0%) | 78.8% (71.2% to 85.4%) |
| 2 or 3 conversations | 305 | 74.8% (69.6% to 80.0%) | 279 | 85.7% (81.1% to 90.0%) | 72.0% (66.5% to 77.4%) |
| 4 to 7 conversations | 288 | 67.0% (61.3% to 72.5%) | 236 | 87.3% (82.4% to 91.5%) | 79.2% (73.6% to 84.3%) |
| 8 or more conversations | 202 | 63.9% (56.6% to 70.6%) | 137 | 84.7% (77.7% to 90.5%) | 66.4% (58.2% to 74.5%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 74 | 9.5% (2.7% to 18.3%) | 42 | 69.0% (54.0% to 81.0%) | 88.1% (75.0% to 97.6%) | 156 | 1.3% (0.0% to 6.9%) |
| petite | 67 | 59.7% (47.0% to 71.2%) | 48 | 87.5% (75.3% to 95.8%) | 66.7% (52.1% to 79.2%) | 80 | 10.0% (3.8% to 18.6%) |
| tall | 60 | 63.3% (50.0% to 74.7%) | 38 | 81.6% (66.6% to 94.7%) | 73.7% (57.9% to 86.8%) | 51 | 2.0% (0.0% to 10.3%) |
| iphone_home | 51 | 78.4% (65.4% to 88.2%) | 46 | 89.1% (77.0% to 97.8%) | 95.7% (85.5% to 100.0%) | 75 | 1.3% (0.0% to 7.2%) |
| hates_assembly | 45 | 55.6% (40.0% to 71.1%) | 44 | 75.0% (60.6% to 86.4%) | 68.2% (52.3% to 81.8%) | 18 | 0.0% (0.0% to 17.6%) |
| hates_synthetics | 41 | 70.7% (55.4% to 85.0%) | 34 | 91.2% (77.0% to 100.0%) | 85.3% (69.9% to 97.1%) | 105 | 3.8% (0.9% to 9.5%) |
| android_home | 39 | 87.2% (73.3% to 97.4%) | 35 | 91.4% (77.6% to 100.0%) | 97.1% (85.5% to 100.0%) | 59 | 0.0% (0.0% to 6.3%) |
| wool_itch | 37 | 91.9% (78.7% to 100.0%) | 27 | 96.3% (81.7% to 100.0%) | 55.6% (37.0% to 74.1%) | 78 | 1.3% (0.0% to 6.9%) |
| no_apps | 35 | 94.3% (81.4% to 100.0%) | 35 | 100.0% (90.1% to 100.0%) | 97.1% (85.5% to 100.0%) | 22 | 4.5% (0.0% to 21.8%) |
| wide_feet | 35 | 100.0% (89.8% to 100.0%) | 26 | 92.3% (75.9% to 100.0%) | 65.4% (46.2% to 84.6%) | 44 | 9.1% (2.2% to 21.3%) |
| tiny_counter (few) | 29 | 62.1% (44.0% to 79.3%) | 27 | 77.8% (59.2% to 92.6%) | 74.1% (55.3% to 88.9%) | 34 | 2.9% (0.0% to 14.9%) |
| partner_vetoes (few) | 26 | 30.8% (14.8% to 52.0%) | 18 | 94.4% (74.2% to 100.0%) | 77.8% (54.8% to 94.4%) | 60 | 0.0% (0.0% to 6.8%) |
| sleeps_hot (few) | 26 | 96.2% (81.1% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 75.0% (54.2% to 91.7%) | 15 | 6.7% (0.0% to 29.8%) |
| between_sizes (few) | 25 | 64.0% (44.0% to 80.0%) | 22 | 77.3% (56.6% to 90.9%) | 72.7% (51.8% to 90.9%) | 78 | 12.8% (5.3% to 22.8%) |
| vegan (few) | 25 | 92.0% (75.0% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 100.0% (80.6% to 100.0%) | 43 | 9.3% (2.3% to 21.6%) |
| helps_parent (few) | 24 | 8.3% (0.0% to 25.9%) | 22 | 54.5% (31.8% to 77.3%) | 54.5% (31.8% to 73.1%) | 41 | 0.0% (0.0% to 9.4%) |
| small_hands (few) | 24 | 75.0% (55.1% to 91.7%) | 23 | 87.0% (67.9% to 100.0%) | 65.2% (44.9% to 82.6%) | 12 | 0.0% (0.0% to 24.2%) |
| low_sugar (few) | 23 | 87.0% (67.9% to 100.0%) | 18 | 100.0% (82.4% to 100.0%) | 66.7% (43.8% to 88.9%) | 25 | 0.0% (0.0% to 14.9%) |
| no_drilling (few) | 23 | 100.0% (85.7% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 76.2% (54.9% to 90.5%) | 24 | 0.0% (0.0% to 13.8%) |
| induction_hob (few) | 22 | 100.0% (85.1% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 57.1% (36.5% to 76.2%) | 27 | 0.0% (0.0% to 12.9%) |
| fragrance_sensitive (few) | 19 | 94.7% (75.4% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 60.0% (33.3% to 86.7%) | 21 | 0.0% (0.0% to 16.8%) |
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
| everyday | 8,678 | 160 | 0.949 (0.933 to 0.965) | 58.1% (49.8% to 66.0%) | 1.0% (0.8% to 1.2%) |
| twins | 1,578 | 789 | 0.931 (0.918 to 0.943) | 72.0% (68.8% to 75.0%) | 2.8% (1.7% to 4.2%) |

### What the photos add

Everyday orders with a photo in view, 3,531: ranking score 0.763 (0.746 to 0.780) with photos, 0.773 (0.757 to 0.789) without, difference -0.010 (-0.015 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 594 | 88.2% (85.4% to 90.9%) | 88.2% (85.4% to 90.7%) | +0.0 (-0.9 to +0.9) |
| told by photo only | 164 | 77.4% (70.5% to 83.5%) | 59.2% (51.5% to 66.5%) | +18.3 (+11.6 to +25.0) |
| told in words and by photo | 31 | 93.5% (79.3% to 100.0%) | 93.5% (79.3% to 100.0%) | +0.0 (-12.8 to +12.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 218 | 165 | -0.01 (-0.11 to +0.10) | -0.00 (-0.09 to +0.08) | -0.05 (-0.14 to +0.04) |
| twins, over or somebody else's, against all others | 218 | 571 | -0.09 (-0.17 to -0.00) | -0.08 (-0.14 to -0.01) | -0.11 (-0.18 to -0.04) |
| twins, over | 112 | 165 | -0.02 (-0.14 to +0.10) | +0.04 (-0.06 to +0.14) | -0.04 (-0.13 to +0.05) |
| twins, somebody else's | 106 | 165 | +0.00 (-0.13 to +0.13) | -0.05 (-0.16 to +0.07) | -0.06 (-0.16 to +0.05) |
| twins, no problem with this product | 406 | 165 | +0.11 (+0.02 to +0.21) | +0.10 (+0.01 to +0.18) | +0.09 (+0.00 to +0.17) |
| everyday, any | 700 | 7583 | +0.09 (+0.03 to +0.14) | +0.04 (-0.00 to +0.09) | +0.05 (+0.00 to +0.09) |
| everyday, over | 29 | 7583 | +0.15 (-0.06 to +0.38) | +0.23 (+0.07 to +0.40) | +0.19 (+0.04 to +0.32) |
| everyday, no problem with this product | 675 | 7583 | +0.09 (+0.03 to +0.15) | +0.04 (-0.00 to +0.09) | +0.05 (+0.00 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 10,719 | 0 | 0 | 74,791,223 | 5,297 | 41,510 | 0.63 |
| test | tables | 10,722 | 0 | 0 | 44,793,232 | 3,307 | 25,240 | 0.48 |
| test | no_photos | 4,153 | 0 | 0 | 37,932,567 | 7,872 | 39,870 | 0.58 |
| past | messy | 5,470 | 0 | 0 | 23,120,824 | 3,187 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K92XX2DGYRB | Petite Wrap Dress, 3/4 Sleeve | 38% | 45% | 45% | 42% | 39% | yes |
| Twins: told by photo only | K7V2KNSEPJF | Reversible Belt with Metal Buckle | 13% | 13% | 31% | 15% | 34% | no |
| Twins: told something that is no problem with this product | KZSVMXHC2FM | Fair Isle Alpaca Sweater | 12% | 12% | 19% | 13% | 20% | no |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 16% | 26% | no |
| Twins: told nothing on the subject | KSGHKRY7AMZ | Ergonomic Mesh Office Chair with Headrest | 13% | 12% | 15% | 12% | 9% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 33% | 70% | yes |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 26% | 31% | yes |
| Everyday: runs into something never told | K8KPGJE668T | Bagless Upright Vacuum | 15% | 14% | 28% | 14% | 77% | yes |
| Everyday: a false lead | KSJC5Y5BP28 | Men's Corduroy Overshirt | 33% | 25% | 13% | 22% | 67% | yes |
| Everyday: runs into nothing and came back | KKWHFZ7CEYA | Kids' Slip-On Play Shoes | 21% | 19% | 20% | 19% | 38% | yes |
| Everyday: runs into nothing and was kept | KY7EBSJA4CF | Smart Indoor Trainer, Direct Drive | 13% | 11% | 11% | 11% | 7% | no |
| All test orders: the customer told a fact while being denied a return | KHEPFQW248M | Packable Rain Jacket, Taped Seams | 35% | 33% | 23% | 31% | 4% | no |
