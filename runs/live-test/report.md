# Report: live-test

> **PROVISIONAL: 2,226 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 1,108 of 9,410 past orders.**

Made 2026-12-29 07:29 UTC from 2,226 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.077 (-0.093 to -0.062), n = 1,900 of 1,415 customers<br>What M1 can show is limited: 36 of these orders (1.9% (1.3% to 2.6%)) run into something the customer had told. Knowing all of that perfectly adds 0.017 (0.011 to 0.026) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.075 (-0.092 to -0.059), n = 1,900 of 1,415 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.008 (-0.011 to -0.004), n = 1,900 of 1,415 customers<br>With doubt about the formula's weights: -0.008 (-0.054 to +0.038). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.022 (-0.032 to -0.012), n = 1,900 of 1,415 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 88.0% (81.3% to 93.2%), n = 133<br>Google minus GBM, hard twins: right twins +9.8 (+1.9 to +18.1) points, n = 133<br>Hard pairs whose other customer told of something harmless here, 76: Google 82.9% (72.9% to 90.8%), GBM 76.3% (65.6% to 85.5%).<br>Hard pairs whose other customer told of something over, and said so, 31: Google 96.8% (83.8% to 100.0%), GBM 83.9% (67.4% to 96.8%).<br>Of these, an agent answered that it does not stand in the way (few), 18: Google 94.4% (74.2% to 100.0%), GBM 77.8% (54.8% to 94.4%).<br>Of these, an agent did not answer that it does not stand in the way (few), 13: Google 100.0% (77.2% to 100.0%), GBM 92.3% (66.7% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem (few), 26: Google 92.3% (75.9% to 100.0%), GBM 76.9% (58.0% to 92.3%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (2.9 to 4.0) points, n = 1,900 of 1,415 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+2.9 to +4.0) points, n = 1,900 of 1,415 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 76.9% (57.7% to 92.3%), n = 26<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.5% (42.3% to 80.8%), n = 26<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +15.4 (-2.2 to +34.6) points, n = 26<br>Too few customers or pairs for a verdict.<br>These 26 pairs (few): 76.9% (57.7% to 92.3%) with photos, 61.5% (42.3% to 80.8%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 16 pairs (few) remain without the 10 in which a customer's words describe another view than the picture: 75.0% (50.0% to 93.8%) with photos, 62.5% (37.5% to 87.5%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 28 hard pairs told by photo only (few): 78.6% (60.5% to 92.9%) with photos, 64.3% (45.8% to 82.1%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 53.6% (35.8% to 70.5%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.101 (-0.298 to 0.103), n = 30 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.002 (-0.002 to +0.006), n = 1,900 of 1,415 customers<br>The gain is too small to matter. |

## Everyday orders: 1,900, of 1,415 customers

Orders of one customer are alike, so they tell as much as 1,710 independent orders would about the true odds, and as 1,900 about what came back.

13.2% (11.7% to 14.7%) came back. Saying that of every order would give a log loss of 0.389 (0.362 to 0.419).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.831 (0.814 to 0.847) | 0.743 (0.712 to 0.775) | 0.345 (0.319 to 0.372) | 0.5 (0.3 to 1.0) | +0.4 (-0.0 to +0.9) |
| GBM | 0.843 (0.827 to 0.857) | 0.743 (0.713 to 0.775) | 0.344 (0.319 to 0.372) | 0.4 (0.3 to 1.0) | +0.3 (-0.2 to +0.8) |
| Google | 0.766 (0.742 to 0.786) | 0.716 (0.683 to 0.750) | 0.367 (0.342 to 0.392) | 3.5 (2.9 to 4.0) | +3.5 (+2.9 to +4.0) |
| GBM + Google | 0.835 (0.819 to 0.850) | 0.741 (0.710 to 0.773) | 0.346 (0.320 to 0.373) | 1.1 (0.8 to 1.7) | -0.2 (-0.8 to +0.2) |
| GBM, same formula without Google | 0.843 (0.827 to 0.857) | 0.743 (0.713 to 0.775) | 0.345 (0.319 to 0.372) | 1.0 (0.7 to 1.5) | -0.2 (-0.7 to +0.3) |
| GBM, tables only | 0.841 (0.824 to 0.855) | 0.739 (0.708 to 0.770) | 0.346 (0.321 to 0.373) | 0.4 (0.3 to 1.1) | +0.4 (-0.1 to +0.9) |
| GBM told the facts by hand | 0.847 (0.831 to 0.861) | 0.748 (0.718 to 0.779) | 0.343 (0.317 to 0.369) | 0.5 (0.3 to 1.0) | +0.3 (-0.2 to +0.8) |
| Google, tables only | 0.788 (0.768 to 0.806) | 0.723 (0.691 to 0.756) | 0.356 (0.330 to 0.383) | 1.4 (0.9 to 1.9) | +1.2 (+0.7 to +1.8) |
| Average of GBM and Google | 0.823 (0.804 to 0.838) | 0.735 (0.704 to 0.767) | 0.350 (0.326 to 0.376) | 1.9 (1.4 to 2.4) | +1.9 (+1.4 to +2.4) |
| The product's past return rate | 0.766 (0.745 to 0.785) | 0.719 (0.687 to 0.752) | 0.355 (0.327 to 0.383) | 0.4 (0.3 to 1.1) | +0.3 (-0.3 to +0.9) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.800 (0.769 to 0.830) | 0.311 (0.285 to 0.339) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.012 (-0.018 to -0.006) | -0.001 (-0.007 to +0.006) | +0.000 (-0.002 to +0.003) |
| Regression minus Google | +0.065 (+0.049 to +0.082) | +0.027 (+0.009 to +0.046) | -0.022 (-0.032 to -0.012) |
| Regression minus GBM + Google | -0.004 (-0.010 to +0.002) | +0.001 (-0.005 to +0.008) | -0.001 (-0.004 to +0.002) |
| GBM minus Google | +0.077 (+0.062 to +0.093) | +0.027 (+0.011 to +0.045) | -0.022 (-0.032 to -0.013) |
| GBM minus GBM + Google | +0.008 (+0.004 to +0.011) | +0.002 (-0.002 to +0.007) | -0.002 (-0.004 to +0.001) |
| Google minus GBM + Google | -0.069 (-0.087 to -0.052) | -0.025 (-0.046 to -0.005) | +0.021 (+0.010 to +0.032) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (14.4% to 17.6%) | 28.4% (26.3% to 30.3%) | 46.5% (44.2% to 48.5%) |
| GBM | 16.2% (14.6% to 17.8%) | 29.1% (27.0% to 31.0%) | 47.3% (45.2% to 49.3%) |
| Google | 13.9% (12.3% to 15.7%) | 26.1% (23.8% to 27.7%) | 43.8% (41.7% to 46.1%) |
| GBM + Google | 15.0% (13.6% to 16.8%) | 28.0% (26.2% to 30.3%) | 47.6% (45.3% to 49.4%) |
| GBM, same formula without Google | 16.2% (14.6% to 17.8%) | 29.1% (27.0% to 31.0%) | 47.3% (45.2% to 49.3%) |
| GBM, tables only | 15.8% (14.2% to 17.5%) | 28.1% (26.1% to 30.0%) | 46.6% (44.5% to 48.6%) |
| GBM told the facts by hand | 16.7% (15.1% to 18.4%) | 29.2% (27.3% to 31.3%) | 47.4% (45.2% to 49.4%) |
| Google, tables only | 15.1% (13.5% to 16.6%) | 26.6% (24.7% to 28.7%) | 44.2% (42.0% to 46.6%) |
| Average of GBM and Google | 15.3% (13.6% to 16.9%) | 27.3% (25.4% to 29.4%) | 46.7% (44.4% to 48.8%) |
| The product's past return rate | 13.0% (11.3% to 14.8%) | 24.2% (22.3% to 26.3%) | 42.9% (40.6% to 45.2%) |
| True odds (the ceiling) | 25.1% (23.9% to 26.1%) | 38.9% (37.3% to 40.3%) | 56.3% (54.9% to 57.8%) |

## Twin orders: 326, of 326 customers

27.3% (23.3% to 31.6%) came back. Saying that of every order would give a log loss of 0.586 (0.547 to 0.628).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.521 (0.453 to 0.581) | 0.583 (0.519 to 0.651) | 0.633 (0.557 to 0.710) | 8.9 (7.8 to 10.1) | -8.9 (-10.1 to -7.8) |
| GBM | 0.639 (0.578 to 0.689) | 0.621 (0.554 to 0.689) | 0.602 (0.534 to 0.675) | 7.4 (6.3 to 8.6) | -7.4 (-8.6 to -6.3) |
| Google | 0.624 (0.562 to 0.680) | 0.662 (0.599 to 0.729) | 0.623 (0.560 to 0.687) | 9.5 (8.0 to 12.1) | +9.1 (+6.7 to +11.6) |
| GBM + Google | 0.535 (0.463 to 0.596) | 0.585 (0.517 to 0.656) | 0.638 (0.559 to 0.719) | 10.3 (9.1 to 11.5) | -10.3 (-11.5 to -9.1) |
| GBM, same formula without Google | 0.639 (0.578 to 0.689) | 0.621 (0.554 to 0.689) | 0.605 (0.536 to 0.678) | 8.5 (7.4 to 9.7) | -8.5 (-9.7 to -7.4) |
| GBM, tables only | 0.519 (0.450 to 0.581) | 0.584 (0.520 to 0.652) | 0.633 (0.555 to 0.712) | 9.3 (8.2 to 10.4) | -9.3 (-10.4 to -8.2) |
| GBM told the facts by hand | 0.767 (0.720 to 0.806) | 0.665 (0.598 to 0.735) | 0.557 (0.501 to 0.616) | 2.1 (1.3 to 3.6) | -1.9 (-3.1 to -0.7) |
| Google, tables only | 0.534 (0.462 to 0.597) | 0.609 (0.539 to 0.674) | 0.614 (0.542 to 0.689) | 7.1 (6.0 to 8.4) | -7.1 (-8.3 to -6.0) |
| Average of GBM and Google | 0.681 (0.624 to 0.733) | 0.671 (0.606 to 0.738) | 0.557 (0.502 to 0.611) | 3.1 (2.2 to 5.1) | +0.9 (-0.7 to +2.5) |
| The product's past return rate | 0.458 (0.384 to 0.522) | 0.572 (0.511 to 0.636) | 0.638 (0.561 to 0.717) | 9.2 (8.1 to 10.5) | -9.2 (-10.4 to -8.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.777 (0.717 to 0.835) | 0.484 (0.427 to 0.543) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.118 (-0.158 to -0.083) | -0.038 (-0.065 to -0.010) | +0.030 (+0.016 to +0.046) |
| Regression minus Google | -0.103 (-0.179 to -0.025) | -0.080 (-0.157 to -0.004) | +0.010 (-0.074 to +0.092) |
| Regression minus GBM + Google | -0.014 (-0.047 to +0.018) | -0.002 (-0.025 to +0.021) | -0.005 (-0.018 to +0.007) |
| GBM minus Google | +0.015 (-0.050 to +0.082) | -0.042 (-0.110 to +0.025) | -0.021 (-0.096 to +0.054) |
| GBM minus GBM + Google | +0.104 (+0.082 to +0.132) | +0.036 (+0.017 to +0.056) | -0.036 (-0.051 to -0.022) |
| Google minus GBM + Google | +0.089 (+0.009 to +0.171) | +0.078 (-0.000 to +0.159) | -0.015 (-0.103 to +0.072) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.1% (8.5% to 12.0%) | 18.6% (15.7% to 21.3%) | 32.6% (29.1% to 35.3%) |
| GBM | 11.0% (9.8% to 12.8%) | 20.9% (18.4% to 23.3%) | 35.5% (32.3% to 38.9%) |
| Google | 7.9% (6.0% to 9.8%) | 17.2% (14.4% to 19.4%) | 30.0% (27.1% to 33.5%) |
| GBM + Google | 10.0% (8.6% to 12.1%) | 19.8% (17.1% to 22.2%) | 33.8% (30.5% to 37.1%) |
| GBM, same formula without Google | 11.0% (9.8% to 12.8%) | 20.9% (18.4% to 23.3%) | 35.5% (32.3% to 38.9%) |
| GBM, tables only | 10.0% (8.5% to 12.2%) | 19.2% (15.7% to 21.6%) | 32.3% (29.1% to 35.3%) |
| GBM told the facts by hand | 11.8% (10.1% to 13.5%) | 22.3% (20.0% to 24.5%) | 38.0% (35.3% to 41.4%) |
| Google, tables only | 10.1% (8.5% to 11.8%) | 19.2% (16.7% to 21.8%) | 34.1% (30.9% to 37.1%) |
| Average of GBM and Google | 11.8% (9.6% to 13.2%) | 18.9% (16.6% to 21.4%) | 33.8% (30.2% to 36.6%) |
| The product's past return rate | 8.8% (7.9% to 9.8%) | 16.8% (15.3% to 18.2%) | 30.4% (27.8% to 32.7%) |
| True odds (the ceiling) | 14.3% (13.4% to 15.2%) | 26.4% (24.9% to 27.9%) | 45.9% (43.8% to 47.9%) |

## Twins: 163 pairs, 133 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 133 | All pairs, 163 | The other customer told something that is no problem with this product, 76 | The other customer told only of something that is over, and said so, 31 | The other customer told only of somebody else's problem (few), 26 | The other customer told nothing on the subject, 30 |
|---|---|---|---|---|---|---|
| Regression | 58.7% (50.1% to 66.9%) | 55.2% (47.2% to 62.6%) | 60.5% (49.3% to 71.0%) | 64.5% (46.9% to 80.7%) | 46.2% (26.9% to 65.4%) | 40.0% (23.3% to 57.7%) |
| GBM | 78.2% (70.4% to 85.0%) | 72.4% (65.1% to 79.1%) | 76.3% (65.6% to 85.5%) | 83.9% (67.4% to 93.6%) | 76.9% (58.0% to 92.3%) | 46.7% (26.7% to 63.9%) |
| Google | 88.0% (81.3% to 93.2%) | 87.1% (81.1% to 92.0%) | 82.9% (72.9% to 90.8%) | 96.8% (83.8% to 100.0%) | 92.3% (75.9% to 100.0%) | 83.3% (66.4% to 96.7%) |
| GBM + Google | 63.2% (54.7% to 71.4%) | 58.9% (51.2% to 66.3%) | 60.5% (49.3% to 71.0%) | 71.0% (53.4% to 87.1%) | 61.5% (42.3% to 80.8%) | 40.0% (23.3% to 57.7%) |
| GBM, same formula without Google | 78.2% (70.4% to 85.0%) | 72.4% (65.1% to 79.1%) | 76.3% (65.6% to 85.5%) | 83.9% (67.4% to 93.6%) | 76.9% (58.0% to 92.3%) | 46.7% (26.7% to 63.9%) |
| GBM, tables only | 60.9% (52.4% to 69.2%) | 55.8% (47.9% to 63.8%) | 60.5% (48.7% to 71.0%) | 64.5% (46.9% to 80.7%) | 57.7% (38.5% to 76.9%) | 33.3% (16.7% to 51.2%) |
| GBM told the facts by hand | 92.5% (86.7% to 97.0%) | 90.8% (85.4% to 95.1%) | 97.4% (90.9% to 100.0%) | 77.4% (60.2% to 90.3%) | 96.2% (81.1% to 100.0%) | 83.3% (66.4% to 96.7%) |
| Google, tables only | 62.4% (53.9% to 70.7%) | 57.7% (50.0% to 65.6%) | 56.6% (45.4% to 68.4%) | 77.4% (60.2% to 90.3%) | 61.5% (42.3% to 80.8%) | 36.7% (20.0% to 54.5%) |
| Average of GBM and Google | 91.0% (84.9% to 95.5%) | 88.3% (82.5% to 93.2%) | 85.5% (75.9% to 93.4%) | 96.8% (83.8% to 100.0%) | 100.0% (87.1% to 100.0%) | 76.7% (59.1% to 90.0%) |
| The product's past return rate | 50.0% (41.6% to 58.4%) | 50.0% (42.4% to 57.6%) | 50.0% (39.0% to 61.0%) | 50.0% (33.4% to 66.6%) | 50.0% (32.1% to 67.9%) | 50.0% (33.1% to 66.8%) |
| True odds (the ceiling) | 97.0% (92.5% to 99.2%) | 96.9% (93.0% to 99.4%) | 96.0% (89.0% to 100.0%) | 100.0% (89.0% to 100.0%) | 96.2% (81.1% to 100.0%) | 96.7% (83.3% to 100.0%) |
| Google, no photos | 85.0% (77.9% to 90.2%) | 81.6% (74.9% to 87.7%) | 77.6% (67.1% to 86.8%) | 96.8% (83.8% to 100.0%) | 92.3% (75.9% to 100.0%) | 66.7% (48.8% to 83.3%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.4% (42.0% to 58.7%) | 50.3% (42.7% to 57.9%) |
| More returns refused | 49.6% (41.3% to 58.0%) | 49.7% (42.1% to 57.3%) |
| More text by the customer | 57.1% (48.6% to 65.4%) | 53.7% (46.0% to 61.4%) |
| More conversations | 52.3% (43.8% to 60.6%) | 51.5% (43.9% to 59.1%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 36 | 0.83 (0.63 to 0.94) | 0.86 (0.67 to 0.94) | 0.53 (0.22 to 0.77) | 0.83 (0.63 to 0.93) |
| Runs into something told in words only | 31 | 0.84 (0.63 to 0.95) | 0.85 (0.66 to 0.94) | 0.46 (0.10 to 0.74) | 0.83 (0.61 to 0.94) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 4 | 1.00 | 1.00 | 1.00 | 1.00 |
| Runs into something never told | 44 | 0.67 (0.43 to 0.83) | 0.66 (0.42 to 0.82) | 0.63 (0.38 to 0.80) | 0.66 (0.41 to 0.82) |
| Runs into nothing | 1,820 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.86) |
| False lead: told, but said to be over, or no problem here | 171 | 0.87 (0.81 to 0.91) | 0.85 (0.78 to 0.90) | 0.76 (0.67 to 0.82) | 0.84 (0.77 to 0.89) |
| Last contact by email | 676 | 0.84 (0.81 to 0.86) | 0.85 (0.83 to 0.87) | 0.78 (0.75 to 0.81) | 0.84 (0.82 to 0.86) |
| Last contact by chat | 477 | 0.79 (0.75 to 0.83) | 0.80 (0.77 to 0.84) | 0.73 (0.68 to 0.77) | 0.80 (0.75 to 0.83) |
| Last contact by phone | 747 | 0.84 (0.82 to 0.86) | 0.86 (0.83 to 0.88) | 0.78 (0.74 to 0.81) | 0.85 (0.83 to 0.87) |
| 1 conversation | 307 | 0.78 (0.72 to 0.82) | 0.79 (0.74 to 0.83) | 0.75 (0.69 to 0.80) | 0.78 (0.73 to 0.83) |
| 2 or 3 conversations | 542 | 0.85 (0.81 to 0.87) | 0.85 (0.82 to 0.87) | 0.79 (0.75 to 0.82) | 0.84 (0.81 to 0.87) |
| 4 to 7 conversations | 537 | 0.81 (0.78 to 0.85) | 0.83 (0.80 to 0.86) | 0.74 (0.70 to 0.78) | 0.83 (0.80 to 0.86) |
| 8 or more conversations | 514 | 0.86 (0.84 to 0.89) | 0.88 (0.85 to 0.90) | 0.78 (0.73 to 0.81) | 0.87 (0.84 to 0.89) |
| Was denied a return before | 359 | 0.84 (0.80 to 0.87) | 0.84 (0.80 to 0.87) | 0.72 (0.67 to 0.78) | 0.84 (0.80 to 0.87) |
| Told the shop a fact while being denied a return (few) | 2 | -1.00 | 1.00 | 1.00 | -1.00 |
| Never denied a return | 1,541 | 0.83 (0.81 to 0.85) | 0.84 (0.83 to 0.86) | 0.78 (0.75 to 0.80) | 0.83 (0.82 to 0.85) |
| Had an approved return that was never sent | 393 | 0.82 (0.77 to 0.85) | 0.84 (0.80 to 0.87) | 0.78 (0.73 to 0.82) | 0.83 (0.79 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| No approved return left unsent | 1,507 | 0.83 (0.81 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.74 to 0.79) | 0.84 (0.82 to 0.85) |
| Customer for less than a year | 252 | 0.76 (0.69 to 0.81) | 0.77 (0.70 to 0.82) | 0.68 (0.60 to 0.75) | 0.77 (0.70 to 0.82) |
| Customer for a year or more | 1,648 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.80) | 0.84 (0.83 to 0.86) |
| On sale for less than 3 months | 113 | 0.80 (0.71 to 0.86) | 0.82 (0.74 to 0.88) | 0.69 (0.56 to 0.78) | 0.83 (0.75 to 0.88) |
| On sale for 3 months or more | 1,787 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.77 (0.75 to 0.79) | 0.83 (0.82 to 0.85) |
| No photo in any conversation | 1,173 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.72 to 0.78) | 0.82 (0.80 to 0.84) |
| At least one photo | 727 | 0.85 (0.82 to 0.87) | 0.86 (0.84 to 0.88) | 0.78 (0.75 to 0.81) | 0.85 (0.83 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 148 | 78.4% (71.1% to 85.1%) | 119 | 91.6% (85.2% to 95.8%) | 82.3% (74.5% to 89.1%) |
| told by photo only | 41 | 39.0% (24.4% to 54.3%) | 40 | 75.0% (59.8% to 87.5%) | 45.0% (30.0% to 60.2%) |
| told in words and by photo (few) | 8 | 50.0% | 4 | 75.0% | 50.0% |
| never told | 42 | 2.4% (0.0% to 12.3%) | 0 | - | - |
| told less than 3 months ago (few) | 13 | 69.2% (38.5% to 92.3%) | 2 | 100.0% | 50.0% |
| told 3 to 12 months ago | 49 | 71.4% (57.6% to 83.7%) | 41 | 90.2% (77.5% to 97.6%) | 65.8% (48.8% to 80.5%) |
| told 1 to 2 years ago | 36 | 63.9% (47.2% to 80.6%) | 31 | 83.9% (67.4% to 96.8%) | 87.1% (71.2% to 96.8%) |
| told more than 2 years ago | 99 | 69.7% (60.1% to 77.9%) | 89 | 86.5% (77.9% to 93.3%) | 70.8% (60.6% to 79.8%) |
| told by email | 77 | 68.8% (57.8% to 78.1%) | 65 | 87.7% (77.5% to 95.4%) | 69.2% (56.9% to 79.1%) |
| told by chat | 53 | 62.3% (48.8% to 75.5%) | 44 | 79.5% (65.5% to 90.9%) | 61.4% (46.6% to 75.0%) |
| told by phone | 67 | 74.6% (63.1% to 85.1%) | 54 | 92.6% (82.5% to 98.2%) | 85.2% (73.4% to 94.4%) |
| told no fact while being denied a return | 193 | 68.9% (62.1% to 75.6%) | 159 | 87.4% (81.4% to 92.5%) | 72.3% (64.8% to 79.2%) |
| told a fact while being denied a return (few) | 4 | 75.0% | 4 | 75.0% | 75.0% |
| told no fact about a return approved but never sent | 195 | 69.2% (62.4% to 75.9%) | 162 | 87.0% (81.0% to 92.0%) | 72.2% (64.8% to 78.5%) |
| told a fact about a return approved but never sent (few) | 2 | 50.0% | 1 | 100.0% | 100.0% |
| 1 conversation | 32 | 71.9% (54.6% to 84.5%) | 28 | 85.7% (68.5% to 96.4%) | 75.0% (56.6% to 89.3%) |
| 2 or 3 conversations | 59 | 72.9% (60.4% to 83.0%) | 51 | 82.3% (69.8% to 92.2%) | 70.6% (56.9% to 82.3%) |
| 4 to 7 conversations | 62 | 67.7% (54.8% to 79.0%) | 55 | 89.1% (78.2% to 96.4%) | 81.8% (69.7% to 90.9%) |
| 8 or more conversations | 44 | 63.6% (47.7% to 77.3%) | 29 | 93.1% (78.0% to 100.0%) | 55.2% (37.5% to 72.4%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| iphone_home (few) | 14 | 85.7% (60.1% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 100.0% (75.8% to 100.0%) | 17 | 0.0% (0.0% to 18.4%) |
| petite (few) | 14 | 42.9% (14.3% to 67.4%) | 11 | 81.8% (52.3% to 100.0%) | 72.7% (43.4% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| tall (few) | 14 | 42.9% (14.3% to 71.4%) | 11 | 81.8% (52.3% to 100.0%) | 63.6% (27.3% to 90.9%) | 10 | 0.0% (0.0% to 27.8%) |
| orders_to_compare (few) | 11 | 0.0% (0.0% to 25.9%) | 7 | 100.0% | 85.7% | 31 | 0.0% (0.0% to 11.7%) |
| hates_assembly (few) | 10 | 60.0% (30.0% to 90.0%) | 9 | 77.8% | 66.7% | 1 | 0.0% |
| wide_feet (few) | 10 | 100.0% (72.2% to 100.0%) | 6 | 100.0% | 83.3% | 7 | 14.3% |
| no_apps (few) | 9 | 100.0% | 9 | 100.0% | 88.9% | 5 | 0.0% |
| android_home (few) | 8 | 100.0% | 7 | 100.0% | 100.0% | 14 | 0.0% (0.0% to 21.5%) |
| helps_parent (few) | 7 | 14.3% | 5 | 60.0% | 40.0% | 12 | 0.0% (0.0% to 25.9%) |
| low_sugar (few) | 7 | 71.4% | 4 | 100.0% | 75.0% | 3 | 0.0% |
| tiny_counter (few) | 7 | 85.7% | 7 | 85.7% | 57.1% | 9 | 0.0% |
| wool_itch (few) | 7 | 100.0% | 6 | 83.3% | 66.7% | 15 | 0.0% (0.0% to 20.4%) |
| sleeps_hot (few) | 6 | 100.0% | 5 | 100.0% | 100.0% | 3 | 33.3% |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 4 | 0.0% |
| induction_hob (few) | 5 | 100.0% | 5 | 100.0% | 80.0% | 6 | 0.0% |
| partner_vetoes (few) | 5 | 80.0% | 4 | 100.0% | 50.0% | 12 | 0.0% (0.0% to 25.9%) |
| vegan (few) | 5 | 100.0% | 2 | 100.0% | 100.0% | 11 | 9.1% (0.0% to 37.7%) |
| nickel_allergy (few) | 4 | 100.0% | 4 | 75.0% | 25.0% | 3 | 0.0% |
| no_drilling (few) | 4 | 100.0% | 4 | 100.0% | 50.0% | 5 | 0.0% |
| no_outdoor_space (few) | 4 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| no_plastic_food (few) | 4 | 100.0% | 4 | 100.0% | 75.0% | 3 | 0.0% |
| one_event (few) | 4 | 0.0% | 4 | 75.0% | 50.0% | 5 | 0.0% |
| small_hands (few) | 4 | 75.0% | 4 | 50.0% | 50.0% | 2 | 0.0% |
| back_injury (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 3 | 0.0% |
| between_sizes (few) | 3 | 66.7% | 2 | 50.0% | 50.0% | 17 | 5.9% (0.0% to 27.0%) |
| fragrance_sensitive (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 7 | 0.0% |
| hates_synthetics (few) | 3 | 33.3% | 3 | 100.0% | 66.7% | 24 | 8.3% (0.0% to 25.9%) |
| low_vision (few) | 3 | 66.7% | 3 | 66.7% | 66.7% | 5 | 0.0% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 6 | 0.0% |
| gluten_free (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| heavy_chewer (few) | 2 | 50.0% | 2 | 100.0% | 50.0% | 6 | 16.7% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 6 | 0.0% |
| narrow_stairs (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 2 | 50.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| picky_cat (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 5 | 0.0% |
| small_apartment (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 6 | 16.7% |
| weak_wifi (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| no_caffeine (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 1,824 | 34 | 0.954 (0.910 to 0.985) | 61.8% (44.1% to 76.5%) | 1.0% (0.6% to 1.6%) |
| twins | 326 | 163 | 0.917 (0.883 to 0.946) | 70.5% (63.1% to 77.3%) | 1.8% (0.0% to 5.3%) |

### What the photos add

Everyday orders with a photo in view, 726: ranking score 0.785 (0.751 to 0.813) with photos, 0.794 (0.763 to 0.821) without, difference -0.009 (-0.017 to -0.000).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 119 | 91.6% (85.2% to 95.8%) | 91.6% (85.2% to 95.8%) | +0.0 (-2.6 to +2.6) |
| told by photo only | 40 | 75.0% (59.8% to 87.5%) | 52.5% (37.5% to 67.5%) | +22.5 (+7.5 to +37.5) |
| told in words and by photo (few) | 4 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 57 | 30 | -0.10 (-0.30 to +0.11) | -0.04 (-0.18 to +0.11) | -0.12 (-0.26 to +0.03) |
| twins, over or somebody else's, against all others | 57 | 106 | -0.23 (-0.40 to -0.07) | -0.06 (-0.18 to +0.06) | -0.12 (-0.24 to -0.00) |
| twins, over | 31 | 30 | -0.09 (-0.35 to +0.15) | -0.01 (-0.18 to +0.14) | -0.12 (-0.28 to +0.03) |
| twins, somebody else's | 26 | 30 | -0.12 (-0.33 to +0.07) | -0.07 (-0.25 to +0.08) | -0.11 (-0.28 to +0.06) |
| twins, no problem with this product | 76 | 30 | +0.14 (-0.06 to +0.35) | +0.00 (-0.15 to +0.15) | -0.01 (-0.17 to +0.13) |
| everyday, any | 157 | 1591 | +0.11 (-0.00 to +0.23) | +0.04 (-0.05 to +0.12) | +0.04 (-0.05 to +0.13) |
| everyday, over | 2 | 1591 | -1.04 | -0.38 | -0.52 |
| everyday, no problem with this product | 155 | 1591 | +0.13 (+0.02 to +0.23) | +0.04 (-0.05 to +0.13) | +0.04 (-0.05 to +0.13) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 2,228 | 0 | 0 | 15,381,666 | 5,294 | 41,484 | 0.64 |
| test | tables | 2,229 | 0 | 0 | 9,260,359 | 3,276 | 24,889 | 0.48 |
| test | no_photos | 855 | 0 | 0 | 7,600,175 | 7,612 | 39,844 | 0.57 |
| past | messy | 1,108 | 0 | 0 | 4,747,899 | 3,178 | 27,149 | 0.52 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KBE6VN5H7FT | Dialogue Speaker for TV, ARC | 13% | 17% | 55% | 13% | 57% | no |
| Twins: told by photo only | KHVEFHVE8H8 | Women's Faux Leather Biker Jacket | 22% | 19% | 31% | 17% | 54% | no |
| Twins: told something that is no problem with this product | KDNTER7CX7V | Video Doorbell, 2K, Battery Powered | 11% | 9% | 19% | 8% | 3% | no |
| Twins: told only old news or somebody else's problem | K6FNMJF4WBJ | Countertop Convection Oven, 10 Functions | 17% | 25% | 16% | 24% | 12% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 17% | 7% | no |
| Everyday: runs into something told in words | KPP2RFW93J5 | Expedition Down Parka, 800 Fill | 21% | 27% | 43% | 22% | 46% | no |
| Everyday: runs into something a photo showed | KCJYYG6G93F | Plastic Food Container Set, 40 Pieces | 10% | 14% | 15% | 14% | 23% | no |
| Everyday: runs into something never told | KY8STPGFBB4 | Women's V-Neck Pullover Sweater | 27% | 25% | 30% | 23% | 44% | yes |
| Everyday: a false lead | KZXM3YPN6NB | Men's Trucker Jacket, Sherpa Lined | 19% | 20% | 12% | 21% | 86% | yes |
| Everyday: runs into nothing and came back | K7F6XRB3GNE | Snow Shovel, 24 in Poly Blade | 20% | 20% | 19% | 19% | 32% | yes |
| Everyday: runs into nothing and was kept | KCY6JEEERNM | Building Bricks Bucket, 600 Pieces | 9% | 9% | 11% | 9% | 23% | no |
| All test orders: the customer told a fact while being denied a return | KP7K9TY22FN | Giant Breed Orthopedic Bed, 54 in | 18% | 23% | 21% | 20% | 28% | no |
