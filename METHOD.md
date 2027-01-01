# Method in detail

## Source records

U.S. Sentencing Commission individual offender files, fiscal years 2012-2025, plus the judge matched by Just Metrics. Field names below are the Commission's.

A case counts when all of these hold:

- `DISPOSIT` = 1 (guilty plea)
- `GDLINEHI` is known and is not an immigration guideline (§2L)
- `DISTRICT`, `MONCIRC` and `SENTIMP` are known, and `GLMIN` is above 0
- no §5K1.1 motion (reason code 19)
- the sentence is below the guideline minimum
- at least one non-standard reason is recorded

**Below the minimum.** What counts toward the guideline minimum depends on the zone, following USSG §5C1.1:

| Zone | Counts toward the minimum |
|---|---|
| D | Prison only |
| C | Prison plus alternatives, with at least half the minimum in prison |
| B | Prison plus alternatives |
| A | Never below the range |

For Zone C, the code counts prison plus alternatives up to twice the prison time, which has the same effect. It does not check the one-month prison requirement for Zone B split sentences.

The fields come from the Commission's codebook. Prison is `SENTTOT` when `SENTIMP` is 1 or 2, and 0 otherwise. Alternatives (`ALTMO`) are home detention, community confinement and intermittent confinement. Life is 470 months, the Commission's figure, and longer terms are capped there too.

For choosing the cases and building the list of reasons, the zone is read from `GLMIN`. For the statistics in AI test 2, it is read from the Sentencing Table range (`XMINSOR`).

"Below the range" here is our own comparison of the numbers, not the Commission's `SENTRNGE` field, which also uses the court's reasons and starts in fiscal year 2018.

**Reasons.** These come from the `REAS` fields. Left out as standard: codes 1-5, 19, 60-64, 761, 762, 777-799 and 1205, and any code not marked as a reason for a lower sentence. Codes that mean the same thing are merged: 13 into 1211 (mental and emotional conditions), 6 into 1206 (disparity), 67 and 217 into 676 (rehabilitation), 677 into 7 (restitution). Each reason counts once per case.

## How the Just Metrics list is made

No language model is involved. The counts use 178,517 cases from fiscal years 2012-2023, 1,306 judges, and the 130 reasons cited at least 50 times.

For each reason, start with its share of all cases, `p`. Then go through five groups in order. For a group with `n` cases, `x` of which cite the reason:

```
p = (x + w * p) / (n + w)
```

| Order | Group | w |
|---|---|---|
| 1 | nation, same guideline | 20 |
| 2 | circuit, same guideline | 20 |
| 3 | district, all guidelines | 20 |
| 4 | district, same guideline | 10 |
| 5 | judge, all guidelines | 20 |

`w` is how many cases the wider estimate counts for. A judge with 20 cases gets half the weight, and a judge with 180 gets 90%.

Then multiply `p` by `lift ^ 0.5` for each known client fact. The lift is how much more or less often the reason is cited for people in that group than overall, pulled toward 1 by 200 average cases:

```
lift = ((x + 200 * share) / (n + 200)) / share
```

| Fact | Groups start at |
|---|---|
| Age | under 22, 22, 26, 31, 41, 51, 61 |
| Dependents | 0, 1, 2, 3, 4 |
| Before sentencing | detained, released |
| Criminal history points | 0, 1, 2, 4, 7, 10, 13 |
| Final offense level | under 12, 12, 17, 22, 27, 32 |

Sort by `p` and keep the first eight. Those eight are `just_metrics_list` in `cases.csv`. The result is a ranking, not a calibrated probability.

The weights were chosen by testing on fiscal years 2022-2023, then checked once on 2024-2025.

## Check without AI

11,181 cases from fiscal years 2024-2025, 734 judges with at least 10 earlier cases. Share of each case's cited non-standard reasons caught by five picks, using data through 2023:

| Five picks | Caught |
|---|---|
| The same five for every case | 32% |
| Most cited by another judge in the same district | 30% |
| Most cited in the district for the guideline | 38% |
| Most cited by the judge | 40% |
| Groups above, no client facts | 41% |
| Full method | 45% |

All eight picks caught 60%. This check covers every non-standard reason, not only the 45 in AI test 1.

## AI test 1: judge's reasons

**Draw.** Cases had to pass the filters above, be from fiscal year 2024 or 2025, have at least one reason on the list of 45, have all five client facts recorded, have a judge with at least 10 earlier cases, and not have been used while building the tool. That left 10,453. They were sorted by `md5(ussc_id + "justmetrics-judge-1")`, and the first 200 were used in that order.

**The 45 reasons.** The non-standard reasons cited most often in below-range pleas from fiscal years 2012-2023, listed alphabetically. Cases with a few special enhancements (§924(c), §1028A, career offender, armed career criminal) were left out of that count. Some mean the same thing. `reason-list.csv` shows how they are counted, and picking two wordings of one reason earns credit once.

**Question.** `ask.py` holds the exact text. Both versions get the same question. The Just Metrics version gets one extra instruction, to use the tools before answering. It was allowed five tools: `get_guide`, `search_judges`, `get_mitigation_reasons`, `get_sentencing_outcomes` and `get_judge_summary`. It used `get_mitigation_reasons` in all 200 cases. The AI had no web access or other tools.

**Score.** For each case, the number of cited reasons on the list of 45 that are among the five picks. The headline is the total caught divided by the total cited, so a case with many reasons counts for more. The 95% intervals resample whole cases 5,000 times. Resampling by judge instead gives 9.3 to 17.7 points.

**Failures.** All 400 runs ended with an answer. The script tries a run once more if it returns nothing, and did not log whether that happened.

## AI test 2: sentencing statistics

**Cases.** The same 200, in the same order.

**Similar defendants.** Records from fiscal years 2012-2023 that match the test case on all of these:

| Fact | Commission field |
|---|---|
| Guideline | `GDLINEHI` |
| Final offense level | `XFOLSOR` |
| Criminal history category | `XCRHISSR` |
| Statutory mandatory minimum (blank counts as 0) | `STATMIN` |
| Career offender, armed career criminal | `CAROFFAP`, `ACCAP` |
| §1028A and §924(c) counts | `IS1028A`, `IS924C` |
| Sentencing Table range | `XMINSOR`, `XMAXSOR` |

They also need `DISPOSIT` = 1 (guilty plea), no reason code 19 (cooperation), and a known `SENTIMP` and `GLMIN`. That gives 104,993 past cases for the 161 different profiles among the 200. They are all in `past-cases.csv`.

**Below the range.** Each person is compared with their own minimum, `GLMIN`, which already reflects any statutory minimum, statutory maximum or consecutive term. For example, a statutory maximum below the table range lowers the minimum, so a sentence at that maximum is not below the range. What counts toward the minimum depends on the zone, as explained under "Below the minimum".

**Median sentence.** Prison plus alternatives (`ALTMO`), with probation alone counted as 0 and everything capped at 470 months.

**This defendant's own sentence.** Prison only, with no prison counted as 0 and everything capped at 470 months.

**Question.** `ask_statistics.py` holds the exact text. The Just Metrics version gets one extra instruction, to use the tools before answering. It was allowed nine tools: `get_guide`, `search_judges`, `list_districts`, `compute_guideline_range`, `get_sentencing_outcomes`, `get_district_baseline`, `get_judge_summary`, `get_judge_chapter_analysis` and `get_mitigation_reasons`. It used `get_sentencing_outcomes` in all 200 cases. It also asked for two tools that were not allowed, `lookup_statutes` (179 times) and `create_case` (4 times), and was refused. `tool_errors` counts those refusals, plus four judge lookups that failed.

**Score.** The distance between the AI's number and the correct one, averaged over cases. The 95% intervals resample cases 5,000 times.

**Failures.** All 400 runs ended with an answer.

## Not included

The full file of counts for each judge, and the code for the Just Metrics site. The formula above and the list for each of the 200 cases are complete.
