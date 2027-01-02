# Report: live-test

> **PROVISIONAL: 15,220 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 7,791 of 9,410 past orders.**

Made 2027-01-02 03:27 UTC from 15,220 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.088 to -0.075), n = 12,960 of 4,253 customers<br>What M1 can show is limited: 255 of these orders (2.0% (1.7% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.011 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.088 to -0.075), n = 12,960 of 4,253 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to -0.000), n = 12,960 of 4,253 customers<br>With doubt about the formula's weights: -0.001 (-0.003 to +0.002). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.028 to -0.019), n = 12,960 of 4,253 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.4% (82.9% to 87.7%), n = 897<br>Google minus GBM, hard twins: right twins +7.8 (+4.8 to +10.9) points, n = 897<br>Hard pairs whose other customer told of something harmless here, 579: Google 83.4% (80.1% to 86.5%), GBM 75.1% (71.5% to 78.6%).<br>Hard pairs whose other customer told of something over, and said so, 156: Google 90.4% (84.7% to 94.9%), GBM 82.0% (75.3% to 87.8%).<br>Of these, an agent answered that it does not stand in the way, 79: Google 88.6% (79.8% to 94.9%), GBM 74.7% (64.1% to 83.5%).<br>Of these, an agent did not answer that it does not stand in the way, 77: Google 92.2% (84.0% to 97.4%), GBM 89.6% (80.8% to 96.1%).<br>Hard pairs whose other customer told of somebody else's problem, 162: Google 87.6% (81.7% to 92.0%), GBM 82.1% (75.5% to 87.6%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.1 to 3.7) points, n = 12,960 of 4,253 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.1 to +3.7) points, n = 12,960 of 4,253 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 76.2% (68.8% to 82.8%), n = 151<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 58.9% (51.0% to 66.9%), n = 151<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.2 (+10.6 to +23.8) points, n = 151<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 151 pairs: 76.2% (68.8% to 82.8%) with photos, 58.9% (51.0% to 66.9%) without. The photos move Google from the wrong customer to the right one in 28 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 106 pairs remain without the 45 in which a customer's words describe another view than the picture: 76.4% (67.5% to 84.0%) with photos, 57.6% (48.0% to 67.0%) without. The photos move Google from the wrong customer to the right one in 21 pairs and from the right one to the wrong one in 1.<br>All 164 hard pairs told by photo only: 76.8% (69.8% to 82.9%) with photos, 59.2% (51.5% to 66.5%) without. The photos move Google from the wrong customer to the right one in 31 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.0% (46.3% to 61.4%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.019 (-0.069 to 0.109), n = 233 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 12,960 of 4,253 customers<br>The gain is too small to matter. |

## Everyday orders: 12,960, of 4,253 customers

Orders of one customer are alike, so they tell as much as 6,964 independent orders would about the true odds, and as 11,258 about what came back.

13.9% (13.3% to 14.6%) came back. Saying that of every order would give a log loss of 0.404 (0.392 to 0.415).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.822 to 0.837) | 0.744 (0.732 to 0.756) | 0.356 (0.345 to 0.367) | 0.4 (0.2 to 0.6) | +0.4 (+0.1 to +0.6) |
| GBM | 0.838 (0.831 to 0.845) | 0.749 (0.737 to 0.761) | 0.354 (0.343 to 0.365) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google | 0.757 (0.747 to 0.766) | 0.724 (0.711 to 0.736) | 0.374 (0.363 to 0.384) | 3.4 (3.1 to 3.7) | +3.4 (+3.1 to +3.7) |
| GBM + Google | 0.837 (0.830 to 0.844) | 0.749 (0.737 to 0.761) | 0.354 (0.343 to 0.365) | 0.5 (0.3 to 0.7) | -0.0 (-0.2 to +0.2) |
| GBM, same formula without Google | 0.838 (0.831 to 0.845) | 0.749 (0.737 to 0.761) | 0.354 (0.343 to 0.365) | 0.4 (0.3 to 0.6) | -0.0 (-0.3 to +0.2) |
| GBM, tables only | 0.838 (0.831 to 0.845) | 0.748 (0.736 to 0.760) | 0.355 (0.344 to 0.366) | 0.4 (0.3 to 0.7) | +0.3 (+0.1 to +0.6) |
| GBM told the facts by hand | 0.840 (0.833 to 0.847) | 0.752 (0.740 to 0.764) | 0.352 (0.341 to 0.363) | 0.4 (0.3 to 0.7) | +0.2 (+0.0 to +0.5) |
| Google, tables only | 0.781 (0.772 to 0.789) | 0.727 (0.714 to 0.739) | 0.365 (0.354 to 0.376) | 1.2 (1.0 to 1.5) | +1.1 (+0.9 to +1.4) |
| Average of GBM and Google | 0.814 (0.806 to 0.822) | 0.741 (0.729 to 0.754) | 0.359 (0.348 to 0.369) | 1.8 (1.6 to 2.1) | +1.8 (+1.6 to +2.1) |
| The product's past return rate | 0.767 (0.758 to 0.776) | 0.721 (0.708 to 0.733) | 0.366 (0.355 to 0.377) | 0.3 (0.2 to 0.6) | +0.1 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.798 to 0.821) | 0.314 (0.303 to 0.325) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.011 to -0.006) | -0.005 (-0.007 to -0.003) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.072 (+0.066 to +0.079) | +0.021 (+0.014 to +0.026) | -0.018 (-0.021 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.010 to -0.005) | -0.005 (-0.008 to -0.003) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.081 (+0.075 to +0.088) | +0.025 (+0.020 to +0.031) | -0.020 (-0.023 to -0.016) |
| GBM minus GBM + Google | +0.001 (+0.000 to +0.002) | -0.000 (-0.001 to +0.001) | -0.000 (-0.000 to +0.000) |
| Google minus GBM + Google | -0.080 (-0.086 to -0.074) | -0.026 (-0.031 to -0.020) | +0.020 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (15.2% to 16.5%) | 28.1% (27.3% to 28.9%) | 46.5% (45.6% to 47.3%) |
| GBM | 16.5% (15.8% to 17.2%) | 28.7% (27.9% to 29.4%) | 47.3% (46.4% to 48.1%) |
| Google | 14.4% (13.7% to 15.0%) | 25.9% (25.1% to 26.8%) | 43.8% (42.9% to 44.7%) |
| GBM + Google | 16.5% (15.9% to 17.2%) | 28.7% (27.9% to 29.5%) | 47.3% (46.5% to 48.2%) |
| GBM, same formula without Google | 16.5% (15.8% to 17.2%) | 28.7% (27.9% to 29.4%) | 47.3% (46.4% to 48.1%) |
| GBM, tables only | 16.1% (15.4% to 16.8%) | 28.3% (27.6% to 29.1%) | 46.8% (45.9% to 47.6%) |
| GBM told the facts by hand | 17.0% (16.3% to 17.6%) | 29.0% (28.2% to 29.7%) | 47.5% (46.6% to 48.4%) |
| Google, tables only | 14.9% (14.3% to 15.5%) | 26.5% (25.6% to 27.2%) | 44.3% (43.4% to 45.2%) |
| Average of GBM and Google | 16.0% (15.3% to 16.6%) | 27.8% (27.0% to 28.6%) | 46.2% (45.3% to 47.0%) |
| The product's past return rate | 13.0% (12.4% to 13.6%) | 24.1% (23.4% to 24.9%) | 42.8% (41.9% to 43.7%) |
| True odds (the ceiling) | 25.0% (24.5% to 25.4%) | 38.9% (38.3% to 39.5%) | 56.5% (55.8% to 57.1%) |

## Twin orders: 2,260, of 2,260 customers

25.5% (23.9% to 27.4%) came back. Saying that of every order would give a log loss of 0.568 (0.551 to 0.588).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.531 (0.506 to 0.557) | 0.643 (0.620 to 0.667) | 0.577 (0.548 to 0.609) | 8.7 (8.3 to 9.2) | -8.6 (-9.0 to -8.2) |
| GBM | 0.666 (0.646 to 0.686) | 0.683 (0.659 to 0.707) | 0.545 (0.518 to 0.573) | 6.9 (6.4 to 7.3) | -6.9 (-7.3 to -6.4) |
| Google | 0.655 (0.633 to 0.675) | 0.666 (0.643 to 0.690) | 0.606 (0.582 to 0.630) | 8.8 (8.2 to 9.7) | +8.4 (+7.5 to +9.3) |
| GBM + Google | 0.710 (0.691 to 0.728) | 0.696 (0.672 to 0.719) | 0.534 (0.509 to 0.561) | 6.1 (5.6 to 6.5) | -6.1 (-6.5 to -5.6) |
| GBM, same formula without Google | 0.666 (0.646 to 0.686) | 0.683 (0.659 to 0.707) | 0.547 (0.520 to 0.575) | 7.2 (6.8 to 7.7) | -7.2 (-7.7 to -6.8) |
| GBM, tables only | 0.536 (0.511 to 0.561) | 0.640 (0.616 to 0.664) | 0.580 (0.551 to 0.612) | 8.9 (8.5 to 9.4) | -8.9 (-9.3 to -8.5) |
| GBM told the facts by hand | 0.793 (0.778 to 0.807) | 0.723 (0.699 to 0.747) | 0.507 (0.486 to 0.531) | 1.8 (1.3 to 2.2) | -1.7 (-2.1 to -1.2) |
| Google, tables only | 0.518 (0.490 to 0.545) | 0.633 (0.608 to 0.656) | 0.580 (0.552 to 0.611) | 7.6 (7.1 to 8.2) | -6.9 (-7.4 to -6.4) |
| Average of GBM and Google | 0.706 (0.687 to 0.724) | 0.685 (0.663 to 0.709) | 0.529 (0.508 to 0.551) | 2.9 (2.4 to 3.5) | +0.8 (+0.2 to +1.4) |
| The product's past return rate | 0.486 (0.460 to 0.511) | 0.625 (0.601 to 0.648) | 0.585 (0.557 to 0.618) | 9.1 (8.6 to 9.6) | -9.1 (-9.6 to -8.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.782 (0.759 to 0.803) | 0.468 (0.446 to 0.492) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.135 (-0.148 to -0.122) | -0.039 (-0.051 to -0.029) | +0.032 (+0.026 to +0.039) |
| Regression minus Google | -0.124 (-0.151 to -0.097) | -0.023 (-0.049 to +0.001) | -0.029 (-0.058 to +0.001) |
| Regression minus GBM + Google | -0.179 (-0.193 to -0.164) | -0.052 (-0.066 to -0.040) | +0.043 (+0.035 to +0.051) |
| GBM minus Google | +0.011 (-0.013 to +0.035) | +0.016 (-0.005 to +0.036) | -0.061 (-0.087 to -0.034) |
| GBM minus GBM + Google | -0.044 (-0.048 to -0.039) | -0.013 (-0.017 to -0.009) | +0.011 (+0.008 to +0.014) |
| Google minus GBM + Google | -0.054 (-0.075 to -0.034) | -0.029 (-0.047 to -0.011) | +0.072 (+0.048 to +0.096) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.5% (8.0% to 9.6%) | 17.4% (16.3% to 18.3%) | 31.2% (30.0% to 32.4%) |
| GBM | 10.1% (9.4% to 10.9%) | 19.6% (18.6% to 20.6%) | 35.8% (34.4% to 36.8%) |
| Google | 8.5% (7.7% to 9.1%) | 17.2% (16.2% to 18.1%) | 32.0% (30.9% to 33.2%) |
| GBM + Google | 10.6% (10.0% to 11.4%) | 20.1% (19.1% to 21.0%) | 36.7% (35.5% to 37.8%) |
| GBM, same formula without Google | 10.1% (9.4% to 10.9%) | 19.6% (18.6% to 20.6%) | 35.8% (34.4% to 36.8%) |
| GBM, tables only | 8.7% (8.0% to 9.5%) | 16.9% (15.9% to 18.0%) | 31.6% (30.4% to 32.9%) |
| GBM told the facts by hand | 11.9% (11.3% to 12.4%) | 22.6% (21.8% to 23.4%) | 39.7% (38.7% to 40.8%) |
| Google, tables only | 8.4% (7.7% to 9.3%) | 16.8% (15.8% to 17.9%) | 31.6% (30.4% to 32.9%) |
| Average of GBM and Google | 11.0% (10.3% to 11.7%) | 19.6% (18.7% to 20.6%) | 34.2% (33.1% to 35.4%) |
| The product's past return rate | 8.7% (8.1% to 9.1%) | 16.6% (15.9% to 17.3%) | 30.1% (29.1% to 31.1%) |
| True odds (the ceiling) | 14.6% (14.2% to 15.0%) | 26.5% (25.9% to 27.1%) | 46.1% (45.3% to 46.8%) |

## Twins: 1,130 pairs, 897 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 897 | All pairs, 1,130 | The other customer told something that is no problem with this product, 579 | The other customer told only of something that is over, and said so, 156 | The other customer told only of somebody else's problem, 162 | The other customer told nothing on the subject, 233 |
|---|---|---|---|---|---|---|
| Regression | 52.5% (49.2% to 55.9%) | 50.2% (47.3% to 53.1%) | 50.4% (46.1% to 54.5%) | 54.5% (46.7% to 62.2%) | 58.0% (50.3% to 65.4%) | 41.2% (34.8% to 47.6%) |
| GBM | 77.6% (74.8% to 80.3%) | 74.2% (71.6% to 76.7%) | 75.1% (71.5% to 78.6%) | 82.0% (75.3% to 87.8%) | 82.1% (75.5% to 87.6%) | 61.4% (54.9% to 67.8%) |
| Google | 85.4% (82.9% to 87.7%) | 85.4% (83.2% to 87.4%) | 83.4% (80.0% to 86.4%) | 90.4% (84.7% to 94.9%) | 87.6% (81.7% to 92.0%) | 85.4% (80.3% to 90.1%) |
| GBM + Google | 85.4% (82.9% to 87.6%) | 83.6% (81.4% to 85.7%) | 83.4% (80.2% to 86.4%) | 87.8% (81.8% to 92.3%) | 90.1% (84.6% to 94.4%) | 76.8% (71.0% to 82.4%) |
| GBM, same formula without Google | 77.6% (74.8% to 80.3%) | 74.2% (71.6% to 76.7%) | 75.1% (71.5% to 78.6%) | 82.0% (75.3% to 87.8%) | 82.1% (75.5% to 87.6%) | 61.4% (54.9% to 67.8%) |
| GBM, tables only | 52.9% (49.7% to 56.3%) | 50.0% (47.1% to 52.9%) | 49.6% (45.4% to 53.9%) | 57.7% (49.9% to 65.2%) | 60.5% (52.5% to 68.5%) | 38.6% (32.6% to 45.0%) |
| GBM told the facts by hand | 93.8% (92.0% to 95.3%) | 93.9% (92.3% to 95.3%) | 96.7% (94.9% to 98.1%) | 78.2% (71.1% to 84.0%) | 98.2% (94.7% to 100.0%) | 94.4% (90.7% to 97.0%) |
| Google, tables only | 53.4% (50.1% to 56.6%) | 51.4% (48.5% to 54.3%) | 49.6% (45.1% to 53.6%) | 62.2% (54.4% to 69.4%) | 58.6% (50.6% to 66.0%) | 43.8% (37.3% to 50.2%) |
| Average of GBM and Google | 87.6% (85.3% to 89.7%) | 86.8% (84.7% to 88.8%) | 85.8% (82.7% to 88.4%) | 91.0% (85.5% to 95.5%) | 90.7% (85.3% to 95.1%) | 83.7% (78.4% to 88.4%) |
| The product's past return rate | 50.0% (46.7% to 53.3%) | 50.0% (47.1% to 52.9%) | 50.0% (45.9% to 54.1%) | 50.0% (42.2% to 57.8%) | 50.0% (42.4% to 57.6%) | 50.0% (43.6% to 56.4%) |
| True odds (the ceiling) | 98.1% (97.0% to 98.9%) | 98.2% (97.3% to 98.9%) | 98.5% (97.1% to 99.3%) | 99.4% (96.5% to 100.0%) | 95.7% (91.3% to 98.8%) | 98.7% (96.3% to 100.0%) |
| Google, no photos | 82.0% (79.4% to 84.6%) | 81.4% (79.0% to 83.6%) | 79.5% (76.0% to 82.7%) | 89.1% (83.2% to 93.6%) | 84.6% (78.2% to 90.1%) | 79.0% (73.3% to 84.1%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.9% to 53.4%) | 50.1% (47.2% to 53.0%) |
| More returns refused | 49.9% (46.7% to 53.2%) | 50.0% (47.1% to 52.9%) |
| More text by the customer | 50.1% (46.8% to 53.5%) | 50.0% (47.0% to 53.0%) |
| More conversations | 49.4% (46.2% to 52.7%) | 49.3% (46.4% to 52.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 255 | 0.69 (0.60 to 0.76) | 0.71 (0.63 to 0.78) | 0.34 (0.21 to 0.45) | 0.73 (0.64 to 0.79) |
| Runs into something told in words only | 206 | 0.69 (0.59 to 0.78) | 0.70 (0.60 to 0.79) | 0.30 (0.16 to 0.43) | 0.71 (0.61 to 0.80) |
| Runs into something told by photo only (few) | 10 | 0.64 | 0.72 | 0.14 | 0.65 |
| Runs into something told in words and by photo | 39 | 0.65 (0.42 to 0.82) | 0.72 (0.52 to 0.86) | 0.54 (0.28 to 0.70) | 0.73 (0.53 to 0.86) |
| Runs into something never told | 325 | 0.76 (0.70 to 0.81) | 0.76 (0.70 to 0.81) | 0.69 (0.61 to 0.75) | 0.76 (0.69 to 0.81) |
| Runs into nothing | 12,380 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 1,075 | 0.85 (0.83 to 0.87) | 0.85 (0.83 to 0.88) | 0.73 (0.69 to 0.76) | 0.85 (0.83 to 0.87) |
| Last contact by email | 4,598 | 0.83 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 3,203 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by phone | 5,159 | 0.84 (0.83 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| 1 conversation | 2,224 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 3,469 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,751 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 3,516 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.88) | 0.77 (0.76 to 0.79) | 0.87 (0.86 to 0.88) |
| Was denied a return before | 2,606 | 0.84 (0.82 to 0.85) | 0.84 (0.82 to 0.86) | 0.74 (0.72 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return | 55 | 0.66 (0.45 to 0.80) | 0.76 (0.59 to 0.87) | 0.60 (0.35 to 0.74) | 0.77 (0.61 to 0.88) |
| Never denied a return | 10,354 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.84) |
| Had an approved return that was never sent | 2,661 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 23 | 0.73 (0.30 to 0.92) | 0.82 (0.49 to 0.95) | 0.84 (0.56 to 0.96) | 0.83 (0.51 to 0.96) |
| No approved return left unsent | 10,299 | 0.83 (0.82 to 0.84) | 0.83 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 1,654 | 0.77 (0.74 to 0.79) | 0.77 (0.74 to 0.80) | 0.72 (0.69 to 0.75) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 11,306 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 797 | 0.69 (0.64 to 0.73) | 0.72 (0.67 to 0.75) | 0.60 (0.55 to 0.65) | 0.71 (0.67 to 0.75) |
| On sale for 3 months or more | 12,163 | 0.84 (0.83 to 0.84) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 7,963 | 0.82 (0.81 to 0.83) | 0.83 (0.81 to 0.84) | 0.75 (0.74 to 0.77) | 0.82 (0.81 to 0.83) |
| At least one photo | 4,997 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.77 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 1,047 | 74.7% (71.8% to 77.3%) | 858 | 87.3% (84.9% to 89.4%) | 81.1% (78.3% to 83.6%) |
| told by photo only | 238 | 45.0% (38.7% to 51.3%) | 229 | 76.4% (70.5% to 81.7%) | 47.2% (40.6% to 53.6%) |
| told in words and by photo | 81 | 81.5% (71.7% to 89.7%) | 43 | 95.3% (84.5% to 100.0%) | 81.4% (67.4% to 93.0%) |
| never told | 317 | 1.6% (0.3% to 3.6%) | 0 | - | - |
| told less than 3 months ago | 98 | 66.3% (56.5% to 74.9%) | 53 | 90.6% (79.8% to 98.1%) | 75.5% (62.4% to 86.8%) |
| told 3 to 12 months ago | 307 | 71.7% (65.9% to 77.1%) | 251 | 88.8% (84.4% to 92.4%) | 73.7% (67.7% to 78.9%) |
| told 1 to 2 years ago | 296 | 69.3% (63.8% to 74.2%) | 249 | 84.3% (79.3% to 88.8%) | 77.9% (72.4% to 82.7%) |
| told more than 2 years ago | 665 | 69.9% (66.3% to 73.4%) | 577 | 83.9% (80.7% to 87.0%) | 72.8% (69.0% to 76.4%) |
| told by email | 554 | 67.9% (63.7% to 71.9%) | 468 | 85.0% (81.5% to 88.2%) | 70.7% (66.5% to 74.8%) |
| told by chat | 368 | 66.6% (61.4% to 71.7%) | 299 | 84.0% (79.4% to 87.7%) | 71.6% (66.2% to 76.4%) |
| told by phone | 444 | 75.2% (70.9% to 79.5%) | 363 | 87.1% (83.2% to 90.6%) | 81.0% (76.6% to 84.9%) |
| told no fact while being denied a return | 1,298 | 69.7% (67.0% to 72.4%) | 1,074 | 85.7% (83.3% to 87.7%) | 74.1% (71.4% to 76.8%) |
| told a fact while being denied a return | 68 | 75.0% (63.5% to 84.3%) | 56 | 80.4% (68.2% to 91.1%) | 76.8% (64.2% to 87.5%) |
| told no fact about a return approved but never sent | 1,344 | 70.0% (67.3% to 72.5%) | 1,114 | 85.8% (83.6% to 87.8%) | 74.2% (71.5% to 76.7%) |
| told a fact about a return approved but never sent (few) | 22 | 63.6% (42.4% to 82.6%) | 16 | 56.2% (31.2% to 81.2%) | 81.2% (57.0% to 100.0%) |
| 1 conversation | 216 | 76.4% (70.2% to 81.9%) | 195 | 89.2% (84.1% to 93.3%) | 81.0% (74.9% to 86.7%) |
| 2 or 3 conversations | 440 | 72.0% (67.6% to 76.4%) | 394 | 83.2% (79.2% to 86.8%) | 73.1% (68.5% to 77.4%) |
| 4 to 7 conversations | 429 | 67.8% (63.2% to 72.8%) | 355 | 86.2% (82.2% to 89.6%) | 75.8% (71.1% to 80.0%) |
| 8 or more conversations | 281 | 64.8% (58.3% to 70.5%) | 186 | 84.4% (78.5% to 89.2%) | 66.7% (59.6% to 73.1%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 109 | 8.3% (2.8% to 15.0%) | 56 | 64.3% (51.2% to 76.8%) | 83.9% (72.2% to 92.9%) | 211 | 0.9% (0.0% to 5.2%) |
| tall | 87 | 63.2% (52.2% to 73.6%) | 53 | 81.1% (68.6% to 90.6%) | 73.6% (60.4% to 84.9%) | 71 | 2.8% (0.0% to 9.7%) |
| petite | 84 | 64.3% (53.5% to 74.4%) | 61 | 83.6% (72.4% to 91.8%) | 65.6% (53.0% to 77.0%) | 121 | 7.4% (3.2% to 13.6%) |
| iphone_home | 72 | 80.6% (70.0% to 88.9%) | 63 | 88.9% (78.8% to 95.2%) | 96.8% (89.1% to 100.0%) | 117 | 0.9% (0.0% to 4.7%) |
| android_home | 66 | 86.4% (76.1% to 93.9%) | 60 | 91.7% (81.9% to 98.3%) | 96.7% (88.6% to 100.0%) | 77 | 0.0% (0.0% to 4.9%) |
| hates_assembly | 64 | 51.6% (39.1% to 64.1%) | 62 | 72.6% (60.4% to 82.3%) | 66.1% (53.2% to 77.4%) | 25 | 0.0% (0.0% to 13.3%) |
| hates_synthetics | 60 | 76.7% (64.6% to 86.7%) | 50 | 90.0% (78.6% to 98.0%) | 84.0% (71.5% to 94.0%) | 147 | 3.4% (0.7% to 7.7%) |
| wool_itch | 53 | 94.3% (84.6% to 100.0%) | 38 | 94.7% (82.7% to 100.0%) | 55.3% (39.5% to 71.0%) | 107 | 1.9% (0.0% to 6.6%) |
| no_apps | 52 | 92.3% (81.8% to 98.1%) | 52 | 96.2% (87.0% to 100.0%) | 96.2% (87.0% to 100.0%) | 39 | 2.6% (0.0% to 13.2%) |
| wide_feet | 52 | 100.0% (92.7% to 100.0%) | 39 | 92.3% (79.7% to 100.0%) | 61.5% (45.9% to 76.9%) | 57 | 10.5% (3.5% to 21.1%) |
| partner_vetoes | 45 | 20.0% (8.9% to 34.2%) | 31 | 90.3% (75.1% to 100.0%) | 80.7% (63.7% to 93.5%) | 91 | 0.0% (0.0% to 4.8%) |
| tiny_counter | 45 | 62.2% (47.6% to 75.6%) | 43 | 76.7% (62.3% to 88.4%) | 65.1% (50.2% to 79.1%) | 52 | 1.9% (0.0% to 10.1%) |
| vegan | 38 | 94.7% (82.7% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 66 | 6.1% (1.5% to 14.6%) |
| helps_parent | 37 | 8.1% (0.0% to 21.3%) | 35 | 60.0% (42.9% to 77.1%) | 54.3% (37.1% to 71.4%) | 66 | 1.5% (0.0% to 8.1%) |
| between_sizes | 36 | 63.9% (47.2% to 77.8%) | 32 | 71.9% (54.6% to 87.5%) | 71.9% (54.6% to 87.5%) | 107 | 12.2% (5.7% to 20.8%) |
| induction_hob | 36 | 100.0% (90.4% to 100.0%) | 34 | 100.0% (89.8% to 100.0%) | 61.8% (44.1% to 76.5%) | 47 | 2.1% (0.0% to 11.1%) |
| sleeps_hot | 34 | 97.1% (85.1% to 100.0%) | 32 | 93.8% (79.8% to 100.0%) | 78.1% (61.3% to 90.6%) | 23 | 8.7% (0.0% to 26.8%) |
| no_drilling | 33 | 100.0% (89.6% to 100.0%) | 31 | 96.8% (83.8% to 100.0%) | 77.4% (60.2% to 90.3%) | 45 | 0.0% (0.0% to 7.9%) |
| small_hands | 32 | 75.0% (57.9% to 87.5%) | 31 | 87.1% (71.2% to 96.8%) | 61.3% (43.8% to 77.4%) | 12 | 0.0% (0.0% to 24.2%) |
| low_sugar | 31 | 90.3% (75.1% to 100.0%) | 25 | 100.0% (86.7% to 100.0%) | 72.0% (52.4% to 92.0%) | 31 | 0.0% (0.0% to 12.9%) |
| fragrance_sensitive (few) | 26 | 96.2% (81.1% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 66.7% (42.9% to 85.7%) | 30 | 0.0% (0.0% to 12.9%) |
| big_dog (few) | 24 | 91.7% (74.1% to 100.0%) | 20 | 80.0% (58.4% to 95.0%) | 65.0% (43.3% to 85.0%) | 25 | 0.0% (0.0% to 14.9%) |
| no_outdoor_space (few) | 23 | 100.0% (85.7% to 100.0%) | 19 | 94.7% (75.4% to 100.0%) | 84.2% (62.4% to 100.0%) | 32 | 0.0% (0.0% to 10.7%) |
| no_plastic_food (few) | 23 | 100.0% (85.7% to 100.0%) | 22 | 90.9% (72.2% to 100.0%) | 90.9% (72.2% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| back_injury (few) | 22 | 90.9% (72.2% to 100.0%) | 21 | 85.7% (65.4% to 100.0%) | 47.6% (28.3% to 67.6%) | 32 | 9.4% (0.0% to 24.3%) |
| heavy_chewer (few) | 21 | 76.2% (54.9% to 90.5%) | 21 | 90.5% (71.1% to 100.0%) | 61.9% (38.1% to 81.0%) | 24 | 4.2% (0.0% to 20.2%) |
| picky_cat (few) | 21 | 47.6% (28.3% to 67.6%) | 20 | 80.0% (58.4% to 95.0%) | 85.0% (64.0% to 100.0%) | 18 | 11.1% (0.0% to 33.5%) |
| nickel_allergy (few) | 19 | 94.7% (75.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 58.8% (35.3% to 82.3%) | 15 | 0.0% (0.0% to 20.4%) |
| low_vision (few) | 17 | 76.5% (52.7% to 94.1%) | 16 | 81.2% (56.2% to 100.0%) | 62.5% (37.5% to 87.5%) | 22 | 0.0% (0.0% to 15.5%) |
| narrow_feet (few) | 16 | 81.2% (56.2% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (26.7% to 80.0%) | 30 | 3.3% (0.0% to 16.7%) |
| old_wiring (few) | 15 | 46.7% (20.0% to 73.3%) | 15 | 80.0% (54.8% to 100.0%) | 66.7% (40.0% to 93.3%) | 21 | 19.1% (4.8% to 40.0%) |
| one_event (few) | 15 | 13.3% (0.0% to 37.9%) | 15 | 80.0% (54.8% to 100.0%) | 40.0% (13.3% to 66.7%) | 33 | 3.0% (0.0% to 15.4%) |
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
| everyday | 12,300 | 236 | 0.939 (0.923 to 0.955) | 57.6% (50.7% to 64.6%) | 1.1% (0.9% to 1.3%) |
| twins | 2,260 | 1,130 | 0.927 (0.917 to 0.938) | 72.5% (69.8% to 75.0%) | 3.0% (2.0% to 4.2%) |

### What the photos add

Everyday orders with a photo in view, 4,996: ranking score 0.766 (0.751 to 0.780) with photos, 0.777 (0.762 to 0.790) without, difference -0.011 (-0.015 to -0.007).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 858 | 87.3% (84.9% to 89.4%) | 87.2% (84.8% to 89.3%) | +0.1 (-0.6 to +0.8) |
| told by photo only | 229 | 76.4% (70.5% to 81.7%) | 57.2% (50.7% to 63.4%) | +19.2 (+13.5 to +24.9) |
| told in words and by photo | 43 | 95.3% (84.5% to 100.0%) | 95.3% (84.5% to 100.0%) | +0.0 (-9.7 to +9.7) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 318 | 233 | +0.02 (-0.08 to +0.11) | -0.03 (-0.10 to +0.05) | -0.07 (-0.14 to +0.01) |
| twins, over or somebody else's, against all others | 318 | 812 | -0.07 (-0.14 to -0.00) | -0.09 (-0.15 to -0.03) | -0.12 (-0.18 to -0.07) |
| twins, over | 156 | 233 | -0.02 (-0.12 to +0.08) | -0.01 (-0.09 to +0.07) | -0.08 (-0.16 to +0.00) |
| twins, somebody else's | 162 | 233 | +0.06 (-0.05 to +0.17) | -0.05 (-0.14 to +0.04) | -0.06 (-0.15 to +0.04) |
| twins, no problem with this product | 579 | 233 | +0.12 (+0.05 to +0.22) | +0.08 (+0.01 to +0.15) | +0.07 (+0.00 to +0.15) |
| everyday, any | 1002 | 10745 | +0.09 (+0.04 to +0.14) | +0.03 (-0.00 to +0.07) | +0.04 (+0.00 to +0.08) |
| everyday, over | 43 | 10745 | +0.07 (-0.11 to +0.26) | +0.17 (+0.05 to +0.30) | +0.14 (+0.03 to +0.25) |
| everyday, no problem with this product | 963 | 10745 | +0.09 (+0.04 to +0.14) | +0.03 (-0.01 to +0.07) | +0.04 (-0.00 to +0.07) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 15,221 | 0 | 0 | 105,794,724 | 5,312 | 41,527 | 0.62 |
| test | tables | 15,222 | 0 | 0 | 63,310,059 | 3,307 | 25,240 | 0.48 |
| test | no_photos | 5,883 | 0 | 0 | 53,581,522 | 7,828 | 39,887 | 0.57 |
| past | messy | 7,791 | 0 | 0 | 33,106,199 | 3,196 | 29,529 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KQ8AB7443BE | Indoor Herb Garden Kit with Grow Light | 24% | 21% | 46% | 24% | 46% | yes |
| Twins: told by photo only | KR8TXAH68KY | Hoodie, Boxy Fit, Heavy Fleece | 21% | 19% | 30% | 20% | 47% | yes |
| Twins: told something that is no problem with this product | KZ7YNYTBA8A | Women's Suede Ankle Boots, Side Zip | 27% | 25% | 19% | 25% | 11% | no |
| Twins: told only old news or somebody else's problem | KSZPGJ23BCE | GPS Multisport Watch 2, Heart Rate, 16 Day Battery | 19% | 14% | 15% | 14% | 9% | no |
| Twins: told nothing on the subject | KWCE5DM6BXS | Bluetooth Item Trackers for Android, 4-Pack | 13% | 11% | 15% | 11% | 6% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 13% | 53% | yes |
| Everyday: runs into something a photo showed | KSH3J3NEF6Y | Women's V-Neck Pullover Sweater | 33% | 39% | 43% | 38% | 69% | no |
| Everyday: runs into something never told | KC98FEVAWWE | Men's Waxed Cotton Field Jacket | 35% | 30% | 25% | 29% | 49% | yes |
| Everyday: a false lead | K5W7FSE6XD8 | Women's Tall Long Sleeve Tee | 24% | 19% | 13% | 18% | 10% | no |
| Everyday: runs into nothing and came back | KZN68DGH7BX | Packable Rain Jacket, Taped Seams | 23% | 24% | 20% | 24% | 69% | yes |
| Everyday: runs into nothing and was kept | K96B5HNNYNM | Fashion Watch, Rose Gold Tone | 8% | 6% | 11% | 6% | 5% | no |
| All test orders: the customer told a fact while being denied a return | K54D94FAGZ4 | Women's Tall Bootcut Jeans | 31% | 32% | 28% | 30% | 19% | yes |
