# Report: live-test

> **PROVISIONAL: 212 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 300 of 9,410 past orders.**

Made 2026-12-28 19:13 UTC from 212 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.100 (-0.165 to -0.040), n = 182 of 175 customers<br>What M1 can show is limited: 4 of these orders (2.2% (0.5% to 5.5%)) run into something the customer had told. Knowing all of that perfectly adds 0.037 (0.000 to 0.098) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.094 (-0.163 to -0.027), n = 182 of 175 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.034 (-0.070 to +0.004), n = 182 of 175 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.034 (-0.157 to +0.090). |
| 3 | Do conversations and photos help Google? | undecided, so far | Google minus Google, tables only, everyday: ranking score -0.041 (-0.092 to +0.013), n = 182 of 175 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | undecided, so far | Google, hard twins: right twins 100.0% (78.5% to 100.0%), n = 14<br>Google minus GBM, hard twins: right twins +35.7 (+6.8 to +64.3) points, n = 14<br>Too few customers or pairs for a verdict.<br>Hard pairs whose other customer told of something harmless here (few), 8: Google 100.0%, GBM 62.5%.<br>Hard pairs whose other customer told of something over, and said so (few), 1: Google 100.0%, GBM 100.0%.<br>Of these, an agent answered that it does not stand in the way (few), 1: Google 100.0%, GBM 100.0%.<br>Of these, an agent did not answer that it does not stand in the way (few), 0: Google -, GBM -.<br>Hard pairs whose other customer told of somebody else's problem (few), 5: Google 100.0%, GBM 60.0%. |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 4.1 (2.7 to 5.7) points, n = 182 of 175 customers<br>Google, everyday: too high (+) or too low (-) by +4.0 (+2.4 to +5.6) points, n = 182 of 175 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 100.0%, n = 4<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 75.0%, n = 4<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +25.0 points, n = 4<br>Too few customers or pairs for a verdict.<br>These 4 pairs (few): 100.0% with photos, 75.0% without. The photos move Google from the wrong customer to the right one in 1 pairs and from the right one to the wrong one in 0.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 2 pairs (few) remain without the 2 in which a customer's words describe another view than the picture: 100.0% with photos, 100.0% without. The photos move Google from the wrong customer to the right one in 0 pairs and from the right one to the wrong one in 0.<br>All 4 hard pairs told by photo only (few): 100.0% with photos, 75.0% without. The photos move Google from the wrong customer to the right one in 1 pairs and from the right one to the wrong one in 0. Merely noticing who sent a photo of some circumstance is right in 50.0% of them. |
| 7 | Is it fooled by old news and other people's problems? | undecided, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.157, n = 1<br>Too few customers or pairs for a verdict. |
| 8 | Is it worth turning conversations into columns for the GBM? | undecided, so far | GBM minus GBM, tables only, everyday: ranking score +0.006 (-0.012 to +0.026), n = 182 of 175 customers |

## Everyday orders: 182, of 175 customers

Orders of one customer are alike, so they tell as much as 179 independent orders would about the true odds, and as 182 about what came back.

14.8% (9.9% to 20.3%) came back. Saying that of every order would give a log loss of 0.420 (0.334 to 0.516).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.799 (0.732 to 0.853) | 0.756 (0.635 to 0.858) | 0.359 (0.278 to 0.451) | 1.0 (1.0 to 2.9) | +0.9 (-0.6 to +2.2) |
| GBM | 0.821 (0.756 to 0.869) | 0.747 (0.632 to 0.847) | 0.365 (0.283 to 0.460) | 1.2 (1.0 to 2.9) | +0.8 (-0.7 to +2.2) |
| Google | 0.721 (0.637 to 0.791) | 0.670 (0.548 to 0.776) | 0.402 (0.322 to 0.494) | 4.1 (2.7 to 5.7) | +4.0 (+2.4 to +5.6) |
| GBM + Google | 0.787 (0.717 to 0.845) | 0.686 (0.571 to 0.791) | 0.404 (0.305 to 0.519) | 4.3 (2.8 to 6.0) | -3.4 (-5.3 to -1.8) |
| GBM, same formula without Google | 0.821 (0.756 to 0.869) | 0.747 (0.632 to 0.847) | 0.390 (0.295 to 0.500) | 4.5 (3.0 to 6.3) | -3.1 (-5.0 to -1.5) |
| GBM, tables only | 0.815 (0.744 to 0.866) | 0.739 (0.622 to 0.841) | 0.366 (0.284 to 0.462) | 1.2 (1.1 to 2.9) | +0.9 (-0.5 to +2.3) |
| GBM told the facts by hand | 0.831 (0.772 to 0.875) | 0.756 (0.642 to 0.851) | 0.362 (0.282 to 0.454) | 1.3 (1.0 to 2.9) | +0.7 (-0.8 to +2.1) |
| Google, tables only | 0.762 (0.683 to 0.826) | 0.715 (0.596 to 0.820) | 0.381 (0.298 to 0.478) | 2.6 (1.7 to 4.3) | +1.8 (+0.3 to +3.2) |
| Average of GBM and Google | 0.784 (0.713 to 0.841) | 0.709 (0.588 to 0.816) | 0.380 (0.300 to 0.473) | 2.6 (1.9 to 4.1) | +2.4 (+0.9 to +3.8) |
| The product's past return rate | 0.712 (0.616 to 0.786) | 0.721 (0.598 to 0.830) | 0.377 (0.292 to 0.471) | 1.4 (0.9 to 3.3) | +0.8 (-0.9 to +2.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.766 (0.673 to 0.845) | 0.359 (0.273 to 0.459) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.022 (-0.045 to -0.001) | +0.009 (-0.015 to +0.034) | -0.006 (-0.015 to +0.003) |
| Regression minus Google | +0.078 (+0.019 to +0.140) | +0.086 (+0.022 to +0.155) | -0.043 (-0.068 to -0.018) |
| Regression minus GBM + Google | +0.012 (-0.021 to +0.047) | +0.070 (+0.028 to +0.116) | -0.046 (-0.085 to -0.010) |
| GBM minus Google | +0.100 (+0.040 to +0.165) | +0.077 (+0.021 to +0.136) | -0.037 (-0.060 to -0.013) |
| GBM minus GBM + Google | +0.034 (-0.004 to +0.070) | +0.061 (+0.021 to +0.106) | -0.040 (-0.077 to -0.004) |
| Google minus GBM + Google | -0.066 (-0.128 to -0.004) | -0.017 (-0.066 to +0.032) | -0.002 (-0.047 to +0.040) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 16.7% (11.0% to 21.7%) | 27.7% (21.1% to 33.6%) | 47.8% (40.3% to 53.1%) |
| GBM | 14.6% (9.6% to 20.7%) | 27.6% (21.8% to 34.4%) | 48.6% (41.2% to 53.7%) |
| Google | 14.9% (9.4% to 20.3%) | 27.0% (19.5% to 33.2%) | 44.5% (38.8% to 51.5%) |
| GBM + Google | 18.1% (12.3% to 22.5%) | 28.5% (22.2% to 34.8%) | 45.6% (38.9% to 51.5%) |
| GBM, same formula without Google | 14.6% (9.6% to 20.7%) | 27.6% (21.8% to 34.4%) | 48.6% (41.2% to 53.7%) |
| GBM, tables only | 13.6% (9.5% to 19.6%) | 28.2% (22.1% to 34.2%) | 47.2% (40.9% to 52.9%) |
| GBM told the facts by hand | 15.1% (10.4% to 20.8%) | 27.6% (21.4% to 34.1%) | 48.4% (40.5% to 53.0%) |
| Google, tables only | 15.7% (11.1% to 21.5%) | 31.2% (24.0% to 35.7%) | 48.1% (41.4% to 53.4%) |
| Average of GBM and Google | 15.0% (10.3% to 20.8%) | 29.3% (22.5% to 34.9%) | 45.3% (38.8% to 51.2%) |
| The product's past return rate | 14.0% (8.8% to 18.1%) | 22.8% (17.3% to 30.4%) | 42.1% (36.4% to 49.7%) |
| True odds (the ceiling) | 23.0% (19.4% to 25.8%) | 36.7% (31.7% to 40.7%) | 53.7% (48.8% to 58.0%) |

## Twin orders: 30, of 30 customers

30.0% (16.7% to 40.1%) came back. Saying that of every order would give a log loss of 0.611 (0.498 to 0.696).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.504 (0.191 to 0.733) | 0.656 (0.450 to 0.847) | 0.621 (0.407 to 0.833) | 7.5 (4.4 to 11.8) | -7.4 (-11.0 to -3.5) |
| GBM | 0.657 (0.384 to 0.822) | 0.693 (0.500 to 0.880) | 0.593 (0.402 to 0.781) | 6.7 (3.4 to 11.2) | -6.7 (-10.3 to -2.5) |
| Google | 0.555 (0.370 to 0.777) | 0.767 (0.560 to 0.944) | 0.575 (0.385 to 0.822) | 13.8 (8.6 to 23.0) | +11.7 (+3.6 to +19.9) |
| GBM + Google | 0.690 (0.505 to 0.829) | 0.825 (0.619 to 0.974) | 0.672 (0.423 to 0.900) | 13.9 (8.2 to 19.5) | -13.9 (-19.5 to -8.1) |
| GBM, same formula without Google | 0.657 (0.384 to 0.822) | 0.693 (0.500 to 0.880) | 0.679 (0.430 to 0.908) | 13.2 (7.9 to 18.2) | -13.1 (-18.1 to -7.7) |
| GBM, tables only | 0.517 (0.176 to 0.742) | 0.651 (0.443 to 0.836) | 0.641 (0.413 to 0.864) | 8.3 (5.2 to 13.5) | -8.3 (-12.0 to -3.8) |
| GBM told the facts by hand | 0.805 (0.642 to 0.924) | 0.778 (0.568 to 0.954) | 0.515 (0.374 to 0.670) | 5.7 (2.8 to 10.3) | -1.8 (-5.5 to +2.4) |
| Google, tables only | 0.600 (0.378 to 0.799) | 0.704 (0.507 to 0.884) | 0.577 (0.374 to 0.775) | 7.4 (4.8 to 12.2) | -7.3 (-11.2 to -3.5) |
| Average of GBM and Google | 0.654 (0.471 to 0.820) | 0.767 (0.540 to 0.943) | 0.517 (0.388 to 0.668) | 6.0 (3.0 to 12.9) | +2.5 (-2.7 to +7.8) |
| The product's past return rate | 0.510 (0.239 to 0.714) | 0.659 (0.490 to 0.818) | 0.617 (0.396 to 0.837) | 6.1 (3.2 to 9.7) | -6.1 (-9.7 to -2.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.878 (0.670 to 1.000) | 0.383 (0.243 to 0.579) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.153 (-0.333 to +0.001) | -0.037 (-0.201 to +0.114) | +0.029 (-0.018 to +0.078) |
| Regression minus Google | -0.051 (-0.522 to +0.325) | -0.111 (-0.395 to +0.160) | +0.046 (-0.239 to +0.314) |
| Regression minus GBM + Google | -0.186 (-0.430 to -0.008) | -0.169 (-0.299 to -0.028) | -0.051 (-0.118 to +0.015) |
| GBM minus Google | +0.102 (-0.312 to +0.400) | -0.074 (-0.343 to +0.171) | +0.018 (-0.244 to +0.261) |
| GBM minus GBM + Google | -0.033 (-0.281 to +0.131) | -0.132 (-0.280 to +0.018) | -0.080 (-0.162 to +0.006) |
| Google minus GBM + Google | -0.135 (-0.386 to +0.161) | -0.058 (-0.255 to +0.186) | -0.097 (-0.374 to +0.196) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 13.6% (2.6% to 16.6%) | 20.6% (4.7% to 30.4%) | 33.3% (18.3% to 46.9%) |
| GBM | 11.9% (4.9% to 17.1%) | 22.4% (9.5% to 31.3%) | 40.5% (21.6% to 50.7%) |
| Google | 3.4% (0.8% to 9.4%) | 10.4% (1.9% to 18.7%) | 28.6% (14.6% to 38.4%) |
| GBM + Google | 14.4% (10.4% to 17.5%) | 25.6% (18.9% to 32.4%) | 46.8% (34.9% to 54.0%) |
| GBM, same formula without Google | 11.9% (4.9% to 17.1%) | 22.4% (9.5% to 31.3%) | 40.5% (21.6% to 50.7%) |
| GBM, tables only | 9.6% (1.1% to 16.5%) | 18.5% (2.9% to 29.5%) | 33.9% (18.4% to 47.0%) |
| GBM told the facts by hand | 11.9% (5.4% to 17.4%) | 22.4% (13.5% to 32.5%) | 47.2% (34.6% to 54.3%) |
| Google, tables only | 14.4% (8.6% to 17.6%) | 27.3% (14.5% to 32.1%) | 34.2% (27.1% to 49.6%) |
| Average of GBM and Google | 8.4% (3.9% to 12.5%) | 12.9% (6.9% to 22.6%) | 30.0% (18.1% to 43.0%) |
| The product's past return rate | 8.8% (6.7% to 11.6%) | 17.6% (12.9% to 21.7%) | 33.5% (22.9% to 40.2%) |
| True odds (the ceiling) | 14.7% (11.8% to 18.2%) | 28.0% (22.9% to 33.8%) | 49.9% (41.4% to 55.7%) |

## Twins: 15 pairs, 14 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs (few), 14 | All pairs (few), 15 | The other customer told something that is no problem with this product (few), 8 | The other customer told only of something that is over, and said so (few), 1 | The other customer told only of somebody else's problem (few), 5 | The other customer told nothing on the subject (few), 1 |
|---|---|---|---|---|---|---|
| Regression | 50.0% (21.4% to 78.6%) | 46.7% (20.0% to 73.3%) | 50.0% | 100.0% | 40.0% | 0.0% |
| GBM | 64.3% (35.7% to 85.7%) | 60.0% (33.3% to 80.2%) | 62.5% | 100.0% | 60.0% | 0.0% |
| Google | 100.0% (78.5% to 100.0%) | 100.0% (79.6% to 100.0%) | 100.0% | 100.0% | 100.0% | 100.0% |
| GBM + Google | 78.6% (52.4% to 100.0%) | 80.0% (54.8% to 100.0%) | 62.5% | 100.0% | 100.0% | 100.0% |
| GBM, same formula without Google | 64.3% (35.7% to 85.7%) | 60.0% (33.3% to 80.2%) | 62.5% | 100.0% | 60.0% | 0.0% |
| GBM, tables only | 42.9% (21.4% to 71.4%) | 40.0% (13.3% to 66.7%) | 50.0% | 100.0% | 20.0% | 0.0% |
| GBM told the facts by hand | 100.0% (78.5% to 100.0%) | 100.0% (79.6% to 100.0%) | 100.0% | 100.0% | 100.0% | 100.0% |
| Google, tables only | 85.7% (60.1% to 100.0%) | 80.0% (54.8% to 100.0%) | 75.0% | 100.0% | 100.0% | 0.0% |
| Average of GBM and Google | 92.9% (68.5% to 100.0%) | 93.3% (70.2% to 100.0%) | 87.5% | 100.0% | 100.0% | 100.0% |
| The product's past return rate | 50.0% (26.8% to 73.2%) | 50.0% (27.4% to 72.6%) | 50.0% | 50.0% | 50.0% | 50.0% |
| True odds (the ceiling) | 100.0% (78.5% to 100.0%) | 100.0% (79.6% to 100.0%) | 100.0% | 100.0% | 100.0% | 100.0% |
| Google, no photos | 92.9% (68.5% to 100.0%) | 86.7% (62.1% to 100.0%) | 87.5% | 100.0% | 100.0% | 0.0% |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 53.6% (29.6% to 76.0%) | 53.3% (30.1% to 75.2%) |
| More returns refused | 50.0% (26.8% to 73.2%) | 50.0% (27.4% to 72.6%) |
| More text by the customer | 50.0% (21.4% to 78.6%) | 53.3% (26.7% to 80.0%) |
| More conversations | 50.0% (26.8% to 73.2%) | 50.0% (27.4% to 72.6%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told (few) | 4 | 1.00 | 1.00 | 0.40 | 0.80 |
| Runs into something told in words only (few) | 3 | 1.00 | 1.00 | 0.50 | 1.00 |
| Runs into something told by photo only (few) | 0 | - | - | - | - |
| Runs into something told in words and by photo (few) | 1 | - | - | - | - |
| Runs into something never told (few) | 8 | 0.67 | 0.55 | 0.69 | 0.67 |
| Runs into nothing | 170 | 0.79 (0.71 to 0.85) | 0.81 (0.75 to 0.87) | 0.69 (0.60 to 0.77) | 0.79 (0.73 to 0.85) |
| False lead: told, but said to be over, or no problem here (few) | 14 | 0.61 (-0.06 to 0.98) | 0.62 (0.02 to 0.98) | 0.42 (-0.21 to 0.82) | 0.59 (-0.03 to 0.97) |
| Last contact by email | 65 | 0.80 (0.64 to 0.90) | 0.84 (0.69 to 0.92) | 0.77 (0.62 to 0.87) | 0.83 (0.71 to 0.91) |
| Last contact by chat | 47 | 0.69 (0.45 to 0.83) | 0.71 (0.48 to 0.84) | 0.65 (0.39 to 0.80) | 0.67 (0.41 to 0.83) |
| Last contact by phone | 70 | 0.84 (0.76 to 0.90) | 0.87 (0.79 to 0.91) | 0.70 (0.56 to 0.81) | 0.81 (0.73 to 0.88) |
| 1 conversation | 33 | 0.79 (0.55 to 0.91) | 0.81 (0.58 to 0.91) | 0.76 (0.50 to 0.89) | 0.82 (0.62 to 0.92) |
| 2 or 3 conversations | 43 | 0.84 (0.67 to 0.93) | 0.86 (0.71 to 0.93) | 0.82 (0.64 to 0.90) | 0.84 (0.68 to 0.92) |
| 4 to 7 conversations | 56 | 0.79 (0.66 to 0.88) | 0.83 (0.71 to 0.90) | 0.60 (0.38 to 0.77) | 0.74 (0.60 to 0.85) |
| 8 or more conversations | 50 | 0.79 (0.61 to 0.90) | 0.78 (0.63 to 0.89) | 0.72 (0.54 to 0.83) | 0.75 (0.55 to 0.88) |
| Was denied a return before | 33 | 0.68 (0.42 to 0.85) | 0.71 (0.46 to 0.84) | 0.51 (0.17 to 0.75) | 0.68 (0.41 to 0.83) |
| Told the shop a fact while being denied a return (few) | 0 | - | - | - | - |
| Never denied a return | 149 | 0.81 (0.73 to 0.87) | 0.83 (0.76 to 0.88) | 0.74 (0.64 to 0.81) | 0.79 (0.71 to 0.86) |
| Had an approved return that was never sent | 51 | 0.72 (0.53 to 0.84) | 0.74 (0.56 to 0.86) | 0.70 (0.54 to 0.81) | 0.71 (0.50 to 0.85) |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent | 131 | 0.82 (0.74 to 0.87) | 0.84 (0.77 to 0.89) | 0.73 (0.61 to 0.81) | 0.81 (0.74 to 0.86) |
| Customer for less than a year (few) | 19 | 0.70 (0.30 to 0.90) | 0.68 (0.27 to 0.88) | 0.70 (0.28 to 0.92) | 0.76 (0.40 to 0.92) |
| Customer for a year or more | 163 | 0.81 (0.74 to 0.86) | 0.83 (0.77 to 0.88) | 0.72 (0.62 to 0.79) | 0.79 (0.71 to 0.85) |
| On sale for less than 3 months (few) | 12 | 0.59 (-0.05 to 0.93) | 0.66 (0.02 to 1.00) | 0.41 (-0.29 to 0.91) | 0.65 (-0.00 to 0.95) |
| On sale for 3 months or more | 170 | 0.80 (0.72 to 0.86) | 0.82 (0.75 to 0.87) | 0.72 (0.62 to 0.80) | 0.78 (0.70 to 0.85) |
| No photo in any conversation | 113 | 0.81 (0.70 to 0.88) | 0.84 (0.75 to 0.90) | 0.71 (0.57 to 0.80) | 0.80 (0.70 to 0.86) |
| At least one photo | 69 | 0.77 (0.64 to 0.86) | 0.78 (0.65 to 0.86) | 0.73 (0.58 to 0.83) | 0.76 (0.62 to 0.86) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only (few) | 13 | 84.6% (57.8% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 70.0% (39.7% to 100.0%) |
| told by photo only (few) | 5 | 20.0% | 5 | 100.0% | 40.0% |
| told in words and by photo (few) | 1 | 0.0% | 0 | - | - |
| never told (few) | 8 | 0.0% | 0 | - | - |
| told less than 3 months ago (few) | 2 | 100.0% | 1 | 100.0% | 0.0% |
| told 3 to 12 months ago (few) | 4 | 100.0% | 3 | 100.0% | 66.7% |
| told 1 to 2 years ago (few) | 3 | 33.3% | 2 | 100.0% | 50.0% |
| told more than 2 years ago (few) | 10 | 50.0% (20.0% to 80.0%) | 9 | 100.0% | 66.7% |
| told by email (few) | 6 | 66.7% | 6 | 100.0% | 50.0% |
| told by chat (few) | 7 | 28.6% | 5 | 100.0% | 40.0% |
| told by phone (few) | 6 | 100.0% | 4 | 100.0% | 100.0% |
| told no fact while being denied a return (few) | 19 | 63.2% (41.0% to 84.2%) | 15 | 100.0% (79.6% to 100.0%) | 60.0% (33.3% to 80.2%) |
| told a fact while being denied a return (few) | 0 | - | 0 | - | - |
| told no fact about a return approved but never sent (few) | 19 | 63.2% (41.0% to 84.2%) | 15 | 100.0% (79.6% to 100.0%) | 60.0% (33.3% to 80.2%) |
| told a fact about a return approved but never sent (few) | 0 | - | 0 | - | - |
| 1 conversation (few) | 2 | 50.0% | 2 | 100.0% | 0.0% |
| 2 or 3 conversations (few) | 7 | 71.4% | 7 | 100.0% | 57.1% |
| 4 to 7 conversations (few) | 7 | 57.1% | 5 | 100.0% | 80.0% |
| 8 or more conversations (few) | 3 | 66.7% | 1 | 100.0% | 100.0% |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 3 | 33.3% | 3 | 100.0% | 100.0% | 2 | 0.0% |
| no_apps (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 0 | - |
| orders_to_compare (few) | 2 | 0.0% | 1 | 100.0% | 0.0% | 1 | 0.0% |
| between_sizes (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| fragrance_sensitive (few) | 1 | 100.0% | 0 | - | - | 0 | - |
| gluten_free (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 1 | 0.0% |
| hates_assembly (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 0 | - |
| hates_synthetics (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 3 | 33.3% |
| iphone_home (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| low_sugar (few) | 1 | 100.0% | 0 | - | - | 0 | - |
| no_drilling (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 0 | - |
| no_plastic_food (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 0 | - |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 0 | - |
| one_event (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 0 | - |
| sleeps_hot (few) | 1 | 100.0% | 0 | - | - | 0 | - |
| vegan (few) | 1 | 100.0% | 0 | - | - | 0 | - |
| android_home (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| back_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| helps_parent (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| nickel_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| no_caffeine (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| noise_sensitive (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| old_tv (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| partner_vetoes (few) | 0 | - | 0 | - | - | 3 | 0.0% |
| petite (few) | 0 | - | 0 | - | - | 3 | 0.0% |
| picky_cat (few) | 0 | - | 0 | - | - | 0 | - |
| tiny_counter (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| wide_feet (few) | 0 | - | 0 | - | - | 0 | - |
| wool_itch (few) | 0 | - | 0 | - | - | 0 | - |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 174 | 4 | 0.838 (0.390 to 1.000) | 75.0% | 1.2% (0.0% to 4.2%) |
| twins | 30 | 15 | 0.889 (0.729 to 0.987) | 60.0% (33.3% to 86.7%) | 6.7% (0.0% to 29.8%) |

### What the photos add

Everyday orders with a photo in view, 69: ranking score 0.728 (0.588 to 0.825) with photos, 0.729 (0.590 to 0.827) without, difference -0.002 (-0.053 to +0.051).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only (few) | 10 | 100.0% (72.2% to 100.0%) | 100.0% (72.2% to 100.0%) | +0.0 (-27.8 to +27.8) |
| told by photo only (few) | 5 | 100.0% | 60.0% | +40.0 |
| told in words and by photo (few) | 0 | - | - | - |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 6 | 1 | -0.16 | +0.14 | +0.02 |
| twins, over or somebody else's, against all others | 6 | 9 | -0.29 (-0.82 to +0.30) | -0.27 (-0.82 to +0.33) | -0.37 (-0.93 to +0.26) |
| twins, over | 1 | 1 | - | - | - |
| twins, somebody else's | 5 | 1 | -0.20 | +0.05 | -0.04 |
| twins, no problem with this product | 8 | 1 | +0.17 | +0.48 | +0.46 |
| everyday, any | 11 | 151 | +0.04 (-0.25 to +0.38) | -0.14 (-0.44 to +0.18) | -0.13 (-0.46 to +0.22) |
| everyday, over | 0 | 151 | - | - | - |
| everyday, no problem with this product | 11 | 151 | +0.04 (-0.25 to +0.38) | -0.14 (-0.44 to +0.18) | -0.13 (-0.46 to +0.22) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 212 | 0 | 0 | 1,475,977 | 5,402 | 34,998 | 0.62 |
| test | tables | 213 | 0 | 0 | 873,754 | 3,242 | 18,070 | 0.48 |
| test | no_photos | 83 | 0 | 0 | 712,483 | 7,767 | 32,800 | 0.57 |
| past | messy | 300 | 0 | 0 | 1,353,422 | 3,564 | 24,806 | 0.53 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KSW64QEAMMW | High-Speed Blender, 64 oz | 12% | 18% | 54% | 10% | 36% | no |
| Twins: told by photo only | K4HTRCHEXCR | Hoodie, Boxy Fit, Heavy Fleece | 37% | 33% | 42% | 16% | 66% | yes |
| Twins: told something that is no problem with this product | KTA97B7NKCT | GPS Multisport Watch 2, Heart Rate, 16 Day Battery | 20% | 14% | 16% | 10% | 9% | no |
| Twins: told only old news or somebody else's problem | K6GABQX2E82 | High-Speed Blender, 64 oz | 14% | 12% | 14% | 10% | 24% | no |
| Twins: told nothing on the subject | K9M5DCE5HXW | Full-Motion TV Wall Mount, 32-65 in | 11% | 11% | 18% | 11% | 8% | yes |
| Everyday: runs into something told in words | KFSX9S87QGB | Laundry Detergent Sheets, 120 Loads | 3% | 4% | 32% | 6% | 7% | no |
| Everyday: runs into something a photo showed | KC8EH7RKCEH | Bed Pillows, Standard, 2-Pack | 7% | 6% | 6% | 7% | 10% | yes |
| Everyday: runs into something never told | K6RVCP8JJRJ | Men's Pleated Wool Trousers | 37% | 36% | 38% | 16% | 59% | yes |
| Everyday: a false lead | K4JYC42MPBR | Men's Corduroy Overshirt | 15% | 16% | 12% | 10% | 10% | no |
| Everyday: runs into nothing and came back | KYWDFTSKP54 | Machine Washable Pet Bed, 24 in | 17% | 19% | 16% | 10% | 15% | yes |
| Everyday: runs into nothing and was kept | KPRGPS7VBDR | Folding Trunk Organizer | 11% | 12% | 12% | 10% | 14% | no |
