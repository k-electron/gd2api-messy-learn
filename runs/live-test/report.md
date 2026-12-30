# Report: live-test

> **PROVISIONAL: 7,089 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 3,613 of 9,410 past orders.**

Made 2026-12-30 17:44 UTC from 7,089 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.091 to -0.073), n = 6,028 of 3,007 customers<br>What M1 can show is limited: 113 of these orders (1.9% (1.5% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.090 to -0.072), n = 6,028 of 3,007 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.003 to +0.000), n = 6,028 of 3,007 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.009 to +0.006). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.031 to -0.019), n = 6,028 of 3,007 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.7% (83.1% to 89.8%), n = 421<br>Google minus GBM, hard twins: right twins +8.8 (+4.3 to +13.3) points, n = 421<br>Hard pairs whose other customer told of something harmless here, 275: Google 84.4% (79.6% to 88.7%), GBM 76.4% (71.0% to 81.1%).<br>Hard pairs whose other customer told of something over, and said so, 73: Google 94.5% (86.7% to 98.6%), GBM 80.8% (70.3% to 89.0%).<br>Of these, an agent answered that it does not stand in the way, 40: Google 95.0% (83.5% to 100.0%), GBM 75.0% (59.8% to 87.5%).<br>Of these, an agent did not answer that it does not stand in the way, 33: Google 93.9% (80.4% to 100.0%), GBM 87.9% (72.7% to 97.0%).<br>Hard pairs whose other customer told of somebody else's problem, 73: Google 87.7% (78.2% to 94.5%), GBM 80.8% (70.3% to 89.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (3.1 to 3.8) points, n = 6,028 of 3,007 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+3.1 to +3.8) points, n = 6,028 of 3,007 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.9% (68.0% to 87.3%), n = 71<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 67.6% (56.1% to 77.5%), n = 71<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +11.3 (+2.8 to +21.1) points, n = 71<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 71 pairs: 78.9% (68.0% to 87.3%) with photos, 67.6% (56.1% to 77.5%) without. The photos move Google from the wrong customer to the right one in 9 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 43 pairs remain without the 28 in which a customer's words describe another view than the picture: 74.4% (59.8% to 88.4%) with photos, 62.8% (47.9% to 76.7%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1.<br>All 80 hard pairs told by photo only: 81.2% (71.3% to 88.8%) with photos, 70.0% (59.2% to 80.0%) without. The photos move Google from the wrong customer to the right one in 10 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.6% (44.7% to 66.0%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.033 (-0.168 to 0.103), n = 109 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.002 to +0.003), n = 6,028 of 3,007 customers<br>The gain is too small to matter. |

## Everyday orders: 6,028, of 3,007 customers

Orders of one customer are alike, so they tell as much as 4,284 independent orders would about the true odds, and as 5,569 about what came back.

14.1% (13.1% to 15.0%) came back. Saying that of every order would give a log loss of 0.406 (0.389 to 0.423).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.826 (0.816 to 0.836) | 0.746 (0.727 to 0.763) | 0.358 (0.342 to 0.374) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM | 0.837 (0.826 to 0.846) | 0.749 (0.732 to 0.767) | 0.356 (0.341 to 0.372) | 0.4 (0.3 to 0.7) | +0.3 (-0.1 to +0.6) |
| Google | 0.755 (0.742 to 0.768) | 0.723 (0.706 to 0.741) | 0.376 (0.361 to 0.391) | 3.5 (3.1 to 3.8) | +3.5 (+3.1 to +3.8) |
| GBM + Google | 0.835 (0.825 to 0.845) | 0.749 (0.731 to 0.767) | 0.356 (0.341 to 0.373) | 0.7 (0.4 to 0.9) | -0.3 (-0.7 to -0.0) |
| GBM, same formula without Google | 0.837 (0.826 to 0.846) | 0.749 (0.732 to 0.767) | 0.357 (0.341 to 0.373) | 0.8 (0.5 to 1.1) | -0.5 (-0.9 to -0.2) |
| GBM, tables only | 0.836 (0.826 to 0.846) | 0.747 (0.730 to 0.764) | 0.357 (0.342 to 0.373) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM told the facts by hand | 0.839 (0.828 to 0.848) | 0.753 (0.736 to 0.770) | 0.354 (0.339 to 0.370) | 0.4 (0.3 to 0.8) | +0.2 (-0.1 to +0.5) |
| Google, tables only | 0.780 (0.767 to 0.792) | 0.728 (0.709 to 0.746) | 0.367 (0.351 to 0.383) | 1.3 (0.9 to 1.6) | +1.2 (+0.8 to +1.5) |
| Average of GBM and Google | 0.812 (0.800 to 0.823) | 0.741 (0.723 to 0.759) | 0.361 (0.346 to 0.376) | 1.8 (1.5 to 2.2) | +1.8 (+1.5 to +2.2) |
| The product's past return rate | 0.765 (0.752 to 0.778) | 0.723 (0.704 to 0.741) | 0.368 (0.352 to 0.384) | 0.3 (0.2 to 0.7) | +0.2 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.811 (0.795 to 0.826) | 0.318 (0.302 to 0.334) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.014 to -0.007) | -0.004 (-0.007 to -0.000) | +0.002 (+0.000 to +0.003) |
| Regression minus Google | +0.071 (+0.062 to +0.080) | +0.022 (+0.013 to +0.031) | -0.018 (-0.023 to -0.013) |
| Regression minus GBM + Google | -0.009 (-0.013 to -0.005) | -0.004 (-0.008 to +0.001) | +0.001 (-0.001 to +0.003) |
| GBM minus Google | +0.082 (+0.073 to +0.091) | +0.026 (+0.017 to +0.034) | -0.019 (-0.024 to -0.015) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.003) | +0.000 (-0.002 to +0.002) | -0.000 (-0.001 to +0.001) |
| Google minus GBM + Google | -0.080 (-0.089 to -0.072) | -0.026 (-0.033 to -0.018) | +0.019 (+0.014 to +0.024) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.6% (14.7% to 16.4%) | 27.9% (26.7% to 28.9%) | 46.2% (44.9% to 47.4%) |
| GBM | 16.1% (15.2% to 17.1%) | 28.5% (27.3% to 29.6%) | 47.1% (45.9% to 48.3%) |
| Google | 14.2% (13.3% to 15.1%) | 26.1% (24.9% to 27.2%) | 43.5% (42.2% to 44.7%) |
| GBM + Google | 16.1% (15.3% to 17.1%) | 28.6% (27.4% to 29.8%) | 47.2% (45.8% to 48.3%) |
| GBM, same formula without Google | 16.1% (15.2% to 17.1%) | 28.5% (27.3% to 29.6%) | 47.1% (45.9% to 48.3%) |
| GBM, tables only | 16.0% (15.1% to 16.9%) | 27.9% (26.9% to 29.1%) | 46.7% (45.5% to 47.9%) |
| GBM told the facts by hand | 16.7% (15.8% to 17.6%) | 28.7% (27.7% to 29.9%) | 47.4% (46.1% to 48.5%) |
| Google, tables only | 15.1% (14.2% to 15.9%) | 26.3% (25.2% to 27.5%) | 44.3% (43.1% to 45.7%) |
| Average of GBM and Google | 16.0% (15.0% to 16.8%) | 27.2% (26.2% to 28.4%) | 46.0% (44.8% to 47.3%) |
| The product's past return rate | 13.0% (12.2% to 14.0%) | 24.1% (23.1% to 25.3%) | 42.8% (41.5% to 44.1%) |
| True odds (the ceiling) | 24.9% (24.3% to 25.5%) | 39.0% (38.1% to 39.8%) | 56.5% (55.6% to 57.3%) |

## Twin orders: 1,061, of 1,061 customers

26.0% (23.7% to 28.4%) came back. Saying that of every order would give a log loss of 0.573 (0.549 to 0.598).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.536 (0.496 to 0.576) | 0.624 (0.588 to 0.659) | 0.592 (0.549 to 0.636) | 8.5 (7.9 to 9.2) | -8.5 (-9.2 to -7.8) |
| GBM | 0.670 (0.637 to 0.700) | 0.667 (0.631 to 0.703) | 0.559 (0.521 to 0.599) | 6.9 (6.2 to 7.5) | -6.9 (-7.5 to -6.2) |
| Google | 0.642 (0.609 to 0.673) | 0.672 (0.636 to 0.708) | 0.604 (0.569 to 0.639) | 9.1 (8.2 to 10.5) | +8.9 (+7.5 to +10.2) |
| GBM + Google | 0.739 (0.711 to 0.765) | 0.693 (0.656 to 0.728) | 0.540 (0.505 to 0.576) | 5.6 (4.9 to 6.2) | -5.6 (-6.2 to -4.9) |
| GBM, same formula without Google | 0.670 (0.637 to 0.700) | 0.667 (0.631 to 0.703) | 0.565 (0.526 to 0.606) | 8.0 (7.4 to 8.7) | -8.0 (-8.7 to -7.4) |
| GBM, tables only | 0.541 (0.500 to 0.581) | 0.621 (0.584 to 0.657) | 0.595 (0.551 to 0.640) | 8.9 (8.3 to 9.6) | -8.9 (-9.5 to -8.2) |
| GBM told the facts by hand | 0.797 (0.774 to 0.817) | 0.714 (0.679 to 0.749) | 0.518 (0.487 to 0.550) | 1.7 (1.2 to 2.5) | -1.7 (-2.4 to -1.0) |
| Google, tables only | 0.536 (0.495 to 0.576) | 0.623 (0.586 to 0.660) | 0.591 (0.549 to 0.633) | 7.1 (6.4 to 7.9) | -6.5 (-7.3 to -5.8) |
| Average of GBM and Google | 0.697 (0.667 to 0.724) | 0.688 (0.651 to 0.723) | 0.533 (0.503 to 0.563) | 2.9 (2.3 to 3.8) | +1.0 (+0.1 to +1.9) |
| The product's past return rate | 0.494 (0.452 to 0.533) | 0.603 (0.569 to 0.637) | 0.601 (0.558 to 0.644) | 8.8 (8.2 to 9.5) | -8.8 (-9.5 to -8.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.780 (0.748 to 0.811) | 0.474 (0.443 to 0.506) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.134 (-0.154 to -0.115) | -0.043 (-0.059 to -0.028) | +0.033 (+0.024 to +0.042) |
| Regression minus Google | -0.106 (-0.147 to -0.064) | -0.048 (-0.087 to -0.010) | -0.011 (-0.056 to +0.035) |
| Regression minus GBM + Google | -0.203 (-0.228 to -0.180) | -0.068 (-0.089 to -0.048) | +0.053 (+0.041 to +0.066) |
| GBM minus Google | +0.028 (-0.009 to +0.064) | -0.005 (-0.038 to +0.029) | -0.044 (-0.084 to -0.003) |
| GBM minus GBM + Google | -0.069 (-0.078 to -0.060) | -0.025 (-0.035 to -0.016) | +0.020 (+0.014 to +0.026) |
| Google minus GBM + Google | -0.097 (-0.128 to -0.068) | -0.020 (-0.047 to +0.006) | +0.064 (+0.029 to +0.099) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.0% (8.0% to 10.2%) | 17.5% (15.7% to 18.9%) | 30.1% (28.4% to 32.0%) |
| GBM | 10.2% (9.1% to 11.2%) | 20.5% (19.1% to 21.8%) | 35.6% (33.7% to 37.3%) |
| Google | 8.1% (7.1% to 9.0%) | 17.2% (15.8% to 18.5%) | 31.2% (29.5% to 33.0%) |
| GBM + Google | 11.4% (10.6% to 12.5%) | 20.8% (19.6% to 22.1%) | 37.2% (35.7% to 39.0%) |
| GBM, same formula without Google | 10.2% (9.1% to 11.2%) | 20.5% (19.1% to 21.8%) | 35.6% (33.7% to 37.3%) |
| GBM, tables only | 9.1% (8.1% to 10.3%) | 17.4% (15.6% to 18.9%) | 30.8% (28.7% to 32.6%) |
| GBM told the facts by hand | 11.8% (10.8% to 12.7%) | 22.8% (21.5% to 23.9%) | 39.5% (38.0% to 41.2%) |
| Google, tables only | 8.4% (7.1% to 9.5%) | 17.2% (15.7% to 18.8%) | 31.8% (30.0% to 33.7%) |
| Average of GBM and Google | 11.3% (10.2% to 12.2%) | 19.3% (18.0% to 20.8%) | 34.2% (32.2% to 35.7%) |
| The product's past return rate | 8.8% (8.2% to 9.5%) | 16.4% (15.5% to 17.5%) | 30.0% (28.7% to 31.6%) |
| True odds (the ceiling) | 14.5% (14.0% to 15.1%) | 26.6% (25.7% to 27.4%) | 46.0% (44.8% to 47.2%) |

## Twins: 530 pairs, 421 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 421 | All pairs, 530 | The other customer told something that is no problem with this product, 275 | The other customer told only of something that is over, and said so, 73 | The other customer told only of somebody else's problem, 73 | The other customer told nothing on the subject, 109 |
|---|---|---|---|---|---|---|
| Regression | 53.2% (48.4% to 57.9%) | 49.8% (45.5% to 54.0%) | 53.1% (46.9% to 58.9%) | 54.8% (43.4% to 65.8%) | 52.0% (40.8% to 63.1%) | 36.7% (28.2% to 46.1%) |
| GBM | 77.9% (73.7% to 81.7%) | 72.6% (68.7% to 76.4%) | 76.4% (71.0% to 81.1%) | 80.8% (70.3% to 89.0%) | 80.8% (70.3% to 89.0%) | 52.3% (43.0% to 61.5%) |
| Google | 86.7% (83.1% to 89.8%) | 85.7% (82.4% to 88.5%) | 84.4% (79.6% to 88.7%) | 94.5% (86.7% to 98.6%) | 87.7% (78.2% to 94.5%) | 81.7% (73.4% to 88.1%) |
| GBM + Google | 87.6% (84.2% to 90.5%) | 85.3% (82.0% to 88.5%) | 85.8% (81.2% to 89.8%) | 90.4% (81.5% to 95.9%) | 91.8% (83.2% to 97.3%) | 76.1% (67.3% to 83.5%) |
| GBM, same formula without Google | 77.9% (73.7% to 81.7%) | 72.6% (68.7% to 76.4%) | 76.4% (71.0% to 81.1%) | 80.8% (70.3% to 89.0%) | 80.8% (70.3% to 89.0%) | 52.3% (43.0% to 61.5%) |
| GBM, tables only | 54.6% (49.9% to 59.3%) | 50.4% (46.1% to 54.7%) | 52.0% (46.1% to 57.8%) | 60.3% (48.8% to 71.2%) | 58.9% (47.4% to 69.9%) | 33.9% (25.7% to 43.2%) |
| GBM told the facts by hand | 93.8% (91.1% to 96.0%) | 93.0% (90.5% to 95.1%) | 97.1% (94.4% to 98.9%) | 76.7% (65.8% to 84.9%) | 98.6% (92.6% to 100.0%) | 89.9% (82.8% to 95.4%) |
| Google, tables only | 56.5% (51.5% to 61.2%) | 52.3% (48.0% to 56.6%) | 52.0% (45.5% to 57.8%) | 67.1% (55.7% to 76.8%) | 63.0% (51.5% to 74.0%) | 35.8% (27.4% to 45.1%) |
| Average of GBM and Google | 88.4% (85.0% to 91.2%) | 86.4% (83.2% to 89.2%) | 86.2% (81.6% to 90.2%) | 94.5% (86.7% to 98.6%) | 90.4% (81.5% to 97.3%) | 78.9% (70.3% to 86.2%) |
| The product's past return rate | 50.0% (45.2% to 54.8%) | 50.0% (45.8% to 54.2%) | 50.0% (44.1% to 55.9%) | 50.0% (38.8% to 61.2%) | 50.0% (38.8% to 61.2%) | 50.0% (40.8% to 59.2%) |
| True odds (the ceiling) | 97.6% (95.7% to 98.8%) | 97.7% (96.1% to 98.9%) | 98.2% (95.8% to 99.6%) | 98.6% (92.6% to 100.0%) | 94.5% (86.7% to 98.6%) | 98.2% (93.6% to 100.0%) |
| Google, no photos | 84.3% (80.5% to 87.6%) | 81.7% (78.2% to 84.9%) | 81.1% (76.0% to 85.5%) | 93.2% (85.0% to 98.6%) | 87.7% (78.2% to 94.5%) | 71.6% (62.4% to 79.2%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (45.4% to 54.9%) | 50.2% (46.0% to 54.4%) |
| More returns refused | 49.9% (45.1% to 54.6%) | 50.0% (45.8% to 54.2%) |
| More text by the customer | 51.9% (47.1% to 56.6%) | 51.4% (47.2% to 55.9%) |
| More conversations | 49.8% (45.0% to 54.5%) | 48.7% (44.5% to 52.9%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 113 | 0.70 (0.57 to 0.80) | 0.71 (0.59 to 0.82) | 0.41 (0.22 to 0.58) | 0.73 (0.61 to 0.82) |
| Runs into something told in words only | 96 | 0.69 (0.54 to 0.81) | 0.70 (0.55 to 0.83) | 0.35 (0.14 to 0.54) | 0.70 (0.55 to 0.82) |
| Runs into something told by photo only (few) | 2 | -1.00 | -1.00 | -1.00 | -1.00 |
| Runs into something told in words and by photo (few) | 15 | 0.59 (0.04 to 0.89) | 0.65 (0.16 to 0.91) | 0.61 (0.11 to 0.92) | 0.76 (0.34 to 0.96) |
| Runs into something never told | 151 | 0.72 (0.62 to 0.80) | 0.73 (0.64 to 0.81) | 0.69 (0.58 to 0.77) | 0.74 (0.64 to 0.81) |
| Runs into nothing | 5,764 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 503 | 0.84 (0.80 to 0.87) | 0.84 (0.80 to 0.87) | 0.73 (0.67 to 0.78) | 0.84 (0.80 to 0.87) |
| Last contact by email | 2,145 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 1,491 | 0.81 (0.79 to 0.83) | 0.82 (0.80 to 0.84) | 0.74 (0.71 to 0.76) | 0.82 (0.80 to 0.84) |
| Last contact by phone | 2,392 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,035 | 0.78 (0.75 to 0.81) | 0.80 (0.77 to 0.82) | 0.74 (0.71 to 0.78) | 0.79 (0.77 to 0.82) |
| 2 or 3 conversations | 1,649 | 0.82 (0.80 to 0.84) | 0.82 (0.80 to 0.84) | 0.76 (0.73 to 0.78) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 1,700 | 0.82 (0.80 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.78) | 0.83 (0.82 to 0.85) |
| 8 or more conversations | 1,644 | 0.87 (0.85 to 0.88) | 0.88 (0.86 to 0.89) | 0.78 (0.75 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,190 | 0.85 (0.82 to 0.87) | 0.85 (0.83 to 0.87) | 0.75 (0.71 to 0.78) | 0.85 (0.83 to 0.87) |
| Told the shop a fact while being denied a return (few) | 26 | 0.71 (0.32 to 0.88) | 0.75 (0.39 to 0.91) | 0.57 (0.06 to 0.83) | 0.75 (0.39 to 0.91) |
| Never denied a return | 4,838 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,263 | 0.83 (0.81 to 0.86) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.80) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 9 | 0.62 | 0.63 | 0.85 | 0.63 |
| No approved return left unsent | 4,765 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 767 | 0.76 (0.72 to 0.79) | 0.76 (0.73 to 0.79) | 0.70 (0.65 to 0.74) | 0.76 (0.72 to 0.79) |
| Customer for a year or more | 5,261 | 0.83 (0.82 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 356 | 0.72 (0.65 to 0.77) | 0.75 (0.69 to 0.80) | 0.62 (0.55 to 0.68) | 0.74 (0.69 to 0.80) |
| On sale for 3 months or more | 5,672 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 3,716 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 2,312 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 478 | 76.6% (72.5% to 80.2%) | 392 | 88.0% (84.4% to 91.1%) | 80.9% (76.7% to 85.0%) |
| told by photo only | 118 | 39.8% (31.4% to 48.9%) | 116 | 76.7% (68.2% to 83.6%) | 44.0% (34.5% to 53.4%) |
| told in words and by photo | 36 | 80.6% (64.9% to 92.1%) | 22 | 90.9% (72.2% to 100.0%) | 77.3% (56.6% to 90.9%) |
| never told | 146 | 2.7% (0.0% to 6.8%) | 0 | - | - |
| told less than 3 months ago | 48 | 68.8% (54.4% to 81.6%) | 24 | 100.0% (86.2% to 100.0%) | 83.3% (64.1% to 95.8%) |
| told 3 to 12 months ago | 141 | 74.5% (66.5% to 81.6%) | 119 | 88.2% (81.2% to 93.3%) | 69.8% (61.0% to 77.3%) |
| told 1 to 2 years ago | 145 | 68.3% (60.3% to 75.3%) | 125 | 84.8% (77.5% to 91.2%) | 78.4% (70.4% to 84.8%) |
| told more than 2 years ago | 298 | 68.8% (63.3% to 74.2%) | 262 | 83.6% (78.6% to 88.2%) | 70.2% (64.4% to 75.6%) |
| told by email | 253 | 67.6% (60.9% to 73.1%) | 223 | 83.9% (78.5% to 88.3%) | 68.6% (62.3% to 74.5%) |
| told by chat | 177 | 65.5% (58.2% to 72.3%) | 140 | 84.3% (77.3% to 90.0%) | 68.6% (60.5% to 76.4%) |
| told by phone | 202 | 76.7% (70.3% to 82.2%) | 167 | 89.2% (83.6% to 93.4%) | 81.4% (74.9% to 87.4%) |
| told no fact while being denied a return | 604 | 69.7% (65.9% to 73.3%) | 505 | 86.1% (82.8% to 89.1%) | 72.3% (68.2% to 76.0%) |
| told a fact while being denied a return (few) | 28 | 75.0% (56.6% to 89.3%) | 25 | 76.0% (56.0% to 92.0%) | 80.0% (60.9% to 92.0%) |
| told no fact about a return approved but never sent | 624 | 70.0% (66.3% to 73.5%) | 526 | 85.7% (82.5% to 88.8%) | 72.6% (68.7% to 76.3%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 104 | 71.2% (61.8% to 79.8%) | 92 | 88.0% (79.8% to 94.6%) | 77.2% (67.6% to 84.8%) |
| 2 or 3 conversations | 209 | 74.6% (68.3% to 80.4%) | 193 | 85.0% (79.2% to 89.6%) | 70.5% (63.7% to 76.7%) |
| 4 to 7 conversations | 188 | 68.1% (61.1% to 74.7%) | 154 | 86.4% (80.0% to 91.6%) | 79.2% (72.1% to 85.7%) |
| 8 or more conversations | 131 | 64.1% (55.0% to 72.3%) | 91 | 83.5% (74.6% to 91.2%) | 61.5% (51.3% to 71.4%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 51 | 9.8% (2.0% to 21.0%) | 31 | 64.5% (46.9% to 80.7%) | 83.9% (67.4% to 96.8%) | 102 | 1.0% (0.0% to 5.4%) |
| petite | 47 | 61.7% (45.6% to 74.5%) | 36 | 86.1% (71.3% to 97.2%) | 66.7% (50.0% to 80.6%) | 58 | 10.3% (3.4% to 20.9%) |
| tall | 47 | 59.6% (44.9% to 73.5%) | 33 | 81.8% (65.6% to 93.9%) | 69.7% (52.7% to 84.9%) | 35 | 0.0% (0.0% to 10.4%) |
| iphone_home | 37 | 73.0% (56.8% to 86.5%) | 35 | 88.6% (74.1% to 97.1%) | 94.3% (81.4% to 100.0%) | 49 | 0.0% (0.0% to 7.3%) |
| hates_assembly (few) | 29 | 48.3% (31.0% to 65.6%) | 28 | 67.9% (49.3% to 85.7%) | 60.7% (42.4% to 78.6%) | 9 | 0.0% |
| no_apps (few) | 26 | 92.3% (75.9% to 100.0%) | 26 | 100.0% (87.1% to 100.0%) | 96.2% (81.1% to 100.0%) | 14 | 7.1% (0.0% to 31.5%) |
| wide_feet (few) | 26 | 100.0% (87.1% to 100.0%) | 22 | 90.9% (72.2% to 100.0%) | 63.6% (40.9% to 81.8%) | 29 | 6.9% (0.0% to 22.1%) |
| hates_synthetics (few) | 25 | 72.0% (52.1% to 88.0%) | 20 | 95.0% (76.4% to 100.0%) | 90.0% (69.9% to 100.0%) | 71 | 2.8% (0.0% to 9.8%) |
| android_home (few) | 24 | 91.7% (74.2% to 100.0%) | 22 | 95.5% (78.2% to 100.0%) | 100.0% (85.1% to 100.0%) | 39 | 0.0% (0.0% to 9.0%) |
| low_sugar (few) | 20 | 85.0% (64.0% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 60.0% (33.3% to 86.7%) | 13 | 0.0% (0.0% to 24.2%) |
| sleeps_hot (few) | 20 | 95.0% (76.4% to 100.0%) | 19 | 94.7% (75.4% to 100.0%) | 73.7% (51.2% to 89.5%) | 12 | 8.3% (0.0% to 35.4%) |
| wool_itch (few) | 20 | 95.0% (76.4% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 56 | 0.0% (0.0% to 6.8%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 19 | 0.0% (0.0% to 16.8%) |
| tiny_counter (few) | 18 | 72.2% (49.1% to 88.9%) | 18 | 77.8% (54.8% to 94.4%) | 61.1% (38.6% to 83.3%) | 24 | 0.0% (0.0% to 13.8%) |
| helps_parent (few) | 17 | 11.8% (0.0% to 34.3%) | 15 | 60.0% (33.3% to 80.2%) | 46.7% (20.0% to 73.3%) | 29 | 0.0% (0.0% to 12.9%) |
| vegan (few) | 16 | 100.0% (80.6% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 100.0% (74.1% to 100.0%) | 29 | 10.3% (0.0% to 26.4%) |
| between_sizes (few) | 14 | 64.3% (35.7% to 85.7%) | 12 | 83.3% (55.2% to 100.0%) | 66.7% (39.1% to 91.7%) | 51 | 13.7% (5.5% to 25.7%) |
| nickel_allergy (few) | 13 | 92.3% (66.7% to 100.0%) | 11 | 90.9% (62.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 10 | 0.0% (0.0% to 27.8%) |
| no_outdoor_space (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 88.9% | 77.8% | 11 | 0.0% (0.0% to 25.9%) |
| partner_vetoes (few) | 13 | 53.8% (23.1% to 84.6%) | 7 | 100.0% | 71.4% | 42 | 0.0% (0.0% to 9.2%) |
| small_hands (few) | 13 | 76.9% (49.7% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 53.8% (23.1% to 76.9%) | 8 | 0.0% |
| induction_hob (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 63.6% (35.4% to 90.9%) | 18 | 0.0% (0.0% to 18.4%) |
| fragrance_sensitive (few) | 11 | 100.0% (74.1% to 100.0%) | 9 | 100.0% | 66.7% | 15 | 0.0% (0.0% to 21.5%) |
| back_injury (few) | 10 | 90.0% (59.6% to 100.0%) | 9 | 77.8% | 66.7% | 13 | 7.7% (0.0% to 33.3%) |
| gluten_free (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 88.9% | 10 | 0.0% (0.0% to 27.8%) |
| no_plastic_food (few) | 10 | 100.0% (72.2% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 8 | 0.0% |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 11 | 0.0% (0.0% to 27.8%) |
| one_event (few) | 9 | 11.1% | 9 | 88.9% | 44.4% | 19 | 0.0% (0.0% to 19.4%) |
| picky_cat (few) | 9 | 55.6% | 8 | 75.0% | 75.0% | 11 | 18.2% (0.0% to 48.3%) |
| heavy_chewer (few) | 7 | 71.4% | 7 | 100.0% | 57.1% | 11 | 9.1% (0.0% to 37.7%) |
| old_wiring (few) | 7 | 28.6% | 7 | 71.4% | 57.1% | 7 | 0.0% |
| weak_wifi (few) | 7 | 85.7% | 7 | 71.4% | 71.4% | 4 | 0.0% |
| low_vision (few) | 6 | 66.7% | 5 | 60.0% | 60.0% | 12 | 0.0% (0.0% to 25.9%) |
| mouthing_toddler (few) | 5 | 20.0% | 5 | 80.0% | 80.0% | 12 | 0.0% (0.0% to 25.9%) |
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
| everyday | 5,724 | 102 | 0.950 (0.929 to 0.968) | 58.8% (48.9% to 68.1%) | 1.0% (0.8% to 1.3%) |
| twins | 1,061 | 530 | 0.925 (0.909 to 0.941) | 72.1% (68.1% to 76.0%) | 3.0% (1.7% to 4.8%) |

### What the photos add

Everyday orders with a photo in view, 2,311: ranking score 0.766 (0.746 to 0.786) with photos, 0.774 (0.755 to 0.793) without, difference -0.008 (-0.015 to -0.002).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 392 | 88.0% (84.4% to 91.1%) | 88.0% (84.4% to 91.1%) | +0.0 (-1.2 to +1.2) |
| told by photo only | 116 | 76.7% (68.2% to 84.5%) | 58.6% (49.5% to 68.1%) | +18.1 (+10.2 to +25.9) |
| told in words and by photo (few) | 22 | 90.9% (72.2% to 100.0%) | 90.9% (72.2% to 100.0%) | +0.0 (-16.8 to +16.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 146 | 109 | -0.03 (-0.17 to +0.11) | +0.03 (-0.08 to +0.14) | -0.02 (-0.13 to +0.09) |
| twins, over or somebody else's, against all others | 146 | 384 | -0.13 (-0.24 to -0.02) | -0.04 (-0.13 to +0.05) | -0.08 (-0.17 to +0.01) |
| twins, over | 73 | 109 | -0.12 (-0.25 to +0.03) | +0.05 (-0.06 to +0.16) | -0.03 (-0.15 to +0.08) |
| twins, somebody else's | 73 | 109 | +0.06 (-0.11 to +0.24) | +0.01 (-0.13 to +0.16) | -0.00 (-0.14 to +0.14) |
| twins, no problem with this product | 275 | 109 | +0.14 (+0.02 to +0.26) | +0.09 (-0.01 to +0.20) | +0.08 (-0.02 to +0.19) |
| everyday, any | 467 | 5009 | +0.08 (+0.02 to +0.15) | +0.03 (-0.03 to +0.08) | +0.03 (-0.02 to +0.09) |
| everyday, over | 15 | 5009 | -0.05 (-0.33 to +0.26) | +0.13 (-0.09 to +0.37) | +0.06 (-0.15 to +0.30) |
| everyday, no problem with this product | 454 | 5009 | +0.09 (+0.01 to +0.16) | +0.03 (-0.03 to +0.08) | +0.03 (-0.03 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 7,090 | 0 | 0 | 49,303,826 | 5,236 | 41,501 | 0.64 |
| test | tables | 7,092 | 0 | 0 | 29,571,909 | 3,274 | 24,889 | 0.48 |
| test | no_photos | 2,733 | 0 | 0 | 24,952,668 | 7,756 | 39,861 | 0.58 |
| past | messy | 3,613 | 0 | 0 | 15,311,497 | 3,183 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KH2SKVRN35V | Bread Maker, 2 lb Loaf | 35% | 41% | 48% | 41% | 50% | yes |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 22% | 26% | no |
| Twins: told something that is no problem with this product | KSDCQEAZC5V | 14K Gold Pendant Necklace, 18 in Chain | 10% | 9% | 21% | 10% | 12% | no |
| Twins: told only old news or somebody else's problem | KKGJVG2V6Q5 | Countertop Convection Oven, 10 Functions | 15% | 12% | 15% | 12% | 12% | no |
| Twins: told nothing on the subject | KSGHKRY7AMZ | Ergonomic Mesh Office Chair with Headrest | 13% | 12% | 15% | 12% | 9% | no |
| Everyday: runs into something told in words | KJF5GXE4EB6 | Vegan Leather Lace-Up Boots | 29% | 30% | 39% | 29% | 53% | no |
| Everyday: runs into something a photo showed | KBMQFGM5AJE | Gold-Tone Hoop Earrings, 3 Pairs | 6% | 6% | 37% | 9% | 16% | no |
| Everyday: runs into something never told | K3Q89SDP355 | Wool Watch Cap | 14% | 14% | 27% | 14% | 62% | no |
| Everyday: a false lead | KKDVN34RCC4 | Wool Watch Cap | 9% | 10% | 13% | 10% | 6% | no |
| Everyday: runs into nothing and came back | K5MGXYYANMB | High-Visibility Safety Vest, Class 2 | 14% | 15% | 20% | 14% | 20% | yes |
| Everyday: runs into nothing and was kept | KSYR8W3GYT7 | Console Charging Dock with Cooling Fan | 7% | 7% | 11% | 7% | 4% | no |
| All test orders: the customer told a fact while being denied a return | KP7K9TY22FN | Giant Breed Orthopedic Bed, 54 in | 18% | 23% | 21% | 25% | 28% | no |
