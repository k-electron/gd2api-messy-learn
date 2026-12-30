# Report: live-test

> **PROVISIONAL: 7,399 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 3,785 of 9,410 past orders.**

Made 2026-12-30 19:50 UTC from 7,399 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.080 (-0.089 to -0.071), n = 6,293 of 3,082 customers<br>What M1 can show is limited: 121 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.018) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.079 (-0.088 to -0.070), n = 6,293 of 3,082 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.002 (-0.003 to -0.000), n = 6,293 of 3,082 customers<br>With doubt about the formula's weights: -0.002 (-0.010 to +0.007). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.030 to -0.018), n = 6,293 of 3,082 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.8% (83.1% to 90.0%), n = 438<br>Google minus GBM, hard twins: right twins +8.5 (+4.1 to +12.8) points, n = 438<br>Hard pairs whose other customer told of something harmless here, 286: Google 85.0% (80.4% to 89.2%), GBM 76.9% (71.7% to 81.8%).<br>Hard pairs whose other customer told of something over, and said so, 75: Google 92.0% (83.6% to 97.3%), GBM 80.0% (69.6% to 88.0%).<br>Of these, an agent answered that it does not stand in the way, 42: Google 90.5% (77.9% to 97.6%), GBM 73.8% (58.9% to 88.1%).<br>Of these, an agent did not answer that it does not stand in the way, 33: Google 93.9% (80.4% to 100.0%), GBM 87.9% (72.7% to 97.0%).<br>Hard pairs whose other customer told of somebody else's problem, 77: Google 88.3% (79.2% to 94.8%), GBM 81.8% (71.8% to 89.6%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (3.1 to 3.8) points, n = 6,293 of 3,082 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+3.1 to +3.8) points, n = 6,293 of 3,082 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 79.7% (69.2% to 87.9%), n = 74<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 68.9% (57.7% to 78.4%), n = 74<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +10.8 (+2.7 to +19.1) points, n = 74<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 74 pairs: 79.7% (69.2% to 87.9%) with photos, 68.9% (57.7% to 78.4%) without. The photos move Google from the wrong customer to the right one in 9 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 45 pairs remain without the 29 in which a customer's words describe another view than the picture: 75.6% (61.3% to 86.7%) with photos, 64.4% (49.8% to 77.8%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1.<br>All 83 hard pairs told by photo only: 81.9% (72.3% to 90.4%) with photos, 71.1% (60.6% to 80.7%) without. The photos move Google from the wrong customer to the right one in 10 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.4% (44.7% to 65.6%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.049 (-0.177 to 0.077), n = 115 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.001 to +0.003), n = 6,293 of 3,082 customers<br>The gain is too small to matter. |

## Everyday orders: 6,293, of 3,082 customers

Orders of one customer are alike, so they tell as much as 4,433 independent orders would about the true odds, and as 5,826 about what came back.

14.1% (13.2% to 15.1%) came back. Saying that of every order would give a log loss of 0.407 (0.391 to 0.425).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.826 (0.815 to 0.836) | 0.744 (0.727 to 0.761) | 0.359 (0.344 to 0.375) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM | 0.837 (0.827 to 0.847) | 0.748 (0.731 to 0.765) | 0.358 (0.343 to 0.373) | 0.4 (0.3 to 0.8) | +0.3 (-0.0 to +0.6) |
| Google | 0.757 (0.743 to 0.770) | 0.722 (0.704 to 0.740) | 0.377 (0.363 to 0.393) | 3.5 (3.1 to 3.8) | +3.5 (+3.1 to +3.8) |
| GBM + Google | 0.835 (0.825 to 0.846) | 0.748 (0.731 to 0.765) | 0.358 (0.342 to 0.374) | 0.4 (0.3 to 0.8) | -0.1 (-0.4 to +0.2) |
| GBM, same formula without Google | 0.837 (0.827 to 0.847) | 0.748 (0.731 to 0.765) | 0.358 (0.343 to 0.373) | 0.6 (0.3 to 0.9) | -0.3 (-0.6 to -0.0) |
| GBM, tables only | 0.836 (0.826 to 0.846) | 0.745 (0.728 to 0.762) | 0.359 (0.344 to 0.374) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM told the facts by hand | 0.839 (0.829 to 0.849) | 0.752 (0.735 to 0.769) | 0.355 (0.341 to 0.371) | 0.4 (0.3 to 0.8) | +0.3 (-0.0 to +0.5) |
| Google, tables only | 0.781 (0.769 to 0.793) | 0.726 (0.708 to 0.744) | 0.369 (0.353 to 0.385) | 1.3 (1.0 to 1.6) | +1.2 (+0.9 to +1.5) |
| Average of GBM and Google | 0.812 (0.801 to 0.824) | 0.739 (0.722 to 0.757) | 0.362 (0.348 to 0.378) | 1.9 (1.6 to 2.2) | +1.9 (+1.6 to +2.2) |
| The product's past return rate | 0.765 (0.752 to 0.778) | 0.720 (0.703 to 0.737) | 0.370 (0.354 to 0.386) | 0.3 (0.2 to 0.7) | +0.2 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.808 (0.793 to 0.823) | 0.319 (0.304 to 0.335) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.014 to -0.008) | -0.004 (-0.007 to -0.000) | +0.002 (+0.000 to +0.003) |
| Regression minus Google | +0.069 (+0.060 to +0.078) | +0.022 (+0.013 to +0.031) | -0.018 (-0.023 to -0.013) |
| Regression minus GBM + Google | -0.009 (-0.013 to -0.006) | -0.003 (-0.008 to +0.001) | +0.001 (-0.000 to +0.003) |
| GBM minus Google | +0.080 (+0.071 to +0.089) | +0.026 (+0.017 to +0.034) | -0.020 (-0.024 to -0.015) |
| GBM minus GBM + Google | +0.002 (+0.000 to +0.003) | +0.000 (-0.002 to +0.002) | -0.000 (-0.001 to +0.001) |
| Google minus GBM + Google | -0.078 (-0.086 to -0.071) | -0.025 (-0.033 to -0.018) | +0.019 (+0.015 to +0.024) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.7% (14.6% to 16.4%) | 27.7% (26.7% to 28.8%) | 46.2% (45.0% to 47.4%) |
| GBM | 16.1% (15.3% to 17.1%) | 28.5% (27.4% to 29.6%) | 47.1% (46.0% to 48.3%) |
| Google | 14.1% (13.3% to 15.0%) | 26.2% (24.9% to 27.2%) | 43.6% (42.3% to 44.9%) |
| GBM + Google | 16.2% (15.3% to 17.1%) | 28.5% (27.5% to 29.7%) | 47.1% (45.9% to 48.4%) |
| GBM, same formula without Google | 16.1% (15.3% to 17.1%) | 28.5% (27.4% to 29.6%) | 47.1% (46.0% to 48.3%) |
| GBM, tables only | 16.0% (15.0% to 16.9%) | 28.0% (27.0% to 29.2%) | 46.7% (45.5% to 47.9%) |
| GBM told the facts by hand | 16.8% (15.9% to 17.6%) | 28.8% (27.7% to 29.8%) | 47.4% (46.2% to 48.6%) |
| Google, tables only | 15.0% (14.2% to 15.8%) | 26.3% (25.3% to 27.5%) | 44.4% (43.2% to 45.8%) |
| Average of GBM and Google | 16.0% (15.0% to 16.7%) | 27.3% (26.3% to 28.5%) | 46.1% (44.9% to 47.4%) |
| The product's past return rate | 12.9% (12.0% to 13.8%) | 23.9% (22.8% to 25.0%) | 42.5% (41.2% to 43.8%) |
| True odds (the ceiling) | 24.8% (24.2% to 25.4%) | 38.9% (38.0% to 39.8%) | 56.4% (55.5% to 57.3%) |

## Twin orders: 1,106, of 1,106 customers

25.9% (23.5% to 28.2%) came back. Saying that of every order would give a log loss of 0.572 (0.547 to 0.596).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.533 (0.492 to 0.568) | 0.625 (0.588 to 0.661) | 0.589 (0.547 to 0.631) | 8.6 (8.0 to 9.3) | -8.6 (-9.2 to -8.0) |
| GBM | 0.669 (0.636 to 0.698) | 0.667 (0.628 to 0.702) | 0.557 (0.517 to 0.595) | 7.0 (6.4 to 7.5) | -7.0 (-7.5 to -6.4) |
| Google | 0.642 (0.609 to 0.671) | 0.669 (0.630 to 0.703) | 0.604 (0.569 to 0.641) | 8.8 (8.0 to 10.2) | +8.5 (+7.3 to +9.8) |
| GBM + Google | 0.739 (0.710 to 0.763) | 0.692 (0.653 to 0.726) | 0.536 (0.501 to 0.572) | 5.3 (4.7 to 5.9) | -5.3 (-5.9 to -4.7) |
| GBM, same formula without Google | 0.669 (0.636 to 0.698) | 0.667 (0.628 to 0.702) | 0.561 (0.520 to 0.600) | 7.8 (7.2 to 8.4) | -7.8 (-8.4 to -7.2) |
| GBM, tables only | 0.538 (0.497 to 0.573) | 0.621 (0.584 to 0.656) | 0.592 (0.549 to 0.635) | 9.0 (8.4 to 9.6) | -9.0 (-9.6 to -8.4) |
| GBM told the facts by hand | 0.798 (0.776 to 0.817) | 0.713 (0.676 to 0.749) | 0.517 (0.486 to 0.549) | 1.8 (1.3 to 2.5) | -1.8 (-2.4 to -1.1) |
| Google, tables only | 0.534 (0.492 to 0.571) | 0.623 (0.585 to 0.659) | 0.588 (0.546 to 0.629) | 7.1 (6.5 to 7.9) | -6.7 (-7.4 to -6.0) |
| Average of GBM and Google | 0.697 (0.666 to 0.723) | 0.686 (0.647 to 0.721) | 0.532 (0.503 to 0.564) | 2.9 (2.3 to 3.8) | +0.8 (-0.0 to +1.6) |
| The product's past return rate | 0.489 (0.446 to 0.525) | 0.605 (0.569 to 0.640) | 0.597 (0.554 to 0.640) | 8.9 (8.3 to 9.6) | -8.9 (-9.6 to -8.3) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.779 (0.748 to 0.809) | 0.473 (0.442 to 0.507) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.137 (-0.158 to -0.119) | -0.041 (-0.058 to -0.026) | +0.032 (+0.023 to +0.042) |
| Regression minus Google | -0.110 (-0.152 to -0.069) | -0.043 (-0.083 to -0.006) | -0.015 (-0.058 to +0.028) |
| Regression minus GBM + Google | -0.206 (-0.232 to -0.184) | -0.067 (-0.088 to -0.046) | +0.053 (+0.040 to +0.066) |
| GBM minus Google | +0.027 (-0.008 to +0.063) | -0.002 (-0.036 to +0.032) | -0.047 (-0.086 to -0.008) |
| GBM minus GBM + Google | -0.069 (-0.079 to -0.060) | -0.025 (-0.035 to -0.016) | +0.021 (+0.015 to +0.027) |
| Google minus GBM + Google | -0.096 (-0.126 to -0.068) | -0.024 (-0.051 to +0.004) | +0.068 (+0.034 to +0.102) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.2% (8.2% to 10.3%) | 17.6% (15.9% to 19.1%) | 30.2% (28.4% to 32.1%) |
| GBM | 10.3% (9.3% to 11.3%) | 20.5% (19.1% to 21.8%) | 35.5% (33.6% to 37.2%) |
| Google | 8.2% (7.2% to 9.2%) | 17.3% (16.0% to 18.5%) | 31.2% (29.7% to 33.2%) |
| GBM + Google | 11.6% (10.7% to 12.5%) | 20.7% (19.5% to 22.1%) | 37.2% (35.6% to 38.9%) |
| GBM, same formula without Google | 10.3% (9.3% to 11.3%) | 20.5% (19.1% to 21.8%) | 35.5% (33.6% to 37.2%) |
| GBM, tables only | 9.2% (8.1% to 10.4%) | 17.4% (15.7% to 18.8%) | 30.7% (28.7% to 32.6%) |
| GBM told the facts by hand | 11.8% (11.0% to 12.7%) | 22.8% (21.5% to 23.8%) | 39.4% (37.9% to 41.1%) |
| Google, tables only | 8.3% (7.1% to 9.5%) | 17.3% (15.9% to 18.9%) | 31.8% (30.1% to 33.7%) |
| Average of GBM and Google | 11.5% (10.4% to 12.4%) | 19.4% (18.2% to 20.9%) | 34.0% (32.1% to 35.5%) |
| The product's past return rate | 8.8% (8.2% to 9.6%) | 16.4% (15.5% to 17.5%) | 29.9% (28.5% to 31.5%) |
| True odds (the ceiling) | 14.5% (14.0% to 15.1%) | 26.5% (25.7% to 27.4%) | 46.0% (44.8% to 47.1%) |

## Twins: 553 pairs, 438 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 438 | All pairs, 553 | The other customer told something that is no problem with this product, 286 | The other customer told only of something that is over, and said so, 75 | The other customer told only of somebody else's problem, 77 | The other customer told nothing on the subject, 115 |
|---|---|---|---|---|---|---|
| Regression | 54.1% (49.3% to 58.9%) | 50.3% (46.1% to 54.4%) | 53.8% (47.9% to 59.5%) | 54.7% (43.5% to 66.7%) | 54.5% (42.9% to 66.2%) | 35.6% (27.5% to 44.7%) |
| GBM | 78.3% (74.2% to 81.9%) | 73.1% (69.2% to 76.7%) | 76.9% (71.7% to 81.5%) | 80.0% (69.6% to 89.3%) | 81.8% (71.8% to 89.6%) | 53.0% (43.5% to 62.6%) |
| Google | 86.8% (83.1% to 90.0%) | 85.5% (82.4% to 88.2%) | 85.0% (80.4% to 88.8%) | 92.0% (83.6% to 97.3%) | 88.3% (79.2% to 94.8%) | 80.9% (72.7% to 87.8%) |
| GBM + Google | 88.1% (84.8% to 90.9%) | 85.7% (82.5% to 88.4%) | 86.7% (82.3% to 90.2%) | 89.3% (80.3% to 96.0%) | 92.2% (84.0% to 97.4%) | 76.5% (67.8% to 84.4%) |
| GBM, same formula without Google | 78.3% (74.2% to 81.9%) | 73.1% (69.2% to 76.7%) | 76.9% (71.7% to 81.5%) | 80.0% (69.6% to 89.3%) | 81.8% (71.8% to 89.6%) | 53.0% (43.5% to 62.6%) |
| GBM, tables only | 54.8% (50.1% to 59.4%) | 50.3% (46.1% to 54.4%) | 52.4% (46.2% to 58.2%) | 60.0% (48.7% to 72.0%) | 58.4% (46.8% to 68.8%) | 33.0% (24.3% to 42.1%) |
| GBM told the facts by hand | 93.8% (91.2% to 95.9%) | 93.0% (90.5% to 95.1%) | 97.2% (94.6% to 99.0%) | 76.0% (65.2% to 86.7%) | 98.7% (93.0% to 100.0%) | 89.6% (82.6% to 94.8%) |
| Google, tables only | 56.9% (52.2% to 61.4%) | 52.6% (48.5% to 57.0%) | 52.8% (46.9% to 58.5%) | 65.3% (54.0% to 76.0%) | 63.6% (52.5% to 74.0%) | 36.5% (27.8% to 45.6%) |
| Average of GBM and Google | 88.6% (85.3% to 91.3%) | 86.4% (83.3% to 89.3%) | 86.7% (82.3% to 90.2%) | 93.3% (85.3% to 98.7%) | 90.9% (82.4% to 96.1%) | 78.3% (69.9% to 86.1%) |
| The product's past return rate | 50.0% (45.3% to 54.7%) | 50.0% (45.9% to 54.1%) | 50.0% (44.2% to 55.8%) | 50.0% (39.0% to 61.0%) | 50.0% (39.1% to 60.9%) | 50.0% (41.0% to 59.0%) |
| True odds (the ceiling) | 97.7% (95.9% to 99.1%) | 97.7% (96.0% to 98.9%) | 98.2% (96.0% to 99.7%) | 98.7% (92.8% to 100.0%) | 94.8% (87.4% to 98.7%) | 97.4% (92.6% to 100.0%) |
| Google, no photos | 84.5% (80.8% to 87.9%) | 81.7% (78.3% to 85.0%) | 81.8% (76.9% to 85.9%) | 90.7% (82.0% to 97.3%) | 88.3% (79.2% to 94.8%) | 71.3% (62.5% to 79.1%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (45.6% to 54.9%) | 50.3% (46.1% to 54.4%) |
| More returns refused | 49.9% (45.2% to 54.5%) | 50.0% (45.9% to 54.1%) |
| More text by the customer | 51.5% (46.8% to 56.1%) | 50.9% (46.8% to 55.0%) |
| More conversations | 49.8% (45.1% to 54.4%) | 48.8% (44.7% to 53.0%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 121 | 0.71 (0.58 to 0.82) | 0.73 (0.61 to 0.83) | 0.43 (0.26 to 0.59) | 0.74 (0.62 to 0.84) |
| Runs into something told in words only | 101 | 0.70 (0.54 to 0.81) | 0.72 (0.56 to 0.82) | 0.36 (0.14 to 0.55) | 0.72 (0.57 to 0.83) |
| Runs into something told by photo only (few) | 2 | -1.00 | -1.00 | -1.00 | -1.00 |
| Runs into something told in words and by photo (few) | 18 | 0.63 (0.18 to 0.88) | 0.70 (0.32 to 0.92) | 0.65 (0.21 to 0.87) | 0.79 (0.43 to 0.96) |
| Runs into something never told | 162 | 0.72 (0.61 to 0.80) | 0.73 (0.62 to 0.81) | 0.68 (0.58 to 0.76) | 0.73 (0.62 to 0.81) |
| Runs into nothing | 6,010 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 522 | 0.84 (0.80 to 0.87) | 0.84 (0.80 to 0.87) | 0.73 (0.68 to 0.78) | 0.84 (0.80 to 0.87) |
| Last contact by email | 2,245 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 1,550 | 0.81 (0.79 to 0.83) | 0.83 (0.80 to 0.84) | 0.74 (0.71 to 0.77) | 0.82 (0.80 to 0.84) |
| Last contact by phone | 2,498 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,080 | 0.78 (0.75 to 0.81) | 0.79 (0.76 to 0.82) | 0.74 (0.71 to 0.77) | 0.79 (0.76 to 0.82) |
| 2 or 3 conversations | 1,718 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.73 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 1,772 | 0.82 (0.80 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.78) | 0.83 (0.82 to 0.85) |
| 8 or more conversations | 1,723 | 0.87 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.78 (0.76 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,245 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.75 (0.72 to 0.78) | 0.85 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 29 | 0.70 (0.32 to 0.87) | 0.75 (0.41 to 0.89) | 0.58 (0.19 to 0.79) | 0.76 (0.43 to 0.89) |
| Never denied a return | 5,048 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,309 | 0.84 (0.81 to 0.86) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.80) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 9 | 0.62 | 0.63 | 0.85 | 0.63 |
| No approved return left unsent | 4,984 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 795 | 0.75 (0.72 to 0.79) | 0.76 (0.72 to 0.80) | 0.70 (0.65 to 0.74) | 0.76 (0.72 to 0.79) |
| Customer for a year or more | 5,498 | 0.83 (0.82 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 377 | 0.70 (0.64 to 0.76) | 0.74 (0.68 to 0.79) | 0.63 (0.56 to 0.68) | 0.74 (0.68 to 0.78) |
| On sale for 3 months or more | 5,916 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 3,875 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.81 to 0.83) |
| At least one photo | 2,418 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 501 | 76.6% (72.7% to 80.3%) | 410 | 87.6% (84.0% to 90.5%) | 80.7% (76.6% to 84.4%) |
| told by photo only | 121 | 39.7% (31.4% to 48.8%) | 119 | 77.3% (69.0% to 84.9%) | 45.4% (36.7% to 54.3%) |
| told in words and by photo | 41 | 80.5% (65.8% to 92.5%) | 24 | 91.7% (74.2% to 100.0%) | 79.2% (59.5% to 95.8%) |
| never told | 157 | 3.2% (0.7% to 7.2%) | 0 | - | - |
| told less than 3 months ago | 50 | 68.0% (53.9% to 80.8%) | 25 | 96.0% (80.5% to 100.0%) | 84.0% (65.3% to 96.0%) |
| told 3 to 12 months ago | 149 | 73.8% (65.9% to 81.6%) | 124 | 87.9% (81.0% to 92.7%) | 71.0% (62.4% to 78.2%) |
| told 1 to 2 years ago | 149 | 69.1% (61.3% to 76.5%) | 129 | 85.3% (78.1% to 90.7%) | 78.3% (70.4% to 85.3%) |
| told more than 2 years ago | 315 | 69.2% (63.9% to 74.5%) | 275 | 83.6% (78.8% to 88.0%) | 70.5% (64.9% to 75.6%) |
| told by email | 269 | 67.7% (61.8% to 73.1%) | 234 | 84.2% (79.0% to 88.9%) | 69.2% (62.8% to 75.2%) |
| told by chat | 182 | 65.4% (58.2% to 72.1%) | 144 | 84.0% (77.2% to 90.3%) | 68.8% (60.8% to 76.4%) |
| told by phone | 212 | 77.4% (71.3% to 82.7%) | 175 | 88.6% (83.0% to 93.1%) | 81.7% (75.3% to 87.4%) |
| told no fact while being denied a return | 634 | 69.9% (66.1% to 73.4%) | 527 | 86.2% (82.9% to 88.8%) | 72.9% (68.9% to 76.7%) |
| told a fact while being denied a return (few) | 29 | 75.9% (57.9% to 89.7%) | 26 | 73.1% (53.8% to 88.5%) | 76.9% (58.0% to 92.3%) |
| told no fact about a return approved but never sent | 655 | 70.2% (66.6% to 73.9%) | 549 | 85.6% (82.4% to 88.5%) | 73.0% (69.2% to 76.7%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 108 | 72.2% (63.1% to 80.6%) | 96 | 87.5% (79.4% to 93.8%) | 78.1% (68.9% to 85.4%) |
| 2 or 3 conversations | 217 | 75.1% (69.0% to 81.1%) | 199 | 84.4% (78.7% to 88.9%) | 70.9% (64.2% to 76.9%) |
| 4 to 7 conversations | 201 | 67.7% (60.6% to 74.1%) | 164 | 87.2% (81.2% to 92.1%) | 79.3% (72.4% to 85.4%) |
| 8 or more conversations | 137 | 64.2% (55.7% to 72.9%) | 94 | 83.0% (74.1% to 90.4%) | 61.7% (51.6% to 72.3%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 53 | 9.4% (1.9% to 20.2%) | 32 | 65.6% (46.9% to 81.2%) | 84.4% (68.2% to 96.9%) | 104 | 1.0% (0.0% to 5.3%) |
| petite | 49 | 59.2% (43.8% to 72.0%) | 37 | 86.5% (72.0% to 97.3%) | 67.6% (51.3% to 83.8%) | 60 | 11.7% (4.9% to 22.3%) |
| tall | 49 | 61.2% (46.8% to 75.0%) | 33 | 81.8% (65.6% to 93.9%) | 69.7% (52.7% to 84.9%) | 38 | 0.0% (0.0% to 9.6%) |
| iphone_home | 38 | 73.7% (58.0% to 86.8%) | 35 | 88.6% (74.1% to 97.1%) | 94.3% (81.4% to 100.0%) | 51 | 0.0% (0.0% to 7.0%) |
| hates_assembly | 31 | 48.4% (29.0% to 65.2%) | 30 | 70.0% (52.1% to 86.7%) | 60.0% (42.3% to 76.7%) | 9 | 0.0% |
| hates_synthetics (few) | 29 | 75.9% (57.7% to 90.0%) | 23 | 95.7% (79.0% to 100.0%) | 87.0% (67.9% to 100.0%) | 75 | 4.0% (0.0% to 11.2%) |
| android_home (few) | 26 | 92.3% (75.9% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 100.0% (86.2% to 100.0%) | 39 | 0.0% (0.0% to 9.0%) |
| no_apps (few) | 26 | 92.3% (75.9% to 100.0%) | 26 | 100.0% (87.1% to 100.0%) | 96.2% (81.1% to 100.0%) | 15 | 6.7% (0.0% to 29.8%) |
| wide_feet (few) | 26 | 100.0% (87.1% to 100.0%) | 22 | 90.9% (72.2% to 100.0%) | 63.6% (40.9% to 81.8%) | 31 | 6.5% (0.0% to 20.8%) |
| wool_itch (few) | 21 | 95.2% (77.3% to 100.0%) | 15 | 93.3% (70.2% to 100.0%) | 66.7% (40.0% to 86.7%) | 58 | 0.0% (0.0% to 6.5%) |
| low_sugar (few) | 20 | 85.0% (64.0% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 60.0% (33.3% to 86.7%) | 13 | 0.0% (0.0% to 24.2%) |
| sleeps_hot (few) | 20 | 95.0% (76.4% to 100.0%) | 19 | 94.7% (75.4% to 100.0%) | 73.7% (51.2% to 89.5%) | 12 | 8.3% (0.0% to 35.4%) |
| tiny_counter (few) | 20 | 70.0% (48.1% to 90.0%) | 20 | 75.0% (53.1% to 90.0%) | 65.0% (43.3% to 85.0%) | 25 | 0.0% (0.0% to 13.3%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 20 | 0.0% (0.0% to 16.1%) |
| helps_parent (few) | 17 | 11.8% (0.0% to 34.3%) | 15 | 60.0% (33.3% to 80.2%) | 46.7% (20.0% to 73.3%) | 32 | 0.0% (0.0% to 11.7%) |
| vegan (few) | 17 | 100.0% (81.6% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 100.0% (75.8% to 100.0%) | 29 | 10.3% (0.0% to 26.4%) |
| between_sizes (few) | 16 | 68.8% (43.8% to 87.5%) | 14 | 78.6% (52.4% to 100.0%) | 64.3% (35.7% to 85.7%) | 53 | 13.2% (5.3% to 24.8%) |
| partner_vetoes (few) | 15 | 46.7% (20.0% to 78.6%) | 8 | 87.5% | 62.5% | 42 | 0.0% (0.0% to 9.2%) |
| small_hands (few) | 14 | 78.6% (52.4% to 100.0%) | 14 | 85.7% (60.1% to 100.0%) | 57.1% (28.6% to 85.7%) | 9 | 0.0% |
| nickel_allergy (few) | 13 | 92.3% (66.7% to 100.0%) | 11 | 90.9% (62.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 10 | 0.0% (0.0% to 27.8%) |
| no_outdoor_space (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 88.9% | 77.8% | 12 | 0.0% (0.0% to 24.2%) |
| fragrance_sensitive (few) | 12 | 100.0% (75.8% to 100.0%) | 9 | 100.0% | 66.7% | 16 | 0.0% (0.0% to 20.4%) |
| induction_hob (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 63.6% (35.4% to 90.9%) | 18 | 0.0% (0.0% to 18.4%) |
| back_injury (few) | 10 | 90.0% (59.6% to 100.0%) | 9 | 77.8% | 66.7% | 14 | 14.3% (0.0% to 39.9%) |
| gluten_free (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 88.9% | 10 | 0.0% (0.0% to 27.8%) |
| no_plastic_food (few) | 10 | 100.0% (72.2% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 8 | 0.0% |
| one_event (few) | 10 | 20.0% (0.0% to 51.0%) | 10 | 90.0% (59.6% to 100.0%) | 50.0% (20.0% to 80.0%) | 20 | 0.0% (0.0% to 18.4%) |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 11 | 0.0% (0.0% to 27.8%) |
| old_wiring (few) | 9 | 44.4% | 9 | 77.8% | 66.7% | 7 | 0.0% |
| picky_cat (few) | 9 | 55.6% | 8 | 75.0% | 75.0% | 11 | 18.2% (0.0% to 48.3%) |
| heavy_chewer (few) | 8 | 75.0% | 8 | 100.0% | 62.5% | 12 | 8.3% (0.0% to 35.4%) |
| weak_wifi (few) | 8 | 87.5% | 8 | 75.0% | 75.0% | 4 | 0.0% |
| low_vision (few) | 6 | 66.7% | 5 | 60.0% | 60.0% | 12 | 0.0% (0.0% to 25.9%) |
| mouthing_toddler (few) | 6 | 33.3% | 6 | 66.7% | 83.3% | 13 | 0.0% (0.0% to 24.2%) |
| narrow_feet (few) | 6 | 83.3% | 6 | 83.3% | 33.3% | 18 | 0.0% (0.0% to 18.4%) |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 14 | 7.1% (0.0% to 31.5%) |
| narrow_stairs (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 5 | 20.0% |
| noise_sensitive (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 13 | 0.0% (0.0% to 22.8%) |
| big_head (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| old_tv (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 7 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 7 | 14.3% |
| wrist_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 5,972 | 110 | 0.950 (0.931 to 0.966) | 59.1% (49.2% to 68.3%) | 1.0% (0.8% to 1.3%) |
| twins | 1,106 | 553 | 0.926 (0.910 to 0.941) | 72.3% (68.3% to 75.9%) | 2.9% (1.6% to 4.7%) |

### What the photos add

Everyday orders with a photo in view, 2,418: ranking score 0.769 (0.749 to 0.788) with photos, 0.778 (0.759 to 0.796) without, difference -0.009 (-0.015 to -0.002).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 410 | 87.6% (84.0% to 90.5%) | 87.6% (84.0% to 90.5%) | +0.0 (-1.2 to +1.2) |
| told by photo only | 119 | 77.3% (69.0% to 84.0%) | 59.7% (50.7% to 68.9%) | +17.6 (+10.0 to +25.2) |
| told in words and by photo (few) | 24 | 91.7% (74.2% to 100.0%) | 91.7% (74.2% to 100.0%) | +0.0 (-15.7 to +15.7) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 152 | 115 | -0.05 (-0.18 to +0.07) | +0.01 (-0.11 to +0.11) | -0.04 (-0.15 to +0.07) |
| twins, over or somebody else's, against all others | 152 | 401 | -0.13 (-0.23 to -0.03) | -0.05 (-0.14 to +0.03) | -0.08 (-0.17 to -0.01) |
| twins, over | 75 | 115 | -0.12 (-0.27 to +0.03) | +0.03 (-0.09 to +0.15) | -0.05 (-0.16 to +0.06) |
| twins, somebody else's | 77 | 115 | +0.03 (-0.13 to +0.20) | -0.01 (-0.15 to +0.12) | -0.03 (-0.16 to +0.11) |
| twins, no problem with this product | 286 | 115 | +0.12 (-0.00 to +0.23) | +0.08 (-0.02 to +0.19) | +0.07 (-0.04 to +0.17) |
| everyday, any | 486 | 5219 | +0.09 (+0.02 to +0.16) | +0.04 (-0.02 to +0.09) | +0.04 (-0.02 to +0.09) |
| everyday, over | 15 | 5219 | -0.05 (-0.36 to +0.28) | +0.13 (-0.10 to +0.38) | +0.06 (-0.15 to +0.30) |
| everyday, no problem with this product | 473 | 5219 | +0.09 (+0.03 to +0.16) | +0.03 (-0.02 to +0.09) | +0.04 (-0.02 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 7,399 | 0 | 0 | 51,559,999 | 5,246 | 41,510 | 0.64 |
| test | tables | 7,400 | 0 | 0 | 30,912,324 | 3,279 | 24,889 | 0.48 |
| test | no_photos | 2,856 | 0 | 0 | 26,160,951 | 7,824 | 39,870 | 0.58 |
| past | messy | 3,785 | 0 | 0 | 15,975,210 | 3,164 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KVN5B3MJAZW | TV Stand for up to 65 in, Storage Cabinets | 24% | 28% | 46% | 31% | 36% | no |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 22% | 26% | no |
| Twins: told something that is no problem with this product | KWCNNS9NFS2 | Men's Running Shoes, Extra Wide | 23% | 22% | 21% | 21% | 16% | no |
| Twins: told only old news or somebody else's problem | KMJH5W4GEE7 | Aluminum Moka Pot, 6 Cup | 10% | 11% | 15% | 11% | 12% | no |
| Twins: told nothing on the subject | KAMDVJS62EF | Bluetooth Item Trackers for Android, 4-Pack | 13% | 14% | 17% | 13% | 10% | no |
| Everyday: runs into something told in words | K8REJF5ZQ5Y | Men's Slim Fit Oxford Shirt, Button-Down Collar | 22% | 28% | 39% | 33% | 34% | no |
| Everyday: runs into something a photo showed | KBMQFGM5AJE | Gold-Tone Hoop Earrings, 3 Pairs | 6% | 6% | 37% | 9% | 16% | no |
| Everyday: runs into something never told | K8KPGJE668T | Bagless Upright Vacuum | 15% | 14% | 28% | 13% | 77% | yes |
| Everyday: a false lead | KRBJ32VA7KY | Organic Quinoa and Lentil Mix, 4 lb | 4% | 3% | 14% | 4% | 1% | no |
| Everyday: runs into nothing and came back | KA6TK4H8958 | Women's Mohair-Blend Cardigan | 23% | 22% | 20% | 20% | 19% | yes |
| Everyday: runs into nothing and was kept | KNMVABJN2CY | Wired Keyboard and Mouse Combo | 15% | 15% | 11% | 14% | 9% | no |
| All test orders: the customer told a fact while being denied a return | KX5J33KAMMF | Men's Tall Oxford Shirt | 27% | 33% | 23% | 31% | 79% | yes |
