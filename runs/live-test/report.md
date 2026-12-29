# Report: live-test

> **PROVISIONAL: 4,325 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 2,178 of 9,410 past orders.**

Made 2026-12-29 20:54 UTC from 4,325 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.091 to -0.070), n = 3,696 of 2,247 customers<br>What M1 can show is limited: 77 of these orders (2.1% (1.6% to 2.6%)) run into something the customer had told. Knowing all of that perfectly adds 0.015 (0.010 to 0.020) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.079 (-0.089 to -0.068), n = 3,696 of 2,247 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.000 (-0.001 to +0.000), n = 3,696 of 2,247 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.000 (-0.007 to +0.006). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.033 to -0.017), n = 3,696 of 2,247 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | undecided, so far | Google, hard twins: right twins 84.4% (79.4% to 88.7%), n = 256<br>Google minus GBM, hard twins: right twins +5.1 (-0.8 to +11.0) points, n = 256<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 57.0%).<br>Hard pairs whose other customer told of something harmless here, 162: Google 81.5% (74.8% to 87.0%), GBM 77.8% (70.8% to 84.0%).<br>Hard pairs whose other customer told of something over, and said so, 46: Google 95.7% (85.5% to 100.0%), GBM 82.6% (69.3% to 93.5%).<br>Of these, an agent answered that it does not stand in the way (few), 28: Google 92.9% (77.3% to 100.0%), GBM 75.0% (56.6% to 89.3%).<br>Of these, an agent did not answer that it does not stand in the way (few), 18: Google 100.0% (82.4% to 100.0%), GBM 94.4% (74.2% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 48: Google 83.3% (70.4% to 93.8%), GBM 81.2% (68.1% to 91.7%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (2.9 to 3.8) points, n = 3,696 of 2,247 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+2.9 to +3.8) points, n = 3,696 of 2,247 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 73.8% (58.9% to 85.7%), n = 42<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 64.3% (49.2% to 78.6%), n = 42<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +9.5 (-1.6 to +21.4) points, n = 42<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 42 pairs: 73.8% (58.9% to 85.7%) with photos, 64.3% (49.2% to 78.6%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 23 pairs (few) remain without the 19 in which a customer's words describe another view than the picture: 69.6% (49.1% to 87.0%) with photos, 60.9% (40.8% to 78.3%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 48 hard pairs told by photo only: 77.1% (63.5% to 89.6%) with photos, 68.8% (54.7% to 81.2%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 56.2% (42.3% to 69.3%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.074 (-0.243 to 0.094), n = 58 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.003 (-0.000 to +0.005), n = 3,696 of 2,247 customers<br>The gain is too small to matter. |

## Everyday orders: 3,696, of 2,247 customers

Orders of one customer are alike, so they tell as much as 2,860 independent orders would about the true odds, and as 3,646 about what came back.

14.1% (13.0% to 15.2%) came back. Saying that of every order would give a log loss of 0.408 (0.388 to 0.427).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.831 (0.818 to 0.844) | 0.749 (0.726 to 0.770) | 0.357 (0.338 to 0.375) | 0.4 (0.3 to 0.8) | +0.3 (-0.1 to +0.7) |
| GBM | 0.843 (0.832 to 0.855) | 0.752 (0.729 to 0.773) | 0.356 (0.337 to 0.374) | 0.4 (0.3 to 0.8) | +0.2 (-0.2 to +0.5) |
| Google | 0.762 (0.746 to 0.778) | 0.726 (0.703 to 0.748) | 0.376 (0.358 to 0.394) | 3.4 (2.9 to 3.8) | +3.4 (+2.9 to +3.8) |
| GBM + Google | 0.843 (0.831 to 0.854) | 0.752 (0.729 to 0.772) | 0.358 (0.338 to 0.377) | 1.4 (1.1 to 1.8) | -1.4 (-1.8 to -1.1) |
| GBM, same formula without Google | 0.843 (0.832 to 0.855) | 0.752 (0.729 to 0.773) | 0.357 (0.338 to 0.377) | 1.4 (1.0 to 1.8) | -1.4 (-1.8 to -1.0) |
| GBM, tables only | 0.841 (0.829 to 0.852) | 0.748 (0.725 to 0.769) | 0.358 (0.339 to 0.376) | 0.3 (0.3 to 0.8) | +0.3 (-0.1 to +0.6) |
| GBM told the facts by hand | 0.846 (0.834 to 0.858) | 0.757 (0.733 to 0.777) | 0.353 (0.335 to 0.371) | 0.4 (0.3 to 0.8) | +0.2 (-0.2 to +0.5) |
| Google, tables only | 0.787 (0.773 to 0.801) | 0.732 (0.709 to 0.754) | 0.366 (0.348 to 0.385) | 1.2 (0.9 to 1.7) | +1.1 (+0.6 to +1.5) |
| Average of GBM and Google | 0.819 (0.806 to 0.832) | 0.743 (0.720 to 0.765) | 0.361 (0.343 to 0.378) | 1.8 (1.3 to 2.2) | +1.8 (+1.3 to +2.2) |
| The product's past return rate | 0.773 (0.757 to 0.787) | 0.726 (0.703 to 0.749) | 0.367 (0.349 to 0.387) | 0.3 (0.2 to 0.8) | +0.1 (-0.3 to +0.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.808 (0.786 to 0.828) | 0.319 (0.299 to 0.338) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.012 (-0.016 to -0.008) | -0.003 (-0.007 to +0.002) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.069 (+0.058 to +0.080) | +0.023 (+0.011 to +0.034) | -0.019 (-0.026 to -0.012) |
| Regression minus GBM + Google | -0.011 (-0.016 to -0.008) | -0.003 (-0.007 to +0.002) | -0.001 (-0.004 to +0.002) |
| GBM minus Google | +0.081 (+0.070 to +0.091) | +0.026 (+0.015 to +0.036) | -0.020 (-0.027 to -0.014) |
| GBM minus GBM + Google | +0.000 (-0.000 to +0.001) | +0.000 (-0.001 to +0.001) | -0.002 (-0.004 to -0.000) |
| Google minus GBM + Google | -0.081 (-0.091 to -0.070) | -0.026 (-0.036 to -0.015) | +0.018 (+0.011 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (14.7% to 16.9%) | 28.4% (27.0% to 29.9%) | 46.5% (44.9% to 48.2%) |
| GBM | 16.4% (15.2% to 17.6%) | 28.9% (27.4% to 30.3%) | 47.5% (45.9% to 49.1%) |
| Google | 13.9% (12.8% to 15.2%) | 26.2% (24.6% to 27.7%) | 43.8% (42.1% to 45.6%) |
| GBM + Google | 16.3% (15.2% to 17.4%) | 29.0% (27.4% to 30.4%) | 47.7% (46.0% to 49.2%) |
| GBM, same formula without Google | 16.4% (15.2% to 17.6%) | 28.9% (27.4% to 30.3%) | 47.5% (45.9% to 49.1%) |
| GBM, tables only | 16.2% (14.9% to 17.2%) | 28.3% (26.9% to 29.8%) | 46.9% (45.4% to 48.6%) |
| GBM told the facts by hand | 17.0% (15.7% to 18.1%) | 29.0% (27.7% to 30.6%) | 47.7% (46.2% to 49.4%) |
| Google, tables only | 15.0% (13.7% to 16.2%) | 26.4% (24.9% to 28.1%) | 44.4% (42.8% to 46.2%) |
| Average of GBM and Google | 15.8% (14.5% to 16.9%) | 27.4% (26.1% to 28.9%) | 46.2% (44.7% to 48.1%) |
| The product's past return rate | 13.4% (12.2% to 14.8%) | 24.4% (22.8% to 25.9%) | 43.1% (41.2% to 44.6%) |
| True odds (the ceiling) | 25.3% (24.5% to 26.0%) | 39.5% (38.4% to 40.6%) | 57.1% (56.0% to 58.2%) |

## Twin orders: 629, of 629 customers

27.8% (24.6% to 31.1%) came back. Saying that of every order would give a log loss of 0.591 (0.561 to 0.623).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.545 (0.494 to 0.593) | 0.622 (0.577 to 0.666) | 0.619 (0.566 to 0.675) | 8.5 (7.6 to 9.4) | -8.5 (-9.3 to -7.6) |
| GBM | 0.669 (0.628 to 0.707) | 0.655 (0.609 to 0.701) | 0.589 (0.538 to 0.642) | 7.1 (6.2 to 8.0) | -7.1 (-8.0 to -6.2) |
| Google | 0.612 (0.563 to 0.655) | 0.653 (0.608 to 0.698) | 0.641 (0.595 to 0.689) | 9.9 (8.6 to 11.8) | +9.3 (+7.5 to +11.2) |
| GBM + Google | 0.680 (0.640 to 0.717) | 0.658 (0.612 to 0.703) | 0.600 (0.547 to 0.657) | 9.0 (8.2 to 9.9) | -9.0 (-9.9 to -8.2) |
| GBM, same formula without Google | 0.669 (0.628 to 0.707) | 0.655 (0.609 to 0.701) | 0.604 (0.550 to 0.661) | 9.2 (8.4 to 10.1) | -9.2 (-10.1 to -8.4) |
| GBM, tables only | 0.546 (0.494 to 0.594) | 0.615 (0.568 to 0.659) | 0.625 (0.570 to 0.683) | 9.0 (8.2 to 9.9) | -9.0 (-9.9 to -8.2) |
| GBM told the facts by hand | 0.795 (0.766 to 0.821) | 0.702 (0.656 to 0.748) | 0.541 (0.500 to 0.588) | 2.1 (1.3 to 3.1) | -1.8 (-2.8 to -0.9) |
| Google, tables only | 0.542 (0.487 to 0.590) | 0.624 (0.578 to 0.669) | 0.615 (0.562 to 0.671) | 7.1 (6.2 to 8.2) | -6.6 (-7.5 to -5.6) |
| Average of GBM and Google | 0.674 (0.632 to 0.712) | 0.669 (0.624 to 0.715) | 0.560 (0.520 to 0.603) | 3.4 (2.5 to 4.6) | +1.1 (-0.1 to +2.3) |
| The product's past return rate | 0.495 (0.438 to 0.543) | 0.596 (0.552 to 0.639) | 0.633 (0.578 to 0.691) | 9.0 (8.2 to 9.9) | -9.0 (-9.9 to -8.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.787 (0.747 to 0.826) | 0.484 (0.443 to 0.530) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.124 (-0.150 to -0.101) | -0.033 (-0.054 to -0.014) | +0.030 (+0.019 to +0.042) |
| Regression minus Google | -0.067 (-0.128 to -0.007) | -0.031 (-0.081 to +0.017) | -0.022 (-0.082 to +0.036) |
| Regression minus GBM + Google | -0.135 (-0.163 to -0.110) | -0.036 (-0.058 to -0.016) | +0.019 (+0.009 to +0.029) |
| GBM minus Google | +0.058 (+0.007 to +0.110) | +0.002 (-0.042 to +0.047) | -0.052 (-0.108 to +0.000) |
| GBM minus GBM + Google | -0.011 (-0.015 to -0.005) | -0.003 (-0.006 to +0.001) | -0.011 (-0.016 to -0.007) |
| Google minus GBM + Google | -0.068 (-0.120 to -0.018) | -0.005 (-0.049 to +0.038) | +0.041 (-0.013 to +0.099) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.6% (8.3% to 10.6%) | 18.8% (16.8% to 20.5%) | 31.5% (29.3% to 33.7%) |
| GBM | 10.3% (9.3% to 11.5%) | 20.6% (18.3% to 22.3%) | 35.9% (33.3% to 38.1%) |
| Google | 7.6% (6.3% to 8.8%) | 16.3% (14.3% to 18.1%) | 29.7% (27.3% to 32.4%) |
| GBM + Google | 10.8% (9.6% to 11.9%) | 20.3% (18.4% to 22.0%) | 36.3% (33.7% to 38.1%) |
| GBM, same formula without Google | 10.3% (9.3% to 11.5%) | 20.6% (18.3% to 22.3%) | 35.9% (33.3% to 38.1%) |
| GBM, tables only | 9.1% (8.0% to 10.6%) | 18.5% (16.3% to 20.3%) | 31.8% (29.7% to 34.3%) |
| GBM told the facts by hand | 11.4% (10.2% to 12.5%) | 22.6% (21.1% to 24.1%) | 39.0% (37.0% to 41.1%) |
| Google, tables only | 8.2% (6.9% to 9.9%) | 17.4% (15.4% to 19.3%) | 33.3% (30.8% to 35.4%) |
| Average of GBM and Google | 11.6% (10.2% to 12.4%) | 19.4% (17.6% to 21.1%) | 32.9% (30.7% to 35.3%) |
| The product's past return rate | 9.1% (8.2% to 9.9%) | 16.7% (15.1% to 18.0%) | 30.5% (28.3% to 32.1%) |
| True odds (the ceiling) | 14.6% (13.9% to 15.3%) | 26.6% (25.5% to 27.7%) | 46.2% (44.6% to 47.8%) |

## Twins: 314 pairs, 256 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 256 | All pairs, 314 | The other customer told something that is no problem with this product, 162 | The other customer told only of something that is over, and said so, 46 | The other customer told only of somebody else's problem, 48 | The other customer told nothing on the subject, 58 |
|---|---|---|---|---|---|---|
| Regression | 55.9% (49.7% to 62.1%) | 53.5% (48.0% to 58.9%) | 56.2% (48.1% to 63.6%) | 63.0% (47.8% to 78.3%) | 47.9% (33.3% to 62.5%) | 43.1% (29.3% to 56.9%) |
| GBM | 79.3% (73.9% to 84.0%) | 74.5% (69.4% to 79.3%) | 77.8% (70.4% to 84.0%) | 82.6% (69.3% to 93.5%) | 81.2% (68.1% to 91.7%) | 53.4% (39.7% to 65.7%) |
| Google | 84.4% (79.4% to 88.7%) | 83.4% (78.9% to 87.3%) | 81.5% (74.8% to 87.0%) | 95.7% (85.5% to 100.0%) | 83.3% (70.4% to 93.8%) | 79.3% (67.2% to 89.7%) |
| GBM + Google | 83.6% (78.6% to 87.9%) | 79.6% (74.8% to 83.8%) | 82.1% (75.3% to 87.6%) | 82.6% (69.3% to 93.5%) | 89.6% (77.8% to 97.9%) | 62.1% (49.2% to 74.1%) |
| GBM, same formula without Google | 79.3% (73.9% to 84.0%) | 74.5% (69.4% to 79.3%) | 77.8% (70.4% to 84.0%) | 82.6% (69.3% to 93.5%) | 81.2% (68.1% to 91.7%) | 53.4% (39.7% to 65.7%) |
| GBM, tables only | 57.0% (50.9% to 62.9%) | 53.2% (47.4% to 58.6%) | 55.6% (47.5% to 63.0%) | 63.0% (48.6% to 76.1%) | 56.2% (41.7% to 70.8%) | 36.2% (24.1% to 49.1%) |
| GBM told the facts by hand | 94.9% (91.5% to 97.3%) | 93.6% (90.4% to 96.2%) | 98.8% (95.6% to 100.0%) | 78.3% (64.4% to 91.3%) | 97.9% (89.1% to 100.0%) | 87.9% (77.1% to 94.9%) |
| Google, tables only | 59.8% (53.7% to 65.6%) | 55.4% (49.7% to 60.8%) | 54.9% (47.2% to 62.4%) | 73.9% (59.7% to 87.0%) | 62.5% (48.4% to 77.1%) | 36.2% (24.1% to 50.0%) |
| Average of GBM and Google | 86.3% (81.6% to 90.2%) | 84.7% (80.3% to 88.5%) | 84.0% (77.5% to 88.9%) | 93.5% (82.5% to 100.0%) | 87.5% (75.3% to 95.8%) | 77.6% (65.3% to 87.9%) |
| The product's past return rate | 50.0% (43.9% to 56.1%) | 50.0% (44.5% to 55.5%) | 50.0% (42.4% to 57.6%) | 50.0% (36.1% to 63.9%) | 50.0% (36.4% to 63.6%) | 50.0% (37.5% to 62.5%) |
| True odds (the ceiling) | 97.3% (94.5% to 98.8%) | 97.5% (95.0% to 99.0%) | 97.5% (93.8% to 99.4%) | 100.0% (92.3% to 100.0%) | 93.8% (83.2% to 100.0%) | 98.3% (90.9% to 100.0%) |
| Google, no photos | 82.8% (77.7% to 87.1%) | 80.6% (75.8% to 84.7%) | 78.4% (71.4% to 84.0%) | 95.7% (85.5% to 100.0%) | 85.4% (72.8% to 93.8%) | 70.7% (58.0% to 81.1%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (44.1% to 56.3%) | 50.3% (44.8% to 55.8%) |
| More returns refused | 49.8% (43.7% to 55.9%) | 49.8% (44.4% to 55.3%) |
| More text by the customer, clearly above 50% | 57.0% (50.9% to 62.9%) | 54.9% (49.2% to 60.5%) |
| More conversations | 54.3% (48.2% to 60.3%) | 52.2% (46.7% to 57.7%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 77 | 0.72 (0.56 to 0.83) | 0.75 (0.61 to 0.85) | 0.45 (0.21 to 0.63) | 0.76 (0.62 to 0.85) |
| Runs into something told in words only | 65 | 0.72 (0.55 to 0.84) | 0.75 (0.59 to 0.85) | 0.39 (0.13 to 0.59) | 0.75 (0.60 to 0.86) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 11 | 0.66 (0.08 to 0.94) | 0.75 (0.16 to 0.98) | 0.70 (0.06 to 0.97) | 0.72 (0.04 to 0.99) |
| Runs into something never told | 89 | 0.71 (0.55 to 0.81) | 0.71 (0.55 to 0.81) | 0.66 (0.51 to 0.78) | 0.71 (0.56 to 0.81) |
| Runs into nothing | 3,530 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 318 | 0.87 (0.83 to 0.90) | 0.87 (0.82 to 0.90) | 0.74 (0.68 to 0.80) | 0.86 (0.82 to 0.90) |
| Last contact by email | 1,318 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.86) | 0.77 (0.74 to 0.79) | 0.84 (0.82 to 0.86) |
| Last contact by chat | 917 | 0.81 (0.78 to 0.84) | 0.82 (0.79 to 0.85) | 0.75 (0.71 to 0.78) | 0.82 (0.79 to 0.85) |
| Last contact by phone | 1,461 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.77 (0.74 to 0.79) | 0.86 (0.84 to 0.87) |
| 1 conversation | 626 | 0.78 (0.74 to 0.81) | 0.80 (0.76 to 0.83) | 0.75 (0.70 to 0.78) | 0.80 (0.76 to 0.83) |
| 2 or 3 conversations | 1,006 | 0.83 (0.81 to 0.86) | 0.84 (0.81 to 0.86) | 0.77 (0.74 to 0.80) | 0.84 (0.81 to 0.86) |
| 4 to 7 conversations | 1,033 | 0.82 (0.80 to 0.84) | 0.84 (0.82 to 0.86) | 0.75 (0.72 to 0.78) | 0.84 (0.82 to 0.86) |
| 8 or more conversations | 1,031 | 0.87 (0.85 to 0.89) | 0.88 (0.86 to 0.89) | 0.78 (0.75 to 0.81) | 0.88 (0.86 to 0.89) |
| Was denied a return before | 719 | 0.84 (0.81 to 0.87) | 0.85 (0.82 to 0.87) | 0.75 (0.71 to 0.79) | 0.85 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 12 | 0.90 (0.63 to 1.00) | 0.91 (0.59 to 0.99) | 0.81 (0.33 to 0.99) | 0.89 (0.58 to 0.99) |
| Never denied a return | 2,977 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.77 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 760 | 0.83 (0.80 to 0.86) | 0.85 (0.82 to 0.87) | 0.77 (0.74 to 0.81) | 0.85 (0.82 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 7 | 0.54 | 0.57 | 0.75 | 0.54 |
| No approved return left unsent | 2,936 | 0.83 (0.82 to 0.85) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.85) |
| Customer for less than a year | 453 | 0.76 (0.71 to 0.80) | 0.77 (0.72 to 0.81) | 0.69 (0.63 to 0.74) | 0.77 (0.72 to 0.81) |
| Customer for a year or more | 3,243 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.86) |
| On sale for less than 3 months | 221 | 0.75 (0.68 to 0.81) | 0.78 (0.72 to 0.83) | 0.65 (0.56 to 0.72) | 0.78 (0.72 to 0.83) |
| On sale for 3 months or more | 3,475 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.83 to 0.86) |
| No photo in any conversation | 2,289 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.83 (0.82 to 0.85) |
| At least one photo | 1,407 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.77 (0.74 to 0.79) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 296 | 75.7% (70.5% to 80.4%) | 237 | 86.9% (82.0% to 90.7%) | 82.7% (77.4% to 87.8%) |
| told by photo only | 70 | 37.1% (25.7% to 48.9%) | 69 | 72.5% (60.9% to 82.6%) | 46.4% (33.3% to 58.0%) |
| told in words and by photo (few) | 19 | 73.7% (50.8% to 90.0%) | 8 | 75.0% | 75.0% |
| never told | 85 | 2.4% (0.0% to 8.2%) | 0 | - | - |
| told less than 3 months ago | 32 | 65.6% (48.0% to 81.3%) | 12 | 100.0% (75.8% to 100.0%) | 75.0% (46.8% to 100.0%) |
| told 3 to 12 months ago | 85 | 72.9% (62.7% to 82.3%) | 69 | 88.4% (78.8% to 95.7%) | 69.6% (57.9% to 79.7%) |
| told 1 to 2 years ago | 90 | 68.9% (58.7% to 77.8%) | 74 | 82.4% (72.2% to 90.5%) | 86.5% (76.9% to 93.2%) |
| told more than 2 years ago | 178 | 66.8% (59.6% to 73.6%) | 159 | 80.5% (73.7% to 86.2%) | 71.1% (63.6% to 78.0%) |
| told by email | 152 | 64.5% (56.6% to 71.7%) | 128 | 81.2% (73.6% to 88.3%) | 71.9% (63.5% to 78.9%) |
| told by chat | 108 | 67.6% (58.2% to 76.4%) | 84 | 81.0% (71.3% to 88.1%) | 67.9% (57.3% to 78.6%) |
| told by phone | 125 | 74.4% (66.1% to 81.6%) | 102 | 88.2% (80.5% to 94.1%) | 83.3% (74.9% to 90.2%) |
| told no fact while being denied a return | 370 | 68.7% (63.7% to 73.3%) | 300 | 84.3% (79.8% to 88.3%) | 74.0% (68.7% to 78.7%) |
| told a fact while being denied a return (few) | 15 | 66.7% (41.7% to 86.7%) | 14 | 64.3% (35.7% to 85.7%) | 85.7% (60.1% to 100.0%) |
| told no fact about a return approved but never sent | 378 | 68.5% (63.7% to 73.2%) | 311 | 83.3% (78.7% to 87.5%) | 74.3% (68.8% to 79.1%) |
| told a fact about a return approved but never sent (few) | 7 | 71.4% | 3 | 100.0% | 100.0% |
| 1 conversation | 64 | 70.3% (58.2% to 81.2%) | 54 | 87.0% (75.6% to 94.5%) | 75.9% (63.0% to 87.0%) |
| 2 or 3 conversations | 124 | 72.6% (64.1% to 80.7%) | 112 | 81.2% (73.0% to 88.4%) | 72.3% (63.4% to 80.4%) |
| 4 to 7 conversations | 117 | 65.0% (56.0% to 73.0%) | 96 | 84.4% (75.8% to 90.6%) | 83.3% (74.6% to 90.6%) |
| 8 or more conversations | 80 | 66.2% (55.2% to 76.5%) | 52 | 82.7% (70.3% to 92.3%) | 61.5% (48.0% to 75.0%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 28 | 53.6% (35.7% to 75.0%) | 20 | 75.0% (53.1% to 90.0%) | 70.0% (48.1% to 90.0%) | 22 | 0.0% (0.0% to 16.1%) |
| orders_to_compare (few) | 27 | 3.7% (0.0% to 18.3%) | 15 | 73.3% (48.0% to 93.3%) | 80.0% (53.3% to 100.0%) | 63 | 1.6% (0.0% to 8.5%) |
| petite (few) | 27 | 48.1% (29.6% to 66.7%) | 20 | 80.0% (58.4% to 95.0%) | 65.0% (43.3% to 85.0%) | 32 | 6.2% (0.0% to 20.2%) |
| iphone_home (few) | 24 | 75.0% (55.1% to 91.7%) | 22 | 90.9% (72.2% to 100.0%) | 95.5% (78.2% to 100.0%) | 33 | 0.0% (0.0% to 10.4%) |
| hates_assembly (few) | 20 | 45.0% (25.0% to 65.8%) | 19 | 68.4% (46.0% to 89.5%) | 57.9% (36.3% to 79.0%) | 3 | 0.0% |
| no_apps (few) | 17 | 94.1% (73.0% to 100.0%) | 17 | 100.0% (81.6% to 100.0%) | 94.1% (73.0% to 100.0%) | 8 | 0.0% |
| android_home (few) | 16 | 87.5% (64.0% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 100.0% (78.5% to 100.0%) | 26 | 0.0% (0.0% to 12.9%) |
| wide_feet (few) | 16 | 100.0% (80.6% to 100.0%) | 12 | 83.3% (55.2% to 100.0%) | 75.0% (46.8% to 100.0%) | 17 | 5.9% (0.0% to 27.1%) |
| hates_synthetics (few) | 14 | 71.4% (44.6% to 92.9%) | 11 | 90.9% (62.3% to 100.0%) | 90.9% (62.3% to 100.0%) | 52 | 3.9% (0.0% to 13.1%) |
| low_sugar (few) | 14 | 85.7% (60.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 70.0% (39.7% to 100.0%) | 9 | 0.0% |
| wool_itch (few) | 14 | 100.0% (78.5% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 70.0% (39.7% to 100.0%) | 28 | 0.0% (0.0% to 12.1%) |
| helps_parent (few) | 12 | 8.3% (0.0% to 35.4%) | 10 | 50.0% (20.0% to 80.0%) | 50.0% (20.0% to 80.0%) | 19 | 0.0% (0.0% to 18.4%) |
| tiny_counter (few) | 12 | 75.0% (46.8% to 100.0%) | 12 | 75.0% (46.8% to 100.0%) | 58.3% (31.9% to 83.5%) | 16 | 0.0% (0.0% to 19.4%) |
| vegan (few) | 12 | 100.0% (75.8% to 100.0%) | 8 | 100.0% | 100.0% | 18 | 16.7% (0.0% to 39.2%) |
| no_drilling (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 13 | 0.0% (0.0% to 22.8%) |
| sleeps_hot (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 90.0% (59.6% to 100.0%) | 6 | 16.7% |
| induction_hob (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 66.7% | 11 | 0.0% (0.0% to 25.9%) |
| between_sizes (few) | 8 | 75.0% | 6 | 83.3% | 66.7% | 36 | 13.9% (2.9% to 28.7%) |
| big_dog (few) | 8 | 100.0% | 7 | 71.4% | 57.1% | 6 | 0.0% |
| nickel_allergy (few) | 8 | 100.0% | 6 | 83.3% | 50.0% | 6 | 0.0% |
| partner_vetoes (few) | 8 | 50.0% | 4 | 100.0% | 50.0% | 22 | 0.0% (0.0% to 16.1%) |
| small_hands (few) | 8 | 62.5% | 8 | 75.0% | 62.5% | 3 | 0.0% |
| no_plastic_food (few) | 7 | 100.0% | 7 | 100.0% | 85.7% | 5 | 0.0% |
| one_event (few) | 6 | 0.0% | 6 | 83.3% | 50.0% | 12 | 0.0% (0.0% to 25.9%) |
| gluten_free (few) | 5 | 100.0% | 4 | 100.0% | 75.0% | 10 | 0.0% (0.0% to 27.8%) |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 10 | 0.0% (0.0% to 27.8%) |
| no_outdoor_space (few) | 5 | 100.0% | 2 | 100.0% | 100.0% | 7 | 0.0% |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 7 | 0.0% |
| fragrance_sensitive (few) | 4 | 100.0% | 3 | 100.0% | 66.7% | 11 | 0.0% (0.0% to 27.8%) |
| heavy_chewer (few) | 4 | 75.0% | 4 | 100.0% | 25.0% | 6 | 16.7% |
| old_wiring (few) | 4 | 0.0% | 4 | 50.0% | 50.0% | 4 | 0.0% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 8 | 12.5% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 7 | 0.0% |
| picky_cat (few) | 3 | 66.7% | 3 | 66.7% | 100.0% | 7 | 14.3% |
| narrow_feet (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 12 | 0.0% (0.0% to 24.2%) |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 25.0% |
| weak_wifi (few) | 2 | 100.0% | 2 | 50.0% | 100.0% | 3 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| no_caffeine (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 4 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 7 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 3,530 | 71 | 0.955 (0.931 to 0.975) | 62.0% (50.0% to 73.9%) | 0.9% (0.7% to 1.3%) |
| twins | 629 | 314 | 0.918 (0.895 to 0.939) | 70.1% (64.8% to 74.9%) | 2.5% (0.9% to 4.9%) |

### What the photos add

Everyday orders with a photo in view, 1,406: ranking score 0.768 (0.741 to 0.792) with photos, 0.780 (0.754 to 0.802) without, difference -0.012 (-0.020 to -0.004).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 237 | 86.9% (82.0% to 91.1%) | 87.3% (82.5% to 91.6%) | -0.4 (-2.3 to +1.4) |
| told by photo only | 69 | 72.5% (60.9% to 82.6%) | 58.0% (46.2% to 69.6%) | +14.5 (+5.2 to +23.5) |
| told in words and by photo (few) | 8 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 94 | 58 | -0.07 (-0.24 to +0.10) | -0.04 (-0.18 to +0.09) | -0.09 (-0.22 to +0.05) |
| twins, over or somebody else's, against all others | 94 | 220 | -0.17 (-0.32 to -0.02) | -0.04 (-0.16 to +0.07) | -0.09 (-0.19 to +0.02) |
| twins, over | 46 | 58 | -0.17 (-0.36 to +0.03) | -0.03 (-0.16 to +0.11) | -0.11 (-0.23 to +0.02) |
| twins, somebody else's | 48 | 58 | +0.02 (-0.18 to +0.23) | -0.05 (-0.22 to +0.12) | -0.06 (-0.23 to +0.11) |
| twins, no problem with this product | 162 | 58 | +0.13 (-0.04 to +0.29) | +0.00 (-0.13 to +0.13) | -0.00 (-0.14 to +0.13) |
| everyday, any | 297 | 3077 | +0.07 (-0.02 to +0.15) | +0.02 (-0.05 to +0.08) | +0.01 (-0.06 to +0.08) |
| everyday, over | 9 | 3077 | -0.11 (-0.49 to +0.40) | +0.21 (-0.07 to +0.54) | +0.09 (-0.17 to +0.42) |
| everyday, no problem with this product | 290 | 3077 | +0.08 (-0.01 to +0.17) | +0.01 (-0.06 to +0.08) | +0.01 (-0.06 to +0.08) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 4,328 | 0 | 0 | 30,063,395 | 5,255 | 41,484 | 0.63 |
| test | tables | 4,328 | 0 | 0 | 18,059,965 | 3,276 | 24,889 | 0.48 |
| test | no_photos | 1,657 | 0 | 0 | 15,072,195 | 7,853 | 39,844 | 0.58 |
| past | messy | 2,178 | 0 | 0 | 9,254,965 | 3,178 | 27,240 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KX2N3MZ8DCD | Fleece Blanket, Full/Queen | 16% | 12% | 51% | 11% | 39% | no |
| Twins: told by photo only | KC6MJ8KWT9E | Balloon Garland Kit, 110 Pieces | 21% | 24% | 31% | 20% | 59% | no |
| Twins: told something that is no problem with this product | KBT6XSVGKGM | Indoor Herb Garden Kit with Grow Light | 27% | 25% | 22% | 22% | 23% | no |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 15% | 26% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 16% | 7% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 10% | 53% | yes |
| Everyday: runs into something a photo showed | KCP9WZ9Y36A | Women's Single-Breasted Blazer | 28% | 29% | 36% | 24% | 40% | yes |
| Everyday: runs into something never told | KY8STPGFBB4 | Women's V-Neck Pullover Sweater | 27% | 25% | 30% | 21% | 44% | yes |
| Everyday: a false lead | KCXY3QZBRX2 | Universal Phone Grip and Stand | 13% | 11% | 12% | 10% | 8% | no |
| Everyday: runs into nothing and came back | K3YF4F74NBV | Women's Half-Zip Fleece Pullover | 36% | 34% | 20% | 32% | 22% | yes |
| Everyday: runs into nothing and was kept | KJXMC8Q36R4 | Home Tool Kit, 148 Pieces | 10% | 10% | 11% | 9% | 12% | no |
| All test orders: the customer told a fact while being denied a return | KQXB96J62N4 | Collagen Peptides, Unflavored, 20 oz | 3% | 5% | 17% | 5% | 6% | no |
