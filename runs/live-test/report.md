# Report: live-test

> **PROVISIONAL: 7,572 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 3,885 of 9,410 past orders.**

Made 2026-12-30 20:54 UTC from 7,572 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.080 (-0.089 to -0.072), n = 6,446 of 3,124 customers<br>What M1 can show is limited: 122 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.080 (-0.088 to -0.071), n = 6,446 of 3,124 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.003 to +0.000), n = 6,446 of 3,124 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.009 to +0.007). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.030 to -0.018), n = 6,446 of 3,124 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.5% (83.0% to 89.7%), n = 445<br>Google minus GBM, hard twins: right twins +8.3 (+3.8 to +13.0) points, n = 445<br>Hard pairs whose other customer told of something harmless here, 291: Google 84.9% (80.3% to 89.0%), GBM 77.0% (71.8% to 81.8%).<br>Hard pairs whose other customer told of something over, and said so, 77: Google 90.9% (82.4% to 96.1%), GBM 79.2% (68.9% to 88.3%).<br>Of these, an agent answered that it does not stand in the way, 43: Google 88.4% (75.5% to 97.7%), GBM 72.1% (57.3% to 83.7%).<br>Of these, an agent did not answer that it does not stand in the way, 34: Google 94.1% (80.9% to 100.0%), GBM 88.2% (73.4% to 97.1%).<br>Hard pairs whose other customer told of somebody else's problem, 77: Google 88.3% (79.2% to 94.8%), GBM 81.8% (71.8% to 89.6%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (3.1 to 3.9) points, n = 6,446 of 3,124 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+3.1 to +3.9) points, n = 6,446 of 3,124 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 79.7% (69.2% to 87.9%), n = 74<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 68.9% (57.7% to 78.4%), n = 74<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +10.8 (+2.7 to +19.1) points, n = 74<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 74 pairs: 79.7% (69.2% to 87.9%) with photos, 68.9% (57.7% to 78.4%) without. The photos move Google from the wrong customer to the right one in 9 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 45 pairs remain without the 29 in which a customer's words describe another view than the picture: 75.6% (61.3% to 86.7%) with photos, 64.4% (49.8% to 77.8%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1.<br>All 83 hard pairs told by photo only: 81.9% (72.3% to 90.4%) with photos, 71.1% (60.6% to 80.7%) without. The photos move Google from the wrong customer to the right one in 10 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.4% (44.7% to 65.6%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.035 (-0.154 to 0.092), n = 118 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.002 to +0.003), n = 6,446 of 3,124 customers<br>The gain is too small to matter. |

## Everyday orders: 6,446, of 3,124 customers

Orders of one customer are alike, so they tell as much as 4,506 independent orders would about the true odds, and as 6,103 about what came back.

14.2% (13.4% to 15.1%) came back. Saying that of every order would give a log loss of 0.409 (0.393 to 0.425).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.826 (0.816 to 0.836) | 0.743 (0.726 to 0.760) | 0.361 (0.346 to 0.376) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM | 0.837 (0.827 to 0.846) | 0.747 (0.731 to 0.763) | 0.359 (0.345 to 0.374) | 0.4 (0.3 to 0.8) | +0.3 (+0.0 to +0.6) |
| Google | 0.757 (0.744 to 0.769) | 0.721 (0.704 to 0.738) | 0.380 (0.365 to 0.394) | 3.5 (3.1 to 3.9) | +3.5 (+3.1 to +3.9) |
| GBM + Google | 0.836 (0.826 to 0.845) | 0.747 (0.730 to 0.763) | 0.360 (0.345 to 0.374) | 0.6 (0.4 to 0.9) | -0.0 (-0.3 to +0.3) |
| GBM, same formula without Google | 0.837 (0.827 to 0.846) | 0.747 (0.731 to 0.763) | 0.360 (0.345 to 0.375) | 0.5 (0.4 to 0.8) | -0.2 (-0.4 to +0.1) |
| GBM, tables only | 0.837 (0.827 to 0.846) | 0.745 (0.728 to 0.761) | 0.361 (0.346 to 0.376) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM told the facts by hand | 0.839 (0.829 to 0.848) | 0.751 (0.734 to 0.767) | 0.357 (0.343 to 0.372) | 0.4 (0.3 to 0.8) | +0.3 (-0.0 to +0.6) |
| Google, tables only | 0.781 (0.770 to 0.792) | 0.725 (0.708 to 0.742) | 0.371 (0.356 to 0.386) | 1.3 (1.0 to 1.6) | +1.2 (+0.9 to +1.5) |
| Average of GBM and Google | 0.812 (0.802 to 0.823) | 0.738 (0.722 to 0.755) | 0.364 (0.350 to 0.379) | 1.9 (1.6 to 2.2) | +1.9 (+1.6 to +2.2) |
| The product's past return rate | 0.765 (0.752 to 0.777) | 0.720 (0.703 to 0.737) | 0.371 (0.356 to 0.386) | 0.3 (0.2 to 0.7) | +0.2 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.807 (0.792 to 0.823) | 0.321 (0.305 to 0.336) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.014 to -0.008) | -0.004 (-0.007 to -0.001) | +0.002 (+0.000 to +0.003) |
| Regression minus Google | +0.070 (+0.061 to +0.078) | +0.022 (+0.013 to +0.031) | -0.018 (-0.024 to -0.013) |
| Regression minus GBM + Google | -0.009 (-0.013 to -0.006) | -0.004 (-0.007 to +0.000) | +0.001 (-0.000 to +0.003) |
| GBM minus Google | +0.080 (+0.072 to +0.089) | +0.026 (+0.018 to +0.035) | -0.020 (-0.025 to -0.015) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.003) | +0.000 (-0.001 to +0.002) | -0.000 (-0.001 to +0.001) |
| Google minus GBM + Google | -0.079 (-0.087 to -0.072) | -0.025 (-0.033 to -0.018) | +0.020 (+0.015 to +0.024) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.6% (14.7% to 16.4%) | 27.7% (26.7% to 28.8%) | 46.1% (44.9% to 47.3%) |
| GBM | 16.2% (15.3% to 17.1%) | 28.5% (27.4% to 29.6%) | 47.1% (45.8% to 48.3%) |
| Google | 14.1% (13.2% to 15.0%) | 26.1% (24.9% to 27.3%) | 43.6% (42.3% to 44.9%) |
| GBM + Google | 16.4% (15.5% to 17.2%) | 28.6% (27.4% to 29.6%) | 47.0% (45.8% to 48.2%) |
| GBM, same formula without Google | 16.2% (15.3% to 17.1%) | 28.5% (27.4% to 29.6%) | 47.1% (45.8% to 48.3%) |
| GBM, tables only | 16.0% (15.1% to 16.8%) | 28.0% (26.9% to 29.1%) | 46.7% (45.3% to 47.8%) |
| GBM told the facts by hand | 16.7% (15.9% to 17.6%) | 28.7% (27.7% to 29.9%) | 47.4% (46.1% to 48.5%) |
| Google, tables only | 15.0% (14.1% to 15.8%) | 26.3% (25.1% to 27.5%) | 44.4% (43.1% to 45.6%) |
| Average of GBM and Google | 15.8% (14.9% to 16.6%) | 27.3% (26.3% to 28.5%) | 46.1% (44.9% to 47.3%) |
| The product's past return rate | 12.9% (12.0% to 13.9%) | 23.9% (22.8% to 25.0%) | 42.4% (41.2% to 43.7%) |
| True odds (the ceiling) | 24.9% (24.3% to 25.5%) | 39.0% (38.1% to 39.8%) | 56.4% (55.6% to 57.3%) |

## Twin orders: 1,126, of 1,126 customers

25.7% (23.3% to 28.1%) came back. Saying that of every order would give a log loss of 0.570 (0.544 to 0.595).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.534 (0.493 to 0.569) | 0.618 (0.582 to 0.652) | 0.588 (0.546 to 0.631) | 8.6 (8.1 to 9.4) | -8.6 (-9.3 to -8.0) |
| GBM | 0.672 (0.639 to 0.700) | 0.661 (0.625 to 0.696) | 0.556 (0.518 to 0.596) | 7.0 (6.4 to 7.6) | -7.0 (-7.6 to -6.4) |
| Google | 0.645 (0.614 to 0.675) | 0.665 (0.630 to 0.699) | 0.607 (0.574 to 0.643) | 8.9 (8.0 to 10.2) | +8.6 (+7.3 to +9.9) |
| GBM + Google | 0.733 (0.705 to 0.758) | 0.683 (0.647 to 0.717) | 0.538 (0.503 to 0.574) | 5.5 (4.9 to 6.2) | -5.5 (-6.2 to -4.9) |
| GBM, same formula without Google | 0.672 (0.639 to 0.700) | 0.661 (0.625 to 0.696) | 0.559 (0.521 to 0.599) | 7.7 (7.1 to 8.3) | -7.7 (-8.3 to -7.1) |
| GBM, tables only | 0.540 (0.497 to 0.576) | 0.615 (0.579 to 0.650) | 0.591 (0.549 to 0.635) | 9.0 (8.4 to 9.7) | -9.0 (-9.7 to -8.4) |
| GBM told the facts by hand | 0.799 (0.776 to 0.819) | 0.707 (0.670 to 0.741) | 0.518 (0.488 to 0.552) | 1.8 (1.2 to 2.5) | -1.7 (-2.4 to -1.1) |
| Google, tables only | 0.536 (0.494 to 0.571) | 0.618 (0.581 to 0.652) | 0.588 (0.547 to 0.629) | 7.2 (6.5 to 8.1) | -6.8 (-7.4 to -6.0) |
| Average of GBM and Google | 0.700 (0.671 to 0.726) | 0.681 (0.645 to 0.715) | 0.533 (0.504 to 0.562) | 2.9 (2.2 to 3.8) | +0.8 (-0.0 to +1.7) |
| The product's past return rate | 0.488 (0.448 to 0.524) | 0.598 (0.565 to 0.630) | 0.596 (0.554 to 0.638) | 9.0 (8.4 to 9.7) | -9.0 (-9.7 to -8.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.775 (0.744 to 0.802) | 0.476 (0.446 to 0.509) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.138 (-0.157 to -0.121) | -0.043 (-0.059 to -0.028) | +0.032 (+0.023 to +0.041) |
| Regression minus Google | -0.111 (-0.151 to -0.070) | -0.047 (-0.083 to -0.010) | -0.019 (-0.064 to +0.023) |
| Regression minus GBM + Google | -0.199 (-0.223 to -0.178) | -0.065 (-0.086 to -0.045) | +0.050 (+0.038 to +0.063) |
| GBM minus Google | +0.027 (-0.008 to +0.062) | -0.004 (-0.036 to +0.029) | -0.051 (-0.090 to -0.013) |
| GBM minus GBM + Google | -0.061 (-0.071 to -0.052) | -0.022 (-0.032 to -0.013) | +0.018 (+0.012 to +0.024) |
| Google minus GBM + Google | -0.088 (-0.117 to -0.061) | -0.018 (-0.044 to +0.007) | +0.070 (+0.037 to +0.104) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.1% (8.0% to 10.1%) | 17.4% (16.0% to 19.0%) | 30.5% (28.6% to 32.2%) |
| GBM | 10.2% (9.2% to 11.2%) | 20.3% (19.0% to 21.8%) | 35.7% (33.9% to 37.2%) |
| Google | 8.2% (7.3% to 9.1%) | 17.1% (15.9% to 18.5%) | 31.7% (29.9% to 33.3%) |
| GBM + Google | 11.4% (10.4% to 12.3%) | 20.7% (19.5% to 22.1%) | 36.9% (35.5% to 38.8%) |
| GBM, same formula without Google | 10.2% (9.2% to 11.2%) | 20.3% (19.0% to 21.8%) | 35.7% (33.9% to 37.2%) |
| GBM, tables only | 9.0% (8.0% to 10.2%) | 17.3% (15.7% to 18.7%) | 30.5% (28.8% to 32.6%) |
| GBM told the facts by hand | 11.5% (10.7% to 12.5%) | 22.7% (21.5% to 23.8%) | 39.5% (38.0% to 41.0%) |
| Google, tables only | 8.1% (7.0% to 9.3%) | 17.2% (15.8% to 18.7%) | 31.8% (30.1% to 33.6%) |
| Average of GBM and Google | 11.5% (10.4% to 12.3%) | 19.7% (18.3% to 20.9%) | 34.2% (32.3% to 35.6%) |
| The product's past return rate | 8.7% (8.2% to 9.5%) | 16.4% (15.5% to 17.4%) | 29.9% (28.5% to 31.4%) |
| True odds (the ceiling) | 14.4% (13.9% to 15.0%) | 26.4% (25.5% to 27.3%) | 45.9% (44.7% to 47.1%) |

## Twins: 563 pairs, 445 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 445 | All pairs, 563 | The other customer told something that is no problem with this product, 291 | The other customer told only of something that is over, and said so, 77 | The other customer told only of somebody else's problem, 77 | The other customer told nothing on the subject, 118 |
|---|---|---|---|---|---|---|
| Regression | 53.9% (49.2% to 58.9%) | 50.3% (46.2% to 54.5%) | 53.9% (48.2% to 59.8%) | 53.2% (42.2% to 64.9%) | 54.5% (42.9% to 66.2%) | 36.4% (28.0% to 45.4%) |
| GBM | 78.2% (74.1% to 82.0%) | 73.2% (69.4% to 76.7%) | 77.0% (71.8% to 81.8%) | 79.2% (68.9% to 88.3%) | 81.8% (71.8% to 89.6%) | 54.2% (44.9% to 63.6%) |
| Google | 86.5% (83.0% to 89.7%) | 85.4% (82.3% to 88.3%) | 84.9% (80.3% to 88.7%) | 90.9% (82.4% to 96.1%) | 88.3% (79.2% to 94.8%) | 81.4% (73.4% to 88.1%) |
| GBM + Google | 88.1% (84.8% to 91.0%) | 85.3% (82.1% to 88.1%) | 86.6% (82.2% to 90.4%) | 89.6% (80.8% to 96.1%) | 92.2% (84.0% to 97.4%) | 74.6% (66.0% to 81.6%) |
| GBM, same formula without Google | 78.2% (74.1% to 82.0%) | 73.2% (69.4% to 76.7%) | 77.0% (71.8% to 81.8%) | 79.2% (68.9% to 88.3%) | 81.8% (71.8% to 89.6%) | 54.2% (44.9% to 63.6%) |
| GBM, tables only | 54.4% (49.7% to 59.1%) | 50.3% (46.2% to 54.4%) | 52.2% (46.4% to 57.9%) | 58.4% (46.8% to 68.9%) | 58.4% (46.8% to 68.8%) | 34.8% (26.3% to 43.7%) |
| GBM told the facts by hand | 93.7% (91.1% to 95.7%) | 92.9% (90.5% to 94.8%) | 97.2% (94.7% to 99.0%) | 75.3% (64.6% to 85.7%) | 98.7% (93.0% to 100.0%) | 89.8% (83.1% to 94.9%) |
| Google, tables only | 56.4% (51.7% to 60.9%) | 52.4% (48.1% to 56.5%) | 52.6% (46.8% to 58.4%) | 63.6% (52.5% to 74.0%) | 63.6% (52.5% to 74.0%) | 37.3% (28.8% to 46.3%) |
| Average of GBM and Google | 88.3% (85.0% to 91.2%) | 86.3% (83.2% to 89.0%) | 86.6% (82.2% to 90.0%) | 92.2% (84.0% to 97.4%) | 90.9% (82.4% to 96.1%) | 78.8% (70.6% to 85.6%) |
| The product's past return rate | 50.0% (45.4% to 54.6%) | 50.0% (45.9% to 54.1%) | 50.0% (44.3% to 55.7%) | 50.0% (39.1% to 60.9%) | 50.0% (39.1% to 60.9%) | 50.0% (41.1% to 58.9%) |
| True odds (the ceiling) | 97.8% (95.9% to 98.9%) | 97.7% (96.1% to 98.8%) | 98.3% (96.0% to 99.7%) | 98.7% (93.0% to 100.0%) | 94.8% (87.4% to 98.7%) | 97.5% (92.8% to 100.0%) |
| Google, no photos | 84.3% (80.6% to 87.6%) | 81.7% (78.3% to 84.7%) | 81.8% (77.0% to 85.9%) | 89.6% (80.8% to 96.1%) | 88.3% (79.2% to 94.8%) | 72.0% (63.3% to 79.7%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (45.6% to 54.9%) | 50.3% (46.2% to 54.4%) |
| More returns refused | 49.9% (45.3% to 54.5%) | 50.0% (45.9% to 54.1%) |
| More text by the customer | 51.8% (47.2% to 56.7%) | 51.1% (46.8% to 55.2%) |
| More conversations | 50.0% (45.4% to 54.6%) | 49.1% (45.0% to 53.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 122 | 0.71 (0.57 to 0.81) | 0.73 (0.61 to 0.83) | 0.41 (0.22 to 0.57) | 0.75 (0.62 to 0.84) |
| Runs into something told in words only | 101 | 0.70 (0.54 to 0.81) | 0.72 (0.56 to 0.82) | 0.36 (0.14 to 0.55) | 0.72 (0.56 to 0.83) |
| Runs into something told by photo only (few) | 3 | -1.00 | -1.00 | -1.00 | -1.00 |
| Runs into something told in words and by photo (few) | 18 | 0.63 (0.18 to 0.88) | 0.70 (0.32 to 0.92) | 0.65 (0.21 to 0.87) | 0.81 (0.46 to 0.98) |
| Runs into something never told | 166 | 0.73 (0.63 to 0.80) | 0.74 (0.64 to 0.81) | 0.69 (0.59 to 0.76) | 0.74 (0.65 to 0.81) |
| Runs into nothing | 6,158 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 540 | 0.83 (0.79 to 0.86) | 0.84 (0.80 to 0.87) | 0.72 (0.67 to 0.77) | 0.83 (0.80 to 0.86) |
| Last contact by email | 2,302 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 1,591 | 0.81 (0.79 to 0.83) | 0.83 (0.80 to 0.85) | 0.74 (0.71 to 0.77) | 0.82 (0.80 to 0.84) |
| Last contact by phone | 2,553 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,102 | 0.78 (0.76 to 0.81) | 0.80 (0.77 to 0.82) | 0.75 (0.71 to 0.78) | 0.80 (0.77 to 0.82) |
| 2 or 3 conversations | 1,759 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.73 to 0.78) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 1,828 | 0.82 (0.80 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.82 to 0.85) |
| 8 or more conversations | 1,757 | 0.87 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.78 (0.75 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,274 | 0.84 (0.82 to 0.86) | 0.85 (0.82 to 0.86) | 0.75 (0.72 to 0.78) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return (few) | 31 | 0.66 (0.33 to 0.84) | 0.72 (0.41 to 0.89) | 0.55 (0.18 to 0.76) | 0.72 (0.42 to 0.87) |
| Never denied a return | 5,172 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.75 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,340 | 0.83 (0.81 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.80) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 9 | 0.62 | 0.63 | 0.85 | 0.67 |
| No approved return left unsent | 5,106 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 816 | 0.76 (0.72 to 0.79) | 0.76 (0.73 to 0.80) | 0.70 (0.65 to 0.74) | 0.76 (0.72 to 0.79) |
| Customer for a year or more | 5,630 | 0.83 (0.82 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 380 | 0.70 (0.63 to 0.76) | 0.74 (0.68 to 0.79) | 0.62 (0.56 to 0.68) | 0.74 (0.68 to 0.79) |
| On sale for 3 months or more | 6,066 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 3,968 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 2,478 | 0.85 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 511 | 76.9% (73.0% to 80.5%) | 420 | 87.4% (83.9% to 90.5%) | 80.7% (76.7% to 84.3%) |
| told by photo only | 122 | 40.2% (31.9% to 49.0%) | 119 | 77.3% (69.0% to 84.9%) | 45.4% (36.7% to 54.3%) |
| told in words and by photo | 41 | 80.5% (65.8% to 92.5%) | 24 | 91.7% (74.2% to 100.0%) | 79.2% (59.5% to 95.8%) |
| never told | 161 | 3.1% (0.6% to 7.1%) | 0 | - | - |
| told less than 3 months ago | 51 | 68.6% (54.7% to 80.8%) | 26 | 96.2% (81.1% to 100.0%) | 84.6% (66.5% to 96.2%) |
| told 3 to 12 months ago | 153 | 74.5% (66.8% to 81.5%) | 127 | 88.2% (81.4% to 93.7%) | 70.9% (62.4% to 78.7%) |
| told 1 to 2 years ago | 150 | 69.3% (61.6% to 76.1%) | 130 | 84.6% (77.4% to 90.8%) | 77.7% (69.8% to 84.6%) |
| told more than 2 years ago | 320 | 69.4% (64.1% to 74.2%) | 280 | 83.6% (78.8% to 87.5%) | 71.1% (65.5% to 76.4%) |
| told by email | 271 | 67.9% (62.1% to 73.6%) | 236 | 84.3% (79.1% to 89.0%) | 69.1% (62.9% to 75.0%) |
| told by chat | 184 | 65.8% (58.6% to 72.8%) | 145 | 84.1% (77.3% to 89.2%) | 69.0% (61.0% to 75.9%) |
| told by phone | 219 | 77.6% (71.7% to 83.0%) | 182 | 87.9% (82.4% to 92.3%) | 81.9% (75.6% to 87.4%) |
| told no fact while being denied a return | 644 | 70.2% (66.5% to 73.8%) | 536 | 86.0% (82.8% to 88.8%) | 73.0% (69.0% to 76.5%) |
| told a fact while being denied a return | 30 | 76.7% (59.1% to 90.0%) | 27 | 74.1% (55.3% to 92.6%) | 77.8% (59.2% to 92.6%) |
| told no fact about a return approved but never sent | 665 | 70.5% (66.9% to 74.0%) | 558 | 85.7% (82.5% to 88.4%) | 73.1% (69.3% to 77.1%) |
| told a fact about a return approved but never sent (few) | 9 | 66.7% | 5 | 60.0% | 80.0% |
| 1 conversation | 111 | 73.0% (64.0% to 81.1%) | 99 | 87.9% (80.0% to 93.9%) | 77.8% (68.6% to 84.9%) |
| 2 or 3 conversations | 219 | 75.3% (69.2% to 80.8%) | 201 | 84.1% (78.4% to 89.0%) | 71.1% (64.5% to 77.1%) |
| 4 to 7 conversations | 207 | 68.1% (61.4% to 74.5%) | 169 | 87.0% (81.1% to 91.7%) | 79.3% (72.6% to 85.8%) |
| 8 or more conversations | 137 | 64.2% (55.7% to 72.9%) | 94 | 83.0% (74.1% to 90.4%) | 61.7% (51.6% to 72.3%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 53 | 9.4% (1.9% to 20.2%) | 32 | 65.6% (46.9% to 81.2%) | 84.4% (68.2% to 96.9%) | 109 | 1.8% (0.0% to 9.7%) |
| petite | 50 | 60.0% (46.0% to 74.0%) | 38 | 84.2% (69.6% to 94.7%) | 65.8% (49.9% to 81.6%) | 60 | 11.7% (4.9% to 22.3%) |
| tall | 50 | 62.0% (47.8% to 76.5%) | 34 | 82.3% (66.5% to 94.1%) | 70.6% (53.8% to 85.3%) | 38 | 0.0% (0.0% to 9.6%) |
| iphone_home | 38 | 73.7% (58.0% to 86.8%) | 35 | 88.6% (74.1% to 97.1%) | 94.3% (81.4% to 100.0%) | 51 | 0.0% (0.0% to 7.0%) |
| hates_assembly | 32 | 50.0% (33.6% to 68.8%) | 31 | 71.0% (53.4% to 87.1%) | 61.3% (43.8% to 77.4%) | 10 | 0.0% (0.0% to 27.8%) |
| hates_synthetics (few) | 29 | 75.9% (57.7% to 90.0%) | 23 | 95.7% (79.0% to 100.0%) | 87.0% (67.9% to 100.0%) | 76 | 4.0% (0.0% to 11.1%) |
| android_home (few) | 27 | 92.6% (76.6% to 100.0%) | 25 | 96.0% (80.5% to 100.0%) | 100.0% (86.7% to 100.0%) | 40 | 0.0% (0.0% to 8.8%) |
| no_apps (few) | 27 | 92.6% (76.6% to 100.0%) | 27 | 100.0% (87.5% to 100.0%) | 96.3% (81.7% to 100.0%) | 15 | 6.7% (0.0% to 29.8%) |
| wide_feet (few) | 27 | 100.0% (87.5% to 100.0%) | 22 | 90.9% (72.2% to 100.0%) | 63.6% (40.9% to 81.8%) | 34 | 5.9% (0.0% to 19.2%) |
| wool_itch (few) | 23 | 95.7% (79.0% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 64.7% (41.2% to 88.2%) | 58 | 0.0% (0.0% to 6.5%) |
| tiny_counter (few) | 21 | 71.4% (50.0% to 90.5%) | 21 | 71.4% (50.0% to 90.5%) | 66.7% (45.4% to 85.7%) | 25 | 0.0% (0.0% to 13.3%) |
| low_sugar (few) | 20 | 85.0% (64.0% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 60.0% (33.3% to 86.7%) | 14 | 0.0% (0.0% to 22.8%) |
| sleeps_hot (few) | 20 | 95.0% (76.4% to 100.0%) | 19 | 94.7% (75.4% to 100.0%) | 73.7% (51.2% to 89.5%) | 12 | 8.3% (0.0% to 35.4%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 20 | 0.0% (0.0% to 16.1%) |
| helps_parent (few) | 17 | 11.8% (0.0% to 34.3%) | 15 | 60.0% (33.3% to 80.2%) | 46.7% (20.0% to 73.3%) | 33 | 0.0% (0.0% to 11.3%) |
| vegan (few) | 17 | 100.0% (81.6% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 100.0% (75.8% to 100.0%) | 30 | 10.0% (0.0% to 25.6%) |
| between_sizes (few) | 16 | 68.8% (43.8% to 87.5%) | 14 | 78.6% (52.4% to 100.0%) | 64.3% (35.7% to 85.7%) | 56 | 16.1% (6.8% to 28.8%) |
| partner_vetoes (few) | 15 | 46.7% (20.0% to 78.6%) | 8 | 87.5% | 62.5% | 44 | 0.0% (0.0% to 9.0%) |
| small_hands (few) | 14 | 78.6% (52.4% to 100.0%) | 14 | 85.7% (60.1% to 100.0%) | 57.1% (28.6% to 85.7%) | 9 | 0.0% |
| nickel_allergy (few) | 13 | 92.3% (66.7% to 100.0%) | 11 | 90.9% (62.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 10 | 0.0% (0.0% to 27.8%) |
| no_outdoor_space (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 88.9% | 77.8% | 12 | 0.0% (0.0% to 24.2%) |
| fragrance_sensitive (few) | 12 | 100.0% (75.8% to 100.0%) | 9 | 100.0% | 66.7% | 16 | 0.0% (0.0% to 20.4%) |
| induction_hob (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 63.6% (35.4% to 90.9%) | 18 | 0.0% (0.0% to 18.4%) |
| back_injury (few) | 10 | 90.0% (59.6% to 100.0%) | 9 | 77.8% | 66.7% | 14 | 14.3% (0.0% to 39.9%) |
| gluten_free (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 88.9% | 10 | 0.0% (0.0% to 27.8%) |
| no_plastic_food (few) | 10 | 100.0% (72.2% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 8 | 0.0% |
| one_event (few) | 10 | 20.0% (0.0% to 51.0%) | 10 | 90.0% (59.6% to 100.0%) | 50.0% (20.0% to 80.0%) | 21 | 0.0% (0.0% to 17.6%) |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 11 | 0.0% (0.0% to 27.8%) |
| old_wiring (few) | 9 | 44.4% | 9 | 77.8% | 66.7% | 9 | 0.0% |
| picky_cat (few) | 9 | 55.6% | 8 | 75.0% | 75.0% | 12 | 16.7% (0.0% to 46.2%) |
| heavy_chewer (few) | 8 | 75.0% | 8 | 100.0% | 62.5% | 12 | 8.3% (0.0% to 35.4%) |
| weak_wifi (few) | 8 | 87.5% | 8 | 75.0% | 75.0% | 4 | 0.0% |
| low_vision (few) | 6 | 66.7% | 5 | 60.0% | 60.0% | 13 | 0.0% (0.0% to 24.2%) |
| mouthing_toddler (few) | 6 | 33.3% | 6 | 66.7% | 83.3% | 13 | 0.0% (0.0% to 24.2%) |
| narrow_feet (few) | 6 | 83.3% | 6 | 83.3% | 33.3% | 18 | 0.0% (0.0% to 18.4%) |
| small_apartment (few) | 5 | 80.0% | 4 | 100.0% | 100.0% | 14 | 7.1% (0.0% to 31.5%) |
| noise_sensitive (few) | 4 | 50.0% | 4 | 75.0% | 50.0% | 13 | 0.0% (0.0% to 22.8%) |
| narrow_stairs (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 6 | 33.3% |
| big_head (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| old_tv (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 7 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 7 | 14.3% |
| wrist_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 6,118 | 111 | 0.950 (0.931 to 0.967) | 59.5% (49.6% to 69.4%) | 1.1% (0.8% to 1.4%) |
| twins | 1,126 | 563 | 0.927 (0.911 to 0.941) | 72.7% (68.7% to 76.2%) | 3.0% (1.8% to 4.8%) |

### What the photos add

Everyday orders with a photo in view, 2,478: ranking score 0.770 (0.749 to 0.788) with photos, 0.779 (0.760 to 0.796) without, difference -0.009 (-0.015 to -0.003).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 420 | 87.4% (83.9% to 90.2%) | 87.4% (83.9% to 90.5%) | +0.0 (-1.1 to +1.1) |
| told by photo only | 119 | 77.3% (69.0% to 84.0%) | 59.7% (50.7% to 68.9%) | +17.6 (+10.0 to +25.2) |
| told in words and by photo (few) | 24 | 91.7% (74.2% to 100.0%) | 91.7% (74.2% to 100.0%) | +0.0 (-15.7 to +15.7) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 154 | 118 | -0.03 (-0.15 to +0.09) | +0.01 (-0.09 to +0.12) | -0.03 (-0.14 to +0.07) |
| twins, over or somebody else's, against all others | 154 | 409 | -0.12 (-0.23 to -0.01) | -0.04 (-0.12 to +0.05) | -0.08 (-0.16 to +0.01) |
| twins, over | 77 | 118 | -0.10 (-0.25 to +0.05) | +0.04 (-0.08 to +0.15) | -0.03 (-0.16 to +0.07) |
| twins, somebody else's | 77 | 118 | +0.04 (-0.11 to +0.19) | -0.01 (-0.15 to +0.13) | -0.02 (-0.16 to +0.12) |
| twins, no problem with this product | 291 | 118 | +0.13 (+0.01 to +0.24) | +0.08 (-0.02 to +0.18) | +0.07 (-0.03 to +0.17) |
| everyday, any | 503 | 5343 | +0.09 (+0.02 to +0.15) | +0.04 (-0.02 to +0.09) | +0.04 (-0.01 to +0.10) |
| everyday, over | 16 | 5343 | +0.05 (-0.30 to +0.38) | +0.24 (-0.06 to +0.51) | +0.16 (-0.09 to +0.38) |
| everyday, no problem with this product | 490 | 5343 | +0.09 (+0.02 to +0.16) | +0.04 (-0.02 to +0.09) | +0.04 (-0.02 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 7,572 | 0 | 0 | 52,721,799 | 5,252 | 41,510 | 0.63 |
| test | tables | 7,574 | 0 | 0 | 31,601,094 | 3,282 | 24,889 | 0.48 |
| test | no_photos | 2,923 | 0 | 0 | 26,732,247 | 7,756 | 39,870 | 0.58 |
| past | messy | 3,885 | 0 | 0 | 16,398,253 | 3,162 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K85TYEAJZDR | Laundry Detergent Pods, 112 Count | 3% | 4% | 47% | 7% | 34% | yes |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 23% | 26% | no |
| Twins: told something that is no problem with this product | KSDCQEAZC5V | 14K Gold Pendant Necklace, 18 in Chain | 10% | 9% | 21% | 10% | 12% | no |
| Twins: told only old news or somebody else's problem | KMJH5W4GEE7 | Aluminum Moka Pot, 6 Cup | 10% | 11% | 15% | 11% | 12% | no |
| Twins: told nothing on the subject | KAMDVJS62EF | Bluetooth Item Trackers for Android, 4-Pack | 13% | 14% | 17% | 13% | 10% | no |
| Everyday: runs into something told in words | K8REJF5ZQ5Y | Men's Slim Fit Oxford Shirt, Button-Down Collar | 22% | 28% | 39% | 30% | 34% | no |
| Everyday: runs into something a photo showed | KBMQFGM5AJE | Gold-Tone Hoop Earrings, 3 Pairs | 6% | 6% | 37% | 9% | 16% | no |
| Everyday: runs into something never told | KN87K78Z99M | Memory Foam House Slippers | 25% | 22% | 28% | 22% | 44% | yes |
| Everyday: a false lead | KZBFW5BMCNB | USB-C and Lightning Wall Charger, 30 W | 15% | 12% | 14% | 12% | 7% | yes |
| Everyday: runs into nothing and came back | KKWHFZ7CEYA | Kids' Slip-On Play Shoes | 21% | 19% | 20% | 19% | 38% | yes |
| Everyday: runs into nothing and was kept | KNMVABJN2CY | Wired Keyboard and Mouse Combo | 15% | 15% | 11% | 14% | 9% | no |
| All test orders: the customer told a fact while being denied a return | KX5J33KAMMF | Men's Tall Oxford Shirt | 27% | 33% | 23% | 30% | 79% | yes |
