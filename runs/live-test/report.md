# Report: live-test

> **PROVISIONAL: 9,526 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 4,929 of 9,410 past orders.**

Made 2026-12-31 12:35 UTC from 9,526 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.083 (-0.091 to -0.075), n = 8,106 of 3,502 customers<br>What M1 can show is limited: 156 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.011 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.083 (-0.091 to -0.075), n = 8,106 of 3,502 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 8,106 of 3,502 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.003). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.030 to -0.019), n = 8,106 of 3,502 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.1% (84.0% to 89.8%), n = 557<br>Google minus GBM, hard twins: right twins +8.3 (+4.5 to +12.1) points, n = 557<br>Hard pairs whose other customer told of something harmless here, 366: Google 85.2% (81.2% to 88.8%), GBM 77.3% (72.8% to 81.7%).<br>Hard pairs whose other customer told of something over, and said so, 97: Google 91.8% (84.6% to 96.9%), GBM 81.4% (72.6% to 89.7%).<br>Of these, an agent answered that it does not stand in the way, 50: Google 90.0% (78.6% to 98.0%), GBM 74.0% (60.5% to 86.0%).<br>Of these, an agent did not answer that it does not stand in the way, 47: Google 93.6% (82.8% to 100.0%), GBM 89.4% (77.4% to 97.9%).<br>Hard pairs whose other customer told of somebody else's problem, 94: Google 89.4% (81.5% to 94.7%), GBM 81.9% (72.9% to 89.4%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.0 to 3.7) points, n = 8,106 of 3,502 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.0 to +3.7) points, n = 8,106 of 3,502 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 79.0% (70.0% to 87.0%), n = 100<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 64.0% (54.2% to 73.0%), n = 100<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +15.0 (+7.4 to +23.0) points, n = 100<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 100 pairs: 79.0% (70.0% to 87.0%) with photos, 64.0% (54.2% to 73.0%) without. The photos move Google from the wrong customer to the right one in 16 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 65 pairs remain without the 35 in which a customer's words describe another view than the picture: 76.9% (65.4% to 86.2%) with photos, 60.0% (47.9% to 72.3%) without. The photos move Google from the wrong customer to the right one in 12 pairs and from the right one to the wrong one in 1.<br>All 110 hard pairs told by photo only: 80.0% (71.6% to 87.3%) with photos, 65.5% (56.2% to 74.6%) without. The photos move Google from the wrong customer to the right one in 17 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.5% (45.2% to 63.5%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.002 (-0.104 to 0.109), n = 153 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.000 (-0.002 to +0.002), n = 8,106 of 3,502 customers<br>The gain is too small to matter. |

## Everyday orders: 8,106, of 3,502 customers

Orders of one customer are alike, so they tell as much as 5,227 independent orders would about the true odds, and as 7,409 about what came back.

13.9% (13.1% to 14.7%) came back. Saying that of every order would give a log loss of 0.403 (0.389 to 0.418).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.827 (0.818 to 0.836) | 0.746 (0.730 to 0.761) | 0.355 (0.342 to 0.369) | 0.4 (0.3 to 0.7) | +0.4 (+0.1 to +0.6) |
| GBM | 0.838 (0.829 to 0.846) | 0.750 (0.735 to 0.765) | 0.353 (0.340 to 0.367) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.5) |
| Google | 0.755 (0.743 to 0.766) | 0.723 (0.707 to 0.739) | 0.374 (0.362 to 0.388) | 3.4 (3.0 to 3.7) | +3.4 (+3.0 to +3.7) |
| GBM + Google | 0.837 (0.828 to 0.845) | 0.750 (0.735 to 0.765) | 0.353 (0.340 to 0.367) | 0.4 (0.3 to 0.7) | +0.0 (-0.2 to +0.3) |
| GBM, same formula without Google | 0.838 (0.829 to 0.846) | 0.750 (0.735 to 0.765) | 0.353 (0.340 to 0.367) | 0.4 (0.3 to 0.7) | -0.1 (-0.4 to +0.2) |
| GBM, tables only | 0.837 (0.829 to 0.846) | 0.748 (0.733 to 0.763) | 0.354 (0.341 to 0.368) | 0.4 (0.3 to 0.7) | +0.3 (+0.0 to +0.6) |
| GBM told the facts by hand | 0.839 (0.830 to 0.847) | 0.754 (0.738 to 0.768) | 0.351 (0.338 to 0.365) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.5) |
| Google, tables only | 0.779 (0.768 to 0.789) | 0.727 (0.710 to 0.742) | 0.365 (0.352 to 0.380) | 1.2 (1.0 to 1.5) | +1.1 (+0.8 to +1.4) |
| Average of GBM and Google | 0.812 (0.802 to 0.821) | 0.741 (0.725 to 0.756) | 0.359 (0.346 to 0.372) | 1.8 (1.5 to 2.1) | +1.8 (+1.5 to +2.1) |
| The product's past return rate | 0.764 (0.753 to 0.776) | 0.721 (0.705 to 0.737) | 0.366 (0.352 to 0.380) | 0.3 (0.2 to 0.7) | +0.1 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.795 to 0.824) | 0.315 (0.302 to 0.328) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.013 to -0.008) | -0.004 (-0.007 to -0.001) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.065 to +0.081) | +0.023 (+0.015 to +0.031) | -0.019 (-0.024 to -0.015) |
| Regression minus GBM + Google | -0.009 (-0.013 to -0.006) | -0.004 (-0.008 to -0.001) | +0.002 (+0.000 to +0.004) |
| GBM minus Google | +0.083 (+0.075 to +0.091) | +0.028 (+0.021 to +0.035) | -0.021 (-0.026 to -0.017) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | -0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.082 (-0.090 to -0.075) | -0.028 (-0.034 to -0.021) | +0.021 (+0.017 to +0.026) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.7% (15.0% to 16.5%) | 28.1% (27.1% to 29.1%) | 46.3% (45.2% to 47.4%) |
| GBM | 16.4% (15.6% to 17.2%) | 28.7% (27.7% to 29.7%) | 47.4% (46.3% to 48.5%) |
| Google | 14.2% (13.4% to 14.9%) | 26.1% (25.0% to 27.1%) | 43.7% (42.6% to 44.8%) |
| GBM + Google | 16.4% (15.6% to 17.1%) | 28.6% (27.7% to 29.6%) | 47.5% (46.4% to 48.6%) |
| GBM, same formula without Google | 16.4% (15.6% to 17.2%) | 28.7% (27.7% to 29.7%) | 47.4% (46.3% to 48.5%) |
| GBM, tables only | 16.2% (15.3% to 16.9%) | 28.2% (27.3% to 29.2%) | 46.9% (45.8% to 47.9%) |
| GBM told the facts by hand | 16.8% (16.1% to 17.7%) | 28.9% (27.9% to 29.9%) | 47.6% (46.5% to 48.7%) |
| Google, tables only | 14.9% (14.1% to 15.7%) | 26.3% (25.3% to 27.3%) | 44.3% (43.2% to 45.5%) |
| Average of GBM and Google | 15.9% (15.1% to 16.6%) | 27.6% (26.7% to 28.6%) | 46.2% (45.1% to 47.3%) |
| The product's past return rate | 13.2% (12.3% to 14.0%) | 24.1% (23.1% to 25.2%) | 42.8% (41.6% to 44.1%) |
| True odds (the ceiling) | 25.0% (24.4% to 25.6%) | 39.1% (38.3% to 39.8%) | 56.6% (55.8% to 57.3%) |

## Twin orders: 1,420, of 1,420 customers

25.2% (23.2% to 27.5%) came back. Saying that of every order would give a log loss of 0.565 (0.542 to 0.590).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.529 (0.495 to 0.561) | 0.632 (0.602 to 0.661) | 0.576 (0.539 to 0.615) | 8.5 (8.0 to 9.2) | -8.5 (-9.1 to -7.9) |
| GBM | 0.664 (0.637 to 0.691) | 0.671 (0.640 to 0.702) | 0.545 (0.511 to 0.581) | 6.8 (6.2 to 7.4) | -6.8 (-7.4 to -6.2) |
| Google | 0.655 (0.627 to 0.681) | 0.665 (0.636 to 0.696) | 0.601 (0.570 to 0.631) | 8.6 (7.8 to 9.7) | +8.4 (+7.2 to +9.5) |
| GBM + Google | 0.717 (0.693 to 0.742) | 0.689 (0.657 to 0.719) | 0.531 (0.499 to 0.565) | 5.5 (5.0 to 6.1) | -5.5 (-6.1 to -5.0) |
| GBM, same formula without Google | 0.664 (0.637 to 0.691) | 0.671 (0.640 to 0.702) | 0.547 (0.512 to 0.584) | 7.2 (6.7 to 7.8) | -7.2 (-7.8 to -6.7) |
| GBM, tables only | 0.536 (0.501 to 0.568) | 0.627 (0.597 to 0.656) | 0.579 (0.541 to 0.620) | 8.8 (8.3 to 9.5) | -8.8 (-9.4 to -8.3) |
| GBM told the facts by hand | 0.791 (0.772 to 0.810) | 0.715 (0.684 to 0.746) | 0.509 (0.481 to 0.539) | 1.6 (1.1 to 2.2) | -1.6 (-2.2 to -1.0) |
| Google, tables only | 0.527 (0.493 to 0.560) | 0.628 (0.598 to 0.659) | 0.575 (0.540 to 0.614) | 7.2 (6.6 to 8.0) | -6.8 (-7.4 to -6.1) |
| Average of GBM and Google | 0.703 (0.677 to 0.726) | 0.682 (0.652 to 0.714) | 0.527 (0.501 to 0.555) | 2.8 (2.2 to 3.6) | +0.8 (+0.1 to +1.6) |
| The product's past return rate | 0.482 (0.449 to 0.515) | 0.609 (0.579 to 0.638) | 0.585 (0.549 to 0.625) | 8.9 (8.4 to 9.5) | -8.9 (-9.5 to -8.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.777 (0.750 to 0.804) | 0.469 (0.442 to 0.499) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.135 (-0.153 to -0.120) | -0.039 (-0.054 to -0.026) | +0.030 (+0.023 to +0.039) |
| Regression minus Google | -0.126 (-0.162 to -0.088) | -0.033 (-0.065 to -0.001) | -0.025 (-0.060 to +0.011) |
| Regression minus GBM + Google | -0.189 (-0.209 to -0.171) | -0.057 (-0.074 to -0.040) | +0.045 (+0.035 to +0.056) |
| GBM minus Google | +0.009 (-0.020 to +0.042) | +0.006 (-0.022 to +0.036) | -0.055 (-0.087 to -0.022) |
| GBM minus GBM + Google | -0.053 (-0.059 to -0.047) | -0.018 (-0.023 to -0.012) | +0.014 (+0.011 to +0.018) |
| Google minus GBM + Google | -0.063 (-0.093 to -0.037) | -0.024 (-0.049 to +0.000) | +0.070 (+0.040 to +0.098) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.9% (7.9% to 9.9%) | 17.5% (16.2% to 18.8%) | 31.1% (29.4% to 32.7%) |
| GBM | 10.2% (9.3% to 11.1%) | 19.9% (18.7% to 21.3%) | 36.1% (34.5% to 37.6%) |
| Google | 8.4% (7.5% to 9.2%) | 17.3% (16.1% to 18.5%) | 31.9% (30.5% to 33.7%) |
| GBM + Google | 11.2% (10.4% to 12.1%) | 20.5% (19.5% to 21.9%) | 37.0% (35.7% to 38.7%) |
| GBM, same formula without Google | 10.2% (9.3% to 11.1%) | 19.9% (18.7% to 21.3%) | 36.1% (34.5% to 37.6%) |
| GBM, tables only | 8.8% (8.0% to 9.9%) | 17.5% (16.1% to 18.9%) | 31.5% (30.0% to 33.4%) |
| GBM told the facts by hand | 11.6% (10.8% to 12.4%) | 22.8% (21.7% to 23.8%) | 39.6% (38.3% to 41.0%) |
| Google, tables only | 8.3% (7.4% to 9.4%) | 17.5% (16.0% to 18.8%) | 32.5% (30.8% to 34.1%) |
| Average of GBM and Google | 11.4% (10.5% to 12.3%) | 19.6% (18.5% to 21.1%) | 34.2% (32.8% to 35.8%) |
| The product's past return rate | 8.6% (8.0% to 9.2%) | 16.4% (15.5% to 17.3%) | 29.9% (28.8% to 31.3%) |
| True odds (the ceiling) | 14.6% (14.1% to 15.1%) | 26.6% (25.8% to 27.4%) | 46.1% (45.1% to 47.1%) |

## Twins: 710 pairs, 557 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 557 | All pairs, 710 | The other customer told something that is no problem with this product, 366 | The other customer told only of something that is over, and said so, 97 | The other customer told only of somebody else's problem, 94 | The other customer told nothing on the subject, 153 |
|---|---|---|---|---|---|---|
| Regression | 54.9% (50.8% to 59.1%) | 51.1% (47.4% to 54.9%) | 54.4% (49.2% to 59.6%) | 55.7% (45.4% to 66.0%) | 56.4% (46.3% to 66.0%) | 37.2% (30.0% to 45.1%) |
| GBM | 78.8% (75.2% to 82.0%) | 73.8% (70.5% to 77.0%) | 77.3% (72.8% to 81.7%) | 81.4% (72.6% to 88.7%) | 81.9% (72.9% to 89.4%) | 55.6% (47.6% to 63.4%) |
| Google | 87.1% (84.0% to 89.8%) | 86.3% (83.6% to 88.9%) | 85.2% (81.2% to 88.8%) | 91.8% (84.6% to 96.9%) | 89.4% (81.5% to 95.7%) | 83.7% (77.0% to 89.5%) |
| GBM + Google | 87.1% (84.0% to 89.8%) | 84.7% (81.8% to 87.3%) | 85.8% (81.8% to 89.3%) | 87.6% (79.6% to 93.8%) | 91.5% (84.1% to 96.8%) | 75.8% (68.5% to 83.0%) |
| GBM, same formula without Google | 78.8% (75.2% to 82.0%) | 73.8% (70.5% to 77.0%) | 77.3% (72.8% to 81.7%) | 81.4% (72.6% to 88.7%) | 81.9% (72.9% to 89.4%) | 55.6% (47.6% to 63.4%) |
| GBM, tables only | 55.3% (51.0% to 59.6%) | 50.8% (47.2% to 54.5%) | 53.0% (47.9% to 58.2%) | 60.8% (50.5% to 71.1%) | 58.5% (48.4% to 68.1%) | 34.6% (26.8% to 42.5%) |
| GBM told the facts by hand | 94.1% (91.8% to 95.9%) | 93.5% (91.5% to 95.2%) | 97.0% (94.7% to 98.6%) | 78.3% (69.2% to 86.6%) | 98.9% (94.2% to 100.0%) | 91.5% (86.0% to 95.4%) |
| Google, tables only | 55.8% (51.7% to 60.1%) | 52.1% (48.4% to 55.8%) | 52.5% (47.3% to 57.6%) | 63.9% (54.0% to 72.8%) | 60.6% (50.5% to 70.2%) | 38.6% (30.7% to 47.1%) |
| Average of GBM and Google | 88.7% (85.8% to 91.4%) | 87.2% (84.5% to 89.6%) | 86.9% (83.0% to 90.2%) | 92.8% (85.9% to 96.9%) | 91.5% (84.1% to 96.8%) | 81.7% (74.8% to 88.2%) |
| The product's past return rate | 50.0% (45.9% to 54.1%) | 50.0% (46.3% to 53.7%) | 50.0% (44.9% to 55.1%) | 50.0% (40.2% to 59.8%) | 50.0% (40.1% to 59.9%) | 50.0% (42.2% to 57.8%) |
| True odds (the ceiling) | 97.9% (96.3% to 98.9%) | 97.9% (96.5% to 98.9%) | 98.4% (96.5% to 99.5%) | 99.0% (94.4% to 100.0%) | 94.7% (88.1% to 98.9%) | 98.0% (94.4% to 100.0%) |
| Google, no photos | 84.0% (80.8% to 87.1%) | 82.4% (79.4% to 85.2%) | 81.4% (77.1% to 85.2%) | 90.7% (83.3% to 95.9%) | 87.2% (79.0% to 93.6%) | 76.5% (69.2% to 83.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.0% to 54.2%) | 50.1% (46.5% to 53.8%) |
| More returns refused | 49.9% (45.8% to 54.0%) | 50.0% (46.3% to 53.7%) |
| More text by the customer | 50.5% (46.3% to 54.7%) | 49.8% (46.1% to 53.5%) |
| More conversations | 50.3% (46.1% to 54.4%) | 49.6% (46.0% to 53.3%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 156 | 0.70 (0.59 to 0.79) | 0.73 (0.64 to 0.82) | 0.36 (0.19 to 0.51) | 0.74 (0.64 to 0.83) |
| Runs into something told in words only | 132 | 0.69 (0.56 to 0.80) | 0.72 (0.59 to 0.82) | 0.32 (0.13 to 0.49) | 0.73 (0.60 to 0.83) |
| Runs into something told by photo only (few) | 3 | -1.00 | -1.00 | -1.00 | -1.00 |
| Runs into something told in words and by photo (few) | 21 | 0.65 (0.24 to 0.87) | 0.73 (0.35 to 0.92) | 0.60 (0.22 to 0.81) | 0.76 (0.42 to 0.94) |
| Runs into something never told | 210 | 0.73 (0.63 to 0.80) | 0.73 (0.64 to 0.80) | 0.70 (0.61 to 0.78) | 0.74 (0.64 to 0.80) |
| Runs into nothing | 7,740 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.84) |
| False lead: told, but said to be over, or no problem here | 666 | 0.84 (0.81 to 0.87) | 0.84 (0.81 to 0.87) | 0.73 (0.69 to 0.77) | 0.84 (0.81 to 0.87) |
| Last contact by email | 2,872 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.84) |
| Last contact by chat | 2,012 | 0.81 (0.79 to 0.83) | 0.83 (0.81 to 0.85) | 0.74 (0.72 to 0.77) | 0.83 (0.81 to 0.84) |
| Last contact by phone | 3,222 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,368 | 0.78 (0.76 to 0.81) | 0.79 (0.77 to 0.82) | 0.74 (0.71 to 0.77) | 0.79 (0.77 to 0.82) |
| 2 or 3 conversations | 2,193 | 0.82 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 2,309 | 0.82 (0.80 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.73 to 0.78) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,236 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.78 (0.75 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,633 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.74 (0.71 to 0.77) | 0.85 (0.83 to 0.86) |
| Told the shop a fact while being denied a return (few) | 39 | 0.65 (0.38 to 0.82) | 0.74 (0.48 to 0.89) | 0.59 (0.29 to 0.77) | 0.74 (0.48 to 0.89) |
| Never denied a return | 6,473 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.75 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,687 | 0.83 (0.81 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 14 | 0.57 (0.09 to 0.88) | 0.67 (0.23 to 0.94) | 0.78 (0.49 to 0.99) | 0.70 (0.30 to 0.94) |
| No approved return left unsent | 6,419 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 1,023 | 0.76 (0.73 to 0.79) | 0.76 (0.73 to 0.79) | 0.71 (0.67 to 0.74) | 0.76 (0.73 to 0.79) |
| Customer for a year or more | 7,083 | 0.83 (0.82 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 487 | 0.71 (0.66 to 0.75) | 0.75 (0.70 to 0.78) | 0.62 (0.56 to 0.67) | 0.74 (0.70 to 0.78) |
| On sale for 3 months or more | 7,619 | 0.83 (0.83 to 0.84) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 4,962 | 0.82 (0.80 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.81 to 0.84) |
| At least one photo | 3,144 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.74 to 0.78) | 0.85 (0.84 to 0.86) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 646 | 76.0% (72.5% to 79.3%) | 526 | 88.6% (85.6% to 91.2%) | 81.8% (78.2% to 84.8%) |
| told by photo only | 157 | 43.3% (35.7% to 51.1%) | 154 | 77.3% (70.0% to 83.8%) | 46.1% (38.3% to 54.0%) |
| told in words and by photo | 50 | 76.0% (62.6% to 87.5%) | 30 | 93.3% (78.7% to 100.0%) | 76.7% (59.1% to 90.0%) |
| never told | 204 | 2.5% (0.5% to 5.6%) | 0 | - | - |
| told less than 3 months ago | 58 | 67.2% (54.2% to 78.6%) | 30 | 96.7% (83.3% to 100.0%) | 86.7% (70.3% to 96.7%) |
| told 3 to 12 months ago | 199 | 72.4% (65.3% to 78.8%) | 165 | 89.1% (83.4% to 93.9%) | 72.7% (65.5% to 79.0%) |
| told 1 to 2 years ago | 189 | 70.9% (64.0% to 77.4%) | 164 | 85.4% (79.1% to 90.8%) | 79.3% (72.4% to 84.8%) |
| told more than 2 years ago | 407 | 68.8% (64.1% to 73.2%) | 351 | 84.6% (80.5% to 88.3%) | 70.7% (65.7% to 75.5%) |
| told by email | 345 | 67.8% (62.1% to 72.7%) | 302 | 85.4% (81.0% to 89.4%) | 69.2% (63.8% to 74.2%) |
| told by chat | 233 | 64.8% (58.3% to 70.9%) | 184 | 84.8% (78.9% to 89.7%) | 69.6% (62.5% to 76.1%) |
| told by phone | 275 | 77.1% (71.7% to 82.2%) | 224 | 88.8% (84.0% to 92.9%) | 83.5% (78.1% to 88.4%) |
| told no fact while being denied a return | 806 | 69.8% (66.5% to 73.2%) | 669 | 86.7% (83.9% to 89.2%) | 73.5% (70.0% to 76.8%) |
| told a fact while being denied a return | 47 | 72.3% (58.2% to 85.1%) | 41 | 80.5% (66.0% to 92.7%) | 78.0% (63.3% to 90.2%) |
| told no fact about a return approved but never sent | 841 | 70.2% (66.9% to 73.2%) | 702 | 86.8% (84.0% to 89.2%) | 73.7% (70.2% to 76.8%) |
| told a fact about a return approved but never sent (few) | 12 | 58.3% (27.3% to 84.6%) | 8 | 50.0% | 87.5% |
| 1 conversation | 141 | 70.2% (62.2% to 77.3%) | 126 | 85.7% (78.5% to 91.3%) | 78.6% (70.6% to 84.9%) |
| 2 or 3 conversations | 276 | 75.4% (70.0% to 80.1%) | 254 | 86.2% (81.4% to 90.2%) | 71.7% (65.8% to 77.6%) |
| 4 to 7 conversations | 256 | 68.8% (62.6% to 74.7%) | 210 | 87.6% (82.5% to 91.9%) | 78.6% (72.5% to 84.3%) |
| 8 or more conversations | 180 | 63.3% (55.6% to 70.8%) | 120 | 85.0% (77.5% to 90.8%) | 65.0% (55.8% to 73.3%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 68 | 8.8% (3.0% to 18.0%) | 39 | 66.7% (51.0% to 79.5%) | 87.2% (73.3% to 97.4%) | 141 | 1.4% (0.0% to 7.6%) |
| petite | 62 | 58.1% (45.5% to 71.0%) | 45 | 86.7% (73.8% to 95.6%) | 66.7% (51.1% to 80.0%) | 74 | 10.8% (4.1% to 20.0%) |
| tall | 55 | 63.6% (49.9% to 76.8%) | 36 | 83.3% (68.1% to 94.4%) | 72.2% (56.0% to 86.1%) | 47 | 2.1% (0.0% to 11.1%) |
| iphone_home | 47 | 78.7% (65.1% to 89.4%) | 42 | 88.1% (75.0% to 97.6%) | 95.2% (84.2% to 100.0%) | 65 | 1.5% (0.0% to 8.2%) |
| hates_assembly | 43 | 55.8% (41.1% to 69.8%) | 42 | 76.2% (61.5% to 88.1%) | 69.0% (54.0% to 83.3%) | 15 | 0.0% (0.0% to 20.4%) |
| hates_synthetics | 36 | 69.4% (52.8% to 82.9%) | 30 | 93.3% (78.7% to 100.0%) | 86.7% (70.3% to 96.7%) | 95 | 4.2% (1.0% to 10.4%) |
| android_home | 35 | 91.4% (77.6% to 100.0%) | 32 | 93.8% (79.8% to 100.0%) | 96.9% (84.3% to 100.0%) | 49 | 0.0% (0.0% to 7.3%) |
| wool_itch | 33 | 90.9% (76.4% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 58.3% (37.5% to 79.2%) | 70 | 1.4% (0.0% to 7.7%) |
| wide_feet | 32 | 100.0% (89.0% to 100.0%) | 25 | 92.0% (75.0% to 100.0%) | 64.0% (44.0% to 84.0%) | 41 | 9.8% (2.4% to 22.7%) |
| no_apps | 31 | 93.5% (79.3% to 100.0%) | 31 | 100.0% (89.0% to 100.0%) | 96.8% (83.8% to 100.0%) | 20 | 5.0% (0.0% to 23.6%) |
| tiny_counter (few) | 26 | 57.7% (38.5% to 76.9%) | 25 | 76.0% (56.6% to 92.0%) | 72.0% (52.4% to 88.0%) | 30 | 0.0% (0.0% to 11.3%) |
| sleeps_hot (few) | 24 | 95.8% (79.8% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 78.3% (58.1% to 91.3%) | 14 | 7.1% (0.0% to 31.5%) |
| vegan (few) | 23 | 95.7% (79.0% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 100.0% (80.6% to 100.0%) | 38 | 10.5% (2.6% to 24.1%) |
| low_sugar (few) | 22 | 86.4% (66.7% to 100.0%) | 17 | 100.0% (81.6% to 100.0%) | 64.7% (41.2% to 88.2%) | 19 | 0.0% (0.0% to 17.6%) |
| no_drilling (few) | 22 | 100.0% (85.1% to 100.0%) | 20 | 95.0% (76.4% to 100.0%) | 75.0% (53.1% to 90.0%) | 21 | 0.0% (0.0% to 15.5%) |
| between_sizes (few) | 21 | 71.4% (50.0% to 90.5%) | 18 | 83.3% (60.8% to 100.0%) | 72.2% (49.1% to 88.9%) | 69 | 13.0% (5.6% to 23.8%) |
| helps_parent (few) | 21 | 9.5% (0.0% to 28.9%) | 19 | 57.9% (36.3% to 79.0%) | 52.6% (31.6% to 73.7%) | 40 | 0.0% (0.0% to 9.6%) |
| partner_vetoes (few) | 21 | 38.1% (18.2% to 60.1%) | 13 | 92.3% (66.7% to 100.0%) | 69.2% (42.4% to 92.3%) | 54 | 0.0% (0.0% to 7.6%) |
| small_hands (few) | 21 | 81.0% (60.0% to 95.2%) | 20 | 90.0% (69.9% to 100.0%) | 65.0% (43.3% to 85.0%) | 9 | 0.0% |
| induction_hob (few) | 18 | 100.0% (82.4% to 100.0%) | 17 | 100.0% (81.6% to 100.0%) | 52.9% (29.4% to 76.5%) | 22 | 0.0% (0.0% to 15.5%) |
| fragrance_sensitive (few) | 15 | 100.0% (79.6% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 58.3% (31.9% to 83.3%) | 18 | 0.0% (0.0% to 18.4%) |
| no_outdoor_space (few) | 15 | 100.0% (79.6% to 100.0%) | 11 | 90.9% (62.3% to 100.0%) | 81.8% (52.3% to 100.0%) | 17 | 0.0% (0.0% to 18.4%) |
| no_plastic_food (few) | 15 | 100.0% (79.6% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| nickel_allergy (few) | 14 | 92.9% (68.5% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 41.7% (16.7% to 68.0%) | 10 | 0.0% (0.0% to 27.8%) |
| back_injury (few) | 13 | 92.3% (66.7% to 100.0%) | 12 | 83.3% (55.2% to 100.0%) | 58.3% (31.9% to 83.3%) | 19 | 10.5% (0.0% to 31.4%) |
| big_dog (few) | 12 | 83.3% (55.2% to 100.0%) | 11 | 72.7% (43.4% to 100.0%) | 54.5% (27.3% to 81.8%) | 13 | 0.0% (0.0% to 24.2%) |
| gluten_free (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 81.8% (52.3% to 100.0%) | 12 | 0.0% (0.0% to 24.2%) |
| one_event (few) | 12 | 16.7% (0.0% to 44.8%) | 12 | 75.0% (46.8% to 100.0%) | 41.7% (16.7% to 75.0%) | 24 | 0.0% (0.0% to 15.5%) |
| old_wiring (few) | 11 | 45.5% (18.2% to 72.7%) | 11 | 81.8% (52.3% to 100.0%) | 63.6% (35.4% to 90.9%) | 13 | 0.0% (0.0% to 22.8%) |
| picky_cat (few) | 11 | 54.5% (27.3% to 81.8%) | 10 | 70.0% (39.7% to 100.0%) | 80.0% (49.0% to 100.0%) | 16 | 12.5% (0.0% to 37.0%) |
| heavy_chewer (few) | 10 | 70.0% (39.7% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 50.0% (20.0% to 80.0%) | 17 | 5.9% (0.0% to 27.0%) |
| small_apartment (few) | 10 | 70.0% (39.7% to 100.0%) | 9 | 88.9% | 88.9% | 18 | 5.6% (0.0% to 25.8%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 5 | 0.0% |
| low_vision (few) | 8 | 75.0% | 7 | 71.4% | 42.9% | 14 | 0.0% (0.0% to 22.8%) |
| narrow_feet (few) | 8 | 75.0% | 8 | 87.5% | 50.0% | 22 | 0.0% (0.0% to 15.5%) |
| noise_sensitive (few) | 8 | 75.0% | 7 | 85.7% | 57.1% | 14 | 0.0% (0.0% to 21.5%) |
| mouthing_toddler (few) | 7 | 42.9% | 7 | 71.4% | 85.7% | 15 | 0.0% (0.0% to 21.5%) |
| big_head (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 7 | 42.9% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 10 | 0.0% (0.0% to 27.8%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 9 | 11.1% |
| wrist_injury (few) | 0 | - | 0 | - | - | 4 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 7,696 | 143 | 0.946 (0.926 to 0.962) | 56.6% (47.8% to 65.1%) | 1.0% (0.8% to 1.3%) |
| twins | 1,420 | 710 | 0.930 (0.917 to 0.943) | 72.7% (69.3% to 75.9%) | 3.1% (1.8% to 4.7%) |

### What the photos add

Everyday orders with a photo in view, 3,143: ranking score 0.760 (0.742 to 0.777) with photos, 0.770 (0.752 to 0.786) without, difference -0.009 (-0.015 to -0.004).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 526 | 88.6% (85.6% to 91.2%) | 88.6% (85.6% to 91.2%) | +0.0 (-0.9 to +0.9) |
| told by photo only | 154 | 77.3% (70.0% to 83.8%) | 59.1% (51.2% to 66.9%) | +18.2 (+11.3 to +25.3) |
| told in words and by photo | 30 | 93.3% (78.7% to 100.0%) | 93.3% (78.7% to 100.0%) | +0.0 (-13.1 to +13.1) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 191 | 153 | +0.00 (-0.11 to +0.11) | +0.02 (-0.07 to +0.12) | -0.03 (-0.12 to +0.07) |
| twins, over or somebody else's, against all others | 191 | 519 | -0.09 (-0.18 to +0.01) | -0.05 (-0.12 to +0.03) | -0.09 (-0.16 to -0.02) |
| twins, over | 97 | 153 | -0.03 (-0.17 to +0.10) | +0.06 (-0.05 to +0.16) | -0.03 (-0.13 to +0.06) |
| twins, somebody else's | 94 | 153 | +0.04 (-0.10 to +0.18) | -0.02 (-0.13 to +0.10) | -0.03 (-0.15 to +0.09) |
| twins, no problem with this product | 366 | 153 | +0.13 (+0.03 to +0.24) | +0.11 (+0.02 to +0.19) | +0.09 (+0.01 to +0.18) |
| everyday, any | 620 | 6729 | +0.08 (+0.02 to +0.15) | +0.05 (-0.00 to +0.10) | +0.05 (-0.00 to +0.10) |
| everyday, over | 24 | 6729 | +0.11 (-0.16 to +0.38) | +0.20 (+0.01 to +0.42) | +0.15 (-0.01 to +0.34) |
| everyday, no problem with this product | 599 | 6729 | +0.08 (+0.02 to +0.15) | +0.04 (-0.00 to +0.10) | +0.05 (+0.00 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 9,529 | 0 | 0 | 66,537,272 | 5,281 | 41,510 | 0.64 |
| test | tables | 9,528 | 0 | 0 | 39,797,477 | 3,290 | 25,240 | 0.48 |
| test | no_photos | 3,716 | 0 | 0 | 33,926,946 | 7,854 | 39,870 | 0.58 |
| past | messy | 4,929 | 0 | 0 | 20,809,191 | 3,164 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KGQBVNCNXGW | Women's Button-Front Knit Top, 3/4 Sleeve | 14% | 21% | 46% | 25% | 49% | no |
| Twins: told by photo only | K7V2KNSEPJF | Reversible Belt with Metal Buckle | 13% | 13% | 31% | 15% | 34% | no |
| Twins: told something that is no problem with this product | KZMWHS67HMC | Women's Tall Bootcut Jeans | 26% | 23% | 20% | 22% | 10% | no |
| Twins: told only old news or somebody else's problem | KCYRKDWVQAG | Cast Iron Skillet, 12 in | 10% | 8% | 15% | 9% | 4% | no |
| Twins: told nothing on the subject | KSGHKRY7AMZ | Ergonomic Mesh Office Chair with Headrest | 13% | 12% | 15% | 12% | 9% | no |
| Everyday: runs into something told in words | KJF5GXE4EB6 | Vegan Leather Lace-Up Boots | 29% | 30% | 39% | 30% | 53% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 28% | 31% | yes |
| Everyday: runs into something never told | K9QRFSH2DDE | Women's Snap-Front House Dress | 29% | 23% | 27% | 22% | 47% | yes |
| Everyday: a false lead | KSJC5Y5BP28 | Men's Corduroy Overshirt | 33% | 25% | 13% | 23% | 67% | yes |
| Everyday: runs into nothing and came back | KP9668N9H6A | Over-Ear Noise Cancelling Headphones, Series 2 | 14% | 15% | 20% | 15% | 17% | yes |
| Everyday: runs into nothing and was kept | KETKWGYR4F4 | Picture Frames, 8 x 10 in, 6-Pack | 9% | 10% | 11% | 10% | 17% | no |
| All test orders: the customer told a fact while being denied a return | KBW3CM79J4V | World Spice Collection, 20 Jars | 5% | 3% | 26% | 4% | 2% | no |
