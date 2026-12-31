# Report: live-test

> **PROVISIONAL: 9,227 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 4,753 of 9,410 past orders.**

Made 2026-12-31 10:29 UTC from 9,227 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.089 to -0.073), n = 7,847 of 3,430 customers<br>What M1 can show is limited: 151 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.090 to -0.073), n = 7,847 of 3,430 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 7,847 of 3,430 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.005 to +0.003). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.030 to -0.019), n = 7,847 of 3,430 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.2% (84.1% to 90.0%), n = 540<br>Google minus GBM, hard twins: right twins +8.7 (+4.6 to +12.6) points, n = 540<br>Hard pairs whose other customer told of something harmless here, 356: Google 85.7% (81.7% to 89.0%), GBM 77.2% (72.6% to 81.5%).<br>Hard pairs whose other customer told of something over, and said so, 93: Google 91.4% (83.9% to 96.8%), GBM 80.7% (71.5% to 88.2%).<br>Of these, an agent answered that it does not stand in the way, 50: Google 90.0% (78.6% to 98.0%), GBM 74.0% (60.5% to 86.0%).<br>Of these, an agent did not answer that it does not stand in the way, 43: Google 93.0% (81.4% to 100.0%), GBM 88.4% (75.5% to 97.7%).<br>Hard pairs whose other customer told of somebody else's problem, 91: Google 89.0% (80.9% to 94.5%), GBM 81.3% (72.1% to 89.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.0 to 3.7) points, n = 7,847 of 3,430 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.0 to +3.7) points, n = 7,847 of 3,430 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 80.6% (71.7% to 87.8%), n = 98<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 65.3% (55.1% to 75.5%), n = 98<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +15.3 (+7.1 to +23.5) points, n = 98<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 98 pairs: 80.6% (71.7% to 87.8%) with photos, 65.3% (55.1% to 75.5%) without. The photos move Google from the wrong customer to the right one in 16 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 63 pairs remain without the 35 in which a customer's words describe another view than the picture: 79.4% (67.8% to 88.9%) with photos, 61.9% (49.2% to 73.0%) without. The photos move Google from the wrong customer to the right one in 12 pairs and from the right one to the wrong one in 1.<br>All 108 hard pairs told by photo only: 81.5% (73.1% to 88.0%) with photos, 66.7% (57.3% to 75.0%) without. The photos move Google from the wrong customer to the right one in 17 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.6% (45.2% to 63.7%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.007 (-0.122 to 0.109), n = 150 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.002), n = 7,847 of 3,430 customers<br>The gain is too small to matter. |

## Everyday orders: 7,847, of 3,430 customers

Orders of one customer are alike, so they tell as much as 5,182 independent orders would about the true odds, and as 7,236 about what came back.

14.0% (13.1% to 14.8%) came back. Saying that of every order would give a log loss of 0.404 (0.389 to 0.419).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.828 (0.819 to 0.836) | 0.746 (0.731 to 0.762) | 0.356 (0.342 to 0.369) | 0.4 (0.3 to 0.7) | +0.4 (+0.1 to +0.7) |
| GBM | 0.838 (0.829 to 0.846) | 0.750 (0.735 to 0.765) | 0.354 (0.340 to 0.367) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.5) |
| Google | 0.756 (0.745 to 0.767) | 0.724 (0.708 to 0.741) | 0.374 (0.361 to 0.387) | 3.4 (3.0 to 3.7) | +3.4 (+3.0 to +3.7) |
| GBM + Google | 0.837 (0.828 to 0.845) | 0.750 (0.735 to 0.766) | 0.354 (0.340 to 0.367) | 0.5 (0.3 to 0.8) | +0.1 (-0.2 to +0.4) |
| GBM, same formula without Google | 0.838 (0.829 to 0.846) | 0.750 (0.735 to 0.765) | 0.354 (0.340 to 0.367) | 0.4 (0.3 to 0.7) | -0.0 (-0.3 to +0.2) |
| GBM, tables only | 0.838 (0.829 to 0.846) | 0.748 (0.732 to 0.763) | 0.355 (0.341 to 0.368) | 0.4 (0.3 to 0.7) | +0.3 (+0.1 to +0.6) |
| GBM told the facts by hand | 0.839 (0.831 to 0.847) | 0.753 (0.738 to 0.769) | 0.352 (0.338 to 0.365) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.5) |
| Google, tables only | 0.781 (0.770 to 0.791) | 0.728 (0.712 to 0.744) | 0.366 (0.352 to 0.379) | 1.2 (1.0 to 1.5) | +1.1 (+0.8 to +1.4) |
| Average of GBM and Google | 0.813 (0.803 to 0.822) | 0.742 (0.726 to 0.757) | 0.359 (0.346 to 0.372) | 1.8 (1.5 to 2.1) | +1.8 (+1.5 to +2.1) |
| The product's past return rate | 0.765 (0.753 to 0.777) | 0.721 (0.705 to 0.737) | 0.366 (0.352 to 0.380) | 0.3 (0.2 to 0.7) | +0.2 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.795 to 0.823) | 0.316 (0.302 to 0.330) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.012 to -0.007) | -0.004 (-0.007 to -0.001) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.072 (+0.064 to +0.080) | +0.022 (+0.014 to +0.030) | -0.018 (-0.023 to -0.014) |
| Regression minus GBM + Google | -0.009 (-0.012 to -0.005) | -0.004 (-0.007 to -0.001) | +0.002 (+0.001 to +0.004) |
| GBM minus Google | +0.081 (+0.073 to +0.089) | +0.026 (+0.018 to +0.034) | -0.020 (-0.025 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | -0.000 (-0.002 to +0.001) | -0.000 (-0.001 to +0.001) |
| Google minus GBM + Google | -0.080 (-0.087 to -0.073) | -0.026 (-0.033 to -0.019) | +0.020 (+0.016 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (14.9% to 16.5%) | 28.1% (27.1% to 29.1%) | 46.3% (45.2% to 47.5%) |
| GBM | 16.4% (15.6% to 17.2%) | 28.7% (27.7% to 29.6%) | 47.3% (46.2% to 48.4%) |
| Google | 14.2% (13.4% to 15.0%) | 26.2% (25.1% to 27.2%) | 43.8% (42.6% to 45.0%) |
| GBM + Google | 16.3% (15.6% to 17.2%) | 28.7% (27.6% to 29.6%) | 47.2% (46.2% to 48.4%) |
| GBM, same formula without Google | 16.4% (15.6% to 17.2%) | 28.7% (27.7% to 29.6%) | 47.3% (46.2% to 48.4%) |
| GBM, tables only | 16.2% (15.3% to 16.9%) | 28.2% (27.2% to 29.3%) | 46.8% (45.7% to 47.9%) |
| GBM told the facts by hand | 16.9% (16.1% to 17.7%) | 28.9% (27.9% to 29.9%) | 47.5% (46.4% to 48.6%) |
| Google, tables only | 15.1% (14.2% to 15.8%) | 26.3% (25.3% to 27.4%) | 44.5% (43.3% to 45.7%) |
| Average of GBM and Google | 15.9% (15.1% to 16.7%) | 27.7% (26.7% to 28.8%) | 46.3% (45.2% to 47.4%) |
| The product's past return rate | 13.2% (12.4% to 14.1%) | 24.2% (23.2% to 25.2%) | 42.9% (41.7% to 44.1%) |
| True odds (the ceiling) | 25.0% (24.4% to 25.5%) | 39.1% (38.2% to 39.8%) | 56.5% (55.7% to 57.3%) |

## Twin orders: 1,380, of 1,380 customers

25.1% (23.0% to 27.3%) came back. Saying that of every order would give a log loss of 0.564 (0.540 to 0.587).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.531 (0.499 to 0.563) | 0.628 (0.597 to 0.660) | 0.576 (0.538 to 0.614) | 8.4 (7.9 to 9.1) | -8.4 (-9.0 to -7.9) |
| GBM | 0.663 (0.636 to 0.690) | 0.669 (0.636 to 0.703) | 0.545 (0.510 to 0.580) | 6.7 (6.2 to 7.3) | -6.7 (-7.3 to -6.2) |
| Google | 0.654 (0.628 to 0.683) | 0.667 (0.635 to 0.699) | 0.599 (0.567 to 0.630) | 8.7 (7.8 to 9.8) | +8.6 (+7.4 to +9.7) |
| GBM + Google | 0.722 (0.699 to 0.746) | 0.689 (0.657 to 0.722) | 0.528 (0.497 to 0.561) | 5.2 (4.6 to 5.7) | -5.2 (-5.7 to -4.6) |
| GBM, same formula without Google | 0.663 (0.636 to 0.690) | 0.669 (0.636 to 0.703) | 0.546 (0.512 to 0.582) | 7.1 (6.5 to 7.6) | -7.1 (-7.6 to -6.5) |
| GBM, tables only | 0.537 (0.504 to 0.570) | 0.624 (0.593 to 0.656) | 0.579 (0.540 to 0.617) | 8.7 (8.3 to 9.4) | -8.7 (-9.3 to -8.2) |
| GBM told the facts by hand | 0.790 (0.771 to 0.809) | 0.714 (0.681 to 0.746) | 0.509 (0.481 to 0.539) | 1.5 (1.0 to 2.1) | -1.5 (-2.1 to -0.9) |
| Google, tables only | 0.530 (0.498 to 0.563) | 0.626 (0.594 to 0.660) | 0.575 (0.537 to 0.613) | 7.1 (6.5 to 7.9) | -6.6 (-7.2 to -6.0) |
| Average of GBM and Google | 0.703 (0.678 to 0.728) | 0.684 (0.652 to 0.717) | 0.526 (0.500 to 0.554) | 2.8 (2.1 to 3.5) | +0.9 (+0.1 to +1.6) |
| The product's past return rate | 0.486 (0.453 to 0.520) | 0.608 (0.578 to 0.639) | 0.584 (0.545 to 0.623) | 8.8 (8.3 to 9.4) | -8.8 (-9.4 to -8.3) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.778 (0.751 to 0.805) | 0.469 (0.441 to 0.498) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.133 (-0.150 to -0.117) | -0.041 (-0.056 to -0.026) | +0.030 (+0.022 to +0.039) |
| Regression minus Google | -0.124 (-0.160 to -0.089) | -0.039 (-0.073 to -0.006) | -0.023 (-0.061 to +0.014) |
| Regression minus GBM + Google | -0.191 (-0.212 to -0.173) | -0.061 (-0.080 to -0.043) | +0.047 (+0.036 to +0.059) |
| GBM minus Google | +0.009 (-0.023 to +0.040) | +0.002 (-0.028 to +0.031) | -0.053 (-0.086 to -0.021) |
| GBM minus GBM + Google | -0.059 (-0.066 to -0.052) | -0.020 (-0.027 to -0.013) | +0.017 (+0.012 to +0.021) |
| Google minus GBM + Google | -0.067 (-0.094 to -0.040) | -0.022 (-0.046 to +0.003) | +0.070 (+0.041 to +0.100) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.0% (8.0% to 9.9%) | 17.5% (16.2% to 18.8%) | 30.9% (29.3% to 32.6%) |
| GBM | 10.1% (9.3% to 11.1%) | 20.0% (18.8% to 21.4%) | 36.0% (34.4% to 37.5%) |
| Google | 8.4% (7.5% to 9.2%) | 17.3% (16.1% to 18.5%) | 31.9% (30.6% to 33.6%) |
| GBM + Google | 11.6% (10.7% to 12.3%) | 20.5% (19.6% to 21.9%) | 37.2% (35.9% to 38.6%) |
| GBM, same formula without Google | 10.1% (9.3% to 11.1%) | 20.0% (18.8% to 21.4%) | 36.0% (34.4% to 37.5%) |
| GBM, tables only | 8.7% (7.9% to 9.9%) | 17.4% (16.1% to 18.9%) | 31.6% (29.8% to 33.2%) |
| GBM told the facts by hand | 11.5% (10.9% to 12.4%) | 22.8% (21.8% to 23.8%) | 39.6% (38.3% to 40.9%) |
| Google, tables only | 8.3% (7.3% to 9.4%) | 17.5% (16.2% to 18.8%) | 32.6% (30.8% to 34.0%) |
| Average of GBM and Google | 11.4% (10.5% to 12.3%) | 19.6% (18.6% to 21.0%) | 34.4% (32.8% to 35.7%) |
| The product's past return rate | 8.5% (8.0% to 9.2%) | 16.5% (15.6% to 17.3%) | 30.0% (28.8% to 31.4%) |
| True odds (the ceiling) | 14.6% (14.1% to 15.1%) | 26.6% (25.8% to 27.3%) | 46.0% (45.1% to 47.1%) |

## Twins: 690 pairs, 540 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 540 | All pairs, 690 | The other customer told something that is no problem with this product, 356 | The other customer told only of something that is over, and said so, 93 | The other customer told only of somebody else's problem, 91 | The other customer told nothing on the subject, 150 |
|---|---|---|---|---|---|---|
| Regression | 54.6% (50.4% to 58.8%) | 50.7% (47.0% to 54.5%) | 54.5% (49.3% to 59.6%) | 54.8% (44.7% to 65.6%) | 54.9% (44.7% to 64.8%) | 36.7% (29.3% to 44.7%) |
| GBM | 78.5% (74.9% to 81.8%) | 73.3% (69.9% to 76.5%) | 77.2% (72.6% to 81.5%) | 80.7% (71.5% to 88.2%) | 81.3% (72.1% to 89.0%) | 54.7% (46.7% to 63.3%) |
| Google | 87.2% (84.1% to 90.0%) | 86.4% (83.6% to 88.8%) | 85.7% (81.7% to 89.0%) | 91.4% (83.9% to 96.8%) | 89.0% (80.9% to 94.5%) | 83.3% (76.5% to 89.3%) |
| GBM + Google | 87.6% (84.5% to 90.2%) | 85.1% (82.2% to 87.7%) | 86.2% (82.3% to 89.6%) | 89.2% (81.3% to 95.7%) | 91.2% (83.6% to 96.7%) | 76.0% (68.6% to 82.7%) |
| GBM, same formula without Google | 78.5% (74.9% to 81.8%) | 73.3% (69.9% to 76.5%) | 77.2% (72.6% to 81.5%) | 80.7% (71.5% to 88.2%) | 81.3% (72.1% to 89.0%) | 54.7% (46.7% to 63.3%) |
| GBM, tables only | 55.0% (50.7% to 59.2%) | 50.3% (46.5% to 54.1%) | 53.1% (47.9% to 58.4%) | 60.2% (50.0% to 69.9%) | 57.1% (46.9% to 67.0%) | 33.3% (26.0% to 41.3%) |
| GBM told the facts by hand | 93.9% (91.5% to 95.9%) | 93.3% (91.2% to 95.2%) | 96.9% (94.5% to 98.6%) | 77.4% (67.7% to 86.0%) | 98.9% (94.0% to 100.0%) | 91.3% (85.7% to 95.3%) |
| Google, tables only | 55.9% (51.7% to 60.1%) | 52.0% (48.3% to 55.7%) | 52.2% (46.6% to 57.9%) | 65.6% (54.8% to 75.3%) | 60.4% (50.2% to 70.3%) | 38.0% (30.0% to 46.0%) |
| Average of GBM and Google | 88.7% (85.8% to 91.3%) | 87.1% (84.4% to 89.6%) | 87.1% (83.2% to 90.2%) | 92.5% (85.3% to 96.8%) | 91.2% (83.6% to 96.7%) | 81.3% (74.3% to 87.3%) |
| The product's past return rate | 50.0% (45.8% to 54.2%) | 50.0% (46.3% to 53.7%) | 50.0% (44.8% to 55.2%) | 50.0% (40.0% to 60.0%) | 50.0% (39.9% to 60.1%) | 50.0% (42.1% to 57.9%) |
| True odds (the ceiling) | 97.8% (96.2% to 98.9%) | 97.8% (96.4% to 98.8%) | 98.3% (96.4% to 99.4%) | 98.9% (94.2% to 100.0%) | 94.5% (87.8% to 98.9%) | 98.0% (94.3% to 100.0%) |
| Google, no photos | 84.1% (80.7% to 87.2%) | 82.3% (79.3% to 85.1%) | 81.7% (77.4% to 86.0%) | 90.3% (82.6% to 95.7%) | 86.8% (78.3% to 93.4%) | 76.0% (68.6% to 82.7%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (45.9% to 54.3%) | 50.1% (46.4% to 53.9%) |
| More returns refused | 49.9% (45.7% to 54.1%) | 50.0% (46.3% to 53.7%) |
| More text by the customer | 50.8% (46.6% to 55.0%) | 49.9% (46.2% to 53.6%) |
| More conversations | 50.6% (46.4% to 54.9%) | 49.8% (46.1% to 53.5%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 151 | 0.70 (0.58 to 0.80) | 0.73 (0.62 to 0.82) | 0.38 (0.20 to 0.52) | 0.74 (0.63 to 0.83) |
| Runs into something told in words only | 128 | 0.69 (0.56 to 0.80) | 0.72 (0.59 to 0.82) | 0.35 (0.16 to 0.51) | 0.72 (0.60 to 0.82) |
| Runs into something told by photo only (few) | 3 | -1.00 | -1.00 | -1.00 | -1.00 |
| Runs into something told in words and by photo (few) | 20 | 0.65 (0.24 to 0.88) | 0.73 (0.34 to 0.92) | 0.60 (0.22 to 0.83) | 0.79 (0.43 to 0.95) |
| Runs into something never told | 204 | 0.72 (0.63 to 0.79) | 0.73 (0.64 to 0.80) | 0.69 (0.60 to 0.76) | 0.73 (0.64 to 0.79) |
| Runs into nothing | 7,492 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.84) |
| False lead: told, but said to be over, or no problem here | 639 | 0.84 (0.81 to 0.87) | 0.84 (0.81 to 0.87) | 0.73 (0.68 to 0.77) | 0.84 (0.80 to 0.87) |
| Last contact by email | 2,788 | 0.82 (0.80 to 0.83) | 0.83 (0.81 to 0.84) | 0.75 (0.73 to 0.76) | 0.83 (0.81 to 0.84) |
| Last contact by chat | 1,946 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by phone | 3,113 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,329 | 0.78 (0.75 to 0.80) | 0.79 (0.77 to 0.82) | 0.74 (0.71 to 0.77) | 0.79 (0.76 to 0.82) |
| 2 or 3 conversations | 2,133 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 2,233 | 0.82 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,152 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.88) |
| Was denied a return before | 1,571 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.75 (0.72 to 0.77) | 0.84 (0.83 to 0.86) |
| Told the shop a fact while being denied a return (few) | 38 | 0.65 (0.37 to 0.82) | 0.73 (0.47 to 0.88) | 0.58 (0.28 to 0.76) | 0.73 (0.48 to 0.88) |
| Never denied a return | 6,276 | 0.82 (0.81 to 0.83) | 0.84 (0.83 to 0.84) | 0.76 (0.75 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,632 | 0.84 (0.81 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.74 to 0.79) | 0.85 (0.83 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 13 | 0.62 (0.12 to 0.90) | 0.65 (0.20 to 0.93) | 0.80 (0.51 to 1.00) | 0.68 (0.27 to 0.93) |
| No approved return left unsent | 6,215 | 0.83 (0.82 to 0.84) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 1,004 | 0.76 (0.72 to 0.79) | 0.76 (0.73 to 0.79) | 0.71 (0.67 to 0.74) | 0.76 (0.73 to 0.79) |
| Customer for a year or more | 6,843 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 473 | 0.71 (0.65 to 0.76) | 0.74 (0.69 to 0.79) | 0.62 (0.56 to 0.68) | 0.74 (0.69 to 0.78) |
| On sale for 3 months or more | 7,374 | 0.84 (0.83 to 0.84) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 4,819 | 0.82 (0.80 to 0.83) | 0.83 (0.81 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.81 to 0.84) |
| At least one photo | 3,028 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.76 (0.74 to 0.78) | 0.85 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 626 | 75.9% (72.3% to 79.3%) | 509 | 88.4% (85.3% to 91.2%) | 81.1% (77.5% to 84.7%) |
| told by photo only | 155 | 43.9% (36.1% to 51.7%) | 152 | 78.3% (71.1% to 84.9%) | 46.7% (39.0% to 54.6%) |
| told in words and by photo | 48 | 77.1% (63.3% to 88.7%) | 29 | 93.1% (78.0% to 100.0%) | 75.9% (57.9% to 89.7%) |
| never told | 198 | 2.5% (0.5% to 5.8%) | 0 | - | - |
| told less than 3 months ago | 57 | 68.4% (55.3% to 80.0%) | 30 | 96.7% (83.3% to 100.0%) | 86.7% (70.3% to 96.7%) |
| told 3 to 12 months ago | 193 | 72.0% (65.1% to 78.4%) | 159 | 89.3% (83.5% to 93.7%) | 71.7% (64.2% to 78.6%) |
| told 1 to 2 years ago | 184 | 70.1% (63.1% to 77.0%) | 159 | 84.9% (78.5% to 89.9%) | 78.6% (71.6% to 84.9%) |
| told more than 2 years ago | 395 | 69.1% (64.1% to 73.5%) | 342 | 84.8% (80.6% to 88.6%) | 70.5% (65.4% to 75.0%) |
| told by email | 334 | 67.7% (62.4% to 73.0%) | 293 | 85.7% (81.2% to 89.8%) | 68.6% (63.1% to 73.7%) |
| told by chat | 227 | 64.8% (58.2% to 70.9%) | 178 | 84.8% (78.8% to 89.9%) | 69.1% (62.0% to 75.8%) |
| told by phone | 268 | 77.2% (71.8% to 82.0%) | 219 | 88.6% (83.7% to 92.7%) | 83.1% (77.6% to 88.1%) |
| told no fact while being denied a return | 783 | 69.9% (66.5% to 73.0%) | 650 | 86.8% (84.0% to 89.4%) | 73.1% (69.5% to 76.3%) |
| told a fact while being denied a return | 46 | 71.7% (57.5% to 84.8%) | 40 | 80.0% (65.2% to 92.5%) | 77.5% (62.5% to 87.7%) |
| told no fact about a return approved but never sent | 817 | 70.1% (66.9% to 73.2%) | 682 | 86.8% (84.1% to 89.4%) | 73.2% (69.7% to 76.4%) |
| told a fact about a return approved but never sent (few) | 12 | 58.3% (27.3% to 84.6%) | 8 | 50.0% | 87.5% |
| 1 conversation | 136 | 69.8% (61.7% to 76.9%) | 122 | 86.1% (78.8% to 91.8%) | 77.9% (69.7% to 84.4%) |
| 2 or 3 conversations | 268 | 75.8% (70.3% to 81.3%) | 246 | 86.6% (81.8% to 90.6%) | 71.5% (65.5% to 76.8%) |
| 4 to 7 conversations | 251 | 68.9% (62.9% to 74.5%) | 206 | 87.4% (82.2% to 91.8%) | 78.2% (72.0% to 84.0%) |
| 8 or more conversations | 174 | 62.6% (54.9% to 69.8%) | 116 | 84.5% (76.8% to 90.5%) | 63.8% (54.3% to 72.4%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 66 | 9.1% (3.0% to 18.5%) | 39 | 66.7% (51.0% to 79.5%) | 87.2% (73.3% to 97.4%) | 135 | 1.5% (0.0% to 7.9%) |
| petite | 62 | 58.1% (45.5% to 71.0%) | 45 | 86.7% (73.8% to 95.6%) | 66.7% (51.1% to 80.0%) | 69 | 11.6% (4.5% to 21.3%) |
| tall | 55 | 63.6% (49.9% to 76.8%) | 36 | 83.3% (68.1% to 94.4%) | 72.2% (56.0% to 86.1%) | 45 | 2.2% (0.0% to 11.6%) |
| iphone_home | 44 | 77.3% (63.0% to 88.6%) | 40 | 87.5% (73.9% to 97.5%) | 95.0% (83.5% to 100.0%) | 62 | 1.6% (0.0% to 8.6%) |
| hates_assembly | 42 | 54.8% (40.0% to 69.0%) | 41 | 75.6% (60.7% to 87.8%) | 68.3% (53.0% to 80.5%) | 14 | 0.0% (0.0% to 21.5%) |
| hates_synthetics | 35 | 71.4% (54.8% to 86.1%) | 29 | 93.1% (78.0% to 100.0%) | 86.2% (69.4% to 96.5%) | 91 | 4.4% (1.0% to 10.9%) |
| android_home | 32 | 90.6% (75.8% to 100.0%) | 29 | 96.5% (82.8% to 100.0%) | 96.5% (82.8% to 100.0%) | 48 | 0.0% (0.0% to 7.4%) |
| wide_feet | 32 | 100.0% (89.0% to 100.0%) | 25 | 92.0% (75.0% to 100.0%) | 64.0% (44.0% to 84.0%) | 39 | 10.3% (2.4% to 23.7%) |
| no_apps | 31 | 93.5% (79.3% to 100.0%) | 31 | 100.0% (89.0% to 100.0%) | 96.8% (83.8% to 100.0%) | 20 | 5.0% (0.0% to 23.6%) |
| wool_itch | 31 | 93.5% (79.3% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 56.5% (36.8% to 78.3%) | 70 | 1.4% (0.0% to 7.7%) |
| tiny_counter (few) | 25 | 60.0% (40.0% to 80.0%) | 24 | 75.0% (55.1% to 91.7%) | 70.8% (50.0% to 87.5%) | 28 | 0.0% (0.0% to 12.1%) |
| sleeps_hot (few) | 24 | 95.8% (79.8% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 78.3% (58.1% to 91.3%) | 14 | 7.1% (0.0% to 31.5%) |
| low_sugar (few) | 22 | 86.4% (66.7% to 100.0%) | 17 | 100.0% (81.6% to 100.0%) | 64.7% (41.2% to 88.2%) | 17 | 0.0% (0.0% to 19.4%) |
| vegan (few) | 22 | 95.5% (78.2% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 100.0% (79.6% to 100.0%) | 36 | 8.3% (0.0% to 21.8%) |
| between_sizes (few) | 21 | 71.4% (50.0% to 90.5%) | 18 | 83.3% (60.8% to 100.0%) | 72.2% (49.1% to 88.9%) | 68 | 13.2% (5.7% to 24.1%) |
| helps_parent (few) | 21 | 9.5% (0.0% to 28.9%) | 19 | 57.9% (36.3% to 79.0%) | 52.6% (31.6% to 73.7%) | 37 | 0.0% (0.0% to 10.4%) |
| no_drilling (few) | 21 | 100.0% (84.5% to 100.0%) | 19 | 94.7% (75.4% to 100.0%) | 73.7% (51.2% to 89.5%) | 21 | 0.0% (0.0% to 15.5%) |
| partner_vetoes (few) | 21 | 38.1% (18.2% to 60.1%) | 13 | 92.3% (66.7% to 100.0%) | 69.2% (42.4% to 92.3%) | 50 | 0.0% (0.0% to 8.0%) |
| small_hands (few) | 21 | 81.0% (60.0% to 95.2%) | 20 | 90.0% (69.9% to 100.0%) | 65.0% (43.3% to 85.0%) | 9 | 0.0% |
| induction_hob (few) | 17 | 100.0% (81.6% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 50.0% (25.0% to 75.0%) | 22 | 0.0% (0.0% to 15.5%) |
| fragrance_sensitive (few) | 15 | 100.0% (79.6% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 58.3% (31.9% to 83.3%) | 17 | 0.0% (0.0% to 19.4%) |
| nickel_allergy (few) | 14 | 92.9% (68.5% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 41.7% (16.7% to 68.0%) | 10 | 0.0% (0.0% to 27.8%) |
| no_outdoor_space (few) | 14 | 100.0% (78.5% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| no_plastic_food (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 84.6% (57.8% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| back_injury (few) | 12 | 91.7% (64.6% to 100.0%) | 11 | 81.8% (52.3% to 100.0%) | 54.5% (27.3% to 81.8%) | 18 | 11.1% (0.0% to 32.8%) |
| gluten_free (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 81.8% (52.3% to 100.0%) | 12 | 0.0% (0.0% to 24.2%) |
| one_event (few) | 12 | 16.7% (0.0% to 44.8%) | 12 | 75.0% (46.8% to 100.0%) | 41.7% (16.7% to 75.0%) | 24 | 0.0% (0.0% to 15.5%) |
| big_dog (few) | 11 | 90.9% (62.3% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 13 | 0.0% (0.0% to 24.2%) |
| old_wiring (few) | 11 | 45.5% (18.2% to 72.7%) | 11 | 81.8% (52.3% to 100.0%) | 63.6% (35.4% to 90.9%) | 13 | 0.0% (0.0% to 22.8%) |
| heavy_chewer (few) | 10 | 70.0% (39.7% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 50.0% (20.0% to 80.0%) | 16 | 6.2% (0.0% to 28.3%) |
| picky_cat (few) | 10 | 50.0% (20.0% to 80.0%) | 9 | 66.7% | 77.8% | 16 | 12.5% (0.0% to 37.0%) |
| small_apartment (few) | 9 | 77.8% | 8 | 100.0% | 100.0% | 18 | 5.6% (0.0% to 25.8%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 4 | 0.0% |
| low_vision (few) | 8 | 75.0% | 7 | 71.4% | 42.9% | 14 | 0.0% (0.0% to 22.8%) |
| narrow_feet (few) | 8 | 75.0% | 8 | 87.5% | 50.0% | 22 | 0.0% (0.0% to 15.5%) |
| noise_sensitive (few) | 8 | 75.0% | 7 | 85.7% | 57.1% | 14 | 0.0% (0.0% to 21.5%) |
| mouthing_toddler (few) | 6 | 33.3% | 6 | 66.7% | 83.3% | 14 | 0.0% (0.0% to 22.8%) |
| big_head (few) | 5 | 100.0% | 5 | 100.0% | 80.0% | 4 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 7 | 42.9% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 10 | 0.0% (0.0% to 27.8%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 9 | 11.1% |
| wrist_injury (few) | 0 | - | 0 | - | - | 3 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 7,449 | 139 | 0.947 (0.929 to 0.963) | 57.6% (48.5% to 66.7%) | 1.0% (0.8% to 1.3%) |
| twins | 1,380 | 690 | 0.929 (0.914 to 0.943) | 72.5% (69.0% to 75.7%) | 3.0% (1.7% to 4.6%) |

### What the photos add

Everyday orders with a photo in view, 3,027: ranking score 0.762 (0.744 to 0.780) with photos, 0.772 (0.754 to 0.789) without, difference -0.010 (-0.015 to -0.004).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 509 | 88.4% (85.3% to 91.0%) | 88.4% (85.3% to 91.0%) | +0.0 (-1.0 to +1.0) |
| told by photo only | 152 | 78.3% (71.1% to 84.9%) | 59.9% (51.9% to 67.8%) | +18.4 (+11.4 to +25.7) |
| told in words and by photo (few) | 29 | 93.1% (78.0% to 100.0%) | 93.1% (78.0% to 100.0%) | +0.0 (-13.5 to +13.5) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 184 | 150 | -0.01 (-0.12 to +0.11) | +0.02 (-0.07 to +0.12) | -0.03 (-0.12 to +0.07) |
| twins, over or somebody else's, against all others | 184 | 506 | -0.10 (-0.20 to -0.01) | -0.05 (-0.13 to +0.02) | -0.10 (-0.17 to -0.02) |
| twins, over | 93 | 150 | -0.05 (-0.19 to +0.09) | +0.06 (-0.06 to +0.16) | -0.03 (-0.14 to +0.07) |
| twins, somebody else's | 91 | 150 | +0.04 (-0.10 to +0.18) | -0.01 (-0.13 to +0.11) | -0.02 (-0.14 to +0.10) |
| twins, no problem with this product | 356 | 150 | +0.14 (+0.04 to +0.24) | +0.11 (+0.01 to +0.20) | +0.10 (+0.00 to +0.19) |
| everyday, any | 593 | 6519 | +0.09 (+0.03 to +0.16) | +0.05 (-0.00 to +0.10) | +0.05 (-0.00 to +0.10) |
| everyday, over | 23 | 6519 | +0.06 (-0.18 to +0.31) | +0.19 (-0.00 to +0.42) | +0.14 (-0.02 to +0.33) |
| everyday, no problem with this product | 573 | 6519 | +0.09 (+0.03 to +0.16) | +0.05 (-0.00 to +0.09) | +0.05 (-0.00 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 9,227 | 0 | 0 | 64,291,133 | 5,261 | 41,510 | 0.63 |
| test | tables | 9,231 | 0 | 0 | 38,500,046 | 3,282 | 25,240 | 0.48 |
| test | no_photos | 3,583 | 0 | 0 | 32,663,640 | 7,830 | 39,870 | 0.58 |
| past | messy | 4,753 | 0 | 0 | 20,031,314 | 3,160 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KVN5B3MJAZW | TV Stand for up to 65 in, Storage Cabinets | 24% | 28% | 46% | 31% | 36% | no |
| Twins: told by photo only | K7V2KNSEPJF | Reversible Belt with Metal Buckle | 13% | 13% | 31% | 16% | 34% | no |
| Twins: told something that is no problem with this product | KKCENZQMVXT | Men's Wrinkle-Free Dress Shirt, French Cuff | 16% | 16% | 20% | 16% | 9% | no |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 17% | 26% | no |
| Twins: told nothing on the subject | KSGHKRY7AMZ | Ergonomic Mesh Office Chair with Headrest | 13% | 12% | 15% | 12% | 9% | no |
| Everyday: runs into something told in words | KJF5GXE4EB6 | Vegan Leather Lace-Up Boots | 29% | 30% | 39% | 30% | 53% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 28% | 31% | yes |
| Everyday: runs into something never told | KN87K78Z99M | Memory Foam House Slippers | 25% | 22% | 28% | 22% | 44% | yes |
| Everyday: a false lead | KZQMV6XTAYY | Women's Half-Zip Fleece Pullover | 24% | 19% | 13% | 19% | 24% | no |
| Everyday: runs into nothing and came back | KY9SN5XNVQW | Tabletop Charcoal Grill, 14 in | 16% | 15% | 20% | 15% | 23% | yes |
| Everyday: runs into nothing and was kept | K2TYP6P7Z5K | Scented Candle Trio, Amber, Fig Leaf, Smoke | 9% | 10% | 11% | 10% | 12% | no |
| All test orders: the customer told a fact while being denied a return | KBW3CM79J4V | World Spice Collection, 20 Jars | 5% | 3% | 26% | 4% | 2% | no |
