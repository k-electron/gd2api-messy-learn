# Report: live-test

> **PROVISIONAL: 967 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 456 of 9,410 past orders.**

Made 2026-12-28 23:18 UTC from 967 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.077 (-0.102 to -0.056), n = 827 of 725 customers<br>What M1 can show is limited: 19 of these orders (2.3% (1.3% to 3.6%)) run into something the customer had told. Knowing all of that perfectly adds 0.028 (0.013 to 0.046) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.072 (-0.097 to -0.048), n = 827 of 725 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.018 (-0.029 to -0.006), n = 827 of 725 customers<br>With doubt about the formula's weights: -0.018 (-0.126 to +0.091). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.017 (-0.034 to -0.001), n = 827 of 725 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | undecided, so far | Google, hard twins: right twins 86.0% (74.7% to 93.0%), n = 57<br>Google minus GBM, hard twins: right twins +10.5 (-2.3 to +24.6) points, n = 57<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 64.9%).<br>Hard pairs whose other customer told of something harmless here, 34: Google 76.5% (60.0% to 91.2%), GBM 73.5% (56.9% to 88.2%).<br>Hard pairs whose other customer told of something over, and said so (few), 10: Google 100.0% (72.2% to 100.0%), GBM 80.0% (49.0% to 100.0%).<br>Of these, an agent answered that it does not stand in the way (few), 6: Google 100.0%, GBM 83.3%.<br>Of these, an agent did not answer that it does not stand in the way (few), 4: Google 100.0%, GBM 75.0%.<br>Hard pairs whose other customer told of somebody else's problem (few), 13: Google 100.0% (77.2% to 100.0%), GBM 76.9% (49.7% to 100.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.6 (2.8 to 4.4) points, n = 827 of 725 customers<br>Google, everyday: too high (+) or too low (-) by +3.6 (+2.7 to +4.4) points, n = 827 of 725 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 76.9% (49.7% to 100.0%), n = 13<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 76.9% (49.7% to 100.0%), n = 13<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +0.0 (-23.1 to +23.1) points, n = 13<br>Too few customers or pairs for a verdict.<br>These 13 pairs (few): 76.9% (49.7% to 100.0%) with photos, 76.9% (49.7% to 100.0%) without. The photos move Google from the wrong customer to the right one in 1 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 8 pairs (few) remain without the 5 in which a customer's words describe another view than the picture: 75.0% with photos, 87.5% without. The photos move Google from the wrong customer to the right one in 0 pairs and from the right one to the wrong one in 1.<br>All 13 hard pairs told by photo only (few): 76.9% (49.7% to 100.0%) with photos, 76.9% (49.7% to 100.0%) without. The photos move Google from the wrong customer to the right one in 1 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 50.0% (26.1% to 73.9%) of them. |
| 7 | Is it fooled by old news and other people's problems? | undecided, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.313 (-0.570 to -0.060), n = 13<br>Too few customers or pairs for a verdict. |
| 8 | Is it worth turning conversations into columns for the GBM? | undecided, so far | GBM minus GBM, tables only, everyday: ranking score +0.005 (-0.002 to +0.012), n = 827 of 725 customers |

## Everyday orders: 827, of 725 customers

Orders of one customer are alike, so they tell as much as 756 independent orders would about the true odds, and as 827 about what came back.

15.2% (12.8% to 17.7%) came back. Saying that of every order would give a log loss of 0.427 (0.385 to 0.468).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.809 (0.780 to 0.835) | 0.720 (0.674 to 0.765) | 0.389 (0.346 to 0.432) | 0.5 (0.4 to 1.5) | +0.3 (-0.4 to +1.1) |
| GBM | 0.830 (0.803 to 0.852) | 0.717 (0.671 to 0.761) | 0.391 (0.349 to 0.434) | 0.5 (0.4 to 1.4) | +0.3 (-0.4 to +1.0) |
| Google | 0.753 (0.718 to 0.783) | 0.691 (0.640 to 0.740) | 0.407 (0.367 to 0.449) | 3.6 (2.8 to 4.4) | +3.6 (+2.7 to +4.4) |
| GBM + Google | 0.812 (0.783 to 0.835) | 0.710 (0.663 to 0.756) | 0.406 (0.358 to 0.455) | 3.5 (2.9 to 4.4) | -3.1 (-4.0 to -2.3) |
| GBM, same formula without Google | 0.830 (0.803 to 0.852) | 0.717 (0.671 to 0.761) | 0.403 (0.356 to 0.451) | 3.3 (2.6 to 4.2) | -2.8 (-3.6 to -2.0) |
| GBM, tables only | 0.824 (0.797 to 0.848) | 0.714 (0.667 to 0.758) | 0.392 (0.349 to 0.435) | 0.7 (0.5 to 1.6) | +0.4 (-0.4 to +1.1) |
| GBM told the facts by hand | 0.836 (0.811 to 0.859) | 0.724 (0.680 to 0.767) | 0.388 (0.346 to 0.430) | 0.8 (0.5 to 1.7) | +0.3 (-0.5 to +1.0) |
| Google, tables only | 0.770 (0.737 to 0.798) | 0.701 (0.651 to 0.748) | 0.400 (0.357 to 0.445) | 1.9 (1.3 to 2.8) | +1.5 (+0.7 to +2.3) |
| Average of GBM and Google | 0.809 (0.780 to 0.833) | 0.707 (0.659 to 0.754) | 0.394 (0.353 to 0.436) | 1.9 (1.4 to 2.7) | +1.9 (+1.2 to +2.7) |
| The product's past return rate | 0.744 (0.710 to 0.776) | 0.705 (0.658 to 0.752) | 0.393 (0.351 to 0.437) | 1.0 (0.6 to 1.9) | +0.4 (-0.4 to +1.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.778 (0.735 to 0.818) | 0.354 (0.312 to 0.398) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.020 (-0.029 to -0.011) | +0.003 (-0.008 to +0.014) | -0.002 (-0.007 to +0.002) |
| Regression minus Google | +0.057 (+0.034 to +0.082) | +0.029 (+0.002 to +0.057) | -0.018 (-0.033 to -0.004) |
| Regression minus GBM + Google | -0.003 (-0.015 to +0.010) | +0.009 (-0.005 to +0.025) | -0.018 (-0.031 to -0.006) |
| GBM minus Google | +0.077 (+0.056 to +0.102) | +0.026 (+0.001 to +0.052) | -0.016 (-0.030 to -0.003) |
| GBM minus GBM + Google | +0.018 (+0.006 to +0.029) | +0.006 (-0.007 to +0.021) | -0.015 (-0.028 to -0.004) |
| Google minus GBM + Google | -0.059 (-0.085 to -0.037) | -0.019 (-0.045 to +0.006) | +0.001 (-0.020 to +0.020) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 14.1% (11.6% to 16.2%) | 24.5% (21.6% to 27.2%) | 42.3% (39.1% to 46.2%) |
| GBM | 13.6% (11.5% to 15.9%) | 25.3% (22.3% to 27.9%) | 44.0% (40.8% to 47.1%) |
| Google | 13.0% (10.7% to 15.7%) | 24.2% (20.9% to 27.0%) | 42.6% (39.1% to 45.8%) |
| GBM + Google | 14.6% (12.2% to 16.9%) | 24.2% (21.7% to 27.5%) | 43.0% (39.8% to 46.3%) |
| GBM, same formula without Google | 13.6% (11.5% to 15.9%) | 25.3% (22.3% to 27.9%) | 44.0% (40.8% to 47.1%) |
| GBM, tables only | 13.7% (11.5% to 15.8%) | 24.4% (21.7% to 27.5%) | 43.1% (39.6% to 46.3%) |
| GBM told the facts by hand | 14.2% (12.2% to 16.7%) | 25.7% (22.6% to 28.3%) | 44.2% (40.9% to 47.3%) |
| Google, tables only | 13.5% (11.1% to 15.7%) | 24.1% (21.2% to 27.2%) | 42.8% (39.3% to 46.0%) |
| Average of GBM and Google | 14.0% (11.6% to 16.6%) | 25.6% (22.4% to 28.4%) | 43.1% (39.9% to 46.4%) |
| The product's past return rate | 12.6% (10.2% to 15.2%) | 22.7% (19.6% to 25.6%) | 39.7% (36.2% to 42.9%) |
| True odds (the ceiling) | 23.4% (21.6% to 25.1%) | 36.9% (34.7% to 39.1%) | 55.0% (52.8% to 57.1%) |

## Twin orders: 140, of 140 customers

25.0% (18.6% to 31.4%) came back. Saying that of every order would give a log loss of 0.562 (0.492 to 0.633).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.447 (0.317 to 0.553) | 0.526 (0.416 to 0.633) | 0.621 (0.500 to 0.756) | 8.8 (7.2 to 10.6) | -8.8 (-10.5 to -7.1) |
| GBM | 0.573 (0.452 to 0.675) | 0.566 (0.448 to 0.679) | 0.597 (0.487 to 0.725) | 7.5 (5.8 to 9.2) | -7.5 (-9.2 to -5.8) |
| Google | 0.533 (0.429 to 0.630) | 0.649 (0.539 to 0.756) | 0.598 (0.503 to 0.701) | 8.9 (7.1 to 13.1) | +7.9 (+4.0 to +11.9) |
| GBM + Google | 0.393 (0.235 to 0.518) | 0.540 (0.416 to 0.650) | 0.659 (0.519 to 0.813) | 14.0 (11.9 to 16.1) | -14.0 (-16.1 to -11.9) |
| GBM, same formula without Google | 0.573 (0.452 to 0.675) | 0.566 (0.448 to 0.679) | 0.619 (0.498 to 0.759) | 12.1 (10.2 to 14.0) | -12.0 (-14.0 to -10.1) |
| GBM, tables only | 0.458 (0.331 to 0.567) | 0.517 (0.408 to 0.624) | 0.626 (0.505 to 0.764) | 9.2 (7.5 to 11.0) | -9.2 (-10.9 to -7.4) |
| GBM told the facts by hand | 0.727 (0.635 to 0.799) | 0.624 (0.516 to 0.734) | 0.546 (0.463 to 0.645) | 3.3 (2.0 to 5.1) | -2.4 (-4.1 to -0.7) |
| Google, tables only | 0.461 (0.338 to 0.564) | 0.535 (0.419 to 0.654) | 0.609 (0.492 to 0.740) | 7.8 (6.4 to 10.0) | -7.8 (-9.6 to -6.0) |
| Average of GBM and Google | 0.581 (0.479 to 0.673) | 0.640 (0.528 to 0.745) | 0.545 (0.464 to 0.637) | 4.4 (3.0 to 7.2) | +0.2 (-2.4 to +2.8) |
| The product's past return rate | 0.430 (0.315 to 0.534) | 0.543 (0.438 to 0.644) | 0.608 (0.491 to 0.738) | 8.7 (7.0 to 10.5) | -8.7 (-10.5 to -7.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.783 (0.693 to 0.867) | 0.464 (0.385 to 0.555) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.127 (-0.188 to -0.078) | -0.040 (-0.087 to +0.001) | +0.025 (+0.005 to +0.046) |
| Regression minus Google | -0.086 (-0.226 to +0.039) | -0.123 (-0.242 to -0.014) | +0.023 (-0.101 to +0.146) |
| Regression minus GBM + Google | +0.053 (-0.010 to +0.124) | -0.014 (-0.071 to +0.037) | -0.038 (-0.073 to -0.003) |
| GBM minus Google | +0.040 (-0.074 to +0.153) | -0.084 (-0.194 to +0.019) | -0.002 (-0.114 to +0.107) |
| GBM minus GBM + Google | +0.180 (+0.122 to +0.251) | +0.026 (-0.018 to +0.076) | -0.063 (-0.105 to -0.020) |
| Google minus GBM + Google | +0.140 (+0.009 to +0.280) | +0.110 (+0.006 to +0.223) | -0.061 (-0.197 to +0.075) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 11.1% (6.2% to 14.5%) | 16.5% (12.2% to 22.0%) | 31.4% (25.6% to 36.7%) |
| GBM | 12.7% (7.8% to 15.2%) | 20.8% (15.2% to 25.0%) | 34.9% (29.4% to 40.3%) |
| Google | 6.2% (3.8% to 9.4%) | 15.3% (10.7% to 18.5%) | 30.7% (24.5% to 34.4%) |
| GBM + Google | 10.8% (7.5% to 13.7%) | 19.0% (13.1% to 23.2%) | 32.7% (26.7% to 37.4%) |
| GBM, same formula without Google | 12.7% (7.8% to 15.2%) | 20.8% (15.2% to 25.0%) | 34.9% (29.4% to 40.3%) |
| GBM, tables only | 10.0% (5.7% to 14.0%) | 16.8% (12.4% to 22.1%) | 31.3% (25.8% to 36.0%) |
| GBM told the facts by hand | 12.7% (9.5% to 15.2%) | 22.7% (18.8% to 26.1%) | 41.1% (36.2% to 45.0%) |
| Google, tables only | 10.3% (7.2% to 14.1%) | 17.7% (13.8% to 22.0%) | 31.1% (25.7% to 35.1%) |
| Average of GBM and Google | 10.2% (7.1% to 13.0%) | 17.1% (13.2% to 21.0%) | 32.0% (27.0% to 36.8%) |
| The product's past return rate | 9.2% (7.3% to 10.2%) | 16.9% (12.7% to 18.8%) | 28.7% (23.9% to 31.9%) |
| True odds (the ceiling) | 14.8% (13.3% to 16.0%) | 26.8% (24.4% to 28.9%) | 45.2% (41.9% to 48.4%) |

## Twins: 70 pairs, 57 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 57 | All pairs, 70 | The other customer told something that is no problem with this product, 34 | The other customer told only of something that is over, and said so (few), 10 | The other customer told only of somebody else's problem (few), 13 | The other customer told nothing on the subject (few), 13 |
|---|---|---|---|---|---|---|
| Regression | 56.1% (42.1% to 68.4%) | 50.0% (38.6% to 61.4%) | 58.8% (42.2% to 76.5%) | 70.0% (39.7% to 90.0%) | 38.5% (15.4% to 69.2%) | 23.1% (0.0% to 50.3%) |
| GBM | 75.4% (62.9% to 86.0%) | 68.6% (57.0% to 78.6%) | 73.5% (56.9% to 88.2%) | 80.0% (49.0% to 100.0%) | 76.9% (49.7% to 100.0%) | 38.5% (15.4% to 69.2%) |
| Google | 86.0% (74.7% to 93.0%) | 82.9% (72.4% to 91.4%) | 76.5% (60.0% to 88.2%) | 100.0% (72.2% to 100.0%) | 100.0% (77.2% to 100.0%) | 69.2% (42.4% to 92.3%) |
| GBM + Google | 49.1% (36.6% to 61.7%) | 42.9% (31.4% to 54.5%) | 50.0% (32.4% to 67.7%) | 60.0% (30.0% to 90.0%) | 38.5% (15.4% to 69.2%) | 15.4% (0.0% to 42.2%) |
| GBM, same formula without Google | 75.4% (62.9% to 86.0%) | 68.6% (57.0% to 78.6%) | 73.5% (56.9% to 88.2%) | 80.0% (49.0% to 100.0%) | 76.9% (49.7% to 100.0%) | 38.5% (15.4% to 69.2%) |
| GBM, tables only | 59.7% (46.7% to 71.9%) | 52.9% (41.3% to 64.3%) | 61.8% (44.1% to 76.5%) | 70.0% (39.7% to 90.0%) | 46.2% (23.1% to 76.9%) | 23.1% (0.0% to 50.3%) |
| GBM told the facts by hand | 93.0% (83.3% to 98.2%) | 90.0% (80.8% to 95.7%) | 97.1% (85.1% to 100.0%) | 70.0% (39.7% to 90.0%) | 100.0% (77.2% to 100.0%) | 76.9% (49.7% to 100.0%) |
| Google, tables only | 61.4% (48.4% to 73.7%) | 52.9% (41.3% to 64.3%) | 58.8% (42.2% to 76.5%) | 80.0% (49.0% to 100.0%) | 53.8% (23.1% to 84.6%) | 15.4% (0.0% to 42.2%) |
| Average of GBM and Google | 89.5% (78.9% to 96.5%) | 84.3% (74.0% to 91.4%) | 82.3% (66.5% to 94.1%) | 100.0% (72.2% to 100.0%) | 100.0% (77.2% to 100.0%) | 61.5% (35.5% to 84.6%) |
| The product's past return rate | 50.0% (37.4% to 62.6%) | 50.0% (38.6% to 61.4%) | 50.0% (34.1% to 65.9%) | 50.0% (23.7% to 76.3%) | 50.0% (26.1% to 73.9%) | 50.0% (26.1% to 73.9%) |
| True odds (the ceiling) | 98.2% (90.7% to 100.0%) | 98.6% (92.3% to 100.0%) | 97.1% (85.1% to 100.0%) | 100.0% (72.2% to 100.0%) | 100.0% (77.2% to 100.0%) | 100.0% (77.2% to 100.0%) |
| Google, no photos | 86.0% (74.7% to 94.7%) | 78.6% (67.6% to 87.1%) | 76.5% (60.0% to 88.2%) | 100.0% (72.2% to 100.0%) | 100.0% (77.2% to 100.0%) | 46.2% (23.1% to 76.9%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.9% (38.3% to 63.4%) | 50.7% (39.3% to 62.1%) |
| More returns refused | 50.0% (37.4% to 62.6%) | 50.0% (38.6% to 61.4%) |
| More text by the customer, clearly above 50% | 64.9% (50.9% to 77.2%) | 62.9% (51.1% to 74.3%) |
| More conversations | 49.1% (36.6% to 61.7%) | 48.6% (37.2% to 60.1%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told (few) | 19 | 0.82 (0.46 to 0.94) | 0.88 (0.62 to 0.96) | 0.38 (-0.09 to 0.76) | 0.78 (0.46 to 0.93) |
| Runs into something told in words only (few) | 16 | 0.79 (0.35 to 0.95) | 0.86 (0.53 to 0.97) | 0.24 (-0.26 to 0.71) | 0.76 (0.34 to 0.93) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| Runs into something never told (few) | 23 | 0.80 (0.59 to 0.93) | 0.84 (0.65 to 0.93) | 0.78 (0.53 to 0.91) | 0.84 (0.66 to 0.94) |
| Runs into nothing | 785 | 0.82 (0.79 to 0.85) | 0.83 (0.81 to 0.86) | 0.75 (0.71 to 0.78) | 0.83 (0.80 to 0.85) |
| False lead: told, but said to be over, or no problem here | 59 | 0.86 (0.73 to 0.94) | 0.89 (0.76 to 0.96) | 0.76 (0.58 to 0.87) | 0.88 (0.76 to 0.95) |
| Last contact by email | 290 | 0.82 (0.77 to 0.86) | 0.83 (0.79 to 0.87) | 0.76 (0.70 to 0.81) | 0.82 (0.77 to 0.85) |
| Last contact by chat | 218 | 0.75 (0.67 to 0.82) | 0.78 (0.71 to 0.84) | 0.73 (0.65 to 0.79) | 0.77 (0.69 to 0.83) |
| Last contact by phone | 319 | 0.85 (0.81 to 0.87) | 0.86 (0.82 to 0.88) | 0.76 (0.71 to 0.81) | 0.84 (0.80 to 0.87) |
| 1 conversation | 144 | 0.71 (0.62 to 0.79) | 0.75 (0.66 to 0.82) | 0.72 (0.62 to 0.79) | 0.74 (0.66 to 0.81) |
| 2 or 3 conversations | 230 | 0.85 (0.80 to 0.89) | 0.86 (0.80 to 0.89) | 0.79 (0.72 to 0.84) | 0.85 (0.79 to 0.88) |
| 4 to 7 conversations | 238 | 0.77 (0.70 to 0.83) | 0.81 (0.75 to 0.85) | 0.70 (0.62 to 0.77) | 0.78 (0.72 to 0.83) |
| 8 or more conversations | 215 | 0.86 (0.81 to 0.90) | 0.87 (0.83 to 0.90) | 0.78 (0.71 to 0.83) | 0.84 (0.79 to 0.89) |
| Was denied a return before | 154 | 0.85 (0.78 to 0.89) | 0.86 (0.80 to 0.90) | 0.75 (0.65 to 0.82) | 0.84 (0.78 to 0.89) |
| Told the shop a fact while being denied a return (few) | 1 | - | - | - | - |
| Never denied a return | 673 | 0.80 (0.76 to 0.83) | 0.82 (0.79 to 0.85) | 0.75 (0.71 to 0.79) | 0.80 (0.76 to 0.83) |
| Had an approved return that was never sent | 181 | 0.78 (0.68 to 0.84) | 0.81 (0.73 to 0.86) | 0.77 (0.69 to 0.82) | 0.80 (0.71 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent | 646 | 0.82 (0.78 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.71 to 0.78) | 0.81 (0.78 to 0.84) |
| Customer for less than a year | 101 | 0.73 (0.60 to 0.82) | 0.74 (0.62 to 0.83) | 0.66 (0.52 to 0.77) | 0.73 (0.61 to 0.82) |
| Customer for a year or more | 726 | 0.82 (0.79 to 0.85) | 0.84 (0.81 to 0.86) | 0.77 (0.73 to 0.80) | 0.82 (0.79 to 0.85) |
| On sale for less than 3 months | 55 | 0.71 (0.52 to 0.83) | 0.76 (0.60 to 0.85) | 0.62 (0.41 to 0.77) | 0.70 (0.50 to 0.84) |
| On sale for 3 months or more | 772 | 0.81 (0.78 to 0.84) | 0.83 (0.80 to 0.86) | 0.76 (0.72 to 0.79) | 0.82 (0.79 to 0.85) |
| No photo in any conversation | 522 | 0.81 (0.77 to 0.84) | 0.83 (0.79 to 0.86) | 0.74 (0.70 to 0.78) | 0.81 (0.78 to 0.84) |
| At least one photo | 305 | 0.81 (0.76 to 0.85) | 0.83 (0.78 to 0.86) | 0.76 (0.69 to 0.80) | 0.82 (0.77 to 0.86) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 64 | 81.2% (70.0% to 90.6%) | 48 | 89.6% (77.8% to 97.9%) | 79.2% (65.7% to 89.6%) |
| told by photo only (few) | 21 | 23.8% (9.4% to 45.1%) | 20 | 65.0% (43.3% to 85.0%) | 45.0% (25.0% to 65.8%) |
| told in words and by photo (few) | 4 | 50.0% | 2 | 100.0% | 50.0% |
| never told (few) | 23 | 4.3% (0.0% to 21.0%) | 0 | - | - |
| told less than 3 months ago (few) | 8 | 62.5% | 1 | 100.0% | 0.0% |
| told 3 to 12 months ago (few) | 18 | 66.7% (43.8% to 88.9%) | 16 | 75.0% (50.0% to 93.8%) | 50.0% (25.0% to 75.0%) |
| told 1 to 2 years ago (few) | 15 | 66.7% (40.0% to 93.3%) | 12 | 83.3% (55.2% to 100.0%) | 91.7% (64.6% to 100.0%) |
| told more than 2 years ago | 48 | 66.7% (52.5% to 79.2%) | 41 | 85.4% (71.6% to 95.1%) | 70.7% (55.5% to 85.4%) |
| told by email | 38 | 65.8% (49.9% to 81.6%) | 31 | 80.7% (63.7% to 93.5%) | 64.5% (46.9% to 80.7%) |
| told by chat (few) | 22 | 50.0% (27.3% to 69.3%) | 17 | 76.5% (52.7% to 94.1%) | 58.8% (35.3% to 82.3%) |
| told by phone (few) | 29 | 79.3% (61.6% to 93.1%) | 22 | 90.9% (72.2% to 100.0%) | 81.8% (61.5% to 95.5%) |
| told no fact while being denied a return | 89 | 66.3% (56.0% to 75.3%) | 70 | 82.9% (72.4% to 91.4%) | 68.6% (57.0% to 78.6%) |
| told a fact while being denied a return (few) | 0 | - | 0 | - | - |
| told no fact about a return approved but never sent | 88 | 65.9% (55.5% to 76.1%) | 69 | 82.6% (72.0% to 91.3%) | 68.1% (56.4% to 79.7%) |
| told a fact about a return approved but never sent (few) | 1 | 100.0% | 1 | 100.0% | 100.0% |
| 1 conversation (few) | 16 | 56.2% (31.2% to 81.2%) | 13 | 76.9% (46.2% to 100.0%) | 69.2% (42.4% to 92.3%) |
| 2 or 3 conversations (few) | 29 | 75.9% (57.9% to 89.7%) | 26 | 76.9% (57.7% to 92.3%) | 57.7% (38.5% to 76.9%) |
| 4 to 7 conversations (few) | 27 | 63.0% (44.2% to 81.5%) | 21 | 90.5% (71.1% to 100.0%) | 81.0% (60.0% to 95.2%) |
| 8 or more conversations (few) | 17 | 64.7% (41.2% to 88.2%) | 10 | 90.0% (59.6% to 100.0%) | 70.0% (39.7% to 100.0%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| hates_assembly (few) | 7 | 57.1% | 6 | 66.7% | 66.7% | 0 | - |
| orders_to_compare (few) | 7 | 0.0% | 4 | 100.0% | 75.0% | 10 | 0.0% (0.0% to 27.8%) |
| tall (few) | 7 | 42.9% | 5 | 80.0% | 80.0% | 2 | 0.0% |
| iphone_home (few) | 5 | 100.0% | 4 | 100.0% | 100.0% | 8 | 0.0% |
| wide_feet (few) | 5 | 100.0% | 4 | 100.0% | 75.0% | 1 | 0.0% |
| big_dog (few) | 4 | 100.0% | 4 | 75.0% | 100.0% | 2 | 0.0% |
| no_apps (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 0 | - |
| one_event (few) | 4 | 0.0% | 4 | 75.0% | 50.0% | 0 | - |
| sleeps_hot (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 1 | 0.0% |
| android_home (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| between_sizes (few) | 3 | 66.7% | 2 | 50.0% | 50.0% | 7 | 0.0% |
| low_sugar (few) | 3 | 33.3% | 0 | - | - | 0 | - |
| no_plastic_food (few) | 3 | 100.0% | 3 | 100.0% | 66.7% | 0 | - |
| petite (few) | 3 | 33.3% | 1 | 100.0% | 100.0% | 8 | 0.0% |
| tiny_counter (few) | 3 | 100.0% | 3 | 66.7% | 33.3% | 5 | 0.0% |
| fragrance_sensitive (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 0 | - |
| helps_parent (few) | 2 | 0.0% | 2 | 50.0% | 0.0% | 6 | 0.0% |
| nickel_allergy (few) | 2 | 100.0% | 2 | 50.0% | 50.0% | 2 | 0.0% |
| no_outdoor_space (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 3 | 0.0% |
| small_hands (few) | 2 | 100.0% | 2 | 50.0% | 50.0% | 1 | 0.0% |
| vegan (few) | 2 | 100.0% | 0 | - | - | 3 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| gluten_free (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 1 | 0.0% |
| hates_synthetics (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 12 | 16.7% (0.0% to 44.8%) |
| heavy_chewer (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 3 | 0.0% |
| induction_hob (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| mouthing_toddler (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| no_drilling (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 3 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 2 | 0.0% |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 1 | 0.0% |
| partner_vetoes (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 6 | 0.0% |
| small_apartment (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| weak_wifi (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| wool_itch (few) | 1 | 100.0% | 0 | - | - | 6 | 0.0% |
| back_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| low_vision (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| narrow_feet (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| narrow_stairs (few) | 0 | - | 0 | - | - | 1 | 100.0% |
| no_caffeine (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| old_tv (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| picky_cat (few) | 0 | - | 0 | - | - | 0 | - |
| sleeping_baby (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 795 | 19 | 0.933 (0.857 to 0.985) | 57.9% (36.3% to 79.0%) | 0.6% (0.1% to 1.5%) |
| twins | 140 | 70 | 0.887 (0.834 to 0.937) | 68.6% (57.0% to 78.6%) | 4.3% (0.0% to 11.9%) |

### What the photos add

Everyday orders with a photo in view, 304: ranking score 0.756 (0.697 to 0.803) with photos, 0.764 (0.707 to 0.809) without, difference -0.008 (-0.022 to +0.007).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 48 | 89.6% (77.8% to 97.9%) | 89.6% (77.8% to 97.9%) | +0.0 (-5.9 to +5.9) |
| told by photo only (few) | 20 | 65.0% (43.3% to 85.0%) | 50.0% (29.9% to 70.1%) | +15.0 (-5.4 to +35.0) |
| told in words and by photo (few) | 2 | 100.0% | 100.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 23 | 13 | -0.31 (-0.57 to -0.04) | -0.16 (-0.37 to +0.08) | -0.24 (-0.44 to -0.00) |
| twins, over or somebody else's, against all others | 23 | 47 | -0.33 (-0.60 to -0.08) | -0.14 (-0.34 to +0.05) | -0.21 (-0.42 to -0.01) |
| twins, over | 10 | 13 | -0.41 (-0.73 to -0.12) | -0.14 (-0.33 to +0.07) | -0.26 (-0.44 to -0.06) |
| twins, somebody else's | 13 | 13 | -0.24 (-0.56 to +0.08) | -0.18 (-0.43 to +0.15) | -0.22 (-0.48 to +0.12) |
| twins, no problem with this product | 34 | 13 | +0.01 (-0.27 to +0.31) | -0.04 (-0.26 to +0.19) | -0.04 (-0.26 to +0.17) |
| everyday, any | 51 | 702 | +0.21 (+0.08 to +0.36) | +0.16 (+0.02 to +0.31) | +0.15 (+0.01 to +0.30) |
| everyday, over | 0 | 702 | - | - | - |
| everyday, no problem with this product | 51 | 702 | +0.21 (+0.08 to +0.36) | +0.16 (+0.02 to +0.31) | +0.15 (+0.01 to +0.30) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 967 | 0 | 0 | 6,459,086 | 5,231 | 41,484 | 0.63 |
| test | tables | 969 | 0 | 0 | 3,902,784 | 3,242 | 22,357 | 0.47 |
| test | no_photos | 356 | 0 | 0 | 2,986,315 | 7,374 | 39,844 | 0.57 |
| past | messy | 456 | 0 | 0 | 2,008,599 | 3,368 | 26,266 | 0.52 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K85TYEAJZDR | Laundry Detergent Pods, 112 Count | 3% | 4% | 47% | 4% | 34% | yes |
| Twins: told by photo only | KDX6TPZVBC4 | Layered Bead Bracelets, Set of 5 | 10% | 9% | 23% | 7% | 44% | no |
| Twins: told something that is no problem with this product | KTA97B7NKCT | GPS Multisport Watch 2, Heart Rate, 16 Day Battery | 20% | 14% | 16% | 10% | 9% | no |
| Twins: told only old news or somebody else's problem | KKGJVG2V6Q5 | Countertop Convection Oven, 10 Functions | 15% | 12% | 15% | 10% | 12% | no |
| Twins: told nothing on the subject | K9M5DCE5HXW | Full-Motion TV Wall Mount, 32-65 in | 11% | 11% | 18% | 11% | 8% | yes |
| Everyday: runs into something told in words | KQ3MFZNPFDQ | Wool Felt Fedora | 18% | 21% | 34% | 11% | 50% | yes |
| Everyday: runs into something a photo showed | K2ZQ2PHW4RT | Women's Satin Pajama Set, Notch Collar | 9% | 11% | 9% | 8% | 27% | yes |
| Everyday: runs into something never told | K5N6VMXJBBE | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 17% | 54% | yes |
| Everyday: a false lead | KBTQ59Q38Q3 | Sterling Silver Hoop Earrings, 25 mm | 8% | 8% | 14% | 9% | 4% | no |
| Everyday: runs into nothing and came back | KV6XHPEENWC | Concert Ukulele with Gig Bag | 15% | 14% | 17% | 12% | 33% | yes |
| Everyday: runs into nothing and was kept | KMB8S4JN9WS | Lick Mat and Slow Feeder Set | 12% | 12% | 11% | 11% | 3% | no |
| All test orders: the customer told a fact while being denied a return | KR9Z4YCDCWS | Men's Side-Elastic Relaxed Pants | 20% | 23% | 38% | 12% | 27% | no |
