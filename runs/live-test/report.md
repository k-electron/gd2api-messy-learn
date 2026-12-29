# Report: live-test

> **PROVISIONAL: 4,482 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 2,268 of 9,410 past orders.**

Made 2026-12-29 21:57 UTC from 4,482 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.093 to -0.071), n = 3,830 of 2,294 customers<br>What M1 can show is limited: 77 of these orders (2.0% (1.6% to 2.5%)) run into something the customer had told. Knowing all of that perfectly adds 0.015 (0.010 to 0.019) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.080 (-0.091 to -0.069), n = 3,830 of 2,294 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.002 (-0.003 to -0.001), n = 3,830 of 2,294 customers<br>With doubt about the formula's weights: -0.002 (-0.014 to +0.011). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.026 (-0.034 to -0.018), n = 3,830 of 2,294 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | undecided, so far | Google, hard twins: right twins 85.0% (80.2% to 89.1%), n = 266<br>Google minus GBM, hard twins: right twins +5.6 (-0.4 to +11.7) points, n = 266<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 56.8%).<br>Hard pairs whose other customer told of something harmless here, 169: Google 82.2% (75.8% to 87.6%), GBM 77.5% (70.7% to 84.0%).<br>Hard pairs whose other customer told of something over, and said so, 48: Google 95.8% (86.0% to 100.0%), GBM 83.3% (70.4% to 91.7%).<br>Of these, an agent answered that it does not stand in the way (few), 28: Google 92.9% (77.3% to 100.0%), GBM 75.0% (56.6% to 89.3%).<br>Of these, an agent did not answer that it does not stand in the way (few), 20: Google 100.0% (83.9% to 100.0%), GBM 95.0% (76.4% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 49: Google 83.7% (71.0% to 93.9%), GBM 81.6% (68.6% to 91.8%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (2.9 to 3.8) points, n = 3,830 of 2,294 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+2.9 to +3.8) points, n = 3,830 of 2,294 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 74.4% (59.8% to 86.1%), n = 43<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 65.1% (50.2% to 79.1%), n = 43<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +9.3 (-2.3 to +20.9) points, n = 43<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 43 pairs: 74.4% (59.8% to 86.1%) with photos, 65.1% (50.2% to 79.1%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 23 pairs (few) remain without the 20 in which a customer's words describe another view than the picture: 69.6% (49.1% to 87.0%) with photos, 60.9% (40.8% to 78.3%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 49 hard pairs told by photo only: 77.5% (64.1% to 87.8%) with photos, 69.4% (55.5% to 81.6%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 56.1% (42.3% to 69.1%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.072 (-0.235 to 0.093), n = 60 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.002 (-0.001 to +0.005), n = 3,830 of 2,294 customers<br>The gain is too small to matter. |

## Everyday orders: 3,830, of 2,294 customers

Orders of one customer are alike, so they tell as much as 2,972 independent orders would about the true odds, and as 3,830 about what came back.

14.1% (13.0% to 15.2%) came back. Saying that of every order would give a log loss of 0.407 (0.388 to 0.426).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.817 to 0.841) | 0.750 (0.728 to 0.771) | 0.356 (0.339 to 0.374) | 0.3 (0.2 to 0.8) | +0.3 (-0.1 to +0.7) |
| GBM | 0.841 (0.829 to 0.853) | 0.753 (0.731 to 0.774) | 0.355 (0.337 to 0.373) | 0.4 (0.3 to 0.8) | +0.1 (-0.2 to +0.5) |
| Google | 0.760 (0.743 to 0.774) | 0.725 (0.703 to 0.747) | 0.375 (0.358 to 0.394) | 3.3 (2.9 to 3.8) | +3.3 (+2.9 to +3.8) |
| GBM + Google | 0.840 (0.827 to 0.851) | 0.752 (0.730 to 0.773) | 0.357 (0.338 to 0.376) | 1.4 (1.1 to 1.8) | -1.4 (-1.8 to -1.1) |
| GBM, same formula without Google | 0.841 (0.829 to 0.853) | 0.753 (0.731 to 0.774) | 0.356 (0.338 to 0.375) | 1.4 (1.1 to 1.8) | -1.4 (-1.8 to -1.0) |
| GBM, tables only | 0.839 (0.827 to 0.851) | 0.750 (0.728 to 0.770) | 0.356 (0.339 to 0.374) | 0.4 (0.3 to 0.8) | +0.3 (-0.1 to +0.6) |
| GBM told the facts by hand | 0.844 (0.831 to 0.855) | 0.757 (0.736 to 0.778) | 0.352 (0.334 to 0.370) | 0.4 (0.3 to 0.8) | +0.1 (-0.2 to +0.5) |
| Google, tables only | 0.785 (0.771 to 0.799) | 0.733 (0.710 to 0.754) | 0.365 (0.347 to 0.384) | 1.2 (0.9 to 1.7) | +1.0 (+0.6 to +1.4) |
| Average of GBM and Google | 0.817 (0.803 to 0.830) | 0.744 (0.722 to 0.765) | 0.360 (0.343 to 0.378) | 1.7 (1.4 to 2.1) | +1.7 (+1.3 to +2.1) |
| The product's past return rate | 0.769 (0.753 to 0.785) | 0.726 (0.703 to 0.748) | 0.366 (0.348 to 0.385) | 0.3 (0.2 to 0.8) | +0.1 (-0.3 to +0.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.789 to 0.830) | 0.316 (0.298 to 0.335) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.012 (-0.016 to -0.008) | -0.003 (-0.007 to +0.002) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.070 (+0.059 to +0.082) | +0.025 (+0.013 to +0.036) | -0.020 (-0.026 to -0.013) |
| Regression minus GBM + Google | -0.010 (-0.014 to -0.006) | -0.002 (-0.007 to +0.002) | -0.001 (-0.004 to +0.002) |
| GBM minus Google | +0.082 (+0.071 to +0.093) | +0.028 (+0.017 to +0.038) | -0.021 (-0.027 to -0.014) |
| GBM minus GBM + Google | +0.002 (+0.001 to +0.003) | +0.001 (-0.001 to +0.002) | -0.002 (-0.004 to -0.001) |
| Google minus GBM + Google | -0.080 (-0.091 to -0.069) | -0.027 (-0.038 to -0.015) | +0.018 (+0.011 to +0.026) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (14.7% to 16.9%) | 28.2% (26.8% to 29.7%) | 46.3% (44.7% to 48.0%) |
| GBM | 16.3% (15.2% to 17.5%) | 28.9% (27.3% to 30.2%) | 47.4% (45.8% to 49.1%) |
| Google | 13.8% (12.8% to 15.0%) | 25.9% (24.3% to 27.4%) | 43.7% (41.9% to 45.4%) |
| GBM + Google | 16.0% (15.0% to 17.3%) | 29.0% (27.4% to 30.3%) | 47.4% (45.8% to 49.1%) |
| GBM, same formula without Google | 16.3% (15.2% to 17.5%) | 28.9% (27.3% to 30.2%) | 47.4% (45.8% to 49.1%) |
| GBM, tables only | 16.1% (14.8% to 17.2%) | 28.2% (26.7% to 29.6%) | 46.9% (45.3% to 48.6%) |
| GBM told the facts by hand | 16.9% (15.7% to 18.1%) | 29.1% (27.5% to 30.5%) | 47.7% (46.1% to 49.3%) |
| Google, tables only | 15.0% (13.8% to 15.9%) | 26.2% (24.7% to 27.7%) | 44.4% (42.5% to 45.9%) |
| Average of GBM and Google | 15.6% (14.4% to 16.6%) | 27.0% (25.7% to 28.6%) | 46.3% (44.6% to 48.0%) |
| The product's past return rate | 13.2% (12.0% to 14.5%) | 24.3% (22.8% to 25.8%) | 42.9% (41.0% to 44.5%) |
| True odds (the ceiling) | 25.3% (24.5% to 26.0%) | 39.5% (38.3% to 40.6%) | 57.0% (55.8% to 58.1%) |

## Twin orders: 652, of 652 customers

28.1% (24.9% to 31.4%) came back. Saying that of every order would give a log loss of 0.594 (0.563 to 0.625).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.539 (0.487 to 0.583) | 0.622 (0.577 to 0.664) | 0.623 (0.565 to 0.683) | 8.6 (7.8 to 9.5) | -8.6 (-9.5 to -7.7) |
| GBM | 0.667 (0.626 to 0.704) | 0.657 (0.611 to 0.703) | 0.591 (0.538 to 0.647) | 7.1 (6.3 to 8.0) | -7.1 (-8.0 to -6.3) |
| Google | 0.614 (0.570 to 0.655) | 0.651 (0.606 to 0.693) | 0.646 (0.602 to 0.691) | 9.8 (8.6 to 11.6) | +9.3 (+7.6 to +11.2) |
| GBM + Google | 0.657 (0.614 to 0.694) | 0.654 (0.607 to 0.700) | 0.610 (0.553 to 0.671) | 9.6 (8.8 to 10.5) | -9.6 (-10.5 to -8.8) |
| GBM, same formula without Google | 0.667 (0.626 to 0.704) | 0.657 (0.611 to 0.703) | 0.606 (0.550 to 0.667) | 9.3 (8.5 to 10.2) | -9.3 (-10.2 to -8.5) |
| GBM, tables only | 0.542 (0.488 to 0.587) | 0.615 (0.570 to 0.658) | 0.628 (0.570 to 0.690) | 9.1 (8.3 to 10.0) | -9.1 (-10.0 to -8.3) |
| GBM told the facts by hand | 0.792 (0.763 to 0.819) | 0.703 (0.657 to 0.749) | 0.544 (0.501 to 0.589) | 2.1 (1.4 to 3.0) | -1.9 (-2.8 to -1.0) |
| Google, tables only | 0.532 (0.476 to 0.580) | 0.621 (0.577 to 0.663) | 0.620 (0.565 to 0.678) | 7.2 (6.3 to 8.3) | -6.7 (-7.6 to -5.7) |
| Average of GBM and Google | 0.677 (0.636 to 0.713) | 0.667 (0.622 to 0.710) | 0.564 (0.525 to 0.605) | 3.3 (2.5 to 4.5) | +1.1 (-0.1 to +2.3) |
| The product's past return rate | 0.489 (0.434 to 0.534) | 0.593 (0.547 to 0.636) | 0.639 (0.581 to 0.701) | 9.1 (8.3 to 10.1) | -9.1 (-10.1 to -8.3) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.783 (0.742 to 0.822) | 0.489 (0.445 to 0.535) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.128 (-0.154 to -0.105) | -0.035 (-0.054 to -0.017) | +0.031 (+0.020 to +0.042) |
| Regression minus Google | -0.075 (-0.135 to -0.018) | -0.029 (-0.076 to +0.018) | -0.023 (-0.081 to +0.036) |
| Regression minus GBM + Google | -0.118 (-0.145 to -0.094) | -0.032 (-0.052 to -0.013) | +0.012 (+0.002 to +0.022) |
| GBM minus Google | +0.053 (+0.002 to +0.100) | +0.006 (-0.037 to +0.051) | -0.054 (-0.107 to -0.002) |
| GBM minus GBM + Google | +0.010 (+0.003 to +0.016) | +0.003 (-0.002 to +0.008) | -0.019 (-0.025 to -0.013) |
| Google minus GBM + Google | -0.043 (-0.091 to +0.011) | -0.004 (-0.049 to +0.042) | +0.035 (-0.023 to +0.092) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.6% (8.3% to 10.7%) | 18.7% (16.7% to 20.4%) | 31.3% (29.1% to 33.4%) |
| GBM | 10.3% (9.3% to 11.5%) | 20.5% (18.4% to 22.2%) | 35.6% (33.0% to 37.6%) |
| Google | 7.5% (6.4% to 8.7%) | 16.0% (14.4% to 17.8%) | 29.9% (27.7% to 32.1%) |
| GBM + Google | 10.7% (9.5% to 11.7%) | 19.7% (17.9% to 21.4%) | 35.7% (33.3% to 37.6%) |
| GBM, same formula without Google | 10.3% (9.3% to 11.5%) | 20.5% (18.4% to 22.2%) | 35.6% (33.0% to 37.6%) |
| GBM, tables only | 9.2% (8.1% to 10.6%) | 18.3% (16.1% to 20.0%) | 31.5% (29.3% to 33.8%) |
| GBM told the facts by hand | 11.4% (10.2% to 12.4%) | 22.4% (21.0% to 23.9%) | 39.0% (37.0% to 40.9%) |
| Google, tables only | 8.3% (6.9% to 9.8%) | 17.3% (15.4% to 19.1%) | 33.0% (30.5% to 34.9%) |
| Average of GBM and Google | 11.6% (10.2% to 12.3%) | 19.3% (17.5% to 20.9%) | 32.9% (30.7% to 35.1%) |
| The product's past return rate | 9.0% (8.1% to 9.8%) | 16.6% (15.2% to 17.8%) | 30.3% (28.2% to 31.9%) |
| True odds (the ceiling) | 14.5% (13.8% to 15.1%) | 26.5% (25.4% to 27.5%) | 45.9% (44.5% to 47.3%) |

## Twins: 326 pairs, 266 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 266 | All pairs, 326 | The other customer told something that is no problem with this product, 169 | The other customer told only of something that is over, and said so, 48 | The other customer told only of somebody else's problem, 49 | The other customer told nothing on the subject, 60 |
|---|---|---|---|---|---|---|
| Regression | 55.6% (49.6% to 61.7%) | 53.1% (47.6% to 58.4%) | 55.6% (47.9% to 62.9%) | 62.5% (47.9% to 77.1%) | 49.0% (34.7% to 63.3%) | 41.7% (30.0% to 54.3%) |
| GBM | 79.3% (74.1% to 84.2%) | 74.5% (69.5% to 79.1%) | 77.5% (70.7% to 83.4%) | 83.3% (70.4% to 93.8%) | 81.6% (68.6% to 91.8%) | 53.3% (40.0% to 66.7%) |
| Google | 85.0% (80.2% to 89.1%) | 84.0% (79.7% to 87.7%) | 82.2% (75.8% to 87.6%) | 95.8% (86.0% to 100.0%) | 83.7% (71.0% to 93.9%) | 80.0% (68.2% to 90.0%) |
| GBM + Google | 80.5% (75.3% to 85.0%) | 75.8% (70.8% to 80.4%) | 80.5% (73.9% to 86.4%) | 79.2% (65.7% to 89.6%) | 81.6% (68.6% to 91.8%) | 55.0% (42.5% to 66.9%) |
| GBM, same formula without Google | 79.3% (74.1% to 84.2%) | 74.5% (69.5% to 79.1%) | 77.5% (70.7% to 83.4%) | 83.3% (70.4% to 93.8%) | 81.6% (68.6% to 91.8%) | 53.3% (40.0% to 66.7%) |
| GBM, tables only | 57.1% (51.1% to 62.9%) | 53.1% (47.6% to 58.4%) | 55.0% (47.5% to 62.3%) | 64.6% (50.0% to 77.1%) | 57.1% (42.9% to 71.4%) | 35.0% (23.3% to 47.6%) |
| GBM told the facts by hand | 95.1% (91.8% to 97.4%) | 93.6% (90.3% to 96.0%) | 98.8% (95.8% to 100.0%) | 79.2% (65.7% to 89.6%) | 98.0% (89.3% to 100.0%) | 86.7% (75.8% to 95.0%) |
| Google, tables only | 59.0% (53.0% to 65.0%) | 54.6% (49.2% to 59.9%) | 53.8% (46.3% to 61.5%) | 72.9% (59.0% to 85.4%) | 63.3% (49.0% to 75.5%) | 35.0% (23.3% to 47.6%) |
| Average of GBM and Google | 86.8% (82.2% to 90.6%) | 85.0% (80.7% to 88.6%) | 84.6% (78.4% to 89.3%) | 93.8% (83.2% to 100.0%) | 87.8% (75.8% to 95.9%) | 76.7% (64.6% to 86.7%) |
| The product's past return rate | 50.0% (44.0% to 56.0%) | 50.0% (44.6% to 55.4%) | 50.0% (42.5% to 57.5%) | 50.0% (36.4% to 63.6%) | 50.0% (36.5% to 63.5%) | 50.0% (37.7% to 62.3%) |
| True odds (the ceiling) | 97.4% (94.7% to 99.2%) | 97.5% (95.2% to 99.1%) | 97.6% (94.1% to 99.4%) | 100.0% (92.6% to 100.0%) | 93.9% (83.5% to 100.0%) | 98.3% (91.1% to 100.0%) |
| Google, no photos | 83.5% (78.5% to 87.6%) | 81.0% (76.4% to 85.3%) | 79.3% (72.6% to 84.7%) | 95.8% (86.0% to 100.0%) | 85.7% (73.3% to 95.9%) | 70.0% (57.5% to 81.7%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (44.2% to 56.1%) | 50.3% (44.9% to 55.7%) |
| More returns refused | 49.8% (43.9% to 55.8%) | 49.9% (44.5% to 55.2%) |
| More text by the customer, clearly above 50% | 56.8% (50.7% to 62.8%) | 54.8% (49.3% to 60.1%) |
| More conversations | 53.6% (47.6% to 59.5%) | 51.4% (46.0% to 56.8%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 77 | 0.72 (0.56 to 0.83) | 0.75 (0.61 to 0.85) | 0.45 (0.21 to 0.63) | 0.74 (0.60 to 0.85) |
| Runs into something told in words only | 65 | 0.72 (0.55 to 0.84) | 0.75 (0.59 to 0.85) | 0.39 (0.13 to 0.59) | 0.74 (0.58 to 0.85) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 11 | 0.66 (0.08 to 0.94) | 0.75 (0.16 to 0.98) | 0.70 (0.06 to 0.97) | 0.71 (0.09 to 0.96) |
| Runs into something never told | 92 | 0.68 (0.54 to 0.79) | 0.68 (0.55 to 0.80) | 0.64 (0.50 to 0.76) | 0.68 (0.55 to 0.79) |
| Runs into nothing | 3,661 | 0.83 (0.82 to 0.85) | 0.84 (0.83 to 0.85) | 0.75 (0.73 to 0.77) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 326 | 0.87 (0.83 to 0.90) | 0.87 (0.82 to 0.90) | 0.75 (0.69 to 0.80) | 0.86 (0.82 to 0.90) |
| Last contact by email | 1,367 | 0.82 (0.80 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| Last contact by chat | 947 | 0.81 (0.78 to 0.84) | 0.83 (0.80 to 0.85) | 0.75 (0.71 to 0.78) | 0.83 (0.80 to 0.85) |
| Last contact by phone | 1,516 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.77 (0.74 to 0.79) | 0.85 (0.84 to 0.87) |
| 1 conversation | 654 | 0.77 (0.74 to 0.81) | 0.79 (0.75 to 0.82) | 0.74 (0.70 to 0.78) | 0.79 (0.75 to 0.82) |
| 2 or 3 conversations | 1,042 | 0.83 (0.80 to 0.85) | 0.84 (0.81 to 0.86) | 0.77 (0.74 to 0.80) | 0.83 (0.81 to 0.86) |
| 4 to 7 conversations | 1,063 | 0.82 (0.80 to 0.85) | 0.84 (0.82 to 0.86) | 0.75 (0.72 to 0.78) | 0.84 (0.82 to 0.86) |
| 8 or more conversations | 1,071 | 0.87 (0.85 to 0.89) | 0.88 (0.86 to 0.89) | 0.78 (0.75 to 0.80) | 0.88 (0.86 to 0.89) |
| Was denied a return before | 744 | 0.84 (0.81 to 0.87) | 0.85 (0.82 to 0.87) | 0.75 (0.71 to 0.78) | 0.85 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 13 | 0.88 (0.60 to 1.00) | 0.89 (0.55 to 0.99) | 0.81 (0.33 to 0.97) | 0.87 (0.54 to 0.98) |
| Never denied a return | 3,086 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.82 to 0.85) |
| Had an approved return that was never sent | 792 | 0.83 (0.80 to 0.85) | 0.84 (0.81 to 0.87) | 0.77 (0.73 to 0.80) | 0.84 (0.81 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 7 | 0.54 | 0.57 | 0.75 | 0.54 |
| No approved return left unsent | 3,038 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| Customer for less than a year | 472 | 0.76 (0.71 to 0.80) | 0.77 (0.72 to 0.81) | 0.69 (0.63 to 0.74) | 0.77 (0.72 to 0.80) |
| Customer for a year or more | 3,358 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.84 to 0.86) |
| On sale for less than 3 months | 229 | 0.76 (0.68 to 0.81) | 0.79 (0.72 to 0.84) | 0.65 (0.56 to 0.72) | 0.79 (0.72 to 0.84) |
| On sale for 3 months or more | 3,601 | 0.83 (0.82 to 0.85) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 2,370 | 0.82 (0.80 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.85) |
| At least one photo | 1,460 | 0.84 (0.82 to 0.86) | 0.86 (0.84 to 0.87) | 0.77 (0.74 to 0.79) | 0.85 (0.83 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 306 | 76.5% (71.4% to 81.0%) | 247 | 87.5% (82.7% to 91.5%) | 82.6% (77.4% to 87.0%) |
| told by photo only | 72 | 38.9% (27.8% to 50.4%) | 71 | 73.2% (62.0% to 84.5%) | 46.5% (35.2% to 58.0%) |
| told in words and by photo (few) | 19 | 73.7% (50.8% to 90.0%) | 8 | 75.0% | 75.0% |
| never told | 88 | 2.3% (0.0% to 7.9%) | 0 | - | - |
| told less than 3 months ago | 33 | 66.7% (49.4% to 82.3%) | 13 | 100.0% (77.2% to 100.0%) | 76.9% (49.7% to 100.0%) |
| told 3 to 12 months ago | 89 | 74.2% (64.2% to 83.2%) | 73 | 89.0% (79.8% to 95.9%) | 69.9% (58.6% to 80.8%) |
| told 1 to 2 years ago | 93 | 69.9% (59.9% to 78.5%) | 77 | 83.1% (73.2% to 90.9%) | 85.7% (76.2% to 93.5%) |
| told more than 2 years ago | 182 | 67.6% (60.5% to 74.0%) | 163 | 81.0% (74.3% to 86.5%) | 71.2% (63.8% to 77.9%) |
| told by email | 156 | 65.4% (57.6% to 73.1%) | 132 | 81.8% (74.4% to 87.9%) | 72.0% (63.8% to 79.5%) |
| told by chat | 110 | 68.2% (58.9% to 76.6%) | 86 | 81.4% (71.9% to 89.5%) | 67.4% (57.0% to 76.7%) |
| told by phone | 131 | 75.6% (67.6% to 82.4%) | 108 | 88.9% (81.6% to 94.4%) | 83.3% (75.2% to 90.7%) |
| told no fact while being denied a return | 382 | 69.6% (64.8% to 74.0%) | 312 | 84.9% (80.5% to 89.1%) | 74.0% (68.9% to 78.6%) |
| told a fact while being denied a return (few) | 15 | 66.7% (41.7% to 86.7%) | 14 | 64.3% (35.7% to 85.7%) | 85.7% (60.1% to 100.0%) |
| told no fact about a return approved but never sent | 390 | 69.5% (64.7% to 73.9%) | 323 | 83.9% (79.5% to 87.6%) | 74.3% (69.3% to 79.0%) |
| told a fact about a return approved but never sent (few) | 7 | 71.4% | 3 | 100.0% | 100.0% |
| 1 conversation | 64 | 70.3% (58.2% to 81.2%) | 54 | 87.0% (75.6% to 94.5%) | 75.9% (63.0% to 87.0%) |
| 2 or 3 conversations | 131 | 74.1% (65.9% to 81.7%) | 119 | 82.3% (74.5% to 89.1%) | 73.1% (64.5% to 80.7%) |
| 4 to 7 conversations | 120 | 65.8% (56.7% to 74.2%) | 99 | 84.9% (76.5% to 91.9%) | 83.8% (75.3% to 89.9%) |
| 8 or more conversations | 82 | 67.1% (56.1% to 76.8%) | 54 | 83.3% (71.3% to 92.6%) | 59.3% (46.0% to 72.2%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| petite (few) | 28 | 50.0% (29.6% to 69.0%) | 21 | 81.0% (60.0% to 95.2%) | 66.7% (45.4% to 85.7%) | 32 | 6.2% (0.0% to 20.2%) |
| tall (few) | 28 | 53.6% (35.7% to 75.0%) | 20 | 75.0% (53.1% to 90.0%) | 70.0% (48.1% to 90.0%) | 22 | 0.0% (0.0% to 16.1%) |
| orders_to_compare (few) | 27 | 3.7% (0.0% to 18.3%) | 15 | 73.3% (48.0% to 93.3%) | 80.0% (53.3% to 100.0%) | 64 | 1.6% (0.0% to 8.3%) |
| iphone_home (few) | 25 | 76.0% (56.6% to 92.0%) | 23 | 91.3% (73.2% to 100.0%) | 95.7% (79.0% to 100.0%) | 35 | 0.0% (0.0% to 9.9%) |
| hates_assembly (few) | 20 | 45.0% (25.0% to 65.8%) | 19 | 68.4% (46.0% to 89.5%) | 57.9% (36.3% to 79.0%) | 3 | 0.0% |
| android_home (few) | 17 | 88.2% (65.7% to 100.0%) | 15 | 93.3% (70.2% to 100.0%) | 100.0% (79.6% to 100.0%) | 27 | 0.0% (0.0% to 12.5%) |
| no_apps (few) | 17 | 94.1% (73.0% to 100.0%) | 17 | 100.0% (81.6% to 100.0%) | 94.1% (73.0% to 100.0%) | 8 | 0.0% |
| wide_feet (few) | 16 | 100.0% (80.6% to 100.0%) | 12 | 83.3% (55.2% to 100.0%) | 75.0% (46.8% to 100.0%) | 18 | 5.6% (0.0% to 25.9%) |
| wool_itch (few) | 16 | 100.0% (80.6% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 66.7% (33.3% to 91.7%) | 29 | 0.0% (0.0% to 11.7%) |
| hates_synthetics (few) | 14 | 71.4% (44.6% to 92.9%) | 11 | 90.9% (62.3% to 100.0%) | 90.9% (62.3% to 100.0%) | 52 | 3.9% (0.0% to 13.1%) |
| low_sugar (few) | 14 | 85.7% (60.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 70.0% (39.7% to 100.0%) | 9 | 0.0% |
| helps_parent (few) | 12 | 8.3% (0.0% to 35.4%) | 10 | 50.0% (20.0% to 80.0%) | 50.0% (20.0% to 80.0%) | 20 | 0.0% (0.0% to 17.6%) |
| no_drilling (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 90.9% (62.3% to 100.0%) | 81.8% (52.3% to 100.0%) | 13 | 0.0% (0.0% to 22.8%) |
| sleeps_hot (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 81.8% (52.3% to 100.0%) | 7 | 14.3% |
| tiny_counter (few) | 12 | 75.0% (46.8% to 100.0%) | 12 | 75.0% (46.8% to 100.0%) | 58.3% (31.9% to 83.5%) | 16 | 0.0% (0.0% to 19.4%) |
| vegan (few) | 12 | 100.0% (75.8% to 100.0%) | 8 | 100.0% | 100.0% | 18 | 16.7% (0.0% to 39.2%) |
| induction_hob (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 66.7% | 12 | 0.0% (0.0% to 25.9%) |
| nickel_allergy (few) | 9 | 100.0% | 7 | 85.7% | 57.1% | 6 | 0.0% |
| between_sizes (few) | 8 | 75.0% | 6 | 83.3% | 66.7% | 37 | 13.5% (2.8% to 28.0%) |
| big_dog (few) | 8 | 100.0% | 7 | 71.4% | 57.1% | 6 | 0.0% |
| partner_vetoes (few) | 8 | 50.0% | 4 | 100.0% | 50.0% | 22 | 0.0% (0.0% to 16.1%) |
| small_hands (few) | 8 | 62.5% | 8 | 75.0% | 62.5% | 3 | 0.0% |
| no_plastic_food (few) | 7 | 100.0% | 7 | 100.0% | 85.7% | 5 | 0.0% |
| no_outdoor_space (few) | 6 | 100.0% | 3 | 100.0% | 100.0% | 7 | 0.0% |
| one_event (few) | 6 | 0.0% | 6 | 83.3% | 50.0% | 13 | 0.0% (0.0% to 25.9%) |
| gluten_free (few) | 5 | 100.0% | 4 | 100.0% | 75.0% | 10 | 0.0% (0.0% to 27.8%) |
| heavy_chewer (few) | 5 | 80.0% | 5 | 100.0% | 40.0% | 7 | 14.3% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 10 | 0.0% (0.0% to 27.8%) |
| old_wiring (few) | 5 | 20.0% | 5 | 60.0% | 60.0% | 4 | 0.0% |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 7 | 0.0% |
| fragrance_sensitive (few) | 4 | 100.0% | 3 | 100.0% | 66.7% | 11 | 0.0% (0.0% to 27.8%) |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 9 | 11.1% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 7 | 0.0% |
| narrow_feet (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 12 | 0.0% (0.0% to 24.2%) |
| picky_cat (few) | 3 | 66.7% | 3 | 66.7% | 100.0% | 7 | 14.3% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 25.0% |
| weak_wifi (few) | 2 | 100.0% | 2 | 50.0% | 100.0% | 3 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| no_caffeine (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 4 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 8 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| wrist_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 3,658 | 71 | 0.954 (0.928 to 0.975) | 62.0% (50.0% to 73.9%) | 0.9% (0.6% to 1.3%) |
| twins | 652 | 326 | 0.922 (0.901 to 0.941) | 71.2% (66.0% to 76.1%) | 2.5% (0.9% to 4.8%) |

### What the photos add

Everyday orders with a photo in view, 1,459: ranking score 0.766 (0.738 to 0.790) with photos, 0.777 (0.751 to 0.799) without, difference -0.011 (-0.019 to -0.003).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 247 | 87.5% (82.7% to 91.5%) | 87.8% (83.2% to 91.9%) | -0.4 (-2.2 to +1.4) |
| told by photo only | 71 | 73.2% (62.0% to 83.1%) | 57.8% (46.2% to 69.0%) | +15.5 (+5.6 to +25.4) |
| told in words and by photo (few) | 8 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 97 | 60 | -0.07 (-0.24 to +0.09) | -0.02 (-0.15 to +0.11) | -0.07 (-0.20 to +0.06) |
| twins, over or somebody else's, against all others | 97 | 229 | -0.16 (-0.30 to -0.00) | -0.03 (-0.14 to +0.07) | -0.07 (-0.18 to +0.02) |
| twins, over | 48 | 60 | -0.16 (-0.34 to +0.02) | -0.01 (-0.15 to +0.13) | -0.09 (-0.23 to +0.03) |
| twins, somebody else's | 49 | 60 | +0.02 (-0.19 to +0.22) | -0.04 (-0.20 to +0.13) | -0.05 (-0.22 to +0.12) |
| twins, no problem with this product | 169 | 60 | +0.11 (-0.05 to +0.26) | +0.01 (-0.11 to +0.14) | +0.00 (-0.12 to +0.13) |
| everyday, any | 302 | 3197 | +0.07 (-0.02 to +0.17) | +0.02 (-0.05 to +0.09) | +0.02 (-0.05 to +0.08) |
| everyday, over | 9 | 3197 | -0.10 (-0.49 to +0.36) | +0.21 (-0.08 to +0.55) | +0.09 (-0.18 to +0.43) |
| everyday, no problem with this product | 295 | 3197 | +0.08 (-0.01 to +0.16) | +0.02 (-0.05 to +0.09) | +0.02 (-0.05 to +0.08) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 4,484 | 0 | 0 | 31,166,751 | 5,244 | 41,484 | 0.63 |
| test | tables | 4,482 | 0 | 0 | 18,705,784 | 3,272 | 24,889 | 0.48 |
| test | no_photos | 1,715 | 0 | 0 | 15,678,817 | 7,912 | 39,844 | 0.58 |
| past | messy | 2,268 | 0 | 0 | 9,670,347 | 3,188 | 27,240 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K4DC59VPDSV | Women's Wide-Leg Trousers, Pressed Crease | 24% | 27% | 52% | 25% | 66% | yes |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 20% | 26% | no |
| Twins: told something that is no problem with this product | K43SDYRFHKA | Hungarian Goose Down Comforter, Queen | 18% | 17% | 22% | 15% | 13% | yes |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 15% | 26% | no |
| Twins: told nothing on the subject | KAM9JGRTNMD | Tufted Chaise Lounge | 13% | 13% | 17% | 12% | 3% | yes |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 10% | 53% | yes |
| Everyday: runs into something a photo showed | KCP9WZ9Y36A | Women's Single-Breasted Blazer | 28% | 29% | 36% | 24% | 40% | yes |
| Everyday: runs into something never told | KY8STPGFBB4 | Women's V-Neck Pullover Sweater | 27% | 25% | 30% | 20% | 44% | yes |
| Everyday: a false lead | K39QE23P7XX | Knit Beanie and Touchscreen Gloves Set | 9% | 10% | 12% | 9% | 7% | no |
| Everyday: runs into nothing and came back | KA6TK4H8958 | Women's Mohair-Blend Cardigan | 23% | 22% | 20% | 20% | 19% | yes |
| Everyday: runs into nothing and was kept | KBZQTTVG6Q6 | Chunky Wooden Animal Puzzle, 9 Pieces | 12% | 11% | 11% | 10% | 6% | no |
| All test orders: the customer told a fact while being denied a return | KQXB96J62N4 | Collagen Peptides, Unflavored, 20 oz | 3% | 5% | 17% | 5% | 6% | no |
