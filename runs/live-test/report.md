# Report: live-test

> **PROVISIONAL: 7,131 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 3,636 of 9,410 past orders.**

Made 2026-12-30 18:05 UTC from 7,131 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.091 to -0.072), n = 6,065 of 3,019 customers<br>What M1 can show is limited: 114 of these orders (1.9% (1.5% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.090 to -0.071), n = 6,065 of 3,019 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.002 (-0.003 to +0.000), n = 6,065 of 3,019 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.002 (-0.013 to +0.010). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.032 to -0.019), n = 6,065 of 3,019 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.5% (82.9% to 89.6%), n = 423<br>Google minus GBM, hard twins: right twins +8.5 (+4.0 to +13.0) points, n = 423<br>Hard pairs whose other customer told of something harmless here, 276: Google 84.4% (79.7% to 88.4%), GBM 76.4% (71.0% to 81.2%).<br>Hard pairs whose other customer told of something over, and said so, 74: Google 93.2% (85.1% to 98.7%), GBM 81.1% (70.7% to 89.2%).<br>Of these, an agent answered that it does not stand in the way, 41: Google 92.7% (80.6% to 100.0%), GBM 75.6% (60.7% to 87.8%).<br>Of these, an agent did not answer that it does not stand in the way, 33: Google 93.9% (80.4% to 100.0%), GBM 87.9% (72.7% to 97.0%).<br>Hard pairs whose other customer told of somebody else's problem, 73: Google 87.7% (78.2% to 94.5%), GBM 80.8% (70.3% to 89.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (3.1 to 3.8) points, n = 6,065 of 3,019 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+3.1 to +3.8) points, n = 6,065 of 3,019 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.9% (68.0% to 87.3%), n = 71<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 67.6% (56.1% to 77.5%), n = 71<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +11.3 (+2.8 to +21.1) points, n = 71<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 71 pairs: 78.9% (68.0% to 87.3%) with photos, 67.6% (56.1% to 77.5%) without. The photos move Google from the wrong customer to the right one in 9 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 43 pairs remain without the 28 in which a customer's words describe another view than the picture: 74.4% (59.8% to 88.4%) with photos, 62.8% (47.9% to 76.7%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1.<br>All 80 hard pairs told by photo only: 81.2% (71.3% to 88.8%) with photos, 70.0% (59.2% to 80.0%) without. The photos move Google from the wrong customer to the right one in 10 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.6% (44.7% to 66.0%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.038 (-0.174 to 0.094), n = 110 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.002 to +0.003), n = 6,065 of 3,019 customers<br>The gain is too small to matter. |

## Everyday orders: 6,065, of 3,019 customers

Orders of one customer are alike, so they tell as much as 4,306 independent orders would about the true odds, and as 5,618 about what came back.

14.1% (13.1% to 15.0%) came back. Saying that of every order would give a log loss of 0.406 (0.389 to 0.423).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.826 (0.815 to 0.836) | 0.745 (0.727 to 0.763) | 0.358 (0.343 to 0.373) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.8) |
| GBM | 0.837 (0.826 to 0.846) | 0.749 (0.731 to 0.766) | 0.356 (0.341 to 0.371) | 0.4 (0.3 to 0.8) | +0.3 (-0.0 to +0.6) |
| Google | 0.755 (0.741 to 0.768) | 0.724 (0.705 to 0.741) | 0.376 (0.362 to 0.390) | 3.5 (3.1 to 3.8) | +3.5 (+3.1 to +3.8) |
| GBM + Google | 0.835 (0.825 to 0.845) | 0.749 (0.731 to 0.766) | 0.357 (0.341 to 0.372) | 0.7 (0.4 to 1.0) | -0.4 (-0.7 to -0.1) |
| GBM, same formula without Google | 0.837 (0.826 to 0.846) | 0.749 (0.731 to 0.766) | 0.357 (0.341 to 0.372) | 0.8 (0.5 to 1.1) | -0.6 (-0.9 to -0.3) |
| GBM, tables only | 0.836 (0.825 to 0.846) | 0.747 (0.729 to 0.764) | 0.358 (0.343 to 0.372) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM told the facts by hand | 0.839 (0.828 to 0.848) | 0.753 (0.735 to 0.770) | 0.354 (0.339 to 0.369) | 0.4 (0.3 to 0.8) | +0.3 (-0.0 to +0.6) |
| Google, tables only | 0.780 (0.767 to 0.792) | 0.728 (0.709 to 0.745) | 0.367 (0.352 to 0.382) | 1.3 (1.0 to 1.6) | +1.2 (+0.8 to +1.5) |
| Average of GBM and Google | 0.812 (0.800 to 0.823) | 0.741 (0.723 to 0.758) | 0.361 (0.347 to 0.376) | 1.9 (1.6 to 2.2) | +1.9 (+1.6 to +2.2) |
| The product's past return rate | 0.765 (0.751 to 0.779) | 0.722 (0.704 to 0.741) | 0.368 (0.352 to 0.384) | 0.3 (0.2 to 0.7) | +0.2 (-0.2 to +0.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.811 (0.794 to 0.827) | 0.318 (0.302 to 0.333) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.014 to -0.007) | -0.004 (-0.007 to -0.001) | +0.002 (+0.000 to +0.003) |
| Regression minus Google | +0.071 (+0.062 to +0.080) | +0.022 (+0.013 to +0.031) | -0.018 (-0.023 to -0.012) |
| Regression minus GBM + Google | -0.009 (-0.013 to -0.005) | -0.004 (-0.008 to +0.000) | +0.001 (-0.001 to +0.003) |
| GBM minus Google | +0.081 (+0.072 to +0.091) | +0.026 (+0.017 to +0.035) | -0.019 (-0.025 to -0.015) |
| GBM minus GBM + Google | +0.002 (-0.000 to +0.003) | +0.000 (-0.002 to +0.002) | -0.000 (-0.001 to +0.001) |
| Google minus GBM + Google | -0.080 (-0.088 to -0.072) | -0.026 (-0.033 to -0.018) | +0.019 (+0.014 to +0.024) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.6% (14.6% to 16.3%) | 27.7% (26.7% to 28.9%) | 46.2% (44.9% to 47.4%) |
| GBM | 16.1% (15.2% to 16.9%) | 28.5% (27.4% to 29.5%) | 47.0% (45.8% to 48.3%) |
| Google | 14.1% (13.2% to 15.1%) | 26.1% (24.8% to 27.2%) | 43.4% (42.1% to 44.8%) |
| GBM + Google | 16.2% (15.2% to 17.1%) | 28.6% (27.4% to 29.6%) | 47.1% (45.7% to 48.3%) |
| GBM, same formula without Google | 16.1% (15.2% to 16.9%) | 28.5% (27.4% to 29.5%) | 47.0% (45.8% to 48.3%) |
| GBM, tables only | 16.0% (15.0% to 16.8%) | 27.8% (26.8% to 29.0%) | 46.6% (45.4% to 47.9%) |
| GBM told the facts by hand | 16.7% (15.8% to 17.6%) | 28.7% (27.7% to 29.8%) | 47.4% (46.1% to 48.6%) |
| Google, tables only | 15.1% (14.1% to 15.9%) | 26.3% (25.1% to 27.4%) | 44.3% (43.1% to 45.6%) |
| Average of GBM and Google | 15.9% (14.9% to 16.8%) | 27.2% (26.2% to 28.4%) | 46.0% (44.8% to 47.2%) |
| The product's past return rate | 13.0% (12.1% to 13.9%) | 24.0% (22.9% to 25.2%) | 42.6% (41.4% to 44.0%) |
| True odds (the ceiling) | 24.9% (24.3% to 25.5%) | 38.9% (38.1% to 39.8%) | 56.4% (55.5% to 57.3%) |

## Twin orders: 1,066, of 1,066 customers

26.1% (23.5% to 28.5%) came back. Saying that of every order would give a log loss of 0.574 (0.547 to 0.599).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.536 (0.498 to 0.574) | 0.624 (0.588 to 0.658) | 0.594 (0.550 to 0.636) | 8.5 (8.0 to 9.2) | -8.5 (-9.2 to -7.9) |
| GBM | 0.671 (0.639 to 0.700) | 0.667 (0.630 to 0.700) | 0.560 (0.520 to 0.599) | 6.9 (6.3 to 7.5) | -6.9 (-7.5 to -6.3) |
| Google | 0.639 (0.607 to 0.670) | 0.670 (0.634 to 0.704) | 0.605 (0.573 to 0.640) | 9.1 (8.1 to 10.4) | +8.8 (+7.5 to +10.2) |
| GBM + Google | 0.740 (0.713 to 0.765) | 0.693 (0.656 to 0.726) | 0.541 (0.503 to 0.577) | 5.7 (5.1 to 6.3) | -5.7 (-6.3 to -5.0) |
| GBM, same formula without Google | 0.671 (0.639 to 0.700) | 0.667 (0.630 to 0.700) | 0.567 (0.525 to 0.607) | 8.2 (7.5 to 8.8) | -8.2 (-8.8 to -7.5) |
| GBM, tables only | 0.541 (0.500 to 0.579) | 0.621 (0.585 to 0.655) | 0.597 (0.552 to 0.641) | 8.9 (8.3 to 9.6) | -8.9 (-9.5 to -8.3) |
| GBM told the facts by hand | 0.797 (0.775 to 0.817) | 0.714 (0.678 to 0.749) | 0.519 (0.486 to 0.551) | 1.8 (1.2 to 2.5) | -1.7 (-2.4 to -1.1) |
| Google, tables only | 0.535 (0.495 to 0.574) | 0.623 (0.588 to 0.657) | 0.592 (0.549 to 0.635) | 7.1 (6.5 to 8.0) | -6.6 (-7.3 to -5.9) |
| Average of GBM and Google | 0.695 (0.665 to 0.724) | 0.686 (0.650 to 0.720) | 0.534 (0.504 to 0.564) | 3.0 (2.3 to 3.8) | +0.9 (+0.1 to +1.8) |
| The product's past return rate | 0.494 (0.455 to 0.532) | 0.604 (0.569 to 0.638) | 0.602 (0.558 to 0.646) | 8.8 (8.2 to 9.5) | -8.8 (-9.5 to -8.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.782 (0.749 to 0.810) | 0.473 (0.442 to 0.506) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.134 (-0.154 to -0.116) | -0.043 (-0.058 to -0.027) | +0.033 (+0.024 to +0.042) |
| Regression minus Google | -0.103 (-0.147 to -0.063) | -0.046 (-0.082 to -0.010) | -0.011 (-0.057 to +0.032) |
| Regression minus GBM + Google | -0.204 (-0.228 to -0.181) | -0.068 (-0.088 to -0.048) | +0.053 (+0.040 to +0.066) |
| GBM minus Google | +0.031 (-0.005 to +0.065) | -0.004 (-0.035 to +0.028) | -0.044 (-0.084 to -0.005) |
| GBM minus GBM + Google | -0.069 (-0.079 to -0.060) | -0.026 (-0.035 to -0.017) | +0.020 (+0.014 to +0.026) |
| Google minus GBM + Google | -0.101 (-0.130 to -0.071) | -0.022 (-0.048 to +0.004) | +0.064 (+0.029 to +0.099) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.0% (8.0% to 10.1%) | 17.4% (15.8% to 18.8%) | 30.1% (28.5% to 32.0%) |
| GBM | 10.1% (9.0% to 11.1%) | 20.3% (19.0% to 21.7%) | 35.5% (33.6% to 37.2%) |
| Google | 8.1% (7.0% to 9.0%) | 17.2% (15.8% to 18.4%) | 31.0% (29.5% to 32.9%) |
| GBM + Google | 11.4% (10.5% to 12.3%) | 20.6% (19.5% to 22.0%) | 37.1% (35.6% to 38.9%) |
| GBM, same formula without Google | 10.1% (9.0% to 11.1%) | 20.3% (19.0% to 21.7%) | 35.5% (33.6% to 37.2%) |
| GBM, tables only | 9.1% (8.1% to 10.2%) | 17.3% (15.6% to 18.7%) | 30.8% (28.8% to 32.7%) |
| GBM told the facts by hand | 11.7% (10.8% to 12.7%) | 22.7% (21.4% to 23.8%) | 39.4% (38.0% to 41.0%) |
| Google, tables only | 8.3% (7.1% to 9.4%) | 17.1% (15.7% to 18.6%) | 31.8% (30.1% to 33.7%) |
| Average of GBM and Google | 11.2% (10.2% to 12.1%) | 19.2% (18.0% to 20.7%) | 34.0% (32.0% to 35.5%) |
| The product's past return rate | 8.8% (8.2% to 9.6%) | 16.4% (15.6% to 17.5%) | 30.1% (28.7% to 31.6%) |
| True odds (the ceiling) | 14.5% (14.0% to 15.0%) | 26.5% (25.7% to 27.4%) | 46.0% (44.8% to 47.2%) |

## Twins: 533 pairs, 423 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 423 | All pairs, 533 | The other customer told something that is no problem with this product, 276 | The other customer told only of something that is over, and said so, 74 | The other customer told only of somebody else's problem, 73 | The other customer told nothing on the subject, 110 |
|---|---|---|---|---|---|---|
| Regression | 53.2% (48.4% to 57.9%) | 49.7% (45.0% to 54.0%) | 53.3% (47.4% to 59.1%) | 54.0% (41.9% to 64.9%) | 52.0% (40.8% to 63.1%) | 36.4% (27.3% to 45.7%) |
| GBM | 78.0% (73.8% to 81.8%) | 72.6% (68.7% to 76.4%) | 76.4% (71.1% to 81.2%) | 81.1% (70.7% to 89.2%) | 80.8% (70.3% to 89.0%) | 51.8% (41.8% to 60.9%) |
| Google | 86.5% (82.9% to 89.6%) | 85.4% (82.1% to 88.4%) | 84.4% (79.7% to 88.8%) | 93.2% (85.1% to 98.7%) | 87.7% (78.2% to 94.5%) | 80.9% (72.6% to 88.2%) |
| GBM + Google | 87.7% (84.2% to 90.8%) | 85.0% (81.7% to 88.0%) | 85.9% (81.3% to 89.9%) | 90.5% (81.7% to 96.0%) | 91.8% (83.2% to 97.3%) | 74.6% (65.7% to 82.7%) |
| GBM, same formula without Google | 78.0% (73.8% to 81.8%) | 72.6% (68.7% to 76.4%) | 76.4% (71.1% to 81.2%) | 81.1% (70.7% to 89.2%) | 80.8% (70.3% to 89.0%) | 51.8% (41.8% to 60.9%) |
| GBM, tables only | 54.6% (49.9% to 59.3%) | 50.3% (46.0% to 54.6%) | 51.8% (45.9% to 57.6%) | 60.8% (48.6% to 71.6%) | 58.9% (47.4% to 69.9%) | 33.6% (24.6% to 42.9%) |
| GBM told the facts by hand | 93.8% (91.1% to 96.0%) | 92.9% (90.4% to 94.9%) | 97.1% (94.4% to 98.9%) | 77.0% (66.2% to 86.5%) | 98.6% (92.6% to 100.0%) | 89.1% (81.9% to 94.5%) |
| Google, tables only | 56.5% (51.7% to 61.2%) | 52.2% (47.9% to 56.4%) | 52.2% (46.3% to 58.0%) | 66.2% (54.0% to 77.0%) | 63.0% (51.5% to 74.0%) | 35.4% (26.3% to 44.8%) |
| Average of GBM and Google | 88.4% (85.0% to 91.2%) | 86.3% (83.1% to 89.1%) | 86.2% (81.7% to 89.9%) | 94.6% (86.9% to 98.7%) | 90.4% (81.5% to 97.3%) | 78.2% (69.6% to 85.5%) |
| The product's past return rate | 50.0% (45.3% to 54.7%) | 50.0% (45.8% to 54.2%) | 50.0% (44.1% to 55.9%) | 50.0% (38.9% to 61.1%) | 50.0% (38.8% to 61.2%) | 50.0% (40.8% to 59.2%) |
| True odds (the ceiling) | 97.6% (95.7% to 99.1%) | 97.8% (96.1% to 98.9%) | 98.2% (95.8% to 99.6%) | 98.7% (92.7% to 100.0%) | 94.5% (86.7% to 98.6%) | 98.2% (93.6% to 100.0%) |
| Google, no photos | 84.2% (80.4% to 87.5%) | 81.4% (77.9% to 84.6%) | 81.2% (76.1% to 85.5%) | 91.9% (83.4% to 97.3%) | 87.7% (78.2% to 94.5%) | 70.9% (61.8% to 79.1%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (45.4% to 54.9%) | 50.2% (46.0% to 54.4%) |
| More returns refused | 49.9% (45.1% to 54.6%) | 50.0% (45.8% to 54.2%) |
| More text by the customer | 51.9% (47.1% to 56.7%) | 51.3% (47.1% to 55.6%) |
| More conversations | 49.9% (45.1% to 54.6%) | 48.8% (44.6% to 53.0%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 114 | 0.70 (0.56 to 0.80) | 0.72 (0.59 to 0.82) | 0.41 (0.21 to 0.56) | 0.73 (0.61 to 0.83) |
| Runs into something told in words only | 97 | 0.69 (0.53 to 0.80) | 0.71 (0.54 to 0.81) | 0.34 (0.12 to 0.54) | 0.71 (0.55 to 0.81) |
| Runs into something told by photo only (few) | 2 | -1.00 | -1.00 | -1.00 | -1.00 |
| Runs into something told in words and by photo (few) | 15 | 0.59 (0.04 to 0.89) | 0.65 (0.16 to 0.91) | 0.61 (0.11 to 0.92) | 0.76 (0.34 to 0.96) |
| Runs into something never told | 151 | 0.72 (0.62 to 0.80) | 0.73 (0.64 to 0.81) | 0.69 (0.58 to 0.77) | 0.74 (0.64 to 0.81) |
| Runs into nothing | 5,800 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 508 | 0.84 (0.80 to 0.87) | 0.84 (0.80 to 0.88) | 0.73 (0.67 to 0.78) | 0.84 (0.80 to 0.87) |
| Last contact by email | 2,162 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 1,496 | 0.81 (0.79 to 0.83) | 0.82 (0.80 to 0.84) | 0.74 (0.71 to 0.76) | 0.82 (0.80 to 0.84) |
| Last contact by phone | 2,407 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.74 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,039 | 0.78 (0.75 to 0.81) | 0.80 (0.77 to 0.82) | 0.74 (0.71 to 0.77) | 0.79 (0.77 to 0.82) |
| 2 or 3 conversations | 1,657 | 0.82 (0.80 to 0.84) | 0.82 (0.80 to 0.85) | 0.76 (0.73 to 0.78) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 1,712 | 0.82 (0.80 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.78) | 0.83 (0.82 to 0.85) |
| 8 or more conversations | 1,657 | 0.87 (0.85 to 0.88) | 0.88 (0.86 to 0.89) | 0.78 (0.75 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,199 | 0.85 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.75 (0.72 to 0.78) | 0.85 (0.83 to 0.87) |
| Told the shop a fact while being denied a return (few) | 27 | 0.70 (0.31 to 0.88) | 0.74 (0.38 to 0.91) | 0.60 (0.12 to 0.83) | 0.74 (0.39 to 0.91) |
| Never denied a return | 4,866 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,267 | 0.83 (0.81 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.74 to 0.80) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 9 | 0.62 | 0.63 | 0.85 | 0.63 |
| No approved return left unsent | 4,798 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 769 | 0.75 (0.72 to 0.79) | 0.76 (0.72 to 0.80) | 0.70 (0.65 to 0.74) | 0.76 (0.72 to 0.79) |
| Customer for a year or more | 5,296 | 0.83 (0.82 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 356 | 0.72 (0.65 to 0.77) | 0.75 (0.69 to 0.80) | 0.62 (0.55 to 0.68) | 0.74 (0.69 to 0.80) |
| On sale for 3 months or more | 5,709 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 3,735 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 2,330 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 482 | 76.8% (72.8% to 80.5%) | 395 | 87.6% (84.0% to 90.6%) | 80.8% (76.6% to 84.6%) |
| told by photo only | 118 | 39.8% (31.4% to 48.9%) | 116 | 76.7% (68.2% to 83.6%) | 44.0% (34.5% to 53.4%) |
| told in words and by photo | 36 | 80.6% (64.9% to 92.1%) | 22 | 90.9% (72.2% to 100.0%) | 77.3% (56.6% to 90.9%) |
| never told | 146 | 2.7% (0.0% to 6.8%) | 0 | - | - |
| told less than 3 months ago | 48 | 68.8% (54.4% to 81.6%) | 24 | 100.0% (86.2% to 100.0%) | 83.3% (64.1% to 95.8%) |
| told 3 to 12 months ago | 142 | 74.7% (66.7% to 81.7%) | 120 | 87.5% (80.4% to 93.3%) | 70.0% (61.3% to 77.5%) |
| told 1 to 2 years ago | 146 | 68.5% (60.6% to 75.5%) | 126 | 84.9% (77.6% to 91.3%) | 78.6% (70.6% to 85.7%) |
| told more than 2 years ago | 300 | 69.0% (63.2% to 74.1%) | 263 | 83.3% (78.3% to 87.8%) | 70.0% (63.9% to 75.3%) |
| told by email | 255 | 67.8% (61.9% to 73.3%) | 224 | 83.5% (78.1% to 88.4%) | 68.8% (62.4% to 75.0%) |
| told by chat | 178 | 65.7% (58.4% to 72.6%) | 141 | 83.7% (76.7% to 90.1%) | 68.1% (60.0% to 75.9%) |
| told by phone | 203 | 76.8% (70.6% to 82.8%) | 168 | 89.3% (83.7% to 94.0%) | 81.5% (75.0% to 86.9%) |
| told no fact while being denied a return | 607 | 69.8% (66.1% to 73.4%) | 507 | 86.0% (82.7% to 88.8%) | 72.4% (68.3% to 76.1%) |
| told a fact while being denied a return (few) | 29 | 75.9% (57.9% to 89.7%) | 26 | 73.1% (53.8% to 88.5%) | 76.9% (58.0% to 92.3%) |
| told no fact about a return approved but never sent | 628 | 70.2% (66.3% to 73.8%) | 529 | 85.4% (82.2% to 88.3%) | 72.6% (68.6% to 76.2%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 104 | 71.2% (61.8% to 79.8%) | 92 | 88.0% (79.8% to 94.6%) | 77.2% (67.6% to 84.8%) |
| 2 or 3 conversations | 212 | 75.0% (68.8% to 80.7%) | 195 | 84.1% (78.3% to 88.7%) | 70.3% (63.5% to 76.4%) |
| 4 to 7 conversations | 189 | 68.2% (61.3% to 74.5%) | 155 | 86.5% (80.2% to 91.0%) | 79.3% (72.3% to 85.2%) |
| 8 or more conversations | 131 | 64.1% (55.0% to 72.3%) | 91 | 83.5% (74.6% to 91.2%) | 61.5% (51.3% to 71.4%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 51 | 9.8% (2.0% to 21.0%) | 31 | 64.5% (46.9% to 80.7%) | 83.9% (67.4% to 96.8%) | 103 | 1.0% (0.0% to 5.3%) |
| petite | 47 | 61.7% (45.6% to 74.5%) | 36 | 86.1% (71.3% to 97.2%) | 66.7% (50.0% to 80.6%) | 59 | 10.2% (3.3% to 20.6%) |
| tall | 47 | 59.6% (44.9% to 73.5%) | 33 | 81.8% (65.6% to 93.9%) | 69.7% (52.7% to 84.9%) | 35 | 0.0% (0.0% to 10.4%) |
| iphone_home | 38 | 73.7% (58.0% to 86.8%) | 35 | 88.6% (74.1% to 97.1%) | 94.3% (81.4% to 100.0%) | 49 | 0.0% (0.0% to 7.3%) |
| hates_assembly (few) | 29 | 48.3% (31.0% to 65.6%) | 28 | 67.9% (49.3% to 85.7%) | 60.7% (42.4% to 78.6%) | 9 | 0.0% |
| no_apps (few) | 26 | 92.3% (75.9% to 100.0%) | 26 | 100.0% (87.1% to 100.0%) | 96.2% (81.1% to 100.0%) | 14 | 7.1% (0.0% to 31.5%) |
| wide_feet (few) | 26 | 100.0% (87.1% to 100.0%) | 22 | 90.9% (72.2% to 100.0%) | 63.6% (40.9% to 81.8%) | 29 | 6.9% (0.0% to 22.1%) |
| android_home (few) | 25 | 92.0% (75.0% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 100.0% (85.7% to 100.0%) | 39 | 0.0% (0.0% to 9.0%) |
| hates_synthetics (few) | 25 | 72.0% (52.1% to 88.0%) | 20 | 95.0% (76.4% to 100.0%) | 90.0% (69.9% to 100.0%) | 73 | 4.1% (0.0% to 11.5%) |
| low_sugar (few) | 20 | 85.0% (64.0% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 60.0% (33.3% to 86.7%) | 13 | 0.0% (0.0% to 24.2%) |
| sleeps_hot (few) | 20 | 95.0% (76.4% to 100.0%) | 19 | 94.7% (75.4% to 100.0%) | 73.7% (51.2% to 89.5%) | 12 | 8.3% (0.0% to 35.4%) |
| wool_itch (few) | 20 | 95.0% (76.4% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 56 | 0.0% (0.0% to 6.8%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 19 | 0.0% (0.0% to 16.8%) |
| tiny_counter (few) | 18 | 72.2% (49.1% to 88.9%) | 18 | 77.8% (54.8% to 94.4%) | 61.1% (38.6% to 83.3%) | 24 | 0.0% (0.0% to 13.8%) |
| helps_parent (few) | 17 | 11.8% (0.0% to 34.3%) | 15 | 60.0% (33.3% to 80.2%) | 46.7% (20.0% to 73.3%) | 29 | 0.0% (0.0% to 12.9%) |
| vegan (few) | 16 | 100.0% (80.6% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 100.0% (74.1% to 100.0%) | 29 | 10.3% (0.0% to 26.4%) |
| between_sizes (few) | 15 | 66.7% (40.0% to 86.7%) | 13 | 76.9% (49.7% to 100.0%) | 61.5% (35.5% to 84.6%) | 51 | 13.7% (5.5% to 25.7%) |
| nickel_allergy (few) | 13 | 92.3% (66.7% to 100.0%) | 11 | 90.9% (62.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 10 | 0.0% (0.0% to 27.8%) |
| no_outdoor_space (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 88.9% | 77.8% | 11 | 0.0% (0.0% to 25.9%) |
| partner_vetoes (few) | 13 | 53.8% (23.1% to 84.6%) | 7 | 100.0% | 71.4% | 42 | 0.0% (0.0% to 9.2%) |
| small_hands (few) | 13 | 76.9% (49.7% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 53.8% (23.1% to 76.9%) | 8 | 0.0% |
| induction_hob (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 63.6% (35.4% to 90.9%) | 18 | 0.0% (0.0% to 18.4%) |
| fragrance_sensitive (few) | 11 | 100.0% (74.1% to 100.0%) | 9 | 100.0% | 66.7% | 15 | 0.0% (0.0% to 21.5%) |
| back_injury (few) | 10 | 90.0% (59.6% to 100.0%) | 9 | 77.8% | 66.7% | 14 | 14.3% (0.0% to 39.9%) |
| gluten_free (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 88.9% | 10 | 0.0% (0.0% to 27.8%) |
| no_plastic_food (few) | 10 | 100.0% (72.2% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 8 | 0.0% |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 11 | 0.0% (0.0% to 27.8%) |
| one_event (few) | 9 | 11.1% | 9 | 88.9% | 44.4% | 19 | 0.0% (0.0% to 19.4%) |
| picky_cat (few) | 9 | 55.6% | 8 | 75.0% | 75.0% | 11 | 18.2% (0.0% to 48.3%) |
| heavy_chewer (few) | 7 | 71.4% | 7 | 100.0% | 57.1% | 11 | 9.1% (0.0% to 37.7%) |
| old_wiring (few) | 7 | 28.6% | 7 | 71.4% | 57.1% | 7 | 0.0% |
| weak_wifi (few) | 7 | 85.7% | 7 | 71.4% | 71.4% | 4 | 0.0% |
| low_vision (few) | 6 | 66.7% | 5 | 60.0% | 60.0% | 12 | 0.0% (0.0% to 25.9%) |
| mouthing_toddler (few) | 6 | 33.3% | 6 | 66.7% | 83.3% | 13 | 0.0% (0.0% to 24.2%) |
| narrow_feet (few) | 5 | 80.0% | 5 | 80.0% | 20.0% | 18 | 0.0% (0.0% to 18.4%) |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 13 | 7.7% (0.0% to 33.3%) |
| narrow_stairs (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 5 | 20.0% |
| noise_sensitive (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 12 | 0.0% (0.0% to 24.2%) |
| big_head (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| old_tv (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 6 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 7 | 14.3% |
| wrist_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 5,759 | 103 | 0.950 (0.930 to 0.967) | 59.2% (49.0% to 68.7%) | 1.0% (0.8% to 1.4%) |
| twins | 1,066 | 533 | 0.926 (0.910 to 0.940) | 72.2% (68.3% to 76.0%) | 3.0% (1.7% to 4.8%) |

### What the photos add

Everyday orders with a photo in view, 2,329: ranking score 0.766 (0.746 to 0.786) with photos, 0.774 (0.754 to 0.793) without, difference -0.008 (-0.015 to -0.002).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 395 | 87.6% (84.0% to 90.6%) | 87.6% (84.0% to 90.6%) | +0.0 (-1.2 to +1.2) |
| told by photo only | 116 | 76.7% (68.2% to 84.5%) | 58.6% (49.5% to 68.1%) | +18.1 (+10.2 to +25.9) |
| told in words and by photo (few) | 22 | 90.9% (72.2% to 100.0%) | 90.9% (72.2% to 100.0%) | +0.0 (-16.8 to +16.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 147 | 110 | -0.04 (-0.18 to +0.09) | +0.02 (-0.09 to +0.13) | -0.03 (-0.14 to +0.08) |
| twins, over or somebody else's, against all others | 147 | 386 | -0.13 (-0.23 to -0.02) | -0.04 (-0.12 to +0.05) | -0.08 (-0.16 to +0.01) |
| twins, over | 74 | 110 | -0.12 (-0.26 to +0.03) | +0.04 (-0.08 to +0.16) | -0.04 (-0.15 to +0.08) |
| twins, somebody else's | 73 | 110 | +0.06 (-0.11 to +0.23) | +0.00 (-0.14 to +0.15) | -0.01 (-0.15 to +0.14) |
| twins, no problem with this product | 276 | 110 | +0.13 (+0.02 to +0.25) | +0.09 (-0.01 to +0.19) | +0.08 (-0.03 to +0.18) |
| everyday, any | 472 | 5038 | +0.08 (+0.02 to +0.16) | +0.03 (-0.02 to +0.09) | +0.04 (-0.02 to +0.09) |
| everyday, over | 15 | 5038 | -0.05 (-0.38 to +0.25) | +0.13 (-0.10 to +0.36) | +0.06 (-0.16 to +0.30) |
| everyday, no problem with this product | 459 | 5038 | +0.09 (+0.02 to +0.16) | +0.03 (-0.03 to +0.09) | +0.04 (-0.03 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 7,132 | 0 | 0 | 49,663,875 | 5,236 | 41,510 | 0.64 |
| test | tables | 7,134 | 0 | 0 | 29,784,014 | 3,275 | 24,889 | 0.48 |
| test | no_photos | 2,749 | 0 | 0 | 25,150,260 | 7,777 | 39,870 | 0.58 |
| past | messy | 3,636 | 0 | 0 | 15,386,868 | 3,178 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K85TYEAJZDR | Laundry Detergent Pods, 112 Count | 3% | 4% | 47% | 7% | 34% | yes |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 22% | 26% | no |
| Twins: told something that is no problem with this product | KCTQBAVF5BK | Women's Wide Walking Shoes, Adjustable Strap | 34% | 32% | 21% | 28% | 22% | no |
| Twins: told only old news or somebody else's problem | KQYPZC2AHW6 | 4K Indoor/Outdoor Security Camera | 10% | 11% | 15% | 10% | 6% | no |
| Twins: told nothing on the subject | KSGHKRY7AMZ | Ergonomic Mesh Office Chair with Headrest | 13% | 12% | 15% | 11% | 9% | no |
| Everyday: runs into something told in words | KJF5GXE4EB6 | Vegan Leather Lace-Up Boots | 29% | 30% | 39% | 29% | 53% | no |
| Everyday: runs into something a photo showed | KBMQFGM5AJE | Gold-Tone Hoop Earrings, 3 Pairs | 6% | 6% | 37% | 9% | 16% | no |
| Everyday: runs into something never told | K3Q89SDP355 | Wool Watch Cap | 14% | 14% | 27% | 14% | 62% | no |
| Everyday: a false lead | KKDVN34RCC4 | Wool Watch Cap | 9% | 10% | 13% | 10% | 6% | no |
| Everyday: runs into nothing and came back | KEEKJYEH6R7 | Multi-Styler with 5 Attachments | 15% | 13% | 20% | 12% | 19% | yes |
| Everyday: runs into nothing and was kept | K3AQY8PKCVT | Nonstick Griddle Pan, 11 in | 11% | 10% | 11% | 10% | 10% | no |
| All test orders: the customer told a fact while being denied a return | KHEPFQW248M | Packable Rain Jacket, Taped Seams | 35% | 33% | 23% | 29% | 4% | no |
