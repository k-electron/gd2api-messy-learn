# Report: live-test

> **PROVISIONAL: 12,143 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 6,254 of 9,410 past orders.**

Made 2027-01-01 08:20 UTC from 12,143 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.083 (-0.090 to -0.076), n = 10,350 of 3,893 customers<br>What M1 can show is limited: 193 of these orders (1.9% (1.6% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.015) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.083 (-0.091 to -0.077), n = 10,350 of 3,893 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 10,350 of 3,893 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.002). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.020), n = 10,350 of 3,893 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.8% (83.0% to 88.3%), n = 709<br>Google minus GBM, hard twins: right twins +6.8 (+3.4 to +10.1) points, n = 709<br>Hard pairs whose other customer told of something harmless here, 463: Google 83.8% (80.2% to 87.0%), GBM 77.8% (73.8% to 81.4%).<br>Hard pairs whose other customer told of something over, and said so, 121: Google 90.9% (84.5% to 95.9%), GBM 81.8% (74.0% to 88.4%).<br>Of these, an agent answered that it does not stand in the way, 63: Google 88.9% (78.8% to 95.2%), GBM 74.6% (62.7% to 84.1%).<br>Of these, an agent did not answer that it does not stand in the way, 58: Google 93.1% (83.6% to 98.3%), GBM 89.7% (79.2% to 96.5%).<br>Hard pairs whose other customer told of somebody else's problem, 125: Google 88.0% (81.1% to 93.6%), GBM 80.8% (73.0% to 88.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.2 (2.9 to 3.6) points, n = 10,350 of 3,893 customers<br>Google, everyday: too high (+) or too low (-) by +3.2 (+2.9 to +3.6) points, n = 10,350 of 3,893 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.5% (70.4% to 86.0%), n = 121<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.2% (52.3% to 69.4%), n = 121<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.4 (+9.8 to +24.8) points, n = 121<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 121 pairs: 78.5% (70.4% to 86.0%) with photos, 61.2% (52.3% to 69.4%) without. The photos move Google from the wrong customer to the right one in 23 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 82 pairs remain without the 39 in which a customer's words describe another view than the picture: 78.0% (68.0% to 86.6%) with photos, 58.5% (47.6% to 69.5%) without. The photos move Google from the wrong customer to the right one in 17 pairs and from the right one to the wrong one in 1.<br>All 131 hard pairs told by photo only: 79.4% (71.7% to 86.3%) with photos, 62.6% (54.1% to 71.0%) without. The photos move Google from the wrong customer to the right one in 24 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 53.8% (45.3% to 62.1%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.009 (-0.086 to 0.109), n = 187 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 10,350 of 3,893 customers<br>The gain is too small to matter. |

## Everyday orders: 10,350, of 3,893 customers

Orders of one customer are alike, so they tell as much as 6,162 independent orders would about the true odds, and as 9,211 about what came back.

14.1% (13.4% to 14.8%) came back. Saying that of every order would give a log loss of 0.406 (0.393 to 0.420).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.822 to 0.838) | 0.744 (0.730 to 0.757) | 0.358 (0.346 to 0.370) | 0.4 (0.3 to 0.6) | +0.2 (-0.0 to +0.5) |
| GBM | 0.840 (0.832 to 0.847) | 0.748 (0.735 to 0.762) | 0.356 (0.344 to 0.368) | 0.5 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google | 0.757 (0.746 to 0.766) | 0.723 (0.709 to 0.737) | 0.376 (0.364 to 0.388) | 3.2 (2.9 to 3.6) | +3.2 (+2.9 to +3.6) |
| GBM + Google | 0.839 (0.831 to 0.846) | 0.748 (0.735 to 0.761) | 0.356 (0.344 to 0.368) | 0.5 (0.3 to 0.7) | -0.0 (-0.3 to +0.2) |
| GBM, same formula without Google | 0.840 (0.832 to 0.847) | 0.748 (0.735 to 0.762) | 0.356 (0.344 to 0.368) | 0.4 (0.2 to 0.7) | -0.0 (-0.3 to +0.2) |
| GBM, tables only | 0.840 (0.832 to 0.848) | 0.747 (0.733 to 0.760) | 0.357 (0.345 to 0.369) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| GBM told the facts by hand | 0.841 (0.833 to 0.848) | 0.751 (0.738 to 0.764) | 0.354 (0.343 to 0.366) | 0.5 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google, tables only | 0.781 (0.771 to 0.790) | 0.726 (0.712 to 0.740) | 0.367 (0.355 to 0.380) | 1.1 (0.9 to 1.4) | +1.0 (+0.7 to +1.3) |
| Average of GBM and Google | 0.814 (0.805 to 0.822) | 0.740 (0.726 to 0.754) | 0.361 (0.349 to 0.372) | 1.7 (1.4 to 1.9) | +1.7 (+1.4 to +1.9) |
| The product's past return rate | 0.768 (0.758 to 0.779) | 0.719 (0.705 to 0.732) | 0.369 (0.357 to 0.382) | 0.2 (0.2 to 0.6) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.796 to 0.821) | 0.316 (0.304 to 0.329) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.012 to -0.007) | -0.005 (-0.008 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.074 (+0.067 to +0.081) | +0.021 (+0.014 to +0.028) | -0.018 (-0.022 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.011 to -0.006) | -0.004 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.083 (+0.076 to +0.090) | +0.025 (+0.019 to +0.032) | -0.020 (-0.024 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.002) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.082 (-0.088 to -0.076) | -0.025 (-0.031 to -0.019) | +0.020 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.2% to 16.6%) | 28.5% (27.6% to 29.4%) | 46.9% (46.0% to 47.8%) |
| GBM | 16.6% (15.9% to 17.3%) | 29.1% (28.2% to 30.0%) | 47.9% (46.9% to 48.8%) |
| Google | 14.4% (13.7% to 15.1%) | 26.2% (25.2% to 27.1%) | 44.1% (43.0% to 45.0%) |
| GBM + Google | 16.7% (16.0% to 17.4%) | 29.2% (28.2% to 30.1%) | 47.8% (46.8% to 48.8%) |
| GBM, same formula without Google | 16.6% (15.9% to 17.3%) | 29.1% (28.2% to 30.0%) | 47.9% (46.9% to 48.8%) |
| GBM, tables only | 16.4% (15.6% to 17.0%) | 28.8% (27.9% to 29.7%) | 47.3% (46.4% to 48.3%) |
| GBM told the facts by hand | 16.8% (16.2% to 17.6%) | 29.2% (28.4% to 30.2%) | 48.1% (47.1% to 49.0%) |
| Google, tables only | 15.1% (14.4% to 15.8%) | 26.8% (25.9% to 27.6%) | 44.8% (43.8% to 45.8%) |
| Average of GBM and Google | 16.1% (15.4% to 16.7%) | 27.9% (27.0% to 28.8%) | 46.5% (45.5% to 47.5%) |
| The product's past return rate | 13.2% (12.5% to 14.0%) | 24.5% (23.7% to 25.4%) | 43.3% (42.3% to 44.2%) |
| True odds (the ceiling) | 25.2% (24.7% to 25.7%) | 39.4% (38.6% to 40.0%) | 56.8% (56.1% to 57.5%) |

## Twin orders: 1,793, of 1,793 customers

25.7% (23.8% to 27.5%) came back. Saying that of every order would give a log loss of 0.569 (0.549 to 0.589).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.547 (0.516 to 0.575) | 0.644 (0.614 to 0.671) | 0.576 (0.544 to 0.611) | 8.5 (8.0 to 9.1) | -8.5 (-9.0 to -8.0) |
| GBM | 0.679 (0.654 to 0.702) | 0.684 (0.655 to 0.712) | 0.545 (0.514 to 0.576) | 6.8 (6.3 to 7.3) | -6.8 (-7.3 to -6.3) |
| Google | 0.659 (0.636 to 0.683) | 0.667 (0.640 to 0.694) | 0.607 (0.579 to 0.634) | 8.6 (7.9 to 9.6) | +8.6 (+7.5 to +9.6) |
| GBM + Google | 0.719 (0.696 to 0.740) | 0.695 (0.666 to 0.722) | 0.534 (0.506 to 0.564) | 5.8 (5.3 to 6.2) | -5.8 (-6.2 to -5.3) |
| GBM, same formula without Google | 0.679 (0.654 to 0.702) | 0.684 (0.655 to 0.712) | 0.546 (0.515 to 0.577) | 7.0 (6.5 to 7.4) | -7.0 (-7.4 to -6.5) |
| GBM, tables only | 0.553 (0.522 to 0.582) | 0.640 (0.611 to 0.668) | 0.580 (0.547 to 0.615) | 8.8 (8.4 to 9.4) | -8.8 (-9.3 to -8.3) |
| GBM told the facts by hand | 0.802 (0.785 to 0.818) | 0.726 (0.697 to 0.753) | 0.507 (0.482 to 0.533) | 1.6 (1.2 to 2.2) | -1.6 (-2.1 to -1.1) |
| Google, tables only | 0.535 (0.504 to 0.565) | 0.635 (0.605 to 0.662) | 0.578 (0.546 to 0.612) | 7.2 (6.7 to 7.9) | -6.7 (-7.3 to -6.2) |
| Average of GBM and Google | 0.713 (0.693 to 0.734) | 0.688 (0.660 to 0.715) | 0.529 (0.505 to 0.554) | 2.7 (2.1 to 3.4) | +0.9 (+0.2 to +1.5) |
| The product's past return rate | 0.500 (0.468 to 0.528) | 0.625 (0.597 to 0.652) | 0.585 (0.551 to 0.620) | 8.9 (8.4 to 9.4) | -8.9 (-9.4 to -8.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.784 (0.758 to 0.809) | 0.468 (0.442 to 0.494) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.133 (-0.148 to -0.119) | -0.041 (-0.053 to -0.028) | +0.032 (+0.025 to +0.039) |
| Regression minus Google | -0.113 (-0.144 to -0.083) | -0.023 (-0.052 to +0.006) | -0.030 (-0.063 to +0.003) |
| Regression minus GBM + Google | -0.172 (-0.190 to -0.157) | -0.051 (-0.065 to -0.036) | +0.042 (+0.033 to +0.051) |
| GBM minus Google | +0.020 (-0.005 to +0.046) | +0.017 (-0.009 to +0.042) | -0.062 (-0.092 to -0.032) |
| GBM minus GBM + Google | -0.040 (-0.046 to -0.034) | -0.010 (-0.016 to -0.005) | +0.010 (+0.007 to +0.014) |
| Google minus GBM + Google | -0.060 (-0.082 to -0.038) | -0.028 (-0.047 to -0.007) | +0.072 (+0.046 to +0.100) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.8% (8.1% to 9.9%) | 17.7% (16.6% to 18.9%) | 31.6% (30.3% to 33.0%) |
| GBM | 10.2% (9.4% to 11.0%) | 19.9% (18.8% to 21.1%) | 36.5% (35.0% to 37.7%) |
| Google | 8.4% (7.6% to 9.1%) | 17.4% (16.3% to 18.4%) | 32.3% (30.8% to 33.5%) |
| GBM + Google | 10.9% (10.1% to 11.7%) | 20.2% (19.2% to 21.3%) | 37.1% (35.9% to 38.5%) |
| GBM, same formula without Google | 10.2% (9.4% to 11.0%) | 19.9% (18.8% to 21.1%) | 36.5% (35.0% to 37.7%) |
| GBM, tables only | 8.8% (8.0% to 9.7%) | 17.4% (16.2% to 18.6%) | 32.1% (30.8% to 33.6%) |
| GBM told the facts by hand | 11.9% (11.1% to 12.5%) | 22.9% (22.0% to 23.8%) | 40.2% (38.9% to 41.3%) |
| Google, tables only | 8.6% (7.8% to 9.6%) | 17.4% (16.1% to 18.5%) | 32.3% (30.8% to 33.7%) |
| Average of GBM and Google | 11.2% (10.4% to 12.0%) | 19.8% (18.8% to 21.0%) | 34.6% (33.3% to 35.9%) |
| The product's past return rate | 8.7% (8.2% to 9.3%) | 16.7% (15.9% to 17.5%) | 30.5% (29.3% to 31.6%) |
| True odds (the ceiling) | 14.7% (14.2% to 15.1%) | 26.8% (26.1% to 27.4%) | 46.4% (45.5% to 47.3%) |

## Twins: 896 pairs, 709 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 709 | All pairs, 896 | The other customer told something that is no problem with this product, 463 | The other customer told only of something that is over, and said so, 121 | The other customer told only of somebody else's problem, 125 | The other customer told nothing on the subject, 187 |
|---|---|---|---|---|---|---|
| Regression | 54.3% (50.6% to 58.0%) | 51.2% (48.0% to 54.5%) | 53.3% (48.8% to 58.1%) | 56.2% (47.3% to 65.3%) | 56.0% (47.2% to 64.8%) | 39.6% (32.6% to 47.1%) |
| GBM | 79.0% (75.8% to 82.0%) | 74.9% (72.0% to 77.7%) | 77.8% (73.8% to 81.6%) | 81.8% (74.0% to 88.4%) | 80.8% (73.0% to 88.0%) | 59.4% (52.2% to 66.3%) |
| Google | 85.8% (83.0% to 88.3%) | 85.5% (82.9% to 87.8%) | 83.8% (80.2% to 87.0%) | 90.9% (84.5% to 95.9%) | 88.0% (81.1% to 93.6%) | 84.5% (78.6% to 89.3%) |
| GBM + Google | 86.0% (83.3% to 88.4%) | 83.7% (81.1% to 86.2%) | 85.1% (81.6% to 88.1%) | 86.8% (79.6% to 92.6%) | 88.8% (82.1% to 93.6%) | 74.9% (68.2% to 80.8%) |
| GBM, same formula without Google | 79.0% (75.8% to 82.0%) | 74.9% (72.0% to 77.7%) | 77.8% (73.8% to 81.6%) | 81.8% (74.0% to 88.4%) | 80.8% (73.0% to 88.0%) | 59.4% (52.2% to 66.3%) |
| GBM, tables only | 54.3% (50.6% to 58.1%) | 50.7% (47.4% to 53.9%) | 51.6% (46.9% to 56.6%) | 61.2% (52.1% to 69.4%) | 57.6% (48.8% to 67.2%) | 36.9% (29.9% to 44.0%) |
| GBM told the facts by hand | 94.2% (92.2% to 95.9%) | 94.0% (92.2% to 95.5%) | 97.2% (95.3% to 98.5%) | 78.5% (70.4% to 85.1%) | 98.4% (94.3% to 100.0%) | 93.0% (88.5% to 96.3%) |
| Google, tables only | 55.1% (51.5% to 58.8%) | 52.5% (49.1% to 55.8%) | 52.3% (47.7% to 56.8%) | 63.6% (54.5% to 71.9%) | 57.6% (48.8% to 67.2%) | 42.2% (35.3% to 49.4%) |
| Average of GBM and Google | 87.9% (85.3% to 90.3%) | 86.9% (84.6% to 89.1%) | 86.2% (82.7% to 89.2%) | 91.7% (85.5% to 96.7%) | 90.4% (84.0% to 95.2%) | 83.4% (77.4% to 88.8%) |
| The product's past return rate | 50.0% (46.3% to 53.7%) | 50.0% (46.7% to 53.3%) | 50.0% (45.5% to 54.5%) | 50.0% (41.2% to 58.8%) | 50.0% (41.4% to 58.6%) | 50.0% (42.9% to 57.1%) |
| True odds (the ceiling) | 97.9% (96.5% to 98.9%) | 98.0% (96.9% to 98.9%) | 98.3% (96.6% to 99.4%) | 99.2% (95.5% to 100.0%) | 95.2% (89.9% to 98.4%) | 98.4% (95.4% to 100.0%) |
| Google, no photos | 82.5% (79.5% to 85.3%) | 81.7% (79.0% to 84.3%) | 80.1% (76.2% to 83.6%) | 89.3% (82.5% to 95.0%) | 84.8% (77.5% to 90.4%) | 78.6% (72.2% to 84.5%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.4% to 53.7%) | 50.1% (46.8% to 53.4%) |
| More returns refused | 49.9% (46.3% to 53.6%) | 50.0% (46.7% to 53.3%) |
| More text by the customer | 50.8% (47.2% to 54.6%) | 50.3% (47.0% to 53.6%) |
| More conversations | 49.9% (46.2% to 53.5%) | 49.8% (46.5% to 53.0%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 193 | 0.71 (0.61 to 0.79) | 0.73 (0.63 to 0.81) | 0.35 (0.19 to 0.48) | 0.73 (0.64 to 0.81) |
| Runs into something told in words only | 164 | 0.69 (0.57 to 0.79) | 0.71 (0.59 to 0.80) | 0.29 (0.12 to 0.44) | 0.70 (0.58 to 0.79) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 25 | 0.71 (0.40 to 0.88) | 0.76 (0.49 to 0.92) | 0.65 (0.34 to 0.82) | 0.81 (0.59 to 0.94) |
| Runs into something never told | 273 | 0.76 (0.69 to 0.81) | 0.76 (0.70 to 0.81) | 0.70 (0.64 to 0.76) | 0.76 (0.71 to 0.82) |
| Runs into nothing | 9,884 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 873 | 0.85 (0.82 to 0.87) | 0.85 (0.82 to 0.87) | 0.73 (0.69 to 0.76) | 0.85 (0.82 to 0.87) |
| Last contact by email | 3,692 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 2,565 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by phone | 4,093 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,757 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.76) | 0.79 (0.77 to 0.82) |
| 2 or 3 conversations | 2,791 | 0.83 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 2,969 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,833 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 2,100 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.84 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 46 | 0.68 (0.44 to 0.82) | 0.75 (0.53 to 0.87) | 0.58 (0.29 to 0.74) | 0.75 (0.53 to 0.87) |
| Never denied a return | 8,250 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,130 | 0.84 (0.82 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 16 | 0.56 (-0.01 to 0.88) | 0.71 (0.23 to 0.95) | 0.82 (0.51 to 0.98) | 0.74 (0.32 to 0.96) |
| No approved return left unsent | 8,220 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.83 to 0.84) |
| Customer for less than a year | 1,314 | 0.76 (0.74 to 0.79) | 0.77 (0.74 to 0.80) | 0.71 (0.67 to 0.74) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 9,036 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 621 | 0.70 (0.65 to 0.74) | 0.73 (0.69 to 0.77) | 0.61 (0.55 to 0.65) | 0.73 (0.69 to 0.77) |
| On sale for 3 months or more | 9,729 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 6,346 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 4,004 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 828 | 75.2% (72.1% to 78.2%) | 678 | 87.0% (84.2% to 89.3%) | 81.4% (78.3% to 84.4%) |
| told by photo only | 186 | 44.6% (37.1% to 52.1%) | 182 | 78.0% (71.5% to 83.5%) | 49.5% (42.3% to 56.6%) |
| told in words and by photo | 60 | 78.3% (66.4% to 88.3%) | 36 | 94.4% (81.9% to 100.0%) | 80.6% (65.0% to 91.7%) |
| never told | 266 | 1.9% (0.4% to 4.3%) | 0 | - | - |
| told less than 3 months ago | 74 | 68.9% (57.5% to 78.7%) | 40 | 95.0% (83.5% to 100.0%) | 80.0% (65.2% to 92.5%) |
| told 3 to 12 months ago | 241 | 72.6% (66.4% to 78.3%) | 199 | 88.9% (83.8% to 93.0%) | 71.9% (64.8% to 77.9%) |
| told 1 to 2 years ago | 237 | 70.0% (63.9% to 75.5%) | 202 | 85.2% (79.6% to 90.1%) | 80.7% (74.7% to 86.1%) |
| told more than 2 years ago | 522 | 69.2% (65.0% to 73.1%) | 455 | 83.3% (79.6% to 86.6%) | 73.2% (68.9% to 77.6%) |
| told by email | 418 | 67.5% (62.7% to 71.9%) | 361 | 84.2% (80.1% to 87.8%) | 70.9% (66.0% to 75.4%) |
| told by chat | 300 | 66.0% (60.4% to 71.2%) | 242 | 84.7% (79.6% to 88.8%) | 72.3% (66.4% to 77.7%) |
| told by phone | 356 | 76.7% (72.0% to 80.8%) | 293 | 87.7% (83.5% to 91.1%) | 81.9% (77.1% to 86.4%) |
| told no fact while being denied a return | 1,017 | 69.8% (66.9% to 72.6%) | 846 | 85.8% (83.3% to 88.3%) | 74.7% (71.7% to 77.7%) |
| told a fact while being denied a return | 57 | 75.4% (62.9% to 86.0%) | 50 | 80.0% (67.0% to 90.0%) | 78.0% (64.8% to 90.0%) |
| told no fact about a return approved but never sent | 1,057 | 70.3% (67.4% to 73.1%) | 883 | 86.0% (83.5% to 88.1%) | 74.8% (71.8% to 77.6%) |
| told a fact about a return approved but never sent (few) | 17 | 58.8% (35.2% to 83.3%) | 13 | 53.8% (23.1% to 76.9%) | 84.6% (57.8% to 100.0%) |
| 1 conversation | 175 | 74.9% (67.8% to 81.6%) | 156 | 87.8% (81.8% to 93.0%) | 80.1% (73.2% to 85.9%) |
| 2 or 3 conversations | 342 | 73.1% (68.2% to 77.9%) | 310 | 83.5% (79.0% to 87.4%) | 72.6% (67.4% to 77.2%) |
| 4 to 7 conversations | 337 | 68.5% (63.4% to 73.4%) | 279 | 86.7% (82.3% to 90.3%) | 77.8% (72.5% to 82.4%) |
| 8 or more conversations | 220 | 64.1% (57.0% to 70.8%) | 151 | 84.8% (78.2% to 90.7%) | 68.9% (61.1% to 75.7%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 83 | 8.4% (2.4% to 16.4%) | 46 | 67.4% (53.0% to 80.4%) | 87.0% (74.3% to 95.7%) | 179 | 1.1% (0.0% to 6.0%) |
| petite | 70 | 61.4% (49.5% to 73.0%) | 51 | 86.3% (74.3% to 94.1%) | 68.6% (55.0% to 80.4%) | 91 | 8.8% (3.3% to 16.5%) |
| tall | 68 | 63.2% (50.0% to 74.7%) | 44 | 79.5% (65.5% to 90.9%) | 75.0% (60.6% to 86.4%) | 58 | 1.7% (0.0% to 9.2%) |
| iphone_home | 56 | 78.6% (66.2% to 89.3%) | 50 | 86.0% (73.8% to 96.0%) | 96.0% (86.5% to 100.0%) | 89 | 1.1% (0.0% to 6.1%) |
| hates_synthetics | 51 | 74.5% (61.0% to 86.3%) | 43 | 90.7% (78.4% to 97.7%) | 86.1% (72.7% to 95.3%) | 121 | 4.1% (0.8% to 9.3%) |
| android_home | 47 | 83.0% (69.9% to 93.6%) | 42 | 92.9% (81.0% to 100.0%) | 97.6% (87.7% to 100.0%) | 64 | 0.0% (0.0% to 5.9%) |
| hates_assembly | 47 | 55.3% (40.4% to 68.6%) | 46 | 76.1% (62.1% to 87.0%) | 69.6% (55.2% to 82.6%) | 19 | 0.0% (0.0% to 16.8%) |
| wide_feet | 44 | 100.0% (91.6% to 100.0%) | 33 | 90.9% (76.4% to 100.0%) | 60.6% (43.7% to 75.8%) | 49 | 8.2% (0.0% to 19.3%) |
| wool_itch | 43 | 93.0% (81.4% to 100.0%) | 32 | 93.8% (79.8% to 100.0%) | 59.4% (40.6% to 75.0%) | 93 | 1.1% (0.0% to 5.9%) |
| no_apps | 38 | 94.7% (82.7% to 100.0%) | 38 | 100.0% (90.8% to 100.0%) | 97.4% (86.5% to 100.0%) | 26 | 3.9% (0.0% to 18.9%) |
| tiny_counter | 36 | 58.3% (41.7% to 75.0%) | 34 | 73.5% (56.9% to 88.2%) | 67.7% (50.0% to 82.3%) | 39 | 2.6% (0.0% to 13.2%) |
| between_sizes | 31 | 64.5% (46.9% to 80.7%) | 27 | 74.1% (55.3% to 88.9%) | 74.1% (55.3% to 88.9%) | 92 | 12.0% (5.4% to 20.8%) |
| partner_vetoes | 31 | 29.0% (14.7% to 46.8%) | 22 | 90.9% (72.2% to 100.0%) | 77.3% (56.6% to 95.5%) | 66 | 0.0% (0.0% to 6.3%) |
| vegan | 30 | 93.3% (78.7% to 100.0%) | 19 | 100.0% (83.2% to 100.0%) | 100.0% (83.2% to 100.0%) | 51 | 7.8% (1.9% to 18.5%) |
| small_hands (few) | 27 | 77.8% (59.2% to 92.6%) | 26 | 88.5% (71.0% to 100.0%) | 61.5% (42.3% to 80.8%) | 12 | 0.0% (0.0% to 24.2%) |
| low_sugar (few) | 26 | 88.5% (71.0% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 71.4% (50.0% to 90.5%) | 27 | 0.0% (0.0% to 13.8%) |
| sleeps_hot (few) | 26 | 96.2% (81.1% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 75.0% (54.2% to 91.7%) | 15 | 6.7% (0.0% to 29.8%) |
| helps_parent (few) | 25 | 12.0% (0.0% to 30.0%) | 23 | 56.5% (36.8% to 74.4%) | 56.5% (34.8% to 74.4%) | 52 | 1.9% (0.0% to 10.1%) |
| induction_hob (few) | 25 | 100.0% (86.7% to 100.0%) | 24 | 100.0% (86.2% to 100.0%) | 62.5% (41.7% to 83.3%) | 34 | 0.0% (0.0% to 10.4%) |
| no_drilling (few) | 25 | 100.0% (86.7% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 78.3% (58.1% to 95.7%) | 26 | 0.0% (0.0% to 12.9%) |
| fragrance_sensitive (few) | 22 | 95.5% (78.2% to 100.0%) | 18 | 100.0% (82.4% to 100.0%) | 61.1% (38.6% to 83.3%) | 23 | 0.0% (0.0% to 16.1%) |
| no_outdoor_space (few) | 18 | 100.0% (82.4% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 23 | 0.0% (0.0% to 14.3%) |
| no_plastic_food (few) | 18 | 100.0% (82.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 88.2% (65.7% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| back_injury (few) | 17 | 88.2% (65.7% to 100.0%) | 16 | 81.2% (57.0% to 100.0%) | 56.2% (31.2% to 76.9%) | 23 | 8.7% (0.0% to 26.9%) |
| big_dog (few) | 17 | 88.2% (65.7% to 100.0%) | 16 | 75.0% (50.5% to 93.8%) | 68.8% (43.8% to 87.5%) | 19 | 0.0% (0.0% to 18.4%) |
| nickel_allergy (few) | 17 | 94.1% (73.0% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (30.1% to 80.0%) | 13 | 0.0% (0.0% to 22.8%) |
| heavy_chewer (few) | 15 | 73.3% (48.0% to 93.3%) | 15 | 86.7% (62.1% to 100.0%) | 60.0% (33.3% to 86.7%) | 22 | 4.5% (0.0% to 21.8%) |
| low_vision (few) | 15 | 73.3% (48.0% to 93.3%) | 14 | 78.6% (52.4% to 100.0%) | 57.1% (28.6% to 85.7%) | 21 | 0.0% (0.0% to 16.1%) |
| picky_cat (few) | 15 | 46.7% (20.0% to 73.3%) | 14 | 78.6% (52.4% to 100.0%) | 85.7% (60.1% to 100.0%) | 17 | 11.8% (0.0% to 35.2%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 21 | 0.0% (0.0% to 15.5%) |
| old_wiring (few) | 13 | 38.5% (15.4% to 64.5%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 15 | 13.3% (0.0% to 37.9%) |
| small_apartment (few) | 13 | 76.9% (49.7% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 91.7% (64.6% to 100.0%) | 26 | 3.9% (0.0% to 18.9%) |
| narrow_feet (few) | 12 | 75.0% (46.8% to 100.0%) | 12 | 83.3% (55.2% to 100.0%) | 50.0% (25.0% to 75.0%) | 26 | 3.9% (0.0% to 18.9%) |
| one_event (few) | 12 | 16.7% (0.0% to 44.8%) | 12 | 75.0% (46.8% to 100.0%) | 41.7% (16.7% to 75.0%) | 27 | 0.0% (0.0% to 13.8%) |
| noise_sensitive (few) | 9 | 77.8% | 8 | 87.5% | 62.5% | 17 | 0.0% (0.0% to 19.4%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 9 | 11.1% |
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
| everyday | 9,824 | 178 | 0.940 (0.919 to 0.958) | 58.4% (50.5% to 65.9%) | 1.0% (0.8% to 1.3%) |
| twins | 1,793 | 896 | 0.931 (0.919 to 0.942) | 72.4% (69.3% to 75.3%) | 2.8% (1.8% to 4.1%) |

### What the photos add

Everyday orders with a photo in view, 4,004: ranking score 0.763 (0.746 to 0.779) with photos, 0.773 (0.757 to 0.788) without, difference -0.010 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 678 | 87.0% (84.3% to 89.4%) | 87.0% (84.3% to 89.4%) | +0.0 (-0.8 to +0.8) |
| told by photo only | 182 | 78.0% (71.5% to 83.5%) | 59.3% (52.1% to 66.5%) | +18.7 (+12.2 to +25.0) |
| told in words and by photo | 36 | 94.4% (81.9% to 100.0%) | 94.4% (81.9% to 100.0%) | +0.0 (-11.3 to +11.3) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 246 | 187 | +0.01 (-0.08 to +0.11) | -0.00 (-0.08 to +0.09) | -0.04 (-0.12 to +0.06) |
| twins, over or somebody else's, against all others | 246 | 650 | -0.08 (-0.16 to +0.01) | -0.07 (-0.13 to -0.01) | -0.10 (-0.16 to -0.04) |
| twins, over | 121 | 187 | -0.01 (-0.14 to +0.10) | +0.04 (-0.06 to +0.13) | -0.04 (-0.13 to +0.05) |
| twins, somebody else's | 125 | 187 | +0.03 (-0.09 to +0.15) | -0.04 (-0.14 to +0.07) | -0.04 (-0.15 to +0.07) |
| twins, no problem with this product | 463 | 187 | +0.12 (+0.02 to +0.21) | +0.10 (+0.01 to +0.18) | +0.09 (+0.00 to +0.17) |
| everyday, any | 809 | 8571 | +0.08 (+0.03 to +0.13) | +0.03 (-0.01 to +0.07) | +0.04 (-0.00 to +0.08) |
| everyday, over | 31 | 8571 | +0.17 (-0.06 to +0.41) | +0.24 (+0.09 to +0.42) | +0.19 (+0.07 to +0.33) |
| everyday, no problem with this product | 782 | 8571 | +0.08 (+0.03 to +0.14) | +0.03 (-0.01 to +0.07) | +0.03 (-0.01 to +0.08) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 12,144 | 0 | 0 | 84,737,325 | 5,319 | 41,510 | 0.63 |
| test | tables | 12,147 | 0 | 0 | 50,737,671 | 3,312 | 25,240 | 0.48 |
| test | no_photos | 4,718 | 0 | 0 | 43,057,041 | 7,856 | 39,870 | 0.58 |
| past | messy | 6,254 | 0 | 0 | 26,565,274 | 3,212 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K92XX2DGYRB | Petite Wrap Dress, 3/4 Sleeve | 38% | 45% | 45% | 43% | 39% | yes |
| Twins: told by photo only | KHVEFHVE8H8 | Women's Faux Leather Biker Jacket | 22% | 19% | 31% | 20% | 54% | no |
| Twins: told something that is no problem with this product | KZMWHS67HMC | Women's Tall Bootcut Jeans | 26% | 23% | 20% | 21% | 10% | no |
| Twins: told only old news or somebody else's problem | KTV9VXQK3B3 | Electric Standing Desk, 55 x 28 in | 13% | 12% | 15% | 12% | 4% | no |
| Twins: told nothing on the subject | KQTN2Q2F4B7 | Women's Running Shoes, Narrow Width | 25% | 23% | 15% | 21% | 6% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 33% | 70% | yes |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 25% | 31% | yes |
| Everyday: runs into something never told | K6B87P5HHHX | Women's Pleated Midi Skirt, Elastic Waist | 23% | 25% | 26% | 24% | 61% | no |
| Everyday: a false lead | KZQMV6XTAYY | Women's Half-Zip Fleece Pullover | 24% | 19% | 13% | 17% | 24% | no |
| Everyday: runs into nothing and came back | KDC2TBBWG7C | Espresso Machine, 15 Bar, Milk Frother | 24% | 18% | 20% | 17% | 15% | yes |
| Everyday: runs into nothing and was kept | K2Y4K7WA5GS | Building Bricks Bucket, 600 Pieces | 12% | 10% | 11% | 10% | 10% | no |
| All test orders: the customer told a fact while being denied a return | KBW3CM79J4V | World Spice Collection, 20 Jars | 5% | 3% | 26% | 4% | 2% | no |
