# Report: live-test

> **PROVISIONAL: 797 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 387 of 9,410 past orders.**

Made 2026-12-28 22:16 UTC from 797 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.071 (-0.097 to -0.045), n = 685 of 617 customers<br>What M1 can show is limited: 17 of these orders (2.5% (1.3% to 3.9%)) run into something the customer had told. Knowing all of that perfectly adds 0.029 (0.012 to 0.048) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.065 (-0.093 to -0.038), n = 685 of 617 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.020 (-0.036 to -0.006), n = 685 of 617 customers<br>With doubt about the formula's weights: -0.020 (-0.156 to +0.116). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.016 (-0.034 to +0.002), n = 685 of 617 customers<br>The gain is too small to matter. |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | undecided, so far | Google, hard twins: right twins 85.1% (72.3% to 93.6%), n = 47<br>Google minus GBM, hard twins: right twins +10.6 (-4.4 to +25.5) points, n = 47<br>Hard pairs whose other customer told of something harmless here (few), 28: Google 75.0% (56.6% to 89.3%), GBM 71.4% (52.9% to 85.7%).<br>Hard pairs whose other customer told of something over, and said so (few), 8: Google 100.0%, GBM 87.5%.<br>Of these, an agent answered that it does not stand in the way (few), 5: Google 100.0%, GBM 80.0%.<br>Of these, an agent did not answer that it does not stand in the way (few), 3: Google 100.0%, GBM 100.0%.<br>Hard pairs whose other customer told of somebody else's problem (few), 11: Google 100.0% (74.1% to 100.0%), GBM 72.7% (43.4% to 100.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.6 (2.7 to 4.6) points, n = 685 of 617 customers<br>Google, everyday: too high (+) or too low (-) by +3.6 (+2.7 to +4.6) points, n = 685 of 617 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 70.0% (39.7% to 100.0%), n = 10<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 70.0% (39.7% to 100.0%), n = 10<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +0.0 (-30.0 to +30.0) points, n = 10<br>Too few customers or pairs for a verdict.<br>These 10 pairs (few): 70.0% (39.7% to 100.0%) with photos, 70.0% (39.7% to 100.0%) without. The photos move Google from the wrong customer to the right one in 1 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 7 pairs (few) remain without the 3 in which a customer's words describe another view than the picture: 71.4% with photos, 85.7% without. The photos move Google from the wrong customer to the right one in 0 pairs and from the right one to the wrong one in 1.<br>All 10 hard pairs told by photo only (few): 70.0% (39.7% to 100.0%) with photos, 70.0% (39.7% to 100.0%) without. The photos move Google from the wrong customer to the right one in 1 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 50.0% (23.7% to 76.3%) of them. |
| 7 | Is it fooled by old news and other people's problems? | undecided, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.319 (-0.609 to 0.017), n = 9<br>Too few customers or pairs for a verdict. |
| 8 | Is it worth turning conversations into columns for the GBM? | undecided, so far | GBM minus GBM, tables only, everyday: ranking score +0.006 (-0.002 to +0.014), n = 685 of 617 customers |

## Everyday orders: 685, of 617 customers

Orders of one customer are alike, so they tell as much as 656 independent orders would about the true odds, and as 685 about what came back.

15.5% (12.8% to 18.3%) came back. Saying that of every order would give a log loss of 0.431 (0.385 to 0.478).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.801 (0.768 to 0.832) | 0.712 (0.660 to 0.763) | 0.396 (0.349 to 0.447) | 0.6 (0.4 to 1.6) | +0.4 (-0.4 to +1.3) |
| GBM | 0.821 (0.790 to 0.848) | 0.706 (0.654 to 0.757) | 0.400 (0.352 to 0.451) | 0.5 (0.4 to 1.6) | +0.4 (-0.5 to +1.2) |
| Google | 0.750 (0.713 to 0.784) | 0.677 (0.623 to 0.730) | 0.420 (0.377 to 0.469) | 3.6 (2.7 to 4.6) | +3.6 (+2.7 to +4.6) |
| GBM + Google | 0.800 (0.766 to 0.830) | 0.698 (0.645 to 0.751) | 0.412 (0.358 to 0.467) | 3.4 (2.6 to 4.3) | -2.7 (-3.6 to -1.8) |
| GBM, same formula without Google | 0.821 (0.790 to 0.848) | 0.706 (0.654 to 0.757) | 0.408 (0.355 to 0.464) | 3.2 (2.4 to 4.1) | -2.4 (-3.3 to -1.5) |
| GBM, tables only | 0.815 (0.784 to 0.844) | 0.705 (0.652 to 0.757) | 0.400 (0.351 to 0.451) | 0.7 (0.5 to 1.6) | +0.4 (-0.4 to +1.2) |
| GBM told the facts by hand | 0.828 (0.798 to 0.854) | 0.713 (0.660 to 0.764) | 0.397 (0.350 to 0.448) | 0.9 (0.5 to 1.8) | +0.4 (-0.5 to +1.1) |
| Google, tables only | 0.766 (0.730 to 0.799) | 0.692 (0.639 to 0.744) | 0.409 (0.363 to 0.461) | 2.0 (1.4 to 3.0) | +1.5 (+0.6 to +2.4) |
| Average of GBM and Google | 0.804 (0.773 to 0.832) | 0.694 (0.641 to 0.746) | 0.405 (0.360 to 0.453) | 2.0 (1.3 to 2.8) | +2.0 (+1.2 to +2.8) |
| The product's past return rate | 0.736 (0.695 to 0.773) | 0.691 (0.637 to 0.746) | 0.403 (0.355 to 0.455) | 1.2 (0.7 to 2.1) | +0.4 (-0.4 to +1.3) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.760 (0.711 to 0.806) | 0.370 (0.322 to 0.424) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.019 (-0.030 to -0.009) | +0.006 (-0.006 to +0.018) | -0.004 (-0.009 to +0.001) |
| Regression minus Google | +0.051 (+0.025 to +0.079) | +0.035 (+0.002 to +0.066) | -0.024 (-0.041 to -0.008) |
| Regression minus GBM + Google | +0.001 (-0.014 to +0.017) | +0.013 (-0.005 to +0.033) | -0.015 (-0.029 to -0.002) |
| GBM minus Google | +0.071 (+0.045 to +0.097) | +0.029 (+0.000 to +0.058) | -0.021 (-0.037 to -0.004) |
| GBM minus GBM + Google | +0.020 (+0.006 to +0.036) | +0.007 (-0.010 to +0.028) | -0.012 (-0.025 to +0.001) |
| Google minus GBM + Google | -0.050 (-0.080 to -0.022) | -0.021 (-0.052 to +0.011) | +0.009 (-0.013 to +0.031) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 14.2% (11.5% to 16.8%) | 25.2% (21.6% to 28.0%) | 41.4% (38.3% to 45.9%) |
| GBM | 13.8% (11.4% to 16.5%) | 25.7% (22.3% to 28.6%) | 43.3% (40.1% to 46.8%) |
| Google | 13.0% (10.4% to 15.9%) | 23.5% (19.9% to 26.8%) | 42.2% (38.6% to 45.6%) |
| GBM + Google | 15.1% (12.4% to 17.8%) | 24.7% (21.5% to 28.2%) | 42.2% (38.8% to 45.7%) |
| GBM, same formula without Google | 13.8% (11.4% to 16.5%) | 25.7% (22.3% to 28.6%) | 43.3% (40.1% to 46.8%) |
| GBM, tables only | 13.7% (11.5% to 16.7%) | 24.6% (21.8% to 28.2%) | 42.4% (38.9% to 46.1%) |
| GBM told the facts by hand | 14.7% (12.4% to 17.6%) | 25.8% (22.8% to 29.1%) | 43.8% (40.2% to 46.9%) |
| Google, tables only | 13.6% (11.2% to 16.3%) | 25.1% (21.6% to 28.2%) | 42.3% (39.2% to 46.2%) |
| Average of GBM and Google | 14.1% (11.3% to 16.9%) | 25.7% (21.8% to 28.6%) | 42.3% (39.1% to 46.0%) |
| The product's past return rate | 12.9% (10.4% to 15.9%) | 23.7% (20.3% to 26.8%) | 40.5% (36.8% to 44.1%) |
| True odds (the ceiling) | 23.0% (21.0% to 24.8%) | 36.5% (34.2% to 38.8%) | 54.7% (52.4% to 57.0%) |

## Twin orders: 112, of 112 customers

28.6% (21.4% to 35.7%) came back. Saying that of every order would give a log loss of 0.598 (0.533 to 0.664).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.453 (0.299 to 0.574) | 0.535 (0.419 to 0.646) | 0.680 (0.544 to 0.831) | 8.7 (6.8 to 10.8) | -8.7 (-10.8 to -6.7) |
| GBM | 0.573 (0.425 to 0.693) | 0.590 (0.472 to 0.707) | 0.644 (0.518 to 0.783) | 7.4 (5.6 to 9.4) | -7.4 (-9.3 to -5.5) |
| Google | 0.535 (0.420 to 0.648) | 0.707 (0.599 to 0.809) | 0.569 (0.472 to 0.672) | 8.5 (6.6 to 13.5) | +7.6 (+3.3 to +11.9) |
| GBM + Google | 0.353 (0.171 to 0.505) | 0.518 (0.403 to 0.633) | 0.745 (0.580 to 0.922) | 14.0 (11.6 to 16.4) | -14.0 (-16.4 to -11.6) |
| GBM, same formula without Google | 0.573 (0.425 to 0.693) | 0.590 (0.472 to 0.707) | 0.674 (0.535 to 0.826) | 11.6 (9.4 to 13.8) | -11.5 (-13.7 to -9.2) |
| GBM, tables only | 0.464 (0.309 to 0.590) | 0.531 (0.416 to 0.641) | 0.685 (0.547 to 0.836) | 9.1 (7.2 to 11.3) | -9.1 (-11.2 to -7.1) |
| GBM told the facts by hand | 0.725 (0.620 to 0.809) | 0.665 (0.557 to 0.773) | 0.568 (0.472 to 0.675) | 3.5 (2.0 to 5.7) | -2.3 (-4.4 to -0.2) |
| Google, tables only | 0.471 (0.326 to 0.593) | 0.549 (0.426 to 0.674) | 0.660 (0.524 to 0.814) | 8.0 (6.1 to 10.3) | -8.0 (-10.1 to -5.9) |
| Average of GBM and Google | 0.588 (0.467 to 0.696) | 0.690 (0.581 to 0.796) | 0.552 (0.464 to 0.650) | 4.4 (2.5 to 7.6) | +0.1 (-2.7 to +2.9) |
| The product's past return rate | 0.466 (0.336 to 0.578) | 0.540 (0.427 to 0.641) | 0.675 (0.538 to 0.824) | 8.6 (6.7 to 10.6) | -8.6 (-10.6 to -6.7) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.829 (0.744 to 0.904) | 0.455 (0.370 to 0.546) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.120 (-0.186 to -0.064) | -0.056 (-0.109 to -0.009) | +0.036 (+0.013 to +0.063) |
| Regression minus Google | -0.082 (-0.246 to +0.064) | -0.172 (-0.296 to -0.050) | +0.112 (-0.019 to +0.249) |
| Regression minus GBM + Google | +0.100 (+0.018 to +0.184) | +0.017 (-0.045 to +0.081) | -0.065 (-0.114 to -0.018) |
| GBM minus Google | +0.037 (-0.103 to +0.167) | -0.116 (-0.232 to -0.003) | +0.075 (-0.044 to +0.196) |
| GBM minus GBM + Google | +0.220 (+0.146 to +0.305) | +0.073 (+0.015 to +0.139) | -0.101 (-0.159 to -0.045) |
| Google minus GBM + Google | +0.182 (+0.032 to +0.363) | +0.189 (+0.065 to +0.316) | -0.177 (-0.332 to -0.021) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.2% (5.2% to 14.1%) | 16.2% (11.2% to 21.4%) | 30.6% (24.8% to 37.9%) |
| GBM | 11.7% (6.9% to 15.2%) | 20.4% (13.9% to 25.5%) | 33.6% (28.1% to 40.8%) |
| Google | 5.5% (3.1% to 9.3%) | 13.4% (9.2% to 17.1%) | 31.2% (23.9% to 35.5%) |
| GBM + Google | 10.4% (5.5% to 13.8%) | 16.7% (10.9% to 22.6%) | 31.2% (24.4% to 37.8%) |
| GBM, same formula without Google | 11.7% (6.9% to 15.2%) | 20.4% (13.9% to 25.5%) | 33.6% (28.1% to 40.8%) |
| GBM, tables only | 9.6% (4.8% to 13.6%) | 15.9% (11.3% to 21.9%) | 31.5% (25.2% to 37.6%) |
| GBM told the facts by hand | 12.1% (8.9% to 15.3%) | 22.8% (18.2% to 26.7%) | 41.6% (35.7% to 45.7%) |
| Google, tables only | 11.5% (7.6% to 14.1%) | 18.6% (13.1% to 23.4%) | 31.1% (25.1% to 36.6%) |
| Average of GBM and Google | 8.8% (5.7% to 11.7%) | 15.8% (12.0% to 20.0%) | 33.8% (26.8% to 38.3%) |
| The product's past return rate | 8.7% (7.1% to 10.0%) | 16.5% (12.4% to 18.4%) | 28.0% (23.5% to 32.4%) |
| True odds (the ceiling) | 14.7% (13.0% to 16.2%) | 26.8% (24.1% to 29.4%) | 46.0% (42.1% to 49.5%) |

## Twins: 56 pairs, 47 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 47 | All pairs, 56 | The other customer told something that is no problem with this product (few), 28 | The other customer told only of something that is over, and said so (few), 8 | The other customer told only of somebody else's problem (few), 11 | The other customer told nothing on the subject (few), 9 |
|---|---|---|---|---|---|---|
| Regression | 53.2% (38.3% to 66.7%) | 46.4% (33.9% to 59.3%) | 53.6% (35.7% to 71.4%) | 75.0% | 36.4% (9.1% to 64.6%) | 11.1% |
| GBM | 74.5% (60.5% to 87.2%) | 66.1% (53.0% to 77.1%) | 71.4% (52.9% to 85.7%) | 87.5% | 72.7% (43.4% to 100.0%) | 22.2% |
| Google | 85.1% (72.3% to 93.6%) | 80.4% (68.2% to 89.3%) | 75.0% (56.6% to 89.3%) | 100.0% | 100.0% (74.1% to 100.0%) | 55.6% |
| GBM + Google | 42.5% (27.7% to 57.5%) | 37.5% (25.0% to 50.6%) | 46.4% (28.6% to 64.3%) | 62.5% | 18.2% (0.0% to 47.7%) | 11.1% |
| GBM, same formula without Google | 74.5% (60.5% to 87.2%) | 66.1% (53.0% to 77.1%) | 71.4% (52.9% to 85.7%) | 87.5% | 72.7% (43.4% to 100.0%) | 22.2% |
| GBM, tables only | 57.5% (42.5% to 70.5%) | 50.0% (37.3% to 62.7%) | 57.1% (39.1% to 75.0%) | 75.0% | 45.5% (18.2% to 72.7%) | 11.1% |
| GBM told the facts by hand | 93.6% (82.8% to 100.0%) | 89.3% (78.5% to 96.4%) | 96.4% (82.3% to 100.0%) | 75.0% | 100.0% (74.1% to 100.0%) | 66.7% |
| Google, tables only | 61.7% (46.8% to 76.6%) | 53.6% (40.7% to 66.1%) | 60.7% (42.4% to 78.6%) | 75.0% | 54.5% (27.3% to 81.8%) | 11.1% |
| Average of GBM and Google | 89.4% (77.4% to 97.9%) | 82.1% (70.2% to 92.9%) | 82.1% (64.4% to 96.4%) | 100.0% | 100.0% (74.1% to 100.0%) | 44.4% |
| The product's past return rate | 50.0% (36.3% to 63.7%) | 50.0% (37.3% to 62.7%) | 50.0% (32.6% to 67.4%) | 50.0% | 50.0% (24.6% to 75.4%) | 50.0% |
| True odds (the ceiling) | 100.0% (92.4% to 100.0%) | 100.0% (93.6% to 100.0%) | 100.0% (87.9% to 100.0%) | 100.0% | 100.0% (74.1% to 100.0%) | 100.0% |
| Google, no photos | 85.1% (72.3% to 93.6%) | 75.0% (62.3% to 85.7%) | 75.0% (56.6% to 89.3%) | 100.0% | 100.0% (74.1% to 100.0%) | 22.2% |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 51.1% (37.2% to 64.7%) | 50.9% (38.2% to 63.5%) |
| More returns refused | 50.0% (36.3% to 63.7%) | 50.0% (37.3% to 62.7%) |
| More text by the customer | 63.8% (49.5% to 76.6%) | 62.5% (49.4% to 75.0%) |
| More conversations | 52.1% (38.2% to 65.7%) | 52.7% (39.9% to 65.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told (few) | 17 | 0.84 (0.52 to 0.95) | 0.84 (0.49 to 0.96) | 0.29 (-0.28 to 0.70) | 0.75 (0.38 to 0.91) |
| Runs into something told in words only (few) | 15 | 0.85 (0.56 to 0.96) | 0.84 (0.50 to 0.97) | 0.16 (-0.41 to 0.65) | 0.76 (0.36 to 0.94) |
| Runs into something told by photo only (few) | 0 | - | - | - | - |
| Runs into something told in words and by photo (few) | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| Runs into something never told (few) | 17 | 0.87 (0.67 to 0.95) | 0.86 (0.64 to 0.96) | 0.86 (0.65 to 0.96) | 0.83 (0.58 to 0.95) |
| Runs into nothing | 651 | 0.81 (0.77 to 0.84) | 0.82 (0.79 to 0.85) | 0.74 (0.70 to 0.78) | 0.82 (0.79 to 0.84) |
| False lead: told, but said to be over, or no problem here | 51 | 0.85 (0.69 to 0.94) | 0.87 (0.71 to 0.96) | 0.74 (0.54 to 0.87) | 0.86 (0.72 to 0.95) |
| Last contact by email | 247 | 0.82 (0.76 to 0.86) | 0.83 (0.78 to 0.87) | 0.78 (0.72 to 0.83) | 0.81 (0.76 to 0.85) |
| Last contact by chat | 178 | 0.72 (0.62 to 0.80) | 0.75 (0.66 to 0.82) | 0.71 (0.62 to 0.78) | 0.74 (0.64 to 0.81) |
| Last contact by phone | 260 | 0.84 (0.80 to 0.87) | 0.85 (0.82 to 0.88) | 0.75 (0.69 to 0.80) | 0.84 (0.80 to 0.87) |
| 1 conversation | 121 | 0.71 (0.58 to 0.80) | 0.74 (0.63 to 0.83) | 0.73 (0.61 to 0.81) | 0.73 (0.61 to 0.82) |
| 2 or 3 conversations | 194 | 0.84 (0.78 to 0.88) | 0.84 (0.78 to 0.88) | 0.79 (0.72 to 0.84) | 0.82 (0.76 to 0.86) |
| 4 to 7 conversations | 197 | 0.76 (0.67 to 0.82) | 0.80 (0.73 to 0.85) | 0.69 (0.60 to 0.77) | 0.77 (0.69 to 0.83) |
| 8 or more conversations | 173 | 0.86 (0.82 to 0.90) | 0.87 (0.82 to 0.90) | 0.77 (0.69 to 0.83) | 0.85 (0.78 to 0.89) |
| Was denied a return before | 125 | 0.84 (0.76 to 0.90) | 0.85 (0.77 to 0.91) | 0.74 (0.62 to 0.82) | 0.83 (0.73 to 0.89) |
| Told the shop a fact while being denied a return (few) | 1 | - | - | - | - |
| Never denied a return | 560 | 0.79 (0.75 to 0.82) | 0.81 (0.77 to 0.84) | 0.75 (0.71 to 0.79) | 0.79 (0.75 to 0.82) |
| Had an approved return that was never sent | 158 | 0.75 (0.65 to 0.83) | 0.78 (0.69 to 0.85) | 0.73 (0.64 to 0.80) | 0.77 (0.67 to 0.84) |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent | 527 | 0.81 (0.78 to 0.84) | 0.83 (0.80 to 0.86) | 0.76 (0.71 to 0.79) | 0.81 (0.77 to 0.84) |
| Customer for less than a year | 81 | 0.74 (0.60 to 0.84) | 0.75 (0.62 to 0.85) | 0.72 (0.58 to 0.81) | 0.75 (0.61 to 0.84) |
| Customer for a year or more | 604 | 0.81 (0.77 to 0.84) | 0.83 (0.80 to 0.86) | 0.76 (0.71 to 0.79) | 0.81 (0.77 to 0.84) |
| On sale for less than 3 months | 47 | 0.66 (0.43 to 0.81) | 0.72 (0.52 to 0.83) | 0.57 (0.29 to 0.75) | 0.63 (0.36 to 0.80) |
| On sale for 3 months or more | 638 | 0.81 (0.77 to 0.84) | 0.83 (0.80 to 0.86) | 0.76 (0.72 to 0.80) | 0.81 (0.78 to 0.84) |
| No photo in any conversation | 434 | 0.80 (0.75 to 0.83) | 0.81 (0.77 to 0.85) | 0.73 (0.68 to 0.78) | 0.79 (0.75 to 0.83) |
| At least one photo | 251 | 0.80 (0.74 to 0.85) | 0.82 (0.77 to 0.86) | 0.76 (0.69 to 0.81) | 0.81 (0.75 to 0.85) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 52 | 78.8% (66.0% to 90.4%) | 37 | 89.2% (75.3% to 97.3%) | 81.1% (65.8% to 94.6%) |
| told by photo only (few) | 17 | 29.4% (11.8% to 53.1%) | 17 | 58.8% (35.3% to 82.3%) | 35.3% (11.8% to 58.8%) |
| told in words and by photo (few) | 4 | 50.0% | 2 | 100.0% | 50.0% |
| never told (few) | 17 | 5.9% (0.0% to 27.0%) | 0 | - | - |
| told less than 3 months ago (few) | 8 | 62.5% | 1 | 100.0% | 0.0% |
| told 3 to 12 months ago (few) | 15 | 66.7% (40.0% to 86.7%) | 14 | 78.6% (52.4% to 100.0%) | 50.0% (21.4% to 78.6%) |
| told 1 to 2 years ago (few) | 11 | 54.5% (27.3% to 81.8%) | 8 | 75.0% | 87.5% |
| told more than 2 years ago | 39 | 69.2% (53.6% to 84.6%) | 33 | 81.8% (65.6% to 93.9%) | 69.7% (51.5% to 84.9%) |
| told by email | 32 | 65.6% (48.3% to 81.3%) | 25 | 76.0% (56.6% to 92.0%) | 60.0% (40.0% to 80.0%) |
| told by chat (few) | 19 | 57.9% (36.3% to 79.0%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) |
| told by phone (few) | 22 | 72.7% (51.8% to 90.9%) | 16 | 87.5% (64.0% to 100.0%) | 81.2% (56.2% to 100.0%) |
| told no fact while being denied a return | 73 | 65.8% (54.3% to 76.7%) | 56 | 80.4% (68.2% to 91.1%) | 66.1% (53.0% to 78.6%) |
| told a fact while being denied a return (few) | 0 | - | 0 | - | - |
| told no fact about a return approved but never sent | 73 | 65.8% (54.3% to 76.7%) | 56 | 80.4% (68.2% to 91.1%) | 66.1% (53.0% to 78.6%) |
| told a fact about a return approved but never sent (few) | 0 | - | 0 | - | - |
| 1 conversation (few) | 14 | 57.1% (28.6% to 85.7%) | 11 | 72.7% (43.4% to 100.0%) | 63.6% (35.4% to 90.9%) |
| 2 or 3 conversations (few) | 25 | 76.0% (56.6% to 92.0%) | 22 | 77.3% (56.6% to 95.5%) | 54.5% (34.7% to 73.1%) |
| 4 to 7 conversations (few) | 23 | 65.2% (43.5% to 82.6%) | 17 | 88.2% (65.7% to 100.0%) | 76.5% (52.7% to 94.1%) |
| 8 or more conversations (few) | 11 | 54.5% (27.3% to 81.8%) | 6 | 83.3% | 83.3% |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare (few) | 6 | 0.0% | 3 | 100.0% | 66.7% | 9 | 0.0% |
| tall (few) | 6 | 50.0% | 5 | 80.0% | 80.0% | 2 | 0.0% |
| hates_assembly (few) | 5 | 60.0% | 4 | 50.0% | 75.0% | 0 | - |
| no_apps (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 0 | - |
| android_home (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| between_sizes (few) | 3 | 66.7% | 2 | 50.0% | 50.0% | 5 | 0.0% |
| big_dog (few) | 3 | 100.0% | 3 | 66.7% | 100.0% | 1 | 0.0% |
| iphone_home (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 8 | 0.0% |
| low_sugar (few) | 3 | 33.3% | 0 | - | - | 0 | - |
| one_event (few) | 3 | 0.0% | 3 | 66.7% | 33.3% | 0 | - |
| petite (few) | 3 | 33.3% | 1 | 100.0% | 100.0% | 7 | 0.0% |
| tiny_counter (few) | 3 | 100.0% | 3 | 66.7% | 33.3% | 2 | 0.0% |
| wide_feet (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 1 | 0.0% |
| fragrance_sensitive (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 0 | - |
| helps_parent (few) | 2 | 0.0% | 2 | 50.0% | 0.0% | 6 | 0.0% |
| no_outdoor_space (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 3 | 0.0% |
| sleeps_hot (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| small_hands (few) | 2 | 100.0% | 2 | 50.0% | 50.0% | 1 | 0.0% |
| vegan (few) | 2 | 100.0% | 0 | - | - | 2 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| gluten_free (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 1 | 0.0% |
| hates_synthetics (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 10 | 20.0% (0.0% to 51.0%) |
| heavy_chewer (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 3 | 0.0% |
| induction_hob (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| mouthing_toddler (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| nickel_allergy (few) | 1 | 100.0% | 1 | 0.0% | 0.0% | 2 | 0.0% |
| no_drilling (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 3 | 0.0% |
| no_plastic_food (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 0 | - |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 1 | 0.0% |
| partner_vetoes (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 6 | 0.0% |
| small_apartment (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| weak_wifi (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| wool_itch (few) | 1 | 100.0% | 0 | - | - | 4 | 0.0% |
| back_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| low_vision (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| narrow_feet (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| narrow_stairs (few) | 0 | - | 0 | - | - | 1 | 100.0% |
| no_caffeine (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| noise_sensitive (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| old_tv (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| picky_cat (few) | 0 | - | 0 | - | - | 0 | - |
| sleeping_baby (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 657 | 17 | 0.938 (0.845 to 0.992) | 58.8% (35.3% to 82.3%) | 0.8% (0.2% to 1.8%) |
| twins | 112 | 56 | 0.891 (0.830 to 0.946) | 67.9% (54.8% to 80.4%) | 5.4% (0.0% to 14.6%) |

### What the photos add

Everyday orders with a photo in view, 250: ranking score 0.759 (0.688 to 0.811) with photos, 0.766 (0.698 to 0.816) without, difference -0.007 (-0.025 to +0.009).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 37 | 89.2% (75.3% to 97.3%) | 89.2% (75.3% to 97.3%) | +0.0 (-7.4 to +7.4) |
| told by photo only (few) | 17 | 58.8% (35.3% to 82.3%) | 41.2% (17.6% to 64.7%) | +17.6 (-6.1 to +41.2) |
| told in words and by photo (few) | 2 | 100.0% | 100.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 19 | 9 | -0.32 (-0.62 to +0.02) | -0.18 (-0.40 to +0.08) | -0.26 (-0.48 to +0.01) |
| twins, over or somebody else's, against all others | 19 | 37 | -0.27 (-0.57 to +0.01) | -0.12 (-0.35 to +0.10) | -0.20 (-0.44 to +0.03) |
| twins, over | 8 | 9 | -0.41 (-0.73 to +0.02) | -0.16 (-0.37 to +0.07) | -0.32 (-0.54 to -0.05) |
| twins, somebody else's | 11 | 9 | -0.29 (-0.67 to +0.16) | -0.21 (-0.51 to +0.20) | -0.24 (-0.55 to +0.20) |
| twins, no problem with this product | 28 | 9 | -0.07 (-0.42 to +0.28) | -0.09 (-0.37 to +0.18) | -0.09 (-0.35 to +0.18) |
| everyday, any | 44 | 579 | +0.18 (+0.02 to +0.34) | +0.13 (-0.03 to +0.29) | +0.13 (-0.04 to +0.29) |
| everyday, over | 0 | 579 | - | - | - |
| everyday, no problem with this product | 44 | 579 | +0.18 (+0.02 to +0.34) | +0.13 (-0.03 to +0.29) | +0.13 (-0.04 to +0.29) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 797 | 0 | 0 | 5,268,137 | 5,127 | 41,484 | 0.64 |
| test | tables | 798 | 0 | 0 | 3,173,656 | 3,209 | 22,357 | 0.47 |
| test | no_photos | 294 | 0 | 0 | 2,450,467 | 7,360 | 39,844 | 0.57 |
| past | messy | 387 | 0 | 0 | 1,711,387 | 3,449 | 24,806 | 0.52 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K85TYEAJZDR | Laundry Detergent Pods, 112 Count | 3% | 4% | 47% | 4% | 34% | yes |
| Twins: told by photo only | KR8TXAH68KY | Hoodie, Boxy Fit, Heavy Fleece | 21% | 19% | 30% | 12% | 47% | yes |
| Twins: told something that is no problem with this product | K3F83G4VMP8 | Raised Chew-Proof Cot Bed, 50 in | 11% | 8% | 16% | 8% | 4% | no |
| Twins: told only old news or somebody else's problem | KKGJVG2V6Q5 | Countertop Convection Oven, 10 Functions | 15% | 12% | 15% | 11% | 12% | no |
| Twins: told nothing on the subject | K9M5DCE5HXW | Full-Motion TV Wall Mount, 32-65 in | 11% | 11% | 18% | 12% | 8% | yes |
| Everyday: runs into something told in words | KQ3MFZNPFDQ | Wool Felt Fedora | 18% | 21% | 34% | 10% | 50% | yes |
| Everyday: runs into something a photo showed | KC8EH7RKCEH | Bed Pillows, Standard, 2-Pack | 7% | 6% | 6% | 7% | 10% | yes |
| Everyday: runs into something never told | KK8XDE84Y5M | Men's Cashmere Half-Zip Sweater | 35% | 35% | 37% | 24% | 55% | no |
| Everyday: a false lead | KCXY3QZBRX2 | Universal Phone Grip and Stand | 13% | 11% | 12% | 10% | 8% | no |
| Everyday: runs into nothing and came back | KPFZ7CH7QC8 | Picture Frames, 8 x 10 in, 6-Pack | 12% | 12% | 17% | 10% | 14% | yes |
| Everyday: runs into nothing and was kept | KANR7NGYXPX | Interior Wall Paint, Eggshell, 1 gal | 7% | 8% | 11% | 8% | 5% | no |
| All test orders: the customer told a fact while being denied a return | KR9Z4YCDCWS | Men's Side-Elastic Relaxed Pants | 20% | 23% | 38% | 12% | 27% | no |
