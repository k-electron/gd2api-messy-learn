# Facts by rule: how `gd2/shop/said.py` was made

The rules that turn conversations into columns for the GBM (spec, *Conversations as columns*). Their author, an AI, worked in a sealed copy of the project that held the store, the
reading code and the brief ([said-brief.md](said-brief.md)), and neither the list of circumstances, nor the phrase bank, nor the generator, nor the hidden side.

**State: draft, written on dataset v1.** It will be refined and measured on v2, and then frozen before the first test order is sent.

- It looks for 43 facts in the customer's words, with what ends them, whose they are, and which listings they run into or suit; 138 columns.
- First check on customers kept aside (v1), judged by the author: 56 of 57 facts heard in 100 conversations, but most wording there also occurs in the other two thirds. On wording not seen before, about half at first,
  about 73% after broadening the rules.

**What bends the clean room, to be known:**

- A check script once printed how often columns are filled on test orders (25% with a clash, against 5% on past orders), and counts that included test customers. It showed no outcomes, and the
  author says that no rule followed from it. We let the work stand.
- In v1 the agents' notes almost spelled out the kinds of facts. They are in the store, so using them was allowed. In v2 they are rare.
- The author is the same kind of AI that wrote the phrases, so its guesses may fit this shop better than a real team's would fit a real one.
