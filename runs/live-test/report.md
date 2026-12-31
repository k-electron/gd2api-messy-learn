# Report: live-test

> **PROVISIONAL: 11,017 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 5,649 of 9,410 past orders.**

Made 2026-12-31 22:06 UTC from 11,017 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.083 (-0.091 to -0.076), n = 9,397 of 3,739 customers<br>What M1 can show is limited: 179 of these orders (1.9% (1.6% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.083 (-0.091 to -0.076), n = 9,397 of 3,739 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.000 (-0.001 to +0.001), n = 9,397 of 3,739 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.000 (-0.006 to +0.005). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.019), n = 9,397 of 3,739 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.5% (83.7% to 89.0%), n = 639<br>Google minus GBM, hard twins: right twins +7.5 (+4.0 to +11.0) points, n = 639<br>Hard pairs whose other customer told of something harmless here, 418: Google 84.7% (80.9% to 88.0%), GBM 78.2% (74.0% to 82.1%).<br>Hard pairs whose other customer told of something over, and said so, 114: Google 90.3% (83.5% to 95.6%), GBM 80.7% (72.5% to 87.7%).<br>Of these, an agent answered that it does not stand in the way, 60: Google 88.3% (77.8% to 95.0%), GBM 73.3% (61.0% to 85.0%).<br>Of these, an agent did not answer that it does not stand in the way, 54: Google 92.6% (82.5% to 98.2%), GBM 88.9% (77.8% to 96.3%).<br>Hard pairs whose other customer told of somebody else's problem, 107: Google 89.7% (82.5% to 95.3%), GBM 80.4% (71.9% to 87.8%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (3.0 to 3.6) points, n = 9,397 of 3,739 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+3.0 to +3.6) points, n = 9,397 of 3,739 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.4% (69.8% to 85.6%), n = 111<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 62.2% (52.9% to 70.6%), n = 111<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +16.2 (+8.9 to +23.5) points, n = 111<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 111 pairs: 78.4% (69.8% to 85.6%) with photos, 62.2% (52.9% to 70.6%) without. The photos move Google from the wrong customer to the right one in 19 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 75 pairs remain without the 36 in which a customer's words describe another view than the picture: 76.0% (65.2% to 85.3%) with photos, 58.7% (46.7% to 69.3%) without. The photos move Google from the wrong customer to the right one in 14 pairs and from the right one to the wrong one in 1.<br>All 121 hard pairs told by photo only: 79.3% (71.3% to 86.0%) with photos, 63.6% (54.5% to 71.9%) without. The photos move Google from the wrong customer to the right one in 20 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.1% (45.3% to 62.7%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.004 (-0.110 to 0.101), n = 171 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 9,397 of 3,739 customers<br>The gain is too small to matter. |

## Everyday orders: 9,397, of 3,739 customers

Orders of one customer are alike, so they tell as much as 5,683 independent orders would about the true odds, and as 8,388 about what came back.

14.0% (13.2% to 14.7%) came back. Saying that of every order would give a log loss of 0.404 (0.391 to 0.418).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.829 (0.821 to 0.837) | 0.742 (0.728 to 0.756) | 0.357 (0.344 to 0.369) | 0.3 (0.2 to 0.6) | +0.3 (+0.0 to +0.6) |
| GBM | 0.839 (0.831 to 0.846) | 0.747 (0.733 to 0.761) | 0.355 (0.342 to 0.367) | 0.5 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google | 0.756 (0.745 to 0.767) | 0.723 (0.708 to 0.737) | 0.374 (0.362 to 0.386) | 3.3 (3.0 to 3.6) | +3.3 (+3.0 to +3.6) |
| GBM + Google | 0.839 (0.831 to 0.846) | 0.747 (0.733 to 0.761) | 0.355 (0.342 to 0.368) | 0.5 (0.3 to 0.7) | +0.0 (-0.2 to +0.3) |
| GBM, same formula without Google | 0.839 (0.831 to 0.846) | 0.747 (0.733 to 0.761) | 0.355 (0.342 to 0.368) | 0.5 (0.4 to 0.8) | +0.0 (-0.3 to +0.3) |
| GBM, tables only | 0.839 (0.831 to 0.847) | 0.745 (0.731 to 0.759) | 0.356 (0.343 to 0.368) | 0.4 (0.3 to 0.7) | +0.3 (-0.0 to +0.5) |
| GBM told the facts by hand | 0.840 (0.832 to 0.848) | 0.750 (0.735 to 0.763) | 0.353 (0.341 to 0.366) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google, tables only | 0.780 (0.770 to 0.790) | 0.726 (0.711 to 0.741) | 0.366 (0.353 to 0.378) | 1.1 (0.9 to 1.4) | +1.0 (+0.7 to +1.3) |
| Average of GBM and Google | 0.813 (0.805 to 0.822) | 0.739 (0.725 to 0.754) | 0.360 (0.347 to 0.372) | 1.7 (1.5 to 2.0) | +1.7 (+1.4 to +2.0) |
| The product's past return rate | 0.767 (0.756 to 0.778) | 0.717 (0.702 to 0.732) | 0.367 (0.354 to 0.381) | 0.2 (0.2 to 0.6) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.806 (0.793 to 0.819) | 0.317 (0.304 to 0.330) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.013 to -0.007) | -0.004 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.066 to +0.081) | +0.019 (+0.013 to +0.027) | -0.017 (-0.021 to -0.013) |
| Regression minus GBM + Google | -0.010 (-0.013 to -0.007) | -0.004 (-0.007 to -0.001) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.083 (+0.076 to +0.091) | +0.024 (+0.017 to +0.031) | -0.019 (-0.023 to -0.015) |
| GBM minus GBM + Google | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.001) | -0.000 (-0.000 to +0.000) |
| Google minus GBM + Google | -0.083 (-0.090 to -0.076) | -0.024 (-0.030 to -0.018) | +0.019 (+0.015 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 16.1% (15.3% to 16.7%) | 28.4% (27.5% to 29.4%) | 46.7% (45.7% to 47.8%) |
| GBM | 16.7% (15.9% to 17.4%) | 29.0% (28.1% to 29.9%) | 47.8% (46.7% to 48.7%) |
| Google | 14.5% (13.7% to 15.2%) | 26.5% (25.5% to 27.5%) | 44.2% (43.1% to 45.3%) |
| GBM + Google | 16.8% (16.0% to 17.5%) | 29.0% (28.1% to 29.8%) | 47.7% (46.8% to 48.8%) |
| GBM, same formula without Google | 16.7% (15.9% to 17.4%) | 29.0% (28.1% to 29.9%) | 47.8% (46.7% to 48.7%) |
| GBM, tables only | 16.4% (15.6% to 17.1%) | 28.6% (27.8% to 29.6%) | 47.2% (46.3% to 48.3%) |
| GBM told the facts by hand | 16.9% (16.2% to 17.7%) | 29.1% (28.3% to 30.1%) | 47.9% (46.9% to 48.9%) |
| Google, tables only | 15.1% (14.4% to 15.8%) | 26.9% (25.9% to 27.8%) | 44.8% (43.8% to 45.9%) |
| Average of GBM and Google | 16.2% (15.4% to 16.9%) | 28.0% (27.1% to 28.9%) | 46.4% (45.5% to 47.6%) |
| The product's past return rate | 13.0% (12.3% to 13.8%) | 24.6% (23.7% to 25.5%) | 43.3% (42.2% to 44.3%) |
| True odds (the ceiling) | 25.1% (24.6% to 25.6%) | 39.2% (38.6% to 40.0%) | 56.8% (56.1% to 57.5%) |

## Twin orders: 1,620, of 1,620 customers

25.7% (23.8% to 27.9%) came back. Saying that of every order would give a log loss of 0.570 (0.549 to 0.593).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.542 (0.511 to 0.572) | 0.643 (0.614 to 0.671) | 0.579 (0.544 to 0.617) | 8.5 (8.0 to 9.1) | -8.5 (-9.0 to -7.9) |
| GBM | 0.671 (0.646 to 0.696) | 0.683 (0.654 to 0.710) | 0.547 (0.517 to 0.581) | 6.8 (6.3 to 7.3) | -6.8 (-7.3 to -6.3) |
| Google | 0.662 (0.637 to 0.685) | 0.673 (0.644 to 0.701) | 0.600 (0.572 to 0.628) | 8.5 (7.8 to 9.6) | +8.5 (+7.4 to +9.5) |
| GBM + Google | 0.706 (0.683 to 0.729) | 0.694 (0.666 to 0.721) | 0.538 (0.509 to 0.571) | 6.1 (5.6 to 6.6) | -6.1 (-6.6 to -5.6) |
| GBM, same formula without Google | 0.671 (0.646 to 0.696) | 0.683 (0.654 to 0.710) | 0.549 (0.518 to 0.583) | 7.0 (6.6 to 7.6) | -7.0 (-7.6 to -6.6) |
| GBM, tables only | 0.548 (0.518 to 0.579) | 0.640 (0.610 to 0.668) | 0.582 (0.547 to 0.621) | 8.8 (8.3 to 9.4) | -8.8 (-9.3 to -8.3) |
| GBM told the facts by hand | 0.794 (0.776 to 0.811) | 0.727 (0.699 to 0.753) | 0.508 (0.483 to 0.536) | 1.6 (1.1 to 2.2) | -1.6 (-2.1 to -1.1) |
| Google, tables only | 0.537 (0.504 to 0.568) | 0.638 (0.607 to 0.667) | 0.579 (0.546 to 0.616) | 7.3 (6.7 to 8.0) | -6.7 (-7.3 to -6.2) |
| Average of GBM and Google | 0.710 (0.687 to 0.732) | 0.691 (0.663 to 0.718) | 0.528 (0.503 to 0.555) | 2.7 (2.2 to 3.5) | +0.9 (+0.1 to +1.5) |
| The product's past return rate | 0.492 (0.460 to 0.523) | 0.622 (0.593 to 0.649) | 0.588 (0.554 to 0.627) | 8.9 (8.3 to 9.4) | -8.9 (-9.4 to -8.3) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.786 (0.760 to 0.810) | 0.467 (0.441 to 0.495) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.129 (-0.145 to -0.115) | -0.040 (-0.053 to -0.027) | +0.032 (+0.025 to +0.039) |
| Regression minus Google | -0.120 (-0.152 to -0.087) | -0.029 (-0.060 to +0.001) | -0.021 (-0.055 to +0.015) |
| Regression minus GBM + Google | -0.164 (-0.182 to -0.149) | -0.051 (-0.066 to -0.037) | +0.041 (+0.033 to +0.050) |
| GBM minus Google | +0.010 (-0.017 to +0.039) | +0.010 (-0.017 to +0.036) | -0.052 (-0.083 to -0.020) |
| GBM minus GBM + Google | -0.035 (-0.040 to -0.030) | -0.011 (-0.016 to -0.007) | +0.009 (+0.007 to +0.012) |
| Google minus GBM + Google | -0.045 (-0.071 to -0.021) | -0.021 (-0.044 to +0.003) | +0.061 (+0.032 to +0.090) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.8% (7.9% to 9.8%) | 17.6% (16.3% to 18.8%) | 31.2% (29.8% to 32.8%) |
| GBM | 10.2% (9.3% to 11.0%) | 19.8% (18.7% to 21.1%) | 36.1% (34.5% to 37.3%) |
| Google | 8.4% (7.6% to 9.2%) | 17.4% (16.3% to 18.4%) | 31.9% (30.5% to 33.4%) |
| GBM + Google | 10.5% (9.8% to 11.5%) | 20.2% (19.2% to 21.4%) | 36.7% (35.4% to 38.1%) |
| GBM, same formula without Google | 10.2% (9.3% to 11.0%) | 19.8% (18.7% to 21.1%) | 36.1% (34.5% to 37.3%) |
| GBM, tables only | 8.7% (7.9% to 9.6%) | 17.4% (16.1% to 18.6%) | 32.0% (30.5% to 33.5%) |
| GBM told the facts by hand | 11.8% (11.1% to 12.5%) | 22.9% (21.9% to 23.8%) | 39.9% (38.5% to 41.0%) |
| Google, tables only | 8.5% (7.6% to 9.6%) | 17.4% (16.0% to 18.5%) | 32.6% (30.8% to 33.9%) |
| Average of GBM and Google | 11.2% (10.5% to 12.1%) | 19.6% (18.6% to 20.8%) | 34.4% (32.9% to 35.7%) |
| The product's past return rate | 8.6% (8.0% to 9.2%) | 16.4% (15.6% to 17.3%) | 30.2% (28.9% to 31.3%) |
| True odds (the ceiling) | 14.7% (14.2% to 15.1%) | 26.7% (26.0% to 27.4%) | 46.4% (45.4% to 47.3%) |

## Twins: 810 pairs, 639 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 639 | All pairs, 810 | The other customer told something that is no problem with this product, 418 | The other customer told only of something that is over, and said so, 114 | The other customer told only of somebody else's problem, 107 | The other customer told nothing on the subject, 171 |
|---|---|---|---|---|---|---|
| Regression | 54.5% (50.5% to 58.4%) | 51.2% (47.5% to 54.7%) | 53.6% (48.8% to 58.3%) | 56.1% (46.5% to 64.9%) | 56.1% (46.6% to 65.4%) | 39.2% (31.6% to 46.7%) |
| GBM | 79.0% (75.7% to 82.2%) | 74.6% (71.5% to 77.5%) | 78.2% (74.0% to 82.1%) | 80.7% (72.5% to 87.7%) | 80.4% (71.9% to 87.8%) | 57.9% (50.4% to 65.5%) |
| Google | 86.5% (83.7% to 89.0%) | 86.1% (83.5% to 88.5%) | 84.7% (80.9% to 88.0%) | 90.3% (83.5% to 95.6%) | 89.7% (82.5% to 95.3%) | 84.2% (78.0% to 89.5%) |
| GBM + Google | 85.6% (82.7% to 88.4%) | 82.8% (80.1% to 85.4%) | 84.7% (80.9% to 88.0%) | 85.1% (77.4% to 91.2%) | 89.7% (82.5% to 94.4%) | 72.5% (65.4% to 79.0%) |
| GBM, same formula without Google | 79.0% (75.7% to 82.2%) | 74.6% (71.5% to 77.5%) | 78.2% (74.0% to 82.1%) | 80.7% (72.5% to 87.7%) | 80.4% (71.9% to 87.8%) | 57.9% (50.4% to 65.5%) |
| GBM, tables only | 54.6% (50.7% to 58.4%) | 50.6% (47.0% to 54.1%) | 51.9% (47.1% to 56.7%) | 60.5% (51.3% to 69.3%) | 58.9% (49.4% to 68.2%) | 35.7% (28.6% to 43.3%) |
| GBM told the facts by hand | 94.0% (91.9% to 95.9%) | 93.7% (91.8% to 95.3%) | 97.4% (95.3% to 98.8%) | 77.2% (68.7% to 84.2%) | 99.1% (94.9% to 100.0%) | 92.4% (87.4% to 95.9%) |
| Google, tables only | 55.6% (51.6% to 59.4%) | 52.3% (48.9% to 55.8%) | 52.1% (47.4% to 56.9%) | 63.2% (54.0% to 71.5%) | 60.8% (51.3% to 70.1%) | 40.4% (32.8% to 47.9%) |
| Average of GBM and Google | 88.1% (85.4% to 90.5%) | 86.9% (84.4% to 89.4%) | 86.4% (82.7% to 89.5%) | 91.2% (84.6% to 95.6%) | 91.6% (84.8% to 96.3%) | 82.5% (76.1% to 88.3%) |
| The product's past return rate | 50.0% (46.1% to 53.9%) | 50.0% (46.6% to 53.4%) | 50.0% (45.2% to 54.8%) | 50.0% (41.0% to 59.0%) | 50.0% (40.7% to 59.3%) | 50.0% (42.6% to 57.4%) |
| True odds (the ceiling) | 97.7% (96.2% to 98.8%) | 97.8% (96.5% to 98.7%) | 98.1% (96.3% to 99.3%) | 99.1% (95.2% to 100.0%) | 94.4% (88.3% to 98.1%) | 98.2% (95.0% to 100.0%) |
| Google, no photos | 83.4% (80.3% to 86.2%) | 82.2% (79.4% to 84.9%) | 80.9% (76.8% to 84.5%) | 88.6% (81.5% to 93.9%) | 87.8% (80.3% to 93.5%) | 77.8% (71.0% to 84.2%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.0% (46.1% to 53.9%) | 50.1% (46.6% to 53.5%) |
| More returns refused | 49.9% (46.1% to 53.8%) | 50.0% (46.6% to 53.4%) |
| More text by the customer | 51.6% (47.6% to 55.4%) | 50.8% (47.3% to 54.3%) |
| More conversations | 49.8% (46.0% to 53.7%) | 49.6% (46.2% to 53.1%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 179 | 0.71 (0.59 to 0.79) | 0.73 (0.63 to 0.81) | 0.35 (0.20 to 0.49) | 0.74 (0.64 to 0.81) |
| Runs into something told in words only | 150 | 0.69 (0.55 to 0.79) | 0.71 (0.57 to 0.80) | 0.29 (0.12 to 0.45) | 0.71 (0.57 to 0.81) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 25 | 0.71 (0.40 to 0.88) | 0.76 (0.49 to 0.92) | 0.65 (0.34 to 0.82) | 0.80 (0.57 to 0.93) |
| Runs into something never told | 249 | 0.74 (0.67 to 0.80) | 0.75 (0.68 to 0.81) | 0.71 (0.63 to 0.77) | 0.75 (0.68 to 0.81) |
| Runs into nothing | 8,969 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 788 | 0.85 (0.82 to 0.87) | 0.85 (0.82 to 0.87) | 0.73 (0.69 to 0.76) | 0.85 (0.82 to 0.87) |
| Last contact by email | 3,331 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 2,329 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.74 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by phone | 3,737 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,579 | 0.78 (0.76 to 0.80) | 0.80 (0.77 to 0.82) | 0.74 (0.72 to 0.77) | 0.80 (0.77 to 0.82) |
| 2 or 3 conversations | 2,539 | 0.82 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 2,691 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,588 | 0.87 (0.85 to 0.88) | 0.88 (0.86 to 0.89) | 0.78 (0.76 to 0.80) | 0.88 (0.86 to 0.89) |
| Was denied a return before | 1,906 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.75 (0.72 to 0.77) | 0.85 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 43 | 0.66 (0.39 to 0.81) | 0.74 (0.49 to 0.86) | 0.59 (0.32 to 0.76) | 0.73 (0.48 to 0.86) |
| Never denied a return | 7,491 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 1,955 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 15 | 0.65 (0.13 to 0.93) | 0.74 (0.29 to 0.96) | 0.82 (0.51 to 0.99) | 0.75 (0.34 to 0.97) |
| No approved return left unsent | 7,442 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.83 to 0.84) |
| Customer for less than a year | 1,175 | 0.76 (0.74 to 0.79) | 0.77 (0.74 to 0.80) | 0.71 (0.68 to 0.74) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 8,222 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 562 | 0.70 (0.65 to 0.74) | 0.73 (0.69 to 0.78) | 0.61 (0.56 to 0.67) | 0.73 (0.68 to 0.77) |
| On sale for 3 months or more | 8,835 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 5,759 | 0.82 (0.80 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.81 to 0.84) |
| At least one photo | 3,638 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 743 | 75.6% (72.3% to 78.7%) | 607 | 88.0% (85.1% to 90.3%) | 81.7% (78.4% to 84.8%) |
| told by photo only | 173 | 42.8% (35.3% to 50.3%) | 169 | 77.5% (70.7% to 83.4%) | 47.9% (39.6% to 55.6%) |
| told in words and by photo | 58 | 77.6% (65.3% to 87.9%) | 34 | 94.1% (80.9% to 100.0%) | 79.4% (63.2% to 91.2%) |
| never told | 243 | 2.1% (0.4% to 4.7%) | 0 | - | - |
| told less than 3 months ago | 67 | 70.2% (58.2% to 81.2%) | 34 | 97.1% (85.1% to 100.0%) | 82.3% (66.5% to 94.1%) |
| told 3 to 12 months ago | 225 | 72.4% (66.0% to 78.5%) | 187 | 89.3% (84.1% to 93.6%) | 72.7% (65.9% to 78.6%) |
| told 1 to 2 years ago | 214 | 70.1% (63.6% to 76.2%) | 184 | 85.3% (79.5% to 90.2%) | 80.4% (74.1% to 86.4%) |
| told more than 2 years ago | 468 | 68.6% (64.2% to 73.1%) | 405 | 84.0% (80.1% to 87.6%) | 72.1% (67.5% to 76.5%) |
| told by email | 383 | 67.4% (62.4% to 72.0%) | 330 | 84.5% (80.2% to 88.5%) | 70.6% (65.5% to 75.4%) |
| told by chat | 270 | 64.4% (58.5% to 70.2%) | 215 | 85.1% (79.7% to 89.8%) | 71.2% (64.8% to 76.8%) |
| told by phone | 321 | 77.6% (72.6% to 82.1%) | 265 | 88.7% (84.3% to 92.5%) | 82.3% (77.2% to 86.8%) |
| told no fact while being denied a return | 922 | 69.7% (66.6% to 72.9%) | 765 | 86.3% (83.7% to 88.6%) | 74.2% (71.0% to 77.4%) |
| told a fact while being denied a return | 52 | 73.1% (59.6% to 84.6%) | 45 | 82.2% (68.7% to 91.1%) | 80.0% (66.2% to 91.1%) |
| told no fact about a return approved but never sent | 959 | 70.0% (66.9% to 72.9%) | 799 | 86.4% (83.8% to 88.6%) | 74.3% (71.2% to 77.3%) |
| told a fact about a return approved but never sent (few) | 15 | 66.7% (41.0% to 87.5%) | 11 | 63.6% (35.4% to 90.9%) | 90.9% (62.3% to 100.0%) |
| 1 conversation | 160 | 72.5% (65.0% to 79.4%) | 141 | 86.5% (79.9% to 91.5%) | 79.4% (72.0% to 85.8%) |
| 2 or 3 conversations | 308 | 74.7% (69.5% to 79.5%) | 282 | 85.5% (80.9% to 89.7%) | 71.6% (66.1% to 76.6%) |
| 4 to 7 conversations | 301 | 67.8% (62.3% to 73.1%) | 248 | 87.5% (82.8% to 91.5%) | 79.4% (74.0% to 84.3%) |
| 8 or more conversations | 205 | 63.9% (56.7% to 70.5%) | 139 | 84.2% (77.2% to 90.6%) | 66.9% (58.7% to 74.8%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 75 | 9.3% (2.7% to 18.1%) | 42 | 69.0% (54.0% to 81.0%) | 88.1% (75.0% to 97.6%) | 164 | 1.2% (0.0% to 6.6%) |
| petite | 68 | 60.3% (48.2% to 71.4%) | 49 | 87.8% (75.8% to 95.9%) | 67.3% (53.4% to 79.6%) | 83 | 9.6% (3.6% to 18.0%) |
| tall | 64 | 62.5% (49.9% to 74.2%) | 41 | 80.5% (66.0% to 92.7%) | 75.6% (60.7% to 87.8%) | 53 | 1.9% (0.0% to 10.0%) |
| iphone_home | 52 | 78.8% (66.0% to 88.5%) | 47 | 89.4% (77.4% to 97.9%) | 95.7% (85.8% to 100.0%) | 77 | 1.3% (0.0% to 7.0%) |
| hates_assembly | 46 | 54.4% (39.1% to 69.6%) | 45 | 75.6% (61.3% to 86.7%) | 68.9% (54.3% to 82.2%) | 18 | 0.0% (0.0% to 17.6%) |
| hates_synthetics | 42 | 71.4% (56.3% to 85.4%) | 35 | 91.4% (77.6% to 100.0%) | 85.7% (70.6% to 97.1%) | 107 | 4.7% (1.0% to 10.5%) |
| android_home | 39 | 87.2% (73.3% to 97.4%) | 35 | 91.4% (77.6% to 100.0%) | 97.1% (85.5% to 100.0%) | 60 | 0.0% (0.0% to 6.3%) |
| wide_feet | 39 | 100.0% (90.6% to 100.0%) | 28 | 92.9% (77.3% to 100.0%) | 64.3% (45.8% to 82.1%) | 46 | 8.7% (2.1% to 20.4%) |
| wool_itch | 38 | 92.1% (79.2% to 100.0%) | 28 | 96.4% (82.3% to 100.0%) | 57.1% (35.7% to 75.0%) | 82 | 1.2% (0.0% to 6.6%) |
| no_apps | 35 | 94.3% (81.4% to 100.0%) | 35 | 100.0% (90.1% to 100.0%) | 97.1% (85.5% to 100.0%) | 22 | 4.5% (0.0% to 21.8%) |
| tiny_counter | 30 | 63.3% (45.5% to 80.0%) | 28 | 78.6% (60.5% to 92.9%) | 71.4% (52.9% to 89.3%) | 34 | 2.9% (0.0% to 14.9%) |
| vegan (few) | 28 | 92.9% (77.3% to 100.0%) | 19 | 100.0% (83.2% to 100.0%) | 100.0% (83.2% to 100.0%) | 46 | 8.7% (2.1% to 20.3%) |
| partner_vetoes (few) | 27 | 29.6% (13.7% to 48.8%) | 19 | 89.5% (68.6% to 100.0%) | 73.7% (51.2% to 89.5%) | 62 | 0.0% (0.0% to 6.6%) |
| sleeps_hot (few) | 26 | 96.2% (81.1% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 75.0% (54.2% to 91.7%) | 15 | 6.7% (0.0% to 29.8%) |
| between_sizes (few) | 25 | 64.0% (44.0% to 80.0%) | 22 | 77.3% (56.6% to 90.9%) | 72.7% (51.8% to 90.9%) | 80 | 12.5% (5.3% to 22.2%) |
| helps_parent (few) | 24 | 8.3% (0.0% to 25.9%) | 22 | 54.5% (31.8% to 77.3%) | 54.5% (31.8% to 73.1%) | 47 | 2.1% (0.0% to 11.1%) |
| small_hands (few) | 24 | 75.0% (55.1% to 91.7%) | 23 | 87.0% (67.9% to 100.0%) | 65.2% (44.9% to 82.6%) | 12 | 0.0% (0.0% to 24.2%) |
| low_sugar (few) | 23 | 87.0% (67.9% to 100.0%) | 18 | 100.0% (82.4% to 100.0%) | 66.7% (43.8% to 88.9%) | 26 | 0.0% (0.0% to 14.3%) |
| no_drilling (few) | 23 | 100.0% (85.7% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 76.2% (54.9% to 90.5%) | 25 | 0.0% (0.0% to 13.3%) |
| induction_hob (few) | 22 | 100.0% (85.1% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 57.1% (36.5% to 76.2%) | 29 | 0.0% (0.0% to 12.1%) |
| fragrance_sensitive (few) | 20 | 95.0% (76.4% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 62.5% (37.5% to 81.5%) | 22 | 0.0% (0.0% to 16.1%) |
| no_outdoor_space (few) | 17 | 100.0% (81.6% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 84.6% (57.8% to 100.0%) | 20 | 0.0% (0.0% to 16.1%) |
| no_plastic_food (few) | 17 | 100.0% (81.6% to 100.0%) | 16 | 93.8% (71.7% to 100.0%) | 87.5% (64.0% to 100.0%) | 13 | 0.0% (0.0% to 22.8%) |
| back_injury (few) | 16 | 87.5% (64.0% to 100.0%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 21 | 9.5% (0.0% to 28.9%) |
| big_dog (few) | 15 | 86.7% (62.1% to 100.0%) | 14 | 71.4% (42.9% to 92.9%) | 64.3% (35.7% to 85.7%) | 16 | 0.0% (0.0% to 20.4%) |
| nickel_allergy (few) | 15 | 93.3% (70.2% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 46.2% (23.1% to 70.9%) | 12 | 0.0% (0.0% to 24.2%) |
| gluten_free (few) | 13 | 100.0% (77.2% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 83.3% (55.2% to 100.0%) | 19 | 0.0% (0.0% to 16.8%) |
| heavy_chewer (few) | 13 | 76.9% (49.7% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 53.8% (29.1% to 77.1%) | 20 | 5.0% (0.0% to 23.6%) |
| picky_cat (few) | 13 | 53.8% (29.1% to 84.6%) | 12 | 75.0% (46.8% to 100.0%) | 83.3% (55.2% to 100.0%) | 16 | 12.5% (0.0% to 37.0%) |
| small_apartment (few) | 13 | 76.9% (49.7% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 91.7% (64.6% to 100.0%) | 24 | 4.2% (0.0% to 20.2%) |
| low_vision (few) | 12 | 75.0% (46.8% to 100.0%) | 11 | 81.8% (52.3% to 100.0%) | 54.5% (27.3% to 81.8%) | 18 | 0.0% (0.0% to 18.4%) |
| old_wiring (few) | 12 | 41.7% (16.7% to 68.0%) | 12 | 83.3% (55.2% to 100.0%) | 66.7% (39.1% to 91.7%) | 14 | 7.1% (0.0% to 31.5%) |
| one_event (few) | 12 | 16.7% (0.0% to 44.8%) | 12 | 75.0% (46.8% to 100.0%) | 41.7% (16.7% to 75.0%) | 24 | 0.0% (0.0% to 15.5%) |
| narrow_feet (few) | 10 | 70.0% (39.7% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 50.0% (20.0% to 80.0%) | 23 | 0.0% (0.0% to 14.9%) |
| noise_sensitive (few) | 9 | 77.8% | 8 | 87.5% | 62.5% | 14 | 0.0% (0.0% to 21.5%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 6 | 0.0% |
| mouthing_toddler (few) | 8 | 50.0% | 8 | 62.5% | 75.0% | 17 | 0.0% (0.0% to 21.5%) |
| big_head (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 8 | 37.5% |
| no_caffeine (few) | 4 | 75.0% | 4 | 50.0% | 75.0% | 6 | 0.0% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 10 | 0.0% (0.0% to 27.8%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 10 | 10.0% (0.0% to 40.4%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 7 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 8,917 | 164 | 0.948 (0.930 to 0.963) | 58.5% (50.2% to 66.4%) | 1.0% (0.8% to 1.2%) |
| twins | 1,620 | 810 | 0.930 (0.917 to 0.942) | 72.2% (69.0% to 75.3%) | 2.8% (1.7% to 4.2%) |

### What the photos add

Everyday orders with a photo in view, 3,638: ranking score 0.764 (0.747 to 0.780) with photos, 0.773 (0.758 to 0.789) without, difference -0.010 (-0.015 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 607 | 88.0% (85.1% to 90.4%) | 88.0% (85.1% to 90.4%) | +0.0 (-0.9 to +0.9) |
| told by photo only | 169 | 77.5% (70.7% to 83.4%) | 59.2% (51.5% to 66.3%) | +18.3 (+11.8 to +24.9) |
| told in words and by photo | 34 | 94.1% (80.9% to 100.0%) | 94.1% (80.9% to 100.0%) | +0.0 (-11.8 to +11.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 221 | 171 | -0.00 (-0.11 to +0.10) | -0.00 (-0.09 to +0.08) | -0.05 (-0.13 to +0.04) |
| twins, over or somebody else's, against all others | 221 | 589 | -0.08 (-0.16 to +0.01) | -0.07 (-0.13 to +0.00) | -0.11 (-0.17 to -0.04) |
| twins, over | 114 | 171 | -0.01 (-0.13 to +0.12) | +0.04 (-0.05 to +0.13) | -0.04 (-0.13 to +0.05) |
| twins, somebody else's | 107 | 171 | +0.00 (-0.13 to +0.13) | -0.05 (-0.16 to +0.07) | -0.06 (-0.17 to +0.06) |
| twins, no problem with this product | 418 | 171 | +0.10 (+0.01 to +0.20) | +0.09 (+0.00 to +0.17) | +0.08 (-0.01 to +0.16) |
| everyday, any | 728 | 7782 | +0.08 (+0.02 to +0.14) | +0.03 (-0.02 to +0.08) | +0.04 (-0.01 to +0.08) |
| everyday, over | 29 | 7782 | +0.15 (-0.08 to +0.40) | +0.24 (+0.07 to +0.43) | +0.19 (+0.05 to +0.34) |
| everyday, no problem with this product | 703 | 7782 | +0.08 (+0.03 to +0.14) | +0.03 (-0.02 to +0.08) | +0.03 (-0.01 to +0.08) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 11,019 | 0 | 0 | 77,040,084 | 5,319 | 41,510 | 0.63 |
| test | tables | 11,018 | 0 | 0 | 46,107,819 | 3,314 | 25,240 | 0.48 |
| test | no_photos | 4,283 | 0 | 0 | 39,176,031 | 7,887 | 39,870 | 0.58 |
| past | messy | 5,649 | 0 | 0 | 23,855,423 | 3,186 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KDJ8RN9GN3T | Plastic Sports Bottles, 24 oz, 4-Pack | 15% | 27% | 45% | 27% | 48% | no |
| Twins: told by photo only | KHVEFHVE8H8 | Women's Faux Leather Biker Jacket | 22% | 19% | 31% | 19% | 54% | no |
| Twins: told something that is no problem with this product | KZSVMXHC2FM | Fair Isle Alpaca Sweater | 12% | 12% | 19% | 13% | 20% | no |
| Twins: told only old news or somebody else's problem | KTV9VXQK3B3 | Electric Standing Desk, 55 x 28 in | 13% | 12% | 15% | 12% | 4% | no |
| Twins: told nothing on the subject | K3HGKNNVYK6 | Wireless All-in-One Inkjet Printer | 10% | 9% | 15% | 9% | 6% | no |
| Everyday: runs into something told in words | K93GKA725SR | Women's Cotton Leggings, 2-Pack | 43% | 47% | 42% | 45% | 71% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 25% | 31% | yes |
| Everyday: runs into something never told | K8KPGJE668T | Bagless Upright Vacuum | 15% | 14% | 28% | 14% | 77% | yes |
| Everyday: a false lead | KR5FAVWJT7Y | USB-C and Lightning Wall Charger, 30 W | 14% | 11% | 13% | 11% | 12% | no |
| Everyday: runs into nothing and came back | KDC2TBBWG7C | Espresso Machine, 15 Bar, Milk Frother | 24% | 18% | 20% | 17% | 15% | yes |
| Everyday: runs into nothing and was kept | K4J45P7T7VN | Furnace Filters 16 x 25 x 1, 6-Pack | 7% | 7% | 11% | 7% | 3% | no |
| All test orders: the customer told a fact while being denied a return | K2DC4HMRVAP | Women's Lightweight Puffer Vest | 16% | 24% | 26% | 25% | 30% | no |
