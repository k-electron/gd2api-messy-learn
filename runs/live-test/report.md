# Report: live-test

> **PROVISIONAL: 10,226 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 5,220 of 9,410 past orders.**

Made 2026-12-31 16:49 UTC from 10,226 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.084 (-0.091 to -0.076), n = 8,712 of 3,612 customers<br>What M1 can show is limited: 167 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.011 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.084 (-0.092 to -0.076), n = 8,712 of 3,612 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 8,712 of 3,612 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.003 to +0.001). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.019), n = 8,712 of 3,612 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.1% (84.2% to 89.6%), n = 598<br>Google minus GBM, hard twins: right twins +8.4 (+4.8 to +12.0) points, n = 598<br>Hard pairs whose other customer told of something harmless here, 392: Google 85.5% (81.6% to 89.0%), GBM 77.5% (73.2% to 81.9%).<br>Hard pairs whose other customer told of something over, and said so, 107: Google 91.6% (84.8% to 96.3%), GBM 82.2% (73.8% to 89.7%).<br>Of these, an agent answered that it does not stand in the way, 55: Google 89.1% (78.2% to 96.4%), GBM 74.6% (61.7% to 85.5%).<br>Of these, an agent did not answer that it does not stand in the way, 52: Google 94.2% (84.4% to 100.0%), GBM 90.4% (79.4% to 98.1%).<br>Hard pairs whose other customer told of somebody else's problem, 99: Google 88.9% (81.2% to 95.0%), GBM 79.8% (70.9% to 86.9%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (3.0 to 3.6) points, n = 8,712 of 3,612 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+3.0 to +3.6) points, n = 8,712 of 3,612 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.5% (69.8% to 86.0%), n = 107<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 62.6% (53.2% to 72.0%), n = 107<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +15.9 (+8.4 to +23.4) points, n = 107<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 107 pairs: 78.5% (69.8% to 86.0%) with photos, 62.6% (53.2% to 72.0%) without. The photos move Google from the wrong customer to the right one in 18 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 72 pairs remain without the 35 in which a customer's words describe another view than the picture: 76.4% (65.4% to 86.1%) with photos, 58.3% (46.8% to 69.4%) without. The photos move Google from the wrong customer to the right one in 14 pairs and from the right one to the wrong one in 1.<br>All 117 hard pairs told by photo only: 79.5% (71.3% to 86.3%) with photos, 64.1% (55.1% to 72.7%) without. The photos move Google from the wrong customer to the right one in 19 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.3% (45.2% to 63.0%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.006 (-0.113 to 0.103), n = 159 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.002), n = 8,712 of 3,612 customers<br>The gain is too small to matter. |

## Everyday orders: 8,712, of 3,612 customers

Orders of one customer are alike, so they tell as much as 5,451 independent orders would about the true odds, and as 7,833 about what came back.

14.1% (13.3% to 14.8%) came back. Saying that of every order would give a log loss of 0.407 (0.393 to 0.420).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.828 (0.819 to 0.837) | 0.744 (0.729 to 0.760) | 0.358 (0.345 to 0.372) | 0.4 (0.2 to 0.7) | +0.3 (+0.0 to +0.6) |
| GBM | 0.839 (0.830 to 0.847) | 0.749 (0.734 to 0.764) | 0.356 (0.343 to 0.370) | 0.5 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google | 0.755 (0.744 to 0.766) | 0.722 (0.706 to 0.738) | 0.377 (0.364 to 0.390) | 3.3 (3.0 to 3.6) | +3.3 (+3.0 to +3.6) |
| GBM + Google | 0.838 (0.830 to 0.846) | 0.749 (0.733 to 0.764) | 0.357 (0.344 to 0.370) | 0.6 (0.4 to 0.8) | -0.0 (-0.3 to +0.2) |
| GBM, same formula without Google | 0.839 (0.830 to 0.847) | 0.749 (0.734 to 0.764) | 0.356 (0.343 to 0.370) | 0.5 (0.4 to 0.8) | -0.1 (-0.4 to +0.2) |
| GBM, tables only | 0.839 (0.830 to 0.847) | 0.747 (0.732 to 0.762) | 0.357 (0.344 to 0.371) | 0.4 (0.3 to 0.7) | +0.3 (-0.0 to +0.5) |
| GBM told the facts by hand | 0.840 (0.832 to 0.848) | 0.752 (0.737 to 0.768) | 0.354 (0.341 to 0.368) | 0.5 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google, tables only | 0.779 (0.769 to 0.790) | 0.725 (0.710 to 0.742) | 0.368 (0.355 to 0.381) | 1.1 (0.9 to 1.4) | +1.0 (+0.7 to +1.3) |
| Average of GBM and Google | 0.813 (0.804 to 0.822) | 0.740 (0.724 to 0.756) | 0.362 (0.349 to 0.374) | 1.7 (1.4 to 2.0) | +1.7 (+1.4 to +2.0) |
| The product's past return rate | 0.766 (0.755 to 0.777) | 0.720 (0.704 to 0.736) | 0.369 (0.356 to 0.383) | 0.2 (0.2 to 0.6) | +0.1 (-0.3 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.807 (0.793 to 0.821) | 0.319 (0.305 to 0.332) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.013 to -0.008) | -0.005 (-0.008 to -0.002) | +0.002 (+0.001 to +0.004) |
| Regression minus Google | +0.073 (+0.065 to +0.081) | +0.022 (+0.014 to +0.029) | -0.018 (-0.022 to -0.014) |
| Regression minus GBM + Google | -0.010 (-0.013 to -0.007) | -0.005 (-0.008 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.084 (+0.076 to +0.091) | +0.027 (+0.019 to +0.033) | -0.021 (-0.025 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.083 (-0.090 to -0.076) | -0.026 (-0.032 to -0.020) | +0.020 (+0.016 to +0.024) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (15.1% to 16.6%) | 28.3% (27.3% to 29.2%) | 46.6% (45.6% to 47.6%) |
| GBM | 16.4% (15.7% to 17.2%) | 28.9% (27.9% to 29.8%) | 47.7% (46.6% to 48.7%) |
| Google | 14.4% (13.6% to 15.1%) | 26.2% (25.1% to 27.2%) | 43.9% (42.7% to 45.0%) |
| GBM + Google | 16.5% (15.8% to 17.4%) | 28.8% (27.8% to 29.7%) | 47.5% (46.6% to 48.6%) |
| GBM, same formula without Google | 16.4% (15.7% to 17.2%) | 28.9% (27.9% to 29.8%) | 47.7% (46.6% to 48.7%) |
| GBM, tables only | 16.2% (15.4% to 16.9%) | 28.4% (27.5% to 29.4%) | 47.1% (46.1% to 48.1%) |
| GBM told the facts by hand | 16.8% (16.1% to 17.6%) | 29.0% (28.1% to 30.0%) | 47.8% (46.8% to 48.9%) |
| Google, tables only | 15.0% (14.3% to 15.8%) | 26.6% (25.6% to 27.5%) | 44.5% (43.4% to 45.6%) |
| Average of GBM and Google | 16.0% (15.2% to 16.7%) | 27.7% (26.8% to 28.8%) | 46.4% (45.2% to 47.4%) |
| The product's past return rate | 13.1% (12.3% to 13.9%) | 24.4% (23.5% to 25.4%) | 42.9% (41.9% to 44.1%) |
| True odds (the ceiling) | 25.0% (24.5% to 25.5%) | 39.2% (38.5% to 39.9%) | 56.7% (56.0% to 57.5%) |

## Twin orders: 1,514, of 1,514 customers

25.8% (23.6% to 27.7%) came back. Saying that of every order would give a log loss of 0.571 (0.548 to 0.592).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.532 (0.501 to 0.562) | 0.638 (0.608 to 0.668) | 0.582 (0.546 to 0.617) | 8.5 (8.0 to 9.1) | -8.4 (-9.0 to -7.9) |
| GBM | 0.666 (0.639 to 0.691) | 0.677 (0.648 to 0.707) | 0.550 (0.517 to 0.582) | 6.7 (6.2 to 7.3) | -6.7 (-7.3 to -6.2) |
| Google | 0.660 (0.634 to 0.685) | 0.671 (0.642 to 0.701) | 0.600 (0.571 to 0.629) | 8.5 (7.8 to 9.8) | +8.5 (+7.5 to +9.6) |
| GBM + Google | 0.714 (0.690 to 0.736) | 0.693 (0.664 to 0.723) | 0.537 (0.505 to 0.567) | 5.7 (5.2 to 6.3) | -5.7 (-6.3 to -5.2) |
| GBM, same formula without Google | 0.666 (0.639 to 0.691) | 0.677 (0.648 to 0.707) | 0.552 (0.518 to 0.584) | 7.1 (6.6 to 7.6) | -7.1 (-7.6 to -6.6) |
| GBM, tables only | 0.539 (0.507 to 0.569) | 0.633 (0.604 to 0.663) | 0.585 (0.548 to 0.621) | 8.8 (8.3 to 9.4) | -8.8 (-9.3 to -8.2) |
| GBM told the facts by hand | 0.790 (0.771 to 0.807) | 0.721 (0.692 to 0.751) | 0.512 (0.484 to 0.539) | 1.5 (1.0 to 2.1) | -1.5 (-2.1 to -0.9) |
| Google, tables only | 0.529 (0.495 to 0.561) | 0.633 (0.604 to 0.664) | 0.582 (0.546 to 0.616) | 7.3 (6.7 to 8.0) | -6.7 (-7.3 to -6.1) |
| Average of GBM and Google | 0.706 (0.683 to 0.728) | 0.689 (0.660 to 0.719) | 0.529 (0.503 to 0.555) | 2.8 (2.2 to 3.5) | +0.9 (+0.2 to +1.6) |
| The product's past return rate | 0.484 (0.452 to 0.516) | 0.617 (0.587 to 0.646) | 0.591 (0.553 to 0.627) | 8.8 (8.3 to 9.4) | -8.8 (-9.4 to -8.3) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.780 (0.754 to 0.806) | 0.472 (0.444 to 0.499) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.133 (-0.149 to -0.118) | -0.040 (-0.053 to -0.026) | +0.032 (+0.024 to +0.039) |
| Regression minus Google | -0.128 (-0.161 to -0.093) | -0.034 (-0.065 to -0.002) | -0.018 (-0.054 to +0.016) |
| Regression minus GBM + Google | -0.181 (-0.199 to -0.163) | -0.056 (-0.073 to -0.039) | +0.045 (+0.035 to +0.054) |
| GBM minus Google | +0.006 (-0.023 to +0.036) | +0.006 (-0.022 to +0.033) | -0.050 (-0.082 to -0.019) |
| GBM minus GBM + Google | -0.048 (-0.054 to -0.042) | -0.016 (-0.022 to -0.010) | +0.013 (+0.009 to +0.017) |
| Google minus GBM + Google | -0.054 (-0.080 to -0.029) | -0.022 (-0.044 to +0.001) | +0.062 (+0.035 to +0.092) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.8% (7.8% to 9.7%) | 17.4% (16.1% to 18.6%) | 30.9% (29.4% to 32.5%) |
| GBM | 10.0% (9.1% to 10.9%) | 19.7% (18.6% to 21.0%) | 35.9% (34.1% to 37.2%) |
| Google | 8.5% (7.6% to 9.2%) | 17.4% (16.3% to 18.5%) | 31.8% (30.3% to 33.3%) |
| GBM + Google | 11.0% (10.1% to 11.9%) | 20.3% (19.1% to 21.4%) | 36.6% (35.2% to 38.0%) |
| GBM, same formula without Google | 10.0% (9.1% to 10.9%) | 19.7% (18.6% to 21.0%) | 35.9% (34.1% to 37.2%) |
| GBM, tables only | 8.7% (7.8% to 9.7%) | 17.4% (15.9% to 18.6%) | 31.6% (30.1% to 33.3%) |
| GBM told the facts by hand | 11.7% (10.9% to 12.4%) | 22.6% (21.6% to 23.6%) | 39.3% (38.0% to 40.6%) |
| Google, tables only | 8.2% (7.3% to 9.3%) | 17.3% (15.8% to 18.5%) | 32.4% (30.6% to 33.8%) |
| Average of GBM and Google | 11.2% (10.4% to 12.1%) | 19.5% (18.4% to 20.8%) | 34.3% (32.8% to 35.7%) |
| The product's past return rate | 8.5% (7.9% to 9.1%) | 16.4% (15.5% to 17.2%) | 29.9% (28.7% to 31.1%) |
| True odds (the ceiling) | 14.6% (14.2% to 15.1%) | 26.6% (25.9% to 27.3%) | 46.2% (45.1% to 47.1%) |

## Twins: 757 pairs, 598 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 598 | All pairs, 757 | The other customer told something that is no problem with this product, 392 | The other customer told only of something that is over, and said so, 107 | The other customer told only of somebody else's problem, 99 | The other customer told nothing on the subject, 159 |
|---|---|---|---|---|---|---|
| Regression | 54.9% (50.8% to 58.9%) | 51.2% (47.7% to 54.8%) | 54.3% (49.4% to 59.2%) | 57.0% (46.7% to 66.0%) | 54.5% (44.8% to 64.6%) | 37.7% (30.2% to 45.9%) |
| GBM | 78.8% (75.3% to 81.9%) | 74.1% (70.9% to 77.3%) | 77.5% (73.2% to 81.6%) | 82.2% (73.8% to 89.7%) | 79.8% (70.9% to 86.9%) | 56.6% (48.4% to 64.1%) |
| Google | 87.1% (84.2% to 89.6%) | 86.4% (83.8% to 88.8%) | 85.5% (81.6% to 89.0%) | 91.6% (84.8% to 96.3%) | 88.9% (81.2% to 95.0%) | 83.7% (77.1% to 89.3%) |
| GBM + Google | 86.5% (83.5% to 89.1%) | 84.0% (81.2% to 86.5%) | 85.5% (81.6% to 89.0%) | 86.9% (79.2% to 93.5%) | 89.9% (82.4% to 95.0%) | 74.8% (67.3% to 81.2%) |
| GBM, same formula without Google | 78.8% (75.3% to 81.9%) | 74.1% (70.9% to 77.3%) | 77.5% (73.2% to 81.6%) | 82.2% (73.8% to 89.7%) | 79.8% (70.9% to 86.9%) | 56.6% (48.4% to 64.1%) |
| GBM, tables only | 55.4% (51.3% to 59.4%) | 51.0% (47.4% to 54.5%) | 52.8% (47.9% to 57.7%) | 62.6% (52.3% to 71.2%) | 57.6% (47.5% to 67.7%) | 34.6% (27.6% to 42.3%) |
| GBM told the facts by hand | 94.3% (92.2% to 96.2%) | 93.8% (91.8% to 95.5%) | 97.2% (95.0% to 98.7%) | 79.4% (70.8% to 86.9%) | 99.0% (94.5% to 100.0%) | 91.8% (86.5% to 95.6%) |
| Google, tables only | 55.7% (51.7% to 59.9%) | 52.0% (48.4% to 55.6%) | 52.5% (47.6% to 57.5%) | 63.5% (54.1% to 72.9%) | 59.6% (49.8% to 69.7%) | 38.4% (30.8% to 46.1%) |
| Average of GBM and Google | 88.6% (85.8% to 91.1%) | 87.2% (84.6% to 89.6%) | 87.0% (83.3% to 90.3%) | 92.5% (85.9% to 97.2%) | 90.9% (83.6% to 96.0%) | 81.8% (74.8% to 87.4%) |
| The product's past return rate | 50.0% (46.0% to 54.0%) | 50.0% (46.5% to 53.5%) | 50.0% (45.1% to 54.9%) | 50.0% (40.7% to 59.3%) | 50.0% (40.3% to 59.7%) | 50.0% (42.3% to 57.7%) |
| True odds (the ceiling) | 97.5% (95.9% to 98.7%) | 97.6% (96.3% to 98.6%) | 98.0% (96.0% to 99.2%) | 99.1% (94.9% to 100.0%) | 93.9% (87.4% to 98.0%) | 98.1% (94.6% to 100.0%) |
| Google, no photos | 83.8% (80.6% to 86.6%) | 82.3% (79.4% to 84.9%) | 81.4% (77.2% to 85.2%) | 89.7% (82.5% to 95.3%) | 86.9% (78.8% to 92.9%) | 76.7% (69.6% to 83.7%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.1% to 54.1%) | 50.1% (46.6% to 53.7%) |
| More returns refused | 49.9% (45.9% to 53.9%) | 50.0% (46.5% to 53.5%) |
| More text by the customer | 51.9% (47.9% to 55.9%) | 50.9% (47.4% to 54.5%) |
| More conversations | 51.0% (47.0% to 55.0%) | 50.4% (46.8% to 53.9%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 167 | 0.71 (0.60 to 0.79) | 0.74 (0.63 to 0.82) | 0.35 (0.19 to 0.49) | 0.75 (0.64 to 0.83) |
| Runs into something told in words only | 141 | 0.70 (0.57 to 0.80) | 0.72 (0.60 to 0.82) | 0.30 (0.13 to 0.47) | 0.73 (0.60 to 0.82) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 22 | 0.67 (0.34 to 0.87) | 0.74 (0.43 to 0.91) | 0.61 (0.24 to 0.83) | 0.81 (0.55 to 0.95) |
| Runs into something never told | 229 | 0.74 (0.66 to 0.80) | 0.74 (0.66 to 0.81) | 0.70 (0.62 to 0.78) | 0.75 (0.67 to 0.81) |
| Runs into nothing | 8,316 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 717 | 0.85 (0.81 to 0.87) | 0.85 (0.82 to 0.87) | 0.72 (0.68 to 0.76) | 0.84 (0.81 to 0.87) |
| Last contact by email | 3,096 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 2,147 | 0.81 (0.79 to 0.83) | 0.83 (0.81 to 0.84) | 0.74 (0.71 to 0.76) | 0.83 (0.81 to 0.84) |
| Last contact by phone | 3,469 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,477 | 0.78 (0.75 to 0.80) | 0.79 (0.77 to 0.82) | 0.74 (0.71 to 0.77) | 0.79 (0.77 to 0.82) |
| 2 or 3 conversations | 2,368 | 0.82 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.75 (0.73 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 2,472 | 0.82 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| 8 or more conversations | 2,395 | 0.87 (0.85 to 0.88) | 0.88 (0.86 to 0.89) | 0.78 (0.76 to 0.79) | 0.88 (0.86 to 0.89) |
| Was denied a return before | 1,748 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.75 (0.72 to 0.77) | 0.85 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 42 | 0.64 (0.36 to 0.81) | 0.72 (0.48 to 0.87) | 0.59 (0.31 to 0.77) | 0.72 (0.47 to 0.86) |
| Never denied a return | 6,964 | 0.82 (0.81 to 0.83) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.84) |
| Had an approved return that was never sent | 1,813 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.80) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 14 | 0.57 (0.09 to 0.88) | 0.67 (0.23 to 0.94) | 0.78 (0.49 to 0.99) | 0.71 (0.31 to 0.96) |
| No approved return left unsent | 6,899 | 0.83 (0.82 to 0.84) | 0.83 (0.83 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.83 to 0.84) |
| Customer for less than a year | 1,099 | 0.76 (0.73 to 0.79) | 0.77 (0.74 to 0.80) | 0.71 (0.67 to 0.74) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 7,613 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 524 | 0.70 (0.65 to 0.75) | 0.74 (0.69 to 0.78) | 0.61 (0.56 to 0.66) | 0.74 (0.69 to 0.78) |
| On sale for 3 months or more | 8,188 | 0.84 (0.83 to 0.84) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 5,346 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 3,366 | 0.84 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.76 (0.74 to 0.78) | 0.85 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 695 | 75.5% (72.1% to 78.8%) | 566 | 88.7% (85.8% to 91.2%) | 81.8% (78.4% to 84.8%) |
| told by photo only | 165 | 43.0% (35.7% to 50.7%) | 161 | 77.0% (69.9% to 83.2%) | 46.6% (38.5% to 54.7%) |
| told in words and by photo | 51 | 74.5% (61.1% to 86.0%) | 30 | 93.3% (78.7% to 100.0%) | 76.7% (59.1% to 90.0%) |
| never told | 223 | 2.2% (0.4% to 5.1%) | 0 | - | - |
| told less than 3 months ago | 62 | 69.3% (56.9% to 80.7%) | 32 | 96.9% (84.3% to 100.0%) | 84.4% (68.2% to 96.9%) |
| told 3 to 12 months ago | 210 | 71.9% (65.3% to 77.9%) | 175 | 89.7% (84.3% to 93.7%) | 72.6% (65.5% to 78.9%) |
| told 1 to 2 years ago | 202 | 69.8% (63.1% to 76.5%) | 173 | 85.0% (78.9% to 90.2%) | 79.2% (72.5% to 85.0%) |
| told more than 2 years ago | 437 | 68.4% (63.9% to 72.7%) | 377 | 84.6% (80.6% to 88.1%) | 71.6% (66.9% to 76.1%) |
| told by email | 366 | 67.2% (61.9% to 71.9%) | 317 | 85.2% (80.8% to 89.3%) | 70.0% (64.7% to 75.1%) |
| told by chat | 245 | 64.1% (57.8% to 70.1%) | 193 | 85.0% (79.2% to 89.6%) | 70.0% (63.1% to 76.7%) |
| told by phone | 300 | 77.0% (71.8% to 81.9%) | 247 | 89.1% (84.6% to 92.7%) | 82.6% (77.4% to 87.0%) |
| told no fact while being denied a return | 861 | 69.5% (66.2% to 72.5%) | 714 | 86.7% (84.0% to 89.1%) | 73.8% (70.5% to 77.2%) |
| told a fact while being denied a return | 50 | 72.0% (58.0% to 84.0%) | 43 | 81.4% (67.4% to 93.0%) | 79.1% (64.8% to 90.7%) |
| told no fact about a return approved but never sent | 897 | 69.7% (66.5% to 72.7%) | 747 | 86.8% (84.1% to 89.2%) | 73.9% (70.5% to 77.0%) |
| told a fact about a return approved but never sent (few) | 14 | 64.3% (37.9% to 86.7%) | 10 | 60.0% (30.0% to 90.0%) | 90.0% (59.6% to 100.0%) |
| 1 conversation | 149 | 71.1% (63.1% to 77.8%) | 133 | 86.5% (79.6% to 91.7%) | 78.2% (70.4% to 85.0%) |
| 2 or 3 conversations | 293 | 74.7% (69.5% to 79.5%) | 267 | 86.1% (81.5% to 89.9%) | 71.9% (66.2% to 77.1%) |
| 4 to 7 conversations | 277 | 67.9% (62.1% to 73.3%) | 227 | 87.7% (82.8% to 92.1%) | 78.8% (73.1% to 84.1%) |
| 8 or more conversations | 192 | 63.0% (55.6% to 69.9%) | 130 | 84.6% (77.4% to 90.8%) | 66.1% (57.7% to 73.9%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 73 | 9.6% (4.0% to 18.5%) | 41 | 68.3% (53.0% to 80.5%) | 87.8% (74.5% to 97.6%) | 153 | 1.3% (0.0% to 7.0%) |
| petite | 65 | 58.5% (46.2% to 70.6%) | 47 | 87.2% (74.8% to 95.7%) | 68.1% (53.2% to 80.8%) | 77 | 10.4% (3.9% to 19.3%) |
| tall | 57 | 63.2% (49.7% to 75.0%) | 36 | 83.3% (68.1% to 94.4%) | 72.2% (56.0% to 86.1%) | 49 | 2.0% (0.0% to 10.7%) |
| iphone_home | 51 | 78.4% (65.4% to 88.2%) | 46 | 89.1% (77.0% to 97.8%) | 95.7% (85.5% to 100.0%) | 72 | 1.4% (0.0% to 7.5%) |
| hates_assembly | 44 | 54.5% (40.1% to 68.3%) | 43 | 74.4% (59.8% to 86.1%) | 67.4% (52.5% to 81.4%) | 17 | 0.0% (0.0% to 18.4%) |
| hates_synthetics | 40 | 70.0% (54.4% to 82.9%) | 34 | 91.2% (77.0% to 100.0%) | 85.3% (69.9% to 97.1%) | 101 | 4.0% (0.9% to 9.8%) |
| android_home | 36 | 88.9% (74.7% to 97.2%) | 32 | 93.8% (79.8% to 100.0%) | 96.9% (84.3% to 100.0%) | 56 | 0.0% (0.0% to 6.4%) |
| wool_itch | 36 | 91.7% (78.2% to 100.0%) | 27 | 96.3% (81.7% to 100.0%) | 55.6% (37.0% to 74.1%) | 75 | 1.3% (0.0% to 7.2%) |
| no_apps | 35 | 94.3% (81.4% to 100.0%) | 35 | 100.0% (90.1% to 100.0%) | 97.1% (85.5% to 100.0%) | 20 | 5.0% (0.0% to 23.6%) |
| wide_feet | 34 | 100.0% (89.6% to 100.0%) | 26 | 92.3% (75.9% to 100.0%) | 65.4% (46.2% to 84.6%) | 43 | 9.3% (2.2% to 21.8%) |
| tiny_counter (few) | 27 | 59.3% (40.7% to 77.8%) | 26 | 76.9% (58.0% to 92.3%) | 73.1% (53.9% to 88.5%) | 32 | 0.0% (0.0% to 10.7%) |
| sleeps_hot (few) | 26 | 96.2% (81.1% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 75.0% (54.2% to 91.7%) | 15 | 6.7% (0.0% to 29.8%) |
| vegan (few) | 25 | 92.0% (75.0% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 100.0% (80.6% to 100.0%) | 42 | 9.5% (2.3% to 22.1%) |
| helps_parent (few) | 23 | 8.7% (0.0% to 26.8%) | 21 | 57.1% (36.5% to 81.0%) | 52.4% (32.4% to 71.7%) | 40 | 0.0% (0.0% to 9.6%) |
| low_sugar (few) | 23 | 87.0% (67.9% to 100.0%) | 18 | 100.0% (82.4% to 100.0%) | 66.7% (43.8% to 88.9%) | 20 | 0.0% (0.0% to 16.8%) |
| partner_vetoes (few) | 23 | 34.8% (16.0% to 56.5%) | 15 | 93.3% (70.2% to 100.0%) | 73.3% (48.0% to 93.3%) | 58 | 0.0% (0.0% to 7.0%) |
| small_hands (few) | 23 | 78.3% (58.1% to 95.7%) | 22 | 86.4% (66.7% to 100.0%) | 63.6% (43.0% to 81.8%) | 11 | 0.0% (0.0% to 25.9%) |
| between_sizes (few) | 22 | 68.2% (45.5% to 86.4%) | 19 | 84.2% (62.4% to 100.0%) | 73.7% (51.2% to 89.5%) | 73 | 12.3% (4.2% to 22.6%) |
| no_drilling (few) | 22 | 100.0% (85.1% to 100.0%) | 20 | 95.0% (76.4% to 100.0%) | 75.0% (53.1% to 90.0%) | 24 | 0.0% (0.0% to 13.8%) |
| induction_hob (few) | 20 | 100.0% (83.9% to 100.0%) | 19 | 100.0% (83.2% to 100.0%) | 52.6% (31.6% to 73.8%) | 25 | 0.0% (0.0% to 13.8%) |
| fragrance_sensitive (few) | 18 | 94.4% (74.2% to 100.0%) | 14 | 100.0% (78.5% to 100.0%) | 64.3% (38.8% to 85.7%) | 19 | 0.0% (0.0% to 17.6%) |
| no_outdoor_space (few) | 17 | 100.0% (81.6% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 84.6% (57.8% to 100.0%) | 19 | 0.0% (0.0% to 16.8%) |
| no_plastic_food (few) | 17 | 100.0% (81.6% to 100.0%) | 16 | 93.8% (71.7% to 100.0%) | 87.5% (64.0% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| back_injury (few) | 14 | 92.9% (68.5% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 61.5% (30.8% to 84.6%) | 19 | 10.5% (0.0% to 31.4%) |
| nickel_allergy (few) | 14 | 92.9% (68.5% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 41.7% (16.7% to 68.0%) | 11 | 0.0% (0.0% to 25.9%) |
| big_dog (few) | 13 | 84.6% (57.8% to 100.0%) | 12 | 75.0% (46.8% to 91.9%) | 58.3% (25.0% to 83.3%) | 13 | 0.0% (0.0% to 24.2%) |
| gluten_free (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 81.8% (52.3% to 100.0%) | 15 | 0.0% (0.0% to 20.4%) |
| old_wiring (few) | 12 | 41.7% (16.7% to 68.0%) | 12 | 83.3% (55.2% to 100.0%) | 66.7% (39.1% to 91.7%) | 13 | 0.0% (0.0% to 22.8%) |
| one_event (few) | 12 | 16.7% (0.0% to 44.8%) | 12 | 75.0% (46.8% to 100.0%) | 41.7% (16.7% to 75.0%) | 24 | 0.0% (0.0% to 15.5%) |
| picky_cat (few) | 11 | 54.5% (27.3% to 81.8%) | 10 | 70.0% (39.7% to 100.0%) | 80.0% (49.0% to 100.0%) | 16 | 12.5% (0.0% to 37.0%) |
| heavy_chewer (few) | 10 | 70.0% (39.7% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 50.0% (20.0% to 80.0%) | 19 | 5.3% (0.0% to 24.6%) |
| low_vision (few) | 10 | 70.0% (39.7% to 100.0%) | 9 | 77.8% | 55.6% | 16 | 0.0% (0.0% to 20.4%) |
| narrow_feet (few) | 10 | 70.0% (39.7% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 50.0% (20.0% to 80.0%) | 22 | 0.0% (0.0% to 15.5%) |
| small_apartment (few) | 10 | 70.0% (39.7% to 100.0%) | 9 | 88.9% | 88.9% | 19 | 5.3% (0.0% to 24.6%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 5 | 0.0% |
| noise_sensitive (few) | 8 | 75.0% | 7 | 85.7% | 57.1% | 14 | 0.0% (0.0% to 21.5%) |
| mouthing_toddler (few) | 7 | 42.9% | 7 | 71.4% | 85.7% | 16 | 0.0% (0.0% to 21.5%) |
| big_head (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 8 | 37.5% |
| no_caffeine (few) | 3 | 66.7% | 3 | 33.3% | 66.7% | 6 | 0.0% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 10 | 0.0% (0.0% to 27.8%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 10 | 10.0% (0.0% to 40.4%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 6 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 8,268 | 154 | 0.947 (0.929 to 0.962) | 56.5% (47.8% to 65.1%) | 1.0% (0.8% to 1.2%) |
| twins | 1,514 | 757 | 0.931 (0.918 to 0.944) | 72.3% (68.8% to 75.3%) | 2.9% (1.8% to 4.4%) |

### What the photos add

Everyday orders with a photo in view, 3,366: ranking score 0.761 (0.744 to 0.777) with photos, 0.771 (0.755 to 0.787) without, difference -0.010 (-0.015 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 566 | 88.7% (85.8% to 91.2%) | 88.5% (85.6% to 91.0%) | +0.2 (-0.7 to +1.1) |
| told by photo only | 161 | 77.0% (69.9% to 83.2%) | 58.4% (50.7% to 66.5%) | +18.6 (+11.8 to +25.2) |
| told in words and by photo | 30 | 93.3% (78.7% to 100.0%) | 93.3% (78.7% to 100.0%) | +0.0 (-13.1 to +13.1) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 206 | 159 | -0.01 (-0.12 to +0.10) | +0.01 (-0.08 to +0.10) | -0.04 (-0.13 to +0.05) |
| twins, over or somebody else's, against all others | 206 | 551 | -0.09 (-0.18 to -0.00) | -0.07 (-0.14 to +0.00) | -0.11 (-0.18 to -0.04) |
| twins, over | 107 | 159 | -0.03 (-0.15 to +0.10) | +0.05 (-0.06 to +0.15) | -0.03 (-0.13 to +0.07) |
| twins, somebody else's | 99 | 159 | +0.02 (-0.11 to +0.15) | -0.04 (-0.15 to +0.07) | -0.04 (-0.16 to +0.07) |
| twins, no problem with this product | 392 | 159 | +0.12 (+0.02 to +0.22) | +0.11 (+0.02 to +0.20) | +0.10 (+0.01 to +0.19) |
| everyday, any | 664 | 7227 | +0.08 (+0.02 to +0.13) | +0.04 (-0.01 to +0.08) | +0.04 (-0.01 to +0.08) |
| everyday, over | 27 | 7227 | +0.09 (-0.15 to +0.31) | +0.20 (+0.01 to +0.40) | +0.15 (-0.01 to +0.31) |
| everyday, no problem with this product | 641 | 7227 | +0.08 (+0.01 to +0.14) | +0.04 (-0.02 to +0.08) | +0.04 (-0.01 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 10,228 | 0 | 0 | 71,322,716 | 5,276 | 41,510 | 0.63 |
| test | tables | 10,229 | 0 | 0 | 42,704,405 | 3,293 | 25,240 | 0.48 |
| test | no_photos | 3,964 | 0 | 0 | 36,212,175 | 7,870 | 39,870 | 0.58 |
| past | messy | 5,220 | 0 | 0 | 22,051,118 | 3,184 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KGQBVNCNXGW | Women's Button-Front Knit Top, 3/4 Sleeve | 14% | 21% | 46% | 24% | 49% | no |
| Twins: told by photo only | K7V2KNSEPJF | Reversible Belt with Metal Buckle | 13% | 13% | 31% | 15% | 34% | no |
| Twins: told something that is no problem with this product | KFTYDD92MHS | Belgian Linen Duvet Cover Set, King | 18% | 18% | 19% | 18% | 9% | no |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 16% | 26% | no |
| Twins: told nothing on the subject | KSGHKRY7AMZ | Ergonomic Mesh Office Chair with Headrest | 13% | 12% | 15% | 12% | 9% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 32% | 70% | yes |
| Everyday: runs into something a photo showed | KBMQFGM5AJE | Gold-Tone Hoop Earrings, 3 Pairs | 6% | 6% | 37% | 8% | 16% | no |
| Everyday: runs into something never told | KN87K78Z99M | Memory Foam House Slippers | 25% | 22% | 28% | 22% | 44% | yes |
| Everyday: a false lead | KZQMV6XTAYY | Women's Half-Zip Fleece Pullover | 24% | 19% | 13% | 18% | 24% | no |
| Everyday: runs into nothing and came back | KP9668N9H6A | Over-Ear Noise Cancelling Headphones, Series 2 | 14% | 15% | 20% | 15% | 17% | yes |
| Everyday: runs into nothing and was kept | K54P9MK3JFB | Cordless Stick Vacuum, 60 min Runtime | 14% | 17% | 11% | 16% | 16% | no |
| All test orders: the customer told a fact while being denied a return | KHEPFQW248M | Packable Rain Jacket, Taped Seams | 35% | 33% | 23% | 31% | 4% | no |
