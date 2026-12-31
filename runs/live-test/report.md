# Report: live-test

> **PROVISIONAL: 11,152 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 5,720 of 9,410 past orders.**

Made 2026-12-31 23:09 UTC from 11,152 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.084 (-0.091 to -0.076), n = 9,516 of 3,759 customers<br>What M1 can show is limited: 181 of these orders (1.9% (1.6% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.084 (-0.092 to -0.076), n = 9,516 of 3,759 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 9,516 of 3,759 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.005 to +0.004). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.029 to -0.019), n = 9,516 of 3,759 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.5% (83.7% to 89.0%), n = 645<br>Google minus GBM, hard twins: right twins +7.3 (+3.7 to +10.8) points, n = 645<br>Hard pairs whose other customer told of something harmless here, 422: Google 84.6% (80.8% to 87.9%), GBM 78.4% (74.3% to 82.2%).<br>Hard pairs whose other customer told of something over, and said so, 114: Google 90.3% (83.5% to 95.6%), GBM 80.7% (72.5% to 87.7%).<br>Of these, an agent answered that it does not stand in the way, 60: Google 88.3% (77.8% to 95.0%), GBM 73.3% (61.0% to 85.0%).<br>Of these, an agent did not answer that it does not stand in the way, 54: Google 92.6% (82.5% to 98.2%), GBM 88.9% (77.8% to 96.3%).<br>Hard pairs whose other customer told of somebody else's problem, 109: Google 89.9% (82.8% to 95.4%), GBM 80.7% (72.3% to 88.1%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.2 (2.9 to 3.5) points, n = 9,516 of 3,759 customers<br>Google, everyday: too high (+) or too low (-) by +3.2 (+2.9 to +3.5) points, n = 9,516 of 3,759 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.4% (69.8% to 85.6%), n = 111<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 62.2% (52.9% to 70.6%), n = 111<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +16.2 (+8.9 to +23.5) points, n = 111<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 111 pairs: 78.4% (69.8% to 85.6%) with photos, 62.2% (52.9% to 70.6%) without. The photos move Google from the wrong customer to the right one in 19 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 75 pairs remain without the 36 in which a customer's words describe another view than the picture: 76.0% (65.2% to 85.3%) with photos, 58.7% (46.7% to 69.3%) without. The photos move Google from the wrong customer to the right one in 14 pairs and from the right one to the wrong one in 1.<br>All 121 hard pairs told by photo only: 79.3% (71.3% to 86.0%) with photos, 63.6% (54.5% to 71.9%) without. The photos move Google from the wrong customer to the right one in 20 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.1% (45.3% to 62.7%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.011 (-0.113 to 0.094), n = 173 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.001 (-0.002 to +0.001), n = 9,516 of 3,759 customers<br>The gain is too small to matter. |

## Everyday orders: 9,516, of 3,759 customers

Orders of one customer are alike, so they tell as much as 5,746 independent orders would about the true odds, and as 8,434 about what came back.

14.0% (13.3% to 14.8%) came back. Saying that of every order would give a log loss of 0.405 (0.393 to 0.419).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.821 to 0.838) | 0.744 (0.730 to 0.758) | 0.357 (0.345 to 0.370) | 0.3 (0.2 to 0.6) | +0.3 (-0.0 to +0.5) |
| GBM | 0.840 (0.832 to 0.848) | 0.748 (0.735 to 0.762) | 0.355 (0.343 to 0.368) | 0.5 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google | 0.756 (0.745 to 0.767) | 0.724 (0.709 to 0.738) | 0.375 (0.363 to 0.387) | 3.2 (2.9 to 3.5) | +3.2 (+2.9 to +3.5) |
| GBM + Google | 0.839 (0.831 to 0.847) | 0.748 (0.734 to 0.761) | 0.355 (0.343 to 0.368) | 0.5 (0.4 to 0.8) | -0.0 (-0.3 to +0.2) |
| GBM, same formula without Google | 0.840 (0.832 to 0.848) | 0.748 (0.735 to 0.762) | 0.355 (0.343 to 0.368) | 0.5 (0.3 to 0.7) | -0.0 (-0.3 to +0.2) |
| GBM, tables only | 0.840 (0.832 to 0.848) | 0.747 (0.733 to 0.760) | 0.356 (0.344 to 0.368) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| GBM told the facts by hand | 0.841 (0.833 to 0.849) | 0.751 (0.737 to 0.765) | 0.353 (0.341 to 0.366) | 0.4 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google, tables only | 0.780 (0.771 to 0.790) | 0.727 (0.713 to 0.740) | 0.366 (0.354 to 0.379) | 1.1 (0.9 to 1.4) | +1.0 (+0.7 to +1.3) |
| Average of GBM and Google | 0.814 (0.804 to 0.823) | 0.740 (0.726 to 0.754) | 0.360 (0.348 to 0.372) | 1.7 (1.4 to 2.0) | +1.7 (+1.4 to +2.0) |
| The product's past return rate | 0.768 (0.757 to 0.778) | 0.719 (0.705 to 0.733) | 0.368 (0.355 to 0.381) | 0.2 (0.2 to 0.6) | +0.1 (-0.3 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.806 (0.793 to 0.819) | 0.317 (0.305 to 0.330) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.013 to -0.007) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.074 (+0.066 to +0.081) | +0.020 (+0.013 to +0.027) | -0.018 (-0.021 to -0.013) |
| Regression minus GBM + Google | -0.009 (-0.012 to -0.007) | -0.004 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.084 (+0.076 to +0.091) | +0.025 (+0.018 to +0.032) | -0.019 (-0.023 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.083 (-0.089 to -0.076) | -0.025 (-0.030 to -0.018) | +0.019 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 16.0% (15.2% to 16.7%) | 28.4% (27.5% to 29.3%) | 46.8% (45.8% to 47.8%) |
| GBM | 16.6% (15.8% to 17.3%) | 29.0% (28.0% to 29.9%) | 47.8% (46.8% to 48.7%) |
| Google | 14.5% (13.7% to 15.2%) | 26.3% (25.4% to 27.3%) | 44.1% (43.0% to 45.1%) |
| GBM + Google | 16.8% (16.0% to 17.5%) | 29.0% (28.0% to 29.9%) | 47.7% (46.7% to 48.7%) |
| GBM, same formula without Google | 16.6% (15.8% to 17.3%) | 29.0% (28.0% to 29.9%) | 47.8% (46.8% to 48.7%) |
| GBM, tables only | 16.3% (15.5% to 17.0%) | 28.6% (27.8% to 29.6%) | 47.3% (46.3% to 48.3%) |
| GBM told the facts by hand | 16.9% (16.3% to 17.7%) | 29.1% (28.2% to 30.0%) | 48.0% (47.0% to 48.9%) |
| Google, tables only | 15.1% (14.4% to 15.8%) | 26.8% (25.8% to 27.7%) | 44.7% (43.7% to 45.8%) |
| Average of GBM and Google | 16.1% (15.4% to 16.9%) | 27.9% (27.0% to 28.9%) | 46.5% (45.5% to 47.5%) |
| The product's past return rate | 13.1% (12.3% to 13.8%) | 24.5% (23.6% to 25.4%) | 43.3% (42.2% to 44.3%) |
| True odds (the ceiling) | 25.2% (24.7% to 25.7%) | 39.3% (38.6% to 40.0%) | 56.9% (56.2% to 57.6%) |

## Twin orders: 1,636, of 1,636 customers

25.9% (23.9% to 27.9%) came back. Saying that of every order would give a log loss of 0.572 (0.551 to 0.593).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.542 (0.512 to 0.571) | 0.643 (0.614 to 0.672) | 0.580 (0.546 to 0.616) | 8.5 (8.0 to 9.1) | -8.5 (-9.0 to -7.9) |
| GBM | 0.673 (0.648 to 0.696) | 0.684 (0.656 to 0.711) | 0.548 (0.517 to 0.581) | 6.8 (6.3 to 7.3) | -6.8 (-7.3 to -6.3) |
| Google | 0.662 (0.638 to 0.686) | 0.672 (0.644 to 0.700) | 0.602 (0.574 to 0.629) | 8.5 (7.8 to 9.6) | +8.5 (+7.5 to +9.5) |
| GBM + Google | 0.713 (0.691 to 0.735) | 0.696 (0.668 to 0.722) | 0.537 (0.508 to 0.569) | 5.9 (5.4 to 6.5) | -5.9 (-6.5 to -5.4) |
| GBM, same formula without Google | 0.673 (0.648 to 0.696) | 0.684 (0.656 to 0.711) | 0.549 (0.518 to 0.583) | 7.1 (6.6 to 7.6) | -7.1 (-7.6 to -6.6) |
| GBM, tables only | 0.548 (0.519 to 0.577) | 0.639 (0.611 to 0.668) | 0.584 (0.549 to 0.620) | 8.8 (8.4 to 9.4) | -8.8 (-9.3 to -8.3) |
| GBM told the facts by hand | 0.796 (0.777 to 0.812) | 0.728 (0.701 to 0.755) | 0.509 (0.483 to 0.535) | 1.6 (1.1 to 2.2) | -1.6 (-2.1 to -1.0) |
| Google, tables only | 0.536 (0.503 to 0.567) | 0.637 (0.608 to 0.665) | 0.581 (0.547 to 0.617) | 7.2 (6.7 to 7.9) | -6.7 (-7.3 to -6.2) |
| Average of GBM and Google | 0.711 (0.690 to 0.733) | 0.691 (0.664 to 0.718) | 0.529 (0.504 to 0.554) | 2.7 (2.2 to 3.4) | +0.9 (+0.2 to +1.5) |
| The product's past return rate | 0.494 (0.462 to 0.523) | 0.622 (0.594 to 0.649) | 0.590 (0.555 to 0.626) | 8.9 (8.4 to 9.4) | -8.9 (-9.4 to -8.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.786 (0.763 to 0.811) | 0.467 (0.441 to 0.493) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.131 (-0.146 to -0.117) | -0.040 (-0.053 to -0.027) | +0.032 (+0.025 to +0.040) |
| Regression minus Google | -0.120 (-0.153 to -0.088) | -0.029 (-0.058 to +0.002) | -0.021 (-0.055 to +0.013) |
| Regression minus GBM + Google | -0.171 (-0.188 to -0.155) | -0.052 (-0.067 to -0.037) | +0.043 (+0.034 to +0.052) |
| GBM minus Google | +0.011 (-0.018 to +0.039) | +0.012 (-0.014 to +0.037) | -0.053 (-0.082 to -0.023) |
| GBM minus GBM + Google | -0.040 (-0.046 to -0.035) | -0.012 (-0.018 to -0.006) | +0.011 (+0.007 to +0.014) |
| Google minus GBM + Google | -0.051 (-0.075 to -0.027) | -0.024 (-0.045 to -0.003) | +0.064 (+0.036 to +0.090) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.9% (8.0% to 9.9%) | 17.5% (16.4% to 18.8%) | 31.3% (29.9% to 32.9%) |
| GBM | 10.2% (9.3% to 11.1%) | 19.9% (18.7% to 21.1%) | 36.1% (34.6% to 37.5%) |
| Google | 8.4% (7.6% to 9.2%) | 17.3% (16.2% to 18.4%) | 31.9% (30.6% to 33.4%) |
| GBM + Google | 10.9% (10.1% to 11.8%) | 20.3% (19.2% to 21.5%) | 36.8% (35.4% to 38.2%) |
| GBM, same formula without Google | 10.2% (9.3% to 11.1%) | 19.9% (18.7% to 21.1%) | 36.1% (34.6% to 37.5%) |
| GBM, tables only | 8.7% (7.9% to 9.7%) | 17.4% (16.2% to 18.7%) | 31.9% (30.5% to 33.5%) |
| GBM told the facts by hand | 11.7% (11.0% to 12.4%) | 22.9% (21.9% to 23.9%) | 39.8% (38.6% to 41.1%) |
| Google, tables only | 8.5% (7.6% to 9.6%) | 17.3% (16.0% to 18.5%) | 32.5% (30.8% to 33.9%) |
| Average of GBM and Google | 11.2% (10.5% to 12.1%) | 19.6% (18.6% to 20.9%) | 34.4% (33.1% to 35.8%) |
| The product's past return rate | 8.6% (8.1% to 9.2%) | 16.6% (15.7% to 17.4%) | 30.3% (29.1% to 31.5%) |
| True odds (the ceiling) | 14.6% (14.2% to 15.1%) | 26.7% (25.9% to 27.4%) | 46.3% (45.4% to 47.2%) |

## Twins: 818 pairs, 645 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 645 | All pairs, 818 | The other customer told something that is no problem with this product, 422 | The other customer told only of something that is over, and said so, 114 | The other customer told only of somebody else's problem, 109 | The other customer told nothing on the subject, 173 |
|---|---|---|---|---|---|---|
| Regression | 54.1% (50.1% to 57.9%) | 50.9% (47.4% to 54.3%) | 53.3% (48.5% to 58.1%) | 56.1% (46.5% to 64.9%) | 55.0% (45.0% to 64.0%) | 38.7% (31.8% to 46.2%) |
| GBM | 79.2% (75.9% to 82.2%) | 74.7% (71.6% to 77.6%) | 78.4% (74.2% to 82.2%) | 80.7% (72.5% to 87.7%) | 80.7% (72.3% to 88.1%) | 57.8% (50.3% to 65.3%) |
| Google | 86.5% (83.7% to 89.0%) | 85.8% (83.3% to 88.1%) | 84.6% (80.8% to 87.9%) | 90.3% (83.5% to 95.6%) | 89.9% (82.8% to 95.4%) | 83.2% (76.9% to 88.4%) |
| GBM + Google | 85.9% (83.0% to 88.4%) | 83.1% (80.4% to 85.6%) | 84.8% (81.1% to 87.9%) | 86.0% (78.4% to 92.1%) | 89.9% (82.8% to 95.4%) | 72.8% (65.8% to 79.2%) |
| GBM, same formula without Google | 79.2% (75.9% to 82.2%) | 74.7% (71.6% to 77.6%) | 78.4% (74.2% to 82.2%) | 80.7% (72.5% to 87.7%) | 80.7% (72.3% to 88.1%) | 57.8% (50.3% to 65.3%) |
| GBM, tables only | 54.3% (50.4% to 58.1%) | 50.2% (46.8% to 53.8%) | 51.7% (46.7% to 56.4%) | 60.5% (51.3% to 69.3%) | 57.8% (47.7% to 67.0%) | 35.3% (28.3% to 42.8%) |
| GBM told the facts by hand | 94.1% (92.0% to 95.8%) | 93.8% (91.9% to 95.3%) | 97.4% (95.4% to 98.8%) | 77.2% (68.7% to 84.2%) | 99.1% (95.0% to 100.0%) | 92.5% (87.6% to 96.0%) |
| Google, tables only | 55.2% (51.3% to 59.0%) | 52.0% (48.4% to 55.4%) | 51.9% (47.1% to 56.6%) | 63.2% (54.0% to 71.5%) | 59.6% (49.5% to 68.8%) | 39.9% (32.4% to 47.3%) |
| Average of GBM and Google | 88.2% (85.5% to 90.7%) | 86.9% (84.4% to 89.1%) | 86.5% (82.9% to 89.6%) | 91.2% (84.6% to 95.6%) | 91.7% (85.0% to 96.3%) | 82.1% (75.7% to 87.9%) |
| The product's past return rate | 50.0% (46.2% to 53.8%) | 50.0% (46.6% to 53.4%) | 50.0% (45.2% to 54.8%) | 50.0% (41.0% to 59.0%) | 50.0% (40.8% to 59.2%) | 50.0% (42.6% to 57.4%) |
| True odds (the ceiling) | 97.7% (96.2% to 98.8%) | 97.8% (96.5% to 98.8%) | 98.1% (96.3% to 99.3%) | 99.1% (95.2% to 100.0%) | 94.5% (88.5% to 98.2%) | 98.3% (95.0% to 100.0%) |
| Google, no photos | 83.4% (80.3% to 86.2%) | 82.0% (79.2% to 84.5%) | 80.8% (76.8% to 84.4%) | 88.6% (81.5% to 93.9%) | 88.1% (80.7% to 93.6%) | 76.9% (69.9% to 82.7%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.0% (46.2% to 53.8%) | 50.1% (46.6% to 53.5%) |
| More returns refused | 49.9% (46.1% to 53.8%) | 50.0% (46.6% to 53.4%) |
| More text by the customer | 51.4% (47.5% to 55.2%) | 50.7% (47.2% to 54.1%) |
| More conversations | 49.9% (46.1% to 53.8%) | 49.6% (46.2% to 53.0%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 181 | 0.71 (0.60 to 0.80) | 0.73 (0.63 to 0.81) | 0.35 (0.19 to 0.50) | 0.74 (0.64 to 0.82) |
| Runs into something told in words only | 152 | 0.70 (0.57 to 0.80) | 0.71 (0.59 to 0.81) | 0.29 (0.12 to 0.44) | 0.71 (0.59 to 0.81) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 25 | 0.71 (0.40 to 0.88) | 0.76 (0.49 to 0.92) | 0.65 (0.34 to 0.82) | 0.81 (0.58 to 0.94) |
| Runs into something never told | 251 | 0.75 (0.68 to 0.81) | 0.75 (0.69 to 0.81) | 0.71 (0.63 to 0.78) | 0.76 (0.69 to 0.81) |
| Runs into nothing | 9,084 | 0.83 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 798 | 0.85 (0.81 to 0.87) | 0.85 (0.82 to 0.87) | 0.73 (0.68 to 0.77) | 0.84 (0.81 to 0.87) |
| Last contact by email | 3,379 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 2,355 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by phone | 3,782 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,598 | 0.78 (0.76 to 0.80) | 0.80 (0.77 to 0.82) | 0.74 (0.72 to 0.77) | 0.80 (0.77 to 0.82) |
| 2 or 3 conversations | 2,566 | 0.82 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 2,729 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 2,623 | 0.87 (0.85 to 0.88) | 0.88 (0.86 to 0.89) | 0.78 (0.76 to 0.79) | 0.88 (0.86 to 0.89) |
| Was denied a return before | 1,939 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.85 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 43 | 0.66 (0.39 to 0.81) | 0.74 (0.49 to 0.86) | 0.59 (0.32 to 0.76) | 0.73 (0.49 to 0.86) |
| Never denied a return | 7,577 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 1,978 | 0.84 (0.82 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 15 | 0.65 (0.13 to 0.93) | 0.74 (0.29 to 0.96) | 0.82 (0.51 to 0.99) | 0.76 (0.37 to 0.97) |
| No approved return left unsent | 7,538 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.77) | 0.83 (0.83 to 0.84) |
| Customer for less than a year | 1,193 | 0.76 (0.73 to 0.79) | 0.77 (0.74 to 0.80) | 0.71 (0.67 to 0.74) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 8,323 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.86) |
| On sale for less than 3 months | 572 | 0.70 (0.65 to 0.74) | 0.73 (0.68 to 0.77) | 0.61 (0.55 to 0.66) | 0.73 (0.68 to 0.77) |
| On sale for 3 months or more | 8,944 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 5,831 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 3,685 | 0.85 (0.83 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 753 | 75.7% (72.4% to 78.9%) | 615 | 87.6% (84.8% to 90.1%) | 81.8% (78.5% to 84.6%) |
| told by photo only | 173 | 42.8% (35.3% to 50.3%) | 169 | 77.5% (70.7% to 83.4%) | 47.9% (39.6% to 55.6%) |
| told in words and by photo | 58 | 77.6% (65.3% to 87.9%) | 34 | 94.1% (80.9% to 100.0%) | 79.4% (63.2% to 91.2%) |
| never told | 245 | 2.0% (0.4% to 4.7%) | 0 | - | - |
| told less than 3 months ago | 68 | 70.6% (58.7% to 80.3%) | 35 | 97.1% (85.5% to 100.0%) | 82.9% (67.3% to 94.3%) |
| told 3 to 12 months ago | 226 | 72.1% (65.7% to 77.8%) | 188 | 89.4% (84.1% to 93.6%) | 72.9% (66.1% to 79.3%) |
| told 1 to 2 years ago | 218 | 70.6% (64.3% to 77.0%) | 186 | 85.5% (79.7% to 90.3%) | 80.7% (74.4% to 86.6%) |
| told more than 2 years ago | 472 | 68.6% (64.3% to 72.7%) | 409 | 83.4% (79.5% to 86.8%) | 72.1% (67.6% to 76.5%) |
| told by email | 386 | 67.4% (62.4% to 72.2%) | 332 | 84.3% (80.0% to 87.9%) | 70.8% (65.7% to 75.4%) |
| told by chat | 274 | 65.0% (58.8% to 70.5%) | 219 | 84.9% (79.6% to 89.5%) | 71.2% (64.9% to 77.2%) |
| told by phone | 324 | 77.5% (72.5% to 82.0%) | 267 | 88.4% (84.0% to 92.1%) | 82.4% (77.4% to 86.9%) |
| told no fact while being denied a return | 931 | 69.8% (66.7% to 73.0%) | 772 | 86.1% (83.5% to 88.6%) | 74.5% (71.2% to 77.4%) |
| told a fact while being denied a return | 53 | 73.6% (60.4% to 84.9%) | 46 | 80.4% (66.8% to 91.3%) | 78.3% (64.4% to 89.1%) |
| told no fact about a return approved but never sent | 969 | 70.1% (67.1% to 72.9%) | 807 | 86.1% (83.6% to 88.5%) | 74.5% (71.4% to 77.5%) |
| told a fact about a return approved but never sent (few) | 15 | 66.7% (41.0% to 87.5%) | 11 | 63.6% (35.4% to 90.9%) | 90.9% (62.3% to 100.0%) |
| 1 conversation | 162 | 72.8% (65.4% to 79.5%) | 143 | 86.7% (80.2% to 91.6%) | 79.7% (72.4% to 86.0%) |
| 2 or 3 conversations | 311 | 74.6% (69.1% to 79.2%) | 284 | 84.9% (80.2% to 89.1%) | 71.8% (66.3% to 77.1%) |
| 4 to 7 conversations | 304 | 68.1% (62.6% to 73.4%) | 250 | 87.2% (82.5% to 90.8%) | 79.2% (73.8% to 84.4%) |
| 8 or more conversations | 207 | 63.8% (56.6% to 70.5%) | 141 | 84.4% (77.5% to 90.1%) | 67.4% (59.3% to 74.6%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 76 | 9.2% (2.7% to 17.9%) | 43 | 69.8% (54.9% to 81.4%) | 88.4% (75.5% to 97.7%) | 166 | 1.2% (0.0% to 6.5%) |
| petite | 69 | 60.9% (48.5% to 72.1%) | 50 | 88.0% (76.2% to 96.0%) | 68.0% (54.0% to 80.0%) | 84 | 9.5% (3.6% to 17.8%) |
| tall | 64 | 62.5% (49.9% to 74.2%) | 41 | 80.5% (66.0% to 92.7%) | 75.6% (60.7% to 87.8%) | 53 | 1.9% (0.0% to 10.0%) |
| iphone_home | 54 | 77.8% (65.1% to 87.0%) | 49 | 85.7% (73.3% to 95.9%) | 95.9% (86.3% to 100.0%) | 79 | 1.3% (0.0% to 6.8%) |
| hates_assembly | 46 | 54.4% (39.1% to 69.6%) | 45 | 75.6% (61.3% to 86.7%) | 68.9% (54.3% to 82.2%) | 18 | 0.0% (0.0% to 17.6%) |
| hates_synthetics | 42 | 71.4% (56.3% to 85.4%) | 35 | 91.4% (77.6% to 100.0%) | 85.7% (70.6% to 97.1%) | 108 | 4.6% (1.0% to 10.4%) |
| android_home | 41 | 87.8% (74.5% to 97.6%) | 37 | 91.9% (78.7% to 100.0%) | 97.3% (86.2% to 100.0%) | 61 | 0.0% (0.0% to 6.2%) |
| wide_feet | 39 | 100.0% (90.6% to 100.0%) | 28 | 92.9% (77.3% to 100.0%) | 64.3% (45.8% to 82.1%) | 47 | 8.5% (2.0% to 20.1%) |
| wool_itch | 39 | 92.3% (79.7% to 100.0%) | 28 | 96.4% (82.3% to 100.0%) | 57.1% (35.7% to 75.0%) | 84 | 1.2% (0.0% to 6.5%) |
| no_apps | 35 | 94.3% (81.4% to 100.0%) | 35 | 100.0% (90.1% to 100.0%) | 97.1% (85.5% to 100.0%) | 23 | 4.3% (0.0% to 21.0%) |
| tiny_counter | 30 | 63.3% (45.5% to 80.0%) | 28 | 78.6% (60.5% to 92.9%) | 71.4% (52.9% to 89.3%) | 34 | 2.9% (0.0% to 14.9%) |
| vegan (few) | 29 | 93.1% (78.0% to 100.0%) | 19 | 100.0% (83.2% to 100.0%) | 100.0% (83.2% to 100.0%) | 46 | 8.7% (2.1% to 20.3%) |
| partner_vetoes (few) | 27 | 29.6% (13.7% to 48.8%) | 19 | 89.5% (68.6% to 100.0%) | 73.7% (51.2% to 89.5%) | 62 | 0.0% (0.0% to 6.6%) |
| between_sizes (few) | 26 | 65.4% (46.2% to 80.8%) | 23 | 73.9% (53.5% to 91.3%) | 69.6% (47.8% to 87.0%) | 81 | 12.3% (5.1% to 22.0%) |
| sleeps_hot (few) | 26 | 96.2% (81.1% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 75.0% (54.2% to 91.7%) | 15 | 6.7% (0.0% to 29.8%) |
| helps_parent (few) | 24 | 8.3% (0.0% to 25.9%) | 22 | 54.5% (31.8% to 77.3%) | 54.5% (31.8% to 73.1%) | 47 | 2.1% (0.0% to 11.1%) |
| no_drilling (few) | 24 | 100.0% (86.2% to 100.0%) | 22 | 95.5% (78.2% to 100.0%) | 77.3% (56.6% to 91.0%) | 25 | 0.0% (0.0% to 13.3%) |
| small_hands (few) | 24 | 75.0% (55.1% to 91.7%) | 23 | 87.0% (67.9% to 100.0%) | 65.2% (44.9% to 82.6%) | 12 | 0.0% (0.0% to 24.2%) |
| low_sugar (few) | 23 | 87.0% (67.9% to 100.0%) | 18 | 100.0% (82.4% to 100.0%) | 66.7% (43.8% to 88.9%) | 26 | 0.0% (0.0% to 14.3%) |
| induction_hob (few) | 22 | 100.0% (85.1% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 57.1% (36.5% to 76.2%) | 29 | 0.0% (0.0% to 12.1%) |
| fragrance_sensitive (few) | 20 | 95.0% (76.4% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 62.5% (37.5% to 81.5%) | 22 | 0.0% (0.0% to 16.1%) |
| no_outdoor_space (few) | 17 | 100.0% (81.6% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 84.6% (57.8% to 100.0%) | 20 | 0.0% (0.0% to 16.1%) |
| no_plastic_food (few) | 17 | 100.0% (81.6% to 100.0%) | 16 | 93.8% (71.7% to 100.0%) | 87.5% (64.0% to 100.0%) | 13 | 0.0% (0.0% to 22.8%) |
| back_injury (few) | 16 | 87.5% (64.0% to 100.0%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 22 | 9.1% (0.0% to 27.8%) |
| big_dog (few) | 15 | 86.7% (62.1% to 100.0%) | 14 | 71.4% (42.9% to 92.9%) | 64.3% (35.7% to 85.7%) | 17 | 0.0% (0.0% to 20.4%) |
| nickel_allergy (few) | 15 | 93.3% (70.2% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 46.2% (23.1% to 70.9%) | 12 | 0.0% (0.0% to 24.2%) |
| gluten_free (few) | 13 | 100.0% (77.2% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 83.3% (55.2% to 100.0%) | 19 | 0.0% (0.0% to 16.8%) |
| heavy_chewer (few) | 13 | 76.9% (49.7% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 53.8% (29.1% to 77.1%) | 20 | 5.0% (0.0% to 23.6%) |
| picky_cat (few) | 13 | 53.8% (29.1% to 84.6%) | 12 | 75.0% (46.8% to 100.0%) | 83.3% (55.2% to 100.0%) | 16 | 12.5% (0.0% to 37.0%) |
| small_apartment (few) | 13 | 76.9% (49.7% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 91.7% (64.6% to 100.0%) | 24 | 4.2% (0.0% to 20.2%) |
| low_vision (few) | 12 | 75.0% (46.8% to 100.0%) | 11 | 81.8% (52.3% to 100.0%) | 54.5% (27.3% to 81.8%) | 18 | 0.0% (0.0% to 18.4%) |
| old_wiring (few) | 12 | 41.7% (16.7% to 68.0%) | 12 | 83.3% (55.2% to 100.0%) | 66.7% (39.1% to 91.7%) | 14 | 7.1% (0.0% to 31.5%) |
| one_event (few) | 12 | 16.7% (0.0% to 44.8%) | 12 | 75.0% (46.8% to 100.0%) | 41.7% (16.7% to 75.0%) | 24 | 0.0% (0.0% to 15.5%) |
| narrow_feet (few) | 10 | 70.0% (39.7% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 50.0% (20.0% to 80.0%) | 23 | 0.0% (0.0% to 14.9%) |
| noise_sensitive (few) | 9 | 77.8% | 8 | 87.5% | 62.5% | 14 | 0.0% (0.0% to 21.5%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 6 | 0.0% |
| mouthing_toddler (few) | 8 | 50.0% | 8 | 62.5% | 75.0% | 17 | 0.0% (0.0% to 21.5%) |
| big_head (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 8 | 37.5% |
| no_caffeine (few) | 4 | 75.0% | 4 | 50.0% | 75.0% | 6 | 0.0% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 11 | 0.0% (0.0% to 25.9%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 11 | 9.1% (0.0% to 37.7%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 7 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 9,032 | 166 | 0.948 (0.931 to 0.964) | 59.0% (50.8% to 66.9%) | 1.0% (0.8% to 1.2%) |
| twins | 1,636 | 818 | 0.930 (0.918 to 0.942) | 72.2% (69.1% to 75.2%) | 2.8% (1.7% to 4.2%) |

### What the photos add

Everyday orders with a photo in view, 3,685: ranking score 0.763 (0.746 to 0.779) with photos, 0.773 (0.756 to 0.788) without, difference -0.010 (-0.015 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 615 | 87.6% (84.8% to 90.4%) | 87.6% (84.8% to 90.2%) | +0.0 (-0.9 to +0.9) |
| told by photo only | 169 | 77.5% (70.7% to 83.4%) | 59.2% (51.5% to 66.3%) | +18.3 (+11.8 to +24.9) |
| told in words and by photo | 34 | 94.1% (80.9% to 100.0%) | 94.1% (80.9% to 100.0%) | +0.0 (-11.8 to +11.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 223 | 173 | -0.01 (-0.12 to +0.10) | -0.01 (-0.10 to +0.07) | -0.05 (-0.14 to +0.03) |
| twins, over or somebody else's, against all others | 223 | 595 | -0.08 (-0.17 to +0.00) | -0.07 (-0.14 to -0.00) | -0.11 (-0.17 to -0.04) |
| twins, over | 114 | 173 | -0.02 (-0.14 to +0.12) | +0.03 (-0.06 to +0.13) | -0.05 (-0.14 to +0.04) |
| twins, somebody else's | 109 | 173 | -0.01 (-0.13 to +0.13) | -0.05 (-0.16 to +0.06) | -0.06 (-0.17 to +0.05) |
| twins, no problem with this product | 422 | 173 | +0.10 (-0.00 to +0.19) | +0.08 (-0.01 to +0.16) | +0.07 (-0.02 to +0.16) |
| everyday, any | 738 | 7883 | +0.08 (+0.03 to +0.14) | +0.03 (-0.01 to +0.08) | +0.04 (-0.01 to +0.08) |
| everyday, over | 29 | 7883 | +0.16 (-0.06 to +0.40) | +0.24 (+0.07 to +0.41) | +0.19 (+0.04 to +0.33) |
| everyday, no problem with this product | 713 | 7883 | +0.08 (+0.03 to +0.14) | +0.03 (-0.02 to +0.07) | +0.03 (-0.01 to +0.08) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 11,152 | 0 | 0 | 78,102,774 | 5,330 | 41,510 | 0.63 |
| test | tables | 11,153 | 0 | 0 | 46,754,835 | 3,316 | 25,240 | 0.48 |
| test | no_photos | 4,334 | 0 | 0 | 39,759,544 | 7,892 | 39,870 | 0.58 |
| past | messy | 5,720 | 0 | 0 | 24,216,867 | 3,198 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KQ8AB7443BE | Indoor Herb Garden Kit with Grow Light | 24% | 21% | 46% | 23% | 46% | yes |
| Twins: told by photo only | KHVEFHVE8H8 | Women's Faux Leather Biker Jacket | 22% | 19% | 31% | 20% | 54% | no |
| Twins: told something that is no problem with this product | KZSVMXHC2FM | Fair Isle Alpaca Sweater | 12% | 12% | 19% | 13% | 20% | no |
| Twins: told only old news or somebody else's problem | KTV9VXQK3B3 | Electric Standing Desk, 55 x 28 in | 13% | 12% | 15% | 12% | 4% | no |
| Twins: told nothing on the subject | KSGHKRY7AMZ | Ergonomic Mesh Office Chair with Headrest | 13% | 12% | 15% | 12% | 9% | no |
| Everyday: runs into something told in words | K4M6RG9JAT5 | Men's Shawl Collar Tuxedo Jacket | 44% | 42% | 42% | 41% | 82% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 25% | 31% | yes |
| Everyday: runs into something never told | K9QRFSH2DDE | Women's Snap-Front House Dress | 29% | 23% | 27% | 23% | 47% | yes |
| Everyday: a false lead | KZQMV6XTAYY | Women's Half-Zip Fleece Pullover | 24% | 19% | 13% | 17% | 24% | no |
| Everyday: runs into nothing and came back | KP9668N9H6A | Over-Ear Noise Cancelling Headphones, Series 2 | 14% | 15% | 20% | 15% | 17% | yes |
| Everyday: runs into nothing and was kept | KSKVR7T4GTZ | 14K Gold Pendant Necklace, 18 in Chain | 10% | 9% | 11% | 9% | 6% | no |
| All test orders: the customer told a fact while being denied a return | K2DC4HMRVAP | Women's Lightweight Puffer Vest | 16% | 24% | 26% | 24% | 30% | no |
