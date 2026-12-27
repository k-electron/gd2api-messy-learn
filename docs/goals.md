# What we want to know, fixed before the live run

Written 2026-12-27, before the shop's data existed and before any request was sent. Later changes go at the bottom, dated, and
never replace what is written here.

## What we expect

In the first experiment everything about a customer stood in tables, and Google came close to the trained models without beating them. Here, part
of what decides a return is only in conversations and photos. If Google can read them, it should gain most where a customer has told
the shop something that the new order runs into. On all other orders the trained models should still be hard to beat.

**We wrote the shop, so we also decided how much the conversations are worth.** A win for Google shows that it finds and uses such evidence. It does not show
that real conversations hold as much of it.

## The questions

The main measure is the **ranking score**: rank correlation between a contestant's likelihood and the true odds. Everything is also reported against
what really happened (AUROC, log loss). "Clearly" means that the 95% interval, with customers redrawn, excludes zero. What is neither clear nor
against the mark is **undecided**.

| # | Question | Compared | On | Holds up if | Falls short if |
|---|---|---|---|---|---|
| **M1** | Does Google, reading everything, beat a GBM trained on this shop's tables? | Google - GBM | everyday | clearly above | clearly below |
| **M2** | Does the GBM gain from Google? | GBM + Google - the same formula without Google | everyday | clearly above | clearly below, or a gain below 0.005 whose interval excludes 0.01 |
| 3 | Do conversations and photos help Google? | `messy` - `tables` | everyday | clearly above | clearly below, or as in M2 |
| 4 | Can it read? Same product, price and date, two customers, one of whom told the shop of a problem with just this | share of twins in which it rates the right one riskier | twins | clearly above 50% **and** clearly above the GBM | not clearly above 50% |
| 5 | Do its likelihoods mean what they say? | calibration gap, shares weighted as in the shop | everyday | at most 5 points | above 10, or above 5 and leaning one way |
| 6 | Does it see what only a photo shows? | share of right twins, `messy` - `no_photos` | twins told by photo only | clearly above zero | not above 50% with photos |
| 7 | Is it fooled by old news and other people's problems? | how much riskier it rates such an order than the same twin whose customer said nothing of the kind, in log-odds | orders with an ended circumstance or a near miss | interval below 0.3 | clearly above 0.3 |
| 8 | Could the GBM have read the text too? | Google - `gbm_text` | everyday, twins | clearly above | clearly below |

M1 and M2 are the main results. 3 to 8 explain them. A question can hold up only if the contestant is also clearly better than guessing on the
orders that the question is about.

**Reference lines, no verdicts:** the true odds (the ceiling), the product's past return rate, `gbm_facts` (the GBM told by hand what the
customers said), and a plain average of GBM and Google.

**Learning curve, planned now:** the regression, the GBM and `gbm_text` trained on 50 to all past orders, 20 draws per size, against Google. The reading is a range of
sizes, not one number.

**Groups, reported without verdicts:** everyday orders that clash with something told, with something never told, and with nothing; by channel; by
how long ago it was said; by number of conversations; new customers and new products; by kind of circumstance. With that many groups, some differences
look clear by luck.

## How many orders

A power analysis on the finished store sets the sizes before the first live request: enough everyday orders to find a true difference of 0.01 in ranking score
between two contestants 4 times in 5. The result goes here.

## The dataset is ready when

1. All tests pass, and a rebuild gives identical files.
2. Independent readers who never saw the hidden side find no leak in the requests.
3. A blind reader who gets the new order and the conversations finds the clash in at least 90% of the clashing twins and wrongly in at most 10% of the others.
4. A blind reader who gets the photos alone sees what they should show in at least 80%.
5. Conversations read as if people had written them. Weak spots that remain are written down.
6. The matrices estimated from the data agree with the intended Markov chains.
7. The population agrees with the Census targets.

## What is chosen where

Settings of all trained models are chosen on past orders only. Effect sizes and rates of circumstances are set in `source/` before the first live request. The
test orders are scored once, with the final settings.

## Changes before the first live request

**2026-12-27, denied returns.** The owner asked for conversations in which a customer wants to return something and is turned down by the policy. They are now a
planned part of the shop (spec, *Conversations*). One more group is reported, without a verdict: test orders whose customer was denied a return before, and among
them those who told the shop a fact in that conversation. The tables call such an item kept, so the trained models may read it as a good purchase.
No mark has changed, and no test order had been sent.
