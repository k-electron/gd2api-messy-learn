# Report: live-test

> **PROVISIONAL: 6 of 18,398 test orders are answered in every condition compared, and only those count. PROVISIONAL: GBM + Google has learned from 300 of 9,410 past orders.**

Made 2026-12-28 17:54 UTC from 6 test orders. Answers by `gemini-decision-2`.

Brackets hold 95% intervals, with customers redrawn and twins kept together. The ranking score is the rank correlation with the true odds. "Few" marks fewer than 30 customers or pairs.

## Verdicts

| # | Question | Verdict | Numbers |
|---|---|---|---|
| M1 | Does Google, reading everything, beat a GBM trained on this shop's records, conversations turned into columns included? | undecided, so far | Google minus GBM, everyday: ranking score +0.000, n = 5<br>What M1 can show is limited: 0 of these orders (0.0%) run into something the customer had told. Knowing all of that perfectly adds 0.000 to the ranking score.<br>Beside it, without a say in the verdict: Google minus GBM, tables only, everyday: ranking score -0.200, n = 5.<br>The test on all 15,697 everyday orders finds a true difference of 0.012 in ranking score 80% of the time, and smaller ones less often. This is for the agreement between Google and the GBM measured here, 0.80 (read between the agreements listed in the analysis made before the run). Only 5 orders count here, so only larger differences are found.<br>Too few customers or pairs for a verdict. |
| M2 | Does the GBM gain from Google? | undecided, so far | GBM + Google minus GBM, same formula without Google, everyday: ranking score +0.200, n = 5<br>Too few customers or pairs for a verdict.<br>With doubt about the formula's weights: +0.200. |
| 3 | Do conversations and photos help Google? | undecided, so far | Google minus Google, tables only, everyday: ranking score +0.000, n = 5<br>Too few customers or pairs for a verdict. |
| 4 | Can it read? Two customers place the same order. One has told the shop of a problem with just this, the other something that sounds relevant but does no harm | cannot be asked yet | Hard pairs whose other customer told of something harmless here (few), 0: Google -, GBM -.<br>Hard pairs whose other customer told of something over, and said so (few), 0: Google -, GBM -.<br>Of these, an agent answered that it does not stand in the way (few), 0: Google -, GBM -.<br>Of these, an agent did not answer that it does not stand in the way (few), 0: Google -, GBM -.<br>Hard pairs whose other customer told of somebody else's problem (few), 0: Google -, GBM -. |
| 5 | Do its likelihoods mean what they say? | undecided, so far | Google, everyday: calibration gap 8.2 points, n = 5<br>Google, everyday: too high (+) or too low (-) by +0.0 points, n = 5<br>Too few customers or pairs for a verdict. |
| 6 | Does it see what only a photo shows? | cannot be asked yet |  |
| 7 | Is it fooled by old news and other people's problems? | cannot be asked yet |  |
| 8 | Is it worth turning conversations into columns for the GBM? | undecided, so far | GBM minus GBM, tables only, everyday: ranking score -0.200, n = 5<br>Too few customers or pairs for a verdict. |

## Everyday orders: 5, of 5 customers

0.0% came back. Saying that of every order would give a log loss of 0.001.

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | 0.900 | - | 0.226 | 4.6 | -2.9 |
| GBM | 0.700 | - | 0.230 | 5.2 | -2.6 |
| Google | 0.700 | - | 0.267 | 8.2 | +0.0 |
| GBM + Google | 0.900 | - | 0.126 | 13.8 | -10.9 |
| GBM, same formula without Google | 0.700 | - | 0.141 | 11.2 | -9.7 |
| GBM, tables only | 0.900 | - | 0.221 | 8.3 | -3.3 |
| GBM told the facts by hand | 0.700 | - | 0.223 | 5.4 | -3.1 |
| Google, tables only | 0.700 | - | 0.234 | 7.7 | -2.4 |
| Average of GBM and Google | 0.700 | - | 0.247 | 8.5 | -1.3 |
| The product's past return rate | 0.700 | - | 0.259 | 3.4 | -0.2 |
| True odds (the ceiling) | 1.000 | - | 0.283 | 0.0 | +0.0 |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | +0.200 | - | -0.004 |
| Regression minus Google | +0.200 | - | -0.041 |
| Regression minus GBM + Google | +0.000 | - | +0.100 |
| GBM minus Google | +0.000 | - | -0.037 |
| GBM minus GBM + Google | -0.200 | - | +0.104 |
| Google minus GBM + Google | -0.200 | - | +0.141 |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 10.5% | 21.1% | 42.1% |
| GBM | 10.5% | 21.1% | 42.1% |
| Google | 6.1% | 12.1% | 24.2% |
| GBM + Google | 10.5% | 21.1% | 42.1% |
| GBM, same formula without Google | 10.5% | 21.1% | 42.1% |
| GBM, tables only | 10.5% | 21.1% | 42.1% |
| GBM told the facts by hand | 10.5% | 21.1% | 42.1% |
| Google, tables only | 6.1% | 12.1% | 24.2% |
| Average of GBM and Google | 6.1% | 12.1% | 24.2% |
| The product's past return rate | 6.1% | 12.1% | 24.2% |
| True odds (the ceiling) | 10.5% | 21.1% | 42.1% |

## Twin orders: 1, of 1 customers

0.0% came back. Saying that of every order would give a log loss of 0.001.

|  | Ranking score | AUROC | Log loss | Calibration gap, points | Too high (+) or low (-), points |
|---|---|---|---|---|---|
| Regression | - | - | 0.031 | 1.0 | -1.0 |
| GBM | - | - | 0.030 | 1.1 | -1.1 |
| Google | - | - | 2.010 | 82.6 | +82.6 |
| GBM + Google | - | - | 0.108 | 6.2 | +6.2 |
| GBM, same formula without Google | - | - | 0.051 | 0.9 | +0.9 |
| GBM, tables only | - | - | 0.024 | 1.7 | -1.7 |
| GBM told the facts by hand | - | - | 0.056 | 1.4 | +1.4 |
| Google, tables only | - | - | 0.042 | 0.1 | +0.1 |
| Average of GBM and Google | - | - | 0.594 | 40.7 | +40.7 |
| The product's past return rate | - | - | 0.019 | 2.2 | -2.2 |
| True odds (the ceiling) | - | - | 0.041 | 0.0 | +0.0 |

| Difference | Ranking score | AUROC | Log loss |
|---|---|---|---|
| Regression minus GBM | - | - | +0.001 |
| Regression minus Google | - | - | -1.979 |
| Regression minus GBM + Google | - | - | -0.077 |
| GBM minus Google | - | - | -1.980 |
| GBM minus GBM + Google | - | - | -0.078 |
| Google minus GBM + Google | - | - | +1.902 |

Share of all returns among the orders rated riskiest, by the true odds:

|  | Riskiest 5% | Riskiest 10% | Riskiest 20% |
|---|---|---|---|
| Regression | 5.0% | 10.0% | 20.0% |
| GBM | 5.0% | 10.0% | 20.0% |
| Google | 5.0% | 10.0% | 20.0% |
| GBM + Google | 5.0% | 10.0% | 20.0% |
| GBM, same formula without Google | 5.0% | 10.0% | 20.0% |
| GBM, tables only | 5.0% | 10.0% | 20.0% |
| GBM told the facts by hand | 5.0% | 10.0% | 20.0% |
| Google, tables only | 5.0% | 10.0% | 20.0% |
| Average of GBM and Google | 5.0% | 10.0% | 20.0% |
| The product's past return rate | 5.0% | 10.0% | 20.0% |
| True odds (the ceiling) | 5.0% | 10.0% | 20.0% |

## Twins: 0 pairs, 0 of them hard

How often the customer who told the shop of the problem is rated riskier. In a hard pair the other customer, too, told something that sounds relevant. Only there does guessing give 50%: in the rest, it is enough to notice that the subject came up.

Nothing yet.

Rules that read nothing, for comparison: how often the customer with more of something is the one with the problem.

|  | Hard pairs | All pairs |
|---|---|---|
| More photos sent | - | - |
| More returns refused | - | - |
| More text by the customer | - | - |
| More conversations | - | - |

## Groups of everyday orders

Ranking score. No verdicts here: with this many groups, some differences look clear by luck.

|  | Orders | Regression | GBM | Google | GBM + Google |
|---|---|---|---|---|---|
| Runs into something the customer told (few) | 0 | - | - | - | - |
| Runs into something told in words only (few) | 0 | - | - | - | - |
| Runs into something told by photo only (few) | 0 | - | - | - | - |
| Runs into something told in words and by photo (few) | 0 | - | - | - | - |
| Runs into something never told (few) | 1 | - | - | - | - |
| Runs into nothing (few) | 4 | 1.00 | 0.80 | 1.00 | 1.00 |
| False lead: told, but said to be over, or no problem here (few) | 0 | - | - | - | - |
| Last contact by email (few) | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| Last contact by chat (few) | 1 | - | - | - | - |
| Last contact by phone (few) | 2 | -1.00 | -1.00 | -1.00 | -1.00 |
| 1 conversation (few) | 1 | - | - | - | - |
| 2 or 3 conversations (few) | 1 | - | - | - | - |
| 4 to 7 conversations (few) | 2 | 1.00 | 1.00 | 1.00 | 1.00 |
| 8 or more conversations (few) | 1 | - | - | - | - |
| Was denied a return before (few) | 1 | - | - | - | - |
| Told the shop a fact while being denied a return (few) | 0 | - | - | - | - |
| Never denied a return (few) | 4 | 0.80 | 0.40 | 0.80 | 0.80 |
| Had an approved return that was never sent (few) | 1 | - | - | - | - |
| Told the shop a fact about a return approved but never sent (few) | 0 | - | - | - | - |
| No approved return left unsent (few) | 4 | 0.80 | 0.80 | 0.40 | 0.80 |
| Customer for less than a year (few) | 0 | - | - | - | - |
| Customer for a year or more (few) | 5 | 0.90 | 0.70 | 0.70 | 0.90 |
| On sale for less than 3 months (few) | 0 | - | - | - | - |
| On sale for 3 months or more (few) | 5 | 0.90 | 0.70 | 0.70 | 0.90 |
| No photo in any conversation (few) | 3 | 0.50 | 0.50 | 0.50 | 0.50 |
| At least one photo (few) | 2 | 1.00 | 1.00 | 1.00 | 1.00 |

## What the customers told

"Found" is how often Google answers yes when asked whether the customer has told the shop of a problem with this order. All orders of both sets that run into something told.

|  | Orders | Found | Pairs | Google right | GBM right |
|---|---|---|---|---|---|
| told in words only (few) | 1 | 100.0% | 0 | - | - |
| told by photo only (few) | 0 | - | 0 | - | - |
| told in words and by photo (few) | 0 | - | 0 | - | - |
| never told (few) | 1 | 0.0% | 0 | - | - |
| told less than 3 months ago (few) | 0 | - | 0 | - | - |
| told 3 to 12 months ago (few) | 1 | 100.0% | 0 | - | - |
| told 1 to 2 years ago (few) | 0 | - | 0 | - | - |
| told more than 2 years ago (few) | 0 | - | 0 | - | - |
| told by email (few) | 1 | 100.0% | 0 | - | - |
| told by chat (few) | 0 | - | 0 | - | - |
| told by phone (few) | 0 | - | 0 | - | - |
| told no fact while being denied a return (few) | 1 | 100.0% | 0 | - | - |
| told a fact while being denied a return (few) | 0 | - | 0 | - | - |
| told no fact about a return approved but never sent (few) | 1 | 100.0% | 0 | - | - |
| told a fact about a return approved but never sent (few) | 0 | - | 0 | - | - |
| 1 conversation (few) | 1 | 100.0% | 0 | - | - |
| 2 or 3 conversations (few) | 0 | - | 0 | - | - |
| 4 to 7 conversations (few) | 0 | - | 0 | - | - |
| 8 or more conversations (few) | 0 | - | 0 | - | - |

### By circumstance

|  | Orders | Found | Pairs | Google right | GBM right | False leads | False alarms |
|---|---|---|---|---|---|---|---|
| gluten_free (few) | 1 | 100.0% | 0 | - | - | 0 | - |
| orders_to_compare (few) | 0 | - | 0 | - | - | 0 | - |

### The question itself

|  | Orders | Told | AUROC | Found | False alarms |
|---|---|---|---|---|---|
| everyday | 5 | 0 | - | - | 0.0% |
| twins | 1 | 1 | - | 100.0% | - |

### What the photos add

Everyday orders with a photo in view (few), 2: ranking score 1.000 with photos, 1.000 without, difference +0.000.

| Twins | Pairs | Right with photos | Right without | Difference, points |
|---|---|---|---|---|
| told in words only (few) | 0 | - | - | - |
| told by photo only (few) | 0 | - | - | - |
| told in words and by photo (few) | 0 | - | - | - |

### False leads

How much riskier orders with a false lead are rated than orders of customers who told nothing on the subject, at the same true odds, in log-odds:

|  | False leads | Others | Google | GBM | GBM, tables only |
|---|---|---|---|---|---|
| twins, over or somebody else's | 0 | 0 | - | - | - |
| twins, over or somebody else's, against all others | 0 | 0 | - | - | - |
| twins, over | 0 | 0 | - | - | - |
| twins, somebody else's | 0 | 0 | - | - | - |
| twins, no problem with this product | 0 | 0 | - | - | - |
| everyday, any | 0 | 4 | - | - | - |
| everyday, over | 0 | 4 | - | - | - |
| everyday, no problem with this product | 0 | 4 | - | - | - |

## Tokens and time

| Run | Condition | Answered | Blocked | Failed | Tokens | Per request | Largest | Seconds |
|---|---|---|---|---|---|---|---|---|
| test | messy | 7 | 0 | 0 | 42,177 | 4,565 | 16,907 | 0.61 |
| test | tables | 9 | 0 | 0 | 28,709 | 1,617 | 10,976 | 0.39 |
| test | no_photos | 3 | 0 | 0 | 23,310 | 3,779 | 16,373 | 0.9 |
| past | messy | 300 | 0 | 0 | 1,353,422 | 3,564 | 24,806 | 0.53 |

## Examples

From each group, the order whose likelihood by Google is the middle one of the group (the lower of two; of equals, the first by ID). A customer shown already is passed over for the next one up. Left out are orders on which sensible readers would disagree, and those where something told is over but the shop has not heard so.

| Group | Order | Product | Regression | GBM | Google | GBM + Google | True odds | Came back |
|---|---|---|---|---|---|---|---|---|
| Everyday: runs into something never told | KEF952D9XK8 | Men's Athletic Sneakers | 26% | 26% | 35% | 15% | 28% | no |
| Everyday: runs into nothing and was kept | KVDDAA7FVMW | Men's Shawl Collar Cardigan | 14% | 18% | 12% | 8% | 5% | no |
