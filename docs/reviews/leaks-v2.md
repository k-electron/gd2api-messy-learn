> Third leak review, 28 December 2026, of the rejected shop v2 (commit 7c54a4e). An independent reviewer (an AI). Findings 1 to 3 are being repaired in the rebuild.

# Hostile review of dataset v2 (seed 1, 17,000 customers, commit 7c54a4e)

Done 2026-12-28 on a copy with grey stand-in photos. No live requests. No contestant was scored on test orders. The hidden folder was used only as the answer key.
"Win" is the share of twin pairs in which a cue points to the side that clashes: 50% is chance. ± is a 95% interval.
Counts: 15,626 everyday lines, 1,295 pairs (1,036 hard: 594 harmless, 280 ended, 162 other person; 259 silent), 9,406 past lines.

**Nothing leaks from the hidden folder or the future. But two marks (questions 4 and 7) must be reworded before the first live request, because finding 1 makes them measure the wrong thing.**

## Findings, by damage

### 1. In 140 of the 1,036 hard pairs, nothing in the store tells the sides apart. **Stops the live run until the marks are changed. No rebuild needed.**
- In 280 pairs the partner's circumstance is over. In 226 of these the customer never said so. They said "weak Wi-Fi" in 2022, it ended in 2026, and no message mentions it.
- In 140 pairs the product also clashes with that old fact. (In 139 of them the customer never said it was over; in one, two sources disagree.) Someone who reads everything perfectly sees a clash on both sides. The true chances are 0.36 and 0.09.
- **Question 4:** a perfect reader gets 93.2% on hard pairs, not 100%.
- **Question 7:** rating such an order as risky is right on the evidence. It is not "being fooled by old news". Only 54 ended pairs hold a message that says it is over, plus 162 about other people: 216, not 442, and below the aim of 300.
- The only cue in the 140 is age. The fresher telling is the clash side in 71% (median 733 against 1,256 days).
- The same happens on 143 everyday lines, but there it is part of life: 428 lines look like a told clash, 285 are one. In 35 of the 143 the fact had silently ended.
- Do: mark these rows in `truth.jsonl` (told, not taken back, product clashes with it). Judge question 4 without the 140 pairs and report it with them. Limit "ended" in question 7 to customers who said so.
  Say that this leaves 216 pairs. Date the change.

### 2. Photo pairs can be won by noticing that a photo shows a home and not a faulty parcel. **Fix cheaply: change how question 6 is read.**
- The number of photos is matched (win 51.0% ± 1.2). What they show is not. Hidden scene labels say that every clash side has a photo of a circumstance, and only 46% of the hard partners and 24% of the silent ones.
- "Has a photo of a circumstance, whichever" wins 77.4% ± 3.8 on the 195 hard photo-only pairs and 89.4% ± 4.2 on the 127 silent ones.
- Over all hard pairs this cue wins 56.0% ± 1.3.
- So a gain from photos shows that Google noticed the subject of the picture, not that it understood the clash.
- Do: report question 6 also on the roughly 90 hard photo-only pairs in which both sides have such a photo. Next to the rest, print 77%, not 50%, as what noticing gives.

### 3. Agents answer other people's problems with a stock phrase. **Disclose; fix if the talks are ever rebuilt.**
- When a customer asking for advice mentions somebody else's problem, the agent says "the page doesn't say, I can't promise it" in 85% of cases. For the customer's own circumstance it is 4%, for ended ones 3%.
- In the 162 other-person pairs, picking the side without that phrase wins 84.3% ± 3.7. The words of the agent's reply alone, learned on the answers, win 87.0% ± 5.2.
- In the harmless pairs the phrase gives 50.9% ± 1.1, in the ended pairs 50.0% ± 1.2. So it is worth about 5 points over all hard pairs, and only to someone who knows the phrase. No contestant is shown the answers.
- The phrase is also untrue: in all 122 cases among the twins the page does say something about the circumstance.
- Do: report question 4 by type of partner, and do not rest a claim on the other-person pairs alone. In a rebuild, let agents answer such remarks as they answer others.

### 4. The kind of circumstance still leans to one side. **Disclose** (known).
- Kind alone: AUROC 0.539 [0.515, 0.562]. Worst: fragrance 14 to 1, assembly 68 to 7, small hands 34 to 6, low sugar 32 to 8.
- The customers' whole text, learned on the answers: 57.8% ± 2.7 of all pairs, 56.1% ± 3.0 of hard ones. This is mostly the kind, whose family it is, and photos.

### 5. Tables still tell a little. **Disclose** (known).
- All table columns, learned on the answers: 0.561 [0.534, 0.588] linear, 0.541 [0.513, 0.568] trees. On hard pairs single columns are near chance; the largest is the customer's return rate in the category, 54.3% ± 2.8.
- Silent pairs are much easier: 0.672 [0.615, 0.729] from tables, and "has an advice talk" wins 63.1% ± 4.6. They were rightly taken out of question 4. Never quote the figure for all pairs without the one for hard pairs.
- Conversation about the same subcategory: 51.9% ± 1.4 of all pairs, 50.7% on hard ones.

### 6. The form of a telling is nearly even otherwise. **Disclose in a line.**
Learned on the answers, whole pairs left out, for the latest relevant telling:

| Form | All hard pairs | Without photo-told pairs and the 140 of finding 1 |
|---|---|---|
| topic and cause of the conversation | 54.5% ± 2.3 | 53.2% ± 2.8 |
| position and length | 56.8% ± 3.0 | 52.4% ± 3.7 |
| channel | 49.2% ± 2.4 | 48.6% ± 2.9 |
| voice | 45.5% ± 2.8 | 45.9% ± 3.3 |
| mood, satisfaction | 54.3% ± 3.0 | 54.1% ± 3.7 |
| agent's verdict on the product asked about | 53.4% ± 2.4 | 55.3% ± 2.9 |
| recency | 52.3% ± 3.0 | 49.9% ± 3.7 |
| words of the agent's reply | 58.8% ± 3.0 | 55.7% ± 3.6 |
| all form together, with "told by photo" | 64.2% ± 2.9 | 55.6% ± 3.6 |

In harmless pairs without photos, the cleanest test of understanding, all form together gives 53.2% ± 4.5, the customer's words 52.4% ± 4.6 and the agent's words 47.7% ± 4.5.

### 7. Everyday lines are a plain draw of what is left, not of the whole shop. **Disclose.**
- All 15,626 eligible lines of the 4,516 everyday customers are asked; none is missing. Their chances and outcomes equal the hidden order lines in every row. Returned 13.80%, expected 13.85%.
- Customers are split at random, with one exception: past customers who told a circumstance only by photo are moved to the twins. Photos that tell something appear in 0.9% of past conversations and 2.3% of everyday ones. Trust in Google learned on past orders is therefore learned with fewer such photos.
- Lines of one customer resemble each other: on the true chances the 15,626 count like about 8,100 independent ones, on outcomes like about 13,300. 54% share an order with another test line. The 285 told clashes come from 227 customers. Redrawing whole customers is necessary.

## Searched, found nothing

- **Future in requests:** for 2,500 orders, at a random test order of each customer, all later orders (and other lines of the same order), messages, cases and refunds were removed or changed: no request differed outside the product's track record. The track records were tested apart, with everything from October on removed: 0 of 2,500 differed.
- **Future in the tables and in the columns of `said.py`:** everything from 1 October removed, 64,156 earlier rows by 805 columns rebuilt: 0 cells differ. The word columns of `words.py` were read, not rebuilt: they use only messages before the order. One cut-off date was tested.
- **Hidden words in requests:** none in 4,500 requests, nor the ID of the order being asked about. `said.py` and `words.py` import nothing from the source or hidden folders. `words.py` itself says that its author had seen the list of circumstances.
- **Truth:** the return chances were recomputed with separate code: 90% exact, and every other row (2,772) belongs to a customer with an earlier denial, as designed. Twin outcomes and everyday outcomes match the chances.
- **IDs, clock times, row order:** twin side from IDs 0.497 [0.474, 0.519], from the time of day 0.48 to 0.51. Everyday returns from IDs 0.509 [0.496, 0.523] with whole customers left out. The order of asking uses hashes only.
- **Two photo conditions:** both sides of a pair have them equally often (42%).
- **Approved but never sent:** the conversation does not give it away (text 0.49 at equal chance).

## Not covered
- The real photos. Only stand-ins existed, so a difference in how clash photos and others are drawn would not have been seen. Repeat the photo test when rendering is done.
- `words.py` columns were not rebuilt without the future. Whether Google's model finds cues of its own cannot be tested without asking it.
- Findings 2, 3 and 6 use hidden labels to find the relevant telling. A contestant has to find it first, so these are upper bounds for a shortcut.

Scripts: `/tmp/claude-0/s/207698560576/scratchpad/v2/att/` (b1 to b9, a2b2, a6c, a7b). Out of date in `tools/attacks`: a6b has old denial constants, and reports 3,895 false mismatches; a2b tests only one test order per customer; a7 leaves out `said.py`. Use a6c, a2b2 and a7b.
