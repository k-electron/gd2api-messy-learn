# Report: live-test

> **PROVISIONAL: 1,075 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 516 of 9,410 past orders.**

Made 2026-12-28 23:58 UTC from 1,075 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.075 (-0.098 to -0.054), n = 921 of 799 customers<br>What M1 can show is limited: 21 of these orders (2.3% (1.4% to 3.5%)) run into something the customer had told. Knowing all of that perfectly adds 0.026 (0.014 to 0.042) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.070 (-0.093 to -0.048), n = 921 of 799 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.030 (-0.046 to -0.015), n = 921 of 799 customers<br>With doubt about the formula's weights: -0.030 (-0.156 to +0.097). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.018 (-0.033 to -0.003), n = 921 of 799 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | undecided, so far | Google, hard twins: right twins 84.1% (73.2% to 92.1%), n = 63<br>Google minus GBM, hard twins: right twins +9.5 (-3.2 to +22.2) points, n = 63<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 63.5%).<br>Hard pairs whose other customer told of something harmless here, 38: Google 73.7% (57.9% to 86.8%), GBM 71.0% (55.2% to 84.2%).<br>Hard pairs whose other customer told of something over, and said so (few), 11: Google 100.0% (74.1% to 100.0%), GBM 81.8% (52.3% to 100.0%).<br>Of these, an agent answered that it does not stand in the way (few), 6: Google 100.0%, GBM 83.3%.<br>Of these, an agent did not answer that it does not stand in the way (few), 5: Google 100.0%, GBM 80.0%.<br>Hard pairs whose other customer told of somebody else's problem (few), 14: Google 100.0% (78.5% to 100.0%), GBM 78.6% (52.4% to 100.0%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.8 (2.9 to 4.6) points, n = 921 of 799 customers<br>Google, everyday: too high (+) or too low (-) by +3.8 (+2.9 to +4.6) points, n = 921 of 799 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 75.0% (50.0% to 93.8%), n = 16<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 68.8% (43.8% to 87.7%), n = 16<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +6.2 (-14.6 to +26.7) points, n = 16<br>Too few customers or pairs for a verdict.<br>These 16 pairs (few): 75.0% (50.0% to 93.8%) with photos, 68.8% (43.8% to 87.7%) without. The photos move Google from the wrong customer to the right one in 2 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 10 pairs (few) remain without the 6 in which a customer's words describe another view than the picture: 70.0% (39.7% to 100.0%) with photos, 70.0% (39.7% to 90.0%) without. The photos move Google from the wrong customer to the right one in 1 pairs and from the right one to the wrong one in 1.<br>All 16 hard pairs told by photo only (few): 75.0% (50.0% to 93.8%) with photos, 68.8% (43.8% to 87.7%) without. The photos move Google from the wrong customer to the right one in 2 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 50.0% (28.0% to 72.0%) of them. |
| 7 | Is it fooled by old news and other people's problems? | undecided, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.275 (-0.503 to -0.026), n = 14<br>Too few customers or pairs for a verdict. |
| 8 | Is it worth turning conversations into columns for the GBM? | undecided, so far | GBM minus GBM, tables only, everyday: ranking score +0.005 (-0.000 to +0.012), n = 921 of 799 customers |

## Everyday orders: 921, of 799 customers

Orders of one customer are alike, so they tell as much as 853 independent orders would about the true odds, and as 921 about what came back.

14.8% (12.6% to 17.2%) came back. Saying that of every order would give a log loss of 0.419 (0.381 to 0.461).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.811 (0.782 to 0.835) | 0.717 (0.674 to 0.762) | 0.381 (0.342 to 0.422) | 0.5 (0.5 to 1.5) | +0.5 (-0.3 to +1.2) |
| GBM | 0.833 (0.808 to 0.854) | 0.715 (0.670 to 0.759) | 0.383 (0.344 to 0.425) | 0.5 (0.4 to 1.3) | +0.4 (-0.3 to +1.1) |
| Google | 0.758 (0.725 to 0.786) | 0.691 (0.643 to 0.739) | 0.402 (0.365 to 0.443) | 3.8 (2.9 to 4.6) | +3.8 (+2.9 to +4.6) |
| GBM + Google | 0.803 (0.773 to 0.828) | 0.707 (0.662 to 0.754) | 0.398 (0.355 to 0.444) | 4.0 (3.2 to 4.8) | -2.6 (-3.5 to -1.8) |
| GBM, same formula without Google | 0.833 (0.808 to 0.854) | 0.715 (0.670 to 0.759) | 0.391 (0.348 to 0.437) | 3.3 (2.6 to 4.1) | -2.3 (-3.1 to -1.6) |
| GBM, tables only | 0.828 (0.802 to 0.850) | 0.712 (0.668 to 0.758) | 0.384 (0.344 to 0.425) | 0.7 (0.4 to 1.5) | +0.5 (-0.2 to +1.2) |
| GBM told the facts by hand | 0.840 (0.816 to 0.860) | 0.721 (0.678 to 0.765) | 0.381 (0.342 to 0.423) | 0.8 (0.5 to 1.6) | +0.4 (-0.3 to +1.1) |
| Google, tables only | 0.775 (0.745 to 0.802) | 0.704 (0.656 to 0.752) | 0.391 (0.351 to 0.434) | 1.9 (1.3 to 2.7) | +1.6 (+0.8 to +2.4) |
| Average of GBM and Google | 0.812 (0.786 to 0.836) | 0.706 (0.660 to 0.752) | 0.387 (0.350 to 0.427) | 2.1 (1.5 to 2.8) | +2.1 (+1.4 to +2.8) |
| The product's past return rate | 0.747 (0.710 to 0.778) | 0.700 (0.655 to 0.749) | 0.387 (0.347 to 0.428) | 0.9 (0.5 to 1.8) | +0.5 (-0.3 to +1.3) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.775 (0.733 to 0.819) | 0.349 (0.311 to 0.391) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.022 (-0.031 to -0.013) | +0.003 (-0.008 to +0.013) | -0.002 (-0.006 to +0.002) |
| Regression minus Google | +0.054 (+0.032 to +0.076) | +0.026 (+0.001 to +0.052) | -0.021 (-0.035 to -0.006) |
| Regression minus GBM + Google | +0.008 (-0.008 to +0.023) | +0.011 (-0.008 to +0.029) | -0.017 (-0.030 to -0.005) |
| GBM minus Google | +0.075 (+0.054 to +0.098) | +0.023 (+0.001 to +0.046) | -0.019 (-0.032 to -0.005) |
| GBM minus GBM + Google | +0.030 (+0.015 to +0.046) | +0.008 (-0.010 to +0.025) | -0.014 (-0.028 to -0.002) |
| Google minus GBM + Google | -0.046 (-0.068 to -0.024) | -0.015 (-0.038 to +0.011) | +0.004 (-0.015 to +0.024) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 14.3% (12.3% to 16.6%) | 25.4% (22.5% to 27.8%) | 43.5% (40.6% to 46.9%) |
| GBM | 14.5% (12.6% to 16.7%) | 26.3% (23.3% to 28.8%) | 45.0% (41.9% to 48.0%) |
| Google | 14.2% (11.7% to 16.1%) | 24.9% (22.1% to 27.6%) | 43.8% (40.4% to 46.6%) |
| GBM + Google | 15.4% (12.9% to 17.2%) | 25.8% (22.7% to 28.3%) | 44.8% (41.3% to 47.6%) |
| GBM, same formula without Google | 14.5% (12.6% to 16.7%) | 26.3% (23.3% to 28.8%) | 45.0% (41.9% to 48.0%) |
| GBM, tables only | 14.2% (12.3% to 16.3%) | 25.1% (22.6% to 28.1%) | 43.5% (40.7% to 46.9%) |
| GBM told the facts by hand | 15.5% (13.3% to 17.8%) | 26.4% (23.8% to 29.2%) | 45.4% (42.0% to 48.2%) |
| Google, tables only | 13.4% (11.7% to 15.8%) | 24.9% (22.6% to 28.0%) | 43.5% (40.5% to 46.7%) |
| Average of GBM and Google | 15.7% (12.9% to 17.3%) | 26.7% (23.6% to 29.0%) | 44.1% (41.1% to 47.3%) |
| The product's past return rate | 13.6% (11.2% to 16.0%) | 23.4% (20.5% to 26.1%) | 40.6% (37.2% to 43.6%) |
| True odds (the ceiling) | 23.6% (21.8% to 25.1%) | 37.2% (35.0% to 39.2%) | 55.2% (53.1% to 57.3%) |

## Twin orders: 154, of 154 customers

26.0% (19.5% to 31.8%) came back. Saying that of every order would give a log loss of 0.573 (0.505 to 0.634).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.446 (0.321 to 0.553) | 0.532 (0.431 to 0.627) | 0.635 (0.520 to 0.756) | 9.2 (7.7 to 11.0) | -9.2 (-10.8 to -7.6) |
| GBM | 0.572 (0.452 to 0.670) | 0.571 (0.461 to 0.675) | 0.608 (0.499 to 0.720) | 8.0 (6.3 to 9.5) | -8.0 (-9.4 to -6.2) |
| Google | 0.544 (0.447 to 0.638) | 0.632 (0.529 to 0.734) | 0.625 (0.529 to 0.724) | 8.7 (7.3 to 12.9) | +7.6 (+3.7 to +11.3) |
| GBM + Google | 0.347 (0.196 to 0.481) | 0.552 (0.448 to 0.651) | 0.667 (0.529 to 0.801) | 14.4 (12.2 to 16.4) | -14.4 (-16.4 to -12.2) |
| GBM, same formula without Google | 0.572 (0.452 to 0.670) | 0.571 (0.461 to 0.675) | 0.628 (0.508 to 0.749) | 12.2 (10.4 to 14.0) | -12.2 (-13.9 to -10.2) |
| GBM, tables only | 0.454 (0.329 to 0.561) | 0.526 (0.425 to 0.622) | 0.638 (0.521 to 0.761) | 9.6 (8.0 to 11.2) | -9.6 (-11.1 to -7.9) |
| GBM told the facts by hand | 0.735 (0.652 to 0.806) | 0.629 (0.523 to 0.731) | 0.555 (0.471 to 0.642) | 3.2 (2.1 to 5.2) | -2.8 (-4.4 to -1.1) |
| Google, tables only | 0.464 (0.342 to 0.566) | 0.540 (0.435 to 0.643) | 0.623 (0.510 to 0.741) | 8.0 (6.5 to 9.8) | -8.0 (-9.7 to -6.2) |
| Average of GBM and Google | 0.590 (0.495 to 0.679) | 0.628 (0.526 to 0.731) | 0.564 (0.482 to 0.651) | 4.9 (3.3 to 7.8) | -0.2 (-2.7 to +2.3) |
| The product's past return rate | 0.427 (0.313 to 0.527) | 0.540 (0.445 to 0.632) | 0.625 (0.512 to 0.744) | 9.3 (7.5 to 11.1) | -9.3 (-11.1 to -7.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.771 (0.679 to 0.855) | 0.477 (0.401 to 0.564) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.126 (-0.186 to -0.075) | -0.039 (-0.085 to +0.004) | +0.026 (+0.005 to +0.047) |
| Regression minus Google | -0.098 (-0.233 to +0.027) | -0.100 (-0.212 to +0.004) | +0.010 (-0.106 to +0.134) |
| Regression minus GBM + Google | +0.099 (+0.019 to +0.184) | -0.020 (-0.077 to +0.037) | -0.032 (-0.068 to +0.003) |
| GBM minus Google | +0.028 (-0.086 to +0.137) | -0.061 (-0.160 to +0.034) | -0.016 (-0.120 to +0.092) |
| GBM minus GBM + Google | +0.224 (+0.152 to +0.312) | +0.019 (-0.037 to +0.079) | -0.058 (-0.102 to -0.013) |
| Google minus GBM + Google | +0.196 (+0.065 to +0.337) | +0.080 (-0.015 to +0.187) | -0.042 (-0.173 to +0.082) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.9% (6.3% to 13.2%) | 17.1% (13.0% to 21.3%) | 30.1% (26.2% to 36.4%) |
| GBM | 12.3% (8.1% to 14.6%) | 20.7% (16.3% to 24.6%) | 34.0% (29.6% to 39.3%) |
| Google | 6.1% (4.2% to 9.0%) | 14.6% (10.6% to 17.6%) | 28.4% (23.7% to 33.0%) |
| GBM + Google | 9.2% (6.1% to 12.5%) | 18.3% (14.2% to 22.1%) | 32.2% (27.5% to 37.5%) |
| GBM, same formula without Google | 12.3% (8.1% to 14.6%) | 20.7% (16.3% to 24.6%) | 34.0% (29.6% to 39.3%) |
| GBM, tables only | 9.4% (5.7% to 12.8%) | 17.0% (13.0% to 21.6%) | 30.8% (26.0% to 35.6%) |
| GBM told the facts by hand | 12.7% (9.9% to 14.9%) | 23.2% (19.3% to 26.2%) | 40.3% (36.1% to 43.8%) |
| Google, tables only | 10.4% (7.2% to 13.0%) | 19.1% (15.0% to 22.1%) | 30.9% (26.7% to 35.8%) |
| Average of GBM and Google | 9.7% (6.8% to 12.3%) | 16.4% (12.9% to 19.6%) | 30.7% (26.1% to 35.7%) |
| The product's past return rate | 8.7% (7.2% to 9.7%) | 15.6% (13.0% to 17.9%) | 28.0% (24.3% to 31.7%) |
| True odds (the ceiling) | 14.6% (13.2% to 15.7%) | 26.6% (24.2% to 28.5%) | 45.1% (42.0% to 47.9%) |

## Twins: 77 pairs, 63 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 63 | All pairs, 77 | The other customer told something that is no problem with this product, 38 | The other customer told only of something that is over, and said so (few), 11 | The other customer told only of somebody else's problem (few), 14 | The other customer told nothing on the subject (few), 14 |
|---|---|---|---|---|---|---|
| Regression | 57.1% (44.4% to 69.8%) | 50.6% (39.0% to 62.3%) | 60.5% (44.7% to 76.3%) | 63.6% (35.4% to 90.9%) | 42.9% (14.3% to 71.4%) | 21.4% (0.0% to 47.6%) |
| GBM | 74.6% (62.7% to 85.7%) | 67.5% (56.5% to 77.9%) | 71.0% (55.2% to 84.2%) | 81.8% (52.3% to 100.0%) | 78.6% (52.4% to 100.0%) | 35.7% (14.3% to 64.3%) |
| Google | 84.1% (73.2% to 92.1%) | 81.8% (71.8% to 89.6%) | 73.7% (57.9% to 86.8%) | 100.0% (74.1% to 100.0%) | 100.0% (78.5% to 100.0%) | 71.4% (45.4% to 92.9%) |
| GBM + Google | 52.4% (39.7% to 65.1%) | 45.5% (34.8% to 57.1%) | 50.0% (34.2% to 65.8%) | 63.6% (35.4% to 90.9%) | 50.0% (21.4% to 78.6%) | 14.3% (0.0% to 39.9%) |
| GBM, same formula without Google | 74.6% (62.7% to 85.7%) | 67.5% (56.5% to 77.9%) | 71.0% (55.2% to 84.2%) | 81.8% (52.3% to 100.0%) | 78.6% (52.4% to 100.0%) | 35.7% (14.3% to 64.3%) |
| GBM, tables only | 57.1% (44.9% to 69.8%) | 50.6% (39.0% to 61.5%) | 57.9% (42.1% to 73.7%) | 63.6% (35.4% to 90.9%) | 50.0% (21.4% to 73.2%) | 21.4% (0.0% to 47.6%) |
| GBM told the facts by hand | 93.7% (84.8% to 98.4%) | 89.6% (80.8% to 96.1%) | 97.4% (86.5% to 100.0%) | 72.7% (43.4% to 100.0%) | 100.0% (78.5% to 100.0%) | 71.4% (45.4% to 92.9%) |
| Google, tables only | 60.3% (47.6% to 73.0%) | 51.9% (40.3% to 62.7%) | 55.3% (39.5% to 71.0%) | 81.8% (52.3% to 100.0%) | 57.1% (28.6% to 85.7%) | 14.3% (0.0% to 39.9%) |
| Average of GBM and Google | 88.9% (78.8% to 96.8%) | 83.1% (73.2% to 90.9%) | 81.6% (66.6% to 92.1%) | 100.0% (74.1% to 100.0%) | 100.0% (78.5% to 100.0%) | 57.1% (32.6% to 78.6%) |
| The product's past return rate | 50.0% (38.0% to 62.0%) | 50.0% (39.1% to 60.9%) | 50.0% (34.8% to 65.1%) | 50.0% (24.6% to 75.4%) | 50.0% (26.8% to 73.2%) | 50.0% (26.8% to 73.2%) |
| True odds (the ceiling) | 98.4% (91.5% to 100.0%) | 98.7% (93.0% to 100.0%) | 97.4% (86.5% to 100.0%) | 100.0% (74.1% to 100.0%) | 100.0% (78.5% to 100.0%) | 100.0% (78.5% to 100.0%) |
| Google, no photos | 82.5% (71.4% to 92.1%) | 75.3% (64.6% to 84.4%) | 71.0% (55.2% to 84.2%) | 100.0% (74.1% to 100.0%) | 100.0% (78.5% to 100.0%) | 42.9% (21.4% to 71.4%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.8% (38.8% to 62.7%) | 50.6% (39.7% to 61.5%) |
| More returns refused | 50.0% (38.0% to 62.0%) | 50.0% (39.1% to 60.9%) |
| More text by the customer, clearly above 50% | 63.5% (50.8% to 74.6%) | 61.0% (49.9% to 71.4%) |
| More conversations | 49.2% (37.3% to 61.2%) | 48.7% (37.9% to 59.7%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told (few) | 21 | 0.84 (0.55 to 0.95) | 0.88 (0.63 to 0.96) | 0.44 (-0.04 to 0.75) | 0.75 (0.39 to 0.88) |
| Runs into something told in words only (few) | 18 | 0.82 (0.49 to 0.96) | 0.86 (0.59 to 0.97) | 0.33 (-0.20 to 0.75) | 0.72 (0.34 to 0.90) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| Runs into something never told (few) | 27 | 0.69 (0.37 to 0.88) | 0.71 (0.38 to 0.88) | 0.69 (0.39 to 0.88) | 0.71 (0.39 to 0.89) |
| Runs into nothing | 873 | 0.82 (0.79 to 0.84) | 0.84 (0.81 to 0.86) | 0.75 (0.71 to 0.78) | 0.82 (0.79 to 0.84) |
| False lead: told, but said to be over, or no problem here | 69 | 0.88 (0.77 to 0.94) | 0.89 (0.78 to 0.95) | 0.79 (0.65 to 0.88) | 0.88 (0.78 to 0.94) |
| Last contact by email | 317 | 0.81 (0.76 to 0.85) | 0.83 (0.79 to 0.87) | 0.76 (0.70 to 0.81) | 0.80 (0.75 to 0.84) |
| Last contact by chat | 241 | 0.77 (0.69 to 0.83) | 0.80 (0.73 to 0.85) | 0.75 (0.68 to 0.81) | 0.78 (0.71 to 0.84) |
| Last contact by phone | 363 | 0.84 (0.81 to 0.87) | 0.86 (0.83 to 0.88) | 0.76 (0.71 to 0.81) | 0.82 (0.78 to 0.86) |
| 1 conversation | 160 | 0.73 (0.64 to 0.80) | 0.76 (0.68 to 0.83) | 0.73 (0.64 to 0.80) | 0.76 (0.67 to 0.83) |
| 2 or 3 conversations | 253 | 0.85 (0.81 to 0.89) | 0.86 (0.81 to 0.89) | 0.79 (0.73 to 0.83) | 0.84 (0.79 to 0.87) |
| 4 to 7 conversations | 270 | 0.77 (0.71 to 0.83) | 0.81 (0.76 to 0.85) | 0.71 (0.63 to 0.77) | 0.77 (0.71 to 0.82) |
| 8 or more conversations | 238 | 0.85 (0.81 to 0.89) | 0.87 (0.83 to 0.90) | 0.78 (0.72 to 0.83) | 0.83 (0.76 to 0.87) |
| Was denied a return before | 171 | 0.85 (0.80 to 0.89) | 0.87 (0.82 to 0.91) | 0.76 (0.67 to 0.83) | 0.84 (0.78 to 0.88) |
| Told the shop a fact while being denied a return (few) | 1 | - | - | - | - |
| Never denied a return | 750 | 0.80 (0.77 to 0.83) | 0.82 (0.79 to 0.85) | 0.75 (0.72 to 0.79) | 0.79 (0.76 to 0.82) |
| Had an approved return that was never sent | 201 | 0.79 (0.71 to 0.85) | 0.82 (0.75 to 0.87) | 0.78 (0.71 to 0.83) | 0.80 (0.72 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent | 720 | 0.82 (0.79 to 0.84) | 0.84 (0.81 to 0.86) | 0.75 (0.72 to 0.78) | 0.80 (0.77 to 0.83) |
| Customer for less than a year | 112 | 0.74 (0.62 to 0.82) | 0.75 (0.64 to 0.83) | 0.66 (0.51 to 0.76) | 0.72 (0.59 to 0.81) |
| Customer for a year or more | 809 | 0.82 (0.79 to 0.85) | 0.84 (0.82 to 0.86) | 0.77 (0.74 to 0.80) | 0.81 (0.78 to 0.84) |
| On sale for less than 3 months | 60 | 0.74 (0.56 to 0.84) | 0.77 (0.63 to 0.86) | 0.63 (0.45 to 0.77) | 0.70 (0.51 to 0.84) |
| On sale for 3 months or more | 861 | 0.82 (0.79 to 0.84) | 0.84 (0.81 to 0.86) | 0.76 (0.73 to 0.79) | 0.81 (0.78 to 0.83) |
| No photo in any conversation | 582 | 0.81 (0.77 to 0.84) | 0.83 (0.79 to 0.86) | 0.74 (0.70 to 0.78) | 0.80 (0.76 to 0.83) |
| At least one photo | 339 | 0.82 (0.77 to 0.85) | 0.84 (0.80 to 0.87) | 0.77 (0.72 to 0.82) | 0.81 (0.76 to 0.86) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 69 | 81.2% (70.4% to 89.9%) | 51 | 88.2% (76.6% to 96.1%) | 80.4% (67.5% to 90.2%) |
| told by photo only (few) | 25 | 28.0% (12.0% to 48.0%) | 24 | 66.7% (45.8% to 83.3%) | 41.7% (24.5% to 62.5%) |
| told in words and by photo (few) | 4 | 50.0% | 2 | 100.0% | 50.0% |
| never told (few) | 27 | 3.7% (0.0% to 18.3%) | 0 | - | - |
| told less than 3 months ago (few) | 8 | 62.5% | 1 | 100.0% | 0.0% |
| told 3 to 12 months ago (few) | 19 | 68.4% (42.1% to 89.5%) | 16 | 75.0% (50.0% to 93.8%) | 50.0% (25.0% to 75.0%) |
| told 1 to 2 years ago (few) | 19 | 68.4% (46.0% to 89.5%) | 15 | 86.7% (62.1% to 100.0%) | 86.7% (62.1% to 100.0%) |
| told more than 2 years ago | 52 | 65.4% (51.8% to 78.8%) | 45 | 82.2% (68.7% to 93.3%) | 68.9% (54.3% to 82.2%) |
| told by email | 41 | 65.8% (50.5% to 80.5%) | 34 | 79.4% (63.2% to 91.2%) | 67.7% (50.0% to 82.3%) |
| told by chat (few) | 27 | 51.8% (33.3% to 70.4%) | 21 | 76.2% (54.9% to 90.5%) | 52.4% (32.4% to 71.7%) |
| told by phone | 30 | 80.0% (62.7% to 93.3%) | 22 | 90.9% (72.2% to 100.0%) | 81.8% (61.5% to 95.5%) |
| told no fact while being denied a return | 98 | 66.3% (56.5% to 75.5%) | 77 | 81.8% (71.8% to 89.6%) | 67.5% (56.5% to 77.9%) |
| told a fact while being denied a return (few) | 0 | - | 0 | - | - |
| told no fact about a return approved but never sent | 97 | 66.0% (56.1% to 75.3%) | 76 | 81.6% (71.4% to 89.5%) | 67.1% (55.9% to 76.6%) |
| told a fact about a return approved but never sent (few) | 1 | 100.0% | 1 | 100.0% | 100.0% |
| 1 conversation (few) | 19 | 57.9% (36.3% to 79.0%) | 16 | 81.2% (57.0% to 100.0%) | 68.8% (43.8% to 87.5%) |
| 2 or 3 conversations | 32 | 75.0% (57.9% to 90.6%) | 28 | 75.0% (56.6% to 89.3%) | 60.7% (42.4% to 78.6%) |
| 4 to 7 conversations (few) | 28 | 60.7% (42.4% to 78.6%) | 22 | 86.4% (66.7% to 100.0%) | 77.3% (56.6% to 90.9%) |
| 8 or more conversations (few) | 19 | 68.4% (46.0% to 89.5%) | 11 | 90.9% (62.3% to 100.0%) | 63.6% (35.4% to 90.9%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 8 | 37.5% | 6 | 83.3% | 66.7% | 3 | 0.0% |
| hates_assembly (few) | 7 | 57.1% | 6 | 66.7% | 66.7% | 0 | - |
| orders_to_compare (few) | 7 | 0.0% | 4 | 100.0% | 75.0% | 10 | 0.0% (0.0% to 27.8%) |
| iphone_home (few) | 6 | 100.0% | 5 | 100.0% | 100.0% | 8 | 0.0% |
| wide_feet (few) | 6 | 100.0% | 4 | 100.0% | 75.0% | 2 | 0.0% |
| sleeps_hot (few) | 5 | 100.0% | 4 | 100.0% | 100.0% | 1 | 0.0% |
| big_dog (few) | 4 | 100.0% | 4 | 75.0% | 100.0% | 2 | 0.0% |
| no_apps (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 1 | 0.0% |
| one_event (few) | 4 | 0.0% | 4 | 75.0% | 50.0% | 0 | - |
| android_home (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| between_sizes (few) | 3 | 66.7% | 2 | 50.0% | 50.0% | 7 | 0.0% |
| low_sugar (few) | 3 | 33.3% | 0 | - | - | 1 | 0.0% |
| no_plastic_food (few) | 3 | 100.0% | 3 | 100.0% | 66.7% | 0 | - |
| petite (few) | 3 | 33.3% | 1 | 100.0% | 100.0% | 10 | 0.0% (0.0% to 27.8%) |
| small_hands (few) | 3 | 66.7% | 3 | 33.3% | 66.7% | 1 | 0.0% |
| tiny_counter (few) | 3 | 100.0% | 3 | 66.7% | 33.3% | 6 | 0.0% |
| fragrance_sensitive (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 0 | - |
| helps_parent (few) | 2 | 0.0% | 2 | 50.0% | 0.0% | 6 | 0.0% |
| nickel_allergy (few) | 2 | 100.0% | 2 | 50.0% | 50.0% | 2 | 0.0% |
| no_drilling (few) | 2 | 100.0% | 2 | 100.0% | 50.0% | 3 | 0.0% |
| no_outdoor_space (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| partner_vetoes (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 7 | 0.0% |
| vegan (few) | 2 | 100.0% | 0 | - | - | 4 | 0.0% |
| wool_itch (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 6 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| gluten_free (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| hates_synthetics (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 12 | 16.7% (0.0% to 44.8%) |
| heavy_chewer (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 3 | 0.0% |
| induction_hob (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 1 | 0.0% |
| mouthing_toddler (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 2 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 2 | 0.0% |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| small_apartment (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| weak_wifi (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| back_injury (few) | 0 | - | 0 | - | - | 3 | 0.0% |
| low_vision (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| narrow_stairs (few) | 0 | - | 0 | - | - | 1 | 100.0% |
| no_caffeine (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| old_tv (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| picky_cat (few) | 0 | - | 0 | - | - | 0 | - |
| sleeping_baby (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 885 | 21 | 0.938 (0.868 to 0.987) | 61.9% (40.9% to 81.0%) | 0.7% (0.2% to 1.5%) |
| twins | 154 | 77 | 0.884 (0.828 to 0.931) | 67.5% (56.5% to 76.9%) | 3.9% (0.0% to 10.8%) |

### What the photos add

Everyday orders with a photo in view, 339: ranking score 0.774 (0.722 to 0.817) with photos, 0.780 (0.729 to 0.823) without, difference -0.006 (-0.019 to +0.007).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 51 | 88.2% (76.6% to 96.1%) | 88.2% (76.6% to 96.1%) | +0.0 (-5.4 to +5.4) |
| told by photo only (few) | 24 | 66.7% (45.8% to 83.3%) | 45.8% (25.0% to 66.7%) | +20.8 (+0.0 to +41.7) |
| told in words and by photo (few) | 2 | 100.0% | 100.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 25 | 14 | -0.28 (-0.51 to -0.02) | -0.16 (-0.34 to +0.06) | -0.24 (-0.42 to -0.02) |
| twins, over or somebody else's, against all others | 25 | 52 | -0.33 (-0.58 to -0.09) | -0.15 (-0.34 to +0.03) | -0.22 (-0.41 to -0.03) |
| twins, over | 11 | 14 | -0.40 (-0.70 to -0.12) | -0.17 (-0.37 to +0.04) | -0.29 (-0.50 to -0.08) |
| twins, somebody else's | 14 | 14 | -0.17 (-0.47 to +0.12) | -0.14 (-0.39 to +0.16) | -0.19 (-0.43 to +0.11) |
| twins, no problem with this product | 38 | 14 | +0.06 (-0.23 to +0.35) | -0.03 (-0.23 to +0.19) | -0.04 (-0.24 to +0.18) |
| everyday, any | 60 | 777 | +0.22 (+0.09 to +0.36) | +0.12 (-0.01 to +0.25) | +0.12 (-0.02 to +0.24) |
| everyday, over | 0 | 777 | - | - | - |
| everyday, no problem with this product | 60 | 777 | +0.22 (+0.09 to +0.36) | +0.12 (-0.01 to +0.25) | +0.12 (-0.02 to +0.24) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 1,077 | 0 | 0 | 7,199,406 | 5,228 | 41,484 | 0.63 |
| test | tables | 1,075 | 0 | 0 | 4,331,312 | 3,246 | 22,357 | 0.47 |
| test | no_photos | 400 | 0 | 0 | 3,356,131 | 7,374 | 39,844 | 0.57 |
| past | messy | 516 | 0 | 0 | 2,262,709 | 3,350 | 26,266 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K5DQ9X3Y89W | Electric Kettle, 1.7 L | 7% | 10% | 48% | 8% | 23% | no |
| Twins: told by photo only | KR8TXAH68KY | Hoodie, Boxy Fit, Heavy Fleece | 21% | 19% | 30% | 11% | 47% | yes |
| Twins: told something that is no problem with this product | KDNTER7CX7V | Video Doorbell, 2K, Battery Powered | 11% | 9% | 19% | 9% | 3% | no |
| Twins: told only old news or somebody else's problem | K93ZBJBVXJ2 | Fleece Donut Dog Bed, 30 in | 11% | 10% | 16% | 9% | 6% | no |
| Twins: told nothing on the subject | K9M5DCE5HXW | Full-Motion TV Wall Mount, 32-65 in | 11% | 11% | 18% | 12% | 8% | yes |
| Everyday: runs into something told in words | KAA92NHT99Y | Women's Pima Cotton Boatneck Top | 24% | 30% | 36% | 17% | 32% | yes |
| Everyday: runs into something a photo showed | K2ZQ2PHW4RT | Women's Satin Pajama Set, Notch Collar | 9% | 11% | 9% | 9% | 27% | yes |
| Everyday: runs into something never told | KEF952D9XK8 | Men's Athletic Sneakers | 26% | 26% | 35% | 16% | 28% | no |
| Everyday: a false lead | KCXY3QZBRX2 | Universal Phone Grip and Stand | 13% | 11% | 12% | 10% | 8% | no |
| Everyday: runs into nothing and came back | KV6XHPEENWC | Concert Ukulele with Gig Bag | 15% | 14% | 17% | 12% | 33% | yes |
| Everyday: runs into nothing and was kept | KKM3X8BEBFM | Large Button Universal Remote | 9% | 10% | 11% | 9% | 14% | no |
| All test orders: the customer told a fact while being denied a return | KR9Z4YCDCWS | Men's Side-Elastic Relaxed Pants | 20% | 23% | 38% | 13% | 27% | no |
