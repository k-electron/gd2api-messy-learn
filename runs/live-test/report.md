# Report: live-test

> **PROVISIONAL: 7,722 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 3,983 of 9,410 past orders.**

Made 2026-12-30 21:57 UTC from 7,722 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.080 (-0.088 to -0.072), n = 6,570 of 3,155 customers<br>What M1 can show is limited: 127 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.011 to 0.018) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.079 (-0.088 to -0.071), n = 6,570 of 3,155 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 6,570 of 3,155 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.006 to +0.005). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.030 to -0.018), n = 6,570 of 3,155 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.6% (83.2% to 89.5%), n = 455<br>Google minus GBM, hard twins: right twins +8.3 (+4.1 to +12.6) points, n = 455<br>Hard pairs whose other customer told of something harmless here, 297: Google 84.9% (80.3% to 88.5%), GBM 77.1% (72.0% to 81.8%).<br>Hard pairs whose other customer told of something over, and said so, 78: Google 91.0% (82.6% to 96.2%), GBM 79.5% (69.2% to 87.2%).<br>Of these, an agent answered that it does not stand in the way, 44: Google 88.6% (76.0% to 97.7%), GBM 72.7% (58.1% to 84.1%).<br>Of these, an agent did not answer that it does not stand in the way, 34: Google 94.1% (80.9% to 100.0%), GBM 88.2% (73.4% to 97.1%).<br>Hard pairs whose other customer told of somebody else's problem, 80: Google 88.8% (80.0% to 95.0%), GBM 81.2% (71.3% to 90.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (3.1 to 3.9) points, n = 6,570 of 3,155 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+3.1 to +3.9) points, n = 6,570 of 3,155 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 80.0% (69.6% to 88.0%), n = 75<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 69.3% (58.2% to 80.0%), n = 75<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +10.7 (+2.7 to +18.9) points, n = 75<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 75 pairs: 80.0% (69.6% to 88.0%) with photos, 69.3% (58.2% to 80.0%) without. The photos move Google from the wrong customer to the right one in 9 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 46 pairs remain without the 29 in which a customer's words describe another view than the picture: 76.1% (62.1% to 87.0%) with photos, 65.2% (50.8% to 78.3%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1.<br>All 84 hard pairs told by photo only: 82.1% (72.6% to 90.5%) with photos, 71.4% (61.0% to 81.0%) without. The photos move Google from the wrong customer to the right one in 10 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.4% (44.7% to 65.5%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.033 (-0.153 to 0.101), n = 121 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.002 to +0.003), n = 6,570 of 3,155 customers<br>The gain is too small to matter. |

## Everyday orders: 6,570, of 3,155 customers

Orders of one customer are alike, so they tell as much as 4,587 independent orders would about the true odds, and as 6,154 about what came back.

14.3% (13.4% to 15.1%) came back. Saying that of every order would give a log loss of 0.410 (0.394 to 0.425).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.827 (0.816 to 0.836) | 0.744 (0.727 to 0.760) | 0.361 (0.346 to 0.377) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM | 0.837 (0.827 to 0.846) | 0.748 (0.732 to 0.764) | 0.359 (0.344 to 0.375) | 0.4 (0.3 to 0.7) | +0.3 (-0.0 to +0.6) |
| Google | 0.758 (0.745 to 0.769) | 0.722 (0.705 to 0.740) | 0.380 (0.366 to 0.395) | 3.5 (3.1 to 3.9) | +3.5 (+3.1 to +3.9) |
| GBM + Google | 0.837 (0.827 to 0.845) | 0.748 (0.731 to 0.764) | 0.360 (0.344 to 0.375) | 0.5 (0.4 to 0.8) | +0.1 (-0.2 to +0.3) |
| GBM, same formula without Google | 0.837 (0.827 to 0.846) | 0.748 (0.732 to 0.764) | 0.360 (0.345 to 0.376) | 0.5 (0.4 to 0.8) | -0.1 (-0.4 to +0.2) |
| GBM, tables only | 0.837 (0.827 to 0.846) | 0.746 (0.729 to 0.761) | 0.361 (0.346 to 0.376) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM told the facts by hand | 0.839 (0.829 to 0.848) | 0.752 (0.735 to 0.768) | 0.357 (0.343 to 0.373) | 0.4 (0.3 to 0.8) | +0.3 (-0.0 to +0.6) |
| Google, tables only | 0.782 (0.770 to 0.793) | 0.726 (0.708 to 0.743) | 0.371 (0.356 to 0.387) | 1.3 (1.0 to 1.6) | +1.2 (+0.9 to +1.5) |
| Average of GBM and Google | 0.813 (0.802 to 0.823) | 0.739 (0.722 to 0.756) | 0.365 (0.350 to 0.380) | 1.9 (1.6 to 2.2) | +1.9 (+1.6 to +2.2) |
| The product's past return rate | 0.765 (0.752 to 0.777) | 0.721 (0.705 to 0.738) | 0.371 (0.356 to 0.387) | 0.3 (0.2 to 0.7) | +0.2 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.808 (0.793 to 0.822) | 0.321 (0.306 to 0.336) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.014 to -0.008) | -0.004 (-0.008 to -0.001) | +0.002 (+0.000 to +0.003) |
| Regression minus Google | +0.069 (+0.060 to +0.078) | +0.022 (+0.013 to +0.030) | -0.019 (-0.024 to -0.014) |
| Regression minus GBM + Google | -0.010 (-0.013 to -0.007) | -0.004 (-0.008 to -0.001) | +0.002 (-0.000 to +0.004) |
| GBM minus Google | +0.080 (+0.072 to +0.088) | +0.026 (+0.018 to +0.034) | -0.021 (-0.026 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.001) |
| Google minus GBM + Google | -0.079 (-0.087 to -0.071) | -0.026 (-0.033 to -0.018) | +0.021 (+0.016 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.6% (14.7% to 16.3%) | 27.8% (26.7% to 28.8%) | 46.1% (44.9% to 47.3%) |
| GBM | 16.2% (15.4% to 17.1%) | 28.5% (27.4% to 29.6%) | 47.1% (45.9% to 48.2%) |
| Google | 14.0% (13.1% to 14.9%) | 26.1% (24.8% to 27.1%) | 43.5% (42.3% to 44.8%) |
| GBM + Google | 16.2% (15.4% to 17.1%) | 28.5% (27.4% to 29.6%) | 47.0% (45.9% to 48.2%) |
| GBM, same formula without Google | 16.2% (15.4% to 17.1%) | 28.5% (27.4% to 29.6%) | 47.1% (45.9% to 48.2%) |
| GBM, tables only | 16.0% (15.1% to 16.8%) | 27.9% (27.0% to 29.1%) | 46.6% (45.3% to 47.8%) |
| GBM told the facts by hand | 16.8% (15.9% to 17.6%) | 28.8% (27.7% to 29.9%) | 47.3% (46.2% to 48.5%) |
| Google, tables only | 15.0% (14.1% to 15.7%) | 26.2% (25.2% to 27.4%) | 44.4% (43.2% to 45.7%) |
| Average of GBM and Google | 15.8% (14.8% to 16.6%) | 27.2% (26.3% to 28.4%) | 46.1% (44.9% to 47.3%) |
| The product's past return rate | 12.9% (12.0% to 13.8%) | 24.0% (22.9% to 25.1%) | 42.5% (41.2% to 43.8%) |
| True odds (the ceiling) | 24.9% (24.3% to 25.4%) | 38.9% (38.1% to 39.7%) | 56.4% (55.5% to 57.2%) |

## Twin orders: 1,152, of 1,152 customers

25.4% (23.2% to 27.8%) came back. Saying that of every order would give a log loss of 0.567 (0.543 to 0.592).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.535 (0.496 to 0.572) | 0.622 (0.586 to 0.657) | 0.583 (0.540 to 0.627) | 8.7 (8.1 to 9.3) | -8.7 (-9.3 to -8.0) |
| GBM | 0.673 (0.642 to 0.701) | 0.664 (0.630 to 0.698) | 0.551 (0.513 to 0.591) | 7.0 (6.3 to 7.6) | -7.0 (-7.6 to -6.3) |
| Google | 0.649 (0.618 to 0.678) | 0.665 (0.633 to 0.700) | 0.607 (0.573 to 0.639) | 8.9 (8.0 to 10.2) | +8.6 (+7.3 to +10.0) |
| GBM + Google | 0.733 (0.706 to 0.758) | 0.685 (0.653 to 0.720) | 0.534 (0.499 to 0.570) | 5.5 (4.8 to 6.1) | -5.5 (-6.1 to -4.8) |
| GBM, same formula without Google | 0.673 (0.642 to 0.701) | 0.664 (0.630 to 0.698) | 0.554 (0.515 to 0.594) | 7.6 (7.0 to 8.2) | -7.6 (-8.2 to -7.0) |
| GBM, tables only | 0.541 (0.500 to 0.576) | 0.619 (0.583 to 0.653) | 0.586 (0.543 to 0.629) | 9.0 (8.4 to 9.7) | -9.0 (-9.6 to -8.4) |
| GBM told the facts by hand | 0.800 (0.779 to 0.819) | 0.709 (0.676 to 0.743) | 0.515 (0.484 to 0.546) | 1.8 (1.2 to 2.4) | -1.7 (-2.3 to -1.1) |
| Google, tables only | 0.537 (0.496 to 0.575) | 0.620 (0.583 to 0.656) | 0.583 (0.542 to 0.625) | 7.2 (6.5 to 8.0) | -6.8 (-7.4 to -6.0) |
| Average of GBM and Google | 0.703 (0.675 to 0.729) | 0.682 (0.650 to 0.717) | 0.531 (0.501 to 0.561) | 2.9 (2.2 to 3.7) | +0.8 (+0.0 to +1.7) |
| The product's past return rate | 0.487 (0.447 to 0.523) | 0.601 (0.567 to 0.636) | 0.591 (0.548 to 0.635) | 9.1 (8.4 to 9.7) | -9.1 (-9.7 to -8.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.776 (0.746 to 0.806) | 0.472 (0.443 to 0.505) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.138 (-0.156 to -0.120) | -0.042 (-0.057 to -0.027) | +0.031 (+0.023 to +0.040) |
| Regression minus Google | -0.114 (-0.153 to -0.074) | -0.043 (-0.081 to -0.007) | -0.024 (-0.064 to +0.018) |
| Regression minus GBM + Google | -0.198 (-0.221 to -0.177) | -0.064 (-0.083 to -0.044) | +0.049 (+0.037 to +0.061) |
| GBM minus Google | +0.024 (-0.010 to +0.059) | -0.002 (-0.035 to +0.030) | -0.055 (-0.092 to -0.018) |
| GBM minus GBM + Google | -0.060 (-0.069 to -0.053) | -0.021 (-0.029 to -0.014) | +0.017 (+0.012 to +0.023) |
| Google minus GBM + Google | -0.084 (-0.115 to -0.055) | -0.020 (-0.047 to +0.008) | +0.073 (+0.040 to +0.105) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.2% (8.1% to 10.2%) | 17.5% (16.2% to 19.0%) | 30.6% (28.8% to 32.3%) |
| GBM | 10.3% (9.2% to 11.2%) | 20.4% (19.1% to 21.8%) | 35.9% (34.1% to 37.5%) |
| Google | 8.2% (7.3% to 9.1%) | 17.1% (15.9% to 18.3%) | 31.8% (30.1% to 33.4%) |
| GBM + Google | 11.5% (10.6% to 12.4%) | 20.8% (19.7% to 22.2%) | 37.5% (35.8% to 38.9%) |
| GBM, same formula without Google | 10.3% (9.2% to 11.2%) | 20.4% (19.1% to 21.8%) | 35.9% (34.1% to 37.5%) |
| GBM, tables only | 9.1% (8.1% to 10.2%) | 17.4% (15.8% to 18.9%) | 30.8% (29.1% to 32.7%) |
| GBM told the facts by hand | 11.6% (10.9% to 12.6%) | 22.8% (21.7% to 23.9%) | 39.6% (38.2% to 41.1%) |
| Google, tables only | 8.1% (7.0% to 9.3%) | 17.3% (15.9% to 18.8%) | 32.0% (30.3% to 33.9%) |
| Average of GBM and Google | 11.5% (10.4% to 12.4%) | 19.7% (18.3% to 21.0%) | 34.1% (32.4% to 35.7%) |
| The product's past return rate | 8.7% (8.2% to 9.5%) | 16.4% (15.5% to 17.4%) | 29.8% (28.5% to 31.3%) |
| True odds (the ceiling) | 14.4% (13.9% to 15.0%) | 26.4% (25.6% to 27.3%) | 45.9% (44.8% to 47.0%) |

## Twins: 576 pairs, 455 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 455 | All pairs, 576 | The other customer told something that is no problem with this product, 297 | The other customer told only of something that is over, and said so, 78 | The other customer told only of somebody else's problem, 80 | The other customer told nothing on the subject, 121 |
|---|---|---|---|---|---|---|
| Regression | 54.1% (49.5% to 58.6%) | 50.5% (46.5% to 54.7%) | 54.2% (48.5% to 59.8%) | 52.6% (41.0% to 63.3%) | 55.0% (43.8% to 65.4%) | 37.2% (28.1% to 46.1%) |
| GBM | 78.2% (74.2% to 82.0%) | 73.4% (69.7% to 77.1%) | 77.1% (72.0% to 82.2%) | 79.5% (69.2% to 88.5%) | 81.2% (71.3% to 90.0%) | 55.4% (46.3% to 63.9%) |
| Google | 86.6% (83.2% to 89.5%) | 85.6% (82.5% to 88.4%) | 84.9% (80.3% to 88.5%) | 91.0% (82.6% to 96.2%) | 88.8% (80.0% to 95.0%) | 81.8% (74.0% to 89.3%) |
| GBM + Google | 87.0% (83.6% to 89.9%) | 84.9% (81.7% to 87.8%) | 86.2% (81.8% to 89.9%) | 85.9% (76.5% to 92.3%) | 91.2% (83.0% to 97.5%) | 76.9% (68.6% to 84.3%) |
| GBM, same formula without Google | 78.2% (74.2% to 82.0%) | 73.4% (69.7% to 77.1%) | 77.1% (72.0% to 82.2%) | 79.5% (69.2% to 88.5%) | 81.2% (71.3% to 90.0%) | 55.4% (46.3% to 63.9%) |
| GBM, tables only | 54.7% (50.1% to 59.2%) | 50.7% (46.6% to 55.0%) | 52.5% (46.9% to 58.2%) | 59.0% (47.4% to 69.2%) | 58.8% (47.5% to 68.9%) | 35.5% (27.3% to 44.4%) |
| GBM told the facts by hand | 93.8% (91.2% to 95.8%) | 93.1% (90.7% to 95.1%) | 97.3% (94.8% to 99.0%) | 75.6% (65.1% to 84.6%) | 98.8% (93.2% to 100.0%) | 90.1% (83.5% to 95.0%) |
| Google, tables only | 56.5% (51.9% to 61.0%) | 52.6% (48.5% to 56.8%) | 52.5% (46.9% to 58.1%) | 64.1% (53.0% to 74.4%) | 63.7% (52.5% to 73.8%) | 38.0% (29.8% to 46.9%) |
| Average of GBM and Google | 88.3% (85.1% to 91.2%) | 86.5% (83.4% to 89.2%) | 86.5% (82.2% to 90.2%) | 92.3% (84.2% to 97.4%) | 91.2% (83.0% to 96.2%) | 79.3% (71.3% to 86.0%) |
| The product's past return rate | 50.0% (45.4% to 54.6%) | 50.0% (45.9% to 54.1%) | 50.0% (44.4% to 55.6%) | 50.0% (39.2% to 60.8%) | 50.0% (39.3% to 60.7%) | 50.0% (41.2% to 58.8%) |
| True odds (the ceiling) | 97.6% (95.7% to 98.9%) | 97.6% (96.0% to 98.8%) | 98.3% (96.1% to 99.7%) | 98.7% (93.1% to 100.0%) | 93.8% (86.2% to 98.8%) | 97.5% (93.0% to 100.0%) |
| Google, no photos | 84.4% (80.8% to 87.5%) | 81.9% (78.6% to 85.1%) | 81.8% (77.0% to 86.2%) | 89.7% (81.0% to 96.2%) | 88.8% (80.0% to 95.0%) | 72.7% (64.2% to 81.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (45.5% to 54.7%) | 50.2% (46.1% to 54.2%) |
| More returns refused | 49.9% (45.3% to 54.5%) | 50.0% (45.9% to 54.1%) |
| More text by the customer | 51.5% (46.9% to 56.1%) | 50.8% (46.7% to 54.9%) |
| More conversations | 50.5% (46.0% to 55.1%) | 49.6% (45.5% to 53.6%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 127 | 0.72 (0.60 to 0.81) | 0.73 (0.62 to 0.83) | 0.39 (0.20 to 0.56) | 0.75 (0.63 to 0.84) |
| Runs into something told in words only | 106 | 0.71 (0.57 to 0.82) | 0.72 (0.58 to 0.82) | 0.34 (0.11 to 0.54) | 0.72 (0.59 to 0.83) |
| Runs into something told by photo only (few) | 3 | -1.00 | -1.00 | -1.00 | -1.00 |
| Runs into something told in words and by photo (few) | 18 | 0.63 (0.18 to 0.88) | 0.70 (0.32 to 0.92) | 0.65 (0.21 to 0.87) | 0.79 (0.44 to 0.96) |
| Runs into something never told | 168 | 0.72 (0.63 to 0.80) | 0.74 (0.64 to 0.81) | 0.69 (0.59 to 0.77) | 0.74 (0.65 to 0.81) |
| Runs into nothing | 6,275 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.83 (0.83 to 0.84) |
| False lead: told, but said to be over, or no problem here | 550 | 0.83 (0.80 to 0.86) | 0.84 (0.80 to 0.87) | 0.73 (0.67 to 0.77) | 0.83 (0.80 to 0.86) |
| Last contact by email | 2,340 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 1,626 | 0.81 (0.79 to 0.84) | 0.83 (0.81 to 0.85) | 0.74 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by phone | 2,604 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,115 | 0.78 (0.75 to 0.81) | 0.80 (0.77 to 0.82) | 0.75 (0.71 to 0.77) | 0.80 (0.77 to 0.82) |
| 2 or 3 conversations | 1,794 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 1,870 | 0.82 (0.80 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.82 to 0.85) |
| 8 or more conversations | 1,791 | 0.87 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.78 (0.75 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,301 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.75 (0.72 to 0.78) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return (few) | 32 | 0.64 (0.29 to 0.82) | 0.72 (0.40 to 0.88) | 0.56 (0.24 to 0.77) | 0.72 (0.42 to 0.87) |
| Never denied a return | 5,269 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.85) | 0.76 (0.75 to 0.78) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,367 | 0.83 (0.81 to 0.86) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.80) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 9 | 0.62 | 0.63 | 0.85 | 0.63 |
| No approved return left unsent | 5,203 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 829 | 0.76 (0.72 to 0.79) | 0.77 (0.73 to 0.80) | 0.70 (0.66 to 0.74) | 0.76 (0.73 to 0.79) |
| Customer for a year or more | 5,741 | 0.83 (0.82 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.84 to 0.85) |
| On sale for less than 3 months | 387 | 0.70 (0.64 to 0.75) | 0.74 (0.68 to 0.79) | 0.62 (0.55 to 0.68) | 0.74 (0.68 to 0.78) |
| On sale for 3 months or more | 6,183 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 4,039 | 0.81 (0.80 to 0.83) | 0.83 (0.81 to 0.84) | 0.75 (0.74 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 2,531 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 526 | 76.6% (72.8% to 80.1%) | 430 | 87.4% (84.0% to 90.5%) | 80.7% (76.7% to 84.2%) |
| told by photo only | 123 | 39.8% (31.6% to 48.7%) | 120 | 77.5% (69.2% to 85.0%) | 45.8% (36.7% to 55.0%) |
| told in words and by photo | 43 | 79.1% (64.6% to 90.7%) | 26 | 92.3% (75.9% to 100.0%) | 80.8% (62.1% to 92.3%) |
| never told | 163 | 3.1% (0.6% to 7.0%) | 0 | - | - |
| told less than 3 months ago | 51 | 68.6% (54.7% to 80.8%) | 26 | 96.2% (81.1% to 100.0%) | 84.6% (66.5% to 96.2%) |
| told 3 to 12 months ago | 157 | 74.5% (66.9% to 81.4%) | 131 | 88.5% (82.0% to 93.9%) | 71.8% (63.5% to 79.4%) |
| told 1 to 2 years ago | 156 | 68.6% (60.9% to 75.6%) | 134 | 84.3% (77.2% to 90.3%) | 77.6% (69.8% to 85.1%) |
| told more than 2 years ago | 328 | 69.2% (64.0% to 74.2%) | 285 | 83.9% (79.1% to 88.1%) | 71.2% (65.7% to 76.2%) |
| told by email | 280 | 67.9% (62.1% to 73.6%) | 245 | 84.9% (79.9% to 89.0%) | 69.8% (63.8% to 75.5%) |
| told by chat | 189 | 64.5% (57.5% to 71.3%) | 148 | 83.8% (77.0% to 89.9%) | 68.9% (61.1% to 76.3%) |
| told by phone | 223 | 78.0% (72.1% to 83.3%) | 183 | 88.0% (82.5% to 92.3%) | 82.0% (75.8% to 86.9%) |
| told no fact while being denied a return | 661 | 70.0% (66.4% to 73.7%) | 549 | 86.2% (83.0% to 88.9%) | 73.2% (69.4% to 76.9%) |
| told a fact while being denied a return | 31 | 74.2% (56.8% to 90.3%) | 27 | 74.1% (55.3% to 92.6%) | 77.8% (59.2% to 92.6%) |
| told no fact about a return approved but never sent | 683 | 70.3% (66.7% to 73.9%) | 571 | 85.8% (82.7% to 88.6%) | 73.4% (69.6% to 76.9%) |
| told a fact about a return approved but never sent (few) | 9 | 66.7% | 5 | 60.0% | 80.0% |
| 1 conversation | 114 | 71.9% (63.1% to 79.8%) | 102 | 87.2% (79.4% to 93.1%) | 77.5% (68.4% to 85.3%) |
| 2 or 3 conversations | 223 | 75.8% (69.8% to 80.9%) | 205 | 84.4% (78.8% to 89.3%) | 71.7% (65.2% to 78.0%) |
| 4 to 7 conversations | 212 | 67.9% (61.3% to 74.5%) | 172 | 87.2% (81.4% to 91.9%) | 79.1% (72.4% to 85.5%) |
| 8 or more conversations | 143 | 63.6% (55.3% to 71.5%) | 97 | 83.5% (74.9% to 90.7%) | 62.9% (52.9% to 72.2%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 55 | 9.1% (1.8% to 19.6%) | 33 | 66.7% (49.6% to 81.8%) | 84.9% (69.1% to 97.0%) | 114 | 1.8% (0.0% to 9.3%) |
| tall | 51 | 60.8% (46.7% to 73.3%) | 35 | 82.9% (67.3% to 94.3%) | 71.4% (54.9% to 85.7%) | 38 | 0.0% (0.0% to 9.6%) |
| petite | 50 | 60.0% (46.0% to 74.0%) | 38 | 84.2% (69.6% to 94.7%) | 65.8% (49.9% to 81.6%) | 61 | 13.1% (5.9% to 23.9%) |
| iphone_home | 39 | 74.4% (58.9% to 87.2%) | 35 | 88.6% (74.1% to 97.1%) | 94.3% (81.4% to 100.0%) | 52 | 0.0% (0.0% to 6.9%) |
| hates_assembly | 33 | 51.5% (33.3% to 69.7%) | 32 | 71.9% (54.6% to 87.5%) | 62.5% (45.2% to 78.1%) | 10 | 0.0% (0.0% to 27.8%) |
| hates_synthetics (few) | 29 | 75.9% (57.7% to 90.0%) | 23 | 95.7% (79.0% to 100.0%) | 87.0% (67.9% to 100.0%) | 76 | 4.0% (0.0% to 11.1%) |
| android_home (few) | 28 | 92.9% (77.3% to 100.0%) | 26 | 96.2% (81.1% to 100.0%) | 100.0% (87.1% to 100.0%) | 40 | 0.0% (0.0% to 8.8%) |
| no_apps (few) | 28 | 92.9% (77.3% to 100.0%) | 28 | 100.0% (87.9% to 100.0%) | 96.4% (82.3% to 100.0%) | 16 | 6.2% (0.0% to 28.3%) |
| wide_feet (few) | 28 | 100.0% (87.9% to 100.0%) | 22 | 90.9% (72.2% to 100.0%) | 63.6% (40.9% to 81.8%) | 35 | 5.7% (0.0% to 18.7%) |
| wool_itch (few) | 24 | 91.7% (74.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 64.7% (41.2% to 88.2%) | 59 | 1.7% (0.0% to 9.0%) |
| tiny_counter (few) | 21 | 71.4% (50.0% to 90.5%) | 21 | 71.4% (50.0% to 90.5%) | 66.7% (45.4% to 85.7%) | 26 | 0.0% (0.0% to 12.9%) |
| low_sugar (few) | 20 | 85.0% (64.0% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 60.0% (33.3% to 86.7%) | 15 | 0.0% (0.0% to 21.5%) |
| sleeps_hot (few) | 20 | 95.0% (76.4% to 100.0%) | 19 | 94.7% (75.4% to 100.0%) | 73.7% (51.2% to 89.5%) | 13 | 7.7% (0.0% to 33.3%) |
| helps_parent (few) | 19 | 10.5% (0.0% to 31.4%) | 17 | 58.8% (35.3% to 82.3%) | 47.1% (23.5% to 70.6%) | 33 | 0.0% (0.0% to 11.3%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 20 | 0.0% (0.0% to 16.1%) |
| vegan (few) | 18 | 100.0% (82.4% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 100.0% (75.8% to 100.0%) | 31 | 9.7% (0.0% to 24.9%) |
| partner_vetoes (few) | 17 | 47.1% (25.0% to 75.0%) | 10 | 90.0% (59.6% to 100.0%) | 60.0% (30.0% to 90.0%) | 44 | 0.0% (0.0% to 9.0%) |
| between_sizes (few) | 16 | 68.8% (43.8% to 87.5%) | 14 | 78.6% (52.4% to 100.0%) | 64.3% (35.7% to 85.7%) | 57 | 15.8% (5.7% to 28.4%) |
| small_hands (few) | 15 | 80.0% (54.8% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 60.0% (33.3% to 86.7%) | 9 | 0.0% |
| no_outdoor_space (few) | 14 | 100.0% (78.5% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 12 | 0.0% (0.0% to 24.2%) |
| fragrance_sensitive (few) | 13 | 100.0% (77.2% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 70.0% (39.7% to 90.0%) | 17 | 0.0% (0.0% to 19.4%) |
| nickel_allergy (few) | 13 | 92.3% (66.7% to 100.0%) | 11 | 90.9% (62.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 10 | 0.0% (0.0% to 27.8%) |
| induction_hob (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 63.6% (35.4% to 90.9%) | 18 | 0.0% (0.0% to 18.4%) |
| back_injury (few) | 10 | 90.0% (59.6% to 100.0%) | 9 | 77.8% | 66.7% | 15 | 13.3% (0.0% to 37.9%) |
| gluten_free (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 88.9% | 10 | 0.0% (0.0% to 27.8%) |
| no_plastic_food (few) | 10 | 100.0% (72.2% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 9 | 0.0% |
| one_event (few) | 10 | 20.0% (0.0% to 51.0%) | 10 | 90.0% (59.6% to 100.0%) | 50.0% (20.0% to 80.0%) | 21 | 0.0% (0.0% to 17.6%) |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 13 | 0.0% (0.0% to 24.2%) |
| old_wiring (few) | 9 | 44.4% | 9 | 77.8% | 66.7% | 10 | 0.0% (0.0% to 27.8%) |
| picky_cat (few) | 9 | 55.6% | 8 | 75.0% | 75.0% | 12 | 16.7% (0.0% to 46.2%) |
| heavy_chewer (few) | 8 | 75.0% | 8 | 100.0% | 62.5% | 12 | 8.3% (0.0% to 35.4%) |
| weak_wifi (few) | 8 | 87.5% | 8 | 75.0% | 75.0% | 4 | 0.0% |
| narrow_feet (few) | 7 | 71.4% | 7 | 85.7% | 42.9% | 18 | 0.0% (0.0% to 18.4%) |
| low_vision (few) | 6 | 66.7% | 5 | 60.0% | 60.0% | 13 | 0.0% (0.0% to 24.2%) |
| mouthing_toddler (few) | 6 | 33.3% | 6 | 66.7% | 83.3% | 13 | 0.0% (0.0% to 24.2%) |
| noise_sensitive (few) | 5 | 60.0% | 5 | 80.0% | 60.0% | 13 | 0.0% (0.0% to 22.8%) |
| small_apartment (few) | 5 | 80.0% | 4 | 100.0% | 100.0% | 14 | 7.1% (0.0% to 31.5%) |
| narrow_stairs (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 6 | 33.3% |
| big_head (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| old_tv (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 8 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 7 | 14.3% |
| wrist_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 6,234 | 116 | 0.948 (0.928 to 0.965) | 59.5% (49.5% to 69.0%) | 1.1% (0.8% to 1.4%) |
| twins | 1,152 | 576 | 0.926 (0.910 to 0.940) | 72.4% (68.6% to 75.9%) | 2.9% (1.7% to 4.7%) |

### What the photos add

Everyday orders with a photo in view, 2,531: ranking score 0.769 (0.751 to 0.788) with photos, 0.778 (0.760 to 0.796) without, difference -0.009 (-0.015 to -0.003).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 430 | 87.4% (84.0% to 90.5%) | 87.4% (84.0% to 90.5%) | +0.0 (-1.1 to +1.1) |
| told by photo only | 120 | 77.5% (69.2% to 85.0%) | 60.0% (50.8% to 69.2%) | +17.5 (+9.9 to +25.0) |
| told in words and by photo (few) | 26 | 92.3% (75.9% to 100.0%) | 92.3% (75.9% to 100.0%) | +0.0 (-14.8 to +14.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 158 | 121 | -0.03 (-0.15 to +0.11) | +0.01 (-0.10 to +0.12) | -0.03 (-0.14 to +0.07) |
| twins, over or somebody else's, against all others | 158 | 418 | -0.12 (-0.22 to -0.02) | -0.05 (-0.13 to +0.03) | -0.08 (-0.16 to -0.01) |
| twins, over | 78 | 121 | -0.09 (-0.22 to +0.05) | +0.04 (-0.08 to +0.15) | -0.04 (-0.15 to +0.08) |
| twins, somebody else's | 80 | 121 | +0.03 (-0.12 to +0.20) | -0.01 (-0.14 to +0.11) | -0.02 (-0.15 to +0.11) |
| twins, no problem with this product | 297 | 121 | +0.13 (+0.02 to +0.24) | +0.08 (-0.01 to +0.18) | +0.07 (-0.02 to +0.17) |
| everyday, any | 513 | 5442 | +0.09 (+0.03 to +0.15) | +0.04 (-0.02 to +0.09) | +0.04 (-0.02 to +0.09) |
| everyday, over | 17 | 5442 | +0.05 (-0.28 to +0.35) | +0.25 (-0.02 to +0.51) | +0.18 (-0.04 to +0.40) |
| everyday, no problem with this product | 499 | 5442 | +0.10 (+0.02 to +0.16) | +0.04 (-0.02 to +0.09) | +0.04 (-0.02 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 7,723 | 0 | 0 | 53,833,817 | 5,257 | 41,510 | 0.63 |
| test | tables | 7,726 | 0 | 0 | 32,271,087 | 3,284 | 24,889 | 0.48 |
| test | no_photos | 2,989 | 0 | 0 | 27,350,677 | 7,781 | 39,870 | 0.58 |
| past | messy | 3,983 | 0 | 0 | 16,798,988 | 3,177 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K85TYEAJZDR | Laundry Detergent Pods, 112 Count | 3% | 4% | 47% | 7% | 34% | yes |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 22% | 26% | no |
| Twins: told something that is no problem with this product | KWCNNS9NFS2 | Men's Running Shoes, Extra Wide | 23% | 22% | 21% | 21% | 16% | no |
| Twins: told only old news or somebody else's problem | KMJH5W4GEE7 | Aluminum Moka Pot, 6 Cup | 10% | 11% | 15% | 11% | 12% | no |
| Twins: told nothing on the subject | KAMDVJS62EF | Bluetooth Item Trackers for Android, 4-Pack | 13% | 14% | 17% | 13% | 10% | no |
| Everyday: runs into something told in words | KKJCQ9AR82M | OBD2 Code Reader | 11% | 14% | 38% | 18% | 54% | yes |
| Everyday: runs into something a photo showed | KBMQFGM5AJE | Gold-Tone Hoop Earrings, 3 Pairs | 6% | 6% | 37% | 8% | 16% | no |
| Everyday: runs into something never told | K8KPGJE668T | Bagless Upright Vacuum | 15% | 14% | 28% | 13% | 77% | yes |
| Everyday: a false lead | KRKPSEVFZCA | Petite Knit Pajama Set | 13% | 13% | 13% | 13% | 10% | no |
| Everyday: runs into nothing and came back | K3YF4F74NBV | Women's Half-Zip Fleece Pullover | 36% | 34% | 20% | 32% | 22% | yes |
| Everyday: runs into nothing and was kept | KFEV9CY2VNB | Chef's Knife, 8 in, High-Carbon Steel | 6% | 6% | 11% | 6% | 7% | no |
| All test orders: the customer told a fact while being denied a return | KHEPFQW248M | Packable Rain Jacket, Taped Seams | 35% | 33% | 23% | 31% | 4% | no |
