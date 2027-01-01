# Report: live-test

> **PROVISIONAL: 14,405 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 7,380 of 9,410 past orders.**

Made 2027-01-01 22:24 UTC from 14,405 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.089 to -0.076), n = 12,261 of 4,158 customers<br>What M1 can show is limited: 241 of these orders (2.0% (1.7% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.011 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.089 to -0.076), n = 12,261 of 4,158 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to -0.000), n = 12,261 of 4,158 customers<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.002). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.020), n = 12,261 of 4,158 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.0% (83.5% to 88.3%), n = 849<br>Google minus GBM, hard twins: right twins +8.4 (+5.2 to +11.5) points, n = 849<br>Hard pairs whose other customer told of something harmless here, 544: Google 84.2% (80.9% to 87.1%), GBM 75.5% (71.8% to 79.0%).<br>Hard pairs whose other customer told of something over, and said so, 149: Google 91.3% (85.7% to 95.3%), GBM 81.2% (74.2% to 87.2%).<br>Of these, an agent answered that it does not stand in the way, 76: Google 89.5% (80.6% to 96.0%), GBM 73.7% (62.8% to 82.9%).<br>Of these, an agent did not answer that it does not stand in the way, 73: Google 93.2% (85.0% to 98.6%), GBM 89.0% (79.8% to 95.9%).<br>Hard pairs whose other customer told of somebody else's problem, 156: Google 87.2% (81.0% to 92.3%), GBM 81.4% (74.6% to 87.2%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (3.0 to 3.6) points, n = 12,261 of 4,158 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+3.0 to +3.6) points, n = 12,261 of 4,158 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.9% (71.4% to 85.2%), n = 142<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.3% (53.1% to 69.0%), n = 142<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.6 (+10.7 to +24.6) points, n = 142<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 142 pairs: 78.9% (71.4% to 85.2%) with photos, 61.3% (53.1% to 69.0%) without. The photos move Google from the wrong customer to the right one in 27 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 99 pairs remain without the 43 in which a customer's words describe another view than the picture: 78.8% (69.7% to 86.9%) with photos, 59.6% (49.5% to 68.7%) without. The photos move Google from the wrong customer to the right one in 20 pairs and from the right one to the wrong one in 1.<br>All 155 hard pairs told by photo only: 79.3% (72.3% to 85.8%) with photos, 61.3% (53.4% to 69.0%) without. The photos move Google from the wrong customer to the right one in 30 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.2% (46.3% to 61.8%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.023 (-0.068 to 0.111), n = 223 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 12,261 of 4,158 customers<br>The gain is too small to matter. |

## Everyday orders: 12,261, of 4,158 customers

Orders of one customer are alike, so they tell as much as 6,807 independent orders would about the true odds, and as 10,850 about what came back.

13.9% (13.2% to 14.5%) came back. Saying that of every order would give a log loss of 0.402 (0.391 to 0.414).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.822 to 0.837) | 0.744 (0.732 to 0.756) | 0.355 (0.344 to 0.366) | 0.4 (0.2 to 0.6) | +0.3 (+0.1 to +0.6) |
| GBM | 0.839 (0.831 to 0.846) | 0.749 (0.736 to 0.761) | 0.353 (0.342 to 0.365) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.4) |
| Google | 0.757 (0.747 to 0.766) | 0.724 (0.710 to 0.737) | 0.372 (0.362 to 0.384) | 3.3 (3.0 to 3.6) | +3.3 (+3.0 to +3.6) |
| GBM + Google | 0.838 (0.830 to 0.845) | 0.749 (0.736 to 0.761) | 0.353 (0.343 to 0.365) | 0.5 (0.4 to 0.8) | -0.1 (-0.3 to +0.2) |
| GBM, same formula without Google | 0.839 (0.831 to 0.846) | 0.749 (0.736 to 0.761) | 0.353 (0.342 to 0.365) | 0.4 (0.3 to 0.7) | -0.0 (-0.3 to +0.2) |
| GBM, tables only | 0.839 (0.831 to 0.846) | 0.747 (0.735 to 0.759) | 0.354 (0.344 to 0.365) | 0.4 (0.3 to 0.7) | +0.3 (+0.1 to +0.5) |
| GBM told the facts by hand | 0.840 (0.832 to 0.848) | 0.752 (0.739 to 0.764) | 0.351 (0.341 to 0.363) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google, tables only | 0.781 (0.771 to 0.790) | 0.727 (0.714 to 0.740) | 0.364 (0.352 to 0.375) | 1.2 (0.9 to 1.4) | +1.1 (+0.8 to +1.4) |
| Average of GBM and Google | 0.814 (0.805 to 0.822) | 0.741 (0.728 to 0.754) | 0.358 (0.347 to 0.369) | 1.8 (1.5 to 2.0) | +1.8 (+1.5 to +2.0) |
| The product's past return rate | 0.768 (0.758 to 0.778) | 0.720 (0.708 to 0.733) | 0.365 (0.354 to 0.377) | 0.3 (0.2 to 0.6) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.798 to 0.821) | 0.313 (0.302 to 0.325) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.012 to -0.007) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.066 to +0.080) | +0.021 (+0.014 to +0.027) | -0.017 (-0.021 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.011 to -0.006) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.082 (+0.076 to +0.089) | +0.025 (+0.019 to +0.032) | -0.019 (-0.023 to -0.016) |
| GBM minus GBM + Google | +0.001 (+0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.081 (-0.087 to -0.075) | -0.025 (-0.031 to -0.020) | +0.019 (+0.016 to +0.022) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.3% to 16.6%) | 28.2% (27.5% to 29.0%) | 46.6% (45.6% to 47.4%) |
| GBM | 16.6% (15.9% to 17.2%) | 28.8% (28.0% to 29.6%) | 47.4% (46.5% to 48.3%) |
| Google | 14.4% (13.7% to 15.0%) | 25.9% (25.2% to 26.9%) | 43.9% (42.9% to 44.8%) |
| GBM + Google | 16.7% (16.1% to 17.3%) | 28.9% (28.1% to 29.7%) | 47.5% (46.6% to 48.4%) |
| GBM, same formula without Google | 16.6% (15.9% to 17.2%) | 28.8% (28.0% to 29.6%) | 47.4% (46.5% to 48.3%) |
| GBM, tables only | 16.2% (15.6% to 16.9%) | 28.4% (27.7% to 29.3%) | 46.9% (46.0% to 47.8%) |
| GBM told the facts by hand | 17.0% (16.4% to 17.6%) | 29.1% (28.3% to 29.9%) | 47.6% (46.7% to 48.5%) |
| Google, tables only | 14.9% (14.3% to 15.6%) | 26.6% (25.7% to 27.4%) | 44.5% (43.6% to 45.4%) |
| Average of GBM and Google | 16.0% (15.4% to 16.7%) | 27.8% (27.0% to 28.7%) | 46.3% (45.4% to 47.2%) |
| The product's past return rate | 13.0% (12.4% to 13.7%) | 24.3% (23.5% to 25.1%) | 42.9% (42.0% to 43.9%) |
| True odds (the ceiling) | 25.1% (24.6% to 25.5%) | 39.1% (38.4% to 39.7%) | 56.6% (55.9% to 57.2%) |

## Twin orders: 2,144, of 2,144 customers

25.5% (23.7% to 27.3%) came back. Saying that of every order would give a log loss of 0.568 (0.549 to 0.587).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.536 (0.508 to 0.563) | 0.644 (0.618 to 0.670) | 0.576 (0.545 to 0.607) | 8.7 (8.3 to 9.3) | -8.6 (-9.1 to -8.1) |
| GBM | 0.669 (0.647 to 0.691) | 0.684 (0.658 to 0.709) | 0.544 (0.516 to 0.572) | 6.9 (6.5 to 7.3) | -6.9 (-7.3 to -6.5) |
| Google | 0.658 (0.635 to 0.679) | 0.670 (0.646 to 0.695) | 0.604 (0.579 to 0.628) | 8.7 (8.1 to 9.7) | +8.5 (+7.5 to +9.4) |
| GBM + Google | 0.710 (0.690 to 0.729) | 0.695 (0.669 to 0.721) | 0.535 (0.508 to 0.562) | 6.3 (5.9 to 6.8) | -6.3 (-6.8 to -5.9) |
| GBM, same formula without Google | 0.669 (0.647 to 0.691) | 0.684 (0.658 to 0.709) | 0.546 (0.517 to 0.574) | 7.3 (6.8 to 7.7) | -7.3 (-7.7 to -6.8) |
| GBM, tables only | 0.541 (0.513 to 0.569) | 0.640 (0.613 to 0.666) | 0.579 (0.547 to 0.611) | 8.9 (8.5 to 9.5) | -8.9 (-9.4 to -8.5) |
| GBM told the facts by hand | 0.795 (0.779 to 0.810) | 0.726 (0.701 to 0.750) | 0.506 (0.482 to 0.528) | 1.8 (1.3 to 2.2) | -1.7 (-2.2 to -1.3) |
| Google, tables only | 0.522 (0.493 to 0.551) | 0.634 (0.608 to 0.660) | 0.580 (0.548 to 0.610) | 7.6 (7.1 to 8.2) | -6.9 (-7.4 to -6.4) |
| Average of GBM and Google | 0.710 (0.689 to 0.729) | 0.688 (0.663 to 0.713) | 0.527 (0.504 to 0.549) | 2.9 (2.4 to 3.5) | +0.8 (+0.2 to +1.4) |
| The product's past return rate | 0.492 (0.464 to 0.519) | 0.625 (0.599 to 0.651) | 0.585 (0.553 to 0.617) | 9.1 (8.6 to 9.5) | -9.1 (-9.5 to -8.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.785 (0.762 to 0.807) | 0.466 (0.441 to 0.489) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.133 (-0.147 to -0.120) | -0.040 (-0.052 to -0.028) | +0.032 (+0.025 to +0.039) |
| Regression minus Google | -0.122 (-0.150 to -0.092) | -0.026 (-0.052 to +0.001) | -0.028 (-0.059 to +0.002) |
| Regression minus GBM + Google | -0.174 (-0.189 to -0.159) | -0.051 (-0.065 to -0.038) | +0.041 (+0.033 to +0.049) |
| GBM minus Google | +0.012 (-0.013 to +0.037) | +0.014 (-0.009 to +0.037) | -0.060 (-0.088 to -0.033) |
| GBM minus GBM + Google | -0.040 (-0.046 to -0.035) | -0.011 (-0.017 to -0.007) | +0.009 (+0.006 to +0.012) |
| Google minus GBM + Google | -0.052 (-0.075 to -0.031) | -0.026 (-0.045 to -0.006) | +0.069 (+0.044 to +0.095) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.5% (7.9% to 9.7%) | 17.7% (16.4% to 18.6%) | 31.4% (30.1% to 32.7%) |
| GBM | 10.1% (9.3% to 10.8%) | 19.7% (18.6% to 20.8%) | 35.7% (34.3% to 36.9%) |
| Google | 8.5% (7.7% to 9.1%) | 17.2% (16.2% to 18.1%) | 32.1% (30.9% to 33.3%) |
| GBM + Google | 10.6% (9.8% to 11.4%) | 20.1% (19.1% to 21.1%) | 36.6% (35.3% to 37.8%) |
| GBM, same formula without Google | 10.1% (9.3% to 10.8%) | 19.7% (18.6% to 20.8%) | 35.7% (34.3% to 36.9%) |
| GBM, tables only | 8.6% (7.8% to 9.5%) | 17.1% (16.0% to 18.2%) | 31.8% (30.5% to 33.1%) |
| GBM told the facts by hand | 11.9% (11.3% to 12.5%) | 22.7% (21.8% to 23.5%) | 39.7% (38.5% to 40.8%) |
| Google, tables only | 8.3% (7.6% to 9.3%) | 16.8% (15.7% to 18.0%) | 31.8% (30.4% to 33.1%) |
| Average of GBM and Google | 11.1% (10.4% to 11.8%) | 19.6% (18.8% to 20.7%) | 34.2% (33.1% to 35.4%) |
| The product's past return rate | 8.6% (8.1% to 9.2%) | 16.5% (15.9% to 17.4%) | 30.1% (29.2% to 31.3%) |
| True odds (the ceiling) | 14.7% (14.3% to 15.0%) | 26.7% (26.1% to 27.3%) | 46.2% (45.4% to 47.0%) |

## Twins: 1,072 pairs, 849 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 849 | All pairs, 1,072 | The other customer told something that is no problem with this product, 544 | The other customer told only of something that is over, and said so, 149 | The other customer told only of somebody else's problem, 156 | The other customer told nothing on the subject, 223 |
|---|---|---|---|---|---|---|
| Regression | 53.0% (49.5% to 56.3%) | 50.6% (47.6% to 53.7%) | 51.8% (47.6% to 56.1%) | 53.7% (45.6% to 61.8%) | 56.4% (48.6% to 64.7%) | 41.3% (34.5% to 47.8%) |
| GBM | 77.6% (74.7% to 80.5%) | 74.2% (71.5% to 77.0%) | 75.5% (71.8% to 79.0%) | 81.2% (74.2% to 87.2%) | 81.4% (74.6% to 87.2%) | 61.4% (54.7% to 68.2%) |
| Google | 86.0% (83.5% to 88.3%) | 85.7% (83.5% to 87.9%) | 84.2% (80.9% to 87.1%) | 91.3% (85.7% to 95.3%) | 87.2% (81.0% to 91.7%) | 84.8% (79.5% to 89.2%) |
| GBM + Google | 85.3% (82.7% to 87.6%) | 83.4% (81.0% to 85.6%) | 84.2% (80.9% to 87.1%) | 86.6% (80.2% to 92.0%) | 87.8% (81.8% to 93.0%) | 76.2% (70.2% to 82.1%) |
| GBM, same formula without Google | 77.6% (74.7% to 80.5%) | 74.2% (71.5% to 77.0%) | 75.5% (71.8% to 79.0%) | 81.2% (74.2% to 87.2%) | 81.4% (74.6% to 87.2%) | 61.4% (54.7% to 68.2%) |
| GBM, tables only | 53.4% (49.9% to 56.7%) | 50.1% (47.1% to 53.1%) | 50.7% (46.5% to 54.9%) | 57.0% (49.0% to 64.7%) | 59.0% (51.1% to 66.7%) | 37.7% (30.9% to 44.2%) |
| GBM told the facts by hand | 93.5% (91.7% to 95.2%) | 93.7% (92.0% to 95.1%) | 96.7% (94.8% to 98.0%) | 77.2% (69.8% to 83.9%) | 98.1% (94.5% to 100.0%) | 94.2% (90.3% to 96.9%) |
| Google, tables only | 53.6% (50.2% to 56.9%) | 51.5% (48.5% to 54.8%) | 50.5% (46.4% to 54.8%) | 61.1% (53.0% to 69.1%) | 57.0% (49.2% to 64.7%) | 43.5% (36.8% to 50.2%) |
| Average of GBM and Google | 88.0% (85.6% to 90.1%) | 87.1% (85.0% to 89.2%) | 86.2% (83.1% to 89.1%) | 92.0% (86.5% to 96.0%) | 90.4% (84.7% to 94.2%) | 83.9% (78.5% to 88.3%) |
| The product's past return rate | 50.0% (46.6% to 53.4%) | 50.0% (47.0% to 53.0%) | 50.0% (45.8% to 54.2%) | 50.0% (42.1% to 57.9%) | 50.0% (42.2% to 57.8%) | 50.0% (43.5% to 56.5%) |
| True odds (the ceiling) | 98.0% (96.8% to 98.8%) | 98.1% (97.1% to 98.9%) | 98.4% (96.9% to 99.3%) | 99.3% (96.3% to 100.0%) | 95.5% (91.0% to 98.7%) | 98.7% (96.1% to 100.0%) |
| Google, no photos | 82.6% (79.9% to 85.0%) | 81.7% (79.3% to 84.0%) | 80.2% (76.6% to 83.3%) | 89.9% (84.0% to 94.6%) | 84.0% (77.4% to 89.1%) | 78.5% (72.6% to 83.9%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.8% to 53.5%) | 50.1% (47.1% to 53.1%) |
| More returns refused | 49.9% (46.6% to 53.3%) | 50.0% (47.1% to 53.0%) |
| More text by the customer | 50.3% (46.9% to 53.7%) | 50.2% (47.2% to 53.3%) |
| More conversations | 49.5% (46.2% to 52.9%) | 49.4% (46.4% to 52.4%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 241 | 0.68 (0.60 to 0.76) | 0.71 (0.63 to 0.78) | 0.35 (0.20 to 0.47) | 0.72 (0.64 to 0.79) |
| Runs into something told in words only | 199 | 0.68 (0.57 to 0.77) | 0.69 (0.57 to 0.78) | 0.30 (0.14 to 0.44) | 0.70 (0.59 to 0.78) |
| Runs into something told by photo only (few) | 8 | 0.62 | 0.55 | 0.26 | 0.55 |
| Runs into something told in words and by photo (few) | 34 | 0.68 (0.42 to 0.84) | 0.75 (0.52 to 0.88) | 0.52 (0.23 to 0.73) | 0.77 (0.57 to 0.88) |
| Runs into something never told | 310 | 0.76 (0.70 to 0.81) | 0.76 (0.70 to 0.81) | 0.69 (0.61 to 0.76) | 0.76 (0.70 to 0.81) |
| Runs into nothing | 11,710 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 1,028 | 0.85 (0.83 to 0.87) | 0.85 (0.83 to 0.88) | 0.72 (0.69 to 0.75) | 0.85 (0.83 to 0.87) |
| Last contact by email | 4,348 | 0.83 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 3,036 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by phone | 4,877 | 0.84 (0.83 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.78) | 0.84 (0.83 to 0.86) |
| 1 conversation | 2,090 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.71 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 3,303 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,537 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 3,331 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.88) |
| Was denied a return before | 2,471 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.74 (0.72 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return | 52 | 0.67 (0.43 to 0.80) | 0.76 (0.56 to 0.87) | 0.58 (0.33 to 0.74) | 0.75 (0.54 to 0.87) |
| Never denied a return | 9,790 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,522 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.87) | 0.78 (0.76 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 23 | 0.73 (0.30 to 0.92) | 0.82 (0.49 to 0.95) | 0.84 (0.56 to 0.96) | 0.83 (0.52 to 0.97) |
| No approved return left unsent | 9,739 | 0.83 (0.82 to 0.83) | 0.83 (0.83 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 1,566 | 0.76 (0.74 to 0.79) | 0.77 (0.74 to 0.80) | 0.72 (0.68 to 0.74) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 10,695 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 757 | 0.69 (0.64 to 0.73) | 0.72 (0.67 to 0.75) | 0.60 (0.55 to 0.64) | 0.71 (0.67 to 0.75) |
| On sale for 3 months or more | 11,504 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 7,542 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.76) | 0.83 (0.82 to 0.84) |
| At least one photo | 4,719 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 996 | 74.8% (71.8% to 77.6%) | 813 | 87.3% (84.9% to 89.7%) | 80.9% (78.1% to 83.5%) |
| told by photo only | 224 | 45.5% (39.1% to 52.2%) | 217 | 77.9% (71.9% to 83.0%) | 47.9% (41.0% to 54.8%) |
| told in words and by photo | 75 | 81.3% (71.1% to 89.0%) | 42 | 95.2% (84.2% to 100.0%) | 81.0% (66.7% to 92.9%) |
| never told | 302 | 1.7% (0.3% to 3.8%) | 0 | - | - |
| told less than 3 months ago | 88 | 65.9% (55.2% to 75.6%) | 47 | 93.6% (82.8% to 100.0%) | 76.6% (62.8% to 87.2%) |
| told 3 to 12 months ago | 293 | 71.7% (65.9% to 77.0%) | 240 | 88.8% (84.1% to 92.5%) | 72.5% (66.2% to 77.9%) |
| told 1 to 2 years ago | 283 | 69.6% (64.0% to 74.9%) | 239 | 84.9% (79.8% to 89.5%) | 78.2% (72.6% to 83.3%) |
| told more than 2 years ago | 631 | 70.2% (66.5% to 73.7%) | 546 | 84.1% (80.8% to 86.9%) | 73.1% (69.2% to 76.6%) |
| told by email | 515 | 68.2% (63.7% to 72.3%) | 439 | 85.4% (81.8% to 88.8%) | 70.8% (66.4% to 74.9%) |
| told by chat | 350 | 65.7% (60.4% to 71.1%) | 282 | 84.4% (79.7% to 88.3%) | 70.9% (65.4% to 76.2%) |
| told by phone | 430 | 76.0% (71.7% to 80.0%) | 351 | 87.2% (83.3% to 90.3%) | 81.2% (76.8% to 85.2%) |
| told no fact while being denied a return | 1,231 | 69.8% (67.1% to 72.3%) | 1,018 | 86.1% (83.8% to 88.0%) | 74.2% (71.4% to 77.0%) |
| told a fact while being denied a return | 64 | 76.6% (64.8% to 86.4%) | 54 | 79.6% (67.1% to 90.7%) | 75.9% (63.0% to 87.0%) |
| told no fact about a return approved but never sent | 1,273 | 70.2% (67.5% to 72.8%) | 1,056 | 86.2% (84.0% to 88.3%) | 74.2% (71.4% to 76.7%) |
| told a fact about a return approved but never sent (few) | 22 | 63.6% (42.4% to 82.6%) | 16 | 56.2% (31.2% to 81.2%) | 81.2% (57.0% to 100.0%) |
| 1 conversation | 203 | 75.9% (69.3% to 81.8%) | 183 | 88.5% (83.1% to 92.4%) | 80.9% (74.6% to 86.9%) |
| 2 or 3 conversations | 416 | 72.6% (68.1% to 76.7%) | 374 | 83.7% (79.6% to 87.4%) | 73.3% (68.6% to 77.8%) |
| 4 to 7 conversations | 409 | 68.5% (63.8% to 73.1%) | 338 | 87.0% (83.0% to 90.5%) | 76.0% (71.2% to 80.8%) |
| 8 or more conversations | 267 | 64.4% (58.1% to 70.3%) | 177 | 84.8% (78.7% to 89.8%) | 66.1% (58.9% to 72.9%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 99 | 8.1% (3.0% to 15.2%) | 50 | 64.0% (50.0% to 76.0%) | 84.0% (71.5% to 92.0%) | 204 | 1.0% (0.0% to 5.3%) |
| tall | 83 | 62.6% (51.1% to 73.2%) | 52 | 80.8% (68.1% to 90.4%) | 73.1% (59.6% to 84.6%) | 67 | 3.0% (0.0% to 10.3%) |
| petite | 81 | 64.2% (53.2% to 74.1%) | 58 | 84.5% (73.1% to 93.1%) | 65.5% (52.7% to 77.6%) | 111 | 8.1% (3.5% to 14.8%) |
| iphone_home | 67 | 79.1% (67.9% to 89.5%) | 59 | 88.1% (77.5% to 94.9%) | 96.6% (88.5% to 100.0%) | 109 | 0.9% (0.0% to 5.0%) |
| hates_assembly | 60 | 53.3% (40.0% to 65.4%) | 58 | 74.1% (61.6% to 84.5%) | 67.2% (54.4% to 79.3%) | 24 | 0.0% (0.0% to 13.8%) |
| android_home | 59 | 84.8% (73.5% to 93.2%) | 53 | 94.3% (84.6% to 100.0%) | 98.1% (90.1% to 100.0%) | 72 | 0.0% (0.0% to 5.3%) |
| hates_synthetics | 58 | 75.9% (63.5% to 85.0%) | 48 | 89.6% (77.8% to 97.9%) | 85.4% (72.8% to 95.8%) | 143 | 3.5% (0.7% to 7.9%) |
| wool_itch | 52 | 94.2% (84.4% to 100.0%) | 37 | 94.6% (82.3% to 100.0%) | 54.0% (37.8% to 70.3%) | 105 | 1.9% (0.0% to 6.7%) |
| wide_feet | 48 | 100.0% (92.3% to 100.0%) | 37 | 91.9% (78.7% to 100.0%) | 59.5% (43.2% to 75.7%) | 53 | 9.4% (1.9% to 20.4%) |
| no_apps | 47 | 93.6% (82.8% to 100.0%) | 47 | 97.9% (88.9% to 100.0%) | 97.9% (88.9% to 100.0%) | 35 | 2.9% (0.0% to 14.5%) |
| tiny_counter | 45 | 62.2% (47.6% to 75.6%) | 43 | 76.7% (62.3% to 88.4%) | 65.1% (50.2% to 79.1%) | 51 | 2.0% (0.0% to 10.3%) |
| partner_vetoes | 42 | 21.4% (9.5% to 36.2%) | 29 | 93.1% (78.0% to 100.0%) | 82.8% (65.5% to 93.1%) | 85 | 0.0% (0.0% to 5.1%) |
| vegan | 37 | 94.6% (82.3% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 61 | 6.6% (1.6% to 15.7%) |
| helps_parent | 36 | 8.3% (0.0% to 21.8%) | 34 | 58.8% (41.2% to 73.6%) | 55.9% (38.2% to 71.1%) | 61 | 1.6% (0.0% to 8.7%) |
| between_sizes | 34 | 64.7% (47.1% to 79.4%) | 30 | 73.3% (55.5% to 90.0%) | 73.3% (55.5% to 86.7%) | 103 | 12.6% (6.3% to 21.5%) |
| induction_hob | 34 | 100.0% (89.8% to 100.0%) | 33 | 100.0% (89.6% to 100.0%) | 63.6% (45.5% to 78.8%) | 46 | 2.2% (0.0% to 11.3%) |
| no_drilling | 33 | 100.0% (89.6% to 100.0%) | 31 | 96.8% (83.8% to 100.0%) | 77.4% (60.2% to 90.3%) | 40 | 0.0% (0.0% to 8.8%) |
| sleeps_hot | 32 | 96.9% (84.3% to 100.0%) | 30 | 93.3% (78.7% to 100.0%) | 76.7% (59.1% to 90.0%) | 22 | 9.1% (0.0% to 27.8%) |
| small_hands | 31 | 77.4% (60.2% to 90.3%) | 30 | 86.7% (70.3% to 96.7%) | 60.0% (40.0% to 76.7%) | 12 | 0.0% (0.0% to 24.2%) |
| low_sugar (few) | 29 | 89.7% (73.6% to 100.0%) | 23 | 100.0% (85.7% to 100.0%) | 69.6% (47.8% to 87.0%) | 31 | 0.0% (0.0% to 12.9%) |
| fragrance_sensitive (few) | 26 | 96.2% (81.1% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 66.7% (42.9% to 85.7%) | 28 | 0.0% (0.0% to 13.3%) |
| big_dog (few) | 23 | 91.3% (73.1% to 100.0%) | 19 | 79.0% (56.7% to 94.7%) | 63.2% (41.0% to 84.2%) | 22 | 0.0% (0.0% to 16.8%) |
| no_outdoor_space (few) | 22 | 100.0% (85.1% to 100.0%) | 18 | 94.4% (74.2% to 100.0%) | 83.3% (60.8% to 100.0%) | 30 | 0.0% (0.0% to 11.3%) |
| no_plastic_food (few) | 22 | 100.0% (85.1% to 100.0%) | 21 | 90.5% (71.1% to 100.0%) | 90.5% (71.1% to 100.0%) | 21 | 0.0% (0.0% to 15.5%) |
| back_injury (few) | 21 | 90.5% (71.1% to 100.0%) | 20 | 85.0% (64.0% to 100.0%) | 50.0% (29.9% to 70.1%) | 30 | 10.0% (0.0% to 25.7%) |
| heavy_chewer (few) | 19 | 79.0% (56.7% to 94.7%) | 19 | 89.5% (68.6% to 100.0%) | 63.2% (36.8% to 84.2%) | 24 | 4.2% (0.0% to 20.2%) |
| nickel_allergy (few) | 19 | 94.7% (75.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 58.8% (35.3% to 82.3%) | 14 | 0.0% (0.0% to 21.5%) |
| picky_cat (few) | 19 | 47.4% (26.3% to 73.7%) | 18 | 77.8% (54.8% to 94.4%) | 83.3% (60.8% to 100.0%) | 18 | 11.1% (0.0% to 33.5%) |
| low_vision (few) | 16 | 75.0% (50.0% to 93.8%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) | 22 | 0.0% (0.0% to 15.5%) |
| narrow_feet (few) | 16 | 81.2% (56.2% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (26.7% to 80.0%) | 29 | 3.5% (0.0% to 17.2%) |
| small_apartment (few) | 15 | 80.0% (54.8% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 31 | 3.2% (0.0% to 16.2%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 24 | 0.0% (0.0% to 14.3%) |
| old_wiring (few) | 14 | 42.9% (21.4% to 71.4%) | 14 | 85.7% (60.1% to 100.0%) | 71.4% (42.9% to 92.9%) | 20 | 20.0% (5.0% to 41.6%) |
| one_event (few) | 14 | 14.3% (0.0% to 39.9%) | 14 | 78.6% (52.4% to 100.0%) | 42.9% (21.4% to 71.4%) | 31 | 0.0% (0.0% to 12.5%) |
| noise_sensitive (few) | 10 | 80.0% (49.0% to 100.0%) | 9 | 88.9% | 66.7% | 18 | 0.0% (0.0% to 18.4%) |
| weak_wifi (few) | 10 | 80.0% (49.0% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 80.0% (49.0% to 100.0%) | 13 | 7.7% (0.0% to 33.3%) |
| mouthing_toddler (few) | 9 | 55.6% | 9 | 55.6% | 77.8% | 20 | 0.0% (0.0% to 18.4%) |
| big_head (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 4 | 0.0% |
| no_caffeine (few) | 6 | 83.3% | 5 | 60.0% | 80.0% | 8 | 0.0% |
| narrow_stairs (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 12 | 25.0% (0.0% to 54.5%) |
| old_tv (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 13 | 0.0% (0.0% to 22.8%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 4 | 25.0% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 11 | 9.1% (0.0% to 37.7%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 11 | 0.0% (0.0% to 25.9%) |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 11,644 | 223 | 0.938 (0.919 to 0.954) | 57.9% (50.7% to 64.7%) | 1.1% (0.9% to 1.3%) |
| twins | 2,144 | 1,072 | 0.930 (0.919 to 0.940) | 72.7% (69.9% to 75.3%) | 2.8% (1.9% to 4.0%) |

### What the photos add

Everyday orders with a photo in view, 4,718: ranking score 0.764 (0.748 to 0.778) with photos, 0.774 (0.760 to 0.788) without, difference -0.010 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 813 | 87.3% (84.9% to 89.7%) | 87.2% (84.7% to 89.5%) | +0.1 (-0.6 to +0.9) |
| told by photo only | 217 | 77.9% (71.9% to 83.4%) | 58.5% (51.9% to 65.4%) | +19.4 (+13.5 to +25.4) |
| told in words and by photo | 42 | 95.2% (84.2% to 100.0%) | 95.2% (84.2% to 100.0%) | +0.0 (-9.9 to +9.9) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 305 | 223 | +0.02 (-0.07 to +0.11) | -0.01 (-0.09 to +0.06) | -0.05 (-0.13 to +0.02) |
| twins, over or somebody else's, against all others | 305 | 767 | -0.06 (-0.14 to +0.01) | -0.08 (-0.13 to -0.01) | -0.11 (-0.17 to -0.05) |
| twins, over | 149 | 223 | -0.02 (-0.12 to +0.08) | +0.02 (-0.07 to +0.10) | -0.06 (-0.14 to +0.02) |
| twins, somebody else's | 156 | 223 | +0.07 (-0.04 to +0.18) | -0.04 (-0.13 to +0.05) | -0.05 (-0.14 to +0.04) |
| twins, no problem with this product | 544 | 223 | +0.12 (+0.03 to +0.20) | +0.09 (+0.02 to +0.16) | +0.08 (+0.01 to +0.15) |
| everyday, any | 956 | 10163 | +0.09 (+0.04 to +0.14) | +0.03 (-0.01 to +0.07) | +0.03 (-0.00 to +0.08) |
| everyday, over | 40 | 10163 | +0.10 (-0.09 to +0.30) | +0.18 (+0.04 to +0.31) | +0.15 (+0.02 to +0.27) |
| everyday, no problem with this product | 920 | 10163 | +0.09 (+0.04 to +0.14) | +0.03 (-0.01 to +0.06) | +0.03 (-0.00 to +0.07) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 14,406 | 0 | 0 | 100,262,356 | 5,313 | 41,527 | 0.63 |
| test | tables | 14,408 | 0 | 0 | 60,046,810 | 3,312 | 25,240 | 0.48 |
| test | no_photos | 5,563 | 0 | 0 | 50,694,686 | 7,830 | 39,887 | 0.58 |
| past | messy | 7,380 | 0 | 0 | 31,307,057 | 3,187 | 29,529 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K2XRS8MR37K | Personal Blender with Two Cups | 21% | 34% | 46% | 32% | 56% | no |
| Twins: told by photo only | K7JXSFW47J7 | Slip-On Kitchen Clogs, Non-Slip Sole | 24% | 23% | 30% | 24% | 54% | no |
| Twins: told something that is no problem with this product | KCXCGQXJH9B | Fleece Pullover Hoodie | 23% | 22% | 19% | 21% | 9% | no |
| Twins: told only old news or somebody else's problem | KVZ8CN753S6 | Upholstered Platform Bed Frame, Queen | 12% | 11% | 15% | 11% | 7% | no |
| Twins: told nothing on the subject | KQEYN5D5CFW | Nonstick Griddle Pan, 11 in | 15% | 17% | 15% | 16% | 8% | no |
| Everyday: runs into something told in words | K4M6RG9JAT5 | Men's Shawl Collar Tuxedo Jacket | 44% | 42% | 42% | 40% | 82% | no |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 25% | 31% | yes |
| Everyday: runs into something never told | KC7C87XFEKJ | Multi-Styler with 5 Attachments | 17% | 17% | 25% | 16% | 37% | yes |
| Everyday: a false lead | KME992WN2M3 | Clay Litter, 50 lb | 8% | 7% | 13% | 7% | 6% | no |
| Everyday: runs into nothing and came back | KY9SN5XNVQW | Tabletop Charcoal Grill, 14 in | 16% | 15% | 20% | 16% | 23% | yes |
| Everyday: runs into nothing and was kept | K5K4FE6TCT4 | Men's Sea Island Cotton Polo | 13% | 13% | 11% | 13% | 8% | no |
| All test orders: the customer told a fact while being denied a return | KART745TNSY | Petite Wrap Dress, 3/4 Sleeve | 27% | 28% | 28% | 26% | 10% | no |
