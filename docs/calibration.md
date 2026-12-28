# Calibration

How the shop was brought in line with a typical general store. The bands and their sources are in [spec.md](spec.md), "Calibration".
`python -m gd2.shop.benchmarks` measures them in a finished store. Everything here was decided by us as authors of the shop.

- Tuning used trial populations with other random seeds. They are not kept, and nobody in them is in the final shop.
- What was looked at: return, denial and contact rates, and reasons. Nobody looked at how well any contestant predicts.
- There is no correction factor on the outcome, no quota and no draw that is repeated until it fits.
- **One departure from our own rule.** The base rates of the categories are facts about goods, and were to be set once from [research.md](research.md) and then left alone.
  They were set in round 1 and moved again in rounds 2 and 3, by at most 0.17 on the log-odds scale, because they had been set without counting what the people's own
  habits add in each category. They have not been touched since round 3.

## Rounds

Each round names what was out, what people do differently since, and why that is plausible.

**Round 0**, seed 101, 2,000 people. Out: 8 of 21.
Denied for lateness 47% (band 28-42), goods that cannot go back 17% (23-37), electronics 14.9% (10-14), accessories 17.6% (8-12), home 15.4% (8-12), beauty 6.6% (3.5-6.5),
does not fit 24.3% (25-35), changed mind 25.1% (15-25).

**Round 1**, seed 102, 2,000 people. Out: 3.
- People sit on unwanted things a little less long. Those who buy in bursts and those who cannot decide are still the ones who miss the 30 days.
- More of the unwanted personal care and food was opened before they ask (16% to 36%): most people find out by trying.
- They pick the wrong size a little more often for children, for presents and when they order in a hurry (15, 20 and 30% to 19, 25 and 32%).
- Categories set from research.md. After it: goods that cannot go back 37.7%, electronics 14.8%, home 12.2%.

**Round 2**, seed 103, 4,000 people. Out: none, but returns by line (13.4%) and attempts (14.0%) at the lower edge.
- Undecided people order a second size to compare more often. Opened goods 36% to 32%. A few more ask late, or send in used or damaged things. Electronics, home and clothes a little lower.

**Round 3**, seed 104, 4,000 people. Out: none. Denied 5.6%, near the upper edge.
- People buy more clothes and a little less food and pet supplies here: clothes are the largest part of what general stores sell online, and rose from 22% to 26% of the lines.

**Round 4**, seed 105, 5,000 people. Out: accessories 12.2% (8-12).
- People are a little readier to send things back (`return_habit`, middle -1.00 to -0.84 on the logistic scale; the spread between people is unchanged).
- They are late, and hand in worn things, slightly less often. The population itself was also rebuilt in this round (births and ages closer to the census).
- After it: returns 14.4% by line and 17.7% by value, attempts 15.1%, denied 5.0%.
