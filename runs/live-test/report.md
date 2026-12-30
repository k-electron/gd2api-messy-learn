# Report: live-test

> **PROVISIONAL: 5,794 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 2,974 of 9,410 past orders.**

Made 2026-12-30 09:22 UTC from 5,794 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.093 to -0.073), n = 4,926 of 2,658 customers<br>What M1 can show is limited: 92 of these orders (1.9% (1.5% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.009 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.092 to -0.072), n = 4,926 of 2,658 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 4,926 of 2,658 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.009 to +0.008). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.032 to -0.018), n = 4,926 of 2,658 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.6% (82.7% to 90.3%), n = 351<br>Google minus GBM, hard twins: right twins +8.6 (+3.4 to +13.7) points, n = 351<br>Hard pairs whose other customer told of something harmless here, 230: Google 83.9% (78.6% to 88.7%), GBM 77.0% (71.1% to 82.6%).<br>Hard pairs whose other customer told of something over, and said so, 61: Google 96.7% (88.8% to 100.0%), GBM 78.7% (66.9% to 88.5%).<br>Of these, an agent answered that it does not stand in the way, 34: Google 94.1% (80.9% to 100.0%), GBM 70.6% (52.9% to 85.3%).<br>Of these, an agent did not answer that it does not stand in the way (few), 27: Google 100.0% (87.5% to 100.0%), GBM 88.9% (71.9% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 60: Google 86.7% (75.8% to 95.0%), GBM 81.7% (70.1% to 90.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (2.9 to 3.7) points, n = 4,926 of 2,658 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+2.9 to +3.7) points, n = 4,926 of 2,658 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.8% (66.0% to 88.5%), n = 52<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 67.3% (53.8% to 80.8%), n = 52<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +11.5 (+1.3 to +23.1) points, n = 52<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 52 pairs: 78.8% (66.0% to 88.5%) with photos, 67.3% (53.8% to 80.8%) without. The photos move Google from the wrong customer to the right one in 7 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 31 pairs remain without the 21 in which a customer's words describe another view than the picture: 77.4% (60.2% to 90.3%) with photos, 64.5% (46.9% to 80.7%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>All 58 hard pairs told by photo only: 81.0% (69.2% to 89.7%) with photos, 70.7% (58.0% to 82.8%) without. The photos move Google from the wrong customer to the right one in 7 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.2% (42.4% to 67.2%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.038 (-0.179 to 0.107), n = 83 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.002 to +0.003), n = 4,926 of 2,658 customers<br>The gain is too small to matter. |

## Everyday orders: 4,926, of 2,658 customers

Orders of one customer are alike, so they tell as much as 3,661 independent orders would about the true odds, and as 4,691 about what came back.

13.8% (12.8% to 14.8%) came back. Saying that of every order would give a log loss of 0.402 (0.383 to 0.419).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.823 (0.811 to 0.834) | 0.744 (0.724 to 0.763) | 0.354 (0.338 to 0.370) | 0.3 (0.2 to 0.7) | +0.2 (-0.1 to +0.6) |
| GBM | 0.833 (0.822 to 0.844) | 0.747 (0.728 to 0.766) | 0.353 (0.337 to 0.369) | 0.4 (0.2 to 0.7) | +0.1 (-0.2 to +0.5) |
| Google | 0.751 (0.737 to 0.765) | 0.720 (0.699 to 0.740) | 0.373 (0.357 to 0.389) | 3.3 (2.9 to 3.7) | +3.3 (+2.9 to +3.7) |
| GBM + Google | 0.833 (0.821 to 0.843) | 0.747 (0.728 to 0.767) | 0.354 (0.337 to 0.370) | 1.0 (0.7 to 1.3) | -0.7 (-1.1 to -0.3) |
| GBM, same formula without Google | 0.833 (0.822 to 0.844) | 0.747 (0.728 to 0.766) | 0.353 (0.337 to 0.370) | 0.9 (0.6 to 1.3) | -0.8 (-1.1 to -0.4) |
| GBM, tables only | 0.833 (0.821 to 0.843) | 0.744 (0.725 to 0.763) | 0.355 (0.339 to 0.371) | 0.4 (0.3 to 0.8) | +0.2 (-0.1 to +0.6) |
| GBM told the facts by hand | 0.835 (0.824 to 0.846) | 0.751 (0.731 to 0.771) | 0.351 (0.334 to 0.367) | 0.4 (0.3 to 0.8) | +0.1 (-0.2 to +0.5) |
| Google, tables only | 0.776 (0.763 to 0.789) | 0.724 (0.704 to 0.744) | 0.364 (0.348 to 0.380) | 1.2 (0.9 to 1.6) | +1.0 (+0.6 to +1.4) |
| Average of GBM and Google | 0.808 (0.796 to 0.820) | 0.738 (0.718 to 0.758) | 0.358 (0.343 to 0.373) | 1.7 (1.4 to 2.1) | +1.7 (+1.4 to +2.1) |
| The product's past return rate | 0.760 (0.746 to 0.775) | 0.720 (0.699 to 0.740) | 0.364 (0.348 to 0.382) | 0.3 (0.2 to 0.7) | +0.1 (-0.4 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.806 (0.787 to 0.823) | 0.316 (0.300 to 0.333) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.014 to -0.007) | -0.004 (-0.007 to +0.000) | +0.001 (-0.000 to +0.003) |
| Regression minus Google | +0.072 (+0.062 to +0.082) | +0.023 (+0.012 to +0.034) | -0.019 (-0.025 to -0.013) |
| Regression minus GBM + Google | -0.010 (-0.013 to -0.006) | -0.004 (-0.008 to +0.001) | +0.001 (-0.001 to +0.003) |
| GBM minus Google | +0.082 (+0.073 to +0.093) | +0.027 (+0.017 to +0.037) | -0.020 (-0.026 to -0.014) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | -0.000 (-0.002 to +0.001) | -0.001 (-0.002 to +0.001) |
| Google minus GBM + Google | -0.082 (-0.092 to -0.072) | -0.027 (-0.037 to -0.017) | +0.019 (+0.014 to +0.026) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.5% (14.6% to 16.5%) | 28.0% (26.8% to 29.2%) | 46.0% (44.6% to 47.4%) |
| GBM | 16.2% (15.1% to 17.1%) | 28.8% (27.4% to 29.9%) | 47.0% (45.6% to 48.4%) |
| Google | 14.1% (13.2% to 15.2%) | 25.9% (24.7% to 27.2%) | 43.2% (41.8% to 44.8%) |
| GBM + Google | 16.3% (15.2% to 17.3%) | 28.7% (27.4% to 30.0%) | 47.3% (46.0% to 48.7%) |
| GBM, same formula without Google | 16.2% (15.1% to 17.1%) | 28.8% (27.4% to 29.9%) | 47.0% (45.6% to 48.4%) |
| GBM, tables only | 16.1% (14.9% to 17.0%) | 28.0% (26.8% to 29.3%) | 46.6% (45.2% to 48.0%) |
| GBM told the facts by hand | 16.7% (15.6% to 17.7%) | 28.8% (27.7% to 30.2%) | 47.3% (46.0% to 48.7%) |
| Google, tables only | 15.1% (14.1% to 16.0%) | 26.1% (24.8% to 27.4%) | 44.0% (42.8% to 45.6%) |
| Average of GBM and Google | 15.9% (14.8% to 16.9%) | 27.1% (25.9% to 28.5%) | 45.8% (44.5% to 47.4%) |
| The product's past return rate | 13.2% (12.2% to 14.4%) | 23.7% (22.5% to 25.0%) | 42.5% (41.0% to 44.0%) |
| True odds (the ceiling) | 25.1% (24.5% to 25.8%) | 39.3% (38.3% to 40.2%) | 56.6% (55.7% to 57.6%) |

## Twin orders: 868, of 868 customers

27.0% (24.4% to 29.6%) came back. Saying that of every order would give a log loss of 0.583 (0.558 to 0.609).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.509 (0.460 to 0.553) | 0.626 (0.586 to 0.666) | 0.602 (0.556 to 0.647) | 8.7 (8.0 to 9.4) | -8.7 (-9.4 to -7.9) |
| GBM | 0.649 (0.613 to 0.683) | 0.667 (0.627 to 0.706) | 0.570 (0.528 to 0.614) | 7.0 (6.3 to 7.8) | -7.0 (-7.8 to -6.3) |
| Google | 0.614 (0.577 to 0.650) | 0.670 (0.632 to 0.708) | 0.619 (0.582 to 0.658) | 9.7 (8.6 to 11.2) | +9.2 (+7.8 to +10.7) |
| GBM + Google | 0.688 (0.654 to 0.721) | 0.681 (0.641 to 0.720) | 0.564 (0.523 to 0.607) | 7.4 (6.8 to 8.2) | -7.4 (-8.2 to -6.8) |
| GBM, same formula without Google | 0.649 (0.613 to 0.683) | 0.667 (0.627 to 0.706) | 0.577 (0.534 to 0.622) | 8.5 (7.8 to 9.2) | -8.5 (-9.2 to -7.8) |
| GBM, tables only | 0.512 (0.464 to 0.555) | 0.619 (0.579 to 0.660) | 0.607 (0.560 to 0.654) | 9.1 (8.5 to 9.8) | -9.1 (-9.8 to -8.4) |
| GBM told the facts by hand | 0.785 (0.760 to 0.807) | 0.718 (0.680 to 0.756) | 0.526 (0.491 to 0.562) | 1.8 (1.2 to 2.6) | -1.8 (-2.5 to -1.0) |
| Google, tables only | 0.508 (0.459 to 0.553) | 0.625 (0.583 to 0.667) | 0.600 (0.554 to 0.646) | 7.2 (6.4 to 8.2) | -6.6 (-7.4 to -5.8) |
| Average of GBM and Google | 0.671 (0.637 to 0.704) | 0.686 (0.648 to 0.724) | 0.542 (0.511 to 0.575) | 3.2 (2.5 to 4.3) | +1.1 (+0.1 to +2.1) |
| The product's past return rate | 0.467 (0.422 to 0.512) | 0.599 (0.561 to 0.638) | 0.613 (0.567 to 0.661) | 8.9 (8.2 to 9.8) | -8.9 (-9.7 to -8.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.787 (0.752 to 0.820) | 0.477 (0.441 to 0.513) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.140 (-0.164 to -0.120) | -0.041 (-0.059 to -0.023) | +0.032 (+0.022 to +0.041) |
| Regression minus Google | -0.105 (-0.155 to -0.057) | -0.044 (-0.089 to -0.001) | -0.017 (-0.065 to +0.033) |
| Regression minus GBM + Google | -0.180 (-0.207 to -0.157) | -0.055 (-0.077 to -0.035) | +0.038 (+0.027 to +0.048) |
| GBM minus Google | +0.035 (-0.006 to +0.076) | -0.003 (-0.043 to +0.036) | -0.049 (-0.093 to -0.005) |
| GBM minus GBM + Google | -0.039 (-0.046 to -0.033) | -0.015 (-0.019 to -0.010) | +0.006 (+0.003 to +0.009) |
| Google minus GBM + Google | -0.074 (-0.114 to -0.035) | -0.011 (-0.048 to +0.026) | +0.054 (+0.011 to +0.097) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.3% (8.1% to 10.4%) | 17.4% (15.7% to 19.2%) | 29.8% (27.7% to 31.8%) |
| GBM | 10.2% (9.2% to 11.2%) | 20.2% (18.7% to 21.7%) | 34.6% (32.4% to 36.2%) |
| Google | 7.6% (6.4% to 8.6%) | 16.4% (14.9% to 18.0%) | 30.6% (28.6% to 32.6%) |
| GBM + Google | 10.9% (9.8% to 12.0%) | 20.2% (18.9% to 21.7%) | 35.4% (33.7% to 37.3%) |
| GBM, same formula without Google | 10.2% (9.2% to 11.2%) | 20.2% (18.7% to 21.7%) | 34.6% (32.4% to 36.2%) |
| GBM, tables only | 9.3% (8.3% to 10.5%) | 17.3% (15.3% to 19.0%) | 29.5% (27.6% to 31.9%) |
| GBM told the facts by hand | 11.3% (10.4% to 12.3%) | 22.1% (20.8% to 23.4%) | 38.7% (37.1% to 40.4%) |
| Google, tables only | 8.3% (6.9% to 9.6%) | 16.9% (15.1% to 18.5%) | 31.6% (29.4% to 33.5%) |
| Average of GBM and Google | 11.5% (10.2% to 12.3%) | 19.3% (17.7% to 20.7%) | 33.1% (31.3% to 35.1%) |
| The product's past return rate | 8.6% (7.9% to 9.5%) | 16.2% (15.0% to 17.2%) | 30.0% (28.2% to 31.4%) |
| True odds (the ceiling) | 14.3% (13.7% to 14.9%) | 26.0% (25.1% to 27.0%) | 45.3% (44.0% to 46.5%) |

## Twins: 434 pairs, 351 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 351 | All pairs, 434 | The other customer told something that is no problem with this product, 230 | The other customer told only of something that is over, and said so, 61 | The other customer told only of somebody else's problem, 60 | The other customer told nothing on the subject, 83 |
|---|---|---|---|---|---|---|
| Regression | 51.6% (46.4% to 56.8%) | 48.9% (44.2% to 53.7%) | 51.7% (45.2% to 58.1%) | 54.1% (41.0% to 67.2%) | 48.3% (36.2% to 61.7%) | 37.4% (27.7% to 48.2%) |
| GBM | 78.1% (73.4% to 82.1%) | 72.6% (68.2% to 76.7%) | 77.0% (70.9% to 82.2%) | 78.7% (66.9% to 88.5%) | 81.7% (70.1% to 91.7%) | 49.4% (38.6% to 60.2%) |
| Google | 86.6% (82.7% to 90.3%) | 85.2% (81.6% to 88.5%) | 83.9% (78.6% to 88.7%) | 96.7% (88.8% to 100.0%) | 86.7% (75.8% to 95.0%) | 79.5% (69.6% to 87.9%) |
| GBM + Google | 85.8% (81.7% to 89.2%) | 82.7% (78.9% to 86.2%) | 84.8% (79.6% to 89.6%) | 83.6% (72.4% to 91.8%) | 91.7% (81.9% to 98.3%) | 69.9% (59.3% to 79.5%) |
| GBM, same formula without Google | 78.1% (73.4% to 82.1%) | 72.6% (68.2% to 76.7%) | 77.0% (70.9% to 82.2%) | 78.7% (66.9% to 88.5%) | 81.7% (70.1% to 91.7%) | 49.4% (38.6% to 60.2%) |
| GBM, tables only | 53.3% (48.0% to 58.4%) | 49.5% (44.9% to 54.2%) | 51.3% (44.4% to 57.8%) | 57.4% (44.9% to 70.5%) | 56.7% (43.3% to 68.4%) | 33.7% (24.1% to 44.6%) |
| GBM told the facts by hand | 94.3% (91.4% to 96.6%) | 93.5% (90.8% to 95.6%) | 98.7% (96.2% to 100.0%) | 73.8% (60.7% to 85.2%) | 98.3% (91.1% to 100.0%) | 90.4% (82.1% to 96.4%) |
| Google, tables only | 56.7% (51.5% to 61.8%) | 52.8% (47.9% to 57.6%) | 51.7% (45.3% to 58.1%) | 70.5% (58.1% to 82.0%) | 61.7% (49.0% to 73.3%) | 36.1% (26.5% to 47.0%) |
| Average of GBM and Google | 88.6% (84.9% to 91.7%) | 86.4% (82.9% to 89.4%) | 86.5% (81.5% to 90.4%) | 95.1% (86.5% to 100.0%) | 90.0% (79.8% to 96.7%) | 77.1% (67.0% to 85.5%) |
| The product's past return rate | 50.0% (44.8% to 55.2%) | 50.0% (45.3% to 54.7%) | 50.0% (43.6% to 56.4%) | 50.0% (37.8% to 62.2%) | 50.0% (37.7% to 62.3%) | 50.0% (39.5% to 60.5%) |
| True odds (the ceiling) | 97.4% (95.2% to 98.9%) | 97.7% (95.8% to 99.1%) | 98.3% (95.6% to 99.6%) | 98.4% (91.3% to 100.0%) | 93.3% (84.1% to 98.3%) | 98.8% (93.5% to 100.0%) |
| Google, no photos | 84.6% (80.5% to 88.3%) | 82.0% (78.1% to 85.5%) | 81.3% (75.8% to 86.1%) | 95.1% (86.5% to 100.0%) | 86.7% (75.8% to 95.0%) | 71.1% (60.6% to 80.7%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (44.9% to 55.3%) | 50.2% (45.6% to 54.9%) |
| More returns refused | 49.9% (44.7% to 55.1%) | 50.0% (45.3% to 54.7%) |
| More text by the customer | 51.7% (46.4% to 56.9%) | 51.0% (46.4% to 56.1%) |
| More conversations | 51.3% (46.1% to 56.5%) | 49.4% (44.8% to 54.1%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 92 | 0.72 (0.57 to 0.82) | 0.75 (0.61 to 0.85) | 0.45 (0.25 to 0.62) | 0.76 (0.62 to 0.85) |
| Runs into something told in words only | 78 | 0.74 (0.59 to 0.84) | 0.76 (0.62 to 0.86) | 0.39 (0.17 to 0.60) | 0.76 (0.61 to 0.86) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 13 | 0.58 (-0.02 to 0.93) | 0.64 (0.06 to 0.95) | 0.68 (0.08 to 0.95) | 0.64 (0.08 to 0.96) |
| Runs into something never told | 125 | 0.73 (0.60 to 0.81) | 0.74 (0.62 to 0.82) | 0.71 (0.60 to 0.79) | 0.74 (0.62 to 0.82) |
| Runs into nothing | 4,709 | 0.83 (0.82 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 402 | 0.85 (0.81 to 0.88) | 0.85 (0.81 to 0.88) | 0.73 (0.67 to 0.79) | 0.85 (0.80 to 0.88) |
| Last contact by email | 1,752 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by chat | 1,211 | 0.80 (0.78 to 0.83) | 0.81 (0.79 to 0.84) | 0.73 (0.70 to 0.76) | 0.81 (0.79 to 0.84) |
| Last contact by phone | 1,963 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.73 to 0.78) | 0.85 (0.83 to 0.86) |
| 1 conversation | 841 | 0.78 (0.75 to 0.81) | 0.79 (0.76 to 0.82) | 0.75 (0.71 to 0.78) | 0.79 (0.76 to 0.82) |
| 2 or 3 conversations | 1,337 | 0.82 (0.79 to 0.84) | 0.82 (0.80 to 0.84) | 0.75 (0.72 to 0.78) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 1,400 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| 8 or more conversations | 1,348 | 0.86 (0.85 to 0.88) | 0.87 (0.85 to 0.89) | 0.77 (0.74 to 0.79) | 0.87 (0.85 to 0.89) |
| Was denied a return before | 970 | 0.84 (0.82 to 0.86) | 0.85 (0.82 to 0.87) | 0.74 (0.70 to 0.77) | 0.85 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 16 | 0.79 (0.44 to 0.94) | 0.82 (0.42 to 0.96) | 0.56 (-0.02 to 0.89) | 0.82 (0.45 to 0.97) |
| Never denied a return | 3,956 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,027 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.86) | 0.76 (0.73 to 0.79) | 0.84 (0.82 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 7 | 0.54 | 0.57 | 0.75 | 0.54 |
| No approved return left unsent | 3,899 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 616 | 0.76 (0.72 to 0.79) | 0.76 (0.72 to 0.80) | 0.69 (0.64 to 0.74) | 0.76 (0.72 to 0.80) |
| Customer for a year or more | 4,310 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 299 | 0.71 (0.65 to 0.77) | 0.75 (0.69 to 0.80) | 0.61 (0.53 to 0.68) | 0.75 (0.69 to 0.80) |
| On sale for 3 months or more | 4,627 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 3,037 | 0.81 (0.79 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.72 to 0.76) | 0.82 (0.81 to 0.84) |
| At least one photo | 1,889 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.85 (0.83 to 0.86) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 399 | 76.2% (71.7% to 80.5%) | 329 | 87.2% (83.2% to 90.9%) | 80.2% (75.6% to 84.5%) |
| told by photo only | 87 | 43.7% (33.3% to 54.1%) | 86 | 76.7% (66.8% to 86.1%) | 43.0% (32.6% to 53.6%) |
| told in words and by photo | 32 | 78.1% (61.1% to 90.9%) | 19 | 89.5% (68.6% to 100.0%) | 73.7% (51.2% to 94.7%) |
| never told | 121 | 3.3% (0.8% to 8.2%) | 0 | - | - |
| told less than 3 months ago | 44 | 65.9% (51.0% to 79.5%) | 22 | 100.0% (85.1% to 100.0%) | 81.8% (61.5% to 95.5%) |
| told 3 to 12 months ago | 114 | 74.6% (65.6% to 82.5%) | 95 | 87.4% (79.2% to 93.7%) | 70.5% (60.7% to 79.0%) |
| told 1 to 2 years ago | 121 | 70.2% (61.6% to 77.7%) | 103 | 85.4% (77.3% to 91.3%) | 80.6% (71.8% to 87.4%) |
| told more than 2 years ago | 239 | 70.3% (64.2% to 76.2%) | 214 | 82.7% (77.1% to 87.8%) | 68.7% (62.2% to 74.8%) |
| told by email | 208 | 67.3% (60.6% to 73.6%) | 182 | 83.0% (76.8% to 88.5%) | 68.7% (61.6% to 75.3%) |
| told by chat | 141 | 70.2% (62.0% to 77.3%) | 112 | 84.8% (77.0% to 91.1%) | 68.8% (59.7% to 77.7%) |
| told by phone | 169 | 75.7% (68.6% to 82.2%) | 140 | 88.6% (82.2% to 93.6%) | 80.7% (73.4% to 86.4%) |
| told no fact while being denied a return | 493 | 70.6% (66.4% to 74.8%) | 410 | 85.9% (82.2% to 89.3%) | 72.2% (67.7% to 76.6%) |
| told a fact while being denied a return (few) | 25 | 76.0% (56.6% to 92.0%) | 24 | 75.0% (54.2% to 91.7%) | 79.2% (59.5% to 91.7%) |
| told no fact about a return approved but never sent | 510 | 71.0% (66.9% to 75.2%) | 430 | 85.4% (81.7% to 88.8%) | 72.6% (68.1% to 76.7%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 80 | 71.2% (60.5% to 81.2%) | 70 | 85.7% (75.7% to 92.9%) | 74.3% (63.0% to 84.3%) |
| 2 or 3 conversations | 171 | 74.3% (67.2% to 80.7%) | 157 | 84.1% (77.5% to 89.8%) | 70.1% (62.5% to 77.1%) |
| 4 to 7 conversations | 163 | 70.5% (63.1% to 77.4%) | 135 | 86.7% (79.9% to 92.6%) | 80.7% (73.3% to 87.4%) |
| 8 or more conversations | 104 | 65.4% (55.6% to 74.3%) | 72 | 84.7% (74.7% to 93.1%) | 61.1% (49.6% to 72.2%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 40 | 7.5% (0.0% to 19.9%) | 26 | 61.5% (42.3% to 80.8%) | 84.6% (66.5% to 96.2%) | 74 | 1.4% (0.0% to 7.3%) |
| tall | 40 | 62.5% (46.2% to 79.5%) | 28 | 78.6% (60.5% to 92.9%) | 64.3% (45.8% to 82.1%) | 28 | 0.0% (0.0% to 12.9%) |
| petite | 39 | 61.5% (44.7% to 76.9%) | 29 | 86.2% (69.4% to 96.5%) | 65.5% (47.3% to 82.8%) | 45 | 6.7% (0.0% to 17.9%) |
| iphone_home | 30 | 73.3% (55.5% to 86.7%) | 28 | 92.9% (77.3% to 100.0%) | 96.4% (82.3% to 100.0%) | 45 | 0.0% (0.0% to 7.9%) |
| android_home (few) | 23 | 91.3% (73.2% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 33 | 0.0% (0.0% to 10.4%) |
| hates_assembly (few) | 23 | 43.5% (21.7% to 65.2%) | 22 | 68.2% (47.3% to 86.4%) | 54.5% (31.8% to 73.1%) | 6 | 0.0% |
| hates_synthetics (few) | 23 | 73.9% (53.2% to 90.9%) | 20 | 95.0% (76.4% to 100.0%) | 90.0% (69.9% to 100.0%) | 65 | 3.1% (0.0% to 10.6%) |
| wide_feet (few) | 23 | 100.0% (85.7% to 100.0%) | 19 | 89.5% (68.6% to 100.0%) | 73.7% (51.2% to 94.7%) | 21 | 4.8% (0.0% to 22.7%) |
| no_apps (few) | 22 | 95.5% (78.2% to 100.0%) | 22 | 100.0% (85.1% to 100.0%) | 95.5% (78.2% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| wool_itch (few) | 19 | 100.0% (83.2% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 41 | 0.0% (0.0% to 8.6%) |
| low_sugar (few) | 15 | 86.7% (62.1% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 63.6% (35.4% to 90.9%) | 10 | 0.0% (0.0% to 27.8%) |
| no_drilling (few) | 15 | 100.0% (79.6% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 71.4% (42.9% to 92.9%) | 16 | 0.0% (0.0% to 19.4%) |
| tiny_counter (few) | 15 | 80.0% (54.8% to 100.0%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 19 | 0.0% (0.0% to 16.8%) |
| sleeps_hot (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 76.9% (49.7% to 100.0%) | 10 | 10.0% (0.0% to 40.4%) |
| vegan (few) | 14 | 100.0% (78.5% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 100.0% (72.2% to 100.0%) | 21 | 14.3% (0.0% to 34.6%) |
| between_sizes (few) | 12 | 66.7% (39.1% to 91.7%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 43 | 11.6% (2.4% to 24.5%) |
| helps_parent (few) | 12 | 8.3% (0.0% to 35.4%) | 10 | 50.0% (20.0% to 80.0%) | 50.0% (20.0% to 80.0%) | 27 | 0.0% (0.0% to 13.3%) |
| nickel_allergy (few) | 12 | 91.7% (64.6% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 50.0% (20.0% to 80.0%) | 8 | 0.0% |
| induction_hob (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 60.0% (30.0% to 90.0%) | 14 | 0.0% (0.0% to 22.8%) |
| partner_vetoes (few) | 10 | 50.0% (20.0% to 80.0%) | 5 | 100.0% | 60.0% | 33 | 0.0% (0.0% to 11.3%) |
| small_hands (few) | 10 | 70.0% (39.7% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 5 | 0.0% |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 9 | 0.0% |
| fragrance_sensitive (few) | 9 | 100.0% | 7 | 100.0% | 57.1% | 13 | 0.0% (0.0% to 24.2%) |
| no_outdoor_space (few) | 9 | 100.0% | 6 | 83.3% | 66.7% | 9 | 0.0% |
| no_plastic_food (few) | 9 | 100.0% | 9 | 88.9% | 77.8% | 8 | 0.0% |
| one_event (few) | 9 | 11.1% | 9 | 88.9% | 44.4% | 17 | 0.0% (0.0% to 21.5%) |
| back_injury (few) | 6 | 100.0% | 5 | 80.0% | 60.0% | 10 | 10.0% (0.0% to 40.4%) |
| heavy_chewer (few) | 6 | 83.3% | 6 | 100.0% | 50.0% | 9 | 11.1% |
| old_wiring (few) | 6 | 33.3% | 6 | 66.7% | 66.7% | 6 | 0.0% |
| gluten_free (few) | 5 | 100.0% | 4 | 100.0% | 75.0% | 10 | 0.0% (0.0% to 27.8%) |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 10 | 0.0% (0.0% to 27.8%) |
| narrow_feet (few) | 5 | 80.0% | 5 | 80.0% | 20.0% | 18 | 0.0% (0.0% to 18.4%) |
| picky_cat (few) | 5 | 60.0% | 5 | 80.0% | 100.0% | 9 | 22.2% |
| mouthing_toddler (few) | 4 | 0.0% | 4 | 75.0% | 75.0% | 8 | 0.0% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 12 | 8.3% (0.0% to 35.4%) |
| noise_sensitive (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 11 | 0.0% (0.0% to 25.9%) |
| weak_wifi (few) | 3 | 100.0% | 3 | 66.7% | 100.0% | 3 | 0.0% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 5 | 20.0% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 4 | 0.0% |
| latex_allergy (few) | 1 | 100.0% | 0 | - | - | 3 | 33.3% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 4 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 5 | 20.0% |
| wrist_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 4,690 | 84 | 0.954 (0.932 to 0.973) | 61.9% (50.6% to 72.5%) | 1.0% (0.7% to 1.4%) |
| twins | 868 | 434 | 0.924 (0.905 to 0.941) | 72.6% (68.2% to 77.0%) | 2.8% (1.4% to 4.8%) |

### What the photos add

Everyday orders with a photo in view, 1,888: ranking score 0.762 (0.738 to 0.784) with photos, 0.770 (0.748 to 0.791) without, difference -0.008 (-0.016 to -0.001).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 329 | 87.2% (83.2% to 90.9%) | 87.2% (83.2% to 90.9%) | +0.0 (-1.5 to +1.5) |
| told by photo only | 86 | 76.7% (66.8% to 86.1%) | 60.5% (49.9% to 70.9%) | +16.3 (+7.0 to +25.6) |
| told in words and by photo (few) | 19 | 89.5% (68.6% to 100.0%) | 89.5% (68.6% to 100.0%) | +0.0 (-18.8 to +18.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 121 | 83 | -0.04 (-0.18 to +0.11) | +0.03 (-0.08 to +0.15) | -0.02 (-0.13 to +0.10) |
| twins, over or somebody else's, against all others | 121 | 313 | -0.15 (-0.29 to -0.02) | -0.04 (-0.14 to +0.05) | -0.08 (-0.18 to +0.01) |
| twins, over | 61 | 83 | -0.11 (-0.28 to +0.06) | +0.04 (-0.09 to +0.16) | -0.04 (-0.17 to +0.07) |
| twins, somebody else's | 60 | 83 | +0.04 (-0.14 to +0.23) | +0.02 (-0.13 to +0.18) | +0.01 (-0.14 to +0.17) |
| twins, no problem with this product | 230 | 83 | +0.16 (+0.02 to +0.29) | +0.10 (-0.01 to +0.21) | +0.09 (-0.02 to +0.21) |
| everyday, any | 373 | 4112 | +0.09 (+0.01 to +0.17) | +0.03 (-0.04 to +0.09) | +0.03 (-0.04 to +0.09) |
| everyday, over | 13 | 4112 | -0.09 (-0.41 to +0.28) | +0.11 (-0.13 to +0.37) | +0.03 (-0.19 to +0.27) |
| everyday, no problem with this product | 362 | 4112 | +0.09 (+0.02 to +0.17) | +0.03 (-0.04 to +0.09) | +0.03 (-0.04 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 5,795 | 0 | 0 | 40,233,714 | 5,254 | 41,484 | 0.63 |
| test | tables | 5,797 | 0 | 0 | 24,145,754 | 3,277 | 24,889 | 0.48 |
| test | no_photos | 2,228 | 0 | 0 | 20,269,806 | 7,812 | 39,844 | 0.58 |
| past | messy | 2,974 | 0 | 0 | 12,546,427 | 3,176 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K5DQ9X3Y89W | Electric Kettle, 1.7 L | 7% | 10% | 48% | 11% | 23% | no |
| Twins: told by photo only | KC6MJ8KWT9E | Balloon Garland Kit, 110 Pieces | 21% | 24% | 31% | 22% | 59% | no |
| Twins: told something that is no problem with this product | KZ75P7SPM5T | Women's Narrow-Width Lace-Up Oxfords | 31% | 27% | 22% | 25% | 10% | no |
| Twins: told only old news or somebody else's problem | KMAPSCTG4TF | Giant Breed Orthopedic Bed, 54 in | 12% | 9% | 15% | 10% | 3% | no |
| Twins: told nothing on the subject | KN9SJPDGXPC | Metal Platform Bed Frame, Full | 9% | 10% | 16% | 10% | 6% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 12% | 53% | yes |
| Everyday: runs into something a photo showed | KBMQFGM5AJE | Gold-Tone Hoop Earrings, 3 Pairs | 6% | 6% | 37% | 7% | 16% | no |
| Everyday: runs into something never told | K6B87P5HHHX | Women's Pleated Midi Skirt, Elastic Waist | 23% | 25% | 26% | 23% | 61% | no |
| Everyday: a false lead | KKDVN34RCC4 | Wool Watch Cap | 9% | 10% | 13% | 10% | 6% | no |
| Everyday: runs into nothing and came back | KQQKG89HY5S | Remote Control Off-Road Truck, Rechargeable | 16% | 17% | 20% | 16% | 41% | yes |
| Everyday: runs into nothing and was kept | KJZKJST7GD9 | Mobile Game Grip for Android Phones | 8% | 6% | 11% | 7% | 3% | no |
| All test orders: the customer told a fact while being denied a return | KBW3CM79J4V | World Spice Collection, 20 Jars | 5% | 3% | 26% | 3% | 2% | no |
