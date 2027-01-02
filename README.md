# Just Metrics: methods, data and test results

[Just Metrics](https://justmetrics.adamelewa.com) provides federal sentencing statistics, including figures by judge, to lawyers and the AI tools they use. This repository explains how it works, checks its data against the Sentencing Commission's published figures, and tests whether it helps an AI with federal sentencing.

| Question | Result | Details |
|---|---|---|
| **Is the data right?** | All 4,188 figures we compared with the Commission's yearly reports match exactly | [Data checks](validation/README.md) |
| **Are cases matched to the right docket?** | We checked 157 cases against their plea agreements. The guideline agreed in 147 of the 150 we could compare, and we found no sign of a wrong match | [Docket matching](validation/README.md#docket-matching) |
| **Is the judge right?** | Usually, but not always. Our judge agreed with the judge's initials on the plea agreement in 95 of 106 cases. The main known cause of error is a case reassigned to a new judge | [Judge matching](validation/README.md#judge-matching-a-known-error) |
| **Does it help AI predict a judge's reasons?** | The AI caught 51% of the reasons judges cited, up from 38% without Just Metrics | [Test 1](#1-judges-reasons) |
| **Does it help AI get sentencing statistics right?** | The AI's average miss on the below-range rate fell from 8.8 points to zero | [Test 2](#2-sentencing-statistics) |

Just Metrics did not clearly help the AI predict an individual defendant's sentence. See [Test 2](#2-sentencing-statistics) and [Limits](#limits).

**How we match dockets and judges.** The Commission's data does not include the docket number or the judge. We match its records to public court dockets, and take the judge from the docket. The method is based on [JUSTFAIR](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0241381), a peer-reviewed study whose authors checked 157 of their own matches and had the right judge in 154.

**How we tested it.** We read [public plea agreements](validation/plea-agreements.md) from New Jersey and Colorado and compared them with our records. That supports the docket matching. It is too small a test to give an accuracy rate for judges nationwide, which would take a large and costly review of PACER. So treat a judge's figures as a general direction, and check the docket before relying on a single case.

**Read more**

- [Data checks](validation/README.md): our figures beside the Commission's, with its PDFs and our code
- [DATA.md](DATA.md): where the data comes from, how cases are matched to judges, and match rates by offense and year
- [METHOD.md](METHOD.md): how the AI tests were run and scored, and the formula behind the list of judges' reasons
- [RULES.md](RULES.md): the rules for both AI tests

## Is the data right?

We compared our records with figures the Sentencing Commission publishes.

| Compared with | Result |
|---|---|
| The Commission's yearly reports, 2012 to 2025 | All 4,188 figures match exactly |
| JSIN, the Commission's online tool | 7 of 12 profiles match on every figure. The other 5 differ by 1 to 4 people, and by 1 month or 1 percentage point at most |
| The sentencing table | 949,539 of our 950,895 guideline ranges (99.9%) are the range the table gives |
| Public plea agreements, 157 New Jersey and Colorado cases | Guideline agrees in 147 of 150, offense level in 117 of 152 |

**[See the data checks](validation/README.md)**, with every figure, the Commission's PDFs and our code. They also cover [a known error in judge matching](validation/README.md#judge-matching-a-known-error).

## The AI tests

Both tests use the same 200 real cases. In each one, we asked the same AI the same questions twice: once alone, and once with Just Metrics.

1. **Judge's reasons.** Which reasons will this judge cite for going below the guideline range?
2. **Sentencing statistics.** What usually happens to people with this client's profile?

## AI test results

### 1. Judge's reasons

When a federal judge sentences below the range, the court records the reasons. Some are the standard § 3553(a) factors that come up in nearly every case. This test is about the others, such as remorse, family ties or lack of youthful guidance. The AI picked five, and we compared them with the reasons recorded in that case.

| 200 cases, 650 cited reasons | AI alone | AI with Just Metrics |
|---|---|---|
| Cited reasons caught | 244 (37.5%) | 331 (50.9%) |
| Cases with at least one right | 140 | 166 |
| Cost per case | $0.016 | $0.089 |

The difference is 13.4 percentage points (95% interval: 9.4 to 17.6). Just Metrics did better in 88 cases, worse in 26, and tied in 86.

| The 15 reasons cited most | Cited | AI alone caught | With Just Metrics |
|---|---:|---:|---:|
| Avoiding sentencing disparities | 59 | 8 | **52** |
| Family ties and responsibilities | 54 | 42 | 41 |
| Lack of guidance as a youth | 41 | 6 | **22** |
| Age | 39 | 32 | 27 |
| Acceptance of responsibility | 37 | 19 | 20 |
| Criminal history issues | 36 | 22 | 26 |
| Mental and emotional conditions | 35 | 18 | 13 |
| Drug or alcohol dependence | 34 | 24 | 20 |
| Employment record | 33 | 18 | 17 |
| Remorse | 32 | 2 | **16** |
| Role in the offense | 30 | 3 | **12** |
| Rehabilitation before sentencing | 28 | 4 | **13** |
| General mitigating circumstances (§5K2.0) | 28 | 2 | **16** |
| Physical condition | 22 | 11 | 5 |
| Conduct on release | 21 | 14 | 5 |

Gains of five or more are in bold. The gains come from less obvious reasons. With Just Metrics, the AI did worse on physical condition and conduct on release. It also relied heavily on disparity, picking it in 141 of the 200 cases.

### 2. Sentencing statistics

The AI gave three numbers for each case. This is how far off they were on average.

| Average miss | Cases | AI alone | AI with Just Metrics |
|---|---|---|---|
| Percent of similar defendants sentenced below the range | 178 | 8.8 points | 0.0 points |
| Median sentence of similar defendants | 178 | 11.4 months | 0.0 months |
| This defendant's own sentence | 200 | 22.4 months | 20.6 months |
| Cost per case | 200 | $0.016 | $0.127 |

- **Similar defendants:** the AI alone was off by 10 points or more on the below-range rate in 64 of 178 cases. With Just Metrics it was within 1 point in all of them. A few very long sentences pull up the average miss on the median. In the middle case, the AI alone was off by 4 months.
- **An example:** a firearms case in Indiana (§2K2.1, offense level 27, criminal history category V, no mandatory minimum, range of 120 to 150 months). Of 271 similar defendants, 56% were sentenced below the range and the median sentence was 108 months. The AI alone said 47% and 120 months. With Just Metrics it gave the correct figures. We chose this case because its misses were closest to the average.
- **This defendant's own sentence:** no clear gain. The 1.8-month difference could be chance (95% interval: 4.4 months better to 0.9 months worse).

## How the AI tests worked

- **Cases:** guilty pleas from fiscal years 2024-2025, sentenced below the range, with no cooperation motion and no immigration cases. The judge had to have at least 10 earlier matched cases. The 200 were drawn from 10,453 eligible cases by a fixed formula, which `score.py` checks.
- **What the AI was told:** judge, court, guideline, offense level, criminal history, age, dependents, and whether the client was detained. The statistics test also gave the guideline range, mandatory minimum and special enhancements. Both versions always got the same facts.
- **Reasons to choose from:** the 45 non-standard reasons cited most often in fiscal years 2012-2023.
- **Similar defendants:** same guideline, offense level, criminal history category, mandatory minimum and special enhancements, with a guilty plea and no cooperation, anywhere in the country in fiscal years 2012-2023. In 178 of the 200 cases there were at least 10.
- **Correct answers for the statistics:** worked out from the Sentencing Commission's records by separate code, not through Just Metrics. Each person is measured against their own guideline range, after any statutory minimum or maximum.
- **Just Metrics data:** stopped at fiscal year 2023, so it held none of the test cases.
- **Model:** Claude Opus 5.6, run December 31, 2026 and January 1, 2027.

The full rules are in [RULES.md](RULES.md). [METHOD.md](METHOD.md) has the filters, the formula behind the Just Metrics list of reasons, and how the scoring works.

## Check the AI tests yourself

`python3 score.py` recomputes the figures above in under a minute, including the correct answers for the statistics test. It needs only Python 3.

`python3 ask.py ai_alone 1 5` asks the first five questions about reasons again. `python3 ask_statistics.py ai_alone 1 5` does the same for the statistics. Both need Claude Code and use your own plan. AI answers vary a little between runs.

| File | What it holds |
|---|---|
| `data/cases.csv` | The 200 cases, the reasons cited, and the Just Metrics list for each |
| `data/answers.csv` | The 400 AI answers about reasons, with cost and tools used |
| `data/reason-list.csv` | The 45 reasons, and which wordings count as the same reason |
| `data/eligible-ids.txt` | IDs of every eligible case, to check the draw |
| `data/statistics-cases.csv` | Guideline facts and the sentence for the same 200 cases |
| `data/statistics-answers.csv` | The 400 AI answers about statistics, with cost and tools used |
| `data/past-cases.csv` | The 104,993 similar past cases behind the correct answers |

## Try it with Just Metrics

To connect your own AI assistant and test it, follow the setup steps at **https://justmetrics.org/mcp**. They cover Claude, Claude Code, ChatGPT and other apps that support MCP.

A free account covers the sentencing statistics. The tool behind the judge's reasons test, `get_mitigation_reasons`, needs a subscription.

To run the scripts here with Just Metrics, set `JUSTMETRICS_MCP_URL` to `https://justmetrics.org/api/mcp` and `JUSTMETRICS_MCP_KEY` to the personal key from your account page. Then use `with_just_metrics` in place of `ai_alone`.

Your results will not match ours exactly. The live service has data through fiscal year 2025, which includes these 200 cases. Our tests used a copy that stopped at fiscal year 2023.

## Research access

Academics and prospective partners can ask for access to test Just Metrics directly, including a version that hides data after fiscal year 2023, as in our tests. Email adam@justmetrics.org and say what you would like to test.

## Limits

- Neither AI test shows that using Just Metrics leads to lower sentences or better submissions.
- Just Metrics is a lookup tool, so near-zero misses on the statistics are what it should produce. They show that its figures match the Commission's records and that the AI passes them on correctly.
- Every test case ended below the range with at least one listed reason. The tests do not predict whether a judge will go below.
- The Sentencing Commission does not name the judge. Just Metrics infers the judge from public court records, so some matches are wrong. [See the known error](validation/README.md#judge-matching-a-known-error). The statistics on similar defendants do not depend on those matches.
- In five cases the judge was not in the Just Metrics lookup, so the AI had only district and national figures.
- The list of 45 covers 650 of the 702 non-standard reasons cited in these cases. The other 52 were not scored.
- On reasons, the AI mostly passed along what Just Metrics gave it. The tool's own first five, with no AI, caught 50.8%.
- The AI sometimes asked for Just Metrics tools that the tests did not allow. Those requests were refused.
- Just Metrics designed and ran all of these tests. The AI tests used one AI model.
- We tested a copy of Just Metrics with data only through fiscal year 2023, so it could not look up the answers. The live service includes those cases, so results on it will differ.

## Privacy

Case data comes from the U.S. Sentencing Commission's public files, plus the judge matched by Just Metrics for the 200 test cases. `ussc_id` is the Commission's own record number. Defendant names, case names, docket numbers and PACER links are not included.

We did not use cases where the government filed a cooperation motion (§5K1.1). In 11 of the 200 cases, the court gave credit for cooperation without a motion. To protect those defendants, the judge and court are marked `withheld` in `cases.csv`. The AI was given both during the tests, and the scores are unchanged. `ask.py` and `ask_statistics.py` skip those 11 cases.

## About

Just Metrics was built by [Adam Elewa](https://www.adamelewa.com), a federal criminal defense lawyer. He has practiced for twelve years, is on the CJA panel, and teaches computer crime and constitutional law at Stevens Institute of Technology. He also built [Marshal](https://marshal.adamelewa.com), an open-source tool that lets AI search and review case discovery.

If you build software for lawyers, you can add Just Metrics to your product. See [Just Metrics for partners](https://justmetrics.adamelewa.com/partners/). For questions, or for the full partner guide, email adam@justmetrics.org.

## License

Reuse is fine with credit to Just Metrics. See [LICENSE.md](LICENSE.md).
