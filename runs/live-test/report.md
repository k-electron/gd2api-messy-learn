# Report: live-test

> **PROVISIONAL: 12,193 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 6,270 of 9,410 past orders.**

Made 2027-01-01 08:41 UTC from 12,193 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.083 (-0.090 to -0.076), n = 10,389 of 3,901 customers<br>What M1 can show is limited: 193 of these orders (1.9% (1.6% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.015) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.083 (-0.091 to -0.076), n = 10,389 of 3,901 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 10,389 of 3,901 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.005 to +0.003). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.029 to -0.020), n = 10,389 of 3,901 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.7% (82.9% to 88.0%), n = 711<br>Google minus GBM, hard twins: right twins +6.6 (+3.3 to +10.1) points, n = 711<br>Hard pairs whose other customer told of something harmless here, 464: Google 83.6% (80.0% to 86.9%), GBM 77.8% (73.8% to 81.7%).<br>Hard pairs whose other customer told of something over, and said so, 122: Google 91.0% (84.6% to 95.9%), GBM 82.0% (74.2% to 88.5%).<br>Of these, an agent answered that it does not stand in the way, 64: Google 89.1% (79.1% to 96.9%), GBM 75.0% (63.2% to 85.9%).<br>Of these, an agent did not answer that it does not stand in the way, 58: Google 93.1% (83.6% to 98.3%), GBM 89.7% (79.2% to 96.5%).<br>Hard pairs whose other customer told of somebody else's problem, 125: Google 88.0% (81.1% to 93.6%), GBM 80.8% (73.0% to 88.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.2 (2.9 to 3.5) points, n = 10,389 of 3,901 customers<br>Google, everyday: too high (+) or too low (-) by +3.2 (+2.9 to +3.5) points, n = 10,389 of 3,901 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.5% (70.4% to 86.0%), n = 121<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.2% (52.3% to 69.4%), n = 121<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.4 (+9.8 to +24.8) points, n = 121<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 121 pairs: 78.5% (70.4% to 86.0%) with photos, 61.2% (52.3% to 69.4%) without. The photos move Google from the wrong customer to the right one in 23 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 82 pairs remain without the 39 in which a customer's words describe another view than the picture: 78.0% (68.0% to 86.6%) with photos, 58.5% (47.6% to 69.5%) without. The photos move Google from the wrong customer to the right one in 17 pairs and from the right one to the wrong one in 1.<br>All 131 hard pairs told by photo only: 79.4% (71.7% to 86.3%) with photos, 62.6% (54.1% to 71.0%) without. The photos move Google from the wrong customer to the right one in 24 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 53.8% (45.3% to 62.1%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.015 (-0.086 to 0.108), n = 191 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 10,389 of 3,901 customers<br>The gain is too small to matter. |

## Everyday orders: 10,389, of 3,901 customers

Orders of one customer are alike, so they tell as much as 6,184 independent orders would about the true odds, and as 9,208 about what came back.

14.1% (13.3% to 14.8%) came back. Saying that of every order would give a log loss of 0.406 (0.392 to 0.419).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.822 to 0.838) | 0.744 (0.730 to 0.758) | 0.358 (0.345 to 0.369) | 0.4 (0.2 to 0.6) | +0.2 (-0.0 to +0.5) |
| GBM | 0.840 (0.832 to 0.847) | 0.749 (0.735 to 0.762) | 0.356 (0.343 to 0.368) | 0.5 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google | 0.757 (0.746 to 0.767) | 0.723 (0.709 to 0.737) | 0.376 (0.364 to 0.387) | 3.2 (2.9 to 3.5) | +3.2 (+2.9 to +3.5) |
| GBM + Google | 0.839 (0.831 to 0.846) | 0.748 (0.735 to 0.762) | 0.356 (0.344 to 0.368) | 0.5 (0.3 to 0.7) | +0.0 (-0.2 to +0.3) |
| GBM, same formula without Google | 0.840 (0.832 to 0.847) | 0.749 (0.735 to 0.762) | 0.356 (0.343 to 0.368) | 0.4 (0.2 to 0.7) | +0.0 (-0.2 to +0.3) |
| GBM, tables only | 0.840 (0.832 to 0.847) | 0.747 (0.733 to 0.760) | 0.357 (0.344 to 0.369) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| GBM told the facts by hand | 0.841 (0.833 to 0.848) | 0.751 (0.738 to 0.765) | 0.354 (0.342 to 0.366) | 0.5 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google, tables only | 0.781 (0.771 to 0.790) | 0.726 (0.711 to 0.741) | 0.367 (0.354 to 0.379) | 1.1 (0.9 to 1.4) | +1.0 (+0.7 to +1.3) |
| Average of GBM and Google | 0.814 (0.805 to 0.822) | 0.740 (0.726 to 0.754) | 0.361 (0.349 to 0.372) | 1.7 (1.4 to 1.9) | +1.7 (+1.4 to +1.9) |
| The product's past return rate | 0.768 (0.758 to 0.778) | 0.719 (0.705 to 0.732) | 0.368 (0.356 to 0.380) | 0.2 (0.1 to 0.6) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.796 to 0.822) | 0.316 (0.304 to 0.328) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.012 to -0.007) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.074 (+0.067 to +0.081) | +0.021 (+0.015 to +0.028) | -0.018 (-0.022 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.011 to -0.006) | -0.004 (-0.007 to -0.001) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.083 (+0.076 to +0.090) | +0.026 (+0.019 to +0.032) | -0.020 (-0.024 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.002) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.082 (-0.089 to -0.076) | -0.025 (-0.031 to -0.020) | +0.020 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.2% to 16.6%) | 28.5% (27.6% to 29.3%) | 46.9% (46.0% to 47.8%) |
| GBM | 16.6% (15.9% to 17.3%) | 29.1% (28.2% to 29.9%) | 47.8% (46.9% to 48.8%) |
| Google | 14.5% (13.7% to 15.0%) | 26.2% (25.3% to 27.2%) | 44.1% (43.0% to 45.1%) |
| GBM + Google | 16.7% (16.0% to 17.5%) | 29.2% (28.2% to 30.0%) | 47.8% (46.9% to 48.7%) |
| GBM, same formula without Google | 16.6% (15.9% to 17.3%) | 29.1% (28.2% to 29.9%) | 47.8% (46.9% to 48.8%) |
| GBM, tables only | 16.4% (15.7% to 17.1%) | 28.7% (27.9% to 29.6%) | 47.3% (46.4% to 48.3%) |
| GBM told the facts by hand | 16.9% (16.2% to 17.6%) | 29.2% (28.4% to 30.1%) | 48.0% (47.1% to 49.0%) |
| Google, tables only | 15.2% (14.4% to 15.8%) | 26.8% (25.9% to 27.7%) | 44.8% (43.8% to 45.8%) |
| Average of GBM and Google | 16.1% (15.4% to 16.8%) | 27.9% (27.1% to 28.8%) | 46.5% (45.6% to 47.5%) |
| The product's past return rate | 13.2% (12.5% to 13.9%) | 24.5% (23.6% to 25.5%) | 43.3% (42.3% to 44.2%) |
| True odds (the ceiling) | 25.2% (24.7% to 25.7%) | 39.3% (38.6% to 40.0%) | 56.8% (56.1% to 57.5%) |

## Twin orders: 1,804, of 1,804 customers

25.6% (23.7% to 27.6%) came back. Saying that of every order would give a log loss of 0.569 (0.549 to 0.590).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.546 (0.516 to 0.574) | 0.643 (0.615 to 0.669) | 0.576 (0.544 to 0.611) | 8.5 (8.0 to 9.1) | -8.5 (-9.0 to -8.0) |
| GBM | 0.678 (0.654 to 0.701) | 0.683 (0.655 to 0.709) | 0.545 (0.515 to 0.575) | 6.8 (6.3 to 7.3) | -6.8 (-7.3 to -6.3) |
| Google | 0.658 (0.635 to 0.683) | 0.667 (0.641 to 0.694) | 0.606 (0.579 to 0.633) | 8.6 (7.9 to 9.6) | +8.5 (+7.6 to +9.5) |
| GBM + Google | 0.718 (0.696 to 0.738) | 0.694 (0.667 to 0.720) | 0.534 (0.507 to 0.564) | 5.7 (5.2 to 6.2) | -5.7 (-6.2 to -5.2) |
| GBM, same formula without Google | 0.678 (0.654 to 0.701) | 0.683 (0.655 to 0.709) | 0.545 (0.516 to 0.576) | 6.9 (6.4 to 7.4) | -6.9 (-7.4 to -6.4) |
| GBM, tables only | 0.552 (0.521 to 0.580) | 0.639 (0.611 to 0.665) | 0.579 (0.547 to 0.614) | 8.8 (8.4 to 9.3) | -8.8 (-9.3 to -8.3) |
| GBM told the facts by hand | 0.801 (0.784 to 0.816) | 0.724 (0.698 to 0.750) | 0.508 (0.483 to 0.533) | 1.6 (1.2 to 2.2) | -1.6 (-2.1 to -1.1) |
| Google, tables only | 0.534 (0.503 to 0.562) | 0.633 (0.606 to 0.660) | 0.579 (0.546 to 0.612) | 7.2 (6.7 to 7.8) | -6.7 (-7.3 to -6.2) |
| Average of GBM and Google | 0.712 (0.690 to 0.733) | 0.687 (0.661 to 0.714) | 0.529 (0.506 to 0.553) | 2.7 (2.2 to 3.4) | +0.9 (+0.2 to +1.5) |
| The product's past return rate | 0.498 (0.467 to 0.527) | 0.624 (0.597 to 0.649) | 0.585 (0.552 to 0.619) | 8.9 (8.4 to 9.4) | -8.9 (-9.4 to -8.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.782 (0.757 to 0.805) | 0.469 (0.444 to 0.495) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.132 (-0.147 to -0.118) | -0.040 (-0.052 to -0.028) | +0.032 (+0.025 to +0.038) |
| Regression minus Google | -0.112 (-0.144 to -0.083) | -0.024 (-0.053 to +0.004) | -0.030 (-0.063 to +0.002) |
| Regression minus GBM + Google | -0.172 (-0.190 to -0.157) | -0.051 (-0.065 to -0.037) | +0.042 (+0.034 to +0.051) |
| GBM minus Google | +0.020 (-0.007 to +0.046) | +0.016 (-0.009 to +0.041) | -0.062 (-0.090 to -0.032) |
| GBM minus GBM + Google | -0.040 (-0.046 to -0.034) | -0.011 (-0.017 to -0.005) | +0.011 (+0.007 to +0.014) |
| Google minus GBM + Google | -0.060 (-0.083 to -0.037) | -0.027 (-0.046 to -0.006) | +0.072 (+0.046 to +0.098) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.8% (8.1% to 9.9%) | 17.6% (16.5% to 18.8%) | 31.6% (30.1% to 32.9%) |
| GBM | 10.2% (9.3% to 10.9%) | 19.9% (18.6% to 21.0%) | 36.4% (34.9% to 37.6%) |
| Google | 8.4% (7.6% to 9.2%) | 17.3% (16.3% to 18.4%) | 32.1% (30.7% to 33.5%) |
| GBM + Google | 10.9% (10.1% to 11.7%) | 20.2% (19.1% to 21.2%) | 37.0% (35.8% to 38.4%) |
| GBM, same formula without Google | 10.2% (9.3% to 10.9%) | 19.9% (18.6% to 21.0%) | 36.4% (34.9% to 37.6%) |
| GBM, tables only | 8.7% (7.9% to 9.6%) | 17.4% (16.2% to 18.5%) | 32.0% (30.6% to 33.4%) |
| GBM told the facts by hand | 11.8% (11.1% to 12.4%) | 22.8% (21.9% to 23.7%) | 40.0% (38.8% to 41.2%) |
| Google, tables only | 8.5% (7.7% to 9.5%) | 17.4% (16.0% to 18.4%) | 32.2% (30.7% to 33.5%) |
| Average of GBM and Google | 11.2% (10.5% to 11.9%) | 19.8% (18.8% to 20.9%) | 34.5% (33.2% to 35.9%) |
| The product's past return rate | 8.7% (8.2% to 9.3%) | 16.7% (15.9% to 17.5%) | 30.4% (29.2% to 31.5%) |
| True odds (the ceiling) | 14.7% (14.2% to 15.1%) | 26.7% (26.0% to 27.4%) | 46.3% (45.4% to 47.2%) |

## Twins: 902 pairs, 711 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 711 | All pairs, 902 | The other customer told something that is no problem with this product, 464 | The other customer told only of something that is over, and said so, 122 | The other customer told only of somebody else's problem, 125 | The other customer told nothing on the subject, 191 |
|---|---|---|---|---|---|---|
| Regression | 54.4% (50.6% to 58.1%) | 51.3% (48.1% to 54.7%) | 53.4% (48.7% to 58.2%) | 56.6% (46.7% to 65.6%) | 56.0% (47.2% to 64.8%) | 39.8% (32.5% to 46.9%) |
| GBM | 79.0% (75.9% to 81.9%) | 74.8% (71.8% to 77.6%) | 77.8% (73.8% to 81.7%) | 82.0% (74.2% to 88.5%) | 80.8% (73.0% to 88.0%) | 59.2% (51.8% to 66.0%) |
| Google | 85.7% (82.9% to 88.0%) | 85.5% (83.0% to 87.7%) | 83.6% (80.0% to 86.9%) | 91.0% (84.6% to 95.9%) | 88.0% (81.1% to 93.6%) | 84.8% (79.0% to 90.0%) |
| GBM + Google | 86.1% (83.3% to 88.5%) | 83.7% (81.2% to 86.1%) | 85.1% (81.6% to 88.4%) | 86.9% (79.8% to 92.6%) | 88.8% (82.1% to 93.6%) | 74.9% (68.3% to 81.2%) |
| GBM, same formula without Google | 79.0% (75.9% to 81.9%) | 74.8% (71.8% to 77.6%) | 77.8% (73.8% to 81.7%) | 82.0% (74.2% to 88.5%) | 80.8% (73.0% to 88.0%) | 59.2% (51.8% to 66.0%) |
| GBM, tables only | 54.4% (50.6% to 58.1%) | 50.7% (47.3% to 53.9%) | 51.7% (46.8% to 56.2%) | 61.5% (52.6% to 69.7%) | 57.6% (48.8% to 67.2%) | 36.6% (29.8% to 43.7%) |
| GBM told the facts by hand | 94.2% (92.3% to 95.8%) | 94.0% (92.3% to 95.6%) | 97.2% (95.3% to 98.7%) | 78.7% (70.5% to 86.1%) | 98.4% (94.3% to 100.0%) | 93.2% (88.7% to 96.9%) |
| Google, tables only | 55.1% (51.3% to 58.8%) | 52.4% (49.2% to 55.7%) | 52.2% (47.6% to 56.7%) | 63.9% (54.9% to 72.1%) | 57.6% (48.8% to 67.2%) | 42.4% (35.1% to 49.5%) |
| Average of GBM and Google | 87.8% (85.2% to 90.1%) | 86.8% (84.4% to 88.9%) | 86.0% (82.5% to 89.2%) | 91.8% (85.6% to 96.7%) | 90.4% (84.0% to 95.2%) | 83.2% (77.3% to 88.5%) |
| The product's past return rate | 50.0% (46.3% to 53.7%) | 50.0% (46.7% to 53.3%) | 50.0% (45.5% to 54.5%) | 50.0% (41.3% to 58.7%) | 50.0% (41.4% to 58.6%) | 50.0% (43.0% to 57.0%) |
| True odds (the ceiling) | 97.9% (96.5% to 98.9%) | 98.0% (96.9% to 98.9%) | 98.3% (96.6% to 99.4%) | 99.2% (95.5% to 100.0%) | 95.2% (89.9% to 98.4%) | 98.4% (95.5% to 100.0%) |
| Google, no photos | 82.4% (79.5% to 85.2%) | 81.6% (78.9% to 84.0%) | 80.0% (76.1% to 83.4%) | 89.3% (82.6% to 94.3%) | 84.8% (77.5% to 90.4%) | 78.5% (72.2% to 83.8%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.4% to 53.7%) | 50.1% (46.9% to 53.4%) |
| More returns refused | 49.9% (46.3% to 53.6%) | 50.0% (46.7% to 53.3%) |
| More text by the customer | 50.8% (47.2% to 54.8%) | 50.5% (47.2% to 53.8%) |
| More conversations | 49.9% (46.3% to 53.6%) | 49.9% (46.7% to 53.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 193 | 0.71 (0.61 to 0.79) | 0.73 (0.63 to 0.81) | 0.35 (0.19 to 0.48) | 0.73 (0.64 to 0.81) |
| Runs into something told in words only | 164 | 0.69 (0.57 to 0.79) | 0.71 (0.59 to 0.80) | 0.29 (0.12 to 0.44) | 0.70 (0.58 to 0.80) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 25 | 0.71 (0.40 to 0.88) | 0.76 (0.49 to 0.92) | 0.65 (0.34 to 0.82) | 0.81 (0.59 to 0.94) |
| Runs into something never told | 275 | 0.76 (0.69 to 0.81) | 0.76 (0.70 to 0.82) | 0.71 (0.64 to 0.77) | 0.77 (0.70 to 0.82) |
| Runs into nothing | 9,921 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 878 | 0.85 (0.82 to 0.87) | 0.85 (0.82 to 0.87) | 0.73 (0.69 to 0.76) | 0.85 (0.82 to 0.87) |
| Last contact by email | 3,707 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 2,578 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by phone | 4,104 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,767 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 2,796 | 0.83 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.85) |
| 4 to 7 conversations | 2,977 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,849 | 0.87 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 2,109 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.84 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 46 | 0.68 (0.44 to 0.82) | 0.75 (0.53 to 0.87) | 0.58 (0.29 to 0.74) | 0.75 (0.53 to 0.87) |
| Never denied a return | 8,280 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,139 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 16 | 0.56 (-0.01 to 0.88) | 0.71 (0.23 to 0.95) | 0.82 (0.51 to 0.98) | 0.74 (0.32 to 0.96) |
| No approved return left unsent | 8,250 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.83 to 0.84) |
| Customer for less than a year | 1,320 | 0.76 (0.73 to 0.79) | 0.77 (0.74 to 0.80) | 0.71 (0.67 to 0.74) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 9,069 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 622 | 0.70 (0.65 to 0.74) | 0.73 (0.69 to 0.77) | 0.61 (0.55 to 0.66) | 0.73 (0.69 to 0.77) |
| On sale for 3 months or more | 9,767 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 6,371 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 4,018 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 831 | 75.1% (72.0% to 78.0%) | 681 | 86.9% (84.2% to 89.3%) | 81.5% (78.4% to 84.4%) |
| told by photo only | 189 | 43.9% (36.5% to 51.3%) | 185 | 78.4% (71.9% to 84.3%) | 49.2% (42.1% to 56.3%) |
| told in words and by photo | 60 | 78.3% (66.4% to 88.3%) | 36 | 94.4% (81.9% to 100.0%) | 80.6% (65.0% to 91.7%) |
| never told | 268 | 1.9% (0.4% to 4.3%) | 0 | - | - |
| told less than 3 months ago | 74 | 68.9% (57.5% to 78.7%) | 40 | 95.0% (83.5% to 100.0%) | 80.0% (65.2% to 92.5%) |
| told 3 to 12 months ago | 243 | 72.0% (65.8% to 77.8%) | 201 | 88.6% (83.4% to 92.5%) | 71.6% (65.0% to 77.6%) |
| told 1 to 2 years ago | 238 | 69.8% (63.4% to 75.5%) | 203 | 85.2% (79.7% to 90.1%) | 80.3% (74.3% to 85.7%) |
| told more than 2 years ago | 525 | 69.0% (64.8% to 72.8%) | 458 | 83.4% (79.7% to 86.9%) | 73.4% (69.1% to 77.5%) |
| told by email | 422 | 67.1% (62.0% to 71.6%) | 365 | 84.1% (80.0% to 87.9%) | 71.0% (66.1% to 75.6%) |
| told by chat | 302 | 65.6% (60.0% to 70.8%) | 244 | 84.8% (79.8% to 89.3%) | 72.1% (66.2% to 77.5%) |
| told by phone | 356 | 76.7% (72.0% to 80.8%) | 293 | 87.7% (83.5% to 91.1%) | 81.9% (77.1% to 86.4%) |
| told no fact while being denied a return | 1,023 | 69.5% (66.6% to 72.3%) | 852 | 85.8% (83.3% to 88.1%) | 74.7% (71.6% to 77.5%) |
| told a fact while being denied a return | 57 | 75.4% (62.9% to 86.0%) | 50 | 80.0% (67.0% to 90.0%) | 78.0% (64.8% to 90.0%) |
| told no fact about a return approved but never sent | 1,062 | 70.1% (67.2% to 72.8%) | 888 | 86.0% (83.6% to 88.3%) | 74.7% (71.7% to 77.5%) |
| told a fact about a return approved but never sent (few) | 18 | 55.6% (29.4% to 79.0%) | 14 | 50.0% (21.4% to 78.6%) | 85.7% (60.1% to 100.0%) |
| 1 conversation | 175 | 74.9% (67.8% to 81.6%) | 156 | 87.8% (81.8% to 93.0%) | 80.1% (73.2% to 85.9%) |
| 2 or 3 conversations | 344 | 72.7% (67.7% to 77.3%) | 312 | 83.7% (79.1% to 87.5%) | 72.8% (67.6% to 77.6%) |
| 4 to 7 conversations | 340 | 68.2% (63.1% to 73.2%) | 282 | 86.5% (82.0% to 90.4%) | 77.7% (72.4% to 82.3%) |
| 8 or more conversations | 221 | 63.8% (56.9% to 70.3%) | 152 | 84.9% (78.3% to 90.1%) | 68.4% (60.5% to 75.7%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 84 | 8.3% (3.5% to 16.2%) | 47 | 66.0% (51.1% to 78.7%) | 87.2% (74.8% to 95.7%) | 179 | 1.1% (0.0% to 6.0%) |
| petite | 70 | 61.4% (49.5% to 73.0%) | 51 | 86.3% (74.3% to 94.1%) | 68.6% (55.0% to 80.4%) | 91 | 8.8% (3.3% to 16.5%) |
| tall | 68 | 63.2% (50.0% to 74.7%) | 44 | 79.5% (65.5% to 90.9%) | 75.0% (60.6% to 86.4%) | 59 | 3.4% (0.0% to 11.6%) |
| iphone_home | 56 | 78.6% (66.2% to 89.3%) | 50 | 86.0% (73.8% to 96.0%) | 96.0% (86.5% to 100.0%) | 89 | 1.1% (0.0% to 6.1%) |
| hates_synthetics | 51 | 74.5% (61.0% to 86.3%) | 43 | 90.7% (78.4% to 97.7%) | 86.1% (72.7% to 95.3%) | 122 | 4.1% (0.9% to 9.2%) |
| hates_assembly | 48 | 54.2% (39.6% to 67.4%) | 47 | 76.6% (62.8% to 87.2%) | 68.1% (53.8% to 80.8%) | 19 | 0.0% (0.0% to 16.8%) |
| android_home | 47 | 83.0% (69.9% to 93.6%) | 42 | 92.9% (81.0% to 100.0%) | 97.6% (87.7% to 100.0%) | 64 | 0.0% (0.0% to 5.9%) |
| wide_feet | 44 | 100.0% (91.6% to 100.0%) | 33 | 90.9% (76.4% to 100.0%) | 60.6% (43.7% to 75.8%) | 49 | 8.2% (0.0% to 19.3%) |
| wool_itch | 43 | 93.0% (81.4% to 100.0%) | 32 | 93.8% (79.8% to 100.0%) | 59.4% (40.6% to 75.0%) | 93 | 1.1% (0.0% to 5.9%) |
| no_apps | 38 | 94.7% (82.7% to 100.0%) | 38 | 100.0% (90.8% to 100.0%) | 97.4% (86.5% to 100.0%) | 26 | 3.9% (0.0% to 18.9%) |
| tiny_counter | 37 | 56.8% (40.5% to 73.0%) | 35 | 74.3% (57.9% to 88.6%) | 68.6% (52.0% to 82.9%) | 41 | 2.4% (0.0% to 12.6%) |
| between_sizes | 31 | 64.5% (46.9% to 80.7%) | 27 | 74.1% (55.3% to 88.9%) | 74.1% (55.3% to 88.9%) | 92 | 12.0% (5.4% to 20.8%) |
| partner_vetoes | 31 | 29.0% (14.7% to 46.8%) | 22 | 90.9% (72.2% to 100.0%) | 77.3% (56.6% to 95.5%) | 66 | 0.0% (0.0% to 6.3%) |
| vegan | 30 | 93.3% (78.7% to 100.0%) | 19 | 100.0% (83.2% to 100.0%) | 100.0% (83.2% to 100.0%) | 51 | 7.8% (1.9% to 18.5%) |
| helps_parent (few) | 27 | 11.1% (0.0% to 28.1%) | 25 | 60.0% (40.0% to 80.0%) | 56.0% (36.0% to 76.0%) | 53 | 1.9% (0.0% to 10.0%) |
| small_hands (few) | 27 | 77.8% (59.2% to 92.6%) | 26 | 88.5% (71.0% to 100.0%) | 61.5% (42.3% to 80.8%) | 12 | 0.0% (0.0% to 24.2%) |
| low_sugar (few) | 26 | 88.5% (71.0% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 71.4% (50.0% to 90.5%) | 27 | 0.0% (0.0% to 13.8%) |
| sleeps_hot (few) | 26 | 96.2% (81.1% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 75.0% (54.2% to 91.7%) | 15 | 6.7% (0.0% to 29.8%) |
| induction_hob (few) | 25 | 100.0% (86.7% to 100.0%) | 24 | 100.0% (86.2% to 100.0%) | 62.5% (41.7% to 83.3%) | 34 | 0.0% (0.0% to 10.4%) |
| no_drilling (few) | 25 | 100.0% (86.7% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 78.3% (58.1% to 95.7%) | 26 | 0.0% (0.0% to 12.9%) |
| fragrance_sensitive (few) | 22 | 95.5% (78.2% to 100.0%) | 18 | 100.0% (82.4% to 100.0%) | 61.1% (38.6% to 83.3%) | 23 | 0.0% (0.0% to 16.1%) |
| nickel_allergy (few) | 18 | 94.4% (74.2% to 100.0%) | 16 | 87.5% (64.0% to 100.0%) | 56.2% (31.2% to 81.2%) | 13 | 0.0% (0.0% to 22.8%) |
| no_outdoor_space (few) | 18 | 100.0% (82.4% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 23 | 0.0% (0.0% to 14.3%) |
| no_plastic_food (few) | 18 | 100.0% (82.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 88.2% (65.7% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| back_injury (few) | 17 | 88.2% (65.7% to 100.0%) | 16 | 81.2% (57.0% to 100.0%) | 56.2% (31.2% to 76.9%) | 23 | 8.7% (0.0% to 26.9%) |
| big_dog (few) | 17 | 88.2% (65.7% to 100.0%) | 16 | 75.0% (50.5% to 93.8%) | 68.8% (43.8% to 87.5%) | 20 | 0.0% (0.0% to 17.6%) |
| heavy_chewer (few) | 15 | 73.3% (48.0% to 93.3%) | 15 | 86.7% (62.1% to 100.0%) | 60.0% (33.3% to 86.7%) | 22 | 4.5% (0.0% to 21.8%) |
| low_vision (few) | 15 | 73.3% (48.0% to 93.3%) | 14 | 78.6% (52.4% to 100.0%) | 57.1% (28.6% to 85.7%) | 21 | 0.0% (0.0% to 16.1%) |
| picky_cat (few) | 15 | 46.7% (20.0% to 73.3%) | 14 | 78.6% (52.4% to 100.0%) | 85.7% (60.1% to 100.0%) | 17 | 11.8% (0.0% to 35.2%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 21 | 0.0% (0.0% to 15.5%) |
| old_wiring (few) | 13 | 38.5% (15.4% to 64.5%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 15 | 13.3% (0.0% to 37.9%) |
| small_apartment (few) | 13 | 76.9% (49.7% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 91.7% (64.6% to 100.0%) | 26 | 3.9% (0.0% to 18.9%) |
| narrow_feet (few) | 12 | 75.0% (46.8% to 100.0%) | 12 | 83.3% (55.2% to 100.0%) | 50.0% (25.0% to 75.0%) | 26 | 3.9% (0.0% to 18.9%) |
| one_event (few) | 12 | 16.7% (0.0% to 44.8%) | 12 | 75.0% (46.8% to 100.0%) | 41.7% (16.7% to 75.0%) | 27 | 0.0% (0.0% to 13.8%) |
| noise_sensitive (few) | 9 | 77.8% | 8 | 87.5% | 62.5% | 17 | 0.0% (0.0% to 19.4%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 10 | 10.0% |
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
| everyday | 9,861 | 178 | 0.940 (0.920 to 0.957) | 58.4% (50.5% to 65.9%) | 1.0% (0.8% to 1.2%) |
| twins | 1,804 | 902 | 0.930 (0.919 to 0.941) | 72.1% (69.0% to 75.1%) | 2.9% (1.9% to 4.2%) |

### What the photos add

Everyday orders with a photo in view, 4,018: ranking score 0.763 (0.747 to 0.779) with photos, 0.773 (0.757 to 0.788) without, difference -0.010 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 681 | 86.9% (84.2% to 89.3%) | 86.9% (84.2% to 89.3%) | +0.0 (-0.8 to +0.8) |
| told by photo only | 185 | 78.4% (71.9% to 83.8%) | 59.5% (51.9% to 66.3%) | +18.9 (+12.5 to +25.4) |
| told in words and by photo | 36 | 94.4% (81.9% to 100.0%) | 94.4% (81.9% to 100.0%) | +0.0 (-11.3 to +11.3) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 247 | 191 | +0.01 (-0.08 to +0.10) | +0.00 (-0.08 to +0.08) | -0.03 (-0.11 to +0.04) |
| twins, over or somebody else's, against all others | 247 | 655 | -0.08 (-0.16 to +0.00) | -0.07 (-0.14 to -0.01) | -0.10 (-0.17 to -0.05) |
| twins, over | 122 | 191 | -0.01 (-0.12 to +0.11) | +0.04 (-0.06 to +0.13) | -0.03 (-0.12 to +0.05) |
| twins, somebody else's | 125 | 191 | +0.03 (-0.08 to +0.16) | -0.03 (-0.13 to +0.07) | -0.04 (-0.14 to +0.07) |
| twins, no problem with this product | 464 | 191 | +0.13 (+0.03 to +0.23) | +0.10 (+0.02 to +0.19) | +0.09 (+0.01 to +0.18) |
| everyday, any | 813 | 8602 | +0.08 (+0.03 to +0.14) | +0.03 (-0.01 to +0.07) | +0.04 (-0.00 to +0.08) |
| everyday, over | 31 | 8602 | +0.17 (-0.04 to +0.39) | +0.24 (+0.09 to +0.41) | +0.19 (+0.06 to +0.32) |
| everyday, no problem with this product | 786 | 8602 | +0.08 (+0.02 to +0.14) | +0.03 (-0.02 to +0.07) | +0.04 (-0.01 to +0.08) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 12,194 | 0 | 0 | 85,138,699 | 5,324 | 41,510 | 0.63 |
| test | tables | 12,194 | 0 | 0 | 50,962,723 | 3,314 | 25,240 | 0.48 |
| test | no_photos | 4,740 | 0 | 0 | 43,288,257 | 7,861 | 39,870 | 0.58 |
| past | messy | 6,270 | 0 | 0 | 26,628,920 | 3,212 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K92XX2DGYRB | Petite Wrap Dress, 3/4 Sleeve | 38% | 45% | 45% | 43% | 39% | yes |
| Twins: told by photo only | KHVEFHVE8H8 | Women's Faux Leather Biker Jacket | 22% | 19% | 31% | 20% | 54% | no |
| Twins: told something that is no problem with this product | KZMWHS67HMC | Women's Tall Bootcut Jeans | 26% | 23% | 20% | 21% | 10% | no |
| Twins: told only old news or somebody else's problem | KTV9VXQK3B3 | Electric Standing Desk, 55 x 28 in | 13% | 12% | 15% | 12% | 4% | no |
| Twins: told nothing on the subject | K3HGKNNVYK6 | Wireless All-in-One Inkjet Printer | 10% | 9% | 15% | 10% | 6% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 33% | 70% | yes |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 25% | 31% | yes |
| Everyday: runs into something never told | KKF35TM23C5 | Women's Half-Zip Fleece Pullover | 27% | 23% | 26% | 23% | 40% | yes |
| Everyday: a false lead | KZQMV6XTAYY | Women's Half-Zip Fleece Pullover | 24% | 19% | 13% | 17% | 24% | no |
| Everyday: runs into nothing and came back | KQQKG89HY5S | Remote Control Off-Road Truck, Rechargeable | 16% | 17% | 20% | 17% | 41% | yes |
| Everyday: runs into nothing and was kept | K6FZWN2TKH8 | Nylon Leash and Collar Set | 13% | 13% | 11% | 12% | 7% | no |
| All test orders: the customer told a fact while being denied a return | KBW3CM79J4V | World Spice Collection, 20 Jars | 5% | 3% | 26% | 4% | 2% | no |
