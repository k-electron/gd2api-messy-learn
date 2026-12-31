# Report: live-test

> **PROVISIONAL: 8,831 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 4,549 of 9,410 past orders.**

Made 2026-12-31 07:25 UTC from 8,831 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.089 to -0.072), n = 7,514 of 3,361 customers<br>What M1 can show is limited: 144 of these orders (1.9% (1.6% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.017) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.089 to -0.072), n = 7,514 of 3,361 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 7,514 of 3,361 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.002). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.030 to -0.019), n = 7,514 of 3,361 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.3% (84.2% to 90.0%), n = 520<br>Google minus GBM, hard twins: right twins +8.5 (+4.5 to +12.5) points, n = 520<br>Hard pairs whose other customer told of something harmless here, 342: Google 85.7% (81.6% to 89.2%), GBM 77.8% (73.1% to 81.9%).<br>Hard pairs whose other customer told of something over, and said so, 90: Google 91.1% (83.4% to 96.7%), GBM 80.0% (70.6% to 87.8%).<br>Of these, an agent answered that it does not stand in the way, 48: Google 89.6% (77.8% to 97.9%), GBM 72.9% (59.0% to 83.4%).<br>Of these, an agent did not answer that it does not stand in the way, 42: Google 92.9% (81.0% to 100.0%), GBM 88.1% (75.0% to 97.6%).<br>Hard pairs whose other customer told of somebody else's problem, 88: Google 89.8% (81.7% to 95.5%), GBM 81.8% (72.5% to 89.8%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.1 to 3.7) points, n = 7,514 of 3,361 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.1 to +3.7) points, n = 7,514 of 3,361 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 81.5% (72.4% to 89.1%), n = 92<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 66.3% (56.2% to 76.1%), n = 92<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +15.2 (+7.3 to +23.9) points, n = 92<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 92 pairs: 81.5% (72.4% to 89.1%) with photos, 66.3% (56.2% to 76.1%) without. The photos move Google from the wrong customer to the right one in 15 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 58 pairs remain without the 34 in which a customer's words describe another view than the picture: 79.3% (67.2% to 89.7%) with photos, 62.1% (49.2% to 74.1%) without. The photos move Google from the wrong customer to the right one in 11 pairs and from the right one to the wrong one in 1.<br>All 101 hard pairs told by photo only: 83.2% (74.7% to 90.1%) with photos, 68.3% (58.7% to 77.2%) without. The photos move Google from the wrong customer to the right one in 16 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 54.5% (44.8% to 63.8%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.018 (-0.138 to 0.100), n = 138 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.000 (-0.002 to +0.002), n = 7,514 of 3,361 customers<br>The gain is too small to matter. |

## Everyday orders: 7,514, of 3,361 customers

Orders of one customer are alike, so they tell as much as 5,089 independent orders would about the true odds, and as 6,924 about what came back.

14.1% (13.3% to 14.9%) came back. Saying that of every order would give a log loss of 0.407 (0.393 to 0.421).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.828 (0.819 to 0.837) | 0.745 (0.730 to 0.761) | 0.359 (0.345 to 0.373) | 0.4 (0.3 to 0.7) | +0.4 (+0.1 to +0.7) |
| GBM | 0.837 (0.829 to 0.846) | 0.749 (0.734 to 0.765) | 0.357 (0.343 to 0.371) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google | 0.757 (0.745 to 0.768) | 0.723 (0.707 to 0.740) | 0.377 (0.364 to 0.391) | 3.4 (3.1 to 3.7) | +3.4 (+3.1 to +3.7) |
| GBM + Google | 0.836 (0.828 to 0.845) | 0.749 (0.734 to 0.765) | 0.357 (0.343 to 0.371) | 0.5 (0.4 to 0.8) | +0.1 (-0.2 to +0.3) |
| GBM, same formula without Google | 0.837 (0.829 to 0.846) | 0.749 (0.734 to 0.765) | 0.357 (0.343 to 0.371) | 0.4 (0.3 to 0.7) | -0.1 (-0.4 to +0.2) |
| GBM, tables only | 0.837 (0.829 to 0.846) | 0.747 (0.732 to 0.762) | 0.358 (0.344 to 0.372) | 0.4 (0.3 to 0.7) | +0.4 (+0.1 to +0.6) |
| GBM told the facts by hand | 0.839 (0.830 to 0.848) | 0.752 (0.737 to 0.768) | 0.355 (0.341 to 0.369) | 0.4 (0.3 to 0.7) | +0.2 (-0.1 to +0.5) |
| Google, tables only | 0.781 (0.770 to 0.792) | 0.727 (0.711 to 0.744) | 0.368 (0.354 to 0.382) | 1.2 (1.0 to 1.5) | +1.1 (+0.8 to +1.4) |
| Average of GBM and Google | 0.813 (0.803 to 0.823) | 0.741 (0.725 to 0.756) | 0.362 (0.349 to 0.376) | 1.8 (1.5 to 2.1) | +1.8 (+1.5 to +2.1) |
| The product's past return rate | 0.764 (0.753 to 0.776) | 0.720 (0.704 to 0.736) | 0.369 (0.355 to 0.384) | 0.3 (0.2 to 0.7) | +0.1 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.795 to 0.824) | 0.318 (0.304 to 0.331) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.013 to -0.007) | -0.004 (-0.007 to -0.001) | +0.002 (+0.000 to +0.003) |
| Regression minus Google | +0.071 (+0.063 to +0.080) | +0.022 (+0.013 to +0.029) | -0.019 (-0.023 to -0.013) |
| Regression minus GBM + Google | -0.009 (-0.012 to -0.005) | -0.004 (-0.008 to -0.000) | +0.002 (+0.000 to +0.003) |
| GBM minus Google | +0.081 (+0.072 to +0.089) | +0.026 (+0.018 to +0.033) | -0.021 (-0.025 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | -0.000 (-0.002 to +0.001) | -0.000 (-0.001 to +0.001) |
| Google minus GBM + Google | -0.080 (-0.087 to -0.072) | -0.026 (-0.032 to -0.019) | +0.020 (+0.016 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.6% (14.8% to 16.3%) | 27.9% (27.0% to 28.9%) | 46.2% (45.1% to 47.3%) |
| GBM | 16.3% (15.5% to 17.1%) | 28.5% (27.5% to 29.5%) | 47.1% (46.1% to 48.3%) |
| Google | 14.0% (13.3% to 14.9%) | 26.1% (24.9% to 27.1%) | 43.6% (42.5% to 44.8%) |
| GBM + Google | 16.2% (15.5% to 17.0%) | 28.5% (27.4% to 29.5%) | 47.1% (46.0% to 48.2%) |
| GBM, same formula without Google | 16.3% (15.5% to 17.1%) | 28.5% (27.5% to 29.5%) | 47.1% (46.1% to 48.3%) |
| GBM, tables only | 16.0% (15.2% to 16.7%) | 28.1% (27.1% to 29.1%) | 46.7% (45.5% to 47.8%) |
| GBM told the facts by hand | 16.8% (16.0% to 17.6%) | 28.7% (27.8% to 29.7%) | 47.4% (46.3% to 48.4%) |
| Google, tables only | 15.0% (14.2% to 15.8%) | 26.2% (25.1% to 27.2%) | 44.4% (43.2% to 45.5%) |
| Average of GBM and Google | 15.8% (14.9% to 16.5%) | 27.5% (26.5% to 28.5%) | 46.2% (45.0% to 47.2%) |
| The product's past return rate | 13.1% (12.3% to 14.0%) | 24.0% (22.9% to 25.0%) | 42.7% (41.5% to 44.0%) |
| True odds (the ceiling) | 24.9% (24.3% to 25.5%) | 39.0% (38.2% to 39.8%) | 56.5% (55.8% to 57.3%) |

## Twin orders: 1,317, of 1,317 customers

25.1% (22.9% to 27.2%) came back. Saying that of every order would give a log loss of 0.563 (0.540 to 0.587).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.534 (0.498 to 0.565) | 0.631 (0.598 to 0.663) | 0.572 (0.537 to 0.610) | 8.4 (7.9 to 9.1) | -8.4 (-9.0 to -7.8) |
| GBM | 0.668 (0.640 to 0.694) | 0.673 (0.640 to 0.705) | 0.541 (0.509 to 0.576) | 6.6 (6.1 to 7.2) | -6.6 (-7.2 to -6.1) |
| Google | 0.654 (0.625 to 0.683) | 0.668 (0.634 to 0.700) | 0.599 (0.570 to 0.632) | 8.8 (7.9 to 10.0) | +8.6 (+7.4 to +9.9) |
| GBM + Google | 0.732 (0.707 to 0.754) | 0.693 (0.660 to 0.725) | 0.524 (0.494 to 0.557) | 5.0 (4.4 to 5.6) | -5.0 (-5.6 to -4.4) |
| GBM, same formula without Google | 0.668 (0.640 to 0.694) | 0.673 (0.640 to 0.705) | 0.543 (0.510 to 0.578) | 7.1 (6.6 to 7.7) | -7.1 (-7.7 to -6.6) |
| GBM, tables only | 0.540 (0.504 to 0.571) | 0.628 (0.595 to 0.660) | 0.575 (0.539 to 0.614) | 8.7 (8.2 to 9.4) | -8.7 (-9.3 to -8.2) |
| GBM told the facts by hand | 0.794 (0.773 to 0.813) | 0.716 (0.683 to 0.747) | 0.507 (0.480 to 0.536) | 1.4 (1.0 to 2.1) | -1.4 (-2.0 to -0.8) |
| Google, tables only | 0.533 (0.495 to 0.568) | 0.629 (0.596 to 0.661) | 0.572 (0.537 to 0.609) | 7.0 (6.4 to 7.8) | -6.6 (-7.2 to -5.9) |
| Average of GBM and Google | 0.704 (0.677 to 0.729) | 0.686 (0.653 to 0.718) | 0.524 (0.499 to 0.552) | 2.7 (2.0 to 3.5) | +1.0 (+0.2 to +1.8) |
| The product's past return rate | 0.487 (0.451 to 0.520) | 0.610 (0.577 to 0.641) | 0.581 (0.545 to 0.620) | 8.8 (8.2 to 9.4) | -8.8 (-9.4 to -8.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.776 (0.748 to 0.805) | 0.469 (0.441 to 0.499) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.135 (-0.152 to -0.119) | -0.041 (-0.056 to -0.026) | +0.031 (+0.023 to +0.039) |
| Regression minus Google | -0.120 (-0.159 to -0.083) | -0.037 (-0.071 to -0.005) | -0.027 (-0.064 to +0.011) |
| Regression minus GBM + Google | -0.198 (-0.218 to -0.177) | -0.062 (-0.080 to -0.043) | +0.048 (+0.036 to +0.059) |
| GBM minus Google | +0.015 (-0.018 to +0.046) | +0.004 (-0.025 to +0.032) | -0.058 (-0.091 to -0.025) |
| GBM minus GBM + Google | -0.063 (-0.072 to -0.056) | -0.021 (-0.029 to -0.013) | +0.017 (+0.012 to +0.022) |
| Google minus GBM + Google | -0.078 (-0.105 to -0.051) | -0.025 (-0.047 to -0.002) | +0.075 (+0.046 to +0.104) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.0% (7.9% to 9.9%) | 17.4% (16.0% to 18.8%) | 31.2% (29.5% to 32.8%) |
| GBM | 10.0% (9.2% to 11.0%) | 20.1% (18.7% to 21.5%) | 36.2% (34.5% to 37.6%) |
| Google | 8.4% (7.4% to 9.2%) | 17.4% (16.0% to 18.5%) | 31.9% (30.4% to 33.6%) |
| GBM + Google | 11.6% (10.6% to 12.4%) | 20.6% (19.5% to 22.0%) | 37.2% (35.9% to 38.8%) |
| GBM, same formula without Google | 10.0% (9.2% to 11.0%) | 20.1% (18.7% to 21.5%) | 36.2% (34.5% to 37.6%) |
| GBM, tables only | 8.8% (7.9% to 9.8%) | 17.4% (16.0% to 18.9%) | 31.6% (29.9% to 33.4%) |
| GBM told the facts by hand | 11.6% (10.8% to 12.5%) | 22.9% (21.8% to 23.9%) | 39.7% (38.2% to 41.1%) |
| Google, tables only | 8.3% (7.3% to 9.4%) | 17.3% (16.0% to 18.8%) | 32.4% (30.7% to 34.1%) |
| Average of GBM and Google | 11.4% (10.4% to 12.2%) | 19.8% (18.6% to 21.1%) | 34.4% (32.7% to 35.8%) |
| The product's past return rate | 8.6% (8.0% to 9.3%) | 16.5% (15.6% to 17.4%) | 30.0% (28.8% to 31.4%) |
| True odds (the ceiling) | 14.6% (14.1% to 15.1%) | 26.7% (25.9% to 27.4%) | 46.2% (45.1% to 47.2%) |

## Twins: 658 pairs, 520 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 520 | All pairs, 658 | The other customer told something that is no problem with this product, 342 | The other customer told only of something that is over, and said so, 90 | The other customer told only of somebody else's problem, 88 | The other customer told nothing on the subject, 138 |
|---|---|---|---|---|---|---|
| Regression | 54.6% (50.3% to 59.0%) | 51.1% (47.1% to 54.9%) | 54.7% (49.1% to 59.9%) | 54.4% (44.2% to 64.4%) | 54.5% (44.2% to 64.8%) | 37.7% (29.7% to 46.0%) |
| GBM | 78.8% (75.1% to 82.3%) | 74.0% (70.5% to 77.4%) | 77.8% (72.8% to 81.9%) | 80.0% (70.6% to 87.8%) | 81.8% (72.5% to 89.8%) | 55.8% (47.1% to 63.8%) |
| Google | 87.3% (84.2% to 90.0%) | 86.5% (83.7% to 89.1%) | 85.7% (81.6% to 89.5%) | 91.1% (83.4% to 96.7%) | 89.8% (81.7% to 95.5%) | 83.3% (76.2% to 89.1%) |
| GBM + Google | 88.1% (85.0% to 90.8%) | 85.9% (83.0% to 88.4%) | 86.6% (82.5% to 89.8%) | 88.9% (80.7% to 95.6%) | 93.2% (85.9% to 97.7%) | 77.5% (69.9% to 84.8%) |
| GBM, same formula without Google | 78.8% (75.1% to 82.3%) | 74.0% (70.5% to 77.4%) | 77.8% (72.8% to 81.9%) | 80.0% (70.6% to 87.8%) | 81.8% (72.5% to 89.8%) | 55.8% (47.1% to 63.8%) |
| GBM, tables only | 55.0% (50.6% to 59.4%) | 50.8% (46.9% to 54.6%) | 53.2% (47.9% to 58.5%) | 60.0% (49.7% to 70.0%) | 56.8% (46.4% to 67.0%) | 34.8% (26.8% to 43.0%) |
| GBM told the facts by hand | 93.8% (91.4% to 95.8%) | 93.2% (91.0% to 95.0%) | 97.1% (94.7% to 98.5%) | 76.7% (67.0% to 85.6%) | 98.9% (93.8% to 100.0%) | 90.6% (84.5% to 94.9%) |
| Google, tables only | 56.4% (51.7% to 60.6%) | 52.6% (48.6% to 56.4%) | 52.6% (47.3% to 58.2%) | 65.6% (55.3% to 75.6%) | 61.4% (50.0% to 71.6%) | 38.4% (30.4% to 46.7%) |
| Average of GBM and Google | 88.8% (85.9% to 91.3%) | 87.2% (84.5% to 89.7%) | 87.1% (83.0% to 90.6%) | 92.2% (84.8% to 97.8%) | 92.0% (84.5% to 96.6%) | 81.2% (73.8% to 87.7%) |
| The product's past return rate | 50.0% (45.7% to 54.3%) | 50.0% (46.2% to 53.8%) | 50.0% (44.7% to 55.3%) | 50.0% (39.9% to 60.1%) | 50.0% (39.8% to 60.2%) | 50.0% (41.8% to 58.2%) |
| True odds (the ceiling) | 97.9% (96.2% to 99.0%) | 97.9% (96.5% to 98.9%) | 98.5% (96.6% to 99.7%) | 98.9% (94.0% to 100.0%) | 94.3% (87.4% to 98.9%) | 97.8% (93.8% to 100.0%) |
| Google, no photos | 84.2% (80.8% to 87.3%) | 82.4% (79.3% to 85.3%) | 81.6% (77.1% to 86.0%) | 90.0% (82.1% to 96.7%) | 88.6% (80.3% to 94.3%) | 75.4% (67.5% to 82.6%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (45.9% to 54.5%) | 50.2% (46.4% to 54.0%) |
| More returns refused | 49.9% (45.6% to 54.2%) | 50.0% (46.2% to 53.8%) |
| More text by the customer | 50.9% (46.4% to 55.1%) | 50.4% (46.6% to 54.3%) |
| More conversations | 50.9% (46.6% to 55.1%) | 50.1% (46.3% to 54.0%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 144 | 0.70 (0.58 to 0.79) | 0.72 (0.60 to 0.82) | 0.38 (0.20 to 0.53) | 0.73 (0.61 to 0.82) |
| Runs into something told in words only | 122 | 0.69 (0.54 to 0.80) | 0.70 (0.56 to 0.81) | 0.34 (0.15 to 0.51) | 0.70 (0.56 to 0.81) |
| Runs into something told by photo only (few) | 3 | -1.00 | -1.00 | -1.00 | -1.00 |
| Runs into something told in words and by photo (few) | 19 | 0.63 (0.17 to 0.88) | 0.69 (0.25 to 0.92) | 0.63 (0.21 to 0.84) | 0.79 (0.41 to 0.96) |
| Runs into something never told | 195 | 0.72 (0.62 to 0.79) | 0.72 (0.63 to 0.80) | 0.69 (0.60 to 0.77) | 0.73 (0.63 to 0.80) |
| Runs into nothing | 7,175 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.84) |
| False lead: told, but said to be over, or no problem here | 617 | 0.84 (0.80 to 0.87) | 0.84 (0.81 to 0.87) | 0.73 (0.68 to 0.76) | 0.84 (0.80 to 0.86) |
| Last contact by email | 2,673 | 0.82 (0.80 to 0.83) | 0.83 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.84) |
| Last contact by chat | 1,858 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.74 (0.72 to 0.77) | 0.83 (0.81 to 0.84) |
| Last contact by phone | 2,983 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,271 | 0.78 (0.75 to 0.81) | 0.79 (0.77 to 0.82) | 0.74 (0.71 to 0.77) | 0.79 (0.77 to 0.82) |
| 2 or 3 conversations | 2,041 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 2,143 | 0.82 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,059 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.78 (0.75 to 0.80) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 1,509 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.85 (0.82 to 0.86) |
| Told the shop a fact while being denied a return (few) | 37 | 0.65 (0.33 to 0.83) | 0.74 (0.46 to 0.88) | 0.59 (0.27 to 0.78) | 0.73 (0.47 to 0.88) |
| Never denied a return | 6,005 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.75 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,577 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 12 | 0.61 | 0.64 | 0.78 | 0.68 |
| No approved return left unsent | 5,937 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 958 | 0.75 (0.72 to 0.78) | 0.76 (0.72 to 0.79) | 0.70 (0.66 to 0.74) | 0.76 (0.72 to 0.79) |
| Customer for a year or more | 6,556 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 463 | 0.71 (0.66 to 0.75) | 0.74 (0.69 to 0.78) | 0.62 (0.57 to 0.68) | 0.74 (0.69 to 0.78) |
| On sale for 3 months or more | 7,051 | 0.84 (0.83 to 0.84) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 4,622 | 0.82 (0.80 to 0.83) | 0.83 (0.81 to 0.84) | 0.75 (0.74 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 2,892 | 0.84 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.77 (0.75 to 0.78) | 0.85 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 603 | 75.9% (72.3% to 79.3%) | 491 | 88.2% (85.0% to 90.8%) | 81.7% (78.0% to 84.9%) |
| told by photo only | 142 | 42.2% (33.8% to 50.7%) | 139 | 79.1% (71.6% to 85.6%) | 46.0% (38.0% to 54.3%) |
| told in words and by photo | 46 | 78.3% (64.2% to 89.4%) | 28 | 92.9% (77.3% to 100.0%) | 78.6% (60.5% to 92.9%) |
| never told | 189 | 2.6% (0.5% to 6.0%) | 0 | - | - |
| told less than 3 months ago | 57 | 68.4% (55.3% to 80.0%) | 30 | 96.7% (83.3% to 100.0%) | 86.7% (70.3% to 96.7%) |
| told 3 to 12 months ago | 182 | 73.1% (66.0% to 79.6%) | 151 | 89.4% (83.5% to 94.0%) | 72.2% (64.6% to 79.5%) |
| told 1 to 2 years ago | 175 | 69.7% (62.3% to 76.6%) | 152 | 85.5% (79.1% to 90.8%) | 78.3% (71.1% to 84.9%) |
| told more than 2 years ago | 377 | 69.0% (64.1% to 73.6%) | 325 | 84.6% (80.3% to 88.1%) | 71.7% (66.6% to 76.3%) |
| told by email | 319 | 67.4% (62.0% to 72.7%) | 279 | 85.7% (81.1% to 89.6%) | 69.2% (63.5% to 74.6%) |
| told by chat | 215 | 64.6% (58.0% to 71.0%) | 168 | 85.1% (79.0% to 90.5%) | 70.2% (62.9% to 76.8%) |
| told by phone | 257 | 77.8% (72.3% to 83.0%) | 211 | 88.6% (83.6% to 92.4%) | 83.4% (77.8% to 88.6%) |
| told no fact while being denied a return | 747 | 69.9% (66.4% to 73.2%) | 619 | 86.9% (84.0% to 89.5%) | 73.7% (70.1% to 77.1%) |
| told a fact while being denied a return | 44 | 72.7% (58.1% to 86.4%) | 39 | 79.5% (64.5% to 92.3%) | 79.5% (64.5% to 92.3%) |
| told no fact about a return approved but never sent | 781 | 70.0% (66.6% to 73.2%) | 652 | 86.7% (83.8% to 89.0%) | 73.9% (70.4% to 77.3%) |
| told a fact about a return approved but never sent (few) | 10 | 70.0% | 6 | 66.7% | 83.3% |
| 1 conversation | 126 | 70.6% (62.2% to 78.6%) | 113 | 87.6% (80.3% to 92.9%) | 79.7% (71.3% to 86.7%) |
| 2 or 3 conversations | 253 | 75.9% (70.0% to 81.4%) | 233 | 85.8% (80.8% to 90.1%) | 71.7% (65.6% to 77.3%) |
| 4 to 7 conversations | 242 | 68.6% (62.4% to 74.4%) | 198 | 87.4% (82.0% to 91.9%) | 79.3% (73.1% to 84.9%) |
| 8 or more conversations | 170 | 62.9% (55.0% to 70.4%) | 114 | 85.1% (77.4% to 91.2%) | 64.0% (54.9% to 72.8%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 63 | 9.5% (3.2% to 19.3%) | 38 | 68.4% (52.5% to 84.2%) | 86.8% (72.7% to 97.4%) | 128 | 1.6% (0.0% to 8.3%) |
| petite | 60 | 58.3% (45.6% to 70.1%) | 44 | 86.4% (73.3% to 95.5%) | 68.2% (53.4% to 81.8%) | 66 | 12.1% (4.6% to 22.2%) |
| tall | 53 | 62.3% (48.1% to 74.5%) | 36 | 83.3% (68.1% to 94.4%) | 72.2% (56.0% to 86.1%) | 45 | 2.2% (0.0% to 11.6%) |
| iphone_home | 44 | 77.3% (63.0% to 88.6%) | 39 | 87.2% (73.3% to 97.4%) | 94.9% (83.1% to 100.0%) | 59 | 1.7% (0.0% to 9.0%) |
| hates_assembly | 41 | 53.7% (36.6% to 68.3%) | 40 | 75.0% (59.8% to 87.5%) | 67.5% (52.0% to 80.0%) | 14 | 0.0% (0.0% to 21.5%) |
| hates_synthetics | 35 | 71.4% (54.8% to 86.1%) | 29 | 93.1% (78.0% to 100.0%) | 86.2% (69.4% to 96.5%) | 90 | 4.4% (1.0% to 11.0%) |
| android_home | 32 | 90.6% (75.8% to 100.0%) | 29 | 96.5% (82.8% to 100.0%) | 96.5% (82.8% to 100.0%) | 47 | 0.0% (0.0% to 7.6%) |
| no_apps | 31 | 93.5% (79.3% to 100.0%) | 31 | 100.0% (89.0% to 100.0%) | 96.8% (83.8% to 100.0%) | 19 | 5.3% (0.0% to 24.6%) |
| wool_itch | 31 | 93.5% (79.3% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 56.5% (36.8% to 78.3%) | 69 | 1.5% (0.0% to 7.8%) |
| wide_feet (few) | 29 | 100.0% (88.3% to 100.0%) | 23 | 91.3% (73.2% to 100.0%) | 65.2% (44.9% to 82.6%) | 37 | 8.1% (0.0% to 21.4%) |
| sleeps_hot (few) | 24 | 95.8% (79.8% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 78.3% (58.1% to 91.3%) | 14 | 7.1% (0.0% to 31.5%) |
| tiny_counter (few) | 24 | 62.5% (41.7% to 79.2%) | 23 | 73.9% (53.5% to 91.3%) | 69.6% (49.1% to 87.0%) | 26 | 0.0% (0.0% to 12.9%) |
| low_sugar (few) | 22 | 86.4% (66.7% to 100.0%) | 17 | 100.0% (81.6% to 100.0%) | 64.7% (41.2% to 88.2%) | 16 | 0.0% (0.0% to 20.4%) |
| vegan (few) | 22 | 95.5% (78.2% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 100.0% (79.6% to 100.0%) | 35 | 8.6% (0.0% to 22.4%) |
| helps_parent (few) | 21 | 9.5% (0.0% to 28.9%) | 19 | 57.9% (36.3% to 79.0%) | 52.6% (31.6% to 73.7%) | 36 | 0.0% (0.0% to 10.4%) |
| no_drilling (few) | 20 | 100.0% (83.9% to 100.0%) | 18 | 94.4% (74.2% to 100.0%) | 72.2% (49.1% to 94.4%) | 21 | 0.0% (0.0% to 15.5%) |
| partner_vetoes (few) | 20 | 40.0% (20.0% to 63.2%) | 12 | 91.7% (64.6% to 100.0%) | 66.7% (39.1% to 91.7%) | 48 | 0.0% (0.0% to 8.4%) |
| between_sizes (few) | 19 | 73.7% (51.2% to 89.5%) | 16 | 81.2% (57.0% to 100.0%) | 68.8% (43.8% to 87.5%) | 66 | 13.6% (5.9% to 24.8%) |
| small_hands (few) | 18 | 83.3% (60.8% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 64.7% (41.2% to 88.2%) | 9 | 0.0% |
| induction_hob (few) | 16 | 100.0% (80.6% to 100.0%) | 15 | 100.0% (79.6% to 100.0%) | 53.3% (26.7% to 80.0%) | 22 | 0.0% (0.0% to 15.5%) |
| fragrance_sensitive (few) | 15 | 100.0% (79.6% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 58.3% (31.9% to 83.3%) | 17 | 0.0% (0.0% to 19.4%) |
| nickel_allergy (few) | 14 | 92.9% (68.5% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 41.7% (16.7% to 68.0%) | 10 | 0.0% (0.0% to 27.8%) |
| no_outdoor_space (few) | 14 | 100.0% (78.5% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 80.0% (49.0% to 100.0%) | 15 | 0.0% (0.0% to 20.4%) |
| no_plastic_food (few) | 13 | 100.0% (77.2% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 83.3% (55.2% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| back_injury (few) | 11 | 90.9% (62.3% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 60.0% (30.0% to 90.0%) | 18 | 11.1% (0.0% to 32.8%) |
| one_event (few) | 11 | 18.2% (0.0% to 47.7%) | 11 | 81.8% (52.3% to 100.0%) | 45.5% (18.2% to 72.7%) | 24 | 0.0% (0.0% to 15.5%) |
| big_dog (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 77.8% | 66.7% | 13 | 0.0% (0.0% to 24.2%) |
| gluten_free (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 88.9% | 11 | 0.0% (0.0% to 25.9%) |
| old_wiring (few) | 10 | 40.0% (10.0% to 70.0%) | 10 | 80.0% (49.0% to 100.0%) | 70.0% (39.7% to 100.0%) | 11 | 0.0% (0.0% to 25.9%) |
| picky_cat (few) | 9 | 55.6% | 8 | 75.0% | 75.0% | 15 | 13.3% (0.0% to 38.7%) |
| heavy_chewer (few) | 8 | 75.0% | 8 | 100.0% | 62.5% | 14 | 7.1% (0.0% to 31.5%) |
| weak_wifi (few) | 8 | 87.5% | 8 | 75.0% | 75.0% | 4 | 0.0% |
| low_vision (few) | 7 | 71.4% | 6 | 66.7% | 50.0% | 14 | 0.0% (0.0% to 22.8%) |
| narrow_feet (few) | 7 | 71.4% | 7 | 85.7% | 42.9% | 21 | 0.0% (0.0% to 16.1%) |
| small_apartment (few) | 7 | 71.4% | 6 | 100.0% | 100.0% | 16 | 6.2% (0.0% to 28.3%) |
| mouthing_toddler (few) | 6 | 33.3% | 6 | 66.7% | 83.3% | 14 | 0.0% (0.0% to 22.8%) |
| big_head (few) | 5 | 100.0% | 5 | 100.0% | 80.0% | 4 | 0.0% |
| noise_sensitive (few) | 5 | 60.0% | 5 | 80.0% | 60.0% | 14 | 0.0% (0.0% to 21.5%) |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 7 | 42.9% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 10 | 0.0% (0.0% to 27.8%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 9 | 11.1% |
| wrist_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 7,130 | 132 | 0.948 (0.929 to 0.965) | 57.6% (48.1% to 66.4%) | 1.1% (0.8% to 1.4%) |
| twins | 1,317 | 659 | 0.928 (0.913 to 0.941) | 72.5% (69.0% to 75.9%) | 3.0% (1.8% to 4.7%) |

### What the photos add

Everyday orders with a photo in view, 2,892: ranking score 0.765 (0.746 to 0.783) with photos, 0.775 (0.756 to 0.792) without, difference -0.010 (-0.016 to -0.004).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 491 | 88.2% (85.0% to 91.0%) | 88.2% (85.0% to 91.0%) | +0.0 (-1.0 to +1.0) |
| told by photo only | 139 | 79.1% (71.6% to 85.6%) | 59.7% (51.4% to 67.6%) | +19.4 (+12.2 to +26.6) |
| told in words and by photo (few) | 28 | 92.9% (77.3% to 100.0%) | 92.9% (77.3% to 100.0%) | +0.0 (-13.9 to +13.9) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 178 | 138 | -0.02 (-0.15 to +0.10) | +0.02 (-0.08 to +0.11) | -0.03 (-0.13 to +0.06) |
| twins, over or somebody else's, against all others | 178 | 480 | -0.10 (-0.21 to -0.01) | -0.06 (-0.14 to +0.02) | -0.10 (-0.18 to -0.03) |
| twins, over | 90 | 138 | -0.06 (-0.20 to +0.10) | +0.05 (-0.07 to +0.15) | -0.04 (-0.15 to +0.06) |
| twins, somebody else's | 88 | 138 | +0.03 (-0.11 to +0.19) | -0.01 (-0.14 to +0.11) | -0.03 (-0.15 to +0.10) |
| twins, no problem with this product | 342 | 138 | +0.12 (+0.02 to +0.23) | +0.10 (+0.02 to +0.20) | +0.09 (+0.01 to +0.18) |
| everyday, any | 574 | 6235 | +0.10 (+0.03 to +0.15) | +0.05 (+0.00 to +0.10) | +0.05 (+0.00 to +0.10) |
| everyday, over | 21 | 6235 | +0.04 (-0.23 to +0.30) | +0.22 (-0.02 to +0.46) | +0.16 (-0.05 to +0.35) |
| everyday, no problem with this product | 556 | 6235 | +0.10 (+0.04 to +0.16) | +0.05 (+0.00 to +0.10) | +0.05 (+0.00 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 8,833 | 0 | 0 | 61,637,018 | 5,277 | 41,510 | 0.63 |
| test | tables | 8,833 | 0 | 0 | 36,896,476 | 3,297 | 25,240 | 0.48 |
| test | no_photos | 3,416 | 0 | 0 | 31,199,453 | 7,844 | 39,870 | 0.58 |
| past | messy | 4,549 | 0 | 0 | 19,215,657 | 3,177 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KVN5B3MJAZW | TV Stand for up to 65 in, Storage Cabinets | 24% | 28% | 46% | 30% | 36% | no |
| Twins: told by photo only | KC6MJ8KWT9E | Balloon Garland Kit, 110 Pieces | 21% | 24% | 31% | 24% | 59% | no |
| Twins: told something that is no problem with this product | KZGBDCEFJTA | Smartwatch for Android, 1.4 in | 25% | 19% | 20% | 19% | 10% | no |
| Twins: told only old news or somebody else's problem | KKGJVG2V6Q5 | Countertop Convection Oven, 10 Functions | 15% | 12% | 15% | 13% | 12% | no |
| Twins: told nothing on the subject | KAE85DXY9R6 | Learning Thermostat, Color Display | 17% | 17% | 16% | 17% | 10% | no |
| Everyday: runs into something told in words | KKJCQ9AR82M | OBD2 Code Reader | 11% | 14% | 38% | 18% | 54% | yes |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 28% | 31% | yes |
| Everyday: runs into something never told | K9QRFSH2DDE | Women's Snap-Front House Dress | 29% | 23% | 27% | 22% | 47% | yes |
| Everyday: a false lead | K2RV588YCY3 | Digital Kitchen Scale, 11 lb | 9% | 9% | 13% | 10% | 5% | no |
| Everyday: runs into nothing and came back | K6JGVYNKRGE | Removable Peel-and-Stick Wallpaper, 33 sq ft | 11% | 12% | 20% | 12% | 16% | yes |
| Everyday: runs into nothing and was kept | K2TYP6P7Z5K | Scented Candle Trio, Amber, Fig Leaf, Smoke | 9% | 10% | 11% | 10% | 12% | no |
| All test orders: the customer told a fact while being denied a return | KBW3CM79J4V | World Spice Collection, 20 Jars | 5% | 3% | 26% | 4% | 2% | no |
