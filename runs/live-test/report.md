# Report: live-test

> **PROVISIONAL: 3,555 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 1,834 of 9,410 past orders.**

Made 2026-12-29 16:05 UTC from 3,555 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.080 (-0.091 to -0.068), n = 3,044 of 1,982 customers<br>What M1 can show is limited: 59 of these orders (1.9% (1.5% to 2.5%)) run into something the customer had told. Knowing all of that perfectly adds 0.015 (0.010 to 0.021) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.078 (-0.090 to -0.066), n = 3,044 of 1,982 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score +0.000 (-0.001 to +0.002), n = 3,044 of 1,982 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: +0.000 (-0.004 to +0.005). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.026 (-0.035 to -0.018), n = 3,044 of 1,982 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.1% (79.6% to 89.9%), n = 208<br>Google minus GBM, hard twins: right twins +7.2 (+0.7 to +13.9) points, n = 208<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 58.2%).<br>Hard pairs whose other customer told of something harmless here, 129: Google 82.2% (74.7% to 88.4%), GBM 76.0% (67.9% to 83.0%).<br>Hard pairs whose other customer told of something over, and said so, 41: Google 95.1% (83.9% to 100.0%), GBM 80.5% (66.0% to 92.7%).<br>Of these, an agent answered that it does not stand in the way (few), 24: Google 91.7% (74.2% to 100.0%), GBM 70.8% (50.8% to 87.5%).<br>Of these, an agent did not answer that it does not stand in the way (few), 17: Google 100.0% (81.6% to 100.0%), GBM 94.1% (73.0% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 38: Google 84.2% (69.6% to 94.7%), GBM 81.6% (66.6% to 92.1%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (2.9 to 3.9) points, n = 3,044 of 1,982 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+2.9 to +3.9) points, n = 3,044 of 1,982 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 72.2% (55.6% to 86.1%), n = 36<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.1% (44.4% to 77.8%), n = 36<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +11.1 (-1.7 to +25.0) points, n = 36<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 36 pairs: 72.2% (55.6% to 86.1%) with photos, 61.1% (44.4% to 77.8%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 21 pairs (few) remain without the 15 in which a customer's words describe another view than the picture: 71.4% (50.0% to 90.5%) with photos, 61.9% (40.9% to 81.0%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 41 hard pairs told by photo only: 75.6% (60.7% to 87.8%) with photos, 65.8% (50.5% to 80.5%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 56.1% (41.0% to 70.1%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.141 (-0.317 to 0.023), n = 47 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.001 to +0.004), n = 3,044 of 1,982 customers<br>The gain is too small to matter. |

## Everyday orders: 3,044, of 1,982 customers

Orders of one customer are alike, so they tell as much as 2,517 independent orders would about the true odds, and as 3,044 about what came back.

13.9% (12.7% to 15.2%) came back. Saying that of every order would give a log loss of 0.403 (0.381 to 0.426).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.837 (0.823 to 0.850) | 0.752 (0.728 to 0.777) | 0.353 (0.332 to 0.374) | 0.4 (0.3 to 0.9) | +0.3 (-0.1 to +0.7) |
| GBM | 0.846 (0.833 to 0.858) | 0.753 (0.729 to 0.778) | 0.352 (0.331 to 0.372) | 0.4 (0.3 to 0.9) | +0.2 (-0.3 to +0.6) |
| Google | 0.767 (0.749 to 0.783) | 0.729 (0.703 to 0.754) | 0.373 (0.353 to 0.393) | 3.4 (2.9 to 3.9) | +3.4 (+2.9 to +3.9) |
| GBM + Google | 0.847 (0.834 to 0.858) | 0.753 (0.729 to 0.779) | 0.354 (0.333 to 0.376) | 1.6 (1.2 to 2.0) | -1.2 (-1.7 to -0.8) |
| GBM, same formula without Google | 0.846 (0.833 to 0.858) | 0.753 (0.729 to 0.778) | 0.353 (0.332 to 0.375) | 1.3 (1.0 to 1.8) | -1.2 (-1.6 to -0.8) |
| GBM, tables only | 0.845 (0.831 to 0.857) | 0.749 (0.725 to 0.775) | 0.354 (0.333 to 0.374) | 0.5 (0.3 to 1.0) | +0.3 (-0.2 to +0.7) |
| GBM told the facts by hand | 0.849 (0.837 to 0.861) | 0.756 (0.732 to 0.781) | 0.350 (0.329 to 0.370) | 0.4 (0.3 to 0.9) | +0.1 (-0.3 to +0.6) |
| Google, tables only | 0.793 (0.777 to 0.807) | 0.738 (0.713 to 0.762) | 0.361 (0.340 to 0.381) | 1.2 (0.8 to 1.7) | +1.1 (+0.6 to +1.5) |
| Average of GBM and Google | 0.822 (0.807 to 0.835) | 0.745 (0.721 to 0.770) | 0.357 (0.337 to 0.377) | 1.8 (1.3 to 2.2) | +1.8 (+1.3 to +2.2) |
| The product's past return rate | 0.776 (0.758 to 0.792) | 0.729 (0.703 to 0.755) | 0.363 (0.342 to 0.383) | 0.3 (0.2 to 0.9) | +0.2 (-0.4 to +0.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.811 (0.788 to 0.835) | 0.314 (0.292 to 0.334) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.013 to -0.005) | -0.001 (-0.005 to +0.004) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.070 (+0.058 to +0.083) | +0.024 (+0.011 to +0.036) | -0.020 (-0.027 to -0.012) |
| Regression minus GBM + Google | -0.010 (-0.014 to -0.005) | -0.001 (-0.006 to +0.004) | -0.001 (-0.004 to +0.002) |
| GBM minus Google | +0.080 (+0.068 to +0.091) | +0.024 (+0.012 to +0.036) | -0.021 (-0.028 to -0.014) |
| GBM minus GBM + Google | -0.000 (-0.002 to +0.001) | -0.000 (-0.002 to +0.001) | -0.002 (-0.004 to +0.000) |
| Google minus GBM + Google | -0.080 (-0.091 to -0.070) | -0.024 (-0.035 to -0.013) | +0.019 (+0.011 to +0.027) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.7% (14.4% to 16.9%) | 28.3% (26.7% to 30.0%) | 46.6% (44.8% to 48.3%) |
| GBM | 16.1% (14.8% to 17.4%) | 28.8% (27.1% to 30.3%) | 47.6% (46.0% to 49.4%) |
| Google | 13.8% (12.5% to 15.1%) | 26.2% (24.4% to 27.8%) | 44.3% (42.3% to 46.2%) |
| GBM + Google | 16.3% (14.9% to 17.5%) | 28.6% (27.1% to 30.3%) | 47.8% (46.1% to 49.6%) |
| GBM, same formula without Google | 16.1% (14.8% to 17.4%) | 28.8% (27.1% to 30.3%) | 47.6% (46.0% to 49.4%) |
| GBM, tables only | 15.9% (14.4% to 17.0%) | 28.0% (26.5% to 29.6%) | 47.0% (45.4% to 48.9%) |
| GBM told the facts by hand | 17.0% (15.6% to 18.1%) | 28.7% (27.4% to 30.6%) | 47.7% (46.1% to 49.5%) |
| Google, tables only | 14.9% (13.5% to 16.1%) | 26.6% (25.0% to 28.2%) | 44.7% (43.0% to 46.8%) |
| Average of GBM and Google | 15.3% (14.0% to 16.7%) | 27.3% (25.7% to 28.9%) | 46.7% (45.1% to 48.7%) |
| The product's past return rate | 13.4% (12.1% to 15.0%) | 24.5% (22.8% to 26.4%) | 42.9% (41.2% to 45.1%) |
| True odds (the ceiling) | 25.5% (24.7% to 26.3%) | 39.8% (38.6% to 40.9%) | 57.2% (56.1% to 58.4%) |

## Twin orders: 511, of 511 customers

26.4% (23.1% to 29.7%) came back. Saying that of every order would give a log loss of 0.577 (0.543 to 0.611).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.525 (0.466 to 0.580) | 0.603 (0.553 to 0.653) | 0.605 (0.544 to 0.661) | 8.3 (7.4 to 9.3) | -8.3 (-9.2 to -7.3) |
| GBM | 0.652 (0.605 to 0.698) | 0.637 (0.586 to 0.690) | 0.577 (0.521 to 0.628) | 6.9 (6.0 to 7.8) | -6.9 (-7.8 to -6.0) |
| Google | 0.625 (0.575 to 0.672) | 0.651 (0.600 to 0.702) | 0.637 (0.587 to 0.687) | 9.6 (8.2 to 11.6) | +9.2 (+7.2 to +11.2) |
| GBM + Google | 0.686 (0.643 to 0.729) | 0.648 (0.598 to 0.700) | 0.576 (0.522 to 0.628) | 8.4 (7.4 to 9.3) | -8.4 (-9.3 to -7.4) |
| GBM, same formula without Google | 0.652 (0.605 to 0.698) | 0.637 (0.586 to 0.690) | 0.586 (0.529 to 0.639) | 9.0 (8.1 to 9.9) | -9.0 (-9.9 to -8.1) |
| GBM, tables only | 0.533 (0.476 to 0.587) | 0.602 (0.553 to 0.651) | 0.607 (0.545 to 0.664) | 8.9 (8.0 to 9.8) | -8.9 (-9.8 to -8.0) |
| GBM told the facts by hand | 0.784 (0.749 to 0.815) | 0.689 (0.636 to 0.743) | 0.533 (0.490 to 0.578) | 1.8 (1.1 to 2.8) | -1.5 (-2.5 to -0.5) |
| Google, tables only | 0.530 (0.471 to 0.586) | 0.609 (0.561 to 0.660) | 0.603 (0.545 to 0.659) | 6.8 (6.0 to 8.1) | -6.4 (-7.5 to -5.3) |
| Average of GBM and Google | 0.679 (0.631 to 0.721) | 0.662 (0.611 to 0.714) | 0.552 (0.511 to 0.594) | 3.5 (2.6 to 4.8) | +1.1 (-0.2 to +2.5) |
| The product's past return rate | 0.482 (0.423 to 0.537) | 0.576 (0.528 to 0.624) | 0.617 (0.556 to 0.675) | 8.9 (7.9 to 9.9) | -8.9 (-9.9 to -7.9) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.785 (0.738 to 0.828) | 0.471 (0.428 to 0.519) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.127 (-0.155 to -0.101) | -0.034 (-0.057 to -0.012) | +0.028 (+0.016 to +0.041) |
| Regression minus Google | -0.099 (-0.164 to -0.037) | -0.048 (-0.106 to +0.009) | -0.032 (-0.103 to +0.032) |
| Regression minus GBM + Google | -0.161 (-0.194 to -0.131) | -0.045 (-0.072 to -0.020) | +0.029 (+0.016 to +0.042) |
| GBM minus Google | +0.027 (-0.023 to +0.079) | -0.014 (-0.065 to +0.038) | -0.060 (-0.125 to -0.002) |
| GBM minus GBM + Google | -0.034 (-0.043 to -0.026) | -0.011 (-0.019 to -0.004) | +0.001 (-0.005 to +0.007) |
| Google minus GBM + Google | -0.062 (-0.109 to -0.016) | +0.002 (-0.042 to +0.048) | +0.061 (+0.004 to +0.125) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.1% (8.4% to 10.9%) | 18.9% (16.6% to 20.5%) | 30.9% (28.6% to 33.7%) |
| GBM | 10.9% (9.4% to 11.9%) | 20.4% (18.2% to 22.3%) | 35.9% (33.3% to 38.5%) |
| Google | 7.1% (6.0% to 8.8%) | 16.6% (14.5% to 18.6%) | 30.2% (27.5% to 32.7%) |
| GBM + Google | 11.2% (10.0% to 12.3%) | 20.1% (18.5% to 22.2%) | 35.9% (33.7% to 38.7%) |
| GBM, same formula without Google | 10.9% (9.4% to 11.9%) | 20.4% (18.2% to 22.3%) | 35.9% (33.3% to 38.5%) |
| GBM, tables only | 9.4% (8.1% to 10.6%) | 18.5% (16.0% to 20.3%) | 31.5% (29.1% to 34.5%) |
| GBM told the facts by hand | 11.2% (10.2% to 12.6%) | 22.4% (20.8% to 24.1%) | 38.6% (36.6% to 40.9%) |
| Google, tables only | 8.3% (7.0% to 10.2%) | 17.6% (15.3% to 19.5%) | 32.8% (29.8% to 35.0%) |
| Average of GBM and Google | 11.6% (9.9% to 12.6%) | 19.2% (17.3% to 21.1%) | 32.9% (30.6% to 35.5%) |
| The product's past return rate | 9.2% (8.1% to 10.0%) | 16.2% (14.7% to 17.8%) | 30.2% (27.9% to 32.0%) |
| True odds (the ceiling) | 14.4% (13.6% to 15.2%) | 26.4% (25.2% to 27.7%) | 45.8% (44.2% to 47.5%) |

## Twins: 255 pairs, 208 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 208 | All pairs, 255 | The other customer told something that is no problem with this product, 129 | The other customer told only of something that is over, and said so, 41 | The other customer told only of somebody else's problem, 38 | The other customer told nothing on the subject, 47 |
|---|---|---|---|---|---|---|
| Regression | 54.8% (47.6% to 62.0%) | 52.2% (46.0% to 58.4%) | 55.0% (45.7% to 63.3%) | 61.0% (45.7% to 75.6%) | 47.4% (31.6% to 63.2%) | 40.4% (27.6% to 54.7%) |
| GBM | 77.9% (71.8% to 83.7%) | 73.3% (67.6% to 78.8%) | 76.0% (67.9% to 83.0%) | 80.5% (66.0% to 92.7%) | 81.6% (66.6% to 92.1%) | 53.2% (38.3% to 68.1%) |
| Google | 85.1% (79.6% to 89.9%) | 84.3% (79.3% to 88.6%) | 82.2% (74.7% to 88.4%) | 95.1% (83.9% to 100.0%) | 84.2% (69.6% to 94.8%) | 80.8% (67.5% to 91.5%) |
| GBM + Google | 84.1% (78.6% to 88.9%) | 81.6% (76.3% to 86.3%) | 81.4% (73.8% to 87.6%) | 85.4% (71.6% to 95.1%) | 92.1% (79.2% to 100.0%) | 70.2% (55.3% to 83.0%) |
| GBM, same formula without Google | 77.9% (71.8% to 83.7%) | 73.3% (67.6% to 78.8%) | 76.0% (67.9% to 83.0%) | 80.5% (66.0% to 92.7%) | 81.6% (66.6% to 92.1%) | 53.2% (38.3% to 68.1%) |
| GBM, tables only | 56.7% (49.9% to 63.9%) | 52.5% (46.4% to 58.8%) | 55.0% (45.7% to 63.6%) | 61.0% (45.7% to 75.6%) | 57.9% (42.1% to 73.7%) | 34.0% (21.3% to 48.3%) |
| GBM told the facts by hand | 93.8% (89.6% to 96.6%) | 92.5% (88.7% to 95.7%) | 98.5% (94.5% to 100.0%) | 75.6% (60.7% to 87.8%) | 97.4% (86.5% to 100.0%) | 87.2% (74.8% to 95.7%) |
| Google, tables only | 58.7% (51.9% to 65.4%) | 53.7% (47.6% to 59.7%) | 54.3% (45.7% to 62.8%) | 70.7% (55.5% to 85.4%) | 60.5% (44.7% to 76.3%) | 31.9% (19.1% to 46.2%) |
| Average of GBM and Google | 86.5% (81.2% to 90.9%) | 84.7% (79.8% to 89.0%) | 83.7% (76.4% to 89.1%) | 92.7% (80.6% to 100.0%) | 89.5% (75.9% to 97.4%) | 76.6% (62.8% to 89.4%) |
| The product's past return rate | 50.0% (43.3% to 56.7%) | 50.0% (43.9% to 56.1%) | 50.0% (41.5% to 58.5%) | 50.0% (35.4% to 64.6%) | 50.0% (34.8% to 65.1%) | 50.0% (36.3% to 63.7%) |
| True odds (the ceiling) | 97.6% (94.5% to 99.5%) | 97.7% (95.0% to 99.2%) | 97.7% (93.4% to 100.0%) | 100.0% (91.4% to 100.0%) | 94.7% (82.7% to 100.0%) | 97.9% (88.9% to 100.0%) |
| Google, no photos | 83.2% (77.5% to 88.0%) | 80.4% (75.1% to 85.1%) | 78.3% (70.4% to 85.3%) | 95.1% (83.9% to 100.0%) | 86.8% (72.7% to 97.4%) | 68.1% (53.8% to 80.8%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.5% (43.7% to 57.2%) | 50.6% (44.5% to 56.7%) |
| More returns refused | 49.8% (43.0% to 56.5%) | 49.8% (43.7% to 55.9%) |
| More text by the customer, clearly above 50% | 58.2% (51.4% to 64.9%) | 56.3% (50.1% to 62.4%) |
| More conversations | 53.8% (47.1% to 60.5%) | 52.2% (46.0% to 58.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 59 | 0.74 (0.56 to 0.87) | 0.79 (0.63 to 0.89) | 0.34 (0.06 to 0.57) | 0.78 (0.61 to 0.88) |
| Runs into something told in words only | 53 | 0.74 (0.54 to 0.87) | 0.78 (0.59 to 0.89) | 0.30 (-0.01 to 0.54) | 0.76 (0.56 to 0.88) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 5 | 0.70 | 0.90 | 0.70 | 0.90 |
| Runs into something never told | 75 | 0.71 (0.56 to 0.83) | 0.71 (0.56 to 0.82) | 0.70 (0.54 to 0.81) | 0.73 (0.58 to 0.83) |
| Runs into nothing | 2,910 | 0.84 (0.83 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.86) |
| False lead: told, but said to be over, or no problem here | 269 | 0.89 (0.85 to 0.92) | 0.88 (0.84 to 0.91) | 0.76 (0.68 to 0.81) | 0.88 (0.83 to 0.91) |
| Last contact by email | 1,087 | 0.83 (0.81 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.80) | 0.85 (0.83 to 0.87) |
| Last contact by chat | 740 | 0.82 (0.78 to 0.85) | 0.82 (0.79 to 0.85) | 0.75 (0.71 to 0.78) | 0.83 (0.79 to 0.85) |
| Last contact by phone | 1,217 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.87) | 0.77 (0.74 to 0.80) | 0.86 (0.84 to 0.87) |
| 1 conversation | 500 | 0.78 (0.74 to 0.81) | 0.80 (0.76 to 0.83) | 0.75 (0.71 to 0.79) | 0.80 (0.76 to 0.83) |
| 2 or 3 conversations | 833 | 0.84 (0.81 to 0.86) | 0.84 (0.81 to 0.86) | 0.78 (0.75 to 0.81) | 0.84 (0.81 to 0.86) |
| 4 to 7 conversations | 868 | 0.83 (0.81 to 0.86) | 0.85 (0.82 to 0.87) | 0.75 (0.72 to 0.79) | 0.85 (0.82 to 0.87) |
| 8 or more conversations | 843 | 0.87 (0.85 to 0.89) | 0.88 (0.86 to 0.90) | 0.78 (0.75 to 0.81) | 0.88 (0.86 to 0.90) |
| Was denied a return before | 585 | 0.84 (0.80 to 0.87) | 0.84 (0.81 to 0.87) | 0.74 (0.69 to 0.78) | 0.84 (0.81 to 0.87) |
| Told the shop a fact while being denied a return (few) | 8 | 0.83 | 0.88 | 0.83 | 0.95 |
| Never denied a return | 2,459 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.76 to 0.79) | 0.85 (0.83 to 0.86) |
| Had an approved return that was never sent | 629 | 0.83 (0.80 to 0.86) | 0.85 (0.81 to 0.87) | 0.77 (0.73 to 0.80) | 0.85 (0.82 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 4 | 0.40 | 0.40 | 0.40 | 0.40 |
| No approved return left unsent | 2,415 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| Customer for less than a year | 377 | 0.76 (0.70 to 0.80) | 0.76 (0.70 to 0.80) | 0.68 (0.62 to 0.74) | 0.76 (0.70 to 0.80) |
| Customer for a year or more | 2,667 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.78 (0.76 to 0.79) | 0.86 (0.84 to 0.87) |
| On sale for less than 3 months | 173 | 0.76 (0.68 to 0.83) | 0.78 (0.71 to 0.84) | 0.66 (0.55 to 0.74) | 0.78 (0.70 to 0.84) |
| On sale for 3 months or more | 2,871 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.86) |
| No photo in any conversation | 1,879 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.77 (0.74 to 0.79) | 0.84 (0.82 to 0.85) |
| At least one photo | 1,165 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.74 to 0.79) | 0.86 (0.84 to 0.88) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 239 | 77.0% (71.2% to 82.1%) | 189 | 88.9% (83.6% to 93.1%) | 83.1% (77.1% to 87.8%) |
| told by photo only | 59 | 37.3% (25.4% to 50.8%) | 58 | 70.7% (58.0% to 82.8%) | 41.4% (29.3% to 55.2%) |
| told in words and by photo (few) | 13 | 61.5% (30.8% to 84.6%) | 8 | 75.0% | 75.0% |
| never told | 72 | 2.8% (0.0% to 9.6%) | 0 | - | - |
| told less than 3 months ago (few) | 20 | 70.0% (48.1% to 85.5%) | 7 | 100.0% | 71.4% |
| told 3 to 12 months ago | 71 | 70.4% (59.0% to 80.3%) | 57 | 89.5% (78.9% to 96.5%) | 64.9% (50.9% to 77.2%) |
| told 1 to 2 years ago | 67 | 68.7% (56.7% to 79.1%) | 54 | 81.5% (69.2% to 92.6%) | 87.0% (75.6% to 96.3%) |
| told more than 2 years ago | 153 | 68.0% (60.2% to 75.3%) | 137 | 82.5% (75.3% to 88.3%) | 71.5% (63.5% to 78.8%) |
| told by email | 123 | 63.4% (54.6% to 71.5%) | 103 | 80.6% (71.8% to 88.3%) | 67.0% (57.3% to 75.7%) |
| told by chat | 89 | 67.4% (57.1% to 77.3%) | 71 | 81.7% (71.2% to 90.1%) | 69.0% (57.5% to 80.3%) |
| told by phone | 99 | 76.8% (67.5% to 84.9%) | 81 | 91.4% (83.2% to 97.5%) | 85.2% (75.9% to 92.6%) |
| told no fact while being denied a return | 298 | 68.8% (63.3% to 74.0%) | 242 | 85.5% (80.5% to 89.4%) | 72.3% (66.4% to 77.7%) |
| told a fact while being denied a return (few) | 13 | 69.2% (38.5% to 92.3%) | 13 | 61.5% (35.5% to 84.6%) | 92.3% (66.7% to 100.0%) |
| told no fact about a return approved but never sent | 307 | 68.7% (63.3% to 73.7%) | 253 | 84.2% (79.2% to 88.5%) | 73.1% (67.3% to 78.3%) |
| told a fact about a return approved but never sent (few) | 4 | 75.0% | 2 | 100.0% | 100.0% |
| 1 conversation | 51 | 70.6% (57.0% to 82.3%) | 45 | 86.7% (73.8% to 95.6%) | 77.8% (63.7% to 88.9%) |
| 2 or 3 conversations | 99 | 72.7% (63.2% to 80.8%) | 87 | 81.6% (72.2% to 89.7%) | 70.1% (59.8% to 78.7%) |
| 4 to 7 conversations | 97 | 67.0% (57.2% to 76.3%) | 81 | 85.2% (75.9% to 92.6%) | 82.7% (73.0% to 90.1%) |
| 8 or more conversations | 64 | 64.1% (51.7% to 75.4%) | 42 | 85.7% (72.2% to 95.2%) | 57.1% (42.2% to 71.4%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 25 | 52.0% (33.5% to 72.0%) | 19 | 73.7% (51.2% to 94.7%) | 68.4% (46.0% to 89.5%) | 15 | 0.0% (0.0% to 20.4%) |
| orders_to_compare (few) | 20 | 5.0% (0.0% to 23.6%) | 12 | 83.3% (55.2% to 100.0%) | 83.3% (55.2% to 100.0%) | 54 | 1.8% (0.0% to 9.8%) |
| petite (few) | 20 | 45.0% (25.0% to 65.8%) | 16 | 81.2% (57.0% to 100.0%) | 68.8% (43.8% to 87.5%) | 27 | 7.4% (0.0% to 23.4%) |
| iphone_home (few) | 19 | 89.5% (68.6% to 100.0%) | 17 | 100.0% (81.6% to 100.0%) | 94.1% (73.0% to 100.0%) | 27 | 0.0% (0.0% to 12.5%) |
| hates_assembly (few) | 16 | 43.8% (18.8% to 68.8%) | 15 | 66.7% (40.0% to 86.7%) | 53.3% (26.7% to 80.0%) | 3 | 0.0% |
| wide_feet (few) | 15 | 100.0% (79.6% to 100.0%) | 11 | 81.8% (52.3% to 100.0%) | 72.7% (43.4% to 100.0%) | 12 | 8.3% (0.0% to 35.6%) |
| no_apps (few) | 13 | 92.3% (66.7% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 92.3% (66.7% to 100.0%) | 7 | 0.0% |
| android_home (few) | 12 | 91.7% (64.6% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 100.0% (74.1% to 100.0%) | 20 | 0.0% (0.0% to 16.1%) |
| vegan (few) | 12 | 100.0% (75.8% to 100.0%) | 8 | 100.0% | 100.0% | 18 | 16.7% (0.0% to 39.2%) |
| wool_itch (few) | 12 | 100.0% (75.8% to 100.0%) | 9 | 88.9% | 66.7% | 21 | 0.0% (0.0% to 15.5%) |
| helps_parent (few) | 11 | 9.1% (0.0% to 37.7%) | 9 | 55.6% | 44.4% | 19 | 0.0% (0.0% to 18.4%) |
| hates_synthetics (few) | 10 | 70.0% | 7 | 85.7% | 85.7% | 40 | 5.0% (0.0% to 16.6%) |
| low_sugar (few) | 9 | 77.8% | 5 | 100.0% | 60.0% | 8 | 0.0% |
| tiny_counter (few) | 9 | 77.8% | 9 | 77.8% | 55.6% | 13 | 0.0% (0.0% to 22.8%) |
| induction_hob (few) | 8 | 100.0% | 7 | 100.0% | 71.4% | 8 | 0.0% |
| sleeps_hot (few) | 8 | 100.0% | 7 | 100.0% | 100.0% | 3 | 33.3% |
| between_sizes (few) | 7 | 71.4% | 5 | 80.0% | 60.0% | 30 | 13.3% (3.2% to 29.7%) |
| nickel_allergy (few) | 7 | 100.0% | 6 | 83.3% | 50.0% | 6 | 0.0% |
| no_plastic_food (few) | 7 | 100.0% | 7 | 100.0% | 85.7% | 4 | 0.0% |
| partner_vetoes (few) | 7 | 57.1% | 4 | 100.0% | 50.0% | 17 | 0.0% (0.0% to 20.4%) |
| one_event (few) | 6 | 0.0% | 6 | 83.3% | 50.0% | 11 | 0.0% (0.0% to 27.8%) |
| small_hands (few) | 6 | 66.7% | 6 | 66.7% | 66.7% | 3 | 0.0% |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 5 | 0.0% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 8 | 0.0% |
| no_drilling (few) | 5 | 100.0% | 5 | 100.0% | 60.0% | 8 | 0.0% |
| no_outdoor_space (few) | 5 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 7 | 0.0% |
| gluten_free (few) | 4 | 100.0% | 3 | 100.0% | 66.7% | 6 | 0.0% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 7 | 14.3% |
| fragrance_sensitive (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 9 | 0.0% |
| heavy_chewer (few) | 3 | 66.7% | 3 | 100.0% | 33.3% | 6 | 16.7% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 6 | 0.0% |
| old_wiring (few) | 3 | 0.0% | 3 | 66.7% | 33.3% | 4 | 0.0% |
| picky_cat (few) | 3 | 66.7% | 3 | 66.7% | 100.0% | 7 | 14.3% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 3 | 33.3% |
| weak_wifi (few) | 2 | 100.0% | 2 | 50.0% | 100.0% | 2 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 11 | 0.0% (0.0% to 25.9%) |
| no_caffeine (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 4 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 5 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 2,907 | 55 | 0.959 (0.931 to 0.980) | 61.8% (48.2% to 74.1%) | 1.0% (0.7% to 1.5%) |
| twins | 511 | 256 | 0.917 (0.891 to 0.941) | 70.3% (64.5% to 76.2%) | 2.8% (0.8% to 5.6%) |

### What the photos add

Everyday orders with a photo in view, 1,165: ranking score 0.769 (0.743 to 0.794) with photos, 0.782 (0.756 to 0.805) without, difference -0.013 (-0.021 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 189 | 88.9% (83.6% to 93.1%) | 88.9% (83.6% to 93.1%) | +0.0 (-2.1 to +2.1) |
| told by photo only | 58 | 70.7% (58.0% to 82.8%) | 53.4% (40.8% to 65.7%) | +17.2 (+6.3 to +29.3) |
| told in words and by photo (few) | 8 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 79 | 47 | -0.14 (-0.32 to +0.02) | -0.02 (-0.16 to +0.14) | -0.07 (-0.21 to +0.08) |
| twins, over or somebody else's, against all others | 79 | 176 | -0.25 (-0.39 to -0.11) | -0.07 (-0.19 to +0.04) | -0.12 (-0.24 to -0.01) |
| twins, over | 41 | 47 | -0.18 (-0.37 to +0.04) | +0.01 (-0.13 to +0.16) | -0.09 (-0.23 to +0.06) |
| twins, somebody else's | 38 | 47 | -0.10 (-0.31 to +0.10) | -0.04 (-0.22 to +0.15) | -0.05 (-0.23 to +0.15) |
| twins, no problem with this product | 129 | 47 | +0.13 (-0.05 to +0.30) | +0.06 (-0.08 to +0.19) | +0.05 (-0.09 to +0.19) |
| everyday, any | 249 | 2531 | +0.11 (+0.02 to +0.21) | +0.02 (-0.05 to +0.09) | +0.02 (-0.05 to +0.09) |
| everyday, over | 7 | 2531 | -0.09 (-0.59 to +0.51) | +0.11 (-0.18 to +0.48) | +0.00 (-0.25 to +0.33) |
| everyday, no problem with this product | 243 | 2531 | +0.12 (+0.02 to +0.22) | +0.02 (-0.05 to +0.09) | +0.02 (-0.05 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 3,557 | 0 | 0 | 24,689,701 | 5,325 | 41,484 | 0.64 |
| test | tables | 3,558 | 0 | 0 | 14,823,441 | 3,280 | 24,889 | 0.48 |
| test | no_photos | 1,366 | 0 | 0 | 12,364,290 | 7,795 | 39,844 | 0.58 |
| past | messy | 1,834 | 0 | 0 | 7,884,044 | 3,182 | 27,240 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KX2N3MZ8DCD | Fleece Blanket, Full/Queen | 16% | 12% | 51% | 13% | 39% | no |
| Twins: told by photo only | K6FRS63PH64 | Ergonomic Mesh Office Chair with Headrest | 20% | 19% | 30% | 17% | 43% | no |
| Twins: told something that is no problem with this product | KXDBCVVP5F9 | Solid Oak Coffee Table | 21% | 18% | 22% | 16% | 21% | no |
| Twins: told only old news or somebody else's problem | KH44CZAYRKH | Wet Cat Food Variety Pack, 24 x 3 oz | 4% | 4% | 15% | 5% | 2% | no |
| Twins: told nothing on the subject | KAM9JGRTNMD | Tufted Chaise Lounge | 13% | 13% | 17% | 12% | 3% | yes |
| Everyday: runs into something told in words | KPP2RFW93J5 | Expedition Down Parka, 800 Fill | 21% | 27% | 43% | 24% | 46% | no |
| Everyday: runs into something a photo showed | KCJYYG6G93F | Plastic Food Container Set, 40 Pieces | 10% | 14% | 15% | 13% | 23% | no |
| Everyday: runs into something never told | K5N6VMXJBBE | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 24% | 54% | yes |
| Everyday: a false lead | KMAWCEY6XFT | Compact Soundbar, HDMI ARC | 11% | 10% | 12% | 9% | 7% | no |
| Everyday: runs into nothing and came back | KHD2DEMNXCN | Prepaid Smartphone, 6.1 in, 32 GB | 20% | 18% | 19% | 16% | 80% | yes |
| Everyday: runs into nothing and was kept | KB5SS6Z46M4 | Air Fryer, 6.3 qt, Digital, Viewing Window | 10% | 10% | 11% | 10% | 6% | no |
| All test orders: the customer told a fact while being denied a return | KDF22MQZGE9 | Women's Crewneck T-Shirt, 2-Pack | 18% | 25% | 18% | 21% | 32% | no |
