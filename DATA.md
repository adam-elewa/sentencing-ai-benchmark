# Where the data comes from and how we check it

This page covers Just Metrics itself: its sources, how cases are matched to judges, how often that works, and how the figures are tested. For the two AI tests, see the [README](README.md) and [METHOD.md](METHOD.md).

- [Sources](#sources)
- [How cases are matched to judges](#how-cases-are-matched-to-judges)
- [Match rates by offense and year](#match-rates-by-offense-and-year)
- [Checking the figures](#checking-the-figures)
- [How the sentencing rules are handled](#how-the-sentencing-rules-are-handled)
- [For AI products](#for-ai-products)

## Sources

National, circuit and district figures come straight from the Sentencing Commission's data. They include every case, whether or not we could identify the judge. The judge figures depend on our own matching.

| What you see | Where it comes from | Depends on our matching? |
|---|---|---|
| **National, circuit and district analysis** | U.S. Sentencing Commission individual records: sentences, guideline ranges, below-range rates, judges' stated reasons, trends, trial and plea differences, cooperation, demographics | No |
| **Trial conviction rates** | Federal Judicial Center court records | No |
| **Judge figures, case names, dockets and PACER links** | Commission records matched to public court records from the Federal Judicial Center, CourtListener and the Internet Archive | Yes |

## How cases are matched to judges

The Commission's file has the guideline calculation and the judge's reasons, but no name, docket number or judge. The Federal Judicial Center has a separate file with docket numbers, but no guideline information. The two files do not share an ID, so we match them on the facts that appear in both.

The method is based on [JUSTFAIR](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0241381), a peer-reviewed study (Ciocanel et al., *PLOS ONE*, 2020), with some changes. We ran it on all 14 fiscal years.

1. **Find possible matches.** The district, at least one statute and the exact prison term have to be the same. The sentencing date has to agree too, as far as the public data shows it.
2. **Break ties.** If more than one court record fits, we compare the fine, probation, supervised release, number of counts, and plea or trial.
3. **Keep only one-to-one matches.** If either record still has more than one possible match, it stays unmatched.
4. **Find the judge.** The docket shows the assigned judge, sometimes only by initials. We check those against the judges in that district. If the records conflict, the judge is left blank.

| Fiscal years 2012 to 2025 | Cases | Share |
|---|---:|---:|
| Federal sentencings | 970,083 | 100% |
| Matched to a court record | 482,383 | 50% |
| Matched to a judge | 303,137 | 31% |

### What we changed from the study

- We use a different prison figure. The study used the Commission's total sentence field (`SENTTOT`), which also counts time already served. We use the months of prison the judge ordered (`TOTPRISN`), because that is what the Federal Judicial Center's file records.
- The prison term has to match exactly. The study also accepts rounded terms.
- We use the fine and probation only to break ties. The study requires them to match.
- We also compare supervised release, number of counts, and plea or trial.

## Match rates by offense and year

We identified the judge in **43%** of cases outside immigration, or 48% without fiscal years 2019 and 2020. That includes 45% of firearms cases, 48% of fraud cases and 50% of robbery cases. Immigration cases are harder to match, at about 10%. With those included, the overall rate is 31%.

![Heat map of the percent of sentencings matched to a judge, by guideline and fiscal year. The same numbers are in the table below.](match-rates.svg)

The chart lists the 20 most common guidelines. \*Every guideline except the three immigration ones shown, leaving out records with none. The rates for 2019 and 2020 are low because CourtListener's records have gaps for those years.

<details>
<summary>The same numbers as a table</summary>

| Guideline | Offense | Cases | All years | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| §2D1.1 | Drug trafficking | 268,644 | 37 | 37 | 41 | 43 | 43 | 43 | 43 | 45 | 11 | 12 | 29 | 44 | 53 | 33 | 38 |
| §2K2.1 | Firearms | 98,460 | 45 | 55 | 56 | 57 | 58 | 58 | 56 | 54 | 3 | 9 | 42 | 55 | 63 | 33 | 36 |
| §2B1.1 | Fraud and theft | 86,916 | 48 | 52 | 53 | 53 | 53 | 54 | 57 | 46 | 8 | 13 | 40 | 56 | 62 | 51 | 52 |
| §2B3.1 | Robbery | 21,388 | 50 | 55 | 53 | 59 | 59 | 60 | 58 | 60 | 10 | 13 | 38 | 54 | 63 | 61 | 62 |
| §2G2.2 | Child pornography | 20,198 | 61 | 70 | 72 | 70 | 72 | 71 | 73 | 71 | 3 | 12 | 48 | 65 | 74 | 64 | 63 |
| §2S1.1 | Money laundering | 14,794 | 48 | 48 | 53 | 55 | 52 | 55 | 51 | 53 | 20 | 20 | 35 | 47 | 60 | 53 | 58 |
| §2G2.1 | Child pornography production | 7,216 | 59 | 67 | 68 | 68 | 71 | 72 | 68 | 67 | 5 | 12 | 45 | 63 | 74 | 67 | 67 |
| §2A2.2 | Aggravated assault | 5,981 | 54 | 63 | 65 | 62 | 60 | 63 | 69 | 67 | 7 | 12 | 46 | 59 | 69 | 49 | 55 |
| §2A3.5 | Sex offender registration | 5,260 | 58 | 67 | 70 | 69 | 68 | 65 | 69 | 64 | 1 | 7 | 61 | 65 | 73 | 48 | 55 |
| §2D1.2 | Drugs near schools or minors | 5,189 | 28 | 22 | 25 | 28 | 21 | 29 | 40 | 49 | 14 | 14 | 36 | 48 | 45 | 28 | 31 |
| §2G1.3 | Sex crimes involving minors | 5,187 | 59 | 68 | 69 | 68 | 69 | 72 | 65 | 64 | 5 | 15 | 42 | 64 | 69 | 71 | 72 |
| §2T1.1 | Tax evasion | 4,965 | 36 | 37 | 39 | 39 | 40 | 46 | 42 | 30 | 4 | 9 | 33 | 35 | 42 | 44 | 45 |
| §2P1.1 | Escape | 3,783 | 55 | 58 | 59 | 58 | 59 | 60 | 58 | 60 | 2 | 17 | 57 | 68 | 76 | 61 | 70 |
| §2X4.1 | Misprision of a felony | 3,640 | 45 | 53 | 54 | 53 | 48 | 48 | 46 | 40 | 15 | 12 | 41 | 56 | 62 | 41 | 49 |
| §2A1.1 | First-degree murder | 3,436 | 46 | 46 | 45 | 51 | 48 | 48 | 47 | 57 | 34 | 34 | 38 | 42 | 55 | 47 | 53 |
| §2B5.1 | Counterfeiting | 3,261 | 53 | 60 | 63 | 59 | 55 | 56 | 58 | 55 | 7 | 11 | 47 | 66 | 79 | 65 | 70 |
| §2C1.1 | Bribery | 3,239 | 49 | 51 | 50 | 53 | 46 | 64 | 60 | 54 | 11 | 17 | 32 | 54 | 67 | 56 | 50 |
| §2L1.2 | Illegal reentry | 229,456 | 9 | 14 | 14 | 13 | 13 | 11 | 11 | 10 | 0 | 3 | 12 | 13 | 14 | 6 | 4 |
| §2L1.1 | Migrant smuggling | 44,650 | 12 | 22 | 21 | 20 | 20 | 15 | 15 | 13 | 1 | 4 | 11 | 16 | 16 | 5 | 6 |
| §2L2.2 | Immigration document fraud | 11,081 | 21 | 23 | 24 | 25 | 28 | 29 | 29 | 19 | 1 | 10 | 23 | 22 | 28 | 21 | 23 |
|  | All except immigration\* | 616,351 | 43 | 46 | 49 | 50 | 50 | 50 | 50 | 49 | 9 | 12 | 36 | 51 | 58 | 42 | 45 |
|  | No guideline recorded | 68,545 | 12 | 10 | 10 | 12 | 11 | 12 | 16 | 14 | 1 | 6 | 21 | 28 | 30 | 13 | 7 |
|  | Every sentencing | 970,083 | 31 | 34 | 35 | 37 | 37 | 37 | 37 | 34 | 5 | 8 | 29 | 40 | 45 | 30 | 29 |

</details>

## Checking the figures

Lawyers may cite these numbers in court, so we test them. The tests calculate each answer separately from the raw records, then compare it with what the website, the PDF reports and the AI connection show.

| Checked against | Coverage | Result |
|---|---|---|
| **The Commission's published yearly reports** | Pleas and trials in all 94 districts for 14 years, plus sentence types and lengths | All 4,188 figures match exactly |
| **JSIN, the Commission's online tool** | 12 offense profiles, using JSIN's own rules | 7 match on every figure. 5 differ by 1 to 4 people, and by a month at most |
| **Our own raw records** | 17 sample cases on the web page, in the PDF and through the AI connection | All 23,445 checks pass |

The code, method and every figure for the first two checks are in [`validation/`](validation/README.md). Those results are from January 2, 2027, and the third is from December 31, 2026. These are our own tests, not an outside audit.

They do not measure how often the judge is right. The JUSTFAIR authors checked 157 of their matches and had the right judge in 154. We have not measured a full rate for ours. We do know that some cases list a judge who took over after sentencing, so look at the docket before citing a case. See [what we found](validation/README.md#judge-matching-a-known-error).

## How the sentencing rules are handled

- **Sentencing zones.** In Zone D, only prison time counts toward the guideline minimum. In Zones B and C, home or community confinement can count too. In Zone A, no variance is measured. Below-range rates are calculated by zone.
- **Sentence length.** There are two figures. One covers everyone and counts probation as zero. The other covers only people sent to prison.
- **Cooperators.** Cases with a §5K1.1 motion are analyzed separately, because they usually get lower sentences.
- **Life sentences.** These count as 470 months, following Commission guidance.
- **Judges' reasons.** The Commission records these as codes. We group the ones that mean the same thing and leave out the ones that appear in almost every case.

## For AI products

AI products can use the same data as the website through an MCP server. MCP is an open standard for connecting AI models to outside tools.

There are 20 tools for looking up statistics, judges, judges' reasons, individual cases and reports. A partner uses one key on its own server, and its users do not need a Just Metrics account.

| A user can ask | What comes back |
|---|---|
| "How often do drug sentences in the Northern District of Illinois fall below the range, and why?" | The district's rate for that guideline and the reasons judges gave |
| "What do people like my client usually get?" | Similar cases compared nationally, in the circuit and in the district |
| "Find me comparable cases I can cite." | Individual cases with name, docket, PACER link, sentence and reasons, where a match exists |
| "Make me a report for my sentencing submission." | A PDF report, opened from a private link that expires |

- If the user leaves out something important, like the offense level, the AI is told to show what it can and ask for the rest.
- Every answer about a judge says that the judge was found by matching and that not all of the judge's cases are included.
- If some of the data cannot be loaded, the AI gets an error, not a partial count.
- Cooperators' names and dockets are withheld, and reasons involving health or personal history are hidden on individual cases.
