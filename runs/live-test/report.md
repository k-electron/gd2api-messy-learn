# Report: live-test

> **PROVISIONAL: 12,887 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 6,633 of 9,410 past orders.**

Made 2027-01-01 12:56 UTC from 12,887 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.089 to -0.075), n = 10,983 of 3,992 customers<br>What M1 can show is limited: 208 of these orders (1.9% (1.6% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.011 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.089 to -0.075), n = 10,983 of 3,992 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 10,983 of 3,992 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.003). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.020), n = 10,983 of 3,992 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.8% (83.1% to 88.2%), n = 746<br>Google minus GBM, hard twins: right twins +7.4 (+4.1 to +10.7) points, n = 746<br>Hard pairs whose other customer told of something harmless here, 485: Google 83.7% (80.2% to 86.8%), GBM 76.9% (73.0% to 80.6%).<br>Hard pairs whose other customer told of something over, and said so, 132: Google 91.7% (85.7% to 96.2%), GBM 81.8% (74.4% to 87.9%).<br>Of these, an agent answered that it does not stand in the way, 68: Google 89.7% (80.2% to 95.6%), GBM 73.5% (62.0% to 83.8%).<br>Of these, an agent did not answer that it does not stand in the way, 64: Google 93.8% (85.0% to 98.4%), GBM 90.6% (81.0% to 96.9%).<br>Hard pairs whose other customer told of somebody else's problem, 129: Google 87.6% (80.8% to 93.0%), GBM 80.6% (73.0% to 86.8%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (3.0 to 3.6) points, n = 10,983 of 3,992 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+3.0 to +3.6) points, n = 10,983 of 3,992 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 79.4% (71.5% to 86.5%), n = 126<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.9% (53.2% to 69.9%), n = 126<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.5 (+10.1 to +24.7) points, n = 126<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 126 pairs: 79.4% (71.5% to 86.5%) with photos, 61.9% (53.2% to 69.9%) without. The photos move Google from the wrong customer to the right one in 24 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 86 pairs remain without the 40 in which a customer's words describe another view than the picture: 79.1% (69.3% to 87.2%) with photos, 59.3% (48.7% to 69.8%) without. The photos move Google from the wrong customer to the right one in 18 pairs and from the right one to the wrong one in 1.<br>All 137 hard pairs told by photo only: 80.3% (72.8% to 86.9%) with photos, 62.8% (54.4% to 70.8%) without. The photos move Google from the wrong customer to the right one in 26 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.0% (45.7% to 62.1%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.016 (-0.076 to 0.113), n = 206 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.002), n = 10,983 of 3,992 customers<br>The gain is too small to matter. |

## Everyday orders: 10,983, of 3,992 customers

Orders of one customer are alike, so they tell as much as 6,416 independent orders would about the true odds, and as 9,704 about what came back.

14.0% (13.3% to 14.7%) came back. Saying that of every order would give a log loss of 0.405 (0.392 to 0.418).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.822 to 0.838) | 0.745 (0.732 to 0.758) | 0.356 (0.344 to 0.368) | 0.3 (0.2 to 0.6) | +0.3 (+0.0 to +0.5) |
| GBM | 0.839 (0.832 to 0.846) | 0.750 (0.736 to 0.763) | 0.354 (0.342 to 0.367) | 0.4 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google | 0.757 (0.747 to 0.768) | 0.723 (0.709 to 0.737) | 0.374 (0.363 to 0.386) | 3.3 (3.0 to 3.6) | +3.3 (+3.0 to +3.6) |
| GBM + Google | 0.839 (0.831 to 0.846) | 0.749 (0.736 to 0.763) | 0.355 (0.342 to 0.367) | 0.5 (0.3 to 0.7) | +0.0 (-0.2 to +0.3) |
| GBM, same formula without Google | 0.839 (0.832 to 0.846) | 0.750 (0.736 to 0.763) | 0.355 (0.342 to 0.367) | 0.4 (0.3 to 0.7) | +0.0 (-0.2 to +0.3) |
| GBM, tables only | 0.839 (0.832 to 0.847) | 0.748 (0.734 to 0.761) | 0.355 (0.343 to 0.368) | 0.4 (0.3 to 0.7) | +0.2 (+0.0 to +0.5) |
| GBM told the facts by hand | 0.841 (0.833 to 0.848) | 0.752 (0.739 to 0.765) | 0.353 (0.340 to 0.365) | 0.4 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google, tables only | 0.781 (0.771 to 0.790) | 0.727 (0.713 to 0.741) | 0.365 (0.353 to 0.378) | 1.1 (0.9 to 1.4) | +1.0 (+0.8 to +1.3) |
| Average of GBM and Google | 0.814 (0.806 to 0.822) | 0.741 (0.728 to 0.754) | 0.360 (0.348 to 0.371) | 1.7 (1.5 to 2.0) | +1.7 (+1.5 to +2.0) |
| The product's past return rate | 0.768 (0.757 to 0.777) | 0.720 (0.706 to 0.734) | 0.367 (0.354 to 0.380) | 0.2 (0.1 to 0.5) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.797 to 0.822) | 0.315 (0.303 to 0.326) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.011 to -0.006) | -0.004 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.066 to +0.080) | +0.022 (+0.015 to +0.028) | -0.018 (-0.022 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.011 to -0.006) | -0.004 (-0.007 to -0.001) | +0.002 (+0.000 to +0.003) |
| GBM minus Google | +0.082 (+0.075 to +0.089) | +0.026 (+0.020 to +0.032) | -0.020 (-0.024 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.082 (-0.088 to -0.075) | -0.026 (-0.031 to -0.020) | +0.020 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.3% to 16.6%) | 28.3% (27.5% to 29.2%) | 46.7% (45.8% to 47.6%) |
| GBM | 16.5% (15.8% to 17.2%) | 28.9% (28.1% to 29.8%) | 47.7% (46.7% to 48.5%) |
| Google | 14.3% (13.6% to 15.0%) | 26.0% (25.1% to 27.0%) | 43.8% (42.8% to 44.8%) |
| GBM + Google | 16.7% (16.0% to 17.3%) | 29.0% (28.1% to 29.8%) | 47.7% (46.8% to 48.6%) |
| GBM, same formula without Google | 16.5% (15.8% to 17.2%) | 28.9% (28.1% to 29.8%) | 47.7% (46.7% to 48.5%) |
| GBM, tables only | 16.3% (15.6% to 17.0%) | 28.6% (27.8% to 29.5%) | 47.1% (46.2% to 48.0%) |
| GBM told the facts by hand | 16.7% (16.1% to 17.4%) | 29.1% (28.3% to 30.0%) | 47.9% (46.9% to 48.7%) |
| Google, tables only | 15.0% (14.3% to 15.7%) | 26.5% (25.6% to 27.4%) | 44.6% (43.7% to 45.6%) |
| Average of GBM and Google | 16.0% (15.3% to 16.7%) | 27.7% (26.9% to 28.7%) | 46.3% (45.4% to 47.3%) |
| The product's past return rate | 13.1% (12.4% to 13.8%) | 24.4% (23.5% to 25.2%) | 43.1% (42.0% to 44.0%) |
| True odds (the ceiling) | 25.1% (24.6% to 25.6%) | 39.2% (38.6% to 39.9%) | 56.7% (56.0% to 57.4%) |

## Twin orders: 1,904, of 1,904 customers

25.5% (23.7% to 27.3%) came back. Saying that of every order would give a log loss of 0.568 (0.548 to 0.587).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.546 (0.518 to 0.571) | 0.644 (0.618 to 0.671) | 0.575 (0.543 to 0.608) | 8.5 (8.1 to 9.0) | -8.5 (-8.9 to -8.0) |
| GBM | 0.677 (0.653 to 0.698) | 0.682 (0.656 to 0.710) | 0.544 (0.514 to 0.573) | 6.8 (6.3 to 7.2) | -6.8 (-7.2 to -6.3) |
| Google | 0.661 (0.638 to 0.685) | 0.666 (0.642 to 0.692) | 0.606 (0.580 to 0.631) | 8.7 (8.0 to 9.8) | +8.5 (+7.6 to +9.6) |
| GBM + Google | 0.719 (0.698 to 0.738) | 0.694 (0.668 to 0.720) | 0.533 (0.504 to 0.561) | 5.8 (5.3 to 6.3) | -5.8 (-6.3 to -5.3) |
| GBM, same formula without Google | 0.677 (0.653 to 0.698) | 0.682 (0.656 to 0.710) | 0.544 (0.515 to 0.574) | 6.9 (6.5 to 7.4) | -6.9 (-7.4 to -6.5) |
| GBM, tables only | 0.552 (0.524 to 0.578) | 0.640 (0.614 to 0.667) | 0.578 (0.545 to 0.611) | 8.8 (8.4 to 9.3) | -8.8 (-9.2 to -8.3) |
| GBM told the facts by hand | 0.800 (0.783 to 0.815) | 0.724 (0.699 to 0.751) | 0.507 (0.482 to 0.531) | 1.6 (1.2 to 2.2) | -1.6 (-2.1 to -1.1) |
| Google, tables only | 0.533 (0.503 to 0.561) | 0.634 (0.606 to 0.660) | 0.578 (0.545 to 0.610) | 7.3 (6.8 to 7.9) | -6.8 (-7.3 to -6.2) |
| Average of GBM and Google | 0.714 (0.693 to 0.734) | 0.686 (0.661 to 0.713) | 0.528 (0.505 to 0.551) | 2.7 (2.2 to 3.3) | +0.9 (+0.2 to +1.6) |
| The product's past return rate | 0.498 (0.468 to 0.527) | 0.625 (0.600 to 0.652) | 0.583 (0.550 to 0.614) | 8.9 (8.4 to 9.4) | -8.9 (-9.4 to -8.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.783 (0.760 to 0.805) | 0.467 (0.442 to 0.492) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.131 (-0.146 to -0.118) | -0.039 (-0.051 to -0.027) | +0.031 (+0.025 to +0.038) |
| Regression minus Google | -0.116 (-0.146 to -0.087) | -0.023 (-0.050 to +0.003) | -0.031 (-0.059 to +0.000) |
| Regression minus GBM + Google | -0.173 (-0.190 to -0.158) | -0.050 (-0.064 to -0.037) | +0.042 (+0.034 to +0.050) |
| GBM minus Google | +0.016 (-0.010 to +0.041) | +0.016 (-0.008 to +0.040) | -0.062 (-0.089 to -0.036) |
| GBM minus GBM + Google | -0.042 (-0.048 to -0.037) | -0.011 (-0.017 to -0.007) | +0.011 (+0.008 to +0.014) |
| Google minus GBM + Google | -0.058 (-0.080 to -0.035) | -0.027 (-0.047 to -0.007) | +0.073 (+0.049 to +0.097) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.8% (8.1% to 9.9%) | 17.8% (16.5% to 18.8%) | 31.5% (30.3% to 33.0%) |
| GBM | 10.2% (9.3% to 11.0%) | 19.8% (18.8% to 21.1%) | 36.2% (34.8% to 37.4%) |
| Google | 8.4% (7.6% to 9.1%) | 17.3% (16.3% to 18.3%) | 32.2% (31.0% to 33.6%) |
| GBM + Google | 10.7% (10.0% to 11.6%) | 20.3% (19.2% to 21.3%) | 37.0% (35.7% to 38.2%) |
| GBM, same formula without Google | 10.2% (9.3% to 11.0%) | 19.8% (18.8% to 21.1%) | 36.2% (34.8% to 37.4%) |
| GBM, tables only | 8.8% (7.9% to 9.7%) | 17.4% (16.2% to 18.5%) | 32.0% (30.7% to 33.5%) |
| GBM told the facts by hand | 11.9% (11.2% to 12.5%) | 22.9% (21.9% to 23.8%) | 40.1% (38.8% to 41.2%) |
| Google, tables only | 8.5% (7.7% to 9.5%) | 17.2% (16.0% to 18.4%) | 32.1% (30.7% to 33.5%) |
| Average of GBM and Google | 11.2% (10.5% to 11.9%) | 19.8% (18.8% to 20.9%) | 34.6% (33.3% to 35.9%) |
| The product's past return rate | 8.7% (8.2% to 9.2%) | 16.7% (15.9% to 17.5%) | 30.3% (29.3% to 31.5%) |
| True odds (the ceiling) | 14.7% (14.3% to 15.2%) | 26.8% (26.1% to 27.4%) | 46.3% (45.5% to 47.2%) |

## Twins: 952 pairs, 746 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 746 | All pairs, 952 | The other customer told something that is no problem with this product, 485 | The other customer told only of something that is over, and said so, 132 | The other customer told only of somebody else's problem, 129 | The other customer told nothing on the subject, 206 |
|---|---|---|---|---|---|---|
| Regression | 54.0% (50.3% to 57.6%) | 51.2% (48.0% to 54.3%) | 53.2% (48.7% to 57.6%) | 55.3% (46.2% to 63.5%) | 55.8% (47.2% to 64.1%) | 40.8% (34.0% to 47.6%) |
| GBM | 78.4% (75.3% to 81.2%) | 74.5% (71.6% to 77.1%) | 76.9% (73.0% to 80.6%) | 81.8% (74.4% to 87.9%) | 80.6% (73.0% to 86.8%) | 60.2% (52.9% to 67.0%) |
| Google | 85.8% (83.1% to 88.2%) | 85.6% (83.2% to 87.8%) | 83.7% (80.0% to 86.8%) | 91.7% (85.7% to 96.2%) | 87.6% (80.8% to 93.0%) | 85.0% (79.4% to 89.8%) |
| GBM + Google | 86.1% (83.4% to 88.5%) | 83.6% (81.1% to 85.8%) | 85.0% (81.4% to 88.0%) | 87.1% (80.3% to 92.4%) | 89.1% (82.6% to 93.8%) | 74.8% (68.4% to 80.6%) |
| GBM, same formula without Google | 78.4% (75.3% to 81.2%) | 74.5% (71.6% to 77.1%) | 76.9% (73.0% to 80.6%) | 81.8% (74.4% to 87.9%) | 80.6% (73.0% to 86.8%) | 60.2% (52.9% to 67.0%) |
| GBM, tables only | 53.9% (50.1% to 57.4%) | 50.3% (47.1% to 53.5%) | 51.3% (46.8% to 55.8%) | 59.9% (51.3% to 67.8%) | 57.4% (48.7% to 65.6%) | 37.4% (31.1% to 44.2%) |
| GBM told the facts by hand | 94.1% (92.2% to 95.7%) | 94.0% (92.3% to 95.5%) | 97.3% (95.5% to 98.8%) | 78.8% (71.0% to 85.6%) | 97.7% (93.4% to 100.0%) | 93.7% (89.5% to 96.6%) |
| Google, tables only | 54.8% (51.2% to 58.4%) | 52.4% (49.0% to 55.6%) | 51.7% (47.3% to 56.2%) | 63.6% (55.1% to 71.4%) | 57.4% (48.7% to 65.9%) | 43.7% (36.9% to 51.0%) |
| Average of GBM and Google | 87.5% (85.0% to 89.8%) | 86.7% (84.4% to 88.8%) | 85.8% (82.4% to 88.9%) | 92.4% (86.6% to 97.0%) | 89.1% (82.6% to 93.8%) | 83.5% (77.8% to 88.3%) |
| The product's past return rate | 50.0% (46.4% to 53.6%) | 50.0% (46.8% to 53.2%) | 50.0% (45.6% to 54.4%) | 50.0% (41.6% to 58.4%) | 50.0% (41.5% to 58.5%) | 50.0% (43.2% to 56.8%) |
| True odds (the ceiling) | 98.0% (96.7% to 98.9%) | 98.1% (97.0% to 99.0%) | 98.4% (96.8% to 99.4%) | 99.2% (95.8% to 100.0%) | 95.3% (90.2% to 98.5%) | 98.5% (95.8% to 100.0%) |
| Google, no photos | 82.4% (79.5% to 85.0%) | 81.7% (79.1% to 84.0%) | 80.0% (76.2% to 83.3%) | 90.1% (83.9% to 94.7%) | 83.7% (76.4% to 89.9%) | 79.1% (73.1% to 84.5%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.5% to 53.6%) | 50.1% (46.9% to 53.3%) |
| More returns refused | 49.9% (46.4% to 53.5%) | 50.0% (46.8% to 53.2%) |
| More text by the customer | 50.9% (47.3% to 54.5%) | 50.7% (47.5% to 53.8%) |
| More conversations | 50.3% (46.7% to 53.8%) | 50.0% (46.9% to 53.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 208 | 0.69 (0.59 to 0.78) | 0.72 (0.62 to 0.80) | 0.35 (0.21 to 0.48) | 0.73 (0.64 to 0.81) |
| Runs into something told in words only | 176 | 0.68 (0.57 to 0.77) | 0.69 (0.58 to 0.78) | 0.31 (0.14 to 0.45) | 0.70 (0.60 to 0.79) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 28 | 0.72 (0.44 to 0.89) | 0.77 (0.53 to 0.90) | 0.56 (0.17 to 0.76) | 0.80 (0.59 to 0.91) |
| Runs into something never told | 287 | 0.76 (0.70 to 0.81) | 0.77 (0.71 to 0.81) | 0.70 (0.63 to 0.76) | 0.77 (0.71 to 0.82) |
| Runs into nothing | 10,488 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 912 | 0.85 (0.82 to 0.87) | 0.85 (0.82 to 0.87) | 0.73 (0.69 to 0.76) | 0.85 (0.82 to 0.87) |
| Last contact by email | 3,899 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| Last contact by chat | 2,733 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by phone | 4,351 | 0.84 (0.83 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.75 to 0.78) | 0.85 (0.83 to 0.86) |
| 1 conversation | 1,860 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.71 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 2,975 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,136 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 3,012 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.76 to 0.79) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 2,225 | 0.84 (0.82 to 0.86) | 0.84 (0.83 to 0.86) | 0.74 (0.72 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return | 47 | 0.66 (0.41 to 0.80) | 0.73 (0.50 to 0.85) | 0.55 (0.27 to 0.74) | 0.73 (0.49 to 0.85) |
| Never denied a return | 8,758 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,259 | 0.84 (0.82 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 19 | 0.59 (0.10 to 0.86) | 0.72 (0.29 to 0.93) | 0.76 (0.44 to 0.93) | 0.75 (0.34 to 0.95) |
| No approved return left unsent | 8,724 | 0.83 (0.82 to 0.84) | 0.83 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.83 to 0.84) |
| Customer for less than a year | 1,405 | 0.76 (0.74 to 0.79) | 0.77 (0.74 to 0.79) | 0.71 (0.68 to 0.74) | 0.77 (0.74 to 0.79) |
| Customer for a year or more | 9,578 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 658 | 0.71 (0.66 to 0.75) | 0.74 (0.69 to 0.78) | 0.62 (0.56 to 0.67) | 0.74 (0.69 to 0.77) |
| On sale for 3 months or more | 10,325 | 0.84 (0.83 to 0.84) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 6,740 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 4,243 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.77 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 882 | 74.8% (71.8% to 77.8%) | 720 | 87.1% (84.4% to 89.4%) | 81.1% (78.1% to 83.8%) |
| told by photo only | 200 | 44.5% (37.8% to 52.0%) | 196 | 78.6% (72.3% to 84.2%) | 49.0% (41.8% to 56.1%) |
| told in words and by photo | 63 | 79.4% (67.8% to 88.9%) | 36 | 94.4% (81.9% to 100.0%) | 80.6% (65.0% to 91.7%) |
| never told | 280 | 1.8% (0.4% to 4.1%) | 0 | - | - |
| told less than 3 months ago | 77 | 67.5% (56.3% to 77.9%) | 43 | 95.3% (84.5% to 100.0%) | 76.7% (62.3% to 88.4%) |
| told 3 to 12 months ago | 261 | 70.5% (64.5% to 76.2%) | 215 | 87.9% (82.9% to 92.1%) | 71.6% (65.3% to 77.7%) |
| told 1 to 2 years ago | 251 | 70.1% (64.2% to 75.7%) | 214 | 85.0% (79.7% to 89.7%) | 79.9% (74.0% to 85.5%) |
| told more than 2 years ago | 556 | 69.6% (65.6% to 73.6%) | 480 | 84.0% (80.4% to 87.3%) | 73.1% (69.0% to 77.1%) |
| told by email | 449 | 66.8% (62.3% to 71.1%) | 388 | 84.3% (80.3% to 87.9%) | 70.9% (66.2% to 75.2%) |
| told by chat | 316 | 65.8% (60.3% to 71.1%) | 255 | 85.1% (80.2% to 89.4%) | 71.8% (66.0% to 77.2%) |
| told by phone | 380 | 76.6% (72.0% to 80.8%) | 309 | 87.7% (83.6% to 91.3%) | 81.2% (76.5% to 85.4%) |
| told no fact while being denied a return | 1,085 | 69.5% (66.6% to 72.2%) | 900 | 85.9% (83.5% to 88.1%) | 74.3% (71.4% to 77.1%) |
| told a fact while being denied a return | 60 | 75.0% (62.8% to 86.7%) | 52 | 80.8% (68.1% to 90.4%) | 76.9% (63.9% to 86.5%) |
| told no fact about a return approved but never sent | 1,125 | 70.0% (67.2% to 72.6%) | 938 | 86.1% (83.7% to 88.4%) | 74.3% (71.4% to 77.1%) |
| told a fact about a return approved but never sent (few) | 20 | 60.0% (36.8% to 81.0%) | 14 | 50.0% (21.4% to 78.6%) | 85.7% (60.1% to 100.0%) |
| 1 conversation | 183 | 74.9% (68.0% to 80.9%) | 164 | 88.4% (82.6% to 93.3%) | 79.3% (72.4% to 85.4%) |
| 2 or 3 conversations | 364 | 72.5% (67.7% to 77.1%) | 330 | 84.5% (80.2% to 88.5%) | 73.6% (68.6% to 78.2%) |
| 4 to 7 conversations | 364 | 68.1% (63.1% to 72.9%) | 299 | 86.3% (81.9% to 90.3%) | 76.9% (71.8% to 81.9%) |
| 8 or more conversations | 234 | 64.1% (57.1% to 70.5%) | 159 | 83.7% (77.1% to 89.3%) | 66.7% (59.0% to 74.2%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 87 | 8.1% (2.3% to 15.7%) | 47 | 66.0% (51.1% to 78.7%) | 87.2% (74.8% to 95.7%) | 186 | 1.1% (0.0% to 5.8%) |
| petite | 72 | 62.5% (50.8% to 73.6%) | 53 | 86.8% (75.2% to 94.3%) | 67.9% (54.5% to 81.1%) | 95 | 8.4% (3.2% to 15.8%) |
| tall | 69 | 62.3% (50.0% to 73.5%) | 44 | 79.5% (65.5% to 90.9%) | 75.0% (60.6% to 86.4%) | 63 | 3.2% (0.0% to 10.9%) |
| iphone_home | 59 | 78.0% (65.9% to 88.1%) | 53 | 86.8% (75.2% to 94.4%) | 96.2% (87.2% to 100.0%) | 96 | 1.0% (0.0% to 5.7%) |
| android_home | 53 | 83.0% (70.8% to 92.5%) | 47 | 93.6% (82.8% to 100.0%) | 97.9% (88.9% to 100.0%) | 66 | 0.0% (0.0% to 5.8%) |
| hates_assembly | 53 | 54.7% (41.4% to 67.9%) | 51 | 76.5% (63.2% to 86.3%) | 68.6% (55.0% to 80.4%) | 21 | 0.0% (0.0% to 15.5%) |
| hates_synthetics | 53 | 75.5% (62.4% to 86.8%) | 44 | 90.9% (78.8% to 97.7%) | 86.4% (73.3% to 95.5%) | 127 | 3.9% (0.8% to 8.9%) |
| wool_itch | 47 | 93.6% (82.8% to 100.0%) | 33 | 93.9% (80.4% to 100.0%) | 57.6% (40.8% to 75.8%) | 98 | 1.0% (0.0% to 5.6%) |
| wide_feet | 45 | 100.0% (91.8% to 100.0%) | 34 | 91.2% (77.0% to 100.0%) | 58.8% (41.2% to 76.5%) | 50 | 8.0% (1.9% to 18.9%) |
| tiny_counter | 39 | 59.0% (43.4% to 74.4%) | 37 | 73.0% (56.8% to 86.5%) | 64.9% (48.8% to 81.1%) | 46 | 2.2% (0.0% to 11.3%) |
| no_apps | 38 | 94.7% (82.7% to 100.0%) | 38 | 100.0% (90.8% to 100.0%) | 97.4% (86.5% to 100.0%) | 28 | 3.6% (0.0% to 17.7%) |
| partner_vetoes | 35 | 25.7% (11.4% to 42.4%) | 24 | 91.7% (74.2% to 100.0%) | 79.2% (59.5% to 95.8%) | 69 | 0.0% (0.0% to 6.1%) |
| between_sizes | 33 | 63.6% (45.5% to 78.8%) | 29 | 72.4% (54.3% to 86.2%) | 75.9% (57.9% to 89.7%) | 94 | 11.7% (5.4% to 20.4%) |
| helps_parent | 31 | 9.7% (0.0% to 24.9%) | 29 | 58.6% (40.7% to 75.9%) | 51.7% (34.4% to 69.0%) | 53 | 1.9% (0.0% to 10.0%) |
| vegan | 31 | 93.5% (79.3% to 100.0%) | 19 | 100.0% (83.2% to 100.0%) | 100.0% (83.2% to 100.0%) | 58 | 6.9% (1.7% to 16.4%) |
| no_drilling | 30 | 100.0% (88.6% to 100.0%) | 28 | 96.4% (82.3% to 100.0%) | 78.6% (60.5% to 92.9%) | 30 | 0.0% (0.0% to 11.3%) |
| low_sugar (few) | 28 | 89.3% (72.8% to 100.0%) | 22 | 100.0% (85.1% to 100.0%) | 68.2% (47.3% to 86.4%) | 28 | 0.0% (0.0% to 13.3%) |
| sleeps_hot (few) | 28 | 96.4% (82.3% to 100.0%) | 26 | 96.2% (81.1% to 100.0%) | 76.9% (58.0% to 92.3%) | 16 | 12.5% (0.0% to 36.0%) |
| small_hands (few) | 28 | 75.0% (56.6% to 89.3%) | 27 | 85.2% (67.5% to 96.3%) | 59.3% (40.7% to 77.8%) | 12 | 0.0% (0.0% to 24.2%) |
| induction_hob (few) | 27 | 100.0% (87.5% to 100.0%) | 26 | 100.0% (87.1% to 100.0%) | 65.4% (46.2% to 80.8%) | 35 | 0.0% (0.0% to 10.2%) |
| fragrance_sensitive (few) | 25 | 96.0% (80.5% to 100.0%) | 20 | 100.0% (83.9% to 100.0%) | 65.0% (43.3% to 85.0%) | 23 | 0.0% (0.0% to 16.1%) |
| no_plastic_food (few) | 20 | 100.0% (83.9% to 100.0%) | 19 | 89.5% (68.6% to 100.0%) | 89.5% (68.6% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| big_dog (few) | 19 | 89.5% (68.6% to 100.0%) | 17 | 76.5% (52.7% to 94.1%) | 64.7% (41.2% to 88.2%) | 21 | 0.0% (0.0% to 16.8%) |
| nickel_allergy (few) | 18 | 94.4% (74.2% to 100.0%) | 16 | 87.5% (64.0% to 100.0%) | 56.2% (31.2% to 81.2%) | 14 | 0.0% (0.0% to 21.5%) |
| no_outdoor_space (few) | 18 | 100.0% (82.4% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 24 | 0.0% (0.0% to 13.8%) |
| back_injury (few) | 17 | 88.2% (65.7% to 100.0%) | 16 | 81.2% (57.0% to 100.0%) | 56.2% (31.2% to 76.9%) | 23 | 8.7% (0.0% to 26.9%) |
| heavy_chewer (few) | 16 | 75.0% (50.0% to 93.8%) | 16 | 87.5% (64.0% to 100.0%) | 62.5% (37.5% to 87.5%) | 22 | 4.5% (0.0% to 21.8%) |
| picky_cat (few) | 16 | 50.0% (25.0% to 75.0%) | 15 | 80.0% (54.8% to 100.0%) | 80.0% (54.8% to 100.0%) | 17 | 11.8% (0.0% to 35.2%) |
| low_vision (few) | 15 | 73.3% (48.0% to 93.3%) | 14 | 78.6% (52.4% to 100.0%) | 57.1% (28.6% to 85.7%) | 21 | 0.0% (0.0% to 16.1%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| narrow_feet (few) | 14 | 78.6% (52.4% to 100.0%) | 14 | 85.7% (60.1% to 100.0%) | 50.0% (21.4% to 78.6%) | 27 | 3.7% (0.0% to 18.3%) |
| one_event (few) | 14 | 14.3% (0.0% to 39.9%) | 14 | 78.6% (52.4% to 100.0%) | 42.9% (21.4% to 71.4%) | 27 | 0.0% (0.0% to 13.8%) |
| old_wiring (few) | 13 | 38.5% (15.4% to 64.5%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 17 | 17.6% (0.0% to 41.2%) |
| small_apartment (few) | 13 | 76.9% (49.7% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 91.7% (64.6% to 100.0%) | 27 | 3.7% (0.0% to 18.3%) |
| noise_sensitive (few) | 10 | 80.0% (49.0% to 100.0%) | 9 | 88.9% | 66.7% | 17 | 0.0% (0.0% to 19.4%) |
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
| everyday | 10,427 | 193 | 0.939 (0.920 to 0.956) | 58.6% (50.9% to 66.0%) | 1.1% (0.8% to 1.3%) |
| twins | 1,904 | 952 | 0.931 (0.920 to 0.943) | 72.1% (69.1% to 74.9%) | 2.8% (1.9% to 4.1%) |

### What the photos add

Everyday orders with a photo in view, 4,243: ranking score 0.765 (0.750 to 0.780) with photos, 0.775 (0.760 to 0.789) without, difference -0.010 (-0.014 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 720 | 87.1% (84.4% to 89.4%) | 87.1% (84.4% to 89.4%) | +0.0 (-0.8 to +0.8) |
| told by photo only | 196 | 78.6% (72.3% to 84.2%) | 59.7% (52.7% to 66.3%) | +18.9 (+12.7 to +25.0) |
| told in words and by photo | 36 | 94.4% (81.9% to 100.0%) | 94.4% (81.9% to 100.0%) | +0.0 (-11.3 to +11.3) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 261 | 206 | +0.02 (-0.08 to +0.11) | -0.00 (-0.08 to +0.08) | -0.05 (-0.12 to +0.03) |
| twins, over or somebody else's, against all others | 261 | 691 | -0.07 (-0.15 to +0.00) | -0.07 (-0.13 to -0.01) | -0.11 (-0.17 to -0.05) |
| twins, over | 132 | 206 | -0.01 (-0.13 to +0.10) | +0.02 (-0.07 to +0.10) | -0.06 (-0.15 to +0.02) |
| twins, somebody else's | 129 | 206 | +0.04 (-0.08 to +0.16) | -0.03 (-0.13 to +0.07) | -0.04 (-0.14 to +0.06) |
| twins, no problem with this product | 485 | 206 | +0.12 (+0.03 to +0.22) | +0.09 (+0.01 to +0.17) | +0.09 (+0.01 to +0.16) |
| everyday, any | 845 | 9109 | +0.08 (+0.03 to +0.13) | +0.03 (-0.01 to +0.07) | +0.04 (-0.01 to +0.08) |
| everyday, over | 33 | 9109 | +0.12 (-0.07 to +0.33) | +0.21 (+0.06 to +0.37) | +0.17 (+0.04 to +0.30) |
| everyday, no problem with this product | 816 | 9109 | +0.08 (+0.03 to +0.14) | +0.03 (-0.01 to +0.07) | +0.03 (-0.01 to +0.08) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 12,888 | 0 | 0 | 89,844,853 | 5,315 | 41,527 | 0.63 |
| test | tables | 12,889 | 0 | 0 | 53,776,734 | 3,312 | 25,240 | 0.48 |
| test | no_photos | 4,997 | 0 | 0 | 45,616,604 | 7,861 | 39,887 | 0.58 |
| past | messy | 6,633 | 0 | 0 | 28,140,280 | 3,183 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KQ8AB7443BE | Indoor Herb Garden Kit with Grow Light | 24% | 21% | 46% | 24% | 46% | yes |
| Twins: told by photo only | K6FRS63PH64 | Ergonomic Mesh Office Chair with Headrest | 20% | 19% | 30% | 19% | 43% | no |
| Twins: told something that is no problem with this product | KFTYDD92MHS | Belgian Linen Duvet Cover Set, King | 18% | 18% | 19% | 18% | 9% | no |
| Twins: told only old news or somebody else's problem | KCYRKDWVQAG | Cast Iron Skillet, 12 in | 10% | 8% | 15% | 9% | 4% | no |
| Twins: told nothing on the subject | KWCE5DM6BXS | Bluetooth Item Trackers for Android, 4-Pack | 13% | 11% | 15% | 11% | 6% | no |
| Everyday: runs into something told in words | K6KN7EJ967T | Men's Piqué Polo Shirt | 29% | 35% | 39% | 34% | 57% | yes |
| Everyday: runs into something a photo showed | KBSWX529BQV | Women's Fine Merino Turtleneck | 17% | 20% | 40% | 21% | 18% | no |
| Everyday: runs into something never told | KRAJ39SWPD2 | Women's Ballet Flats, Cushioned Insole, Square Toe | 19% | 19% | 26% | 20% | 28% | no |
| Everyday: a false lead | KA6AR4PYTKW | Air Fryer, 5.8 qt, Digital | 10% | 9% | 13% | 9% | 8% | no |
| Everyday: runs into nothing and came back | KP9668N9H6A | Over-Ear Noise Cancelling Headphones, Series 2 | 14% | 15% | 20% | 15% | 17% | yes |
| Everyday: runs into nothing and was kept | KANR7NGYXPX | Interior Wall Paint, Eggshell, 1 gal | 7% | 8% | 11% | 8% | 5% | no |
| All test orders: the customer told a fact while being denied a return | K2BCCSEFXJW | Women's Faux Leather Biker Jacket | 17% | 15% | 26% | 16% | 7% | no |
