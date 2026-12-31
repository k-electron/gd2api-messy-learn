# Report: live-test

> **PROVISIONAL: 9,876 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 5,060 of 9,410 past orders.**

Made 2026-12-31 14:42 UTC from 9,876 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.084 (-0.092 to -0.076), n = 8,407 of 3,566 customers<br>What M1 can show is limited: 160 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.084 (-0.092 to -0.076), n = 8,407 of 3,566 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 8,407 of 3,566 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.006 to +0.005). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.030 to -0.019), n = 8,407 of 3,566 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.0% (84.0% to 89.6%), n = 578<br>Google minus GBM, hard twins: right twins +8.3 (+4.5 to +12.0) points, n = 578<br>Hard pairs whose other customer told of something harmless here, 379: Google 85.2% (81.3% to 88.6%), GBM 77.0% (72.5% to 81.0%).<br>Hard pairs whose other customer told of something over, and said so, 104: Google 91.3% (84.4% to 96.2%), GBM 81.7% (73.1% to 88.5%).<br>Of these, an agent answered that it does not stand in the way, 53: Google 88.7% (77.4% to 96.2%), GBM 73.6% (60.4% to 84.9%).<br>Of these, an agent did not answer that it does not stand in the way, 51: Google 94.1% (84.1% to 100.0%), GBM 90.2% (79.0% to 98.0%).<br>Hard pairs whose other customer told of somebody else's problem, 95: Google 89.5% (81.7% to 94.7%), GBM 82.1% (73.2% to 89.5%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.0 to 3.7) points, n = 8,407 of 3,566 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.0 to +3.7) points, n = 8,407 of 3,566 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.8% (70.0% to 86.5%), n = 104<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 62.5% (52.9% to 71.2%), n = 104<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +16.4 (+8.7 to +24.0) points, n = 104<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 104 pairs: 78.8% (70.0% to 86.5%) with photos, 62.5% (52.9% to 71.2%) without. The photos move Google from the wrong customer to the right one in 18 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 69 pairs remain without the 35 in which a customer's words describe another view than the picture: 76.8% (65.6% to 87.0%) with photos, 58.0% (46.2% to 69.6%) without. The photos move Google from the wrong customer to the right one in 14 pairs and from the right one to the wrong one in 1.<br>All 114 hard pairs told by photo only: 79.8% (71.5% to 86.8%) with photos, 64.0% (54.9% to 72.8%) without. The photos move Google from the wrong customer to the right one in 19 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.4% (45.2% to 63.2%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.002 (-0.109 to 0.106), n = 156 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.000 (-0.002 to +0.002), n = 8,407 of 3,566 customers<br>The gain is too small to matter. |

## Everyday orders: 8,407, of 3,566 customers

Orders of one customer are alike, so they tell as much as 5,309 independent orders would about the true odds, and as 7,552 about what came back.

14.0% (13.2% to 14.8%) came back. Saying that of every order would give a log loss of 0.404 (0.390 to 0.419).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.828 (0.819 to 0.836) | 0.745 (0.730 to 0.760) | 0.356 (0.342 to 0.370) | 0.4 (0.3 to 0.7) | +0.4 (+0.1 to +0.6) |
| GBM | 0.838 (0.830 to 0.846) | 0.750 (0.734 to 0.764) | 0.354 (0.341 to 0.367) | 0.5 (0.3 to 0.8) | +0.2 (-0.0 to +0.5) |
| Google | 0.755 (0.743 to 0.766) | 0.722 (0.706 to 0.737) | 0.375 (0.362 to 0.388) | 3.4 (3.0 to 3.7) | +3.4 (+3.0 to +3.7) |
| GBM + Google | 0.837 (0.829 to 0.845) | 0.749 (0.734 to 0.764) | 0.354 (0.341 to 0.367) | 0.6 (0.4 to 0.9) | +0.2 (-0.1 to +0.5) |
| GBM, same formula without Google | 0.838 (0.830 to 0.846) | 0.750 (0.734 to 0.764) | 0.354 (0.341 to 0.368) | 0.5 (0.4 to 0.8) | +0.1 (-0.2 to +0.3) |
| GBM, tables only | 0.838 (0.830 to 0.846) | 0.747 (0.732 to 0.762) | 0.355 (0.342 to 0.369) | 0.4 (0.3 to 0.7) | +0.3 (+0.1 to +0.6) |
| GBM told the facts by hand | 0.840 (0.831 to 0.848) | 0.752 (0.737 to 0.767) | 0.352 (0.339 to 0.365) | 0.5 (0.3 to 0.8) | +0.2 (-0.1 to +0.5) |
| Google, tables only | 0.779 (0.768 to 0.789) | 0.726 (0.710 to 0.741) | 0.366 (0.352 to 0.380) | 1.2 (1.0 to 1.5) | +1.1 (+0.8 to +1.4) |
| Average of GBM and Google | 0.812 (0.803 to 0.821) | 0.740 (0.724 to 0.755) | 0.360 (0.347 to 0.372) | 1.8 (1.5 to 2.1) | +1.8 (+1.5 to +2.1) |
| The product's past return rate | 0.766 (0.754 to 0.777) | 0.721 (0.706 to 0.737) | 0.366 (0.352 to 0.381) | 0.3 (0.2 to 0.7) | +0.2 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.807 (0.793 to 0.821) | 0.317 (0.303 to 0.330) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.013 to -0.008) | -0.004 (-0.007 to -0.001) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.066 to +0.081) | +0.023 (+0.015 to +0.031) | -0.019 (-0.023 to -0.014) |
| Regression minus GBM + Google | -0.009 (-0.013 to -0.007) | -0.004 (-0.008 to -0.001) | +0.002 (+0.000 to +0.004) |
| GBM minus Google | +0.084 (+0.076 to +0.092) | +0.027 (+0.020 to +0.035) | -0.021 (-0.025 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.083 (-0.090 to -0.076) | -0.027 (-0.034 to -0.021) | +0.021 (+0.017 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (15.0% to 16.5%) | 28.2% (27.3% to 29.2%) | 46.5% (45.4% to 47.6%) |
| GBM | 16.5% (15.7% to 17.3%) | 28.8% (27.9% to 29.8%) | 47.6% (46.5% to 48.6%) |
| Google | 14.4% (13.5% to 15.1%) | 26.1% (25.0% to 27.1%) | 43.8% (42.6% to 44.9%) |
| GBM + Google | 16.5% (15.7% to 17.3%) | 28.7% (27.7% to 29.7%) | 47.5% (46.5% to 48.6%) |
| GBM, same formula without Google | 16.5% (15.7% to 17.3%) | 28.8% (27.9% to 29.8%) | 47.6% (46.5% to 48.6%) |
| GBM, tables only | 16.2% (15.4% to 17.0%) | 28.3% (27.5% to 29.4%) | 47.0% (45.9% to 48.1%) |
| GBM told the facts by hand | 17.0% (16.2% to 17.7%) | 29.0% (28.1% to 30.0%) | 47.7% (46.7% to 48.8%) |
| Google, tables only | 15.0% (14.2% to 15.8%) | 26.5% (25.5% to 27.5%) | 44.4% (43.2% to 45.5%) |
| Average of GBM and Google | 16.0% (15.2% to 16.7%) | 27.7% (26.7% to 28.7%) | 46.3% (45.1% to 47.4%) |
| The product's past return rate | 13.2% (12.4% to 14.1%) | 24.3% (23.4% to 25.3%) | 42.9% (41.8% to 44.1%) |
| True odds (the ceiling) | 25.0% (24.4% to 25.5%) | 39.1% (38.3% to 39.8%) | 56.6% (55.8% to 57.3%) |

## Twin orders: 1,469, of 1,469 customers

25.5% (23.5% to 27.6%) came back. Saying that of every order would give a log loss of 0.567 (0.546 to 0.590).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.530 (0.497 to 0.560) | 0.636 (0.606 to 0.666) | 0.578 (0.541 to 0.615) | 8.5 (8.0 to 9.2) | -8.4 (-9.0 to -7.9) |
| GBM | 0.665 (0.636 to 0.689) | 0.675 (0.644 to 0.707) | 0.547 (0.514 to 0.580) | 6.7 (6.2 to 7.3) | -6.7 (-7.3 to -6.2) |
| Google | 0.657 (0.629 to 0.683) | 0.669 (0.639 to 0.701) | 0.599 (0.569 to 0.630) | 8.6 (7.8 to 9.7) | +8.5 (+7.5 to +9.6) |
| GBM + Google | 0.721 (0.695 to 0.743) | 0.694 (0.663 to 0.725) | 0.531 (0.500 to 0.561) | 5.2 (4.6 to 5.7) | -5.2 (-5.7 to -4.6) |
| GBM, same formula without Google | 0.665 (0.636 to 0.689) | 0.675 (0.644 to 0.707) | 0.548 (0.515 to 0.581) | 7.0 (6.5 to 7.6) | -7.0 (-7.6 to -6.5) |
| GBM, tables only | 0.537 (0.503 to 0.568) | 0.631 (0.601 to 0.662) | 0.581 (0.545 to 0.618) | 8.8 (8.3 to 9.4) | -8.8 (-9.3 to -8.2) |
| GBM told the facts by hand | 0.789 (0.768 to 0.807) | 0.719 (0.688 to 0.749) | 0.510 (0.483 to 0.538) | 1.5 (1.0 to 2.1) | -1.5 (-2.1 to -0.9) |
| Google, tables only | 0.528 (0.493 to 0.560) | 0.630 (0.599 to 0.660) | 0.579 (0.544 to 0.614) | 7.3 (6.7 to 8.0) | -6.7 (-7.3 to -6.0) |
| Average of GBM and Google | 0.704 (0.677 to 0.727) | 0.687 (0.656 to 0.717) | 0.527 (0.501 to 0.553) | 2.8 (2.2 to 3.5) | +0.9 (+0.2 to +1.6) |
| The product's past return rate | 0.481 (0.447 to 0.513) | 0.613 (0.585 to 0.643) | 0.588 (0.551 to 0.625) | 8.9 (8.3 to 9.4) | -8.9 (-9.4 to -8.3) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.779 (0.751 to 0.805) | 0.470 (0.444 to 0.499) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.135 (-0.151 to -0.119) | -0.039 (-0.054 to -0.025) | +0.031 (+0.023 to +0.039) |
| Regression minus Google | -0.127 (-0.163 to -0.093) | -0.034 (-0.066 to -0.003) | -0.021 (-0.056 to +0.014) |
| Regression minus GBM + Google | -0.191 (-0.211 to -0.172) | -0.058 (-0.076 to -0.042) | +0.047 (+0.037 to +0.058) |
| GBM minus Google | +0.008 (-0.024 to +0.038) | +0.006 (-0.022 to +0.033) | -0.052 (-0.084 to -0.021) |
| GBM minus GBM + Google | -0.056 (-0.063 to -0.050) | -0.019 (-0.025 to -0.013) | +0.016 (+0.013 to +0.021) |
| Google minus GBM + Google | -0.064 (-0.090 to -0.036) | -0.025 (-0.048 to -0.001) | +0.069 (+0.041 to +0.097) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.8% (7.8% to 9.7%) | 17.3% (16.0% to 18.6%) | 30.9% (29.5% to 32.5%) |
| GBM | 9.9% (9.1% to 10.9%) | 19.7% (18.5% to 21.1%) | 35.9% (34.3% to 37.3%) |
| Google | 8.5% (7.6% to 9.3%) | 17.4% (16.2% to 18.6%) | 31.9% (30.5% to 33.6%) |
| GBM + Google | 11.4% (10.3% to 12.1%) | 20.3% (19.2% to 21.6%) | 36.9% (35.6% to 38.4%) |
| GBM, same formula without Google | 9.9% (9.1% to 10.9%) | 19.7% (18.5% to 21.1%) | 35.9% (34.3% to 37.3%) |
| GBM, tables only | 8.7% (7.9% to 9.7%) | 17.3% (16.0% to 18.6%) | 31.6% (30.0% to 33.2%) |
| GBM told the facts by hand | 11.7% (10.9% to 12.4%) | 22.6% (21.7% to 23.7%) | 39.4% (38.1% to 40.8%) |
| Google, tables only | 8.2% (7.3% to 9.3%) | 17.3% (15.9% to 18.4%) | 32.5% (30.8% to 33.9%) |
| Average of GBM and Google | 11.3% (10.4% to 12.2%) | 19.7% (18.5% to 20.9%) | 34.3% (32.8% to 35.7%) |
| The product's past return rate | 8.5% (7.9% to 9.1%) | 16.4% (15.5% to 17.2%) | 29.9% (28.6% to 31.1%) |
| True odds (the ceiling) | 14.7% (14.2% to 15.1%) | 26.7% (25.9% to 27.4%) | 46.2% (45.2% to 47.1%) |

## Twins: 734 pairs, 578 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 578 | All pairs, 734 | The other customer told something that is no problem with this product, 379 | The other customer told only of something that is over, and said so, 104 | The other customer told only of somebody else's problem, 95 | The other customer told nothing on the subject, 156 |
|---|---|---|---|---|---|---|
| Regression | 55.2% (51.1% to 59.2%) | 51.5% (47.9% to 55.1%) | 54.4% (49.1% to 59.3%) | 56.7% (47.1% to 66.3%) | 56.8% (46.8% to 66.3%) | 37.8% (30.6% to 46.2%) |
| GBM | 78.7% (75.2% to 82.0%) | 73.8% (70.5% to 77.1%) | 77.0% (72.5% to 81.0%) | 81.7% (73.2% to 88.5%) | 82.1% (73.2% to 89.5%) | 55.8% (47.9% to 64.1%) |
| Google | 87.0% (84.0% to 89.6%) | 86.4% (83.7% to 88.8%) | 85.2% (81.3% to 88.6%) | 91.3% (84.4% to 96.2%) | 89.5% (81.7% to 94.8%) | 84.0% (77.4% to 89.1%) |
| GBM + Google | 87.2% (84.2% to 90.0%) | 84.9% (82.1% to 87.5%) | 85.8% (81.9% to 88.9%) | 88.5% (80.9% to 94.2%) | 91.6% (84.2% to 96.8%) | 76.3% (69.0% to 82.7%) |
| GBM, same formula without Google | 78.7% (75.2% to 82.0%) | 73.8% (70.5% to 77.1%) | 77.0% (72.5% to 81.0%) | 81.7% (73.2% to 88.5%) | 82.1% (73.2% to 89.5%) | 55.8% (47.9% to 64.1%) |
| GBM, tables only | 55.5% (51.5% to 59.5%) | 51.2% (47.4% to 54.8%) | 52.8% (47.5% to 57.8%) | 62.5% (52.9% to 72.1%) | 59.0% (48.4% to 69.5%) | 35.3% (27.6% to 43.0%) |
| GBM told the facts by hand | 94.1% (91.9% to 96.0%) | 93.6% (91.6% to 95.2%) | 97.1% (94.9% to 98.7%) | 78.8% (70.0% to 86.5%) | 99.0% (94.3% to 100.0%) | 91.7% (86.3% to 95.5%) |
| Google, tables only | 55.9% (51.7% to 60.0%) | 52.3% (48.5% to 55.9%) | 52.5% (47.5% to 57.5%) | 63.5% (53.8% to 73.1%) | 61.1% (51.0% to 70.5%) | 39.1% (31.4% to 46.9%) |
| Average of GBM and Google | 88.6% (85.7% to 91.0%) | 87.2% (84.6% to 89.6%) | 86.8% (83.0% to 90.2%) | 92.3% (85.5% to 97.1%) | 91.6% (84.2% to 96.8%) | 82.0% (75.3% to 87.8%) |
| The product's past return rate | 50.0% (45.9% to 54.1%) | 50.0% (46.4% to 53.6%) | 50.0% (45.0% to 55.0%) | 50.0% (40.6% to 59.4%) | 50.0% (40.1% to 59.9%) | 50.0% (42.2% to 57.8%) |
| True odds (the ceiling) | 97.6% (96.0% to 98.8%) | 97.7% (96.3% to 98.8%) | 97.9% (95.9% to 99.2%) | 99.0% (94.8% to 100.0%) | 94.7% (88.3% to 99.0%) | 98.1% (94.5% to 100.0%) |
| Google, no photos | 83.6% (80.3% to 86.7%) | 82.2% (79.2% to 85.0%) | 81.0% (76.8% to 85.0%) | 89.4% (82.0% to 95.2%) | 87.4% (79.2% to 93.7%) | 76.9% (69.7% to 83.4%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.0% to 54.1%) | 50.1% (46.5% to 53.7%) |
| More returns refused | 49.9% (45.9% to 54.0%) | 50.0% (46.4% to 53.6%) |
| More text by the customer | 51.5% (47.4% to 55.5%) | 50.7% (47.1% to 54.4%) |
| More conversations | 50.9% (46.9% to 55.0%) | 50.2% (46.6% to 53.8%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 160 | 0.71 (0.60 to 0.80) | 0.74 (0.64 to 0.82) | 0.35 (0.20 to 0.50) | 0.75 (0.65 to 0.83) |
| Runs into something told in words only | 135 | 0.70 (0.56 to 0.79) | 0.72 (0.59 to 0.82) | 0.31 (0.11 to 0.46) | 0.73 (0.60 to 0.82) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 21 | 0.65 (0.24 to 0.87) | 0.73 (0.35 to 0.92) | 0.60 (0.22 to 0.81) | 0.78 (0.44 to 0.95) |
| Runs into something never told | 219 | 0.73 (0.66 to 0.80) | 0.74 (0.67 to 0.80) | 0.70 (0.63 to 0.77) | 0.74 (0.67 to 0.81) |
| Runs into nothing | 8,028 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 697 | 0.85 (0.81 to 0.87) | 0.85 (0.82 to 0.88) | 0.73 (0.68 to 0.77) | 0.84 (0.81 to 0.87) |
| Last contact by email | 2,986 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.84) |
| Last contact by chat | 2,081 | 0.81 (0.79 to 0.83) | 0.83 (0.81 to 0.84) | 0.74 (0.71 to 0.76) | 0.83 (0.81 to 0.84) |
| Last contact by phone | 3,340 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,422 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.82) | 0.74 (0.71 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 2,280 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 2,387 | 0.82 (0.80 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.73 to 0.78) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,318 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.78 (0.76 to 0.79) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,690 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.85 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 41 | 0.66 (0.36 to 0.81) | 0.74 (0.47 to 0.87) | 0.60 (0.30 to 0.77) | 0.74 (0.48 to 0.87) |
| Never denied a return | 6,717 | 0.82 (0.81 to 0.83) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.83 (0.83 to 0.84) |
| Had an approved return that was never sent | 1,746 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 14 | 0.57 (0.09 to 0.88) | 0.67 (0.23 to 0.94) | 0.78 (0.49 to 0.99) | 0.70 (0.28 to 0.94) |
| No approved return left unsent | 6,661 | 0.83 (0.82 to 0.84) | 0.83 (0.83 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 1,064 | 0.76 (0.73 to 0.79) | 0.77 (0.74 to 0.79) | 0.71 (0.67 to 0.74) | 0.77 (0.74 to 0.79) |
| Customer for a year or more | 7,343 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 502 | 0.71 (0.66 to 0.76) | 0.75 (0.70 to 0.79) | 0.62 (0.56 to 0.67) | 0.74 (0.69 to 0.79) |
| On sale for 3 months or more | 7,905 | 0.84 (0.83 to 0.84) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 5,151 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 3,256 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.87) | 0.76 (0.74 to 0.78) | 0.85 (0.84 to 0.86) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 669 | 75.6% (72.2% to 78.9%) | 546 | 88.6% (85.7% to 91.2%) | 81.7% (78.2% to 84.8%) |
| told by photo only | 162 | 42.6% (34.6% to 50.6%) | 158 | 77.2% (69.6% to 83.5%) | 46.2% (38.6% to 54.4%) |
| told in words and by photo | 50 | 76.0% (62.6% to 87.5%) | 30 | 93.3% (78.7% to 100.0%) | 76.7% (59.1% to 90.0%) |
| never told | 213 | 2.4% (0.5% to 5.4%) | 0 | - | - |
| told less than 3 months ago | 59 | 67.8% (54.9% to 78.7%) | 30 | 96.7% (83.3% to 100.0%) | 86.7% (70.3% to 96.7%) |
| told 3 to 12 months ago | 206 | 72.3% (65.7% to 78.2%) | 172 | 89.5% (84.1% to 94.2%) | 72.7% (65.6% to 79.1%) |
| told 1 to 2 years ago | 197 | 69.5% (62.8% to 75.6%) | 171 | 84.8% (78.4% to 90.6%) | 79.0% (72.2% to 84.8%) |
| told more than 2 years ago | 419 | 68.5% (63.9% to 72.9%) | 361 | 84.8% (80.7% to 88.4%) | 70.9% (65.9% to 75.4%) |
| told by email | 355 | 67.6% (62.5% to 72.4%) | 309 | 85.4% (81.1% to 89.0%) | 69.6% (64.2% to 74.4%) |
| told by chat | 239 | 64.4% (58.1% to 70.3%) | 189 | 85.2% (79.4% to 90.0%) | 69.8% (63.0% to 76.2%) |
| told by phone | 287 | 76.3% (70.9% to 81.1%) | 236 | 88.6% (83.9% to 92.4%) | 82.6% (77.1% to 87.3%) |
| told no fact while being denied a return | 833 | 69.4% (66.1% to 72.6%) | 692 | 86.7% (84.0% to 89.3%) | 73.6% (69.9% to 76.7%) |
| told a fact while being denied a return | 48 | 72.9% (59.0% to 85.4%) | 42 | 81.0% (66.7% to 92.9%) | 78.6% (64.1% to 90.5%) |
| told no fact about a return approved but never sent | 868 | 69.7% (66.5% to 72.7%) | 725 | 86.8% (84.1% to 89.0%) | 73.7% (70.2% to 76.8%) |
| told a fact about a return approved but never sent (few) | 13 | 61.5% (33.3% to 85.7%) | 9 | 55.6% | 88.9% |
| 1 conversation | 147 | 70.8% (62.6% to 77.6%) | 132 | 86.4% (79.5% to 91.7%) | 78.8% (71.0% to 85.6%) |
| 2 or 3 conversations | 283 | 74.9% (69.5% to 79.6%) | 260 | 86.2% (81.4% to 90.4%) | 71.5% (65.8% to 76.9%) |
| 4 to 7 conversations | 264 | 67.8% (61.9% to 73.5%) | 216 | 87.5% (82.4% to 91.7%) | 78.2% (72.3% to 83.8%) |
| 8 or more conversations | 187 | 63.1% (55.6% to 70.2%) | 126 | 84.9% (77.6% to 91.3%) | 65.9% (57.2% to 73.8%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 71 | 8.5% (2.8% to 17.3%) | 41 | 68.3% (53.0% to 80.5%) | 87.8% (74.5% to 97.6%) | 149 | 1.3% (0.0% to 7.2%) |
| petite | 63 | 57.1% (44.7% to 69.3%) | 46 | 87.0% (74.3% to 95.7%) | 67.4% (53.0% to 80.4%) | 76 | 10.5% (4.0% to 19.5%) |
| tall | 55 | 63.6% (49.9% to 76.8%) | 36 | 83.3% (68.1% to 94.4%) | 72.2% (56.0% to 86.1%) | 48 | 2.1% (0.0% to 10.9%) |
| iphone_home | 51 | 78.4% (65.4% to 88.2%) | 46 | 89.1% (77.0% to 97.8%) | 95.7% (85.5% to 100.0%) | 70 | 1.4% (0.0% to 7.7%) |
| hates_assembly | 44 | 54.5% (40.1% to 68.3%) | 43 | 74.4% (59.8% to 86.1%) | 67.4% (52.5% to 81.4%) | 15 | 0.0% (0.0% to 20.4%) |
| hates_synthetics | 38 | 71.0% (55.1% to 84.6%) | 32 | 90.6% (75.8% to 100.0%) | 84.4% (68.2% to 96.9%) | 98 | 4.1% (1.0% to 10.1%) |
| android_home | 36 | 88.9% (74.7% to 97.2%) | 32 | 93.8% (79.8% to 100.0%) | 96.9% (84.3% to 100.0%) | 53 | 0.0% (0.0% to 6.8%) |
| wool_itch | 35 | 91.4% (77.6% to 100.0%) | 26 | 96.2% (81.1% to 100.0%) | 53.8% (34.6% to 73.1%) | 73 | 1.4% (0.0% to 7.4%) |
| wide_feet | 33 | 100.0% (89.3% to 100.0%) | 26 | 92.3% (75.9% to 100.0%) | 65.4% (46.2% to 84.6%) | 42 | 9.5% (2.3% to 22.2%) |
| no_apps | 32 | 93.8% (79.8% to 100.0%) | 32 | 100.0% (89.3% to 100.0%) | 96.9% (84.3% to 100.0%) | 20 | 5.0% (0.0% to 23.6%) |
| tiny_counter (few) | 27 | 59.3% (40.7% to 77.8%) | 26 | 76.9% (58.0% to 92.3%) | 73.1% (53.9% to 88.5%) | 31 | 0.0% (0.0% to 11.0%) |
| sleeps_hot (few) | 26 | 96.2% (81.1% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 75.0% (54.2% to 91.7%) | 15 | 6.7% (0.0% to 29.8%) |
| vegan (few) | 24 | 91.7% (74.2% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 100.0% (80.6% to 100.0%) | 40 | 10.0% (2.5% to 23.1%) |
| helps_parent (few) | 23 | 8.7% (0.0% to 26.8%) | 21 | 57.1% (36.5% to 81.0%) | 52.4% (32.4% to 71.7%) | 40 | 0.0% (0.0% to 9.6%) |
| low_sugar (few) | 23 | 87.0% (67.9% to 100.0%) | 18 | 100.0% (82.4% to 100.0%) | 66.7% (43.8% to 88.9%) | 20 | 0.0% (0.0% to 16.8%) |
| no_drilling (few) | 22 | 100.0% (85.1% to 100.0%) | 20 | 95.0% (76.4% to 100.0%) | 75.0% (53.1% to 90.0%) | 23 | 0.0% (0.0% to 14.3%) |
| between_sizes (few) | 21 | 71.4% (50.0% to 90.5%) | 18 | 83.3% (60.8% to 100.0%) | 72.2% (49.1% to 88.9%) | 72 | 12.5% (5.4% to 22.9%) |
| partner_vetoes (few) | 21 | 38.1% (18.2% to 60.1%) | 13 | 92.3% (66.7% to 100.0%) | 69.2% (42.4% to 92.3%) | 57 | 0.0% (0.0% to 7.1%) |
| small_hands (few) | 21 | 81.0% (60.0% to 95.2%) | 20 | 90.0% (69.9% to 100.0%) | 65.0% (43.3% to 85.0%) | 9 | 0.0% |
| induction_hob (few) | 18 | 100.0% (82.4% to 100.0%) | 17 | 100.0% (81.6% to 100.0%) | 52.9% (29.4% to 76.5%) | 23 | 0.0% (0.0% to 14.9%) |
| fragrance_sensitive (few) | 17 | 94.1% (73.0% to 100.0%) | 14 | 100.0% (78.5% to 100.0%) | 64.3% (38.8% to 85.7%) | 18 | 0.0% (0.0% to 18.4%) |
| no_plastic_food (few) | 16 | 100.0% (80.6% to 100.0%) | 15 | 93.3% (70.2% to 100.0%) | 86.7% (62.1% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| no_outdoor_space (few) | 15 | 100.0% (79.6% to 100.0%) | 11 | 90.9% (62.3% to 100.0%) | 81.8% (52.3% to 100.0%) | 18 | 0.0% (0.0% to 17.6%) |
| nickel_allergy (few) | 14 | 92.9% (68.5% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 41.7% (16.7% to 68.0%) | 10 | 0.0% (0.0% to 27.8%) |
| back_injury (few) | 13 | 92.3% (66.7% to 100.0%) | 12 | 83.3% (55.2% to 100.0%) | 58.3% (31.9% to 83.3%) | 19 | 10.5% (0.0% to 31.4%) |
| big_dog (few) | 12 | 83.3% (55.2% to 100.0%) | 11 | 72.7% (43.4% to 100.0%) | 54.5% (27.3% to 81.8%) | 13 | 0.0% (0.0% to 24.2%) |
| gluten_free (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 81.8% (52.3% to 100.0%) | 14 | 0.0% (0.0% to 21.5%) |
| one_event (few) | 12 | 16.7% (0.0% to 44.8%) | 12 | 75.0% (46.8% to 100.0%) | 41.7% (16.7% to 75.0%) | 24 | 0.0% (0.0% to 15.5%) |
| old_wiring (few) | 11 | 45.5% (18.2% to 72.7%) | 11 | 81.8% (52.3% to 100.0%) | 63.6% (35.4% to 90.9%) | 13 | 0.0% (0.0% to 22.8%) |
| picky_cat (few) | 11 | 54.5% (27.3% to 81.8%) | 10 | 70.0% (39.7% to 100.0%) | 80.0% (49.0% to 100.0%) | 16 | 12.5% (0.0% to 37.0%) |
| heavy_chewer (few) | 10 | 70.0% (39.7% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 50.0% (20.0% to 80.0%) | 17 | 5.9% (0.0% to 27.0%) |
| small_apartment (few) | 10 | 70.0% (39.7% to 100.0%) | 9 | 88.9% | 88.9% | 19 | 5.3% (0.0% to 24.6%) |
| low_vision (few) | 9 | 66.7% | 8 | 75.0% | 50.0% | 15 | 0.0% (0.0% to 21.5%) |
| narrow_feet (few) | 9 | 77.8% | 9 | 88.9% | 55.6% | 22 | 0.0% (0.0% to 15.5%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 5 | 0.0% |
| noise_sensitive (few) | 8 | 75.0% | 7 | 85.7% | 57.1% | 14 | 0.0% (0.0% to 21.5%) |
| mouthing_toddler (few) | 7 | 42.9% | 7 | 71.4% | 85.7% | 16 | 0.0% (0.0% to 21.5%) |
| big_head (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 8 | 37.5% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 10 | 0.0% (0.0% to 27.8%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 9 | 11.1% |
| wrist_injury (few) | 0 | - | 0 | - | - | 6 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 7,978 | 147 | 0.947 (0.930 to 0.962) | 55.8% (47.1% to 64.1%) | 1.0% (0.8% to 1.2%) |
| twins | 1,469 | 734 | 0.931 (0.917 to 0.943) | 72.3% (69.0% to 75.5%) | 3.0% (1.8% to 4.5%) |

### What the photos add

Everyday orders with a photo in view, 3,256: ranking score 0.760 (0.741 to 0.777) with photos, 0.770 (0.752 to 0.786) without, difference -0.010 (-0.016 to -0.004).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 546 | 88.6% (85.7% to 91.2%) | 88.5% (85.5% to 91.0%) | +0.2 (-0.8 to +1.2) |
| told by photo only | 158 | 77.2% (70.1% to 83.5%) | 58.2% (50.4% to 65.8%) | +19.0 (+12.1 to +25.9) |
| told in words and by photo | 30 | 93.3% (78.7% to 100.0%) | 93.3% (78.7% to 100.0%) | +0.0 (-13.1 to +13.1) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 199 | 156 | +0.00 (-0.11 to +0.11) | +0.02 (-0.08 to +0.11) | -0.03 (-0.12 to +0.07) |
| twins, over or somebody else's, against all others | 199 | 535 | -0.09 (-0.19 to -0.01) | -0.06 (-0.14 to +0.01) | -0.10 (-0.17 to -0.03) |
| twins, over | 104 | 156 | -0.03 (-0.16 to +0.10) | +0.05 (-0.05 to +0.15) | -0.03 (-0.12 to +0.07) |
| twins, somebody else's | 95 | 156 | +0.04 (-0.10 to +0.18) | -0.02 (-0.14 to +0.09) | -0.03 (-0.15 to +0.08) |
| twins, no problem with this product | 379 | 156 | +0.13 (+0.03 to +0.23) | +0.11 (+0.02 to +0.20) | +0.10 (+0.00 to +0.19) |
| everyday, any | 646 | 6972 | +0.08 (+0.01 to +0.14) | +0.04 (-0.01 to +0.09) | +0.04 (-0.00 to +0.09) |
| everyday, over | 25 | 6972 | +0.12 (-0.14 to +0.37) | +0.21 (+0.01 to +0.41) | +0.16 (-0.00 to +0.33) |
| everyday, no problem with this product | 625 | 6972 | +0.08 (+0.02 to +0.14) | +0.04 (-0.01 to +0.09) | +0.04 (-0.01 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 9,877 | 0 | 0 | 68,941,452 | 5,278 | 41,510 | 0.63 |
| test | tables | 9,879 | 0 | 0 | 41,259,568 | 3,289 | 25,240 | 0.48 |
| test | no_photos | 3,844 | 0 | 0 | 35,134,984 | 7,854 | 39,870 | 0.58 |
| past | messy | 5,060 | 0 | 0 | 21,355,249 | 3,170 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KGQBVNCNXGW | Women's Button-Front Knit Top, 3/4 Sleeve | 14% | 21% | 46% | 25% | 49% | no |
| Twins: told by photo only | K6FRS63PH64 | Ergonomic Mesh Office Chair with Headrest | 20% | 19% | 30% | 19% | 43% | no |
| Twins: told something that is no problem with this product | K4RR2DQMQG6 | Silk Tie and Pocket Square Set | 15% | 14% | 20% | 15% | 20% | no |
| Twins: told only old news or somebody else's problem | KTV9VXQK3B3 | Electric Standing Desk, 55 x 28 in | 13% | 12% | 15% | 13% | 4% | no |
| Twins: told nothing on the subject | K3HGKNNVYK6 | Wireless All-in-One Inkjet Printer | 10% | 9% | 15% | 9% | 6% | no |
| Everyday: runs into something told in words | K6KN7EJ967T | Men's Piqué Polo Shirt | 29% | 35% | 39% | 36% | 57% | yes |
| Everyday: runs into something a photo showed | KBMQFGM5AJE | Gold-Tone Hoop Earrings, 3 Pairs | 6% | 6% | 37% | 8% | 16% | no |
| Everyday: runs into something never told | KH4PA9BCMZ8 | Women's Half-Zip Fleece Pullover | 33% | 31% | 28% | 29% | 60% | yes |
| Everyday: a false lead | KSJC5Y5BP28 | Men's Corduroy Overshirt | 33% | 25% | 13% | 23% | 67% | yes |
| Everyday: runs into nothing and came back | K7B67PMJC46 | Doorway Pull-Up Bar | 14% | 16% | 20% | 16% | 85% | yes |
| Everyday: runs into nothing and was kept | K8ZBACWQYZV | Nonstick Griddle Pan, 11 in | 13% | 12% | 11% | 12% | 24% | no |
| All test orders: the customer told a fact while being denied a return | K2DC4HMRVAP | Women's Lightweight Puffer Vest | 16% | 24% | 26% | 26% | 30% | no |
