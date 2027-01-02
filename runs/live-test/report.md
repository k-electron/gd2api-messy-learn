# Report: live-test

> **PROVISIONAL: 15,699 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 8,048 of 9,410 past orders.**

Made 2027-01-02 10:18 UTC from 15,699 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.087 to -0.074), n = 13,361 of 4,299 customers<br>What M1 can show is limited: 259 of these orders (1.9% (1.7% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.011 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.087 to -0.075), n = 13,361 of 4,299 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.001 to +0.000), n = 13,361 of 4,299 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.003 to +0.002). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.028 to -0.019), n = 13,361 of 4,299 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 84.7% (82.2% to 86.8%), n = 926<br>Google minus GBM, hard twins: right twins +6.9 (+3.9 to +10.0) points, n = 926<br>Hard pairs whose other customer told of something harmless here, 599: Google 82.6% (79.4% to 85.6%), GBM 75.5% (71.9% to 78.8%).<br>Hard pairs whose other customer told of something over, and said so, 161: Google 89.4% (83.7% to 93.8%), GBM 81.4% (74.7% to 87.6%).<br>Of these, an agent answered that it does not stand in the way, 82: Google 87.8% (79.0% to 93.9%), GBM 75.6% (65.3% to 84.2%).<br>Of these, an agent did not answer that it does not stand in the way, 79: Google 91.1% (82.8% to 96.2%), GBM 87.3% (78.2% to 93.7%).<br>Hard pairs whose other customer told of somebody else's problem, 166: Google 87.4% (81.4% to 92.2%), GBM 82.5% (76.0% to 87.9%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.1 to 3.6) points, n = 13,361 of 4,299 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.1 to +3.6) points, n = 13,361 of 4,299 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 74.5% (67.2% to 80.9%), n = 157<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 58.0% (49.7% to 65.6%), n = 157<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +16.6 (+10.2 to +22.9) points, n = 157<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 157 pairs: 74.5% (67.2% to 80.9%) with photos, 58.0% (49.7% to 65.6%) without. The photos move Google from the wrong customer to the right one in 28 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 109 pairs remain without the 48 in which a customer's words describe another view than the picture: 76.1% (67.3% to 83.5%) with photos, 57.8% (48.4% to 67.0%) without. The photos move Google from the wrong customer to the right one in 21 pairs and from the right one to the wrong one in 1.<br>All 171 hard pairs told by photo only: 75.4% (68.5% to 81.9%) with photos, 58.5% (50.9% to 66.1%) without. The photos move Google from the wrong customer to the right one in 31 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.1% (46.6% to 61.4%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.029 (-0.052 to 0.120), n = 243 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 13,361 of 4,299 customers<br>The gain is too small to matter. |

## Everyday orders: 13,361, of 4,299 customers

Orders of one customer are alike, so they tell as much as 6,998 independent orders would about the true odds, and as 11,426 about what came back.

14.0% (13.3% to 14.6%) came back. Saying that of every order would give a log loss of 0.404 (0.393 to 0.416).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.829 (0.822 to 0.836) | 0.745 (0.734 to 0.757) | 0.356 (0.345 to 0.367) | 0.4 (0.2 to 0.6) | +0.3 (+0.1 to +0.6) |
| GBM | 0.838 (0.831 to 0.845) | 0.750 (0.739 to 0.761) | 0.354 (0.344 to 0.365) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.4) |
| Google | 0.757 (0.748 to 0.766) | 0.724 (0.712 to 0.736) | 0.374 (0.364 to 0.384) | 3.4 (3.1 to 3.6) | +3.4 (+3.1 to +3.6) |
| GBM + Google | 0.837 (0.830 to 0.844) | 0.750 (0.739 to 0.761) | 0.354 (0.344 to 0.365) | 0.4 (0.3 to 0.7) | -0.1 (-0.3 to +0.2) |
| GBM, same formula without Google | 0.838 (0.831 to 0.845) | 0.750 (0.739 to 0.761) | 0.354 (0.344 to 0.365) | 0.4 (0.3 to 0.6) | -0.1 (-0.3 to +0.2) |
| GBM, tables only | 0.838 (0.831 to 0.845) | 0.748 (0.737 to 0.760) | 0.355 (0.345 to 0.366) | 0.4 (0.3 to 0.7) | +0.3 (+0.1 to +0.5) |
| GBM told the facts by hand | 0.839 (0.832 to 0.846) | 0.753 (0.741 to 0.764) | 0.352 (0.342 to 0.363) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.4) |
| Google, tables only | 0.781 (0.772 to 0.789) | 0.728 (0.716 to 0.740) | 0.365 (0.354 to 0.376) | 1.2 (1.0 to 1.4) | +1.1 (+0.9 to +1.4) |
| Average of GBM and Google | 0.814 (0.806 to 0.822) | 0.742 (0.730 to 0.754) | 0.359 (0.349 to 0.369) | 1.8 (1.5 to 2.0) | +1.8 (+1.5 to +2.0) |
| The product's past return rate | 0.766 (0.757 to 0.776) | 0.722 (0.710 to 0.734) | 0.366 (0.356 to 0.377) | 0.3 (0.2 to 0.5) | +0.1 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.800 to 0.822) | 0.314 (0.303 to 0.324) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.011 to -0.006) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.072 (+0.066 to +0.079) | +0.021 (+0.015 to +0.027) | -0.018 (-0.021 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.011 to -0.006) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.081 (+0.074 to +0.087) | +0.026 (+0.020 to +0.032) | -0.019 (-0.023 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.001) | -0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.080 (-0.086 to -0.074) | -0.026 (-0.031 to -0.021) | +0.019 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.3% to 16.5%) | 28.2% (27.5% to 28.9%) | 46.5% (45.7% to 47.3%) |
| GBM | 16.5% (15.9% to 17.2%) | 28.7% (28.0% to 29.5%) | 47.3% (46.5% to 48.1%) |
| Google | 14.4% (13.7% to 15.0%) | 25.9% (25.2% to 26.9%) | 43.9% (43.0% to 44.7%) |
| GBM + Google | 16.6% (15.9% to 17.2%) | 28.7% (28.0% to 29.6%) | 47.3% (46.6% to 48.2%) |
| GBM, same formula without Google | 16.5% (15.9% to 17.2%) | 28.7% (28.0% to 29.5%) | 47.3% (46.5% to 48.1%) |
| GBM, tables only | 16.2% (15.6% to 16.8%) | 28.4% (27.7% to 29.2%) | 46.8% (46.0% to 47.7%) |
| GBM told the facts by hand | 16.9% (16.3% to 17.5%) | 29.0% (28.3% to 29.8%) | 47.5% (46.7% to 48.4%) |
| Google, tables only | 14.8% (14.3% to 15.5%) | 26.5% (25.7% to 27.2%) | 44.3% (43.5% to 45.2%) |
| Average of GBM and Google | 16.0% (15.3% to 16.6%) | 27.8% (27.1% to 28.6%) | 46.2% (45.3% to 47.1%) |
| The product's past return rate | 13.0% (12.4% to 13.7%) | 24.1% (23.3% to 24.9%) | 42.7% (41.9% to 43.6%) |
| True odds (the ceiling) | 25.0% (24.6% to 25.5%) | 39.0% (38.4% to 39.6%) | 56.6% (55.9% to 57.1%) |

## Twin orders: 2,338, of 2,338 customers

25.6% (23.9% to 27.3%) came back. Saying that of every order would give a log loss of 0.569 (0.551 to 0.587).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.533 (0.507 to 0.558) | 0.641 (0.615 to 0.664) | 0.579 (0.549 to 0.609) | 8.7 (8.3 to 9.2) | -8.6 (-9.1 to -8.2) |
| GBM | 0.668 (0.648 to 0.689) | 0.680 (0.656 to 0.704) | 0.547 (0.519 to 0.574) | 6.9 (6.4 to 7.3) | -6.9 (-7.3 to -6.4) |
| Google | 0.652 (0.631 to 0.674) | 0.660 (0.637 to 0.684) | 0.612 (0.589 to 0.636) | 8.8 (8.2 to 9.8) | +8.4 (+7.5 to +9.3) |
| GBM + Google | 0.713 (0.693 to 0.731) | 0.692 (0.668 to 0.716) | 0.536 (0.511 to 0.563) | 6.1 (5.6 to 6.5) | -6.1 (-6.5 to -5.6) |
| GBM, same formula without Google | 0.668 (0.648 to 0.689) | 0.680 (0.656 to 0.704) | 0.549 (0.521 to 0.577) | 7.3 (6.8 to 7.7) | -7.3 (-7.7 to -6.8) |
| GBM, tables only | 0.539 (0.513 to 0.564) | 0.638 (0.612 to 0.662) | 0.582 (0.551 to 0.612) | 8.9 (8.5 to 9.4) | -8.9 (-9.4 to -8.5) |
| GBM told the facts by hand | 0.795 (0.780 to 0.809) | 0.722 (0.699 to 0.745) | 0.509 (0.487 to 0.531) | 1.7 (1.3 to 2.2) | -1.7 (-2.1 to -1.2) |
| Google, tables only | 0.519 (0.490 to 0.546) | 0.631 (0.606 to 0.654) | 0.582 (0.553 to 0.613) | 7.6 (7.1 to 8.2) | -6.9 (-7.4 to -6.4) |
| Average of GBM and Google | 0.705 (0.686 to 0.724) | 0.680 (0.657 to 0.703) | 0.533 (0.512 to 0.554) | 2.9 (2.4 to 3.5) | +0.8 (+0.2 to +1.4) |
| The product's past return rate | 0.488 (0.461 to 0.513) | 0.622 (0.597 to 0.645) | 0.588 (0.558 to 0.619) | 9.2 (8.7 to 9.6) | -9.2 (-9.6 to -8.7) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.782 (0.761 to 0.802) | 0.469 (0.447 to 0.491) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.135 (-0.149 to -0.123) | -0.039 (-0.050 to -0.028) | +0.032 (+0.026 to +0.038) |
| Regression minus Google | -0.119 (-0.146 to -0.092) | -0.019 (-0.045 to +0.004) | -0.033 (-0.062 to -0.004) |
| Regression minus GBM + Google | -0.179 (-0.195 to -0.166) | -0.051 (-0.064 to -0.039) | +0.043 (+0.035 to +0.050) |
| GBM minus Google | +0.016 (-0.006 to +0.040) | +0.020 (-0.002 to +0.041) | -0.065 (-0.090 to -0.040) |
| GBM minus GBM + Google | -0.044 (-0.049 to -0.040) | -0.012 (-0.017 to -0.008) | +0.010 (+0.008 to +0.013) |
| Google minus GBM + Google | -0.060 (-0.082 to -0.041) | -0.032 (-0.050 to -0.014) | +0.076 (+0.052 to +0.099) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.6% (8.0% to 9.7%) | 17.5% (16.4% to 18.4%) | 31.2% (30.0% to 32.5%) |
| GBM | 10.2% (9.5% to 10.9%) | 19.6% (18.7% to 20.7%) | 35.8% (34.6% to 37.0%) |
| Google | 8.5% (7.8% to 9.2%) | 17.0% (16.1% to 18.0%) | 31.9% (30.8% to 33.1%) |
| GBM + Google | 10.7% (10.0% to 11.5%) | 20.1% (19.2% to 21.1%) | 36.7% (35.5% to 37.8%) |
| GBM, same formula without Google | 10.2% (9.5% to 10.9%) | 19.6% (18.7% to 20.7%) | 35.8% (34.6% to 37.0%) |
| GBM, tables only | 8.8% (8.1% to 9.6%) | 17.1% (16.0% to 18.1%) | 31.6% (30.3% to 32.9%) |
| GBM told the facts by hand | 11.9% (11.3% to 12.4%) | 22.6% (21.7% to 23.4%) | 39.8% (38.7% to 40.8%) |
| Google, tables only | 8.5% (7.8% to 9.3%) | 16.9% (15.8% to 17.9%) | 31.6% (30.4% to 32.8%) |
| Average of GBM and Google | 11.0% (10.3% to 11.7%) | 19.6% (18.7% to 20.6%) | 34.1% (33.0% to 35.3%) |
| The product's past return rate | 8.7% (8.1% to 9.1%) | 16.5% (15.8% to 17.2%) | 30.0% (29.0% to 31.0%) |
| True odds (the ceiling) | 14.6% (14.2% to 14.9%) | 26.5% (25.9% to 27.1%) | 46.1% (45.3% to 46.9%) |

## Twins: 1,169 pairs, 926 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 926 | All pairs, 1,169 | The other customer told something that is no problem with this product, 599 | The other customer told only of something that is over, and said so, 161 | The other customer told only of somebody else's problem, 166 | The other customer told nothing on the subject, 243 |
|---|---|---|---|---|---|---|
| Regression | 52.5% (49.3% to 55.8%) | 50.1% (47.2% to 53.0%) | 50.7% (46.7% to 54.8%) | 53.4% (45.7% to 61.5%) | 57.8% (50.0% to 65.1%) | 41.1% (34.6% to 47.4%) |
| GBM | 77.8% (74.8% to 80.5%) | 74.3% (71.8% to 76.8%) | 75.5% (71.9% to 78.8%) | 81.4% (74.7% to 87.0%) | 82.5% (76.0% to 88.5%) | 61.3% (55.1% to 67.5%) |
| Google | 84.7% (82.2% to 86.8%) | 84.8% (82.6% to 86.8%) | 82.6% (79.4% to 85.8%) | 89.4% (83.7% to 93.8%) | 87.4% (81.4% to 92.2%) | 85.2% (80.2% to 89.7%) |
| GBM + Google | 85.5% (83.1% to 87.8%) | 83.8% (81.6% to 85.9%) | 83.8% (80.6% to 86.6%) | 87.6% (81.6% to 92.5%) | 89.8% (84.2% to 94.0%) | 77.4% (71.7% to 82.7%) |
| GBM, same formula without Google | 77.8% (74.8% to 80.5%) | 74.3% (71.8% to 76.8%) | 75.5% (71.9% to 78.8%) | 81.4% (74.7% to 87.0%) | 82.5% (76.0% to 88.5%) | 61.3% (55.1% to 67.5%) |
| GBM, tables only | 53.0% (49.8% to 56.5%) | 50.0% (47.2% to 52.9%) | 49.9% (45.9% to 54.1%) | 56.5% (48.8% to 63.9%) | 60.8% (53.2% to 68.1%) | 38.7% (32.5% to 44.9%) |
| GBM told the facts by hand | 93.6% (91.9% to 95.1%) | 93.8% (92.3% to 95.1%) | 96.7% (94.9% to 98.0%) | 77.6% (70.6% to 83.9%) | 98.2% (94.8% to 100.0%) | 94.7% (91.1% to 97.5%) |
| Google, tables only | 53.0% (49.8% to 56.3%) | 51.2% (48.4% to 54.1%) | 49.4% (45.4% to 53.4%) | 60.9% (53.2% to 68.3%) | 58.4% (50.8% to 66.3%) | 44.4% (38.3% to 51.4%) |
| Average of GBM and Google | 87.2% (84.8% to 89.2%) | 86.4% (84.3% to 88.4%) | 85.1% (82.1% to 88.0%) | 90.7% (85.2% to 94.4%) | 91.0% (85.6% to 95.2%) | 83.5% (78.4% to 88.5%) |
| The product's past return rate | 50.0% (46.8% to 53.2%) | 50.0% (47.1% to 52.9%) | 50.0% (46.0% to 54.0%) | 50.0% (42.4% to 57.6%) | 50.0% (42.5% to 57.5%) | 50.0% (43.8% to 56.2%) |
| True odds (the ceiling) | 98.2% (97.1% to 98.9%) | 98.3% (97.4% to 99.0%) | 98.5% (97.2% to 99.3%) | 99.4% (96.6% to 100.0%) | 95.8% (91.5% to 98.8%) | 98.8% (96.4% to 100.0%) |
| Google, no photos | 81.6% (79.0% to 84.0%) | 81.1% (78.8% to 83.3%) | 79.0% (75.5% to 82.3%) | 88.8% (83.0% to 93.2%) | 84.3% (78.0% to 89.2%) | 79.0% (73.5% to 84.4%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (46.9% to 53.4%) | 50.1% (47.2% to 52.9%) |
| More returns refused | 50.0% (46.8% to 53.2%) | 50.1% (47.2% to 52.9%) |
| More text by the customer | 50.2% (46.8% to 53.4%) | 50.0% (47.1% to 52.9%) |
| More conversations | 49.4% (46.2% to 52.6%) | 49.4% (46.5% to 52.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 259 | 0.69 (0.59 to 0.77) | 0.71 (0.62 to 0.78) | 0.36 (0.24 to 0.46) | 0.72 (0.63 to 0.79) |
| Runs into something told in words only | 208 | 0.69 (0.59 to 0.78) | 0.70 (0.60 to 0.78) | 0.30 (0.15 to 0.44) | 0.71 (0.62 to 0.79) |
| Runs into something told by photo only (few) | 11 | 0.54 (-0.11 to 0.81) | 0.68 (0.11 to 0.85) | 0.27 (-0.50 to 0.83) | 0.63 (0.01 to 0.84) |
| Runs into something told in words and by photo | 40 | 0.68 (0.44 to 0.84) | 0.74 (0.54 to 0.88) | 0.56 (0.33 to 0.72) | 0.75 (0.55 to 0.88) |
| Runs into something never told | 341 | 0.74 (0.68 to 0.79) | 0.74 (0.68 to 0.79) | 0.68 (0.60 to 0.74) | 0.74 (0.68 to 0.80) |
| Runs into nothing | 12,761 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 1,113 | 0.85 (0.83 to 0.88) | 0.86 (0.83 to 0.88) | 0.73 (0.69 to 0.76) | 0.85 (0.83 to 0.87) |
| Last contact by email | 4,728 | 0.83 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 3,302 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by phone | 5,331 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| 1 conversation | 2,293 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 3,570 | 0.82 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,869 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 3,629 | 0.86 (0.85 to 0.87) | 0.87 (0.86 to 0.88) | 0.77 (0.76 to 0.79) | 0.87 (0.86 to 0.88) |
| Was denied a return before | 2,686 | 0.84 (0.82 to 0.86) | 0.84 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return | 56 | 0.67 (0.48 to 0.80) | 0.77 (0.60 to 0.87) | 0.56 (0.28 to 0.73) | 0.77 (0.60 to 0.87) |
| Never denied a return | 10,675 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.84) |
| Had an approved return that was never sent | 2,744 | 0.83 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 25 | 0.74 (0.33 to 0.93) | 0.79 (0.45 to 0.94) | 0.79 (0.43 to 0.95) | 0.80 (0.48 to 0.95) |
| No approved return left unsent | 10,617 | 0.83 (0.82 to 0.84) | 0.83 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.83 to 0.84) |
| Customer for less than a year | 1,703 | 0.76 (0.74 to 0.79) | 0.77 (0.74 to 0.79) | 0.72 (0.69 to 0.74) | 0.77 (0.74 to 0.79) |
| Customer for a year or more | 11,658 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 812 | 0.69 (0.64 to 0.73) | 0.72 (0.67 to 0.75) | 0.60 (0.55 to 0.65) | 0.71 (0.67 to 0.75) |
| On sale for 3 months or more | 12,549 | 0.84 (0.83 to 0.84) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 8,202 | 0.82 (0.81 to 0.83) | 0.82 (0.81 to 0.83) | 0.75 (0.74 to 0.76) | 0.82 (0.81 to 0.83) |
| At least one photo | 5,159 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.77 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 1,077 | 74.4% (71.5% to 77.0%) | 886 | 86.8% (84.4% to 89.0%) | 80.9% (78.2% to 83.4%) |
| told by photo only | 248 | 45.6% (39.1% to 51.8%) | 238 | 75.6% (69.8% to 81.1%) | 48.3% (42.0% to 54.6%) |
| told in words and by photo | 84 | 82.1% (72.6% to 89.7%) | 45 | 93.3% (82.1% to 100.0%) | 82.2% (68.7% to 93.3%) |
| never told | 331 | 1.5% (0.3% to 3.5%) | 0 | - | - |
| told less than 3 months ago | 103 | 64.1% (54.4% to 73.7%) | 57 | 89.5% (78.9% to 96.5%) | 75.4% (62.9% to 86.0%) |
| told 3 to 12 months ago | 317 | 71.6% (65.8% to 76.9%) | 260 | 88.1% (83.6% to 91.9%) | 74.2% (68.6% to 80.0%) |
| told 1 to 2 years ago | 309 | 69.9% (64.5% to 75.2%) | 262 | 83.2% (78.2% to 87.4%) | 77.1% (71.6% to 82.4%) |
| told more than 2 years ago | 680 | 69.7% (66.1% to 73.3%) | 590 | 83.6% (80.3% to 86.4%) | 73.0% (69.3% to 76.8%) |
| told by email | 576 | 67.5% (63.5% to 71.3%) | 487 | 83.8% (80.2% to 86.9%) | 70.6% (66.4% to 74.5%) |
| told by chat | 379 | 66.8% (61.8% to 71.6%) | 310 | 83.2% (78.7% to 87.4%) | 72.3% (66.8% to 77.1%) |
| told by phone | 454 | 75.1% (70.6% to 79.3%) | 372 | 87.4% (83.6% to 90.4%) | 80.9% (76.6% to 84.7%) |
| told no fact while being denied a return | 1,337 | 69.5% (66.9% to 72.2%) | 1,109 | 85.2% (83.0% to 87.4%) | 74.3% (71.7% to 76.8%) |
| told a fact while being denied a return | 72 | 75.0% (63.8% to 84.5%) | 60 | 76.7% (64.6% to 86.7%) | 75.0% (62.8% to 85.0%) |
| told no fact about a return approved but never sent | 1,387 | 69.9% (67.3% to 72.3%) | 1,153 | 85.2% (83.0% to 87.2%) | 74.2% (71.6% to 76.7%) |
| told a fact about a return approved but never sent (few) | 22 | 63.6% (42.4% to 82.6%) | 16 | 56.2% (31.2% to 81.2%) | 81.2% (57.0% to 100.0%) |
| 1 conversation | 219 | 76.3% (70.1% to 81.7%) | 197 | 89.3% (84.2% to 93.4%) | 81.2% (75.2% to 86.8%) |
| 2 or 3 conversations | 455 | 72.3% (68.0% to 76.4%) | 407 | 82.3% (78.3% to 86.0%) | 73.5% (68.8% to 77.6%) |
| 4 to 7 conversations | 444 | 67.3% (62.8% to 71.6%) | 370 | 86.0% (82.0% to 89.5%) | 75.9% (71.3% to 80.3%) |
| 8 or more conversations | 291 | 64.6% (58.6% to 70.2%) | 195 | 83.1% (77.2% to 88.2%) | 66.1% (59.3% to 72.4%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 114 | 8.8% (4.2% to 15.4%) | 60 | 63.3% (50.7% to 75.0%) | 83.3% (72.0% to 91.7%) | 216 | 0.9% (0.0% to 5.1%) |
| tall | 89 | 64.0% (53.2% to 75.3%) | 55 | 80.0% (67.6% to 90.9%) | 74.6% (61.7% to 85.5%) | 73 | 2.7% (0.0% to 9.5%) |
| petite | 85 | 64.7% (54.0% to 74.7%) | 62 | 83.9% (72.8% to 91.9%) | 64.5% (51.6% to 75.8%) | 129 | 7.8% (3.3% to 13.7%) |
| iphone_home | 75 | 80.0% (69.6% to 88.0%) | 66 | 89.4% (79.7% to 95.5%) | 95.5% (87.5% to 100.0%) | 121 | 0.8% (0.0% to 4.5%) |
| android_home | 69 | 87.0% (77.0% to 94.2%) | 63 | 92.1% (82.7% to 98.4%) | 96.8% (89.1% to 100.0%) | 83 | 0.0% (0.0% to 4.6%) |
| hates_assembly | 67 | 52.2% (38.8% to 64.2%) | 65 | 73.9% (62.1% to 84.6%) | 67.7% (55.4% to 78.5%) | 25 | 0.0% (0.0% to 13.3%) |
| hates_synthetics | 61 | 75.4% (63.3% to 86.4%) | 51 | 88.2% (76.6% to 96.1%) | 84.3% (72.0% to 94.1%) | 150 | 3.3% (0.7% to 7.6%) |
| wide_feet | 56 | 100.0% (93.2% to 100.0%) | 41 | 90.2% (77.5% to 97.6%) | 61.0% (45.7% to 75.6%) | 60 | 11.7% (4.8% to 22.2%) |
| wool_itch | 54 | 94.4% (84.9% to 100.0%) | 39 | 94.9% (83.1% to 100.0%) | 56.4% (41.0% to 71.8%) | 109 | 1.8% (0.0% to 6.5%) |
| no_apps | 53 | 92.5% (82.1% to 98.1%) | 53 | 96.2% (87.2% to 100.0%) | 96.2% (87.2% to 100.0%) | 39 | 2.6% (0.0% to 13.2%) |
| tiny_counter | 48 | 62.5% (48.4% to 75.0%) | 46 | 73.9% (59.7% to 87.0%) | 65.2% (50.8% to 78.3%) | 55 | 1.8% (0.0% to 9.6%) |
| partner_vetoes | 47 | 19.1% (8.3% to 32.9%) | 33 | 87.9% (72.7% to 97.0%) | 81.8% (65.6% to 93.9%) | 92 | 0.0% (0.0% to 4.7%) |
| helps_parent | 39 | 7.7% (0.0% to 20.3%) | 37 | 56.8% (40.5% to 71.3%) | 54.0% (37.8% to 70.3%) | 70 | 1.4% (0.0% to 7.7%) |
| vegan | 39 | 94.9% (83.1% to 100.0%) | 22 | 95.5% (78.2% to 100.0%) | 100.0% (85.1% to 100.0%) | 69 | 5.8% (1.4% to 14.0%) |
| between_sizes | 36 | 63.9% (47.2% to 77.8%) | 32 | 71.9% (54.6% to 87.5%) | 71.9% (54.6% to 87.5%) | 111 | 11.7% (5.5% to 20.1%) |
| induction_hob | 36 | 100.0% (90.4% to 100.0%) | 34 | 100.0% (89.8% to 100.0%) | 61.8% (44.1% to 76.5%) | 49 | 2.0% (0.0% to 10.7%) |
| sleeps_hot | 36 | 97.2% (85.8% to 100.0%) | 34 | 91.2% (77.0% to 100.0%) | 79.4% (63.2% to 91.2%) | 24 | 8.3% (0.0% to 25.9%) |
| small_hands | 35 | 74.3% (57.9% to 88.6%) | 34 | 88.2% (73.4% to 97.1%) | 64.7% (47.1% to 79.4%) | 12 | 0.0% (0.0% to 24.2%) |
| no_drilling | 34 | 100.0% (89.8% to 100.0%) | 32 | 96.9% (84.3% to 100.0%) | 78.1% (61.3% to 90.6%) | 47 | 0.0% (0.0% to 7.6%) |
| low_sugar | 31 | 90.3% (75.1% to 100.0%) | 25 | 100.0% (86.7% to 100.0%) | 72.0% (52.4% to 92.0%) | 32 | 0.0% (0.0% to 12.5%) |
| fragrance_sensitive (few) | 27 | 96.3% (81.7% to 100.0%) | 22 | 100.0% (85.1% to 100.0%) | 63.6% (40.9% to 81.8%) | 31 | 0.0% (0.0% to 12.5%) |
| big_dog (few) | 25 | 92.0% (74.9% to 100.0%) | 20 | 80.0% (58.4% to 95.0%) | 65.0% (43.3% to 85.0%) | 26 | 0.0% (0.0% to 14.3%) |
| no_outdoor_space (few) | 24 | 100.0% (86.2% to 100.0%) | 20 | 90.0% (69.9% to 100.0%) | 80.0% (58.4% to 95.0%) | 33 | 0.0% (0.0% to 10.4%) |
| no_plastic_food (few) | 23 | 100.0% (85.7% to 100.0%) | 22 | 90.9% (72.2% to 100.0%) | 90.9% (72.2% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| back_injury (few) | 22 | 90.9% (72.2% to 100.0%) | 21 | 85.7% (65.4% to 100.0%) | 47.6% (28.3% to 67.6%) | 32 | 9.4% (0.0% to 24.3%) |
| heavy_chewer (few) | 21 | 76.2% (54.9% to 90.5%) | 21 | 90.5% (71.1% to 100.0%) | 61.9% (38.1% to 81.0%) | 25 | 4.0% (0.0% to 19.5%) |
| picky_cat (few) | 21 | 47.6% (28.3% to 67.6%) | 20 | 80.0% (58.4% to 95.0%) | 85.0% (64.0% to 100.0%) | 18 | 11.1% (0.0% to 33.5%) |
| nickel_allergy (few) | 19 | 94.7% (75.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 58.8% (35.3% to 82.3%) | 15 | 0.0% (0.0% to 20.4%) |
| low_vision (few) | 17 | 76.5% (52.7% to 94.1%) | 16 | 81.2% (56.2% to 100.0%) | 62.5% (37.5% to 87.5%) | 23 | 0.0% (0.0% to 14.9%) |
| narrow_feet (few) | 16 | 81.2% (56.2% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (26.7% to 80.0%) | 33 | 3.0% (0.0% to 15.3%) |
| old_wiring (few) | 16 | 43.8% (18.8% to 68.8%) | 16 | 81.2% (57.0% to 100.0%) | 68.8% (43.8% to 87.5%) | 22 | 22.7% (4.5% to 43.4%) |
| one_event (few) | 16 | 12.5% (0.0% to 36.0%) | 16 | 75.0% (50.0% to 93.8%) | 37.5% (12.5% to 62.5%) | 37 | 2.7% (0.0% to 13.9%) |
| small_apartment (few) | 15 | 80.0% (54.8% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 31 | 3.2% (0.0% to 16.2%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 25 | 0.0% (0.0% to 13.8%) |
| mouthing_toddler (few) | 10 | 60.0% (30.0% to 90.0%) | 10 | 50.0% (20.0% to 80.0%) | 80.0% (49.0% to 100.0%) | 22 | 4.5% (0.0% to 22.0%) |
| noise_sensitive (few) | 10 | 80.0% (49.0% to 100.0%) | 9 | 88.9% | 66.7% | 19 | 0.0% (0.0% to 17.6%) |
| weak_wifi (few) | 10 | 80.0% (49.0% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 80.0% (49.0% to 100.0%) | 15 | 6.7% (0.0% to 29.8%) |
| big_head (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 4 | 0.0% |
| no_caffeine (few) | 6 | 83.3% | 5 | 60.0% | 80.0% | 8 | 0.0% |
| narrow_stairs (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 12 | 25.0% (0.0% to 54.5%) |
| old_tv (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 13 | 0.0% (0.0% to 22.8%) |
| latex_allergy (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 5 | 40.0% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 12 | 16.7% (0.0% to 44.8%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 12 | 0.0% (0.0% to 24.2%) |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 12,681 | 240 | 0.939 (0.922 to 0.954) | 57.9% (51.0% to 64.6%) | 1.1% (0.9% to 1.3%) |
| twins | 2,338 | 1,169 | 0.925 (0.915 to 0.935) | 72.2% (69.4% to 74.7%) | 3.2% (2.2% to 4.4%) |

### What the photos add

Everyday orders with a photo in view, 5,159: ranking score 0.766 (0.751 to 0.781) with photos, 0.776 (0.763 to 0.790) without, difference -0.010 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 886 | 86.8% (84.4% to 88.9%) | 86.8% (84.4% to 88.9%) | +0.0 (-0.7 to +0.7) |
| told by photo only | 238 | 75.6% (69.8% to 81.1%) | 57.1% (50.8% to 63.4%) | +18.5 (+13.0 to +23.8) |
| told in words and by photo | 45 | 93.3% (82.1% to 100.0%) | 95.6% (85.2% to 100.0%) | -2.2 (-12.6 to +7.4) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 327 | 243 | +0.03 (-0.06 to +0.12) | -0.02 (-0.10 to +0.05) | -0.06 (-0.13 to +0.01) |
| twins, over or somebody else's, against all others | 327 | 842 | -0.07 (-0.14 to -0.00) | -0.09 (-0.14 to -0.03) | -0.12 (-0.18 to -0.06) |
| twins, over | 161 | 243 | -0.01 (-0.10 to +0.10) | +0.00 (-0.08 to +0.08) | -0.06 (-0.14 to +0.02) |
| twins, somebody else's | 166 | 243 | +0.07 (-0.04 to +0.17) | -0.05 (-0.13 to +0.04) | -0.06 (-0.14 to +0.03) |
| twins, no problem with this product | 599 | 243 | +0.14 (+0.06 to +0.23) | +0.09 (+0.02 to +0.16) | +0.08 (+0.02 to +0.16) |
| everyday, any | 1040 | 11070 | +0.08 (+0.04 to +0.13) | +0.04 (-0.00 to +0.08) | +0.04 (+0.00 to +0.08) |
| everyday, over | 45 | 11070 | +0.05 (-0.13 to +0.25) | +0.17 (+0.05 to +0.29) | +0.13 (+0.03 to +0.24) |
| everyday, no problem with this product | 999 | 11070 | +0.09 (+0.04 to +0.14) | +0.03 (-0.01 to +0.07) | +0.04 (+0.00 to +0.08) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 15,700 | 0 | 0 | 109,334,581 | 5,314 | 41,527 | 0.62 |
| test | tables | 15,705 | 0 | 0 | 65,434,443 | 3,309 | 25,240 | 0.48 |
| test | no_photos | 6,086 | 0 | 0 | 55,505,832 | 7,829 | 39,887 | 0.57 |
| past | messy | 8,048 | 0 | 0 | 34,244,408 | 3,211 | 29,529 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KCQYCGYKP3R | Hungarian Goose Down Comforter, Queen | 25% | 36% | 45% | 34% | 63% | yes |
| Twins: told by photo only | K7PGAV6M8M9 | Women's Tall Maxi Dress | 21% | 15% | 29% | 16% | 37% | no |
| Twins: told something that is no problem with this product | KTZ62HMMZG2 | Down Alternative Comforter, King | 13% | 15% | 19% | 15% | 6% | no |
| Twins: told only old news or somebody else's problem | KVZ8CN753S6 | Upholstered Platform Bed Frame, Queen | 12% | 11% | 15% | 11% | 7% | no |
| Twins: told nothing on the subject | KQTN2Q2F4B7 | Women's Running Shoes, Narrow Width | 25% | 23% | 15% | 22% | 6% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 13% | 53% | yes |
| Everyday: runs into something a photo showed | KSH3J3NEF6Y | Women's V-Neck Pullover Sweater | 33% | 39% | 43% | 37% | 69% | no |
| Everyday: runs into something never told | KC98FEVAWWE | Men's Waxed Cotton Field Jacket | 35% | 30% | 25% | 29% | 49% | yes |
| Everyday: a false lead | KZQMV6XTAYY | Women's Half-Zip Fleece Pullover | 24% | 19% | 13% | 18% | 24% | no |
| Everyday: runs into nothing and came back | KERW9944KVM | Plastic Food Container Set, 40 Pieces | 17% | 21% | 20% | 20% | 14% | yes |
| Everyday: runs into nothing and was kept | KQWHWDV9XX3 | Eau de Parfum, Jasmine and Amber, 1.7 oz | 6% | 5% | 11% | 5% | 3% | no |
| All test orders: the customer told a fact while being denied a return | K54D94FAGZ4 | Women's Tall Bootcut Jeans | 31% | 32% | 28% | 30% | 19% | yes |
