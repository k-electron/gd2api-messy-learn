# Report: live-test

> **PROVISIONAL: 6,770 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 3,454 of 9,410 past orders.**

Made 2026-12-30 15:39 UTC from 6,770 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.080 (-0.090 to -0.071), n = 5,760 of 2,923 customers<br>What M1 can show is limited: 109 of these orders (1.9% (1.5% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.079 (-0.090 to -0.070), n = 5,760 of 2,923 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.000 (-0.001 to +0.001), n = 5,760 of 2,923 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.000 (-0.005 to +0.005). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.031 to -0.019), n = 5,760 of 2,923 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.2% (83.5% to 90.4%), n = 405<br>Google minus GBM, hard twins: right twins +9.1 (+4.4 to +14.1) points, n = 405<br>Hard pairs whose other customer told of something harmless here, 263: Google 84.4% (79.5% to 89.0%), GBM 76.4% (70.9% to 81.4%).<br>Hard pairs whose other customer told of something over, and said so, 72: Google 95.8% (88.4% to 100.0%), GBM 80.6% (70.0% to 88.9%).<br>Of these, an agent answered that it does not stand in the way, 40: Google 95.0% (83.5% to 100.0%), GBM 75.0% (59.8% to 87.5%).<br>Of these, an agent did not answer that it does not stand in the way, 32: Google 96.9% (84.3% to 100.0%), GBM 87.5% (71.9% to 96.9%).<br>Hard pairs whose other customer told of somebody else's problem, 70: Google 88.6% (79.0% to 95.7%), GBM 81.4% (70.8% to 90.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.0 to 3.8) points, n = 5,760 of 2,923 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.0 to +3.8) points, n = 5,760 of 2,923 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 79.4% (67.8% to 88.9%), n = 63<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 66.7% (54.0% to 77.8%), n = 63<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +12.7 (+3.2 to +22.2) points, n = 63<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 63 pairs: 79.4% (67.8% to 88.9%) with photos, 66.7% (54.0% to 77.8%) without. The photos move Google from the wrong customer to the right one in 9 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 38 pairs remain without the 25 in which a customer's words describe another view than the picture: 76.3% (60.8% to 89.5%) with photos, 63.2% (47.3% to 79.0%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1.<br>All 72 hard pairs told by photo only: 81.9% (71.5% to 90.3%) with photos, 69.4% (58.1% to 79.2%) without. The photos move Google from the wrong customer to the right one in 10 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 56.2% (44.8% to 67.1%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.004 (-0.138 to 0.129), n = 100 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.001 to +0.003), n = 5,760 of 2,923 customers<br>The gain is too small to matter. |

## Everyday orders: 5,760, of 2,923 customers

Orders of one customer are alike, so they tell as much as 4,140 independent orders would about the true odds, and as 5,390 about what came back.

14.0% (13.0% to 15.0%) came back. Saying that of every order would give a log loss of 0.405 (0.388 to 0.422).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.825 (0.814 to 0.835) | 0.745 (0.727 to 0.763) | 0.356 (0.341 to 0.372) | 0.4 (0.3 to 0.8) | +0.4 (+0.1 to +0.7) |
| GBM | 0.836 (0.825 to 0.845) | 0.750 (0.732 to 0.767) | 0.354 (0.339 to 0.370) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.5) |
| Google | 0.756 (0.741 to 0.768) | 0.724 (0.705 to 0.742) | 0.374 (0.359 to 0.389) | 3.4 (3.0 to 3.8) | +3.4 (+3.0 to +3.8) |
| GBM + Google | 0.836 (0.825 to 0.844) | 0.750 (0.732 to 0.767) | 0.355 (0.339 to 0.371) | 1.0 (0.7 to 1.3) | -0.6 (-0.9 to -0.3) |
| GBM, same formula without Google | 0.836 (0.825 to 0.845) | 0.750 (0.732 to 0.767) | 0.355 (0.339 to 0.371) | 1.0 (0.7 to 1.3) | -0.7 (-1.1 to -0.4) |
| GBM, tables only | 0.835 (0.825 to 0.844) | 0.747 (0.729 to 0.764) | 0.356 (0.340 to 0.372) | 0.4 (0.3 to 0.8) | +0.3 (+0.0 to +0.7) |
| GBM told the facts by hand | 0.837 (0.827 to 0.847) | 0.753 (0.735 to 0.771) | 0.352 (0.337 to 0.368) | 0.4 (0.3 to 0.8) | +0.2 (-0.1 to +0.5) |
| Google, tables only | 0.780 (0.768 to 0.791) | 0.728 (0.709 to 0.747) | 0.365 (0.349 to 0.381) | 1.2 (0.9 to 1.6) | +1.1 (+0.8 to +1.5) |
| Average of GBM and Google | 0.812 (0.800 to 0.822) | 0.742 (0.723 to 0.759) | 0.359 (0.344 to 0.374) | 1.8 (1.5 to 2.2) | +1.8 (+1.5 to +2.1) |
| The product's past return rate | 0.764 (0.751 to 0.777) | 0.722 (0.703 to 0.740) | 0.366 (0.350 to 0.383) | 0.2 (0.2 to 0.7) | +0.1 (-0.3 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.812 (0.796 to 0.829) | 0.315 (0.300 to 0.332) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.014 to -0.007) | -0.004 (-0.008 to -0.001) | +0.002 (+0.000 to +0.004) |
| Regression minus Google | +0.070 (+0.060 to +0.080) | +0.022 (+0.012 to +0.031) | -0.018 (-0.023 to -0.012) |
| Regression minus GBM + Google | -0.010 (-0.014 to -0.007) | -0.005 (-0.009 to -0.001) | +0.001 (-0.001 to +0.003) |
| GBM minus Google | +0.080 (+0.071 to +0.090) | +0.026 (+0.017 to +0.035) | -0.020 (-0.025 to -0.014) |
| GBM minus GBM + Google | +0.000 (-0.001 to +0.001) | -0.000 (-0.002 to +0.001) | -0.001 (-0.002 to +0.001) |
| Google minus GBM + Google | -0.080 (-0.089 to -0.072) | -0.026 (-0.035 to -0.018) | +0.019 (+0.014 to +0.024) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.6% (14.6% to 16.4%) | 27.8% (26.7% to 29.0%) | 46.3% (45.1% to 47.5%) |
| GBM | 16.1% (15.3% to 17.1%) | 28.4% (27.3% to 29.6%) | 47.1% (45.9% to 48.3%) |
| Google | 14.2% (13.3% to 15.1%) | 26.2% (25.0% to 27.4%) | 43.5% (42.2% to 44.8%) |
| GBM + Google | 16.2% (15.3% to 17.1%) | 28.3% (27.2% to 29.6%) | 47.1% (45.9% to 48.3%) |
| GBM, same formula without Google | 16.1% (15.3% to 17.1%) | 28.4% (27.3% to 29.6%) | 47.1% (45.9% to 48.3%) |
| GBM, tables only | 16.0% (15.1% to 16.9%) | 28.1% (26.9% to 29.2%) | 46.8% (45.4% to 47.9%) |
| GBM told the facts by hand | 16.7% (15.8% to 17.6%) | 28.7% (27.6% to 29.9%) | 47.4% (46.2% to 48.6%) |
| Google, tables only | 15.2% (14.3% to 16.0%) | 26.4% (25.3% to 27.6%) | 44.5% (43.2% to 45.9%) |
| Average of GBM and Google | 16.0% (15.0% to 16.8%) | 27.3% (26.2% to 28.5%) | 46.1% (44.9% to 47.4%) |
| The product's past return rate | 13.1% (12.2% to 14.1%) | 24.0% (22.8% to 25.3%) | 42.8% (41.5% to 44.2%) |
| True odds (the ceiling) | 25.0% (24.3% to 25.5%) | 39.1% (38.2% to 39.9%) | 56.6% (55.6% to 57.4%) |

## Twin orders: 1,010, of 1,010 customers

26.2% (23.9% to 28.7%) came back. Saying that of every order would give a log loss of 0.576 (0.551 to 0.601).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.532 (0.491 to 0.571) | 0.622 (0.586 to 0.660) | 0.597 (0.551 to 0.642) | 8.5 (7.9 to 9.3) | -8.5 (-9.2 to -7.8) |
| GBM | 0.667 (0.634 to 0.698) | 0.665 (0.628 to 0.700) | 0.564 (0.522 to 0.604) | 6.9 (6.2 to 7.5) | -6.9 (-7.5 to -6.2) |
| Google | 0.641 (0.607 to 0.673) | 0.671 (0.634 to 0.707) | 0.609 (0.573 to 0.647) | 9.4 (8.3 to 10.8) | +9.2 (+7.8 to +10.6) |
| GBM + Google | 0.719 (0.688 to 0.746) | 0.684 (0.648 to 0.720) | 0.552 (0.513 to 0.590) | 6.7 (6.1 to 7.4) | -6.7 (-7.4 to -6.1) |
| GBM, same formula without Google | 0.667 (0.634 to 0.698) | 0.665 (0.628 to 0.700) | 0.571 (0.528 to 0.613) | 8.3 (7.6 to 9.0) | -8.3 (-9.0 to -7.6) |
| GBM, tables only | 0.536 (0.494 to 0.575) | 0.618 (0.582 to 0.656) | 0.600 (0.554 to 0.645) | 8.9 (8.3 to 9.6) | -8.9 (-9.6 to -8.2) |
| GBM told the facts by hand | 0.795 (0.771 to 0.816) | 0.714 (0.677 to 0.750) | 0.521 (0.487 to 0.554) | 1.7 (1.2 to 2.4) | -1.7 (-2.3 to -1.0) |
| Google, tables only | 0.530 (0.487 to 0.571) | 0.621 (0.583 to 0.659) | 0.596 (0.551 to 0.639) | 7.0 (6.3 to 7.9) | -6.5 (-7.3 to -5.7) |
| Average of GBM and Google | 0.694 (0.663 to 0.723) | 0.686 (0.648 to 0.722) | 0.536 (0.504 to 0.567) | 2.9 (2.3 to 3.8) | +1.2 (+0.2 to +2.1) |
| The product's past return rate | 0.491 (0.448 to 0.531) | 0.602 (0.566 to 0.639) | 0.605 (0.560 to 0.649) | 8.8 (8.0 to 9.4) | -8.8 (-9.4 to -8.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.784 (0.752 to 0.816) | 0.474 (0.439 to 0.506) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.135 (-0.156 to -0.117) | -0.043 (-0.059 to -0.027) | +0.033 (+0.024 to +0.042) |
| Regression minus Google | -0.108 (-0.154 to -0.068) | -0.049 (-0.088 to -0.010) | -0.013 (-0.059 to +0.035) |
| Regression minus GBM + Google | -0.187 (-0.210 to -0.165) | -0.062 (-0.082 to -0.043) | +0.044 (+0.034 to +0.056) |
| GBM minus Google | +0.027 (-0.012 to +0.061) | -0.006 (-0.040 to +0.028) | -0.045 (-0.087 to -0.002) |
| GBM minus GBM + Google | -0.051 (-0.059 to -0.045) | -0.019 (-0.026 to -0.013) | +0.012 (+0.008 to +0.016) |
| Google minus GBM + Google | -0.078 (-0.108 to -0.043) | -0.013 (-0.042 to +0.016) | +0.057 (+0.017 to +0.096) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.9% (8.1% to 10.3%) | 17.7% (16.0% to 19.1%) | 30.2% (28.4% to 32.1%) |
| GBM | 10.2% (9.1% to 11.2%) | 20.6% (19.1% to 22.0%) | 35.2% (33.2% to 36.9%) |
| Google | 8.0% (6.9% to 8.9%) | 17.1% (15.7% to 18.5%) | 31.6% (29.7% to 33.3%) |
| GBM + Google | 11.1% (10.2% to 12.2%) | 20.9% (19.4% to 22.3%) | 36.7% (34.9% to 38.4%) |
| GBM, same formula without Google | 10.2% (9.1% to 11.2%) | 20.6% (19.1% to 22.0%) | 35.2% (33.2% to 36.9%) |
| GBM, tables only | 9.4% (8.2% to 10.4%) | 17.1% (15.6% to 18.9%) | 30.9% (28.6% to 32.6%) |
| GBM told the facts by hand | 11.7% (10.8% to 12.8%) | 22.4% (21.3% to 23.7%) | 39.2% (37.7% to 40.9%) |
| Google, tables only | 8.6% (7.2% to 9.7%) | 17.0% (15.6% to 18.7%) | 31.6% (29.9% to 33.7%) |
| Average of GBM and Google | 11.4% (10.3% to 12.3%) | 19.6% (18.1% to 21.0%) | 34.2% (32.1% to 35.8%) |
| The product's past return rate | 8.7% (8.1% to 9.5%) | 16.3% (15.3% to 17.4%) | 29.9% (28.3% to 31.4%) |
| True odds (the ceiling) | 14.6% (14.0% to 15.2%) | 26.5% (25.7% to 27.5%) | 46.0% (44.8% to 47.1%) |

## Twins: 505 pairs, 405 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 405 | All pairs, 505 | The other customer told something that is no problem with this product, 263 | The other customer told only of something that is over, and said so, 72 | The other customer told only of somebody else's problem, 70 | The other customer told nothing on the subject, 100 |
|---|---|---|---|---|---|---|
| Regression | 52.1% (47.2% to 56.9%) | 49.1% (44.8% to 53.5%) | 51.7% (45.2% to 57.7%) | 54.2% (42.7% to 66.7%) | 51.4% (40.0% to 64.3%) | 37.0% (28.0% to 46.8%) |
| GBM | 78.0% (73.6% to 81.8%) | 73.1% (69.0% to 76.8%) | 76.4% (70.9% to 81.4%) | 80.6% (70.0% to 88.9%) | 81.4% (70.8% to 90.0%) | 53.0% (43.0% to 63.0%) |
| Google | 87.2% (83.5% to 90.4%) | 85.9% (82.6% to 89.1%) | 84.4% (79.5% to 88.6%) | 95.8% (88.4% to 100.0%) | 88.6% (79.0% to 95.7%) | 81.0% (72.2% to 88.0%) |
| GBM + Google | 85.9% (82.2% to 89.1%) | 83.0% (79.5% to 86.0%) | 84.0% (79.1% to 88.2%) | 87.5% (77.9% to 94.4%) | 91.4% (82.5% to 97.1%) | 71.0% (61.0% to 80.0%) |
| GBM, same formula without Google | 78.0% (73.6% to 81.8%) | 73.1% (69.0% to 76.8%) | 76.4% (70.9% to 81.4%) | 80.6% (70.0% to 88.9%) | 81.4% (70.8% to 90.0%) | 53.0% (43.0% to 63.0%) |
| GBM, tables only | 54.3% (49.4% to 59.1%) | 50.3% (45.9% to 54.6%) | 51.7% (45.6% to 57.7%) | 59.7% (48.2% to 70.8%) | 58.6% (45.7% to 70.0%) | 34.0% (25.5% to 43.7%) |
| GBM told the facts by hand | 93.8% (91.0% to 96.0%) | 93.3% (90.7% to 95.5%) | 97.3% (94.6% to 98.9%) | 76.4% (65.4% to 86.1%) | 98.6% (92.3% to 100.0%) | 91.0% (83.8% to 96.0%) |
| Google, tables only | 56.3% (51.4% to 61.2%) | 52.3% (47.9% to 56.8%) | 51.3% (44.9% to 57.4%) | 68.1% (56.6% to 77.8%) | 62.9% (51.1% to 74.3%) | 36.0% (27.0% to 46.0%) |
| Average of GBM and Google | 88.6% (85.2% to 91.6%) | 86.3% (83.1% to 89.3%) | 86.3% (81.6% to 90.1%) | 94.4% (86.6% to 98.6%) | 91.4% (82.5% to 97.1%) | 77.0% (67.8% to 85.0%) |
| The product's past return rate | 50.0% (45.1% to 54.9%) | 50.0% (45.7% to 54.3%) | 50.0% (44.0% to 56.0%) | 50.0% (38.8% to 61.3%) | 50.0% (38.6% to 61.4%) | 50.0% (40.4% to 59.6%) |
| True odds (the ceiling) | 97.5% (95.5% to 98.8%) | 97.8% (96.1% to 99.0%) | 98.1% (95.6% to 99.6%) | 98.6% (92.5% to 100.0%) | 94.3% (86.2% to 98.6%) | 99.0% (94.5% to 100.0%) |
| Google, no photos | 84.7% (80.9% to 88.1%) | 82.2% (78.6% to 85.4%) | 81.0% (75.8% to 85.5%) | 94.4% (86.6% to 98.6%) | 88.6% (79.0% to 95.7%) | 72.0% (62.5% to 81.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (45.3% to 55.0%) | 50.2% (45.9% to 54.5%) |
| More returns refused | 49.9% (45.0% to 54.7%) | 50.0% (45.7% to 54.3%) |
| More text by the customer | 51.2% (46.4% to 56.4%) | 50.8% (46.4% to 55.2%) |
| More conversations | 49.9% (45.0% to 54.7%) | 48.9% (44.6% to 53.3%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 109 | 0.70 (0.55 to 0.81) | 0.72 (0.57 to 0.82) | 0.41 (0.22 to 0.57) | 0.73 (0.59 to 0.82) |
| Runs into something told in words only | 93 | 0.70 (0.54 to 0.81) | 0.71 (0.56 to 0.82) | 0.36 (0.14 to 0.55) | 0.71 (0.56 to 0.82) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 15 | 0.59 (0.04 to 0.89) | 0.65 (0.16 to 0.91) | 0.61 (0.11 to 0.92) | 0.74 (0.31 to 0.95) |
| Runs into something never told | 145 | 0.71 (0.61 to 0.80) | 0.73 (0.62 to 0.80) | 0.69 (0.58 to 0.78) | 0.73 (0.63 to 0.81) |
| Runs into nothing | 5,506 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.73 to 0.76) | 0.83 (0.82 to 0.85) |
| False lead: told, but said to be over, or no problem here | 480 | 0.84 (0.80 to 0.88) | 0.84 (0.80 to 0.88) | 0.73 (0.66 to 0.77) | 0.84 (0.80 to 0.88) |
| Last contact by email | 2,044 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| Last contact by chat | 1,425 | 0.81 (0.78 to 0.83) | 0.82 (0.80 to 0.84) | 0.74 (0.71 to 0.77) | 0.82 (0.80 to 0.84) |
| Last contact by phone | 2,291 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 989 | 0.78 (0.75 to 0.81) | 0.80 (0.77 to 0.82) | 0.75 (0.71 to 0.78) | 0.80 (0.76 to 0.82) |
| 2 or 3 conversations | 1,566 | 0.82 (0.80 to 0.84) | 0.82 (0.80 to 0.84) | 0.76 (0.73 to 0.78) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 1,629 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.82 to 0.85) |
| 8 or more conversations | 1,576 | 0.87 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.75 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,141 | 0.84 (0.82 to 0.86) | 0.85 (0.82 to 0.87) | 0.74 (0.71 to 0.77) | 0.85 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 25 | 0.67 (0.27 to 0.86) | 0.72 (0.33 to 0.90) | 0.54 (-0.00 to 0.82) | 0.71 (0.32 to 0.89) |
| Never denied a return | 4,619 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,204 | 0.83 (0.81 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.74 to 0.80) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 9 | 0.62 | 0.63 | 0.85 | 0.63 |
| No approved return left unsent | 4,556 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 732 | 0.75 (0.71 to 0.79) | 0.76 (0.72 to 0.80) | 0.69 (0.65 to 0.74) | 0.76 (0.72 to 0.79) |
| Customer for a year or more | 5,028 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 340 | 0.72 (0.65 to 0.77) | 0.75 (0.70 to 0.80) | 0.62 (0.55 to 0.69) | 0.75 (0.69 to 0.80) |
| On sale for 3 months or more | 5,420 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 3,550 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 2,210 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 461 | 77.0% (72.9% to 80.8%) | 378 | 88.1% (84.4% to 91.3%) | 81.2% (77.0% to 85.2%) |
| told by photo only | 106 | 42.4% (33.5% to 52.0%) | 105 | 77.1% (68.2% to 84.8%) | 42.9% (33.8% to 52.4%) |
| told in words and by photo | 36 | 80.6% (64.9% to 92.1%) | 22 | 90.9% (72.2% to 100.0%) | 77.3% (56.6% to 90.9%) |
| never told | 140 | 2.9% (0.7% to 7.1%) | 0 | - | - |
| told less than 3 months ago | 48 | 68.8% (54.4% to 81.6%) | 24 | 100.0% (86.2% to 100.0%) | 83.3% (64.1% to 95.8%) |
| told 3 to 12 months ago | 137 | 75.2% (67.2% to 82.3%) | 116 | 87.9% (80.8% to 94.0%) | 69.0% (60.1% to 77.6%) |
| told 1 to 2 years ago | 137 | 70.1% (61.9% to 77.4%) | 117 | 85.5% (78.0% to 91.5%) | 80.3% (72.2% to 87.2%) |
| told more than 2 years ago | 281 | 70.1% (64.5% to 75.4%) | 248 | 83.9% (78.8% to 88.3%) | 70.6% (64.6% to 76.2%) |
| told by email | 241 | 69.7% (63.6% to 75.2%) | 213 | 84.0% (78.5% to 89.2%) | 69.0% (62.5% to 75.1%) |
| told by chat | 169 | 66.9% (59.3% to 74.0%) | 133 | 85.7% (78.8% to 91.7%) | 69.2% (60.9% to 76.7%) |
| told by phone | 193 | 76.7% (70.2% to 82.3%) | 159 | 88.7% (82.8% to 93.1%) | 81.8% (75.0% to 87.4%) |
| told no fact while being denied a return | 575 | 71.0% (67.1% to 74.6%) | 480 | 86.5% (83.1% to 89.4%) | 72.7% (68.3% to 76.5%) |
| told a fact while being denied a return (few) | 28 | 75.0% (56.6% to 89.3%) | 25 | 76.0% (56.0% to 92.0%) | 80.0% (60.9% to 92.0%) |
| told no fact about a return approved but never sent | 595 | 71.3% (67.5% to 74.8%) | 501 | 86.0% (82.7% to 89.0%) | 73.0% (69.0% to 76.8%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 101 | 70.3% (60.8% to 79.2%) | 89 | 87.6% (79.2% to 94.4%) | 76.4% (66.6% to 84.3%) |
| 2 or 3 conversations | 200 | 75.0% (68.6% to 81.0%) | 184 | 84.8% (78.9% to 89.7%) | 71.7% (64.8% to 78.3%) |
| 4 to 7 conversations | 179 | 70.4% (63.3% to 77.0%) | 148 | 85.8% (79.3% to 91.2%) | 79.0% (71.8% to 85.1%) |
| 8 or more conversations | 123 | 66.7% (57.7% to 75.0%) | 84 | 86.9% (78.0% to 94.0%) | 61.9% (51.2% to 71.5%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 49 | 10.2% (4.1% to 21.8%) | 31 | 64.5% (46.9% to 80.7%) | 83.9% (67.4% to 96.8%) | 96 | 1.0% (0.0% to 5.7%) |
| petite | 46 | 63.0% (47.8% to 77.8%) | 35 | 85.7% (70.6% to 97.1%) | 65.7% (49.1% to 80.0%) | 54 | 11.1% (3.6% to 22.3%) |
| tall | 43 | 65.1% (48.8% to 79.5%) | 30 | 80.0% (62.7% to 93.3%) | 66.7% (48.8% to 83.3%) | 32 | 0.0% (0.0% to 11.3%) |
| iphone_home | 35 | 74.3% (57.9% to 88.6%) | 33 | 93.9% (80.4% to 100.0%) | 97.0% (84.7% to 100.0%) | 47 | 0.0% (0.0% to 7.6%) |
| no_apps (few) | 26 | 92.3% (75.9% to 100.0%) | 26 | 100.0% (87.1% to 100.0%) | 96.2% (81.1% to 100.0%) | 14 | 7.1% (0.0% to 31.5%) |
| hates_assembly (few) | 25 | 48.0% (28.0% to 68.0%) | 24 | 70.8% (50.8% to 87.5%) | 58.3% (37.5% to 75.5%) | 9 | 0.0% |
| hates_synthetics (few) | 25 | 72.0% (52.1% to 88.0%) | 20 | 95.0% (76.4% to 100.0%) | 90.0% (69.9% to 100.0%) | 69 | 2.9% (0.0% to 10.0%) |
| wide_feet (few) | 24 | 100.0% (86.2% to 100.0%) | 20 | 90.0% (69.9% to 100.0%) | 70.0% (48.1% to 90.0%) | 28 | 7.1% (0.0% to 22.8%) |
| android_home (few) | 23 | 91.3% (73.2% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 37 | 0.0% (0.0% to 9.4%) |
| low_sugar (few) | 19 | 89.5% (68.6% to 100.0%) | 14 | 100.0% (78.5% to 100.0%) | 64.3% (35.7% to 85.7%) | 13 | 0.0% (0.0% to 24.2%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 19 | 0.0% (0.0% to 16.8%) |
| wool_itch (few) | 19 | 100.0% (83.2% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 53 | 0.0% (0.0% to 7.1%) |
| sleeps_hot (few) | 17 | 100.0% (81.6% to 100.0%) | 16 | 93.8% (71.7% to 100.0%) | 75.0% (50.0% to 93.8%) | 11 | 9.1% (0.0% to 37.7%) |
| tiny_counter (few) | 17 | 70.6% (46.9% to 88.4%) | 17 | 76.5% (52.7% to 94.1%) | 58.8% (35.3% to 82.3%) | 22 | 0.0% (0.0% to 14.9%) |
| vegan (few) | 16 | 100.0% (80.6% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 100.0% (74.1% to 100.0%) | 26 | 11.5% (0.0% to 29.0%) |
| helps_parent (few) | 15 | 13.3% (0.0% to 37.9%) | 13 | 61.5% (30.8% to 84.6%) | 46.2% (23.1% to 70.9%) | 28 | 0.0% (0.0% to 13.3%) |
| between_sizes (few) | 14 | 64.3% (35.7% to 85.7%) | 12 | 83.3% (55.2% to 100.0%) | 66.7% (39.1% to 91.7%) | 50 | 14.0% (5.5% to 26.2%) |
| no_outdoor_space (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 88.9% | 77.8% | 11 | 0.0% (0.0% to 25.9%) |
| partner_vetoes (few) | 13 | 53.8% (23.1% to 84.6%) | 7 | 100.0% | 71.4% | 42 | 0.0% (0.0% to 9.2%) |
| small_hands (few) | 13 | 76.9% (49.7% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 53.8% (23.1% to 76.9%) | 7 | 0.0% |
| induction_hob (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 63.6% (35.4% to 90.9%) | 17 | 0.0% (0.0% to 19.4%) |
| nickel_allergy (few) | 12 | 91.7% (64.6% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 50.0% (20.0% to 80.0%) | 10 | 0.0% (0.0% to 27.8%) |
| fragrance_sensitive (few) | 11 | 100.0% (74.1% to 100.0%) | 9 | 100.0% | 66.7% | 14 | 0.0% (0.0% to 22.8%) |
| no_plastic_food (few) | 10 | 100.0% (72.2% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 8 | 0.0% |
| back_injury (few) | 9 | 88.9% | 8 | 75.0% | 62.5% | 11 | 9.1% (0.0% to 37.7%) |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 10 | 0.0% (0.0% to 27.8%) |
| gluten_free (few) | 9 | 100.0% | 8 | 100.0% | 87.5% | 10 | 0.0% (0.0% to 27.8%) |
| one_event (few) | 9 | 11.1% | 9 | 88.9% | 44.4% | 19 | 0.0% (0.0% to 19.4%) |
| picky_cat (few) | 9 | 55.6% | 8 | 75.0% | 75.0% | 11 | 18.2% (0.0% to 48.3%) |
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
| old_tv (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 6 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 6 | 16.7% |
| wrist_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 5,468 | 98 | 0.954 (0.934 to 0.971) | 61.2% (50.9% to 71.3%) | 1.0% (0.8% to 1.3%) |
| twins | 1,010 | 505 | 0.927 (0.911 to 0.943) | 73.1% (69.0% to 77.0%) | 3.2% (1.8% to 5.1%) |

### What the photos add

Everyday orders with a photo in view, 2,210: ranking score 0.768 (0.747 to 0.788) with photos, 0.774 (0.754 to 0.794) without, difference -0.006 (-0.013 to -0.000).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 378 | 88.1% (84.4% to 91.3%) | 88.1% (84.4% to 91.3%) | +0.0 (-1.3 to +1.3) |
| told by photo only | 105 | 77.1% (68.2% to 84.8%) | 59.1% (49.5% to 68.6%) | +18.1 (+9.5 to +26.7) |
| told in words and by photo (few) | 22 | 90.9% (72.2% to 100.0%) | 90.9% (72.2% to 100.0%) | +0.0 (-16.8 to +16.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 142 | 100 | -0.00 (-0.14 to +0.12) | +0.05 (-0.05 to +0.16) | +0.00 (-0.10 to +0.11) |
| twins, over or somebody else's, against all others | 142 | 363 | -0.12 (-0.24 to -0.01) | -0.03 (-0.11 to +0.06) | -0.07 (-0.15 to +0.02) |
| twins, over | 72 | 100 | -0.10 (-0.25 to +0.06) | +0.07 (-0.05 to +0.19) | -0.02 (-0.13 to +0.10) |
| twins, somebody else's | 70 | 100 | +0.09 (-0.08 to +0.28) | +0.04 (-0.11 to +0.18) | +0.02 (-0.12 to +0.17) |
| twins, no problem with this product | 263 | 100 | +0.16 (+0.03 to +0.31) | +0.11 (+0.01 to +0.22) | +0.10 (-0.01 to +0.21) |
| everyday, any | 446 | 4784 | +0.09 (+0.02 to +0.16) | +0.03 (-0.03 to +0.08) | +0.03 (-0.03 to +0.09) |
| everyday, over | 15 | 4784 | -0.05 (-0.35 to +0.28) | +0.13 (-0.07 to +0.38) | +0.07 (-0.14 to +0.31) |
| everyday, no problem with this product | 433 | 4784 | +0.09 (+0.02 to +0.17) | +0.03 (-0.03 to +0.09) | +0.03 (-0.03 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 6,770 | 0 | 0 | 47,019,877 | 5,238 | 41,501 | 0.64 |
| test | tables | 6,775 | 0 | 0 | 28,232,967 | 3,274 | 24,889 | 0.48 |
| test | no_photos | 2,607 | 0 | 0 | 23,719,169 | 7,753 | 39,861 | 0.58 |
| past | messy | 3,454 | 0 | 0 | 14,619,641 | 3,177 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KEG54S7CXTE | Women's Long Cotton Nightgown | 40% | 43% | 48% | 42% | 69% | yes |
| Twins: told by photo only | K2NFX4Q47H2 | Fleece Pullover Hoodie | 27% | 24% | 33% | 23% | 50% | yes |
| Twins: told something that is no problem with this product | KAKKECJCJTJ | Women's Petite Straight Jeans | 23% | 22% | 21% | 20% | 16% | no |
| Twins: told only old news or somebody else's problem | KQYPZC2AHW6 | 4K Indoor/Outdoor Security Camera | 10% | 11% | 15% | 10% | 6% | no |
| Twins: told nothing on the subject | K3HGKNNVYK6 | Wireless All-in-One Inkjet Printer | 10% | 9% | 15% | 9% | 6% | no |
| Everyday: runs into something told in words | K93GKA725SR | Women's Cotton Leggings, 2-Pack | 43% | 47% | 42% | 41% | 71% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 25% | 31% | yes |
| Everyday: runs into something never told | KKQC7228WK5 | Action Camera, 4K60, Waterproof | 19% | 21% | 27% | 20% | 64% | no |
| Everyday: a false lead | KKDVN34RCC4 | Wool Watch Cap | 9% | 10% | 13% | 10% | 6% | no |
| Everyday: runs into nothing and came back | K5MGXYYANMB | High-Visibility Safety Vest, Class 2 | 14% | 15% | 20% | 14% | 20% | yes |
| Everyday: runs into nothing and was kept | KQ6JGPWHKWW | Hand Mixer, 5 Speed | 11% | 13% | 11% | 12% | 6% | no |
| All test orders: the customer told a fact while being denied a return | KP7K9TY22FN | Giant Breed Orthopedic Bed, 54 in | 18% | 23% | 21% | 23% | 28% | no |
