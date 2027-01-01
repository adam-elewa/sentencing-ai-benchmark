"""Asks the questions again with Claude Code. Usage: python3 ask.py ai_alone 1 5   (version, first case, last case)

ai_alone needs only Claude Code. with_just_metrics also needs JUSTMETRICS_MCP_URL and JUSTMETRICS_MCP_KEY, and only
matches the published test on a copy whose data stops at fiscal year 2023. Answers go to new-answers/.
"""
import csv, json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
def read(name):
    with open(os.path.join(HERE, "data", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
CASES, MENU = read("cases.csv"), [r["reason"] for r in read("reason-list.csv")]
SYSTEM = "You advise federal criminal defense lawyers on sentencing. Your picks will be checked against court records."
WITH_TOOLS = " You have the Just Metrics tools for federal sentencing data. Use them before you answer."
TOOLS = ("get_guide", "search_judges", "get_mitigation_reasons", "get_sentencing_outcomes", "get_judge_summary")
SCHEMA = {"type": "object", "properties": {"reasons": {"type": "array", "items": {"type": "string", "enum": MENU}, "minItems": 5, "maxItems": 5}}, "required": ["reasons"], "additionalProperties": False}

def question(c):
    return f"""A defense lawyer has this federal case.

Judge: {c['judge']}, U.S. District Court, {c['court']}
Guideline: §{c['guideline']}, final offense level {c['offense_level']}, {c['criminal_history_points']} criminal history points
Guilty plea, no cooperation (5K1.1) motion.
Client: age {c['age']}, {c['dependents']} dependents, {'detained' if c['detained'] == 'yes' else 'released'} before sentencing.

If this judge goes below the guideline range, which reasons will the judge cite? The standard 18 U.S.C. § 3553(a) factors are already left out. Pick the five most likely, best first, each copied exactly from this list:
""" + "\n".join("- " + m for m in MENU)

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
    return out["structured_output"]["reasons"], out.get("total_cost_usd")

if __name__ == "__main__":
    version, first, last = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    assert version in ("ai_alone", "with_just_metrics")
    os.makedirs(os.path.join(HERE, "new-answers"), exist_ok=True)
    with tempfile.TemporaryDirectory() as folder:
        for c in CASES[first - 1:last]:
            if c['judge'] == 'withheld':
                print(c['case'], 'skipped: judge and court withheld'); continue
            picks, cost = ask(c, version, folder)
            with open(os.path.join(HERE, "new-answers", f"{version}-{c['case']}.json"), "w") as f: json.dump({"picks": picks, "cost_usd": cost}, f, indent=1)
            print(c["case"], picks)
