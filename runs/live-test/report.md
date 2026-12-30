# Report: live-test

> **PROVISIONAL: 6,249 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 3,175 of 9,410 past orders.**

Made 2026-12-30 12:10 UTC from 6,249 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.090 to -0.071), n = 5,319 of 2,781 customers<br>What M1 can show is limited: 101 of these orders (1.9% (1.5% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.010 to 0.018) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.080 (-0.089 to -0.070), n = 5,319 of 2,781 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.002 (-0.003 to -0.000), n = 5,319 of 2,781 customers<br>With doubt about the formula's weights: -0.002 (-0.010 to +0.007). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.031 to -0.017), n = 5,319 of 2,781 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.0% (83.2% to 90.2%), n = 376<br>Google minus GBM, hard twins: right twins +9.0 (+4.0 to +13.9) points, n = 376<br>Hard pairs whose other customer told of something harmless here, 242: Google 83.9% (78.7% to 88.4%), GBM 76.4% (70.7% to 81.8%).<br>Hard pairs whose other customer told of something over, and said so, 69: Google 97.1% (90.0% to 100.0%), GBM 81.2% (70.4% to 89.9%).<br>Of these, an agent answered that it does not stand in the way, 39: Google 94.9% (83.1% to 100.0%), GBM 74.4% (58.9% to 87.2%).<br>Of these, an agent did not answer that it does not stand in the way, 30: Google 100.0% (88.6% to 100.0%), GBM 90.0% (74.4% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 65: Google 87.7% (77.5% to 95.4%), GBM 80.0% (68.7% to 89.2%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (2.9 to 3.7) points, n = 5,319 of 2,781 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+2.9 to +3.7) points, n = 5,319 of 2,781 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 76.8% (64.2% to 87.5%), n = 56<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 66.1% (53.0% to 78.6%), n = 56<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +10.7 (+1.1 to +20.3) points, n = 56<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 56 pairs: 76.8% (64.2% to 87.5%) with photos, 66.1% (53.0% to 78.6%) without. The photos move Google from the wrong customer to the right one in 7 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 34 pairs remain without the 22 in which a customer's words describe another view than the picture: 73.5% (56.9% to 88.2%) with photos, 61.8% (44.1% to 79.4%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>All 65 hard pairs told by photo only: 80.0% (68.7% to 89.2%) with photos, 69.2% (57.2% to 80.0%) without. The photos move Google from the wrong customer to the right one in 8 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 56.9% (44.8% to 68.2%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.036 (-0.175 to 0.103), n = 89 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.001 to +0.003), n = 5,319 of 2,781 customers<br>The gain is too small to matter. |

## Everyday orders: 5,319, of 2,781 customers

Orders of one customer are alike, so they tell as much as 3,933 independent orders would about the true odds, and as 5,028 about what came back.

14.0% (13.1% to 15.0%) came back. Saying that of every order would give a log loss of 0.405 (0.388 to 0.423).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.825 (0.814 to 0.836) | 0.746 (0.727 to 0.765) | 0.357 (0.341 to 0.373) | 0.3 (0.2 to 0.7) | +0.3 (-0.1 to +0.6) |
| GBM | 0.835 (0.824 to 0.845) | 0.750 (0.732 to 0.769) | 0.355 (0.339 to 0.371) | 0.4 (0.2 to 0.7) | +0.1 (-0.2 to +0.5) |
| Google | 0.755 (0.740 to 0.768) | 0.723 (0.704 to 0.743) | 0.375 (0.360 to 0.391) | 3.3 (2.9 to 3.7) | +3.3 (+2.9 to +3.7) |
| GBM + Google | 0.833 (0.822 to 0.843) | 0.750 (0.732 to 0.769) | 0.355 (0.339 to 0.372) | 0.7 (0.4 to 1.0) | -0.4 (-0.8 to -0.1) |
| GBM, same formula without Google | 0.835 (0.824 to 0.845) | 0.750 (0.732 to 0.769) | 0.356 (0.339 to 0.372) | 0.9 (0.6 to 1.2) | -0.6 (-1.0 to -0.3) |
| GBM, tables only | 0.834 (0.823 to 0.844) | 0.747 (0.729 to 0.766) | 0.357 (0.341 to 0.373) | 0.3 (0.2 to 0.8) | +0.2 (-0.1 to +0.6) |
| GBM told the facts by hand | 0.837 (0.825 to 0.847) | 0.754 (0.736 to 0.773) | 0.353 (0.337 to 0.369) | 0.4 (0.3 to 0.8) | +0.1 (-0.2 to +0.4) |
| Google, tables only | 0.778 (0.764 to 0.790) | 0.727 (0.708 to 0.747) | 0.366 (0.350 to 0.384) | 1.2 (0.9 to 1.6) | +1.0 (+0.7 to +1.4) |
| Average of GBM and Google | 0.811 (0.799 to 0.822) | 0.741 (0.723 to 0.761) | 0.360 (0.345 to 0.376) | 1.7 (1.4 to 2.1) | +1.7 (+1.4 to +2.1) |
| The product's past return rate | 0.763 (0.748 to 0.776) | 0.722 (0.702 to 0.741) | 0.367 (0.351 to 0.385) | 0.2 (0.2 to 0.7) | +0.0 (-0.4 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.792 to 0.828) | 0.317 (0.300 to 0.334) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.013 to -0.006) | -0.004 (-0.008 to -0.000) | +0.002 (+0.000 to +0.003) |
| Regression minus Google | +0.071 (+0.061 to +0.080) | +0.022 (+0.013 to +0.032) | -0.019 (-0.024 to -0.013) |
| Regression minus GBM + Google | -0.008 (-0.012 to -0.004) | -0.004 (-0.009 to -0.000) | +0.001 (-0.001 to +0.003) |
| GBM minus Google | +0.081 (+0.071 to +0.090) | +0.027 (+0.018 to +0.036) | -0.020 (-0.026 to -0.015) |
| GBM minus GBM + Google | +0.002 (+0.000 to +0.003) | -0.000 (-0.002 to +0.001) | -0.000 (-0.001 to +0.001) |
| Google minus GBM + Google | -0.079 (-0.089 to -0.069) | -0.027 (-0.036 to -0.018) | +0.020 (+0.015 to +0.026) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.6% (14.6% to 16.5%) | 27.9% (26.7% to 29.0%) | 46.3% (45.0% to 47.7%) |
| GBM | 16.0% (15.2% to 17.1%) | 28.6% (27.4% to 29.7%) | 47.1% (45.8% to 48.6%) |
| Google | 14.2% (13.3% to 15.3%) | 26.2% (24.9% to 27.5%) | 43.6% (42.2% to 45.0%) |
| GBM + Google | 16.1% (15.0% to 17.0%) | 28.6% (27.3% to 29.7%) | 47.6% (46.2% to 48.9%) |
| GBM, same formula without Google | 16.0% (15.2% to 17.1%) | 28.6% (27.4% to 29.7%) | 47.1% (45.8% to 48.6%) |
| GBM, tables only | 15.9% (14.9% to 16.8%) | 28.1% (27.0% to 29.3%) | 46.8% (45.5% to 48.2%) |
| GBM told the facts by hand | 16.7% (15.7% to 17.7%) | 28.8% (27.6% to 29.9%) | 47.5% (46.1% to 48.8%) |
| Google, tables only | 15.2% (14.2% to 16.0%) | 26.3% (25.2% to 27.6%) | 44.4% (43.0% to 45.8%) |
| Average of GBM and Google | 16.0% (15.0% to 16.9%) | 27.3% (26.1% to 28.6%) | 46.2% (44.9% to 47.6%) |
| The product's past return rate | 13.1% (12.0% to 14.2%) | 23.7% (22.5% to 25.0%) | 42.7% (41.2% to 44.2%) |
| True odds (the ceiling) | 25.1% (24.4% to 25.7%) | 39.2% (38.3% to 40.1%) | 56.6% (55.7% to 57.6%) |

## Twin orders: 930, of 930 customers

26.6% (24.0% to 29.2%) came back. Saying that of every order would give a log loss of 0.579 (0.553 to 0.606).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.516 (0.472 to 0.556) | 0.622 (0.585 to 0.660) | 0.599 (0.554 to 0.648) | 8.6 (8.0 to 9.3) | -8.6 (-9.3 to -7.9) |
| GBM | 0.656 (0.618 to 0.688) | 0.665 (0.626 to 0.704) | 0.566 (0.524 to 0.610) | 7.0 (6.3 to 7.7) | -7.0 (-7.7 to -6.3) |
| Google | 0.628 (0.591 to 0.661) | 0.667 (0.628 to 0.703) | 0.618 (0.583 to 0.657) | 9.6 (8.5 to 11.0) | +9.3 (+7.7 to +10.7) |
| GBM + Google | 0.706 (0.672 to 0.735) | 0.684 (0.645 to 0.723) | 0.554 (0.514 to 0.595) | 6.5 (5.8 to 7.2) | -6.5 (-7.2 to -5.8) |
| GBM, same formula without Google | 0.656 (0.618 to 0.688) | 0.665 (0.626 to 0.704) | 0.572 (0.529 to 0.617) | 8.2 (7.5 to 8.9) | -8.2 (-8.9 to -7.5) |
| GBM, tables only | 0.520 (0.475 to 0.560) | 0.617 (0.580 to 0.656) | 0.602 (0.556 to 0.652) | 9.0 (8.4 to 9.7) | -9.0 (-9.7 to -8.4) |
| GBM told the facts by hand | 0.787 (0.763 to 0.810) | 0.714 (0.676 to 0.753) | 0.524 (0.490 to 0.558) | 1.7 (1.1 to 2.5) | -1.7 (-2.4 to -0.9) |
| Google, tables only | 0.514 (0.469 to 0.557) | 0.622 (0.582 to 0.661) | 0.597 (0.552 to 0.646) | 7.1 (6.4 to 8.0) | -6.6 (-7.4 to -5.8) |
| Average of GBM and Google | 0.682 (0.648 to 0.712) | 0.683 (0.644 to 0.720) | 0.541 (0.509 to 0.574) | 3.0 (2.4 to 4.0) | +1.1 (+0.2 to +2.1) |
| The product's past return rate | 0.471 (0.425 to 0.513) | 0.600 (0.561 to 0.636) | 0.608 (0.562 to 0.656) | 8.9 (8.2 to 9.6) | -8.9 (-9.6 to -8.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.783 (0.750 to 0.816) | 0.477 (0.445 to 0.512) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.140 (-0.162 to -0.120) | -0.043 (-0.060 to -0.026) | +0.033 (+0.023 to +0.043) |
| Regression minus Google | -0.112 (-0.162 to -0.066) | -0.045 (-0.085 to -0.004) | -0.020 (-0.068 to +0.028) |
| Regression minus GBM + Google | -0.190 (-0.216 to -0.167) | -0.062 (-0.082 to -0.042) | +0.045 (+0.033 to +0.057) |
| GBM minus Google | +0.028 (-0.010 to +0.069) | -0.002 (-0.036 to +0.034) | -0.052 (-0.096 to -0.010) |
| GBM minus GBM + Google | -0.050 (-0.058 to -0.043) | -0.019 (-0.025 to -0.013) | +0.012 (+0.009 to +0.016) |
| Google minus GBM + Google | -0.078 (-0.117 to -0.042) | -0.017 (-0.051 to +0.017) | +0.065 (+0.025 to +0.107) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.0% (8.0% to 10.4%) | 17.5% (15.9% to 19.2%) | 30.1% (28.3% to 32.1%) |
| GBM | 10.2% (9.1% to 11.3%) | 20.3% (18.9% to 21.8%) | 34.8% (32.8% to 36.6%) |
| Google | 7.8% (6.7% to 8.8%) | 16.6% (15.1% to 18.1%) | 31.0% (29.1% to 32.6%) |
| GBM + Google | 11.4% (10.2% to 12.3%) | 20.4% (19.1% to 21.9%) | 35.8% (34.3% to 37.9%) |
| GBM, same formula without Google | 10.2% (9.1% to 11.3%) | 20.3% (18.9% to 21.8%) | 34.8% (32.8% to 36.6%) |
| GBM, tables only | 9.3% (8.2% to 10.5%) | 17.3% (15.6% to 19.0%) | 30.2% (28.3% to 32.3%) |
| GBM told the facts by hand | 11.5% (10.5% to 12.5%) | 22.4% (21.0% to 23.5%) | 39.0% (37.4% to 40.8%) |
| Google, tables only | 8.5% (7.1% to 9.7%) | 17.1% (15.6% to 18.8%) | 31.6% (29.8% to 33.7%) |
| Average of GBM and Google | 11.5% (10.3% to 12.4%) | 19.6% (18.0% to 20.9%) | 33.6% (31.7% to 35.4%) |
| The product's past return rate | 8.6% (8.0% to 9.5%) | 16.2% (15.1% to 17.2%) | 29.7% (28.1% to 31.2%) |
| True odds (the ceiling) | 14.4% (13.9% to 15.0%) | 26.2% (25.3% to 27.2%) | 45.5% (44.2% to 46.8%) |

## Twins: 465 pairs, 376 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 376 | All pairs, 465 | The other customer told something that is no problem with this product, 242 | The other customer told only of something that is over, and said so, 69 | The other customer told only of somebody else's problem, 65 | The other customer told nothing on the subject, 89 |
|---|---|---|---|---|---|---|
| Regression | 52.1% (46.8% to 57.2%) | 49.2% (44.7% to 53.8%) | 52.5% (45.9% to 59.1%) | 53.6% (42.0% to 65.2%) | 49.2% (36.9% to 61.1%) | 37.1% (27.0% to 47.4%) |
| GBM | 77.9% (73.5% to 82.2%) | 72.3% (68.0% to 76.1%) | 76.4% (70.7% to 81.8%) | 81.2% (70.4% to 89.9%) | 80.0% (68.7% to 90.8%) | 48.3% (38.2% to 58.6%) |
| Google | 87.0% (83.2% to 90.2%) | 85.6% (82.1% to 88.8%) | 83.9% (78.7% to 88.0%) | 97.1% (90.0% to 100.0%) | 87.7% (77.5% to 95.4%) | 79.8% (70.3% to 87.6%) |
| GBM + Google | 85.4% (81.4% to 89.1%) | 83.0% (79.3% to 86.2%) | 84.7% (79.6% to 89.7%) | 84.1% (73.7% to 91.3%) | 89.2% (79.4% to 96.9%) | 73.0% (63.0% to 82.0%) |
| GBM, same formula without Google | 77.9% (73.5% to 82.2%) | 72.3% (68.0% to 76.1%) | 76.4% (70.7% to 81.8%) | 81.2% (70.4% to 89.9%) | 80.0% (68.7% to 90.8%) | 48.3% (38.2% to 58.6%) |
| GBM, tables only | 54.5% (49.5% to 59.6%) | 50.5% (46.0% to 55.3%) | 52.1% (45.0% to 58.7%) | 59.4% (47.6% to 70.2%) | 58.5% (46.2% to 69.6%) | 33.7% (24.7% to 44.0%) |
| GBM told the facts by hand | 94.4% (91.6% to 96.5%) | 93.5% (90.9% to 95.5%) | 98.4% (95.8% to 99.6%) | 76.8% (65.6% to 87.0%) | 98.5% (91.8% to 100.0%) | 89.9% (81.9% to 95.5%) |
| Google, tables only | 56.6% (51.6% to 61.7%) | 52.7% (48.1% to 57.2%) | 51.6% (45.4% to 57.9%) | 68.1% (56.4% to 78.3%) | 63.1% (50.8% to 75.4%) | 36.0% (26.8% to 46.3%) |
| Average of GBM and Google | 88.8% (85.2% to 92.0%) | 86.2% (82.8% to 89.2%) | 86.4% (81.5% to 90.1%) | 95.7% (88.0% to 100.0%) | 90.8% (81.3% to 96.9%) | 75.3% (65.2% to 84.3%) |
| The product's past return rate | 50.0% (45.0% to 55.0%) | 50.0% (45.5% to 54.5%) | 50.0% (43.8% to 56.2%) | 50.0% (38.5% to 61.5%) | 50.0% (38.2% to 61.8%) | 50.0% (39.8% to 60.2%) |
| True odds (the ceiling) | 97.6% (95.5% to 98.9%) | 97.9% (96.1% to 99.1%) | 98.4% (95.8% to 99.6%) | 98.6% (92.2% to 100.0%) | 93.8% (85.2% to 98.5%) | 98.9% (93.9% to 100.0%) |
| Google, no photos | 84.8% (80.9% to 88.3%) | 81.9% (78.2% to 85.4%) | 81.0% (75.6% to 85.5%) | 95.7% (88.0% to 100.0%) | 87.7% (77.5% to 95.4%) | 69.7% (59.5% to 78.6%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (45.1% to 55.2%) | 50.2% (45.7% to 54.7%) |
| More returns refused | 49.9% (44.8% to 54.9%) | 50.0% (45.5% to 54.5%) |
| More text by the customer | 51.7% (46.7% to 56.9%) | 51.5% (47.0% to 56.0%) |
| More conversations | 50.9% (45.9% to 56.0%) | 49.5% (44.9% to 54.0%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 101 | 0.73 (0.60 to 0.83) | 0.75 (0.62 to 0.85) | 0.43 (0.22 to 0.60) | 0.75 (0.62 to 0.84) |
| Runs into something told in words only | 86 | 0.74 (0.59 to 0.84) | 0.76 (0.62 to 0.85) | 0.37 (0.15 to 0.57) | 0.74 (0.59 to 0.84) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 14 | 0.53 (-0.09 to 0.91) | 0.61 (-0.01 to 0.93) | 0.63 (0.09 to 0.92) | 0.64 (0.05 to 0.95) |
| Runs into something never told | 135 | 0.71 (0.60 to 0.80) | 0.72 (0.62 to 0.80) | 0.69 (0.58 to 0.78) | 0.72 (0.62 to 0.80) |
| Runs into nothing | 5,083 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.73 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 437 | 0.85 (0.81 to 0.88) | 0.85 (0.81 to 0.88) | 0.74 (0.68 to 0.78) | 0.84 (0.80 to 0.88) |
| Last contact by email | 1,891 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.78) | 0.83 (0.81 to 0.84) |
| Last contact by chat | 1,316 | 0.81 (0.78 to 0.83) | 0.82 (0.79 to 0.84) | 0.74 (0.71 to 0.76) | 0.82 (0.79 to 0.84) |
| Last contact by phone | 2,112 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.74 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 911 | 0.78 (0.75 to 0.81) | 0.80 (0.77 to 0.82) | 0.75 (0.72 to 0.78) | 0.79 (0.76 to 0.82) |
| 2 or 3 conversations | 1,447 | 0.82 (0.80 to 0.84) | 0.82 (0.80 to 0.84) | 0.75 (0.73 to 0.78) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 1,512 | 0.82 (0.80 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.82 to 0.85) |
| 8 or more conversations | 1,449 | 0.86 (0.85 to 0.88) | 0.87 (0.85 to 0.89) | 0.77 (0.74 to 0.79) | 0.87 (0.85 to 0.88) |
| Was denied a return before | 1,065 | 0.84 (0.82 to 0.86) | 0.85 (0.82 to 0.87) | 0.74 (0.71 to 0.77) | 0.84 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 20 | 0.72 (0.34 to 0.90) | 0.76 (0.43 to 0.92) | 0.56 (0.08 to 0.85) | 0.77 (0.43 to 0.93) |
| Never denied a return | 4,254 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,116 | 0.83 (0.81 to 0.85) | 0.85 (0.82 to 0.87) | 0.77 (0.74 to 0.80) | 0.85 (0.82 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 9 | 0.62 | 0.63 | 0.85 | 0.62 |
| No approved return left unsent | 4,203 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 670 | 0.76 (0.72 to 0.79) | 0.76 (0.72 to 0.80) | 0.70 (0.65 to 0.74) | 0.76 (0.72 to 0.79) |
| Customer for a year or more | 4,649 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 319 | 0.73 (0.67 to 0.78) | 0.76 (0.71 to 0.81) | 0.62 (0.55 to 0.69) | 0.76 (0.70 to 0.81) |
| On sale for 3 months or more | 5,000 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 3,281 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.81 to 0.83) |
| At least one photo | 2,038 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.77 (0.74 to 0.79) | 0.85 (0.83 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 426 | 76.8% (72.5% to 80.8%) | 348 | 87.9% (84.1% to 91.4%) | 80.5% (76.0% to 84.3%) |
| told by photo only | 98 | 42.9% (33.5% to 53.1%) | 97 | 76.3% (66.9% to 84.5%) | 42.3% (32.9% to 52.2%) |
| told in words and by photo | 33 | 78.8% (62.1% to 90.9%) | 20 | 90.0% (69.9% to 100.0%) | 75.0% (53.1% to 90.0%) |
| never told | 130 | 3.1% (0.7% to 7.6%) | 0 | - | - |
| told less than 3 months ago | 45 | 66.7% (51.9% to 80.4%) | 22 | 100.0% (85.1% to 100.0%) | 81.8% (61.5% to 95.5%) |
| told 3 to 12 months ago | 125 | 76.0% (67.6% to 83.1%) | 105 | 88.6% (81.1% to 94.3%) | 69.5% (60.0% to 78.1%) |
| told 1 to 2 years ago | 128 | 70.3% (61.9% to 78.1%) | 110 | 84.5% (76.6% to 90.9%) | 80.0% (71.6% to 87.3%) |
| told more than 2 years ago | 259 | 69.5% (63.6% to 74.8%) | 228 | 83.3% (78.0% to 88.2%) | 68.9% (62.6% to 75.0%) |
| told by email | 225 | 68.4% (61.8% to 74.7%) | 199 | 83.4% (77.6% to 88.4%) | 67.8% (61.1% to 73.9%) |
| told by chat | 157 | 68.2% (60.3% to 75.5%) | 121 | 85.1% (77.7% to 90.9%) | 68.6% (59.5% to 76.9%) |
| told by phone | 175 | 76.6% (69.8% to 82.9%) | 145 | 89.0% (82.8% to 93.8%) | 81.4% (74.3% to 87.6%) |
| told no fact while being denied a return | 531 | 70.6% (66.6% to 74.5%) | 441 | 86.2% (82.6% to 89.3%) | 71.9% (67.3% to 76.2%) |
| told a fact while being denied a return (few) | 26 | 76.9% (58.0% to 92.3%) | 24 | 75.0% (54.2% to 91.7%) | 79.2% (59.5% to 91.7%) |
| told no fact about a return approved but never sent | 549 | 71.0% (67.1% to 74.7%) | 461 | 85.7% (82.2% to 88.9%) | 72.2% (68.0% to 76.1%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 89 | 70.8% (60.6% to 79.8%) | 78 | 85.9% (76.5% to 93.6%) | 74.4% (63.7% to 83.3%) |
| 2 or 3 conversations | 183 | 74.3% (67.5% to 80.3%) | 167 | 84.4% (78.2% to 89.2%) | 70.1% (62.7% to 76.6%) |
| 4 to 7 conversations | 172 | 70.9% (63.7% to 77.8%) | 142 | 86.6% (80.0% to 91.5%) | 80.3% (73.0% to 86.0%) |
| 8 or more conversations | 113 | 65.5% (56.1% to 74.6%) | 78 | 85.9% (76.5% to 93.6%) | 60.3% (48.7% to 70.5%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 44 | 6.8% (0.0% to 18.2%) | 29 | 62.1% (44.0% to 79.3%) | 82.8% (65.5% to 96.5%) | 83 | 1.2% (0.0% to 6.5%) |
| tall | 41 | 63.4% (46.1% to 77.5%) | 29 | 79.3% (61.6% to 93.1%) | 65.5% (47.3% to 82.8%) | 28 | 0.0% (0.0% to 12.9%) |
| petite | 39 | 61.5% (44.7% to 76.9%) | 29 | 86.2% (69.4% to 96.5%) | 65.5% (47.3% to 82.8%) | 50 | 8.0% (1.9% to 18.9%) |
| iphone_home | 32 | 75.0% (57.9% to 87.5%) | 30 | 93.3% (78.7% to 100.0%) | 96.7% (83.3% to 100.0%) | 46 | 0.0% (0.0% to 7.7%) |
| hates_synthetics (few) | 25 | 72.0% (52.1% to 88.0%) | 20 | 95.0% (76.4% to 100.0%) | 90.0% (69.9% to 100.0%) | 67 | 3.0% (0.0% to 10.3%) |
| hates_assembly (few) | 24 | 45.8% (25.0% to 66.7%) | 23 | 69.6% (49.1% to 87.0%) | 56.5% (34.8% to 78.3%) | 7 | 0.0% |
| no_apps (few) | 24 | 95.8% (79.8% to 100.0%) | 24 | 100.0% (86.2% to 100.0%) | 95.8% (79.8% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| wide_feet (few) | 24 | 100.0% (86.2% to 100.0%) | 20 | 90.0% (69.9% to 100.0%) | 70.0% (48.1% to 90.0%) | 26 | 7.7% (0.0% to 24.3%) |
| android_home (few) | 23 | 91.3% (73.2% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 36 | 0.0% (0.0% to 9.6%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 19 | 0.0% (0.0% to 16.8%) |
| wool_itch (few) | 19 | 100.0% (83.2% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 46 | 0.0% (0.0% to 7.9%) |
| low_sugar (few) | 17 | 88.2% (65.7% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 58.3% (31.9% to 83.3%) | 10 | 0.0% (0.0% to 27.8%) |
| tiny_counter (few) | 15 | 80.0% (54.8% to 100.0%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 19 | 0.0% (0.0% to 16.8%) |
| vegan (few) | 15 | 100.0% (79.6% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 100.0% (72.2% to 100.0%) | 25 | 12.0% (0.0% to 30.0%) |
| sleeps_hot (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 76.9% (49.7% to 100.0%) | 10 | 10.0% (0.0% to 40.4%) |
| between_sizes (few) | 13 | 61.5% (30.8% to 84.6%) | 11 | 81.8% (52.3% to 100.0%) | 63.6% (35.4% to 90.9%) | 47 | 12.8% (4.2% to 25.2%) |
| partner_vetoes (few) | 13 | 53.8% (23.1% to 84.6%) | 7 | 100.0% | 71.4% | 38 | 0.0% (0.0% to 10.2%) |
| helps_parent (few) | 12 | 8.3% (0.0% to 35.4%) | 10 | 50.0% (20.0% to 80.0%) | 50.0% (20.0% to 80.0%) | 28 | 0.0% (0.0% to 13.3%) |
| nickel_allergy (few) | 12 | 91.7% (64.6% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 50.0% (20.0% to 80.0%) | 9 | 0.0% |
| no_outdoor_space (few) | 12 | 100.0% (75.8% to 100.0%) | 8 | 87.5% | 75.0% | 11 | 0.0% (0.0% to 25.9%) |
| small_hands (few) | 12 | 75.0% (46.8% to 100.0%) | 12 | 83.3% (55.2% to 100.0%) | 50.0% (16.7% to 75.0%) | 5 | 0.0% |
| induction_hob (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 60.0% (30.0% to 90.0%) | 14 | 0.0% (0.0% to 22.8%) |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 9 | 0.0% |
| fragrance_sensitive (few) | 9 | 100.0% | 7 | 100.0% | 57.1% | 14 | 0.0% (0.0% to 22.8%) |
| no_plastic_food (few) | 9 | 100.0% | 9 | 88.9% | 77.8% | 8 | 0.0% |
| one_event (few) | 9 | 11.1% | 9 | 88.9% | 44.4% | 19 | 0.0% (0.0% to 19.4%) |
| back_injury (few) | 8 | 87.5% | 7 | 71.4% | 57.1% | 10 | 10.0% (0.0% to 40.4%) |
| heavy_chewer (few) | 7 | 71.4% | 7 | 100.0% | 57.1% | 10 | 10.0% (0.0% to 40.4%) |
| picky_cat (few) | 7 | 42.9% | 7 | 71.4% | 71.4% | 10 | 20.0% |
| gluten_free (few) | 6 | 100.0% | 5 | 100.0% | 80.0% | 10 | 0.0% (0.0% to 27.8%) |
| old_wiring (few) | 6 | 33.3% | 6 | 66.7% | 66.7% | 6 | 0.0% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 11 | 0.0% (0.0% to 25.9%) |
| mouthing_toddler (few) | 5 | 20.0% | 5 | 80.0% | 80.0% | 10 | 0.0% (0.0% to 27.8%) |
| narrow_feet (few) | 5 | 80.0% | 5 | 80.0% | 20.0% | 18 | 0.0% (0.0% to 18.4%) |
| weak_wifi (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 4 | 0.0% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 13 | 7.7% (0.0% to 33.3%) |
| noise_sensitive (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 12 | 0.0% (0.0% to 24.2%) |
| big_head (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 5 | 20.0% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 5 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 5 | 20.0% |
| wrist_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 5,059 | 92 | 0.954 (0.934 to 0.972) | 62.0% (51.1% to 71.7%) | 1.1% (0.8% to 1.4%) |
| twins | 930 | 465 | 0.924 (0.905 to 0.941) | 72.7% (68.5% to 76.6%) | 2.8% (1.3% to 4.7%) |

### What the photos add

Everyday orders with a photo in view, 2,038: ranking score 0.766 (0.743 to 0.787) with photos, 0.771 (0.749 to 0.792) without, difference -0.006 (-0.012 to +0.001).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 348 | 87.9% (84.1% to 91.1%) | 87.9% (84.1% to 91.4%) | +0.0 (-1.4 to +1.4) |
| told by photo only | 97 | 76.3% (66.9% to 84.5%) | 58.8% (48.4% to 68.0%) | +17.5 (+8.8 to +25.9) |
| told in words and by photo (few) | 20 | 90.0% (69.9% to 100.0%) | 90.0% (69.9% to 100.0%) | +0.0 (-18.1 to +18.1) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 134 | 89 | -0.04 (-0.19 to +0.10) | +0.03 (-0.08 to +0.14) | -0.02 (-0.13 to +0.10) |
| twins, over or somebody else's, against all others | 134 | 331 | -0.15 (-0.27 to -0.04) | -0.05 (-0.13 to +0.05) | -0.09 (-0.18 to +0.00) |
| twins, over | 69 | 89 | -0.11 (-0.26 to +0.04) | +0.04 (-0.09 to +0.15) | -0.04 (-0.17 to +0.07) |
| twins, somebody else's | 65 | 89 | +0.05 (-0.12 to +0.24) | +0.03 (-0.11 to +0.19) | +0.01 (-0.12 to +0.17) |
| twins, no problem with this product | 242 | 89 | +0.16 (+0.03 to +0.29) | +0.11 (-0.01 to +0.22) | +0.10 (-0.02 to +0.20) |
| everyday, any | 407 | 4430 | +0.09 (+0.02 to +0.17) | +0.03 (-0.03 to +0.09) | +0.03 (-0.03 to +0.09) |
| everyday, over | 14 | 4430 | -0.08 (-0.39 to +0.27) | +0.10 (-0.10 to +0.34) | +0.03 (-0.16 to +0.26) |
| everyday, no problem with this product | 395 | 4430 | +0.10 (+0.03 to +0.18) | +0.03 (-0.03 to +0.09) | +0.03 (-0.03 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 6,253 | 0 | 0 | 43,342,207 | 5,251 | 41,484 | 0.63 |
| test | tables | 6,252 | 0 | 0 | 25,998,377 | 3,275 | 24,889 | 0.48 |
| test | no_photos | 2,407 | 0 | 0 | 21,767,113 | 7,741 | 39,844 | 0.58 |
| past | messy | 3,175 | 0 | 0 | 13,414,932 | 3,187 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KNMDEAVBZR3 | Men's Polyester Suit Jacket and Pants Set | 34% | 37% | 50% | 35% | 77% | yes |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 21% | 26% | no |
| Twins: told something that is no problem with this product | KBT6XSVGKGM | Indoor Herb Garden Kit with Grow Light | 27% | 25% | 22% | 23% | 23% | no |
| Twins: told only old news or somebody else's problem | KH44CZAYRKH | Wet Cat Food Variety Pack, 24 x 3 oz | 4% | 4% | 15% | 5% | 2% | no |
| Twins: told nothing on the subject | KAE85DXY9R6 | Learning Thermostat, Color Display | 17% | 17% | 16% | 17% | 10% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 12% | 53% | yes |
| Everyday: runs into something a photo showed | KBMQFGM5AJE | Gold-Tone Hoop Earrings, 3 Pairs | 6% | 6% | 37% | 7% | 16% | no |
| Everyday: runs into something never told | KKQC7228WK5 | Action Camera, 4K60, Waterproof | 19% | 21% | 27% | 20% | 64% | no |
| Everyday: a false lead | KKDVN34RCC4 | Wool Watch Cap | 9% | 10% | 13% | 10% | 6% | no |
| Everyday: runs into nothing and came back | KR2EB58AVHX | Over-Ear Noise Cancelling Headphones | 15% | 15% | 20% | 14% | 20% | yes |
| Everyday: runs into nothing and was kept | K3E76G8KKWX | Women's Half-Zip Fleece Pullover | 26% | 23% | 11% | 22% | 12% | no |
| All test orders: the customer told a fact while being denied a return | KHEPFQW248M | Packable Rain Jacket, Taped Seams | 35% | 33% | 23% | 31% | 4% | no |
