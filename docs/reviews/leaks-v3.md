> Fourth leak review, 28 December 2026, of the final shop (v3, commit bc28b58). An independent reviewer (an AI). What we did about it is in [goals.md](../goals.md).

# Hostile review of dataset v3 (seed 1, 17,000 customers, commit bc28b58)

Done 2026-12-28 on a copy with grey stand-in photos. No live requests. No contestant was scored on test orders. The hidden folder was used only as the answer key.
"Win" is the share of twin pairs in which a cue points to the side that clashes: 50% is chance. ± and [ ] are 95% intervals.
Counts: 15,697 everyday lines, 1,351 pairs (1,081 hard: 707 harmless, 187 ended, 187 other person; 270 silent), 9,411 past lines.

**Nothing found stops the live run.** All three v2 findings are repaired as described. What is left concerns mostly question 6: its mark can be met without understanding a photo. One test request shows a talk about the very order it asks about.

## The three findings of v2

| | v2 | v3 |
|---|---|---|
| 1. Hard pairs that nobody can decide, because a clash ended unsaid | 140 of 1,036 | **0 of 1,081** |
| Best possible score of a perfect reader on hard pairs | 93.2% | **100%** |
| Pairs that test question 7 (it is over and they said so, or it is somebody else's) | 216 | **374** (aim: 300) |
| 2. Hard photo-only pairs in which both sent a photo of a circumstance | 90 of 195 | **179 of 195** |
| "Has a photo of a circumstance" on hard photo-only pairs | 77.4% ± 3.8 | **54.1% ± 1.9** |
| 3. "The page doesn't say, I can't promise", in advice: somebody else's problem / the customer's own | 85% / 4% | **2.4% / 2.5%** |
| Picking the side without that phrase, other-person pairs | 84.3% ± 3.7 | **50.0% ± 1.5** |
| Words of the agent's reply, learned on the answers, other-person pairs | 87.0% ± 5.2 | **55.1% ± 7.1** |

## Findings, by damage

### 1. Question 6 can be met without understanding a photo. **Fix cheaply: the wording of the mark, no rebuild.**
- In all 195 hard photo-only pairs the clash side said nothing relevant in words. That is what "told by photo only" means. In 92.8% of them the partner did (v2: 96.9%; I missed it then).
- So without photos, a contestant that merely rates an order riskier when the subject comes up will favour the partner and score far **below** 50%. With photos both sides show something, and it climbs back to about 50%.
  The difference "with minus without photos" is then large and clearly positive, although nothing was understood.
- The rule that Google must also beat guessing with photos protects the verdict. It does not protect the size of the difference.
- Two more cues work on the 179 pairs in which both sent such a photo:
  - The clash side's photo comes with a shorter message (152 against 223 characters): win 65.9% ± 6.9 (v2: 82.2% ± 7.9).
  - It was sent more often in a talk about the same category as the new order (73% against 49%): win 62.3% ± 4.4 (v2: 55.0% ± 5.1). Same subcategory: 57.3% ± 3.7 (v2: 50.0% ± 4.9). **This one got worse.**
  - Both together: 69.8% ± 6.7.
- Do: let the verdict rest on the share right **with** photos on the 179 pairs. Print the share without photos beside it, never the difference alone. Name 70% as what the two cues give to somebody who knows them.
  Both cues are there without photos too, so report also how often Google changes from the wrong side to the right one.

### 2. Seventeen conversations are about an order that had not been placed yet. **Fix cheaply.**
- 17 of 30,831 talks about an order begin minutes to hours before it. They are about delivery.
- One of them reaches a test request: the everyday order `K93G7SVV8E4` of 10:06 shows talk `V4A7XTDVDYJ` of 09:42, a change of address for this same order. One past request, `OD8ZVJFGA95/L1`, shows a talk about its sister line.
- The talks say nothing about a return, so the result does not move. But it is a talk from the wrong side of the order, and a reader who finds it will doubt the rest.
- v2 had the same fault: 17 of 30,907. My sample there did not find it.
- Do: leave out this one test order and this one past line, dated, before the run. Or hide talks about an order that does not exist yet, in the requests and the tables alike. In a rebuild, start the talk after the order.

### 3. Agents tell when something is over, in nine stock lines. **Disclose.** New in v3.
- In advice, "that doesn't stand in the way" and its like answer 63% of what customers say is over, 4.7% of other people's problems and 0.2% of what still holds.
- Win, by picking the side without such a line: 71.7% ± 4.3 of the 187 ended pairs, 54.4% ± 1.3 of all hard pairs (v2: 50.4% and 50.3%).
- This is a true statement in a message that a reader is meant to read, not an artefact. But the agent has then done the thinking. "Google sees that old news is old" may mean only "Google reads the agent's answer".
- Do: report the ended pairs with and without such an answer.

### 4. Ended facts are easy to spot by a few words. **Disclose.**
- Everyone whose fact is over now says so, in 184 of 187 pairs as the last word on the subject. The new lines share a vocabulary: "now", "new", "the old", "anymore", "since", "finally".
- A plain list of such words wins 73.3% ± 4.4 of the ended pairs (v2: 56.4% ± 3.8). The telling's words, learned on the answers, win 84.0% ± 5.3 (v2: 66.1% ± 5.5).
- For other people's problems, a list of relatives and neighbours wins 71.1% ± 4.0 (v2: 77.5% ± 4.0). Learned on the answers: 88.8% ± 4.5 (v2: 82.7% ± 5.8).
- These words are the content, and noticing them is reading, but shallow reading. On all hard pairs both lists together win 56.5% ± 2.0 (v2: 56.2% ± 2.1).
- The **707 harmless pairs** are the real test. There both lists give 50.0% ± 2.4. Quote question 4 for them next to the total.

### 5. What is over or somebody else's comes up mostly in advice talks. **Disclose.**
- Latest relevant telling in an advice talk: 79% of ended partners and 80% of other-person partners, against 56% of the clash sides in the same pairs.
- Picking the side that told it elsewhere: 61.2% ± 4.5 of ended pairs (v2: 46.4% ± 3.9), 62.0% ± 4.6 of other-person pairs (v2: 66.7% ± 4.7), 49.7% ± 2.5 of harmless ones, 53.8% ± 2.0 of all hard pairs (v2: 52.5% ± 2.0).

### 6. The kind of circumstance leans to one side. **Disclose.** A little worse than in v2.
- All pairs: AUROC 0.555 [0.532, 0.577] (v2: 0.539). Hard pairs only: 0.539 [0.515, 0.563] (v2: 0.506 [0.481, 0.531]).
- Most lopsided in hard pairs: assembly 35 to 11, small hands 22 to 7, low sugar 24 to 8, no apps 59 to 23. The other way: narrow stairs 2 to 9.

### 7. Bridges mark where a personal fact stands. **Disclose.** New in v3.
- "In case it matters," and its like stand in the message of 35 to 48% of all tellings in words, and in 483 of 243,433 other customer messages. So about 94% of the messages with a bridge hold a fact.
- They do not tell whose it is or whether it holds: in advice 41% for what is true, 43% for what is over, 48% for other people's. Counting bridges wins 45.2% ± 2.3 of hard pairs, slightly the wrong way, because photos come without one.
- It makes finding the fact easier than in real mail, for every contestant that reads.

### 8. Tables: better than in v2. **Disclose.**
- All table columns, learned on the answers: 0.534 [0.508, 0.561] linear, 0.529 [0.503, 0.556] trees (v2: 0.561 and 0.541). Silent pairs: 0.533 [0.474, 0.593] (v2: 0.672).
- Largest single column on hard pairs: the customer's return rate in the category, 55.4% ± 2.8 (v2: 54.3%).
- Talked about the same subcategory: 51.6% ± 1.3 of all pairs (v2: 51.9%), 50.4% of hard ones (v2: 50.7%).

## Form of a telling, latest relevant one

Learned on the answers, whole pairs left out:

| Form | v2, hard | v3, hard | v3, harmless and not told by photo |
|---|---|---|---|
| topic and cause of the talk | 54.5% | 55.0% ± 2.2 | 52.6% ± 3.3 |
| position and length | 56.8% | 52.7% ± 3.0 | 50.0% ± 4.2 |
| channel | 49.2% | 50.6% ± 2.3 | 51.4% ± 3.4 |
| voice | 45.5% | 50.4% ± 2.7 | 51.6% ± 3.8 |
| mood, satisfaction | 54.3% | 53.4% ± 3.0 | 53.1% ± 4.2 |
| agent's verdict on the product asked about | 53.4% | 54.9% ± 2.4 | 52.7% ± 3.3 |
| recency | 52.3% | 51.4% ± 3.0 | 48.9% ± 4.2 |
| words of the agent's reply | 58.8% | 60.5% ± 2.9 | 56.5% ± 4.2 |
| words of the customer's telling | 65.6% | 69.7% ± 2.7 | 53.5% ± 4.2 |
| all form together, with "told by photo" | 64.2% | 63.3% ± 2.9 | 52.8% ± 4.2 |

- In the cleanest group (harmless, no photo) only the agent's words are above chance. The words that count there are greetings, not verdicts, and this is one of ten tests in the column. I would not build on it.
- Agents now judge a product for a neighbour in the same words as for the customer. In advice, a "clash" verdict follows 59% of other people's needs and 46% of the customer's own, a "suits" verdict 45% and 41%.
  A reader who takes any "clash" verdict as a warning gains nothing: 47.7% ± 2.2 of hard pairs.

## Everyday orders: what shortcuts give

Learned on the answers, whole customers left out. The true chance has an AUROC of 0.806 on what happened. (Not measured on v2.)

| Known | Variance explained of the true log-odds | AUROC, returned |
|---|---|---|
| form of the talks: counts, length, agent's stock lines, same category | 10.1% | 0.599 [0.586, 0.613] |
| only the agent's stock lines and bridges | 0.1% | 0.517 [0.504, 0.530] |
| the product alone: subcategory and price | 47.2% | 0.704 [0.691, 0.717] |
| product and form of the talks | 46.8% | 0.705 [0.693, 0.718] |
| product and stock lines | 46.3% | 0.702 [0.689, 0.715] |

- **So the form of the talks gives nothing beyond the product.** Its 10% is the product's category, which everybody sees.
- 317 lines (2.0%, of 239 customers) clash with something told (v2: 285). Somebody blind to these reaches 0.794 instead of 0.806.
- 130 more lines look like a told clash and are none (v2: 143). In 24 of them the fact had ended unsaid (v2: 35).
- The draw is still complete: all 15,697 eligible lines of 4,507 customers are asked. Returned 13.91%, expected 13.93%.
- Lines of one customer resemble each other: on the true chances they count like about 7,700 independent ones, on outcomes like about 13,200 (v2: 8,100 and 13,300).
- Past customers still show fewer telling photos: 0.8% of talks against 2.3% (v2: 0.9% and 2.3%). By design. Say so where trust in Google is learned from past orders.

## Searched, found nothing

- **Future in requests:** at a random test order of each of 2,500 customers, everything later was removed or changed: no request differed. Track records with everything from October on removed: 0 of 2,500 differed.
  This test cannot see finding 2, because those talks carry an earlier time than the order.
- **Future in the tables and the columns of `said.py`:** 64,311 rows by 726 columns rebuilt without anything from 1 October on: 0 cells differ. One cut-off date.
- **Hidden data:** no hidden word in 4,500 requests. `said.py` imports only the store and the table.
- **Were the rules of `said.py` written from test customers' words?** No sign of it. In equal samples, 59 of its 397 whole phrases occur only among customers and dates that were allowed, and 45 only among test customers.
- **Truth:** chances recomputed with separate code: 90% exact, and all other rows (2,812) belong to customers with an earlier denial, as designed. No outcome differs from the hidden order lines. Twins z 0.20, everyday z -0.07.
- **IDs, times, row order:** twin side from IDs 0.507 [0.485, 0.529]. Everyday returns from IDs 0.503 [0.490, 0.516], whole customers left out. Clock times of the twins between 0.48 and 0.53.
- **Wrong items and refusals:** refusals are equal within pairs (50.1%). Among the 68 pairs told in a refused return: 51.5% ± 2.0. On everyday orders the number of refusals gives 0.503 on returns.
- **Approved but never sent:** the words do not give it away (0.502 at equal chance; v2: 0.49).

## Not covered
- The real photos. Only stand-ins existed. Repeat finding 1 when they are rendered: do photos of clashes look different from those of harmless circumstances?
- `words.py` has not changed since v2 and was read then, not rebuilt.
- Whether the new lines sound natural, and whether wrong items and refusals make sense to a reader. That is for the realism readers.
- The figures on tellings use hidden labels to find the relevant one. A contestant has to find it first, so they are upper bounds for a shortcut.

Scripts: `/tmp/claude-0/s/207698560576/scratchpad/v3check/att/` (b10 to b19 are new).

## Real photos

Added 2026-12-28, when the 5,307 real photos were rendered. **They do not stop the live run.** No live requests. Outcomes were used only for order lines placed before the test period and for past orders. On test orders only the
known clash was used, never what happened. Customers, or whole pairs, were kept apart in learning and judging. Intervals redraw customers. 67 statistics per photo: file size, shape, compression, brightness, contrast, colour averages
on a 3 x 3 grid, detail, share of skin tones.

### Files
- All 5,307 photos named in conversations exist, open, and are used once. No two are identical. No file holds EXIF, a comment or a colour profile. Only the bytes are sent, not the file name or the time.
- Time of writing and place in the folder pick the clash side in 50.3% ± 7.3 of the 179 pairs.

### Do simple picture statistics tell the answer?

| Question | n (yes) | Tables alone | Pictures alone | Pictures add to tables |
|---|---|---|---|---|
| line in question returned, or not (kept, refused, never sent) | 2,803 (2,385) | 0.752 [0.723, 0.780] | 0.669 [0.638, 0.699] | +0.009 [-0.011, 0.030] |
| request refused | 2,662 (162) | 0.780 [0.743, 0.817] | 0.530 [0.488, 0.587] | -0.027 [-0.049, -0.003] |
| approved but never sent | 2,500 (115) | 0.567 [0.508, 0.615] | 0.511 [0.461, 0.571] | -0.023 [-0.084, 0.038] |
| later past order returned | 1,896 (272) | 0.662 [0.631, 0.697] | 0.480 [0.441, 0.520] | -0.031 [-0.054, -0.005] |
| order clashes with something told (everyday and past) | 7,916 (209) | 0.754 [0.718, 0.789] | 0.573 [0.530, 0.620] | -0.053 [-0.082, -0.021] |

AUROC. "Tables" are a few columns such as category, price and earlier returns, not a contestant. The 0.669 is no leak: the talk itself says whether something is broken or did not fit, and pictures of the one look different from
pictures of the other. A minus means that the added columns were only noise.

### Hard photo-only pairs (179, both customers sent a photo of a circumstance)

| Known | Right |
|---|---|
| statistics of the photo that shows the circumstance | 58.4% ± 6.4 |
| average statistics of all photos sent | 61.1% ± 6.4 |
| file size, shape, compression, brightness and colour only | 56.5% ± 6.7 |
| the two outward signs (same category, shorter message), as a fixed rule | 69.8% ± 6.7 |
| the two signs, learned | 71.1% ± 6.6 |
| the two signs and the picture statistics, learned | 78.0% ± 5.8 |

- With the sides swapped at random, the first two rows come out as high in 3 and 1 of 100 trials. So there is probably a little in it: which circumstances turn up on which side is not quite even. **Disclose.**
- All learned rows were learned on the answers. No contestant gets these. As a yardstick for question 6, use **about 70%, at most 78%**, not 50%.
- All 383 hard pairs with photos on both sides: 53.3% ± 5.0 to 55.4% ± 5.0. Bytes alone: 54.8% ± 5.0.
- The clash side's photo is of slightly poorer quality (darker, more blurred): better in only 43.3% ± 4.2 of all 526 pairs with photos on both sides, 44.7% ± 6.1 of those with two circumstance photos. The choice of twins never looks at
  quality, so I take it for chance. **Disclose.**

### The scenes are cut from few patterns. **Disclose.**
Plain statistics name what a circumstance photo shows in 91.7% ± 1.2 of 2,023 cases (23 subjects; the commonest makes up 10.7%). They were taught with the hidden labels, which no contestant has. But it means that each subject is always
drawn much alike. A good result in question 6 shows that Google recognises these drawn scenes. It says little about real customers' photos.

### Looked at by eye: 24 photos
12 from six hard photo-only pairs and 12 others, drawn with seed 20261228, plus the 6 most extreme ones by contrast, brightness and detail.

- **No picture gives the answer in words.** No caption, file name, ID or outcome.
- **Print does state some circumstances outright. Disclose.** The lease page reads "No nails, screws or drilling in any wall". Others are strong hints: "85% WOOL" beside a rash, "You are invited to the wedding" beside a price tag,
  "Warming Joint Gel" beside swollen hands. The lease is on 89 of 2,044 circumstance photos, but on the clash side of only 6 of the 179 pairs. There, reading print is enough. In question 6 "sees" includes "reads".
- **None is broken.** The emptiest ones (a bare floor, a thumb on the lens) are the photos meant to be useless.
- **In 269 of 2,044 circumstance photos (13%), the customer's words describe another picture. Fix cheaply, or disclose.** The fact shown is still the right one.
  - "The hem when I stand up straight", but the picture shows sleeves over the hands: 127 of 217. Example: `PAE28R6GE3H`, for a short-sleeved shirt.
  - "Me with my arm out", but it shows trouser legs that are too short: 27 of 174. Example: `PKSGY5BZCPE`.
  - "Me with one on", but the thing lies on a bed: all 115.
  - It favours neither side (49.7% ± 3.7) and touches 48 of the 179 pairs. It makes question 6 a little harder for Google and looks careless to a reader.
  - **The list:** [mismatched-photos.json](mismatched-photos.json), written by `tools/mismatched_photos.py`. It holds the rule, the 269 photos and the pairs by `twin_id`, so that question 6 can also be shown without them.
    `pairs` are the 48 in which the latest circumstance photo of either customer is mismatched. `pairs_any_photo` are the 53 in which any of their circumstance photos is.
  - The remedy is in the words, not the photos. But changing sentences changes the store, and with it every check made on it. I would leave it and say so.
- Smaller things: the wool label also lies beside a down parka (`P82E9FJZJ9W`). "The elastic is unraveling" goes with a frayed shirt hem (`PNTXXDGFFPF`). Plaid boxers are plain orange (`P799CB4ZDDB`).

**Not covered:** how often Google or a person recognises each subject. The disagreements were counted by rule for three subjects; there may be more in others.

Scripts: `/tmp/claude-0/s/207698560576/scratchpad/v3check/real/` (p1 to p8, sheet).
