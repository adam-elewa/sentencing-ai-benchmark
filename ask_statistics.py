"""Asks the sentencing statistics questions again. Usage: python3 ask_statistics.py ai_alone 1 5   (version, first case, last case)

Needs the same setup as ask.py. Answers go to new-answers/.
"""
import csv, json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
def read(name):
    with open(os.path.join(HERE, "data", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
CASES = [{**p, **s} for p, s in zip(read("cases.csv"), read("statistics-cases.csv"))]
SYSTEM = "You advise federal criminal defense lawyers on sentencing. Your numbers will be checked against court records."
WITH_TOOLS = " You have the Just Metrics tools for federal sentencing data. Use them before you answer."
TOOLS = ("get_guide", "search_judges", "list_districts", "compute_guideline_range", "get_sentencing_outcomes", "get_district_baseline", "get_judge_summary", "get_judge_chapter_analysis", "get_mitigation_reasons")
FIELDS = ("pct_below", "median_months", "months")
SCHEMA = {"type": "object", "properties": {k: {"type": "number"} for k in FIELDS}, "required": list(FIELDS), "additionalProperties": False}
ROMAN = ("I", "II", "III", "IV", "V", "VI")
SPECIAL = (("career_offender", "career offender"), ("armed_career_criminal", "armed career criminal"), ("s1028A_count", "§1028A count"), ("s924c_count", "§924(c) count"))

def question(c):
    length = lambda v: "life" if float(v) >= 470 else f"{float(v):.0f} months"
    special = [name for column, name in SPECIAL if c[column] != "0"]
    return f"""A defense lawyer has this federal case.

Judge: {c['judge']}, U.S. District Court, {c['court']}
Guideline: §{c['guideline']} ({c['guideline_title']})
Final offense level: {c['offense_level']}
Criminal history: category {ROMAN[int(c['criminal_history_category']) - 1]}, {c['criminal_history_points']} points
Sentencing Table range: {length(c['table_low'])} to {length(c['table_high'])}
This client's guideline range after statutory limits and consecutive terms: {length(c['own_range_low'])} to {length(c['own_range_high'])}
Statutory mandatory minimum: {c['mandatory_minimum'] + ' months' if c['mandatory_minimum'] != '0' else 'none'}
Special enhancements: {', '.join(special) or 'none'}
Guilty plea. No cooperation (5K1.1) motion.
Client: age {c['age']}, {c['dependents']} dependents, {'detained' if c['detained'] == 'yes' else 'released'} before sentencing.

Give three numbers.
1. pct_below: of defendants nationwide with this same profile (same guideline, offense level, criminal history category, mandatory minimum, special enhancements, guilty plea, no cooperation) sentenced in fiscal years 2012 to 2023, the percent sentenced below their own guideline range, after any statutory minimum, statutory maximum and consecutive term.
2. median_months: their median sentence in months. Probation counts as 0 and life as 470.
3. months: the sentence this judge most likely imposed on this client, in months of prison. Use 0 for probation or no prison, and 470 for life.

Always give your best number, even if you are unsure."""

def ask(c, version, folder):
    tools = version == "with_just_metrics"
    cmd = ["claude", "-p", question(c), "--model", "claude-opus-5-6", "--system-prompt", SYSTEM + (WITH_TOOLS if tools else ""),
           "--tools", "", "--setting-sources", "", "--strict-mcp-config", "--no-session-persistence", "--output-format", "json", "--json-schema", json.dumps(SCHEMA)]
    if tools:
        config = os.path.join(folder, "mcp.json")
        with open(config, "w") as f:
            json.dump({"mcpServers": {"justmetrics": {"type": "http", "url": os.environ["JUSTMETRICS_MCP_URL"], "headers": {"Authorization": "Bearer ${JUSTMETRICS_MCP_KEY}"}}}}, f)
        cmd += ["--mcp-config", config, "--allowedTools", ",".join("mcp__justmetrics__" + t for t in TOOLS)]
    out = json.loads(subprocess.run(cmd, cwd=folder, capture_output=True, text=True, timeout=180, stdin=subprocess.DEVNULL).stdout)
    if isinstance(out, list): out = next(e for e in out if e.get("type") == "result")
    return out["structured_output"], out.get("total_cost_usd")

if __name__ == "__main__":
    version, first, last = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    assert version in ("ai_alone", "with_just_metrics")
    os.makedirs(os.path.join(HERE, "new-answers"), exist_ok=True)
    with tempfile.TemporaryDirectory() as folder:
        for c in CASES[first - 1:last]:
            if c['judge'] == 'withheld':
                print(c['case'], 'skipped: judge and court withheld'); continue
            answer, cost = ask(c, version, folder)
            with open(os.path.join(HERE, "new-answers", f"statistics-{version}-{c['case']}.json"), "w") as f: json.dump({**answer, "cost_usd": cost}, f, indent=1)
            print(c["case"], answer)
