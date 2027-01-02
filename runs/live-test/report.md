# Report: live-test

> **PROVISIONAL: 15,986 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 8,186 of 9,410 past orders.**

Made 2027-01-02 12:07 UTC from 15,986 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.088 to -0.075), n = 13,613 of 4,323 customers<br>What M1 can show is limited: 265 of these orders (1.9% (1.7% to 2.2%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.011 to 0.016) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.081 (-0.088 to -0.075), n = 13,613 of 4,323 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 13,613 of 4,323 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.004 to +0.002). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.028 to -0.020), n = 13,613 of 4,323 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 84.6% (82.2% to 86.9%), n = 937<br>Google minus GBM, hard twins: right twins +6.6 (+3.6 to +9.7) points, n = 937<br>Hard pairs whose other customer told of something harmless here, 606: Google 82.7% (79.5% to 85.6%), GBM 75.7% (72.2% to 79.0%).<br>Hard pairs whose other customer told of something over, and said so, 162: Google 89.5% (83.8% to 94.4%), GBM 81.5% (74.8% to 87.6%).<br>Of these, an agent answered that it does not stand in the way, 83: Google 87.9% (79.2% to 94.0%), GBM 75.9% (65.7% to 84.3%).<br>Of these, an agent did not answer that it does not stand in the way, 79: Google 91.1% (82.8% to 96.2%), GBM 87.3% (78.2% to 93.7%).<br>Hard pairs whose other customer told of somebody else's problem, 169: Google 87.0% (81.1% to 91.7%), GBM 82.8% (76.4% to 88.2%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (3.1 to 3.6) points, n = 13,613 of 4,323 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+3.1 to +3.6) points, n = 13,613 of 4,323 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 74.5% (67.2% to 80.9%), n = 157<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 58.0% (49.7% to 65.6%), n = 157<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +16.6 (+10.2 to +22.9) points, n = 157<br>With photos Google finds the right customer more often than chance and more often than without them. That does not show that it understood the pictures: two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 157 pairs: 74.5% (67.2% to 80.9%) with photos, 58.0% (49.7% to 65.6%) without. The photos move Google from the wrong customer to the right one in 28 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 109 pairs remain without the 48 in which a customer's words describe another view than the picture: 76.1% (67.3% to 83.5%) with photos, 57.8% (48.4% to 67.0%) without. The photos move Google from the wrong customer to the right one in 21 pairs and from the right one to the wrong one in 1.<br>All 171 hard pairs told by photo only: 75.4% (68.5% to 81.9%) with photos, 58.5% (50.9% to 66.1%) without. The photos move Google from the wrong customer to the right one in 31 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.1% (46.6% to 61.4%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.037 (-0.049 to 0.123), n = 249 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 13,613 of 4,323 customers<br>The gain is too small to matter. |

## Everyday orders: 13,613, of 4,323 customers

Orders of one customer are alike, so they tell as much as 7,058 independent orders would about the true odds, and as 11,649 about what came back.

13.9% (13.3% to 14.5%) came back. Saying that of every order would give a log loss of 0.404 (0.392 to 0.415).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.829 (0.821 to 0.836) | 0.744 (0.732 to 0.756) | 0.356 (0.345 to 0.366) | 0.4 (0.2 to 0.6) | +0.3 (+0.1 to +0.6) |
| GBM | 0.837 (0.830 to 0.844) | 0.749 (0.737 to 0.760) | 0.354 (0.343 to 0.364) | 0.5 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google | 0.756 (0.747 to 0.765) | 0.724 (0.711 to 0.736) | 0.373 (0.363 to 0.384) | 3.4 (3.1 to 3.6) | +3.4 (+3.1 to +3.6) |
| GBM + Google | 0.836 (0.829 to 0.844) | 0.749 (0.737 to 0.760) | 0.354 (0.343 to 0.364) | 0.5 (0.3 to 0.7) | +0.1 (-0.2 to +0.3) |
| GBM, same formula without Google | 0.837 (0.830 to 0.844) | 0.749 (0.737 to 0.760) | 0.354 (0.343 to 0.364) | 0.4 (0.2 to 0.6) | +0.1 (-0.2 to +0.3) |
| GBM, tables only | 0.837 (0.830 to 0.845) | 0.747 (0.735 to 0.758) | 0.355 (0.344 to 0.365) | 0.4 (0.3 to 0.7) | +0.3 (+0.1 to +0.6) |
| GBM told the facts by hand | 0.839 (0.831 to 0.846) | 0.752 (0.740 to 0.763) | 0.352 (0.341 to 0.362) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.5) |
| Google, tables only | 0.780 (0.770 to 0.789) | 0.727 (0.715 to 0.739) | 0.365 (0.353 to 0.375) | 1.2 (1.0 to 1.4) | +1.1 (+0.9 to +1.4) |
| Average of GBM and Google | 0.813 (0.805 to 0.821) | 0.741 (0.729 to 0.753) | 0.359 (0.348 to 0.369) | 1.8 (1.6 to 2.0) | +1.8 (+1.6 to +2.0) |
| The product's past return rate | 0.766 (0.755 to 0.775) | 0.720 (0.709 to 0.732) | 0.366 (0.355 to 0.377) | 0.3 (0.2 to 0.6) | +0.1 (-0.1 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.809 (0.798 to 0.820) | 0.314 (0.303 to 0.324) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.011 to -0.006) | -0.005 (-0.007 to -0.003) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.072 (+0.066 to +0.079) | +0.020 (+0.014 to +0.027) | -0.018 (-0.021 to -0.014) |
| Regression minus GBM + Google | -0.008 (-0.010 to -0.006) | -0.005 (-0.008 to -0.003) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.081 (+0.075 to +0.088) | +0.025 (+0.019 to +0.032) | -0.019 (-0.023 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | -0.000 (-0.001 to +0.001) | +0.000 (-0.000 to +0.000) |
| Google minus GBM + Google | -0.080 (-0.086 to -0.074) | -0.025 (-0.031 to -0.020) | +0.019 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.3% to 16.6%) | 28.2% (27.4% to 29.0%) | 46.5% (45.6% to 47.3%) |
| GBM | 16.5% (15.9% to 17.2%) | 28.7% (27.9% to 29.5%) | 47.3% (46.4% to 48.1%) |
| Google | 14.4% (13.7% to 15.0%) | 25.9% (25.1% to 26.8%) | 43.9% (42.9% to 44.7%) |
| GBM + Google | 16.6% (15.9% to 17.2%) | 28.8% (28.0% to 29.6%) | 47.4% (46.5% to 48.2%) |
| GBM, same formula without Google | 16.5% (15.9% to 17.2%) | 28.7% (27.9% to 29.5%) | 47.3% (46.4% to 48.1%) |
| GBM, tables only | 16.2% (15.5% to 16.8%) | 28.4% (27.6% to 29.2%) | 46.8% (46.0% to 47.7%) |
| GBM told the facts by hand | 16.9% (16.3% to 17.5%) | 29.0% (28.2% to 29.8%) | 47.5% (46.7% to 48.3%) |
| Google, tables only | 14.8% (14.2% to 15.5%) | 26.5% (25.6% to 27.3%) | 44.3% (43.4% to 45.2%) |
| Average of GBM and Google | 16.0% (15.3% to 16.6%) | 27.8% (27.0% to 28.6%) | 46.2% (45.3% to 47.1%) |
| The product's past return rate | 13.0% (12.4% to 13.6%) | 24.1% (23.4% to 24.9%) | 42.8% (41.8% to 43.7%) |
| True odds (the ceiling) | 25.0% (24.5% to 25.4%) | 39.0% (38.3% to 39.6%) | 56.5% (55.9% to 57.1%) |

## Twin orders: 2,373, of 2,373 customers

25.4% (23.7% to 27.2%) came back. Saying that of every order would give a log loss of 0.567 (0.549 to 0.586).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.533 (0.507 to 0.557) | 0.644 (0.620 to 0.668) | 0.574 (0.545 to 0.606) | 8.7 (8.3 to 9.2) | -8.6 (-9.1 to -8.2) |
| GBM | 0.669 (0.647 to 0.688) | 0.682 (0.657 to 0.707) | 0.543 (0.516 to 0.571) | 6.9 (6.5 to 7.3) | -6.9 (-7.3 to -6.5) |
| Google | 0.653 (0.630 to 0.673) | 0.660 (0.636 to 0.685) | 0.611 (0.587 to 0.636) | 8.9 (8.2 to 9.7) | +8.4 (+7.5 to +9.3) |
| GBM + Google | 0.708 (0.689 to 0.726) | 0.693 (0.668 to 0.717) | 0.533 (0.508 to 0.560) | 6.1 (5.7 to 6.5) | -6.1 (-6.5 to -5.7) |
| GBM, same formula without Google | 0.669 (0.647 to 0.688) | 0.682 (0.657 to 0.707) | 0.544 (0.517 to 0.573) | 7.1 (6.7 to 7.5) | -7.1 (-7.5 to -6.7) |
| GBM, tables only | 0.539 (0.512 to 0.563) | 0.641 (0.616 to 0.664) | 0.577 (0.548 to 0.608) | 8.9 (8.6 to 9.4) | -8.9 (-9.4 to -8.5) |
| GBM told the facts by hand | 0.795 (0.780 to 0.809) | 0.724 (0.698 to 0.747) | 0.506 (0.484 to 0.528) | 1.8 (1.4 to 2.2) | -1.7 (-2.2 to -1.3) |
| Google, tables only | 0.519 (0.491 to 0.545) | 0.634 (0.609 to 0.658) | 0.578 (0.549 to 0.607) | 7.6 (7.1 to 8.2) | -7.0 (-7.4 to -6.5) |
| Average of GBM and Google | 0.706 (0.686 to 0.724) | 0.680 (0.655 to 0.704) | 0.530 (0.510 to 0.552) | 2.9 (2.4 to 3.5) | +0.8 (+0.2 to +1.3) |
| The product's past return rate | 0.489 (0.462 to 0.514) | 0.625 (0.601 to 0.649) | 0.583 (0.553 to 0.615) | 9.2 (8.7 to 9.6) | -9.2 (-9.6 to -8.7) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.782 (0.761 to 0.804) | 0.466 (0.443 to 0.490) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.135 (-0.149 to -0.123) | -0.038 (-0.049 to -0.028) | +0.032 (+0.025 to +0.038) |
| Regression minus Google | -0.119 (-0.147 to -0.092) | -0.016 (-0.041 to +0.009) | -0.037 (-0.067 to -0.008) |
| Regression minus GBM + Google | -0.175 (-0.190 to -0.162) | -0.049 (-0.062 to -0.037) | +0.041 (+0.034 to +0.049) |
| GBM minus Google | +0.016 (-0.008 to +0.040) | +0.022 (-0.000 to +0.044) | -0.069 (-0.095 to -0.042) |
| GBM minus GBM + Google | -0.040 (-0.044 to -0.035) | -0.011 (-0.015 to -0.007) | +0.010 (+0.007 to +0.012) |
| Google minus GBM + Google | -0.056 (-0.077 to -0.034) | -0.033 (-0.052 to -0.014) | +0.078 (+0.053 to +0.102) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.6% (8.1% to 9.7%) | 17.6% (16.5% to 18.6%) | 31.3% (30.1% to 32.5%) |
| GBM | 10.2% (9.5% to 10.9%) | 19.7% (18.9% to 20.7%) | 35.9% (34.5% to 36.9%) |
| Google | 8.5% (7.9% to 9.2%) | 17.0% (16.1% to 17.9%) | 31.8% (30.7% to 33.1%) |
| GBM + Google | 10.5% (9.9% to 11.3%) | 20.2% (19.2% to 21.1%) | 36.7% (35.6% to 37.8%) |
| GBM, same formula without Google | 10.2% (9.5% to 10.9%) | 19.7% (18.9% to 20.7%) | 35.9% (34.5% to 36.9%) |
| GBM, tables only | 8.8% (8.1% to 9.6%) | 17.0% (16.1% to 18.2%) | 31.7% (30.4% to 32.9%) |
| GBM told the facts by hand | 11.9% (11.3% to 12.5%) | 22.6% (21.8% to 23.4%) | 39.8% (38.7% to 40.8%) |
| Google, tables only | 8.5% (7.8% to 9.3%) | 16.9% (15.8% to 17.9%) | 31.6% (30.4% to 32.9%) |
| Average of GBM and Google | 11.0% (10.3% to 11.6%) | 19.5% (18.7% to 20.6%) | 34.0% (32.9% to 35.2%) |
| The product's past return rate | 8.7% (8.2% to 9.1%) | 16.5% (15.9% to 17.2%) | 30.1% (29.1% to 31.1%) |
| True odds (the ceiling) | 14.6% (14.2% to 15.0%) | 26.6% (25.9% to 27.1%) | 46.1% (45.3% to 46.9%) |

## Twins: 1,186 pairs, 937 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 937 | All pairs, 1,186 | The other customer told something that is no problem with this product, 606 | The other customer told only of something that is over, and said so, 162 | The other customer told only of somebody else's problem, 169 | The other customer told nothing on the subject, 249 |
|---|---|---|---|---|---|---|
| Regression | 52.5% (49.3% to 55.9%) | 50.2% (47.4% to 53.1%) | 50.8% (46.5% to 54.9%) | 53.1% (45.4% to 60.6%) | 58.0% (50.4% to 65.2%) | 41.8% (35.7% to 48.0%) |
| GBM | 78.0% (75.2% to 80.7%) | 74.5% (72.0% to 77.0%) | 75.7% (72.2% to 79.4%) | 81.5% (74.8% to 87.6%) | 82.8% (76.4% to 88.2%) | 61.5% (55.0% to 67.5%) |
| Google | 84.6% (82.2% to 86.9%) | 84.8% (82.7% to 86.8%) | 82.7% (79.5% to 85.6%) | 89.5% (83.8% to 94.4%) | 87.0% (81.1% to 91.7%) | 85.5% (80.6% to 90.0%) |
| GBM + Google | 85.1% (82.6% to 87.3%) | 83.2% (81.0% to 85.3%) | 83.3% (80.2% to 86.3%) | 87.0% (81.0% to 92.0%) | 89.3% (83.8% to 93.5%) | 76.3% (70.7% to 81.9%) |
| GBM, same formula without Google | 78.0% (75.2% to 80.7%) | 74.5% (72.0% to 77.0%) | 75.7% (72.2% to 79.4%) | 81.5% (74.8% to 87.6%) | 82.8% (76.4% to 88.2%) | 61.5% (55.0% to 67.5%) |
| GBM, tables only | 53.0% (49.8% to 56.2%) | 50.1% (47.2% to 52.9%) | 50.2% (46.0% to 54.1%) | 56.2% (48.5% to 63.6%) | 60.4% (52.8% to 67.5%) | 39.0% (32.9% to 45.1%) |
| GBM told the facts by hand | 93.6% (91.8% to 95.2%) | 93.8% (92.3% to 95.1%) | 96.7% (95.0% to 98.0%) | 77.2% (70.1% to 83.4%) | 98.2% (94.9% to 100.0%) | 94.8% (91.3% to 97.2%) |
| Google, tables only | 53.0% (49.8% to 56.2%) | 51.3% (48.5% to 54.3%) | 49.5% (45.4% to 53.5%) | 61.1% (53.4% to 69.1%) | 58.0% (50.3% to 65.2%) | 45.0% (38.6% to 51.2%) |
| Average of GBM and Google | 87.2% (84.9% to 89.2%) | 86.5% (84.5% to 88.4%) | 85.3% (82.3% to 88.1%) | 90.7% (85.3% to 95.1%) | 90.5% (85.2% to 94.7%) | 83.9% (78.9% to 88.3%) |
| The product's past return rate | 50.0% (46.8% to 53.2%) | 50.0% (47.2% to 52.8%) | 50.0% (46.0% to 54.0%) | 50.0% (42.4% to 57.6%) | 50.0% (42.5% to 57.5%) | 50.0% (43.8% to 56.2%) |
| True odds (the ceiling) | 98.2% (97.1% to 99.0%) | 98.3% (97.4% to 99.0%) | 98.5% (97.2% to 99.3%) | 99.4% (96.6% to 100.0%) | 95.9% (91.7% to 98.2%) | 98.8% (96.5% to 100.0%) |
| Google, no photos | 81.6% (79.0% to 84.2%) | 81.2% (78.9% to 83.5%) | 79.0% (75.6% to 82.2%) | 88.9% (83.1% to 93.8%) | 84.0% (77.8% to 89.3%) | 79.5% (74.1% to 84.3%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (47.0% to 53.3%) | 50.1% (47.2% to 52.9%) |
| More returns refused | 50.0% (46.8% to 53.2%) | 50.1% (47.2% to 52.9%) |
| More text by the customer | 50.2% (47.0% to 53.4%) | 50.0% (47.2% to 52.9%) |
| More conversations | 49.6% (46.4% to 52.8%) | 49.5% (46.7% to 52.4%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 265 | 0.69 (0.60 to 0.76) | 0.71 (0.63 to 0.78) | 0.35 (0.23 to 0.46) | 0.72 (0.64 to 0.79) |
| Runs into something told in words only | 212 | 0.70 (0.59 to 0.78) | 0.71 (0.61 to 0.79) | 0.29 (0.13 to 0.41) | 0.72 (0.61 to 0.79) |
| Runs into something told by photo only (few) | 12 | 0.52 (-0.08 to 0.81) | 0.67 (0.14 to 0.85) | 0.30 (-0.46 to 0.85) | 0.62 (0.05 to 0.83) |
| Runs into something told in words and by photo | 41 | 0.69 (0.45 to 0.85) | 0.75 (0.55 to 0.89) | 0.58 (0.36 to 0.73) | 0.77 (0.58 to 0.90) |
| Runs into something never told | 348 | 0.74 (0.68 to 0.80) | 0.75 (0.69 to 0.80) | 0.68 (0.61 to 0.74) | 0.75 (0.68 to 0.80) |
| Runs into nothing | 13,000 | 0.83 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 1,132 | 0.85 (0.83 to 0.88) | 0.86 (0.83 to 0.88) | 0.73 (0.69 to 0.76) | 0.85 (0.83 to 0.87) |
| Last contact by email | 4,818 | 0.83 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by chat | 3,358 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by phone | 5,437 | 0.83 (0.82 to 0.85) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| 1 conversation | 2,323 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.76) | 0.79 (0.77 to 0.81) |
| 2 or 3 conversations | 3,652 | 0.82 (0.81 to 0.84) | 0.83 (0.81 to 0.84) | 0.76 (0.74 to 0.78) | 0.82 (0.81 to 0.84) |
| 4 to 7 conversations | 3,934 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| 8 or more conversations | 3,704 | 0.86 (0.85 to 0.87) | 0.87 (0.86 to 0.88) | 0.77 (0.76 to 0.79) | 0.87 (0.86 to 0.88) |
| Was denied a return before | 2,734 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.74 (0.72 to 0.77) | 0.84 (0.82 to 0.86) |
| Told the shop a fact while being denied a return | 57 | 0.67 (0.47 to 0.80) | 0.77 (0.59 to 0.87) | 0.55 (0.28 to 0.73) | 0.77 (0.60 to 0.87) |
| Never denied a return | 10,879 | 0.83 (0.82 to 0.83) | 0.84 (0.83 to 0.84) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.84) |
| Had an approved return that was never sent | 2,785 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.76 to 0.79) | 0.85 (0.83 to 0.86) |
| Told the shop a fact about a return approved but never sent (few) | 25 | 0.74 (0.33 to 0.93) | 0.79 (0.45 to 0.94) | 0.79 (0.43 to 0.95) | 0.80 (0.48 to 0.95) |
| No approved return left unsent | 10,828 | 0.83 (0.82 to 0.83) | 0.83 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| Customer for less than a year | 1,733 | 0.76 (0.74 to 0.79) | 0.77 (0.74 to 0.79) | 0.72 (0.69 to 0.75) | 0.77 (0.74 to 0.79) |
| Customer for a year or more | 11,880 | 0.84 (0.83 to 0.84) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.84 to 0.85) |
| On sale for less than 3 months | 822 | 0.69 (0.65 to 0.73) | 0.72 (0.68 to 0.75) | 0.60 (0.55 to 0.65) | 0.71 (0.67 to 0.75) |
| On sale for 3 months or more | 12,791 | 0.84 (0.83 to 0.84) | 0.84 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 8,362 | 0.82 (0.81 to 0.83) | 0.82 (0.81 to 0.83) | 0.75 (0.74 to 0.76) | 0.82 (0.81 to 0.83) |
| At least one photo | 5,251 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 1,095 | 74.6% (71.8% to 77.3%) | 900 | 86.9% (84.5% to 89.0%) | 81.1% (78.4% to 83.6%) |
| told by photo only | 251 | 45.4% (39.3% to 52.2%) | 240 | 75.8% (70.0% to 80.8%) | 48.3% (41.7% to 54.6%) |
| told in words and by photo | 86 | 81.4% (71.9% to 89.4%) | 46 | 91.3% (79.7% to 97.8%) | 82.6% (69.3% to 93.5%) |
| never told | 338 | 1.5% (0.3% to 3.4%) | 0 | - | - |
| told less than 3 months ago | 106 | 63.2% (53.3% to 72.9%) | 58 | 89.7% (79.2% to 96.5%) | 75.9% (63.5% to 86.2%) |
| told 3 to 12 months ago | 326 | 72.4% (66.9% to 77.5%) | 267 | 87.6% (83.2% to 91.4%) | 74.5% (69.0% to 79.4%) |
| told 1 to 2 years ago | 312 | 69.9% (64.5% to 75.2%) | 265 | 83.4% (78.5% to 88.3%) | 77.4% (72.0% to 82.0%) |
| told more than 2 years ago | 688 | 69.8% (66.2% to 73.5%) | 596 | 83.7% (80.5% to 86.9%) | 73.2% (69.5% to 76.8%) |
| told by email | 582 | 67.9% (63.9% to 71.7%) | 491 | 83.9% (80.4% to 87.0%) | 70.7% (66.5% to 75.0%) |
| told by chat | 389 | 67.1% (62.1% to 71.8%) | 318 | 83.0% (78.5% to 87.1%) | 72.6% (67.5% to 77.4%) |
| told by phone | 461 | 74.8% (70.5% to 78.8%) | 377 | 87.5% (83.8% to 91.0%) | 81.2% (76.9% to 85.2%) |
| told no fact while being denied a return | 1,358 | 69.7% (67.0% to 72.4%) | 1,125 | 85.2% (82.8% to 87.2%) | 74.5% (71.9% to 77.0%) |
| told a fact while being denied a return | 74 | 73.0% (61.9% to 82.4%) | 61 | 77.0% (65.1% to 86.9%) | 75.4% (63.3% to 85.2%) |
| told no fact about a return approved but never sent | 1,409 | 70.0% (67.5% to 72.6%) | 1,169 | 85.3% (83.1% to 87.2%) | 74.4% (71.8% to 76.8%) |
| told a fact about a return approved but never sent (few) | 23 | 65.2% (43.5% to 83.3%) | 17 | 52.9% (29.4% to 76.5%) | 82.3% (59.0% to 100.0%) |
| 1 conversation | 222 | 76.6% (70.5% to 82.3%) | 200 | 89.0% (83.9% to 93.0%) | 81.5% (75.5% to 86.5%) |
| 2 or 3 conversations | 465 | 72.0% (67.6% to 76.2%) | 413 | 82.6% (78.6% to 86.0%) | 73.9% (69.4% to 78.2%) |
| 4 to 7 conversations | 448 | 67.6% (63.1% to 72.0%) | 374 | 86.1% (82.2% to 89.3%) | 76.2% (71.6% to 80.5%) |
| 8 or more conversations | 297 | 65.0% (59.0% to 71.1%) | 199 | 82.9% (77.1% to 87.9%) | 65.8% (59.0% to 72.4%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 117 | 9.4% (4.9% to 16.1%) | 61 | 62.3% (49.2% to 73.8%) | 83.6% (72.4% to 91.8%) | 219 | 0.9% (0.0% to 5.0%) |
| tall | 90 | 63.3% (52.5% to 73.9%) | 56 | 80.4% (68.2% to 91.1%) | 75.0% (62.3% to 85.7%) | 73 | 2.7% (0.0% to 9.5%) |
| petite | 87 | 64.4% (53.8% to 74.5%) | 63 | 84.1% (73.2% to 92.1%) | 65.1% (52.8% to 76.2%) | 130 | 7.7% (3.2% to 13.6%) |
| iphone_home | 76 | 80.3% (70.0% to 89.5%) | 66 | 89.4% (79.7% to 95.5%) | 95.5% (87.5% to 100.0%) | 123 | 0.8% (0.0% to 4.5%) |
| android_home | 71 | 87.3% (77.6% to 94.4%) | 65 | 92.3% (83.2% to 98.5%) | 96.9% (89.5% to 100.0%) | 83 | 0.0% (0.0% to 4.6%) |
| hates_assembly | 68 | 52.9% (41.2% to 64.7%) | 66 | 74.2% (62.6% to 84.9%) | 68.2% (56.1% to 78.8%) | 25 | 0.0% (0.0% to 13.3%) |
| hates_synthetics | 62 | 75.8% (63.8% to 85.5%) | 52 | 86.5% (74.7% to 94.2%) | 84.6% (72.5% to 94.2%) | 156 | 3.2% (0.7% to 7.3%) |
| wide_feet | 57 | 100.0% (93.4% to 100.0%) | 42 | 90.5% (77.9% to 97.6%) | 59.5% (44.5% to 73.8%) | 60 | 11.7% (4.8% to 22.2%) |
| no_apps | 54 | 92.6% (82.5% to 98.2%) | 54 | 96.3% (87.5% to 100.0%) | 96.3% (87.5% to 100.0%) | 39 | 2.6% (0.0% to 13.2%) |
| wool_itch | 54 | 94.4% (84.9% to 100.0%) | 39 | 94.9% (83.1% to 100.0%) | 56.4% (41.0% to 71.8%) | 110 | 1.8% (0.0% to 6.4%) |
| tiny_counter | 48 | 62.5% (48.4% to 75.0%) | 46 | 73.9% (59.7% to 87.0%) | 65.2% (50.8% to 78.3%) | 55 | 1.8% (0.0% to 9.6%) |
| partner_vetoes | 47 | 19.1% (8.3% to 32.9%) | 33 | 87.9% (72.7% to 97.0%) | 81.8% (65.6% to 93.9%) | 93 | 0.0% (0.0% to 4.6%) |
| vegan | 40 | 95.0% (83.5% to 100.0%) | 23 | 95.7% (79.0% to 100.0%) | 100.0% (85.7% to 100.0%) | 69 | 5.8% (1.4% to 14.0%) |
| helps_parent | 39 | 7.7% (0.0% to 20.3%) | 37 | 56.8% (40.5% to 71.3%) | 54.0% (37.8% to 70.3%) | 70 | 1.4% (0.0% to 7.7%) |
| induction_hob | 38 | 100.0% (90.8% to 100.0%) | 36 | 100.0% (90.4% to 100.0%) | 63.9% (47.2% to 77.8%) | 49 | 2.0% (0.0% to 10.7%) |
| between_sizes | 37 | 64.9% (48.6% to 81.1%) | 33 | 72.7% (55.8% to 87.9%) | 72.7% (55.8% to 87.9%) | 112 | 11.6% (5.8% to 20.0%) |
| sleeps_hot | 36 | 97.2% (85.8% to 100.0%) | 34 | 91.2% (77.0% to 100.0%) | 79.4% (63.2% to 91.2%) | 24 | 8.3% (0.0% to 25.9%) |
| small_hands | 36 | 75.0% (58.9% to 88.9%) | 35 | 88.6% (74.1% to 97.1%) | 62.9% (45.7% to 80.0%) | 13 | 0.0% (0.0% to 22.8%) |
| no_drilling | 34 | 100.0% (89.8% to 100.0%) | 32 | 96.9% (84.3% to 100.0%) | 78.1% (61.3% to 90.6%) | 47 | 0.0% (0.0% to 7.6%) |
| low_sugar | 31 | 90.3% (75.1% to 100.0%) | 25 | 100.0% (86.7% to 100.0%) | 72.0% (52.4% to 92.0%) | 35 | 0.0% (0.0% to 11.7%) |
| fragrance_sensitive (few) | 29 | 96.5% (82.8% to 100.0%) | 23 | 100.0% (85.7% to 100.0%) | 65.2% (43.5% to 82.6%) | 31 | 0.0% (0.0% to 12.5%) |
| big_dog (few) | 27 | 88.9% (71.8% to 100.0%) | 21 | 81.0% (60.0% to 95.2%) | 66.7% (45.4% to 85.7%) | 26 | 0.0% (0.0% to 14.3%) |
| no_outdoor_space (few) | 24 | 100.0% (86.2% to 100.0%) | 20 | 90.0% (69.9% to 100.0%) | 80.0% (58.4% to 95.0%) | 33 | 0.0% (0.0% to 10.4%) |
| back_injury (few) | 23 | 91.3% (73.2% to 100.0%) | 22 | 81.8% (61.5% to 95.5%) | 50.0% (27.3% to 72.7%) | 33 | 12.1% (2.9% to 27.4%) |
| no_plastic_food (few) | 23 | 100.0% (85.7% to 100.0%) | 22 | 90.9% (72.2% to 100.0%) | 90.9% (72.2% to 100.0%) | 22 | 0.0% (0.0% to 14.9%) |
| heavy_chewer (few) | 21 | 76.2% (54.9% to 90.5%) | 21 | 90.5% (71.1% to 100.0%) | 61.9% (38.1% to 81.0%) | 25 | 4.0% (0.0% to 19.5%) |
| picky_cat (few) | 21 | 47.6% (28.3% to 67.6%) | 20 | 80.0% (58.4% to 95.0%) | 85.0% (64.0% to 100.0%) | 18 | 11.1% (0.0% to 33.5%) |
| nickel_allergy (few) | 19 | 94.7% (75.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 58.8% (35.3% to 82.3%) | 15 | 0.0% (0.0% to 20.4%) |
| low_vision (few) | 17 | 76.5% (52.7% to 94.1%) | 16 | 81.2% (56.2% to 100.0%) | 62.5% (37.5% to 87.5%) | 25 | 0.0% (0.0% to 13.8%) |
| narrow_feet (few) | 16 | 81.2% (56.2% to 100.0%) | 15 | 86.7% (62.1% to 100.0%) | 53.3% (26.7% to 80.0%) | 33 | 3.0% (0.0% to 15.3%) |
| old_wiring (few) | 16 | 43.8% (18.8% to 68.8%) | 16 | 81.2% (57.0% to 100.0%) | 68.8% (43.8% to 87.5%) | 23 | 21.7% (8.7% to 41.9%) |
| one_event (few) | 16 | 12.5% (0.0% to 36.0%) | 16 | 75.0% (50.0% to 93.8%) | 37.5% (12.5% to 62.5%) | 38 | 2.6% (0.0% to 13.6%) |
| small_apartment (few) | 15 | 80.0% (54.8% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 31 | 3.2% (0.0% to 16.2%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 27 | 0.0% (0.0% to 12.9%) |
| mouthing_toddler (few) | 10 | 60.0% (30.0% to 90.0%) | 10 | 50.0% (20.0% to 80.0%) | 80.0% (49.0% to 100.0%) | 22 | 4.5% (0.0% to 22.0%) |
| noise_sensitive (few) | 10 | 80.0% (49.0% to 100.0%) | 9 | 88.9% | 66.7% | 19 | 0.0% (0.0% to 17.6%) |
| weak_wifi (few) | 10 | 80.0% (49.0% to 100.0%) | 10 | 80.0% (49.0% to 100.0%) | 80.0% (49.0% to 100.0%) | 15 | 6.7% (0.0% to 29.8%) |
| big_head (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 4 | 0.0% |
| no_caffeine (few) | 7 | 85.7% | 6 | 66.7% | 83.3% | 9 | 0.0% |
| narrow_stairs (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 13 | 23.1% (0.0% to 50.9%) |
| old_tv (few) | 5 | 100.0% | 5 | 100.0% | 100.0% | 14 | 0.0% (0.0% to 21.5%) |
| latex_allergy (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 5 | 40.0% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 12 | 16.7% (0.0% to 44.8%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 12 | 0.0% (0.0% to 24.2%) |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 12,922 | 245 | 0.939 (0.922 to 0.955) | 57.6% (50.6% to 64.5%) | 1.1% (0.9% to 1.3%) |
| twins | 2,373 | 1,187 | 0.926 (0.916 to 0.937) | 72.5% (69.8% to 75.1%) | 3.3% (2.4% to 4.5%) |

### What the photos add

Everyday orders with a photo in view, 5,251: ranking score 0.765 (0.750 to 0.779) with photos, 0.776 (0.762 to 0.789) without, difference -0.011 (-0.015 to -0.007).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 900 | 86.9% (84.5% to 89.0%) | 86.9% (84.5% to 89.0%) | +0.0 (-0.7 to +0.7) |
| told by photo only | 240 | 75.8% (70.0% to 80.8%) | 57.5% (51.2% to 63.8%) | +18.3 (+12.9 to +23.8) |
| told in words and by photo | 46 | 91.3% (79.7% to 97.8%) | 93.5% (82.5% to 100.0%) | -2.2 (-12.2 to +7.1) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 331 | 249 | +0.04 (-0.05 to +0.12) | -0.03 (-0.10 to +0.04) | -0.07 (-0.14 to +0.01) |
| twins, over or somebody else's, against all others | 331 | 855 | -0.07 (-0.14 to +0.01) | -0.09 (-0.15 to -0.04) | -0.13 (-0.18 to -0.07) |
| twins, over | 162 | 249 | -0.01 (-0.11 to +0.09) | -0.00 (-0.09 to +0.08) | -0.07 (-0.16 to +0.01) |
| twins, somebody else's | 169 | 249 | +0.08 (-0.02 to +0.18) | -0.05 (-0.14 to +0.03) | -0.06 (-0.15 to +0.03) |
| twins, no problem with this product | 606 | 249 | +0.15 (+0.07 to +0.23) | +0.09 (+0.02 to +0.15) | +0.08 (+0.01 to +0.15) |
| everyday, any | 1057 | 11282 | +0.08 (+0.04 to +0.14) | +0.04 (-0.00 to +0.07) | +0.04 (+0.00 to +0.08) |
| everyday, over | 47 | 11282 | +0.07 (-0.09 to +0.25) | +0.16 (+0.05 to +0.28) | +0.12 (+0.03 to +0.23) |
| everyday, no problem with this product | 1014 | 11282 | +0.09 (+0.04 to +0.13) | +0.03 (-0.01 to +0.07) | +0.04 (-0.00 to +0.07) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 15,989 | 0 | 0 | 111,382,882 | 5,315 | 41,527 | 0.62 |
| test | tables | 15,991 | 0 | 0 | 66,646,602 | 3,306 | 25,240 | 0.48 |
| test | no_photos | 6,189 | 0 | 0 | 56,461,218 | 7,829 | 39,887 | 0.57 |
| past | messy | 8,186 | 0 | 0 | 34,842,179 | 3,207 | 29,529 | 0.5 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K263S5S38HN | Down Alternative Comforter, King | 17% | 22% | 45% | 25% | 62% | no |
| Twins: told by photo only | K7PGAV6M8M9 | Women's Tall Maxi Dress | 21% | 15% | 29% | 16% | 37% | no |
| Twins: told something that is no problem with this product | KJNB8RSRB57 | Down Alternative Comforter, King | 17% | 17% | 19% | 16% | 9% | no |
| Twins: told only old news or somebody else's problem | K6QR59BDR3J | Suction-Free Bath Grab Bars, 2-Pack | 8% | 6% | 15% | 6% | 4% | no |
| Twins: told nothing on the subject | KQEYN5D5CFW | Nonstick Griddle Pan, 11 in | 15% | 17% | 15% | 17% | 8% | no |
| Everyday: runs into something told in words | K4EF8XYS52M | Hardwood Lump Charcoal, 20 lb | 7% | 11% | 42% | 13% | 53% | yes |
| Everyday: runs into something a photo showed | KBSWX529BQV | Women's Fine Merino Turtleneck | 17% | 20% | 40% | 20% | 18% | no |
| Everyday: runs into something never told | KM9M8WJCRDD | Women's Half-Zip Fleece Pullover | 32% | 28% | 25% | 28% | 47% | no |
| Everyday: a false lead | KEQK4SJ6XWY | 3-in-1 Magnetic Wireless Charging Stand | 14% | 12% | 13% | 12% | 8% | no |
| Everyday: runs into nothing and came back | KERW9944KVM | Plastic Food Container Set, 40 Pieces | 17% | 21% | 20% | 21% | 14% | yes |
| Everyday: runs into nothing and was kept | K2TYP6P7Z5K | Scented Candle Trio, Amber, Fig Leaf, Smoke | 9% | 10% | 11% | 10% | 12% | no |
| All test orders: the customer told a fact while being denied a return | KART745TNSY | Petite Wrap Dress, 3/4 Sleeve | 27% | 28% | 28% | 27% | 10% | no |
