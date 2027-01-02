# Report: live-test

> **PROVISIONAL: 14,760 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 7,564 of 9,410 past orders.**

Made 2027-01-02 00:35 UTC from 14,760 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.088 to -0.075), n = 12,568 of 4,201 customers<br>What M1 can show is limited: 245 of these orders (1.9% (1.7% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.011 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.089 to -0.075), n = 12,568 of 4,201 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to -0.000), n = 12,568 of 4,201 customers<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.003). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.028 to -0.020), n = 12,568 of 4,201 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.7% (83.2% to 87.9%), n = 869<br>Google minus GBM, hard twins: right twins +8.3 (+5.2 to +11.4) points, n = 869<br>Hard pairs whose other customer told of something harmless here, 555: Google 83.8% (80.5% to 86.7%), GBM 75.0% (71.2% to 78.6%).<br>Hard pairs whose other customer told of something over, and said so, 153: Google 90.8% (85.2% to 95.4%), GBM 81.7% (74.8% to 87.6%).<br>Of these, an agent answered that it does not stand in the way, 78: Google 88.5% (79.5% to 94.9%), GBM 74.4% (63.7% to 83.3%).<br>Of these, an agent did not answer that it does not stand in the way, 75: Google 93.3% (85.3% to 98.7%), GBM 89.3% (80.3% to 96.0%).<br>Hard pairs whose other customer told of somebody else's problem, 161: Google 87.6% (81.6% to 92.5%), GBM 82.0% (75.3% to 87.6%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.1 to 3.6) points, n = 12,568 of 4,201 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.1 to +3.6) points, n = 12,568 of 4,201 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 77.4% (70.0% to 83.6%), n = 146<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 59.6% (51.4% to 67.8%), n = 146<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.8 (+11.0 to +25.3) points, n = 146<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 146 pairs: 77.4% (70.0% to 83.6%) with photos, 59.6% (51.4% to 67.8%) without. The photos move Google from the wrong customer to the right one in 28 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 102 pairs remain without the 44 in which a customer's words describe another view than the picture: 77.5% (68.4% to 85.3%) with photos, 57.8% (48.0% to 67.0%) without. The photos move Google from the wrong customer to the right one in 21 pairs and from the right one to the wrong one in 1.<br>All 159 hard pairs told by photo only: 78.0% (70.9% to 84.3%) with photos, 59.8% (52.0% to 67.3%) without. The photos move Google from the wrong customer to the right one in 31 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.1% (46.3% to 61.7%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.021 (-0.063 to 0.107), n = 227 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 12,568 of 4,201 customers<br>The gain is too small to matter. |

## Everyday orders: 12,568, of 4,201 customers

Orders of one customer are alike, so they tell as much as 6,899 independent orders would about the true odds, and as 11,110 about what came back.

13.9% (13.2% to 14.5%) came back. Saying that of every order would give a log loss of 0.403 (0.391 to 0.414).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.822 to 0.837) | 0.745 (0.732 to 0.757) | 0.355 (0.344 to 0.365) | 0.4 (0.2 to 0.6) | +0.4 (+0.1 to +0.6) |
| GBM | 0.839 (0.831 to 0.846) | 0.749 (0.737 to 0.762) | 0.353 (0.343 to 0.363) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google | 0.757 (0.747 to 0.766) | 0.724 (0.710 to 0.737) | 0.372 (0.362 to 0.383) | 3.4 (3.1 to 3.6) | +3.4 (+3.1 to +3.6) |
| GBM + Google | 0.838 (0.830 to 0.845) | 0.749 (0.737 to 0.762) | 0.353 (0.343 to 0.363) | 0.5 (0.4 to 0.8) | +0.0 (-0.2 to +0.3) |
| GBM, same formula without Google | 0.839 (0.831 to 0.846) | 0.749 (0.737 to 0.762) | 0.353 (0.343 to 0.364) | 0.4 (0.3 to 0.7) | +0.0 (-0.2 to +0.3) |
| GBM, tables only | 0.839 (0.831 to 0.846) | 0.747 (0.735 to 0.760) | 0.354 (0.344 to 0.364) | 0.4 (0.3 to 0.7) | +0.3 (+0.1 to +0.6) |
| GBM told the facts by hand | 0.840 (0.833 to 0.848) | 0.752 (0.740 to 0.764) | 0.351 (0.341 to 0.362) | 0.4 (0.3 to 0.7) | +0.2 (+0.0 to +0.5) |
| Google, tables only | 0.781 (0.772 to 0.790) | 0.727 (0.714 to 0.740) | 0.364 (0.353 to 0.375) | 1.2 (1.0 to 1.4) | +1.1 (+0.9 to +1.4) |
| Average of GBM and Google | 0.814 (0.805 to 0.822) | 0.741 (0.729 to 0.754) | 0.358 (0.348 to 0.368) | 1.8 (1.6 to 2.1) | +1.8 (+1.6 to +2.1) |
| The product's past return rate | 0.767 (0.758 to 0.777) | 0.721 (0.708 to 0.733) | 0.365 (0.354 to 0.376) | 0.3 (0.2 to 0.6) | +0.1 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.799 to 0.822) | 0.313 (0.302 to 0.323) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.011 to -0.006) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.067 to +0.080) | +0.021 (+0.014 to +0.027) | -0.017 (-0.021 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.010 to -0.005) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.082 (+0.075 to +0.088) | +0.025 (+0.019 to +0.031) | -0.019 (-0.023 to -0.016) |
| GBM minus GBM + Google | +0.001 (+0.000 to +0.002) | -0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.081 (-0.087 to -0.075) | -0.025 (-0.031 to -0.020) | +0.019 (+0.016 to +0.022) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.2% to 16.5%) | 28.2% (27.4% to 29.0%) | 46.6% (45.7% to 47.4%) |
| GBM | 16.5% (15.9% to 17.2%) | 28.7% (27.9% to 29.5%) | 47.4% (46.5% to 48.3%) |
| Google | 14.4% (13.7% to 15.0%) | 26.0% (25.2% to 26.9%) | 43.9% (42.9% to 44.8%) |
| GBM + Google | 16.7% (16.0% to 17.3%) | 28.8% (28.0% to 29.6%) | 47.5% (46.6% to 48.4%) |
| GBM, same formula without Google | 16.5% (15.9% to 17.2%) | 28.7% (27.9% to 29.5%) | 47.4% (46.5% to 48.3%) |
| GBM, tables only | 16.2% (15.5% to 16.8%) | 28.4% (27.6% to 29.2%) | 46.9% (46.0% to 47.8%) |
| GBM told the facts by hand | 17.0% (16.3% to 17.6%) | 29.0% (28.2% to 29.8%) | 47.6% (46.8% to 48.5%) |
| Google, tables only | 14.9% (14.3% to 15.6%) | 26.6% (25.7% to 27.3%) | 44.5% (43.5% to 45.4%) |
| Average of GBM and Google | 16.0% (15.4% to 16.7%) | 27.8% (27.1% to 28.6%) | 46.2% (45.4% to 47.1%) |
| The product's past return rate | 13.0% (12.5% to 13.7%) | 24.3% (23.5% to 25.1%) | 42.9% (42.0% to 43.9%) |
| True odds (the ceiling) | 25.0% (24.6% to 25.5%) | 39.0% (38.4% to 39.6%) | 56.5% (55.9% to 57.2%) |

## Twin orders: 2,192, of 2,192 customers

25.5% (23.8% to 27.1%) came back. Saying that of every order would give a log loss of 0.567 (0.549 to 0.585).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.536 (0.509 to 0.560) | 0.642 (0.618 to 0.666) | 0.576 (0.546 to 0.606) | 8.7 (8.3 to 9.2) | -8.6 (-9.0 to -8.2) |
| GBM | 0.668 (0.647 to 0.688) | 0.684 (0.660 to 0.708) | 0.543 (0.516 to 0.570) | 6.9 (6.4 to 7.3) | -6.9 (-7.3 to -6.4) |
| Google | 0.657 (0.636 to 0.678) | 0.669 (0.645 to 0.693) | 0.603 (0.579 to 0.626) | 8.7 (8.1 to 9.7) | +8.4 (+7.6 to +9.4) |
| GBM + Google | 0.711 (0.692 to 0.729) | 0.697 (0.673 to 0.721) | 0.533 (0.506 to 0.558) | 6.1 (5.6 to 6.5) | -6.1 (-6.5 to -5.6) |
| GBM, same formula without Google | 0.668 (0.647 to 0.688) | 0.684 (0.660 to 0.708) | 0.545 (0.517 to 0.572) | 7.2 (6.8 to 7.6) | -7.2 (-7.6 to -6.8) |
| GBM, tables only | 0.541 (0.515 to 0.565) | 0.639 (0.615 to 0.663) | 0.579 (0.548 to 0.609) | 8.9 (8.5 to 9.4) | -8.9 (-9.3 to -8.5) |
| GBM told the facts by hand | 0.794 (0.779 to 0.809) | 0.726 (0.703 to 0.749) | 0.505 (0.484 to 0.528) | 1.7 (1.3 to 2.2) | -1.7 (-2.1 to -1.3) |
| Google, tables only | 0.523 (0.495 to 0.549) | 0.632 (0.606 to 0.657) | 0.580 (0.549 to 0.609) | 7.6 (7.1 to 8.2) | -6.9 (-7.4 to -6.4) |
| Average of GBM and Google | 0.708 (0.689 to 0.727) | 0.688 (0.664 to 0.712) | 0.527 (0.505 to 0.547) | 2.9 (2.4 to 3.5) | +0.8 (+0.2 to +1.4) |
| The product's past return rate | 0.490 (0.463 to 0.515) | 0.624 (0.600 to 0.648) | 0.585 (0.553 to 0.614) | 9.0 (8.6 to 9.5) | -9.0 (-9.5 to -8.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.785 (0.764 to 0.806) | 0.465 (0.443 to 0.487) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.133 (-0.147 to -0.120) | -0.041 (-0.053 to -0.030) | +0.033 (+0.026 to +0.039) |
| Regression minus Google | -0.121 (-0.151 to -0.094) | -0.027 (-0.053 to -0.001) | -0.026 (-0.056 to +0.001) |
| Regression minus GBM + Google | -0.176 (-0.191 to -0.161) | -0.054 (-0.068 to -0.041) | +0.043 (+0.035 to +0.051) |
| GBM minus Google | +0.011 (-0.013 to +0.036) | +0.014 (-0.007 to +0.037) | -0.059 (-0.085 to -0.035) |
| GBM minus GBM + Google | -0.043 (-0.048 to -0.038) | -0.013 (-0.018 to -0.008) | +0.011 (+0.008 to +0.014) |
| Google minus GBM + Google | -0.054 (-0.076 to -0.033) | -0.027 (-0.046 to -0.009) | +0.070 (+0.047 to +0.094) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.5% (7.9% to 9.6%) | 17.6% (16.4% to 18.5%) | 31.4% (30.2% to 32.6%) |
| GBM | 10.1% (9.4% to 10.8%) | 19.6% (18.5% to 20.6%) | 35.7% (34.4% to 36.9%) |
| Google | 8.4% (7.7% to 9.1%) | 17.2% (16.1% to 17.9%) | 32.0% (30.8% to 33.3%) |
| GBM + Google | 10.7% (9.9% to 11.4%) | 20.0% (19.0% to 21.0%) | 36.6% (35.4% to 37.8%) |
| GBM, same formula without Google | 10.1% (9.4% to 10.8%) | 19.6% (18.5% to 20.6%) | 35.7% (34.4% to 36.9%) |
| GBM, tables only | 8.7% (7.9% to 9.4%) | 17.1% (16.1% to 18.2%) | 31.8% (30.5% to 33.1%) |
| GBM told the facts by hand | 11.9% (11.3% to 12.5%) | 22.6% (21.7% to 23.5%) | 39.7% (38.6% to 40.7%) |
| Google, tables only | 8.4% (7.7% to 9.3%) | 16.7% (15.7% to 17.9%) | 31.7% (30.4% to 33.0%) |
| Average of GBM and Google | 10.9% (10.2% to 11.6%) | 19.6% (18.6% to 20.6%) | 34.2% (33.0% to 35.4%) |
| The product's past return rate | 8.6% (8.2% to 9.2%) | 16.6% (15.9% to 17.3%) | 30.1% (29.2% to 31.2%) |
| True odds (the ceiling) | 14.6% (14.3% to 15.0%) | 26.6% (26.0% to 27.3%) | 46.2% (45.3% to 47.0%) |

## Twins: 1,096 pairs, 869 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 869 | All pairs, 1,096 | The other customer told something that is no problem with this product, 555 | The other customer told only of something that is over, and said so, 153 | The other customer told only of somebody else's problem, 161 | The other customer told nothing on the subject, 227 |
|---|---|---|---|---|---|---|
| Regression | 52.9% (49.6% to 56.2%) | 50.5% (47.6% to 53.5%) | 51.0% (46.7% to 55.1%) | 54.9% (47.0% to 62.7%) | 57.8% (50.0% to 65.1%) | 41.4% (35.2% to 47.9%) |
| GBM | 77.5% (74.6% to 80.2%) | 74.2% (71.5% to 76.7%) | 75.0% (71.2% to 78.6%) | 81.7% (74.8% to 88.2%) | 82.0% (75.3% to 87.2%) | 61.7% (55.2% to 67.8%) |
| Google | 85.7% (83.2% to 87.9%) | 85.6% (83.4% to 87.6%) | 83.8% (80.4% to 86.9%) | 90.8% (85.2% to 95.4%) | 87.6% (81.6% to 92.5%) | 85.0% (79.8% to 89.4%) |
| GBM + Google | 85.3% (82.7% to 87.5%) | 83.6% (81.2% to 85.7%) | 83.6% (80.3% to 86.9%) | 86.9% (80.7% to 92.2%) | 89.4% (83.7% to 93.8%) | 77.1% (71.2% to 82.4%) |
| GBM, same formula without Google | 77.5% (74.6% to 80.2%) | 74.2% (71.5% to 76.7%) | 75.0% (71.2% to 78.6%) | 81.7% (74.8% to 88.2%) | 82.0% (75.3% to 87.2%) | 61.7% (55.2% to 67.8%) |
| GBM, tables only | 53.3% (50.0% to 56.6%) | 50.2% (47.2% to 53.1%) | 49.9% (45.8% to 54.1%) | 58.2% (50.2% to 66.0%) | 60.2% (52.5% to 67.7%) | 38.3% (32.2% to 44.8%) |
| GBM told the facts by hand | 93.7% (91.8% to 95.3%) | 93.8% (92.2% to 95.3%) | 96.8% (94.9% to 98.0%) | 77.8% (70.6% to 85.0%) | 98.1% (94.7% to 100.0%) | 94.3% (90.5% to 96.9%) |
| Google, tables only | 53.6% (50.3% to 56.9%) | 51.5% (48.6% to 54.6%) | 49.9% (45.6% to 54.2%) | 62.1% (54.2% to 70.0%) | 58.4% (50.7% to 66.5%) | 43.6% (37.3% to 50.2%) |
| Average of GBM and Google | 87.7% (85.3% to 89.9%) | 87.0% (84.8% to 88.9%) | 85.8% (82.6% to 88.6%) | 91.5% (86.0% to 95.4%) | 90.7% (85.2% to 95.0%) | 84.1% (78.8% to 88.5%) |
| The product's past return rate | 50.0% (46.7% to 53.3%) | 50.0% (47.0% to 52.9%) | 50.0% (45.9% to 54.1%) | 50.0% (42.2% to 57.8%) | 50.0% (42.4% to 57.6%) | 50.0% (43.5% to 56.5%) |
| True odds (the ceiling) | 98.0% (96.9% to 98.9%) | 98.2% (97.2% to 98.9%) | 98.4% (97.0% to 99.3%) | 99.4% (96.4% to 100.0%) | 95.7% (91.3% to 98.1%) | 98.7% (96.2% to 100.0%) |
| Google, no photos | 82.3% (79.6% to 84.8%) | 81.6% (79.2% to 83.9%) | 79.6% (76.1% to 82.9%) | 89.5% (83.7% to 94.1%) | 84.5% (78.1% to 90.1%) | 78.8% (73.1% to 83.7%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.8% to 53.4%) | 50.1% (47.2% to 53.1%) |
| More returns refused | 49.9% (46.6% to 53.3%) | 50.0% (47.1% to 53.0%) |
| More text by the customer | 50.3% (46.9% to 53.7%) | 50.2% (47.2% to 53.2%) |
| More conversations | 49.3% (46.0% to 52.6%) | 49.2% (46.3% to 52.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 245 | 0.68 (0.59 to 0.76) | 0.71 (0.61 to 0.78) | 0.34 (0.21 to 0.46) | 0.72 (0.63 to 0.79) |
| Runs into something told in words only | 200 | 0.68 (0.57 to 0.77) | 0.69 (0.58 to 0.77) | 0.30 (0.16 to 0.44) | 0.70 (0.59 to 0.78) |
| Runs into something told by photo only (few) | 9 | 0.58 | 0.63 | 0.03 | 0.53 |
| Runs into something told in words and by photo (few) | 36 | 0.66 (0.40 to 0.83) | 0.72 (0.51 to 0.86) | 0.52 (0.28 to 0.70) | 0.73 (0.53 to 0.87) |
| Runs into something never told | 316 | 0.76 (0.69 to 0.81) | 0.76 (0.70 to 0.81) | 0.69 (0.61 to 0.76) | 0.76 (0.70 to 0.81) |
| Runs into nothing | 12,007 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 1,050 | 0.85 (0.83 to 0.88) | 0.86 (0.83 to 0.88) | 0.73 (0.69 to 0.76) | 0.85 (0.83 to 0.87) |
| Last contact by email | 4,460 | 0.83 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 3,111 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by phone | 4,997 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.86) |
| 1 conversation | 2,148 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.71 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 3,385 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,626 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 3,409 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.76 to 0.79) | 0.87 (0.86 to 0.88) |
| Was denied a return before | 2,526 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.74 (0.72 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return | 53 | 0.67 (0.44 to 0.80) | 0.77 (0.57 to 0.87) | 0.58 (0.34 to 0.74) | 0.77 (0.57 to 0.88) |
| Never denied a return | 10,042 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.84) |
| Had an approved return that was never sent | 2,576 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.87) | 0.78 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 23 | 0.73 (0.30 to 0.92) | 0.82 (0.49 to 0.95) | 0.84 (0.56 to 0.96) | 0.83 (0.51 to 0.96) |
| No approved return left unsent | 9,992 | 0.83 (0.82 to 0.84) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 1,610 | 0.77 (0.74 to 0.79) | 0.77 (0.74 to 0.80) | 0.72 (0.69 to 0.74) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 10,958 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 776 | 0.69 (0.65 to 0.73) | 0.72 (0.68 to 0.76) | 0.60 (0.55 to 0.65) | 0.72 (0.67 to 0.75) |
| On sale for 3 months or more | 11,792 | 0.84 (0.83 to 0.84) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 7,720 | 0.82 (0.81 to 0.83) | 0.83 (0.81 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.81 to 0.83) |
| At least one photo | 4,848 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.77 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 1,016 | 74.6% (71.7% to 77.3%) | 833 | 87.4% (84.9% to 89.5%) | 81.0% (78.1% to 83.5%) |
| told by photo only | 229 | 45.4% (38.9% to 52.0%) | 221 | 76.9% (70.9% to 82.4%) | 47.1% (40.6% to 54.3%) |
| told in words and by photo | 77 | 81.8% (71.8% to 89.7%) | 42 | 95.2% (84.2% to 100.0%) | 81.0% (66.7% to 92.9%) |
| never told | 308 | 1.6% (0.3% to 3.7%) | 0 | - | - |
| told less than 3 months ago | 93 | 65.6% (55.5% to 75.2%) | 50 | 92.0% (81.2% to 98.0%) | 76.0% (62.6% to 88.0%) |
| told 3 to 12 months ago | 299 | 71.6% (65.8% to 77.2%) | 246 | 89.0% (84.5% to 92.7%) | 73.2% (67.3% to 78.9%) |
| told 1 to 2 years ago | 287 | 70.0% (64.5% to 75.1%) | 243 | 85.2% (80.2% to 89.3%) | 78.2% (72.6% to 83.5%) |
| told more than 2 years ago | 643 | 69.8% (66.0% to 73.3%) | 557 | 83.7% (80.4% to 86.7%) | 72.7% (68.9% to 76.3%) |
| told by email | 528 | 67.8% (63.6% to 71.7%) | 449 | 85.1% (81.5% to 88.2%) | 70.6% (66.2% to 75.1%) |
| told by chat | 357 | 66.1% (60.9% to 71.1%) | 289 | 84.1% (79.4% to 88.2%) | 70.9% (65.5% to 76.1%) |
| told by phone | 437 | 75.7% (71.4% to 80.0%) | 358 | 87.4% (83.6% to 90.8%) | 81.3% (76.9% to 85.0%) |
| told no fact while being denied a return | 1,256 | 69.7% (67.0% to 72.2%) | 1,040 | 85.9% (83.6% to 87.9%) | 74.0% (71.3% to 76.6%) |
| told a fact while being denied a return | 66 | 75.8% (64.1% to 86.4%) | 56 | 80.4% (68.2% to 91.1%) | 76.8% (64.2% to 87.5%) |
| told no fact about a return approved but never sent | 1,300 | 70.1% (67.5% to 72.6%) | 1,080 | 86.0% (83.8% to 88.1%) | 74.1% (71.4% to 76.6%) |
| told a fact about a return approved but never sent (few) | 22 | 63.6% (42.4% to 82.6%) | 16 | 56.2% (31.2% to 81.2%) | 81.2% (57.0% to 100.0%) |
| 1 conversation | 209 | 76.6% (70.3% to 82.2%) | 189 | 88.9% (83.6% to 93.1%) | 81.5% (75.1% to 86.8%) |
| 2 or 3 conversations | 428 | 72.2% (67.7% to 76.5%) | 383 | 83.5% (79.5% to 87.5%) | 72.9% (68.2% to 77.3%) |
| 4 to 7 conversations | 414 | 68.1% (63.4% to 72.6%) | 343 | 86.9% (82.9% to 90.4%) | 75.8% (71.0% to 80.2%) |
| 8 or more conversations | 271 | 64.2% (58.0% to 70.0%) | 181 | 84.0% (77.9% to 88.9%) | 66.3% (58.6% to 73.5%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 103 | 7.8% (2.9% to 14.6%) | 54 | 64.8% (51.5% to 77.8%) | 83.3% (71.3% to 92.6%) | 206 | 1.0% (0.0% to 5.3%) |
| tall | 85 | 62.4% (51.1% to 72.6%) | 53 | 81.1% (68.6% to 90.6%) | 73.6% (60.4% to 84.9%) | 69 | 2.9% (0.0% to 10.0%) |
| petite | 82 | 64.6% (53.6% to 75.0%) | 59 | 84.8% (73.5% to 93.2%) | 66.1% (53.4% to 78.0%) | 115 | 7.8% (3.4% to 14.3%) |
| iphone_home | 68 | 79.4% (68.4% to 88.2%) | 60 | 88.3% (77.8% to 95.0%) | 96.7% (88.6% to 100.0%) | 112 | 0.9% (0.0% to 4.9%) |
| android_home | 61 | 85.2% (74.3% to 93.4%) | 55 | 94.5% (85.2% to 100.0%) | 98.2% (90.4% to 100.0%) | 74 | 0.0% (0.0% to 5.1%) |
| hates_assembly | 61 | 52.5% (40.2% to 65.6%) | 59 | 72.9% (60.4% to 83.0%) | 66.1% (53.4% to 78.0%) | 25 | 0.0% (0.0% to 13.3%) |
| hates_synthetics | 58 | 75.9% (63.5% to 85.0%) | 48 | 89.6% (77.8% to 97.9%) | 85.4% (72.8% to 95.8%) | 143 | 3.5% (0.7% to 7.9%) |
| wool_itch | 52 | 94.2% (84.4% to 100.0%) | 37 | 94.6% (82.3% to 100.0%) | 54.0% (37.8% to 70.3%) | 106 | 1.9% (0.0% to 6.6%) |
| wide_feet | 50 | 100.0% (92.4% to 100.0%) | 37 | 91.9% (78.7% to 100.0%) | 59.5% (43.2% to 75.7%) | 56 | 10.7% (3.5% to 21.5%) |
| no_apps | 49 | 93.9% (83.5% to 100.0%) | 49 | 98.0% (89.3% to 100.0%) | 98.0% (89.3% to 100.0%) | 36 | 2.8% (0.0% to 14.2%) |
| tiny_counter | 45 | 62.2% (47.6% to 75.6%) | 43 | 76.7% (62.3% to 88.4%) | 65.1% (50.2% to 79.1%) | 52 | 1.9% (0.0% to 10.1%) |
| partner_vetoes | 44 | 20.4% (9.1% to 34.8%) | 31 | 90.3% (75.1% to 100.0%) | 80.7% (63.7% to 93.5%) | 87 | 0.0% (0.0% to 5.0%) |
| vegan | 37 | 94.6% (82.3% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 62 | 6.5% (1.5% to 15.4%) |
| helps_parent | 36 | 8.3% (0.0% to 21.8%) | 34 | 58.8% (41.2% to 73.6%) | 55.9% (38.2% to 71.1%) | 61 | 1.6% (0.0% to 8.7%) |
| between_sizes | 35 | 65.7% (49.1% to 82.9%) | 31 | 71.0% (53.4% to 87.1%) | 71.0% (53.4% to 84.0%) | 105 | 12.4% (5.9% to 21.2%) |
| induction_hob | 34 | 100.0% (89.8% to 100.0%) | 33 | 100.0% (89.6% to 100.0%) | 63.6% (45.5% to 78.8%) | 47 | 2.1% (0.0% to 11.1%) |
| no_drilling | 33 | 100.0% (89.6% to 100.0%) | 31 | 96.8% (83.8% to 100.0%) | 77.4% (60.2% to 90.3%) | 44 | 0.0% (0.0% to 8.0%) |
| sleeps_hot | 33 | 97.0% (84.7% to 100.0%) | 31 | 93.5% (79.3% to 100.0%) | 77.4% (60.2% to 93.5%) | 23 | 8.7% (0.0% to 26.8%) |
| small_hands | 31 | 77.4% (60.2% to 90.3%) | 30 | 86.7% (70.3% to 96.7%) | 60.0% (40.0% to 76.7%) | 12 | 0.0% (0.0% to 24.2%) |
| low_sugar | 30 | 90.0% (74.4% to 100.0%) | 24 | 100.0% (86.2% to 100.0%) | 70.8% (50.8% to 87.5%) | 31 | 0.0% (0.0% to 12.9%) |
| fragrance_sensitive (few) | 26 | 96.2% (81.1% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 66.7% (42.9% to 85.7%) | 29 | 0.0% (0.0% to 13.3%) |
| big_dog (few) | 24 | 91.7% (74.1% to 100.0%) | 20 | 80.0% (58.4% to 95.0%) | 65.0% (43.3% to 85.0%) | 23 | 0.0% (0.0% to 16.1%) |
| back_injury (few) | 22 | 90.9% (72.2% to 100.0%) | 21 | 85.7% (65.4% to 100.0%) | 47.6% (28.3% to 67.6%) | 31 | 9.7% (0.0% to 25.0%) |
| no_outdoor_space (few) | 22 | 100.0% (85.1% to 100.0%) | 18 | 94.4% (74.2% to 100.0%) | 83.3% (60.8% to 100.0%) | 31 | 0.0% (0.0% to 11.0%) |
| no_plastic_food (few) | 22 | 100.0% (85.1% to 100.0%) | 21 | 90.5% (71.1% to 100.0%) | 90.5% (71.1% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| picky_cat (few) | 21 | 47.6% (28.3% to 67.6%) | 20 | 80.0% (58.4% to 95.0%) | 85.0% (64.0% to 100.0%) | 18 | 11.1% (0.0% to 33.5%) |
| heavy_chewer (few) | 19 | 79.0% (56.7% to 94.7%) | 19 | 89.5% (68.6% to 100.0%) | 63.2% (36.8% to 84.2%) | 24 | 4.2% (0.0% to 20.2%) |
| nickel_allergy (few) | 19 | 94.7% (75.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 58.8% (35.3% to 82.3%) | 14 | 0.0% (0.0% to 21.5%) |
| low_vision (few) | 16 | 75.0% (50.0% to 93.8%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 22 | 0.0% (0.0% to 15.5%) |
| narrow_feet (few) | 16 | 81.2% (56.2% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (26.7% to 80.0%) | 29 | 3.5% (0.0% to 17.2%) |
| old_wiring (few) | 15 | 46.7% (20.0% to 73.3%) | 15 | 80.0% (54.8% to 100.0%) | 66.7% (40.0% to 93.3%) | 20 | 20.0% (5.0% to 41.6%) |
| one_event (few) | 15 | 13.3% (0.0% to 37.9%) | 15 | 80.0% (54.8% to 100.0%) | 40.0% (13.3% to 66.7%) | 32 | 3.1% (0.0% to 15.8%) |
| small_apartment (few) | 15 | 80.0% (54.8% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 31 | 3.2% (0.0% to 16.2%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 25 | 0.0% (0.0% to 13.8%) |
| noise_sensitive (few) | 10 | 80.0% (49.0% to 100.0%) | 9 | 88.9% | 66.7% | 18 | 0.0% (0.0% to 18.4%) |
| weak_wifi (few) | 10 | 80.0% (49.0% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 80.0% (49.0% to 100.0%) | 14 | 7.1% (0.0% to 31.5%) |
| mouthing_toddler (few) | 9 | 55.6% | 9 | 55.6% | 77.8% | 21 | 0.0% (0.0% to 17.6%) |
| big_head (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 4 | 0.0% |
| no_caffeine (few) | 6 | 83.3% | 5 | 60.0% | 80.0% | 8 | 0.0% |
| narrow_stairs (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 12 | 25.0% (0.0% to 54.5%) |
| old_tv (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 13 | 0.0% (0.0% to 22.8%) |
| latex_allergy (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 4 | 25.0% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 12 | 16.7% (0.0% to 44.8%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 11 | 0.0% (0.0% to 25.9%) |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 11,928 | 226 | 0.938 (0.920 to 0.955) | 58.0% (50.0% to 64.7%) | 1.1% (0.9% to 1.3%) |
| twins | 2,192 | 1,096 | 0.928 (0.917 to 0.939) | 72.5% (69.7% to 75.0%) | 2.9% (1.9% to 4.1%) |

### What the photos add

Everyday orders with a photo in view, 4,848: ranking score 0.765 (0.751 to 0.780) with photos, 0.776 (0.762 to 0.790) without, difference -0.011 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 833 | 87.4% (85.0% to 89.6%) | 87.3% (84.8% to 89.6%) | +0.1 (-0.6 to +0.8) |
| told by photo only | 221 | 76.9% (70.9% to 82.3%) | 57.5% (50.7% to 63.8%) | +19.5 (+13.6 to +25.3) |
| told in words and by photo | 42 | 95.2% (84.2% to 100.0%) | 95.2% (84.2% to 100.0%) | +0.0 (-9.9 to +9.9) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 314 | 227 | +0.02 (-0.07 to +0.10) | -0.02 (-0.09 to +0.05) | -0.06 (-0.13 to +0.01) |
| twins, over or somebody else's, against all others | 314 | 782 | -0.07 (-0.14 to +0.00) | -0.08 (-0.15 to -0.02) | -0.12 (-0.18 to -0.06) |
| twins, over | 153 | 227 | -0.02 (-0.13 to +0.08) | +0.01 (-0.08 to +0.09) | -0.06 (-0.14 to +0.01) |
| twins, somebody else's | 161 | 227 | +0.06 (-0.05 to +0.16) | -0.04 (-0.14 to +0.04) | -0.06 (-0.15 to +0.04) |
| twins, no problem with this product | 555 | 227 | +0.12 (+0.04 to +0.21) | +0.09 (+0.02 to +0.16) | +0.08 (+0.01 to +0.15) |
| everyday, any | 977 | 10417 | +0.09 (+0.04 to +0.14) | +0.03 (-0.01 to +0.07) | +0.03 (-0.00 to +0.07) |
| everyday, over | 43 | 10417 | +0.07 (-0.11 to +0.26) | +0.17 (+0.04 to +0.31) | +0.14 (+0.03 to +0.25) |
| everyday, no problem with this product | 938 | 10417 | +0.09 (+0.04 to +0.14) | +0.03 (-0.01 to +0.07) | +0.03 (-0.01 to +0.07) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 14,760 | 0 | 0 | 102,599,020 | 5,304 | 41,527 | 0.63 |
| test | tables | 14,762 | 0 | 0 | 61,419,647 | 3,309 | 25,240 | 0.48 |
| test | no_photos | 5,706 | 0 | 0 | 51,950,354 | 7,822 | 39,887 | 0.58 |
| past | messy | 7,564 | 0 | 0 | 32,134,363 | 3,196 | 29,529 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K92XX2DGYRB | Petite Wrap Dress, 3/4 Sleeve | 38% | 45% | 45% | 41% | 39% | yes |
| Twins: told by photo only | K7JXSFW47J7 | Slip-On Kitchen Clogs, Non-Slip Sole | 24% | 23% | 30% | 24% | 54% | no |
| Twins: told something that is no problem with this product | KCXCGQXJH9B | Fleece Pullover Hoodie | 23% | 22% | 19% | 21% | 9% | no |
| Twins: told only old news or somebody else's problem | KSZPGJ23BCE | GPS Multisport Watch 2, Heart Rate, 16 Day Battery | 19% | 14% | 15% | 14% | 9% | no |
| Twins: told nothing on the subject | KWCE5DM6BXS | Bluetooth Item Trackers for Android, 4-Pack | 13% | 11% | 15% | 11% | 6% | no |
| Everyday: runs into something told in words | K4M6RG9JAT5 | Men's Shawl Collar Tuxedo Jacket | 44% | 42% | 42% | 41% | 82% | no |
| Everyday: runs into something a photo showed | KBSWX529BQV | Women's Fine Merino Turtleneck | 17% | 20% | 40% | 20% | 18% | no |
| Everyday: runs into something never told | KC7C87XFEKJ | Multi-Styler with 5 Attachments | 17% | 17% | 25% | 16% | 37% | yes |
| Everyday: a false lead | K3NA2PE9TK9 | Digital Sports Watch, Water Resistant | 9% | 9% | 13% | 9% | 8% | no |
| Everyday: runs into nothing and came back | KERW9944KVM | Plastic Food Container Set, 40 Pieces | 17% | 21% | 20% | 20% | 14% | yes |
| Everyday: runs into nothing and was kept | KFEV9CY2VNB | Chef's Knife, 8 in, High-Carbon Steel | 6% | 6% | 11% | 6% | 7% | no |
| All test orders: the customer told a fact while being denied a return | KART745TNSY | Petite Wrap Dress, 3/4 Sleeve | 27% | 28% | 28% | 26% | 10% | no |
