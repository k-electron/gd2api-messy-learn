# Report: live-test

> **PROVISIONAL: 1,546 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 742 of 9,410 past orders.**

Made 2026-12-29 03:03 UTC from 1,546 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.100 to -0.063), n = 1,330 of 1,083 customers<br>What M1 can show is limited: 28 of these orders (2.1% (1.4% to 3.0%)) run into something the customer had told. Knowing all of that perfectly adds 0.022 (0.012 to 0.033) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.076 (-0.096 to -0.056), n = 1,330 of 1,083 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.015 (-0.024 to -0.007), n = 1,330 of 1,083 customers<br>With doubt about the formula's weights: -0.015 (-0.081 to +0.051). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.019 (-0.032 to -0.006), n = 1,330 of 1,083 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.2% (76.3% to 92.0%), n = 88<br>Google minus GBM, hard twins: right twins +11.4 (+1.1 to +21.6) points, n = 88<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 63.6%).<br>Hard pairs whose other customer told of something harmless here, 55: Google 80.0% (67.6% to 89.1%), GBM 70.9% (57.9% to 81.8%).<br>Hard pairs whose other customer told of something over, and said so (few), 15: Google 93.3% (70.2% to 100.0%), GBM 80.0% (54.8% to 100.0%).<br>Of these, an agent answered that it does not stand in the way (few), 8: Google 87.5%, GBM 75.0%.<br>Of these, an agent did not answer that it does not stand in the way (few), 7: Google 100.0%, GBM 85.7%.<br>Hard pairs whose other customer told of somebody else's problem (few), 18: Google 94.4% (74.2% to 100.0%), GBM 77.8% (54.8% to 94.4%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.6 (2.9 to 4.2) points, n = 1,330 of 1,083 customers<br>Google, everyday: too high (+) or too low (-) by +3.6 (+2.9 to +4.2) points, n = 1,330 of 1,083 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 76.2% (54.9% to 90.5%), n = 21<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.9% (40.9% to 81.1%), n = 21<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +14.3 (-5.7 to +33.3) points, n = 21<br>Too few customers or pairs for a verdict.<br>These 21 pairs (few): 76.2% (54.9% to 90.5%) with photos, 61.9% (40.9% to 81.1%) without. The photos move Google from the wrong customer to the right one in 4 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 12 pairs (few) remain without the 9 in which a customer's words describe another view than the picture: 75.0% (46.8% to 100.0%) with photos, 66.7% (39.1% to 91.7%) without. The photos move Google from the wrong customer to the right one in 2 pairs and from the right one to the wrong one in 1.<br>All 21 hard pairs told by photo only (few): 76.2% (54.9% to 90.5%) with photos, 61.9% (40.9% to 81.1%) without. The photos move Google from the wrong customer to the right one in 4 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 50.0% (30.3% to 69.7%) of them. |
| 7 | Is it fooled by old news and other people's problems? | undecided, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.223 (-0.446 to -0.000), n = 20<br>Too few customers or pairs for a verdict. |
| 8 | Is it worth turning conversations into columns for the GBM? | undecided, so far | GBM minus GBM, tables only, everyday: ranking score +0.005 (-0.000 to +0.011), n = 1,330 of 1,083 customers<br>With products redrawn instead of customers: holds up. |

## Everyday orders: 1,330, of 1,083 customers

Orders of one customer are alike, so they tell as much as 1,208 independent orders would about the true odds, and as 1,330 about what came back.

13.7% (11.9% to 15.7%) came back. Saying that of every order would give a log loss of 0.399 (0.367 to 0.435).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.825 (0.802 to 0.844) | 0.727 (0.688 to 0.764) | 0.359 (0.327 to 0.394) | 0.4 (0.4 to 1.2) | +0.4 (-0.2 to +1.0) |
| GBM | 0.842 (0.822 to 0.858) | 0.727 (0.687 to 0.764) | 0.360 (0.327 to 0.395) | 0.3 (0.3 to 1.1) | +0.3 (-0.3 to +0.9) |
| Google | 0.761 (0.734 to 0.784) | 0.707 (0.667 to 0.748) | 0.378 (0.344 to 0.412) | 3.6 (2.9 to 4.2) | +3.6 (+2.9 to +4.2) |
| GBM + Google | 0.827 (0.805 to 0.844) | 0.724 (0.685 to 0.762) | 0.369 (0.334 to 0.407) | 3.5 (2.9 to 4.2) | -2.2 (-2.9 to -1.6) |
| GBM, same formula without Google | 0.842 (0.822 to 0.858) | 0.727 (0.687 to 0.764) | 0.365 (0.330 to 0.403) | 2.9 (2.3 to 3.6) | -2.2 (-2.9 to -1.6) |
| GBM, tables only | 0.837 (0.817 to 0.854) | 0.723 (0.684 to 0.760) | 0.361 (0.329 to 0.397) | 0.7 (0.4 to 1.4) | +0.4 (-0.2 to +1.0) |
| GBM told the facts by hand | 0.847 (0.827 to 0.863) | 0.734 (0.694 to 0.770) | 0.358 (0.324 to 0.393) | 0.5 (0.4 to 1.1) | +0.3 (-0.3 to +0.8) |
| Google, tables only | 0.780 (0.754 to 0.801) | 0.709 (0.669 to 0.749) | 0.370 (0.336 to 0.406) | 1.6 (1.1 to 2.2) | +1.3 (+0.7 to +1.9) |
| Average of GBM and Google | 0.820 (0.798 to 0.839) | 0.723 (0.683 to 0.762) | 0.364 (0.331 to 0.397) | 1.9 (1.4 to 2.5) | +1.9 (+1.3 to +2.5) |
| The product's past return rate | 0.757 (0.732 to 0.780) | 0.705 (0.664 to 0.746) | 0.367 (0.335 to 0.404) | 0.8 (0.4 to 1.5) | +0.2 (-0.4 to +0.9) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.799 (0.765 to 0.834) | 0.321 (0.288 to 0.354) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.017 (-0.024 to -0.010) | +0.000 (-0.008 to +0.009) | -0.001 (-0.004 to +0.003) |
| Regression minus Google | +0.064 (+0.045 to +0.084) | +0.020 (-0.004 to +0.046) | -0.019 (-0.031 to -0.007) |
| Regression minus GBM + Google | -0.002 (-0.012 to +0.008) | +0.003 (-0.011 to +0.016) | -0.010 (-0.019 to -0.002) |
| GBM minus Google | +0.081 (+0.063 to +0.100) | +0.020 (-0.002 to +0.043) | -0.018 (-0.029 to -0.006) |
| GBM minus GBM + Google | +0.015 (+0.007 to +0.024) | +0.003 (-0.010 to +0.014) | -0.009 (-0.018 to -0.001) |
| Google minus GBM + Google | -0.066 (-0.081 to -0.051) | -0.018 (-0.034 to -0.001) | +0.008 (-0.005 to +0.022) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 14.9% (13.2% to 16.9%) | 26.8% (24.3% to 28.7%) | 44.8% (42.5% to 47.8%) |
| GBM | 14.6% (12.9% to 16.4%) | 27.0% (24.7% to 29.2%) | 46.1% (43.7% to 48.5%) |
| Google | 13.9% (12.1% to 15.7%) | 25.9% (23.4% to 28.0%) | 44.2% (41.5% to 46.7%) |
| GBM + Google | 15.1% (13.4% to 17.0%) | 27.1% (24.7% to 29.1%) | 45.4% (43.3% to 48.2%) |
| GBM, same formula without Google | 14.6% (12.9% to 16.4%) | 27.0% (24.7% to 29.2%) | 46.1% (43.7% to 48.5%) |
| GBM, tables only | 14.6% (12.9% to 16.3%) | 26.2% (24.0% to 28.5%) | 45.4% (42.8% to 47.9%) |
| GBM told the facts by hand | 15.4% (13.7% to 17.5%) | 27.4% (25.1% to 29.5%) | 46.4% (43.8% to 48.6%) |
| Google, tables only | 14.2% (12.5% to 15.8%) | 26.5% (24.3% to 28.7%) | 44.5% (41.8% to 46.9%) |
| Average of GBM and Google | 15.3% (13.2% to 16.8%) | 27.1% (24.7% to 29.1%) | 45.3% (42.7% to 47.8%) |
| The product's past return rate | 12.9% (10.8% to 15.0%) | 23.2% (20.9% to 25.6%) | 41.4% (38.7% to 44.1%) |
| True odds (the ceiling) | 24.3% (22.9% to 25.4%) | 38.3% (36.5% to 40.0%) | 56.1% (54.3% to 57.8%) |

## Twin orders: 216, of 216 customers

28.7% (23.6% to 33.8%) came back. Saying that of every order would give a log loss of 0.600 (0.553 to 0.646).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.470 (0.371 to 0.558) | 0.576 (0.502 to 0.651) | 0.656 (0.560 to 0.750) | 9.1 (7.8 to 10.5) | -9.1 (-10.4 to -7.8) |
| GBM | 0.592 (0.500 to 0.669) | 0.613 (0.537 to 0.694) | 0.626 (0.536 to 0.716) | 8.0 (6.7 to 9.3) | -8.0 (-9.3 to -6.7) |
| Google | 0.559 (0.477 to 0.636) | 0.647 (0.565 to 0.725) | 0.629 (0.552 to 0.711) | 8.8 (7.1 to 11.8) | +7.2 (+4.2 to +10.2) |
| GBM + Google | 0.528 (0.429 to 0.616) | 0.625 (0.549 to 0.704) | 0.666 (0.566 to 0.764) | 13.0 (11.3 to 14.6) | -13.0 (-14.6 to -11.3) |
| GBM, same formula without Google | 0.592 (0.500 to 0.669) | 0.613 (0.537 to 0.694) | 0.658 (0.560 to 0.754) | 12.3 (10.8 to 13.7) | -12.2 (-13.6 to -10.7) |
| GBM, tables only | 0.473 (0.369 to 0.559) | 0.573 (0.501 to 0.648) | 0.661 (0.563 to 0.759) | 9.7 (8.4 to 11.1) | -9.7 (-11.0 to -8.4) |
| GBM told the facts by hand | 0.753 (0.689 to 0.809) | 0.662 (0.587 to 0.742) | 0.571 (0.500 to 0.645) | 3.0 (2.2 to 4.8) | -2.8 (-4.2 to -1.5) |
| Google, tables only | 0.483 (0.381 to 0.569) | 0.581 (0.502 to 0.656) | 0.646 (0.557 to 0.742) | 7.9 (6.6 to 9.4) | -7.9 (-9.3 to -6.5) |
| Average of GBM and Google | 0.610 (0.534 to 0.682) | 0.657 (0.577 to 0.733) | 0.576 (0.509 to 0.648) | 3.9 (2.4 to 5.9) | -0.4 (-2.4 to +1.6) |
| The product's past return rate | 0.435 (0.345 to 0.515) | 0.580 (0.509 to 0.650) | 0.655 (0.560 to 0.751) | 9.3 (7.9 to 10.7) | -9.3 (-10.7 to -7.9) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.772 (0.698 to 0.840) | 0.497 (0.429 to 0.576) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.121 (-0.169 to -0.080) | -0.037 (-0.072 to -0.004) | +0.029 (+0.012 to +0.048) |
| Regression minus Google | -0.088 (-0.205 to +0.016) | -0.071 (-0.164 to +0.020) | +0.027 (-0.072 to +0.124) |
| Regression minus GBM + Google | -0.058 (-0.122 to +0.002) | -0.049 (-0.100 to +0.003) | -0.011 (-0.040 to +0.018) |
| GBM minus Google | +0.033 (-0.070 to +0.122) | -0.034 (-0.117 to +0.045) | -0.002 (-0.091 to +0.082) |
| GBM minus GBM + Google | +0.064 (+0.019 to +0.109) | -0.012 (-0.053 to +0.029) | -0.040 (-0.068 to -0.012) |
| Google minus GBM + Google | +0.031 (-0.051 to +0.120) | +0.022 (-0.038 to +0.085) | -0.038 (-0.131 to +0.055) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 11.2% (7.9% to 12.8%) | 18.1% (13.9% to 21.2%) | 31.2% (27.1% to 34.6%) |
| GBM | 11.8% (9.8% to 13.7%) | 21.4% (18.2% to 24.5%) | 34.5% (30.0% to 39.1%) |
| Google | 6.8% (5.0% to 10.2%) | 15.9% (12.1% to 18.7%) | 29.8% (25.6% to 33.6%) |
| GBM + Google | 10.6% (8.6% to 12.7%) | 18.1% (15.4% to 22.4%) | 34.8% (31.0% to 39.2%) |
| GBM, same formula without Google | 11.8% (9.8% to 13.7%) | 21.4% (18.2% to 24.5%) | 34.5% (30.0% to 39.1%) |
| GBM, tables only | 10.5% (7.8% to 12.7%) | 17.7% (13.9% to 21.6%) | 31.1% (26.9% to 34.6%) |
| GBM told the facts by hand | 13.4% (11.3% to 14.5%) | 23.9% (20.8% to 26.0%) | 40.0% (36.3% to 43.0%) |
| Google, tables only | 10.4% (8.0% to 12.1%) | 18.7% (15.6% to 21.9%) | 32.0% (28.1% to 35.8%) |
| Average of GBM and Google | 11.0% (8.1% to 13.3%) | 17.4% (14.6% to 20.7%) | 32.4% (28.6% to 36.4%) |
| The product's past return rate | 8.8% (7.5% to 10.0%) | 16.6% (14.6% to 18.1%) | 29.6% (26.4% to 32.3%) |
| True odds (the ceiling) | 14.4% (13.4% to 15.4%) | 26.5% (24.8% to 28.2%) | 46.1% (43.6% to 48.3%) |

## Twins: 108 pairs, 88 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 88 | All pairs, 108 | The other customer told something that is no problem with this product, 55 | The other customer told only of something that is over, and said so (few), 15 | The other customer told only of somebody else's problem (few), 18 | The other customer told nothing on the subject (few), 20 |
|---|---|---|---|---|---|---|
| Regression | 55.7% (45.3% to 65.9%) | 51.8% (41.7% to 61.1%) | 56.4% (41.8% to 69.1%) | 66.7% (41.7% to 86.7%) | 44.4% (22.2% to 66.7%) | 35.0% (15.0% to 56.7%) |
| GBM | 73.9% (63.8% to 83.0%) | 68.5% (59.2% to 76.8%) | 70.9% (57.9% to 81.8%) | 80.0% (54.8% to 100.0%) | 77.8% (54.8% to 94.4%) | 45.0% (25.0% to 65.8%) |
| Google | 85.2% (76.3% to 92.0%) | 83.3% (75.2% to 89.8%) | 80.0% (67.6% to 89.1%) | 93.3% (70.2% to 100.0%) | 94.4% (74.2% to 100.0%) | 75.0% (53.1% to 90.1%) |
| GBM + Google | 76.1% (66.3% to 85.2%) | 70.4% (61.2% to 78.7%) | 74.6% (61.7% to 85.5%) | 80.0% (54.8% to 100.0%) | 77.8% (54.8% to 94.4%) | 45.0% (25.0% to 65.8%) |
| GBM, same formula without Google | 73.9% (63.8% to 83.0%) | 68.5% (59.2% to 76.8%) | 70.9% (57.9% to 81.8%) | 80.0% (54.8% to 100.0%) | 77.8% (54.8% to 94.4%) | 45.0% (25.0% to 65.8%) |
| GBM, tables only | 58.0% (47.5% to 68.2%) | 52.8% (42.6% to 62.0%) | 56.4% (41.8% to 69.1%) | 66.7% (41.7% to 86.7%) | 55.6% (33.3% to 77.8%) | 30.0% (10.0% to 51.9%) |
| GBM told the facts by hand | 94.3% (87.4% to 98.9%) | 90.7% (83.8% to 95.4%) | 98.2% (90.4% to 100.0%) | 73.3% (48.0% to 93.3%) | 100.0% (82.4% to 100.0%) | 75.0% (53.1% to 95.0%) |
| Google, tables only | 60.2% (49.8% to 70.5%) | 53.7% (44.3% to 63.0%) | 54.5% (41.5% to 67.3%) | 80.0% (54.8% to 100.0%) | 61.1% (38.6% to 83.3%) | 25.0% (5.0% to 46.9%) |
| Average of GBM and Google | 88.6% (80.3% to 95.5%) | 84.3% (76.2% to 90.7%) | 83.6% (71.7% to 92.7%) | 93.3% (70.2% to 100.0%) | 100.0% (82.4% to 100.0%) | 65.0% (43.3% to 85.0%) |
| The product's past return rate | 50.0% (39.8% to 60.2%) | 50.0% (40.7% to 59.3%) | 50.0% (37.2% to 62.8%) | 50.0% (27.4% to 72.6%) | 50.0% (29.0% to 71.0%) | 50.0% (29.9% to 70.1%) |
| True odds (the ceiling) | 96.6% (90.5% to 100.0%) | 96.3% (90.9% to 99.1%) | 94.5% (85.2% to 100.0%) | 100.0% (79.6% to 100.0%) | 100.0% (82.4% to 100.0%) | 95.0% (76.4% to 100.0%) |
| Google, no photos | 81.8% (72.5% to 89.8%) | 75.9% (67.1% to 83.3%) | 74.6% (61.7% to 85.5%) | 93.3% (70.2% to 100.0%) | 94.4% (74.2% to 100.0%) | 50.0% (29.9% to 70.1%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.6% (40.3% to 60.8%) | 50.5% (41.2% to 59.7%) |
| More returns refused | 49.4% (39.2% to 59.7%) | 49.5% (40.3% to 58.8%) |
| More text by the customer, clearly above 50% | 63.6% (53.2% to 73.9%) | 60.7% (51.2% to 69.9%) |
| More conversations | 51.1% (40.9% to 61.3%) | 50.5% (41.2% to 59.7%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told (few) | 28 | 0.76 (0.48 to 0.92) | 0.79 (0.52 to 0.92) | 0.38 (0.00 to 0.71) | 0.71 (0.41 to 0.87) |
| Runs into something told in words only (few) | 24 | 0.73 (0.39 to 0.92) | 0.76 (0.46 to 0.91) | 0.25 (-0.22 to 0.63) | 0.65 (0.27 to 0.85) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 3 | 1.00 | 1.00 | 1.00 | 1.00 |
| Runs into something never told | 34 | 0.67 (0.40 to 0.86) | 0.69 (0.43 to 0.87) | 0.67 (0.42 to 0.83) | 0.69 (0.42 to 0.86) |
| Runs into nothing | 1,268 | 0.83 (0.81 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| False lead: told, but said to be over, or no problem here | 110 | 0.87 (0.80 to 0.93) | 0.86 (0.78 to 0.92) | 0.76 (0.66 to 0.85) | 0.85 (0.77 to 0.91) |
| Last contact by email | 473 | 0.84 (0.80 to 0.86) | 0.85 (0.83 to 0.88) | 0.78 (0.73 to 0.81) | 0.84 (0.81 to 0.86) |
| Last contact by chat | 343 | 0.78 (0.72 to 0.83) | 0.80 (0.75 to 0.84) | 0.72 (0.66 to 0.78) | 0.79 (0.73 to 0.83) |
| Last contact by phone | 514 | 0.84 (0.81 to 0.87) | 0.86 (0.83 to 0.88) | 0.77 (0.73 to 0.81) | 0.84 (0.81 to 0.87) |
| 1 conversation | 219 | 0.77 (0.70 to 0.82) | 0.79 (0.73 to 0.84) | 0.75 (0.69 to 0.81) | 0.79 (0.73 to 0.84) |
| 2 or 3 conversations | 377 | 0.85 (0.82 to 0.88) | 0.86 (0.83 to 0.89) | 0.80 (0.75 to 0.83) | 0.85 (0.82 to 0.88) |
| 4 to 7 conversations | 386 | 0.80 (0.75 to 0.84) | 0.82 (0.78 to 0.86) | 0.72 (0.66 to 0.77) | 0.80 (0.76 to 0.84) |
| 8 or more conversations | 348 | 0.85 (0.81 to 0.88) | 0.86 (0.83 to 0.89) | 0.77 (0.71 to 0.81) | 0.84 (0.80 to 0.88) |
| Was denied a return before | 248 | 0.84 (0.79 to 0.88) | 0.85 (0.80 to 0.89) | 0.72 (0.65 to 0.79) | 0.83 (0.78 to 0.87) |
| Told the shop a fact while being denied a return (few) | 1 | - | - | - | - |
| Never denied a return | 1,082 | 0.82 (0.80 to 0.84) | 0.84 (0.82 to 0.86) | 0.77 (0.74 to 0.79) | 0.82 (0.80 to 0.85) |
| Had an approved return that was never sent | 275 | 0.81 (0.74 to 0.85) | 0.83 (0.77 to 0.87) | 0.77 (0.71 to 0.82) | 0.82 (0.76 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent | 1,055 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.76 (0.73 to 0.79) | 0.83 (0.81 to 0.85) |
| Customer for less than a year | 175 | 0.78 (0.70 to 0.84) | 0.80 (0.73 to 0.85) | 0.70 (0.61 to 0.78) | 0.77 (0.70 to 0.84) |
| Customer for a year or more | 1,155 | 0.83 (0.81 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.74 to 0.79) | 0.83 (0.81 to 0.85) |
| On sale for less than 3 months | 94 | 0.80 (0.70 to 0.86) | 0.82 (0.74 to 0.87) | 0.69 (0.57 to 0.78) | 0.80 (0.70 to 0.86) |
| On sale for 3 months or more | 1,236 | 0.83 (0.80 to 0.84) | 0.84 (0.82 to 0.86) | 0.76 (0.74 to 0.79) | 0.83 (0.81 to 0.85) |
| No photo in any conversation | 824 | 0.82 (0.79 to 0.84) | 0.83 (0.81 to 0.86) | 0.75 (0.71 to 0.78) | 0.82 (0.79 to 0.84) |
| At least one photo | 506 | 0.84 (0.80 to 0.86) | 0.85 (0.83 to 0.88) | 0.78 (0.74 to 0.81) | 0.84 (0.81 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 96 | 78.1% (68.9% to 86.5%) | 74 | 89.2% (80.1% to 96.0%) | 81.1% (70.7% to 89.2%) |
| told by photo only | 32 | 31.2% (15.6% to 48.6%) | 31 | 71.0% (51.6% to 87.1%) | 41.9% (25.8% to 59.2%) |
| told in words and by photo (few) | 6 | 33.3% | 3 | 66.7% | 33.3% |
| never told | 32 | 3.1% (0.0% to 15.8%) | 0 | - | - |
| told less than 3 months ago (few) | 10 | 70.0% (39.7% to 90.0%) | 1 | 100.0% | 0.0% |
| told 3 to 12 months ago | 32 | 68.8% (51.4% to 84.4%) | 26 | 84.6% (66.5% to 96.2%) | 53.8% (34.6% to 73.1%) |
| told 1 to 2 years ago (few) | 29 | 58.6% (40.7% to 75.9%) | 25 | 80.0% (60.9% to 96.0%) | 84.0% (65.3% to 96.0%) |
| told more than 2 years ago | 63 | 65.1% (52.4% to 76.2%) | 56 | 83.9% (72.2% to 92.9%) | 69.6% (55.4% to 82.1%) |
| told by email | 52 | 67.3% (53.8% to 80.8%) | 44 | 84.1% (70.6% to 93.2%) | 70.5% (55.8% to 84.1%) |
| told by chat | 38 | 47.4% (31.6% to 63.2%) | 30 | 73.3% (55.5% to 86.7%) | 53.3% (36.1% to 73.3%) |
| told by phone | 44 | 77.3% (63.0% to 88.6%) | 34 | 91.2% (77.0% to 100.0%) | 79.4% (63.2% to 91.2%) |
| told no fact while being denied a return | 131 | 64.9% (56.4% to 73.3%) | 105 | 83.8% (75.6% to 90.5%) | 68.6% (59.1% to 77.1%) |
| told a fact while being denied a return (few) | 3 | 66.7% | 3 | 66.7% | 66.7% |
| told no fact about a return approved but never sent | 133 | 64.7% (56.2% to 72.9%) | 107 | 83.2% (75.0% to 89.7%) | 68.2% (58.9% to 76.6%) |
| told a fact about a return approved but never sent (few) | 1 | 100.0% | 1 | 100.0% | 100.0% |
| 1 conversation (few) | 23 | 60.9% (40.8% to 78.3%) | 20 | 80.0% (58.4% to 95.0%) | 75.0% (53.1% to 90.0%) |
| 2 or 3 conversations | 43 | 72.1% (57.3% to 86.1%) | 37 | 78.4% (62.8% to 91.9%) | 67.6% (51.5% to 81.1%) |
| 4 to 7 conversations | 40 | 60.0% (44.6% to 75.0%) | 33 | 87.9% (72.7% to 97.0%) | 75.8% (59.0% to 90.9%) |
| 8 or more conversations (few) | 28 | 64.3% (42.9% to 82.1%) | 18 | 88.9% (67.2% to 100.0%) | 50.0% (27.8% to 72.2%) |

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
| big_dog (few) | 4 | 100.0% | 4 | 75.0% | 100.0% | 3 | 0.0% |
| low_sugar (few) | 4 | 50.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| one_event (few) | 4 | 0.0% | 4 | 75.0% | 50.0% | 2 | 0.0% |
| tiny_counter (few) | 4 | 100.0% | 4 | 75.0% | 25.0% | 7 | 0.0% |
| android_home (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 7 | 0.0% |
| between_sizes (few) | 3 | 66.7% | 2 | 50.0% | 50.0% | 9 | 0.0% |
| nickel_allergy (few) | 3 | 100.0% | 3 | 66.7% | 33.3% | 3 | 0.0% |
| no_outdoor_space (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| no_plastic_food (few) | 3 | 100.0% | 3 | 100.0% | 66.7% | 2 | 0.0% |
| small_hands (few) | 3 | 66.7% | 3 | 33.3% | 66.7% | 1 | 0.0% |
| vegan (few) | 3 | 100.0% | 1 | 100.0% | 100.0% | 7 | 0.0% |
| wool_itch (few) | 3 | 100.0% | 2 | 100.0% | 0.0% | 10 | 0.0% (0.0% to 27.8%) |
| fragrance_sensitive (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 3 | 0.0% |
| hates_synthetics (few) | 2 | 50.0% | 2 | 100.0% | 50.0% | 16 | 12.5% (0.0% to 36.3%) |
| induction_hob (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 2 | 0.0% |
| mouthing_toddler (few) | 2 | 0.0% | 2 | 50.0% | 50.0% | 4 | 0.0% |
| no_drilling (few) | 2 | 100.0% | 2 | 100.0% | 50.0% | 3 | 0.0% |
| partner_vetoes (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 9 | 0.0% |
| back_injury (few) | 1 | 100.0% | 0 | - | - | 3 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| gluten_free (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| heavy_chewer (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 5 | 0.0% |
| low_vision (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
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
| everyday | 1,275 | 26 | 0.946 (0.891 to 0.986) | 61.5% (42.3% to 80.8%) | 0.6% (0.2% to 1.3%) |
| twins | 216 | 108 | 0.900 (0.857 to 0.937) | 65.7% (56.4% to 74.1%) | 2.8% (0.0% to 7.8%) |

### What the photos add

Everyday orders with a photo in view, 506: ranking score 0.775 (0.736 to 0.809) with photos, 0.784 (0.747 to 0.816) without, difference -0.009 (-0.019 to +0.002).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 74 | 89.2% (80.1% to 96.0%) | 89.2% (80.1% to 96.0%) | +0.0 (-3.9 to +3.9) |
| told by photo only | 31 | 71.0% (53.4% to 87.1%) | 45.2% (29.0% to 64.5%) | +25.8 (+7.4 to +41.9) |
| told in words and by photo (few) | 3 | 66.7% | 66.7% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 33 | 20 | -0.22 (-0.45 to +0.01) | -0.12 (-0.30 to +0.07) | -0.19 (-0.37 to -0.01) |
| twins, over or somebody else's, against all others | 33 | 75 | -0.27 (-0.49 to -0.08) | -0.11 (-0.29 to +0.05) | -0.17 (-0.35 to -0.00) |
| twins, over | 15 | 20 | -0.35 (-0.65 to -0.04) | -0.17 (-0.38 to +0.06) | -0.28 (-0.48 to -0.03) |
| twins, somebody else's | 18 | 20 | -0.12 (-0.35 to +0.10) | -0.09 (-0.30 to +0.13) | -0.13 (-0.35 to +0.09) |
| twins, no problem with this product | 55 | 20 | +0.06 (-0.17 to +0.30) | -0.01 (-0.20 to +0.16) | -0.03 (-0.21 to +0.15) |
| everyday, any | 97 | 1120 | +0.15 (+0.03 to +0.28) | +0.06 (-0.06 to +0.18) | +0.07 (-0.06 to +0.18) |
| everyday, over | 1 | 1120 | +0.00 | +0.20 | -0.08 |
| everyday, no problem with this product | 96 | 1120 | +0.15 (+0.04 to +0.26) | +0.06 (-0.06 to +0.17) | +0.07 (-0.05 to +0.19) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 1,549 | 0 | 0 | 10,581,502 | 5,303 | 41,484 | 0.64 |
| test | tables | 1,548 | 0 | 0 | 6,342,767 | 3,262 | 24,359 | 0.47 |
| test | no_photos | 588 | 0 | 0 | 5,149,942 | 7,548 | 39,844 | 0.57 |
| past | messy | 742 | 0 | 0 | 3,191,653 | 3,250 | 27,149 | 0.52 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KGFSHR8VVB4 | Down Alternative Comforter, King | 14% | 22% | 53% | 12% | 17% | no |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 17% | 71% | yes |
| Twins: told something that is no problem with this product | KDNTER7CX7V | Video Doorbell, 2K, Battery Powered | 11% | 9% | 19% | 9% | 3% | no |
| Twins: told only old news or somebody else's problem | K93ZBJBVXJ2 | Fleece Donut Dog Bed, 30 in | 11% | 10% | 16% | 9% | 6% | no |
| Twins: told nothing on the subject | K9M5DCE5HXW | Full-Motion TV Wall Mount, 32-65 in | 11% | 11% | 18% | 12% | 8% | yes |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 22% | 70% | yes |
| Everyday: runs into something a photo showed | K2ZQ2PHW4RT | Women's Satin Pajama Set, Notch Collar | 9% | 11% | 9% | 9% | 27% | yes |
| Everyday: runs into something never told | KKMFKY9F5VM | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 20% | 90% | yes |
| Everyday: a false lead | K4JYC42MPBR | Men's Corduroy Overshirt | 15% | 16% | 12% | 11% | 10% | no |
| Everyday: runs into nothing and came back | KK4C7RPVSGR | Women's Snap-Front House Dress | 26% | 23% | 18% | 13% | 74% | yes |
| Everyday: runs into nothing and was kept | KMB8S4JN9WS | Lick Mat and Slow Feeder Set | 12% | 12% | 11% | 11% | 3% | no |
| All test orders: the customer told a fact while being denied a return | KR9Z4YCDCWS | Men's Side-Elastic Relaxed Pants | 20% | 23% | 38% | 16% | 27% | no |
