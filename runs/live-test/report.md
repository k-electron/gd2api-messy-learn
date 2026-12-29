# Report: live-test

> **PROVISIONAL: 3,378 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 1,744 of 9,410 past orders.**

Made 2026-12-29 15:03 UTC from 3,378 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.093 to -0.068), n = 2,887 of 1,910 customers<br>What M1 can show is limited: 55 of these orders (1.9% (1.4% to 2.5%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.009 to 0.020) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.080 (-0.093 to -0.066), n = 2,887 of 1,910 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 2,887 of 1,910 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.009 to +0.007). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.027 (-0.036 to -0.018), n = 2,887 of 1,910 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.5% (80.0% to 90.5%), n = 200<br>Google minus GBM, hard twins: right twins +7.5 (+0.8 to +14.2) points, n = 200<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 58.5%).<br>Hard pairs whose other customer told of something harmless here, 122: Google 82.8% (75.1% to 89.3%), GBM 76.2% (68.0% to 83.6%).<br>Hard pairs whose other customer told of something over, and said so, 41: Google 95.1% (83.9% to 100.0%), GBM 80.5% (66.0% to 92.7%).<br>Of these, an agent answered that it does not stand in the way (few), 24: Google 91.7% (74.2% to 100.0%), GBM 70.8% (50.8% to 87.5%).<br>Of these, an agent did not answer that it does not stand in the way (few), 17: Google 100.0% (81.6% to 100.0%), GBM 94.1% (73.0% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 37: Google 83.8% (68.9% to 94.6%), GBM 81.1% (65.8% to 91.9%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (2.9 to 4.0) points, n = 2,887 of 1,910 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+2.9 to +4.0) points, n = 2,887 of 1,910 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 71.9% (54.6% to 87.5%), n = 32<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 59.4% (40.6% to 75.0%), n = 32<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +12.5 (-1.8 to +28.1) points, n = 32<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 32 pairs: 71.9% (54.6% to 87.5%) with photos, 59.4% (40.6% to 75.0%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 18 pairs (few) remain without the 14 in which a customer's words describe another view than the picture: 72.2% (49.1% to 88.9%) with photos, 61.1% (38.6% to 83.3%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 37 hard pairs told by photo only: 75.7% (59.9% to 89.2%) with photos, 64.9% (48.6% to 81.1%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 56.8% (40.9% to 71.3%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.132 (-0.305 to 0.046), n = 45 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.002 to +0.004), n = 2,887 of 1,910 customers<br>The gain is too small to matter. |

## Everyday orders: 2,887, of 1,910 customers

Orders of one customer are alike, so they tell as much as 2,414 independent orders would about the true odds, and as 2,887 about what came back.

13.8% (12.6% to 15.0%) came back. Saying that of every order would give a log loss of 0.401 (0.380 to 0.424).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.835 (0.820 to 0.848) | 0.751 (0.727 to 0.776) | 0.352 (0.331 to 0.373) | 0.4 (0.3 to 0.9) | +0.4 (-0.1 to +0.8) |
| GBM | 0.844 (0.830 to 0.857) | 0.752 (0.728 to 0.778) | 0.351 (0.330 to 0.372) | 0.4 (0.3 to 0.9) | +0.2 (-0.2 to +0.6) |
| Google | 0.763 (0.745 to 0.781) | 0.729 (0.702 to 0.754) | 0.371 (0.351 to 0.392) | 3.5 (2.9 to 4.0) | +3.5 (+2.9 to +4.0) |
| GBM + Google | 0.843 (0.830 to 0.856) | 0.752 (0.728 to 0.778) | 0.352 (0.331 to 0.374) | 1.1 (0.8 to 1.6) | -0.8 (-1.3 to -0.4) |
| GBM, same formula without Google | 0.844 (0.830 to 0.857) | 0.752 (0.728 to 0.778) | 0.352 (0.331 to 0.374) | 1.2 (0.9 to 1.7) | -0.8 (-1.3 to -0.4) |
| GBM, tables only | 0.843 (0.829 to 0.856) | 0.749 (0.725 to 0.774) | 0.352 (0.332 to 0.373) | 0.6 (0.4 to 1.0) | +0.3 (-0.1 to +0.8) |
| GBM told the facts by hand | 0.847 (0.834 to 0.859) | 0.755 (0.731 to 0.781) | 0.349 (0.328 to 0.370) | 0.5 (0.3 to 0.9) | +0.2 (-0.2 to +0.6) |
| Google, tables only | 0.790 (0.773 to 0.806) | 0.737 (0.712 to 0.763) | 0.359 (0.339 to 0.380) | 1.3 (0.9 to 1.7) | +1.2 (+0.7 to +1.6) |
| Average of GBM and Google | 0.820 (0.804 to 0.834) | 0.745 (0.720 to 0.770) | 0.356 (0.336 to 0.376) | 1.8 (1.4 to 2.3) | +1.8 (+1.4 to +2.3) |
| The product's past return rate | 0.776 (0.758 to 0.792) | 0.730 (0.705 to 0.757) | 0.360 (0.340 to 0.382) | 0.2 (0.2 to 0.8) | +0.2 (-0.3 to +0.7) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.811 (0.787 to 0.835) | 0.311 (0.290 to 0.332) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.014 to -0.005) | -0.001 (-0.006 to +0.004) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.071 (+0.058 to +0.084) | +0.023 (+0.009 to +0.036) | -0.019 (-0.027 to -0.011) |
| Regression minus GBM + Google | -0.009 (-0.013 to -0.004) | -0.001 (-0.007 to +0.005) | -0.000 (-0.003 to +0.003) |
| GBM minus Google | +0.081 (+0.068 to +0.093) | +0.024 (+0.011 to +0.037) | -0.021 (-0.028 to -0.013) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.002 to +0.002) | -0.001 (-0.003 to +0.000) |
| Google minus GBM + Google | -0.080 (-0.092 to -0.067) | -0.024 (-0.037 to -0.010) | +0.019 (+0.011 to +0.027) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.2% (13.9% to 16.5%) | 27.8% (26.1% to 29.5%) | 46.1% (44.3% to 48.1%) |
| GBM | 15.6% (14.4% to 17.0%) | 28.3% (26.6% to 29.9%) | 47.2% (45.5% to 49.1%) |
| Google | 13.7% (12.4% to 15.1%) | 25.6% (24.0% to 27.4%) | 43.7% (41.7% to 45.7%) |
| GBM + Google | 15.6% (14.5% to 17.1%) | 28.4% (26.7% to 30.1%) | 47.5% (45.7% to 49.2%) |
| GBM, same formula without Google | 15.6% (14.4% to 17.0%) | 28.3% (26.6% to 29.9%) | 47.2% (45.5% to 49.1%) |
| GBM, tables only | 15.3% (13.9% to 16.5%) | 27.5% (25.8% to 29.1%) | 46.6% (44.8% to 48.6%) |
| GBM told the facts by hand | 16.6% (15.1% to 17.9%) | 28.4% (26.8% to 30.1%) | 47.4% (45.6% to 49.2%) |
| Google, tables only | 14.8% (13.3% to 16.0%) | 26.2% (24.5% to 27.9%) | 44.2% (42.3% to 46.1%) |
| Average of GBM and Google | 15.0% (13.7% to 16.3%) | 26.7% (25.3% to 28.7%) | 46.2% (44.6% to 48.3%) |
| The product's past return rate | 12.9% (11.5% to 14.4%) | 24.0% (22.2% to 25.6%) | 42.9% (40.8% to 44.9%) |
| True odds (the ceiling) | 25.3% (24.4% to 26.2%) | 39.5% (38.2% to 40.7%) | 56.9% (55.7% to 58.2%) |

## Twin orders: 491, of 491 customers

27.1% (23.8% to 30.6%) came back. Saying that of every order would give a log loss of 0.584 (0.551 to 0.619).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.529 (0.468 to 0.583) | 0.607 (0.556 to 0.653) | 0.614 (0.555 to 0.678) | 8.3 (7.4 to 9.3) | -8.3 (-9.2 to -7.3) |
| GBM | 0.653 (0.603 to 0.698) | 0.643 (0.591 to 0.694) | 0.585 (0.530 to 0.643) | 6.9 (6.0 to 7.8) | -6.9 (-7.8 to -6.0) |
| Google | 0.621 (0.572 to 0.670) | 0.651 (0.597 to 0.703) | 0.640 (0.585 to 0.693) | 9.6 (8.2 to 11.7) | +9.1 (+7.1 to +11.2) |
| GBM + Google | 0.674 (0.627 to 0.717) | 0.650 (0.597 to 0.700) | 0.585 (0.529 to 0.644) | 8.1 (7.2 to 9.0) | -8.1 (-9.0 to -7.2) |
| GBM, same formula without Google | 0.653 (0.603 to 0.698) | 0.643 (0.591 to 0.694) | 0.593 (0.536 to 0.654) | 8.7 (7.8 to 9.6) | -8.7 (-9.6 to -7.8) |
| GBM, tables only | 0.536 (0.475 to 0.589) | 0.606 (0.554 to 0.654) | 0.616 (0.554 to 0.679) | 8.9 (8.0 to 9.8) | -8.9 (-9.8 to -8.0) |
| GBM told the facts by hand | 0.782 (0.747 to 0.814) | 0.693 (0.639 to 0.747) | 0.538 (0.495 to 0.585) | 1.8 (1.1 to 2.9) | -1.5 (-2.5 to -0.5) |
| Google, tables only | 0.533 (0.469 to 0.590) | 0.614 (0.561 to 0.664) | 0.607 (0.547 to 0.668) | 6.6 (5.9 to 7.9) | -6.6 (-7.6 to -5.6) |
| Average of GBM and Google | 0.677 (0.630 to 0.721) | 0.663 (0.611 to 0.716) | 0.558 (0.514 to 0.603) | 3.4 (2.6 to 4.8) | +1.1 (-0.2 to +2.4) |
| The product's past return rate | 0.482 (0.420 to 0.537) | 0.584 (0.532 to 0.630) | 0.625 (0.564 to 0.689) | 8.9 (8.0 to 9.9) | -8.9 (-9.9 to -8.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.789 (0.742 to 0.834) | 0.474 (0.429 to 0.521) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.124 (-0.154 to -0.099) | -0.036 (-0.060 to -0.013) | +0.029 (+0.017 to +0.043) |
| Regression minus Google | -0.092 (-0.159 to -0.026) | -0.044 (-0.099 to +0.011) | -0.026 (-0.094 to +0.039) |
| Regression minus GBM + Google | -0.145 (-0.179 to -0.117) | -0.043 (-0.069 to -0.018) | +0.029 (+0.017 to +0.043) |
| GBM minus Google | +0.032 (-0.021 to +0.086) | -0.008 (-0.060 to +0.039) | -0.055 (-0.117 to +0.005) |
| GBM minus GBM + Google | -0.021 (-0.029 to -0.014) | -0.007 (-0.013 to -0.001) | -0.000 (-0.005 to +0.004) |
| Google minus GBM + Google | -0.053 (-0.106 to +0.000) | +0.001 (-0.047 to +0.052) | +0.055 (-0.005 to +0.117) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.2% (8.6% to 11.2%) | 18.9% (16.5% to 21.0%) | 30.8% (28.6% to 34.0%) |
| GBM | 11.0% (9.5% to 12.0%) | 20.9% (18.6% to 22.8%) | 36.3% (33.3% to 38.8%) |
| Google | 7.1% (5.9% to 8.8%) | 16.4% (14.3% to 18.6%) | 30.0% (27.3% to 32.7%) |
| GBM + Google | 10.9% (9.7% to 12.6%) | 20.3% (18.7% to 22.6%) | 36.6% (34.2% to 39.3%) |
| GBM, same formula without Google | 11.0% (9.5% to 12.0%) | 20.9% (18.6% to 22.8%) | 36.3% (33.3% to 38.8%) |
| GBM, tables only | 9.6% (8.3% to 11.0%) | 18.3% (16.0% to 20.7%) | 31.5% (29.1% to 34.5%) |
| GBM told the facts by hand | 11.3% (10.1% to 12.8%) | 22.7% (21.1% to 24.4%) | 39.0% (36.7% to 41.4%) |
| Google, tables only | 8.9% (7.2% to 10.6%) | 17.5% (15.5% to 19.9%) | 32.8% (30.2% to 35.5%) |
| Average of GBM and Google | 11.7% (10.0% to 12.7%) | 19.1% (17.2% to 21.1%) | 33.0% (30.4% to 35.5%) |
| The product's past return rate | 9.2% (8.0% to 10.0%) | 16.4% (14.8% to 18.0%) | 30.3% (28.1% to 32.2%) |
| True odds (the ceiling) | 14.5% (13.8% to 15.3%) | 26.7% (25.5% to 27.8%) | 46.2% (44.5% to 47.9%) |

## Twins: 245 pairs, 200 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 200 | All pairs, 245 | The other customer told something that is no problem with this product, 122 | The other customer told only of something that is over, and said so, 41 | The other customer told only of somebody else's problem, 37 | The other customer told nothing on the subject, 45 |
|---|---|---|---|---|---|---|
| Regression | 56.0% (49.0% to 63.0%) | 53.5% (47.2% to 59.6%) | 56.6% (47.5% to 65.6%) | 61.0% (45.7% to 75.6%) | 48.6% (32.4% to 64.9%) | 42.2% (26.7% to 56.7%) |
| GBM | 78.0% (71.8% to 83.5%) | 73.1% (67.2% to 78.8%) | 76.2% (68.0% to 83.6%) | 80.5% (66.0% to 92.7%) | 81.1% (65.8% to 91.9%) | 51.1% (35.6% to 65.0%) |
| Google | 85.5% (80.0% to 90.5%) | 84.5% (79.4% to 89.0%) | 82.8% (75.1% to 89.3%) | 95.1% (83.9% to 100.0%) | 83.8% (68.9% to 94.6%) | 80.0% (66.2% to 91.1%) |
| GBM + Google | 82.0% (76.1% to 87.0%) | 79.2% (73.7% to 84.1%) | 80.3% (72.4% to 86.9%) | 80.5% (66.0% to 92.7%) | 89.2% (75.3% to 97.3%) | 66.7% (52.1% to 80.0%) |
| GBM, same formula without Google | 78.0% (71.8% to 83.5%) | 73.1% (67.2% to 78.8%) | 76.2% (68.0% to 83.6%) | 80.5% (66.0% to 92.7%) | 81.1% (65.8% to 91.9%) | 51.1% (35.6% to 65.0%) |
| GBM, tables only | 58.0% (51.0% to 65.0%) | 53.9% (47.3% to 60.0%) | 56.6% (47.5% to 65.0%) | 61.0% (45.7% to 75.6%) | 59.5% (43.2% to 73.7%) | 35.6% (22.2% to 50.2%) |
| GBM told the facts by hand | 93.5% (89.2% to 96.5%) | 92.2% (88.2% to 95.5%) | 98.4% (94.2% to 100.0%) | 75.6% (60.7% to 87.8%) | 97.3% (86.2% to 100.0%) | 86.7% (73.8% to 95.6%) |
| Google, tables only | 60.0% (53.0% to 66.5%) | 54.7% (48.2% to 60.8%) | 55.7% (46.7% to 64.8%) | 70.7% (55.5% to 85.4%) | 62.2% (46.0% to 78.4%) | 31.1% (17.8% to 45.7%) |
| Average of GBM and Google | 87.0% (81.6% to 91.5%) | 84.9% (79.9% to 89.4%) | 84.4% (77.0% to 90.2%) | 92.7% (80.6% to 100.0%) | 89.2% (75.3% to 97.3%) | 75.6% (61.3% to 86.7%) |
| The product's past return rate | 50.0% (43.1% to 56.9%) | 50.0% (43.8% to 56.2%) | 50.0% (41.3% to 58.7%) | 50.0% (35.4% to 64.6%) | 50.0% (34.7% to 65.3%) | 50.0% (36.0% to 64.0%) |
| True odds (the ceiling) | 97.5% (94.3% to 99.5%) | 97.5% (94.8% to 99.2%) | 97.5% (93.0% to 100.0%) | 100.0% (91.4% to 100.0%) | 94.6% (82.3% to 100.0%) | 97.8% (88.4% to 100.0%) |
| Google, no photos | 83.5% (77.7% to 88.5%) | 80.4% (75.0% to 85.3%) | 78.7% (69.7% to 85.2%) | 95.1% (83.9% to 100.0%) | 86.5% (72.0% to 97.3%) | 66.7% (52.1% to 80.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (43.4% to 57.1%) | 50.4% (44.2% to 56.6%) |
| More returns refused | 49.8% (42.9% to 56.6%) | 49.8% (43.6% to 56.0%) |
| More text by the customer, clearly above 50% | 58.5% (51.5% to 65.5%) | 56.9% (50.6% to 63.3%) |
| More conversations | 53.2% (46.3% to 60.0%) | 51.8% (45.6% to 58.0%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 55 | 0.72 (0.51 to 0.85) | 0.78 (0.59 to 0.88) | 0.35 (0.08 to 0.60) | 0.78 (0.60 to 0.88) |
| Runs into something told in words only | 49 | 0.71 (0.48 to 0.85) | 0.76 (0.55 to 0.88) | 0.30 (-0.01 to 0.56) | 0.76 (0.54 to 0.88) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 5 | 0.70 | 0.90 | 0.70 | 0.90 |
| Runs into something never told | 72 | 0.70 (0.54 to 0.82) | 0.70 (0.55 to 0.81) | 0.69 (0.52 to 0.80) | 0.71 (0.56 to 0.82) |
| Runs into nothing | 2,760 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 256 | 0.88 (0.84 to 0.91) | 0.87 (0.82 to 0.91) | 0.74 (0.66 to 0.81) | 0.87 (0.82 to 0.91) |
| Last contact by email | 1,034 | 0.83 (0.81 to 0.85) | 0.85 (0.82 to 0.86) | 0.77 (0.74 to 0.80) | 0.84 (0.82 to 0.86) |
| Last contact by chat | 698 | 0.81 (0.77 to 0.84) | 0.82 (0.78 to 0.85) | 0.74 (0.70 to 0.78) | 0.82 (0.78 to 0.85) |
| Last contact by phone | 1,155 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.73 to 0.80) | 0.86 (0.84 to 0.87) |
| 1 conversation | 473 | 0.78 (0.74 to 0.81) | 0.79 (0.76 to 0.83) | 0.75 (0.70 to 0.79) | 0.79 (0.76 to 0.83) |
| 2 or 3 conversations | 789 | 0.83 (0.81 to 0.86) | 0.84 (0.81 to 0.86) | 0.78 (0.74 to 0.81) | 0.83 (0.81 to 0.86) |
| 4 to 7 conversations | 827 | 0.83 (0.80 to 0.86) | 0.84 (0.82 to 0.87) | 0.75 (0.71 to 0.78) | 0.84 (0.82 to 0.87) |
| 8 or more conversations | 798 | 0.87 (0.85 to 0.89) | 0.88 (0.86 to 0.90) | 0.78 (0.75 to 0.81) | 0.88 (0.86 to 0.90) |
| Was denied a return before | 553 | 0.84 (0.80 to 0.87) | 0.84 (0.80 to 0.87) | 0.73 (0.68 to 0.78) | 0.84 (0.80 to 0.87) |
| Told the shop a fact while being denied a return (few) | 6 | 0.60 | 0.89 | 0.77 | 0.71 |
| Never denied a return | 2,334 | 0.83 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.83 to 0.86) |
| Had an approved return that was never sent | 603 | 0.83 (0.79 to 0.86) | 0.84 (0.81 to 0.87) | 0.77 (0.73 to 0.80) | 0.84 (0.81 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 4 | 0.40 | 0.40 | 0.40 | 0.40 |
| No approved return left unsent | 2,284 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.74 to 0.78) | 0.84 (0.83 to 0.86) |
| Customer for less than a year | 363 | 0.76 (0.70 to 0.81) | 0.76 (0.71 to 0.81) | 0.69 (0.62 to 0.74) | 0.76 (0.71 to 0.81) |
| Customer for a year or more | 2,524 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| On sale for less than 3 months | 163 | 0.76 (0.68 to 0.82) | 0.78 (0.70 to 0.84) | 0.65 (0.54 to 0.73) | 0.78 (0.69 to 0.84) |
| On sale for 3 months or more | 2,724 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| No photo in any conversation | 1,776 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.74 to 0.79) | 0.83 (0.81 to 0.85) |
| At least one photo | 1,111 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.74 to 0.79) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 228 | 77.2% (71.3% to 82.5%) | 183 | 89.1% (83.7% to 92.9%) | 82.5% (76.4% to 87.4%) |
| told by photo only | 55 | 36.4% (23.6% to 49.6%) | 54 | 70.4% (57.2% to 81.5%) | 40.7% (27.8% to 55.6%) |
| told in words and by photo (few) | 13 | 61.5% (30.8% to 84.6%) | 8 | 75.0% | 75.0% |
| never told | 69 | 2.9% (0.0% to 10.0%) | 0 | - | - |
| told less than 3 months ago (few) | 19 | 68.4% (46.0% to 89.5%) | 6 | 100.0% | 66.7% |
| told 3 to 12 months ago | 67 | 73.1% (61.5% to 83.6%) | 55 | 90.9% (80.4% to 98.2%) | 65.5% (52.2% to 76.6%) |
| told 1 to 2 years ago | 61 | 67.2% (54.7% to 78.7%) | 49 | 79.6% (66.4% to 89.8%) | 87.8% (75.8% to 95.9%) |
| told more than 2 years ago | 149 | 67.8% (59.9% to 75.2%) | 135 | 83.0% (75.7% to 89.6%) | 71.1% (63.0% to 78.5%) |
| told by email | 116 | 64.7% (55.6% to 73.3%) | 98 | 81.6% (72.8% to 89.8%) | 67.3% (57.6% to 76.5%) |
| told by chat | 83 | 66.3% (55.5% to 75.6%) | 68 | 80.9% (70.0% to 89.7%) | 67.7% (55.8% to 79.4%) |
| told by phone | 97 | 76.3% (66.9% to 84.5%) | 79 | 91.1% (82.8% to 96.2%) | 84.8% (75.3% to 92.4%) |
| told no fact while being denied a return | 283 | 68.9% (63.3% to 74.2%) | 232 | 85.8% (80.7% to 90.1%) | 72.0% (65.9% to 77.6%) |
| told a fact while being denied a return (few) | 13 | 69.2% (38.5% to 92.3%) | 13 | 61.5% (35.5% to 84.6%) | 92.3% (66.7% to 100.0%) |
| told no fact about a return approved but never sent | 292 | 68.8% (63.3% to 74.0%) | 243 | 84.4% (79.3% to 88.9%) | 72.8% (66.9% to 78.2%) |
| told a fact about a return approved but never sent (few) | 4 | 75.0% | 2 | 100.0% | 100.0% |
| 1 conversation | 49 | 71.4% (57.6% to 83.7%) | 43 | 86.1% (72.7% to 95.3%) | 76.7% (62.3% to 88.4%) |
| 2 or 3 conversations | 94 | 72.3% (62.6% to 80.8%) | 83 | 81.9% (72.3% to 90.4%) | 69.9% (59.0% to 79.5%) |
| 4 to 7 conversations | 93 | 66.7% (56.6% to 77.4%) | 79 | 84.8% (75.3% to 92.4%) | 82.3% (72.4% to 91.1%) |
| 8 or more conversations | 60 | 65.0% (52.2% to 76.7%) | 40 | 87.5% (73.9% to 97.5%) | 57.5% (42.2% to 72.5%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 25 | 52.0% (33.5% to 72.0%) | 19 | 73.7% (51.2% to 94.7%) | 68.4% (46.0% to 89.5%) | 14 | 0.0% (0.0% to 21.5%) |
| orders_to_compare (few) | 20 | 5.0% (0.0% to 23.6%) | 12 | 83.3% (55.2% to 100.0%) | 83.3% (55.2% to 100.0%) | 48 | 2.1% (0.0% to 10.9%) |
| iphone_home (few) | 18 | 88.9% (67.2% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 93.8% (71.7% to 100.0%) | 27 | 0.0% (0.0% to 12.5%) |
| petite (few) | 18 | 38.9% (16.7% to 61.4%) | 14 | 78.6% (52.4% to 100.0%) | 64.3% (35.7% to 85.7%) | 25 | 8.0% (0.0% to 25.0%) |
| hates_assembly (few) | 16 | 43.8% (18.8% to 68.8%) | 15 | 66.7% (40.0% to 86.7%) | 53.3% (26.7% to 80.0%) | 3 | 0.0% |
| wide_feet (few) | 14 | 100.0% (78.5% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 80.0% (49.0% to 100.0%) | 12 | 8.3% (0.0% to 35.6%) |
| no_apps (few) | 13 | 92.3% (66.7% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 92.3% (66.7% to 100.0%) | 7 | 0.0% |
| android_home (few) | 12 | 91.7% (64.6% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 100.0% (74.1% to 100.0%) | 19 | 0.0% (0.0% to 16.8%) |
| wool_itch (few) | 12 | 100.0% (75.8% to 100.0%) | 9 | 88.9% | 66.7% | 21 | 0.0% (0.0% to 15.5%) |
| vegan (few) | 11 | 100.0% (74.1% to 100.0%) | 7 | 100.0% | 100.0% | 18 | 16.7% (0.0% to 39.2%) |
| hates_synthetics (few) | 10 | 70.0% | 7 | 85.7% | 85.7% | 40 | 5.0% (0.0% to 16.6%) |
| helps_parent (few) | 9 | 11.1% | 7 | 57.1% | 28.6% | 18 | 0.0% (0.0% to 19.4%) |
| low_sugar (few) | 8 | 75.0% | 5 | 100.0% | 60.0% | 8 | 0.0% |
| sleeps_hot (few) | 8 | 100.0% | 7 | 100.0% | 100.0% | 3 | 33.3% |
| tiny_counter (few) | 8 | 87.5% | 8 | 87.5% | 62.5% | 13 | 0.0% (0.0% to 22.8%) |
| between_sizes (few) | 7 | 71.4% | 5 | 80.0% | 60.0% | 27 | 14.8% (3.7% to 32.5%) |
| induction_hob (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 8 | 0.0% |
| nickel_allergy (few) | 7 | 100.0% | 6 | 83.3% | 50.0% | 5 | 0.0% |
| no_plastic_food (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| one_event (few) | 6 | 0.0% | 6 | 83.3% | 50.0% | 10 | 0.0% |
| small_hands (few) | 6 | 66.7% | 6 | 66.7% | 66.7% | 3 | 0.0% |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 5 | 0.0% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 8 | 0.0% |
| no_drilling (few) | 5 | 100.0% | 5 | 100.0% | 60.0% | 8 | 0.0% |
| no_outdoor_space (few) | 5 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| partner_vetoes (few) | 5 | 80.0% | 4 | 100.0% | 50.0% | 17 | 0.0% (0.0% to 20.4%) |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 7 | 0.0% |
| gluten_free (few) | 4 | 100.0% | 3 | 100.0% | 66.7% | 6 | 0.0% |
| fragrance_sensitive (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 9 | 0.0% |
| heavy_chewer (few) | 3 | 66.7% | 3 | 100.0% | 33.3% | 6 | 16.7% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 6 | 0.0% |
| old_wiring (few) | 3 | 0.0% | 3 | 66.7% | 33.3% | 3 | 0.0% |
| small_apartment (few) | 3 | 66.7% | 3 | 100.0% | 100.0% | 7 | 14.3% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 3 | 33.3% |
| picky_cat (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 7 | 14.3% |
| weak_wifi (few) | 2 | 100.0% | 2 | 50.0% | 100.0% | 2 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 10 | 0.0% (0.0% to 27.8%) |
| no_caffeine (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 4 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 4 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 2,760 | 51 | 0.957 (0.925 to 0.980) | 62.7% (48.9% to 75.0%) | 1.0% (0.7% to 1.5%) |
| twins | 491 | 245 | 0.915 (0.888 to 0.939) | 70.2% (64.2% to 75.6%) | 2.9% (0.8% to 5.8%) |

### What the photos add

Everyday orders with a photo in view, 1,111: ranking score 0.767 (0.738 to 0.793) with photos, 0.780 (0.752 to 0.804) without, difference -0.013 (-0.022 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 183 | 89.1% (83.7% to 93.4%) | 89.1% (83.7% to 93.4%) | +0.0 (-2.2 to +2.2) |
| told by photo only | 54 | 70.4% (57.2% to 81.5%) | 51.8% (38.9% to 64.8%) | +18.5 (+6.8 to +29.6) |
| told in words and by photo (few) | 8 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 78 | 45 | -0.13 (-0.31 to +0.04) | -0.01 (-0.15 to +0.13) | -0.06 (-0.20 to +0.07) |
| twins, over or somebody else's, against all others | 78 | 167 | -0.24 (-0.38 to -0.09) | -0.07 (-0.19 to +0.06) | -0.12 (-0.23 to +0.00) |
| twins, over | 41 | 45 | -0.17 (-0.39 to +0.04) | +0.01 (-0.14 to +0.17) | -0.08 (-0.23 to +0.07) |
| twins, somebody else's | 37 | 45 | -0.08 (-0.29 to +0.12) | -0.02 (-0.21 to +0.17) | -0.03 (-0.22 to +0.16) |
| twins, no problem with this product | 122 | 45 | +0.12 (-0.06 to +0.31) | +0.07 (-0.07 to +0.21) | +0.06 (-0.08 to +0.21) |
| everyday, any | 237 | 2403 | +0.12 (+0.02 to +0.22) | +0.04 (-0.03 to +0.11) | +0.03 (-0.04 to +0.10) |
| everyday, over | 7 | 2403 | -0.10 (-0.53 to +0.48) | +0.11 (-0.16 to +0.45) | +0.00 (-0.28 to +0.33) |
| everyday, no problem with this product | 231 | 2403 | +0.12 (+0.02 to +0.23) | +0.03 (-0.04 to +0.11) | +0.03 (-0.05 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 3,379 | 0 | 0 | 23,507,602 | 5,330 | 41,484 | 0.64 |
| test | tables | 3,383 | 0 | 0 | 14,122,058 | 3,277 | 24,889 | 0.48 |
| test | no_photos | 1,301 | 0 | 0 | 11,784,869 | 7,765 | 39,844 | 0.58 |
| past | messy | 1,744 | 0 | 0 | 7,525,839 | 3,182 | 27,240 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K4DC59VPDSV | Women's Wide-Leg Trousers, Pressed Crease | 24% | 27% | 52% | 28% | 66% | yes |
| Twins: told by photo only | KR8TXAH68KY | Hoodie, Boxy Fit, Heavy Fleece | 21% | 19% | 30% | 18% | 47% | yes |
| Twins: told something that is no problem with this product | KBT6XSVGKGM | Indoor Herb Garden Kit with Grow Light | 27% | 25% | 22% | 23% | 23% | no |
| Twins: told only old news or somebody else's problem | KH44CZAYRKH | Wet Cat Food Variety Pack, 24 x 3 oz | 4% | 4% | 15% | 5% | 2% | no |
| Twins: told nothing on the subject | KAM9JGRTNMD | Tufted Chaise Lounge | 13% | 13% | 17% | 13% | 3% | yes |
| Everyday: runs into something told in words | KPP2RFW93J5 | Expedition Down Parka, 800 Fill | 21% | 27% | 43% | 26% | 46% | no |
| Everyday: runs into something a photo showed | KCJYYG6G93F | Plastic Food Container Set, 40 Pieces | 10% | 14% | 15% | 15% | 23% | no |
| Everyday: runs into something never told | K5N6VMXJBBE | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 24% | 54% | yes |
| Everyday: a false lead | K8STEEWAG5J | Men's Cargo Shorts, 10 in Inseam | 14% | 13% | 13% | 12% | 15% | no |
| Everyday: runs into nothing and came back | KHD2DEMNXCN | Prepaid Smartphone, 6.1 in, 32 GB | 20% | 18% | 19% | 17% | 80% | yes |
| Everyday: runs into nothing and was kept | K7FJ4G76QP4 | Kids' Bike with Training Wheels, 16 in | 12% | 12% | 11% | 12% | 12% | no |
| All test orders: the customer told a fact while being denied a return | KDF22MQZGE9 | Women's Crewneck T-Shirt, 2-Pack | 18% | 25% | 18% | 24% | 32% | no |
