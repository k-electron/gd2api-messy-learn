# Report: live-test

> **PROVISIONAL: 5,966 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 3,063 of 9,410 past orders.**

Made 2026-12-30 10:25 UTC from 5,966 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.092 to -0.072), n = 5,082 of 2,708 customers<br>What M1 can show is limited: 96 of these orders (1.9% (1.5% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.009 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.091 to -0.070), n = 5,082 of 2,708 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.004 (-0.005 to -0.002), n = 5,082 of 2,708 customers<br>With doubt about the formula's weights: -0.004 (-0.014 to +0.006). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.031 to -0.017), n = 5,082 of 2,708 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.3% (82.4% to 89.9%), n = 358<br>Google minus GBM, hard twins: right twins +8.7 (+3.4 to +13.7) points, n = 358<br>Hard pairs whose other customer told of something harmless here, 234: Google 83.3% (78.0% to 88.0%), GBM 76.1% (70.2% to 81.6%).<br>Hard pairs whose other customer told of something over, and said so, 63: Google 96.8% (89.1% to 100.0%), GBM 79.4% (67.8% to 88.9%).<br>Of these, an agent answered that it does not stand in the way, 36: Google 94.4% (81.9% to 100.0%), GBM 72.2% (56.0% to 86.1%).<br>Of these, an agent did not answer that it does not stand in the way (few), 27: Google 100.0% (87.5% to 100.0%), GBM 88.9% (71.9% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 61: Google 86.9% (76.2% to 95.1%), GBM 82.0% (70.5% to 91.8%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (2.9 to 3.8) points, n = 5,082 of 2,708 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+2.9 to +3.8) points, n = 5,082 of 2,708 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 75.9% (63.0% to 87.0%), n = 54<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 64.8% (51.5% to 77.8%), n = 54<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +11.1 (+1.2 to +22.2) points, n = 54<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 54 pairs: 75.9% (63.0% to 87.0%) with photos, 64.8% (51.5% to 77.8%) without. The photos move Google from the wrong customer to the right one in 7 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 33 pairs remain without the 21 in which a customer's words describe another view than the picture: 72.7% (55.8% to 87.9%) with photos, 60.6% (42.4% to 78.8%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>All 63 hard pairs told by photo only: 79.4% (67.8% to 88.9%) with photos, 68.2% (56.0% to 79.4%) without. The photos move Google from the wrong customer to the right one in 8 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 57.1% (44.9% to 68.6%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.035 (-0.170 to 0.106), n = 84 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.001 to +0.004), n = 5,082 of 2,708 customers<br>The gain is too small to matter. |

## Everyday orders: 5,082, of 2,708 customers

Orders of one customer are alike, so they tell as much as 3,761 independent orders would about the true odds, and as 4,843 about what came back.

13.9% (13.0% to 14.9%) came back. Saying that of every order would give a log loss of 0.403 (0.386 to 0.421).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.825 (0.813 to 0.835) | 0.746 (0.727 to 0.765) | 0.355 (0.340 to 0.371) | 0.3 (0.2 to 0.7) | +0.3 (-0.1 to +0.6) |
| GBM | 0.835 (0.823 to 0.845) | 0.749 (0.730 to 0.768) | 0.353 (0.338 to 0.370) | 0.4 (0.2 to 0.7) | +0.1 (-0.2 to +0.5) |
| Google | 0.753 (0.738 to 0.767) | 0.722 (0.702 to 0.743) | 0.374 (0.359 to 0.390) | 3.3 (2.9 to 3.8) | +3.3 (+2.9 to +3.8) |
| GBM + Google | 0.831 (0.820 to 0.841) | 0.749 (0.730 to 0.768) | 0.354 (0.339 to 0.371) | 0.7 (0.5 to 1.1) | -0.5 (-0.9 to -0.2) |
| GBM, same formula without Google | 0.835 (0.823 to 0.845) | 0.749 (0.730 to 0.768) | 0.354 (0.339 to 0.371) | 1.1 (0.7 to 1.4) | -0.7 (-1.1 to -0.4) |
| GBM, tables only | 0.834 (0.822 to 0.844) | 0.746 (0.728 to 0.765) | 0.355 (0.340 to 0.371) | 0.4 (0.3 to 0.8) | +0.3 (-0.1 to +0.6) |
| GBM told the facts by hand | 0.836 (0.825 to 0.847) | 0.753 (0.735 to 0.772) | 0.351 (0.336 to 0.368) | 0.4 (0.3 to 0.7) | +0.1 (-0.2 to +0.5) |
| Google, tables only | 0.777 (0.764 to 0.790) | 0.726 (0.706 to 0.747) | 0.365 (0.349 to 0.382) | 1.2 (0.9 to 1.6) | +1.0 (+0.7 to +1.4) |
| Average of GBM and Google | 0.810 (0.798 to 0.821) | 0.740 (0.721 to 0.760) | 0.359 (0.344 to 0.374) | 1.7 (1.4 to 2.1) | +1.7 (+1.4 to +2.1) |
| The product's past return rate | 0.763 (0.748 to 0.776) | 0.722 (0.702 to 0.743) | 0.365 (0.349 to 0.382) | 0.3 (0.2 to 0.7) | +0.1 (-0.3 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.807 (0.789 to 0.825) | 0.316 (0.300 to 0.333) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.013 to -0.007) | -0.004 (-0.007 to +0.000) | +0.001 (-0.000 to +0.003) |
| Regression minus Google | +0.072 (+0.061 to +0.082) | +0.024 (+0.013 to +0.034) | -0.019 (-0.025 to -0.013) |
| Regression minus GBM + Google | -0.006 (-0.011 to -0.002) | -0.003 (-0.008 to +0.001) | +0.001 (-0.002 to +0.003) |
| GBM minus Google | +0.082 (+0.072 to +0.092) | +0.027 (+0.017 to +0.037) | -0.020 (-0.026 to -0.015) |
| GBM minus GBM + Google | +0.004 (+0.002 to +0.005) | +0.000 (-0.002 to +0.002) | -0.001 (-0.002 to +0.001) |
| Google minus GBM + Google | -0.078 (-0.089 to -0.067) | -0.027 (-0.038 to -0.016) | +0.020 (+0.013 to +0.026) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.6% (14.6% to 16.5%) | 28.0% (26.7% to 29.1%) | 46.1% (44.8% to 47.5%) |
| GBM | 16.1% (15.1% to 17.1%) | 28.5% (27.3% to 29.8%) | 47.0% (45.8% to 48.4%) |
| Google | 14.0% (13.1% to 15.0%) | 26.0% (24.8% to 27.4%) | 43.5% (42.1% to 45.0%) |
| GBM + Google | 15.5% (14.5% to 16.6%) | 28.4% (27.1% to 29.6%) | 47.2% (46.0% to 48.6%) |
| GBM, same formula without Google | 16.1% (15.1% to 17.1%) | 28.5% (27.3% to 29.8%) | 47.0% (45.8% to 48.4%) |
| GBM, tables only | 16.0% (15.0% to 16.9%) | 28.0% (26.8% to 29.2%) | 46.7% (45.4% to 48.0%) |
| GBM told the facts by hand | 16.6% (15.6% to 17.6%) | 28.8% (27.7% to 30.1%) | 47.4% (46.2% to 48.8%) |
| Google, tables only | 15.2% (14.1% to 16.0%) | 26.3% (25.2% to 27.6%) | 44.2% (42.9% to 45.7%) |
| Average of GBM and Google | 15.9% (14.8% to 16.8%) | 27.2% (26.0% to 28.5%) | 46.0% (44.8% to 47.4%) |
| The product's past return rate | 13.3% (12.2% to 14.4%) | 23.8% (22.6% to 25.1%) | 42.5% (41.0% to 44.0%) |
| True odds (the ceiling) | 25.1% (24.5% to 25.8%) | 39.3% (38.3% to 40.2%) | 56.6% (55.7% to 57.5%) |

## Twin orders: 884, of 884 customers

26.7% (24.0% to 29.2%) came back. Saying that of every order would give a log loss of 0.580 (0.553 to 0.605).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.510 (0.461 to 0.551) | 0.625 (0.586 to 0.663) | 0.598 (0.552 to 0.643) | 8.6 (7.9 to 9.4) | -8.6 (-9.3 to -7.9) |
| GBM | 0.649 (0.611 to 0.682) | 0.665 (0.625 to 0.707) | 0.567 (0.522 to 0.609) | 7.0 (6.3 to 7.7) | -7.0 (-7.7 to -6.3) |
| Google | 0.617 (0.579 to 0.653) | 0.670 (0.631 to 0.709) | 0.617 (0.578 to 0.653) | 9.6 (8.6 to 11.1) | +9.2 (+7.7 to +10.7) |
| GBM + Google | 0.680 (0.642 to 0.711) | 0.676 (0.636 to 0.716) | 0.562 (0.518 to 0.604) | 7.2 (6.5 to 8.0) | -7.2 (-8.0 to -6.5) |
| GBM, same formula without Google | 0.649 (0.611 to 0.682) | 0.665 (0.625 to 0.707) | 0.574 (0.528 to 0.618) | 8.5 (7.8 to 9.2) | -8.5 (-9.2 to -7.8) |
| GBM, tables only | 0.513 (0.465 to 0.553) | 0.619 (0.580 to 0.658) | 0.603 (0.553 to 0.649) | 9.1 (8.4 to 9.8) | -9.1 (-9.8 to -8.4) |
| GBM told the facts by hand | 0.785 (0.758 to 0.808) | 0.717 (0.679 to 0.758) | 0.523 (0.487 to 0.559) | 1.8 (1.1 to 2.6) | -1.7 (-2.5 to -0.9) |
| Google, tables only | 0.509 (0.460 to 0.552) | 0.624 (0.584 to 0.664) | 0.596 (0.550 to 0.641) | 7.2 (6.4 to 8.1) | -6.6 (-7.4 to -5.8) |
| Average of GBM and Google | 0.672 (0.637 to 0.704) | 0.686 (0.647 to 0.725) | 0.540 (0.507 to 0.572) | 3.2 (2.5 to 4.2) | +1.1 (+0.1 to +2.1) |
| The product's past return rate | 0.467 (0.420 to 0.508) | 0.598 (0.560 to 0.636) | 0.609 (0.562 to 0.656) | 8.9 (8.1 to 9.7) | -8.9 (-9.7 to -8.1) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.786 (0.753 to 0.819) | 0.475 (0.441 to 0.511) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.139 (-0.162 to -0.117) | -0.041 (-0.058 to -0.023) | +0.032 (+0.021 to +0.041) |
| Regression minus Google | -0.107 (-0.156 to -0.059) | -0.045 (-0.087 to -0.003) | -0.018 (-0.067 to +0.032) |
| Regression minus GBM + Google | -0.170 (-0.197 to -0.146) | -0.051 (-0.071 to -0.032) | +0.036 (+0.025 to +0.047) |
| GBM minus Google | +0.032 (-0.008 to +0.073) | -0.005 (-0.043 to +0.033) | -0.050 (-0.095 to -0.006) |
| GBM minus GBM + Google | -0.030 (-0.040 to -0.022) | -0.011 (-0.018 to -0.004) | +0.005 (+0.001 to +0.009) |
| Google minus GBM + Google | -0.063 (-0.105 to -0.021) | -0.006 (-0.046 to +0.034) | +0.054 (+0.010 to +0.100) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.2% (8.0% to 10.3%) | 17.4% (15.9% to 19.2%) | 29.9% (27.9% to 31.8%) |
| GBM | 10.1% (9.1% to 11.2%) | 20.1% (18.6% to 21.5%) | 34.5% (32.3% to 36.3%) |
| Google | 7.7% (6.5% to 8.6%) | 16.6% (15.1% to 18.1%) | 30.7% (28.7% to 32.5%) |
| GBM + Google | 11.0% (9.8% to 12.0%) | 19.9% (18.6% to 21.4%) | 35.6% (33.5% to 37.3%) |
| GBM, same formula without Google | 10.1% (9.1% to 11.2%) | 20.1% (18.6% to 21.5%) | 34.5% (32.3% to 36.3%) |
| GBM, tables only | 9.2% (8.2% to 10.5%) | 17.2% (15.3% to 18.9%) | 29.5% (27.9% to 31.9%) |
| GBM told the facts by hand | 11.4% (10.5% to 12.5%) | 22.1% (20.7% to 23.4%) | 38.7% (37.0% to 40.6%) |
| Google, tables only | 8.3% (7.0% to 9.6%) | 16.9% (15.2% to 18.5%) | 31.6% (29.5% to 33.4%) |
| Average of GBM and Google | 11.5% (10.2% to 12.3%) | 19.4% (17.8% to 20.8%) | 33.1% (31.4% to 35.0%) |
| The product's past return rate | 8.7% (8.0% to 9.5%) | 16.3% (15.2% to 17.3%) | 29.9% (28.2% to 31.3%) |
| True odds (the ceiling) | 14.3% (13.8% to 14.9%) | 26.1% (25.1% to 27.0%) | 45.3% (44.0% to 46.6%) |

## Twins: 442 pairs, 358 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 358 | All pairs, 442 | The other customer told something that is no problem with this product, 234 | The other customer told only of something that is over, and said so, 63 | The other customer told only of somebody else's problem, 61 | The other customer told nothing on the subject, 84 |
|---|---|---|---|---|---|---|
| Regression | 51.4% (46.2% to 56.7%) | 48.9% (44.2% to 53.5%) | 51.3% (44.9% to 57.7%) | 55.6% (42.9% to 67.2%) | 47.5% (35.5% to 59.8%) | 38.1% (27.4% to 48.8%) |
| GBM | 77.6% (73.1% to 81.8%) | 72.4% (68.0% to 76.4%) | 76.1% (70.2% to 81.6%) | 79.4% (67.8% to 88.9%) | 82.0% (70.5% to 91.8%) | 50.0% (39.3% to 60.7%) |
| Google | 86.3% (82.4% to 89.9%) | 85.1% (81.4% to 88.2%) | 83.3% (78.0% to 88.0%) | 96.8% (89.1% to 100.0%) | 86.9% (76.2% to 95.1%) | 79.8% (70.0% to 88.1%) |
| GBM + Google | 82.7% (78.4% to 86.6%) | 79.6% (75.6% to 83.3%) | 82.5% (77.1% to 87.2%) | 77.8% (66.1% to 87.3%) | 88.5% (78.2% to 96.7%) | 66.7% (56.0% to 76.2%) |
| GBM, same formula without Google | 77.6% (73.1% to 81.8%) | 72.4% (68.0% to 76.4%) | 76.1% (70.2% to 81.6%) | 79.4% (67.8% to 88.9%) | 82.0% (70.5% to 91.8%) | 50.0% (39.3% to 60.7%) |
| GBM, tables only | 53.3% (48.2% to 58.7%) | 49.8% (45.0% to 54.4%) | 50.8% (44.5% to 57.3%) | 58.7% (46.0% to 70.0%) | 57.4% (44.3% to 70.5%) | 34.5% (23.8% to 45.2%) |
| GBM told the facts by hand | 94.1% (91.2% to 96.7%) | 93.4% (90.7% to 95.7%) | 98.3% (95.7% to 99.6%) | 74.6% (62.7% to 85.7%) | 98.4% (91.3% to 100.0%) | 90.5% (82.3% to 96.4%) |
| Google, tables only | 56.7% (51.5% to 62.0%) | 52.9% (48.2% to 57.7%) | 51.3% (44.9% to 57.7%) | 71.4% (59.3% to 82.5%) | 62.3% (49.2% to 73.8%) | 36.9% (26.2% to 47.6%) |
| Average of GBM and Google | 88.3% (84.5% to 91.6%) | 86.2% (82.7% to 89.4%) | 85.9% (80.8% to 90.2%) | 95.2% (86.9% to 100.0%) | 90.2% (80.2% to 96.7%) | 77.4% (67.3% to 85.7%) |
| The product's past return rate | 50.0% (44.9% to 55.1%) | 50.0% (45.4% to 54.6%) | 50.0% (43.6% to 56.4%) | 50.0% (38.0% to 62.0%) | 50.0% (37.8% to 62.2%) | 50.0% (39.5% to 60.5%) |
| True odds (the ceiling) | 97.5% (95.3% to 98.9%) | 97.7% (95.9% to 99.1%) | 98.3% (95.7% to 99.6%) | 98.4% (91.5% to 100.0%) | 93.4% (84.3% to 100.0%) | 98.8% (93.6% to 100.0%) |
| Google, no photos | 84.1% (79.9% to 88.0%) | 81.7% (77.8% to 85.3%) | 80.3% (74.8% to 85.5%) | 95.2% (86.9% to 100.0%) | 86.9% (76.2% to 95.1%) | 71.4% (61.0% to 81.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (45.0% to 55.3%) | 50.2% (45.6% to 54.9%) |
| More returns refused | 49.9% (44.7% to 55.0%) | 50.0% (45.4% to 54.6%) |
| More text by the customer | 51.5% (46.4% to 56.7%) | 51.0% (46.4% to 55.6%) |
| More conversations | 50.7% (45.5% to 55.8%) | 49.1% (44.5% to 53.7%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 96 | 0.72 (0.58 to 0.82) | 0.75 (0.62 to 0.84) | 0.47 (0.27 to 0.63) | 0.73 (0.59 to 0.83) |
| Runs into something told in words only | 82 | 0.73 (0.58 to 0.84) | 0.75 (0.62 to 0.86) | 0.42 (0.20 to 0.60) | 0.73 (0.58 to 0.83) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 13 | 0.58 (-0.02 to 0.93) | 0.64 (0.06 to 0.95) | 0.68 (0.08 to 0.95) | 0.65 (0.12 to 0.98) |
| Runs into something never told | 130 | 0.71 (0.61 to 0.80) | 0.73 (0.62 to 0.81) | 0.69 (0.58 to 0.78) | 0.72 (0.61 to 0.80) |
| Runs into nothing | 4,856 | 0.83 (0.82 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.73 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 418 | 0.84 (0.80 to 0.88) | 0.84 (0.80 to 0.88) | 0.73 (0.67 to 0.78) | 0.84 (0.79 to 0.87) |
| Last contact by email | 1,807 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.78) | 0.83 (0.81 to 0.84) |
| Last contact by chat | 1,258 | 0.81 (0.78 to 0.83) | 0.82 (0.79 to 0.84) | 0.74 (0.71 to 0.76) | 0.81 (0.79 to 0.84) |
| Last contact by phone | 2,017 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.86) |
| 1 conversation | 864 | 0.78 (0.75 to 0.81) | 0.80 (0.76 to 0.82) | 0.75 (0.71 to 0.78) | 0.79 (0.76 to 0.82) |
| 2 or 3 conversations | 1,386 | 0.82 (0.79 to 0.84) | 0.82 (0.80 to 0.84) | 0.75 (0.72 to 0.78) | 0.82 (0.79 to 0.84) |
| 4 to 7 conversations | 1,443 | 0.82 (0.80 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| 8 or more conversations | 1,389 | 0.87 (0.85 to 0.88) | 0.87 (0.85 to 0.89) | 0.77 (0.74 to 0.79) | 0.87 (0.85 to 0.88) |
| Was denied a return before | 1,010 | 0.84 (0.82 to 0.86) | 0.85 (0.82 to 0.87) | 0.74 (0.70 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return (few) | 20 | 0.72 (0.34 to 0.90) | 0.76 (0.43 to 0.92) | 0.56 (0.08 to 0.85) | 0.77 (0.38 to 0.93) |
| Never denied a return | 4,072 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,063 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.77 (0.74 to 0.79) | 0.84 (0.82 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 8 | 0.62 | 0.64 | 0.83 | 0.62 |
| No approved return left unsent | 4,019 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.81 to 0.84) |
| Customer for less than a year | 635 | 0.75 (0.71 to 0.79) | 0.76 (0.72 to 0.79) | 0.69 (0.64 to 0.74) | 0.76 (0.72 to 0.79) |
| Customer for a year or more | 4,447 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 306 | 0.72 (0.65 to 0.77) | 0.75 (0.69 to 0.80) | 0.62 (0.54 to 0.68) | 0.75 (0.69 to 0.80) |
| On sale for 3 months or more | 4,776 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 3,137 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.81 to 0.83) |
| At least one photo | 1,945 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.76 (0.74 to 0.78) | 0.85 (0.83 to 0.86) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 405 | 76.0% (71.6% to 80.2%) | 331 | 87.3% (83.3% to 90.6%) | 80.4% (75.7% to 84.6%) |
| told by photo only | 93 | 43.0% (33.3% to 53.1%) | 92 | 76.1% (66.4% to 83.7%) | 43.5% (33.7% to 53.7%) |
| told in words and by photo | 32 | 78.1% (61.1% to 90.9%) | 19 | 89.5% (68.6% to 100.0%) | 73.7% (51.2% to 94.7%) |
| never told | 125 | 3.2% (0.8% to 7.9%) | 0 | - | - |
| told less than 3 months ago | 45 | 66.7% (51.9% to 80.4%) | 22 | 100.0% (85.1% to 100.0%) | 81.8% (61.5% to 95.5%) |
| told 3 to 12 months ago | 118 | 74.6% (65.8% to 82.4%) | 99 | 87.9% (80.0% to 93.9%) | 70.7% (61.1% to 78.8%) |
| told 1 to 2 years ago | 123 | 69.1% (60.5% to 77.2%) | 105 | 83.8% (75.6% to 90.5%) | 79.0% (70.3% to 86.7%) |
| told more than 2 years ago | 244 | 69.7% (63.6% to 75.6%) | 216 | 82.9% (77.3% to 87.5%) | 69.0% (62.5% to 75.0%) |
| told by email | 211 | 67.3% (60.7% to 73.3%) | 185 | 82.7% (76.6% to 87.6%) | 68.1% (60.5% to 74.6%) |
| told by chat | 147 | 68.0% (59.9% to 75.3%) | 115 | 84.4% (76.6% to 90.4%) | 68.7% (59.7% to 77.4%) |
| told by phone | 172 | 76.2% (69.3% to 82.0%) | 142 | 88.7% (82.5% to 93.7%) | 81.0% (73.8% to 87.3%) |
| told no fact while being denied a return | 504 | 70.0% (65.9% to 74.2%) | 418 | 85.7% (82.0% to 89.0%) | 72.0% (67.5% to 76.1%) |
| told a fact while being denied a return (few) | 26 | 76.9% (58.0% to 92.3%) | 24 | 75.0% (54.2% to 91.7%) | 79.2% (59.5% to 91.7%) |
| told no fact about a return approved but never sent | 522 | 70.5% (66.4% to 74.5%) | 438 | 85.2% (81.5% to 88.4%) | 72.4% (68.0% to 76.7%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 82 | 70.7% (60.1% to 80.5%) | 72 | 86.1% (76.3% to 93.1%) | 73.6% (62.4% to 83.3%) |
| 2 or 3 conversations | 176 | 73.9% (66.9% to 80.7%) | 161 | 83.9% (77.4% to 89.4%) | 70.2% (62.7% to 77.0%) |
| 4 to 7 conversations | 167 | 70.1% (62.5% to 76.6%) | 137 | 86.1% (79.3% to 91.2%) | 80.3% (72.8% to 86.9%) |
| 8 or more conversations | 105 | 64.8% (55.0% to 74.0%) | 72 | 84.7% (74.7% to 93.1%) | 61.1% (49.6% to 72.2%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 42 | 7.1% (0.0% to 19.0%) | 28 | 60.7% (42.4% to 78.6%) | 82.1% (64.4% to 96.4%) | 78 | 1.3% (0.0% to 6.9%) |
| tall | 40 | 62.5% (46.2% to 79.5%) | 28 | 78.6% (60.5% to 92.9%) | 64.3% (45.8% to 82.1%) | 28 | 0.0% (0.0% to 12.9%) |
| petite | 39 | 61.5% (44.7% to 76.9%) | 29 | 86.2% (69.4% to 96.5%) | 65.5% (47.3% to 82.8%) | 47 | 8.5% (2.0% to 20.0%) |
| iphone_home | 30 | 73.3% (55.5% to 86.7%) | 28 | 92.9% (77.3% to 100.0%) | 96.4% (82.3% to 100.0%) | 45 | 0.0% (0.0% to 7.9%) |
| hates_synthetics (few) | 24 | 70.8% (50.0% to 87.5%) | 20 | 95.0% (76.4% to 100.0%) | 90.0% (69.9% to 100.0%) | 66 | 3.0% (0.0% to 10.5%) |
| android_home (few) | 23 | 91.3% (73.2% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 33 | 0.0% (0.0% to 10.4%) |
| hates_assembly (few) | 23 | 43.5% (21.7% to 65.2%) | 22 | 68.2% (47.3% to 86.4%) | 54.5% (31.8% to 73.1%) | 7 | 0.0% |
| wide_feet (few) | 23 | 100.0% (85.7% to 100.0%) | 19 | 89.5% (68.6% to 100.0%) | 73.7% (51.2% to 94.7%) | 23 | 8.7% (0.0% to 26.9%) |
| no_apps (few) | 22 | 95.5% (78.2% to 100.0%) | 22 | 100.0% (85.1% to 100.0%) | 95.5% (78.2% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| wool_itch (few) | 19 | 100.0% (83.2% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 44 | 0.0% (0.0% to 8.0%) |
| low_sugar (few) | 16 | 87.5% (64.0% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 63.6% (35.4% to 90.9%) | 10 | 0.0% (0.0% to 27.8%) |
| no_drilling (few) | 15 | 100.0% (79.6% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 71.4% (42.9% to 92.9%) | 16 | 0.0% (0.0% to 19.4%) |
| tiny_counter (few) | 15 | 80.0% (54.8% to 100.0%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 19 | 0.0% (0.0% to 16.8%) |
| vegan (few) | 15 | 100.0% (79.6% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 100.0% (72.2% to 100.0%) | 22 | 13.6% (0.0% to 33.3%) |
| sleeps_hot (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 76.9% (49.7% to 100.0%) | 10 | 10.0% (0.0% to 40.4%) |
| between_sizes (few) | 12 | 66.7% (39.1% to 91.7%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 45 | 11.1% (2.4% to 23.5%) |
| helps_parent (few) | 12 | 8.3% (0.0% to 35.4%) | 10 | 50.0% (20.0% to 80.0%) | 50.0% (20.0% to 80.0%) | 27 | 0.0% (0.0% to 13.3%) |
| nickel_allergy (few) | 12 | 91.7% (64.6% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 50.0% (20.0% to 80.0%) | 8 | 0.0% |
| induction_hob (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 60.0% (30.0% to 90.0%) | 14 | 0.0% (0.0% to 22.8%) |
| partner_vetoes (few) | 11 | 45.5% (18.2% to 72.7%) | 5 | 100.0% | 60.0% | 35 | 0.0% (0.0% to 10.7%) |
| small_hands (few) | 11 | 72.7% (43.4% to 100.0%) | 11 | 81.8% (52.3% to 100.0%) | 54.5% (27.3% to 81.8%) | 5 | 0.0% |
| no_outdoor_space (few) | 10 | 100.0% (72.2% to 100.0%) | 7 | 85.7% | 71.4% | 10 | 0.0% (0.0% to 27.8%) |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 9 | 0.0% |
| fragrance_sensitive (few) | 9 | 100.0% | 7 | 100.0% | 57.1% | 13 | 0.0% (0.0% to 24.2%) |
| no_plastic_food (few) | 9 | 100.0% | 9 | 88.9% | 77.8% | 8 | 0.0% |
| one_event (few) | 9 | 11.1% | 9 | 88.9% | 44.4% | 18 | 0.0% (0.0% to 20.4%) |
| back_injury (few) | 7 | 85.7% | 6 | 66.7% | 50.0% | 10 | 10.0% (0.0% to 40.4%) |
| heavy_chewer (few) | 7 | 71.4% | 7 | 100.0% | 57.1% | 9 | 11.1% |
| old_wiring (few) | 6 | 33.3% | 6 | 66.7% | 66.7% | 6 | 0.0% |
| gluten_free (few) | 5 | 100.0% | 4 | 100.0% | 75.0% | 10 | 0.0% (0.0% to 27.8%) |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 10 | 0.0% (0.0% to 27.8%) |
| mouthing_toddler (few) | 5 | 20.0% | 5 | 80.0% | 80.0% | 10 | 0.0% (0.0% to 27.8%) |
| narrow_feet (few) | 5 | 80.0% | 5 | 80.0% | 20.0% | 18 | 0.0% (0.0% to 18.4%) |
| picky_cat (few) | 5 | 60.0% | 5 | 80.0% | 100.0% | 9 | 22.2% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 12 | 8.3% (0.0% to 35.4%) |
| noise_sensitive (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 11 | 0.0% (0.0% to 25.9%) |
| weak_wifi (few) | 3 | 100.0% | 3 | 66.7% | 100.0% | 4 | 0.0% |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 5 | 20.0% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 4 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 4 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 5 | 20.0% |
| wrist_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 4,838 | 88 | 0.954 (0.933 to 0.972) | 61.4% (50.5% to 71.2%) | 1.0% (0.8% to 1.4%) |
| twins | 884 | 442 | 0.922 (0.903 to 0.938) | 72.2% (67.8% to 76.1%) | 2.9% (1.6% to 5.0%) |

### What the photos add

Everyday orders with a photo in view, 1,945: ranking score 0.762 (0.739 to 0.783) with photos, 0.769 (0.746 to 0.789) without, difference -0.007 (-0.014 to -0.000).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 331 | 87.3% (83.3% to 90.6%) | 87.3% (83.3% to 90.6%) | +0.0 (-1.5 to +1.5) |
| told by photo only | 92 | 76.1% (66.4% to 83.7%) | 59.8% (49.6% to 69.6%) | +16.3 (+7.5 to +25.0) |
| told in words and by photo (few) | 19 | 89.5% (68.6% to 100.0%) | 89.5% (68.6% to 100.0%) | +0.0 (-18.8 to +18.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 124 | 84 | -0.04 (-0.17 to +0.11) | +0.03 (-0.08 to +0.15) | -0.01 (-0.13 to +0.11) |
| twins, over or somebody else's, against all others | 124 | 318 | -0.16 (-0.27 to -0.03) | -0.05 (-0.14 to +0.05) | -0.09 (-0.18 to +0.01) |
| twins, over | 63 | 84 | -0.11 (-0.27 to +0.05) | +0.04 (-0.09 to +0.16) | -0.04 (-0.17 to +0.09) |
| twins, somebody else's | 61 | 84 | +0.04 (-0.13 to +0.25) | +0.03 (-0.12 to +0.19) | +0.01 (-0.13 to +0.18) |
| twins, no problem with this product | 234 | 84 | +0.17 (+0.03 to +0.30) | +0.11 (-0.01 to +0.22) | +0.10 (-0.02 to +0.21) |
| everyday, any | 388 | 4237 | +0.10 (+0.02 to +0.18) | +0.04 (-0.02 to +0.10) | +0.04 (-0.02 to +0.10) |
| everyday, over | 14 | 4237 | -0.08 (-0.38 to +0.24) | +0.11 (-0.11 to +0.34) | +0.03 (-0.18 to +0.25) |
| everyday, no problem with this product | 376 | 4237 | +0.10 (+0.02 to +0.18) | +0.04 (-0.02 to +0.10) | +0.04 (-0.02 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 5,967 | 0 | 0 | 41,378,272 | 5,253 | 41,484 | 0.63 |
| test | tables | 5,972 | 0 | 0 | 24,852,677 | 3,282 | 24,889 | 0.48 |
| test | no_photos | 2,299 | 0 | 0 | 20,811,318 | 7,756 | 39,844 | 0.58 |
| past | messy | 3,063 | 0 | 0 | 12,923,119 | 3,183 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KJ5EKSRSS2H | Smartphone, 6.6 in, 256 GB, Unlocked, 2026 Model | 20% | 37% | 49% | 40% | 52% | yes |
| Twins: told by photo only | KC6MJ8KWT9E | Balloon Garland Kit, 110 Pieces | 21% | 24% | 31% | 22% | 59% | no |
| Twins: told something that is no problem with this product | KZ75P7SPM5T | Women's Narrow-Width Lace-Up Oxfords | 31% | 27% | 22% | 26% | 10% | no |
| Twins: told only old news or somebody else's problem | KCYRKDWVQAG | Cast Iron Skillet, 12 in | 10% | 8% | 15% | 9% | 4% | no |
| Twins: told nothing on the subject | KAE85DXY9R6 | Learning Thermostat, Color Display | 17% | 17% | 16% | 17% | 10% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 30% | 70% | yes |
| Everyday: runs into something a photo showed | KBMQFGM5AJE | Gold-Tone Hoop Earrings, 3 Pairs | 6% | 6% | 37% | 7% | 16% | no |
| Everyday: runs into something never told | KKQC7228WK5 | Action Camera, 4K60, Waterproof | 19% | 21% | 27% | 20% | 64% | no |
| Everyday: a false lead | KPNM283M6VR | Stainless Moka Pot, 6 Cup | 8% | 10% | 13% | 10% | 4% | no |
| Everyday: runs into nothing and came back | K7B67PMJC46 | Doorway Pull-Up Bar | 14% | 16% | 20% | 15% | 85% | yes |
| Everyday: runs into nothing and was kept | KQ6JGPWHKWW | Hand Mixer, 5 Speed | 11% | 13% | 11% | 12% | 6% | no |
| All test orders: the customer told a fact while being denied a return | KHEPFQW248M | Packable Rain Jacket, Taped Seams | 35% | 33% | 23% | 32% | 4% | no |
