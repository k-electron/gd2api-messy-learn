# gd2api-messy-learn

**Can Google's Decisions API find what matters in years of messy customer conversations, and is that worth anything beside a model trained on the shop's tables?**
To find out, four contestants rate the same new orders by how likely they are to come back. The shop is invented, so we know the true odds.

1. **Regression:** a logistic regression, trained on this shop's past orders.
2. **GBM:** gradient boosted trees, the usual first choice for tables, trained on the same orders.
3. **Google's API:** the Gemini Decisions API (`gemini-decision-2`). It takes an input and closed questions, and returns probabilities instead of text.
   It has no training on this shop, but it also reads the customer's earlier emails, chats, phone transcripts and photos.
4. **GBM + Google:** a small formula that learns from past orders how far to trust each.

**There are no results yet.** The shop is still being built, and no test order has been sent to Google. What we want to know, and what counts as a pass, is
already written down in [`docs/goals.md`](docs/goals.md).

## What is different from the first experiment

In [gd2api-learn](https://github.com/k-electron/gd2api-learn), everything about a customer stood in tables. Google came close to the trained models there, but not ahead of them.
Here, much of what matters was only ever *said*. Someone mentions an induction cooktop in an email about a scratched skillet, and a year later orders a copper pan.
No column records that.

Most conversations hold nothing useful, some facts have stopped being true, and some show only in a photo.

We wrote the shop, so we also decided how much the conversations are worth. The experiment can show whether Google finds and uses such evidence.
It can't show how much of it real conversations hold.

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e '.[dev]'
export GEMINI_API_KEY=...   # not needed for --mock, or in a Claude cloud session with a network secret
python -m pytest -q -n auto   # never touches the network
```

**Create the key in an [AI Studio](https://aistudio.google.com) project with no billing linked.**
Without billing you can't be charged. The limiter in this repo is there as a backup.

Google uses free-tier input to improve its products, so send synthetic data only.

## Use

Add `--store tests/fixtures/ministore` to `plan`, `show` and `run --mock` to try them on a tiny shop with six customers.

```bash
gd2 plan                   # requests, tokens and days; sends nothing
gd2 show <checkout_id>     # read one request as Google gets it
gd2 run --mock --limit 5   # offline, with made-up answers
gd2 run --limit 5          # the first 5 test orders, for real
gd2 status                 # how far the runs are
gd2 quota                  # usage so far on this machine
```

Google is asked about each test order in up to three conditions: `tables` (no conversations), `messy` (everything) and `no_photos` (only where there is a photo to
leave out). `--condition messy` picks one. Past orders, from which GBM + Google learns, are asked in `messy` only.

The whole experiment is two commands. Give the same command again to continue after any kind of stop.

```bash
gd2 run --past --condition messy --condition tables --condition no_photos --limit 300 --name pilot --wait
gd2 pilot --run-dir runs/live-pilot      # errors, real tokens, spread of the answers, agreement of the conditions
gd2 run --all --pilot runs/live-pilot --wait     # everything, into runs/live-test and runs/live-past
tools/waves.sh runs/live-test runs/live-past     # beside it: new figures on the site every 20 minutes, answers saved every hour
tools/start_run.sh                              # starts both, and the provisional figures; repeat it after a restart
gd2 report --run-dir runs/live-test --past-run runs/live-past
```

`--wait` waits for the next day whenever the daily cap is reached, and sits out outages. In the full run, test and past orders are mixed and all conditions of
an order are asked together, so a change at Google during the run hits all of them alike. The pilot uses past orders only. Its `messy` answers count in the full
run as long as the requests are worded the same.

## Staying free

| | Google's free limit | Our cap (95%) |
|---|---|---|
| Requests/minute | 200 | 190 |
| Input tokens/minute | 50,000 | 47,500 |
| Requests/day (Pacific) | 10,000 | 9,500 |

The number of orders follows from what the questions need, not from these limits, so a full run may take days. Each answer is saved as it arrives,
and a stopped run continues without asking again for what it has.

Every attempt counts, including failures and retries, in a ledger shared by all processes on this machine (`.gd2/`). Google counts per project, so usage from another
machine or another app doesn't show up in it. If the ledger is lost with its container, the next run books today's requests again from the saved answers. Without billing, going over should get you a 429 and no bill.
After a 429 every process waits as long as Google says, then tries one request at a time until there is an answer. If it happens again within half an hour, the
pace drops by a tenth each time, down to half. After five in a row the run stops, or with `--wait` tries once an hour. No answer is lost.

## Where things are

- [`docs/goals.md`](docs/goals.md): the questions and their pass marks, fixed before the first request
- [`docs/spec.md`](docs/spec.md): how the shop, the conversations and the test work
- [`docs/circumstances.md`](docs/circumstances.md): the 44 facts about people that can make a product a bad buy for them
- [`docs/research.md`](docs/research.md): what the literature and US statistics say, with sources
- [`docs/api-facts.md`](docs/api-facts.md): the API on one page, with sources
- `data/source/`: what the shop is made from; `data/hidden/`: the truth, used only for scoring
- `data/store/`: the shop's own records, the only side that requests and trained models may use
- `gd2/shop/`: the generator, and `view.py`, which turns records into requests
- `gd2/client.py`, `gd2/quota.py`: the only way to Google, and the limiter
- `runs/`: saved answers, once there are any
- [`CLAUDE.md`](CLAUDE.md): rules for coding agents
