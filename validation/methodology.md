# How we checked the data

[Data checks](README.md) · [Yearly results](results-yearly.md) · [JSIN results](results-jsin.md) · [Code](check.py)

We ran two tests. Each compares the records behind Just Metrics with figures the U.S. Sentencing Commission publishes.

| | Yearly reports | JSIN |
|---|---|---|
| **What it is** | The Commission's yearly statistics for each part of the country | The Commission's online tool for judges, lawyers and probation officers |
| **What we compared** | 4,188 figures, fiscal years 2012 to 2025 | 108 figures: nine for each of 12 profiles, fiscal years 2021 to 2025 |
| **What counts as a match** | The same whole number | The same whole number |
| **Result** | All 4,188 match | 85 match, and the rest are close |

## Test 1: the yearly reports

**What we compared, for each of 14 years**

- People sentenced, guilty pleas and trials in each of the 94 federal districts
- Sentence types (prison, prison and alternatives, probation, fine), for the nation and the Third Circuit
- Average and median length, for the nation and the Third Circuit

The figures come from the Commission's [Statistical Information Packets](https://www.ussc.gov/research/data-reports/geography). [Copies are here](ussc-reports).

**The Commission's rules we followed**

- District counts leave out people with no plea or trial recorded.
- Through 2017, the reports give prison terms. From 2018, they give whole sentences, including alternatives such as home confinement.
- From 2018, life or anything over 470 months counts as 470.
- People whose sentence length was never recorded are left out of the averages.

**The below-range rate**

We also compared the national share of people sentenced below the guideline range. The Commission's rate comes from the yearly packets through 2017, and from Sourcebook Table 29 from 2018.

We did not expect an exact match. We compare each sentence with the person's own range. The Commission also uses the court's stated reasons and leaves out incomplete files. The widest gap in any year is 1.3 percentage points.

## Test 2: JSIN

[JSIN](https://jsin.ussc.gov) shows past sentences for people with the same guideline, offense level and criminal history. We copied its figures on December 30, 2026.

**How we chose the 12 profiles**

We picked them to cover different problems, not at random: low and high offense levels, probation cases, mandatory minimums, added two-year and firearm terms, life sentences, and very large and very small groups. We left out drug guidelines, because JSIN also asks for a primary drug and its groups are not the same as ours.

**JSIN's rules we followed**

- Five fiscal years, 2021 to 2025
- Pleas and trials together
- Cooperation cases left out only when the prison term was below the range

**Why five profiles differ**

We do not know for certain. They differ by 1 to 4 people, and by 1 month or 1 percentage point at most. Our yearly totals match the published ones, so JSIN may use a slightly revised copy of the data.

## Why you cannot repeat these checks through the MCP

The Just Metrics MCP (its AI connection) answers narrower questions than the Commission's reports, so its figures will not add up to theirs.

| | The Commission's figures | Just Metrics MCP |
|---|---|---|
| **Who is counted** | Yearly reports: everyone sentenced. JSIN: everyone with the same guideline, offense level and criminal history | People like one client: also the same mandatory minimum and special enhancements |
| **Pleas and trials** | JSIN counts them together | Kept separate |
| **Years** | Yearly reports: one year. JSIN: five years | Quick lookups: all years since 2012 together. Reports on a saved case: chosen years, or trends by year |

This makes the MCP's answers more useful for a client, but it means a difference from JSIN is expected and is not an error.

To repeat these checks you need the records themselves. You can build them from the Commission's [public datafiles](https://www.ussc.gov/research/datafiles/commission-datafiles), or ask us for access.

## Docket matching

1. **Cases.** We searched CourtListener for free New Jersey plea agreements that mention a guidelines offense level, and retrieved 401. We joined them to our matched cases by PACER case number, which gave 77 cases from fiscal years 2012 to 2025. We did the same for Colorado, which gave 380 agreements and 168 matched cases, and read 80 of those in a random order fixed in advance.
2. **Reading.** We recorded the guideline and agreed offense level from each agreement before looking at our own figures. In New Jersey, 74 gave a level. In Colorado, all 80 did, or gave a range that implies one, and 79 gave a criminal history category. Where an agreement gave alternatives, either one counted as agreeing.
3. **Comparing.** We compared them with the Commission's final guideline (`GDLINEHI`) and offense level (`XFOLSOR`). We reread the agreements that differed and corrected three guidelines and one level that we had first recorded wrongly or incompletely. In Colorado we reread the agreements with the largest or least expected differences. That added a guideline we had missed in two cases, and in one case the level before an agreed 16-level upward variance. Before those corrections, Colorado agreed on 75 of 78 guidelines and 56 of 78 levels. Two Colorado cases have no guideline or level in the Commission's data, because the only count was a firearm count with a fixed term.
4. **Chance.** We measured how often other New Jersey cases from the same year with the same prison term had the agreed level. It was about 12%. In Colorado it was about 11% for the level, 23% for the guideline, 28% for the criminal history category, 16% for the range and 4% for the guideline, level and category together.
5. **Judges.** We compared our judge with the initials in the case number printed on the agreement. Nationwide, we compared each sentencing date with the judge's dates of service in the Federal Judicial Center's biographical directory, allowing 30 days either way.

The [list of agreements](plea-agreements.md) links to each one on CourtListener. We left six out for privacy. They are still counted in the results.

**Ranges.** We looked up each agreement's offense level and criminal history category in the sentencing table and compared that range with the Commission's range before any mandatory minimum or maximum (`XMINSOR`, `XMAXSOR`). Nationwide, we made the same comparison for every record from 2012 to 2025 that has a level, a category and a range.

## What these tests do not show

- **How often the judge is right.** We know of [one kind of error](README.md#judge-matching-a-known-error) but have not measured the full rate. Check the docket before citing a case.
- **What the website or AI connection displays.** These tests check the records behind them. We [test the display separately](../DATA.md#checking-the-figures).
- **An outside opinion.** Just Metrics wrote and ran these tests.

## Check our work

- **Yearly figures:** compare any figure in [our results](results-yearly.md) with [the Commission's PDFs](ussc-reports).
- **JSIN figures:** enter a profile at [jsin.ussc.gov](https://jsin.ussc.gov) and compare it with [our results](results-jsin.md).
- **Code:** [check.py](check.py) runs both tests. It reads the Commission's figures from [published-yearly.json](published-yearly.json) and [published-jsin.json](published-jsin.json).
- **Records:** not included here. The Commission's public datafiles use the same variable names as the code.

## Research access

Academics and prospective partners can ask for access to repeat these checks or to test Just Metrics directly. Email adam@justmetrics.org and say what you would like to test.
