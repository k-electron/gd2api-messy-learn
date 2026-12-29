# Report: live-test

> **PROVISIONAL: 4,664 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 2,351 of 9,410 past orders.**

Made 2026-12-29 22:59 UTC from 4,664 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.081 (-0.093 to -0.071), n = 3,992 of 2,353 customers<br>What M1 can show is limited: 78 of these orders (1.9% (1.5% to 2.5%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.010 to 0.019) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.080 (-0.091 to -0.069), n = 3,992 of 2,353 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.002 to +0.000), n = 3,992 of 2,353 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.011 to +0.010). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.032 to -0.017), n = 3,992 of 2,353 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 85.0% (80.3% to 89.0%), n = 274<br>Google minus GBM, hard twins: right twins +5.8 (+0.2 to +11.5) points, n = 274<br>Hard pairs whose other customer told of something harmless here, 174: Google 82.2% (75.8% to 87.9%), GBM 77.0% (70.2% to 83.3%).<br>Hard pairs whose other customer told of something over, and said so, 49: Google 95.9% (86.3% to 100.0%), GBM 83.7% (71.0% to 93.9%).<br>Of these, an agent answered that it does not stand in the way (few), 28: Google 92.9% (77.3% to 100.0%), GBM 75.0% (56.6% to 89.3%).<br>Of these, an agent did not answer that it does not stand in the way (few), 21: Google 100.0% (84.5% to 100.0%), GBM 95.2% (77.3% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 51: Google 84.3% (72.0% to 94.1%), GBM 82.3% (69.8% to 92.2%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (2.9 to 3.8) points, n = 3,992 of 2,353 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+2.9 to +3.8) points, n = 3,992 of 2,353 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 74.4% (59.8% to 86.1%), n = 43<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 65.1% (50.2% to 79.1%), n = 43<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +9.3 (-2.3 to +20.9) points, n = 43<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 43 pairs: 74.4% (59.8% to 86.1%) with photos, 65.1% (50.2% to 79.1%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 23 pairs (few) remain without the 20 in which a customer's words describe another view than the picture: 69.6% (49.1% to 87.0%) with photos, 60.9% (40.8% to 78.3%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 49 hard pairs told by photo only: 77.5% (64.1% to 87.8%) with photos, 69.4% (55.5% to 81.6%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 56.1% (42.3% to 69.1%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.071 (-0.229 to 0.087), n = 62 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.002 (-0.001 to +0.004), n = 3,992 of 2,353 customers<br>The gain is too small to matter. |

## Everyday orders: 3,992, of 2,353 customers

Orders of one customer are alike, so they tell as much as 3,041 independent orders would about the true odds, and as 3,962 about what came back.

14.0% (12.9% to 15.0%) came back. Saying that of every order would give a log loss of 0.404 (0.385 to 0.424).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.828 (0.815 to 0.840) | 0.751 (0.730 to 0.770) | 0.353 (0.336 to 0.372) | 0.3 (0.2 to 0.8) | +0.3 (-0.1 to +0.6) |
| GBM | 0.839 (0.827 to 0.850) | 0.753 (0.732 to 0.773) | 0.352 (0.335 to 0.371) | 0.4 (0.3 to 0.8) | +0.1 (-0.2 to +0.5) |
| Google | 0.758 (0.741 to 0.772) | 0.726 (0.704 to 0.748) | 0.373 (0.356 to 0.391) | 3.3 (2.9 to 3.8) | +3.3 (+2.9 to +3.8) |
| GBM + Google | 0.839 (0.826 to 0.849) | 0.753 (0.732 to 0.773) | 0.355 (0.337 to 0.375) | 1.6 (1.3 to 2.0) | -1.6 (-2.0 to -1.2) |
| GBM, same formula without Google | 0.839 (0.827 to 0.850) | 0.753 (0.732 to 0.773) | 0.354 (0.336 to 0.374) | 1.5 (1.1 to 1.9) | -1.5 (-1.9 to -1.1) |
| GBM, tables only | 0.837 (0.825 to 0.848) | 0.750 (0.729 to 0.770) | 0.354 (0.337 to 0.372) | 0.4 (0.3 to 0.8) | +0.2 (-0.1 to +0.6) |
| GBM told the facts by hand | 0.842 (0.829 to 0.853) | 0.757 (0.737 to 0.777) | 0.350 (0.333 to 0.369) | 0.4 (0.3 to 0.8) | +0.1 (-0.3 to +0.5) |
| Google, tables only | 0.782 (0.767 to 0.795) | 0.734 (0.711 to 0.754) | 0.363 (0.345 to 0.381) | 1.2 (0.9 to 1.6) | +1.0 (+0.6 to +1.4) |
| Average of GBM and Google | 0.815 (0.801 to 0.828) | 0.744 (0.723 to 0.765) | 0.358 (0.341 to 0.375) | 1.7 (1.3 to 2.1) | +1.7 (+1.3 to +2.1) |
| The product's past return rate | 0.765 (0.749 to 0.781) | 0.727 (0.705 to 0.748) | 0.364 (0.346 to 0.383) | 0.3 (0.2 to 0.8) | +0.1 (-0.3 to +0.6) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.810 (0.790 to 0.830) | 0.315 (0.296 to 0.334) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.015 to -0.007) | -0.003 (-0.007 to +0.002) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.070 (+0.059 to +0.082) | +0.024 (+0.013 to +0.036) | -0.020 (-0.026 to -0.013) |
| Regression minus GBM + Google | -0.011 (-0.015 to -0.007) | -0.002 (-0.007 to +0.002) | -0.001 (-0.004 to +0.001) |
| GBM minus Google | +0.081 (+0.071 to +0.093) | +0.027 (+0.016 to +0.038) | -0.021 (-0.027 to -0.015) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.002) | +0.000 (-0.001 to +0.001) | -0.002 (-0.004 to -0.000) |
| Google minus GBM + Google | -0.081 (-0.092 to -0.070) | -0.027 (-0.037 to -0.017) | +0.018 (+0.012 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.7% (14.7% to 16.8%) | 28.0% (26.8% to 29.4%) | 46.3% (44.9% to 47.9%) |
| GBM | 16.2% (15.2% to 17.4%) | 28.7% (27.3% to 30.1%) | 47.4% (45.8% to 48.9%) |
| Google | 13.6% (12.6% to 14.8%) | 26.0% (24.6% to 27.4%) | 43.7% (42.0% to 45.3%) |
| GBM + Google | 16.4% (15.3% to 17.4%) | 28.7% (27.3% to 30.0%) | 47.5% (46.0% to 48.9%) |
| GBM, same formula without Google | 16.2% (15.2% to 17.4%) | 28.7% (27.3% to 30.1%) | 47.4% (45.8% to 48.9%) |
| GBM, tables only | 16.1% (14.9% to 17.1%) | 28.1% (26.8% to 29.4%) | 46.9% (45.4% to 48.5%) |
| GBM told the facts by hand | 16.8% (15.7% to 18.0%) | 28.9% (27.5% to 30.3%) | 47.6% (46.1% to 49.1%) |
| Google, tables only | 15.0% (13.9% to 16.0%) | 26.2% (24.9% to 27.7%) | 44.3% (42.8% to 45.9%) |
| Average of GBM and Google | 15.6% (14.4% to 16.6%) | 27.0% (25.7% to 28.5%) | 46.2% (44.7% to 47.8%) |
| The product's past return rate | 13.1% (12.0% to 14.3%) | 24.0% (22.6% to 25.4%) | 42.9% (41.1% to 44.3%) |
| True odds (the ceiling) | 25.2% (24.4% to 25.9%) | 39.4% (38.3% to 40.4%) | 56.8% (55.7% to 57.8%) |

## Twin orders: 672, of 672 customers

27.4% (24.4% to 30.5%) came back. Saying that of every order would give a log loss of 0.587 (0.558 to 0.618).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.536 (0.486 to 0.583) | 0.625 (0.581 to 0.669) | 0.611 (0.557 to 0.663) | 8.6 (7.8 to 9.4) | -8.6 (-9.4 to -7.7) |
| GBM | 0.664 (0.624 to 0.702) | 0.659 (0.612 to 0.705) | 0.581 (0.531 to 0.631) | 7.1 (6.3 to 7.9) | -7.1 (-7.9 to -6.3) |
| Google | 0.617 (0.573 to 0.659) | 0.653 (0.607 to 0.697) | 0.639 (0.596 to 0.684) | 9.8 (8.6 to 11.6) | +9.3 (+7.6 to +11.1) |
| GBM + Google | 0.669 (0.628 to 0.706) | 0.659 (0.614 to 0.706) | 0.597 (0.545 to 0.650) | 9.6 (8.8 to 10.4) | -9.6 (-10.4 to -8.8) |
| GBM, same formula without Google | 0.664 (0.624 to 0.702) | 0.659 (0.612 to 0.705) | 0.596 (0.542 to 0.649) | 9.3 (8.5 to 10.1) | -9.3 (-10.1 to -8.5) |
| GBM, tables only | 0.538 (0.488 to 0.585) | 0.617 (0.573 to 0.661) | 0.616 (0.562 to 0.671) | 9.1 (8.3 to 9.9) | -9.1 (-9.9 to -8.3) |
| GBM told the facts by hand | 0.789 (0.759 to 0.816) | 0.704 (0.657 to 0.750) | 0.536 (0.495 to 0.579) | 2.1 (1.3 to 3.0) | -1.8 (-2.7 to -1.0) |
| Google, tables only | 0.530 (0.475 to 0.579) | 0.623 (0.577 to 0.668) | 0.609 (0.556 to 0.660) | 7.3 (6.4 to 8.3) | -6.6 (-7.5 to -5.7) |
| Average of GBM and Google | 0.677 (0.639 to 0.715) | 0.669 (0.624 to 0.713) | 0.556 (0.520 to 0.595) | 3.3 (2.5 to 4.5) | +1.1 (-0.0 to +2.3) |
| The product's past return rate | 0.488 (0.436 to 0.536) | 0.596 (0.552 to 0.638) | 0.626 (0.572 to 0.681) | 9.1 (8.2 to 9.9) | -9.1 (-9.9 to -8.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.783 (0.741 to 0.822) | 0.482 (0.441 to 0.526) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.129 (-0.154 to -0.106) | -0.034 (-0.054 to -0.015) | +0.030 (+0.019 to +0.041) |
| Regression minus Google | -0.081 (-0.138 to -0.022) | -0.028 (-0.076 to +0.017) | -0.028 (-0.084 to +0.030) |
| Regression minus GBM + Google | -0.133 (-0.160 to -0.108) | -0.034 (-0.054 to -0.014) | +0.014 (+0.004 to +0.025) |
| GBM minus Google | +0.048 (-0.000 to +0.096) | +0.006 (-0.038 to +0.047) | -0.058 (-0.107 to -0.006) |
| GBM minus GBM + Google | -0.004 (-0.010 to +0.001) | -0.000 (-0.004 to +0.004) | -0.016 (-0.022 to -0.010) |
| Google minus GBM + Google | -0.052 (-0.100 to -0.004) | -0.006 (-0.046 to +0.036) | +0.042 (-0.011 to +0.094) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.6% (8.4% to 10.7%) | 18.3% (16.5% to 20.3%) | 31.3% (28.9% to 33.4%) |
| GBM | 10.4% (9.4% to 11.6%) | 20.1% (18.5% to 22.1%) | 35.4% (33.0% to 37.7%) |
| Google | 7.5% (6.4% to 8.7%) | 16.1% (14.4% to 17.9%) | 29.9% (27.9% to 32.3%) |
| GBM + Google | 10.3% (9.2% to 11.6%) | 20.3% (18.4% to 21.9%) | 35.2% (33.0% to 37.5%) |
| GBM, same formula without Google | 10.4% (9.4% to 11.6%) | 20.1% (18.5% to 22.1%) | 35.4% (33.0% to 37.7%) |
| GBM, tables only | 9.3% (8.2% to 10.7%) | 18.1% (15.9% to 20.0%) | 31.4% (29.3% to 33.8%) |
| GBM told the facts by hand | 11.5% (10.3% to 12.5%) | 22.4% (21.1% to 23.9%) | 38.9% (37.0% to 41.0%) |
| Google, tables only | 8.1% (6.8% to 9.8%) | 17.1% (15.2% to 19.0%) | 32.7% (30.4% to 34.9%) |
| Average of GBM and Google | 11.6% (10.2% to 12.4%) | 19.3% (17.5% to 20.9%) | 32.8% (30.7% to 35.1%) |
| The product's past return rate | 8.9% (8.2% to 9.8%) | 16.7% (15.2% to 17.8%) | 30.4% (28.2% to 31.9%) |
| True odds (the ceiling) | 14.5% (13.8% to 15.2%) | 26.4% (25.4% to 27.5%) | 45.8% (44.3% to 47.2%) |

## Twins: 336 pairs, 274 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 274 | All pairs, 336 | The other customer told something that is no problem with this product, 174 | The other customer told only of something that is over, and said so, 49 | The other customer told only of somebody else's problem, 51 | The other customer told nothing on the subject, 62 |
|---|---|---|---|---|---|---|
| Regression | 55.1% (49.2% to 61.0%) | 52.4% (47.0% to 57.7%) | 55.2% (47.7% to 62.6%) | 61.2% (46.9% to 73.6%) | 49.0% (35.2% to 62.7%) | 40.3% (29.0% to 53.2%) |
| GBM | 79.2% (74.0% to 83.9%) | 74.1% (69.2% to 78.6%) | 77.0% (70.2% to 83.3%) | 83.7% (71.0% to 93.9%) | 82.3% (69.8% to 92.2%) | 51.6% (38.7% to 64.5%) |
| Google | 85.0% (80.3% to 89.0%) | 84.2% (79.9% to 87.8%) | 82.2% (75.8% to 87.9%) | 95.9% (86.3% to 100.0%) | 84.3% (72.0% to 94.1%) | 80.7% (69.2% to 90.3%) |
| GBM + Google | 81.4% (76.4% to 86.1%) | 78.3% (73.6% to 82.7%) | 78.7% (72.1% to 85.1%) | 85.7% (73.3% to 93.9%) | 86.3% (74.3% to 96.1%) | 64.5% (52.1% to 77.4%) |
| GBM, same formula without Google | 79.2% (74.0% to 83.9%) | 74.1% (69.2% to 78.6%) | 77.0% (70.2% to 83.3%) | 83.7% (71.0% to 93.9%) | 82.3% (69.8% to 92.2%) | 51.6% (38.7% to 64.5%) |
| GBM, tables only | 56.6% (50.6% to 62.4%) | 52.4% (47.0% to 57.7%) | 54.6% (47.1% to 62.1%) | 63.3% (49.3% to 75.5%) | 56.9% (43.1% to 70.6%) | 33.9% (22.6% to 46.3%) |
| GBM told the facts by hand | 95.3% (92.0% to 97.8%) | 93.8% (90.6% to 96.1%) | 98.9% (95.9% to 100.0%) | 79.6% (66.4% to 89.8%) | 98.0% (89.7% to 100.0%) | 87.1% (76.5% to 95.2%) |
| Google, tables only | 58.4% (52.5% to 64.2%) | 54.2% (48.8% to 59.5%) | 53.4% (46.0% to 60.9%) | 71.4% (57.6% to 83.7%) | 62.7% (49.0% to 76.5%) | 35.5% (22.6% to 48.4%) |
| Average of GBM and Google | 86.9% (82.3% to 90.9%) | 85.1% (80.9% to 89.0%) | 84.5% (78.4% to 89.7%) | 93.9% (83.5% to 100.0%) | 88.2% (76.6% to 96.1%) | 77.4% (65.6% to 87.1%) |
| The product's past return rate | 50.0% (44.1% to 55.9%) | 50.0% (44.7% to 55.3%) | 50.0% (42.6% to 57.4%) | 50.0% (36.5% to 63.5%) | 50.0% (36.8% to 63.2%) | 50.0% (37.9% to 62.1%) |
| True odds (the ceiling) | 97.1% (94.3% to 98.9%) | 97.3% (95.0% to 98.8%) | 97.7% (94.2% to 99.4%) | 100.0% (92.7% to 100.0%) | 92.2% (81.5% to 98.0%) | 98.4% (91.4% to 100.0%) |
| Google, no photos | 83.6% (78.7% to 88.0%) | 81.2% (76.7% to 85.4%) | 79.3% (72.7% to 85.6%) | 95.9% (86.3% to 100.0%) | 86.3% (74.3% to 96.1%) | 71.0% (58.7% to 82.3%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (44.3% to 56.1%) | 50.3% (45.0% to 55.6%) |
| More returns refused | 49.8% (43.9% to 55.7%) | 49.9% (44.5% to 55.2%) |
| More text by the customer | 55.5% (49.5% to 61.2%) | 53.4% (48.1% to 58.7%) |
| More conversations | 52.9% (47.0% to 58.8%) | 50.9% (45.6% to 56.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 78 | 0.71 (0.56 to 0.82) | 0.75 (0.61 to 0.85) | 0.44 (0.23 to 0.61) | 0.75 (0.62 to 0.85) |
| Runs into something told in words only | 66 | 0.71 (0.53 to 0.83) | 0.74 (0.56 to 0.85) | 0.37 (0.14 to 0.58) | 0.74 (0.57 to 0.85) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 11 | 0.66 (0.08 to 0.94) | 0.75 (0.16 to 0.98) | 0.70 (0.06 to 0.97) | 0.73 (0.12 to 0.99) |
| Runs into something never told | 96 | 0.70 (0.56 to 0.79) | 0.70 (0.56 to 0.80) | 0.66 (0.51 to 0.77) | 0.70 (0.56 to 0.79) |
| Runs into nothing | 3,818 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.74 to 0.77) | 0.84 (0.83 to 0.85) |
| False lead: told, but said to be over, or no problem here | 338 | 0.86 (0.82 to 0.90) | 0.86 (0.81 to 0.89) | 0.74 (0.67 to 0.79) | 0.86 (0.81 to 0.89) |
| Last contact by email | 1,421 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| Last contact by chat | 982 | 0.81 (0.77 to 0.83) | 0.82 (0.79 to 0.85) | 0.75 (0.71 to 0.78) | 0.82 (0.79 to 0.85) |
| Last contact by phone | 1,589 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.77 (0.74 to 0.79) | 0.85 (0.83 to 0.87) |
| 1 conversation | 682 | 0.78 (0.74 to 0.81) | 0.79 (0.76 to 0.83) | 0.75 (0.71 to 0.78) | 0.80 (0.76 to 0.83) |
| 2 or 3 conversations | 1,089 | 0.83 (0.80 to 0.85) | 0.83 (0.80 to 0.85) | 0.77 (0.73 to 0.79) | 0.83 (0.80 to 0.85) |
| 4 to 7 conversations | 1,110 | 0.82 (0.79 to 0.84) | 0.84 (0.81 to 0.86) | 0.75 (0.71 to 0.78) | 0.84 (0.81 to 0.86) |
| 8 or more conversations | 1,111 | 0.87 (0.85 to 0.88) | 0.88 (0.85 to 0.89) | 0.78 (0.75 to 0.80) | 0.87 (0.85 to 0.89) |
| Was denied a return before | 779 | 0.84 (0.81 to 0.87) | 0.85 (0.82 to 0.87) | 0.75 (0.71 to 0.78) | 0.85 (0.82 to 0.87) |
| Told the shop a fact while being denied a return (few) | 14 | 0.80 (0.40 to 0.96) | 0.81 (0.39 to 0.96) | 0.71 (0.17 to 0.93) | 0.81 (0.42 to 0.96) |
| Never denied a return | 3,213 | 0.82 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| Had an approved return that was never sent | 819 | 0.83 (0.80 to 0.85) | 0.84 (0.82 to 0.87) | 0.77 (0.74 to 0.80) | 0.84 (0.82 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 7 | 0.54 | 0.57 | 0.75 | 0.57 |
| No approved return left unsent | 3,173 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| Customer for less than a year | 498 | 0.76 (0.71 to 0.80) | 0.76 (0.72 to 0.80) | 0.69 (0.63 to 0.74) | 0.76 (0.72 to 0.80) |
| Customer for a year or more | 3,494 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.78) | 0.85 (0.83 to 0.86) |
| On sale for less than 3 months | 235 | 0.76 (0.69 to 0.82) | 0.79 (0.73 to 0.84) | 0.65 (0.57 to 0.72) | 0.79 (0.73 to 0.84) |
| On sale for 3 months or more | 3,757 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.75 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 2,477 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| At least one photo | 1,515 | 0.84 (0.83 to 0.86) | 0.86 (0.84 to 0.87) | 0.76 (0.74 to 0.79) | 0.85 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 317 | 76.0% (71.0% to 80.8%) | 257 | 87.5% (83.0% to 91.0%) | 81.7% (76.5% to 86.4%) |
| told by photo only | 72 | 38.9% (27.8% to 50.4%) | 71 | 73.2% (62.0% to 84.5%) | 46.5% (35.2% to 58.0%) |
| told in words and by photo (few) | 19 | 73.7% (50.8% to 90.0%) | 8 | 75.0% | 75.0% |
| never told | 92 | 2.2% (0.0% to 7.6%) | 0 | - | - |
| told less than 3 months ago | 35 | 68.6% (51.4% to 82.9%) | 15 | 100.0% (79.6% to 100.0%) | 73.3% (46.7% to 93.3%) |
| told 3 to 12 months ago | 90 | 73.3% (63.4% to 82.2%) | 74 | 89.2% (80.1% to 96.0%) | 70.3% (59.1% to 79.7%) |
| told 1 to 2 years ago | 94 | 69.2% (59.2% to 77.7%) | 78 | 83.3% (73.5% to 91.0%) | 85.9% (76.5% to 92.3%) |
| told more than 2 years ago | 189 | 67.7% (60.8% to 74.1%) | 169 | 81.1% (74.5% to 87.0%) | 70.4% (63.1% to 76.9%) |
| told by email | 160 | 65.6% (58.0% to 73.1%) | 136 | 82.3% (75.1% to 89.0%) | 71.3% (63.2% to 79.4%) |
| told by chat | 111 | 68.5% (59.2% to 77.1%) | 87 | 80.5% (70.9% to 87.4%) | 66.7% (56.2% to 75.9%) |
| told by phone | 137 | 74.5% (66.5% to 81.8%) | 113 | 89.4% (82.3% to 94.7%) | 83.2% (75.2% to 90.3%) |
| told no fact while being denied a return | 393 | 69.5% (64.7% to 74.2%) | 322 | 85.1% (80.8% to 88.8%) | 73.6% (68.3% to 78.3%) |
| told a fact while being denied a return (few) | 15 | 66.7% (41.7% to 86.7%) | 14 | 64.3% (35.7% to 85.7%) | 85.7% (60.1% to 100.0%) |
| told no fact about a return approved but never sent | 401 | 69.3% (64.6% to 73.8%) | 333 | 84.1% (79.8% to 88.0%) | 73.9% (68.9% to 78.7%) |
| told a fact about a return approved but never sent (few) | 7 | 71.4% | 3 | 100.0% | 100.0% |
| 1 conversation | 65 | 70.8% (58.8% to 81.5%) | 55 | 85.5% (73.8% to 94.5%) | 74.6% (61.7% to 85.5%) |
| 2 or 3 conversations | 138 | 73.9% (66.0% to 80.5%) | 125 | 83.2% (75.7% to 88.8%) | 72.8% (64.4% to 80.0%) |
| 4 to 7 conversations | 122 | 65.6% (56.8% to 74.6%) | 101 | 85.2% (76.9% to 92.1%) | 83.2% (74.7% to 90.1%) |
| 8 or more conversations | 83 | 66.3% (55.4% to 76.5%) | 55 | 83.6% (71.7% to 92.7%) | 60.0% (46.8% to 72.7%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| tall (few) | 29 | 55.2% (34.5% to 72.4%) | 21 | 71.4% (50.0% to 90.5%) | 66.7% (42.9% to 85.7%) | 23 | 0.0% (0.0% to 15.5%) |
| petite (few) | 28 | 50.0% (29.6% to 69.0%) | 21 | 81.0% (60.0% to 95.2%) | 66.7% (45.4% to 85.7%) | 34 | 5.9% (0.0% to 19.1%) |
| orders_to_compare (few) | 27 | 3.7% (0.0% to 18.3%) | 15 | 73.3% (48.0% to 93.3%) | 80.0% (53.3% to 100.0%) | 65 | 1.5% (0.0% to 8.2%) |
| iphone_home (few) | 26 | 73.1% (53.9% to 88.5%) | 24 | 91.7% (74.2% to 100.0%) | 95.8% (79.8% to 100.0%) | 36 | 0.0% (0.0% to 9.6%) |
| hates_assembly (few) | 20 | 45.0% (25.0% to 65.8%) | 19 | 68.4% (46.0% to 89.5%) | 57.9% (36.3% to 79.0%) | 4 | 0.0% |
| android_home (few) | 17 | 88.2% (65.7% to 100.0%) | 15 | 93.3% (70.2% to 100.0%) | 100.0% (79.6% to 100.0%) | 27 | 0.0% (0.0% to 12.5%) |
| no_apps (few) | 17 | 94.1% (73.0% to 100.0%) | 17 | 100.0% (81.6% to 100.0%) | 94.1% (73.0% to 100.0%) | 8 | 0.0% |
| wool_itch (few) | 17 | 100.0% (81.6% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 69.2% (38.5% to 92.3%) | 34 | 0.0% (0.0% to 10.2%) |
| wide_feet (few) | 16 | 100.0% (80.6% to 100.0%) | 12 | 83.3% (55.2% to 100.0%) | 75.0% (46.8% to 100.0%) | 18 | 5.6% (0.0% to 25.9%) |
| hates_synthetics (few) | 15 | 73.3% (46.7% to 93.8%) | 12 | 91.7% (64.6% to 100.0%) | 83.3% (55.2% to 100.0%) | 56 | 3.6% (0.0% to 12.2%) |
| low_sugar (few) | 14 | 85.7% (60.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 70.0% (39.7% to 100.0%) | 9 | 0.0% |
| no_drilling (few) | 13 | 100.0% (77.2% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 83.3% (55.2% to 100.0%) | 13 | 0.0% (0.0% to 22.8%) |
| vegan (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 100.0% | 100.0% | 18 | 16.7% (0.0% to 39.2%) |
| helps_parent (few) | 12 | 8.3% (0.0% to 35.4%) | 10 | 50.0% (20.0% to 80.0%) | 50.0% (20.0% to 80.0%) | 21 | 0.0% (0.0% to 16.8%) |
| sleeps_hot (few) | 12 | 100.0% (75.8% to 100.0%) | 11 | 100.0% (74.1% to 100.0%) | 81.8% (52.3% to 100.0%) | 7 | 14.3% |
| tiny_counter (few) | 12 | 75.0% (46.8% to 100.0%) | 12 | 75.0% (46.8% to 100.0%) | 58.3% (31.9% to 83.5%) | 16 | 0.0% (0.0% to 19.4%) |
| induction_hob (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 66.7% | 12 | 0.0% (0.0% to 25.9%) |
| between_sizes (few) | 9 | 66.7% | 7 | 85.7% | 71.4% | 38 | 13.2% (2.7% to 27.3%) |
| nickel_allergy (few) | 9 | 100.0% | 7 | 85.7% | 57.1% | 6 | 0.0% |
| partner_vetoes (few) | 9 | 44.4% | 4 | 100.0% | 50.0% | 23 | 0.0% (0.0% to 15.5%) |
| big_dog (few) | 8 | 100.0% | 7 | 71.4% | 57.1% | 6 | 0.0% |
| small_hands (few) | 8 | 62.5% | 8 | 75.0% | 62.5% | 4 | 0.0% |
| no_outdoor_space (few) | 7 | 100.0% | 4 | 100.0% | 75.0% | 8 | 0.0% |
| no_plastic_food (few) | 7 | 100.0% | 7 | 100.0% | 85.7% | 5 | 0.0% |
| one_event (few) | 6 | 0.0% | 6 | 83.3% | 50.0% | 14 | 0.0% (0.0% to 24.2%) |
| fragrance_sensitive (few) | 5 | 100.0% | 4 | 100.0% | 50.0% | 11 | 0.0% (0.0% to 27.8%) |
| gluten_free (few) | 5 | 100.0% | 4 | 100.0% | 75.0% | 10 | 0.0% (0.0% to 27.8%) |
| heavy_chewer (few) | 5 | 80.0% | 5 | 100.0% | 40.0% | 7 | 14.3% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 10 | 0.0% (0.0% to 27.8%) |
| old_wiring (few) | 5 | 20.0% | 5 | 60.0% | 60.0% | 4 | 0.0% |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 7 | 0.0% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 9 | 11.1% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 8 | 0.0% |
| narrow_feet (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 12 | 0.0% (0.0% to 24.2%) |
| picky_cat (few) | 3 | 66.7% | 3 | 66.7% | 100.0% | 7 | 14.3% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 4 | 25.0% |
| no_caffeine (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 5 | 0.0% |
| weak_wifi (few) | 2 | 100.0% | 2 | 50.0% | 100.0% | 3 | 0.0% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 8 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |
| wrist_injury (few) | 0 | - | 0 | - | - | 1 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 3,811 | 72 | 0.950 (0.926 to 0.971) | 61.1% (49.4% to 72.2%) | 0.9% (0.6% to 1.3%) |
| twins | 672 | 336 | 0.924 (0.903 to 0.943) | 71.1% (66.1% to 75.9%) | 2.4% (0.9% to 4.6%) |

### What the photos add

Everyday orders with a photo in view, 1,515: ranking score 0.765 (0.740 to 0.787) with photos, 0.776 (0.752 to 0.797) without, difference -0.011 (-0.019 to -0.003).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 257 | 87.5% (83.0% to 91.4%) | 87.9% (83.4% to 91.8%) | -0.4 (-2.1 to +1.3) |
| told by photo only | 71 | 73.2% (62.0% to 83.1%) | 57.8% (46.2% to 69.0%) | +15.5 (+5.6 to +25.4) |
| told in words and by photo (few) | 8 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 100 | 62 | -0.07 (-0.22 to +0.09) | -0.01 (-0.13 to +0.10) | -0.06 (-0.18 to +0.06) |
| twins, over or somebody else's, against all others | 100 | 236 | -0.16 (-0.29 to -0.01) | -0.04 (-0.14 to +0.08) | -0.08 (-0.18 to +0.03) |
| twins, over | 49 | 62 | -0.15 (-0.33 to +0.04) | +0.01 (-0.13 to +0.16) | -0.07 (-0.20 to +0.07) |
| twins, somebody else's | 51 | 62 | +0.00 (-0.19 to +0.22) | -0.03 (-0.20 to +0.13) | -0.05 (-0.21 to +0.12) |
| twins, no problem with this product | 174 | 62 | +0.12 (-0.03 to +0.26) | +0.03 (-0.09 to +0.16) | +0.03 (-0.10 to +0.15) |
| everyday, any | 314 | 3333 | +0.09 (-0.00 to +0.18) | +0.03 (-0.04 to +0.10) | +0.03 (-0.04 to +0.09) |
| everyday, over | 10 | 3333 | -0.16 (-0.53 to +0.29) | +0.14 (-0.16 to +0.50) | +0.03 (-0.25 to +0.37) |
| everyday, no problem with this product | 306 | 3333 | +0.09 (+0.00 to +0.18) | +0.03 (-0.04 to +0.10) | +0.03 (-0.04 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 4,664 | 0 | 0 | 32,336,666 | 5,236 | 41,484 | 0.63 |
| test | tables | 4,666 | 0 | 0 | 19,431,257 | 3,272 | 24,889 | 0.48 |
| test | no_photos | 1,776 | 0 | 0 | 16,272,714 | 7,988 | 39,844 | 0.58 |
| past | messy | 2,351 | 0 | 0 | 9,990,861 | 3,200 | 27,240 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KX2N3MZ8DCD | Fleece Blanket, Full/Queen | 16% | 12% | 51% | 12% | 39% | no |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 20% | 26% | no |
| Twins: told something that is no problem with this product | K43SDYRFHKA | Hungarian Goose Down Comforter, Queen | 18% | 17% | 22% | 15% | 13% | yes |
| Twins: told only old news or somebody else's problem | KGSZZEX2M22 | Floor Futon Mattress, Full | 16% | 17% | 15% | 15% | 26% | no |
| Twins: told nothing on the subject | KAM9JGRTNMD | Tufted Chaise Lounge | 13% | 13% | 17% | 12% | 3% | yes |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 27% | 70% | yes |
| Everyday: runs into something a photo showed | KCP9WZ9Y36A | Women's Single-Breasted Blazer | 28% | 29% | 36% | 23% | 40% | yes |
| Everyday: runs into something never told | KGESJR8GV6B | Women's Satin Pajama Set, Notch Collar | 27% | 24% | 29% | 20% | 65% | yes |
| Everyday: a false lead | KCXY3QZBRX2 | Universal Phone Grip and Stand | 13% | 11% | 12% | 10% | 8% | no |
| Everyday: runs into nothing and came back | K5MGXYYANMB | High-Visibility Safety Vest, Class 2 | 14% | 15% | 20% | 15% | 20% | yes |
| Everyday: runs into nothing and was kept | KWEWYYARSRJ | 0.7 cu ft Microwave, 700 W | 10% | 9% | 11% | 9% | 4% | no |
| All test orders: the customer told a fact while being denied a return | KQXB96J62N4 | Collagen Peptides, Unflavored, 20 oz | 3% | 5% | 17% | 5% | 6% | no |
