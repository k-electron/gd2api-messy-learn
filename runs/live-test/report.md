# Report: live-test

> **PROVISIONAL: 14,941 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 7,668 of 9,410 past orders.**

Made 2027-01-02 01:40 UTC from 14,941 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.088 to -0.075), n = 12,729 of 4,225 customers<br>What M1 can show is limited: 250 of these orders (2.0% (1.7% to 2.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.011 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.082 (-0.089 to -0.075), n = 12,729 of 4,225 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to -0.000), n = 12,729 of 4,225 customers<br>With doubt about the formula's weights: -0.001 (-0.006 to +0.004). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.028 to -0.019), n = 12,729 of 4,225 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.7% (83.3% to 87.9%), n = 876<br>Google minus GBM, hard twins: right twins +8.2 (+5.1 to +11.4) points, n = 876<br>Hard pairs whose other customer told of something harmless here, 561: Google 84.0% (80.7% to 87.0%), GBM 75.0% (71.3% to 78.5%).<br>Hard pairs whose other customer told of something over, and said so, 154: Google 90.3% (84.5% to 94.8%), GBM 81.8% (75.0% to 87.7%).<br>Of these, an agent answered that it does not stand in the way, 78: Google 88.5% (79.5% to 94.9%), GBM 74.4% (63.7% to 83.3%).<br>Of these, an agent did not answer that it does not stand in the way, 76: Google 92.1% (83.8% to 97.4%), GBM 89.5% (80.6% to 96.0%).<br>Hard pairs whose other customer told of somebody else's problem, 161: Google 87.6% (81.6% to 92.5%), GBM 82.0% (75.3% to 87.6%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.1 to 3.7) points, n = 12,729 of 4,225 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.1 to +3.7) points, n = 12,729 of 4,225 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 76.9% (69.4% to 83.7%), n = 147<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 59.2% (51.1% to 67.3%), n = 147<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.7 (+10.9 to +24.5) points, n = 147<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 147 pairs: 76.9% (69.4% to 83.7%) with photos, 59.2% (51.1% to 67.3%) without. The photos move Google from the wrong customer to the right one in 28 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 103 pairs remain without the 44 in which a customer's words describe another view than the picture: 76.7% (67.7% to 84.5%) with photos, 57.3% (47.6% to 67.0%) without. The photos move Google from the wrong customer to the right one in 21 pairs and from the right one to the wrong one in 1.<br>All 160 hard pairs told by photo only: 77.5% (70.4% to 83.8%) with photos, 59.4% (51.6% to 66.9%) without. The photos move Google from the wrong customer to the right one in 31 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.1% (46.3% to 61.6%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.028 (-0.060 to 0.114), n = 230 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 12,729 of 4,225 customers<br>The gain is too small to matter. |

## Everyday orders: 12,729, of 4,225 customers

Orders of one customer are alike, so they tell as much as 6,922 independent orders would about the true odds, and as 11,159 about what came back.

13.9% (13.3% to 14.5%) came back. Saying that of every order would give a log loss of 0.403 (0.392 to 0.415).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.822 to 0.837) | 0.744 (0.732 to 0.757) | 0.356 (0.345 to 0.367) | 0.4 (0.2 to 0.6) | +0.4 (+0.1 to +0.6) |
| GBM | 0.839 (0.831 to 0.846) | 0.749 (0.737 to 0.761) | 0.354 (0.343 to 0.365) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google | 0.757 (0.747 to 0.767) | 0.724 (0.711 to 0.737) | 0.373 (0.363 to 0.384) | 3.4 (3.1 to 3.7) | +3.4 (+3.1 to +3.7) |
| GBM + Google | 0.838 (0.831 to 0.845) | 0.749 (0.737 to 0.761) | 0.354 (0.343 to 0.364) | 0.5 (0.3 to 0.7) | +0.0 (-0.2 to +0.2) |
| GBM, same formula without Google | 0.839 (0.831 to 0.846) | 0.749 (0.737 to 0.761) | 0.354 (0.343 to 0.365) | 0.4 (0.3 to 0.7) | +0.0 (-0.2 to +0.2) |
| GBM, tables only | 0.839 (0.831 to 0.846) | 0.747 (0.735 to 0.760) | 0.355 (0.344 to 0.365) | 0.4 (0.3 to 0.7) | +0.3 (+0.1 to +0.6) |
| GBM told the facts by hand | 0.840 (0.833 to 0.848) | 0.752 (0.739 to 0.764) | 0.352 (0.342 to 0.363) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google, tables only | 0.781 (0.772 to 0.790) | 0.727 (0.715 to 0.741) | 0.364 (0.353 to 0.375) | 1.2 (1.0 to 1.4) | +1.1 (+0.9 to +1.4) |
| Average of GBM and Google | 0.814 (0.806 to 0.822) | 0.741 (0.729 to 0.754) | 0.358 (0.348 to 0.369) | 1.8 (1.6 to 2.1) | +1.8 (+1.6 to +2.1) |
| The product's past return rate | 0.767 (0.757 to 0.777) | 0.720 (0.708 to 0.733) | 0.366 (0.355 to 0.377) | 0.3 (0.2 to 0.6) | +0.2 (-0.2 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.799 to 0.822) | 0.313 (0.303 to 0.324) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.011 to -0.007) | -0.005 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.072 (+0.066 to +0.080) | +0.020 (+0.014 to +0.027) | -0.018 (-0.021 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.010 to -0.005) | -0.005 (-0.008 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.081 (+0.075 to +0.088) | +0.025 (+0.019 to +0.031) | -0.019 (-0.023 to -0.016) |
| GBM minus GBM + Google | +0.001 (+0.000 to +0.002) | -0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.080 (-0.087 to -0.075) | -0.025 (-0.031 to -0.020) | +0.019 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.8% (15.2% to 16.4%) | 28.1% (27.3% to 28.9%) | 46.5% (45.6% to 47.3%) |
| GBM | 16.5% (15.8% to 17.1%) | 28.6% (27.8% to 29.4%) | 47.3% (46.5% to 48.2%) |
| Google | 14.4% (13.7% to 15.0%) | 25.9% (25.1% to 26.8%) | 43.8% (42.9% to 44.7%) |
| GBM + Google | 16.6% (15.9% to 17.2%) | 28.7% (27.9% to 29.5%) | 47.4% (46.6% to 48.3%) |
| GBM, same formula without Google | 16.5% (15.8% to 17.1%) | 28.6% (27.8% to 29.4%) | 47.3% (46.5% to 48.2%) |
| GBM, tables only | 16.1% (15.4% to 16.7%) | 28.3% (27.6% to 29.1%) | 46.8% (46.0% to 47.7%) |
| GBM told the facts by hand | 16.9% (16.3% to 17.5%) | 28.9% (28.1% to 29.8%) | 47.6% (46.7% to 48.4%) |
| Google, tables only | 14.9% (14.3% to 15.5%) | 26.5% (25.6% to 27.3%) | 44.3% (43.4% to 45.2%) |
| Average of GBM and Google | 16.0% (15.3% to 16.6%) | 27.8% (27.0% to 28.6%) | 46.2% (45.3% to 47.0%) |
| The product's past return rate | 13.0% (12.4% to 13.7%) | 24.2% (23.4% to 24.9%) | 42.8% (41.9% to 43.8%) |
| True odds (the ceiling) | 25.0% (24.5% to 25.4%) | 38.9% (38.3% to 39.6%) | 56.5% (55.8% to 57.1%) |

## Twin orders: 2,212, of 2,212 customers

25.5% (23.8% to 27.3%) came back. Saying that of every order would give a log loss of 0.568 (0.549 to 0.587).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.536 (0.510 to 0.562) | 0.644 (0.620 to 0.669) | 0.576 (0.546 to 0.607) | 8.7 (8.3 to 9.2) | -8.6 (-9.0 to -8.1) |
| GBM | 0.669 (0.647 to 0.690) | 0.684 (0.660 to 0.709) | 0.544 (0.516 to 0.573) | 6.9 (6.4 to 7.3) | -6.9 (-7.3 to -6.4) |
| Google | 0.656 (0.634 to 0.678) | 0.669 (0.644 to 0.694) | 0.603 (0.578 to 0.628) | 8.8 (8.1 to 9.7) | +8.5 (+7.6 to +9.4) |
| GBM + Google | 0.714 (0.694 to 0.733) | 0.698 (0.674 to 0.722) | 0.532 (0.506 to 0.559) | 6.0 (5.6 to 6.5) | -6.0 (-6.5 to -5.6) |
| GBM, same formula without Google | 0.669 (0.647 to 0.690) | 0.684 (0.660 to 0.709) | 0.545 (0.517 to 0.575) | 7.2 (6.8 to 7.7) | -7.2 (-7.7 to -6.8) |
| GBM, tables only | 0.541 (0.515 to 0.567) | 0.641 (0.616 to 0.666) | 0.579 (0.548 to 0.611) | 8.9 (8.5 to 9.4) | -8.9 (-9.3 to -8.5) |
| GBM told the facts by hand | 0.794 (0.778 to 0.809) | 0.726 (0.700 to 0.749) | 0.506 (0.483 to 0.529) | 1.8 (1.3 to 2.2) | -1.7 (-2.2 to -1.3) |
| Google, tables only | 0.523 (0.495 to 0.550) | 0.634 (0.609 to 0.660) | 0.580 (0.549 to 0.610) | 7.6 (7.1 to 8.2) | -6.9 (-7.4 to -6.4) |
| Average of GBM and Google | 0.708 (0.688 to 0.728) | 0.688 (0.663 to 0.713) | 0.527 (0.505 to 0.548) | 2.9 (2.4 to 3.5) | +0.8 (+0.2 to +1.4) |
| The product's past return rate | 0.491 (0.464 to 0.516) | 0.625 (0.601 to 0.649) | 0.585 (0.553 to 0.617) | 9.1 (8.6 to 9.5) | -9.1 (-9.5 to -8.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.785 (0.763 to 0.806) | 0.465 (0.442 to 0.489) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.132 (-0.145 to -0.120) | -0.040 (-0.052 to -0.029) | +0.032 (+0.026 to +0.039) |
| Regression minus Google | -0.120 (-0.147 to -0.093) | -0.025 (-0.051 to -0.000) | -0.027 (-0.056 to +0.002) |
| Regression minus GBM + Google | -0.177 (-0.192 to -0.163) | -0.054 (-0.068 to -0.041) | +0.044 (+0.036 to +0.052) |
| GBM minus Google | +0.012 (-0.012 to +0.036) | +0.015 (-0.008 to +0.038) | -0.059 (-0.085 to -0.033) |
| GBM minus GBM + Google | -0.045 (-0.050 to -0.040) | -0.013 (-0.018 to -0.009) | +0.011 (+0.009 to +0.014) |
| Google minus GBM + Google | -0.057 (-0.077 to -0.036) | -0.029 (-0.048 to -0.009) | +0.071 (+0.047 to +0.094) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.6% (7.9% to 9.6%) | 17.6% (16.5% to 18.5%) | 31.4% (30.2% to 32.6%) |
| GBM | 10.2% (9.4% to 10.9%) | 19.6% (18.6% to 20.6%) | 35.8% (34.5% to 36.9%) |
| Google | 8.4% (7.7% to 9.1%) | 17.2% (16.2% to 18.0%) | 32.0% (30.9% to 33.4%) |
| GBM + Google | 10.7% (10.0% to 11.5%) | 20.2% (19.1% to 21.1%) | 36.8% (35.6% to 37.8%) |
| GBM, same formula without Google | 10.2% (9.4% to 10.9%) | 19.6% (18.6% to 20.6%) | 35.8% (34.5% to 36.9%) |
| GBM, tables only | 8.7% (8.0% to 9.5%) | 17.1% (16.1% to 18.2%) | 31.8% (30.5% to 33.1%) |
| GBM told the facts by hand | 11.9% (11.3% to 12.5%) | 22.6% (21.8% to 23.5%) | 39.7% (38.6% to 40.7%) |
| Google, tables only | 8.5% (7.8% to 9.3%) | 16.8% (15.7% to 17.9%) | 31.7% (30.5% to 33.0%) |
| Average of GBM and Google | 11.0% (10.3% to 11.7%) | 19.6% (18.8% to 20.7%) | 34.2% (33.1% to 35.5%) |
| The product's past return rate | 8.6% (8.2% to 9.1%) | 16.6% (16.0% to 17.3%) | 30.1% (29.2% to 31.2%) |
| True odds (the ceiling) | 14.6% (14.2% to 15.0%) | 26.6% (26.0% to 27.2%) | 46.2% (45.4% to 46.9%) |

## Twins: 1,106 pairs, 876 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 876 | All pairs, 1,106 | The other customer told something that is no problem with this product, 561 | The other customer told only of something that is over, and said so, 154 | The other customer told only of somebody else's problem, 161 | The other customer told nothing on the subject, 230 |
|---|---|---|---|---|---|---|
| Regression | 52.8% (49.5% to 56.3%) | 50.5% (47.6% to 53.6%) | 50.8% (46.7% to 55.1%) | 55.2% (47.3% to 62.8%) | 57.8% (50.0% to 65.1%) | 41.7% (35.5% to 48.2%) |
| GBM | 77.5% (74.6% to 80.2%) | 74.2% (71.6% to 76.8%) | 75.0% (71.3% to 78.5%) | 81.8% (75.0% to 87.7%) | 82.0% (75.3% to 87.2%) | 61.7% (55.2% to 67.8%) |
| Google | 85.7% (83.3% to 87.9%) | 85.6% (83.4% to 87.7%) | 84.0% (80.7% to 87.0%) | 90.3% (84.5% to 94.8%) | 87.6% (81.6% to 92.5%) | 85.2% (80.0% to 90.0%) |
| GBM + Google | 85.8% (83.4% to 88.2%) | 84.2% (81.9% to 86.4%) | 84.1% (80.9% to 87.2%) | 88.3% (82.3% to 92.9%) | 89.4% (83.7% to 93.8%) | 77.8% (72.0% to 83.0%) |
| GBM, same formula without Google | 77.5% (74.6% to 80.2%) | 74.2% (71.6% to 76.8%) | 75.0% (71.3% to 78.5%) | 81.8% (75.0% to 87.7%) | 82.0% (75.3% to 87.2%) | 61.7% (55.2% to 67.8%) |
| GBM, tables only | 53.2% (49.9% to 56.5%) | 50.2% (47.2% to 53.2%) | 49.7% (45.6% to 53.9%) | 58.4% (50.5% to 65.9%) | 60.2% (52.5% to 67.7%) | 38.7% (32.6% to 45.1%) |
| GBM told the facts by hand | 93.7% (91.9% to 95.3%) | 93.8% (92.3% to 95.3%) | 96.8% (95.0% to 98.0%) | 77.9% (70.7% to 84.4%) | 98.1% (94.7% to 100.0%) | 94.3% (90.6% to 97.0%) |
| Google, tables only | 53.4% (50.1% to 56.7%) | 51.4% (48.5% to 54.4%) | 49.5% (45.4% to 53.8%) | 62.3% (53.9% to 69.6%) | 58.4% (50.7% to 66.5%) | 43.9% (37.4% to 50.4%) |
| Average of GBM and Google | 87.7% (85.3% to 89.8%) | 87.0% (84.9% to 89.0%) | 85.9% (82.8% to 88.8%) | 90.9% (85.3% to 95.5%) | 90.7% (85.2% to 95.0%) | 84.4% (79.1% to 88.7%) |
| The product's past return rate | 50.0% (46.7% to 53.3%) | 50.0% (47.1% to 52.9%) | 50.0% (45.9% to 54.1%) | 50.0% (42.2% to 57.8%) | 50.0% (42.4% to 57.6%) | 50.0% (43.6% to 56.4%) |
| True odds (the ceiling) | 98.1% (96.9% to 99.0%) | 98.2% (97.2% to 98.9%) | 98.4% (97.0% to 99.3%) | 99.4% (96.4% to 100.0%) | 95.7% (91.3% to 98.1%) | 98.7% (96.2% to 100.0%) |
| Google, no photos | 82.3% (79.6% to 84.8%) | 81.7% (79.3% to 83.9%) | 79.9% (76.3% to 83.4%) | 89.0% (83.0% to 93.5%) | 84.5% (78.1% to 90.1%) | 79.1% (73.4% to 84.4%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.8% to 53.4%) | 50.1% (47.2% to 53.1%) |
| More returns refused | 49.9% (46.6% to 53.2%) | 50.0% (47.1% to 53.0%) |
| More text by the customer | 49.9% (46.6% to 53.2%) | 49.9% (46.8% to 52.8%) |
| More conversations | 49.4% (46.1% to 52.7%) | 49.3% (46.3% to 52.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 250 | 0.69 (0.60 to 0.76) | 0.71 (0.63 to 0.78) | 0.35 (0.23 to 0.47) | 0.73 (0.65 to 0.79) |
| Runs into something told in words only | 203 | 0.69 (0.58 to 0.78) | 0.70 (0.59 to 0.79) | 0.30 (0.15 to 0.43) | 0.71 (0.61 to 0.79) |
| Runs into something told by photo only (few) | 9 | 0.58 | 0.63 | 0.03 | 0.53 |
| Runs into something told in words and by photo | 38 | 0.66 (0.40 to 0.83) | 0.72 (0.52 to 0.86) | 0.53 (0.26 to 0.71) | 0.74 (0.54 to 0.87) |
| Runs into something never told | 318 | 0.76 (0.70 to 0.81) | 0.76 (0.70 to 0.81) | 0.69 (0.61 to 0.75) | 0.76 (0.70 to 0.81) |
| Runs into nothing | 12,161 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 1,060 | 0.85 (0.83 to 0.88) | 0.86 (0.83 to 0.88) | 0.73 (0.69 to 0.76) | 0.85 (0.83 to 0.87) |
| Last contact by email | 4,523 | 0.83 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 3,144 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by phone | 5,062 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| 1 conversation | 2,181 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 3,421 | 0.83 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.84) |
| 4 to 7 conversations | 3,677 | 0.83 (0.81 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 3,450 | 0.86 (0.85 to 0.88) | 0.87 (0.86 to 0.88) | 0.78 (0.76 to 0.79) | 0.87 (0.86 to 0.88) |
| Was denied a return before | 2,558 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return | 54 | 0.67 (0.44 to 0.79) | 0.76 (0.57 to 0.86) | 0.59 (0.32 to 0.74) | 0.77 (0.57 to 0.87) |
| Never denied a return | 10,171 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,608 | 0.84 (0.82 to 0.85) | 0.85 (0.84 to 0.87) | 0.77 (0.76 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 23 | 0.73 (0.30 to 0.92) | 0.82 (0.49 to 0.95) | 0.84 (0.56 to 0.96) | 0.83 (0.51 to 0.96) |
| No approved return left unsent | 10,121 | 0.83 (0.82 to 0.84) | 0.83 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 1,633 | 0.76 (0.74 to 0.79) | 0.77 (0.74 to 0.79) | 0.72 (0.68 to 0.74) | 0.77 (0.74 to 0.79) |
| Customer for a year or more | 11,096 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| On sale for less than 3 months | 785 | 0.69 (0.65 to 0.73) | 0.72 (0.68 to 0.76) | 0.60 (0.55 to 0.65) | 0.72 (0.68 to 0.75) |
| On sale for 3 months or more | 11,944 | 0.84 (0.83 to 0.84) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| No photo in any conversation | 7,827 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.83) | 0.75 (0.74 to 0.76) | 0.82 (0.81 to 0.83) |
| At least one photo | 4,902 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.77 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 1,026 | 74.7% (71.8% to 77.3%) | 840 | 87.5% (85.1% to 89.6%) | 81.1% (78.3% to 83.6%) |
| told by photo only | 232 | 46.1% (39.8% to 52.5%) | 224 | 76.8% (70.8% to 82.2%) | 47.3% (40.6% to 54.0%) |
| told in words and by photo | 79 | 81.0% (71.0% to 88.8%) | 42 | 95.2% (84.2% to 100.0%) | 81.0% (66.7% to 92.9%) |
| never told | 310 | 1.6% (0.3% to 3.7%) | 0 | - | - |
| told less than 3 months ago | 93 | 65.6% (55.5% to 75.2%) | 50 | 92.0% (81.2% to 98.0%) | 76.0% (62.6% to 88.0%) |
| told 3 to 12 months ago | 303 | 71.3% (65.5% to 76.6%) | 248 | 88.7% (84.2% to 92.3%) | 73.4% (67.6% to 78.6%) |
| told 1 to 2 years ago | 289 | 69.9% (64.4% to 75.5%) | 243 | 85.2% (80.2% to 89.3%) | 78.2% (72.6% to 83.5%) |
| told more than 2 years ago | 652 | 70.2% (66.6% to 73.7%) | 565 | 83.9% (80.6% to 87.1%) | 72.7% (68.9% to 76.3%) |
| told by email | 536 | 67.9% (63.8% to 72.0%) | 454 | 85.2% (81.7% to 88.3%) | 70.5% (66.1% to 74.5%) |
| told by chat | 363 | 66.7% (61.4% to 71.4%) | 294 | 84.0% (79.4% to 88.1%) | 71.4% (66.0% to 76.9%) |
| told by phone | 438 | 75.6% (71.2% to 79.5%) | 358 | 87.4% (83.6% to 90.8%) | 81.3% (76.9% to 85.0%) |
| told no fact while being denied a return | 1,270 | 69.8% (67.2% to 72.4%) | 1,050 | 85.9% (83.7% to 87.9%) | 74.1% (71.3% to 76.8%) |
| told a fact while being denied a return | 67 | 74.6% (63.0% to 85.1%) | 56 | 80.4% (68.2% to 91.1%) | 76.8% (64.2% to 87.5%) |
| told no fact about a return approved but never sent | 1,315 | 70.2% (67.6% to 72.7%) | 1,090 | 86.1% (83.9% to 88.0%) | 74.1% (71.5% to 76.6%) |
| told a fact about a return approved but never sent (few) | 22 | 63.6% (42.4% to 82.6%) | 16 | 56.2% (31.2% to 81.2%) | 81.2% (57.0% to 100.0%) |
| 1 conversation | 211 | 76.3% (70.0% to 82.0%) | 190 | 88.9% (83.7% to 93.2%) | 81.6% (75.5% to 86.8%) |
| 2 or 3 conversations | 431 | 72.4% (68.0% to 76.4%) | 386 | 83.7% (79.7% to 87.3%) | 73.1% (68.4% to 77.2%) |
| 4 to 7 conversations | 419 | 68.3% (63.6% to 72.6%) | 347 | 86.7% (82.7% to 90.2%) | 75.8% (71.0% to 80.1%) |
| 8 or more conversations | 276 | 64.5% (58.3% to 70.6%) | 183 | 84.2% (78.2% to 89.1%) | 66.1% (58.5% to 73.2%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 105 | 7.6% (2.9% to 14.4%) | 54 | 64.8% (51.5% to 77.8%) | 83.3% (71.3% to 92.6%) | 208 | 1.0% (0.0% to 5.2%) |
| tall | 86 | 62.8% (51.7% to 73.5%) | 53 | 81.1% (68.6% to 90.6%) | 73.6% (60.4% to 84.9%) | 70 | 2.9% (0.0% to 9.9%) |
| petite | 83 | 65.1% (54.2% to 74.7%) | 60 | 85.0% (73.9% to 93.3%) | 66.7% (53.3% to 78.3%) | 118 | 7.6% (3.3% to 14.0%) |
| iphone_home | 69 | 79.7% (68.8% to 88.4%) | 60 | 88.3% (77.8% to 95.0%) | 96.7% (88.6% to 100.0%) | 114 | 0.9% (0.0% to 4.8%) |
| android_home | 62 | 85.5% (74.7% to 93.5%) | 56 | 94.6% (85.4% to 100.0%) | 96.4% (87.9% to 100.0%) | 74 | 0.0% (0.0% to 5.1%) |
| hates_assembly | 62 | 53.2% (41.0% to 66.1%) | 60 | 73.3% (61.0% to 85.0%) | 66.7% (54.1% to 78.3%) | 25 | 0.0% (0.0% to 13.3%) |
| hates_synthetics | 58 | 75.9% (63.5% to 85.0%) | 48 | 89.6% (77.8% to 97.9%) | 85.4% (72.8% to 95.8%) | 144 | 3.5% (0.7% to 7.9%) |
| wool_itch | 52 | 94.2% (84.4% to 100.0%) | 37 | 94.6% (82.3% to 100.0%) | 54.0% (37.8% to 70.3%) | 107 | 1.9% (0.0% to 6.6%) |
| wide_feet | 51 | 100.0% (92.6% to 100.0%) | 38 | 92.1% (79.2% to 100.0%) | 60.5% (44.7% to 76.3%) | 56 | 10.7% (3.5% to 21.5%) |
| no_apps | 50 | 94.0% (83.8% to 100.0%) | 50 | 98.0% (89.5% to 100.0%) | 98.0% (89.5% to 100.0%) | 37 | 2.7% (0.0% to 13.8%) |
| partner_vetoes | 45 | 20.0% (8.9% to 34.2%) | 31 | 90.3% (75.1% to 100.0%) | 80.7% (63.7% to 93.5%) | 88 | 0.0% (0.0% to 4.9%) |
| tiny_counter | 45 | 62.2% (47.6% to 75.6%) | 43 | 76.7% (62.3% to 88.4%) | 65.1% (50.2% to 79.1%) | 52 | 1.9% (0.0% to 10.1%) |
| vegan | 37 | 94.6% (82.3% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 62 | 6.5% (1.5% to 15.4%) |
| helps_parent | 36 | 8.3% (0.0% to 21.8%) | 34 | 58.8% (41.2% to 73.6%) | 55.9% (38.2% to 71.1%) | 62 | 1.6% (0.0% to 8.6%) |
| between_sizes | 35 | 65.7% (49.1% to 82.9%) | 31 | 71.0% (53.4% to 87.1%) | 71.0% (53.4% to 84.0%) | 106 | 12.3% (5.8% to 21.0%) |
| induction_hob | 35 | 100.0% (90.1% to 100.0%) | 34 | 100.0% (89.8% to 100.0%) | 61.8% (44.1% to 76.5%) | 47 | 2.1% (0.0% to 11.1%) |
| no_drilling | 33 | 100.0% (89.6% to 100.0%) | 31 | 96.8% (83.8% to 100.0%) | 77.4% (60.2% to 90.3%) | 44 | 0.0% (0.0% to 8.0%) |
| sleeps_hot | 33 | 97.0% (84.7% to 100.0%) | 31 | 93.5% (79.3% to 100.0%) | 77.4% (60.2% to 93.5%) | 23 | 8.7% (0.0% to 26.8%) |
| small_hands | 31 | 77.4% (60.2% to 90.3%) | 30 | 86.7% (70.3% to 96.7%) | 60.0% (40.0% to 76.7%) | 12 | 0.0% (0.0% to 24.2%) |
| low_sugar | 30 | 90.0% (74.4% to 100.0%) | 24 | 100.0% (86.2% to 100.0%) | 70.8% (50.8% to 87.5%) | 31 | 0.0% (0.0% to 12.9%) |
| fragrance_sensitive (few) | 26 | 96.2% (81.1% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 66.7% (42.9% to 85.7%) | 29 | 0.0% (0.0% to 13.3%) |
| big_dog (few) | 24 | 91.7% (74.1% to 100.0%) | 20 | 80.0% (58.4% to 95.0%) | 65.0% (43.3% to 85.0%) | 25 | 0.0% (0.0% to 14.9%) |
| no_plastic_food (few) | 23 | 100.0% (85.7% to 100.0%) | 22 | 90.9% (72.2% to 100.0%) | 90.9% (72.2% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| back_injury (few) | 22 | 90.9% (72.2% to 100.0%) | 21 | 85.7% (65.4% to 100.0%) | 47.6% (28.3% to 67.6%) | 31 | 9.7% (0.0% to 25.0%) |
| no_outdoor_space (few) | 22 | 100.0% (85.1% to 100.0%) | 18 | 94.4% (74.2% to 100.0%) | 83.3% (60.8% to 100.0%) | 31 | 0.0% (0.0% to 11.0%) |
| picky_cat (few) | 21 | 47.6% (28.3% to 67.6%) | 20 | 80.0% (58.4% to 95.0%) | 85.0% (64.0% to 100.0%) | 18 | 11.1% (0.0% to 33.5%) |
| heavy_chewer (few) | 20 | 80.0% (58.4% to 95.0%) | 20 | 90.0% (69.9% to 100.0%) | 65.0% (43.3% to 85.0%) | 24 | 4.2% (0.0% to 20.2%) |
| nickel_allergy (few) | 19 | 94.7% (75.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 58.8% (35.3% to 82.3%) | 14 | 0.0% (0.0% to 21.5%) |
| low_vision (few) | 17 | 76.5% (52.7% to 94.1%) | 16 | 81.2% (56.2% to 100.0%) | 62.5% (37.5% to 87.5%) | 22 | 0.0% (0.0% to 15.5%) |
| narrow_feet (few) | 16 | 81.2% (56.2% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (26.7% to 80.0%) | 29 | 3.5% (0.0% to 17.2%) |
| old_wiring (few) | 15 | 46.7% (20.0% to 73.3%) | 15 | 80.0% (54.8% to 100.0%) | 66.7% (40.0% to 93.3%) | 20 | 20.0% (5.0% to 41.6%) |
| one_event (few) | 15 | 13.3% (0.0% to 37.9%) | 15 | 80.0% (54.8% to 100.0%) | 40.0% (13.3% to 66.7%) | 32 | 3.1% (0.0% to 15.8%) |
| small_apartment (few) | 15 | 80.0% (54.8% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 31 | 3.2% (0.0% to 16.2%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 25 | 0.0% (0.0% to 13.8%) |
| mouthing_toddler (few) | 10 | 60.0% (30.0% to 90.0%) | 10 | 50.0% (20.0% to 80.0%) | 80.0% (49.0% to 100.0%) | 22 | 4.5% (0.0% to 22.0%) |
| noise_sensitive (few) | 10 | 80.0% (49.0% to 100.0%) | 9 | 88.9% | 66.7% | 18 | 0.0% (0.0% to 18.4%) |
| weak_wifi (few) | 10 | 80.0% (49.0% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 80.0% (49.0% to 100.0%) | 14 | 7.1% (0.0% to 31.5%) |
| big_head (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 4 | 0.0% |
| no_caffeine (few) | 6 | 83.3% | 5 | 60.0% | 80.0% | 8 | 0.0% |
| narrow_stairs (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 12 | 25.0% (0.0% to 54.5%) |
| old_tv (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 13 | 0.0% (0.0% to 22.8%) |
| latex_allergy (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 4 | 25.0% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 12 | 16.7% (0.0% to 44.8%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 11 | 0.0% (0.0% to 25.9%) |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 12,082 | 231 | 0.939 (0.922 to 0.954) | 57.6% (50.0% to 64.4%) | 1.1% (0.9% to 1.3%) |
| twins | 2,212 | 1,106 | 0.928 (0.918 to 0.939) | 72.7% (70.0% to 75.2%) | 3.0% (2.1% to 4.2%) |

### What the photos add

Everyday orders with a photo in view, 4,900: ranking score 0.766 (0.752 to 0.781) with photos, 0.777 (0.762 to 0.791) without, difference -0.010 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 840 | 87.5% (85.1% to 89.6%) | 87.4% (85.0% to 89.5%) | +0.1 (-0.6 to +0.8) |
| told by photo only | 224 | 76.8% (70.8% to 82.1%) | 57.6% (50.9% to 64.3%) | +19.2 (+13.4 to +25.0) |
| told in words and by photo | 42 | 95.2% (84.2% to 100.0%) | 95.2% (84.2% to 100.0%) | +0.0 (-9.9 to +9.9) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 315 | 230 | +0.03 (-0.06 to +0.11) | -0.02 (-0.09 to +0.06) | -0.06 (-0.13 to +0.02) |
| twins, over or somebody else's, against all others | 315 | 791 | -0.07 (-0.15 to +0.01) | -0.08 (-0.14 to -0.02) | -0.12 (-0.18 to -0.06) |
| twins, over | 154 | 230 | -0.01 (-0.12 to +0.09) | +0.01 (-0.07 to +0.09) | -0.06 (-0.15 to +0.02) |
| twins, somebody else's | 161 | 230 | +0.06 (-0.04 to +0.17) | -0.04 (-0.12 to +0.05) | -0.05 (-0.13 to +0.04) |
| twins, no problem with this product | 561 | 230 | +0.13 (+0.04 to +0.21) | +0.09 (+0.01 to +0.16) | +0.08 (+0.01 to +0.16) |
| everyday, any | 987 | 10554 | +0.09 (+0.04 to +0.14) | +0.03 (-0.01 to +0.07) | +0.04 (-0.00 to +0.07) |
| everyday, over | 43 | 10554 | +0.07 (-0.12 to +0.27) | +0.17 (+0.04 to +0.30) | +0.14 (+0.02 to +0.25) |
| everyday, no problem with this product | 948 | 10554 | +0.09 (+0.04 to +0.14) | +0.03 (-0.01 to +0.07) | +0.03 (-0.01 to +0.07) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 14,942 | 0 | 0 | 103,818,608 | 5,302 | 41,527 | 0.63 |
| test | tables | 14,944 | 0 | 0 | 62,145,374 | 3,306 | 25,240 | 0.48 |
| test | no_photos | 5,769 | 0 | 0 | 52,521,580 | 7,828 | 39,887 | 0.58 |
| past | messy | 7,668 | 0 | 0 | 32,536,143 | 3,194 | 29,529 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KQ8AB7443BE | Indoor Herb Garden Kit with Grow Light | 24% | 21% | 46% | 24% | 46% | yes |
| Twins: told by photo only | K7JXSFW47J7 | Slip-On Kitchen Clogs, Non-Slip Sole | 24% | 23% | 30% | 25% | 54% | no |
| Twins: told something that is no problem with this product | KCXCGQXJH9B | Fleece Pullover Hoodie | 23% | 22% | 19% | 21% | 9% | no |
| Twins: told only old news or somebody else's problem | KVZ8CN753S6 | Upholstered Platform Bed Frame, Queen | 12% | 11% | 15% | 11% | 7% | no |
| Twins: told nothing on the subject | KE44JMT7S8A | Kettle Charcoal Grill, 22 in | 16% | 15% | 15% | 15% | 13% | no |
| Everyday: runs into something told in words | K4M6RG9JAT5 | Men's Shawl Collar Tuxedo Jacket | 44% | 42% | 42% | 42% | 82% | no |
| Everyday: runs into something a photo showed | KBSWX529BQV | Women's Fine Merino Turtleneck | 17% | 20% | 40% | 20% | 18% | no |
| Everyday: runs into something never told | KC7C87XFEKJ | Multi-Styler with 5 Attachments | 17% | 17% | 25% | 16% | 37% | yes |
| Everyday: a false lead | K5W7FSE6XD8 | Women's Tall Long Sleeve Tee | 24% | 19% | 13% | 17% | 10% | no |
| Everyday: runs into nothing and came back | KERW9944KVM | Plastic Food Container Set, 40 Pieces | 17% | 21% | 20% | 20% | 14% | yes |
| Everyday: runs into nothing and was kept | KFEV9CY2VNB | Chef's Knife, 8 in, High-Carbon Steel | 6% | 6% | 11% | 6% | 7% | no |
| All test orders: the customer told a fact while being denied a return | KART745TNSY | Petite Wrap Dress, 3/4 Sleeve | 27% | 28% | 28% | 27% | 10% | no |
