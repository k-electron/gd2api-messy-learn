# Report: live-test

> **PROVISIONAL: 11,729 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 6,010 of 9,410 past orders.**

Made 2027-01-01 02:41 UTC from 11,729 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.084 (-0.091 to -0.077), n = 9,999 of 3,834 customers<br>What M1 can show is limited: 187 of these orders (1.9% (1.6% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.012 (0.010 to 0.015) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.084 (-0.091 to -0.077), n = 9,999 of 3,834 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.000 (-0.001 to +0.001), n = 9,999 of 3,834 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.000 (-0.003 to +0.003). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.030 to -0.020), n = 9,999 of 3,834 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.7% (82.8% to 88.3%), n = 684<br>Google minus GBM, hard twins: right twins +6.7 (+3.1 to +10.2) points, n = 684<br>Hard pairs whose other customer told of something harmless here, 446: Google 83.9% (80.2% to 87.2%), GBM 78.0% (74.0% to 81.8%).<br>Hard pairs whose other customer told of something over, and said so, 118: Google 90.7% (84.1% to 95.8%), GBM 81.4% (73.4% to 88.1%).<br>Of these, an agent answered that it does not stand in the way, 61: Google 88.5% (78.2% to 95.1%), GBM 73.8% (61.6% to 83.6%).<br>Of these, an agent did not answer that it does not stand in the way, 57: Google 93.0% (83.3% to 98.2%), GBM 89.5% (78.9% to 96.5%).<br>Hard pairs whose other customer told of somebody else's problem, 120: Google 87.5% (80.4% to 93.3%), GBM 80.0% (72.0% to 87.5%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.2 (2.9 to 3.6) points, n = 9,999 of 3,834 customers<br>Google, everyday: too high (+) or too low (-) by +3.2 (+2.9 to +3.6) points, n = 9,999 of 3,834 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.0% (69.7% to 85.6%), n = 118<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.0% (51.7% to 69.5%), n = 118<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.0 (+9.3 to +24.6) points, n = 118<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 118 pairs: 78.0% (69.7% to 85.6%) with photos, 61.0% (51.7% to 69.5%) without. The photos move Google from the wrong customer to the right one in 22 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 79 pairs remain without the 39 in which a customer's words describe another view than the picture: 77.2% (66.8% to 86.1%) with photos, 58.2% (47.2% to 68.5%) without. The photos move Google from the wrong customer to the right one in 16 pairs and from the right one to the wrong one in 1.<br>All 128 hard pairs told by photo only: 78.9% (71.0% to 85.9%) with photos, 62.5% (53.9% to 71.1%) without. The photos move Google from the wrong customer to the right one in 23 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 53.9% (45.3% to 62.3%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.006 (-0.102 to 0.097), n = 181 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.001 (-0.002 to +0.001), n = 9,999 of 3,834 customers<br>The gain is too small to matter. |

## Everyday orders: 9,999, of 3,834 customers

Orders of one customer are alike, so they tell as much as 6,024 independent orders would about the true odds, and as 8,858 about what came back.

14.1% (13.3% to 14.8%) came back. Saying that of every order would give a log loss of 0.406 (0.393 to 0.419).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.822 to 0.839) | 0.744 (0.731 to 0.757) | 0.358 (0.346 to 0.370) | 0.3 (0.2 to 0.6) | +0.3 (-0.0 to +0.5) |
| GBM | 0.840 (0.832 to 0.847) | 0.749 (0.736 to 0.762) | 0.356 (0.343 to 0.368) | 0.5 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google | 0.756 (0.746 to 0.767) | 0.723 (0.709 to 0.738) | 0.375 (0.363 to 0.387) | 3.2 (2.9 to 3.6) | +3.2 (+2.9 to +3.6) |
| GBM + Google | 0.840 (0.832 to 0.847) | 0.749 (0.736 to 0.762) | 0.356 (0.343 to 0.368) | 0.5 (0.3 to 0.7) | +0.1 (-0.2 to +0.3) |
| GBM, same formula without Google | 0.840 (0.832 to 0.847) | 0.749 (0.736 to 0.762) | 0.356 (0.343 to 0.368) | 0.4 (0.3 to 0.7) | +0.0 (-0.2 to +0.3) |
| GBM, tables only | 0.840 (0.833 to 0.848) | 0.747 (0.734 to 0.760) | 0.357 (0.345 to 0.369) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| GBM told the facts by hand | 0.841 (0.833 to 0.849) | 0.751 (0.738 to 0.765) | 0.354 (0.341 to 0.366) | 0.4 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google, tables only | 0.781 (0.771 to 0.791) | 0.727 (0.712 to 0.740) | 0.367 (0.354 to 0.379) | 1.1 (0.9 to 1.4) | +1.0 (+0.7 to +1.3) |
| Average of GBM and Google | 0.814 (0.805 to 0.822) | 0.740 (0.727 to 0.754) | 0.361 (0.349 to 0.372) | 1.7 (1.4 to 1.9) | +1.7 (+1.4 to +1.9) |
| The product's past return rate | 0.768 (0.758 to 0.779) | 0.719 (0.705 to 0.733) | 0.368 (0.356 to 0.381) | 0.2 (0.2 to 0.6) | +0.1 (-0.3 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.808 (0.795 to 0.821) | 0.317 (0.305 to 0.329) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.012 to -0.007) | -0.005 (-0.008 to -0.002) | +0.002 (+0.001 to +0.004) |
| Regression minus Google | +0.074 (+0.067 to +0.082) | +0.021 (+0.014 to +0.027) | -0.017 (-0.021 to -0.013) |
| Regression minus GBM + Google | -0.009 (-0.012 to -0.007) | -0.005 (-0.008 to -0.002) | +0.002 (+0.001 to +0.004) |
| GBM minus Google | +0.084 (+0.077 to +0.091) | +0.026 (+0.019 to +0.032) | -0.019 (-0.023 to -0.016) |
| GBM minus GBM + Google | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.001) | +0.000 (-0.000 to +0.000) |
| Google minus GBM + Google | -0.083 (-0.090 to -0.077) | -0.026 (-0.032 to -0.020) | +0.020 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 16.0% (15.2% to 16.6%) | 28.4% (27.5% to 29.3%) | 46.9% (45.9% to 47.9%) |
| GBM | 16.6% (15.8% to 17.3%) | 29.0% (28.1% to 29.9%) | 47.9% (46.9% to 48.9%) |
| Google | 14.5% (13.7% to 15.2%) | 26.3% (25.3% to 27.3%) | 44.1% (43.1% to 45.1%) |
| GBM + Google | 16.6% (15.9% to 17.4%) | 29.0% (28.1% to 29.9%) | 48.0% (47.0% to 48.9%) |
| GBM, same formula without Google | 16.6% (15.8% to 17.3%) | 29.0% (28.1% to 29.9%) | 47.9% (46.9% to 48.9%) |
| GBM, tables only | 16.3% (15.6% to 17.0%) | 28.7% (27.9% to 29.6%) | 47.3% (46.4% to 48.4%) |
| GBM told the facts by hand | 16.9% (16.2% to 17.6%) | 29.2% (28.3% to 30.1%) | 48.1% (47.1% to 49.0%) |
| Google, tables only | 15.2% (14.4% to 15.9%) | 26.8% (25.8% to 27.7%) | 44.7% (43.7% to 45.9%) |
| Average of GBM and Google | 16.2% (15.4% to 16.9%) | 27.9% (27.0% to 28.8%) | 46.5% (45.4% to 47.5%) |
| The product's past return rate | 13.2% (12.5% to 13.9%) | 24.6% (23.7% to 25.6%) | 43.3% (42.3% to 44.3%) |
| True odds (the ceiling) | 25.2% (24.7% to 25.7%) | 39.4% (38.7% to 40.1%) | 56.9% (56.1% to 57.6%) |

## Twin orders: 1,730, of 1,730 customers

25.6% (23.5% to 27.5%) came back. Saying that of every order would give a log loss of 0.568 (0.547 to 0.589).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.543 (0.512 to 0.572) | 0.645 (0.618 to 0.671) | 0.574 (0.539 to 0.608) | 8.5 (8.0 to 9.1) | -8.5 (-8.9 to -7.9) |
| GBM | 0.675 (0.650 to 0.699) | 0.684 (0.657 to 0.710) | 0.543 (0.512 to 0.575) | 6.7 (6.2 to 7.2) | -6.7 (-7.2 to -6.2) |
| Google | 0.660 (0.634 to 0.683) | 0.668 (0.640 to 0.694) | 0.605 (0.579 to 0.633) | 8.6 (8.0 to 9.8) | +8.6 (+7.6 to +9.7) |
| GBM + Google | 0.710 (0.687 to 0.731) | 0.694 (0.668 to 0.720) | 0.534 (0.504 to 0.564) | 5.9 (5.4 to 6.4) | -5.9 (-6.4 to -5.4) |
| GBM, same formula without Google | 0.675 (0.650 to 0.699) | 0.684 (0.657 to 0.710) | 0.544 (0.513 to 0.575) | 6.9 (6.4 to 7.4) | -6.9 (-7.4 to -6.4) |
| GBM, tables only | 0.549 (0.518 to 0.578) | 0.641 (0.613 to 0.667) | 0.577 (0.542 to 0.612) | 8.8 (8.3 to 9.3) | -8.8 (-9.3 to -8.3) |
| GBM told the facts by hand | 0.798 (0.781 to 0.816) | 0.726 (0.699 to 0.752) | 0.506 (0.481 to 0.532) | 1.6 (1.1 to 2.1) | -1.6 (-2.1 to -1.0) |
| Google, tables only | 0.534 (0.502 to 0.564) | 0.637 (0.609 to 0.663) | 0.575 (0.542 to 0.609) | 7.2 (6.7 to 7.9) | -6.7 (-7.3 to -6.1) |
| Average of GBM and Google | 0.712 (0.688 to 0.733) | 0.688 (0.660 to 0.714) | 0.528 (0.505 to 0.552) | 2.7 (2.1 to 3.4) | +0.9 (+0.3 to +1.6) |
| The product's past return rate | 0.496 (0.467 to 0.525) | 0.627 (0.598 to 0.652) | 0.582 (0.547 to 0.617) | 8.9 (8.3 to 9.4) | -8.9 (-9.4 to -8.3) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.783 (0.758 to 0.806) | 0.468 (0.442 to 0.494) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.133 (-0.147 to -0.119) | -0.039 (-0.052 to -0.027) | +0.031 (+0.024 to +0.038) |
| Regression minus Google | -0.117 (-0.148 to -0.084) | -0.023 (-0.052 to +0.006) | -0.031 (-0.066 to +0.001) |
| Regression minus GBM + Google | -0.167 (-0.184 to -0.151) | -0.050 (-0.064 to -0.036) | +0.040 (+0.032 to +0.049) |
| GBM minus Google | +0.016 (-0.011 to +0.043) | +0.016 (-0.010 to +0.043) | -0.062 (-0.093 to -0.033) |
| GBM minus GBM + Google | -0.035 (-0.039 to -0.031) | -0.011 (-0.014 to -0.007) | +0.009 (+0.007 to +0.012) |
| Google minus GBM + Google | -0.050 (-0.075 to -0.027) | -0.026 (-0.050 to -0.003) | +0.071 (+0.044 to +0.101) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.8% (8.0% to 9.9%) | 17.6% (16.3% to 18.8%) | 31.4% (30.0% to 32.9%) |
| GBM | 10.1% (9.3% to 11.0%) | 19.9% (18.6% to 21.0%) | 36.2% (34.6% to 37.6%) |
| Google | 8.4% (7.6% to 9.1%) | 17.3% (16.3% to 18.4%) | 32.2% (30.8% to 33.5%) |
| GBM + Google | 10.4% (9.7% to 11.4%) | 20.2% (19.1% to 21.3%) | 36.9% (35.6% to 38.3%) |
| GBM, same formula without Google | 10.1% (9.3% to 11.0%) | 19.9% (18.6% to 21.0%) | 36.2% (34.6% to 37.6%) |
| GBM, tables only | 8.7% (7.9% to 9.7%) | 17.5% (16.1% to 18.6%) | 31.9% (30.5% to 33.4%) |
| GBM told the facts by hand | 11.7% (11.1% to 12.4%) | 22.8% (21.8% to 23.8%) | 39.9% (38.7% to 41.3%) |
| Google, tables only | 8.5% (7.6% to 9.5%) | 17.3% (16.0% to 18.4%) | 32.4% (30.8% to 33.7%) |
| Average of GBM and Google | 11.2% (10.4% to 12.0%) | 19.7% (18.8% to 20.9%) | 34.5% (33.2% to 35.9%) |
| The product's past return rate | 8.6% (8.1% to 9.2%) | 16.6% (15.8% to 17.4%) | 30.4% (29.3% to 31.5%) |
| True odds (the ceiling) | 14.7% (14.3% to 15.1%) | 26.7% (26.0% to 27.4%) | 46.3% (45.4% to 47.2%) |

## Twins: 865 pairs, 684 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 684 | All pairs, 865 | The other customer told something that is no problem with this product, 446 | The other customer told only of something that is over, and said so, 118 | The other customer told only of somebody else's problem, 120 | The other customer told nothing on the subject, 181 |
|---|---|---|---|---|---|---|
| Regression | 53.9% (50.2% to 57.6%) | 50.9% (47.5% to 54.2%) | 53.1% (48.5% to 57.7%) | 55.9% (45.8% to 65.2%) | 55.0% (45.8% to 63.6%) | 39.2% (32.0% to 46.5%) |
| GBM | 79.0% (75.7% to 81.9%) | 74.7% (71.7% to 77.5%) | 78.0% (74.0% to 81.8%) | 81.4% (73.4% to 88.1%) | 80.0% (72.0% to 86.7%) | 58.6% (51.3% to 65.8%) |
| Google | 85.7% (82.8% to 88.3%) | 85.3% (82.8% to 87.6%) | 83.9% (80.2% to 87.2%) | 90.7% (84.1% to 95.8%) | 87.5% (80.4% to 92.5%) | 84.0% (77.9% to 88.9%) |
| GBM + Google | 84.7% (81.8% to 87.3%) | 82.2% (79.5% to 84.6%) | 83.2% (79.4% to 86.6%) | 85.6% (78.1% to 91.5%) | 89.2% (82.3% to 94.2%) | 72.9% (66.0% to 79.0%) |
| GBM, same formula without Google | 79.0% (75.7% to 81.9%) | 74.7% (71.7% to 77.5%) | 78.0% (74.0% to 81.8%) | 81.4% (73.4% to 88.1%) | 80.0% (72.0% to 86.7%) | 58.6% (51.3% to 65.8%) |
| GBM, tables only | 53.9% (50.2% to 57.9%) | 50.2% (46.8% to 53.5%) | 51.6% (46.9% to 56.2%) | 60.2% (50.0% to 68.6%) | 56.7% (46.7% to 65.8%) | 35.9% (28.7% to 43.1%) |
| GBM told the facts by hand | 94.0% (92.0% to 95.8%) | 93.8% (91.9% to 95.3%) | 97.1% (95.1% to 98.7%) | 78.0% (69.5% to 84.8%) | 98.3% (94.1% to 100.0%) | 92.8% (88.1% to 96.1%) |
| Google, tables only | 55.1% (51.4% to 58.8%) | 52.1% (48.8% to 55.6%) | 52.2% (47.6% to 56.8%) | 63.6% (54.6% to 72.0%) | 57.5% (48.3% to 66.0%) | 40.9% (33.7% to 48.2%) |
| Average of GBM and Google | 87.6% (84.9% to 90.1%) | 86.6% (84.2% to 88.9%) | 85.9% (82.3% to 89.0%) | 91.5% (85.1% to 96.6%) | 90.0% (83.3% to 95.0%) | 82.9% (76.7% to 87.8%) |
| The product's past return rate | 50.0% (46.3% to 53.7%) | 50.0% (46.7% to 53.3%) | 50.0% (45.4% to 54.6%) | 50.0% (41.1% to 58.9%) | 50.0% (41.2% to 58.8%) | 50.0% (42.8% to 57.2%) |
| True odds (the ceiling) | 97.8% (96.4% to 98.8%) | 97.9% (96.7% to 98.8%) | 98.2% (96.5% to 99.3%) | 99.2% (95.4% to 100.0%) | 95.0% (89.5% to 98.3%) | 98.3% (95.2% to 100.0%) |
| Google, no photos | 82.5% (79.4% to 85.4%) | 81.5% (78.7% to 84.0%) | 80.3% (76.3% to 83.7%) | 89.0% (82.1% to 94.1%) | 84.2% (76.6% to 90.8%) | 77.9% (71.3% to 83.4%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.3% to 53.8%) | 50.1% (46.8% to 53.4%) |
| More returns refused | 49.9% (46.2% to 53.7%) | 50.0% (46.7% to 53.3%) |
| More text by the customer | 51.4% (47.6% to 55.1%) | 50.9% (47.6% to 54.2%) |
| More conversations | 49.7% (46.0% to 53.4%) | 49.5% (46.2% to 52.8%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 187 | 0.70 (0.59 to 0.78) | 0.72 (0.61 to 0.80) | 0.34 (0.19 to 0.48) | 0.73 (0.63 to 0.81) |
| Runs into something told in words only | 158 | 0.68 (0.56 to 0.78) | 0.70 (0.57 to 0.79) | 0.28 (0.10 to 0.44) | 0.71 (0.59 to 0.80) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 25 | 0.71 (0.40 to 0.88) | 0.76 (0.49 to 0.92) | 0.65 (0.34 to 0.82) | 0.79 (0.55 to 0.93) |
| Runs into something never told | 261 | 0.76 (0.70 to 0.82) | 0.77 (0.71 to 0.82) | 0.72 (0.65 to 0.78) | 0.77 (0.71 to 0.82) |
| Runs into nothing | 9,551 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 841 | 0.84 (0.82 to 0.87) | 0.84 (0.82 to 0.87) | 0.72 (0.68 to 0.76) | 0.84 (0.81 to 0.87) |
| Last contact by email | 3,557 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| Last contact by chat | 2,480 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.74 (0.72 to 0.76) | 0.83 (0.81 to 0.85) |
| Last contact by phone | 3,962 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,693 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 2,703 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.85) |
| 4 to 7 conversations | 2,858 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 2,745 | 0.87 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 2,037 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.85 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 44 | 0.66 (0.43 to 0.82) | 0.74 (0.53 to 0.87) | 0.57 (0.33 to 0.76) | 0.73 (0.51 to 0.87) |
| Never denied a return | 7,962 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,067 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 16 | 0.56 (-0.01 to 0.88) | 0.71 (0.23 to 0.95) | 0.82 (0.51 to 0.98) | 0.73 (0.28 to 0.95) |
| No approved return left unsent | 7,932 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.75 (0.74 to 0.77) | 0.84 (0.83 to 0.84) |
| Customer for less than a year | 1,267 | 0.77 (0.73 to 0.79) | 0.77 (0.74 to 0.80) | 0.71 (0.67 to 0.74) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 8,732 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.86) |
| On sale for less than 3 months | 600 | 0.70 (0.65 to 0.74) | 0.73 (0.69 to 0.77) | 0.61 (0.55 to 0.66) | 0.73 (0.69 to 0.77) |
| On sale for 3 months or more | 9,399 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| No photo in any conversation | 6,136 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 3,863 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 796 | 75.4% (72.2% to 78.4%) | 652 | 87.0% (84.2% to 89.3%) | 81.4% (78.3% to 84.2%) |
| told by photo only | 182 | 44.5% (37.4% to 51.8%) | 178 | 77.5% (70.9% to 83.2%) | 48.9% (41.6% to 56.2%) |
| told in words and by photo | 59 | 78.0% (65.9% to 88.3%) | 35 | 94.3% (81.4% to 100.0%) | 80.0% (64.1% to 91.4%) |
| never told | 254 | 2.0% (0.4% to 4.5%) | 0 | - | - |
| told less than 3 months ago | 71 | 70.4% (58.8% to 81.4%) | 38 | 94.7% (82.7% to 100.0%) | 79.0% (63.6% to 92.1%) |
| told 3 to 12 months ago | 235 | 72.3% (66.1% to 78.5%) | 195 | 88.7% (83.5% to 93.3%) | 71.8% (65.1% to 78.5%) |
| told 1 to 2 years ago | 230 | 70.4% (64.2% to 76.5%) | 196 | 84.7% (79.0% to 89.8%) | 80.6% (74.5% to 85.7%) |
| told more than 2 years ago | 501 | 68.9% (64.5% to 73.2%) | 436 | 83.3% (79.5% to 86.7%) | 72.9% (68.6% to 76.9%) |
| told by email | 405 | 67.7% (62.9% to 72.1%) | 349 | 84.2% (80.0% to 88.2%) | 70.8% (65.8% to 75.4%) |
| told by chat | 290 | 65.9% (60.1% to 71.4%) | 233 | 84.1% (78.9% to 88.4%) | 71.7% (65.6% to 77.2%) |
| told by phone | 342 | 76.6% (71.8% to 81.0%) | 283 | 87.6% (83.3% to 91.2%) | 82.0% (77.1% to 86.2%) |
| told no fact while being denied a return | 982 | 69.9% (66.7% to 72.8%) | 817 | 85.7% (83.1% to 88.0%) | 74.5% (71.4% to 77.4%) |
| told a fact while being denied a return | 55 | 74.6% (61.7% to 85.5%) | 48 | 79.2% (65.7% to 89.6%) | 77.1% (63.5% to 89.6%) |
| told no fact about a return approved but never sent | 1,020 | 70.3% (67.3% to 73.2%) | 852 | 85.8% (83.3% to 88.0%) | 74.5% (71.4% to 77.3%) |
| told a fact about a return approved but never sent (few) | 17 | 58.8% (35.2% to 83.3%) | 13 | 53.8% (23.1% to 76.9%) | 84.6% (57.8% to 100.0%) |
| 1 conversation | 170 | 74.1% (66.9% to 81.1%) | 151 | 87.4% (81.2% to 92.0%) | 80.1% (73.1% to 86.1%) |
| 2 or 3 conversations | 333 | 73.3% (68.3% to 77.8%) | 302 | 83.4% (78.8% to 87.4%) | 71.9% (66.5% to 76.6%) |
| 4 to 7 conversations | 321 | 68.5% (63.1% to 73.8%) | 266 | 86.5% (81.8% to 90.2%) | 78.6% (73.2% to 83.1%) |
| 8 or more conversations | 213 | 64.3% (57.3% to 70.9%) | 146 | 84.9% (78.2% to 90.4%) | 67.8% (59.9% to 74.9%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 81 | 8.6% (3.6% to 16.8%) | 46 | 67.4% (53.0% to 80.4%) | 87.0% (74.3% to 95.7%) | 172 | 1.2% (0.0% to 6.3%) |
| petite | 70 | 61.4% (49.5% to 73.0%) | 51 | 86.3% (74.3% to 94.1%) | 68.6% (55.0% to 80.4%) | 88 | 9.1% (3.4% to 17.0%) |
| tall | 66 | 62.1% (49.2% to 74.2%) | 43 | 79.1% (64.8% to 90.7%) | 76.7% (62.3% to 88.4%) | 57 | 1.8% (0.0% to 9.3%) |
| iphone_home | 55 | 78.2% (65.6% to 89.1%) | 50 | 86.0% (73.8% to 96.0%) | 96.0% (86.5% to 100.0%) | 86 | 1.2% (0.0% to 6.3%) |
| hates_assembly | 47 | 55.3% (40.4% to 68.6%) | 46 | 76.1% (62.1% to 87.0%) | 69.6% (55.2% to 82.6%) | 19 | 0.0% (0.0% to 16.8%) |
| hates_synthetics | 46 | 73.9% (59.6% to 86.7%) | 38 | 92.1% (79.2% to 100.0%) | 86.8% (72.7% to 97.4%) | 113 | 4.4% (0.9% to 9.9%) |
| android_home | 44 | 88.6% (76.0% to 97.7%) | 39 | 92.3% (79.7% to 100.0%) | 97.4% (86.8% to 100.0%) | 63 | 0.0% (0.0% to 6.0%) |
| wide_feet | 44 | 100.0% (91.6% to 100.0%) | 33 | 90.9% (76.4% to 100.0%) | 60.6% (43.7% to 75.8%) | 49 | 8.2% (0.0% to 19.3%) |
| wool_itch | 42 | 92.9% (81.0% to 100.0%) | 31 | 93.5% (79.3% to 100.0%) | 58.1% (40.8% to 77.4%) | 90 | 1.1% (0.0% to 6.0%) |
| no_apps | 37 | 94.6% (82.3% to 100.0%) | 37 | 100.0% (90.6% to 100.0%) | 97.3% (86.2% to 100.0%) | 26 | 3.9% (0.0% to 18.9%) |
| tiny_counter | 33 | 57.6% (40.8% to 75.8%) | 31 | 71.0% (53.4% to 87.1%) | 67.7% (50.1% to 83.9%) | 38 | 2.6% (0.0% to 13.5%) |
| partner_vetoes (few) | 30 | 30.0% (13.8% to 48.1%) | 21 | 90.5% (71.1% to 100.0%) | 76.2% (54.9% to 95.2%) | 64 | 0.0% (0.0% to 6.5%) |
| between_sizes (few) | 29 | 62.1% (44.0% to 79.3%) | 25 | 76.0% (56.0% to 92.0%) | 72.0% (52.4% to 88.0%) | 88 | 11.4% (5.3% to 20.4%) |
| vegan (few) | 29 | 93.1% (78.0% to 100.0%) | 19 | 100.0% (83.2% to 100.0%) | 100.0% (83.2% to 100.0%) | 48 | 8.3% (2.1% to 19.6%) |
| sleeps_hot (few) | 26 | 96.2% (81.1% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 75.0% (54.2% to 91.7%) | 15 | 6.7% (0.0% to 29.8%) |
| small_hands (few) | 26 | 76.9% (58.0% to 92.3%) | 25 | 88.0% (70.0% to 100.0%) | 64.0% (44.5% to 84.0%) | 12 | 0.0% (0.0% to 24.2%) |
| helps_parent (few) | 25 | 12.0% (0.0% to 30.0%) | 23 | 56.5% (36.8% to 74.4%) | 56.5% (34.8% to 74.4%) | 50 | 2.0% (0.0% to 10.5%) |
| low_sugar (few) | 25 | 88.0% (70.0% to 100.0%) | 20 | 100.0% (83.9% to 100.0%) | 70.0% (48.1% to 90.0%) | 27 | 0.0% (0.0% to 13.8%) |
| no_drilling (few) | 25 | 100.0% (86.7% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 78.3% (58.1% to 95.7%) | 26 | 0.0% (0.0% to 12.9%) |
| induction_hob (few) | 23 | 100.0% (85.7% to 100.0%) | 22 | 100.0% (85.1% to 100.0%) | 59.1% (36.4% to 81.8%) | 30 | 0.0% (0.0% to 11.7%) |
| fragrance_sensitive (few) | 20 | 95.0% (76.4% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 62.5% (37.5% to 81.5%) | 23 | 0.0% (0.0% to 16.1%) |
| no_plastic_food (few) | 18 | 100.0% (82.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 88.2% (65.7% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| back_injury (few) | 17 | 88.2% (65.7% to 100.0%) | 16 | 81.2% (57.0% to 100.0%) | 56.2% (31.2% to 76.9%) | 22 | 9.1% (0.0% to 27.8%) |
| nickel_allergy (few) | 17 | 94.1% (73.0% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (30.1% to 80.0%) | 12 | 0.0% (0.0% to 24.2%) |
| no_outdoor_space (few) | 17 | 100.0% (81.6% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 84.6% (57.8% to 100.0%) | 20 | 0.0% (0.0% to 16.1%) |
| big_dog (few) | 15 | 86.7% (62.1% to 100.0%) | 14 | 71.4% (42.9% to 92.9%) | 64.3% (35.7% to 85.7%) | 18 | 0.0% (0.0% to 19.4%) |
| heavy_chewer (few) | 14 | 71.4% (42.9% to 92.9%) | 14 | 85.7% (60.1% to 100.0%) | 57.1% (28.6% to 85.7%) | 21 | 4.8% (0.0% to 22.7%) |
| low_vision (few) | 14 | 78.6% (52.4% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 61.5% (35.5% to 84.6%) | 20 | 0.0% (0.0% to 16.8%) |
| gluten_free (few) | 13 | 100.0% (77.2% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 83.3% (55.2% to 100.0%) | 20 | 0.0% (0.0% to 16.1%) |
| old_wiring (few) | 13 | 38.5% (15.4% to 64.5%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 15 | 13.3% (0.0% to 37.9%) |
| picky_cat (few) | 13 | 53.8% (29.1% to 84.6%) | 12 | 75.0% (46.8% to 100.0%) | 83.3% (55.2% to 100.0%) | 16 | 12.5% (0.0% to 37.0%) |
| small_apartment (few) | 13 | 76.9% (49.7% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 91.7% (64.6% to 100.0%) | 25 | 4.0% (0.0% to 19.5%) |
| one_event (few) | 12 | 16.7% (0.0% to 44.8%) | 12 | 75.0% (46.8% to 100.0%) | 41.7% (16.7% to 75.0%) | 26 | 0.0% (0.0% to 14.3%) |
| narrow_feet (few) | 11 | 72.7% (43.4% to 100.0%) | 11 | 81.8% (52.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 26 | 3.9% (0.0% to 18.9%) |
| noise_sensitive (few) | 9 | 77.8% | 8 | 87.5% | 62.5% | 17 | 0.0% (0.0% to 19.4%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 8 | 12.5% |
| mouthing_toddler (few) | 8 | 50.0% | 8 | 62.5% | 75.0% | 17 | 0.0% (0.0% to 21.5%) |
| big_head (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 4 | 0.0% |
| no_caffeine (few) | 5 | 80.0% | 5 | 60.0% | 80.0% | 7 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 8 | 37.5% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 11 | 0.0% (0.0% to 25.9%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 11 | 9.1% (0.0% to 37.7%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 7 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 9,487 | 172 | 0.943 (0.924 to 0.961) | 58.1% (50.1% to 65.9%) | 1.0% (0.8% to 1.3%) |
| twins | 1,730 | 865 | 0.930 (0.919 to 0.942) | 72.5% (69.4% to 75.5%) | 2.8% (1.7% to 4.1%) |

### What the photos add

Everyday orders with a photo in view, 3,863: ranking score 0.763 (0.746 to 0.779) with photos, 0.773 (0.757 to 0.788) without, difference -0.010 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 652 | 87.0% (84.2% to 89.4%) | 87.0% (84.2% to 89.4%) | +0.0 (-0.9 to +0.9) |
| told by photo only | 178 | 77.5% (70.9% to 83.2%) | 59.0% (51.6% to 66.3%) | +18.5 (+12.0 to +25.3) |
| told in words and by photo | 35 | 94.3% (81.4% to 100.0%) | 94.3% (81.4% to 100.0%) | +0.0 (-11.5 to +11.5) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 238 | 181 | -0.01 (-0.10 to +0.09) | -0.01 (-0.10 to +0.07) | -0.05 (-0.13 to +0.03) |
| twins, over or somebody else's, against all others | 238 | 627 | -0.09 (-0.17 to +0.00) | -0.08 (-0.14 to -0.01) | -0.11 (-0.17 to -0.05) |
| twins, over | 118 | 181 | -0.02 (-0.14 to +0.11) | +0.03 (-0.06 to +0.12) | -0.04 (-0.14 to +0.04) |
| twins, somebody else's | 120 | 181 | +0.01 (-0.11 to +0.13) | -0.05 (-0.16 to +0.05) | -0.06 (-0.17 to +0.04) |
| twins, no problem with this product | 446 | 181 | +0.11 (+0.02 to +0.19) | +0.09 (+0.01 to +0.17) | +0.08 (+0.00 to +0.16) |
| everyday, any | 780 | 8281 | +0.08 (+0.03 to +0.14) | +0.03 (-0.01 to +0.07) | +0.04 (-0.01 to +0.08) |
| everyday, over | 30 | 8281 | +0.17 (-0.05 to +0.42) | +0.24 (+0.08 to +0.41) | +0.19 (+0.06 to +0.33) |
| everyday, no problem with this product | 754 | 8281 | +0.08 (+0.02 to +0.14) | +0.03 (-0.02 to +0.07) | +0.03 (-0.01 to +0.08) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 11,729 | 0 | 0 | 81,922,868 | 5,317 | 41,510 | 0.63 |
| test | tables | 11,733 | 0 | 0 | 49,064,265 | 3,311 | 25,240 | 0.48 |
| test | no_photos | 4,555 | 0 | 0 | 41,691,351 | 7,886 | 39,870 | 0.58 |
| past | messy | 6,010 | 0 | 0 | 25,594,492 | 3,222 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K2XRS8MR37K | Personal Blender with Two Cups | 21% | 34% | 46% | 35% | 56% | no |
| Twins: told by photo only | K8NY24PBFSC | Solid Maple Kitchen Island | 18% | 20% | 31% | 20% | 75% | yes |
| Twins: told something that is no problem with this product | KQQ6RAM4P59 | Petite Knit Pajama Set | 21% | 22% | 20% | 22% | 13% | no |
| Twins: told only old news or somebody else's problem | KTV9VXQK3B3 | Electric Standing Desk, 55 x 28 in | 13% | 12% | 15% | 12% | 4% | no |
| Twins: told nothing on the subject | KSGHKRY7AMZ | Ergonomic Mesh Office Chair with Headrest | 13% | 12% | 15% | 12% | 9% | no |
| Everyday: runs into something told in words | K93GKA725SR | Women's Cotton Leggings, 2-Pack | 43% | 47% | 42% | 45% | 71% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 26% | 31% | yes |
| Everyday: runs into something never told | K6B87P5HHHX | Women's Pleated Midi Skirt, Elastic Waist | 23% | 25% | 26% | 24% | 61% | no |
| Everyday: a false lead | KR5FAVWJT7Y | USB-C and Lightning Wall Charger, 30 W | 14% | 11% | 13% | 11% | 12% | no |
| Everyday: runs into nothing and came back | K8BSCPMBPNM | Men's Corduroy Overshirt | 16% | 16% | 20% | 16% | 6% | yes |
| Everyday: runs into nothing and was kept | K96B5HNNYNM | Fashion Watch, Rose Gold Tone | 8% | 6% | 11% | 6% | 5% | no |
| All test orders: the customer told a fact while being denied a return | KBW3CM79J4V | World Spice Collection, 20 Jars | 5% | 3% | 26% | 4% | 2% | no |
