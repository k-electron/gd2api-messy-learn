# Report: live-test

> **PROVISIONAL: 15,412 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 7,898 of 9,410 past orders.**

Made 2027-01-02 08:09 UTC from 15,412 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.087 to -0.074), n = 13,130 of 4,275 customers<br>What M1 can show is limited: 256 of these orders (1.9% (1.7% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.011 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.087 to -0.074), n = 13,130 of 4,275 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 13,130 of 4,275 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.002). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.023 (-0.028 to -0.019), n = 13,130 of 4,275 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 84.8% (82.3% to 87.2%), n = 906<br>Google minus GBM, hard twins: right twins +7.2 (+4.1 to +10.3) points, n = 906<br>Hard pairs whose other customer told of something harmless here, 587: Google 82.6% (79.3% to 85.7%), GBM 75.1% (71.5% to 78.7%).<br>Hard pairs whose other customer told of something over, and said so, 157: Google 89.8% (84.1% to 94.3%), GBM 82.2% (75.4% to 87.9%).<br>Of these, an agent answered that it does not stand in the way, 80: Google 87.5% (78.5% to 93.8%), GBM 75.0% (64.5% to 83.8%).<br>Of these, an agent did not answer that it does not stand in the way, 77: Google 92.2% (84.0% to 97.4%), GBM 89.6% (80.8% to 96.1%).<br>Hard pairs whose other customer told of somebody else's problem, 162: Google 87.6% (81.7% to 92.0%), GBM 82.1% (75.5% to 87.6%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.1 to 3.6) points, n = 13,130 of 4,275 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.1 to +3.6) points, n = 13,130 of 4,275 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 74.2% (66.8% to 81.3%), n = 155<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 57.4% (49.5% to 65.8%), n = 155<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +16.8 (+10.3 to +23.2) points, n = 155<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 155 pairs: 74.2% (66.8% to 81.3%) with photos, 57.4% (49.5% to 65.8%) without. The photos move Google from the wrong customer to the right one in 28 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 107 pairs remain without the 48 in which a customer's words describe another view than the picture: 75.7% (66.8% to 83.2%) with photos, 57.0% (47.5% to 66.4%) without. The photos move Google from the wrong customer to the right one in 21 pairs and from the right one to the wrong one in 1.<br>All 168 hard pairs told by photo only: 75.0% (67.9% to 81.5%) with photos, 57.7% (50.0% to 65.5%) without. The photos move Google from the wrong customer to the right one in 31 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 53.9% (46.3% to 61.2%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.025 (-0.060 to 0.105), n = 235 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 13,130 of 4,275 customers<br>The gain is too small to matter. |

## Everyday orders: 13,130, of 4,275 customers

Orders of one customer are alike, so they tell as much as 7,002 independent orders would about the true odds, and as 11,328 about what came back.

13.9% (13.3% to 14.5%) came back. Saying that of every order would give a log loss of 0.404 (0.392 to 0.415).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.829 (0.821 to 0.837) | 0.745 (0.733 to 0.756) | 0.356 (0.345 to 0.367) | 0.4 (0.2 to 0.6) | +0.4 (+0.1 to +0.6) |
| GBM | 0.838 (0.831 to 0.845) | 0.750 (0.737 to 0.761) | 0.354 (0.343 to 0.365) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google | 0.757 (0.748 to 0.767) | 0.724 (0.710 to 0.736) | 0.374 (0.363 to 0.384) | 3.4 (3.1 to 3.6) | +3.4 (+3.1 to +3.6) |
| GBM + Google | 0.837 (0.830 to 0.844) | 0.750 (0.738 to 0.761) | 0.354 (0.343 to 0.365) | 0.5 (0.3 to 0.7) | -0.1 (-0.3 to +0.2) |
| GBM, same formula without Google | 0.838 (0.831 to 0.845) | 0.750 (0.737 to 0.761) | 0.354 (0.343 to 0.365) | 0.4 (0.3 to 0.6) | -0.1 (-0.3 to +0.2) |
| GBM, tables only | 0.838 (0.831 to 0.846) | 0.748 (0.736 to 0.759) | 0.355 (0.344 to 0.365) | 0.4 (0.3 to 0.7) | +0.3 (+0.1 to +0.6) |
| GBM told the facts by hand | 0.840 (0.832 to 0.847) | 0.752 (0.740 to 0.764) | 0.352 (0.341 to 0.363) | 0.4 (0.3 to 0.7) | +0.2 (+0.0 to +0.5) |
| Google, tables only | 0.781 (0.772 to 0.790) | 0.727 (0.714 to 0.740) | 0.365 (0.354 to 0.376) | 1.2 (1.0 to 1.4) | +1.1 (+0.9 to +1.4) |
| Average of GBM and Google | 0.814 (0.806 to 0.822) | 0.742 (0.729 to 0.753) | 0.359 (0.348 to 0.369) | 1.8 (1.6 to 2.1) | +1.8 (+1.6 to +2.1) |
| The product's past return rate | 0.767 (0.757 to 0.776) | 0.721 (0.709 to 0.733) | 0.366 (0.355 to 0.377) | 0.3 (0.2 to 0.6) | +0.1 (-0.2 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.799 to 0.820) | 0.314 (0.303 to 0.324) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.011 to -0.006) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.072 (+0.065 to +0.079) | +0.021 (+0.015 to +0.027) | -0.018 (-0.021 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.010 to -0.005) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.081 (+0.074 to +0.087) | +0.026 (+0.020 to +0.032) | -0.020 (-0.023 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | -0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.080 (-0.086 to -0.074) | -0.026 (-0.031 to -0.021) | +0.020 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.2% to 16.5%) | 28.2% (27.3% to 28.9%) | 46.5% (45.6% to 47.3%) |
| GBM | 16.6% (15.9% to 17.2%) | 28.7% (27.9% to 29.4%) | 47.3% (46.3% to 48.1%) |
| Google | 14.4% (13.7% to 15.0%) | 25.9% (25.2% to 26.8%) | 43.8% (42.9% to 44.7%) |
| GBM + Google | 16.6% (16.0% to 17.3%) | 28.7% (27.9% to 29.5%) | 47.3% (46.4% to 48.2%) |
| GBM, same formula without Google | 16.6% (15.9% to 17.2%) | 28.7% (27.9% to 29.4%) | 47.3% (46.3% to 48.1%) |
| GBM, tables only | 16.2% (15.5% to 16.8%) | 28.4% (27.6% to 29.1%) | 46.8% (45.9% to 47.6%) |
| GBM told the facts by hand | 17.0% (16.3% to 17.6%) | 29.0% (28.2% to 29.8%) | 47.5% (46.6% to 48.4%) |
| Google, tables only | 14.9% (14.3% to 15.5%) | 26.5% (25.6% to 27.2%) | 44.3% (43.3% to 45.2%) |
| Average of GBM and Google | 16.0% (15.4% to 16.6%) | 27.8% (27.0% to 28.6%) | 46.2% (45.3% to 47.0%) |
| The product's past return rate | 13.0% (12.4% to 13.7%) | 24.2% (23.4% to 24.9%) | 42.8% (41.9% to 43.7%) |
| True odds (the ceiling) | 25.0% (24.5% to 25.5%) | 39.0% (38.3% to 39.6%) | 56.5% (55.9% to 57.2%) |

## Twin orders: 2,282, of 2,282 customers

25.6% (23.9% to 27.3%) came back. Saying that of every order would give a log loss of 0.569 (0.551 to 0.587).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.530 (0.506 to 0.556) | 0.643 (0.619 to 0.667) | 0.578 (0.549 to 0.608) | 8.6 (8.2 to 9.2) | -8.6 (-9.0 to -8.1) |
| GBM | 0.665 (0.644 to 0.685) | 0.682 (0.658 to 0.706) | 0.546 (0.519 to 0.573) | 6.9 (6.4 to 7.3) | -6.9 (-7.3 to -6.4) |
| Google | 0.652 (0.630 to 0.674) | 0.665 (0.641 to 0.690) | 0.608 (0.584 to 0.632) | 8.8 (8.2 to 9.7) | +8.5 (+7.6 to +9.4) |
| GBM + Google | 0.710 (0.690 to 0.729) | 0.695 (0.671 to 0.718) | 0.536 (0.510 to 0.561) | 6.1 (5.6 to 6.5) | -6.1 (-6.5 to -5.6) |
| GBM, same formula without Google | 0.665 (0.644 to 0.685) | 0.682 (0.658 to 0.706) | 0.548 (0.521 to 0.576) | 7.3 (6.9 to 7.7) | -7.3 (-7.7 to -6.9) |
| GBM, tables only | 0.536 (0.511 to 0.562) | 0.640 (0.615 to 0.664) | 0.581 (0.551 to 0.612) | 8.9 (8.5 to 9.4) | -8.9 (-9.3 to -8.5) |
| GBM told the facts by hand | 0.792 (0.777 to 0.806) | 0.723 (0.699 to 0.747) | 0.508 (0.487 to 0.531) | 1.7 (1.3 to 2.2) | -1.7 (-2.1 to -1.2) |
| Google, tables only | 0.517 (0.490 to 0.544) | 0.632 (0.608 to 0.657) | 0.582 (0.552 to 0.611) | 7.6 (7.1 to 8.2) | -6.9 (-7.4 to -6.4) |
| Average of GBM and Google | 0.703 (0.682 to 0.722) | 0.684 (0.660 to 0.708) | 0.531 (0.510 to 0.552) | 2.9 (2.5 to 3.5) | +0.8 (+0.2 to +1.4) |
| The product's past return rate | 0.485 (0.460 to 0.510) | 0.625 (0.601 to 0.648) | 0.587 (0.557 to 0.617) | 9.1 (8.6 to 9.6) | -9.1 (-9.6 to -8.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.782 (0.761 to 0.803) | 0.469 (0.447 to 0.492) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.134 (-0.147 to -0.122) | -0.039 (-0.050 to -0.028) | +0.032 (+0.026 to +0.038) |
| Regression minus Google | -0.122 (-0.149 to -0.095) | -0.022 (-0.048 to +0.003) | -0.030 (-0.060 to -0.001) |
| Regression minus GBM + Google | -0.179 (-0.194 to -0.165) | -0.051 (-0.065 to -0.038) | +0.043 (+0.035 to +0.051) |
| GBM minus Google | +0.012 (-0.011 to +0.036) | +0.017 (-0.005 to +0.039) | -0.062 (-0.089 to -0.036) |
| GBM minus GBM + Google | -0.045 (-0.050 to -0.040) | -0.013 (-0.017 to -0.008) | +0.011 (+0.008 to +0.013) |
| Google minus GBM + Google | -0.057 (-0.078 to -0.037) | -0.029 (-0.048 to -0.011) | +0.072 (+0.049 to +0.098) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.6% (8.0% to 9.6%) | 17.4% (16.4% to 18.4%) | 31.1% (29.9% to 32.4%) |
| GBM | 10.2% (9.4% to 10.9%) | 19.6% (18.6% to 20.6%) | 35.7% (34.3% to 36.8%) |
| Google | 8.4% (7.7% to 9.1%) | 17.1% (16.1% to 17.9%) | 31.9% (30.7% to 33.1%) |
| GBM + Google | 10.7% (10.0% to 11.5%) | 20.1% (19.1% to 21.1%) | 36.6% (35.4% to 37.7%) |
| GBM, same formula without Google | 10.2% (9.4% to 10.9%) | 19.6% (18.6% to 20.6%) | 35.7% (34.3% to 36.8%) |
| GBM, tables only | 8.8% (8.0% to 9.6%) | 16.9% (15.9% to 18.1%) | 31.6% (30.3% to 32.9%) |
| GBM told the facts by hand | 11.9% (11.3% to 12.4%) | 22.6% (21.7% to 23.4%) | 39.7% (38.7% to 40.7%) |
| Google, tables only | 8.4% (7.7% to 9.3%) | 16.7% (15.7% to 17.9%) | 31.6% (30.4% to 32.9%) |
| Average of GBM and Google | 10.9% (10.2% to 11.6%) | 19.5% (18.6% to 20.6%) | 34.0% (32.9% to 35.1%) |
| The product's past return rate | 8.6% (8.1% to 9.1%) | 16.5% (15.8% to 17.2%) | 30.0% (29.1% to 31.1%) |
| True odds (the ceiling) | 14.6% (14.2% to 14.9%) | 26.5% (25.9% to 27.1%) | 46.1% (45.3% to 46.8%) |

## Twins: 1,141 pairs, 906 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 906 | All pairs, 1,141 | The other customer told something that is no problem with this product, 587 | The other customer told only of something that is over, and said so, 157 | The other customer told only of somebody else's problem, 162 | The other customer told nothing on the subject, 235 |
|---|---|---|---|---|---|---|
| Regression | 52.5% (49.3% to 55.9%) | 50.1% (47.2% to 53.0%) | 50.6% (46.3% to 54.7%) | 54.1% (46.3% to 61.8%) | 58.0% (50.3% to 65.4%) | 40.8% (34.8% to 47.2%) |
| GBM | 77.6% (74.8% to 80.2%) | 74.2% (71.6% to 76.8%) | 75.1% (71.5% to 78.7%) | 82.2% (75.4% to 87.9%) | 82.1% (75.5% to 87.6%) | 61.3% (54.9% to 67.7%) |
| Google | 84.8% (82.3% to 87.2%) | 84.9% (82.7% to 87.0%) | 82.6% (79.3% to 85.5%) | 89.8% (84.1% to 94.3%) | 87.6% (81.7% to 92.0%) | 85.5% (80.5% to 89.8%) |
| GBM + Google | 85.4% (83.0% to 87.6%) | 83.8% (81.5% to 85.9%) | 83.7% (80.4% to 86.6%) | 87.9% (81.9% to 93.0%) | 89.5% (83.8% to 93.8%) | 77.5% (71.7% to 83.0%) |
| GBM, same formula without Google | 77.6% (74.8% to 80.2%) | 74.2% (71.6% to 76.8%) | 75.1% (71.5% to 78.7%) | 82.2% (75.4% to 87.9%) | 82.1% (75.5% to 87.6%) | 61.3% (54.9% to 67.7%) |
| GBM, tables only | 53.1% (49.8% to 56.4%) | 50.0% (47.1% to 52.9%) | 49.9% (45.7% to 54.0%) | 57.3% (49.5% to 65.6%) | 60.5% (52.5% to 68.5%) | 38.3% (32.3% to 44.7%) |
| GBM told the facts by hand | 93.7% (91.9% to 95.4%) | 93.9% (92.3% to 95.3%) | 96.6% (94.8% to 98.0%) | 78.3% (71.3% to 84.7%) | 98.2% (94.7% to 100.0%) | 94.5% (90.8% to 97.5%) |
| Google, tables only | 53.2% (49.9% to 56.5%) | 51.3% (48.3% to 54.2%) | 49.4% (45.3% to 53.5%) | 61.8% (53.5% to 69.4%) | 58.6% (50.6% to 66.0%) | 43.8% (37.5% to 50.2%) |
| Average of GBM and Google | 87.3% (85.0% to 89.4%) | 86.6% (84.5% to 88.5%) | 85.4% (82.3% to 88.2%) | 91.1% (85.6% to 95.5%) | 90.7% (85.3% to 95.1%) | 83.8% (78.6% to 88.5%) |
| The product's past return rate | 50.0% (46.8% to 53.2%) | 50.0% (47.1% to 52.9%) | 50.0% (46.0% to 54.0%) | 50.0% (42.3% to 57.7%) | 50.0% (42.4% to 57.6%) | 50.0% (43.7% to 56.3%) |
| True odds (the ceiling) | 98.1% (97.0% to 99.0%) | 98.2% (97.3% to 99.0%) | 98.5% (97.1% to 99.3%) | 99.4% (96.5% to 100.0%) | 95.7% (91.3% to 98.8%) | 98.7% (96.3% to 100.0%) |
| Google, no photos | 81.6% (78.9% to 84.1%) | 81.1% (78.7% to 83.3%) | 78.7% (75.1% to 82.1%) | 89.2% (83.3% to 93.6%) | 84.6% (78.2% to 90.1%) | 79.1% (73.5% to 84.3%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.9% to 53.4%) | 50.1% (47.2% to 53.0%) |
| More returns refused | 49.9% (46.7% to 53.2%) | 50.0% (47.1% to 52.9%) |
| More text by the customer | 50.1% (46.8% to 53.3%) | 49.9% (46.9% to 52.9%) |
| More conversations | 49.3% (46.0% to 52.5%) | 49.2% (46.3% to 52.1%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 256 | 0.68 (0.59 to 0.76) | 0.70 (0.62 to 0.78) | 0.35 (0.22 to 0.47) | 0.72 (0.64 to 0.79) |
| Runs into something told in words only | 206 | 0.69 (0.59 to 0.78) | 0.70 (0.60 to 0.79) | 0.30 (0.16 to 0.43) | 0.71 (0.61 to 0.80) |
| Runs into something told by photo only (few) | 11 | 0.54 (-0.11 to 0.81) | 0.68 (0.11 to 0.85) | 0.27 (-0.50 to 0.83) | 0.63 (0.01 to 0.84) |
| Runs into something told in words and by photo | 39 | 0.65 (0.42 to 0.82) | 0.72 (0.52 to 0.86) | 0.54 (0.28 to 0.70) | 0.73 (0.53 to 0.86) |
| Runs into something never told | 331 | 0.75 (0.68 to 0.80) | 0.75 (0.69 to 0.80) | 0.68 (0.61 to 0.74) | 0.75 (0.68 to 0.80) |
| Runs into nothing | 12,543 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 1,085 | 0.85 (0.83 to 0.87) | 0.85 (0.83 to 0.88) | 0.73 (0.69 to 0.76) | 0.85 (0.83 to 0.87) |
| Last contact by email | 4,652 | 0.83 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 3,244 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by phone | 5,234 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| 1 conversation | 2,263 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 3,515 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,795 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 3,557 | 0.86 (0.85 to 0.87) | 0.87 (0.86 to 0.88) | 0.77 (0.76 to 0.79) | 0.87 (0.86 to 0.88) |
| Was denied a return before | 2,633 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.74 (0.72 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return | 56 | 0.67 (0.48 to 0.80) | 0.77 (0.60 to 0.87) | 0.56 (0.28 to 0.73) | 0.77 (0.60 to 0.87) |
| Never denied a return | 10,497 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.84) |
| Had an approved return that was never sent | 2,690 | 0.83 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 23 | 0.73 (0.30 to 0.92) | 0.82 (0.49 to 0.95) | 0.84 (0.56 to 0.96) | 0.83 (0.51 to 0.96) |
| No approved return left unsent | 10,440 | 0.83 (0.82 to 0.84) | 0.83 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.83 to 0.84) |
| Customer for less than a year | 1,678 | 0.77 (0.74 to 0.79) | 0.77 (0.74 to 0.80) | 0.72 (0.69 to 0.75) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 11,452 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 804 | 0.69 (0.65 to 0.73) | 0.72 (0.67 to 0.75) | 0.60 (0.55 to 0.65) | 0.71 (0.67 to 0.75) |
| On sale for 3 months or more | 12,326 | 0.84 (0.83 to 0.84) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 8,072 | 0.82 (0.81 to 0.83) | 0.82 (0.81 to 0.83) | 0.75 (0.74 to 0.76) | 0.82 (0.81 to 0.83) |
| At least one photo | 5,058 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.77 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 1,054 | 74.7% (71.8% to 77.3%) | 865 | 87.1% (84.7% to 89.2%) | 81.2% (78.4% to 83.8%) |
| told by photo only | 243 | 45.3% (39.1% to 51.5%) | 233 | 75.1% (69.2% to 80.3%) | 47.2% (40.8% to 53.7%) |
| told in words and by photo | 81 | 81.5% (71.7% to 89.7%) | 43 | 95.3% (84.5% to 100.0%) | 81.4% (67.4% to 93.0%) |
| never told | 321 | 1.6% (0.3% to 3.6%) | 0 | - | - |
| told less than 3 months ago | 99 | 66.7% (56.9% to 76.0%) | 54 | 88.9% (77.8% to 96.3%) | 74.1% (61.1% to 85.2%) |
| told 3 to 12 months ago | 308 | 71.4% (65.7% to 77.1%) | 252 | 88.5% (84.0% to 92.5%) | 73.8% (68.0% to 79.0%) |
| told 1 to 2 years ago | 301 | 69.8% (64.3% to 75.1%) | 254 | 83.9% (78.8% to 88.2%) | 78.0% (72.5% to 82.7%) |
| told more than 2 years ago | 670 | 69.7% (66.1% to 73.2%) | 581 | 83.5% (80.2% to 86.4%) | 72.8% (68.7% to 76.3%) |
| told by email | 561 | 67.7% (63.7% to 71.9%) | 474 | 84.2% (80.6% to 87.4%) | 70.9% (66.6% to 75.1%) |
| told by chat | 370 | 66.5% (61.4% to 71.7%) | 301 | 83.4% (78.8% to 87.4%) | 71.4% (66.1% to 76.4%) |
| told by phone | 447 | 75.4% (71.1% to 79.3%) | 366 | 87.2% (83.3% to 90.4%) | 80.9% (76.5% to 85.0%) |
| told no fact while being denied a return | 1,308 | 69.6% (67.0% to 72.1%) | 1,083 | 85.2% (83.0% to 87.2%) | 74.2% (71.5% to 76.9%) |
| told a fact while being denied a return | 70 | 75.7% (64.5% to 85.7%) | 58 | 79.3% (67.2% to 89.7%) | 74.1% (61.6% to 84.5%) |
| told no fact about a return approved but never sent | 1,356 | 70.0% (67.4% to 72.4%) | 1,125 | 85.3% (83.2% to 87.4%) | 74.1% (71.5% to 76.6%) |
| told a fact about a return approved but never sent (few) | 22 | 63.6% (42.4% to 82.6%) | 16 | 56.2% (31.2% to 81.2%) | 81.2% (57.0% to 100.0%) |
| 1 conversation | 216 | 76.4% (70.2% to 81.9%) | 195 | 89.2% (84.1% to 93.3%) | 81.0% (74.9% to 86.7%) |
| 2 or 3 conversations | 447 | 72.3% (67.9% to 76.2%) | 400 | 82.5% (78.5% to 86.2%) | 73.2% (68.7% to 77.5%) |
| 4 to 7 conversations | 433 | 67.4% (62.8% to 71.7%) | 359 | 85.5% (81.5% to 89.1%) | 75.5% (70.8% to 80.2%) |
| 8 or more conversations | 282 | 64.9% (58.8% to 71.0%) | 187 | 84.5% (78.6% to 89.3%) | 66.8% (59.4% to 73.3%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 111 | 8.1% (3.5% to 14.7%) | 58 | 62.1% (49.2% to 74.1%) | 84.5% (73.1% to 93.1%) | 212 | 0.9% (0.0% to 5.1%) |
| tall | 87 | 63.2% (52.2% to 73.6%) | 53 | 81.1% (68.6% to 90.6%) | 73.6% (60.4% to 84.9%) | 72 | 2.8% (0.0% to 9.6%) |
| petite | 84 | 64.3% (53.5% to 74.4%) | 61 | 83.6% (72.4% to 91.8%) | 65.6% (53.0% to 77.0%) | 124 | 8.1% (3.3% to 14.3%) |
| iphone_home | 72 | 80.6% (70.0% to 88.9%) | 63 | 88.9% (78.8% to 95.2%) | 96.8% (89.1% to 100.0%) | 117 | 0.9% (0.0% to 4.7%) |
| android_home | 66 | 86.4% (76.1% to 93.9%) | 60 | 91.7% (81.9% to 98.3%) | 96.7% (88.6% to 100.0%) | 77 | 0.0% (0.0% to 4.9%) |
| hates_assembly | 65 | 52.3% (40.4% to 64.0%) | 63 | 73.0% (61.0% to 84.1%) | 66.7% (54.4% to 77.8%) | 25 | 0.0% (0.0% to 13.3%) |
| hates_synthetics | 60 | 76.7% (64.6% to 86.7%) | 50 | 90.0% (78.6% to 98.0%) | 84.0% (71.5% to 94.0%) | 150 | 3.3% (0.7% to 7.6%) |
| wide_feet | 54 | 100.0% (93.0% to 100.0%) | 40 | 90.0% (77.0% to 97.5%) | 60.0% (44.6% to 75.0%) | 57 | 10.5% (3.5% to 21.1%) |
| no_apps | 53 | 92.5% (82.1% to 98.1%) | 53 | 96.2% (87.2% to 100.0%) | 96.2% (87.2% to 100.0%) | 39 | 2.6% (0.0% to 13.2%) |
| wool_itch | 53 | 94.3% (84.6% to 100.0%) | 38 | 94.7% (82.7% to 100.0%) | 55.3% (39.5% to 71.0%) | 108 | 1.8% (0.0% to 6.5%) |
| partner_vetoes | 46 | 19.6% (8.3% to 33.6%) | 32 | 87.5% (71.9% to 96.9%) | 81.2% (64.7% to 93.8%) | 91 | 0.0% (0.0% to 4.8%) |
| tiny_counter | 46 | 63.0% (48.6% to 76.1%) | 44 | 75.0% (60.6% to 88.6%) | 65.9% (51.1% to 79.5%) | 53 | 1.9% (0.0% to 9.9%) |
| vegan | 39 | 94.9% (83.1% to 100.0%) | 22 | 95.5% (78.2% to 100.0%) | 100.0% (85.1% to 100.0%) | 67 | 6.0% (1.4% to 14.4%) |
| helps_parent | 37 | 8.1% (0.0% to 21.3%) | 35 | 60.0% (42.9% to 77.1%) | 54.3% (37.1% to 71.4%) | 69 | 1.5% (0.0% to 7.8%) |
| between_sizes | 36 | 63.9% (47.2% to 77.8%) | 32 | 71.9% (54.6% to 87.5%) | 71.9% (54.6% to 87.5%) | 107 | 12.2% (5.7% to 20.8%) |
| induction_hob | 36 | 100.0% (90.4% to 100.0%) | 34 | 100.0% (89.8% to 100.0%) | 61.8% (44.1% to 76.5%) | 48 | 2.1% (0.0% to 10.9%) |
| sleeps_hot | 35 | 97.1% (85.5% to 100.0%) | 33 | 90.9% (76.4% to 100.0%) | 78.8% (62.3% to 93.9%) | 23 | 8.7% (0.0% to 26.8%) |
| no_drilling | 33 | 100.0% (89.6% to 100.0%) | 31 | 96.8% (83.8% to 100.0%) | 77.4% (60.2% to 90.3%) | 46 | 0.0% (0.0% to 7.7%) |
| small_hands | 32 | 75.0% (57.9% to 87.5%) | 31 | 87.1% (71.2% to 96.8%) | 61.3% (43.8% to 77.4%) | 12 | 0.0% (0.0% to 24.2%) |
| low_sugar | 31 | 90.3% (75.1% to 100.0%) | 25 | 100.0% (86.7% to 100.0%) | 72.0% (52.4% to 92.0%) | 31 | 0.0% (0.0% to 12.9%) |
| fragrance_sensitive (few) | 27 | 96.3% (81.7% to 100.0%) | 22 | 100.0% (85.1% to 100.0%) | 63.6% (40.9% to 81.8%) | 31 | 0.0% (0.0% to 12.5%) |
| big_dog (few) | 24 | 91.7% (74.1% to 100.0%) | 20 | 80.0% (58.4% to 95.0%) | 65.0% (43.3% to 85.0%) | 25 | 0.0% (0.0% to 14.9%) |
| no_outdoor_space (few) | 23 | 100.0% (85.7% to 100.0%) | 19 | 94.7% (75.4% to 100.0%) | 84.2% (62.4% to 100.0%) | 32 | 0.0% (0.0% to 10.7%) |
| no_plastic_food (few) | 23 | 100.0% (85.7% to 100.0%) | 22 | 90.9% (72.2% to 100.0%) | 90.9% (72.2% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| back_injury (few) | 22 | 90.9% (72.2% to 100.0%) | 21 | 85.7% (65.4% to 100.0%) | 47.6% (28.3% to 67.6%) | 32 | 9.4% (0.0% to 24.3%) |
| heavy_chewer (few) | 21 | 76.2% (54.9% to 90.5%) | 21 | 90.5% (71.1% to 100.0%) | 61.9% (38.1% to 81.0%) | 24 | 4.2% (0.0% to 20.2%) |
| picky_cat (few) | 21 | 47.6% (28.3% to 67.6%) | 20 | 80.0% (58.4% to 95.0%) | 85.0% (64.0% to 100.0%) | 18 | 11.1% (0.0% to 33.5%) |
| nickel_allergy (few) | 19 | 94.7% (75.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 58.8% (35.3% to 82.3%) | 15 | 0.0% (0.0% to 20.4%) |
| low_vision (few) | 17 | 76.5% (52.7% to 94.1%) | 16 | 81.2% (56.2% to 100.0%) | 62.5% (37.5% to 87.5%) | 22 | 0.0% (0.0% to 15.5%) |
| narrow_feet (few) | 16 | 81.2% (56.2% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (26.7% to 80.0%) | 30 | 3.3% (0.0% to 16.7%) |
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
| everyday | 12,461 | 237 | 0.939 (0.922 to 0.954) | 57.8% (50.9% to 64.8%) | 1.1% (0.9% to 1.3%) |
| twins | 2,282 | 1,141 | 0.926 (0.915 to 0.936) | 72.4% (69.6% to 74.9%) | 3.2% (2.2% to 4.3%) |

### What the photos add

Everyday orders with a photo in view, 5,058: ranking score 0.766 (0.751 to 0.780) with photos, 0.777 (0.762 to 0.790) without, difference -0.010 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 865 | 87.1% (84.7% to 89.2%) | 87.1% (84.7% to 89.1%) | +0.0 (-0.7 to +0.7) |
| told by photo only | 233 | 75.1% (69.2% to 80.7%) | 56.2% (49.8% to 62.7%) | +18.9 (+13.3 to +24.3) |
| told in words and by photo | 43 | 95.3% (84.5% to 100.0%) | 95.3% (84.5% to 100.0%) | +0.0 (-9.7 to +9.7) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 319 | 235 | +0.02 (-0.06 to +0.11) | -0.03 (-0.10 to +0.05) | -0.06 (-0.13 to +0.01) |
| twins, over or somebody else's, against all others | 319 | 822 | -0.08 (-0.15 to -0.01) | -0.09 (-0.14 to -0.03) | -0.12 (-0.18 to -0.07) |
| twins, over | 157 | 235 | -0.02 (-0.12 to +0.08) | -0.01 (-0.09 to +0.08) | -0.08 (-0.16 to +0.01) |
| twins, somebody else's | 162 | 235 | +0.07 (-0.04 to +0.18) | -0.05 (-0.13 to +0.04) | -0.05 (-0.14 to +0.03) |
| twins, no problem with this product | 587 | 235 | +0.14 (+0.06 to +0.23) | +0.09 (+0.01 to +0.16) | +0.08 (+0.01 to +0.16) |
| everyday, any | 1012 | 10891 | +0.09 (+0.04 to +0.14) | +0.04 (-0.00 to +0.07) | +0.04 (+0.00 to +0.08) |
| everyday, over | 43 | 10891 | +0.07 (-0.12 to +0.25) | +0.17 (+0.04 to +0.30) | +0.14 (+0.03 to +0.24) |
| everyday, no problem with this product | 973 | 10891 | +0.09 (+0.04 to +0.14) | +0.03 (-0.01 to +0.07) | +0.04 (-0.00 to +0.08) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 15,412 | 0 | 0 | 107,067,380 | 5,302 | 41,527 | 0.62 |
| test | tables | 15,414 | 0 | 0 | 64,090,242 | 3,304 | 25,240 | 0.48 |
| test | no_photos | 5,958 | 0 | 0 | 54,249,616 | 7,827 | 39,887 | 0.57 |
| past | messy | 7,898 | 0 | 0 | 33,515,557 | 3,190 | 29,529 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KQ8AB7443BE | Indoor Herb Garden Kit with Grow Light | 24% | 21% | 46% | 24% | 46% | yes |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 30% | 71% | yes |
| Twins: told something that is no problem with this product | KHN3H8VNR2B | Women's Chunky Open-Front Cardigan | 13% | 13% | 19% | 13% | 11% | no |
| Twins: told only old news or somebody else's problem | KVZ8CN753S6 | Upholstered Platform Bed Frame, Queen | 12% | 11% | 15% | 11% | 7% | no |
| Twins: told nothing on the subject | KWCE5DM6BXS | Bluetooth Item Trackers for Android, 4-Pack | 13% | 11% | 15% | 11% | 6% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 13% | 53% | yes |
| Everyday: runs into something a photo showed | KSH3J3NEF6Y | Women's V-Neck Pullover Sweater | 33% | 39% | 43% | 37% | 69% | no |
| Everyday: runs into something never told | KC98FEVAWWE | Men's Waxed Cotton Field Jacket | 35% | 30% | 25% | 29% | 49% | yes |
| Everyday: a false lead | KR5FAVWJT7Y | USB-C and Lightning Wall Charger, 30 W | 14% | 11% | 13% | 11% | 12% | no |
| Everyday: runs into nothing and came back | KZN68DGH7BX | Packable Rain Jacket, Taped Seams | 23% | 24% | 20% | 23% | 69% | yes |
| Everyday: runs into nothing and was kept | KF464DK9RPH | Gentle Hydrating Cleanser, 16 oz | 5% | 8% | 11% | 8% | 5% | no |
| All test orders: the customer told a fact while being denied a return | K54D94FAGZ4 | Women's Tall Bootcut Jeans | 31% | 32% | 28% | 30% | 19% | yes |
