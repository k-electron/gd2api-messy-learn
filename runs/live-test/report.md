# Report: live-test

> **PROVISIONAL: 12,543 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 6,456 of 9,410 past orders.**

Made 2027-01-01 10:48 UTC from 12,543 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.089 to -0.076), n = 10,683 of 3,951 customers<br>What M1 can show is limited: 198 of these orders (1.8% (1.6% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.011 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.083 (-0.090 to -0.076), n = 10,683 of 3,951 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 10,683 of 3,951 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.002). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.029 to -0.020), n = 10,683 of 3,951 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.8% (83.0% to 88.4%), n = 730<br>Google minus GBM, hard twins: right twins +7.4 (+4.1 to +10.7) points, n = 730<br>Hard pairs whose other customer told of something harmless here, 476: Google 83.6% (80.0% to 87.0%), GBM 76.9% (72.9% to 80.7%).<br>Hard pairs whose other customer told of something over, and said so, 127: Google 91.3% (85.2% to 96.1%), GBM 81.9% (74.3% to 88.2%).<br>Of these, an agent answered that it does not stand in the way, 66: Google 89.4% (79.7% to 95.5%), GBM 74.2% (62.6% to 84.9%).<br>Of these, an agent did not answer that it does not stand in the way, 61: Google 93.4% (84.3% to 98.4%), GBM 90.2% (80.2% to 96.7%).<br>Hard pairs whose other customer told of somebody else's problem, 127: Google 88.2% (81.4% to 93.7%), GBM 80.3% (72.5% to 86.6%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.2 (2.9 to 3.5) points, n = 10,683 of 3,951 customers<br>Google, everyday: too high (+) or too low (-) by +3.2 (+2.9 to +3.5) points, n = 10,683 of 3,951 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 79.2% (71.3% to 85.6%), n = 125<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.6% (52.8% to 70.4%), n = 125<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.6 (+10.2 to +25.6) points, n = 125<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 125 pairs: 79.2% (71.3% to 85.6%) with photos, 61.6% (52.8% to 70.4%) without. The photos move Google from the wrong customer to the right one in 24 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 85 pairs remain without the 40 in which a customer's words describe another view than the picture: 78.8% (69.0% to 87.1%) with photos, 58.8% (48.2% to 69.4%) without. The photos move Google from the wrong customer to the right one in 18 pairs and from the right one to the wrong one in 1.<br>All 136 hard pairs told by photo only: 80.2% (72.7% to 86.8%) with photos, 62.5% (54.1% to 70.6%) without. The photos move Google from the wrong customer to the right one in 26 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.0% (45.7% to 62.2%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.013 (-0.084 to 0.111), n = 200 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 10,683 of 3,951 customers<br>The gain is too small to matter. |

## Everyday orders: 10,683, of 3,951 customers

Orders of one customer are alike, so they tell as much as 6,317 independent orders would about the true odds, and as 9,459 about what came back.

14.0% (13.4% to 14.8%) came back. Saying that of every order would give a log loss of 0.406 (0.393 to 0.419).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.822 to 0.838) | 0.745 (0.732 to 0.758) | 0.357 (0.345 to 0.369) | 0.3 (0.2 to 0.6) | +0.2 (+0.0 to +0.5) |
| GBM | 0.839 (0.831 to 0.847) | 0.749 (0.736 to 0.763) | 0.355 (0.344 to 0.367) | 0.5 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google | 0.757 (0.746 to 0.767) | 0.724 (0.710 to 0.738) | 0.375 (0.363 to 0.387) | 3.2 (2.9 to 3.5) | +3.2 (+2.9 to +3.5) |
| GBM + Google | 0.839 (0.831 to 0.847) | 0.749 (0.736 to 0.763) | 0.355 (0.344 to 0.367) | 0.5 (0.4 to 0.8) | +0.1 (-0.1 to +0.3) |
| GBM, same formula without Google | 0.839 (0.831 to 0.847) | 0.749 (0.736 to 0.763) | 0.355 (0.344 to 0.367) | 0.5 (0.3 to 0.7) | +0.1 (-0.2 to +0.3) |
| GBM, tables only | 0.840 (0.832 to 0.847) | 0.748 (0.735 to 0.761) | 0.356 (0.344 to 0.368) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| GBM told the facts by hand | 0.841 (0.833 to 0.848) | 0.752 (0.739 to 0.765) | 0.354 (0.342 to 0.366) | 0.4 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google, tables only | 0.781 (0.772 to 0.791) | 0.727 (0.713 to 0.741) | 0.366 (0.354 to 0.378) | 1.1 (0.9 to 1.4) | +1.0 (+0.8 to +1.3) |
| Average of GBM and Google | 0.814 (0.805 to 0.822) | 0.741 (0.728 to 0.755) | 0.360 (0.349 to 0.372) | 1.7 (1.4 to 1.9) | +1.7 (+1.4 to +1.9) |
| The product's past return rate | 0.767 (0.757 to 0.778) | 0.720 (0.706 to 0.734) | 0.368 (0.356 to 0.380) | 0.2 (0.1 to 0.5) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.797 to 0.822) | 0.315 (0.303 to 0.328) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.011 to -0.006) | -0.004 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.067 to +0.081) | +0.021 (+0.015 to +0.028) | -0.018 (-0.022 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.011 to -0.006) | -0.004 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.082 (+0.076 to +0.089) | +0.026 (+0.019 to +0.032) | -0.020 (-0.024 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.000 (-0.000 to +0.000) |
| Google minus GBM + Google | -0.082 (-0.088 to -0.076) | -0.026 (-0.032 to -0.020) | +0.020 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 16.0% (15.2% to 16.7%) | 28.4% (27.6% to 29.3%) | 46.8% (45.9% to 47.8%) |
| GBM | 16.6% (15.9% to 17.2%) | 29.1% (28.2% to 29.9%) | 47.7% (46.7% to 48.7%) |
| Google | 14.3% (13.6% to 15.0%) | 26.1% (25.2% to 27.1%) | 44.0% (42.9% to 44.9%) |
| GBM + Google | 16.7% (16.0% to 17.3%) | 29.0% (28.1% to 29.9%) | 47.7% (46.8% to 48.7%) |
| GBM, same formula without Google | 16.6% (15.9% to 17.2%) | 29.1% (28.2% to 29.9%) | 47.7% (46.7% to 48.7%) |
| GBM, tables only | 16.3% (15.6% to 17.1%) | 28.7% (27.9% to 29.6%) | 47.2% (46.3% to 48.2%) |
| GBM told the facts by hand | 16.8% (16.2% to 17.5%) | 29.1% (28.4% to 30.1%) | 48.0% (46.9% to 48.9%) |
| Google, tables only | 15.1% (14.4% to 15.7%) | 26.7% (25.8% to 27.6%) | 44.7% (43.7% to 45.8%) |
| Average of GBM and Google | 16.0% (15.3% to 16.7%) | 27.8% (27.0% to 28.7%) | 46.4% (45.5% to 47.4%) |
| The product's past return rate | 13.1% (12.4% to 13.8%) | 24.4% (23.5% to 25.3%) | 43.1% (42.1% to 44.1%) |
| True odds (the ceiling) | 25.2% (24.7% to 25.7%) | 39.3% (38.6% to 39.9%) | 56.7% (56.1% to 57.4%) |

## Twin orders: 1,860, of 1,860 customers

25.5% (23.8% to 27.4%) came back. Saying that of every order would give a log loss of 0.568 (0.549 to 0.588).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.546 (0.518 to 0.574) | 0.643 (0.615 to 0.670) | 0.576 (0.542 to 0.608) | 8.5 (8.0 to 9.0) | -8.4 (-8.9 to -7.9) |
| GBM | 0.677 (0.653 to 0.699) | 0.681 (0.654 to 0.708) | 0.545 (0.515 to 0.575) | 6.7 (6.2 to 7.2) | -6.7 (-7.2 to -6.2) |
| Google | 0.659 (0.636 to 0.682) | 0.667 (0.641 to 0.694) | 0.606 (0.580 to 0.632) | 8.6 (8.0 to 9.7) | +8.6 (+7.6 to +9.6) |
| GBM + Google | 0.721 (0.700 to 0.741) | 0.695 (0.667 to 0.721) | 0.532 (0.504 to 0.561) | 5.5 (5.0 to 6.0) | -5.5 (-6.0 to -5.0) |
| GBM, same formula without Google | 0.677 (0.653 to 0.699) | 0.681 (0.654 to 0.708) | 0.545 (0.515 to 0.576) | 6.8 (6.4 to 7.3) | -6.8 (-7.3 to -6.4) |
| GBM, tables only | 0.552 (0.524 to 0.580) | 0.639 (0.611 to 0.666) | 0.579 (0.545 to 0.612) | 8.8 (8.3 to 9.2) | -8.7 (-9.2 to -8.3) |
| GBM told the facts by hand | 0.799 (0.783 to 0.815) | 0.722 (0.694 to 0.748) | 0.508 (0.484 to 0.534) | 1.6 (1.1 to 2.1) | -1.5 (-2.0 to -1.1) |
| Google, tables only | 0.534 (0.505 to 0.565) | 0.633 (0.605 to 0.660) | 0.578 (0.545 to 0.611) | 7.2 (6.7 to 7.8) | -6.7 (-7.2 to -6.1) |
| Average of GBM and Google | 0.711 (0.690 to 0.733) | 0.686 (0.659 to 0.713) | 0.529 (0.505 to 0.553) | 2.7 (2.2 to 3.4) | +0.9 (+0.3 to +1.6) |
| The product's past return rate | 0.499 (0.470 to 0.527) | 0.624 (0.597 to 0.651) | 0.584 (0.550 to 0.617) | 8.8 (8.4 to 9.3) | -8.8 (-9.3 to -8.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.781 (0.757 to 0.805) | 0.469 (0.443 to 0.495) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.131 (-0.145 to -0.116) | -0.038 (-0.050 to -0.026) | +0.031 (+0.024 to +0.038) |
| Regression minus Google | -0.113 (-0.141 to -0.085) | -0.024 (-0.053 to +0.005) | -0.030 (-0.062 to +0.001) |
| Regression minus GBM + Google | -0.175 (-0.192 to -0.159) | -0.052 (-0.066 to -0.038) | +0.043 (+0.035 to +0.052) |
| GBM minus Google | +0.018 (-0.007 to +0.043) | +0.014 (-0.011 to +0.040) | -0.061 (-0.089 to -0.033) |
| GBM minus GBM + Google | -0.045 (-0.050 to -0.040) | -0.014 (-0.019 to -0.009) | +0.013 (+0.010 to +0.016) |
| Google minus GBM + Google | -0.062 (-0.085 to -0.041) | -0.028 (-0.050 to -0.006) | +0.074 (+0.049 to +0.099) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.7% (8.0% to 9.8%) | 17.7% (16.5% to 18.8%) | 31.4% (30.1% to 33.0%) |
| GBM | 10.2% (9.3% to 10.9%) | 19.9% (18.7% to 21.0%) | 36.3% (34.8% to 37.6%) |
| Google | 8.3% (7.5% to 9.0%) | 17.3% (16.3% to 18.3%) | 32.1% (30.7% to 33.5%) |
| GBM + Google | 10.9% (10.1% to 11.6%) | 20.3% (19.3% to 21.4%) | 37.2% (35.9% to 38.5%) |
| GBM, same formula without Google | 10.2% (9.3% to 10.9%) | 19.9% (18.7% to 21.0%) | 36.3% (34.8% to 37.6%) |
| GBM, tables only | 8.6% (7.8% to 9.5%) | 17.4% (16.2% to 18.5%) | 32.0% (30.6% to 33.5%) |
| GBM told the facts by hand | 11.8% (11.2% to 12.5%) | 22.9% (21.9% to 23.8%) | 40.1% (38.8% to 41.2%) |
| Google, tables only | 8.4% (7.6% to 9.4%) | 17.3% (16.1% to 18.4%) | 32.3% (30.7% to 33.5%) |
| Average of GBM and Google | 11.1% (10.4% to 11.9%) | 19.7% (18.8% to 20.9%) | 34.5% (33.3% to 35.8%) |
| The product's past return rate | 8.7% (8.2% to 9.3%) | 16.7% (16.0% to 17.5%) | 30.4% (29.4% to 31.6%) |
| True odds (the ceiling) | 14.7% (14.3% to 15.2%) | 26.8% (26.1% to 27.4%) | 46.3% (45.4% to 47.2%) |

## Twins: 930 pairs, 730 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 730 | All pairs, 930 | The other customer told something that is no problem with this product, 476 | The other customer told only of something that is over, and said so, 127 | The other customer told only of somebody else's problem, 127 | The other customer told nothing on the subject, 200 |
|---|---|---|---|---|---|---|
| Regression | 54.2% (50.5% to 58.0%) | 51.3% (48.1% to 54.5%) | 53.1% (48.7% to 57.8%) | 56.7% (48.0% to 65.3%) | 55.9% (47.2% to 64.6%) | 40.5% (33.9% to 47.5%) |
| GBM | 78.4% (75.2% to 81.2%) | 74.5% (71.6% to 77.3%) | 76.9% (72.9% to 80.7%) | 81.9% (74.3% to 88.2%) | 80.3% (72.5% to 86.6%) | 60.5% (53.5% to 67.0%) |
| Google | 85.8% (83.0% to 88.4%) | 85.7% (83.3% to 87.8%) | 83.6% (79.8% to 87.0%) | 91.3% (85.2% to 96.1%) | 88.2% (81.4% to 93.7%) | 85.5% (80.0% to 90.0%) |
| GBM + Google | 86.3% (83.6% to 88.8%) | 84.2% (81.7% to 86.5%) | 85.3% (81.8% to 88.2%) | 86.6% (79.6% to 92.1%) | 89.8% (83.3% to 94.5%) | 76.5% (70.2% to 82.5%) |
| GBM, same formula without Google | 78.4% (75.2% to 81.2%) | 74.5% (71.6% to 77.3%) | 76.9% (72.9% to 80.7%) | 81.9% (74.3% to 88.2%) | 80.3% (72.5% to 86.6%) | 60.5% (53.5% to 67.0%) |
| GBM, tables only | 54.0% (50.3% to 57.7%) | 50.3% (47.1% to 53.7%) | 51.0% (46.4% to 55.5%) | 61.4% (52.7% to 70.1%) | 57.5% (48.8% to 66.1%) | 37.0% (30.5% to 43.9%) |
| GBM told the facts by hand | 94.1% (92.2% to 95.8%) | 94.0% (92.3% to 95.4%) | 97.3% (95.4% to 98.5%) | 78.7% (70.8% to 85.8%) | 97.6% (93.3% to 100.0%) | 93.5% (89.2% to 96.5%) |
| Google, tables only | 54.9% (51.3% to 58.5%) | 52.5% (49.3% to 55.7%) | 51.5% (47.0% to 55.9%) | 65.3% (56.7% to 73.2%) | 57.5% (48.8% to 66.9%) | 43.5% (36.5% to 50.5%) |
| Average of GBM and Google | 87.5% (84.9% to 89.9%) | 86.8% (84.4% to 88.8%) | 85.7% (82.3% to 88.7%) | 92.1% (86.1% to 96.9%) | 89.8% (83.3% to 94.5%) | 84.0% (78.3% to 89.0%) |
| The product's past return rate | 50.0% (46.4% to 53.6%) | 50.0% (46.8% to 53.2%) | 50.0% (45.5% to 54.5%) | 50.0% (41.4% to 58.6%) | 50.0% (41.4% to 58.6%) | 50.0% (43.1% to 56.9%) |
| True odds (the ceiling) | 98.0% (96.6% to 98.9%) | 98.1% (97.0% to 98.9%) | 98.3% (96.7% to 99.4%) | 99.2% (95.7% to 100.0%) | 95.3% (90.1% to 98.4%) | 98.5% (95.7% to 100.0%) |
| Google, no photos | 82.3% (79.4% to 85.1%) | 81.7% (79.1% to 84.1%) | 79.8% (76.0% to 83.4%) | 89.8% (83.3% to 94.5%) | 84.2% (76.9% to 90.5%) | 79.5% (73.4% to 85.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.5% to 53.7%) | 50.1% (46.9% to 53.3%) |
| More returns refused | 49.9% (46.3% to 53.5%) | 50.0% (46.8% to 53.2%) |
| More text by the customer | 50.5% (46.9% to 54.1%) | 50.4% (47.1% to 53.7%) |
| More conversations | 50.1% (46.5% to 53.7%) | 50.0% (46.7% to 53.1%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 198 | 0.70 (0.60 to 0.79) | 0.72 (0.62 to 0.80) | 0.35 (0.19 to 0.47) | 0.73 (0.64 to 0.81) |
| Runs into something told in words only | 167 | 0.69 (0.57 to 0.79) | 0.70 (0.60 to 0.80) | 0.30 (0.13 to 0.45) | 0.71 (0.61 to 0.80) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 27 | 0.69 (0.39 to 0.88) | 0.74 (0.48 to 0.90) | 0.60 (0.27 to 0.79) | 0.77 (0.54 to 0.90) |
| Runs into something never told | 280 | 0.76 (0.69 to 0.81) | 0.77 (0.70 to 0.82) | 0.71 (0.64 to 0.77) | 0.77 (0.70 to 0.82) |
| Runs into nothing | 10,205 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 896 | 0.85 (0.82 to 0.87) | 0.85 (0.82 to 0.87) | 0.73 (0.69 to 0.76) | 0.85 (0.82 to 0.87) |
| Last contact by email | 3,799 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 2,656 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by phone | 4,228 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,816 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.71 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 2,888 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,044 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,935 | 0.87 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 2,163 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.84 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 47 | 0.66 (0.41 to 0.80) | 0.73 (0.50 to 0.85) | 0.55 (0.27 to 0.74) | 0.74 (0.51 to 0.86) |
| Never denied a return | 8,520 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,200 | 0.84 (0.82 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.76 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 17 | 0.51 (-0.05 to 0.86) | 0.66 (0.12 to 0.92) | 0.77 (0.41 to 0.96) | 0.67 (0.17 to 0.92) |
| No approved return left unsent | 8,483 | 0.83 (0.82 to 0.84) | 0.83 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.83 to 0.84) |
| Customer for less than a year | 1,366 | 0.76 (0.73 to 0.79) | 0.77 (0.74 to 0.79) | 0.71 (0.67 to 0.74) | 0.77 (0.74 to 0.79) |
| Customer for a year or more | 9,317 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 634 | 0.70 (0.65 to 0.74) | 0.73 (0.69 to 0.77) | 0.61 (0.56 to 0.66) | 0.73 (0.69 to 0.77) |
| On sale for 3 months or more | 10,049 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 6,546 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.81 to 0.84) |
| At least one photo | 4,137 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 856 | 75.1% (72.0% to 78.0%) | 703 | 87.1% (84.4% to 89.3%) | 81.2% (78.2% to 84.1%) |
| told by photo only | 195 | 44.6% (37.8% to 51.6%) | 191 | 79.1% (72.7% to 84.3%) | 48.7% (41.7% to 56.0%) |
| told in words and by photo | 62 | 79.0% (67.4% to 88.7%) | 36 | 94.4% (81.9% to 100.0%) | 80.6% (65.0% to 91.7%) |
| never told | 273 | 1.8% (0.4% to 4.2%) | 0 | - | - |
| told less than 3 months ago | 77 | 67.5% (56.3% to 77.9%) | 43 | 95.3% (84.5% to 100.0%) | 76.7% (62.3% to 88.4%) |
| told 3 to 12 months ago | 250 | 71.6% (65.3% to 77.4%) | 206 | 87.9% (82.7% to 92.2%) | 70.9% (64.1% to 77.2%) |
| told 1 to 2 years ago | 244 | 70.1% (64.0% to 75.5%) | 208 | 85.6% (80.2% to 90.4%) | 80.8% (74.9% to 86.1%) |
| told more than 2 years ago | 542 | 69.6% (65.5% to 73.3%) | 473 | 83.9% (80.3% to 87.3%) | 73.2% (68.9% to 77.2%) |
| told by email | 436 | 67.0% (62.4% to 71.3%) | 377 | 84.6% (80.6% to 88.3%) | 70.8% (66.0% to 75.2%) |
| told by chat | 309 | 65.7% (60.1% to 71.0%) | 250 | 85.2% (80.3% to 89.6%) | 71.6% (65.6% to 77.2%) |
| told by phone | 368 | 77.2% (72.6% to 81.4%) | 303 | 87.5% (83.2% to 91.1%) | 81.5% (76.8% to 85.5%) |
| told no fact while being denied a return | 1,055 | 69.7% (66.8% to 72.4%) | 880 | 86.0% (83.6% to 88.2%) | 74.3% (71.3% to 77.1%) |
| told a fact while being denied a return | 58 | 75.9% (63.5% to 86.2%) | 50 | 80.0% (67.0% to 90.0%) | 78.0% (64.8% to 90.0%) |
| told no fact about a return approved but never sent | 1,094 | 70.2% (67.4% to 72.9%) | 916 | 86.2% (83.9% to 88.4%) | 74.3% (71.4% to 77.1%) |
| told a fact about a return approved but never sent (few) | 19 | 57.9% (33.3% to 79.0%) | 14 | 50.0% (21.4% to 78.6%) | 85.7% (60.1% to 100.0%) |
| 1 conversation | 178 | 74.7% (67.7% to 81.4%) | 159 | 88.0% (82.1% to 93.1%) | 79.2% (72.3% to 85.5%) |
| 2 or 3 conversations | 357 | 73.1% (68.2% to 77.7%) | 324 | 84.3% (79.9% to 88.0%) | 73.2% (68.1% to 78.1%) |
| 4 to 7 conversations | 352 | 68.5% (63.2% to 73.1%) | 292 | 86.6% (82.3% to 90.4%) | 77.4% (72.3% to 82.2%) |
| 8 or more conversations | 226 | 63.7% (56.9% to 70.0%) | 155 | 84.5% (78.0% to 90.3%) | 67.1% (59.4% to 74.2%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 86 | 8.1% (2.4% to 15.9%) | 47 | 66.0% (51.1% to 78.7%) | 87.2% (74.8% to 95.7%) | 182 | 1.1% (0.0% to 6.0%) |
| petite | 71 | 62.0% (50.0% to 72.9%) | 52 | 86.5% (74.7% to 94.2%) | 67.3% (53.8% to 80.8%) | 92 | 8.7% (3.2% to 16.3%) |
| tall | 68 | 63.2% (50.0% to 74.7%) | 44 | 79.5% (65.5% to 90.9%) | 75.0% (60.6% to 86.4%) | 63 | 3.2% (0.0% to 10.9%) |
| iphone_home | 57 | 77.2% (64.8% to 87.7%) | 51 | 86.3% (74.3% to 94.1%) | 96.1% (86.8% to 100.0%) | 90 | 1.1% (0.0% to 6.0%) |
| hates_synthetics | 52 | 75.0% (61.7% to 86.5%) | 44 | 90.9% (78.8% to 97.7%) | 86.4% (73.3% to 95.5%) | 127 | 3.9% (0.8% to 8.9%) |
| hates_assembly | 51 | 56.9% (43.1% to 70.6%) | 49 | 77.5% (64.1% to 89.8%) | 69.4% (55.5% to 81.6%) | 21 | 0.0% (0.0% to 15.5%) |
| android_home | 49 | 83.7% (71.0% to 91.8%) | 44 | 93.2% (81.8% to 100.0%) | 97.7% (88.2% to 100.0%) | 66 | 0.0% (0.0% to 5.8%) |
| wool_itch | 45 | 93.3% (82.1% to 100.0%) | 33 | 93.9% (80.4% to 100.0%) | 57.6% (40.8% to 75.8%) | 95 | 1.1% (0.0% to 5.7%) |
| wide_feet | 44 | 100.0% (91.6% to 100.0%) | 33 | 90.9% (76.4% to 100.0%) | 60.6% (43.7% to 75.8%) | 49 | 8.2% (0.0% to 19.3%) |
| no_apps | 38 | 94.7% (82.7% to 100.0%) | 38 | 100.0% (90.8% to 100.0%) | 97.4% (86.5% to 100.0%) | 27 | 3.7% (0.0% to 18.3%) |
| tiny_counter | 38 | 57.9% (42.1% to 73.7%) | 36 | 72.2% (56.0% to 86.1%) | 66.7% (50.0% to 80.6%) | 43 | 2.3% (0.0% to 12.1%) |
| between_sizes | 32 | 65.6% (48.3% to 81.2%) | 28 | 75.0% (56.6% to 89.3%) | 75.0% (56.6% to 89.3%) | 93 | 11.8% (5.5% to 20.6%) |
| partner_vetoes | 32 | 28.1% (12.9% to 45.6%) | 23 | 91.3% (73.2% to 100.0%) | 78.3% (58.1% to 95.7%) | 68 | 0.0% (0.0% to 6.1%) |
| vegan | 31 | 93.5% (79.3% to 100.0%) | 19 | 100.0% (83.2% to 100.0%) | 100.0% (83.2% to 100.0%) | 54 | 7.4% (1.8% to 17.5%) |
| helps_parent (few) | 29 | 10.3% (0.0% to 26.4%) | 27 | 59.3% (40.7% to 77.8%) | 51.8% (33.3% to 70.4%) | 53 | 1.9% (0.0% to 10.0%) |
| low_sugar (few) | 28 | 89.3% (72.8% to 100.0%) | 22 | 100.0% (85.1% to 100.0%) | 68.2% (47.3% to 86.4%) | 27 | 0.0% (0.0% to 13.8%) |
| no_drilling (few) | 28 | 100.0% (87.9% to 100.0%) | 26 | 96.2% (81.1% to 100.0%) | 76.9% (57.7% to 92.3%) | 30 | 0.0% (0.0% to 11.3%) |
| induction_hob (few) | 27 | 100.0% (87.5% to 100.0%) | 26 | 100.0% (87.1% to 100.0%) | 65.4% (46.2% to 80.8%) | 35 | 0.0% (0.0% to 10.2%) |
| sleeps_hot (few) | 27 | 96.3% (81.7% to 100.0%) | 25 | 96.0% (80.5% to 100.0%) | 76.0% (56.6% to 92.0%) | 16 | 12.5% (0.0% to 36.0%) |
| small_hands (few) | 27 | 77.8% (59.2% to 92.6%) | 26 | 88.5% (71.0% to 100.0%) | 61.5% (42.3% to 80.8%) | 12 | 0.0% (0.0% to 24.2%) |
| fragrance_sensitive (few) | 24 | 95.8% (79.8% to 100.0%) | 20 | 100.0% (83.9% to 100.0%) | 65.0% (43.3% to 85.0%) | 23 | 0.0% (0.0% to 16.1%) |
| no_plastic_food (few) | 19 | 100.0% (83.2% to 100.0%) | 18 | 88.9% (67.2% to 100.0%) | 88.9% (67.2% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| nickel_allergy (few) | 18 | 94.4% (74.2% to 100.0%) | 16 | 87.5% (64.0% to 100.0%) | 56.2% (31.2% to 81.2%) | 14 | 0.0% (0.0% to 21.5%) |
| no_outdoor_space (few) | 18 | 100.0% (82.4% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 23 | 0.0% (0.0% to 14.3%) |
| back_injury (few) | 17 | 88.2% (65.7% to 100.0%) | 16 | 81.2% (57.0% to 100.0%) | 56.2% (31.2% to 76.9%) | 23 | 8.7% (0.0% to 26.9%) |
| big_dog (few) | 17 | 88.2% (65.7% to 100.0%) | 16 | 75.0% (50.5% to 93.8%) | 68.8% (43.8% to 87.5%) | 21 | 0.0% (0.0% to 16.8%) |
| heavy_chewer (few) | 16 | 75.0% (50.0% to 93.8%) | 16 | 87.5% (64.0% to 100.0%) | 62.5% (37.5% to 87.5%) | 22 | 4.5% (0.0% to 21.8%) |
| picky_cat (few) | 16 | 50.0% (25.0% to 75.0%) | 15 | 80.0% (54.8% to 100.0%) | 80.0% (54.8% to 100.0%) | 17 | 11.8% (0.0% to 35.2%) |
| low_vision (few) | 15 | 73.3% (48.0% to 93.3%) | 14 | 78.6% (52.4% to 100.0%) | 57.1% (28.6% to 85.7%) | 21 | 0.0% (0.0% to 16.1%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| one_event (few) | 14 | 14.3% (0.0% to 39.9%) | 14 | 78.6% (52.4% to 100.0%) | 42.9% (21.4% to 71.4%) | 27 | 0.0% (0.0% to 13.8%) |
| narrow_feet (few) | 13 | 76.9% (49.7% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 46.2% (23.1% to 76.9%) | 26 | 3.9% (0.0% to 18.9%) |
| old_wiring (few) | 13 | 38.5% (15.4% to 64.5%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 16 | 18.8% (0.0% to 43.0%) |
| small_apartment (few) | 13 | 76.9% (49.7% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 91.7% (64.6% to 100.0%) | 27 | 3.7% (0.0% to 18.3%) |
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
| everyday | 10,143 | 183 | 0.937 (0.916 to 0.955) | 58.5% (50.6% to 66.5%) | 1.0% (0.8% to 1.3%) |
| twins | 1,860 | 930 | 0.931 (0.919 to 0.942) | 72.3% (69.3% to 75.2%) | 2.9% (1.9% to 4.2%) |

### What the photos add

Everyday orders with a photo in view, 4,137: ranking score 0.765 (0.749 to 0.780) with photos, 0.775 (0.759 to 0.789) without, difference -0.010 (-0.015 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 703 | 87.1% (84.4% to 89.3%) | 87.1% (84.4% to 89.3%) | +0.0 (-0.8 to +0.8) |
| told by photo only | 191 | 79.1% (72.7% to 84.3%) | 59.7% (52.6% to 67.0%) | +19.4 (+13.0 to +25.7) |
| told in words and by photo | 36 | 94.4% (81.9% to 100.0%) | 94.4% (81.9% to 100.0%) | +0.0 (-11.3 to +11.3) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 254 | 200 | +0.01 (-0.08 to +0.11) | -0.00 (-0.09 to +0.08) | -0.05 (-0.13 to +0.03) |
| twins, over or somebody else's, against all others | 254 | 676 | -0.08 (-0.16 to +0.00) | -0.07 (-0.13 to -0.01) | -0.10 (-0.16 to -0.04) |
| twins, over | 127 | 200 | -0.01 (-0.11 to +0.11) | +0.03 (-0.05 to +0.12) | -0.05 (-0.13 to +0.04) |
| twins, somebody else's | 127 | 200 | +0.03 (-0.08 to +0.15) | -0.04 (-0.13 to +0.07) | -0.04 (-0.14 to +0.07) |
| twins, no problem with this product | 476 | 200 | +0.12 (+0.03 to +0.21) | +0.09 (+0.01 to +0.16) | +0.08 (+0.00 to +0.15) |
| everyday, any | 830 | 8857 | +0.09 (+0.03 to +0.14) | +0.04 (-0.01 to +0.07) | +0.04 (-0.00 to +0.08) |
| everyday, over | 32 | 8857 | +0.14 (-0.07 to +0.35) | +0.22 (+0.06 to +0.38) | +0.17 (+0.04 to +0.32) |
| everyday, no problem with this product | 802 | 8857 | +0.09 (+0.03 to +0.14) | +0.03 (-0.01 to +0.08) | +0.04 (-0.01 to +0.08) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 12,543 | 0 | 0 | 87,443,859 | 5,317 | 41,510 | 0.63 |
| test | tables | 12,546 | 0 | 0 | 52,339,085 | 3,311 | 25,240 | 0.48 |
| test | no_photos | 4,878 | 0 | 0 | 44,445,714 | 7,842 | 39,870 | 0.58 |
| past | messy | 6,456 | 0 | 0 | 27,404,182 | 3,187 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KQ8AB7443BE | Indoor Herb Garden Kit with Grow Light | 24% | 21% | 46% | 25% | 46% | yes |
| Twins: told by photo only | K7V2KNSEPJF | Reversible Belt with Metal Buckle | 13% | 13% | 31% | 15% | 34% | no |
| Twins: told something that is no problem with this product | KQQ6RAM4P59 | Petite Knit Pajama Set | 21% | 22% | 20% | 22% | 13% | no |
| Twins: told only old news or somebody else's problem | KCYRKDWVQAG | Cast Iron Skillet, 12 in | 10% | 8% | 15% | 9% | 4% | no |
| Twins: told nothing on the subject | KQEYN5D5CFW | Nonstick Griddle Pan, 11 in | 15% | 17% | 15% | 17% | 8% | no |
| Everyday: runs into something told in words | K6KN7EJ967T | Men's Piqué Polo Shirt | 29% | 35% | 39% | 35% | 57% | yes |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 27% | 31% | yes |
| Everyday: runs into something never told | KKF35TM23C5 | Women's Half-Zip Fleece Pullover | 27% | 23% | 26% | 24% | 40% | yes |
| Everyday: a false lead | KR5FAVWJT7Y | USB-C and Lightning Wall Charger, 30 W | 14% | 11% | 13% | 11% | 12% | no |
| Everyday: runs into nothing and came back | KWNBJ38P3DZ | Budget Smart Band, Android App | 12% | 14% | 20% | 14% | 14% | yes |
| Everyday: runs into nothing and was kept | K3AQY8PKCVT | Nonstick Griddle Pan, 11 in | 11% | 10% | 11% | 10% | 10% | no |
| All test orders: the customer told a fact while being denied a return | K2BCCSEFXJW | Women's Faux Leather Biker Jacket | 17% | 15% | 26% | 16% | 7% | no |
