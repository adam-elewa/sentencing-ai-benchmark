"""Recomputes the results from the files in data/. Needs Python 3 and nothing else: python3 score.py"""
import csv, hashlib, os, random, statistics

HERE = os.path.dirname(os.path.abspath(__file__))
def read(name):
    with open(os.path.join(HERE, "data", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

split = lambda s: s.split(" | ")
cases = read("cases.csv")
group = {r["reason"]: r["counted_as"] for r in read("reason-list.csv")}  # duplicate wordings count as one reason
picks = {(int(r["case"]), r["version"]): [r[f"pick_{n}"] for n in range(1, 6)] for r in read("answers.csv")}
cost = {(int(r["case"]), r["version"]): float(r["cost_usd"]) for r in read("answers.csv")}

def caught(case, version):
    return len({group[p] for p in picks[int(case["case"]), version]} & set(split(case["reasons_cited"])))

def report(title, rows):
    cited = [len(split(c["reasons_cited"])) for c in rows]
    alone = [caught(c, "ai_alone") for c in rows]
    withjm = [caught(c, "with_just_metrics") for c in rows]
    tool = [len(set(split(c["just_metrics_list"])[:5]) & set(split(c["reasons_cited"]))) for c in rows]
    diff = [b - a for a, b in zip(alone, withjm)]
    n, total = len(rows), sum(cited)
    random.seed(1)
    per_case, points = [], []
    for _ in range(5000):
        k = random.choices(range(n), k=n)
        per_case.append(sum(diff[i] for i in k) / n)
        points.append(100 * sum(diff[i] for i in k) / sum(cited[i] for i in k))
    per_case.sort(); points.sort()
    print(f"\n{title}: {n} cases, {total} cited reasons")
    for name, hits, v in (("AI alone", alone, "ai_alone"), ("AI with Just Metrics", withjm, "with_just_metrics")):
        print(f"  {name:21} caught {sum(hits)} ({100*sum(hits)/total:.1f}%), at least one right in {sum(h > 0 for h in hits)}, ${sum(cost[int(c['case']), v] for c in rows)/n:.3f} a case")
    print(f"  {'Just Metrics list':21} first five caught {sum(tool)} ({100*sum(tool)/total:.1f}%), no AI")
    print(f"  Difference: {100*sum(diff)/total:+.1f} points (95% {points[125]:+.1f} to {points[4875]:+.1f}), {sum(diff)/n:+.2f} a case (95% {per_case[125]:+.2f} to {per_case[4875]:+.2f})")
    print(f"  Just Metrics better in {sum(d > 0 for d in diff)}, worse in {sum(d < 0 for d in diff)}, tied in {sum(d == 0 for d in diff)}")

# The cases must be the 200 lowest hashes among the eligible cases, in order.
with open(os.path.join(HERE, "data", "eligible-ids.txt")) as f:
    ids = f.read().split()
order = sorted(ids, key=lambda i: hashlib.md5(f"{i}justmetrics-judge-1".encode()).hexdigest())
print(f"Case draw matches the rule: {order[:200] == [c['ussc_id'] for c in cases]} ({len(ids):,} eligible)")
report("All 200 cases", cases)
report("Cases with fewer than 8 cited reasons", [c for c in cases if len(split(c["reasons_cited"])) < 8])


# ---- Sentencing statistics test ----
num = lambda v: float(v) if v else 0.0
PROFILE = ("guideline", "offense_level", "criminal_history_category", "mandatory_minimum", "career_offender", "armed_career_criminal", "s1028A_count", "s924c_count", "table_low", "table_high")
profile = lambda r: tuple(r[c] for c in PROFILE)
prison = lambda r: min(num(r["prison_months"]), 470) if r["sentence_type"] in ("1", "2") else 0.0
total = lambda r: min((num(r["prison_months"]) if r["sentence_type"] in ("1", "2") else 0.0) + num(r["alternative_months"]), 470)

def below(r):
    """Below this person's own range. What counts toward the minimum depends on the zone (USSG 5C1.1): D from 15 months, C from 10, otherwise B."""
    table, own = num(r["table_low"]), min(num(r["own_range_low"]), 470)
    served = prison(r) if table >= 15 else min(total(r), 2 * prison(r)) if table >= 10 else total(r)
    return served < own

past = {}
for r in read("past-cases.csv"):
    past.setdefault(profile(r), []).append(r)
stat_cases = read("statistics-cases.csv")
stat_answers = {(int(r["case"]), r["version"]): r for r in read("statistics-answers.csv")}
key = {}
for c in stat_cases:
    similar = past.get(profile(c), [])
    key[int(c["case"])] = {"n": len(similar), "months": prison(c),
        "pct_below": round(100 * sum(map(below, similar)) / len(similar), 1) if similar else None,
        "median_months": statistics.median(map(total, similar)) if similar else None}

def misses(title, field, ids):
    alone, withjm = ([abs(min(float(stat_answers[i, v][field]), 470) - key[i][field]) for i in ids] for v in ("ai_alone", "with_just_metrics"))
    diff = [b - a for a, b in zip(alone, withjm)]
    random.seed(1)
    means = sorted(statistics.mean(random.choices(diff, k=len(diff))) for _ in range(5000))
    print(f"  {title} ({len(ids)} cases): average miss {statistics.mean(alone):.1f} alone, {statistics.mean(withjm):.1f} with Just Metrics; difference {statistics.mean(diff):+.1f} (95% {means[125]:+.1f} to {means[4875]:+.1f}); middle case {statistics.median(alone):.1f} and {statistics.median(withjm):.1f}")
    return alone, withjm

assert [c["ussc_id"] for c in stat_cases] == [c["ussc_id"] for c in cases]
everyone = sorted(key)
enough = [i for i in everyone if key[i]["n"] >= 10]
print(f"\nSentencing statistics: {len(everyone)} cases, {len(enough)} with at least 10 similar past cases, {sum(map(len, past.values())):,} past cases")
alone, withjm = misses("Percent below the range", "pct_below", enough)
print(f"    off by 10 points or more: {sum(x >= 10 for x in alone)} alone, {sum(x >= 10 for x in withjm)} with Just Metrics; within 1 point: {sum(x <= 1 for x in alone)} and {sum(x <= 1 for x in withjm)}")
alone, withjm = misses("Median sentence, months", "median_months", enough)
print(f"    within 1 month: {sum(x <= 1 for x in alone)} alone, {sum(x <= 1 for x in withjm)} with Just Metrics")
misses("This person's sentence, months", "months", everyone)
print("  Cost per case: " + ", ".join(f"${statistics.mean(float(stat_answers[i, v]['cost_usd']) for i in everyone):.3f} {n}" for v, n in (("ai_alone", "alone"), ("with_just_metrics", "with Just Metrics"))))
