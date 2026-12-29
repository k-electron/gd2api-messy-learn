# Report: live-test

> **PROVISIONAL: 1,128 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 539 of 9,410 past orders.**

Made 2026-12-29 00:19 UTC from 1,128 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.077 (-0.101 to -0.057), n = 962 of 831 customers<br>What M1 can show is limited: 22 of these orders (2.3% (1.4% to 3.4%)) run into something the customer had told. Knowing all of that perfectly adds 0.025 (0.013 to 0.041) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.072 (-0.095 to -0.050), n = 962 of 831 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.032 (-0.048 to -0.017), n = 962 of 831 customers<br>With doubt about the formula's weights: -0.032 (-0.104 to +0.040). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.019 (-0.034 to -0.005), n = 962 of 831 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | undecided, so far | Google, hard twins: right twins 85.1% (74.7% to 92.5%), n = 67<br>Google minus GBM, hard twins: right twins +10.4 (-1.5 to +22.4) points, n = 67<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 64.2%).<br>Hard pairs whose other customer told of something harmless here, 39: Google 74.4% (58.9% to 87.2%), GBM 71.8% (56.2% to 84.6%).<br>Hard pairs whose other customer told of something over, and said so (few), 12: Google 100.0% (75.8% to 100.0%), GBM 83.3% (55.2% to 100.0%).<br>Of these, an agent answered that it does not stand in the way (few), 7: Google 100.0%, GBM 85.7%.<br>Of these, an agent did not answer that it does not stand in the way (few), 5: Google 100.0%, GBM 80.0%.<br>Hard pairs whose other customer told of somebody else's problem (few), 16: Google 100.0% (80.6% to 100.0%), GBM 75.0% (50.5% to 93.8%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.8 (3.0 to 4.6) points, n = 962 of 831 customers<br>Google, everyday: too high (+) or too low (-) by +3.8 (+2.9 to +4.6) points, n = 962 of 831 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 75.0% (50.0% to 93.8%), n = 16<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 68.8% (43.8% to 87.7%), n = 16<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +6.2 (-14.6 to +26.7) points, n = 16<br>Too few customers or pairs for a verdict.<br>These 16 pairs (few): 75.0% (50.0% to 93.8%) with photos, 68.8% (43.8% to 87.7%) without. The photos move Google from the wrong customer to the right one in 2 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 10 pairs (few) remain without the 6 in which a customer's words describe another view than the picture: 70.0% (39.7% to 100.0%) with photos, 70.0% (39.7% to 90.0%) without. The photos move Google from the wrong customer to the right one in 1 pairs and from the right one to the wrong one in 1.<br>All 16 hard pairs told by photo only (few): 75.0% (50.0% to 93.8%) with photos, 68.8% (43.8% to 87.7%) without. The photos move Google from the wrong customer to the right one in 2 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 50.0% (28.0% to 72.0%) of them. |
| 7 | Is it fooled by old news and other people's problems? | undecided, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.315 (-0.542 to -0.073), n = 16<br>Too few customers or pairs for a verdict. |
| 8 | Is it worth turning conversations into columns for the GBM? | undecided, so far | GBM minus GBM, tables only, everyday: ranking score +0.005 (-0.000 to +0.012), n = 962 of 831 customers |

## Everyday orders: 962, of 831 customers

Orders of one customer are alike, so they tell as much as 886 independent orders would about the true odds, and as 962 about what came back.

14.7% (12.5% to 17.0%) came back. Saying that of every order would give a log loss of 0.417 (0.378 to 0.457).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.814 (0.785 to 0.838) | 0.722 (0.675 to 0.766) | 0.377 (0.339 to 0.419) | 0.5 (0.5 to 1.5) | +0.5 (-0.2 to +1.2) |
| GBM | 0.835 (0.810 to 0.856) | 0.720 (0.673 to 0.764) | 0.379 (0.341 to 0.421) | 0.5 (0.4 to 1.4) | +0.5 (-0.2 to +1.1) |
| Google | 0.757 (0.725 to 0.786) | 0.695 (0.646 to 0.739) | 0.398 (0.361 to 0.439) | 3.8 (3.0 to 4.6) | +3.8 (+2.9 to +4.6) |
| GBM + Google | 0.803 (0.773 to 0.828) | 0.710 (0.662 to 0.754) | 0.393 (0.351 to 0.438) | 3.2 (2.6 to 4.0) | -2.7 (-3.5 to -2.0) |
| GBM, same formula without Google | 0.835 (0.810 to 0.856) | 0.720 (0.673 to 0.764) | 0.390 (0.349 to 0.434) | 3.8 (3.1 to 4.6) | -2.4 (-3.2 to -1.7) |
| GBM, tables only | 0.829 (0.803 to 0.852) | 0.717 (0.670 to 0.761) | 0.380 (0.342 to 0.422) | 0.8 (0.5 to 1.5) | +0.6 (-0.1 to +1.2) |
| GBM told the facts by hand | 0.841 (0.817 to 0.862) | 0.726 (0.678 to 0.770) | 0.376 (0.339 to 0.419) | 0.8 (0.5 to 1.6) | +0.5 (-0.2 to +1.2) |
| Google, tables only | 0.776 (0.746 to 0.802) | 0.706 (0.658 to 0.750) | 0.388 (0.349 to 0.430) | 2.0 (1.4 to 2.8) | +1.6 (+0.8 to +2.3) |
| Average of GBM and Google | 0.813 (0.787 to 0.837) | 0.710 (0.663 to 0.754) | 0.383 (0.347 to 0.423) | 2.1 (1.5 to 2.8) | +2.1 (+1.4 to +2.8) |
| The product's past return rate | 0.747 (0.715 to 0.775) | 0.703 (0.653 to 0.746) | 0.384 (0.346 to 0.425) | 0.9 (0.5 to 1.8) | +0.6 (-0.2 to +1.3) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.782 (0.741 to 0.821) | 0.344 (0.307 to 0.386) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.021 (-0.030 to -0.013) | +0.002 (-0.007 to +0.012) | -0.002 (-0.006 to +0.003) |
| Regression minus Google | +0.057 (+0.034 to +0.079) | +0.028 (+0.002 to +0.055) | -0.021 (-0.035 to -0.007) |
| Regression minus GBM + Google | +0.011 (-0.005 to +0.027) | +0.012 (-0.006 to +0.031) | -0.016 (-0.027 to -0.004) |
| GBM minus Google | +0.077 (+0.057 to +0.101) | +0.026 (+0.001 to +0.050) | -0.019 (-0.032 to -0.006) |
| GBM minus GBM + Google | +0.032 (+0.017 to +0.048) | +0.010 (-0.007 to +0.029) | -0.014 (-0.026 to -0.003) |
| Google minus GBM + Google | -0.046 (-0.070 to -0.021) | -0.016 (-0.041 to +0.011) | +0.005 (-0.014 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 14.1% (12.1% to 16.4%) | 25.4% (22.5% to 27.8%) | 43.5% (40.6% to 46.9%) |
| GBM | 14.5% (12.5% to 16.5%) | 26.2% (23.4% to 28.6%) | 45.1% (42.1% to 47.9%) |
| Google | 14.4% (12.0% to 16.2%) | 25.2% (22.4% to 28.0%) | 43.6% (40.4% to 46.5%) |
| GBM + Google | 15.2% (12.8% to 17.3%) | 25.9% (22.9% to 28.4%) | 44.5% (41.4% to 47.4%) |
| GBM, same formula without Google | 14.5% (12.5% to 16.5%) | 26.2% (23.4% to 28.6%) | 45.1% (42.1% to 47.9%) |
| GBM, tables only | 13.9% (11.9% to 16.0%) | 25.0% (22.4% to 27.8%) | 43.7% (40.9% to 47.0%) |
| GBM told the facts by hand | 15.5% (13.4% to 17.8%) | 26.4% (23.9% to 29.0%) | 45.2% (42.1% to 48.0%) |
| Google, tables only | 14.0% (11.7% to 16.0%) | 25.7% (22.8% to 28.2%) | 43.7% (40.6% to 46.6%) |
| Average of GBM and Google | 15.8% (13.2% to 17.4%) | 26.8% (23.8% to 29.1%) | 44.1% (41.2% to 47.1%) |
| The product's past return rate | 13.6% (11.2% to 15.8%) | 23.3% (20.5% to 26.0%) | 40.5% (37.3% to 43.6%) |
| True odds (the ceiling) | 23.6% (21.8% to 25.1%) | 37.1% (35.0% to 39.2%) | 55.1% (53.1% to 57.1%) |

## Twin orders: 166, of 166 customers

27.1% (21.1% to 32.5%) came back. Saying that of every order would give a log loss of 0.584 (0.525 to 0.638).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.451 (0.336 to 0.548) | 0.554 (0.464 to 0.644) | 0.640 (0.535 to 0.749) | 9.6 (8.0 to 11.3) | -9.6 (-11.1 to -8.0) |
| GBM | 0.584 (0.481 to 0.672) | 0.600 (0.506 to 0.695) | 0.609 (0.510 to 0.714) | 8.3 (6.7 to 9.9) | -8.3 (-9.9 to -6.7) |
| Google | 0.577 (0.487 to 0.662) | 0.654 (0.560 to 0.745) | 0.619 (0.528 to 0.709) | 8.3 (6.8 to 12.3) | +7.4 (+3.8 to +10.9) |
| GBM + Google | 0.332 (0.190 to 0.459) | 0.555 (0.462 to 0.647) | 0.697 (0.567 to 0.827) | 15.8 (13.8 to 17.9) | -15.8 (-17.9 to -13.8) |
| GBM, same formula without Google | 0.584 (0.481 to 0.672) | 0.600 (0.506 to 0.695) | 0.642 (0.532 to 0.751) | 13.5 (11.6 to 15.5) | -13.5 (-15.5 to -11.6) |
| GBM, tables only | 0.460 (0.341 to 0.555) | 0.550 (0.458 to 0.637) | 0.643 (0.535 to 0.752) | 10.0 (8.5 to 11.7) | -10.0 (-11.6 to -8.4) |
| GBM told the facts by hand | 0.747 (0.674 to 0.810) | 0.655 (0.564 to 0.754) | 0.555 (0.477 to 0.637) | 3.2 (2.3 to 5.1) | -3.1 (-4.7 to -1.5) |
| Google, tables only | 0.479 (0.365 to 0.569) | 0.562 (0.464 to 0.657) | 0.630 (0.523 to 0.738) | 8.2 (6.8 to 10.0) | -8.2 (-9.8 to -6.6) |
| Average of GBM and Google | 0.619 (0.535 to 0.704) | 0.654 (0.566 to 0.746) | 0.562 (0.487 to 0.642) | 4.7 (3.2 to 7.3) | -0.4 (-2.9 to +1.8) |
| The product's past return rate | 0.429 (0.322 to 0.523) | 0.567 (0.482 to 0.650) | 0.629 (0.528 to 0.738) | 9.8 (8.1 to 11.6) | -9.8 (-11.6 to -8.1) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.784 (0.703 to 0.857) | 0.478 (0.406 to 0.554) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.134 (-0.186 to -0.086) | -0.046 (-0.087 to -0.009) | +0.030 (+0.011 to +0.052) |
| Regression minus Google | -0.126 (-0.244 to -0.012) | -0.100 (-0.206 to +0.002) | +0.021 (-0.093 to +0.136) |
| Regression minus GBM + Google | +0.118 (+0.044 to +0.199) | -0.001 (-0.053 to +0.049) | -0.058 (-0.094 to -0.022) |
| GBM minus Google | +0.008 (-0.096 to +0.113) | -0.054 (-0.152 to +0.037) | -0.009 (-0.111 to +0.091) |
| GBM minus GBM + Google | +0.252 (+0.182 to +0.343) | +0.045 (-0.005 to +0.099) | -0.088 (-0.134 to -0.043) |
| Google minus GBM + Google | +0.244 (+0.112 to +0.381) | +0.099 (-0.001 to +0.209) | -0.078 (-0.208 to +0.048) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 11.2% (7.6% to 13.2%) | 18.8% (14.0% to 22.3%) | 31.2% (26.4% to 35.0%) |
| GBM | 11.7% (9.3% to 14.0%) | 20.9% (17.6% to 24.8%) | 34.7% (30.1% to 39.7%) |
| Google | 6.6% (4.5% to 10.5%) | 16.7% (12.0% to 19.3%) | 29.8% (25.8% to 34.9%) |
| GBM + Google | 9.9% (6.7% to 12.3%) | 17.8% (14.1% to 21.8%) | 31.1% (27.1% to 36.2%) |
| GBM, same formula without Google | 11.7% (9.3% to 14.0%) | 20.9% (17.6% to 24.8%) | 34.7% (30.1% to 39.7%) |
| GBM, tables only | 10.2% (7.3% to 13.0%) | 18.5% (14.1% to 22.3%) | 30.2% (26.6% to 35.4%) |
| GBM told the facts by hand | 13.5% (11.1% to 14.7%) | 23.7% (20.4% to 26.2%) | 40.2% (36.1% to 43.5%) |
| Google, tables only | 10.4% (7.6% to 13.0%) | 19.6% (15.7% to 22.6%) | 31.0% (27.0% to 35.7%) |
| Average of GBM and Google | 11.7% (8.2% to 13.7%) | 17.3% (14.1% to 21.6%) | 31.4% (27.5% to 36.9%) |
| The product's past return rate | 8.7% (7.4% to 10.2%) | 16.5% (13.8% to 18.4%) | 28.6% (25.4% to 32.1%) |
| True odds (the ceiling) | 14.4% (13.1% to 15.4%) | 26.5% (24.4% to 28.3%) | 45.7% (42.9% to 48.4%) |

## Twins: 83 pairs, 67 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 67 | All pairs, 83 | The other customer told something that is no problem with this product, 39 | The other customer told only of something that is over, and said so (few), 12 | The other customer told only of somebody else's problem (few), 16 | The other customer told nothing on the subject (few), 16 |
|---|---|---|---|---|---|---|
| Regression | 58.2% (46.3% to 69.3%) | 51.8% (41.0% to 62.6%) | 61.5% (45.9% to 76.9%) | 66.7% (39.1% to 91.7%) | 43.8% (18.8% to 68.8%) | 25.0% (6.2% to 50.0%) |
| GBM | 74.6% (62.7% to 83.6%) | 68.7% (58.1% to 78.3%) | 71.8% (56.2% to 84.6%) | 83.3% (55.2% to 100.0%) | 75.0% (50.5% to 93.8%) | 43.8% (18.8% to 68.8%) |
| Google | 85.1% (74.7% to 92.5%) | 83.1% (73.7% to 90.4%) | 74.4% (58.9% to 87.2%) | 100.0% (75.8% to 100.0%) | 100.0% (80.6% to 100.0%) | 75.0% (50.5% to 93.8%) |
| GBM + Google | 47.8% (35.8% to 59.7%) | 42.2% (31.3% to 53.0%) | 48.7% (33.3% to 64.1%) | 66.7% (39.1% to 91.7%) | 31.2% (12.5% to 56.2%) | 18.8% (0.0% to 43.0%) |
| GBM, same formula without Google | 74.6% (62.7% to 83.6%) | 68.7% (58.1% to 78.3%) | 71.8% (56.2% to 84.6%) | 83.3% (55.2% to 100.0%) | 75.0% (50.5% to 93.8%) | 43.8% (18.8% to 68.8%) |
| GBM, tables only | 58.2% (46.3% to 70.2%) | 51.8% (41.0% to 62.6%) | 59.0% (43.4% to 74.4%) | 66.7% (39.1% to 91.7%) | 50.0% (25.0% to 75.0%) | 25.0% (6.2% to 50.0%) |
| GBM told the facts by hand | 94.0% (85.6% to 98.5%) | 90.4% (82.1% to 96.4%) | 97.4% (86.8% to 100.0%) | 75.0% (46.8% to 100.0%) | 100.0% (80.6% to 100.0%) | 75.0% (50.5% to 93.8%) |
| Google, tables only | 62.7% (50.7% to 73.3%) | 54.2% (43.4% to 65.1%) | 56.4% (41.0% to 71.8%) | 83.3% (55.2% to 100.0%) | 62.5% (37.5% to 81.5%) | 18.8% (0.0% to 43.0%) |
| Average of GBM and Google | 89.5% (80.0% to 95.5%) | 84.3% (75.0% to 91.6%) | 82.0% (67.3% to 92.3%) | 100.0% (75.8% to 100.0%) | 100.0% (80.6% to 100.0%) | 62.5% (37.5% to 87.5%) |
| The product's past return rate | 50.0% (38.4% to 61.6%) | 50.0% (39.5% to 60.5%) | 50.0% (35.0% to 65.0%) | 50.0% (25.4% to 74.6%) | 50.0% (28.0% to 72.0%) | 50.0% (28.0% to 72.0%) |
| True odds (the ceiling) | 98.5% (92.0% to 100.0%) | 98.8% (93.5% to 100.0%) | 97.4% (86.8% to 100.0%) | 100.0% (75.8% to 100.0%) | 100.0% (80.6% to 100.0%) | 100.0% (80.6% to 100.0%) |
| Google, no photos | 83.6% (72.9% to 92.5%) | 75.9% (65.7% to 85.5%) | 71.8% (56.2% to 84.6%) | 100.0% (75.8% to 100.0%) | 100.0% (80.6% to 100.0%) | 43.8% (18.8% to 68.8%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.7% (39.1% to 62.4%) | 50.6% (40.1% to 61.1%) |
| More returns refused | 50.0% (38.4% to 61.6%) | 50.0% (39.5% to 60.5%) |
| More text by the customer, clearly above 50% | 64.2% (52.2% to 76.1%) | 61.5% (50.6% to 72.3%) |
| More conversations | 50.0% (38.4% to 61.6%) | 49.4% (38.9% to 59.9%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told (few) | 22 | 0.83 (0.60 to 0.94) | 0.88 (0.66 to 0.95) | 0.46 (0.03 to 0.78) | 0.77 (0.47 to 0.90) |
| Runs into something told in words only (few) | 19 | 0.82 (0.53 to 0.96) | 0.85 (0.62 to 0.96) | 0.36 (-0.14 to 0.75) | 0.75 (0.37 to 0.92) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| Runs into something never told (few) | 27 | 0.69 (0.37 to 0.88) | 0.71 (0.38 to 0.88) | 0.69 (0.39 to 0.88) | 0.70 (0.39 to 0.89) |
| Runs into nothing | 913 | 0.82 (0.79 to 0.84) | 0.84 (0.81 to 0.86) | 0.75 (0.72 to 0.78) | 0.82 (0.79 to 0.84) |
| False lead: told, but said to be over, or no problem here | 74 | 0.89 (0.78 to 0.95) | 0.89 (0.79 to 0.95) | 0.78 (0.65 to 0.87) | 0.88 (0.79 to 0.94) |
| Last contact by email | 336 | 0.82 (0.77 to 0.86) | 0.84 (0.79 to 0.87) | 0.76 (0.70 to 0.81) | 0.80 (0.75 to 0.84) |
| Last contact by chat | 245 | 0.77 (0.69 to 0.83) | 0.80 (0.74 to 0.85) | 0.75 (0.68 to 0.80) | 0.78 (0.70 to 0.83) |
| Last contact by phone | 381 | 0.84 (0.80 to 0.87) | 0.85 (0.82 to 0.88) | 0.76 (0.70 to 0.80) | 0.82 (0.78 to 0.85) |
| 1 conversation | 165 | 0.73 (0.65 to 0.80) | 0.77 (0.70 to 0.83) | 0.73 (0.65 to 0.80) | 0.76 (0.68 to 0.82) |
| 2 or 3 conversations | 267 | 0.86 (0.81 to 0.89) | 0.86 (0.82 to 0.89) | 0.80 (0.73 to 0.84) | 0.84 (0.79 to 0.88) |
| 4 to 7 conversations | 280 | 0.77 (0.71 to 0.82) | 0.81 (0.76 to 0.85) | 0.70 (0.63 to 0.76) | 0.76 (0.71 to 0.81) |
| 8 or more conversations | 250 | 0.85 (0.81 to 0.89) | 0.87 (0.82 to 0.89) | 0.77 (0.71 to 0.82) | 0.82 (0.76 to 0.87) |
| Was denied a return before | 176 | 0.84 (0.78 to 0.89) | 0.86 (0.80 to 0.90) | 0.75 (0.66 to 0.81) | 0.83 (0.77 to 0.87) |
| Told the shop a fact while being denied a return (few) | 1 | - | - | - | - |
| Never denied a return | 786 | 0.81 (0.77 to 0.83) | 0.83 (0.80 to 0.85) | 0.76 (0.72 to 0.79) | 0.79 (0.76 to 0.82) |
| Had an approved return that was never sent | 212 | 0.78 (0.70 to 0.84) | 0.82 (0.74 to 0.87) | 0.77 (0.71 to 0.82) | 0.79 (0.71 to 0.85) |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent | 750 | 0.82 (0.79 to 0.84) | 0.84 (0.81 to 0.86) | 0.76 (0.72 to 0.79) | 0.80 (0.77 to 0.83) |
| Customer for less than a year | 117 | 0.75 (0.64 to 0.82) | 0.76 (0.65 to 0.84) | 0.67 (0.54 to 0.77) | 0.73 (0.62 to 0.81) |
| Customer for a year or more | 845 | 0.82 (0.79 to 0.85) | 0.84 (0.82 to 0.86) | 0.77 (0.73 to 0.80) | 0.81 (0.78 to 0.84) |
| On sale for less than 3 months | 65 | 0.76 (0.61 to 0.84) | 0.79 (0.66 to 0.86) | 0.64 (0.43 to 0.77) | 0.73 (0.54 to 0.85) |
| On sale for 3 months or more | 897 | 0.82 (0.79 to 0.84) | 0.84 (0.81 to 0.86) | 0.76 (0.73 to 0.79) | 0.81 (0.78 to 0.83) |
| No photo in any conversation | 609 | 0.81 (0.77 to 0.84) | 0.83 (0.79 to 0.86) | 0.74 (0.70 to 0.78) | 0.80 (0.76 to 0.83) |
| At least one photo | 353 | 0.82 (0.78 to 0.86) | 0.84 (0.80 to 0.87) | 0.78 (0.73 to 0.82) | 0.82 (0.77 to 0.85) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 75 | 82.7% (72.6% to 90.7%) | 56 | 89.3% (78.5% to 96.4%) | 80.4% (68.2% to 91.1%) |
| told by photo only (few) | 26 | 26.9% (11.4% to 46.2%) | 25 | 68.0% (48.0% to 84.0%) | 44.0% (24.0% to 64.0%) |
| told in words and by photo (few) | 4 | 50.0% | 2 | 100.0% | 50.0% |
| never told (few) | 27 | 3.7% (0.0% to 18.3%) | 0 | - | - |
| told less than 3 months ago (few) | 9 | 66.7% | 1 | 100.0% | 0.0% |
| told 3 to 12 months ago (few) | 22 | 72.7% (51.8% to 90.9%) | 19 | 79.0% (56.7% to 94.7%) | 52.6% (31.6% to 73.7%) |
| told 1 to 2 years ago (few) | 21 | 66.7% (45.4% to 85.7%) | 17 | 88.2% (65.7% to 100.0%) | 88.2% (65.7% to 100.0%) |
| told more than 2 years ago | 53 | 66.0% (52.6% to 77.4%) | 46 | 82.6% (69.3% to 93.5%) | 69.6% (55.2% to 80.9%) |
| told by email | 44 | 65.9% (51.1% to 79.5%) | 37 | 81.1% (65.8% to 91.9%) | 70.3% (54.0% to 83.8%) |
| told by chat (few) | 28 | 53.6% (35.7% to 71.4%) | 22 | 77.3% (56.6% to 95.5%) | 54.5% (31.8% to 77.3%) |
| told by phone | 33 | 81.8% (65.6% to 93.9%) | 24 | 91.7% (74.2% to 100.0%) | 79.2% (59.5% to 95.8%) |
| told no fact while being denied a return | 105 | 67.6% (58.2% to 76.2%) | 83 | 83.1% (73.7% to 90.4%) | 68.7% (58.1% to 79.5%) |
| told a fact while being denied a return (few) | 0 | - | 0 | - | - |
| told no fact about a return approved but never sent | 104 | 67.3% (57.7% to 76.0%) | 82 | 82.9% (73.4% to 90.2%) | 68.3% (57.6% to 78.0%) |
| told a fact about a return approved but never sent (few) | 1 | 100.0% | 1 | 100.0% | 100.0% |
| 1 conversation (few) | 19 | 57.9% (36.3% to 79.0%) | 16 | 81.2% (57.0% to 100.0%) | 68.8% (43.8% to 87.5%) |
| 2 or 3 conversations | 35 | 77.1% (61.0% to 91.4%) | 30 | 76.7% (59.1% to 90.0%) | 63.3% (45.5% to 80.0%) |
| 4 to 7 conversations | 30 | 60.0% (42.3% to 76.7%) | 24 | 87.5% (69.0% to 100.0%) | 79.2% (58.3% to 91.7%) |
| 8 or more conversations (few) | 21 | 71.4% (50.0% to 86.2%) | 13 | 92.3% (66.7% to 100.0%) | 61.5% (30.8% to 84.6%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 10 | 40.0% (10.0% to 70.0%) | 8 | 87.5% | 75.0% | 3 | 0.0% |
| iphone_home (few) | 8 | 100.0% | 6 | 100.0% | 100.0% | 9 | 0.0% |
| hates_assembly (few) | 7 | 57.1% | 6 | 66.7% | 66.7% | 0 | - |
| orders_to_compare (few) | 7 | 0.0% | 4 | 100.0% | 75.0% | 13 | 0.0% (0.0% to 22.8%) |
| wide_feet (few) | 7 | 100.0% | 5 | 100.0% | 80.0% | 2 | 0.0% |
| sleeps_hot (few) | 5 | 100.0% | 4 | 100.0% | 100.0% | 1 | 0.0% |
| big_dog (few) | 4 | 100.0% | 4 | 75.0% | 100.0% | 2 | 0.0% |
| no_apps (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 1 | 0.0% |
| one_event (few) | 4 | 0.0% | 4 | 75.0% | 50.0% | 0 | - |
| tiny_counter (few) | 4 | 100.0% | 4 | 75.0% | 25.0% | 7 | 0.0% |
| android_home (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| between_sizes (few) | 3 | 66.7% | 2 | 50.0% | 50.0% | 7 | 0.0% |
| low_sugar (few) | 3 | 33.3% | 0 | - | - | 1 | 0.0% |
| no_plastic_food (few) | 3 | 100.0% | 3 | 100.0% | 66.7% | 0 | - |
| petite (few) | 3 | 33.3% | 1 | 100.0% | 100.0% | 10 | 0.0% (0.0% to 27.8%) |
| small_hands (few) | 3 | 66.7% | 3 | 33.3% | 66.7% | 1 | 0.0% |
| fragrance_sensitive (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 0 | - |
| helps_parent (few) | 2 | 0.0% | 2 | 50.0% | 0.0% | 6 | 0.0% |
| nickel_allergy (few) | 2 | 100.0% | 2 | 50.0% | 50.0% | 2 | 0.0% |
| no_drilling (few) | 2 | 100.0% | 2 | 100.0% | 50.0% | 3 | 0.0% |
| no_outdoor_space (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| partner_vetoes (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 8 | 0.0% |
| vegan (few) | 2 | 100.0% | 0 | - | - | 4 | 0.0% |
| wool_itch (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 6 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| gluten_free (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| hates_synthetics (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 12 | 16.7% (0.0% to 44.8%) |
| heavy_chewer (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 3 | 0.0% |
| induction_hob (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| mouthing_toddler (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 2 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| small_apartment (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| weak_wifi (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| back_injury (few) | 0 | - | 0 | - | - | 3 | 0.0% |
| low_vision (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| narrow_stairs (few) | 0 | - | 0 | - | - | 1 | 100.0% |
| no_caffeine (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| picky_cat (few) | 0 | - | 0 | - | - | 0 | - |
| sleeping_baby (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 924 | 22 | 0.940 (0.873 to 0.988) | 63.6% (40.9% to 86.4%) | 0.7% (0.2% to 1.4%) |
| twins | 166 | 83 | 0.893 (0.841 to 0.936) | 68.7% (57.8% to 78.3%) | 3.6% (0.0% to 10.1%) |

### What the photos add

Everyday orders with a photo in view, 352: ranking score 0.777 (0.729 to 0.818) with photos, 0.782 (0.735 to 0.823) without, difference -0.005 (-0.018 to +0.008).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 56 | 89.3% (78.5% to 96.4%) | 89.3% (78.5% to 96.4%) | +0.0 (-5.0 to +5.0) |
| told by photo only (few) | 25 | 68.0% (48.0% to 84.0%) | 44.0% (24.0% to 64.0%) | +24.0 (+3.5 to +44.0) |
| told in words and by photo (few) | 2 | 100.0% | 100.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 28 | 16 | -0.32 (-0.53 to -0.06) | -0.17 (-0.36 to +0.04) | -0.25 (-0.43 to -0.04) |
| twins, over or somebody else's, against all others | 28 | 55 | -0.33 (-0.58 to -0.10) | -0.15 (-0.33 to +0.04) | -0.22 (-0.40 to -0.02) |
| twins, over | 12 | 16 | -0.48 (-0.76 to -0.18) | -0.26 (-0.46 to -0.04) | -0.37 (-0.58 to -0.17) |
| twins, somebody else's | 16 | 16 | -0.20 (-0.49 to +0.05) | -0.12 (-0.37 to +0.12) | -0.17 (-0.42 to +0.07) |
| twins, no problem with this product | 39 | 16 | +0.02 (-0.27 to +0.29) | -0.04 (-0.24 to +0.18) | -0.05 (-0.24 to +0.16) |
| everyday, any | 64 | 811 | +0.22 (+0.09 to +0.36) | +0.10 (-0.03 to +0.23) | +0.10 (-0.03 to +0.23) |
| everyday, over | 0 | 811 | - | - | - |
| everyday, no problem with this product | 64 | 811 | +0.22 (+0.09 to +0.36) | +0.10 (-0.03 to +0.23) | +0.10 (-0.03 to +0.23) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 1,133 | 0 | 0 | 7,621,745 | 5,304 | 41,484 | 0.63 |
| test | tables | 1,129 | 0 | 0 | 4,573,649 | 3,258 | 22,357 | 0.47 |
| test | no_photos | 418 | 0 | 0 | 3,520,195 | 7,460 | 39,844 | 0.57 |
| past | messy | 539 | 0 | 0 | 2,361,261 | 3,333 | 26,266 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KSW64QEAMMW | High-Speed Blender, 64 oz | 12% | 18% | 54% | 8% | 36% | no |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 16% | 71% | yes |
| Twins: told something that is no problem with this product | KQQ6RAM4P59 | Petite Knit Pajama Set | 21% | 22% | 20% | 13% | 13% | no |
| Twins: told only old news or somebody else's problem | K93ZBJBVXJ2 | Fleece Donut Dog Bed, 30 in | 11% | 10% | 16% | 8% | 6% | no |
| Twins: told nothing on the subject | KESP6929SBM | Arc Floor Lamp with Marble Base | 13% | 10% | 18% | 10% | 8% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 21% | 70% | yes |
| Everyday: runs into something a photo showed | K2ZQ2PHW4RT | Women's Satin Pajama Set, Notch Collar | 9% | 11% | 9% | 8% | 27% | yes |
| Everyday: runs into something never told | KEF952D9XK8 | Men's Athletic Sneakers | 26% | 26% | 35% | 17% | 28% | no |
| Everyday: a false lead | KJ55M2SH2BV | World Spice Collection, 20 Jars | 4% | 3% | 12% | 5% | 3% | no |
| Everyday: runs into nothing and came back | KV6XHPEENWC | Concert Ukulele with Gig Bag | 15% | 14% | 17% | 12% | 33% | yes |
| Everyday: runs into nothing and was kept | KMB8S4JN9WS | Lick Mat and Slow Feeder Set | 12% | 12% | 11% | 11% | 3% | no |
| All test orders: the customer told a fact while being denied a return | KR9Z4YCDCWS | Men's Side-Elastic Relaxed Pants | 20% | 23% | 38% | 12% | 27% | no |
