# Report: live-test

> **PROVISIONAL: 13,051 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 6,722 of 9,410 past orders.**

Made 2027-01-01 14:00 UTC from 13,051 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.088 to -0.075), n = 11,127 of 4,011 customers<br>What M1 can show is limited: 215 of these orders (1.9% (1.6% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.011 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.088 to -0.075), n = 11,127 of 4,011 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 11,127 of 4,011 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.003 to +0.002). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.019), n = 11,127 of 4,011 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.0% (83.3% to 88.4%), n = 756<br>Google minus GBM, hard twins: right twins +7.5 (+4.2 to +10.8) points, n = 756<br>Hard pairs whose other customer told of something harmless here, 492: Google 83.9% (80.4% to 87.0%), GBM 76.8% (72.9% to 80.7%).<br>Hard pairs whose other customer told of something over, and said so, 132: Google 91.7% (85.7% to 96.2%), GBM 81.8% (74.4% to 87.9%).<br>Of these, an agent answered that it does not stand in the way, 68: Google 89.7% (80.2% to 95.6%), GBM 73.5% (62.0% to 83.8%).<br>Of these, an agent did not answer that it does not stand in the way, 64: Google 93.8% (85.0% to 98.4%), GBM 90.6% (81.0% to 96.9%).<br>Hard pairs whose other customer told of somebody else's problem, 132: Google 87.9% (81.2% to 93.2%), GBM 81.1% (73.5% to 87.1%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (3.0 to 3.6) points, n = 11,127 of 4,011 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+3.0 to +3.6) points, n = 11,127 of 4,011 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 79.7% (71.9% to 86.7%), n = 128<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.7% (53.1% to 70.3%), n = 128<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +18.0 (+10.2 to +25.8) points, n = 128<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 128 pairs: 79.7% (71.9% to 86.7%) with photos, 61.7% (53.1% to 70.3%) without. The photos move Google from the wrong customer to the right one in 25 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 88 pairs remain without the 40 in which a customer's words describe another view than the picture: 79.5% (70.0% to 87.5%) with photos, 59.1% (48.6% to 69.3%) without. The photos move Google from the wrong customer to the right one in 19 pairs and from the right one to the wrong one in 1.<br>All 139 hard pairs told by photo only: 80.6% (73.2% to 87.1%) with photos, 62.6% (54.0% to 70.5%) without. The photos move Google from the wrong customer to the right one in 27 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.0% (45.7% to 62.0%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.016 (-0.076 to 0.108), n = 206 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.002), n = 11,127 of 4,011 customers<br>The gain is too small to matter. |

## Everyday orders: 11,127, of 4,011 customers

Orders of one customer are alike, so they tell as much as 6,435 independent orders would about the true odds, and as 9,825 about what came back.

14.0% (13.3% to 14.7%) came back. Saying that of every order would give a log loss of 0.404 (0.392 to 0.417).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.831 (0.823 to 0.839) | 0.745 (0.732 to 0.758) | 0.356 (0.344 to 0.368) | 0.3 (0.2 to 0.6) | +0.3 (+0.0 to +0.5) |
| GBM | 0.840 (0.832 to 0.847) | 0.750 (0.737 to 0.763) | 0.354 (0.343 to 0.366) | 0.4 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google | 0.758 (0.748 to 0.768) | 0.724 (0.710 to 0.738) | 0.374 (0.362 to 0.386) | 3.3 (3.0 to 3.6) | +3.3 (+3.0 to +3.6) |
| GBM + Google | 0.839 (0.831 to 0.847) | 0.750 (0.737 to 0.763) | 0.354 (0.343 to 0.366) | 0.5 (0.4 to 0.7) | +0.0 (-0.2 to +0.3) |
| GBM, same formula without Google | 0.840 (0.832 to 0.847) | 0.750 (0.737 to 0.763) | 0.354 (0.342 to 0.366) | 0.4 (0.3 to 0.6) | +0.0 (-0.2 to +0.3) |
| GBM, tables only | 0.840 (0.832 to 0.847) | 0.748 (0.735 to 0.761) | 0.355 (0.344 to 0.367) | 0.4 (0.3 to 0.7) | +0.2 (+0.0 to +0.5) |
| GBM told the facts by hand | 0.841 (0.833 to 0.849) | 0.753 (0.740 to 0.765) | 0.352 (0.341 to 0.365) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google, tables only | 0.782 (0.772 to 0.791) | 0.728 (0.715 to 0.741) | 0.365 (0.352 to 0.377) | 1.1 (0.9 to 1.4) | +1.0 (+0.8 to +1.3) |
| Average of GBM and Google | 0.815 (0.806 to 0.823) | 0.742 (0.728 to 0.754) | 0.359 (0.348 to 0.371) | 1.7 (1.5 to 2.0) | +1.7 (+1.5 to +2.0) |
| The product's past return rate | 0.768 (0.757 to 0.778) | 0.721 (0.707 to 0.734) | 0.367 (0.355 to 0.379) | 0.2 (0.1 to 0.5) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.798 to 0.822) | 0.314 (0.303 to 0.326) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.011 to -0.007) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.066 to +0.079) | +0.021 (+0.015 to +0.027) | -0.018 (-0.022 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.011 to -0.006) | -0.004 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.082 (+0.075 to +0.088) | +0.026 (+0.019 to +0.032) | -0.020 (-0.024 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.081 (-0.087 to -0.075) | -0.026 (-0.031 to -0.020) | +0.020 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (15.2% to 16.6%) | 28.3% (27.5% to 29.2%) | 46.7% (45.8% to 47.6%) |
| GBM | 16.5% (15.8% to 17.1%) | 28.9% (28.0% to 29.7%) | 47.7% (46.7% to 48.6%) |
| Google | 14.3% (13.6% to 14.9%) | 25.9% (25.1% to 26.9%) | 43.8% (42.8% to 44.7%) |
| GBM + Google | 16.6% (15.9% to 17.3%) | 28.8% (28.0% to 29.7%) | 47.6% (46.7% to 48.6%) |
| GBM, same formula without Google | 16.5% (15.8% to 17.1%) | 28.9% (28.0% to 29.7%) | 47.7% (46.7% to 48.6%) |
| GBM, tables only | 16.2% (15.6% to 16.9%) | 28.6% (27.7% to 29.4%) | 47.1% (46.2% to 48.1%) |
| GBM told the facts by hand | 16.7% (16.1% to 17.4%) | 29.0% (28.2% to 29.9%) | 47.9% (46.9% to 48.8%) |
| Google, tables only | 15.0% (14.3% to 15.6%) | 26.5% (25.6% to 27.3%) | 44.6% (43.6% to 45.6%) |
| Average of GBM and Google | 16.0% (15.3% to 16.7%) | 27.7% (26.9% to 28.6%) | 46.3% (45.4% to 47.3%) |
| The product's past return rate | 13.0% (12.3% to 13.7%) | 24.3% (23.4% to 25.1%) | 42.9% (41.9% to 43.9%) |
| True odds (the ceiling) | 25.1% (24.6% to 25.6%) | 39.2% (38.6% to 39.9%) | 56.8% (56.1% to 57.4%) |

## Twin orders: 1,924, of 1,924 customers

25.5% (23.8% to 27.4%) came back. Saying that of every order would give a log loss of 0.568 (0.549 to 0.589).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.546 (0.518 to 0.573) | 0.645 (0.618 to 0.671) | 0.575 (0.544 to 0.608) | 8.5 (8.1 to 9.1) | -8.5 (-9.0 to -8.0) |
| GBM | 0.678 (0.655 to 0.700) | 0.684 (0.657 to 0.710) | 0.543 (0.515 to 0.573) | 6.8 (6.3 to 7.2) | -6.8 (-7.2 to -6.3) |
| Google | 0.662 (0.638 to 0.684) | 0.668 (0.642 to 0.694) | 0.605 (0.579 to 0.632) | 8.6 (7.9 to 9.7) | +8.5 (+7.5 to +9.5) |
| GBM + Google | 0.722 (0.702 to 0.742) | 0.697 (0.671 to 0.722) | 0.532 (0.505 to 0.560) | 5.7 (5.2 to 6.2) | -5.7 (-6.2 to -5.2) |
| GBM, same formula without Google | 0.678 (0.655 to 0.700) | 0.684 (0.657 to 0.710) | 0.544 (0.516 to 0.574) | 7.0 (6.5 to 7.4) | -7.0 (-7.4 to -6.5) |
| GBM, tables only | 0.552 (0.524 to 0.580) | 0.641 (0.614 to 0.668) | 0.578 (0.546 to 0.612) | 8.8 (8.4 to 9.3) | -8.8 (-9.3 to -8.3) |
| GBM told the facts by hand | 0.801 (0.785 to 0.817) | 0.726 (0.700 to 0.751) | 0.506 (0.482 to 0.530) | 1.6 (1.2 to 2.1) | -1.6 (-2.1 to -1.1) |
| Google, tables only | 0.534 (0.503 to 0.562) | 0.635 (0.608 to 0.662) | 0.577 (0.546 to 0.610) | 7.2 (6.7 to 7.9) | -6.8 (-7.3 to -6.2) |
| Average of GBM and Google | 0.714 (0.693 to 0.734) | 0.688 (0.662 to 0.713) | 0.528 (0.505 to 0.550) | 2.7 (2.2 to 3.4) | +0.9 (+0.2 to +1.5) |
| The product's past return rate | 0.497 (0.468 to 0.525) | 0.626 (0.599 to 0.652) | 0.583 (0.551 to 0.616) | 8.9 (8.4 to 9.4) | -8.9 (-9.4 to -8.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.785 (0.762 to 0.808) | 0.466 (0.443 to 0.490) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.132 (-0.147 to -0.118) | -0.039 (-0.051 to -0.027) | +0.032 (+0.025 to +0.038) |
| Regression minus Google | -0.116 (-0.144 to -0.086) | -0.023 (-0.051 to +0.005) | -0.030 (-0.063 to +0.002) |
| Regression minus GBM + Google | -0.176 (-0.193 to -0.160) | -0.052 (-0.066 to -0.038) | +0.043 (+0.035 to +0.052) |
| GBM minus Google | +0.016 (-0.008 to +0.042) | +0.016 (-0.008 to +0.041) | -0.062 (-0.090 to -0.033) |
| GBM minus GBM + Google | -0.045 (-0.050 to -0.039) | -0.013 (-0.018 to -0.007) | +0.012 (+0.008 to +0.015) |
| Google minus GBM + Google | -0.060 (-0.083 to -0.040) | -0.029 (-0.049 to -0.008) | +0.073 (+0.047 to +0.099) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.7% (8.1% to 9.8%) | 17.9% (16.6% to 18.9%) | 31.5% (30.2% to 33.0%) |
| GBM | 10.3% (9.4% to 10.9%) | 19.9% (18.8% to 21.0%) | 36.2% (34.8% to 37.5%) |
| Google | 8.3% (7.6% to 9.0%) | 17.2% (16.2% to 18.2%) | 32.2% (30.8% to 33.5%) |
| GBM + Google | 11.0% (10.1% to 11.7%) | 20.3% (19.3% to 21.3%) | 37.0% (35.8% to 38.4%) |
| GBM, same formula without Google | 10.3% (9.4% to 10.9%) | 19.9% (18.8% to 21.0%) | 36.2% (34.8% to 37.5%) |
| GBM, tables only | 8.7% (7.9% to 9.6%) | 17.5% (16.3% to 18.6%) | 32.1% (30.7% to 33.5%) |
| GBM told the facts by hand | 11.9% (11.2% to 12.5%) | 22.9% (21.9% to 23.8%) | 40.1% (38.8% to 41.2%) |
| Google, tables only | 8.5% (7.8% to 9.5%) | 17.3% (16.2% to 18.5%) | 32.3% (30.8% to 33.5%) |
| Average of GBM and Google | 11.2% (10.4% to 11.9%) | 19.8% (18.9% to 20.9%) | 34.6% (33.2% to 35.8%) |
| The product's past return rate | 8.6% (8.1% to 9.2%) | 16.7% (15.9% to 17.5%) | 30.3% (29.3% to 31.5%) |
| True odds (the ceiling) | 14.7% (14.3% to 15.2%) | 26.8% (26.1% to 27.4%) | 46.3% (45.4% to 47.2%) |

## Twins: 962 pairs, 756 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 756 | All pairs, 962 | The other customer told something that is no problem with this product, 492 | The other customer told only of something that is over, and said so, 132 | The other customer told only of somebody else's problem, 132 | The other customer told nothing on the subject, 206 |
|---|---|---|---|---|---|---|
| Regression | 54.1% (50.5% to 57.6%) | 51.2% (47.9% to 54.4%) | 53.2% (48.8% to 57.7%) | 55.3% (46.2% to 63.5%) | 56.1% (47.0% to 64.4%) | 40.8% (34.0% to 47.6%) |
| GBM | 78.4% (75.4% to 81.3%) | 74.5% (71.7% to 77.2%) | 76.8% (72.9% to 80.9%) | 81.8% (74.4% to 87.9%) | 81.1% (73.5% to 87.1%) | 60.2% (52.9% to 67.0%) |
| Google | 86.0% (83.3% to 88.4%) | 85.8% (83.4% to 87.8%) | 83.9% (80.4% to 87.2%) | 91.7% (85.7% to 96.2%) | 87.9% (81.2% to 93.2%) | 85.0% (79.4% to 89.8%) |
| GBM + Google | 86.0% (83.3% to 88.4%) | 83.9% (81.4% to 86.1%) | 84.8% (81.3% to 88.0%) | 87.1% (80.3% to 92.4%) | 89.4% (83.0% to 94.0%) | 76.2% (69.9% to 82.0%) |
| GBM, same formula without Google | 78.4% (75.4% to 81.3%) | 74.5% (71.7% to 77.2%) | 76.8% (72.9% to 80.9%) | 81.8% (74.4% to 87.9%) | 81.1% (73.5% to 87.1%) | 60.2% (52.9% to 67.0%) |
| GBM, tables only | 54.1% (50.5% to 57.6%) | 50.5% (47.2% to 53.7%) | 51.4% (47.0% to 55.9%) | 59.9% (51.3% to 67.8%) | 58.3% (49.8% to 66.7%) | 37.4% (31.1% to 44.2%) |
| GBM told the facts by hand | 94.0% (92.1% to 95.6%) | 94.0% (92.3% to 95.4%) | 97.2% (95.3% to 98.6%) | 78.8% (71.0% to 85.6%) | 97.7% (93.5% to 100.0%) | 93.7% (89.5% to 96.6%) |
| Google, tables only | 54.9% (51.3% to 58.4%) | 52.5% (49.3% to 55.6%) | 51.8% (47.4% to 56.3%) | 63.6% (55.1% to 71.4%) | 57.6% (49.0% to 65.9%) | 43.7% (36.9% to 51.0%) |
| Average of GBM and Google | 87.7% (85.2% to 90.0%) | 86.8% (84.5% to 88.9%) | 86.0% (82.6% to 89.0%) | 92.4% (86.6% to 97.0%) | 89.4% (83.0% to 94.7%) | 83.5% (77.8% to 88.3%) |
| The product's past return rate | 50.0% (46.4% to 53.6%) | 50.0% (46.9% to 53.1%) | 50.0% (45.6% to 54.4%) | 50.0% (41.6% to 58.4%) | 50.0% (41.6% to 58.4%) | 50.0% (43.2% to 56.8%) |
| True odds (the ceiling) | 98.0% (96.8% to 98.9%) | 98.1% (97.1% to 99.0%) | 98.4% (96.8% to 99.4%) | 99.2% (95.8% to 100.0%) | 95.5% (90.4% to 98.5%) | 98.5% (95.8% to 100.0%) |
| Google, no photos | 82.5% (79.7% to 85.2%) | 81.8% (79.2% to 84.1%) | 80.1% (76.3% to 83.5%) | 90.1% (83.9% to 94.7%) | 84.1% (76.9% to 90.1%) | 79.1% (73.1% to 84.5%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.5% to 53.6%) | 50.1% (46.9% to 53.3%) |
| More returns refused | 49.9% (46.4% to 53.5%) | 50.0% (46.9% to 53.1%) |
| More text by the customer | 50.7% (47.2% to 54.3%) | 50.6% (47.4% to 53.7%) |
| More conversations | 50.3% (46.8% to 53.9%) | 50.1% (46.9% to 53.3%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 215 | 0.70 (0.60 to 0.78) | 0.72 (0.62 to 0.80) | 0.34 (0.19 to 0.46) | 0.73 (0.64 to 0.80) |
| Runs into something told in words only | 180 | 0.69 (0.58 to 0.78) | 0.70 (0.59 to 0.80) | 0.29 (0.13 to 0.43) | 0.71 (0.60 to 0.80) |
| Runs into something told by photo only (few) | 5 | 0.10 | 0.10 | -0.30 | 0.10 |
| Runs into something told in words and by photo (few) | 30 | 0.71 (0.44 to 0.88) | 0.76 (0.52 to 0.90) | 0.57 (0.19 to 0.75) | 0.78 (0.58 to 0.90) |
| Runs into something never told | 292 | 0.76 (0.69 to 0.81) | 0.76 (0.69 to 0.81) | 0.69 (0.61 to 0.76) | 0.76 (0.69 to 0.81) |
| Runs into nothing | 10,620 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 928 | 0.85 (0.82 to 0.87) | 0.85 (0.82 to 0.87) | 0.73 (0.69 to 0.77) | 0.85 (0.82 to 0.87) |
| Last contact by email | 3,953 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| Last contact by chat | 2,765 | 0.82 (0.80 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by phone | 4,409 | 0.84 (0.83 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,882 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 3,010 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,188 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 3,047 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.76 to 0.79) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 2,252 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.84 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 48 | 0.67 (0.42 to 0.81) | 0.74 (0.51 to 0.86) | 0.57 (0.29 to 0.74) | 0.74 (0.51 to 0.85) |
| Never denied a return | 8,875 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,288 | 0.84 (0.82 to 0.86) | 0.85 (0.84 to 0.87) | 0.78 (0.76 to 0.80) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 21 | 0.64 (0.19 to 0.89) | 0.77 (0.38 to 0.94) | 0.79 (0.47 to 0.95) | 0.78 (0.41 to 0.96) |
| No approved return left unsent | 8,839 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.83 to 0.84) |
| Customer for less than a year | 1,423 | 0.76 (0.73 to 0.79) | 0.77 (0.74 to 0.80) | 0.71 (0.68 to 0.74) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 9,704 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 673 | 0.71 (0.66 to 0.74) | 0.74 (0.69 to 0.77) | 0.62 (0.56 to 0.66) | 0.73 (0.69 to 0.77) |
| On sale for 3 months or more | 10,454 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 6,832 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 4,295 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 893 | 75.0% (72.0% to 78.0%) | 728 | 87.2% (84.6% to 89.6%) | 81.2% (78.2% to 84.1%) |
| told by photo only | 203 | 44.3% (37.4% to 51.2%) | 198 | 78.8% (72.6% to 83.9%) | 49.0% (42.1% to 56.1%) |
| told in words and by photo | 65 | 80.0% (68.7% to 89.2%) | 36 | 94.4% (81.9% to 100.0%) | 80.6% (65.0% to 91.7%) |
| never told | 285 | 1.8% (0.4% to 4.0%) | 0 | - | - |
| told less than 3 months ago | 78 | 68.0% (56.8% to 77.6%) | 43 | 95.3% (84.5% to 100.0%) | 76.7% (62.3% to 88.4%) |
| told 3 to 12 months ago | 264 | 70.8% (64.8% to 76.2%) | 217 | 88.0% (83.0% to 91.7%) | 71.4% (65.1% to 77.4%) |
| told 1 to 2 years ago | 254 | 70.1% (64.2% to 75.7%) | 216 | 85.2% (79.8% to 89.8%) | 80.1% (74.3% to 85.2%) |
| told more than 2 years ago | 565 | 69.7% (65.8% to 73.4%) | 486 | 84.2% (80.6% to 87.2%) | 73.2% (69.1% to 77.4%) |
| told by email | 459 | 67.1% (62.6% to 71.5%) | 393 | 84.5% (80.6% to 88.0%) | 71.0% (66.2% to 75.6%) |
| told by chat | 320 | 65.9% (60.5% to 71.2%) | 258 | 85.3% (80.4% to 89.1%) | 71.7% (65.9% to 77.1%) |
| told by phone | 382 | 76.7% (72.2% to 81.1%) | 311 | 87.8% (83.7% to 91.3%) | 81.3% (76.6% to 85.3%) |
| told no fact while being denied a return | 1,099 | 69.6% (66.8% to 72.5%) | 909 | 86.0% (83.6% to 88.1%) | 74.4% (71.4% to 77.2%) |
| told a fact while being denied a return | 62 | 75.8% (63.8% to 85.5%) | 53 | 81.1% (68.6% to 90.6%) | 77.4% (64.5% to 88.7%) |
| told no fact about a return approved but never sent | 1,140 | 70.1% (67.3% to 72.7%) | 947 | 86.3% (83.9% to 88.4%) | 74.5% (71.6% to 77.3%) |
| told a fact about a return approved but never sent (few) | 21 | 61.9% (40.0% to 82.6%) | 15 | 53.3% (26.7% to 80.0%) | 80.0% (54.8% to 100.0%) |
| 1 conversation | 186 | 74.7% (67.9% to 81.1%) | 166 | 88.5% (82.8% to 92.8%) | 79.5% (72.7% to 85.5%) |
| 2 or 3 conversations | 368 | 72.5% (67.8% to 77.0%) | 333 | 84.7% (80.4% to 88.3%) | 73.9% (68.9% to 78.7%) |
| 4 to 7 conversations | 367 | 68.4% (63.4% to 73.1%) | 301 | 86.4% (82.0% to 90.4%) | 76.7% (71.7% to 82.1%) |
| 8 or more conversations | 240 | 64.6% (58.1% to 71.1%) | 162 | 84.0% (77.5% to 89.5%) | 66.7% (59.1% to 73.5%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 88 | 8.0% (2.3% to 15.6%) | 47 | 66.0% (51.1% to 78.7%) | 87.2% (74.8% to 95.7%) | 189 | 1.1% (0.0% to 5.8%) |
| petite | 73 | 63.0% (51.4% to 74.0%) | 53 | 86.8% (75.2% to 94.3%) | 67.9% (54.5% to 81.1%) | 96 | 8.3% (3.1% to 15.7%) |
| tall | 71 | 63.4% (51.6% to 74.3%) | 44 | 79.5% (65.5% to 90.9%) | 75.0% (60.6% to 86.4%) | 63 | 3.2% (0.0% to 10.9%) |
| iphone_home | 60 | 78.3% (66.4% to 88.3%) | 53 | 86.8% (75.2% to 94.4%) | 96.2% (87.2% to 100.0%) | 98 | 1.0% (0.0% to 5.6%) |
| hates_synthetics | 55 | 76.4% (63.6% to 87.3%) | 46 | 91.3% (79.7% to 97.8%) | 87.0% (74.3% to 95.7%) | 130 | 3.9% (0.8% to 8.7%) |
| android_home | 54 | 83.3% (71.3% to 92.6%) | 48 | 93.8% (83.2% to 100.0%) | 97.9% (89.1% to 100.0%) | 66 | 0.0% (0.0% to 5.8%) |
| hates_assembly | 53 | 54.7% (41.4% to 67.9%) | 51 | 76.5% (63.2% to 86.3%) | 68.6% (55.0% to 80.4%) | 22 | 0.0% (0.0% to 14.9%) |
| wool_itch | 48 | 93.8% (83.2% to 100.0%) | 34 | 94.1% (80.9% to 100.0%) | 55.9% (38.2% to 73.5%) | 98 | 1.0% (0.0% to 5.6%) |
| wide_feet | 45 | 100.0% (91.8% to 100.0%) | 34 | 91.2% (77.0% to 100.0%) | 58.8% (41.2% to 76.5%) | 51 | 7.8% (1.8% to 18.6%) |
| no_apps | 39 | 94.9% (83.1% to 100.0%) | 39 | 100.0% (91.0% to 100.0%) | 97.4% (86.8% to 100.0%) | 30 | 3.3% (0.0% to 16.7%) |
| tiny_counter | 39 | 59.0% (43.4% to 74.4%) | 37 | 73.0% (56.8% to 86.5%) | 64.9% (48.8% to 81.1%) | 46 | 2.2% (0.0% to 11.3%) |
| partner_vetoes | 35 | 25.7% (11.4% to 42.4%) | 24 | 91.7% (74.2% to 100.0%) | 79.2% (59.5% to 95.8%) | 71 | 0.0% (0.0% to 5.9%) |
| between_sizes | 33 | 63.6% (45.5% to 78.8%) | 29 | 72.4% (54.3% to 86.2%) | 75.9% (57.9% to 89.7%) | 95 | 11.6% (5.3% to 20.2%) |
| vegan | 33 | 93.9% (80.4% to 100.0%) | 20 | 100.0% (83.9% to 100.0%) | 100.0% (83.9% to 100.0%) | 58 | 6.9% (1.7% to 16.4%) |
| helps_parent | 32 | 9.4% (0.0% to 24.2%) | 30 | 60.0% (42.3% to 76.7%) | 53.3% (36.1% to 70.0%) | 56 | 1.8% (0.0% to 9.5%) |
| no_drilling | 30 | 100.0% (88.6% to 100.0%) | 28 | 96.4% (82.3% to 100.0%) | 78.6% (60.5% to 92.9%) | 31 | 0.0% (0.0% to 11.0%) |
| low_sugar (few) | 28 | 89.3% (72.8% to 100.0%) | 22 | 100.0% (85.1% to 100.0%) | 68.2% (47.3% to 86.4%) | 28 | 0.0% (0.0% to 13.3%) |
| sleeps_hot (few) | 28 | 96.4% (82.3% to 100.0%) | 26 | 96.2% (81.1% to 100.0%) | 76.9% (58.0% to 92.3%) | 16 | 12.5% (0.0% to 36.0%) |
| small_hands (few) | 28 | 75.0% (56.6% to 89.3%) | 27 | 85.2% (67.5% to 96.3%) | 59.3% (40.7% to 77.8%) | 12 | 0.0% (0.0% to 24.2%) |
| induction_hob (few) | 27 | 100.0% (87.5% to 100.0%) | 26 | 100.0% (87.1% to 100.0%) | 65.4% (46.2% to 80.8%) | 35 | 0.0% (0.0% to 10.2%) |
| fragrance_sensitive (few) | 25 | 96.0% (80.5% to 100.0%) | 20 | 100.0% (83.9% to 100.0%) | 65.0% (43.3% to 85.0%) | 24 | 0.0% (0.0% to 15.5%) |
| no_plastic_food (few) | 20 | 100.0% (83.9% to 100.0%) | 19 | 89.5% (68.6% to 100.0%) | 89.5% (68.6% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| big_dog (few) | 19 | 89.5% (68.6% to 100.0%) | 17 | 76.5% (52.7% to 94.1%) | 64.7% (41.2% to 88.2%) | 22 | 0.0% (0.0% to 16.8%) |
| nickel_allergy (few) | 18 | 94.4% (74.2% to 100.0%) | 16 | 87.5% (64.0% to 100.0%) | 56.2% (31.2% to 81.2%) | 14 | 0.0% (0.0% to 21.5%) |
| no_outdoor_space (few) | 18 | 100.0% (82.4% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 25 | 0.0% (0.0% to 13.3%) |
| back_injury (few) | 17 | 88.2% (65.7% to 100.0%) | 16 | 81.2% (57.0% to 100.0%) | 56.2% (31.2% to 76.9%) | 23 | 8.7% (0.0% to 26.9%) |
| heavy_chewer (few) | 16 | 75.0% (50.0% to 93.8%) | 16 | 87.5% (64.0% to 100.0%) | 62.5% (37.5% to 87.5%) | 22 | 4.5% (0.0% to 21.8%) |
| picky_cat (few) | 16 | 50.0% (25.0% to 75.0%) | 15 | 80.0% (54.8% to 100.0%) | 80.0% (54.8% to 100.0%) | 17 | 11.8% (0.0% to 35.2%) |
| low_vision (few) | 15 | 73.3% (48.0% to 93.3%) | 14 | 78.6% (52.4% to 100.0%) | 57.1% (28.6% to 85.7%) | 21 | 0.0% (0.0% to 16.1%) |
| narrow_feet (few) | 15 | 80.0% (54.8% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (26.7% to 80.0%) | 27 | 3.7% (0.0% to 18.3%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| one_event (few) | 14 | 14.3% (0.0% to 39.9%) | 14 | 78.6% (52.4% to 100.0%) | 42.9% (21.4% to 71.4%) | 28 | 0.0% (0.0% to 13.3%) |
| small_apartment (few) | 14 | 78.6% (52.4% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 84.6% (57.8% to 100.0%) | 27 | 3.7% (0.0% to 18.3%) |
| old_wiring (few) | 13 | 38.5% (15.4% to 64.5%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 17 | 17.6% (0.0% to 41.2%) |
| noise_sensitive (few) | 10 | 80.0% (49.0% to 100.0%) | 9 | 88.9% | 66.7% | 17 | 0.0% (0.0% to 19.4%) |
| weak_wifi (few) | 10 | 80.0% (49.0% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 80.0% (49.0% to 100.0%) | 11 | 9.1% |
| mouthing_toddler (few) | 8 | 50.0% | 8 | 62.5% | 75.0% | 18 | 0.0% (0.0% to 20.4%) |
| big_head (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 4 | 0.0% |
| no_caffeine (few) | 6 | 83.3% | 5 | 60.0% | 80.0% | 7 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 9 | 33.3% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 11 | 0.0% (0.0% to 25.9%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 11 | 9.1% (0.0% to 37.7%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 10 | 0.0% (0.0% to 27.8%) |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 10,567 | 199 | 0.940 (0.921 to 0.957) | 59.3% (51.9% to 66.3%) | 1.0% (0.9% to 1.3%) |
| twins | 1,924 | 962 | 0.931 (0.920 to 0.942) | 72.1% (69.2% to 75.0%) | 2.8% (1.8% to 4.0%) |

### What the photos add

Everyday orders with a photo in view, 4,295: ranking score 0.765 (0.749 to 0.780) with photos, 0.775 (0.759 to 0.789) without, difference -0.010 (-0.015 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 728 | 87.2% (84.6% to 89.6%) | 87.2% (84.6% to 89.6%) | +0.0 (-0.8 to +0.8) |
| told by photo only | 198 | 78.8% (72.6% to 84.3%) | 59.6% (52.5% to 66.7%) | +19.2 (+13.0 to +25.8) |
| told in words and by photo | 36 | 94.4% (81.9% to 100.0%) | 94.4% (81.9% to 100.0%) | +0.0 (-11.3 to +11.3) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 264 | 206 | +0.02 (-0.08 to +0.10) | -0.00 (-0.08 to +0.07) | -0.04 (-0.12 to +0.03) |
| twins, over or somebody else's, against all others | 264 | 698 | -0.07 (-0.14 to +0.01) | -0.07 (-0.13 to -0.01) | -0.11 (-0.17 to -0.05) |
| twins, over | 132 | 206 | -0.01 (-0.13 to +0.10) | +0.02 (-0.07 to +0.10) | -0.06 (-0.15 to +0.02) |
| twins, somebody else's | 132 | 206 | +0.04 (-0.07 to +0.16) | -0.03 (-0.13 to +0.07) | -0.03 (-0.13 to +0.07) |
| twins, no problem with this product | 492 | 206 | +0.12 (+0.03 to +0.20) | +0.09 (+0.02 to +0.17) | +0.08 (+0.01 to +0.16) |
| everyday, any | 861 | 9222 | +0.08 (+0.02 to +0.14) | +0.03 (-0.01 to +0.07) | +0.03 (-0.01 to +0.07) |
| everyday, over | 35 | 9222 | +0.11 (-0.07 to +0.30) | +0.19 (+0.05 to +0.34) | +0.16 (+0.04 to +0.27) |
| everyday, no problem with this product | 830 | 9222 | +0.08 (+0.03 to +0.14) | +0.02 (-0.02 to +0.07) | +0.03 (-0.02 to +0.07) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 13,052 | 0 | 0 | 90,988,381 | 5,322 | 41,527 | 0.63 |
| test | tables | 13,051 | 0 | 0 | 54,454,943 | 3,315 | 25,240 | 0.48 |
| test | no_photos | 5,056 | 0 | 0 | 46,146,836 | 7,864 | 39,887 | 0.58 |
| past | messy | 6,722 | 0 | 0 | 28,610,652 | 3,210 | 29,529 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KHFC9HJ63VF | Stainless Steel Cookware Set, 10 Pieces | 12% | 17% | 46% | 18% | 38% | no |
| Twins: told by photo only | K7JXSFW47J7 | Slip-On Kitchen Clogs, Non-Slip Sole | 24% | 23% | 30% | 24% | 54% | no |
| Twins: told something that is no problem with this product | K7JJH3S7KSS | Reversible Belt with Metal Buckle | 14% | 14% | 19% | 15% | 7% | no |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 16% | 26% | no |
| Twins: told nothing on the subject | KWCE5DM6BXS | Bluetooth Item Trackers for Android, 4-Pack | 13% | 11% | 15% | 11% | 6% | no |
| Everyday: runs into something told in words | K93GKA725SR | Women's Cotton Leggings, 2-Pack | 43% | 47% | 42% | 45% | 71% | no |
| Everyday: runs into something a photo showed | KBSWX529BQV | Women's Fine Merino Turtleneck | 17% | 20% | 40% | 21% | 18% | no |
| Everyday: runs into something never told | KQVR9FZ27PF | Low-Top Canvas Sneakers | 19% | 19% | 26% | 20% | 24% | no |
| Everyday: a false lead | K3NA2PE9TK9 | Digital Sports Watch, Water Resistant | 9% | 9% | 13% | 9% | 8% | no |
| Everyday: runs into nothing and came back | KY9SN5XNVQW | Tabletop Charcoal Grill, 14 in | 16% | 15% | 20% | 16% | 23% | yes |
| Everyday: runs into nothing and was kept | KY7EBSJA4CF | Smart Indoor Trainer, Direct Drive | 13% | 11% | 11% | 11% | 7% | no |
| All test orders: the customer told a fact while being denied a return | KBW3CM79J4V | World Spice Collection, 20 Jars | 5% | 3% | 26% | 4% | 2% | no |
