# Report: live-test

> **PROVISIONAL: 7,238 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 3,698 of 9,410 past orders.**

Made 2026-12-30 18:47 UTC from 7,238 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.090 to -0.072), n = 6,157 of 3,043 customers<br>What M1 can show is limited: 120 of these orders (1.9% (1.6% to 2.4%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.080 (-0.089 to -0.070), n = 6,157 of 3,043 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.003 to +0.000), n = 6,157 of 3,043 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.010 to +0.008). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.031 to -0.019), n = 6,157 of 3,043 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.7% (83.1% to 90.0%), n = 428<br>Google minus GBM, hard twins: right twins +8.4 (+4.0 to +12.8) points, n = 428<br>Hard pairs whose other customer told of something harmless here, 279: Google 84.6% (79.9% to 88.5%), GBM 76.7% (71.4% to 81.7%).<br>Hard pairs whose other customer told of something over, and said so, 74: Google 93.2% (85.1% to 98.7%), GBM 81.1% (70.7% to 89.2%).<br>Of these, an agent answered that it does not stand in the way, 41: Google 92.7% (80.6% to 100.0%), GBM 75.6% (60.7% to 87.8%).<br>Of these, an agent did not answer that it does not stand in the way, 33: Google 93.9% (80.4% to 100.0%), GBM 87.9% (72.7% to 97.0%).<br>Hard pairs whose other customer told of somebody else's problem, 75: Google 88.0% (78.7% to 94.7%), GBM 81.3% (71.1% to 89.4%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.1 to 3.8) points, n = 6,157 of 3,043 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.1 to +3.8) points, n = 6,157 of 3,043 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 79.2% (68.4% to 87.5%), n = 72<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 68.1% (56.6% to 77.8%), n = 72<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +11.1 (+2.9 to +19.6) points, n = 72<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 72 pairs: 79.2% (68.4% to 87.5%) with photos, 68.1% (56.6% to 77.8%) without. The photos move Google from the wrong customer to the right one in 9 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 43 pairs remain without the 29 in which a customer's words describe another view than the picture: 74.4% (59.8% to 88.4%) with photos, 62.8% (47.9% to 76.7%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1.<br>All 81 hard pairs told by photo only: 81.5% (71.7% to 88.9%) with photos, 70.4% (59.7% to 80.2%) without. The photos move Google from the wrong customer to the right one in 10 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.6% (44.7% to 65.9%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.039 (-0.166 to 0.091), n = 112 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.001 to +0.003), n = 6,157 of 3,043 customers<br>The gain is too small to matter. |

## Everyday orders: 6,157, of 3,043 customers

Orders of one customer are alike, so they tell as much as 4,353 independent orders would about the true odds, and as 5,687 about what came back.

14.1% (13.2% to 15.0%) came back. Saying that of every order would give a log loss of 0.407 (0.391 to 0.423).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.825 (0.815 to 0.835) | 0.746 (0.729 to 0.762) | 0.358 (0.344 to 0.373) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM | 0.837 (0.827 to 0.846) | 0.751 (0.733 to 0.767) | 0.356 (0.341 to 0.371) | 0.4 (0.3 to 0.8) | +0.3 (-0.1 to +0.5) |
| Google | 0.756 (0.742 to 0.769) | 0.725 (0.707 to 0.742) | 0.375 (0.361 to 0.390) | 3.4 (3.1 to 3.8) | +3.4 (+3.1 to +3.8) |
| GBM + Google | 0.836 (0.826 to 0.845) | 0.750 (0.733 to 0.767) | 0.357 (0.341 to 0.372) | 0.6 (0.4 to 0.9) | -0.3 (-0.6 to -0.0) |
| GBM, same formula without Google | 0.837 (0.827 to 0.846) | 0.751 (0.733 to 0.767) | 0.357 (0.341 to 0.372) | 0.7 (0.4 to 1.0) | -0.5 (-0.8 to -0.2) |
| GBM, tables only | 0.836 (0.826 to 0.845) | 0.748 (0.731 to 0.764) | 0.358 (0.343 to 0.372) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM told the facts by hand | 0.839 (0.829 to 0.848) | 0.754 (0.737 to 0.771) | 0.354 (0.339 to 0.369) | 0.4 (0.3 to 0.8) | +0.3 (-0.0 to +0.5) |
| Google, tables only | 0.781 (0.768 to 0.792) | 0.729 (0.711 to 0.747) | 0.367 (0.352 to 0.383) | 1.3 (0.9 to 1.6) | +1.2 (+0.8 to +1.5) |
| Average of GBM and Google | 0.812 (0.801 to 0.823) | 0.742 (0.725 to 0.759) | 0.361 (0.347 to 0.375) | 1.8 (1.5 to 2.2) | +1.8 (+1.5 to +2.2) |
| The product's past return rate | 0.765 (0.751 to 0.777) | 0.722 (0.704 to 0.740) | 0.369 (0.353 to 0.384) | 0.3 (0.2 to 0.7) | +0.2 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.811 (0.796 to 0.827) | 0.317 (0.303 to 0.333) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.015 to -0.008) | -0.004 (-0.008 to -0.001) | +0.002 (+0.000 to +0.003) |
| Regression minus Google | +0.070 (+0.060 to +0.078) | +0.021 (+0.013 to +0.030) | -0.017 (-0.022 to -0.012) |
| Regression minus GBM + Google | -0.010 (-0.014 to -0.007) | -0.004 (-0.008 to -0.000) | +0.002 (-0.000 to +0.003) |
| GBM minus Google | +0.081 (+0.072 to +0.090) | +0.026 (+0.017 to +0.034) | -0.019 (-0.024 to -0.014) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.003) | +0.000 (-0.002 to +0.002) | -0.000 (-0.001 to +0.001) |
| Google minus GBM + Google | -0.080 (-0.088 to -0.072) | -0.025 (-0.033 to -0.018) | +0.019 (+0.014 to +0.024) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.5% (14.6% to 16.3%) | 27.8% (26.7% to 28.8%) | 46.1% (44.9% to 47.3%) |
| GBM | 16.0% (15.2% to 17.0%) | 28.5% (27.3% to 29.6%) | 47.0% (45.9% to 48.3%) |
| Google | 14.1% (13.3% to 15.1%) | 26.1% (24.8% to 27.2%) | 43.4% (42.1% to 44.7%) |
| GBM + Google | 16.2% (15.3% to 17.1%) | 28.5% (27.4% to 29.7%) | 47.1% (45.8% to 48.3%) |
| GBM, same formula without Google | 16.0% (15.2% to 17.0%) | 28.5% (27.3% to 29.6%) | 47.0% (45.9% to 48.3%) |
| GBM, tables only | 16.0% (15.0% to 16.8%) | 27.9% (26.9% to 29.1%) | 46.6% (45.3% to 47.8%) |
| GBM told the facts by hand | 16.7% (15.8% to 17.6%) | 28.7% (27.6% to 29.8%) | 47.4% (46.2% to 48.6%) |
| Google, tables only | 15.0% (14.1% to 15.9%) | 26.2% (25.1% to 27.4%) | 44.2% (43.0% to 45.6%) |
| Average of GBM and Google | 15.9% (15.0% to 16.7%) | 27.2% (26.2% to 28.5%) | 46.0% (44.8% to 47.3%) |
| The product's past return rate | 12.9% (12.0% to 13.9%) | 23.9% (22.8% to 25.1%) | 42.5% (41.2% to 43.8%) |
| True odds (the ceiling) | 24.8% (24.2% to 25.4%) | 38.9% (38.0% to 39.7%) | 56.4% (55.5% to 57.3%) |

## Twin orders: 1,081, of 1,081 customers

26.0% (23.5% to 28.4%) came back. Saying that of every order would give a log loss of 0.573 (0.547 to 0.598).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.534 (0.494 to 0.572) | 0.626 (0.591 to 0.661) | 0.591 (0.547 to 0.634) | 8.5 (8.0 to 9.2) | -8.5 (-9.2 to -7.9) |
| GBM | 0.670 (0.638 to 0.698) | 0.667 (0.632 to 0.702) | 0.559 (0.520 to 0.598) | 6.9 (6.3 to 7.5) | -6.9 (-7.5 to -6.3) |
| Google | 0.640 (0.610 to 0.670) | 0.669 (0.634 to 0.703) | 0.605 (0.572 to 0.638) | 8.9 (8.1 to 10.3) | +8.6 (+7.4 to +10.0) |
| GBM + Google | 0.733 (0.705 to 0.757) | 0.690 (0.656 to 0.725) | 0.541 (0.505 to 0.578) | 5.8 (5.2 to 6.4) | -5.8 (-6.4 to -5.2) |
| GBM, same formula without Google | 0.670 (0.638 to 0.698) | 0.667 (0.632 to 0.702) | 0.564 (0.524 to 0.605) | 8.0 (7.4 to 8.6) | -8.0 (-8.6 to -7.4) |
| GBM, tables only | 0.540 (0.500 to 0.576) | 0.622 (0.588 to 0.657) | 0.594 (0.550 to 0.639) | 8.9 (8.4 to 9.6) | -8.9 (-9.5 to -8.3) |
| GBM told the facts by hand | 0.797 (0.775 to 0.816) | 0.713 (0.678 to 0.748) | 0.518 (0.487 to 0.551) | 1.8 (1.2 to 2.5) | -1.7 (-2.4 to -1.1) |
| Google, tables only | 0.536 (0.495 to 0.574) | 0.623 (0.587 to 0.659) | 0.591 (0.548 to 0.634) | 7.2 (6.5 to 8.0) | -6.6 (-7.4 to -5.9) |
| Average of GBM and Google | 0.695 (0.666 to 0.721) | 0.685 (0.651 to 0.720) | 0.534 (0.505 to 0.563) | 3.0 (2.3 to 3.9) | +0.9 (+0.0 to +1.7) |
| The product's past return rate | 0.491 (0.451 to 0.529) | 0.606 (0.572 to 0.640) | 0.599 (0.555 to 0.643) | 8.8 (8.2 to 9.5) | -8.8 (-9.5 to -8.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.781 (0.749 to 0.810) | 0.473 (0.442 to 0.507) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.135 (-0.155 to -0.117) | -0.041 (-0.057 to -0.025) | +0.032 (+0.023 to +0.041) |
| Regression minus Google | -0.106 (-0.148 to -0.064) | -0.042 (-0.079 to -0.004) | -0.014 (-0.058 to +0.028) |
| Regression minus GBM + Google | -0.199 (-0.222 to -0.175) | -0.064 (-0.084 to -0.043) | +0.050 (+0.038 to +0.062) |
| GBM minus Google | +0.029 (-0.006 to +0.065) | -0.001 (-0.033 to +0.032) | -0.046 (-0.084 to -0.009) |
| GBM minus GBM + Google | -0.063 (-0.072 to -0.054) | -0.023 (-0.031 to -0.014) | +0.018 (+0.012 to +0.023) |
| Google minus GBM + Google | -0.093 (-0.122 to -0.064) | -0.021 (-0.049 to +0.004) | +0.064 (+0.031 to +0.097) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.9% (8.0% to 10.2%) | 17.4% (15.9% to 18.8%) | 30.1% (28.4% to 32.0%) |
| GBM | 10.1% (9.0% to 11.1%) | 20.3% (18.9% to 21.8%) | 35.4% (33.5% to 37.1%) |
| Google | 8.1% (7.0% to 9.0%) | 17.3% (15.8% to 18.4%) | 31.0% (29.3% to 32.8%) |
| GBM + Google | 11.3% (10.3% to 12.2%) | 20.6% (19.2% to 21.9%) | 37.2% (35.3% to 38.6%) |
| GBM, same formula without Google | 10.1% (9.0% to 11.1%) | 20.3% (18.9% to 21.8%) | 35.4% (33.5% to 37.1%) |
| GBM, tables only | 9.1% (8.1% to 10.2%) | 17.2% (15.7% to 18.8%) | 30.8% (28.7% to 32.6%) |
| GBM told the facts by hand | 11.7% (10.8% to 12.6%) | 22.7% (21.3% to 23.7%) | 39.2% (37.7% to 40.9%) |
| Google, tables only | 8.3% (7.1% to 9.3%) | 17.0% (15.7% to 18.6%) | 31.9% (30.1% to 33.7%) |
| Average of GBM and Google | 11.2% (10.1% to 12.1%) | 19.1% (17.9% to 20.7%) | 33.8% (31.9% to 35.4%) |
| The product's past return rate | 8.8% (8.2% to 9.6%) | 16.4% (15.5% to 17.5%) | 30.0% (28.6% to 31.5%) |
| True odds (the ceiling) | 14.5% (14.0% to 15.0%) | 26.5% (25.6% to 27.4%) | 46.0% (44.9% to 47.1%) |

## Twins: 540 pairs, 428 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 428 | All pairs, 540 | The other customer told something that is no problem with this product, 279 | The other customer told only of something that is over, and said so, 74 | The other customer told only of somebody else's problem, 75 | The other customer told nothing on the subject, 112 |
|---|---|---|---|---|---|---|
| Regression | 53.5% (48.8% to 58.2%) | 49.8% (45.6% to 54.1%) | 53.4% (47.5% to 59.5%) | 54.0% (41.9% to 64.9%) | 53.3% (42.2% to 64.2%) | 35.7% (26.8% to 44.9%) |
| GBM | 78.3% (74.1% to 82.0%) | 72.8% (68.9% to 76.4%) | 76.7% (71.4% to 81.7%) | 81.1% (70.7% to 89.2%) | 81.3% (71.1% to 89.3%) | 51.8% (42.0% to 60.8%) |
| Google | 86.7% (83.1% to 90.0%) | 85.6% (82.3% to 88.3%) | 84.6% (79.9% to 88.5%) | 93.2% (85.1% to 98.7%) | 88.0% (78.7% to 94.7%) | 81.2% (73.0% to 88.4%) |
| GBM + Google | 87.6% (84.2% to 90.4%) | 84.8% (81.5% to 87.8%) | 86.0% (81.4% to 90.0%) | 89.2% (80.1% to 96.0%) | 92.0% (83.6% to 97.3%) | 74.1% (65.3% to 82.1%) |
| GBM, same formula without Google | 78.3% (74.1% to 82.0%) | 72.8% (68.9% to 76.4%) | 76.7% (71.4% to 81.7%) | 81.1% (70.7% to 89.2%) | 81.3% (71.1% to 89.3%) | 51.8% (42.0% to 60.8%) |
| GBM, tables only | 54.9% (50.2% to 59.8%) | 50.4% (46.1% to 54.6%) | 52.0% (46.1% to 57.8%) | 60.8% (48.6% to 71.6%) | 60.0% (48.0% to 70.7%) | 33.0% (24.1% to 42.2%) |
| GBM told the facts by hand | 93.9% (91.2% to 96.0%) | 93.0% (90.5% to 95.2%) | 97.1% (94.4% to 98.9%) | 77.0% (66.2% to 86.5%) | 98.7% (92.8% to 100.0%) | 89.3% (82.2% to 94.6%) |
| Google, tables only | 56.8% (51.9% to 61.5%) | 52.4% (48.2% to 56.6%) | 52.3% (46.5% to 58.1%) | 66.2% (54.0% to 77.0%) | 64.0% (52.7% to 74.7%) | 35.7% (26.8% to 44.9%) |
| Average of GBM and Google | 88.5% (85.2% to 91.6%) | 86.5% (83.3% to 89.1%) | 86.4% (81.9% to 90.0%) | 94.6% (86.9% to 98.7%) | 90.7% (82.0% to 96.0%) | 78.6% (70.1% to 86.6%) |
| The product's past return rate | 50.0% (45.3% to 54.7%) | 50.0% (45.8% to 54.2%) | 50.0% (44.2% to 55.8%) | 50.0% (38.9% to 61.1%) | 50.0% (39.0% to 61.0%) | 50.0% (40.9% to 59.1%) |
| True odds (the ceiling) | 97.7% (95.8% to 99.1%) | 97.6% (95.9% to 98.7%) | 98.2% (95.9% to 99.6%) | 98.7% (92.7% to 100.0%) | 94.7% (87.1% to 98.7%) | 97.3% (92.4% to 100.0%) |
| Google, no photos | 84.4% (80.6% to 87.8%) | 81.7% (78.2% to 84.8%) | 81.4% (76.3% to 86.0%) | 91.9% (83.4% to 97.3%) | 88.0% (78.7% to 96.0%) | 71.4% (62.5% to 79.5%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (45.4% to 54.8%) | 50.2% (46.0% to 54.4%) |
| More returns refused | 49.9% (45.2% to 54.6%) | 50.0% (45.8% to 54.2%) |
| More text by the customer | 51.7% (47.0% to 56.5%) | 51.2% (47.0% to 55.4%) |
| More conversations | 49.6% (44.9% to 54.4%) | 48.6% (44.4% to 52.8%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 120 | 0.70 (0.57 to 0.80) | 0.72 (0.60 to 0.82) | 0.42 (0.25 to 0.59) | 0.74 (0.62 to 0.83) |
| Runs into something told in words only | 100 | 0.69 (0.55 to 0.81) | 0.71 (0.56 to 0.82) | 0.35 (0.14 to 0.53) | 0.71 (0.56 to 0.82) |
| Runs into something told by photo only (few) | 2 | -1.00 | -1.00 | -1.00 | -1.00 |
| Runs into something told in words and by photo (few) | 18 | 0.63 (0.18 to 0.88) | 0.70 (0.32 to 0.92) | 0.65 (0.21 to 0.87) | 0.80 (0.46 to 0.97) |
| Runs into something never told | 157 | 0.73 (0.63 to 0.81) | 0.74 (0.64 to 0.82) | 0.69 (0.58 to 0.77) | 0.74 (0.65 to 0.82) |
| Runs into nothing | 5,880 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 515 | 0.84 (0.80 to 0.87) | 0.84 (0.80 to 0.87) | 0.73 (0.67 to 0.77) | 0.84 (0.80 to 0.87) |
| Last contact by email | 2,199 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 1,514 | 0.81 (0.79 to 0.83) | 0.82 (0.80 to 0.84) | 0.74 (0.71 to 0.77) | 0.82 (0.80 to 0.84) |
| Last contact by phone | 2,444 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,053 | 0.78 (0.75 to 0.81) | 0.79 (0.77 to 0.82) | 0.74 (0.71 to 0.77) | 0.79 (0.77 to 0.82) |
| 2 or 3 conversations | 1,681 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.73 to 0.78) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 1,738 | 0.82 (0.80 to 0.83) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| 8 or more conversations | 1,685 | 0.87 (0.85 to 0.88) | 0.88 (0.86 to 0.89) | 0.78 (0.75 to 0.80) | 0.88 (0.86 to 0.89) |
| Was denied a return before | 1,212 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.75 (0.72 to 0.78) | 0.85 (0.83 to 0.87) |
| Told the shop a fact while being denied a return (few) | 29 | 0.70 (0.32 to 0.87) | 0.75 (0.41 to 0.89) | 0.58 (0.19 to 0.79) | 0.76 (0.43 to 0.90) |
| Never denied a return | 4,945 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,291 | 0.83 (0.81 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.80) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 9 | 0.62 | 0.63 | 0.85 | 0.63 |
| No approved return left unsent | 4,866 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 777 | 0.75 (0.72 to 0.79) | 0.76 (0.72 to 0.80) | 0.70 (0.65 to 0.74) | 0.76 (0.72 to 0.79) |
| Customer for a year or more | 5,380 | 0.83 (0.82 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 369 | 0.70 (0.64 to 0.76) | 0.74 (0.69 to 0.80) | 0.62 (0.55 to 0.68) | 0.74 (0.68 to 0.79) |
| On sale for 3 months or more | 5,788 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 3,792 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 2,365 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 491 | 76.4% (72.4% to 80.0%) | 401 | 87.8% (84.2% to 91.0%) | 80.8% (76.7% to 84.5%) |
| told by photo only | 119 | 39.5% (31.1% to 48.5%) | 117 | 76.9% (68.5% to 84.6%) | 44.4% (35.8% to 53.8%) |
| told in words and by photo | 39 | 79.5% (64.2% to 91.9%) | 22 | 90.9% (72.2% to 100.0%) | 77.3% (56.6% to 90.9%) |
| never told | 152 | 3.3% (0.7% to 7.5%) | 0 | - | - |
| told less than 3 months ago | 49 | 67.3% (53.1% to 81.2%) | 24 | 100.0% (86.2% to 100.0%) | 83.3% (64.1% to 95.8%) |
| told 3 to 12 months ago | 145 | 73.1% (65.1% to 80.6%) | 121 | 87.6% (80.5% to 93.4%) | 70.2% (61.6% to 78.5%) |
| told 1 to 2 years ago | 146 | 68.5% (60.6% to 75.5%) | 126 | 84.9% (77.6% to 91.3%) | 78.6% (70.6% to 85.7%) |
| told more than 2 years ago | 309 | 69.3% (63.9% to 74.4%) | 269 | 83.6% (78.8% to 87.7%) | 70.3% (64.5% to 75.4%) |
| told by email | 264 | 67.0% (61.1% to 72.5%) | 229 | 83.8% (78.5% to 88.6%) | 69.0% (62.7% to 74.7%) |
| told by chat | 179 | 65.4% (57.9% to 72.2%) | 141 | 83.7% (76.7% to 90.1%) | 68.1% (60.0% to 75.9%) |
| told by phone | 206 | 77.2% (71.0% to 82.5%) | 170 | 89.4% (83.9% to 94.1%) | 81.8% (75.3% to 87.1%) |
| told no fact while being denied a return | 620 | 69.5% (65.7% to 73.0%) | 514 | 86.2% (82.9% to 89.1%) | 72.6% (68.5% to 76.5%) |
| told a fact while being denied a return (few) | 29 | 75.9% (57.9% to 89.7%) | 26 | 73.1% (53.8% to 88.5%) | 76.9% (58.0% to 92.3%) |
| told no fact about a return approved but never sent | 641 | 69.9% (66.1% to 73.4%) | 536 | 85.6% (82.4% to 88.6%) | 72.8% (68.8% to 76.5%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 104 | 71.2% (61.8% to 79.8%) | 92 | 88.0% (79.8% to 94.6%) | 77.2% (67.6% to 84.8%) |
| 2 or 3 conversations | 214 | 74.8% (68.2% to 80.4%) | 196 | 84.2% (78.4% to 89.3%) | 70.4% (63.7% to 76.5%) |
| 4 to 7 conversations | 196 | 66.8% (59.8% to 73.5%) | 160 | 86.9% (80.8% to 91.9%) | 79.4% (72.5% to 85.6%) |
| 8 or more conversations | 135 | 65.2% (56.6% to 73.9%) | 92 | 83.7% (74.8% to 90.2%) | 62.0% (51.7% to 71.7%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 53 | 9.4% (1.9% to 20.2%) | 32 | 65.6% (46.9% to 81.2%) | 84.4% (68.2% to 96.9%) | 103 | 1.0% (0.0% to 5.3%) |
| petite | 49 | 59.2% (43.8% to 72.0%) | 37 | 86.5% (72.0% to 97.3%) | 67.6% (51.3% to 83.8%) | 59 | 10.2% (3.3% to 20.6%) |
| tall | 49 | 61.2% (46.8% to 75.0%) | 33 | 81.8% (65.6% to 93.9%) | 69.7% (52.7% to 84.9%) | 37 | 0.0% (0.0% to 9.9%) |
| iphone_home | 38 | 73.7% (58.0% to 86.8%) | 35 | 88.6% (74.1% to 97.1%) | 94.3% (81.4% to 100.0%) | 50 | 0.0% (0.0% to 7.1%) |
| hates_assembly | 30 | 50.0% (33.1% to 70.0%) | 29 | 69.0% (50.8% to 82.8%) | 58.6% (40.7% to 75.9%) | 9 | 0.0% |
| hates_synthetics (few) | 27 | 74.1% (55.1% to 89.3%) | 21 | 95.2% (77.3% to 100.0%) | 90.5% (71.1% to 100.0%) | 74 | 4.0% (0.0% to 11.4%) |
| no_apps (few) | 26 | 92.3% (75.9% to 100.0%) | 26 | 100.0% (87.1% to 100.0%) | 96.2% (81.1% to 100.0%) | 14 | 7.1% (0.0% to 31.5%) |
| wide_feet (few) | 26 | 100.0% (87.1% to 100.0%) | 22 | 90.9% (72.2% to 100.0%) | 63.6% (40.9% to 81.8%) | 30 | 6.7% (0.0% to 21.4%) |
| android_home (few) | 25 | 92.0% (75.0% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 100.0% (85.7% to 100.0%) | 39 | 0.0% (0.0% to 9.0%) |
| low_sugar (few) | 20 | 85.0% (64.0% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 60.0% (33.3% to 86.7%) | 13 | 0.0% (0.0% to 24.2%) |
| sleeps_hot (few) | 20 | 95.0% (76.4% to 100.0%) | 19 | 94.7% (75.4% to 100.0%) | 73.7% (51.2% to 89.5%) | 12 | 8.3% (0.0% to 35.4%) |
| wool_itch (few) | 20 | 95.0% (76.4% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 57 | 0.0% (0.0% to 6.6%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 19 | 0.0% (0.0% to 16.8%) |
| tiny_counter (few) | 19 | 68.4% (46.0% to 89.5%) | 19 | 79.0% (56.7% to 94.7%) | 63.2% (36.8% to 84.2%) | 24 | 0.0% (0.0% to 13.8%) |
| helps_parent (few) | 17 | 11.8% (0.0% to 34.3%) | 15 | 60.0% (33.3% to 80.2%) | 46.7% (20.0% to 73.3%) | 31 | 0.0% (0.0% to 12.1%) |
| vegan (few) | 17 | 100.0% (81.6% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 100.0% (75.8% to 100.0%) | 29 | 10.3% (0.0% to 26.4%) |
| between_sizes (few) | 15 | 66.7% (40.0% to 86.7%) | 13 | 76.9% (49.7% to 100.0%) | 61.5% (35.5% to 84.6%) | 52 | 13.5% (5.3% to 25.3%) |
| partner_vetoes (few) | 14 | 50.0% (21.4% to 78.6%) | 7 | 100.0% | 71.4% | 42 | 0.0% (0.0% to 9.2%) |
| nickel_allergy (few) | 13 | 92.3% (66.7% to 100.0%) | 11 | 90.9% (62.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 10 | 0.0% (0.0% to 27.8%) |
| no_outdoor_space (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 88.9% | 77.8% | 12 | 0.0% (0.0% to 24.2%) |
| small_hands (few) | 13 | 76.9% (49.7% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 53.8% (23.1% to 76.9%) | 8 | 0.0% |
| induction_hob (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 63.6% (35.4% to 90.9%) | 18 | 0.0% (0.0% to 18.4%) |
| fragrance_sensitive (few) | 11 | 100.0% (74.1% to 100.0%) | 9 | 100.0% | 66.7% | 16 | 0.0% (0.0% to 20.4%) |
| back_injury (few) | 10 | 90.0% (59.6% to 100.0%) | 9 | 77.8% | 66.7% | 14 | 14.3% (0.0% to 39.9%) |
| gluten_free (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 88.9% | 10 | 0.0% (0.0% to 27.8%) |
| no_plastic_food (few) | 10 | 100.0% (72.2% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 8 | 0.0% |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 11 | 0.0% (0.0% to 27.8%) |
| one_event (few) | 9 | 11.1% | 9 | 88.9% | 44.4% | 19 | 0.0% (0.0% to 19.4%) |
| picky_cat (few) | 9 | 55.6% | 8 | 75.0% | 75.0% | 11 | 18.2% (0.0% to 48.3%) |
| old_wiring (few) | 8 | 37.5% | 8 | 75.0% | 62.5% | 7 | 0.0% |
| heavy_chewer (few) | 7 | 71.4% | 7 | 100.0% | 57.1% | 11 | 9.1% (0.0% to 37.7%) |
| weak_wifi (few) | 7 | 85.7% | 7 | 71.4% | 71.4% | 4 | 0.0% |
| low_vision (few) | 6 | 66.7% | 5 | 60.0% | 60.0% | 12 | 0.0% (0.0% to 25.9%) |
| mouthing_toddler (few) | 6 | 33.3% | 6 | 66.7% | 83.3% | 13 | 0.0% (0.0% to 24.2%) |
| narrow_feet (few) | 5 | 80.0% | 5 | 80.0% | 20.0% | 18 | 0.0% (0.0% to 18.4%) |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 14 | 7.1% (0.0% to 31.5%) |
| narrow_stairs (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 5 | 20.0% |
| noise_sensitive (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 13 | 0.0% (0.0% to 22.8%) |
| big_head (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| old_tv (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 6 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 7 | 14.3% |
| wrist_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 5,848 | 109 | 0.949 (0.928 to 0.966) | 58.7% (48.6% to 68.0%) | 1.1% (0.8% to 1.4%) |
| twins | 1,081 | 540 | 0.926 (0.910 to 0.941) | 72.0% (68.1% to 75.9%) | 3.0% (1.7% to 4.8%) |

### What the photos add

Everyday orders with a photo in view, 2,365: ranking score 0.768 (0.749 to 0.787) with photos, 0.776 (0.758 to 0.794) without, difference -0.009 (-0.015 to -0.002).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 401 | 87.8% (84.2% to 90.8%) | 87.8% (84.2% to 90.8%) | +0.0 (-1.2 to +1.2) |
| told by photo only | 117 | 76.9% (68.5% to 84.6%) | 59.0% (49.9% to 68.4%) | +17.9 (+10.2 to +25.6) |
| told in words and by photo (few) | 22 | 90.9% (72.2% to 100.0%) | 90.9% (72.2% to 100.0%) | +0.0 (-16.8 to +16.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 149 | 112 | -0.04 (-0.17 to +0.10) | +0.01 (-0.10 to +0.12) | -0.03 (-0.15 to +0.08) |
| twins, over or somebody else's, against all others | 149 | 391 | -0.13 (-0.24 to -0.02) | -0.04 (-0.12 to +0.05) | -0.08 (-0.16 to +0.00) |
| twins, over | 74 | 112 | -0.12 (-0.26 to +0.02) | +0.03 (-0.08 to +0.17) | -0.05 (-0.16 to +0.08) |
| twins, somebody else's | 75 | 112 | +0.05 (-0.11 to +0.22) | -0.01 (-0.14 to +0.13) | -0.02 (-0.16 to +0.12) |
| twins, no problem with this product | 279 | 112 | +0.13 (+0.01 to +0.25) | +0.09 (-0.02 to +0.19) | +0.08 (-0.03 to +0.18) |
| everyday, any | 479 | 5108 | +0.09 (+0.02 to +0.16) | +0.03 (-0.02 to +0.09) | +0.04 (-0.02 to +0.10) |
| everyday, over | 15 | 5108 | -0.05 (-0.36 to +0.30) | +0.13 (-0.08 to +0.37) | +0.06 (-0.14 to +0.30) |
| everyday, no problem with this product | 466 | 5108 | +0.09 (+0.02 to +0.16) | +0.03 (-0.03 to +0.09) | +0.04 (-0.02 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 7,240 | 0 | 0 | 50,433,747 | 5,246 | 41,510 | 0.64 |
| test | tables | 7,241 | 0 | 0 | 30,245,863 | 3,279 | 24,889 | 0.48 |
| test | no_photos | 2,789 | 0 | 0 | 25,546,935 | 7,830 | 39,870 | 0.58 |
| past | messy | 3,698 | 0 | 0 | 15,642,029 | 3,180 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KV7GP9QKGQF | Glass Simmer Pot with Lid, 3 qt | 9% | 10% | 47% | 14% | 51% | no |
| Twins: told by photo only | KXYA52M7Y8H | Fashion Watch, Rose Gold Tone | 4% | 5% | 32% | 7% | 14% | no |
| Twins: told something that is no problem with this product | KCTQBAVF5BK | Women's Wide Walking Shoes, Adjustable Strap | 34% | 32% | 21% | 28% | 22% | no |
| Twins: told only old news or somebody else's problem | KKGJVG2V6Q5 | Countertop Convection Oven, 10 Functions | 15% | 12% | 15% | 12% | 12% | no |
| Twins: told nothing on the subject | KAE85DXY9R6 | Learning Thermostat, Color Display | 17% | 17% | 16% | 16% | 10% | no |
| Everyday: runs into something told in words | K8REJF5ZQ5Y | Men's Slim Fit Oxford Shirt, Button-Down Collar | 22% | 28% | 39% | 31% | 34% | no |
| Everyday: runs into something a photo showed | KBMQFGM5AJE | Gold-Tone Hoop Earrings, 3 Pairs | 6% | 6% | 37% | 8% | 16% | no |
| Everyday: runs into something never told | K3Q89SDP355 | Wool Watch Cap | 14% | 14% | 27% | 14% | 62% | no |
| Everyday: a false lead | KRKPSEVFZCA | Petite Knit Pajama Set | 13% | 13% | 13% | 12% | 10% | no |
| Everyday: runs into nothing and came back | K5MGXYYANMB | High-Visibility Safety Vest, Class 2 | 14% | 15% | 20% | 15% | 20% | yes |
| Everyday: runs into nothing and was kept | K96B5HNNYNM | Fashion Watch, Rose Gold Tone | 8% | 6% | 11% | 6% | 5% | no |
| All test orders: the customer told a fact while being denied a return | KX5J33KAMMF | Men's Tall Oxford Shirt | 27% | 33% | 23% | 30% | 79% | yes |
