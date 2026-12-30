# Report: live-test

> **PROVISIONAL: 6,620 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 3,378 of 9,410 past orders.**

Made 2026-12-30 14:36 UTC from 6,620 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.080 (-0.089 to -0.071), n = 5,636 of 2,879 customers<br>What M1 can show is limited: 108 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.010 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.079 (-0.088 to -0.070), n = 5,636 of 2,879 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.000 (-0.002 to +0.001), n = 5,636 of 2,879 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.000 (-0.007 to +0.006). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.030 to -0.018), n = 5,636 of 2,879 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.3% (83.7% to 90.6%), n = 395<br>Google minus GBM, hard twins: right twins +9.1 (+4.4 to +13.9) points, n = 395<br>Hard pairs whose other customer told of something harmless here, 257: Google 84.4% (79.5% to 88.4%), GBM 76.6% (71.1% to 81.7%).<br>Hard pairs whose other customer told of something over, and said so, 70: Google 97.1% (90.2% to 100.0%), GBM 81.4% (70.8% to 90.0%).<br>Of these, an agent answered that it does not stand in the way, 40: Google 95.0% (83.5% to 100.0%), GBM 75.0% (59.8% to 87.5%).<br>Of these, an agent did not answer that it does not stand in the way, 30: Google 100.0% (88.6% to 100.0%), GBM 90.0% (74.4% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 68: Google 88.2% (78.5% to 95.6%), GBM 80.9% (70.0% to 89.7%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.0 to 3.8) points, n = 5,636 of 2,879 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.0 to +3.8) points, n = 5,636 of 2,879 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.7% (66.9% to 88.5%), n = 61<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 67.2% (54.1% to 78.7%), n = 61<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +11.5 (+2.2 to +21.3) points, n = 61<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 61 pairs: 78.7% (66.9% to 88.5%) with photos, 67.2% (54.1% to 78.7%) without. The photos move Google from the wrong customer to the right one in 8 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 37 pairs remain without the 24 in which a customer's words describe another view than the picture: 75.7% (59.5% to 89.2%) with photos, 64.9% (48.6% to 81.1%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>All 70 hard pairs told by photo only: 81.4% (70.8% to 90.0%) with photos, 70.0% (58.5% to 80.0%) without. The photos move Google from the wrong customer to the right one in 9 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 56.4% (44.8% to 67.4%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.011 (-0.151 to 0.133), n = 97 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.002 to +0.003), n = 5,636 of 2,879 customers<br>The gain is too small to matter. |

## Everyday orders: 5,636, of 2,879 customers

Orders of one customer are alike, so they tell as much as 4,097 independent orders would about the true odds, and as 5,287 about what came back.

14.0% (13.1% to 15.0%) came back. Saying that of every order would give a log loss of 0.406 (0.389 to 0.423).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.826 (0.815 to 0.836) | 0.745 (0.729 to 0.763) | 0.357 (0.342 to 0.373) | 0.4 (0.3 to 0.8) | +0.3 (+0.0 to +0.7) |
| GBM | 0.836 (0.826 to 0.846) | 0.750 (0.733 to 0.767) | 0.355 (0.339 to 0.371) | 0.4 (0.3 to 0.8) | +0.2 (-0.1 to +0.5) |
| Google | 0.756 (0.743 to 0.770) | 0.724 (0.705 to 0.742) | 0.375 (0.360 to 0.391) | 3.4 (3.0 to 3.8) | +3.4 (+3.0 to +3.8) |
| GBM + Google | 0.836 (0.825 to 0.845) | 0.750 (0.733 to 0.768) | 0.356 (0.340 to 0.372) | 1.1 (0.8 to 1.4) | -0.6 (-1.0 to -0.3) |
| GBM, same formula without Google | 0.836 (0.826 to 0.846) | 0.750 (0.733 to 0.767) | 0.356 (0.340 to 0.372) | 1.1 (0.8 to 1.4) | -0.8 (-1.1 to -0.5) |
| GBM, tables only | 0.835 (0.825 to 0.845) | 0.747 (0.730 to 0.765) | 0.357 (0.341 to 0.372) | 0.4 (0.3 to 0.8) | +0.3 (-0.0 to +0.6) |
| GBM told the facts by hand | 0.838 (0.827 to 0.847) | 0.754 (0.737 to 0.771) | 0.353 (0.337 to 0.368) | 0.4 (0.3 to 0.8) | +0.2 (-0.1 to +0.5) |
| Google, tables only | 0.781 (0.768 to 0.793) | 0.727 (0.710 to 0.746) | 0.366 (0.350 to 0.382) | 1.2 (0.9 to 1.6) | +1.1 (+0.8 to +1.5) |
| Average of GBM and Google | 0.812 (0.801 to 0.824) | 0.741 (0.724 to 0.759) | 0.360 (0.345 to 0.375) | 1.8 (1.5 to 2.1) | +1.8 (+1.5 to +2.1) |
| The product's past return rate | 0.765 (0.752 to 0.779) | 0.722 (0.704 to 0.740) | 0.367 (0.351 to 0.384) | 0.2 (0.2 to 0.7) | +0.1 (-0.3 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.812 (0.795 to 0.828) | 0.316 (0.299 to 0.333) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.014 to -0.007) | -0.005 (-0.008 to -0.001) | +0.002 (+0.000 to +0.004) |
| Regression minus Google | +0.069 (+0.060 to +0.079) | +0.022 (+0.012 to +0.032) | -0.018 (-0.024 to -0.012) |
| Regression minus GBM + Google | -0.010 (-0.014 to -0.006) | -0.005 (-0.009 to -0.001) | +0.001 (-0.001 to +0.003) |
| GBM minus Google | +0.080 (+0.071 to +0.089) | +0.026 (+0.017 to +0.036) | -0.020 (-0.025 to -0.015) |
| GBM minus GBM + Google | +0.000 (-0.001 to +0.002) | -0.000 (-0.002 to +0.001) | -0.001 (-0.002 to +0.001) |
| Google minus GBM + Google | -0.079 (-0.088 to -0.071) | -0.027 (-0.035 to -0.018) | +0.019 (+0.014 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.5% (14.6% to 16.4%) | 27.8% (26.7% to 29.0%) | 46.2% (44.9% to 47.5%) |
| GBM | 16.1% (15.2% to 17.0%) | 28.5% (27.4% to 29.7%) | 47.1% (46.0% to 48.5%) |
| Google | 14.2% (13.3% to 15.2%) | 26.2% (24.9% to 27.4%) | 43.6% (42.3% to 45.0%) |
| GBM + Google | 16.2% (15.2% to 17.1%) | 28.4% (27.4% to 29.7%) | 47.1% (46.0% to 48.5%) |
| GBM, same formula without Google | 16.1% (15.2% to 17.0%) | 28.5% (27.4% to 29.7%) | 47.1% (46.0% to 48.5%) |
| GBM, tables only | 16.0% (15.0% to 16.8%) | 28.1% (26.9% to 29.2%) | 46.9% (45.5% to 48.0%) |
| GBM told the facts by hand | 16.8% (15.8% to 17.7%) | 28.8% (27.7% to 30.0%) | 47.5% (46.2% to 48.8%) |
| Google, tables only | 15.3% (14.2% to 16.1%) | 26.4% (25.2% to 27.6%) | 44.6% (43.2% to 45.8%) |
| Average of GBM and Google | 16.1% (15.0% to 16.9%) | 27.3% (26.2% to 28.5%) | 46.2% (44.9% to 47.5%) |
| The product's past return rate | 13.1% (12.2% to 14.1%) | 23.8% (22.8% to 25.1%) | 42.7% (41.4% to 44.2%) |
| True odds (the ceiling) | 25.0% (24.4% to 25.6%) | 39.1% (38.3% to 40.0%) | 56.6% (55.8% to 57.5%) |

## Twin orders: 984, of 984 customers

26.4% (23.9% to 29.1%) came back. Saying that of every order would give a log loss of 0.577 (0.551 to 0.605).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.522 (0.480 to 0.561) | 0.621 (0.584 to 0.659) | 0.599 (0.555 to 0.646) | 8.6 (7.9 to 9.3) | -8.6 (-9.2 to -7.8) |
| GBM | 0.661 (0.628 to 0.691) | 0.664 (0.629 to 0.702) | 0.566 (0.525 to 0.608) | 6.9 (6.2 to 7.6) | -6.9 (-7.6 to -6.2) |
| Google | 0.636 (0.601 to 0.669) | 0.669 (0.633 to 0.704) | 0.613 (0.579 to 0.650) | 9.4 (8.4 to 10.9) | +9.3 (+7.8 to +10.7) |
| GBM + Google | 0.719 (0.689 to 0.746) | 0.686 (0.650 to 0.722) | 0.553 (0.515 to 0.594) | 6.7 (6.1 to 7.4) | -6.7 (-7.4 to -6.1) |
| GBM, same formula without Google | 0.661 (0.628 to 0.691) | 0.664 (0.629 to 0.702) | 0.574 (0.531 to 0.618) | 8.5 (7.8 to 9.1) | -8.5 (-9.1 to -7.8) |
| GBM, tables only | 0.525 (0.484 to 0.564) | 0.616 (0.580 to 0.653) | 0.603 (0.557 to 0.650) | 9.0 (8.3 to 9.7) | -9.0 (-9.6 to -8.3) |
| GBM told the facts by hand | 0.792 (0.769 to 0.813) | 0.713 (0.679 to 0.749) | 0.523 (0.491 to 0.558) | 1.7 (1.2 to 2.5) | -1.7 (-2.4 to -1.0) |
| Google, tables only | 0.519 (0.474 to 0.560) | 0.620 (0.582 to 0.659) | 0.598 (0.554 to 0.643) | 7.1 (6.4 to 8.0) | -6.5 (-7.3 to -5.7) |
| Average of GBM and Google | 0.689 (0.657 to 0.718) | 0.685 (0.649 to 0.719) | 0.539 (0.508 to 0.571) | 2.9 (2.4 to 3.9) | +1.2 (+0.3 to +2.1) |
| The product's past return rate | 0.480 (0.436 to 0.521) | 0.600 (0.562 to 0.635) | 0.607 (0.562 to 0.653) | 8.8 (8.2 to 9.6) | -8.8 (-9.6 to -8.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.781 (0.748 to 0.813) | 0.477 (0.444 to 0.512) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.139 (-0.161 to -0.120) | -0.044 (-0.059 to -0.027) | +0.033 (+0.024 to +0.042) |
| Regression minus Google | -0.115 (-0.160 to -0.070) | -0.049 (-0.087 to -0.010) | -0.014 (-0.059 to +0.031) |
| Regression minus GBM + Google | -0.197 (-0.224 to -0.174) | -0.065 (-0.086 to -0.045) | +0.046 (+0.035 to +0.057) |
| GBM minus Google | +0.024 (-0.012 to +0.063) | -0.005 (-0.038 to +0.028) | -0.047 (-0.087 to -0.007) |
| GBM minus GBM + Google | -0.058 (-0.066 to -0.051) | -0.021 (-0.029 to -0.015) | +0.013 (+0.009 to +0.017) |
| Google minus GBM + Google | -0.082 (-0.115 to -0.050) | -0.016 (-0.045 to +0.013) | +0.060 (+0.022 to +0.097) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.9% (8.0% to 10.4%) | 17.6% (16.0% to 19.2%) | 30.1% (28.3% to 32.0%) |
| GBM | 10.2% (9.1% to 11.2%) | 20.5% (19.0% to 21.9%) | 35.1% (33.1% to 36.8%) |
| Google | 7.9% (6.9% to 8.9%) | 17.0% (15.5% to 18.3%) | 31.3% (29.3% to 33.0%) |
| GBM + Google | 11.3% (10.2% to 12.3%) | 20.8% (19.5% to 22.2%) | 36.8% (35.1% to 38.4%) |
| GBM, same formula without Google | 10.2% (9.1% to 11.2%) | 20.5% (19.0% to 21.9%) | 35.1% (33.1% to 36.8%) |
| GBM, tables only | 9.4% (8.2% to 10.4%) | 17.2% (15.5% to 18.9%) | 30.4% (28.4% to 32.3%) |
| GBM told the facts by hand | 11.6% (10.7% to 12.6%) | 22.3% (21.1% to 23.6%) | 39.1% (37.5% to 40.8%) |
| Google, tables only | 8.6% (7.1% to 9.7%) | 16.9% (15.5% to 18.6%) | 31.5% (29.7% to 33.5%) |
| Average of GBM and Google | 11.4% (10.3% to 12.3%) | 19.5% (18.0% to 20.9%) | 34.0% (32.0% to 35.6%) |
| The product's past return rate | 8.6% (8.0% to 9.5%) | 16.3% (15.2% to 17.3%) | 29.6% (28.0% to 31.1%) |
| True odds (the ceiling) | 14.5% (14.0% to 15.1%) | 26.4% (25.5% to 27.3%) | 45.8% (44.5% to 47.0%) |

## Twins: 492 pairs, 395 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 395 | All pairs, 492 | The other customer told something that is no problem with this product, 257 | The other customer told only of something that is over, and said so, 70 | The other customer told only of somebody else's problem, 68 | The other customer told nothing on the subject, 97 |
|---|---|---|---|---|---|---|
| Regression | 52.1% (47.2% to 57.2%) | 49.0% (44.6% to 53.4%) | 52.1% (46.1% to 58.2%) | 54.3% (42.7% to 65.7%) | 50.0% (36.8% to 61.8%) | 36.1% (25.8% to 46.0%) |
| GBM | 78.2% (73.9% to 82.3%) | 73.0% (68.9% to 77.0%) | 76.6% (71.1% to 81.7%) | 81.4% (70.8% to 90.0%) | 80.9% (70.0% to 89.7%) | 51.5% (41.7% to 61.9%) |
| Google | 87.3% (83.7% to 90.6%) | 86.0% (82.6% to 89.0%) | 84.4% (79.5% to 88.4%) | 97.1% (90.2% to 100.0%) | 88.2% (78.5% to 95.6%) | 80.4% (71.4% to 87.6%) |
| GBM + Google | 86.1% (82.3% to 89.6%) | 83.5% (80.0% to 86.8%) | 84.0% (79.1% to 88.3%) | 88.6% (79.0% to 95.7%) | 91.2% (82.1% to 97.1%) | 73.2% (63.6% to 81.4%) |
| GBM, same formula without Google | 78.2% (73.9% to 82.3%) | 73.0% (68.9% to 77.0%) | 76.6% (71.1% to 81.7%) | 81.4% (70.8% to 90.0%) | 80.9% (70.0% to 89.7%) | 51.5% (41.7% to 61.9%) |
| GBM, tables only | 54.4% (49.5% to 59.3%) | 50.2% (45.7% to 54.7%) | 51.7% (45.5% to 58.0%) | 60.0% (48.3% to 72.9%) | 58.8% (47.0% to 70.6%) | 33.0% (23.7% to 42.8%) |
| GBM told the facts by hand | 94.2% (91.4% to 96.5%) | 93.5% (91.0% to 95.5%) | 97.7% (95.0% to 99.2%) | 77.1% (66.0% to 87.1%) | 98.5% (92.1% to 100.0%) | 90.7% (83.3% to 95.9%) |
| Google, tables only | 56.7% (51.8% to 61.5%) | 52.4% (48.0% to 56.9%) | 51.7% (45.7% to 58.0%) | 68.6% (57.0% to 78.6%) | 63.2% (51.4% to 75.0%) | 35.0% (25.8% to 45.4%) |
| Average of GBM and Google | 88.9% (85.4% to 91.9%) | 86.4% (83.1% to 89.2%) | 86.4% (81.7% to 90.0%) | 95.7% (88.1% to 100.0%) | 91.2% (82.1% to 97.1%) | 76.3% (66.9% to 84.5%) |
| The product's past return rate | 50.0% (45.1% to 54.9%) | 50.0% (45.6% to 54.4%) | 50.0% (43.9% to 56.1%) | 50.0% (38.6% to 61.4%) | 50.0% (38.4% to 61.6%) | 50.0% (40.2% to 59.8%) |
| True odds (the ceiling) | 97.5% (95.4% to 98.7%) | 97.8% (96.0% to 99.0%) | 98.0% (95.5% to 99.6%) | 98.6% (92.3% to 100.0%) | 94.1% (85.8% to 98.5%) | 99.0% (94.4% to 100.0%) |
| Google, no photos | 85.1% (81.2% to 88.6%) | 82.3% (78.7% to 85.6%) | 81.3% (76.1% to 85.6%) | 95.7% (88.1% to 100.0%) | 88.2% (78.5% to 95.6%) | 71.1% (61.5% to 80.4%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (45.2% to 55.0%) | 50.2% (45.8% to 54.6%) |
| More returns refused | 49.9% (45.0% to 54.8%) | 50.0% (45.6% to 54.4%) |
| More text by the customer | 51.5% (46.6% to 56.6%) | 51.1% (46.7% to 55.5%) |
| More conversations | 50.6% (45.7% to 55.5%) | 49.5% (45.1% to 53.9%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 108 | 0.71 (0.56 to 0.81) | 0.72 (0.58 to 0.82) | 0.42 (0.23 to 0.58) | 0.73 (0.60 to 0.83) |
| Runs into something told in words only | 92 | 0.71 (0.56 to 0.81) | 0.72 (0.57 to 0.82) | 0.37 (0.15 to 0.56) | 0.72 (0.56 to 0.83) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 15 | 0.59 (0.04 to 0.89) | 0.65 (0.16 to 0.91) | 0.61 (0.11 to 0.92) | 0.71 (0.28 to 0.95) |
| Runs into something never told | 141 | 0.71 (0.61 to 0.79) | 0.73 (0.62 to 0.80) | 0.69 (0.59 to 0.78) | 0.73 (0.63 to 0.81) |
| Runs into nothing | 5,387 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 466 | 0.84 (0.80 to 0.87) | 0.84 (0.80 to 0.87) | 0.73 (0.67 to 0.77) | 0.84 (0.80 to 0.87) |
| Last contact by email | 2,006 | 0.83 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 1,385 | 0.81 (0.78 to 0.83) | 0.82 (0.80 to 0.84) | 0.74 (0.71 to 0.77) | 0.82 (0.80 to 0.84) |
| Last contact by phone | 2,245 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.74 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 966 | 0.78 (0.76 to 0.81) | 0.80 (0.77 to 0.82) | 0.75 (0.72 to 0.78) | 0.80 (0.77 to 0.82) |
| 2 or 3 conversations | 1,530 | 0.82 (0.80 to 0.84) | 0.82 (0.80 to 0.84) | 0.75 (0.73 to 0.78) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 1,601 | 0.82 (0.80 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.73 to 0.78) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 1,539 | 0.86 (0.85 to 0.88) | 0.87 (0.85 to 0.89) | 0.77 (0.75 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,118 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.74 (0.71 to 0.77) | 0.85 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 25 | 0.67 (0.27 to 0.86) | 0.72 (0.33 to 0.90) | 0.54 (-0.00 to 0.82) | 0.72 (0.33 to 0.90) |
| Never denied a return | 4,518 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.75 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,176 | 0.83 (0.81 to 0.85) | 0.85 (0.82 to 0.86) | 0.77 (0.74 to 0.80) | 0.85 (0.82 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 9 | 0.62 | 0.63 | 0.85 | 0.63 |
| No approved return left unsent | 4,460 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 716 | 0.76 (0.72 to 0.79) | 0.76 (0.73 to 0.80) | 0.70 (0.66 to 0.74) | 0.76 (0.73 to 0.79) |
| Customer for a year or more | 4,920 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 333 | 0.71 (0.64 to 0.76) | 0.75 (0.69 to 0.80) | 0.61 (0.54 to 0.68) | 0.74 (0.68 to 0.80) |
| On sale for 3 months or more | 5,303 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 3,472 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 2,164 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 450 | 76.7% (72.5% to 80.6%) | 368 | 88.3% (84.6% to 91.3%) | 81.2% (77.0% to 85.0%) |
| told by photo only | 104 | 42.3% (32.7% to 52.9%) | 103 | 76.7% (67.7% to 84.5%) | 42.7% (33.6% to 52.4%) |
| told in words and by photo | 35 | 80.0% (64.0% to 91.7%) | 21 | 90.5% (71.1% to 100.0%) | 76.2% (54.9% to 95.2%) |
| never told | 136 | 2.9% (0.7% to 7.3%) | 0 | - | - |
| told less than 3 months ago | 47 | 68.1% (53.2% to 81.2%) | 23 | 100.0% (85.7% to 100.0%) | 82.6% (62.9% to 95.7%) |
| told 3 to 12 months ago | 132 | 75.0% (66.8% to 82.4%) | 111 | 88.3% (81.0% to 93.7%) | 69.4% (60.3% to 77.5%) |
| told 1 to 2 years ago | 136 | 69.8% (61.7% to 77.2%) | 116 | 85.3% (77.8% to 91.4%) | 80.2% (72.0% to 87.1%) |
| told more than 2 years ago | 274 | 69.7% (64.0% to 75.4%) | 242 | 83.9% (78.7% to 88.0%) | 70.2% (64.0% to 76.0%) |
| told by email | 237 | 69.6% (63.3% to 75.5%) | 209 | 83.7% (78.1% to 88.5%) | 68.4% (61.8% to 74.7%) |
| told by chat | 167 | 66.5% (58.9% to 73.4%) | 131 | 85.5% (78.5% to 91.6%) | 69.5% (61.1% to 77.1%) |
| told by phone | 185 | 76.2% (69.6% to 82.1%) | 152 | 89.5% (83.5% to 94.1%) | 82.2% (75.4% to 88.2%) |
| told no fact while being denied a return | 562 | 70.6% (66.7% to 74.4%) | 468 | 86.5% (83.2% to 89.5%) | 72.7% (68.4% to 76.7%) |
| told a fact while being denied a return (few) | 27 | 74.1% (55.3% to 88.9%) | 24 | 75.0% (54.2% to 91.7%) | 79.2% (59.5% to 91.7%) |
| told no fact about a return approved but never sent | 581 | 70.9% (67.1% to 74.6%) | 488 | 86.1% (82.7% to 88.9%) | 73.0% (68.8% to 76.8%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 99 | 70.7% (60.6% to 79.8%) | 87 | 87.4% (78.8% to 94.2%) | 75.9% (65.9% to 83.9%) |
| 2 or 3 conversations | 194 | 74.2% (67.6% to 79.9%) | 178 | 84.3% (78.2% to 89.3%) | 70.8% (63.7% to 77.5%) |
| 4 to 7 conversations | 176 | 70.5% (63.3% to 77.2%) | 145 | 86.9% (80.4% to 92.4%) | 80.0% (72.8% to 86.2%) |
| 8 or more conversations | 120 | 65.8% (56.8% to 74.2%) | 82 | 86.6% (77.5% to 93.9%) | 62.2% (51.4% to 73.2%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 48 | 8.3% (2.1% to 19.6%) | 30 | 63.3% (45.5% to 80.0%) | 83.3% (66.4% to 96.7%) | 91 | 1.1% (0.0% to 6.0%) |
| petite | 45 | 64.4% (49.7% to 79.2%) | 34 | 85.3% (69.9% to 97.1%) | 64.7% (47.1% to 82.3%) | 53 | 11.3% (3.6% to 22.7%) |
| tall | 43 | 65.1% (48.8% to 79.5%) | 30 | 80.0% (62.7% to 93.3%) | 66.7% (48.8% to 83.3%) | 30 | 0.0% (0.0% to 12.1%) |
| iphone_home | 34 | 73.5% (56.9% to 88.2%) | 32 | 93.8% (79.8% to 100.0%) | 96.9% (84.3% to 100.0%) | 46 | 0.0% (0.0% to 7.7%) |
| no_apps (few) | 26 | 92.3% (75.9% to 100.0%) | 26 | 100.0% (87.1% to 100.0%) | 96.2% (81.1% to 100.0%) | 13 | 7.7% (0.0% to 33.3%) |
| hates_assembly (few) | 25 | 48.0% (28.0% to 68.0%) | 24 | 70.8% (50.8% to 87.5%) | 58.3% (37.5% to 75.5%) | 9 | 0.0% |
| hates_synthetics (few) | 25 | 72.0% (52.1% to 88.0%) | 20 | 95.0% (76.4% to 100.0%) | 90.0% (69.9% to 100.0%) | 69 | 2.9% (0.0% to 10.0%) |
| wide_feet (few) | 24 | 100.0% (86.2% to 100.0%) | 20 | 90.0% (69.9% to 100.0%) | 70.0% (48.1% to 90.0%) | 28 | 7.1% (0.0% to 22.8%) |
| android_home (few) | 23 | 91.3% (73.2% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 37 | 0.0% (0.0% to 9.4%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 19 | 0.0% (0.0% to 16.8%) |
| wool_itch (few) | 19 | 100.0% (83.2% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 49 | 0.0% (0.0% to 7.6%) |
| low_sugar (few) | 17 | 88.2% (65.7% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 58.3% (31.9% to 83.3%) | 13 | 0.0% (0.0% to 24.2%) |
| tiny_counter (few) | 16 | 75.0% (50.0% to 93.8%) | 16 | 81.2% (57.0% to 100.0%) | 62.5% (37.5% to 87.5%) | 20 | 0.0% (0.0% to 16.1%) |
| vegan (few) | 16 | 100.0% (80.6% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 100.0% (74.1% to 100.0%) | 25 | 12.0% (0.0% to 30.0%) |
| sleeps_hot (few) | 15 | 100.0% (79.6% to 100.0%) | 14 | 100.0% (78.5% to 100.0%) | 78.6% (52.4% to 100.0%) | 11 | 9.1% (0.0% to 37.7%) |
| helps_parent (few) | 14 | 7.1% (0.0% to 31.5%) | 12 | 58.3% (31.9% to 83.3%) | 50.0% (25.0% to 83.3%) | 28 | 0.0% (0.0% to 13.3%) |
| between_sizes (few) | 13 | 61.5% (30.8% to 84.6%) | 11 | 81.8% (52.3% to 100.0%) | 63.6% (35.4% to 90.9%) | 49 | 14.3% (6.0% to 26.7%) |
| no_outdoor_space (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 88.9% | 77.8% | 11 | 0.0% (0.0% to 25.9%) |
| partner_vetoes (few) | 13 | 53.8% (23.1% to 84.6%) | 7 | 100.0% | 71.4% | 42 | 0.0% (0.0% to 9.2%) |
| small_hands (few) | 13 | 76.9% (49.7% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 53.8% (23.1% to 76.9%) | 6 | 0.0% |
| induction_hob (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 63.6% (35.4% to 90.9%) | 16 | 0.0% (0.0% to 20.4%) |
| nickel_allergy (few) | 12 | 91.7% (64.6% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 50.0% (20.0% to 80.0%) | 10 | 0.0% (0.0% to 27.8%) |
| fragrance_sensitive (few) | 10 | 100.0% (72.2% to 100.0%) | 8 | 100.0% | 62.5% | 14 | 0.0% (0.0% to 22.8%) |
| no_plastic_food (few) | 10 | 100.0% (72.2% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 8 | 0.0% |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 10 | 0.0% (0.0% to 27.8%) |
| one_event (few) | 9 | 11.1% | 9 | 88.9% | 44.4% | 19 | 0.0% (0.0% to 19.4%) |
| back_injury (few) | 8 | 87.5% | 7 | 71.4% | 57.1% | 11 | 9.1% (0.0% to 37.7%) |
| gluten_free (few) | 8 | 100.0% | 7 | 100.0% | 85.7% | 10 | 0.0% (0.0% to 27.8%) |
| picky_cat (few) | 8 | 50.0% | 8 | 75.0% | 75.0% | 10 | 20.0% |
| heavy_chewer (few) | 7 | 71.4% | 7 | 100.0% | 57.1% | 11 | 9.1% (0.0% to 37.7%) |
| weak_wifi (few) | 7 | 85.7% | 7 | 71.4% | 71.4% | 4 | 0.0% |
| low_vision (few) | 6 | 66.7% | 5 | 60.0% | 60.0% | 11 | 0.0% (0.0% to 25.9%) |
| old_wiring (few) | 6 | 33.3% | 6 | 66.7% | 66.7% | 7 | 0.0% |
| mouthing_toddler (few) | 5 | 20.0% | 5 | 80.0% | 80.0% | 11 | 0.0% (0.0% to 25.9%) |
| narrow_feet (few) | 5 | 80.0% | 5 | 80.0% | 20.0% | 18 | 0.0% (0.0% to 18.4%) |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 13 | 7.7% (0.0% to 33.3%) |
| noise_sensitive (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 12 | 0.0% (0.0% to 24.2%) |
| big_head (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 5 | 20.0% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 5 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 6 | 16.7% |
| wrist_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 5,355 | 97 | 0.953 (0.934 to 0.970) | 60.8% (50.0% to 71.1%) | 1.0% (0.8% to 1.3%) |
| twins | 984 | 492 | 0.926 (0.908 to 0.942) | 72.8% (68.7% to 76.6%) | 3.2% (1.8% to 5.2%) |

### What the photos add

Everyday orders with a photo in view, 2,164: ranking score 0.770 (0.749 to 0.789) with photos, 0.776 (0.756 to 0.796) without, difference -0.007 (-0.013 to -0.000).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 368 | 88.3% (84.6% to 91.3%) | 88.3% (84.6% to 91.3%) | +0.0 (-1.3 to +1.3) |
| told by photo only | 103 | 76.7% (67.7% to 85.4%) | 59.2% (49.5% to 68.9%) | +17.5 (+9.1 to +26.2) |
| told in words and by photo (few) | 21 | 90.5% (71.1% to 100.0%) | 90.5% (71.1% to 100.0%) | +0.0 (-17.4 to +17.4) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 138 | 97 | -0.01 (-0.15 to +0.14) | +0.04 (-0.07 to +0.15) | -0.01 (-0.12 to +0.11) |
| twins, over or somebody else's, against all others | 138 | 354 | -0.13 (-0.25 to +0.00) | -0.04 (-0.14 to +0.05) | -0.08 (-0.17 to +0.02) |
| twins, over | 70 | 97 | -0.11 (-0.26 to +0.04) | +0.04 (-0.07 to +0.17) | -0.04 (-0.15 to +0.09) |
| twins, somebody else's | 68 | 97 | +0.10 (-0.07 to +0.27) | +0.04 (-0.10 to +0.17) | +0.02 (-0.11 to +0.17) |
| twins, no problem with this product | 257 | 97 | +0.16 (+0.02 to +0.29) | +0.11 (+0.00 to +0.22) | +0.10 (-0.01 to +0.20) |
| everyday, any | 434 | 4688 | +0.09 (+0.02 to +0.16) | +0.03 (-0.02 to +0.09) | +0.03 (-0.03 to +0.10) |
| everyday, over | 15 | 4688 | -0.05 (-0.35 to +0.32) | +0.13 (-0.09 to +0.40) | +0.07 (-0.15 to +0.33) |
| everyday, no problem with this product | 421 | 4688 | +0.09 (+0.02 to +0.17) | +0.03 (-0.03 to +0.09) | +0.03 (-0.03 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 6,620 | 0 | 0 | 45,914,452 | 5,246 | 41,484 | 0.64 |
| test | tables | 6,624 | 0 | 0 | 27,581,828 | 3,279 | 24,889 | 0.48 |
| test | no_photos | 2,552 | 0 | 0 | 23,120,025 | 7,744 | 39,844 | 0.58 |
| past | messy | 3,378 | 0 | 0 | 14,290,880 | 3,180 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KJ5EKSRSS2H | Smartphone, 6.6 in, 256 GB, Unlocked, 2026 Model | 20% | 37% | 49% | 37% | 52% | yes |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 21% | 26% | no |
| Twins: told something that is no problem with this product | KAKKECJCJTJ | Women's Petite Straight Jeans | 23% | 22% | 21% | 20% | 16% | no |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 16% | 26% | no |
| Twins: told nothing on the subject | KAE85DXY9R6 | Learning Thermostat, Color Display | 17% | 17% | 16% | 16% | 10% | no |
| Everyday: runs into something told in words | K93GKA725SR | Women's Cotton Leggings, 2-Pack | 43% | 47% | 42% | 41% | 71% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 26% | 31% | yes |
| Everyday: runs into something never told | KKQC7228WK5 | Action Camera, 4K60, Waterproof | 19% | 21% | 27% | 20% | 64% | no |
| Everyday: a false lead | KSJC5Y5BP28 | Men's Corduroy Overshirt | 33% | 25% | 13% | 22% | 67% | yes |
| Everyday: runs into nothing and came back | KR2EB58AVHX | Over-Ear Noise Cancelling Headphones | 15% | 15% | 20% | 14% | 20% | yes |
| Everyday: runs into nothing and was kept | KTTFDGSJ9X3 | Robot Vacuum V2 with Room Mapping | 14% | 11% | 11% | 11% | 10% | no |
| All test orders: the customer told a fact while being denied a return | KP7K9TY22FN | Giant Breed Orthopedic Bed, 54 in | 18% | 23% | 21% | 23% | 28% | no |
