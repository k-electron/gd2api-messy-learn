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

**2026-12-28, gaps in the marks, found while the scoring was written.** Still no test order had been sent, and the store was not finished.

- **Question 7** cannot be measured as worded: in a twin pair the partner of a false lead is always the order that clashes. Orders with an ended circumstance or a near miss
  are therefore compared with other twin orders that do not clash and whose customers said nothing of the kind, at equal true odds.
- **M2 and question 3:** a gain can be clearly above zero and still be sure to be tiny (below 0.005, with an interval that excludes 0.01). That falls short.
- **Question 8** covers everyday orders and twins. It holds up only if Google is ahead on both, and falls short if it is behind on either.
- **Question 5:** the everyday set holds one order per customer, so frequent buyers are under-counted. Shares are weighted by the number of the customer's order lines in the
  test period (`weight` in `truth.jsonl`). The ranking questions stay unweighted: they are about telling customers' orders apart.
- **No verdict on fewer than 30** orders or pairs.

**2026-12-28, approved returns that are never sent.** The owner asked for them: the shop approves, the item never comes, and the order goes back to closed, kept. They count as
not returned. One more group is reported, without a verdict: test orders whose customer had such a case before. The band for attempts rises from 14-18% to 14.5-19% of order lines,
because attempts now include these. No mark has changed, no test order had been sent, and the final store was not built.

**2026-12-28, the GBM gets the conversations as columns.** The owner asked for a good-faith attempt to give the GBM what can be put into a table, so that it can do as well as it can
(spec, *Conversations as columns*). What this changes:

- **The contestant `gbm` is now the GBM with those columns**, in M1, in M2 and in question 4. This makes all three harder for Google. The marks themselves stay the same.
- The GBM on tables alone becomes the reference `gbm_tables`. The former reference `gbm_text` is gone, because it is now part of the contestant.
- **Question 8** asked whether the GBM could have read the text too. M1 and question 4 now answer that. It becomes: *is it worth turning conversations into columns?* Compared:
  `gbm` - `gbm_tables`, everyday orders. Holds up if clearly above; falls short if clearly below, or if the gain is below 0.005 with an interval that excludes 0.01.
- The learning curve shows the regression, `gbm` and `gbm_tables`.

No test order had been sent, the final store was not built, and no contestant had been scored on it.

**2026-12-28, after a hostile review of the first dataset** ([leaks-v1.md](reviews/leaks-v1.md)). It found no hidden truth in the requests and one
thing from the future: 10 of 6,336 showed a region to which the customer moved only later (no effect on the odds; corrected). And it found flaws in the twin test. No test order
had been sent. The shop is rebuilt once with these changes:

- **The two sides of a pair are matched on more.** Pairs told by photo alone are matched on the number of photos, pairs told in a refused return on refusals. Before, counting photos picked the
  right side in 86% of the one group, and counting refusals in 95% of the other.
- **Question 4 is judged on the hard pairs only:** those in which the partner, too, told the shop something that sounds relevant to the product but does no harm. In the other pairs, noticing that the
  subject came up at all is enough, so 50% is not what guessing gives. All pairs are still reported. The mark is unchanged: clearly above 50%, and clearly above the GBM.
- **Question 6** is judged on the difference with and without photos alone, which must be clearly above zero. It falls short if the difference is clearly below zero, or sure to be under 5 points.
  As with every question, it holds up only if Google also beats guessing: clearly above 50% with photos on the hard pairs among these.
- **Question 7 needs more old news and other people's problems.** Only 78 pairs had nothing but that. The aim is at least 300.
  They are compared with the twin orders of customers who told nothing on the subject, at equal true odds.
- **What M1 can show is limited, and will be said with the result:** in the first dataset 2.2% of everyday orders clashed with something the customer had told. Knowing all of these perfectly raises the
  ranking score by about 0.013. M1 mostly compares how well the contestants read tables. We did not raise that share, because it follows from how people in this shop talk and buy.

**2026-12-28, how many orders.** The power analysis on the first dataset ([docs/models.md](models.md)) says that about 10,500 everyday orders are needed to find a true difference of 0.01 in ranking score 4 times
in 5, if two contestants agree at 0.80. The first dataset had 3,612. No test order had been sent. So the shop is rebuilt larger:

- **17,000 customers and about 15,500 everyday order lines, now several per customer:** a plain draw of the order lines of the everyday customers. Lines of one customer resemble each other, which is why
  it takes 15,500 of them for what 10,500 independent ones would show. All intervals redraw whole customers.
- **Question 5 needs no weights any more.** The draw already has the shop's own mix. This replaces the note above.
- **No verdict on fewer than 30 customers** or pairs. Before, it said orders; this is stricter.
- About 1,350 pairs of twins, some 1,080 of them hard, and 8,000 to 9,500 past orders to learn how far to trust Google. *(First written: 1,500 pairs. With conversations that read more naturally, fewer customers tell a fact.
  Question 4 rests on the hard pairs, which are more than before.)*
- This makes the live run about 5 to 6 days long instead of 2 to 3. The final counts are added here once the shop is built and before the first test order is sent.

**2026-12-28, what M1 can and cannot show, measured again with the final kind of GBM.** On the first dataset, before any test order was sent:

- Knowing every clash that a customer had told, perfectly, would put a contestant only about **0.004** in ranking score above `gbm` on everyday orders, and about 0.007 above the GBM on tables alone. The 0.013 given above
  came from the reviewer's own, weaker table model.
- The reason: the rules in `said.py` already flag 99% of the told clashes on everyday orders. But only 27% of their alarms are real clashes. What is left for a better reader is telling true alarms from false ones.
  The rules were written from this same dataset, so 99% is flattering.
- A difference of 0.004 is too small for this test to find. **So if Google clearly wins M1, it is mostly because it reads the tables better, not the conversations.** Whether it can read is question 4, on the hard pairs.

We leave the marks and the shop's share of told clashes as they are. The figure is measured again on the final shop.

**2026-12-28, the final shop.** Built once from seed 1 (commit 7c54a4e), before any test order was sent: 17,000 customers, 15,626 everyday order lines of 4,516 customers, 1,295 pairs of twins (1,036 hard, 322 told by
photo only, 442 with nothing but old news or other people's problems, 80 told in a refused return) and 9,406 past orders. All 22 rates are in band ([calibration.md](calibration.md)).

**2026-12-28, that shop is rejected.** The shop of commit 7c54a4e failed two checks fixed beforehand: the blind clue test (22 of 30 found, 6 of 30 false alarms) and the realism bar (3.38, needed 3.5). No test order had been
sent to Google. It is rebuilt after repairs, so the sizes above will change; the pass marks do not. See [reviews/blind-v2.md](reviews/blind-v2.md) and [reviews/realism-v5.md](reviews/realism-v5.md).

**2026-12-28, additions after the leak review of the rejected shop** ([reviews/leaks-v2.md](reviews/leaks-v2.md)), before any test order was sent. The pass marks stay. Question 4 is also reported by kind of partner.
Question 6 is also reported on pairs where both customers sent a photo of some circumstance: only there does a right answer show that the picture was understood and not just noticed. A pair whose partner had a clash that ended
without the shop being told has no right answer and is left out of questions 4 and 7; the rebuilt shop should contain none.

**2026-12-28, the rebuilt shop (v3).** Built once, again from seed 1 (code 1191512), before any test order was sent: 17,000 customers, 15,697 everyday order lines of 4,507 customers, 1,351 pairs of twins and 9,411 past orders.
1,081 pairs are hard: 707 partners told something harmless, 187 said that it is over, 187 told of another person's problem. 195 hard pairs were told by photo only; in 179 of them both customers sent a photo of some circumstance.
68 clashes were told in a refused return. No pair has a partner whose fact ended unsaid. All 22 rates are in band and all 14 chains pass. It still has to pass the readings, the blind clue test and the leak checks.

**2026-12-28, checks on the final shop.** Blind clue test: 30 of 30 found, no false alarm in 30 ([reviews/blind-v3.md](reviews/blind-v3.md)). Realism: 3.73 from the usual reviewer (bar 3.5), 3.30 from the second
([reviews/realism-v7.md](reviews/realism-v7.md), with the faults that remain).

**2026-12-28, training runs beside Google's run** (the owner's idea, no test order sent yet). The live run doesn't wait for the trained models. What must be committed before the first test order: `said.py`, the training code and the way
it chooses its settings, on past orders only. From then on both are frozen, and training is a matter of computing time. GBM + Google comes last, since it learns from Google's answers on past orders. Everything is scored once, at the end.

**2026-12-28, training code frozen**, before any test order was sent. Files in `gd2/shop/` (first 12 digits of their sha256): store 1becb70a449a, listing 2f86cad91df9, table f2fc2db84db7, words bdcf15f16279, said 87a03d82dc57, models b32ae4227ec1, curve f82683484f2d.
The power analysis was corrected at the same time: it had assumed one everyday order per customer, but there are up to 41, and it would have claimed too much.

**2026-12-28, after the leak review of the final shop** ([reviews/leaks-v3.md](reviews/leaks-v3.md)), before any request was sent to Google. It found nothing that stops the run. What changes:

- **Question 6 gets a stricter mark.** The difference between Google with and without photos can be large although nothing was understood, because without photos only the harmless partner seems to have said something on the subject.
  So the verdict now rests on the 179 hard photo-only pairs in which both customers sent a photo of some circumstance. It holds if, on these pairs, Google with photos is clearly above 50% **and** clearly better than without photos.
  Both shares are shown, never the difference alone, and how often the photos move Google from the wrong side to the right one. Two outward signs (a short message with the photo, and a talk in the same category as the order) are right in 70% of
  these pairs for somebody who knows them. We say that Google understood the pictures only if it is clearly above 70%. The figure for all hard photo-only pairs is reported too.
- **Question 4** is shown separately for the 707 hard pairs with a harmless partner, next to the total. There, simple word lists are at 50%. Pairs with a partner who said that it is over are shown with and without an agent's answer such as "that
  doesn't stand in the way". The mark stays on all hard pairs.
- **Two requests are left out.** In 17 of 30,831 talks about an order, all about delivery, the talk begins minutes or hours before the order: a mistake in our generator. Two of them reach a request: the everyday order `K93G7SVV8E4`, which shows
  a talk about itself, and the past line `OD8ZVJFGA95/L1`. Both are neither sent nor scored, so 15,696 everyday lines and 9,410 past lines remain. The talks say nothing about a return. The store stays as it is.
- **Question 6, when it falls short** (added the same day, still before any request): with photos Google is at or below 50% on these pairs, or the gain from photos is surely under 5 points. Anything between is undecided. These are the older rules, now
  applied to the 179 pairs.

**2026-12-28, what the final shop can show** (`data/models/power.json`, [docs/models.md](models.md)), before any request was sent to Google. Measured on past orders only; no trained model has been compared with the truth on everyday or
twin orders. No mark changes.

- **The planned 0.01 is missed.** With 15,697 everyday lines, a true difference of **0.012** in ranking score is found 4 times in 5 if Google and the GBM agree at 0.80, 0.009 at 0.90 and 0.006 at 0.95. Finding 0.01 at 0.80 would take about
  22,000 lines, because some customers have up to 41. The shop stays as it is: it has passed its checks, and a larger one would have to pass them all again. If M1 ends undecided, the smallest difference that could have been found is stated
  with it. We will not add orders after seeing results.
- **M1 leaves little room for reading.** Knowing every told clash perfectly puts a contestant about 0.0086 [0.0064, 0.0110] above `gbm`. This replaces the 0.004 and 0.007 from the first dataset. That much is found only if the two agree at
  about 0.9 or more. Whether Google can read is still decided by question 4, on the hard pairs.
- **The conversation columns don't clearly help the GBM on this shop.** On past orders `gbm` is 0.0025 [0.0010, 0.0041] *below* `gbm_tables` in ranking score, and not clearly different in log loss or AUROC. `gbm` stays the contestant,
  because that was fixed before. **M1 will therefore be shown against `gbm_tables` too, right next to it,** and a Google lead over `gbm` that isn't also a lead over `gbm_tables` will be described as such.
- **Pairs:** the 1,081 hard pairs show a lead of 4.3 points over 50% and of 6.0 over another contestant; the 195 photo-only pairs show 10.0 and 14.2.

**2026-12-28, after the leak check on the real photos** ([reviews/leaks-v3.md](reviews/leaks-v3.md), "Real photos"). The pilot on past orders was running; no everyday or twin order had been sent. Nothing stops the run.

- **Question 6, how to read it.** The mark stays. On the 179 pairs, picture statistics such as colour and contrast get 58% to 61% without any understanding, and the two outward signs 70%. Somebody who learned from the hidden answers how to weigh
  signs and statistics would get 78%. Google never sees those answers, so 70% stays the line above which we say that it understood the pictures, and the 78% is shown next to it.
- **A flaw in our shop:** in 269 of 2,044 circumstance photos (13%) the customer's words describe another view than the picture, for example "the hem when I stand up" with a photo of sleeves. The circumstance shown is still the right one, and the
  flaw favours neither side of a pair (49.7% +-3.7). In 48 of the 179 pairs it
  touches the latest such photo of either customer, in 53 any of them ([list](reviews/mismatched-photos.json)). Google sees them all, so question 6 is also shown without the 53 pairs, on the 126 that remain. The verdict stays on all 179.
  The store stays as it is, because new wording would void every check made on it.
- **What question 6 can't show:** the pictures are rendered scenes that follow few patterns. A good result means that Google recognises these scenes, not that it would do as well on real customers' photos.

**2026-12-28, provisional figures during the run** (before any test order was sent). The first version of this file said that everything is scored once, at the end. The owner wants the results page to follow the run, so scores are made and
published while it goes on, marked PROVISIONAL. What keeps this honest: the number of requests, their order, the marks, the training code and the settings are fixed before the start, and nothing about them changes because of a provisional figure.
The run is neither stopped early nor extended. Verdicts count only from the complete run. Faults that show up on the way are fixed if they are faults for every contestant alike, and each fix is dated here.

**2026-12-28, the pilot** (661 requests on 300 past orders, `runs/live-pilot`), before any test order was sent. Whether Google was right was not looked at. No errors, no unusable answers, 1.07 to 1.10 times the expected tokens.
On past orders Google's risk score and `gbm` agree at a rank correlation of 0.82, so M1 can find a difference of about 0.012, as planned for 0.80. Google with everything and Google with tables only agree at 0.98.
We had considered asking only a share of the orders with tables only, if the two agree that closely. We ask all of them: the saving is about a day, and question 3 needs them to tell a small gain from none.
