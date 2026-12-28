# Report: live-test

> **PROVISIONAL: 44 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 300 of 9,410 past orders.**

Made 2026-12-28 18:14 UTC from 44 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | undecided, so far | Google minus GBM, everyday: ranking score -0.048 (-0.179 to +0.055), n = 39<br>What M1 can show is limited: 2 of these orders (5.1% (0.0% to 16.9%)) run into something the customer had told. Knowing all of that perfectly adds 0.057 (0.000 to 0.171) to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.045 (-0.163 to +0.043), n = 39.<br>The test on all 15,697 everyday orders finds a true difference of 0.012 in ranking score 80% of the time, and smaller ones less often. This is for the agreement between Google and the GBM measured here, 0.80 (read between the agreements listed in the analysis made before the run). Only 39 orders count here, so only larger differences are found. |
| M2 | Does the GBM gain from Google? | undecided, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score +0.007 (-0.068 to +0.084), n = 39<br>With doubt about the formula's weights: +0.007 (-0.108 to +0.124). |
| 3 | Do conversations and photos help Google? | **falls short**, so far | Google minus Google, tables only, everyday: ranking score -0.058 (-0.155 to +0.001), n = 39<br>The gain is too small to matter. |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | undecided, so far | Google, hard twins: right twins 100.0%, n = 2<br>Google minus GBM, hard twins: right twins +100.0 points, n = 2<br>Too few customers or pairs for a verdict.<br>Hard pairs whose other customer told of something harmless here (few), 1: Google 100.0%, GBM 0.0%.<br>Hard pairs whose other customer told of something over, and said so (few), 0: Google -, GBM -.<br>Of these, an agent answered that it does not stand in the way (few), 0: Google -, GBM -.<br>Of these, an agent did not answer that it does not stand in the way (few), 0: Google -, GBM -.<br>Hard pairs whose other customer told of somebody else's problem (few), 1: Google 100.0%, GBM 0.0%. |
| 5 | Do its likelihoods mean what they say? | undecided, so far | Google, everyday: calibration gap 5.3 (3.4 to 8.0) points, n = 39<br>Google, everyday: too high (+) or too low (-) by +4.3 (+1.5 to +6.9) points, n = 39 |
| 6 | Does it see what only a photo shows? | cannot be asked yet |  |
| 7 | Is it fooled by old news and other people's problems? | cannot be asked yet |  |
| 8 | Is it worth turning conversations into columns for the GBM? | undecided, so far | GBM minus GBM, tables only, everyday: ranking score +0.003 (-0.048 to +0.056), n = 39 |

## Everyday orders: 39, of 39 customers

15.4% (5.1% to 28.2%) came back. Saying that of every order would give a log loss of 0.429 (0.255 to 0.648).

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.876 (0.746 to 0.940) | 0.813 (0.556 to 0.982) | 0.330 (0.187 to 0.519) | 1.4 (1.1 to 3.9) | +0.6 (-1.6 to +2.7) |
| GBM | 0.875 (0.747 to 0.939) | 0.783 (0.520 to 0.972) | 0.346 (0.190 to 0.547) | 1.3 (0.9 to 4.0) | +0.0 (-2.3 to +2.2) |
| Google | 0.827 (0.659 to 0.915) | 0.748 (0.450 to 0.979) | 0.368 (0.225 to 0.565) | 5.3 (3.4 to 8.0) | +4.3 (+1.5 to +6.9) |
| GBM + Google | 0.883 (0.749 to 0.943) | 0.773 (0.500 to 0.979) | 0.393 (0.190 to 0.626) | 7.0 (4.0 to 10.2) | -4.3 (-8.1 to -1.1) |
| GBM, same formula without Google | 0.875 (0.747 to 0.939) | 0.783 (0.520 to 0.972) | 0.384 (0.187 to 0.611) | 6.2 (3.3 to 9.4) | -4.1 (-7.7 to -0.9) |
| GBM, tables only | 0.872 (0.735 to 0.936) | 0.793 (0.518 to 0.985) | 0.347 (0.190 to 0.552) | 1.5 (1.0 to 3.9) | +0.1 (-2.1 to +2.1) |
| GBM told the facts by hand | 0.897 (0.780 to 0.952) | 0.823 (0.629 to 0.972) | 0.333 (0.189 to 0.514) | 1.9 (1.1 to 4.4) | -0.1 (-2.5 to +2.1) |
| Google, tables only | 0.885 (0.748 to 0.942) | 0.803 (0.528 to 0.982) | 0.355 (0.203 to 0.562) | 2.9 (1.7 to 6.2) | +2.3 (-0.3 to +5.1) |
| Average of GBM and Google | 0.879 (0.739 to 0.936) | 0.768 (0.465 to 0.979) | 0.355 (0.208 to 0.555) | 2.9 (1.9 to 5.3) | +2.1 (-0.2 to +4.3) |
| The product's past return rate | 0.798 (0.646 to 0.870) | 0.800 (0.536 to 0.986) | 0.355 (0.203 to 0.564) | 1.7 (1.2 to 5.2) | +1.2 (-1.8 to +4.2) |
| True odds (the ceiling) | 1.000 (1.000 to 1.000) | 0.894 (0.737 to 0.994) | 0.289 (0.161 to 0.461) | 0.0 (0.0 to 0.0) | +0.0 (+0.0 to +0.0) |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | +0.001 (-0.052 to +0.055) | +0.030 (-0.010 to +0.093) | -0.015 (-0.033 to -0.001) |
| Regression minus Google | +0.050 (-0.043 to +0.166) | +0.066 (-0.040 to +0.194) | -0.037 (-0.079 to -0.001) |
| Regression minus GBM + Google | -0.006 (-0.062 to +0.050) | +0.040 (-0.020 to +0.117) | -0.062 (-0.154 to +0.021) |
| GBM minus Google | +0.048 (-0.055 to +0.179) | +0.035 (-0.071 to +0.158) | -0.022 (-0.064 to +0.017) |
| GBM minus GBM + Google | -0.007 (-0.084 to +0.068) | +0.010 (-0.043 to +0.076) | -0.047 (-0.128 to +0.026) |
| Google minus GBM + Google | -0.056 (-0.149 to +0.005) | -0.025 (-0.120 to +0.051) | -0.025 (-0.136 to +0.071) |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 18.1% (8.0% to 23.1%) | 29.8% (18.6% to 38.5%) | 45.9% (35.9% to 59.6%) |
| GBM | 18.1% (9.3% to 22.9%) | 27.5% (18.1% to 38.5%) | 46.1% (34.9% to 58.7%) |
| Google | 18.1% (7.7% to 22.8%) | 27.4% (15.3% to 37.1%) | 41.1% (30.6% to 58.2%) |
| GBM + Google | 18.1% (9.7% to 22.9%) | 27.6% (19.5% to 38.7%) | 48.5% (38.6% to 60.5%) |
| GBM, same formula without Google | 18.1% (9.3% to 22.9%) | 27.5% (18.1% to 38.5%) | 46.1% (34.9% to 58.7%) |
| GBM, tables only | 18.1% (8.1% to 22.9%) | 27.3% (18.6% to 38.9%) | 48.9% (38.7% to 59.9%) |
| GBM told the facts by hand | 18.1% (9.3% to 22.9%) | 27.5% (18.1% to 38.5%) | 46.1% (34.9% to 58.7%) |
| Google, tables only | 10.9% (5.8% to 22.0%) | 28.8% (15.6% to 38.0%) | 46.8% (36.2% to 60.4%) |
| Average of GBM and Google | 18.1% (8.2% to 22.8%) | 27.4% (18.2% to 38.3%) | 48.5% (37.5% to 59.8%) |
| The product's past return rate | 12.1% (6.9% to 17.1%) | 21.2% (14.5% to 32.1%) | 45.1% (31.6% to 58.6%) |
| True odds (the ceiling) | 19.0% (13.8% to 24.1%) | 33.5% (25.4% to 40.1%) | 53.6% (44.5% to 61.8%) |

## Twin orders: 5, of 5 customers

20.0% came back. Saying that of every order would give a log loss of 0.500.

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.900 | 1.000 | 0.333 | 8.4 | -8.3 |
| GBM | 0.800 | 1.000 | 0.334 | 9.9 | -9.6 |
| Google | 0.400 | 0.750 | 0.572 | 19.2 | +17.0 |
| GBM + Google | 0.600 | 1.000 | 0.427 | 9.8 | -9.8 |
| GBM, same formula without Google | 0.800 | 1.000 | 0.440 | 11.3 | -10.9 |
| GBM, tables only | 0.900 | 1.000 | 0.332 | 9.5 | -9.5 |
| GBM told the facts by hand | 1.000 | 1.000 | 0.274 | 8.8 | -5.5 |
| Google, tables only | 1.000 | 1.000 | 0.241 | 6.2 | -5.8 |
| Average of GBM and Google | 0.400 | 0.750 | 0.347 | 4.3 | +3.7 |
| The product's past return rate | 0.949 | 1.000 | 0.236 | 7.3 | -7.3 |
| True odds (the ceiling) | 1.000 | 1.000 | 0.146 | 0.0 | +0.0 |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | +0.100 | +0.000 | -0.001 |
| Regression minus Google | +0.500 | +0.250 | -0.239 |
| Regression minus GBM + Google | +0.300 | +0.000 | -0.094 |
| GBM minus Google | +0.400 | +0.250 | -0.238 |
| GBM minus GBM + Google | +0.200 | +0.000 | -0.093 |
| Google minus GBM + Google | -0.200 | -0.250 | +0.146 |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 17.2% | 34.4% | 68.9% |
| GBM | 17.2% | 34.4% | 68.9% |
| Google | 1.0% | 2.1% | 4.2% |
| GBM + Google | 17.2% | 34.4% | 68.9% |
| GBM, same formula without Google | 17.2% | 34.4% | 68.9% |
| GBM, tables only | 17.2% | 34.4% | 68.9% |
| GBM told the facts by hand | 17.2% | 34.4% | 68.9% |
| Google, tables only | 17.2% | 34.4% | 68.9% |
| Average of GBM and Google | 1.0% | 2.1% | 4.2% |
| The product's past return rate | 17.2% | 34.4% | 68.9% |
| True odds (the ceiling) | 17.2% | 34.4% | 68.9% |

## Twins: 2 pairs, 2 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

|  | Hard pairs (few), 2 | All pairs (few), 2 | The other customer told something that is no problem with this product (few), 1 | The other customer told only of something that is over, and said so (few), 0 | The other customer told only of somebody else's problem (few), 1 | The other customer told nothing on the subject (few), 0 |
|---|---|---|---|---|---|---|
| Regression | 50.0% | 50.0% | 0.0% | - | 100.0% | - |
| GBM | 0.0% | 0.0% | 0.0% | - | 0.0% | - |
| Google | 100.0% | 100.0% | 100.0% | - | 100.0% | - |
| GBM + Google | 50.0% | 50.0% | 0.0% | - | 100.0% | - |
| GBM, same formula without Google | 0.0% | 0.0% | 0.0% | - | 0.0% | - |
| GBM, tables only | 50.0% | 50.0% | 100.0% | - | 0.0% | - |
| GBM told the facts by hand | 100.0% | 100.0% | 100.0% | - | 100.0% | - |
| Google, tables only | 100.0% | 100.0% | 100.0% | - | 100.0% | - |
| Average of GBM and Google | 100.0% | 100.0% | 100.0% | - | 100.0% | - |
| The product's past return rate | 50.0% | 50.0% | 50.0% | - | 50.0% | - |
| True odds (the ceiling) | 100.0% | 100.0% | 100.0% | - | 100.0% | - |
| Google, no photos | 100.0% | 100.0% | 100.0% | - | 100.0% | - |

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | 50.0% | 50.0% |
| More returns refused | 50.0% | 50.0% |
| More text by the customer | 50.0% | 50.0% |
| More conversations | 75.0% | 75.0% |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told (few) | 2 | 1.00 | 1.00 | -1.00 | 1.00 |
| Runs into something told in words only (few) | 1 | - | - | - | - |
| Runs into something told by photo only (few) | 0 | - | - | - | - |
| Runs into something told in words and by photo (few) | 1 | - | - | - | - |
| Runs into something never told (few) | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| Runs into nothing | 35 | 0.90 (0.77 to 0.96) | 0.89 (0.75 to 0.95) | 0.86 (0.70 to 0.93) | 0.91 (0.78 to 0.95) |
| False lead: told, but said to be over, or no problem here (few) | 3 | 0.50 | 1.00 | 0.50 | 0.50 |
| Last contact by email (few) | 15 | 0.88 (0.56 to 0.98) | 0.83 (0.43 to 0.99) | 0.81 (0.48 to 0.96) | 0.87 (0.53 to 0.98) |
| Last contact by chat (few) | 10 | 0.78 (0.12 to 1.00) | 0.85 (0.38 to 1.00) | 0.62 (-0.13 to 0.99) | 0.65 (-0.08 to 0.99) |
| Last contact by phone (few) | 14 | 0.85 (0.56 to 0.99) | 0.91 (0.66 to 0.98) | 0.87 (0.56 to 0.97) | 0.89 (0.59 to 0.99) |
| 1 conversation (few) | 7 | 0.64 | 0.68 | 0.82 | 0.79 |
| 2 or 3 conversations (few) | 12 | 0.94 (0.70 to 1.00) | 0.95 (0.78 to 1.00) | 0.93 (0.70 to 1.00) | 0.95 (0.78 to 1.00) |
| 4 to 7 conversations (few) | 12 | 0.88 (0.53 to 0.99) | 0.81 (0.40 to 0.94) | 0.71 (0.19 to 0.96) | 0.80 (0.37 to 0.97) |
| 8 or more conversations (few) | 8 | 0.81 | 0.60 | 0.52 | 0.71 |
| Was denied a return before (few) | 3 | 0.50 | 1.00 | 0.50 | 0.50 |
| Told the shop a fact while being denied a return (few) | 0 | - | - | - | - |
| Never denied a return | 36 | 0.88 (0.77 to 0.95) | 0.87 (0.74 to 0.95) | 0.85 (0.68 to 0.93) | 0.89 (0.77 to 0.95) |
| Had an approved return that was never sent (few) | 6 | 0.83 | 0.66 | 0.66 | 0.83 |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent | 33 | 0.88 (0.74 to 0.94) | 0.89 (0.76 to 0.94) | 0.83 (0.64 to 0.93) | 0.88 (0.73 to 0.94) |
| Customer for less than a year (few) | 6 | 0.71 | 0.54 | 0.94 | 0.83 |
| Customer for a year or more | 33 | 0.88 (0.75 to 0.95) | 0.87 (0.73 to 0.95) | 0.81 (0.63 to 0.91) | 0.88 (0.74 to 0.94) |
| On sale for less than 3 months (few) | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| On sale for 3 months or more | 37 | 0.87 (0.73 to 0.94) | 0.87 (0.73 to 0.94) | 0.81 (0.62 to 0.91) | 0.87 (0.73 to 0.94) |
| No photo in any conversation (few) | 25 | 0.86 (0.65 to 0.95) | 0.91 (0.75 to 0.97) | 0.85 (0.63 to 0.94) | 0.87 (0.64 to 0.96) |
| At least one photo (few) | 14 | 0.81 (0.48 to 0.96) | 0.71 (0.29 to 0.95) | 0.73 (0.27 to 0.97) | 0.79 (0.46 to 0.93) |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only (few) | 3 | 66.7% | 2 | 100.0% | 0.0% |
| told by photo only (few) | 1 | 0.0% | 0 | - | - |
| told in words and by photo (few) | 1 | 0.0% | 0 | - | - |
| never told (few) | 2 | 0.0% | 0 | - | - |
| told less than 3 months ago (few) | 1 | 100.0% | 0 | - | - |
| told 3 to 12 months ago (few) | 1 | 100.0% | 1 | 100.0% | 0.0% |
| told 1 to 2 years ago (few) | 1 | 0.0% | 1 | 100.0% | 0.0% |
| told more than 2 years ago (few) | 2 | 0.0% | 0 | - | - |
| told by email (few) | 2 | 50.0% | 1 | 100.0% | 0.0% |
| told by chat (few) | 2 | 0.0% | 1 | 100.0% | 0.0% |
| told by phone (few) | 1 | 100.0% | 0 | - | - |
| told no fact while being denied a return (few) | 5 | 40.0% | 2 | 100.0% | 0.0% |
| told a fact while being denied a return (few) | 0 | - | 0 | - | - |
| told no fact about a return approved but never sent (few) | 5 | 40.0% | 2 | 100.0% | 0.0% |
| told a fact about a return approved but never sent (few) | 0 | - | 0 | - | - |
| 1 conversation (few) | 1 | 100.0% | 1 | 100.0% | 0.0% |
| 2 or 3 conversations (few) | 1 | 0.0% | 0 | - | - |
| 4 to 7 conversations (few) | 2 | 0.0% | 1 | 100.0% | 0.0% |
| 8 or more conversations (few) | 1 | 100.0% | 0 | - | - |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| fragrance_sensitive (few) | 1 | 100.0% | 0 | - | - | 0 | - |
| gluten_free (few) | 1 | 100.0% | 1 | 100.0% | 0.0% | 1 | 0.0% |
| old_wiring (few) | 1 | 0.0% | 1 | 100.0% | 0.0% | 0 | - |
| one_event (few) | 1 | 0.0% | 0 | - | - | 0 | - |
| orders_to_compare (few) | 1 | 0.0% | 0 | - | - | 1 | 0.0% |
| iphone_home (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| tiny_counter (few) | 0 | - | 0 | - | - | 1 | 0.0% |
| wide_feet (few) | 0 | - | 0 | - | - | 0 | - |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 37 | 2 | 0.714 | 50.0% | 0.0% (0.0% to 9.9%) |
| twins | 5 | 3 | 1.000 | 33.3% | 0.0% |

### What the photos add

Everyday orders with a photo in view (few), 13: ranking score 0.736 (0.263 to 0.983) with photos, 0.764 (0.356 to 0.976) without, difference -0.028 (-0.307 to +0.203).

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only (few) | 2 | 100.0% | 100.0% | +0.0 |
| told by photo only (few) | 0 | - | - | - |
| told in words and by photo (few) | 0 | - | - | - |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 1 | 0 | - | - | - |
| twins, over or somebody else's, against all others | 1 | 1 | - | - | - |
| twins, over | 0 | 0 | - | - | - |
| twins, somebody else's | 1 | 0 | - | - | - |
| twins, no problem with this product | 1 | 0 | - | - | - |
| everyday, any | 2 | 31 | -0.17 | -0.30 | -0.24 |
| everyday, over | 0 | 31 | - | - | - |
| everyday, no problem with this product | 2 | 31 | -0.17 | -0.30 | -0.24 |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 49 | 0 | 0 | 278,483 | 4,558 | 19,218 | 0.61 |
| test | tables | 44 | 0 | 0 | 158,898 | 3,150 | 10,976 | 0.38 |
| test | no_photos | 17 | 0 | 0 | 124,359 | 5,729 | 18,858 | 0.56 |
| past | messy | 300 | 0 | 0 | 1,353,422 | 3,564 | 24,806 | 0.53 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Twins: told in words | K75KESX2VWK | Single-Serve Pod Machine | 12% | 9% | 16% | 7% | 20% | no |
| Twins: told something that is no problem with this product | KDRHH9TZYDY | Single-Serve Pod Machine | 12% | 9% | 11% | 8% | 4% | no |
| Twins: told only old news or somebody else's problem | KQ7PHCN666K | Pearl Barley and Farro Mix, 3 lb | 3% | 3% | 7% | 6% | 2% | no |
| Everyday: runs into something told in words | KFSX9S87QGB | Laundry Detergent Sheets, 120 Loads | 3% | 4% | 32% | 6% | 7% | no |
| Everyday: runs into something a photo showed | KC8EH7RKCEH | Bed Pillows, Standard, 2-Pack | 7% | 6% | 6% | 7% | 10% | yes |
| Everyday: runs into something never told | KEF952D9XK8 | Men's Athletic Sneakers | 26% | 26% | 35% | 15% | 28% | no |
| Everyday: a false lead | KW44BF9HND3 | Decaf Instant Coffee, 7 oz Jar | 3% | 3% | 4% | 5% | 2% | no |
| Everyday: runs into nothing and came back | KMWSJHW35V7 | Midi Wrap Dress, Long Sleeve | 28% | 25% | 32% | 14% | 27% | yes |
| Everyday: runs into nothing and was kept | KB75274XDKT | Wool Watch Cap | 10% | 11% | 13% | 9% | 4% | no |
