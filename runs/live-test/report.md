# Report: live-test

> **PROVISIONAL: 387 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 300 of 9,410 past orders.**

Made 2026-12-28 20:14 UTC from 387 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.070 (-0.111 to -0.032), n = 329 of 310 customers<br>What M1 can show is limited: 7 of these orders (2.1% (0.9% to 4.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.032 (0.007 to 0.068) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.068 (-0.110 to -0.026), n = 329 of 310 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.025 (-0.049 to -0.004), n = 329 of 310 customers<br>With doubt about the formula's weights: -0.025 (-0.152 to +0.102). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.021 (-0.048 to +0.008), n = 329 of 310 customers<br>The gain is too small to matter. |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | undecided, so far | Google, hard twins: right twins 92.0% (75.0% to 100.0%), n = 25<br>Google minus GBM, hard twins: right twins +24.0 (+2.8 to +44.0) points, n = 25<br>Too few customers or pairs for a verdict.<br>Hard pairs whose other customer told of something harmless here (few), 16: Google 87.5% (64.0% to 100.0%), GBM 68.8% (43.8% to 87.5%).<br>Hard pairs whose other customer told of something over, and said so (few), 2: Google 100.0%, GBM 50.0%.<br>Of these, an agent answered that it does not stand in the way (few), 2: Google 100.0%, GBM 50.0%.<br>Of these, an agent did not answer that it does not stand in the way (few), 0: Google -, GBM -.<br>Hard pairs whose other customer told of somebody else's problem (few), 7: Google 100.0%, GBM 71.4%. |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (2.5 to 4.7) points, n = 329 of 310 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+2.3 to +4.7) points, n = 329 of 310 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 100.0%, n = 6<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 83.3%, n = 6<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +16.7 points, n = 6<br>Too few customers or pairs for a verdict.<br>These 6 pairs (few): 100.0% with photos, 83.3% without. The photos move Google from the wrong customer to the right one in 1 pairs and from the right one to the wrong one in 0.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 4 pairs (few) remain without the 2 in which a customer's words describe another view than the picture: 100.0% with photos, 100.0% without. The photos move Google from the wrong customer to the right one in 0 pairs and from the right one to the wrong one in 0.<br>All 6 hard pairs told by photo only (few): 100.0% with photos, 83.3% without. The photos move Google from the wrong customer to the right one in 1 pairs and from the right one to the wrong one in 0. Merely noticing who sent a photo of some circumstance is right in 50.0% of them. |
| 7 | Is it fooled by old news and other people's problems? | undecided, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.077 (-0.568 to 0.545), n = 4<br>Too few customers or pairs for a verdict. |
| 8 | Is it worth turning conversations into columns for the GBM? | undecided, so far | GBM minus GBM, tables only, everyday: ranking score +0.002 (-0.008 to +0.013), n = 329 of 310 customers |

## Everyday orders: 329, of 310 customers

Orders of one customer are alike, so they tell as much as 315 independent orders would about the true odds, and as 321 about what came back.

14.6% (10.8% to 18.6%) came back. Saying that of every order would give a log loss of 0.415 (0.348 to 0.487).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.808 (0.760 to 0.844) | 0.763 (0.683 to 0.839) | 0.355 (0.293 to 0.423) | 1.1 (0.8 to 2.3) | +0.8 (-0.3 to +1.8) |
| GBM | 0.826 (0.785 to 0.859) | 0.756 (0.677 to 0.828) | 0.359 (0.296 to 0.428) | 1.3 (0.8 to 2.5) | +0.6 (-0.5 to +1.6) |
| Google | 0.756 (0.700 to 0.803) | 0.716 (0.633 to 0.792) | 0.378 (0.319 to 0.443) | 3.5 (2.5 to 4.7) | +3.5 (+2.3 to +4.7) |
| GBM + Google | 0.801 (0.752 to 0.839) | 0.711 (0.624 to 0.791) | 0.395 (0.317 to 0.479) | 4.5 (3.2 to 5.7) | -3.2 (-4.5 to -1.9) |
| GBM, same formula without Google | 0.826 (0.785 to 0.859) | 0.756 (0.677 to 0.828) | 0.384 (0.310 to 0.465) | 4.6 (3.4 to 5.9) | -2.9 (-4.3 to -1.7) |
| GBM, tables only | 0.824 (0.779 to 0.858) | 0.753 (0.673 to 0.828) | 0.359 (0.297 to 0.427) | 1.3 (0.9 to 2.5) | +0.8 (-0.3 to +1.8) |
| GBM told the facts by hand | 0.838 (0.800 to 0.868) | 0.768 (0.690 to 0.837) | 0.355 (0.294 to 0.421) | 1.4 (0.9 to 2.5) | +0.5 (-0.5 to +1.5) |
| Google, tables only | 0.777 (0.723 to 0.819) | 0.737 (0.654 to 0.811) | 0.366 (0.302 to 0.435) | 1.6 (1.2 to 2.9) | +1.6 (+0.5 to +2.7) |
| Average of GBM and Google | 0.811 (0.764 to 0.848) | 0.739 (0.659 to 0.815) | 0.365 (0.305 to 0.430) | 2.2 (1.7 to 3.3) | +2.1 (+1.0 to +3.1) |
| The product's past return rate | 0.727 (0.663 to 0.778) | 0.744 (0.660 to 0.820) | 0.365 (0.302 to 0.433) | 1.5 (0.9 to 2.8) | +0.7 (-0.5 to +1.8) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.772 (0.703 to 0.837) | 0.349 (0.283 to 0.420) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.018 (-0.033 to -0.004) | +0.007 (-0.011 to +0.026) | -0.004 (-0.011 to +0.002) |
| Regression minus Google | +0.052 (+0.011 to +0.093) | +0.047 (-0.002 to +0.098) | -0.024 (-0.044 to -0.003) |
| Regression minus GBM + Google | +0.007 (-0.016 to +0.031) | +0.052 (+0.021 to +0.088) | -0.040 (-0.067 to -0.015) |
| GBM minus Google | +0.070 (+0.032 to +0.111) | +0.040 (-0.001 to +0.082) | -0.019 (-0.037 to +0.001) |
| GBM minus GBM + Google | +0.025 (+0.004 to +0.049) | +0.045 (+0.018 to +0.075) | -0.036 (-0.062 to -0.010) |
| Google minus GBM + Google | -0.045 (-0.080 to -0.007) | +0.004 (-0.031 to +0.044) | -0.016 (-0.049 to +0.015) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 17.4% (12.4% to 21.4%) | 29.2% (23.5% to 33.4%) | 47.2% (41.7% to 51.5%) |
| GBM | 17.2% (12.8% to 21.1%) | 30.0% (24.1% to 34.1%) | 48.3% (43.3% to 52.6%) |
| Google | 14.0% (10.9% to 19.4%) | 28.0% (22.7% to 32.9%) | 47.1% (41.9% to 51.6%) |
| GBM + Google | 17.7% (13.9% to 21.9%) | 29.6% (24.6% to 34.4%) | 45.9% (40.5% to 50.4%) |
| GBM, same formula without Google | 17.2% (12.8% to 21.1%) | 30.0% (24.1% to 34.1%) | 48.3% (43.3% to 52.6%) |
| GBM, tables only | 16.2% (12.8% to 21.0%) | 29.6% (24.9% to 34.8%) | 48.3% (42.8% to 52.4%) |
| GBM told the facts by hand | 18.1% (13.1% to 21.6%) | 29.2% (24.5% to 34.4%) | 48.9% (43.7% to 53.1%) |
| Google, tables only | 18.4% (13.1% to 21.6%) | 30.8% (25.6% to 35.0%) | 47.6% (42.2% to 52.3%) |
| Average of GBM and Google | 15.9% (12.7% to 20.7%) | 30.1% (25.1% to 35.0%) | 46.6% (41.6% to 51.4%) |
| The product's past return rate | 16.4% (11.3% to 20.2%) | 26.8% (21.4% to 31.6%) | 44.0% (38.5% to 49.0%) |
| True odds (the ceiling) | 23.9% (20.8% to 26.3%) | 37.5% (33.9% to 40.7%) | 55.3% (51.7% to 58.7%) |

## Twin orders: 58, of 58 customers

31.0% (22.4% to 41.4%) came back. Saying that of every order would give a log loss of 0.619 (0.550 to 0.702).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.461 (0.202 to 0.651) | 0.567 (0.438 to 0.701) | 0.711 (0.524 to 0.910) | 7.5 (5.2 to 10.5) | -7.5 (-10.1 to -4.8) |
| GBM | 0.585 (0.354 to 0.746) | 0.629 (0.494 to 0.776) | 0.666 (0.494 to 0.847) | 6.5 (4.2 to 9.2) | -6.4 (-9.0 to -3.7) |
| Google | 0.563 (0.419 to 0.719) | 0.756 (0.635 to 0.881) | 0.544 (0.414 to 0.692) | 12.3 (8.8 to 18.4) | +9.0 (+3.1 to +15.2) |
| GBM + Google | 0.520 (0.302 to 0.690) | 0.715 (0.575 to 0.859) | 0.733 (0.537 to 0.940) | 12.9 (9.1 to 16.6) | -12.9 (-16.6 to -9.1) |
| GBM, same formula without Google | 0.585 (0.354 to 0.746) | 0.629 (0.494 to 0.776) | 0.731 (0.542 to 0.935) | 11.9 (8.5 to 15.2) | -11.9 (-15.2 to -8.5) |
| GBM, tables only | 0.460 (0.187 to 0.655) | 0.557 (0.418 to 0.696) | 0.724 (0.539 to 0.930) | 8.1 (6.0 to 11.6) | -8.1 (-10.7 to -5.2) |
| GBM told the facts by hand | 0.775 (0.634 to 0.875) | 0.713 (0.573 to 0.856) | 0.574 (0.442 to 0.716) | 4.5 (2.3 to 7.1) | -1.8 (-4.4 to +0.8) |
| Google, tables only | 0.531 (0.318 to 0.697) | 0.585 (0.441 to 0.732) | 0.686 (0.495 to 0.888) | 7.4 (5.4 to 11.2) | -7.4 (-10.1 to -4.6) |
| Average of GBM and Google | 0.606 (0.450 to 0.758) | 0.739 (0.613 to 0.868) | 0.545 (0.428 to 0.671) | 2.4 (1.7 to 7.5) | +1.3 (-2.5 to +5.2) |
| The product's past return rate | 0.517 (0.301 to 0.677) | 0.578 (0.463 to 0.702) | 0.695 (0.511 to 0.896) | 6.5 (4.0 to 9.2) | -6.5 (-9.1 to -3.8) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.815 (0.694 to 0.921) | 0.480 (0.354 to 0.622) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.124 (-0.243 to -0.038) | -0.062 (-0.146 to +0.014) | +0.045 (+0.011 to +0.079) |
| Regression minus Google | -0.102 (-0.393 to +0.132) | -0.189 (-0.357 to -0.040) | +0.167 (-0.015 to +0.349) |
| Regression minus GBM + Google | -0.059 (-0.240 to +0.079) | -0.149 (-0.271 to -0.046) | -0.022 (-0.074 to +0.033) |
| GBM minus Google | +0.022 (-0.223 to +0.228) | -0.126 (-0.282 to +0.018) | +0.122 (-0.046 to +0.288) |
| GBM minus GBM + Google | +0.065 (-0.078 to +0.195) | -0.086 (-0.196 to +0.022) | -0.067 (-0.131 to +0.002) |
| Google minus GBM + Google | +0.043 (-0.133 to +0.241) | +0.040 (-0.074 to +0.166) | -0.189 (-0.368 to -0.003) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.5% (2.2% to 15.1%) | 17.5% (8.6% to 24.7%) | 32.3% (22.5% to 40.1%) |
| GBM | 10.5% (3.8% to 16.0%) | 18.4% (10.7% to 26.7%) | 34.1% (24.4% to 44.0%) |
| Google | 3.0% (1.6% to 9.7%) | 13.3% (6.1% to 19.0%) | 31.7% (23.2% to 39.1%) |
| GBM + Google | 14.2% (10.6% to 16.8%) | 25.5% (16.9% to 29.3%) | 38.5% (29.9% to 46.2%) |
| GBM, same formula without Google | 10.5% (3.8% to 16.0%) | 18.4% (10.7% to 26.7%) | 34.1% (24.4% to 44.0%) |
| GBM, tables only | 9.7% (1.8% to 14.6%) | 16.3% (8.0% to 25.1%) | 32.2% (22.3% to 39.5%) |
| GBM told the facts by hand | 11.8% (8.1% to 16.6%) | 25.0% (18.4% to 29.8%) | 44.2% (35.9% to 50.1%) |
| Google, tables only | 14.8% (6.8% to 16.9%) | 21.3% (12.1% to 29.1%) | 32.3% (24.4% to 40.8%) |
| Average of GBM and Google | 10.5% (4.6% to 13.0%) | 14.9% (10.4% to 22.2%) | 34.6% (25.8% to 42.0%) |
| The product's past return rate | 9.5% (7.2% to 11.3%) | 18.0% (13.0% to 21.0%) | 31.0% (24.1% to 36.6%) |
| True odds (the ceiling) | 15.2% (12.8% to 17.6%) | 28.3% (24.1% to 31.8%) | 48.0% (42.5% to 53.0%) |

## Twins: 29 pairs, 25 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs (few), 25 | All pairs (few), 29 | The other customer told something that is no problem with this product (few), 16 | The other customer told only of something that is over, and said so (few), 2 | The other customer told only of somebody else's problem (few), 7 | The other customer told nothing on the subject (few), 4 |
|---|---|---|---|---|---|---|
| Regression | 44.0% (24.0% to 64.0%) | 37.9% (20.7% to 56.0%) | 50.0% (25.0% to 75.0%) | 50.0% | 28.6% | 0.0% |
| GBM | 68.0% (48.0% to 84.0%) | 62.1% (44.0% to 79.3%) | 68.8% (43.8% to 93.8%) | 50.0% | 71.4% | 25.0% |
| Google | 92.0% (75.0% to 100.0%) | 93.1% (78.0% to 100.0%) | 87.5% (64.0% to 100.0%) | 100.0% | 100.0% | 100.0% |
| GBM + Google | 72.0% (52.0% to 88.0%) | 69.0% (50.8% to 82.8%) | 68.8% (43.8% to 87.5%) | 50.0% | 85.7% | 50.0% |
| GBM, same formula without Google | 68.0% (48.0% to 84.0%) | 62.1% (44.0% to 79.3%) | 68.8% (43.8% to 93.8%) | 50.0% | 71.4% | 25.0% |
| GBM, tables only | 48.0% (28.0% to 68.0%) | 41.4% (24.1% to 59.3%) | 56.2% (31.2% to 81.2%) | 50.0% | 28.6% | 0.0% |
| GBM told the facts by hand | 92.0% (75.0% to 100.0%) | 89.7% (73.6% to 100.0%) | 93.8% (71.7% to 100.0%) | 50.0% | 100.0% | 75.0% |
| Google, tables only | 68.0% (48.0% to 84.0%) | 58.6% (40.7% to 75.9%) | 68.8% (43.8% to 87.5%) | 50.0% | 71.4% | 0.0% |
| Average of GBM and Google | 92.0% (75.0% to 100.0%) | 89.7% (73.6% to 100.0%) | 87.5% (64.0% to 100.0%) | 100.0% | 100.0% | 75.0% |
| The product's past return rate | 50.0% (31.8% to 68.2%) | 50.0% (32.9% to 67.1%) | 50.0% (28.0% to 72.0%) | 50.0% | 50.0% | 50.0% |
| True odds (the ceiling) | 100.0% (86.7% to 100.0%) | 100.0% (88.3% to 100.0%) | 100.0% (80.6% to 100.0%) | 100.0% | 100.0% | 100.0% |
| Google, no photos | 88.0% (70.0% to 100.0%) | 79.3% (61.6% to 93.1%) | 81.2% (57.0% to 100.0%) | 100.0% | 100.0% | 25.0% |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 52.0% (33.5% to 70.0%) | 51.7% (34.4% to 68.6%) |
| More returns refused | 50.0% (31.8% to 68.2%) | 50.0% (32.9% to 67.1%) |
| More text by the customer | 52.0% (32.0% to 72.0%) | 55.2% (37.5% to 72.4%) |
| More conversations | 46.0% (28.3% to 64.7%) | 46.6% (29.9% to 64.0%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told (few) | 7 | 0.86 | 0.86 | 0.61 | 0.79 |
| Runs into something told in words only (few) | 6 | 0.94 | 0.94 | 0.60 | 0.89 |
| Runs into something told by photo only (few) | 0 | - | - | - | - |
| Runs into something told in words and by photo (few) | 1 | - | - | - | - |
| Runs into something never told (few) | 12 | 0.78 (0.42 to 0.93) | 0.74 (0.30 to 0.93) | 0.75 (0.29 to 0.94) | 0.73 (0.29 to 0.90) |
| Runs into nothing | 310 | 0.81 (0.77 to 0.85) | 0.83 (0.79 to 0.86) | 0.74 (0.68 to 0.79) | 0.81 (0.77 to 0.85) |
| False lead: told, but said to be over, or no problem here (few) | 23 | 0.78 (0.43 to 0.94) | 0.79 (0.47 to 0.94) | 0.64 (0.22 to 0.90) | 0.75 (0.39 to 0.94) |
| Last contact by email | 122 | 0.78 (0.67 to 0.85) | 0.80 (0.71 to 0.86) | 0.76 (0.66 to 0.84) | 0.80 (0.70 to 0.86) |
| Last contact by chat | 85 | 0.79 (0.68 to 0.87) | 0.81 (0.70 to 0.88) | 0.74 (0.59 to 0.83) | 0.77 (0.64 to 0.86) |
| Last contact by phone | 122 | 0.83 (0.76 to 0.88) | 0.85 (0.80 to 0.90) | 0.75 (0.66 to 0.82) | 0.83 (0.76 to 0.87) |
| 1 conversation | 51 | 0.80 (0.62 to 0.91) | 0.83 (0.67 to 0.92) | 0.82 (0.66 to 0.91) | 0.84 (0.70 to 0.92) |
| 2 or 3 conversations | 94 | 0.86 (0.79 to 0.91) | 0.86 (0.79 to 0.91) | 0.83 (0.75 to 0.88) | 0.85 (0.78 to 0.90) |
| 4 to 7 conversations | 93 | 0.74 (0.63 to 0.82) | 0.78 (0.69 to 0.84) | 0.63 (0.48 to 0.75) | 0.71 (0.59 to 0.79) |
| 8 or more conversations | 91 | 0.83 (0.74 to 0.89) | 0.83 (0.75 to 0.88) | 0.73 (0.61 to 0.81) | 0.80 (0.70 to 0.87) |
| Was denied a return before | 66 | 0.78 (0.65 to 0.86) | 0.80 (0.68 to 0.87) | 0.66 (0.48 to 0.79) | 0.75 (0.61 to 0.83) |
| Told the shop a fact while being denied a return (few) | 0 | - | - | - | - |
| Never denied a return | 263 | 0.81 (0.75 to 0.86) | 0.83 (0.77 to 0.87) | 0.77 (0.70 to 0.82) | 0.81 (0.75 to 0.85) |
| Had an approved return that was never sent | 81 | 0.71 (0.57 to 0.80) | 0.73 (0.59 to 0.82) | 0.66 (0.50 to 0.77) | 0.71 (0.56 to 0.82) |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent | 248 | 0.83 (0.77 to 0.87) | 0.84 (0.79 to 0.88) | 0.78 (0.71 to 0.83) | 0.82 (0.77 to 0.86) |
| Customer for less than a year | 39 | 0.70 (0.43 to 0.87) | 0.71 (0.46 to 0.86) | 0.71 (0.44 to 0.87) | 0.74 (0.52 to 0.87) |
| Customer for a year or more | 290 | 0.82 (0.77 to 0.86) | 0.84 (0.79 to 0.87) | 0.76 (0.69 to 0.80) | 0.81 (0.75 to 0.84) |
| On sale for less than 3 months (few) | 27 | 0.68 (0.38 to 0.86) | 0.71 (0.40 to 0.86) | 0.55 (0.20 to 0.79) | 0.64 (0.26 to 0.84) |
| On sale for 3 months or more | 302 | 0.82 (0.77 to 0.86) | 0.84 (0.79 to 0.87) | 0.77 (0.71 to 0.81) | 0.81 (0.76 to 0.85) |
| No photo in any conversation | 197 | 0.80 (0.73 to 0.85) | 0.82 (0.76 to 0.87) | 0.75 (0.67 to 0.81) | 0.79 (0.72 to 0.84) |
| At least one photo | 132 | 0.79 (0.69 to 0.85) | 0.81 (0.72 to 0.87) | 0.74 (0.64 to 0.81) | 0.80 (0.71 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only (few) | 25 | 84.0% (65.3% to 96.0%) | 19 | 89.5% (68.6% to 100.0%) | 73.7% (51.2% to 89.5%) |
| told by photo only (few) | 9 | 22.2% | 9 | 100.0% | 33.3% |
| told in words and by photo (few) | 2 | 50.0% | 1 | 100.0% | 100.0% |
| never told (few) | 12 | 8.3% (0.0% to 35.4%) | 0 | - | - |
| told less than 3 months ago (few) | 4 | 75.0% | 1 | 100.0% | 0.0% |
| told 3 to 12 months ago (few) | 7 | 71.4% | 6 | 100.0% | 50.0% |
| told 1 to 2 years ago (few) | 4 | 50.0% | 3 | 100.0% | 66.7% |
| told more than 2 years ago (few) | 21 | 66.7% (45.4% to 85.7%) | 19 | 89.5% (68.6% to 100.0%) | 68.4% (42.1% to 89.5%) |
| told by email (few) | 14 | 64.3% (35.7% to 85.7%) | 13 | 92.3% (66.7% to 100.0%) | 53.8% (23.1% to 84.6%) |
| told by chat (few) | 11 | 45.5% (18.2% to 72.7%) | 8 | 87.5% | 50.0% |
| told by phone (few) | 11 | 90.9% (62.3% to 100.0%) | 8 | 100.0% | 87.5% |
| told no fact while being denied a return | 36 | 66.7% (50.0% to 80.6%) | 29 | 93.1% (78.0% to 100.0%) | 62.1% (44.0% to 79.3%) |
| told a fact while being denied a return (few) | 0 | - | 0 | - | - |
| told no fact about a return approved but never sent | 36 | 66.7% (50.0% to 80.6%) | 29 | 93.1% (78.0% to 100.0%) | 62.1% (44.0% to 79.3%) |
| told a fact about a return approved but never sent (few) | 0 | - | 0 | - | - |
| 1 conversation (few) | 6 | 66.7% | 5 | 80.0% | 60.0% |
| 2 or 3 conversations (few) | 12 | 75.0% (46.8% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 58.3% (31.9% to 83.3%) |
| 4 to 7 conversations (few) | 13 | 61.5% (30.8% to 84.6%) | 9 | 100.0% | 66.7% |
| 8 or more conversations (few) | 5 | 60.0% | 3 | 100.0% | 66.7% |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| low_sugar (few) | 3 | 33.3% | 0 | - | - | 0 | - |
| orders_to_compare (few) | 3 | 0.0% | 2 | 100.0% | 50.0% | 4 | 0.0% |
| tall (few) | 3 | 33.3% | 3 | 100.0% | 100.0% | 2 | 0.0% |
| between_sizes (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 2 | 0.0% |
| hates_assembly (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 0 | - |
| iphone_home (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| no_apps (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 0 | - |
| wide_feet (few) | 2 | 100.0% | 2 | 100.0% | 50.0% | 0 | - |
| android_home (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| big_dog (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| fragrance_sensitive (few) | 1 | 100.0% | 0 | - | - | 0 | - |
| gluten_free (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 1 | 0.0% |
| hates_synthetics (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 8 | 25.0% |
| heavy_chewer (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 1 | 0.0% |
| helps_parent (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 3 | 0.0% |
| induction_hob (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| no_drilling (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 0 | - |
| no_plastic_food (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 0 | - |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 0 | - |
| one_event (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 0 | - |
| sleeps_hot (few) | 1 | 100.0% | 0 | - | - | 0 | - |
| small_hands (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| tiny_counter (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 1 | 0.0% |
| vegan (few) | 1 | 100.0% | 0 | - | - | 1 | 0.0% |
| wool_itch (few) | 1 | 100.0% | 0 | - | - | 1 | 0.0% |
| back_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| nickel_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| no_caffeine (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| noise_sensitive (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| old_tv (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| partner_vetoes (few) | 0 | - | 0 | - | - | 4 | 0.0% |
| petite (few) | 0 | - | 0 | - | - | 4 | 0.0% |
| picky_cat (few) | 0 | - | 0 | - | - | 0 | - |
| sleeping_baby (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 316 | 7 | 0.908 (0.698 to 1.000) | 57.1% | 1.0% (0.0% to 2.8%) |
| twins | 58 | 29 | 0.927 (0.853 to 0.982) | 69.0% (50.8% to 86.2%) | 6.9% (0.0% to 22.0%) |

### What the photos add

Everyday orders with a photo in view, 132: ranking score 0.744 (0.642 to 0.816) with photos, 0.751 (0.653 to 0.820) without, difference -0.008 (-0.036 to +0.018).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only (few) | 19 | 89.5% (68.6% to 100.0%) | 89.5% (68.6% to 100.0%) | +0.0 (-13.3 to +13.3) |
| told by photo only (few) | 9 | 100.0% | 55.6% | +44.4 |
| told in words and by photo (few) | 1 | 100.0% | 100.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 9 | 4 | -0.08 (-0.58 to +0.56) | -0.17 (-0.67 to +0.40) | -0.24 (-0.72 to +0.40) |
| twins, over or somebody else's, against all others | 9 | 20 | -0.23 (-0.74 to +0.28) | -0.25 (-0.63 to +0.17) | -0.32 (-0.68 to +0.10) |
| twins, over | 2 | 4 | -0.36 | -0.21 | -0.31 |
| twins, somebody else's | 7 | 4 | -0.03 (-0.55 to +1.35) | -0.19 (-0.64 to +1.22) | -0.24 (-0.68 to +1.14) |
| twins, no problem with this product | 16 | 4 | +0.20 (-0.19 to +0.66) | +0.10 (-0.31 to +0.53) | +0.10 (-0.31 to +0.53) |
| everyday, any | 20 | 277 | +0.07 (-0.15 to +0.34) | -0.03 (-0.27 to +0.21) | -0.03 (-0.28 to +0.21) |
| everyday, over | 0 | 277 | - | - | - |
| everyday, no problem with this product | 20 | 277 | +0.07 (-0.15 to +0.34) | -0.03 (-0.27 to +0.21) | -0.03 (-0.28 to +0.21) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 391 | 0 | 0 | 2,750,651 | 5,372 | 41,484 | 0.65 |
| test | tables | 388 | 0 | 0 | 1,615,092 | 3,252 | 22,357 | 0.47 |
| test | no_photos | 159 | 0 | 0 | 1,408,832 | 7,754 | 39,844 | 0.58 |
| past | messy | 300 | 0 | 0 | 1,353,422 | 3,564 | 24,806 | 0.53 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KSW64QEAMMW | High-Speed Blender, 64 oz | 12% | 18% | 54% | 10% | 36% | no |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 16% | 26% | no |
| Twins: told something that is no problem with this product | KW7SACBACGA | Bluetooth Item Trackers for iPhone, 4-Pack | 24% | 25% | 15% | 12% | 25% | no |
| Twins: told only old news or somebody else's problem | K6GABQX2E82 | High-Speed Blender, 64 oz | 14% | 12% | 14% | 10% | 24% | no |
| Twins: told nothing on the subject | KE8WPZZFRPF | Machine Washable Pet Bed, 24 in | 13% | 14% | 14% | 12% | 7% | no |
| Everyday: runs into something told in words | KQTH45GSFZH | Salted Caramels in Tin, 1 lb | 8% | 8% | 30% | 7% | 31% | no |
| Everyday: runs into something a photo showed | KC8EH7RKCEH | Bed Pillows, Standard, 2-Pack | 7% | 6% | 6% | 7% | 10% | yes |
| Everyday: runs into something never told | K6RVCP8JJRJ | Men's Pleated Wool Trousers | 37% | 36% | 38% | 16% | 59% | yes |
| Everyday: a false lead | K4JYC42MPBR | Men's Corduroy Overshirt | 15% | 16% | 12% | 10% | 10% | no |
| Everyday: runs into nothing and came back | KYWDFTSKP54 | Machine Washable Pet Bed, 24 in | 17% | 19% | 16% | 10% | 15% | yes |
| Everyday: runs into nothing and was kept | KHSQ3YBS63Y | Stainless Steel Cookware Set, 10 Pieces | 11% | 10% | 12% | 9% | 4% | no |
