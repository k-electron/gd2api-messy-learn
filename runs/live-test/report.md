# Report: live-test

> **PROVISIONAL: 8,913 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 4,579 of 9,410 past orders.**

Made 2026-12-31 08:28 UTC from 8,913 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.089 to -0.073), n = 7,583 of 3,377 customers<br>What M1 can show is limited: 146 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.089 to -0.073), n = 7,583 of 3,377 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.003 to +0.000), n = 7,583 of 3,377 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.005 to +0.003). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.030 to -0.019), n = 7,583 of 3,377 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.5% (84.4% to 90.3%), n = 526<br>Google minus GBM, hard twins: right twins +8.4 (+4.5 to +12.4) points, n = 526<br>Hard pairs whose other customer told of something harmless here, 345: Google 85.8% (81.7% to 89.3%), GBM 78.0% (73.3% to 82.0%).<br>Hard pairs whose other customer told of something over, and said so, 92: Google 91.3% (83.8% to 96.7%), GBM 80.4% (71.2% to 88.0%).<br>Of these, an agent answered that it does not stand in the way, 49: Google 89.8% (78.2% to 98.0%), GBM 73.5% (59.7% to 85.7%).<br>Of these, an agent did not answer that it does not stand in the way, 43: Google 93.0% (81.4% to 100.0%), GBM 88.4% (75.5% to 97.7%).<br>Hard pairs whose other customer told of somebody else's problem, 89: Google 89.9% (81.9% to 95.5%), GBM 82.0% (72.8% to 89.9%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.1 to 3.8) points, n = 7,583 of 3,377 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.1 to +3.8) points, n = 7,583 of 3,377 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 81.9% (72.9% to 89.4%), n = 94<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 66.0% (55.9% to 75.5%), n = 94<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +16.0 (+8.0 to +24.5) points, n = 94<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 94 pairs: 81.9% (72.9% to 89.4%) with photos, 66.0% (55.9% to 75.5%) without. The photos move Google from the wrong customer to the right one in 16 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 60 pairs remain without the 34 in which a customer's words describe another view than the picture: 80.0% (68.2% to 90.0%) with photos, 61.7% (49.0% to 73.3%) without. The photos move Google from the wrong customer to the right one in 12 pairs and from the right one to the wrong one in 1.<br>All 103 hard pairs told by photo only: 83.5% (75.1% to 90.3%) with photos, 68.0% (58.4% to 76.7%) without. The photos move Google from the wrong customer to the right one in 17 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.4% (44.8% to 63.7%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.020 (-0.138 to 0.096), n = 139 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.000 (-0.002 to +0.002), n = 7,583 of 3,377 customers<br>The gain is too small to matter. |

## Everyday orders: 7,583, of 3,377 customers

Orders of one customer are alike, so they tell as much as 5,082 independent orders would about the true odds, and as 6,978 about what came back.

14.1% (13.3% to 15.0%) came back. Saying that of every order would give a log loss of 0.407 (0.392 to 0.423).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.828 (0.818 to 0.837) | 0.745 (0.730 to 0.761) | 0.359 (0.345 to 0.373) | 0.4 (0.3 to 0.7) | +0.4 (+0.1 to +0.7) |
| GBM | 0.838 (0.828 to 0.846) | 0.749 (0.734 to 0.765) | 0.357 (0.343 to 0.371) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google | 0.756 (0.745 to 0.768) | 0.724 (0.707 to 0.741) | 0.377 (0.364 to 0.391) | 3.4 (3.1 to 3.8) | +3.4 (+3.1 to +3.8) |
| GBM + Google | 0.836 (0.827 to 0.845) | 0.749 (0.733 to 0.765) | 0.357 (0.343 to 0.371) | 0.5 (0.4 to 0.8) | +0.1 (-0.2 to +0.4) |
| GBM, same formula without Google | 0.838 (0.828 to 0.846) | 0.749 (0.734 to 0.765) | 0.357 (0.343 to 0.371) | 0.5 (0.4 to 0.8) | -0.0 (-0.3 to +0.2) |
| GBM, tables only | 0.837 (0.828 to 0.846) | 0.747 (0.731 to 0.762) | 0.358 (0.344 to 0.372) | 0.4 (0.3 to 0.7) | +0.4 (+0.1 to +0.6) |
| GBM told the facts by hand | 0.839 (0.830 to 0.848) | 0.753 (0.737 to 0.768) | 0.355 (0.341 to 0.369) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google, tables only | 0.781 (0.770 to 0.792) | 0.727 (0.711 to 0.744) | 0.368 (0.354 to 0.382) | 1.2 (1.0 to 1.5) | +1.1 (+0.8 to +1.4) |
| Average of GBM and Google | 0.813 (0.803 to 0.823) | 0.741 (0.725 to 0.757) | 0.362 (0.349 to 0.375) | 1.8 (1.5 to 2.1) | +1.8 (+1.5 to +2.1) |
| The product's past return rate | 0.765 (0.752 to 0.776) | 0.720 (0.704 to 0.736) | 0.369 (0.355 to 0.384) | 0.3 (0.2 to 0.7) | +0.2 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.794 to 0.822) | 0.318 (0.305 to 0.333) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.013 to -0.007) | -0.004 (-0.007 to -0.001) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.071 (+0.063 to +0.080) | +0.021 (+0.013 to +0.029) | -0.018 (-0.023 to -0.013) |
| Regression minus GBM + Google | -0.009 (-0.012 to -0.005) | -0.004 (-0.007 to -0.000) | +0.002 (+0.000 to +0.003) |
| GBM minus Google | +0.081 (+0.073 to +0.089) | +0.025 (+0.018 to +0.033) | -0.020 (-0.025 to -0.015) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.003) | +0.000 (-0.001 to +0.002) | -0.000 (-0.001 to +0.001) |
| Google minus GBM + Google | -0.080 (-0.087 to -0.073) | -0.025 (-0.032 to -0.019) | +0.020 (+0.016 to +0.024) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.6% (14.8% to 16.4%) | 28.1% (27.0% to 29.0%) | 46.2% (45.1% to 47.4%) |
| GBM | 16.4% (15.6% to 17.2%) | 28.6% (27.6% to 29.6%) | 47.2% (46.2% to 48.3%) |
| Google | 14.1% (13.4% to 15.0%) | 26.2% (25.0% to 27.2%) | 43.7% (42.5% to 44.9%) |
| GBM + Google | 16.3% (15.6% to 17.2%) | 28.6% (27.6% to 29.6%) | 47.0% (46.0% to 48.2%) |
| GBM, same formula without Google | 16.4% (15.6% to 17.2%) | 28.6% (27.6% to 29.6%) | 47.2% (46.2% to 48.3%) |
| GBM, tables only | 16.1% (15.2% to 16.9%) | 28.2% (27.2% to 29.2%) | 46.7% (45.6% to 47.8%) |
| GBM told the facts by hand | 16.8% (16.1% to 17.7%) | 28.8% (27.9% to 29.8%) | 47.4% (46.4% to 48.5%) |
| Google, tables only | 15.0% (14.2% to 15.8%) | 26.3% (25.3% to 27.5%) | 44.4% (43.3% to 45.6%) |
| Average of GBM and Google | 15.8% (14.9% to 16.6%) | 27.6% (26.6% to 28.7%) | 46.3% (45.1% to 47.3%) |
| The product's past return rate | 13.1% (12.3% to 14.0%) | 24.0% (22.9% to 25.1%) | 42.8% (41.6% to 44.0%) |
| True odds (the ceiling) | 24.9% (24.4% to 25.5%) | 39.1% (38.3% to 39.8%) | 56.6% (55.8% to 57.4%) |

## Twin orders: 1,330, of 1,330 customers

25.0% (22.9% to 27.1%) came back. Saying that of every order would give a log loss of 0.562 (0.540 to 0.586).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.532 (0.498 to 0.565) | 0.627 (0.595 to 0.658) | 0.573 (0.536 to 0.611) | 8.4 (7.9 to 9.1) | -8.4 (-9.0 to -7.9) |
| GBM | 0.668 (0.639 to 0.694) | 0.669 (0.638 to 0.701) | 0.542 (0.507 to 0.577) | 6.7 (6.2 to 7.3) | -6.7 (-7.3 to -6.2) |
| Google | 0.653 (0.624 to 0.680) | 0.666 (0.633 to 0.696) | 0.600 (0.569 to 0.631) | 8.7 (7.8 to 9.9) | +8.5 (+7.4 to +9.7) |
| GBM + Google | 0.731 (0.706 to 0.754) | 0.690 (0.659 to 0.721) | 0.524 (0.494 to 0.556) | 5.0 (4.5 to 5.6) | -5.0 (-5.6 to -4.5) |
| GBM, same formula without Google | 0.668 (0.639 to 0.694) | 0.669 (0.638 to 0.701) | 0.543 (0.508 to 0.579) | 7.2 (6.6 to 7.7) | -7.2 (-7.7 to -6.6) |
| GBM, tables only | 0.538 (0.504 to 0.571) | 0.624 (0.590 to 0.655) | 0.575 (0.538 to 0.614) | 8.8 (8.3 to 9.4) | -8.8 (-9.4 to -8.2) |
| GBM told the facts by hand | 0.793 (0.773 to 0.812) | 0.712 (0.681 to 0.743) | 0.508 (0.480 to 0.536) | 1.4 (1.0 to 2.1) | -1.4 (-2.0 to -0.9) |
| Google, tables only | 0.531 (0.493 to 0.564) | 0.624 (0.591 to 0.655) | 0.573 (0.535 to 0.611) | 7.1 (6.5 to 7.8) | -6.6 (-7.3 to -6.0) |
| Average of GBM and Google | 0.702 (0.676 to 0.727) | 0.683 (0.651 to 0.713) | 0.525 (0.498 to 0.552) | 2.7 (2.1 to 3.5) | +0.9 (+0.1 to +1.7) |
| The product's past return rate | 0.486 (0.450 to 0.518) | 0.606 (0.575 to 0.637) | 0.582 (0.544 to 0.620) | 8.9 (8.3 to 9.5) | -8.9 (-9.5 to -8.3) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.773 (0.745 to 0.801) | 0.471 (0.442 to 0.500) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.135 (-0.152 to -0.119) | -0.042 (-0.057 to -0.028) | +0.031 (+0.023 to +0.039) |
| Regression minus Google | -0.120 (-0.157 to -0.085) | -0.039 (-0.073 to -0.004) | -0.027 (-0.063 to +0.010) |
| Regression minus GBM + Google | -0.198 (-0.219 to -0.179) | -0.063 (-0.082 to -0.045) | +0.048 (+0.037 to +0.060) |
| GBM minus Google | +0.015 (-0.017 to +0.046) | +0.004 (-0.026 to +0.033) | -0.058 (-0.091 to -0.024) |
| GBM minus GBM + Google | -0.063 (-0.071 to -0.055) | -0.021 (-0.030 to -0.013) | +0.017 (+0.012 to +0.023) |
| Google minus GBM + Google | -0.078 (-0.105 to -0.052) | -0.024 (-0.048 to -0.002) | +0.075 (+0.046 to +0.104) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.0% (7.9% to 9.9%) | 17.5% (16.1% to 18.8%) | 31.1% (29.4% to 32.7%) |
| GBM | 10.0% (9.2% to 11.1%) | 20.1% (18.6% to 21.3%) | 36.1% (34.3% to 37.5%) |
| Google | 8.4% (7.4% to 9.2%) | 17.3% (16.1% to 18.4%) | 31.9% (30.4% to 33.5%) |
| GBM + Google | 11.5% (10.6% to 12.3%) | 20.5% (19.5% to 21.8%) | 37.3% (35.7% to 38.7%) |
| GBM, same formula without Google | 10.0% (9.2% to 11.1%) | 20.1% (18.6% to 21.3%) | 36.1% (34.3% to 37.5%) |
| GBM, tables only | 8.8% (7.9% to 9.8%) | 17.4% (16.0% to 18.9%) | 31.5% (29.8% to 33.2%) |
| GBM told the facts by hand | 11.5% (10.8% to 12.4%) | 22.8% (21.7% to 23.8%) | 39.6% (38.2% to 41.0%) |
| Google, tables only | 8.3% (7.2% to 9.4%) | 17.3% (16.0% to 18.7%) | 32.3% (30.6% to 33.9%) |
| Average of GBM and Google | 11.3% (10.4% to 12.2%) | 19.7% (18.5% to 21.0%) | 34.4% (32.8% to 35.8%) |
| The product's past return rate | 8.5% (8.0% to 9.2%) | 16.4% (15.5% to 17.3%) | 29.9% (28.7% to 31.3%) |
| True odds (the ceiling) | 14.6% (14.1% to 15.0%) | 26.6% (25.7% to 27.3%) | 46.1% (45.0% to 47.1%) |

## Twins: 665 pairs, 526 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 526 | All pairs, 665 | The other customer told something that is no problem with this product, 345 | The other customer told only of something that is over, and said so, 92 | The other customer told only of somebody else's problem, 89 | The other customer told nothing on the subject, 139 |
|---|---|---|---|---|---|---|
| Regression | 54.8% (50.5% to 59.1%) | 51.1% (47.3% to 54.9%) | 54.8% (49.0% to 60.0%) | 54.4% (43.5% to 64.2%) | 55.1% (43.8% to 65.2%) | 37.4% (28.8% to 45.7%) |
| GBM | 79.1% (75.4% to 82.5%) | 74.1% (70.7% to 77.4%) | 78.0% (73.3% to 82.0%) | 80.4% (71.2% to 88.0%) | 82.0% (72.8% to 89.9%) | 55.4% (46.8% to 64.0%) |
| Google | 87.5% (84.4% to 90.3%) | 86.6% (83.8% to 89.2%) | 85.8% (81.7% to 89.3%) | 91.3% (83.8% to 95.7%) | 89.9% (81.9% to 95.5%) | 83.5% (76.4% to 89.2%) |
| GBM + Google | 88.6% (85.6% to 91.2%) | 86.3% (83.5% to 88.9%) | 87.0% (82.9% to 90.4%) | 90.2% (82.4% to 95.7%) | 93.3% (86.1% to 97.8%) | 77.7% (70.1% to 84.2%) |
| GBM, same formula without Google | 79.1% (75.4% to 82.5%) | 74.1% (70.7% to 77.4%) | 78.0% (73.3% to 82.0%) | 80.4% (71.2% to 88.0%) | 82.0% (72.8% to 89.9%) | 55.4% (46.8% to 64.0%) |
| GBM, tables only | 55.1% (50.9% to 59.3%) | 50.8% (47.0% to 54.6%) | 53.3% (48.1% to 58.5%) | 59.8% (48.9% to 69.2%) | 57.3% (46.9% to 67.4%) | 34.5% (26.6% to 42.8%) |
| GBM told the facts by hand | 93.9% (91.5% to 95.8%) | 93.2% (91.1% to 95.2%) | 97.1% (94.8% to 98.8%) | 77.2% (67.6% to 85.9%) | 98.9% (93.9% to 100.0%) | 90.6% (84.7% to 95.0%) |
| Google, tables only | 56.3% (51.9% to 60.7%) | 52.5% (48.7% to 56.2%) | 52.8% (47.5% to 58.3%) | 65.2% (54.4% to 75.0%) | 60.7% (50.3% to 70.8%) | 38.1% (30.2% to 46.4%) |
| Average of GBM and Google | 89.0% (86.0% to 91.6%) | 87.4% (84.6% to 89.8%) | 87.2% (83.2% to 90.7%) | 92.4% (85.1% to 96.7%) | 92.1% (84.6% to 96.6%) | 81.3% (74.0% to 87.8%) |
| The product's past return rate | 50.0% (45.7% to 54.3%) | 50.0% (46.2% to 53.8%) | 50.0% (44.8% to 55.2%) | 50.0% (40.0% to 60.0%) | 50.0% (39.8% to 60.2%) | 50.0% (41.8% to 58.2%) |
| True odds (the ceiling) | 97.9% (96.3% to 99.1%) | 97.9% (96.5% to 99.0%) | 98.6% (96.7% to 99.7%) | 98.9% (94.1% to 100.0%) | 94.4% (87.5% to 98.9%) | 97.8% (93.8% to 100.0%) |
| Google, no photos | 84.2% (80.9% to 87.5%) | 82.4% (79.3% to 85.3%) | 81.7% (77.3% to 85.5%) | 90.2% (82.4% to 95.7%) | 87.6% (79.2% to 94.4%) | 75.5% (67.8% to 82.7%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (45.9% to 54.4%) | 50.2% (46.4% to 54.0%) |
| More returns refused | 49.9% (45.6% to 54.2%) | 50.0% (46.2% to 53.8%) |
| More text by the customer | 50.9% (46.4% to 55.1%) | 50.3% (46.3% to 54.1%) |
| More conversations | 50.8% (46.5% to 55.0%) | 50.1% (46.3% to 53.9%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 146 | 0.70 (0.58 to 0.80) | 0.73 (0.61 to 0.82) | 0.39 (0.23 to 0.53) | 0.74 (0.62 to 0.82) |
| Runs into something told in words only | 124 | 0.70 (0.56 to 0.80) | 0.71 (0.57 to 0.82) | 0.35 (0.17 to 0.51) | 0.71 (0.58 to 0.82) |
| Runs into something told by photo only (few) | 3 | -1.00 | -1.00 | -1.00 | -1.00 |
| Runs into something told in words and by photo (few) | 19 | 0.63 (0.17 to 0.88) | 0.69 (0.25 to 0.92) | 0.63 (0.21 to 0.84) | 0.79 (0.41 to 0.96) |
| Runs into something never told | 197 | 0.72 (0.62 to 0.79) | 0.73 (0.63 to 0.80) | 0.70 (0.60 to 0.77) | 0.73 (0.64 to 0.80) |
| Runs into nothing | 7,240 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.84) |
| False lead: told, but said to be over, or no problem here | 622 | 0.84 (0.81 to 0.87) | 0.84 (0.80 to 0.87) | 0.73 (0.68 to 0.77) | 0.84 (0.80 to 0.86) |
| Last contact by email | 2,692 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.84) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.84) |
| Last contact by chat | 1,875 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.74 (0.72 to 0.77) | 0.83 (0.81 to 0.84) |
| Last contact by phone | 3,016 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,289 | 0.78 (0.75 to 0.80) | 0.79 (0.77 to 0.82) | 0.74 (0.71 to 0.77) | 0.79 (0.77 to 0.82) |
| 2 or 3 conversations | 2,062 | 0.82 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.75 (0.73 to 0.78) | 0.83 (0.80 to 0.84) |
| 4 to 7 conversations | 2,159 | 0.82 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,073 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,520 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.74 (0.72 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return (few) | 37 | 0.65 (0.33 to 0.83) | 0.74 (0.46 to 0.88) | 0.59 (0.27 to 0.78) | 0.73 (0.47 to 0.87) |
| Never denied a return | 6,063 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.75 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,586 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.80) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 12 | 0.61 | 0.64 | 0.78 | 0.69 |
| No approved return left unsent | 5,997 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 968 | 0.76 (0.72 to 0.79) | 0.76 (0.73 to 0.79) | 0.70 (0.67 to 0.74) | 0.76 (0.73 to 0.79) |
| Customer for a year or more | 6,615 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| On sale for less than 3 months | 469 | 0.71 (0.65 to 0.75) | 0.74 (0.69 to 0.78) | 0.62 (0.56 to 0.68) | 0.74 (0.69 to 0.78) |
| On sale for 3 months or more | 7,114 | 0.84 (0.83 to 0.84) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 4,666 | 0.82 (0.80 to 0.83) | 0.83 (0.81 to 0.84) | 0.75 (0.74 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 2,917 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.76 (0.74 to 0.78) | 0.85 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 609 | 75.7% (72.0% to 79.0%) | 496 | 88.3% (85.2% to 90.9%) | 81.7% (78.0% to 85.1%) |
| told by photo only | 144 | 42.4% (34.6% to 50.7%) | 141 | 79.4% (72.0% to 85.8%) | 46.8% (38.8% to 55.3%) |
| told in words and by photo | 46 | 78.3% (64.2% to 89.4%) | 28 | 92.9% (77.3% to 100.0%) | 78.6% (60.5% to 92.9%) |
| never told | 191 | 2.6% (0.5% to 6.0%) | 0 | - | - |
| told less than 3 months ago | 57 | 68.4% (55.3% to 80.0%) | 30 | 96.7% (83.3% to 100.0%) | 86.7% (70.3% to 96.7%) |
| told 3 to 12 months ago | 184 | 72.3% (65.2% to 78.8%) | 153 | 89.5% (83.7% to 94.1%) | 71.9% (64.3% to 78.5%) |
| told 1 to 2 years ago | 178 | 70.2% (63.1% to 77.1%) | 153 | 85.6% (79.2% to 90.8%) | 78.4% (71.3% to 84.3%) |
| told more than 2 years ago | 380 | 68.7% (63.8% to 73.4%) | 329 | 84.8% (80.5% to 88.4%) | 72.0% (66.6% to 76.9%) |
| told by email | 322 | 67.1% (61.7% to 72.5%) | 282 | 85.8% (81.3% to 90.1%) | 69.2% (63.5% to 74.8%) |
| told by chat | 216 | 64.3% (57.6% to 71.2%) | 169 | 85.2% (79.1% to 89.9%) | 70.4% (63.1% to 77.5%) |
| told by phone | 261 | 77.8% (72.2% to 82.6%) | 214 | 88.8% (83.9% to 92.5%) | 83.6% (78.1% to 88.8%) |
| told no fact while being denied a return | 755 | 69.7% (66.2% to 73.0%) | 626 | 87.1% (84.2% to 89.8%) | 73.8% (70.2% to 77.1%) |
| told a fact while being denied a return | 44 | 72.7% (58.1% to 86.4%) | 39 | 79.5% (64.5% to 92.3%) | 79.5% (64.5% to 92.3%) |
| told no fact about a return approved but never sent | 789 | 69.8% (66.5% to 73.0%) | 659 | 86.8% (84.0% to 89.4%) | 74.1% (70.6% to 77.5%) |
| told a fact about a return approved but never sent (few) | 10 | 70.0% | 6 | 66.7% | 83.3% |
| 1 conversation | 127 | 70.1% (61.6% to 78.0%) | 114 | 87.7% (80.4% to 93.0%) | 79.0% (70.6% to 86.0%) |
| 2 or 3 conversations | 258 | 75.2% (69.6% to 80.2%) | 238 | 86.1% (81.2% to 90.3%) | 72.3% (66.3% to 78.1%) |
| 4 to 7 conversations | 244 | 68.8% (62.7% to 75.1%) | 199 | 87.4% (82.1% to 92.0%) | 79.4% (73.2% to 84.9%) |
| 8 or more conversations | 170 | 62.9% (55.0% to 70.4%) | 114 | 85.1% (77.4% to 91.2%) | 64.0% (54.9% to 72.8%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 63 | 9.5% (3.2% to 19.3%) | 38 | 68.4% (52.5% to 84.2%) | 86.8% (72.7% to 97.4%) | 129 | 1.6% (0.0% to 8.2%) |
| petite | 60 | 58.3% (45.6% to 70.1%) | 44 | 86.4% (73.3% to 95.5%) | 68.2% (53.4% to 81.8%) | 67 | 11.9% (4.4% to 21.9%) |
| tall | 55 | 63.6% (49.9% to 76.8%) | 36 | 83.3% (68.1% to 94.4%) | 72.2% (56.0% to 86.1%) | 45 | 2.2% (0.0% to 11.6%) |
| iphone_home | 44 | 77.3% (63.0% to 88.6%) | 40 | 87.5% (73.9% to 97.5%) | 95.0% (83.5% to 100.0%) | 60 | 1.7% (0.0% to 8.9%) |
| hates_assembly | 41 | 53.7% (36.6% to 68.3%) | 40 | 75.0% (59.8% to 87.5%) | 67.5% (52.0% to 80.0%) | 14 | 0.0% (0.0% to 21.5%) |
| hates_synthetics | 35 | 71.4% (54.8% to 86.1%) | 29 | 93.1% (78.0% to 100.0%) | 86.2% (69.4% to 96.5%) | 91 | 4.4% (1.0% to 10.9%) |
| android_home | 32 | 90.6% (75.8% to 100.0%) | 29 | 96.5% (82.8% to 100.0%) | 96.5% (82.8% to 100.0%) | 47 | 0.0% (0.0% to 7.6%) |
| no_apps | 31 | 93.5% (79.3% to 100.0%) | 31 | 100.0% (89.0% to 100.0%) | 96.8% (83.8% to 100.0%) | 19 | 5.3% (0.0% to 24.6%) |
| wool_itch | 31 | 93.5% (79.3% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 56.5% (36.8% to 78.3%) | 69 | 1.5% (0.0% to 7.8%) |
| wide_feet (few) | 29 | 100.0% (88.3% to 100.0%) | 23 | 91.3% (73.2% to 100.0%) | 65.2% (44.9% to 82.6%) | 38 | 7.9% (0.0% to 20.9%) |
| tiny_counter (few) | 25 | 60.0% (40.0% to 80.0%) | 24 | 75.0% (55.1% to 91.7%) | 70.8% (50.0% to 87.5%) | 26 | 0.0% (0.0% to 12.9%) |
| sleeps_hot (few) | 24 | 95.8% (79.8% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 78.3% (58.1% to 91.3%) | 14 | 7.1% (0.0% to 31.5%) |
| low_sugar (few) | 22 | 86.4% (66.7% to 100.0%) | 17 | 100.0% (81.6% to 100.0%) | 64.7% (41.2% to 88.2%) | 16 | 0.0% (0.0% to 20.4%) |
| vegan (few) | 22 | 95.5% (78.2% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 100.0% (79.6% to 100.0%) | 35 | 8.6% (0.0% to 22.4%) |
| helps_parent (few) | 21 | 9.5% (0.0% to 28.9%) | 19 | 57.9% (36.3% to 79.0%) | 52.6% (31.6% to 73.7%) | 36 | 0.0% (0.0% to 10.4%) |
| partner_vetoes (few) | 21 | 38.1% (18.2% to 60.1%) | 13 | 92.3% (66.7% to 100.0%) | 69.2% (42.4% to 92.3%) | 49 | 0.0% (0.0% to 8.2%) |
| between_sizes (few) | 20 | 70.0% (48.1% to 85.5%) | 17 | 82.3% (59.0% to 100.0%) | 70.6% (46.9% to 94.1%) | 66 | 13.6% (5.9% to 24.8%) |
| no_drilling (few) | 20 | 100.0% (83.9% to 100.0%) | 18 | 94.4% (74.2% to 100.0%) | 72.2% (49.1% to 94.4%) | 21 | 0.0% (0.0% to 15.5%) |
| small_hands (few) | 18 | 83.3% (60.8% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 64.7% (41.2% to 88.2%) | 9 | 0.0% |
| induction_hob (few) | 16 | 100.0% (80.6% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 53.3% (26.7% to 80.0%) | 22 | 0.0% (0.0% to 15.5%) |
| fragrance_sensitive (few) | 15 | 100.0% (79.6% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 58.3% (31.9% to 83.3%) | 17 | 0.0% (0.0% to 19.4%) |
| nickel_allergy (few) | 14 | 92.9% (68.5% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 41.7% (16.7% to 68.0%) | 10 | 0.0% (0.0% to 27.8%) |
| no_outdoor_space (few) | 14 | 100.0% (78.5% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| no_plastic_food (few) | 13 | 100.0% (77.2% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 83.3% (55.2% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| back_injury (few) | 11 | 90.9% (62.3% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 18 | 11.1% (0.0% to 32.8%) |
| big_dog (few) | 11 | 90.9% (62.3% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 13 | 0.0% (0.0% to 24.2%) |
| one_event (few) | 11 | 18.2% (0.0% to 47.7%) | 11 | 81.8% (52.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 24 | 0.0% (0.0% to 15.5%) |
| gluten_free (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 88.9% | 12 | 0.0% (0.0% to 24.2%) |
| old_wiring (few) | 10 | 40.0% (10.0% to 70.0%) | 10 | 80.0% (49.0% to 100.0%) | 70.0% (39.7% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| picky_cat (few) | 9 | 55.6% | 8 | 75.0% | 75.0% | 15 | 13.3% (0.0% to 38.7%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 4 | 0.0% |
| heavy_chewer (few) | 8 | 75.0% | 8 | 100.0% | 62.5% | 14 | 7.1% (0.0% to 31.5%) |
| narrow_feet (few) | 8 | 75.0% | 8 | 87.5% | 50.0% | 21 | 0.0% (0.0% to 16.1%) |
| low_vision (few) | 7 | 71.4% | 6 | 66.7% | 50.0% | 14 | 0.0% (0.0% to 22.8%) |
| small_apartment (few) | 7 | 71.4% | 6 | 100.0% | 100.0% | 17 | 5.9% (0.0% to 27.0%) |
| mouthing_toddler (few) | 6 | 33.3% | 6 | 66.7% | 83.3% | 14 | 0.0% (0.0% to 22.8%) |
| big_head (few) | 5 | 100.0% | 5 | 100.0% | 80.0% | 4 | 0.0% |
| noise_sensitive (few) | 5 | 60.0% | 5 | 80.0% | 60.0% | 14 | 0.0% (0.0% to 21.5%) |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 7 | 42.9% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 10 | 0.0% (0.0% to 27.8%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 9 | 11.1% |
| wrist_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 7,196 | 134 | 0.949 (0.929 to 0.965) | 58.2% (49.0% to 67.4%) | 1.1% (0.8% to 1.3%) |
| twins | 1,330 | 665 | 0.928 (0.913 to 0.941) | 72.2% (68.7% to 75.8%) | 3.0% (1.8% to 4.6%) |

### What the photos add

Everyday orders with a photo in view, 2,917: ranking score 0.764 (0.744 to 0.782) with photos, 0.774 (0.755 to 0.790) without, difference -0.009 (-0.016 to -0.004).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 496 | 88.3% (85.2% to 91.1%) | 88.3% (85.2% to 91.1%) | +0.0 (-1.0 to +1.0) |
| told by photo only | 141 | 79.4% (72.0% to 85.8%) | 59.6% (51.3% to 68.1%) | +19.9 (+12.6 to +27.0) |
| told in words and by photo (few) | 28 | 92.9% (77.3% to 100.0%) | 92.9% (77.3% to 100.0%) | +0.0 (-13.9 to +13.9) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 181 | 139 | -0.02 (-0.14 to +0.10) | +0.01 (-0.09 to +0.12) | -0.04 (-0.13 to +0.06) |
| twins, over or somebody else's, against all others | 181 | 484 | -0.11 (-0.21 to -0.01) | -0.06 (-0.14 to +0.01) | -0.10 (-0.18 to -0.03) |
| twins, over | 92 | 139 | -0.06 (-0.19 to +0.09) | +0.04 (-0.07 to +0.15) | -0.04 (-0.15 to +0.06) |
| twins, somebody else's | 89 | 139 | +0.03 (-0.12 to +0.17) | -0.02 (-0.14 to +0.10) | -0.03 (-0.15 to +0.09) |
| twins, no problem with this product | 345 | 139 | +0.13 (+0.02 to +0.24) | +0.11 (+0.02 to +0.21) | +0.10 (+0.00 to +0.20) |
| everyday, any | 577 | 6294 | +0.09 (+0.03 to +0.16) | +0.05 (-0.01 to +0.10) | +0.05 (-0.00 to +0.10) |
| everyday, over | 21 | 6294 | +0.04 (-0.24 to +0.30) | +0.22 (-0.01 to +0.43) | +0.16 (-0.03 to +0.34) |
| everyday, no problem with this product | 559 | 6294 | +0.10 (+0.03 to +0.16) | +0.05 (-0.01 to +0.10) | +0.05 (-0.00 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 8,913 | 0 | 0 | 62,106,686 | 5,258 | 41,510 | 0.63 |
| test | tables | 8,915 | 0 | 0 | 37,184,958 | 3,283 | 25,240 | 0.48 |
| test | no_photos | 3,447 | 0 | 0 | 31,461,972 | 7,830 | 39,870 | 0.58 |
| past | messy | 4,579 | 0 | 0 | 19,325,802 | 3,173 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KFH6AWMSPGK | Men's Pleated Wool Trousers | 40% | 43% | 46% | 41% | 50% | yes |
| Twins: told by photo only | KY533DGT95S | Standalone VR Headset, 128 GB | 26% | 23% | 31% | 24% | 68% | yes |
| Twins: told something that is no problem with this product | KDRCWSYFQBC | Men's Tall Chinos | 20% | 20% | 20% | 20% | 7% | no |
| Twins: told only old news or somebody else's problem | KH44CZAYRKH | Wet Cat Food Variety Pack, 24 x 3 oz | 4% | 4% | 15% | 5% | 2% | no |
| Twins: told nothing on the subject | KAE85DXY9R6 | Learning Thermostat, Color Display | 17% | 17% | 16% | 17% | 10% | no |
| Everyday: runs into something told in words | K8REJF5ZQ5Y | Men's Slim Fit Oxford Shirt, Button-Down Collar | 22% | 28% | 39% | 31% | 34% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 28% | 31% | yes |
| Everyday: runs into something never told | K3Q89SDP355 | Wool Watch Cap | 14% | 14% | 27% | 15% | 62% | no |
| Everyday: a false lead | K2RV588YCY3 | Digital Kitchen Scale, 11 lb | 9% | 9% | 13% | 10% | 5% | no |
| Everyday: runs into nothing and came back | KA6TK4H8958 | Women's Mohair-Blend Cardigan | 23% | 22% | 20% | 21% | 19% | yes |
| Everyday: runs into nothing and was kept | K2TYP6P7Z5K | Scented Candle Trio, Amber, Fig Leaf, Smoke | 9% | 10% | 11% | 10% | 12% | no |
| All test orders: the customer told a fact while being denied a return | KBW3CM79J4V | World Spice Collection, 20 Jars | 5% | 3% | 26% | 4% | 2% | no |
