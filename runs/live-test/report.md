# Report: live-test

> **PROVISIONAL: 2,035 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 1,002 of 9,410 past orders.**

Made 2026-12-29 06:07 UTC from 2,035 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.078 (-0.094 to -0.062), n = 1,741 of 1,326 customers<br>What M1 can show is limited: 33 of these orders (1.9% (1.3% to 2.6%)) run into something the customer had told. Knowing all of that perfectly adds 0.018 (0.010 to 0.027) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.075 (-0.091 to -0.059), n = 1,741 of 1,326 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.002 (-0.005 to +0.000), n = 1,741 of 1,326 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.002 (-0.030 to +0.026). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.022 (-0.033 to -0.012), n = 1,741 of 1,326 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.7% (79.4% to 92.5%), n = 120<br>Google minus GBM, hard twins: right twins +10.0 (+1.5 to +18.6) points, n = 120<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 59.2%).<br>Hard pairs whose other customer told of something harmless here, 68: Google 80.9% (70.0% to 89.7%), GBM 73.5% (62.0% to 83.8%).<br>Hard pairs whose other customer told of something over, and said so (few), 27: Google 96.3% (81.7% to 100.0%), GBM 85.2% (67.5% to 96.3%).<br>Of these, an agent answered that it does not stand in the way (few), 16: Google 93.8% (71.7% to 100.0%), GBM 81.2% (57.0% to 100.0%).<br>Of these, an agent did not answer that it does not stand in the way (few), 11: Google 100.0% (74.1% to 100.0%), GBM 90.9% (62.3% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem (few), 25: Google 92.0% (75.0% to 100.0%), GBM 76.0% (56.0% to 92.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (2.9 to 4.1) points, n = 1,741 of 1,326 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+2.9 to +4.1) points, n = 1,741 of 1,326 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 76.0% (56.6% to 92.0%), n = 25<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 60.0% (40.0% to 80.0%), n = 25<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +16.0 (-2.2 to +36.0) points, n = 25<br>Too few customers or pairs for a verdict.<br>These 25 pairs (few): 76.0% (56.6% to 92.0%) with photos, 60.0% (40.0% to 80.0%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 16 pairs (few) remain without the 9 in which a customer's words describe another view than the picture: 75.0% (50.0% to 93.8%) with photos, 62.5% (37.5% to 87.5%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 26 hard pairs told by photo only (few): 76.9% (58.0% to 92.3%) with photos, 61.5% (42.3% to 80.8%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 51.9% (33.8% to 69.6%) of them. |
| 7 | Is it fooled by old news and other people's problems? | undecided, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.093 (-0.302 to 0.125), n = 27<br>Too few customers or pairs for a verdict. |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.003 (-0.001 to +0.007), n = 1,741 of 1,326 customers<br>The gain is too small to matter. |

## Everyday orders: 1,741, of 1,326 customers

Orders of one customer are alike, so they tell as much as 1,584 independent orders would about the true odds, and as 1,741 about what came back.

13.0% (11.5% to 14.6%) came back. Saying that of every order would give a log loss of 0.387 (0.358 to 0.416).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.833 (0.815 to 0.849) | 0.733 (0.699 to 0.766) | 0.347 (0.320 to 0.375) | 0.5 (0.4 to 1.1) | +0.5 (-0.0 to +1.0) |
| GBM | 0.846 (0.831 to 0.860) | 0.734 (0.699 to 0.767) | 0.346 (0.319 to 0.375) | 0.4 (0.3 to 0.9) | +0.4 (-0.1 to +0.8) |
| Google | 0.767 (0.746 to 0.787) | 0.710 (0.672 to 0.745) | 0.367 (0.342 to 0.396) | 3.5 (2.9 to 4.1) | +3.5 (+2.9 to +4.1) |
| GBM + Google | 0.844 (0.828 to 0.859) | 0.733 (0.699 to 0.767) | 0.349 (0.321 to 0.376) | 1.9 (1.4 to 2.4) | -0.6 (-1.1 to -0.1) |
| GBM, same formula without Google | 0.846 (0.831 to 0.860) | 0.734 (0.699 to 0.767) | 0.348 (0.320 to 0.375) | 1.6 (1.1 to 2.1) | -0.5 (-1.0 to +0.0) |
| GBM, tables only | 0.843 (0.827 to 0.858) | 0.729 (0.695 to 0.763) | 0.348 (0.321 to 0.376) | 0.5 (0.4 to 1.1) | +0.5 (-0.1 to +0.9) |
| GBM told the facts by hand | 0.850 (0.835 to 0.864) | 0.739 (0.707 to 0.772) | 0.344 (0.318 to 0.372) | 0.5 (0.4 to 1.1) | +0.4 (-0.2 to +0.8) |
| Google, tables only | 0.790 (0.770 to 0.808) | 0.715 (0.678 to 0.750) | 0.357 (0.330 to 0.386) | 1.4 (1.0 to 2.0) | +1.3 (+0.7 to +1.8) |
| Average of GBM and Google | 0.826 (0.809 to 0.842) | 0.727 (0.692 to 0.762) | 0.352 (0.326 to 0.380) | 1.9 (1.5 to 2.4) | +1.9 (+1.4 to +2.4) |
| The product's past return rate | 0.766 (0.745 to 0.786) | 0.708 (0.673 to 0.743) | 0.356 (0.328 to 0.385) | 0.5 (0.3 to 1.2) | +0.4 (-0.2 to +1.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.799 (0.769 to 0.831) | 0.309 (0.281 to 0.336) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.013 (-0.019 to -0.007) | -0.001 (-0.008 to +0.006) | +0.000 (-0.003 to +0.003) |
| Regression minus Google | +0.065 (+0.049 to +0.081) | +0.023 (+0.003 to +0.043) | -0.020 (-0.030 to -0.010) |
| Regression minus GBM + Google | -0.011 (-0.017 to -0.005) | -0.000 (-0.007 to +0.007) | -0.002 (-0.006 to +0.002) |
| GBM minus Google | +0.078 (+0.062 to +0.094) | +0.024 (+0.006 to +0.042) | -0.021 (-0.030 to -0.011) |
| GBM minus GBM + Google | +0.002 (-0.000 to +0.005) | +0.000 (-0.003 to +0.004) | -0.002 (-0.006 to +0.001) |
| Google minus GBM + Google | -0.076 (-0.091 to -0.060) | -0.024 (-0.042 to -0.005) | +0.018 (+0.008 to +0.029) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.3% (13.8% to 17.0%) | 27.5% (25.5% to 29.4%) | 45.7% (43.2% to 47.9%) |
| GBM | 15.3% (13.8% to 17.1%) | 28.0% (26.0% to 30.0%) | 46.6% (44.3% to 48.7%) |
| Google | 13.7% (12.0% to 15.4%) | 25.8% (23.4% to 27.6%) | 43.3% (40.9% to 45.6%) |
| GBM + Google | 15.0% (13.5% to 16.9%) | 28.0% (25.7% to 29.8%) | 46.2% (44.1% to 48.4%) |
| GBM, same formula without Google | 15.3% (13.8% to 17.1%) | 28.0% (26.0% to 30.0%) | 46.6% (44.3% to 48.7%) |
| GBM, tables only | 15.2% (13.6% to 16.8%) | 27.2% (25.2% to 29.2%) | 45.7% (43.5% to 48.0%) |
| GBM told the facts by hand | 15.9% (14.3% to 17.7%) | 28.5% (26.4% to 30.4%) | 46.6% (44.3% to 48.7%) |
| Google, tables only | 14.5% (13.0% to 16.2%) | 26.2% (24.2% to 28.4%) | 44.1% (41.8% to 46.5%) |
| Average of GBM and Google | 14.9% (13.3% to 16.6%) | 26.8% (24.8% to 28.9%) | 45.9% (43.5% to 48.2%) |
| The product's past return rate | 12.8% (11.2% to 14.6%) | 23.8% (21.7% to 25.8%) | 42.4% (40.1% to 44.7%) |
| True odds (the ceiling) | 24.6% (23.4% to 25.7%) | 38.5% (36.9% to 40.0%) | 56.1% (54.6% to 57.6%) |

## Twin orders: 294, of 294 customers

26.9% (22.4% to 31.3%) came back. Saying that of every order would give a log loss of 0.582 (0.538 to 0.626).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.501 (0.423 to 0.572) | 0.576 (0.503 to 0.645) | 0.627 (0.549 to 0.705) | 8.9 (7.8 to 10.2) | -8.9 (-10.1 to -7.8) |
| GBM | 0.620 (0.548 to 0.681) | 0.608 (0.533 to 0.679) | 0.601 (0.527 to 0.673) | 7.6 (6.4 to 8.8) | -7.6 (-8.8 to -6.4) |
| Google | 0.603 (0.533 to 0.667) | 0.642 (0.570 to 0.710) | 0.635 (0.572 to 0.701) | 8.8 (7.3 to 11.5) | +8.0 (+5.4 to +10.8) |
| GBM + Google | 0.559 (0.481 to 0.629) | 0.594 (0.518 to 0.665) | 0.623 (0.543 to 0.702) | 10.9 (9.6 to 12.3) | -10.9 (-12.2 to -9.6) |
| GBM, same formula without Google | 0.620 (0.548 to 0.681) | 0.608 (0.533 to 0.679) | 0.606 (0.530 to 0.681) | 9.6 (8.3 to 10.8) | -9.5 (-10.8 to -8.2) |
| GBM, tables only | 0.499 (0.420 to 0.573) | 0.575 (0.502 to 0.642) | 0.627 (0.546 to 0.705) | 9.5 (8.3 to 10.6) | -9.5 (-10.6 to -8.3) |
| GBM told the facts by hand | 0.757 (0.705 to 0.801) | 0.653 (0.577 to 0.723) | 0.559 (0.500 to 0.620) | 2.3 (1.5 to 3.8) | -2.0 (-3.2 to -0.8) |
| Google, tables only | 0.517 (0.438 to 0.592) | 0.598 (0.520 to 0.668) | 0.612 (0.536 to 0.687) | 7.4 (6.3 to 8.8) | -7.4 (-8.7 to -6.2) |
| Average of GBM and Google | 0.655 (0.588 to 0.713) | 0.649 (0.578 to 0.716) | 0.566 (0.511 to 0.622) | 3.5 (2.4 to 5.4) | +0.2 (-1.5 to +1.9) |
| The product's past return rate | 0.448 (0.371 to 0.520) | 0.571 (0.501 to 0.635) | 0.627 (0.548 to 0.706) | 9.3 (8.0 to 10.6) | -9.2 (-10.6 to -8.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.759 (0.688 to 0.821) | 0.494 (0.433 to 0.560) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.118 (-0.161 to -0.083) | -0.032 (-0.063 to -0.002) | +0.027 (+0.012 to +0.043) |
| Regression minus Google | -0.102 (-0.193 to -0.013) | -0.067 (-0.142 to +0.014) | -0.007 (-0.094 to +0.074) |
| Regression minus GBM + Google | -0.058 (-0.094 to -0.024) | -0.018 (-0.045 to +0.007) | +0.004 (-0.010 to +0.019) |
| GBM minus Google | +0.017 (-0.058 to +0.093) | -0.035 (-0.104 to +0.039) | -0.034 (-0.114 to +0.039) |
| GBM minus GBM + Google | +0.061 (+0.045 to +0.080) | +0.014 (+0.002 to +0.026) | -0.023 (-0.038 to -0.007) |
| Google minus GBM + Google | +0.044 (-0.037 to +0.127) | +0.049 (-0.025 to +0.120) | +0.012 (-0.070 to +0.099) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.9% (8.3% to 11.8%) | 18.2% (15.1% to 21.2%) | 31.8% (28.5% to 34.8%) |
| GBM | 10.9% (9.4% to 12.8%) | 20.7% (18.1% to 23.3%) | 34.8% (31.3% to 38.4%) |
| Google | 7.3% (5.5% to 9.6%) | 16.4% (13.2% to 18.8%) | 28.9% (26.0% to 32.8%) |
| GBM + Google | 10.1% (8.5% to 12.2%) | 20.4% (17.5% to 22.8%) | 32.9% (29.8% to 36.8%) |
| GBM, same formula without Google | 10.9% (9.4% to 12.8%) | 20.7% (18.1% to 23.3%) | 34.8% (31.3% to 38.4%) |
| GBM, tables only | 9.9% (8.2% to 12.0%) | 18.6% (15.1% to 21.4%) | 31.5% (28.3% to 34.7%) |
| GBM told the facts by hand | 11.9% (10.2% to 13.6%) | 22.4% (19.8% to 24.6%) | 37.4% (34.4% to 40.6%) |
| Google, tables only | 10.2% (8.5% to 11.9%) | 18.5% (16.2% to 21.4%) | 33.6% (30.1% to 36.3%) |
| Average of GBM and Google | 11.2% (8.8% to 13.0%) | 18.1% (15.5% to 20.7%) | 32.5% (28.9% to 35.4%) |
| The product's past return rate | 8.6% (7.8% to 9.7%) | 16.9% (15.3% to 18.3%) | 30.0% (27.5% to 32.6%) |
| True odds (the ceiling) | 14.3% (13.3% to 15.2%) | 26.2% (24.6% to 27.7%) | 45.4% (43.3% to 47.4%) |

## Twins: 147 pairs, 120 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 120 | All pairs, 147 | The other customer told something that is no problem with this product, 68 | The other customer told only of something that is over, and said so (few), 27 | The other customer told only of somebody else's problem (few), 25 | The other customer told nothing on the subject (few), 27 |
|---|---|---|---|---|---|---|
| Regression | 55.8% (46.7% to 64.4%) | 52.4% (44.2% to 60.5%) | 55.9% (44.1% to 67.7%) | 66.7% (47.8% to 85.2%) | 44.0% (26.7% to 62.9%) | 37.0% (18.5% to 55.8%) |
| GBM | 76.7% (68.3% to 84.2%) | 70.1% (62.2% to 77.5%) | 73.5% (62.0% to 83.8%) | 85.2% (67.5% to 96.3%) | 76.0% (56.0% to 92.0%) | 40.7% (22.2% to 59.3%) |
| Google | 86.7% (79.4% to 92.5%) | 85.7% (79.1% to 91.2%) | 80.9% (70.0% to 89.7%) | 96.3% (81.7% to 100.0%) | 92.0% (75.0% to 100.0%) | 81.5% (63.3% to 96.3%) |
| GBM + Google | 65.8% (56.7% to 73.7%) | 59.9% (51.8% to 68.0%) | 63.2% (51.4% to 75.0%) | 77.8% (59.2% to 92.6%) | 60.0% (40.0% to 80.0%) | 33.3% (14.8% to 52.2%) |
| GBM, same formula without Google | 76.7% (68.3% to 84.2%) | 70.1% (62.2% to 77.5%) | 73.5% (62.0% to 83.8%) | 85.2% (67.5% to 96.3%) | 76.0% (56.0% to 92.0%) | 40.7% (22.2% to 59.3%) |
| GBM, tables only | 58.3% (49.4% to 66.8%) | 53.1% (44.9% to 61.2%) | 55.9% (42.6% to 67.7%) | 66.7% (47.8% to 85.2%) | 56.0% (36.0% to 76.0%) | 29.6% (14.8% to 48.5%) |
| GBM told the facts by hand | 93.3% (87.4% to 97.5%) | 91.2% (85.5% to 95.2%) | 97.1% (89.9% to 100.0%) | 81.5% (63.3% to 96.3%) | 96.0% (80.5% to 100.0%) | 81.5% (63.3% to 92.7%) |
| Google, tables only | 60.8% (51.7% to 69.2%) | 55.8% (47.6% to 63.9%) | 52.9% (41.2% to 64.7%) | 81.5% (63.3% to 96.3%) | 60.0% (40.0% to 80.0%) | 33.3% (18.5% to 52.2%) |
| Average of GBM and Google | 90.0% (83.3% to 95.0%) | 87.1% (80.7% to 92.5%) | 83.8% (73.3% to 92.7%) | 96.3% (81.7% to 100.0%) | 100.0% (86.7% to 100.0%) | 74.1% (55.3% to 88.9%) |
| The product's past return rate | 50.0% (41.2% to 58.8%) | 50.0% (42.0% to 58.0%) | 50.0% (38.4% to 61.6%) | 50.0% (32.4% to 67.7%) | 50.0% (31.8% to 68.2%) | 50.0% (32.4% to 67.7%) |
| True odds (the ceiling) | 96.7% (91.7% to 99.2%) | 96.6% (92.3% to 99.3%) | 95.6% (87.8% to 100.0%) | 100.0% (87.5% to 100.0%) | 96.0% (80.5% to 100.0%) | 96.3% (81.7% to 100.0%) |
| Google, no photos | 83.3% (75.6% to 89.2%) | 79.6% (72.4% to 86.4%) | 75.0% (63.6% to 83.8%) | 96.3% (81.7% to 100.0%) | 92.0% (75.0% to 100.0%) | 63.0% (44.2% to 81.5%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.4% (41.6% to 59.2%) | 50.3% (42.4% to 58.3%) |
| More returns refused | 49.6% (40.8% to 58.4%) | 49.7% (41.7% to 57.6%) |
| More text by the customer, clearly above 50% | 59.2% (50.2% to 67.5%) | 56.1% (48.0% to 63.9%) |
| More conversations | 51.7% (42.8% to 60.4%) | 50.7% (42.7% to 58.6%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 33 | 0.80 (0.55 to 0.93) | 0.83 (0.61 to 0.93) | 0.46 (0.12 to 0.71) | 0.81 (0.56 to 0.93) |
| Runs into something told in words only (few) | 28 | 0.79 (0.52 to 0.95) | 0.81 (0.56 to 0.94) | 0.36 (-0.05 to 0.67) | 0.79 (0.51 to 0.93) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 4 | 1.00 | 1.00 | 1.00 | 1.00 |
| Runs into something never told | 43 | 0.66 (0.43 to 0.82) | 0.67 (0.42 to 0.83) | 0.64 (0.38 to 0.82) | 0.67 (0.42 to 0.83) |
| Runs into nothing | 1,665 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.85 (0.83 to 0.86) |
| False lead: told, but said to be over, or no problem here | 148 | 0.87 (0.80 to 0.92) | 0.86 (0.79 to 0.91) | 0.76 (0.66 to 0.83) | 0.85 (0.78 to 0.91) |
| Last contact by email | 617 | 0.84 (0.81 to 0.86) | 0.85 (0.83 to 0.88) | 0.78 (0.75 to 0.81) | 0.85 (0.83 to 0.87) |
| Last contact by chat | 445 | 0.79 (0.75 to 0.83) | 0.81 (0.77 to 0.84) | 0.73 (0.68 to 0.77) | 0.80 (0.76 to 0.84) |
| Last contact by phone | 679 | 0.85 (0.82 to 0.87) | 0.86 (0.84 to 0.88) | 0.78 (0.74 to 0.81) | 0.86 (0.84 to 0.88) |
| 1 conversation | 284 | 0.76 (0.71 to 0.81) | 0.78 (0.73 to 0.83) | 0.75 (0.69 to 0.80) | 0.78 (0.74 to 0.83) |
| 2 or 3 conversations | 503 | 0.85 (0.82 to 0.87) | 0.85 (0.82 to 0.88) | 0.79 (0.75 to 0.83) | 0.85 (0.82 to 0.88) |
| 4 to 7 conversations | 488 | 0.82 (0.78 to 0.85) | 0.84 (0.81 to 0.87) | 0.75 (0.70 to 0.79) | 0.84 (0.81 to 0.87) |
| 8 or more conversations | 466 | 0.87 (0.84 to 0.89) | 0.88 (0.85 to 0.90) | 0.78 (0.73 to 0.81) | 0.87 (0.84 to 0.90) |
| Was denied a return before | 321 | 0.84 (0.80 to 0.88) | 0.85 (0.81 to 0.88) | 0.74 (0.67 to 0.79) | 0.85 (0.81 to 0.88) |
| Told the shop a fact while being denied a return (few) | 2 | -1.00 | 1.00 | 1.00 | -1.00 |
| Never denied a return | 1,420 | 0.83 (0.81 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.75 to 0.80) | 0.84 (0.82 to 0.86) |
| Had an approved return that was never sent | 353 | 0.82 (0.77 to 0.86) | 0.84 (0.80 to 0.88) | 0.78 (0.73 to 0.82) | 0.84 (0.80 to 0.88) |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent | 1,388 | 0.83 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.74 to 0.79) | 0.84 (0.83 to 0.86) |
| Customer for less than a year | 231 | 0.77 (0.69 to 0.82) | 0.79 (0.72 to 0.84) | 0.70 (0.62 to 0.76) | 0.78 (0.72 to 0.83) |
| Customer for a year or more | 1,510 | 0.84 (0.82 to 0.86) | 0.85 (0.84 to 0.87) | 0.78 (0.75 to 0.80) | 0.85 (0.83 to 0.87) |
| On sale for less than 3 months | 112 | 0.80 (0.71 to 0.86) | 0.82 (0.74 to 0.88) | 0.68 (0.56 to 0.78) | 0.82 (0.74 to 0.88) |
| On sale for 3 months or more | 1,629 | 0.83 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.83 to 0.86) |
| No photo in any conversation | 1,084 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.73 to 0.79) | 0.83 (0.81 to 0.85) |
| At least one photo | 657 | 0.85 (0.82 to 0.87) | 0.86 (0.84 to 0.88) | 0.78 (0.75 to 0.81) | 0.86 (0.84 to 0.88) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 131 | 77.9% (70.0% to 85.5%) | 105 | 90.5% (83.4% to 95.2%) | 81.0% (72.4% to 87.6%) |
| told by photo only | 39 | 38.5% (23.1% to 54.1%) | 38 | 73.7% (58.0% to 86.8%) | 42.1% (26.3% to 57.9%) |
| told in words and by photo (few) | 8 | 50.0% | 4 | 75.0% | 50.0% |
| never told | 41 | 2.4% (0.0% to 12.6%) | 0 | - | - |
| told less than 3 months ago (few) | 11 | 72.7% (43.4% to 91.1%) | 2 | 100.0% | 50.0% |
| told 3 to 12 months ago | 42 | 69.0% (54.0% to 81.0%) | 35 | 88.6% (74.1% to 97.1%) | 60.0% (42.9% to 77.1%) |
| told 1 to 2 years ago | 35 | 65.7% (49.1% to 80.0%) | 30 | 83.3% (66.4% to 96.7%) | 86.7% (70.3% to 96.7%) |
| told more than 2 years ago | 90 | 67.8% (57.6% to 76.7%) | 80 | 85.0% (75.6% to 92.5%) | 68.8% (57.9% to 77.8%) |
| told by email | 72 | 70.8% (59.5% to 80.6%) | 61 | 86.9% (76.2% to 95.1%) | 68.8% (56.4% to 80.3%) |
| told by chat | 49 | 59.2% (44.9% to 73.5%) | 40 | 77.5% (62.5% to 90.0%) | 57.5% (42.2% to 72.5%) |
| told by phone | 57 | 71.9% (59.2% to 82.5%) | 46 | 91.3% (79.7% to 97.8%) | 82.6% (69.3% to 93.5%) |
| told no fact while being denied a return | 174 | 67.8% (60.6% to 74.7%) | 143 | 86.0% (79.4% to 91.6%) | 69.9% (62.0% to 76.9%) |
| told a fact while being denied a return (few) | 4 | 75.0% | 4 | 75.0% | 75.0% |
| told no fact about a return approved but never sent | 177 | 67.8% (60.6% to 74.6%) | 146 | 85.6% (79.0% to 90.4%) | 69.9% (62.0% to 76.7%) |
| told a fact about a return approved but never sent (few) | 1 | 100.0% | 1 | 100.0% | 100.0% |
| 1 conversation (few) | 29 | 69.0% (50.8% to 82.8%) | 25 | 84.0% (65.3% to 96.0%) | 72.0% (52.0% to 88.0%) |
| 2 or 3 conversations | 50 | 72.0% (58.0% to 84.0%) | 43 | 79.1% (64.8% to 90.7%) | 67.4% (52.5% to 81.4%) |
| 4 to 7 conversations | 58 | 65.5% (51.7% to 77.6%) | 51 | 88.2% (76.6% to 96.1%) | 80.4% (67.5% to 90.2%) |
| 8 or more conversations | 41 | 65.8% (50.5% to 78.4%) | 28 | 92.9% (77.3% to 100.0%) | 53.6% (35.7% to 71.4%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 14 | 42.9% (14.3% to 71.4%) | 11 | 81.8% (52.3% to 100.0%) | 63.6% (27.3% to 90.9%) | 9 | 0.0% |
| iphone_home (few) | 13 | 84.6% (57.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 100.0% (74.1% to 100.0%) | 15 | 0.0% (0.0% to 20.4%) |
| petite (few) | 13 | 46.2% (15.4% to 70.9%) | 10 | 80.0% (49.0% to 100.0%) | 70.0% (39.7% to 100.0%) | 13 | 0.0% (0.0% to 22.8%) |
| wide_feet (few) | 10 | 100.0% (72.2% to 100.0%) | 6 | 100.0% | 83.3% | 7 | 14.3% |
| no_apps (few) | 9 | 100.0% | 9 | 100.0% | 88.9% | 4 | 0.0% |
| orders_to_compare (few) | 9 | 0.0% | 6 | 100.0% | 83.3% | 26 | 0.0% (0.0% to 13.8%) |
| hates_assembly (few) | 8 | 50.0% | 7 | 71.4% | 57.1% | 1 | 0.0% |
| android_home (few) | 6 | 100.0% | 5 | 100.0% | 100.0% | 12 | 0.0% (0.0% to 24.2%) |
| helps_parent (few) | 6 | 16.7% | 5 | 60.0% | 40.0% | 9 | 0.0% |
| low_sugar (few) | 6 | 66.7% | 3 | 100.0% | 66.7% | 3 | 0.0% |
| sleeps_hot (few) | 6 | 100.0% | 5 | 100.0% | 100.0% | 3 | 33.3% |
| tiny_counter (few) | 6 | 83.3% | 6 | 83.3% | 50.0% | 9 | 0.0% |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 4 | 0.0% |
| induction_hob (few) | 5 | 100.0% | 5 | 100.0% | 80.0% | 5 | 0.0% |
| partner_vetoes (few) | 5 | 80.0% | 4 | 100.0% | 50.0% | 10 | 0.0% |
| wool_itch (few) | 5 | 100.0% | 4 | 75.0% | 50.0% | 14 | 0.0% (0.0% to 21.5%) |
| nickel_allergy (few) | 4 | 100.0% | 4 | 75.0% | 25.0% | 3 | 0.0% |
| no_plastic_food (few) | 4 | 100.0% | 4 | 100.0% | 75.0% | 3 | 0.0% |
| one_event (few) | 4 | 0.0% | 4 | 75.0% | 50.0% | 3 | 0.0% |
| small_hands (few) | 4 | 75.0% | 4 | 50.0% | 50.0% | 2 | 0.0% |
| vegan (few) | 4 | 100.0% | 1 | 100.0% | 100.0% | 9 | 0.0% |
| between_sizes (few) | 3 | 66.7% | 2 | 50.0% | 50.0% | 14 | 0.0% (0.0% to 22.8%) |
| hates_synthetics (few) | 3 | 33.3% | 3 | 100.0% | 66.7% | 21 | 9.5% (0.0% to 29.0%) |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 5 | 0.0% |
| no_drilling (few) | 3 | 100.0% | 3 | 100.0% | 33.3% | 5 | 0.0% |
| no_outdoor_space (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| back_injury (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| fragrance_sensitive (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 6 | 0.0% |
| gluten_free (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| heavy_chewer (few) | 2 | 50.0% | 2 | 100.0% | 50.0% | 5 | 0.0% |
| low_vision (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 3 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 6 | 0.0% |
| narrow_stairs (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 1 | 100.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| picky_cat (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 4 | 0.0% |
| small_apartment (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 6 | 16.7% |
| weak_wifi (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| no_caffeine (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 1,672 | 31 | 0.954 (0.907 to 0.988) | 64.5% (46.9% to 80.7%) | 0.9% (0.5% to 1.5%) |
| twins | 294 | 147 | 0.910 (0.873 to 0.940) | 68.7% (60.8% to 76.2%) | 2.0% (0.0% to 5.8%) |

### What the photos add

Everyday orders with a photo in view, 655: ranking score 0.782 (0.748 to 0.810) with photos, 0.791 (0.757 to 0.819) without, difference -0.009 (-0.019 to -0.001).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 105 | 90.5% (83.4% to 95.2%) | 90.5% (83.4% to 95.2%) | +0.0 (-2.9 to +2.9) |
| told by photo only | 38 | 73.7% (58.0% to 86.8%) | 50.0% (34.2% to 65.8%) | +23.7 (+7.9 to +39.5) |
| told in words and by photo (few) | 4 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 52 | 27 | -0.09 (-0.30 to +0.12) | -0.02 (-0.17 to +0.13) | -0.10 (-0.24 to +0.05) |
| twins, over or somebody else's, against all others | 52 | 95 | -0.24 (-0.43 to -0.07) | -0.07 (-0.20 to +0.07) | -0.13 (-0.27 to +0.01) |
| twins, over | 27 | 27 | -0.11 (-0.39 to +0.15) | +0.01 (-0.19 to +0.21) | -0.10 (-0.28 to +0.08) |
| twins, somebody else's | 25 | 27 | -0.08 (-0.29 to +0.11) | -0.05 (-0.25 to +0.11) | -0.09 (-0.29 to +0.08) |
| twins, no problem with this product | 68 | 27 | +0.18 (-0.05 to +0.40) | +0.06 (-0.11 to +0.21) | +0.04 (-0.12 to +0.20) |
| everyday, any | 134 | 1466 | +0.06 (-0.05 to +0.18) | +0.02 (-0.07 to +0.11) | +0.02 (-0.08 to +0.12) |
| everyday, over | 2 | 1466 | -1.05 | -0.39 | -0.53 |
| everyday, no problem with this product | 132 | 1466 | +0.08 (-0.03 to +0.19) | +0.02 (-0.08 to +0.12) | +0.03 (-0.08 to +0.13) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 2,035 | 0 | 0 | 13,966,642 | 5,317 | 41,484 | 0.64 |
| test | tables | 2,036 | 0 | 0 | 8,412,974 | 3,294 | 24,889 | 0.48 |
| test | no_photos | 773 | 0 | 0 | 6,823,193 | 7,614 | 39,844 | 0.57 |
| past | messy | 1,002 | 0 | 0 | 4,230,551 | 3,145 | 27,149 | 0.52 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KNMDEAVBZR3 | Men's Polyester Suit Jacket and Pants Set | 34% | 37% | 50% | 29% | 77% | yes |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 24% | 71% | yes |
| Twins: told something that is no problem with this product | KDNTER7CX7V | Video Doorbell, 2K, Battery Powered | 11% | 9% | 19% | 9% | 3% | no |
| Twins: told only old news or somebody else's problem | KYWE6ETZ9VK | Tempered Glass Screen Protector, 3-Pack | 9% | 12% | 16% | 11% | 6% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 15% | 7% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 9% | 53% | yes |
| Everyday: runs into something a photo showed | KCJYYG6G93F | Plastic Food Container Set, 40 Pieces | 10% | 14% | 15% | 13% | 23% | no |
| Everyday: runs into something never told | KY8STPGFBB4 | Women's V-Neck Pullover Sweater | 27% | 25% | 30% | 22% | 44% | yes |
| Everyday: a false lead | K4JYC42MPBR | Men's Corduroy Overshirt | 15% | 16% | 12% | 15% | 10% | no |
| Everyday: runs into nothing and came back | KVQ5SVWJVFS | Kids' Insulated Winter Jacket | 13% | 13% | 18% | 13% | 13% | yes |
| Everyday: runs into nothing and was kept | KEMMN75DRX6 | Calming Chews for Dogs, 90 Count | 4% | 4% | 11% | 6% | 2% | no |
| All test orders: the customer told a fact while being denied a return | KP7K9TY22FN | Giant Breed Orthopedic Bed, 54 in | 18% | 23% | 21% | 16% | 28% | no |
