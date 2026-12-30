# Report: live-test

> **PROVISIONAL: 4,822 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 2,445 of 9,410 past orders.**

Made 2026-12-30 00:01 UTC from 4,822 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.084 (-0.095 to -0.073), n = 4,118 of 2,401 customers<br>What M1 can show is limited: 80 of these orders (1.9% (1.5% to 2.4%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.010 to 0.018) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.094 to -0.071), n = 4,118 of 2,401 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to -0.001), n = 4,118 of 2,401 customers<br>With doubt about the formula's weights: -0.001 (-0.010 to +0.007). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.026 (-0.034 to -0.018), n = 4,118 of 2,401 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.0% (80.4% to 89.2%), n = 286<br>Google minus GBM, hard twins: right twins +5.9 (+0.4 to +11.5) points, n = 286<br>Hard pairs whose other customer told of something harmless here, 183: Google 82.0% (75.8% to 87.4%), GBM 77.0% (70.4% to 83.1%).<br>Hard pairs whose other customer told of something over, and said so, 50: Google 96.0% (86.5% to 100.0%), GBM 84.0% (71.5% to 92.0%).<br>Of these, an agent answered that it does not stand in the way (few), 28: Google 92.9% (77.3% to 100.0%), GBM 75.0% (56.6% to 89.3%).<br>Of these, an agent did not answer that it does not stand in the way (few), 22: Google 100.0% (85.1% to 100.0%), GBM 95.5% (78.2% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 53: Google 84.9% (73.0% to 94.3%), GBM 81.1% (68.6% to 90.6%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (2.9 to 3.8) points, n = 4,118 of 2,401 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+2.9 to +3.8) points, n = 4,118 of 2,401 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 75.6% (61.3% to 86.7%), n = 45<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 66.7% (52.1% to 80.0%), n = 45<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +8.9 (-2.2 to +20.0) points, n = 45<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 45 pairs: 75.6% (61.3% to 86.7%) with photos, 66.7% (52.1% to 80.0%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 25 pairs (few) remain without the 20 in which a customer's words describe another view than the picture: 72.0% (52.4% to 88.0%) with photos, 64.0% (44.0% to 84.0%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 51 hard pairs told by photo only: 78.4% (65.4% to 88.3%) with photos, 70.6% (57.0% to 84.3%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.9% (42.3% to 68.6%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.036 (-0.196 to 0.123), n = 65 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.001 to +0.004), n = 4,118 of 2,401 customers<br>The gain is too small to matter. |

## Everyday orders: 4,118, of 2,401 customers

Orders of one customer are alike, so they tell as much as 3,130 independent orders would about the true odds, and as 4,062 about what came back.

14.1% (13.0% to 15.2%) came back. Saying that of every order would give a log loss of 0.406 (0.387 to 0.426).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.826 (0.814 to 0.838) | 0.747 (0.726 to 0.767) | 0.357 (0.339 to 0.376) | 0.3 (0.2 to 0.7) | +0.3 (-0.1 to +0.6) |
| GBM | 0.837 (0.825 to 0.848) | 0.749 (0.728 to 0.770) | 0.356 (0.339 to 0.375) | 0.4 (0.2 to 0.8) | +0.1 (-0.2 to +0.5) |
| Google | 0.753 (0.737 to 0.769) | 0.723 (0.700 to 0.744) | 0.377 (0.359 to 0.394) | 3.3 (2.9 to 3.8) | +3.3 (+2.9 to +3.8) |
| GBM + Google | 0.835 (0.824 to 0.846) | 0.749 (0.728 to 0.770) | 0.358 (0.339 to 0.378) | 1.4 (1.1 to 1.8) | -1.4 (-1.8 to -1.1) |
| GBM, same formula without Google | 0.837 (0.825 to 0.848) | 0.749 (0.728 to 0.770) | 0.358 (0.339 to 0.378) | 1.4 (1.1 to 1.8) | -1.4 (-1.7 to -1.0) |
| GBM, tables only | 0.835 (0.824 to 0.847) | 0.746 (0.725 to 0.766) | 0.358 (0.340 to 0.376) | 0.4 (0.3 to 0.8) | +0.2 (-0.1 to +0.6) |
| GBM told the facts by hand | 0.839 (0.828 to 0.850) | 0.753 (0.733 to 0.774) | 0.354 (0.336 to 0.372) | 0.4 (0.3 to 0.8) | +0.1 (-0.2 to +0.5) |
| Google, tables only | 0.779 (0.765 to 0.794) | 0.729 (0.706 to 0.750) | 0.366 (0.348 to 0.385) | 1.2 (0.9 to 1.6) | +1.0 (+0.6 to +1.4) |
| Average of GBM and Google | 0.811 (0.798 to 0.824) | 0.740 (0.719 to 0.761) | 0.361 (0.344 to 0.379) | 1.7 (1.4 to 2.1) | +1.7 (+1.3 to +2.1) |
| The product's past return rate | 0.764 (0.749 to 0.779) | 0.722 (0.700 to 0.744) | 0.368 (0.349 to 0.387) | 0.3 (0.2 to 0.8) | +0.1 (-0.3 to +0.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.808 (0.788 to 0.827) | 0.318 (0.300 to 0.338) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.015 to -0.007) | -0.002 (-0.007 to +0.002) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.061 to +0.084) | +0.024 (+0.012 to +0.036) | -0.019 (-0.026 to -0.013) |
| Regression minus GBM + Google | -0.009 (-0.013 to -0.005) | -0.002 (-0.006 to +0.002) | -0.001 (-0.004 to +0.001) |
| GBM minus Google | +0.084 (+0.073 to +0.095) | +0.026 (+0.015 to +0.037) | -0.020 (-0.026 to -0.014) |
| GBM minus GBM + Google | +0.001 (+0.001 to +0.002) | +0.000 (-0.001 to +0.002) | -0.002 (-0.004 to -0.000) |
| Google minus GBM + Google | -0.082 (-0.094 to -0.071) | -0.026 (-0.037 to -0.014) | +0.018 (+0.011 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.7% (14.8% to 16.8%) | 28.1% (26.8% to 29.4%) | 46.3% (44.9% to 47.8%) |
| GBM | 16.2% (15.2% to 17.3%) | 28.8% (27.3% to 30.0%) | 47.2% (45.8% to 48.7%) |
| Google | 13.6% (12.6% to 14.9%) | 25.9% (24.4% to 27.3%) | 43.4% (41.8% to 45.1%) |
| GBM + Google | 15.9% (14.9% to 17.2%) | 28.6% (27.3% to 30.0%) | 47.3% (45.8% to 48.8%) |
| GBM, same formula without Google | 16.2% (15.2% to 17.3%) | 28.8% (27.3% to 30.0%) | 47.2% (45.8% to 48.7%) |
| GBM, tables only | 16.2% (14.9% to 17.1%) | 28.1% (26.8% to 29.4%) | 46.9% (45.4% to 48.3%) |
| GBM told the facts by hand | 16.8% (15.6% to 17.8%) | 28.8% (27.6% to 30.2%) | 47.4% (46.1% to 49.0%) |
| Google, tables only | 15.0% (13.9% to 16.0%) | 26.2% (24.7% to 27.6%) | 44.3% (42.8% to 45.9%) |
| Average of GBM and Google | 15.7% (14.5% to 16.7%) | 27.0% (25.6% to 28.3%) | 46.0% (44.5% to 47.6%) |
| The product's past return rate | 13.2% (12.1% to 14.4%) | 24.0% (22.7% to 25.5%) | 42.8% (41.1% to 44.4%) |
| True odds (the ceiling) | 25.1% (24.4% to 25.8%) | 39.3% (38.2% to 40.2%) | 56.7% (55.7% to 57.7%) |

## Twin orders: 704, of 704 customers

27.6% (24.5% to 30.4%) came back. Saying that of every order would give a log loss of 0.589 (0.559 to 0.617).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.531 (0.481 to 0.577) | 0.625 (0.584 to 0.667) | 0.613 (0.560 to 0.665) | 8.5 (7.7 to 9.3) | -8.5 (-9.3 to -7.7) |
| GBM | 0.662 (0.620 to 0.699) | 0.660 (0.619 to 0.704) | 0.583 (0.534 to 0.632) | 7.0 (6.2 to 7.8) | -7.0 (-7.8 to -6.2) |
| Google | 0.614 (0.572 to 0.655) | 0.657 (0.614 to 0.700) | 0.636 (0.592 to 0.683) | 9.9 (8.7 to 11.7) | +9.5 (+7.8 to +11.2) |
| GBM + Google | 0.659 (0.619 to 0.697) | 0.658 (0.617 to 0.702) | 0.598 (0.547 to 0.651) | 9.3 (8.5 to 10.1) | -9.3 (-10.1 to -8.5) |
| GBM, same formula without Google | 0.662 (0.620 to 0.699) | 0.660 (0.619 to 0.704) | 0.597 (0.545 to 0.649) | 9.2 (8.4 to 10.0) | -9.2 (-10.0 to -8.4) |
| GBM, tables only | 0.533 (0.482 to 0.579) | 0.616 (0.574 to 0.659) | 0.619 (0.565 to 0.674) | 9.0 (8.2 to 9.9) | -9.0 (-9.8 to -8.2) |
| GBM told the facts by hand | 0.789 (0.761 to 0.814) | 0.706 (0.663 to 0.750) | 0.537 (0.499 to 0.578) | 2.0 (1.2 to 2.9) | -1.8 (-2.6 to -0.9) |
| Google, tables only | 0.522 (0.469 to 0.572) | 0.621 (0.578 to 0.665) | 0.612 (0.559 to 0.665) | 7.2 (6.2 to 8.2) | -6.5 (-7.5 to -5.5) |
| Average of GBM and Google | 0.674 (0.637 to 0.710) | 0.673 (0.631 to 0.717) | 0.555 (0.519 to 0.593) | 3.3 (2.5 to 4.5) | +1.2 (+0.1 to +2.4) |
| The product's past return rate | 0.486 (0.438 to 0.535) | 0.600 (0.559 to 0.644) | 0.625 (0.572 to 0.678) | 8.9 (8.1 to 9.7) | -8.9 (-9.7 to -8.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.786 (0.745 to 0.821) | 0.482 (0.444 to 0.523) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.130 (-0.156 to -0.108) | -0.035 (-0.055 to -0.016) | +0.030 (+0.019 to +0.042) |
| Regression minus Google | -0.083 (-0.136 to -0.029) | -0.032 (-0.082 to +0.015) | -0.024 (-0.080 to +0.033) |
| Regression minus GBM + Google | -0.128 (-0.154 to -0.105) | -0.033 (-0.054 to -0.014) | +0.014 (+0.004 to +0.025) |
| GBM minus Google | +0.047 (+0.001 to +0.093) | +0.003 (-0.038 to +0.045) | -0.054 (-0.105 to -0.004) |
| GBM minus GBM + Google | +0.003 (-0.003 to +0.008) | +0.002 (-0.002 to +0.006) | -0.016 (-0.021 to -0.011) |
| Google minus GBM + Google | -0.045 (-0.092 to +0.003) | -0.001 (-0.044 to +0.041) | +0.038 (-0.016 to +0.093) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.6% (8.3% to 10.7%) | 18.5% (16.2% to 20.1%) | 30.7% (28.5% to 32.8%) |
| GBM | 10.3% (9.3% to 11.5%) | 20.4% (18.6% to 22.0%) | 35.6% (33.2% to 37.5%) |
| Google | 7.3% (6.2% to 8.6%) | 16.0% (14.2% to 17.7%) | 30.1% (27.9% to 32.3%) |
| GBM + Google | 10.4% (9.5% to 11.7%) | 20.1% (18.4% to 21.7%) | 35.7% (33.3% to 37.5%) |
| GBM, same formula without Google | 10.3% (9.3% to 11.5%) | 20.4% (18.6% to 22.0%) | 35.6% (33.2% to 37.5%) |
| GBM, tables only | 9.3% (8.2% to 10.7%) | 17.8% (15.6% to 19.7%) | 31.0% (28.9% to 33.5%) |
| GBM told the facts by hand | 11.3% (10.4% to 12.5%) | 22.4% (21.0% to 23.8%) | 39.1% (37.3% to 41.2%) |
| Google, tables only | 8.0% (6.8% to 9.6%) | 17.1% (15.0% to 18.9%) | 32.3% (29.9% to 34.5%) |
| Average of GBM and Google | 11.4% (10.1% to 12.3%) | 19.3% (17.4% to 20.8%) | 32.8% (30.7% to 35.0%) |
| The product's past return rate | 8.9% (8.1% to 9.8%) | 16.5% (15.2% to 17.8%) | 30.5% (28.5% to 32.0%) |
| True odds (the ceiling) | 14.5% (13.8% to 15.2%) | 26.5% (25.4% to 27.5%) | 45.8% (44.4% to 47.3%) |

## Twins: 351 pairs, 286 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 286 | All pairs, 351 | The other customer told something that is no problem with this product, 183 | The other customer told only of something that is over, and said so, 50 | The other customer told only of somebody else's problem, 53 | The other customer told nothing on the subject, 65 |
|---|---|---|---|---|---|---|
| Regression | 53.8% (48.1% to 59.8%) | 51.3% (46.1% to 56.5%) | 53.5% (46.3% to 60.7%) | 62.0% (48.0% to 76.0%) | 47.2% (34.0% to 60.4%) | 40.0% (27.7% to 52.3%) |
| GBM | 79.0% (73.9% to 83.6%) | 74.1% (69.2% to 78.4%) | 77.0% (70.4% to 83.1%) | 84.0% (71.5% to 92.0%) | 81.1% (68.6% to 90.6%) | 52.3% (40.4% to 64.6%) |
| Google | 85.0% (80.4% to 89.2%) | 84.3% (80.2% to 87.8%) | 82.0% (75.8% to 86.9%) | 96.0% (86.5% to 100.0%) | 84.9% (73.0% to 94.3%) | 81.5% (70.5% to 90.8%) |
| GBM + Google | 80.1% (75.1% to 84.6%) | 76.1% (71.3% to 80.3%) | 79.2% (72.8% to 84.7%) | 80.0% (67.0% to 90.0%) | 83.0% (70.8% to 92.5%) | 58.5% (46.2% to 69.6%) |
| GBM, same formula without Google | 79.0% (73.9% to 83.6%) | 74.1% (69.2% to 78.4%) | 77.0% (70.4% to 83.1%) | 84.0% (71.5% to 92.0%) | 81.1% (68.6% to 90.6%) | 52.3% (40.4% to 64.6%) |
| GBM, tables only | 55.9% (50.1% to 61.9%) | 51.8% (46.6% to 57.0%) | 53.5% (46.3% to 60.7%) | 64.0% (50.1% to 78.0%) | 56.6% (43.3% to 69.8%) | 33.9% (23.1% to 46.2%) |
| GBM told the facts by hand | 95.5% (92.4% to 97.9%) | 94.0% (91.0% to 96.3%) | 98.9% (96.1% to 100.0%) | 80.0% (67.0% to 90.0%) | 98.1% (90.1% to 100.0%) | 87.7% (77.5% to 95.4%) |
| Google, tables only | 58.0% (52.1% to 63.6%) | 53.8% (48.6% to 59.0%) | 53.0% (45.8% to 60.1%) | 72.0% (58.3% to 84.0%) | 62.3% (48.8% to 75.5%) | 35.4% (23.1% to 47.7%) |
| Average of GBM and Google | 87.1% (82.7% to 90.9%) | 85.5% (81.4% to 88.9%) | 84.7% (78.8% to 89.6%) | 94.0% (83.8% to 100.0%) | 88.7% (77.4% to 96.2%) | 78.5% (67.0% to 87.7%) |
| The product's past return rate | 50.0% (44.2% to 55.8%) | 50.0% (44.8% to 55.2%) | 50.0% (42.8% to 57.2%) | 50.0% (36.6% to 63.4%) | 50.0% (37.0% to 63.0%) | 50.0% (38.2% to 61.8%) |
| True odds (the ceiling) | 97.2% (94.6% to 99.0%) | 97.4% (95.2% to 98.9%) | 97.8% (94.5% to 99.5%) | 100.0% (92.9% to 100.0%) | 92.5% (82.1% to 98.1%) | 98.5% (91.8% to 100.0%) |
| Google, no photos | 83.6% (78.8% to 87.8%) | 81.5% (77.1% to 85.2%) | 79.2% (72.7% to 84.7%) | 96.0% (86.5% to 100.0%) | 86.8% (75.2% to 96.2%) | 72.3% (60.4% to 83.1%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (44.4% to 55.9%) | 50.3% (45.1% to 55.5%) |
| More returns refused | 49.8% (44.1% to 55.6%) | 49.9% (44.7% to 55.1%) |
| More text by the customer | 54.5% (48.8% to 60.2%) | 52.8% (47.6% to 58.0%) |
| More conversations | 52.8% (47.0% to 58.5%) | 50.8% (45.6% to 56.0%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 80 | 0.72 (0.57 to 0.83) | 0.75 (0.61 to 0.85) | 0.45 (0.25 to 0.63) | 0.75 (0.60 to 0.85) |
| Runs into something told in words only | 68 | 0.72 (0.54 to 0.84) | 0.75 (0.58 to 0.87) | 0.39 (0.15 to 0.59) | 0.75 (0.57 to 0.86) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 11 | 0.66 (0.08 to 0.94) | 0.75 (0.16 to 0.98) | 0.70 (0.06 to 0.97) | 0.71 (0.09 to 0.96) |
| Runs into something never told | 101 | 0.72 (0.60 to 0.82) | 0.73 (0.60 to 0.82) | 0.68 (0.55 to 0.79) | 0.72 (0.60 to 0.82) |
| Runs into nothing | 3,937 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.73 to 0.76) | 0.84 (0.82 to 0.85) |
| False lead: told, but said to be over, or no problem here | 345 | 0.86 (0.82 to 0.90) | 0.86 (0.82 to 0.90) | 0.73 (0.67 to 0.79) | 0.86 (0.81 to 0.89) |
| Last contact by email | 1,468 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by chat | 1,006 | 0.81 (0.78 to 0.83) | 0.82 (0.80 to 0.85) | 0.74 (0.71 to 0.77) | 0.82 (0.80 to 0.85) |
| Last contact by phone | 1,644 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.76 (0.73 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 709 | 0.77 (0.74 to 0.80) | 0.79 (0.75 to 0.82) | 0.74 (0.70 to 0.78) | 0.79 (0.75 to 0.82) |
| 2 or 3 conversations | 1,116 | 0.83 (0.80 to 0.85) | 0.83 (0.81 to 0.85) | 0.76 (0.73 to 0.79) | 0.83 (0.80 to 0.85) |
| 4 to 7 conversations | 1,151 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| 8 or more conversations | 1,142 | 0.87 (0.85 to 0.88) | 0.87 (0.85 to 0.89) | 0.77 (0.74 to 0.80) | 0.87 (0.85 to 0.89) |
| Was denied a return before | 800 | 0.84 (0.81 to 0.87) | 0.85 (0.82 to 0.87) | 0.74 (0.71 to 0.78) | 0.85 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 15 | 0.79 (0.42 to 0.93) | 0.81 (0.43 to 0.96) | 0.55 (-0.01 to 0.88) | 0.83 (0.44 to 0.95) |
| Never denied a return | 3,318 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 842 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.87) | 0.76 (0.73 to 0.79) | 0.84 (0.81 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 7 | 0.54 | 0.57 | 0.75 | 0.54 |
| No approved return left unsent | 3,276 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Customer for less than a year | 514 | 0.75 (0.70 to 0.79) | 0.76 (0.71 to 0.80) | 0.69 (0.63 to 0.74) | 0.76 (0.71 to 0.80) |
| Customer for a year or more | 3,604 | 0.83 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.86) |
| On sale for less than 3 months | 243 | 0.76 (0.69 to 0.81) | 0.79 (0.72 to 0.83) | 0.64 (0.55 to 0.71) | 0.78 (0.72 to 0.83) |
| On sale for 3 months or more | 3,875 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 2,551 | 0.82 (0.80 to 0.83) | 0.83 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.84) |
| At least one photo | 1,567 | 0.84 (0.82 to 0.86) | 0.85 (0.84 to 0.87) | 0.76 (0.74 to 0.78) | 0.85 (0.83 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 332 | 76.2% (71.3% to 80.5%) | 269 | 87.4% (82.9% to 90.8%) | 81.8% (76.7% to 85.9%) |
| told by photo only | 75 | 40.0% (29.3% to 52.0%) | 74 | 74.3% (63.3% to 83.8%) | 46.0% (35.1% to 57.2%) |
| told in words and by photo (few) | 19 | 73.7% (50.8% to 90.0%) | 8 | 75.0% | 75.0% |
| never told | 97 | 2.1% (0.0% to 7.2%) | 0 | - | - |
| told less than 3 months ago | 36 | 69.4% (52.9% to 83.8%) | 15 | 100.0% (79.6% to 100.0%) | 73.3% (46.7% to 93.3%) |
| told 3 to 12 months ago | 94 | 73.4% (63.7% to 81.9%) | 77 | 88.3% (79.2% to 94.8%) | 71.4% (60.5% to 81.8%) |
| told 1 to 2 years ago | 99 | 69.7% (59.6% to 78.8%) | 83 | 84.3% (75.0% to 91.6%) | 86.8% (77.8% to 92.8%) |
| told more than 2 years ago | 197 | 68.0% (60.7% to 74.5%) | 176 | 81.2% (74.8% to 86.9%) | 69.3% (62.2% to 76.1%) |
| told by email | 165 | 64.8% (57.0% to 71.7%) | 141 | 82.3% (75.1% to 88.0%) | 70.9% (62.9% to 78.0%) |
| told by chat | 115 | 69.6% (60.3% to 77.5%) | 91 | 81.3% (72.1% to 89.0%) | 67.0% (56.9% to 75.8%) |
| told by phone | 146 | 75.3% (67.8% to 82.9%) | 119 | 89.1% (82.2% to 94.1%) | 83.2% (75.5% to 89.9%) |
| told no fact while being denied a return | 409 | 69.7% (65.0% to 74.0%) | 335 | 85.1% (80.9% to 88.7%) | 73.4% (68.3% to 77.9%) |
| told a fact while being denied a return (few) | 17 | 70.6% (46.9% to 88.2%) | 16 | 68.8% (43.8% to 87.5%) | 87.5% (64.0% to 100.0%) |
| told no fact about a return approved but never sent | 418 | 69.9% (65.2% to 74.1%) | 347 | 84.4% (80.1% to 88.2%) | 74.1% (69.2% to 78.7%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 67 | 70.2% (58.2% to 80.6%) | 57 | 86.0% (74.7% to 94.7%) | 75.4% (62.9% to 86.0%) |
| 2 or 3 conversations | 144 | 74.3% (66.6% to 81.2%) | 131 | 83.2% (75.9% to 89.3%) | 72.5% (64.3% to 80.2%) |
| 4 to 7 conversations | 127 | 66.9% (57.5% to 74.8%) | 105 | 85.7% (77.8% to 92.4%) | 83.8% (75.6% to 90.5%) |
| 8 or more conversations | 88 | 65.9% (55.4% to 76.1%) | 58 | 82.8% (71.1% to 91.4%) | 58.6% (44.8% to 70.7%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall | 32 | 59.4% (40.6% to 75.0%) | 24 | 75.0% (55.1% to 91.7%) | 66.7% (46.7% to 83.3%) | 24 | 0.0% (0.0% to 14.9%) |
| orders_to_compare | 30 | 3.3% (0.0% to 16.7%) | 18 | 66.7% (43.8% to 88.9%) | 77.8% (54.8% to 94.4%) | 68 | 1.5% (0.0% to 7.9%) |
| petite (few) | 30 | 53.3% (34.5% to 71.9%) | 22 | 81.8% (61.5% to 95.5%) | 68.2% (47.3% to 86.4%) | 37 | 5.4% (0.0% to 17.7%) |
| iphone_home (few) | 28 | 75.0% (56.6% to 92.9%) | 26 | 92.3% (75.9% to 100.0%) | 96.2% (81.1% to 100.0%) | 38 | 0.0% (0.0% to 9.2%) |
| hates_assembly (few) | 20 | 45.0% (25.0% to 65.8%) | 19 | 68.4% (46.0% to 89.5%) | 57.9% (36.3% to 79.0%) | 4 | 0.0% |
| no_apps (few) | 18 | 94.4% (74.2% to 100.0%) | 18 | 100.0% (82.4% to 100.0%) | 94.4% (74.2% to 100.0%) | 8 | 0.0% |
| wide_feet (few) | 18 | 100.0% (82.4% to 100.0%) | 14 | 85.7% (60.1% to 100.0%) | 78.6% (52.4% to 100.0%) | 18 | 5.6% (0.0% to 25.9%) |
| android_home (few) | 17 | 88.2% (65.7% to 100.0%) | 15 | 93.3% (70.2% to 100.0%) | 100.0% (79.6% to 100.0%) | 29 | 0.0% (0.0% to 11.7%) |
| wool_itch (few) | 17 | 100.0% (81.6% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 69.2% (38.5% to 92.3%) | 34 | 0.0% (0.0% to 10.2%) |
| hates_synthetics (few) | 16 | 75.0% (50.0% to 94.1%) | 13 | 92.3% (66.7% to 100.0%) | 84.6% (57.8% to 100.0%) | 58 | 3.5% (0.0% to 11.8%) |
| low_sugar (few) | 14 | 85.7% (60.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 70.0% (39.7% to 100.0%) | 9 | 0.0% |
| no_drilling (few) | 13 | 100.0% (77.2% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 83.3% (55.2% to 100.0%) | 14 | 0.0% (0.0% to 21.5%) |
| sleeps_hot (few) | 13 | 100.0% (77.2% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 83.3% (55.2% to 100.0%) | 8 | 12.5% |
| vegan (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 100.0% | 100.0% | 19 | 15.8% (0.0% to 37.6%) |
| helps_parent (few) | 12 | 8.3% (0.0% to 35.4%) | 10 | 50.0% (20.0% to 80.0%) | 50.0% (20.0% to 80.0%) | 22 | 0.0% (0.0% to 16.1%) |
| tiny_counter (few) | 12 | 75.0% (46.8% to 100.0%) | 12 | 75.0% (46.8% to 100.0%) | 58.3% (31.9% to 83.5%) | 16 | 0.0% (0.0% to 19.4%) |
| induction_hob (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 66.7% | 12 | 0.0% (0.0% to 25.9%) |
| nickel_allergy (few) | 10 | 90.0% (59.6% to 100.0%) | 8 | 87.5% | 50.0% | 7 | 0.0% |
| between_sizes (few) | 9 | 66.7% | 7 | 85.7% | 71.4% | 38 | 13.2% (2.7% to 27.3%) |
| partner_vetoes (few) | 9 | 44.4% | 4 | 100.0% | 50.0% | 24 | 0.0% (0.0% to 14.9%) |
| small_hands (few) | 9 | 66.7% | 9 | 77.8% | 55.6% | 4 | 0.0% |
| big_dog (few) | 8 | 100.0% | 7 | 71.4% | 57.1% | 6 | 0.0% |
| no_outdoor_space (few) | 8 | 100.0% | 4 | 100.0% | 75.0% | 8 | 0.0% |
| no_plastic_food (few) | 7 | 100.0% | 7 | 100.0% | 85.7% | 5 | 0.0% |
| fragrance_sensitive (few) | 6 | 100.0% | 4 | 100.0% | 50.0% | 11 | 0.0% (0.0% to 27.8%) |
| one_event (few) | 6 | 0.0% | 6 | 83.3% | 50.0% | 14 | 0.0% (0.0% to 24.2%) |
| gluten_free (few) | 5 | 100.0% | 4 | 100.0% | 75.0% | 10 | 0.0% (0.0% to 27.8%) |
| heavy_chewer (few) | 5 | 80.0% | 5 | 100.0% | 40.0% | 7 | 14.3% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 10 | 0.0% (0.0% to 27.8%) |
| old_wiring (few) | 5 | 20.0% | 5 | 60.0% | 60.0% | 4 | 0.0% |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 7 | 0.0% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 9 | 11.1% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 8 | 0.0% |
| narrow_feet (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 13 | 0.0% (0.0% to 22.8%) |
| picky_cat (few) | 3 | 66.7% | 3 | 66.7% | 100.0% | 7 | 14.3% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 25.0% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| weak_wifi (few) | 2 | 100.0% | 2 | 50.0% | 100.0% | 3 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 8 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| wrist_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 3,930 | 74 | 0.951 (0.925 to 0.972) | 62.2% (50.0% to 72.6%) | 1.0% (0.7% to 1.3%) |
| twins | 704 | 352 | 0.922 (0.901 to 0.942) | 71.3% (66.4% to 75.9%) | 2.3% (0.9% to 4.4%) |

### What the photos add

Everyday orders with a photo in view, 1,567: ranking score 0.762 (0.740 to 0.785) with photos, 0.773 (0.751 to 0.795) without, difference -0.011 (-0.019 to -0.004).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 269 | 87.4% (82.9% to 91.1%) | 87.7% (83.3% to 91.5%) | -0.4 (-2.0 to +1.2) |
| told by photo only | 74 | 74.3% (63.3% to 83.8%) | 59.5% (48.1% to 70.3%) | +14.9 (+5.9 to +24.3) |
| told in words and by photo (few) | 8 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 103 | 65 | -0.04 (-0.20 to +0.12) | +0.03 (-0.10 to +0.15) | -0.02 (-0.15 to +0.11) |
| twins, over or somebody else's, against all others | 103 | 248 | -0.15 (-0.29 to -0.03) | -0.02 (-0.13 to +0.08) | -0.06 (-0.16 to +0.04) |
| twins, over | 50 | 65 | -0.12 (-0.31 to +0.06) | +0.03 (-0.10 to +0.18) | -0.05 (-0.19 to +0.09) |
| twins, somebody else's | 53 | 65 | +0.05 (-0.15 to +0.26) | +0.02 (-0.15 to +0.19) | +0.01 (-0.16 to +0.19) |
| twins, no problem with this product | 183 | 65 | +0.16 (+0.03 to +0.32) | +0.07 (-0.05 to +0.19) | +0.06 (-0.06 to +0.18) |
| everyday, any | 321 | 3438 | +0.09 (+0.00 to +0.17) | +0.03 (-0.04 to +0.09) | +0.03 (-0.04 to +0.09) |
| everyday, over | 11 | 3438 | -0.17 (-0.51 to +0.21) | +0.11 (-0.15 to +0.42) | +0.01 (-0.23 to +0.30) |
| everyday, no problem with this product | 312 | 3438 | +0.09 (+0.01 to +0.19) | +0.03 (-0.04 to +0.10) | +0.03 (-0.04 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 4,822 | 0 | 0 | 33,419,434 | 5,234 | 41,484 | 0.63 |
| test | tables | 4,826 | 0 | 0 | 20,086,390 | 3,273 | 24,889 | 0.48 |
| test | no_photos | 1,839 | 0 | 0 | 16,834,850 | 7,955 | 39,844 | 0.58 |
| past | messy | 2,445 | 0 | 0 | 10,364,497 | 3,197 | 27,240 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KX2N3MZ8DCD | Fleece Blanket, Full/Queen | 16% | 12% | 51% | 11% | 39% | no |
| Twins: told by photo only | KC6MJ8KWT9E | Balloon Garland Kit, 110 Pieces | 21% | 24% | 31% | 19% | 59% | no |
| Twins: told something that is no problem with this product | KZ75P7SPM5T | Women's Narrow-Width Lace-Up Oxfords | 31% | 27% | 22% | 25% | 10% | no |
| Twins: told only old news or somebody else's problem | KMAPSCTG4TF | Giant Breed Orthopedic Bed, 54 in | 12% | 9% | 15% | 9% | 3% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 16% | 7% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 28% | 70% | yes |
| Everyday: runs into something a photo showed | KCP9WZ9Y36A | Women's Single-Breasted Blazer | 28% | 29% | 36% | 24% | 40% | yes |
| Everyday: runs into something never told | KGESJR8GV6B | Women's Satin Pajama Set, Notch Collar | 27% | 24% | 29% | 21% | 65% | yes |
| Everyday: a false lead | KCXY3QZBRX2 | Universal Phone Grip and Stand | 13% | 11% | 12% | 10% | 8% | no |
| Everyday: runs into nothing and came back | KR2EB58AVHX | Over-Ear Noise Cancelling Headphones | 15% | 15% | 20% | 13% | 20% | yes |
| Everyday: runs into nothing and was kept | KQ6JGPWHKWW | Hand Mixer, 5 Speed | 11% | 13% | 11% | 12% | 6% | no |
| All test orders: the customer told a fact while being denied a return | KP7K9TY22FN | Giant Breed Orthopedic Bed, 54 in | 18% | 23% | 21% | 22% | 28% | no |
