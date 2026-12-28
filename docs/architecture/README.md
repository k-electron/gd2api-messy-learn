# Diagrams

Green is code that does work, purple is stored data, red is a guard, orange is trouble, a wait or a stop, blue is where you start or what
you read, and grey is outside this repo or at rest. They show no number that the build may still change.

Each diagram has a source in [`src/`](src/), a picture here that follows light and dark mode, and an interactive page in
[`../site/d/`](../site/d/).

| Diagram | Shows | Size |
|---|---|---|
| [question](question.svg) | one order, and what each of the four contestants gets to see | 320 x 392 |
| [world](world.svg) | how the shop is made, and the wall between the hidden side and the shop's | 320 x 660 |
| [life](life.svg) | the five life chains, with an invented example | 320 x 590 |
| [relationship](relationship.svg) | how a customer stands with the shop, and what moves it | 320 x 412 |
| [conversation](conversation.svg) | how one message is made | 320 x 572 |
| [acts](acts.svg) | the speech acts, in groups, and what usually follows what | 320 x 600 |
| [circumstance](circumstance.svg) | the life of one hidden fact, from true to told to ended | 320 x 660 |
| [photo](photo.svg) | how a photo is made, and the four things it can mean | 320 x 520 |
| [tables](tables.svg) | the shop's records and their keys | 296 x 1578 |
| [request](request.svg) | what Google is sent, block by block | 320 x 690 |
| [sets](sets.svg) | the three sets of orders and what each is for | 320 x 420 |
| [twins](twins.svg) | the same order placed by two customers | 320 x 384 |
| [models](models.svg) | what each contestant learns from | 320 x 400 |
| [run](run.svg) | how a run keeps to the free quota and survives a stop | 320 x 640 |
| [scoring](scoring.svg) | from the answers to the eight verdicts | 320 x 720 |

## Alt texts

- **question**: One new order goes to three contestants, and a fourth combines two of them. The regression sees only the shop's tables. The GBM sees the tables and also columns made from the words of past conversations. Both were trained on this shop. Google sees the tables and reads the messages and photos themselves, and was not trained here. GBM + Google weighs the ratings of both and was trained on this shop to know how far to trust each.
- **world**: Data from the US Census start the life chains, which run month by month and produce a person with traits, facts and a past. With our lists of goods, agents and phrases, each person then lives through years of buying and talking. That writes shop records, with conversations and photos, on the shop side, and the truth, with odds, moods and scenes, on the hidden side. One guarded way leads from the records to the contestants, and lets nothing through that is later than the order. The truth meets their ratings only at the scoring.
- **life**: One invented person in five rows. Work: full-time in 2021, no job in spring 2022, full-time again that summer. Partnership: single, together from May 2023, married in 2024. Home: roommates, then renting from May 2023 because of the new partner, then owning in late 2025, after the child is born. Family: no children, expecting in early 2025, a small child in fall 2025. Health: well, a bad wrist in June 2026, well again in August. The wrist becomes a fact about this person: one hand in a splint for two months.
- **relationship**: A customer starts out trying the shop. If it goes well they become regular, and slowly loyal, which means more orders. A fault makes a regular customer wary, who then orders half as much. A solved problem brings them back, and a refusal makes them annoyed. Annoyed customers hardly order; they calm down, or are gone almost for good. From any state a customer can lapse, and some come back.
- **conversation**: What the customer and the agent want, and the state of the case, a yes or a no, set an agenda of what makes sense now. The dialogue chain draws the next step from it. What the agent does moves the customer's mood, and the mood bends the next draw. The words are picked from a list of phrases by step, topic, voice and mood, then made messy with typos or mishearings. The result is one message as the shop stores it, and the next one starts at the agenda again.
- **acts**: The customer greets and states the problem. The agent asks for a detail or a photo, and the customer tells, which can go back and forth. The agent explains, refuses or comforts, and the customer may push back or vent. The agent offers a refund or an exchange, the customer accepts or says no, the agent confirms what happens next, the customer thanks, and the agent closes.
- **circumstance**: A customer's home has old wiring, which is true but has no field in the shop's records. An air fryer trips it, so they notice and buy fewer such things. Some never tell the shop, and then no one can know. Others tell it, in words or by photo, and the fact is on file, but only in a conversation. If it is still true, a big hair dryer is a riskier order, and the old message is a real clue. If they have moved since, the message is a false lead.
- **photo**: A hidden scene, with a product and its flaw or a home, is drawn in 3D as if with a hasty phone camera. The photo that the shop gets can repeat the words, say something alone, contradict the words, or show nothing useful.
- **tables**: Product months belong to products. A conversation belongs to a product and an agent, and to an order if there was one. Returns belong to orders. Orders, checkouts and conversations belong to customers.
- **request**: A request holds the new order, how the product did, the customer, the order history, and then the earlier conversations, word for word with the photos in their place. The conversations are left out in one version, to see what they add. Then come the questions: will it be returned, how likely is that, does it clash with something the customer said. Google reads it all at once and answers with likelihoods and a risk score.
- **sets**: All customers are split at random, so that nobody is in two sets. Everyday orders from fall 2026, drawn as they come, give the main result. Twins from the same months, the same order for two people, show whether a contestant can read. Settled orders from the year before teach GBM + Google how to mix the two ratings.
- **twins**: Two customers order the same 1,875-watt hair dryer at the same price on the same day. Customer A once wrote that the breaker trips, customer B that they moved and all is fine. Google is asked about each, how likely the dryer is to come back. Rating A riskier is right, and a guess is right half of the time.
- **models**: Past orders of the shop, each with what came of it, are turned into columns: from the tables, counts, rates and days; from the messages, words and stated facts. The regression learns from the tables alone, and so does a plain GBM that is there only for comparison. The GBM learns from both. Google was not trained here. GBM + Google takes both ratings and learns how far to trust each.
- **run**: All requests stand in a fixed random order. If an answer is already saved, the request is skipped. If the free quota has no room for this minute or day, the run waits and then goes on. A failed request waits and is asked again. Each answer is saved at once, so a stop loses nothing. Only when all are answered does the scoring begin.
- **scoring**: Everyone's saved ratings and the hidden truth are put side by side for the first time and scored against marks fixed in advance. Eight questions get a verdict. The two main ones are whether Google beats the GBM and whether it helps the GBM. The others: do messages and photos help Google, can it read, are its odds honest, does it see what only a photo shows, is it fooled by old news or by problems of others, and do columns made from conversations help the GBM.

## What the pictures leave out

- `relationship` and `acts` show the main moves. The full chains are in `RELATIONSHIP_CHAIN` ([`shopping.py`](../../gd2/shop/shopping.py)) and
  `DIALOGUE` ([`talk.py`](../../gd2/shop/talk.py)); almost every move has some chance.
- `request`: a very long request drops its oldest order lines and says so. The version without conversations has no question about a clash. A third
  version keeps the words and leaves out only the photos.
- `tables`: `closed_at` is filled only for an approved return that was never sent. Missing are `past`, a plain list of the order lines that Google rates too, and a line for the link from conversations to customers, which stands only as a key.
- `conversation`: a yes means approved, not refunded. An approved return may never be sent. It then lapses after 30 days, and the order counts as kept.
- `question` and `models`: of the photos, the GBM is told only how many there were. The facts are found by fixed rules, not by a language model.
- `models`: what feeds GBM + Google are ratings of the set *Past*, not of the test orders.
- `sets`: everyday orders and twins are only drawn from customers with an earlier conversation.

## Use on a page

```html
<div class="stage" data-diagram="world"><img src="../architecture/world.svg" width="320" height="660" loading="lazy" alt="..."></div>
```

The page's script puts `d/world.html?inline=1&theme=light` (or `dark`) into a frame of the same place and size, plus 48 px at the bottom for the bar with
the button. The page listens for messages from the frame: `{diagram: "ready"}` (show it, hide the picture), `"big"` and
`"small"` (cover the page, where a frame cannot have full screen). To close a big one, it posts `"close"` to the frame. The styles `.stage` and the script are in the
first project, `gd2api-learn/docs/site/index.html`. Opened on its own, a diagram links back to `how.html#<name>`, so give each figure
its name as `id`.

## Regenerating them

They are drawn with [Archify](https://github.com/tt-a1i/archify) 3.4.0 (commit `f12ba73`), Apache License 2.0. It is not part of this repo and nothing
here depends on it. With Node, Chrome and a clone of Archify in `$ARCHIFY`, for a source `src/<name>.<type>.json`:

```bash
cd docs/architecture
node $ARCHIFY/archify/bin/archify.mjs finalize <type> src/<name>.<type>.json /tmp/<name>.html --quality showcase --json
node $ARCHIFY/archify/bin/export-svg.mjs /tmp/<name>.html /tmp/<name>.svg auto
python slim.py /tmp/<name>.svg <name>.svg
python share.py /tmp/<name>.html
```

The first command checks the layout and builds an interactive page. The second exports the picture. [`slim.py`](slim.py) removes embedded fonts that
these diagrams do not use. [`share.py`](share.py) installs the interactive page in `site/d/` and moves the fonts, styles and code that all diagrams
share into `site/archify/`, so that a browser loads them once. After a change of Archify version, give it all diagrams at once; it refuses
otherwise. `site/archify/inline.js` is ours and depends on that version's page structure.

Diagrams are at most 320 units wide, so that all text is readable on a phone without zooming. Split a diagram rather than widen it. When
the code changes, change the source of the diagram in the same commit, then this page.
