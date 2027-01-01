# Report: live-test

> **PROVISIONAL: 11,496 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 5,893 of 9,410 past orders.**

Made 2027-01-01 01:16 UTC from 11,496 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.083 (-0.090 to -0.076), n = 9,800 of 3,802 customers<br>What M1 can show is limited: 185 of these orders (1.9% (1.6% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.015) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.084 (-0.091 to -0.076), n = 9,800 of 3,802 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.001 to +0.001), n = 9,800 of 3,802 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.005 to +0.004). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.030 to -0.020), n = 9,800 of 3,802 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.1% (83.3% to 88.7%), n = 671<br>Google minus GBM, hard twins: right twins +7.3 (+3.9 to +10.7) points, n = 671<br>Hard pairs whose other customer told of something harmless here, 438: Google 84.2% (80.5% to 87.7%), GBM 77.8% (73.7% to 81.7%).<br>Hard pairs whose other customer told of something over, and said so, 117: Google 90.6% (84.0% to 95.7%), GBM 81.2% (73.2% to 87.2%).<br>Of these, an agent answered that it does not stand in the way, 61: Google 88.5% (78.2% to 95.1%), GBM 73.8% (61.6% to 83.6%).<br>Of these, an agent did not answer that it does not stand in the way, 56: Google 92.9% (83.0% to 98.2%), GBM 89.3% (78.5% to 96.4%).<br>Hard pairs whose other customer told of somebody else's problem, 116: Google 88.8% (81.8% to 94.0%), GBM 80.2% (72.0% to 87.1%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (3.0 to 3.6) points, n = 9,800 of 3,802 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+3.0 to +3.6) points, n = 9,800 of 3,802 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 79.1% (70.8% to 86.1%), n = 115<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.7% (52.6% to 70.1%), n = 115<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.4 (+10.0 to +25.2) points, n = 115<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 115 pairs: 79.1% (70.8% to 86.1%) with photos, 61.7% (52.6% to 70.1%) without. The photos move Google from the wrong customer to the right one in 21 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 78 pairs remain without the 37 in which a customer's words describe another view than the picture: 76.9% (66.4% to 85.9%) with photos, 59.0% (47.4% to 69.2%) without. The photos move Google from the wrong customer to the right one in 15 pairs and from the right one to the wrong one in 1.<br>All 125 hard pairs told by photo only: 80.0% (72.1% to 86.4%) with photos, 63.2% (54.5% to 71.2%) without. The photos move Google from the wrong customer to the right one in 22 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.0% (45.3% to 62.5%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.003 (-0.102 to 0.104), n = 177 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.001 (-0.002 to +0.001), n = 9,800 of 3,802 customers<br>The gain is too small to matter. |

## Everyday orders: 9,800, of 3,802 customers

Orders of one customer are alike, so they tell as much as 5,915 independent orders would about the true odds, and as 8,651 about what came back.

14.1% (13.4% to 14.8%) came back. Saying that of every order would give a log loss of 0.407 (0.394 to 0.420).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.822 to 0.838) | 0.743 (0.729 to 0.757) | 0.359 (0.347 to 0.371) | 0.3 (0.2 to 0.6) | +0.3 (-0.0 to +0.5) |
| GBM | 0.839 (0.831 to 0.847) | 0.748 (0.735 to 0.762) | 0.357 (0.344 to 0.369) | 0.4 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google | 0.756 (0.745 to 0.767) | 0.723 (0.709 to 0.737) | 0.376 (0.364 to 0.388) | 3.3 (3.0 to 3.6) | +3.3 (+3.0 to +3.6) |
| GBM + Google | 0.839 (0.831 to 0.847) | 0.748 (0.735 to 0.762) | 0.357 (0.345 to 0.369) | 0.5 (0.4 to 0.8) | +0.0 (-0.2 to +0.3) |
| GBM, same formula without Google | 0.839 (0.831 to 0.847) | 0.748 (0.735 to 0.762) | 0.357 (0.344 to 0.369) | 0.5 (0.3 to 0.8) | +0.0 (-0.3 to +0.2) |
| GBM, tables only | 0.840 (0.832 to 0.847) | 0.746 (0.733 to 0.760) | 0.358 (0.345 to 0.370) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| GBM told the facts by hand | 0.841 (0.833 to 0.848) | 0.751 (0.737 to 0.764) | 0.355 (0.343 to 0.367) | 0.4 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google, tables only | 0.781 (0.771 to 0.790) | 0.727 (0.712 to 0.740) | 0.368 (0.355 to 0.380) | 1.1 (0.9 to 1.4) | +1.0 (+0.7 to +1.3) |
| Average of GBM and Google | 0.814 (0.805 to 0.822) | 0.740 (0.726 to 0.754) | 0.361 (0.350 to 0.373) | 1.7 (1.4 to 2.0) | +1.7 (+1.4 to +2.0) |
| The product's past return rate | 0.768 (0.757 to 0.779) | 0.718 (0.704 to 0.733) | 0.370 (0.357 to 0.382) | 0.2 (0.2 to 0.6) | +0.1 (-0.3 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.808 (0.794 to 0.821) | 0.318 (0.305 to 0.331) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.012 to -0.007) | -0.005 (-0.008 to -0.002) | +0.002 (+0.001 to +0.004) |
| Regression minus Google | +0.074 (+0.066 to +0.081) | +0.020 (+0.013 to +0.026) | -0.017 (-0.021 to -0.013) |
| Regression minus GBM + Google | -0.009 (-0.012 to -0.006) | -0.005 (-0.008 to -0.002) | +0.002 (+0.001 to +0.004) |
| GBM minus Google | +0.083 (+0.076 to +0.090) | +0.025 (+0.018 to +0.032) | -0.019 (-0.023 to -0.015) |
| GBM minus GBM + Google | +0.001 (-0.001 to +0.001) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.083 (-0.089 to -0.076) | -0.025 (-0.031 to -0.019) | +0.019 (+0.015 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 16.0% (15.2% to 16.7%) | 28.3% (27.4% to 29.3%) | 46.8% (45.8% to 47.8%) |
| GBM | 16.6% (15.8% to 17.3%) | 28.9% (28.0% to 29.9%) | 47.8% (46.8% to 48.8%) |
| Google | 14.5% (13.8% to 15.3%) | 26.4% (25.4% to 27.4%) | 44.1% (43.1% to 45.2%) |
| GBM + Google | 16.8% (16.0% to 17.5%) | 28.9% (28.0% to 29.9%) | 47.8% (46.8% to 48.8%) |
| GBM, same formula without Google | 16.6% (15.8% to 17.3%) | 28.9% (28.0% to 29.9%) | 47.8% (46.8% to 48.8%) |
| GBM, tables only | 16.3% (15.5% to 17.1%) | 28.6% (27.8% to 29.6%) | 47.3% (46.4% to 48.4%) |
| GBM told the facts by hand | 16.9% (16.2% to 17.7%) | 29.1% (28.2% to 30.1%) | 48.0% (47.0% to 49.0%) |
| Google, tables only | 15.2% (14.5% to 15.9%) | 26.9% (25.9% to 27.7%) | 44.8% (43.8% to 45.8%) |
| Average of GBM and Google | 16.2% (15.4% to 16.9%) | 28.0% (27.0% to 28.9%) | 46.5% (45.5% to 47.6%) |
| The product's past return rate | 13.1% (12.3% to 13.9%) | 24.6% (23.7% to 25.6%) | 43.3% (42.3% to 44.4%) |
| True odds (the ceiling) | 25.2% (24.7% to 25.7%) | 39.4% (38.7% to 40.1%) | 56.9% (56.2% to 57.6%) |

## Twin orders: 1,696, of 1,696 customers

25.7% (23.8% to 27.6%) came back. Saying that of every order would give a log loss of 0.569 (0.549 to 0.590).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.542 (0.511 to 0.571) | 0.644 (0.615 to 0.672) | 0.576 (0.542 to 0.610) | 8.5 (8.0 to 9.1) | -8.5 (-9.0 to -7.9) |
| GBM | 0.674 (0.650 to 0.697) | 0.684 (0.655 to 0.712) | 0.544 (0.514 to 0.576) | 6.8 (6.3 to 7.3) | -6.8 (-7.3 to -6.3) |
| Google | 0.663 (0.637 to 0.687) | 0.671 (0.644 to 0.698) | 0.603 (0.575 to 0.630) | 8.6 (7.9 to 9.8) | +8.6 (+7.6 to +9.7) |
| GBM + Google | 0.716 (0.693 to 0.737) | 0.697 (0.667 to 0.724) | 0.533 (0.505 to 0.563) | 5.8 (5.3 to 6.3) | -5.8 (-6.3 to -5.3) |
| GBM, same formula without Google | 0.674 (0.650 to 0.697) | 0.684 (0.655 to 0.712) | 0.545 (0.515 to 0.577) | 7.0 (6.5 to 7.5) | -7.0 (-7.5 to -6.5) |
| GBM, tables only | 0.548 (0.517 to 0.577) | 0.641 (0.611 to 0.669) | 0.579 (0.545 to 0.615) | 8.8 (8.4 to 9.4) | -8.8 (-9.3 to -8.3) |
| GBM told the facts by hand | 0.798 (0.780 to 0.814) | 0.727 (0.699 to 0.754) | 0.507 (0.481 to 0.533) | 1.6 (1.1 to 2.1) | -1.6 (-2.1 to -1.1) |
| Google, tables only | 0.534 (0.502 to 0.565) | 0.638 (0.608 to 0.666) | 0.576 (0.544 to 0.610) | 7.3 (6.7 to 7.9) | -6.7 (-7.3 to -6.1) |
| Average of GBM and Google | 0.713 (0.690 to 0.734) | 0.690 (0.663 to 0.717) | 0.527 (0.504 to 0.552) | 2.7 (2.1 to 3.4) | +0.9 (+0.2 to +1.6) |
| The product's past return rate | 0.496 (0.463 to 0.525) | 0.626 (0.598 to 0.654) | 0.584 (0.550 to 0.619) | 8.9 (8.4 to 9.4) | -8.9 (-9.4 to -8.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.783 (0.758 to 0.807) | 0.469 (0.442 to 0.496) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.132 (-0.147 to -0.118) | -0.040 (-0.052 to -0.027) | +0.032 (+0.024 to +0.038) |
| Regression minus Google | -0.120 (-0.153 to -0.089) | -0.027 (-0.055 to +0.003) | -0.027 (-0.059 to +0.004) |
| Regression minus GBM + Google | -0.174 (-0.191 to -0.158) | -0.052 (-0.066 to -0.037) | +0.043 (+0.034 to +0.051) |
| GBM minus Google | +0.012 (-0.017 to +0.039) | +0.013 (-0.013 to +0.038) | -0.059 (-0.087 to -0.030) |
| GBM minus GBM + Google | -0.042 (-0.047 to -0.036) | -0.012 (-0.017 to -0.007) | +0.011 (+0.008 to +0.014) |
| Google minus GBM + Google | -0.053 (-0.078 to -0.029) | -0.026 (-0.046 to -0.005) | +0.070 (+0.044 to +0.096) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.9% (8.0% to 9.8%) | 17.4% (16.1% to 18.6%) | 31.1% (29.8% to 32.8%) |
| GBM | 10.1% (9.3% to 11.0%) | 19.7% (18.5% to 20.8%) | 36.0% (34.5% to 37.4%) |
| Google | 8.5% (7.7% to 9.2%) | 17.5% (16.4% to 18.4%) | 32.4% (30.9% to 33.6%) |
| GBM + Google | 10.8% (10.1% to 11.7%) | 20.2% (19.2% to 21.3%) | 36.9% (35.6% to 38.2%) |
| GBM, same formula without Google | 10.1% (9.3% to 11.0%) | 19.7% (18.5% to 20.8%) | 36.0% (34.5% to 37.4%) |
| GBM, tables only | 8.6% (7.9% to 9.6%) | 17.3% (16.0% to 18.4%) | 31.8% (30.4% to 33.3%) |
| GBM told the facts by hand | 11.7% (11.0% to 12.4%) | 22.7% (21.8% to 23.7%) | 39.9% (38.5% to 41.0%) |
| Google, tables only | 8.5% (7.7% to 9.5%) | 17.3% (16.0% to 18.4%) | 32.3% (30.8% to 33.8%) |
| Average of GBM and Google | 11.3% (10.6% to 12.1%) | 19.8% (18.8% to 21.0%) | 34.7% (33.2% to 35.9%) |
| The product's past return rate | 8.6% (8.0% to 9.2%) | 16.6% (15.8% to 17.5%) | 30.4% (29.2% to 31.6%) |
| True odds (the ceiling) | 14.6% (14.2% to 15.1%) | 26.6% (25.9% to 27.3%) | 46.3% (45.3% to 47.1%) |

## Twins: 848 pairs, 671 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 671 | All pairs, 848 | The other customer told something that is no problem with this product, 438 | The other customer told only of something that is over, and said so, 117 | The other customer told only of somebody else's problem, 116 | The other customer told nothing on the subject, 177 |
|---|---|---|---|---|---|---|
| Regression | 53.8% (49.9% to 57.5%) | 50.8% (47.4% to 54.2%) | 53.0% (48.3% to 57.6%) | 55.6% (46.5% to 64.2%) | 55.2% (45.7% to 63.9%) | 39.6% (32.2% to 46.9%) |
| GBM | 78.8% (75.6% to 81.8%) | 74.7% (71.6% to 77.6%) | 77.8% (73.7% to 81.7%) | 81.2% (73.2% to 87.2%) | 80.2% (72.0% to 87.9%) | 58.8% (51.4% to 65.8%) |
| Google | 86.1% (83.3% to 88.7%) | 85.6% (83.1% to 88.0%) | 84.2% (80.5% to 87.4%) | 90.6% (84.0% to 95.7%) | 88.8% (81.8% to 94.0%) | 83.6% (77.5% to 89.3%) |
| GBM + Google | 85.7% (82.8% to 88.2%) | 83.2% (80.6% to 85.7%) | 84.5% (80.8% to 87.7%) | 86.3% (78.9% to 92.3%) | 89.7% (82.8% to 94.8%) | 74.0% (67.1% to 80.2%) |
| GBM, same formula without Google | 78.8% (75.6% to 81.8%) | 74.7% (71.6% to 77.6%) | 77.8% (73.7% to 81.7%) | 81.2% (73.2% to 87.2%) | 80.2% (72.0% to 87.9%) | 58.8% (51.4% to 65.8%) |
| GBM, tables only | 53.9% (50.2% to 57.7%) | 50.2% (46.9% to 53.7%) | 51.4% (46.7% to 56.2%) | 59.8% (50.8% to 69.2%) | 57.8% (48.3% to 66.4%) | 36.2% (29.4% to 43.5%) |
| GBM told the facts by hand | 93.9% (91.8% to 95.7%) | 93.6% (91.8% to 95.2%) | 97.0% (95.0% to 98.4%) | 77.8% (69.4% to 84.6%) | 98.3% (93.9% to 100.0%) | 92.7% (87.8% to 96.0%) |
| Google, tables only | 55.3% (51.5% to 59.0%) | 52.2% (48.9% to 55.8%) | 52.0% (47.4% to 57.3%) | 63.2% (54.2% to 71.8%) | 59.5% (50.4% to 68.1%) | 40.7% (33.3% to 48.6%) |
| Average of GBM and Google | 87.8% (85.1% to 90.2%) | 86.7% (84.2% to 88.9%) | 86.1% (82.5% to 89.0%) | 91.5% (85.0% to 96.6%) | 90.5% (83.8% to 95.7%) | 82.5% (76.2% to 88.1%) |
| The product's past return rate | 50.0% (46.2% to 53.8%) | 50.0% (46.6% to 53.4%) | 50.0% (45.3% to 54.7%) | 50.0% (41.1% to 58.9%) | 50.0% (41.0% to 59.0%) | 50.0% (42.7% to 57.3%) |
| True odds (the ceiling) | 97.8% (96.3% to 98.8%) | 97.9% (96.7% to 98.7%) | 98.2% (96.4% to 99.3%) | 99.2% (95.3% to 100.0%) | 94.8% (89.2% to 98.3%) | 98.3% (95.1% to 100.0%) |
| Google, no photos | 82.9% (79.8% to 85.5%) | 81.7% (78.9% to 84.3%) | 80.4% (76.4% to 84.0%) | 88.9% (81.9% to 94.9%) | 86.2% (78.8% to 92.2%) | 77.4% (70.7% to 83.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.0% (46.2% to 53.8%) | 50.1% (46.7% to 53.4%) |
| More returns refused | 49.9% (46.2% to 53.7%) | 50.0% (46.6% to 53.4%) |
| More text by the customer | 51.3% (47.5% to 55.1%) | 50.6% (47.3% to 54.0%) |
| More conversations | 49.7% (45.9% to 53.5%) | 49.5% (46.1% to 52.8%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 185 | 0.70 (0.58 to 0.78) | 0.72 (0.60 to 0.80) | 0.33 (0.18 to 0.46) | 0.73 (0.61 to 0.81) |
| Runs into something told in words only | 156 | 0.68 (0.55 to 0.78) | 0.69 (0.58 to 0.79) | 0.27 (0.10 to 0.43) | 0.70 (0.58 to 0.79) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 25 | 0.71 (0.40 to 0.88) | 0.76 (0.49 to 0.92) | 0.65 (0.34 to 0.82) | 0.80 (0.57 to 0.93) |
| Runs into something never told | 258 | 0.76 (0.68 to 0.81) | 0.76 (0.69 to 0.82) | 0.72 (0.65 to 0.78) | 0.77 (0.69 to 0.82) |
| Runs into nothing | 9,357 | 0.83 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 826 | 0.84 (0.82 to 0.87) | 0.84 (0.82 to 0.87) | 0.73 (0.69 to 0.76) | 0.84 (0.81 to 0.87) |
| Last contact by email | 3,481 | 0.82 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 2,432 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.84) | 0.75 (0.72 to 0.77) | 0.83 (0.81 to 0.84) |
| Last contact by phone | 3,887 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,656 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.77) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 2,644 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 2,805 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.73 to 0.77) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,695 | 0.87 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.76 to 0.79) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,997 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.84 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 44 | 0.66 (0.43 to 0.82) | 0.74 (0.53 to 0.87) | 0.57 (0.33 to 0.76) | 0.74 (0.51 to 0.87) |
| Never denied a return | 7,803 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,035 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 15 | 0.65 (0.13 to 0.93) | 0.74 (0.29 to 0.96) | 0.82 (0.51 to 0.99) | 0.76 (0.37 to 0.97) |
| No approved return left unsent | 7,765 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.83 to 0.84) |
| Customer for less than a year | 1,235 | 0.76 (0.73 to 0.79) | 0.77 (0.74 to 0.80) | 0.71 (0.68 to 0.74) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 8,565 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 584 | 0.70 (0.65 to 0.74) | 0.73 (0.69 to 0.77) | 0.61 (0.55 to 0.65) | 0.73 (0.69 to 0.77) |
| On sale for 3 months or more | 9,216 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 6,009 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 3,791 | 0.85 (0.83 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 782 | 75.7% (72.5% to 78.6%) | 640 | 87.2% (84.4% to 89.8%) | 81.6% (78.4% to 84.4%) |
| told by photo only | 178 | 43.8% (36.5% to 51.2%) | 174 | 78.2% (71.5% to 83.9%) | 48.3% (41.0% to 55.8%) |
| told in words and by photo | 58 | 77.6% (65.3% to 87.9%) | 34 | 94.1% (80.9% to 100.0%) | 79.4% (63.2% to 91.2%) |
| never told | 252 | 2.0% (0.4% to 4.6%) | 0 | - | - |
| told less than 3 months ago | 69 | 71.0% (59.3% to 81.4%) | 36 | 97.2% (85.8% to 100.0%) | 80.6% (65.0% to 91.7%) |
| told 3 to 12 months ago | 232 | 72.4% (66.1% to 78.6%) | 193 | 88.6% (83.3% to 92.8%) | 72.0% (65.3% to 78.8%) |
| told 1 to 2 years ago | 225 | 70.7% (64.4% to 76.3%) | 191 | 85.3% (79.6% to 90.0%) | 80.1% (73.9% to 85.3%) |
| told more than 2 years ago | 492 | 68.9% (64.6% to 73.1%) | 428 | 83.4% (79.6% to 86.9%) | 72.9% (68.5% to 77.1%) |
| told by email | 398 | 67.3% (62.5% to 71.8%) | 342 | 84.2% (80.0% to 88.0%) | 70.5% (65.4% to 75.4%) |
| told by chat | 284 | 65.8% (59.9% to 71.6%) | 228 | 84.7% (79.4% to 89.0%) | 71.5% (65.3% to 77.2%) |
| told by phone | 336 | 77.4% (72.5% to 81.9%) | 278 | 88.1% (83.8% to 92.1%) | 82.4% (77.5% to 87.1%) |
| told no fact while being denied a return | 964 | 70.0% (67.0% to 73.0%) | 801 | 86.0% (83.4% to 88.3%) | 74.5% (71.4% to 77.4%) |
| told a fact while being denied a return | 54 | 74.1% (61.1% to 85.2%) | 47 | 78.7% (65.1% to 89.4%) | 76.6% (62.8% to 87.2%) |
| told no fact about a return approved but never sent | 1,003 | 70.3% (67.3% to 73.1%) | 837 | 85.9% (83.4% to 88.1%) | 74.4% (71.3% to 77.4%) |
| told a fact about a return approved but never sent (few) | 15 | 66.7% (41.0% to 87.5%) | 11 | 63.6% (35.4% to 90.9%) | 90.9% (62.3% to 100.0%) |
| 1 conversation | 168 | 73.8% (66.6% to 80.4%) | 149 | 87.2% (80.9% to 92.6%) | 79.9% (72.7% to 86.6%) |
| 2 or 3 conversations | 324 | 74.1% (69.0% to 78.8%) | 294 | 84.4% (79.8% to 88.4%) | 72.1% (66.7% to 77.9%) |
| 4 to 7 conversations | 317 | 68.5% (63.1% to 73.4%) | 262 | 86.6% (82.0% to 90.5%) | 78.2% (72.9% to 83.2%) |
| 8 or more conversations | 209 | 64.1% (57.0% to 70.7%) | 143 | 84.6% (77.8% to 90.2%) | 67.8% (59.4% to 74.9%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 79 | 8.9% (2.6% to 17.2%) | 45 | 68.9% (54.3% to 82.2%) | 86.7% (73.8% to 95.6%) | 170 | 1.2% (0.0% to 6.4%) |
| petite | 69 | 60.9% (48.5% to 72.1%) | 50 | 88.0% (76.2% to 96.0%) | 68.0% (54.0% to 80.0%) | 87 | 9.2% (3.5% to 17.2%) |
| tall | 64 | 62.5% (49.9% to 74.2%) | 41 | 80.5% (66.0% to 92.7%) | 75.6% (60.7% to 87.8%) | 53 | 1.9% (0.0% to 10.0%) |
| iphone_home | 54 | 77.8% (65.1% to 87.0%) | 49 | 85.7% (73.3% to 95.9%) | 95.9% (86.3% to 100.0%) | 84 | 1.2% (0.0% to 6.4%) |
| hates_assembly | 47 | 55.3% (40.4% to 68.6%) | 46 | 76.1% (62.1% to 87.0%) | 69.6% (55.2% to 82.6%) | 19 | 0.0% (0.0% to 16.8%) |
| hates_synthetics | 45 | 73.3% (58.8% to 85.4%) | 37 | 91.9% (78.7% to 100.0%) | 86.5% (72.0% to 97.3%) | 113 | 4.4% (0.9% to 9.9%) |
| android_home | 42 | 88.1% (75.0% to 97.6%) | 37 | 91.9% (78.7% to 100.0%) | 97.3% (86.2% to 100.0%) | 61 | 0.0% (0.0% to 6.2%) |
| wide_feet | 42 | 100.0% (91.2% to 100.0%) | 31 | 90.3% (75.1% to 100.0%) | 61.3% (41.9% to 77.4%) | 49 | 8.2% (0.0% to 19.3%) |
| wool_itch | 42 | 92.9% (81.0% to 100.0%) | 31 | 93.5% (79.3% to 100.0%) | 58.1% (40.8% to 77.4%) | 89 | 1.1% (0.0% to 6.1%) |
| no_apps | 37 | 94.6% (82.3% to 100.0%) | 37 | 100.0% (90.6% to 100.0%) | 97.3% (86.2% to 100.0%) | 25 | 4.0% (0.0% to 19.5%) |
| tiny_counter | 31 | 61.3% (43.8% to 77.4%) | 29 | 75.9% (57.9% to 89.7%) | 69.0% (50.8% to 86.2%) | 35 | 2.9% (0.0% to 14.5%) |
| partner_vetoes (few) | 29 | 31.0% (14.3% to 49.5%) | 21 | 90.5% (71.1% to 100.0%) | 76.2% (54.9% to 95.2%) | 63 | 0.0% (0.0% to 6.5%) |
| vegan (few) | 29 | 93.1% (78.0% to 100.0%) | 19 | 100.0% (83.2% to 100.0%) | 100.0% (83.2% to 100.0%) | 48 | 8.3% (2.1% to 19.6%) |
| between_sizes (few) | 28 | 64.3% (45.8% to 82.1%) | 24 | 75.0% (55.1% to 91.7%) | 70.8% (50.8% to 87.5%) | 85 | 11.8% (4.8% to 21.0%) |
| sleeps_hot (few) | 26 | 96.2% (81.1% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 75.0% (54.2% to 91.7%) | 15 | 6.7% (0.0% to 29.8%) |
| low_sugar (few) | 25 | 88.0% (70.0% to 100.0%) | 20 | 100.0% (83.9% to 100.0%) | 70.0% (48.1% to 90.0%) | 27 | 0.0% (0.0% to 13.8%) |
| no_drilling (few) | 25 | 100.0% (86.7% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 78.3% (58.1% to 95.7%) | 26 | 0.0% (0.0% to 12.9%) |
| small_hands (few) | 25 | 76.0% (56.0% to 92.0%) | 24 | 87.5% (69.0% to 100.0%) | 66.7% (45.8% to 83.3%) | 12 | 0.0% (0.0% to 24.2%) |
| helps_parent (few) | 24 | 8.3% (0.0% to 25.9%) | 22 | 54.5% (31.8% to 77.3%) | 54.5% (31.8% to 73.1%) | 48 | 2.1% (0.0% to 10.9%) |
| induction_hob (few) | 22 | 100.0% (85.1% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 57.1% (36.5% to 76.2%) | 29 | 0.0% (0.0% to 12.1%) |
| fragrance_sensitive (few) | 20 | 95.0% (76.4% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 62.5% (37.5% to 81.5%) | 23 | 0.0% (0.0% to 16.1%) |
| no_plastic_food (few) | 18 | 100.0% (82.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 88.2% (65.7% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| back_injury (few) | 17 | 88.2% (65.7% to 100.0%) | 16 | 81.2% (57.0% to 100.0%) | 56.2% (31.2% to 76.9%) | 22 | 9.1% (0.0% to 27.8%) |
| nickel_allergy (few) | 17 | 94.1% (73.0% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (30.1% to 80.0%) | 12 | 0.0% (0.0% to 24.2%) |
| no_outdoor_space (few) | 17 | 100.0% (81.6% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 84.6% (57.8% to 100.0%) | 20 | 0.0% (0.0% to 16.1%) |
| big_dog (few) | 15 | 86.7% (62.1% to 100.0%) | 14 | 71.4% (42.9% to 92.9%) | 64.3% (35.7% to 85.7%) | 18 | 0.0% (0.0% to 19.4%) |
| heavy_chewer (few) | 14 | 71.4% (42.9% to 92.9%) | 14 | 85.7% (60.1% to 100.0%) | 57.1% (28.6% to 85.7%) | 21 | 4.8% (0.0% to 22.7%) |
| low_vision (few) | 14 | 78.6% (52.4% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 61.5% (35.5% to 84.6%) | 19 | 0.0% (0.0% to 17.6%) |
| gluten_free (few) | 13 | 100.0% (77.2% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 83.3% (55.2% to 100.0%) | 20 | 0.0% (0.0% to 16.1%) |
| old_wiring (few) | 13 | 38.5% (15.4% to 64.5%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 15 | 13.3% (0.0% to 37.9%) |
| picky_cat (few) | 13 | 53.8% (29.1% to 84.6%) | 12 | 75.0% (46.8% to 100.0%) | 83.3% (55.2% to 100.0%) | 16 | 12.5% (0.0% to 37.0%) |
| small_apartment (few) | 13 | 76.9% (49.7% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 91.7% (64.6% to 100.0%) | 25 | 4.0% (0.0% to 19.5%) |
| one_event (few) | 12 | 16.7% (0.0% to 44.8%) | 12 | 75.0% (46.8% to 100.0%) | 41.7% (16.7% to 75.0%) | 25 | 0.0% (0.0% to 14.9%) |
| narrow_feet (few) | 11 | 72.7% (43.4% to 100.0%) | 11 | 81.8% (52.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 25 | 4.0% (0.0% to 19.6%) |
| noise_sensitive (few) | 9 | 77.8% | 8 | 87.5% | 62.5% | 16 | 0.0% (0.0% to 20.4%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 7 | 0.0% |
| mouthing_toddler (few) | 8 | 50.0% | 8 | 62.5% | 75.0% | 17 | 0.0% (0.0% to 21.5%) |
| big_head (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 8 | 37.5% |
| no_caffeine (few) | 4 | 75.0% | 4 | 50.0% | 75.0% | 6 | 0.0% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 11 | 0.0% (0.0% to 25.9%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 11 | 9.1% (0.0% to 37.7%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 7 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 9,301 | 170 | 0.947 (0.930 to 0.963) | 58.8% (50.6% to 66.5%) | 1.0% (0.8% to 1.3%) |
| twins | 1,696 | 848 | 0.930 (0.919 to 0.942) | 72.5% (69.4% to 75.5%) | 2.8% (1.8% to 4.2%) |

### What the photos add

Everyday orders with a photo in view, 3,790: ranking score 0.763 (0.746 to 0.778) with photos, 0.773 (0.757 to 0.788) without, difference -0.010 (-0.015 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 640 | 87.2% (84.4% to 89.7%) | 87.2% (84.4% to 89.8%) | +0.0 (-0.9 to +0.9) |
| told by photo only | 174 | 78.2% (71.5% to 83.9%) | 59.2% (51.7% to 66.7%) | +19.0 (+12.5 to +25.3) |
| told in words and by photo | 34 | 94.1% (80.9% to 100.0%) | 94.1% (80.9% to 100.0%) | +0.0 (-11.8 to +11.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 233 | 177 | +0.00 (-0.10 to +0.10) | -0.00 (-0.09 to +0.08) | -0.04 (-0.13 to +0.04) |
| twins, over or somebody else's, against all others | 233 | 615 | -0.08 (-0.16 to +0.01) | -0.07 (-0.14 to -0.01) | -0.11 (-0.17 to -0.04) |
| twins, over | 117 | 177 | -0.01 (-0.13 to +0.12) | +0.04 (-0.06 to +0.13) | -0.04 (-0.13 to +0.06) |
| twins, somebody else's | 116 | 177 | +0.02 (-0.11 to +0.15) | -0.04 (-0.15 to +0.06) | -0.05 (-0.15 to +0.05) |
| twins, no problem with this product | 438 | 177 | +0.11 (+0.02 to +0.22) | +0.09 (+0.00 to +0.18) | +0.08 (-0.01 to +0.17) |
| everyday, any | 765 | 8114 | +0.08 (+0.03 to +0.13) | +0.03 (-0.01 to +0.07) | +0.03 (-0.01 to +0.07) |
| everyday, over | 29 | 8114 | +0.16 (-0.08 to +0.39) | +0.24 (+0.08 to +0.42) | +0.19 (+0.05 to +0.34) |
| everyday, no problem with this product | 740 | 8114 | +0.08 (+0.02 to +0.13) | +0.03 (-0.02 to +0.07) | +0.03 (-0.02 to +0.07) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 11,498 | 0 | 0 | 80,417,665 | 5,317 | 41,510 | 0.63 |
| test | tables | 11,499 | 0 | 0 | 48,155,030 | 3,313 | 25,240 | 0.48 |
| test | no_photos | 4,460 | 0 | 0 | 40,927,028 | 7,895 | 39,870 | 0.58 |
| past | messy | 5,893 | 0 | 0 | 25,016,703 | 3,218 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KQ8AB7443BE | Indoor Herb Garden Kit with Grow Light | 24% | 21% | 46% | 23% | 46% | yes |
| Twins: told by photo only | K8NY24PBFSC | Solid Maple Kitchen Island | 18% | 20% | 31% | 20% | 75% | yes |
| Twins: told something that is no problem with this product | K4RR2DQMQG6 | Silk Tie and Pocket Square Set | 15% | 14% | 20% | 14% | 20% | no |
| Twins: told only old news or somebody else's problem | KTV9VXQK3B3 | Electric Standing Desk, 55 x 28 in | 13% | 12% | 15% | 12% | 4% | no |
| Twins: told nothing on the subject | K3HGKNNVYK6 | Wireless All-in-One Inkjet Printer | 10% | 9% | 15% | 10% | 6% | no |
| Everyday: runs into something told in words | K4M6RG9JAT5 | Men's Shawl Collar Tuxedo Jacket | 44% | 42% | 42% | 41% | 82% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 26% | 31% | yes |
| Everyday: runs into something never told | K6B87P5HHHX | Women's Pleated Midi Skirt, Elastic Waist | 23% | 25% | 26% | 24% | 61% | no |
| Everyday: a false lead | KZQMV6XTAYY | Women's Half-Zip Fleece Pullover | 24% | 19% | 13% | 18% | 24% | no |
| Everyday: runs into nothing and came back | K8BSCPMBPNM | Men's Corduroy Overshirt | 16% | 16% | 20% | 16% | 6% | yes |
| Everyday: runs into nothing and was kept | KSKVR7T4GTZ | 14K Gold Pendant Necklace, 18 in Chain | 10% | 9% | 11% | 9% | 6% | no |
| All test orders: the customer told a fact while being denied a return | K2DC4HMRVAP | Women's Lightweight Puffer Vest | 16% | 24% | 26% | 24% | 30% | no |
