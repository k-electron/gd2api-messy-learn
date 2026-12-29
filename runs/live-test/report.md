# Report: live-test

> **PROVISIONAL: 1,613 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 783 of 9,410 past orders.**

Made 2026-12-29 03:23 UTC from 1,613 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.080 (-0.097 to -0.062), n = 1,386 of 1,123 customers<br>What M1 can show is limited: 29 of these orders (2.1% (1.4% to 3.0%)) run into something the customer had told. Knowing all of that perfectly adds 0.021 (0.012 to 0.032) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.075 (-0.094 to -0.056), n = 1,386 of 1,123 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.017 (-0.026 to -0.009), n = 1,386 of 1,123 customers<br>With doubt about the formula's weights: -0.017 (-0.094 to +0.060). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.019 (-0.032 to -0.007), n = 1,386 of 1,123 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.0% (76.3% to 91.4%), n = 93<br>Google minus GBM, hard twins: right twins +11.8 (+1.4 to +22.1) points, n = 93<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 62.4%).<br>Hard pairs whose other customer told of something harmless here, 55: Google 80.0% (67.6% to 89.1%), GBM 70.9% (57.9% to 81.8%).<br>Hard pairs whose other customer told of something over, and said so (few), 17: Google 94.1% (73.0% to 100.0%), GBM 76.5% (52.7% to 94.1%).<br>Of these, an agent answered that it does not stand in the way (few), 10: Google 90.0% (59.6% to 100.0%), GBM 70.0% (39.7% to 90.0%).<br>Of these, an agent did not answer that it does not stand in the way (few), 7: Google 100.0%, GBM 85.7%.<br>Hard pairs whose other customer told of somebody else's problem (few), 21: Google 90.5% (71.1% to 100.0%), GBM 76.2% (54.9% to 95.2%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (2.9 to 4.2) points, n = 1,386 of 1,123 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+2.9 to +4.2) points, n = 1,386 of 1,123 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 76.2% (54.9% to 90.5%), n = 21<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.9% (40.9% to 81.1%), n = 21<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +14.3 (-5.7 to +33.3) points, n = 21<br>Too few customers or pairs for a verdict.<br>These 21 pairs (few): 76.2% (54.9% to 90.5%) with photos, 61.9% (40.9% to 81.1%) without. The photos move Google from the wrong customer to the right one in 4 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 12 pairs (few) remain without the 9 in which a customer's words describe another view than the picture: 75.0% (46.8% to 100.0%) with photos, 66.7% (39.1% to 91.7%) without. The photos move Google from the wrong customer to the right one in 2 pairs and from the right one to the wrong one in 1.<br>All 21 hard pairs told by photo only (few): 76.2% (54.9% to 90.5%) with photos, 61.9% (40.9% to 81.1%) without. The photos move Google from the wrong customer to the right one in 4 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 50.0% (30.3% to 69.7%) of them. |
| 7 | Is it fooled by old news and other people's problems? | undecided, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.222 (-0.439 to -0.025), n = 20<br>Too few customers or pairs for a verdict. |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.004 (-0.000 to +0.009), n = 1,386 of 1,123 customers<br>The gain is too small to matter. |

## Everyday orders: 1,386, of 1,123 customers

Orders of one customer are alike, so they tell as much as 1,273 independent orders would about the true odds, and as 1,386 about what came back.

13.8% (11.9% to 15.7%) came back. Saying that of every order would give a log loss of 0.401 (0.367 to 0.435).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.827 (0.805 to 0.846) | 0.729 (0.688 to 0.768) | 0.359 (0.328 to 0.392) | 0.4 (0.4 to 1.1) | +0.4 (-0.2 to +1.0) |
| GBM | 0.842 (0.823 to 0.858) | 0.730 (0.689 to 0.768) | 0.360 (0.328 to 0.393) | 0.4 (0.3 to 1.1) | +0.3 (-0.3 to +0.9) |
| Google | 0.762 (0.736 to 0.786) | 0.709 (0.668 to 0.747) | 0.378 (0.348 to 0.409) | 3.5 (2.9 to 4.2) | +3.5 (+2.9 to +4.2) |
| GBM + Google | 0.825 (0.803 to 0.844) | 0.727 (0.687 to 0.765) | 0.369 (0.335 to 0.403) | 3.3 (2.7 to 3.9) | -1.7 (-2.4 to -1.1) |
| GBM, same formula without Google | 0.842 (0.823 to 0.858) | 0.730 (0.689 to 0.768) | 0.364 (0.331 to 0.400) | 2.6 (2.1 to 3.2) | -1.6 (-2.2 to -1.0) |
| GBM, tables only | 0.837 (0.817 to 0.855) | 0.726 (0.685 to 0.764) | 0.361 (0.329 to 0.395) | 0.6 (0.4 to 1.2) | +0.4 (-0.2 to +1.0) |
| GBM told the facts by hand | 0.846 (0.827 to 0.863) | 0.736 (0.699 to 0.774) | 0.357 (0.326 to 0.390) | 0.5 (0.4 to 1.2) | +0.3 (-0.3 to +0.9) |
| Google, tables only | 0.781 (0.759 to 0.804) | 0.711 (0.669 to 0.750) | 0.370 (0.338 to 0.404) | 1.6 (1.1 to 2.2) | +1.3 (+0.7 to +1.9) |
| Average of GBM and Google | 0.821 (0.800 to 0.839) | 0.725 (0.686 to 0.762) | 0.364 (0.334 to 0.395) | 1.9 (1.4 to 2.5) | +1.9 (+1.3 to +2.5) |
| The product's past return rate | 0.758 (0.734 to 0.782) | 0.708 (0.667 to 0.748) | 0.368 (0.335 to 0.402) | 0.7 (0.4 to 1.5) | +0.3 (-0.4 to +0.9) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.798 (0.762 to 0.831) | 0.321 (0.290 to 0.354) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.015 (-0.021 to -0.008) | -0.000 (-0.008 to +0.008) | -0.001 (-0.004 to +0.003) |
| Regression minus Google | +0.065 (+0.046 to +0.083) | +0.020 (-0.003 to +0.043) | -0.019 (-0.031 to -0.007) |
| Regression minus GBM + Google | +0.002 (-0.008 to +0.013) | +0.002 (-0.011 to +0.015) | -0.009 (-0.017 to -0.001) |
| GBM minus Google | +0.080 (+0.062 to +0.097) | +0.021 (-0.000 to +0.042) | -0.018 (-0.029 to -0.007) |
| GBM minus GBM + Google | +0.017 (+0.009 to +0.026) | +0.002 (-0.009 to +0.014) | -0.009 (-0.016 to -0.001) |
| Google minus GBM + Google | -0.062 (-0.078 to -0.048) | -0.018 (-0.035 to -0.001) | +0.010 (-0.004 to +0.022) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.7% (13.9% to 17.6%) | 27.1% (24.7% to 29.2%) | 44.9% (42.7% to 47.7%) |
| GBM | 15.2% (13.7% to 17.2%) | 27.7% (25.3% to 29.8%) | 46.2% (43.8% to 48.8%) |
| Google | 14.0% (12.1% to 15.8%) | 26.0% (23.8% to 28.1%) | 43.9% (41.2% to 46.3%) |
| GBM + Google | 15.2% (13.6% to 17.2%) | 27.0% (24.8% to 29.2%) | 45.6% (43.4% to 48.4%) |
| GBM, same formula without Google | 15.2% (13.7% to 17.2%) | 27.7% (25.3% to 29.8%) | 46.2% (43.8% to 48.8%) |
| GBM, tables only | 15.2% (13.5% to 17.1%) | 26.7% (24.6% to 29.1%) | 45.6% (43.1% to 48.1%) |
| GBM told the facts by hand | 16.1% (14.3% to 18.0%) | 28.0% (25.8% to 30.2%) | 46.4% (44.0% to 48.9%) |
| Google, tables only | 14.7% (13.0% to 16.4%) | 26.7% (24.5% to 29.0%) | 44.5% (41.8% to 46.8%) |
| Average of GBM and Google | 15.4% (13.4% to 17.0%) | 27.1% (24.9% to 29.2%) | 45.2% (43.0% to 48.0%) |
| The product's past return rate | 13.1% (11.0% to 14.9%) | 23.6% (21.1% to 25.8%) | 41.8% (39.2% to 44.5%) |
| True odds (the ceiling) | 24.5% (23.1% to 25.7%) | 38.5% (36.7% to 40.2%) | 56.3% (54.6% to 57.9%) |

## Twin orders: 227, of 227 customers

27.8% (22.5% to 32.9%) came back. Saying that of every order would give a log loss of 0.591 (0.540 to 0.640).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.462 (0.371 to 0.546) | 0.575 (0.496 to 0.650) | 0.640 (0.546 to 0.739) | 9.1 (7.9 to 10.5) | -9.1 (-10.4 to -7.8) |
| GBM | 0.587 (0.501 to 0.665) | 0.610 (0.529 to 0.686) | 0.613 (0.523 to 0.705) | 7.9 (6.6 to 9.2) | -7.9 (-9.2 to -6.6) |
| Google | 0.553 (0.480 to 0.628) | 0.643 (0.570 to 0.716) | 0.622 (0.550 to 0.699) | 8.7 (7.1 to 11.6) | +7.1 (+4.2 to +10.1) |
| GBM + Google | 0.502 (0.403 to 0.587) | 0.614 (0.530 to 0.687) | 0.647 (0.548 to 0.751) | 12.5 (10.8 to 14.1) | -12.5 (-14.1 to -10.8) |
| GBM, same formula without Google | 0.587 (0.501 to 0.665) | 0.610 (0.529 to 0.686) | 0.633 (0.539 to 0.730) | 11.4 (9.9 to 12.8) | -11.3 (-12.7 to -9.9) |
| GBM, tables only | 0.461 (0.368 to 0.547) | 0.569 (0.492 to 0.643) | 0.646 (0.549 to 0.745) | 9.7 (8.4 to 11.0) | -9.7 (-11.0 to -8.3) |
| GBM told the facts by hand | 0.750 (0.686 to 0.805) | 0.659 (0.575 to 0.734) | 0.561 (0.489 to 0.634) | 2.9 (2.1 to 4.5) | -2.7 (-4.1 to -1.3) |
| Google, tables only | 0.469 (0.378 to 0.556) | 0.582 (0.500 to 0.660) | 0.631 (0.540 to 0.727) | 7.9 (6.6 to 9.4) | -7.9 (-9.3 to -6.5) |
| Average of GBM and Google | 0.607 (0.535 to 0.675) | 0.653 (0.576 to 0.726) | 0.568 (0.500 to 0.637) | 3.7 (2.4 to 5.6) | -0.4 (-2.4 to +1.5) |
| The product's past return rate | 0.432 (0.346 to 0.508) | 0.581 (0.505 to 0.655) | 0.639 (0.543 to 0.736) | 9.4 (7.9 to 10.8) | -9.4 (-10.8 to -7.9) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.770 (0.695 to 0.834) | 0.491 (0.424 to 0.569) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.126 (-0.170 to -0.087) | -0.035 (-0.070 to -0.001) | +0.028 (+0.011 to +0.045) |
| Regression minus Google | -0.091 (-0.200 to +0.010) | -0.068 (-0.157 to +0.019) | +0.019 (-0.078 to +0.115) |
| Regression minus GBM + Google | -0.040 (-0.103 to +0.014) | -0.039 (-0.087 to +0.009) | -0.007 (-0.033 to +0.018) |
| GBM minus Google | +0.034 (-0.059 to +0.126) | -0.033 (-0.115 to +0.045) | -0.009 (-0.097 to +0.078) |
| GBM minus GBM + Google | +0.085 (+0.039 to +0.130) | -0.004 (-0.043 to +0.034) | -0.035 (-0.061 to -0.009) |
| Google minus GBM + Google | +0.051 (-0.036 to +0.141) | +0.029 (-0.034 to +0.095) | -0.026 (-0.119 to +0.066) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 11.1% (8.0% to 12.9%) | 17.7% (14.1% to 20.9%) | 31.3% (27.3% to 34.4%) |
| GBM | 12.0% (10.1% to 13.8%) | 21.7% (18.4% to 24.4%) | 33.9% (30.3% to 38.7%) |
| Google | 6.8% (5.0% to 10.3%) | 15.6% (12.4% to 18.8%) | 29.4% (25.7% to 33.5%) |
| GBM + Google | 10.4% (8.4% to 12.6%) | 18.3% (15.8% to 22.5%) | 34.2% (30.4% to 38.6%) |
| GBM, same formula without Google | 12.0% (10.1% to 13.8%) | 21.7% (18.4% to 24.4%) | 33.9% (30.3% to 38.7%) |
| GBM, tables only | 10.6% (8.0% to 12.9%) | 17.4% (14.1% to 21.3%) | 30.3% (27.2% to 34.3%) |
| GBM told the facts by hand | 13.4% (11.5% to 14.5%) | 23.8% (20.7% to 25.9%) | 39.2% (35.8% to 42.4%) |
| Google, tables only | 10.2% (8.2% to 12.2%) | 18.8% (15.8% to 21.6%) | 31.5% (28.0% to 35.3%) |
| Average of GBM and Google | 10.8% (8.2% to 13.2%) | 17.4% (14.6% to 20.8%) | 32.0% (28.8% to 36.2%) |
| The product's past return rate | 8.8% (7.7% to 10.0%) | 16.6% (14.7% to 18.1%) | 29.1% (26.5% to 32.2%) |
| True odds (the ceiling) | 14.5% (13.4% to 15.4%) | 26.5% (24.8% to 28.1%) | 45.8% (43.4% to 48.0%) |

## Twins: 113 pairs, 93 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 93 | All pairs, 113 | The other customer told something that is no problem with this product, 55 | The other customer told only of something that is over, and said so (few), 17 | The other customer told only of somebody else's problem (few), 21 | The other customer told nothing on the subject (few), 20 |
|---|---|---|---|---|---|---|
| Regression | 53.8% (43.0% to 63.5%) | 50.4% (40.7% to 59.5%) | 56.4% (41.8% to 69.1%) | 64.7% (41.2% to 88.2%) | 38.1% (19.1% to 59.1%) | 35.0% (15.0% to 56.7%) |
| GBM | 73.1% (63.3% to 81.7%) | 68.1% (59.1% to 76.1%) | 70.9% (57.9% to 81.8%) | 76.5% (52.7% to 94.1%) | 76.2% (54.9% to 90.5%) | 45.0% (25.0% to 65.8%) |
| Google | 85.0% (76.3% to 91.4%) | 83.2% (75.2% to 89.4%) | 80.0% (67.6% to 89.1%) | 94.1% (73.0% to 100.0%) | 90.5% (71.1% to 100.0%) | 75.0% (53.1% to 90.1%) |
| GBM + Google | 68.8% (58.8% to 78.5%) | 64.6% (55.4% to 73.5%) | 69.1% (56.0% to 81.8%) | 70.6% (46.9% to 88.2%) | 66.7% (42.9% to 85.7%) | 45.0% (25.0% to 65.8%) |
| GBM, same formula without Google | 73.1% (63.3% to 81.7%) | 68.1% (59.1% to 76.1%) | 70.9% (57.9% to 81.8%) | 76.5% (52.7% to 94.1%) | 76.2% (54.9% to 90.5%) | 45.0% (25.0% to 65.8%) |
| GBM, tables only | 55.9% (45.8% to 65.6%) | 51.3% (42.2% to 60.4%) | 56.4% (41.8% to 69.1%) | 58.8% (35.3% to 82.3%) | 52.4% (32.4% to 71.7%) | 30.0% (10.0% to 51.9%) |
| GBM told the facts by hand | 92.5% (85.3% to 96.8%) | 89.4% (82.3% to 94.7%) | 98.2% (90.4% to 100.0%) | 70.6% (46.9% to 88.2%) | 95.2% (77.3% to 100.0%) | 75.0% (53.1% to 95.0%) |
| Google, tables only | 60.2% (50.0% to 69.9%) | 54.0% (44.8% to 62.9%) | 54.5% (41.5% to 67.3%) | 82.3% (59.0% to 100.0%) | 57.1% (36.5% to 76.2%) | 25.0% (5.0% to 46.9%) |
| Average of GBM and Google | 89.2% (81.3% to 95.7%) | 85.0% (77.2% to 91.1%) | 83.6% (71.7% to 92.7%) | 94.1% (73.0% to 100.0%) | 100.0% (84.5% to 100.0%) | 65.0% (43.3% to 85.0%) |
| The product's past return rate | 50.0% (40.0% to 60.0%) | 50.0% (40.9% to 59.1%) | 50.0% (37.2% to 62.8%) | 50.0% (28.5% to 71.5%) | 50.0% (30.3% to 69.7%) | 50.0% (29.9% to 70.1%) |
| True odds (the ceiling) | 95.7% (89.5% to 98.9%) | 95.6% (90.1% to 99.1%) | 94.5% (85.2% to 100.0%) | 100.0% (81.6% to 100.0%) | 95.2% (77.3% to 100.0%) | 95.0% (76.4% to 100.0%) |
| Google, no photos | 81.7% (72.7% to 89.2%) | 76.1% (67.5% to 84.1%) | 74.6% (61.7% to 85.5%) | 94.1% (73.0% to 100.0%) | 90.5% (71.1% to 100.0%) | 50.0% (29.9% to 70.1%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.5% (40.6% to 60.5%) | 50.4% (41.4% to 59.5%) |
| More returns refused | 49.5% (39.5% to 59.4%) | 49.6% (40.5% to 58.6%) |
| More text by the customer, clearly above 50% | 62.4% (52.2% to 71.5%) | 59.7% (50.5% to 69.0%) |
| More conversations | 50.5% (40.6% to 60.5%) | 50.0% (40.9% to 59.1%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told (few) | 29 | 0.78 (0.53 to 0.93) | 0.82 (0.57 to 0.93) | 0.40 (-0.00 to 0.72) | 0.74 (0.46 to 0.88) |
| Runs into something told in words only (few) | 25 | 0.76 (0.46 to 0.93) | 0.79 (0.49 to 0.94) | 0.27 (-0.15 to 0.65) | 0.69 (0.37 to 0.87) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 3 | 1.00 | 1.00 | 1.00 | 1.00 |
| Runs into something never told | 34 | 0.67 (0.40 to 0.86) | 0.69 (0.43 to 0.87) | 0.67 (0.42 to 0.83) | 0.68 (0.41 to 0.86) |
| Runs into nothing | 1,323 | 0.84 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.76 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| False lead: told, but said to be over, or no problem here | 112 | 0.88 (0.80 to 0.93) | 0.87 (0.78 to 0.93) | 0.77 (0.65 to 0.85) | 0.86 (0.77 to 0.92) |
| Last contact by email | 494 | 0.84 (0.81 to 0.87) | 0.85 (0.82 to 0.88) | 0.78 (0.73 to 0.81) | 0.84 (0.81 to 0.86) |
| Last contact by chat | 363 | 0.78 (0.73 to 0.83) | 0.80 (0.75 to 0.84) | 0.72 (0.66 to 0.77) | 0.78 (0.72 to 0.82) |
| Last contact by phone | 529 | 0.84 (0.81 to 0.87) | 0.86 (0.83 to 0.89) | 0.78 (0.74 to 0.81) | 0.84 (0.81 to 0.87) |
| 1 conversation | 231 | 0.76 (0.70 to 0.82) | 0.79 (0.73 to 0.84) | 0.75 (0.68 to 0.81) | 0.79 (0.73 to 0.84) |
| 2 or 3 conversations | 396 | 0.85 (0.82 to 0.88) | 0.86 (0.82 to 0.89) | 0.79 (0.75 to 0.83) | 0.85 (0.81 to 0.88) |
| 4 to 7 conversations | 398 | 0.80 (0.76 to 0.84) | 0.82 (0.78 to 0.86) | 0.73 (0.67 to 0.78) | 0.80 (0.76 to 0.84) |
| 8 or more conversations | 361 | 0.86 (0.82 to 0.89) | 0.87 (0.84 to 0.90) | 0.77 (0.72 to 0.81) | 0.85 (0.80 to 0.88) |
| Was denied a return before | 257 | 0.84 (0.79 to 0.88) | 0.86 (0.81 to 0.89) | 0.74 (0.66 to 0.80) | 0.84 (0.79 to 0.87) |
| Told the shop a fact while being denied a return (few) | 1 | - | - | - | - |
| Never denied a return | 1,129 | 0.82 (0.80 to 0.84) | 0.84 (0.82 to 0.86) | 0.77 (0.74 to 0.79) | 0.82 (0.80 to 0.84) |
| Had an approved return that was never sent | 285 | 0.81 (0.75 to 0.85) | 0.83 (0.77 to 0.87) | 0.77 (0.71 to 0.82) | 0.82 (0.76 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent | 1,101 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.76 (0.73 to 0.79) | 0.83 (0.80 to 0.85) |
| Customer for less than a year | 184 | 0.78 (0.71 to 0.84) | 0.80 (0.74 to 0.85) | 0.71 (0.62 to 0.78) | 0.78 (0.71 to 0.83) |
| Customer for a year or more | 1,202 | 0.83 (0.81 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.74 to 0.79) | 0.83 (0.81 to 0.85) |
| On sale for less than 3 months | 96 | 0.80 (0.71 to 0.87) | 0.83 (0.74 to 0.88) | 0.69 (0.57 to 0.79) | 0.80 (0.70 to 0.87) |
| On sale for 3 months or more | 1,290 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.77 (0.74 to 0.79) | 0.83 (0.80 to 0.84) |
| No photo in any conversation | 865 | 0.82 (0.79 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.71 to 0.79) | 0.82 (0.79 to 0.84) |
| At least one photo | 521 | 0.84 (0.80 to 0.87) | 0.85 (0.82 to 0.88) | 0.77 (0.73 to 0.81) | 0.84 (0.80 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 102 | 77.5% (68.4% to 85.3%) | 79 | 88.6% (79.8% to 94.9%) | 79.8% (69.6% to 88.6%) |
| told by photo only | 32 | 31.2% (15.6% to 48.6%) | 31 | 71.0% (51.6% to 87.1%) | 41.9% (25.8% to 59.2%) |
| told in words and by photo (few) | 6 | 33.3% | 3 | 66.7% | 33.3% |
| never told | 32 | 3.1% (0.0% to 15.8%) | 0 | - | - |
| told less than 3 months ago (few) | 10 | 70.0% (39.7% to 90.0%) | 1 | 100.0% | 0.0% |
| told 3 to 12 months ago | 33 | 66.7% (48.5% to 81.8%) | 27 | 85.2% (67.5% to 96.3%) | 55.6% (37.0% to 74.1%) |
| told 1 to 2 years ago (few) | 29 | 58.6% (40.7% to 75.9%) | 25 | 80.0% (60.9% to 96.0%) | 84.0% (65.3% to 96.0%) |
| told more than 2 years ago | 68 | 66.2% (54.3% to 77.9%) | 60 | 83.3% (72.0% to 91.7%) | 68.3% (55.8% to 80.0%) |
| told by email | 54 | 66.7% (53.4% to 77.8%) | 45 | 84.4% (71.2% to 93.3%) | 71.1% (56.6% to 84.4%) |
| told by chat | 41 | 51.2% (36.5% to 65.8%) | 33 | 75.8% (59.0% to 87.9%) | 51.5% (33.3% to 69.7%) |
| told by phone | 45 | 75.6% (61.3% to 86.7%) | 35 | 88.6% (74.1% to 97.1%) | 80.0% (64.1% to 91.4%) |
| told no fact while being denied a return | 137 | 65.0% (56.2% to 73.0%) | 110 | 83.6% (75.6% to 90.0%) | 68.2% (59.0% to 76.4%) |
| told a fact while being denied a return (few) | 3 | 66.7% | 3 | 66.7% | 66.7% |
| told no fact about a return approved but never sent | 139 | 64.8% (56.5% to 72.2%) | 112 | 83.0% (75.0% to 89.3%) | 67.9% (58.7% to 75.9%) |
| told a fact about a return approved but never sent (few) | 1 | 100.0% | 1 | 100.0% | 100.0% |
| 1 conversation (few) | 23 | 60.9% (40.8% to 78.3%) | 20 | 80.0% (58.4% to 95.0%) | 75.0% (53.1% to 90.0%) |
| 2 or 3 conversations | 45 | 71.1% (56.6% to 84.4%) | 39 | 76.9% (61.7% to 89.7%) | 66.7% (51.0% to 82.0%) |
| 4 to 7 conversations | 41 | 61.0% (45.7% to 75.6%) | 34 | 88.2% (73.4% to 97.1%) | 76.5% (60.0% to 88.2%) |
| 8 or more conversations | 31 | 64.5% (46.9% to 80.7%) | 20 | 90.0% (69.9% to 100.0%) | 50.0% (29.9% to 70.1%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 14 | 42.9% (14.3% to 71.4%) | 11 | 81.8% (52.3% to 100.0%) | 63.6% (27.3% to 90.9%) | 4 | 0.0% |
| iphone_home (few) | 10 | 90.0% (59.6% to 100.0%) | 8 | 100.0% | 100.0% | 11 | 0.0% (0.0% to 25.9%) |
| hates_assembly (few) | 8 | 50.0% | 7 | 71.4% | 57.1% | 0 | - |
| orders_to_compare (few) | 8 | 0.0% | 5 | 100.0% | 80.0% | 18 | 0.0% (0.0% to 17.6%) |
| petite (few) | 8 | 50.0% | 6 | 83.3% | 66.7% | 13 | 0.0% (0.0% to 22.8%) |
| wide_feet (few) | 7 | 100.0% | 5 | 100.0% | 80.0% | 6 | 16.7% |
| sleeps_hot (few) | 6 | 100.0% | 5 | 100.0% | 100.0% | 2 | 0.0% |
| helps_parent (few) | 5 | 0.0% | 4 | 50.0% | 50.0% | 8 | 0.0% |
| no_apps (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 3 | 0.0% |
| android_home (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 8 | 0.0% |
| big_dog (few) | 4 | 100.0% | 4 | 75.0% | 100.0% | 3 | 0.0% |
| low_sugar (few) | 4 | 50.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| one_event (few) | 4 | 0.0% | 4 | 75.0% | 50.0% | 2 | 0.0% |
| small_hands (few) | 4 | 75.0% | 4 | 50.0% | 50.0% | 2 | 0.0% |
| tiny_counter (few) | 4 | 100.0% | 4 | 75.0% | 25.0% | 8 | 0.0% |
| vegan (few) | 4 | 100.0% | 1 | 100.0% | 100.0% | 8 | 0.0% |
| between_sizes (few) | 3 | 66.7% | 2 | 50.0% | 50.0% | 10 | 0.0% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 5 | 0.0% |
| nickel_allergy (few) | 3 | 100.0% | 3 | 66.7% | 33.3% | 3 | 0.0% |
| no_outdoor_space (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| no_plastic_food (few) | 3 | 100.0% | 3 | 100.0% | 66.7% | 2 | 0.0% |
| partner_vetoes (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 9 | 0.0% |
| wool_itch (few) | 3 | 100.0% | 2 | 100.0% | 0.0% | 10 | 0.0% (0.0% to 27.8%) |
| fragrance_sensitive (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 3 | 0.0% |
| hates_synthetics (few) | 2 | 50.0% | 2 | 100.0% | 50.0% | 16 | 12.5% (0.0% to 36.3%) |
| induction_hob (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 2 | 0.0% |
| low_vision (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 3 | 0.0% |
| no_drilling (few) | 2 | 100.0% | 2 | 100.0% | 50.0% | 3 | 0.0% |
| back_injury (few) | 1 | 100.0% | 0 | - | - | 3 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| gluten_free (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| heavy_chewer (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 5 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| picky_cat (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 0 | - |
| small_apartment (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| weak_wifi (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| narrow_stairs (few) | 0 | - | 0 | - | - | 1 | 100.0% |
| no_caffeine (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 1,327 | 27 | 0.949 (0.895 to 0.985) | 63.0% (44.2% to 81.5%) | 0.7% (0.3% to 1.3%) |
| twins | 227 | 113 | 0.901 (0.856 to 0.937) | 65.5% (56.3% to 74.3%) | 2.6% (0.0% to 7.4%) |

### What the photos add

Everyday orders with a photo in view, 521: ranking score 0.773 (0.730 to 0.808) with photos, 0.782 (0.740 to 0.816) without, difference -0.009 (-0.020 to +0.001).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 79 | 88.6% (79.8% to 94.9%) | 88.6% (79.8% to 94.9%) | +0.0 (-3.6 to +3.6) |
| told by photo only | 31 | 71.0% (53.4% to 87.1%) | 45.2% (29.0% to 64.5%) | +25.8 (+7.4 to +41.9) |
| told in words and by photo (few) | 3 | 66.7% | 66.7% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 38 | 20 | -0.22 (-0.44 to -0.03) | -0.11 (-0.29 to +0.06) | -0.19 (-0.36 to -0.01) |
| twins, over or somebody else's, against all others | 38 | 75 | -0.27 (-0.47 to -0.10) | -0.10 (-0.26 to +0.05) | -0.17 (-0.33 to -0.02) |
| twins, over | 17 | 20 | -0.37 (-0.64 to -0.11) | -0.13 (-0.34 to +0.08) | -0.24 (-0.45 to -0.04) |
| twins, somebody else's | 21 | 20 | -0.11 (-0.32 to +0.10) | -0.10 (-0.30 to +0.10) | -0.14 (-0.35 to +0.05) |
| twins, no problem with this product | 55 | 20 | +0.06 (-0.17 to +0.30) | -0.01 (-0.20 to +0.16) | -0.03 (-0.21 to +0.15) |
| everyday, any | 99 | 1169 | +0.12 (-0.01 to +0.25) | +0.05 (-0.06 to +0.16) | +0.05 (-0.07 to +0.17) |
| everyday, over | 2 | 1169 | -1.03 | -0.38 | -0.51 |
| everyday, no problem with this product | 97 | 1169 | +0.15 (+0.03 to +0.27) | +0.06 (-0.07 to +0.16) | +0.06 (-0.06 to +0.17) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 1,615 | 0 | 0 | 10,971,869 | 5,248 | 41,484 | 0.64 |
| test | tables | 1,615 | 0 | 0 | 6,596,398 | 3,269 | 24,359 | 0.48 |
| test | no_photos | 610 | 0 | 0 | 5,311,593 | 7,470 | 39,844 | 0.57 |
| past | messy | 783 | 0 | 0 | 3,312,962 | 3,170 | 27,149 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KX2N3MZ8DCD | Fleece Blanket, Full/Queen | 16% | 12% | 51% | 14% | 39% | no |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 18% | 71% | yes |
| Twins: told something that is no problem with this product | KDNTER7CX7V | Video Doorbell, 2K, Battery Powered | 11% | 9% | 19% | 10% | 3% | no |
| Twins: told only old news or somebody else's problem | K6FNMJF4WBJ | Countertop Convection Oven, 10 Functions | 17% | 25% | 16% | 14% | 12% | no |
| Twins: told nothing on the subject | K9M5DCE5HXW | Full-Motion TV Wall Mount, 32-65 in | 11% | 11% | 18% | 12% | 8% | yes |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 10% | 53% | yes |
| Everyday: runs into something a photo showed | K2ZQ2PHW4RT | Women's Satin Pajama Set, Notch Collar | 9% | 11% | 9% | 9% | 27% | yes |
| Everyday: runs into something never told | KKMFKY9F5VM | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 21% | 90% | yes |
| Everyday: a false lead | K4JYC42MPBR | Men's Corduroy Overshirt | 15% | 16% | 12% | 12% | 10% | no |
| Everyday: runs into nothing and came back | KJK2RWPH6CY | Doll House with Furniture, 3 Stories | 18% | 23% | 18% | 14% | 22% | yes |
| Everyday: runs into nothing and was kept | KMB8S4JN9WS | Lick Mat and Slow Feeder Set | 12% | 12% | 11% | 11% | 3% | no |
| All test orders: the customer told a fact while being denied a return | KR9Z4YCDCWS | Men's Side-Elastic Relaxed Pants | 20% | 23% | 38% | 16% | 27% | no |
