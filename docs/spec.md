# Spec: the messy shop

The contract between the parts. Code and this file change in the same commit. Numbers marked *(aim)* are targets for the build.

## The question

A shop wants to know which new orders will come back. Four contestants rate the same orders:

| Contestant | Sees tables | Sees conversations and photos | Trained on this shop |
|---|---|---|---|
| Regression | yes | no | yes |
| GBM | yes | **as columns** made from the text, no photos | yes |
| Google (`gemini-decision-2`) | yes | **yes** | no |
| GBM + Google | yes | through Google | yes |

The difference to `gd2api-learn`: most of what matters about a customer was said to a service agent, not stored in a column.

**What this can show:** whether Google finds and uses what is in messy conversations, and how much that is worth beside a trained model.
**What it cannot show:** how much real conversations are worth. We decide how much truth they hold, so that number is ours.

Two references keep it fair. Neither is a contestant:

- `gbm_tables`: the GBM without the columns made from conversations. It shows what those columns are worth.
- `gbm_facts`: the GBM, plus the hidden fact "this order clashes with something the customer has told the shop". It is the most that a perfect text pipeline could bring.

### Conversations as columns

The GBM gets a good-faith attempt to turn past conversations into columns, as a competent team without a language model would:

1. **Counts:** contacts, channels, topics, outcomes, refusals, requests that lapsed, photos sent.
2. **The words:** TF-IDF, reduced; how well earlier text matches the new listing; terms that went with more returns than the tables explain, per product group and listing fact.
3. **Facts by rule** (`gd2/shop/said.py`): what a customer says about themselves or their home, when they said it, whether it still holds, whose problem it is, and whether the new
   product's listing runs into it.

Rules for the third part:

- **Clean room.** Its author sees only the store, and only conversations from before the test period. Not the list of circumstances, the phrase bank, the generator, the hidden side, or
  anything that describes them. Otherwise the GBM would be handed the answer key.
- It is judged and improved on past orders only, and frozen before the first live test request.
- Code, not a model's reading, applies the rules to every conversation. Photos are left out, except for their number: reading pictures is what this shop's tables cannot do.
- The regression stays on tables alone, as the simple baseline.
- **To be said openly:** the author of the rules is an AI of the same kind that wrote the phrases, so its guesses may fit this shop better than a real team's would fit a real one.

## The wall

| Side | Directory | Holds |
|---|---|---|
| Source | `data/source/` | catalogue, population cells, service agents, circumstances, phrase bank |
| Hidden | `data/hidden/` | people, life events, moods, dialogue acts, photo scenes, true odds, outcomes |
| Store | `data/store/` | the shop's own records, conversations and photos. **The only side requests and models may be built from** |

1. `view.py` reads `store/` only and works with the other two deleted.
2. Nothing after an order's `as_of` appears: no later return, message, refund, or product figure.
3. IDs, file names and photo metadata give nothing away. Unknown fields are an error.
4. Labels are true by construction, never a model's opinion.
5. The same source and seed give identical files.

## Markov chains

`markov.py` holds one `Chain` class used by all. A chain is a table of states and transition weights; a row can depend on covariates
(age, channel, temperament, mood). Where a memoryless wait would be wrong, a state carries a drawn duration (semi-Markov).

| # | Chain | Step | States | Depends on |
|---|---|---|---|---|
| 1 | **Life** (five chains side by side) | month | work, partnership, home, family, health | age, sex, income, and each other |
| 2 | **Relationship** with the shop | month, plus a kick from each event | `trying regular loyal wary annoyed lapsed gone` | what just happened: kept, returned, refused, agent's handling |
| 3 | **Shopping** | order line | product subcategory -> next subcategory | interests, season, life state |
| 4 | **Case** | event | `opened info_asked photo_asked approved refused escalated replaced refunded closed` | policy, agent, evidence |
| 5 | **Channel** | contact | `email chat phone` | age, urgency, last channel and how it went |
| 6 | **Mood** (hidden) | message | `calm confused annoyed angry relieved` | temperament, last act of the agent |
| 7 | **Dialogue** | message | speech acts, below | who speaks, channel, mood, agent's style, case state. First each side gets a goal and an agenda; the chain then chooses only among acts that these allow |

`python -m gd2.shop.chains` estimates every matrix back from the generated data and compares it with the intended one.

**Speech acts.** Customer: `greet state_problem give_detail give_circumstance send_photo answer ack ask_policy push_back accept decline thank
vent goodbye`. Agent: `greet empathise ask_detail ask_photo ask_order explain_policy offer_refund offer_exchange offer_credit advise refuse
hold escalate confirm close`.

## People

17,000 customers, about 330,000 order lines *(first planned: 12,000 and 250,000; the power analysis asked for more everyday orders, see [calibration.md](calibration.md))*. Age, sex, household, income, region, home, education, disability and language are drawn together from US Census
microdata (ACS PUMS), so that they hang together as they do in the country. Temperament, interests and shopping traits follow the old
experiment's ranges, are drawn per person, and are kept nearly independent of demography: people differ within a group.

- The life chains run from January 2021 to December 2026. The backstory is written from what they produced.
- 60 service agents, each written as a person: background, time in the job, patience, strictness, typing habits, how well they listen.

## Circumstances: what the tables do not hold

A circumstance is a lasting fact about a person that makes some products a bad buy *for them*: wide feet, an induction hob, a third-floor
walk-up, a wool allergy, a mother with arthritis for whom they buy, ordering two sizes to compare. `source/circumstances.jsonl`:

```json
{"id": "induction_hob", "meaning": "...", "group": "home", "rate": 0.08, "needs": {"...": "who can have it"},
 "clash": {"...": "rule over what a listing shows"}, "safe": {"...": "rule: same kind of product, but fine"}, "effect": 2.2,
 "known_after": "...", "ends": {"event": "moved_home", "chance": 0.7}, "photo": "hob_symbol", "reason_codes": {"changed_mind": 0.5},
 "topics": ["..."], "basis": "judged; set above the real US share"}
```

- `clash` may only use what the **listing** shows, so that a careful reader of conversation and listing can tell.
- `unclear` names products where sensible readers could disagree. They cause no clash, are used in no twin pair for a person to whom the fact applies, and are left out where
  the scoring judges whether Google noticed a clash.
- `effect` is added to the log-odds of a return. Range 1.0 to 2.4, set before any live request and not changed afterwards.
- Circumstances **end** (they move, the arm heals, the child grows). A later conversation can say so. An old complaint is then a false lead.
- People who know a circumstance avoid clashing products, but not always.
- About three in ten circumstances ever come up in a conversation (31% in dataset v1). The rest stay unknown to everybody.

## Conversations

Every return opens a case, but only some lead to a conversation *(aim: 40%; no public figure exists, research.md)*; the others use the self-service form and leave one reason code.
There are also conversations without a return: advice, delivery, exchange, and **denied returns**.

- **Channels:** email threads (subject, quoted text, signature), chats (short lines, typos, timestamps), phone calls (automatic
  transcript with speech recognition slips, fillers, `[inaudible]`).
- **Detail** varies from "wrong size" to a page of life story. It depends on the person, not on whether the information matters.
- **Who says what** comes from chain 7. **How it is said** comes from the phrase bank, the person's voice and the agent's habits.
- **Denied returns.** A customer wants to send something back and the agent says no, by policy: outside the 30 days (`window`), worn or used (`worn`),
  opened personal care (`hygiene`), opened food (`opened_food`), clearance sold as final (`final_sale`), damage the customer caused (`customer_damage`), a part
  that is gone (`incomplete`; packaging never matters, any sturdy box will do). *(aim: 4-6% of all attempts to return, see Calibration.)* Some customers accept it, some argue, some
  wait for a supervisor's answer, depending on both people. A no stays a no: no agent offers credit, money or an exception after it, and nobody asks about another product then. **The tables then count the item as kept**, with no more than "refused" beside it, while the conversation says that the customer
  was unhappy with it and why. What they say about themselves is as true as in any other conversation, and a circumstance learned this way raises the odds of the next
  clash just the same. A denial also moves the relationship, and it teaches some customers to ask sooner or to stop asking.
- **Approved, never sent.** The shop says yes, and the item never comes: the customer forgets, finds the parcel too much trouble, gets used to the thing or gives it away.
  30 days after the approval the request lapses and the order goes back to closed, kept. It counts as **not returned**, although the conversation says that the customer wanted to
  be rid of it and why. *(aim: 4-8% of approved requests; our judgement, no published rate found.)* It happens through the form as well as after a conversation.
  - **Nothing may hint at it early.** Whether somebody sends the item is drawn apart from the conversation, and the conversation is written without knowing it. An approved request looks
    the same in every table until the item arrives or the request lapses: open. So a conversation that ends in a yes has the outcome `approved`, never `refunded`, and an agent
    promises the refund, credit or replacement for when the item arrives, never as already done.
  - The chance depends only on what is fixed when the order is placed: the person's patience and habits, the price, the size of the parcel, the reason. So `p_return` stays exact.
- Red herrings are common: weather, a holiday, a neighbour's dog. Many conversations hold nothing useful.
- The reason code in the table is what the agent or the form ticked. It is coarse and sometimes wrong.

- **One story, one verdict.** What happened (when it was noticed, how, used or not, sizes, opened, photo, when it was sent back, what the customer wants) is drawn before anybody speaks, and every line has to agree with
  it. The agent learns the deciding fact before the verdict, gives the verdict once and asks nothing after it. What the customer asks is answered or put off before the goodbye.
  A line that names a length of time ("it started acting up after about a week") is only said by somebody who has had the item that long (`time_needed` in `phrases.py`).
- **The words close the request.** An approval needs a request in words before it, or the agent asks ("Do you want to send it back?"). An exchange names the new size, and no refund is spoken of. A no because of the
  30 days says how many days it has been or the date of the delivery. A complaint is one complaint: every later description belongs to it.
- **Days.** What counts for the 30 days is **the day of the customer's first message**. Whoever wrote in time is never refused because the shop took its time; if day 30 has gone by meanwhile, the agent says so and names
  that date. How many days somebody has had the item is counted on the day a message is written, so it grows in a slow email talk. There is no longer return period around the holidays, and nobody speaks of one.
- **One state.** Whether it was opened, used, complete, what is wrong with it (`off`) and where it does not fit (`fit`: too short, too tight, all of it) is one stored fact per talk. A line that says otherwise is barred.
  A complaint fits what the thing is made of: nothing liquid crumbles, nothing without a plug hums.
  It also fits the photo sent with it (`drawn` in `phrases.py`, `TELLS_OF` in `talk.py`): `size_off` is always drawn too small and `wrong_item` as another thing altogether, so nobody who sends such a picture speaks of a bigger item or of
  another shade, and a product without fitting words never gets such a photo.
- **A complaint is answered, also in a no.** Somebody who sends back something faulty, wrongly described, late or now cheaper, and is refused for another reason, hears what becomes of that complaint (maker's warranty, the page is
  reported, no price matching, the clock starts at delivery). Whoever writes about a lower price also hears in a yes that no difference is paid.
  What clashes with a customer **is stated on the page by construction**, and an item that runs small or large does not count as wrongly described (our decision). So in a denied return for another reason than a fault or a
  wrong listing, nobody holds the page or the size chart against us (`OUR_PAGE` in `talk.py`): a claim that is true has the topic `not_as_described`, which is never refused for wear.
- **A wrong item is not a broken one.** Once another item came (by the picture or the words), nobody calls it broken, faulty or damaged (`FAULTY`), and the agent says that it is not what was ordered and that it goes down as a wrong item.
  That is only in the words: the table has no such reason code. A complaint that began as something broken does not turn into a wrong item.
- **Who had it.** The giver of a present that is refused as worn or used did not wear it: "it's been used once or twice, but not by me".
- **A supervisor takes a while.** On the phone and in a chat, the answer from above comes at least a minute after the agent has asked for it.
- **A listing is quoted in its own words**: an attribute by its value, never by its field name (`pack_size`), and not twice in one talk if another question can be asked.
- **What the customer asks.** Nothing that the agent has just said (`SAID` in `talk.py`): no question about the label after "you'll get a label". A wish for the driver gets an answer, whatever it is worth.
- **What the agent asks.** Nothing that is known already. A photo is asked for by mail or chat only, for faults and wrong listings from $75 up; a customer who has a photo sends it unasked. If a parcel is not there though the
  tracking says so, the neighbors are always asked about first.
- **What an agent makes of a need.** Asked for advice, the agent holds what the customer tells against the page of **the product asked about**, right after the answer: it clashes, it suits, or the page does not settle it.
  The verdict comes from the same rules as the shop's truth (`goods.py`), and the agent quotes the entry of the listing that decides, if a single one does (`verdict` in `suggest.py`). It says nothing about later orders.
  If the page is silent, the agent says what it is silent about ("doesn't say whether it runs without an app"). **Somebody else's need is held against the page in the same way and in the same words**, so the reply depends on the
  listing and not on whose need it is. (In dataset v2, "the page doesn't say" came up for 85% of other people's needs and 4% of the customers' own.) What is over does not stand in the way; who changed from one kind of phone to the
  other is advised for the new one. The habit of sending back what was not kept, and of wearing something once, is answered with the return policy, a partner's veto with the price.
  A quote has to speak of what was asked ("Does it go in the dishwasher?"); otherwise the agent says that the page does not tell.
- **A fact fits the product.** What somebody tells as the reason, or as part of the matter, is one of the circumstances that the rules know for this product (or, for a parcel, has to do with the home). If no line fits, it stays unsaid.
  Once a return is approved, nobody adds such a fact. **Against a no** they do: in a denied talk, a fact that clashes with the item is told whatever the return is about, at the start or after the refusal. The outcome does not change.
- **A photo has a subject**, and the customer mostly names it ("here's a photo of my stove"), but not what follows from it. Nobody sends a photo of something never opened, apart from sealed goods.
- **How a circumstance comes up.** As the reason for the return where it is the cause; otherwise as part of the matter at hand (mostly while asking for advice), with a question about another kind of product, or as the
  answer to "anything for your notes?". The last two are rare (`KEEP` in `talk.py`), as they are in real life. So **what a customer could tell may stay unsaid**, except the reason of a clash; `told` in the hidden
  records holds only what was said. Red herrings and near misses take the same ways in about the same proportions, so the way says nothing. In an advice talk without a fact of one's own, the product may fit a circumstance that
  the customer does not have (`Brief.remark`); it may then come up as somebody else's, a near miss.
- **What is over is said like what holds**: as part of the matter ("we moved, so I have a yard now"), in the same places, by the same voices, with the same reactions, and only by somebody who had told the earlier fact. The line says on
  its own what no longer holds and what holds now. Half of all remarks about oneself get a few words to lead in ("in case it matters,"), drawn from the same phrases with the same odds for facts that count, facts that are over,
  other people's and small talk.
- **A question about another product** is drawn from the circumstance alone, never from the customer's later orders. The answer (`suggest.py`) names one product on sale that day, with price and, where one bears on the question,
  an entry of its listing. It knows the words of the question, the listings and the date, nothing else. Without a fitting product the question is not asked.

`store/conversations.jsonl`: `conversation_id, customer_id, agent_id, channel, topic_code, started_at, ended_at, order_id, line_id, sku, outcome,
messages[{at, from, text, photos[]}]`.

**The shop's return policy** *(our decision, as authors of the shop; one table for every kind of talk)*. The first row that applies decides.

| Situation | Answer | Outcome |
|---|---|---|
| First written about more than 30 days after delivery, whatever the reason, in every season | no (`window`) | `refused` |
| Broken by the customer (`customer_damage`); a part that came with it is gone (`incomplete`; never for something faulty, not as described or late, and never because of the packaging) | no | `refused` |
| Faulty, not as described, arrived too late | yes, used or not, also food and personal care | `approved` |
| Food or personal care, underwear and swimwear, opened or worn, and nothing is wrong with it | no (`opened_food`, `hygiene`) | `refused` |
| The same, unopened, for any reason (a second one, too late for the occasion, changed my mind) | yes | `approved` |
| Anything else that has been worn or used | no (`worn`) | `refused` |
| Anything else unused, or only tried on or unpacked | yes, for any reason | `approved` |
| Clearance sold as final (`final_sale`) | no | `refused`; the words exist, but it does not happen in this shop, because no table has a place to show it |
| The price fell after buying | no difference is paid and no price is matched; if the item is unused and in time it can go back like any other | `approved` |
| Refund awaited, the parcel is checked in | the money is sent now | `refunded` |
| Refund awaited, the parcel is not checked in yet | pending: a trace or a colleague follows, no money is promised | `escalated` |
| Refund too small | the missing part is sent if we were wrong; a shipping charge the customer chose stays | `refunded`, `refused` or `escalated` |
| Refund came as store credit though nobody asked for it | always our mistake, changed to money | `refunded` |

Free shipping back in every case. The refund goes to the card used, 5 to 7 days after the check-in. A complaint about a refund is no attempt to return: it never counts among the denied.

## Photos

Simulated, never of real people or brands. Each is rendered from a hidden scene: the product (its own shape, colour, size), what is wrong
or what surrounds it, and an amateur's camera. A photo can

1. repeat what the text says (the cracked base),
2. be the **only** place that shows a circumstance ("see picture"),
3. contradict the text (called broken, looks fine),
4. show nothing useful (blurred, a parcel).

## True odds

Logistic, all weights in one table (`RETURN_ODDS`): base rate of the category, the person's habit, defect rate, how far the listing
oversells, size misfit, price against means, gift, impulse, **clash with a circumstance**, **state of the relationship**. The outcome is one draw.
`p_return` is the chance of a **completed** return: the customer wants to send it back, asks in time, the shop accepts, and the item is really sent. What the policy excludes, and the listing says so (final sale,
opened food, personal care), comes back less often.

## Calibration: the shop has to behave like a real general store

Rates are **measured from what the personas do**, never set directly. The bands, with sources in [research.md](research.md):

| Measured in the finished store | Band | Basis |
|---|---|---|
| Completed returns, share of order lines | 13-17% | published figures for general merchandise and marketplaces run from 10 to 20%; judged |
| Completed returns, share of sales value | 16-20% | 19.3% of online sales, NRF 2025 (sourced); dearer goods come back more |
| Attempts to return, share of order lines | 14.5-19% | completed, denied and never sent |
| Denied, share of attempts | 4-6% | worked out from surveys: 30-36% of people had one denied in a year, at about 7 returns each. The estimates run from 2 to 6% |
| Approved but never sent, share of approved | 4-8% | judged. Return services let requests lapse (28 days at Loop), but no published rate was found |
| Why denied | window about 35%; goods that cannot go back about 30%; condition about 35% | Blue Yonder 2025 for the first two (31% and 26%); the rest judged |
| By category | the bands in research.md, "Returns, contacts, photos" | mixed |
| Reasons for returns | the same table | mixed |
| Heaviest 10% of returners | 20-30% of all returns | near a UK figure |

**If a number is out of its band, the personas change, subtly, and not the outcome.** No correction factor on the odds, no quota, no draw that is repeated until it fits.
What may move, a little at a time: the spread of temperament (how readily someone sends things back, how often they order two to compare, how impulsive or indecisive they are), how
carefully people who know a circumstance shop, how soon they get round to a return, how they treat goods before, how strict the service agents are. Each change stays plausible for the
person, keeps people different within a group, and is written down in [calibration.md](calibration.md) with the measurement before and after. Tuning uses trial populations with other
random seeds; the final one is built once, measured, and reported as it is. Nobody looks at how well any contestant predicts while tuning.

## The test

**The data decide how long the run is.** The sizes below are floors. Before the first live request, a power analysis on the finished store
sets the real ones: enough orders that a difference of 0.01 in ranking score between two contestants would be found 4 times in 5, on
everyday orders and with customers redrawn, and enough past orders that the combination's weights are stable. The free tier only sets the
pace; the run takes as many days as that needs.

| Set | Orders | How drawn | Used for |
|---|---|---|---|
| **Everyday** | about 15,500 (floor 3,000) | a plain draw from the order lines bought after at least one earlier conversation, by customers set aside at random for this; a customer can have several, each asked about on its own day | the main result |
| **Twins** | 1,500 pairs (floor 600) | the same product, price and date for two customers, both with earlier conversations. For one it clashes with something they told the shop; for the other it does not. In at least 60% of the pairs, the **hard** ones, the other customer also told the shop something that sounds relevant to the product but does no harm: it is over, it is somebody else's, or this product is fine with it. The sides are matched on earlier orders, conversations, photos and refusals, and no single count or kind of circumstance may tell them apart (checked in `tools/attacks/`) | can it read? |
| **Past** | about 8,250 (floor 6,000) | at random from settled orders of the 12 months before the test period, other customers than the test's, at most four each | GBM + Google learns how far to trust Google |

Customers are dealt to the three sets by lot: 57% everyday, 16.5% twins, 26.5% past. The everyday lines are drawn first. Twins also get the everyday customers who bought nothing in the test
period after a conversation. Of the customers dealt to Past, the few who told the shop something by a photo alone (about 1 in 80) go to the twins, because question 6 needs them. Everyday gives none up.

Test period: September to December 2026. The models learn from nothing that happened after its first test order. A customer's records stop at their last test order; for each earlier one, only what the shop knew at its
`as_of` is shown. Intervals redraw customers, not orders, because orders of one customer are alike. Twins have one order per customer.

## What Google is asked

| Condition | Tables | Conversations | Photos | Orders |
|---|---|---|---|---|
| `tables` | yes | | | all test orders |
| `messy` = **Google** | yes | yes | yes | all test orders, and Past |
| `no_photos` | yes | yes | "[photo attached]" | test orders with a photo in view |

Each earlier conversation is a tagged block: conversation ID, date, channel, order ID, product ID and title, outcome, then the messages in
order, with photos where they were sent. **All** earlier conversations and all order lines of the customer are sent. Nothing is left out to
save tokens; only a request above 45,000 tokens drops its oldest order lines, never a conversation, and says how many. The same lines are then
left out in every condition of that order. Photos go at
`resolution: "medium"` (up to 560 tokens each). The run saves every answer and can be continued at any time.

Questions: `returned` (yes/no), `return_risk` (score), `clash` (yes/no: has the customer told the shop something that makes this product a
bad fit?).

## Store records

JSONL in `store/`, gzipped where large, exactly these fields:

- **products** (`products.jsonl`): the catalogue's store record, with `details[]`, and `predecessor_sku` and `discontinued_on` where there is one. `price` is the
  constant list price; what was paid stands in the order.
- **product_months**: `sku, month, units_sold, units_returned, reasons{}, returned_by_month{}`, as in the old experiment: all other customers of the shop.
- **customers**: `customer_id, account_opened, region, marketing_opt_in`, all as given when the account was opened. No name, age, sex or address.
- **orders**: `order_id, customer_id, ordered_at, gift_option, ship_to` (`home|other`), `lines[{line_id, sku, size, qty, unit_price, discount_pct}]`.
- **returns**: `order_id, line_id, opened_at, returned_at, reason, via` (`form|email|chat|phone`), `outcome` (`refunded|replaced|store_credit|refused|not_sent`), `closed_at`.
  `not_sent` has `returned_at` null and `closed_at` 30 days after the approval; before that moment the case is open like any other. `closed_at` is null for all other outcomes.
  Refused cases have `returned_at` null and do not count as returned; a refusal is known from the end of its conversation, or from `opened_at` for a form.
- **conversations**: `conversation_id, customer_id, agent_id, channel, topic_code` (`return|advice|delivery|exchange`), `started_at, ended_at, order_id, line_id, sku,
  outcome, messages[{at, from, text, photos[]}]`. `order_id` and `line_id` are null for advice before buying.
- **agents**: `agent_id, first_name, team`.
- **photos/**`<photo_id>.jpg`.
- **checkouts**: `checkout_id, customer_id, as_of, gift_option, ship_to, line{sku, size, qty, unit_price, discount_pct}`: the test orders.
- **past**: `order_id, line_id`: the settled lines that Google rates too.

`hidden/truth.jsonl`, one line per test and past order: `id` (the checkout's, or `order_id/line_id`), `set` (`everyday|twin|past`), `person_id, p_return, returned, cause, clash[]` (kinds),
`told[]` (kinds the customer had told by then), `told_how` (`text|photo|both|null`), `shown_photo` (this customer had sent a photo of any circumstance of theirs by then; look at both rows of a pair), `told_in_denied` (a circumstance was told in a denied return), `told_in_unsent` (the same for an approved one that was never sent), `ended[]`, `ended_unsaid[]`, `near_miss[]`, `unclear[]`, `relationship, twin_id, partner, weight, terms{}`.
  `partner` stands on both rows of a pair and describes the customer without the clash: `harmless` (told something on the subject that is still true and does no harm), otherwise `ended` (told, over by now, and they said so),
  otherwise `other_person`, otherwise `silent`. Null for everyday and past orders. The first three are the hard pairs.
  `unclear` lists the kinds that the customer had told, that are still true, and for which sensible readers would disagree whether this product is a bad buy. They do not change the odds.
  Two more sorts count as unclear since 28 December 2026. *(a)* The customer has said that something is over, and that itself speaks against the product: a case for the iPhone they no
  longer have, food for the cat that died, a lawn mower for someone with a new balcony or yard (`AFTER` in `gd2/shop/wants.py`). *(b)* The kind is still true, but they have since said that
  another fact about the same home, or the same dog, is over (`SAME_ROOF`), and have not come back to it: a reader may think it went with the move.
  `unclear` is always empty for twins, because no pair may rest on such a kind.
  `ended` lists the kinds that bear on the product, that the customer had told, and that are over. `ended_unsaid` is the part of it of which they had not said that it is over. No reader of
  the store can know those. They stay in everyday and past orders, where not knowing is part of life, but no pair of twins may have one, on either side.

The trained models get everything tabular, contacts included: number of conversations, channel, topic code, outcome, reason codes, refusals,
days since the last contact, message and photo counts. Only words and pictures are Google's alone.

## Phrase bank

`source/bank/*.jsonl`, one line per phrase. The engine in `talk.py` picks lines by act, topic, voice and detail, joins lead-in, core and
tail, fills the slots, and then roughens the text (typos, speech recognition, signatures).

```json
{"who": "customer", "act": "give_circumstance", "topic": "induction_hob", "part": "core", "detail": 2, "voices": null, "channels": null,
 "moods": null, "text": "we switched to an induction cooktop in the spring and half my old pans just sit there"}
```

- `part`: `core` (says it), `lead` (a clause to put before a core: "should have said this first:"), `tail` (after it), `whole` (a full message part).
- `detail`: 1 terse, 2 normal, 3 long and personal. `voices`, `channels`, `moods`: lists, or null for all.
- `voices` holds customer voices (`plain terse chatty formal blunt anxious warm second_language`) or, for agents, styles (`warm brisk
  scripted expert weary formal`).

Topics. The engine goes from the specific to the general. If no fitting line is left, the talk starts afresh with other luck, then with lines
that may be said twice, and at last without what the customer would have told, so that a build never stops; each case is logged. In 40,000 test talks this never happened:

- a circumstance ID: `<id>`, `<id>/ended`, `<id>/photo`, `<id>/photo/subject` (what the picture shows, in words), and `<id>/noun`, the agent's short name for it (fills `{told}`);
- a return cause (`misfit_small misfit_large defect not_as_described clash regret price late gift spare`) or another topic (`refund_dispute
  advice delivery exchange`), also with a subcategory (`defect/Cookware`); `red_herring`; `any`;
- `to/<act>` and `to/ask_detail/<question>`: the customer's reply; `to/ask_policy/<question>`: the agent's answer;
- `policy/<rule>`: naming or applying one rule. `denied/...`: denied returns, with `denied/<reason>` for the question about the deciding fact,
  its answers and the objections, and `again plead manager repeat advice` for what follows the no;
- `case/<topic>` (with `case/pending` for a refund that nobody can settle yet), `outcome/<result>` (with `send_by` and `send_by_bulky` for the 30 days to send it), `approved`, `subject/<topic>` (email subjects);
- `check/<rule>` (the date is fine, the condition is fine; `sent` for a wrong item), `condition` (the agent asks for it), `chosen` (after refund or exchange was picked), `side/shop` (the agent's
  answer to a question about another product), `verdict/<clash|safe|unclear|open|clear|rule>` (a need held against the page, with `/again` if the entry was quoted before; `open` names what the page leaves out, `open/rest` is for needs without such words), `check/date/wrote`
  (asked in time, though day 30 has passed), `denied/claim/<topic>` (what becomes of the complaint after a no; `ours` if we packed the wrong thing, `damage` if the customer broke it), `passed_on` (a wish for the driver is seen to), `bridge` (the words that lead in to a remark about oneself), `shown/<defect>` (the photo of a fault), `defect/sent` (the agent's words for a wrong item), `denied/gift` (the present was used by somebody else), `notes` (the agent asks what to write down) and `noted` (it is written down), `wish` and `new_size` (the agent asks whether it is to be sent back, and for which size), and small moments such as `found back reply above again else`.

Keys that only some lines have:

| Key | Meaning |
|---|---|
| `rare` | a sentence that a reader would remember: drawn at 0.06 of its usual weight |
| `if` | what must hold for the product (`wearable`, `powered`, `hard`) or the person (`older`, `works`) |
| `assumes` | the same for circumstance lines, about the person's life |
| `facets` | facts such as `{"box": "no"}`: a customer's line sets them, an agent's line needs them. Many more are read from the wording |
| `kind` | agent: only after the customer has told one of these circumstances |
| `near` | red herring: the circumstance it resembles; not used for people who have that one |
| `fits`, `defect`, `fault` | words of which one must be in the title; the kind of defect; lines of one fault belong together |
| `when`, `months` | `before` or `after` buying; the months in which the line makes sense |
| `number`, `about_item`, `starts` | `sg` or `pl` items only; speaks about the item itself; can open a message |

- Slots: `{item} {brand} {subcat} {colour} {size} {size_other} {price} {order_id} {sku} {order_date} {days} {agent} {name} {relative}
  {month} {city} {told} {wrote} {claim}`. `{wrote}` is the date of the customer's first message, `{claim}` what the listing says or leaves open. A line with a slot that has no value for this case is not picked. `{days}` counts
  from the delivery, except for a parcel that is late or missing (from the order), a price that fell, and a refund that is awaited.
- US English, as people in the US write and talk. No real brands, people, firms or addresses.

### Tags, version 2

A line says what it takes for granted. The engine checks every tag and never bends one: any word that assumes something needs its tag.

| Key | Holds | Rule |
|---|---|---|
| `item` | product conditions: `["powered", "!worn"]` | all must hold; `!x`: x must not |
| `subs` | subcategories: `["Cookware"]` | one must match, where conditions are too coarse. `fits` (words of the title) stays |
| `listing`, `unless` | a regular expression each, searched without case in the title, in every entry of `details` and in `"key: value"` of every attribute | `listing` must match one entry: its named groups become slots, `{detail}` is the whole entry. `unless` must match none |
| `on` | families of talks: `return refused exchange refund advice delivery` | one must match; missing: any |
| `needs`, `forbids` | facts of the talk: `{"used": "yes"}`, also a list of values | must (must not) be known to be so at that moment |
| `sets` | facts that a line makes known (used to be `facets`) | a line that contradicts a known fact is not allowed |
| `asks`, `answers` | one short name of a question: `"used"` | what is answered is not asked again; an open question is answered next, by a line that `answers` it |
| `pair` | a name shared by a question and its answers: `"audio/battery"` | a question is answered only from its own pair |
| `path`, `step` | delivery only, see below | one path per talk |
| `goods` | subcategories that a question about another product, or the agent's answer, is about | an answer needs one in common with the question |
| `link` | circumstance lines: `reason`, `matter`, `side`, `note`, `aside`, see below | replaces `about_item` (which still means `reason`) |
| `kind` | circumstances | agent's lines: only after one of them was told |
| `shows` | one circumstance | customer's lines: only for a person who has it now; it then counts as told |
| `voices` | registers | null means neutral: fits everybody **except** `second_language` and `formal` customers, `formal` and `scripted` agents. For those four name the voice. A speaker keeps one register from the first line to the last |
| `moods` | `calm confused annoyed angry relieved` | must match if given; sympathy and complaints always carry it |

**Product conditions.** `powered` (any electricity), `mains` (has a plug), `battery`, `wireless` (pairs or goes online); `food` (people eat or drink it), `feed` (animals do),
`care` (goes on the body, no return once opened: skincare, makeup, haircare, oral care, shaving, fragrance), `sealed` (sold with a seal), `liquid`, `consumable` (gets used up);
`clothing`, `shoes`, `worn` (clothing, shoes, jewelry, watches, wearables), `sized` (sold in sizes), `textile` (cloth that is not worn: bedding, towels, rugs); `breakable` (can crack or shatter
when dropped), `hard` (rigid), `placed` (stands in a room: furniture, appliances, large decor), `mounted` (on a wall or ceiling), `bulky` (needs a truck), `assembly`, `set` (several pieces);
`book`, `game`, `toy`, `craft`, `instrument`, `kitchen`, `tool`, `outdoor`, `sport`, `car`; `pets`, `kids`, `baby` (whom it is for).

**Facts of the talk.** `condition` (unused, tried, opened, used, damaged), `used` (yes, no), `opened` (yes, no), `noticed` (first, later), `fit` (all, length, width: where a size is wrong), `off` (what is wrong with it), `gap` (part: something is gone), `broken` (yes: the agent has heard that it is), `box` (yes, no: the packaging is still there), `outside` (fine, bad:
the shipping box), `gift` (giver, none: the customer is always the buyer), `cheaper` (here, else), `want` (refund, swap), `order`, `agent_name`, `verdict` (given), `before` (yes: this customer has asked about it earlier),
`bought` (yes, no: advice before or after the purchase), `reply` (free, set by an answer inside a pair).

**Circumstance lines** carry `link`:

- `reason`: the fact is why this item does not suit. It speaks about `{item}`.
- `matter`: not the reason, but it belongs to this purchase or talk: "I ordered it to track my sleep, because I wake up soaked every night." Needs `item`, `subs` or `on`. This is the usual case.
  Said while asking for advice before buying ("will it work on induction? that's what I cook on"): `link: matter`, `on: ["advice"]`, `needs: {"bought": "no"}`.
- `side`: a question about another product, with the fact as its reason: "Do you have pans for induction? We switched last year." Needs `goods`.
- `note`: the answer to "anything for your notes?".
- `aside`: off topic, one short clause, never the answer to a question. Rare, so few lines.

**Slots that belong to the customer.** The same in every talk of one customer, always filled: `{relative} {friend} {neighbor} {street} {city} {place} {number} {years} {weekday}` ("sister", "Dana",
"Mrs. Ortiz", "Maple Street", "Dayton", "the hardware store", "four", "11", "Tuesday"). They keep an anecdote from being the same for two people.

**Advice** (`advice.jsonl`). A talk is one or two pairs. Acts: customer `ask` (names the item, `asks`), agent `ask_back` (at most one, `asks`), customer `reply` (`answers`, `sets` a `reply`), agent `answer`
(`answers`, with `needs` on the `reply` if it was asked for). All carry `topic: "advice"` and `pair`. An answer from the listing is a fact of the product, not a claim about the customer. Nothing is claimed that
listing, title or conditions do not guarantee: otherwise the agent says where to look or that the page does not say. With two items to compare, `{item2}` is the second.

**Delivery** (`delivery.jsonl`). `path` is fixed at the start: `late stuck not_there wrong_door damaged_box address_before address_after signature split holiday`. `wrong_door` only when the driver's photo
shows another door. Acts: customer `tell` (the first message), `ask`, `reply`, `react` (to the outcome); agent `sorry` (sympathy that fits the path), `ask_back`, `seen` (what tracking or the photo shows),
`do` (what happens next). All carry `topic: "delivery"` and `path`. The end follows from what was seen; the agent knows no more than tracking and photo show. Slots: `{days_late} {promised}`.

## Order of work

1. Goals and pass marks are fixed in `goals.md` before the first live request.
2. The data is built, tested, and reviewed by independent readers who have not seen the hidden side.
3. The trained models are fitted on past purchases only.
4. The live run, then the scoring, once.
