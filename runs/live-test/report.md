# Report: live-test

> **PROVISIONAL: 12,023 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 6,180 of 9,410 past orders.**

Made 2027-01-01 04:27 UTC from 12,023 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.083 (-0.090 to -0.077), n = 10,255 of 3,880 customers<br>What M1 can show is limited: 192 of these orders (1.9% (1.6% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.015) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.084 (-0.091 to -0.077), n = 10,255 of 3,880 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 10,255 of 3,880 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.005 to +0.004). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.029 to -0.020), n = 10,255 of 3,880 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.7% (82.9% to 88.3%), n = 700<br>Google minus GBM, hard twins: right twins +6.9 (+3.4 to +10.2) points, n = 700<br>Hard pairs whose other customer told of something harmless here, 457: Google 83.8% (80.1% to 86.9%), GBM 77.7% (73.6% to 81.4%).<br>Hard pairs whose other customer told of something over, and said so, 120: Google 90.8% (84.3% to 95.8%), GBM 81.7% (73.8% to 87.6%).<br>Of these, an agent answered that it does not stand in the way, 62: Google 88.7% (78.5% to 95.2%), GBM 74.2% (62.1% to 83.9%).<br>Of these, an agent did not answer that it does not stand in the way, 58: Google 93.1% (83.6% to 98.3%), GBM 89.7% (79.2% to 96.5%).<br>Hard pairs whose other customer told of somebody else's problem, 123: Google 87.8% (80.8% to 93.5%), GBM 80.5% (72.6% to 87.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (3.0 to 3.5) points, n = 10,255 of 3,880 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+3.0 to +3.5) points, n = 10,255 of 3,880 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.3% (70.0% to 85.8%), n = 120<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 60.8% (51.7% to 69.2%), n = 120<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.5 (+9.9 to +25.0) points, n = 120<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 120 pairs: 78.3% (70.0% to 85.8%) with photos, 60.8% (51.7% to 69.2%) without. The photos move Google from the wrong customer to the right one in 23 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 81 pairs remain without the 39 in which a customer's words describe another view than the picture: 77.8% (67.6% to 86.4%) with photos, 58.0% (46.9% to 68.2%) without. The photos move Google from the wrong customer to the right one in 17 pairs and from the right one to the wrong one in 1.<br>All 130 hard pairs told by photo only: 79.2% (71.5% to 86.2%) with photos, 62.3% (53.7% to 70.2%) without. The photos move Google from the wrong customer to the right one in 24 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 53.8% (45.3% to 62.2%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.001 (-0.103 to 0.104), n = 184 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 10,255 of 3,880 customers<br>The gain is too small to matter. |

## Everyday orders: 10,255, of 3,880 customers

Orders of one customer are alike, so they tell as much as 6,119 independent orders would about the true odds, and as 9,129 about what came back.

14.1% (13.3% to 14.8%) came back. Saying that of every order would give a log loss of 0.406 (0.393 to 0.419).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.822 to 0.838) | 0.744 (0.731 to 0.759) | 0.358 (0.345 to 0.369) | 0.3 (0.2 to 0.6) | +0.2 (+0.0 to +0.5) |
| GBM | 0.839 (0.832 to 0.847) | 0.749 (0.736 to 0.763) | 0.355 (0.343 to 0.367) | 0.5 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google | 0.756 (0.745 to 0.767) | 0.724 (0.710 to 0.739) | 0.375 (0.363 to 0.386) | 3.3 (3.0 to 3.5) | +3.3 (+3.0 to +3.5) |
| GBM + Google | 0.839 (0.831 to 0.847) | 0.749 (0.736 to 0.763) | 0.355 (0.343 to 0.367) | 0.5 (0.3 to 0.7) | +0.0 (-0.2 to +0.2) |
| GBM, same formula without Google | 0.839 (0.832 to 0.847) | 0.749 (0.736 to 0.763) | 0.355 (0.343 to 0.367) | 0.4 (0.3 to 0.7) | -0.0 (-0.2 to +0.2) |
| GBM, tables only | 0.840 (0.832 to 0.848) | 0.747 (0.734 to 0.761) | 0.356 (0.344 to 0.368) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| GBM told the facts by hand | 0.841 (0.833 to 0.848) | 0.752 (0.739 to 0.766) | 0.354 (0.342 to 0.365) | 0.4 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google, tables only | 0.781 (0.771 to 0.790) | 0.727 (0.713 to 0.742) | 0.366 (0.354 to 0.378) | 1.1 (0.9 to 1.4) | +1.0 (+0.7 to +1.3) |
| Average of GBM and Google | 0.814 (0.804 to 0.823) | 0.741 (0.727 to 0.755) | 0.360 (0.348 to 0.371) | 1.7 (1.4 to 1.9) | +1.7 (+1.4 to +1.9) |
| The product's past return rate | 0.768 (0.758 to 0.779) | 0.720 (0.706 to 0.733) | 0.368 (0.356 to 0.381) | 0.2 (0.2 to 0.6) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.796 to 0.822) | 0.316 (0.304 to 0.328) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.012 to -0.007) | -0.005 (-0.008 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.074 (+0.067 to +0.081) | +0.021 (+0.013 to +0.027) | -0.018 (-0.022 to -0.013) |
| Regression minus GBM + Google | -0.009 (-0.011 to -0.006) | -0.005 (-0.008 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.083 (+0.077 to +0.090) | +0.025 (+0.018 to +0.032) | -0.020 (-0.024 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.083 (-0.089 to -0.077) | -0.025 (-0.031 to -0.019) | +0.020 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.2% to 16.6%) | 28.4% (27.5% to 29.3%) | 46.9% (45.9% to 47.8%) |
| GBM | 16.6% (15.8% to 17.3%) | 29.0% (28.1% to 30.0%) | 47.8% (46.9% to 48.8%) |
| Google | 14.4% (13.6% to 15.1%) | 26.2% (25.2% to 27.2%) | 44.1% (43.0% to 45.1%) |
| GBM + Google | 16.7% (16.0% to 17.5%) | 29.1% (28.1% to 30.1%) | 47.9% (46.9% to 48.8%) |
| GBM, same formula without Google | 16.6% (15.8% to 17.3%) | 29.0% (28.1% to 30.0%) | 47.8% (46.9% to 48.8%) |
| GBM, tables only | 16.3% (15.6% to 17.0%) | 28.7% (27.8% to 29.6%) | 47.3% (46.4% to 48.3%) |
| GBM told the facts by hand | 16.8% (16.1% to 17.6%) | 29.2% (28.3% to 30.2%) | 48.0% (47.1% to 49.0%) |
| Google, tables only | 15.1% (14.4% to 15.8%) | 26.8% (25.8% to 27.7%) | 44.7% (43.7% to 45.8%) |
| Average of GBM and Google | 16.1% (15.3% to 16.8%) | 27.8% (27.0% to 28.8%) | 46.5% (45.5% to 47.6%) |
| The product's past return rate | 13.2% (12.5% to 13.9%) | 24.6% (23.7% to 25.5%) | 43.3% (42.3% to 44.3%) |
| True odds (the ceiling) | 25.2% (24.7% to 25.7%) | 39.4% (38.7% to 40.1%) | 56.8% (56.2% to 57.6%) |

## Twin orders: 1,768, of 1,768 customers

25.4% (23.5% to 27.3%) came back. Saying that of every order would give a log loss of 0.567 (0.546 to 0.587).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.545 (0.515 to 0.573) | 0.645 (0.617 to 0.673) | 0.572 (0.539 to 0.605) | 8.5 (8.0 to 9.1) | -8.5 (-9.0 to -7.9) |
| GBM | 0.678 (0.655 to 0.700) | 0.686 (0.659 to 0.714) | 0.540 (0.511 to 0.571) | 6.8 (6.2 to 7.3) | -6.8 (-7.3 to -6.2) |
| Google | 0.659 (0.634 to 0.682) | 0.666 (0.637 to 0.695) | 0.607 (0.580 to 0.634) | 8.7 (8.0 to 9.8) | +8.6 (+7.6 to +9.7) |
| GBM + Google | 0.719 (0.697 to 0.739) | 0.697 (0.670 to 0.724) | 0.530 (0.502 to 0.559) | 5.8 (5.2 to 6.3) | -5.8 (-6.3 to -5.2) |
| GBM, same formula without Google | 0.678 (0.655 to 0.700) | 0.686 (0.659 to 0.714) | 0.541 (0.511 to 0.572) | 7.0 (6.5 to 7.5) | -7.0 (-7.5 to -6.5) |
| GBM, tables only | 0.552 (0.521 to 0.580) | 0.642 (0.615 to 0.669) | 0.575 (0.542 to 0.608) | 8.8 (8.3 to 9.3) | -8.8 (-9.3 to -8.3) |
| GBM told the facts by hand | 0.802 (0.785 to 0.817) | 0.728 (0.701 to 0.756) | 0.504 (0.480 to 0.529) | 1.6 (1.1 to 2.2) | -1.6 (-2.1 to -1.0) |
| Google, tables only | 0.535 (0.504 to 0.565) | 0.637 (0.609 to 0.663) | 0.573 (0.542 to 0.605) | 7.2 (6.7 to 7.8) | -6.7 (-7.3 to -6.1) |
| Average of GBM and Google | 0.713 (0.690 to 0.734) | 0.688 (0.659 to 0.715) | 0.526 (0.504 to 0.550) | 2.7 (2.1 to 3.4) | +0.9 (+0.3 to +1.6) |
| The product's past return rate | 0.497 (0.466 to 0.525) | 0.627 (0.600 to 0.654) | 0.580 (0.547 to 0.613) | 8.9 (8.4 to 9.4) | -8.9 (-9.4 to -8.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.785 (0.760 to 0.810) | 0.465 (0.439 to 0.490) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.133 (-0.148 to -0.120) | -0.041 (-0.054 to -0.028) | +0.032 (+0.025 to +0.039) |
| Regression minus Google | -0.114 (-0.145 to -0.084) | -0.022 (-0.052 to +0.007) | -0.035 (-0.067 to -0.003) |
| Regression minus GBM + Google | -0.174 (-0.191 to -0.159) | -0.052 (-0.067 to -0.037) | +0.042 (+0.033 to +0.051) |
| GBM minus Google | +0.020 (-0.007 to +0.047) | +0.019 (-0.006 to +0.045) | -0.066 (-0.096 to -0.039) |
| GBM minus GBM + Google | -0.041 (-0.047 to -0.036) | -0.011 (-0.016 to -0.006) | +0.010 (+0.007 to +0.014) |
| Google minus GBM + Google | -0.060 (-0.084 to -0.037) | -0.030 (-0.052 to -0.009) | +0.077 (+0.051 to +0.103) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.7% (8.0% to 9.8%) | 17.7% (16.4% to 18.8%) | 31.5% (30.1% to 33.0%) |
| GBM | 10.1% (9.3% to 10.9%) | 19.8% (18.6% to 21.1%) | 36.4% (34.9% to 37.7%) |
| Google | 8.4% (7.6% to 9.1%) | 17.2% (16.2% to 18.3%) | 32.2% (30.8% to 33.5%) |
| GBM + Google | 10.8% (10.0% to 11.6%) | 20.2% (19.1% to 21.3%) | 37.3% (35.9% to 38.4%) |
| GBM, same formula without Google | 10.1% (9.3% to 10.9%) | 19.8% (18.6% to 21.1%) | 36.4% (34.9% to 37.7%) |
| GBM, tables only | 8.7% (7.9% to 9.6%) | 17.4% (16.1% to 18.6%) | 32.0% (30.5% to 33.6%) |
| GBM told the facts by hand | 11.8% (11.1% to 12.4%) | 22.9% (21.9% to 23.8%) | 40.1% (38.9% to 41.3%) |
| Google, tables only | 8.5% (7.7% to 9.5%) | 17.4% (16.1% to 18.5%) | 32.2% (30.7% to 33.6%) |
| Average of GBM and Google | 11.2% (10.4% to 11.9%) | 19.7% (18.7% to 20.8%) | 34.6% (33.2% to 35.9%) |
| The product's past return rate | 8.6% (8.1% to 9.2%) | 16.6% (15.8% to 17.4%) | 30.3% (29.2% to 31.4%) |
| True odds (the ceiling) | 14.7% (14.2% to 15.1%) | 26.7% (26.0% to 27.4%) | 46.4% (45.4% to 47.3%) |

## Twins: 884 pairs, 700 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 700 | All pairs, 884 | The other customer told something that is no problem with this product, 457 | The other customer told only of something that is over, and said so, 120 | The other customer told only of somebody else's problem, 123 | The other customer told nothing on the subject, 184 |
|---|---|---|---|---|---|---|
| Regression | 54.3% (50.6% to 57.9%) | 51.2% (47.9% to 54.5%) | 53.2% (48.6% to 57.7%) | 56.7% (47.7% to 65.2%) | 56.1% (47.3% to 64.5%) | 39.7% (32.6% to 46.9%) |
| GBM | 78.9% (75.7% to 81.7%) | 74.8% (71.8% to 77.5%) | 77.7% (73.6% to 81.6%) | 81.7% (73.8% to 87.6%) | 80.5% (72.6% to 87.0%) | 59.2% (52.0% to 66.3%) |
| Google | 85.7% (82.9% to 88.3%) | 85.4% (82.9% to 87.7%) | 83.8% (80.2% to 86.9%) | 90.8% (84.3% to 95.8%) | 87.8% (80.8% to 92.7%) | 84.2% (78.3% to 89.1%) |
| GBM + Google | 85.7% (82.9% to 88.1%) | 83.4% (80.8% to 85.7%) | 84.7% (81.1% to 88.0%) | 86.7% (79.4% to 92.5%) | 88.6% (81.8% to 94.3%) | 74.5% (67.4% to 81.0%) |
| GBM, same formula without Google | 78.9% (75.7% to 81.7%) | 74.8% (71.8% to 77.5%) | 77.7% (73.6% to 81.6%) | 81.7% (73.8% to 87.6%) | 80.5% (72.6% to 87.0%) | 59.2% (52.0% to 66.3%) |
| GBM, tables only | 54.3% (50.4% to 57.9%) | 50.7% (47.4% to 54.0%) | 51.6% (47.1% to 56.2%) | 60.8% (51.9% to 69.2%) | 57.7% (48.8% to 66.7%) | 37.0% (30.3% to 44.1%) |
| GBM told the facts by hand | 94.1% (92.2% to 95.9%) | 93.9% (92.1% to 95.4%) | 97.2% (95.2% to 98.5%) | 78.3% (70.2% to 85.0%) | 98.4% (94.3% to 100.0%) | 92.9% (88.3% to 96.2%) |
| Google, tables only | 55.3% (51.3% to 59.0%) | 52.5% (49.2% to 55.8%) | 52.3% (47.7% to 56.9%) | 64.2% (55.3% to 72.5%) | 57.7% (48.8% to 66.1%) | 41.9% (35.0% to 49.5%) |
| Average of GBM and Google | 87.7% (85.1% to 90.0%) | 86.8% (84.4% to 88.9%) | 86.0% (82.5% to 88.9%) | 91.7% (85.3% to 96.7%) | 90.2% (83.7% to 95.1%) | 83.2% (77.1% to 88.1%) |
| The product's past return rate | 50.0% (46.3% to 53.7%) | 50.0% (46.7% to 53.3%) | 50.0% (45.4% to 54.6%) | 50.0% (41.2% to 58.8%) | 50.0% (41.3% to 58.7%) | 50.0% (42.9% to 57.1%) |
| True odds (the ceiling) | 97.9% (96.5% to 98.9%) | 98.0% (96.8% to 98.9%) | 98.2% (96.6% to 99.3%) | 99.2% (95.4% to 100.0%) | 95.1% (89.8% to 98.4%) | 98.4% (95.3% to 100.0%) |
| Google, no photos | 82.4% (79.4% to 85.3%) | 81.6% (78.9% to 84.0%) | 80.1% (76.1% to 83.6%) | 89.2% (82.3% to 94.2%) | 84.5% (77.1% to 90.3%) | 78.3% (71.7% to 84.2%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.4% to 53.8%) | 50.1% (46.8% to 53.4%) |
| More returns refused | 49.9% (46.2% to 53.6%) | 50.0% (46.7% to 53.3%) |
| More text by the customer | 51.1% (47.4% to 54.8%) | 50.5% (47.2% to 53.8%) |
| More conversations | 49.8% (46.1% to 53.5%) | 49.7% (46.4% to 52.9%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 192 | 0.70 (0.59 to 0.79) | 0.73 (0.62 to 0.81) | 0.34 (0.19 to 0.48) | 0.73 (0.62 to 0.81) |
| Runs into something told in words only | 163 | 0.69 (0.56 to 0.79) | 0.70 (0.58 to 0.80) | 0.28 (0.12 to 0.43) | 0.70 (0.58 to 0.80) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 25 | 0.71 (0.40 to 0.88) | 0.76 (0.49 to 0.92) | 0.65 (0.34 to 0.82) | 0.81 (0.58 to 0.94) |
| Runs into something never told | 270 | 0.75 (0.68 to 0.81) | 0.76 (0.70 to 0.81) | 0.71 (0.63 to 0.77) | 0.76 (0.70 to 0.82) |
| Runs into nothing | 9,793 | 0.83 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 864 | 0.85 (0.82 to 0.87) | 0.85 (0.82 to 0.87) | 0.72 (0.68 to 0.76) | 0.84 (0.81 to 0.87) |
| Last contact by email | 3,650 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| Last contact by chat | 2,543 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by phone | 4,062 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.78) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,744 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.77) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 2,762 | 0.83 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.85) |
| 4 to 7 conversations | 2,940 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,809 | 0.87 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 2,083 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.85 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 46 | 0.68 (0.44 to 0.82) | 0.75 (0.53 to 0.87) | 0.58 (0.29 to 0.74) | 0.75 (0.53 to 0.87) |
| Never denied a return | 8,172 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,111 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 16 | 0.56 (-0.01 to 0.88) | 0.71 (0.23 to 0.95) | 0.82 (0.51 to 0.98) | 0.74 (0.32 to 0.96) |
| No approved return left unsent | 8,144 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.75 (0.74 to 0.77) | 0.84 (0.83 to 0.84) |
| Customer for less than a year | 1,300 | 0.76 (0.73 to 0.79) | 0.77 (0.74 to 0.80) | 0.71 (0.68 to 0.74) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 8,955 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.86) |
| On sale for less than 3 months | 616 | 0.70 (0.65 to 0.74) | 0.73 (0.69 to 0.77) | 0.61 (0.55 to 0.66) | 0.73 (0.68 to 0.77) |
| On sale for 3 months or more | 9,639 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 6,294 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.76) | 0.83 (0.82 to 0.84) |
| At least one photo | 3,961 | 0.85 (0.83 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 817 | 75.0% (71.9% to 77.9%) | 668 | 87.0% (84.2% to 89.5%) | 81.4% (78.3% to 84.3%) |
| told by photo only | 185 | 44.9% (37.8% to 52.1%) | 181 | 77.9% (71.3% to 84.5%) | 49.2% (42.0% to 56.4%) |
| told in words and by photo | 59 | 78.0% (65.9% to 88.3%) | 35 | 94.3% (81.4% to 100.0%) | 80.0% (64.1% to 91.4%) |
| never told | 263 | 1.9% (0.4% to 4.4%) | 0 | - | - |
| told less than 3 months ago | 74 | 68.9% (57.5% to 78.7%) | 40 | 95.0% (83.5% to 100.0%) | 80.0% (65.2% to 92.5%) |
| told 3 to 12 months ago | 240 | 72.5% (66.3% to 77.9%) | 199 | 88.9% (83.8% to 93.0%) | 71.9% (64.8% to 77.9%) |
| told 1 to 2 years ago | 234 | 69.7% (63.5% to 75.6%) | 199 | 84.9% (79.3% to 89.5%) | 80.9% (74.9% to 86.4%) |
| told more than 2 years ago | 513 | 69.0% (64.8% to 73.4%) | 446 | 83.2% (79.4% to 86.6%) | 72.9% (68.6% to 76.8%) |
| told by email | 414 | 67.4% (62.7% to 72.0%) | 357 | 84.3% (80.2% to 87.7%) | 70.6% (65.7% to 75.3%) |
| told by chat | 295 | 65.8% (59.9% to 71.5%) | 237 | 84.4% (79.2% to 89.0%) | 72.2% (66.1% to 78.1%) |
| told by phone | 352 | 76.4% (71.7% to 81.0%) | 290 | 87.6% (83.3% to 91.4%) | 82.1% (77.2% to 86.2%) |
| told no fact while being denied a return | 1,005 | 69.7% (66.7% to 72.6%) | 835 | 85.8% (83.2% to 88.0%) | 74.6% (71.5% to 77.6%) |
| told a fact while being denied a return | 56 | 75.0% (62.3% to 85.7%) | 49 | 79.6% (66.4% to 89.8%) | 77.5% (64.1% to 87.8%) |
| told no fact about a return approved but never sent | 1,044 | 70.1% (67.1% to 72.9%) | 871 | 85.9% (83.4% to 88.3%) | 74.6% (71.6% to 77.5%) |
| told a fact about a return approved but never sent (few) | 17 | 58.8% (35.2% to 83.3%) | 13 | 53.8% (23.1% to 76.9%) | 84.6% (57.8% to 100.0%) |
| 1 conversation | 173 | 74.6% (67.5% to 80.8%) | 154 | 87.7% (81.5% to 92.9%) | 79.9% (72.9% to 86.4%) |
| 2 or 3 conversations | 339 | 72.9% (67.8% to 77.3%) | 307 | 83.4% (78.8% to 87.3%) | 72.3% (67.1% to 77.2%) |
| 4 to 7 conversations | 333 | 68.2% (62.8% to 73.0%) | 275 | 86.6% (82.0% to 90.5%) | 78.2% (72.9% to 83.3%) |
| 8 or more conversations | 216 | 64.3% (57.4% to 71.0%) | 148 | 85.1% (78.5% to 90.5%) | 68.2% (60.4% to 76.3%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 83 | 8.4% (2.4% to 16.4%) | 46 | 67.4% (53.0% to 80.4%) | 87.0% (74.3% to 95.7%) | 177 | 1.1% (0.0% to 6.1%) |
| petite | 70 | 61.4% (49.5% to 73.0%) | 51 | 86.3% (74.3% to 94.1%) | 68.6% (55.0% to 80.4%) | 89 | 9.0% (3.5% to 16.8%) |
| tall | 68 | 63.2% (50.0% to 74.7%) | 44 | 79.5% (65.5% to 90.9%) | 75.0% (60.6% to 86.4%) | 57 | 1.8% (0.0% to 9.3%) |
| iphone_home | 56 | 78.6% (66.2% to 89.3%) | 50 | 86.0% (73.8% to 96.0%) | 96.0% (86.5% to 100.0%) | 88 | 1.1% (0.0% to 6.2%) |
| hates_synthetics | 48 | 75.0% (61.1% to 86.3%) | 40 | 90.0% (77.0% to 97.5%) | 85.0% (70.9% to 95.0%) | 119 | 4.2% (0.9% to 9.5%) |
| android_home | 47 | 83.0% (69.9% to 93.6%) | 42 | 92.9% (81.0% to 100.0%) | 97.6% (87.7% to 100.0%) | 64 | 0.0% (0.0% to 5.9%) |
| hates_assembly | 47 | 55.3% (40.4% to 68.6%) | 46 | 76.1% (62.1% to 87.0%) | 69.6% (55.2% to 82.6%) | 19 | 0.0% (0.0% to 16.8%) |
| wide_feet | 44 | 100.0% (91.6% to 100.0%) | 33 | 90.9% (76.4% to 100.0%) | 60.6% (43.7% to 75.8%) | 49 | 8.2% (0.0% to 19.3%) |
| wool_itch | 43 | 93.0% (81.4% to 100.0%) | 32 | 93.8% (79.8% to 100.0%) | 59.4% (40.6% to 75.0%) | 92 | 1.1% (0.0% to 5.9%) |
| no_apps | 37 | 94.6% (82.3% to 100.0%) | 37 | 100.0% (90.6% to 100.0%) | 97.3% (86.2% to 100.0%) | 26 | 3.9% (0.0% to 18.9%) |
| tiny_counter | 35 | 60.0% (42.9% to 74.5%) | 33 | 72.7% (54.5% to 87.9%) | 66.7% (48.5% to 81.8%) | 39 | 2.6% (0.0% to 13.2%) |
| partner_vetoes | 31 | 29.0% (14.7% to 46.8%) | 22 | 90.9% (72.2% to 100.0%) | 77.3% (56.6% to 95.5%) | 65 | 0.0% (0.0% to 6.4%) |
| between_sizes | 30 | 63.3% (45.5% to 80.0%) | 26 | 76.9% (58.0% to 92.3%) | 73.1% (53.8% to 88.5%) | 90 | 12.2% (5.6% to 21.2%) |
| vegan (few) | 29 | 93.1% (78.0% to 100.0%) | 19 | 100.0% (83.2% to 100.0%) | 100.0% (83.2% to 100.0%) | 49 | 8.2% (2.0% to 19.2%) |
| sleeps_hot (few) | 26 | 96.2% (81.1% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 75.0% (54.2% to 91.7%) | 15 | 6.7% (0.0% to 29.8%) |
| small_hands (few) | 26 | 76.9% (58.0% to 92.3%) | 25 | 88.0% (70.0% to 100.0%) | 64.0% (44.5% to 84.0%) | 12 | 0.0% (0.0% to 24.2%) |
| helps_parent (few) | 25 | 12.0% (0.0% to 30.0%) | 23 | 56.5% (36.8% to 74.4%) | 56.5% (34.8% to 74.4%) | 52 | 1.9% (0.0% to 10.1%) |
| induction_hob (few) | 25 | 100.0% (86.7% to 100.0%) | 24 | 100.0% (86.2% to 100.0%) | 62.5% (41.7% to 83.3%) | 34 | 0.0% (0.0% to 10.4%) |
| low_sugar (few) | 25 | 88.0% (70.0% to 100.0%) | 20 | 100.0% (83.9% to 100.0%) | 70.0% (48.1% to 90.0%) | 27 | 0.0% (0.0% to 13.8%) |
| no_drilling (few) | 25 | 100.0% (86.7% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 78.3% (58.1% to 95.7%) | 26 | 0.0% (0.0% to 12.9%) |
| fragrance_sensitive (few) | 21 | 95.2% (77.3% to 100.0%) | 17 | 100.0% (81.6% to 100.0%) | 64.7% (41.2% to 88.2%) | 23 | 0.0% (0.0% to 16.1%) |
| no_outdoor_space (few) | 18 | 100.0% (82.4% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| no_plastic_food (few) | 18 | 100.0% (82.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 88.2% (65.7% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| back_injury (few) | 17 | 88.2% (65.7% to 100.0%) | 16 | 81.2% (57.0% to 100.0%) | 56.2% (31.2% to 76.9%) | 23 | 8.7% (0.0% to 26.9%) |
| nickel_allergy (few) | 17 | 94.1% (73.0% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (30.1% to 80.0%) | 13 | 0.0% (0.0% to 22.8%) |
| big_dog (few) | 15 | 86.7% (62.1% to 100.0%) | 14 | 71.4% (42.9% to 92.9%) | 64.3% (35.7% to 85.7%) | 19 | 0.0% (0.0% to 18.4%) |
| low_vision (few) | 15 | 73.3% (48.0% to 93.3%) | 14 | 78.6% (52.4% to 100.0%) | 57.1% (28.6% to 85.7%) | 21 | 0.0% (0.0% to 16.1%) |
| picky_cat (few) | 15 | 46.7% (20.0% to 73.3%) | 14 | 78.6% (52.4% to 100.0%) | 85.7% (60.1% to 100.0%) | 16 | 12.5% (0.0% to 37.0%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 20 | 0.0% (0.0% to 16.1%) |
| heavy_chewer (few) | 14 | 71.4% (42.9% to 92.9%) | 14 | 85.7% (60.1% to 100.0%) | 57.1% (28.6% to 85.7%) | 21 | 4.8% (0.0% to 22.7%) |
| old_wiring (few) | 13 | 38.5% (15.4% to 64.5%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 15 | 13.3% (0.0% to 37.9%) |
| small_apartment (few) | 13 | 76.9% (49.7% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 91.7% (64.6% to 100.0%) | 26 | 3.9% (0.0% to 18.9%) |
| one_event (few) | 12 | 16.7% (0.0% to 44.8%) | 12 | 75.0% (46.8% to 100.0%) | 41.7% (16.7% to 75.0%) | 27 | 0.0% (0.0% to 13.8%) |
| narrow_feet (few) | 11 | 72.7% (43.4% to 100.0%) | 11 | 81.8% (52.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 26 | 3.9% (0.0% to 18.9%) |
| noise_sensitive (few) | 9 | 77.8% | 8 | 87.5% | 62.5% | 17 | 0.0% (0.0% to 19.4%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 8 | 12.5% |
| mouthing_toddler (few) | 8 | 50.0% | 8 | 62.5% | 75.0% | 17 | 0.0% (0.0% to 21.5%) |
| big_head (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 4 | 0.0% |
| no_caffeine (few) | 6 | 83.3% | 5 | 60.0% | 80.0% | 7 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 8 | 37.5% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 11 | 0.0% (0.0% to 25.9%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 11 | 9.1% (0.0% to 37.7%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 8 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 9,733 | 177 | 0.939 (0.920 to 0.956) | 58.2% (50.2% to 65.9%) | 1.0% (0.8% to 1.3%) |
| twins | 1,768 | 884 | 0.930 (0.918 to 0.942) | 72.3% (69.2% to 75.1%) | 2.8% (1.8% to 4.1%) |

### What the photos add

Everyday orders with a photo in view, 3,961: ranking score 0.763 (0.747 to 0.779) with photos, 0.774 (0.759 to 0.789) without, difference -0.011 (-0.016 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 668 | 87.0% (84.2% to 89.5%) | 87.0% (84.2% to 89.5%) | +0.0 (-0.8 to +0.8) |
| told by photo only | 181 | 77.9% (71.3% to 84.0%) | 59.1% (51.8% to 66.3%) | +18.8 (+12.2 to +25.4) |
| told in words and by photo | 35 | 94.3% (81.4% to 100.0%) | 94.3% (81.4% to 100.0%) | +0.0 (-11.5 to +11.5) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 243 | 184 | -0.00 (-0.10 to +0.10) | -0.01 (-0.09 to +0.07) | -0.05 (-0.13 to +0.04) |
| twins, over or somebody else's, against all others | 243 | 641 | -0.09 (-0.16 to +0.00) | -0.08 (-0.15 to -0.01) | -0.11 (-0.18 to -0.05) |
| twins, over | 120 | 184 | -0.02 (-0.13 to +0.10) | +0.03 (-0.06 to +0.12) | -0.04 (-0.13 to +0.05) |
| twins, somebody else's | 123 | 184 | +0.02 (-0.10 to +0.14) | -0.04 (-0.14 to +0.05) | -0.05 (-0.14 to +0.06) |
| twins, no problem with this product | 457 | 184 | +0.11 (+0.01 to +0.21) | +0.09 (+0.02 to +0.17) | +0.08 (+0.01 to +0.16) |
| everyday, any | 801 | 8492 | +0.08 (+0.03 to +0.14) | +0.03 (-0.01 to +0.07) | +0.04 (-0.01 to +0.08) |
| everyday, over | 31 | 8492 | +0.17 (-0.04 to +0.39) | +0.24 (+0.10 to +0.41) | +0.19 (+0.07 to +0.33) |
| everyday, no problem with this product | 774 | 8492 | +0.08 (+0.03 to +0.14) | +0.03 (-0.01 to +0.07) | +0.03 (-0.01 to +0.08) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 12,024 | 0 | 0 | 83,869,834 | 5,315 | 41,510 | 0.63 |
| test | tables | 12,025 | 0 | 0 | 50,224,965 | 3,311 | 25,240 | 0.48 |
| test | no_photos | 4,670 | 0 | 0 | 42,633,355 | 7,861 | 39,870 | 0.58 |
| past | messy | 6,180 | 0 | 0 | 26,278,229 | 3,218 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KQ8AB7443BE | Indoor Herb Garden Kit with Grow Light | 24% | 21% | 46% | 23% | 46% | yes |
| Twins: told by photo only | K8NY24PBFSC | Solid Maple Kitchen Island | 18% | 20% | 31% | 20% | 75% | yes |
| Twins: told something that is no problem with this product | KZMWHS67HMC | Women's Tall Bootcut Jeans | 26% | 23% | 20% | 21% | 10% | no |
| Twins: told only old news or somebody else's problem | KTV9VXQK3B3 | Electric Standing Desk, 55 x 28 in | 13% | 12% | 15% | 12% | 4% | no |
| Twins: told nothing on the subject | KQTN2Q2F4B7 | Women's Running Shoes, Narrow Width | 25% | 23% | 15% | 21% | 6% | no |
| Everyday: runs into something told in words | K93GKA725SR | Women's Cotton Leggings, 2-Pack | 43% | 47% | 42% | 45% | 71% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 25% | 31% | yes |
| Everyday: runs into something never told | K6B87P5HHHX | Women's Pleated Midi Skirt, Elastic Waist | 23% | 25% | 26% | 24% | 61% | no |
| Everyday: a false lead | KZQMV6XTAYY | Women's Half-Zip Fleece Pullover | 24% | 19% | 13% | 18% | 24% | no |
| Everyday: runs into nothing and came back | K8BSCPMBPNM | Men's Corduroy Overshirt | 16% | 16% | 20% | 16% | 6% | yes |
| Everyday: runs into nothing and was kept | K2Y4K7WA5GS | Building Bricks Bucket, 600 Pieces | 12% | 10% | 11% | 10% | 10% | no |
| All test orders: the customer told a fact while being denied a return | K2BCCSEFXJW | Women's Faux Leather Biker Jacket | 17% | 15% | 26% | 15% | 7% | no |
