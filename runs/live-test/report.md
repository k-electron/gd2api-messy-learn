# Report: live-test

> **PROVISIONAL: 12,370 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 6,361 of 9,410 past orders.**

Made 2027-01-01 09:44 UTC from 12,370 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.083 (-0.090 to -0.076), n = 10,538 of 3,926 customers<br>What M1 can show is limited: 194 of these orders (1.8% (1.6% to 2.1%)) run into something the customer had told. Knowing all of that perfectly adds 0.013 (0.010 to 0.015) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.083 (-0.090 to -0.076), n = 10,538 of 3,926 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 10,538 of 3,926 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.003 to +0.001). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.024 (-0.029 to -0.020), n = 10,538 of 3,926 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.7% (83.0% to 88.2%), n = 721<br>Google minus GBM, hard twins: right twins +7.1 (+3.7 to +10.5) points, n = 721<br>Hard pairs whose other customer told of something harmless here, 470: Google 83.6% (80.0% to 87.0%), GBM 77.2% (73.2% to 80.8%).<br>Hard pairs whose other customer told of something over, and said so, 125: Google 91.2% (84.9% to 96.0%), GBM 82.4% (74.8% to 88.8%).<br>Of these, an agent answered that it does not stand in the way, 65: Google 89.2% (79.4% to 95.4%), GBM 75.4% (63.7% to 84.6%).<br>Of these, an agent did not answer that it does not stand in the way, 60: Google 93.3% (84.1% to 98.3%), GBM 90.0% (79.8% to 96.7%).<br>Hard pairs whose other customer told of somebody else's problem, 126: Google 88.1% (81.3% to 93.7%), GBM 80.2% (72.2% to 86.5%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.2 (2.9 to 3.5) points, n = 10,538 of 3,926 customers<br>Google, everyday: too high (+) or too low (-) by +3.2 (+2.9 to +3.5) points, n = 10,538 of 3,926 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | **holds up**, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 78.9% (70.8% to 86.2%), n = 123<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 61.0% (52.0% to 69.9%), n = 123<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +17.9 (+10.3 to +25.3) points, n = 123<br>Google understood the pictures: with photos it is clearly above 70%, and two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of these pairs for somebody who knows them.<br>These 123 pairs: 78.9% (70.8% to 86.2%) with photos, 61.0% (52.0% to 69.9%) without. The photos move Google from the wrong customer to the right one in 24 pairs and from the right one to the wrong one in 2.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 83 pairs remain without the 40 in which a customer's words describe another view than the picture: 78.3% (68.3% to 86.8%) with photos, 57.8% (47.0% to 68.7%) without. The photos move Google from the wrong customer to the right one in 18 pairs and from the right one to the wrong one in 1.<br>All 134 hard pairs told by photo only: 79.8% (72.3% to 85.8%) with photos, 61.9% (53.5% to 69.7%) without. The photos move Google from the wrong customer to the right one in 26 pairs and from the right one to the wrong one in 2. Merely noticing who sent a photo of some circumstance is right in 54.1% (45.7% to 62.3%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds 0.012 (-0.086 to 0.107), n = 195 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score -0.000 (-0.002 to +0.001), n = 10,538 of 3,926 customers<br>The gain is too small to matter. |

## Everyday orders: 10,538, of 3,926 customers

Orders of one customer are alike, so they tell as much as 6,256 independent orders would about the true odds, and as 9,356 about what came back.

14.1% (13.4% to 14.8%) came back. Saying that of every order would give a log loss of 0.406 (0.394 to 0.419).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.831 (0.823 to 0.839) | 0.745 (0.732 to 0.758) | 0.357 (0.346 to 0.369) | 0.4 (0.3 to 0.6) | +0.2 (-0.0 to +0.5) |
| GBM | 0.840 (0.832 to 0.848) | 0.750 (0.736 to 0.762) | 0.355 (0.344 to 0.368) | 0.5 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google | 0.758 (0.747 to 0.768) | 0.724 (0.710 to 0.739) | 0.375 (0.364 to 0.387) | 3.2 (2.9 to 3.5) | +3.2 (+2.9 to +3.5) |
| GBM + Google | 0.840 (0.832 to 0.847) | 0.750 (0.735 to 0.762) | 0.355 (0.344 to 0.367) | 0.5 (0.4 to 0.8) | +0.0 (-0.3 to +0.2) |
| GBM, same formula without Google | 0.840 (0.832 to 0.848) | 0.750 (0.736 to 0.762) | 0.355 (0.344 to 0.368) | 0.4 (0.3 to 0.7) | -0.0 (-0.3 to +0.2) |
| GBM, tables only | 0.840 (0.833 to 0.848) | 0.748 (0.734 to 0.761) | 0.356 (0.345 to 0.368) | 0.4 (0.3 to 0.7) | +0.2 (-0.0 to +0.4) |
| GBM told the facts by hand | 0.841 (0.833 to 0.849) | 0.752 (0.738 to 0.765) | 0.354 (0.342 to 0.366) | 0.4 (0.3 to 0.7) | +0.1 (-0.1 to +0.4) |
| Google, tables only | 0.782 (0.772 to 0.791) | 0.728 (0.714 to 0.742) | 0.366 (0.354 to 0.378) | 1.1 (0.9 to 1.4) | +1.0 (+0.7 to +1.3) |
| Average of GBM and Google | 0.815 (0.806 to 0.823) | 0.742 (0.727 to 0.755) | 0.360 (0.349 to 0.371) | 1.7 (1.4 to 1.9) | +1.7 (+1.4 to +1.9) |
| The product's past return rate | 0.769 (0.758 to 0.779) | 0.720 (0.705 to 0.733) | 0.368 (0.356 to 0.381) | 0.2 (0.1 to 0.5) | +0.1 (-0.3 to +0.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.797 to 0.822) | 0.315 (0.304 to 0.328) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.012 to -0.007) | -0.004 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| Regression minus Google | +0.073 (+0.066 to +0.080) | +0.021 (+0.014 to +0.027) | -0.018 (-0.021 to -0.014) |
| Regression minus GBM + Google | -0.009 (-0.011 to -0.006) | -0.004 (-0.007 to -0.002) | +0.002 (+0.001 to +0.003) |
| GBM minus Google | +0.083 (+0.076 to +0.090) | +0.025 (+0.019 to +0.032) | -0.020 (-0.024 to -0.016) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.000 (-0.001 to +0.000) |
| Google minus GBM + Google | -0.082 (-0.088 to -0.075) | -0.025 (-0.031 to -0.020) | +0.019 (+0.016 to +0.023) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.9% (15.2% to 16.6%) | 28.5% (27.5% to 29.3%) | 46.9% (45.9% to 47.8%) |
| GBM | 16.6% (15.8% to 17.3%) | 29.1% (28.2% to 29.9%) | 47.8% (46.8% to 48.7%) |
| Google | 14.4% (13.6% to 15.0%) | 26.1% (25.1% to 27.1%) | 44.1% (43.0% to 45.0%) |
| GBM + Google | 16.8% (16.0% to 17.5%) | 29.0% (28.2% to 29.9%) | 47.9% (46.9% to 48.7%) |
| GBM, same formula without Google | 16.6% (15.8% to 17.3%) | 29.1% (28.2% to 29.9%) | 47.8% (46.8% to 48.7%) |
| GBM, tables only | 16.4% (15.7% to 17.1%) | 28.7% (27.9% to 29.6%) | 47.3% (46.3% to 48.2%) |
| GBM told the facts by hand | 16.9% (16.2% to 17.6%) | 29.2% (28.4% to 30.2%) | 48.1% (47.0% to 48.9%) |
| Google, tables only | 15.1% (14.4% to 15.8%) | 26.7% (25.8% to 27.6%) | 44.8% (43.8% to 45.8%) |
| Average of GBM and Google | 16.0% (15.3% to 16.7%) | 27.8% (27.0% to 28.7%) | 46.5% (45.5% to 47.5%) |
| The product's past return rate | 13.2% (12.5% to 13.8%) | 24.5% (23.5% to 25.4%) | 43.2% (42.1% to 44.1%) |
| True odds (the ceiling) | 25.2% (24.7% to 25.7%) | 39.4% (38.6% to 40.0%) | 56.8% (56.1% to 57.5%) |

## Twin orders: 1,832, of 1,832 customers

25.6% (23.7% to 27.6%) came back. Saying that of every order would give a log loss of 0.569 (0.548 to 0.590).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.546 (0.516 to 0.572) | 0.643 (0.616 to 0.671) | 0.576 (0.542 to 0.610) | 8.5 (8.0 to 9.0) | -8.5 (-8.9 to -8.0) |
| GBM | 0.678 (0.654 to 0.701) | 0.682 (0.656 to 0.712) | 0.545 (0.514 to 0.576) | 6.7 (6.2 to 7.2) | -6.7 (-7.2 to -6.2) |
| Google | 0.657 (0.631 to 0.680) | 0.667 (0.640 to 0.695) | 0.606 (0.578 to 0.635) | 8.6 (8.0 to 9.7) | +8.6 (+7.6 to +9.6) |
| GBM + Google | 0.717 (0.695 to 0.738) | 0.694 (0.668 to 0.722) | 0.534 (0.506 to 0.563) | 5.8 (5.3 to 6.3) | -5.8 (-6.3 to -5.3) |
| GBM, same formula without Google | 0.678 (0.654 to 0.701) | 0.682 (0.656 to 0.712) | 0.545 (0.515 to 0.576) | 6.9 (6.4 to 7.4) | -6.9 (-7.4 to -6.4) |
| GBM, tables only | 0.552 (0.521 to 0.580) | 0.639 (0.613 to 0.667) | 0.579 (0.545 to 0.614) | 8.8 (8.4 to 9.3) | -8.8 (-9.2 to -8.3) |
| GBM told the facts by hand | 0.801 (0.784 to 0.817) | 0.723 (0.697 to 0.752) | 0.508 (0.484 to 0.533) | 1.6 (1.1 to 2.1) | -1.5 (-2.1 to -1.1) |
| Google, tables only | 0.533 (0.502 to 0.564) | 0.633 (0.605 to 0.661) | 0.578 (0.545 to 0.613) | 7.2 (6.7 to 7.8) | -6.7 (-7.2 to -6.2) |
| Average of GBM and Google | 0.711 (0.688 to 0.731) | 0.687 (0.661 to 0.715) | 0.529 (0.505 to 0.552) | 2.6 (2.1 to 3.4) | +0.9 (+0.3 to +1.6) |
| The product's past return rate | 0.498 (0.468 to 0.527) | 0.624 (0.597 to 0.652) | 0.584 (0.551 to 0.619) | 8.9 (8.4 to 9.4) | -8.9 (-9.4 to -8.4) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.781 (0.757 to 0.805) | 0.470 (0.444 to 0.495) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.132 (-0.147 to -0.119) | -0.039 (-0.051 to -0.027) | +0.031 (+0.024 to +0.038) |
| Regression minus Google | -0.111 (-0.142 to -0.081) | -0.024 (-0.052 to +0.003) | -0.030 (-0.062 to +0.003) |
| Regression minus GBM + Google | -0.172 (-0.189 to -0.156) | -0.051 (-0.065 to -0.037) | +0.042 (+0.033 to +0.050) |
| GBM minus Google | +0.021 (-0.005 to +0.048) | +0.015 (-0.010 to +0.039) | -0.061 (-0.091 to -0.032) |
| GBM minus GBM + Google | -0.039 (-0.045 to -0.034) | -0.011 (-0.017 to -0.006) | +0.010 (+0.007 to +0.014) |
| Google minus GBM + Google | -0.060 (-0.084 to -0.037) | -0.027 (-0.047 to -0.006) | +0.071 (+0.045 to +0.099) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 8.7% (8.0% to 9.8%) | 17.7% (16.4% to 18.8%) | 31.5% (30.1% to 32.9%) |
| GBM | 10.2% (9.3% to 10.9%) | 19.9% (18.7% to 20.9%) | 36.2% (34.8% to 37.5%) |
| Google | 8.3% (7.6% to 9.1%) | 17.3% (16.2% to 18.4%) | 32.1% (30.7% to 33.4%) |
| GBM + Google | 10.8% (10.1% to 11.6%) | 20.2% (19.2% to 21.2%) | 37.0% (35.7% to 38.3%) |
| GBM, same formula without Google | 10.2% (9.3% to 10.9%) | 19.9% (18.7% to 20.9%) | 36.2% (34.8% to 37.5%) |
| GBM, tables only | 8.6% (7.8% to 9.6%) | 17.4% (16.1% to 18.5%) | 31.9% (30.6% to 33.4%) |
| GBM told the facts by hand | 11.8% (11.1% to 12.4%) | 22.8% (21.9% to 23.7%) | 40.0% (38.8% to 41.1%) |
| Google, tables only | 8.5% (7.7% to 9.4%) | 17.3% (16.0% to 18.4%) | 32.2% (30.7% to 33.6%) |
| Average of GBM and Google | 11.1% (10.4% to 11.9%) | 19.8% (18.8% to 20.9%) | 34.5% (33.1% to 35.8%) |
| The product's past return rate | 8.7% (8.2% to 9.3%) | 16.7% (16.0% to 17.5%) | 30.4% (29.2% to 31.5%) |
| True odds (the ceiling) | 14.7% (14.3% to 15.1%) | 26.7% (26.0% to 27.4%) | 46.3% (45.4% to 47.1%) |

## Twins: 916 pairs, 721 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 721 | All pairs, 916 | The other customer told something that is no problem with this product, 470 | The other customer told only of something that is over, and said so, 125 | The other customer told only of somebody else's problem, 126 | The other customer told nothing on the subject, 195 |
|---|---|---|---|---|---|---|
| Regression | 54.2% (50.6% to 57.8%) | 51.2% (47.9% to 54.6%) | 53.2% (48.7% to 57.7%) | 56.8% (48.0% to 65.6%) | 55.6% (46.8% to 64.3%) | 40.0% (33.3% to 47.0%) |
| GBM | 78.6% (75.5% to 81.5%) | 74.7% (71.8% to 77.4%) | 77.2% (73.2% to 80.8%) | 82.4% (74.8% to 88.1%) | 80.2% (72.2% to 87.3%) | 60.0% (53.0% to 66.7%) |
| Google | 85.7% (83.0% to 88.2%) | 85.6% (83.2% to 87.9%) | 83.6% (79.8% to 86.8%) | 91.2% (84.9% to 96.0%) | 88.1% (81.3% to 93.7%) | 85.1% (79.5% to 89.7%) |
| GBM + Google | 85.9% (83.1% to 88.3%) | 83.4% (80.9% to 85.8%) | 84.9% (81.4% to 87.8%) | 86.4% (79.3% to 92.0%) | 88.9% (82.2% to 94.4%) | 74.4% (67.8% to 81.0%) |
| GBM, same formula without Google | 78.6% (75.5% to 81.5%) | 74.7% (71.8% to 77.4%) | 77.2% (73.2% to 80.8%) | 82.4% (74.8% to 88.1%) | 80.2% (72.2% to 87.3%) | 60.0% (53.0% to 66.7%) |
| GBM, tables only | 54.1% (50.3% to 57.8%) | 50.4% (47.0% to 53.7%) | 51.3% (46.6% to 55.8%) | 61.6% (52.8% to 70.4%) | 57.1% (48.4% to 65.9%) | 36.9% (30.3% to 43.9%) |
| GBM told the facts by hand | 94.2% (92.2% to 95.8%) | 94.0% (92.3% to 95.5%) | 97.2% (95.3% to 98.5%) | 79.2% (71.3% to 85.6%) | 97.6% (93.2% to 100.0%) | 93.3% (88.9% to 96.9%) |
| Google, tables only | 54.8% (51.1% to 58.5%) | 52.3% (49.1% to 55.5%) | 51.5% (46.8% to 56.0%) | 64.8% (56.1% to 72.8%) | 57.1% (48.4% to 65.9%) | 43.1% (36.3% to 50.1%) |
| Average of GBM and Google | 87.5% (84.9% to 89.9%) | 86.7% (84.3% to 88.9%) | 85.7% (82.3% to 88.7%) | 92.0% (85.9% to 96.0%) | 89.7% (83.2% to 94.5%) | 83.6% (77.8% to 88.2%) |
| The product's past return rate | 50.0% (46.4% to 53.6%) | 50.0% (46.8% to 53.2%) | 50.0% (45.5% to 54.5%) | 50.0% (41.4% to 58.6%) | 50.0% (41.4% to 58.6%) | 50.0% (43.0% to 57.0%) |
| True odds (the ceiling) | 97.9% (96.6% to 98.9%) | 98.0% (96.9% to 98.9%) | 98.3% (96.7% to 99.4%) | 99.2% (95.6% to 100.0%) | 95.2% (90.0% to 98.4%) | 98.5% (95.6% to 100.0%) |
| Google, no photos | 82.2% (79.3% to 84.9%) | 81.5% (78.9% to 84.1%) | 79.8% (75.5% to 83.2%) | 89.6% (83.0% to 94.4%) | 84.1% (76.8% to 90.5%) | 79.0% (72.7% to 84.1%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.1% (46.4% to 53.7%) | 50.1% (46.9% to 53.3%) |
| More returns refused | 49.9% (46.3% to 53.6%) | 50.0% (46.8% to 53.2%) |
| More text by the customer | 50.7% (46.9% to 54.4%) | 50.5% (47.2% to 53.7%) |
| More conversations | 50.1% (46.4% to 53.7%) | 50.0% (46.8% to 53.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 194 | 0.70 (0.60 to 0.79) | 0.73 (0.63 to 0.81) | 0.35 (0.20 to 0.48) | 0.73 (0.64 to 0.81) |
| Runs into something told in words only | 164 | 0.69 (0.57 to 0.79) | 0.71 (0.59 to 0.80) | 0.29 (0.12 to 0.44) | 0.71 (0.59 to 0.80) |
| Runs into something told by photo only (few) | 4 | -0.80 | -0.80 | -0.80 | -0.80 |
| Runs into something told in words and by photo (few) | 26 | 0.67 (0.34 to 0.86) | 0.75 (0.46 to 0.90) | 0.65 (0.33 to 0.81) | 0.79 (0.56 to 0.92) |
| Runs into something never told | 278 | 0.76 (0.69 to 0.81) | 0.76 (0.71 to 0.82) | 0.70 (0.64 to 0.77) | 0.76 (0.71 to 0.82) |
| Runs into nothing | 10,066 | 0.84 (0.83 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.76) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 887 | 0.85 (0.82 to 0.87) | 0.85 (0.82 to 0.87) | 0.73 (0.69 to 0.76) | 0.85 (0.82 to 0.87) |
| Last contact by email | 3,760 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.75 (0.74 to 0.77) | 0.84 (0.82 to 0.85) |
| Last contact by chat | 2,610 | 0.82 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.75 (0.73 to 0.77) | 0.83 (0.82 to 0.85) |
| Last contact by phone | 4,168 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.84 to 0.86) |
| 1 conversation | 1,793 | 0.78 (0.76 to 0.80) | 0.79 (0.77 to 0.81) | 0.74 (0.72 to 0.77) | 0.80 (0.77 to 0.81) |
| 2 or 3 conversations | 2,844 | 0.83 (0.81 to 0.84) | 0.83 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.83 (0.81 to 0.85) |
| 4 to 7 conversations | 3,009 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| 8 or more conversations | 2,892 | 0.87 (0.85 to 0.88) | 0.88 (0.86 to 0.89) | 0.77 (0.75 to 0.79) | 0.87 (0.86 to 0.89) |
| Was denied a return before | 2,139 | 0.84 (0.82 to 0.86) | 0.85 (0.83 to 0.86) | 0.75 (0.72 to 0.77) | 0.85 (0.83 to 0.86) |
| Told the shop a fact while being denied a return | 46 | 0.68 (0.44 to 0.82) | 0.75 (0.53 to 0.87) | 0.58 (0.29 to 0.74) | 0.75 (0.53 to 0.87) |
| Never denied a return | 8,399 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.77) | 0.84 (0.83 to 0.85) |
| Had an approved return that was never sent | 2,167 | 0.84 (0.82 to 0.86) | 0.85 (0.84 to 0.87) | 0.78 (0.75 to 0.79) | 0.85 (0.84 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 16 | 0.56 (-0.01 to 0.88) | 0.71 (0.23 to 0.95) | 0.82 (0.51 to 0.98) | 0.74 (0.31 to 0.96) |
| No approved return left unsent | 8,371 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.84) | 0.76 (0.74 to 0.77) | 0.84 (0.83 to 0.84) |
| Customer for less than a year | 1,340 | 0.76 (0.73 to 0.79) | 0.77 (0.74 to 0.80) | 0.71 (0.68 to 0.74) | 0.77 (0.74 to 0.80) |
| Customer for a year or more | 9,198 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.86) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.86) |
| On sale for less than 3 months | 628 | 0.70 (0.65 to 0.74) | 0.73 (0.69 to 0.77) | 0.61 (0.56 to 0.66) | 0.73 (0.69 to 0.77) |
| On sale for 3 months or more | 9,910 | 0.84 (0.83 to 0.85) | 0.85 (0.84 to 0.85) | 0.76 (0.75 to 0.77) | 0.85 (0.84 to 0.85) |
| No photo in any conversation | 6,457 | 0.82 (0.81 to 0.83) | 0.83 (0.82 to 0.84) | 0.75 (0.74 to 0.77) | 0.83 (0.82 to 0.84) |
| At least one photo | 4,081 | 0.85 (0.84 to 0.86) | 0.86 (0.85 to 0.87) | 0.76 (0.75 to 0.78) | 0.86 (0.85 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 842 | 75.1% (71.8% to 78.3%) | 692 | 87.0% (84.3% to 89.3%) | 81.5% (78.3% to 84.2%) |
| told by photo only | 192 | 43.8% (36.9% to 50.8%) | 188 | 78.7% (72.3% to 84.0%) | 48.4% (41.0% to 55.9%) |
| told in words and by photo | 61 | 78.7% (66.9% to 87.7%) | 36 | 94.4% (81.9% to 100.0%) | 80.6% (65.0% to 91.7%) |
| never told | 271 | 1.8% (0.4% to 4.2%) | 0 | - | - |
| told less than 3 months ago | 77 | 67.5% (56.3% to 77.9%) | 43 | 95.3% (84.5% to 100.0%) | 76.7% (62.3% to 88.4%) |
| told 3 to 12 months ago | 245 | 72.2% (66.1% to 77.9%) | 203 | 88.2% (83.0% to 92.1%) | 71.4% (64.9% to 77.8%) |
| told 1 to 2 years ago | 239 | 69.5% (63.0% to 75.0%) | 204 | 85.3% (79.8% to 90.2%) | 80.4% (74.4% to 85.8%) |
| told more than 2 years ago | 534 | 69.1% (64.9% to 72.9%) | 466 | 83.7% (80.0% to 87.1%) | 73.4% (69.1% to 77.5%) |
| told by email | 430 | 66.7% (62.0% to 71.1%) | 372 | 84.4% (80.4% to 87.9%) | 71.2% (66.4% to 75.6%) |
| told by chat | 304 | 65.5% (59.4% to 70.9%) | 246 | 85.0% (80.0% to 89.4%) | 71.5% (65.6% to 77.2%) |
| told by phone | 361 | 77.0% (72.3% to 81.4%) | 298 | 87.6% (83.4% to 91.3%) | 81.5% (76.8% to 85.6%) |
| told no fact while being denied a return | 1,038 | 69.5% (66.5% to 72.3%) | 866 | 85.9% (83.3% to 88.1%) | 74.5% (71.5% to 77.4%) |
| told a fact while being denied a return | 57 | 75.4% (62.9% to 86.0%) | 50 | 80.0% (67.0% to 90.0%) | 78.0% (64.8% to 90.0%) |
| told no fact about a return approved but never sent | 1,077 | 70.0% (67.2% to 72.7%) | 902 | 86.1% (83.7% to 88.4%) | 74.5% (71.5% to 77.2%) |
| told a fact about a return approved but never sent (few) | 18 | 55.6% (29.4% to 79.0%) | 14 | 50.0% (21.4% to 78.6%) | 85.7% (60.1% to 100.0%) |
| 1 conversation | 177 | 74.6% (67.6% to 81.2%) | 158 | 88.0% (82.0% to 93.0%) | 79.8% (72.8% to 85.4%) |
| 2 or 3 conversations | 349 | 72.8% (67.9% to 77.2%) | 317 | 83.9% (79.5% to 87.7%) | 73.2% (68.0% to 77.9%) |
| 4 to 7 conversations | 345 | 68.1% (63.0% to 73.1%) | 287 | 86.4% (82.0% to 90.2%) | 77.3% (72.1% to 81.9%) |
| 8 or more conversations | 224 | 63.8% (57.0% to 70.7%) | 154 | 85.1% (78.6% to 90.9%) | 67.5% (59.7% to 74.7%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| orders_to_compare | 84 | 8.3% (3.5% to 16.2%) | 47 | 66.0% (51.1% to 78.7%) | 87.2% (74.8% to 95.7%) | 182 | 1.1% (0.0% to 6.0%) |
| petite | 70 | 61.4% (49.5% to 73.0%) | 51 | 86.3% (74.3% to 94.1%) | 68.6% (55.0% to 80.4%) | 91 | 8.8% (3.3% to 16.5%) |
| tall | 68 | 63.2% (50.0% to 74.7%) | 44 | 79.5% (65.5% to 90.9%) | 75.0% (60.6% to 86.4%) | 60 | 3.3% (0.0% to 11.4%) |
| iphone_home | 57 | 77.2% (64.8% to 87.7%) | 51 | 86.3% (74.3% to 94.1%) | 96.1% (86.8% to 100.0%) | 89 | 1.1% (0.0% to 6.1%) |
| hates_synthetics | 52 | 75.0% (61.7% to 86.5%) | 44 | 90.9% (78.8% to 97.7%) | 86.4% (73.3% to 95.5%) | 124 | 4.0% (0.8% to 9.1%) |
| hates_assembly | 49 | 55.1% (40.8% to 69.4%) | 48 | 77.1% (63.5% to 89.6%) | 68.8% (54.2% to 81.2%) | 19 | 0.0% (0.0% to 16.8%) |
| android_home | 48 | 83.3% (70.4% to 93.8%) | 43 | 93.0% (81.4% to 100.0%) | 97.7% (87.9% to 100.0%) | 65 | 0.0% (0.0% to 5.8%) |
| wool_itch | 45 | 93.3% (82.1% to 100.0%) | 33 | 93.9% (80.4% to 100.0%) | 57.6% (40.8% to 75.8%) | 94 | 1.1% (0.0% to 5.8%) |
| wide_feet | 44 | 100.0% (91.6% to 100.0%) | 33 | 90.9% (76.4% to 100.0%) | 60.6% (43.7% to 75.8%) | 49 | 8.2% (0.0% to 19.3%) |
| no_apps | 38 | 94.7% (82.7% to 100.0%) | 38 | 100.0% (90.8% to 100.0%) | 97.4% (86.5% to 100.0%) | 27 | 3.7% (0.0% to 18.3%) |
| tiny_counter | 38 | 57.9% (42.1% to 73.7%) | 36 | 72.2% (56.0% to 86.1%) | 66.7% (50.0% to 80.6%) | 42 | 2.4% (0.0% to 12.3%) |
| partner_vetoes | 32 | 28.1% (12.9% to 45.6%) | 23 | 91.3% (73.2% to 100.0%) | 78.3% (58.1% to 95.7%) | 66 | 0.0% (0.0% to 6.3%) |
| between_sizes | 31 | 64.5% (46.9% to 80.7%) | 27 | 74.1% (55.3% to 88.9%) | 74.1% (55.3% to 88.9%) | 93 | 11.8% (5.5% to 20.6%) |
| vegan | 30 | 93.3% (78.7% to 100.0%) | 19 | 100.0% (83.2% to 100.0%) | 100.0% (83.2% to 100.0%) | 54 | 7.4% (1.8% to 17.5%) |
| helps_parent (few) | 28 | 10.7% (0.0% to 27.2%) | 26 | 61.5% (42.3% to 80.8%) | 53.8% (34.6% to 73.1%) | 53 | 1.9% (0.0% to 10.0%) |
| small_hands (few) | 27 | 77.8% (59.2% to 92.6%) | 26 | 88.5% (71.0% to 100.0%) | 61.5% (42.3% to 80.8%) | 12 | 0.0% (0.0% to 24.2%) |
| low_sugar (few) | 26 | 88.5% (71.0% to 100.0%) | 21 | 100.0% (84.5% to 100.0%) | 71.4% (50.0% to 90.5%) | 27 | 0.0% (0.0% to 13.8%) |
| no_drilling (few) | 26 | 100.0% (87.1% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 79.2% (59.5% to 95.8%) | 28 | 0.0% (0.0% to 12.1%) |
| sleeps_hot (few) | 26 | 96.2% (81.1% to 100.0%) | 24 | 95.8% (79.8% to 100.0%) | 75.0% (54.2% to 91.7%) | 16 | 12.5% (0.0% to 36.0%) |
| induction_hob (few) | 25 | 100.0% (86.7% to 100.0%) | 24 | 100.0% (86.2% to 100.0%) | 62.5% (41.7% to 83.3%) | 35 | 0.0% (0.0% to 10.2%) |
| fragrance_sensitive (few) | 24 | 95.8% (79.8% to 100.0%) | 20 | 100.0% (83.9% to 100.0%) | 65.0% (43.3% to 85.0%) | 23 | 0.0% (0.0% to 16.1%) |
| nickel_allergy (few) | 18 | 94.4% (74.2% to 100.0%) | 16 | 87.5% (64.0% to 100.0%) | 56.2% (31.2% to 81.2%) | 13 | 0.0% (0.0% to 22.8%) |
| no_outdoor_space (few) | 18 | 100.0% (82.4% to 100.0%) | 14 | 92.9% (68.5% to 100.0%) | 85.7% (60.1% to 100.0%) | 23 | 0.0% (0.0% to 14.3%) |
| no_plastic_food (few) | 18 | 100.0% (82.4% to 100.0%) | 17 | 88.2% (65.7% to 100.0%) | 88.2% (65.7% to 100.0%) | 16 | 0.0% (0.0% to 19.4%) |
| back_injury (few) | 17 | 88.2% (65.7% to 100.0%) | 16 | 81.2% (57.0% to 100.0%) | 56.2% (31.2% to 76.9%) | 23 | 8.7% (0.0% to 26.9%) |
| big_dog (few) | 17 | 88.2% (65.7% to 100.0%) | 16 | 75.0% (50.5% to 93.8%) | 68.8% (43.8% to 87.5%) | 20 | 0.0% (0.0% to 17.6%) |
| heavy_chewer (few) | 15 | 73.3% (48.0% to 93.3%) | 15 | 86.7% (62.1% to 100.0%) | 60.0% (33.3% to 86.7%) | 22 | 4.5% (0.0% to 21.8%) |
| low_vision (few) | 15 | 73.3% (48.0% to 93.3%) | 14 | 78.6% (52.4% to 100.0%) | 57.1% (28.6% to 85.7%) | 21 | 0.0% (0.0% to 16.1%) |
| picky_cat (few) | 15 | 46.7% (20.0% to 73.3%) | 14 | 78.6% (52.4% to 100.0%) | 85.7% (60.1% to 100.0%) | 17 | 11.8% (0.0% to 35.2%) |
| gluten_free (few) | 14 | 100.0% (78.5% to 100.0%) | 13 | 100.0% (77.2% to 100.0%) | 84.6% (57.8% to 100.0%) | 21 | 0.0% (0.0% to 15.5%) |
| one_event (few) | 14 | 14.3% (0.0% to 39.9%) | 14 | 78.6% (52.4% to 100.0%) | 42.9% (21.4% to 71.4%) | 27 | 0.0% (0.0% to 13.8%) |
| narrow_feet (few) | 13 | 76.9% (49.7% to 100.0%) | 13 | 84.6% (57.8% to 100.0%) | 46.2% (23.1% to 76.9%) | 26 | 3.9% (0.0% to 18.9%) |
| old_wiring (few) | 13 | 38.5% (15.4% to 64.5%) | 13 | 84.6% (57.8% to 100.0%) | 69.2% (42.4% to 92.3%) | 16 | 18.8% (0.0% to 43.0%) |
| small_apartment (few) | 13 | 76.9% (49.7% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 91.7% (64.6% to 100.0%) | 26 | 3.9% (0.0% to 18.9%) |
| noise_sensitive (few) | 9 | 77.8% | 8 | 87.5% | 62.5% | 17 | 0.0% (0.0% to 19.4%) |
| weak_wifi (few) | 9 | 88.9% | 9 | 77.8% | 77.8% | 10 | 10.0% |
| mouthing_toddler (few) | 8 | 50.0% | 8 | 62.5% | 75.0% | 17 | 0.0% (0.0% to 21.5%) |
| big_head (few) | 7 | 100.0% | 7 | 100.0% | 71.4% | 4 | 0.0% |
| no_caffeine (few) | 6 | 83.3% | 5 | 60.0% | 80.0% | 7 | 0.0% |
| narrow_stairs (few) | 4 | 100.0% | 4 | 100.0% | 100.0% | 8 | 37.5% |
| old_tv (few) | 3 | 100.0% | 3 | 100.0% | 100.0% | 11 | 0.0% (0.0% to 25.9%) |
| latex_allergy (few) | 2 | 100.0% | 1 | 100.0% | 100.0% | 3 | 33.3% |
| sleeping_baby (few) | 2 | 50.0% | 2 | 50.0% | 50.0% | 11 | 9.1% (0.0% to 37.7%) |
| wrist_injury (few) | 0 | - | 0 | - | - | 8 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 10,003 | 179 | 0.940 (0.920 to 0.956) | 58.7% (50.5% to 66.1%) | 1.0% (0.8% to 1.3%) |
| twins | 1,832 | 916 | 0.930 (0.919 to 0.941) | 71.9% (69.0% to 74.8%) | 2.9% (1.9% to 4.2%) |

### What the photos add

Everyday orders with a photo in view, 4,081: ranking score 0.765 (0.749 to 0.780) with photos, 0.775 (0.760 to 0.790) without, difference -0.010 (-0.015 to -0.006).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 692 | 87.0% (84.3% to 89.3%) | 87.0% (84.2% to 89.3%) | +0.0 (-0.8 to +0.8) |
| told by photo only | 188 | 78.7% (72.3% to 84.1%) | 59.0% (51.9% to 66.0%) | +19.7 (+13.2 to +26.1) |
| told in words and by photo | 36 | 94.4% (81.9% to 100.0%) | 94.4% (81.9% to 100.0%) | +0.0 (-11.3 to +11.3) |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 251 | 195 | +0.01 (-0.09 to +0.10) | -0.01 (-0.09 to +0.07) | -0.04 (-0.13 to +0.03) |
| twins, over or somebody else's, against all others | 251 | 665 | -0.08 (-0.16 to +0.00) | -0.07 (-0.14 to -0.01) | -0.11 (-0.17 to -0.04) |
| twins, over | 125 | 195 | -0.01 (-0.12 to +0.10) | +0.02 (-0.07 to +0.11) | -0.05 (-0.13 to +0.04) |
| twins, somebody else's | 126 | 195 | +0.03 (-0.09 to +0.15) | -0.04 (-0.14 to +0.06) | -0.04 (-0.14 to +0.06) |
| twins, no problem with this product | 470 | 195 | +0.12 (+0.03 to +0.22) | +0.09 (+0.00 to +0.17) | +0.08 (-0.00 to +0.16) |
| everyday, any | 822 | 8731 | +0.09 (+0.03 to +0.14) | +0.03 (-0.01 to +0.08) | +0.04 (-0.01 to +0.08) |
| everyday, over | 32 | 8731 | +0.14 (-0.06 to +0.36) | +0.22 (+0.07 to +0.37) | +0.17 (+0.05 to +0.31) |
| everyday, no problem with this product | 794 | 8731 | +0.09 (+0.03 to +0.14) | +0.03 (-0.01 to +0.07) | +0.04 (-0.01 to +0.08) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 12,371 | 0 | 0 | 86,295,419 | 5,317 | 41,510 | 0.63 |
| test | tables | 12,371 | 0 | 0 | 51,640,369 | 3,311 | 25,240 | 0.48 |
| test | no_photos | 4,813 | 0 | 0 | 43,898,866 | 7,848 | 39,870 | 0.58 |
| past | messy | 6,361 | 0 | 0 | 26,962,507 | 3,196 | 27,934 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K2XRS8MR37K | Personal Blender with Two Cups | 21% | 34% | 46% | 34% | 56% | no |
| Twins: told by photo only | K7V2KNSEPJF | Reversible Belt with Metal Buckle | 13% | 13% | 31% | 14% | 34% | no |
| Twins: told something that is no problem with this product | KZMWHS67HMC | Women's Tall Bootcut Jeans | 26% | 23% | 20% | 21% | 10% | no |
| Twins: told only old news or somebody else's problem | KN3RWGCFYVC | Tempered Glass Screen Protector, 3-Pack | 10% | 13% | 15% | 12% | 14% | no |
| Twins: told nothing on the subject | K3HGKNNVYK6 | Wireless All-in-One Inkjet Printer | 10% | 9% | 15% | 10% | 6% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 33% | 70% | yes |
| Everyday: runs into something a photo showed | KBPSB8KH9T6 | Women's Pleated Midi Skirt, Elastic Waist | 16% | 24% | 39% | 26% | 31% | yes |
| Everyday: runs into something never told | K6B87P5HHHX | Women's Pleated Midi Skirt, Elastic Waist | 23% | 25% | 26% | 24% | 61% | no |
| Everyday: a false lead | KR5FAVWJT7Y | USB-C and Lightning Wall Charger, 30 W | 14% | 11% | 13% | 11% | 12% | no |
| Everyday: runs into nothing and came back | K8BSCPMBPNM | Men's Corduroy Overshirt | 16% | 16% | 20% | 16% | 6% | yes |
| Everyday: runs into nothing and was kept | K6FZWN2TKH8 | Nylon Leash and Collar Set | 13% | 13% | 11% | 12% | 7% | no |
| All test orders: the customer told a fact while being denied a return | KBW3CM79J4V | World Spice Collection, 20 Jars | 5% | 3% | 26% | 4% | 2% | no |
