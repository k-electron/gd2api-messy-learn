# Report: live-test

> **PROVISIONAL: 10,551 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 5,366 of 9,410 past orders.**

Made 2026-12-31 18:56 UTC from 10,551 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.084 (-0.091 to -0.076), n = 8,997 of 3,677 customers<br>What M1 can show is limited: 172 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.011 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.084 (-0.091 to -0.076), n = 8,997 of 3,677 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 8,997 of 3,677 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.005 to +0.004). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.019), n = 8,997 of 3,677 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.8% (83.9% to 89.4%), n = 613<br>Google minus GBM, hard twins: right twins +8.2 (+4.6 to +11.8) points, n = 613<br>Hard pairs whose other customer told of something harmless here, 397: Google 84.9% (81.0% to 88.2%), GBM 77.6% (73.2% to 81.6%).<br>Hard pairs whose other customer told of something over, and said so, 111: Google 91.0% (84.2% to 95.5%), GBM 81.1% (72.8% to 88.3%).<br>Of these, an agent answered that it does not stand in the way, 57: Google 89.5% (78.9% to 96.5%), GBM 73.7% (61.0% to 86.0%).<br>Of these, an agent did not answer that it does not stand in the way, 54: Google 92.6% (82.5% to 98.2%), GBM 88.9% (77.8% to 96.3%).<br>Hard pairs whose other customer told of somebody else's problem, 105: Google 89.5% (82.2% to 95.2%), GBM 80.0% (71.4% to 87.6%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (3.0 to 3.6) points, n = 8,997 of 3,677 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+3.0 to +3.6) points, n = 8,997 of 3,677 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.5% (69.8% to 86.0%), n = 107<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 62.6% (53.2% to 72.0%), n = 107<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +15.9 (+8.4 to +23.4) points, n = 107<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 107 pairs: 78.5% (69.8% to 86.0%) with photos, 62.6% (53.2% to 72.0%) without. The photos move Google from the wrong customer to the right one in 18 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 72 pairs remain without the 35 in which a customer's words describe another view than the picture: 76.4% (65.4% to 86.1%) with photos, 58.3% (46.8% to 69.4%) without. The photos move Google from the wrong customer to the right one in 14 pairs and from the right one to the wrong one in 1.<br>All 117 hard pairs told by photo only: 79.5% (71.3% to 86.3%) with photos, 64.1% (55.1% to 72.7%) without. The photos move Google from the wrong customer to the right one in 19 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.3% (45.2% to 63.0%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.000 (-0.104 to 0.109), n = 164 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.002), n = 8,997 of 3,677 customers<br>The gain is too small to matter. |

## Everyday orders: 8,997, of 3,677 customers

Orders of one customer are alike, so they tell as much as 5,548 independent orders would about the true odds, and as 8,070 about what came back.

14.0% (13.3% to 14.8%) came back. Saying that of every order would give a log loss of 0.406 (0.392 to 0.420).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.828 (0.820 to 0.837) | 0.743 (0.728 to 0.757) | 0.358 (0.345 to 0.371) | 0.3 (0.2 to 0.6) | +0.3 (+0.0 to +0.6) |
| GBM | 0.839 (0.831 to 0.847) | 0.748 (0.733 to 0.762) | 0.356 (0.343 to 0.369) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google | 0.755 (0.744 to 0.766) | 0.722 (0.707 to 0.737) | 0.376 (0.363 to 0.389) | 3.3 (3.0 to 3.6) | +3.3 (+3.0 to +3.6) |
| GBM + Google | 0.838 (0.830 to 0.847) | 0.748 (0.733 to 0.762) | 0.356 (0.342 to 0.369) | 0.5 (0.3 to 0.8) | +0.1 (-0.2 to +0.4) |
| GBM, same formula without Google | 0.839 (0.831 to 0.847) | 0.748 (0.733 to 0.762) | 0.356 (0.343 to 0.369) | 0.4 (0.3 to 0.7) | +0.0 (-0.2 to +0.3) |
| GBM, tables only | 0.839 (0.831 to 0.848) | 0.746 (0.731 to 0.760) | 0.357 (0.344 to 0.370) | 0.4 (0.3 to 0.7) | +0.3 (-0.0 to +0.5) |
| GBM told the facts by hand | 0.840 (0.833 to 0.849) | 0.750 (0.736 to 0.765) | 0.354 (0.341 to 0.367) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google, tables only | 0.779 (0.769 to 0.789) | 0.725 (0.709 to 0.740) | 0.367 (0.354 to 0.381) | 1.2 (0.9 to 1.5) | +1.1 (+0.8 to +1.4) |
| Average of GBM and Google | 0.813 (0.804 to 0.822) | 0.739 (0.724 to 0.754) | 0.361 (0.348 to 0.374) | 1.7 (1.5 to 2.0) | +1.7 (+1.5 to +2.0) |
| The product's past return rate | 0.767 (0.755 to 0.778) | 0.719 (0.703 to 0.734) | 0.368 (0.355 to 0.382) | 0.3 (0.2 to 0.6) | +0.1 (-0.3 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.807 (0.795 to 0.821) | 0.318 (0.304 to 0.331) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.013 to -0.008) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.066 to +0.080) | +0.021 (+0.014 to +0.028) | -0.018 (-0.022 to -0.014) |
| Regression minus GBM + Google | -0.010 (-0.013 to -0.007) | -0.004 (-0.008 to -0.001) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.084 (+0.076 to +0.091) | +0.026 (+0.019 to +0.033) | -0.020 (-0.024 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.083 (-0.090 to -0.076) | -0.026 (-0.032 to -0.019) | +0.020 (+0.016 to +0.024) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (15.1% to 16.6%) | 28.3% (27.3% to 29.1%) | 46.5% (45.5% to 47.6%) |
| GBM | 16.6% (15.7% to 17.2%) | 28.9% (27.9% to 29.8%) | 47.6% (46.5% to 48.6%) |
| Google | 14.4% (13.7% to 15.2%) | 26.4% (25.3% to 27.3%) | 43.9% (42.9% to 45.0%) |
| GBM + Google | 16.6% (15.8% to 17.3%) | 28.7% (27.8% to 29.7%) | 47.5% (46.5% to 48.6%) |
| GBM, same formula without Google | 16.6% (15.7% to 17.2%) | 28.9% (27.9% to 29.8%) | 47.6% (46.5% to 48.6%) |
| GBM, tables only | 16.2% (15.4% to 16.9%) | 28.5% (27.6% to 29.4%) | 47.0% (46.1% to 48.1%) |
| GBM told the facts by hand | 16.8% (16.2% to 17.7%) | 29.0% (28.1% to 30.0%) | 47.8% (46.7% to 48.8%) |
| Google, tables only | 15.1% (14.3% to 15.8%) | 26.5% (25.6% to 27.5%) | 44.5% (43.5% to 45.6%) |
| Average of GBM and Google | 16.1% (15.3% to 16.8%) | 27.7% (26.9% to 28.7%) | 46.3% (45.2% to 47.4%) |
| The product's past return rate | 13.1% (12.3% to 13.8%) | 24.5% (23.6% to 25.5%) | 43.0% (41.9% to 44.1%) |
| True odds (the ceiling) | 25.0% (24.5% to 25.5%) | 39.2% (38.4% to 39.9%) | 56.7% (56.0% to 57.5%) |

## Twin orders: 1,554, of 1,554 customers

25.8% (23.9% to 27.9%) came back. Saying that of every order would give a log loss of 0.571 (0.551 to 0.593).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.537 (0.505 to 0.566) | 0.641 (0.611 to 0.670) | 0.581 (0.547 to 0.619) | 8.5 (8.0 to 9.1) | -8.4 (-9.0 to -7.9) |
| GBM | 0.668 (0.641 to 0.691) | 0.680 (0.651 to 0.710) | 0.550 (0.518 to 0.584) | 6.7 (6.2 to 7.3) | -6.7 (-7.3 to -6.2) |
| Google | 0.663 (0.638 to 0.688) | 0.671 (0.641 to 0.701) | 0.601 (0.571 to 0.630) | 8.5 (7.8 to 9.7) | +8.5 (+7.4 to +9.6) |
| GBM + Google | 0.715 (0.692 to 0.735) | 0.695 (0.666 to 0.725) | 0.536 (0.507 to 0.568) | 5.6 (5.1 to 6.1) | -5.6 (-6.1 to -5.1) |
| GBM, same formula without Google | 0.668 (0.641 to 0.691) | 0.680 (0.651 to 0.710) | 0.551 (0.519 to 0.585) | 7.0 (6.5 to 7.5) | -7.0 (-7.5 to -6.4) |
| GBM, tables only | 0.544 (0.511 to 0.573) | 0.637 (0.607 to 0.667) | 0.584 (0.549 to 0.623) | 8.8 (8.3 to 9.4) | -8.8 (-9.3 to -8.2) |
| GBM told the facts by hand | 0.792 (0.772 to 0.808) | 0.723 (0.694 to 0.752) | 0.511 (0.484 to 0.539) | 1.5 (1.1 to 2.1) | -1.5 (-2.1 to -1.0) |
| Google, tables only | 0.535 (0.503 to 0.564) | 0.636 (0.607 to 0.667) | 0.581 (0.547 to 0.616) | 7.3 (6.7 to 7.9) | -6.7 (-7.3 to -6.1) |
| Average of GBM and Google | 0.710 (0.686 to 0.732) | 0.689 (0.660 to 0.719) | 0.529 (0.504 to 0.555) | 2.7 (2.2 to 3.4) | +0.9 (+0.2 to +1.6) |
| The product's past return rate | 0.487 (0.453 to 0.517) | 0.622 (0.592 to 0.652) | 0.589 (0.555 to 0.628) | 8.8 (8.3 to 9.4) | -8.8 (-9.4 to -8.3) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.782 (0.755 to 0.807) | 0.471 (0.444 to 0.499) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.131 (-0.147 to -0.116) | -0.039 (-0.053 to -0.025) | +0.031 (+0.024 to +0.038) |
| Regression minus Google | -0.126 (-0.161 to -0.095) | -0.030 (-0.062 to +0.001) | -0.020 (-0.054 to +0.016) |
| Regression minus GBM + Google | -0.178 (-0.196 to -0.161) | -0.054 (-0.071 to -0.038) | +0.045 (+0.035 to +0.054) |
| GBM minus Google | +0.005 (-0.025 to +0.033) | +0.009 (-0.020 to +0.036) | -0.051 (-0.081 to -0.019) |
| GBM minus GBM + Google | -0.047 (-0.053 to -0.041) | -0.015 (-0.021 to -0.010) | +0.013 (+0.010 to +0.017) |
| Google minus GBM + Google | -0.051 (-0.076 to -0.026) | -0.024 (-0.047 to +0.001) | +0.065 (+0.036 to +0.092) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.9% (7.9% to 9.8%) | 17.4% (16.1% to 18.6%) | 31.1% (29.6% to 32.6%) |
| GBM | 10.1% (9.2% to 10.9%) | 19.7% (18.5% to 21.0%) | 36.0% (34.3% to 37.3%) |
| Google | 8.4% (7.6% to 9.2%) | 17.5% (16.3% to 18.5%) | 31.8% (30.4% to 33.4%) |
| GBM + Google | 11.0% (10.1% to 11.8%) | 20.4% (19.1% to 21.5%) | 36.8% (35.4% to 38.2%) |
| GBM, same formula without Google | 10.1% (9.2% to 10.9%) | 19.7% (18.5% to 21.0%) | 36.0% (34.3% to 37.3%) |
| GBM, tables only | 8.7% (7.8% to 9.7%) | 17.4% (16.0% to 18.6%) | 31.7% (30.2% to 33.3%) |
| GBM told the facts by hand | 11.7% (10.9% to 12.4%) | 22.7% (21.7% to 23.7%) | 39.5% (38.2% to 40.8%) |
| Google, tables only | 8.4% (7.4% to 9.4%) | 17.2% (15.8% to 18.4%) | 32.5% (30.8% to 33.8%) |
| Average of GBM and Google | 11.2% (10.3% to 12.1%) | 19.5% (18.5% to 20.8%) | 34.4% (32.9% to 35.8%) |
| The product's past return rate | 8.6% (8.0% to 9.3%) | 16.5% (15.7% to 17.4%) | 30.0% (28.8% to 31.3%) |
| True odds (the ceiling) | 14.6% (14.1% to 15.1%) | 26.6% (25.8% to 27.4%) | 46.2% (45.3% to 47.1%) |

## Twins: 777 pairs, 613 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 613 | All pairs, 777 | The other customer told something that is no problem with this product, 397 | The other customer told only of something that is over, and said so, 111 | The other customer told only of somebody else's problem, 105 | The other customer told nothing on the subject, 164 |
|---|---|---|---|---|---|---|
| Regression | 54.8% (50.8% to 58.7%) | 51.2% (47.6% to 54.8%) | 53.9% (48.9% to 58.8%) | 56.8% (47.5% to 65.8%) | 56.2% (46.7% to 65.7%) | 37.8% (29.9% to 45.7%) |
| GBM | 78.6% (75.2% to 81.9%) | 74.1% (70.9% to 77.2%) | 77.6% (73.2% to 81.4%) | 81.1% (72.8% to 88.3%) | 80.0% (71.4% to 87.6%) | 57.3% (49.4% to 64.6%) |
| Google | 86.8% (83.9% to 89.4%) | 86.2% (83.6% to 88.7%) | 84.9% (81.0% to 88.4%) | 91.0% (84.2% to 96.4%) | 89.5% (82.2% to 95.2%) | 84.2% (77.8% to 89.6%) |
| GBM + Google | 86.5% (83.5% to 89.2%) | 84.2% (81.4% to 86.7%) | 85.4% (81.6% to 88.7%) | 85.6% (77.9% to 91.9%) | 91.4% (84.5% to 96.2%) | 75.6% (68.5% to 81.5%) |
| GBM, same formula without Google | 78.6% (75.2% to 81.9%) | 74.1% (70.9% to 77.2%) | 77.6% (73.2% to 81.4%) | 81.1% (72.8% to 88.3%) | 80.0% (71.4% to 87.6%) | 57.3% (49.4% to 64.6%) |
| GBM, tables only | 55.1% (51.2% to 59.1%) | 50.8% (47.2% to 54.3%) | 52.4% (47.3% to 57.4%) | 61.3% (52.0% to 70.3%) | 59.1% (49.5% to 68.6%) | 34.8% (27.4% to 42.3%) |
| GBM told the facts by hand | 94.1% (92.0% to 95.9%) | 93.7% (91.8% to 95.4%) | 97.2% (95.1% to 98.7%) | 78.4% (69.8% to 85.6%) | 99.1% (94.8% to 100.0%) | 92.1% (86.9% to 95.7%) |
| Google, tables only | 55.8% (51.8% to 59.7%) | 52.2% (48.7% to 55.9%) | 52.1% (47.1% to 57.2%) | 64.0% (54.7% to 73.0%) | 61.0% (51.4% to 70.5%) | 39.0% (31.7% to 46.9%) |
| Average of GBM and Google | 88.6% (85.8% to 91.0%) | 87.3% (84.7% to 89.6%) | 86.9% (83.2% to 90.4%) | 91.9% (85.3% to 96.4%) | 91.4% (84.5% to 96.2%) | 82.3% (75.8% to 87.8%) |
| The product's past return rate | 50.0% (46.1% to 53.9%) | 50.0% (46.5% to 53.5%) | 50.0% (45.1% to 54.9%) | 50.0% (40.9% to 59.1%) | 50.0% (40.6% to 59.4%) | 50.0% (42.4% to 57.6%) |
| True odds (the ceiling) | 97.5% (96.0% to 98.7%) | 97.7% (96.4% to 98.6%) | 98.0% (96.1% to 99.2%) | 99.1% (95.1% to 100.0%) | 94.3% (88.1% to 98.1%) | 98.2% (94.8% to 100.0%) |
| Google, no photos | 83.7% (80.5% to 86.5%) | 82.4% (79.4% to 85.1%) | 81.1% (77.0% to 84.9%) | 89.2% (82.0% to 94.6%) | 87.6% (80.0% to 93.3%) | 77.4% (70.5% to 83.5%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.1% to 54.0%) | 50.1% (46.6% to 53.6%) |
| More returns refused | 49.9% (46.0% to 53.9%) | 50.0% (46.5% to 53.5%) |
| More text by the customer | 51.6% (47.6% to 55.6%) | 50.8% (47.3% to 54.4%) |
| More conversations | 50.3% (46.4% to 54.3%) | 49.9% (46.4% to 53.4%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 172 | 0.70 (0.60 to 0.78) | 0.73 (0.62 to 0.81) | 0.35 (0.18 to 0.48) | 0.74 (0.63 to 0.81) |
| Runs into something told in words only | 144 | 0.69 (0.56 to 0.79) | 0.71 (0.59 to 0.81) | 0.29 (0.12 to 0.47) | 0.72 (0.60 to 0.81) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 24 | 0.68 (0.36 to 0.87) | 0.74 (0.45 to 0.91) | 0.64 (0.32 to 0.82) | 0.78 (0.54 to 0.92) |
| Runs into something never told | 237 | 0.74 (0.66 to 0.80) | 0.75 (0.67 to 0.81) | 0.71 (0.62 to 0.78) | 0.75 (0.67 to 0.81) |
| Runs into nothing | 8,588 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 740 | 0.85 (0.82 to 0.87) | 0.85 (0.82 to 0.87) | 0.72 (0.68 to 0.76) | 0.85 (0.81 to 0.87) |
| Last contact by email | 3,191 | 0.82 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 2,233 | 0.81 (0.80 to 0.83) | 0.83 (0.81 to 0.85) | 0.74 (0.72 to 0.76) | 0.83 (0.81 to 0.84) |
| Last contact by phone | 3,573 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,517 | 0.78 (0.75 to 0.80) | 0.79 (0.77 to 0.82) | 0.74 (0.71 to 0.77) | 0.79 (0.77 to 0.82) |
| 2 or 3 conversations | 2,447 | 0.82 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 2,558 | 0.82 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,475 | 0.87 (0.85 to 0.88) | 0.88 (0.86 to 0.89) | 0.78 (0.76 to 0.79) | 0.88 (0.86 to 0.89) |
| Was denied a return before | 1,821 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.85 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 43 | 0.66 (0.39 to 0.81) | 0.74 (0.49 to 0.86) | 0.59 (0.32 to 0.76) | 0.74 (0.49 to 0.87) |
| Never denied a return | 7,176 | 0.83 (0.82 to 0.83) | 0.84 (0.83 to 0.84) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.84) |
| Had an approved return that was never sent | 1,872 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 14 | 0.57 (0.09 to 0.88) | 0.67 (0.23 to 0.94) | 0.78 (0.49 to 0.99) | 0.70 (0.28 to 0.94) |
| No approved return left unsent | 7,125 | 0.83 (0.82 to 0.83) | 0.84 (0.83 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 1,128 | 0.76 (0.73 to 0.79) | 0.77 (0.74 to 0.80) | 0.71 (0.67 to 0.74) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 7,869 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 543 | 0.70 (0.64 to 0.74) | 0.73 (0.68 to 0.77) | 0.61 (0.55 to 0.66) | 0.73 (0.68 to 0.77) |
| On sale for 3 months or more | 8,454 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 5,522 | 0.82 (0.80 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.81 to 0.84) |
| At least one photo | 3,475 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 715 | 75.5% (72.2% to 78.7%) | 583 | 88.3% (85.5% to 90.9%) | 81.5% (78.1% to 84.4%) |
| told by photo only | 167 | 42.5% (35.3% to 50.1%) | 163 | 77.3% (70.3% to 83.4%) | 47.2% (39.7% to 55.2%) |
| told in words and by photo | 54 | 75.9% (63.0% to 87.0%) | 31 | 93.5% (79.3% to 100.0%) | 77.4% (60.2% to 90.3%) |
| never told | 231 | 2.2% (0.4% to 5.0%) | 0 | - | - |
| told less than 3 months ago | 65 | 69.2% (57.0% to 80.3%) | 33 | 97.0% (84.7% to 100.0%) | 84.9% (69.1% to 97.0%) |
| told 3 to 12 months ago | 215 | 72.6% (66.1% to 78.7%) | 179 | 89.9% (84.7% to 93.8%) | 72.6% (65.7% to 78.8%) |
| told 1 to 2 years ago | 206 | 69.4% (62.8% to 75.4%) | 176 | 85.2% (79.2% to 90.3%) | 79.5% (73.0% to 85.2%) |
| told more than 2 years ago | 450 | 68.4% (63.8% to 72.8%) | 389 | 84.1% (80.1% to 87.9%) | 71.5% (66.8% to 75.7%) |
| told by email | 375 | 67.2% (62.2% to 71.9%) | 324 | 84.6% (80.2% to 88.3%) | 70.1% (64.8% to 75.0%) |
| told by chat | 254 | 64.6% (58.3% to 70.3%) | 200 | 85.5% (80.0% to 90.5%) | 70.5% (63.8% to 76.5%) |
| told by phone | 307 | 76.9% (71.8% to 81.5%) | 253 | 88.9% (84.5% to 92.9%) | 82.2% (77.0% to 87.0%) |
| told no fact while being denied a return | 886 | 69.5% (66.4% to 72.5%) | 734 | 86.5% (83.9% to 89.0%) | 73.8% (70.3% to 76.9%) |
| told a fact while being denied a return | 50 | 72.0% (58.0% to 84.0%) | 43 | 81.4% (67.4% to 93.0%) | 79.1% (64.8% to 90.7%) |
| told no fact about a return approved but never sent | 922 | 69.7% (66.6% to 72.8%) | 767 | 86.6% (84.0% to 88.9%) | 73.9% (70.7% to 77.2%) |
| told a fact about a return approved but never sent (few) | 14 | 64.3% (37.9% to 86.7%) | 10 | 60.0% (30.0% to 90.0%) | 90.0% (59.6% to 100.0%) |
| 1 conversation | 152 | 71.7% (64.1% to 78.3%) | 135 | 86.7% (79.9% to 91.8%) | 78.5% (70.9% to 85.2%) |
| 2 or 3 conversations | 302 | 74.8% (69.6% to 79.7%) | 276 | 85.9% (81.3% to 89.9%) | 72.1% (66.5% to 77.2%) |
| 4 to 7 conversations | 284 | 67.2% (61.4% to 72.7%) | 232 | 87.1% (82.1% to 91.4%) | 78.9% (73.2% to 84.0%) |
| 8 or more conversations | 198 | 63.6% (55.8% to 70.9%) | 134 | 85.1% (78.1% to 91.0%) | 65.7% (57.3% to 73.2%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 73 | 9.6% (4.0% to 18.5%) | 41 | 68.3% (53.0% to 80.5%) | 87.8% (74.5% to 97.6%) | 155 | 1.3% (0.0% to 6.9%) |
| petite | 66 | 59.1% (46.2% to 70.8%) | 48 | 87.5% (75.3% to 95.8%) | 66.7% (52.1% to 79.2%) | 79 | 10.1% (3.8% to 18.8%) |
| tall | 60 | 63.3% (50.0% to 74.7%) | 38 | 81.6% (66.6% to 94.7%) | 73.7% (57.9% to 86.8%) | 50 | 2.0% (0.0% to 10.5%) |
| iphone_home | 51 | 78.4% (65.4% to 88.2%) | 46 | 89.1% (77.0% to 97.8%) | 95.7% (85.5% to 100.0%) | 72 | 1.4% (0.0% to 7.5%) |
| hates_assembly | 44 | 54.5% (40.1% to 68.3%) | 43 | 74.4% (59.8% to 86.1%) | 67.4% (52.5% to 81.4%) | 17 | 0.0% (0.0% to 18.4%) |
| hates_synthetics | 41 | 70.7% (55.4% to 85.0%) | 34 | 91.2% (77.0% to 100.0%) | 85.3% (69.9% to 97.1%) | 104 | 3.9% (0.9% to 9.6%) |
| wool_itch | 37 | 91.9% (78.7% to 100.0%) | 27 | 96.3% (81.7% to 100.0%) | 55.6% (37.0% to 74.1%) | 78 | 1.3% (0.0% to 6.9%) |
| android_home | 36 | 88.9% (74.7% to 97.2%) | 32 | 93.8% (79.8% to 100.0%) | 96.9% (84.3% to 100.0%) | 56 | 0.0% (0.0% to 6.4%) |
| no_apps | 35 | 94.3% (81.4% to 100.0%) | 35 | 100.0% (90.1% to 100.0%) | 97.1% (85.5% to 100.0%) | 21 | 4.8% (0.0% to 22.7%) |
| wide_feet | 35 | 100.0% (89.8% to 100.0%) | 26 | 92.3% (75.9% to 100.0%) | 65.4% (46.2% to 84.6%) | 43 | 9.3% (2.2% to 21.8%) |
| tiny_counter (few) | 29 | 62.1% (44.0% to 79.3%) | 27 | 77.8% (59.2% to 92.6%) | 74.1% (55.3% to 88.9%) | 32 | 0.0% (0.0% to 10.7%) |
| sleeps_hot (few) | 26 | 96.2% (81.1% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 75.0% (54.2% to 91.7%) | 15 | 6.7% (0.0% to 29.8%) |
| between_sizes (few) | 25 | 64.0% (44.0% to 80.0%) | 22 | 77.3% (56.6% to 90.9%) | 72.7% (51.8% to 90.9%) | 77 | 13.0% (5.2% to 23.0%) |
| partner_vetoes (few) | 25 | 32.0% (14.8% to 52.0%) | 17 | 94.1% (73.0% to 100.0%) | 76.5% (52.7% to 94.1%) | 59 | 0.0% (0.0% to 6.9%) |
| vegan (few) | 25 | 92.0% (75.0% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 100.0% (80.6% to 100.0%) | 43 | 9.3% (2.3% to 21.6%) |
| small_hands (few) | 24 | 75.0% (55.1% to 91.7%) | 23 | 87.0% (67.9% to 100.0%) | 65.2% (44.9% to 82.6%) | 12 | 0.0% (0.0% to 24.2%) |
| helps_parent (few) | 23 | 8.7% (0.0% to 26.8%) | 21 | 57.1% (36.5% to 81.0%) | 52.4% (32.4% to 71.7%) | 40 | 0.0% (0.0% to 9.6%) |
| low_sugar (few) | 23 | 87.0% (67.9% to 100.0%) | 18 | 100.0% (82.4% to 100.0%) | 66.7% (43.8% to 88.9%) | 25 | 0.0% (0.0% to 14.9%) |
| induction_hob (few) | 22 | 100.0% (85.1% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 57.1% (36.5% to 76.2%) | 27 | 0.0% (0.0% to 12.9%) |
| no_drilling (few) | 22 | 100.0% (85.1% to 100.0%) | 20 | 95.0% (76.4% to 100.0%) | 75.0% (53.1% to 90.0%) | 24 | 0.0% (0.0% to 13.8%) |
| fragrance_sensitive (few) | 19 | 94.7% (75.4% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 60.0% (33.3% to 86.7%) | 19 | 0.0% (0.0% to 17.6%) |
| no_outdoor_space (few) | 17 | 100.0% (81.6% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 84.6% (57.8% to 100.0%) | 20 | 0.0% (0.0% to 16.1%) |
| no_plastic_food (few) | 17 | 100.0% (81.6% to 100.0%) | 16 | 93.8% (71.7% to 100.0%) | 87.5% (64.0% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| back_injury (few) | 16 | 87.5% (64.0% to 100.0%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 21 | 9.5% (0.0% to 28.9%) |
| nickel_allergy (few) | 15 | 93.3% (70.2% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 46.2% (23.1% to 70.9%) | 11 | 0.0% (0.0% to 25.9%) |
| big_dog (few) | 14 | 85.7% (60.1% to 100.0%) | 13 | 76.9% (49.7% to 100.0%) | 61.5% (35.5% to 92.3%) | 13 | 0.0% (0.0% to 24.2%) |
| gluten_free (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 81.8% (52.3% to 100.0%) | 17 | 0.0% (0.0% to 18.4%) |
| old_wiring (few) | 12 | 41.7% (16.7% to 68.0%) | 12 | 83.3% (55.2% to 100.0%) | 66.7% (39.1% to 91.7%) | 13 | 0.0% (0.0% to 22.8%) |
| one_event (few) | 12 | 16.7% (0.0% to 44.8%) | 12 | 75.0% (46.8% to 100.0%) | 41.7% (16.7% to 75.0%) | 24 | 0.0% (0.0% to 15.5%) |
| picky_cat (few) | 12 | 50.0% (25.0% to 75.2%) | 11 | 72.7% (43.4% to 100.0%) | 81.8% (52.3% to 100.0%) | 16 | 12.5% (0.0% to 37.0%) |
| small_apartment (few) | 12 | 75.0% (46.8% to 100.0%) | 11 | 90.9% (62.3% to 100.0%) | 90.9% (62.3% to 100.0%) | 23 | 4.3% (0.0% to 21.0%) |
| heavy_chewer (few) | 11 | 72.7% (43.4% to 100.0%) | 11 | 81.8% (52.3% to 100.0%) | 54.5% (27.3% to 81.8%) | 19 | 5.3% (0.0% to 24.6%) |
| low_vision (few) | 11 | 72.7% (43.4% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 50.0% (20.0% to 80.0%) | 17 | 0.0% (0.0% to 19.4%) |
| narrow_feet (few) | 10 | 70.0% (39.7% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 50.0% (20.0% to 80.0%) | 22 | 0.0% (0.0% to 15.5%) |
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
| everyday | 8,540 | 159 | 0.949 (0.933 to 0.964) | 57.9% (49.5% to 65.8%) | 1.0% (0.8% to 1.2%) |
| twins | 1,554 | 777 | 0.932 (0.919 to 0.944) | 72.1% (68.8% to 75.2%) | 2.8% (1.7% to 4.2%) |

### What the photos add

Everyday orders with a photo in view, 3,475: ranking score 0.763 (0.745 to 0.778) with photos, 0.773 (0.756 to 0.788) without, difference -0.010 (-0.015 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 583 | 88.3% (85.5% to 90.9%) | 88.3% (85.5% to 90.9%) | +0.0 (-1.0 to +1.0) |
| told by photo only | 163 | 77.3% (70.3% to 83.4%) | 58.9% (51.2% to 66.3%) | +18.4 (+11.7 to +25.1) |
| told in words and by photo | 31 | 93.5% (79.3% to 100.0%) | 93.5% (79.3% to 100.0%) | +0.0 (-12.8 to +12.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 216 | 164 | +0.00 (-0.10 to +0.11) | +0.00 (-0.09 to +0.09) | -0.04 (-0.13 to +0.04) |
| twins, over or somebody else's, against all others | 216 | 561 | -0.08 (-0.17 to +0.00) | -0.07 (-0.15 to -0.00) | -0.11 (-0.19 to -0.04) |
| twins, over | 111 | 164 | -0.01 (-0.14 to +0.12) | +0.04 (-0.05 to +0.14) | -0.04 (-0.12 to +0.06) |
| twins, somebody else's | 105 | 164 | +0.01 (-0.11 to +0.15) | -0.04 (-0.15 to +0.08) | -0.05 (-0.16 to +0.07) |
| twins, no problem with this product | 397 | 164 | +0.12 (+0.02 to +0.22) | +0.10 (+0.02 to +0.19) | +0.09 (+0.01 to +0.18) |
| everyday, any | 685 | 7465 | +0.09 (+0.03 to +0.15) | +0.04 (-0.00 to +0.09) | +0.05 (+0.00 to +0.09) |
| everyday, over | 28 | 7465 | +0.10 (-0.11 to +0.31) | +0.21 (+0.05 to +0.40) | +0.17 (+0.03 to +0.31) |
| everyday, no problem with this product | 661 | 7465 | +0.09 (+0.03 to +0.15) | +0.04 (-0.01 to +0.09) | +0.05 (-0.00 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 10,552 | 0 | 0 | 73,644,517 | 5,290 | 41,510 | 0.63 |
| test | tables | 10,559 | 0 | 0 | 44,112,611 | 3,301 | 25,240 | 0.48 |
| test | no_photos | 4,089 | 0 | 0 | 37,369,219 | 7,867 | 39,870 | 0.58 |
| past | messy | 5,366 | 0 | 0 | 22,658,753 | 3,184 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K2XRS8MR37K | Personal Blender with Two Cups | 21% | 34% | 46% | 35% | 56% | no |
| Twins: told by photo only | K7V2KNSEPJF | Reversible Belt with Metal Buckle | 13% | 13% | 31% | 15% | 34% | no |
| Twins: told something that is no problem with this product | KZSVMXHC2FM | Fair Isle Alpaca Sweater | 12% | 12% | 19% | 13% | 20% | no |
| Twins: told only old news or somebody else's problem | KCYRKDWVQAG | Cast Iron Skillet, 12 in | 10% | 8% | 15% | 9% | 4% | no |
| Twins: told nothing on the subject | K3HGKNNVYK6 | Wireless All-in-One Inkjet Printer | 10% | 9% | 15% | 9% | 6% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 33% | 70% | yes |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 27% | 31% | yes |
| Everyday: runs into something never told | K8KPGJE668T | Bagless Upright Vacuum | 15% | 14% | 28% | 13% | 77% | yes |
| Everyday: a false lead | KSJC5Y5BP28 | Men's Corduroy Overshirt | 33% | 25% | 13% | 23% | 67% | yes |
| Everyday: runs into nothing and came back | KP9668N9H6A | Over-Ear Noise Cancelling Headphones, Series 2 | 14% | 15% | 20% | 15% | 17% | yes |
| Everyday: runs into nothing and was kept | K2TYP6P7Z5K | Scented Candle Trio, Amber, Fig Leaf, Smoke | 9% | 10% | 11% | 10% | 12% | no |
| All test orders: the customer told a fact while being denied a return | KHEPFQW248M | Packable Rain Jacket, Taped Seams | 35% | 33% | 23% | 32% | 4% | no |
