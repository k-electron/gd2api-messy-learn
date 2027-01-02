# Report: live-test

> **PROVISIONAL: 15,157 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 7,781 of 9,410 past orders.**

Made 2027-01-02 03:06 UTC from 15,157 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.088 to -0.075), n = 12,909 of 4,245 customers<br>What M1 can show is limited: 255 of these orders (2.0% (1.7% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.011 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.088 to -0.074), n = 12,909 of 4,245 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.001 to +0.000), n = 12,909 of 4,245 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.002 to +0.001). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.028 to -0.019), n = 12,909 of 4,245 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.4% (82.9% to 87.6%), n = 891<br>Google minus GBM, hard twins: right twins +7.9 (+4.7 to +11.0) points, n = 891<br>Hard pairs whose other customer told of something harmless here, 574: Google 83.5% (80.2% to 86.6%), GBM 75.1% (71.4% to 78.6%).<br>Hard pairs whose other customer told of something over, and said so, 155: Google 90.3% (84.7% to 94.8%), GBM 81.9% (75.1% to 87.7%).<br>Of these, an agent answered that it does not stand in the way, 78: Google 88.5% (79.5% to 94.9%), GBM 74.4% (63.7% to 83.3%).<br>Of these, an agent did not answer that it does not stand in the way, 77: Google 92.2% (84.0% to 97.4%), GBM 89.6% (80.8% to 96.1%).<br>Hard pairs whose other customer told of somebody else's problem, 162: Google 87.6% (81.7% to 92.0%), GBM 82.1% (75.5% to 87.6%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.1 to 3.7) points, n = 12,909 of 4,245 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.1 to +3.7) points, n = 12,909 of 4,245 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 76.2% (68.8% to 82.8%), n = 151<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 58.9% (51.0% to 66.9%), n = 151<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.2 (+10.6 to +23.8) points, n = 151<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 151 pairs: 76.2% (68.8% to 82.8%) with photos, 58.9% (51.0% to 66.9%) without. The photos move Google from the wrong customer to the right one in 28 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 106 pairs remain without the 45 in which a customer's words describe another view than the picture: 76.4% (67.5% to 84.0%) with photos, 57.6% (48.0% to 67.0%) without. The photos move Google from the wrong customer to the right one in 21 pairs and from the right one to the wrong one in 1.<br>All 164 hard pairs told by photo only: 76.8% (69.8% to 82.9%) with photos, 59.2% (51.5% to 66.5%) without. The photos move Google from the wrong customer to the right one in 31 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.0% (46.3% to 61.4%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.020 (-0.073 to 0.110), n = 233 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 12,909 of 4,245 customers<br>The gain is too small to matter. |

## Everyday orders: 12,909, of 4,245 customers

Orders of one customer are alike, so they tell as much as 6,972 independent orders would about the true odds, and as 11,242 about what came back.

13.9% (13.3% to 14.6%) came back. Saying that of every order would give a log loss of 0.404 (0.392 to 0.416).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.829 (0.821 to 0.836) | 0.743 (0.732 to 0.756) | 0.357 (0.346 to 0.368) | 0.4 (0.2 to 0.6) | +0.4 (+0.1 to +0.6) |
| GBM | 0.838 (0.831 to 0.845) | 0.748 (0.736 to 0.760) | 0.355 (0.344 to 0.366) | 0.4 (0.3 to 0.7) | +0.2 (+0.0 to +0.5) |
| Google | 0.757 (0.747 to 0.766) | 0.723 (0.711 to 0.736) | 0.374 (0.363 to 0.385) | 3.4 (3.1 to 3.7) | +3.4 (+3.1 to +3.7) |
| GBM + Google | 0.837 (0.830 to 0.845) | 0.748 (0.737 to 0.761) | 0.355 (0.344 to 0.366) | 0.4 (0.3 to 0.7) | -0.0 (-0.3 to +0.2) |
| GBM, same formula without Google | 0.838 (0.831 to 0.845) | 0.748 (0.736 to 0.760) | 0.355 (0.344 to 0.366) | 0.4 (0.3 to 0.6) | -0.0 (-0.3 to +0.2) |
| GBM, tables only | 0.838 (0.831 to 0.845) | 0.747 (0.735 to 0.759) | 0.356 (0.345 to 0.367) | 0.4 (0.3 to 0.7) | +0.3 (+0.1 to +0.6) |
| GBM told the facts by hand | 0.840 (0.832 to 0.847) | 0.751 (0.739 to 0.764) | 0.353 (0.342 to 0.364) | 0.4 (0.3 to 0.7) | +0.2 (+0.0 to +0.5) |
| Google, tables only | 0.781 (0.771 to 0.789) | 0.726 (0.714 to 0.740) | 0.365 (0.354 to 0.377) | 1.2 (1.0 to 1.5) | +1.1 (+0.9 to +1.4) |
| Average of GBM and Google | 0.814 (0.805 to 0.821) | 0.740 (0.728 to 0.753) | 0.359 (0.349 to 0.370) | 1.8 (1.6 to 2.1) | +1.8 (+1.6 to +2.1) |
| The product's past return rate | 0.767 (0.757 to 0.776) | 0.720 (0.707 to 0.732) | 0.367 (0.355 to 0.378) | 0.3 (0.2 to 0.6) | +0.2 (-0.1 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.798 to 0.821) | 0.315 (0.304 to 0.326) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.011 to -0.006) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.072 (+0.066 to +0.079) | +0.020 (+0.014 to +0.026) | -0.018 (-0.021 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.011 to -0.006) | -0.005 (-0.008 to -0.003) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.081 (+0.075 to +0.088) | +0.025 (+0.019 to +0.031) | -0.019 (-0.023 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.001) | -0.000 (-0.001 to +0.001) | +0.000 (-0.000 to +0.000) |
| Google minus GBM + Google | -0.080 (-0.086 to -0.074) | -0.025 (-0.031 to -0.020) | +0.019 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (15.2% to 16.4%) | 28.1% (27.3% to 28.8%) | 46.4% (45.5% to 47.2%) |
| GBM | 16.5% (15.8% to 17.1%) | 28.6% (27.8% to 29.4%) | 47.2% (46.4% to 48.1%) |
| Google | 14.4% (13.7% to 15.0%) | 25.9% (25.1% to 26.8%) | 43.8% (42.9% to 44.7%) |
| GBM + Google | 16.5% (15.9% to 17.2%) | 28.6% (27.9% to 29.4%) | 47.3% (46.5% to 48.2%) |
| GBM, same formula without Google | 16.5% (15.8% to 17.1%) | 28.6% (27.8% to 29.4%) | 47.2% (46.4% to 48.1%) |
| GBM, tables only | 16.1% (15.5% to 16.7%) | 28.3% (27.5% to 29.1%) | 46.7% (45.9% to 47.6%) |
| GBM told the facts by hand | 16.9% (16.3% to 17.5%) | 29.0% (28.1% to 29.7%) | 47.5% (46.6% to 48.3%) |
| Google, tables only | 14.9% (14.3% to 15.5%) | 26.5% (25.6% to 27.2%) | 44.3% (43.4% to 45.2%) |
| Average of GBM and Google | 16.0% (15.3% to 16.6%) | 27.8% (27.0% to 28.6%) | 46.1% (45.2% to 47.0%) |
| The product's past return rate | 13.0% (12.4% to 13.6%) | 24.1% (23.3% to 24.9%) | 42.8% (41.9% to 43.7%) |
| True odds (the ceiling) | 25.0% (24.5% to 25.4%) | 38.9% (38.3% to 39.5%) | 56.5% (55.8% to 57.1%) |

## Twin orders: 2,248, of 2,248 customers

25.5% (23.9% to 27.4%) came back. Saying that of every order would give a log loss of 0.568 (0.550 to 0.588).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.533 (0.506 to 0.557) | 0.642 (0.618 to 0.667) | 0.577 (0.548 to 0.608) | 8.7 (8.2 to 9.2) | -8.6 (-9.1 to -8.2) |
| GBM | 0.667 (0.645 to 0.687) | 0.682 (0.656 to 0.706) | 0.545 (0.519 to 0.575) | 6.9 (6.4 to 7.3) | -6.9 (-7.3 to -6.4) |
| Google | 0.655 (0.633 to 0.677) | 0.665 (0.640 to 0.691) | 0.607 (0.582 to 0.631) | 8.8 (8.1 to 9.6) | +8.4 (+7.5 to +9.3) |
| GBM + Google | 0.708 (0.688 to 0.727) | 0.694 (0.669 to 0.718) | 0.535 (0.510 to 0.563) | 6.2 (5.7 to 6.6) | -6.2 (-6.6 to -5.7) |
| GBM, same formula without Google | 0.667 (0.645 to 0.687) | 0.682 (0.656 to 0.706) | 0.547 (0.520 to 0.577) | 7.3 (6.8 to 7.7) | -7.3 (-7.7 to -6.8) |
| GBM, tables only | 0.538 (0.512 to 0.562) | 0.639 (0.614 to 0.663) | 0.580 (0.551 to 0.612) | 8.9 (8.5 to 9.4) | -8.9 (-9.4 to -8.5) |
| GBM told the facts by hand | 0.793 (0.777 to 0.808) | 0.723 (0.698 to 0.746) | 0.508 (0.485 to 0.532) | 1.8 (1.3 to 2.2) | -1.7 (-2.1 to -1.2) |
| Google, tables only | 0.520 (0.492 to 0.546) | 0.631 (0.606 to 0.656) | 0.581 (0.553 to 0.612) | 7.6 (7.1 to 8.2) | -6.9 (-7.4 to -6.4) |
| Average of GBM and Google | 0.706 (0.686 to 0.726) | 0.684 (0.659 to 0.710) | 0.530 (0.509 to 0.551) | 2.9 (2.4 to 3.4) | +0.8 (+0.2 to +1.4) |
| The product's past return rate | 0.487 (0.461 to 0.513) | 0.623 (0.599 to 0.647) | 0.586 (0.557 to 0.618) | 9.1 (8.6 to 9.5) | -9.1 (-9.5 to -8.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.783 (0.761 to 0.805) | 0.467 (0.444 to 0.491) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.134 (-0.147 to -0.122) | -0.039 (-0.051 to -0.029) | +0.032 (+0.026 to +0.038) |
| Regression minus Google | -0.122 (-0.149 to -0.095) | -0.023 (-0.048 to +0.003) | -0.030 (-0.059 to +0.001) |
| Regression minus GBM + Google | -0.175 (-0.190 to -0.161) | -0.052 (-0.065 to -0.039) | +0.042 (+0.034 to +0.050) |
| GBM minus Google | +0.012 (-0.012 to +0.035) | +0.016 (-0.006 to +0.040) | -0.062 (-0.087 to -0.034) |
| GBM minus GBM + Google | -0.041 (-0.046 to -0.037) | -0.012 (-0.016 to -0.008) | +0.010 (+0.007 to +0.013) |
| Google minus GBM + Google | -0.053 (-0.074 to -0.033) | -0.029 (-0.049 to -0.009) | +0.072 (+0.046 to +0.095) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.5% (8.0% to 9.7%) | 17.5% (16.4% to 18.3%) | 31.2% (30.1% to 32.5%) |
| GBM | 10.2% (9.3% to 10.9%) | 19.6% (18.6% to 20.6%) | 35.8% (34.5% to 36.9%) |
| Google | 8.4% (7.7% to 9.1%) | 17.2% (16.2% to 18.1%) | 32.0% (30.9% to 33.2%) |
| GBM + Google | 10.5% (9.8% to 11.3%) | 20.1% (19.0% to 21.0%) | 36.7% (35.6% to 37.9%) |
| GBM, same formula without Google | 10.2% (9.3% to 10.9%) | 19.6% (18.6% to 20.6%) | 35.8% (34.5% to 36.9%) |
| GBM, tables only | 8.7% (8.0% to 9.4%) | 16.9% (16.0% to 18.0%) | 31.7% (30.4% to 33.0%) |
| GBM told the facts by hand | 11.9% (11.3% to 12.4%) | 22.6% (21.8% to 23.4%) | 39.7% (38.6% to 40.8%) |
| Google, tables only | 8.5% (7.7% to 9.4%) | 16.8% (15.8% to 17.9%) | 31.7% (30.5% to 33.0%) |
| Average of GBM and Google | 11.0% (10.3% to 11.6%) | 19.6% (18.7% to 20.6%) | 34.2% (33.1% to 35.4%) |
| The product's past return rate | 8.6% (8.2% to 9.1%) | 16.6% (15.9% to 17.3%) | 30.1% (29.1% to 31.1%) |
| True odds (the ceiling) | 14.6% (14.2% to 15.0%) | 26.6% (26.0% to 27.2%) | 46.1% (45.3% to 46.9%) |

## Twins: 1,124 pairs, 891 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 891 | All pairs, 1,124 | The other customer told something that is no problem with this product, 574 | The other customer told only of something that is over, and said so, 155 | The other customer told only of somebody else's problem, 162 | The other customer told nothing on the subject, 233 |
|---|---|---|---|---|---|---|
| Regression | 52.6% (49.4% to 56.0%) | 50.3% (47.2% to 53.2%) | 50.5% (46.4% to 54.7%) | 54.8% (47.0% to 62.5%) | 58.0% (50.3% to 65.4%) | 41.2% (34.8% to 47.6%) |
| GBM | 77.5% (74.6% to 80.2%) | 74.2% (71.6% to 76.7%) | 75.1% (71.4% to 78.6%) | 81.9% (75.1% to 87.7%) | 82.1% (75.5% to 87.6%) | 61.4% (54.9% to 67.8%) |
| Google | 85.4% (82.9% to 87.6%) | 85.4% (83.2% to 87.5%) | 83.5% (80.0% to 86.6%) | 90.3% (84.7% to 94.8%) | 87.6% (81.7% to 92.0%) | 85.4% (80.3% to 90.1%) |
| GBM + Google | 85.2% (82.7% to 87.5%) | 83.5% (81.1% to 85.6%) | 83.3% (80.0% to 86.4%) | 87.1% (80.9% to 91.6%) | 90.1% (84.6% to 94.4%) | 76.8% (71.0% to 82.4%) |
| GBM, same formula without Google | 77.5% (74.6% to 80.2%) | 74.2% (71.6% to 76.7%) | 75.1% (71.4% to 78.6%) | 81.9% (75.1% to 87.7%) | 82.1% (75.5% to 87.6%) | 61.4% (54.9% to 67.8%) |
| GBM, tables only | 53.1% (49.6% to 56.3%) | 50.1% (47.1% to 53.0%) | 49.6% (45.6% to 53.8%) | 58.1% (50.2% to 65.8%) | 60.5% (52.5% to 68.5%) | 38.6% (32.6% to 45.0%) |
| GBM told the facts by hand | 93.7% (91.9% to 95.3%) | 93.9% (92.3% to 95.2%) | 96.7% (94.9% to 98.1%) | 78.1% (70.9% to 84.5%) | 98.2% (94.7% to 100.0%) | 94.4% (90.7% to 97.0%) |
| Google, tables only | 53.5% (50.2% to 56.9%) | 51.5% (48.5% to 54.4%) | 49.6% (45.3% to 53.7%) | 62.6% (54.7% to 70.3%) | 58.6% (50.6% to 66.0%) | 43.8% (37.3% to 50.2%) |
| Average of GBM and Google | 87.5% (85.2% to 89.6%) | 86.7% (84.6% to 88.8%) | 85.7% (82.6% to 88.5%) | 91.0% (85.4% to 94.8%) | 90.7% (85.3% to 95.1%) | 83.7% (78.4% to 88.4%) |
| The product's past return rate | 50.0% (46.7% to 53.3%) | 50.0% (47.1% to 52.9%) | 50.0% (45.9% to 54.1%) | 50.0% (42.2% to 57.8%) | 50.0% (42.4% to 57.6%) | 50.0% (43.6% to 56.4%) |
| True odds (the ceiling) | 98.1% (97.0% to 99.0%) | 98.2% (97.3% to 98.9%) | 98.4% (97.0% to 99.3%) | 99.4% (96.4% to 100.0%) | 95.7% (91.3% to 98.8%) | 98.7% (96.3% to 100.0%) |
| Google, no photos | 82.0% (79.3% to 84.5%) | 81.4% (79.0% to 83.7%) | 79.4% (75.9% to 82.8%) | 89.0% (83.1% to 93.5%) | 84.6% (78.2% to 90.1%) | 79.0% (73.3% to 84.1%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.8% to 53.4%) | 50.1% (47.2% to 53.0%) |
| More returns refused | 49.9% (46.7% to 53.2%) | 50.0% (47.1% to 53.0%) |
| More text by the customer | 49.9% (46.5% to 53.2%) | 49.8% (46.8% to 52.7%) |
| More conversations | 49.4% (46.2% to 52.7%) | 49.3% (46.4% to 52.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 255 | 0.69 (0.60 to 0.76) | 0.71 (0.63 to 0.78) | 0.34 (0.21 to 0.45) | 0.73 (0.64 to 0.79) |
| Runs into something told in words only | 206 | 0.69 (0.59 to 0.78) | 0.70 (0.60 to 0.79) | 0.30 (0.16 to 0.43) | 0.71 (0.61 to 0.80) |
| Runs into something told by photo only (few) | 10 | 0.64 | 0.72 | 0.14 | 0.65 |
| Runs into something told in words and by photo | 39 | 0.65 (0.42 to 0.82) | 0.72 (0.52 to 0.86) | 0.54 (0.28 to 0.70) | 0.73 (0.54 to 0.86) |
| Runs into something never told | 321 | 0.76 (0.70 to 0.81) | 0.76 (0.70 to 0.81) | 0.69 (0.62 to 0.76) | 0.76 (0.70 to 0.81) |
| Runs into nothing | 12,333 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 1,073 | 0.85 (0.83 to 0.88) | 0.85 (0.83 to 0.88) | 0.73 (0.69 to 0.76) | 0.85 (0.83 to 0.88) |
| Last contact by email | 4,578 | 0.83 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 3,187 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by phone | 5,144 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| 1 conversation | 2,217 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 3,456 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,736 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 3,500 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.78 (0.76 to 0.79) | 0.87 (0.86 to 0.88) |
| Was denied a return before | 2,591 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return | 55 | 0.66 (0.45 to 0.80) | 0.76 (0.59 to 0.87) | 0.60 (0.35 to 0.74) | 0.77 (0.60 to 0.88) |
| Never denied a return | 10,318 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.84) |
| Had an approved return that was never sent | 2,649 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.76 to 0.79) | 0.85 (0.83 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 23 | 0.73 (0.30 to 0.92) | 0.82 (0.49 to 0.95) | 0.84 (0.56 to 0.96) | 0.83 (0.51 to 0.96) |
| No approved return left unsent | 10,260 | 0.83 (0.82 to 0.84) | 0.83 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 1,651 | 0.77 (0.74 to 0.79) | 0.77 (0.74 to 0.80) | 0.72 (0.69 to 0.75) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 11,258 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 797 | 0.69 (0.64 to 0.73) | 0.72 (0.67 to 0.75) | 0.60 (0.55 to 0.65) | 0.71 (0.67 to 0.75) |
| On sale for 3 months or more | 12,112 | 0.84 (0.83 to 0.84) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 7,937 | 0.82 (0.81 to 0.83) | 0.82 (0.82 to 0.83) | 0.75 (0.74 to 0.76) | 0.82 (0.81 to 0.83) |
| At least one photo | 4,972 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.77 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 1,041 | 74.6% (71.8% to 77.4%) | 852 | 87.3% (84.9% to 89.5%) | 81.1% (78.3% to 83.8%) |
| told by photo only | 238 | 45.0% (38.7% to 51.3%) | 229 | 76.4% (70.5% to 81.7%) | 47.2% (40.6% to 53.6%) |
| told in words and by photo | 81 | 81.5% (71.7% to 89.7%) | 43 | 95.3% (84.5% to 100.0%) | 81.4% (67.4% to 93.0%) |
| never told | 313 | 1.6% (0.3% to 3.7%) | 0 | - | - |
| told less than 3 months ago | 98 | 66.3% (56.5% to 74.9%) | 53 | 90.6% (79.8% to 98.1%) | 75.5% (62.4% to 86.8%) |
| told 3 to 12 months ago | 306 | 71.6% (65.8% to 76.8%) | 250 | 88.8% (84.3% to 92.8%) | 73.6% (67.8% to 79.2%) |
| told 1 to 2 years ago | 293 | 69.3% (63.8% to 74.3%) | 246 | 84.5% (79.5% to 89.0%) | 78.0% (72.5% to 82.9%) |
| told more than 2 years ago | 663 | 69.8% (66.2% to 73.3%) | 575 | 83.8% (80.6% to 86.6%) | 72.7% (68.9% to 76.2%) |
| told by email | 551 | 67.7% (63.6% to 71.7%) | 465 | 85.2% (81.6% to 88.4%) | 70.5% (66.2% to 74.6%) |
| told by chat | 366 | 66.4% (61.3% to 71.6%) | 297 | 83.8% (79.2% to 87.9%) | 71.4% (66.0% to 76.4%) |
| told by phone | 443 | 75.4% (71.0% to 79.4%) | 362 | 87.0% (83.2% to 90.6%) | 81.2% (76.9% to 85.1%) |
| told no fact while being denied a return | 1,292 | 69.6% (66.8% to 72.1%) | 1,068 | 85.7% (83.5% to 87.7%) | 74.1% (71.4% to 76.6%) |
| told a fact while being denied a return | 68 | 75.0% (63.5% to 84.3%) | 56 | 80.4% (68.2% to 91.1%) | 76.8% (64.2% to 87.5%) |
| told no fact about a return approved but never sent | 1,338 | 70.0% (67.4% to 72.4%) | 1,108 | 85.8% (83.7% to 87.8%) | 74.1% (71.4% to 76.6%) |
| told a fact about a return approved but never sent (few) | 22 | 63.6% (42.4% to 82.6%) | 16 | 56.2% (31.2% to 81.2%) | 81.2% (57.0% to 100.0%) |
| 1 conversation | 214 | 76.6% (70.4% to 82.2%) | 193 | 89.1% (83.9% to 93.3%) | 81.3% (75.3% to 87.1%) |
| 2 or 3 conversations | 437 | 71.9% (67.3% to 75.9%) | 391 | 83.4% (79.4% to 87.0%) | 72.9% (68.3% to 77.2%) |
| 4 to 7 conversations | 429 | 67.8% (63.2% to 72.8%) | 355 | 86.2% (82.2% to 89.6%) | 75.8% (71.1% to 80.0%) |
| 8 or more conversations | 280 | 64.6% (58.5% to 70.6%) | 185 | 84.3% (78.4% to 89.2%) | 66.5% (59.4% to 73.0%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 109 | 8.3% (2.8% to 15.0%) | 56 | 64.3% (51.2% to 76.8%) | 83.9% (72.2% to 92.9%) | 209 | 1.0% (0.0% to 5.2%) |
| tall | 87 | 63.2% (52.2% to 73.6%) | 53 | 81.1% (68.6% to 90.6%) | 73.6% (60.4% to 84.9%) | 71 | 2.8% (0.0% to 9.7%) |
| petite | 84 | 64.3% (53.5% to 74.4%) | 61 | 83.6% (72.4% to 91.8%) | 65.6% (53.0% to 77.0%) | 120 | 7.5% (3.3% to 13.7%) |
| iphone_home | 71 | 80.3% (69.6% to 88.7%) | 62 | 88.7% (78.5% to 95.2%) | 96.8% (89.0% to 100.0%) | 116 | 0.9% (0.0% to 4.7%) |
| android_home | 65 | 86.2% (75.7% to 93.8%) | 59 | 93.2% (83.8% to 98.3%) | 96.6% (88.5% to 100.0%) | 76 | 0.0% (0.0% to 5.0%) |
| hates_assembly | 64 | 51.6% (39.1% to 64.1%) | 62 | 72.6% (60.4% to 82.3%) | 66.1% (53.2% to 77.4%) | 25 | 0.0% (0.0% to 13.3%) |
| hates_synthetics | 59 | 76.3% (64.0% to 87.9%) | 49 | 89.8% (78.2% to 98.0%) | 83.7% (71.0% to 91.8%) | 147 | 3.4% (0.7% to 7.7%) |
| wool_itch | 53 | 94.3% (84.6% to 100.0%) | 38 | 94.7% (82.7% to 100.0%) | 55.3% (39.5% to 71.0%) | 107 | 1.9% (0.0% to 6.6%) |
| no_apps | 52 | 92.3% (81.8% to 98.1%) | 52 | 96.2% (87.0% to 100.0%) | 96.2% (87.0% to 100.0%) | 38 | 2.6% (0.0% to 13.5%) |
| wide_feet | 52 | 100.0% (92.7% to 100.0%) | 39 | 92.3% (79.7% to 100.0%) | 61.5% (45.9% to 76.9%) | 57 | 10.5% (3.5% to 21.1%) |
| partner_vetoes | 45 | 20.0% (8.9% to 34.2%) | 31 | 90.3% (75.1% to 100.0%) | 80.7% (63.7% to 93.5%) | 91 | 0.0% (0.0% to 4.8%) |
| tiny_counter | 45 | 62.2% (47.6% to 75.6%) | 43 | 76.7% (62.3% to 88.4%) | 65.1% (50.2% to 79.1%) | 52 | 1.9% (0.0% to 10.1%) |
| vegan | 38 | 94.7% (82.7% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 66 | 6.1% (1.5% to 14.6%) |
| between_sizes | 36 | 63.9% (47.2% to 77.8%) | 32 | 71.9% (54.6% to 87.5%) | 71.9% (54.6% to 87.5%) | 107 | 12.2% (5.7% to 20.8%) |
| helps_parent | 36 | 8.3% (0.0% to 21.8%) | 34 | 58.8% (41.2% to 73.6%) | 55.9% (38.2% to 71.1%) | 65 | 1.5% (0.0% to 8.2%) |
| induction_hob | 36 | 100.0% (90.4% to 100.0%) | 34 | 100.0% (89.8% to 100.0%) | 61.8% (44.1% to 76.5%) | 47 | 2.1% (0.0% to 11.1%) |
| sleeps_hot | 34 | 97.1% (85.1% to 100.0%) | 32 | 93.8% (79.8% to 100.0%) | 78.1% (61.3% to 90.6%) | 23 | 8.7% (0.0% to 26.8%) |
| no_drilling | 33 | 100.0% (89.6% to 100.0%) | 31 | 96.8% (83.8% to 100.0%) | 77.4% (60.2% to 90.3%) | 45 | 0.0% (0.0% to 7.9%) |
| small_hands | 32 | 75.0% (57.9% to 87.5%) | 31 | 87.1% (71.2% to 96.8%) | 61.3% (43.8% to 77.4%) | 12 | 0.0% (0.0% to 24.2%) |
| low_sugar | 30 | 90.0% (74.4% to 100.0%) | 24 | 100.0% (86.2% to 100.0%) | 70.8% (50.8% to 87.5%) | 31 | 0.0% (0.0% to 12.9%) |
| fragrance_sensitive (few) | 26 | 96.2% (81.1% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 66.7% (42.9% to 85.7%) | 30 | 0.0% (0.0% to 12.9%) |
| big_dog (few) | 24 | 91.7% (74.1% to 100.0%) | 20 | 80.0% (58.4% to 95.0%) | 65.0% (43.3% to 85.0%) | 25 | 0.0% (0.0% to 14.9%) |
| no_plastic_food (few) | 23 | 100.0% (85.7% to 100.0%) | 22 | 90.9% (72.2% to 100.0%) | 90.9% (72.2% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| back_injury (few) | 22 | 90.9% (72.2% to 100.0%) | 21 | 85.7% (65.4% to 100.0%) | 47.6% (28.3% to 67.6%) | 32 | 9.4% (0.0% to 24.3%) |
| no_outdoor_space (few) | 22 | 100.0% (85.1% to 100.0%) | 18 | 94.4% (74.2% to 100.0%) | 83.3% (60.8% to 100.0%) | 31 | 0.0% (0.0% to 11.0%) |
| heavy_chewer (few) | 21 | 76.2% (54.9% to 90.5%) | 21 | 90.5% (71.1% to 100.0%) | 61.9% (38.1% to 81.0%) | 24 | 4.2% (0.0% to 20.2%) |
| picky_cat (few) | 21 | 47.6% (28.3% to 67.6%) | 20 | 80.0% (58.4% to 95.0%) | 85.0% (64.0% to 100.0%) | 18 | 11.1% (0.0% to 33.5%) |
| nickel_allergy (few) | 19 | 94.7% (75.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 58.8% (35.3% to 82.3%) | 15 | 0.0% (0.0% to 20.4%) |
| low_vision (few) | 17 | 76.5% (52.7% to 94.1%) | 16 | 81.2% (56.2% to 100.0%) | 62.5% (37.5% to 87.5%) | 22 | 0.0% (0.0% to 15.5%) |
| narrow_feet (few) | 16 | 81.2% (56.2% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (26.7% to 80.0%) | 30 | 3.3% (0.0% to 16.7%) |
| old_wiring (few) | 15 | 46.7% (20.0% to 73.3%) | 15 | 80.0% (54.8% to 100.0%) | 66.7% (40.0% to 93.3%) | 21 | 19.1% (4.8% to 40.0%) |
| one_event (few) | 15 | 13.3% (0.0% to 37.9%) | 15 | 80.0% (54.8% to 100.0%) | 40.0% (13.3% to 66.7%) | 32 | 3.1% (0.0% to 15.8%) |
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
| everyday | 12,254 | 236 | 0.939 (0.921 to 0.955) | 57.6% (50.7% to 64.6%) | 1.1% (0.9% to 1.3%) |
| twins | 2,248 | 1,124 | 0.927 (0.916 to 0.937) | 72.4% (69.6% to 75.0%) | 3.0% (2.1% to 4.2%) |

### What the photos add

Everyday orders with a photo in view, 4,972: ranking score 0.766 (0.752 to 0.781) with photos, 0.777 (0.763 to 0.791) without, difference -0.011 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 852 | 87.3% (84.9% to 89.4%) | 87.2% (84.8% to 89.4%) | +0.1 (-0.6 to +0.8) |
| told by photo only | 229 | 76.4% (70.5% to 81.7%) | 57.2% (50.7% to 63.4%) | +19.2 (+13.5 to +24.9) |
| told in words and by photo | 43 | 95.3% (84.5% to 100.0%) | 95.3% (84.5% to 100.0%) | +0.0 (-9.7 to +9.7) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 317 | 233 | +0.02 (-0.08 to +0.11) | -0.03 (-0.10 to +0.05) | -0.07 (-0.14 to +0.01) |
| twins, over or somebody else's, against all others | 317 | 807 | -0.07 (-0.15 to +0.00) | -0.08 (-0.15 to -0.03) | -0.12 (-0.18 to -0.06) |
| twins, over | 155 | 233 | -0.02 (-0.12 to +0.08) | -0.00 (-0.09 to +0.08) | -0.07 (-0.16 to +0.01) |
| twins, somebody else's | 162 | 233 | +0.06 (-0.05 to +0.17) | -0.05 (-0.14 to +0.04) | -0.06 (-0.15 to +0.04) |
| twins, no problem with this product | 574 | 233 | +0.12 (+0.03 to +0.21) | +0.08 (+0.00 to +0.15) | +0.07 (-0.00 to +0.14) |
| everyday, any | 1000 | 10705 | +0.09 (+0.04 to +0.14) | +0.04 (-0.00 to +0.08) | +0.04 (+0.00 to +0.08) |
| everyday, over | 43 | 10705 | +0.07 (-0.11 to +0.27) | +0.17 (+0.05 to +0.30) | +0.14 (+0.02 to +0.25) |
| everyday, no problem with this product | 961 | 10705 | +0.09 (+0.04 to +0.14) | +0.03 (-0.00 to +0.07) | +0.04 (+0.00 to +0.08) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 15,158 | 0 | 0 | 105,369,495 | 5,312 | 41,527 | 0.62 |
| test | tables | 15,158 | 0 | 0 | 63,055,270 | 3,306 | 25,240 | 0.48 |
| test | no_photos | 5,855 | 0 | 0 | 53,345,122 | 7,828 | 39,887 | 0.57 |
| past | messy | 7,781 | 0 | 0 | 33,069,007 | 3,197 | 29,529 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KQ8AB7443BE | Indoor Herb Garden Kit with Grow Light | 24% | 21% | 46% | 24% | 46% | yes |
| Twins: told by photo only | KR8TXAH68KY | Hoodie, Boxy Fit, Heavy Fleece | 21% | 19% | 30% | 20% | 47% | yes |
| Twins: told something that is no problem with this product | KCXCGQXJH9B | Fleece Pullover Hoodie | 23% | 22% | 19% | 21% | 9% | no |
| Twins: told only old news or somebody else's problem | KVZ8CN753S6 | Upholstered Platform Bed Frame, Queen | 12% | 11% | 15% | 11% | 7% | no |
| Twins: told nothing on the subject | KWCE5DM6BXS | Bluetooth Item Trackers for Android, 4-Pack | 13% | 11% | 15% | 11% | 6% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 13% | 53% | yes |
| Everyday: runs into something a photo showed | KSH3J3NEF6Y | Women's V-Neck Pullover Sweater | 33% | 39% | 43% | 38% | 69% | no |
| Everyday: runs into something never told | KC98FEVAWWE | Men's Waxed Cotton Field Jacket | 35% | 30% | 25% | 29% | 49% | yes |
| Everyday: a false lead | KA6AR4PYTKW | Air Fryer, 5.8 qt, Digital | 10% | 9% | 13% | 9% | 8% | no |
| Everyday: runs into nothing and came back | KZN68DGH7BX | Packable Rain Jacket, Taped Seams | 23% | 24% | 20% | 24% | 69% | yes |
| Everyday: runs into nothing and was kept | KFEV9CY2VNB | Chef's Knife, 8 in, High-Carbon Steel | 6% | 6% | 11% | 6% | 7% | no |
| All test orders: the customer told a fact while being denied a return | K54D94FAGZ4 | Women's Tall Bootcut Jeans | 31% | 32% | 28% | 30% | 19% | yes |
