# Report: live-test

> **PROVISIONAL: 1,827 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 882 of 9,410 past orders.**

Made 2026-12-29 04:45 UTC from 1,827 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.079 (-0.096 to -0.062), n = 1,567 of 1,231 customers<br>What M1 can show is limited: 31 of these orders (2.0% (1.3% to 2.8%)) run into something the customer had told. Knowing all of that perfectly adds 0.020 (0.011 to 0.030) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.075 (-0.093 to -0.058), n = 1,567 of 1,231 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.003 (-0.006 to +0.001), n = 1,567 of 1,231 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.003 (-0.058 to +0.052). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.019 (-0.032 to -0.007), n = 1,567 of 1,231 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.5% (78.7% to 92.3%), n = 104<br>Google minus GBM, hard twins: right twins +11.5 (+1.9 to +21.1) points, n = 104<br>Hard pairs whose other customer told of something harmless here, 62: Google 82.3% (71.0% to 91.9%), GBM 74.2% (62.1% to 85.5%).<br>Hard pairs whose other customer told of something over, and said so (few), 19: Google 94.7% (75.4% to 100.0%), GBM 79.0% (56.7% to 94.7%).<br>Of these, an agent answered that it does not stand in the way (few), 11: Google 90.9% (62.3% to 100.0%), GBM 72.7% (43.4% to 91.1%).<br>Of these, an agent did not answer that it does not stand in the way (few), 8: Google 100.0%, GBM 87.5%.<br>Hard pairs whose other customer told of somebody else's problem (few), 23: Google 91.3% (73.2% to 100.0%), GBM 73.9% (53.5% to 91.3%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (2.8 to 4.2) points, n = 1,567 of 1,231 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+2.8 to +4.2) points, n = 1,567 of 1,231 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 77.3% (56.6% to 95.5%), n = 22<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 63.6% (40.9% to 81.8%), n = 22<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +13.6 (-5.5 to +31.8) points, n = 22<br>Too few customers or pairs for a verdict.<br>These 22 pairs (few): 77.3% (56.6% to 95.5%) with photos, 63.6% (40.9% to 81.8%) without. The photos move Google from the wrong customer to the right one in 4 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 13 pairs (few) remain without the 9 in which a customer's words describe another view than the picture: 76.9% (49.7% to 100.0%) with photos, 69.2% (38.5% to 92.3%) without. The photos move Google from the wrong customer to the right one in 2 pairs and from the right one to the wrong one in 1.<br>All 23 hard pairs told by photo only (few): 78.3% (58.1% to 91.3%) with photos, 65.2% (43.5% to 82.6%) without. The photos move Google from the wrong customer to the right one in 4 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 52.2% (33.0% to 70.8%) of them. |
| 7 | Is it fooled by old news and other people's problems? | undecided, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.104 (-0.312 to 0.101), n = 26<br>Too few customers or pairs for a verdict. |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.004 (-0.001 to +0.008), n = 1,567 of 1,231 customers<br>The gain is too small to matter. |

## Everyday orders: 1,567, of 1,231 customers

Orders of one customer are alike, so they tell as much as 1,428 independent orders would about the true odds, and as 1,567 about what came back.

13.2% (11.5% to 14.9%) came back. Saying that of every order would give a log loss of 0.390 (0.359 to 0.422).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.831 (0.810 to 0.847) | 0.728 (0.691 to 0.763) | 0.351 (0.321 to 0.381) | 0.6 (0.4 to 1.2) | +0.5 (+0.0 to +1.1) |
| GBM | 0.843 (0.825 to 0.859) | 0.728 (0.690 to 0.762) | 0.352 (0.322 to 0.382) | 0.4 (0.3 to 1.1) | +0.4 (-0.1 to +0.9) |
| Google | 0.765 (0.740 to 0.786) | 0.703 (0.664 to 0.738) | 0.373 (0.344 to 0.401) | 3.5 (2.8 to 4.2) | +3.5 (+2.8 to +4.2) |
| GBM + Google | 0.841 (0.821 to 0.856) | 0.727 (0.690 to 0.761) | 0.354 (0.324 to 0.386) | 2.2 (1.6 to 2.7) | -0.8 (-1.3 to -0.2) |
| GBM, same formula without Google | 0.843 (0.825 to 0.859) | 0.728 (0.690 to 0.762) | 0.353 (0.322 to 0.384) | 1.8 (1.2 to 2.3) | -0.7 (-1.3 to -0.2) |
| GBM, tables only | 0.840 (0.820 to 0.856) | 0.724 (0.686 to 0.759) | 0.353 (0.323 to 0.383) | 0.6 (0.4 to 1.2) | +0.5 (-0.0 to +1.1) |
| GBM told the facts by hand | 0.848 (0.830 to 0.863) | 0.734 (0.697 to 0.768) | 0.349 (0.320 to 0.380) | 0.5 (0.4 to 1.1) | +0.4 (-0.1 to +0.9) |
| Google, tables only | 0.784 (0.760 to 0.804) | 0.708 (0.670 to 0.744) | 0.363 (0.332 to 0.393) | 1.5 (1.1 to 2.1) | +1.3 (+0.7 to +1.9) |
| Average of GBM and Google | 0.824 (0.804 to 0.840) | 0.721 (0.684 to 0.755) | 0.357 (0.329 to 0.386) | 1.9 (1.5 to 2.5) | +1.9 (+1.4 to +2.5) |
| The product's past return rate | 0.761 (0.736 to 0.783) | 0.705 (0.667 to 0.742) | 0.361 (0.330 to 0.392) | 0.6 (0.4 to 1.4) | +0.4 (-0.2 to +1.1) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.797 (0.762 to 0.828) | 0.313 (0.283 to 0.343) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.013 (-0.019 to -0.007) | -0.000 (-0.008 to +0.008) | -0.000 (-0.004 to +0.003) |
| Regression minus Google | +0.066 (+0.049 to +0.083) | +0.025 (+0.003 to +0.046) | -0.021 (-0.032 to -0.011) |
| Regression minus GBM + Google | -0.010 (-0.016 to -0.004) | +0.000 (-0.007 to +0.009) | -0.003 (-0.008 to +0.002) |
| GBM minus Google | +0.079 (+0.062 to +0.096) | +0.025 (+0.005 to +0.044) | -0.021 (-0.031 to -0.011) |
| GBM minus GBM + Google | +0.003 (-0.001 to +0.006) | +0.001 (-0.004 to +0.006) | -0.003 (-0.007 to +0.002) |
| Google minus GBM + Google | -0.076 (-0.093 to -0.059) | -0.024 (-0.043 to -0.004) | +0.018 (+0.007 to +0.029) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.3% (13.6% to 17.0%) | 27.1% (24.7% to 28.9%) | 45.4% (42.7% to 47.5%) |
| GBM | 14.9% (13.3% to 16.7%) | 27.5% (25.2% to 29.4%) | 46.2% (43.8% to 48.4%) |
| Google | 13.4% (11.8% to 15.2%) | 25.5% (23.2% to 27.6%) | 43.2% (40.9% to 45.7%) |
| GBM + Google | 14.7% (13.3% to 16.7%) | 27.8% (25.3% to 29.5%) | 46.1% (43.5% to 48.2%) |
| GBM, same formula without Google | 14.9% (13.3% to 16.7%) | 27.5% (25.2% to 29.4%) | 46.2% (43.8% to 48.4%) |
| GBM, tables only | 15.0% (13.4% to 16.6%) | 26.9% (24.6% to 28.9%) | 45.5% (43.0% to 47.7%) |
| GBM told the facts by hand | 15.7% (14.0% to 17.4%) | 27.9% (25.7% to 29.9%) | 46.3% (43.9% to 48.4%) |
| Google, tables only | 14.3% (12.7% to 16.0%) | 26.1% (23.8% to 28.1%) | 43.7% (41.2% to 46.0%) |
| Average of GBM and Google | 14.6% (12.9% to 16.3%) | 26.6% (24.5% to 28.6%) | 45.6% (43.1% to 47.9%) |
| The product's past return rate | 12.2% (10.6% to 14.3%) | 23.0% (20.6% to 25.3%) | 41.6% (39.3% to 44.1%) |
| True odds (the ceiling) | 24.6% (23.2% to 25.6%) | 38.4% (36.8% to 39.9%) | 56.2% (54.6% to 57.7%) |

## Twin orders: 260, of 260 customers

27.7% (23.5% to 32.3%) came back. Saying that of every order would give a log loss of 0.590 (0.549 to 0.634).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.461 (0.376 to 0.535) | 0.574 (0.503 to 0.644) | 0.641 (0.556 to 0.730) | 9.0 (7.9 to 10.3) | -9.0 (-10.2 to -7.8) |
| GBM | 0.590 (0.514 to 0.657) | 0.609 (0.534 to 0.679) | 0.613 (0.536 to 0.697) | 7.6 (6.4 to 8.9) | -7.6 (-8.9 to -6.4) |
| Google | 0.574 (0.500 to 0.645) | 0.638 (0.562 to 0.710) | 0.632 (0.561 to 0.706) | 8.8 (7.2 to 11.7) | +7.7 (+5.0 to +10.6) |
| GBM + Google | 0.526 (0.440 to 0.599) | 0.596 (0.523 to 0.667) | 0.639 (0.555 to 0.727) | 11.1 (9.8 to 12.5) | -11.1 (-12.4 to -9.7) |
| GBM, same formula without Google | 0.590 (0.514 to 0.657) | 0.609 (0.534 to 0.679) | 0.622 (0.542 to 0.707) | 9.8 (8.6 to 11.2) | -9.8 (-11.1 to -8.5) |
| GBM, tables only | 0.461 (0.374 to 0.535) | 0.568 (0.498 to 0.636) | 0.645 (0.560 to 0.736) | 9.4 (8.3 to 10.6) | -9.4 (-10.6 to -8.3) |
| GBM told the facts by hand | 0.748 (0.692 to 0.797) | 0.658 (0.580 to 0.728) | 0.563 (0.501 to 0.632) | 2.8 (1.9 to 4.4) | -2.4 (-3.6 to -1.0) |
| Google, tables only | 0.480 (0.392 to 0.556) | 0.593 (0.518 to 0.666) | 0.625 (0.545 to 0.711) | 7.7 (6.5 to 9.0) | -7.7 (-8.9 to -6.4) |
| Average of GBM and Google | 0.626 (0.559 to 0.688) | 0.648 (0.573 to 0.720) | 0.572 (0.512 to 0.635) | 3.5 (2.3 to 5.3) | +0.0 (-1.7 to +1.9) |
| The product's past return rate | 0.423 (0.348 to 0.492) | 0.579 (0.512 to 0.644) | 0.639 (0.555 to 0.728) | 9.3 (8.0 to 10.6) | -9.3 (-10.6 to -8.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.754 (0.681 to 0.822) | 0.503 (0.437 to 0.577) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.128 (-0.173 to -0.089) | -0.035 (-0.068 to -0.002) | +0.028 (+0.012 to +0.046) |
| Regression minus Google | -0.113 (-0.211 to -0.017) | -0.065 (-0.158 to +0.020) | +0.009 (-0.082 to +0.101) |
| Regression minus GBM + Google | -0.065 (-0.107 to -0.026) | -0.023 (-0.052 to +0.005) | +0.003 (-0.012 to +0.018) |
| GBM minus Google | +0.015 (-0.066 to +0.100) | -0.030 (-0.108 to +0.044) | -0.019 (-0.100 to +0.065) |
| GBM minus GBM + Google | +0.063 (+0.043 to +0.086) | +0.012 (-0.002 to +0.028) | -0.026 (-0.042 to -0.010) |
| Google minus GBM + Google | +0.048 (-0.042 to +0.135) | +0.042 (-0.035 to +0.125) | -0.007 (-0.095 to +0.081) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.6% (8.4% to 12.9%) | 17.9% (14.4% to 21.1%) | 31.8% (28.2% to 35.2%) |
| GBM | 12.1% (10.2% to 13.8%) | 21.8% (18.3% to 24.1%) | 34.0% (30.7% to 38.5%) |
| Google | 7.3% (5.6% to 10.1%) | 15.8% (12.7% to 18.8%) | 29.6% (25.9% to 33.1%) |
| GBM + Google | 11.1% (8.9% to 12.9%) | 21.7% (18.0% to 23.9%) | 33.9% (30.0% to 37.4%) |
| GBM, same formula without Google | 12.1% (10.2% to 13.8%) | 21.8% (18.3% to 24.1%) | 34.0% (30.7% to 38.5%) |
| GBM, tables only | 10.6% (8.2% to 12.8%) | 17.7% (14.6% to 21.4%) | 31.1% (28.0% to 34.8%) |
| GBM told the facts by hand | 13.4% (11.2% to 14.4%) | 23.4% (20.6% to 25.5%) | 38.9% (35.7% to 42.2%) |
| Google, tables only | 10.3% (8.1% to 12.3%) | 19.6% (16.2% to 22.1%) | 32.4% (29.0% to 36.0%) |
| Average of GBM and Google | 10.9% (8.4% to 13.3%) | 18.1% (15.0% to 20.6%) | 32.3% (29.1% to 35.9%) |
| The product's past return rate | 8.8% (7.8% to 9.9%) | 16.8% (14.8% to 18.2%) | 29.2% (26.9% to 32.3%) |
| True odds (the ceiling) | 14.7% (13.7% to 15.6%) | 26.9% (25.3% to 28.4%) | 46.1% (43.9% to 48.1%) |

## Twins: 130 pairs, 104 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 104 | All pairs, 130 | The other customer told something that is no problem with this product, 62 | The other customer told only of something that is over, and said so (few), 19 | The other customer told only of somebody else's problem (few), 23 | The other customer told nothing on the subject (few), 26 |
|---|---|---|---|---|---|---|
| Regression | 54.8% (45.2% to 64.4%) | 51.5% (43.0% to 60.0%) | 58.1% (45.7% to 69.5%) | 63.2% (41.0% to 84.2%) | 39.1% (17.4% to 59.2%) | 38.5% (19.2% to 57.7%) |
| GBM | 75.0% (65.9% to 82.7%) | 68.5% (60.0% to 76.1%) | 74.2% (62.1% to 85.5%) | 79.0% (56.7% to 94.7%) | 73.9% (53.5% to 91.3%) | 42.3% (23.1% to 61.5%) |
| Google | 86.5% (78.7% to 92.3%) | 85.4% (78.3% to 90.8%) | 82.3% (71.0% to 91.9%) | 94.7% (75.4% to 100.0%) | 91.3% (73.2% to 100.0%) | 80.8% (62.1% to 96.2%) |
| GBM + Google | 67.3% (57.8% to 76.0%) | 60.8% (51.5% to 69.2%) | 67.7% (55.4% to 79.0%) | 68.4% (46.0% to 89.5%) | 65.2% (43.5% to 82.6%) | 34.6% (19.2% to 53.8%) |
| GBM, same formula without Google | 75.0% (65.9% to 82.7%) | 68.5% (60.0% to 76.1%) | 74.2% (62.1% to 85.5%) | 79.0% (56.7% to 94.7%) | 73.9% (53.5% to 91.3%) | 42.3% (23.1% to 61.5%) |
| GBM, tables only | 57.7% (48.1% to 66.8%) | 52.3% (43.8% to 60.8%) | 58.1% (45.2% to 71.0%) | 63.2% (41.0% to 84.2%) | 52.2% (30.4% to 73.9%) | 30.8% (15.4% to 50.0%) |
| GBM told the facts by hand | 93.3% (86.8% to 98.1%) | 90.8% (84.6% to 95.4%) | 98.4% (91.4% to 100.0%) | 73.7% (51.2% to 89.5%) | 95.7% (79.0% to 100.0%) | 80.8% (62.1% to 96.2%) |
| Google, tables only | 59.6% (50.0% to 69.2%) | 54.6% (46.1% to 63.1%) | 54.8% (41.9% to 66.6%) | 79.0% (56.7% to 94.7%) | 56.5% (34.8% to 74.4%) | 34.6% (15.4% to 53.8%) |
| Average of GBM and Google | 90.4% (83.2% to 95.2%) | 86.9% (80.0% to 92.3%) | 85.5% (74.7% to 93.5%) | 94.7% (75.4% to 100.0%) | 100.0% (85.7% to 100.0%) | 73.1% (53.9% to 88.5%) |
| The product's past return rate | 50.0% (40.6% to 59.4%) | 50.0% (41.5% to 58.5%) | 50.0% (37.9% to 62.1%) | 50.0% (29.5% to 70.5%) | 50.0% (31.1% to 68.9%) | 50.0% (32.1% to 67.9%) |
| True odds (the ceiling) | 96.2% (90.5% to 99.0%) | 96.2% (91.3% to 99.2%) | 95.2% (86.7% to 100.0%) | 100.0% (83.2% to 100.0%) | 95.7% (79.0% to 100.0%) | 96.2% (81.1% to 100.0%) |
| Google, no photos | 83.7% (75.4% to 90.4%) | 79.2% (71.5% to 86.2%) | 77.4% (65.6% to 87.1%) | 94.7% (75.4% to 100.0%) | 91.3% (73.2% to 100.0%) | 61.5% (42.3% to 77.6%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.5% (41.0% to 59.9%) | 50.4% (41.9% to 58.8%) |
| More returns refused | 49.5% (40.1% to 59.0%) | 49.6% (41.2% to 58.1%) |
| More text by the customer | 59.6% (50.0% to 68.5%) | 56.5% (47.7% to 65.0%) |
| More conversations | 52.4% (42.9% to 61.7%) | 51.5% (43.0% to 60.0%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 31 | 0.79 (0.53 to 0.93) | 0.82 (0.58 to 0.93) | 0.42 (0.04 to 0.71) | 0.79 (0.54 to 0.93) |
| Runs into something told in words only (few) | 27 | 0.77 (0.44 to 0.93) | 0.80 (0.52 to 0.93) | 0.31 (-0.07 to 0.65) | 0.77 (0.49 to 0.93) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 3 | 1.00 | 1.00 | 1.00 | 1.00 |
| Runs into something never told | 38 | 0.60 (0.35 to 0.79) | 0.61 (0.36 to 0.79) | 0.57 (0.29 to 0.78) | 0.60 (0.34 to 0.80) |
| Runs into nothing | 1,498 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.85 (0.83 to 0.86) |
| False lead: told, but said to be over, or no problem here | 132 | 0.87 (0.80 to 0.92) | 0.87 (0.80 to 0.92) | 0.75 (0.66 to 0.83) | 0.86 (0.80 to 0.92) |
| Last contact by email | 551 | 0.84 (0.81 to 0.87) | 0.85 (0.83 to 0.88) | 0.78 (0.75 to 0.81) | 0.85 (0.82 to 0.87) |
| Last contact by chat | 411 | 0.79 (0.74 to 0.83) | 0.80 (0.76 to 0.84) | 0.72 (0.66 to 0.76) | 0.79 (0.75 to 0.83) |
| Last contact by phone | 605 | 0.85 (0.82 to 0.87) | 0.86 (0.83 to 0.88) | 0.78 (0.74 to 0.82) | 0.86 (0.83 to 0.88) |
| 1 conversation | 264 | 0.77 (0.71 to 0.82) | 0.78 (0.73 to 0.83) | 0.75 (0.69 to 0.80) | 0.78 (0.73 to 0.83) |
| 2 or 3 conversations | 448 | 0.85 (0.82 to 0.88) | 0.86 (0.83 to 0.88) | 0.79 (0.75 to 0.83) | 0.86 (0.82 to 0.88) |
| 4 to 7 conversations | 444 | 0.81 (0.77 to 0.84) | 0.83 (0.79 to 0.86) | 0.74 (0.68 to 0.78) | 0.83 (0.79 to 0.86) |
| 8 or more conversations | 411 | 0.87 (0.83 to 0.89) | 0.88 (0.84 to 0.90) | 0.77 (0.73 to 0.81) | 0.87 (0.84 to 0.90) |
| Was denied a return before | 290 | 0.84 (0.80 to 0.88) | 0.85 (0.81 to 0.88) | 0.73 (0.66 to 0.79) | 0.85 (0.81 to 0.89) |
| Told the shop a fact while being denied a return (few) | 2 | -1.00 | 1.00 | 1.00 | 1.00 |
| Never denied a return | 1,277 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.77 (0.75 to 0.80) | 0.84 (0.82 to 0.86) |
| Had an approved return that was never sent | 321 | 0.82 (0.77 to 0.86) | 0.84 (0.80 to 0.88) | 0.78 (0.72 to 0.82) | 0.84 (0.79 to 0.88) |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent | 1,246 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.76 (0.74 to 0.79) | 0.84 (0.82 to 0.86) |
| Customer for less than a year | 209 | 0.77 (0.70 to 0.83) | 0.79 (0.72 to 0.84) | 0.70 (0.62 to 0.77) | 0.79 (0.72 to 0.84) |
| Customer for a year or more | 1,358 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| On sale for less than 3 months | 101 | 0.80 (0.71 to 0.87) | 0.82 (0.74 to 0.88) | 0.69 (0.57 to 0.78) | 0.83 (0.75 to 0.89) |
| On sale for 3 months or more | 1,466 | 0.83 (0.81 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.82 to 0.86) |
| No photo in any conversation | 980 | 0.82 (0.80 to 0.85) | 0.84 (0.81 to 0.86) | 0.76 (0.72 to 0.79) | 0.83 (0.81 to 0.85) |
| At least one photo | 587 | 0.84 (0.81 to 0.87) | 0.86 (0.83 to 0.88) | 0.77 (0.74 to 0.80) | 0.86 (0.83 to 0.88) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 116 | 77.6% (69.0% to 84.5%) | 91 | 90.1% (82.3% to 95.6%) | 79.1% (69.7% to 86.8%) |
| told by photo only | 36 | 36.1% (19.4% to 52.8%) | 35 | 74.3% (57.1% to 88.6%) | 42.9% (28.0% to 60.0%) |
| told in words and by photo (few) | 7 | 42.9% | 4 | 75.0% | 50.0% |
| never told | 36 | 2.8% (0.0% to 14.2%) | 0 | - | - |
| told less than 3 months ago (few) | 10 | 70.0% (39.7% to 90.0%) | 1 | 100.0% | 0.0% |
| told 3 to 12 months ago | 37 | 67.6% (51.5% to 81.1%) | 31 | 87.1% (71.2% to 96.8%) | 54.8% (35.5% to 71.0%) |
| told 1 to 2 years ago | 33 | 63.6% (46.6% to 78.8%) | 28 | 82.1% (64.4% to 92.9%) | 85.7% (68.5% to 96.4%) |
| told more than 2 years ago | 79 | 67.1% (56.1% to 77.2%) | 70 | 85.7% (75.7% to 92.9%) | 68.6% (57.0% to 80.0%) |
| told by email | 63 | 69.8% (57.6% to 81.0%) | 53 | 86.8% (75.2% to 94.4%) | 67.9% (54.5% to 79.2%) |
| told by chat | 44 | 54.5% (38.6% to 68.3%) | 36 | 77.8% (61.9% to 88.9%) | 55.6% (38.9% to 72.2%) |
| told by phone | 52 | 73.1% (59.8% to 84.6%) | 41 | 90.2% (77.5% to 97.6%) | 80.5% (66.0% to 92.7%) |
| told no fact while being denied a return | 155 | 66.5% (58.7% to 74.2%) | 126 | 85.7% (78.5% to 91.3%) | 68.2% (59.7% to 76.2%) |
| told a fact while being denied a return (few) | 4 | 75.0% | 4 | 75.0% | 75.0% |
| told no fact about a return approved but never sent | 158 | 66.5% (58.8% to 73.4%) | 129 | 85.3% (78.1% to 91.5%) | 68.2% (59.8% to 76.0%) |
| told a fact about a return approved but never sent (few) | 1 | 100.0% | 1 | 100.0% | 100.0% |
| 1 conversation (few) | 27 | 66.7% (47.8% to 85.2%) | 23 | 82.6% (62.9% to 95.7%) | 69.6% (47.8% to 87.0%) |
| 2 or 3 conversations | 48 | 70.8% (56.8% to 83.3%) | 42 | 78.6% (64.1% to 90.5%) | 66.7% (51.5% to 81.0%) |
| 4 to 7 conversations | 48 | 64.6% (50.0% to 77.1%) | 41 | 90.2% (77.5% to 97.6%) | 80.5% (66.0% to 92.7%) |
| 8 or more conversations | 36 | 63.9% (47.2% to 80.6%) | 24 | 91.7% (74.2% to 100.0%) | 50.0% (29.2% to 70.8%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 14 | 42.9% (14.3% to 71.4%) | 11 | 81.8% (52.3% to 100.0%) | 63.6% (27.3% to 90.9%) | 7 | 0.0% |
| iphone_home (few) | 11 | 81.8% (52.3% to 100.0%) | 9 | 100.0% | 100.0% | 12 | 0.0% (0.0% to 24.2%) |
| petite (few) | 10 | 40.0% (10.0% to 70.0%) | 7 | 85.7% | 71.4% | 13 | 0.0% (0.0% to 22.8%) |
| hates_assembly (few) | 8 | 50.0% | 7 | 71.4% | 57.1% | 1 | 0.0% |
| no_apps (few) | 8 | 100.0% | 8 | 100.0% | 87.5% | 4 | 0.0% |
| orders_to_compare (few) | 8 | 0.0% | 5 | 100.0% | 80.0% | 22 | 0.0% (0.0% to 14.9%) |
| wide_feet (few) | 8 | 100.0% | 6 | 100.0% | 83.3% | 6 | 16.7% |
| sleeps_hot (few) | 6 | 100.0% | 5 | 100.0% | 100.0% | 2 | 0.0% |
| android_home (few) | 5 | 100.0% | 4 | 100.0% | 100.0% | 10 | 0.0% (0.0% to 27.8%) |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 4 | 0.0% |
| helps_parent (few) | 5 | 0.0% | 4 | 50.0% | 50.0% | 8 | 0.0% |
| low_sugar (few) | 5 | 60.0% | 2 | 100.0% | 100.0% | 2 | 0.0% |
| partner_vetoes (few) | 5 | 80.0% | 4 | 100.0% | 50.0% | 9 | 0.0% |
| tiny_counter (few) | 5 | 100.0% | 5 | 80.0% | 40.0% | 9 | 0.0% |
| nickel_allergy (few) | 4 | 100.0% | 4 | 75.0% | 25.0% | 3 | 0.0% |
| no_plastic_food (few) | 4 | 100.0% | 4 | 100.0% | 75.0% | 3 | 0.0% |
| one_event (few) | 4 | 0.0% | 4 | 75.0% | 50.0% | 3 | 0.0% |
| small_hands (few) | 4 | 75.0% | 4 | 50.0% | 50.0% | 2 | 0.0% |
| vegan (few) | 4 | 100.0% | 1 | 100.0% | 100.0% | 9 | 0.0% |
| between_sizes (few) | 3 | 66.7% | 2 | 50.0% | 50.0% | 11 | 0.0% (0.0% to 27.8%) |
| induction_hob (few) | 3 | 100.0% | 3 | 100.0% | 66.7% | 3 | 0.0% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 5 | 0.0% |
| no_drilling (few) | 3 | 100.0% | 3 | 100.0% | 33.3% | 4 | 0.0% |
| no_outdoor_space (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| wool_itch (few) | 3 | 100.0% | 2 | 100.0% | 0.0% | 12 | 0.0% (0.0% to 24.2%) |
| fragrance_sensitive (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 5 | 0.0% |
| gluten_free (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| hates_synthetics (few) | 2 | 50.0% | 2 | 100.0% | 50.0% | 20 | 10.0% (0.0% to 30.2%) |
| heavy_chewer (few) | 2 | 50.0% | 2 | 100.0% | 50.0% | 5 | 0.0% |
| low_vision (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 3 | 0.0% |
| back_injury (few) | 1 | 100.0% | 0 | - | - | 3 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 6 | 0.0% |
| narrow_stairs (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 1 | 100.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| picky_cat (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| small_apartment (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| weak_wifi (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| no_caffeine (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 1,503 | 29 | 0.952 (0.903 to 0.986) | 62.1% (41.4% to 79.3%) | 0.7% (0.3% to 1.2%) |
| twins | 260 | 130 | 0.912 (0.876 to 0.944) | 67.7% (59.2% to 75.4%) | 2.3% (0.0% to 6.6%) |

### What the photos add

Everyday orders with a photo in view, 587: ranking score 0.775 (0.738 to 0.806) with photos, 0.785 (0.750 to 0.815) without, difference -0.010 (-0.021 to -0.000).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 91 | 90.1% (82.3% to 95.6%) | 90.1% (82.3% to 95.6%) | +0.0 (-3.2 to +3.2) |
| told by photo only | 35 | 74.3% (57.9% to 88.6%) | 51.4% (34.3% to 68.6%) | +22.9 (+6.5 to +40.0) |
| told in words and by photo (few) | 4 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 42 | 26 | -0.10 (-0.31 to +0.11) | -0.03 (-0.18 to +0.13) | -0.10 (-0.25 to +0.06) |
| twins, over or somebody else's, against all others | 42 | 88 | -0.19 (-0.39 to -0.03) | -0.06 (-0.20 to +0.07) | -0.12 (-0.27 to +0.01) |
| twins, over | 19 | 26 | -0.19 (-0.48 to +0.13) | -0.02 (-0.23 to +0.19) | -0.13 (-0.33 to +0.09) |
| twins, somebody else's | 23 | 26 | -0.04 (-0.28 to +0.17) | -0.05 (-0.23 to +0.14) | -0.08 (-0.27 to +0.11) |
| twins, no problem with this product | 62 | 26 | +0.12 (-0.13 to +0.34) | +0.04 (-0.12 to +0.21) | +0.03 (-0.14 to +0.20) |
| everyday, any | 118 | 1320 | +0.08 (-0.03 to +0.20) | +0.03 (-0.09 to +0.13) | +0.04 (-0.07 to +0.14) |
| everyday, over | 2 | 1320 | -1.04 | -0.38 | -0.52 |
| everyday, no problem with this product | 116 | 1320 | +0.10 (-0.02 to +0.21) | +0.03 (-0.08 to +0.14) | +0.05 (-0.07 to +0.15) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 1,830 | 0 | 0 | 12,483,231 | 5,259 | 41,484 | 0.64 |
| test | tables | 1,828 | 0 | 0 | 7,500,369 | 3,274 | 24,359 | 0.48 |
| test | no_photos | 689 | 0 | 0 | 6,053,512 | 7,595 | 39,844 | 0.58 |
| past | messy | 882 | 0 | 0 | 3,788,216 | 3,207 | 27,149 | 0.52 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K5DQ9X3Y89W | Electric Kettle, 1.7 L | 7% | 10% | 48% | 9% | 23% | no |
| Twins: told by photo only | KHVEFHVE8H8 | Women's Faux Leather Biker Jacket | 22% | 19% | 31% | 16% | 54% | no |
| Twins: told something that is no problem with this product | KCXCGQXJH9B | Fleece Pullover Hoodie | 23% | 22% | 19% | 17% | 9% | no |
| Twins: told only old news or somebody else's problem | KYWE6ETZ9VK | Tempered Glass Screen Protector, 3-Pack | 9% | 12% | 16% | 11% | 6% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 15% | 7% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 9% | 53% | yes |
| Everyday: runs into something a photo showed | K2ZQ2PHW4RT | Women's Satin Pajama Set, Notch Collar | 9% | 11% | 9% | 10% | 27% | yes |
| Everyday: runs into something never told | KKMFKY9F5VM | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 24% | 90% | yes |
| Everyday: a false lead | K4JYC42MPBR | Men's Corduroy Overshirt | 15% | 16% | 12% | 14% | 10% | no |
| Everyday: runs into nothing and came back | KK4C7RPVSGR | Women's Snap-Front House Dress | 26% | 23% | 18% | 17% | 74% | yes |
| Everyday: runs into nothing and was kept | KZ37AQR7CVV | Cast Iron Teapot with Infuser, 30 oz | 8% | 6% | 11% | 8% | 2% | no |
| All test orders: the customer told a fact while being denied a return | KP7K9TY22FN | Giant Breed Orthopedic Bed, 54 in | 18% | 23% | 21% | 16% | 28% | no |
