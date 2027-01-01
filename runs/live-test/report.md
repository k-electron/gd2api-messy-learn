# Report: live-test

> **PROVISIONAL: 13,349 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 6,865 of 9,410 past orders.**

Made 2027-01-01 15:54 UTC from 13,349 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.089 to -0.076), n = 11,372 of 4,041 customers<br>What M1 can show is limited: 221 of these orders (1.9% (1.7% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.011 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.089 to -0.075), n = 11,372 of 4,041 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.001 to +0.000), n = 11,372 of 4,041 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.003). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.020), n = 11,372 of 4,041 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.2% (83.6% to 88.7%), n = 777<br>Google minus GBM, hard twins: right twins +7.6 (+4.4 to +10.9) points, n = 777<br>Hard pairs whose other customer told of something harmless here, 502: Google 84.1% (80.6% to 87.1%), GBM 76.7% (72.8% to 80.5%).<br>Hard pairs whose other customer told of something over, and said so, 137: Google 92.0% (86.2% to 96.4%), GBM 82.5% (75.3% to 88.3%).<br>Of these, an agent answered that it does not stand in the way, 72: Google 90.3% (81.3% to 95.8%), GBM 75.0% (63.9% to 84.7%).<br>Of these, an agent did not answer that it does not stand in the way, 65: Google 93.8% (85.2% to 98.5%), GBM 90.8% (81.3% to 96.9%).<br>Hard pairs whose other customer told of somebody else's problem, 138: Google 88.4% (82.0% to 93.5%), GBM 81.9% (74.6% to 88.4%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (3.0 to 3.6) points, n = 11,372 of 4,041 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+3.0 to +3.6) points, n = 11,372 of 4,041 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 79.4% (71.7% to 86.3%), n = 131<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.1% (52.5% to 69.5%), n = 131<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +18.3 (+11.0 to +25.9) points, n = 131<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 131 pairs: 79.4% (71.7% to 86.3%) with photos, 61.1% (52.5% to 69.5%) without. The photos move Google from the wrong customer to the right one in 26 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 91 pairs remain without the 40 in which a customer's words describe another view than the picture: 79.1% (69.7% to 86.8%) with photos, 58.2% (48.0% to 68.1%) without. The photos move Google from the wrong customer to the right one in 20 pairs and from the right one to the wrong one in 1.<br>All 142 hard pairs told by photo only: 80.3% (73.0% to 86.6%) with photos, 62.0% (53.8% to 69.7%) without. The photos move Google from the wrong customer to the right one in 28 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 53.9% (45.7% to 61.9%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.015 (-0.076 to 0.112), n = 211 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.002), n = 11,372 of 4,041 customers<br>The gain is too small to matter. |

## Everyday orders: 11,372, of 4,041 customers

Orders of one customer are alike, so they tell as much as 6,512 independent orders would about the true odds, and as 9,992 about what came back.

13.9% (13.2% to 14.6%) came back. Saying that of every order would give a log loss of 0.403 (0.391 to 0.416).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.822 to 0.839) | 0.745 (0.732 to 0.759) | 0.355 (0.343 to 0.367) | 0.3 (0.2 to 0.6) | +0.3 (+0.0 to +0.5) |
| GBM | 0.839 (0.831 to 0.847) | 0.750 (0.736 to 0.763) | 0.353 (0.342 to 0.365) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.4) |
| Google | 0.757 (0.747 to 0.767) | 0.724 (0.711 to 0.738) | 0.373 (0.362 to 0.384) | 3.3 (3.0 to 3.6) | +3.3 (+3.0 to +3.6) |
| GBM + Google | 0.839 (0.830 to 0.847) | 0.750 (0.737 to 0.763) | 0.353 (0.341 to 0.365) | 0.4 (0.3 to 0.6) | -0.1 (-0.3 to +0.2) |
| GBM, same formula without Google | 0.839 (0.831 to 0.847) | 0.750 (0.736 to 0.763) | 0.353 (0.342 to 0.365) | 0.4 (0.2 to 0.6) | -0.0 (-0.3 to +0.2) |
| GBM, tables only | 0.839 (0.831 to 0.848) | 0.748 (0.735 to 0.761) | 0.354 (0.343 to 0.366) | 0.4 (0.3 to 0.7) | +0.3 (+0.0 to +0.5) |
| GBM told the facts by hand | 0.841 (0.832 to 0.849) | 0.753 (0.739 to 0.766) | 0.351 (0.340 to 0.363) | 0.4 (0.3 to 0.6) | +0.2 (-0.1 to +0.4) |
| Google, tables only | 0.781 (0.772 to 0.791) | 0.728 (0.714 to 0.741) | 0.364 (0.352 to 0.376) | 1.1 (0.9 to 1.4) | +1.1 (+0.8 to +1.3) |
| Average of GBM and Google | 0.814 (0.806 to 0.823) | 0.742 (0.729 to 0.755) | 0.358 (0.347 to 0.369) | 1.7 (1.5 to 2.0) | +1.7 (+1.5 to +2.0) |
| The product's past return rate | 0.768 (0.758 to 0.778) | 0.721 (0.708 to 0.735) | 0.365 (0.354 to 0.378) | 0.3 (0.2 to 0.6) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.796 to 0.821) | 0.313 (0.302 to 0.326) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.011 to -0.006) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.066 to +0.080) | +0.021 (+0.015 to +0.028) | -0.018 (-0.022 to -0.014) |
| Regression minus GBM + Google | -0.009 (-0.011 to -0.006) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.082 (+0.076 to +0.089) | +0.026 (+0.019 to +0.032) | -0.020 (-0.023 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.001) | -0.000 (-0.001 to +0.001) | -0.000 (-0.000 to +0.000) |
| Google minus GBM + Google | -0.082 (-0.088 to -0.076) | -0.026 (-0.032 to -0.020) | +0.020 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (15.2% to 16.5%) | 28.2% (27.4% to 29.1%) | 46.6% (45.6% to 47.5%) |
| GBM | 16.5% (15.8% to 17.2%) | 28.8% (27.9% to 29.7%) | 47.5% (46.6% to 48.4%) |
| Google | 14.4% (13.7% to 15.0%) | 26.0% (25.2% to 27.0%) | 43.8% (42.9% to 44.8%) |
| GBM + Google | 16.6% (15.9% to 17.2%) | 28.8% (28.0% to 29.7%) | 47.5% (46.7% to 48.6%) |
| GBM, same formula without Google | 16.5% (15.8% to 17.2%) | 28.8% (27.9% to 29.7%) | 47.5% (46.6% to 48.4%) |
| GBM, tables only | 16.2% (15.6% to 16.9%) | 28.5% (27.7% to 29.4%) | 46.9% (46.0% to 47.9%) |
| GBM told the facts by hand | 16.7% (16.1% to 17.5%) | 29.0% (28.2% to 29.9%) | 47.7% (46.8% to 48.6%) |
| Google, tables only | 14.9% (14.3% to 15.6%) | 26.4% (25.5% to 27.3%) | 44.5% (43.6% to 45.5%) |
| Average of GBM and Google | 16.0% (15.3% to 16.7%) | 27.7% (26.9% to 28.6%) | 46.2% (45.4% to 47.3%) |
| The product's past return rate | 13.0% (12.4% to 13.8%) | 24.3% (23.5% to 25.1%) | 42.9% (42.0% to 43.9%) |
| True odds (the ceiling) | 25.1% (24.6% to 25.6%) | 39.2% (38.5% to 39.8%) | 56.7% (56.1% to 57.4%) |

## Twin orders: 1,977, of 1,977 customers

25.5% (23.8% to 27.4%) came back. Saying that of every order would give a log loss of 0.568 (0.549 to 0.588).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.544 (0.516 to 0.571) | 0.645 (0.618 to 0.671) | 0.575 (0.544 to 0.607) | 8.5 (8.1 to 9.1) | -8.5 (-9.0 to -8.0) |
| GBM | 0.677 (0.655 to 0.698) | 0.685 (0.659 to 0.710) | 0.543 (0.516 to 0.572) | 6.8 (6.3 to 7.2) | -6.8 (-7.2 to -6.3) |
| Google | 0.663 (0.639 to 0.685) | 0.670 (0.645 to 0.696) | 0.604 (0.578 to 0.630) | 8.7 (8.0 to 9.8) | +8.6 (+7.7 to +9.6) |
| GBM + Google | 0.714 (0.694 to 0.734) | 0.696 (0.670 to 0.721) | 0.534 (0.508 to 0.562) | 6.1 (5.7 to 6.6) | -6.1 (-6.6 to -5.7) |
| GBM, same formula without Google | 0.677 (0.655 to 0.698) | 0.685 (0.659 to 0.710) | 0.544 (0.517 to 0.574) | 7.1 (6.7 to 7.5) | -7.1 (-7.5 to -6.7) |
| GBM, tables only | 0.550 (0.522 to 0.577) | 0.642 (0.614 to 0.668) | 0.578 (0.546 to 0.611) | 8.8 (8.4 to 9.3) | -8.8 (-9.3 to -8.3) |
| GBM told the facts by hand | 0.800 (0.785 to 0.815) | 0.727 (0.702 to 0.752) | 0.505 (0.482 to 0.530) | 1.7 (1.2 to 2.1) | -1.6 (-2.1 to -1.2) |
| Google, tables only | 0.532 (0.503 to 0.560) | 0.636 (0.609 to 0.663) | 0.577 (0.546 to 0.609) | 7.3 (6.8 to 8.0) | -6.8 (-7.3 to -6.3) |
| Average of GBM and Google | 0.716 (0.695 to 0.735) | 0.690 (0.664 to 0.715) | 0.526 (0.504 to 0.549) | 2.7 (2.2 to 3.4) | +0.9 (+0.3 to +1.6) |
| The product's past return rate | 0.496 (0.466 to 0.524) | 0.627 (0.601 to 0.654) | 0.583 (0.551 to 0.617) | 8.9 (8.5 to 9.4) | -8.9 (-9.4 to -8.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.785 (0.762 to 0.808) | 0.466 (0.442 to 0.492) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.133 (-0.147 to -0.119) | -0.040 (-0.051 to -0.028) | +0.032 (+0.025 to +0.039) |
| Regression minus Google | -0.118 (-0.149 to -0.087) | -0.025 (-0.054 to +0.001) | -0.029 (-0.060 to +0.003) |
| Regression minus GBM + Google | -0.169 (-0.185 to -0.154) | -0.051 (-0.064 to -0.037) | +0.041 (+0.033 to +0.049) |
| GBM minus Google | +0.014 (-0.012 to +0.040) | +0.015 (-0.009 to +0.040) | -0.061 (-0.089 to -0.033) |
| GBM minus GBM + Google | -0.037 (-0.041 to -0.032) | -0.011 (-0.015 to -0.007) | +0.009 (+0.006 to +0.011) |
| Google minus GBM + Google | -0.051 (-0.075 to -0.028) | -0.026 (-0.047 to -0.005) | +0.070 (+0.044 to +0.097) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.7% (8.0% to 9.8%) | 17.8% (16.6% to 18.8%) | 31.5% (30.3% to 32.9%) |
| GBM | 10.2% (9.3% to 11.0%) | 19.8% (18.8% to 20.9%) | 36.2% (34.7% to 37.4%) |
| Google | 8.2% (7.5% to 9.0%) | 17.1% (16.1% to 18.1%) | 32.1% (30.9% to 33.4%) |
| GBM + Google | 10.5% (9.8% to 11.4%) | 20.1% (19.1% to 21.2%) | 37.1% (35.8% to 38.2%) |
| GBM, same formula without Google | 10.2% (9.3% to 11.0%) | 19.8% (18.8% to 20.9%) | 36.2% (34.7% to 37.4%) |
| GBM, tables only | 8.7% (7.9% to 9.5%) | 17.5% (16.2% to 18.5%) | 32.0% (30.8% to 33.5%) |
| GBM told the facts by hand | 11.9% (11.2% to 12.5%) | 22.9% (21.9% to 23.7%) | 39.9% (38.7% to 41.0%) |
| Google, tables only | 8.6% (7.7% to 9.4%) | 17.2% (16.0% to 18.4%) | 32.1% (30.8% to 33.4%) |
| Average of GBM and Google | 11.1% (10.4% to 11.8%) | 19.7% (18.8% to 20.8%) | 34.4% (33.2% to 35.6%) |
| The product's past return rate | 8.6% (8.1% to 9.2%) | 16.7% (15.9% to 17.4%) | 30.2% (29.2% to 31.3%) |
| True odds (the ceiling) | 14.7% (14.3% to 15.1%) | 26.7% (26.1% to 27.4%) | 46.3% (45.4% to 47.1%) |

## Twins: 988 pairs, 777 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 777 | All pairs, 988 | The other customer told something that is no problem with this product, 502 | The other customer told only of something that is over, and said so, 137 | The other customer told only of somebody else's problem, 138 | The other customer told nothing on the subject, 211 |
|---|---|---|---|---|---|---|
| Regression | 53.7% (50.1% to 57.3%) | 51.0% (47.9% to 54.1%) | 52.6% (48.2% to 56.9%) | 54.7% (46.0% to 62.8%) | 56.5% (47.8% to 64.5%) | 41.2% (34.1% to 48.3%) |
| GBM | 78.6% (75.6% to 81.5%) | 74.8% (72.0% to 77.4%) | 76.7% (72.8% to 80.5%) | 82.5% (75.3% to 88.3%) | 81.9% (74.6% to 88.4%) | 60.7% (53.9% to 67.3%) |
| Google | 86.2% (83.6% to 88.7%) | 86.0% (83.7% to 88.2%) | 84.1% (80.6% to 87.1%) | 92.0% (86.2% to 96.4%) | 88.4% (82.0% to 93.5%) | 85.3% (79.9% to 90.0%) |
| GBM + Google | 85.7% (83.0% to 88.2%) | 83.3% (80.8% to 85.5%) | 84.3% (80.8% to 87.5%) | 87.6% (81.0% to 92.7%) | 89.1% (82.8% to 94.2%) | 74.4% (68.1% to 80.1%) |
| GBM, same formula without Google | 78.6% (75.6% to 81.5%) | 74.8% (72.0% to 77.4%) | 76.7% (72.8% to 80.5%) | 82.5% (75.3% to 88.3%) | 81.9% (74.6% to 88.4%) | 60.7% (53.9% to 67.3%) |
| GBM, tables only | 53.9% (50.3% to 57.4%) | 50.5% (47.4% to 53.6%) | 51.0% (46.6% to 55.3%) | 59.9% (51.5% to 67.9%) | 58.7% (50.3% to 66.7%) | 37.9% (31.3% to 44.6%) |
| GBM told the facts by hand | 94.1% (92.2% to 95.6%) | 94.0% (92.4% to 95.5%) | 97.0% (95.1% to 98.4%) | 79.6% (72.0% to 86.1%) | 97.8% (93.8% to 100.0%) | 93.8% (89.8% to 96.7%) |
| Google, tables only | 54.7% (51.1% to 58.3%) | 52.4% (49.2% to 55.5%) | 51.2% (46.8% to 55.5%) | 63.5% (55.2% to 71.5%) | 58.7% (50.3% to 66.7%) | 44.1% (37.5% to 50.8%) |
| Average of GBM and Google | 87.9% (85.4% to 90.2%) | 87.0% (84.8% to 89.2%) | 86.1% (82.8% to 89.0%) | 92.7% (87.1% to 97.1%) | 89.9% (83.7% to 94.9%) | 83.9% (78.3% to 88.6%) |
| The product's past return rate | 50.0% (46.5% to 53.5%) | 50.0% (46.9% to 53.1%) | 50.0% (45.6% to 54.4%) | 50.0% (41.7% to 58.3%) | 50.0% (41.8% to 58.2%) | 50.0% (43.3% to 56.7%) |
| True odds (the ceiling) | 98.1% (96.8% to 99.0%) | 98.2% (97.1% to 99.0%) | 98.4% (96.9% to 99.4%) | 99.3% (96.0% to 100.0%) | 95.7% (90.8% to 98.6%) | 98.6% (95.9% to 100.0%) |
| Google, no photos | 82.8% (79.9% to 85.5%) | 81.9% (79.3% to 84.4%) | 80.1% (76.4% to 83.5%) | 90.5% (84.4% to 95.6%) | 84.8% (77.8% to 90.6%) | 78.7% (72.7% to 83.9%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.6% to 53.6%) | 50.1% (47.0% to 53.3%) |
| More returns refused | 49.9% (46.4% to 53.4%) | 50.0% (46.9% to 53.1%) |
| More text by the customer | 50.3% (46.5% to 53.8%) | 50.1% (47.0% to 53.3%) |
| More conversations | 50.1% (46.6% to 53.6%) | 50.0% (46.8% to 53.1%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 221 | 0.69 (0.59 to 0.77) | 0.72 (0.62 to 0.79) | 0.35 (0.21 to 0.47) | 0.73 (0.64 to 0.80) |
| Runs into something told in words only | 184 | 0.68 (0.57 to 0.78) | 0.70 (0.59 to 0.78) | 0.30 (0.14 to 0.44) | 0.71 (0.59 to 0.79) |
| Runs into something told by photo only (few) | 6 | 0.49 | 0.49 | -0.09 | 0.49 |
| Runs into something told in words and by photo (few) | 31 | 0.69 (0.40 to 0.87) | 0.76 (0.53 to 0.90) | 0.59 (0.28 to 0.77) | 0.77 (0.56 to 0.89) |
| Runs into something never told | 297 | 0.75 (0.69 to 0.81) | 0.76 (0.69 to 0.81) | 0.69 (0.61 to 0.76) | 0.76 (0.69 to 0.81) |
| Runs into nothing | 10,854 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 952 | 0.85 (0.82 to 0.87) | 0.85 (0.82 to 0.87) | 0.73 (0.69 to 0.76) | 0.85 (0.82 to 0.87) |
| Last contact by email | 4,043 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| Last contact by chat | 2,816 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by phone | 4,513 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.86) |
| 1 conversation | 1,931 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.71 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 3,082 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,255 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 3,104 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 2,304 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.85 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 49 | 0.66 (0.42 to 0.81) | 0.74 (0.52 to 0.87) | 0.56 (0.30 to 0.73) | 0.74 (0.52 to 0.87) |
| Never denied a return | 9,068 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,334 | 0.84 (0.82 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 22 | 0.69 (0.29 to 0.90) | 0.80 (0.47 to 0.95) | 0.82 (0.53 to 0.95) | 0.81 (0.50 to 0.95) |
| No approved return left unsent | 9,038 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.83 to 0.84) |
| Customer for less than a year | 1,453 | 0.77 (0.74 to 0.79) | 0.77 (0.74 to 0.79) | 0.71 (0.68 to 0.74) | 0.77 (0.74 to 0.79) |
| Customer for a year or more | 9,919 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 687 | 0.69 (0.65 to 0.74) | 0.73 (0.68 to 0.77) | 0.60 (0.55 to 0.65) | 0.72 (0.68 to 0.76) |
| On sale for 3 months or more | 10,685 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 6,984 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 4,388 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 919 | 75.2% (72.2% to 77.9%) | 750 | 87.6% (85.0% to 89.8%) | 81.6% (78.7% to 84.4%) |
| told by photo only | 207 | 44.9% (38.3% to 51.7%) | 202 | 78.7% (72.6% to 84.7%) | 48.5% (41.6% to 55.4%) |
| told in words and by photo | 66 | 80.3% (69.2% to 89.2%) | 36 | 94.4% (81.9% to 100.0%) | 80.6% (65.0% to 91.7%) |
| never told | 290 | 1.7% (0.3% to 4.0%) | 0 | - | - |
| told less than 3 months ago | 79 | 67.1% (56.0% to 77.2%) | 43 | 95.3% (84.5% to 100.0%) | 76.7% (62.3% to 88.4%) |
| told 3 to 12 months ago | 272 | 71.3% (65.4% to 76.6%) | 223 | 88.3% (83.5% to 92.4%) | 72.2% (66.0% to 77.7%) |
| told 1 to 2 years ago | 262 | 70.6% (64.6% to 76.1%) | 223 | 85.2% (80.0% to 89.7%) | 79.4% (73.6% to 84.8%) |
| told more than 2 years ago | 579 | 70.0% (66.1% to 73.7%) | 499 | 84.6% (81.1% to 87.6%) | 73.8% (69.3% to 77.6%) |
| told by email | 471 | 67.1% (62.6% to 71.2%) | 401 | 84.5% (80.7% to 87.8%) | 71.3% (66.7% to 76.1%) |
| told by chat | 329 | 66.6% (61.2% to 71.6%) | 267 | 85.8% (81.1% to 89.9%) | 71.5% (65.8% to 76.8%) |
| told by phone | 392 | 77.0% (72.6% to 81.0%) | 320 | 88.1% (84.1% to 91.2%) | 81.9% (77.3% to 85.9%) |
| told no fact while being denied a return | 1,130 | 69.9% (67.0% to 72.6%) | 935 | 86.3% (84.0% to 88.6%) | 74.7% (71.8% to 77.3%) |
| told a fact while being denied a return | 62 | 75.8% (63.8% to 85.5%) | 53 | 81.1% (68.6% to 90.6%) | 77.4% (64.5% to 88.7%) |
| told no fact about a return approved but never sent | 1,170 | 70.3% (67.6% to 73.0%) | 972 | 86.5% (84.2% to 88.6%) | 74.7% (71.9% to 77.5%) |
| told a fact about a return approved but never sent (few) | 22 | 63.6% (42.4% to 82.6%) | 16 | 56.2% (31.2% to 81.2%) | 81.2% (57.0% to 100.0%) |
| 1 conversation | 193 | 75.6% (69.0% to 81.5%) | 173 | 89.0% (83.5% to 93.6%) | 79.8% (73.2% to 85.5%) |
| 2 or 3 conversations | 376 | 72.3% (67.6% to 77.1%) | 340 | 85.0% (80.8% to 88.5%) | 74.1% (69.1% to 78.5%) |
| 4 to 7 conversations | 377 | 69.0% (63.9% to 73.7%) | 309 | 86.4% (82.1% to 90.0%) | 77.0% (72.0% to 81.4%) |
| 8 or more conversations | 246 | 64.6% (58.1% to 70.8%) | 166 | 84.3% (78.0% to 89.8%) | 66.9% (59.4% to 73.6%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 91 | 7.7% (3.1% to 15.1%) | 48 | 64.6% (50.0% to 79.2%) | 85.4% (72.8% to 95.8%) | 193 | 1.0% (0.0% to 5.6%) |
| petite | 75 | 64.0% (52.7% to 74.4%) | 54 | 87.0% (75.6% to 94.4%) | 66.7% (53.4% to 77.8%) | 100 | 9.0% (3.9% to 16.4%) |
| tall | 72 | 63.9% (52.2% to 75.0%) | 45 | 80.0% (66.2% to 91.1%) | 75.6% (61.3% to 86.7%) | 65 | 3.1% (0.0% to 10.6%) |
| iphone_home | 62 | 79.0% (67.4% to 88.7%) | 54 | 87.0% (75.6% to 94.5%) | 96.3% (87.5% to 100.0%) | 98 | 1.0% (0.0% to 5.6%) |
| hates_synthetics | 56 | 76.8% (64.2% to 87.5%) | 47 | 91.5% (80.1% to 97.9%) | 87.2% (74.8% to 95.7%) | 133 | 3.8% (0.8% to 8.5%) |
| android_home | 55 | 83.6% (71.7% to 92.7%) | 49 | 93.9% (83.5% to 100.0%) | 98.0% (89.3% to 100.0%) | 67 | 0.0% (0.0% to 5.7%) |
| hates_assembly | 55 | 56.4% (43.3% to 69.1%) | 53 | 77.4% (64.5% to 88.7%) | 69.8% (56.5% to 83.0%) | 22 | 0.0% (0.0% to 14.9%) |
| wool_itch | 48 | 93.8% (83.2% to 100.0%) | 34 | 94.1% (80.9% to 100.0%) | 55.9% (38.2% to 73.5%) | 100 | 2.0% (0.0% to 7.0%) |
| wide_feet | 46 | 100.0% (92.0% to 100.0%) | 35 | 91.4% (77.6% to 100.0%) | 60.0% (42.9% to 77.1%) | 53 | 9.4% (1.9% to 20.4%) |
| no_apps | 43 | 95.3% (84.5% to 100.0%) | 43 | 100.0% (91.8% to 100.0%) | 97.7% (87.9% to 100.0%) | 32 | 3.1% (0.0% to 15.7%) |
| tiny_counter | 41 | 58.5% (43.4% to 73.2%) | 39 | 74.4% (58.9% to 87.2%) | 66.7% (51.0% to 79.5%) | 47 | 2.1% (0.0% to 11.1%) |
| partner_vetoes | 37 | 24.3% (11.1% to 40.4%) | 26 | 92.3% (75.9% to 100.0%) | 80.8% (62.1% to 96.2%) | 75 | 0.0% (0.0% to 5.6%) |
| between_sizes | 33 | 63.6% (45.5% to 78.8%) | 29 | 72.4% (54.3% to 86.2%) | 75.9% (57.9% to 89.7%) | 95 | 11.6% (5.3% to 20.2%) |
| vegan | 33 | 93.9% (80.4% to 100.0%) | 20 | 100.0% (83.9% to 100.0%) | 100.0% (83.9% to 100.0%) | 59 | 6.8% (1.7% to 16.2%) |
| helps_parent | 32 | 9.4% (0.0% to 24.2%) | 30 | 60.0% (42.3% to 76.7%) | 53.3% (36.1% to 70.0%) | 58 | 1.7% (0.0% to 9.2%) |
| no_drilling | 31 | 100.0% (89.0% to 100.0%) | 29 | 96.5% (82.8% to 100.0%) | 75.9% (57.9% to 89.7%) | 34 | 0.0% (0.0% to 10.2%) |
| induction_hob (few) | 29 | 100.0% (88.3% to 100.0%) | 28 | 100.0% (87.9% to 100.0%) | 67.9% (49.3% to 85.7%) | 38 | 0.0% (0.0% to 9.4%) |
| low_sugar (few) | 28 | 89.3% (72.8% to 100.0%) | 22 | 100.0% (85.1% to 100.0%) | 68.2% (47.3% to 86.4%) | 29 | 0.0% (0.0% to 13.3%) |
| sleeps_hot (few) | 28 | 96.4% (82.3% to 100.0%) | 26 | 96.2% (81.1% to 100.0%) | 76.9% (58.0% to 92.3%) | 18 | 11.1% (0.0% to 32.8%) |
| small_hands (few) | 28 | 75.0% (56.6% to 89.3%) | 27 | 85.2% (67.5% to 96.3%) | 59.3% (40.7% to 77.8%) | 12 | 0.0% (0.0% to 24.2%) |
| fragrance_sensitive (few) | 26 | 96.2% (81.1% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 66.7% (42.9% to 85.7%) | 25 | 0.0% (0.0% to 14.9%) |
| no_plastic_food (few) | 21 | 100.0% (84.5% to 100.0%) | 20 | 90.0% (69.9% to 100.0%) | 90.0% (69.9% to 100.0%) | 18 | 0.0% (0.0% to 17.6%) |
| big_dog (few) | 20 | 90.0% (69.9% to 100.0%) | 18 | 77.8% (54.8% to 94.4%) | 61.1% (38.6% to 83.3%) | 22 | 0.0% (0.0% to 16.8%) |
| no_outdoor_space (few) | 20 | 100.0% (83.9% to 100.0%) | 16 | 93.8% (71.7% to 100.0%) | 87.5% (64.0% to 100.0%) | 26 | 0.0% (0.0% to 12.9%) |
| nickel_allergy (few) | 18 | 94.4% (74.2% to 100.0%) | 16 | 87.5% (64.0% to 100.0%) | 56.2% (31.2% to 81.2%) | 14 | 0.0% (0.0% to 21.5%) |
| back_injury (few) | 17 | 88.2% (65.7% to 100.0%) | 16 | 81.2% (57.0% to 100.0%) | 56.2% (31.2% to 76.9%) | 24 | 8.3% (0.0% to 25.9%) |
| heavy_chewer (few) | 17 | 76.5% (52.7% to 94.1%) | 17 | 88.2% (65.7% to 100.0%) | 64.7% (41.2% to 88.2%) | 23 | 4.3% (0.0% to 21.0%) |
| narrow_feet (few) | 16 | 81.2% (56.2% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (26.7% to 80.0%) | 27 | 3.7% (0.0% to 18.3%) |
| picky_cat (few) | 16 | 50.0% (25.0% to 75.0%) | 15 | 80.0% (54.8% to 100.0%) | 80.0% (54.8% to 100.0%) | 17 | 11.8% (0.0% to 35.2%) |
| low_vision (few) | 15 | 73.3% (48.0% to 93.3%) | 14 | 78.6% (52.4% to 100.0%) | 57.1% (28.6% to 85.7%) | 21 | 0.0% (0.0% to 16.1%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| one_event (few) | 14 | 14.3% (0.0% to 39.9%) | 14 | 78.6% (52.4% to 100.0%) | 42.9% (21.4% to 71.4%) | 29 | 0.0% (0.0% to 13.3%) |
| small_apartment (few) | 14 | 78.6% (52.4% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 84.6% (57.8% to 100.0%) | 27 | 3.7% (0.0% to 18.3%) |
| old_wiring (few) | 13 | 38.5% (15.4% to 64.5%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 18 | 16.7% (0.0% to 39.2%) |
| noise_sensitive (few) | 10 | 80.0% (49.0% to 100.0%) | 9 | 88.9% | 66.7% | 17 | 0.0% (0.0% to 19.4%) |
| weak_wifi (few) | 10 | 80.0% (49.0% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 80.0% (49.0% to 100.0%) | 12 | 8.3% |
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
| everyday | 10,803 | 204 | 0.939 (0.922 to 0.956) | 59.3% (51.9% to 66.3%) | 1.1% (0.9% to 1.3%) |
| twins | 1,977 | 988 | 0.932 (0.921 to 0.942) | 72.5% (69.6% to 75.2%) | 2.8% (1.8% to 4.1%) |

### What the photos add

Everyday orders with a photo in view, 4,388: ranking score 0.764 (0.749 to 0.779) with photos, 0.775 (0.760 to 0.789) without, difference -0.010 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 750 | 87.6% (85.0% to 89.9%) | 87.5% (84.9% to 89.7%) | +0.1 (-0.7 to +0.9) |
| told by photo only | 202 | 78.7% (72.6% to 84.2%) | 58.9% (52.0% to 65.8%) | +19.8 (+13.6 to +26.2) |
| told in words and by photo | 36 | 94.4% (81.9% to 100.0%) | 94.4% (81.9% to 100.0%) | +0.0 (-11.3 to +11.3) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 275 | 211 | +0.01 (-0.08 to +0.11) | -0.01 (-0.09 to +0.07) | -0.05 (-0.13 to +0.03) |
| twins, over or somebody else's, against all others | 275 | 713 | -0.07 (-0.15 to +0.01) | -0.07 (-0.13 to -0.01) | -0.11 (-0.17 to -0.05) |
| twins, over | 137 | 211 | -0.03 (-0.14 to +0.08) | +0.01 (-0.08 to +0.10) | -0.07 (-0.15 to +0.02) |
| twins, somebody else's | 138 | 211 | +0.06 (-0.06 to +0.17) | -0.03 (-0.13 to +0.07) | -0.04 (-0.14 to +0.06) |
| twins, no problem with this product | 502 | 211 | +0.11 (+0.03 to +0.20) | +0.08 (+0.01 to +0.16) | +0.08 (+0.00 to +0.16) |
| everyday, any | 884 | 9425 | +0.08 (+0.04 to +0.14) | +0.03 (-0.01 to +0.07) | +0.03 (-0.01 to +0.08) |
| everyday, over | 36 | 9425 | +0.15 (-0.04 to +0.36) | +0.19 (+0.05 to +0.34) | +0.16 (+0.03 to +0.28) |
| everyday, no problem with this product | 852 | 9425 | +0.08 (+0.03 to +0.14) | +0.03 (-0.02 to +0.07) | +0.03 (-0.01 to +0.07) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 13,353 | 0 | 0 | 93,025,373 | 5,308 | 41,527 | 0.63 |
| test | tables | 13,352 | 0 | 0 | 55,662,099 | 3,310 | 25,240 | 0.48 |
| test | no_photos | 5,167 | 0 | 0 | 47,186,260 | 7,853 | 39,887 | 0.58 |
| past | messy | 6,865 | 0 | 0 | 29,237,786 | 3,215 | 29,529 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KFH6AWMSPGK | Men's Pleated Wool Trousers | 40% | 43% | 46% | 41% | 50% | yes |
| Twins: told by photo only | K6FRS63PH64 | Ergonomic Mesh Office Chair with Headrest | 20% | 19% | 30% | 19% | 43% | no |
| Twins: told something that is no problem with this product | K7JJH3S7KSS | Reversible Belt with Metal Buckle | 14% | 14% | 19% | 15% | 7% | no |
| Twins: told only old news or somebody else's problem | KH44CZAYRKH | Wet Cat Food Variety Pack, 24 x 3 oz | 4% | 4% | 15% | 4% | 2% | no |
| Twins: told nothing on the subject | KDEHTEDXRPR | Over-Ear Noise Cancelling Headphones | 11% | 14% | 15% | 14% | 6% | no |
| Everyday: runs into something told in words | K4M6RG9JAT5 | Men's Shawl Collar Tuxedo Jacket | 44% | 42% | 42% | 42% | 82% | no |
| Everyday: runs into something a photo showed | KSH3J3NEF6Y | Women's V-Neck Pullover Sweater | 33% | 39% | 43% | 38% | 69% | no |
| Everyday: runs into something never told | KBMWNH9RYFM | Petite Wrap Dress, 3/4 Sleeve | 21% | 20% | 25% | 21% | 28% | no |
| Everyday: a false lead | KME992WN2M3 | Clay Litter, 50 lb | 8% | 7% | 13% | 7% | 6% | no |
| Everyday: runs into nothing and came back | KKWHFZ7CEYA | Kids' Slip-On Play Shoes | 21% | 19% | 20% | 19% | 38% | yes |
| Everyday: runs into nothing and was kept | KFEV9CY2VNB | Chef's Knife, 8 in, High-Carbon Steel | 6% | 6% | 11% | 6% | 7% | no |
| All test orders: the customer told a fact while being denied a return | KART745TNSY | Petite Wrap Dress, 3/4 Sleeve | 27% | 28% | 28% | 27% | 10% | no |
