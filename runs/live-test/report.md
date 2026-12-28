# Report: live-test

> **PROVISIONAL: 853 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 414 of 9,410 past orders.**

Made 2026-12-28 22:37 UTC from 853 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.070 (-0.095 to -0.047), n = 735 of 655 customers<br>What M1 can show is limited: 17 of these orders (2.3% (1.3% to 3.7%)) run into something the customer had told. Knowing all of that perfectly adds 0.027 (0.012 to 0.046) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.064 (-0.090 to -0.040), n = 735 of 655 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.013 (-0.025 to -0.002), n = 735 of 655 customers<br>With doubt about the formula's weights: -0.013 (-0.073 to +0.046). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.016 (-0.033 to +0.001), n = 735 of 655 customers<br>The gain is too small to matter. |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | undecided, so far | Google, hard twins: right twins 85.7% (73.3% to 93.9%), n = 49<br>Google minus GBM, hard twins: right twins +10.2 (-4.2 to +24.5) points, n = 49<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 65.3%).<br>Hard pairs whose other customer told of something harmless here (few), 28: Google 75.0% (56.6% to 89.3%), GBM 71.4% (52.9% to 85.7%).<br>Hard pairs whose other customer told of something over, and said so (few), 8: Google 100.0%, GBM 87.5%.<br>Of these, an agent answered that it does not stand in the way (few), 5: Google 100.0%, GBM 80.0%.<br>Of these, an agent did not answer that it does not stand in the way (few), 3: Google 100.0%, GBM 100.0%.<br>Hard pairs whose other customer told of somebody else's problem (few), 13: Google 100.0% (77.2% to 100.0%), GBM 76.9% (49.7% to 100.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.6 (2.8 to 4.5) points, n = 735 of 655 customers<br>Google, everyday: too high (+) or too low (-) by +3.6 (+2.7 to +4.5) points, n = 735 of 655 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 70.0% (39.7% to 100.0%), n = 10<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 70.0% (39.7% to 100.0%), n = 10<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +0.0 (-30.0 to +30.0) points, n = 10<br>Too few customers or pairs for a verdict.<br>These 10 pairs (few): 70.0% (39.7% to 100.0%) with photos, 70.0% (39.7% to 100.0%) without. The photos move Google from the wrong customer to the right one in 1 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 7 pairs (few) remain without the 3 in which a customer's words describe another view than the picture: 71.4% with photos, 85.7% without. The photos move Google from the wrong customer to the right one in 0 pairs and from the right one to the wrong one in 1.<br>All 10 hard pairs told by photo only (few): 70.0% (39.7% to 100.0%) with photos, 70.0% (39.7% to 100.0%) without. The photos move Google from the wrong customer to the right one in 1 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 50.0% (23.7% to 76.3%) of them. |
| 7 | Is it fooled by old news and other people's problems? | undecided, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.299 (-0.571 to 0.006), n = 10<br>Too few customers or pairs for a verdict. |
| 8 | Is it worth turning conversations into columns for the GBM? | undecided, so far | GBM minus GBM, tables only, everyday: ranking score +0.006 (-0.001 to +0.013), n = 735 of 655 customers |

## Everyday orders: 735, of 655 customers

Orders of one customer are alike, so they tell as much as 691 independent orders would about the true odds, and as 735 about what came back.

15.5% (13.0% to 18.1%) came back. Saying that of every order would give a log loss of 0.431 (0.389 to 0.475).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.808 (0.776 to 0.836) | 0.712 (0.663 to 0.764) | 0.397 (0.351 to 0.443) | 0.6 (0.4 to 1.5) | +0.4 (-0.4 to +1.2) |
| GBM | 0.828 (0.799 to 0.852) | 0.706 (0.657 to 0.757) | 0.401 (0.354 to 0.448) | 0.5 (0.4 to 1.5) | +0.4 (-0.4 to +1.1) |
| Google | 0.758 (0.720 to 0.790) | 0.682 (0.631 to 0.733) | 0.418 (0.374 to 0.462) | 3.6 (2.8 to 4.5) | +3.6 (+2.7 to +4.5) |
| GBM + Google | 0.815 (0.784 to 0.840) | 0.702 (0.652 to 0.754) | 0.410 (0.361 to 0.462) | 3.4 (2.6 to 4.2) | -2.3 (-3.2 to -1.5) |
| GBM, same formula without Google | 0.828 (0.799 to 0.852) | 0.706 (0.657 to 0.757) | 0.406 (0.358 to 0.457) | 2.6 (1.9 to 3.5) | -2.0 (-2.8 to -1.2) |
| GBM, tables only | 0.822 (0.793 to 0.848) | 0.705 (0.655 to 0.758) | 0.400 (0.354 to 0.447) | 0.7 (0.5 to 1.6) | +0.5 (-0.3 to +1.2) |
| GBM told the facts by hand | 0.834 (0.807 to 0.858) | 0.713 (0.664 to 0.762) | 0.398 (0.352 to 0.445) | 0.9 (0.6 to 1.7) | +0.4 (-0.4 to +1.1) |
| Google, tables only | 0.774 (0.739 to 0.804) | 0.694 (0.643 to 0.747) | 0.408 (0.361 to 0.456) | 2.0 (1.4 to 2.9) | +1.5 (+0.7 to +2.4) |
| Average of GBM and Google | 0.812 (0.781 to 0.839) | 0.697 (0.648 to 0.747) | 0.404 (0.360 to 0.448) | 2.0 (1.3 to 2.8) | +2.0 (+1.2 to +2.8) |
| The product's past return rate | 0.746 (0.705 to 0.778) | 0.691 (0.637 to 0.744) | 0.403 (0.355 to 0.452) | 1.0 (0.6 to 1.9) | +0.5 (-0.4 to +1.3) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.765 (0.721 to 0.812) | 0.369 (0.321 to 0.418) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.020 (-0.030 to -0.010) | +0.006 (-0.006 to +0.017) | -0.004 (-0.008 to +0.001) |
| Regression minus Google | +0.050 (+0.026 to +0.075) | +0.030 (+0.000 to +0.061) | -0.021 (-0.037 to -0.005) |
| Regression minus GBM + Google | -0.007 (-0.019 to +0.006) | +0.011 (-0.006 to +0.027) | -0.013 (-0.026 to -0.002) |
| GBM minus Google | +0.070 (+0.047 to +0.095) | +0.025 (-0.001 to +0.051) | -0.017 (-0.032 to -0.002) |
| GBM minus GBM + Google | +0.013 (+0.002 to +0.025) | +0.005 (-0.009 to +0.021) | -0.010 (-0.022 to +0.001) |
| Google minus GBM + Google | -0.057 (-0.083 to -0.032) | -0.020 (-0.048 to +0.009) | +0.007 (-0.013 to +0.026) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 14.3% (11.6% to 16.5%) | 25.0% (21.9% to 27.9%) | 42.2% (38.8% to 46.0%) |
| GBM | 13.7% (11.5% to 16.1%) | 25.5% (22.3% to 28.2%) | 43.6% (40.4% to 46.9%) |
| Google | 12.9% (10.4% to 15.5%) | 23.4% (20.3% to 26.6%) | 42.1% (38.5% to 45.5%) |
| GBM + Google | 14.8% (12.4% to 17.7%) | 24.9% (21.8% to 28.1%) | 42.7% (39.3% to 46.1%) |
| GBM, same formula without Google | 13.7% (11.5% to 16.1%) | 25.5% (22.3% to 28.2%) | 43.6% (40.4% to 46.9%) |
| GBM, tables only | 13.8% (11.5% to 16.2%) | 24.7% (21.9% to 27.9%) | 42.6% (39.3% to 46.1%) |
| GBM told the facts by hand | 14.2% (12.2% to 17.1%) | 25.6% (22.7% to 28.5%) | 44.1% (40.6% to 47.3%) |
| Google, tables only | 13.8% (11.2% to 16.1%) | 24.9% (21.6% to 27.9%) | 42.0% (38.8% to 45.9%) |
| Average of GBM and Google | 13.9% (11.4% to 16.6%) | 25.7% (22.4% to 28.5%) | 42.2% (39.1% to 45.9%) |
| The product's past return rate | 12.7% (10.1% to 15.5%) | 23.4% (20.0% to 26.4%) | 40.7% (37.0% to 43.8%) |
| True odds (the ceiling) | 23.0% (21.1% to 24.7%) | 36.5% (34.1% to 38.6%) | 54.7% (52.3% to 56.8%) |

## Twin orders: 118, of 118 customers

27.1% (20.3% to 34.8%) came back. Saying that of every order would give a log loss of 0.584 (0.517 to 0.660).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.457 (0.304 to 0.573) | 0.539 (0.426 to 0.652) | 0.653 (0.515 to 0.801) | 8.7 (7.0 to 10.7) | -8.7 (-10.7 to -6.9) |
| GBM | 0.584 (0.448 to 0.696) | 0.593 (0.475 to 0.712) | 0.620 (0.493 to 0.756) | 7.4 (5.7 to 9.3) | -7.4 (-9.3 to -5.6) |
| Google | 0.548 (0.428 to 0.657) | 0.697 (0.593 to 0.802) | 0.578 (0.483 to 0.684) | 8.9 (7.0 to 13.7) | +8.1 (+3.8 to +12.3) |
| GBM + Google | 0.409 (0.237 to 0.549) | 0.542 (0.422 to 0.658) | 0.694 (0.539 to 0.858) | 13.2 (11.0 to 15.5) | -13.2 (-15.5 to -11.0) |
| GBM, same formula without Google | 0.584 (0.448 to 0.696) | 0.593 (0.475 to 0.712) | 0.641 (0.505 to 0.783) | 10.9 (8.9 to 13.0) | -10.8 (-12.9 to -8.8) |
| GBM, tables only | 0.465 (0.309 to 0.587) | 0.537 (0.424 to 0.647) | 0.657 (0.516 to 0.803) | 9.2 (7.5 to 11.1) | -9.2 (-11.0 to -7.3) |
| GBM told the facts by hand | 0.735 (0.637 to 0.815) | 0.666 (0.560 to 0.781) | 0.550 (0.455 to 0.655) | 3.2 (1.9 to 5.3) | -2.3 (-4.2 to -0.4) |
| Google, tables only | 0.475 (0.330 to 0.588) | 0.552 (0.424 to 0.678) | 0.634 (0.493 to 0.780) | 8.0 (6.3 to 10.1) | -8.0 (-10.0 to -6.1) |
| Average of GBM and Google | 0.599 (0.482 to 0.705) | 0.683 (0.580 to 0.788) | 0.542 (0.456 to 0.639) | 4.3 (2.5 to 7.4) | +0.4 (-2.5 to +3.1) |
| The product's past return rate | 0.454 (0.328 to 0.563) | 0.540 (0.429 to 0.651) | 0.649 (0.513 to 0.792) | 8.5 (6.6 to 10.4) | -8.5 (-10.4 to -6.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.826 (0.744 to 0.902) | 0.446 (0.368 to 0.538) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.127 (-0.197 to -0.071) | -0.053 (-0.104 to -0.006) | +0.033 (+0.009 to +0.059) |
| Regression minus Google | -0.091 (-0.251 to +0.053) | -0.158 (-0.286 to -0.036) | +0.075 (-0.065 to +0.217) |
| Regression minus GBM + Google | +0.048 (-0.019 to +0.114) | -0.003 (-0.059 to +0.052) | -0.041 (-0.081 to -0.004) |
| GBM minus Google | +0.036 (-0.101 to +0.166) | -0.104 (-0.228 to +0.008) | +0.042 (-0.086 to +0.172) |
| GBM minus GBM + Google | +0.175 (+0.116 to +0.247) | +0.050 (+0.001 to +0.100) | -0.074 (-0.123 to -0.026) |
| Google minus GBM + Google | +0.139 (-0.006 to +0.305) | +0.154 (+0.036 to +0.287) | -0.116 (-0.271 to +0.041) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.3% (5.2% to 13.9%) | 15.6% (11.3% to 21.2%) | 31.9% (25.1% to 37.7%) |
| GBM | 11.2% (6.7% to 15.2%) | 20.6% (14.0% to 24.9%) | 33.6% (27.9% to 40.4%) |
| Google | 5.6% (3.5% to 9.7%) | 13.8% (9.7% to 16.9%) | 30.6% (24.5% to 34.6%) |
| GBM + Google | 10.9% (6.1% to 14.1%) | 16.6% (11.9% to 22.9%) | 32.8% (26.0% to 38.0%) |
| GBM, same formula without Google | 11.2% (6.7% to 15.2%) | 20.6% (14.0% to 24.9%) | 33.6% (27.9% to 40.4%) |
| GBM, tables only | 9.2% (4.9% to 13.5%) | 15.8% (11.4% to 22.0%) | 30.9% (25.8% to 37.2%) |
| GBM told the facts by hand | 11.8% (8.9% to 15.3%) | 22.9% (18.3% to 26.5%) | 41.2% (35.9% to 45.2%) |
| Google, tables only | 11.4% (7.2% to 14.1%) | 18.1% (13.2% to 22.7%) | 30.9% (25.0% to 35.8%) |
| Average of GBM and Google | 8.9% (6.0% to 11.7%) | 16.0% (12.5% to 19.9%) | 33.1% (27.2% to 37.6%) |
| The product's past return rate | 8.7% (7.1% to 10.0%) | 16.5% (12.4% to 18.2%) | 28.4% (23.5% to 32.0%) |
| True odds (the ceiling) | 14.7% (12.9% to 16.1%) | 26.7% (24.0% to 29.2%) | 45.6% (41.8% to 49.1%) |

## Twins: 59 pairs, 49 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 49 | All pairs, 59 | The other customer told something that is no problem with this product (few), 28 | The other customer told only of something that is over, and said so (few), 8 | The other customer told only of somebody else's problem (few), 13 | The other customer told nothing on the subject (few), 10 |
|---|---|---|---|---|---|---|
| Regression | 53.1% (38.8% to 67.3%) | 47.5% (35.3% to 61.0%) | 53.6% (35.7% to 71.4%) | 75.0% | 38.5% (15.4% to 69.2%) | 20.0% (0.0% to 51.0%) |
| GBM | 75.5% (61.9% to 85.7%) | 67.8% (55.1% to 79.7%) | 71.4% (52.9% to 85.7%) | 87.5% | 76.9% (49.7% to 100.0%) | 30.0% (0.0% to 60.3%) |
| Google | 85.7% (73.3% to 93.9%) | 81.4% (69.6% to 91.5%) | 75.0% (56.6% to 89.3%) | 100.0% | 100.0% (77.2% to 100.0%) | 60.0% (30.0% to 90.0%) |
| GBM + Google | 40.8% (26.5% to 55.1%) | 37.3% (25.4% to 50.0%) | 42.9% (25.0% to 60.9%) | 62.5% | 23.1% (0.0% to 50.3%) | 20.0% (0.0% to 51.0%) |
| GBM, same formula without Google | 75.5% (61.9% to 85.7%) | 67.8% (55.1% to 79.7%) | 71.4% (52.9% to 85.7%) | 87.5% | 76.9% (49.7% to 100.0%) | 30.0% (0.0% to 60.3%) |
| GBM, tables only | 57.1% (42.9% to 71.4%) | 50.8% (38.4% to 64.4%) | 57.1% (39.1% to 75.0%) | 75.0% | 46.2% (23.1% to 76.9%) | 20.0% (0.0% to 51.0%) |
| GBM told the facts by hand | 93.9% (83.5% to 100.0%) | 89.8% (79.5% to 96.6%) | 96.4% (82.3% to 100.0%) | 75.0% | 100.0% (77.2% to 100.0%) | 70.0% (39.7% to 100.0%) |
| Google, tables only | 61.2% (46.9% to 75.5%) | 54.2% (40.7% to 66.3%) | 60.7% (42.4% to 78.6%) | 75.0% | 53.8% (23.1% to 84.6%) | 20.0% (0.0% to 51.0%) |
| Average of GBM and Google | 89.8% (78.2% to 98.0%) | 83.0% (71.5% to 91.5%) | 82.1% (64.4% to 96.4%) | 100.0% | 100.0% (77.2% to 100.0%) | 50.0% (20.0% to 80.0%) |
| The product's past return rate | 50.0% (36.5% to 63.5%) | 50.0% (37.6% to 62.4%) | 50.0% (32.6% to 67.4%) | 50.0% | 50.0% (26.1% to 73.9%) | 50.0% (23.7% to 76.3%) |
| True odds (the ceiling) | 100.0% (92.7% to 100.0%) | 100.0% (93.9% to 100.0%) | 100.0% (87.9% to 100.0%) | 100.0% | 100.0% (77.2% to 100.0%) | 100.0% (72.2% to 100.0%) |
| Google, no photos | 85.7% (73.3% to 93.9%) | 76.3% (64.0% to 86.4%) | 75.0% (56.6% to 89.3%) | 100.0% | 100.0% (77.2% to 100.0%) | 30.0% (0.0% to 60.3%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 51.0% (37.5% to 64.4%) | 50.8% (38.4% to 63.2%) |
| More returns refused | 50.0% (36.5% to 63.5%) | 50.0% (37.6% to 62.4%) |
| More text by the customer, clearly above 50% | 65.3% (51.0% to 77.5%) | 62.7% (49.1% to 74.6%) |
| More conversations | 51.0% (37.5% to 64.4%) | 50.8% (38.4% to 63.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told (few) | 17 | 0.84 (0.52 to 0.95) | 0.84 (0.49 to 0.96) | 0.29 (-0.28 to 0.70) | 0.76 (0.39 to 0.92) |
| Runs into something told in words only (few) | 15 | 0.85 (0.56 to 0.96) | 0.84 (0.50 to 0.97) | 0.16 (-0.41 to 0.65) | 0.77 (0.38 to 0.96) |
| Runs into something told by photo only (few) | 0 | - | - | - | - |
| Runs into something told in words and by photo (few) | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| Runs into something never told (few) | 17 | 0.87 (0.67 to 0.95) | 0.86 (0.64 to 0.96) | 0.86 (0.65 to 0.96) | 0.86 (0.61 to 0.96) |
| Runs into nothing | 701 | 0.82 (0.78 to 0.84) | 0.83 (0.80 to 0.86) | 0.75 (0.71 to 0.78) | 0.83 (0.80 to 0.85) |
| False lead: told, but said to be over, or no problem here | 52 | 0.86 (0.71 to 0.94) | 0.87 (0.73 to 0.96) | 0.74 (0.56 to 0.87) | 0.87 (0.73 to 0.95) |
| Last contact by email | 261 | 0.82 (0.77 to 0.87) | 0.84 (0.79 to 0.88) | 0.78 (0.72 to 0.83) | 0.82 (0.77 to 0.86) |
| Last contact by chat | 195 | 0.74 (0.65 to 0.81) | 0.77 (0.69 to 0.84) | 0.72 (0.63 to 0.78) | 0.76 (0.68 to 0.82) |
| Last contact by phone | 279 | 0.85 (0.81 to 0.88) | 0.86 (0.82 to 0.89) | 0.77 (0.71 to 0.82) | 0.85 (0.81 to 0.88) |
| 1 conversation | 130 | 0.72 (0.62 to 0.80) | 0.76 (0.66 to 0.82) | 0.74 (0.65 to 0.81) | 0.75 (0.66 to 0.82) |
| 2 or 3 conversations | 209 | 0.85 (0.79 to 0.89) | 0.85 (0.80 to 0.89) | 0.80 (0.73 to 0.84) | 0.84 (0.79 to 0.88) |
| 4 to 7 conversations | 209 | 0.76 (0.68 to 0.83) | 0.81 (0.74 to 0.85) | 0.70 (0.62 to 0.78) | 0.79 (0.72 to 0.84) |
| 8 or more conversations | 187 | 0.86 (0.81 to 0.90) | 0.87 (0.82 to 0.90) | 0.77 (0.69 to 0.82) | 0.85 (0.80 to 0.89) |
| Was denied a return before | 140 | 0.84 (0.77 to 0.90) | 0.86 (0.79 to 0.90) | 0.73 (0.62 to 0.81) | 0.84 (0.77 to 0.89) |
| Told the shop a fact while being denied a return (few) | 1 | - | - | - | - |
| Never denied a return | 595 | 0.80 (0.76 to 0.83) | 0.82 (0.79 to 0.85) | 0.76 (0.72 to 0.80) | 0.81 (0.77 to 0.84) |
| Had an approved return that was never sent | 165 | 0.76 (0.66 to 0.84) | 0.79 (0.71 to 0.86) | 0.75 (0.67 to 0.82) | 0.78 (0.69 to 0.85) |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent | 570 | 0.82 (0.78 to 0.85) | 0.84 (0.80 to 0.86) | 0.76 (0.72 to 0.80) | 0.82 (0.79 to 0.85) |
| Customer for less than a year | 86 | 0.76 (0.63 to 0.84) | 0.77 (0.65 to 0.86) | 0.74 (0.61 to 0.83) | 0.77 (0.65 to 0.86) |
| Customer for a year or more | 649 | 0.81 (0.78 to 0.85) | 0.83 (0.80 to 0.86) | 0.76 (0.72 to 0.80) | 0.82 (0.79 to 0.85) |
| On sale for less than 3 months | 49 | 0.69 (0.47 to 0.82) | 0.74 (0.56 to 0.84) | 0.60 (0.37 to 0.77) | 0.68 (0.45 to 0.83) |
| On sale for 3 months or more | 686 | 0.81 (0.78 to 0.84) | 0.83 (0.80 to 0.86) | 0.77 (0.73 to 0.80) | 0.82 (0.79 to 0.85) |
| No photo in any conversation | 468 | 0.81 (0.76 to 0.84) | 0.82 (0.79 to 0.86) | 0.75 (0.70 to 0.79) | 0.81 (0.77 to 0.85) |
| At least one photo | 267 | 0.80 (0.74 to 0.84) | 0.82 (0.77 to 0.86) | 0.75 (0.69 to 0.80) | 0.82 (0.76 to 0.86) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 55 | 80.0% (67.6% to 89.1%) | 40 | 90.0% (77.0% to 97.5%) | 82.5% (68.0% to 92.5%) |
| told by photo only (few) | 17 | 29.4% (11.8% to 53.1%) | 17 | 58.8% (35.3% to 82.3%) | 35.3% (11.8% to 58.8%) |
| told in words and by photo (few) | 4 | 50.0% | 2 | 100.0% | 50.0% |
| never told (few) | 17 | 5.9% (0.0% to 27.0%) | 0 | - | - |
| told less than 3 months ago (few) | 8 | 62.5% | 1 | 100.0% | 0.0% |
| told 3 to 12 months ago (few) | 16 | 68.8% (43.8% to 87.5%) | 15 | 80.0% (54.8% to 100.0%) | 53.3% (26.7% to 80.0%) |
| told 1 to 2 years ago (few) | 11 | 54.5% (27.3% to 81.8%) | 8 | 75.0% | 87.5% |
| told more than 2 years ago | 41 | 70.7% (55.5% to 85.4%) | 35 | 82.9% (67.3% to 94.3%) | 71.4% (54.9% to 85.7%) |
| told by email | 33 | 66.7% (49.6% to 81.8%) | 26 | 76.9% (58.0% to 92.3%) | 61.5% (42.3% to 80.8%) |
| told by chat (few) | 19 | 57.9% (36.3% to 79.0%) | 15 | 80.0% (54.8% to 100.0%) | 60.0% (33.3% to 86.7%) |
| told by phone (few) | 24 | 75.0% (55.1% to 91.7%) | 18 | 88.9% (67.2% to 100.0%) | 83.3% (60.8% to 100.0%) |
| told no fact while being denied a return | 76 | 67.1% (55.9% to 77.6%) | 59 | 81.4% (69.6% to 89.8%) | 67.8% (55.1% to 79.7%) |
| told a fact while being denied a return (few) | 0 | - | 0 | - | - |
| told no fact about a return approved but never sent | 76 | 67.1% (55.9% to 77.6%) | 59 | 81.4% (69.6% to 89.8%) | 67.8% (55.1% to 79.7%) |
| told a fact about a return approved but never sent (few) | 0 | - | 0 | - | - |
| 1 conversation (few) | 14 | 57.1% (28.6% to 85.7%) | 11 | 72.7% (43.4% to 100.0%) | 63.6% (35.4% to 90.9%) |
| 2 or 3 conversations (few) | 26 | 76.9% (57.7% to 92.3%) | 23 | 78.3% (58.1% to 95.7%) | 56.5% (34.8% to 78.3%) |
| 4 to 7 conversations (few) | 24 | 66.7% (45.8% to 83.3%) | 18 | 88.9% (67.2% to 100.0%) | 77.8% (54.8% to 94.4%) |
| 8 or more conversations (few) | 12 | 58.3% (25.0% to 83.3%) | 7 | 85.7% | 85.7% |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare (few) | 6 | 0.0% | 3 | 100.0% | 66.7% | 9 | 0.0% |
| tall (few) | 6 | 50.0% | 5 | 80.0% | 80.0% | 2 | 0.0% |
| hates_assembly (few) | 5 | 60.0% | 4 | 50.0% | 75.0% | 0 | - |
| big_dog (few) | 4 | 100.0% | 4 | 75.0% | 100.0% | 2 | 0.0% |
| iphone_home (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 8 | 0.0% |
| no_apps (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 0 | - |
| android_home (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| between_sizes (few) | 3 | 66.7% | 2 | 50.0% | 50.0% | 5 | 0.0% |
| low_sugar (few) | 3 | 33.3% | 0 | - | - | 0 | - |
| one_event (few) | 3 | 0.0% | 3 | 66.7% | 33.3% | 0 | - |
| petite (few) | 3 | 33.3% | 1 | 100.0% | 100.0% | 7 | 0.0% |
| tiny_counter (few) | 3 | 100.0% | 3 | 66.7% | 33.3% | 2 | 0.0% |
| wide_feet (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 1 | 0.0% |
| fragrance_sensitive (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 0 | - |
| helps_parent (few) | 2 | 0.0% | 2 | 50.0% | 0.0% | 6 | 0.0% |
| nickel_allergy (few) | 2 | 100.0% | 2 | 50.0% | 50.0% | 2 | 0.0% |
| no_outdoor_space (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 3 | 0.0% |
| sleeps_hot (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| small_hands (few) | 2 | 100.0% | 2 | 50.0% | 50.0% | 1 | 0.0% |
| vegan (few) | 2 | 100.0% | 0 | - | - | 3 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| gluten_free (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 1 | 0.0% |
| hates_synthetics (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 10 | 20.0% (0.0% to 51.0%) |
| heavy_chewer (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 3 | 0.0% |
| induction_hob (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| mouthing_toddler (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| no_drilling (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 3 | 0.0% |
| no_plastic_food (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 0 | - |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 1 | 0.0% |
| partner_vetoes (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 6 | 0.0% |
| small_apartment (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| weak_wifi (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| wool_itch (few) | 1 | 100.0% | 0 | - | - | 5 | 0.0% |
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
| everyday | 706 | 17 | 0.937 (0.855 to 0.992) | 58.8% (35.3% to 82.3%) | 0.7% (0.1% to 1.7%) |
| twins | 118 | 59 | 0.897 (0.838 to 0.949) | 69.5% (56.9% to 81.4%) | 5.1% (0.0% to 13.9%) |

### What the photos add

Everyday orders with a photo in view, 267: ranking score 0.752 (0.685 to 0.804) with photos, 0.762 (0.696 to 0.810) without, difference -0.009 (-0.025 to +0.008).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 40 | 90.0% (77.0% to 97.5%) | 90.0% (77.0% to 97.5%) | +0.0 (-7.0 to +7.0) |
| told by photo only (few) | 17 | 58.8% (35.3% to 82.3%) | 41.2% (17.6% to 64.7%) | +17.6 (-6.1 to +41.2) |
| told in words and by photo (few) | 2 | 100.0% | 100.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 21 | 10 | -0.30 (-0.56 to -0.01) | -0.20 (-0.43 to +0.04) | -0.28 (-0.51 to -0.04) |
| twins, over or somebody else's, against all others | 21 | 38 | -0.27 (-0.54 to -0.01) | -0.15 (-0.36 to +0.06) | -0.23 (-0.45 to -0.01) |
| twins, over | 8 | 10 | -0.38 (-0.68 to +0.01) | -0.13 (-0.32 to +0.10) | -0.29 (-0.53 to -0.03) |
| twins, somebody else's | 13 | 10 | -0.28 (-0.61 to +0.10) | -0.26 (-0.52 to +0.09) | -0.30 (-0.55 to +0.08) |
| twins, no problem with this product | 28 | 10 | -0.06 (-0.40 to +0.29) | -0.08 (-0.31 to +0.17) | -0.08 (-0.30 to +0.17) |
| everyday, any | 45 | 627 | +0.19 (+0.02 to +0.34) | +0.14 (-0.01 to +0.31) | +0.14 (-0.02 to +0.31) |
| everyday, over | 0 | 627 | - | - | - |
| everyday, no problem with this product | 45 | 627 | +0.19 (+0.02 to +0.34) | +0.14 (-0.01 to +0.31) | +0.14 (-0.02 to +0.31) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 855 | 0 | 0 | 5,651,626 | 5,127 | 41,484 | 0.62 |
| test | tables | 856 | 0 | 0 | 3,421,263 | 3,226 | 22,357 | 0.47 |
| test | no_photos | 313 | 0 | 0 | 2,616,745 | 7,451 | 39,844 | 0.57 |
| past | messy | 414 | 0 | 0 | 1,834,615 | 3,410 | 26,266 | 0.52 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K85TYEAJZDR | Laundry Detergent Pods, 112 Count | 3% | 4% | 47% | 4% | 34% | yes |
| Twins: told by photo only | KR8TXAH68KY | Hoodie, Boxy Fit, Heavy Fleece | 21% | 19% | 30% | 12% | 47% | yes |
| Twins: told something that is no problem with this product | K3F83G4VMP8 | Raised Chew-Proof Cot Bed, 50 in | 11% | 8% | 16% | 8% | 4% | no |
| Twins: told only old news or somebody else's problem | KKGJVG2V6Q5 | Countertop Convection Oven, 10 Functions | 15% | 12% | 15% | 11% | 12% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 13% | 7% | no |
| Everyday: runs into something told in words | KQ3MFZNPFDQ | Wool Felt Fedora | 18% | 21% | 34% | 11% | 50% | yes |
| Everyday: runs into something a photo showed | KC8EH7RKCEH | Bed Pillows, Standard, 2-Pack | 7% | 6% | 6% | 7% | 10% | yes |
| Everyday: runs into something never told | KK8XDE84Y5M | Men's Cashmere Half-Zip Sweater | 35% | 35% | 37% | 24% | 55% | no |
| Everyday: a false lead | K3NA2PE9TK9 | Digital Sports Watch, Water Resistant | 9% | 9% | 13% | 9% | 8% | no |
| Everyday: runs into nothing and came back | KV6XHPEENWC | Concert Ukulele with Gig Bag | 15% | 14% | 17% | 13% | 33% | yes |
| Everyday: runs into nothing and was kept | KWEWYYARSRJ | 0.7 cu ft Microwave, 700 W | 10% | 9% | 11% | 10% | 4% | no |
| All test orders: the customer told a fact while being denied a return | KR9Z4YCDCWS | Men's Side-Elastic Relaxed Pants | 20% | 23% | 38% | 13% | 27% | no |
