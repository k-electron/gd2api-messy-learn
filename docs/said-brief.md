# Brief: turn what customers said into columns

You write one file, `gd2/shop/said.py`, and its test, `tests/test_said.py`. This page is all you need to know about the project.

## The task

A shop has orders, returns and the full text of its past service conversations. For each new order, a GBM (LightGBM) estimates the chance that the item comes back. It already
gets some 550 columns: prices, sizes, track records, reason codes, contact counts, and general text features (TF-IDF reduced by SVD, similarity to the listing, terms that go
with returns). What is missing is what a careful colleague would note in the customer's file after reading the conversations.

Read conversations, find out **what customers tell the shop that bears on whether a later product will suit them**, and write rules (regular expressions, word lists, small
grammars, plain Python) that turn it into columns. Which facts there are is for you to find out. Think about when it was said, whether it still holds, who it is
about, and how it relates to what the listing of the new order says. Do what a competent team would do in a week without a language model.

## Clean room

Your rules must come from the store alone. So **open only these**: this page, `gd2/shop/store.py`, `gd2/shop/table.py`, `gd2/shop/listing.py`, `gd2/shop/said.py`, and `data/store/` through
the helpers below. Do not open, search or list anything else in the repository: no other page in `docs/`, no other code, no other test, no other folder in `data/`, no
git history, no other project on this machine. If you have read any of it already, say so before you start, and stop.

- Read only conversations from **before the test period, of customers without a test order**. Never look at test orders or at what became of them.
- Do not call a language model from the code. Your own reading may inspire rules, but code must apply them, the same way to everybody.
- Photos are out of bounds, except for how many were sent.

```python
from gd2.shop.store import load_store
store = load_store()
first = min(c["as_of"] for c in store.checkouts.values())
testers = {c["customer_id"] for c in store.checkouts.values()}
talks = [c | {"messages": [m for m in c["messages"] if m["at"] < first]} for c in store.conversations.values()
         if c["customer_id"] not in testers and c["messages"][0]["at"] < first]
```

A conversation has `channel` (email, chat, or phone: an automatic transcript with slips), `topic_code`, `sku`, `order_id` and `messages[{at, from: customer|agent, text, photos}]`. Emails quote
earlier messages after `>`. `store.product(sku)` gives a listing: `title, category, subcategory, price, attributes, details[]`. Keep a third of these customers aside when you write
rules, and use them to check.

## The interface

```python
class Said:
    def __init__(self, store: Store, table: Table) -> None: ...
    def columns(self, rows: np.ndarray) -> pd.DataFrame: ...
```

- `rows` are places in the table. For row `i`: `table.customers[i]`, `table.skus[i]` (the product ordered), `table.at[i]` (seconds since 1970; `table.asked_at` and `table.happened_at` in table.py
  turn stamps into the same unit), `table.is_test[i]`. The first rows are past order lines, the last ones test orders. All are treated alike.
- Return one row per entry of `rows`, in that order. Names start with `said_`. Values are numbers: 0/1, counts, days; NaN where there is nothing to say. No infinities, no codes for names.
- **Only messages sent before `table.at[i]` count** (strictly), also within a conversation that was still going on. Compare with `happened_at(message["at"]) < table.at[i]`.
- **No outcomes.** Do not use `table.returned_at`, `store.returns`, a conversation's `outcome`, or anything learned from them. The GBM learns what a fact is worth. You say what was said.
- The same input gives the same output. All rows of the full store (some 250,000) in under 5 minutes. No new dependencies: standard library, numpy, pandas.
- At most about 150 columns. A few that sum up go further than many rare ones: a fact that 1 customer in 500 mentions gives the GBM little to learn from, but
  "something they told us speaks against this item" can pool all of them.

## Does it help?

    python -m gd2.shop.models --columns

trains on past orders only and judges on the last year before the test period, on customers left out. It compares the GBM on tables alone, with the general text features (`words`), with yours
(`said`) and with both: log loss, AUROC, differences with 95% intervals (also for orders after a conversation only), and how much each of your columns contributes. It takes
several minutes. Run it by all means, but do not read `models.py`.

- Judge your rules first by reading, not by this number: draw 100 conversations at random, note by hand what is in them, and count what the rules miss and what they get wrong. Report both.
- The interval is wide compared with what one more rule can add. Do not keep or drop single rules because the number moved a little: that fits noise. Use it to see whether the whole helps.
- If the columns make it worse, find out why (too many, too rare, wrong) and improve them.

## Done when

1. `tests/test_said.py` passes: hand-written conversations with the facts they hold, some with none, and a message planted after the order that changes nothing.
2. `python -m pytest -q tests/test_said.py tests/test_table.py` passes, and `--columns` runs.
3. You report in at most 25 lines: the kinds of facts found and how often they occur, hits and misses on conversations that you had not used for writing, what `--columns` said, what the rules cannot
   catch, and anything about this brief that gave away more than the store does.

Then the file is frozen. It is not changed after the first test order has been sent to anybody.
