# Report: live-test

> **PROVISIONAL: 11,376 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 5,832 of 9,410 past orders.**

Made 2027-01-01 00:34 UTC from 11,376 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.084 (-0.091 to -0.076), n = 9,701 of 3,784 customers<br>What M1 can show is limited: 185 of these orders (1.9% (1.6% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.015) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.084 (-0.092 to -0.077), n = 9,701 of 3,784 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.001 to +0.000), n = 9,701 of 3,784 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.003 to +0.002). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.019), n = 9,701 of 3,784 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.1% (83.3% to 88.7%), n = 663<br>Google minus GBM, hard twins: right twins +6.9 (+3.5 to +10.4) points, n = 663<br>Hard pairs whose other customer told of something harmless here, 433: Google 84.3% (80.6% to 87.8%), GBM 78.3% (74.2% to 82.0%).<br>Hard pairs whose other customer told of something over, and said so, 116: Google 90.5% (83.8% to 95.7%), GBM 81.0% (73.0% to 87.9%).<br>Of these, an agent answered that it does not stand in the way, 61: Google 88.5% (78.2% to 95.1%), GBM 73.8% (61.6% to 83.6%).<br>Of these, an agent did not answer that it does not stand in the way, 55: Google 92.7% (82.7% to 98.2%), GBM 89.1% (78.2% to 96.4%).<br>Hard pairs whose other customer told of somebody else's problem, 114: Google 88.6% (81.5% to 93.9%), GBM 80.7% (72.5% to 87.7%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (2.9 to 3.6) points, n = 9,701 of 3,784 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+2.9 to +3.6) points, n = 9,701 of 3,784 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.8% (70.3% to 85.8%), n = 113<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 62.8% (53.6% to 71.7%), n = 113<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +15.9 (+8.7 to +23.1) points, n = 113<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 113 pairs: 78.8% (70.3% to 85.8%) with photos, 62.8% (53.6% to 71.7%) without. The photos move Google from the wrong customer to the right one in 19 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 77 pairs remain without the 36 in which a customer's words describe another view than the picture: 76.6% (66.0% to 85.7%) with photos, 59.7% (48.6% to 70.1%) without. The photos move Google from the wrong customer to the right one in 14 pairs and from the right one to the wrong one in 1.<br>All 123 hard pairs told by photo only: 79.7% (71.7% to 86.2%) with photos, 64.2% (55.3% to 72.4%) without. The photos move Google from the wrong customer to the right one in 20 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.1% (45.3% to 62.6%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.004 (-0.109 to 0.099), n = 174 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.001 (-0.002 to +0.001), n = 9,701 of 3,784 customers<br>The gain is too small to matter. |

## Everyday orders: 9,701, of 3,784 customers

Orders of one customer are alike, so they tell as much as 5,861 independent orders would about the true odds, and as 8,579 about what came back.

14.0% (13.3% to 14.8%) came back. Saying that of every order would give a log loss of 0.406 (0.393 to 0.419).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.821 to 0.838) | 0.743 (0.729 to 0.757) | 0.358 (0.347 to 0.371) | 0.3 (0.2 to 0.6) | +0.3 (-0.0 to +0.5) |
| GBM | 0.840 (0.831 to 0.848) | 0.748 (0.734 to 0.761) | 0.356 (0.344 to 0.369) | 0.5 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google | 0.756 (0.745 to 0.767) | 0.723 (0.709 to 0.737) | 0.375 (0.364 to 0.387) | 3.3 (2.9 to 3.6) | +3.3 (+2.9 to +3.6) |
| GBM + Google | 0.839 (0.831 to 0.847) | 0.748 (0.734 to 0.761) | 0.356 (0.344 to 0.369) | 0.5 (0.4 to 0.8) | +0.0 (-0.3 to +0.3) |
| GBM, same formula without Google | 0.840 (0.831 to 0.848) | 0.748 (0.734 to 0.761) | 0.356 (0.344 to 0.369) | 0.5 (0.3 to 0.7) | -0.0 (-0.3 to +0.2) |
| GBM, tables only | 0.840 (0.832 to 0.848) | 0.746 (0.732 to 0.759) | 0.357 (0.345 to 0.370) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| GBM told the facts by hand | 0.841 (0.833 to 0.849) | 0.751 (0.737 to 0.764) | 0.354 (0.343 to 0.367) | 0.4 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google, tables only | 0.780 (0.770 to 0.790) | 0.726 (0.711 to 0.740) | 0.367 (0.355 to 0.380) | 1.1 (0.9 to 1.4) | +1.0 (+0.7 to +1.3) |
| Average of GBM and Google | 0.814 (0.804 to 0.823) | 0.740 (0.725 to 0.753) | 0.361 (0.350 to 0.373) | 1.7 (1.4 to 2.0) | +1.7 (+1.4 to +2.0) |
| The product's past return rate | 0.768 (0.757 to 0.778) | 0.718 (0.704 to 0.732) | 0.369 (0.357 to 0.382) | 0.2 (0.2 to 0.6) | +0.1 (-0.3 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.807 (0.795 to 0.819) | 0.317 (0.306 to 0.330) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.012 to -0.007) | -0.005 (-0.008 to -0.002) | +0.002 (+0.001 to +0.004) |
| Regression minus Google | +0.074 (+0.067 to +0.081) | +0.020 (+0.013 to +0.027) | -0.017 (-0.021 to -0.013) |
| Regression minus GBM + Google | -0.009 (-0.012 to -0.007) | -0.005 (-0.008 to -0.002) | +0.002 (+0.001 to +0.004) |
| GBM minus Google | +0.084 (+0.076 to +0.091) | +0.025 (+0.018 to +0.032) | -0.019 (-0.023 to -0.015) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.001) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.083 (-0.090 to -0.076) | -0.025 (-0.031 to -0.019) | +0.019 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.1% to 16.6%) | 28.3% (27.4% to 29.2%) | 46.8% (45.8% to 47.9%) |
| GBM | 16.7% (15.9% to 17.3%) | 29.0% (28.1% to 29.9%) | 47.8% (46.8% to 48.8%) |
| Google | 14.5% (13.8% to 15.2%) | 26.4% (25.4% to 27.4%) | 44.2% (43.1% to 45.3%) |
| GBM + Google | 16.8% (16.0% to 17.5%) | 29.0% (28.0% to 29.9%) | 47.8% (46.7% to 48.8%) |
| GBM, same formula without Google | 16.7% (15.9% to 17.3%) | 29.0% (28.1% to 29.9%) | 47.8% (46.8% to 48.8%) |
| GBM, tables only | 16.3% (15.5% to 17.0%) | 28.6% (27.8% to 29.6%) | 47.3% (46.3% to 48.3%) |
| GBM told the facts by hand | 16.9% (16.2% to 17.6%) | 29.1% (28.2% to 30.1%) | 48.0% (47.0% to 49.0%) |
| Google, tables only | 15.1% (14.4% to 15.8%) | 26.9% (25.8% to 27.7%) | 44.8% (43.7% to 45.9%) |
| Average of GBM and Google | 16.2% (15.4% to 16.9%) | 27.9% (27.0% to 28.9%) | 46.5% (45.4% to 47.6%) |
| The product's past return rate | 13.1% (12.3% to 13.8%) | 24.6% (23.6% to 25.5%) | 43.3% (42.2% to 44.4%) |
| True odds (the ceiling) | 25.2% (24.6% to 25.7%) | 39.4% (38.6% to 40.1%) | 56.9% (56.1% to 57.6%) |

## Twin orders: 1,675, of 1,675 customers

25.7% (23.7% to 27.7%) came back. Saying that of every order would give a log loss of 0.570 (0.549 to 0.591).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.541 (0.510 to 0.571) | 0.642 (0.614 to 0.671) | 0.577 (0.544 to 0.611) | 8.5 (8.0 to 9.1) | -8.4 (-8.9 to -7.9) |
| GBM | 0.674 (0.648 to 0.699) | 0.683 (0.656 to 0.712) | 0.545 (0.515 to 0.577) | 6.8 (6.2 to 7.2) | -6.8 (-7.2 to -6.2) |
| Google | 0.660 (0.634 to 0.686) | 0.670 (0.640 to 0.698) | 0.603 (0.575 to 0.631) | 8.5 (7.8 to 9.7) | +8.5 (+7.5 to +9.6) |
| GBM + Google | 0.716 (0.693 to 0.739) | 0.695 (0.669 to 0.725) | 0.534 (0.505 to 0.564) | 5.8 (5.3 to 6.3) | -5.8 (-6.3 to -5.3) |
| GBM, same formula without Google | 0.674 (0.648 to 0.699) | 0.683 (0.656 to 0.712) | 0.546 (0.516 to 0.578) | 7.0 (6.5 to 7.5) | -7.0 (-7.5 to -6.5) |
| GBM, tables only | 0.547 (0.516 to 0.577) | 0.639 (0.611 to 0.667) | 0.581 (0.547 to 0.615) | 8.8 (8.4 to 9.4) | -8.8 (-9.3 to -8.3) |
| GBM told the facts by hand | 0.797 (0.779 to 0.814) | 0.726 (0.699 to 0.755) | 0.507 (0.482 to 0.534) | 1.6 (1.1 to 2.1) | -1.5 (-2.1 to -1.0) |
| Google, tables only | 0.532 (0.499 to 0.563) | 0.636 (0.607 to 0.665) | 0.578 (0.546 to 0.612) | 7.3 (6.7 to 7.9) | -6.7 (-7.3 to -6.1) |
| Average of GBM and Google | 0.711 (0.687 to 0.733) | 0.689 (0.660 to 0.717) | 0.528 (0.503 to 0.552) | 2.7 (2.2 to 3.4) | +0.9 (+0.2 to +1.6) |
| The product's past return rate | 0.493 (0.461 to 0.522) | 0.622 (0.595 to 0.650) | 0.587 (0.552 to 0.623) | 8.9 (8.4 to 9.5) | -8.9 (-9.5 to -8.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.783 (0.758 to 0.807) | 0.468 (0.443 to 0.494) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.133 (-0.150 to -0.119) | -0.041 (-0.054 to -0.028) | +0.032 (+0.025 to +0.039) |
| Regression minus Google | -0.120 (-0.152 to -0.087) | -0.027 (-0.058 to +0.004) | -0.026 (-0.060 to +0.008) |
| Regression minus GBM + Google | -0.175 (-0.194 to -0.159) | -0.053 (-0.069 to -0.038) | +0.043 (+0.034 to +0.052) |
| GBM minus Google | +0.014 (-0.014 to +0.043) | +0.014 (-0.011 to +0.041) | -0.058 (-0.089 to -0.028) |
| GBM minus GBM + Google | -0.042 (-0.048 to -0.036) | -0.012 (-0.018 to -0.007) | +0.011 (+0.008 to +0.014) |
| Google minus GBM + Google | -0.055 (-0.081 to -0.032) | -0.026 (-0.048 to -0.006) | +0.069 (+0.042 to +0.097) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.9% (8.0% to 9.9%) | 17.5% (16.3% to 18.8%) | 31.2% (29.9% to 32.8%) |
| GBM | 10.2% (9.3% to 11.0%) | 19.8% (18.6% to 21.0%) | 36.1% (34.5% to 37.4%) |
| Google | 8.4% (7.6% to 9.1%) | 17.3% (16.2% to 18.4%) | 32.2% (30.7% to 33.5%) |
| GBM + Google | 10.9% (10.1% to 11.8%) | 20.3% (19.2% to 21.4%) | 36.9% (35.6% to 38.2%) |
| GBM, same formula without Google | 10.2% (9.3% to 11.0%) | 19.8% (18.6% to 21.0%) | 36.1% (34.5% to 37.4%) |
| GBM, tables only | 8.7% (7.9% to 9.8%) | 17.5% (16.1% to 18.6%) | 31.8% (30.3% to 33.3%) |
| GBM told the facts by hand | 11.7% (11.0% to 12.4%) | 22.8% (21.8% to 23.8%) | 39.8% (38.6% to 41.0%) |
| Google, tables only | 8.5% (7.7% to 9.6%) | 17.3% (16.0% to 18.5%) | 32.2% (30.8% to 33.6%) |
| Average of GBM and Google | 11.2% (10.5% to 12.0%) | 19.7% (18.6% to 20.9%) | 34.5% (33.1% to 35.8%) |
| The product's past return rate | 8.6% (8.1% to 9.3%) | 16.6% (15.8% to 17.5%) | 30.3% (29.0% to 31.4%) |
| True odds (the ceiling) | 14.6% (14.2% to 15.1%) | 26.6% (25.9% to 27.3%) | 46.2% (45.3% to 47.2%) |

## Twins: 837 pairs, 663 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 663 | All pairs, 837 | The other customer told something that is no problem with this product, 433 | The other customer told only of something that is over, and said so, 116 | The other customer told only of somebody else's problem, 114 | The other customer told nothing on the subject, 174 |
|---|---|---|---|---|---|---|
| Regression | 53.8% (49.9% to 57.6%) | 50.8% (47.3% to 54.1%) | 53.1% (48.3% to 57.8%) | 55.2% (45.7% to 63.9%) | 55.3% (46.1% to 64.9%) | 39.1% (31.6% to 46.5%) |
| GBM | 79.2% (75.9% to 82.2%) | 74.8% (71.7% to 77.7%) | 78.3% (74.2% to 82.2%) | 81.0% (73.0% to 87.9%) | 80.7% (72.5% to 87.7%) | 58.1% (50.6% to 65.5%) |
| Google | 86.1% (83.3% to 88.7%) | 85.5% (83.0% to 87.9%) | 84.3% (80.6% to 87.4%) | 90.5% (83.8% to 95.7%) | 88.6% (81.5% to 93.9%) | 83.3% (77.1% to 89.1%) |
| GBM + Google | 86.0% (83.1% to 88.7%) | 83.4% (80.7% to 85.8%) | 84.8% (81.1% to 87.8%) | 86.2% (78.8% to 92.2%) | 90.3% (83.5% to 95.6%) | 73.6% (66.5% to 79.9%) |
| GBM, same formula without Google | 79.2% (75.9% to 82.2%) | 74.8% (71.7% to 77.7%) | 78.3% (74.2% to 82.2%) | 81.0% (73.0% to 87.9%) | 80.7% (72.5% to 87.7%) | 58.1% (50.6% to 65.5%) |
| GBM, tables only | 54.0% (50.2% to 57.8%) | 50.2% (46.7% to 53.6%) | 51.5% (46.8% to 56.4%) | 59.5% (50.4% to 68.1%) | 57.9% (48.2% to 67.5%) | 35.6% (28.2% to 43.0%) |
| GBM told the facts by hand | 94.1% (92.1% to 95.9%) | 93.8% (91.9% to 95.3%) | 97.2% (95.2% to 98.6%) | 77.6% (69.2% to 84.5%) | 99.1% (95.2% to 100.0%) | 92.5% (87.6% to 96.0%) |
| Google, tables only | 55.2% (51.4% to 59.0%) | 52.1% (48.7% to 55.6%) | 52.0% (47.1% to 56.8%) | 62.9% (53.9% to 71.6%) | 59.7% (50.5% to 68.4%) | 40.2% (33.2% to 47.6%) |
| Average of GBM and Google | 87.8% (85.1% to 90.2%) | 86.6% (84.1% to 88.9%) | 86.1% (82.6% to 89.1%) | 91.4% (84.9% to 95.7%) | 90.3% (83.5% to 95.6%) | 82.2% (75.8% to 87.9%) |
| The product's past return rate | 50.0% (46.2% to 53.8%) | 50.0% (46.6% to 53.4%) | 50.0% (45.3% to 54.7%) | 50.0% (41.0% to 59.0%) | 50.0% (41.0% to 59.0%) | 50.0% (42.6% to 57.4%) |
| True odds (the ceiling) | 97.7% (96.3% to 98.8%) | 97.9% (96.6% to 98.8%) | 98.2% (96.4% to 99.3%) | 99.1% (95.3% to 100.0%) | 94.7% (89.0% to 98.2%) | 98.3% (95.0% to 100.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.0% (46.2% to 53.8%) | 50.1% (46.7% to 53.4%) |
| More returns refused | 49.9% (46.1% to 53.7%) | 50.0% (46.6% to 53.4%) |
| More text by the customer | 51.2% (47.4% to 55.0%) | 50.6% (47.2% to 54.0%) |
| More conversations | 49.7% (45.9% to 53.5%) | 49.5% (46.1% to 52.8%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 185 | 0.70 (0.58 to 0.78) | 0.72 (0.60 to 0.80) | 0.33 (0.18 to 0.46) | 0.73 (0.61 to 0.81) |
| Runs into something told in words only | 156 | 0.68 (0.55 to 0.78) | 0.69 (0.58 to 0.79) | 0.27 (0.10 to 0.43) | 0.70 (0.58 to 0.79) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 25 | 0.71 (0.40 to 0.88) | 0.76 (0.49 to 0.92) | 0.65 (0.34 to 0.82) | 0.80 (0.57 to 0.92) |
| Runs into something never told | 254 | 0.75 (0.68 to 0.81) | 0.76 (0.69 to 0.82) | 0.71 (0.64 to 0.77) | 0.76 (0.69 to 0.82) |
| Runs into nothing | 9,262 | 0.83 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 815 | 0.84 (0.81 to 0.87) | 0.84 (0.81 to 0.87) | 0.72 (0.68 to 0.76) | 0.84 (0.81 to 0.87) |
| Last contact by email | 3,448 | 0.82 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 2,409 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by phone | 3,844 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,631 | 0.78 (0.75 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.77) | 0.79 (0.77 to 0.82) |
| 2 or 3 conversations | 2,620 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.73 to 0.77) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 2,777 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,673 | 0.87 (0.85 to 0.88) | 0.88 (0.86 to 0.89) | 0.78 (0.76 to 0.79) | 0.88 (0.86 to 0.89) |
| Was denied a return before | 1,979 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.85 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 43 | 0.66 (0.39 to 0.81) | 0.74 (0.49 to 0.86) | 0.59 (0.32 to 0.76) | 0.73 (0.48 to 0.86) |
| Never denied a return | 7,722 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,013 | 0.84 (0.82 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 15 | 0.65 (0.13 to 0.93) | 0.74 (0.29 to 0.96) | 0.82 (0.51 to 0.99) | 0.76 (0.37 to 0.97) |
| No approved return left unsent | 7,688 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.83 to 0.84) |
| Customer for less than a year | 1,214 | 0.76 (0.74 to 0.79) | 0.77 (0.74 to 0.80) | 0.71 (0.68 to 0.74) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 8,487 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.86) |
| On sale for less than 3 months | 583 | 0.70 (0.65 to 0.74) | 0.73 (0.69 to 0.77) | 0.61 (0.55 to 0.65) | 0.73 (0.69 to 0.77) |
| On sale for 3 months or more | 9,118 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| No photo in any conversation | 5,943 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 3,758 | 0.85 (0.83 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 775 | 75.6% (72.4% to 78.6%) | 632 | 87.2% (84.4% to 89.6%) | 81.7% (78.4% to 84.5%) |
| told by photo only | 175 | 42.9% (35.8% to 50.3%) | 171 | 77.8% (71.0% to 83.6%) | 48.5% (41.2% to 56.1%) |
| told in words and by photo | 58 | 77.6% (65.3% to 87.9%) | 34 | 94.1% (80.9% to 100.0%) | 79.4% (63.2% to 91.2%) |
| never told | 248 | 2.0% (0.4% to 4.6%) | 0 | - | - |
| told less than 3 months ago | 68 | 70.6% (58.7% to 80.3%) | 35 | 97.1% (85.5% to 100.0%) | 82.9% (67.3% to 94.3%) |
| told 3 to 12 months ago | 231 | 72.3% (66.0% to 78.5%) | 192 | 88.5% (83.3% to 93.2%) | 72.4% (65.6% to 78.6%) |
| told 1 to 2 years ago | 224 | 70.5% (63.8% to 76.3%) | 190 | 85.3% (79.5% to 90.5%) | 80.5% (74.3% to 85.8%) |
| told more than 2 years ago | 485 | 68.7% (64.4% to 72.7%) | 420 | 83.3% (79.5% to 86.6%) | 72.6% (68.2% to 77.1%) |
| told by email | 395 | 67.1% (62.2% to 71.7%) | 338 | 84.3% (80.1% to 87.9%) | 71.0% (66.0% to 76.0%) |
| told by chat | 281 | 65.5% (59.6% to 70.9%) | 225 | 84.4% (79.1% to 88.9%) | 71.1% (64.9% to 76.9%) |
| told by phone | 332 | 77.4% (72.5% to 82.1%) | 274 | 88.0% (83.6% to 91.6%) | 82.5% (77.5% to 86.9%) |
| told no fact while being denied a return | 955 | 69.8% (66.6% to 72.7%) | 791 | 85.8% (83.2% to 88.4%) | 74.6% (71.4% to 77.5%) |
| told a fact while being denied a return | 53 | 73.6% (60.4% to 84.9%) | 46 | 80.4% (66.8% to 91.3%) | 78.3% (64.4% to 89.1%) |
| told no fact about a return approved but never sent | 993 | 70.1% (67.1% to 73.0%) | 826 | 85.8% (83.3% to 88.1%) | 74.6% (71.5% to 77.7%) |
| told a fact about a return approved but never sent (few) | 15 | 66.7% (41.0% to 87.5%) | 11 | 63.6% (35.4% to 90.9%) | 90.9% (62.3% to 100.0%) |
| 1 conversation | 166 | 73.5% (66.2% to 79.7%) | 146 | 87.0% (80.6% to 92.5%) | 80.1% (72.9% to 86.3%) |
| 2 or 3 conversations | 321 | 74.1% (69.1% to 78.6%) | 291 | 84.2% (79.6% to 88.0%) | 71.8% (66.4% to 76.7%) |
| 4 to 7 conversations | 312 | 68.0% (62.4% to 72.9%) | 257 | 86.8% (82.1% to 90.7%) | 79.0% (73.6% to 84.0%) |
| 8 or more conversations | 209 | 64.1% (57.0% to 70.7%) | 143 | 84.6% (77.8% to 90.2%) | 67.8% (59.4% to 74.9%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 79 | 8.9% (2.6% to 17.2%) | 45 | 68.9% (54.3% to 82.2%) | 86.7% (73.8% to 95.6%) | 168 | 1.2% (0.0% to 6.4%) |
| petite | 69 | 60.9% (48.5% to 72.1%) | 50 | 88.0% (76.2% to 96.0%) | 68.0% (54.0% to 80.0%) | 85 | 9.4% (3.5% to 17.6%) |
| tall | 64 | 62.5% (49.9% to 74.2%) | 41 | 80.5% (66.0% to 92.7%) | 75.6% (60.7% to 87.8%) | 53 | 1.9% (0.0% to 10.0%) |
| iphone_home | 54 | 77.8% (65.1% to 87.0%) | 49 | 85.7% (73.3% to 95.9%) | 95.9% (86.3% to 100.0%) | 83 | 1.2% (0.0% to 6.5%) |
| hates_assembly | 47 | 55.3% (40.4% to 68.6%) | 46 | 76.1% (62.1% to 87.0%) | 69.6% (55.2% to 82.6%) | 19 | 0.0% (0.0% to 16.8%) |
| hates_synthetics | 45 | 73.3% (58.8% to 85.4%) | 37 | 91.9% (78.7% to 100.0%) | 86.5% (72.0% to 97.3%) | 111 | 4.5% (1.0% to 10.1%) |
| android_home | 42 | 88.1% (75.0% to 97.6%) | 37 | 91.9% (78.7% to 100.0%) | 97.3% (86.2% to 100.0%) | 61 | 0.0% (0.0% to 6.2%) |
| wide_feet | 41 | 100.0% (91.0% to 100.0%) | 30 | 90.0% (74.4% to 100.0%) | 63.3% (45.5% to 80.0%) | 48 | 8.3% (1.9% to 19.7%) |
| wool_itch | 40 | 92.5% (80.1% to 100.0%) | 29 | 96.5% (82.8% to 100.0%) | 58.6% (40.7% to 75.9%) | 88 | 1.1% (0.0% to 6.2%) |
| no_apps | 37 | 94.6% (82.3% to 100.0%) | 37 | 100.0% (90.6% to 100.0%) | 97.3% (86.2% to 100.0%) | 23 | 4.3% (0.0% to 21.0%) |
| tiny_counter | 31 | 61.3% (43.8% to 77.4%) | 29 | 75.9% (57.9% to 89.7%) | 69.0% (50.8% to 86.2%) | 35 | 2.9% (0.0% to 14.5%) |
| partner_vetoes (few) | 29 | 31.0% (14.3% to 49.5%) | 21 | 90.5% (71.1% to 100.0%) | 76.2% (54.9% to 95.2%) | 63 | 0.0% (0.0% to 6.5%) |
| vegan (few) | 29 | 93.1% (78.0% to 100.0%) | 19 | 100.0% (83.2% to 100.0%) | 100.0% (83.2% to 100.0%) | 47 | 8.5% (2.2% to 19.9%) |
| between_sizes (few) | 28 | 64.3% (45.8% to 82.1%) | 23 | 73.9% (53.5% to 91.3%) | 69.6% (47.8% to 87.0%) | 83 | 12.0% (4.9% to 21.5%) |
| sleeps_hot (few) | 26 | 96.2% (81.1% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 75.0% (54.2% to 91.7%) | 15 | 6.7% (0.0% to 29.8%) |
| low_sugar (few) | 25 | 88.0% (70.0% to 100.0%) | 20 | 100.0% (83.9% to 100.0%) | 70.0% (48.1% to 90.0%) | 27 | 0.0% (0.0% to 13.8%) |
| helps_parent (few) | 24 | 8.3% (0.0% to 25.9%) | 22 | 54.5% (31.8% to 77.3%) | 54.5% (31.8% to 73.1%) | 48 | 2.1% (0.0% to 10.9%) |
| no_drilling (few) | 24 | 100.0% (86.2% to 100.0%) | 22 | 95.5% (78.2% to 100.0%) | 77.3% (56.6% to 91.0%) | 25 | 0.0% (0.0% to 13.3%) |
| small_hands (few) | 24 | 75.0% (55.1% to 91.7%) | 23 | 87.0% (67.9% to 100.0%) | 65.2% (44.9% to 82.6%) | 12 | 0.0% (0.0% to 24.2%) |
| induction_hob (few) | 22 | 100.0% (85.1% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 57.1% (36.5% to 76.2%) | 29 | 0.0% (0.0% to 12.1%) |
| fragrance_sensitive (few) | 20 | 95.0% (76.4% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 62.5% (37.5% to 81.5%) | 23 | 0.0% (0.0% to 16.1%) |
| no_plastic_food (few) | 18 | 100.0% (82.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 88.2% (65.7% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| no_outdoor_space (few) | 17 | 100.0% (81.6% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 84.6% (57.8% to 100.0%) | 20 | 0.0% (0.0% to 16.1%) |
| back_injury (few) | 16 | 87.5% (64.0% to 100.0%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 22 | 9.1% (0.0% to 27.8%) |
| nickel_allergy (few) | 16 | 93.8% (71.7% to 100.0%) | 14 | 85.7% (60.1% to 100.0%) | 50.0% (21.4% to 78.6%) | 12 | 0.0% (0.0% to 24.2%) |
| big_dog (few) | 15 | 86.7% (62.1% to 100.0%) | 14 | 71.4% (42.9% to 92.9%) | 64.3% (35.7% to 85.7%) | 17 | 0.0% (0.0% to 20.4%) |
| gluten_free (few) | 13 | 100.0% (77.2% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 83.3% (55.2% to 100.0%) | 20 | 0.0% (0.0% to 16.1%) |
| heavy_chewer (few) | 13 | 76.9% (49.7% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 53.8% (29.1% to 77.1%) | 21 | 4.8% (0.0% to 22.7%) |
| low_vision (few) | 13 | 76.9% (49.7% to 100.0%) | 12 | 83.3% (55.2% to 100.0%) | 58.3% (31.9% to 83.3%) | 19 | 0.0% (0.0% to 17.6%) |
| old_wiring (few) | 13 | 38.5% (15.4% to 64.5%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 15 | 13.3% (0.0% to 37.9%) |
| picky_cat (few) | 13 | 53.8% (29.1% to 84.6%) | 12 | 75.0% (46.8% to 100.0%) | 83.3% (55.2% to 100.0%) | 16 | 12.5% (0.0% to 37.0%) |
| small_apartment (few) | 13 | 76.9% (49.7% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 91.7% (64.6% to 100.0%) | 25 | 4.0% (0.0% to 19.5%) |
| one_event (few) | 12 | 16.7% (0.0% to 44.8%) | 12 | 75.0% (46.8% to 100.0%) | 41.7% (16.7% to 75.0%) | 25 | 0.0% (0.0% to 14.9%) |
| narrow_feet (few) | 10 | 70.0% (39.7% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 50.0% (20.0% to 80.0%) | 23 | 0.0% (0.0% to 14.9%) |
| noise_sensitive (few) | 9 | 77.8% | 8 | 87.5% | 62.5% | 16 | 0.0% (0.0% to 20.4%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 6 | 0.0% |
| mouthing_toddler (few) | 8 | 50.0% | 8 | 62.5% | 75.0% | 17 | 0.0% (0.0% to 21.5%) |
| big_head (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 8 | 37.5% |
| no_caffeine (few) | 4 | 75.0% | 4 | 50.0% | 75.0% | 6 | 0.0% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 11 | 0.0% (0.0% to 25.9%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 11 | 9.1% (0.0% to 37.7%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 7 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 9,211 | 170 | 0.947 (0.931 to 0.963) | 58.8% (50.6% to 66.5%) | 1.0% (0.8% to 1.2%) |
| twins | 1,675 | 838 | 0.930 (0.917 to 0.942) | 72.3% (69.2% to 75.5%) | 2.9% (1.8% to 4.2%) |

### What the photos add

Everyday orders with a photo in view, 3,757: ranking score 0.762 (0.746 to 0.777) with photos, 0.772 (0.756 to 0.786) without, difference -0.010 (-0.015 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 631 | 87.3% (84.5% to 89.9%) | 87.3% (84.5% to 89.9%) | +0.0 (-0.9 to +0.9) |
| told by photo only | 171 | 77.8% (71.0% to 83.6%) | 59.7% (52.0% to 67.2%) | +18.1 (+11.7 to +24.6) |
| told in words and by photo | 34 | 94.1% (80.9% to 100.0%) | 94.1% (80.9% to 100.0%) | +0.0 (-11.8 to +11.8) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 230 | 174 | -0.00 (-0.11 to +0.10) | -0.00 (-0.09 to +0.08) | -0.05 (-0.14 to +0.03) |
| twins, over or somebody else's, against all others | 230 | 607 | -0.09 (-0.17 to -0.00) | -0.07 (-0.14 to -0.00) | -0.11 (-0.18 to -0.04) |
| twins, over | 116 | 174 | -0.01 (-0.13 to +0.12) | +0.04 (-0.05 to +0.13) | -0.04 (-0.13 to +0.05) |
| twins, somebody else's | 114 | 174 | +0.00 (-0.12 to +0.13) | -0.05 (-0.16 to +0.06) | -0.05 (-0.16 to +0.05) |
| twins, no problem with this product | 433 | 174 | +0.11 (+0.02 to +0.21) | +0.09 (+0.02 to +0.18) | +0.08 (+0.01 to +0.17) |
| everyday, any | 755 | 8038 | +0.08 (+0.02 to +0.14) | +0.03 (-0.01 to +0.07) | +0.03 (-0.01 to +0.08) |
| everyday, over | 29 | 8038 | +0.16 (-0.06 to +0.38) | +0.24 (+0.07 to +0.41) | +0.19 (+0.05 to +0.32) |
| everyday, no problem with this product | 730 | 8038 | +0.08 (+0.02 to +0.14) | +0.03 (-0.02 to +0.07) | +0.03 (-0.02 to +0.07) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 11,376 | 0 | 0 | 79,631,466 | 5,322 | 41,510 | 0.63 |
| test | tables | 11,378 | 0 | 0 | 47,669,233 | 3,315 | 25,240 | 0.48 |
| test | no_photos | 4,416 | 0 | 0 | 40,560,632 | 7,904 | 39,870 | 0.58 |
| past | messy | 5,832 | 0 | 0 | 24,761,933 | 3,212 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KDJ8RN9GN3T | Plastic Sports Bottles, 24 oz, 4-Pack | 15% | 27% | 45% | 28% | 48% | no |
| Twins: told by photo only | K8NY24PBFSC | Solid Maple Kitchen Island | 18% | 20% | 31% | 20% | 75% | yes |
| Twins: told something that is no problem with this product | K4RR2DQMQG6 | Silk Tie and Pocket Square Set | 15% | 14% | 20% | 14% | 20% | no |
| Twins: told only old news or somebody else's problem | KCYRKDWVQAG | Cast Iron Skillet, 12 in | 10% | 8% | 15% | 9% | 4% | no |
| Twins: told nothing on the subject | KSGHKRY7AMZ | Ergonomic Mesh Office Chair with Headrest | 13% | 12% | 15% | 12% | 9% | no |
| Everyday: runs into something told in words | K4M6RG9JAT5 | Men's Shawl Collar Tuxedo Jacket | 44% | 42% | 42% | 41% | 82% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 25% | 31% | yes |
| Everyday: runs into something never told | KKQC7228WK5 | Action Camera, 4K60, Waterproof | 19% | 21% | 27% | 21% | 64% | no |
| Everyday: a false lead | KZQMV6XTAYY | Women's Half-Zip Fleece Pullover | 24% | 19% | 13% | 18% | 24% | no |
| Everyday: runs into nothing and came back | K7B67PMJC46 | Doorway Pull-Up Bar | 14% | 16% | 20% | 16% | 85% | yes |
| Everyday: runs into nothing and was kept | KJZKJST7GD9 | Mobile Game Grip for Android Phones | 8% | 6% | 11% | 7% | 3% | no |
| All test orders: the customer told a fact while being denied a return | K2DC4HMRVAP | Women's Lightweight Puffer Vest | 16% | 24% | 26% | 24% | 30% | no |
