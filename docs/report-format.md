# report.json

`gd2 report --run-dir runs/<test run> --past-run runs/<past run>` writes `report.json` and `report.md` into the folder of the test run, at any time.
`gd2 watch` does the same every 15 minutes and copies the first to `<folder>/results.json`, until the run is complete. Both files come from one
computation (`gd2/shop/score.py`). No figure in `report.md` is missing here.

## Conventions

- **A number** is `[value, low, high]`: the measured value and its 95% interval. `low` and `high` are null with fewer than 10 customers. The whole number is null when it
  can't be computed.
- Shares and likelihoods run from 0 to 1. In `orders` alone they are in thousandths.
- `few: true` marks a group with fewer than 30 customers (`few_pairs`: pairs). Show the mark wherever you show the group.
- Everyday orders are a plain draw of order lines, so one customer can have several. Beside `n` (orders) stands `customers`, which is what an interval depends on.
  `scores` also has `effective`: how many independent orders would tell as much, about the true odds (`true_odds`) and about what came back (`returned`).
- **Contestants:** `regression`, `gbm` (with columns made from the conversations), `google`, `gbm_google`. **References:** `control` (the formula of GBM + Google without Google), `gbm_tables` (the GBM without those columns), `gbm_facts`, `google_tables`,
  `google_no_photos`, `average`, `product_rate`, `true_odds`. One that has no estimates yet is absent. `names` holds the labels.
- **`mock: true`** means made-up answers and shuffled estimates of the trained models. **`provisional: true`** means that a run is not complete.
  `notice` says both in words. Show it next to any figure.

## Keys

| Key | Holds |
|---|---|
| `mock`, `provisional`, `notice`, `made`, `names`, `contestants` | see above; `made` is a Unix time |
| `progress` | `scored` of `test_orders` (answered in every condition in `conditions`), `blocked`, `planned`, `answered`, `failed`, `updated`, `finished`, `past` {`answered`, `past_orders`, `finished`} or null, names of the runs, `model` |
| `verdicts` | the eight questions of goals.md, below |
| `scores` | {`everyday`, `twins`}: `n`, `customers`, `effective` {`true_odds`, `returned`}, `came_back`, `log_loss_of_guessing`, `of` {contestant: `rank`, `auroc`, `log_loss`, `gap`, `lean`, and `likelihood`, a plain average} |
| `differences` | {`everyday`, `twins`}: rows {`a`, `b`, `rank`, `auroc`, `log_loss`, `gap`}, each a minus b, for all pairs. For log loss and gap, lower is better |
| `twins` | all pairs: `pairs`, `few`, `right` {contestant: share of pairs}, `differences` rows {`a`, `b`, `right`}. `hard`: the same for hard pairs. `partners`: the same by what the other customer told (`key`: `harmless`, `ended`, `other_person`, `silent`; `title`), plus `false_alarms` on that customer. `unsaid`: pairs left out of `hard` and `partners`, see below. `rules`: {`key`: `photos`, `refusals`, `customer_text`, `conversations`; `title`, `all`, `hard`, `above_half`} |
| `risk` | {`everyday`, `twins`}: `shares` (5%, 10%, 20% of orders), `of` {contestant: `expected`, `came_back`: one number per share}, `differences` on `expected`, contestants only |
| `calibration` | {`everyday`, `twins`}: {contestant: ranges of likelihood {`from`, `to`, `n`, `said`, `true_odds`, `came_back`}} |
| `bands` | everyday orders by range of true odds: `from`, `to`, `n`, `true_odds`, `came_back`, `said` {contestant: average likelihood} |
| `groups` | everyday orders by group: `key`, `title`, `n`, `customers`, `few`, `came_back`, `true_odds`, `of` {contestant: `rank`, `auroc`, `likelihood`}, `differences` in `rank` |
| `told` | orders of both sets that run into something told, by `how`, `ago`, `channel`, `denied`, `unsent`, `conversations`: `title`, `n`, `customers`, `few`, `found`, `likelihood` {contestant}, `pairs`, `few_pairs`, `right` {contestant}. `how` ends with those never told |
| `kinds` | the same per circumstance (`title` is its ID), plus `false_leads` (count) and `false_alarms` |
| `photos` | `everyday` (orders with a photo in view): `rank`, `rank_no_photos`, `difference`. `told`: per way of telling, `right`, `right_no_photos`, `difference`, `found`, `found_no_photos` |
| `false_leads` | `lift.twins`: `misleading` (`ended` and `other_person` against `silent`; the number of question 7), `misleading_against_all` (the same against all other partners), and `ended`, `other_person`, `harmless`, each against `silent`. `lift.everyday`: `any`, `ended`, `near_miss`, against orders without a false lead. Each {`n`, `without`, `of` {contestant: extra log-odds}}. `false_alarms`, everyday orders: `any`, `ended`, `near_miss`, `none`: {`n`, `share`} |
| `clash` | {`everyday`, `twins`}: `n`, `unclear` and `unsaid` (both left out of `n`; an order that is both counts as unclear), `told`, `auroc`, `found` (hit rate), `false_alarms` |
| `combination` | weights and settings of GBM + Google, as `models.combine` reports them |
| `learning_curve` | from `curve.py`: `sizes`, `draws`, `curves` {model: `n`, `returns`, `rank` and `auroc` as [mean, 10th, 90th percentile over the draws], `minus_google`}, `google`, `reading`, `with_google`. Null in a mock report |
| `use` | one row per run and condition: answered, blocked, failed, tokens (total, median, most, by kind), photos, seconds (median, and slowest 5%), days |
| `examples` | `rule`, and up to 12 orders: `group`, `of` (its size), product, `said` {contestant}, `says_clash`, truth, `excerpt` (messages, photo IDs), `twin` |
| `orders` | `columns` and `rows`, one per order: `pair` (null for everyday orders), `told_how`, `clash`, `false_lead`, `unclear`, `unsaid`, `partner` (twins without a clash only), `denied` (1: denied a return before, 2: and told a fact then), `unsent` (the same for an approved return never sent), `returned`, `says_clash`, then likelihoods. No IDs |

`came_back` in `calibration` and `bands` is `[value, low, high]` too. `ci`-like values under `learning_curve` keep the shape that `curve.py` gives them.

## Verdicts

`{id, question, verdict, mark_met, too_few, provisional, parts, guessing, note, products_redrawn}`, for M1 `ceiling`, `against_tables` and `could_find`, for M2 `with_doubt_about_the_weights`, for question 4 `by_partner`, and for question 6 `pictures`, `both_showed` and `all_hard`.
While a question waits, `parts` is empty; only question 4 already shows Google's share when just the GBM is missing.

- `verdict`: `holds_up`, `undecided`, `falls_short`, or `waiting` (cannot be asked yet). `mark_met` is the question's own mark (1, 0, -1), before the check against guessing.
- `parts`: the numbers it rests on: `what`, `on`, `measure`, `n`, `customers`, `value`. `measure` is `rank`, `right` (share of pairs), `gap`, `lean` or `log_odds`.
- `guessing`: `{what, on, measure, n, customers, value, better}`. **A mark that is met stays undecided unless every `better` is true.** Fewer than 30 customers or pairs give no verdict either.
- `ceiling`: {`told` (orders that run into something told), `share`, `adds`}: the most that conversations and photos can add to the ranking score, below.
- `against_tables`: Google minus the GBM that sees only the tables, on the same orders and redraws as M1. The keys of a part, plus `note`: a sentence if Google is clearly ahead of `gbm` but not clearly
  ahead of `gbm_tables`, else "". **Show it right next to M1**, as promised in [goals.md](goals.md); the verdict and the mark rest on `gbm` alone. Null if one of the three is missing.
- `could_find`: only while M1 is undecided, else null. The smallest true difference that the test finds (`power`: how often, 0.8), read from `data/models/power.json`, which was made before the run:
  {`difference`, `agreement`, `outside`, `orders`, `power`, `note`}. `agreement` is the rank correlation between Google's likelihoods and the GBM's on the everyday orders scored. The difference is
  interpolated in a straight line between the listed agreements on either side. `outside` is null, or `below` or `above` if the measured agreement lies beyond the list. Above it, the
  last value is given, which is a little too large. Below it, `difference` is null, as the nearest value would promise too much. It holds for all `orders`, so
  `note` says so while fewer are scored. Null also if the file is missing or about a shop with another number of everyday orders.
- `by_partner`: the hard pairs of question 4 by what the other customer told. Rows {`key`: `harmless`, `ended` (and said so), `other_person`; `pairs`, `few`, `right` {`google`, `gbm`}, `difference`}.
  It decides nothing; the mark is for all hard pairs. **Show the harmless pairs next to the total**: simple word lists get 50% there, but more of the other two kinds.
  The row `ended` has `by_answer`: the same numbers for the pairs in which an agent `answered` the remark with a line such as "that doesn't stand in the way" (true), and for the rest (false). Where one
  did, getting the pair right may only mean having read the agent's answer. Such a line is looked for in the 5 messages after the remark that it is over (`NO_OBSTACLE` in `score_data.py`).
- **Question 6** rests on `both_showed`: the hard photo-only pairs in which both customers sent a photo of some circumstance (`shown_photo` in `hidden/truth.jsonl`). Its `parts` are Google's share with
  photos, without them, and the difference. It holds up if the first is clearly above 50% and the difference clearly above zero. It falls short if the first is not above 50%, or if the difference is sure
  to be under 5 points. Without `shown_photo` in the truth it waits.
  - `both_showed` and `all_hard` (all hard photo-only pairs): `pairs`, `few`, `right`, `right_no_photos`, `difference`, and `moved`: in how many pairs the photos move Google, `wrong_to_right`,
    `right_to_wrong`, `stayed_right`, `stayed_wrong`, `tied` (rated alike with photos or without). **Show both shares, never the difference alone**: without photos only the other customer seems to have
    said something on the subject, so the share starts below 50%, and a climb back to 50% is a large difference without any understanding.
  - `matching_photos`: the pairs of `both_showed` without those in `pairs_any_photo` of [mismatched-photos.json](reviews/mismatched-photos.json), in which a customer's words describe another view than the picture.
    The same keys as `both_showed`, plus `left_out`, the number of scored pairs taken away. It has no say in the verdict. Null if the file is missing or about another shop, that is, if a twin on the list is
    not one of the pairs in question.
  - `yardsticks`: fixed numbers for the pairs of `both_showed`, not measured by the report. Rows {`key`, `share`, `what`, `source`}: `signs`, 0.70, the line for `understood`; `learned`, 0.78, somebody who learned
    from the hidden answers how to weigh the two signs and picture statistics. No contestant sees those answers, so the second is only shown for comparison.
  - `all_hard.noticing`: how often it is right to pick the customer who sent a photo of some circumstance, whatever it shows.
  - `pictures`: what may be said. `understood`: the mark is met, and Google is clearly above 70% with photos. `above_chance`: the mark is met, but not that; two outward signs (a short message with the photo, a
    talk in the same category as the order) are right in 70% of these pairs. `not_the_photos`: clearly above 50%, but not clearly better than without photos. `not_shown`: not clearly above 50%, or too little
    gain. Null with fewer than 30 pairs. `note` says it in words.
- `products_redrawn`: the same questions with products redrawn instead of customers. It decides nothing. It allows for likeness among
  orders of one product, not at the same time for likeness among orders of one customer.

## How the numbers are made

- **Ranking score:** Spearman correlation with the true odds, equal likelihoods sharing the middle rank. Someone who says the same of every order gets 0.
- **AUROC, log loss:** against what came back. Likelihoods are held within 0.1% and 99.9% for logarithms.
- **Calibration gap:** within each range of likelihood (0, 5, 10, 20, 30, 40, 60, 80, 100%), the distance between average likelihood and average true odds, averaged over orders. It can't
  fall below zero, so chance adds a little (the fewer customers, the more), and its interval may lie slightly above the value. `lean` is the average likelihood minus the average true odds.
  "Leaning one way" means that the interval of `lean` excludes zero and every range with 30 customers or more lies on that side.
- **Risk:** the share of all returns among the riskiest orders. `expected` counts true odds, `came_back` counts returns. Of equally rated orders at the limit, a part counts.
- **Right twins:** the share of pairs in which the customer who told the shop is rated riskier. Equal ratings count half.
- **Hard pairs:** those whose other customer told something, too, that sounds relevant to the product but does no harm (`partner` in `hidden/truth.jsonl` is not `silent`). Question 4 is judged
  on these alone. In the others, noticing that the subject came up is enough, so 50% is not what guessing gives there.
  Pairs in which the other customer told something that is over, without having said so, are not among them (`twins.unsaid` counts them; the final shop should have none).
- **Rules that read nothing:** the customer with more photos, refusals, text or conversations is said to be the one with the problem. If one is clearly above 50% on hard pairs
  (`above_half`), the `note` of question 4 says so. With four rules, one looks clear by luck in about one dataset in ten.
- **Ceiling of M1:** 1 minus the rank correlation between the true odds and the true odds without the effect of what the customer had told. The few orders that also run into something never told
  lose that effect as well.
- **Extra log-odds of a false lead:** a twin with a false lead has no partner without one, because its partner is the order that really clashes. So false leads (question 7: only old news and somebody else's problems) are compared, across pairs, with
  the non-clashing twins who told nothing on the subject, by least squares of the likelihood's log-odds on "false lead" and the true log-odds. The true odds don't depend on a false lead, so any
  extra is the contestant's own.
- **Intervals:** 2,000 redraws of customers (1,000 for groups), percentiles 2.5 and 97.5. A customer is redrawn with all of his or her orders, because they are
  alike; twins, who have one order each, are redrawn as pairs. All contestants share the redraws, so differences are paired. Shares are at least as wide as Wilson's interval, and
  differences of shares as Newcombe's, both for the number of independent orders that would say as much. The trained models are taken as they are: intervals don't include that
  another training sample would give other models. `with_doubt_about_the_weights` adds that for the formula of M2 (a jackknife over tenths of the past customers).
- **Unanswered:** only orders that every needed condition has answered count, for all contestants alike. A twin whose partner is missing counts in `scores`, not in `twins`.
  An order without a photo has no request without photos, so `google_no_photos` takes the answer of `google`.
- **Where goals.md leaves room:** a gain below 0.005 whose interval excludes 0.01 falls short even if it is clearly above zero. That goes for M2 and questions 3 and 8.
  In question 6, photos that surely add less than 5 points fall short in the same way. Its mark rests on the difference alone, but it still needs Google to be better than guessing
  with the photos, as every question does: clearly above 50% on the hard ones of these pairs.
  Question 8 compares `gbm` with `gbm_tables`, so its check against guessing is about the GBM.
- **Denied returns:** `denied` counts customers with a refused case that the shop knew of at the time of the order, by form or conversation. `denied_told` is `told_in_denied` in
  `hidden/truth.jsonl`: a circumstance was told in such a conversation, whether or not it bears on the order. The example of this group shows that conversation.
- **Approved, never sent:** group `unsent` counts customers with a case of outcome `not_sent` whose `closed_at` lies before the order. While the request was still open, the shop could not
  know, so it does not count. `unsent_told` are those among them with `told_in_unsent` in `hidden/truth.jsonl`. `never_unsent` is everybody else, with or without a return.
- **Left out:** the two requests in `LEFT_OUT` (`gd2/shop/live.py`) are neither scored nor counted anywhere, not in `test_orders` or `past_orders` either. See the last note in [goals.md](goals.md).
- **A share of `tables`:** if a run asks only some orders in the condition `tables` (`--tables-share`), question 3 rests on these, all else on all orders, `google_tables` is missing from every
  other table, and the notice says so.
- **Unclear cases:** where sensible readers would disagree whether something told makes the product a bad buy (`unclear` in `hidden/truth.jsonl`), nobody is judged on finding a clash. Such
  orders are left out of `told`, `kinds`, `false_leads`, `clash`, `found` under `photos`, and `examples`. They stay in every score, difference, group and verdict. No twin is unclear.
- **False leads and what the shop has not heard:** a false lead is something told that is no problem with the product, or that the customer also said is over (`ended` minus `ended_unsaid` in
  `hidden/truth.jsonl`). If it is over but the shop has not heard so (`unsaid`), no reader could know, and "yes, there is a clash" is the sensible answer. Such orders, if they run into nothing
  told, are treated like unclear ones: left out of the same places, so they count neither as false leads nor as silence. Twins have none. A truth file without `ended_unsaid` leaves it
  unknown: every order with something ended is then left out, also of questions 4 and 7, and a notice says so.
- **Effective number:** `n` divided by the design effect, which is the sum over customers of (sum of deviations from the mean) squared, divided by the sum of squared deviations, and at least 1.
  It is computed from the true odds and from what came back. The two differ because chance decides what comes back, and makes orders of one customer less alike.
- **Order weights:** every order counts the same, as the draw has the shop's own mix. `weight` in `hidden/truth.jsonl` is read for `gap`, `lean` and `calibration`, and is 1.
