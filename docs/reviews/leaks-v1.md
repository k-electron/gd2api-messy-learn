# Leak review of dataset v1 (walltest copy, grey stand-in photos)

Scripts a1..a11 in this folder. No trained contestant was run on test orders; only surface features were compared with the answer key. Intervals are 95%.

## Findings
1. Twins: two store columns separate the sides in two subgroups (a5, a9, a11). Rule "refused>0" + "photos>0" (counts, no reading):
   - first 600 pairs of draw.json 0.642 [0.616,0.667]; all 1,362 pairs 0.575 [0.558,0.592]; pairs neither photo-only nor told-in-denied 0.505 [0.487,0.522] (n=1,060)
   - told in a denied return (165 pairs): "more refusals" 0.945 [0.919,0.972]; any refusal 100% v 16%
   - photo-only (144 pairs): "more photos" 0.865 [0.821,0.908]; any photo 100% v 35%; earlier talk in same subcategory 0.701 [0.650,0.753]
   - cause: picks.py matches sides on order and talk counts only, and puts in-denied/by-photo customers first (EARLY, `rest` sort key)
2. Twins: spotting the subject is enough without judging compatibility (a4b, a5, a9). 556/1,362 partners (41%) said nothing on the subject.
   - a perfect subject-spotter that guesses otherwise scores 0.704 (0.718 in the first 600)
   - on those pairs: personal words 0.638 [0.599,0.676]; word overlap with listing 0.652 [0.618,0.686]; customer characters 0.566 [0.524,0.607]
   - where the partner has a false lead: 0.467, 0.514 (overlap), 0.471, all at or below chance
   - all pairs: personal words 0.536 [0.511,0.562], overlap 0.568 [0.545,0.592], characters 0.510 [0.483,0.536], contacts 0.522 [0.500,0.544]
   - shallow figures fitted on the side labels (which no contestant has): tables 0.596 [0.570,0.622], tables + text counts 0.632 [0.607,0.658]
   - the clash side buys more in the category: subcategory lines 0.546 [0.527,0.564]
3. Everyday: 78 of 3,612 orders (2.2%) clash with something told, 72 with something untold (a8). Truth with only the told-clash term removed has Spearman 0.9866 with p_return.
4. False leads (a5, a9, a10): of 806 partners with a lead, 728 hold a still-true fact with which the product is fine; 78 only an ended fact or someone else's (32 in the first 600).
   - kind of circumstance alone, clash v false lead: AUC 0.732 [0.711,0.753]. hates_assembly 80:1, fragrance_sensitive 40:0, small_hands 35:0; narrow_stairs 0:34
   - within one kind, wording does not separate clash from still-true leads: 0.491
   - ended v current on kinds never seen: 0.873 [0.858,0.888] ("anymore", "used to", "healed"); other person v self 0.696 [0.687,0.706] ("my sister"). Both carry the meaning itself.
5. Region is the last known one, not that at account opening: 591 of 15,577 customers; 10 of 6,336 test requests show a region the customer moves to after as_of (a9). Not in the odds.
6. product_months is drawn from the true odds of all simulated orders up to 2026-08-31, so a past order's own p_return is in its product's record: mean shift 0.0002, max 0.0103 (a8).
7. Twin side with the clash has the lower p_return in 2.2% of pairs, so the ceiling of question 4 is 0.978.
8. Nothing in gd2 reads hidden/draw.json; live.py orders by its own hash. A limited run does not get the EARLY shares that picks.py promises.
9. Open requests: P(never sent | still open after 14 days) = 0.976. 13 of 6,336 test orders have such a case. Known to the shop, not a leak, but the docs say nothing may tell.

## Found nothing
- IDs, file position, time stamps v returned / p_return / clash / side: 0.47-0.53. "everyday returned" from time, linear, 0.452 [0.425,0.479]; past returned from time 0.528 [0.509,0.547] (season is a real cause). Twin v everyday by time 0.550 (dates end on 20 December), by days since last order 0.636.
- Conversation IDs v never sent 0.510, refused 0.492; photo IDs v content 0.502; line position 0.500; agents v side p=0.65.
- Future rewritten and requests rebuilt: 2,500 messy requests (customer side) and 1,624 track records (as_of 2026-10): no difference. No ISO date after as_of in 4,500 requests.
- table.py: future after 2026-10-01 rewritten, 59,281 rows x 507 columns: no cell differs. words.py was read, not tested this way.
- Never sent (2,486 of 43,989 approved): text 0.569 [0.549,0.588], but 0.511 within strata of the true chance (which alone gives 0.688); length, photos, time, agent 0.515; later orders and contacts while open 0.498-0.513; outcome always `approved`.
- p_return: recomputed from traits, catalogue and terms, 91.6% exact; the rest differ only by what earlier denials taught (see a6b). Observed v p over 315,380 lines: overall z 0.97, largest decile z 2.5; twins one decile z 3.1 of 30 bins; source "asked" z 3.0 of 6. Never sent 2,486 v 2,448 expected (z 0.80).

## Not covered
Real photos (pixels, file size, metadata): only stand-ins existed. Whether the clash can be read at all.

Denials (a12, 40,548 unwanted lines before a customer's first denial): observed 1,983 v 1,986.5 expected, z -0.09; each reason |z| < 1.5. All rows where p_return differs from the plain recomputation belong to customers with an earlier denial (0 of 1,165 without).
The repository's phrase bank, talk.py and photo code were being edited while this ran: the text results hold for the walltest copy only.
