# Report: live-test

> **PROVISIONAL: 8,718 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 4,493 of 9,410 past orders.**

Made 2026-12-31 04:15 UTC from 8,718 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.089 to -0.073), n = 7,418 of 3,344 customers<br>What M1 can show is limited: 141 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.010 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.089 to -0.072), n = 7,418 of 3,344 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.003 to +0.000), n = 7,418 of 3,344 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.007 to +0.004). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.030 to -0.019), n = 7,418 of 3,344 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.2% (84.0% to 89.9%), n = 514<br>Google minus GBM, hard twins: right twins +8.6 (+4.5 to +12.6) points, n = 514<br>Hard pairs whose other customer told of something harmless here, 337: Google 85.5% (81.3% to 89.0%), GBM 77.5% (72.7% to 81.6%).<br>Hard pairs whose other customer told of something over, and said so, 89: Google 91.0% (83.2% to 96.6%), GBM 79.8% (70.3% to 87.6%).<br>Of these, an agent answered that it does not stand in the way, 48: Google 89.6% (77.8% to 97.9%), GBM 72.9% (59.0% to 83.4%).<br>Of these, an agent did not answer that it does not stand in the way, 41: Google 92.7% (80.6% to 100.0%), GBM 87.8% (74.5% to 97.6%).<br>Hard pairs whose other customer told of somebody else's problem, 88: Google 89.8% (81.7% to 95.5%), GBM 81.8% (72.5% to 89.8%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.1 to 3.8) points, n = 7,418 of 3,344 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.1 to +3.8) points, n = 7,418 of 3,344 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 81.5% (72.4% to 89.1%), n = 92<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 66.3% (56.2% to 76.1%), n = 92<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +15.2 (+7.3 to +23.9) points, n = 92<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 92 pairs: 81.5% (72.4% to 89.1%) with photos, 66.3% (56.2% to 76.1%) without. The photos move Google from the wrong customer to the right one in 15 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 58 pairs remain without the 34 in which a customer's words describe another view than the picture: 79.3% (67.2% to 89.7%) with photos, 62.1% (49.2% to 74.1%) without. The photos move Google from the wrong customer to the right one in 11 pairs and from the right one to the wrong one in 1.<br>All 101 hard pairs told by photo only: 83.2% (74.7% to 90.1%) with photos, 68.3% (58.7% to 77.2%) without. The photos move Google from the wrong customer to the right one in 16 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.5% (44.8% to 63.8%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.017 (-0.134 to 0.110), n = 136 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.002), n = 7,418 of 3,344 customers<br>The gain is too small to matter. |

## Everyday orders: 7,418, of 3,344 customers

Orders of one customer are alike, so they tell as much as 5,035 independent orders would about the true odds, and as 6,846 about what came back.

14.1% (13.4% to 15.0%) came back. Saying that of every order would give a log loss of 0.408 (0.394 to 0.423).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.827 (0.818 to 0.836) | 0.745 (0.729 to 0.761) | 0.359 (0.346 to 0.373) | 0.4 (0.3 to 0.7) | +0.4 (+0.1 to +0.7) |
| GBM | 0.837 (0.828 to 0.846) | 0.749 (0.733 to 0.765) | 0.358 (0.344 to 0.372) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google | 0.756 (0.744 to 0.768) | 0.723 (0.706 to 0.739) | 0.378 (0.366 to 0.392) | 3.4 (3.1 to 3.8) | +3.4 (+3.1 to +3.8) |
| GBM + Google | 0.835 (0.826 to 0.844) | 0.749 (0.733 to 0.764) | 0.358 (0.345 to 0.372) | 0.6 (0.4 to 0.9) | +0.1 (-0.2 to +0.4) |
| GBM, same formula without Google | 0.837 (0.828 to 0.846) | 0.749 (0.733 to 0.765) | 0.358 (0.344 to 0.372) | 0.5 (0.4 to 0.8) | -0.0 (-0.3 to +0.3) |
| GBM, tables only | 0.837 (0.828 to 0.846) | 0.747 (0.731 to 0.762) | 0.359 (0.345 to 0.373) | 0.4 (0.3 to 0.7) | +0.4 (+0.1 to +0.7) |
| GBM told the facts by hand | 0.838 (0.829 to 0.847) | 0.752 (0.737 to 0.768) | 0.356 (0.343 to 0.370) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.5) |
| Google, tables only | 0.780 (0.769 to 0.791) | 0.726 (0.710 to 0.743) | 0.369 (0.355 to 0.383) | 1.3 (1.0 to 1.6) | +1.1 (+0.8 to +1.5) |
| Average of GBM and Google | 0.812 (0.802 to 0.822) | 0.740 (0.725 to 0.757) | 0.363 (0.350 to 0.376) | 1.8 (1.6 to 2.1) | +1.8 (+1.5 to +2.1) |
| The product's past return rate | 0.764 (0.752 to 0.776) | 0.720 (0.703 to 0.737) | 0.370 (0.356 to 0.385) | 0.3 (0.2 to 0.7) | +0.2 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.796 to 0.825) | 0.319 (0.304 to 0.332) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.013 to -0.007) | -0.004 (-0.007 to -0.001) | +0.002 (+0.000 to +0.003) |
| Regression minus Google | +0.071 (+0.063 to +0.080) | +0.022 (+0.015 to +0.030) | -0.019 (-0.024 to -0.014) |
| Regression minus GBM + Google | -0.009 (-0.012 to -0.005) | -0.004 (-0.007 to +0.000) | +0.002 (-0.000 to +0.003) |
| GBM minus Google | +0.081 (+0.073 to +0.089) | +0.026 (+0.019 to +0.034) | -0.021 (-0.025 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.003) | +0.000 (-0.001 to +0.002) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.079 (-0.087 to -0.072) | -0.026 (-0.033 to -0.019) | +0.020 (+0.016 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.5% (14.7% to 16.3%) | 27.9% (26.8% to 28.8%) | 46.1% (45.0% to 47.2%) |
| GBM | 16.2% (15.4% to 17.0%) | 28.4% (27.4% to 29.4%) | 47.1% (46.1% to 48.2%) |
| Google | 14.0% (13.2% to 14.8%) | 26.0% (24.8% to 27.0%) | 43.6% (42.4% to 44.8%) |
| GBM + Google | 16.1% (15.4% to 17.0%) | 28.5% (27.4% to 29.4%) | 47.1% (46.0% to 48.1%) |
| GBM, same formula without Google | 16.2% (15.4% to 17.0%) | 28.4% (27.4% to 29.4%) | 47.1% (46.1% to 48.2%) |
| GBM, tables only | 15.9% (15.1% to 16.7%) | 28.0% (27.0% to 29.0%) | 46.6% (45.5% to 47.7%) |
| GBM told the facts by hand | 16.7% (15.9% to 17.5%) | 28.6% (27.7% to 29.7%) | 47.3% (46.3% to 48.4%) |
| Google, tables only | 14.9% (14.1% to 15.6%) | 26.1% (25.1% to 27.2%) | 44.3% (43.2% to 45.5%) |
| Average of GBM and Google | 15.7% (14.8% to 16.4%) | 27.4% (26.4% to 28.4%) | 46.2% (45.0% to 47.2%) |
| The product's past return rate | 13.1% (12.2% to 14.0%) | 23.9% (22.8% to 24.9%) | 42.6% (41.4% to 43.9%) |
| True odds (the ceiling) | 24.9% (24.3% to 25.4%) | 39.0% (38.2% to 39.8%) | 56.5% (55.7% to 57.3%) |

## Twin orders: 1,300, of 1,300 customers

25.1% (23.0% to 27.4%) came back. Saying that of every order would give a log loss of 0.564 (0.540 to 0.588).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.532 (0.497 to 0.564) | 0.633 (0.600 to 0.664) | 0.573 (0.535 to 0.612) | 8.4 (7.9 to 9.2) | -8.4 (-9.0 to -7.8) |
| GBM | 0.667 (0.638 to 0.693) | 0.675 (0.644 to 0.708) | 0.541 (0.506 to 0.576) | 6.7 (6.1 to 7.3) | -6.7 (-7.3 to -6.1) |
| Google | 0.650 (0.620 to 0.677) | 0.670 (0.637 to 0.702) | 0.600 (0.569 to 0.631) | 8.9 (8.0 to 10.1) | +8.7 (+7.5 to +9.8) |
| GBM + Google | 0.731 (0.706 to 0.754) | 0.696 (0.665 to 0.728) | 0.524 (0.492 to 0.556) | 5.0 (4.5 to 5.7) | -5.0 (-5.7 to -4.5) |
| GBM, same formula without Google | 0.667 (0.638 to 0.693) | 0.675 (0.644 to 0.708) | 0.543 (0.508 to 0.578) | 7.2 (6.6 to 7.8) | -7.2 (-7.8 to -6.6) |
| GBM, tables only | 0.538 (0.502 to 0.570) | 0.629 (0.597 to 0.660) | 0.576 (0.537 to 0.615) | 8.8 (8.3 to 9.5) | -8.8 (-9.4 to -8.2) |
| GBM told the facts by hand | 0.793 (0.773 to 0.812) | 0.718 (0.688 to 0.751) | 0.506 (0.477 to 0.535) | 1.5 (1.0 to 2.1) | -1.4 (-2.1 to -0.8) |
| Google, tables only | 0.533 (0.497 to 0.568) | 0.630 (0.597 to 0.662) | 0.573 (0.536 to 0.610) | 7.1 (6.5 to 7.9) | -6.6 (-7.3 to -5.9) |
| Average of GBM and Google | 0.701 (0.674 to 0.725) | 0.688 (0.656 to 0.720) | 0.524 (0.497 to 0.551) | 2.8 (2.2 to 3.6) | +1.0 (+0.2 to +1.8) |
| The product's past return rate | 0.485 (0.449 to 0.519) | 0.612 (0.579 to 0.642) | 0.582 (0.542 to 0.621) | 8.8 (8.2 to 9.5) | -8.8 (-9.5 to -8.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.778 (0.750 to 0.807) | 0.468 (0.439 to 0.499) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.135 (-0.152 to -0.119) | -0.043 (-0.058 to -0.028) | +0.032 (+0.024 to +0.040) |
| Regression minus Google | -0.118 (-0.158 to -0.081) | -0.037 (-0.074 to -0.004) | -0.026 (-0.065 to +0.012) |
| Regression minus GBM + Google | -0.199 (-0.219 to -0.179) | -0.064 (-0.084 to -0.045) | +0.049 (+0.038 to +0.061) |
| GBM minus Google | +0.017 (-0.017 to +0.050) | +0.005 (-0.026 to +0.035) | -0.058 (-0.092 to -0.022) |
| GBM minus GBM + Google | -0.064 (-0.072 to -0.056) | -0.021 (-0.029 to -0.013) | +0.018 (+0.012 to +0.023) |
| Google minus GBM + Google | -0.081 (-0.110 to -0.053) | -0.026 (-0.050 to -0.002) | +0.076 (+0.045 to +0.105) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.9% (7.9% to 9.9%) | 17.3% (16.0% to 18.8%) | 31.0% (29.3% to 32.6%) |
| GBM | 10.0% (9.1% to 11.1%) | 20.1% (18.7% to 21.3%) | 36.1% (34.4% to 37.6%) |
| Google | 8.3% (7.4% to 9.2%) | 17.2% (15.9% to 18.4%) | 31.9% (30.3% to 33.6%) |
| GBM + Google | 11.6% (10.7% to 12.4%) | 20.5% (19.5% to 21.9%) | 37.3% (35.8% to 38.8%) |
| GBM, same formula without Google | 10.0% (9.1% to 11.1%) | 20.1% (18.7% to 21.3%) | 36.1% (34.4% to 37.6%) |
| GBM, tables only | 8.8% (7.9% to 9.9%) | 17.5% (15.9% to 18.8%) | 31.5% (29.7% to 33.2%) |
| GBM told the facts by hand | 11.5% (10.9% to 12.4%) | 22.9% (21.8% to 23.8%) | 39.7% (38.3% to 41.1%) |
| Google, tables only | 8.2% (7.2% to 9.4%) | 17.3% (16.0% to 18.8%) | 32.3% (30.6% to 34.0%) |
| Average of GBM and Google | 11.5% (10.4% to 12.3%) | 19.8% (18.5% to 21.2%) | 34.3% (32.6% to 35.7%) |
| The product's past return rate | 8.6% (8.0% to 9.3%) | 16.4% (15.6% to 17.4%) | 30.1% (28.8% to 31.4%) |
| True odds (the ceiling) | 14.6% (14.1% to 15.1%) | 26.6% (25.8% to 27.4%) | 46.1% (45.1% to 47.1%) |

## Twins: 650 pairs, 514 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 514 | All pairs, 650 | The other customer told something that is no problem with this product, 337 | The other customer told only of something that is over, and said so, 89 | The other customer told only of somebody else's problem, 88 | The other customer told nothing on the subject, 136 |
|---|---|---|---|---|---|---|
| Regression | 54.3% (50.0% to 58.6%) | 50.6% (46.6% to 54.4%) | 54.3% (49.0% to 59.6%) | 53.9% (43.6% to 65.2%) | 54.5% (44.2% to 64.8%) | 36.8% (28.7% to 45.6%) |
| GBM | 78.6% (74.9% to 82.1%) | 73.7% (70.2% to 76.9%) | 77.5% (72.7% to 81.6%) | 79.8% (70.3% to 87.6%) | 81.8% (72.5% to 89.8%) | 55.1% (46.8% to 64.0%) |
| Google | 87.2% (84.0% to 89.9%) | 86.3% (83.5% to 88.8%) | 85.5% (81.3% to 89.0%) | 91.0% (83.2% to 96.6%) | 89.8% (81.7% to 95.5%) | 83.1% (75.9% to 89.7%) |
| GBM + Google | 88.3% (85.3% to 91.0%) | 86.0% (83.1% to 88.6%) | 86.7% (82.6% to 89.9%) | 89.9% (81.9% to 95.5%) | 93.2% (85.9% to 97.7%) | 77.2% (69.5% to 84.6%) |
| GBM, same formula without Google | 78.6% (74.9% to 82.1%) | 73.7% (70.2% to 76.9%) | 77.5% (72.7% to 81.6%) | 79.8% (70.3% to 87.6%) | 81.8% (72.5% to 89.8%) | 55.1% (46.8% to 64.0%) |
| GBM, tables only | 54.7% (50.3% to 59.0%) | 50.3% (46.5% to 54.1%) | 52.8% (47.5% to 58.1%) | 59.6% (49.2% to 69.7%) | 56.8% (46.4% to 67.0%) | 33.8% (26.4% to 42.6%) |
| GBM told the facts by hand | 93.8% (91.3% to 95.9%) | 93.1% (90.9% to 94.9%) | 97.0% (94.6% to 98.8%) | 76.4% (66.6% to 84.3%) | 98.9% (93.8% to 100.0%) | 90.4% (84.3% to 94.8%) |
| Google, tables only | 56.0% (51.7% to 60.3%) | 52.1% (48.1% to 56.0%) | 52.2% (46.9% to 57.5%) | 65.2% (54.8% to 74.2%) | 61.4% (50.0% to 71.6%) | 37.5% (29.4% to 46.3%) |
| Average of GBM and Google | 88.7% (85.7% to 91.6%) | 87.1% (84.3% to 89.5%) | 86.9% (82.9% to 90.2%) | 92.1% (84.6% to 96.6%) | 92.0% (84.5% to 96.6%) | 80.9% (73.5% to 87.5%) |
| The product's past return rate | 50.0% (45.7% to 54.3%) | 50.0% (46.2% to 53.8%) | 50.0% (44.7% to 55.3%) | 50.0% (39.8% to 60.2%) | 50.0% (39.8% to 60.2%) | 50.0% (41.7% to 58.3%) |
| True odds (the ceiling) | 97.9% (96.2% to 99.0%) | 97.9% (96.4% to 98.9%) | 98.5% (96.6% to 99.7%) | 98.9% (93.9% to 100.0%) | 94.3% (87.4% to 98.9%) | 97.8% (93.7% to 100.0%) |
| Google, no photos | 84.0% (80.6% to 87.0%) | 82.2% (79.0% to 85.1%) | 81.3% (76.8% to 85.5%) | 89.9% (81.9% to 95.5%) | 88.6% (80.3% to 94.3%) | 75.0% (67.1% to 82.3%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (45.9% to 54.5%) | 50.2% (46.4% to 54.1%) |
| More returns refused | 49.9% (45.6% to 54.2%) | 50.0% (46.2% to 53.8%) |
| More text by the customer | 50.9% (46.4% to 55.2%) | 50.4% (46.5% to 54.2%) |
| More conversations | 50.8% (46.5% to 55.1%) | 50.0% (46.2% to 53.8%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 141 | 0.69 (0.57 to 0.78) | 0.71 (0.60 to 0.80) | 0.38 (0.20 to 0.54) | 0.72 (0.62 to 0.81) |
| Runs into something told in words only | 119 | 0.67 (0.53 to 0.79) | 0.69 (0.55 to 0.80) | 0.34 (0.16 to 0.52) | 0.69 (0.54 to 0.81) |
| Runs into something told by photo only (few) | 3 | -1.00 | -1.00 | -1.00 | -1.00 |
| Runs into something told in words and by photo (few) | 19 | 0.63 (0.17 to 0.88) | 0.69 (0.25 to 0.92) | 0.63 (0.21 to 0.84) | 0.78 (0.39 to 0.96) |
| Runs into something never told | 195 | 0.72 (0.62 to 0.79) | 0.72 (0.63 to 0.80) | 0.69 (0.60 to 0.77) | 0.73 (0.63 to 0.80) |
| Runs into nothing | 7,082 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 606 | 0.84 (0.81 to 0.87) | 0.84 (0.81 to 0.87) | 0.73 (0.68 to 0.77) | 0.84 (0.80 to 0.86) |
| Last contact by email | 2,641 | 0.82 (0.80 to 0.83) | 0.83 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.84) |
| Last contact by chat | 1,839 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.74 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by phone | 2,938 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,261 | 0.78 (0.75 to 0.80) | 0.79 (0.76 to 0.82) | 0.74 (0.71 to 0.77) | 0.79 (0.76 to 0.82) |
| 2 or 3 conversations | 2,016 | 0.82 (0.80 to 0.84) | 0.83 (0.80 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 2,112 | 0.82 (0.80 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,029 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.78 (0.75 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,481 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.74 (0.72 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return (few) | 36 | 0.64 (0.34 to 0.82) | 0.73 (0.46 to 0.89) | 0.59 (0.26 to 0.78) | 0.73 (0.47 to 0.89) |
| Never denied a return | 5,937 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.75 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,561 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 12 | 0.61 | 0.64 | 0.78 | 0.68 |
| No approved return left unsent | 5,857 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 951 | 0.75 (0.72 to 0.79) | 0.76 (0.72 to 0.79) | 0.70 (0.66 to 0.74) | 0.75 (0.72 to 0.79) |
| Customer for a year or more | 6,467 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 456 | 0.71 (0.65 to 0.75) | 0.75 (0.69 to 0.78) | 0.63 (0.57 to 0.68) | 0.74 (0.69 to 0.78) |
| On sale for 3 months or more | 6,962 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 4,569 | 0.82 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 2,849 | 0.84 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.77 (0.75 to 0.78) | 0.85 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 592 | 76.0% (72.2% to 79.5%) | 484 | 88.0% (84.8% to 90.7%) | 81.4% (77.7% to 84.7%) |
| told by photo only | 141 | 42.5% (34.7% to 51.1%) | 138 | 79.0% (71.5% to 85.0%) | 45.6% (37.6% to 54.0%) |
| told in words and by photo | 46 | 78.3% (64.2% to 89.4%) | 28 | 92.9% (77.3% to 100.0%) | 78.6% (60.5% to 92.9%) |
| never told | 189 | 2.6% (0.5% to 6.0%) | 0 | - | - |
| told less than 3 months ago | 56 | 67.9% (54.5% to 79.0%) | 29 | 96.5% (82.8% to 100.0%) | 86.2% (69.4% to 96.5%) |
| told 3 to 12 months ago | 177 | 73.5% (66.3% to 79.6%) | 147 | 89.1% (83.0% to 93.9%) | 71.4% (63.6% to 78.2%) |
| told 1 to 2 years ago | 174 | 69.5% (62.3% to 76.4%) | 151 | 85.4% (78.9% to 90.7%) | 78.1% (70.9% to 84.1%) |
| told more than 2 years ago | 372 | 69.1% (64.2% to 73.9%) | 323 | 84.5% (80.2% to 88.2%) | 71.5% (66.4% to 76.2%) |
| told by email | 319 | 67.4% (62.0% to 72.7%) | 279 | 85.7% (81.1% to 89.6%) | 69.2% (63.5% to 74.6%) |
| told by chat | 210 | 64.8% (58.0% to 71.4%) | 164 | 84.8% (78.5% to 90.2%) | 69.5% (62.1% to 76.2%) |
| told by phone | 250 | 78.0% (72.4% to 82.8%) | 207 | 88.4% (83.3% to 92.8%) | 83.1% (77.4% to 88.4%) |
| told no fact while being denied a return | 738 | 69.9% (66.5% to 73.2%) | 614 | 86.8% (83.9% to 89.4%) | 73.5% (69.8% to 77.0%) |
| told a fact while being denied a return | 41 | 73.2% (58.1% to 85.4%) | 36 | 77.8% (61.9% to 91.7%) | 77.8% (61.9% to 91.7%) |
| told no fact about a return approved but never sent | 770 | 70.1% (66.8% to 73.5%) | 645 | 86.5% (83.7% to 89.3%) | 73.6% (70.1% to 77.2%) |
| told a fact about a return approved but never sent (few) | 9 | 66.7% | 5 | 60.0% | 80.0% |
| 1 conversation | 124 | 71.0% (62.4% to 79.0%) | 111 | 87.4% (79.9% to 92.8%) | 79.3% (70.8% to 86.5%) |
| 2 or 3 conversations | 250 | 75.6% (69.9% to 81.2%) | 231 | 85.7% (80.6% to 90.5%) | 71.4% (65.3% to 77.1%) |
| 4 to 7 conversations | 238 | 68.5% (62.2% to 74.7%) | 195 | 87.2% (81.8% to 91.8%) | 79.0% (72.7% to 84.6%) |
| 8 or more conversations | 167 | 63.5% (55.4% to 70.8%) | 113 | 85.0% (77.2% to 91.1%) | 63.7% (54.5% to 72.6%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 62 | 9.7% (3.2% to 19.6%) | 38 | 68.4% (52.5% to 84.2%) | 86.8% (72.7% to 97.4%) | 127 | 1.6% (0.0% to 8.4%) |
| petite | 58 | 58.6% (45.6% to 71.9%) | 43 | 86.1% (72.7% to 95.3%) | 67.4% (52.5% to 81.4%) | 66 | 12.1% (4.6% to 22.2%) |
| tall | 52 | 61.5% (47.1% to 75.0%) | 36 | 83.3% (68.1% to 94.4%) | 72.2% (56.0% to 86.1%) | 44 | 2.3% (0.0% to 11.8%) |
| iphone_home | 43 | 76.7% (62.3% to 88.4%) | 39 | 87.2% (73.3% to 97.4%) | 94.9% (83.1% to 100.0%) | 58 | 1.7% (0.0% to 9.1%) |
| hates_assembly | 40 | 55.0% (39.8% to 70.0%) | 39 | 74.4% (58.9% to 87.2%) | 66.7% (51.0% to 82.0%) | 14 | 0.0% (0.0% to 21.5%) |
| hates_synthetics | 34 | 70.6% (53.6% to 85.3%) | 28 | 92.9% (77.3% to 100.0%) | 85.7% (68.5% to 96.4%) | 88 | 4.5% (1.1% to 11.2%) |
| android_home | 32 | 90.6% (75.8% to 100.0%) | 29 | 96.5% (82.8% to 100.0%) | 96.5% (82.8% to 100.0%) | 47 | 0.0% (0.0% to 7.6%) |
| no_apps | 31 | 93.5% (79.3% to 100.0%) | 31 | 100.0% (89.0% to 100.0%) | 96.8% (83.8% to 100.0%) | 19 | 5.3% (0.0% to 24.6%) |
| wool_itch | 31 | 93.5% (79.3% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 56.5% (36.8% to 78.3%) | 66 | 1.5% (0.0% to 8.1%) |
| wide_feet (few) | 29 | 100.0% (88.3% to 100.0%) | 23 | 91.3% (73.2% to 100.0%) | 65.2% (44.9% to 82.6%) | 36 | 5.6% (0.0% to 18.2%) |
| tiny_counter (few) | 24 | 62.5% (41.7% to 79.2%) | 23 | 73.9% (53.5% to 91.3%) | 69.6% (49.1% to 87.0%) | 26 | 0.0% (0.0% to 12.9%) |
| sleeps_hot (few) | 23 | 95.7% (79.0% to 100.0%) | 22 | 95.5% (78.2% to 100.0%) | 77.3% (56.6% to 91.0%) | 14 | 7.1% (0.0% to 31.5%) |
| low_sugar (few) | 22 | 86.4% (66.7% to 100.0%) | 17 | 100.0% (81.6% to 100.0%) | 64.7% (41.2% to 88.2%) | 15 | 0.0% (0.0% to 21.5%) |
| helps_parent (few) | 21 | 9.5% (0.0% to 28.9%) | 19 | 57.9% (36.3% to 79.0%) | 52.6% (31.6% to 73.7%) | 34 | 0.0% (0.0% to 11.0%) |
| partner_vetoes (few) | 20 | 40.0% (20.0% to 63.2%) | 12 | 91.7% (64.6% to 100.0%) | 66.7% (39.1% to 91.7%) | 47 | 0.0% (0.0% to 8.6%) |
| vegan (few) | 20 | 100.0% (83.9% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 100.0% (77.2% to 100.0%) | 34 | 8.8% (0.0% to 23.0%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 20 | 0.0% (0.0% to 16.1%) |
| between_sizes (few) | 18 | 72.2% (49.1% to 88.9%) | 15 | 80.0% (54.8% to 100.0%) | 66.7% (40.0% to 86.7%) | 66 | 13.6% (5.9% to 24.8%) |
| small_hands (few) | 18 | 83.3% (60.8% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 64.7% (41.2% to 88.2%) | 9 | 0.0% |
| induction_hob (few) | 16 | 100.0% (80.6% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 53.3% (26.7% to 80.0%) | 22 | 0.0% (0.0% to 15.5%) |
| fragrance_sensitive (few) | 15 | 100.0% (79.6% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 58.3% (31.9% to 83.3%) | 17 | 0.0% (0.0% to 19.4%) |
| nickel_allergy (few) | 14 | 92.9% (68.5% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 41.7% (16.7% to 68.0%) | 10 | 0.0% (0.0% to 27.8%) |
| no_outdoor_space (few) | 14 | 100.0% (78.5% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 15 | 0.0% (0.0% to 20.4%) |
| no_plastic_food (few) | 13 | 100.0% (77.2% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 83.3% (55.2% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| back_injury (few) | 11 | 90.9% (62.3% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 17 | 11.8% (0.0% to 34.3%) |
| one_event (few) | 11 | 18.2% (0.0% to 47.7%) | 11 | 81.8% (52.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 23 | 0.0% (0.0% to 16.1%) |
| big_dog (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 77.8% | 66.7% | 13 | 0.0% (0.0% to 24.2%) |
| gluten_free (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 88.9% | 11 | 0.0% (0.0% to 25.9%) |
| old_wiring (few) | 10 | 40.0% (10.0% to 70.0%) | 10 | 80.0% (49.0% to 100.0%) | 70.0% (39.7% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| picky_cat (few) | 9 | 55.6% | 8 | 75.0% | 75.0% | 15 | 13.3% (0.0% to 38.7%) |
| heavy_chewer (few) | 8 | 75.0% | 8 | 100.0% | 62.5% | 14 | 7.1% (0.0% to 31.5%) |
| weak_wifi (few) | 8 | 87.5% | 8 | 75.0% | 75.0% | 4 | 0.0% |
| low_vision (few) | 7 | 71.4% | 6 | 66.7% | 50.0% | 14 | 0.0% (0.0% to 22.8%) |
| narrow_feet (few) | 7 | 71.4% | 7 | 85.7% | 42.9% | 21 | 0.0% (0.0% to 16.1%) |
| small_apartment (few) | 7 | 71.4% | 6 | 100.0% | 100.0% | 16 | 6.2% (0.0% to 28.3%) |
| mouthing_toddler (few) | 6 | 33.3% | 6 | 66.7% | 83.3% | 14 | 0.0% (0.0% to 22.8%) |
| big_head (few) | 5 | 100.0% | 5 | 100.0% | 80.0% | 4 | 0.0% |
| noise_sensitive (few) | 5 | 60.0% | 5 | 80.0% | 60.0% | 14 | 0.0% (0.0% to 21.5%) |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 7 | 42.9% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 10 | 0.0% (0.0% to 27.8%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 9 | 11.1% |
| wrist_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 7,040 | 129 | 0.950 (0.933 to 0.966) | 58.1% (48.8% to 67.7%) | 1.1% (0.8% to 1.4%) |
| twins | 1,300 | 650 | 0.928 (0.913 to 0.941) | 72.5% (68.9% to 75.8%) | 3.1% (1.8% to 4.7%) |

### What the photos add

Everyday orders with a photo in view, 2,849: ranking score 0.765 (0.747 to 0.783) with photos, 0.775 (0.758 to 0.792) without, difference -0.010 (-0.016 to -0.004).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 484 | 88.0% (84.8% to 90.9%) | 88.0% (84.8% to 90.7%) | +0.0 (-1.0 to +1.0) |
| told by photo only | 138 | 79.0% (71.5% to 85.5%) | 59.4% (51.1% to 67.4%) | +19.6 (+12.3 to +26.8) |
| told in words and by photo (few) | 28 | 92.9% (77.3% to 100.0%) | 92.9% (77.3% to 100.0%) | +0.0 (-13.9 to +13.9) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 177 | 136 | -0.02 (-0.13 to +0.12) | +0.02 (-0.08 to +0.12) | -0.03 (-0.13 to +0.07) |
| twins, over or somebody else's, against all others | 177 | 473 | -0.10 (-0.20 to -0.00) | -0.05 (-0.13 to +0.03) | -0.09 (-0.17 to -0.01) |
| twins, over | 89 | 136 | -0.06 (-0.20 to +0.08) | +0.05 (-0.06 to +0.15) | -0.04 (-0.15 to +0.06) |
| twins, somebody else's | 88 | 136 | +0.03 (-0.12 to +0.18) | -0.01 (-0.14 to +0.10) | -0.02 (-0.15 to +0.09) |
| twins, no problem with this product | 337 | 136 | +0.12 (+0.01 to +0.23) | +0.10 (+0.01 to +0.20) | +0.09 (+0.00 to +0.19) |
| everyday, any | 564 | 6158 | +0.09 (+0.03 to +0.16) | +0.05 (+0.00 to +0.10) | +0.05 (+0.00 to +0.10) |
| everyday, over | 21 | 6158 | +0.04 (-0.24 to +0.30) | +0.22 (+0.01 to +0.45) | +0.16 (-0.02 to +0.36) |
| everyday, no problem with this product | 546 | 6158 | +0.10 (+0.03 to +0.16) | +0.05 (-0.00 to +0.10) | +0.05 (-0.00 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 8,719 | 0 | 0 | 60,801,112 | 5,265 | 41,510 | 0.63 |
| test | tables | 8,722 | 0 | 0 | 36,415,428 | 3,288 | 25,240 | 0.48 |
| test | no_photos | 3,369 | 0 | 0 | 30,761,187 | 7,842 | 39,870 | 0.58 |
| past | messy | 4,493 | 0 | 0 | 18,967,177 | 3,177 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KVN5B3MJAZW | TV Stand for up to 65 in, Storage Cabinets | 24% | 28% | 46% | 31% | 36% | no |
| Twins: told by photo only | KC6MJ8KWT9E | Balloon Garland Kit, 110 Pieces | 21% | 24% | 31% | 24% | 59% | no |
| Twins: told something that is no problem with this product | KZGBDCEFJTA | Smartwatch for Android, 1.4 in | 25% | 19% | 20% | 19% | 10% | no |
| Twins: told only old news or somebody else's problem | KQYPZC2AHW6 | 4K Indoor/Outdoor Security Camera | 10% | 11% | 15% | 11% | 6% | no |
| Twins: told nothing on the subject | KN9SJPDGXPC | Metal Platform Bed Frame, Full | 9% | 10% | 16% | 11% | 6% | no |
| Everyday: runs into something told in words | KZG8TD5Y9ZM | Women's Pleated Midi Skirt, Elastic Waist | 28% | 39% | 38% | 40% | 53% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 28% | 31% | yes |
| Everyday: runs into something never told | K9QRFSH2DDE | Women's Snap-Front House Dress | 29% | 23% | 27% | 22% | 47% | yes |
| Everyday: a false lead | KPNM283M6VR | Stainless Moka Pot, 6 Cup | 8% | 10% | 13% | 10% | 4% | no |
| Everyday: runs into nothing and came back | KERW9944KVM | Plastic Food Container Set, 40 Pieces | 17% | 21% | 20% | 20% | 14% | yes |
| Everyday: runs into nothing and was kept | KANR7NGYXPX | Interior Wall Paint, Eggshell, 1 gal | 7% | 8% | 11% | 9% | 5% | no |
| All test orders: the customer told a fact while being denied a return | KBW3CM79J4V | World Spice Collection, 20 Jars | 5% | 3% | 26% | 4% | 2% | no |
