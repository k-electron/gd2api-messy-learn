# Report: live-test

> **PROVISIONAL: 8,396 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 4,317 of 9,410 past orders.**

Made 2026-12-31 02:09 UTC from 8,396 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.089 to -0.072), n = 7,150 of 3,282 customers<br>What M1 can show is limited: 136 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.089 to -0.072), n = 7,150 of 3,282 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 7,150 of 3,282 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.007 to +0.004). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.030 to -0.019), n = 7,150 of 3,282 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.5% (84.2% to 90.1%), n = 494<br>Google minus GBM, hard twins: right twins +9.1 (+5.1 to +13.2) points, n = 494<br>Hard pairs whose other customer told of something harmless here, 323: Google 85.8% (81.5% to 89.5%), GBM 77.4% (72.5% to 81.7%).<br>Hard pairs whose other customer told of something over, and said so, 85: Google 91.8% (84.0% to 97.7%), GBM 78.8% (69.0% to 87.1%).<br>Of these, an agent answered that it does not stand in the way, 48: Google 89.6% (77.8% to 97.9%), GBM 72.9% (59.0% to 83.4%).<br>Of these, an agent did not answer that it does not stand in the way, 37: Google 94.6% (82.3% to 100.0%), GBM 86.5% (72.0% to 97.3%).<br>Hard pairs whose other customer told of somebody else's problem, 86: Google 89.5% (81.3% to 95.3%), GBM 81.4% (71.9% to 89.5%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (3.1 to 3.8) points, n = 7,150 of 3,282 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+3.1 to +3.8) points, n = 7,150 of 3,282 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 81.6% (72.2% to 89.7%), n = 87<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 66.7% (56.2% to 77.0%), n = 87<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +14.9 (+6.8 to +23.2) points, n = 87<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 87 pairs: 81.6% (72.2% to 89.7%) with photos, 66.7% (56.2% to 77.0%) without. The photos move Google from the wrong customer to the right one in 14 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 54 pairs remain without the 33 in which a customer's words describe another view than the picture: 79.6% (67.1% to 88.9%) with photos, 63.0% (49.6% to 75.9%) without. The photos move Google from the wrong customer to the right one in 10 pairs and from the right one to the wrong one in 1.<br>All 96 hard pairs told by photo only: 83.3% (74.6% to 90.6%) with photos, 68.8% (58.9% to 77.1%) without. The photos move Google from the wrong customer to the right one in 15 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.7% (44.7% to 64.3%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.020 (-0.142 to 0.100), n = 129 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.000 (-0.002 to +0.002), n = 7,150 of 3,282 customers<br>The gain is too small to matter. |

## Everyday orders: 7,150, of 3,282 customers

Orders of one customer are alike, so they tell as much as 4,878 independent orders would about the true odds, and as 6,645 about what came back.

14.2% (13.3% to 15.0%) came back. Saying that of every order would give a log loss of 0.408 (0.393 to 0.423).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.828 (0.818 to 0.837) | 0.745 (0.729 to 0.761) | 0.360 (0.345 to 0.374) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM | 0.838 (0.829 to 0.847) | 0.749 (0.733 to 0.765) | 0.358 (0.344 to 0.372) | 0.4 (0.3 to 0.7) | +0.3 (-0.0 to +0.6) |
| Google | 0.757 (0.745 to 0.769) | 0.721 (0.705 to 0.738) | 0.379 (0.365 to 0.393) | 3.5 (3.1 to 3.8) | +3.5 (+3.1 to +3.8) |
| GBM + Google | 0.837 (0.828 to 0.846) | 0.749 (0.733 to 0.765) | 0.358 (0.344 to 0.372) | 0.7 (0.5 to 1.0) | +0.2 (-0.1 to +0.5) |
| GBM, same formula without Google | 0.838 (0.829 to 0.847) | 0.749 (0.733 to 0.765) | 0.358 (0.344 to 0.372) | 0.6 (0.4 to 0.9) | +0.0 (-0.3 to +0.3) |
| GBM, tables only | 0.838 (0.828 to 0.846) | 0.747 (0.731 to 0.762) | 0.359 (0.345 to 0.373) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM told the facts by hand | 0.840 (0.830 to 0.848) | 0.752 (0.736 to 0.768) | 0.356 (0.342 to 0.370) | 0.4 (0.3 to 0.7) | +0.3 (-0.0 to +0.5) |
| Google, tables only | 0.782 (0.770 to 0.792) | 0.726 (0.709 to 0.743) | 0.369 (0.355 to 0.384) | 1.3 (1.0 to 1.6) | +1.2 (+0.9 to +1.5) |
| Average of GBM and Google | 0.813 (0.802 to 0.823) | 0.739 (0.723 to 0.756) | 0.364 (0.350 to 0.377) | 1.9 (1.6 to 2.2) | +1.9 (+1.6 to +2.2) |
| The product's past return rate | 0.766 (0.754 to 0.779) | 0.722 (0.706 to 0.739) | 0.369 (0.355 to 0.384) | 0.2 (0.2 to 0.6) | +0.2 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.794 to 0.823) | 0.319 (0.304 to 0.334) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.013 to -0.007) | -0.004 (-0.007 to -0.001) | +0.002 (+0.000 to +0.003) |
| Regression minus Google | +0.071 (+0.062 to +0.079) | +0.024 (+0.016 to +0.032) | -0.020 (-0.024 to -0.015) |
| Regression minus GBM + Google | -0.009 (-0.012 to -0.005) | -0.004 (-0.007 to -0.000) | +0.001 (-0.000 to +0.003) |
| GBM minus Google | +0.081 (+0.072 to +0.089) | +0.028 (+0.020 to +0.035) | -0.021 (-0.026 to -0.017) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.080 (-0.087 to -0.072) | -0.027 (-0.035 to -0.020) | +0.021 (+0.017 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.5% (14.7% to 16.4%) | 28.0% (26.9% to 29.0%) | 46.2% (45.1% to 47.3%) |
| GBM | 16.3% (15.5% to 17.2%) | 28.4% (27.4% to 29.5%) | 47.1% (46.0% to 48.2%) |
| Google | 14.0% (13.2% to 14.9%) | 25.9% (24.9% to 27.0%) | 43.5% (42.3% to 44.7%) |
| GBM + Google | 16.3% (15.4% to 17.1%) | 28.4% (27.4% to 29.4%) | 47.2% (46.1% to 48.3%) |
| GBM, same formula without Google | 16.3% (15.5% to 17.2%) | 28.4% (27.4% to 29.5%) | 47.1% (46.0% to 48.2%) |
| GBM, tables only | 16.1% (15.1% to 16.8%) | 28.0% (27.0% to 29.1%) | 46.6% (45.5% to 47.8%) |
| GBM told the facts by hand | 16.7% (16.0% to 17.6%) | 28.6% (27.7% to 29.7%) | 47.3% (46.2% to 48.5%) |
| Google, tables only | 14.9% (14.1% to 15.6%) | 26.2% (25.2% to 27.2%) | 44.3% (43.2% to 45.5%) |
| Average of GBM and Google | 15.7% (14.9% to 16.5%) | 27.3% (26.3% to 28.4%) | 46.1% (44.9% to 47.2%) |
| The product's past return rate | 13.1% (12.2% to 14.0%) | 24.0% (22.9% to 25.1%) | 42.9% (41.6% to 44.1%) |
| True odds (the ceiling) | 24.9% (24.3% to 25.4%) | 39.0% (38.2% to 39.7%) | 56.5% (55.7% to 57.2%) |

## Twin orders: 1,246, of 1,246 customers

25.4% (23.3% to 27.8%) came back. Saying that of every order would give a log loss of 0.567 (0.544 to 0.592).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.535 (0.499 to 0.570) | 0.628 (0.594 to 0.662) | 0.580 (0.540 to 0.620) | 8.6 (8.0 to 9.3) | -8.6 (-9.2 to -7.9) |
| GBM | 0.671 (0.640 to 0.698) | 0.673 (0.640 to 0.707) | 0.547 (0.510 to 0.583) | 6.9 (6.2 to 7.4) | -6.9 (-7.4 to -6.2) |
| Google | 0.652 (0.621 to 0.681) | 0.670 (0.637 to 0.706) | 0.601 (0.568 to 0.634) | 8.7 (7.9 to 10.0) | +8.5 (+7.3 to +9.8) |
| GBM + Google | 0.728 (0.702 to 0.752) | 0.693 (0.660 to 0.727) | 0.531 (0.497 to 0.564) | 5.5 (4.9 to 6.1) | -5.5 (-6.1 to -4.9) |
| GBM, same formula without Google | 0.671 (0.640 to 0.698) | 0.673 (0.640 to 0.707) | 0.548 (0.512 to 0.585) | 7.4 (6.8 to 8.0) | -7.4 (-8.0 to -6.8) |
| GBM, tables only | 0.542 (0.504 to 0.576) | 0.625 (0.591 to 0.659) | 0.582 (0.543 to 0.623) | 8.9 (8.4 to 9.6) | -8.9 (-9.5 to -8.3) |
| GBM told the facts by hand | 0.796 (0.776 to 0.815) | 0.717 (0.685 to 0.751) | 0.510 (0.480 to 0.540) | 1.6 (1.1 to 2.3) | -1.6 (-2.2 to -1.0) |
| Google, tables only | 0.539 (0.500 to 0.573) | 0.626 (0.593 to 0.661) | 0.579 (0.540 to 0.617) | 7.1 (6.5 to 7.9) | -6.7 (-7.4 to -6.0) |
| Average of GBM and Google | 0.703 (0.675 to 0.729) | 0.688 (0.655 to 0.724) | 0.527 (0.498 to 0.556) | 2.9 (2.2 to 3.7) | +0.8 (+0.0 to +1.6) |
| The product's past return rate | 0.488 (0.451 to 0.522) | 0.607 (0.574 to 0.640) | 0.588 (0.548 to 0.629) | 8.9 (8.3 to 9.6) | -8.9 (-9.6 to -8.3) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.777 (0.749 to 0.809) | 0.472 (0.441 to 0.502) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.136 (-0.154 to -0.120) | -0.046 (-0.061 to -0.031) | +0.033 (+0.025 to +0.042) |
| Regression minus Google | -0.117 (-0.157 to -0.078) | -0.043 (-0.078 to -0.009) | -0.021 (-0.059 to +0.019) |
| Regression minus GBM + Google | -0.193 (-0.215 to -0.174) | -0.065 (-0.084 to -0.047) | +0.049 (+0.038 to +0.061) |
| GBM minus Google | +0.019 (-0.015 to +0.054) | +0.003 (-0.028 to +0.033) | -0.054 (-0.089 to -0.018) |
| GBM minus GBM + Google | -0.057 (-0.064 to -0.051) | -0.019 (-0.026 to -0.013) | +0.016 (+0.012 to +0.020) |
| Google minus GBM + Google | -0.076 (-0.107 to -0.046) | -0.022 (-0.049 to +0.004) | +0.070 (+0.038 to +0.102) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.0% (8.0% to 10.1%) | 17.4% (15.9% to 18.8%) | 31.0% (29.3% to 32.5%) |
| GBM | 10.3% (9.2% to 11.1%) | 20.2% (19.0% to 21.5%) | 36.1% (34.4% to 37.6%) |
| Google | 8.3% (7.4% to 9.1%) | 17.1% (15.8% to 18.2%) | 31.8% (30.1% to 33.4%) |
| GBM + Google | 11.5% (10.5% to 12.3%) | 20.8% (19.7% to 22.1%) | 37.1% (35.7% to 38.8%) |
| GBM, same formula without Google | 10.3% (9.2% to 11.1%) | 20.2% (19.0% to 21.5%) | 36.1% (34.4% to 37.6%) |
| GBM, tables only | 8.8% (7.8% to 9.9%) | 17.4% (15.9% to 18.9%) | 31.4% (29.6% to 33.0%) |
| GBM told the facts by hand | 11.7% (10.9% to 12.5%) | 22.9% (21.9% to 23.9%) | 39.7% (38.2% to 41.1%) |
| Google, tables only | 8.3% (7.2% to 9.4%) | 17.2% (15.8% to 18.8%) | 32.3% (30.6% to 34.0%) |
| Average of GBM and Google | 11.5% (10.4% to 12.3%) | 19.8% (18.4% to 21.1%) | 34.3% (32.5% to 35.6%) |
| The product's past return rate | 8.6% (8.0% to 9.3%) | 16.4% (15.5% to 17.3%) | 30.0% (28.7% to 31.4%) |
| True odds (the ceiling) | 14.5% (14.0% to 15.0%) | 26.5% (25.7% to 27.4%) | 46.0% (44.9% to 47.1%) |

## Twins: 623 pairs, 494 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 494 | All pairs, 623 | The other customer told something that is no problem with this product, 323 | The other customer told only of something that is over, and said so, 85 | The other customer told only of somebody else's problem, 86 | The other customer told nothing on the subject, 129 |
|---|---|---|---|---|---|---|
| Regression | 54.0% (49.6% to 58.5%) | 50.6% (46.6% to 54.6%) | 54.5% (48.9% to 60.1%) | 51.8% (41.2% to 62.4%) | 54.6% (44.2% to 65.1%) | 37.2% (28.7% to 45.8%) |
| GBM | 78.3% (74.5% to 81.8%) | 73.5% (69.9% to 76.8%) | 77.4% (72.5% to 81.7%) | 78.8% (69.0% to 87.1%) | 81.4% (71.9% to 89.5%) | 55.0% (46.4% to 63.6%) |
| Google | 87.5% (84.2% to 90.1%) | 86.4% (83.4% to 89.1%) | 85.8% (81.5% to 89.2%) | 91.8% (84.0% to 96.5%) | 89.5% (81.3% to 95.3%) | 82.2% (74.7% to 89.1%) |
| GBM + Google | 86.8% (83.6% to 89.7%) | 84.6% (81.5% to 87.3%) | 85.8% (81.5% to 89.5%) | 85.9% (76.9% to 92.9%) | 91.9% (84.1% to 96.5%) | 76.0% (67.9% to 83.0%) |
| GBM, same formula without Google | 78.3% (74.5% to 81.8%) | 73.5% (69.9% to 76.8%) | 77.4% (72.5% to 81.7%) | 78.8% (69.0% to 87.1%) | 81.4% (71.9% to 89.5%) | 55.0% (46.4% to 63.6%) |
| GBM, tables only | 54.7% (50.2% to 59.3%) | 50.6% (46.6% to 54.5%) | 52.9% (47.5% to 58.3%) | 57.6% (47.0% to 68.2%) | 58.1% (47.6% to 68.6%) | 34.9% (26.4% to 43.4%) |
| GBM told the facts by hand | 93.7% (91.2% to 95.8%) | 92.9% (90.6% to 94.9%) | 97.2% (94.8% to 98.8%) | 75.3% (65.2% to 84.7%) | 98.8% (93.7% to 100.0%) | 89.9% (83.5% to 95.3%) |
| Google, tables only | 56.5% (52.1% to 60.8%) | 52.5% (48.3% to 56.4%) | 52.9% (47.4% to 58.3%) | 63.5% (52.9% to 73.0%) | 62.8% (52.2% to 73.3%) | 37.2% (29.3% to 45.8%) |
| Average of GBM and Google | 88.9% (85.8% to 91.7%) | 87.0% (84.1% to 89.6%) | 87.0% (82.9% to 90.7%) | 92.9% (85.4% to 97.7%) | 91.9% (84.1% to 97.7%) | 79.8% (72.1% to 86.8%) |
| The product's past return rate | 50.0% (45.6% to 54.4%) | 50.0% (46.1% to 53.9%) | 50.0% (44.6% to 55.4%) | 50.0% (39.6% to 60.4%) | 50.0% (39.7% to 60.3%) | 50.0% (41.5% to 58.5%) |
| True odds (the ceiling) | 97.8% (96.1% to 99.0%) | 97.8% (96.3% to 98.9%) | 98.5% (96.4% to 99.7%) | 98.8% (93.6% to 100.0%) | 94.2% (87.1% to 98.8%) | 97.7% (93.4% to 100.0%) |
| Google, no photos | 84.4% (81.0% to 87.5%) | 82.2% (79.0% to 85.1%) | 81.7% (77.2% to 85.8%) | 90.6% (82.5% to 96.5%) | 88.4% (79.9% to 95.3%) | 73.6% (65.4% to 81.4%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (45.8% to 54.6%) | 50.2% (46.3% to 54.1%) |
| More returns refused | 49.9% (45.5% to 54.3%) | 50.0% (46.1% to 53.9%) |
| More text by the customer | 51.3% (46.9% to 56.0%) | 50.8% (46.9% to 54.7%) |
| More conversations | 50.9% (46.5% to 55.3%) | 49.9% (46.0% to 53.8%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 136 | 0.71 (0.59 to 0.80) | 0.73 (0.62 to 0.82) | 0.39 (0.21 to 0.55) | 0.74 (0.64 to 0.83) |
| Runs into something told in words only | 114 | 0.70 (0.56 to 0.81) | 0.72 (0.58 to 0.82) | 0.35 (0.16 to 0.52) | 0.72 (0.58 to 0.82) |
| Runs into something told by photo only (few) | 3 | -1.00 | -1.00 | -1.00 | -1.00 |
| Runs into something told in words and by photo (few) | 19 | 0.63 (0.17 to 0.88) | 0.69 (0.25 to 0.92) | 0.63 (0.21 to 0.84) | 0.74 (0.34 to 0.94) |
| Runs into something never told | 188 | 0.72 (0.63 to 0.79) | 0.73 (0.64 to 0.80) | 0.69 (0.60 to 0.76) | 0.72 (0.64 to 0.80) |
| Runs into nothing | 6,826 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.84) |
| False lead: told, but said to be over, or no problem here | 589 | 0.84 (0.80 to 0.87) | 0.84 (0.81 to 0.87) | 0.74 (0.69 to 0.78) | 0.84 (0.80 to 0.87) |
| Last contact by email | 2,537 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 1,775 | 0.82 (0.79 to 0.83) | 0.83 (0.81 to 0.85) | 0.74 (0.72 to 0.77) | 0.83 (0.81 to 0.84) |
| Last contact by phone | 2,838 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,210 | 0.78 (0.76 to 0.81) | 0.80 (0.77 to 0.82) | 0.75 (0.71 to 0.77) | 0.80 (0.77 to 0.82) |
| 2 or 3 conversations | 1,949 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.84) | 0.75 (0.73 to 0.78) | 0.82 (0.81 to 0.84) |
| 4 to 7 conversations | 2,041 | 0.82 (0.80 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 1,950 | 0.87 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.78 (0.75 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,422 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return (few) | 36 | 0.64 (0.34 to 0.82) | 0.73 (0.46 to 0.89) | 0.59 (0.26 to 0.78) | 0.74 (0.48 to 0.89) |
| Never denied a return | 5,728 | 0.82 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.83 (0.82 to 0.85) |
| Had an approved return that was never sent | 1,513 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.80) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 12 | 0.61 | 0.64 | 0.78 | 0.67 |
| No approved return left unsent | 5,637 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 912 | 0.76 (0.73 to 0.79) | 0.77 (0.73 to 0.80) | 0.71 (0.67 to 0.75) | 0.77 (0.73 to 0.79) |
| Customer for a year or more | 6,238 | 0.84 (0.82 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| On sale for less than 3 months | 431 | 0.71 (0.65 to 0.76) | 0.74 (0.69 to 0.79) | 0.62 (0.56 to 0.68) | 0.74 (0.69 to 0.79) |
| On sale for 3 months or more | 6,719 | 0.84 (0.83 to 0.85) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 4,399 | 0.82 (0.80 to 0.83) | 0.83 (0.81 to 0.84) | 0.75 (0.74 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 2,751 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.77 (0.75 to 0.78) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 568 | 76.1% (72.2% to 79.7%) | 464 | 88.1% (84.9% to 90.8%) | 80.8% (76.9% to 84.1%) |
| told by photo only | 135 | 41.5% (32.6% to 49.9%) | 132 | 78.8% (71.0% to 85.6%) | 46.2% (37.1% to 54.7%) |
| told in words and by photo | 45 | 77.8% (63.5% to 89.1%) | 27 | 92.6% (76.6% to 100.0%) | 81.5% (63.3% to 96.3%) |
| never told | 183 | 2.7% (0.5% to 6.2%) | 0 | - | - |
| told less than 3 months ago | 55 | 67.3% (53.9% to 79.6%) | 28 | 96.4% (82.3% to 100.0%) | 85.7% (68.5% to 96.4%) |
| told 3 to 12 months ago | 173 | 73.4% (66.1% to 80.1%) | 144 | 89.6% (83.5% to 94.4%) | 71.5% (63.7% to 78.5%) |
| told 1 to 2 years ago | 165 | 69.7% (62.3% to 76.4%) | 143 | 85.3% (78.6% to 90.9%) | 78.3% (70.9% to 85.3%) |
| told more than 2 years ago | 355 | 68.7% (63.7% to 73.5%) | 308 | 84.4% (79.9% to 88.3%) | 71.1% (65.8% to 76.3%) |
| told by email | 306 | 67.3% (61.8% to 72.4%) | 267 | 85.8% (81.1% to 89.5%) | 69.7% (63.9% to 75.3%) |
| told by chat | 205 | 64.4% (57.6% to 70.7%) | 161 | 84.5% (78.1% to 89.4%) | 69.6% (62.1% to 76.4%) |
| told by phone | 237 | 78.1% (72.3% to 83.5%) | 195 | 88.7% (83.5% to 92.8%) | 82.0% (76.1% to 87.2%) |
| told no fact while being denied a return | 709 | 69.8% (66.2% to 73.1%) | 589 | 86.9% (84.0% to 89.5%) | 73.3% (69.6% to 76.9%) |
| told a fact while being denied a return | 39 | 71.8% (56.2% to 84.6%) | 34 | 76.5% (60.0% to 88.2%) | 76.5% (60.0% to 91.2%) |
| told no fact about a return approved but never sent | 739 | 70.0% (66.5% to 73.2%) | 618 | 86.6% (83.7% to 89.0%) | 73.5% (69.8% to 76.9%) |
| told a fact about a return approved but never sent (few) | 9 | 66.7% | 5 | 60.0% | 80.0% |
| 1 conversation | 118 | 71.2% (62.5% to 78.8%) | 105 | 87.6% (80.0% to 93.3%) | 78.1% (69.3% to 85.7%) |
| 2 or 3 conversations | 242 | 75.6% (69.8% to 81.0%) | 223 | 85.7% (80.4% to 90.1%) | 71.8% (65.5% to 77.6%) |
| 4 to 7 conversations | 229 | 68.1% (61.7% to 74.0%) | 188 | 87.8% (82.3% to 92.5%) | 79.3% (72.9% to 85.1%) |
| 8 or more conversations | 159 | 62.9% (54.8% to 70.9%) | 107 | 84.1% (75.7% to 90.6%) | 62.6% (53.2% to 72.0%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 59 | 8.5% (1.7% to 18.4%) | 35 | 68.6% (52.0% to 82.9%) | 85.7% (70.6% to 97.1%) | 126 | 1.6% (0.0% to 8.4%) |
| petite | 57 | 57.9% (44.8% to 71.2%) | 42 | 85.7% (72.2% to 95.2%) | 69.0% (54.0% to 83.3%) | 65 | 12.3% (4.7% to 22.6%) |
| tall | 52 | 61.5% (47.1% to 75.0%) | 36 | 83.3% (68.1% to 94.4%) | 72.2% (56.0% to 86.1%) | 41 | 0.0% (0.0% to 9.0%) |
| iphone_home | 40 | 75.0% (59.8% to 87.5%) | 36 | 88.9% (74.7% to 97.2%) | 94.4% (81.9% to 100.0%) | 55 | 0.0% (0.0% to 6.5%) |
| hates_assembly | 36 | 55.6% (38.9% to 72.2%) | 35 | 74.3% (57.9% to 88.6%) | 65.7% (48.6% to 80.0%) | 13 | 0.0% (0.0% to 22.8%) |
| hates_synthetics | 33 | 69.7% (52.4% to 85.3%) | 27 | 92.6% (76.6% to 100.0%) | 85.2% (67.5% to 96.3%) | 85 | 4.7% (1.1% to 11.6%) |
| android_home | 30 | 93.3% (78.7% to 100.0%) | 28 | 96.4% (82.3% to 100.0%) | 96.4% (82.3% to 100.0%) | 44 | 0.0% (0.0% to 8.0%) |
| no_apps (few) | 29 | 93.1% (78.0% to 100.0%) | 29 | 100.0% (88.3% to 100.0%) | 96.5% (82.8% to 100.0%) | 17 | 5.9% (0.0% to 27.0%) |
| wide_feet (few) | 29 | 100.0% (88.3% to 100.0%) | 23 | 91.3% (73.2% to 100.0%) | 65.2% (44.9% to 82.6%) | 35 | 5.7% (0.0% to 18.7%) |
| wool_itch (few) | 28 | 92.9% (77.3% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 61.9% (40.9% to 81.0%) | 65 | 1.5% (0.0% to 8.2%) |
| tiny_counter (few) | 24 | 62.5% (41.7% to 79.2%) | 23 | 73.9% (53.5% to 91.3%) | 69.6% (49.1% to 87.0%) | 26 | 0.0% (0.0% to 12.9%) |
| low_sugar (few) | 21 | 85.7% (65.4% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 62.5% (37.5% to 87.5%) | 15 | 0.0% (0.0% to 21.5%) |
| sleeps_hot (few) | 21 | 95.2% (77.3% to 100.0%) | 20 | 95.0% (76.4% to 100.0%) | 75.0% (53.1% to 90.1%) | 13 | 7.7% (0.0% to 33.3%) |
| helps_parent (few) | 19 | 10.5% (0.0% to 31.4%) | 17 | 58.8% (35.3% to 82.3%) | 47.1% (23.5% to 70.6%) | 34 | 0.0% (0.0% to 11.0%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 20 | 0.0% (0.0% to 16.1%) |
| partner_vetoes (few) | 19 | 42.1% (22.2% to 65.0%) | 12 | 91.7% (64.6% to 100.0%) | 66.7% (39.1% to 91.7%) | 46 | 0.0% (0.0% to 8.8%) |
| vegan (few) | 19 | 100.0% (83.2% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 100.0% (75.8% to 100.0%) | 34 | 8.8% (0.0% to 23.0%) |
| between_sizes (few) | 18 | 72.2% (49.1% to 88.9%) | 15 | 80.0% (54.8% to 100.0%) | 66.7% (40.0% to 86.7%) | 64 | 14.1% (5.9% to 25.4%) |
| small_hands (few) | 17 | 82.3% (59.0% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 64.7% (41.2% to 88.2%) | 9 | 0.0% |
| fragrance_sensitive (few) | 15 | 100.0% (79.6% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 58.3% (31.9% to 83.3%) | 17 | 0.0% (0.0% to 19.4%) |
| induction_hob (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 61.5% (30.8% to 84.6%) | 21 | 0.0% (0.0% to 16.1%) |
| nickel_allergy (few) | 14 | 92.9% (68.5% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 41.7% (16.7% to 68.0%) | 10 | 0.0% (0.0% to 27.8%) |
| no_outdoor_space (few) | 14 | 100.0% (78.5% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 15 | 0.0% (0.0% to 20.4%) |
| no_plastic_food (few) | 13 | 100.0% (77.2% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 83.3% (55.2% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| back_injury (few) | 11 | 90.9% (62.3% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 16 | 12.5% (0.0% to 36.0%) |
| one_event (few) | 11 | 18.2% (0.0% to 47.7%) | 11 | 81.8% (52.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 22 | 0.0% (0.0% to 16.8%) |
| gluten_free (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 88.9% | 10 | 0.0% (0.0% to 27.8%) |
| old_wiring (few) | 10 | 40.0% (10.0% to 70.0%) | 10 | 80.0% (49.0% to 100.0%) | 70.0% (39.7% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 13 | 0.0% (0.0% to 24.2%) |
| picky_cat (few) | 9 | 55.6% | 8 | 75.0% | 75.0% | 15 | 13.3% (0.0% to 38.7%) |
| heavy_chewer (few) | 8 | 75.0% | 8 | 100.0% | 62.5% | 12 | 8.3% (0.0% to 35.4%) |
| weak_wifi (few) | 8 | 87.5% | 8 | 75.0% | 75.0% | 4 | 0.0% |
| low_vision (few) | 7 | 71.4% | 6 | 66.7% | 50.0% | 14 | 0.0% (0.0% to 22.8%) |
| narrow_feet (few) | 7 | 71.4% | 7 | 85.7% | 42.9% | 20 | 0.0% (0.0% to 16.8%) |
| small_apartment (few) | 7 | 71.4% | 6 | 100.0% | 100.0% | 15 | 6.7% (0.0% to 29.8%) |
| mouthing_toddler (few) | 6 | 33.3% | 6 | 66.7% | 83.3% | 14 | 0.0% (0.0% to 22.8%) |
| noise_sensitive (few) | 5 | 60.0% | 5 | 80.0% | 60.0% | 14 | 0.0% (0.0% to 21.5%) |
| big_head (few) | 4 | 100.0% | 4 | 100.0% | 75.0% | 4 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 7 | 42.9% |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| old_tv (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 8 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 9 | 11.1% |
| wrist_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 6,789 | 125 | 0.949 (0.930 to 0.965) | 57.6% (48.2% to 67.5%) | 1.1% (0.8% to 1.4%) |
| twins | 1,246 | 623 | 0.928 (0.912 to 0.942) | 72.4% (68.7% to 76.1%) | 2.9% (1.6% to 4.5%) |

### What the photos add

Everyday orders with a photo in view, 2,751: ranking score 0.767 (0.746 to 0.784) with photos, 0.776 (0.758 to 0.794) without, difference -0.010 (-0.016 to -0.004).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 464 | 88.1% (84.9% to 91.0%) | 88.1% (84.9% to 91.0%) | +0.0 (-1.1 to +1.1) |
| told by photo only | 132 | 78.8% (71.0% to 85.6%) | 59.1% (50.6% to 67.4%) | +19.7 (+12.1 to +27.3) |
| told in words and by photo (few) | 27 | 92.6% (76.6% to 100.0%) | 92.6% (76.6% to 100.0%) | +0.0 (-14.3 to +14.3) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 171 | 129 | -0.02 (-0.14 to +0.11) | +0.03 (-0.07 to +0.13) | -0.02 (-0.12 to +0.08) |
| twins, over or somebody else's, against all others | 171 | 452 | -0.10 (-0.21 to -0.01) | -0.04 (-0.12 to +0.04) | -0.08 (-0.16 to -0.00) |
| twins, over | 85 | 129 | -0.08 (-0.21 to +0.06) | +0.06 (-0.05 to +0.17) | -0.03 (-0.13 to +0.08) |
| twins, somebody else's | 86 | 129 | +0.04 (-0.10 to +0.18) | -0.00 (-0.13 to +0.12) | -0.01 (-0.14 to +0.11) |
| twins, no problem with this product | 323 | 129 | +0.12 (+0.01 to +0.23) | +0.10 (-0.01 to +0.20) | +0.08 (-0.02 to +0.19) |
| everyday, any | 551 | 5930 | +0.09 (+0.03 to +0.16) | +0.05 (-0.00 to +0.10) | +0.05 (-0.00 to +0.10) |
| everyday, over | 20 | 5930 | +0.07 (-0.21 to +0.33) | +0.24 (+0.02 to +0.48) | +0.19 (-0.01 to +0.39) |
| everyday, no problem with this product | 534 | 5930 | +0.09 (+0.03 to +0.16) | +0.04 (-0.01 to +0.10) | +0.05 (-0.01 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 8,398 | 0 | 0 | 58,497,218 | 5,262 | 41,510 | 0.63 |
| test | tables | 8,399 | 0 | 0 | 35,032,644 | 3,284 | 24,889 | 0.48 |
| test | no_photos | 3,249 | 0 | 0 | 29,599,906 | 7,814 | 39,870 | 0.58 |
| past | messy | 4,317 | 0 | 0 | 18,259,600 | 3,187 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KEWHN4VGGH5 | Tempered Glass Screen Protector, 3-Pack | 6% | 14% | 47% | 19% | 32% | yes |
| Twins: told by photo only | KC6MJ8KWT9E | Balloon Garland Kit, 110 Pieces | 21% | 24% | 31% | 23% | 59% | no |
| Twins: told something that is no problem with this product | KZGBDCEFJTA | Smartwatch for Android, 1.4 in | 25% | 19% | 20% | 19% | 10% | no |
| Twins: told only old news or somebody else's problem | KQYPZC2AHW6 | 4K Indoor/Outdoor Security Camera | 10% | 11% | 15% | 11% | 6% | no |
| Twins: told nothing on the subject | KAMDVJS62EF | Bluetooth Item Trackers for Android, 4-Pack | 13% | 14% | 17% | 14% | 10% | no |
| Everyday: runs into something told in words | KAA92NHT99Y | Women's Pima Cotton Boatneck Top | 24% | 30% | 36% | 28% | 32% | yes |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 28% | 31% | yes |
| Everyday: runs into something never told | K3Q89SDP355 | Wool Watch Cap | 14% | 14% | 27% | 14% | 62% | no |
| Everyday: a false lead | KRKPSEVFZCA | Petite Knit Pajama Set | 13% | 13% | 13% | 13% | 10% | no |
| Everyday: runs into nothing and came back | KR2EB58AVHX | Over-Ear Noise Cancelling Headphones | 15% | 15% | 20% | 14% | 20% | yes |
| Everyday: runs into nothing and was kept | K4K9W8JVQS7 | Stainless Saucepan with Pour Spouts, 2 qt | 12% | 12% | 11% | 11% | 11% | no |
| All test orders: the customer told a fact while being denied a return | K2DC4HMRVAP | Women's Lightweight Puffer Vest | 16% | 24% | 26% | 26% | 30% | no |
