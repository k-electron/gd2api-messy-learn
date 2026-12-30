# Report: live-test

> **PROVISIONAL: 5,743 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 2,937 of 9,410 past orders.**

Made 2026-12-30 09:02 UTC from 5,743 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.093 to -0.072), n = 4,884 of 2,642 customers<br>What M1 can show is limited: 92 of these orders (1.9% (1.5% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.009 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.092 to -0.071), n = 4,884 of 2,642 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.000 (-0.001 to +0.001), n = 4,884 of 2,642 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.000 (-0.011 to +0.010). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.032 to -0.018), n = 4,884 of 2,642 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.5% (82.5% to 90.3%), n = 349<br>Google minus GBM, hard twins: right twins +8.0 (+2.9 to +13.2) points, n = 349<br>Hard pairs whose other customer told of something harmless here, 229: Google 83.8% (78.5% to 88.2%), GBM 77.3% (71.4% to 82.5%).<br>Hard pairs whose other customer told of something over, and said so, 60: Google 96.7% (88.6% to 100.0%), GBM 80.0% (68.2% to 90.0%).<br>Of these, an agent answered that it does not stand in the way, 33: Google 93.9% (80.4% to 100.0%), GBM 72.7% (55.8% to 87.9%).<br>Of these, an agent did not answer that it does not stand in the way (few), 27: Google 100.0% (87.5% to 100.0%), GBM 88.9% (71.9% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 60: Google 86.7% (75.8% to 95.0%), GBM 81.7% (70.1% to 90.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (2.9 to 3.7) points, n = 4,884 of 2,642 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+2.9 to +3.7) points, n = 4,884 of 2,642 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.4% (65.4% to 90.2%), n = 51<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 68.6% (55.0% to 80.4%), n = 51<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +9.8 (-0.1 to +19.9) points, n = 51<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 51 pairs: 78.4% (65.4% to 90.2%) with photos, 68.6% (55.0% to 80.4%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 30 pairs remain without the 21 in which a customer's words describe another view than the picture: 76.7% (59.1% to 90.0%) with photos, 66.7% (48.8% to 83.3%) without. The photos move Google from the wrong customer to the right one in 4 pairs and from the right one to the wrong one in 1.<br>All 57 hard pairs told by photo only: 80.7% (68.7% to 91.2%) with photos, 71.9% (59.2% to 82.5%) without. The photos move Google from the wrong customer to the right one in 6 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.3% (42.4% to 67.4%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.035 (-0.177 to 0.114), n = 80 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.001 to +0.003), n = 4,884 of 2,642 customers<br>The gain is too small to matter. |

## Everyday orders: 4,884, of 2,642 customers

Orders of one customer are alike, so they tell as much as 3,645 independent orders would about the true odds, and as 4,647 about what came back.

13.8% (12.8% to 14.8%) came back. Saying that of every order would give a log loss of 0.401 (0.383 to 0.419).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.823 (0.812 to 0.834) | 0.746 (0.726 to 0.765) | 0.353 (0.337 to 0.370) | 0.3 (0.2 to 0.7) | +0.3 (-0.1 to +0.6) |
| GBM | 0.833 (0.822 to 0.845) | 0.749 (0.730 to 0.768) | 0.351 (0.336 to 0.368) | 0.4 (0.2 to 0.7) | +0.1 (-0.2 to +0.5) |
| Google | 0.751 (0.736 to 0.766) | 0.723 (0.703 to 0.744) | 0.371 (0.356 to 0.387) | 3.3 (2.9 to 3.7) | +3.3 (+2.9 to +3.7) |
| GBM + Google | 0.833 (0.822 to 0.844) | 0.749 (0.730 to 0.768) | 0.352 (0.336 to 0.369) | 1.1 (0.7 to 1.4) | -0.7 (-1.1 to -0.4) |
| GBM, same formula without Google | 0.833 (0.822 to 0.845) | 0.749 (0.730 to 0.768) | 0.352 (0.335 to 0.369) | 1.0 (0.6 to 1.3) | -0.8 (-1.2 to -0.4) |
| GBM, tables only | 0.833 (0.822 to 0.843) | 0.746 (0.726 to 0.764) | 0.353 (0.337 to 0.370) | 0.3 (0.2 to 0.8) | +0.2 (-0.1 to +0.6) |
| GBM told the facts by hand | 0.835 (0.824 to 0.846) | 0.753 (0.734 to 0.772) | 0.349 (0.333 to 0.366) | 0.4 (0.3 to 0.8) | +0.1 (-0.2 to +0.5) |
| Google, tables only | 0.776 (0.763 to 0.790) | 0.727 (0.706 to 0.747) | 0.362 (0.346 to 0.379) | 1.2 (0.9 to 1.6) | +1.0 (+0.6 to +1.4) |
| Average of GBM and Google | 0.808 (0.796 to 0.820) | 0.741 (0.721 to 0.760) | 0.356 (0.341 to 0.372) | 1.7 (1.4 to 2.1) | +1.7 (+1.4 to +2.1) |
| The product's past return rate | 0.760 (0.746 to 0.774) | 0.722 (0.701 to 0.743) | 0.362 (0.346 to 0.380) | 0.3 (0.2 to 0.8) | +0.1 (-0.3 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.807 (0.789 to 0.825) | 0.315 (0.298 to 0.331) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.014 to -0.007) | -0.003 (-0.007 to +0.001) | +0.001 (-0.000 to +0.003) |
| Regression minus Google | +0.072 (+0.061 to +0.083) | +0.022 (+0.011 to +0.033) | -0.018 (-0.024 to -0.012) |
| Regression minus GBM + Google | -0.010 (-0.014 to -0.006) | -0.003 (-0.008 to +0.001) | +0.001 (-0.002 to +0.003) |
| GBM minus Google | +0.082 (+0.072 to +0.093) | +0.025 (+0.015 to +0.035) | -0.020 (-0.025 to -0.014) |
| GBM minus GBM + Google | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.001) | -0.001 (-0.002 to +0.000) |
| Google minus GBM + Google | -0.082 (-0.092 to -0.071) | -0.026 (-0.036 to -0.016) | +0.019 (+0.013 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.6% (14.6% to 16.5%) | 28.0% (26.8% to 29.2%) | 46.0% (44.7% to 47.4%) |
| GBM | 16.2% (15.1% to 17.1%) | 28.8% (27.5% to 29.9%) | 46.9% (45.6% to 48.3%) |
| Google | 14.1% (13.2% to 15.3%) | 26.0% (24.7% to 27.4%) | 43.3% (41.8% to 44.8%) |
| GBM + Google | 16.2% (15.2% to 17.3%) | 28.5% (27.4% to 29.9%) | 47.3% (45.9% to 48.7%) |
| GBM, same formula without Google | 16.2% (15.1% to 17.1%) | 28.8% (27.5% to 29.9%) | 46.9% (45.6% to 48.3%) |
| GBM, tables only | 16.1% (14.9% to 16.9%) | 28.0% (26.8% to 29.4%) | 46.6% (45.2% to 48.0%) |
| GBM told the facts by hand | 16.7% (15.6% to 17.7%) | 28.9% (27.7% to 30.2%) | 47.3% (45.9% to 48.7%) |
| Google, tables only | 15.2% (14.1% to 16.1%) | 26.2% (24.9% to 27.5%) | 44.1% (42.7% to 45.7%) |
| Average of GBM and Google | 16.0% (14.9% to 16.9%) | 27.1% (25.8% to 28.5%) | 45.8% (44.5% to 47.3%) |
| The product's past return rate | 13.3% (12.2% to 14.5%) | 23.7% (22.4% to 25.0%) | 42.5% (41.0% to 44.1%) |
| True odds (the ceiling) | 25.2% (24.5% to 25.8%) | 39.3% (38.3% to 40.2%) | 56.7% (55.7% to 57.6%) |

## Twin orders: 859, of 859 customers

27.0% (24.4% to 29.7%) came back. Saying that of every order would give a log loss of 0.583 (0.558 to 0.610).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.509 (0.462 to 0.553) | 0.624 (0.585 to 0.664) | 0.603 (0.558 to 0.648) | 8.6 (7.9 to 9.4) | -8.6 (-9.4 to -7.8) |
| GBM | 0.649 (0.612 to 0.684) | 0.664 (0.624 to 0.703) | 0.572 (0.530 to 0.613) | 7.0 (6.3 to 7.8) | -7.0 (-7.8 to -6.3) |
| Google | 0.614 (0.576 to 0.654) | 0.668 (0.627 to 0.709) | 0.619 (0.581 to 0.659) | 9.7 (8.5 to 11.1) | +9.2 (+7.7 to +10.6) |
| GBM + Google | 0.679 (0.644 to 0.712) | 0.675 (0.636 to 0.714) | 0.570 (0.528 to 0.611) | 7.8 (7.1 to 8.5) | -7.8 (-8.5 to -7.1) |
| GBM, same formula without Google | 0.649 (0.612 to 0.684) | 0.664 (0.624 to 0.703) | 0.580 (0.537 to 0.623) | 8.5 (7.8 to 9.2) | -8.5 (-9.2 to -7.8) |
| GBM, tables only | 0.512 (0.466 to 0.556) | 0.617 (0.579 to 0.657) | 0.608 (0.561 to 0.654) | 9.1 (8.4 to 9.8) | -9.1 (-9.8 to -8.4) |
| GBM told the facts by hand | 0.785 (0.759 to 0.809) | 0.716 (0.676 to 0.755) | 0.527 (0.492 to 0.561) | 1.8 (1.2 to 2.6) | -1.8 (-2.5 to -1.0) |
| Google, tables only | 0.507 (0.458 to 0.553) | 0.624 (0.584 to 0.664) | 0.601 (0.555 to 0.645) | 7.2 (6.4 to 8.2) | -6.6 (-7.4 to -5.7) |
| Average of GBM and Google | 0.671 (0.636 to 0.706) | 0.684 (0.644 to 0.725) | 0.544 (0.512 to 0.576) | 3.1 (2.4 to 4.2) | +1.1 (+0.1 to +2.0) |
| The product's past return rate | 0.466 (0.421 to 0.510) | 0.597 (0.558 to 0.635) | 0.615 (0.568 to 0.659) | 8.9 (8.1 to 9.7) | -8.9 (-9.7 to -8.1) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.788 (0.755 to 0.823) | 0.476 (0.441 to 0.512) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.141 (-0.163 to -0.120) | -0.040 (-0.058 to -0.022) | +0.031 (+0.021 to +0.041) |
| Regression minus Google | -0.106 (-0.157 to -0.057) | -0.044 (-0.085 to -0.001) | -0.016 (-0.066 to +0.031) |
| Regression minus GBM + Google | -0.170 (-0.195 to -0.148) | -0.051 (-0.071 to -0.031) | +0.033 (+0.024 to +0.043) |
| GBM minus Google | +0.035 (-0.008 to +0.078) | -0.004 (-0.042 to +0.033) | -0.047 (-0.092 to -0.005) |
| GBM minus GBM + Google | -0.029 (-0.035 to -0.025) | -0.011 (-0.015 to -0.007) | +0.002 (-0.001 to +0.005) |
| Google minus GBM + Google | -0.065 (-0.106 to -0.022) | -0.007 (-0.043 to +0.030) | +0.049 (+0.008 to +0.095) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.3% (8.1% to 10.4%) | 17.4% (15.8% to 19.2%) | 29.8% (28.0% to 32.0%) |
| GBM | 10.3% (9.2% to 11.3%) | 20.3% (18.8% to 21.8%) | 34.6% (32.5% to 36.4%) |
| Google | 7.7% (6.6% to 8.6%) | 16.5% (15.0% to 18.0%) | 30.6% (28.6% to 32.5%) |
| GBM + Google | 10.7% (9.8% to 11.8%) | 20.4% (19.1% to 21.7%) | 35.3% (33.5% to 37.3%) |
| GBM, same formula without Google | 10.3% (9.2% to 11.3%) | 20.3% (18.8% to 21.8%) | 34.6% (32.5% to 36.4%) |
| GBM, tables only | 9.3% (8.2% to 10.4%) | 17.3% (15.5% to 18.9%) | 29.6% (27.9% to 32.0%) |
| GBM told the facts by hand | 11.3% (10.4% to 12.5%) | 22.1% (20.9% to 23.5%) | 38.7% (37.1% to 40.5%) |
| Google, tables only | 8.2% (7.0% to 9.6%) | 17.0% (15.1% to 18.6%) | 31.6% (29.5% to 33.5%) |
| Average of GBM and Google | 11.5% (10.3% to 12.3%) | 19.4% (17.8% to 20.8%) | 33.1% (31.3% to 35.1%) |
| The product's past return rate | 8.6% (7.9% to 9.5%) | 16.2% (15.1% to 17.3%) | 30.0% (28.3% to 31.4%) |
| True odds (the ceiling) | 14.3% (13.7% to 14.9%) | 26.1% (25.1% to 27.0%) | 45.3% (44.0% to 46.6%) |

## Twins: 429 pairs, 349 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 349 | All pairs, 429 | The other customer told something that is no problem with this product, 229 | The other customer told only of something that is over, and said so, 60 | The other customer told only of somebody else's problem, 60 | The other customer told nothing on the subject, 80 |
|---|---|---|---|---|---|---|
| Regression | 51.9% (46.6% to 57.1%) | 49.2% (44.5% to 53.9%) | 52.0% (45.5% to 58.5%) | 55.0% (41.7% to 68.3%) | 48.3% (36.2% to 61.7%) | 37.5% (27.5% to 48.8%) |
| GBM | 78.5% (73.6% to 82.8%) | 73.0% (68.6% to 77.2%) | 77.3% (71.4% to 82.5%) | 80.0% (68.2% to 90.0%) | 81.7% (70.1% to 91.7%) | 48.8% (37.5% to 59.5%) |
| Google | 86.5% (82.5% to 90.3%) | 85.3% (81.7% to 88.6%) | 83.8% (78.5% to 88.2%) | 96.7% (88.6% to 100.0%) | 86.7% (75.8% to 95.0%) | 80.0% (70.0% to 88.8%) |
| GBM + Google | 84.5% (80.4% to 88.2%) | 80.9% (76.9% to 84.6%) | 83.4% (78.0% to 87.8%) | 83.3% (72.0% to 91.7%) | 90.0% (79.8% to 96.7%) | 65.0% (54.1% to 75.0%) |
| GBM, same formula without Google | 78.5% (73.6% to 82.8%) | 73.0% (68.6% to 77.2%) | 77.3% (71.4% to 82.5%) | 80.0% (68.2% to 90.0%) | 81.7% (70.1% to 91.7%) | 48.8% (37.5% to 59.5%) |
| GBM, tables only | 53.6% (48.3% to 58.8%) | 49.9% (45.2% to 54.8%) | 51.5% (45.0% to 58.1%) | 58.3% (45.7% to 71.7%) | 56.7% (43.3% to 68.4%) | 33.8% (23.8% to 44.6%) |
| GBM told the facts by hand | 94.6% (91.6% to 96.9%) | 93.7% (91.0% to 96.0%) | 98.7% (96.2% to 100.0%) | 75.0% (62.8% to 86.7%) | 98.3% (91.1% to 100.0%) | 90.0% (81.5% to 96.2%) |
| Google, tables only | 56.7% (51.5% to 61.9%) | 52.9% (48.2% to 57.6%) | 51.5% (45.0% to 57.9%) | 71.7% (58.3% to 83.3%) | 61.7% (49.0% to 73.3%) | 36.2% (26.2% to 47.5%) |
| Average of GBM and Google | 88.5% (84.8% to 91.7%) | 86.5% (82.9% to 89.5%) | 86.5% (81.4% to 90.8%) | 95.0% (86.3% to 100.0%) | 90.0% (79.8% to 96.7%) | 77.5% (67.2% to 86.2%) |
| The product's past return rate | 50.0% (44.8% to 55.2%) | 50.0% (45.3% to 54.7%) | 50.0% (43.6% to 56.4%) | 50.0% (37.7% to 62.3%) | 50.0% (37.7% to 62.3%) | 50.0% (39.3% to 60.7%) |
| True odds (the ceiling) | 97.4% (95.2% to 98.9%) | 97.7% (95.8% to 99.1%) | 98.2% (95.6% to 99.6%) | 98.3% (91.1% to 100.0%) | 93.3% (84.1% to 98.3%) | 98.8% (93.2% to 100.0%) |
| Google, no photos | 84.8% (80.7% to 88.5%) | 82.3% (78.4% to 85.8%) | 81.2% (75.5% to 86.0%) | 96.7% (88.6% to 100.0%) | 86.7% (75.8% to 95.0%) | 71.2% (60.5% to 80.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (44.9% to 55.4%) | 50.2% (45.5% to 54.9%) |
| More returns refused | 49.9% (44.6% to 55.1%) | 50.0% (45.3% to 54.7%) |
| More text by the customer | 51.7% (46.5% to 56.9%) | 50.7% (45.8% to 55.7%) |
| More conversations | 51.3% (46.1% to 56.5%) | 49.4% (44.7% to 54.1%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 92 | 0.72 (0.57 to 0.82) | 0.75 (0.61 to 0.85) | 0.45 (0.25 to 0.62) | 0.75 (0.61 to 0.85) |
| Runs into something told in words only | 78 | 0.74 (0.59 to 0.84) | 0.76 (0.62 to 0.86) | 0.39 (0.17 to 0.60) | 0.76 (0.60 to 0.85) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 13 | 0.58 (-0.02 to 0.93) | 0.64 (0.06 to 0.95) | 0.68 (0.08 to 0.95) | 0.64 (0.08 to 0.96) |
| Runs into something never told | 125 | 0.73 (0.60 to 0.81) | 0.74 (0.62 to 0.82) | 0.71 (0.60 to 0.79) | 0.74 (0.62 to 0.82) |
| Runs into nothing | 4,667 | 0.83 (0.82 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 400 | 0.85 (0.81 to 0.88) | 0.85 (0.81 to 0.88) | 0.73 (0.67 to 0.78) | 0.85 (0.81 to 0.88) |
| Last contact by email | 1,739 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| Last contact by chat | 1,203 | 0.80 (0.77 to 0.82) | 0.81 (0.78 to 0.83) | 0.73 (0.70 to 0.76) | 0.81 (0.79 to 0.84) |
| Last contact by phone | 1,942 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.85 (0.83 to 0.86) |
| 1 conversation | 835 | 0.77 (0.74 to 0.80) | 0.79 (0.76 to 0.82) | 0.74 (0.71 to 0.78) | 0.79 (0.76 to 0.82) |
| 2 or 3 conversations | 1,326 | 0.82 (0.79 to 0.84) | 0.82 (0.80 to 0.84) | 0.75 (0.72 to 0.78) | 0.82 (0.79 to 0.84) |
| 4 to 7 conversations | 1,390 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.72 to 0.78) | 0.84 (0.81 to 0.85) |
| 8 or more conversations | 1,333 | 0.86 (0.85 to 0.88) | 0.87 (0.85 to 0.89) | 0.77 (0.74 to 0.79) | 0.87 (0.85 to 0.89) |
| Was denied a return before | 961 | 0.84 (0.82 to 0.86) | 0.85 (0.82 to 0.87) | 0.74 (0.70 to 0.77) | 0.84 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 16 | 0.79 (0.44 to 0.94) | 0.82 (0.42 to 0.96) | 0.56 (-0.02 to 0.89) | 0.82 (0.45 to 0.97) |
| Never denied a return | 3,923 | 0.82 (0.80 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,014 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.86) | 0.76 (0.73 to 0.79) | 0.84 (0.82 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 7 | 0.54 | 0.57 | 0.75 | 0.54 |
| No approved return left unsent | 3,870 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 611 | 0.75 (0.71 to 0.79) | 0.76 (0.72 to 0.80) | 0.69 (0.64 to 0.74) | 0.76 (0.72 to 0.80) |
| Customer for a year or more | 4,273 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 297 | 0.72 (0.65 to 0.78) | 0.75 (0.69 to 0.80) | 0.62 (0.53 to 0.68) | 0.75 (0.69 to 0.80) |
| On sale for 3 months or more | 4,587 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 3,015 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.72 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 1,869 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.76 (0.74 to 0.78) | 0.85 (0.83 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 395 | 76.2% (71.6% to 80.5%) | 325 | 87.4% (83.3% to 90.8%) | 80.6% (76.0% to 84.9%) |
| told by photo only | 86 | 43.0% (31.4% to 53.6%) | 85 | 76.5% (66.4% to 85.9%) | 43.5% (32.9% to 54.1%) |
| told in words and by photo | 32 | 78.1% (61.1% to 90.9%) | 19 | 89.5% (68.6% to 100.0%) | 73.7% (51.2% to 94.7%) |
| never told | 121 | 3.3% (0.8% to 8.2%) | 0 | - | - |
| told less than 3 months ago | 43 | 67.4% (52.3% to 81.4%) | 21 | 100.0% (84.5% to 100.0%) | 81.0% (60.0% to 95.2%) |
| told 3 to 12 months ago | 113 | 74.3% (65.3% to 82.3%) | 94 | 87.2% (79.0% to 93.6%) | 71.3% (61.4% to 79.8%) |
| told 1 to 2 years ago | 119 | 69.8% (60.5% to 78.1%) | 101 | 86.1% (78.1% to 92.1%) | 81.2% (72.5% to 88.1%) |
| told more than 2 years ago | 238 | 70.2% (64.0% to 76.4%) | 213 | 82.6% (77.0% to 87.8%) | 69.0% (62.4% to 75.1%) |
| told by email | 204 | 67.2% (60.5% to 73.5%) | 178 | 83.2% (77.0% to 88.2%) | 69.1% (62.0% to 75.8%) |
| told by chat | 140 | 70.0% (61.7% to 78.3%) | 111 | 84.7% (76.8% to 91.0%) | 69.4% (60.3% to 77.5%) |
| told by phone | 169 | 75.7% (68.6% to 82.2%) | 140 | 88.6% (82.2% to 93.6%) | 80.7% (73.4% to 86.4%) |
| told no fact while being denied a return | 488 | 70.5% (66.3% to 74.6%) | 405 | 85.9% (82.2% to 89.4%) | 72.6% (68.0% to 76.8%) |
| told a fact while being denied a return (few) | 25 | 76.0% (56.6% to 92.0%) | 24 | 75.0% (54.2% to 91.7%) | 79.2% (59.5% to 91.7%) |
| told no fact about a return approved but never sent | 505 | 70.9% (66.7% to 74.7%) | 425 | 85.4% (81.7% to 88.7%) | 72.9% (68.5% to 77.0%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 77 | 71.4% (60.5% to 80.5%) | 67 | 86.6% (76.4% to 94.0%) | 74.6% (63.1% to 85.1%) |
| 2 or 3 conversations | 170 | 74.1% (67.0% to 80.6%) | 156 | 84.0% (77.4% to 89.7%) | 70.5% (62.9% to 77.6%) |
| 4 to 7 conversations | 162 | 70.4% (62.9% to 77.2%) | 134 | 86.6% (79.8% to 91.8%) | 81.3% (73.9% to 87.3%) |
| 8 or more conversations | 104 | 65.4% (55.6% to 74.3%) | 72 | 84.7% (74.7% to 93.1%) | 61.1% (49.6% to 72.2%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 40 | 7.5% (0.0% to 19.9%) | 26 | 61.5% (42.3% to 80.8%) | 84.6% (66.5% to 96.2%) | 74 | 1.4% (0.0% to 7.3%) |
| tall | 40 | 62.5% (46.2% to 79.5%) | 28 | 78.6% (60.5% to 92.9%) | 64.3% (45.8% to 82.1%) | 28 | 0.0% (0.0% to 12.9%) |
| petite | 39 | 61.5% (44.7% to 76.9%) | 29 | 86.2% (69.4% to 96.5%) | 65.5% (47.3% to 82.8%) | 45 | 6.7% (0.0% to 17.9%) |
| iphone_home | 30 | 73.3% (55.5% to 86.7%) | 28 | 92.9% (77.3% to 100.0%) | 96.4% (82.3% to 100.0%) | 45 | 0.0% (0.0% to 7.9%) |
| android_home (few) | 23 | 91.3% (73.2% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 33 | 0.0% (0.0% to 10.4%) |
| hates_assembly (few) | 23 | 43.5% (21.7% to 65.2%) | 22 | 68.2% (47.3% to 86.4%) | 54.5% (31.8% to 73.1%) | 6 | 0.0% |
| hates_synthetics (few) | 23 | 73.9% (53.2% to 90.9%) | 20 | 95.0% (76.4% to 100.0%) | 90.0% (69.9% to 100.0%) | 65 | 3.1% (0.0% to 10.6%) |
| wide_feet (few) | 23 | 100.0% (85.7% to 100.0%) | 19 | 89.5% (68.6% to 100.0%) | 73.7% (51.2% to 94.7%) | 21 | 4.8% (0.0% to 22.7%) |
| no_apps (few) | 21 | 95.2% (77.3% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 95.2% (77.3% to 100.0%) | 10 | 0.0% (0.0% to 27.8%) |
| wool_itch (few) | 19 | 100.0% (83.2% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 41 | 0.0% (0.0% to 8.6%) |
| low_sugar (few) | 15 | 86.7% (62.1% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 63.6% (35.4% to 90.9%) | 10 | 0.0% (0.0% to 27.8%) |
| tiny_counter (few) | 15 | 80.0% (54.8% to 100.0%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 19 | 0.0% (0.0% to 16.8%) |
| no_drilling (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 76.9% (49.7% to 100.0%) | 15 | 0.0% (0.0% to 20.4%) |
| sleeps_hot (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 76.9% (49.7% to 100.0%) | 10 | 10.0% (0.0% to 40.4%) |
| vegan (few) | 14 | 100.0% (78.5% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 100.0% (72.2% to 100.0%) | 21 | 14.3% (0.0% to 34.6%) |
| between_sizes (few) | 12 | 66.7% (39.1% to 91.7%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 43 | 11.6% (2.4% to 24.5%) |
| helps_parent (few) | 12 | 8.3% (0.0% to 35.4%) | 10 | 50.0% (20.0% to 80.0%) | 50.0% (20.0% to 80.0%) | 27 | 0.0% (0.0% to 13.3%) |
| nickel_allergy (few) | 12 | 91.7% (64.6% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 50.0% (20.0% to 80.0%) | 8 | 0.0% |
| induction_hob (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 60.0% (30.0% to 90.0%) | 14 | 0.0% (0.0% to 22.8%) |
| partner_vetoes (few) | 10 | 50.0% (20.0% to 80.0%) | 5 | 100.0% | 60.0% | 33 | 0.0% (0.0% to 11.3%) |
| small_hands (few) | 10 | 70.0% (39.7% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 5 | 0.0% |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 9 | 0.0% |
| fragrance_sensitive (few) | 9 | 100.0% | 7 | 100.0% | 57.1% | 13 | 0.0% (0.0% to 24.2%) |
| no_plastic_food (few) | 9 | 100.0% | 9 | 88.9% | 77.8% | 8 | 0.0% |
| one_event (few) | 9 | 11.1% | 9 | 88.9% | 44.4% | 17 | 0.0% (0.0% to 21.5%) |
| no_outdoor_space (few) | 8 | 100.0% | 5 | 100.0% | 80.0% | 9 | 0.0% |
| back_injury (few) | 6 | 100.0% | 5 | 80.0% | 60.0% | 10 | 10.0% (0.0% to 40.4%) |
| heavy_chewer (few) | 6 | 83.3% | 6 | 100.0% | 50.0% | 9 | 11.1% |
| old_wiring (few) | 6 | 33.3% | 6 | 66.7% | 66.7% | 6 | 0.0% |
| gluten_free (few) | 5 | 100.0% | 4 | 100.0% | 75.0% | 10 | 0.0% (0.0% to 27.8%) |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 10 | 0.0% (0.0% to 27.8%) |
| mouthing_toddler (few) | 4 | 0.0% | 4 | 75.0% | 75.0% | 8 | 0.0% |
| narrow_feet (few) | 4 | 75.0% | 4 | 75.0% | 25.0% | 18 | 0.0% (0.0% to 18.4%) |
| picky_cat (few) | 4 | 75.0% | 4 | 75.0% | 100.0% | 9 | 22.2% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 11 | 9.1% (0.0% to 37.7%) |
| noise_sensitive (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 11 | 0.0% (0.0% to 25.9%) |
| weak_wifi (few) | 3 | 100.0% | 3 | 66.7% | 100.0% | 3 | 0.0% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 5 | 20.0% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 4 | 0.0% |
| latex_allergy (few) | 1 | 100.0% | 0 | - | - | 2 | 50.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 4 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 5 | 20.0% |
| wrist_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 4,651 | 84 | 0.954 (0.932 to 0.972) | 61.9% (50.6% to 72.5%) | 1.0% (0.7% to 1.3%) |
| twins | 859 | 429 | 0.923 (0.905 to 0.940) | 72.5% (68.1% to 76.5%) | 2.8% (1.4% to 4.8%) |

### What the photos add

Everyday orders with a photo in view, 1,869: ranking score 0.763 (0.741 to 0.784) with photos, 0.771 (0.749 to 0.791) without, difference -0.008 (-0.015 to -0.002).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 325 | 87.4% (83.3% to 91.1%) | 87.4% (83.3% to 90.8%) | +0.0 (-1.5 to +1.5) |
| told by photo only | 85 | 76.5% (66.4% to 85.9%) | 61.2% (50.5% to 71.8%) | +15.3 (+6.3 to +24.7) |
| told in words and by photo (few) | 19 | 89.5% (68.6% to 100.0%) | 89.5% (68.6% to 100.0%) | +0.0 (-18.8 to +18.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 120 | 80 | -0.03 (-0.17 to +0.12) | +0.03 (-0.09 to +0.15) | -0.02 (-0.13 to +0.10) |
| twins, over or somebody else's, against all others | 120 | 309 | -0.15 (-0.27 to -0.02) | -0.04 (-0.13 to +0.06) | -0.08 (-0.17 to +0.02) |
| twins, over | 60 | 80 | -0.11 (-0.27 to +0.05) | +0.04 (-0.08 to +0.17) | -0.04 (-0.16 to +0.09) |
| twins, somebody else's | 60 | 80 | +0.04 (-0.15 to +0.25) | +0.02 (-0.13 to +0.18) | +0.01 (-0.14 to +0.17) |
| twins, no problem with this product | 229 | 80 | +0.15 (+0.01 to +0.30) | +0.10 (-0.02 to +0.21) | +0.09 (-0.03 to +0.21) |
| everyday, any | 371 | 4075 | +0.09 (+0.02 to +0.17) | +0.03 (-0.03 to +0.09) | +0.03 (-0.03 to +0.09) |
| everyday, over | 12 | 4075 | -0.09 (-0.44 to +0.34) | +0.14 (-0.11 to +0.44) | +0.05 (-0.19 to +0.32) |
| everyday, no problem with this product | 361 | 4075 | +0.10 (+0.02 to +0.18) | +0.03 (-0.03 to +0.09) | +0.03 (-0.03 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 5,745 | 0 | 0 | 39,892,013 | 5,254 | 41,484 | 0.63 |
| test | tables | 5,745 | 0 | 0 | 23,927,911 | 3,279 | 24,889 | 0.48 |
| test | no_photos | 2,210 | 0 | 0 | 20,082,448 | 7,795 | 39,844 | 0.58 |
| past | messy | 2,937 | 0 | 0 | 12,405,209 | 3,178 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K5DQ9X3Y89W | Electric Kettle, 1.7 L | 7% | 10% | 48% | 11% | 23% | no |
| Twins: told by photo only | KC6MJ8KWT9E | Balloon Garland Kit, 110 Pieces | 21% | 24% | 31% | 21% | 59% | no |
| Twins: told something that is no problem with this product | KZ75P7SPM5T | Women's Narrow-Width Lace-Up Oxfords | 31% | 27% | 22% | 25% | 10% | no |
| Twins: told only old news or somebody else's problem | KMAPSCTG4TF | Giant Breed Orthopedic Bed, 54 in | 12% | 9% | 15% | 10% | 3% | no |
| Twins: told nothing on the subject | KN9SJPDGXPC | Metal Platform Bed Frame, Full | 9% | 10% | 16% | 10% | 6% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 12% | 53% | yes |
| Everyday: runs into something a photo showed | KBMQFGM5AJE | Gold-Tone Hoop Earrings, 3 Pairs | 6% | 6% | 37% | 7% | 16% | no |
| Everyday: runs into something never told | K6B87P5HHHX | Women's Pleated Midi Skirt, Elastic Waist | 23% | 25% | 26% | 22% | 61% | no |
| Everyday: a false lead | KKDVN34RCC4 | Wool Watch Cap | 9% | 10% | 13% | 10% | 6% | no |
| Everyday: runs into nothing and came back | K7B67PMJC46 | Doorway Pull-Up Bar | 14% | 16% | 20% | 15% | 85% | yes |
| Everyday: runs into nothing and was kept | K27VHRYH3F3 | Men's Crew T-Shirts, 5-Pack | 11% | 10% | 11% | 10% | 5% | no |
| All test orders: the customer told a fact while being denied a return | KBW3CM79J4V | World Spice Collection, 20 Jars | 5% | 3% | 26% | 3% | 2% | no |
