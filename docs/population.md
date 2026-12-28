# The customers: who they are and where they come from

Every customer is invented. What makes 12,000 of them look like the country is that each starts from a coarse, blurred cell drawn from US Census microdata
and then lives six years, month by month, at the rates the Census measures. **Target population: US adults living in households**, not online shoppers:
we found no sourced rate of online shopping by age and income, so nothing is corrected for it. People who shop online are probably younger and better off.

**Source.** U.S. Census Bureau, 2024 American Community Survey (ACS) 1-year Public Use Microdata Sample (PUMS), people and households, 50 states and DC;
2,612,172 adult records standing for 259.0 million adults. [Files](https://www2.census.gov/programs-surveys/acs/data/pums/2024/1-Year/),
[about them](https://www.census.gov/programs-surveys/acs/microdata.html). The Census Bureau neither endorses nor has checked this project.

**Nobody may try to identify anyone, in these files or in ours.** `data/source/population.jsonl.gz` holds no identifiers and no place below five regions. Ages of adults
are blurred by up to 2 years, incomes by up to 6% and then cut to two digits, dates to about a year or five; occupations are broad groups. The raw files were deleted after the build.

## How a customer is made

1. **Cell.** 40,000 adults drawn by person weight ([tools/build_population.py](../tools/build_population.py)), with household, home, work, income, education, language and difficulties, so
   that these hang together as they do in the country. People in group quarters (dormitories, nursing homes, prisons) are left out.
2. **Start.** The cell is taken as the person's state in January 2021, or at the 18th birthday for those who come of age later.
3. **Life.** Chains move month by month until December 2026: work, partnership, moving and home, children, health, children leaving, pets. The states of one push the others (a layoff
   strains a marriage, a birth brings a move, a couple that parts splits the household, the pets and the income). Pregnancy, unemployment, study, illness and injury have drawn durations.
4. **The rest is invented:** name, temperament, interests, sizes, phone, voice, pace of ordering, circumstances, and a backstory that says only what the data say.

## How the chains and the census fit together

- **Rates.** PUMS asks who moved (MIG), married (MARHM), divorced (MARHD) or was widowed (MARHW) in the past 12 months, and which women gave birth (FER). **These flags, by age, sex and,
  for moves, tenure, set the chains**; divorce also depends on the years married. For births we mix in the NCHS rates under 25 and from 40, where FER runs off them.
- **Stocks.** What the flags do not say (from job to job state, who starts living together, where movers go) is solved so that people who age through the rows pass through the census
  shares of each age. That is why a population that starts as the census still looks like it in July 2024.
- **Last correction.** Every cell was walked once, and groups *at the start* (say, owners of 45 to 54) got mild factors until July 2024 met the census. Weights run from 0.10 to
  4.16; the effective sample is 89% of the full one. The factor depends on the start, never on what became of the person.

## Target against result

12,000 people, seed 1, on 1 July 2024, percent. Sampling alone moves a share by up to about 0.9 points (two standard errors at 50%).

| | Census | Ours | | Census | Ours |
|---|---|---|---|---|---|
| Women | 51.3 | 51.0 | Working full-time | 55.0 | 54.5 |
| Age 18-24 | 10.8 | 10.9 | Working part-time | 7.1 | 6.2 |
| Age 25-34 | 17.5 | 16.7 | Unemployed | 2.6 | 2.3 |
| Age 35-54 | 33.0 | 33.5 | At home | 7.4 | 8.1 |
| Age 55-74 | 29.3 | 28.8 | Retired | 21.3 | 22.4 |
| Age 75 and over | 9.4 | 10.1 | Student, not working | 4.0 | 4.1 |
| White | 59.2 | 58.8 | Own | 54.8 | 55.6 |
| Hispanic | 18.2 | 18.3 | Rent | 23.1 | 23.2 |
| Black | 11.3 | 11.3 | With family | 17.8 | 17.4 |
| Asian | 6.5 | 6.6 | Sharing | 4.3 | 3.7 |
| Born abroad | 17.9 | 18.1 | Lives alone | 14.8 | 15.4 |
| Married | 51.6 | 51.1 | Child under 18 at home | 32.6 | 32.6 |
| Living with a partner | 7.4 | 7.2 | Bachelor's degree or more | 35.0 | 35.1 |
| Divorced | 10.5 | 11.1 | Household under $25,000 | 9.9 | 10.7 |
| Widowed | 5.4 | 5.5 | Household $200,000 and over | 17.6 | 16.7 |
| Detached house | 67.1 | 67.6 | Any difficulty (disability) | 15.8 | 16.4 |

Largest gaps within an age group: some college at 18-24 (34.2 against 39.9), students at 18-24 (31.4 / 34.4), retired at 55-64 (17.6 / 20.5) and 65-74 (71.8 / 74.6).

Events in a year, 2021 to 2025, percent of those who could have one:

| | Moved | Married | Divorced | Widowed | Gave birth (women 20-44) |
|---|---|---|---|---|---|
| Census | 11.15 | 3.67 | 1.33 | 1.16 | 6.72 |
| Ours | 11.43 | 3.29 | 1.35 | 1.05 | 6.69 |

**The chains do what their tables say:** moves counted over fresh lives against the rows they were drawn from (`people.check_chains`) show no forbidden move and no significant gap in any chain.

**Circumstances** follow the rates in [circumstances.md](circumstances.md): 4.39 per person over the period (4.45 expected), 3.5 at any one moment. A share that only some can have
(a toddler's things) is divided over those who can. Each way for one to end, from a move to an operation, occurs, and an event in the life stands behind it.

## Temperament

One table, `TEMPERAMENT` in [people.py](../gd2/shop/people.py), holds middle, spread and drift with age of all twelve traits, `PACE` the orders a year (median 7, at most 80).
These are the only knobs to turn when the shop's return rates are out of band ([spec.md](spec.md), Calibration). Traits have a random stream of their own, so a shift
leaves the lives as they are. No two traits, and no trait and age or sex, correlate above 0.4 (largest: 0.3); within every group of age and sex they spread widely.

## Representative, and not

- **Representative** (within the gaps above): age, sex, race and origin, language, region, household, home, work, income, education, disability, and the yearly rates of the five events.
- **Set by outside figures:** phones (56% iOS), dogs (44%) and cats (32%), illness, changes of job.
- **Invented:** temperament, interests, sizes, voice, how often people order, injuries, break-ups of couples who are not married, how one life event leads to another, and all circumstance rates marked "judged".
- **Weak spots.** The census photograph of 2024 is used as the start in 2021, so the pandemic and the real trends of those years are missing. Nobody dies among the customers, only their
  relatives and pets. People who arrive from abroad after 2021 are missing. First names follow birth decade and background roughly. Same-age brothers and sisters are always twins.
  Some jobs, places and turns of phrase repeat among 12,000 backstories.

Tests: [tests/test_people.py](../tests/test_people.py). July 2024 has to lie within 2 points of the census over all adults and within 5 in any age group, plus three standard errors of the sample.
