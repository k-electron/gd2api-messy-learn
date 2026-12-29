# Report: live-test

> **PROVISIONAL: 3,033 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 1,544 of 9,410 past orders.**

Made 2026-12-29 12:38 UTC from 3,033 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | **falls short**, so far | Google minus GBM, everyday: ranking score -0.078 (-0.092 to -0.066), n = 2,601 of 1,786 customers<br>What M1 can show is limited: 47 of these orders (1.8% (1.3% to 2.4%)) run into something the customer had told. Knowing all of that perfectly adds 0.014 (0.009 to 0.020) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.078 (-0.092 to -0.065), n = 2,601 of 1,786 customers. |
| M2 | Does the GBM gain from Google? | **falls short**, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score -0.001 (-0.003 to +0.000), n = 2,601 of 1,786 customers<br>The gain is too small to matter.<br>With doubt about the formula's weights: -0.001 (-0.010 to +0.008). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.025 (-0.034 to -0.017), n = 2,601 of 1,786 customers |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | **holds up**, so far | Google, hard twins: right twins 86.4% (80.6% to 91.5%), n = 177<br>Google minus GBM, hard twins: right twins +7.3 (+0.6 to +14.1) points, n = 177<br>Hard pairs whose other customer told of something harmless here, 107: Google 84.1% (76.0% to 90.6%), GBM 77.6% (68.8% to 85.0%).<br>Hard pairs whose other customer told of something over, and said so, 37: Google 94.6% (82.3% to 100.0%), GBM 81.1% (65.8% to 91.9%).<br>Of these, an agent answered that it does not stand in the way (few), 22: Google 90.9% (72.2% to 100.0%), GBM 72.7% (51.8% to 90.9%).<br>Of these, an agent did not answer that it does not stand in the way (few), 15: Google 100.0% (79.6% to 100.0%), GBM 93.3% (70.2% to 100.0%).<br>Hard pairs whose other customer told of somebody else's problem, 33: Google 84.9% (69.1% to 97.0%), GBM 81.8% (65.6% to 93.9%). |
| 5 | Do its likelihoods mean what they say? | **holds up**, so far | Google, everyday: calibration gap 3.4 (2.9 to 4.0) points, n = 2,601 of 1,786 customers<br>Google, everyday: too high (+) or too low (-) by +3.4 (+2.9 to +4.0) points, n = 2,601 of 1,786 customers<br>Too high at every level. |
| 6 | Does it see what only a photo shows? | undecided, so far | Google, hard twins told by photo only, both sent a photo of some circumstance: right twins 71.0% (53.4% to 87.1%), n = 31<br>Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins 58.1% (40.8% to 74.2%), n = 31<br>Google minus Google, no photos, hard twins told by photo only, both sent a photo of some circumstance: right twins +12.9 (-1.8 to +29.0) points, n = 31<br>Google is clearly above 50% with photos, but not clearly better than without them. So the photos need not be the reason.<br>These 31 pairs: 71.0% (53.4% to 87.1%) with photos, 58.1% (40.8% to 74.2%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1.<br>To compare: two outward signs: a short message with the photo, and a talk in the same category as the order, 70%; somebody who learned from the hidden answers how to weigh these signs and picture statistics, 78% (docs/reviews/leaks-v3.md).<br>Without a say in the verdict: 18 pairs (few) remain without the 13 in which a customer's words describe another view than the picture: 72.2% (49.1% to 88.9%) with photos, 61.1% (38.6% to 83.3%) without. The photos move Google from the wrong customer to the right one in 3 pairs and from the right one to the wrong one in 1.<br>All 35 hard pairs told by photo only: 74.3% (57.9% to 88.6%) with photos, 62.9% (45.7% to 80.0%) without. The photos move Google from the wrong customer to the right one in 5 pairs and from the right one to the wrong one in 1. Merely noticing who sent a photo of some circumstance is right in 55.7% (39.5% to 70.8%) of them. |
| 7 | Is it fooled by old news and other people's problems? | **holds up**, so far | Google, twins who told only old news or somebody else's problem: extra log-odds -0.051 (-0.233 to 0.132), n = 39 |
| 8 | Is it worth turning conversations into columns for the GBM? | **falls short**, so far | GBM minus GBM, tables only, everyday: ranking score +0.001 (-0.002 to +0.004), n = 2,601 of 1,786 customers<br>The gain is too small to matter. |

## Everyday orders: 2,601, of 1,786 customers

Orders of one customer are alike, so they tell as much as 2,229 independent orders would about the true odds, and as 2,601 about what came back.

13.7% (12.4% to 14.9%) came back. Saying that of every order would give a log loss of 0.399 (0.375 to 0.422).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.833 (0.819 to 0.847) | 0.741 (0.714 to 0.770) | 0.353 (0.333 to 0.376) | 0.4 (0.3 to 0.9) | +0.4 (-0.1 to +0.8) |
| GBM | 0.842 (0.829 to 0.855) | 0.743 (0.716 to 0.771) | 0.352 (0.331 to 0.374) | 0.4 (0.3 to 0.9) | +0.3 (-0.2 to +0.7) |
| Google | 0.764 (0.745 to 0.782) | 0.722 (0.694 to 0.750) | 0.371 (0.351 to 0.394) | 3.4 (2.9 to 4.0) | +3.4 (+2.9 to +4.0) |
| GBM + Google | 0.841 (0.828 to 0.854) | 0.742 (0.715 to 0.771) | 0.353 (0.331 to 0.376) | 1.1 (0.7 to 1.6) | -0.6 (-1.1 to -0.1) |
| GBM, same formula without Google | 0.842 (0.829 to 0.855) | 0.743 (0.716 to 0.771) | 0.353 (0.332 to 0.376) | 1.2 (0.8 to 1.7) | -0.7 (-1.2 to -0.2) |
| GBM, tables only | 0.842 (0.827 to 0.855) | 0.740 (0.712 to 0.767) | 0.354 (0.333 to 0.376) | 0.6 (0.4 to 1.1) | +0.4 (-0.1 to +0.8) |
| GBM told the facts by hand | 0.846 (0.832 to 0.859) | 0.746 (0.720 to 0.774) | 0.350 (0.330 to 0.373) | 0.6 (0.3 to 1.0) | +0.2 (-0.2 to +0.7) |
| Google, tables only | 0.789 (0.772 to 0.805) | 0.729 (0.701 to 0.756) | 0.361 (0.340 to 0.384) | 1.3 (0.9 to 1.8) | +1.2 (+0.7 to +1.6) |
| Average of GBM and Google | 0.820 (0.804 to 0.835) | 0.737 (0.710 to 0.764) | 0.357 (0.337 to 0.379) | 1.8 (1.4 to 2.3) | +1.8 (+1.4 to +2.3) |
| The product's past return rate | 0.774 (0.757 to 0.791) | 0.721 (0.693 to 0.749) | 0.362 (0.340 to 0.385) | 0.3 (0.2 to 0.9) | +0.2 (-0.3 to +0.8) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.803 (0.777 to 0.828) | 0.314 (0.292 to 0.337) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.009 (-0.014 to -0.005) | -0.001 (-0.007 to +0.004) | +0.001 (-0.001 to +0.003) |
| Regression minus Google | +0.069 (+0.056 to +0.083) | +0.020 (+0.004 to +0.035) | -0.018 (-0.026 to -0.010) |
| Regression minus GBM + Google | -0.008 (-0.013 to -0.003) | -0.001 (-0.007 to +0.005) | +0.000 (-0.003 to +0.003) |
| GBM minus Google | +0.078 (+0.066 to +0.092) | +0.021 (+0.006 to +0.035) | -0.019 (-0.027 to -0.011) |
| GBM minus GBM + Google | +0.001 (-0.000 to +0.003) | +0.000 (-0.002 to +0.002) | -0.001 (-0.003 to +0.001) |
| Google minus GBM + Google | -0.077 (-0.091 to -0.065) | -0.021 (-0.035 to -0.007) | +0.018 (+0.010 to +0.027) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 15.1% (13.9% to 16.6%) | 27.7% (26.2% to 29.4%) | 46.0% (44.2% to 48.0%) |
| GBM | 15.8% (14.6% to 17.2%) | 28.0% (26.4% to 29.6%) | 47.2% (45.5% to 49.1%) |
| Google | 13.6% (12.4% to 15.1%) | 25.5% (23.8% to 27.3%) | 43.9% (41.7% to 45.8%) |
| GBM + Google | 16.0% (14.7% to 17.4%) | 28.1% (26.4% to 29.8%) | 47.5% (45.7% to 49.2%) |
| GBM, same formula without Google | 15.8% (14.6% to 17.2%) | 28.0% (26.4% to 29.6%) | 47.2% (45.5% to 49.1%) |
| GBM, tables only | 15.4% (14.1% to 16.8%) | 27.4% (25.9% to 29.1%) | 46.5% (44.8% to 48.6%) |
| GBM told the facts by hand | 16.6% (15.2% to 17.9%) | 28.1% (26.6% to 29.8%) | 47.4% (45.7% to 49.2%) |
| Google, tables only | 14.7% (13.3% to 16.0%) | 26.1% (24.5% to 27.8%) | 44.2% (42.4% to 46.3%) |
| Average of GBM and Google | 14.7% (13.6% to 16.2%) | 26.8% (25.1% to 28.4%) | 46.1% (44.4% to 48.2%) |
| The product's past return rate | 12.9% (11.5% to 14.5%) | 23.9% (22.0% to 25.5%) | 42.6% (40.5% to 44.5%) |
| True odds (the ceiling) | 25.1% (24.2% to 26.0%) | 39.1% (37.8% to 40.4%) | 56.7% (55.4% to 58.0%) |

## Twin orders: 432, of 432 customers

26.9% (23.4% to 30.6%) came back. Saying that of every order would give a log loss of 0.582 (0.547 to 0.619).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.547 (0.480 to 0.603) | 0.608 (0.551 to 0.660) | 0.610 (0.549 to 0.678) | 8.4 (7.5 to 9.5) | -8.4 (-9.4 to -7.4) |
| GBM | 0.664 (0.608 to 0.711) | 0.644 (0.587 to 0.697) | 0.581 (0.522 to 0.643) | 7.0 (6.0 to 8.0) | -7.0 (-8.0 to -6.0) |
| Google | 0.625 (0.575 to 0.677) | 0.656 (0.600 to 0.714) | 0.637 (0.584 to 0.693) | 9.8 (8.3 to 12.0) | +9.5 (+7.3 to +11.7) |
| GBM + Google | 0.700 (0.647 to 0.744) | 0.654 (0.599 to 0.705) | 0.575 (0.518 to 0.636) | 7.6 (6.6 to 8.7) | -7.6 (-8.6 to -6.6) |
| GBM, same formula without Google | 0.664 (0.608 to 0.711) | 0.644 (0.587 to 0.697) | 0.588 (0.527 to 0.652) | 8.8 (7.8 to 9.8) | -8.8 (-9.8 to -7.8) |
| GBM, tables only | 0.550 (0.484 to 0.606) | 0.610 (0.551 to 0.662) | 0.609 (0.545 to 0.679) | 9.0 (8.0 to 10.0) | -9.0 (-10.0 to -8.0) |
| GBM told the facts by hand | 0.786 (0.746 to 0.820) | 0.692 (0.634 to 0.745) | 0.537 (0.491 to 0.588) | 1.8 (1.2 to 3.1) | -1.5 (-2.6 to -0.5) |
| Google, tables only | 0.554 (0.490 to 0.611) | 0.622 (0.564 to 0.676) | 0.599 (0.538 to 0.664) | 6.7 (5.8 to 7.9) | -6.7 (-7.8 to -5.7) |
| Average of GBM and Google | 0.682 (0.634 to 0.728) | 0.669 (0.611 to 0.724) | 0.554 (0.507 to 0.601) | 3.4 (2.5 to 5.0) | +1.3 (-0.1 to +2.7) |
| The product's past return rate | 0.489 (0.421 to 0.546) | 0.584 (0.529 to 0.636) | 0.623 (0.559 to 0.692) | 9.1 (8.1 to 10.2) | -9.1 (-10.2 to -8.0) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.786 (0.735 to 0.835) | 0.474 (0.425 to 0.525) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | -0.117 (-0.148 to -0.091) | -0.036 (-0.061 to -0.013) | +0.029 (+0.016 to +0.043) |
| Regression minus Google | -0.078 (-0.150 to -0.012) | -0.048 (-0.110 to +0.011) | -0.027 (-0.098 to +0.046) |
| Regression minus GBM + Google | -0.153 (-0.187 to -0.124) | -0.046 (-0.074 to -0.020) | +0.035 (+0.021 to +0.050) |
| GBM minus Google | +0.039 (-0.019 to +0.095) | -0.012 (-0.066 to +0.039) | -0.057 (-0.121 to +0.008) |
| GBM minus GBM + Google | -0.036 (-0.045 to -0.028) | -0.010 (-0.018 to -0.003) | +0.006 (+0.000 to +0.011) |
| Google minus GBM + Google | -0.075 (-0.129 to -0.018) | +0.002 (-0.047 to +0.052) | +0.062 (+0.001 to +0.126) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.1% (8.7% to 11.3%) | 19.4% (17.1% to 21.7%) | 32.1% (29.3% to 34.8%) |
| GBM | 10.9% (9.7% to 12.2%) | 21.3% (18.9% to 23.1%) | 36.5% (33.6% to 39.6%) |
| Google | 7.3% (5.9% to 9.2%) | 16.6% (14.3% to 18.9%) | 29.8% (27.3% to 32.7%) |
| GBM + Google | 11.9% (10.4% to 12.9%) | 20.9% (19.2% to 22.9%) | 37.5% (34.7% to 40.1%) |
| GBM, same formula without Google | 10.9% (9.7% to 12.2%) | 21.3% (18.9% to 23.1%) | 36.5% (33.6% to 39.6%) |
| GBM, tables only | 9.7% (8.3% to 11.1%) | 19.5% (16.7% to 21.5%) | 32.7% (30.0% to 35.4%) |
| GBM told the facts by hand | 11.3% (10.0% to 12.8%) | 22.7% (20.8% to 24.6%) | 39.1% (36.9% to 41.9%) |
| Google, tables only | 9.4% (7.7% to 11.0%) | 18.7% (16.2% to 20.8%) | 33.7% (30.9% to 36.4%) |
| Average of GBM and Google | 11.8% (10.3% to 12.9%) | 19.8% (17.5% to 21.8%) | 32.9% (30.4% to 35.9%) |
| The product's past return rate | 9.3% (8.0% to 10.1%) | 16.6% (14.9% to 18.1%) | 30.9% (28.3% to 32.6%) |
| True odds (the ceiling) | 14.6% (13.7% to 15.3%) | 26.8% (25.4% to 28.0%) | 46.3% (44.4% to 48.0%) |

## Twins: 216 pairs, 177 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs, 177 | All pairs, 216 | The other customer told something that is no problem with this product, 107 | The other customer told only of something that is over, and said so, 37 | The other customer told only of somebody else's problem, 33 | The other customer told nothing on the subject, 39 |
|---|---|---|---|---|---|---|
| Regression | 59.3% (52.0% to 66.7%) | 56.0% (49.1% to 62.5%) | 58.9% (49.4% to 67.7%) | 64.9% (48.6% to 81.1%) | 54.5% (38.0% to 72.7%) | 41.0% (25.6% to 56.6%) |
| GBM | 79.1% (72.5% to 84.8%) | 74.1% (67.8% to 79.6%) | 77.6% (68.8% to 85.0%) | 81.1% (65.8% to 91.9%) | 81.8% (65.6% to 93.9%) | 51.3% (36.2% to 66.7%) |
| Google | 86.4% (80.6% to 91.5%) | 85.7% (80.3% to 89.8%) | 84.1% (76.0% to 90.6%) | 94.6% (82.3% to 100.0%) | 84.9% (69.1% to 97.0%) | 82.0% (67.3% to 92.3%) |
| GBM + Google | 85.3% (79.3% to 90.4%) | 82.9% (77.3% to 87.5%) | 84.1% (76.0% to 90.6%) | 86.5% (72.0% to 97.3%) | 87.9% (72.7% to 97.0%) | 71.8% (56.2% to 84.6%) |
| GBM, same formula without Google | 79.1% (72.5% to 84.8%) | 74.1% (67.8% to 79.6%) | 77.6% (68.8% to 85.0%) | 81.1% (65.8% to 91.9%) | 81.8% (65.6% to 93.9%) | 51.3% (36.2% to 66.7%) |
| GBM, tables only | 61.0% (53.7% to 68.4%) | 56.5% (49.5% to 62.9%) | 58.9% (49.4% to 68.2%) | 64.9% (48.6% to 81.1%) | 63.6% (45.5% to 78.8%) | 35.9% (20.5% to 51.6%) |
| GBM told the facts by hand | 93.2% (88.5% to 96.6%) | 91.7% (87.2% to 94.9%) | 98.1% (93.4% to 100.0%) | 75.7% (59.9% to 89.2%) | 97.0% (84.7% to 100.0%) | 84.6% (70.3% to 94.9%) |
| Google, tables only | 61.6% (54.2% to 68.9%) | 56.5% (49.8% to 63.4%) | 57.0% (47.5% to 66.4%) | 75.7% (59.9% to 89.2%) | 60.6% (42.4% to 75.8%) | 33.3% (20.5% to 49.0%) |
| Average of GBM and Google | 88.1% (82.5% to 92.7%) | 86.1% (80.9% to 90.7%) | 86.0% (78.1% to 92.5%) | 91.9% (78.7% to 100.0%) | 90.9% (76.4% to 100.0%) | 76.9% (61.7% to 89.7%) |
| The product's past return rate | 50.0% (42.7% to 57.3%) | 50.0% (43.4% to 56.6%) | 50.0% (40.7% to 59.3%) | 50.0% (34.7% to 65.3%) | 50.0% (33.9% to 66.1%) | 50.0% (35.0% to 65.0%) |
| True odds (the ceiling) | 97.7% (94.3% to 99.4%) | 97.7% (94.7% to 99.5%) | 97.2% (92.1% to 100.0%) | 100.0% (90.6% to 100.0%) | 97.0% (84.7% to 100.0%) | 97.4% (86.8% to 100.0%) |
| Google, no photos | 84.2% (78.1% to 89.3%) | 81.9% (76.3% to 87.0%) | 80.4% (71.9% to 87.8%) | 94.6% (82.3% to 100.0%) | 84.9% (69.1% to 97.0%) | 71.8% (56.2% to 84.6%) |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.3% (43.0% to 57.6%) | 50.2% (43.6% to 56.8%) |
| More returns refused | 49.7% (42.4% to 57.0%) | 49.8% (43.2% to 56.4%) |
| More text by the customer | 57.1% (49.1% to 64.4%) | 55.3% (48.6% to 62.3%) |
| More conversations | 53.1% (45.8% to 60.3%) | 51.6% (45.0% to 58.2%) |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told | 47 | 0.69 (0.46 to 0.84) | 0.75 (0.53 to 0.87) | 0.36 (0.06 to 0.62) | 0.76 (0.55 to 0.88) |
| Runs into something told in words only | 41 | 0.68 (0.44 to 0.85) | 0.73 (0.49 to 0.87) | 0.31 (0.00 to 0.60) | 0.73 (0.50 to 0.88) |
| Runs into something told by photo only (few) | 1 | - | - | - | - |
| Runs into something told in words and by photo (few) | 5 | 0.70 | 0.90 | 0.70 | 0.90 |
| Runs into something never told | 64 | 0.71 (0.53 to 0.83) | 0.70 (0.52 to 0.82) | 0.68 (0.50 to 0.80) | 0.71 (0.54 to 0.83) |
| Runs into nothing | 2,490 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.76 (0.74 to 0.78) | 0.84 (0.82 to 0.85) |
| False lead: told, but said to be over, or no problem here | 227 | 0.88 (0.84 to 0.92) | 0.87 (0.82 to 0.91) | 0.75 (0.67 to 0.81) | 0.87 (0.82 to 0.91) |
| Last contact by email | 926 | 0.83 (0.81 to 0.85) | 0.84 (0.82 to 0.86) | 0.77 (0.74 to 0.80) | 0.84 (0.82 to 0.86) |
| Last contact by chat | 623 | 0.80 (0.77 to 0.84) | 0.81 (0.77 to 0.84) | 0.74 (0.70 to 0.78) | 0.81 (0.77 to 0.84) |
| Last contact by phone | 1,052 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.74 to 0.80) | 0.86 (0.84 to 0.87) |
| 1 conversation | 426 | 0.79 (0.74 to 0.83) | 0.80 (0.76 to 0.84) | 0.76 (0.71 to 0.80) | 0.80 (0.76 to 0.84) |
| 2 or 3 conversations | 723 | 0.83 (0.80 to 0.86) | 0.84 (0.81 to 0.86) | 0.78 (0.74 to 0.81) | 0.84 (0.81 to 0.86) |
| 4 to 7 conversations | 743 | 0.82 (0.79 to 0.85) | 0.83 (0.81 to 0.86) | 0.75 (0.71 to 0.78) | 0.83 (0.81 to 0.86) |
| 8 or more conversations | 709 | 0.87 (0.85 to 0.89) | 0.88 (0.86 to 0.90) | 0.78 (0.75 to 0.81) | 0.88 (0.86 to 0.90) |
| Was denied a return before | 497 | 0.83 (0.79 to 0.86) | 0.83 (0.80 to 0.86) | 0.72 (0.67 to 0.77) | 0.83 (0.79 to 0.86) |
| Told the shop a fact while being denied a return (few) | 6 | 0.60 | 0.89 | 0.77 | 0.89 |
| Never denied a return | 2,104 | 0.83 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.83 to 0.86) |
| Had an approved return that was never sent | 537 | 0.83 (0.79 to 0.86) | 0.84 (0.81 to 0.87) | 0.77 (0.72 to 0.80) | 0.84 (0.81 to 0.87) |
| Told the shop a fact about a return approved but never sent (few) | 3 | 1.00 | 1.00 | 1.00 | 1.00 |
| No approved return left unsent | 2,064 | 0.83 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.74 to 0.78) | 0.84 (0.83 to 0.85) |
| Customer for less than a year | 328 | 0.77 (0.71 to 0.82) | 0.77 (0.72 to 0.82) | 0.69 (0.62 to 0.75) | 0.77 (0.72 to 0.82) |
| Customer for a year or more | 2,273 | 0.84 (0.82 to 0.85) | 0.85 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.85 (0.83 to 0.86) |
| On sale for less than 3 months | 150 | 0.78 (0.68 to 0.84) | 0.80 (0.71 to 0.85) | 0.66 (0.54 to 0.75) | 0.79 (0.71 to 0.85) |
| On sale for 3 months or more | 2,451 | 0.84 (0.82 to 0.85) | 0.84 (0.83 to 0.86) | 0.77 (0.75 to 0.79) | 0.84 (0.83 to 0.86) |
| No photo in any conversation | 1,611 | 0.82 (0.80 to 0.84) | 0.83 (0.81 to 0.85) | 0.76 (0.74 to 0.79) | 0.83 (0.81 to 0.85) |
| At least one photo | 990 | 0.85 (0.83 to 0.87) | 0.86 (0.84 to 0.88) | 0.77 (0.73 to 0.79) | 0.86 (0.84 to 0.87) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only | 201 | 79.6% (73.5% to 85.0%) | 162 | 90.7% (85.3% to 95.1%) | 84.0% (77.5% to 89.5%) |
| told by photo only | 49 | 36.7% (24.5% to 51.0%) | 48 | 70.8% (56.2% to 83.3%) | 41.7% (27.1% to 56.2%) |
| told in words and by photo (few) | 11 | 54.5% (27.3% to 81.8%) | 6 | 66.7% | 66.7% |
| never told | 61 | 3.3% (0.0% to 11.2%) | 0 | - | - |
| told less than 3 months ago (few) | 19 | 68.4% (46.0% to 89.5%) | 6 | 100.0% | 66.7% |
| told 3 to 12 months ago | 58 | 72.4% (59.8% to 82.8%) | 48 | 91.7% (80.5% to 97.9%) | 64.6% (50.0% to 77.1%) |
| told 1 to 2 years ago | 53 | 71.7% (58.4% to 83.0%) | 44 | 84.1% (70.6% to 93.2%) | 86.4% (73.3% to 95.5%) |
| told more than 2 years ago | 131 | 69.5% (60.8% to 77.1%) | 118 | 83.0% (75.3% to 89.0%) | 73.7% (65.1% to 82.2%) |
| told by email | 101 | 67.3% (57.4% to 76.2%) | 85 | 83.5% (74.2% to 90.6%) | 68.2% (57.7% to 78.8%) |
| told by chat | 70 | 67.1% (55.4% to 78.3%) | 58 | 81.0% (69.2% to 91.4%) | 65.5% (52.7% to 77.6%) |
| told by phone | 90 | 76.7% (67.0% to 85.6%) | 73 | 91.8% (83.2% to 97.3%) | 87.7% (78.2% to 94.5%) |
| told no fact while being denied a return | 252 | 70.2% (64.3% to 75.5%) | 207 | 86.5% (81.1% to 90.8%) | 73.4% (67.0% to 79.7%) |
| told a fact while being denied a return (few) | 9 | 77.8% | 9 | 66.7% | 88.9% |
| told no fact about a return approved but never sent | 258 | 70.5% (64.7% to 75.9%) | 215 | 85.6% (80.3% to 90.2%) | 74.0% (67.7% to 79.5%) |
| told a fact about a return approved but never sent (few) | 3 | 66.7% | 1 | 100.0% | 100.0% |
| 1 conversation | 41 | 75.6% (60.7% to 87.8%) | 37 | 86.5% (72.0% to 97.3%) | 78.4% (62.8% to 89.3%) |
| 2 or 3 conversations | 89 | 73.0% (63.0% to 81.2%) | 78 | 83.3% (73.1% to 91.0%) | 71.8% (61.0% to 82.0%) |
| 4 to 7 conversations | 78 | 69.2% (58.3% to 79.5%) | 66 | 84.9% (74.3% to 93.9%) | 81.8% (70.9% to 90.9%) |
| 8 or more conversations | 53 | 64.1% (50.5% to 76.9%) | 35 | 91.4% (77.6% to 100.0%) | 60.0% (42.9% to 77.1%) |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| petite (few) | 18 | 38.9% (16.7% to 61.4%) | 14 | 78.6% (52.4% to 100.0%) | 64.3% (35.7% to 85.7%) | 21 | 4.8% (0.0% to 22.7%) |
| tall (few) | 18 | 55.6% (33.3% to 77.8%) | 14 | 78.6% (52.4% to 92.9%) | 64.3% (38.8% to 85.7%) | 12 | 0.0% (0.0% to 24.2%) |
| orders_to_compare (few) | 17 | 5.9% (0.0% to 27.0%) | 10 | 90.0% (59.6% to 100.0%) | 90.0% (59.6% to 100.0%) | 43 | 0.0% (0.0% to 9.2%) |
| iphone_home (few) | 16 | 87.5% (64.0% to 100.0%) | 14 | 100.0% (78.5% to 100.0%) | 100.0% (78.5% to 100.0%) | 24 | 0.0% (0.0% to 13.8%) |
| hates_assembly (few) | 14 | 50.0% (26.8% to 73.2%) | 13 | 69.2% (38.5% to 92.3%) | 53.8% (29.1% to 76.9%) | 2 | 0.0% |
| no_apps (few) | 12 | 100.0% (75.8% to 100.0%) | 12 | 100.0% (75.8% to 100.0%) | 91.7% (64.6% to 100.0%) | 6 | 0.0% |
| wide_feet (few) | 12 | 100.0% (75.8% to 100.0%) | 8 | 87.5% | 87.5% | 11 | 9.1% (0.0% to 38.0%) |
| android_home (few) | 11 | 100.0% (74.1% to 100.0%) | 10 | 100.0% (72.2% to 100.0%) | 100.0% (72.2% to 100.0%) | 18 | 0.0% (0.0% to 17.6%) |
| vegan (few) | 10 | 100.0% (72.2% to 100.0%) | 6 | 100.0% | 100.0% | 17 | 17.6% (0.0% to 41.0%) |
| wool_itch (few) | 10 | 100.0% (72.2% to 100.0%) | 8 | 87.5% | 75.0% | 20 | 0.0% (0.0% to 16.1%) |
| helps_parent (few) | 9 | 11.1% | 7 | 57.1% | 28.6% | 14 | 0.0% (0.0% to 22.8%) |
| sleeps_hot (few) | 8 | 100.0% | 7 | 100.0% | 100.0% | 3 | 33.3% |
| tiny_counter (few) | 8 | 87.5% | 8 | 87.5% | 62.5% | 11 | 0.0% (0.0% to 25.9%) |
| between_sizes (few) | 7 | 71.4% | 5 | 80.0% | 60.0% | 25 | 12.0% (0.0% to 30.0%) |
| hates_synthetics (few) | 7 | 71.4% | 5 | 100.0% | 80.0% | 31 | 6.5% (0.0% to 20.8%) |
| low_sugar (few) | 7 | 71.4% | 4 | 100.0% | 75.0% | 8 | 0.0% |
| induction_hob (few) | 6 | 100.0% | 6 | 100.0% | 66.7% | 7 | 0.0% |
| no_plastic_food (few) | 6 | 100.0% | 6 | 100.0% | 83.3% | 4 | 0.0% |
| small_hands (few) | 6 | 66.7% | 6 | 66.7% | 66.7% | 3 | 0.0% |
| big_dog (few) | 5 | 100.0% | 5 | 80.0% | 80.0% | 4 | 0.0% |
| low_vision (few) | 5 | 60.0% | 4 | 50.0% | 50.0% | 7 | 0.0% |
| nickel_allergy (few) | 5 | 100.0% | 5 | 80.0% | 40.0% | 5 | 0.0% |
| no_outdoor_space (few) | 5 | 100.0% | 2 | 100.0% | 100.0% | 5 | 0.0% |
| one_event (few) | 5 | 0.0% | 5 | 80.0% | 60.0% | 8 | 0.0% |
| partner_vetoes (few) | 5 | 80.0% | 4 | 100.0% | 50.0% | 15 | 0.0% (0.0% to 21.5%) |
| back_injury (few) | 4 | 100.0% | 3 | 100.0% | 100.0% | 6 | 0.0% |
| no_drilling (few) | 4 | 100.0% | 4 | 100.0% | 50.0% | 6 | 0.0% |
| fragrance_sensitive (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 8 | 0.0% |
| gluten_free (few) | 3 | 100.0% | 2 | 100.0% | 50.0% | 5 | 0.0% |
| mouthing_toddler (few) | 3 | 0.0% | 3 | 66.7% | 66.7% | 6 | 0.0% |
| small_apartment (few) | 3 | 66.7% | 3 | 100.0% | 100.0% | 7 | 14.3% |
| heavy_chewer (few) | 2 | 50.0% | 2 | 100.0% | 50.0% | 6 | 16.7% |
| narrow_stairs (few) | 2 | 100.0% | 2 | 100.0% | 100.0% | 3 | 33.3% |
| picky_cat (few) | 2 | 50.0% | 2 | 50.0% | 100.0% | 7 | 14.3% |
| big_head (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| narrow_feet (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 8 | 0.0% |
| no_caffeine (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 4 | 0.0% |
| noise_sensitive (few) | 1 | 0.0% | 1 | 0.0% | 0.0% | 3 | 0.0% |
| old_tv (few) | 1 | 100.0% | 1 | 100.0% | 100.0% | 3 | 0.0% |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 2 | 0.0% |
| weak_wifi (few) | 1 | 100.0% | 1 | 0.0% | 100.0% | 0 | - |
| latex_allergy (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| sleeping_baby (few) | 0 | - | 0 | - | - | 2 | 0.0% |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 2,489 | 45 | 0.960 (0.926 to 0.984) | 64.4% (49.7% to 78.3%) | 0.9% (0.6% to 1.4%) |
| twins | 432 | 216 | 0.920 (0.894 to 0.944) | 71.8% (65.4% to 77.3%) | 3.2% (1.4% to 6.5%) |

### What the photos add

Everyday orders with a photo in view, 988: ranking score 0.768 (0.736 to 0.796) with photos, 0.779 (0.750 to 0.806) without, difference -0.012 (-0.021 to -0.003).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only | 162 | 90.7% (85.3% to 95.1%) | 90.7% (85.3% to 95.1%) | +0.0 (-1.9 to +1.9) |
| told by photo only | 48 | 70.8% (56.2% to 83.3%) | 52.1% (37.5% to 66.7%) | +18.8 (+6.1 to +31.2) |
| told in words and by photo (few) | 6 | 66.7% | 83.3% | -16.7 |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 70 | 39 | -0.05 (-0.23 to +0.13) | -0.01 (-0.16 to +0.15) | -0.06 (-0.22 to +0.10) |
| twins, over or somebody else's, against all others | 70 | 146 | -0.20 (-0.37 to -0.05) | -0.04 (-0.17 to +0.08) | -0.10 (-0.22 to +0.02) |
| twins, over | 37 | 39 | -0.09 (-0.32 to +0.12) | +0.02 (-0.15 to +0.19) | -0.08 (-0.24 to +0.09) |
| twins, somebody else's | 33 | 39 | -0.00 (-0.22 to +0.21) | -0.02 (-0.22 to +0.18) | -0.04 (-0.23 to +0.17) |
| twins, no problem with this product | 107 | 39 | +0.17 (-0.02 to +0.35) | +0.03 (-0.12 to +0.18) | +0.03 (-0.13 to +0.17) |
| everyday, any | 208 | 2175 | +0.10 (-0.00 to +0.20) | +0.01 (-0.07 to +0.09) | +0.01 (-0.07 to +0.09) |
| everyday, over | 4 | 2175 | -0.25 (-2.07 to +0.96) | +0.07 (-0.94 to +0.78) | -0.08 (-0.93 to +0.47) |
| everyday, no problem with this product | 204 | 2175 | +0.10 (+0.00 to +0.20) | +0.01 (-0.07 to +0.09) | +0.01 (-0.07 to +0.09) |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 3,035 | 0 | 0 | 20,964,930 | 5,253 | 41,484 | 0.63 |
| test | tables | 3,035 | 0 | 0 | 12,598,292 | 3,246 | 24,889 | 0.48 |
| test | no_photos | 1,149 | 0 | 0 | 10,377,711 | 7,708 | 39,844 | 0.58 |
| past | messy | 1,544 | 0 | 0 | 6,630,899 | 3,193 | 27,240 | 0.52 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | KSW64QEAMMW | High-Speed Blender, 64 oz | 12% | 18% | 54% | 20% | 36% | no |
| Twins: told by photo only | K5FVMN4Z7JH | Petite Knit Pajama Set | 26% | 31% | 30% | 28% | 71% | yes |
| Twins: told something that is no problem with this product | KBT6XSVGKGM | Indoor Herb Garden Kit with Grow Light | 27% | 25% | 22% | 23% | 23% | no |
| Twins: told only old news or somebody else's problem | K93ZBJBVXJ2 | Fleece Donut Dog Bed, 30 in | 11% | 10% | 16% | 11% | 6% | no |
| Twins: told nothing on the subject | KN3BKZZV645 | Steel Toe Work Boots, Slip Resistant | 19% | 18% | 17% | 17% | 7% | no |
| Everyday: runs into something told in words | KPP2RFW93J5 | Expedition Down Parka, 800 Fill | 21% | 27% | 43% | 26% | 46% | no |
| Everyday: runs into something a photo showed | KCJYYG6G93F | Plastic Food Container Set, 40 Pieces | 10% | 14% | 15% | 15% | 23% | no |
| Everyday: runs into something never told | KKMFKY9F5VM | Women's Wide-Calf Winter Boots | 26% | 28% | 31% | 24% | 90% | yes |
| Everyday: a false lead | KAVGF5CGNEW | Cotton Waffle Blanket, Queen | 16% | 11% | 12% | 13% | 13% | no |
| Everyday: runs into nothing and came back | K228Z9WGR6P | Double-Six Domino Set in Tin | 13% | 14% | 19% | 13% | 20% | yes |
| Everyday: runs into nothing and was kept | KG7H8PVKQSG | Kids' Insulated Winter Jacket | 8% | 8% | 11% | 8% | 6% | no |
| All test orders: the customer told a fact while being denied a return | KDF22MQZGE9 | Women's Crewneck T-Shirt, 2-Pack | 18% | 25% | 18% | 24% | 32% | no |
