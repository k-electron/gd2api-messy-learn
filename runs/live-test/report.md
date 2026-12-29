# Report: live-test

> **PROVISIONAL: 3,319 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 1,709 of 9,410 past orders.**

Made 2026-12-29 14:42 UTC from 3,319 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.094 to -0.069), n = 2,844 of 1,886 customers<br>What M1 can show is limited: 55 of these orders (1.9% (1.4% to 2.5%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.009 to 0.020) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.080 (-0.093 to -0.067), n = 2,844 of 1,886 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.001), n = 2,844 of 1,886 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.006 to +0.005). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.027 (-0.036 to -0.018), n = 2,844 of 1,886 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.5% (79.8% to 90.2%), n = 193<br>Google minus GBM, hard twins: right twins +7.8 (+1.0 to +14.5) points, n = 193<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 57.5%).<br>Hard pairs whose other customer told of something harmless here, 119: Google 82.3% (74.5% to 89.1%), GBM 76.5% (68.1% to 84.0%).<br>Hard pairs whose other customer told of something over, and said so, 40: Google 95.0% (83.5% to 100.0%), GBM 80.0% (65.2% to 92.5%).<br>Of these, an agent answered that it does not stand in the way (few), 24: Google 91.7% (74.2% to 100.0%), GBM 70.8% (50.8% to 87.5%).<br>Of these, an agent did not answer that it does not stand in the way (few), 16: Google 100.0% (80.6% to 100.0%), GBM 93.8% (71.7% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 34: Google 85.3% (69.9% to 97.1%), GBM 79.4% (63.2% to 91.2%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (2.9 to 4.0) points, n = 2,844 of 1,886 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+2.9 to +4.0) points, n = 2,844 of 1,886 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 71.0% (53.4% to 87.1%), n = 31<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 58.1% (40.8% to 74.2%), n = 31<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +12.9 (-1.8 to +29.0) points, n = 31<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 31 pairs: 71.0% (53.4% to 87.1%) with photos, 58.1% (40.8% to 74.2%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 18 pairs (few) remain without the 13 in which a customer's words describe another view than the picture: 72.2% (49.1% to 88.9%) with photos, 61.1% (38.6% to 83.3%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 36 hard pairs told by photo only: 75.0% (58.9% to 88.9%) with photos, 63.9% (47.2% to 77.8%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 56.9% (40.9% to 71.7%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.116 (-0.299 to 0.067), n = 44 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.002 to +0.004), n = 2,844 of 1,886 customers<br>The gain is too small to matter. |

## Everyday orders: 2,844, of 1,886 customers

Orders of one customer are alike, so they tell as much as 2,374 independent orders would about the true odds, and as 2,844 about what came back.

13.8% (12.5% to 15.1%) came back. Saying that of every order would give a log loss of 0.402 (0.378 to 0.425).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.835 (0.822 to 0.849) | 0.751 (0.726 to 0.776) | 0.352 (0.331 to 0.375) | 0.4 (0.3 to 0.9) | +0.3 (-0.1 to +0.8) |
| GBM | 0.844 (0.831 to 0.857) | 0.751 (0.726 to 0.777) | 0.352 (0.330 to 0.374) | 0.3 (0.3 to 0.9) | +0.2 (-0.3 to +0.6) |
| Google | 0.763 (0.746 to 0.781) | 0.728 (0.702 to 0.754) | 0.372 (0.350 to 0.393) | 3.4 (2.9 to 4.0) | +3.4 (+2.9 to +4.0) |
| GBM + Google | 0.844 (0.831 to 0.856) | 0.751 (0.725 to 0.777) | 0.353 (0.330 to 0.376) | 1.1 (0.7 to 1.6) | -0.8 (-1.2 to -0.3) |
| GBM, same formula without Google | 0.844 (0.831 to 0.857) | 0.751 (0.726 to 0.777) | 0.353 (0.331 to 0.376) | 1.2 (0.8 to 1.7) | -0.8 (-1.3 to -0.4) |
| GBM, tables only | 0.843 (0.830 to 0.856) | 0.748 (0.723 to 0.773) | 0.353 (0.332 to 0.376) | 0.6 (0.4 to 1.1) | +0.3 (-0.2 to +0.7) |
| GBM told the facts by hand | 0.847 (0.834 to 0.860) | 0.754 (0.729 to 0.779) | 0.350 (0.328 to 0.372) | 0.5 (0.3 to 0.9) | +0.2 (-0.3 to +0.6) |
| Google, tables only | 0.790 (0.774 to 0.806) | 0.737 (0.711 to 0.763) | 0.360 (0.339 to 0.383) | 1.2 (0.9 to 1.8) | +1.1 (+0.6 to +1.6) |
| Average of GBM and Google | 0.820 (0.805 to 0.834) | 0.744 (0.719 to 0.770) | 0.356 (0.336 to 0.378) | 1.8 (1.4 to 2.3) | +1.8 (+1.4 to +2.3) |
| The product's past return rate | 0.777 (0.760 to 0.794) | 0.730 (0.702 to 0.756) | 0.361 (0.339 to 0.384) | 0.2 (0.2 to 0.8) | +0.2 (-0.4 to +0.7) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.786 to 0.834) | 0.312 (0.290 to 0.334) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.013 to -0.005) | -0.001 (-0.006 to +0.004) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.072 (+0.059 to +0.085) | +0.022 (+0.008 to +0.036) | -0.019 (-0.027 to -0.011) |
| Regression minus GBM + Google | -0.009 (-0.013 to -0.004) | -0.001 (-0.006 to +0.005) | -0.000 (-0.003 to +0.003) |
| GBM minus Google | +0.081 (+0.069 to +0.094) | +0.023 (+0.010 to +0.036) | -0.020 (-0.028 to -0.013) |
| GBM minus GBM + Google | +0.001 (-0.001 to +0.002) | +0.000 (-0.002 to +0.002) | -0.001 (-0.003 to +0.001) |
| Google minus GBM + Google | -0.080 (-0.093 to -0.069) | -0.023 (-0.036 to -0.010) | +0.019 (+0.011 to +0.027) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.1% (13.9% to 16.5%) | 27.7% (26.1% to 29.4%) | 46.1% (44.3% to 48.1%) |
| GBM | 15.6% (14.4% to 17.0%) | 28.2% (26.5% to 29.9%) | 47.4% (45.5% to 49.1%) |
| Google | 13.6% (12.4% to 15.1%) | 25.6% (23.9% to 27.4%) | 43.8% (41.8% to 45.5%) |
| GBM + Google | 16.0% (14.7% to 17.3%) | 28.5% (26.7% to 30.1%) | 47.5% (45.7% to 49.3%) |
| GBM, same formula without Google | 15.6% (14.4% to 17.0%) | 28.2% (26.5% to 29.9%) | 47.4% (45.5% to 49.1%) |
| GBM, tables only | 15.3% (13.9% to 16.5%) | 27.4% (25.8% to 29.0%) | 46.7% (45.0% to 48.7%) |
| GBM told the facts by hand | 16.7% (15.2% to 18.0%) | 28.3% (26.9% to 30.1%) | 47.5% (45.7% to 49.4%) |
| Google, tables only | 14.8% (13.3% to 16.0%) | 26.0% (24.4% to 27.8%) | 44.2% (42.3% to 46.1%) |
| Average of GBM and Google | 14.9% (13.6% to 16.2%) | 26.6% (25.2% to 28.4%) | 46.3% (44.6% to 48.2%) |
| The product's past return rate | 13.0% (11.6% to 14.6%) | 24.0% (22.1% to 25.8%) | 43.0% (40.9% to 45.0%) |
| True odds (the ceiling) | 25.3% (24.4% to 26.1%) | 39.5% (38.2% to 40.7%) | 57.0% (55.8% to 58.2%) |

## Twin orders: 475, of 475 customers

27.2% (23.6% to 30.6%) came back. Saying that of every order would give a log loss of 0.585 (0.550 to 0.619).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.536 (0.476 to 0.589) | 0.604 (0.554 to 0.653) | 0.617 (0.554 to 0.679) | 8.3 (7.4 to 9.3) | -8.3 (-9.3 to -7.3) |
| GBM | 0.657 (0.608 to 0.702) | 0.641 (0.588 to 0.694) | 0.587 (0.530 to 0.645) | 6.9 (5.9 to 7.9) | -6.9 (-7.9 to -5.9) |
| Google | 0.619 (0.570 to 0.667) | 0.655 (0.602 to 0.709) | 0.636 (0.581 to 0.686) | 9.7 (8.2 to 11.7) | +9.2 (+7.1 to +11.1) |
| GBM + Google | 0.684 (0.636 to 0.726) | 0.650 (0.596 to 0.703) | 0.585 (0.528 to 0.643) | 7.8 (6.9 to 8.9) | -7.8 (-8.8 to -6.8) |
| GBM, same formula without Google | 0.657 (0.608 to 0.702) | 0.641 (0.588 to 0.694) | 0.595 (0.535 to 0.655) | 8.7 (7.7 to 9.6) | -8.7 (-9.6 to -7.7) |
| GBM, tables only | 0.542 (0.482 to 0.594) | 0.604 (0.554 to 0.653) | 0.619 (0.553 to 0.682) | 8.9 (7.9 to 9.9) | -8.9 (-9.8 to -7.9) |
| GBM told the facts by hand | 0.784 (0.747 to 0.815) | 0.691 (0.638 to 0.745) | 0.541 (0.496 to 0.589) | 1.7 (1.1 to 2.9) | -1.5 (-2.5 to -0.5) |
| Google, tables only | 0.538 (0.478 to 0.593) | 0.613 (0.562 to 0.666) | 0.609 (0.549 to 0.669) | 6.6 (5.8 to 7.9) | -6.6 (-7.7 to -5.5) |
| Average of GBM and Google | 0.675 (0.628 to 0.716) | 0.666 (0.612 to 0.720) | 0.557 (0.515 to 0.602) | 3.5 (2.7 to 4.9) | +1.2 (-0.2 to +2.5) |
| The product's past return rate | 0.486 (0.425 to 0.539) | 0.579 (0.531 to 0.629) | 0.629 (0.566 to 0.693) | 9.0 (8.0 to 10.1) | -9.0 (-10.1 to -8.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.787 (0.740 to 0.832) | 0.476 (0.431 to 0.523) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.120 (-0.149 to -0.095) | -0.037 (-0.061 to -0.016) | +0.030 (+0.018 to +0.043) |
| Regression minus Google | -0.083 (-0.149 to -0.021) | -0.051 (-0.113 to +0.005) | -0.019 (-0.086 to +0.052) |
| Regression minus GBM + Google | -0.147 (-0.179 to -0.119) | -0.046 (-0.074 to -0.021) | +0.032 (+0.020 to +0.046) |
| GBM minus Google | +0.038 (-0.017 to +0.089) | -0.015 (-0.070 to +0.036) | -0.049 (-0.109 to +0.015) |
| GBM minus GBM + Google | -0.027 (-0.035 to -0.019) | -0.009 (-0.016 to -0.003) | +0.002 (-0.002 to +0.007) |
| Google minus GBM + Google | -0.064 (-0.115 to -0.011) | +0.006 (-0.043 to +0.058) | +0.051 (-0.013 to +0.111) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.4% (8.7% to 11.2%) | 19.1% (16.4% to 21.2%) | 30.9% (28.6% to 34.0%) |
| GBM | 11.1% (9.6% to 12.1%) | 20.7% (18.5% to 22.7%) | 36.3% (33.3% to 38.9%) |
| Google | 7.2% (6.0% to 8.9%) | 16.4% (14.2% to 18.5%) | 29.7% (26.9% to 32.2%) |
| GBM + Google | 11.4% (10.0% to 12.7%) | 20.3% (18.7% to 22.6%) | 37.1% (34.4% to 39.5%) |
| GBM, same formula without Google | 11.1% (9.6% to 12.1%) | 20.7% (18.5% to 22.7%) | 36.3% (33.3% to 38.9%) |
| GBM, tables only | 9.7% (8.3% to 10.9%) | 18.8% (16.3% to 20.9%) | 31.6% (29.1% to 34.6%) |
| GBM told the facts by hand | 11.3% (10.1% to 12.8%) | 22.7% (20.8% to 24.4%) | 38.9% (36.7% to 41.4%) |
| Google, tables only | 8.9% (7.1% to 10.5%) | 17.9% (15.6% to 20.2%) | 33.1% (30.0% to 35.5%) |
| Average of GBM and Google | 11.8% (9.9% to 12.8%) | 19.0% (17.1% to 21.1%) | 32.8% (30.0% to 35.2%) |
| The product's past return rate | 9.2% (7.9% to 10.1%) | 16.4% (14.7% to 17.9%) | 30.4% (28.0% to 32.4%) |
| True odds (the ceiling) | 14.6% (13.7% to 15.3%) | 26.7% (25.4% to 28.0%) | 46.1% (44.4% to 47.8%) |

## Twins: 237 pairs, 193 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 193 | All pairs, 237 | The other customer told something that is no problem with this product, 119 | The other customer told only of something that is over, and said so, 40 | The other customer told only of somebody else's problem, 34 | The other customer told nothing on the subject, 44 |
|---|---|---|---|---|---|---|
| Regression | 57.5% (50.3% to 64.8%) | 54.9% (48.5% to 61.2%) | 57.1% (47.9% to 65.7%) | 62.5% (47.0% to 77.5%) | 52.9% (35.3% to 70.6%) | 43.2% (29.5% to 57.8%) |
| GBM | 77.7% (71.3% to 83.4%) | 73.0% (67.0% to 78.5%) | 76.5% (68.1% to 83.2%) | 80.0% (65.0% to 92.5%) | 79.4% (63.2% to 91.2%) | 52.3% (36.4% to 66.2%) |
| Google | 85.5% (79.8% to 90.2%) | 84.8% (79.7% to 89.5%) | 82.3% (74.5% to 89.9%) | 95.0% (83.5% to 100.0%) | 85.3% (69.9% to 97.1%) | 81.8% (68.0% to 93.2%) |
| GBM + Google | 83.4% (77.5% to 88.6%) | 80.6% (75.1% to 85.7%) | 81.5% (73.6% to 87.5%) | 85.0% (70.9% to 95.0%) | 88.2% (73.4% to 97.1%) | 68.2% (53.4% to 81.8%) |
| GBM, same formula without Google | 77.7% (71.3% to 83.4%) | 73.0% (67.0% to 78.5%) | 76.5% (68.1% to 83.2%) | 80.0% (65.0% to 92.5%) | 79.4% (63.2% to 91.2%) | 52.3% (36.4% to 66.2%) |
| GBM, tables only | 59.1% (52.0% to 66.3%) | 54.9% (48.5% to 61.2%) | 57.1% (47.9% to 65.7%) | 62.5% (47.0% to 77.5%) | 61.8% (44.1% to 76.5%) | 36.4% (22.7% to 51.1%) |
| GBM told the facts by hand | 93.3% (88.8% to 96.4%) | 92.0% (87.8% to 95.4%) | 98.3% (94.1% to 100.0%) | 75.0% (59.8% to 87.5%) | 97.1% (85.1% to 100.0%) | 86.4% (73.3% to 95.5%) |
| Google, tables only | 60.1% (53.1% to 66.8%) | 54.9% (48.5% to 61.1%) | 55.5% (46.2% to 64.1%) | 72.5% (57.2% to 85.0%) | 61.8% (45.0% to 76.5%) | 31.8% (18.2% to 46.6%) |
| Average of GBM and Google | 87.1% (81.6% to 91.7%) | 85.2% (80.2% to 89.5%) | 84.0% (76.4% to 90.8%) | 92.5% (80.1% to 100.0%) | 91.2% (77.0% to 100.0%) | 77.3% (63.0% to 88.6%) |
| The product's past return rate | 50.0% (43.0% to 57.0%) | 50.0% (43.7% to 56.3%) | 50.0% (41.2% to 58.8%) | 50.0% (35.2% to 64.8%) | 50.0% (34.1% to 65.9%) | 50.0% (35.8% to 64.2%) |
| True odds (the ceiling) | 97.4% (94.1% to 99.5%) | 97.5% (94.6% to 99.2%) | 97.5% (92.8% to 100.0%) | 100.0% (91.2% to 100.0%) | 94.1% (80.9% to 100.0%) | 97.7% (88.2% to 100.0%) |
| Google, no photos | 83.4% (77.5% to 88.6%) | 80.6% (75.1% to 85.7%) | 79.0% (70.8% to 86.6%) | 95.0% (83.5% to 100.0%) | 85.3% (69.9% to 97.1%) | 68.2% (53.4% to 81.8%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.3% (43.3% to 57.2%) | 50.4% (44.1% to 56.7%) |
| More returns refused | 49.7% (42.8% to 56.7%) | 49.8% (43.5% to 56.1%) |
| More text by the customer, clearly above 50% | 57.5% (50.3% to 64.8%) | 56.3% (50.0% to 62.7%) |
| More conversations | 53.1% (46.1% to 60.0%) | 51.9% (45.6% to 58.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 55 | 0.72 (0.51 to 0.85) | 0.78 (0.59 to 0.88) | 0.35 (0.08 to 0.60) | 0.78 (0.60 to 0.88) |
| Runs into something told in words only | 49 | 0.71 (0.48 to 0.85) | 0.76 (0.55 to 0.88) | 0.30 (-0.01 to 0.56) | 0.76 (0.54 to 0.88) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 5 | 0.70 | 0.90 | 0.70 | 0.90 |
| Runs into something never told | 69 | 0.70 (0.55 to 0.82) | 0.70 (0.54 to 0.82) | 0.69 (0.53 to 0.80) | 0.72 (0.56 to 0.83) |
| Runs into nothing | 2,720 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 250 | 0.88 (0.84 to 0.92) | 0.87 (0.82 to 0.91) | 0.74 (0.66 to 0.81) | 0.87 (0.82 to 0.91) |
| Last contact by email | 1,017 | 0.83 (0.81 to 0.86) | 0.85 (0.82 to 0.87) | 0.77 (0.74 to 0.80) | 0.85 (0.82 to 0.87) |
| Last contact by chat | 687 | 0.81 (0.77 to 0.84) | 0.81 (0.78 to 0.84) | 0.74 (0.70 to 0.78) | 0.81 (0.78 to 0.84) |
| Last contact by phone | 1,140 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.74 to 0.80) | 0.86 (0.84 to 0.88) |
| 1 conversation | 467 | 0.78 (0.74 to 0.82) | 0.80 (0.76 to 0.83) | 0.75 (0.71 to 0.79) | 0.80 (0.76 to 0.83) |
| 2 or 3 conversations | 775 | 0.84 (0.81 to 0.86) | 0.84 (0.81 to 0.86) | 0.78 (0.74 to 0.81) | 0.84 (0.81 to 0.86) |
| 4 to 7 conversations | 812 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.86) | 0.75 (0.71 to 0.78) | 0.84 (0.82 to 0.86) |
| 8 or more conversations | 790 | 0.87 (0.85 to 0.89) | 0.88 (0.86 to 0.90) | 0.78 (0.75 to 0.81) | 0.88 (0.86 to 0.90) |
| Was denied a return before | 547 | 0.84 (0.80 to 0.87) | 0.84 (0.80 to 0.87) | 0.73 (0.68 to 0.78) | 0.84 (0.80 to 0.87) |
| Told the shop a fact while being denied a return (few) | 6 | 0.60 | 0.89 | 0.77 | 0.89 |
| Never denied a return | 2,297 | 0.83 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.83 to 0.86) |
| Had an approved return that was never sent | 591 | 0.83 (0.79 to 0.86) | 0.84 (0.81 to 0.87) | 0.77 (0.73 to 0.80) | 0.85 (0.81 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 4 | 0.40 | 0.40 | 0.40 | 0.40 |
| No approved return left unsent | 2,253 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.74 to 0.79) | 0.84 (0.83 to 0.86) |
| Customer for less than a year | 358 | 0.76 (0.70 to 0.80) | 0.76 (0.71 to 0.80) | 0.68 (0.62 to 0.74) | 0.76 (0.70 to 0.80) |
| Customer for a year or more | 2,486 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| On sale for less than 3 months | 163 | 0.76 (0.68 to 0.82) | 0.78 (0.70 to 0.84) | 0.65 (0.54 to 0.73) | 0.78 (0.69 to 0.84) |
| On sale for 3 months or more | 2,681 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| No photo in any conversation | 1,747 | 0.83 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.85) |
| At least one photo | 1,097 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.74 to 0.79) | 0.86 (0.84 to 0.88) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 222 | 77.9% (72.0% to 83.0%) | 177 | 89.3% (83.8% to 93.8%) | 81.9% (75.6% to 87.6%) |
| told by photo only | 54 | 37.0% (24.1% to 50.4%) | 52 | 71.2% (57.7% to 82.7%) | 42.3% (28.8% to 55.8%) |
| told in words and by photo (few) | 13 | 61.5% (30.8% to 84.6%) | 8 | 75.0% | 75.0% |
| never told | 66 | 3.0% (0.0% to 10.4%) | 0 | - | - |
| told less than 3 months ago (few) | 19 | 68.4% (46.0% to 89.5%) | 6 | 100.0% | 66.7% |
| told 3 to 12 months ago | 64 | 75.0% (63.2% to 85.9%) | 52 | 92.3% (81.8% to 98.1%) | 65.4% (51.8% to 76.9%) |
| told 1 to 2 years ago | 60 | 66.7% (54.1% to 78.3%) | 48 | 79.2% (65.7% to 89.6%) | 87.5% (75.3% to 95.8%) |
| told more than 2 years ago | 146 | 68.5% (60.5% to 76.7%) | 131 | 83.2% (75.9% to 89.3%) | 71.0% (62.7% to 78.6%) |
| told by email | 111 | 65.8% (56.5% to 73.9%) | 92 | 82.6% (73.6% to 90.2%) | 67.4% (57.3% to 77.2%) |
| told by chat | 82 | 67.1% (56.3% to 77.1%) | 67 | 80.6% (69.6% to 89.5%) | 67.2% (55.2% to 77.6%) |
| told by phone | 96 | 76.0% (66.6% to 84.4%) | 78 | 91.0% (82.6% to 96.2%) | 84.6% (75.0% to 92.3%) |
| told no fact while being denied a return | 277 | 69.3% (63.6% to 74.8%) | 225 | 85.8% (80.6% to 90.2%) | 72.0% (65.8% to 77.5%) |
| told a fact while being denied a return (few) | 12 | 75.0% (46.8% to 91.9%) | 12 | 66.7% (39.1% to 91.7%) | 91.7% (64.6% to 100.0%) |
| told no fact about a return approved but never sent | 286 | 69.6% (64.0% to 74.8%) | 236 | 84.8% (79.6% to 89.4%) | 72.9% (66.9% to 78.4%) |
| told a fact about a return approved but never sent (few) | 3 | 66.7% | 1 | 100.0% | 100.0% |
| 1 conversation | 48 | 70.8% (56.2% to 83.3%) | 42 | 85.7% (72.2% to 95.2%) | 76.2% (61.5% to 88.1%) |
| 2 or 3 conversations | 92 | 72.8% (63.0% to 82.6%) | 81 | 82.7% (73.0% to 90.1%) | 70.4% (59.7% to 80.3%) |
| 4 to 7 conversations | 89 | 68.5% (58.3% to 78.6%) | 74 | 85.1% (75.3% to 93.2%) | 82.4% (72.2% to 90.5%) |
| 8 or more conversations | 60 | 65.0% (52.2% to 76.7%) | 40 | 87.5% (73.9% to 97.5%) | 57.5% (42.2% to 72.5%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 24 | 54.2% (33.3% to 75.0%) | 18 | 77.8% (54.8% to 94.4%) | 66.7% (43.8% to 88.9%) | 13 | 0.0% (0.0% to 22.8%) |
| orders_to_compare (few) | 20 | 5.0% (0.0% to 23.6%) | 12 | 83.3% (55.2% to 100.0%) | 83.3% (55.2% to 100.0%) | 48 | 2.1% (0.0% to 10.9%) |
| iphone_home (few) | 18 | 88.9% (67.2% to 100.0%) | 16 | 100.0% (80.6% to 100.0%) | 93.8% (71.7% to 100.0%) | 26 | 0.0% (0.0% to 12.9%) |
| petite (few) | 18 | 38.9% (16.7% to 61.4%) | 14 | 78.6% (52.4% to 100.0%) | 64.3% (35.7% to 85.7%) | 24 | 8.3% (0.0% to 25.9%) |
| hates_assembly (few) | 15 | 46.7% (20.0% to 73.3%) | 14 | 71.4% (42.9% to 92.9%) | 57.1% (28.6% to 78.6%) | 3 | 0.0% |
| wide_feet (few) | 14 | 100.0% (78.5% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 80.0% (49.0% to 100.0%) | 12 | 8.3% (0.0% to 35.6%) |
| no_apps (few) | 12 | 100.0% (75.8% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 91.7% (64.6% to 100.0%) | 6 | 0.0% |
| wool_itch (few) | 12 | 100.0% (75.8% to 100.0%) | 9 | 88.9% | 66.7% | 21 | 0.0% (0.0% to 15.5%) |
| android_home (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 100.0% (72.2% to 100.0%) | 18 | 0.0% (0.0% to 17.6%) |
| vegan (few) | 11 | 100.0% (74.1% to 100.0%) | 7 | 100.0% | 100.0% | 17 | 17.6% (0.0% to 41.0%) |
| hates_synthetics (few) | 9 | 66.7% | 6 | 83.3% | 83.3% | 38 | 5.3% (0.0% to 17.4%) |
| helps_parent (few) | 9 | 11.1% | 7 | 57.1% | 28.6% | 17 | 0.0% (0.0% to 19.4%) |
| low_sugar (few) | 8 | 75.0% | 5 | 100.0% | 60.0% | 8 | 0.0% |
| sleeps_hot (few) | 8 | 100.0% | 7 | 100.0% | 100.0% | 3 | 33.3% |
| tiny_counter (few) | 8 | 87.5% | 8 | 87.5% | 62.5% | 13 | 0.0% (0.0% to 22.8%) |
| between_sizes (few) | 7 | 71.4% | 5 | 80.0% | 60.0% | 26 | 15.4% (3.7% to 33.5%) |
| nickel_allergy (few) | 7 | 100.0% | 6 | 83.3% | 50.0% | 5 | 0.0% |
| induction_hob (few) | 6 | 100.0% | 6 | 100.0% | 66.7% | 7 | 0.0% |
| no_plastic_food (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| one_event (few) | 6 | 0.0% | 5 | 80.0% | 60.0% | 10 | 0.0% |
| small_hands (few) | 6 | 66.7% | 6 | 66.7% | 66.7% | 3 | 0.0% |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 5 | 0.0% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 8 | 0.0% |
| no_outdoor_space (few) | 5 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| partner_vetoes (few) | 5 | 80.0% | 4 | 100.0% | 50.0% | 17 | 0.0% (0.0% to 20.4%) |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 7 | 0.0% |
| gluten_free (few) | 4 | 100.0% | 3 | 100.0% | 66.7% | 6 | 0.0% |
| no_drilling (few) | 4 | 100.0% | 4 | 100.0% | 50.0% | 8 | 0.0% |
| fragrance_sensitive (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 9 | 0.0% |
| heavy_chewer (few) | 3 | 66.7% | 3 | 100.0% | 33.3% | 6 | 16.7% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 6 | 0.0% |
| old_wiring (few) | 3 | 0.0% | 3 | 66.7% | 33.3% | 2 | 0.0% |
| small_apartment (few) | 3 | 66.7% | 3 | 100.0% | 100.0% | 7 | 14.3% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 3 | 33.3% |
| picky_cat (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 7 | 14.3% |
| weak_wifi (few) | 2 | 100.0% | 2 | 50.0% | 100.0% | 0 | - |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 10 | 0.0% (0.0% to 27.8%) |
| no_caffeine (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 4 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 4 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 2,721 | 51 | 0.957 (0.926 to 0.981) | 62.7% (48.9% to 75.0%) | 1.1% (0.7% to 1.5%) |
| twins | 475 | 238 | 0.917 (0.889 to 0.940) | 71.0% (65.0% to 76.5%) | 2.9% (1.3% to 6.0%) |

### What the photos add

Everyday orders with a photo in view, 1,097: ranking score 0.767 (0.737 to 0.794) with photos, 0.780 (0.751 to 0.805) without, difference -0.013 (-0.022 to -0.005).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 177 | 89.3% (83.8% to 93.8%) | 89.3% (83.8% to 93.8%) | +0.0 (-1.7 to +1.7) |
| told by photo only | 52 | 71.2% (57.7% to 82.7%) | 51.9% (38.5% to 65.4%) | +19.2 (+7.1 to +30.8) |
| told in words and by photo (few) | 8 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 74 | 44 | -0.12 (-0.30 to +0.07) | -0.02 (-0.17 to +0.13) | -0.07 (-0.21 to +0.07) |
| twins, over or somebody else's, against all others | 74 | 163 | -0.24 (-0.39 to -0.08) | -0.08 (-0.20 to +0.04) | -0.13 (-0.25 to -0.01) |
| twins, over | 40 | 44 | -0.16 (-0.38 to +0.05) | +0.02 (-0.15 to +0.17) | -0.08 (-0.23 to +0.06) |
| twins, somebody else's | 34 | 44 | -0.07 (-0.30 to +0.16) | -0.05 (-0.24 to +0.15) | -0.06 (-0.25 to +0.14) |
| twins, no problem with this product | 119 | 44 | +0.14 (-0.04 to +0.33) | +0.07 (-0.08 to +0.22) | +0.06 (-0.09 to +0.22) |
| everyday, any | 231 | 2373 | +0.11 (+0.01 to +0.21) | +0.03 (-0.05 to +0.10) | +0.02 (-0.06 to +0.10) |
| everyday, over | 6 | 2373 | -0.17 (-1.01 to +0.53) | +0.07 (-0.39 to +0.50) | -0.07 (-0.51 to +0.34) |
| everyday, no problem with this product | 226 | 2373 | +0.12 (+0.02 to +0.23) | +0.02 (-0.05 to +0.10) | +0.02 (-0.05 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 3,322 | 0 | 0 | 23,148,868 | 5,322 | 41,484 | 0.64 |
| test | tables | 3,321 | 0 | 0 | 13,882,546 | 3,273 | 24,889 | 0.48 |
| test | no_photos | 1,282 | 0 | 0 | 11,640,341 | 7,766 | 39,844 | 0.58 |
| past | messy | 1,709 | 0 | 0 | 7,345,830 | 3,177 | 27,240 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K4DC59VPDSV | Women's Wide-Leg Trousers, Pressed Crease | 24% | 27% | 52% | 29% | 66% | yes |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 28% | 71% | yes |
| Twins: told something that is no problem with this product | KZ75P7SPM5T | Women's Narrow-Width Lace-Up Oxfords | 31% | 27% | 22% | 25% | 10% | no |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 16% | 26% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 17% | 7% | no |
| Everyday: runs into something told in words | KPP2RFW93J5 | Expedition Down Parka, 800 Fill | 21% | 27% | 43% | 26% | 46% | no |
| Everyday: runs into something a photo showed | KCJYYG6G93F | Plastic Food Container Set, 40 Pieces | 10% | 14% | 15% | 15% | 23% | no |
| Everyday: runs into something never told | KY8STPGFBB4 | Women's V-Neck Pullover Sweater | 27% | 25% | 30% | 21% | 44% | yes |
| Everyday: a false lead | KEN9X63HSN3 | Rice Cooker, 6 Cup | 9% | 10% | 12% | 10% | 6% | no |
| Everyday: runs into nothing and came back | K228Z9WGR6P | Double-Six Domino Set in Tin | 13% | 14% | 19% | 13% | 20% | yes |
| Everyday: runs into nothing and was kept | KFHQX79PF5E | Down Sleeping Bag, 20 °F | 9% | 10% | 11% | 10% | 13% | no |
| All test orders: the customer told a fact while being denied a return | KDF22MQZGE9 | Women's Crewneck T-Shirt, 2-Pack | 18% | 25% | 18% | 24% | 32% | no |
