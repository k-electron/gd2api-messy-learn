# Report: live-test

> **PROVISIONAL: 1,291 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 626 of 9,410 past orders.**

Made 2026-12-29 01:20 UTC from 1,291 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.076 (-0.097 to -0.057), n = 1,097 of 931 customers<br>What M1 can show is limited: 23 of these orders (2.1% (1.3% to 3.1%)) run into something the customer had told. Knowing all of that perfectly adds 0.024 (0.013 to 0.038) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.071 (-0.093 to -0.051), n = 1,097 of 931 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.033 (-0.048 to -0.020), n = 1,097 of 931 customers<br>With doubt about the formula's weights: -0.033 (-0.121 to +0.054). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.015 (-0.028 to -0.002), n = 1,097 of 931 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 84.8% (75.3% to 92.4%), n = 79<br>Google minus GBM, hard twins: right twins +12.7 (+1.2 to +24.1) points, n = 79<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 63.3%).<br>Hard pairs whose other customer told of something harmless here, 49: Google 77.5% (64.1% to 87.8%), GBM 67.3% (53.4% to 79.6%).<br>Hard pairs whose other customer told of something over, and said so (few), 13: Google 100.0% (77.2% to 100.0%), GBM 84.6% (57.8% to 100.0%).<br>Of these, an agent answered that it does not stand in the way (few), 7: Google 100.0%, GBM 85.7%.<br>Of these, an agent did not answer that it does not stand in the way (few), 6: Google 100.0%, GBM 83.3%.<br>Hard pairs whose other customer told of somebody else's problem (few), 17: Google 94.1% (73.0% to 100.0%), GBM 76.5% (52.7% to 94.1%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.8 (3.0 to 4.5) points, n = 1,097 of 931 customers<br>Google, everyday: too high (+) or too low (-) by +3.8 (+3.0 to +4.5) points, n = 1,097 of 931 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 73.7% (51.2% to 94.7%), n = 19<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 57.9% (36.3% to 79.0%), n = 19<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +15.8 (-6.0 to +36.8) points, n = 19<br>Too few customers or pairs for a verdict.<br>These 19 pairs (few): 73.7% (51.2% to 94.7%) with photos, 57.9% (36.3% to 79.0%) without. The photos move Google from the wrong customer to the right one in 4 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 11 pairs (few) remain without the 8 in which a customer's words describe another view than the picture: 72.7% (43.4% to 100.0%) with photos, 63.6% (35.4% to 90.9%) without. The photos move Google from the wrong customer to the right one in 2 pairs and from the right one to the wrong one in 1.<br>All 19 hard pairs told by photo only (few): 73.7% (51.2% to 94.7%) with photos, 57.9% (36.3% to 79.0%) without. The photos move Google from the wrong customer to the right one in 4 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 50.0% (29.5% to 70.5%) of them. |
| 7 | Is it fooled by old news and other people's problems? | undecided, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.270 (-0.485 to -0.045), n = 18<br>Too few customers or pairs for a verdict. |
| 8 | Is it worth turning conversations into columns for the GBM? | undecided, so far | GBM minus GBM, tables only, everyday: ranking score +0.004 (-0.001 to +0.011), n = 1,097 of 931 customers |

## Everyday orders: 1,097, of 931 customers

Orders of one customer are alike, so they tell as much as 1,021 independent orders would about the true odds, and as 1,097 about what came back.

14.0% (12.0% to 16.0%) came back. Saying that of every order would give a log loss of 0.404 (0.368 to 0.441).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.821 (0.796 to 0.843) | 0.725 (0.682 to 0.765) | 0.365 (0.328 to 0.402) | 0.6 (0.5 to 1.4) | +0.6 (-0.1 to +1.2) |
| GBM | 0.838 (0.817 to 0.859) | 0.726 (0.683 to 0.765) | 0.365 (0.328 to 0.402) | 0.6 (0.4 to 1.3) | +0.5 (-0.1 to +1.1) |
| Google | 0.762 (0.732 to 0.789) | 0.700 (0.653 to 0.742) | 0.385 (0.349 to 0.420) | 3.8 (3.0 to 4.5) | +3.8 (+3.0 to +4.5) |
| GBM + Google | 0.805 (0.778 to 0.829) | 0.714 (0.668 to 0.754) | 0.376 (0.335 to 0.415) | 2.6 (2.1 to 3.3) | -2.3 (-3.0 to -1.6) |
| GBM, same formula without Google | 0.838 (0.817 to 0.859) | 0.726 (0.683 to 0.765) | 0.371 (0.332 to 0.409) | 2.7 (2.0 to 3.4) | -1.9 (-2.6 to -1.2) |
| GBM, tables only | 0.834 (0.811 to 0.855) | 0.721 (0.678 to 0.761) | 0.367 (0.330 to 0.403) | 0.9 (0.6 to 1.6) | +0.6 (-0.1 to +1.2) |
| GBM told the facts by hand | 0.844 (0.822 to 0.864) | 0.732 (0.690 to 0.772) | 0.363 (0.326 to 0.399) | 0.6 (0.5 to 1.4) | +0.5 (-0.1 to +1.1) |
| Google, tables only | 0.778 (0.750 to 0.803) | 0.705 (0.658 to 0.746) | 0.377 (0.339 to 0.414) | 1.9 (1.3 to 2.6) | +1.5 (+0.8 to +2.2) |
| Average of GBM and Google | 0.818 (0.794 to 0.841) | 0.718 (0.674 to 0.758) | 0.369 (0.334 to 0.404) | 2.2 (1.6 to 2.8) | +2.2 (+1.5 to +2.8) |
| The product's past return rate | 0.753 (0.724 to 0.781) | 0.706 (0.662 to 0.749) | 0.371 (0.334 to 0.408) | 1.0 (0.6 to 1.8) | +0.5 (-0.2 to +1.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.790 (0.748 to 0.826) | 0.330 (0.294 to 0.367) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.018 (-0.026 to -0.010) | -0.000 (-0.010 to +0.009) | -0.000 (-0.004 to +0.004) |
| Regression minus Google | +0.058 (+0.039 to +0.079) | +0.025 (+0.000 to +0.051) | -0.020 (-0.033 to -0.006) |
| Regression minus GBM + Google | +0.015 (+0.002 to +0.030) | +0.011 (-0.006 to +0.029) | -0.011 (-0.020 to -0.001) |
| GBM minus Google | +0.076 (+0.057 to +0.097) | +0.025 (+0.003 to +0.048) | -0.019 (-0.032 to -0.007) |
| GBM minus GBM + Google | +0.033 (+0.020 to +0.048) | +0.012 (-0.005 to +0.029) | -0.010 (-0.020 to -0.001) |
| Google minus GBM + Google | -0.043 (-0.065 to -0.020) | -0.013 (-0.038 to +0.013) | +0.009 (-0.008 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 14.4% (12.4% to 16.3%) | 25.5% (22.9% to 27.9%) | 44.1% (40.9% to 46.9%) |
| GBM | 14.6% (12.8% to 16.6%) | 26.4% (23.9% to 28.9%) | 45.0% (42.4% to 47.6%) |
| Google | 14.4% (12.1% to 16.2%) | 25.1% (22.6% to 27.8%) | 43.4% (40.7% to 46.3%) |
| GBM + Google | 15.1% (12.9% to 17.1%) | 25.9% (23.4% to 28.2%) | 44.5% (41.6% to 47.4%) |
| GBM, same formula without Google | 14.6% (12.8% to 16.6%) | 26.4% (23.9% to 28.9%) | 45.0% (42.4% to 47.6%) |
| GBM, tables only | 14.2% (12.3% to 16.1%) | 25.4% (23.0% to 28.0%) | 44.3% (41.4% to 47.1%) |
| GBM told the facts by hand | 15.5% (13.6% to 17.6%) | 26.6% (24.2% to 29.0%) | 45.1% (42.4% to 47.7%) |
| Google, tables only | 14.0% (12.1% to 16.0%) | 25.7% (23.1% to 28.2%) | 43.8% (41.0% to 46.6%) |
| Average of GBM and Google | 15.6% (13.3% to 17.2%) | 26.7% (24.0% to 29.1%) | 44.3% (41.6% to 47.2%) |
| The product's past return rate | 13.4% (11.2% to 15.6%) | 23.3% (20.5% to 25.7%) | 40.3% (37.5% to 43.4%) |
| True odds (the ceiling) | 23.6% (22.1% to 25.0%) | 37.3% (35.3% to 39.2%) | 55.3% (53.4% to 57.1%) |

## Twin orders: 194, of 194 customers

27.8% (22.7% to 33.5%) came back. Saying that of every order would give a log loss of 0.591 (0.542 to 0.645).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.455 (0.349 to 0.548) | 0.565 (0.485 to 0.648) | 0.645 (0.544 to 0.747) | 9.2 (7.8 to 10.9) | -9.2 (-10.6 to -7.7) |
| GBM | 0.589 (0.495 to 0.670) | 0.611 (0.526 to 0.699) | 0.613 (0.519 to 0.710) | 8.0 (6.5 to 9.4) | -8.0 (-9.4 to -6.5) |
| Google | 0.561 (0.477 to 0.643) | 0.650 (0.566 to 0.735) | 0.626 (0.543 to 0.711) | 8.9 (7.2 to 12.2) | +7.9 (+4.4 to +11.2) |
| GBM + Google | 0.335 (0.206 to 0.448) | 0.573 (0.490 to 0.658) | 0.703 (0.584 to 0.824) | 15.0 (13.3 to 16.9) | -15.0 (-16.9 to -13.3) |
| GBM, same formula without Google | 0.589 (0.495 to 0.670) | 0.611 (0.526 to 0.699) | 0.640 (0.537 to 0.745) | 12.2 (10.6 to 13.9) | -12.1 (-13.8 to -10.5) |
| GBM, tables only | 0.467 (0.360 to 0.561) | 0.567 (0.485 to 0.651) | 0.646 (0.542 to 0.747) | 9.7 (8.2 to 11.3) | -9.7 (-11.2 to -8.2) |
| GBM told the facts by hand | 0.753 (0.688 to 0.814) | 0.657 (0.571 to 0.746) | 0.563 (0.490 to 0.643) | 3.0 (2.2 to 4.9) | -2.8 (-4.3 to -1.3) |
| Google, tables only | 0.481 (0.380 to 0.572) | 0.576 (0.491 to 0.663) | 0.635 (0.537 to 0.738) | 7.8 (6.5 to 9.7) | -7.8 (-9.4 to -6.4) |
| Average of GBM and Google | 0.608 (0.528 to 0.685) | 0.656 (0.573 to 0.743) | 0.568 (0.496 to 0.644) | 4.2 (2.8 to 6.4) | -0.1 (-2.3 to +2.1) |
| The product's past return rate | 0.435 (0.338 to 0.527) | 0.571 (0.498 to 0.647) | 0.639 (0.540 to 0.735) | 9.3 (7.6 to 11.0) | -9.3 (-11.0 to -7.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.758 (0.679 to 0.832) | 0.502 (0.428 to 0.582) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.134 (-0.182 to -0.089) | -0.046 (-0.082 to -0.011) | +0.032 (+0.015 to +0.049) |
| Regression minus Google | -0.107 (-0.223 to +0.010) | -0.085 (-0.173 to +0.009) | +0.019 (-0.085 to +0.121) |
| Regression minus GBM + Google | +0.120 (+0.056 to +0.189) | -0.008 (-0.053 to +0.039) | -0.058 (-0.093 to -0.028) |
| GBM minus Google | +0.027 (-0.075 to +0.129) | -0.039 (-0.118 to +0.042) | -0.013 (-0.104 to +0.079) |
| GBM minus GBM + Google | +0.254 (+0.190 to +0.325) | +0.038 (-0.008 to +0.088) | -0.090 (-0.131 to -0.052) |
| Google minus GBM + Google | +0.227 (+0.105 to +0.359) | +0.077 (-0.019 to +0.170) | -0.077 (-0.195 to +0.042) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.9% (7.6% to 12.6%) | 18.1% (13.6% to 21.5%) | 30.1% (25.9% to 34.0%) |
| GBM | 11.6% (9.5% to 13.8%) | 21.1% (17.8% to 24.6%) | 34.2% (29.9% to 39.2%) |
| Google | 7.3% (4.8% to 10.6%) | 16.4% (12.0% to 18.8%) | 29.9% (25.4% to 34.1%) |
| GBM + Google | 8.7% (5.1% to 11.4%) | 17.1% (13.4% to 20.6%) | 29.9% (26.5% to 35.2%) |
| GBM, same formula without Google | 11.6% (9.5% to 13.8%) | 21.1% (17.8% to 24.6%) | 34.2% (29.9% to 39.2%) |
| GBM, tables only | 10.2% (7.6% to 12.7%) | 17.7% (13.5% to 21.7%) | 30.2% (26.4% to 34.7%) |
| GBM told the facts by hand | 13.4% (11.3% to 14.6%) | 23.7% (20.6% to 25.9%) | 39.3% (35.7% to 42.9%) |
| Google, tables only | 10.2% (7.9% to 12.4%) | 18.9% (15.5% to 22.1%) | 31.3% (27.3% to 35.3%) |
| Average of GBM and Google | 11.6% (8.4% to 13.6%) | 17.2% (14.3% to 21.5%) | 31.7% (28.1% to 36.5%) |
| The product's past return rate | 8.9% (7.5% to 10.1%) | 16.5% (14.4% to 18.4%) | 29.2% (26.0% to 32.4%) |
| True odds (the ceiling) | 14.4% (13.3% to 15.4%) | 26.5% (24.6% to 28.2%) | 45.8% (43.1% to 48.2%) |

## Twins: 97 pairs, 79 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 79 | All pairs, 97 | The other customer told something that is no problem with this product, 49 | The other customer told only of something that is over, and said so (few), 13 | The other customer told only of somebody else's problem (few), 17 | The other customer told nothing on the subject (few), 18 |
|---|---|---|---|---|---|---|
| Regression | 54.4% (43.0% to 65.0%) | 49.5% (39.2% to 59.8%) | 55.1% (40.8% to 68.2%) | 69.2% (42.4% to 92.3%) | 41.2% (17.6% to 64.7%) | 27.8% (11.1% to 50.9%) |
| GBM | 72.2% (61.4% to 81.0%) | 67.0% (56.7% to 76.3%) | 67.3% (53.4% to 79.6%) | 84.6% (57.8% to 100.0%) | 76.5% (52.7% to 94.1%) | 44.4% (22.2% to 66.7%) |
| Google | 84.8% (75.3% to 92.4%) | 82.5% (73.7% to 89.7%) | 77.5% (64.1% to 87.8%) | 100.0% (77.2% to 100.0%) | 94.1% (73.0% to 100.0%) | 72.2% (49.1% to 88.9%) |
| GBM + Google | 45.6% (34.2% to 57.0%) | 40.2% (30.9% to 50.5%) | 44.9% (30.6% to 59.2%) | 69.2% (42.4% to 92.3%) | 29.4% (11.8% to 53.1%) | 16.7% (0.0% to 39.2%) |
| GBM, same formula without Google | 72.2% (61.4% to 81.0%) | 67.0% (56.7% to 76.3%) | 67.3% (53.4% to 79.6%) | 84.6% (57.8% to 100.0%) | 76.5% (52.7% to 94.1%) | 44.4% (22.2% to 66.7%) |
| GBM, tables only | 55.7% (44.3% to 67.1%) | 50.5% (40.2% to 60.2%) | 53.1% (38.8% to 66.3%) | 69.2% (42.4% to 92.3%) | 52.9% (29.4% to 76.5%) | 27.8% (11.1% to 50.9%) |
| GBM told the facts by hand | 94.9% (87.7% to 98.7%) | 90.7% (83.3% to 95.9%) | 98.0% (89.3% to 100.0%) | 76.9% (49.7% to 100.0%) | 100.0% (81.6% to 100.0%) | 72.2% (49.1% to 94.4%) |
| Google, tables only | 58.2% (46.8% to 69.6%) | 51.5% (41.7% to 61.9%) | 51.0% (36.7% to 64.4%) | 84.6% (57.8% to 100.0%) | 58.8% (35.3% to 82.3%) | 22.2% (5.6% to 45.2%) |
| Average of GBM and Google | 88.6% (79.8% to 94.9%) | 83.5% (74.9% to 90.7%) | 81.6% (68.6% to 91.8%) | 100.0% (77.2% to 100.0%) | 100.0% (81.6% to 100.0%) | 61.1% (38.6% to 83.3%) |
| The product's past return rate | 50.0% (39.2% to 60.8%) | 50.0% (40.2% to 59.8%) | 50.0% (36.5% to 63.5%) | 50.0% (26.1% to 73.9%) | 50.0% (28.5% to 71.5%) | 50.0% (29.0% to 71.0%) |
| True odds (the ceiling) | 97.5% (91.2% to 100.0%) | 96.9% (91.3% to 100.0%) | 95.9% (86.3% to 100.0%) | 100.0% (77.2% to 100.0%) | 100.0% (81.6% to 100.0%) | 94.4% (74.2% to 100.0%) |
| Google, no photos | 81.0% (71.0% to 89.9%) | 74.2% (64.7% to 82.5%) | 71.4% (57.6% to 83.7%) | 100.0% (77.2% to 100.0%) | 94.1% (73.0% to 100.0%) | 44.4% (22.2% to 66.7%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.6% (39.8% to 61.4%) | 50.5% (40.7% to 60.2%) |
| More returns refused | 50.0% (39.2% to 60.8%) | 50.0% (40.2% to 59.8%) |
| More text by the customer, clearly above 50% | 63.3% (52.3% to 73.4%) | 61.3% (51.4% to 71.1%) |
| More conversations | 50.0% (39.2% to 60.8%) | 49.0% (39.2% to 58.8%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told (few) | 23 | 0.85 (0.60 to 0.94) | 0.89 (0.69 to 0.95) | 0.37 (-0.09 to 0.69) | 0.75 (0.46 to 0.90) |
| Runs into something told in words only (few) | 20 | 0.84 (0.58 to 0.95) | 0.87 (0.63 to 0.95) | 0.26 (-0.23 to 0.69) | 0.74 (0.38 to 0.90) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| Runs into something never told (few) | 30 | 0.69 (0.39 to 0.88) | 0.71 (0.43 to 0.89) | 0.70 (0.42 to 0.88) | 0.70 (0.41 to 0.88) |
| Runs into nothing | 1,044 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.86) | 0.76 (0.72 to 0.79) | 0.82 (0.79 to 0.84) |
| False lead: told, but said to be over, or no problem here | 88 | 0.89 (0.81 to 0.95) | 0.89 (0.79 to 0.95) | 0.80 (0.68 to 0.87) | 0.86 (0.76 to 0.93) |
| Last contact by email | 389 | 0.84 (0.80 to 0.87) | 0.85 (0.82 to 0.88) | 0.78 (0.73 to 0.82) | 0.82 (0.77 to 0.85) |
| Last contact by chat | 273 | 0.77 (0.71 to 0.83) | 0.80 (0.74 to 0.84) | 0.74 (0.68 to 0.80) | 0.77 (0.71 to 0.82) |
| Last contact by phone | 435 | 0.84 (0.80 to 0.86) | 0.85 (0.82 to 0.88) | 0.76 (0.71 to 0.80) | 0.82 (0.78 to 0.85) |
| 1 conversation | 187 | 0.75 (0.67 to 0.81) | 0.78 (0.70 to 0.83) | 0.73 (0.66 to 0.80) | 0.76 (0.68 to 0.83) |
| 2 or 3 conversations | 304 | 0.86 (0.82 to 0.89) | 0.86 (0.82 to 0.89) | 0.79 (0.74 to 0.83) | 0.84 (0.80 to 0.87) |
| 4 to 7 conversations | 321 | 0.78 (0.72 to 0.83) | 0.81 (0.77 to 0.85) | 0.71 (0.65 to 0.77) | 0.78 (0.72 to 0.82) |
| 8 or more conversations | 285 | 0.86 (0.81 to 0.89) | 0.87 (0.82 to 0.90) | 0.79 (0.73 to 0.83) | 0.83 (0.77 to 0.87) |
| Was denied a return before | 202 | 0.85 (0.80 to 0.89) | 0.87 (0.82 to 0.90) | 0.76 (0.68 to 0.82) | 0.84 (0.78 to 0.88) |
| Told the shop a fact while being denied a return (few) | 1 | - | - | - | - |
| Never denied a return | 895 | 0.81 (0.78 to 0.84) | 0.83 (0.80 to 0.85) | 0.76 (0.73 to 0.79) | 0.79 (0.76 to 0.82) |
| Had an approved return that was never sent | 236 | 0.80 (0.73 to 0.86) | 0.83 (0.76 to 0.88) | 0.79 (0.73 to 0.84) | 0.80 (0.72 to 0.85) |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent | 861 | 0.82 (0.80 to 0.85) | 0.84 (0.82 to 0.86) | 0.76 (0.72 to 0.79) | 0.81 (0.78 to 0.83) |
| Customer for less than a year | 138 | 0.77 (0.69 to 0.84) | 0.79 (0.71 to 0.85) | 0.70 (0.59 to 0.78) | 0.76 (0.67 to 0.83) |
| Customer for a year or more | 959 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.87) | 0.77 (0.74 to 0.80) | 0.81 (0.79 to 0.84) |
| On sale for less than 3 months | 77 | 0.77 (0.63 to 0.85) | 0.81 (0.69 to 0.87) | 0.66 (0.49 to 0.78) | 0.75 (0.59 to 0.85) |
| On sale for 3 months or more | 1,020 | 0.82 (0.80 to 0.85) | 0.84 (0.82 to 0.86) | 0.77 (0.74 to 0.80) | 0.81 (0.78 to 0.83) |
| No photo in any conversation | 689 | 0.81 (0.78 to 0.84) | 0.83 (0.80 to 0.85) | 0.74 (0.70 to 0.78) | 0.80 (0.76 to 0.83) |
| At least one photo | 408 | 0.83 (0.79 to 0.86) | 0.85 (0.82 to 0.88) | 0.78 (0.74 to 0.82) | 0.82 (0.78 to 0.86) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 85 | 81.2% (71.6% to 89.4%) | 66 | 89.4% (79.7% to 95.5%) | 80.3% (69.2% to 89.4%) |
| told by photo only (few) | 29 | 27.6% (13.8% to 45.7%) | 28 | 67.9% (49.3% to 85.7%) | 39.3% (21.4% to 57.6%) |
| told in words and by photo (few) | 5 | 40.0% | 3 | 66.7% | 33.3% |
| never told (few) | 29 | 3.5% (0.0% to 17.2%) | 0 | - | - |
| told less than 3 months ago (few) | 9 | 66.7% | 1 | 100.0% | 0.0% |
| told 3 to 12 months ago (few) | 26 | 73.1% (53.9% to 88.5%) | 23 | 82.6% (62.9% to 95.7%) | 52.2% (33.0% to 70.8%) |
| told 1 to 2 years ago (few) | 25 | 60.0% (40.0% to 80.0%) | 21 | 81.0% (60.0% to 95.2%) | 85.7% (65.4% to 100.0%) |
| told more than 2 years ago | 59 | 66.1% (53.4% to 78.0%) | 52 | 82.7% (70.3% to 94.2%) | 67.3% (53.8% to 78.8%) |
| told by email | 47 | 66.0% (51.1% to 78.7%) | 40 | 82.5% (68.0% to 92.6%) | 67.5% (52.0% to 80.1%) |
| told by chat | 34 | 50.0% (32.4% to 67.7%) | 28 | 71.4% (52.9% to 89.3%) | 53.6% (35.7% to 71.4%) |
| told by phone | 38 | 81.6% (66.6% to 92.1%) | 29 | 93.1% (78.0% to 100.0%) | 79.3% (61.6% to 93.1%) |
| told no fact while being denied a return | 117 | 66.7% (57.7% to 75.2%) | 95 | 83.2% (74.4% to 89.5%) | 67.4% (57.4% to 76.8%) |
| told a fact while being denied a return (few) | 2 | 50.0% | 2 | 50.0% | 50.0% |
| told no fact about a return approved but never sent | 118 | 66.1% (56.8% to 74.6%) | 96 | 82.3% (73.5% to 89.6%) | 66.7% (56.8% to 76.0%) |
| told a fact about a return approved but never sent (few) | 1 | 100.0% | 1 | 100.0% | 100.0% |
| 1 conversation (few) | 23 | 60.9% (40.8% to 78.3%) | 20 | 80.0% (58.4% to 95.0%) | 75.0% (53.1% to 90.0%) |
| 2 or 3 conversations | 38 | 73.7% (57.9% to 86.8%) | 33 | 75.8% (59.0% to 90.9%) | 63.6% (45.5% to 78.9%) |
| 4 to 7 conversations | 34 | 61.8% (44.1% to 76.5%) | 28 | 89.3% (72.8% to 100.0%) | 75.0% (56.6% to 89.3%) |
| 8 or more conversations (few) | 24 | 66.7% (45.8% to 83.3%) | 16 | 87.5% (64.0% to 100.0%) | 50.0% (25.0% to 75.0%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 13 | 46.2% (23.1% to 70.9%) | 11 | 81.8% (52.3% to 100.0%) | 63.6% (27.3% to 90.9%) | 4 | 0.0% |
| iphone_home (few) | 9 | 100.0% | 7 | 100.0% | 100.0% | 10 | 0.0% (0.0% to 27.8%) |
| hates_assembly (few) | 8 | 50.0% | 7 | 71.4% | 57.1% | 0 | - |
| orders_to_compare (few) | 8 | 0.0% | 5 | 100.0% | 80.0% | 15 | 0.0% (0.0% to 20.4%) |
| wide_feet (few) | 7 | 100.0% | 5 | 100.0% | 80.0% | 3 | 0.0% |
| no_apps (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 1 | 0.0% |
| petite (few) | 5 | 40.0% | 3 | 66.7% | 33.3% | 13 | 0.0% (0.0% to 22.8%) |
| sleeps_hot (few) | 5 | 100.0% | 4 | 100.0% | 100.0% | 1 | 0.0% |
| big_dog (few) | 4 | 100.0% | 4 | 75.0% | 100.0% | 2 | 0.0% |
| helps_parent (few) | 4 | 0.0% | 4 | 50.0% | 50.0% | 7 | 0.0% |
| low_sugar (few) | 4 | 50.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| one_event (few) | 4 | 0.0% | 4 | 75.0% | 50.0% | 2 | 0.0% |
| tiny_counter (few) | 4 | 100.0% | 4 | 75.0% | 25.0% | 7 | 0.0% |
| android_home (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 6 | 0.0% |
| between_sizes (few) | 3 | 66.7% | 2 | 50.0% | 50.0% | 8 | 0.0% |
| no_plastic_food (few) | 3 | 100.0% | 3 | 100.0% | 66.7% | 2 | 0.0% |
| small_hands (few) | 3 | 66.7% | 3 | 33.3% | 66.7% | 1 | 0.0% |
| wool_itch (few) | 3 | 100.0% | 2 | 100.0% | 0.0% | 7 | 0.0% |
| fragrance_sensitive (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 3 | 0.0% |
| induction_hob (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 1 | 0.0% |
| nickel_allergy (few) | 2 | 100.0% | 2 | 50.0% | 50.0% | 3 | 0.0% |
| no_drilling (few) | 2 | 100.0% | 2 | 100.0% | 50.0% | 3 | 0.0% |
| no_outdoor_space (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| partner_vetoes (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 9 | 0.0% |
| vegan (few) | 2 | 100.0% | 0 | - | - | 4 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| gluten_free (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| hates_synthetics (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 13 | 15.4% (0.0% to 42.2%) |
| heavy_chewer (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 4 | 0.0% |
| mouthing_toddler (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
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
| everyday | 1,051 | 22 | 0.941 (0.877 to 0.988) | 63.6% (40.9% to 86.4%) | 0.6% (0.2% to 1.3%) |
| twins | 194 | 97 | 0.888 (0.838 to 0.929) | 67.0% (57.2% to 76.3%) | 3.1% (0.0% to 8.7%) |

### What the photos add

Everyday orders with a photo in view, 407: ranking score 0.782 (0.741 to 0.820) with photos, 0.788 (0.747 to 0.825) without, difference -0.005 (-0.017 to +0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 66 | 89.4% (79.7% to 95.5%) | 89.4% (79.7% to 95.5%) | +0.0 (-4.3 to +4.3) |
| told by photo only (few) | 28 | 67.9% (49.3% to 85.7%) | 39.3% (21.4% to 57.6%) | +28.6 (+8.3 to +50.0) |
| told in words and by photo (few) | 3 | 66.7% | 66.7% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 30 | 18 | -0.27 (-0.48 to -0.04) | -0.16 (-0.34 to +0.02) | -0.24 (-0.41 to -0.05) |
| twins, over or somebody else's, against all others | 30 | 67 | -0.31 (-0.52 to -0.09) | -0.15 (-0.33 to +0.02) | -0.21 (-0.40 to -0.04) |
| twins, over | 13 | 18 | -0.40 (-0.70 to -0.06) | -0.24 (-0.44 to +0.00) | -0.35 (-0.55 to -0.11) |
| twins, somebody else's | 17 | 18 | -0.17 (-0.39 to +0.06) | -0.11 (-0.32 to +0.14) | -0.16 (-0.37 to +0.08) |
| twins, no problem with this product | 49 | 18 | +0.06 (-0.19 to +0.31) | -0.01 (-0.20 to +0.17) | -0.03 (-0.22 to +0.15) |
| everyday, any | 76 | 924 | +0.19 (+0.06 to +0.31) | +0.07 (-0.07 to +0.20) | +0.07 (-0.07 to +0.20) |
| everyday, over | 0 | 924 | - | - | - |
| everyday, no problem with this product | 76 | 924 | +0.19 (+0.06 to +0.31) | +0.07 (-0.07 to +0.20) | +0.07 (-0.07 to +0.20) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 1,292 | 0 | 0 | 8,711,688 | 5,234 | 41,484 | 0.63 |
| test | tables | 1,294 | 0 | 0 | 5,271,927 | 3,244 | 24,359 | 0.47 |
| test | no_photos | 484 | 0 | 0 | 4,142,230 | 7,448 | 39,844 | 0.57 |
| past | messy | 626 | 0 | 0 | 2,686,779 | 3,193 | 27,149 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KBE6VN5H7FT | Dialogue Speaker for TV, ARC | 13% | 17% | 55% | 10% | 57% | no |
| Twins: told by photo only | KR8TXAH68KY | Hoodie, Boxy Fit, Heavy Fleece | 21% | 19% | 30% | 11% | 47% | yes |
| Twins: told something that is no problem with this product | KBT6XSVGKGM | Indoor Herb Garden Kit with Grow Light | 27% | 25% | 22% | 16% | 23% | no |
| Twins: told only old news or somebody else's problem | K93ZBJBVXJ2 | Fleece Donut Dog Bed, 30 in | 11% | 10% | 16% | 9% | 6% | no |
| Twins: told nothing on the subject | KESP6929SBM | Arc Floor Lamp with Marble Base | 13% | 10% | 18% | 10% | 8% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 22% | 70% | yes |
| Everyday: runs into something a photo showed | K2ZQ2PHW4RT | Women's Satin Pajama Set, Notch Collar | 9% | 11% | 9% | 8% | 27% | yes |
| Everyday: runs into something never told | K5N6VMXJBBE | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 20% | 54% | yes |
| Everyday: a false lead | KJ55M2SH2BV | World Spice Collection, 20 Jars | 4% | 3% | 12% | 4% | 3% | no |
| Everyday: runs into nothing and came back | KV6XHPEENWC | Concert Ukulele with Gig Bag | 15% | 14% | 17% | 13% | 33% | yes |
| Everyday: runs into nothing and was kept | KJXMC8Q36R4 | Home Tool Kit, 148 Pieces | 10% | 10% | 11% | 9% | 12% | no |
| All test orders: the customer told a fact while being denied a return | KR9Z4YCDCWS | Men's Side-Elastic Relaxed Pants | 20% | 23% | 38% | 12% | 27% | no |
