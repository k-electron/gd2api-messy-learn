# Report: live-test

> **PROVISIONAL: 10,403 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 5,295 of 9,410 past orders.**

Made 2026-12-31 17:52 UTC from 10,403 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.084 (-0.092 to -0.077), n = 8,865 of 3,648 customers<br>What M1 can show is limited: 170 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.084 (-0.092 to -0.077), n = 8,865 of 3,648 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 8,865 of 3,648 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.005 to +0.003). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.018), n = 8,865 of 3,648 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.0% (84.0% to 89.6%), n = 606<br>Google minus GBM, hard twins: right twins +8.2 (+4.7 to +11.9) points, n = 606<br>Hard pairs whose other customer told of something harmless here, 396: Google 85.1% (81.3% to 88.4%), GBM 77.5% (73.2% to 81.6%).<br>Hard pairs whose other customer told of something over, and said so, 108: Google 91.7% (84.9% to 96.3%), GBM 82.4% (74.2% to 88.9%).<br>Of these, an agent answered that it does not stand in the way, 56: Google 89.3% (78.5% to 96.4%), GBM 75.0% (62.3% to 85.7%).<br>Of these, an agent did not answer that it does not stand in the way, 52: Google 94.2% (84.4% to 100.0%), GBM 90.4% (79.4% to 98.1%).<br>Hard pairs whose other customer told of somebody else's problem, 102: Google 89.2% (81.7% to 95.1%), GBM 79.4% (70.6% to 87.2%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (3.0 to 3.6) points, n = 8,865 of 3,648 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+3.0 to +3.6) points, n = 8,865 of 3,648 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.5% (69.8% to 86.0%), n = 107<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 62.6% (53.2% to 72.0%), n = 107<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +15.9 (+8.4 to +23.4) points, n = 107<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 107 pairs: 78.5% (69.8% to 86.0%) with photos, 62.6% (53.2% to 72.0%) without. The photos move Google from the wrong customer to the right one in 18 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 72 pairs remain without the 35 in which a customer's words describe another view than the picture: 76.4% (65.4% to 86.1%) with photos, 58.3% (46.8% to 69.4%) without. The photos move Google from the wrong customer to the right one in 14 pairs and from the right one to the wrong one in 1.<br>All 117 hard pairs told by photo only: 79.5% (71.3% to 86.3%) with photos, 64.1% (55.1% to 72.7%) without. The photos move Google from the wrong customer to the right one in 19 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.3% (45.2% to 63.0%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.002 (-0.103 to 0.112), n = 163 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.002), n = 8,865 of 3,648 customers<br>The gain is too small to matter. |

## Everyday orders: 8,865, of 3,648 customers

Orders of one customer are alike, so they tell as much as 5,533 independent orders would about the true odds, and as 7,970 about what came back.

14.1% (13.3% to 14.9%) came back. Saying that of every order would give a log loss of 0.406 (0.392 to 0.420).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.828 (0.819 to 0.836) | 0.743 (0.728 to 0.757) | 0.358 (0.345 to 0.371) | 0.4 (0.3 to 0.7) | +0.3 (+0.1 to +0.6) |
| GBM | 0.839 (0.830 to 0.847) | 0.747 (0.733 to 0.762) | 0.356 (0.343 to 0.369) | 0.5 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google | 0.754 (0.743 to 0.765) | 0.721 (0.706 to 0.736) | 0.377 (0.364 to 0.389) | 3.3 (3.0 to 3.6) | +3.3 (+3.0 to +3.6) |
| GBM + Google | 0.838 (0.828 to 0.846) | 0.747 (0.733 to 0.761) | 0.357 (0.344 to 0.369) | 0.6 (0.4 to 0.9) | +0.1 (-0.2 to +0.3) |
| GBM, same formula without Google | 0.839 (0.830 to 0.847) | 0.747 (0.733 to 0.762) | 0.356 (0.343 to 0.369) | 0.5 (0.3 to 0.7) | +0.0 (-0.2 to +0.3) |
| GBM, tables only | 0.839 (0.830 to 0.847) | 0.745 (0.731 to 0.759) | 0.358 (0.344 to 0.370) | 0.4 (0.3 to 0.7) | +0.3 (+0.0 to +0.5) |
| GBM told the facts by hand | 0.840 (0.831 to 0.848) | 0.750 (0.736 to 0.765) | 0.354 (0.342 to 0.367) | 0.5 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google, tables only | 0.778 (0.768 to 0.788) | 0.724 (0.708 to 0.739) | 0.368 (0.355 to 0.382) | 1.2 (0.9 to 1.5) | +1.1 (+0.8 to +1.4) |
| Average of GBM and Google | 0.812 (0.802 to 0.822) | 0.739 (0.724 to 0.753) | 0.362 (0.349 to 0.374) | 1.8 (1.5 to 2.0) | +1.8 (+1.5 to +2.0) |
| The product's past return rate | 0.766 (0.754 to 0.777) | 0.719 (0.704 to 0.733) | 0.369 (0.356 to 0.382) | 0.3 (0.2 to 0.6) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.806 (0.793 to 0.819) | 0.319 (0.306 to 0.332) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.013 to -0.008) | -0.005 (-0.008 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.066 to +0.081) | +0.021 (+0.014 to +0.029) | -0.018 (-0.022 to -0.014) |
| Regression minus GBM + Google | -0.010 (-0.013 to -0.007) | -0.004 (-0.008 to -0.001) | +0.002 (+0.000 to +0.003) |
| GBM minus Google | +0.084 (+0.077 to +0.092) | +0.026 (+0.019 to +0.033) | -0.020 (-0.025 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.002) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.083 (-0.090 to -0.076) | -0.026 (-0.032 to -0.019) | +0.020 (+0.016 to +0.024) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.1% to 16.6%) | 28.3% (27.3% to 29.2%) | 46.5% (45.5% to 47.6%) |
| GBM | 16.5% (15.7% to 17.2%) | 28.8% (27.9% to 29.8%) | 47.7% (46.6% to 48.7%) |
| Google | 14.4% (13.6% to 15.1%) | 26.3% (25.2% to 27.3%) | 43.9% (42.8% to 45.0%) |
| GBM + Google | 16.6% (15.8% to 17.4%) | 28.8% (27.8% to 29.8%) | 47.6% (46.5% to 48.6%) |
| GBM, same formula without Google | 16.5% (15.7% to 17.2%) | 28.8% (27.9% to 29.8%) | 47.7% (46.6% to 48.7%) |
| GBM, tables only | 16.2% (15.4% to 17.0%) | 28.4% (27.5% to 29.4%) | 47.1% (46.0% to 48.1%) |
| GBM told the facts by hand | 16.8% (16.1% to 17.6%) | 29.0% (28.1% to 30.0%) | 47.8% (46.7% to 48.8%) |
| Google, tables only | 15.1% (14.3% to 15.8%) | 26.6% (25.6% to 27.5%) | 44.5% (43.4% to 45.6%) |
| Average of GBM and Google | 16.1% (15.3% to 16.8%) | 27.8% (26.8% to 28.7%) | 46.3% (45.2% to 47.4%) |
| The product's past return rate | 13.1% (12.3% to 13.9%) | 24.4% (23.4% to 25.4%) | 42.9% (41.8% to 44.1%) |
| True odds (the ceiling) | 25.0% (24.5% to 25.5%) | 39.2% (38.4% to 39.9%) | 56.7% (55.9% to 57.4%) |

## Twin orders: 1,538, of 1,538 customers

25.6% (23.6% to 27.6%) came back. Saying that of every order would give a log loss of 0.569 (0.547 to 0.591).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.536 (0.504 to 0.568) | 0.640 (0.613 to 0.671) | 0.579 (0.544 to 0.612) | 8.5 (7.9 to 9.1) | -8.4 (-8.9 to -7.8) |
| GBM | 0.668 (0.642 to 0.693) | 0.679 (0.651 to 0.708) | 0.548 (0.516 to 0.579) | 6.7 (6.2 to 7.2) | -6.7 (-7.2 to -6.2) |
| Google | 0.664 (0.636 to 0.688) | 0.672 (0.643 to 0.700) | 0.599 (0.572 to 0.627) | 8.5 (7.8 to 9.7) | +8.5 (+7.4 to +9.6) |
| GBM + Google | 0.719 (0.696 to 0.741) | 0.695 (0.668 to 0.724) | 0.534 (0.504 to 0.564) | 5.5 (4.9 to 6.0) | -5.5 (-6.0 to -4.9) |
| GBM, same formula without Google | 0.668 (0.642 to 0.693) | 0.679 (0.651 to 0.708) | 0.549 (0.517 to 0.580) | 7.0 (6.4 to 7.5) | -7.0 (-7.5 to -6.4) |
| GBM, tables only | 0.543 (0.512 to 0.576) | 0.635 (0.608 to 0.666) | 0.582 (0.547 to 0.616) | 8.8 (8.2 to 9.3) | -8.7 (-9.2 to -8.2) |
| GBM told the facts by hand | 0.792 (0.774 to 0.808) | 0.722 (0.694 to 0.752) | 0.510 (0.483 to 0.536) | 1.5 (1.0 to 2.1) | -1.5 (-2.1 to -0.9) |
| Google, tables only | 0.534 (0.502 to 0.566) | 0.636 (0.608 to 0.666) | 0.579 (0.545 to 0.611) | 7.3 (6.6 to 8.0) | -6.7 (-7.2 to -6.0) |
| Average of GBM and Google | 0.710 (0.685 to 0.731) | 0.689 (0.661 to 0.718) | 0.527 (0.503 to 0.552) | 2.8 (2.2 to 3.5) | +0.9 (+0.2 to +1.6) |
| The product's past return rate | 0.487 (0.454 to 0.521) | 0.620 (0.592 to 0.651) | 0.588 (0.552 to 0.622) | 8.8 (8.2 to 9.4) | -8.8 (-9.4 to -8.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.780 (0.755 to 0.806) | 0.470 (0.444 to 0.497) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.132 (-0.149 to -0.116) | -0.039 (-0.052 to -0.024) | +0.031 (+0.023 to +0.038) |
| Regression minus Google | -0.128 (-0.163 to -0.093) | -0.032 (-0.062 to -0.001) | -0.019 (-0.056 to +0.013) |
| Regression minus GBM + Google | -0.183 (-0.202 to -0.164) | -0.055 (-0.071 to -0.038) | +0.046 (+0.035 to +0.055) |
| GBM minus Google | +0.004 (-0.025 to +0.034) | +0.007 (-0.019 to +0.034) | -0.051 (-0.083 to -0.021) |
| GBM minus GBM + Google | -0.051 (-0.058 to -0.044) | -0.017 (-0.023 to -0.010) | +0.015 (+0.010 to +0.018) |
| Google minus GBM + Google | -0.055 (-0.081 to -0.030) | -0.023 (-0.045 to -0.002) | +0.065 (+0.039 to +0.094) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.8% (7.8% to 9.8%) | 17.3% (16.1% to 18.6%) | 30.9% (29.5% to 32.7%) |
| GBM | 10.1% (9.2% to 11.0%) | 19.8% (18.6% to 21.2%) | 35.8% (34.2% to 37.3%) |
| Google | 8.5% (7.6% to 9.3%) | 17.5% (16.3% to 18.5%) | 31.9% (30.4% to 33.5%) |
| GBM + Google | 11.1% (10.2% to 11.9%) | 20.5% (19.2% to 21.6%) | 36.9% (35.4% to 38.3%) |
| GBM, same formula without Google | 10.1% (9.2% to 11.0%) | 19.8% (18.6% to 21.2%) | 35.8% (34.2% to 37.3%) |
| GBM, tables only | 8.7% (7.9% to 9.8%) | 17.4% (16.1% to 18.6%) | 31.7% (30.1% to 33.4%) |
| GBM told the facts by hand | 11.7% (10.9% to 12.4%) | 22.7% (21.7% to 23.7%) | 39.6% (38.1% to 40.9%) |
| Google, tables only | 8.4% (7.4% to 9.4%) | 17.3% (15.9% to 18.5%) | 32.5% (30.8% to 33.9%) |
| Average of GBM and Google | 11.2% (10.4% to 12.1%) | 19.6% (18.5% to 20.8%) | 34.4% (33.0% to 35.8%) |
| The product's past return rate | 8.5% (8.0% to 9.2%) | 16.4% (15.6% to 17.3%) | 29.9% (28.7% to 31.2%) |
| True odds (the ceiling) | 14.7% (14.2% to 15.1%) | 26.7% (26.0% to 27.4%) | 46.3% (45.2% to 47.2%) |

## Twins: 769 pairs, 606 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 606 | All pairs, 769 | The other customer told something that is no problem with this product, 396 | The other customer told only of something that is over, and said so, 108 | The other customer told only of somebody else's problem, 102 | The other customer told nothing on the subject, 163 |
|---|---|---|---|---|---|---|
| Regression | 54.6% (50.6% to 58.6%) | 51.1% (47.6% to 54.6%) | 53.8% (48.7% to 58.8%) | 57.4% (48.0% to 66.7%) | 54.9% (45.1% to 64.7%) | 38.0% (30.7% to 45.7%) |
| GBM | 78.7% (75.3% to 81.8%) | 74.2% (71.0% to 77.4%) | 77.5% (73.2% to 81.4%) | 82.4% (74.2% to 88.9%) | 79.4% (70.6% to 87.2%) | 57.7% (49.7% to 65.0%) |
| Google | 87.0% (84.0% to 89.6%) | 86.4% (83.7% to 88.7%) | 85.1% (81.3% to 88.4%) | 91.7% (84.9% to 96.3%) | 89.2% (81.7% to 95.1%) | 84.0% (77.6% to 89.6%) |
| GBM + Google | 87.1% (84.2% to 89.6%) | 84.8% (82.1% to 87.3%) | 85.9% (82.1% to 89.1%) | 88.0% (80.5% to 93.5%) | 91.2% (84.1% to 96.1%) | 76.1% (68.7% to 82.2%) |
| GBM, same formula without Google | 78.7% (75.3% to 81.8%) | 74.2% (71.0% to 77.4%) | 77.5% (73.2% to 81.4%) | 82.4% (74.2% to 88.9%) | 79.4% (70.6% to 87.2%) | 57.7% (49.7% to 65.0%) |
| GBM, tables only | 55.1% (51.0% to 59.0%) | 50.8% (47.3% to 54.5%) | 52.3% (47.4% to 57.1%) | 63.0% (53.6% to 71.5%) | 57.8% (48.0% to 67.0%) | 35.0% (27.0% to 42.6%) |
| GBM told the facts by hand | 94.4% (92.3% to 96.2%) | 93.9% (92.0% to 95.6%) | 97.2% (95.1% to 98.7%) | 79.6% (71.1% to 87.0%) | 99.0% (94.7% to 100.0%) | 92.0% (86.8% to 95.7%) |
| Google, tables only | 55.6% (51.6% to 59.6%) | 52.1% (48.5% to 55.7%) | 52.3% (47.4% to 57.3%) | 63.9% (54.5% to 73.2%) | 59.8% (50.1% to 68.8%) | 39.3% (31.9% to 46.9%) |
| Average of GBM and Google | 88.6% (85.8% to 91.1%) | 87.3% (84.7% to 89.6%) | 86.9% (83.2% to 89.9%) | 92.6% (86.1% to 97.2%) | 91.2% (84.1% to 96.1%) | 82.2% (75.6% to 88.3%) |
| The product's past return rate | 50.0% (46.0% to 54.0%) | 50.0% (46.5% to 53.5%) | 50.0% (45.1% to 54.9%) | 50.0% (40.7% to 59.3%) | 50.0% (40.5% to 59.5%) | 50.0% (42.4% to 57.6%) |
| True odds (the ceiling) | 97.5% (96.0% to 98.7%) | 97.7% (96.3% to 98.7%) | 98.0% (96.1% to 99.2%) | 99.1% (94.9% to 100.0%) | 94.1% (87.8% to 98.0%) | 98.2% (94.7% to 100.0%) |
| Google, no photos | 83.8% (80.7% to 86.6%) | 82.4% (79.6% to 85.0%) | 81.3% (77.2% to 84.9%) | 89.8% (82.7% to 95.4%) | 87.2% (79.4% to 94.1%) | 77.3% (70.3% to 84.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.1% to 54.0%) | 50.1% (46.6% to 53.6%) |
| More returns refused | 49.9% (46.0% to 53.9%) | 50.0% (46.5% to 53.5%) |
| More text by the customer | 51.7% (47.7% to 55.7%) | 50.8% (47.2% to 54.4%) |
| More conversations | 50.6% (46.6% to 54.5%) | 50.1% (46.6% to 53.6%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 170 | 0.70 (0.59 to 0.79) | 0.73 (0.62 to 0.81) | 0.34 (0.19 to 0.48) | 0.74 (0.64 to 0.82) |
| Runs into something told in words only | 143 | 0.69 (0.57 to 0.80) | 0.71 (0.60 to 0.81) | 0.29 (0.11 to 0.46) | 0.71 (0.60 to 0.82) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 23 | 0.67 (0.31 to 0.87) | 0.74 (0.42 to 0.90) | 0.61 (0.26 to 0.80) | 0.80 (0.54 to 0.92) |
| Runs into something never told | 232 | 0.74 (0.66 to 0.80) | 0.75 (0.67 to 0.81) | 0.71 (0.63 to 0.78) | 0.75 (0.67 to 0.81) |
| Runs into nothing | 8,463 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 726 | 0.85 (0.81 to 0.87) | 0.85 (0.82 to 0.87) | 0.72 (0.68 to 0.76) | 0.84 (0.81 to 0.87) |
| Last contact by email | 3,151 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 2,188 | 0.81 (0.80 to 0.83) | 0.83 (0.81 to 0.84) | 0.74 (0.72 to 0.76) | 0.83 (0.81 to 0.84) |
| Last contact by phone | 3,526 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,494 | 0.78 (0.75 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.71 to 0.77) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 2,422 | 0.82 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 2,514 | 0.82 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| 8 or more conversations | 2,435 | 0.87 (0.85 to 0.88) | 0.88 (0.86 to 0.89) | 0.78 (0.76 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,789 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.84 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 42 | 0.64 (0.36 to 0.81) | 0.72 (0.48 to 0.87) | 0.59 (0.31 to 0.77) | 0.72 (0.47 to 0.86) |
| Never denied a return | 7,076 | 0.82 (0.82 to 0.83) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.84) |
| Had an approved return that was never sent | 1,847 | 0.83 (0.82 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 14 | 0.57 (0.09 to 0.88) | 0.67 (0.23 to 0.94) | 0.78 (0.49 to 0.99) | 0.71 (0.32 to 0.96) |
| No approved return left unsent | 7,018 | 0.83 (0.82 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 1,115 | 0.76 (0.74 to 0.79) | 0.77 (0.74 to 0.80) | 0.71 (0.68 to 0.74) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 7,750 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 534 | 0.70 (0.65 to 0.74) | 0.73 (0.69 to 0.77) | 0.61 (0.56 to 0.66) | 0.73 (0.69 to 0.77) |
| On sale for 3 months or more | 8,331 | 0.84 (0.83 to 0.84) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 5,440 | 0.82 (0.80 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.81 to 0.84) |
| At least one photo | 3,425 | 0.84 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.76 (0.74 to 0.78) | 0.85 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 706 | 75.6% (72.2% to 79.2%) | 575 | 88.5% (85.7% to 91.0%) | 81.7% (78.4% to 84.9%) |
| told by photo only | 167 | 42.5% (35.3% to 50.1%) | 163 | 77.3% (70.3% to 83.4%) | 47.2% (39.7% to 55.2%) |
| told in words and by photo | 53 | 75.5% (62.4% to 86.8%) | 31 | 93.5% (79.3% to 100.0%) | 77.4% (60.2% to 90.3%) |
| never told | 226 | 2.2% (0.4% to 5.1%) | 0 | - | - |
| told less than 3 months ago | 63 | 68.2% (55.8% to 79.7%) | 33 | 97.0% (84.7% to 100.0%) | 84.9% (69.1% to 97.0%) |
| told 3 to 12 months ago | 214 | 72.4% (65.9% to 78.3%) | 178 | 89.9% (84.6% to 93.8%) | 73.0% (66.1% to 79.0%) |
| told 1 to 2 years ago | 205 | 69.3% (62.6% to 75.4%) | 175 | 85.1% (79.1% to 90.3%) | 79.4% (72.8% to 85.1%) |
| told more than 2 years ago | 444 | 68.7% (64.2% to 72.9%) | 383 | 84.3% (80.4% to 88.0%) | 71.5% (66.8% to 76.0%) |
| told by email | 371 | 67.4% (62.1% to 72.3%) | 321 | 85.0% (80.7% to 88.8%) | 70.1% (64.9% to 75.1%) |
| told by chat | 250 | 64.4% (58.2% to 70.2%) | 196 | 85.2% (79.6% to 89.8%) | 70.4% (63.7% to 76.5%) |
| told by phone | 305 | 76.7% (71.6% to 81.3%) | 252 | 88.9% (84.4% to 92.5%) | 82.5% (77.4% to 86.9%) |
| told no fact while being denied a return | 876 | 69.5% (66.3% to 72.6%) | 726 | 86.6% (84.0% to 89.1%) | 74.0% (70.7% to 77.0%) |
| told a fact while being denied a return | 50 | 72.0% (58.0% to 84.0%) | 43 | 81.4% (67.4% to 93.0%) | 79.1% (64.8% to 90.7%) |
| told no fact about a return approved but never sent | 912 | 69.7% (66.6% to 72.8%) | 759 | 86.7% (84.1% to 89.2%) | 74.0% (70.8% to 77.1%) |
| told a fact about a return approved but never sent (few) | 14 | 64.3% (37.9% to 86.7%) | 10 | 60.0% (30.0% to 90.0%) | 90.0% (59.6% to 100.0%) |
| 1 conversation | 151 | 71.5% (63.9% to 78.8%) | 135 | 86.7% (79.9% to 91.8%) | 78.5% (70.9% to 85.2%) |
| 2 or 3 conversations | 298 | 74.5% (69.2% to 79.8%) | 272 | 85.7% (81.0% to 90.1%) | 72.1% (66.2% to 77.6%) |
| 4 to 7 conversations | 281 | 67.6% (61.8% to 73.0%) | 230 | 87.8% (83.0% to 91.7%) | 79.1% (73.4% to 84.4%) |
| 8 or more conversations | 196 | 63.8% (56.3% to 71.2%) | 132 | 84.9% (77.8% to 90.9%) | 65.9% (57.5% to 73.5%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 73 | 9.6% (4.0% to 18.5%) | 41 | 68.3% (53.0% to 80.5%) | 87.8% (74.5% to 97.6%) | 154 | 1.3% (0.0% to 7.0%) |
| petite | 65 | 58.5% (46.2% to 70.6%) | 47 | 87.2% (74.8% to 95.7%) | 68.1% (53.2% to 80.8%) | 78 | 10.3% (3.9% to 19.0%) |
| tall | 58 | 63.8% (50.0% to 76.4%) | 37 | 83.8% (68.9% to 94.6%) | 73.0% (57.0% to 86.5%) | 50 | 2.0% (0.0% to 10.5%) |
| iphone_home | 51 | 78.4% (65.4% to 88.2%) | 46 | 89.1% (77.0% to 97.8%) | 95.7% (85.5% to 100.0%) | 72 | 1.4% (0.0% to 7.5%) |
| hates_assembly | 44 | 54.5% (40.1% to 68.3%) | 43 | 74.4% (59.8% to 86.1%) | 67.4% (52.5% to 81.4%) | 17 | 0.0% (0.0% to 18.4%) |
| hates_synthetics | 41 | 70.7% (55.4% to 85.0%) | 34 | 91.2% (77.0% to 100.0%) | 85.3% (69.9% to 97.1%) | 102 | 3.9% (0.9% to 9.7%) |
| wool_itch | 37 | 91.9% (78.7% to 100.0%) | 27 | 96.3% (81.7% to 100.0%) | 55.6% (37.0% to 74.1%) | 77 | 1.3% (0.0% to 7.0%) |
| android_home | 36 | 88.9% (74.7% to 97.2%) | 32 | 93.8% (79.8% to 100.0%) | 96.9% (84.3% to 100.0%) | 56 | 0.0% (0.0% to 6.4%) |
| no_apps | 35 | 94.3% (81.4% to 100.0%) | 35 | 100.0% (90.1% to 100.0%) | 97.1% (85.5% to 100.0%) | 20 | 5.0% (0.0% to 23.6%) |
| wide_feet | 35 | 100.0% (89.8% to 100.0%) | 26 | 92.3% (75.9% to 100.0%) | 65.4% (46.2% to 84.6%) | 43 | 9.3% (2.2% to 21.8%) |
| tiny_counter (few) | 28 | 60.7% (42.4% to 78.6%) | 27 | 77.8% (59.2% to 92.6%) | 74.1% (55.3% to 88.9%) | 32 | 0.0% (0.0% to 10.7%) |
| sleeps_hot (few) | 26 | 96.2% (81.1% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 75.0% (54.2% to 91.7%) | 15 | 6.7% (0.0% to 29.8%) |
| vegan (few) | 25 | 92.0% (75.0% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 100.0% (80.6% to 100.0%) | 43 | 9.3% (2.3% to 21.6%) |
| partner_vetoes (few) | 24 | 33.3% (16.0% to 54.2%) | 16 | 93.8% (71.7% to 100.0%) | 75.0% (50.0% to 93.8%) | 58 | 0.0% (0.0% to 7.0%) |
| small_hands (few) | 24 | 75.0% (55.1% to 91.7%) | 23 | 87.0% (67.9% to 100.0%) | 65.2% (44.9% to 82.6%) | 11 | 0.0% (0.0% to 25.9%) |
| helps_parent (few) | 23 | 8.7% (0.0% to 26.8%) | 21 | 57.1% (36.5% to 81.0%) | 52.4% (32.4% to 71.7%) | 40 | 0.0% (0.0% to 9.6%) |
| low_sugar (few) | 23 | 87.0% (67.9% to 100.0%) | 18 | 100.0% (82.4% to 100.0%) | 66.7% (43.8% to 88.9%) | 22 | 0.0% (0.0% to 16.1%) |
| between_sizes (few) | 22 | 68.2% (45.5% to 86.4%) | 19 | 84.2% (62.4% to 100.0%) | 73.7% (51.2% to 89.5%) | 75 | 13.3% (5.6% to 23.6%) |
| no_drilling (few) | 22 | 100.0% (85.1% to 100.0%) | 20 | 95.0% (76.4% to 100.0%) | 75.0% (53.1% to 90.0%) | 24 | 0.0% (0.0% to 13.8%) |
| induction_hob (few) | 21 | 100.0% (84.5% to 100.0%) | 20 | 100.0% (83.9% to 100.0%) | 55.0% (34.2% to 75.1%) | 25 | 0.0% (0.0% to 13.8%) |
| fragrance_sensitive (few) | 19 | 94.7% (75.4% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 60.0% (33.3% to 86.7%) | 19 | 0.0% (0.0% to 17.6%) |
| no_outdoor_space (few) | 17 | 100.0% (81.6% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 84.6% (57.8% to 100.0%) | 20 | 0.0% (0.0% to 16.1%) |
| no_plastic_food (few) | 17 | 100.0% (81.6% to 100.0%) | 16 | 93.8% (71.7% to 100.0%) | 87.5% (64.0% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| back_injury (few) | 16 | 87.5% (64.0% to 100.0%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 20 | 10.0% (0.0% to 30.1%) |
| nickel_allergy (few) | 15 | 93.3% (70.2% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 46.2% (23.1% to 70.9%) | 11 | 0.0% (0.0% to 25.9%) |
| big_dog (few) | 14 | 85.7% (60.1% to 100.0%) | 13 | 76.9% (49.7% to 100.0%) | 61.5% (35.5% to 92.3%) | 13 | 0.0% (0.0% to 24.2%) |
| gluten_free (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 81.8% (52.3% to 100.0%) | 17 | 0.0% (0.0% to 18.4%) |
| old_wiring (few) | 12 | 41.7% (16.7% to 68.0%) | 12 | 83.3% (55.2% to 100.0%) | 66.7% (39.1% to 91.7%) | 13 | 0.0% (0.0% to 22.8%) |
| one_event (few) | 12 | 16.7% (0.0% to 44.8%) | 12 | 75.0% (46.8% to 100.0%) | 41.7% (16.7% to 75.0%) | 24 | 0.0% (0.0% to 15.5%) |
| picky_cat (few) | 12 | 50.0% (25.0% to 75.2%) | 11 | 72.7% (43.4% to 100.0%) | 81.8% (52.3% to 100.0%) | 16 | 12.5% (0.0% to 37.0%) |
| heavy_chewer (few) | 11 | 72.7% (43.4% to 100.0%) | 11 | 81.8% (52.3% to 100.0%) | 54.5% (27.3% to 81.8%) | 19 | 5.3% (0.0% to 24.6%) |
| small_apartment (few) | 11 | 72.7% (43.4% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 90.0% (59.6% to 100.0%) | 21 | 4.8% (0.0% to 22.7%) |
| low_vision (few) | 10 | 70.0% (39.7% to 100.0%) | 9 | 77.8% | 55.6% | 16 | 0.0% (0.0% to 20.4%) |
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
| everyday | 8,410 | 157 | 0.948 (0.931 to 0.963) | 57.3% (49.0% to 65.3%) | 1.0% (0.8% to 1.2%) |
| twins | 1,538 | 769 | 0.931 (0.919 to 0.943) | 72.2% (68.9% to 75.2%) | 2.9% (1.7% to 4.3%) |

### What the photos add

Everyday orders with a photo in view, 3,425: ranking score 0.761 (0.744 to 0.778) with photos, 0.771 (0.754 to 0.787) without, difference -0.010 (-0.015 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 575 | 88.5% (85.7% to 91.1%) | 88.5% (85.7% to 91.0%) | +0.0 (-1.0 to +1.0) |
| told by photo only | 163 | 77.3% (70.3% to 83.4%) | 58.9% (51.2% to 66.3%) | +18.4 (+11.7 to +25.1) |
| told in words and by photo | 31 | 93.5% (79.3% to 100.0%) | 93.5% (79.3% to 100.0%) | +0.0 (-12.8 to +12.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 210 | 163 | -0.00 (-0.10 to +0.10) | +0.01 (-0.08 to +0.09) | -0.03 (-0.12 to +0.05) |
| twins, over or somebody else's, against all others | 210 | 559 | -0.09 (-0.18 to +0.00) | -0.07 (-0.14 to +0.01) | -0.10 (-0.17 to -0.03) |
| twins, over | 108 | 163 | -0.03 (-0.15 to +0.10) | +0.05 (-0.05 to +0.15) | -0.03 (-0.12 to +0.07) |
| twins, somebody else's | 102 | 163 | +0.03 (-0.10 to +0.16) | -0.04 (-0.15 to +0.07) | -0.04 (-0.16 to +0.07) |
| twins, no problem with this product | 396 | 163 | +0.12 (+0.02 to +0.22) | +0.11 (+0.02 to +0.19) | +0.10 (+0.00 to +0.18) |
| everyday, any | 673 | 7354 | +0.08 (+0.03 to +0.14) | +0.04 (-0.01 to +0.09) | +0.05 (-0.01 to +0.09) |
| everyday, over | 27 | 7354 | +0.09 (-0.16 to +0.34) | +0.20 (+0.02 to +0.39) | +0.15 (-0.00 to +0.31) |
| everyday, no problem with this product | 650 | 7354 | +0.09 (+0.02 to +0.14) | +0.04 (-0.01 to +0.09) | +0.04 (-0.00 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 10,403 | 0 | 0 | 72,508,318 | 5,281 | 41,510 | 0.63 |
| test | tables | 10,407 | 0 | 0 | 43,438,998 | 3,293 | 25,240 | 0.48 |
| test | no_photos | 4,032 | 0 | 0 | 36,770,764 | 7,850 | 39,870 | 0.58 |
| past | messy | 5,295 | 0 | 0 | 22,358,035 | 3,178 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K2XRS8MR37K | Personal Blender with Two Cups | 21% | 34% | 46% | 34% | 56% | no |
| Twins: told by photo only | K7V2KNSEPJF | Reversible Belt with Metal Buckle | 13% | 13% | 31% | 15% | 34% | no |
| Twins: told something that is no problem with this product | KFTYDD92MHS | Belgian Linen Duvet Cover Set, King | 18% | 18% | 19% | 18% | 9% | no |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 16% | 26% | no |
| Twins: told nothing on the subject | K3HGKNNVYK6 | Wireless All-in-One Inkjet Printer | 10% | 9% | 15% | 10% | 6% | no |
| Everyday: runs into something told in words | K93GKA725SR | Women's Cotton Leggings, 2-Pack | 43% | 47% | 42% | 44% | 71% | no |
| Everyday: runs into something a photo showed | KBMQFGM5AJE | Gold-Tone Hoop Earrings, 3 Pairs | 6% | 6% | 37% | 8% | 16% | no |
| Everyday: runs into something never told | KH4PA9BCMZ8 | Women's Half-Zip Fleece Pullover | 33% | 31% | 28% | 29% | 60% | yes |
| Everyday: a false lead | KKDVN34RCC4 | Wool Watch Cap | 9% | 10% | 13% | 10% | 6% | no |
| Everyday: runs into nothing and came back | KP9668N9H6A | Over-Ear Noise Cancelling Headphones, Series 2 | 14% | 15% | 20% | 15% | 17% | yes |
| Everyday: runs into nothing and was kept | KGZE7T2HJEY | Large Soft Blocks, 12 Pieces | 14% | 17% | 11% | 16% | 23% | no |
| All test orders: the customer told a fact while being denied a return | KHEPFQW248M | Packable Rain Jacket, Taped Seams | 35% | 33% | 23% | 31% | 4% | no |
