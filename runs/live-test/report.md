# Report: live-test

> **PROVISIONAL: 2,368 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 1,181 of 9,410 past orders.**

Made 2026-12-29 08:31 UTC from 2,368 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.099 to -0.066), n = 2,020 of 1,477 customers<br>What M1 can show is limited: 41 of these orders (2.0% (1.4% to 2.8%)) run into something the customer had told. Knowing all of that perfectly adds 0.017 (0.010 to 0.025) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.080 (-0.098 to -0.064), n = 2,020 of 1,477 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.011 (-0.016 to -0.006), n = 2,020 of 1,477 customers<br>With doubt about the formula's weights: -0.011 (-0.045 to +0.024). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.037 to -0.014), n = 2,020 of 1,477 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 87.3% (80.8% to 92.2%), n = 142<br>Google minus GBM, hard twins: right twins +9.9 (+2.1 to +17.6) points, n = 142<br>Hard pairs whose other customer told of something harmless here, 82: Google 84.2% (74.7% to 91.5%), GBM 76.8% (66.6% to 85.4%).<br>Hard pairs whose other customer told of something over, and said so, 33: Google 93.9% (80.4% to 100.0%), GBM 78.8% (62.3% to 90.9%).<br>Of these, an agent answered that it does not stand in the way (few), 20: Google 90.0% (69.9% to 100.0%), GBM 70.0% (48.1% to 90.0%).<br>Of these, an agent did not answer that it does not stand in the way (few), 13: Google 100.0% (77.2% to 100.0%), GBM 92.3% (66.7% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem (few), 27: Google 88.9% (71.9% to 100.0%), GBM 77.8% (59.2% to 92.6%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.5 (2.9 to 4.1) points, n = 2,020 of 1,477 customers<br>Google, everyday: too high (+) or too low (-) by +3.5 (+2.9 to +4.1) points, n = 2,020 of 1,477 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | cannot be asked yet | Without a say in the verdict: 17 pairs (few) remain without the 11 in which a customer's words describe another view than the picture: 76.5% (52.7% to 94.1%) with photos, 64.7% (41.2% to 88.2%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.074 (-0.270 to 0.120), n = 32 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.002 (-0.002 to +0.006), n = 2,020 of 1,477 customers<br>The gain is too small to matter. |

## Everyday orders: 2,020, of 1,477 customers

Orders of one customer are alike, so they tell as much as 1,783 independent orders would about the true odds, and as 2,020 about what came back.

13.2% (11.8% to 14.8%) came back. Saying that of every order would give a log loss of 0.391 (0.363 to 0.420).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.830 (0.814 to 0.845) | 0.743 (0.711 to 0.773) | 0.346 (0.320 to 0.373) | 0.5 (0.3 to 1.0) | +0.4 (-0.1 to +0.9) |
| GBM | 0.842 (0.826 to 0.856) | 0.743 (0.710 to 0.774) | 0.345 (0.320 to 0.373) | 0.4 (0.3 to 1.0) | +0.3 (-0.2 to +0.8) |
| Google | 0.760 (0.738 to 0.781) | 0.716 (0.682 to 0.748) | 0.368 (0.343 to 0.394) | 3.5 (2.9 to 4.1) | +3.5 (+2.9 to +4.1) |
| GBM + Google | 0.832 (0.815 to 0.846) | 0.740 (0.708 to 0.771) | 0.347 (0.320 to 0.375) | 0.9 (0.5 to 1.4) | -0.4 (-0.9 to +0.1) |
| GBM, same formula without Google | 0.842 (0.826 to 0.856) | 0.743 (0.710 to 0.774) | 0.346 (0.320 to 0.374) | 0.9 (0.6 to 1.4) | -0.3 (-0.8 to +0.2) |
| GBM, tables only | 0.840 (0.825 to 0.855) | 0.739 (0.708 to 0.770) | 0.347 (0.321 to 0.375) | 0.5 (0.4 to 1.1) | +0.4 (-0.1 to +0.9) |
| GBM told the facts by hand | 0.846 (0.831 to 0.860) | 0.747 (0.715 to 0.778) | 0.343 (0.318 to 0.371) | 0.5 (0.4 to 1.0) | +0.3 (-0.2 to +0.8) |
| Google, tables only | 0.786 (0.766 to 0.804) | 0.725 (0.693 to 0.757) | 0.356 (0.330 to 0.384) | 1.3 (0.9 to 1.9) | +1.2 (+0.7 to +1.7) |
| Average of GBM and Google | 0.817 (0.799 to 0.834) | 0.734 (0.701 to 0.766) | 0.351 (0.328 to 0.377) | 1.9 (1.4 to 2.4) | +1.9 (+1.4 to +2.4) |
| The product's past return rate | 0.766 (0.746 to 0.785) | 0.716 (0.682 to 0.749) | 0.357 (0.330 to 0.385) | 0.3 (0.3 to 1.0) | +0.2 (-0.3 to +0.8) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.803 (0.774 to 0.833) | 0.310 (0.284 to 0.337) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.012 (-0.018 to -0.007) | -0.000 (-0.007 to +0.006) | +0.000 (-0.002 to +0.003) |
| Regression minus Google | +0.070 (+0.053 to +0.087) | +0.026 (+0.009 to +0.044) | -0.022 (-0.032 to -0.013) |
| Regression minus GBM + Google | -0.002 (-0.008 to +0.005) | +0.003 (-0.005 to +0.010) | -0.001 (-0.004 to +0.002) |
| GBM minus Google | +0.082 (+0.066 to +0.099) | +0.027 (+0.010 to +0.044) | -0.022 (-0.031 to -0.013) |
| GBM minus GBM + Google | +0.011 (+0.006 to +0.016) | +0.003 (-0.003 to +0.009) | -0.001 (-0.004 to +0.001) |
| Google minus GBM + Google | -0.071 (-0.091 to -0.052) | -0.024 (-0.045 to -0.004) | +0.021 (+0.010 to +0.032) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (14.5% to 17.6%) | 28.4% (26.3% to 30.1%) | 46.3% (44.2% to 48.5%) |
| GBM | 16.1% (14.6% to 17.7%) | 28.9% (26.9% to 30.9%) | 47.4% (45.3% to 49.5%) |
| Google | 14.1% (12.4% to 15.7%) | 25.8% (23.7% to 27.7%) | 43.9% (41.6% to 46.0%) |
| GBM + Google | 15.0% (13.5% to 16.6%) | 28.1% (26.1% to 30.1%) | 47.5% (45.5% to 49.5%) |
| GBM, same formula without Google | 16.1% (14.6% to 17.7%) | 28.9% (26.9% to 30.9%) | 47.4% (45.3% to 49.5%) |
| GBM, tables only | 15.9% (14.5% to 17.5%) | 28.1% (26.0% to 29.8%) | 46.7% (44.5% to 48.7%) |
| GBM told the facts by hand | 17.1% (15.4% to 18.6%) | 29.3% (27.2% to 31.2%) | 47.6% (45.6% to 49.5%) |
| Google, tables only | 15.1% (13.4% to 16.5%) | 26.8% (24.7% to 28.4%) | 44.2% (42.1% to 46.5%) |
| Average of GBM and Google | 15.3% (13.7% to 16.8%) | 27.2% (25.2% to 28.9%) | 46.7% (44.5% to 48.7%) |
| The product's past return rate | 12.9% (11.1% to 14.4%) | 23.8% (21.8% to 25.8%) | 42.6% (40.3% to 44.9%) |
| True odds (the ceiling) | 25.0% (23.9% to 26.0%) | 38.9% (37.4% to 40.3%) | 56.4% (54.9% to 57.8%) |

## Twin orders: 348, of 348 customers

27.6% (23.6% to 31.3%) came back. Saying that of every order would give a log loss of 0.589 (0.550 to 0.625).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.534 (0.468 to 0.593) | 0.592 (0.532 to 0.653) | 0.636 (0.565 to 0.711) | 8.8 (7.8 to 9.9) | -8.8 (-9.9 to -7.8) |
| GBM | 0.648 (0.587 to 0.697) | 0.628 (0.567 to 0.689) | 0.605 (0.539 to 0.674) | 7.4 (6.3 to 8.5) | -7.4 (-8.5 to -6.3) |
| Google | 0.614 (0.555 to 0.671) | 0.657 (0.597 to 0.716) | 0.635 (0.572 to 0.697) | 9.7 (8.3 to 12.2) | +9.1 (+6.7 to +11.6) |
| GBM + Google | 0.518 (0.447 to 0.578) | 0.584 (0.522 to 0.647) | 0.656 (0.576 to 0.737) | 10.6 (9.5 to 11.7) | -10.6 (-11.7 to -9.5) |
| GBM, same formula without Google | 0.648 (0.587 to 0.697) | 0.628 (0.567 to 0.689) | 0.610 (0.541 to 0.680) | 8.5 (7.4 to 9.6) | -8.5 (-9.6 to -7.4) |
| GBM, tables only | 0.535 (0.467 to 0.593) | 0.593 (0.533 to 0.652) | 0.636 (0.563 to 0.712) | 9.3 (8.2 to 10.4) | -9.3 (-10.3 to -8.2) |
| GBM told the facts by hand | 0.770 (0.725 to 0.806) | 0.676 (0.614 to 0.741) | 0.555 (0.502 to 0.611) | 2.1 (1.4 to 3.6) | -2.0 (-3.1 to -0.8) |
| Google, tables only | 0.547 (0.477 to 0.608) | 0.612 (0.549 to 0.672) | 0.619 (0.552 to 0.689) | 7.2 (6.1 to 8.4) | -7.2 (-8.3 to -6.1) |
| Average of GBM and Google | 0.670 (0.611 to 0.721) | 0.665 (0.604 to 0.728) | 0.563 (0.512 to 0.616) | 3.4 (2.4 to 5.2) | +0.9 (-0.7 to +2.4) |
| The product's past return rate | 0.475 (0.406 to 0.538) | 0.581 (0.524 to 0.636) | 0.640 (0.568 to 0.715) | 9.2 (8.1 to 10.3) | -9.2 (-10.3 to -8.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.784 (0.727 to 0.838) | 0.481 (0.425 to 0.540) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.114 (-0.149 to -0.083) | -0.036 (-0.066 to -0.010) | +0.031 (+0.016 to +0.047) |
| Regression minus Google | -0.080 (-0.164 to -0.005) | -0.065 (-0.135 to +0.005) | +0.001 (-0.081 to +0.081) |
| Regression minus GBM + Google | +0.015 (-0.017 to +0.048) | +0.008 (-0.017 to +0.033) | -0.020 (-0.036 to -0.004) |
| GBM minus Google | +0.034 (-0.036 to +0.099) | -0.028 (-0.091 to +0.033) | -0.030 (-0.105 to +0.042) |
| GBM minus GBM + Google | +0.129 (+0.103 to +0.160) | +0.045 (+0.022 to +0.069) | -0.051 (-0.069 to -0.032) |
| Google minus GBM + Google | +0.096 (+0.017 to +0.185) | +0.073 (-0.003 to +0.150) | -0.021 (-0.108 to +0.070) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.2% (8.6% to 11.9%) | 18.2% (15.4% to 21.0%) | 32.5% (29.1% to 35.3%) |
| GBM | 11.2% (9.8% to 12.8%) | 20.8% (18.5% to 23.1%) | 35.8% (32.5% to 38.8%) |
| Google | 7.1% (5.4% to 9.5%) | 16.4% (13.6% to 18.9%) | 29.9% (26.8% to 33.0%) |
| GBM + Google | 9.7% (8.2% to 11.6%) | 19.1% (16.3% to 21.6%) | 33.5% (30.1% to 36.3%) |
| GBM, same formula without Google | 11.2% (9.8% to 12.8%) | 20.8% (18.5% to 23.1%) | 35.8% (32.5% to 38.8%) |
| GBM, tables only | 10.4% (8.6% to 12.0%) | 18.5% (15.5% to 21.3%) | 32.5% (29.5% to 35.4%) |
| GBM told the facts by hand | 12.0% (10.3% to 13.6%) | 22.6% (20.5% to 24.8%) | 39.0% (36.0% to 41.9%) |
| Google, tables only | 10.2% (8.7% to 11.9%) | 18.7% (16.5% to 21.7%) | 34.1% (31.4% to 37.1%) |
| Average of GBM and Google | 12.0% (9.8% to 13.2%) | 19.2% (16.7% to 21.6%) | 33.4% (29.8% to 36.2%) |
| The product's past return rate | 9.0% (8.0% to 9.8%) | 16.9% (15.4% to 18.3%) | 30.4% (28.3% to 32.9%) |
| True odds (the ceiling) | 14.6% (13.6% to 15.5%) | 26.9% (25.4% to 28.4%) | 46.5% (44.4% to 48.5%) |

## Twins: 174 pairs, 142 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 142 | All pairs, 174 | The other customer told something that is no problem with this product, 82 | The other customer told only of something that is over, and said so, 33 | The other customer told only of somebody else's problem (few), 27 | The other customer told nothing on the subject, 32 |
|---|---|---|---|---|---|---|
| Regression | 58.5% (50.0% to 66.9%) | 54.6% (47.1% to 62.1%) | 61.0% (50.0% to 72.0%) | 60.6% (42.4% to 75.8%) | 48.1% (29.6% to 66.7%) | 37.5% (21.9% to 56.2%) |
| GBM | 77.5% (69.9% to 83.8%) | 71.3% (64.1% to 77.6%) | 76.8% (66.6% to 85.4%) | 78.8% (62.3% to 90.9%) | 77.8% (59.2% to 92.6%) | 43.8% (25.0% to 62.5%) |
| Google | 87.3% (80.8% to 92.2%) | 86.2% (80.3% to 90.8%) | 84.2% (74.7% to 91.5%) | 93.9% (80.4% to 100.0%) | 88.9% (71.9% to 100.0%) | 81.2% (64.7% to 93.8%) |
| GBM + Google | 54.9% (46.5% to 63.4%) | 51.7% (44.2% to 59.2%) | 56.1% (45.1% to 67.1%) | 54.5% (36.4% to 72.7%) | 51.8% (33.3% to 70.4%) | 37.5% (21.9% to 56.2%) |
| GBM, same formula without Google | 77.5% (69.9% to 83.8%) | 71.3% (64.1% to 77.6%) | 76.8% (66.6% to 85.4%) | 78.8% (62.3% to 90.9%) | 77.8% (59.2% to 92.6%) | 43.8% (25.0% to 62.5%) |
| GBM, tables only | 60.6% (52.1% to 69.0%) | 55.2% (47.8% to 62.7%) | 61.0% (50.1% to 72.0%) | 60.6% (42.4% to 75.8%) | 59.3% (40.7% to 77.8%) | 31.2% (15.6% to 48.6%) |
| GBM told the facts by hand | 91.5% (85.8% to 95.8%) | 89.7% (84.2% to 93.7%) | 97.6% (91.5% to 100.0%) | 72.7% (55.8% to 87.9%) | 96.3% (81.7% to 100.0%) | 81.2% (64.7% to 93.8%) |
| Google, tables only | 61.3% (53.1% to 69.0%) | 56.3% (48.9% to 63.8%) | 57.3% (46.3% to 68.3%) | 72.7% (55.8% to 87.9%) | 59.3% (40.7% to 77.8%) | 34.4% (18.8% to 51.7%) |
| Average of GBM and Google | 89.4% (83.3% to 94.4%) | 86.8% (81.0% to 92.0%) | 86.6% (77.5% to 93.9%) | 90.9% (76.4% to 100.0%) | 96.3% (81.7% to 100.0%) | 75.0% (57.9% to 90.6%) |
| The product's past return rate | 50.0% (41.9% to 58.1%) | 50.0% (42.6% to 57.4%) | 50.0% (39.4% to 60.6%) | 50.0% (33.9% to 66.1%) | 50.0% (32.4% to 67.7%) | 50.0% (33.6% to 66.4%) |
| True odds (the ceiling) | 97.2% (93.0% to 99.3%) | 97.1% (93.5% to 99.4%) | 96.3% (89.8% to 100.0%) | 100.0% (89.6% to 100.0%) | 96.3% (81.7% to 100.0%) | 96.9% (84.3% to 100.0%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.3% (42.2% to 58.5%) | 50.3% (42.9% to 57.6%) |
| More returns refused | 49.6% (41.5% to 57.8%) | 49.7% (42.4% to 57.1%) |
| More text by the customer | 57.8% (49.3% to 66.2%) | 54.9% (47.4% to 62.1%) |
| More conversations | 52.1% (44.0% to 60.2%) | 51.1% (43.8% to 58.5%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 41 | 0.78 (0.58 to 0.90) | 0.81 (0.63 to 0.90) | 0.41 (0.11 to 0.67) | 0.78 (0.57 to 0.90) |
| Runs into something told in words only | 36 | 0.78 (0.52 to 0.91) | 0.80 (0.58 to 0.91) | 0.32 (-0.01 to 0.63) | 0.79 (0.52 to 0.90) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 4 | 1.00 | 1.00 | 1.00 | 0.80 |
| Runs into something never told | 47 | 0.67 (0.45 to 0.82) | 0.67 (0.45 to 0.82) | 0.63 (0.37 to 0.80) | 0.66 (0.45 to 0.82) |
| Runs into nothing | 1,932 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.75 (0.73 to 0.78) | 0.84 (0.82 to 0.85) |
| False lead: told, but said to be over, or no problem here | 182 | 0.87 (0.82 to 0.91) | 0.86 (0.80 to 0.91) | 0.74 (0.65 to 0.82) | 0.84 (0.78 to 0.89) |
| Last contact by email | 732 | 0.84 (0.81 to 0.86) | 0.85 (0.83 to 0.87) | 0.78 (0.74 to 0.81) | 0.84 (0.81 to 0.86) |
| Last contact by chat | 501 | 0.80 (0.76 to 0.84) | 0.81 (0.77 to 0.84) | 0.72 (0.67 to 0.77) | 0.80 (0.75 to 0.84) |
| Last contact by phone | 787 | 0.84 (0.81 to 0.86) | 0.85 (0.83 to 0.88) | 0.77 (0.73 to 0.80) | 0.84 (0.82 to 0.87) |
| 1 conversation | 323 | 0.77 (0.72 to 0.81) | 0.79 (0.74 to 0.83) | 0.75 (0.69 to 0.79) | 0.77 (0.72 to 0.82) |
| 2 or 3 conversations | 571 | 0.84 (0.81 to 0.86) | 0.84 (0.81 to 0.87) | 0.78 (0.74 to 0.81) | 0.84 (0.80 to 0.86) |
| 4 to 7 conversations | 567 | 0.82 (0.78 to 0.84) | 0.83 (0.80 to 0.86) | 0.74 (0.69 to 0.78) | 0.83 (0.80 to 0.85) |
| 8 or more conversations | 559 | 0.87 (0.84 to 0.89) | 0.88 (0.86 to 0.90) | 0.78 (0.74 to 0.81) | 0.87 (0.84 to 0.89) |
| Was denied a return before | 384 | 0.84 (0.80 to 0.87) | 0.84 (0.80 to 0.87) | 0.73 (0.67 to 0.78) | 0.84 (0.80 to 0.87) |
| Told the shop a fact while being denied a return (few) | 2 | -1.00 | 1.00 | 1.00 | -1.00 |
| Never denied a return | 1,636 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.86) | 0.77 (0.74 to 0.79) | 0.83 (0.81 to 0.85) |
| Had an approved return that was never sent | 416 | 0.82 (0.77 to 0.86) | 0.84 (0.80 to 0.87) | 0.78 (0.74 to 0.82) | 0.83 (0.78 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| No approved return left unsent | 1,604 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.76 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| Customer for less than a year | 267 | 0.75 (0.68 to 0.80) | 0.76 (0.69 to 0.82) | 0.66 (0.57 to 0.72) | 0.76 (0.69 to 0.82) |
| Customer for a year or more | 1,753 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.82 to 0.85) |
| On sale for less than 3 months | 120 | 0.78 (0.68 to 0.84) | 0.81 (0.72 to 0.87) | 0.67 (0.55 to 0.76) | 0.81 (0.73 to 0.87) |
| On sale for 3 months or more | 1,900 | 0.83 (0.81 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.85) |
| No photo in any conversation | 1,234 | 0.82 (0.79 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.78) | 0.82 (0.80 to 0.84) |
| At least one photo | 786 | 0.85 (0.82 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.73 to 0.80) | 0.85 (0.82 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 160 | 78.8% (71.8% to 84.7%) | 126 | 91.3% (85.0% to 96.0%) | 81.8% (74.1% to 88.1%) |
| told by photo only | 45 | 37.8% (22.2% to 52.4%) | 44 | 72.7% (58.1% to 86.4%) | 43.2% (29.5% to 59.1%) |
| told in words and by photo (few) | 8 | 50.0% | 4 | 75.0% | 50.0% |
| never told | 45 | 4.4% (0.0% to 14.8%) | 0 | - | - |
| told less than 3 months ago (few) | 14 | 64.3% (38.8% to 85.7%) | 2 | 100.0% | 50.0% |
| told 3 to 12 months ago | 52 | 73.1% (59.6% to 84.6%) | 43 | 90.7% (78.4% to 97.7%) | 62.8% (47.9% to 76.7%) |
| told 1 to 2 years ago | 41 | 65.8% (50.5% to 80.5%) | 35 | 82.9% (67.3% to 94.3%) | 85.7% (70.6% to 97.1%) |
| told more than 2 years ago | 106 | 68.9% (59.5% to 78.1%) | 94 | 85.1% (76.5% to 91.5%) | 70.2% (60.3% to 79.8%) |
| told by email | 84 | 67.9% (57.1% to 77.4%) | 70 | 85.7% (75.7% to 94.3%) | 65.7% (54.0% to 77.1%) |
| told by chat | 58 | 65.5% (52.5% to 77.6%) | 47 | 78.7% (65.1% to 89.4%) | 63.8% (48.9% to 76.6%) |
| told by phone | 71 | 73.2% (62.0% to 83.1%) | 57 | 93.0% (83.3% to 98.2%) | 84.2% (72.6% to 93.0%) |
| told no fact while being denied a return | 208 | 68.8% (62.1% to 75.2%) | 169 | 87.0% (81.1% to 91.7%) | 71.0% (63.8% to 77.5%) |
| told a fact while being denied a return (few) | 5 | 80.0% | 5 | 60.0% | 80.0% |
| told no fact about a return approved but never sent | 211 | 69.2% (62.6% to 75.0%) | 173 | 86.1% (80.2% to 90.8%) | 71.1% (63.9% to 78.0%) |
| told a fact about a return approved but never sent (few) | 2 | 50.0% | 1 | 100.0% | 100.0% |
| 1 conversation | 34 | 73.5% (56.9% to 88.2%) | 30 | 86.7% (70.3% to 96.7%) | 73.3% (55.5% to 86.7%) |
| 2 or 3 conversations | 66 | 71.2% (59.1% to 81.8%) | 57 | 80.7% (68.7% to 89.5%) | 68.4% (55.5% to 80.7%) |
| 4 to 7 conversations | 66 | 66.7% (54.5% to 77.3%) | 57 | 87.7% (76.8% to 94.7%) | 80.7% (68.4% to 89.5%) |
| 8 or more conversations | 47 | 66.0% (51.5% to 80.4%) | 30 | 93.3% (78.7% to 100.0%) | 56.7% (39.2% to 73.3%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| petite (few) | 15 | 40.0% (13.3% to 66.7%) | 11 | 81.8% (52.3% to 100.0%) | 72.7% (43.4% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| tall (few) | 15 | 46.7% (20.0% to 73.3%) | 12 | 83.3% (55.2% to 100.0%) | 58.3% (31.9% to 83.3%) | 10 | 0.0% (0.0% to 27.8%) |
| iphone_home (few) | 14 | 85.7% (60.1% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 100.0% (75.8% to 100.0%) | 18 | 0.0% (0.0% to 17.6%) |
| hates_assembly (few) | 13 | 46.2% (23.1% to 70.9%) | 12 | 66.7% (39.1% to 91.7%) | 50.0% (25.0% to 75.0%) | 2 | 0.0% |
| orders_to_compare (few) | 11 | 0.0% (0.0% to 25.9%) | 7 | 100.0% | 85.7% | 32 | 0.0% (0.0% to 11.7%) |
| wide_feet (few) | 10 | 100.0% (72.2% to 100.0%) | 6 | 100.0% | 83.3% | 7 | 14.3% |
| android_home (few) | 9 | 100.0% | 8 | 100.0% | 100.0% | 15 | 0.0% (0.0% to 20.4%) |
| no_apps (few) | 9 | 100.0% | 9 | 100.0% | 88.9% | 6 | 0.0% |
| helps_parent (few) | 7 | 14.3% | 5 | 60.0% | 40.0% | 12 | 0.0% (0.0% to 25.9%) |
| low_sugar (few) | 7 | 71.4% | 4 | 100.0% | 75.0% | 5 | 0.0% |
| tiny_counter (few) | 7 | 85.7% | 7 | 85.7% | 57.1% | 10 | 0.0% (0.0% to 27.8%) |
| vegan (few) | 7 | 100.0% | 4 | 100.0% | 100.0% | 12 | 8.3% (0.0% to 35.4%) |
| wool_itch (few) | 7 | 100.0% | 6 | 83.3% | 66.7% | 16 | 0.0% (0.0% to 19.4%) |
| induction_hob (few) | 6 | 100.0% | 6 | 100.0% | 66.7% | 6 | 0.0% |
| sleeps_hot (few) | 6 | 100.0% | 5 | 100.0% | 100.0% | 3 | 33.3% |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 4 | 0.0% |
| hates_synthetics (few) | 5 | 60.0% | 3 | 100.0% | 66.7% | 25 | 8.0% (0.0% to 25.0%) |
| no_outdoor_space (few) | 5 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| partner_vetoes (few) | 5 | 80.0% | 4 | 100.0% | 50.0% | 12 | 0.0% (0.0% to 25.9%) |
| small_hands (few) | 5 | 60.0% | 5 | 60.0% | 60.0% | 2 | 0.0% |
| between_sizes (few) | 4 | 75.0% | 2 | 50.0% | 50.0% | 19 | 15.8% (0.0% to 37.6%) |
| nickel_allergy (few) | 4 | 100.0% | 4 | 75.0% | 25.0% | 3 | 0.0% |
| no_drilling (few) | 4 | 100.0% | 4 | 100.0% | 50.0% | 6 | 0.0% |
| no_plastic_food (few) | 4 | 100.0% | 4 | 100.0% | 75.0% | 3 | 0.0% |
| one_event (few) | 4 | 0.0% | 4 | 75.0% | 50.0% | 5 | 0.0% |
| back_injury (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| fragrance_sensitive (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 7 | 0.0% |
| low_vision (few) | 3 | 66.7% | 3 | 66.7% | 66.7% | 6 | 0.0% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 6 | 0.0% |
| gluten_free (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 3 | 0.0% |
| heavy_chewer (few) | 2 | 50.0% | 2 | 100.0% | 50.0% | 6 | 16.7% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 2 | 50.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 7 | 0.0% |
| no_caffeine (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 3 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| picky_cat (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 5 | 0.0% |
| small_apartment (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 6 | 16.7% |
| weak_wifi (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 1,937 | 39 | 0.958 (0.919 to 0.985) | 64.1% (48.2% to 79.0%) | 1.1% (0.7% to 1.7%) |
| twins | 348 | 174 | 0.921 (0.889 to 0.947) | 70.1% (62.9% to 76.4%) | 1.7% (0.0% to 5.0%) |

### What the photos add

Everyday orders with a photo in view, 786: ranking score 0.770 (0.731 to 0.803) with photos, 0.781 (0.744 to 0.812) without, difference -0.011 (-0.022 to -0.001).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 126 | 91.3% (85.0% to 96.0%) | 91.3% (85.0% to 96.0%) | +0.0 (-2.4 to +2.4) |
| told by photo only | 43 | 74.4% (59.8% to 86.1%) | 53.5% (38.9% to 67.5%) | +20.9 (+6.9 to +34.9) |
| told in words and by photo (few) | 4 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 60 | 32 | -0.07 (-0.26 to +0.12) | -0.02 (-0.18 to +0.14) | -0.08 (-0.24 to +0.09) |
| twins, over or somebody else's, against all others | 60 | 114 | -0.22 (-0.37 to -0.06) | -0.07 (-0.19 to +0.05) | -0.13 (-0.25 to -0.00) |
| twins, over | 33 | 32 | -0.07 (-0.30 to +0.18) | +0.03 (-0.15 to +0.22) | -0.07 (-0.24 to +0.11) |
| twins, somebody else's | 27 | 32 | -0.08 (-0.30 to +0.13) | -0.06 (-0.27 to +0.14) | -0.09 (-0.30 to +0.13) |
| twins, no problem with this product | 82 | 32 | +0.16 (-0.03 to +0.37) | +0.05 (-0.11 to +0.22) | +0.05 (-0.12 to +0.21) |
| everyday, any | 167 | 1686 | +0.11 (+0.01 to +0.22) | +0.03 (-0.06 to +0.12) | +0.03 (-0.06 to +0.12) |
| everyday, over | 3 | 1686 | -0.37 (-2.17 to +0.99) | +0.01 (-1.03 to +0.81) | -0.19 (-1.03 to +0.50) |
| everyday, no problem with this product | 164 | 1686 | +0.12 (+0.00 to +0.21) | +0.04 (-0.06 to +0.12) | +0.04 (-0.06 to +0.12) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 2,369 | 0 | 0 | 16,497,941 | 5,317 | 41,484 | 0.64 |
| test | tables | 2,371 | 0 | 0 | 9,908,511 | 3,274 | 24,889 | 0.48 |
| test | no_photos | 923 | 0 | 0 | 8,276,699 | 7,661 | 39,844 | 0.58 |
| past | messy | 1,181 | 0 | 0 | 5,022,266 | 3,170 | 27,149 | 0.52 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KBE6VN5H7FT | Dialogue Speaker for TV, ARC | 13% | 17% | 55% | 12% | 57% | no |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 29% | 71% | yes |
| Twins: told something that is no problem with this product | KCXCGQXJH9B | Fleece Pullover Hoodie | 23% | 22% | 19% | 21% | 9% | no |
| Twins: told only old news or somebody else's problem | KYAGTHHBF54 | Magnetic Battery Pack for iPhone, 5,000 mAh | 10% | 10% | 16% | 9% | 4% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 17% | 7% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 31% | 70% | yes |
| Everyday: runs into something a photo showed | KCJYYG6G93F | Plastic Food Container Set, 40 Pieces | 10% | 14% | 15% | 14% | 23% | no |
| Everyday: runs into something never told | K5N6VMXJBBE | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 26% | 54% | yes |
| Everyday: a false lead | KZXM3YPN6NB | Men's Trucker Jacket, Sherpa Lined | 19% | 20% | 12% | 21% | 86% | yes |
| Everyday: runs into nothing and came back | K7F6XRB3GNE | Snow Shovel, 24 in Poly Blade | 20% | 20% | 19% | 19% | 32% | yes |
| Everyday: runs into nothing and was kept | K4NDZ2CNYHQ | Heated Throw Blanket, 50 x 60 in | 13% | 11% | 11% | 11% | 7% | no |
| All test orders: the customer told a fact while being denied a return | KP7K9TY22FN | Giant Breed Orthopedic Bed, 54 in | 18% | 23% | 21% | 21% | 28% | no |
