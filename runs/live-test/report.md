# Report: live-test

> **PROVISIONAL: 15,546 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 7,967 of 9,410 past orders.**

Made 2027-01-02 09:14 UTC from 15,546 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.087 to -0.074), n = 13,238 of 4,286 customers<br>What M1 can show is limited: 257 of these orders (1.9% (1.7% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.011 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.087 to -0.074), n = 13,238 of 4,286 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 13,238 of 4,286 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.002). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.028 to -0.019), n = 13,238 of 4,286 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 84.7% (82.3% to 87.0%), n = 917<br>Google minus GBM, hard twins: right twins +7.1 (+4.0 to +10.2) points, n = 917<br>Hard pairs whose other customer told of something harmless here, 593: Google 82.5% (79.2% to 85.3%), GBM 75.2% (71.6% to 78.6%).<br>Hard pairs whose other customer told of something over, and said so, 160: Google 90.0% (84.4% to 94.4%), GBM 81.9% (75.2% to 88.1%).<br>Of these, an agent answered that it does not stand in the way, 82: Google 87.8% (79.0% to 93.9%), GBM 75.6% (65.3% to 84.2%).<br>Of these, an agent did not answer that it does not stand in the way, 78: Google 92.3% (84.2% to 97.4%), GBM 88.5% (79.5% to 94.9%).<br>Hard pairs whose other customer told of somebody else's problem, 164: Google 87.8% (81.9% to 92.7%), GBM 82.3% (75.8% to 87.8%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.1 to 3.6) points, n = 13,238 of 4,286 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.1 to +3.6) points, n = 13,238 of 4,286 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 74.4% (67.0% to 80.8%), n = 156<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 57.7% (49.9% to 65.4%), n = 156<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +16.7 (+10.2 to +23.1) points, n = 156<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 156 pairs: 74.4% (67.0% to 80.8%) with photos, 57.7% (49.9% to 65.4%) without. The photos move Google from the wrong customer to the right one in 28 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 108 pairs remain without the 48 in which a customer's words describe another view than the picture: 75.9% (67.1% to 83.3%) with photos, 57.4% (48.0% to 66.7%) without. The photos move Google from the wrong customer to the right one in 21 pairs and from the right one to the wrong one in 1.<br>All 170 hard pairs told by photo only: 75.3% (68.3% to 81.8%) with photos, 58.2% (50.6% to 65.9%) without. The photos move Google from the wrong customer to the right one in 31 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.1% (46.6% to 61.4%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.027 (-0.060 to 0.112), n = 237 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 13,238 of 4,286 customers<br>The gain is too small to matter. |

## Everyday orders: 13,238, of 4,286 customers

Orders of one customer are alike, so they tell as much as 6,966 independent orders would about the true odds, and as 11,336 about what came back.

14.0% (13.3% to 14.6%) came back. Saying that of every order would give a log loss of 0.404 (0.393 to 0.416).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.829 (0.821 to 0.837) | 0.745 (0.733 to 0.757) | 0.356 (0.346 to 0.367) | 0.4 (0.2 to 0.6) | +0.3 (+0.1 to +0.6) |
| GBM | 0.838 (0.830 to 0.845) | 0.750 (0.738 to 0.762) | 0.354 (0.344 to 0.365) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.4) |
| Google | 0.757 (0.747 to 0.767) | 0.724 (0.711 to 0.736) | 0.374 (0.364 to 0.385) | 3.4 (3.1 to 3.6) | +3.4 (+3.1 to +3.6) |
| GBM + Google | 0.837 (0.829 to 0.844) | 0.750 (0.738 to 0.762) | 0.354 (0.344 to 0.365) | 0.4 (0.3 to 0.7) | -0.1 (-0.4 to +0.1) |
| GBM, same formula without Google | 0.838 (0.830 to 0.845) | 0.750 (0.738 to 0.762) | 0.354 (0.344 to 0.366) | 0.4 (0.3 to 0.6) | -0.1 (-0.4 to +0.1) |
| GBM, tables only | 0.838 (0.830 to 0.845) | 0.748 (0.736 to 0.760) | 0.355 (0.345 to 0.366) | 0.4 (0.3 to 0.7) | +0.3 (+0.1 to +0.6) |
| GBM told the facts by hand | 0.839 (0.832 to 0.847) | 0.753 (0.741 to 0.764) | 0.353 (0.342 to 0.364) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google, tables only | 0.781 (0.771 to 0.790) | 0.728 (0.715 to 0.740) | 0.365 (0.354 to 0.377) | 1.2 (1.0 to 1.4) | +1.1 (+0.9 to +1.4) |
| Average of GBM and Google | 0.814 (0.805 to 0.822) | 0.742 (0.730 to 0.754) | 0.359 (0.349 to 0.370) | 1.8 (1.6 to 2.0) | +1.8 (+1.6 to +2.0) |
| The product's past return rate | 0.766 (0.757 to 0.776) | 0.722 (0.709 to 0.734) | 0.366 (0.355 to 0.377) | 0.3 (0.2 to 0.5) | +0.1 (-0.1 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.799 to 0.821) | 0.314 (0.303 to 0.325) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.011 to -0.006) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.072 (+0.066 to +0.078) | +0.021 (+0.015 to +0.028) | -0.018 (-0.021 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.010 to -0.005) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.081 (+0.074 to +0.087) | +0.026 (+0.020 to +0.032) | -0.020 (-0.023 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | -0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.080 (-0.086 to -0.074) | -0.026 (-0.031 to -0.021) | +0.020 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (15.2% to 16.5%) | 28.2% (27.4% to 29.0%) | 46.5% (45.6% to 47.3%) |
| GBM | 16.5% (15.9% to 17.2%) | 28.7% (27.9% to 29.5%) | 47.3% (46.4% to 48.1%) |
| Google | 14.3% (13.7% to 14.9%) | 25.9% (25.1% to 26.8%) | 43.9% (42.9% to 44.8%) |
| GBM + Google | 16.6% (16.0% to 17.2%) | 28.7% (27.9% to 29.5%) | 47.3% (46.5% to 48.2%) |
| GBM, same formula without Google | 16.5% (15.9% to 17.2%) | 28.7% (27.9% to 29.5%) | 47.3% (46.4% to 48.1%) |
| GBM, tables only | 16.2% (15.5% to 16.8%) | 28.4% (27.6% to 29.2%) | 46.8% (45.9% to 47.7%) |
| GBM told the facts by hand | 16.9% (16.3% to 17.5%) | 29.0% (28.2% to 29.8%) | 47.5% (46.7% to 48.4%) |
| Google, tables only | 14.8% (14.2% to 15.5%) | 26.5% (25.6% to 27.2%) | 44.3% (43.4% to 45.2%) |
| Average of GBM and Google | 15.9% (15.3% to 16.6%) | 27.8% (27.0% to 28.6%) | 46.2% (45.3% to 47.1%) |
| The product's past return rate | 13.0% (12.4% to 13.7%) | 24.1% (23.3% to 24.9%) | 42.8% (41.9% to 43.7%) |
| True odds (the ceiling) | 25.0% (24.6% to 25.5%) | 39.0% (38.4% to 39.7%) | 56.6% (55.9% to 57.2%) |

## Twin orders: 2,308, of 2,308 customers

25.6% (23.9% to 27.3%) came back. Saying that of every order would give a log loss of 0.568 (0.551 to 0.587).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.533 (0.506 to 0.557) | 0.643 (0.619 to 0.668) | 0.577 (0.548 to 0.607) | 8.6 (8.2 to 9.2) | -8.6 (-9.0 to -8.1) |
| GBM | 0.667 (0.646 to 0.688) | 0.681 (0.656 to 0.706) | 0.546 (0.519 to 0.573) | 6.9 (6.4 to 7.3) | -6.9 (-7.3 to -6.4) |
| Google | 0.654 (0.633 to 0.675) | 0.664 (0.639 to 0.689) | 0.610 (0.585 to 0.634) | 8.8 (8.2 to 9.7) | +8.5 (+7.6 to +9.4) |
| GBM + Google | 0.713 (0.694 to 0.732) | 0.694 (0.669 to 0.718) | 0.535 (0.510 to 0.561) | 6.1 (5.7 to 6.5) | -6.1 (-6.5 to -5.7) |
| GBM, same formula without Google | 0.667 (0.646 to 0.688) | 0.681 (0.656 to 0.706) | 0.548 (0.521 to 0.576) | 7.4 (6.9 to 7.8) | -7.4 (-7.8 to -6.9) |
| GBM, tables only | 0.538 (0.511 to 0.563) | 0.639 (0.615 to 0.666) | 0.580 (0.551 to 0.611) | 8.9 (8.5 to 9.4) | -8.9 (-9.3 to -8.5) |
| GBM told the facts by hand | 0.793 (0.778 to 0.808) | 0.722 (0.698 to 0.746) | 0.509 (0.487 to 0.531) | 1.7 (1.3 to 2.2) | -1.7 (-2.1 to -1.2) |
| Google, tables only | 0.519 (0.491 to 0.545) | 0.633 (0.608 to 0.659) | 0.581 (0.552 to 0.610) | 7.6 (7.1 to 8.2) | -6.9 (-7.4 to -6.4) |
| Average of GBM and Google | 0.705 (0.686 to 0.725) | 0.682 (0.658 to 0.707) | 0.531 (0.509 to 0.552) | 2.9 (2.4 to 3.5) | +0.8 (+0.2 to +1.4) |
| The product's past return rate | 0.488 (0.460 to 0.513) | 0.624 (0.599 to 0.649) | 0.586 (0.557 to 0.617) | 9.1 (8.6 to 9.5) | -9.1 (-9.5 to -8.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.781 (0.759 to 0.803) | 0.469 (0.446 to 0.491) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.134 (-0.148 to -0.122) | -0.038 (-0.050 to -0.027) | +0.031 (+0.025 to +0.037) |
| Regression minus Google | -0.121 (-0.149 to -0.093) | -0.021 (-0.046 to +0.003) | -0.033 (-0.061 to -0.004) |
| Regression minus GBM + Google | -0.180 (-0.196 to -0.166) | -0.051 (-0.064 to -0.037) | +0.042 (+0.034 to +0.049) |
| GBM minus Google | +0.013 (-0.010 to +0.036) | +0.017 (-0.005 to +0.039) | -0.064 (-0.090 to -0.037) |
| GBM minus GBM + Google | -0.046 (-0.051 to -0.041) | -0.013 (-0.018 to -0.008) | +0.011 (+0.008 to +0.013) |
| Google minus GBM + Google | -0.059 (-0.079 to -0.040) | -0.030 (-0.048 to -0.012) | +0.075 (+0.051 to +0.098) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.6% (8.0% to 9.7%) | 17.4% (16.3% to 18.4%) | 31.2% (30.0% to 32.5%) |
| GBM | 10.2% (9.4% to 10.9%) | 19.6% (18.6% to 20.6%) | 35.8% (34.4% to 36.8%) |
| Google | 8.5% (7.8% to 9.1%) | 17.0% (16.1% to 17.9%) | 31.8% (30.7% to 33.1%) |
| GBM + Google | 10.8% (10.0% to 11.5%) | 20.1% (19.1% to 21.1%) | 36.6% (35.4% to 37.8%) |
| GBM, same formula without Google | 10.2% (9.4% to 10.9%) | 19.6% (18.6% to 20.6%) | 35.8% (34.4% to 36.8%) |
| GBM, tables only | 8.7% (8.0% to 9.5%) | 17.0% (16.0% to 18.1%) | 31.7% (30.3% to 32.9%) |
| GBM told the facts by hand | 11.9% (11.2% to 12.4%) | 22.6% (21.7% to 23.4%) | 39.7% (38.6% to 40.8%) |
| Google, tables only | 8.4% (7.7% to 9.3%) | 16.8% (15.8% to 17.9%) | 31.7% (30.4% to 32.9%) |
| Average of GBM and Google | 10.9% (10.3% to 11.6%) | 19.5% (18.7% to 20.6%) | 34.0% (33.0% to 35.2%) |
| The product's past return rate | 8.7% (8.2% to 9.2%) | 16.6% (15.9% to 17.3%) | 30.1% (29.2% to 31.2%) |
| True odds (the ceiling) | 14.6% (14.2% to 14.9%) | 26.5% (25.9% to 27.1%) | 46.1% (45.2% to 46.9%) |

## Twins: 1,154 pairs, 917 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 917 | All pairs, 1,154 | The other customer told something that is no problem with this product, 593 | The other customer told only of something that is over, and said so, 160 | The other customer told only of somebody else's problem, 164 | The other customer told nothing on the subject, 237 |
|---|---|---|---|---|---|---|
| Regression | 52.6% (49.3% to 56.0%) | 50.2% (47.3% to 53.0%) | 50.8% (46.7% to 54.8%) | 53.8% (46.0% to 61.3%) | 57.9% (50.3% to 65.3%) | 40.9% (34.6% to 47.3%) |
| GBM | 77.6% (74.8% to 80.3%) | 74.4% (71.7% to 76.8%) | 75.2% (71.6% to 78.5%) | 81.9% (75.2% to 88.1%) | 82.3% (75.8% to 87.8%) | 61.6% (55.3% to 67.6%) |
| Google | 84.7% (82.3% to 87.0%) | 84.9% (82.7% to 87.0%) | 82.5% (79.2% to 85.5%) | 90.0% (84.4% to 94.4%) | 87.8% (81.9% to 92.7%) | 85.7% (80.6% to 89.9%) |
| GBM + Google | 85.6% (83.2% to 87.9%) | 84.0% (81.7% to 86.0%) | 83.6% (80.5% to 86.5%) | 88.8% (82.9% to 93.8%) | 89.6% (84.0% to 93.9%) | 77.6% (71.9% to 82.5%) |
| GBM, same formula without Google | 77.6% (74.8% to 80.3%) | 74.4% (71.7% to 76.8%) | 75.2% (71.6% to 78.5%) | 81.9% (75.2% to 88.1%) | 82.3% (75.8% to 87.8%) | 61.6% (55.3% to 67.6%) |
| GBM, tables only | 53.0% (49.8% to 56.3%) | 50.0% (47.1% to 52.9%) | 49.9% (45.9% to 54.0%) | 56.9% (49.1% to 64.4%) | 60.4% (52.7% to 67.7%) | 38.4% (32.4% to 44.7%) |
| GBM told the facts by hand | 93.7% (91.9% to 95.2%) | 93.8% (92.3% to 95.2%) | 96.6% (94.8% to 98.0%) | 78.1% (71.1% to 84.4%) | 98.2% (94.8% to 100.0%) | 94.5% (90.8% to 97.0%) |
| Google, tables only | 53.1% (49.8% to 56.4%) | 51.2% (48.3% to 54.1%) | 49.4% (45.4% to 53.6%) | 61.3% (53.5% to 68.8%) | 58.5% (50.6% to 65.9%) | 43.9% (37.5% to 50.6%) |
| Average of GBM and Google | 87.1% (84.8% to 89.3%) | 86.5% (84.4% to 88.4%) | 85.0% (81.9% to 87.7%) | 91.2% (85.9% to 95.6%) | 90.8% (85.5% to 95.1%) | 84.0% (78.8% to 88.2%) |
| The product's past return rate | 50.0% (46.8% to 53.2%) | 50.0% (47.1% to 52.9%) | 50.0% (46.0% to 54.0%) | 50.0% (42.3% to 57.7%) | 50.0% (42.4% to 57.6%) | 50.0% (43.7% to 56.3%) |
| True odds (the ceiling) | 98.2% (97.0% to 98.9%) | 98.3% (97.3% to 99.0%) | 98.5% (97.1% to 99.3%) | 99.4% (96.5% to 100.0%) | 95.7% (91.5% to 98.8%) | 98.7% (96.4% to 100.0%) |
| Google, no photos | 81.7% (79.0% to 84.1%) | 81.2% (78.8% to 83.4%) | 78.8% (75.3% to 82.0%) | 89.4% (83.6% to 94.4%) | 84.8% (78.5% to 89.6%) | 79.3% (73.7% to 84.4%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (46.9% to 53.4%) | 50.1% (47.2% to 53.0%) |
| More returns refused | 50.0% (46.8% to 53.2%) | 50.1% (47.2% to 53.0%) |
| More text by the customer | 50.0% (46.7% to 53.3%) | 49.9% (46.8% to 52.8%) |
| More conversations | 49.2% (46.0% to 52.5%) | 49.2% (46.3% to 52.1%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 257 | 0.68 (0.59 to 0.76) | 0.71 (0.63 to 0.78) | 0.35 (0.22 to 0.47) | 0.72 (0.64 to 0.79) |
| Runs into something told in words only | 207 | 0.69 (0.59 to 0.78) | 0.70 (0.60 to 0.79) | 0.29 (0.16 to 0.43) | 0.71 (0.62 to 0.80) |
| Runs into something told by photo only (few) | 11 | 0.54 (-0.11 to 0.81) | 0.68 (0.11 to 0.85) | 0.27 (-0.50 to 0.83) | 0.63 (0.01 to 0.84) |
| Runs into something told in words and by photo | 39 | 0.65 (0.42 to 0.82) | 0.72 (0.52 to 0.86) | 0.54 (0.28 to 0.70) | 0.74 (0.55 to 0.86) |
| Runs into something never told | 336 | 0.74 (0.68 to 0.79) | 0.74 (0.68 to 0.80) | 0.68 (0.60 to 0.74) | 0.74 (0.68 to 0.80) |
| Runs into nothing | 12,645 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 1,102 | 0.86 (0.83 to 0.88) | 0.86 (0.83 to 0.88) | 0.73 (0.70 to 0.76) | 0.85 (0.83 to 0.87) |
| Last contact by email | 4,689 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Last contact by chat | 3,267 | 0.83 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by phone | 5,282 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| 1 conversation | 2,279 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 3,542 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,823 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 3,594 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.88) | 0.77 (0.76 to 0.79) | 0.87 (0.86 to 0.88) |
| Was denied a return before | 2,657 | 0.84 (0.82 to 0.86) | 0.84 (0.83 to 0.86) | 0.74 (0.72 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return | 56 | 0.67 (0.48 to 0.80) | 0.77 (0.60 to 0.87) | 0.56 (0.28 to 0.73) | 0.77 (0.60 to 0.87) |
| Never denied a return | 10,581 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.84) |
| Had an approved return that was never sent | 2,717 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.76 to 0.79) | 0.85 (0.83 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 25 | 0.74 (0.33 to 0.93) | 0.79 (0.45 to 0.94) | 0.79 (0.43 to 0.95) | 0.80 (0.48 to 0.96) |
| No approved return left unsent | 10,521 | 0.83 (0.82 to 0.84) | 0.83 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.83 to 0.84) |
| Customer for less than a year | 1,690 | 0.76 (0.74 to 0.79) | 0.77 (0.74 to 0.79) | 0.72 (0.68 to 0.74) | 0.77 (0.74 to 0.79) |
| Customer for a year or more | 11,548 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 809 | 0.69 (0.65 to 0.73) | 0.72 (0.68 to 0.76) | 0.60 (0.56 to 0.65) | 0.71 (0.67 to 0.75) |
| On sale for 3 months or more | 12,429 | 0.84 (0.83 to 0.84) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 8,137 | 0.82 (0.81 to 0.83) | 0.82 (0.81 to 0.83) | 0.75 (0.74 to 0.76) | 0.82 (0.81 to 0.83) |
| At least one photo | 5,101 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.77 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 1,064 | 74.6% (71.8% to 77.3%) | 874 | 87.1% (84.7% to 89.2%) | 81.1% (78.4% to 83.8%) |
| told by photo only | 246 | 45.1% (38.6% to 51.4%) | 236 | 75.4% (69.5% to 80.9%) | 47.9% (41.5% to 54.2%) |
| told in words and by photo | 82 | 81.7% (72.0% to 89.7%) | 44 | 93.2% (81.8% to 100.0%) | 81.8% (68.0% to 93.2%) |
| never told | 326 | 1.5% (0.3% to 3.5%) | 0 | - | - |
| told less than 3 months ago | 102 | 64.7% (55.0% to 74.5%) | 56 | 89.3% (78.5% to 96.4%) | 75.0% (62.3% to 85.7%) |
| told 3 to 12 months ago | 311 | 71.7% (66.0% to 76.8%) | 255 | 88.2% (83.7% to 91.8%) | 74.1% (68.4% to 79.2%) |
| told 1 to 2 years ago | 305 | 70.2% (64.8% to 75.3%) | 258 | 84.1% (79.1% to 88.4%) | 77.9% (72.5% to 83.0%) |
| told more than 2 years ago | 674 | 69.6% (66.0% to 73.0%) | 585 | 83.4% (80.2% to 86.5%) | 72.8% (69.1% to 76.3%) |
| told by email | 567 | 67.5% (63.5% to 71.6%) | 480 | 84.2% (80.6% to 87.5%) | 71.0% (66.8% to 75.0%) |
| told by chat | 375 | 66.9% (61.8% to 71.7%) | 306 | 83.3% (78.8% to 87.6%) | 71.9% (66.6% to 77.1%) |
| told by phone | 450 | 75.1% (70.8% to 79.2%) | 368 | 87.2% (83.4% to 90.5%) | 80.7% (76.4% to 84.8%) |
| told no fact while being denied a return | 1,320 | 69.5% (66.9% to 72.0%) | 1,094 | 85.4% (83.2% to 87.4%) | 74.3% (71.6% to 77.0%) |
| told a fact while being denied a return | 72 | 75.0% (63.8% to 84.5%) | 60 | 76.7% (64.6% to 86.7%) | 75.0% (62.8% to 85.0%) |
| told no fact about a return approved but never sent | 1,370 | 69.9% (67.4% to 72.4%) | 1,138 | 85.3% (83.2% to 87.3%) | 74.2% (71.6% to 76.9%) |
| told a fact about a return approved but never sent (few) | 22 | 63.6% (42.4% to 82.6%) | 16 | 56.2% (31.2% to 81.2%) | 81.2% (57.0% to 100.0%) |
| 1 conversation | 216 | 76.4% (70.2% to 81.9%) | 195 | 89.2% (84.1% to 93.3%) | 81.0% (74.9% to 86.7%) |
| 2 or 3 conversations | 451 | 72.3% (67.9% to 76.4%) | 403 | 82.6% (78.6% to 86.1%) | 73.5% (68.7% to 77.9%) |
| 4 to 7 conversations | 439 | 67.4% (62.8% to 71.8%) | 365 | 85.8% (81.8% to 89.3%) | 75.6% (71.0% to 80.0%) |
| 8 or more conversations | 286 | 64.7% (58.6% to 70.8%) | 191 | 83.8% (77.9% to 89.0%) | 67.0% (60.1% to 73.8%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 113 | 8.0% (3.4% to 14.5%) | 59 | 62.7% (49.1% to 74.6%) | 83.0% (71.5% to 91.5%) | 215 | 0.9% (0.0% to 5.1%) |
| tall | 88 | 63.6% (52.7% to 73.6%) | 54 | 79.6% (67.1% to 88.9%) | 74.1% (61.1% to 85.2%) | 72 | 2.8% (0.0% to 9.6%) |
| petite | 84 | 64.3% (53.5% to 74.4%) | 61 | 83.6% (72.4% to 91.8%) | 65.6% (53.0% to 77.0%) | 128 | 7.8% (3.3% to 13.8%) |
| iphone_home | 73 | 80.8% (70.3% to 89.0%) | 64 | 89.1% (79.1% to 95.3%) | 95.3% (87.1% to 100.0%) | 120 | 0.8% (0.0% to 4.6%) |
| android_home | 68 | 86.8% (76.7% to 94.1%) | 62 | 91.9% (82.5% to 96.8%) | 96.8% (89.0% to 100.0%) | 80 | 0.0% (0.0% to 4.8%) |
| hates_assembly | 66 | 51.5% (39.7% to 63.6%) | 64 | 73.4% (61.5% to 84.4%) | 67.2% (54.7% to 78.1%) | 25 | 0.0% (0.0% to 13.3%) |
| hates_synthetics | 61 | 75.4% (63.3% to 86.4%) | 51 | 88.2% (76.6% to 96.1%) | 84.3% (72.0% to 94.1%) | 150 | 3.3% (0.7% to 7.6%) |
| wide_feet | 54 | 100.0% (93.0% to 100.0%) | 40 | 90.0% (77.0% to 97.5%) | 60.0% (44.6% to 75.0%) | 59 | 11.9% (3.7% to 22.5%) |
| no_apps | 53 | 92.5% (82.1% to 98.1%) | 53 | 96.2% (87.2% to 100.0%) | 96.2% (87.2% to 100.0%) | 39 | 2.6% (0.0% to 13.2%) |
| wool_itch | 53 | 94.3% (84.6% to 100.0%) | 38 | 94.7% (82.7% to 100.0%) | 55.3% (39.5% to 71.0%) | 108 | 1.8% (0.0% to 6.5%) |
| tiny_counter | 47 | 63.8% (49.5% to 76.6%) | 45 | 75.6% (61.3% to 86.7%) | 66.7% (52.1% to 80.0%) | 53 | 1.9% (0.0% to 9.9%) |
| partner_vetoes | 46 | 19.6% (8.3% to 33.6%) | 32 | 87.5% (71.9% to 96.9%) | 81.2% (64.7% to 93.8%) | 91 | 0.0% (0.0% to 4.8%) |
| vegan | 39 | 94.9% (83.1% to 100.0%) | 22 | 95.5% (78.2% to 100.0%) | 100.0% (85.1% to 100.0%) | 69 | 5.8% (1.4% to 14.0%) |
| helps_parent | 37 | 8.1% (0.0% to 21.3%) | 35 | 60.0% (42.9% to 77.1%) | 54.3% (37.1% to 71.4%) | 69 | 1.5% (0.0% to 7.8%) |
| between_sizes | 36 | 63.9% (47.2% to 77.8%) | 32 | 71.9% (54.6% to 87.5%) | 71.9% (54.6% to 87.5%) | 109 | 11.9% (5.7% to 20.5%) |
| induction_hob | 36 | 100.0% (90.4% to 100.0%) | 34 | 100.0% (89.8% to 100.0%) | 61.8% (44.1% to 76.5%) | 48 | 2.1% (0.0% to 10.9%) |
| sleeps_hot | 36 | 97.2% (85.8% to 100.0%) | 34 | 91.2% (77.0% to 100.0%) | 79.4% (63.2% to 91.2%) | 23 | 8.7% (0.0% to 26.8%) |
| no_drilling | 34 | 100.0% (89.8% to 100.0%) | 32 | 96.9% (84.3% to 100.0%) | 78.1% (61.3% to 90.6%) | 46 | 0.0% (0.0% to 7.7%) |
| small_hands | 34 | 73.5% (56.9% to 88.2%) | 33 | 87.9% (72.7% to 97.0%) | 63.6% (45.5% to 78.8%) | 12 | 0.0% (0.0% to 24.2%) |
| low_sugar | 31 | 90.3% (75.1% to 100.0%) | 25 | 100.0% (86.7% to 100.0%) | 72.0% (52.4% to 92.0%) | 31 | 0.0% (0.0% to 12.9%) |
| fragrance_sensitive (few) | 27 | 96.3% (81.7% to 100.0%) | 22 | 100.0% (85.1% to 100.0%) | 63.6% (40.9% to 81.8%) | 31 | 0.0% (0.0% to 12.5%) |
| big_dog (few) | 24 | 91.7% (74.1% to 100.0%) | 20 | 80.0% (58.4% to 95.0%) | 65.0% (43.3% to 85.0%) | 26 | 0.0% (0.0% to 14.3%) |
| no_outdoor_space (few) | 23 | 100.0% (85.7% to 100.0%) | 19 | 94.7% (75.4% to 100.0%) | 84.2% (62.4% to 100.0%) | 33 | 0.0% (0.0% to 10.4%) |
| no_plastic_food (few) | 23 | 100.0% (85.7% to 100.0%) | 22 | 90.9% (72.2% to 100.0%) | 90.9% (72.2% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| back_injury (few) | 22 | 90.9% (72.2% to 100.0%) | 21 | 85.7% (65.4% to 100.0%) | 47.6% (28.3% to 67.6%) | 32 | 9.4% (0.0% to 24.3%) |
| heavy_chewer (few) | 21 | 76.2% (54.9% to 90.5%) | 21 | 90.5% (71.1% to 100.0%) | 61.9% (38.1% to 81.0%) | 25 | 4.0% (0.0% to 19.5%) |
| picky_cat (few) | 21 | 47.6% (28.3% to 67.6%) | 20 | 80.0% (58.4% to 95.0%) | 85.0% (64.0% to 100.0%) | 18 | 11.1% (0.0% to 33.5%) |
| nickel_allergy (few) | 19 | 94.7% (75.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 58.8% (35.3% to 82.3%) | 15 | 0.0% (0.0% to 20.4%) |
| low_vision (few) | 17 | 76.5% (52.7% to 94.1%) | 16 | 81.2% (56.2% to 100.0%) | 62.5% (37.5% to 87.5%) | 23 | 0.0% (0.0% to 14.9%) |
| narrow_feet (few) | 16 | 81.2% (56.2% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (26.7% to 80.0%) | 33 | 3.0% (0.0% to 15.3%) |
| one_event (few) | 16 | 12.5% (0.0% to 36.0%) | 16 | 75.0% (50.0% to 93.8%) | 37.5% (12.5% to 62.5%) | 36 | 2.8% (0.0% to 14.2%) |
| old_wiring (few) | 15 | 46.7% (20.0% to 73.3%) | 15 | 80.0% (54.8% to 100.0%) | 66.7% (40.0% to 93.3%) | 22 | 22.7% (4.5% to 43.4%) |
| small_apartment (few) | 15 | 80.0% (54.8% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 31 | 3.2% (0.0% to 16.2%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 25 | 0.0% (0.0% to 13.8%) |
| mouthing_toddler (few) | 10 | 60.0% (30.0% to 90.0%) | 10 | 50.0% (20.0% to 80.0%) | 80.0% (49.0% to 100.0%) | 22 | 4.5% (0.0% to 22.0%) |
| noise_sensitive (few) | 10 | 80.0% (49.0% to 100.0%) | 9 | 88.9% | 66.7% | 18 | 0.0% (0.0% to 18.4%) |
| weak_wifi (few) | 10 | 80.0% (49.0% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 80.0% (49.0% to 100.0%) | 15 | 6.7% (0.0% to 29.8%) |
| big_head (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 4 | 0.0% |
| no_caffeine (few) | 6 | 83.3% | 5 | 60.0% | 80.0% | 8 | 0.0% |
| narrow_stairs (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 12 | 25.0% (0.0% to 54.5%) |
| old_tv (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 13 | 0.0% (0.0% to 22.8%) |
| latex_allergy (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 5 | 40.0% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 12 | 16.7% (0.0% to 44.8%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 11 | 0.0% (0.0% to 25.9%) |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 12,565 | 238 | 0.938 (0.921 to 0.955) | 57.6% (50.6% to 64.5%) | 1.1% (0.9% to 1.3%) |
| twins | 2,308 | 1,154 | 0.925 (0.914 to 0.936) | 72.4% (69.7% to 74.9%) | 3.3% (2.3% to 4.5%) |

### What the photos add

Everyday orders with a photo in view, 5,101: ranking score 0.766 (0.750 to 0.780) with photos, 0.776 (0.761 to 0.790) without, difference -0.010 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 874 | 87.1% (84.7% to 89.2%) | 87.1% (84.7% to 89.2%) | +0.0 (-0.7 to +0.7) |
| told by photo only | 236 | 75.4% (69.5% to 80.9%) | 56.8% (50.4% to 63.1%) | +18.6 (+13.1 to +24.1) |
| told in words and by photo | 44 | 93.2% (81.8% to 100.0%) | 95.5% (84.9% to 100.0%) | -2.3 (-12.9 to +7.6) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 324 | 237 | +0.03 (-0.06 to +0.11) | -0.02 (-0.10 to +0.04) | -0.06 (-0.14 to +0.01) |
| twins, over or somebody else's, against all others | 324 | 830 | -0.08 (-0.15 to -0.01) | -0.09 (-0.14 to -0.03) | -0.12 (-0.18 to -0.07) |
| twins, over | 160 | 237 | -0.02 (-0.12 to +0.08) | -0.00 (-0.08 to +0.08) | -0.07 (-0.15 to +0.02) |
| twins, somebody else's | 164 | 237 | +0.07 (-0.05 to +0.18) | -0.05 (-0.14 to +0.04) | -0.05 (-0.15 to +0.03) |
| twins, no problem with this product | 593 | 237 | +0.14 (+0.06 to +0.23) | +0.09 (+0.02 to +0.16) | +0.08 (+0.01 to +0.16) |
| everyday, any | 1029 | 10972 | +0.08 (+0.04 to +0.13) | +0.03 (-0.00 to +0.07) | +0.04 (+0.00 to +0.07) |
| everyday, over | 44 | 10972 | +0.06 (-0.11 to +0.25) | +0.17 (+0.05 to +0.29) | +0.14 (+0.03 to +0.24) |
| everyday, no problem with this product | 989 | 10972 | +0.09 (+0.04 to +0.14) | +0.03 (-0.00 to +0.07) | +0.04 (+0.00 to +0.08) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 15,547 | 0 | 0 | 108,212,480 | 5,309 | 41,527 | 0.62 |
| test | tables | 15,552 | 0 | 0 | 64,780,665 | 3,306 | 25,240 | 0.48 |
| test | no_photos | 6,013 | 0 | 0 | 54,837,316 | 7,840 | 39,887 | 0.57 |
| past | messy | 7,967 | 0 | 0 | 33,893,092 | 3,200 | 29,529 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KHFC9HJ63VF | Stainless Steel Cookware Set, 10 Pieces | 12% | 17% | 46% | 17% | 38% | no |
| Twins: told by photo only | K7PGAV6M8M9 | Women's Tall Maxi Dress | 21% | 15% | 29% | 16% | 37% | no |
| Twins: told something that is no problem with this product | KHN3H8VNR2B | Women's Chunky Open-Front Cardigan | 13% | 13% | 19% | 13% | 11% | no |
| Twins: told only old news or somebody else's problem | KSZPGJ23BCE | GPS Multisport Watch 2, Heart Rate, 16 Day Battery | 19% | 14% | 15% | 13% | 9% | no |
| Twins: told nothing on the subject | KWCE5DM6BXS | Bluetooth Item Trackers for Android, 4-Pack | 13% | 11% | 15% | 11% | 6% | no |
| Everyday: runs into something told in words | K4M6RG9JAT5 | Men's Shawl Collar Tuxedo Jacket | 44% | 42% | 42% | 41% | 82% | no |
| Everyday: runs into something a photo showed | KSH3J3NEF6Y | Women's V-Neck Pullover Sweater | 33% | 39% | 43% | 37% | 69% | no |
| Everyday: runs into something never told | KC98FEVAWWE | Men's Waxed Cotton Field Jacket | 35% | 30% | 25% | 28% | 49% | yes |
| Everyday: a false lead | KVNA7HZHAV3 | Plastic Sports Bottles, 24 oz, 4-Pack | 13% | 14% | 13% | 13% | 23% | yes |
| Everyday: runs into nothing and came back | KERW9944KVM | Plastic Food Container Set, 40 Pieces | 17% | 21% | 20% | 20% | 14% | yes |
| Everyday: runs into nothing and was kept | KSKVR7T4GTZ | 14K Gold Pendant Necklace, 18 in Chain | 10% | 9% | 11% | 9% | 6% | no |
| All test orders: the customer told a fact while being denied a return | K54D94FAGZ4 | Women's Tall Bootcut Jeans | 31% | 32% | 28% | 30% | 19% | yes |
