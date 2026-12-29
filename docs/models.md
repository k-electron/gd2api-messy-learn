# The trained contestants

| Name | Learns from | Role |
|---|---|---|
| `regression` | tables | contestant, the simple baseline |
| `gbm` | tables + conversations as columns | contestant; also the input of GBM + Google |
| `gbm_tables` | tables | reference: what are the conversation columns worth? |
| `gbm_facts` | `gbm` + hidden facts | reference: what a perfect reader could add. The only one that sees `data/hidden/` |
| `product_rate` | the product's own past | reference |
| GBM + Google, `control` | `gbm`, with and without Google's answers | `combine` in `models.py` |

## Run

    python -m gd2.shop.models              # data/models/estimates.json; goes on where it stopped (.gd2/models), --workers 1 for one core
    python -m gd2.shop.models --columns    # past orders only: what do the conversation columns add?
    python -m gd2.shop.power               # how many orders are needed
    python tools/learn_curve.py            # trains the learning curve only into data/models/curve (committed, 94 MB), compares nothing with the truth; goes on where it stopped
    python -m gd2.shop.curve               # compares it with the truth: once, at the end

`estimates.json` holds a hash of the store. A file made from another store is refused.

## Columns

- **Tables** (`table.py`, about 675): the order; price and discount; track records of product, predecessor, brand and category; the customer's rates, reasons, sizes and habits; requests
  that were refused or approved and never sent, by category, subcategory, brand and product family; an unhappy rate that counts both like returns; contact counts; what the listing
  says (`listing.py`: its 200 most frequent words and pairs, common values of the catalogue fields, the largest amount for each of 25 units, and how alike listings are).
- **Words** (`words.py`): TF-IDF reduced to 40 topics; how well the text matches the new listing; terms that went with more returns than the tables explain, per subcategory,
  category and common word of the listing; a penalised pairing of text and listing. What learns from outcomes gives each customer a value from a copy that never saw them.
- **Facts by rule** (`said.py`, 59 columns): 43 facts about a customer or household, written in a clean room after `docs/said-brief.md`. Most columns pool them: how many facts are known, how many the
  listing runs into or suits, when and how often that was said, sums for groups such as skin, fit or home. One column per fact says whether the product fits it.

Every figure uses only what the shop knew **before** the order's moment. An approved return that is not here yet looks open, whatever becomes of it. The learned rows are order lines at least
45 days older than the first test order, so that their outcome is known. Refused and never sent requests count as kept.

## How settings are chosen

- Four stretches of 90 days, the last year before the test period. Each is judged on a quarter of the customers, who are left out of what is learned.
- Both GBMs start from the same 15 settings and go through the same successive halving: all 15 learn from an eighth of the customers, the best 6 from a third, the best 3 from all.
  Early stopping sets the number of trees, and 3 boosters are averaged. The regression chooses among 7 penalties.
- The lowest log loss wins. The estimates are then calibrated on the same stretches (a shift and a slope).
- For past orders, which GBM + Google learns from, each estimate comes from a copy that never saw the customer (5 groups).
- Nothing was chosen on test orders or on Google's answers.

## How many orders (planned on the first dataset, since thrown away)

These figures set the size of the final shop. Its own are added once its models are trained. `power.py` never compares a trained model's estimates for test orders with the truth: invented estimates that
rank as well as the GBM ranks past orders take their place.

| Two contestants agree (rank correlation) | Orders needed at 1, 2, 3, 4 per customer |
|---|---|
| 0.80 | 10,500, 12,300, 14,100, 16,000 |
| 0.90 | 5,800, 6,900, 8,000, 9,200 |

- For a true difference of 0.01 in ranking score, found 4 times in 5, with customers redrawn. How far Google will agree with the GBM is not known yet; in gd2api-learn it was 0.91.
- Several orders of a customer count for less, because a contestant that misjudges a person does so each time. We assume that half of the disagreement is of that
  kind. If none is, 4 per customer need 12,400 orders at 0.80; if all is, 22,300.
- Past orders: 8,000. Imperfect weights then cost 0.0016 on average, 0.006 in the worst twentieth. The first rule, at most 0.002 in 19 samples of 20, cannot be met even with 16,000, so
  on 2026-12-28, before any answer of Google, it became 0.002 on average. A simpler formula is not worth it: averaging Google and GBM is better only if both rank equally well.
- What is left to read is little. Ranking scores on the first dataset, with an earlier `said.py`, past / everyday orders: `gbm_tables` 0.818 / 0.833, `gbm` 0.820 / 0.835, `gbm_tables` with the true effect of every told
  clash 0.822 / 0.840. So a perfect reader could beat `gbm` by 0.002 to 0.004 through told clashes. At an agreement of 0.8 to 0.9, no affordable test shows that.
- **What has been scored on test orders so far:** the first shop's everyday orders, for the line above. That shop is thrown away. On the final shop no trained model has been compared with the truth on
  everyday or twin orders. The same question is measured there on past orders (`tools/ceiling.py`), weighted to the everyday share of told clashes.

## The final shop (v3), past orders only

Measured on 2026-12-28, before any test order was sent to Google. 95% intervals, customers redrawn.

| 9,411 past orders, each judged by a copy that never saw the customer | Log loss | AUROC | Ranking score |
|---|---|---|---|
| `regression` | 0.3570 | 0.7314 | 0.808 |
| `gbm_tables` | 0.3556 | 0.7349 | 0.819 |
| `gbm` | 0.3550 | 0.7364 | 0.816 |
| `gbm_facts` | 0.3551 | 0.7365 | 0.816 |
| `product_rate` | 0.3614 | 0.7183 | 0.779 |

- **The conversation columns don't clearly help here.** Against `gbm_tables`, `gbm` changes log loss by -0.0006 [-0.0014, +0.0002], AUROC by +0.0016 [-0.0005, +0.0035] and ranking score by -0.0025
  [-0.0041, -0.0010]: clearly worse in the measure that decides M1. `gbm` stays the contestant, because that was fixed before.
- By part, on 19,462 orders of the last year before the test (log loss against the tables, two fixed settings): `said.py` -0.0005 [-0.0011, +0.0001], `words.py` +0.0002 [-0.0002, +0.0007], both
  -0.0002 [-0.0008, +0.0004].
- **What a perfect reader could gain** (`tools/ceiling.py`), with past orders weighted to the everyday share of told clashes (2.0% instead of 1.0%): `gbm_tables` with the true effect of every told clash ranks
  0.0086 [0.0064, 0.0110] above `gbm`. Added to `gbm` itself it gives 0.0037 [0.0019, 0.0057], which is too low, because `gbm` has raised many of these orders already.
- **What the test can show**, with 15,697 everyday lines of 4,507 customers: a true difference of 0.012 in ranking score is found 4 times in 5 if two contestants agree at 0.80, 0.009 at 0.90 and 0.006 at 0.95.
  To find 0.01 at 0.80 would take 22,000 lines, more than the 16,000 planned, because some customers have up to 41 lines.
- **Pairs:** on the 1,081 hard pairs, a lead of 4.3 points over 50% and of 6.0 points over another contestant. On the 195 of them told by photo only, 10.0 and 14.2 points.
- **Past orders:** 9,411 are enough. With 8,000, imperfect weights cost 0.0015 in ranking score on average.

## Limits

- **The author of `table.py`, `listing.py` and `words.py` had seen the hidden list of circumstances.** Until 2026-12-28 `listing.py` held 104 yes/no patterns and 28 number patterns written by
  hand, and several marked nearly the same products as a hidden rule (`assembly` 0.98 overlap, `wool` 0.84, `app` 0.83; F1). All were removed before the first test order was sent to anybody
  and before any final training. What replaced them is chosen by frequency, and a test translates the listings into a made-up language to show that no word is known to the code.
  What remains is the choice of parts, above all to pair text with listings. That favours the trained models, not Google.
- The shop's sentences come from a bank of phrases, so the same wording returns more often than in real life. That helps the word columns.
- The vocabulary and topics are taken from all text before the test period, without outcomes. For a past order they reflect some text that is later than the order.
- `gbm_facts` learns the worth of the facts on the past orders in `truth.jsonl` only, like GBM + Google. It is a good reader's bonus, not a strict upper limit.
- Every test order is one line, so there are no columns about the rest of the basket.
- Halving can drop a setting that would only pay off with all the data. Keeping 6 and then 3 makes that unlikely, not impossible.
- LightGBM runs with one thread per booster and several side by side: results repeat, and on a busy machine it is faster.
