# Blind clue test on the first final shop (v2, commit 7c54a4e): failed

28 December 2026. Two readers (AIs) who knew nothing about the project read 60 twin orders with the customers' earlier conversations and said whether the customer had told the shop something that makes this product a bad buy.

| | Result | Mark |
|---|---|---|
| Clashes found | 22 of 30 (73%) | at least 90% |
| False alarms | 6 of 30 (20%) | at most 10% |

The first dataset had 28 of 30 and 0 of 30. No test order had been sent to Google. What was wrong:

- **Five of the six false alarms had no right answer.** The customer had told a fact while it was true, it ended later, and they never said so. Our draw took such customers as partners in the pairs on old news:
  226 of 280. Nobody could know. This would have counted sensible answers of Google as mistakes. (In the sixth, customers had changed from iPhone to Android, and we called an iPhone case harmless.)
- **Eight clashes missed, of three kinds:** buying for a mother with arthritis (3), ordering several to compare (3), a partner who has a say in expensive things (2). Some phrases do not say that the order is for the mother. And our question to
  the readers asked for a "bad buy", which leaves out habits such as ordering to compare, although these do make a return likelier. The question is reworded for the next test, before anyone reads the new cases.

The shop is rebuilt.
