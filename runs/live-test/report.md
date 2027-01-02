# Report: live-test

> **PROVISIONAL: 15,500 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 7,943 of 9,410 past orders.**

Made 2027-01-02 08:52 UTC from 15,500 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.087 to -0.074), n = 13,199 of 4,283 customers<br>What M1 can show is limited: 256 of these orders (1.9% (1.7% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.011 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.087 to -0.074), n = 13,199 of 4,283 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 13,199 of 4,283 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.003 to +0.002). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.028 to -0.019), n = 13,199 of 4,283 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 84.9% (82.4% to 87.1%), n = 913<br>Google minus GBM, hard twins: right twins +7.3 (+4.3 to +10.4) points, n = 913<br>Hard pairs whose other customer told of something harmless here, 591: Google 82.7% (79.5% to 85.6%), GBM 75.1% (71.4% to 78.5%).<br>Hard pairs whose other customer told of something over, and said so, 159: Google 89.9% (84.3% to 94.3%), GBM 81.8% (75.0% to 87.4%).<br>Of these, an agent answered that it does not stand in the way, 81: Google 87.6% (78.7% to 93.8%), GBM 75.3% (64.9% to 84.0%).<br>Of these, an agent did not answer that it does not stand in the way, 78: Google 92.3% (84.2% to 97.4%), GBM 88.5% (79.5% to 94.9%).<br>Hard pairs whose other customer told of somebody else's problem, 163: Google 87.7% (81.8% to 92.6%), GBM 82.2% (75.5% to 87.7%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.1 to 3.6) points, n = 13,199 of 4,283 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.1 to +3.6) points, n = 13,199 of 4,283 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 74.4% (67.0% to 80.8%), n = 156<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 57.7% (49.9% to 65.4%), n = 156<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +16.7 (+10.2 to +23.1) points, n = 156<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 156 pairs: 74.4% (67.0% to 80.8%) with photos, 57.7% (49.9% to 65.4%) without. The photos move Google from the wrong customer to the right one in 28 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 108 pairs remain without the 48 in which a customer's words describe another view than the picture: 75.9% (67.1% to 83.3%) with photos, 57.4% (48.0% to 66.7%) without. The photos move Google from the wrong customer to the right one in 21 pairs and from the right one to the wrong one in 1.<br>All 170 hard pairs told by photo only: 75.3% (68.3% to 81.8%) with photos, 58.2% (50.6% to 65.9%) without. The photos move Google from the wrong customer to the right one in 31 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.1% (46.6% to 61.4%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.025 (-0.064 to 0.111), n = 237 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 13,199 of 4,283 customers<br>The gain is too small to matter. |

## Everyday orders: 13,199, of 4,283 customers

Orders of one customer are alike, so they tell as much as 7,000 independent orders would about the true odds, and as 11,294 about what came back.

14.0% (13.3% to 14.6%) came back. Saying that of every order would give a log loss of 0.404 (0.393 to 0.416).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.829 (0.822 to 0.837) | 0.745 (0.733 to 0.756) | 0.356 (0.345 to 0.367) | 0.4 (0.2 to 0.6) | +0.3 (+0.1 to +0.6) |
| GBM | 0.838 (0.831 to 0.845) | 0.750 (0.738 to 0.761) | 0.354 (0.344 to 0.365) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google | 0.757 (0.748 to 0.766) | 0.724 (0.712 to 0.737) | 0.374 (0.363 to 0.385) | 3.4 (3.1 to 3.6) | +3.4 (+3.1 to +3.6) |
| GBM + Google | 0.837 (0.830 to 0.844) | 0.750 (0.738 to 0.762) | 0.354 (0.344 to 0.365) | 0.4 (0.3 to 0.7) | -0.1 (-0.4 to +0.1) |
| GBM, same formula without Google | 0.838 (0.831 to 0.845) | 0.750 (0.738 to 0.761) | 0.354 (0.344 to 0.365) | 0.4 (0.3 to 0.6) | -0.1 (-0.4 to +0.1) |
| GBM, tables only | 0.838 (0.831 to 0.845) | 0.749 (0.737 to 0.760) | 0.355 (0.344 to 0.366) | 0.4 (0.3 to 0.7) | +0.3 (+0.1 to +0.6) |
| GBM told the facts by hand | 0.839 (0.832 to 0.847) | 0.753 (0.741 to 0.765) | 0.352 (0.342 to 0.363) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google, tables only | 0.781 (0.772 to 0.790) | 0.728 (0.715 to 0.740) | 0.365 (0.354 to 0.377) | 1.2 (1.0 to 1.4) | +1.1 (+0.8 to +1.4) |
| Average of GBM and Google | 0.814 (0.806 to 0.821) | 0.742 (0.730 to 0.754) | 0.359 (0.349 to 0.370) | 1.8 (1.5 to 2.0) | +1.8 (+1.5 to +2.0) |
| The product's past return rate | 0.766 (0.757 to 0.776) | 0.722 (0.710 to 0.734) | 0.366 (0.356 to 0.377) | 0.3 (0.2 to 0.5) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.811 (0.799 to 0.821) | 0.314 (0.303 to 0.325) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.011 to -0.006) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.072 (+0.066 to +0.079) | +0.021 (+0.015 to +0.028) | -0.018 (-0.021 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.011 to -0.006) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.081 (+0.074 to +0.087) | +0.026 (+0.020 to +0.032) | -0.020 (-0.023 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | -0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.080 (-0.086 to -0.074) | -0.026 (-0.031 to -0.021) | +0.020 (+0.017 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.2% to 16.5%) | 28.2% (27.4% to 28.9%) | 46.5% (45.6% to 47.3%) |
| GBM | 16.6% (15.9% to 17.2%) | 28.7% (27.9% to 29.4%) | 47.3% (46.4% to 48.1%) |
| Google | 14.3% (13.7% to 15.0%) | 25.9% (25.1% to 26.8%) | 43.9% (43.0% to 44.7%) |
| GBM + Google | 16.6% (16.0% to 17.2%) | 28.7% (28.0% to 29.5%) | 47.3% (46.5% to 48.2%) |
| GBM, same formula without Google | 16.6% (15.9% to 17.2%) | 28.7% (27.9% to 29.4%) | 47.3% (46.4% to 48.1%) |
| GBM, tables only | 16.2% (15.5% to 16.8%) | 28.4% (27.7% to 29.1%) | 46.8% (46.0% to 47.6%) |
| GBM told the facts by hand | 16.9% (16.3% to 17.5%) | 29.0% (28.2% to 29.8%) | 47.5% (46.7% to 48.4%) |
| Google, tables only | 14.8% (14.2% to 15.5%) | 26.5% (25.7% to 27.2%) | 44.3% (43.4% to 45.2%) |
| Average of GBM and Google | 16.0% (15.3% to 16.6%) | 27.8% (27.1% to 28.6%) | 46.2% (45.3% to 47.0%) |
| The product's past return rate | 13.0% (12.4% to 13.6%) | 24.2% (23.4% to 24.9%) | 42.8% (41.9% to 43.7%) |
| True odds (the ceiling) | 25.0% (24.6% to 25.5%) | 39.0% (38.4% to 39.6%) | 56.6% (56.0% to 57.2%) |

## Twin orders: 2,301, of 2,301 customers

25.6% (23.9% to 27.4%) came back. Saying that of every order would give a log loss of 0.569 (0.551 to 0.588).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.532 (0.507 to 0.556) | 0.642 (0.617 to 0.667) | 0.578 (0.549 to 0.610) | 8.6 (8.2 to 9.2) | -8.6 (-9.0 to -8.1) |
| GBM | 0.666 (0.646 to 0.687) | 0.681 (0.655 to 0.705) | 0.546 (0.520 to 0.574) | 6.8 (6.4 to 7.3) | -6.8 (-7.3 to -6.4) |
| Google | 0.654 (0.633 to 0.675) | 0.665 (0.640 to 0.688) | 0.609 (0.587 to 0.634) | 8.8 (8.2 to 9.7) | +8.5 (+7.6 to +9.4) |
| GBM + Google | 0.712 (0.693 to 0.730) | 0.693 (0.668 to 0.717) | 0.536 (0.511 to 0.563) | 6.1 (5.6 to 6.5) | -6.1 (-6.5 to -5.6) |
| GBM, same formula without Google | 0.666 (0.646 to 0.687) | 0.681 (0.655 to 0.705) | 0.549 (0.522 to 0.577) | 7.3 (6.9 to 7.8) | -7.3 (-7.8 to -6.9) |
| GBM, tables only | 0.538 (0.512 to 0.562) | 0.639 (0.614 to 0.663) | 0.581 (0.551 to 0.613) | 8.9 (8.5 to 9.4) | -8.9 (-9.3 to -8.4) |
| GBM told the facts by hand | 0.793 (0.778 to 0.807) | 0.722 (0.697 to 0.746) | 0.509 (0.487 to 0.532) | 1.7 (1.3 to 2.2) | -1.7 (-2.1 to -1.2) |
| Google, tables only | 0.519 (0.491 to 0.545) | 0.633 (0.606 to 0.657) | 0.581 (0.552 to 0.613) | 7.6 (7.1 to 8.2) | -6.9 (-7.3 to -6.4) |
| Average of GBM and Google | 0.705 (0.687 to 0.723) | 0.683 (0.658 to 0.707) | 0.531 (0.512 to 0.552) | 2.9 (2.5 to 3.5) | +0.8 (+0.3 to +1.4) |
| The product's past return rate | 0.488 (0.463 to 0.513) | 0.624 (0.598 to 0.648) | 0.587 (0.556 to 0.620) | 9.1 (8.6 to 9.5) | -9.1 (-9.5 to -8.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.781 (0.759 to 0.802) | 0.469 (0.447 to 0.492) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.134 (-0.148 to -0.122) | -0.038 (-0.049 to -0.028) | +0.032 (+0.025 to +0.038) |
| Regression minus Google | -0.122 (-0.150 to -0.094) | -0.022 (-0.048 to +0.002) | -0.031 (-0.060 to -0.001) |
| Regression minus GBM + Google | -0.179 (-0.195 to -0.165) | -0.051 (-0.064 to -0.038) | +0.042 (+0.034 to +0.050) |
| GBM minus Google | +0.013 (-0.011 to +0.035) | +0.016 (-0.006 to +0.038) | -0.062 (-0.088 to -0.036) |
| GBM minus GBM + Google | -0.045 (-0.051 to -0.040) | -0.013 (-0.018 to -0.008) | +0.011 (+0.008 to +0.013) |
| Google minus GBM + Google | -0.058 (-0.078 to -0.036) | -0.029 (-0.047 to -0.010) | +0.073 (+0.049 to +0.097) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.6% (8.0% to 9.7%) | 17.4% (16.3% to 18.4%) | 31.2% (30.0% to 32.5%) |
| GBM | 10.2% (9.4% to 10.9%) | 19.6% (18.6% to 20.6%) | 35.8% (34.4% to 36.8%) |
| Google | 8.5% (7.8% to 9.1%) | 17.0% (16.1% to 17.9%) | 31.8% (30.8% to 33.1%) |
| GBM + Google | 10.8% (10.0% to 11.5%) | 20.1% (19.1% to 21.1%) | 36.6% (35.4% to 37.7%) |
| GBM, same formula without Google | 10.2% (9.4% to 10.9%) | 19.6% (18.6% to 20.6%) | 35.8% (34.4% to 36.8%) |
| GBM, tables only | 8.8% (8.0% to 9.5%) | 16.9% (16.0% to 18.0%) | 31.7% (30.3% to 32.9%) |
| GBM told the facts by hand | 11.9% (11.3% to 12.4%) | 22.5% (21.7% to 23.4%) | 39.7% (38.6% to 40.7%) |
| Google, tables only | 8.4% (7.7% to 9.2%) | 16.8% (15.7% to 17.9%) | 31.7% (30.4% to 32.9%) |
| Average of GBM and Google | 10.9% (10.3% to 11.6%) | 19.5% (18.6% to 20.5%) | 34.1% (33.0% to 35.2%) |
| The product's past return rate | 8.7% (8.2% to 9.1%) | 16.6% (16.0% to 17.2%) | 30.1% (29.2% to 31.1%) |
| True odds (the ceiling) | 14.6% (14.2% to 14.9%) | 26.5% (25.9% to 27.1%) | 46.1% (45.3% to 46.8%) |

## Twins: 1,150 pairs, 913 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 913 | All pairs, 1,150 | The other customer told something that is no problem with this product, 591 | The other customer told only of something that is over, and said so, 159 | The other customer told only of somebody else's problem, 163 | The other customer told nothing on the subject, 237 |
|---|---|---|---|---|---|---|
| Regression | 52.5% (49.2% to 55.8%) | 50.1% (47.2% to 53.0%) | 50.6% (46.5% to 54.6%) | 54.1% (46.3% to 61.7%) | 57.7% (50.0% to 65.6%) | 40.9% (34.6% to 47.3%) |
| GBM | 77.5% (74.7% to 80.1%) | 74.3% (71.7% to 76.7%) | 75.1% (71.4% to 78.4%) | 81.8% (75.0% to 87.4%) | 82.2% (75.5% to 88.3%) | 61.6% (55.3% to 67.6%) |
| Google | 84.9% (82.4% to 87.1%) | 85.0% (82.9% to 87.0%) | 82.7% (79.5% to 85.8%) | 89.9% (84.3% to 94.3%) | 87.7% (81.8% to 92.6%) | 85.7% (80.6% to 89.9%) |
| GBM + Google | 85.3% (82.9% to 87.5%) | 83.7% (81.5% to 85.8%) | 83.4% (80.2% to 86.3%) | 88.0% (82.1% to 92.5%) | 89.6% (83.9% to 93.9%) | 77.6% (71.9% to 82.5%) |
| GBM, same formula without Google | 77.5% (74.7% to 80.1%) | 74.3% (71.7% to 76.7%) | 75.1% (71.4% to 78.4%) | 81.8% (75.0% to 87.4%) | 82.2% (75.5% to 88.3%) | 61.6% (55.3% to 67.6%) |
| GBM, tables only | 53.0% (49.7% to 56.3%) | 50.0% (47.1% to 52.9%) | 49.9% (45.9% to 53.9%) | 57.2% (49.5% to 64.8%) | 60.1% (52.5% to 68.1%) | 38.4% (32.4% to 44.7%) |
| GBM told the facts by hand | 93.7% (91.9% to 95.2%) | 93.8% (92.3% to 95.2%) | 96.6% (94.8% to 98.0%) | 78.0% (70.9% to 84.3%) | 98.2% (94.7% to 100.0%) | 94.5% (90.8% to 97.0%) |
| Google, tables only | 53.3% (50.1% to 56.6%) | 51.4% (48.3% to 54.3%) | 49.6% (45.5% to 53.6%) | 61.6% (53.5% to 68.8%) | 58.9% (51.2% to 66.9%) | 43.9% (37.5% to 50.6%) |
| Average of GBM and Google | 87.3% (85.0% to 89.4%) | 86.6% (84.5% to 88.6%) | 85.3% (82.2% to 87.9%) | 91.2% (85.8% to 95.6%) | 90.8% (85.4% to 95.1%) | 84.0% (78.8% to 88.2%) |
| The product's past return rate | 50.0% (46.8% to 53.2%) | 50.0% (47.1% to 52.9%) | 50.0% (46.0% to 54.0%) | 50.0% (42.3% to 57.7%) | 50.0% (42.4% to 57.6%) | 50.0% (43.7% to 56.3%) |
| True odds (the ceiling) | 98.1% (97.0% to 98.9%) | 98.3% (97.3% to 99.0%) | 98.5% (97.1% to 99.3%) | 99.4% (96.5% to 100.0%) | 95.7% (91.4% to 98.2%) | 98.7% (96.4% to 100.0%) |
| Google, no photos | 81.7% (79.1% to 84.1%) | 81.2% (78.9% to 83.5%) | 78.8% (75.4% to 82.1%) | 89.3% (83.5% to 93.7%) | 84.7% (78.3% to 90.2%) | 79.3% (73.7% to 84.4%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (46.9% to 53.4%) | 50.1% (47.2% to 53.0%) |
| More returns refused | 50.0% (46.7% to 53.2%) | 50.0% (47.2% to 52.9%) |
| More text by the customer | 50.0% (46.7% to 53.2%) | 49.9% (46.9% to 52.8%) |
| More conversations | 49.2% (46.0% to 52.5%) | 49.2% (46.3% to 52.1%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 256 | 0.68 (0.59 to 0.76) | 0.70 (0.62 to 0.78) | 0.35 (0.22 to 0.47) | 0.72 (0.64 to 0.79) |
| Runs into something told in words only | 206 | 0.69 (0.59 to 0.78) | 0.70 (0.60 to 0.79) | 0.30 (0.16 to 0.43) | 0.71 (0.61 to 0.80) |
| Runs into something told by photo only (few) | 11 | 0.54 (-0.11 to 0.81) | 0.68 (0.11 to 0.85) | 0.27 (-0.50 to 0.83) | 0.63 (0.01 to 0.84) |
| Runs into something told in words and by photo | 39 | 0.65 (0.42 to 0.82) | 0.72 (0.52 to 0.86) | 0.54 (0.28 to 0.70) | 0.74 (0.55 to 0.86) |
| Runs into something never told | 336 | 0.74 (0.68 to 0.79) | 0.74 (0.68 to 0.80) | 0.68 (0.60 to 0.74) | 0.74 (0.68 to 0.80) |
| Runs into nothing | 12,607 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 1,095 | 0.85 (0.83 to 0.88) | 0.86 (0.83 to 0.88) | 0.73 (0.69 to 0.76) | 0.85 (0.82 to 0.87) |
| Last contact by email | 4,679 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 3,256 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by phone | 5,264 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| 1 conversation | 2,275 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 3,528 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,813 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 3,583 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.88) | 0.78 (0.76 to 0.79) | 0.87 (0.86 to 0.88) |
| Was denied a return before | 2,647 | 0.84 (0.82 to 0.86) | 0.84 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return | 56 | 0.67 (0.48 to 0.80) | 0.77 (0.60 to 0.87) | 0.56 (0.28 to 0.73) | 0.77 (0.60 to 0.87) |
| Never denied a return | 10,552 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.84) |
| Had an approved return that was never sent | 2,704 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.76 to 0.79) | 0.85 (0.83 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 23 | 0.73 (0.30 to 0.92) | 0.82 (0.49 to 0.95) | 0.84 (0.56 to 0.96) | 0.83 (0.52 to 0.97) |
| No approved return left unsent | 10,495 | 0.83 (0.82 to 0.84) | 0.83 (0.83 to 0.84) | 0.76 (0.75 to 0.77) | 0.83 (0.83 to 0.84) |
| Customer for less than a year | 1,685 | 0.76 (0.74 to 0.79) | 0.77 (0.74 to 0.79) | 0.72 (0.69 to 0.74) | 0.77 (0.74 to 0.79) |
| Customer for a year or more | 11,514 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 808 | 0.69 (0.64 to 0.73) | 0.72 (0.67 to 0.75) | 0.60 (0.55 to 0.65) | 0.71 (0.67 to 0.75) |
| On sale for 3 months or more | 12,391 | 0.84 (0.83 to 0.84) | 0.84 (0.84 to 0.85) | 0.76 (0.76 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 8,116 | 0.82 (0.81 to 0.83) | 0.82 (0.81 to 0.83) | 0.75 (0.74 to 0.76) | 0.82 (0.81 to 0.83) |
| At least one photo | 5,083 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.77 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 1,060 | 74.7% (71.9% to 77.5%) | 871 | 87.1% (84.8% to 89.2%) | 81.1% (78.3% to 83.6%) |
| told by photo only | 246 | 45.1% (38.6% to 51.4%) | 236 | 75.4% (69.5% to 80.9%) | 47.9% (41.5% to 54.2%) |
| told in words and by photo | 81 | 81.5% (71.7% to 89.7%) | 43 | 95.3% (84.5% to 100.0%) | 81.4% (67.4% to 93.0%) |
| never told | 326 | 1.5% (0.3% to 3.5%) | 0 | - | - |
| told less than 3 months ago | 101 | 65.3% (55.7% to 75.2%) | 56 | 89.3% (78.5% to 96.4%) | 75.0% (62.3% to 85.7%) |
| told 3 to 12 months ago | 310 | 71.6% (65.9% to 77.1%) | 254 | 88.6% (84.1% to 92.5%) | 74.0% (68.3% to 79.5%) |
| told 1 to 2 years ago | 304 | 70.1% (64.7% to 75.0%) | 257 | 84.0% (79.1% to 88.7%) | 77.8% (72.4% to 82.9%) |
| told more than 2 years ago | 672 | 69.6% (65.7% to 73.2%) | 583 | 83.5% (80.3% to 86.5%) | 72.7% (69.0% to 76.3%) |
| told by email | 566 | 67.7% (63.5% to 71.6%) | 479 | 84.3% (80.8% to 87.9%) | 71.0% (66.8% to 75.2%) |
| told by chat | 373 | 66.8% (61.7% to 71.5%) | 304 | 83.5% (79.0% to 87.5%) | 71.7% (65.8% to 76.5%) |
| told by phone | 448 | 75.2% (70.9% to 79.2%) | 367 | 87.2% (83.4% to 90.2%) | 80.7% (76.3% to 84.7%) |
| told no fact while being denied a return | 1,317 | 69.5% (66.9% to 72.1%) | 1,092 | 85.4% (83.1% to 87.4%) | 74.3% (71.6% to 76.9%) |
| told a fact while being denied a return | 70 | 75.7% (64.5% to 85.7%) | 58 | 79.3% (67.2% to 89.7%) | 74.1% (61.6% to 84.5%) |
| told no fact about a return approved but never sent | 1,365 | 70.0% (67.4% to 72.6%) | 1,134 | 85.5% (83.3% to 87.4%) | 74.2% (71.5% to 76.6%) |
| told a fact about a return approved but never sent (few) | 22 | 63.6% (42.4% to 82.6%) | 16 | 56.2% (31.2% to 81.2%) | 81.2% (57.0% to 100.0%) |
| 1 conversation | 216 | 76.4% (70.2% to 81.9%) | 195 | 89.2% (84.1% to 93.3%) | 81.0% (74.9% to 86.7%) |
| 2 or 3 conversations | 449 | 72.4% (68.0% to 76.4%) | 402 | 82.6% (78.6% to 86.3%) | 73.4% (68.9% to 77.6%) |
| 4 to 7 conversations | 438 | 67.3% (62.8% to 71.6%) | 364 | 85.7% (81.8% to 89.0%) | 75.5% (70.9% to 79.7%) |
| 8 or more conversations | 284 | 64.8% (58.5% to 70.8%) | 189 | 84.7% (78.8% to 89.4%) | 66.7% (59.7% to 73.5%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 112 | 8.0% (3.5% to 14.6%) | 59 | 62.7% (49.1% to 74.6%) | 83.0% (71.5% to 91.5%) | 213 | 0.9% (0.0% to 5.1%) |
| tall | 87 | 63.2% (52.2% to 73.6%) | 53 | 81.1% (68.6% to 90.6%) | 73.6% (60.4% to 84.9%) | 72 | 2.8% (0.0% to 9.6%) |
| petite | 84 | 64.3% (53.5% to 74.4%) | 61 | 83.6% (72.4% to 91.8%) | 65.6% (53.0% to 77.0%) | 128 | 7.8% (3.3% to 13.8%) |
| iphone_home | 73 | 80.8% (70.3% to 89.0%) | 64 | 89.1% (79.1% to 95.3%) | 95.3% (87.1% to 100.0%) | 120 | 0.8% (0.0% to 4.6%) |
| android_home | 68 | 86.8% (76.7% to 94.1%) | 62 | 91.9% (82.5% to 96.8%) | 96.8% (89.0% to 100.0%) | 80 | 0.0% (0.0% to 4.8%) |
| hates_assembly | 66 | 51.5% (39.7% to 63.6%) | 64 | 73.4% (61.5% to 84.4%) | 67.2% (54.7% to 78.1%) | 25 | 0.0% (0.0% to 13.3%) |
| hates_synthetics | 60 | 76.7% (64.6% to 86.7%) | 50 | 90.0% (78.6% to 98.0%) | 84.0% (71.5% to 94.0%) | 150 | 3.3% (0.7% to 7.6%) |
| wide_feet | 54 | 100.0% (93.0% to 100.0%) | 40 | 90.0% (77.0% to 97.5%) | 60.0% (44.6% to 75.0%) | 58 | 12.1% (5.0% to 22.9%) |
| no_apps | 53 | 92.5% (82.1% to 98.1%) | 53 | 96.2% (87.2% to 100.0%) | 96.2% (87.2% to 100.0%) | 39 | 2.6% (0.0% to 13.2%) |
| wool_itch | 53 | 94.3% (84.6% to 100.0%) | 38 | 94.7% (82.7% to 100.0%) | 55.3% (39.5% to 71.0%) | 108 | 1.8% (0.0% to 6.5%) |
| tiny_counter | 47 | 63.8% (49.5% to 76.6%) | 45 | 75.6% (61.3% to 86.7%) | 66.7% (52.1% to 80.0%) | 53 | 1.9% (0.0% to 9.9%) |
| partner_vetoes | 46 | 19.6% (8.3% to 33.6%) | 32 | 87.5% (71.9% to 96.9%) | 81.2% (64.7% to 93.8%) | 91 | 0.0% (0.0% to 4.8%) |
| vegan | 39 | 94.9% (83.1% to 100.0%) | 22 | 95.5% (78.2% to 100.0%) | 100.0% (85.1% to 100.0%) | 68 | 5.9% (1.4% to 14.2%) |
| helps_parent | 37 | 8.1% (0.0% to 21.3%) | 35 | 60.0% (42.9% to 77.1%) | 54.3% (37.1% to 71.4%) | 69 | 1.5% (0.0% to 7.8%) |
| between_sizes | 36 | 63.9% (47.2% to 77.8%) | 32 | 71.9% (54.6% to 87.5%) | 71.9% (54.6% to 87.5%) | 107 | 12.2% (5.7% to 20.8%) |
| induction_hob | 36 | 100.0% (90.4% to 100.0%) | 34 | 100.0% (89.8% to 100.0%) | 61.8% (44.1% to 76.5%) | 48 | 2.1% (0.0% to 10.9%) |
| sleeps_hot | 36 | 97.2% (85.8% to 100.0%) | 34 | 91.2% (77.0% to 100.0%) | 79.4% (63.2% to 91.2%) | 23 | 8.7% (0.0% to 26.8%) |
| small_hands | 34 | 73.5% (56.9% to 88.2%) | 33 | 87.9% (72.7% to 97.0%) | 63.6% (45.5% to 78.8%) | 12 | 0.0% (0.0% to 24.2%) |
| no_drilling | 33 | 100.0% (89.6% to 100.0%) | 31 | 96.8% (83.8% to 100.0%) | 77.4% (60.2% to 90.3%) | 46 | 0.0% (0.0% to 7.7%) |
| low_sugar | 31 | 90.3% (75.1% to 100.0%) | 25 | 100.0% (86.7% to 100.0%) | 72.0% (52.4% to 92.0%) | 31 | 0.0% (0.0% to 12.9%) |
| fragrance_sensitive (few) | 27 | 96.3% (81.7% to 100.0%) | 22 | 100.0% (85.1% to 100.0%) | 63.6% (40.9% to 81.8%) | 31 | 0.0% (0.0% to 12.5%) |
| big_dog (few) | 24 | 91.7% (74.1% to 100.0%) | 20 | 80.0% (58.4% to 95.0%) | 65.0% (43.3% to 85.0%) | 26 | 0.0% (0.0% to 14.3%) |
| no_outdoor_space (few) | 23 | 100.0% (85.7% to 100.0%) | 19 | 94.7% (75.4% to 100.0%) | 84.2% (62.4% to 100.0%) | 33 | 0.0% (0.0% to 10.4%) |
| no_plastic_food (few) | 23 | 100.0% (85.7% to 100.0%) | 22 | 90.9% (72.2% to 100.0%) | 90.9% (72.2% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| back_injury (few) | 22 | 90.9% (72.2% to 100.0%) | 21 | 85.7% (65.4% to 100.0%) | 47.6% (28.3% to 67.6%) | 32 | 9.4% (0.0% to 24.3%) |
| heavy_chewer (few) | 21 | 76.2% (54.9% to 90.5%) | 21 | 90.5% (71.1% to 100.0%) | 61.9% (38.1% to 81.0%) | 25 | 4.0% (0.0% to 19.5%) |
| picky_cat (few) | 21 | 47.6% (28.3% to 67.6%) | 20 | 80.0% (58.4% to 95.0%) | 85.0% (64.0% to 100.0%) | 18 | 11.1% (0.0% to 33.5%) |
| nickel_allergy (few) | 19 | 94.7% (75.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 58.8% (35.3% to 82.3%) | 15 | 0.0% (0.0% to 20.4%) |
| low_vision (few) | 17 | 76.5% (52.7% to 94.1%) | 16 | 81.2% (56.2% to 100.0%) | 62.5% (37.5% to 87.5%) | 23 | 0.0% (0.0% to 14.9%) |
| narrow_feet (few) | 16 | 81.2% (56.2% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (26.7% to 80.0%) | 33 | 3.0% (0.0% to 15.3%) |
| one_event (few) | 16 | 12.5% (0.0% to 36.0%) | 16 | 75.0% (50.0% to 93.8%) | 37.5% (12.5% to 62.5%) | 34 | 2.9% (0.0% to 15.0%) |
| old_wiring (few) | 15 | 46.7% (20.0% to 73.3%) | 15 | 80.0% (54.8% to 100.0%) | 66.7% (40.0% to 93.3%) | 22 | 22.7% (4.5% to 43.4%) |
| small_apartment (few) | 15 | 80.0% (54.8% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 31 | 3.2% (0.0% to 16.2%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 25 | 0.0% (0.0% to 13.8%) |
| mouthing_toddler (few) | 10 | 60.0% (30.0% to 90.0%) | 10 | 50.0% (20.0% to 80.0%) | 80.0% (49.0% to 100.0%) | 22 | 4.5% (0.0% to 22.0%) |
| noise_sensitive (few) | 10 | 80.0% (49.0% to 100.0%) | 9 | 88.9% | 66.7% | 18 | 0.0% (0.0% to 18.4%) |
| weak_wifi (few) | 10 | 80.0% (49.0% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 80.0% (49.0% to 100.0%) | 14 | 7.1% (0.0% to 31.5%) |
| big_head (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 4 | 0.0% |
| no_caffeine (few) | 6 | 83.3% | 5 | 60.0% | 80.0% | 8 | 0.0% |
| narrow_stairs (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 12 | 25.0% (0.0% to 54.5%) |
| old_tv (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 13 | 0.0% (0.0% to 22.8%) |
| latex_allergy (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 4 | 25.0% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 12 | 16.7% (0.0% to 44.8%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 11 | 0.0% (0.0% to 25.9%) |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 12,526 | 237 | 0.939 (0.922 to 0.955) | 57.8% (50.9% to 64.8%) | 1.1% (0.9% to 1.3%) |
| twins | 2,301 | 1,150 | 0.926 (0.914 to 0.935) | 72.4% (69.7% to 75.1%) | 3.2% (2.3% to 4.4%) |

### What the photos add

Everyday orders with a photo in view, 5,083: ranking score 0.767 (0.751 to 0.781) with photos, 0.777 (0.762 to 0.790) without, difference -0.010 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 871 | 87.1% (84.8% to 89.2%) | 87.1% (84.8% to 89.2%) | +0.0 (-0.7 to +0.7) |
| told by photo only | 236 | 75.4% (69.5% to 80.9%) | 56.8% (50.4% to 63.1%) | +18.6 (+13.1 to +24.1) |
| told in words and by photo | 43 | 95.3% (84.5% to 100.0%) | 95.3% (84.5% to 100.0%) | +0.0 (-9.7 to +9.7) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 322 | 237 | +0.03 (-0.06 to +0.11) | -0.02 (-0.10 to +0.05) | -0.06 (-0.14 to +0.01) |
| twins, over or somebody else's, against all others | 322 | 828 | -0.08 (-0.15 to -0.01) | -0.09 (-0.15 to -0.03) | -0.12 (-0.18 to -0.07) |
| twins, over | 159 | 237 | -0.02 (-0.12 to +0.08) | -0.00 (-0.08 to +0.08) | -0.07 (-0.15 to +0.01) |
| twins, somebody else's | 163 | 237 | +0.07 (-0.04 to +0.17) | -0.04 (-0.13 to +0.04) | -0.05 (-0.14 to +0.04) |
| twins, no problem with this product | 591 | 237 | +0.14 (+0.06 to +0.23) | +0.09 (+0.01 to +0.16) | +0.08 (+0.00 to +0.16) |
| everyday, any | 1022 | 10941 | +0.09 (+0.04 to +0.13) | +0.04 (-0.00 to +0.07) | +0.04 (+0.00 to +0.08) |
| everyday, over | 44 | 10941 | +0.06 (-0.12 to +0.24) | +0.17 (+0.06 to +0.30) | +0.14 (+0.03 to +0.24) |
| everyday, no problem with this product | 982 | 10941 | +0.09 (+0.04 to +0.14) | +0.03 (-0.01 to +0.07) | +0.04 (-0.00 to +0.08) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 15,500 | 0 | 0 | 107,837,281 | 5,307 | 41,527 | 0.62 |
| test | tables | 15,504 | 0 | 0 | 64,545,969 | 3,306 | 25,240 | 0.48 |
| test | no_photos | 5,992 | 0 | 0 | 54,606,754 | 7,830 | 39,887 | 0.57 |
| past | messy | 7,943 | 0 | 0 | 33,754,234 | 3,196 | 29,529 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KHFC9HJ63VF | Stainless Steel Cookware Set, 10 Pieces | 12% | 17% | 46% | 17% | 38% | no |
| Twins: told by photo only | K7PGAV6M8M9 | Women's Tall Maxi Dress | 21% | 15% | 29% | 16% | 37% | no |
| Twins: told something that is no problem with this product | KTZ62HMMZG2 | Down Alternative Comforter, King | 13% | 15% | 19% | 15% | 6% | no |
| Twins: told only old news or somebody else's problem | KSZPGJ23BCE | GPS Multisport Watch 2, Heart Rate, 16 Day Battery | 19% | 14% | 15% | 13% | 9% | no |
| Twins: told nothing on the subject | KWCE5DM6BXS | Bluetooth Item Trackers for Android, 4-Pack | 13% | 11% | 15% | 11% | 6% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 13% | 53% | yes |
| Everyday: runs into something a photo showed | KSH3J3NEF6Y | Women's V-Neck Pullover Sweater | 33% | 39% | 43% | 37% | 69% | no |
| Everyday: runs into something never told | KC98FEVAWWE | Men's Waxed Cotton Field Jacket | 35% | 30% | 25% | 28% | 49% | yes |
| Everyday: a false lead | KA6AR4PYTKW | Air Fryer, 5.8 qt, Digital | 10% | 9% | 13% | 9% | 8% | no |
| Everyday: runs into nothing and came back | KPVBAXPN9F7 | Dash Cam, Front and Rear, 4K | 14% | 13% | 20% | 14% | 10% | yes |
| Everyday: runs into nothing and was kept | KJZKJST7GD9 | Mobile Game Grip for Android Phones | 8% | 6% | 11% | 7% | 3% | no |
| All test orders: the customer told a fact while being denied a return | K54D94FAGZ4 | Women's Tall Bootcut Jeans | 31% | 32% | 28% | 30% | 19% | yes |
