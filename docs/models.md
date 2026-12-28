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

    python -m gd2.shop.models              # data/models/estimates.json
    python -m gd2.shop.models --columns    # past orders only: what do the conversation columns add?
    python -m gd2.shop.power               # how many orders are needed
    python -m gd2.shop.curve               # learning curve, goes on where it stopped

`estimates.json` holds a hash of the store. A file made from another store is refused.

## Columns

- **Tables** (`table.py`, about 500): the order; price and discount; track records of product, predecessor, brand and category; the customer's rates, reasons, sizes and habits; requests
  that were refused or approved and never sent, by category, subcategory, brand and product family; an unhappy rate that counts both like returns; contact counts; what the listing
  says (`listing.py`: 28 numbers, 104 yes/no facts, and how alike listings are).
- **Words** (`words.py`): TF-IDF reduced to 40 topics; how well the text matches the new listing; terms that went with more returns than the tables explain, per subcategory,
  category and common word of the listing; a penalised pairing of text and listing. What learns from outcomes gives each customer a value from a copy that never saw them.
- **Facts by rule** (`said.py`): written in a clean room after `docs/said-brief.md`. Until then it gives no columns.

Every figure uses only what the shop knew **before** the order's moment. An approved return that is not here yet looks open, whatever becomes of it. The learned rows are order lines at least
45 days older than the first test order, so that their outcome is known. Refused and never sent requests count as kept.

## How settings are chosen

- Four stretches of 90 days, the last year before the test period. Each is judged on a quarter of the customers, who are left out of what is learned.
- Both GBMs get the same grid of 15 settings, the same stretches, early stopping and an average of 3 boosters. The regression chooses among 6 penalties.
- The lowest log loss wins. The estimates are then calibrated on the same stretches (a shift and a slope).
- For past orders, which GBM + Google learns from, each estimate comes from a copy that never saw the customer (5 groups).
- Nothing was chosen on test orders or on Google's answers.

## Limits

- **The author of `table.py`, `listing.py` and `words.py` knew the hidden list of circumstances.** Found on 2026-12-28: of the 104 yes/no listing
  facts in `listing.py`, several mark nearly the same products as a hidden rule (`assembly` 0.98 overlap, `wool` 0.84, `app` 0.83; F1). They are columns of all trained models.
  They were removed from `words.py`, which now takes the common words of the listings by frequency. It names no word or topic, and its settings were set once and not tuned. But
  the choice to pair text with listings was made knowing how the shop works. This favours the trained models, not Google.
- The shop's sentences come from a bank of phrases, so the same wording returns more often than in real life. That helps the word columns.
- The vocabulary and topics are taken from all text before the test period, without outcomes. For a past order they reflect some text that is later than the order.
- `gbm_facts` learns the worth of the facts on the past orders in `truth.jsonl` only, like GBM + Google. It is a good reader's bonus, not a strict upper limit.
- Test orders have one line, so there are no columns about the rest of the basket.
- LightGBM runs with one thread per booster and several side by side: results repeat, and on a busy machine it is faster.
