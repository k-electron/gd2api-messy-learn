# Report: live-test

> **PROVISIONAL: 6,420 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 3,258 of 9,410 past orders.**

Made 2026-12-30 13:13 UTC from 6,420 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.090 to -0.071), n = 5,460 of 2,832 customers<br>What M1 can show is limited: 107 of these orders (2.0% (1.6% to 2.4%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.010 to 0.018) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.080 (-0.090 to -0.070), n = 5,460 of 2,832 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.003 to +0.000), n = 5,460 of 2,832 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.011 to +0.009). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.031 to -0.018), n = 5,460 of 2,832 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.3% (83.6% to 90.7%), n = 386<br>Google minus GBM, hard twins: right twins +9.3 (+4.5 to +14.1) points, n = 386<br>Hard pairs whose other customer told of something harmless here, 251: Google 84.5% (79.5% to 88.8%), GBM 76.5% (70.9% to 81.7%).<br>Hard pairs whose other customer told of something over, and said so, 70: Google 97.1% (90.2% to 100.0%), GBM 81.4% (70.8% to 90.0%).<br>Of these, an agent answered that it does not stand in the way, 40: Google 95.0% (83.5% to 100.0%), GBM 75.0% (59.8% to 87.5%).<br>Of these, an agent did not answer that it does not stand in the way, 30: Google 100.0% (88.6% to 100.0%), GBM 90.0% (74.4% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 65: Google 87.7% (77.5% to 95.4%), GBM 80.0% (68.7% to 89.2%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.0 to 3.8) points, n = 5,460 of 2,832 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.0 to +3.8) points, n = 5,460 of 2,832 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | cannot be asked yet |  |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.042 (-0.178 to 0.106), n = 94 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.002 to +0.003), n = 5,460 of 2,832 customers<br>The gain is too small to matter. |

## Everyday orders: 5,460, of 2,832 customers

Orders of one customer are alike, so they tell as much as 3,987 independent orders would about the true odds, and as 5,103 about what came back.

14.1% (13.2% to 15.1%) came back. Saying that of every order would give a log loss of 0.407 (0.391 to 0.425).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.825 (0.814 to 0.835) | 0.746 (0.728 to 0.764) | 0.358 (0.343 to 0.375) | 0.4 (0.2 to 0.7) | +0.3 (-0.1 to +0.6) |
| GBM | 0.835 (0.824 to 0.845) | 0.751 (0.733 to 0.769) | 0.356 (0.341 to 0.373) | 0.4 (0.2 to 0.7) | +0.2 (-0.2 to +0.5) |
| Google | 0.754 (0.740 to 0.767) | 0.724 (0.704 to 0.743) | 0.377 (0.361 to 0.392) | 3.4 (3.0 to 3.8) | +3.4 (+3.0 to +3.8) |
| GBM + Google | 0.833 (0.823 to 0.844) | 0.751 (0.733 to 0.769) | 0.357 (0.341 to 0.374) | 1.1 (0.8 to 1.4) | -0.6 (-1.0 to -0.3) |
| GBM, same formula without Google | 0.835 (0.824 to 0.845) | 0.751 (0.733 to 0.769) | 0.357 (0.342 to 0.374) | 1.1 (0.8 to 1.4) | -0.9 (-1.2 to -0.5) |
| GBM, tables only | 0.834 (0.823 to 0.844) | 0.748 (0.730 to 0.766) | 0.358 (0.343 to 0.374) | 0.4 (0.3 to 0.7) | +0.3 (-0.1 to +0.6) |
| GBM told the facts by hand | 0.837 (0.826 to 0.847) | 0.755 (0.737 to 0.773) | 0.354 (0.339 to 0.370) | 0.4 (0.3 to 0.7) | +0.2 (-0.2 to +0.5) |
| Google, tables only | 0.778 (0.766 to 0.791) | 0.728 (0.708 to 0.747) | 0.368 (0.352 to 0.384) | 1.2 (0.9 to 1.6) | +1.1 (+0.7 to +1.4) |
| Average of GBM and Google | 0.810 (0.798 to 0.822) | 0.742 (0.723 to 0.761) | 0.361 (0.346 to 0.377) | 1.8 (1.4 to 2.1) | +1.8 (+1.4 to +2.1) |
| The product's past return rate | 0.763 (0.749 to 0.776) | 0.723 (0.705 to 0.742) | 0.369 (0.353 to 0.385) | 0.2 (0.2 to 0.6) | +0.1 (-0.3 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.811 (0.795 to 0.828) | 0.318 (0.302 to 0.334) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.010 (-0.013 to -0.007) | -0.005 (-0.009 to -0.001) | +0.002 (+0.000 to +0.004) |
| Regression minus Google | +0.071 (+0.061 to +0.081) | +0.022 (+0.013 to +0.032) | -0.018 (-0.024 to -0.013) |
| Regression minus GBM + Google | -0.009 (-0.013 to -0.005) | -0.005 (-0.009 to -0.001) | +0.001 (-0.001 to +0.003) |
| GBM minus Google | +0.081 (+0.071 to +0.090) | +0.027 (+0.018 to +0.036) | -0.020 (-0.025 to -0.015) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.003) | -0.000 (-0.002 to +0.001) | -0.001 (-0.002 to +0.000) |
| Google minus GBM + Google | -0.080 (-0.089 to -0.070) | -0.027 (-0.036 to -0.018) | +0.019 (+0.014 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.5% (14.6% to 16.4%) | 27.8% (26.7% to 28.9%) | 46.2% (44.8% to 47.5%) |
| GBM | 16.0% (15.1% to 17.0%) | 28.4% (27.2% to 29.6%) | 47.1% (45.7% to 48.4%) |
| Google | 14.2% (13.2% to 15.1%) | 26.1% (24.8% to 27.4%) | 43.6% (42.1% to 45.0%) |
| GBM + Google | 16.0% (15.0% to 17.0%) | 28.6% (27.3% to 29.7%) | 47.1% (45.8% to 48.5%) |
| GBM, same formula without Google | 16.0% (15.1% to 17.0%) | 28.4% (27.2% to 29.6%) | 47.1% (45.7% to 48.4%) |
| GBM, tables only | 15.9% (14.9% to 16.8%) | 28.0% (26.8% to 29.2%) | 46.7% (45.3% to 48.0%) |
| GBM told the facts by hand | 16.8% (15.7% to 17.6%) | 28.8% (27.6% to 29.9%) | 47.4% (46.0% to 48.6%) |
| Google, tables only | 15.2% (14.2% to 16.1%) | 26.2% (25.1% to 27.5%) | 44.5% (43.0% to 45.9%) |
| Average of GBM and Google | 16.0% (14.9% to 16.8%) | 27.2% (26.1% to 28.5%) | 46.1% (44.7% to 47.4%) |
| The product's past return rate | 13.1% (12.1% to 14.1%) | 23.7% (22.6% to 25.0%) | 42.6% (41.1% to 44.0%) |
| True odds (the ceiling) | 25.0% (24.3% to 25.6%) | 39.1% (38.2% to 40.0%) | 56.6% (55.7% to 57.5%) |

## Twin orders: 960, of 960 customers

26.5% (24.0% to 29.0%) came back. Saying that of every order would give a log loss of 0.578 (0.552 to 0.603).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.516 (0.473 to 0.555) | 0.622 (0.583 to 0.659) | 0.598 (0.551 to 0.642) | 8.6 (7.9 to 9.3) | -8.6 (-9.3 to -7.9) |
| GBM | 0.656 (0.623 to 0.689) | 0.665 (0.626 to 0.701) | 0.566 (0.523 to 0.607) | 7.0 (6.3 to 7.6) | -7.0 (-7.6 to -6.3) |
| Google | 0.632 (0.598 to 0.664) | 0.669 (0.632 to 0.707) | 0.614 (0.578 to 0.651) | 9.4 (8.4 to 10.8) | +9.1 (+7.7 to +10.6) |
| GBM + Google | 0.724 (0.695 to 0.751) | 0.690 (0.652 to 0.726) | 0.549 (0.510 to 0.587) | 6.4 (5.8 to 7.1) | -6.4 (-7.1 to -5.7) |
| GBM, same formula without Google | 0.656 (0.623 to 0.689) | 0.665 (0.626 to 0.701) | 0.574 (0.529 to 0.616) | 8.5 (7.8 to 9.2) | -8.5 (-9.2 to -7.8) |
| GBM, tables only | 0.520 (0.476 to 0.560) | 0.617 (0.579 to 0.655) | 0.602 (0.554 to 0.647) | 9.0 (8.4 to 9.7) | -9.0 (-9.7 to -8.3) |
| GBM told the facts by hand | 0.788 (0.765 to 0.810) | 0.714 (0.675 to 0.750) | 0.523 (0.489 to 0.556) | 1.7 (1.2 to 2.5) | -1.7 (-2.4 to -1.0) |
| Google, tables only | 0.514 (0.470 to 0.556) | 0.621 (0.582 to 0.659) | 0.596 (0.551 to 0.639) | 7.1 (6.4 to 8.0) | -6.6 (-7.4 to -5.8) |
| Average of GBM and Google | 0.684 (0.652 to 0.714) | 0.685 (0.644 to 0.722) | 0.539 (0.506 to 0.570) | 3.0 (2.4 to 4.0) | +1.1 (+0.2 to +2.1) |
| The product's past return rate | 0.474 (0.431 to 0.515) | 0.599 (0.562 to 0.636) | 0.608 (0.561 to 0.654) | 8.9 (8.2 to 9.6) | -8.9 (-9.6 to -8.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.783 (0.749 to 0.816) | 0.476 (0.443 to 0.509) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.140 (-0.161 to -0.120) | -0.043 (-0.059 to -0.026) | +0.033 (+0.023 to +0.042) |
| Regression minus Google | -0.115 (-0.161 to -0.069) | -0.048 (-0.089 to -0.007) | -0.016 (-0.061 to +0.033) |
| Regression minus GBM + Google | -0.208 (-0.233 to -0.184) | -0.068 (-0.089 to -0.047) | +0.049 (+0.037 to +0.061) |
| GBM minus Google | +0.025 (-0.013 to +0.064) | -0.005 (-0.041 to +0.029) | -0.049 (-0.090 to -0.004) |
| GBM minus GBM + Google | -0.068 (-0.076 to -0.059) | -0.025 (-0.033 to -0.018) | +0.016 (+0.012 to +0.021) |
| Google minus GBM + Google | -0.092 (-0.127 to -0.059) | -0.021 (-0.051 to +0.012) | +0.065 (+0.024 to +0.104) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.0% (8.0% to 10.4%) | 17.6% (16.0% to 19.2%) | 30.0% (28.1% to 31.9%) |
| GBM | 10.2% (9.2% to 11.3%) | 20.4% (19.0% to 21.7%) | 34.8% (32.8% to 36.6%) |
| Google | 7.8% (6.7% to 8.8%) | 16.8% (15.2% to 18.3%) | 31.0% (29.1% to 32.7%) |
| GBM + Google | 11.8% (10.6% to 12.6%) | 20.6% (19.5% to 22.2%) | 36.8% (34.9% to 38.4%) |
| GBM, same formula without Google | 10.2% (9.2% to 11.3%) | 20.4% (19.0% to 21.7%) | 34.8% (32.8% to 36.6%) |
| GBM, tables only | 9.4% (8.3% to 10.5%) | 17.4% (15.5% to 18.9%) | 30.2% (28.3% to 32.2%) |
| GBM told the facts by hand | 11.6% (10.6% to 12.5%) | 22.1% (20.9% to 23.5%) | 38.9% (37.3% to 40.6%) |
| Google, tables only | 8.6% (7.2% to 9.8%) | 17.1% (15.6% to 18.7%) | 31.4% (29.6% to 33.4%) |
| Average of GBM and Google | 11.5% (10.2% to 12.3%) | 19.5% (17.9% to 20.8%) | 33.7% (31.7% to 35.3%) |
| The product's past return rate | 8.6% (8.0% to 9.5%) | 16.2% (15.1% to 17.2%) | 29.5% (28.0% to 31.1%) |
| True odds (the ceiling) | 14.4% (13.9% to 15.0%) | 26.2% (25.4% to 27.2%) | 45.6% (44.4% to 46.8%) |

## Twins: 480 pairs, 386 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 386 | All pairs, 480 | The other customer told something that is no problem with this product, 251 | The other customer told only of something that is over, and said so, 70 | The other customer told only of somebody else's problem, 65 | The other customer told nothing on the subject, 94 |
|---|---|---|---|---|---|---|
| Regression | 51.8% (46.6% to 56.8%) | 49.0% (44.5% to 53.4%) | 51.8% (45.6% to 57.9%) | 54.3% (42.7% to 65.7%) | 49.2% (36.9% to 61.1%) | 37.2% (26.6% to 47.9%) |
| GBM | 78.0% (73.6% to 82.1%) | 72.5% (68.3% to 76.5%) | 76.5% (70.9% to 81.3%) | 81.4% (70.8% to 90.0%) | 80.0% (68.7% to 90.8%) | 50.0% (39.4% to 59.9%) |
| Google | 87.3% (83.6% to 90.7%) | 85.8% (82.4% to 89.0%) | 84.5% (79.5% to 88.8%) | 97.1% (90.2% to 100.0%) | 87.7% (77.5% to 95.4%) | 79.8% (70.6% to 87.2%) |
| GBM + Google | 86.3% (82.5% to 89.6%) | 84.0% (80.4% to 87.3%) | 84.5% (79.5% to 88.8%) | 88.6% (79.0% to 95.7%) | 90.8% (81.3% to 96.9%) | 74.5% (64.8% to 83.0%) |
| GBM, same formula without Google | 78.0% (73.6% to 82.1%) | 72.5% (68.3% to 76.5%) | 76.5% (70.9% to 81.3%) | 81.4% (70.8% to 90.0%) | 80.0% (68.7% to 90.8%) | 50.0% (39.4% to 59.9%) |
| GBM, tables only | 54.1% (49.2% to 59.1%) | 50.2% (45.8% to 54.7%) | 51.4% (45.2% to 57.5%) | 60.0% (48.3% to 72.9%) | 58.5% (46.2% to 69.6%) | 34.0% (24.4% to 44.1%) |
| GBM told the facts by hand | 94.3% (91.5% to 96.4%) | 93.5% (91.0% to 95.6%) | 98.0% (95.4% to 99.6%) | 77.1% (66.0% to 87.1%) | 98.5% (91.8% to 100.0%) | 90.4% (82.8% to 95.7%) |
| Google, tables only | 56.5% (51.5% to 61.4%) | 52.5% (48.0% to 56.9%) | 51.4% (45.2% to 57.5%) | 68.6% (57.0% to 78.6%) | 63.1% (50.8% to 75.4%) | 36.2% (26.6% to 46.2%) |
| Average of GBM and Google | 88.9% (85.3% to 92.0%) | 86.2% (82.9% to 89.2%) | 86.5% (81.7% to 90.8%) | 95.7% (88.1% to 100.0%) | 90.8% (81.3% to 96.9%) | 75.5% (66.0% to 84.0%) |
| The product's past return rate | 50.0% (45.0% to 55.0%) | 50.0% (45.5% to 54.5%) | 50.0% (43.9% to 56.1%) | 50.0% (38.6% to 61.4%) | 50.0% (38.2% to 61.8%) | 50.0% (40.1% to 59.9%) |
| True odds (the ceiling) | 97.4% (95.3% to 99.0%) | 97.7% (95.9% to 99.0%) | 98.0% (95.4% to 99.6%) | 98.6% (92.3% to 100.0%) | 93.8% (85.2% to 98.5%) | 98.9% (94.2% to 100.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (45.2% to 55.1%) | 50.2% (45.8% to 54.7%) |
| More returns refused | 49.9% (44.9% to 54.8%) | 50.0% (45.5% to 54.5%) |
| More text by the customer | 51.7% (46.7% to 56.6%) | 51.1% (46.7% to 55.7%) |
| More conversations | 51.0% (46.1% to 56.0%) | 49.8% (45.3% to 54.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 107 | 0.70 (0.55 to 0.80) | 0.72 (0.58 to 0.81) | 0.42 (0.23 to 0.59) | 0.73 (0.59 to 0.82) |
| Runs into something told in words only | 91 | 0.70 (0.55 to 0.81) | 0.71 (0.56 to 0.83) | 0.37 (0.17 to 0.57) | 0.71 (0.56 to 0.82) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 15 | 0.59 (0.04 to 0.89) | 0.65 (0.16 to 0.91) | 0.61 (0.11 to 0.92) | 0.71 (0.28 to 0.95) |
| Runs into something never told | 138 | 0.71 (0.59 to 0.79) | 0.72 (0.61 to 0.80) | 0.69 (0.58 to 0.78) | 0.72 (0.61 to 0.80) |
| Runs into nothing | 5,215 | 0.83 (0.82 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.73 to 0.76) | 0.83 (0.82 to 0.84) |
| False lead: told, but said to be over, or no problem here | 444 | 0.84 (0.80 to 0.88) | 0.84 (0.80 to 0.88) | 0.73 (0.68 to 0.79) | 0.84 (0.80 to 0.88) |
| Last contact by email | 1,940 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.85) |
| Last contact by chat | 1,345 | 0.81 (0.78 to 0.83) | 0.82 (0.79 to 0.84) | 0.74 (0.71 to 0.77) | 0.82 (0.79 to 0.84) |
| Last contact by phone | 2,175 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.74 to 0.79) | 0.85 (0.83 to 0.86) |
| 1 conversation | 937 | 0.78 (0.75 to 0.81) | 0.80 (0.77 to 0.82) | 0.75 (0.71 to 0.78) | 0.80 (0.76 to 0.82) |
| 2 or 3 conversations | 1,489 | 0.82 (0.80 to 0.84) | 0.82 (0.80 to 0.84) | 0.75 (0.72 to 0.78) | 0.82 (0.80 to 0.84) |
| 4 to 7 conversations | 1,543 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.78) | 0.83 (0.82 to 0.85) |
| 8 or more conversations | 1,491 | 0.86 (0.85 to 0.88) | 0.87 (0.85 to 0.89) | 0.77 (0.75 to 0.80) | 0.87 (0.85 to 0.89) |
| Was denied a return before | 1,084 | 0.84 (0.82 to 0.86) | 0.85 (0.82 to 0.87) | 0.74 (0.71 to 0.77) | 0.85 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 23 | 0.71 (0.34 to 0.88) | 0.78 (0.46 to 0.91) | 0.62 (0.19 to 0.86) | 0.78 (0.46 to 0.91) |
| Never denied a return | 4,376 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Had an approved return that was never sent | 1,138 | 0.83 (0.81 to 0.85) | 0.85 (0.82 to 0.87) | 0.77 (0.74 to 0.80) | 0.85 (0.82 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 9 | 0.62 | 0.63 | 0.85 | 0.63 |
| No approved return left unsent | 4,322 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 693 | 0.76 (0.72 to 0.79) | 0.76 (0.72 to 0.80) | 0.70 (0.65 to 0.74) | 0.76 (0.72 to 0.80) |
| Customer for a year or more | 4,767 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| On sale for less than 3 months | 330 | 0.71 (0.64 to 0.77) | 0.74 (0.69 to 0.80) | 0.61 (0.53 to 0.67) | 0.74 (0.68 to 0.79) |
| On sale for 3 months or more | 5,130 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 3,368 | 0.81 (0.80 to 0.83) | 0.82 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.82 (0.81 to 0.84) |
| At least one photo | 2,092 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.74 to 0.79) | 0.85 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 439 | 76.5% (72.3% to 80.4%) | 358 | 88.3% (84.5% to 91.3%) | 81.0% (76.6% to 84.9%) |
| told by photo only | 103 | 42.7% (33.6% to 52.4%) | 102 | 76.5% (67.4% to 84.3%) | 42.2% (32.4% to 51.8%) |
| told in words and by photo | 34 | 79.4% (63.1% to 91.7%) | 20 | 90.0% (69.9% to 100.0%) | 75.0% (53.1% to 90.0%) |
| never told | 133 | 3.0% (0.7% to 7.5%) | 0 | - | - |
| told less than 3 months ago | 46 | 67.4% (52.7% to 80.8%) | 22 | 100.0% (85.1% to 100.0%) | 81.8% (61.5% to 95.5%) |
| told 3 to 12 months ago | 130 | 74.6% (66.3% to 82.2%) | 109 | 88.1% (80.7% to 93.6%) | 68.8% (59.6% to 77.1%) |
| told 1 to 2 years ago | 131 | 70.2% (61.9% to 77.9%) | 112 | 84.8% (77.0% to 91.1%) | 79.5% (71.1% to 87.5%) |
| told more than 2 years ago | 269 | 69.5% (63.7% to 74.8%) | 237 | 84.0% (78.8% to 88.6%) | 70.0% (63.9% to 75.5%) |
| told by email | 232 | 69.0% (62.5% to 75.4%) | 204 | 83.8% (78.1% to 88.7%) | 68.1% (61.5% to 74.5%) |
| told by chat | 163 | 66.9% (59.2% to 74.7%) | 127 | 85.0% (77.8% to 91.3%) | 68.5% (60.0% to 77.2%) |
| told by phone | 181 | 76.2% (69.5% to 82.3%) | 149 | 89.3% (83.3% to 94.0%) | 81.9% (74.9% to 87.9%) |
| told no fact while being denied a return | 549 | 70.5% (66.5% to 74.6%) | 456 | 86.4% (83.0% to 89.5%) | 72.2% (67.9% to 76.3%) |
| told a fact while being denied a return (few) | 27 | 74.1% (55.3% to 88.9%) | 24 | 75.0% (54.2% to 91.7%) | 79.2% (59.5% to 91.7%) |
| told no fact about a return approved but never sent | 568 | 70.8% (66.8% to 74.6%) | 476 | 85.9% (82.5% to 88.9%) | 72.5% (68.3% to 76.5%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 95 | 69.5% (59.6% to 77.9%) | 83 | 86.8% (77.8% to 94.0%) | 74.7% (64.4% to 83.2%) |
| 2 or 3 conversations | 188 | 74.5% (67.5% to 80.8%) | 172 | 84.3% (78.1% to 89.5%) | 70.3% (63.1% to 76.7%) |
| 4 to 7 conversations | 175 | 70.3% (62.5% to 77.1%) | 144 | 86.8% (80.3% to 91.7%) | 79.9% (72.6% to 86.1%) |
| 8 or more conversations | 118 | 66.1% (57.0% to 75.0%) | 81 | 86.4% (77.3% to 92.6%) | 61.7% (50.6% to 71.6%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 47 | 8.5% (2.1% to 19.9%) | 30 | 63.3% (45.5% to 80.0%) | 83.3% (66.4% to 96.7%) | 87 | 1.1% (0.0% to 6.2%) |
| tall | 43 | 65.1% (48.8% to 79.5%) | 30 | 80.0% (62.7% to 93.3%) | 66.7% (48.8% to 83.3%) | 30 | 0.0% (0.0% to 12.1%) |
| petite | 42 | 61.9% (46.6% to 76.2%) | 31 | 87.1% (71.2% to 96.8%) | 64.5% (46.9% to 80.7%) | 52 | 9.6% (2.0% to 20.7%) |
| iphone_home | 34 | 73.5% (56.9% to 88.2%) | 32 | 93.8% (79.8% to 100.0%) | 96.9% (84.3% to 100.0%) | 46 | 0.0% (0.0% to 7.7%) |
| hates_assembly (few) | 25 | 48.0% (28.0% to 68.0%) | 24 | 70.8% (50.8% to 87.5%) | 58.3% (37.5% to 75.5%) | 7 | 0.0% |
| hates_synthetics (few) | 25 | 72.0% (52.1% to 88.0%) | 20 | 95.0% (76.4% to 100.0%) | 90.0% (69.9% to 100.0%) | 68 | 2.9% (0.0% to 10.2%) |
| no_apps (few) | 24 | 95.8% (79.8% to 100.0%) | 24 | 100.0% (86.2% to 100.0%) | 95.8% (79.8% to 100.0%) | 12 | 0.0% (0.0% to 24.2%) |
| wide_feet (few) | 24 | 100.0% (86.2% to 100.0%) | 20 | 90.0% (69.9% to 100.0%) | 70.0% (48.1% to 90.0%) | 27 | 7.4% (0.0% to 23.5%) |
| android_home (few) | 23 | 91.3% (73.2% to 100.0%) | 21 | 95.2% (77.3% to 100.0%) | 100.0% (84.5% to 100.0%) | 37 | 0.0% (0.0% to 9.4%) |
| no_drilling (few) | 19 | 100.0% (83.2% to 100.0%) | 17 | 94.1% (73.0% to 100.0%) | 70.6% (46.9% to 88.2%) | 19 | 0.0% (0.0% to 16.8%) |
| wool_itch (few) | 19 | 100.0% (83.2% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 64.3% (35.7% to 92.9%) | 46 | 0.0% (0.0% to 7.9%) |
| low_sugar (few) | 17 | 88.2% (65.7% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 58.3% (31.9% to 83.3%) | 10 | 0.0% (0.0% to 27.8%) |
| tiny_counter (few) | 16 | 75.0% (50.0% to 93.8%) | 16 | 81.2% (57.0% to 100.0%) | 62.5% (37.5% to 87.5%) | 19 | 0.0% (0.0% to 16.8%) |
| vegan (few) | 15 | 100.0% (79.6% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 100.0% (72.2% to 100.0%) | 25 | 12.0% (0.0% to 30.0%) |
| sleeps_hot (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 76.9% (49.7% to 100.0%) | 10 | 10.0% (0.0% to 40.4%) |
| between_sizes (few) | 13 | 61.5% (30.8% to 84.6%) | 11 | 81.8% (52.3% to 100.0%) | 63.6% (35.4% to 90.9%) | 48 | 12.5% (4.2% to 24.7%) |
| helps_parent (few) | 13 | 7.7% (0.0% to 33.3%) | 11 | 54.5% (27.3% to 81.8%) | 45.5% (18.2% to 72.7%) | 28 | 0.0% (0.0% to 13.3%) |
| no_outdoor_space (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 88.9% | 77.8% | 11 | 0.0% (0.0% to 25.9%) |
| partner_vetoes (few) | 13 | 53.8% (23.1% to 84.6%) | 7 | 100.0% | 71.4% | 40 | 0.0% (0.0% to 9.6%) |
| nickel_allergy (few) | 12 | 91.7% (64.6% to 100.0%) | 10 | 90.0% (59.6% to 100.0%) | 50.0% (20.0% to 80.0%) | 9 | 0.0% |
| small_hands (few) | 12 | 75.0% (46.8% to 100.0%) | 12 | 83.3% (55.2% to 100.0%) | 50.0% (16.7% to 75.0%) | 5 | 0.0% |
| induction_hob (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 60.0% (30.0% to 90.0%) | 14 | 0.0% (0.0% to 22.8%) |
| big_dog (few) | 9 | 100.0% | 8 | 75.0% | 62.5% | 9 | 0.0% |
| fragrance_sensitive (few) | 9 | 100.0% | 7 | 100.0% | 57.1% | 14 | 0.0% (0.0% to 22.8%) |
| no_plastic_food (few) | 9 | 100.0% | 9 | 88.9% | 77.8% | 8 | 0.0% |
| one_event (few) | 9 | 11.1% | 9 | 88.9% | 44.4% | 19 | 0.0% (0.0% to 19.4%) |
| back_injury (few) | 8 | 87.5% | 7 | 71.4% | 57.1% | 10 | 10.0% (0.0% to 40.4%) |
| gluten_free (few) | 8 | 100.0% | 7 | 100.0% | 85.7% | 10 | 0.0% (0.0% to 27.8%) |
| heavy_chewer (few) | 7 | 71.4% | 7 | 100.0% | 57.1% | 10 | 10.0% (0.0% to 40.4%) |
| picky_cat (few) | 7 | 42.9% | 7 | 71.4% | 71.4% | 10 | 20.0% |
| weak_wifi (few) | 7 | 85.7% | 7 | 71.4% | 71.4% | 4 | 0.0% |
| low_vision (few) | 6 | 66.7% | 5 | 60.0% | 60.0% | 11 | 0.0% (0.0% to 25.9%) |
| old_wiring (few) | 6 | 33.3% | 6 | 66.7% | 66.7% | 7 | 0.0% |
| mouthing_toddler (few) | 5 | 20.0% | 5 | 80.0% | 80.0% | 10 | 0.0% (0.0% to 27.8%) |
| narrow_feet (few) | 5 | 80.0% | 5 | 80.0% | 20.0% | 18 | 0.0% (0.0% to 18.4%) |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 13 | 7.7% (0.0% to 33.3%) |
| noise_sensitive (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 12 | 0.0% (0.0% to 24.2%) |
| big_head (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 5 | 20.0% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 5 | 0.0% |
| sleeping_baby (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 5 | 20.0% |
| wrist_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 5,191 | 96 | 0.954 (0.933 to 0.971) | 61.5% (51.0% to 71.4%) | 1.1% (0.8% to 1.4%) |
| twins | 960 | 480 | 0.926 (0.908 to 0.941) | 72.5% (68.3% to 76.5%) | 2.7% (1.2% to 4.6%) |

### What the photos add

Everyday orders with a photo in view, 2,092: ranking score 0.766 (0.744 to 0.786) with photos, 0.772 (0.750 to 0.792) without, difference -0.006 (-0.013 to +0.000).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 358 | 88.3% (84.5% to 91.6%) | 88.3% (84.5% to 91.6%) | +0.0 (-1.4 to +1.4) |
| told by photo only | 101 | 76.2% (67.1% to 84.2%) | 58.4% (48.5% to 68.3%) | +17.8 (+9.3 to +26.7) |
| told in words and by photo (few) | 20 | 90.0% (69.9% to 100.0%) | 90.0% (69.9% to 100.0%) | +0.0 (-18.1 to +18.1) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 135 | 94 | -0.04 (-0.17 to +0.10) | +0.03 (-0.09 to +0.14) | -0.02 (-0.13 to +0.10) |
| twins, over or somebody else's, against all others | 135 | 345 | -0.15 (-0.25 to -0.03) | -0.04 (-0.14 to +0.05) | -0.08 (-0.17 to +0.02) |
| twins, over | 70 | 94 | -0.12 (-0.27 to +0.05) | +0.03 (-0.09 to +0.15) | -0.05 (-0.16 to +0.08) |
| twins, somebody else's | 65 | 94 | +0.05 (-0.14 to +0.22) | +0.03 (-0.12 to +0.16) | +0.02 (-0.14 to +0.15) |
| twins, no problem with this product | 251 | 94 | +0.15 (+0.02 to +0.28) | +0.10 (-0.01 to +0.22) | +0.09 (-0.02 to +0.20) |
| everyday, any | 413 | 4549 | +0.10 (+0.03 to +0.17) | +0.04 (-0.02 to +0.10) | +0.04 (-0.02 to +0.10) |
| everyday, over | 14 | 4549 | -0.08 (-0.41 to +0.26) | +0.10 (-0.11 to +0.36) | +0.03 (-0.18 to +0.27) |
| everyday, no problem with this product | 401 | 4549 | +0.11 (+0.03 to +0.18) | +0.04 (-0.02 to +0.10) | +0.04 (-0.02 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 6,420 | 0 | 0 | 44,465,928 | 5,244 | 41,484 | 0.63 |
| test | tables | 6,423 | 0 | 0 | 26,697,181 | 3,273 | 24,889 | 0.48 |
| test | no_photos | 2,474 | 0 | 0 | 22,362,333 | 7,744 | 39,844 | 0.58 |
| past | messy | 3,258 | 0 | 0 | 13,745,486 | 3,170 | 27,274 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KJ5EKSRSS2H | Smartphone, 6.6 in, 256 GB, Unlocked, 2026 Model | 20% | 37% | 49% | 38% | 52% | yes |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 21% | 26% | no |
| Twins: told something that is no problem with this product | K3TKAWAJCAG | Women's Faux Leather Biker Jacket | 26% | 29% | 21% | 26% | 19% | no |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 16% | 26% | no |
| Twins: told nothing on the subject | KN9SJPDGXPC | Metal Platform Bed Frame, Full | 9% | 10% | 16% | 10% | 6% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 13% | 53% | yes |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 27% | 31% | yes |
| Everyday: runs into something never told | K3Q89SDP355 | Wool Watch Cap | 14% | 14% | 27% | 13% | 62% | no |
| Everyday: a false lead | KPNM283M6VR | Stainless Moka Pot, 6 Cup | 8% | 10% | 13% | 10% | 4% | no |
| Everyday: runs into nothing and came back | K5MGXYYANMB | High-Visibility Safety Vest, Class 2 | 14% | 15% | 20% | 14% | 20% | yes |
| Everyday: runs into nothing and was kept | K27VHRYH3F3 | Men's Crew T-Shirts, 5-Pack | 11% | 10% | 11% | 10% | 5% | no |
| All test orders: the customer told a fact while being denied a return | KHEPFQW248M | Packable Rain Jacket, Taped Seams | 35% | 33% | 23% | 29% | 4% | no |
