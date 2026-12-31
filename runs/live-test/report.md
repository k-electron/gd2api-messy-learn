# Report: live-test

> **PROVISIONAL: 8,074 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 4,147 of 9,410 past orders.**

Made 2026-12-31 00:03 UTC from 8,074 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.080 (-0.088 to -0.071), n = 6,882 of 3,230 customers<br>What M1 can show is limited: 133 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.011 to 0.018) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.080 (-0.088 to -0.071), n = 6,882 of 3,230 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 6,882 of 3,230 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.006 to +0.004). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.018), n = 6,882 of 3,230 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.9% (83.5% to 89.8%), n = 472<br>Google minus GBM, hard twins: right twins +8.5 (+4.2 to +12.6) points, n = 472<br>Hard pairs whose other customer told of something harmless here, 311: Google 85.2% (80.8% to 89.1%), GBM 77.2% (72.2% to 82.0%).<br>Hard pairs whose other customer told of something over, and said so, 80: Google 91.2% (83.0% to 97.5%), GBM 80.0% (70.0% to 88.8%).<br>Of these, an agent answered that it does not stand in the way, 46: Google 89.1% (77.0% to 97.8%), GBM 73.9% (59.7% to 87.0%).<br>Of these, an agent did not answer that it does not stand in the way, 34: Google 94.1% (80.9% to 100.0%), GBM 88.2% (73.4% to 97.1%).<br>Hard pairs whose other customer told of somebody else's problem, 81: Google 88.9% (80.2% to 95.1%), GBM 81.5% (71.7% to 88.9%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (3.1 to 3.8) points, n = 6,882 of 3,230 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+3.1 to +3.8) points, n = 6,882 of 3,230 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 80.0% (70.0% to 88.8%), n = 80<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 67.5% (56.6% to 77.5%), n = 80<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +12.5 (+4.4 to +20.7) points, n = 80<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 80 pairs: 80.0% (70.0% to 88.8%) with photos, 67.5% (56.6% to 77.5%) without. The photos move Google from the wrong customer to the right one in 11 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 49 pairs remain without the 31 in which a customer's words describe another view than the picture: 77.5% (64.1% to 87.8%) with photos, 65.3% (51.0% to 79.6%) without. The photos move Google from the wrong customer to the right one in 7 pairs and from the right one to the wrong one in 1.<br>All 89 hard pairs told by photo only: 82.0% (72.8% to 89.9%) with photos, 69.7% (59.5% to 79.8%) without. The photos move Google from the wrong customer to the right one in 12 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.1% (44.7% to 65.0%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.022 (-0.143 to 0.102), n = 124 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.000 (-0.002 to +0.002), n = 6,882 of 3,230 customers<br>The gain is too small to matter. |

## Everyday orders: 6,882, of 3,230 customers

Orders of one customer are alike, so they tell as much as 4,678 independent orders would about the true odds, and as 6,381 about what came back.

14.2% (13.4% to 15.1%) came back. Saying that of every order would give a log loss of 0.409 (0.394 to 0.425).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.827 (0.817 to 0.836) | 0.744 (0.727 to 0.759) | 0.361 (0.347 to 0.376) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM | 0.837 (0.828 to 0.846) | 0.747 (0.730 to 0.763) | 0.359 (0.346 to 0.374) | 0.4 (0.3 to 0.7) | +0.3 (-0.0 to +0.5) |
| Google | 0.757 (0.745 to 0.770) | 0.721 (0.703 to 0.737) | 0.380 (0.366 to 0.395) | 3.5 (3.1 to 3.8) | +3.5 (+3.1 to +3.8) |
| GBM + Google | 0.837 (0.827 to 0.845) | 0.747 (0.730 to 0.762) | 0.360 (0.346 to 0.375) | 0.8 (0.6 to 1.1) | +0.0 (-0.3 to +0.3) |
| GBM, same formula without Google | 0.837 (0.828 to 0.846) | 0.747 (0.730 to 0.763) | 0.360 (0.346 to 0.375) | 0.7 (0.5 to 1.0) | -0.1 (-0.4 to +0.2) |
| GBM, tables only | 0.837 (0.828 to 0.846) | 0.745 (0.728 to 0.760) | 0.361 (0.347 to 0.375) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM told the facts by hand | 0.839 (0.830 to 0.848) | 0.751 (0.734 to 0.766) | 0.357 (0.344 to 0.372) | 0.4 (0.3 to 0.7) | +0.3 (-0.0 to +0.5) |
| Google, tables only | 0.781 (0.769 to 0.792) | 0.725 (0.708 to 0.741) | 0.371 (0.357 to 0.386) | 1.3 (1.0 to 1.6) | +1.2 (+0.9 to +1.5) |
| Average of GBM and Google | 0.813 (0.802 to 0.823) | 0.738 (0.721 to 0.754) | 0.365 (0.352 to 0.379) | 1.9 (1.6 to 2.2) | +1.9 (+1.5 to +2.2) |
| The product's past return rate | 0.765 (0.752 to 0.777) | 0.721 (0.704 to 0.737) | 0.371 (0.357 to 0.386) | 0.2 (0.2 to 0.6) | +0.2 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.807 (0.792 to 0.822) | 0.321 (0.307 to 0.336) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.014 to -0.008) | -0.004 (-0.007 to -0.000) | +0.002 (+0.000 to +0.003) |
| Regression minus Google | +0.069 (+0.060 to +0.078) | +0.022 (+0.014 to +0.031) | -0.019 (-0.024 to -0.014) |
| Regression minus GBM + Google | -0.010 (-0.013 to -0.007) | -0.003 (-0.007 to +0.000) | +0.001 (-0.001 to +0.003) |
| GBM minus Google | +0.080 (+0.071 to +0.088) | +0.026 (+0.018 to +0.034) | -0.021 (-0.026 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.002) | -0.001 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.079 (-0.086 to -0.071) | -0.026 (-0.033 to -0.018) | +0.020 (+0.016 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.4% (14.6% to 16.2%) | 27.8% (26.8% to 28.8%) | 46.1% (44.9% to 47.2%) |
| GBM | 16.2% (15.3% to 17.1%) | 28.3% (27.3% to 29.4%) | 47.0% (45.9% to 48.2%) |
| Google | 14.0% (13.2% to 14.9%) | 25.9% (24.9% to 27.1%) | 43.4% (42.1% to 44.6%) |
| GBM + Google | 16.2% (15.4% to 17.1%) | 28.3% (27.2% to 29.3%) | 46.9% (45.8% to 48.1%) |
| GBM, same formula without Google | 16.2% (15.3% to 17.1%) | 28.3% (27.3% to 29.4%) | 47.0% (45.9% to 48.2%) |
| GBM, tables only | 15.9% (15.1% to 16.8%) | 27.9% (27.0% to 29.0%) | 46.5% (45.4% to 47.6%) |
| GBM told the facts by hand | 16.7% (15.9% to 17.6%) | 28.5% (27.6% to 29.6%) | 47.3% (46.2% to 48.4%) |
| Google, tables only | 14.9% (14.1% to 15.6%) | 26.2% (25.2% to 27.3%) | 44.3% (43.1% to 45.5%) |
| Average of GBM and Google | 15.7% (14.9% to 16.5%) | 27.3% (26.3% to 28.4%) | 46.0% (44.7% to 47.1%) |
| The product's past return rate | 12.9% (12.0% to 13.8%) | 23.9% (22.9% to 25.0%) | 42.6% (41.5% to 43.8%) |
| True odds (the ceiling) | 24.9% (24.3% to 25.4%) | 39.0% (38.2% to 39.7%) | 56.5% (55.7% to 57.3%) |

## Twin orders: 1,192, of 1,192 customers

25.4% (23.2% to 27.6%) came back. Saying that of every order would give a log loss of 0.567 (0.542 to 0.590).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.536 (0.499 to 0.572) | 0.624 (0.590 to 0.656) | 0.581 (0.541 to 0.621) | 8.6 (8.0 to 9.3) | -8.6 (-9.2 to -8.0) |
| GBM | 0.672 (0.643 to 0.701) | 0.666 (0.632 to 0.699) | 0.550 (0.514 to 0.586) | 6.9 (6.3 to 7.5) | -6.9 (-7.5 to -6.3) |
| Google | 0.647 (0.616 to 0.678) | 0.664 (0.630 to 0.698) | 0.606 (0.574 to 0.640) | 8.8 (7.8 to 10.1) | +8.5 (+7.2 to +9.7) |
| GBM + Google | 0.729 (0.703 to 0.754) | 0.685 (0.651 to 0.718) | 0.534 (0.501 to 0.568) | 5.7 (5.1 to 6.3) | -5.7 (-6.3 to -5.1) |
| GBM, same formula without Google | 0.672 (0.643 to 0.701) | 0.666 (0.632 to 0.699) | 0.552 (0.515 to 0.588) | 7.5 (6.9 to 8.1) | -7.5 (-8.1 to -6.9) |
| GBM, tables only | 0.543 (0.505 to 0.578) | 0.620 (0.587 to 0.654) | 0.584 (0.542 to 0.625) | 8.9 (8.4 to 9.6) | -8.9 (-9.5 to -8.3) |
| GBM told the facts by hand | 0.799 (0.778 to 0.819) | 0.710 (0.677 to 0.743) | 0.514 (0.485 to 0.544) | 1.7 (1.2 to 2.4) | -1.7 (-2.3 to -1.1) |
| Google, tables only | 0.538 (0.501 to 0.573) | 0.623 (0.588 to 0.657) | 0.581 (0.541 to 0.621) | 7.2 (6.5 to 8.0) | -6.7 (-7.4 to -6.0) |
| Average of GBM and Google | 0.700 (0.669 to 0.726) | 0.681 (0.648 to 0.714) | 0.531 (0.502 to 0.560) | 3.0 (2.3 to 3.8) | +0.8 (-0.1 to +1.6) |
| The product's past return rate | 0.487 (0.449 to 0.522) | 0.603 (0.569 to 0.635) | 0.590 (0.549 to 0.630) | 9.0 (8.3 to 9.6) | -9.0 (-9.6 to -8.3) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.776 (0.744 to 0.805) | 0.473 (0.443 to 0.504) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.136 (-0.155 to -0.120) | -0.043 (-0.057 to -0.028) | +0.031 (+0.023 to +0.040) |
| Regression minus Google | -0.111 (-0.152 to -0.070) | -0.041 (-0.076 to -0.005) | -0.025 (-0.065 to +0.016) |
| Regression minus GBM + Google | -0.193 (-0.215 to -0.173) | -0.062 (-0.080 to -0.043) | +0.047 (+0.036 to +0.058) |
| GBM minus Google | +0.026 (-0.009 to +0.060) | +0.002 (-0.030 to +0.034) | -0.056 (-0.091 to -0.021) |
| GBM minus GBM + Google | -0.057 (-0.064 to -0.049) | -0.019 (-0.027 to -0.012) | +0.016 (+0.011 to +0.021) |
| Google minus GBM + Google | -0.082 (-0.112 to -0.052) | -0.021 (-0.047 to +0.004) | +0.072 (+0.041 to +0.103) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.2% (8.0% to 10.1%) | 17.5% (16.1% to 18.9%) | 30.6% (28.9% to 32.4%) |
| GBM | 10.3% (9.3% to 11.1%) | 20.2% (19.0% to 21.7%) | 35.9% (34.3% to 37.5%) |
| Google | 8.3% (7.4% to 9.2%) | 17.1% (15.8% to 18.3%) | 31.4% (29.9% to 33.1%) |
| GBM + Google | 11.5% (10.4% to 12.2%) | 20.6% (19.5% to 22.1%) | 37.1% (35.7% to 38.7%) |
| GBM, same formula without Google | 10.3% (9.3% to 11.1%) | 20.2% (19.0% to 21.7%) | 35.9% (34.3% to 37.5%) |
| GBM, tables only | 9.0% (8.0% to 10.1%) | 17.4% (15.9% to 18.9%) | 31.1% (29.3% to 32.9%) |
| GBM told the facts by hand | 11.6% (10.8% to 12.5%) | 22.8% (21.7% to 23.9%) | 39.7% (38.3% to 41.2%) |
| Google, tables only | 8.1% (7.0% to 9.3%) | 17.2% (15.9% to 18.6%) | 32.2% (30.6% to 34.1%) |
| Average of GBM and Google | 11.4% (10.4% to 12.2%) | 19.6% (18.2% to 20.8%) | 34.1% (32.4% to 35.5%) |
| The product's past return rate | 8.6% (8.1% to 9.4%) | 16.3% (15.4% to 17.3%) | 29.7% (28.4% to 31.3%) |
| True odds (the ceiling) | 14.4% (13.9% to 15.0%) | 26.4% (25.6% to 27.2%) | 45.9% (44.8% to 46.9%) |

## Twins: 596 pairs, 472 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 472 | All pairs, 596 | The other customer told something that is no problem with this product, 311 | The other customer told only of something that is over, and said so, 80 | The other customer told only of somebody else's problem, 81 | The other customer told nothing on the subject, 124 |
|---|---|---|---|---|---|---|
| Regression | 54.4% (49.9% to 58.9%) | 51.0% (47.0% to 55.0%) | 54.3% (48.8% to 60.1%) | 53.8% (42.5% to 65.0%) | 55.6% (44.4% to 65.9%) | 37.9% (29.0% to 46.8%) |
| GBM | 78.4% (74.5% to 82.2%) | 73.7% (70.0% to 77.2%) | 77.2% (72.2% to 81.7%) | 80.0% (70.0% to 88.8%) | 81.5% (71.7% to 88.9%) | 55.6% (46.0% to 64.5%) |
| Google | 86.9% (83.5% to 89.8%) | 85.9% (82.9% to 88.8%) | 85.2% (80.8% to 89.1%) | 91.2% (83.0% to 97.5%) | 88.9% (80.2% to 95.1%) | 82.3% (74.6% to 88.7%) |
| GBM + Google | 87.5% (84.2% to 90.5%) | 84.9% (81.8% to 87.8%) | 86.2% (81.9% to 90.0%) | 87.5% (78.5% to 95.0%) | 92.6% (84.8% to 97.5%) | 75.0% (66.7% to 82.3%) |
| GBM, same formula without Google | 78.4% (74.5% to 82.2%) | 73.7% (70.0% to 77.2%) | 77.2% (72.2% to 81.7%) | 80.0% (70.0% to 88.8%) | 81.5% (71.7% to 88.9%) | 55.6% (46.0% to 64.5%) |
| GBM, tables only | 55.1% (50.4% to 59.5%) | 51.0% (47.0% to 55.2%) | 52.7% (47.2% to 58.5%) | 60.0% (48.8% to 72.5%) | 59.3% (48.1% to 70.4%) | 35.5% (26.6% to 44.4%) |
| GBM told the facts by hand | 94.1% (91.6% to 96.2%) | 93.3% (91.0% to 95.1%) | 97.4% (95.0% to 99.0%) | 76.2% (65.9% to 85.0%) | 98.8% (93.3% to 100.0%) | 90.3% (83.8% to 95.2%) |
| Google, tables only | 56.4% (51.7% to 61.0%) | 52.5% (48.5% to 56.5%) | 52.7% (46.9% to 58.2%) | 63.7% (52.5% to 73.8%) | 63.0% (51.8% to 74.1%) | 37.9% (29.8% to 46.7%) |
| Average of GBM and Google | 88.3% (85.1% to 91.3%) | 86.6% (83.6% to 89.3%) | 86.5% (82.2% to 90.0%) | 92.5% (84.6% to 97.5%) | 91.4% (83.2% to 96.3%) | 79.8% (71.9% to 86.3%) |
| The product's past return rate | 50.0% (45.5% to 54.5%) | 50.0% (46.0% to 54.0%) | 50.0% (44.5% to 55.5%) | 50.0% (39.3% to 60.7%) | 50.0% (39.4% to 60.6%) | 50.0% (41.3% to 58.7%) |
| True odds (the ceiling) | 97.7% (95.9% to 98.9%) | 97.7% (96.1% to 98.8%) | 98.4% (96.3% to 99.7%) | 98.8% (93.2% to 100.0%) | 93.8% (86.4% to 98.8%) | 97.6% (93.1% to 100.0%) |
| Google, no photos | 84.3% (80.7% to 87.7%) | 82.0% (78.8% to 85.2%) | 81.7% (77.0% to 86.2%) | 90.0% (81.5% to 96.2%) | 88.9% (80.2% to 95.1%) | 73.4% (65.0% to 80.7%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (45.6% to 54.6%) | 50.2% (46.2% to 54.2%) |
| More returns refused | 49.9% (45.4% to 54.4%) | 50.0% (46.0% to 54.0%) |
| More text by the customer | 51.6% (47.0% to 56.1%) | 50.9% (46.9% to 54.9%) |
| More conversations | 50.8% (46.4% to 55.3%) | 49.8% (45.8% to 53.8%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 133 | 0.71 (0.59 to 0.81) | 0.73 (0.61 to 0.82) | 0.39 (0.21 to 0.54) | 0.74 (0.63 to 0.83) |
| Runs into something told in words only | 111 | 0.70 (0.56 to 0.81) | 0.71 (0.57 to 0.82) | 0.35 (0.14 to 0.51) | 0.71 (0.58 to 0.82) |
| Runs into something told by photo only (few) | 3 | -1.00 | -1.00 | -1.00 | -1.00 |
| Runs into something told in words and by photo (few) | 19 | 0.63 (0.17 to 0.88) | 0.69 (0.25 to 0.92) | 0.63 (0.21 to 0.84) | 0.77 (0.39 to 0.96) |
| Runs into something never told | 178 | 0.72 (0.63 to 0.80) | 0.73 (0.63 to 0.80) | 0.68 (0.58 to 0.76) | 0.73 (0.64 to 0.81) |
| Runs into nothing | 6,571 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 574 | 0.84 (0.80 to 0.87) | 0.84 (0.81 to 0.87) | 0.73 (0.68 to 0.77) | 0.84 (0.80 to 0.87) |
| Last contact by email | 2,448 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 1,705 | 0.81 (0.79 to 0.83) | 0.83 (0.81 to 0.84) | 0.74 (0.72 to 0.77) | 0.82 (0.80 to 0.84) |
| Last contact by phone | 2,729 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,161 | 0.78 (0.75 to 0.81) | 0.80 (0.77 to 0.82) | 0.75 (0.72 to 0.78) | 0.80 (0.77 to 0.82) |
| 2 or 3 conversations | 1,888 | 0.82 (0.81 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 1,961 | 0.82 (0.80 to 0.83) | 0.83 (0.82 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.82 to 0.85) |
| 8 or more conversations | 1,872 | 0.87 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.78 (0.76 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,358 | 0.84 (0.82 to 0.86) | 0.84 (0.83 to 0.86) | 0.75 (0.71 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return (few) | 35 | 0.64 (0.31 to 0.83) | 0.73 (0.43 to 0.88) | 0.59 (0.29 to 0.78) | 0.73 (0.44 to 0.88) |
| Never denied a return | 5,524 | 0.82 (0.81 to 0.83) | 0.84 (0.82 to 0.84) | 0.76 (0.75 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,445 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.80) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 10 | 0.58 | 0.64 | 0.85 | 0.67 |
| No approved return left unsent | 5,437 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 875 | 0.76 (0.72 to 0.79) | 0.76 (0.73 to 0.79) | 0.70 (0.66 to 0.74) | 0.76 (0.73 to 0.79) |
| Customer for a year or more | 6,007 | 0.83 (0.82 to 0.84) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.78) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 407 | 0.70 (0.64 to 0.75) | 0.74 (0.68 to 0.78) | 0.62 (0.55 to 0.68) | 0.73 (0.68 to 0.78) |
| On sale for 3 months or more | 6,475 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 4,228 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.81 to 0.83) |
| At least one photo | 2,654 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 546 | 75.8% (72.0% to 79.6%) | 445 | 87.9% (84.5% to 90.8%) | 81.1% (77.2% to 84.9%) |
| told by photo only | 128 | 39.8% (31.8% to 48.5%) | 125 | 77.6% (69.5% to 84.0%) | 45.6% (36.8% to 54.4%) |
| told in words and by photo | 44 | 77.3% (62.8% to 88.9%) | 26 | 92.3% (75.9% to 100.0%) | 80.8% (62.1% to 92.3%) |
| never told | 173 | 2.9% (0.6% to 6.6%) | 0 | - | - |
| told less than 3 months ago | 54 | 66.7% (51.9% to 79.6%) | 27 | 96.3% (81.7% to 100.0%) | 85.2% (67.5% to 96.3%) |
| told 3 to 12 months ago | 163 | 73.0% (65.5% to 79.9%) | 137 | 89.0% (82.7% to 94.2%) | 73.0% (65.0% to 80.3%) |
| told 1 to 2 years ago | 159 | 69.2% (61.6% to 76.1%) | 137 | 84.7% (77.7% to 90.5%) | 77.4% (69.7% to 84.7%) |
| told more than 2 years ago | 342 | 68.4% (62.9% to 73.4%) | 295 | 84.1% (79.5% to 88.1%) | 71.2% (65.8% to 76.1%) |
| told by email | 294 | 66.3% (60.7% to 71.9%) | 256 | 85.2% (80.3% to 89.5%) | 69.5% (63.6% to 75.4%) |
| told by chat | 195 | 64.1% (57.1% to 70.5%) | 151 | 84.1% (77.4% to 89.4%) | 69.5% (61.8% to 76.3%) |
| told by phone | 229 | 78.2% (72.4% to 83.0%) | 189 | 88.4% (83.0% to 93.1%) | 82.5% (76.5% to 87.8%) |
| told no fact while being denied a return | 682 | 69.3% (65.7% to 73.1%) | 565 | 86.4% (83.3% to 89.2%) | 73.3% (69.4% to 76.8%) |
| told a fact while being denied a return | 36 | 72.2% (55.6% to 86.1%) | 31 | 77.4% (60.2% to 90.3%) | 80.7% (63.7% to 93.5%) |
| told no fact about a return approved but never sent | 709 | 69.5% (66.0% to 72.9%) | 591 | 86.1% (83.1% to 88.7%) | 73.6% (69.9% to 77.3%) |
| told a fact about a return approved but never sent (few) | 9 | 66.7% | 5 | 60.0% | 80.0% |
| 1 conversation | 115 | 71.3% (62.5% to 79.1%) | 102 | 87.2% (79.4% to 93.1%) | 77.5% (68.4% to 85.3%) |
| 2 or 3 conversations | 231 | 75.3% (69.4% to 80.5%) | 213 | 85.0% (79.6% to 89.7%) | 71.8% (65.4% to 77.5%) |
| 4 to 7 conversations | 220 | 67.7% (61.1% to 74.1%) | 179 | 87.7% (82.1% to 92.2%) | 79.9% (73.4% to 85.5%) |
| 8 or more conversations | 152 | 61.8% (53.6% to 70.4%) | 102 | 83.3% (74.9% to 90.2%) | 62.7% (52.9% to 71.6%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 59 | 8.5% (1.7% to 18.4%) | 35 | 68.6% (52.0% to 82.9%) | 85.7% (70.6% to 97.1%) | 120 | 1.7% (0.0% to 8.8%) |
| petite | 54 | 59.3% (45.8% to 72.2%) | 40 | 85.0% (70.9% to 95.0%) | 67.5% (52.0% to 82.5%) | 65 | 12.3% (4.7% to 22.6%) |
| tall | 51 | 60.8% (46.7% to 73.3%) | 35 | 82.9% (67.3% to 94.3%) | 71.4% (54.9% to 85.7%) | 40 | 0.0% (0.0% to 9.2%) |
| iphone_home | 39 | 74.4% (58.9% to 87.2%) | 35 | 88.6% (74.1% to 97.1%) | 94.3% (81.4% to 100.0%) | 54 | 0.0% (0.0% to 6.6%) |
| hates_assembly | 34 | 52.9% (35.3% to 68.5%) | 33 | 72.7% (54.5% to 87.9%) | 63.6% (46.6% to 78.8%) | 11 | 0.0% (0.0% to 25.9%) |
| hates_synthetics | 31 | 74.2% (56.5% to 87.5%) | 25 | 96.0% (80.5% to 100.0%) | 88.0% (70.0% to 100.0%) | 81 | 4.9% (1.2% to 12.1%) |
| android_home (few) | 28 | 92.9% (77.3% to 100.0%) | 26 | 96.2% (81.1% to 100.0%) | 100.0% (87.1% to 100.0%) | 40 | 0.0% (0.0% to 8.8%) |
| no_apps (few) | 28 | 92.9% (77.3% to 100.0%) | 28 | 100.0% (87.9% to 100.0%) | 96.4% (82.3% to 100.0%) | 16 | 6.2% (0.0% to 28.3%) |
| wide_feet (few) | 28 | 100.0% (87.9% to 100.0%) | 22 | 90.9% (72.2% to 100.0%) | 63.6% (40.9% to 81.8%) | 35 | 5.7% (0.0% to 18.7%) |
| wool_itch (few) | 25 | 92.0% (75.0% to 100.0%) | 18 | 94.4% (74.2% to 100.0%) | 61.1% (38.6% to 83.3%) | 63 | 1.6% (0.0% to 8.5%) |
| tiny_counter (few) | 24 | 62.5% (41.7% to 79.2%) | 23 | 73.9% (53.5% to 91.3%) | 69.6% (49.1% to 87.0%) | 26 | 0.0% (0.0% to 12.9%) |
| low_sugar (few) | 21 | 85.7% (65.4% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 62.5% (37.5% to 87.5%) | 15 | 0.0% (0.0% to 21.5%) |
| sleeps_hot (few) | 20 | 95.0% (76.4% to 100.0%) | 19 | 94.7% (75.4% to 100.0%) | 73.7% (51.2% to 89.5%) | 13 | 7.7% (0.0% to 33.3%) |
| helps_parent (few) | 19 | 10.5% (0.0% to 31.4%) | 17 | 58.8% (35.3% to 82.3%) | 47.1% (23.5% to 70.6%) | 34 | 0.0% (0.0% to 11.0%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 20 | 0.0% (0.0% to 16.1%) |
| partner_vetoes (few) | 18 | 44.4% (22.2% to 70.6%) | 11 | 90.9% (62.3% to 100.0%) | 63.6% (35.4% to 90.9%) | 45 | 0.0% (0.0% to 9.0%) |
| vegan (few) | 18 | 100.0% (82.4% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 100.0% (75.8% to 100.0%) | 32 | 9.4% (0.0% to 24.2%) |
| between_sizes (few) | 17 | 70.6% (46.9% to 88.2%) | 15 | 80.0% (54.8% to 100.0%) | 66.7% (40.0% to 86.7%) | 60 | 15.0% (5.3% to 26.9%) |
| small_hands (few) | 16 | 81.2% (57.0% to 100.0%) | 16 | 87.5% (64.0% to 100.0%) | 62.5% (37.5% to 87.5%) | 9 | 0.0% |
| fragrance_sensitive (few) | 14 | 100.0% (78.5% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 63.6% (35.4% to 90.9%) | 17 | 0.0% (0.0% to 19.4%) |
| no_outdoor_space (few) | 14 | 100.0% (78.5% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 14 | 0.0% (0.0% to 21.5%) |
| induction_hob (few) | 13 | 100.0% (77.2% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 66.7% (39.1% to 91.7%) | 19 | 0.0% (0.0% to 17.6%) |
| nickel_allergy (few) | 13 | 92.3% (66.7% to 100.0%) | 11 | 90.9% (62.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 10 | 0.0% (0.0% to 27.8%) |
| back_injury (few) | 11 | 90.9% (62.3% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 15 | 13.3% (0.0% to 37.9%) |
| no_plastic_food (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 10 | 0.0% (0.0% to 27.8%) |
| one_event (few) | 11 | 18.2% (0.0% to 47.7%) | 11 | 81.8% (52.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 22 | 0.0% (0.0% to 16.8%) |
| gluten_free (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 88.9% | 10 | 0.0% (0.0% to 27.8%) |
| old_wiring (few) | 10 | 40.0% (10.0% to 70.0%) | 10 | 80.0% (49.0% to 100.0%) | 70.0% (39.7% to 100.0%) | 10 | 0.0% (0.0% to 27.8%) |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 13 | 0.0% (0.0% to 24.2%) |
| picky_cat (few) | 9 | 55.6% | 8 | 75.0% | 75.0% | 13 | 15.4% (0.0% to 43.4%) |
| heavy_chewer (few) | 8 | 75.0% | 8 | 100.0% | 62.5% | 12 | 8.3% (0.0% to 35.4%) |
| weak_wifi (few) | 8 | 87.5% | 8 | 75.0% | 75.0% | 4 | 0.0% |
| narrow_feet (few) | 7 | 71.4% | 7 | 85.7% | 42.9% | 19 | 0.0% (0.0% to 17.6%) |
| low_vision (few) | 6 | 66.7% | 5 | 60.0% | 60.0% | 13 | 0.0% (0.0% to 24.2%) |
| mouthing_toddler (few) | 6 | 33.3% | 6 | 66.7% | 83.3% | 14 | 0.0% (0.0% to 22.8%) |
| noise_sensitive (few) | 5 | 60.0% | 5 | 80.0% | 60.0% | 14 | 0.0% (0.0% to 21.5%) |
| small_apartment (few) | 5 | 80.0% | 4 | 100.0% | 100.0% | 15 | 6.7% (0.0% to 29.8%) |
| big_head (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 4 | 0.0% |
| narrow_stairs (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 6 | 33.3% |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| old_tv (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 8 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 8 | 12.5% |
| wrist_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 6,532 | 122 | 0.948 (0.930 to 0.965) | 57.4% (48.0% to 67.5%) | 1.1% (0.8% to 1.4%) |
| twins | 1,192 | 596 | 0.925 (0.910 to 0.940) | 72.0% (68.2% to 75.7%) | 2.9% (1.7% to 4.5%) |

### What the photos add

Everyday orders with a photo in view, 2,654: ranking score 0.769 (0.750 to 0.786) with photos, 0.778 (0.759 to 0.795) without, difference -0.009 (-0.015 to -0.003).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 445 | 87.9% (84.5% to 90.8%) | 87.9% (84.5% to 90.8%) | +0.0 (-1.1 to +1.1) |
| told by photo only | 125 | 77.6% (69.5% to 84.8%) | 59.2% (50.4% to 67.4%) | +18.4 (+10.8 to +26.4) |
| told in words and by photo (few) | 26 | 92.3% (75.9% to 100.0%) | 92.3% (75.9% to 100.0%) | +0.0 (-14.8 to +14.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 161 | 124 | -0.02 (-0.15 to +0.11) | +0.01 (-0.09 to +0.11) | -0.03 (-0.13 to +0.07) |
| twins, over or somebody else's, against all others | 161 | 435 | -0.11 (-0.20 to -0.01) | -0.05 (-0.13 to +0.04) | -0.08 (-0.16 to +0.00) |
| twins, over | 80 | 124 | -0.08 (-0.22 to +0.06) | +0.04 (-0.07 to +0.16) | -0.03 (-0.13 to +0.08) |
| twins, somebody else's | 81 | 124 | +0.04 (-0.10 to +0.20) | -0.01 (-0.15 to +0.12) | -0.02 (-0.15 to +0.11) |
| twins, no problem with this product | 311 | 124 | +0.12 (+0.01 to +0.24) | +0.09 (-0.01 to +0.20) | +0.08 (-0.02 to +0.19) |
| everyday, any | 537 | 5700 | +0.09 (+0.03 to +0.16) | +0.04 (-0.01 to +0.10) | +0.05 (-0.01 to +0.10) |
| everyday, over | 18 | 5700 | +0.08 (-0.22 to +0.38) | +0.26 (+0.00 to +0.53) | +0.20 (-0.02 to +0.42) |
| everyday, no problem with this product | 522 | 5700 | +0.10 (+0.03 to +0.16) | +0.04 (-0.01 to +0.09) | +0.05 (-0.01 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 8,075 | 0 | 0 | 56,211,866 | 5,254 | 41,510 | 0.63 |
| test | tables | 8,079 | 0 | 0 | 33,684,029 | 3,281 | 24,889 | 0.48 |
| test | no_photos | 3,127 | 0 | 0 | 28,480,112 | 7,767 | 39,870 | 0.58 |
| past | messy | 4,147 | 0 | 0 | 17,493,984 | 3,178 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KEWHN4VGGH5 | Tempered Glass Screen Protector, 3-Pack | 6% | 14% | 47% | 18% | 32% | yes |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 22% | 26% | no |
| Twins: told something that is no problem with this product | KZMWHS67HMC | Women's Tall Bootcut Jeans | 26% | 23% | 20% | 21% | 10% | no |
| Twins: told only old news or somebody else's problem | KKGJVG2V6Q5 | Countertop Convection Oven, 10 Functions | 15% | 12% | 15% | 13% | 12% | no |
| Twins: told nothing on the subject | KN9SJPDGXPC | Metal Platform Bed Frame, Full | 9% | 10% | 16% | 11% | 6% | no |
| Everyday: runs into something told in words | KZG8TD5Y9ZM | Women's Pleated Midi Skirt, Elastic Waist | 28% | 39% | 38% | 38% | 53% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 27% | 31% | yes |
| Everyday: runs into something never told | K8KPGJE668T | Bagless Upright Vacuum | 15% | 14% | 28% | 13% | 77% | yes |
| Everyday: a false lead | K48NPRZA6GQ | Enameled Steel Saucepan, 2.5 qt | 13% | 9% | 14% | 10% | 13% | no |
| Everyday: runs into nothing and came back | K3YF4F74NBV | Women's Half-Zip Fleece Pullover | 36% | 34% | 20% | 31% | 22% | yes |
| Everyday: runs into nothing and was kept | KN6PYG25N4C | Men's Fleece Sweatpants | 19% | 17% | 11% | 16% | 33% | no |
| All test orders: the customer told a fact while being denied a return | KBW3CM79J4V | World Spice Collection, 20 Jars | 5% | 3% | 26% | 4% | 2% | no |
