# Report: live-test

> **PROVISIONAL: 5,155 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 2,620 of 9,410 past orders.**

Made 2026-12-30 02:06 UTC from 5,155 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.084 (-0.095 to -0.073), n = 4,383 of 2,496 customers<br>What M1 can show is limited: 82 of these orders (1.9% (1.5% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.009 to 0.018) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.093 to -0.071), n = 4,383 of 2,496 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score +0.000 (-0.001 to +0.001), n = 4,383 of 2,496 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: +0.000 (-0.008 to +0.008). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.033 to -0.018), n = 4,383 of 2,496 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.3% (81.0% to 89.1%), n = 313<br>Google minus GBM, hard twins: right twins +6.4 (+1.0 to +11.8) points, n = 313<br>Hard pairs whose other customer told of something harmless here, 202: Google 82.2% (76.3% to 87.6%), GBM 76.7% (70.4% to 82.7%).<br>Hard pairs whose other customer told of something over, and said so, 55: Google 96.4% (87.7% to 100.0%), GBM 83.6% (71.7% to 92.7%).<br>Of these, an agent answered that it does not stand in the way, 31: Google 93.5% (79.3% to 100.0%), GBM 77.4% (60.2% to 90.3%).<br>Of these, an agent did not answer that it does not stand in the way (few), 24: Google 100.0% (86.2% to 100.0%), GBM 91.7% (74.2% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 56: Google 85.7% (74.3% to 94.6%), GBM 82.1% (70.2% to 91.1%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (2.9 to 3.8) points, n = 4,383 of 2,496 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+2.9 to +3.8) points, n = 4,383 of 2,496 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 76.6% (62.8% to 87.3%), n = 47<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 68.1% (53.8% to 80.8%), n = 47<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +8.5 (-1.5 to +19.1) points, n = 47<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 47 pairs: 76.6% (62.8% to 87.3%) with photos, 68.1% (53.8% to 80.8%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 27 pairs (few) remain without the 20 in which a customer's words describe another view than the picture: 74.1% (55.3% to 88.9%) with photos, 66.7% (47.8% to 85.2%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 53 hard pairs told by photo only: 79.2% (66.5% to 90.6%) with photos, 71.7% (58.4% to 83.0%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.7% (42.4% to 68.2%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.052 (-0.210 to 0.100), n = 73 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.002 (-0.001 to +0.004), n = 4,383 of 2,496 customers<br>The gain is too small to matter. |

## Everyday orders: 4,383, of 2,496 customers

Orders of one customer are alike, so they tell as much as 3,344 independent orders would about the true odds, and as 4,300 about what came back.

14.0% (13.0% to 15.1%) came back. Saying that of every order would give a log loss of 0.405 (0.387 to 0.425).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.825 (0.813 to 0.837) | 0.748 (0.729 to 0.768) | 0.355 (0.337 to 0.373) | 0.3 (0.2 to 0.7) | +0.3 (-0.1 to +0.7) |
| GBM | 0.836 (0.825 to 0.847) | 0.750 (0.731 to 0.771) | 0.354 (0.336 to 0.373) | 0.4 (0.3 to 0.8) | +0.2 (-0.2 to +0.5) |
| Google | 0.752 (0.737 to 0.766) | 0.724 (0.702 to 0.745) | 0.374 (0.357 to 0.392) | 3.4 (2.9 to 3.8) | +3.4 (+2.9 to +3.8) |
| GBM + Google | 0.836 (0.825 to 0.847) | 0.751 (0.731 to 0.770) | 0.355 (0.337 to 0.375) | 1.1 (0.8 to 1.5) | -0.8 (-1.2 to -0.5) |
| GBM, same formula without Google | 0.836 (0.825 to 0.847) | 0.750 (0.731 to 0.771) | 0.355 (0.337 to 0.374) | 1.0 (0.7 to 1.4) | -0.9 (-1.2 to -0.5) |
| GBM, tables only | 0.835 (0.823 to 0.846) | 0.748 (0.728 to 0.768) | 0.356 (0.338 to 0.374) | 0.4 (0.3 to 0.8) | +0.3 (-0.1 to +0.6) |
| GBM told the facts by hand | 0.838 (0.827 to 0.849) | 0.755 (0.735 to 0.774) | 0.352 (0.334 to 0.371) | 0.4 (0.3 to 0.8) | +0.1 (-0.2 to +0.5) |
| Google, tables only | 0.778 (0.764 to 0.791) | 0.730 (0.709 to 0.751) | 0.365 (0.346 to 0.383) | 1.2 (0.9 to 1.6) | +1.1 (+0.7 to +1.4) |
| Average of GBM and Google | 0.810 (0.798 to 0.822) | 0.742 (0.721 to 0.762) | 0.359 (0.342 to 0.377) | 1.8 (1.4 to 2.1) | +1.8 (+1.4 to +2.1) |
| The product's past return rate | 0.763 (0.748 to 0.778) | 0.724 (0.703 to 0.746) | 0.366 (0.347 to 0.385) | 0.4 (0.2 to 0.8) | +0.2 (-0.2 to +0.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.790 to 0.829) | 0.316 (0.299 to 0.336) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.015 to -0.007) | -0.002 (-0.006 to +0.002) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.062 to +0.084) | +0.024 (+0.014 to +0.036) | -0.019 (-0.025 to -0.013) |
| Regression minus GBM + Google | -0.011 (-0.015 to -0.007) | -0.002 (-0.007 to +0.002) | -0.000 (-0.003 to +0.002) |
| GBM minus Google | +0.084 (+0.073 to +0.095) | +0.027 (+0.017 to +0.038) | -0.020 (-0.026 to -0.014) |
| GBM minus GBM + Google | -0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.001) | -0.001 (-0.002 to +0.000) |
| Google minus GBM + Google | -0.084 (-0.094 to -0.074) | -0.027 (-0.037 to -0.017) | +0.019 (+0.012 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.7% (14.6% to 16.7%) | 28.0% (26.7% to 29.3%) | 46.2% (44.8% to 47.6%) |
| GBM | 16.1% (15.0% to 17.1%) | 28.7% (27.3% to 29.9%) | 47.1% (45.7% to 48.6%) |
| Google | 13.7% (12.7% to 14.9%) | 25.9% (24.5% to 27.2%) | 43.2% (41.8% to 44.8%) |
| GBM + Google | 16.1% (15.1% to 17.2%) | 28.4% (27.3% to 29.9%) | 47.2% (46.0% to 48.8%) |
| GBM, same formula without Google | 16.1% (15.0% to 17.1%) | 28.7% (27.3% to 29.9%) | 47.1% (45.7% to 48.6%) |
| GBM, tables only | 16.1% (14.9% to 17.0%) | 28.0% (26.8% to 29.3%) | 46.7% (45.3% to 48.2%) |
| GBM told the facts by hand | 16.6% (15.5% to 17.6%) | 28.7% (27.6% to 30.1%) | 47.4% (46.0% to 48.9%) |
| Google, tables only | 15.0% (13.9% to 16.0%) | 26.1% (24.9% to 27.5%) | 44.0% (42.5% to 45.6%) |
| Average of GBM and Google | 15.7% (14.6% to 16.7%) | 26.8% (25.5% to 28.2%) | 45.8% (44.5% to 47.5%) |
| The product's past return rate | 13.2% (12.1% to 14.3%) | 23.7% (22.4% to 25.2%) | 42.6% (41.1% to 44.2%) |
| True odds (the ceiling) | 25.1% (24.4% to 25.8%) | 39.2% (38.2% to 40.2%) | 56.6% (55.6% to 57.6%) |

## Twin orders: 772, of 772 customers

27.2% (24.3% to 30.3%) came back. Saying that of every order would give a log loss of 0.585 (0.557 to 0.616).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.518 (0.471 to 0.564) | 0.623 (0.580 to 0.664) | 0.607 (0.558 to 0.660) | 8.7 (8.0 to 9.5) | -8.7 (-9.5 to -8.0) |
| GBM | 0.656 (0.618 to 0.692) | 0.662 (0.618 to 0.704) | 0.576 (0.531 to 0.625) | 7.1 (6.4 to 7.9) | -7.1 (-7.9 to -6.4) |
| Google | 0.615 (0.574 to 0.654) | 0.662 (0.622 to 0.702) | 0.625 (0.585 to 0.667) | 9.6 (8.5 to 11.2) | +9.2 (+7.6 to +10.9) |
| GBM + Google | 0.686 (0.650 to 0.721) | 0.673 (0.629 to 0.716) | 0.574 (0.530 to 0.624) | 8.0 (7.2 to 8.8) | -8.0 (-8.8 to -7.2) |
| GBM, same formula without Google | 0.656 (0.618 to 0.692) | 0.662 (0.618 to 0.704) | 0.585 (0.537 to 0.636) | 8.7 (8.0 to 9.5) | -8.7 (-9.5 to -8.0) |
| GBM, tables only | 0.519 (0.472 to 0.565) | 0.615 (0.572 to 0.656) | 0.612 (0.563 to 0.667) | 9.2 (8.5 to 10.0) | -9.2 (-10.0 to -8.5) |
| GBM told the facts by hand | 0.789 (0.762 to 0.814) | 0.713 (0.670 to 0.753) | 0.531 (0.495 to 0.570) | 2.0 (1.4 to 2.9) | -1.8 (-2.6 to -1.0) |
| Google, tables only | 0.513 (0.463 to 0.560) | 0.622 (0.579 to 0.664) | 0.604 (0.556 to 0.655) | 7.3 (6.5 to 8.3) | -6.7 (-7.5 to -5.8) |
| Average of GBM and Google | 0.674 (0.637 to 0.709) | 0.679 (0.639 to 0.721) | 0.548 (0.516 to 0.583) | 3.2 (2.5 to 4.3) | +1.0 (+0.0 to +2.1) |
| The product's past return rate | 0.469 (0.420 to 0.517) | 0.595 (0.554 to 0.637) | 0.620 (0.569 to 0.673) | 8.9 (8.1 to 9.8) | -8.9 (-9.8 to -8.1) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.792 (0.756 to 0.826) | 0.475 (0.437 to 0.515) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.138 (-0.162 to -0.117) | -0.039 (-0.058 to -0.020) | +0.031 (+0.021 to +0.042) |
| Regression minus Google | -0.097 (-0.148 to -0.045) | -0.039 (-0.083 to +0.004) | -0.018 (-0.070 to +0.038) |
| Regression minus GBM + Google | -0.168 (-0.194 to -0.144) | -0.050 (-0.071 to -0.030) | +0.033 (+0.023 to +0.043) |
| GBM minus Google | +0.041 (-0.003 to +0.084) | -0.000 (-0.041 to +0.038) | -0.050 (-0.096 to +0.002) |
| GBM minus GBM + Google | -0.030 (-0.035 to -0.025) | -0.011 (-0.015 to -0.007) | +0.001 (-0.002 to +0.004) |
| Google minus GBM + Google | -0.071 (-0.112 to -0.029) | -0.011 (-0.047 to +0.028) | +0.051 (+0.001 to +0.098) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.7% (8.4% to 10.7%) | 17.8% (15.9% to 19.7%) | 30.1% (28.1% to 32.3%) |
| GBM | 10.4% (9.3% to 11.5%) | 20.3% (18.8% to 22.1%) | 35.0% (32.8% to 36.8%) |
| Google | 7.3% (6.2% to 8.4%) | 16.1% (14.4% to 17.7%) | 30.2% (28.2% to 32.5%) |
| GBM + Google | 10.8% (9.7% to 12.0%) | 20.6% (19.1% to 22.2%) | 35.5% (33.6% to 37.6%) |
| GBM, same formula without Google | 10.4% (9.3% to 11.5%) | 20.3% (18.8% to 22.1%) | 35.0% (32.8% to 36.8%) |
| GBM, tables only | 9.4% (8.4% to 10.8%) | 17.4% (15.4% to 19.4%) | 30.2% (28.1% to 32.5%) |
| GBM told the facts by hand | 11.4% (10.5% to 12.4%) | 22.1% (20.9% to 23.6%) | 39.0% (37.2% to 40.9%) |
| Google, tables only | 7.9% (6.7% to 9.4%) | 17.1% (15.2% to 18.7%) | 31.7% (29.5% to 33.7%) |
| Average of GBM and Google | 11.3% (10.0% to 12.2%) | 19.3% (17.5% to 20.8%) | 33.0% (31.1% to 35.2%) |
| The product's past return rate | 8.8% (7.9% to 9.6%) | 16.3% (15.0% to 17.4%) | 30.1% (28.1% to 31.6%) |
| True odds (the ceiling) | 14.4% (13.8% to 15.0%) | 26.2% (25.2% to 27.2%) | 45.6% (44.2% to 47.1%) |

## Twins: 386 pairs, 313 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 313 | All pairs, 386 | The other customer told something that is no problem with this product, 202 | The other customer told only of something that is over, and said so, 55 | The other customer told only of somebody else's problem, 56 | The other customer told nothing on the subject, 73 |
|---|---|---|---|---|---|---|
| Regression | 52.7% (47.2% to 58.5%) | 50.3% (45.3% to 55.2%) | 52.0% (45.1% to 58.8%) | 60.0% (46.8% to 72.7%) | 48.2% (35.7% to 61.0%) | 39.7% (28.8% to 52.0%) |
| GBM | 78.9% (74.1% to 83.4%) | 73.6% (69.0% to 78.0%) | 76.7% (70.4% to 82.7%) | 83.6% (71.7% to 92.7%) | 82.1% (70.2% to 91.1%) | 50.7% (39.5% to 63.0%) |
| Google | 85.3% (81.0% to 89.1%) | 84.7% (80.8% to 88.1%) | 82.2% (76.3% to 87.1%) | 96.4% (87.7% to 100.0%) | 85.7% (74.3% to 94.6%) | 82.2% (71.9% to 90.4%) |
| GBM + Google | 85.0% (80.6% to 88.8%) | 81.6% (77.4% to 85.5%) | 83.2% (77.4% to 88.1%) | 85.5% (73.8% to 94.5%) | 91.1% (80.7% to 98.2%) | 67.1% (55.7% to 78.1%) |
| GBM, same formula without Google | 78.9% (74.1% to 83.4%) | 73.6% (69.0% to 78.0%) | 76.7% (70.4% to 82.7%) | 83.6% (71.7% to 92.7%) | 82.1% (70.2% to 91.1%) | 50.7% (39.5% to 63.0%) |
| GBM, tables only | 54.3% (48.8% to 59.8%) | 50.5% (45.6% to 55.5%) | 51.0% (44.1% to 57.9%) | 63.6% (50.4% to 76.4%) | 57.1% (44.1% to 69.6%) | 34.2% (24.4% to 45.7%) |
| GBM told the facts by hand | 95.5% (92.6% to 97.5%) | 94.3% (91.5% to 96.6%) | 99.0% (96.5% to 100.0%) | 80.0% (67.6% to 90.9%) | 98.2% (90.5% to 100.0%) | 89.0% (79.8% to 95.9%) |
| Google, tables only | 56.9% (51.3% to 62.3%) | 53.4% (48.4% to 58.3%) | 51.0% (44.1% to 57.9%) | 72.7% (59.8% to 83.6%) | 62.5% (49.4% to 75.0%) | 38.4% (27.4% to 49.8%) |
| Average of GBM and Google | 87.9% (83.8% to 91.4%) | 86.3% (82.5% to 89.6%) | 85.6% (80.1% to 90.6%) | 94.5% (85.2% to 100.0%) | 89.3% (78.5% to 96.4%) | 79.5% (68.8% to 87.7%) |
| The product's past return rate | 50.0% (44.5% to 55.5%) | 50.0% (45.0% to 55.0%) | 50.0% (43.2% to 56.8%) | 50.0% (37.2% to 62.8%) | 50.0% (37.3% to 62.7%) | 50.0% (38.8% to 61.2%) |
| True odds (the ceiling) | 97.4% (95.0% to 99.0%) | 97.7% (95.6% to 99.0%) | 98.0% (95.0% to 99.5%) | 100.0% (93.5% to 100.0%) | 92.9% (83.0% to 98.2%) | 98.6% (92.6% to 100.0%) |
| Google, no photos | 84.0% (79.6% to 88.2%) | 81.9% (77.7% to 85.8%) | 79.7% (73.6% to 85.2%) | 96.4% (87.7% to 100.0%) | 87.5% (76.4% to 96.4%) | 72.6% (61.4% to 82.2%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (44.6% to 55.7%) | 50.3% (45.3% to 55.2%) |
| More returns refused | 49.8% (44.3% to 55.4%) | 50.0% (45.0% to 55.0%) |
| More text by the customer | 54.5% (48.9% to 60.1%) | 52.8% (47.9% to 58.0%) |
| More conversations | 51.9% (46.4% to 57.4%) | 50.0% (45.0% to 55.0%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 82 | 0.72 (0.58 to 0.83) | 0.75 (0.61 to 0.85) | 0.44 (0.24 to 0.61) | 0.76 (0.62 to 0.86) |
| Runs into something told in words only | 70 | 0.72 (0.54 to 0.84) | 0.75 (0.60 to 0.86) | 0.38 (0.16 to 0.57) | 0.75 (0.60 to 0.86) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 11 | 0.66 (0.08 to 0.94) | 0.75 (0.16 to 0.98) | 0.70 (0.06 to 0.97) | 0.76 (0.16 to 1.00) |
| Runs into something never told | 110 | 0.70 (0.58 to 0.80) | 0.71 (0.59 to 0.80) | 0.68 (0.57 to 0.78) | 0.71 (0.60 to 0.81) |
| Runs into nothing | 4,191 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.73 to 0.76) | 0.84 (0.82 to 0.85) |
| False lead: told, but said to be over, or no problem here | 365 | 0.86 (0.82 to 0.89) | 0.85 (0.81 to 0.89) | 0.73 (0.67 to 0.78) | 0.85 (0.81 to 0.89) |
| Last contact by email | 1,553 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by chat | 1,075 | 0.81 (0.78 to 0.83) | 0.82 (0.79 to 0.85) | 0.74 (0.71 to 0.77) | 0.82 (0.80 to 0.85) |
| Last contact by phone | 1,755 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 760 | 0.77 (0.74 to 0.81) | 0.79 (0.75 to 0.82) | 0.74 (0.70 to 0.78) | 0.79 (0.76 to 0.82) |
| 2 or 3 conversations | 1,185 | 0.82 (0.80 to 0.85) | 0.83 (0.81 to 0.85) | 0.76 (0.73 to 0.79) | 0.83 (0.81 to 0.85) |
| 4 to 7 conversations | 1,236 | 0.82 (0.79 to 0.84) | 0.83 (0.81 to 0.85) | 0.74 (0.71 to 0.77) | 0.83 (0.81 to 0.85) |
| 8 or more conversations | 1,202 | 0.87 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.74 to 0.79) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 854 | 0.84 (0.81 to 0.86) | 0.85 (0.82 to 0.87) | 0.74 (0.70 to 0.78) | 0.85 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 16 | 0.79 (0.44 to 0.94) | 0.82 (0.42 to 0.96) | 0.56 (-0.02 to 0.89) | 0.82 (0.42 to 0.96) |
| Never denied a return | 3,529 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.85) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Had an approved return that was never sent | 900 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.87) | 0.76 (0.72 to 0.79) | 0.84 (0.82 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 7 | 0.54 | 0.57 | 0.75 | 0.57 |
| No approved return left unsent | 3,483 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Customer for less than a year | 545 | 0.75 (0.71 to 0.79) | 0.75 (0.71 to 0.79) | 0.69 (0.63 to 0.74) | 0.75 (0.71 to 0.79) |
| Customer for a year or more | 3,838 | 0.83 (0.82 to 0.84) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.77) | 0.85 (0.83 to 0.86) |
| On sale for less than 3 months | 262 | 0.72 (0.64 to 0.78) | 0.75 (0.68 to 0.81) | 0.62 (0.53 to 0.69) | 0.75 (0.68 to 0.81) |
| On sale for 3 months or more | 4,121 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 2,712 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 1,671 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.74 to 0.79) | 0.85 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 358 | 76.0% (71.3% to 80.2%) | 295 | 87.1% (82.8% to 90.8%) | 81.7% (76.9% to 85.8%) |
| told by photo only | 80 | 42.5% (31.2% to 53.8%) | 79 | 75.9% (65.5% to 84.8%) | 43.0% (31.6% to 54.4%) |
| told in words and by photo (few) | 23 | 78.3% (57.8% to 95.5%) | 12 | 83.3% (55.2% to 100.0%) | 75.0% (46.8% to 100.0%) |
| never told | 106 | 1.9% (0.0% to 6.6%) | 0 | - | - |
| told less than 3 months ago | 37 | 67.6% (51.2% to 82.9%) | 16 | 100.0% (80.6% to 100.0%) | 75.0% (50.0% to 93.8%) |
| told 3 to 12 months ago | 104 | 75.0% (65.9% to 83.7%) | 87 | 88.5% (80.1% to 94.2%) | 70.1% (59.8% to 79.3%) |
| told 1 to 2 years ago | 110 | 69.1% (59.9% to 77.3%) | 94 | 85.1% (76.5% to 92.5%) | 83.0% (74.1% to 89.4%) |
| told more than 2 years ago | 210 | 69.0% (62.5% to 75.1%) | 189 | 81.5% (75.3% to 86.8%) | 70.4% (63.5% to 76.7%) |
| told by email | 184 | 66.3% (59.2% to 72.8%) | 160 | 82.5% (75.9% to 87.6%) | 70.6% (63.1% to 77.5%) |
| told by chat | 124 | 69.3% (60.6% to 77.3%) | 99 | 82.8% (74.2% to 89.9%) | 66.7% (56.6% to 75.8%) |
| told by phone | 153 | 75.8% (68.5% to 82.3%) | 127 | 89.0% (82.3% to 94.5%) | 82.7% (75.2% to 89.0%) |
| told no fact while being denied a return | 441 | 70.1% (65.6% to 74.2%) | 367 | 85.3% (81.3% to 88.8%) | 73.0% (68.3% to 77.7%) |
| told a fact while being denied a return (few) | 20 | 75.0% (53.1% to 90.1%) | 19 | 73.7% (51.2% to 94.7%) | 84.2% (62.4% to 100.0%) |
| told no fact about a return approved but never sent | 453 | 70.4% (66.0% to 74.8%) | 382 | 84.8% (80.9% to 88.5%) | 73.6% (68.9% to 77.8%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 73 | 69.9% (58.6% to 80.8%) | 63 | 85.7% (75.0% to 93.7%) | 76.2% (64.4% to 85.7%) |
| 2 or 3 conversations | 155 | 74.2% (66.8% to 81.3%) | 142 | 83.8% (76.9% to 89.4%) | 71.8% (63.9% to 79.6%) |
| 4 to 7 conversations | 139 | 68.3% (60.2% to 76.3%) | 116 | 85.3% (77.8% to 91.4%) | 81.0% (73.0% to 87.9%) |
| 8 or more conversations | 94 | 67.0% (56.8% to 76.0%) | 65 | 84.6% (73.9% to 93.8%) | 61.5% (49.2% to 73.9%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| petite | 35 | 57.1% (40.0% to 72.3%) | 26 | 84.6% (66.5% to 96.2%) | 65.4% (46.2% to 84.6%) | 41 | 4.9% (0.0% to 16.2%) |
| orders_to_compare | 34 | 5.9% (0.0% to 19.1%) | 22 | 59.1% (36.4% to 77.3%) | 81.8% (61.5% to 95.5%) | 69 | 1.5% (0.0% to 7.8%) |
| tall | 34 | 58.8% (42.2% to 73.6%) | 26 | 76.9% (58.0% to 92.3%) | 65.4% (46.2% to 80.8%) | 25 | 0.0% (0.0% to 14.3%) |
| iphone_home (few) | 29 | 72.4% (54.3% to 89.7%) | 27 | 92.6% (76.6% to 100.0%) | 96.3% (81.7% to 100.0%) | 39 | 0.0% (0.0% to 9.0%) |
| hates_assembly (few) | 21 | 42.9% (23.8% to 66.7%) | 20 | 70.0% (48.1% to 90.0%) | 60.0% (38.7% to 80.0%) | 5 | 0.0% |
| android_home (few) | 20 | 90.0% (69.9% to 100.0%) | 18 | 94.4% (74.2% to 100.0%) | 100.0% (82.4% to 100.0%) | 31 | 0.0% (0.0% to 11.0%) |
| hates_synthetics (few) | 20 | 80.0% (58.1% to 95.2%) | 17 | 94.1% (73.0% to 100.0%) | 88.2% (65.7% to 100.0%) | 60 | 3.3% (0.0% to 11.4%) |
| no_apps (few) | 20 | 95.0% (76.4% to 100.0%) | 20 | 100.0% (83.9% to 100.0%) | 95.0% (76.4% to 100.0%) | 9 | 0.0% |
| wide_feet (few) | 20 | 100.0% (83.9% to 100.0%) | 16 | 87.5% (64.0% to 100.0%) | 75.0% (50.5% to 93.8%) | 18 | 5.6% (0.0% to 25.9%) |
| wool_itch (few) | 17 | 100.0% (81.6% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 69.2% (38.5% to 92.3%) | 38 | 0.0% (0.0% to 9.2%) |
| low_sugar (few) | 14 | 85.7% (60.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 70.0% (39.7% to 100.0%) | 9 | 0.0% |
| no_drilling (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 76.9% (49.7% to 100.0%) | 15 | 0.0% (0.0% to 20.4%) |
| sleeps_hot (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 76.9% (49.7% to 100.0%) | 9 | 11.1% |
| tiny_counter (few) | 13 | 76.9% (49.7% to 100.0%) | 13 | 76.9% (49.7% to 100.0%) | 53.8% (23.1% to 76.9%) | 18 | 0.0% (0.0% to 17.6%) |
| vegan (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 100.0% | 100.0% | 20 | 15.0% (0.0% to 36.0%) |
| helps_parent (few) | 12 | 8.3% (0.0% to 35.4%) | 10 | 50.0% (20.0% to 80.0%) | 50.0% (20.0% to 80.0%) | 24 | 0.0% (0.0% to 14.9%) |
| between_sizes (few) | 11 | 72.7% (43.4% to 100.0%) | 9 | 88.9% | 66.7% | 42 | 11.9% (2.4% to 25.0%) |
| induction_hob (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 66.7% | 12 | 0.0% (0.0% to 25.9%) |
| nickel_allergy (few) | 10 | 90.0% (59.6% to 100.0%) | 8 | 87.5% | 50.0% | 7 | 0.0% |
| fragrance_sensitive (few) | 9 | 100.0% | 7 | 100.0% | 57.1% | 11 | 0.0% (0.0% to 27.8%) |
| no_plastic_food (few) | 9 | 100.0% | 9 | 88.9% | 77.8% | 7 | 0.0% |
| partner_vetoes (few) | 9 | 44.4% | 4 | 100.0% | 50.0% | 28 | 0.0% (0.0% to 12.9%) |
| small_hands (few) | 9 | 66.7% | 9 | 77.8% | 55.6% | 4 | 0.0% |
| big_dog (few) | 8 | 100.0% | 7 | 71.4% | 57.1% | 8 | 0.0% |
| no_outdoor_space (few) | 8 | 100.0% | 5 | 100.0% | 80.0% | 9 | 0.0% |
| one_event (few) | 7 | 14.3% | 7 | 85.7% | 42.9% | 16 | 0.0% (0.0% to 22.8%) |
| gluten_free (few) | 5 | 100.0% | 4 | 100.0% | 75.0% | 10 | 0.0% (0.0% to 27.8%) |
| heavy_chewer (few) | 5 | 80.0% | 5 | 100.0% | 40.0% | 8 | 12.5% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 10 | 0.0% (0.0% to 27.8%) |
| old_wiring (few) | 5 | 20.0% | 5 | 60.0% | 60.0% | 4 | 0.0% |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 8 | 12.5% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 9 | 11.1% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 8 | 0.0% |
| narrow_feet (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 15 | 0.0% (0.0% to 20.4%) |
| picky_cat (few) | 3 | 66.7% | 3 | 66.7% | 100.0% | 7 | 14.3% |
| weak_wifi (few) | 3 | 100.0% | 3 | 66.7% | 100.0% | 3 | 0.0% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 5 | 20.0% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| noise_sensitive (few) | 2 | 50.0% | 2 | 50.0% | 0.0% | 8 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 4 | 25.0% |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| wrist_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 4,178 | 75 | 0.952 (0.927 to 0.971) | 61.3% (49.8% to 72.6%) | 0.9% (0.7% to 1.3%) |
| twins | 772 | 386 | 0.922 (0.902 to 0.940) | 72.0% (67.3% to 76.4%) | 2.6% (1.0% to 4.7%) |

### What the photos add

Everyday orders with a photo in view, 1,671: ranking score 0.765 (0.741 to 0.787) with photos, 0.776 (0.753 to 0.796) without, difference -0.011 (-0.018 to -0.003).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 295 | 87.1% (82.8% to 90.8%) | 87.5% (83.2% to 91.2%) | -0.3 (-1.9 to +1.1) |
| told by photo only | 79 | 75.9% (65.5% to 84.8%) | 60.8% (49.4% to 70.9%) | +15.2 (+6.5 to +24.1) |
| told in words and by photo (few) | 12 | 83.3% (55.2% to 100.0%) | 83.3% (55.2% to 100.0%) | +0.0 (-25.8 to +25.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 111 | 73 | -0.05 (-0.21 to +0.10) | +0.02 (-0.10 to +0.13) | -0.03 (-0.15 to +0.09) |
| twins, over or somebody else's, against all others | 111 | 275 | -0.16 (-0.29 to -0.04) | -0.03 (-0.13 to +0.06) | -0.07 (-0.18 to +0.02) |
| twins, over | 55 | 73 | -0.14 (-0.31 to +0.04) | +0.01 (-0.12 to +0.14) | -0.07 (-0.19 to +0.06) |
| twins, somebody else's | 56 | 73 | +0.03 (-0.15 to +0.23) | +0.02 (-0.14 to +0.18) | +0.01 (-0.16 to +0.17) |
| twins, no problem with this product | 202 | 73 | +0.15 (+0.02 to +0.30) | +0.07 (-0.04 to +0.19) | +0.06 (-0.06 to +0.18) |
| everyday, any | 338 | 3659 | +0.09 (+0.00 to +0.17) | +0.03 (-0.04 to +0.09) | +0.03 (-0.04 to +0.09) |
| everyday, over | 11 | 3659 | -0.17 (-0.52 to +0.23) | +0.11 (-0.18 to +0.45) | +0.01 (-0.24 to +0.31) |
| everyday, no problem with this product | 329 | 3659 | +0.09 (+0.01 to +0.18) | +0.03 (-0.04 to +0.09) | +0.03 (-0.04 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 5,156 | 0 | 0 | 35,652,847 | 5,226 | 41,484 | 0.63 |
| test | tables | 5,156 | 0 | 0 | 21,401,354 | 3,257 | 24,889 | 0.48 |
| test | no_photos | 1,970 | 0 | 0 | 17,963,645 | 7,898 | 39,844 | 0.58 |
| past | messy | 2,620 | 0 | 0 | 11,157,503 | 3,218 | 27,240 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K8Y2Z2NM58A | Streaming Stick 4K+, Voice Remote | 9% | 17% | 50% | 18% | 38% | no |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 21% | 26% | no |
| Twins: told something that is no problem with this product | KSCMM697BD5 | Streaming Stick 4K+, Voice Remote | 7% | 9% | 22% | 9% | 11% | no |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 16% | 26% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 17% | 7% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 30% | 70% | yes |
| Everyday: runs into something a photo showed | KCP9WZ9Y36A | Women's Single-Breasted Blazer | 28% | 29% | 36% | 26% | 40% | yes |
| Everyday: runs into something never told | K3Q89SDP355 | Wool Watch Cap | 14% | 14% | 27% | 13% | 62% | no |
| Everyday: a false lead | KPJ6KV3RGWC | Easy-Read Watch, Expansion Band | 9% | 17% | 13% | 16% | 4% | no |
| Everyday: runs into nothing and came back | KR2EB58AVHX | Over-Ear Noise Cancelling Headphones | 15% | 15% | 20% | 14% | 20% | yes |
| Everyday: runs into nothing and was kept | KJZKJST7GD9 | Mobile Game Grip for Android Phones | 8% | 6% | 11% | 6% | 3% | no |
| All test orders: the customer told a fact while being denied a return | KX2XHACWW5G | Laundry Detergent Sheets, 120 Loads | 5% | 5% | 21% | 6% | 8% | no |
