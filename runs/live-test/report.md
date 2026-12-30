# Report: live-test

> **PROVISIONAL: 6,719 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 3,432 of 9,410 past orders.**

Made 2026-12-30 15:18 UTC from 6,719 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.080 (-0.089 to -0.071), n = 5,717 of 2,909 customers<br>What M1 can show is limited: 109 of these orders (1.9% (1.5% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.079 (-0.089 to -0.070), n = 5,717 of 2,909 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 5,717 of 2,909 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.003). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.031 to -0.018), n = 5,717 of 2,909 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.3% (83.7% to 90.3%), n = 401<br>Google minus GBM, hard twins: right twins +9.2 (+4.5 to +13.9) points, n = 401<br>Hard pairs whose other customer told of something harmless here, 260: Google 84.6% (79.7% to 88.8%), GBM 76.5% (71.0% to 81.5%).<br>Hard pairs whose other customer told of something over, and said so, 71: Google 95.8% (88.3% to 100.0%), GBM 80.3% (69.6% to 88.7%).<br>Of these, an agent answered that it does not stand in the way, 40: Google 95.0% (83.5% to 100.0%), GBM 75.0% (59.8% to 87.5%).<br>Of these, an agent did not answer that it does not stand in the way, 31: Google 96.8% (83.8% to 100.0%), GBM 87.1% (71.2% to 96.8%).<br>Hard pairs whose other customer told of somebody else's problem, 70: Google 88.6% (79.0% to 95.7%), GBM 81.4% (70.8% to 90.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.0 to 3.8) points, n = 5,717 of 2,909 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.0 to +3.8) points, n = 5,717 of 2,909 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 79.0% (67.4% to 88.7%), n = 62<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 66.1% (53.2% to 77.4%), n = 62<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +12.9 (+3.4 to +22.6) points, n = 62<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 62 pairs: 79.0% (67.4% to 88.7%) with photos, 66.1% (53.2% to 77.4%) without. The photos move Google from the wrong customer to the right one in 9 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 38 pairs remain without the 24 in which a customer's words describe another view than the picture: 76.3% (60.8% to 89.5%) with photos, 63.2% (47.3% to 79.0%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1.<br>All 71 hard pairs told by photo only: 81.7% (71.2% to 90.1%) with photos, 69.0% (57.5% to 78.9%) without. The photos move Google from the wrong customer to the right one in 10 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 56.3% (44.8% to 67.2%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.005 (-0.138 to 0.129), n = 100 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.002 to +0.003), n = 5,717 of 2,909 customers<br>The gain is too small to matter. |

## Everyday orders: 5,717, of 2,909 customers

Orders of one customer are alike, so they tell as much as 4,120 independent orders would about the true odds, and as 5,341 about what came back.

14.0% (13.1% to 14.9%) came back. Saying that of every order would give a log loss of 0.405 (0.388 to 0.422).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.825 (0.815 to 0.836) | 0.745 (0.727 to 0.763) | 0.356 (0.341 to 0.372) | 0.4 (0.3 to 0.8) | +0.4 (+0.0 to +0.7) |
| GBM | 0.836 (0.826 to 0.846) | 0.750 (0.731 to 0.767) | 0.354 (0.339 to 0.371) | 0.4 (0.2 to 0.8) | +0.2 (-0.1 to +0.5) |
| Google | 0.756 (0.742 to 0.769) | 0.724 (0.704 to 0.742) | 0.374 (0.359 to 0.390) | 3.4 (3.0 to 3.8) | +3.4 (+3.0 to +3.8) |
| GBM + Google | 0.835 (0.825 to 0.845) | 0.750 (0.732 to 0.767) | 0.355 (0.339 to 0.371) | 0.8 (0.5 to 1.1) | -0.5 (-0.9 to -0.2) |
| GBM, same formula without Google | 0.836 (0.826 to 0.846) | 0.750 (0.731 to 0.767) | 0.355 (0.339 to 0.371) | 1.0 (0.7 to 1.3) | -0.7 (-1.0 to -0.4) |
| GBM, tables only | 0.835 (0.825 to 0.845) | 0.747 (0.729 to 0.764) | 0.356 (0.340 to 0.372) | 0.4 (0.3 to 0.8) | +0.3 (-0.0 to +0.7) |
| GBM told the facts by hand | 0.838 (0.828 to 0.848) | 0.754 (0.735 to 0.771) | 0.352 (0.337 to 0.368) | 0.4 (0.3 to 0.8) | +0.2 (-0.1 to +0.5) |
| Google, tables only | 0.781 (0.768 to 0.793) | 0.728 (0.709 to 0.747) | 0.365 (0.349 to 0.382) | 1.2 (0.9 to 1.6) | +1.1 (+0.7 to +1.5) |
| Average of GBM and Google | 0.812 (0.800 to 0.823) | 0.741 (0.723 to 0.759) | 0.359 (0.344 to 0.375) | 1.8 (1.5 to 2.2) | +1.8 (+1.5 to +2.1) |
| The product's past return rate | 0.765 (0.751 to 0.778) | 0.722 (0.703 to 0.741) | 0.366 (0.351 to 0.383) | 0.2 (0.2 to 0.6) | +0.1 (-0.3 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.812 (0.796 to 0.828) | 0.315 (0.300 to 0.331) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.014 to -0.007) | -0.004 (-0.008 to -0.001) | +0.002 (+0.000 to +0.004) |
| Regression minus Google | +0.069 (+0.060 to +0.079) | +0.022 (+0.013 to +0.031) | -0.018 (-0.023 to -0.013) |
| Regression minus GBM + Google | -0.010 (-0.014 to -0.006) | -0.005 (-0.009 to -0.001) | +0.002 (-0.000 to +0.004) |
| GBM minus Google | +0.080 (+0.071 to +0.089) | +0.026 (+0.017 to +0.036) | -0.020 (-0.025 to -0.015) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | -0.000 (-0.002 to +0.001) | -0.000 (-0.001 to +0.001) |
| Google minus GBM + Google | -0.079 (-0.089 to -0.070) | -0.027 (-0.036 to -0.018) | +0.020 (+0.014 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.6% (14.6% to 16.4%) | 27.8% (26.7% to 29.0%) | 46.2% (44.9% to 47.5%) |
| GBM | 16.1% (15.2% to 17.1%) | 28.4% (27.3% to 29.6%) | 47.0% (45.8% to 48.4%) |
| Google | 14.2% (13.2% to 15.2%) | 26.2% (24.9% to 27.4%) | 43.5% (42.2% to 44.9%) |
| GBM + Google | 16.2% (15.3% to 17.2%) | 28.5% (27.3% to 29.6%) | 47.2% (46.0% to 48.5%) |
| GBM, same formula without Google | 16.1% (15.2% to 17.1%) | 28.4% (27.3% to 29.6%) | 47.0% (45.8% to 48.4%) |
| GBM, tables only | 16.0% (15.0% to 16.9%) | 28.1% (26.9% to 29.2%) | 46.8% (45.4% to 48.1%) |
| GBM told the facts by hand | 16.7% (15.8% to 17.6%) | 28.7% (27.6% to 29.9%) | 47.4% (46.2% to 48.7%) |
| Google, tables only | 15.2% (14.2% to 16.1%) | 26.3% (25.2% to 27.6%) | 44.5% (43.1% to 45.9%) |
| Average of GBM and Google | 16.0% (15.0% to 16.9%) | 27.3% (26.2% to 28.6%) | 46.1% (44.8% to 47.4%) |
| The product's past return rate | 13.1% (12.2% to 14.1%) | 23.9% (22.8% to 25.1%) | 42.8% (41.4% to 44.3%) |
| True odds (the ceiling) | 25.0% (24.3% to 25.6%) | 39.1% (38.3% to 40.0%) | 56.6% (55.8% to 57.5%) |

## Twin orders: 1,002, of 1,002 customers

26.4% (23.8% to 28.8%) came back. Saying that of every order would give a log loss of 0.577 (0.551 to 0.602).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.529 (0.489 to 0.567) | 0.622 (0.586 to 0.658) | 0.599 (0.555 to 0.642) | 8.5 (7.9 to 9.3) | -8.5 (-9.2 to -7.8) |
| GBM | 0.665 (0.633 to 0.695) | 0.665 (0.629 to 0.701) | 0.566 (0.525 to 0.607) | 6.9 (6.2 to 7.6) | -6.9 (-7.6 to -6.2) |
| Google | 0.640 (0.606 to 0.672) | 0.672 (0.636 to 0.707) | 0.610 (0.574 to 0.644) | 9.4 (8.4 to 10.8) | +9.2 (+7.8 to +10.5) |
| GBM + Google | 0.707 (0.677 to 0.734) | 0.680 (0.645 to 0.717) | 0.557 (0.517 to 0.596) | 6.9 (6.2 to 7.5) | -6.9 (-7.5 to -6.2) |
| GBM, same formula without Google | 0.665 (0.633 to 0.695) | 0.665 (0.629 to 0.701) | 0.573 (0.530 to 0.615) | 8.3 (7.6 to 8.9) | -8.3 (-8.9 to -7.6) |
| GBM, tables only | 0.533 (0.491 to 0.570) | 0.617 (0.582 to 0.654) | 0.602 (0.557 to 0.646) | 8.9 (8.3 to 9.6) | -8.9 (-9.6 to -8.2) |
| GBM told the facts by hand | 0.793 (0.770 to 0.814) | 0.714 (0.678 to 0.751) | 0.522 (0.489 to 0.555) | 1.7 (1.2 to 2.5) | -1.7 (-2.4 to -1.0) |
| Google, tables only | 0.527 (0.484 to 0.567) | 0.621 (0.583 to 0.657) | 0.598 (0.553 to 0.641) | 7.0 (6.3 to 7.9) | -6.5 (-7.3 to -5.8) |
| Average of GBM and Google | 0.694 (0.663 to 0.723) | 0.686 (0.652 to 0.722) | 0.537 (0.507 to 0.567) | 2.9 (2.3 to 3.9) | +1.1 (+0.2 to +2.0) |
| The product's past return rate | 0.487 (0.445 to 0.526) | 0.601 (0.565 to 0.637) | 0.607 (0.562 to 0.650) | 8.8 (8.0 to 9.5) | -8.8 (-9.5 to -8.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.783 (0.750 to 0.814) | 0.475 (0.443 to 0.509) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.136 (-0.156 to -0.117) | -0.043 (-0.059 to -0.028) | +0.033 (+0.024 to +0.042) |
| Regression minus Google | -0.112 (-0.156 to -0.067) | -0.050 (-0.087 to -0.014) | -0.011 (-0.057 to +0.033) |
| Regression minus GBM + Google | -0.178 (-0.201 to -0.156) | -0.059 (-0.076 to -0.041) | +0.042 (+0.032 to +0.052) |
| GBM minus Google | +0.025 (-0.012 to +0.060) | -0.007 (-0.041 to +0.026) | -0.044 (-0.086 to -0.006) |
| GBM minus GBM + Google | -0.042 (-0.047 to -0.037) | -0.015 (-0.020 to -0.011) | +0.009 (+0.006 to +0.011) |
| Google minus GBM + Google | -0.067 (-0.101 to -0.032) | -0.009 (-0.039 to +0.023) | +0.053 (+0.015 to +0.093) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.9% (8.0% to 10.4%) | 17.7% (16.0% to 19.1%) | 30.3% (28.4% to 32.1%) |
| GBM | 10.3% (9.2% to 11.3%) | 20.7% (19.2% to 22.0%) | 35.3% (33.2% to 37.1%) |
| Google | 7.9% (6.9% to 8.9%) | 17.1% (15.7% to 18.5%) | 31.6% (29.6% to 33.2%) |
| GBM + Google | 10.9% (10.0% to 12.0%) | 21.0% (19.6% to 22.3%) | 36.4% (34.5% to 38.1%) |
| GBM, same formula without Google | 10.3% (9.2% to 11.3%) | 20.7% (19.2% to 22.0%) | 35.3% (33.2% to 37.1%) |
| GBM, tables only | 9.6% (8.2% to 10.5%) | 17.2% (15.6% to 18.9%) | 30.8% (28.7% to 32.6%) |
| GBM told the facts by hand | 11.7% (10.8% to 12.7%) | 22.5% (21.2% to 23.7%) | 39.4% (37.8% to 41.1%) |
| Google, tables only | 8.6% (7.3% to 9.7%) | 17.0% (15.6% to 18.8%) | 31.7% (29.7% to 33.7%) |
| Average of GBM and Google | 11.5% (10.2% to 12.3%) | 19.7% (18.1% to 21.0%) | 34.2% (32.2% to 35.8%) |
| The product's past return rate | 8.7% (8.1% to 9.5%) | 16.4% (15.4% to 17.4%) | 29.7% (28.3% to 31.3%) |
| True odds (the ceiling) | 14.6% (14.1% to 15.2%) | 26.5% (25.7% to 27.5%) | 46.0% (44.7% to 47.2%) |

## Twins: 501 pairs, 401 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 401 | All pairs, 501 | The other customer told something that is no problem with this product, 260 | The other customer told only of something that is over, and said so, 71 | The other customer told only of somebody else's problem, 70 | The other customer told nothing on the subject, 100 |
|---|---|---|---|---|---|---|
| Regression | 52.4% (47.5% to 57.4%) | 49.3% (44.9% to 53.9%) | 52.3% (46.2% to 58.5%) | 53.5% (42.0% to 64.8%) | 51.4% (40.0% to 64.3%) | 37.0% (28.0% to 46.8%) |
| GBM | 78.0% (73.8% to 82.0%) | 73.0% (69.0% to 76.8%) | 76.5% (71.0% to 81.3%) | 80.3% (69.6% to 88.7%) | 81.4% (70.8% to 90.0%) | 53.0% (43.0% to 63.0%) |
| Google | 87.3% (83.7% to 90.3%) | 86.0% (82.7% to 89.0%) | 84.6% (79.7% to 88.8%) | 95.8% (88.3% to 100.0%) | 88.6% (79.0% to 95.7%) | 81.0% (72.2% to 88.0%) |
| GBM + Google | 84.3% (80.4% to 87.8%) | 81.4% (77.8% to 84.8%) | 81.9% (76.8% to 86.5%) | 85.9% (76.0% to 93.0%) | 91.4% (82.5% to 97.1%) | 70.0% (60.0% to 79.0%) |
| GBM, same formula without Google | 78.0% (73.8% to 82.0%) | 73.0% (69.0% to 76.8%) | 76.5% (71.0% to 81.3%) | 80.3% (69.6% to 88.7%) | 81.4% (70.8% to 90.0%) | 53.0% (43.0% to 63.0%) |
| GBM, tables only | 54.4% (49.5% to 59.4%) | 50.3% (45.9% to 54.7%) | 51.9% (45.8% to 58.1%) | 59.2% (47.5% to 70.4%) | 58.6% (45.7% to 70.0%) | 34.0% (25.5% to 43.7%) |
| GBM told the facts by hand | 94.0% (91.2% to 96.3%) | 93.4% (90.9% to 95.4%) | 97.7% (95.1% to 99.2%) | 76.1% (65.0% to 84.5%) | 98.6% (92.3% to 100.0%) | 91.0% (83.8% to 96.0%) |
| Google, tables only | 56.4% (51.4% to 61.1%) | 52.3% (47.9% to 56.6%) | 51.5% (45.4% to 57.6%) | 67.6% (56.1% to 77.5%) | 62.9% (51.1% to 74.3%) | 36.0% (27.0% to 46.0%) |
| Average of GBM and Google | 88.8% (85.3% to 91.8%) | 86.4% (83.0% to 89.2%) | 86.5% (81.8% to 90.8%) | 94.4% (86.4% to 98.6%) | 91.4% (82.5% to 97.1%) | 77.0% (67.8% to 85.0%) |
| The product's past return rate | 50.0% (45.1% to 54.9%) | 50.0% (45.6% to 54.4%) | 50.0% (44.0% to 56.0%) | 50.0% (38.7% to 61.3%) | 50.0% (38.6% to 61.4%) | 50.0% (40.4% to 59.6%) |
| True odds (the ceiling) | 97.5% (95.5% to 99.0%) | 97.8% (96.1% to 99.0%) | 98.1% (95.6% to 99.6%) | 98.6% (92.4% to 100.0%) | 94.3% (86.2% to 98.6%) | 99.0% (94.5% to 100.0%) |
| Google, no photos | 84.8% (80.9% to 88.0%) | 82.2% (78.6% to 85.6%) | 81.2% (76.0% to 86.2%) | 94.4% (86.4% to 98.6%) | 88.6% (79.0% to 95.7%) | 72.0% (62.5% to 81.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (45.2% to 55.0%) | 50.2% (45.8% to 54.6%) |
| More returns refused | 49.9% (45.0% to 54.8%) | 50.0% (45.6% to 54.4%) |
| More text by the customer | 51.2% (46.4% to 56.2%) | 50.8% (46.3% to 55.1%) |
| More conversations | 50.1% (45.2% to 55.0%) | 49.1% (44.8% to 53.5%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 109 | 0.70 (0.55 to 0.81) | 0.72 (0.57 to 0.82) | 0.41 (0.22 to 0.57) | 0.73 (0.58 to 0.83) |
| Runs into something told in words only | 93 | 0.70 (0.54 to 0.81) | 0.71 (0.56 to 0.82) | 0.36 (0.14 to 0.55) | 0.72 (0.56 to 0.83) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 15 | 0.59 (0.04 to 0.89) | 0.65 (0.16 to 0.91) | 0.61 (0.11 to 0.92) | 0.68 (0.18 to 0.94) |
| Runs into something never told | 145 | 0.71 (0.61 to 0.80) | 0.73 (0.62 to 0.80) | 0.69 (0.58 to 0.78) | 0.73 (0.62 to 0.81) |
| Runs into nothing | 5,463 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 474 | 0.84 (0.80 to 0.87) | 0.84 (0.80 to 0.87) | 0.73 (0.67 to 0.77) | 0.84 (0.80 to 0.87) |
| Last contact by email | 2,028 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| Last contact by chat | 1,410 | 0.81 (0.79 to 0.83) | 0.82 (0.80 to 0.84) | 0.74 (0.71 to 0.77) | 0.82 (0.80 to 0.84) |
| Last contact by phone | 2,279 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.74 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 982 | 0.78 (0.75 to 0.81) | 0.80 (0.77 to 0.82) | 0.75 (0.71 to 0.78) | 0.80 (0.77 to 0.82) |
| 2 or 3 conversations | 1,553 | 0.82 (0.80 to 0.84) | 0.82 (0.80 to 0.84) | 0.76 (0.73 to 0.78) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 1,616 | 0.82 (0.80 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.73 to 0.78) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 1,566 | 0.87 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.75 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,134 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.74 (0.71 to 0.77) | 0.85 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 25 | 0.67 (0.27 to 0.86) | 0.72 (0.33 to 0.90) | 0.54 (-0.00 to 0.82) | 0.72 (0.33 to 0.90) |
| Never denied a return | 4,583 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,195 | 0.83 (0.81 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.80) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 9 | 0.62 | 0.63 | 0.85 | 0.63 |
| No approved return left unsent | 4,522 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 725 | 0.76 (0.71 to 0.79) | 0.76 (0.72 to 0.80) | 0.70 (0.65 to 0.74) | 0.76 (0.72 to 0.80) |
| Customer for a year or more | 4,992 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 337 | 0.72 (0.65 to 0.77) | 0.75 (0.69 to 0.80) | 0.62 (0.54 to 0.68) | 0.75 (0.69 to 0.80) |
| On sale for 3 months or more | 5,380 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 3,523 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 2,194 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 458 | 76.9% (72.7% to 80.5%) | 375 | 88.3% (84.6% to 91.5%) | 81.3% (77.1% to 85.1%) |
| told by photo only | 105 | 42.9% (33.3% to 53.3%) | 104 | 76.9% (68.0% to 84.6%) | 42.3% (32.7% to 51.9%) |
| told in words and by photo | 36 | 80.6% (64.9% to 92.1%) | 22 | 90.9% (72.2% to 100.0%) | 77.3% (56.6% to 90.9%) |
| never told | 140 | 2.9% (0.7% to 7.1%) | 0 | - | - |
| told less than 3 months ago | 48 | 68.8% (54.4% to 81.6%) | 24 | 100.0% (86.2% to 100.0%) | 83.3% (64.1% to 95.8%) |
| told 3 to 12 months ago | 136 | 75.0% (66.9% to 82.3%) | 115 | 87.8% (80.6% to 93.0%) | 68.7% (59.7% to 76.5%) |
| told 1 to 2 years ago | 137 | 70.1% (61.9% to 77.4%) | 117 | 85.5% (78.0% to 91.5%) | 80.3% (72.2% to 87.2%) |
| told more than 2 years ago | 278 | 70.1% (64.5% to 75.4%) | 245 | 84.1% (79.0% to 89.0%) | 70.6% (64.6% to 76.3%) |
| told by email | 239 | 69.9% (63.8% to 75.3%) | 211 | 83.9% (78.3% to 88.6%) | 68.7% (62.1% to 74.6%) |
| told by chat | 168 | 66.7% (58.8% to 73.5%) | 132 | 85.6% (78.6% to 91.7%) | 68.9% (60.6% to 76.5%) |
| told by phone | 192 | 76.6% (70.1% to 82.3%) | 158 | 89.2% (83.5% to 93.7%) | 82.3% (75.6% to 88.0%) |
| told no fact while being denied a return | 571 | 70.9% (67.0% to 74.6%) | 476 | 86.6% (83.2% to 89.7%) | 72.7% (68.5% to 76.7%) |
| told a fact while being denied a return (few) | 28 | 75.0% (56.6% to 89.3%) | 25 | 76.0% (56.0% to 92.0%) | 80.0% (60.9% to 92.0%) |
| told no fact about a return approved but never sent | 591 | 71.2% (67.4% to 74.8%) | 497 | 86.1% (82.8% to 89.1%) | 73.0% (69.0% to 76.9%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 100 | 71.0% (61.5% to 79.0%) | 88 | 87.5% (79.0% to 94.3%) | 76.1% (66.3% to 85.2%) |
| 2 or 3 conversations | 198 | 74.8% (68.3% to 80.3%) | 182 | 84.6% (78.7% to 89.6%) | 71.4% (64.5% to 78.0%) |
| 4 to 7 conversations | 178 | 70.2% (63.1% to 76.8%) | 147 | 86.4% (79.9% to 91.8%) | 79.6% (72.4% to 85.7%) |
| 8 or more conversations | 123 | 66.7% (57.7% to 75.0%) | 84 | 86.9% (78.0% to 94.0%) | 61.9% (51.2% to 71.5%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 49 | 10.2% (4.1% to 21.8%) | 31 | 64.5% (46.9% to 80.7%) | 83.9% (67.4% to 96.8%) | 93 | 1.1% (0.0% to 5.9%) |
| petite | 45 | 64.4% (49.7% to 79.2%) | 34 | 85.3% (69.9% to 97.1%) | 64.7% (47.1% to 82.3%) | 54 | 11.1% (3.6% to 22.3%) |
| tall | 43 | 65.1% (48.8% to 79.5%) | 30 | 80.0% (62.7% to 93.3%) | 66.7% (48.8% to 83.3%) | 32 | 0.0% (0.0% to 11.3%) |
| iphone_home | 34 | 73.5% (56.9% to 88.2%) | 32 | 93.8% (79.8% to 100.0%) | 96.9% (84.3% to 100.0%) | 46 | 0.0% (0.0% to 7.7%) |
| no_apps (few) | 26 | 92.3% (75.9% to 100.0%) | 26 | 100.0% (87.1% to 100.0%) | 96.2% (81.1% to 100.0%) | 14 | 7.1% (0.0% to 31.5%) |
| hates_assembly (few) | 25 | 48.0% (28.0% to 68.0%) | 24 | 70.8% (50.8% to 87.5%) | 58.3% (37.5% to 75.5%) | 9 | 0.0% |
| hates_synthetics (few) | 25 | 72.0% (52.1% to 88.0%) | 20 | 95.0% (76.4% to 100.0%) | 90.0% (69.9% to 100.0%) | 69 | 2.9% (0.0% to 10.0%) |
| wide_feet (few) | 24 | 100.0% (86.2% to 100.0%) | 20 | 90.0% (69.9% to 100.0%) | 70.0% (48.1% to 90.0%) | 28 | 7.1% (0.0% to 22.8%) |
| android_home (few) | 23 | 91.3% (73.2% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 37 | 0.0% (0.0% to 9.4%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 19 | 0.0% (0.0% to 16.8%) |
| wool_itch (few) | 19 | 100.0% (83.2% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 50 | 0.0% (0.0% to 7.6%) |
| low_sugar (few) | 18 | 88.9% (67.2% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 61.5% (30.8% to 84.6%) | 13 | 0.0% (0.0% to 24.2%) |
| tiny_counter (few) | 17 | 70.6% (46.9% to 88.4%) | 17 | 76.5% (52.7% to 94.1%) | 58.8% (35.3% to 82.3%) | 22 | 0.0% (0.0% to 14.9%) |
| sleeps_hot (few) | 16 | 100.0% (80.6% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 80.0% (54.8% to 100.0%) | 11 | 9.1% (0.0% to 37.7%) |
| vegan (few) | 16 | 100.0% (80.6% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 100.0% (74.1% to 100.0%) | 25 | 12.0% (0.0% to 30.0%) |
| helps_parent (few) | 15 | 13.3% (0.0% to 37.9%) | 13 | 61.5% (30.8% to 84.6%) | 46.2% (23.1% to 70.9%) | 28 | 0.0% (0.0% to 13.3%) |
| between_sizes (few) | 14 | 64.3% (35.7% to 85.7%) | 12 | 83.3% (55.2% to 100.0%) | 66.7% (39.1% to 91.7%) | 49 | 14.3% (6.0% to 26.7%) |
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
| everyday | 5,428 | 98 | 0.954 (0.933 to 0.970) | 61.2% (50.9% to 71.3%) | 1.0% (0.8% to 1.3%) |
| twins | 1,002 | 501 | 0.927 (0.909 to 0.942) | 73.0% (69.0% to 76.8%) | 3.2% (1.8% to 5.1%) |

### What the photos add

Everyday orders with a photo in view, 2,194: ranking score 0.768 (0.748 to 0.787) with photos, 0.775 (0.755 to 0.792) without, difference -0.007 (-0.013 to -0.000).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 375 | 88.3% (84.6% to 91.5%) | 88.3% (84.6% to 91.5%) | +0.0 (-1.3 to +1.3) |
| told by photo only | 104 | 76.9% (68.0% to 84.6%) | 58.7% (49.0% to 67.7%) | +18.3 (+9.6 to +26.9) |
| told in words and by photo (few) | 22 | 90.9% (72.2% to 100.0%) | 90.9% (72.2% to 100.0%) | +0.0 (-16.8 to +16.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 141 | 100 | -0.00 (-0.13 to +0.13) | +0.05 (-0.06 to +0.15) | -0.00 (-0.11 to +0.10) |
| twins, over or somebody else's, against all others | 141 | 360 | -0.13 (-0.24 to -0.01) | -0.04 (-0.12 to +0.05) | -0.07 (-0.16 to +0.01) |
| twins, over | 71 | 100 | -0.10 (-0.25 to +0.05) | +0.06 (-0.05 to +0.18) | -0.02 (-0.13 to +0.09) |
| twins, somebody else's | 70 | 100 | +0.09 (-0.08 to +0.28) | +0.04 (-0.11 to +0.18) | +0.02 (-0.12 to +0.17) |
| twins, no problem with this product | 260 | 100 | +0.17 (+0.04 to +0.30) | +0.11 (+0.01 to +0.22) | +0.10 (-0.01 to +0.21) |
| everyday, any | 441 | 4749 | +0.09 (+0.03 to +0.17) | +0.03 (-0.02 to +0.09) | +0.03 (-0.02 to +0.10) |
| everyday, over | 15 | 4749 | -0.05 (-0.34 to +0.27) | +0.13 (-0.09 to +0.37) | +0.07 (-0.14 to +0.29) |
| everyday, no problem with this product | 428 | 4749 | +0.10 (+0.03 to +0.17) | +0.03 (-0.02 to +0.09) | +0.03 (-0.02 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 6,723 | 0 | 0 | 46,680,369 | 5,244 | 41,484 | 0.64 |
| test | tables | 6,720 | 0 | 0 | 27,987,505 | 3,278 | 24,889 | 0.48 |
| test | no_photos | 2,587 | 0 | 0 | 23,481,492 | 7,753 | 39,844 | 0.58 |
| past | messy | 3,432 | 0 | 0 | 14,559,040 | 3,186 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KEG54S7CXTE | Women's Long Cotton Nightgown | 40% | 43% | 48% | 44% | 69% | yes |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 21% | 26% | no |
| Twins: told something that is no problem with this product | KSDCQEAZC5V | 14K Gold Pendant Necklace, 18 in Chain | 10% | 9% | 21% | 9% | 12% | no |
| Twins: told only old news or somebody else's problem | KH44CZAYRKH | Wet Cat Food Variety Pack, 24 x 3 oz | 4% | 4% | 15% | 5% | 2% | no |
| Twins: told nothing on the subject | K3HGKNNVYK6 | Wireless All-in-One Inkjet Printer | 10% | 9% | 15% | 9% | 6% | no |
| Everyday: runs into something told in words | K93GKA725SR | Women's Cotton Leggings, 2-Pack | 43% | 47% | 42% | 42% | 71% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 26% | 31% | yes |
| Everyday: runs into something never told | KKQC7228WK5 | Action Camera, 4K60, Waterproof | 19% | 21% | 27% | 20% | 64% | no |
| Everyday: a false lead | KKDVN34RCC4 | Wool Watch Cap | 9% | 10% | 13% | 10% | 6% | no |
| Everyday: runs into nothing and came back | KN8FGVYAHE3 | Women's Half-Zip Fleece Pullover | 26% | 23% | 20% | 21% | 23% | yes |
| Everyday: runs into nothing and was kept | KM7JMVDD6P2 | Men's Woven Boxers, 6-Pack | 11% | 9% | 11% | 9% | 12% | no |
| All test orders: the customer told a fact while being denied a return | KP7K9TY22FN | Giant Breed Orthopedic Bed, 54 in | 18% | 23% | 21% | 24% | 28% | no |
