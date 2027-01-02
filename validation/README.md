# Is the data behind Just Metrics right?

Lawyers may cite these figures in court, so we compared our records with figures the U.S. Sentencing Commission publishes.

| Compared with | Result |
|---|---|
| **The Commission's yearly reports**, 2012 to 2025 | **All 4,188 figures match exactly** |
| **The Commission's national below-range rate** | Within 1.3 percentage points every year |
| **JSIN**, the Commission's online tool | 7 of 12 profiles match on every figure. The other 5 differ by 1 to 4 people, and by 1 month or 1 percentage point at most |
| **The sentencing table** | 949,539 of our 950,895 guideline ranges (99.9%) are the range the table gives for that offense level and criminal history |
| **Public plea agreements**, 157 New Jersey and Colorado cases | Guideline agrees in 147 of 150, offense level in 117 of 152. No sign of a case matched to the wrong docket |

Results are from January 2, 2027. Just Metrics wrote and ran these tests.

## See for yourself

- [Every yearly figure](results-yearly.md), the Commission's beside ours
- [Every JSIN figure](results-jsin.md), JSIN's beside ours
- [The Commission's own PDFs](ussc-reports), unchanged
- [How we checked](methodology.md): what we compared and which rules we followed
- [How we checked dockets](methodology.md#docket-matching), using plea agreements
- [The plea agreements](plea-agreements.md), with links to CourtListener
- [The code](check.py) for the yearly and JSIN checks, and the published figures it reads: [yearly](published-yearly.json) and [JSIN](published-jsin.json)

## Yearly reports

For each year, we compared people sentenced, pleas and trials in all 94 federal districts. We also compared sentence types and average and median length, for the nation and the Third Circuit.

The below-range rate is the national share of people sentenced below the guideline range. It should be close, not equal: the Commission also uses the court's stated reasons and leaves out incomplete files.

| Fiscal year | People | Figures that match | Below range: Commission | Below range: ours | Source |
|---|---:|---:|---:|---:|---|
| 2012 | 84,173 | 298 of 298 | 45.6% | 45.4% | [Packet](ussc-reports/2012-third-circuit-packet.pdf) |
| 2013 | 80,035 | 298 of 298 | 46.7% | 46.4% | [Packet](ussc-reports/2013-third-circuit-packet.pdf) |
| 2014 | 75,836 | 298 of 298 | 51.8% | 51.1% | [Packet](ussc-reports/2014-third-circuit-packet.pdf) |
| 2015 | 71,003 | 298 of 298 | 50.5% | 49.3% | [Packet](ussc-reports/2015-third-circuit-packet.pdf) |
| 2016 | 67,742 | 298 of 298 | 49.0% | 49.1% | [Packet](ussc-reports/2016-third-circuit-packet.pdf) |
| 2017 | 66,873 | 298 of 298 | 47.9% | 48.0% | [Packet](ussc-reports/2017-third-circuit-packet.pdf) |
| 2018 | 69,425 | 300 of 300 | 46.4% | 46.5% | [Packet](ussc-reports/2018-third-circuit-packet.pdf) · [Table 29](ussc-reports/2018-table-29.pdf) |
| 2019 | 76,538 | 300 of 300 | 46.2% | 46.7% | [Packet](ussc-reports/2019-third-circuit-packet.pdf) · [Table 29](ussc-reports/2019-table-29.pdf) |
| 2020 | 64,565 | 300 of 300 | 47.4% | 48.4% | [Packet](ussc-reports/2020-third-circuit-packet.pdf) · [Table 29](ussc-reports/2020-table-29.pdf) |
| 2021 | 57,287 | 300 of 300 | 54.5% | 55.2% | [Packet](ussc-reports/2021-third-circuit-packet.pdf) · [Table 29](ussc-reports/2021-table-29.pdf) |
| 2022 | 64,142 | 300 of 300 | 55.2% | 55.6% | [Packet](ussc-reports/2022-third-circuit-packet.pdf) · [Table 29](ussc-reports/2022-table-29.pdf) |
| 2023 | 64,124 | 300 of 300 | 54.1% | 54.6% | [Packet](ussc-reports/2023-third-circuit-packet.pdf) · [Table 29](ussc-reports/2023-table-29.pdf) |
| 2024 | 61,678 | 300 of 300 | 50.3% | 51.2% | [Packet](ussc-reports/2024-third-circuit-packet.pdf) · [Table 29](ussc-reports/2024-table-29.pdf) |
| 2025 | 66,662 | 300 of 300 | 43.8% | 44.4% | [Packet](ussc-reports/2025-third-circuit-packet.pdf) · [Table 29](ussc-reports/2025-table-29.pdf) |

## JSIN

[JSIN](https://jsin.ussc.gov) shows past sentences for people with the same guideline, offense level and criminal history. We compared nine figures for each of 12 profiles, using JSIN's rules and fiscal years 2021 to 2025. Each pair below is JSIN's figure, then ours.

| Profile | People | Average sentence, months | Median sentence, months | Figures that match |
|---|---:|---:|---:|---:|
| Fraud, prison range | 317 / 317 | 25 / 25 | 26 / 26 | **9 of 9** |
| Fraud, range that allows part prison and part home confinement | 700 / 701 | 5 / 5 | 3 / 3 | 6 of 9 |
| Fraud, range that allows probation | 674 / 674 | 1 / 1 | 0 / 0 | **9 of 9** |
| Fraud with an added two-year term for identity theft (18 U.S.C. 1028A) | 25 / 25 | 36 / 36 | 36 / 36 | **9 of 9** |
| Firearm possession, higher criminal history | 1,008 / 1,007 | 55 / 56 | 57 / 57 | 4 of 9 |
| Robbery, no added firearm term | 65 / 65 | 51 / 51 | 51 / 51 | **9 of 9** |
| Robbery with an added firearm term (18 U.S.C. 924(c)) | 99 / 99 | 106 / 106 | 102 / 102 | **9 of 9** |
| Child sexual abuse images, with and without a mandatory minimum | 810 / 810 | 56 / 56 | 60 / 60 | **9 of 9** |
| Illegal reentry, a very large group | 5,801 / 5,805 | 10 / 10 | 10 / 10 | 5 of 9 |
| Tax | 183 / 183 | 8 / 8 | 6 / 6 | **9 of 9** |
| Money laundering | 204 / 202 | 31 / 31 | 36 / 36 | 4 of 9 |
| Murder, life sentences counted as 470 months | 131 / 130 | 414 / 415 | 470 / 470 | 3 of 9 |

We do not know for certain why five differ. Our yearly totals match the published ones, so JSIN may use a slightly revised copy of the data.

## Docket matching

The Commission's records have no names or docket numbers, so we [match them to court dockets](../DATA.md#how-cases-are-matched-to-judges). To test the matching, we read public plea agreements from New Jersey and Colorado, where they often state the guideline and offense level. Colorado's also estimate the criminal history category. Our matching does not use any of these, so they are an independent check.

The guideline range matters most, because it is what a below-range sentence is measured against. It comes from the offense level and the criminal history category, so it agrees only when both do.

| Agrees with the plea agreement | New Jersey, 77 cases | Colorado, 80 cases | If the matches were wrong |
|---|---:|---:|---:|
| **Guideline range** | Not compared | **55 of 77 (71%)** | About 16% |
| Guideline | 70 of 72 | 77 of 78 | About 23% (Colorado) |
| Offense level | 60 of 74 (81%) | 57 of 78 (73%) | 11% to 12% |
| Criminal history category | Not compared | 70 of 79 (89%) | About 28% |
| Guideline, level and history together | Not compared | 51 of 77 (66%) | About 4% |

- **The 22 range differences are not 22 errors.** An agreement gives the lawyers' estimate before sentencing. Our range is the one the Commission recorded afterward.
- **New Jersey ranges** are not compared, because those agreements usually leave the criminal history category open.
- **The three guideline differences** are between closely related guidelines, such as drug offenses and drug offenses near a school.
- **The 35 level differences** all have the same or a related guideline. An agreement is an estimate, and the court can find a different level. We could explain some of the differences from our records, but not all.
- **The nine criminal history differences** are one or two categories apart. Colorado agreements say the category is tentative until the court reviews the defendant's record.
- **No Colorado case differed on guideline, level and history at once.**

**[See the agreements](plea-agreements.md)**, with a link to each one on CourtListener.

This covers two districts, and only guilty pleas with a public agreement. It is not a national accuracy rate.

## Judge matching: a known error

**The judge on the docket is not always the judge who imposed the sentence.** When a case is reassigned, the docket can show the new judge, and our records can pick that up.

- **Nationwide:** in about 2,500 of 296,000 cases we could check (0.9%), the judge we list was not serving on that court on the sentencing date. Most look like reassignments. About 250 are two judges with the same name.
- **In the New Jersey cases:** the judge agreed with the initials on the plea agreement in 64 of 74. Seven were wrong by date. The other three may have been reassigned before sentencing.
- **In the Colorado cases:** the initials could be read in 32 agreements, and the judge agreed in 31.
- **The true rate is probably higher than 0.9%.** Dates cannot catch a case that moved between two judges who were both serving.
- **Newer judges are affected most,** because they take over older cases. For a recently appointed judge, a large share of the cases can be someone else's.

The [JUSTFAIR](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0241381) study, which our method is based on, met a similar problem. It had the right judge in 154 of 157 cases it checked, and in all three errors another judge had become involved after sentencing.

Measuring this properly would take a large and costly review of PACER dockets, which we have not done. Until then:

- **Always check the docket** before citing a case or saying who imposed a sentence.
- **Treat a judge's figures as a general direction, not an exact record.** Be most careful with new judges and small numbers of cases.

National, circuit and district figures do not use the judge and are not affected.

## Can I repeat this through the MCP?

No. The Just Metrics MCP (its AI connection) answers narrower questions than the Commission's reports. It matches the mandatory minimum and special enhancements, and separates pleas from trials. Its quick lookups combine all years since 2012. Reports on a saved case can be limited to chosen years or show trends by year, but only for that client’s profile. Its figures will not add up to the Commission's totals, and its answer for a client will often differ from JSIN's. [See the comparison](methodology.md#why-you-cannot-repeat-these-checks-through-the-mcp).

To repeat the yearly and JSIN checks you need the records themselves. You can build them from the Commission's [public datafiles](https://www.ussc.gov/research/datafiles/commission-datafiles), or ask us for access.

## What this does not show

- **How often the judge is right.** We know of [one kind of error](#judge-matching-a-known-error) but have not measured the full rate.
- **What the website or AI connection displays.** These tests check the records behind them. We [test the display separately](../DATA.md#checking-the-figures).

## Research access

Academics and prospective partners can ask for access to repeat these checks or to test Just Metrics directly. Email adam@justmetrics.org and say what you would like to test.

[Back to the main page](../README.md)
