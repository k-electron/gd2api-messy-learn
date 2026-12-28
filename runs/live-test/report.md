# Report: live-test

> **PROVISIONAL: 911 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 432 of 9,410 past orders.**

Made 2026-12-28 22:57 UTC from 911 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.076 (-0.100 to -0.053), n = 781 of 695 customers<br>What M1 can show is limited: 18 of these orders (2.3% (1.4% to 3.6%)) run into something the customer had told. Knowing all of that perfectly adds 0.027 (0.013 to 0.046) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.071 (-0.096 to -0.046), n = 781 of 695 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.021 (-0.035 to -0.008), n = 781 of 695 customers<br>With doubt about the formula's weights: -0.021 (-0.111 to +0.070). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.017 (-0.033 to -0.000), n = 781 of 695 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | undecided, so far | Google, hard twins: right twins 84.9% (73.0% to 94.3%), n = 53<br>Google minus GBM, hard twins: right twins +9.4 (-3.9 to +22.7) points, n = 53<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 66.0%).<br>Hard pairs whose other customer told of something harmless here, 32: Google 75.0% (57.9% to 87.5%), GBM 71.9% (54.6% to 87.5%).<br>Hard pairs whose other customer told of something over, and said so (few), 8: Google 100.0%, GBM 87.5%.<br>Of these, an agent answered that it does not stand in the way (few), 5: Google 100.0%, GBM 80.0%.<br>Of these, an agent did not answer that it does not stand in the way (few), 3: Google 100.0%, GBM 100.0%.<br>Hard pairs whose other customer told of somebody else's problem (few), 13: Google 100.0% (77.2% to 100.0%), GBM 76.9% (49.7% to 100.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.6 (2.8 to 4.5) points, n = 781 of 695 customers<br>Google, everyday: too high (+) or too low (-) by +3.6 (+2.8 to +4.5) points, n = 781 of 695 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 75.0% (46.8% to 100.0%), n = 12<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 75.0% (46.8% to 100.0%), n = 12<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +0.0 (-25.0 to +25.0) points, n = 12<br>Too few customers or pairs for a verdict.<br>These 12 pairs (few): 75.0% (46.8% to 100.0%) with photos, 75.0% (46.8% to 100.0%) without. The photos move Google from the wrong customer to the right one in 1 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 8 pairs (few) remain without the 4 in which a customer's words describe another view than the picture: 75.0% with photos, 87.5% without. The photos move Google from the wrong customer to the right one in 0 pairs and from the right one to the wrong one in 1.<br>All 12 hard pairs told by photo only (few): 75.0% (46.8% to 100.0%) with photos, 75.0% (46.8% to 100.0%) without. The photos move Google from the wrong customer to the right one in 1 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 50.0% (25.4% to 74.6%) of them. |
| 7 | Is it fooled by old news and other people's problems? | undecided, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.302 (-0.560 to -0.037), n = 12<br>Too few customers or pairs for a verdict. |
| 8 | Is it worth turning conversations into columns for the GBM? | undecided, so far | GBM minus GBM, tables only, everyday: ranking score +0.005 (-0.002 to +0.013), n = 781 of 695 customers |

## Everyday orders: 781, of 695 customers

Orders of one customer are alike, so they tell as much as 737 independent orders would about the true odds, and as 781 about what came back.

15.4% (12.8% to 17.9%) came back. Saying that of every order would give a log loss of 0.429 (0.386 to 0.472).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.809 (0.777 to 0.836) | 0.717 (0.668 to 0.763) | 0.392 (0.348 to 0.438) | 0.6 (0.4 to 1.5) | +0.4 (-0.3 to +1.2) |
| GBM | 0.828 (0.799 to 0.852) | 0.711 (0.663 to 0.757) | 0.396 (0.352 to 0.441) | 0.5 (0.4 to 1.4) | +0.4 (-0.3 to +1.1) |
| Google | 0.752 (0.717 to 0.784) | 0.684 (0.632 to 0.733) | 0.413 (0.372 to 0.455) | 3.6 (2.8 to 4.5) | +3.6 (+2.8 to +4.5) |
| GBM + Google | 0.807 (0.775 to 0.834) | 0.705 (0.655 to 0.753) | 0.408 (0.359 to 0.457) | 3.4 (2.6 to 4.2) | -2.5 (-3.3 to -1.7) |
| GBM, same formula without Google | 0.828 (0.799 to 0.852) | 0.711 (0.663 to 0.757) | 0.404 (0.356 to 0.453) | 3.1 (2.4 to 3.9) | -2.1 (-3.0 to -1.4) |
| GBM, tables only | 0.823 (0.793 to 0.848) | 0.710 (0.661 to 0.755) | 0.396 (0.352 to 0.441) | 0.7 (0.5 to 1.6) | +0.5 (-0.2 to +1.2) |
| GBM told the facts by hand | 0.835 (0.808 to 0.860) | 0.719 (0.672 to 0.764) | 0.393 (0.348 to 0.437) | 0.8 (0.5 to 1.7) | +0.4 (-0.4 to +1.1) |
| Google, tables only | 0.769 (0.734 to 0.798) | 0.697 (0.646 to 0.745) | 0.404 (0.359 to 0.451) | 2.1 (1.4 to 2.9) | +1.5 (+0.7 to +2.3) |
| Average of GBM and Google | 0.809 (0.778 to 0.835) | 0.701 (0.652 to 0.746) | 0.399 (0.357 to 0.441) | 2.0 (1.3 to 2.7) | +2.0 (+1.3 to +2.7) |
| The product's past return rate | 0.748 (0.709 to 0.780) | 0.704 (0.653 to 0.754) | 0.396 (0.351 to 0.442) | 1.0 (0.6 to 1.9) | +0.5 (-0.3 to +1.3) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.771 (0.727 to 0.814) | 0.363 (0.316 to 0.408) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.019 (-0.029 to -0.010) | +0.006 (-0.004 to +0.017) | -0.004 (-0.008 to +0.000) |
| Regression minus Google | +0.056 (+0.032 to +0.081) | +0.033 (+0.005 to +0.061) | -0.021 (-0.036 to -0.006) |
| Regression minus GBM + Google | +0.001 (-0.012 to +0.015) | +0.012 (-0.004 to +0.028) | -0.016 (-0.027 to -0.004) |
| GBM minus Google | +0.076 (+0.053 to +0.100) | +0.026 (+0.001 to +0.052) | -0.017 (-0.032 to -0.003) |
| GBM minus GBM + Google | +0.021 (+0.008 to +0.035) | +0.006 (-0.009 to +0.022) | -0.012 (-0.023 to -0.000) |
| Google minus GBM + Google | -0.055 (-0.079 to -0.031) | -0.020 (-0.046 to +0.007) | +0.005 (-0.014 to +0.024) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 14.5% (11.9% to 16.5%) | 25.0% (22.1% to 27.9%) | 42.4% (39.2% to 46.3%) |
| GBM | 13.5% (11.4% to 16.2%) | 25.2% (22.2% to 28.1%) | 43.7% (40.6% to 46.9%) |
| Google | 13.1% (10.6% to 16.0%) | 23.5% (20.7% to 26.6%) | 41.9% (38.5% to 45.3%) |
| GBM + Google | 14.8% (12.2% to 17.2%) | 24.6% (21.8% to 27.9%) | 42.7% (39.5% to 46.1%) |
| GBM, same formula without Google | 13.5% (11.4% to 16.2%) | 25.2% (22.2% to 28.1%) | 43.7% (40.6% to 46.9%) |
| GBM, tables only | 13.9% (11.5% to 16.2%) | 24.7% (21.9% to 27.8%) | 42.8% (39.5% to 46.3%) |
| GBM told the facts by hand | 14.2% (12.2% to 17.0%) | 25.4% (22.7% to 28.5%) | 44.0% (40.7% to 47.1%) |
| Google, tables only | 13.9% (11.4% to 16.3%) | 24.8% (21.5% to 27.6%) | 42.4% (39.1% to 45.8%) |
| Average of GBM and Google | 13.9% (11.5% to 16.7%) | 25.7% (22.3% to 28.4%) | 42.3% (39.2% to 45.9%) |
| The product's past return rate | 12.9% (10.5% to 15.6%) | 23.6% (20.2% to 26.4%) | 41.0% (37.4% to 44.2%) |
| True odds (the ceiling) | 22.9% (21.1% to 24.6%) | 36.4% (34.2% to 38.5%) | 54.6% (52.4% to 56.6%) |

## Twin orders: 130, of 130 customers

25.4% (19.2% to 32.3%) came back. Saying that of every order would give a log loss of 0.567 (0.500 to 0.641).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.452 (0.317 to 0.568) | 0.535 (0.420 to 0.647) | 0.624 (0.502 to 0.750) | 8.8 (7.1 to 10.8) | -8.8 (-10.7 to -7.0) |
| GBM | 0.579 (0.441 to 0.688) | 0.582 (0.462 to 0.703) | 0.596 (0.481 to 0.714) | 7.4 (5.7 to 9.3) | -7.4 (-9.3 to -5.7) |
| Google | 0.540 (0.437 to 0.643) | 0.670 (0.565 to 0.778) | 0.579 (0.485 to 0.674) | 8.5 (6.8 to 13.2) | +8.0 (+3.7 to +12.1) |
| GBM + Google | 0.374 (0.209 to 0.517) | 0.539 (0.411 to 0.653) | 0.663 (0.522 to 0.806) | 13.5 (11.3 to 15.8) | -13.5 (-15.8 to -11.3) |
| GBM, same formula without Google | 0.579 (0.441 to 0.688) | 0.582 (0.462 to 0.703) | 0.616 (0.493 to 0.743) | 11.3 (9.3 to 13.4) | -11.2 (-13.4 to -9.2) |
| GBM, tables only | 0.461 (0.323 to 0.580) | 0.529 (0.415 to 0.643) | 0.629 (0.506 to 0.759) | 9.2 (7.5 to 11.2) | -9.2 (-11.1 to -7.3) |
| GBM told the facts by hand | 0.731 (0.635 to 0.811) | 0.649 (0.538 to 0.759) | 0.539 (0.450 to 0.631) | 3.4 (2.1 to 5.4) | -2.5 (-4.4 to -0.5) |
| Google, tables only | 0.466 (0.333 to 0.582) | 0.544 (0.420 to 0.667) | 0.611 (0.488 to 0.739) | 8.0 (6.3 to 10.1) | -8.0 (-10.0 to -6.1) |
| Average of GBM and Google | 0.592 (0.488 to 0.691) | 0.664 (0.561 to 0.772) | 0.534 (0.449 to 0.621) | 4.2 (2.7 to 7.1) | +0.3 (-2.6 to +2.9) |
| The product's past return rate | 0.440 (0.312 to 0.549) | 0.546 (0.436 to 0.652) | 0.616 (0.497 to 0.740) | 8.7 (6.9 to 10.7) | -8.7 (-10.7 to -6.9) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.799 (0.710 to 0.883) | 0.452 (0.377 to 0.534) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.127 (-0.193 to -0.072) | -0.047 (-0.100 to -0.003) | +0.028 (+0.007 to +0.052) |
| Regression minus Google | -0.089 (-0.230 to +0.045) | -0.135 (-0.268 to -0.020) | +0.045 (-0.080 to +0.174) |
| Regression minus GBM + Google | +0.078 (+0.006 to +0.156) | -0.003 (-0.059 to +0.056) | -0.039 (-0.078 to -0.004) |
| GBM minus Google | +0.038 (-0.085 to +0.158) | -0.088 (-0.207 to +0.020) | +0.017 (-0.096 to +0.133) |
| GBM minus GBM + Google | +0.204 (+0.138 to +0.286) | +0.043 (-0.003 to +0.100) | -0.067 (-0.114 to -0.022) |
| Google minus GBM + Google | +0.166 (+0.018 to +0.320) | +0.132 (+0.015 to +0.264) | -0.084 (-0.226 to +0.055) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.3% (5.6% to 13.8%) | 15.6% (11.7% to 20.9%) | 32.7% (26.2% to 37.3%) |
| GBM | 10.7% (6.9% to 14.8%) | 20.4% (14.3% to 24.5%) | 34.2% (28.6% to 40.1%) |
| Google | 5.9% (3.7% to 9.3%) | 13.3% (9.5% to 17.0%) | 30.0% (24.0% to 34.1%) |
| GBM + Google | 11.3% (6.5% to 13.5%) | 16.6% (12.2% to 22.4%) | 33.0% (26.2% to 37.9%) |
| GBM, same formula without Google | 10.7% (6.9% to 14.8%) | 20.4% (14.3% to 24.5%) | 34.2% (28.6% to 40.1%) |
| GBM, tables only | 9.5% (5.2% to 13.2%) | 15.9% (11.9% to 21.4%) | 30.6% (26.1% to 36.5%) |
| GBM told the facts by hand | 11.9% (9.0% to 14.9%) | 22.5% (18.3% to 25.9%) | 40.8% (35.8% to 45.0%) |
| Google, tables only | 11.2% (7.6% to 13.4%) | 17.9% (13.4% to 22.7%) | 30.5% (25.2% to 35.5%) |
| Average of GBM and Google | 8.8% (5.9% to 11.6%) | 16.1% (12.3% to 19.8%) | 32.8% (26.9% to 36.7%) |
| The product's past return rate | 8.7% (7.0% to 10.0%) | 16.0% (12.3% to 18.1%) | 27.9% (23.8% to 31.8%) |
| True odds (the ceiling) | 14.6% (13.0% to 16.1%) | 26.8% (24.2% to 29.0%) | 45.4% (42.1% to 48.6%) |

## Twins: 65 pairs, 53 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 53 | All pairs, 65 | The other customer told something that is no problem with this product, 32 | The other customer told only of something that is over, and said so (few), 8 | The other customer told only of somebody else's problem (few), 13 | The other customer told nothing on the subject (few), 12 |
|---|---|---|---|---|---|---|
| Regression | 54.7% (41.4% to 68.0%) | 49.2% (36.9% to 61.5%) | 56.2% (39.3% to 71.9%) | 75.0% | 38.5% (15.4% to 69.2%) | 25.0% (0.0% to 53.2%) |
| GBM | 75.5% (62.3% to 86.8%) | 67.7% (55.6% to 78.5%) | 71.9% (54.6% to 87.5%) | 87.5% | 76.9% (49.7% to 100.0%) | 33.3% (8.3% to 66.7%) |
| Google | 84.9% (73.0% to 94.3%) | 81.5% (70.5% to 90.8%) | 75.0% (57.9% to 87.5%) | 100.0% | 100.0% (77.2% to 100.0%) | 66.7% (39.1% to 91.7%) |
| GBM + Google | 45.3% (32.1% to 58.6%) | 40.0% (29.0% to 52.3%) | 50.0% (33.6% to 66.4%) | 62.5% | 23.1% (0.0% to 50.3%) | 16.7% (0.0% to 44.8%) |
| GBM, same formula without Google | 75.5% (62.3% to 86.8%) | 67.7% (55.6% to 78.5%) | 71.9% (54.6% to 87.5%) | 87.5% | 76.9% (49.7% to 100.0%) | 33.3% (8.3% to 66.7%) |
| GBM, tables only | 58.5% (43.4% to 71.7%) | 52.3% (40.4% to 64.6%) | 59.4% (40.6% to 75.0%) | 75.0% | 46.2% (23.1% to 76.9%) | 25.0% (0.0% to 53.2%) |
| GBM told the facts by hand | 94.3% (84.6% to 100.0%) | 90.8% (81.3% to 96.9%) | 96.9% (84.3% to 100.0%) | 75.0% | 100.0% (77.2% to 100.0%) | 75.0% (46.8% to 100.0%) |
| Google, tables only | 60.4% (46.9% to 73.6%) | 52.3% (40.0% to 64.6%) | 59.4% (42.3% to 78.1%) | 75.0% | 53.8% (23.1% to 84.6%) | 16.7% (0.0% to 44.8%) |
| Average of GBM and Google | 88.7% (77.4% to 96.2%) | 83.1% (72.2% to 90.8%) | 81.2% (64.7% to 93.8%) | 100.0% | 100.0% (77.2% to 100.0%) | 58.3% (31.9% to 83.3%) |
| The product's past return rate | 50.0% (37.0% to 63.0%) | 50.0% (38.2% to 61.8%) | 50.0% (33.6% to 66.4%) | 50.0% | 50.0% (26.1% to 73.9%) | 50.0% (25.4% to 74.6%) |
| True odds (the ceiling) | 98.1% (90.1% to 100.0%) | 98.5% (91.8% to 100.0%) | 96.9% (84.3% to 100.0%) | 100.0% | 100.0% (77.2% to 100.0%) | 100.0% (75.8% to 100.0%) |
| Google, no photos | 84.9% (73.0% to 94.3%) | 76.9% (65.4% to 86.2%) | 75.0% (57.9% to 87.5%) | 100.0% | 100.0% (77.2% to 100.0%) | 41.7% (16.7% to 68.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.9% (37.9% to 63.9%) | 50.8% (38.9% to 62.5%) |
| More returns refused | 50.0% (37.0% to 63.0%) | 50.0% (38.2% to 61.8%) |
| More text by the customer, clearly above 50% | 66.0% (52.6% to 79.2%) | 63.1% (50.8% to 73.9%) |
| More conversations | 50.9% (37.9% to 63.9%) | 50.0% (38.2% to 61.8%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told (few) | 18 | 0.86 (0.61 to 0.95) | 0.86 (0.59 to 0.95) | 0.33 (-0.16 to 0.70) | 0.78 (0.47 to 0.92) |
| Runs into something told in words only (few) | 15 | 0.85 (0.56 to 0.96) | 0.84 (0.50 to 0.97) | 0.16 (-0.41 to 0.65) | 0.76 (0.36 to 0.93) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| Runs into something never told (few) | 20 | 0.88 (0.69 to 0.95) | 0.86 (0.66 to 0.95) | 0.84 (0.62 to 0.95) | 0.86 (0.64 to 0.95) |
| Runs into nothing | 743 | 0.82 (0.79 to 0.85) | 0.83 (0.81 to 0.86) | 0.75 (0.71 to 0.78) | 0.82 (0.80 to 0.85) |
| False lead: told, but said to be over, or no problem here | 56 | 0.87 (0.75 to 0.94) | 0.89 (0.76 to 0.96) | 0.77 (0.59 to 0.88) | 0.88 (0.76 to 0.95) |
| Last contact by email | 273 | 0.82 (0.77 to 0.86) | 0.84 (0.79 to 0.87) | 0.78 (0.72 to 0.82) | 0.82 (0.76 to 0.85) |
| Last contact by chat | 206 | 0.74 (0.66 to 0.81) | 0.78 (0.70 to 0.84) | 0.73 (0.64 to 0.79) | 0.76 (0.68 to 0.83) |
| Last contact by phone | 302 | 0.84 (0.80 to 0.87) | 0.85 (0.82 to 0.88) | 0.75 (0.69 to 0.80) | 0.83 (0.78 to 0.86) |
| 1 conversation | 138 | 0.72 (0.62 to 0.79) | 0.75 (0.67 to 0.82) | 0.72 (0.63 to 0.80) | 0.75 (0.66 to 0.82) |
| 2 or 3 conversations | 217 | 0.85 (0.80 to 0.89) | 0.85 (0.80 to 0.89) | 0.80 (0.74 to 0.84) | 0.84 (0.79 to 0.88) |
| 4 to 7 conversations | 226 | 0.77 (0.69 to 0.82) | 0.80 (0.74 to 0.85) | 0.70 (0.61 to 0.77) | 0.78 (0.71 to 0.83) |
| 8 or more conversations | 200 | 0.86 (0.81 to 0.90) | 0.87 (0.82 to 0.90) | 0.77 (0.69 to 0.82) | 0.84 (0.78 to 0.89) |
| Was denied a return before | 146 | 0.85 (0.78 to 0.90) | 0.86 (0.80 to 0.90) | 0.74 (0.63 to 0.81) | 0.84 (0.77 to 0.89) |
| Told the shop a fact while being denied a return (few) | 1 | - | - | - | - |
| Never denied a return | 635 | 0.80 (0.76 to 0.83) | 0.82 (0.78 to 0.85) | 0.75 (0.71 to 0.79) | 0.80 (0.76 to 0.83) |
| Had an approved return that was never sent | 172 | 0.77 (0.68 to 0.85) | 0.80 (0.71 to 0.87) | 0.75 (0.67 to 0.82) | 0.78 (0.70 to 0.85) |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent | 609 | 0.82 (0.79 to 0.84) | 0.83 (0.81 to 0.86) | 0.75 (0.71 to 0.79) | 0.81 (0.78 to 0.84) |
| Customer for less than a year | 93 | 0.74 (0.61 to 0.82) | 0.76 (0.62 to 0.84) | 0.72 (0.58 to 0.80) | 0.75 (0.61 to 0.83) |
| Customer for a year or more | 688 | 0.82 (0.79 to 0.85) | 0.84 (0.81 to 0.86) | 0.76 (0.72 to 0.79) | 0.82 (0.78 to 0.84) |
| On sale for less than 3 months | 51 | 0.70 (0.49 to 0.82) | 0.74 (0.56 to 0.84) | 0.61 (0.40 to 0.77) | 0.67 (0.45 to 0.83) |
| On sale for 3 months or more | 730 | 0.81 (0.78 to 0.84) | 0.83 (0.80 to 0.86) | 0.76 (0.72 to 0.79) | 0.81 (0.78 to 0.84) |
| No photo in any conversation | 494 | 0.81 (0.77 to 0.84) | 0.83 (0.79 to 0.86) | 0.74 (0.70 to 0.79) | 0.81 (0.77 to 0.84) |
| At least one photo | 287 | 0.80 (0.74 to 0.85) | 0.82 (0.77 to 0.86) | 0.75 (0.69 to 0.80) | 0.81 (0.75 to 0.85) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 59 | 79.7% (67.7% to 89.8%) | 44 | 88.6% (76.0% to 97.7%) | 79.5% (65.5% to 90.9%) |
| told by photo only (few) | 20 | 25.0% (10.0% to 46.9%) | 19 | 63.2% (41.0% to 84.2%) | 42.1% (21.1% to 63.7%) |
| told in words and by photo (few) | 4 | 50.0% | 2 | 100.0% | 50.0% |
| never told (few) | 20 | 5.0% (0.0% to 23.6%) | 0 | - | - |
| told less than 3 months ago (few) | 8 | 62.5% | 1 | 100.0% | 0.0% |
| told 3 to 12 months ago (few) | 17 | 64.7% (41.2% to 88.2%) | 16 | 75.0% (50.0% to 93.8%) | 50.0% (25.0% to 75.0%) |
| told 1 to 2 years ago (few) | 13 | 61.5% (35.5% to 84.6%) | 10 | 80.0% (49.0% to 100.0%) | 90.0% (59.6% to 100.0%) |
| told more than 2 years ago | 45 | 66.7% (52.1% to 80.0%) | 38 | 84.2% (69.6% to 94.7%) | 71.0% (55.2% to 84.2%) |
| told by email | 35 | 65.7% (48.6% to 80.0%) | 28 | 78.6% (60.5% to 92.9%) | 64.3% (45.8% to 82.1%) |
| told by chat (few) | 22 | 50.0% (27.3% to 69.3%) | 17 | 76.5% (52.7% to 94.1%) | 58.8% (35.3% to 82.3%) |
| told by phone (few) | 26 | 76.9% (58.0% to 92.3%) | 20 | 90.0% (69.9% to 100.0%) | 80.0% (58.4% to 95.0%) |
| told no fact while being denied a return | 83 | 65.1% (54.2% to 74.7%) | 65 | 81.5% (70.5% to 90.8%) | 67.7% (55.6% to 78.5%) |
| told a fact while being denied a return (few) | 0 | - | 0 | - | - |
| told no fact about a return approved but never sent | 83 | 65.1% (54.2% to 74.7%) | 65 | 81.5% (70.5% to 90.8%) | 67.7% (55.6% to 78.5%) |
| told a fact about a return approved but never sent (few) | 0 | - | 0 | - | - |
| 1 conversation (few) | 15 | 53.3% (30.1% to 80.0%) | 12 | 75.0% (46.8% to 100.0%) | 66.7% (39.1% to 91.7%) |
| 2 or 3 conversations (few) | 28 | 75.0% (56.6% to 89.3%) | 25 | 76.0% (56.6% to 92.0%) | 56.0% (36.0% to 76.0%) |
| 4 to 7 conversations (few) | 26 | 65.4% (46.2% to 84.6%) | 20 | 90.0% (69.9% to 100.0%) | 80.0% (58.4% to 95.0%) |
| 8 or more conversations (few) | 14 | 57.1% (28.6% to 78.6%) | 8 | 87.5% | 75.0% |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare (few) | 7 | 0.0% | 4 | 100.0% | 75.0% | 10 | 0.0% (0.0% to 27.8%) |
| tall (few) | 7 | 42.9% | 5 | 80.0% | 80.0% | 2 | 0.0% |
| hates_assembly (few) | 6 | 66.7% | 5 | 60.0% | 60.0% | 0 | - |
| big_dog (few) | 4 | 100.0% | 4 | 75.0% | 100.0% | 2 | 0.0% |
| iphone_home (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 8 | 0.0% |
| no_apps (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 0 | - |
| one_event (few) | 4 | 0.0% | 4 | 75.0% | 50.0% | 0 | - |
| android_home (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| between_sizes (few) | 3 | 66.7% | 2 | 50.0% | 50.0% | 6 | 0.0% |
| low_sugar (few) | 3 | 33.3% | 0 | - | - | 0 | - |
| petite (few) | 3 | 33.3% | 1 | 100.0% | 100.0% | 8 | 0.0% |
| sleeps_hot (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 1 | 0.0% |
| tiny_counter (few) | 3 | 100.0% | 3 | 66.7% | 33.3% | 4 | 0.0% |
| wide_feet (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 1 | 0.0% |
| fragrance_sensitive (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 0 | - |
| helps_parent (few) | 2 | 0.0% | 2 | 50.0% | 0.0% | 6 | 0.0% |
| nickel_allergy (few) | 2 | 100.0% | 2 | 50.0% | 50.0% | 2 | 0.0% |
| no_outdoor_space (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 3 | 0.0% |
| no_plastic_food (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 0 | - |
| small_hands (few) | 2 | 100.0% | 2 | 50.0% | 50.0% | 1 | 0.0% |
| vegan (few) | 2 | 100.0% | 0 | - | - | 3 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| gluten_free (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 1 | 0.0% |
| hates_synthetics (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 11 | 18.2% (0.0% to 47.7%) |
| heavy_chewer (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 3 | 0.0% |
| induction_hob (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| mouthing_toddler (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| no_drilling (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 3 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 2 | 0.0% |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 1 | 0.0% |
| partner_vetoes (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 6 | 0.0% |
| small_apartment (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| weak_wifi (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| wool_itch (few) | 1 | 100.0% | 0 | - | - | 6 | 0.0% |
| back_injury (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| low_vision (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| narrow_feet (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| narrow_stairs (few) | 0 | - | 0 | - | - | 1 | 100.0% |
| no_caffeine (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| old_tv (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| picky_cat (few) | 0 | - | 0 | - | - | 0 | - |
| sleeping_baby (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 750 | 18 | 0.928 (0.852 to 0.983) | 55.6% (33.3% to 77.8%) | 0.7% (0.1% to 1.6%) |
| twins | 130 | 65 | 0.888 (0.829 to 0.939) | 67.7% (55.6% to 78.5%) | 4.6% (0.0% to 12.7%) |

### What the photos add

Everyday orders with a photo in view, 287: ranking score 0.751 (0.689 to 0.802) with photos, 0.760 (0.698 to 0.810) without, difference -0.008 (-0.023 to +0.007).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 44 | 88.6% (76.0% to 97.7%) | 88.6% (76.0% to 97.7%) | +0.0 (-6.2 to +6.2) |
| told by photo only (few) | 19 | 63.2% (41.0% to 84.2%) | 47.4% (26.3% to 68.4%) | +15.8 (-5.6 to +36.8) |
| told in words and by photo (few) | 2 | 100.0% | 100.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 21 | 12 | -0.30 (-0.54 to -0.04) | -0.14 (-0.34 to +0.09) | -0.22 (-0.43 to +0.02) |
| twins, over or somebody else's, against all others | 21 | 44 | -0.24 (-0.48 to +0.00) | -0.09 (-0.30 to +0.12) | -0.17 (-0.39 to +0.06) |
| twins, over | 8 | 12 | -0.39 (-0.67 to -0.05) | -0.08 (-0.28 to +0.14) | -0.24 (-0.45 to +0.01) |
| twins, somebody else's | 13 | 12 | -0.28 (-0.56 to +0.02) | -0.19 (-0.44 to +0.21) | -0.23 (-0.48 to +0.20) |
| twins, no problem with this product | 32 | 12 | -0.10 (-0.39 to +0.19) | -0.07 (-0.31 to +0.17) | -0.08 (-0.32 to +0.15) |
| everyday, any | 49 | 663 | +0.21 (+0.05 to +0.36) | +0.15 (-0.01 to +0.31) | +0.14 (-0.01 to +0.30) |
| everyday, over | 0 | 663 | - | - | - |
| everyday, no problem with this product | 49 | 663 | +0.21 (+0.05 to +0.36) | +0.15 (-0.01 to +0.31) | +0.14 (-0.01 to +0.30) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 912 | 0 | 0 | 6,041,365 | 5,184 | 41,484 | 0.63 |
| test | tables | 916 | 0 | 0 | 3,666,260 | 3,240 | 22,357 | 0.47 |
| test | no_photos | 339 | 0 | 0 | 2,815,837 | 7,346 | 39,844 | 0.57 |
| past | messy | 432 | 0 | 0 | 1,916,233 | 3,410 | 26,266 | 0.52 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K85TYEAJZDR | Laundry Detergent Pods, 112 Count | 3% | 4% | 47% | 4% | 34% | yes |
| Twins: told by photo only | KR8TXAH68KY | Hoodie, Boxy Fit, Heavy Fleece | 21% | 19% | 30% | 12% | 47% | yes |
| Twins: told something that is no problem with this product | K3F83G4VMP8 | Raised Chew-Proof Cot Bed, 50 in | 11% | 8% | 16% | 8% | 4% | no |
| Twins: told only old news or somebody else's problem | KKGJVG2V6Q5 | Countertop Convection Oven, 10 Functions | 15% | 12% | 15% | 11% | 12% | no |
| Twins: told nothing on the subject | K9M5DCE5HXW | Full-Motion TV Wall Mount, 32-65 in | 11% | 11% | 18% | 12% | 8% | yes |
| Everyday: runs into something told in words | KQ3MFZNPFDQ | Wool Felt Fedora | 18% | 21% | 34% | 11% | 50% | yes |
| Everyday: runs into something a photo showed | K2ZQ2PHW4RT | Women's Satin Pajama Set, Notch Collar | 9% | 11% | 9% | 9% | 27% | yes |
| Everyday: runs into something never told | KEF952D9XK8 | Men's Athletic Sneakers | 26% | 26% | 35% | 18% | 28% | no |
| Everyday: a false lead | K3NA2PE9TK9 | Digital Sports Watch, Water Resistant | 9% | 9% | 13% | 8% | 8% | no |
| Everyday: runs into nothing and came back | KV6XHPEENWC | Concert Ukulele with Gig Bag | 15% | 14% | 17% | 13% | 33% | yes |
| Everyday: runs into nothing and was kept | KMB8S4JN9WS | Lick Mat and Slow Feeder Set | 12% | 12% | 11% | 11% | 3% | no |
| All test orders: the customer told a fact while being denied a return | KR9Z4YCDCWS | Men's Side-Elastic Relaxed Pants | 20% | 23% | 38% | 12% | 27% | no |
