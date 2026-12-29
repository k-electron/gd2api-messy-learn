# Report: live-test

> **PROVISIONAL: 3,175 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 1,620 of 9,410 past orders.**

Made 2026-12-29 13:40 UTC from 3,175 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.080 (-0.093 to -0.067), n = 2,718 of 1,842 customers<br>What M1 can show is limited: 51 of these orders (1.9% (1.4% to 2.5%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.009 to 0.020) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.079 (-0.092 to -0.065), n = 2,718 of 1,842 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.001), n = 2,718 of 1,842 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.006 to +0.004). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.026 (-0.035 to -0.017), n = 2,718 of 1,842 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.1% (80.4% to 90.9%), n = 187<br>Google minus GBM, hard twins: right twins +7.5 (+0.5 to +14.4) points, n = 187<br>Hard pairs whose other customer told of something harmless here, 115: Google 83.5% (75.6% to 89.6%), GBM 76.5% (68.0% to 84.4%).<br>Hard pairs whose other customer told of something over, and said so, 39: Google 94.9% (83.1% to 100.0%), GBM 82.0% (67.3% to 92.3%).<br>Of these, an agent answered that it does not stand in the way (few), 23: Google 91.3% (73.2% to 100.0%), GBM 73.9% (53.5% to 91.3%).<br>Of these, an agent did not answer that it does not stand in the way (few), 16: Google 100.0% (80.6% to 100.0%), GBM 93.8% (71.7% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 33: Google 84.9% (69.1% to 97.0%), GBM 81.8% (65.6% to 93.9%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (2.8 to 3.9) points, n = 2,718 of 1,842 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+2.8 to +3.9) points, n = 2,718 of 1,842 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 71.0% (53.4% to 87.1%), n = 31<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 58.1% (40.8% to 74.2%), n = 31<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +12.9 (-1.8 to +29.0) points, n = 31<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 31 pairs: 71.0% (53.4% to 87.1%) with photos, 58.1% (40.8% to 74.2%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 18 pairs (few) remain without the 13 in which a customer's words describe another view than the picture: 72.2% (49.1% to 88.9%) with photos, 61.1% (38.6% to 83.3%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 36 hard pairs told by photo only: 75.0% (58.9% to 88.9%) with photos, 63.9% (47.2% to 77.8%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 56.9% (40.9% to 71.7%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.092 (-0.284 to 0.098), n = 41 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.002 to +0.004), n = 2,718 of 1,842 customers<br>The gain is too small to matter. |

## Everyday orders: 2,718, of 1,842 customers

Orders of one customer are alike, so they tell as much as 2,300 independent orders would about the true odds, and as 2,718 about what came back.

13.9% (12.7% to 15.2%) came back. Saying that of every order would give a log loss of 0.403 (0.380 to 0.427).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.833 (0.818 to 0.846) | 0.746 (0.720 to 0.770) | 0.355 (0.334 to 0.379) | 0.5 (0.3 to 1.0) | +0.3 (-0.1 to +0.8) |
| GBM | 0.842 (0.828 to 0.854) | 0.747 (0.720 to 0.771) | 0.354 (0.332 to 0.377) | 0.3 (0.3 to 0.9) | +0.2 (-0.3 to +0.6) |
| Google | 0.762 (0.743 to 0.779) | 0.725 (0.698 to 0.751) | 0.373 (0.353 to 0.395) | 3.4 (2.8 to 3.9) | +3.4 (+2.8 to +3.9) |
| GBM + Google | 0.841 (0.827 to 0.854) | 0.747 (0.721 to 0.772) | 0.355 (0.333 to 0.378) | 1.0 (0.6 to 1.4) | -0.6 (-1.1 to -0.2) |
| GBM, same formula without Google | 0.842 (0.828 to 0.854) | 0.747 (0.720 to 0.771) | 0.355 (0.333 to 0.379) | 1.1 (0.7 to 1.6) | -0.7 (-1.2 to -0.3) |
| GBM, tables only | 0.841 (0.827 to 0.854) | 0.744 (0.718 to 0.768) | 0.356 (0.334 to 0.379) | 0.6 (0.4 to 1.1) | +0.3 (-0.2 to +0.8) |
| GBM told the facts by hand | 0.845 (0.831 to 0.857) | 0.750 (0.724 to 0.774) | 0.352 (0.331 to 0.375) | 0.5 (0.3 to 1.0) | +0.2 (-0.2 to +0.6) |
| Google, tables only | 0.788 (0.771 to 0.803) | 0.733 (0.708 to 0.759) | 0.362 (0.341 to 0.386) | 1.2 (0.8 to 1.7) | +1.1 (+0.5 to +1.6) |
| Average of GBM and Google | 0.818 (0.803 to 0.832) | 0.740 (0.714 to 0.765) | 0.359 (0.339 to 0.381) | 1.8 (1.4 to 2.3) | +1.8 (+1.3 to +2.2) |
| The product's past return rate | 0.773 (0.756 to 0.790) | 0.725 (0.698 to 0.749) | 0.364 (0.343 to 0.387) | 0.2 (0.2 to 0.9) | +0.1 (-0.4 to +0.7) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.807 (0.781 to 0.830) | 0.314 (0.292 to 0.337) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.014 to -0.004) | -0.001 (-0.006 to +0.004) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.070 (+0.057 to +0.085) | +0.021 (+0.006 to +0.035) | -0.018 (-0.027 to -0.010) |
| Regression minus GBM + Google | -0.008 (-0.013 to -0.003) | -0.001 (-0.007 to +0.005) | +0.000 (-0.003 to +0.003) |
| GBM minus Google | +0.080 (+0.067 to +0.093) | +0.022 (+0.008 to +0.035) | -0.019 (-0.027 to -0.012) |
| GBM minus GBM + Google | +0.001 (-0.001 to +0.002) | +0.000 (-0.002 to +0.002) | -0.001 (-0.002 to +0.001) |
| Google minus GBM + Google | -0.079 (-0.092 to -0.066) | -0.022 (-0.035 to -0.008) | +0.018 (+0.010 to +0.027) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.3% (14.0% to 16.7%) | 27.7% (26.0% to 29.3%) | 46.2% (44.3% to 48.1%) |
| GBM | 15.8% (14.5% to 17.2%) | 28.2% (26.5% to 29.9%) | 47.3% (45.4% to 49.1%) |
| Google | 13.7% (12.5% to 15.0%) | 25.5% (23.8% to 27.2%) | 43.9% (41.8% to 45.8%) |
| GBM + Google | 16.1% (14.7% to 17.5%) | 28.5% (26.5% to 30.1%) | 47.7% (45.6% to 49.2%) |
| GBM, same formula without Google | 15.8% (14.5% to 17.2%) | 28.2% (26.5% to 29.9%) | 47.3% (45.4% to 49.1%) |
| GBM, tables only | 15.5% (14.1% to 16.7%) | 27.3% (25.8% to 29.0%) | 46.7% (44.9% to 48.6%) |
| GBM told the facts by hand | 16.7% (15.3% to 18.2%) | 28.3% (26.7% to 30.1%) | 47.5% (45.6% to 49.3%) |
| Google, tables only | 14.9% (13.5% to 16.1%) | 26.1% (24.5% to 27.9%) | 44.2% (42.3% to 46.1%) |
| Average of GBM and Google | 15.0% (13.7% to 16.3%) | 26.7% (25.1% to 28.4%) | 46.3% (44.5% to 48.3%) |
| The product's past return rate | 13.0% (11.6% to 14.7%) | 23.8% (22.0% to 25.6%) | 42.9% (40.7% to 44.9%) |
| True odds (the ceiling) | 25.3% (24.3% to 26.1%) | 39.4% (38.1% to 40.6%) | 57.0% (55.6% to 58.1%) |

## Twin orders: 457, of 457 customers

27.1% (23.6% to 30.9%) came back. Saying that of every order would give a log loss of 0.585 (0.549 to 0.621).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.537 (0.475 to 0.590) | 0.602 (0.549 to 0.656) | 0.617 (0.553 to 0.682) | 8.3 (7.3 to 9.4) | -8.3 (-9.3 to -7.3) |
| GBM | 0.658 (0.606 to 0.705) | 0.640 (0.585 to 0.696) | 0.587 (0.526 to 0.645) | 6.9 (5.9 to 7.9) | -6.9 (-7.9 to -5.9) |
| Google | 0.617 (0.560 to 0.666) | 0.649 (0.595 to 0.703) | 0.643 (0.592 to 0.699) | 10.0 (8.5 to 12.1) | +9.5 (+7.3 to +11.6) |
| GBM + Google | 0.689 (0.639 to 0.733) | 0.650 (0.595 to 0.706) | 0.581 (0.522 to 0.639) | 7.5 (6.5 to 8.5) | -7.4 (-8.5 to -6.5) |
| GBM, same formula without Google | 0.658 (0.606 to 0.705) | 0.640 (0.585 to 0.696) | 0.593 (0.531 to 0.654) | 8.5 (7.5 to 9.5) | -8.5 (-9.5 to -7.5) |
| GBM, tables only | 0.543 (0.479 to 0.598) | 0.604 (0.551 to 0.658) | 0.616 (0.551 to 0.683) | 8.9 (7.9 to 9.9) | -8.9 (-9.8 to -7.9) |
| GBM told the facts by hand | 0.783 (0.746 to 0.817) | 0.690 (0.634 to 0.746) | 0.541 (0.492 to 0.589) | 1.7 (1.1 to 2.9) | -1.4 (-2.5 to -0.4) |
| Google, tables only | 0.545 (0.481 to 0.598) | 0.614 (0.559 to 0.669) | 0.607 (0.545 to 0.669) | 6.6 (5.8 to 8.0) | -6.6 (-7.7 to -5.5) |
| Average of GBM and Google | 0.674 (0.622 to 0.719) | 0.661 (0.608 to 0.717) | 0.560 (0.514 to 0.607) | 3.6 (2.7 to 5.1) | +1.3 (-0.2 to +2.7) |
| The product's past return rate | 0.484 (0.420 to 0.540) | 0.578 (0.522 to 0.627) | 0.629 (0.565 to 0.695) | 9.0 (8.0 to 10.1) | -9.0 (-10.1 to -8.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.786 (0.740 to 0.835) | 0.477 (0.428 to 0.524) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.121 (-0.148 to -0.095) | -0.037 (-0.061 to -0.014) | +0.030 (+0.017 to +0.044) |
| Regression minus Google | -0.079 (-0.147 to -0.015) | -0.046 (-0.106 to +0.014) | -0.027 (-0.098 to +0.043) |
| Regression minus GBM + Google | -0.151 (-0.182 to -0.123) | -0.048 (-0.075 to -0.022) | +0.035 (+0.021 to +0.051) |
| GBM minus Google | +0.041 (-0.015 to +0.096) | -0.009 (-0.062 to +0.045) | -0.057 (-0.122 to +0.007) |
| GBM minus GBM + Google | -0.030 (-0.040 to -0.022) | -0.010 (-0.017 to -0.004) | +0.005 (+0.001 to +0.010) |
| Google minus GBM + Google | -0.072 (-0.128 to -0.018) | -0.001 (-0.053 to +0.049) | +0.062 (-0.000 to +0.125) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.3% (8.6% to 11.2%) | 18.8% (16.5% to 21.1%) | 31.6% (28.9% to 34.5%) |
| GBM | 10.9% (9.6% to 12.1%) | 20.8% (18.3% to 22.8%) | 36.1% (33.6% to 39.1%) |
| Google | 7.2% (5.9% to 8.9%) | 16.3% (14.0% to 18.3%) | 29.5% (27.0% to 32.3%) |
| GBM + Google | 11.7% (10.0% to 12.8%) | 20.5% (18.7% to 22.5%) | 37.2% (34.6% to 39.6%) |
| GBM, same formula without Google | 10.9% (9.6% to 12.1%) | 20.8% (18.3% to 22.8%) | 36.1% (33.6% to 39.1%) |
| GBM, tables only | 9.6% (8.2% to 11.0%) | 19.1% (16.4% to 20.9%) | 32.3% (29.6% to 35.3%) |
| GBM told the facts by hand | 11.3% (10.0% to 12.8%) | 22.7% (21.0% to 24.4%) | 38.8% (36.8% to 41.6%) |
| Google, tables only | 8.8% (7.1% to 10.6%) | 18.2% (15.7% to 20.3%) | 33.5% (30.5% to 36.0%) |
| Average of GBM and Google | 11.8% (10.1% to 12.8%) | 19.2% (17.1% to 21.2%) | 32.3% (30.0% to 35.3%) |
| The product's past return rate | 9.2% (7.9% to 10.1%) | 16.5% (14.7% to 17.9%) | 30.6% (28.0% to 32.3%) |
| True odds (the ceiling) | 14.5% (13.8% to 15.3%) | 26.7% (25.4% to 28.0%) | 46.0% (44.3% to 47.8%) |

## Twins: 228 pairs, 187 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 187 | All pairs, 228 | The other customer told something that is no problem with this product, 115 | The other customer told only of something that is over, and said so, 39 | The other customer told only of somebody else's problem, 33 | The other customer told nothing on the subject, 41 |
|---|---|---|---|---|---|---|
| Regression | 58.8% (51.3% to 65.6%) | 55.3% (48.8% to 61.6%) | 58.3% (48.7% to 67.0%) | 64.1% (48.4% to 79.5%) | 54.5% (38.0% to 72.7%) | 39.0% (24.4% to 54.3%) |
| GBM | 78.6% (72.2% to 84.5%) | 73.7% (67.6% to 79.4%) | 76.5% (67.8% to 84.4%) | 82.0% (67.3% to 92.4%) | 81.8% (65.6% to 93.9%) | 51.2% (36.5% to 65.8%) |
| Google | 86.1% (80.4% to 90.9%) | 85.5% (80.4% to 89.9%) | 83.5% (75.6% to 90.4%) | 94.9% (83.1% to 100.0%) | 84.9% (69.1% to 97.0%) | 82.9% (68.7% to 92.7%) |
| GBM + Google | 84.0% (78.0% to 88.8%) | 81.6% (76.0% to 86.4%) | 81.7% (73.7% to 88.7%) | 87.2% (73.3% to 97.4%) | 87.9% (72.7% to 97.0%) | 70.7% (55.5% to 83.0%) |
| GBM, same formula without Google | 78.6% (72.2% to 84.5%) | 73.7% (67.6% to 79.4%) | 76.5% (67.8% to 84.4%) | 82.0% (67.3% to 92.4%) | 81.8% (65.6% to 93.9%) | 51.2% (36.5% to 65.8%) |
| GBM, tables only | 59.9% (52.4% to 66.8%) | 55.3% (48.8% to 61.8%) | 57.4% (47.8% to 66.1%) | 64.1% (48.4% to 77.3%) | 63.6% (45.5% to 78.8%) | 34.2% (19.5% to 49.5%) |
| GBM told the facts by hand | 93.6% (89.1% to 96.8%) | 92.1% (87.9% to 95.2%) | 98.3% (93.9% to 100.0%) | 76.9% (61.7% to 89.7%) | 97.0% (84.7% to 100.0%) | 85.4% (71.6% to 95.1%) |
| Google, tables only | 61.0% (53.8% to 67.9%) | 55.7% (49.2% to 62.0%) | 56.5% (47.4% to 65.2%) | 74.4% (58.9% to 87.2%) | 60.6% (42.4% to 75.8%) | 31.7% (17.1% to 47.0%) |
| Average of GBM and Google | 87.7% (82.2% to 92.0%) | 86.0% (80.9% to 90.3%) | 85.2% (77.6% to 91.3%) | 92.3% (79.7% to 100.0%) | 90.9% (76.4% to 100.0%) | 78.0% (63.3% to 90.2%) |
| The product's past return rate | 50.0% (42.9% to 57.1%) | 50.0% (43.6% to 56.4%) | 50.0% (41.0% to 59.0%) | 50.0% (35.0% to 65.0%) | 50.0% (33.9% to 66.1%) | 50.0% (35.4% to 64.6%) |
| True odds (the ceiling) | 97.9% (94.6% to 99.5%) | 97.8% (95.0% to 99.6%) | 97.4% (92.6% to 100.0%) | 100.0% (91.0% to 100.0%) | 97.0% (84.7% to 100.0%) | 97.6% (87.4% to 100.0%) |
| Google, no photos | 84.0% (78.0% to 89.3%) | 81.6% (76.0% to 86.4%) | 80.0% (71.8% to 87.0%) | 94.9% (83.1% to 100.0%) | 84.9% (69.1% to 97.0%) | 70.7% (55.5% to 82.9%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.3% (43.2% to 57.4%) | 50.2% (43.8% to 56.6%) |
| More returns refused | 49.7% (42.6% to 56.8%) | 49.8% (43.4% to 56.2%) |
| More text by the customer | 56.7% (49.5% to 64.2%) | 55.0% (48.5% to 61.4%) |
| More conversations | 53.2% (46.1% to 60.2%) | 51.5% (45.1% to 57.9%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 51 | 0.72 (0.51 to 0.85) | 0.78 (0.59 to 0.89) | 0.36 (0.09 to 0.61) | 0.79 (0.60 to 0.88) |
| Runs into something told in words only | 45 | 0.71 (0.46 to 0.85) | 0.76 (0.52 to 0.88) | 0.32 (0.02 to 0.59) | 0.76 (0.53 to 0.88) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 5 | 0.70 | 0.90 | 0.70 | 0.90 |
| Runs into something never told | 67 | 0.70 (0.54 to 0.83) | 0.70 (0.54 to 0.83) | 0.68 (0.53 to 0.81) | 0.72 (0.56 to 0.83) |
| Runs into nothing | 2,600 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| False lead: told, but said to be over, or no problem here | 240 | 0.88 (0.83 to 0.91) | 0.87 (0.81 to 0.91) | 0.75 (0.67 to 0.81) | 0.87 (0.81 to 0.91) |
| Last contact by email | 968 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.86) | 0.77 (0.73 to 0.80) | 0.84 (0.82 to 0.86) |
| Last contact by chat | 653 | 0.80 (0.76 to 0.83) | 0.81 (0.77 to 0.84) | 0.73 (0.69 to 0.77) | 0.81 (0.77 to 0.84) |
| Last contact by phone | 1,097 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.75 to 0.80) | 0.86 (0.84 to 0.87) |
| 1 conversation | 449 | 0.78 (0.73 to 0.82) | 0.79 (0.75 to 0.83) | 0.75 (0.70 to 0.79) | 0.79 (0.75 to 0.83) |
| 2 or 3 conversations | 744 | 0.83 (0.80 to 0.86) | 0.84 (0.80 to 0.86) | 0.78 (0.74 to 0.81) | 0.83 (0.80 to 0.86) |
| 4 to 7 conversations | 774 | 0.83 (0.80 to 0.85) | 0.84 (0.81 to 0.86) | 0.75 (0.71 to 0.78) | 0.84 (0.81 to 0.86) |
| 8 or more conversations | 751 | 0.87 (0.85 to 0.89) | 0.88 (0.86 to 0.90) | 0.78 (0.74 to 0.81) | 0.88 (0.86 to 0.90) |
| Was denied a return before | 524 | 0.83 (0.79 to 0.86) | 0.83 (0.80 to 0.87) | 0.72 (0.67 to 0.77) | 0.83 (0.79 to 0.86) |
| Told the shop a fact while being denied a return (few) | 6 | 0.60 | 0.89 | 0.77 | 0.89 |
| Never denied a return | 2,194 | 0.83 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.83 to 0.86) |
| Had an approved return that was never sent | 561 | 0.83 (0.79 to 0.86) | 0.84 (0.81 to 0.87) | 0.76 (0.72 to 0.80) | 0.84 (0.81 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 3 | 1.00 | 1.00 | 1.00 | 1.00 |
| No approved return left unsent | 2,157 | 0.83 (0.82 to 0.85) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| Customer for less than a year | 341 | 0.75 (0.69 to 0.80) | 0.76 (0.70 to 0.80) | 0.68 (0.61 to 0.74) | 0.76 (0.69 to 0.80) |
| Customer for a year or more | 2,377 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.86) |
| On sale for less than 3 months | 156 | 0.77 (0.69 to 0.83) | 0.79 (0.72 to 0.85) | 0.66 (0.56 to 0.74) | 0.79 (0.71 to 0.84) |
| On sale for 3 months or more | 2,562 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.83 to 0.86) |
| No photo in any conversation | 1,671 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.85) |
| At least one photo | 1,047 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.76 (0.73 to 0.79) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 212 | 78.8% (72.8% to 84.0%) | 171 | 90.1% (84.7% to 94.7%) | 83.0% (76.7% to 88.3%) |
| told by photo only | 52 | 38.5% (25.0% to 52.0%) | 50 | 72.0% (58.3% to 84.0%) | 42.0% (29.4% to 55.8%) |
| told in words and by photo (few) | 12 | 58.3% (25.0% to 83.3%) | 7 | 71.4% | 71.4% |
| never told | 64 | 3.1% (0.0% to 10.7%) | 0 | - | - |
| told less than 3 months ago (few) | 19 | 68.4% (46.0% to 89.5%) | 6 | 100.0% | 66.7% |
| told 3 to 12 months ago | 62 | 74.2% (62.1% to 85.5%) | 51 | 92.2% (81.5% to 98.0%) | 66.7% (52.9% to 80.4%) |
| told 1 to 2 years ago | 55 | 69.1% (56.0% to 81.8%) | 46 | 80.4% (66.8% to 91.3%) | 87.0% (74.3% to 95.7%) |
| told more than 2 years ago | 140 | 69.3% (61.2% to 77.0%) | 125 | 84.0% (76.6% to 89.6%) | 72.0% (63.6% to 79.2%) |
| told by email | 107 | 67.3% (57.9% to 75.7%) | 89 | 84.3% (75.3% to 91.0%) | 68.5% (58.3% to 77.5%) |
| told by chat | 76 | 65.8% (53.9% to 75.6%) | 63 | 79.4% (67.8% to 88.9%) | 66.7% (54.0% to 77.8%) |
| told by phone | 93 | 77.4% (67.9% to 86.0%) | 76 | 92.1% (83.8% to 97.4%) | 85.5% (75.9% to 93.4%) |
| told no fact while being denied a return | 266 | 69.9% (64.1% to 75.2%) | 218 | 86.2% (81.0% to 90.4%) | 72.9% (66.7% to 78.4%) |
| told a fact while being denied a return (few) | 10 | 80.0% (49.0% to 100.0%) | 10 | 70.0% (39.7% to 100.0%) | 90.0% (59.6% to 100.0%) |
| told no fact about a return approved but never sent | 273 | 70.3% (64.5% to 75.8%) | 227 | 85.5% (80.3% to 89.9%) | 73.6% (67.5% to 78.9%) |
| told a fact about a return approved but never sent (few) | 3 | 66.7% | 1 | 100.0% | 100.0% |
| 1 conversation | 45 | 71.1% (56.6% to 84.4%) | 40 | 85.0% (70.9% to 95.0%) | 77.5% (62.5% to 90.0%) |
| 2 or 3 conversations | 91 | 73.6% (63.7% to 82.4%) | 80 | 83.8% (74.2% to 91.2%) | 71.2% (60.5% to 81.2%) |
| 4 to 7 conversations | 84 | 70.2% (59.5% to 79.8%) | 71 | 85.9% (76.0% to 93.0%) | 81.7% (71.2% to 90.1%) |
| 8 or more conversations | 56 | 64.3% (51.1% to 77.6%) | 37 | 89.2% (75.3% to 97.3%) | 59.5% (43.2% to 75.7%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 21 | 57.1% (36.5% to 76.2%) | 17 | 76.5% (52.7% to 94.1%) | 64.7% (41.2% to 88.2%) | 13 | 0.0% (0.0% to 22.8%) |
| orders_to_compare (few) | 19 | 5.3% (0.0% to 24.6%) | 11 | 90.9% (62.3% to 100.0%) | 90.9% (62.3% to 100.0%) | 46 | 2.2% (0.0% to 11.4%) |
| petite (few) | 18 | 38.9% (16.7% to 61.4%) | 14 | 78.6% (52.4% to 100.0%) | 64.3% (35.7% to 85.7%) | 23 | 4.3% (0.0% to 21.0%) |
| iphone_home (few) | 17 | 88.2% (65.7% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 100.0% (79.6% to 100.0%) | 26 | 0.0% (0.0% to 12.9%) |
| hates_assembly (few) | 14 | 50.0% (26.8% to 73.2%) | 13 | 69.2% (38.5% to 92.3%) | 53.8% (29.1% to 76.9%) | 2 | 0.0% |
| wide_feet (few) | 14 | 100.0% (78.5% to 100.0%) | 9 | 88.9% | 88.9% | 11 | 9.1% (0.0% to 38.0%) |
| no_apps (few) | 12 | 100.0% (75.8% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 91.7% (64.6% to 100.0%) | 6 | 0.0% |
| android_home (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 100.0% (72.2% to 100.0%) | 18 | 0.0% (0.0% to 17.6%) |
| vegan (few) | 11 | 100.0% (74.1% to 100.0%) | 7 | 100.0% | 100.0% | 17 | 17.6% (0.0% to 41.0%) |
| wool_itch (few) | 11 | 100.0% (74.1% to 100.0%) | 9 | 88.9% | 66.7% | 21 | 0.0% (0.0% to 15.5%) |
| helps_parent (few) | 9 | 11.1% | 7 | 57.1% | 28.6% | 15 | 0.0% (0.0% to 21.5%) |
| sleeps_hot (few) | 8 | 100.0% | 7 | 100.0% | 100.0% | 3 | 33.3% |
| tiny_counter (few) | 8 | 87.5% | 8 | 87.5% | 62.5% | 12 | 0.0% (0.0% to 24.2%) |
| between_sizes (few) | 7 | 71.4% | 5 | 80.0% | 60.0% | 26 | 15.4% (3.7% to 33.5%) |
| hates_synthetics (few) | 7 | 71.4% | 5 | 100.0% | 80.0% | 37 | 5.4% (0.0% to 17.8%) |
| low_sugar (few) | 7 | 71.4% | 4 | 100.0% | 75.0% | 8 | 0.0% |
| induction_hob (few) | 6 | 100.0% | 6 | 100.0% | 66.7% | 7 | 0.0% |
| nickel_allergy (few) | 6 | 100.0% | 5 | 80.0% | 40.0% | 5 | 0.0% |
| no_plastic_food (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| small_hands (few) | 6 | 66.7% | 6 | 66.7% | 66.7% | 3 | 0.0% |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 5 | 0.0% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 8 | 0.0% |
| no_outdoor_space (few) | 5 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| one_event (few) | 5 | 0.0% | 5 | 80.0% | 60.0% | 9 | 0.0% |
| partner_vetoes (few) | 5 | 80.0% | 4 | 100.0% | 50.0% | 15 | 0.0% (0.0% to 21.5%) |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 6 | 0.0% |
| no_drilling (few) | 4 | 100.0% | 4 | 100.0% | 50.0% | 8 | 0.0% |
| fragrance_sensitive (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 8 | 0.0% |
| gluten_free (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 5 | 0.0% |
| heavy_chewer (few) | 3 | 66.7% | 3 | 100.0% | 33.3% | 6 | 16.7% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 6 | 0.0% |
| old_wiring (few) | 3 | 0.0% | 3 | 66.7% | 33.3% | 2 | 0.0% |
| small_apartment (few) | 3 | 66.7% | 3 | 100.0% | 100.0% | 7 | 14.3% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 3 | 33.3% |
| picky_cat (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 7 | 14.3% |
| weak_wifi (few) | 2 | 100.0% | 2 | 50.0% | 100.0% | 0 | - |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 10 | 0.0% (0.0% to 27.8%) |
| no_caffeine (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 4 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 2,600 | 47 | 0.955 (0.923 to 0.980) | 63.8% (49.4% to 77.1%) | 1.0% (0.6% to 1.5%) |
| twins | 457 | 229 | 0.918 (0.890 to 0.942) | 71.6% (65.5% to 77.3%) | 3.1% (1.3% to 6.2%) |

### What the photos add

Everyday orders with a photo in view, 1,047: ranking score 0.763 (0.733 to 0.792) with photos, 0.777 (0.748 to 0.804) without, difference -0.013 (-0.023 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 171 | 90.1% (84.7% to 94.2%) | 90.1% (84.7% to 94.2%) | +0.0 (-1.8 to +1.8) |
| told by photo only | 50 | 72.0% (58.3% to 84.0%) | 52.0% (38.0% to 66.0%) | +20.0 (+7.4 to +32.0) |
| told in words and by photo (few) | 7 | 71.4% | 85.7% | -14.3 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 72 | 41 | -0.09 (-0.28 to +0.09) | -0.00 (-0.16 to +0.16) | -0.06 (-0.21 to +0.10) |
| twins, over or somebody else's, against all others | 72 | 156 | -0.21 (-0.36 to -0.06) | -0.06 (-0.18 to +0.07) | -0.11 (-0.23 to +0.01) |
| twins, over | 39 | 41 | -0.14 (-0.36 to +0.08) | +0.01 (-0.16 to +0.17) | -0.08 (-0.24 to +0.07) |
| twins, somebody else's | 33 | 41 | -0.04 (-0.26 to +0.18) | -0.02 (-0.21 to +0.18) | -0.04 (-0.23 to +0.17) |
| twins, no problem with this product | 115 | 41 | +0.13 (-0.06 to +0.31) | +0.05 (-0.10 to +0.19) | +0.04 (-0.11 to +0.19) |
| everyday, any | 221 | 2268 | +0.09 (-0.00 to +0.20) | +0.02 (-0.06 to +0.09) | +0.01 (-0.07 to +0.09) |
| everyday, over | 5 | 2268 | -0.27 (-1.45 to +0.63) | +0.04 (-0.61 to +0.59) | -0.15 (-0.70 to +0.35) |
| everyday, no problem with this product | 217 | 2268 | +0.10 (+0.00 to +0.20) | +0.02 (-0.05 to +0.09) | +0.01 (-0.06 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 3,176 | 0 | 0 | 22,051,065 | 5,275 | 41,484 | 0.64 |
| test | tables | 3,177 | 0 | 0 | 13,234,103 | 3,261 | 24,889 | 0.48 |
| test | no_photos | 1,220 | 0 | 0 | 11,038,181 | 7,726 | 39,844 | 0.58 |
| past | messy | 1,620 | 0 | 0 | 6,964,799 | 3,198 | 27,240 | 0.52 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KFZ844RJK6K | Men's Shawl Collar Tuxedo Jacket | 54% | 55% | 53% | 50% | 88% | no |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 29% | 71% | yes |
| Twins: told something that is no problem with this product | KBT6XSVGKGM | Indoor Herb Garden Kit with Grow Light | 27% | 25% | 22% | 23% | 23% | no |
| Twins: told only old news or somebody else's problem | KYAGTHHBF54 | Magnetic Battery Pack for iPhone, 5,000 mAh | 10% | 10% | 16% | 10% | 4% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 17% | 7% | no |
| Everyday: runs into something told in words | KPP2RFW93J5 | Expedition Down Parka, 800 Fill | 21% | 27% | 43% | 26% | 46% | no |
| Everyday: runs into something a photo showed | KCJYYG6G93F | Plastic Food Container Set, 40 Pieces | 10% | 14% | 15% | 15% | 23% | no |
| Everyday: runs into something never told | KKMFKY9F5VM | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 25% | 90% | yes |
| Everyday: a false lead | KCXY3QZBRX2 | Universal Phone Grip and Stand | 13% | 11% | 12% | 11% | 8% | no |
| Everyday: runs into nothing and came back | KQN9A3N368N | Electric One-Hand Pruner, Cordless | 15% | 16% | 19% | 15% | 12% | yes |
| Everyday: runs into nothing and was kept | KVWP5455J7F | Enameled Steel Saucepan, 2.5 qt | 8% | 9% | 11% | 9% | 6% | no |
| All test orders: the customer told a fact while being denied a return | KDF22MQZGE9 | Women's Crewneck T-Shirt, 2-Pack | 18% | 25% | 18% | 25% | 32% | no |
