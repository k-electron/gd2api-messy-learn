# Report: live-test

> **PROVISIONAL: 6,143 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 3,126 of 9,410 past orders.**

Made 2026-12-30 11:28 UTC from 6,143 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.091 to -0.072), n = 5,231 of 2,763 customers<br>What M1 can show is limited: 99 of these orders (1.9% (1.5% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.018) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.080 (-0.090 to -0.070), n = 5,231 of 2,763 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.003 (-0.004 to -0.001), n = 5,231 of 2,763 customers<br>With doubt about the formula's weights: -0.003 (-0.015 to +0.009). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.031 to -0.018), n = 5,231 of 2,763 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.8% (83.0% to 90.3%), n = 371<br>Google minus GBM, hard twins: right twins +8.9 (+4.0 to +13.8) points, n = 371<br>Hard pairs whose other customer told of something harmless here, 240: Google 83.8% (78.6% to 88.3%), GBM 76.2% (70.5% to 81.7%).<br>Hard pairs whose other customer told of something over, and said so, 68: Google 97.1% (89.9% to 100.0%), GBM 80.9% (70.0% to 89.7%).<br>Of these, an agent answered that it does not stand in the way, 39: Google 94.9% (83.1% to 100.0%), GBM 74.4% (58.9% to 87.2%).<br>Of these, an agent did not answer that it does not stand in the way (few), 29: Google 100.0% (88.3% to 100.0%), GBM 89.7% (73.6% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 63: Google 87.3% (76.9% to 95.2%), GBM 81.0% (69.6% to 90.5%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (2.9 to 3.7) points, n = 5,231 of 2,763 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+2.9 to +3.7) points, n = 5,231 of 2,763 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 76.8% (64.2% to 87.5%), n = 56<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 66.1% (53.0% to 78.6%), n = 56<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +10.7 (+1.1 to +20.3) points, n = 56<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 56 pairs: 76.8% (64.2% to 87.5%) with photos, 66.1% (53.0% to 78.6%) without. The photos move Google from the wrong customer to the right one in 7 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 34 pairs remain without the 22 in which a customer's words describe another view than the picture: 73.5% (56.9% to 88.2%) with photos, 61.8% (44.1% to 79.4%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>All 65 hard pairs told by photo only: 80.0% (68.7% to 89.2%) with photos, 69.2% (57.2% to 80.0%) without. The photos move Google from the wrong customer to the right one in 8 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 56.9% (44.8% to 68.2%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.039 (-0.179 to 0.098), n = 85 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.001 to +0.004), n = 5,231 of 2,763 customers<br>The gain is too small to matter. |

## Everyday orders: 5,231, of 2,763 customers

Orders of one customer are alike, so they tell as much as 3,895 independent orders would about the true odds, and as 4,991 about what came back.

14.0% (13.0% to 14.9%) came back. Saying that of every order would give a log loss of 0.404 (0.386 to 0.422).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.824 (0.812 to 0.835) | 0.744 (0.725 to 0.763) | 0.356 (0.340 to 0.373) | 0.3 (0.2 to 0.7) | +0.3 (-0.1 to +0.6) |
| GBM | 0.834 (0.823 to 0.845) | 0.748 (0.729 to 0.766) | 0.355 (0.338 to 0.371) | 0.4 (0.2 to 0.7) | +0.1 (-0.2 to +0.5) |
| Google | 0.753 (0.739 to 0.767) | 0.721 (0.700 to 0.740) | 0.375 (0.359 to 0.391) | 3.3 (2.9 to 3.7) | +3.3 (+2.9 to +3.7) |
| GBM + Google | 0.832 (0.820 to 0.842) | 0.748 (0.729 to 0.766) | 0.355 (0.338 to 0.372) | 0.8 (0.6 to 1.2) | -0.5 (-0.9 to -0.2) |
| GBM, same formula without Google | 0.834 (0.823 to 0.845) | 0.748 (0.729 to 0.766) | 0.356 (0.338 to 0.372) | 1.0 (0.7 to 1.4) | -0.7 (-1.1 to -0.4) |
| GBM, tables only | 0.833 (0.822 to 0.844) | 0.744 (0.726 to 0.763) | 0.356 (0.340 to 0.373) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.6) |
| GBM told the facts by hand | 0.836 (0.825 to 0.847) | 0.752 (0.733 to 0.771) | 0.352 (0.335 to 0.369) | 0.4 (0.3 to 0.7) | +0.1 (-0.2 to +0.5) |
| Google, tables only | 0.777 (0.764 to 0.789) | 0.724 (0.704 to 0.744) | 0.366 (0.349 to 0.383) | 1.2 (0.9 to 1.6) | +1.0 (+0.6 to +1.4) |
| Average of GBM and Google | 0.810 (0.797 to 0.821) | 0.739 (0.719 to 0.758) | 0.360 (0.344 to 0.375) | 1.7 (1.4 to 2.1) | +1.7 (+1.4 to +2.1) |
| The product's past return rate | 0.762 (0.748 to 0.776) | 0.721 (0.701 to 0.740) | 0.366 (0.349 to 0.383) | 0.3 (0.2 to 0.7) | +0.1 (-0.4 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.808 (0.792 to 0.825) | 0.317 (0.299 to 0.333) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.013 to -0.006) | -0.004 (-0.008 to -0.000) | +0.002 (-0.000 to +0.003) |
| Regression minus Google | +0.071 (+0.061 to +0.081) | +0.023 (+0.013 to +0.033) | -0.019 (-0.025 to -0.013) |
| Regression minus GBM + Google | -0.007 (-0.011 to -0.004) | -0.004 (-0.009 to +0.001) | +0.001 (-0.001 to +0.003) |
| GBM minus Google | +0.081 (+0.072 to +0.091) | +0.027 (+0.017 to +0.036) | -0.020 (-0.026 to -0.015) |
| GBM minus GBM + Google | +0.003 (+0.001 to +0.004) | -0.000 (-0.002 to +0.002) | -0.001 (-0.002 to +0.001) |
| Google minus GBM + Google | -0.079 (-0.089 to -0.069) | -0.027 (-0.037 to -0.017) | +0.020 (+0.014 to +0.026) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.6% (14.6% to 16.5%) | 27.9% (26.8% to 29.1%) | 46.2% (44.9% to 47.5%) |
| GBM | 16.1% (15.2% to 17.2%) | 28.6% (27.4% to 29.7%) | 47.0% (45.8% to 48.4%) |
| Google | 14.2% (13.2% to 15.2%) | 26.1% (24.9% to 27.3%) | 43.5% (42.0% to 44.9%) |
| GBM + Google | 15.6% (14.8% to 16.8%) | 28.4% (27.3% to 29.6%) | 47.4% (46.0% to 48.6%) |
| GBM, same formula without Google | 16.1% (15.2% to 17.2%) | 28.6% (27.4% to 29.7%) | 47.0% (45.8% to 48.4%) |
| GBM, tables only | 16.0% (15.0% to 16.9%) | 28.1% (26.9% to 29.3%) | 46.8% (45.4% to 48.0%) |
| GBM told the facts by hand | 16.7% (15.8% to 17.7%) | 28.9% (27.7% to 30.0%) | 47.4% (46.1% to 48.7%) |
| Google, tables only | 15.2% (14.2% to 16.0%) | 26.4% (25.2% to 27.6%) | 44.3% (43.0% to 45.7%) |
| Average of GBM and Google | 16.0% (14.9% to 16.9%) | 27.3% (26.1% to 28.6%) | 46.0% (44.7% to 47.4%) |
| The product's past return rate | 13.2% (12.2% to 14.3%) | 23.8% (22.6% to 25.0%) | 42.6% (41.2% to 44.1%) |
| True odds (the ceiling) | 25.1% (24.5% to 25.8%) | 39.3% (38.3% to 40.2%) | 56.6% (55.7% to 57.6%) |

## Twin orders: 912, of 912 customers

26.6% (24.0% to 29.4%) came back. Saying that of every order would give a log loss of 0.580 (0.553 to 0.608).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.514 (0.472 to 0.555) | 0.624 (0.587 to 0.661) | 0.599 (0.552 to 0.648) | 8.6 (7.9 to 9.3) | -8.6 (-9.3 to -7.9) |
| GBM | 0.653 (0.618 to 0.687) | 0.665 (0.628 to 0.704) | 0.567 (0.525 to 0.611) | 6.9 (6.3 to 7.6) | -6.9 (-7.6 to -6.3) |
| Google | 0.623 (0.589 to 0.658) | 0.667 (0.628 to 0.704) | 0.619 (0.584 to 0.658) | 9.7 (8.6 to 11.2) | +9.3 (+7.9 to +10.8) |
| GBM + Google | 0.703 (0.671 to 0.732) | 0.684 (0.645 to 0.722) | 0.556 (0.515 to 0.598) | 6.7 (6.0 to 7.4) | -6.7 (-7.4 to -6.0) |
| GBM, same formula without Google | 0.653 (0.618 to 0.687) | 0.665 (0.628 to 0.704) | 0.574 (0.529 to 0.619) | 8.3 (7.6 to 9.0) | -8.3 (-9.0 to -7.6) |
| GBM, tables only | 0.518 (0.474 to 0.559) | 0.619 (0.582 to 0.656) | 0.603 (0.555 to 0.652) | 9.0 (8.4 to 9.7) | -9.0 (-9.7 to -8.3) |
| GBM told the facts by hand | 0.785 (0.761 to 0.808) | 0.714 (0.675 to 0.751) | 0.525 (0.490 to 0.560) | 1.7 (1.1 to 2.5) | -1.6 (-2.3 to -0.9) |
| Google, tables only | 0.512 (0.465 to 0.555) | 0.623 (0.585 to 0.662) | 0.597 (0.551 to 0.644) | 7.2 (6.4 to 8.1) | -6.6 (-7.3 to -5.8) |
| Average of GBM and Google | 0.678 (0.646 to 0.709) | 0.683 (0.645 to 0.721) | 0.541 (0.509 to 0.574) | 3.1 (2.4 to 4.1) | +1.2 (+0.3 to +2.2) |
| The product's past return rate | 0.471 (0.427 to 0.513) | 0.602 (0.565 to 0.639) | 0.608 (0.560 to 0.655) | 8.9 (8.1 to 9.6) | -8.9 (-9.6 to -8.1) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.781 (0.746 to 0.812) | 0.478 (0.444 to 0.516) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.139 (-0.162 to -0.119) | -0.041 (-0.058 to -0.024) | +0.032 (+0.023 to +0.042) |
| Regression minus Google | -0.108 (-0.158 to -0.064) | -0.043 (-0.083 to -0.001) | -0.021 (-0.072 to +0.026) |
| Regression minus GBM + Google | -0.188 (-0.215 to -0.164) | -0.060 (-0.081 to -0.039) | +0.043 (+0.032 to +0.055) |
| GBM minus Google | +0.031 (-0.011 to +0.069) | -0.002 (-0.037 to +0.036) | -0.053 (-0.098 to -0.009) |
| GBM minus GBM + Google | -0.049 (-0.058 to -0.041) | -0.018 (-0.025 to -0.012) | +0.011 (+0.007 to +0.015) |
| Google minus GBM + Google | -0.080 (-0.117 to -0.041) | -0.017 (-0.053 to +0.019) | +0.064 (+0.021 to +0.108) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.0% (8.1% to 10.3%) | 17.5% (16.0% to 19.2%) | 30.0% (28.2% to 32.0%) |
| GBM | 10.1% (9.1% to 11.1%) | 20.2% (18.7% to 21.5%) | 34.7% (32.6% to 36.4%) |
| Google | 7.7% (6.6% to 8.6%) | 16.6% (15.1% to 18.0%) | 30.8% (28.8% to 32.7%) |
| GBM + Google | 11.1% (10.0% to 12.1%) | 20.3% (18.9% to 21.6%) | 36.0% (34.1% to 37.7%) |
| GBM, same formula without Google | 10.1% (9.1% to 11.1%) | 20.2% (18.7% to 21.5%) | 34.7% (32.6% to 36.4%) |
| GBM, tables only | 9.3% (8.2% to 10.4%) | 17.3% (15.5% to 18.9%) | 30.0% (28.1% to 32.1%) |
| GBM told the facts by hand | 11.4% (10.4% to 12.4%) | 22.2% (20.8% to 23.3%) | 38.9% (37.3% to 40.6%) |
| Google, tables only | 8.3% (7.0% to 9.7%) | 16.9% (15.3% to 18.6%) | 31.6% (29.5% to 33.5%) |
| Average of GBM and Google | 11.4% (10.2% to 12.3%) | 19.4% (17.9% to 20.8%) | 33.4% (31.5% to 35.2%) |
| The product's past return rate | 8.7% (8.0% to 9.5%) | 16.3% (15.1% to 17.3%) | 29.9% (28.2% to 31.3%) |
| True odds (the ceiling) | 14.4% (13.8% to 15.0%) | 26.1% (25.2% to 27.0%) | 45.4% (44.1% to 46.6%) |

## Twins: 456 pairs, 371 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 371 | All pairs, 456 | The other customer told something that is no problem with this product, 240 | The other customer told only of something that is over, and said so, 68 | The other customer told only of somebody else's problem, 63 | The other customer told nothing on the subject, 85 |
|---|---|---|---|---|---|---|
| Regression | 52.0% (46.9% to 57.1%) | 49.6% (45.0% to 54.1%) | 52.1% (45.8% to 58.3%) | 54.4% (42.6% to 66.2%) | 49.2% (36.5% to 61.9%) | 38.8% (28.2% to 49.5%) |
| GBM | 77.9% (73.4% to 81.8%) | 72.8% (68.5% to 76.8%) | 76.2% (70.4% to 82.1%) | 80.9% (70.0% to 89.7%) | 81.0% (69.6% to 90.5%) | 50.6% (40.0% to 61.2%) |
| Google | 86.8% (83.0% to 90.3%) | 85.5% (82.0% to 88.6%) | 83.8% (78.6% to 88.3%) | 97.1% (89.9% to 100.0%) | 87.3% (76.9% to 95.2%) | 80.0% (70.3% to 88.2%) |
| GBM + Google | 84.9% (80.9% to 88.4%) | 82.7% (78.9% to 86.2%) | 84.2% (79.0% to 89.2%) | 83.8% (73.3% to 92.7%) | 88.9% (78.8% to 95.2%) | 72.9% (62.4% to 81.2%) |
| GBM, same formula without Google | 77.9% (73.4% to 81.8%) | 72.8% (68.5% to 76.8%) | 76.2% (70.4% to 82.1%) | 80.9% (70.0% to 89.7%) | 81.0% (69.6% to 90.5%) | 50.6% (40.0% to 61.2%) |
| GBM, tables only | 54.2% (49.1% to 59.2%) | 50.7% (46.1% to 55.2%) | 51.7% (45.0% to 57.9%) | 58.8% (45.6% to 70.6%) | 58.7% (46.4% to 71.4%) | 35.3% (24.7% to 45.9%) |
| GBM told the facts by hand | 94.3% (91.5% to 96.5%) | 93.6% (91.0% to 95.8%) | 98.3% (95.8% to 99.6%) | 76.5% (64.7% to 86.8%) | 98.4% (91.5% to 100.0%) | 90.6% (82.5% to 96.5%) |
| Google, tables only | 56.6% (51.5% to 61.7%) | 53.1% (48.5% to 57.7%) | 51.2% (44.6% to 57.5%) | 69.1% (57.4% to 79.4%) | 63.5% (50.8% to 74.6%) | 37.6% (27.1% to 48.3%) |
| Average of GBM and Google | 88.7% (85.0% to 91.6%) | 86.6% (83.2% to 89.5%) | 86.2% (81.3% to 90.4%) | 95.6% (87.8% to 100.0%) | 90.5% (80.7% to 96.8%) | 77.6% (67.7% to 85.9%) |
| The product's past return rate | 50.0% (44.9% to 55.1%) | 50.0% (45.4% to 54.6%) | 50.0% (43.7% to 56.3%) | 50.0% (38.4% to 61.6%) | 50.0% (38.0% to 62.0%) | 50.0% (39.6% to 60.4%) |
| True odds (the ceiling) | 97.6% (95.5% to 98.9%) | 97.8% (96.0% to 99.1%) | 98.3% (95.8% to 100.0%) | 98.5% (92.1% to 100.0%) | 93.7% (84.8% to 98.4%) | 98.8% (93.6% to 100.0%) |
| Google, no photos | 84.6% (80.6% to 88.4%) | 82.2% (78.5% to 85.5%) | 80.8% (75.4% to 85.8%) | 95.6% (87.8% to 100.0%) | 87.3% (76.9% to 95.2%) | 71.8% (61.2% to 81.2%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (45.1% to 55.2%) | 50.2% (45.6% to 54.8%) |
| More returns refused | 49.9% (44.8% to 54.9%) | 50.0% (45.4% to 54.6%) |
| More text by the customer | 51.9% (46.8% to 56.9%) | 51.4% (46.8% to 56.0%) |
| More conversations | 50.7% (45.6% to 55.7%) | 49.1% (44.6% to 53.7%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 99 | 0.73 (0.59 to 0.83) | 0.75 (0.63 to 0.84) | 0.44 (0.24 to 0.61) | 0.74 (0.60 to 0.83) |
| Runs into something told in words only | 85 | 0.74 (0.59 to 0.84) | 0.76 (0.62 to 0.86) | 0.38 (0.15 to 0.58) | 0.74 (0.57 to 0.84) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 13 | 0.58 (-0.02 to 0.93) | 0.64 (0.06 to 0.95) | 0.68 (0.08 to 0.95) | 0.70 (0.18 to 0.98) |
| Runs into something never told | 133 | 0.71 (0.60 to 0.80) | 0.72 (0.62 to 0.81) | 0.69 (0.58 to 0.77) | 0.72 (0.61 to 0.80) |
| Runs into nothing | 4,999 | 0.83 (0.82 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.73 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 430 | 0.85 (0.81 to 0.88) | 0.85 (0.81 to 0.88) | 0.73 (0.68 to 0.79) | 0.84 (0.80 to 0.88) |
| Last contact by email | 1,862 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.84) |
| Last contact by chat | 1,292 | 0.80 (0.78 to 0.83) | 0.82 (0.79 to 0.84) | 0.73 (0.70 to 0.76) | 0.81 (0.79 to 0.84) |
| Last contact by phone | 2,077 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 891 | 0.78 (0.75 to 0.81) | 0.79 (0.76 to 0.82) | 0.75 (0.71 to 0.78) | 0.79 (0.76 to 0.82) |
| 2 or 3 conversations | 1,427 | 0.82 (0.79 to 0.84) | 0.82 (0.80 to 0.84) | 0.75 (0.73 to 0.78) | 0.82 (0.79 to 0.84) |
| 4 to 7 conversations | 1,485 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| 8 or more conversations | 1,428 | 0.86 (0.85 to 0.88) | 0.87 (0.85 to 0.89) | 0.77 (0.74 to 0.80) | 0.87 (0.85 to 0.88) |
| Was denied a return before | 1,043 | 0.84 (0.82 to 0.86) | 0.85 (0.82 to 0.87) | 0.74 (0.71 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return (few) | 20 | 0.72 (0.34 to 0.90) | 0.76 (0.43 to 0.92) | 0.56 (0.08 to 0.85) | 0.78 (0.43 to 0.93) |
| Never denied a return | 4,188 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,093 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.87) | 0.77 (0.74 to 0.80) | 0.84 (0.82 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 8 | 0.62 | 0.64 | 0.83 | 0.62 |
| No approved return left unsent | 4,138 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 658 | 0.75 (0.71 to 0.79) | 0.76 (0.72 to 0.79) | 0.69 (0.64 to 0.74) | 0.75 (0.71 to 0.79) |
| Customer for a year or more | 4,573 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 314 | 0.73 (0.66 to 0.78) | 0.76 (0.69 to 0.81) | 0.61 (0.53 to 0.68) | 0.76 (0.69 to 0.81) |
| On sale for 3 months or more | 4,917 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 3,227 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.81 to 0.83) |
| At least one photo | 2,004 | 0.84 (0.83 to 0.86) | 0.85 (0.83 to 0.87) | 0.76 (0.74 to 0.78) | 0.85 (0.83 to 0.86) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 419 | 76.4% (72.0% to 80.2%) | 342 | 87.7% (83.8% to 90.9%) | 80.7% (76.0% to 84.8%) |
| told by photo only | 95 | 42.1% (32.6% to 52.1%) | 94 | 76.6% (67.0% to 85.1%) | 43.6% (34.0% to 54.3%) |
| told in words and by photo | 33 | 78.8% (62.1% to 90.9%) | 20 | 90.0% (69.9% to 100.0%) | 75.0% (53.1% to 90.0%) |
| never told | 128 | 3.1% (0.7% to 7.8%) | 0 | - | - |
| told less than 3 months ago | 45 | 66.7% (51.9% to 80.4%) | 22 | 100.0% (85.1% to 100.0%) | 81.8% (61.5% to 95.5%) |
| told 3 to 12 months ago | 121 | 75.2% (66.6% to 82.5%) | 102 | 88.2% (80.5% to 94.1%) | 70.6% (61.1% to 79.4%) |
| told 1 to 2 years ago | 127 | 70.1% (61.6% to 78.0%) | 109 | 84.4% (76.4% to 90.8%) | 79.8% (71.3% to 87.2%) |
| told more than 2 years ago | 254 | 69.3% (63.3% to 74.7%) | 223 | 83.4% (78.0% to 87.9%) | 69.5% (63.2% to 75.8%) |
| told by email | 218 | 67.9% (61.4% to 74.3%) | 192 | 83.3% (77.4% to 88.5%) | 68.8% (61.9% to 75.0%) |
| told by chat | 155 | 67.7% (59.9% to 75.3%) | 120 | 85.0% (77.5% to 90.8%) | 69.2% (60.4% to 77.5%) |
| told by phone | 174 | 76.4% (69.6% to 82.8%) | 144 | 88.9% (82.7% to 93.8%) | 81.2% (74.1% to 86.8%) |
| told no fact while being denied a return | 521 | 70.2% (66.2% to 74.2%) | 432 | 86.1% (82.5% to 89.6%) | 72.5% (68.1% to 76.4%) |
| told a fact while being denied a return (few) | 26 | 76.9% (58.0% to 92.3%) | 24 | 75.0% (54.2% to 91.7%) | 79.2% (59.5% to 91.7%) |
| told no fact about a return approved but never sent | 539 | 70.7% (66.7% to 74.5%) | 452 | 85.6% (82.1% to 88.7%) | 72.8% (68.5% to 76.7%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 87 | 71.3% (61.0% to 80.5%) | 77 | 87.0% (77.7% to 93.5%) | 75.3% (64.6% to 85.7%) |
| 2 or 3 conversations | 182 | 74.2% (67.4% to 80.8%) | 166 | 84.3% (78.0% to 89.8%) | 70.5% (63.1% to 77.7%) |
| 4 to 7 conversations | 169 | 70.4% (63.1% to 77.2%) | 139 | 86.3% (79.6% to 92.1%) | 80.6% (73.2% to 87.1%) |
| 8 or more conversations | 109 | 64.2% (54.6% to 73.0%) | 74 | 85.1% (75.3% to 93.2%) | 60.8% (48.6% to 71.6%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 44 | 6.8% (0.0% to 18.2%) | 29 | 62.1% (44.0% to 79.3%) | 82.8% (65.5% to 96.5%) | 82 | 1.2% (0.0% to 6.6%) |
| tall | 40 | 62.5% (46.2% to 79.5%) | 28 | 78.6% (60.5% to 92.9%) | 64.3% (45.8% to 82.1%) | 28 | 0.0% (0.0% to 12.9%) |
| petite | 39 | 61.5% (44.7% to 76.9%) | 29 | 86.2% (69.4% to 96.5%) | 65.5% (47.3% to 82.8%) | 48 | 8.3% (2.0% to 19.6%) |
| iphone_home | 31 | 74.2% (56.8% to 87.2%) | 29 | 93.1% (78.0% to 100.0%) | 96.5% (82.8% to 100.0%) | 46 | 0.0% (0.0% to 7.7%) |
| hates_synthetics (few) | 25 | 72.0% (52.1% to 88.0%) | 20 | 95.0% (76.4% to 100.0%) | 90.0% (69.9% to 100.0%) | 67 | 3.0% (0.0% to 10.3%) |
| hates_assembly (few) | 24 | 45.8% (25.0% to 66.7%) | 23 | 69.6% (49.1% to 87.0%) | 56.5% (34.8% to 78.3%) | 7 | 0.0% |
| no_apps (few) | 24 | 95.8% (79.8% to 100.0%) | 24 | 100.0% (86.2% to 100.0%) | 95.8% (79.8% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| android_home (few) | 23 | 91.3% (73.2% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 34 | 0.0% (0.0% to 10.2%) |
| wide_feet (few) | 23 | 100.0% (85.7% to 100.0%) | 19 | 89.5% (68.6% to 100.0%) | 73.7% (51.2% to 94.7%) | 23 | 8.7% (0.0% to 26.9%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 19 | 0.0% (0.0% to 16.8%) |
| wool_itch (few) | 19 | 100.0% (83.2% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 46 | 0.0% (0.0% to 7.9%) |
| low_sugar (few) | 16 | 87.5% (64.0% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 63.6% (35.4% to 90.9%) | 10 | 0.0% (0.0% to 27.8%) |
| tiny_counter (few) | 15 | 80.0% (54.8% to 100.0%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 19 | 0.0% (0.0% to 16.8%) |
| vegan (few) | 15 | 100.0% (79.6% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 100.0% (72.2% to 100.0%) | 25 | 12.0% (0.0% to 30.0%) |
| sleeps_hot (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 76.9% (49.7% to 100.0%) | 10 | 10.0% (0.0% to 40.4%) |
| between_sizes (few) | 13 | 61.5% (30.8% to 84.6%) | 11 | 81.8% (52.3% to 100.0%) | 63.6% (35.4% to 90.9%) | 47 | 12.8% (4.2% to 25.2%) |
| helps_parent (few) | 12 | 8.3% (0.0% to 35.4%) | 10 | 50.0% (20.0% to 80.0%) | 50.0% (20.0% to 80.0%) | 28 | 0.0% (0.0% to 13.3%) |
| nickel_allergy (few) | 12 | 91.7% (64.6% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 50.0% (20.0% to 80.0%) | 8 | 0.0% |
| induction_hob (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 60.0% (30.0% to 90.0%) | 14 | 0.0% (0.0% to 22.8%) |
| no_outdoor_space (few) | 11 | 100.0% (74.1% to 100.0%) | 8 | 87.5% | 75.0% | 11 | 0.0% (0.0% to 25.9%) |
| partner_vetoes (few) | 11 | 45.5% (18.2% to 72.7%) | 5 | 100.0% | 60.0% | 38 | 0.0% (0.0% to 10.2%) |
| small_hands (few) | 11 | 72.7% (43.4% to 100.0%) | 11 | 81.8% (52.3% to 100.0%) | 54.5% (27.3% to 81.8%) | 5 | 0.0% |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 9 | 0.0% |
| fragrance_sensitive (few) | 9 | 100.0% | 7 | 100.0% | 57.1% | 13 | 0.0% (0.0% to 24.2%) |
| no_plastic_food (few) | 9 | 100.0% | 9 | 88.9% | 77.8% | 8 | 0.0% |
| one_event (few) | 9 | 11.1% | 9 | 88.9% | 44.4% | 19 | 0.0% (0.0% to 19.4%) |
| back_injury (few) | 7 | 85.7% | 6 | 66.7% | 50.0% | 10 | 10.0% (0.0% to 40.4%) |
| heavy_chewer (few) | 7 | 71.4% | 7 | 100.0% | 57.1% | 10 | 10.0% (0.0% to 40.4%) |
| gluten_free (few) | 6 | 100.0% | 5 | 100.0% | 80.0% | 10 | 0.0% (0.0% to 27.8%) |
| old_wiring (few) | 6 | 33.3% | 6 | 66.7% | 66.7% | 6 | 0.0% |
| picky_cat (few) | 6 | 50.0% | 6 | 83.3% | 83.3% | 10 | 20.0% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 11 | 0.0% (0.0% to 25.9%) |
| mouthing_toddler (few) | 5 | 20.0% | 5 | 80.0% | 80.0% | 10 | 0.0% (0.0% to 27.8%) |
| narrow_feet (few) | 5 | 80.0% | 5 | 80.0% | 20.0% | 18 | 0.0% (0.0% to 18.4%) |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 12 | 8.3% (0.0% to 35.4%) |
| weak_wifi (few) | 4 | 100.0% | 4 | 75.0% | 100.0% | 4 | 0.0% |
| noise_sensitive (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 11 | 0.0% (0.0% to 25.9%) |
| big_head (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 5 | 20.0% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 5 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 5 | 20.0% |
| wrist_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 4,977 | 91 | 0.954 (0.932 to 0.972) | 61.5% (50.5% to 71.4%) | 1.1% (0.8% to 1.4%) |
| twins | 912 | 456 | 0.923 (0.904 to 0.940) | 72.4% (68.1% to 76.5%) | 2.9% (1.5% to 4.8%) |

### What the photos add

Everyday orders with a photo in view, 2,004: ranking score 0.764 (0.741 to 0.784) with photos, 0.770 (0.747 to 0.790) without, difference -0.006 (-0.013 to +0.001).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 342 | 87.7% (83.8% to 91.2%) | 87.7% (83.8% to 91.2%) | +0.0 (-1.4 to +1.4) |
| told by photo only | 94 | 76.6% (67.0% to 85.1%) | 60.6% (50.0% to 70.2%) | +16.0 (+7.4 to +24.5) |
| told in words and by photo (few) | 20 | 90.0% (69.9% to 100.0%) | 90.0% (69.9% to 100.0%) | +0.0 (-18.1 to +18.1) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 131 | 85 | -0.04 (-0.18 to +0.09) | +0.04 (-0.08 to +0.15) | -0.01 (-0.14 to +0.10) |
| twins, over or somebody else's, against all others | 131 | 325 | -0.16 (-0.28 to -0.05) | -0.04 (-0.14 to +0.05) | -0.08 (-0.18 to +0.01) |
| twins, over | 68 | 85 | -0.11 (-0.27 to +0.04) | +0.04 (-0.09 to +0.17) | -0.04 (-0.16 to +0.09) |
| twins, somebody else's | 63 | 85 | +0.05 (-0.12 to +0.22) | +0.04 (-0.12 to +0.18) | +0.02 (-0.13 to +0.18) |
| twins, no problem with this product | 240 | 85 | +0.16 (+0.03 to +0.31) | +0.11 (+0.00 to +0.23) | +0.10 (-0.01 to +0.21) |
| everyday, any | 400 | 4358 | +0.09 (+0.01 to +0.17) | +0.04 (-0.02 to +0.10) | +0.03 (-0.03 to +0.10) |
| everyday, over | 14 | 4358 | -0.08 (-0.38 to +0.26) | +0.11 (-0.12 to +0.36) | +0.03 (-0.18 to +0.26) |
| everyday, no problem with this product | 388 | 4358 | +0.10 (+0.02 to +0.18) | +0.04 (-0.02 to +0.10) | +0.04 (-0.03 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 6,144 | 0 | 0 | 42,551,586 | 5,248 | 41,484 | 0.63 |
| test | tables | 6,148 | 0 | 0 | 25,563,751 | 3,278 | 24,889 | 0.48 |
| test | no_photos | 2,364 | 0 | 0 | 21,403,327 | 7,755 | 39,844 | 0.58 |
| past | messy | 3,126 | 0 | 0 | 13,170,012 | 3,178 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K8Y2Z2NM58A | Streaming Stick 4K+, Voice Remote | 9% | 17% | 50% | 21% | 38% | no |
| Twins: told by photo only | KC6MJ8KWT9E | Balloon Garland Kit, 110 Pieces | 21% | 24% | 31% | 22% | 59% | no |
| Twins: told something that is no problem with this product | KBT6XSVGKGM | Indoor Herb Garden Kit with Grow Light | 27% | 25% | 22% | 23% | 23% | no |
| Twins: told only old news or somebody else's problem | KH44CZAYRKH | Wet Cat Food Variety Pack, 24 x 3 oz | 4% | 4% | 15% | 5% | 2% | no |
| Twins: told nothing on the subject | KAE85DXY9R6 | Learning Thermostat, Color Display | 17% | 17% | 16% | 17% | 10% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 13% | 53% | yes |
| Everyday: runs into something a photo showed | KBMQFGM5AJE | Gold-Tone Hoop Earrings, 3 Pairs | 6% | 6% | 37% | 7% | 16% | no |
| Everyday: runs into something never told | K6B87P5HHHX | Women's Pleated Midi Skirt, Elastic Waist | 23% | 25% | 26% | 23% | 61% | no |
| Everyday: a false lead | KEQK4SJ6XWY | 3-in-1 Magnetic Wireless Charging Stand | 14% | 12% | 13% | 12% | 8% | no |
| Everyday: runs into nothing and came back | K3YF4F74NBV | Women's Half-Zip Fleece Pullover | 36% | 34% | 20% | 33% | 22% | yes |
| Everyday: runs into nothing and was kept | KM7JMVDD6P2 | Men's Woven Boxers, 6-Pack | 11% | 9% | 11% | 9% | 12% | no |
| All test orders: the customer told a fact while being denied a return | KHEPFQW248M | Packable Rain Jacket, Taped Seams | 35% | 33% | 23% | 31% | 4% | no |
