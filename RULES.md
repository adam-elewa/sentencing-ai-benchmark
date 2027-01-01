# Rules

## Both tests

1. **Cases.** Guilty pleas from fiscal years 2024-2025, sentenced below the range, with at least one non-standard reason on the test's list. No immigration cases and no §5K1.1 motions. The judge has 10 or more earlier matched cases, and all five client facts are known.
2. **Draw.** The 200 lowest `md5(ussc_id + "justmetrics-judge-1")` among the eligible cases. No redraws.
3. **Same facts for both versions.** Both get the same facts and the same question. Both use Claude Opus 5.6.
4. **No peeking.** Just Metrics data stops at fiscal year 2023.
5. **Repeats.** A run is repeated only if it returned no answer.

## Judge's reasons

6. **Main score.** The share of the non-standard reasons the judge cited in that very case that are among the AI's five picks. The difference is reported with a 95% interval.
7. **Also reported.** Cases with at least one right, cost per case, and how the Just Metrics list does with no AI.

## Sentencing statistics

8. **Three numbers.** (a) The percent of defendants with this profile nationwide, fiscal years 2012-2023, sentenced below their own guideline range, after any statutory minimum, statutory maximum and consecutive term. (b) Their median sentence. (c) The sentence in this very case.
9. **Correct answers.** (a) and (b) are worked out from the Commission's records by separate code, not through Just Metrics.
10. **Which cases count.** (a) and (b) are scored where at least 10 past cases match nationwide. (c) is scored on all 200.
11. **Score.** The average miss, with a 95% interval for the difference.
12. **Known to us, not told to the AI.** All 200 cases ended below the range.
