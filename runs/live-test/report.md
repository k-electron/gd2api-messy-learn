# Report: live-test

> **PROVISIONAL: 4,991 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 2,519 of 9,410 past orders.**

Made 2026-12-30 01:03 UTC from 4,991 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.084 (-0.095 to -0.073), n = 4,251 of 2,444 customers<br>What M1 can show is limited: 82 of these orders (1.9% (1.5% to 2.4%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.009 to 0.018) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.083 (-0.094 to -0.071), n = 4,251 of 2,444 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.002 (-0.003 to -0.001), n = 4,251 of 2,444 customers<br>With doubt about the formula's weights: -0.002 (-0.009 to +0.006). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.026 (-0.034 to -0.018), n = 4,251 of 2,444 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.4% (81.0% to 89.4%), n = 301<br>Google minus GBM, hard twins: right twins +6.6 (+1.2 to +12.1) points, n = 301<br>Hard pairs whose other customer told of something harmless here, 194: Google 82.5% (76.5% to 87.6%), GBM 76.3% (69.8% to 82.0%).<br>Hard pairs whose other customer told of something over, and said so, 52: Google 96.2% (87.0% to 100.0%), GBM 84.6% (72.5% to 94.2%).<br>Of these, an agent answered that it does not stand in the way, 30: Google 93.3% (78.7% to 100.0%), GBM 76.7% (59.1% to 90.0%).<br>Of these, an agent did not answer that it does not stand in the way (few), 22: Google 100.0% (85.1% to 100.0%), GBM 95.5% (78.2% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 55: Google 85.5% (73.8% to 94.5%), GBM 81.8% (69.7% to 90.9%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (2.9 to 3.8) points, n = 4,251 of 2,444 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+2.9 to +3.8) points, n = 4,251 of 2,444 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 76.6% (62.8% to 87.3%), n = 47<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 68.1% (53.8% to 80.8%), n = 47<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +8.5 (-1.5 to +19.1) points, n = 47<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 47 pairs: 76.6% (62.8% to 87.3%) with photos, 68.1% (53.8% to 80.8%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 27 pairs (few) remain without the 20 in which a customer's words describe another view than the picture: 74.1% (55.3% to 88.9%) with photos, 66.7% (47.8% to 85.2%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 53 hard pairs told by photo only: 79.2% (66.5% to 90.6%) with photos, 71.7% (58.4% to 83.0%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.7% (42.4% to 68.2%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.045 (-0.203 to 0.111), n = 69 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.002 (-0.001 to +0.004), n = 4,251 of 2,444 customers<br>The gain is too small to matter. |

## Everyday orders: 4,251, of 2,444 customers

Orders of one customer are alike, so they tell as much as 3,229 independent orders would about the true odds, and as 4,204 about what came back.

13.9% (12.9% to 15.0%) came back. Saying that of every order would give a log loss of 0.404 (0.384 to 0.423).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.826 (0.814 to 0.837) | 0.746 (0.725 to 0.767) | 0.355 (0.337 to 0.373) | 0.3 (0.2 to 0.7) | +0.3 (-0.1 to +0.7) |
| GBM | 0.837 (0.826 to 0.848) | 0.749 (0.728 to 0.769) | 0.354 (0.336 to 0.372) | 0.4 (0.2 to 0.8) | +0.2 (-0.2 to +0.5) |
| Google | 0.753 (0.737 to 0.768) | 0.722 (0.700 to 0.744) | 0.374 (0.358 to 0.391) | 3.3 (2.9 to 3.8) | +3.3 (+2.9 to +3.8) |
| GBM + Google | 0.836 (0.824 to 0.846) | 0.748 (0.728 to 0.769) | 0.355 (0.337 to 0.375) | 1.2 (0.9 to 1.6) | -1.2 (-1.6 to -0.8) |
| GBM, same formula without Google | 0.837 (0.826 to 0.848) | 0.749 (0.728 to 0.769) | 0.355 (0.337 to 0.374) | 1.3 (1.0 to 1.7) | -1.2 (-1.6 to -0.8) |
| GBM, tables only | 0.836 (0.824 to 0.847) | 0.746 (0.725 to 0.766) | 0.355 (0.338 to 0.373) | 0.4 (0.3 to 0.8) | +0.3 (-0.1 to +0.6) |
| GBM told the facts by hand | 0.840 (0.828 to 0.850) | 0.753 (0.733 to 0.773) | 0.351 (0.334 to 0.369) | 0.4 (0.3 to 0.8) | +0.1 (-0.2 to +0.5) |
| Google, tables only | 0.779 (0.765 to 0.792) | 0.729 (0.707 to 0.751) | 0.364 (0.346 to 0.382) | 1.2 (0.9 to 1.6) | +1.0 (+0.6 to +1.4) |
| Average of GBM and Google | 0.811 (0.798 to 0.824) | 0.740 (0.719 to 0.761) | 0.359 (0.342 to 0.376) | 1.8 (1.4 to 2.1) | +1.8 (+1.4 to +2.1) |
| The product's past return rate | 0.765 (0.750 to 0.780) | 0.722 (0.701 to 0.744) | 0.365 (0.347 to 0.384) | 0.4 (0.2 to 0.8) | +0.2 (-0.3 to +0.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.789 to 0.828) | 0.316 (0.298 to 0.333) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.015 to -0.007) | -0.002 (-0.007 to +0.002) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.062 to +0.084) | +0.024 (+0.013 to +0.036) | -0.020 (-0.026 to -0.013) |
| Regression minus GBM + Google | -0.009 (-0.013 to -0.005) | -0.002 (-0.006 to +0.003) | -0.001 (-0.003 to +0.002) |
| GBM minus Google | +0.084 (+0.073 to +0.095) | +0.027 (+0.016 to +0.038) | -0.021 (-0.027 to -0.015) |
| GBM minus GBM + Google | +0.002 (+0.001 to +0.003) | +0.000 (-0.001 to +0.002) | -0.002 (-0.003 to +0.000) |
| Google minus GBM + Google | -0.082 (-0.094 to -0.071) | -0.026 (-0.038 to -0.015) | +0.019 (+0.012 to +0.026) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (14.9% to 16.9%) | 28.1% (26.7% to 29.3%) | 46.2% (44.7% to 47.8%) |
| GBM | 16.3% (15.2% to 17.3%) | 28.8% (27.3% to 30.0%) | 47.1% (45.6% to 48.6%) |
| Google | 13.7% (12.7% to 14.8%) | 25.9% (24.4% to 27.3%) | 43.4% (41.7% to 44.9%) |
| GBM + Google | 16.0% (14.9% to 17.1%) | 28.8% (27.4% to 30.1%) | 47.2% (45.7% to 48.7%) |
| GBM, same formula without Google | 16.3% (15.2% to 17.3%) | 28.8% (27.3% to 30.0%) | 47.1% (45.6% to 48.6%) |
| GBM, tables only | 16.3% (15.1% to 17.2%) | 28.0% (26.8% to 29.4%) | 46.8% (45.2% to 48.3%) |
| GBM told the facts by hand | 16.9% (15.7% to 17.9%) | 28.8% (27.6% to 30.3%) | 47.4% (45.9% to 48.9%) |
| Google, tables only | 15.1% (14.0% to 16.1%) | 26.1% (24.8% to 27.5%) | 44.1% (42.7% to 45.8%) |
| Average of GBM and Google | 15.7% (14.6% to 16.8%) | 26.9% (25.6% to 28.2%) | 45.9% (44.5% to 47.6%) |
| The product's past return rate | 13.2% (12.1% to 14.4%) | 23.8% (22.5% to 25.3%) | 42.6% (41.1% to 44.4%) |
| True odds (the ceiling) | 25.1% (24.4% to 25.8%) | 39.2% (38.2% to 40.2%) | 56.6% (55.6% to 57.7%) |

## Twin orders: 740, of 740 customers

27.6% (24.7% to 30.7%) came back. Saying that of every order would give a log loss of 0.589 (0.561 to 0.619).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.527 (0.478 to 0.571) | 0.625 (0.584 to 0.666) | 0.613 (0.562 to 0.663) | 8.6 (7.9 to 9.4) | -8.6 (-9.4 to -7.8) |
| GBM | 0.658 (0.618 to 0.693) | 0.662 (0.621 to 0.704) | 0.582 (0.534 to 0.626) | 7.1 (6.3 to 7.9) | -7.1 (-7.9 to -6.3) |
| Google | 0.617 (0.577 to 0.656) | 0.665 (0.619 to 0.708) | 0.627 (0.586 to 0.672) | 9.8 (8.6 to 11.5) | +9.4 (+7.7 to +11.1) |
| GBM + Google | 0.650 (0.610 to 0.686) | 0.658 (0.617 to 0.701) | 0.597 (0.547 to 0.646) | 9.2 (8.4 to 10.0) | -9.2 (-10.0 to -8.4) |
| GBM, same formula without Google | 0.658 (0.618 to 0.693) | 0.662 (0.621 to 0.704) | 0.594 (0.544 to 0.642) | 9.1 (8.3 to 9.9) | -9.1 (-9.9 to -8.3) |
| GBM, tables only | 0.527 (0.478 to 0.572) | 0.616 (0.574 to 0.657) | 0.619 (0.566 to 0.670) | 9.1 (8.4 to 9.9) | -9.1 (-9.9 to -8.3) |
| GBM told the facts by hand | 0.789 (0.764 to 0.814) | 0.713 (0.670 to 0.754) | 0.535 (0.497 to 0.573) | 2.1 (1.3 to 2.9) | -1.9 (-2.7 to -1.0) |
| Google, tables only | 0.520 (0.468 to 0.567) | 0.625 (0.583 to 0.668) | 0.609 (0.561 to 0.658) | 7.3 (6.4 to 8.3) | -6.6 (-7.5 to -5.7) |
| Average of GBM and Google | 0.676 (0.638 to 0.711) | 0.680 (0.635 to 0.724) | 0.551 (0.516 to 0.587) | 3.2 (2.5 to 4.3) | +1.1 (+0.1 to +2.3) |
| The product's past return rate | 0.483 (0.434 to 0.527) | 0.602 (0.560 to 0.641) | 0.624 (0.573 to 0.675) | 8.9 (8.1 to 9.8) | -8.9 (-9.8 to -8.1) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.790 (0.751 to 0.824) | 0.479 (0.444 to 0.520) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.131 (-0.153 to -0.109) | -0.037 (-0.056 to -0.019) | +0.031 (+0.021 to +0.042) |
| Regression minus Google | -0.090 (-0.145 to -0.042) | -0.040 (-0.086 to +0.005) | -0.014 (-0.069 to +0.042) |
| Regression minus GBM + Google | -0.123 (-0.148 to -0.100) | -0.033 (-0.052 to -0.015) | +0.016 (+0.006 to +0.025) |
| GBM minus Google | +0.041 (-0.005 to +0.084) | -0.003 (-0.043 to +0.036) | -0.046 (-0.095 to +0.004) |
| GBM minus GBM + Google | +0.007 (+0.002 to +0.013) | +0.004 (-0.002 to +0.009) | -0.015 (-0.021 to -0.010) |
| Google minus GBM + Google | -0.033 (-0.078 to +0.015) | +0.006 (-0.034 to +0.050) | +0.030 (-0.025 to +0.083) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.7% (8.4% to 10.8%) | 18.3% (16.2% to 20.1%) | 30.8% (28.4% to 32.7%) |
| GBM | 10.5% (9.3% to 11.7%) | 20.7% (18.9% to 22.2%) | 35.4% (32.9% to 37.2%) |
| Google | 7.5% (6.3% to 8.4%) | 15.9% (14.2% to 17.5%) | 30.3% (28.2% to 32.5%) |
| GBM + Google | 10.8% (9.5% to 11.8%) | 20.5% (18.8% to 22.0%) | 35.2% (32.9% to 37.1%) |
| GBM, same formula without Google | 10.5% (9.3% to 11.7%) | 20.7% (18.9% to 22.2%) | 35.4% (32.9% to 37.2%) |
| GBM, tables only | 9.4% (8.4% to 10.9%) | 17.9% (15.7% to 19.6%) | 30.4% (28.4% to 32.9%) |
| GBM told the facts by hand | 11.3% (10.4% to 12.6%) | 22.4% (21.1% to 23.8%) | 38.9% (37.3% to 40.9%) |
| Google, tables only | 7.9% (6.6% to 9.5%) | 17.3% (15.2% to 18.9%) | 32.3% (29.9% to 34.4%) |
| Average of GBM and Google | 11.4% (10.1% to 12.3%) | 19.1% (17.5% to 20.8%) | 33.1% (31.0% to 35.1%) |
| The product's past return rate | 8.9% (8.2% to 9.8%) | 16.4% (15.2% to 17.6%) | 30.5% (28.6% to 32.0%) |
| True odds (the ceiling) | 14.5% (13.9% to 15.1%) | 26.4% (25.4% to 27.5%) | 45.8% (44.4% to 47.2%) |

## Twins: 370 pairs, 301 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 301 | All pairs, 370 | The other customer told something that is no problem with this product, 194 | The other customer told only of something that is over, and said so, 52 | The other customer told only of somebody else's problem, 55 | The other customer told nothing on the subject, 69 |
|---|---|---|---|---|---|---|
| Regression | 52.8% (47.2% to 58.5%) | 50.3% (45.1% to 55.4%) | 52.1% (44.3% to 59.3%) | 61.5% (48.0% to 75.0%) | 47.3% (32.7% to 60.2%) | 39.1% (27.5% to 50.9%) |
| GBM | 78.7% (73.8% to 83.4%) | 73.5% (68.8% to 78.1%) | 76.3% (69.8% to 82.0%) | 84.6% (72.5% to 94.2%) | 81.8% (69.7% to 90.9%) | 50.7% (39.2% to 62.3%) |
| Google | 85.4% (81.0% to 89.4%) | 84.9% (80.9% to 88.6%) | 82.5% (76.5% to 87.6%) | 96.2% (87.0% to 100.0%) | 85.5% (73.8% to 94.5%) | 82.6% (72.0% to 91.3%) |
| GBM + Google | 79.7% (74.8% to 84.4%) | 74.6% (69.9% to 79.2%) | 79.9% (73.7% to 85.0%) | 78.8% (66.0% to 88.5%) | 80.0% (67.6% to 89.1%) | 52.2% (40.6% to 63.8%) |
| GBM, same formula without Google | 78.7% (73.8% to 83.4%) | 73.5% (68.8% to 78.1%) | 76.3% (69.8% to 82.0%) | 84.6% (72.5% to 94.2%) | 81.8% (69.7% to 90.9%) | 50.7% (39.2% to 62.3%) |
| GBM, tables only | 54.8% (49.2% to 60.5%) | 50.8% (45.7% to 56.0%) | 51.5% (44.3% to 58.8%) | 65.4% (51.8% to 76.9%) | 56.4% (41.8% to 69.1%) | 33.3% (21.7% to 45.1%) |
| GBM told the facts by hand | 95.7% (92.8% to 97.7%) | 94.3% (91.5% to 96.5%) | 99.0% (96.3% to 100.0%) | 80.8% (68.1% to 90.4%) | 98.2% (90.4% to 100.0%) | 88.4% (78.8% to 95.7%) |
| Google, tables only | 57.1% (51.5% to 62.6%) | 53.2% (48.1% to 58.3%) | 51.5% (44.5% to 58.8%) | 73.1% (59.8% to 84.6%) | 61.8% (48.6% to 74.6%) | 36.2% (24.6% to 48.0%) |
| Average of GBM and Google | 87.7% (83.5% to 91.4%) | 86.2% (82.3% to 89.5%) | 85.6% (79.9% to 90.7%) | 94.2% (84.4% to 100.0%) | 89.1% (78.2% to 96.4%) | 79.7% (68.8% to 88.4%) |
| The product's past return rate | 50.0% (44.4% to 55.6%) | 50.0% (44.9% to 55.1%) | 50.0% (43.0% to 57.0%) | 50.0% (36.9% to 63.1%) | 50.0% (37.2% to 62.8%) | 50.0% (38.5% to 61.5%) |
| True odds (the ceiling) | 97.3% (94.8% to 99.0%) | 97.6% (95.4% to 98.9%) | 97.9% (94.8% to 99.5%) | 100.0% (93.1% to 100.0%) | 92.7% (82.7% to 98.2%) | 98.6% (92.2% to 100.0%) |
| Google, no photos | 84.0% (79.5% to 88.0%) | 81.9% (77.6% to 86.0%) | 79.9% (73.7% to 85.6%) | 96.2% (87.0% to 100.0%) | 87.3% (76.0% to 96.4%) | 72.5% (61.0% to 82.6%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (44.5% to 55.8%) | 50.3% (45.2% to 55.3%) |
| More returns refused | 49.8% (44.2% to 55.5%) | 49.9% (44.8% to 54.9%) |
| More text by the customer | 54.1% (48.5% to 59.8%) | 52.6% (47.5% to 57.7%) |
| More conversations | 52.0% (46.4% to 57.6%) | 50.1% (45.1% to 55.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 82 | 0.72 (0.58 to 0.83) | 0.75 (0.61 to 0.85) | 0.44 (0.24 to 0.61) | 0.74 (0.61 to 0.84) |
| Runs into something told in words only | 70 | 0.72 (0.54 to 0.84) | 0.75 (0.60 to 0.86) | 0.38 (0.16 to 0.57) | 0.74 (0.59 to 0.85) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 11 | 0.66 (0.08 to 0.94) | 0.75 (0.16 to 0.98) | 0.70 (0.06 to 0.97) | 0.71 (0.09 to 0.96) |
| Runs into something never told | 104 | 0.73 (0.60 to 0.81) | 0.73 (0.61 to 0.82) | 0.69 (0.55 to 0.78) | 0.73 (0.61 to 0.82) |
| Runs into nothing | 4,065 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.73 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 353 | 0.86 (0.82 to 0.89) | 0.86 (0.82 to 0.89) | 0.73 (0.67 to 0.79) | 0.86 (0.81 to 0.89) |
| Last contact by email | 1,507 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by chat | 1,046 | 0.81 (0.78 to 0.84) | 0.82 (0.80 to 0.85) | 0.74 (0.71 to 0.77) | 0.82 (0.80 to 0.85) |
| Last contact by phone | 1,698 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 733 | 0.78 (0.74 to 0.81) | 0.79 (0.75 to 0.82) | 0.75 (0.71 to 0.78) | 0.79 (0.75 to 0.82) |
| 2 or 3 conversations | 1,150 | 0.82 (0.80 to 0.85) | 0.83 (0.80 to 0.85) | 0.76 (0.73 to 0.79) | 0.83 (0.80 to 0.85) |
| 4 to 7 conversations | 1,193 | 0.82 (0.79 to 0.84) | 0.84 (0.81 to 0.86) | 0.75 (0.72 to 0.77) | 0.83 (0.81 to 0.85) |
| 8 or more conversations | 1,175 | 0.87 (0.85 to 0.88) | 0.87 (0.86 to 0.89) | 0.77 (0.74 to 0.80) | 0.87 (0.85 to 0.89) |
| Was denied a return before | 830 | 0.84 (0.81 to 0.86) | 0.85 (0.82 to 0.87) | 0.74 (0.70 to 0.78) | 0.85 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 15 | 0.79 (0.42 to 0.93) | 0.81 (0.43 to 0.96) | 0.55 (-0.01 to 0.88) | 0.84 (0.44 to 0.96) |
| Never denied a return | 3,421 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.85) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Had an approved return that was never sent | 873 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.87) | 0.76 (0.73 to 0.79) | 0.84 (0.81 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 7 | 0.54 | 0.57 | 0.75 | 0.54 |
| No approved return left unsent | 3,378 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Customer for less than a year | 525 | 0.75 (0.71 to 0.80) | 0.76 (0.71 to 0.80) | 0.69 (0.64 to 0.74) | 0.76 (0.71 to 0.80) |
| Customer for a year or more | 3,726 | 0.83 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.86) |
| On sale for less than 3 months | 252 | 0.74 (0.66 to 0.79) | 0.77 (0.70 to 0.82) | 0.63 (0.54 to 0.71) | 0.77 (0.70 to 0.82) |
| On sale for 3 months or more | 3,999 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 2,631 | 0.82 (0.80 to 0.83) | 0.83 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.84) |
| At least one photo | 1,620 | 0.84 (0.82 to 0.86) | 0.85 (0.84 to 0.87) | 0.76 (0.74 to 0.78) | 0.85 (0.83 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 344 | 76.2% (71.4% to 80.5%) | 281 | 87.5% (83.2% to 91.1%) | 81.5% (76.5% to 85.6%) |
| told by photo only | 79 | 41.8% (31.5% to 53.2%) | 78 | 75.6% (65.1% to 84.6%) | 43.6% (32.0% to 55.1%) |
| told in words and by photo (few) | 22 | 77.3% (56.3% to 95.5%) | 11 | 81.8% (52.3% to 100.0%) | 81.8% (52.3% to 100.0%) |
| never told | 100 | 2.0% (0.0% to 7.0%) | 0 | - | - |
| told less than 3 months ago | 36 | 69.4% (52.9% to 83.8%) | 15 | 100.0% (79.6% to 100.0%) | 73.3% (46.7% to 93.3%) |
| told 3 to 12 months ago | 98 | 73.5% (64.0% to 81.6%) | 81 | 88.9% (80.2% to 95.1%) | 70.4% (59.3% to 79.2%) |
| told 1 to 2 years ago | 107 | 69.2% (59.9% to 77.6%) | 91 | 84.6% (75.8% to 92.3%) | 83.5% (74.6% to 91.2%) |
| told more than 2 years ago | 204 | 69.1% (62.5% to 75.5%) | 183 | 82.0% (75.8% to 87.4%) | 70.0% (62.9% to 77.1%) |
| told by email | 176 | 65.9% (58.5% to 72.7%) | 152 | 82.9% (76.1% to 88.8%) | 69.7% (62.0% to 77.0%) |
| told by chat | 121 | 69.4% (60.5% to 78.0%) | 96 | 82.3% (73.5% to 89.6%) | 66.7% (56.8% to 76.0%) |
| told by phone | 148 | 75.7% (68.2% to 82.4%) | 122 | 89.3% (82.6% to 94.3%) | 83.6% (76.0% to 89.4%) |
| told no fact while being denied a return | 426 | 70.0% (65.4% to 74.1%) | 352 | 85.5% (81.5% to 88.9%) | 73.0% (68.1% to 77.8%) |
| told a fact while being denied a return (few) | 19 | 73.7% (51.2% to 89.5%) | 18 | 72.2% (49.1% to 88.9%) | 83.3% (60.8% to 100.0%) |
| told no fact about a return approved but never sent | 437 | 70.2% (65.8% to 74.5%) | 366 | 85.0% (81.0% to 88.3%) | 73.5% (68.8% to 78.1%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 72 | 70.8% (59.5% to 80.6%) | 62 | 85.5% (74.7% to 93.5%) | 75.8% (63.8% to 85.5%) |
| 2 or 3 conversations | 149 | 73.8% (66.2% to 81.2%) | 136 | 83.8% (76.7% to 89.7%) | 70.6% (62.5% to 78.7%) |
| 4 to 7 conversations | 134 | 67.9% (59.6% to 75.4%) | 111 | 86.5% (78.9% to 92.8%) | 82.9% (74.8% to 90.1%) |
| 8 or more conversations | 90 | 66.7% (56.3% to 76.1%) | 61 | 83.6% (72.4% to 91.8%) | 60.7% (48.1% to 73.8%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| petite | 34 | 55.9% (38.2% to 72.2%) | 25 | 84.0% (65.3% to 96.0%) | 68.0% (48.4% to 84.1%) | 37 | 5.4% (0.0% to 17.7%) |
| tall | 34 | 58.8% (42.2% to 73.6%) | 26 | 76.9% (58.0% to 92.3%) | 65.4% (46.2% to 80.8%) | 24 | 0.0% (0.0% to 14.9%) |
| orders_to_compare | 32 | 6.2% (0.0% to 20.2%) | 20 | 65.0% (43.3% to 85.0%) | 80.0% (58.4% to 95.0%) | 69 | 1.5% (0.0% to 7.8%) |
| iphone_home (few) | 29 | 72.4% (54.3% to 89.7%) | 27 | 92.6% (76.6% to 100.0%) | 96.3% (81.7% to 100.0%) | 38 | 0.0% (0.0% to 9.2%) |
| hates_assembly (few) | 20 | 45.0% (25.0% to 65.8%) | 19 | 68.4% (46.0% to 89.5%) | 57.9% (36.3% to 79.0%) | 4 | 0.0% |
| no_apps (few) | 20 | 95.0% (76.4% to 100.0%) | 20 | 100.0% (83.9% to 100.0%) | 95.0% (76.4% to 100.0%) | 8 | 0.0% |
| wide_feet (few) | 19 | 100.0% (83.2% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 73.3% (46.7% to 93.3%) | 18 | 5.6% (0.0% to 25.9%) |
| android_home (few) | 18 | 88.9% (67.2% to 100.0%) | 16 | 93.8% (71.7% to 100.0%) | 100.0% (80.6% to 100.0%) | 30 | 0.0% (0.0% to 11.3%) |
| hates_synthetics (few) | 18 | 77.8% (54.4% to 94.7%) | 15 | 93.3% (70.2% to 100.0%) | 86.7% (62.1% to 100.0%) | 59 | 3.4% (0.0% to 11.6%) |
| wool_itch (few) | 17 | 100.0% (81.6% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 69.2% (38.5% to 92.3%) | 36 | 0.0% (0.0% to 9.6%) |
| low_sugar (few) | 14 | 85.7% (60.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 70.0% (39.7% to 100.0%) | 9 | 0.0% |
| sleeps_hot (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 76.9% (49.7% to 100.0%) | 9 | 11.1% |
| no_drilling (few) | 13 | 100.0% (77.2% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 83.3% (55.2% to 100.0%) | 15 | 0.0% (0.0% to 20.4%) |
| tiny_counter (few) | 13 | 76.9% (49.7% to 100.0%) | 13 | 76.9% (49.7% to 100.0%) | 53.8% (23.1% to 76.9%) | 16 | 0.0% (0.0% to 19.4%) |
| vegan (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 100.0% | 100.0% | 20 | 15.0% (0.0% to 36.0%) |
| helps_parent (few) | 12 | 8.3% (0.0% to 35.4%) | 10 | 50.0% (20.0% to 80.0%) | 50.0% (20.0% to 80.0%) | 23 | 0.0% (0.0% to 15.5%) |
| induction_hob (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 66.7% | 12 | 0.0% (0.0% to 25.9%) |
| nickel_allergy (few) | 10 | 90.0% (59.6% to 100.0%) | 8 | 87.5% | 50.0% | 7 | 0.0% |
| between_sizes (few) | 9 | 66.7% | 7 | 85.7% | 71.4% | 41 | 12.2% (2.6% to 25.5%) |
| partner_vetoes (few) | 9 | 44.4% | 4 | 100.0% | 50.0% | 25 | 0.0% (0.0% to 14.3%) |
| small_hands (few) | 9 | 66.7% | 9 | 77.8% | 55.6% | 4 | 0.0% |
| big_dog (few) | 8 | 100.0% | 7 | 71.4% | 57.1% | 7 | 0.0% |
| fragrance_sensitive (few) | 8 | 100.0% | 6 | 100.0% | 50.0% | 11 | 0.0% (0.0% to 27.8%) |
| no_outdoor_space (few) | 8 | 100.0% | 5 | 100.0% | 80.0% | 9 | 0.0% |
| no_plastic_food (few) | 8 | 100.0% | 8 | 100.0% | 87.5% | 7 | 0.0% |
| one_event (few) | 6 | 0.0% | 6 | 83.3% | 50.0% | 16 | 0.0% (0.0% to 22.8%) |
| gluten_free (few) | 5 | 100.0% | 4 | 100.0% | 75.0% | 10 | 0.0% (0.0% to 27.8%) |
| heavy_chewer (few) | 5 | 80.0% | 5 | 100.0% | 40.0% | 7 | 14.3% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 10 | 0.0% (0.0% to 27.8%) |
| old_wiring (few) | 5 | 20.0% | 5 | 60.0% | 60.0% | 4 | 0.0% |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 8 | 12.5% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 9 | 11.1% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 8 | 0.0% |
| narrow_feet (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 14 | 0.0% (0.0% to 21.5%) |
| picky_cat (few) | 3 | 66.7% | 3 | 66.7% | 100.0% | 7 | 14.3% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 25.0% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| noise_sensitive (few) | 2 | 50.0% | 2 | 50.0% | 0.0% | 8 | 0.0% |
| weak_wifi (few) | 2 | 100.0% | 2 | 50.0% | 100.0% | 3 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 3 | 33.3% |
| wrist_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 4,054 | 75 | 0.951 (0.926 to 0.973) | 61.3% (49.8% to 72.6%) | 1.0% (0.7% to 1.3%) |
| twins | 740 | 370 | 0.924 (0.903 to 0.942) | 71.9% (67.0% to 76.5%) | 2.4% (1.1% to 4.6%) |

### What the photos add

Everyday orders with a photo in view, 1,619: ranking score 0.763 (0.740 to 0.785) with photos, 0.774 (0.751 to 0.795) without, difference -0.011 (-0.018 to -0.003).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 281 | 87.5% (83.2% to 91.5%) | 87.9% (83.6% to 91.5%) | -0.4 (-2.0 to +1.2) |
| told by photo only | 78 | 75.6% (65.1% to 84.6%) | 60.3% (48.7% to 70.5%) | +15.4 (+6.4 to +24.4) |
| told in words and by photo (few) | 11 | 81.8% (52.3% to 100.0%) | 81.8% (52.3% to 100.0%) | +0.0 (-27.3 to +27.3) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 107 | 69 | -0.05 (-0.21 to +0.10) | +0.03 (-0.10 to +0.15) | -0.02 (-0.15 to +0.10) |
| twins, over or somebody else's, against all others | 107 | 263 | -0.15 (-0.28 to -0.02) | -0.02 (-0.13 to +0.09) | -0.06 (-0.16 to +0.04) |
| twins, over | 52 | 69 | -0.14 (-0.31 to +0.04) | +0.02 (-0.12 to +0.17) | -0.06 (-0.20 to +0.07) |
| twins, somebody else's | 55 | 69 | +0.05 (-0.14 to +0.24) | +0.03 (-0.13 to +0.19) | +0.02 (-0.14 to +0.18) |
| twins, no problem with this product | 194 | 69 | +0.15 (+0.01 to +0.28) | +0.07 (-0.05 to +0.19) | +0.06 (-0.06 to +0.18) |
| everyday, any | 328 | 3551 | +0.08 (+0.00 to +0.16) | +0.03 (-0.03 to +0.09) | +0.02 (-0.04 to +0.09) |
| everyday, over | 11 | 3551 | -0.17 (-0.50 to +0.23) | +0.11 (-0.16 to +0.44) | +0.01 (-0.23 to +0.32) |
| everyday, no problem with this product | 319 | 3551 | +0.09 (+0.00 to +0.18) | +0.03 (-0.04 to +0.09) | +0.03 (-0.04 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 4,991 | 0 | 0 | 34,571,354 | 5,231 | 41,484 | 0.63 |
| test | tables | 4,995 | 0 | 0 | 20,782,814 | 3,262 | 24,889 | 0.48 |
| test | no_photos | 1,909 | 0 | 0 | 17,418,248 | 7,902 | 39,844 | 0.58 |
| past | messy | 2,519 | 0 | 0 | 10,683,716 | 3,200 | 27,240 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KX2N3MZ8DCD | Fleece Blanket, Full/Queen | 16% | 12% | 51% | 11% | 39% | no |
| Twins: told by photo only | KC6MJ8KWT9E | Balloon Garland Kit, 110 Pieces | 21% | 24% | 31% | 20% | 59% | no |
| Twins: told something that is no problem with this product | KZ75P7SPM5T | Women's Narrow-Width Lace-Up Oxfords | 31% | 27% | 22% | 25% | 10% | no |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 16% | 26% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 17% | 7% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 28% | 70% | yes |
| Everyday: runs into something a photo showed | KCP9WZ9Y36A | Women's Single-Breasted Blazer | 28% | 29% | 36% | 25% | 40% | yes |
| Everyday: runs into something never told | K3Q89SDP355 | Wool Watch Cap | 14% | 14% | 27% | 12% | 62% | no |
| Everyday: a false lead | KEN9X63HSN3 | Rice Cooker, 6 Cup | 9% | 10% | 12% | 9% | 6% | no |
| Everyday: runs into nothing and came back | K5MGXYYANMB | High-Visibility Safety Vest, Class 2 | 14% | 15% | 20% | 14% | 20% | yes |
| Everyday: runs into nothing and was kept | KJZKJST7GD9 | Mobile Game Grip for Android Phones | 8% | 6% | 11% | 6% | 3% | no |
| All test orders: the customer told a fact while being denied a return | KP7K9TY22FN | Giant Breed Orthopedic Bed, 54 in | 18% | 23% | 21% | 23% | 28% | no |
