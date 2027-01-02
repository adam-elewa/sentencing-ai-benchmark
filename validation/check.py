"""Compare the records behind Just Metrics with figures published by the U.S. Sentencing Commission.

    python3 check.py yearly RECORDS_FOLDER > results-yearly.md     the Commission's yearly reports
    python3 check.py jsin RECORDS_FOLDER > results-jsin.md         JSIN, the Commission's online tool

RECORDS_FOLDER holds one CSV per fiscal year (2012.csv ... 2025.csv), one row per person sentenced, using the
Commission's own variable names. COOP is 1 if any reason code (REAS1, REAS2, ...) is 19, a cooperation motion.
The records are not included here. Needs only Python 3.
"""
import csv, json, statistics, sys
from pathlib import Path

HERE = Path(__file__).parent
LIFE = 470  # the Commission counts life, and anything longer than 470 months, as 470
THIRD_CIRCUIT = 3


def load(folder, year):
    with open(Path(folder) / f"{year}.csv", newline="") as f:
        return [{k: None if v == "" else v if k == "GDLINEHI" else float(v) for k, v in r.items()} for r in csv.DictReader(f)]


def rounded(x):
    return int(x + 0.5 + 1e-9)


def capped(months):
    return min(months or 0, LIFE)


def whole_sentence(r):
    """Prison plus alternatives such as home confinement."""
    return min(capped(r["SENTTOT"]) + capped(r["ALTMO"]), LIFE)


def length_unknown(r):
    """Sent to prison, but the length was never recorded."""
    return r["SENTIMP"] in (1, 2) and r["SENTTOT"] is None


# Highest month of the guideline range by offense level, for criminal history I to VI. Level 14 and up is always Zone D.
RANGE_TOP = {1: [6, 6, 6, 6, 6, 6], 2: [6, 6, 6, 6, 6, 7], 3: [6, 6, 6, 6, 8, 9], 4: [6, 6, 6, 8, 10, 12], 5: [6, 6, 7, 10, 12, 15],
             6: [6, 7, 8, 12, 15, 18], 7: [6, 8, 10, 14, 18, 21], 8: [6, 10, 12, 16, 21, 24], 9: [10, 12, 14, 18, 24, 27],
             10: [12, 14, 16, 21, 27, 30], 11: [14, 16, 18, 24, 30, 33], 12: [16, 18, 21, 27, 33, 37], 13: [18, 21, 24, 30, 37, 41]}


def zone(r):
    level, history = r["XFOLSOR"], r["XCRHISSR"]
    if history is None and r["TOTCHPTS"] == 0:
        history = 1
    if level is None:
        return None
    if level >= 14:
        return "D"
    if level < 1 or not history:
        return None
    top = RANGE_TOP[int(level)][int(history) - 1]
    return "A" if top <= 6 else "B" if top <= 15 else "C" if top <= 18 else "D"


def below_range(r):
    """Below the person's own range, GLMIN, which already reflects statutory limits. Zone A allows probation, so never below."""
    z, low, prison = zone(r), capped(r["GLMIN"]), capped(r["SENTTOT"])
    if z == "B":
        return whole_sentence(r) < low
    if z == "C":
        return prison < low / 2 or whole_sentence(r) < low
    return z == "D" and prison < low


def yearly(folder):
    published = json.loads((HERE / "published-yearly.json").read_text())
    districts = published["district_codes"]
    lines, rates, total, same = [], [], 0, 0

    for year, p in published["years"].items():
        rows = load(folder, year)
        before = total, same
        by_scope, by_place = [], []

        def compare(theirs, ours):
            nonlocal total, same
            total += 1
            same += ours == theirs
            return f"{theirs:,} | {ours:,}" if ours == theirs else f"{theirs:,} | **{ours:,} (different)**"

        by_district = {}
        for r in rows:
            if (r["DISPOSIT"] or 0) >= 1:  # the published table leaves out people with no plea or trial recorded
                n = by_district.setdefault(r["DISTRICT"], [0, 0, 0])
                n[0] += 1
                n[1 if r["DISPOSIT"] <= 2 else 2] += 1
        for name, theirs in p["districts"].items():
            ours = by_district.get(districts[name], [0, 0, 0])
            by_place.append(f"| {name} | " + " | ".join(compare(t, o) for t, o in zip(theirs, ours)) + " |")

        for scope, title, group in [("national", "Nation", rows), ("circuit", "Third Circuit", [r for r in rows if r["MONCIRC"] == THIRD_CIRCUIT])]:
            theirs = p["types"][scope]
            kinds = [(1, "prison only"), (2, "prison and alternatives"), (3, "probation and alternatives"), (4, "probation only"), (0, "fine only")][: len(theirs) - 1]
            counts = [sum(r["SENTIMP"] == k for r in group) for k, _ in kinds]
            by_scope.append(f"| {title} | People with a sentence type | {compare(theirs[0], sum(counts))} |")
            for (_, name), want, got in zip(kinds, theirs[1:], counts):
                by_scope.append(f"| {title} | {name.capitalize()} | {compare(want, got)} |")
            # Through 2017 the report gives prison terms, with no 470-month limit. From 2018 it gives whole sentences.
            kind = p["length"]["kind"]
            if kind == "imprisonment":
                months = [r["SENTTOT"] for r in group if r["SENTTOT"] is not None]
            else:
                months = [whole_sentence(r) for r in group if r["SENTIMP"] is not None and not (length_unknown(r) and not (r["ALTMO"] or 0) > 0)]
            mean, median, people = p["length"][scope]
            by_scope.append(f"| {title} | People with a length recorded | {compare(people, len(months))} |")
            by_scope.append(f"| {title} | Average {kind}, months | {compare(mean, rounded(statistics.fmean(months)))} |")
            by_scope.append(f"| {title} | Median {kind}, months | {compare(median, rounded(statistics.median(months)))} |")

        lines += [f"\n## Fiscal year {year}\n", f"{len(rows):,} people. **{same - before[1]} of {total - before[0]} figures match.** [The Commission's report](ussc-reports/{year}-third-circuit-packet.pdf)\n",
                  "<details>\n<summary>Sentence types and lengths</summary>\n", "| Area | Figure | Commission | Ours |\n|---|---|---:|---:|", *by_scope, "\n</details>\n",
                  "<details>\n<summary>People, pleas and trials in all 94 districts</summary>\n",
                  "| District | People: Commission | Ours | Pleas: Commission | Ours | Trials: Commission | Ours |\n|---|---:|---:|---:|---:|---:|---:|", *by_place, "\n</details>"]

        people, within, above = p["range"]
        ranged = [r for r in rows if r["GLMIN"] is not None]
        rates.append((year, 100 * (people - within - above) / people, 100 * sum(map(below_range, ranged)) / len(ranged)))

    print("# Yearly reports: every figure\n")
    print(f"**{same:,} of {total:,} figures match exactly.** Open a year to see the Commission's figures beside ours.\n")
    print("[Data checks](README.md) · [How we checked](methodology.md) · [JSIN results](results-jsin.md)\n")
    print("Jump to: " + " · ".join(f"[{year}](#fiscal-year-{year})" for year, _, _ in rates))
    print("\n## Share sentenced below the range, nation\n")
    print("These should be close, not equal. The Commission also uses the court's stated reasons and leaves out incomplete files.\n")
    print("| Fiscal year | Commission | Ours | Gap, in points |\n|---|---:|---:|---:|")
    for year, theirs, ours in rates:
        print(f"| {year} | {theirs:.1f}% | {ours:.1f}% | {ours - theirs:+.1f} |")
    print(f"\nThe widest gap is {max(abs(o - t) for _, t, o in rates):.1f} percentage points.")
    print("\n".join(lines))
    return same == total


FIGURES = {"everyone": "People with this profile", "cases": "People after JSIN's cooperation rule", "prison": "Sent to prison", "prisonPct": "Sent to prison (%)",
           "prisonAvg": "Average prison term (months)", "prisonMed": "Median prison term (months)", "lengthCases": "People with a sentence length",
           "lengthAvg": "Average sentence (months)", "lengthMed": "Median sentence (months)"}


def jsin(folder):
    published = json.loads((HERE / "published-jsin.json").read_text())
    years, lines, total, same, clean = {}, [], 0, 0, 0
    for p in published:
        first, last = p["years"]
        rows = []
        for y in range(first, last + 1):
            if y not in years:
                years[y] = load(folder, y)
            rows += [r for r in years[y] if r["GDLINEHI"] == p["guideline"] and r["XFOLSOR"] == p["level"] and r["XCRHISSR"] == p["history"]]
        everyone = [r for r in rows if (r["IS924C"] == 1) == p["gun"] and (r["IS1028A"] == 1) == p["identity_theft"]]
        # JSIN leaves out a cooperation case only when the prison term came in below the range.
        cases = [r for r in everyone if not (r["COOP"] and (r["SENTTOT"] or 0) < (r["GLMIN"] or 0))]
        prison = [capped(r["SENTTOT"]) for r in cases if r["SENTIMP"] in (1, 2) and r["SENTTOT"] is not None]
        lengths = [whole_sentence(r) for r in cases if not length_unknown(r)]
        ours = {"everyone": len(everyone), "cases": len(cases), "prison": len(prison), "prisonPct": 100 * len(prison) / len(cases),
                "prisonAvg": statistics.fmean(prison), "prisonMed": statistics.median(prison), "lengthCases": len(lengths),
                "lengthAvg": statistics.fmean(lengths), "lengthMed": statistics.median(lengths)}
        table, before = [], same
        for key, name in FIGURES.items():
            theirs, mine = p["jsin"][key], rounded(ours[key])
            total += 1
            same += mine == theirs
            table.append(f"| {name} | {theirs:,} | {mine:,} | {'Yes' if mine == theirs else f'Differs by {abs(mine - theirs)}'} |")
        clean += same - before == len(FIGURES)
        lines += [f"\n## {p['name']}\n", f"Guideline §{p['guideline']}, offense level {p['level']}, criminal history category {'I II III IV V VI'.split()[p['history'] - 1]}, fiscal years {first} to {last}. **{same - before} of {len(FIGURES)} figures match.**\n",
                  "| Figure | JSIN | Ours | Match |\n|---|---:|---:|---|", *table]
    print("# JSIN: every figure\n")
    print(f"**{same} of {total} figures match exactly.** {clean} of {len(published)} profiles match on every figure.\n")
    print("[Data checks](README.md) · [How we checked](methodology.md) · [Yearly results](results-yearly.md)\n")
    print("JSIN's cooperation rule leaves out a cooperation case only when the prison term was below the range.")
    print("\n".join(lines))
    return True


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("yearly", "jsin"):
        sys.exit(__doc__)
    sys.exit(0 if {"yearly": yearly, "jsin": jsin}[sys.argv[1]](sys.argv[2]) else 1)
