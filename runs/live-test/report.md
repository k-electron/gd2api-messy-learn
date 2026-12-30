# Report: live-test

> **PROVISIONAL: 6,971 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 3,559 of 9,410 past orders.**

Made 2026-12-30 17:02 UTC from 6,971 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.080 (-0.090 to -0.071), n = 5,930 of 2,976 customers<br>What M1 can show is limited: 112 of these orders (1.9% (1.5% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.080 (-0.089 to -0.070), n = 5,930 of 2,976 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.001), n = 5,930 of 2,976 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.005 to +0.003). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.031 to -0.018), n = 5,930 of 2,976 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.0% (83.4% to 90.1%), n = 415<br>Google minus GBM, hard twins: right twins +8.9 (+4.4 to +13.5) points, n = 415<br>Hard pairs whose other customer told of something harmless here, 270: Google 84.4% (79.6% to 88.5%), GBM 76.7% (71.3% to 81.8%).<br>Hard pairs whose other customer told of something over, and said so, 72: Google 95.8% (88.4% to 100.0%), GBM 80.6% (70.0% to 88.9%).<br>Of these, an agent answered that it does not stand in the way, 40: Google 95.0% (83.5% to 100.0%), GBM 75.0% (59.8% to 87.5%).<br>Of these, an agent did not answer that it does not stand in the way, 32: Google 96.9% (84.3% to 100.0%), GBM 87.5% (71.9% to 96.9%).<br>Hard pairs whose other customer told of somebody else's problem, 73: Google 87.7% (78.2% to 94.5%), GBM 80.8% (70.3% to 89.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.0 to 3.8) points, n = 5,930 of 2,976 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.0 to +3.8) points, n = 5,930 of 2,976 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.3% (67.2% to 88.4%), n = 69<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 66.7% (54.9% to 78.3%), n = 69<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +11.6 (+2.9 to +20.3) points, n = 69<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 69 pairs: 78.3% (67.2% to 88.4%) with photos, 66.7% (54.9% to 78.3%) without. The photos move Google from the wrong customer to the right one in 9 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 41 pairs remain without the 28 in which a customer's words describe another view than the picture: 73.2% (58.1% to 85.4%) with photos, 61.0% (45.7% to 75.6%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1.<br>All 78 hard pairs told by photo only: 80.8% (70.7% to 88.5%) with photos, 69.2% (57.7% to 78.4%) without. The photos move Google from the wrong customer to the right one in 10 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.8% (44.7% to 66.3%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.011 (-0.141 to 0.128), n = 105 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.001 to +0.003), n = 5,930 of 2,976 customers<br>The gain is too small to matter. |

## Everyday orders: 5,930, of 2,976 customers

Orders of one customer are alike, so they tell as much as 4,247 independent orders would about the true odds, and as 5,511 about what came back.

14.1% (13.1% to 15.0%) came back. Saying that of every order would give a log loss of 0.406 (0.389 to 0.423).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.826 (0.815 to 0.836) | 0.746 (0.729 to 0.763) | 0.358 (0.342 to 0.374) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM | 0.836 (0.826 to 0.846) | 0.749 (0.732 to 0.767) | 0.356 (0.340 to 0.372) | 0.4 (0.2 to 0.7) | +0.2 (-0.1 to +0.5) |
| Google | 0.756 (0.743 to 0.769) | 0.724 (0.706 to 0.742) | 0.375 (0.361 to 0.391) | 3.4 (3.0 to 3.8) | +3.4 (+3.0 to +3.8) |
| GBM + Google | 0.835 (0.825 to 0.845) | 0.749 (0.732 to 0.767) | 0.356 (0.340 to 0.372) | 0.7 (0.5 to 1.0) | -0.3 (-0.6 to -0.0) |
| GBM, same formula without Google | 0.836 (0.826 to 0.846) | 0.749 (0.732 to 0.767) | 0.357 (0.340 to 0.373) | 0.8 (0.5 to 1.1) | -0.5 (-0.8 to -0.2) |
| GBM, tables only | 0.836 (0.825 to 0.845) | 0.747 (0.730 to 0.765) | 0.357 (0.341 to 0.373) | 0.4 (0.3 to 0.8) | +0.4 (+0.0 to +0.7) |
| GBM told the facts by hand | 0.838 (0.828 to 0.848) | 0.753 (0.736 to 0.770) | 0.354 (0.338 to 0.369) | 0.4 (0.3 to 0.8) | +0.2 (-0.1 to +0.5) |
| Google, tables only | 0.780 (0.768 to 0.793) | 0.728 (0.710 to 0.746) | 0.367 (0.351 to 0.383) | 1.3 (1.0 to 1.6) | +1.1 (+0.8 to +1.5) |
| Average of GBM and Google | 0.812 (0.801 to 0.823) | 0.741 (0.724 to 0.759) | 0.361 (0.346 to 0.376) | 1.8 (1.5 to 2.1) | +1.8 (+1.5 to +2.1) |
| The product's past return rate | 0.765 (0.752 to 0.779) | 0.723 (0.704 to 0.741) | 0.368 (0.351 to 0.384) | 0.3 (0.2 to 0.6) | +0.1 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.811 (0.794 to 0.828) | 0.317 (0.301 to 0.333) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.014 to -0.007) | -0.004 (-0.007 to -0.000) | +0.002 (+0.000 to +0.003) |
| Regression minus Google | +0.070 (+0.061 to +0.079) | +0.022 (+0.013 to +0.031) | -0.018 (-0.023 to -0.012) |
| Regression minus GBM + Google | -0.009 (-0.013 to -0.006) | -0.004 (-0.008 to +0.000) | +0.001 (-0.001 to +0.003) |
| GBM minus Google | +0.080 (+0.071 to +0.090) | +0.026 (+0.017 to +0.035) | -0.019 (-0.025 to -0.014) |
| GBM minus GBM + Google | +0.001 (-0.001 to +0.002) | +0.000 (-0.002 to +0.002) | -0.000 (-0.001 to +0.001) |
| Google minus GBM + Google | -0.079 (-0.088 to -0.071) | -0.026 (-0.034 to -0.018) | +0.019 (+0.014 to +0.024) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.5% (14.6% to 16.4%) | 27.8% (26.7% to 28.9%) | 46.2% (45.0% to 47.5%) |
| GBM | 16.0% (15.2% to 17.0%) | 28.5% (27.3% to 29.6%) | 47.0% (45.8% to 48.4%) |
| Google | 14.2% (13.3% to 15.1%) | 26.2% (24.9% to 27.3%) | 43.4% (42.1% to 44.7%) |
| GBM + Google | 16.1% (15.2% to 17.1%) | 28.6% (27.3% to 29.7%) | 47.1% (45.8% to 48.3%) |
| GBM, same formula without Google | 16.0% (15.2% to 17.0%) | 28.5% (27.3% to 29.6%) | 47.0% (45.8% to 48.4%) |
| GBM, tables only | 16.0% (15.0% to 16.9%) | 27.9% (27.0% to 29.1%) | 46.6% (45.4% to 47.9%) |
| GBM told the facts by hand | 16.7% (15.8% to 17.7%) | 28.7% (27.6% to 29.9%) | 47.4% (46.1% to 48.6%) |
| Google, tables only | 15.1% (14.2% to 16.0%) | 26.4% (25.2% to 27.6%) | 44.3% (43.1% to 45.7%) |
| Average of GBM and Google | 16.0% (15.0% to 16.9%) | 27.3% (26.2% to 28.5%) | 46.0% (44.8% to 47.3%) |
| The product's past return rate | 13.0% (12.1% to 14.0%) | 24.1% (22.9% to 25.2%) | 42.7% (41.4% to 44.2%) |
| True odds (the ceiling) | 24.9% (24.3% to 25.5%) | 39.0% (38.1% to 39.9%) | 56.5% (55.6% to 57.3%) |

## Twin orders: 1,041, of 1,041 customers

25.8% (23.3% to 28.3%) came back. Saying that of every order would give a log loss of 0.571 (0.544 to 0.598).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.535 (0.495 to 0.570) | 0.623 (0.587 to 0.658) | 0.590 (0.545 to 0.635) | 8.5 (7.9 to 9.2) | -8.5 (-9.1 to -7.8) |
| GBM | 0.671 (0.638 to 0.699) | 0.666 (0.630 to 0.704) | 0.557 (0.517 to 0.599) | 6.8 (6.2 to 7.5) | -6.8 (-7.5 to -6.2) |
| Google | 0.641 (0.609 to 0.672) | 0.673 (0.638 to 0.708) | 0.603 (0.570 to 0.640) | 9.1 (8.2 to 10.6) | +8.9 (+7.7 to +10.4) |
| GBM + Google | 0.737 (0.708 to 0.761) | 0.692 (0.655 to 0.728) | 0.538 (0.501 to 0.577) | 5.7 (5.1 to 6.3) | -5.7 (-6.3 to -5.1) |
| GBM, same formula without Google | 0.671 (0.638 to 0.699) | 0.666 (0.630 to 0.704) | 0.563 (0.521 to 0.606) | 8.0 (7.4 to 8.6) | -8.0 (-8.6 to -7.4) |
| GBM, tables only | 0.540 (0.501 to 0.576) | 0.619 (0.582 to 0.655) | 0.593 (0.548 to 0.639) | 8.8 (8.3 to 9.5) | -8.8 (-9.5 to -8.2) |
| GBM told the facts by hand | 0.798 (0.775 to 0.817) | 0.715 (0.679 to 0.750) | 0.516 (0.484 to 0.548) | 1.7 (1.1 to 2.4) | -1.7 (-2.3 to -1.0) |
| Google, tables only | 0.534 (0.492 to 0.572) | 0.621 (0.584 to 0.658) | 0.589 (0.545 to 0.634) | 7.0 (6.3 to 7.9) | -6.5 (-7.2 to -5.8) |
| Average of GBM and Google | 0.696 (0.666 to 0.724) | 0.689 (0.654 to 0.723) | 0.531 (0.500 to 0.562) | 2.9 (2.3 to 3.8) | +1.1 (+0.2 to +2.0) |
| The product's past return rate | 0.491 (0.449 to 0.529) | 0.602 (0.568 to 0.637) | 0.598 (0.552 to 0.642) | 8.8 (8.1 to 9.5) | -8.8 (-9.5 to -8.1) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.783 (0.752 to 0.814) | 0.470 (0.439 to 0.504) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.135 (-0.155 to -0.118) | -0.043 (-0.060 to -0.028) | +0.033 (+0.024 to +0.042) |
| Regression minus Google | -0.106 (-0.148 to -0.067) | -0.051 (-0.090 to -0.013) | -0.013 (-0.059 to +0.034) |
| Regression minus GBM + Google | -0.201 (-0.226 to -0.180) | -0.069 (-0.091 to -0.049) | +0.052 (+0.039 to +0.065) |
| GBM minus Google | +0.029 (-0.004 to +0.063) | -0.007 (-0.042 to +0.027) | -0.046 (-0.086 to -0.004) |
| GBM minus GBM + Google | -0.066 (-0.076 to -0.057) | -0.026 (-0.034 to -0.017) | +0.019 (+0.014 to +0.024) |
| Google minus GBM + Google | -0.096 (-0.125 to -0.067) | -0.018 (-0.046 to +0.010) | +0.065 (+0.028 to +0.100) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.0% (8.1% to 10.3%) | 17.7% (16.1% to 19.2%) | 30.2% (28.4% to 32.0%) |
| GBM | 10.2% (9.1% to 11.3%) | 20.5% (19.1% to 22.0%) | 35.5% (33.5% to 37.1%) |
| Google | 8.0% (7.0% to 8.9%) | 17.1% (15.7% to 18.5%) | 31.4% (29.5% to 33.1%) |
| GBM + Google | 11.4% (10.5% to 12.4%) | 20.8% (19.6% to 22.2%) | 37.1% (35.4% to 38.8%) |
| GBM, same formula without Google | 10.2% (9.1% to 11.3%) | 20.5% (19.1% to 22.0%) | 35.5% (33.5% to 37.1%) |
| GBM, tables only | 9.2% (8.2% to 10.4%) | 17.4% (15.7% to 19.0%) | 30.9% (28.9% to 32.7%) |
| GBM told the facts by hand | 11.7% (10.8% to 12.7%) | 22.6% (21.4% to 23.8%) | 39.4% (37.8% to 41.0%) |
| Google, tables only | 8.4% (7.1% to 9.6%) | 17.1% (15.7% to 18.8%) | 31.7% (30.0% to 33.7%) |
| Average of GBM and Google | 11.2% (10.2% to 12.2%) | 19.3% (18.0% to 20.9%) | 34.1% (32.1% to 35.7%) |
| The product's past return rate | 8.8% (8.1% to 9.5%) | 16.3% (15.3% to 17.3%) | 29.9% (28.5% to 31.4%) |
| True odds (the ceiling) | 14.6% (14.0% to 15.1%) | 26.6% (25.7% to 27.5%) | 46.0% (44.9% to 47.2%) |

## Twins: 520 pairs, 415 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 415 | All pairs, 520 | The other customer told something that is no problem with this product, 270 | The other customer told only of something that is over, and said so, 72 | The other customer told only of somebody else's problem, 73 | The other customer told nothing on the subject, 105 |
|---|---|---|---|---|---|---|
| Regression | 52.8% (47.9% to 57.6%) | 49.8% (45.4% to 54.2%) | 52.6% (46.6% to 58.5%) | 54.2% (42.7% to 66.7%) | 52.0% (40.8% to 63.1%) | 38.1% (28.6% to 47.6%) |
| GBM | 78.1% (73.8% to 81.9%) | 73.3% (69.3% to 77.1%) | 76.7% (71.1% to 81.5%) | 80.6% (70.0% to 88.9%) | 80.8% (70.3% to 89.0%) | 54.3% (44.7% to 63.8%) |
| Google | 87.0% (83.4% to 90.1%) | 85.8% (82.5% to 88.6%) | 84.4% (79.6% to 88.5%) | 95.8% (88.4% to 100.0%) | 87.7% (78.2% to 94.5%) | 81.0% (72.4% to 87.6%) |
| GBM + Google | 87.2% (83.7% to 90.4%) | 84.8% (81.5% to 87.9%) | 85.6% (80.9% to 89.6%) | 88.9% (79.6% to 94.5%) | 91.8% (83.2% to 97.3%) | 75.2% (66.2% to 82.9%) |
| GBM, same formula without Google | 78.1% (73.8% to 81.9%) | 73.3% (69.3% to 77.1%) | 76.7% (71.1% to 81.5%) | 80.6% (70.0% to 88.9%) | 80.8% (70.3% to 89.0%) | 54.3% (44.7% to 63.8%) |
| GBM, tables only | 54.5% (49.4% to 59.3%) | 50.6% (46.2% to 54.9%) | 51.8% (45.9% to 57.7%) | 59.7% (48.2% to 70.8%) | 58.9% (47.4% to 69.9%) | 35.2% (26.7% to 44.8%) |
| GBM told the facts by hand | 93.7% (91.0% to 95.9%) | 93.1% (90.6% to 95.2%) | 97.0% (94.3% to 98.9%) | 76.4% (65.4% to 86.1%) | 98.6% (92.6% to 100.0%) | 90.5% (83.4% to 95.3%) |
| Google, tables only | 56.6% (51.8% to 61.5%) | 52.7% (48.4% to 57.0%) | 51.8% (45.9% to 57.7%) | 68.1% (56.6% to 77.8%) | 63.0% (51.5% to 74.0%) | 37.1% (27.6% to 46.7%) |
| Average of GBM and Google | 88.4% (85.0% to 91.3%) | 86.4% (83.1% to 89.2%) | 86.3% (81.7% to 90.4%) | 94.4% (86.6% to 98.6%) | 90.4% (81.5% to 97.3%) | 78.1% (69.3% to 85.7%) |
| The product's past return rate | 50.0% (45.2% to 54.8%) | 50.0% (45.7% to 54.3%) | 50.0% (44.1% to 55.9%) | 50.0% (38.8% to 61.3%) | 50.0% (38.8% to 61.2%) | 50.0% (40.6% to 59.4%) |
| True odds (the ceiling) | 97.6% (95.6% to 99.0%) | 97.9% (96.2% to 99.0%) | 98.2% (95.7% to 99.6%) | 98.6% (92.5% to 100.0%) | 94.5% (86.7% to 98.6%) | 99.1% (94.8% to 100.0%) |
| Google, no photos | 84.6% (80.8% to 87.9%) | 81.9% (78.4% to 85.2%) | 81.1% (76.0% to 85.6%) | 94.4% (86.6% to 98.6%) | 87.7% (78.2% to 94.5%) | 71.4% (62.2% to 80.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (45.3% to 54.9%) | 50.2% (45.9% to 54.5%) |
| More returns refused | 49.9% (45.1% to 54.7%) | 50.0% (45.7% to 54.3%) |
| More text by the customer | 51.7% (46.9% to 56.5%) | 51.2% (47.0% to 55.5%) |
| More conversations | 50.1% (45.3% to 54.9%) | 48.9% (44.6% to 53.1%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 112 | 0.70 (0.57 to 0.80) | 0.72 (0.59 to 0.82) | 0.42 (0.22 to 0.58) | 0.73 (0.61 to 0.82) |
| Runs into something told in words only | 95 | 0.70 (0.54 to 0.81) | 0.71 (0.55 to 0.83) | 0.35 (0.14 to 0.54) | 0.71 (0.55 to 0.83) |
| Runs into something told by photo only (few) | 2 | -1.00 | -1.00 | -1.00 | -1.00 |
| Runs into something told in words and by photo (few) | 15 | 0.59 (0.04 to 0.89) | 0.65 (0.16 to 0.91) | 0.61 (0.11 to 0.92) | 0.76 (0.34 to 0.96) |
| Runs into something never told | 149 | 0.72 (0.62 to 0.80) | 0.73 (0.64 to 0.81) | 0.70 (0.59 to 0.77) | 0.74 (0.64 to 0.81) |
| Runs into nothing | 5,669 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 496 | 0.84 (0.80 to 0.87) | 0.84 (0.80 to 0.88) | 0.73 (0.67 to 0.77) | 0.84 (0.80 to 0.87) |
| Last contact by email | 2,105 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| Last contact by chat | 1,467 | 0.81 (0.79 to 0.83) | 0.82 (0.80 to 0.84) | 0.74 (0.71 to 0.77) | 0.82 (0.80 to 0.84) |
| Last contact by phone | 2,358 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.74 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,017 | 0.78 (0.75 to 0.81) | 0.80 (0.77 to 0.82) | 0.74 (0.71 to 0.78) | 0.80 (0.76 to 0.82) |
| 2 or 3 conversations | 1,616 | 0.82 (0.80 to 0.84) | 0.82 (0.80 to 0.85) | 0.76 (0.73 to 0.78) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 1,676 | 0.82 (0.80 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.82 to 0.85) |
| 8 or more conversations | 1,621 | 0.87 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.78 (0.75 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,177 | 0.85 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.75 (0.71 to 0.77) | 0.85 (0.83 to 0.87) |
| Told the shop a fact while being denied a return (few) | 25 | 0.67 (0.27 to 0.86) | 0.72 (0.33 to 0.90) | 0.54 (-0.00 to 0.82) | 0.72 (0.33 to 0.90) |
| Never denied a return | 4,753 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.75 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,235 | 0.83 (0.81 to 0.85) | 0.85 (0.82 to 0.87) | 0.77 (0.74 to 0.80) | 0.85 (0.82 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 9 | 0.62 | 0.63 | 0.85 | 0.63 |
| No approved return left unsent | 4,695 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 754 | 0.75 (0.71 to 0.79) | 0.76 (0.72 to 0.79) | 0.70 (0.65 to 0.73) | 0.76 (0.72 to 0.79) |
| Customer for a year or more | 5,176 | 0.83 (0.82 to 0.84) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 351 | 0.72 (0.66 to 0.77) | 0.75 (0.69 to 0.80) | 0.62 (0.54 to 0.68) | 0.75 (0.69 to 0.80) |
| On sale for 3 months or more | 5,579 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 3,655 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 2,275 | 0.85 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 470 | 76.8% (72.7% to 80.5%) | 385 | 88.3% (84.7% to 91.4%) | 81.6% (77.4% to 85.7%) |
| told by photo only | 115 | 40.0% (31.3% to 49.6%) | 113 | 76.1% (67.5% to 84.1%) | 44.2% (35.4% to 54.0%) |
| told in words and by photo | 36 | 80.6% (64.9% to 92.1%) | 22 | 90.9% (72.2% to 100.0%) | 77.3% (56.6% to 90.9%) |
| never told | 144 | 2.8% (0.7% to 6.9%) | 0 | - | - |
| told less than 3 months ago | 48 | 68.8% (54.4% to 81.6%) | 24 | 100.0% (86.2% to 100.0%) | 83.3% (64.1% to 95.8%) |
| told 3 to 12 months ago | 141 | 74.5% (66.5% to 81.6%) | 119 | 88.2% (81.2% to 93.3%) | 69.8% (61.0% to 77.3%) |
| told 1 to 2 years ago | 140 | 69.3% (61.2% to 77.1%) | 120 | 85.0% (77.5% to 91.7%) | 80.0% (72.0% to 87.5%) |
| told more than 2 years ago | 292 | 68.8% (63.3% to 74.3%) | 257 | 83.7% (78.6% to 88.3%) | 70.8% (65.0% to 76.0%) |
| told by email | 250 | 68.0% (62.0% to 73.6%) | 220 | 84.1% (78.7% to 88.6%) | 69.1% (62.7% to 74.8%) |
| told by chat | 172 | 65.7% (58.0% to 73.3%) | 136 | 84.6% (77.5% to 90.4%) | 69.1% (60.9% to 76.5%) |
| told by phone | 199 | 76.9% (70.5% to 82.5%) | 164 | 89.0% (83.3% to 93.9%) | 82.3% (75.8% to 88.4%) |
| told no fact while being denied a return | 593 | 70.0% (66.1% to 73.6%) | 495 | 86.3% (83.0% to 89.3%) | 72.9% (68.8% to 76.8%) |
| told a fact while being denied a return (few) | 28 | 75.0% (56.6% to 89.3%) | 25 | 76.0% (56.0% to 92.0%) | 80.0% (60.9% to 92.0%) |
| told no fact about a return approved but never sent | 613 | 70.3% (66.5% to 73.8%) | 516 | 85.9% (82.6% to 88.8%) | 73.3% (69.3% to 77.1%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 103 | 70.9% (61.5% to 78.8%) | 91 | 87.9% (79.6% to 94.5%) | 76.9% (67.3% to 85.7%) |
| 2 or 3 conversations | 203 | 74.9% (68.5% to 80.8%) | 187 | 85.0% (79.1% to 89.8%) | 72.2% (65.2% to 78.6%) |
| 4 to 7 conversations | 186 | 68.8% (61.8% to 75.4%) | 153 | 86.3% (79.9% to 91.5%) | 79.1% (72.0% to 85.0%) |
| 8 or more conversations | 129 | 64.3% (55.5% to 72.3%) | 89 | 84.3% (75.3% to 91.0%) | 61.8% (51.4% to 71.9%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 51 | 9.8% (2.0% to 21.0%) | 31 | 64.5% (46.9% to 80.7%) | 83.9% (67.4% to 96.8%) | 99 | 1.0% (0.0% to 5.5%) |
| petite | 47 | 61.7% (45.6% to 74.5%) | 36 | 86.1% (71.3% to 97.2%) | 66.7% (50.0% to 80.6%) | 58 | 10.3% (3.4% to 20.9%) |
| tall | 46 | 60.9% (45.6% to 75.6%) | 33 | 81.8% (65.6% to 93.9%) | 69.7% (52.7% to 84.9%) | 35 | 0.0% (0.0% to 10.4%) |
| iphone_home | 35 | 74.3% (57.9% to 88.6%) | 33 | 93.9% (80.4% to 100.0%) | 97.0% (84.7% to 100.0%) | 47 | 0.0% (0.0% to 7.6%) |
| hates_assembly (few) | 29 | 48.3% (31.0% to 65.6%) | 28 | 67.9% (49.3% to 85.7%) | 60.7% (42.4% to 78.6%) | 9 | 0.0% |
| no_apps (few) | 26 | 92.3% (75.9% to 100.0%) | 26 | 100.0% (87.1% to 100.0%) | 96.2% (81.1% to 100.0%) | 14 | 7.1% (0.0% to 31.5%) |
| hates_synthetics (few) | 25 | 72.0% (52.1% to 88.0%) | 20 | 95.0% (76.4% to 100.0%) | 90.0% (69.9% to 100.0%) | 70 | 2.9% (0.0% to 9.9%) |
| android_home (few) | 24 | 91.7% (74.2% to 100.0%) | 22 | 95.5% (78.2% to 100.0%) | 100.0% (85.1% to 100.0%) | 39 | 0.0% (0.0% to 9.0%) |
| wide_feet (few) | 24 | 100.0% (86.2% to 100.0%) | 20 | 90.0% (69.9% to 100.0%) | 70.0% (48.1% to 90.0%) | 29 | 6.9% (0.0% to 22.1%) |
| wool_itch (few) | 20 | 95.0% (76.4% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 55 | 0.0% (0.0% to 6.9%) |
| low_sugar (few) | 19 | 89.5% (68.6% to 100.0%) | 14 | 100.0% (78.5% to 100.0%) | 64.3% (35.7% to 85.7%) | 13 | 0.0% (0.0% to 24.2%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 19 | 0.0% (0.0% to 16.8%) |
| sleeps_hot (few) | 18 | 94.4% (74.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 76.5% (52.7% to 94.1%) | 12 | 8.3% (0.0% to 35.4%) |
| tiny_counter (few) | 18 | 72.2% (49.1% to 88.9%) | 18 | 77.8% (54.8% to 94.4%) | 61.1% (38.6% to 83.3%) | 22 | 0.0% (0.0% to 14.9%) |
| helps_parent (few) | 16 | 12.5% (0.0% to 36.0%) | 14 | 57.1% (28.6% to 85.7%) | 42.9% (14.3% to 71.4%) | 29 | 0.0% (0.0% to 12.9%) |
| vegan (few) | 16 | 100.0% (80.6% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 100.0% (74.1% to 100.0%) | 29 | 10.3% (0.0% to 26.4%) |
| between_sizes (few) | 14 | 64.3% (35.7% to 85.7%) | 12 | 83.3% (55.2% to 100.0%) | 66.7% (39.1% to 91.7%) | 50 | 14.0% (5.5% to 26.2%) |
| nickel_allergy (few) | 13 | 92.3% (66.7% to 100.0%) | 11 | 90.9% (62.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 10 | 0.0% (0.0% to 27.8%) |
| no_outdoor_space (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 88.9% | 77.8% | 11 | 0.0% (0.0% to 25.9%) |
| partner_vetoes (few) | 13 | 53.8% (23.1% to 84.6%) | 7 | 100.0% | 71.4% | 42 | 0.0% (0.0% to 9.2%) |
| small_hands (few) | 13 | 76.9% (49.7% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 53.8% (23.1% to 76.9%) | 7 | 0.0% |
| induction_hob (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 63.6% (35.4% to 90.9%) | 18 | 0.0% (0.0% to 18.4%) |
| fragrance_sensitive (few) | 11 | 100.0% (74.1% to 100.0%) | 9 | 100.0% | 66.7% | 15 | 0.0% (0.0% to 21.5%) |
| back_injury (few) | 10 | 90.0% (59.6% to 100.0%) | 9 | 77.8% | 66.7% | 12 | 8.3% (0.0% to 35.4%) |
| no_plastic_food (few) | 10 | 100.0% (72.2% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 8 | 0.0% |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 10 | 0.0% (0.0% to 27.8%) |
| gluten_free (few) | 9 | 100.0% | 8 | 100.0% | 87.5% | 10 | 0.0% (0.0% to 27.8%) |
| one_event (few) | 9 | 11.1% | 9 | 88.9% | 44.4% | 19 | 0.0% (0.0% to 19.4%) |
| picky_cat (few) | 9 | 55.6% | 8 | 75.0% | 75.0% | 11 | 18.2% (0.0% to 48.3%) |
| heavy_chewer (few) | 7 | 71.4% | 7 | 100.0% | 57.1% | 11 | 9.1% (0.0% to 37.7%) |
| weak_wifi (few) | 7 | 85.7% | 7 | 71.4% | 71.4% | 4 | 0.0% |
| low_vision (few) | 6 | 66.7% | 5 | 60.0% | 60.0% | 12 | 0.0% (0.0% to 25.9%) |
| old_wiring (few) | 6 | 33.3% | 6 | 66.7% | 66.7% | 7 | 0.0% |
| mouthing_toddler (few) | 5 | 20.0% | 5 | 80.0% | 80.0% | 12 | 0.0% (0.0% to 25.9%) |
| narrow_feet (few) | 5 | 80.0% | 5 | 80.0% | 20.0% | 18 | 0.0% (0.0% to 18.4%) |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 13 | 7.7% (0.0% to 33.3%) |
| narrow_stairs (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 5 | 20.0% |
| noise_sensitive (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 12 | 0.0% (0.0% to 24.2%) |
| big_head (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| old_tv (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 6 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 7 | 14.3% |
| wrist_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 5,628 | 101 | 0.950 (0.929 to 0.967) | 59.4% (49.2% to 68.9%) | 1.0% (0.7% to 1.3%) |
| twins | 1,041 | 520 | 0.925 (0.908 to 0.940) | 72.3% (68.1% to 76.1%) | 3.1% (1.7% to 4.9%) |

### What the photos add

Everyday orders with a photo in view, 2,274: ranking score 0.769 (0.749 to 0.787) with photos, 0.776 (0.756 to 0.794) without, difference -0.007 (-0.013 to -0.000).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 385 | 88.3% (84.7% to 91.4%) | 88.3% (84.7% to 91.4%) | +0.0 (-1.3 to +1.3) |
| told by photo only | 113 | 76.1% (67.5% to 84.1%) | 58.4% (49.2% to 67.3%) | +17.7 (+9.7 to +25.7) |
| told in words and by photo (few) | 22 | 90.9% (72.2% to 100.0%) | 90.9% (72.2% to 100.0%) | +0.0 (-16.8 to +16.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 145 | 105 | -0.01 (-0.15 to +0.13) | +0.04 (-0.07 to +0.16) | -0.00 (-0.12 to +0.10) |
| twins, over or somebody else's, against all others | 145 | 375 | -0.13 (-0.24 to -0.02) | -0.04 (-0.12 to +0.05) | -0.07 (-0.16 to +0.00) |
| twins, over | 72 | 105 | -0.10 (-0.24 to +0.04) | +0.06 (-0.05 to +0.18) | -0.02 (-0.13 to +0.10) |
| twins, somebody else's | 73 | 105 | +0.08 (-0.08 to +0.25) | +0.03 (-0.11 to +0.17) | +0.01 (-0.12 to +0.16) |
| twins, no problem with this product | 270 | 105 | +0.16 (+0.04 to +0.28) | +0.11 (+0.01 to +0.21) | +0.10 (-0.00 to +0.20) |
| everyday, any | 460 | 4923 | +0.08 (+0.01 to +0.15) | +0.03 (-0.02 to +0.09) | +0.03 (-0.02 to +0.09) |
| everyday, over | 15 | 4923 | -0.05 (-0.34 to +0.26) | +0.13 (-0.08 to +0.38) | +0.07 (-0.14 to +0.30) |
| everyday, no problem with this product | 447 | 4923 | +0.09 (+0.01 to +0.16) | +0.03 (-0.03 to +0.09) | +0.03 (-0.03 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 6,974 | 0 | 0 | 48,535,751 | 5,242 | 41,501 | 0.64 |
| test | tables | 6,975 | 0 | 0 | 29,109,049 | 3,273 | 24,889 | 0.48 |
| test | no_photos | 2,688 | 0 | 0 | 24,557,135 | 7,766 | 39,861 | 0.58 |
| past | messy | 3,559 | 0 | 0 | 15,084,161 | 3,176 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KH2SKVRN35V | Bread Maker, 2 lb Loaf | 35% | 41% | 48% | 41% | 50% | yes |
| Twins: told by photo only | KXYA52M7Y8H | Fashion Watch, Rose Gold Tone | 4% | 5% | 32% | 7% | 14% | no |
| Twins: told something that is no problem with this product | KSDCQEAZC5V | 14K Gold Pendant Necklace, 18 in Chain | 10% | 9% | 21% | 10% | 12% | no |
| Twins: told only old news or somebody else's problem | KKGJVG2V6Q5 | Countertop Convection Oven, 10 Functions | 15% | 12% | 15% | 12% | 12% | no |
| Twins: told nothing on the subject | K3HGKNNVYK6 | Wireless All-in-One Inkjet Printer | 10% | 9% | 15% | 9% | 6% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 31% | 70% | yes |
| Everyday: runs into something a photo showed | KBMQFGM5AJE | Gold-Tone Hoop Earrings, 3 Pairs | 6% | 6% | 37% | 9% | 16% | no |
| Everyday: runs into something never told | KKQC7228WK5 | Action Camera, 4K60, Waterproof | 19% | 21% | 27% | 20% | 64% | no |
| Everyday: a false lead | KEQK4SJ6XWY | 3-in-1 Magnetic Wireless Charging Stand | 14% | 12% | 13% | 12% | 8% | no |
| Everyday: runs into nothing and came back | KN8FGVYAHE3 | Women's Half-Zip Fleece Pullover | 26% | 23% | 20% | 21% | 23% | yes |
| Everyday: runs into nothing and was kept | KM7JMVDD6P2 | Men's Woven Boxers, 6-Pack | 11% | 9% | 11% | 9% | 12% | no |
| All test orders: the customer told a fact while being denied a return | KP7K9TY22FN | Giant Breed Orthopedic Bed, 54 in | 18% | 23% | 21% | 25% | 28% | no |
