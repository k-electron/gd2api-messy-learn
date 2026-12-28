# Site checklist

Go through every item before publishing a change to a page, also after a rewrite. These are notes for whoever edits the site. They describe what the pages should
do, and their wording should never show up on a page. The owner gave most of them for the first project (gd2api-learn), and they are adapted here to this one.

## Story
1. **These are pages of their own.** The owner: "create new public GitHub pages for this experiment. and use the guidance and feedback from the other session, but these are
   net new pages with a lot of their own data so they should stand on their own right." A reader who never saw the first project understands everything, and that project
   gets one modest link.
2. **A four-way contest is the backbone:** Regression, GBM, Google, GBM + Google. None of them is an appendix. GBM on tables only, GBM told the facts and the averages are
   comparisons and look like it.
3. **The question comes first:** does reading conversations and photos let Google beat a model that was trained on this shop's tables? The limits stand near it: we wrote the
   shop, so we also decided how much its conversations are worth.
4. **How much history a trained model needs** (learning curve) belongs to that story.
5. Google's likelihood is compared with the true odds **and** with what really happened: was the order returned?
6. **How the data came about:** people first, then their lives, orders and conversations. Not alike even within a demographic, people who change over the years, agents who
   differ too, Markov chains for moods and dialogue, returns drawn by odds and not decided by a rule. Only what a store would have reaches the models.
7. **Denied returns.** The owner: "just like reality, there might be times when customers open customer service contact sessions to return something but get denied a return based
   on the return policy and their reasons for attempting to return. those conversations are also good fodder for Google." They have a place in How it works, in Meet the shop,
   and as a group in the results. A denied customer gets no exception.
8. **Approved, never sent.** The owner: "in a real population there will also be situations where the customer opens a return request and gets it approved to return but never
   actual returns the item and then it eventually kicks that order back to closed-kept." It stands beside the denied returns in How it works, has its own mark in Meet the shop, and
   is a group in the results. The pages say that the 4-8% are our judgement, and that nothing in the data hints at such a case before the request closes.
9. **A GBM as strong as we can make it.** The owner: "we should make a good faith attempt to tabularize what we can from customer conversations to give to the GBM to ensure that it
   can train as best as it can." So no page says that the GBM sees the tables only: it also gets columns made from past conversations, though no photos. The regression has the tables
   alone. The pages explain the clean room and say openly that an AI of the same kind wrote both the rules and the phrases.
10. **Return rates like a real store's.** The owner: "the overall return rate and attempted return rates need to be consistent with a typical general purpose store's ecommerce
   operation", and "the way to make that conformant is by measuring what the personas do, and then if the numbers are out of line, that means the personas need to be adjusted
   subtly." So the pages show the band next to what was measured, say where each band comes from, and never suggest that the outcome was forced.

## Reader
11. Someone technical who may not know statistics, machine learning or LLMs. Explain; never talk down to those who do know. Exact details in collapsed parts.
12. Succinct, clear, simple. Nothing said twice.
13. Honest, also when the result is harsh: no overclaiming, no softening, limits stated. What the reviews found is told as well, also
    where it is unflattering, and a repair is not called a success before it was checked. What Google claims, what we measured, what we decided as authors of the shop and what
    is not disclosed are kept apart.
14. Reads as if a person wrote it: connected sentences, plain headings, no slogans, no clipped one-liners, no bold lead-in on every bullet.
15. Nothing on the page is an instruction to the writer: not who it is for, how simple or honest it is, or how it was put together. Say the thing itself.
16. An expectation is never stated as a fact, on any page.

## Results page
17. **Visuals first.** Numbers that a reader has to compare stand in a chart with direct labels, not in text or chips.
18. Interactive charts from a CDN library: attractive, with useful details on hover or tap. It should have some flair.
19. **Good news and bad news are told apart by colour**, and always by a word or sign as well.
20. **Every chart says what it shows now**, computed from the latest data, besides how to read it in general. It updates when the results do.
21. The page can be replaced while a run keeps updating the data.
22. **No number before there is one.** Without results.json the page shows the questions and their marks, and no result. PROVISIONAL shows on everything until the last answer is
    in, and MOCK on everything made up. A mock results.json is never committed under docs/.
23. The truth about single test orders stays closed until the run is finished. Meet the shop shows only customers who are in no test and no past set.

## How it works
24. Explains everything: the problem, the shop, the contestants, how the test runs, the scoring. As much as possible through Archify diagrams.
25. **Diagrams are embedded and interactive**, about the size of the picture. No separate "open full size" link: Archify has its own button.
26. **A strip beside each diagram stays free**, so that a finger can scroll the page there.
27. No diagram that need not exist.

## Around the pages
28. Every page leads to the others, and none of the links is hidden or lesser.
29. Works on a phone first, in light and dark, without scrolling sideways.
30. **Counts come from docs/site/data/**, so that they can't go stale. The figure in the HTML is only what shows while the file loads.
31. The datasets are kept in GitHub. The owner: "the datasets must also keep being checked into GitHub and updated as needed." After a new build of the shop, run
    `tools/build_site_data.py` and commit docs/site/data/ with it.
32. Documentation changes in the same commit as the code. All work goes to `main`.
