# Research for the generator

Done 27 December 2026 (UTC). What the literature and US statistics say, and what to build from it.

**How sure each number is**

- **(i)** seen in a source we opened. "(i, calc)" means our arithmetic on figures in that source.
- **(ii)** seen only in an abstract, a search extract or another party's summary. Open the source before publishing it.
- **(iii)** our own judgement. Say so wherever it is used.

Most return surveys are paid for by firms that sell return services. Treat them as rough.

## 1. Literature

| Use | Source | What we confirmed | What to take | |
|---|---|---|---|---|
| Relationship | [Pfeifer & Carraway 2000](https://animo-antolog.blogspot.com/2010/06/modeling-customer-relationships-as.html) (a repost; the publisher's copy was not reached) | States are recency of last purchase; "former customer" is absorbing; the t-step matrix is P^t | An absorbing or near-absorbing end; silence is itself a state | (i) |
| Relationship | [Netzer, Lattin & Srinivasan 2008](https://typeset.io/pdf/a-hidden-markov-model-of-customer-relationship-dynamics-2tbhaors4s.pdf) | Hidden Markov model of alumni giving, yearly. Three states fit best. Transitions depend on contacts. Matrices below | Hidden state, event-dependent transitions, differences between people, sticky low state | (i) |
| Relationship and complaints | [Ma, Sun & Kekre 2015](https://ideas.repec.org/a/inm/ormksc/v34y2015i5p627-645.html), abstract | Service on Twitter improves the relationship **and** encourages more complaints later | More contacts does not mean a worse relationship | (ii) |
| Returns over time | [Montaguti, Neslin & Valentini 2025](https://cris.unibo.it/retrieve/2fb1c268-eac7-4c49-bde4-c2b0c2c5a77c/JM-23-0779.R4_Proof_hi.pdf) | Online fashion. Past returns raise later purchases **and** later returns. The memory of a return keeps 0.91 of its weight per week in the US | A decaying return memory next to the Markov state | (i) |
| Returns over time | [El Kihal et al. 2026](https://ideas.repec.org/a/eee/ijrema/v43y2026i1p71-91.html), abstract | Average return rate up 48% from first to tenth purchase. Experience lowers returns, habit raises them, habit wins | Both effects, with opposite signs | (ii) |
| Dialogue, baseline | Eckert, Levin & Pieraccini, through [Schatzmann et al. 2006](https://mi.eng.cam.ac.uk/~sjy/papers/swsy06.pdf), 4.2.1 | A bigram P(user act given system act) fits locally, but dialogues run long, repeat themselves, change goal and break logic | Never a bare bigram | (ii) for the original, (i) for the critique |
| Dialogue, remedy | [Schatzmann & Young 2009](https://mi.eng.cam.ac.uk/~sjy/papers/scyo09.pdf) | Fixed goal, plus a stack-like agenda of pending acts, updated as the talk goes on | Goal and agenda outside the chain; the chain picks among what they allow | (i) |
| Dialogue acts | [Stolcke et al. 2000](https://aclanthology.org/J00-3003.pdf), Table 5 | Perplexity by order: unigram 11.0, bigram 7.9, trigram 7.5. Knowing the speaker: 9.0, 5.1, 4.8. Higher orders did not help | First order, conditioned on the speaker, is enough for the act sequence | (i) |
| Service acts | [Oraby et al. 2017](https://arxiv.org/pdf/1709.05413.pdf), Table 4 | 800 Twitter service conversations, 5,327 turns. Shares below. 67.4% of labelled turns carry more than one act | Allow 1-3 acts in a message | (i) |
| Mood | [Engelbrecht et al. 2009](https://aclanthology.org/W09-3926.pdf); [Higashinaka et al. 2010](https://aclanthology.org/W10-4304.pdf) | User satisfaction modelled as a hidden Markov state that moves during the dialogue | Mood as its own hidden chain | (i) |
| Mood | [Yom-Tov et al. 2018](https://dblp.org/rec/conf/www/Yom-TovAANBWR18), abstract | In telecom service chats, emotion starts negative and turns positive towards the end | Start mood skewed negative; drift upwards when solved | (ii) |
| Life courses | [Zinn 2014, MicSim](https://microsimulation.pub/articles/00105) | Life courses with Markov and semi-Markov transitions mixed. Rates depend on age, calendar time and time in state. Divorce and second births named as semi-Markov, death as Markov | The same mix | (i) |
| Life courses | [Laditka & Laditka 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5769114) | Yearly Markov model of work disability from a US panel, then simulated people | A published precedent for estimate-then-simulate | (i) |
| Synthetic records | [Synthea](https://academic.oup.com/jamia/article/25/3/230/4098271) | State machines with weighted random transitions, built from public statistics | Precedent only | (ii) |
| Durations | [Yu 2010](https://www.cs.ubc.ca/~murphyk/Teaching/CS540-Spring10/projects/Yu-hsmm09.pdf) | A plain hidden Markov model implies geometric durations; semi-Markov models give each state its own | Draw durations where shape matters | (i) |
| Call length | [Brown et al. 2005](https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Brown-etal-CCdata.pdf) | Service times clearly not exponential, very close to lognormal (bank; mean 201 s, median 124 s) | Lognormal lengths | (i) |

**Netzer et al., yearly transitions (%)** (i)

| From | No contact: dormant / occasional / active | After a reunion | After volunteering |
|---|---|---|---|
| Dormant | 90 / 10 / 0 | 32 / 68 / 0 | 64 / 36 / 0 |
| Occasional | 14 / 58 / 28 | 5 / 42 / 53 | 13 / 57 / 30 |
| Active | 3 / 29 / 68 | 1 / 17 / 82 | 1 / 14 / 85 |

About half of the effect was left after five years. The authors warn that reunions are chosen by the alumni, so this is not a clean causal
effect. Alumni giving is not shopping: use the size of the shifts, not the levels.

**Montaguti et al., year to year at a fashion retailer** (Table WA.4, customers first seen in 2013) (i)

| From | Buys and returns | Buys, no return | No purchase |
|---|---|---|---|
| Buys and returns, first year | 15.8 | 8.3 | 75.9 |
| Buys, no return, first year | 4.2 | 11.7 | 84.1 |
| Buys and returns, later years | 53.7 to 59.9 | 18.8 to 20.9 | 21.2 to 25.4 |
| Buys, no return, later years | 15.1 to 16.2 | 43.4 to 45.2 | 39.1 to 40.4 |
| No purchase | 1.1 to 1.7 | 2.2 to 2.7 | 95.6 to 96.8 |

This is the best calibration we found: it holds repeat buying, return habit and churn at once. It mixes true habit with fixed differences
between people. 15% of these customers live in the USA or Canada.

### Pitfalls and remedies

| Pitfall | Remedy | |
|---|---|---|
| Memoryless: the past beyond the current state is lost | Put what matters into state or covariates: time since event, return memory, count of refusals, the customer's goal | (i) Schatzmann, Zinn |
| Geometric durations: the most likely spell is always the shortest | Draw the duration (semi-Markov) for unemployment, marriage, illness, calls | (i) Yu, Brown |
| One matrix for everybody | Covariates and a personal random effect on the log odds | (i) Netzer |
| Higher orders need many parameters | First order plus covariates; second order only for a tested need | (i) Stolcke, (ii) [Wu & Gleich 2017](https://arxiv.org/abs/1704.05982) |
| Mixing unlike people looks like a higher order even if everyone is first order. In our simulation, two groups pooled gave G2 = 566 on 8 df; one group gave 12 | Test order within a stratum, or condition on the true covariates | (i, calc) |
| Independent chains produce impossible lives | Forbid moves (no divorce when single) and let chains push each other | (iii) |
| Longer stay means less moving ("cumulative inertia") is **disputed**: weak or no effect in [several](https://ideas.repec.org/a/sae/envira/v27y1995i12p1961-1975.html) [studies](https://ideas.repec.org/a/sae/somere/v10y1982i3p285-302.html) | Drive moves by age and renting, not by duration | (ii) |

## 2. Checking that the data follow the intended chain

The formulas are in the [markovchain vignette](https://cran.r-project.org/web/packages/markovchain/vignettes/an_introduction_to_markovchain_package.pdf)
(i), which cites [Anderson & Goodman 1957](https://www.projecteuclid.org/euclid.aoms/1177707039) (ii). Thresholds are ours (iii).

| Check | How | Pass |
|---|---|---|
| Matrix | Count moves n_ij and estimate p_ij = n_ij / n_i. With covariates, log the row actually used at each step and compare counts with summed probabilities | No cell with at least 1,000 departures off by more than 0.02, unless chance explains its row (chi-square, added 28 December 2026: with 1,000 departures one standard error is up to 0.016) |
| Fit to the intended matrix | G2 = 2 Σ n_ij ln(p̂_ij / p_ij); df = Σ over rows of (possible targets − 1). Pool cells with expected count below 5 | p > 0.01 after correcting for the number of chains |
| Order | For triplets i,j,k: G2 = 2 Σ n_ijk ln(n_ijk / (n_ij n_jk / n_j)); df = Σ_j (s_j − 1)(r_j − 1), counting only pasts and futures seen | Not rejected within a stratum. Pooled rejection is expected |
| Same over time | Chi-square of year × target for each state, on covariate-free rows | Not rejected |
| Long-run shares | Solve π = πP. Check: Netzer's matrix gives 47/28/25, the paper reports 46/29/25. With an absorbing state, compare shares at months 12, 36 and 72 with p0·P^t instead | Within 0.02 |
| Durations | Kaplan-Meier curve of spells, because the window cuts some off, against the intended curve. Memoryless state: hazard flat | Largest gap below 0.03 |
| Outcomes | Yearly event rates by age against the tables below | Within 10% of target, or two standard errors |

- With this much data a test finds trivial gaps. Report the size of the gap first, the p-value second.
- Consecutive moves of one person are fine for these tests; pooling people with different true rows is not.
- Passing shows that the code draws what we wrote. It does **not** show that the chain resembles reality. Only the outcome check does.

## 3. Life events: US rates

ACS = American Community Survey 2024, 1-year. Our calculations from the Census table files; the link opens the raw file.

**Moving in the past year, by age now** ([B07001](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/1YRData/acsdt1y2024-b07001.dat)) (i, calc)

| 18-19 | 20-24 | 25-29 | 30-34 | 35-39 | 40-44 | 45-49 | 50-54 | 55-59 | 60-64 | 65-69 | 70-74 | 75+ | All |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 23.2% | 26.3 | 24.0 | 17.6 | 13.3 | 10.3 | 8.5 | 7.5 | 6.9 | 6.3 | 5.5 | 4.9 | 5.9 | 11.8 |

Living in an owned home now: 6.2%. Rented: 21.6% ([B07013](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/1YRData/acsdt1y2024-b07013.dat)) (i, calc).
Of all people in households, 5.7% moved within the county, 2.6% within the state, 2.0% between states, 0.7% from abroad.

**Work, average monthly rate** (our averages of the FRED series; 2026 to October or November) (i, calc)

| | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|
| [Separations](https://fred.stlouisfed.org/series/JTSTSR), % of jobs | 3.9 | 4.0 | 3.6 | 3.3 | 3.3 | 3.3 |
| [Quits](https://fred.stlouisfed.org/series/JTSQUR) | 2.7 | 2.8 | 2.4 | 2.1 | 2.0 | 2.0 |
| [Layoffs and discharges](https://fred.stlouisfed.org/series/JTSLDR) | 1.0 | 1.0 | 1.1 | 1.1 | 1.1 | 1.1 |
| [Hires](https://fred.stlouisfed.org/series/JTSHIR) | 4.3 | 4.2 | 3.8 | 3.4 | 3.3 | 3.3 |
| [Employed to unemployed](https://fred.stlouisfed.org/series/LNS17400000), % of employed | 1.1 | 1.0 | 0.9 | 1.0 | 1.0 | 0.9 |
| [Unemployed to employed](https://fred.stlouisfed.org/series/LNS17100000), % of unemployed | 25 | 30 | 28 | 26 | 26 | 24 |
| [Median weeks unemployed so far](https://fred.stlouisfed.org/series/UEMPMED) | 16.0 | 8.7 | 8.9 | 9.7 | 10.1 | 11.3 |
| [Mean weeks unemployed so far](https://fred.stlouisfed.org/series/UEMPMEAN) | 28.7 | 22.6 | 20.6 | 21.7 | 23.2 | 25.6 |

"So far" means spells still running, not finished ones.

**Leaving the labour force** ([B23001](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/1YRData/acsdt1y2024-b23001.dat)) (i, calc)

| Age | 45-54 | 55-59 | 60-61 | 62-64 | 65-69 | 70-74 | 75+ |
|---|---|---|---|---|---|---|---|
| In the labour force | 83.1% | 75.5 | 67.6 | 56.4 | 35.2 | 19.0 | 7.9 |
| Unemployed, of those | 3.2% | 3.1 | 3.1 | 2.7 | 2.8 | 3.3 | 3.1 |

Implied net exit per year, comparing age groups in one year: 3.1% (57 to 60), 7.0% (60 to 63), 11.1% (63 to 67), 11.6% (67 to 72).
Retirees' median retirement age is 62, workers expect 65, and nearly half retired earlier than planned ([EBRI 2026](https://www.ebri.org/content/2026-retirement-confidence-survey-finds-americans-less-confident-about-retirement-as-worries-grow-over-social-security--medicare-and-rising-costs)) (i).

**Partnership, per 1,000 a year**

| Event | Rate | |
|---|---|---|
| Marriage, unmarried people, 2024 | women 31.2, men 34.8. Ages 30-39: 62.1 and 63.0. Ages 60-69: 8.6 and 16.9 ([NCFMR](https://www.bgsu.edu/ncfmr/resources/data/family-profiles/refined-marriage-rate-age-trends-fp-26-03.html)) | (i) |
| Marriage, women 18-29 | 48.8 (same page, read by a tool) | (ii) |
| Divorce, married people, 2023 | 15-24: 19.2; 25-34: 18.7; 35-44: 18.3; 45-54: 16.7; 55-64: 11.4; 65+: 6.1; all 13.7 ([NCFMR](https://www.bgsu.edu/content/dam/BGSU/college-of-arts-and-sciences/NCFMR/documents/FP/fp-25-24-age-var-in-div-rate-2025-05-15-kkp-slb-cms.pdf); middle ages read off chart labels) | (i) |
| Widowed, 2024 | wives 15.3, husbands 7.0 ([B12502](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/1YRData/acsdt1y2024-b12502.dat) over [B12001](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/1YRData/acsdt1y2024-b12001.dat)). By age: take from PUMS | (i, calc) |

First marriages broken up (separation or divorce) after 1, 2, 3, 5, 7, 10 and 15 years: 3, 7, 12, 20, 26, 33, 43%
([NCHS 2001, Table 3](https://www.cdc.gov/nchs/data/ad/ad323.pdf), women 15-44 in 1995) (i). Old: use the shape, not the level. The
yearly hazard is about 3% in year one, 4-5.5% in years two to five, then about 3% (i, calc). It is not flat.

**Births per 1,000 women, provisional 2025** ([NCHS](https://www.cdc.gov/nchs/data/vsrr/vsrr043.pdf)) (i)

| 18-19 | 20-24 | 25-29 | 30-34 | 35-39 | 40-44 | 45-49 |
|---|---|---|---|---|---|---|
| 21.9 | 52.2 | 85.6 | 96.2 | 55.1 | 12.8 | 1.1 |

Married women account for 70% of births ([B13002](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/1YRData/acsdt1y2024-b13002.dat)) (i, calc).

**Other events**

| Event | Number | |
|---|---|---|
| Child leaves home | 90% had left at least once by 27, median about 19; 54.6% of leavers came back before 27 ([BLS, born 1980-84](https://www.bls.gov/opub/mlr/2014/article/independence-for-young-millennials-moving-out-and-boomeranging-back.htm)) | (ii) |
| Adult children at home, 2024 | 32.5% of those 18-34 and 5.0% of those 35-64 live as a child of the householder ([B09021](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/1YRData/acsdt1y2024-b09021.dat)) | (i, calc) |
| Pet ownership, 2025 | 95 million households own a pet; dog 53%, cat 39% of households ([APPA](https://americanpetproducts.org/news/u.s.-pet-industry-reaches-158-billion-in-2025-poised-for-continued-growth-in-2026), trade body). In a 2021 sample of 10,003 adults: dog or cat 61.7%, dog 45.2%, cat 32.6% ([Ipsos for ASPCA](https://www.frontiersin.org/journals/veterinary-science/articles/10.3389/fvets.2021.781403/pdf)). The gap is large; we would use the second for dog or cat | (i) |
| New dog or cat | 19.0% of adults in about 14 months, March 2020 to May 2021 (same study). Pandemic: likely high. Odds 4.7 times higher for those who already had one | (i) |
| Overnight hospital stay in a year | 18-44: 5.8%; 45-64: 7.7%; 65+: 16.7% ([NHIS 2018](https://ftp.cdc.gov/pub/HEALTH_STATISTICS/NCHS/NHIS/SHS/2018_SHS_Table_P-10.pdf)). Includes childbirth | (i, calc) |
| Work-limiting health problem | White women 20-65: 1.4 moderate and 0.6 severe spells each on average, so about 3.1% and 1.3% a year; 70% of moderate spells end in recovery ([Laditka](https://pmc.ncbi.nlm.nih.gov/articles/PMC5769114)). Differs by sex and race | (i, calc) |

Not found: a recent yearly injury rate, and pet acquisition in a normal year.

## 4. E-commerce

**Return rates**

| | Rate | |
|---|---|---|
| Online sales, 2025 forecast | 19.3%; all retail 15.8% ([NRF and Happy Returns](https://a-us.storyblok.com/f/1021220/x/6e22cae2b7/2025-retail-returns-landscape.pdf)) | (i) |
| Online, 2024 | 24.5% ([Appriss](https://dcvelocity.com/supply-chain/other-services/reverse-logistics/study-over-15-of-all-retail-returns-in-2024-were-fraudulent)) | (ii) |
| Fashion retailer: orders with something returned | 33%; 26% of its yearly repeat customers never returned ([Montaguti](https://cris.unibo.it/retrieve/2fb1c268-eac7-4c49-bde4-c2b0c2c5a77c/JM-23-0779.R4_Proof_hi.pdf)) | (i) |
| Heavy returners, UK | 11% of returners make 24% of non-food online returns ([Retail Economics and ZigZag](https://www.supplychainbrain.com/articles/40528-serial-uk-e-commerce-returners-responsible-for-one-quarter-of-returns-report-finds)) | (ii) |

By category. Loop: 4,000+ Shopify shops, January to October 2024, by **value**, with an adjustment by Loop ([report](https://info.loopreturns.com/hubfs/2024%20Winter%20Benchmark%20Report.pdf)) (i).
The range is a [list of published benchmarks](https://www.tryzorin.com/research/return-rate-by-product-category) by a vendor (ii).

| | Swim | Footwear | Apparel | Intimates | Electronics | Jewellery | Accessories | Other | Beauty | Home goods |
|---|---|---|---|---|---|---|---|---|---|---|
| Loop | 21.6% | 15.9 | 14.5 | 13.4 | 13.3 | 9.8 | 7.4 | 5.2 | 3.4 | 1.8 |
| Range | | 17-30 | 20-40 | | 8-15 | | 12-15, with jewellery | | 4-12 | 15-23, with furniture |

Sources disagree most on home goods. There is no public standard; the generator has to choose and say so.

**Reasons**

| Survey | Result | |
|---|---|---|
| [Shorr, November 2025](https://www.shorr.com/resources/blog/consumer-report-return-habits/), 2,013 adults; adds up to 95% | does not fit or wrong size 44%, damaged 31%, not as described 11%, changed mind 9% | (i) |
| [PowerReviews, November 2022](https://www.powerreviews.com/reduce-returns/), 9,286 adults, ever, several answers | damaged or defective 81%, does not fit 75%, not as described 56%, don't like it 33%, ordered several 14%, late 11% | (ii) |

**Bracketing and wardrobing**, 2025: 36% of returners bracket and 27% return used items; Gen Z 53% and 49%. Merchants say 23% of purchases
include a bracketed item, 26% in apparel and footwear ([NRF](https://a-us.storyblok.com/f/1021220/x/6e22cae2b7/2025-retail-returns-landscape.pdf)) (i).
The survey asked only people who had returned something in the past year, so all these shares are higher than among all customers.

**Contact with service**

| | Number | |
|---|---|---|
| Shoppers who had to contact service for help with a return in the past year | 72%: email for an authorisation 36%, chat 32%, call 31% ([Happy Returns 2022](https://static1.squarespace.com/static/5e1c37cf9b245f360f07ee55/t/63be0105e072de45b35b3db9/1673396487426/Returns+Happen+2022+-+Happy+Returns+-+Evergreen+version.pdf), 2,002 people). **Per person, not per return** | (i) |
| Returns, as a share of all tickets | 7.8% ([eDesk](https://www.edesk.com/blog/state-of-ecommerce-customer-support-2026/), mostly marketplace sellers) | (i) |
| Contacts by channel, all sectors | 2024: phone with an agent 62.2%, email 18.6%, self-service phone 8.9%, web chat 7.9% ([ContactBabel 2025](https://assets.ujet.cx/resource-center-pdfs/US_CC_DMG_2025.pdf)). Retail has clearly less phone, more email and chat ([2024 guide](https://assets.ringcentral.com/us/report/us-dmg-2024.pdf)) | (i) |
| Preferred channel | phone 35%, email 23%, chat 10%, chatbot 1%. Phone by age: Gen Z 25%, Millennials 30, Gen X 39, Boomers 52 ([YouGov 2025](https://yougov.com/en-us/articles/51802-how-americans-prefer-to-contact-businesses-for-customer-service)) | (i) |
| Service call | mean 442 s in 2023, 423 s in 2024 (both guides) | (i) |
| Web chat | mean 8 min 25 s ([LiveChat](https://www.livechat.com/customer-service-report/)). 12% under 1 min, 9% 1-3, 17% 3-5, 41% 5-10, 21% over 10 (ContactBabel, 2023) | (i) |
| Turns in a shop's service dialogue | mean 22.1 turns, 9.2 tokens each ([ABCD](https://arxiv.org/pdf/2104.00783): 10,042 role-played chats for an online shop, returns included) | (i) |
| Turns on Twitter | 93% of conversations had 10 or fewer (Oraby) | (i) |
| Acts, % of Twitter turns | informative 40.3, request information 20.4, complaint 17.3, yes-no question 13.7, negative expression 12.0, suggestion 10.7, apology 8.8, thanks 8.8, offer 8.1 (Oraby) | (i) |
| Customers who attach photos | **No source found** | |

**After a bad experience**

| | Number | |
|---|---|---|
| Less likely to shop there again after a poor return | 71%, up from 67% ([NRF 2025](https://a-us.storyblok.com/f/1021220/x/6e22cae2b7/2025-retail-returns-landscape.pdf)). Stated, not observed | (i) |
| Stopped buying from a brand after a bad experience with product or service | 52%; because of poor customer service 29% ([PwC 2025](https://www.pwc.com/us/en/services/consulting/business-transformation/library/2025-customer-experience-survey.html)) | (ii) |
| Handled well | Good, fast returns raised later purchases at one online shop ([Griffis et al. 2012](https://strategy-business.com/article/re00193), about 200 customers) | (ii) |
| Better than if nothing had gone wrong? | Studies disagree ([de Matos et al. 2007](https://en.wikipedia.org/wiki/Service_recovery_paradox)). Do not build it in as a rule | (ii) |
| Kept an unwanted item because returning was a hassle | 69% have done so (Shorr) | (i) |

**Denied returns** (added 2026-12-27)

| | Number | |
|---|---|---|
| Consumers with a return denied in the past year | 36%, six regions, over 6,000 people. Reasons: outside the window 31%, non-returnable 26%, own return history 20% ([Blue Yonder 2025](https://www.supplychain247.com/article/stricter-returns-policies-push-consumers-away-survey-finds)) | (i) |
| US adults refused at least once in 12 months | 30.2% of 1,011; returners sent back 7 items on average. The same page also gives 12.5%, for returners only ([Self 2026](https://www.self.inc/info/e-commerce-returns-report/)) | (i) |
| Returns of online purchases per person and year | 7.7 for ages 18 to 30, 7.1 and 6.5 for the other two groups shown ([NRF 2025](https://a-us.storyblok.com/f/1021220/x/6e22cae2b7/2025-retail-returns-landscape.pdf)); 13 in another US survey of 1,000 ([Savings.com 2025](https://www.savings.com/insights/return-policy-study)) | (i) |
| Stuck with goods because the deadline had passed | 15% of US adults (Savings.com 2025) | (i) |
| Implied share of attempts denied | 5.0% (30.2% at 7 returns), 6.2% (36% at 7), 5.6% (36% at 7.7), 2.7% (30.2% at 13), 1.9% (12.5% at 7), if every attempt were equally likely to be denied | (iii), our arithmetic |

**Approved but never sent back** (added 2026-12-28)

| | Number | |
|---|---|---|
| Share of approved returns that are never sent | no published figure found. We use 4-8% | judged |
| How it ends | at the return service Loop, customers have 28 days to ship; then the request expires and they get no refund ([Loop help](https://help.loopreturns.com/en/articles/1909569)) | (i) |
| Related: thought about a return and kept the item | 80.6% of US online shoppers who had made no return ([Self 2026](https://www.self.inc/info/e-commerce-returns-report/)). These never asked, so it is no estimate of the rate above | (i) |

First-time buyers with a second order within a year: 20.1% at the typical shop ([ReferralCandy](https://www.referralcandy.com/blog/repeat-purchase-rate-by-industry/)) (ii).
Close to Montaguti's 18% (i, calc).

## 5. Population targets

ACS 2024, our calculations (i, calc). "hh" = share of the 132.7 million households. Files: `acsdt1y2024-<table>.dat` in
[this folder](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/1YRData/).

| What | Target | Table |
|---|---|---|
| Age, adults | 18-24 11.7%, 25-34 17.3, 35-44 17.2, 45-54 15.3, 55-64 15.6, 65-74 13.3, 75+ 9.6 | B01001 |
| Sex, adults | women 51.0%, men 49.0 | B01001 |
| Region, all ages | Northeast 17.0%, Midwest 20.5, South 39.0, West 23.5 | B01001 |
| Race and ethnicity, all ages | Hispanic 20.0%. Not Hispanic: White 56.3, Black 11.7, Asian 6.2, two or more 4.6, American Indian 0.5, Pacific 0.2, other 0.5 | B03002 |
| Language at home, adults | only English 76.8%, Spanish 13.7, other 9.5 | B16007 |
| English below "very well", age 5+ | Spanish speakers 41% | C16001 |
| Household type, hh | married couple 46.7%, other family 17.3, alone 28.9, other 7.1 | B11001 |
| Children under 18, hh | 28.5%: married couple 18.6, other family 9.7 | B11005 |
| Income, hh | under $25k 14.4%, 25-50k 16.2, 50-75k 15.6, 75-100k 12.6, 100-150k 17.8, 150-200k 9.7, 200k+ 13.7. Median $81,604 | B19001, B19013 |
| Tenure, hh | own 65.3%, rent 34.7 | B25003 |
| Home, hh | detached 62.1%, attached 6.5, 2-4 units 7.2, 5-19 units 8.4, 20+ units 10.5, mobile home 5.0 | B25032 |
| Place, hh | principal city of a metro area 34.4%, rest of metro area 51.3, outside 14.2. A stand-in for urban, suburban, rural | B25003 |
| Disability, by age | 18-34 8.8%, 35-64 12.6, 65-74 23.7, 75+ 45.0; all adults 16.0. Civilians outside institutions | B18101 |
| Education, 25+ | below high school 10.1%, high school 25.7, some college or associate 27.3, bachelor 22.1, higher 14.7 | B15003 |
| Smartphone in household | 93.0% | B28001 |
| Phone system | iOS 56.7%, Android 43.3, November 2026 ([StatCounter](https://gs.statcounter.com/os-market-share/mobile/united-states-of-america); web page views, not people) (i) | |
| Pets | see section 3 | |

These are all adults, not online shoppers, who are likely to be younger and better off (iii).

### PUMS microdata: available from this machine

Checked with header requests only; nothing downloaded but the dictionary and the guide.

| File, under `https://www2.census.gov/programs-surveys/acs/data/pums/` | Answer | Size |
|---|---|---|
| `2024/1-Year/csv_pus.zip`, people, US | 200 | 602,847,146 bytes |
| `2024/1-Year/csv_hus.zip`, households, US | 200 | 251,500,587 bytes |
| `2024/1-Year/csv_pwy.zip`, people, Wyoming, for tests | 200 | 1,180,831 bytes |
| `2024/5-Year/csv_pus.zip` | 200 | 2,273,780,719 bytes |
| `2025/1-Year/` | 404 | |

2024 is the latest. It holds about 1% of the population ([guide](https://www2.census.gov/programs-surveys/acs/tech_docs/pums/2024ACS_PUMS_User_Guide.pdf)) (i).
[Dictionary](https://www2.census.gov/programs-surveys/acs/tech_docs/pums/data_dict/PUMS_Data_Dictionary_2024.csv).

**Terms.** Free of charge ([Census](https://www.census.gov/programs-surveys/acs/microdata.html)) (i). We found no licence text for the files. The
[API terms](https://www.census.gov/data/developers/about/terms-of-service.html) forbid identifying anyone, linking the data so that someone could be identified, and
implying endorsement (i). Follow them for the files too. Cite "U.S. Census Bureau, 2024 ACS 1-year PUMS". Works of the US government are in general not
under US copyright (iii). The data API now needs a key; the files do not (i).

| Use | Variables |
|---|---|
| Keys and weights | `SERIALNO SPORDER PWGTP WGTP ADJINC` |
| Person | `AGEP SEX HISP RAC1P LANX LANP ENG NATIVITY SCHL SCH MAR DIS DEAR DEYE` |
| Work | `ESR WKHP WKL OCCP INDP PINCP POVPIP` |
| Household | `HHT2 NP HUPAC NOC R65 MULTG PARTNER RELSHIPP HINCP` |
| Home and place | `TEN BLD YRBLT MV ACR VEH REGION STATE PUMA` |
| Devices | `SMARTPHONE LAPTOP ACCESSINET BROADBND` |
| **Events in the past 12 months** | `MIG MARHM MARHD MARHW FER`. These give moving, marriage, divorce, widowhood and births by age, sex, tenure and income directly |

- Draw whole households by `WGTP`, then one adult as the customer. That over-represents people in small households; reweight by `PWGTP`.
- Draw with weights. Multiply income by `ADJINC`/1,000,000.
- Blur what could single someone out: age by a year or two, income by a few percent, no `PUMA`, occupation in broad groups (iii).
- PUMS has no pets, phone system, return habits or temperament.

## 6. What this means for the generator

State names follow `docs/spec.md`. Rows are per month or per message and sum to 1. Matrices are **(iii)**: written by us, tuned to the sourced
targets named, and simulated by us. Multipliers are on the log scale, as in `Chain.by`.

### (a) Life: five chains side by side, monthly

Yearly to monthly: p = 1 − (1 − y)^(1/12).

| Chain | Move | Chance per month | Duration | Basis |
|---|---|---|---|---|
| Home | moves house | by age: 18-24 2.3%, 25-29 2.3, 30-34 1.6, 35-39 1.2, 40-44 0.9, 45-54 0.7, 55-64 0.6, 65+ 0.45. Then renter +0.4, owner −0.7 | memoryless; no second move within 3 months | (i), tenure effect (iii) |
| Work | employed to unemployed | 1.0% | | (i) |
| | new job without a gap | 1.5%; three times that under 30 | | (iii) |
| | unemployed to employed | drawn | `lognormal(median=2, sigma=1.05)` months: mean 3.6 months, so 28% end per month; running spells average 22 weeks | tuned to (i): 24-30% and 21-26 weeks since 2022 |
| | retires | 55-59 0.26%, 60-61 0.6, 62-64 1.0, 65-74 1.0; double at 62 and 65 | absorbing, but 3% a year return | (i, calc), peaks (iii) |
| Partnership | single to partnered, living together | 18-39 1.0%, 40-59 0.5, 60+ 0.15 | | (iii) |
| | marries | unmarried: 18-29 0.35%, 30-39 0.53, 40-59 0.25, 60+ 0.1. Four times higher if partnered; scale to keep the average | | (i), 40-59 (iii) |
| | divorces | 0.16% under 45, 0.14 at 45-54, 0.10 at 55-64, 0.05 at 65+. Times 0.6 in marriage year 1, 1.3 in years 2-5, 1.0 later | hazard changes with the marriage | (i) |
| | widowed | 0.13% wives, 0.06% husbands on average; spread by age with `MARHW` | | (i, calc) |
| Family | birth | women: 18-19 0.18%, 20-24 0.45, 25-29 0.74, 30-34 0.84, 35-39 0.47, 40-44 0.11. Married or partnered +0.5, else −0.5 | none within 12 months of the last; pregnancy known 6 months ahead | (i), effect (iii) |
| | a child leaves | per child, per **year**: 17 5%, 18 30, 19 25, 20-22 20, 23+ 22. Back home 12% a year until 27 | | tuned to (ii) |
| | new pet | household without 0.8%, with 1.6% | | (iii), near (i) |
| | last pet gone | 0.5% | | (iii), keeps ownership stable |
| Health | overnight hospital illness | 18-44 0.5%, 45-64 0.7, 65+ 1.5 | `lognormal(median=2, sigma=0.7)` months | rate (i), duration (iii) |
| | lasting limitation | 20-64 0.25% moderate, 0.1 severe; double at 65+ | moderate: 70% recover, about 3 years | (i, calc), 65+ (iii) |

- **Pushes between chains** (log, for 6 months) (iii): divorce or new partner → moves +1.5; birth → moves +0.5; job loss → moves +0.4, divorces
  +0.3; new job → moves +0.6; retirement → moves +0.4; severe limitation → stops working +2.
- Start in January 2021 from the PUMS state **with elapsed durations drawn**, or run in 10 years unseen. Zinn warns that ignoring time already spent distorts
  semi-Markov rates.
- Unemployment was unusual in 2021 (median 16 weeks). Use 2021 rates for 2021.
- For a move, pick distance by the shares in section 3 and let `TEN` and `BLD` change with it.
- Weekday, holidays and income shocks belong in shopping, not here.

### (b) Relationship: hidden, monthly, plus a kick when something happens

A clock is needed: customers go quiet, and silence has no events. Step monthly, and apply the kick in the month of the event.

| From, % | trying | regular | loyal | wary | annoyed | lapsed | gone | Orders a month |
|---|---|---|---|---|---|---|---|---|
| trying | 55 | 8.5 | 0.5 | 2 | 1 | 29 | 4 | 0.03 after the first |
| regular | 0 | 88 | 4.5 | 1.5 | 0.5 | 5.5 | 0 | 0.35 |
| loyal | 0 | 3 | 96.2 | 0.4 | 0.1 | 0.3 | 0 | 1.0 |
| wary | 0 | 8 | 1 | 76 | 4 | 10 | 1 | 0.12 |
| annoyed | 0 | 2 | 0 | 12 | 60 | 17 | 9 | 0.04 |
| lapsed | 0 | 0.5 | 0.1 | 0.1 | 0 | 96.8 | 2.5 | 0.008 |
| gone | 0 | 0 | 0 | 0 | 0 | 0.2 | 99.8 | 0 |

Simulated for 60,000 new customers over six years:

| | This table | Target |
|---|---|---|
| Buys in year 2 after buying in year 1 | 23% | 18% (i, calc), 20% (ii) |
| Buys next year after buying, later years | 60 to 66% | 67 to 69% (i, calc) |
| Buys next year after a year without | 7 falling to 3% | 4.4 falling to 3.2% (i, calc) |

Half of these newcomers order only once. The shop's sample needs people with a history (the plan has about 21 order lines each), so **start most of them as regular or
loyal**, and say that the customers are chosen, not typical.

| Event (log multiplier on the target state) | regular | loyal | wary | annoyed | lapsed | gone | Orders in the next 12 months, a regular |
|---|---|---|---|---|---|---|---|
| none | | | | | | | 4.3 |
| problem solved well | +0.7 | +0.7 | −0.7 | −1.5 | −0.5 | −0.5 | 4.5 |
| defect or wrong item | 0 | −0.5 | +1.5 | +1.2 | +0.3 | 0 | 4.0 |
| refused, slow or rude | −0.3 | −1.5 | +2.2 | +3.0 | +0.5 | +1.0 | 3.3 |

- Sizes are (iii). For scale: Netzer's strongest event moved dormant to occasional from 10% to 68%, a log odds shift of 2.9 (i, calc).
- A defect that is then solved well gets both rows. We do not make the customer more loyal than before.
- **Personal effects:** a random shift per customer (sd about 0.5) on leaving for lapsed, and on annoyed.
- **Return memory** next to the state: memory = 0.91 × memory + share of the order returned, weekly (i). It raises both the next order and the next
  return. Half is gone after 7 weeks.
- **Return habit:** a fixed personal level matters more than memory. Check against Montaguti: a returner returns again next year in 54-60% of
  cases, a non-returner in 15-16%. A general shop will be lower.
- `wary` buys safer things and asks before buying; `annoyed` returns more readily. Keep the direct effect on return odds small, or the state becomes the answer.

### (c) Dialogue: goal, agenda, chain, mood

**1. Goal and agenda first.** Draw the wish (refund, exchange, advice), the facts to give (2-4: order, reason, condition, photo) and the limit
at which the customer accepts. They stay fixed unless the agent changes them. The chain only chooses among acts they allow:

- ask only for facts not yet given; offer only when enough facts are in; accept only after an offer; confirm only after acceptance; close only when done
- facts missing: `ask_*` × 2.5. Facts complete: `offer_*` × 5. Accepted: `confirm` × 8. Done: `close` × 6, `goodbye` × 4
- a refusal ends in accept, push back (at most 3 times), escalate or goodbye

**2. The next act, given the other side's last act**, %. Calm customer, neutral agent.

| Customer's last act → agent | ask_* | empathise | explain, advise, refuse | offer_* | confirm | hold, escalate | close |
|---|---|---|---|---|---|---|---|
| greet, state_problem | 45 | 30 | 15 | 5 | 0 | 5 | 0 |
| give_detail, answer, send_photo, give_circumstance | 38 | 4 | 20 | 20 | 6 | 12 | 0 |
| ask_policy | 8 | 4 | 70 | 8 | 4 | 6 | 0 |
| vent | 12 | 48 | 14 | 18 | 2 | 6 | 0 |
| push_back, decline | 6 | 18 | 30 | 28 | 3 | 15 | 0 |
| accept | 6 | 1 | 10 | 0 | 65 | 10 | 8 |
| "ok" (new act, see below) | 22 | 3 | 20 | 20 | 15 | 8 | 12 |

| Agent's last act → customer | give, answer | ask_policy | vent | push_back | accept | "ok" | thank, goodbye |
|---|---|---|---|---|---|---|---|
| ask_* | 84 | 7 | 5 | 2 | 0 | 2 | 0 |
| empathise | 28 | 14 | 20 | 8 | 0 | 28 | 2 |
| explain, advise | 8 | 24 | 10 | 13 | 10 | 31 | 4 |
| offer_* | 2 | 17 | 6 | 17 | 52 | 5 | 1 |
| confirm | 3 | 17 | 2 | 3 | 0 | 35 | 40 |
| hold, escalate | 4 | 8 | 10 | 3 | 0 | 75 | 0 |
| close | 0 | 8 | 2 | 2 | 0 | 5 | 83 |

Two acts are missing in the spec: a bare "ok" (Stolcke: 26% of statements are followed by a backchannel (i)) and `hold`.

| Mood, factor on | vent | push_back | accept | ask_policy | goodbye |
|---|---|---|---|---|---|
| confused | 1 | 1 | 0.9 | 1.8 | 0.8 |
| annoyed | 2.2 | 1.8 | 0.8 | 1 | 0.8 |
| angry | 3.5 | 3 | 0.5 | 0.8 | 1.2, also before it is solved |
| relieved | 0.2 | 0.3 | 1.3 | 0.8 | 1.5 |

Agent's style (iii): warm `empathise` × 2; strict `offer_*` × 0.5 and refuse × 2; hurried `empathise` × 0.4, `close` × 2; careful `ask_*` × 1.5.

**3. Mood**, after each agent act, %. Rows: from. Cells: to calm / confused / annoyed / angry / relieved. Start: 45 / 20 / 27 / 8 / 0.

| From | neutral act | good (fair offer, done) | bad (refused, asked again, long wait) | empathy |
|---|---|---|---|---|
| calm | 88/5/6/0/1 | 70/2/1/0/27 | 50/10/36/4/0 | 90/4/2/0/4 |
| confused | 10/80/8/1/1 | 35/40/2/0/23 | 6/50/34/10/0 | 35/58/3/0/4 |
| annoyed | 6/3/82/8/1 | 35/5/45/1/14 | 2/2/60/36/0 | 32/5/60/2/1 |
| angry | 1/1/14/84/0 | 8/3/42/43/4 | 0/0/5/95/0 | 5/2/38/55/0 |
| relieved | 10/2/2/0/86 | 5/0/0/0/95 | 25/10/55/5/5 | 8/0/0/0/92 |

Temperament (hot-headed, 0 to 1) adds up to +1.5 on moves to angry. A customer who arrives `wary` or `annoyed` from (b) starts one step worse. Mood and
empathy numbers have **no quantitative source**; only the direction (negative at first, better at the end) does.

**4. Result of our simulation** with rules, tables and mood together, three facts to give: mean 24.8 turns, median 22, 5% to 95% 12 to 44. Target for chat: 22 (i). Without
the rules in step 1 the same tables gave 47 turns: the bigram problem from the literature.

**5. By channel**

| | Email | Chat | Phone |
|---|---|---|---|
| Messages | 3-6, each with 2-5 acts | 12-44, median 22, 1-2 acts | 20-60, 1-2 acts, more "ok" |
| Length | 40-200 words | about 9 words a message | lognormal, mean 430 s, median about 300 s |
| Basis | (iii) | (i) ABCD | mean (i), shape (i) from a bank, median (iii) |

| Channel for a first contact | Email | Chat | Phone |
|---|---|---|---|
| 18-34 | 37 | 41 | 22 |
| 35-54 | 36 | 33 | 31 |
| 55-64 | 35 | 24 | 41 |
| 65+ | 33 | 15 | 52 |

(iii), built from the even split for returns in Happy Returns and the age slope in YouGov. Next contact: +1.0 for the same channel if it went well, −0.7
if not; urgent: phone +0.7.

### Returns, contacts, photos

| Setting | Value | Basis |
|---|---|---|
| Overall return rate per order line | 14-18% | (iii). 19.3% is by value for all online retail; a general shop sells more low-return goods |
| Apparel, footwear | 22-28% | (iii) between Loop and benchmarks |
| Electronics; accessories and jewellery | 12%; 10% | (iii), same |
| Home and furniture | 10% | (iii). Sources say 1.8 to 23% |
| Beauty; pet, toys, grocery | 5%; 3-8% | (iii), beauty near Loop |
| Reasons, whole shop | fit 30%, damaged or defective 25, not as described 15, changed mind or unsuitable at home 20, other 10 | (iii). Shorr's 44% for fit reflects mostly clothes |
| Returns with a conversation | 35-45% | (iii). 72% is per person and year. If every return needs one for the experiment, say so |
| Photos, in chat and email | damage 60%, wrong item 40, not as described 30, others 5-10; phone: rarely, by a link | (iii), no source |
| Heavy returners | top 10% of returners make about 25% of returns | near (ii), UK |

### Rules for the experiment

- State, mood and the row used go to `hidden/` only. Conversations about an order may be used only for **later** orders.
- Fix these numbers before the first live request, and publish which are ours. A chain passes section 2 even if it is unlike reality.
- Repeat the main result with the weakest numbers changed: contact share, photo share, mood tables, size of the event kicks.

## 7. Weak spots

- Photos, contacts **per return**, and mood transitions in numbers: no public source found.
- Return rates by category: vendor data with different definitions.
- Repeat buying and return habit: one fashion retailer, mostly outside the US.
- Dialogue lengths: role play and other sectors. No open set of real returns conversations was found.
- Blocked from here: BLS pages and the keyless BLS API (used FRED), the SSA life table, PwC. NCHS files needed the fetch tool.
