# Report: live-test

> **PROVISIONAL: 11,855 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 6,075 of 9,410 past orders.**

Made 2027-01-01 03:23 UTC from 11,855 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.084 (-0.091 to -0.077), n = 10,105 of 3,857 customers<br>What M1 can show is limited: 191 of these orders (1.9% (1.6% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.015) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.084 (-0.091 to -0.077), n = 10,105 of 3,857 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.000 (-0.001 to +0.001), n = 10,105 of 3,857 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.000 (-0.004 to +0.004). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.030 to -0.020), n = 10,105 of 3,857 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.5% (82.7% to 88.1%), n = 692<br>Google minus GBM, hard twins: right twins +6.7 (+3.2 to +10.1) points, n = 692<br>Hard pairs whose other customer told of something harmless here, 453: Google 83.7% (80.0% to 87.0%), GBM 77.9% (73.9% to 81.7%).<br>Hard pairs whose other customer told of something over, and said so, 118: Google 90.7% (84.1% to 95.8%), GBM 81.4% (73.4% to 88.1%).<br>Of these, an agent answered that it does not stand in the way, 61: Google 88.5% (78.2% to 95.1%), GBM 73.8% (61.6% to 83.6%).<br>Of these, an agent did not answer that it does not stand in the way, 57: Google 93.0% (83.3% to 98.2%), GBM 89.5% (78.9% to 96.5%).<br>Hard pairs whose other customer told of somebody else's problem, 121: Google 87.6% (80.5% to 93.4%), GBM 80.2% (72.2% to 86.8%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.2 (2.9 to 3.6) points, n = 10,105 of 3,857 customers<br>Google, everyday: too high (+) or too low (-) by +3.2 (+2.9 to +3.6) points, n = 10,105 of 3,857 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.1% (69.9% to 85.7%), n = 119<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.3% (52.4% to 69.8%), n = 119<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +16.8 (+9.3 to +24.4) points, n = 119<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 119 pairs: 78.1% (69.9% to 85.7%) with photos, 61.3% (52.4% to 69.8%) without. The photos move Google from the wrong customer to the right one in 22 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 80 pairs remain without the 39 in which a customer's words describe another view than the picture: 77.5% (67.2% to 86.2%) with photos, 58.8% (47.5% to 70.0%) without. The photos move Google from the wrong customer to the right one in 16 pairs and from the right one to the wrong one in 1.<br>All 129 hard pairs told by photo only: 79.1% (71.3% to 86.1%) with photos, 62.8% (54.2% to 70.7%) without. The photos move Google from the wrong customer to the right one in 23 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 53.9% (45.3% to 62.2%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.003 (-0.103 to 0.102), n = 183 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 10,105 of 3,857 customers<br>The gain is too small to matter. |

## Everyday orders: 10,105, of 3,857 customers

Orders of one customer are alike, so they tell as much as 6,065 independent orders would about the true odds, and as 8,978 about what came back.

14.1% (13.4% to 14.8%) came back. Saying that of every order would give a log loss of 0.406 (0.394 to 0.420).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.822 to 0.838) | 0.743 (0.729 to 0.757) | 0.358 (0.347 to 0.371) | 0.3 (0.2 to 0.6) | +0.2 (-0.0 to +0.5) |
| GBM | 0.840 (0.832 to 0.847) | 0.748 (0.734 to 0.762) | 0.356 (0.345 to 0.369) | 0.5 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google | 0.756 (0.745 to 0.766) | 0.723 (0.708 to 0.737) | 0.376 (0.364 to 0.388) | 3.2 (2.9 to 3.6) | +3.2 (+2.9 to +3.6) |
| GBM + Google | 0.840 (0.832 to 0.847) | 0.748 (0.734 to 0.762) | 0.356 (0.345 to 0.369) | 0.4 (0.3 to 0.7) | +0.0 (-0.2 to +0.3) |
| GBM, same formula without Google | 0.840 (0.832 to 0.847) | 0.748 (0.734 to 0.762) | 0.356 (0.345 to 0.369) | 0.4 (0.2 to 0.7) | -0.0 (-0.2 to +0.2) |
| GBM, tables only | 0.840 (0.832 to 0.848) | 0.746 (0.732 to 0.760) | 0.357 (0.346 to 0.370) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| GBM told the facts by hand | 0.841 (0.833 to 0.849) | 0.751 (0.737 to 0.764) | 0.355 (0.343 to 0.367) | 0.4 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google, tables only | 0.781 (0.771 to 0.790) | 0.726 (0.711 to 0.740) | 0.367 (0.355 to 0.381) | 1.1 (0.9 to 1.4) | +1.0 (+0.7 to +1.3) |
| Average of GBM and Google | 0.814 (0.805 to 0.822) | 0.740 (0.726 to 0.754) | 0.361 (0.350 to 0.373) | 1.7 (1.4 to 1.9) | +1.7 (+1.4 to +1.9) |
| The product's past return rate | 0.768 (0.758 to 0.778) | 0.719 (0.705 to 0.734) | 0.369 (0.357 to 0.382) | 0.2 (0.2 to 0.6) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.808 (0.795 to 0.820) | 0.317 (0.306 to 0.330) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.012 to -0.007) | -0.005 (-0.008 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.074 (+0.067 to +0.081) | +0.021 (+0.014 to +0.027) | -0.017 (-0.021 to -0.013) |
| Regression minus GBM + Google | -0.009 (-0.012 to -0.007) | -0.005 (-0.008 to -0.002) | +0.002 (+0.001 to +0.004) |
| GBM minus Google | +0.084 (+0.077 to +0.091) | +0.025 (+0.018 to +0.032) | -0.019 (-0.023 to -0.015) |
| GBM minus GBM + Google | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.001) | +0.000 (-0.000 to +0.000) |
| Google minus GBM + Google | -0.083 (-0.090 to -0.077) | -0.025 (-0.031 to -0.019) | +0.019 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.2% to 16.7%) | 28.4% (27.5% to 29.3%) | 46.9% (45.9% to 47.9%) |
| GBM | 16.6% (15.8% to 17.3%) | 29.0% (28.1% to 29.9%) | 47.9% (46.9% to 48.8%) |
| Google | 14.5% (13.7% to 15.2%) | 26.3% (25.3% to 27.3%) | 44.1% (43.0% to 45.2%) |
| GBM + Google | 16.7% (16.0% to 17.4%) | 29.0% (28.1% to 30.0%) | 47.9% (46.9% to 48.9%) |
| GBM, same formula without Google | 16.6% (15.8% to 17.3%) | 29.0% (28.1% to 29.9%) | 47.9% (46.9% to 48.8%) |
| GBM, tables only | 16.3% (15.6% to 17.0%) | 28.7% (27.8% to 29.6%) | 47.3% (46.4% to 48.4%) |
| GBM told the facts by hand | 16.8% (16.2% to 17.6%) | 29.2% (28.3% to 30.1%) | 48.1% (47.1% to 49.0%) |
| Google, tables only | 15.2% (14.5% to 15.8%) | 26.8% (25.8% to 27.7%) | 44.7% (43.7% to 45.8%) |
| Average of GBM and Google | 16.2% (15.4% to 16.8%) | 27.9% (27.0% to 28.8%) | 46.5% (45.5% to 47.6%) |
| The product's past return rate | 13.2% (12.5% to 13.9%) | 24.6% (23.7% to 25.5%) | 43.3% (42.2% to 44.3%) |
| True odds (the ceiling) | 25.2% (24.7% to 25.7%) | 39.4% (38.6% to 40.1%) | 56.9% (56.1% to 57.6%) |

## Twin orders: 1,750, of 1,750 customers

25.5% (23.7% to 27.4%) came back. Saying that of every order would give a log loss of 0.568 (0.548 to 0.588).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.544 (0.513 to 0.572) | 0.645 (0.617 to 0.672) | 0.574 (0.541 to 0.607) | 8.5 (8.0 to 9.1) | -8.5 (-9.0 to -8.0) |
| GBM | 0.677 (0.653 to 0.700) | 0.685 (0.656 to 0.711) | 0.542 (0.513 to 0.573) | 6.8 (6.3 to 7.3) | -6.8 (-7.3 to -6.3) |
| Google | 0.658 (0.633 to 0.681) | 0.666 (0.639 to 0.693) | 0.607 (0.582 to 0.634) | 8.6 (8.0 to 9.7) | +8.6 (+7.6 to +9.6) |
| GBM + Google | 0.714 (0.691 to 0.734) | 0.696 (0.668 to 0.721) | 0.533 (0.505 to 0.562) | 5.9 (5.3 to 6.4) | -5.9 (-6.4 to -5.3) |
| GBM, same formula without Google | 0.677 (0.653 to 0.700) | 0.685 (0.656 to 0.711) | 0.543 (0.514 to 0.574) | 6.9 (6.5 to 7.4) | -6.9 (-7.4 to -6.5) |
| GBM, tables only | 0.551 (0.521 to 0.579) | 0.642 (0.613 to 0.669) | 0.577 (0.544 to 0.611) | 8.8 (8.3 to 9.4) | -8.8 (-9.3 to -8.3) |
| GBM told the facts by hand | 0.800 (0.783 to 0.816) | 0.728 (0.700 to 0.753) | 0.505 (0.482 to 0.531) | 1.6 (1.2 to 2.1) | -1.6 (-2.1 to -1.1) |
| Google, tables only | 0.535 (0.502 to 0.564) | 0.637 (0.608 to 0.664) | 0.575 (0.542 to 0.609) | 7.2 (6.7 to 7.9) | -6.7 (-7.3 to -6.2) |
| Average of GBM and Google | 0.712 (0.689 to 0.732) | 0.687 (0.659 to 0.713) | 0.528 (0.504 to 0.552) | 2.7 (2.2 to 3.4) | +0.9 (+0.2 to +1.6) |
| The product's past return rate | 0.497 (0.466 to 0.525) | 0.627 (0.599 to 0.654) | 0.582 (0.549 to 0.616) | 8.9 (8.4 to 9.4) | -8.9 (-9.4 to -8.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.784 (0.758 to 0.807) | 0.466 (0.442 to 0.492) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.133 (-0.148 to -0.120) | -0.040 (-0.053 to -0.028) | +0.032 (+0.024 to +0.039) |
| Regression minus Google | -0.114 (-0.147 to -0.083) | -0.021 (-0.050 to +0.007) | -0.033 (-0.065 to -0.001) |
| Regression minus GBM + Google | -0.169 (-0.185 to -0.154) | -0.051 (-0.066 to -0.037) | +0.041 (+0.033 to +0.050) |
| GBM minus Google | +0.019 (-0.008 to +0.046) | +0.019 (-0.006 to +0.045) | -0.065 (-0.094 to -0.037) |
| GBM minus GBM + Google | -0.036 (-0.041 to -0.032) | -0.011 (-0.015 to -0.006) | +0.009 (+0.007 to +0.012) |
| Google minus GBM + Google | -0.055 (-0.079 to -0.031) | -0.030 (-0.052 to -0.007) | +0.074 (+0.048 to +0.101) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.7% (8.0% to 9.9%) | 17.6% (16.3% to 18.8%) | 31.5% (30.1% to 32.9%) |
| GBM | 10.1% (9.3% to 10.9%) | 19.8% (18.6% to 21.0%) | 36.4% (34.8% to 37.7%) |
| Google | 8.4% (7.6% to 9.1%) | 17.2% (16.2% to 18.3%) | 32.1% (30.7% to 33.5%) |
| GBM + Google | 10.4% (9.7% to 11.4%) | 20.2% (19.1% to 21.3%) | 37.0% (35.7% to 38.4%) |
| GBM, same formula without Google | 10.1% (9.3% to 10.9%) | 19.8% (18.6% to 21.0%) | 36.4% (34.8% to 37.7%) |
| GBM, tables only | 8.7% (7.9% to 9.6%) | 17.4% (16.1% to 18.6%) | 32.0% (30.5% to 33.5%) |
| GBM told the facts by hand | 11.8% (11.1% to 12.4%) | 22.8% (21.9% to 23.8%) | 40.1% (38.9% to 41.3%) |
| Google, tables only | 8.6% (7.7% to 9.6%) | 17.3% (16.0% to 18.5%) | 32.3% (30.8% to 33.7%) |
| Average of GBM and Google | 11.2% (10.5% to 12.0%) | 19.7% (18.7% to 21.0%) | 34.4% (33.1% to 35.8%) |
| The product's past return rate | 8.6% (8.1% to 9.2%) | 16.6% (15.8% to 17.5%) | 30.4% (29.2% to 31.5%) |
| True odds (the ceiling) | 14.7% (14.3% to 15.1%) | 26.7% (26.1% to 27.4%) | 46.4% (45.5% to 47.3%) |

## Twins: 875 pairs, 692 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 692 | All pairs, 875 | The other customer told something that is no problem with this product, 453 | The other customer told only of something that is over, and said so, 118 | The other customer told only of somebody else's problem, 121 | The other customer told nothing on the subject, 183 |
|---|---|---|---|---|---|---|
| Regression | 54.0% (50.1% to 58.1%) | 51.1% (47.8% to 54.4%) | 53.2% (48.3% to 57.8%) | 55.9% (45.8% to 65.2%) | 55.4% (46.5% to 64.5%) | 39.9% (32.8% to 47.1%) |
| GBM | 78.9% (75.7% to 82.1%) | 74.7% (71.8% to 77.6%) | 77.9% (73.9% to 81.5%) | 81.4% (73.4% to 88.1%) | 80.2% (72.2% to 86.8%) | 59.0% (51.8% to 66.1%) |
| Google | 85.5% (82.7% to 88.1%) | 85.3% (82.8% to 87.7%) | 83.7% (80.0% to 87.0%) | 90.7% (84.1% to 95.8%) | 87.6% (80.5% to 93.4%) | 84.2% (78.2% to 89.1%) |
| GBM + Google | 85.1% (82.3% to 87.9%) | 83.0% (80.3% to 85.4%) | 83.9% (80.2% to 87.2%) | 85.6% (78.1% to 91.5%) | 89.3% (82.5% to 95.0%) | 74.9% (68.1% to 80.9%) |
| GBM, same formula without Google | 78.9% (75.7% to 82.1%) | 74.7% (71.8% to 77.6%) | 77.9% (73.9% to 81.5%) | 81.4% (73.4% to 88.1%) | 80.2% (72.2% to 86.8%) | 59.0% (51.8% to 66.1%) |
| GBM, tables only | 54.0% (50.0% to 58.0%) | 50.4% (47.1% to 53.8%) | 51.7% (47.0% to 56.5%) | 60.2% (50.0% to 68.6%) | 57.0% (47.9% to 66.1%) | 36.6% (30.0% to 43.8%) |
| GBM told the facts by hand | 94.1% (92.1% to 96.0%) | 93.8% (92.0% to 95.4%) | 97.1% (95.2% to 98.5%) | 78.0% (69.5% to 84.8%) | 98.4% (94.2% to 100.0%) | 92.9% (88.2% to 96.2%) |
| Google, tables only | 55.1% (51.2% to 58.7%) | 52.2% (48.9% to 55.5%) | 52.3% (47.7% to 57.4%) | 63.6% (54.6% to 72.0%) | 57.0% (47.9% to 65.5%) | 41.5% (34.4% to 48.8%) |
| Average of GBM and Google | 87.6% (84.9% to 90.2%) | 86.6% (84.2% to 88.8%) | 85.9% (82.4% to 88.8%) | 91.5% (85.1% to 96.6%) | 90.1% (83.5% to 95.0%) | 83.1% (77.0% to 88.0%) |
| The product's past return rate | 50.0% (46.3% to 53.7%) | 50.0% (46.7% to 53.3%) | 50.0% (45.4% to 54.6%) | 50.0% (41.1% to 58.9%) | 50.0% (41.2% to 58.8%) | 50.0% (42.8% to 57.2%) |
| True odds (the ceiling) | 97.8% (96.5% to 98.8%) | 97.9% (96.8% to 98.9%) | 98.2% (96.5% to 99.3%) | 99.2% (95.4% to 100.0%) | 95.0% (89.6% to 98.4%) | 98.4% (95.3% to 100.0%) |
| Google, no photos | 82.4% (79.3% to 85.1%) | 81.5% (78.8% to 84.0%) | 80.1% (76.2% to 83.7%) | 89.0% (82.1% to 94.1%) | 84.3% (76.8% to 90.1%) | 78.1% (71.6% to 83.6%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.4% to 53.8%) | 50.1% (46.8% to 53.4%) |
| More returns refused | 49.9% (46.2% to 53.6%) | 50.0% (46.7% to 53.3%) |
| More text by the customer | 51.1% (47.4% to 54.9%) | 50.6% (47.3% to 53.9%) |
| More conversations | 49.8% (46.1% to 53.5%) | 49.6% (46.3% to 52.9%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 191 | 0.71 (0.61 to 0.79) | 0.73 (0.63 to 0.80) | 0.34 (0.19 to 0.47) | 0.73 (0.64 to 0.81) |
| Runs into something told in words only | 162 | 0.69 (0.56 to 0.79) | 0.70 (0.58 to 0.80) | 0.28 (0.12 to 0.44) | 0.71 (0.58 to 0.80) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 25 | 0.71 (0.40 to 0.88) | 0.76 (0.49 to 0.92) | 0.65 (0.34 to 0.82) | 0.80 (0.55 to 0.93) |
| Runs into something never told | 264 | 0.76 (0.70 to 0.82) | 0.77 (0.71 to 0.82) | 0.72 (0.65 to 0.78) | 0.77 (0.71 to 0.82) |
| Runs into nothing | 9,650 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 849 | 0.84 (0.82 to 0.87) | 0.85 (0.82 to 0.87) | 0.72 (0.68 to 0.76) | 0.84 (0.81 to 0.87) |
| Last contact by email | 3,596 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| Last contact by chat | 2,504 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.74 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by phone | 4,005 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,722 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.82) | 0.74 (0.72 to 0.77) | 0.80 (0.77 to 0.82) |
| 2 or 3 conversations | 2,727 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.85) |
| 4 to 7 conversations | 2,888 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,768 | 0.87 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 2,059 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.85 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 44 | 0.66 (0.43 to 0.82) | 0.74 (0.53 to 0.87) | 0.57 (0.33 to 0.76) | 0.73 (0.51 to 0.87) |
| Never denied a return | 8,046 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,083 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 16 | 0.56 (-0.01 to 0.88) | 0.71 (0.23 to 0.95) | 0.82 (0.51 to 0.98) | 0.73 (0.28 to 0.95) |
| No approved return left unsent | 8,022 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| Customer for less than a year | 1,282 | 0.76 (0.73 to 0.79) | 0.77 (0.74 to 0.80) | 0.71 (0.67 to 0.74) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 8,823 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.86) |
| On sale for less than 3 months | 609 | 0.70 (0.65 to 0.74) | 0.73 (0.69 to 0.77) | 0.61 (0.55 to 0.66) | 0.73 (0.69 to 0.77) |
| On sale for 3 months or more | 9,496 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| No photo in any conversation | 6,207 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 3,898 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 808 | 75.0% (71.8% to 77.9%) | 660 | 86.8% (84.0% to 89.4%) | 81.4% (78.2% to 84.2%) |
| told by photo only | 184 | 44.6% (37.5% to 51.8%) | 180 | 77.8% (71.2% to 83.9%) | 49.4% (42.2% to 56.7%) |
| told in words and by photo | 59 | 78.0% (65.9% to 88.3%) | 35 | 94.3% (81.4% to 100.0%) | 80.0% (64.1% to 91.4%) |
| never told | 257 | 1.9% (0.4% to 4.5%) | 0 | - | - |
| told less than 3 months ago | 73 | 68.5% (57.0% to 79.7%) | 39 | 94.9% (83.1% to 100.0%) | 79.5% (64.5% to 92.3%) |
| told 3 to 12 months ago | 238 | 72.3% (66.0% to 78.2%) | 197 | 88.8% (83.7% to 92.9%) | 71.6% (64.9% to 77.4%) |
| told 1 to 2 years ago | 233 | 70.0% (63.8% to 75.9%) | 198 | 84.9% (79.2% to 89.4%) | 80.8% (74.8% to 85.9%) |
| told more than 2 years ago | 507 | 68.8% (64.6% to 72.9%) | 441 | 83.0% (79.2% to 86.4%) | 73.0% (68.7% to 77.0%) |
| told by email | 410 | 67.3% (62.5% to 72.1%) | 354 | 84.2% (80.0% to 88.1%) | 70.6% (65.7% to 75.1%) |
| told by chat | 294 | 65.6% (60.0% to 71.1%) | 236 | 84.3% (79.1% to 88.6%) | 72.0% (66.0% to 77.5%) |
| told by phone | 347 | 76.4% (71.6% to 80.8%) | 285 | 87.4% (83.0% to 90.9%) | 82.1% (77.2% to 86.3%) |
| told no fact while being denied a return | 995 | 69.5% (66.6% to 72.4%) | 826 | 85.6% (83.0% to 88.0%) | 74.6% (71.5% to 77.8%) |
| told a fact while being denied a return | 56 | 75.0% (62.3% to 85.7%) | 49 | 79.6% (66.4% to 89.8%) | 77.5% (64.1% to 87.8%) |
| told no fact about a return approved but never sent | 1,034 | 70.0% (67.1% to 72.8%) | 862 | 85.7% (83.2% to 88.2%) | 74.6% (71.6% to 77.5%) |
| told a fact about a return approved but never sent (few) | 17 | 58.8% (35.2% to 83.3%) | 13 | 53.8% (23.1% to 76.9%) | 84.6% (57.8% to 100.0%) |
| 1 conversation | 171 | 74.3% (66.9% to 81.2%) | 152 | 87.5% (81.3% to 92.1%) | 79.6% (72.4% to 86.2%) |
| 2 or 3 conversations | 337 | 73.0% (68.0% to 77.7%) | 305 | 83.3% (78.7% to 87.2%) | 72.1% (66.8% to 77.0%) |
| 4 to 7 conversations | 328 | 68.0% (62.6% to 72.8%) | 271 | 86.4% (81.8% to 90.0%) | 78.6% (73.3% to 83.4%) |
| 8 or more conversations | 215 | 64.2% (57.0% to 71.2%) | 147 | 85.0% (78.4% to 90.5%) | 68.0% (60.1% to 75.5%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 82 | 8.5% (2.5% to 16.6%) | 46 | 67.4% (53.0% to 80.4%) | 87.0% (74.3% to 95.7%) | 174 | 1.1% (0.0% to 6.2%) |
| petite | 70 | 61.4% (49.5% to 73.0%) | 51 | 86.3% (74.3% to 94.1%) | 68.6% (55.0% to 80.4%) | 88 | 9.1% (3.4% to 17.0%) |
| tall | 68 | 63.2% (50.0% to 74.7%) | 44 | 79.5% (65.5% to 90.9%) | 75.0% (60.6% to 86.4%) | 57 | 1.8% (0.0% to 9.3%) |
| iphone_home | 56 | 78.6% (66.2% to 89.3%) | 50 | 86.0% (73.8% to 96.0%) | 96.0% (86.5% to 100.0%) | 88 | 1.1% (0.0% to 6.2%) |
| hates_assembly | 47 | 55.3% (40.4% to 68.6%) | 46 | 76.1% (62.1% to 87.0%) | 69.6% (55.2% to 82.6%) | 19 | 0.0% (0.0% to 16.8%) |
| hates_synthetics | 47 | 74.5% (60.4% to 85.4%) | 39 | 89.7% (76.4% to 97.4%) | 87.2% (73.3% to 97.4%) | 116 | 4.3% (0.9% to 9.7%) |
| android_home | 46 | 84.8% (71.8% to 95.7%) | 41 | 92.7% (80.6% to 100.0%) | 97.6% (87.4% to 100.0%) | 63 | 0.0% (0.0% to 6.0%) |
| wide_feet | 44 | 100.0% (91.6% to 100.0%) | 33 | 90.9% (76.4% to 100.0%) | 60.6% (43.7% to 75.8%) | 49 | 8.2% (0.0% to 19.3%) |
| wool_itch | 42 | 92.9% (81.0% to 100.0%) | 31 | 93.5% (79.3% to 100.0%) | 58.1% (40.8% to 77.4%) | 90 | 1.1% (0.0% to 6.0%) |
| no_apps | 37 | 94.6% (82.3% to 100.0%) | 37 | 100.0% (90.6% to 100.0%) | 97.3% (86.2% to 100.0%) | 26 | 3.9% (0.0% to 18.9%) |
| tiny_counter | 33 | 57.6% (40.8% to 75.8%) | 31 | 71.0% (53.4% to 87.1%) | 67.7% (50.1% to 83.9%) | 38 | 2.6% (0.0% to 13.5%) |
| partner_vetoes | 31 | 29.0% (14.7% to 46.8%) | 22 | 90.9% (72.2% to 100.0%) | 77.3% (56.6% to 95.5%) | 65 | 0.0% (0.0% to 6.4%) |
| between_sizes (few) | 29 | 62.1% (44.0% to 79.3%) | 25 | 76.0% (56.0% to 92.0%) | 72.0% (52.4% to 88.0%) | 89 | 11.2% (4.7% to 20.2%) |
| vegan (few) | 29 | 93.1% (78.0% to 100.0%) | 19 | 100.0% (83.2% to 100.0%) | 100.0% (83.2% to 100.0%) | 48 | 8.3% (2.1% to 19.6%) |
| sleeps_hot (few) | 26 | 96.2% (81.1% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 75.0% (54.2% to 91.7%) | 15 | 6.7% (0.0% to 29.8%) |
| small_hands (few) | 26 | 76.9% (58.0% to 92.3%) | 25 | 88.0% (70.0% to 100.0%) | 64.0% (44.5% to 84.0%) | 12 | 0.0% (0.0% to 24.2%) |
| helps_parent (few) | 25 | 12.0% (0.0% to 30.0%) | 23 | 56.5% (36.8% to 74.4%) | 56.5% (34.8% to 74.4%) | 51 | 2.0% (0.0% to 10.3%) |
| low_sugar (few) | 25 | 88.0% (70.0% to 100.0%) | 20 | 100.0% (83.9% to 100.0%) | 70.0% (48.1% to 90.0%) | 27 | 0.0% (0.0% to 13.8%) |
| no_drilling (few) | 25 | 100.0% (86.7% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 78.3% (58.1% to 95.7%) | 26 | 0.0% (0.0% to 12.9%) |
| induction_hob (few) | 24 | 100.0% (86.2% to 100.0%) | 23 | 100.0% (85.7% to 100.0%) | 60.9% (40.8% to 78.3%) | 32 | 0.0% (0.0% to 11.0%) |
| fragrance_sensitive (few) | 20 | 95.0% (76.4% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 62.5% (37.5% to 81.5%) | 23 | 0.0% (0.0% to 16.1%) |
| no_plastic_food (few) | 18 | 100.0% (82.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 88.2% (65.7% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| back_injury (few) | 17 | 88.2% (65.7% to 100.0%) | 16 | 81.2% (57.0% to 100.0%) | 56.2% (31.2% to 76.9%) | 22 | 9.1% (0.0% to 27.8%) |
| nickel_allergy (few) | 17 | 94.1% (73.0% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (30.1% to 80.0%) | 13 | 0.0% (0.0% to 22.8%) |
| no_outdoor_space (few) | 17 | 100.0% (81.6% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 84.6% (57.8% to 100.0%) | 20 | 0.0% (0.0% to 16.1%) |
| big_dog (few) | 15 | 86.7% (62.1% to 100.0%) | 14 | 71.4% (42.9% to 92.9%) | 64.3% (35.7% to 85.7%) | 18 | 0.0% (0.0% to 19.4%) |
| low_vision (few) | 15 | 73.3% (48.0% to 93.3%) | 14 | 78.6% (52.4% to 100.0%) | 57.1% (28.6% to 85.7%) | 20 | 0.0% (0.0% to 16.8%) |
| picky_cat (few) | 15 | 46.7% (20.0% to 73.3%) | 14 | 78.6% (52.4% to 100.0%) | 85.7% (60.1% to 100.0%) | 16 | 12.5% (0.0% to 37.0%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 20 | 0.0% (0.0% to 16.1%) |
| heavy_chewer (few) | 14 | 71.4% (42.9% to 92.9%) | 14 | 85.7% (60.1% to 100.0%) | 57.1% (28.6% to 85.7%) | 21 | 4.8% (0.0% to 22.7%) |
| old_wiring (few) | 13 | 38.5% (15.4% to 64.5%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 15 | 13.3% (0.0% to 37.9%) |
| small_apartment (few) | 13 | 76.9% (49.7% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 91.7% (64.6% to 100.0%) | 25 | 4.0% (0.0% to 19.5%) |
| one_event (few) | 12 | 16.7% (0.0% to 44.8%) | 12 | 75.0% (46.8% to 100.0%) | 41.7% (16.7% to 75.0%) | 26 | 0.0% (0.0% to 14.3%) |
| narrow_feet (few) | 11 | 72.7% (43.4% to 100.0%) | 11 | 81.8% (52.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 26 | 3.9% (0.0% to 18.9%) |
| noise_sensitive (few) | 9 | 77.8% | 8 | 87.5% | 62.5% | 17 | 0.0% (0.0% to 19.4%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 8 | 12.5% |
| mouthing_toddler (few) | 8 | 50.0% | 8 | 62.5% | 75.0% | 17 | 0.0% (0.0% to 21.5%) |
| big_head (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 4 | 0.0% |
| no_caffeine (few) | 6 | 83.3% | 5 | 60.0% | 80.0% | 7 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 8 | 37.5% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 11 | 0.0% (0.0% to 25.9%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 11 | 9.1% (0.0% to 37.7%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 8 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 9,587 | 176 | 0.941 (0.922 to 0.959) | 58.5% (50.6% to 66.7%) | 1.0% (0.8% to 1.3%) |
| twins | 1,750 | 875 | 0.930 (0.917 to 0.941) | 72.1% (69.0% to 75.0%) | 2.7% (1.7% to 4.0%) |

### What the photos add

Everyday orders with a photo in view, 3,898: ranking score 0.764 (0.747 to 0.780) with photos, 0.774 (0.758 to 0.789) without, difference -0.010 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 660 | 86.8% (84.0% to 89.4%) | 86.8% (84.0% to 89.4%) | +0.0 (-0.8 to +0.8) |
| told by photo only | 180 | 77.8% (71.2% to 83.9%) | 59.4% (52.1% to 66.3%) | +18.3 (+11.8 to +25.0) |
| told in words and by photo | 35 | 94.3% (81.4% to 100.0%) | 94.3% (81.4% to 100.0%) | +0.0 (-11.5 to +11.5) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 239 | 183 | -0.00 (-0.10 to +0.11) | -0.01 (-0.09 to +0.07) | -0.05 (-0.13 to +0.04) |
| twins, over or somebody else's, against all others | 239 | 636 | -0.08 (-0.16 to +0.00) | -0.07 (-0.14 to -0.01) | -0.11 (-0.17 to -0.04) |
| twins, over | 118 | 183 | -0.02 (-0.14 to +0.11) | +0.03 (-0.06 to +0.13) | -0.04 (-0.13 to +0.05) |
| twins, somebody else's | 121 | 183 | +0.01 (-0.11 to +0.13) | -0.05 (-0.15 to +0.06) | -0.06 (-0.16 to +0.05) |
| twins, no problem with this product | 453 | 183 | +0.10 (+0.01 to +0.20) | +0.09 (-0.00 to +0.17) | +0.08 (-0.01 to +0.16) |
| everyday, any | 786 | 8368 | +0.08 (+0.03 to +0.14) | +0.03 (-0.01 to +0.08) | +0.04 (-0.01 to +0.08) |
| everyday, over | 31 | 8368 | +0.17 (-0.06 to +0.39) | +0.24 (+0.09 to +0.41) | +0.19 (+0.06 to +0.33) |
| everyday, no problem with this product | 759 | 8368 | +0.08 (+0.02 to +0.13) | +0.03 (-0.02 to +0.07) | +0.03 (-0.01 to +0.08) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 11,857 | 0 | 0 | 82,729,214 | 5,313 | 41,510 | 0.63 |
| test | tables | 11,856 | 0 | 0 | 49,525,053 | 3,310 | 25,240 | 0.48 |
| test | no_photos | 4,600 | 0 | 0 | 42,061,983 | 7,866 | 39,870 | 0.58 |
| past | messy | 6,075 | 0 | 0 | 25,877,810 | 3,226 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K92XX2DGYRB | Petite Wrap Dress, 3/4 Sleeve | 38% | 45% | 45% | 44% | 39% | yes |
| Twins: told by photo only | K8NY24PBFSC | Solid Maple Kitchen Island | 18% | 20% | 31% | 20% | 75% | yes |
| Twins: told something that is no problem with this product | KQQ6RAM4P59 | Petite Knit Pajama Set | 21% | 22% | 20% | 21% | 13% | no |
| Twins: told only old news or somebody else's problem | KTV9VXQK3B3 | Electric Standing Desk, 55 x 28 in | 13% | 12% | 15% | 12% | 4% | no |
| Twins: told nothing on the subject | K3HGKNNVYK6 | Wireless All-in-One Inkjet Printer | 10% | 9% | 15% | 9% | 6% | no |
| Everyday: runs into something told in words | K93GKA725SR | Women's Cotton Leggings, 2-Pack | 43% | 47% | 42% | 45% | 71% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 26% | 31% | yes |
| Everyday: runs into something never told | K6B87P5HHHX | Women's Pleated Midi Skirt, Elastic Waist | 23% | 25% | 26% | 24% | 61% | no |
| Everyday: a false lead | KZQMV6XTAYY | Women's Half-Zip Fleece Pullover | 24% | 19% | 13% | 18% | 24% | no |
| Everyday: runs into nothing and came back | KHB4AC9W7WC | USB-C Hub, 7-in-1 | 16% | 18% | 20% | 18% | 16% | yes |
| Everyday: runs into nothing and was kept | K48HWNAS54N | Telescopic Fishing Rod Kit | 9% | 8% | 11% | 8% | 5% | no |
| All test orders: the customer told a fact while being denied a return | KBW3CM79J4V | World Spice Collection, 20 Jars | 5% | 3% | 26% | 4% | 2% | no |
