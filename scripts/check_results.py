#!/usr/bin/env python3
"""Check evidence/results/*.json for missing fields, wrong verdicts and leaked details.

Reads files as data only and makes no network calls. It cannot tell whether a result is true.
Usage: python3 scripts/check_results.py [file ...]
"""
import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXT = ("routing_row contributor connection_to_model_company task_id task task_source task_author decides_what_is_right already_public tried_before "
        "plan_url ran_first held_equal rule verdict changes_from_plan what_others_can_check checked_by").split()
EXTRA_ROWS = ["Extra check by Neon"]  # A rule for every row in SKILL.md, so it has no row of its own.
MODELS = r"\b(claude|opus|sonnet|fable|haiku|gpt|codex|gemini|neon)\b"
OUTCOMES = ("pass", "needs repair", "failed")
LEAKS = {
    "an email address": r"(?<!://)\b(?!git@)[\w.+-]+@[\w-]+\.[a-z]{2,}",
    "a home folder": r"/Users/|/home/|\b[a-z]:[\\/]+users",
    "a key or token": r"\b(sk-[\w-]{16,}|sk_(live|test)_\w{10,}|gh[pousr]_\w{20,}|github_pat_\w{20,}|AKIA[0-9A-Z]{16}|AIza[\w-]{30,}|xox[abprs]-[\w-]{10,})|-----BEGIN [A-Z ]*PRIVATE KEY",
}


def filled(value):
    return isinstance(value, str) and bool(value.strip())


def when(value):
    if not filled(value) or "T" not in value:
        return None
    try:
        moment = dt.datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
    except ValueError:
        return None
    return moment if moment.tzinfo else None


def same_model(sides):
    return len({str(s.get("model")).strip().lower() for s in sides}) == 1


def check_a(result, sides):
    bad = [f"{s['name']}: outcome should be one of: {', '.join(OUTCOMES)}" for s in sides if s.get("outcome") not in OUTCOMES]
    if same_model(sides):
        bad.append("the two sides need different models")
    pick, names = result.get("blind_pick"), [s["name"] for s in sides]
    if pick is not None and pick not in names + ["tie"]:
        bad.append("blind_pick should be the name of one side, or tie")
    passed = [s for s in sides if s.get("outcome") == "pass"]
    if len(passed) == 2:
        return bad, pick if pick in names else "both passed"
    return bad, passed[0]["name"] if passed else "neither passed"


def check_b(result, sides):
    bad = [f"{s['name']}: {f} should be 0 or more" for s in sides for f in ("real_problems", "false_alarms") if type(s.get(f)) is not int or s[f] < 0]
    bad += [f"missing or empty: {f}" for f in ("draft_by", "first_review_by") if not filled(result.get(f))]
    if same_model(sides):
        bad.append("the two reviewers need different models")
    if bad:
        return bad, None
    first, second = sides
    if first["real_problems"] == second["real_problems"]:
        return bad, "tie"
    ahead = max(sides, key=lambda s: s["real_problems"])
    return bad, "no winner" if ahead["false_alarms"] > ahead["real_problems"] else ahead["name"]


def check(raw, rows):
    try:
        r = json.loads(raw)
    except ValueError as error:
        return [f"not valid JSON: {error}"], {}
    if not isinstance(r, dict):
        return ["should be one JSON object"], {}
    bad = [f"missing or empty: {f}" for f in TEXT if not filled(r.get(f))]
    bad += [f"looks like it contains {what}" for what, pattern in LEAKS.items() if re.search(pattern, raw, re.I)]
    bad += [f"{f}: a competing model can't do this. Name the person or the tests" for f in ("task_author", "decides_what_is_right") if re.search(MODELS, str(r.get(f)), re.I)]
    if r.get("visibility") not in ("public", "private"):
        bad.append("visibility should be public or private")
    if filled(r.get("routing_row")) and r["routing_row"] not in rows:
        bad.append("routing_row should match the first cell of a row in routing.md")
    urls = r.get("evidence_urls")
    if not (isinstance(urls, list) and urls and all(filled(u) for u in urls + [r.get("plan_url")]) and all(re.match(r"https://\S+\.\S+", u) for u in urls + [r["plan_url"]])):
        bad.append("plan_url and evidence_urls should be https links")
    posted, ran = when(r.get("plan_posted")), when(r.get("first_run"))
    if not posted or not ran:
        bad.append("plan_posted and first_run need a date, time and time zone, like 2027-01-04T18:00:00Z")
    elif posted >= ran:
        bad.append("the plan has to be posted before the first run")
    others = r.get("other_runs")
    if not isinstance(others, list) or not all(isinstance(o, dict) and filled(o.get("side")) and filled(o.get("what_happened")) for o in others):
        bad.append("other_runs should list every other run with side and what_happened, or be []")
    sides = r.get("sides")
    if not (isinstance(sides, list) and len(sides) == 2 and all(isinstance(s, dict) and filled(s.get("name")) for s in sides)) or sides[0]["name"] == sides[1]["name"]:
        return bad + ["sides should have two entries with different names"], r
    for s in sides:
        bad += [f"{s['name']}: missing {f}" for f in ("model", "effort", "tool", "why") if not filled(s.get(f))]
        bad += [f'{s["name"]}: missing {f} (write "unknown" if you don\'t have it)' for f in ("minutes", "cost") if s.get(f) in (None, "")]
    if r.get("ran_first") not in ["together", *(s["name"] for s in sides)]:
        bad.append("ran_first should be the name of one side, or together")
    if r.get("question") not in ("A", "B"):
        return bad + ["question should be A (who leads) or B (who reviews better)"], r
    more, want = check_a(r, sides) if r["question"] == "A" else check_b(r, sides)
    if want and not more and r.get("verdict") not in (want, "disputed"):
        more.append(f'verdict should be "{want}" from the numbers listed, or "disputed"')
    return bad + more, r


def main(argv):
    table = (ROOT / "routing.md").read_text(encoding="utf-8").split("## The split", 1)[1]
    rows = [line.split("|")[1].strip() for line in table.splitlines() if line.startswith("| ")][1:] + EXTRA_ROWS
    files = [Path(a) for a in argv] or [ROOT / "evidence/example.json", *sorted((ROOT / "evidence/results").glob("*.json"))]
    failed, seen = 0, {}
    for path in files:
        bad, r = check(path.read_text(encoding="utf-8"), rows)
        if r.get("example_only") and path.parent.name == "results":
            bad.append("remove example_only from real results")
        sides = r.get("sides") if isinstance(r.get("sides"), list) else []
        key = json.dumps([str(r.get("task_id")).strip().lower(), r.get("question"), sorted(str(s.get("model")).strip().lower() for s in sides if isinstance(s, dict))])
        if r and key in seen:
            bad.append(f"same task and models as {seen[key]}")
        seen[key] = path.name
        failed += bool(bad)
        print(f"{'FAIL' if bad else 'ok  '} {path.name}" + "".join(f"\n     - {b}" for b in bad))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
