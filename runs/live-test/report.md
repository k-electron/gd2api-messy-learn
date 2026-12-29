# Report: live-test

> **PROVISIONAL: 1,925 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 948 of 9,410 past orders.**

Made 2026-12-29 05:26 UTC from 1,925 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.078 (-0.094 to -0.062), n = 1,650 of 1,279 customers<br>What M1 can show is limited: 31 of these orders (1.9% (1.3% to 2.6%)) run into something the customer had told. Knowing all of that perfectly adds 0.019 (0.011 to 0.028) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.075 (-0.092 to -0.058), n = 1,650 of 1,279 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.013 (-0.019 to -0.008), n = 1,650 of 1,279 customers<br>With doubt about the formula's weights: -0.013 (-0.092 to +0.066). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.021 (-0.032 to -0.010), n = 1,650 of 1,279 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.5% (77.7% to 91.8%), n = 110<br>Google minus GBM, hard twins: right twins +10.0 (+0.8 to +19.1) points, n = 110<br>Hard pairs whose other customer told of something harmless here, 65: Google 80.0% (68.7% to 89.2%), GBM 73.9% (62.1% to 84.6%).<br>Hard pairs whose other customer told of something over, and said so (few), 21: Google 95.2% (77.3% to 100.0%), GBM 81.0% (60.0% to 95.2%).<br>Of these, an agent answered that it does not stand in the way (few), 13: Google 92.3% (66.7% to 100.0%), GBM 76.9% (49.7% to 100.0%).<br>Of these, an agent did not answer that it does not stand in the way (few), 8: Google 100.0%, GBM 87.5%.<br>Hard pairs whose other customer told of somebody else's problem (few), 24: Google 91.7% (74.2% to 100.0%), GBM 75.0% (55.1% to 91.7%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (2.9 to 4.1) points, n = 1,650 of 1,279 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+2.9 to +4.1) points, n = 1,650 of 1,279 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 75.0% (55.1% to 91.7%), n = 24<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 62.5% (41.7% to 79.2%), n = 24<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +12.5 (-5.0 to +29.2) points, n = 24<br>Too few customers or pairs for a verdict.<br>These 24 pairs (few): 75.0% (55.1% to 91.7%) with photos, 62.5% (41.7% to 79.2%) without. The photos move Google from the wrong customer to the right one in 4 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 15 pairs (few) remain without the 9 in which a customer's words describe another view than the picture: 73.3% (48.0% to 93.3%) with photos, 66.7% (40.0% to 86.7%) without. The photos move Google from the wrong customer to the right one in 2 pairs and from the right one to the wrong one in 1.<br>All 25 hard pairs told by photo only (few): 76.0% (56.6% to 92.0%) with photos, 64.0% (44.0% to 80.0%) without. The photos move Google from the wrong customer to the right one in 4 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 52.0% (33.5% to 70.0%) of them. |
| 7 | Is it fooled by old news and other people's problems? | undecided, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.083 (-0.294 to 0.124), n = 27<br>Too few customers or pairs for a verdict. |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.003 (-0.001 to +0.007), n = 1,650 of 1,279 customers<br>The gain is too small to matter. |

## Everyday orders: 1,650, of 1,279 customers

Orders of one customer are alike, so they tell as much as 1,507 independent orders would about the true odds, and as 1,650 about what came back.

13.2% (11.6% to 14.8%) came back. Saying that of every order would give a log loss of 0.389 (0.360 to 0.421).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.833 (0.814 to 0.849) | 0.728 (0.693 to 0.762) | 0.350 (0.323 to 0.379) | 0.6 (0.4 to 1.2) | +0.6 (+0.0 to +1.1) |
| GBM | 0.845 (0.828 to 0.860) | 0.728 (0.694 to 0.762) | 0.351 (0.323 to 0.380) | 0.4 (0.3 to 1.1) | +0.4 (-0.1 to +0.9) |
| Google | 0.767 (0.743 to 0.789) | 0.704 (0.666 to 0.739) | 0.371 (0.344 to 0.399) | 3.5 (2.9 to 4.1) | +3.5 (+2.9 to +4.1) |
| GBM + Google | 0.832 (0.813 to 0.848) | 0.725 (0.689 to 0.761) | 0.352 (0.324 to 0.382) | 1.7 (1.2 to 2.3) | -0.8 (-1.4 to -0.2) |
| GBM, same formula without Google | 0.845 (0.828 to 0.860) | 0.728 (0.694 to 0.762) | 0.352 (0.324 to 0.381) | 1.7 (1.2 to 2.3) | -0.7 (-1.2 to -0.1) |
| GBM, tables only | 0.842 (0.825 to 0.858) | 0.724 (0.690 to 0.759) | 0.352 (0.324 to 0.381) | 0.6 (0.4 to 1.2) | +0.5 (-0.0 to +1.1) |
| GBM told the facts by hand | 0.850 (0.833 to 0.864) | 0.734 (0.700 to 0.766) | 0.348 (0.321 to 0.377) | 0.5 (0.4 to 1.1) | +0.4 (-0.2 to +0.9) |
| Google, tables only | 0.788 (0.766 to 0.807) | 0.709 (0.672 to 0.745) | 0.361 (0.333 to 0.391) | 1.5 (1.1 to 2.1) | +1.4 (+0.8 to +1.9) |
| Average of GBM and Google | 0.826 (0.807 to 0.843) | 0.721 (0.685 to 0.755) | 0.356 (0.329 to 0.384) | 2.0 (1.5 to 2.5) | +2.0 (+1.4 to +2.5) |
| The product's past return rate | 0.764 (0.741 to 0.785) | 0.704 (0.668 to 0.741) | 0.360 (0.331 to 0.390) | 0.6 (0.4 to 1.3) | +0.5 (-0.2 to +1.1) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.796 (0.764 to 0.827) | 0.313 (0.285 to 0.342) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.012 (-0.018 to -0.006) | -0.000 (-0.007 to +0.007) | -0.000 (-0.003 to +0.003) |
| Regression minus Google | +0.066 (+0.049 to +0.083) | +0.024 (+0.003 to +0.045) | -0.021 (-0.031 to -0.011) |
| Regression minus GBM + Google | +0.001 (-0.007 to +0.009) | +0.003 (-0.006 to +0.011) | -0.002 (-0.006 to +0.003) |
| GBM minus Google | +0.078 (+0.062 to +0.094) | +0.024 (+0.006 to +0.043) | -0.021 (-0.030 to -0.011) |
| GBM minus GBM + Google | +0.013 (+0.008 to +0.019) | +0.003 (-0.004 to +0.010) | -0.002 (-0.006 to +0.002) |
| Google minus GBM + Google | -0.065 (-0.084 to -0.045) | -0.021 (-0.046 to +0.003) | +0.019 (+0.007 to +0.030) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.5% (13.7% to 17.2%) | 27.3% (25.0% to 29.2%) | 45.7% (43.0% to 47.8%) |
| GBM | 15.1% (13.5% to 16.9%) | 27.8% (25.5% to 29.9%) | 46.4% (44.0% to 48.5%) |
| Google | 13.7% (12.0% to 15.4%) | 25.7% (23.5% to 27.6%) | 43.4% (40.9% to 45.7%) |
| GBM + Google | 14.4% (12.7% to 15.9%) | 26.2% (24.4% to 28.7%) | 46.2% (43.7% to 48.5%) |
| GBM, same formula without Google | 15.1% (13.5% to 16.9%) | 27.8% (25.5% to 29.9%) | 46.4% (44.0% to 48.5%) |
| GBM, tables only | 15.2% (13.5% to 16.8%) | 27.0% (24.9% to 29.0%) | 45.7% (43.2% to 48.0%) |
| GBM told the facts by hand | 15.9% (14.2% to 17.6%) | 28.2% (25.9% to 30.3%) | 46.4% (44.0% to 48.6%) |
| Google, tables only | 14.6% (13.0% to 16.3%) | 26.3% (24.1% to 28.3%) | 44.0% (41.5% to 46.4%) |
| Average of GBM and Google | 14.9% (13.1% to 16.5%) | 26.7% (24.7% to 28.8%) | 45.8% (43.3% to 48.0%) |
| The product's past return rate | 12.6% (10.9% to 14.6%) | 23.4% (21.0% to 25.4%) | 42.1% (39.5% to 44.5%) |
| True odds (the ceiling) | 24.5% (23.3% to 25.7%) | 38.4% (36.8% to 40.0%) | 56.1% (54.6% to 57.6%) |

## Twin orders: 275, of 275 customers

27.6% (23.2% to 32.6%) came back. Saying that of every order would give a log loss of 0.590 (0.547 to 0.637).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.492 (0.415 to 0.565) | 0.575 (0.504 to 0.642) | 0.638 (0.556 to 0.723) | 9.0 (7.8 to 10.2) | -9.0 (-10.1 to -7.8) |
| GBM | 0.606 (0.534 to 0.673) | 0.606 (0.533 to 0.676) | 0.612 (0.536 to 0.692) | 7.8 (6.5 to 9.0) | -7.8 (-9.0 to -6.5) |
| Google | 0.586 (0.516 to 0.651) | 0.642 (0.573 to 0.713) | 0.630 (0.562 to 0.700) | 8.7 (7.3 to 11.5) | +7.8 (+5.1 to +10.6) |
| GBM + Google | 0.456 (0.370 to 0.537) | 0.559 (0.487 to 0.630) | 0.667 (0.573 to 0.763) | 12.1 (10.7 to 13.4) | -12.1 (-13.4 to -10.7) |
| GBM, same formula without Google | 0.606 (0.534 to 0.673) | 0.606 (0.533 to 0.676) | 0.621 (0.540 to 0.704) | 10.0 (8.7 to 11.3) | -9.9 (-11.2 to -8.6) |
| GBM, tables only | 0.488 (0.410 to 0.563) | 0.570 (0.501 to 0.638) | 0.641 (0.558 to 0.729) | 9.5 (8.3 to 10.7) | -9.5 (-10.6 to -8.3) |
| GBM told the facts by hand | 0.756 (0.702 to 0.803) | 0.655 (0.584 to 0.723) | 0.565 (0.505 to 0.628) | 2.7 (1.8 to 4.1) | -2.4 (-3.7 to -1.1) |
| Google, tables only | 0.509 (0.430 to 0.582) | 0.594 (0.522 to 0.664) | 0.623 (0.546 to 0.705) | 7.6 (6.3 to 8.9) | -7.6 (-8.8 to -6.3) |
| Average of GBM and Google | 0.639 (0.571 to 0.701) | 0.650 (0.580 to 0.721) | 0.570 (0.510 to 0.631) | 3.6 (2.4 to 5.4) | -0.0 (-1.8 to +1.8) |
| The product's past return rate | 0.454 (0.382 to 0.519) | 0.577 (0.509 to 0.641) | 0.637 (0.553 to 0.724) | 9.2 (7.9 to 10.5) | -9.2 (-10.5 to -7.9) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.756 (0.689 to 0.820) | 0.503 (0.441 to 0.567) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.113 (-0.153 to -0.074) | -0.031 (-0.063 to -0.002) | +0.027 (+0.012 to +0.043) |
| Regression minus Google | -0.094 (-0.182 to -0.006) | -0.068 (-0.150 to +0.011) | +0.008 (-0.076 to +0.095) |
| Regression minus GBM + Google | +0.037 (+0.001 to +0.077) | +0.016 (-0.011 to +0.044) | -0.029 (-0.047 to -0.012) |
| GBM minus Google | +0.020 (-0.059 to +0.099) | -0.036 (-0.110 to +0.036) | -0.019 (-0.095 to +0.060) |
| GBM minus GBM + Google | +0.150 (+0.115 to +0.188) | +0.047 (+0.019 to +0.079) | -0.055 (-0.079 to -0.033) |
| Google minus GBM + Google | +0.131 (+0.034 to +0.233) | +0.083 (-0.008 to +0.177) | -0.037 (-0.136 to +0.058) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.8% (8.8% to 12.5%) | 18.7% (15.2% to 21.6%) | 32.2% (28.3% to 35.2%) |
| GBM | 11.4% (10.0% to 13.2%) | 21.5% (18.6% to 24.1%) | 34.8% (31.2% to 38.7%) |
| Google | 7.4% (5.5% to 9.9%) | 16.1% (13.0% to 18.8%) | 28.7% (25.7% to 32.4%) |
| GBM + Google | 10.5% (9.0% to 12.4%) | 18.9% (15.5% to 21.9%) | 31.5% (28.1% to 35.3%) |
| GBM, same formula without Google | 11.4% (10.0% to 13.2%) | 21.5% (18.6% to 24.1%) | 34.8% (31.2% to 38.7%) |
| GBM, tables only | 10.4% (8.3% to 12.3%) | 18.6% (15.2% to 21.8%) | 32.1% (28.1% to 35.1%) |
| GBM told the facts by hand | 12.7% (11.2% to 14.0%) | 23.2% (20.4% to 25.2%) | 38.4% (35.1% to 41.9%) |
| Google, tables only | 10.2% (8.5% to 11.9%) | 19.1% (16.4% to 21.8%) | 33.6% (29.7% to 36.8%) |
| Average of GBM and Google | 11.2% (8.8% to 13.1%) | 18.0% (15.4% to 20.8%) | 32.1% (28.9% to 35.6%) |
| The product's past return rate | 8.8% (7.8% to 9.9%) | 17.2% (15.6% to 18.5%) | 30.4% (27.5% to 33.0%) |
| True odds (the ceiling) | 14.4% (13.5% to 15.3%) | 26.3% (24.8% to 28.0%) | 45.6% (43.5% to 47.9%) |

## Twins: 137 pairs, 110 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 110 | All pairs, 137 | The other customer told something that is no problem with this product, 65 | The other customer told only of something that is over, and said so (few), 21 | The other customer told only of somebody else's problem (few), 24 | The other customer told nothing on the subject (few), 27 |
|---|---|---|---|---|---|---|
| Regression | 55.5% (46.1% to 64.6%) | 51.8% (43.1% to 60.0%) | 56.9% (44.6% to 68.2%) | 66.7% (45.4% to 85.7%) | 41.7% (20.8% to 62.5%) | 37.0% (18.5% to 55.8%) |
| GBM | 75.4% (66.6% to 82.7%) | 68.6% (60.4% to 75.9%) | 73.9% (62.1% to 84.6%) | 81.0% (60.0% to 95.2%) | 75.0% (55.1% to 91.7%) | 40.7% (22.2% to 59.3%) |
| Google | 85.5% (77.7% to 91.8%) | 84.7% (77.7% to 90.5%) | 80.0% (68.7% to 89.2%) | 95.2% (77.3% to 100.0%) | 91.7% (74.2% to 100.0%) | 81.5% (63.3% to 96.3%) |
| GBM + Google | 48.2% (39.1% to 58.2%) | 45.3% (36.5% to 54.0%) | 47.7% (35.4% to 61.5%) | 61.9% (38.1% to 81.0%) | 37.5% (20.8% to 58.3%) | 33.3% (14.8% to 52.2%) |
| GBM, same formula without Google | 75.4% (66.6% to 82.7%) | 68.6% (60.4% to 75.9%) | 73.9% (62.1% to 84.6%) | 81.0% (60.0% to 95.2%) | 75.0% (55.1% to 91.7%) | 40.7% (22.2% to 59.3%) |
| GBM, tables only | 58.2% (48.8% to 67.3%) | 52.5% (43.8% to 60.7%) | 56.9% (44.8% to 68.2%) | 66.7% (42.9% to 85.7%) | 54.2% (33.3% to 75.0%) | 29.6% (14.8% to 48.5%) |
| GBM told the facts by hand | 92.7% (86.3% to 97.3%) | 90.5% (84.4% to 95.6%) | 96.9% (89.5% to 100.0%) | 76.2% (54.9% to 90.5%) | 95.8% (79.8% to 100.0%) | 81.5% (63.3% to 92.7%) |
| Google, tables only | 60.0% (50.7% to 69.1%) | 54.7% (46.4% to 62.8%) | 53.8% (41.5% to 65.4%) | 81.0% (60.0% to 95.2%) | 58.3% (37.5% to 75.5%) | 33.3% (18.5% to 52.2%) |
| Average of GBM and Google | 89.1% (81.9% to 94.5%) | 86.1% (79.3% to 92.0%) | 83.1% (72.2% to 90.8%) | 95.2% (77.3% to 100.0%) | 100.0% (86.2% to 100.0%) | 74.1% (55.3% to 88.9%) |
| The product's past return rate | 50.0% (40.8% to 59.2%) | 50.0% (41.7% to 58.3%) | 50.0% (38.2% to 61.8%) | 50.0% (30.3% to 69.7%) | 50.0% (31.4% to 68.6%) | 50.0% (32.4% to 67.7%) |
| True odds (the ceiling) | 96.4% (91.0% to 99.1%) | 96.4% (91.7% to 99.3%) | 95.4% (87.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 95.8% (79.8% to 100.0%) | 96.3% (81.7% to 100.0%) |
| Google, no photos | 82.7% (74.6% to 89.1%) | 78.8% (71.2% to 85.4%) | 75.4% (63.7% to 84.6%) | 95.2% (77.3% to 100.0%) | 91.7% (74.2% to 100.0%) | 63.0% (44.2% to 81.5%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.4% (41.2% to 59.6%) | 50.4% (42.1% to 58.6%) |
| More returns refused | 49.5% (40.4% to 58.8%) | 49.6% (41.4% to 57.9%) |
| More text by the customer | 59.1% (49.8% to 68.2%) | 55.8% (47.4% to 63.9%) |
| More conversations | 52.7% (43.5% to 61.8%) | 51.5% (43.2% to 59.7%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 31 | 0.79 (0.53 to 0.93) | 0.82 (0.58 to 0.93) | 0.42 (0.04 to 0.71) | 0.79 (0.54 to 0.92) |
| Runs into something told in words only (few) | 27 | 0.77 (0.44 to 0.93) | 0.80 (0.52 to 0.93) | 0.31 (-0.07 to 0.65) | 0.78 (0.48 to 0.92) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 3 | 1.00 | 1.00 | 1.00 | 1.00 |
| Runs into something never told | 40 | 0.61 (0.38 to 0.78) | 0.62 (0.38 to 0.79) | 0.58 (0.33 to 0.77) | 0.62 (0.37 to 0.80) |
| Runs into nothing | 1,579 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.86) |
| False lead: told, but said to be over, or no problem here | 138 | 0.87 (0.80 to 0.92) | 0.87 (0.79 to 0.92) | 0.76 (0.66 to 0.84) | 0.85 (0.77 to 0.91) |
| Last contact by email | 584 | 0.84 (0.81 to 0.87) | 0.86 (0.83 to 0.88) | 0.79 (0.75 to 0.82) | 0.84 (0.81 to 0.87) |
| Last contact by chat | 423 | 0.79 (0.74 to 0.83) | 0.80 (0.76 to 0.84) | 0.72 (0.67 to 0.77) | 0.79 (0.74 to 0.83) |
| Last contact by phone | 643 | 0.85 (0.82 to 0.87) | 0.86 (0.84 to 0.88) | 0.78 (0.74 to 0.81) | 0.85 (0.82 to 0.87) |
| 1 conversation | 270 | 0.77 (0.71 to 0.82) | 0.78 (0.73 to 0.83) | 0.75 (0.69 to 0.80) | 0.77 (0.71 to 0.82) |
| 2 or 3 conversations | 473 | 0.85 (0.82 to 0.87) | 0.85 (0.82 to 0.88) | 0.79 (0.76 to 0.83) | 0.85 (0.81 to 0.87) |
| 4 to 7 conversations | 469 | 0.82 (0.78 to 0.85) | 0.83 (0.80 to 0.86) | 0.74 (0.69 to 0.78) | 0.82 (0.79 to 0.85) |
| 8 or more conversations | 438 | 0.87 (0.84 to 0.89) | 0.88 (0.85 to 0.90) | 0.77 (0.73 to 0.81) | 0.86 (0.83 to 0.89) |
| Was denied a return before | 306 | 0.84 (0.80 to 0.88) | 0.85 (0.81 to 0.88) | 0.74 (0.67 to 0.79) | 0.85 (0.81 to 0.88) |
| Told the shop a fact while being denied a return (few) | 2 | -1.00 | 1.00 | 1.00 | -1.00 |
| Never denied a return | 1,344 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.77 (0.75 to 0.80) | 0.83 (0.81 to 0.84) |
| Had an approved return that was never sent | 335 | 0.82 (0.77 to 0.87) | 0.84 (0.79 to 0.88) | 0.78 (0.72 to 0.82) | 0.83 (0.78 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent | 1,315 | 0.83 (0.81 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.74 to 0.79) | 0.83 (0.81 to 0.85) |
| Customer for less than a year | 221 | 0.76 (0.69 to 0.82) | 0.78 (0.71 to 0.83) | 0.69 (0.60 to 0.76) | 0.78 (0.70 to 0.82) |
| Customer for a year or more | 1,429 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.80) | 0.84 (0.82 to 0.85) |
| On sale for less than 3 months | 103 | 0.80 (0.69 to 0.86) | 0.82 (0.72 to 0.88) | 0.68 (0.55 to 0.77) | 0.82 (0.73 to 0.87) |
| On sale for 3 months or more | 1,547 | 0.83 (0.81 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.83 (0.81 to 0.85) |
| No photo in any conversation | 1,032 | 0.82 (0.80 to 0.85) | 0.84 (0.81 to 0.86) | 0.76 (0.73 to 0.79) | 0.83 (0.80 to 0.85) |
| At least one photo | 618 | 0.85 (0.82 to 0.87) | 0.86 (0.83 to 0.88) | 0.77 (0.74 to 0.81) | 0.84 (0.81 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 122 | 77.0% (68.8% to 84.4%) | 96 | 89.6% (81.9% to 95.8%) | 79.2% (70.0% to 86.5%) |
| told by photo only | 38 | 36.8% (21.1% to 52.7%) | 37 | 73.0% (56.8% to 86.5%) | 43.2% (27.0% to 59.1%) |
| told in words and by photo (few) | 7 | 42.9% | 4 | 75.0% | 50.0% |
| never told | 38 | 2.6% (0.0% to 13.5%) | 0 | - | - |
| told less than 3 months ago (few) | 10 | 70.0% (39.7% to 90.0%) | 1 | 100.0% | 0.0% |
| told 3 to 12 months ago | 39 | 66.7% (51.0% to 79.5%) | 32 | 87.5% (71.9% to 96.9%) | 56.2% (37.5% to 75.0%) |
| told 1 to 2 years ago | 33 | 63.6% (46.6% to 78.8%) | 28 | 82.1% (64.4% to 92.9%) | 85.7% (68.5% to 96.4%) |
| told more than 2 years ago | 85 | 67.1% (56.5% to 77.6%) | 76 | 84.2% (74.4% to 92.1%) | 68.4% (57.3% to 79.0%) |
| told by email | 67 | 68.7% (56.8% to 79.1%) | 57 | 86.0% (74.7% to 94.7%) | 68.4% (54.4% to 80.7%) |
| told by chat | 47 | 57.5% (42.5% to 72.3%) | 38 | 76.3% (60.5% to 87.0%) | 55.3% (39.5% to 71.0%) |
| told by phone | 53 | 71.7% (58.4% to 83.0%) | 42 | 90.5% (77.9% to 97.6%) | 81.0% (66.7% to 92.9%) |
| told no fact while being denied a return | 163 | 66.3% (58.7% to 73.6%) | 133 | 85.0% (77.9% to 91.0%) | 68.4% (60.1% to 75.9%) |
| told a fact while being denied a return (few) | 4 | 75.0% | 4 | 75.0% | 75.0% |
| told no fact about a return approved but never sent | 166 | 66.3% (58.4% to 74.1%) | 136 | 84.6% (77.5% to 90.4%) | 68.4% (60.2% to 75.7%) |
| told a fact about a return approved but never sent (few) | 1 | 100.0% | 1 | 100.0% | 100.0% |
| 1 conversation (few) | 27 | 66.7% (47.8% to 85.2%) | 23 | 82.6% (62.9% to 95.7%) | 69.6% (47.8% to 87.0%) |
| 2 or 3 conversations | 49 | 71.4% (57.1% to 83.7%) | 43 | 79.1% (64.8% to 90.7%) | 67.4% (52.5% to 81.4%) |
| 4 to 7 conversations | 55 | 63.6% (50.4% to 75.1%) | 47 | 87.2% (74.8% to 95.7%) | 78.7% (65.1% to 89.4%) |
| 8 or more conversations | 36 | 63.9% (47.2% to 80.6%) | 24 | 91.7% (74.2% to 100.0%) | 50.0% (29.2% to 70.8%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 14 | 42.9% (14.3% to 71.4%) | 11 | 81.8% (52.3% to 100.0%) | 63.6% (27.3% to 90.9%) | 9 | 0.0% |
| petite (few) | 12 | 41.7% (16.7% to 75.0%) | 9 | 77.8% | 66.7% | 13 | 0.0% (0.0% to 22.8%) |
| iphone_home (few) | 11 | 81.8% (52.3% to 100.0%) | 9 | 100.0% | 100.0% | 12 | 0.0% (0.0% to 24.2%) |
| orders_to_compare (few) | 9 | 0.0% | 6 | 100.0% | 83.3% | 22 | 0.0% (0.0% to 14.9%) |
| hates_assembly (few) | 8 | 50.0% | 7 | 71.4% | 57.1% | 1 | 0.0% |
| no_apps (few) | 8 | 100.0% | 8 | 100.0% | 87.5% | 4 | 0.0% |
| wide_feet (few) | 8 | 100.0% | 6 | 100.0% | 83.3% | 6 | 16.7% |
| low_sugar (few) | 6 | 66.7% | 3 | 100.0% | 66.7% | 2 | 0.0% |
| sleeps_hot (few) | 6 | 100.0% | 5 | 100.0% | 100.0% | 2 | 0.0% |
| tiny_counter (few) | 6 | 83.3% | 6 | 83.3% | 50.0% | 9 | 0.0% |
| android_home (few) | 5 | 100.0% | 4 | 100.0% | 100.0% | 10 | 0.0% (0.0% to 27.8%) |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 4 | 0.0% |
| helps_parent (few) | 5 | 0.0% | 4 | 50.0% | 50.0% | 9 | 0.0% |
| partner_vetoes (few) | 5 | 80.0% | 4 | 100.0% | 50.0% | 10 | 0.0% |
| wool_itch (few) | 5 | 100.0% | 3 | 66.7% | 33.3% | 13 | 0.0% (0.0% to 22.8%) |
| induction_hob (few) | 4 | 100.0% | 4 | 100.0% | 75.0% | 4 | 0.0% |
| nickel_allergy (few) | 4 | 100.0% | 4 | 75.0% | 25.0% | 3 | 0.0% |
| no_plastic_food (few) | 4 | 100.0% | 4 | 100.0% | 75.0% | 3 | 0.0% |
| one_event (few) | 4 | 0.0% | 4 | 75.0% | 50.0% | 3 | 0.0% |
| small_hands (few) | 4 | 75.0% | 4 | 50.0% | 50.0% | 2 | 0.0% |
| vegan (few) | 4 | 100.0% | 1 | 100.0% | 100.0% | 9 | 0.0% |
| between_sizes (few) | 3 | 66.7% | 2 | 50.0% | 50.0% | 12 | 0.0% (0.0% to 25.9%) |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 5 | 0.0% |
| no_drilling (few) | 3 | 100.0% | 3 | 100.0% | 33.3% | 4 | 0.0% |
| no_outdoor_space (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| fragrance_sensitive (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 6 | 0.0% |
| gluten_free (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| hates_synthetics (few) | 2 | 50.0% | 2 | 100.0% | 50.0% | 20 | 10.0% (0.0% to 30.2%) |
| heavy_chewer (few) | 2 | 50.0% | 2 | 100.0% | 50.0% | 5 | 0.0% |
| low_vision (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 3 | 0.0% |
| back_injury (few) | 1 | 100.0% | 0 | - | - | 3 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 6 | 0.0% |
| narrow_stairs (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 1 | 100.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| picky_cat (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| small_apartment (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 4 | 25.0% |
| weak_wifi (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| no_caffeine (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 1,584 | 29 | 0.952 (0.902 to 0.986) | 62.1% (41.4% to 79.3%) | 0.8% (0.4% to 1.3%) |
| twins | 275 | 138 | 0.909 (0.870 to 0.942) | 67.4% (59.2% to 75.4%) | 2.2% (0.0% to 6.2%) |

### What the photos add

Everyday orders with a photo in view, 618: ranking score 0.775 (0.737 to 0.806) with photos, 0.786 (0.751 to 0.815) without, difference -0.011 (-0.021 to -0.002).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 96 | 89.6% (81.9% to 94.8%) | 89.6% (81.9% to 94.8%) | +0.0 (-3.0 to +3.0) |
| told by photo only | 37 | 73.0% (56.8% to 86.5%) | 51.3% (35.1% to 67.6%) | +21.6 (+6.1 to +37.8) |
| told in words and by photo (few) | 4 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 45 | 27 | -0.08 (-0.28 to +0.12) | -0.02 (-0.18 to +0.12) | -0.09 (-0.24 to +0.06) |
| twins, over or somebody else's, against all others | 45 | 92 | -0.22 (-0.41 to -0.03) | -0.06 (-0.19 to +0.08) | -0.12 (-0.25 to +0.02) |
| twins, over | 21 | 27 | -0.14 (-0.44 to +0.14) | -0.00 (-0.20 to +0.20) | -0.10 (-0.30 to +0.10) |
| twins, somebody else's | 24 | 27 | -0.05 (-0.29 to +0.15) | -0.04 (-0.22 to +0.14) | -0.08 (-0.26 to +0.11) |
| twins, no problem with this product | 65 | 27 | +0.18 (-0.03 to +0.42) | +0.06 (-0.12 to +0.23) | +0.04 (-0.13 to +0.22) |
| everyday, any | 124 | 1393 | +0.08 (-0.03 to +0.20) | +0.03 (-0.08 to +0.14) | +0.03 (-0.08 to +0.14) |
| everyday, over | 2 | 1393 | -1.05 | -0.39 | -0.53 |
| everyday, no problem with this product | 122 | 1393 | +0.10 (-0.01 to +0.21) | +0.04 (-0.07 to +0.14) | +0.04 (-0.07 to +0.15) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 1,925 | 0 | 0 | 13,193,371 | 5,319 | 41,484 | 0.64 |
| test | tables | 1,933 | 0 | 0 | 7,978,776 | 3,294 | 24,359 | 0.48 |
| test | no_photos | 733 | 0 | 0 | 6,455,492 | 7,595 | 39,844 | 0.57 |
| past | messy | 948 | 0 | 0 | 4,042,115 | 3,147 | 27,149 | 0.52 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KEG54S7CXTE | Women's Long Cotton Nightgown | 40% | 43% | 48% | 29% | 69% | yes |
| Twins: told by photo only | KHVEFHVE8H8 | Women's Faux Leather Biker Jacket | 22% | 19% | 31% | 15% | 54% | no |
| Twins: told something that is no problem with this product | KQQ6RAM4P59 | Petite Knit Pajama Set | 21% | 22% | 20% | 19% | 13% | no |
| Twins: told only old news or somebody else's problem | KD9RR8C2FF4 | Electric Standing Desk, 55 x 28 in | 12% | 13% | 17% | 11% | 23% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 16% | 7% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 7% | 53% | yes |
| Everyday: runs into something a photo showed | K2ZQ2PHW4RT | Women's Satin Pajama Set, Notch Collar | 9% | 11% | 9% | 11% | 27% | yes |
| Everyday: runs into something never told | KKMFKY9F5VM | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 24% | 90% | yes |
| Everyday: a false lead | KJ55M2SH2BV | World Spice Collection, 20 Jars | 4% | 3% | 12% | 3% | 3% | no |
| Everyday: runs into nothing and came back | KVQ5SVWJVFS | Kids' Insulated Winter Jacket | 13% | 13% | 18% | 12% | 13% | yes |
| Everyday: runs into nothing and was kept | K4NDZ2CNYHQ | Heated Throw Blanket, 50 x 60 in | 13% | 11% | 11% | 11% | 7% | no |
| All test orders: the customer told a fact while being denied a return | KP7K9TY22FN | Giant Breed Orthopedic Bed, 54 in | 18% | 23% | 21% | 19% | 28% | no |
