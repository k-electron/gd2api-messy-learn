# Report: live-test

> **PROVISIONAL: 12,248 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 6,297 of 9,410 past orders.**

Made 2027-01-01 09:02 UTC from 12,248 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.083 (-0.090 to -0.076), n = 10,434 of 3,909 customers<br>What M1 can show is limited: 193 of these orders (1.8% (1.6% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.015) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.083 (-0.090 to -0.076), n = 10,434 of 3,909 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 10,434 of 3,909 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.003). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.020), n = 10,434 of 3,909 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.7% (83.0% to 88.2%), n = 714<br>Google minus GBM, hard twins: right twins +6.7 (+3.4 to +10.1) points, n = 714<br>Hard pairs whose other customer told of something harmless here, 465: Google 83.7% (80.0% to 86.7%), GBM 77.6% (73.6% to 81.3%).<br>Hard pairs whose other customer told of something over, and said so, 124: Google 91.1% (84.8% to 96.0%), GBM 82.3% (74.6% to 88.7%).<br>Of these, an agent answered that it does not stand in the way, 65: Google 89.2% (79.4% to 95.4%), GBM 75.4% (63.7% to 84.6%).<br>Of these, an agent did not answer that it does not stand in the way, 59: Google 93.2% (83.8% to 98.3%), GBM 89.8% (79.5% to 96.6%).<br>Hard pairs whose other customer told of somebody else's problem, 125: Google 88.0% (81.1% to 93.6%), GBM 80.8% (73.0% to 88.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.2 (2.9 to 3.5) points, n = 10,434 of 3,909 customers<br>Google, everyday: too high (+) or too low (-) by +3.2 (+2.9 to +3.5) points, n = 10,434 of 3,909 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.5% (70.4% to 86.0%), n = 121<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.2% (52.3% to 69.4%), n = 121<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.4 (+9.8 to +24.8) points, n = 121<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 121 pairs: 78.5% (70.4% to 86.0%) with photos, 61.2% (52.3% to 69.4%) without. The photos move Google from the wrong customer to the right one in 23 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 82 pairs remain without the 39 in which a customer's words describe another view than the picture: 78.0% (68.0% to 86.6%) with photos, 58.5% (47.6% to 69.5%) without. The photos move Google from the wrong customer to the right one in 17 pairs and from the right one to the wrong one in 1.<br>All 132 hard pairs told by photo only: 79.5% (71.9% to 86.4%) with photos, 62.1% (53.6% to 70.5%) without. The photos move Google from the wrong customer to the right one in 25 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.2% (45.7% to 62.4%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.013 (-0.085 to 0.109), n = 193 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 10,434 of 3,909 customers<br>The gain is too small to matter. |

## Everyday orders: 10,434, of 3,909 customers

Orders of one customer are alike, so they tell as much as 6,194 independent orders would about the true odds, and as 9,249 about what came back.

14.1% (13.4% to 14.8%) came back. Saying that of every order would give a log loss of 0.406 (0.394 to 0.419).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.831 (0.822 to 0.838) | 0.744 (0.731 to 0.758) | 0.358 (0.346 to 0.369) | 0.3 (0.2 to 0.6) | +0.2 (-0.0 to +0.5) |
| GBM | 0.840 (0.832 to 0.847) | 0.749 (0.735 to 0.762) | 0.356 (0.344 to 0.368) | 0.5 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google | 0.757 (0.747 to 0.767) | 0.723 (0.710 to 0.737) | 0.376 (0.364 to 0.387) | 3.2 (2.9 to 3.5) | +3.2 (+2.9 to +3.5) |
| GBM + Google | 0.839 (0.831 to 0.847) | 0.749 (0.735 to 0.762) | 0.356 (0.344 to 0.368) | 0.5 (0.4 to 0.8) | +0.0 (-0.2 to +0.3) |
| GBM, same formula without Google | 0.840 (0.832 to 0.847) | 0.749 (0.735 to 0.762) | 0.356 (0.344 to 0.368) | 0.5 (0.3 to 0.7) | +0.0 (-0.2 to +0.3) |
| GBM, tables only | 0.840 (0.832 to 0.847) | 0.747 (0.734 to 0.760) | 0.357 (0.345 to 0.369) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| GBM told the facts by hand | 0.841 (0.833 to 0.848) | 0.751 (0.738 to 0.765) | 0.354 (0.342 to 0.366) | 0.5 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google, tables only | 0.781 (0.772 to 0.791) | 0.727 (0.713 to 0.741) | 0.367 (0.354 to 0.379) | 1.1 (0.9 to 1.4) | +1.0 (+0.7 to +1.3) |
| Average of GBM and Google | 0.814 (0.805 to 0.823) | 0.741 (0.727 to 0.754) | 0.361 (0.349 to 0.372) | 1.7 (1.4 to 1.9) | +1.7 (+1.4 to +1.9) |
| The product's past return rate | 0.768 (0.757 to 0.778) | 0.719 (0.705 to 0.733) | 0.369 (0.356 to 0.381) | 0.2 (0.1 to 0.5) | +0.1 (-0.3 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.797 to 0.822) | 0.316 (0.304 to 0.328) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.012 to -0.007) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.066 to +0.081) | +0.021 (+0.014 to +0.028) | -0.018 (-0.022 to -0.014) |
| Regression minus GBM + Google | -0.009 (-0.011 to -0.006) | -0.004 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.083 (+0.076 to +0.090) | +0.026 (+0.019 to +0.032) | -0.020 (-0.024 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.082 (-0.088 to -0.076) | -0.025 (-0.031 to -0.019) | +0.019 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 16.0% (15.3% to 16.7%) | 28.5% (27.6% to 29.4%) | 46.9% (46.0% to 47.9%) |
| GBM | 16.7% (15.9% to 17.3%) | 29.1% (28.2% to 30.0%) | 47.8% (46.8% to 48.8%) |
| Google | 14.5% (13.7% to 15.1%) | 26.2% (25.3% to 27.2%) | 44.1% (43.0% to 45.0%) |
| GBM + Google | 16.8% (16.1% to 17.5%) | 29.2% (28.2% to 30.1%) | 47.9% (46.9% to 48.8%) |
| GBM, same formula without Google | 16.7% (15.9% to 17.3%) | 29.1% (28.2% to 30.0%) | 47.8% (46.8% to 48.8%) |
| GBM, tables only | 16.4% (15.7% to 17.1%) | 28.8% (27.9% to 29.7%) | 47.3% (46.4% to 48.3%) |
| GBM told the facts by hand | 16.9% (16.2% to 17.6%) | 29.3% (28.4% to 30.2%) | 48.0% (47.0% to 48.9%) |
| Google, tables only | 15.2% (14.4% to 15.8%) | 26.8% (25.8% to 27.7%) | 44.8% (43.8% to 45.8%) |
| Average of GBM and Google | 16.1% (15.4% to 16.8%) | 27.9% (27.0% to 28.9%) | 46.5% (45.5% to 47.5%) |
| The product's past return rate | 13.2% (12.5% to 13.9%) | 24.5% (23.6% to 25.4%) | 43.3% (42.2% to 44.2%) |
| True odds (the ceiling) | 25.2% (24.7% to 25.7%) | 39.3% (38.6% to 40.0%) | 56.8% (56.1% to 57.5%) |

## Twin orders: 1,814, of 1,814 customers

25.6% (23.8% to 27.5%) came back. Saying that of every order would give a log loss of 0.569 (0.549 to 0.589).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.545 (0.517 to 0.572) | 0.641 (0.614 to 0.667) | 0.578 (0.543 to 0.610) | 8.5 (8.1 to 9.1) | -8.5 (-9.0 to -8.0) |
| GBM | 0.678 (0.654 to 0.700) | 0.681 (0.653 to 0.708) | 0.546 (0.515 to 0.575) | 6.8 (6.3 to 7.2) | -6.8 (-7.2 to -6.3) |
| Google | 0.657 (0.634 to 0.681) | 0.667 (0.640 to 0.695) | 0.606 (0.578 to 0.633) | 8.6 (8.0 to 9.7) | +8.6 (+7.6 to +9.5) |
| GBM + Google | 0.716 (0.695 to 0.736) | 0.692 (0.665 to 0.718) | 0.535 (0.506 to 0.564) | 5.8 (5.3 to 6.3) | -5.8 (-6.3 to -5.3) |
| GBM, same formula without Google | 0.678 (0.654 to 0.700) | 0.681 (0.653 to 0.708) | 0.546 (0.515 to 0.576) | 6.9 (6.4 to 7.4) | -6.9 (-7.4 to -6.4) |
| GBM, tables only | 0.551 (0.524 to 0.578) | 0.637 (0.610 to 0.663) | 0.581 (0.546 to 0.614) | 8.8 (8.4 to 9.3) | -8.8 (-9.3 to -8.3) |
| GBM told the facts by hand | 0.801 (0.784 to 0.816) | 0.723 (0.696 to 0.749) | 0.509 (0.482 to 0.534) | 1.6 (1.2 to 2.1) | -1.6 (-2.1 to -1.1) |
| Google, tables only | 0.533 (0.504 to 0.562) | 0.631 (0.603 to 0.658) | 0.580 (0.547 to 0.613) | 7.2 (6.7 to 7.8) | -6.7 (-7.3 to -6.2) |
| Average of GBM and Google | 0.711 (0.691 to 0.732) | 0.687 (0.660 to 0.714) | 0.529 (0.505 to 0.553) | 2.7 (2.2 to 3.3) | +0.9 (+0.3 to +1.6) |
| The product's past return rate | 0.498 (0.470 to 0.527) | 0.622 (0.597 to 0.649) | 0.586 (0.552 to 0.620) | 8.9 (8.4 to 9.4) | -8.9 (-9.4 to -8.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.782 (0.757 to 0.805) | 0.469 (0.444 to 0.495) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.132 (-0.147 to -0.119) | -0.040 (-0.053 to -0.028) | +0.032 (+0.025 to +0.039) |
| Regression minus Google | -0.112 (-0.142 to -0.083) | -0.027 (-0.056 to +0.002) | -0.028 (-0.061 to +0.003) |
| Regression minus GBM + Google | -0.171 (-0.187 to -0.155) | -0.051 (-0.067 to -0.037) | +0.042 (+0.033 to +0.051) |
| GBM minus Google | +0.020 (-0.006 to +0.046) | +0.013 (-0.012 to +0.039) | -0.060 (-0.090 to -0.032) |
| GBM minus GBM + Google | -0.039 (-0.044 to -0.033) | -0.011 (-0.017 to -0.005) | +0.011 (+0.007 to +0.014) |
| Google minus GBM + Google | -0.059 (-0.081 to -0.036) | -0.025 (-0.046 to -0.004) | +0.070 (+0.045 to +0.098) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.8% (8.0% to 9.9%) | 17.7% (16.4% to 18.8%) | 31.5% (30.1% to 32.9%) |
| GBM | 10.2% (9.3% to 10.9%) | 19.9% (18.7% to 20.9%) | 36.3% (34.9% to 37.6%) |
| Google | 8.4% (7.6% to 9.1%) | 17.3% (16.3% to 18.4%) | 32.1% (30.7% to 33.4%) |
| GBM + Google | 10.7% (10.0% to 11.6%) | 20.0% (19.1% to 21.2%) | 37.1% (35.8% to 38.3%) |
| GBM, same formula without Google | 10.2% (9.3% to 10.9%) | 19.9% (18.7% to 20.9%) | 36.3% (34.9% to 37.6%) |
| GBM, tables only | 8.7% (7.9% to 9.6%) | 17.4% (16.1% to 18.5%) | 31.9% (30.6% to 33.4%) |
| GBM told the facts by hand | 11.8% (11.1% to 12.4%) | 22.8% (21.9% to 23.7%) | 40.0% (38.8% to 41.1%) |
| Google, tables only | 8.5% (7.7% to 9.4%) | 17.3% (16.0% to 18.4%) | 32.2% (30.6% to 33.4%) |
| Average of GBM and Google | 11.1% (10.4% to 12.0%) | 19.7% (18.8% to 20.9%) | 34.5% (33.2% to 35.7%) |
| The product's past return rate | 8.7% (8.2% to 9.3%) | 16.7% (15.9% to 17.5%) | 30.4% (29.3% to 31.5%) |
| True odds (the ceiling) | 14.7% (14.3% to 15.1%) | 26.7% (26.0% to 27.4%) | 46.2% (45.3% to 47.1%) |

## Twins: 907 pairs, 714 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 714 | All pairs, 907 | The other customer told something that is no problem with this product, 465 | The other customer told only of something that is over, and said so, 124 | The other customer told only of somebody else's problem, 125 | The other customer told nothing on the subject, 193 |
|---|---|---|---|---|---|---|
| Regression | 54.5% (50.8% to 58.1%) | 51.4% (48.1% to 54.6%) | 53.3% (48.6% to 58.1%) | 57.3% (48.4% to 65.6%) | 56.0% (47.2% to 64.8%) | 39.9% (32.1% to 46.9%) |
| GBM | 79.0% (75.8% to 81.9%) | 74.9% (71.9% to 77.6%) | 77.6% (73.6% to 81.3%) | 82.3% (74.6% to 88.7%) | 80.8% (73.0% to 88.0%) | 59.6% (51.8% to 66.8%) |
| Google | 85.7% (83.0% to 88.2%) | 85.6% (83.1% to 87.8%) | 83.7% (80.0% to 86.7%) | 91.1% (84.8% to 95.2%) | 88.0% (81.1% to 93.6%) | 85.0% (79.2% to 90.2%) |
| GBM + Google | 85.4% (82.7% to 88.1%) | 83.0% (80.4% to 85.3%) | 84.5% (81.0% to 88.0%) | 86.3% (79.1% to 91.9%) | 88.0% (81.1% to 93.6%) | 74.1% (67.5% to 80.3%) |
| GBM, same formula without Google | 79.0% (75.8% to 81.9%) | 74.9% (71.9% to 77.6%) | 77.6% (73.6% to 81.3%) | 82.3% (74.6% to 88.7%) | 80.8% (73.0% to 88.0%) | 59.6% (51.8% to 66.8%) |
| GBM, tables only | 54.3% (50.7% to 58.0%) | 50.6% (47.3% to 53.8%) | 51.6% (46.9% to 56.1%) | 61.3% (52.4% to 70.2%) | 57.6% (48.8% to 67.2%) | 36.8% (29.5% to 44.0%) |
| GBM told the facts by hand | 94.3% (92.3% to 95.8%) | 94.0% (92.3% to 95.5%) | 97.2% (95.3% to 98.7%) | 79.0% (71.0% to 85.5%) | 98.4% (94.3% to 100.0%) | 93.3% (88.8% to 96.9%) |
| Google, tables only | 55.2% (51.5% to 58.8%) | 52.5% (49.2% to 55.9%) | 52.0% (46.9% to 56.5%) | 64.5% (55.8% to 72.6%) | 57.6% (48.8% to 67.2%) | 42.5% (34.7% to 49.7%) |
| Average of GBM and Google | 87.7% (85.1% to 90.1%) | 86.8% (84.4% to 88.9%) | 85.8% (82.3% to 88.8%) | 91.9% (85.8% to 96.0%) | 90.4% (84.0% to 95.2%) | 83.4% (77.5% to 88.6%) |
| The product's past return rate | 50.0% (46.3% to 53.7%) | 50.0% (46.8% to 53.2%) | 50.0% (45.5% to 54.5%) | 50.0% (41.3% to 58.7%) | 50.0% (41.4% to 58.6%) | 50.0% (43.0% to 57.0%) |
| True odds (the ceiling) | 97.9% (96.6% to 98.9%) | 98.0% (96.9% to 98.9%) | 98.3% (96.6% to 99.4%) | 99.2% (95.6% to 100.0%) | 95.2% (89.9% to 98.4%) | 98.5% (95.5% to 100.0%) |
| Google, no photos | 82.3% (79.4% to 85.2%) | 81.6% (78.9% to 84.0%) | 79.8% (75.9% to 83.2%) | 89.5% (82.9% to 94.3%) | 84.8% (77.5% to 90.4%) | 78.8% (72.5% to 84.5%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.4% to 53.7%) | 50.1% (46.9% to 53.4%) |
| More returns refused | 49.9% (46.3% to 53.6%) | 50.0% (46.8% to 53.2%) |
| More text by the customer | 50.8% (47.1% to 54.5%) | 50.4% (47.1% to 53.7%) |
| More conversations | 50.0% (46.3% to 53.7%) | 49.9% (46.7% to 53.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 193 | 0.71 (0.61 to 0.79) | 0.73 (0.63 to 0.81) | 0.35 (0.19 to 0.48) | 0.73 (0.64 to 0.81) |
| Runs into something told in words only | 164 | 0.69 (0.57 to 0.79) | 0.71 (0.59 to 0.80) | 0.29 (0.12 to 0.44) | 0.71 (0.58 to 0.80) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 25 | 0.71 (0.40 to 0.88) | 0.76 (0.49 to 0.92) | 0.65 (0.34 to 0.82) | 0.81 (0.59 to 0.94) |
| Runs into something never told | 275 | 0.76 (0.69 to 0.81) | 0.76 (0.70 to 0.82) | 0.71 (0.64 to 0.77) | 0.77 (0.70 to 0.82) |
| Runs into nothing | 9,966 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 879 | 0.85 (0.82 to 0.87) | 0.85 (0.82 to 0.87) | 0.73 (0.69 to 0.76) | 0.85 (0.82 to 0.87) |
| Last contact by email | 3,731 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 2,582 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by phone | 4,121 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,775 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.77) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 2,814 | 0.83 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.85) |
| 4 to 7 conversations | 2,987 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,858 | 0.87 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 2,118 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.84 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 46 | 0.68 (0.44 to 0.82) | 0.75 (0.53 to 0.87) | 0.58 (0.29 to 0.74) | 0.75 (0.53 to 0.87) |
| Never denied a return | 8,316 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,146 | 0.84 (0.82 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 16 | 0.56 (-0.01 to 0.88) | 0.71 (0.23 to 0.95) | 0.82 (0.51 to 0.98) | 0.74 (0.32 to 0.96) |
| No approved return left unsent | 8,288 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.84) |
| Customer for less than a year | 1,330 | 0.76 (0.73 to 0.79) | 0.77 (0.74 to 0.80) | 0.71 (0.67 to 0.74) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 9,104 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 627 | 0.70 (0.65 to 0.74) | 0.73 (0.69 to 0.77) | 0.61 (0.55 to 0.66) | 0.73 (0.68 to 0.77) |
| On sale for 3 months or more | 9,807 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| No photo in any conversation | 6,397 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 4,037 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 835 | 75.0% (71.9% to 78.0%) | 685 | 87.0% (84.3% to 89.5%) | 81.6% (78.5% to 84.3%) |
| told by photo only | 190 | 43.7% (36.8% to 50.8%) | 186 | 78.5% (72.0% to 85.0%) | 48.9% (41.8% to 56.1%) |
| told in words and by photo | 60 | 78.3% (66.4% to 88.3%) | 36 | 94.4% (81.9% to 100.0%) | 80.6% (65.0% to 91.7%) |
| never told | 268 | 1.9% (0.4% to 4.3%) | 0 | - | - |
| told less than 3 months ago | 75 | 68.0% (56.6% to 77.9%) | 41 | 95.1% (83.9% to 100.0%) | 78.0% (63.3% to 90.2%) |
| told 3 to 12 months ago | 244 | 72.1% (66.0% to 78.0%) | 202 | 88.6% (83.5% to 93.1%) | 71.8% (65.2% to 77.7%) |
| told 1 to 2 years ago | 238 | 69.8% (63.4% to 75.5%) | 203 | 85.2% (79.7% to 90.1%) | 80.3% (74.3% to 85.7%) |
| told more than 2 years ago | 528 | 68.8% (64.4% to 72.6%) | 461 | 83.5% (79.8% to 86.8%) | 73.5% (69.3% to 77.7%) |
| told by email | 425 | 66.8% (62.1% to 71.4%) | 368 | 84.2% (80.2% to 87.8%) | 71.2% (66.4% to 76.1%) |
| told by chat | 303 | 65.3% (59.6% to 70.5%) | 245 | 84.9% (79.9% to 89.0%) | 71.8% (65.9% to 77.5%) |
| told by phone | 357 | 76.8% (72.0% to 81.0%) | 294 | 87.8% (83.5% to 91.2%) | 82.0% (77.2% to 86.0%) |
| told no fact while being denied a return | 1,028 | 69.4% (66.3% to 72.4%) | 857 | 85.9% (83.4% to 88.1%) | 74.7% (71.7% to 77.6%) |
| told a fact while being denied a return | 57 | 75.4% (62.9% to 86.0%) | 50 | 80.0% (67.0% to 90.0%) | 78.0% (64.8% to 90.0%) |
| told no fact about a return approved but never sent | 1,067 | 69.9% (67.0% to 72.6%) | 893 | 86.1% (83.7% to 88.2%) | 74.7% (71.7% to 77.5%) |
| told a fact about a return approved but never sent (few) | 18 | 55.6% (29.4% to 79.0%) | 14 | 50.0% (21.4% to 78.6%) | 85.7% (60.1% to 100.0%) |
| 1 conversation | 176 | 74.4% (67.4% to 81.7%) | 157 | 87.9% (81.9% to 93.0%) | 80.2% (73.3% to 86.0%) |
| 2 or 3 conversations | 345 | 72.8% (67.7% to 77.8%) | 313 | 83.7% (79.2% to 87.5%) | 72.8% (67.7% to 78.0%) |
| 4 to 7 conversations | 343 | 67.9% (62.8% to 72.9%) | 285 | 86.7% (82.2% to 90.5%) | 77.5% (72.4% to 82.5%) |
| 8 or more conversations | 221 | 63.8% (56.9% to 70.3%) | 152 | 84.9% (78.3% to 90.1%) | 68.4% (60.5% to 75.7%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 84 | 8.3% (3.5% to 16.2%) | 47 | 66.0% (51.1% to 78.7%) | 87.2% (74.8% to 95.7%) | 180 | 1.1% (0.0% to 6.0%) |
| petite | 70 | 61.4% (49.5% to 73.0%) | 51 | 86.3% (74.3% to 94.1%) | 68.6% (55.0% to 80.4%) | 91 | 8.8% (3.3% to 16.5%) |
| tall | 68 | 63.2% (50.0% to 74.7%) | 44 | 79.5% (65.5% to 90.9%) | 75.0% (60.6% to 86.4%) | 59 | 3.4% (0.0% to 11.6%) |
| iphone_home | 57 | 77.2% (64.8% to 87.7%) | 51 | 86.3% (74.3% to 94.1%) | 96.1% (86.8% to 100.0%) | 89 | 1.1% (0.0% to 6.1%) |
| hates_synthetics | 51 | 74.5% (61.0% to 86.3%) | 43 | 90.7% (78.4% to 97.7%) | 86.1% (72.7% to 95.3%) | 123 | 4.1% (0.8% to 9.2%) |
| android_home | 48 | 83.3% (70.4% to 93.8%) | 43 | 93.0% (81.4% to 100.0%) | 97.7% (87.9% to 100.0%) | 65 | 0.0% (0.0% to 5.8%) |
| hates_assembly | 48 | 54.2% (39.6% to 67.4%) | 47 | 76.6% (62.8% to 87.2%) | 68.1% (53.8% to 80.8%) | 19 | 0.0% (0.0% to 16.8%) |
| wide_feet | 44 | 100.0% (91.6% to 100.0%) | 33 | 90.9% (76.4% to 100.0%) | 60.6% (43.7% to 75.8%) | 49 | 8.2% (0.0% to 19.3%) |
| wool_itch | 43 | 93.0% (81.4% to 100.0%) | 32 | 93.8% (79.8% to 100.0%) | 59.4% (40.6% to 75.0%) | 93 | 1.1% (0.0% to 5.9%) |
| no_apps | 38 | 94.7% (82.7% to 100.0%) | 38 | 100.0% (90.8% to 100.0%) | 97.4% (86.5% to 100.0%) | 26 | 3.9% (0.0% to 18.9%) |
| tiny_counter | 37 | 56.8% (40.5% to 73.0%) | 35 | 74.3% (57.9% to 88.6%) | 68.6% (52.0% to 82.9%) | 42 | 2.4% (0.0% to 12.3%) |
| partner_vetoes | 32 | 28.1% (12.9% to 45.6%) | 23 | 91.3% (73.2% to 100.0%) | 78.3% (58.1% to 95.7%) | 66 | 0.0% (0.0% to 6.3%) |
| between_sizes | 31 | 64.5% (46.9% to 80.7%) | 27 | 74.1% (55.3% to 88.9%) | 74.1% (55.3% to 88.9%) | 92 | 12.0% (5.4% to 20.8%) |
| vegan | 30 | 93.3% (78.7% to 100.0%) | 19 | 100.0% (83.2% to 100.0%) | 100.0% (83.2% to 100.0%) | 51 | 7.8% (1.9% to 18.5%) |
| helps_parent (few) | 27 | 11.1% (0.0% to 28.1%) | 25 | 60.0% (40.0% to 80.0%) | 56.0% (36.0% to 76.0%) | 53 | 1.9% (0.0% to 10.0%) |
| small_hands (few) | 27 | 77.8% (59.2% to 92.6%) | 26 | 88.5% (71.0% to 100.0%) | 61.5% (42.3% to 80.8%) | 12 | 0.0% (0.0% to 24.2%) |
| low_sugar (few) | 26 | 88.5% (71.0% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 71.4% (50.0% to 90.5%) | 27 | 0.0% (0.0% to 13.8%) |
| sleeps_hot (few) | 26 | 96.2% (81.1% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 75.0% (54.2% to 91.7%) | 15 | 6.7% (0.0% to 29.8%) |
| induction_hob (few) | 25 | 100.0% (86.7% to 100.0%) | 24 | 100.0% (86.2% to 100.0%) | 62.5% (41.7% to 83.3%) | 34 | 0.0% (0.0% to 10.4%) |
| no_drilling (few) | 25 | 100.0% (86.7% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 78.3% (58.1% to 95.7%) | 26 | 0.0% (0.0% to 12.9%) |
| fragrance_sensitive (few) | 23 | 95.7% (79.0% to 100.0%) | 19 | 100.0% (83.2% to 100.0%) | 63.2% (41.0% to 84.2%) | 23 | 0.0% (0.0% to 16.1%) |
| nickel_allergy (few) | 18 | 94.4% (74.2% to 100.0%) | 16 | 87.5% (64.0% to 100.0%) | 56.2% (31.2% to 81.2%) | 13 | 0.0% (0.0% to 22.8%) |
| no_outdoor_space (few) | 18 | 100.0% (82.4% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 23 | 0.0% (0.0% to 14.3%) |
| no_plastic_food (few) | 18 | 100.0% (82.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 88.2% (65.7% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| back_injury (few) | 17 | 88.2% (65.7% to 100.0%) | 16 | 81.2% (57.0% to 100.0%) | 56.2% (31.2% to 76.9%) | 23 | 8.7% (0.0% to 26.9%) |
| big_dog (few) | 17 | 88.2% (65.7% to 100.0%) | 16 | 75.0% (50.5% to 93.8%) | 68.8% (43.8% to 87.5%) | 20 | 0.0% (0.0% to 17.6%) |
| heavy_chewer (few) | 15 | 73.3% (48.0% to 93.3%) | 15 | 86.7% (62.1% to 100.0%) | 60.0% (33.3% to 86.7%) | 22 | 4.5% (0.0% to 21.8%) |
| low_vision (few) | 15 | 73.3% (48.0% to 93.3%) | 14 | 78.6% (52.4% to 100.0%) | 57.1% (28.6% to 85.7%) | 21 | 0.0% (0.0% to 16.1%) |
| picky_cat (few) | 15 | 46.7% (20.0% to 73.3%) | 14 | 78.6% (52.4% to 100.0%) | 85.7% (60.1% to 100.0%) | 17 | 11.8% (0.0% to 35.2%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 21 | 0.0% (0.0% to 15.5%) |
| old_wiring (few) | 13 | 38.5% (15.4% to 64.5%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 15 | 13.3% (0.0% to 37.9%) |
| one_event (few) | 13 | 15.4% (0.0% to 42.2%) | 13 | 76.9% (49.7% to 100.0%) | 38.5% (15.4% to 64.5%) | 27 | 0.0% (0.0% to 13.8%) |
| small_apartment (few) | 13 | 76.9% (49.7% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 91.7% (64.6% to 100.0%) | 26 | 3.9% (0.0% to 18.9%) |
| narrow_feet (few) | 12 | 75.0% (46.8% to 100.0%) | 12 | 83.3% (55.2% to 100.0%) | 50.0% (25.0% to 75.0%) | 26 | 3.9% (0.0% to 18.9%) |
| noise_sensitive (few) | 9 | 77.8% | 8 | 87.5% | 62.5% | 17 | 0.0% (0.0% to 19.4%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 10 | 10.0% |
| mouthing_toddler (few) | 8 | 50.0% | 8 | 62.5% | 75.0% | 17 | 0.0% (0.0% to 21.5%) |
| big_head (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 4 | 0.0% |
| no_caffeine (few) | 6 | 83.3% | 5 | 60.0% | 80.0% | 7 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 8 | 37.5% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 11 | 0.0% (0.0% to 25.9%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 11 | 9.1% (0.0% to 37.7%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 8 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 9,903 | 178 | 0.940 (0.920 to 0.957) | 58.4% (50.5% to 65.9%) | 1.0% (0.8% to 1.2%) |
| twins | 1,814 | 907 | 0.930 (0.919 to 0.941) | 71.9% (68.9% to 74.9%) | 2.9% (1.9% to 4.2%) |

### What the photos add

Everyday orders with a photo in view, 4,037: ranking score 0.764 (0.748 to 0.779) with photos, 0.774 (0.759 to 0.788) without, difference -0.010 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 685 | 87.0% (84.3% to 89.3%) | 87.0% (84.3% to 89.3%) | +0.0 (-0.8 to +0.8) |
| told by photo only | 186 | 78.5% (72.0% to 84.4%) | 59.1% (52.0% to 66.1%) | +19.4 (+12.9 to +25.8) |
| told in words and by photo | 36 | 94.4% (81.9% to 100.0%) | 94.4% (81.9% to 100.0%) | +0.0 (-11.3 to +11.3) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 249 | 193 | +0.01 (-0.09 to +0.11) | -0.01 (-0.09 to +0.08) | -0.04 (-0.13 to +0.04) |
| twins, over or somebody else's, against all others | 249 | 658 | -0.08 (-0.16 to +0.00) | -0.08 (-0.13 to -0.01) | -0.11 (-0.17 to -0.04) |
| twins, over | 124 | 193 | -0.01 (-0.13 to +0.12) | +0.03 (-0.06 to +0.12) | -0.05 (-0.13 to +0.04) |
| twins, somebody else's | 125 | 193 | +0.03 (-0.09 to +0.16) | -0.04 (-0.15 to +0.07) | -0.04 (-0.15 to +0.06) |
| twins, no problem with this product | 465 | 193 | +0.13 (+0.03 to +0.22) | +0.09 (+0.01 to +0.18) | +0.09 (-0.00 to +0.17) |
| everyday, any | 814 | 8643 | +0.08 (+0.03 to +0.14) | +0.03 (-0.01 to +0.07) | +0.04 (-0.01 to +0.08) |
| everyday, over | 31 | 8643 | +0.17 (-0.03 to +0.41) | +0.24 (+0.10 to +0.40) | +0.19 (+0.07 to +0.32) |
| everyday, no problem with this product | 787 | 8643 | +0.08 (+0.03 to +0.14) | +0.03 (-0.02 to +0.07) | +0.03 (-0.01 to +0.08) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 12,248 | 0 | 0 | 85,474,426 | 5,318 | 41,510 | 0.63 |
| test | tables | 12,252 | 0 | 0 | 51,173,531 | 3,310 | 25,240 | 0.48 |
| test | no_photos | 4,765 | 0 | 0 | 43,497,764 | 7,853 | 39,870 | 0.58 |
| past | messy | 6,297 | 0 | 0 | 26,716,581 | 3,210 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KQ8AB7443BE | Indoor Herb Garden Kit with Grow Light | 24% | 21% | 46% | 23% | 46% | yes |
| Twins: told by photo only | K7V2KNSEPJF | Reversible Belt with Metal Buckle | 13% | 13% | 31% | 14% | 34% | no |
| Twins: told something that is no problem with this product | KEFKQK7RV3G | 3-in-1 Magnetic Wireless Charging Stand | 11% | 10% | 20% | 11% | 14% | no |
| Twins: told only old news or somebody else's problem | KN3RWGCFYVC | Tempered Glass Screen Protector, 3-Pack | 10% | 13% | 15% | 12% | 14% | no |
| Twins: told nothing on the subject | K3HGKNNVYK6 | Wireless All-in-One Inkjet Printer | 10% | 9% | 15% | 10% | 6% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 33% | 70% | yes |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 25% | 31% | yes |
| Everyday: runs into something never told | KKF35TM23C5 | Women's Half-Zip Fleece Pullover | 27% | 23% | 26% | 23% | 40% | yes |
| Everyday: a false lead | KR5FAVWJT7Y | USB-C and Lightning Wall Charger, 30 W | 14% | 11% | 13% | 11% | 12% | no |
| Everyday: runs into nothing and came back | KHB4AC9W7WC | USB-C Hub, 7-in-1 | 16% | 18% | 20% | 18% | 16% | yes |
| Everyday: runs into nothing and was kept | K6FZWN2TKH8 | Nylon Leash and Collar Set | 13% | 13% | 11% | 12% | 7% | no |
| All test orders: the customer told a fact while being denied a return | KBW3CM79J4V | World Spice Collection, 20 Jars | 5% | 3% | 26% | 4% | 2% | no |
