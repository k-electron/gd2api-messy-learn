# Report: live-test

> **PROVISIONAL: 4,760 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 2,413 of 9,410 past orders.**

Made 2026-12-29 23:40 UTC from 4,760 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.082 (-0.092 to -0.071), n = 4,073 of 2,387 customers<br>What M1 can show is limited: 80 of these orders (2.0% (1.6% to 2.5%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.010 to 0.019) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.080 (-0.091 to -0.069), n = 4,073 of 2,387 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.002 (-0.003 to -0.001), n = 4,073 of 2,387 customers<br>With doubt about the formula's weights: -0.002 (-0.008 to +0.005). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.032 to -0.018), n = 4,073 of 2,387 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | undecided, so far | Google, hard twins: right twins 84.6% (79.9% to 88.5%), n = 279<br>Google minus GBM, hard twins: right twins +5.7 (+0.0 to +11.3) points, n = 279<br>Hard pairs whose other customer told of something harmless here, 178: Google 81.5% (75.1% to 87.1%), GBM 76.4% (69.7% to 82.6%).<br>Hard pairs whose other customer told of something over, and said so, 49: Google 95.9% (86.3% to 100.0%), GBM 83.7% (71.0% to 93.9%).<br>Of these, an agent answered that it does not stand in the way (few), 28: Google 92.9% (77.3% to 100.0%), GBM 75.0% (56.6% to 89.3%).<br>Of these, an agent did not answer that it does not stand in the way (few), 21: Google 100.0% (84.5% to 100.0%), GBM 95.2% (77.3% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 52: Google 84.6% (72.5% to 94.2%), GBM 82.7% (70.3% to 92.3%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.3 (2.9 to 3.8) points, n = 4,073 of 2,387 customers<br>Google, everyday: too high (+) or too low (-) by +3.3 (+2.9 to +3.8) points, n = 4,073 of 2,387 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 75.6% (61.3% to 86.7%), n = 45<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 66.7% (52.1% to 80.0%), n = 45<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +8.9 (-2.2 to +20.0) points, n = 45<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 45 pairs: 75.6% (61.3% to 86.7%) with photos, 66.7% (52.1% to 80.0%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 25 pairs (few) remain without the 20 in which a customer's words describe another view than the picture: 72.0% (52.4% to 88.0%) with photos, 64.0% (44.0% to 84.0%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 51 hard pairs told by photo only: 78.4% (65.4% to 88.3%) with photos, 70.6% (57.0% to 84.3%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.9% (42.3% to 68.6%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.041 (-0.200 to 0.113), n = 64 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.002 (-0.001 to +0.004), n = 4,073 of 2,387 customers<br>The gain is too small to matter. |

## Everyday orders: 4,073, of 2,387 customers

Orders of one customer are alike, so they tell as much as 3,101 independent orders would about the true odds, and as 4,004 about what came back.

14.1% (13.0% to 15.1%) came back. Saying that of every order would give a log loss of 0.407 (0.388 to 0.425).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.827 (0.814 to 0.838) | 0.747 (0.725 to 0.769) | 0.357 (0.339 to 0.376) | 0.3 (0.2 to 0.7) | +0.2 (-0.1 to +0.6) |
| GBM | 0.838 (0.826 to 0.849) | 0.750 (0.727 to 0.772) | 0.356 (0.338 to 0.375) | 0.4 (0.3 to 0.8) | +0.1 (-0.3 to +0.5) |
| Google | 0.756 (0.741 to 0.771) | 0.724 (0.701 to 0.746) | 0.376 (0.358 to 0.395) | 3.3 (2.9 to 3.8) | +3.3 (+2.9 to +3.8) |
| GBM + Google | 0.837 (0.825 to 0.847) | 0.749 (0.727 to 0.771) | 0.358 (0.339 to 0.378) | 1.4 (1.1 to 1.8) | -1.4 (-1.8 to -1.1) |
| GBM, same formula without Google | 0.838 (0.826 to 0.849) | 0.750 (0.727 to 0.772) | 0.358 (0.339 to 0.377) | 1.5 (1.2 to 1.9) | -1.4 (-1.8 to -1.0) |
| GBM, tables only | 0.836 (0.824 to 0.847) | 0.747 (0.724 to 0.769) | 0.357 (0.340 to 0.376) | 0.4 (0.3 to 0.8) | +0.2 (-0.1 to +0.6) |
| GBM told the facts by hand | 0.841 (0.829 to 0.852) | 0.754 (0.732 to 0.776) | 0.353 (0.335 to 0.372) | 0.4 (0.3 to 0.8) | +0.1 (-0.3 to +0.4) |
| Google, tables only | 0.781 (0.767 to 0.795) | 0.731 (0.708 to 0.753) | 0.366 (0.348 to 0.385) | 1.2 (0.8 to 1.6) | +1.0 (+0.6 to +1.4) |
| Average of GBM and Google | 0.814 (0.801 to 0.826) | 0.742 (0.719 to 0.764) | 0.361 (0.343 to 0.379) | 1.7 (1.3 to 2.1) | +1.7 (+1.3 to +2.1) |
| The product's past return rate | 0.765 (0.750 to 0.780) | 0.722 (0.699 to 0.745) | 0.368 (0.349 to 0.387) | 0.3 (0.2 to 0.8) | +0.1 (-0.4 to +0.5) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.807 (0.787 to 0.827) | 0.318 (0.300 to 0.338) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.011 (-0.015 to -0.007) | -0.002 (-0.007 to +0.002) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.070 (+0.059 to +0.082) | +0.023 (+0.011 to +0.035) | -0.019 (-0.025 to -0.012) |
| Regression minus GBM + Google | -0.010 (-0.014 to -0.006) | -0.002 (-0.006 to +0.003) | -0.001 (-0.004 to +0.001) |
| GBM minus Google | +0.082 (+0.071 to +0.092) | +0.025 (+0.015 to +0.036) | -0.020 (-0.026 to -0.013) |
| GBM minus GBM + Google | +0.002 (+0.001 to +0.003) | +0.001 (-0.001 to +0.002) | -0.002 (-0.004 to -0.000) |
| Google minus GBM + Google | -0.080 (-0.091 to -0.070) | -0.025 (-0.036 to -0.013) | +0.018 (+0.011 to +0.025) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.7% (14.7% to 16.8%) | 28.1% (26.8% to 29.5%) | 46.4% (44.9% to 48.0%) |
| GBM | 16.3% (15.3% to 17.4%) | 28.8% (27.4% to 30.1%) | 47.3% (45.9% to 48.8%) |
| Google | 13.6% (12.6% to 14.8%) | 26.0% (24.5% to 27.4%) | 43.6% (41.9% to 45.1%) |
| GBM + Google | 16.0% (15.0% to 17.2%) | 28.7% (27.4% to 30.0%) | 47.5% (46.0% to 48.9%) |
| GBM, same formula without Google | 16.3% (15.3% to 17.4%) | 28.8% (27.4% to 30.1%) | 47.3% (45.9% to 48.8%) |
| GBM, tables only | 16.1% (14.9% to 17.1%) | 28.2% (26.9% to 29.5%) | 46.9% (45.5% to 48.5%) |
| GBM told the facts by hand | 16.9% (15.7% to 17.9%) | 28.9% (27.7% to 30.4%) | 47.5% (46.2% to 49.1%) |
| Google, tables only | 15.0% (13.9% to 15.9%) | 26.2% (24.8% to 27.6%) | 44.4% (42.9% to 46.0%) |
| Average of GBM and Google | 15.7% (14.5% to 16.7%) | 27.0% (25.6% to 28.4%) | 46.1% (44.7% to 47.8%) |
| The product's past return rate | 13.3% (12.2% to 14.4%) | 24.1% (22.7% to 25.6%) | 43.0% (41.2% to 44.6%) |
| True odds (the ceiling) | 25.1% (24.4% to 25.8%) | 39.3% (38.3% to 40.4%) | 56.8% (55.8% to 57.8%) |

## Twin orders: 687, of 687 customers

27.4% (24.3% to 30.5%) came back. Saying that of every order would give a log loss of 0.587 (0.557 to 0.617).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.534 (0.484 to 0.582) | 0.626 (0.581 to 0.669) | 0.610 (0.557 to 0.665) | 8.4 (7.6 to 9.3) | -8.4 (-9.2 to -7.6) |
| GBM | 0.664 (0.623 to 0.702) | 0.658 (0.612 to 0.702) | 0.581 (0.531 to 0.634) | 7.0 (6.1 to 7.8) | -7.0 (-7.8 to -6.1) |
| Google | 0.618 (0.574 to 0.658) | 0.653 (0.610 to 0.696) | 0.638 (0.594 to 0.683) | 9.9 (8.6 to 11.7) | +9.4 (+7.6 to +11.2) |
| GBM + Google | 0.662 (0.621 to 0.700) | 0.656 (0.611 to 0.702) | 0.596 (0.543 to 0.652) | 9.2 (8.4 to 10.0) | -9.2 (-10.0 to -8.4) |
| GBM, same formula without Google | 0.664 (0.623 to 0.702) | 0.658 (0.612 to 0.702) | 0.595 (0.542 to 0.650) | 9.2 (8.4 to 10.0) | -9.2 (-10.0 to -8.4) |
| GBM, tables only | 0.536 (0.486 to 0.583) | 0.617 (0.573 to 0.661) | 0.616 (0.561 to 0.674) | 9.0 (8.1 to 9.8) | -9.0 (-9.8 to -8.1) |
| GBM told the facts by hand | 0.789 (0.761 to 0.816) | 0.702 (0.655 to 0.747) | 0.538 (0.495 to 0.583) | 1.9 (1.2 to 2.8) | -1.7 (-2.6 to -0.8) |
| Google, tables only | 0.527 (0.474 to 0.578) | 0.620 (0.576 to 0.664) | 0.610 (0.555 to 0.665) | 7.2 (6.2 to 8.2) | -6.5 (-7.4 to -5.5) |
| Average of GBM and Google | 0.678 (0.640 to 0.715) | 0.669 (0.625 to 0.713) | 0.556 (0.517 to 0.596) | 3.2 (2.5 to 4.4) | +1.2 (+0.0 to +2.4) |
| The product's past return rate | 0.487 (0.435 to 0.536) | 0.599 (0.555 to 0.644) | 0.624 (0.569 to 0.681) | 8.9 (8.0 to 9.8) | -8.9 (-9.8 to -8.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.783 (0.742 to 0.821) | 0.483 (0.441 to 0.526) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.130 (-0.155 to -0.107) | -0.032 (-0.052 to -0.014) | +0.029 (+0.019 to +0.040) |
| Regression minus Google | -0.083 (-0.140 to -0.030) | -0.027 (-0.073 to +0.017) | -0.028 (-0.084 to +0.027) |
| Regression minus GBM + Google | -0.127 (-0.153 to -0.103) | -0.031 (-0.051 to -0.011) | +0.014 (+0.005 to +0.024) |
| GBM minus Google | +0.046 (-0.002 to +0.092) | +0.005 (-0.036 to +0.044) | -0.057 (-0.106 to -0.007) |
| GBM minus GBM + Google | +0.002 (-0.004 to +0.008) | +0.001 (-0.003 to +0.006) | -0.015 (-0.020 to -0.009) |
| Google minus GBM + Google | -0.044 (-0.091 to +0.005) | -0.004 (-0.044 to +0.039) | +0.042 (-0.012 to +0.095) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 9.6% (8.3% to 10.7%) | 18.4% (16.5% to 20.3%) | 31.1% (29.0% to 33.2%) |
| GBM | 10.4% (9.3% to 11.6%) | 20.4% (18.6% to 22.1%) | 35.4% (33.1% to 37.4%) |
| Google | 7.6% (6.4% to 8.8%) | 16.2% (14.6% to 18.0%) | 30.1% (27.9% to 32.5%) |
| GBM + Google | 10.6% (9.6% to 11.8%) | 20.0% (18.2% to 21.5%) | 35.6% (33.4% to 37.6%) |
| GBM, same formula without Google | 10.4% (9.3% to 11.6%) | 20.4% (18.6% to 22.1%) | 35.4% (33.1% to 37.4%) |
| GBM, tables only | 9.3% (8.2% to 10.7%) | 17.9% (15.9% to 19.9%) | 31.4% (29.2% to 33.7%) |
| GBM told the facts by hand | 11.5% (10.4% to 12.5%) | 22.5% (21.1% to 24.0%) | 38.9% (37.1% to 41.0%) |
| Google, tables only | 8.1% (6.8% to 9.7%) | 17.0% (15.2% to 19.0%) | 32.6% (30.3% to 34.8%) |
| Average of GBM and Google | 11.6% (10.2% to 12.4%) | 19.4% (17.6% to 20.9%) | 33.0% (30.8% to 35.2%) |
| The product's past return rate | 8.9% (8.2% to 9.9%) | 16.7% (15.3% to 17.9%) | 30.4% (28.4% to 32.1%) |
| True odds (the ceiling) | 14.5% (13.8% to 15.2%) | 26.5% (25.4% to 27.6%) | 45.9% (44.4% to 47.3%) |

## Twins: 343 pairs, 279 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 279 | All pairs, 343 | The other customer told something that is no problem with this product, 178 | The other customer told only of something that is over, and said so, 49 | The other customer told only of somebody else's problem, 52 | The other customer told nothing on the subject, 64 |
|---|---|---|---|---|---|---|
| Regression | 54.5% (48.4% to 60.2%) | 51.9% (46.6% to 57.1%) | 54.5% (47.2% to 61.8%) | 61.2% (46.9% to 73.6%) | 48.1% (34.6% to 61.5%) | 40.6% (28.1% to 53.1%) |
| GBM | 78.8% (73.7% to 83.5%) | 74.1% (69.2% to 78.4%) | 76.4% (69.7% to 82.6%) | 83.7% (71.0% to 93.9%) | 82.7% (70.3% to 92.3%) | 53.1% (40.6% to 65.6%) |
| Google | 84.6% (79.9% to 88.5%) | 84.0% (79.7% to 87.8%) | 81.5% (74.7% to 87.1%) | 95.9% (86.3% to 100.0%) | 84.6% (72.5% to 94.2%) | 81.2% (70.0% to 90.6%) |
| GBM + Google | 80.7% (75.6% to 85.0%) | 76.7% (71.9% to 81.0%) | 79.2% (72.7% to 85.4%) | 81.6% (68.6% to 91.8%) | 84.6% (72.5% to 94.2%) | 59.4% (46.9% to 71.9%) |
| GBM, same formula without Google | 78.8% (73.7% to 83.5%) | 74.1% (69.2% to 78.4%) | 76.4% (69.7% to 82.6%) | 83.7% (71.0% to 93.9%) | 82.7% (70.3% to 92.3%) | 53.1% (40.6% to 65.6%) |
| GBM, tables only | 56.3% (50.4% to 62.0%) | 52.2% (46.9% to 57.4%) | 53.9% (46.6% to 61.2%) | 63.3% (49.3% to 75.5%) | 57.7% (44.2% to 71.2%) | 34.4% (21.9% to 46.6%) |
| GBM told the facts by hand | 95.3% (92.2% to 97.5%) | 93.9% (90.8% to 96.2%) | 98.9% (96.0% to 100.0%) | 79.6% (66.4% to 89.8%) | 98.1% (89.9% to 100.0%) | 87.5% (77.2% to 95.3%) |
| Google, tables only | 58.4% (52.3% to 64.2%) | 54.2% (48.7% to 59.8%) | 53.4% (46.1% to 60.7%) | 71.4% (57.6% to 83.7%) | 63.5% (49.9% to 76.9%) | 35.9% (23.4% to 48.2%) |
| Average of GBM and Google | 86.7% (82.3% to 90.7%) | 85.1% (81.0% to 88.9%) | 84.3% (78.1% to 89.3%) | 93.9% (83.5% to 100.0%) | 88.5% (77.0% to 96.2%) | 78.1% (66.6% to 87.5%) |
| The product's past return rate | 50.0% (44.2% to 55.8%) | 50.0% (44.7% to 55.3%) | 50.0% (42.7% to 57.3%) | 50.0% (36.5% to 63.5%) | 50.0% (36.9% to 63.1%) | 50.0% (38.1% to 61.9%) |
| True odds (the ceiling) | 97.1% (94.4% to 98.9%) | 97.4% (95.1% to 98.8%) | 97.8% (94.4% to 99.4%) | 100.0% (92.7% to 100.0%) | 92.3% (81.8% to 98.1%) | 98.4% (91.7% to 100.0%) |
| Google, no photos | 83.2% (78.3% to 87.5%) | 81.0% (76.6% to 85.1%) | 78.6% (72.1% to 84.8%) | 95.9% (86.3% to 100.0%) | 86.5% (74.7% to 94.2%) | 71.9% (59.9% to 82.8%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.2% (44.4% to 56.0%) | 50.3% (45.0% to 55.5%) |
| More returns refused | 49.8% (44.0% to 55.6%) | 49.9% (44.6% to 55.1%) |
| More text by the customer | 55.2% (49.3% to 60.9%) | 53.2% (47.9% to 58.6%) |
| More conversations | 52.9% (47.0% to 58.7%) | 51.0% (45.8% to 56.3%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 80 | 0.72 (0.57 to 0.83) | 0.75 (0.61 to 0.85) | 0.45 (0.25 to 0.63) | 0.75 (0.60 to 0.85) |
| Runs into something told in words only | 68 | 0.72 (0.54 to 0.84) | 0.75 (0.58 to 0.87) | 0.39 (0.15 to 0.59) | 0.74 (0.57 to 0.86) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 11 | 0.66 (0.08 to 0.94) | 0.75 (0.16 to 0.98) | 0.70 (0.06 to 0.97) | 0.68 (0.03 to 0.96) |
| Runs into something never told | 99 | 0.71 (0.57 to 0.81) | 0.71 (0.59 to 0.81) | 0.67 (0.53 to 0.78) | 0.71 (0.57 to 0.81) |
| Runs into nothing | 3,894 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.75 (0.73 to 0.77) | 0.84 (0.82 to 0.85) |
| False lead: told, but said to be over, or no problem here | 343 | 0.86 (0.82 to 0.90) | 0.86 (0.81 to 0.89) | 0.74 (0.67 to 0.79) | 0.85 (0.81 to 0.89) |
| Last contact by email | 1,452 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.75 (0.73 to 0.78) | 0.83 (0.81 to 0.85) |
| Last contact by chat | 1,000 | 0.81 (0.78 to 0.83) | 0.82 (0.80 to 0.85) | 0.75 (0.71 to 0.78) | 0.82 (0.79 to 0.85) |
| Last contact by phone | 1,621 | 0.84 (0.82 to 0.86) | 0.85 (0.84 to 0.87) | 0.76 (0.74 to 0.78) | 0.85 (0.83 to 0.86) |
| 1 conversation | 698 | 0.78 (0.74 to 0.81) | 0.79 (0.76 to 0.82) | 0.75 (0.71 to 0.78) | 0.79 (0.76 to 0.82) |
| 2 or 3 conversations | 1,105 | 0.83 (0.80 to 0.85) | 0.83 (0.80 to 0.85) | 0.77 (0.73 to 0.79) | 0.83 (0.80 to 0.85) |
| 4 to 7 conversations | 1,135 | 0.82 (0.79 to 0.84) | 0.84 (0.81 to 0.85) | 0.75 (0.71 to 0.77) | 0.83 (0.81 to 0.85) |
| 8 or more conversations | 1,135 | 0.87 (0.85 to 0.88) | 0.87 (0.85 to 0.89) | 0.77 (0.75 to 0.80) | 0.87 (0.85 to 0.89) |
| Was denied a return before | 793 | 0.84 (0.81 to 0.87) | 0.85 (0.82 to 0.87) | 0.75 (0.71 to 0.78) | 0.84 (0.81 to 0.87) |
| Told the shop a fact while being denied a return (few) | 14 | 0.80 (0.40 to 0.96) | 0.81 (0.39 to 0.96) | 0.71 (0.17 to 0.93) | 0.80 (0.38 to 0.95) |
| Never denied a return | 3,280 | 0.82 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.78) | 0.83 (0.82 to 0.85) |
| Had an approved return that was never sent | 836 | 0.83 (0.79 to 0.85) | 0.84 (0.81 to 0.87) | 0.77 (0.73 to 0.80) | 0.84 (0.81 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 7 | 0.54 | 0.57 | 0.75 | 0.54 |
| No approved return left unsent | 3,237 | 0.83 (0.81 to 0.84) | 0.84 (0.82 to 0.85) | 0.76 (0.74 to 0.77) | 0.83 (0.82 to 0.85) |
| Customer for less than a year | 508 | 0.75 (0.71 to 0.80) | 0.76 (0.71 to 0.80) | 0.69 (0.64 to 0.74) | 0.76 (0.71 to 0.80) |
| Customer for a year or more | 3,565 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.76 (0.75 to 0.78) | 0.85 (0.83 to 0.86) |
| On sale for less than 3 months | 238 | 0.76 (0.69 to 0.81) | 0.79 (0.72 to 0.84) | 0.64 (0.55 to 0.71) | 0.78 (0.72 to 0.84) |
| On sale for 3 months or more | 3,835 | 0.83 (0.82 to 0.84) | 0.84 (0.83 to 0.85) | 0.76 (0.74 to 0.78) | 0.84 (0.83 to 0.85) |
| No photo in any conversation | 2,523 | 0.82 (0.80 to 0.83) | 0.83 (0.81 to 0.84) | 0.75 (0.73 to 0.77) | 0.83 (0.81 to 0.84) |
| At least one photo | 1,550 | 0.84 (0.83 to 0.86) | 0.85 (0.84 to 0.87) | 0.76 (0.74 to 0.79) | 0.85 (0.83 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 324 | 75.9% (71.0% to 80.3%) | 262 | 87.0% (82.4% to 91.2%) | 81.7% (76.5% to 86.3%) |
| told by photo only | 74 | 40.5% (29.7% to 51.9%) | 73 | 74.0% (62.9% to 83.6%) | 46.6% (35.6% to 57.9%) |
| told in words and by photo (few) | 19 | 73.7% (50.8% to 90.0%) | 8 | 75.0% | 75.0% |
| never told | 95 | 2.1% (0.0% to 7.4%) | 0 | - | - |
| told less than 3 months ago | 36 | 69.4% (52.9% to 83.8%) | 15 | 100.0% (79.6% to 100.0%) | 73.3% (46.7% to 93.3%) |
| told 3 to 12 months ago | 92 | 72.8% (63.0% to 81.5%) | 76 | 88.2% (79.0% to 94.8%) | 71.0% (60.0% to 80.3%) |
| told 1 to 2 years ago | 96 | 69.8% (60.0% to 78.1%) | 80 | 83.8% (74.2% to 91.2%) | 86.2% (77.0% to 93.8%) |
| told more than 2 years ago | 193 | 67.9% (61.0% to 74.2%) | 172 | 80.8% (74.3% to 86.1%) | 69.8% (62.5% to 76.2%) |
| told by email | 163 | 65.6% (58.1% to 73.0%) | 139 | 82.0% (74.8% to 88.5%) | 71.2% (63.2% to 79.1%) |
| told by chat | 113 | 69.0% (59.9% to 78.1%) | 89 | 80.9% (71.5% to 88.8%) | 66.3% (56.0% to 76.4%) |
| told by phone | 141 | 74.5% (66.7% to 81.6%) | 115 | 88.7% (81.6% to 93.9%) | 83.5% (75.6% to 90.4%) |
| told no fact while being denied a return | 402 | 69.7% (65.0% to 74.3%) | 329 | 84.8% (80.5% to 88.5%) | 73.6% (68.5% to 78.1%) |
| told a fact while being denied a return (few) | 15 | 66.7% (41.7% to 86.7%) | 14 | 64.3% (35.7% to 85.7%) | 85.7% (60.1% to 100.0%) |
| told no fact about a return approved but never sent | 409 | 69.7% (65.1% to 73.9%) | 339 | 84.1% (79.8% to 87.9%) | 74.0% (69.1% to 78.8%) |
| told a fact about a return approved but never sent (few) | 8 | 62.5% | 4 | 75.0% | 75.0% |
| 1 conversation | 66 | 71.2% (59.1% to 81.8%) | 56 | 85.7% (74.3% to 92.9%) | 75.0% (62.3% to 85.7%) |
| 2 or 3 conversations | 142 | 73.9% (66.2% to 81.0%) | 129 | 83.0% (75.5% to 89.1%) | 72.9% (64.6% to 79.8%) |
| 4 to 7 conversations | 123 | 65.8% (57.1% to 74.8%) | 101 | 85.2% (76.9% to 92.1%) | 83.2% (74.7% to 90.1%) |
| 8 or more conversations | 86 | 66.3% (55.7% to 76.1%) | 57 | 82.5% (70.6% to 91.2%) | 59.7% (46.7% to 71.9%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| petite (few) | 30 | 53.3% (34.5% to 71.9%) | 22 | 81.8% (61.5% to 95.5%) | 68.2% (47.3% to 86.4%) | 34 | 5.9% (0.0% to 19.1%) |
| orders_to_compare (few) | 29 | 3.5% (0.0% to 17.2%) | 17 | 64.7% (41.2% to 88.2%) | 76.5% (52.7% to 94.1%) | 66 | 1.5% (0.0% to 8.1%) |
| tall (few) | 29 | 55.2% (34.5% to 72.4%) | 21 | 71.4% (50.0% to 90.5%) | 66.7% (42.9% to 85.7%) | 24 | 0.0% (0.0% to 14.9%) |
| iphone_home (few) | 26 | 73.1% (53.9% to 88.5%) | 24 | 91.7% (74.2% to 100.0%) | 95.8% (79.8% to 100.0%) | 37 | 0.0% (0.0% to 9.4%) |
| hates_assembly (few) | 20 | 45.0% (25.0% to 65.8%) | 19 | 68.4% (46.0% to 89.5%) | 57.9% (36.3% to 79.0%) | 4 | 0.0% |
| wide_feet (few) | 18 | 100.0% (82.4% to 100.0%) | 14 | 85.7% (60.1% to 100.0%) | 78.6% (52.4% to 100.0%) | 18 | 5.6% (0.0% to 25.9%) |
| android_home (few) | 17 | 88.2% (65.7% to 100.0%) | 15 | 93.3% (70.2% to 100.0%) | 100.0% (79.6% to 100.0%) | 28 | 0.0% (0.0% to 12.1%) |
| no_apps (few) | 17 | 94.1% (73.0% to 100.0%) | 17 | 100.0% (81.6% to 100.0%) | 94.1% (73.0% to 100.0%) | 8 | 0.0% |
| wool_itch (few) | 17 | 100.0% (81.6% to 100.0%) | 13 | 92.3% (66.7% to 100.0%) | 69.2% (38.5% to 92.3%) | 34 | 0.0% (0.0% to 10.2%) |
| hates_synthetics (few) | 15 | 73.3% (46.7% to 93.8%) | 12 | 91.7% (64.6% to 100.0%) | 83.3% (55.2% to 100.0%) | 58 | 3.5% (0.0% to 11.8%) |
| low_sugar (few) | 14 | 85.7% (60.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 70.0% (39.7% to 100.0%) | 9 | 0.0% |
| no_drilling (few) | 13 | 100.0% (77.2% to 100.0%) | 12 | 91.7% (64.6% to 100.0%) | 83.3% (55.2% to 100.0%) | 14 | 0.0% (0.0% to 21.5%) |
| sleeps_hot (few) | 13 | 100.0% (77.2% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 83.3% (55.2% to 100.0%) | 8 | 12.5% |
| vegan (few) | 13 | 100.0% (77.2% to 100.0%) | 9 | 100.0% | 100.0% | 19 | 15.8% (0.0% to 37.6%) |
| helps_parent (few) | 12 | 8.3% (0.0% to 35.4%) | 10 | 50.0% (20.0% to 80.0%) | 50.0% (20.0% to 80.0%) | 21 | 0.0% (0.0% to 16.8%) |
| tiny_counter (few) | 12 | 75.0% (46.8% to 100.0%) | 12 | 75.0% (46.8% to 100.0%) | 58.3% (31.9% to 83.5%) | 16 | 0.0% (0.0% to 19.4%) |
| induction_hob (few) | 10 | 100.0% (72.2% to 100.0%) | 9 | 100.0% | 66.7% | 12 | 0.0% (0.0% to 25.9%) |
| between_sizes (few) | 9 | 66.7% | 7 | 85.7% | 71.4% | 38 | 13.2% (2.7% to 27.3%) |
| nickel_allergy (few) | 9 | 100.0% | 7 | 85.7% | 57.1% | 7 | 0.0% |
| partner_vetoes (few) | 9 | 44.4% | 4 | 100.0% | 50.0% | 23 | 0.0% (0.0% to 15.5%) |
| small_hands (few) | 9 | 66.7% | 9 | 77.8% | 55.6% | 4 | 0.0% |
| big_dog (few) | 8 | 100.0% | 7 | 71.4% | 57.1% | 6 | 0.0% |
| no_outdoor_space (few) | 7 | 100.0% | 4 | 100.0% | 75.0% | 8 | 0.0% |
| no_plastic_food (few) | 7 | 100.0% | 7 | 100.0% | 85.7% | 5 | 0.0% |
| fragrance_sensitive (few) | 6 | 100.0% | 4 | 100.0% | 50.0% | 11 | 0.0% (0.0% to 27.8%) |
| one_event (few) | 6 | 0.0% | 6 | 83.3% | 50.0% | 14 | 0.0% (0.0% to 24.2%) |
| gluten_free (few) | 5 | 100.0% | 4 | 100.0% | 75.0% | 10 | 0.0% (0.0% to 27.8%) |
| heavy_chewer (few) | 5 | 80.0% | 5 | 100.0% | 40.0% | 7 | 14.3% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 10 | 0.0% (0.0% to 27.8%) |
| old_wiring (few) | 5 | 20.0% | 5 | 60.0% | 60.0% | 4 | 0.0% |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 7 | 0.0% |
| small_apartment (few) | 4 | 75.0% | 3 | 100.0% | 100.0% | 9 | 11.1% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 8 | 0.0% |
| narrow_feet (few) | 3 | 66.7% | 3 | 66.7% | 33.3% | 13 | 0.0% (0.0% to 22.8%) |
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
| everyday | 3,888 | 74 | 0.951 (0.927 to 0.973) | 62.2% (50.0% to 72.6%) | 0.9% (0.7% to 1.3%) |
| twins | 687 | 343 | 0.920 (0.899 to 0.941) | 71.1% (66.1% to 76.1%) | 2.3% (0.9% to 4.5%) |

### What the photos add

Everyday orders with a photo in view, 1,549: ranking score 0.763 (0.737 to 0.786) with photos, 0.774 (0.749 to 0.796) without, difference -0.011 (-0.019 to -0.003).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 262 | 87.0% (82.4% to 90.8%) | 87.4% (82.8% to 91.6%) | -0.4 (-2.1 to +1.3) |
| told by photo only | 73 | 74.0% (62.9% to 83.6%) | 58.9% (47.4% to 69.9%) | +15.1 (+6.0 to +24.7) |
| told in words and by photo (few) | 8 | 75.0% | 75.0% | +0.0 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 101 | 64 | -0.04 (-0.20 to +0.12) | +0.01 (-0.11 to +0.14) | -0.03 (-0.15 to +0.10) |
| twins, over or somebody else's, against all others | 101 | 242 | -0.15 (-0.30 to -0.02) | -0.02 (-0.13 to +0.08) | -0.06 (-0.17 to +0.04) |
| twins, over | 49 | 64 | -0.13 (-0.31 to +0.06) | +0.03 (-0.11 to +0.18) | -0.05 (-0.19 to +0.08) |
| twins, somebody else's | 52 | 64 | +0.04 (-0.16 to +0.26) | +0.00 (-0.17 to +0.17) | -0.01 (-0.18 to +0.15) |
| twins, no problem with this product | 178 | 64 | +0.15 (-0.01 to +0.31) | +0.05 (-0.06 to +0.18) | +0.05 (-0.07 to +0.17) |
| everyday, any | 319 | 3400 | +0.08 (-0.00 to +0.16) | +0.04 (-0.03 to +0.10) | +0.03 (-0.04 to +0.10) |
| everyday, over | 11 | 3400 | -0.17 (-0.50 to +0.22) | +0.11 (-0.14 to +0.43) | +0.01 (-0.22 to +0.30) |
| everyday, no problem with this product | 310 | 3400 | +0.09 (-0.00 to +0.18) | +0.03 (-0.03 to +0.10) | +0.03 (-0.04 to +0.10) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 4,761 | 0 | 0 | 33,053,985 | 5,236 | 41,484 | 0.63 |
| test | tables | 4,762 | 0 | 0 | 19,844,155 | 3,272 | 24,889 | 0.48 |
| test | no_photos | 1,817 | 0 | 0 | 16,644,557 | 7,987 | 39,844 | 0.58 |
| past | messy | 2,413 | 0 | 0 | 10,225,072 | 3,196 | 27,240 | 0.51 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K7SBDPM29E7 | Men's Side-Elastic Relaxed Pants | 22% | 34% | 50% | 30% | 55% | no |
| Twins: told by photo only | K2DJW65H7K2 | Men's Tall Chinos | 25% | 24% | 32% | 20% | 26% | no |
| Twins: told something that is no problem with this product | K43SDYRFHKA | Hungarian Goose Down Comforter, Queen | 18% | 17% | 22% | 15% | 13% | yes |
| Twins: told only old news or somebody else's problem | KMAPSCTG4TF | Giant Breed Orthopedic Bed, 54 in | 12% | 9% | 15% | 9% | 3% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 17% | 7% | no |
| Everyday: runs into something told in words | KXN8QHJMQ2Y | Women's Straight Ankle Jeans | 31% | 34% | 41% | 28% | 70% | yes |
| Everyday: runs into something a photo showed | KCP9WZ9Y36A | Women's Single-Breasted Blazer | 28% | 29% | 36% | 24% | 40% | yes |
| Everyday: runs into something never told | KY8STPGFBB4 | Women's V-Neck Pullover Sweater | 27% | 25% | 30% | 21% | 44% | yes |
| Everyday: a false lead | KCXY3QZBRX2 | Universal Phone Grip and Stand | 13% | 11% | 12% | 10% | 8% | no |
| Everyday: runs into nothing and came back | KR2EB58AVHX | Over-Ear Noise Cancelling Headphones | 15% | 15% | 20% | 13% | 20% | yes |
| Everyday: runs into nothing and was kept | KHRXVVNCHSA | Metal Brain Teasers, Set of 16 | 7% | 7% | 11% | 6% | 5% | no |
| All test orders: the customer told a fact while being denied a return | KQXB96J62N4 | Collagen Peptides, Unflavored, 20 oz | 3% | 5% | 17% | 5% | 6% | no |
