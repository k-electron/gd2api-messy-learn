# Facts by rule: how `gd2/shop/said.py` was made

The rules that turn conversations into columns for the GBM (spec, *Conversations as columns*). Their author, an AI, worked in a sealed copy of the project that held the store, the
reading code and the brief ([said-brief.md](said-brief.md)), and neither the list of circumstances, nor the phrase bank, nor the generator, nor the hidden side.

**State: final and frozen on 28 December 2026** (sha256 87a03d82dc57), before the first test order was sent. All figures are published here.

- It looks for 43 facts in the customer's words, with what ends them, whose they are, and which listings they run into or suit; 59 columns, one per fact (runs into it, unknown, suits it) plus pools.
- An agent's verdict on a product counts as evidence of the customer's need.
- Held-out checks, 100 conversations each, read and judged by the author:

| Rules | Tried on | Facts heard | False alarms |
|---|---|---|---|
| first draft | v1 customers kept aside | 56 of 57, but most wording there also occurs in the part the rules were written from | not counted |
| first draft, unchanged | v2, new wording | 19 of about 25 (76%) | 4 of 23 alarms |
| second draft, unchanged | final shop, new wording of customers and agents | 30 of 31 (97%) | 10 of 40 alarms (25%); 6 of 18 alarms about the product were no real conflict |
| final rules | final shop, 100 other conversations | 34 of 34 | 1 of 35 alarms (3%); 0 of 15 about the product |

The last line looks better than it is: the rules had been refined on other customers of the same shop, who often use the same sentences. For wording never seen, the line above it is the fairer figure. The samples are small, and the
author was the only judge.

The rules can't hear wording unlike any they know, irony, a need shown only in a photo, or a fact told as a long story without a key word.

**What bends the clean room, to be known:**

- A check script once printed how often columns are filled on test orders (25% with a clash, against 5% on past orders), and counts that included test customers. It showed no outcomes, and the
  author says that no rule followed from it. We let the work stand.
- In v1 the agents' notes almost spelled out the kinds of facts. They are in the store, so using them was allowed. In v2 they are rare.
- The author is the same kind of AI that wrote the phrases, so its guesses may fit this shop better than a real team's would fit a real one.
- While writing the second draft, a few check scripts loaded the project's own code instead of the sealed copy, and one ran the project's `said.py`. The author reports that no such file was opened and no project
  data loaded. A guard now stops such runs.
