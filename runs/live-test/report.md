# Report: live-test

> **PROVISIONAL: 12,774 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 6,583 of 9,410 past orders.**

Made 2027-01-01 12:13 UTC from 12,774 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.089 to -0.076), n = 10,890 of 3,980 customers<br>What M1 can show is limited: 206 of these orders (1.9% (1.6% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.011 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.089 to -0.076), n = 10,890 of 3,980 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.001 to +0.000), n = 10,890 of 3,980 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.003). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.020), n = 10,890 of 3,980 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.7% (83.0% to 88.2%), n = 736<br>Google minus GBM, hard twins: right twins +7.5 (+4.1 to +10.8) points, n = 736<br>Hard pairs whose other customer told of something harmless here, 479: Google 83.5% (79.9% to 86.9%), GBM 76.8% (72.8% to 80.4%).<br>Hard pairs whose other customer told of something over, and said so, 130: Google 91.5% (85.5% to 96.2%), GBM 81.5% (74.0% to 87.7%).<br>Of these, an agent answered that it does not stand in the way, 68: Google 89.7% (80.2% to 95.6%), GBM 73.5% (62.0% to 83.8%).<br>Of these, an agent did not answer that it does not stand in the way, 62: Google 93.5% (84.5% to 98.4%), GBM 90.3% (80.5% to 96.8%).<br>Hard pairs whose other customer told of somebody else's problem, 127: Google 88.2% (81.4% to 93.7%), GBM 80.3% (72.5% to 86.6%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (3.0 to 3.6) points, n = 10,890 of 3,980 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+3.0 to +3.6) points, n = 10,890 of 3,980 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 79.4% (71.5% to 86.5%), n = 126<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.9% (53.2% to 69.9%), n = 126<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.5 (+10.1 to +24.7) points, n = 126<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 126 pairs: 79.4% (71.5% to 86.5%) with photos, 61.9% (53.2% to 69.9%) without. The photos move Google from the wrong customer to the right one in 24 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 86 pairs remain without the 40 in which a customer's words describe another view than the picture: 79.1% (69.3% to 87.2%) with photos, 59.3% (48.7% to 69.8%) without. The photos move Google from the wrong customer to the right one in 18 pairs and from the right one to the wrong one in 1.<br>All 137 hard pairs told by photo only: 80.3% (72.8% to 86.9%) with photos, 62.8% (54.4% to 70.8%) without. The photos move Google from the wrong customer to the right one in 26 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.0% (45.7% to 62.1%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.017 (-0.076 to 0.112), n = 206 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 10,890 of 3,980 customers<br>The gain is too small to matter. |

## Everyday orders: 10,890, of 3,980 customers

Orders of one customer are alike, so they tell as much as 6,416 independent orders would about the true odds, and as 9,630 about what came back.

14.0% (13.3% to 14.7%) came back. Saying that of every order would give a log loss of 0.404 (0.392 to 0.417).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.821 to 0.838) | 0.746 (0.733 to 0.759) | 0.356 (0.344 to 0.367) | 0.3 (0.2 to 0.6) | +0.3 (+0.0 to +0.5) |
| GBM | 0.839 (0.831 to 0.846) | 0.750 (0.737 to 0.763) | 0.354 (0.343 to 0.366) | 0.4 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google | 0.757 (0.746 to 0.767) | 0.724 (0.710 to 0.738) | 0.374 (0.363 to 0.385) | 3.3 (3.0 to 3.6) | +3.3 (+3.0 to +3.6) |
| GBM + Google | 0.839 (0.831 to 0.846) | 0.750 (0.737 to 0.763) | 0.354 (0.343 to 0.366) | 0.5 (0.4 to 0.8) | +0.1 (-0.2 to +0.3) |
| GBM, same formula without Google | 0.839 (0.831 to 0.846) | 0.750 (0.737 to 0.763) | 0.354 (0.343 to 0.366) | 0.4 (0.3 to 0.7) | +0.0 (-0.2 to +0.3) |
| GBM, tables only | 0.839 (0.831 to 0.847) | 0.748 (0.736 to 0.762) | 0.355 (0.344 to 0.367) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| GBM told the facts by hand | 0.841 (0.833 to 0.848) | 0.753 (0.740 to 0.766) | 0.352 (0.341 to 0.364) | 0.4 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google, tables only | 0.781 (0.771 to 0.790) | 0.728 (0.714 to 0.741) | 0.365 (0.353 to 0.377) | 1.1 (0.9 to 1.4) | +1.0 (+0.8 to +1.3) |
| Average of GBM and Google | 0.814 (0.805 to 0.822) | 0.742 (0.728 to 0.755) | 0.359 (0.348 to 0.370) | 1.7 (1.5 to 1.9) | +1.7 (+1.5 to +1.9) |
| The product's past return rate | 0.767 (0.757 to 0.777) | 0.721 (0.707 to 0.734) | 0.367 (0.355 to 0.379) | 0.2 (0.1 to 0.5) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.798 to 0.823) | 0.314 (0.303 to 0.326) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.011 to -0.007) | -0.004 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.066 to +0.080) | +0.021 (+0.015 to +0.028) | -0.018 (-0.022 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.011 to -0.006) | -0.004 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.082 (+0.076 to +0.089) | +0.026 (+0.020 to +0.033) | -0.020 (-0.024 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.001) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.082 (-0.088 to -0.075) | -0.026 (-0.032 to -0.020) | +0.020 (+0.016 to +0.024) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.2% to 16.6%) | 28.3% (27.5% to 29.2%) | 46.7% (45.7% to 47.6%) |
| GBM | 16.5% (15.8% to 17.1%) | 29.0% (28.1% to 29.8%) | 47.7% (46.8% to 48.6%) |
| Google | 14.3% (13.6% to 15.0%) | 26.1% (25.2% to 27.0%) | 43.9% (42.8% to 44.8%) |
| GBM + Google | 16.6% (15.9% to 17.3%) | 28.9% (28.1% to 29.8%) | 47.7% (46.8% to 48.6%) |
| GBM, same formula without Google | 16.5% (15.8% to 17.1%) | 29.0% (28.1% to 29.8%) | 47.7% (46.8% to 48.6%) |
| GBM, tables only | 16.3% (15.6% to 17.0%) | 28.6% (27.8% to 29.5%) | 47.1% (46.2% to 48.1%) |
| GBM told the facts by hand | 16.7% (16.1% to 17.4%) | 29.1% (28.3% to 30.0%) | 47.9% (46.9% to 48.8%) |
| Google, tables only | 15.0% (14.3% to 15.7%) | 26.6% (25.7% to 27.4%) | 44.7% (43.6% to 45.7%) |
| Average of GBM and Google | 15.9% (15.2% to 16.6%) | 27.8% (27.0% to 28.7%) | 46.3% (45.4% to 47.4%) |
| The product's past return rate | 13.1% (12.4% to 13.8%) | 24.4% (23.5% to 25.3%) | 43.1% (42.0% to 44.0%) |
| True odds (the ceiling) | 25.1% (24.6% to 25.6%) | 39.2% (38.6% to 39.9%) | 56.8% (56.1% to 57.4%) |

## Twin orders: 1,884, of 1,884 customers

25.5% (23.7% to 27.3%) came back. Saying that of every order would give a log loss of 0.568 (0.549 to 0.588).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.547 (0.518 to 0.574) | 0.645 (0.619 to 0.673) | 0.574 (0.543 to 0.607) | 8.5 (8.1 to 9.1) | -8.5 (-9.0 to -8.0) |
| GBM | 0.677 (0.654 to 0.699) | 0.683 (0.656 to 0.708) | 0.543 (0.515 to 0.574) | 6.8 (6.3 to 7.2) | -6.8 (-7.2 to -6.3) |
| Google | 0.661 (0.637 to 0.684) | 0.667 (0.640 to 0.692) | 0.606 (0.581 to 0.632) | 8.6 (8.0 to 9.6) | +8.5 (+7.5 to +9.5) |
| GBM + Google | 0.721 (0.701 to 0.740) | 0.695 (0.669 to 0.721) | 0.532 (0.505 to 0.560) | 5.7 (5.2 to 6.1) | -5.7 (-6.1 to -5.2) |
| GBM, same formula without Google | 0.677 (0.654 to 0.699) | 0.683 (0.656 to 0.708) | 0.544 (0.516 to 0.575) | 7.0 (6.5 to 7.4) | -7.0 (-7.4 to -6.5) |
| GBM, tables only | 0.553 (0.524 to 0.581) | 0.642 (0.615 to 0.669) | 0.577 (0.546 to 0.611) | 8.8 (8.4 to 9.3) | -8.8 (-9.2 to -8.3) |
| GBM told the facts by hand | 0.799 (0.783 to 0.815) | 0.723 (0.697 to 0.748) | 0.507 (0.484 to 0.532) | 1.6 (1.2 to 2.1) | -1.6 (-2.1 to -1.1) |
| Google, tables only | 0.534 (0.503 to 0.563) | 0.635 (0.607 to 0.662) | 0.576 (0.547 to 0.609) | 7.3 (6.8 to 7.9) | -6.7 (-7.3 to -6.2) |
| Average of GBM and Google | 0.713 (0.691 to 0.733) | 0.686 (0.660 to 0.711) | 0.528 (0.505 to 0.552) | 2.7 (2.2 to 3.4) | +0.9 (+0.2 to +1.5) |
| The product's past return rate | 0.498 (0.469 to 0.526) | 0.626 (0.600 to 0.652) | 0.583 (0.552 to 0.617) | 8.9 (8.4 to 9.4) | -8.9 (-9.4 to -8.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.782 (0.757 to 0.806) | 0.467 (0.443 to 0.493) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.130 (-0.145 to -0.117) | -0.037 (-0.050 to -0.025) | +0.031 (+0.024 to +0.037) |
| Regression minus Google | -0.114 (-0.145 to -0.086) | -0.021 (-0.049 to +0.007) | -0.032 (-0.062 to -0.001) |
| Regression minus GBM + Google | -0.175 (-0.191 to -0.160) | -0.050 (-0.064 to -0.035) | +0.042 (+0.034 to +0.051) |
| GBM minus Google | +0.016 (-0.011 to +0.041) | +0.016 (-0.008 to +0.041) | -0.062 (-0.089 to -0.035) |
| GBM minus GBM + Google | -0.044 (-0.050 to -0.039) | -0.013 (-0.018 to -0.007) | +0.012 (+0.008 to +0.015) |
| Google minus GBM + Google | -0.060 (-0.082 to -0.036) | -0.029 (-0.049 to -0.009) | +0.074 (+0.049 to +0.098) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.7% (8.1% to 9.8%) | 17.7% (16.5% to 18.8%) | 31.4% (30.1% to 32.9%) |
| GBM | 10.1% (9.3% to 10.8%) | 19.8% (18.7% to 20.9%) | 36.2% (34.8% to 37.5%) |
| Google | 8.4% (7.7% to 9.1%) | 17.3% (16.4% to 18.4%) | 32.2% (30.9% to 33.5%) |
| GBM + Google | 10.9% (10.1% to 11.6%) | 20.3% (19.3% to 21.3%) | 37.0% (35.8% to 38.3%) |
| GBM, same formula without Google | 10.1% (9.3% to 10.8%) | 19.8% (18.7% to 20.9%) | 36.2% (34.8% to 37.5%) |
| GBM, tables only | 8.7% (7.9% to 9.5%) | 17.3% (16.1% to 18.5%) | 31.9% (30.6% to 33.4%) |
| GBM told the facts by hand | 11.9% (11.2% to 12.4%) | 22.9% (21.9% to 23.8%) | 40.1% (38.8% to 41.1%) |
| Google, tables only | 8.4% (7.6% to 9.4%) | 17.2% (15.9% to 18.3%) | 32.2% (30.6% to 33.4%) |
| Average of GBM and Google | 11.1% (10.4% to 11.9%) | 19.7% (18.8% to 20.9%) | 34.6% (33.2% to 35.8%) |
| The product's past return rate | 8.7% (8.1% to 9.2%) | 16.7% (15.9% to 17.5%) | 30.3% (29.3% to 31.5%) |
| True odds (the ceiling) | 14.7% (14.3% to 15.1%) | 26.7% (26.1% to 27.4%) | 46.3% (45.4% to 47.2%) |

## Twins: 942 pairs, 736 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 736 | All pairs, 942 | The other customer told something that is no problem with this product, 479 | The other customer told only of something that is over, and said so, 130 | The other customer told only of somebody else's problem, 127 | The other customer told nothing on the subject, 206 |
|---|---|---|---|---|---|---|
| Regression | 54.2% (50.5% to 57.8%) | 51.3% (48.1% to 54.5%) | 53.2% (48.8% to 57.7%) | 56.1% (47.6% to 65.4%) | 55.9% (47.2% to 64.6%) | 40.8% (34.0% to 47.6%) |
| GBM | 78.3% (75.1% to 81.2%) | 74.3% (71.4% to 77.0%) | 76.8% (72.7% to 80.6%) | 81.5% (74.0% to 88.5%) | 80.3% (72.5% to 86.6%) | 60.2% (52.9% to 67.0%) |
| Google | 85.7% (83.0% to 88.2%) | 85.6% (83.2% to 87.7%) | 83.5% (79.9% to 86.9%) | 91.5% (85.5% to 96.2%) | 88.2% (81.4% to 93.7%) | 85.0% (79.4% to 89.8%) |
| GBM + Google | 85.7% (83.0% to 88.2%) | 83.4% (80.9% to 85.7%) | 84.5% (81.0% to 87.7%) | 86.9% (80.0% to 92.3%) | 89.0% (82.3% to 93.7%) | 75.2% (68.9% to 81.1%) |
| GBM, same formula without Google | 78.3% (75.1% to 81.2%) | 74.3% (71.4% to 77.0%) | 76.8% (72.7% to 80.6%) | 81.5% (74.0% to 88.5%) | 80.3% (72.5% to 86.6%) | 60.2% (52.9% to 67.0%) |
| GBM, tables only | 53.9% (50.3% to 57.5%) | 50.3% (47.1% to 53.6%) | 51.1% (46.6% to 55.7%) | 60.8% (52.2% to 69.2%) | 57.5% (48.8% to 66.1%) | 37.4% (31.1% to 44.2%) |
| GBM told the facts by hand | 94.0% (92.1% to 95.8%) | 94.0% (92.2% to 95.3%) | 97.3% (95.4% to 98.8%) | 78.5% (70.6% to 85.4%) | 97.6% (93.3% to 100.0%) | 93.7% (89.5% to 96.6%) |
| Google, tables only | 54.8% (50.9% to 58.3%) | 52.3% (49.1% to 55.6%) | 51.6% (47.0% to 56.0%) | 63.8% (55.3% to 72.3%) | 57.5% (48.8% to 66.9%) | 43.7% (36.9% to 51.0%) |
| Average of GBM and Google | 87.5% (84.9% to 90.0%) | 86.6% (84.3% to 88.6%) | 85.6% (82.2% to 88.7%) | 92.3% (86.4% to 96.2%) | 89.8% (83.3% to 94.5%) | 83.5% (77.8% to 88.3%) |
| The product's past return rate | 50.0% (46.4% to 53.6%) | 50.0% (46.8% to 53.2%) | 50.0% (45.5% to 54.5%) | 50.0% (41.5% to 58.5%) | 50.0% (41.4% to 58.6%) | 50.0% (43.2% to 56.8%) |
| True odds (the ceiling) | 98.0% (96.7% to 98.9%) | 98.1% (97.0% to 98.9%) | 98.3% (96.7% to 99.4%) | 99.2% (95.8% to 100.0%) | 95.3% (90.1% to 98.4%) | 98.5% (95.8% to 100.0%) |
| Google, no photos | 82.3% (79.3% to 85.0%) | 81.6% (79.0% to 84.0%) | 79.8% (75.9% to 83.3%) | 90.0% (83.6% to 95.4%) | 84.2% (76.9% to 90.5%) | 79.1% (73.1% to 84.5%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.5% to 53.7%) | 50.1% (46.9% to 53.3%) |
| More returns refused | 49.9% (46.3% to 53.5%) | 50.0% (46.8% to 53.2%) |
| More text by the customer | 50.3% (46.5% to 53.9%) | 50.3% (47.1% to 53.6%) |
| More conversations | 50.1% (46.5% to 53.7%) | 50.0% (46.8% to 53.1%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 206 | 0.69 (0.58 to 0.78) | 0.71 (0.61 to 0.80) | 0.36 (0.21 to 0.49) | 0.73 (0.63 to 0.81) |
| Runs into something told in words only | 174 | 0.68 (0.56 to 0.78) | 0.69 (0.58 to 0.79) | 0.31 (0.16 to 0.46) | 0.70 (0.59 to 0.79) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 28 | 0.72 (0.44 to 0.89) | 0.77 (0.53 to 0.90) | 0.56 (0.17 to 0.76) | 0.80 (0.58 to 0.91) |
| Runs into something never told | 284 | 0.76 (0.69 to 0.81) | 0.77 (0.71 to 0.82) | 0.70 (0.63 to 0.76) | 0.77 (0.71 to 0.82) |
| Runs into nothing | 10,400 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 904 | 0.85 (0.82 to 0.87) | 0.85 (0.82 to 0.87) | 0.73 (0.69 to 0.76) | 0.85 (0.82 to 0.87) |
| Last contact by email | 3,866 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| Last contact by chat | 2,708 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.84) |
| Last contact by phone | 4,316 | 0.84 (0.83 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.75 to 0.78) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,843 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.82) | 0.74 (0.72 to 0.77) | 0.80 (0.77 to 0.82) |
| 2 or 3 conversations | 2,952 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,106 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,989 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 2,205 | 0.84 (0.82 to 0.86) | 0.84 (0.83 to 0.86) | 0.74 (0.72 to 0.77) | 0.84 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 47 | 0.66 (0.41 to 0.80) | 0.73 (0.50 to 0.85) | 0.55 (0.27 to 0.74) | 0.73 (0.49 to 0.85) |
| Never denied a return | 8,685 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,240 | 0.84 (0.82 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 18 | 0.59 (0.04 to 0.88) | 0.71 (0.21 to 0.93) | 0.80 (0.46 to 0.96) | 0.73 (0.26 to 0.94) |
| No approved return left unsent | 8,650 | 0.83 (0.82 to 0.84) | 0.83 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.83 to 0.84) |
| Customer for less than a year | 1,385 | 0.76 (0.74 to 0.79) | 0.77 (0.74 to 0.79) | 0.71 (0.68 to 0.74) | 0.77 (0.74 to 0.79) |
| Customer for a year or more | 9,505 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 646 | 0.70 (0.66 to 0.74) | 0.74 (0.69 to 0.77) | 0.61 (0.56 to 0.66) | 0.73 (0.69 to 0.77) |
| On sale for 3 months or more | 10,244 | 0.84 (0.83 to 0.84) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 6,683 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 4,207 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 870 | 74.9% (71.9% to 77.8%) | 710 | 87.0% (84.4% to 89.3%) | 81.0% (77.9% to 83.7%) |
| told by photo only | 200 | 44.5% (37.8% to 52.0%) | 196 | 78.6% (72.3% to 84.2%) | 49.0% (41.8% to 56.1%) |
| told in words and by photo | 63 | 79.4% (67.8% to 88.9%) | 36 | 94.4% (81.9% to 100.0%) | 80.6% (65.0% to 91.7%) |
| never told | 277 | 1.8% (0.4% to 4.2%) | 0 | - | - |
| told less than 3 months ago | 77 | 67.5% (56.3% to 77.9%) | 43 | 95.3% (84.5% to 100.0%) | 76.7% (62.3% to 88.4%) |
| told 3 to 12 months ago | 256 | 71.1% (65.0% to 77.0%) | 210 | 88.1% (83.0% to 91.9%) | 71.0% (64.5% to 77.1%) |
| told 1 to 2 years ago | 249 | 69.9% (63.9% to 75.3%) | 212 | 84.9% (79.5% to 89.6%) | 79.7% (73.8% to 84.9%) |
| told more than 2 years ago | 551 | 69.5% (65.5% to 73.6%) | 477 | 83.9% (80.3% to 87.2%) | 73.2% (69.0% to 77.1%) |
| told by email | 446 | 66.8% (62.3% to 71.3%) | 385 | 84.4% (80.5% to 88.0%) | 70.7% (65.9% to 75.1%) |
| told by chat | 313 | 65.8% (60.3% to 71.3%) | 253 | 85.0% (80.1% to 89.3%) | 71.5% (65.7% to 76.8%) |
| told by phone | 374 | 76.7% (72.1% to 81.0%) | 304 | 87.5% (83.3% to 91.1%) | 81.2% (76.5% to 85.5%) |
| told no fact while being denied a return | 1,074 | 69.5% (66.7% to 72.4%) | 891 | 85.9% (83.4% to 88.2%) | 74.1% (71.0% to 76.9%) |
| told a fact while being denied a return | 59 | 74.6% (62.2% to 86.4%) | 51 | 80.4% (67.5% to 90.2%) | 78.4% (65.4% to 90.2%) |
| told no fact about a return approved but never sent | 1,114 | 70.0% (67.2% to 72.8%) | 928 | 86.1% (83.7% to 88.4%) | 74.1% (71.2% to 76.8%) |
| told a fact about a return approved but never sent (few) | 19 | 57.9% (33.3% to 79.0%) | 14 | 50.0% (21.4% to 78.6%) | 85.7% (60.1% to 100.0%) |
| 1 conversation | 180 | 75.0% (68.1% to 81.6%) | 161 | 88.2% (82.3% to 93.2%) | 78.9% (71.9% to 85.7%) |
| 2 or 3 conversations | 361 | 72.6% (67.5% to 77.3%) | 327 | 84.4% (80.1% to 88.4%) | 73.4% (68.3% to 78.3%) |
| 4 to 7 conversations | 359 | 68.2% (63.1% to 73.1%) | 296 | 86.5% (82.1% to 90.2%) | 77.0% (71.9% to 82.1%) |
| 8 or more conversations | 233 | 63.9% (57.3% to 70.6%) | 158 | 83.5% (77.0% to 89.2%) | 66.5% (58.8% to 73.4%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 87 | 8.1% (2.3% to 15.7%) | 47 | 66.0% (51.1% to 78.7%) | 87.2% (74.8% to 95.7%) | 185 | 1.1% (0.0% to 5.9%) |
| petite | 71 | 62.0% (50.0% to 72.9%) | 52 | 86.5% (74.7% to 94.2%) | 67.3% (53.8% to 80.8%) | 93 | 8.6% (3.2% to 16.2%) |
| tall | 69 | 62.3% (50.0% to 73.5%) | 44 | 79.5% (65.5% to 90.9%) | 75.0% (60.6% to 86.4%) | 63 | 3.2% (0.0% to 10.9%) |
| iphone_home | 57 | 77.2% (64.8% to 87.7%) | 51 | 86.3% (74.3% to 94.1%) | 96.1% (86.8% to 100.0%) | 91 | 1.1% (0.0% to 6.0%) |
| hates_assembly | 53 | 54.7% (41.4% to 67.9%) | 51 | 76.5% (63.2% to 86.3%) | 68.6% (55.0% to 80.4%) | 21 | 0.0% (0.0% to 15.5%) |
| hates_synthetics | 52 | 75.0% (61.7% to 86.5%) | 44 | 90.9% (78.8% to 97.7%) | 86.4% (73.3% to 95.5%) | 127 | 3.9% (0.8% to 8.9%) |
| android_home | 51 | 84.3% (72.0% to 94.1%) | 45 | 93.3% (82.1% to 100.0%) | 97.8% (88.4% to 100.0%) | 66 | 0.0% (0.0% to 5.8%) |
| wool_itch | 47 | 93.6% (82.8% to 100.0%) | 33 | 93.9% (80.4% to 100.0%) | 57.6% (40.8% to 75.8%) | 95 | 1.1% (0.0% to 5.7%) |
| wide_feet | 44 | 100.0% (91.6% to 100.0%) | 33 | 90.9% (76.4% to 100.0%) | 60.6% (43.7% to 75.8%) | 49 | 8.2% (0.0% to 19.3%) |
| tiny_counter | 39 | 59.0% (43.4% to 74.4%) | 37 | 73.0% (56.8% to 86.5%) | 64.9% (48.8% to 81.1%) | 45 | 2.2% (0.0% to 11.6%) |
| no_apps | 38 | 94.7% (82.7% to 100.0%) | 38 | 100.0% (90.8% to 100.0%) | 97.4% (86.5% to 100.0%) | 27 | 3.7% (0.0% to 18.3%) |
| partner_vetoes | 34 | 26.5% (11.8% to 43.3%) | 24 | 91.7% (74.2% to 100.0%) | 79.2% (59.5% to 95.8%) | 69 | 0.0% (0.0% to 6.1%) |
| between_sizes | 32 | 65.6% (48.3% to 81.2%) | 28 | 75.0% (56.6% to 89.3%) | 75.0% (56.6% to 89.3%) | 94 | 11.7% (5.4% to 20.4%) |
| vegan | 31 | 93.5% (79.3% to 100.0%) | 19 | 100.0% (83.2% to 100.0%) | 100.0% (83.2% to 100.0%) | 56 | 7.1% (1.8% to 17.0%) |
| helps_parent | 30 | 10.0% (0.0% to 25.6%) | 28 | 57.1% (39.1% to 75.0%) | 50.0% (32.1% to 67.9%) | 53 | 1.9% (0.0% to 10.0%) |
| no_drilling | 30 | 100.0% (88.6% to 100.0%) | 28 | 96.4% (82.3% to 100.0%) | 78.6% (60.5% to 92.9%) | 30 | 0.0% (0.0% to 11.3%) |
| low_sugar (few) | 28 | 89.3% (72.8% to 100.0%) | 22 | 100.0% (85.1% to 100.0%) | 68.2% (47.3% to 86.4%) | 27 | 0.0% (0.0% to 13.8%) |
| small_hands (few) | 28 | 75.0% (56.6% to 89.3%) | 27 | 85.2% (67.5% to 96.3%) | 59.3% (40.7% to 77.8%) | 12 | 0.0% (0.0% to 24.2%) |
| induction_hob (few) | 27 | 100.0% (87.5% to 100.0%) | 26 | 100.0% (87.1% to 100.0%) | 65.4% (46.2% to 80.8%) | 35 | 0.0% (0.0% to 10.2%) |
| sleeps_hot (few) | 27 | 96.3% (81.7% to 100.0%) | 25 | 96.0% (80.5% to 100.0%) | 76.0% (56.6% to 92.0%) | 16 | 12.5% (0.0% to 36.0%) |
| fragrance_sensitive (few) | 25 | 96.0% (80.5% to 100.0%) | 20 | 100.0% (83.9% to 100.0%) | 65.0% (43.3% to 85.0%) | 23 | 0.0% (0.0% to 16.1%) |
| no_plastic_food (few) | 20 | 100.0% (83.9% to 100.0%) | 19 | 89.5% (68.6% to 100.0%) | 89.5% (68.6% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| big_dog (few) | 19 | 89.5% (68.6% to 100.0%) | 17 | 76.5% (52.7% to 94.1%) | 64.7% (41.2% to 88.2%) | 21 | 0.0% (0.0% to 16.8%) |
| nickel_allergy (few) | 18 | 94.4% (74.2% to 100.0%) | 16 | 87.5% (64.0% to 100.0%) | 56.2% (31.2% to 81.2%) | 14 | 0.0% (0.0% to 21.5%) |
| no_outdoor_space (few) | 18 | 100.0% (82.4% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 23 | 0.0% (0.0% to 14.3%) |
| back_injury (few) | 17 | 88.2% (65.7% to 100.0%) | 16 | 81.2% (57.0% to 100.0%) | 56.2% (31.2% to 76.9%) | 23 | 8.7% (0.0% to 26.9%) |
| heavy_chewer (few) | 16 | 75.0% (50.0% to 93.8%) | 16 | 87.5% (64.0% to 100.0%) | 62.5% (37.5% to 87.5%) | 22 | 4.5% (0.0% to 21.8%) |
| picky_cat (few) | 16 | 50.0% (25.0% to 75.0%) | 15 | 80.0% (54.8% to 100.0%) | 80.0% (54.8% to 100.0%) | 17 | 11.8% (0.0% to 35.2%) |
| low_vision (few) | 15 | 73.3% (48.0% to 93.3%) | 14 | 78.6% (52.4% to 100.0%) | 57.1% (28.6% to 85.7%) | 21 | 0.0% (0.0% to 16.1%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| narrow_feet (few) | 14 | 78.6% (52.4% to 100.0%) | 14 | 85.7% (60.1% to 100.0%) | 50.0% (21.4% to 78.6%) | 26 | 3.9% (0.0% to 18.9%) |
| one_event (few) | 14 | 14.3% (0.0% to 39.9%) | 14 | 78.6% (52.4% to 100.0%) | 42.9% (21.4% to 71.4%) | 27 | 0.0% (0.0% to 13.8%) |
| old_wiring (few) | 13 | 38.5% (15.4% to 64.5%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 17 | 17.6% (0.0% to 41.2%) |
| small_apartment (few) | 13 | 76.9% (49.7% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 91.7% (64.6% to 100.0%) | 27 | 3.7% (0.0% to 18.3%) |
| noise_sensitive (few) | 9 | 77.8% | 8 | 87.5% | 62.5% | 17 | 0.0% (0.0% to 19.4%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 11 | 9.1% |
| mouthing_toddler (few) | 8 | 50.0% | 8 | 62.5% | 75.0% | 17 | 0.0% (0.0% to 21.5%) |
| big_head (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 4 | 0.0% |
| no_caffeine (few) | 6 | 83.3% | 5 | 60.0% | 80.0% | 7 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 9 | 33.3% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 11 | 0.0% (0.0% to 25.9%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 11 | 9.1% (0.0% to 37.7%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 8 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 10,336 | 191 | 0.938 (0.920 to 0.955) | 58.6% (51.0% to 65.9%) | 1.1% (0.9% to 1.3%) |
| twins | 1,884 | 942 | 0.931 (0.920 to 0.942) | 72.1% (69.1% to 74.9%) | 2.9% (1.9% to 4.1%) |

### What the photos add

Everyday orders with a photo in view, 4,205: ranking score 0.764 (0.749 to 0.779) with photos, 0.774 (0.759 to 0.788) without, difference -0.009 (-0.014 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 710 | 87.0% (84.4% to 89.4%) | 87.0% (84.4% to 89.4%) | +0.0 (-0.8 to +0.8) |
| told by photo only | 196 | 78.6% (72.3% to 84.2%) | 59.7% (52.7% to 66.3%) | +18.9 (+12.7 to +25.0) |
| told in words and by photo | 36 | 94.4% (81.9% to 100.0%) | 94.4% (81.9% to 100.0%) | +0.0 (-11.3 to +11.3) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 257 | 206 | +0.02 (-0.08 to +0.11) | -0.00 (-0.08 to +0.08) | -0.04 (-0.12 to +0.04) |
| twins, over or somebody else's, against all others | 257 | 685 | -0.08 (-0.16 to +0.01) | -0.07 (-0.14 to -0.00) | -0.11 (-0.17 to -0.04) |
| twins, over | 130 | 206 | -0.00 (-0.12 to +0.11) | +0.03 (-0.06 to +0.12) | -0.05 (-0.14 to +0.04) |
| twins, somebody else's | 127 | 206 | +0.04 (-0.07 to +0.15) | -0.03 (-0.13 to +0.07) | -0.04 (-0.14 to +0.06) |
| twins, no problem with this product | 479 | 206 | +0.13 (+0.04 to +0.22) | +0.09 (+0.01 to +0.17) | +0.08 (+0.01 to +0.16) |
| everyday, any | 837 | 9031 | +0.08 (+0.03 to +0.13) | +0.03 (-0.01 to +0.07) | +0.04 (-0.01 to +0.08) |
| everyday, over | 32 | 9031 | +0.14 (-0.06 to +0.37) | +0.22 (+0.06 to +0.39) | +0.17 (+0.04 to +0.31) |
| everyday, no problem with this product | 809 | 9031 | +0.08 (+0.03 to +0.14) | +0.03 (-0.01 to +0.07) | +0.04 (-0.01 to +0.08) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 12,774 | 0 | 0 | 89,062,435 | 5,318 | 41,527 | 0.63 |
| test | tables | 12,775 | 0 | 0 | 53,296,364 | 3,314 | 25,240 | 0.48 |
| test | no_photos | 4,957 | 0 | 0 | 45,196,588 | 7,854 | 39,887 | 0.58 |
| past | messy | 6,583 | 0 | 0 | 27,909,783 | 3,180 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KQ8AB7443BE | Indoor Herb Garden Kit with Grow Light | 24% | 21% | 46% | 24% | 46% | yes |
| Twins: told by photo only | K6FRS63PH64 | Ergonomic Mesh Office Chair with Headrest | 20% | 19% | 30% | 19% | 43% | no |
| Twins: told something that is no problem with this product | KQQ6RAM4P59 | Petite Knit Pajama Set | 21% | 22% | 20% | 21% | 13% | no |
| Twins: told only old news or somebody else's problem | KCYRKDWVQAG | Cast Iron Skillet, 12 in | 10% | 8% | 15% | 9% | 4% | no |
| Twins: told nothing on the subject | KWCE5DM6BXS | Bluetooth Item Trackers for Android, 4-Pack | 13% | 11% | 15% | 11% | 6% | no |
| Everyday: runs into something told in words | K6KN7EJ967T | Men's Piqué Polo Shirt | 29% | 35% | 39% | 34% | 57% | yes |
| Everyday: runs into something a photo showed | KBSWX529BQV | Women's Fine Merino Turtleneck | 17% | 20% | 40% | 21% | 18% | no |
| Everyday: runs into something never told | KVS2X92G4S2 | Low-Top Canvas Sneakers | 20% | 20% | 26% | 20% | 32% | no |
| Everyday: a false lead | K5W7FSE6XD8 | Women's Tall Long Sleeve Tee | 24% | 19% | 13% | 17% | 10% | no |
| Everyday: runs into nothing and came back | KKWHFZ7CEYA | Kids' Slip-On Play Shoes | 21% | 19% | 20% | 19% | 38% | yes |
| Everyday: runs into nothing and was kept | KKCFVSBVBTV | Men's Shawl Collar Cardigan | 14% | 13% | 11% | 12% | 4% | no |
| All test orders: the customer told a fact while being denied a return | KBW3CM79J4V | World Spice Collection, 20 Jars | 5% | 3% | 26% | 4% | 2% | no |
