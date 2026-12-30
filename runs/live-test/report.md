# Report: live-test

> **PROVISIONAL: 6,307 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 3,201 of 9,410 past orders.**

Made 2026-12-30 12:31 UTC from 6,307 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.080 (-0.089 to -0.071), n = 5,367 of 2,800 customers<br>What M1 can show is limited: 103 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.010 to 0.018) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.080 (-0.089 to -0.070), n = 5,367 of 2,800 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.003 (-0.004 to -0.001), n = 5,367 of 2,800 customers<br>With doubt about the formula's weights: -0.003 (-0.011 to +0.005). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.030 to -0.018), n = 5,367 of 2,800 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.1% (83.3% to 90.2%), n = 379<br>Google minus GBM, hard twins: right twins +9.2 (+4.4 to +14.2) points, n = 379<br>Hard pairs whose other customer told of something harmless here, 245: Google 84.1% (79.0% to 88.6%), GBM 76.3% (70.6% to 81.6%).<br>Hard pairs whose other customer told of something over, and said so, 69: Google 97.1% (90.0% to 100.0%), GBM 81.2% (70.4% to 89.9%).<br>Of these, an agent answered that it does not stand in the way, 39: Google 94.9% (83.1% to 100.0%), GBM 74.4% (58.9% to 87.2%).<br>Of these, an agent did not answer that it does not stand in the way, 30: Google 100.0% (88.6% to 100.0%), GBM 90.0% (74.4% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 65: Google 87.7% (77.5% to 95.4%), GBM 80.0% (68.7% to 89.2%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (2.9 to 3.8) points, n = 5,367 of 2,800 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+2.9 to +3.8) points, n = 5,367 of 2,800 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 77.6% (65.3% to 87.9%), n = 58<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 67.2% (54.4% to 79.3%), n = 58<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +10.3 (+1.1 to +20.7) points, n = 58<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 58 pairs: 77.6% (65.3% to 87.9%) with photos, 67.2% (54.4% to 79.3%) without. The photos move Google from the wrong customer to the right one in 7 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 35 pairs remain without the 23 in which a customer's words describe another view than the picture: 74.3% (57.9% to 88.6%) with photos, 62.9% (45.7% to 77.2%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>All 67 hard pairs told by photo only: 80.6% (69.6% to 89.5%) with photos, 70.2% (58.3% to 80.6%) without. The photos move Google from the wrong customer to the right one in 8 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 56.7% (44.8% to 67.9%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.047 (-0.191 to 0.098), n = 91 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.002 to +0.003), n = 5,367 of 2,800 customers<br>The gain is too small to matter. |

## Everyday orders: 5,367, of 2,800 customers

Orders of one customer are alike, so they tell as much as 3,963 independent orders would about the true odds, and as 5,048 about what came back.

14.2% (13.2% to 15.2%) came back. Saying that of every order would give a log loss of 0.408 (0.391 to 0.426).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.824 (0.813 to 0.834) | 0.745 (0.727 to 0.763) | 0.359 (0.343 to 0.376) | 0.4 (0.2 to 0.7) | +0.3 (-0.1 to +0.6) |
| GBM | 0.834 (0.824 to 0.844) | 0.750 (0.732 to 0.768) | 0.357 (0.342 to 0.374) | 0.4 (0.2 to 0.7) | +0.1 (-0.2 to +0.5) |
| Google | 0.754 (0.740 to 0.767) | 0.723 (0.704 to 0.741) | 0.378 (0.362 to 0.394) | 3.4 (2.9 to 3.8) | +3.4 (+2.9 to +3.8) |
| GBM + Google | 0.832 (0.821 to 0.841) | 0.750 (0.732 to 0.767) | 0.357 (0.341 to 0.374) | 0.7 (0.4 to 1.0) | -0.4 (-0.8 to -0.1) |
| GBM, same formula without Google | 0.834 (0.824 to 0.844) | 0.750 (0.732 to 0.768) | 0.358 (0.342 to 0.375) | 1.0 (0.7 to 1.3) | -0.7 (-1.1 to -0.4) |
| GBM, tables only | 0.834 (0.823 to 0.843) | 0.747 (0.729 to 0.765) | 0.359 (0.343 to 0.376) | 0.4 (0.3 to 0.8) | +0.2 (-0.1 to +0.6) |
| GBM told the facts by hand | 0.836 (0.826 to 0.846) | 0.754 (0.736 to 0.772) | 0.355 (0.339 to 0.372) | 0.4 (0.3 to 0.8) | +0.1 (-0.2 to +0.5) |
| Google, tables only | 0.778 (0.765 to 0.789) | 0.727 (0.708 to 0.745) | 0.369 (0.352 to 0.386) | 1.2 (0.9 to 1.6) | +1.1 (+0.7 to +1.4) |
| Average of GBM and Google | 0.810 (0.799 to 0.821) | 0.741 (0.723 to 0.759) | 0.362 (0.347 to 0.378) | 1.8 (1.4 to 2.1) | +1.8 (+1.4 to +2.1) |
| The product's past return rate | 0.762 (0.748 to 0.775) | 0.722 (0.703 to 0.741) | 0.369 (0.353 to 0.386) | 0.2 (0.2 to 0.7) | +0.0 (-0.4 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.793 to 0.827) | 0.319 (0.302 to 0.335) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.014 to -0.007) | -0.005 (-0.009 to -0.001) | +0.002 (+0.000 to +0.004) |
| Regression minus Google | +0.070 (+0.060 to +0.079) | +0.022 (+0.013 to +0.032) | -0.018 (-0.024 to -0.013) |
| Regression minus GBM + Google | -0.007 (-0.011 to -0.004) | -0.005 (-0.009 to -0.000) | +0.002 (-0.000 to +0.004) |
| GBM minus Google | +0.080 (+0.071 to +0.089) | +0.027 (+0.018 to +0.037) | -0.020 (-0.026 to -0.015) |
| GBM minus GBM + Google | +0.003 (+0.001 to +0.004) | -0.000 (-0.002 to +0.002) | -0.000 (-0.001 to +0.001) |
| Google minus GBM + Google | -0.078 (-0.087 to -0.068) | -0.027 (-0.037 to -0.018) | +0.020 (+0.014 to +0.026) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.5% (14.6% to 16.4%) | 27.8% (26.6% to 29.0%) | 46.2% (44.8% to 47.5%) |
| GBM | 16.0% (15.2% to 17.0%) | 28.5% (27.3% to 29.7%) | 47.1% (45.8% to 48.4%) |
| Google | 14.1% (13.2% to 15.2%) | 26.2% (24.9% to 27.4%) | 43.6% (42.1% to 44.9%) |
| GBM + Google | 15.8% (14.9% to 16.8%) | 28.3% (27.1% to 29.6%) | 47.4% (46.1% to 48.6%) |
| GBM, same formula without Google | 16.0% (15.2% to 17.0%) | 28.5% (27.3% to 29.7%) | 47.1% (45.8% to 48.4%) |
| GBM, tables only | 15.9% (14.9% to 16.9%) | 28.1% (27.0% to 29.3%) | 46.8% (45.4% to 48.1%) |
| GBM told the facts by hand | 16.7% (15.7% to 17.6%) | 28.8% (27.6% to 29.9%) | 47.4% (46.1% to 48.6%) |
| Google, tables only | 15.2% (14.3% to 16.1%) | 26.3% (25.2% to 27.5%) | 44.4% (43.0% to 45.7%) |
| Average of GBM and Google | 16.0% (14.9% to 16.9%) | 27.3% (26.2% to 28.5%) | 46.2% (44.8% to 47.4%) |
| The product's past return rate | 13.1% (12.1% to 14.1%) | 23.8% (22.6% to 25.0%) | 42.5% (41.0% to 44.1%) |
| True odds (the ceiling) | 25.0% (24.4% to 25.6%) | 39.2% (38.2% to 40.1%) | 56.6% (55.8% to 57.6%) |

## Twin orders: 940, of 940 customers

26.6% (24.0% to 29.3%) came back. Saying that of every order would give a log loss of 0.579 (0.553 to 0.606).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.518 (0.474 to 0.556) | 0.628 (0.588 to 0.664) | 0.597 (0.553 to 0.643) | 8.5 (7.9 to 9.3) | -8.5 (-9.3 to -7.8) |
| GBM | 0.656 (0.622 to 0.690) | 0.669 (0.629 to 0.707) | 0.565 (0.525 to 0.607) | 6.9 (6.2 to 7.6) | -6.9 (-7.6 to -6.2) |
| Google | 0.630 (0.596 to 0.664) | 0.669 (0.633 to 0.705) | 0.617 (0.581 to 0.653) | 9.5 (8.5 to 10.9) | +9.2 (+7.9 to +10.7) |
| GBM + Google | 0.701 (0.670 to 0.732) | 0.685 (0.646 to 0.723) | 0.554 (0.516 to 0.595) | 6.5 (5.8 to 7.2) | -6.5 (-7.2 to -5.8) |
| GBM, same formula without Google | 0.656 (0.622 to 0.690) | 0.669 (0.629 to 0.707) | 0.572 (0.531 to 0.614) | 8.3 (7.5 to 8.9) | -8.3 (-8.9 to -7.5) |
| GBM, tables only | 0.522 (0.478 to 0.560) | 0.623 (0.584 to 0.660) | 0.601 (0.556 to 0.647) | 9.0 (8.3 to 9.7) | -9.0 (-9.7 to -8.3) |
| GBM told the facts by hand | 0.788 (0.764 to 0.809) | 0.717 (0.677 to 0.754) | 0.522 (0.490 to 0.557) | 1.7 (1.2 to 2.5) | -1.6 (-2.4 to -0.9) |
| Google, tables only | 0.517 (0.472 to 0.558) | 0.627 (0.587 to 0.665) | 0.594 (0.553 to 0.639) | 7.0 (6.3 to 8.0) | -6.6 (-7.3 to -5.7) |
| Average of GBM and Google | 0.683 (0.652 to 0.715) | 0.685 (0.650 to 0.721) | 0.540 (0.510 to 0.571) | 3.0 (2.4 to 4.0) | +1.2 (+0.3 to +2.1) |
| The product's past return rate | 0.474 (0.429 to 0.512) | 0.604 (0.567 to 0.638) | 0.607 (0.564 to 0.653) | 8.8 (8.1 to 9.6) | -8.8 (-9.6 to -8.1) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.784 (0.749 to 0.817) | 0.476 (0.442 to 0.512) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.138 (-0.160 to -0.119) | -0.041 (-0.060 to -0.025) | +0.032 (+0.023 to +0.042) |
| Regression minus Google | -0.112 (-0.160 to -0.070) | -0.041 (-0.084 to -0.002) | -0.020 (-0.066 to +0.029) |
| Regression minus GBM + Google | -0.184 (-0.209 to -0.161) | -0.058 (-0.079 to -0.039) | +0.042 (+0.032 to +0.054) |
| GBM minus Google | +0.026 (-0.013 to +0.064) | +0.000 (-0.037 to +0.035) | -0.052 (-0.093 to -0.007) |
| GBM minus GBM + Google | -0.045 (-0.054 to -0.038) | -0.017 (-0.023 to -0.011) | +0.011 (+0.007 to +0.014) |
| Google minus GBM + Google | -0.072 (-0.108 to -0.033) | -0.017 (-0.052 to +0.021) | +0.062 (+0.019 to +0.102) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.0% (8.1% to 10.4%) | 17.5% (16.0% to 19.2%) | 30.2% (28.3% to 32.1%) |
| GBM | 10.2% (9.2% to 11.3%) | 20.5% (18.9% to 21.8%) | 34.8% (32.9% to 36.7%) |
| Google | 7.9% (6.7% to 8.8%) | 16.8% (15.3% to 18.2%) | 31.1% (29.1% to 32.8%) |
| GBM + Google | 11.3% (10.1% to 12.2%) | 20.5% (19.2% to 21.9%) | 35.9% (34.2% to 37.8%) |
| GBM, same formula without Google | 10.2% (9.2% to 11.3%) | 20.5% (18.9% to 21.8%) | 34.8% (32.9% to 36.7%) |
| GBM, tables only | 9.3% (8.2% to 10.5%) | 17.4% (15.7% to 19.0%) | 30.3% (28.4% to 32.4%) |
| GBM told the facts by hand | 11.5% (10.6% to 12.5%) | 22.3% (21.0% to 23.5%) | 39.0% (37.5% to 40.9%) |
| Google, tables only | 8.6% (7.2% to 9.8%) | 17.1% (15.6% to 18.8%) | 31.6% (29.7% to 33.6%) |
| Average of GBM and Google | 11.5% (10.3% to 12.4%) | 19.5% (18.0% to 21.0%) | 33.7% (31.8% to 35.4%) |
| The product's past return rate | 8.6% (8.0% to 9.5%) | 16.1% (15.1% to 17.2%) | 29.6% (28.0% to 31.1%) |
| True odds (the ceiling) | 14.5% (13.9% to 15.0%) | 26.3% (25.4% to 27.2%) | 45.6% (44.4% to 46.8%) |

## Twins: 470 pairs, 379 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 379 | All pairs, 470 | The other customer told something that is no problem with this product, 245 | The other customer told only of something that is over, and said so, 69 | The other customer told only of somebody else's problem, 65 | The other customer told nothing on the subject, 91 |
|---|---|---|---|---|---|---|
| Regression | 52.0% (46.9% to 57.0%) | 48.9% (44.4% to 53.6%) | 52.2% (46.0% to 58.8%) | 53.6% (42.0% to 65.2%) | 49.2% (36.9% to 61.1%) | 36.3% (26.4% to 46.5%) |
| GBM | 77.8% (73.4% to 81.8%) | 72.1% (67.9% to 76.4%) | 76.3% (70.6% to 81.2%) | 81.2% (70.4% to 89.9%) | 80.0% (68.7% to 90.8%) | 48.4% (37.4% to 58.5%) |
| Google | 87.1% (83.3% to 90.2%) | 85.5% (82.1% to 88.7%) | 84.1% (79.0% to 88.6%) | 97.1% (90.0% to 100.0%) | 87.7% (77.5% to 95.4%) | 79.1% (69.7% to 86.8%) |
| GBM + Google | 84.7% (80.7% to 88.1%) | 81.7% (78.0% to 85.3%) | 83.3% (78.1% to 87.8%) | 85.5% (75.3% to 92.8%) | 89.2% (79.4% to 96.9%) | 69.2% (59.1% to 78.0%) |
| GBM, same formula without Google | 77.8% (73.4% to 81.8%) | 72.1% (67.9% to 76.4%) | 76.3% (70.6% to 81.2%) | 81.2% (70.4% to 89.9%) | 80.0% (68.7% to 90.8%) | 48.4% (37.4% to 58.5%) |
| GBM, tables only | 54.4% (49.1% to 59.4%) | 50.2% (45.5% to 55.1%) | 51.8% (45.6% to 58.0%) | 59.4% (47.6% to 70.2%) | 58.5% (46.2% to 69.6%) | 33.0% (23.1% to 43.1%) |
| GBM told the facts by hand | 94.5% (91.7% to 96.6%) | 93.6% (91.0% to 95.7%) | 98.4% (95.9% to 99.6%) | 76.8% (65.6% to 87.0%) | 98.5% (91.8% to 100.0%) | 90.1% (82.3% to 95.6%) |
| Google, tables only | 56.5% (51.2% to 61.4%) | 52.3% (47.8% to 57.0%) | 51.4% (45.2% to 57.6%) | 68.1% (56.4% to 78.3%) | 63.1% (50.8% to 75.4%) | 35.2% (25.3% to 45.4%) |
| Average of GBM and Google | 88.9% (85.4% to 92.1%) | 86.2% (82.8% to 89.4%) | 86.5% (81.7% to 90.6%) | 95.7% (88.0% to 100.0%) | 90.8% (81.3% to 96.9%) | 74.7% (64.9% to 83.5%) |
| The product's past return rate | 50.0% (45.0% to 55.0%) | 50.0% (45.5% to 54.5%) | 50.0% (43.8% to 56.2%) | 50.0% (38.5% to 61.5%) | 50.0% (38.2% to 61.8%) | 50.0% (39.9% to 60.1%) |
| True odds (the ceiling) | 97.6% (95.5% to 98.9%) | 97.9% (96.1% to 99.2%) | 98.4% (95.9% to 99.6%) | 98.6% (92.2% to 100.0%) | 93.8% (85.2% to 98.5%) | 98.9% (94.0% to 100.0%) |
| Google, no photos | 85.0% (81.0% to 88.4%) | 81.9% (78.2% to 85.3%) | 81.2% (75.9% to 85.7%) | 95.7% (88.0% to 100.0%) | 87.7% (77.5% to 95.4%) | 69.2% (59.1% to 78.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (45.1% to 55.1%) | 50.2% (45.7% to 54.7%) |
| More returns refused | 49.9% (44.9% to 54.9%) | 50.0% (45.5% to 54.5%) |
| More text by the customer | 51.8% (46.8% to 56.9%) | 51.6% (47.1% to 56.1%) |
| More conversations | 51.1% (46.0% to 56.0%) | 49.6% (45.1% to 54.1%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 103 | 0.72 (0.58 to 0.82) | 0.73 (0.59 to 0.83) | 0.42 (0.23 to 0.59) | 0.73 (0.58 to 0.83) |
| Runs into something told in words only | 87 | 0.72 (0.56 to 0.83) | 0.73 (0.57 to 0.84) | 0.37 (0.15 to 0.57) | 0.72 (0.55 to 0.83) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 15 | 0.59 (0.04 to 0.89) | 0.65 (0.16 to 0.91) | 0.61 (0.11 to 0.92) | 0.67 (0.19 to 0.94) |
| Runs into something never told | 138 | 0.71 (0.59 to 0.79) | 0.72 (0.61 to 0.80) | 0.69 (0.58 to 0.78) | 0.72 (0.60 to 0.79) |
| Runs into nothing | 5,126 | 0.83 (0.82 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.73 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 442 | 0.84 (0.80 to 0.88) | 0.84 (0.80 to 0.88) | 0.73 (0.68 to 0.78) | 0.84 (0.80 to 0.87) |
| Last contact by email | 1,909 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.84) |
| Last contact by chat | 1,321 | 0.81 (0.78 to 0.83) | 0.82 (0.79 to 0.84) | 0.74 (0.71 to 0.76) | 0.82 (0.79 to 0.84) |
| Last contact by phone | 2,137 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.79) | 0.84 (0.83 to 0.86) |
| 1 conversation | 922 | 0.78 (0.75 to 0.81) | 0.80 (0.77 to 0.82) | 0.75 (0.72 to 0.78) | 0.79 (0.76 to 0.82) |
| 2 or 3 conversations | 1,460 | 0.82 (0.80 to 0.84) | 0.82 (0.80 to 0.84) | 0.76 (0.73 to 0.78) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 1,526 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| 8 or more conversations | 1,459 | 0.86 (0.85 to 0.88) | 0.87 (0.85 to 0.89) | 0.77 (0.74 to 0.79) | 0.87 (0.85 to 0.88) |
| Was denied a return before | 1,070 | 0.84 (0.82 to 0.86) | 0.85 (0.82 to 0.87) | 0.74 (0.71 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return (few) | 21 | 0.72 (0.33 to 0.89) | 0.76 (0.42 to 0.91) | 0.56 (0.06 to 0.85) | 0.78 (0.43 to 0.92) |
| Never denied a return | 4,297 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,120 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.87) | 0.77 (0.74 to 0.80) | 0.84 (0.82 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 9 | 0.62 | 0.63 | 0.85 | 0.62 |
| No approved return left unsent | 4,247 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 679 | 0.76 (0.72 to 0.79) | 0.76 (0.72 to 0.80) | 0.70 (0.65 to 0.74) | 0.76 (0.72 to 0.79) |
| Customer for a year or more | 4,688 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 329 | 0.71 (0.64 to 0.76) | 0.74 (0.68 to 0.79) | 0.60 (0.52 to 0.67) | 0.74 (0.68 to 0.79) |
| On sale for 3 months or more | 5,038 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 3,311 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.80 to 0.83) |
| At least one photo | 2,056 | 0.84 (0.82 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.74 to 0.78) | 0.85 (0.83 to 0.86) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 429 | 76.7% (72.2% to 80.5%) | 350 | 88.0% (84.2% to 91.1%) | 80.6% (76.1% to 84.9%) |
| told by photo only | 101 | 41.6% (32.5% to 51.5%) | 100 | 76.0% (66.8% to 84.0%) | 42.0% (32.8% to 51.8%) |
| told in words and by photo | 34 | 79.4% (63.1% to 91.7%) | 20 | 90.0% (69.9% to 100.0%) | 75.0% (53.1% to 90.0%) |
| never told | 133 | 3.0% (0.7% to 7.5%) | 0 | - | - |
| told less than 3 months ago | 45 | 66.7% (51.9% to 80.4%) | 22 | 100.0% (85.1% to 100.0%) | 81.8% (61.5% to 95.5%) |
| told 3 to 12 months ago | 129 | 74.4% (66.1% to 82.3%) | 108 | 88.0% (80.5% to 93.5%) | 68.5% (59.2% to 76.8%) |
| told 1 to 2 years ago | 128 | 70.3% (61.9% to 78.1%) | 110 | 84.5% (76.6% to 90.9%) | 80.0% (71.6% to 87.3%) |
| told more than 2 years ago | 262 | 69.5% (63.6% to 75.0%) | 230 | 83.5% (78.1% to 87.8%) | 69.1% (62.9% to 74.8%) |
| told by email | 228 | 68.4% (62.1% to 74.1%) | 200 | 83.5% (77.7% to 88.5%) | 68.0% (61.3% to 74.5%) |
| told by chat | 160 | 66.9% (59.1% to 74.5%) | 124 | 84.7% (77.3% to 91.1%) | 67.7% (58.9% to 75.8%) |
| told by phone | 176 | 76.7% (69.9% to 82.4%) | 146 | 89.0% (82.9% to 93.8%) | 81.5% (74.4% to 87.7%) |
| told no fact while being denied a return | 538 | 70.3% (66.2% to 74.2%) | 446 | 86.1% (82.6% to 89.2%) | 71.8% (67.4% to 75.8%) |
| told a fact while being denied a return (few) | 26 | 76.9% (58.0% to 92.3%) | 24 | 75.0% (54.2% to 91.7%) | 79.2% (59.5% to 91.7%) |
| told no fact about a return approved but never sent | 556 | 70.7% (66.7% to 74.4%) | 466 | 85.6% (82.2% to 88.8%) | 72.1% (67.8% to 76.0%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 91 | 70.3% (60.3% to 79.1%) | 79 | 86.1% (76.8% to 93.7%) | 74.7% (64.1% to 83.5%) |
| 2 or 3 conversations | 185 | 74.1% (67.3% to 80.0%) | 169 | 84.0% (77.8% to 89.3%) | 69.8% (62.5% to 76.3%) |
| 4 to 7 conversations | 174 | 70.1% (62.4% to 76.9%) | 144 | 86.8% (80.3% to 91.7%) | 79.9% (72.6% to 86.1%) |
| 8 or more conversations | 114 | 65.8% (56.5% to 74.1%) | 78 | 85.9% (76.5% to 93.6%) | 60.3% (48.7% to 70.5%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 45 | 6.7% (0.0% to 17.9%) | 29 | 62.1% (44.0% to 79.3%) | 82.8% (65.5% to 96.5%) | 86 | 1.2% (0.0% to 6.3%) |
| petite | 41 | 61.0% (45.0% to 76.2%) | 30 | 86.7% (70.3% to 96.7%) | 66.7% (48.8% to 83.3%) | 51 | 7.8% (1.8% to 18.6%) |
| tall | 41 | 63.4% (46.1% to 77.5%) | 29 | 79.3% (61.6% to 93.1%) | 65.5% (47.3% to 82.8%) | 29 | 0.0% (0.0% to 12.5%) |
| iphone_home | 32 | 75.0% (57.9% to 87.5%) | 30 | 93.3% (78.7% to 100.0%) | 96.7% (83.3% to 100.0%) | 46 | 0.0% (0.0% to 7.7%) |
| hates_synthetics (few) | 25 | 72.0% (52.1% to 88.0%) | 20 | 95.0% (76.4% to 100.0%) | 90.0% (69.9% to 100.0%) | 68 | 2.9% (0.0% to 10.2%) |
| hates_assembly (few) | 24 | 45.8% (25.0% to 66.7%) | 23 | 69.6% (49.1% to 87.0%) | 56.5% (34.8% to 78.3%) | 7 | 0.0% |
| no_apps (few) | 24 | 95.8% (79.8% to 100.0%) | 24 | 100.0% (86.2% to 100.0%) | 95.8% (79.8% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| wide_feet (few) | 24 | 100.0% (86.2% to 100.0%) | 20 | 90.0% (69.9% to 100.0%) | 70.0% (48.1% to 90.0%) | 26 | 7.7% (0.0% to 24.3%) |
| android_home (few) | 23 | 91.3% (73.2% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 36 | 0.0% (0.0% to 9.6%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 19 | 0.0% (0.0% to 16.8%) |
| wool_itch (few) | 19 | 100.0% (83.2% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 46 | 0.0% (0.0% to 7.9%) |
| low_sugar (few) | 17 | 88.2% (65.7% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 58.3% (31.9% to 83.3%) | 10 | 0.0% (0.0% to 27.8%) |
| tiny_counter (few) | 15 | 80.0% (54.8% to 100.0%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 19 | 0.0% (0.0% to 16.8%) |
| vegan (few) | 15 | 100.0% (79.6% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 100.0% (72.2% to 100.0%) | 25 | 12.0% (0.0% to 30.0%) |
| sleeps_hot (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 76.9% (49.7% to 100.0%) | 10 | 10.0% (0.0% to 40.4%) |
| between_sizes (few) | 13 | 61.5% (30.8% to 84.6%) | 11 | 81.8% (52.3% to 100.0%) | 63.6% (35.4% to 90.9%) | 48 | 12.5% (4.2% to 24.7%) |
| helps_parent (few) | 13 | 7.7% (0.0% to 33.3%) | 11 | 54.5% (27.3% to 81.8%) | 45.5% (18.2% to 72.7%) | 28 | 0.0% (0.0% to 13.3%) |
| partner_vetoes (few) | 13 | 53.8% (23.1% to 84.6%) | 7 | 100.0% | 71.4% | 38 | 0.0% (0.0% to 10.2%) |
| nickel_allergy (few) | 12 | 91.7% (64.6% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 50.0% (20.0% to 80.0%) | 9 | 0.0% |
| no_outdoor_space (few) | 12 | 100.0% (75.8% to 100.0%) | 8 | 87.5% | 75.0% | 11 | 0.0% (0.0% to 25.9%) |
| small_hands (few) | 12 | 75.0% (46.8% to 100.0%) | 12 | 83.3% (55.2% to 100.0%) | 50.0% (16.7% to 75.0%) | 5 | 0.0% |
| induction_hob (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 60.0% (30.0% to 90.0%) | 14 | 0.0% (0.0% to 22.8%) |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 9 | 0.0% |
| fragrance_sensitive (few) | 9 | 100.0% | 7 | 100.0% | 57.1% | 14 | 0.0% (0.0% to 22.8%) |
| no_plastic_food (few) | 9 | 100.0% | 9 | 88.9% | 77.8% | 8 | 0.0% |
| one_event (few) | 9 | 11.1% | 9 | 88.9% | 44.4% | 19 | 0.0% (0.0% to 19.4%) |
| back_injury (few) | 8 | 87.5% | 7 | 71.4% | 57.1% | 10 | 10.0% (0.0% to 40.4%) |
| gluten_free (few) | 7 | 100.0% | 6 | 100.0% | 83.3% | 10 | 0.0% (0.0% to 27.8%) |
| heavy_chewer (few) | 7 | 71.4% | 7 | 100.0% | 57.1% | 10 | 10.0% (0.0% to 40.4%) |
| picky_cat (few) | 7 | 42.9% | 7 | 71.4% | 71.4% | 10 | 20.0% |
| weak_wifi (few) | 7 | 85.7% | 7 | 71.4% | 71.4% | 4 | 0.0% |
| old_wiring (few) | 6 | 33.3% | 6 | 66.7% | 66.7% | 6 | 0.0% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 11 | 0.0% (0.0% to 25.9%) |
| mouthing_toddler (few) | 5 | 20.0% | 5 | 80.0% | 80.0% | 10 | 0.0% (0.0% to 27.8%) |
| narrow_feet (few) | 5 | 80.0% | 5 | 80.0% | 20.0% | 18 | 0.0% (0.0% to 18.4%) |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 13 | 7.7% (0.0% to 33.3%) |
| noise_sensitive (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 12 | 0.0% (0.0% to 24.2%) |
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
| everyday | 5,105 | 94 | 0.954 (0.934 to 0.971) | 61.7% (51.2% to 71.6%) | 1.1% (0.8% to 1.4%) |
| twins | 940 | 470 | 0.925 (0.907 to 0.941) | 72.3% (68.1% to 76.6%) | 2.8% (1.3% to 4.7%) |

### What the photos add

Everyday orders with a photo in view, 2,055: ranking score 0.765 (0.744 to 0.785) with photos, 0.771 (0.750 to 0.791) without, difference -0.006 (-0.012 to +0.001).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 350 | 88.0% (84.2% to 91.1%) | 88.0% (84.2% to 91.1%) | +0.0 (-1.4 to +1.4) |
| told by photo only | 100 | 76.0% (66.8% to 84.0%) | 59.0% (49.0% to 68.1%) | +17.0 (+8.6 to +25.2) |
| told in words and by photo (few) | 20 | 90.0% (69.9% to 100.0%) | 90.0% (69.9% to 100.0%) | +0.0 (-18.1 to +18.1) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 134 | 91 | -0.05 (-0.19 to +0.10) | +0.03 (-0.09 to +0.14) | -0.02 (-0.14 to +0.09) |
| twins, over or somebody else's, against all others | 134 | 336 | -0.15 (-0.26 to -0.04) | -0.05 (-0.13 to +0.04) | -0.09 (-0.17 to +0.00) |
| twins, over | 69 | 91 | -0.12 (-0.28 to +0.04) | +0.03 (-0.09 to +0.15) | -0.05 (-0.16 to +0.07) |
| twins, somebody else's | 65 | 91 | +0.04 (-0.13 to +0.23) | +0.03 (-0.12 to +0.17) | +0.01 (-0.13 to +0.16) |
| twins, no problem with this product | 245 | 91 | +0.15 (+0.02 to +0.29) | +0.11 (-0.01 to +0.22) | +0.09 (-0.02 to +0.20) |
| everyday, any | 411 | 4467 | +0.10 (+0.02 to +0.17) | +0.04 (-0.03 to +0.10) | +0.04 (-0.03 to +0.10) |
| everyday, over | 14 | 4467 | -0.09 (-0.38 to +0.24) | +0.10 (-0.10 to +0.34) | +0.03 (-0.18 to +0.25) |
| everyday, no problem with this product | 399 | 4467 | +0.10 (+0.03 to +0.18) | +0.04 (-0.02 to +0.09) | +0.04 (-0.02 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 6,309 | 0 | 0 | 43,726,219 | 5,248 | 41,484 | 0.63 |
| test | tables | 6,310 | 0 | 0 | 26,228,264 | 3,270 | 24,889 | 0.48 |
| test | no_photos | 2,432 | 0 | 0 | 21,975,159 | 7,730 | 39,844 | 0.58 |
| past | messy | 3,201 | 0 | 0 | 13,523,601 | 3,182 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K8Y2Z2NM58A | Streaming Stick 4K+, Voice Remote | 9% | 17% | 50% | 21% | 38% | no |
| Twins: told by photo only | KY533DGT95S | Standalone VR Headset, 128 GB | 26% | 23% | 31% | 24% | 68% | yes |
| Twins: told something that is no problem with this product | K3TKAWAJCAG | Women's Faux Leather Biker Jacket | 26% | 29% | 21% | 29% | 19% | no |
| Twins: told only old news or somebody else's problem | KH44CZAYRKH | Wet Cat Food Variety Pack, 24 x 3 oz | 4% | 4% | 15% | 5% | 2% | no |
| Twins: told nothing on the subject | KN9SJPDGXPC | Metal Platform Bed Frame, Full | 9% | 10% | 16% | 10% | 6% | no |
| Everyday: runs into something told in words | KPP2RFW93J5 | Expedition Down Parka, 800 Fill | 21% | 27% | 43% | 27% | 46% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 28% | 31% | yes |
| Everyday: runs into something never told | K3Q89SDP355 | Wool Watch Cap | 14% | 14% | 27% | 13% | 62% | no |
| Everyday: a false lead | KPNM283M6VR | Stainless Moka Pot, 6 Cup | 8% | 10% | 13% | 10% | 4% | no |
| Everyday: runs into nothing and came back | KR2EB58AVHX | Over-Ear Noise Cancelling Headphones | 15% | 15% | 20% | 13% | 20% | yes |
| Everyday: runs into nothing and was kept | KNMVABJN2CY | Wired Keyboard and Mouse Combo | 15% | 15% | 11% | 15% | 9% | no |
| All test orders: the customer told a fact while being denied a return | KP7K9TY22FN | Giant Breed Orthopedic Bed, 54 in | 18% | 23% | 21% | 27% | 28% | no |
