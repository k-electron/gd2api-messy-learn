# Report: live-test

> **PROVISIONAL: 1,184 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 581 of 9,410 past orders.**

Made 2026-12-29 00:39 UTC from 1,184 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.079 (-0.101 to -0.059), n = 1,008 of 868 customers<br>What M1 can show is limited: 22 of these orders (2.2% (1.3% to 3.3%)) run into something the customer had told. Knowing all of that perfectly adds 0.024 (0.012 to 0.039) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.074 (-0.097 to -0.052), n = 1,008 of 868 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.029 (-0.044 to -0.016), n = 1,008 of 868 customers<br>With doubt about the formula's weights: -0.029 (-0.082 to +0.022). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.020 (-0.035 to -0.006), n = 1,008 of 868 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | undecided, so far | Google, hard twins: right twins 85.9% (76.0% to 93.0%), n = 71<br>Google minus GBM, hard twins: right twins +11.3 (-0.3 to +22.8) points, n = 71<br>Careful: a rule that reads nothing is clearly above 50% on the hard pairs, too (More text by the customer: 64.8%).<br>Hard pairs whose other customer told of something harmless here, 43: Google 76.7% (62.3% to 88.4%), GBM 72.1% (57.3% to 86.1%).<br>Hard pairs whose other customer told of something over, and said so (few), 12: Google 100.0% (75.8% to 100.0%), GBM 83.3% (55.2% to 100.0%).<br>Of these, an agent answered that it does not stand in the way (few), 7: Google 100.0%, GBM 85.7%.<br>Of these, an agent did not answer that it does not stand in the way (few), 5: Google 100.0%, GBM 80.0%.<br>Hard pairs whose other customer told of somebody else's problem (few), 16: Google 100.0% (80.6% to 100.0%), GBM 75.0% (50.5% to 93.8%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.8 (3.1 to 4.6) points, n = 1,008 of 868 customers<br>Google, everyday: too high (+) or too low (-) by +3.8 (+3.1 to +4.6) points, n = 1,008 of 868 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 75.0% (50.0% to 93.8%), n = 16<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 68.8% (43.8% to 87.7%), n = 16<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +6.2 (-14.6 to +26.7) points, n = 16<br>Too few customers or pairs for a verdict.<br>These 16 pairs (few): 75.0% (50.0% to 93.8%) with photos, 68.8% (43.8% to 87.7%) without. The photos move Google from the wrong customer to the right one in 2 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 10 pairs (few) remain without the 6 in which a customer's words describe another view than the picture: 70.0% (39.7% to 100.0%) with photos, 70.0% (39.7% to 90.0%) without. The photos move Google from the wrong customer to the right one in 1 pairs and from the right one to the wrong one in 1.<br>All 16 hard pairs told by photo only (few): 75.0% (50.0% to 93.8%) with photos, 68.8% (43.8% to 87.7%) without. The photos move Google from the wrong customer to the right one in 2 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 50.0% (28.0% to 72.0%) of them. |
| 7 | Is it fooled by old news and other people's problems? | undecided, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.285 (-0.525 to -0.061), n = 17<br>Too few customers or pairs for a verdict. |
| 8 | Is it worth turning conversations into columns for the GBM? | undecided, so far | GBM minus GBM, tables only, everyday: ranking score +0.005 (-0.000 to +0.011), n = 1,008 of 868 customers |

## Everyday orders: 1,008, of 868 customers

Orders of one customer are alike, so they tell as much as 930 independent orders would about the true odds, and as 1,008 about what came back.

14.3% (12.1% to 16.5%) came back. Saying that of every order would give a log loss of 0.410 (0.370 to 0.450).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.818 (0.792 to 0.840) | 0.728 (0.681 to 0.770) | 0.370 (0.331 to 0.409) | 0.6 (0.5 to 1.4) | +0.6 (-0.1 to +1.3) |
| GBM | 0.837 (0.815 to 0.857) | 0.725 (0.678 to 0.767) | 0.371 (0.331 to 0.410) | 0.6 (0.4 to 1.4) | +0.6 (-0.1 to +1.2) |
| Google | 0.758 (0.726 to 0.787) | 0.698 (0.651 to 0.741) | 0.392 (0.353 to 0.431) | 3.8 (3.1 to 4.6) | +3.8 (+3.1 to +4.6) |
| GBM + Google | 0.808 (0.781 to 0.832) | 0.715 (0.666 to 0.757) | 0.385 (0.342 to 0.428) | 3.5 (2.8 to 4.3) | -2.3 (-3.1 to -1.6) |
| GBM, same formula without Google | 0.837 (0.815 to 0.857) | 0.725 (0.678 to 0.767) | 0.378 (0.334 to 0.420) | 2.9 (2.3 to 3.6) | -2.0 (-2.8 to -1.4) |
| GBM, tables only | 0.832 (0.808 to 0.853) | 0.723 (0.675 to 0.765) | 0.372 (0.333 to 0.411) | 0.8 (0.5 to 1.5) | +0.7 (-0.0 to +1.4) |
| GBM told the facts by hand | 0.843 (0.821 to 0.862) | 0.731 (0.683 to 0.771) | 0.369 (0.330 to 0.407) | 0.8 (0.5 to 1.6) | +0.6 (-0.1 to +1.2) |
| Google, tables only | 0.778 (0.748 to 0.804) | 0.710 (0.662 to 0.752) | 0.382 (0.341 to 0.422) | 2.0 (1.4 to 2.7) | +1.7 (+0.9 to +2.4) |
| Average of GBM and Google | 0.815 (0.788 to 0.837) | 0.715 (0.668 to 0.756) | 0.376 (0.339 to 0.414) | 2.2 (1.6 to 2.9) | +2.2 (+1.5 to +2.9) |
| The product's past return rate | 0.750 (0.719 to 0.779) | 0.707 (0.659 to 0.751) | 0.376 (0.335 to 0.416) | 0.9 (0.6 to 1.7) | +0.6 (-0.1 to +1.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.786 (0.746 to 0.825) | 0.336 (0.298 to 0.374) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.019 (-0.028 to -0.012) | +0.002 (-0.008 to +0.012) | -0.001 (-0.005 to +0.003) |
| Regression minus Google | +0.059 (+0.038 to +0.083) | +0.029 (+0.004 to +0.055) | -0.022 (-0.035 to -0.008) |
| Regression minus GBM + Google | +0.010 (-0.004 to +0.024) | +0.013 (-0.005 to +0.030) | -0.015 (-0.027 to -0.003) |
| GBM minus Google | +0.079 (+0.059 to +0.101) | +0.027 (+0.003 to +0.049) | -0.021 (-0.033 to -0.007) |
| GBM minus GBM + Google | +0.029 (+0.016 to +0.044) | +0.010 (-0.006 to +0.028) | -0.014 (-0.025 to -0.003) |
| Google minus GBM + Google | -0.050 (-0.071 to -0.030) | -0.017 (-0.038 to +0.006) | +0.007 (-0.010 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 14.2% (12.2% to 16.3%) | 25.7% (22.8% to 27.8%) | 43.7% (40.9% to 47.2%) |
| GBM | 14.4% (12.5% to 16.6%) | 26.5% (23.6% to 28.9%) | 45.4% (42.4% to 48.1%) |
| Google | 14.5% (12.0% to 16.4%) | 25.3% (22.7% to 28.1%) | 43.5% (40.5% to 46.4%) |
| GBM + Google | 14.9% (12.8% to 17.1%) | 26.6% (23.5% to 28.9%) | 44.6% (41.8% to 47.7%) |
| GBM, same formula without Google | 14.4% (12.5% to 16.6%) | 26.5% (23.6% to 28.9%) | 45.4% (42.4% to 48.1%) |
| GBM, tables only | 13.9% (12.1% to 16.1%) | 25.4% (22.9% to 28.2%) | 43.8% (41.3% to 47.1%) |
| GBM told the facts by hand | 15.6% (13.4% to 17.8%) | 26.3% (24.0% to 29.2%) | 45.5% (42.5% to 48.2%) |
| Google, tables only | 14.1% (12.0% to 16.1%) | 25.8% (23.1% to 28.2%) | 43.7% (40.8% to 46.8%) |
| Average of GBM and Google | 15.8% (13.2% to 17.5%) | 26.9% (24.0% to 29.1%) | 44.3% (41.6% to 47.3%) |
| The product's past return rate | 13.7% (11.4% to 15.9%) | 23.2% (20.5% to 25.8%) | 40.5% (37.4% to 43.4%) |
| True odds (the ceiling) | 23.5% (21.9% to 25.0%) | 37.1% (35.1% to 39.0%) | 55.1% (53.2% to 57.0%) |

## Twin orders: 176, of 176 customers

27.3% (21.6% to 33.0%) came back. Saying that of every order would give a log loss of 0.586 (0.530 to 0.642).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.435 (0.330 to 0.524) | 0.555 (0.466 to 0.641) | 0.641 (0.530 to 0.745) | 9.4 (7.8 to 11.1) | -9.4 (-11.0 to -7.8) |
| GBM | 0.576 (0.476 to 0.659) | 0.605 (0.516 to 0.699) | 0.610 (0.509 to 0.705) | 8.2 (6.5 to 9.7) | -8.2 (-9.7 to -6.5) |
| Google | 0.582 (0.488 to 0.665) | 0.643 (0.555 to 0.737) | 0.631 (0.541 to 0.723) | 8.6 (7.0 to 12.3) | +7.5 (+4.1 to +11.0) |
| GBM + Google | 0.404 (0.274 to 0.516) | 0.590 (0.498 to 0.683) | 0.671 (0.546 to 0.785) | 14.7 (12.7 to 16.8) | -14.7 (-16.8 to -12.7) |
| GBM, same formula without Google | 0.576 (0.476 to 0.659) | 0.605 (0.516 to 0.699) | 0.636 (0.524 to 0.740) | 12.6 (10.8 to 14.3) | -12.6 (-14.3 to -10.8) |
| GBM, tables only | 0.448 (0.338 to 0.539) | 0.555 (0.468 to 0.644) | 0.643 (0.532 to 0.747) | 9.9 (8.3 to 11.5) | -9.9 (-11.4 to -8.3) |
| GBM told the facts by hand | 0.744 (0.669 to 0.802) | 0.657 (0.567 to 0.748) | 0.557 (0.475 to 0.635) | 3.1 (2.1 to 4.9) | -3.0 (-4.5 to -1.3) |
| Google, tables only | 0.471 (0.365 to 0.559) | 0.565 (0.470 to 0.657) | 0.630 (0.522 to 0.732) | 8.0 (6.5 to 9.8) | -8.0 (-9.7 to -6.3) |
| Average of GBM and Google | 0.624 (0.538 to 0.702) | 0.648 (0.561 to 0.747) | 0.568 (0.491 to 0.644) | 4.4 (2.9 to 7.0) | -0.3 (-2.6 to +2.0) |
| The product's past return rate | 0.409 (0.306 to 0.495) | 0.566 (0.482 to 0.645) | 0.632 (0.527 to 0.732) | 9.7 (7.9 to 11.4) | -9.7 (-11.4 to -7.9) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.770 (0.688 to 0.849) | 0.490 (0.412 to 0.571) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.141 (-0.194 to -0.094) | -0.049 (-0.088 to -0.012) | +0.031 (+0.013 to +0.050) |
| Regression minus Google | -0.147 (-0.271 to -0.028) | -0.088 (-0.193 to +0.007) | +0.009 (-0.099 to +0.119) |
| Regression minus GBM + Google | +0.031 (-0.045 to +0.114) | -0.035 (-0.093 to +0.019) | -0.030 (-0.062 to +0.000) |
| GBM minus Google | -0.006 (-0.110 to +0.096) | -0.039 (-0.130 to +0.046) | -0.022 (-0.119 to +0.074) |
| GBM minus GBM + Google | +0.172 (+0.107 to +0.250) | +0.014 (-0.035 to +0.066) | -0.061 (-0.099 to -0.024) |
| Google minus GBM + Google | +0.178 (+0.068 to +0.302) | +0.053 (-0.032 to +0.141) | -0.040 (-0.151 to +0.073) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.8% (7.4% to 13.1%) | 18.3% (13.7% to 22.1%) | 31.1% (25.9% to 34.2%) |
| GBM | 11.8% (9.4% to 14.0%) | 21.0% (17.6% to 25.0%) | 34.2% (29.9% to 39.6%) |
| Google | 6.6% (4.6% to 10.2%) | 16.5% (12.1% to 19.0%) | 30.0% (26.0% to 34.7%) |
| GBM + Google | 9.1% (6.6% to 12.4%) | 20.6% (16.2% to 23.4%) | 34.4% (29.0% to 38.1%) |
| GBM, same formula without Google | 11.8% (9.4% to 14.0%) | 21.0% (17.6% to 25.0%) | 34.2% (29.9% to 39.6%) |
| GBM, tables only | 10.2% (7.2% to 13.0%) | 17.9% (13.6% to 22.1%) | 30.2% (26.5% to 35.1%) |
| GBM told the facts by hand | 13.4% (11.1% to 14.6%) | 23.7% (20.2% to 25.9%) | 39.7% (36.0% to 42.7%) |
| Google, tables only | 10.7% (7.9% to 12.9%) | 19.8% (15.7% to 22.5%) | 31.1% (27.0% to 35.5%) |
| Average of GBM and Google | 11.5% (8.0% to 13.6%) | 17.5% (14.4% to 21.3%) | 31.6% (28.2% to 36.9%) |
| The product's past return rate | 8.8% (7.4% to 10.1%) | 16.4% (13.9% to 18.3%) | 28.1% (25.0% to 31.9%) |
| True odds (the ceiling) | 14.4% (13.2% to 15.4%) | 26.3% (24.5% to 28.1%) | 45.6% (42.9% to 48.1%) |

## Twins: 88 pairs, 71 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 71 | All pairs, 88 | The other customer told something that is no problem with this product, 43 | The other customer told only of something that is over, and said so (few), 12 | The other customer told only of somebody else's problem (few), 16 | The other customer told nothing on the subject (few), 17 |
|---|---|---|---|---|---|---|
| Regression | 59.2% (47.5% to 70.4%) | 53.4% (43.1% to 63.6%) | 62.8% (46.5% to 76.7%) | 66.7% (39.1% to 91.7%) | 43.8% (18.8% to 68.8%) | 29.4% (11.8% to 53.1%) |
| GBM | 74.7% (63.4% to 84.5%) | 69.3% (59.0% to 78.4%) | 72.1% (57.3% to 86.1%) | 83.3% (55.2% to 100.0%) | 75.0% (50.5% to 93.8%) | 47.1% (23.5% to 70.6%) |
| Google | 85.9% (76.0% to 93.0%) | 84.1% (75.0% to 90.9%) | 76.7% (62.3% to 88.4%) | 100.0% (75.8% to 100.0%) | 100.0% (80.6% to 100.0%) | 76.5% (52.7% to 94.1%) |
| GBM + Google | 57.8% (46.2% to 69.0%) | 51.1% (40.9% to 61.4%) | 58.1% (43.3% to 74.4%) | 75.0% (46.8% to 100.0%) | 43.8% (18.8% to 68.8%) | 23.5% (5.9% to 47.3%) |
| GBM, same formula without Google | 74.7% (63.4% to 84.5%) | 69.3% (59.0% to 78.4%) | 72.1% (57.3% to 86.1%) | 83.3% (55.2% to 100.0%) | 75.0% (50.5% to 93.8%) | 47.1% (23.5% to 70.6%) |
| GBM, tables only | 59.2% (47.5% to 70.4%) | 53.4% (43.1% to 63.6%) | 60.5% (44.2% to 74.4%) | 66.7% (39.1% to 91.7%) | 50.0% (25.0% to 75.0%) | 29.4% (11.8% to 53.1%) |
| GBM told the facts by hand | 94.4% (86.4% to 98.6%) | 90.9% (83.1% to 96.6%) | 97.7% (87.9% to 100.0%) | 75.0% (46.8% to 100.0%) | 100.0% (80.6% to 100.0%) | 76.5% (52.7% to 94.1%) |
| Google, tables only | 63.4% (51.8% to 74.7%) | 55.7% (45.3% to 65.9%) | 58.1% (43.3% to 74.4%) | 83.3% (55.2% to 100.0%) | 62.5% (37.5% to 81.5%) | 23.5% (5.9% to 47.3%) |
| Average of GBM and Google | 90.1% (81.0% to 95.8%) | 85.2% (76.3% to 92.0%) | 83.7% (70.0% to 93.0%) | 100.0% (75.8% to 100.0%) | 100.0% (80.6% to 100.0%) | 64.7% (41.2% to 88.2%) |
| The product's past return rate | 50.0% (38.7% to 61.3%) | 50.0% (39.8% to 60.2%) | 50.0% (35.7% to 64.3%) | 50.0% (25.4% to 74.6%) | 50.0% (28.0% to 72.0%) | 50.0% (28.5% to 71.5%) |
| True odds (the ceiling) | 98.6% (92.4% to 100.0%) | 98.9% (93.8% to 100.0%) | 97.7% (87.9% to 100.0%) | 100.0% (75.8% to 100.0%) | 100.0% (80.6% to 100.0%) | 100.0% (81.6% to 100.0%) |
| Google, no photos | 84.5% (74.4% to 93.0%) | 77.3% (67.5% to 85.3%) | 74.4% (58.1% to 86.1%) | 100.0% (75.8% to 100.0%) | 100.0% (80.6% to 100.0%) | 47.1% (23.5% to 70.6%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.7% (39.3% to 62.0%) | 50.6% (40.3% to 60.8%) |
| More returns refused | 50.0% (38.7% to 61.3%) | 50.0% (39.8% to 60.2%) |
| More text by the customer, clearly above 50% | 64.8% (53.2% to 76.1%) | 61.9% (51.5% to 71.6%) |
| More conversations | 50.0% (38.7% to 61.3%) | 49.4% (39.2% to 59.7%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told (few) | 22 | 0.83 (0.60 to 0.94) | 0.88 (0.66 to 0.95) | 0.46 (0.03 to 0.78) | 0.77 (0.47 to 0.88) |
| Runs into something told in words only (few) | 19 | 0.82 (0.53 to 0.96) | 0.85 (0.62 to 0.96) | 0.36 (-0.14 to 0.75) | 0.74 (0.36 to 0.89) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| Runs into something never told (few) | 28 | 0.72 (0.44 to 0.90) | 0.74 (0.45 to 0.90) | 0.72 (0.41 to 0.89) | 0.74 (0.47 to 0.90) |
| Runs into nothing | 958 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.86) | 0.75 (0.72 to 0.78) | 0.82 (0.80 to 0.84) |
| False lead: told, but said to be over, or no problem here | 81 | 0.90 (0.81 to 0.95) | 0.90 (0.80 to 0.95) | 0.79 (0.66 to 0.87) | 0.88 (0.78 to 0.93) |
| Last contact by email | 354 | 0.83 (0.78 to 0.86) | 0.84 (0.80 to 0.87) | 0.76 (0.71 to 0.81) | 0.81 (0.76 to 0.84) |
| Last contact by chat | 256 | 0.77 (0.71 to 0.83) | 0.80 (0.74 to 0.85) | 0.75 (0.68 to 0.80) | 0.78 (0.72 to 0.83) |
| Last contact by phone | 398 | 0.84 (0.81 to 0.87) | 0.86 (0.83 to 0.88) | 0.76 (0.71 to 0.80) | 0.82 (0.78 to 0.85) |
| 1 conversation | 175 | 0.74 (0.65 to 0.81) | 0.77 (0.69 to 0.83) | 0.72 (0.63 to 0.79) | 0.76 (0.68 to 0.82) |
| 2 or 3 conversations | 277 | 0.86 (0.82 to 0.89) | 0.86 (0.82 to 0.89) | 0.80 (0.74 to 0.84) | 0.84 (0.80 to 0.87) |
| 4 to 7 conversations | 290 | 0.78 (0.72 to 0.83) | 0.81 (0.76 to 0.86) | 0.71 (0.64 to 0.78) | 0.77 (0.72 to 0.82) |
| 8 or more conversations | 266 | 0.86 (0.82 to 0.89) | 0.87 (0.83 to 0.90) | 0.78 (0.73 to 0.83) | 0.83 (0.78 to 0.87) |
| Was denied a return before | 187 | 0.84 (0.78 to 0.89) | 0.86 (0.80 to 0.90) | 0.75 (0.66 to 0.81) | 0.82 (0.76 to 0.87) |
| Told the shop a fact while being denied a return (few) | 1 | - | - | - | - |
| Never denied a return | 821 | 0.81 (0.78 to 0.84) | 0.83 (0.80 to 0.85) | 0.76 (0.72 to 0.79) | 0.80 (0.77 to 0.83) |
| Had an approved return that was never sent | 223 | 0.79 (0.72 to 0.85) | 0.83 (0.76 to 0.88) | 0.78 (0.71 to 0.83) | 0.81 (0.74 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent | 785 | 0.82 (0.80 to 0.85) | 0.84 (0.82 to 0.86) | 0.75 (0.72 to 0.78) | 0.81 (0.78 to 0.83) |
| Customer for less than a year | 126 | 0.76 (0.65 to 0.83) | 0.77 (0.68 to 0.84) | 0.68 (0.57 to 0.78) | 0.73 (0.62 to 0.81) |
| Customer for a year or more | 882 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.87) | 0.77 (0.74 to 0.80) | 0.82 (0.79 to 0.84) |
| On sale for less than 3 months | 70 | 0.77 (0.64 to 0.86) | 0.80 (0.70 to 0.87) | 0.66 (0.50 to 0.80) | 0.75 (0.59 to 0.85) |
| On sale for 3 months or more | 938 | 0.82 (0.79 to 0.84) | 0.84 (0.81 to 0.86) | 0.76 (0.73 to 0.79) | 0.81 (0.78 to 0.84) |
| No photo in any conversation | 632 | 0.81 (0.77 to 0.84) | 0.83 (0.79 to 0.85) | 0.74 (0.69 to 0.78) | 0.80 (0.76 to 0.83) |
| At least one photo | 376 | 0.83 (0.79 to 0.86) | 0.85 (0.81 to 0.88) | 0.78 (0.73 to 0.82) | 0.82 (0.78 to 0.86) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 80 | 81.2% (71.3% to 88.8%) | 61 | 90.2% (80.2% to 96.7%) | 80.3% (68.7% to 90.2%) |
| told by photo only (few) | 26 | 26.9% (11.4% to 46.2%) | 25 | 68.0% (48.0% to 84.0%) | 44.0% (24.0% to 64.0%) |
| told in words and by photo (few) | 4 | 50.0% | 2 | 100.0% | 50.0% |
| never told (few) | 28 | 3.6% (0.0% to 17.7%) | 0 | - | - |
| told less than 3 months ago (few) | 9 | 66.7% | 1 | 100.0% | 0.0% |
| told 3 to 12 months ago (few) | 24 | 70.8% (50.0% to 87.5%) | 21 | 81.0% (60.0% to 95.2%) | 52.4% (32.4% to 71.7%) |
| told 1 to 2 years ago (few) | 23 | 65.2% (44.9% to 82.6%) | 19 | 89.5% (68.6% to 100.0%) | 89.5% (68.6% to 100.0%) |
| told more than 2 years ago | 54 | 66.7% (53.4% to 79.6%) | 47 | 83.0% (69.9% to 93.6%) | 70.2% (55.3% to 83.0%) |
| told by email | 45 | 66.7% (52.1% to 80.0%) | 38 | 81.6% (66.6% to 94.7%) | 71.0% (55.2% to 84.2%) |
| told by chat | 31 | 54.8% (37.8% to 71.0%) | 25 | 80.0% (60.9% to 96.0%) | 56.0% (36.0% to 76.0%) |
| told by phone | 34 | 79.4% (63.2% to 91.2%) | 25 | 92.0% (75.0% to 100.0%) | 80.0% (60.9% to 92.0%) |
| told no fact while being denied a return | 109 | 67.0% (57.7% to 75.2%) | 87 | 83.9% (74.7% to 90.8%) | 69.0% (58.6% to 78.2%) |
| told a fact while being denied a return (few) | 1 | 100.0% | 1 | 100.0% | 100.0% |
| told no fact about a return approved but never sent | 109 | 67.0% (57.7% to 76.1%) | 87 | 83.9% (74.8% to 90.8%) | 69.0% (58.6% to 78.2%) |
| told a fact about a return approved but never sent (few) | 1 | 100.0% | 1 | 100.0% | 100.0% |
| 1 conversation (few) | 20 | 60.0% (38.7% to 80.0%) | 17 | 82.3% (59.0% to 100.0%) | 70.6% (46.9% to 88.2%) |
| 2 or 3 conversations | 36 | 75.0% (58.9% to 88.9%) | 31 | 77.4% (60.2% to 90.3%) | 64.5% (46.9% to 80.7%) |
| 4 to 7 conversations | 33 | 60.6% (42.4% to 75.8%) | 27 | 88.9% (71.9% to 100.0%) | 77.8% (59.2% to 92.6%) |
| 8 or more conversations (few) | 21 | 71.4% (50.0% to 86.2%) | 13 | 92.3% (66.7% to 100.0%) | 61.5% (30.8% to 84.6%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 11 | 45.5% (18.2% to 72.7%) | 9 | 88.9% | 77.8% | 3 | 0.0% |
| iphone_home (few) | 8 | 100.0% | 6 | 100.0% | 100.0% | 9 | 0.0% |
| orders_to_compare (few) | 8 | 0.0% | 5 | 100.0% | 80.0% | 14 | 0.0% (0.0% to 21.5%) |
| hates_assembly (few) | 7 | 57.1% | 6 | 66.7% | 66.7% | 0 | - |
| wide_feet (few) | 7 | 100.0% | 5 | 100.0% | 80.0% | 3 | 0.0% |
| sleeps_hot (few) | 5 | 100.0% | 4 | 100.0% | 100.0% | 1 | 0.0% |
| big_dog (few) | 4 | 100.0% | 4 | 75.0% | 100.0% | 2 | 0.0% |
| no_apps (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 1 | 0.0% |
| one_event (few) | 4 | 0.0% | 4 | 75.0% | 50.0% | 0 | - |
| tiny_counter (few) | 4 | 100.0% | 4 | 75.0% | 25.0% | 7 | 0.0% |
| android_home (few) | 3 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| between_sizes (few) | 3 | 66.7% | 2 | 50.0% | 50.0% | 7 | 0.0% |
| helps_parent (few) | 3 | 0.0% | 3 | 66.7% | 33.3% | 7 | 0.0% |
| low_sugar (few) | 3 | 33.3% | 0 | - | - | 1 | 0.0% |
| no_plastic_food (few) | 3 | 100.0% | 3 | 100.0% | 66.7% | 1 | 0.0% |
| petite (few) | 3 | 33.3% | 1 | 100.0% | 100.0% | 12 | 0.0% (0.0% to 24.2%) |
| small_hands (few) | 3 | 66.7% | 3 | 33.3% | 66.7% | 1 | 0.0% |
| wool_itch (few) | 3 | 100.0% | 2 | 100.0% | 0.0% | 6 | 0.0% |
| fragrance_sensitive (few) | 2 | 100.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| induction_hob (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 1 | 0.0% |
| nickel_allergy (few) | 2 | 100.0% | 2 | 50.0% | 50.0% | 3 | 0.0% |
| no_drilling (few) | 2 | 100.0% | 2 | 100.0% | 50.0% | 3 | 0.0% |
| no_outdoor_space (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 0.0% |
| partner_vetoes (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 8 | 0.0% |
| vegan (few) | 2 | 100.0% | 0 | - | - | 4 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| gluten_free (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| hates_synthetics (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 13 | 15.4% (0.0% to 42.2%) |
| heavy_chewer (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 3 | 0.0% |
| mouthing_toddler (few) | 1 | 0.0% | 1 | 100.0% | 100.0% | 2 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 2 | 0.0% |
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
| everyday | 969 | 22 | 0.940 (0.871 to 0.988) | 63.6% (40.9% to 86.4%) | 0.6% (0.2% to 1.4%) |
| twins | 176 | 88 | 0.885 (0.830 to 0.928) | 68.2% (57.9% to 77.3%) | 3.4% (0.0% to 9.6%) |

### What the photos add

Everyday orders with a photo in view, 375: ranking score 0.781 (0.736 to 0.821) with photos, 0.786 (0.740 to 0.824) without, difference -0.005 (-0.017 to +0.007).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 61 | 90.2% (80.2% to 96.7%) | 90.2% (80.2% to 96.7%) | +0.0 (-4.8 to +4.8) |
| told by photo only (few) | 25 | 68.0% (48.0% to 84.0%) | 44.0% (24.0% to 64.0%) | +24.0 (+3.5 to +44.0) |
| told in words and by photo (few) | 2 | 100.0% | 100.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 28 | 17 | -0.28 (-0.51 to -0.06) | -0.16 (-0.35 to +0.03) | -0.24 (-0.44 to -0.06) |
| twins, over or somebody else's, against all others | 28 | 60 | -0.32 (-0.56 to -0.10) | -0.16 (-0.35 to +0.03) | -0.23 (-0.43 to -0.04) |
| twins, over | 12 | 17 | -0.44 (-0.78 to -0.15) | -0.24 (-0.45 to -0.02) | -0.35 (-0.56 to -0.14) |
| twins, somebody else's | 16 | 17 | -0.18 (-0.46 to +0.07) | -0.11 (-0.36 to +0.13) | -0.17 (-0.41 to +0.08) |
| twins, no problem with this product | 43 | 17 | +0.04 (-0.21 to +0.34) | -0.01 (-0.21 to +0.19) | -0.02 (-0.22 to +0.16) |
| everyday, any | 70 | 849 | +0.21 (+0.08 to +0.34) | +0.08 (-0.04 to +0.21) | +0.09 (-0.04 to +0.22) |
| everyday, over | 0 | 849 | - | - | - |
| everyday, no problem with this product | 70 | 849 | +0.21 (+0.08 to +0.34) | +0.08 (-0.04 to +0.21) | +0.09 (-0.04 to +0.22) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 1,184 | 0 | 0 | 7,953,898 | 5,257 | 41,484 | 0.63 |
| test | tables | 1,185 | 0 | 0 | 4,794,111 | 3,246 | 22,357 | 0.47 |
| test | no_photos | 443 | 0 | 0 | 3,724,800 | 7,375 | 39,844 | 0.57 |
| past | messy | 581 | 0 | 0 | 2,524,880 | 3,274 | 26,266 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KSW64QEAMMW | High-Speed Blender, 64 oz | 12% | 18% | 54% | 10% | 36% | no |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 16% | 71% | yes |
| Twins: told something that is no problem with this product | KBT6XSVGKGM | Indoor Herb Garden Kit with Grow Light | 27% | 25% | 22% | 15% | 23% | no |
| Twins: told only old news or somebody else's problem | K93ZBJBVXJ2 | Fleece Donut Dog Bed, 30 in | 11% | 10% | 16% | 9% | 6% | no |
| Twins: told nothing on the subject | KESP6929SBM | Arc Floor Lamp with Marble Base | 13% | 10% | 18% | 11% | 8% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 21% | 70% | yes |
| Everyday: runs into something a photo showed | K2ZQ2PHW4RT | Women's Satin Pajama Set, Notch Collar | 9% | 11% | 9% | 8% | 27% | yes |
| Everyday: runs into something never told | K5N6VMXJBBE | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 18% | 54% | yes |
| Everyday: a false lead | K4JYC42MPBR | Men's Corduroy Overshirt | 15% | 16% | 12% | 12% | 10% | no |
| Everyday: runs into nothing and came back | KC2GW7ERS4A | Kids' Merino Base Layer Set | 26% | 22% | 18% | 14% | 14% | yes |
| Everyday: runs into nothing and was kept | KWEWYYARSRJ | 0.7 cu ft Microwave, 700 W | 10% | 9% | 11% | 9% | 4% | no |
| All test orders: the customer told a fact while being denied a return | KR9Z4YCDCWS | Men's Side-Elastic Relaxed Pants | 20% | 23% | 38% | 13% | 27% | no |
