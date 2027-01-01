# Report: live-test

> **PROVISIONAL: 11,662 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 5,972 of 9,410 past orders.**

Made 2027-01-01 02:20 UTC from 11,662 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.084 (-0.090 to -0.077), n = 9,941 of 3,823 customers<br>What M1 can show is limited: 186 of these orders (1.9% (1.6% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.015) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.084 (-0.091 to -0.077), n = 9,941 of 3,823 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.001 to +0.000), n = 9,941 of 3,823 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.003). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.030 to -0.020), n = 9,941 of 3,823 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.7% (82.8% to 88.1%), n = 683<br>Google minus GBM, hard twins: right twins +6.7 (+3.3 to +10.2) points, n = 683<br>Hard pairs whose other customer told of something harmless here, 445: Google 83.8% (80.1% to 87.0%), GBM 78.0% (73.9% to 81.6%).<br>Hard pairs whose other customer told of something over, and said so, 118: Google 90.7% (84.1% to 95.8%), GBM 81.4% (73.4% to 88.1%).<br>Of these, an agent answered that it does not stand in the way, 61: Google 88.5% (78.2% to 95.1%), GBM 73.8% (61.6% to 83.6%).<br>Of these, an agent did not answer that it does not stand in the way, 57: Google 93.0% (83.3% to 98.2%), GBM 89.5% (78.9% to 96.5%).<br>Hard pairs whose other customer told of somebody else's problem, 120: Google 87.5% (80.4% to 93.3%), GBM 80.0% (72.0% to 87.5%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.2 (2.9 to 3.6) points, n = 9,941 of 3,823 customers<br>Google, everyday: too high (+) or too low (-) by +3.2 (+2.9 to +3.6) points, n = 9,941 of 3,823 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.0% (69.7% to 85.6%), n = 118<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.0% (51.7% to 69.5%), n = 118<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.0 (+9.3 to +24.6) points, n = 118<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 118 pairs: 78.0% (69.7% to 85.6%) with photos, 61.0% (51.7% to 69.5%) without. The photos move Google from the wrong customer to the right one in 22 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 79 pairs remain without the 39 in which a customer's words describe another view than the picture: 77.2% (66.8% to 86.1%) with photos, 58.2% (47.2% to 68.5%) without. The photos move Google from the wrong customer to the right one in 16 pairs and from the right one to the wrong one in 1.<br>All 128 hard pairs told by photo only: 78.9% (71.0% to 85.9%) with photos, 62.5% (53.9% to 71.1%) without. The photos move Google from the wrong customer to the right one in 23 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 53.9% (45.3% to 62.3%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.001 (-0.104 to 0.110), n = 177 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.001 (-0.002 to +0.001), n = 9,941 of 3,823 customers<br>The gain is too small to matter. |

## Everyday orders: 9,941, of 3,823 customers

Orders of one customer are alike, so they tell as much as 5,993 independent orders would about the true odds, and as 8,801 about what came back.

14.1% (13.3% to 14.8%) came back. Saying that of every order would give a log loss of 0.406 (0.393 to 0.419).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.822 to 0.838) | 0.743 (0.730 to 0.756) | 0.358 (0.346 to 0.371) | 0.3 (0.2 to 0.6) | +0.2 (-0.0 to +0.5) |
| GBM | 0.840 (0.831 to 0.847) | 0.748 (0.735 to 0.762) | 0.356 (0.344 to 0.368) | 0.5 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google | 0.756 (0.745 to 0.766) | 0.723 (0.708 to 0.737) | 0.376 (0.364 to 0.388) | 3.2 (2.9 to 3.6) | +3.2 (+2.9 to +3.6) |
| GBM + Google | 0.839 (0.831 to 0.847) | 0.748 (0.734 to 0.761) | 0.356 (0.344 to 0.369) | 0.5 (0.4 to 0.8) | -0.0 (-0.3 to +0.2) |
| GBM, same formula without Google | 0.840 (0.831 to 0.847) | 0.748 (0.735 to 0.762) | 0.356 (0.344 to 0.369) | 0.4 (0.3 to 0.7) | -0.1 (-0.3 to +0.2) |
| GBM, tables only | 0.840 (0.832 to 0.847) | 0.746 (0.733 to 0.760) | 0.357 (0.345 to 0.369) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| GBM told the facts by hand | 0.841 (0.832 to 0.849) | 0.751 (0.737 to 0.764) | 0.355 (0.342 to 0.367) | 0.4 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google, tables only | 0.781 (0.770 to 0.790) | 0.726 (0.711 to 0.741) | 0.367 (0.355 to 0.380) | 1.1 (0.9 to 1.4) | +1.0 (+0.7 to +1.3) |
| Average of GBM and Google | 0.814 (0.805 to 0.822) | 0.740 (0.726 to 0.753) | 0.361 (0.349 to 0.373) | 1.7 (1.4 to 1.9) | +1.7 (+1.4 to +1.9) |
| The product's past return rate | 0.768 (0.757 to 0.779) | 0.719 (0.704 to 0.733) | 0.369 (0.356 to 0.382) | 0.3 (0.2 to 0.6) | +0.1 (-0.3 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.808 (0.795 to 0.820) | 0.317 (0.305 to 0.330) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.012 to -0.007) | -0.005 (-0.008 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.074 (+0.067 to +0.081) | +0.021 (+0.013 to +0.027) | -0.017 (-0.021 to -0.013) |
| Regression minus GBM + Google | -0.009 (-0.012 to -0.006) | -0.005 (-0.008 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.084 (+0.077 to +0.090) | +0.025 (+0.019 to +0.032) | -0.019 (-0.023 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.001) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.083 (-0.089 to -0.077) | -0.025 (-0.031 to -0.020) | +0.019 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 16.0% (15.2% to 16.7%) | 28.4% (27.6% to 29.3%) | 46.9% (45.9% to 47.9%) |
| GBM | 16.6% (15.9% to 17.3%) | 29.0% (28.2% to 30.0%) | 47.9% (46.9% to 48.8%) |
| Google | 14.5% (13.7% to 15.2%) | 26.3% (25.4% to 27.4%) | 44.1% (43.1% to 45.2%) |
| GBM + Google | 16.8% (16.0% to 17.5%) | 29.1% (28.2% to 30.0%) | 47.9% (46.9% to 48.8%) |
| GBM, same formula without Google | 16.6% (15.9% to 17.3%) | 29.0% (28.2% to 30.0%) | 47.9% (46.9% to 48.8%) |
| GBM, tables only | 16.3% (15.6% to 17.1%) | 28.7% (27.9% to 29.6%) | 47.4% (46.4% to 48.4%) |
| GBM told the facts by hand | 16.9% (16.2% to 17.6%) | 29.2% (28.3% to 30.1%) | 48.1% (47.1% to 49.0%) |
| Google, tables only | 15.2% (14.4% to 15.9%) | 26.8% (25.8% to 27.7%) | 44.8% (43.8% to 45.9%) |
| Average of GBM and Google | 16.2% (15.5% to 16.9%) | 27.9% (27.1% to 28.9%) | 46.5% (45.6% to 47.6%) |
| The product's past return rate | 13.2% (12.5% to 13.9%) | 24.7% (23.7% to 25.6%) | 43.4% (42.4% to 44.4%) |
| True odds (the ceiling) | 25.2% (24.8% to 25.7%) | 39.4% (38.7% to 40.1%) | 56.9% (56.2% to 57.6%) |

## Twin orders: 1,721, of 1,721 customers

25.6% (23.6% to 27.5%) came back. Saying that of every order would give a log loss of 0.569 (0.548 to 0.589).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.543 (0.513 to 0.571) | 0.644 (0.617 to 0.671) | 0.574 (0.541 to 0.608) | 8.5 (8.1 to 9.1) | -8.5 (-9.0 to -8.0) |
| GBM | 0.676 (0.652 to 0.700) | 0.684 (0.657 to 0.712) | 0.543 (0.512 to 0.575) | 6.8 (6.3 to 7.3) | -6.8 (-7.3 to -6.3) |
| Google | 0.661 (0.635 to 0.685) | 0.670 (0.643 to 0.698) | 0.603 (0.576 to 0.632) | 8.6 (7.9 to 9.8) | +8.6 (+7.5 to +9.6) |
| GBM + Google | 0.717 (0.695 to 0.738) | 0.696 (0.669 to 0.723) | 0.533 (0.503 to 0.562) | 5.9 (5.4 to 6.4) | -5.9 (-6.4 to -5.4) |
| GBM, same formula without Google | 0.676 (0.652 to 0.700) | 0.684 (0.657 to 0.712) | 0.544 (0.513 to 0.576) | 7.0 (6.5 to 7.5) | -7.0 (-7.5 to -6.5) |
| GBM, tables only | 0.549 (0.518 to 0.578) | 0.641 (0.613 to 0.667) | 0.578 (0.543 to 0.612) | 8.8 (8.4 to 9.4) | -8.8 (-9.3 to -8.3) |
| GBM told the facts by hand | 0.799 (0.781 to 0.815) | 0.727 (0.700 to 0.755) | 0.506 (0.480 to 0.531) | 1.6 (1.1 to 2.1) | -1.6 (-2.1 to -1.1) |
| Google, tables only | 0.534 (0.502 to 0.565) | 0.636 (0.609 to 0.663) | 0.576 (0.542 to 0.609) | 7.2 (6.7 to 7.9) | -6.7 (-7.3 to -6.2) |
| Average of GBM and Google | 0.712 (0.689 to 0.734) | 0.690 (0.662 to 0.716) | 0.527 (0.502 to 0.550) | 2.7 (2.2 to 3.4) | +0.9 (+0.2 to +1.6) |
| The product's past return rate | 0.497 (0.467 to 0.527) | 0.625 (0.597 to 0.652) | 0.583 (0.548 to 0.618) | 8.9 (8.4 to 9.4) | -8.9 (-9.4 to -8.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.784 (0.760 to 0.809) | 0.467 (0.440 to 0.493) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.133 (-0.149 to -0.119) | -0.040 (-0.054 to -0.027) | +0.031 (+0.024 to +0.039) |
| Regression minus Google | -0.118 (-0.150 to -0.087) | -0.026 (-0.055 to +0.004) | -0.029 (-0.063 to +0.005) |
| Regression minus GBM + Google | -0.173 (-0.191 to -0.158) | -0.052 (-0.068 to -0.036) | +0.042 (+0.033 to +0.051) |
| GBM minus Google | +0.015 (-0.013 to +0.042) | +0.014 (-0.012 to +0.040) | -0.060 (-0.091 to -0.030) |
| GBM minus GBM + Google | -0.041 (-0.046 to -0.036) | -0.012 (-0.017 to -0.007) | +0.011 (+0.007 to +0.014) |
| Google minus GBM + Google | -0.056 (-0.080 to -0.032) | -0.026 (-0.047 to -0.004) | +0.071 (+0.043 to +0.099) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.8% (7.9% to 9.8%) | 17.5% (16.2% to 18.7%) | 31.4% (30.0% to 32.8%) |
| GBM | 10.1% (9.3% to 10.9%) | 19.9% (18.5% to 20.9%) | 36.2% (34.7% to 37.5%) |
| Google | 8.4% (7.6% to 9.2%) | 17.4% (16.3% to 18.4%) | 32.2% (30.7% to 33.5%) |
| GBM + Google | 10.7% (9.9% to 11.6%) | 20.1% (19.0% to 21.2%) | 37.1% (35.6% to 38.4%) |
| GBM, same formula without Google | 10.1% (9.3% to 10.9%) | 19.9% (18.5% to 20.9%) | 36.2% (34.7% to 37.5%) |
| GBM, tables only | 8.7% (7.8% to 9.5%) | 17.4% (16.0% to 18.6%) | 31.9% (30.5% to 33.4%) |
| GBM told the facts by hand | 11.7% (11.1% to 12.4%) | 22.8% (21.8% to 23.7%) | 39.9% (38.6% to 41.2%) |
| Google, tables only | 8.5% (7.6% to 9.5%) | 17.3% (16.0% to 18.4%) | 32.3% (30.8% to 33.7%) |
| Average of GBM and Google | 11.2% (10.4% to 11.9%) | 19.8% (18.7% to 20.9%) | 34.5% (33.1% to 35.8%) |
| The product's past return rate | 8.6% (8.0% to 9.2%) | 16.6% (15.8% to 17.4%) | 30.4% (29.1% to 31.6%) |
| True odds (the ceiling) | 14.7% (14.2% to 15.1%) | 26.7% (26.0% to 27.4%) | 46.3% (45.4% to 47.2%) |

## Twins: 860 pairs, 683 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 683 | All pairs, 860 | The other customer told something that is no problem with this product, 445 | The other customer told only of something that is over, and said so, 118 | The other customer told only of somebody else's problem, 120 | The other customer told nothing on the subject, 177 |
|---|---|---|---|---|---|---|
| Regression | 53.9% (50.1% to 57.7%) | 50.9% (47.6% to 54.3%) | 53.0% (48.3% to 57.6%) | 55.9% (45.8% to 65.2%) | 55.0% (45.8% to 63.6%) | 39.6% (32.2% to 46.9%) |
| GBM | 78.9% (75.7% to 81.8%) | 74.8% (71.8% to 77.8%) | 78.0% (73.9% to 81.8%) | 81.4% (73.4% to 88.1%) | 80.0% (72.0% to 86.7%) | 58.8% (51.4% to 65.8%) |
| Google | 85.7% (82.8% to 88.1%) | 85.2% (82.7% to 87.6%) | 83.8% (80.1% to 87.2%) | 90.7% (84.1% to 95.8%) | 87.5% (80.4% to 92.5%) | 83.6% (77.5% to 89.3%) |
| GBM + Google | 85.8% (83.0% to 88.3%) | 83.4% (80.7% to 85.7%) | 84.7% (81.1% to 87.8%) | 86.4% (79.1% to 92.4%) | 89.2% (82.3% to 94.2%) | 74.0% (67.1% to 80.2%) |
| GBM, same formula without Google | 78.9% (75.7% to 81.8%) | 74.8% (71.8% to 77.8%) | 78.0% (73.9% to 81.8%) | 81.4% (73.4% to 88.1%) | 80.0% (72.0% to 86.7%) | 58.8% (51.4% to 65.8%) |
| GBM, tables only | 53.9% (50.1% to 57.7%) | 50.2% (46.9% to 53.6%) | 51.5% (46.7% to 56.2%) | 60.2% (50.0% to 68.6%) | 56.7% (46.7% to 65.8%) | 36.2% (29.4% to 43.5%) |
| GBM told the facts by hand | 94.0% (92.0% to 95.8%) | 93.7% (91.9% to 95.3%) | 97.1% (95.1% to 98.4%) | 78.0% (69.5% to 84.8%) | 98.3% (94.1% to 100.0%) | 92.7% (87.8% to 96.0%) |
| Google, tables only | 55.0% (51.2% to 58.9%) | 52.1% (48.8% to 55.6%) | 52.1% (47.5% to 56.7%) | 63.6% (54.6% to 72.0%) | 57.5% (48.3% to 66.0%) | 40.7% (33.3% to 48.6%) |
| Average of GBM and Google | 87.5% (84.9% to 90.0%) | 86.5% (84.1% to 88.7%) | 85.8% (82.3% to 89.0%) | 91.5% (85.1% to 96.6%) | 90.0% (83.3% to 95.0%) | 82.5% (76.2% to 88.1%) |
| The product's past return rate | 50.0% (46.3% to 53.7%) | 50.0% (46.7% to 53.3%) | 50.0% (45.4% to 54.6%) | 50.0% (41.1% to 58.9%) | 50.0% (41.2% to 58.8%) | 50.0% (42.7% to 57.3%) |
| True odds (the ceiling) | 97.8% (96.4% to 98.8%) | 97.9% (96.7% to 98.8%) | 98.2% (96.5% to 99.3%) | 99.2% (95.4% to 100.0%) | 95.0% (89.5% to 98.3%) | 98.3% (95.1% to 100.0%) |
| Google, no photos | 82.4% (79.4% to 85.2%) | 81.4% (78.7% to 84.0%) | 80.2% (76.3% to 83.7%) | 89.0% (82.1% to 94.1%) | 84.2% (76.6% to 90.8%) | 77.4% (70.7% to 83.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.3% to 53.8%) | 50.1% (46.8% to 53.4%) |
| More returns refused | 49.9% (46.2% to 53.7%) | 50.0% (46.7% to 53.3%) |
| More text by the customer | 51.3% (47.6% to 55.2%) | 50.6% (47.3% to 54.0%) |
| More conversations | 49.6% (45.9% to 53.4%) | 49.4% (46.1% to 52.8%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 186 | 0.70 (0.58 to 0.79) | 0.72 (0.61 to 0.80) | 0.34 (0.18 to 0.48) | 0.73 (0.63 to 0.81) |
| Runs into something told in words only | 157 | 0.68 (0.55 to 0.79) | 0.70 (0.57 to 0.79) | 0.28 (0.12 to 0.43) | 0.70 (0.57 to 0.80) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 25 | 0.71 (0.40 to 0.88) | 0.76 (0.49 to 0.92) | 0.65 (0.34 to 0.82) | 0.80 (0.57 to 0.93) |
| Runs into something never told | 261 | 0.76 (0.70 to 0.82) | 0.77 (0.71 to 0.82) | 0.72 (0.65 to 0.78) | 0.77 (0.71 to 0.82) |
| Runs into nothing | 9,494 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 837 | 0.84 (0.82 to 0.87) | 0.84 (0.82 to 0.87) | 0.72 (0.68 to 0.76) | 0.84 (0.81 to 0.87) |
| Last contact by email | 3,532 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| Last contact by chat | 2,466 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.74 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by phone | 3,943 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,684 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 2,683 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 2,836 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,738 | 0.87 (0.85 to 0.88) | 0.88 (0.86 to 0.89) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 2,024 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.85 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 44 | 0.66 (0.43 to 0.82) | 0.74 (0.53 to 0.87) | 0.57 (0.33 to 0.76) | 0.74 (0.51 to 0.87) |
| Never denied a return | 7,917 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,058 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 16 | 0.56 (-0.01 to 0.88) | 0.71 (0.23 to 0.95) | 0.82 (0.51 to 0.98) | 0.74 (0.32 to 0.96) |
| No approved return left unsent | 7,883 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.83 to 0.84) |
| Customer for less than a year | 1,259 | 0.77 (0.73 to 0.79) | 0.77 (0.74 to 0.80) | 0.71 (0.67 to 0.74) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 8,682 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 598 | 0.70 (0.65 to 0.74) | 0.73 (0.69 to 0.77) | 0.61 (0.55 to 0.65) | 0.73 (0.69 to 0.77) |
| On sale for 3 months or more | 9,343 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 6,099 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 3,842 | 0.85 (0.83 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 792 | 75.5% (72.3% to 78.6%) | 648 | 86.9% (84.1% to 89.5%) | 81.5% (78.3% to 84.3%) |
| told by photo only | 181 | 44.2% (37.2% to 51.5%) | 177 | 77.4% (70.6% to 83.6%) | 49.1% (41.8% to 56.5%) |
| told in words and by photo | 59 | 78.0% (65.9% to 88.3%) | 35 | 94.3% (81.4% to 100.0%) | 80.0% (64.1% to 91.4%) |
| never told | 254 | 2.0% (0.4% to 4.5%) | 0 | - | - |
| told less than 3 months ago | 71 | 70.4% (58.8% to 81.4%) | 38 | 94.7% (82.7% to 100.0%) | 79.0% (63.6% to 92.1%) |
| told 3 to 12 months ago | 232 | 72.4% (66.1% to 78.6%) | 193 | 88.6% (83.3% to 92.8%) | 72.0% (65.3% to 78.8%) |
| told 1 to 2 years ago | 230 | 70.4% (64.2% to 76.5%) | 195 | 84.6% (78.9% to 89.2%) | 80.5% (74.4% to 85.6%) |
| told more than 2 years ago | 499 | 68.9% (64.7% to 72.9%) | 434 | 83.2% (79.4% to 86.6%) | 73.0% (68.4% to 77.0%) |
| told by email | 403 | 67.5% (62.7% to 72.1%) | 346 | 84.1% (79.9% to 87.9%) | 70.8% (65.8% to 75.4%) |
| told by chat | 290 | 65.9% (60.1% to 71.4%) | 233 | 84.1% (78.9% to 88.4%) | 71.7% (65.6% to 77.2%) |
| told by phone | 339 | 77.0% (72.2% to 81.7%) | 281 | 87.5% (83.2% to 91.1%) | 82.2% (77.3% to 86.5%) |
| told no fact while being denied a return | 978 | 69.9% (66.9% to 73.0%) | 813 | 85.6% (83.0% to 87.8%) | 74.7% (71.6% to 77.6%) |
| told a fact while being denied a return | 54 | 74.1% (61.1% to 85.2%) | 47 | 78.7% (65.1% to 89.4%) | 76.6% (62.8% to 87.2%) |
| told no fact about a return approved but never sent | 1,015 | 70.3% (67.4% to 73.2%) | 847 | 85.7% (83.2% to 88.0%) | 74.6% (71.6% to 77.5%) |
| told a fact about a return approved but never sent (few) | 17 | 58.8% (35.2% to 83.3%) | 13 | 53.8% (23.1% to 76.9%) | 84.6% (57.8% to 100.0%) |
| 1 conversation | 169 | 74.0% (66.7% to 80.5%) | 150 | 87.3% (81.1% to 92.0%) | 80.0% (72.9% to 86.0%) |
| 2 or 3 conversations | 329 | 73.6% (68.2% to 78.0%) | 299 | 83.3% (78.6% to 87.6%) | 72.2% (66.9% to 77.3%) |
| 4 to 7 conversations | 321 | 68.5% (63.1% to 73.8%) | 265 | 86.4% (81.8% to 90.6%) | 78.5% (73.2% to 83.4%) |
| 8 or more conversations | 213 | 64.3% (57.3% to 70.9%) | 146 | 84.9% (78.2% to 90.4%) | 67.8% (59.9% to 74.9%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 80 | 8.8% (3.6% to 17.0%) | 46 | 67.4% (53.0% to 80.4%) | 87.0% (74.3% to 95.7%) | 171 | 1.2% (0.0% to 6.3%) |
| petite | 70 | 61.4% (49.5% to 73.0%) | 51 | 86.3% (74.3% to 94.1%) | 68.6% (55.0% to 80.4%) | 88 | 9.1% (3.4% to 17.0%) |
| tall | 66 | 62.1% (49.2% to 74.2%) | 43 | 79.1% (64.8% to 90.7%) | 76.7% (62.3% to 88.4%) | 56 | 1.8% (0.0% to 9.5%) |
| iphone_home | 55 | 78.2% (65.6% to 89.1%) | 50 | 86.0% (73.8% to 96.0%) | 96.0% (86.5% to 100.0%) | 85 | 1.2% (0.0% to 6.4%) |
| hates_assembly | 47 | 55.3% (40.4% to 68.6%) | 46 | 76.1% (62.1% to 87.0%) | 69.6% (55.2% to 82.6%) | 19 | 0.0% (0.0% to 16.8%) |
| hates_synthetics | 45 | 73.3% (58.8% to 85.4%) | 37 | 91.9% (78.7% to 100.0%) | 86.5% (72.0% to 97.3%) | 113 | 4.4% (0.9% to 9.9%) |
| android_home | 44 | 88.6% (76.0% to 97.7%) | 39 | 92.3% (79.7% to 100.0%) | 97.4% (86.8% to 100.0%) | 63 | 0.0% (0.0% to 6.0%) |
| wide_feet | 43 | 100.0% (91.4% to 100.0%) | 31 | 90.3% (75.1% to 100.0%) | 61.3% (41.9% to 77.4%) | 49 | 8.2% (0.0% to 19.3%) |
| wool_itch | 42 | 92.9% (81.0% to 100.0%) | 31 | 93.5% (79.3% to 100.0%) | 58.1% (40.8% to 77.4%) | 90 | 1.1% (0.0% to 6.0%) |
| no_apps | 37 | 94.6% (82.3% to 100.0%) | 37 | 100.0% (90.6% to 100.0%) | 97.3% (86.2% to 100.0%) | 26 | 3.9% (0.0% to 18.9%) |
| tiny_counter | 33 | 57.6% (40.8% to 75.8%) | 31 | 71.0% (53.4% to 87.1%) | 67.7% (50.1% to 83.9%) | 38 | 2.6% (0.0% to 13.5%) |
| partner_vetoes (few) | 30 | 30.0% (13.8% to 48.1%) | 21 | 90.5% (71.1% to 100.0%) | 76.2% (54.9% to 95.2%) | 64 | 0.0% (0.0% to 6.5%) |
| vegan (few) | 29 | 93.1% (78.0% to 100.0%) | 19 | 100.0% (83.2% to 100.0%) | 100.0% (83.2% to 100.0%) | 48 | 8.3% (2.1% to 19.6%) |
| between_sizes (few) | 28 | 64.3% (45.8% to 82.1%) | 24 | 75.0% (55.1% to 91.7%) | 70.8% (50.8% to 87.5%) | 87 | 11.5% (4.9% to 20.6%) |
| sleeps_hot (few) | 26 | 96.2% (81.1% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 75.0% (54.2% to 91.7%) | 15 | 6.7% (0.0% to 29.8%) |
| small_hands (few) | 26 | 76.9% (58.0% to 92.3%) | 25 | 88.0% (70.0% to 100.0%) | 64.0% (44.5% to 84.0%) | 12 | 0.0% (0.0% to 24.2%) |
| helps_parent (few) | 25 | 12.0% (0.0% to 30.0%) | 23 | 56.5% (36.8% to 74.4%) | 56.5% (34.8% to 74.4%) | 50 | 2.0% (0.0% to 10.5%) |
| low_sugar (few) | 25 | 88.0% (70.0% to 100.0%) | 20 | 100.0% (83.9% to 100.0%) | 70.0% (48.1% to 90.0%) | 27 | 0.0% (0.0% to 13.8%) |
| no_drilling (few) | 25 | 100.0% (86.7% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 78.3% (58.1% to 95.7%) | 26 | 0.0% (0.0% to 12.9%) |
| induction_hob (few) | 23 | 100.0% (85.7% to 100.0%) | 22 | 100.0% (85.1% to 100.0%) | 59.1% (36.4% to 81.8%) | 30 | 0.0% (0.0% to 11.7%) |
| fragrance_sensitive (few) | 20 | 95.0% (76.4% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 62.5% (37.5% to 81.5%) | 23 | 0.0% (0.0% to 16.1%) |
| no_plastic_food (few) | 18 | 100.0% (82.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 88.2% (65.7% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| back_injury (few) | 17 | 88.2% (65.7% to 100.0%) | 16 | 81.2% (57.0% to 100.0%) | 56.2% (31.2% to 76.9%) | 22 | 9.1% (0.0% to 27.8%) |
| nickel_allergy (few) | 17 | 94.1% (73.0% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (30.1% to 80.0%) | 12 | 0.0% (0.0% to 24.2%) |
| no_outdoor_space (few) | 17 | 100.0% (81.6% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 84.6% (57.8% to 100.0%) | 20 | 0.0% (0.0% to 16.1%) |
| big_dog (few) | 15 | 86.7% (62.1% to 100.0%) | 14 | 71.4% (42.9% to 92.9%) | 64.3% (35.7% to 85.7%) | 18 | 0.0% (0.0% to 19.4%) |
| heavy_chewer (few) | 14 | 71.4% (42.9% to 92.9%) | 14 | 85.7% (60.1% to 100.0%) | 57.1% (28.6% to 85.7%) | 21 | 4.8% (0.0% to 22.7%) |
| low_vision (few) | 14 | 78.6% (52.4% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 61.5% (35.5% to 84.6%) | 20 | 0.0% (0.0% to 16.8%) |
| gluten_free (few) | 13 | 100.0% (77.2% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 83.3% (55.2% to 100.0%) | 20 | 0.0% (0.0% to 16.1%) |
| old_wiring (few) | 13 | 38.5% (15.4% to 64.5%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 15 | 13.3% (0.0% to 37.9%) |
| picky_cat (few) | 13 | 53.8% (29.1% to 84.6%) | 12 | 75.0% (46.8% to 100.0%) | 83.3% (55.2% to 100.0%) | 16 | 12.5% (0.0% to 37.0%) |
| small_apartment (few) | 13 | 76.9% (49.7% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 91.7% (64.6% to 100.0%) | 25 | 4.0% (0.0% to 19.5%) |
| one_event (few) | 12 | 16.7% (0.0% to 44.8%) | 12 | 75.0% (46.8% to 100.0%) | 41.7% (16.7% to 75.0%) | 26 | 0.0% (0.0% to 14.3%) |
| narrow_feet (few) | 11 | 72.7% (43.4% to 100.0%) | 11 | 81.8% (52.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 25 | 4.0% (0.0% to 19.6%) |
| noise_sensitive (few) | 9 | 77.8% | 8 | 87.5% | 62.5% | 17 | 0.0% (0.0% to 19.4%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 8 | 12.5% |
| mouthing_toddler (few) | 8 | 50.0% | 8 | 62.5% | 75.0% | 17 | 0.0% (0.0% to 21.5%) |
| big_head (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| no_caffeine (few) | 5 | 80.0% | 5 | 60.0% | 80.0% | 7 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 8 | 37.5% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 11 | 0.0% (0.0% to 25.9%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 11 | 9.1% (0.0% to 37.7%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 7 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 9,434 | 171 | 0.947 (0.930 to 0.962) | 58.5% (50.4% to 66.1%) | 1.0% (0.8% to 1.3%) |
| twins | 1,721 | 861 | 0.930 (0.918 to 0.942) | 72.5% (69.2% to 75.5%) | 2.8% (1.7% to 4.1%) |

### What the photos add

Everyday orders with a photo in view, 3,842: ranking score 0.763 (0.746 to 0.779) with photos, 0.773 (0.757 to 0.788) without, difference -0.010 (-0.015 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 648 | 86.9% (84.1% to 89.5%) | 86.9% (84.1% to 89.5%) | +0.0 (-0.9 to +0.9) |
| told by photo only | 177 | 77.4% (70.6% to 83.6%) | 58.8% (51.4% to 66.1%) | +18.6 (+11.9 to +25.4) |
| told in words and by photo | 35 | 94.3% (81.4% to 100.0%) | 94.3% (81.4% to 100.0%) | +0.0 (-11.5 to +11.5) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 238 | 177 | +0.00 (-0.11 to +0.10) | -0.01 (-0.09 to +0.08) | -0.05 (-0.13 to +0.04) |
| twins, over or somebody else's, against all others | 238 | 622 | -0.09 (-0.17 to -0.01) | -0.08 (-0.14 to -0.01) | -0.11 (-0.18 to -0.04) |
| twins, over | 118 | 177 | -0.01 (-0.15 to +0.12) | +0.04 (-0.05 to +0.13) | -0.04 (-0.12 to +0.05) |
| twins, somebody else's | 120 | 177 | +0.01 (-0.11 to +0.13) | -0.05 (-0.16 to +0.06) | -0.05 (-0.16 to +0.05) |
| twins, no problem with this product | 445 | 177 | +0.12 (+0.02 to +0.21) | +0.09 (+0.01 to +0.18) | +0.08 (-0.00 to +0.17) |
| everyday, any | 776 | 8233 | +0.08 (+0.02 to +0.14) | +0.03 (-0.01 to +0.07) | +0.03 (-0.01 to +0.08) |
| everyday, over | 29 | 8233 | +0.16 (-0.06 to +0.39) | +0.24 (+0.07 to +0.42) | +0.19 (+0.04 to +0.34) |
| everyday, no problem with this product | 751 | 8233 | +0.08 (+0.03 to +0.14) | +0.03 (-0.01 to +0.07) | +0.03 (-0.01 to +0.08) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 11,664 | 0 | 0 | 81,583,238 | 5,330 | 41,510 | 0.63 |
| test | tables | 11,664 | 0 | 0 | 48,830,968 | 3,312 | 25,240 | 0.48 |
| test | no_photos | 4,530 | 0 | 0 | 41,534,813 | 7,898 | 39,870 | 0.58 |
| past | messy | 5,972 | 0 | 0 | 25,391,639 | 3,218 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KQ8AB7443BE | Indoor Herb Garden Kit with Grow Light | 24% | 21% | 46% | 23% | 46% | yes |
| Twins: told by photo only | K8NY24PBFSC | Solid Maple Kitchen Island | 18% | 20% | 31% | 20% | 75% | yes |
| Twins: told something that is no problem with this product | KZMWHS67HMC | Women's Tall Bootcut Jeans | 26% | 23% | 20% | 21% | 10% | no |
| Twins: told only old news or somebody else's problem | KTV9VXQK3B3 | Electric Standing Desk, 55 x 28 in | 13% | 12% | 15% | 12% | 4% | no |
| Twins: told nothing on the subject | K3HGKNNVYK6 | Wireless All-in-One Inkjet Printer | 10% | 9% | 15% | 10% | 6% | no |
| Everyday: runs into something told in words | K4M6RG9JAT5 | Men's Shawl Collar Tuxedo Jacket | 44% | 42% | 42% | 41% | 82% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 25% | 31% | yes |
| Everyday: runs into something never told | K6B87P5HHHX | Women's Pleated Midi Skirt, Elastic Waist | 23% | 25% | 26% | 24% | 61% | no |
| Everyday: a false lead | KR5FAVWJT7Y | USB-C and Lightning Wall Charger, 30 W | 14% | 11% | 13% | 11% | 12% | no |
| Everyday: runs into nothing and came back | K7B67PMJC46 | Doorway Pull-Up Bar | 14% | 16% | 20% | 16% | 85% | yes |
| Everyday: runs into nothing and was kept | KSKVR7T4GTZ | 14K Gold Pendant Necklace, 18 in Chain | 10% | 9% | 11% | 9% | 6% | no |
| All test orders: the customer told a fact while being denied a return | K2DC4HMRVAP | Women's Lightweight Puffer Vest | 16% | 24% | 26% | 24% | 30% | no |
