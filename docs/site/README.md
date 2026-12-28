# The site

GitHub Pages serves `docs/` on `main` as https://k-electron.github.io/gd2api-messy-learn/. Plain files with relative links and no build step. Before a change goes out, go
through [requirements.md](requirements.md).

| Page | Scripts | Data |
|---|---|---|
| `../index.html`, the idea | `home.js`, `counts.js` | `status.json`, `data/counts.json` |
| `how.html`, how it works | `how.js`, `chain.js`, `counts.js` | `d/*.html` (diagrams), `data/dialogue.json`, `data/request.json`, `data/counts.json` |
| `data.html`, meet the shop | `data.js` | the rest of `data/` |
| `results.html` | `results.js`, `charts.js`, `questions.js` | `results.json`, `status.json`, `data/kinds.json` |

## Keeping it up to date

- **status.json** holds `{"step": …}`, one of `goals`, `building`, `checking`, `running`, `done`. The start page marks that step, and at `running` or `done` a results page without results says that the run has started.
- **results.json** is written by `gd2 watch --to docs/site` ([format](../report-format.md)). While it is missing, the results page shows the questions only. While it is provisional, an
  open page reads it again every five minutes. A mock report must not be committed here.
- **data/** is written by `python tools/build_site_data.py`, after each build of the shop. `--sample` builds a trial shop of other people and marks it as a trial on the page,
  `--sample --from DIR` uses one that is already built, and `--chain-only` renews only what needs no shop.
  While the photos are still being drawn, `--from COPY --photos data/store/photos` reads a copy of the shop with stand-in photos and shows only the real ones that exist.
- The marks of the eight questions are in `js/questions.js`. They repeat `docs/goals.md` and change only with it.

## Files in data/

| File | Holds |
|---|---|
| `index.json` | `sample`, `totals` of the shop, and one entry for each customer shown |
| `customers/NN.json` | one customer: `record` (what the shop has), then what it can't see (`backstory`, `traits`, `life`, `facts`, `shop_states`), and `orders`, `conversations`, `pictures`. `back` in an order line is the return request: `outcome` is `refused` (with `denied`, the reason) or `not_sent` (with `closed_at`) where the item was kept |
| `agents.json` | all service agents with their style, story and number of conversations |
| `population.json` | shares in the shop and in the survey, by field |
| `chains.json` | each Markov chain: `intended` odds, `estimated` ones counted in the data, `gap` |
| `benchmarks.json` | return and denial rates: `value` with `low` and `high`, and `basis` (`sourced`, `worked_out`, `judged`). `null` until they are measured |
| `dialogue.json` | the odds of the dialogue engine for one agent, for the walk-through |
| `request.json` | one request as Google gets it, about a customer who is in no test |
| `kinds.json` | each kind of fact in words |
| `counts.json` | how much went into the shop, the sizes of the test sets and the main return rates. `data-count="…"` in a page shows it |

## Look

`css/site.css` holds the colours for light and dark, and the shared parts. Each contestant has one colour and one shape everywhere, and nothing else uses them: Regression is a green
triangle, GBM a blue square, Google a plum circle, and GBM + Google half of each. Yellow marks something a customer said that matters. Good, bad and undecided have a colour, a sign and
a word. The fonts are in `css/fonts/` with their license.

Charts use ECharts 6.1.0 from jsDelivr, pinned with an integrity hash in `js/results.js`, and loaded only when there are results. A new version needs a new hash:
`openssl dgst -sha384 -binary echarts.min.js | base64`.

## Trying it out

    python -m http.server 8000 --directory docs

To see the results page with figures, make a mock run (`gd2 run --mock`, then `gd2 watch --once`) into a copy of `docs/` outside the repository. Check each page at 390 and 1280 pixels, light and
dark: no errors in the console and nothing that scrolls sideways.
