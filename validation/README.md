# Is the data behind Just Metrics right?

Lawyers may cite these figures in court, so we compared our records with figures the U.S. Sentencing Commission publishes.

| Compared with | Result |
|---|---|
| **The Commission's yearly reports**, 2012 to 2025 | **All 4,188 figures match exactly** |
| **The Commission's national below-range rate** | Within 1.3 percentage points every year |
| **JSIN**, the Commission's online tool | 7 of 12 profiles match on every figure. The other 5 differ by 1 to 4 people, and by 1 month or 1 percentage point at most |

Results are from January 2, 2027. Just Metrics wrote and ran these tests.

## See for yourself

- [Every yearly figure](results-yearly.md), the Commission's beside ours
- [Every JSIN figure](results-jsin.md), JSIN's beside ours
- [The Commission's own PDFs](ussc-reports), unchanged
- [How we checked](methodology.md): what we compared and which rules we followed
- [The code](check.py), and the published figures it reads: [yearly](published-yearly.json) and [JSIN](published-jsin.json)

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

## Can I repeat this through the MCP?

No. The Just Metrics MCP (its AI connection) answers narrower questions than the Commission's reports. It matches the mandatory minimum and special enhancements, separates pleas from trials, and combines all years since 2012. Its figures will not add up to the Commission's totals, and its answer for a client will often differ from JSIN's. [See the comparison](methodology.md#why-you-cannot-repeat-these-checks-through-the-mcp).

To repeat these checks you need the records themselves. You can build them from the Commission's [public datafiles](https://www.ussc.gov/research/datafiles/commission-datafiles), or ask us for access.

## What this does not show

- **Whether we matched the right judge.** The Commission does not name judges, so there is no published figure to compare with. See [how cases are matched to judges](../DATA.md).
- **What the website or AI connection displays.** These tests check the records behind them. We [test the display separately](../DATA.md#checking-the-figures).

## Research access

Academics and prospective partners can ask for access to repeat these checks or to test Just Metrics directly. Email adam@justmetrics.org and say what you would like to test.

[Back to the main page](../README.md)
