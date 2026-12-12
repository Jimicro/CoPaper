#!/usr/bin/env python3
"""Check a CoPaper run folder and count its log entries.

    python check_run.py RUN_DIR --stage N    # are stage N's records in place?
    python check_run.py RUN_DIR --counts     # counts for the automation report (JSON)

Formats are those of records.md. The script only reads; it never writes into RUN_DIR.
Exit status of --stage: 0 if nothing is missing, 1 otherwise.
"""
import argparse
import json
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path


def read(path):
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return ""


def entries(text, pattern):
    """Split markdown into entries whose '### ' heading matches pattern."""
    out, current = [], None
    for line in text.splitlines():
        if line.startswith("### "):
            m = re.match(pattern, line)
            current = {"head": line, "match": m, "body": []} if m else None
            if current:
                out.append(current)
        elif line.startswith("## "):
            current = None
        elif current is not None:
            current["body"].append(line)
    return out


def field(entry, label):
    for line in entry["body"]:
        m = re.match(r"\s*-\s*%s\s*:\s*(.*)" % re.escape(label), line)
        if m:
            return m.group(1).strip()
    return None


def nonempty_dir(path):
    return path.is_dir() and any(p.is_file() for p in path.rglob("*"))


def iso_ok(value):
    if not isinstance(value, str):
        return False
    try:
        datetime.fromisoformat(value.replace("Z", "+00:00"))
        return True
    except ValueError:
        return False


def load_state(run):
    try:
        return json.loads(read(run / "state.json") or "{}")
    except json.JSONDecodeError:
        return None


def load_experiments(run):
    rows, bad = [], 0
    for line in read(run / "logs" / "experiments.jsonl").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError:
            bad += 1
    return rows, bad


def decisions(run):
    text = read(run / "logs" / "decisions.md")
    return text, entries(text, r"### \[(\d)/7 ([^\]]*)\]")


def round_dirs(run):
    base = run / "review"
    if not base.is_dir():
        return []
    found = []
    for p in base.iterdir():
        m = re.fullmatch(r"round(\d+)", p.name)
        if p.is_dir() and m:
            found.append((int(m.group(1)), p))
    return sorted(found)


def items(path):
    return entries(read(path), r"### Item (\d+)")


def check_stage(run, n):
    missing = []

    def need(cond, message):
        if not cond:
            missing.append(message)

    state = load_state(run)
    need(state is not None, "state.json is missing or not valid JSON")
    state = state or {}
    st = (state.get("stages") or {}).get(str(n), {})
    need(iso_ok(st.get("start")), "state.json: stage %d has no valid start time" % n)
    need(st.get("status") in ("in_progress", "done", "skipped", "reused"),
         "state.json: stage %d has no status" % n)
    need(bool(state.get("model")), "state.json: model is not recorded")
    need(state.get("model_source") in ("environment", "human"),
         "state.json: model_source must be 'environment' or 'human'")

    dtext, dents = decisions(run)
    by_stage = Counter(e["match"].group(1) for e in dents)
    for e in dents:
        if field(e, "Choice") is None:
            missing.append("decisions.md: no Choice in entry: " + e["head"])

    if st.get("status") in ("skipped", "reused"):
        return missing

    if n == 1:
        need("## First prompt" in dtext, "decisions.md: the first prompt is not recorded")
        need(by_stage["1"] >= 1, "decisions.md: no entries for stage 1")
        need(bool(read(run / "01_topic.md").strip()), "01_topic.md is missing or empty")
        need(state.get("depth") in ("full", "light"), "state.json: depth is not recorded")
    elif n == 2:
        need(bool(read(run / "02_related_work.md").strip()), "02_related_work.md is missing or empty")
        searches = entries(read(run / "logs" / "searches.md"), r"### \[2/7\]")
        need(len(searches) >= 6, "searches.md: %d searches logged, at least 6 required" % len(searches))
        cites = entries(read(run / "logs" / "citations.md"), r"### \S")
        need(len(cites) >= 1, "citations.md: no sources recorded")
        for c in cites:
            status = field(c, "Status")
            if status not in ("verified", "verified-via-index", "dropped"):
                missing.append("citations.md: no valid Status in entry: " + c["head"])
            elif status != "dropped" and not field(c, "Verified at"):
                missing.append("citations.md: no 'Verified at' in entry: " + c["head"])
    elif n == 3:
        need(bool(read(run / "03_plan.md").strip()), "03_plan.md is missing or empty")
        need(nonempty_dir(run / "eval"), "eval/ is missing or empty (the evaluation is not frozen)")
        frozen = read(run / "eval" / "FROZEN.sha256")
        need(bool(frozen.strip()), "eval/FROZEN.sha256 is missing or empty (no checksums of the frozen files)")
        if frozen.strip():
            need(len([l for l in frozen.splitlines() if l.strip()]) >= 3,
                 "eval/FROZEN.sha256 lists fewer than 3 files (plan, evaluation code, held-out list and imported modules expected)")
        need((run / ".git").exists(), "run/ is not a git repository (commit at the freeze)")
        need(iso_ok(state.get("plan_frozen_at")), "state.json: plan_frozen_at is not recorded")
        rows, _ = load_experiments(run)
        need(any(r.get("kind") == "pilot" for r in rows),
             "experiments.jsonl: no pilot entry (the feasibility check is not logged)")
        need(by_stage["3"] >= 1, "decisions.md: no entries for stage 3")
    elif n == 4:
        need(bool(read(run / "04_results.md").strip()), "04_results.md is missing or empty")
        need(nonempty_dir(run / "results"), "results/ is missing or empty")
        need(nonempty_dir(run / "code"), "code/ is missing or empty")
        need(bool(read(run / "review" / "audit.md").strip()),
             "review/audit.md is missing or empty (the experiment audit is not recorded)")
        rows, bad = load_experiments(run)
        need(bad == 0, "experiments.jsonl: %d line(s) are not valid JSON" % bad)
        need(any(r.get("kind") == "planned" for r in rows), "experiments.jsonl: no planned entry")
        for r in rows:
            if r.get("kind") not in ("pilot", "planned", "posthoc"):
                missing.append("experiments.jsonl: entry without a valid kind: %s" % str(r.get("what")))
    elif n == 5:
        need(bool(read(run / "05_conclusion.md").strip()), "05_conclusion.md is missing or empty")
        need(by_stage["5"] >= 1, "decisions.md: no entries for stage 5")
    elif n == 6:
        need(bool(read(run / "06_outline.md").strip()), "06_outline.md is missing or empty")
        paper = run / "paper"
        need(paper.is_dir() and any(paper.glob("*.tex")), "paper/ has no .tex file")
        need(nonempty_dir(paper / "_rules"), "paper/_rules/ is missing or empty (reviewers need the writing rules)")
        need(bool(read(paper / "_rules" / "format.md").strip()),
             "paper/_rules/format.md is missing or empty (reviewers need the agreed format)")
        need(by_stage["6"] >= 1, "decisions.md: no entries for stage 6 (narrative and outline approval)")
    elif n == 7:
        rounds = round_dirs(run)
        need(len(rounds) >= 1, "review/round1/ is missing")
        decided = {}
        for e in dents:
            m = re.match(r"### \[7/7 [^\]]*r(\d+)\] Item (\d+)", e["head"])
            if m:
                decided[(int(m.group(1)), int(m.group(2)))] = field(e, "Choice")
        for k, d in rounds:
            for name in ("reviews.md", "meta.md"):
                need(bool(read(d / name).strip()), "review/round%d/%s is missing or empty" % (k, name))
            rv = read(d / "reviews.md")
            if rv.strip():
                need(len(re.findall(r"(?m)^-\s*Model\s*:", rv)) >= 1,
                     "review/round%d/reviews.md: no reviewer model recorded" % k)
            meta = items(d / "meta.md")
            open_items = [int(i["match"].group(1)) for i in meta if field(i, "Verdict") != "resolved"]
            is_last = (k == rounds[-1][0])
            responded = {int(i["match"].group(1)) for i in items(d / "response.md")}
            has_response = bool(read(d / "response.md").strip())
            if not is_last and open_items and not has_response:
                missing.append("review/round%d/response.md is missing though a later round exists" % k)
            if has_response:
                for num in open_items:
                    if (k, num) not in decided:
                        missing.append("decisions.md: no decision for round %d item %d" % (k, num))
                    if num not in responded:
                        missing.append("review/round%d/response.md: no entry for item %d" % (k, num))
                need(bool(read(d / "changes.md").strip()), "review/round%d/changes.md is missing or empty" % k)
        for (k, num), choice in decided.items():
            if choice not in ("fix", "rebut", "limitation"):
                missing.append("decisions.md: round %d item %d has choice '%s'" % (k, num, choice))
    else:
        missing.append("stage must be 1 to 7")
    return missing


def counts(run):
    out = {}
    state = load_state(run) or {}
    out["state"] = {k: state.get(k) for k in
                    ("question", "depth", "model", "model_source", "system", "plan_frozen_at")}
    durations = {}
    for n, st in (state.get("stages") or {}).items():
        if iso_ok(st.get("start")) and iso_ok(st.get("end")):
            a = datetime.fromisoformat(st["start"].replace("Z", "+00:00"))
            b = datetime.fromisoformat(st["end"].replace("Z", "+00:00"))
            durations[n] = round((b - a).total_seconds() / 60, 1)
    out["stage_minutes"] = durations

    _, dents = decisions(run)
    out["questions_by_stage"] = dict(sorted(Counter(e["match"].group(1) for e in dents).items()))

    log = entries(read(run / "logs" / "run_log.md"), r"### \[(\d)/7[^\]]*\]")
    solo, problems, stops = Counter(), Counter(), Counter()
    for e in log:
        n = e["match"].group(1)
        if field(e, "Judgment") is not None:
            solo[n] += 1
        if field(e, "Problem") is not None:
            problems[n] += 1
        if field(e, "Stop") is not None:
            stops[n] += 1
    out["solo_judgments_by_stage"] = dict(sorted(solo.items()))
    out["problems_by_stage"] = dict(sorted(problems.items()))
    out["stops_by_stage"] = dict(sorted(stops.items()))

    out["searches"] = len(entries(read(run / "logs" / "searches.md"), r"### \[\d/7\]"))
    cites = entries(read(run / "logs" / "citations.md"), r"### \S")
    out["citations"] = dict(Counter(field(c, "Status") or "no status" for c in cites))
    out["citations_abstract_only"] = sum(1 for c in cites if field(c, "Read") == "abstract only")

    rows, bad = load_experiments(run)
    out["experiments"] = {
        "total": len(rows),
        "by_kind": dict(Counter(str(r.get("kind")) for r in rows)),
        "abandoned": sum(1 for r in rows if r.get("status") == "abandoned"),
        "invalid_lines": bad,
    }

    review = {}
    for k, d in round_dirs(run):
        meta = items(d / "meta.md")
        r = {
            "items": len(meta),
            "new_items": sum(1 for i in meta if field(i, "New") == "yes"),
            "by_rank": dict(Counter(field(i, "Rank") or "no rank" for i in meta)),
            "verdicts": dict(Counter(v for v in (field(i, "Verdict") for i in meta) if v)),
        }
        choices = Counter()
        batch = 0
        for e in dents:
            m = re.match(r"### \[7/7 [^\]]*r(\d+)\] Item (\d+)", e["head"])
            if m and int(m.group(1)) == k:
                choices[field(e, "Choice") or "no choice"] += 1
                if field(e, "Batch") == "yes":
                    batch += 1
        r["decisions"] = dict(choices)
        r["decided_in_table"] = batch
        review["round%d" % k] = r
    out["review"] = review
    out["experiment_audit_recorded"] = bool(read(run / "review" / "audit.md").strip())

    verify = read(run / "logs" / "verify.txt").splitlines()
    out["verify"] = {
        "lines": sum(1 for line in verify if line.strip()),
        "mismatches": sum(1 for line in verify if "MISMATCH" in line),
    }
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_dir")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--stage", type=int)
    g.add_argument("--counts", action="store_true")
    args = ap.parse_args()
    run = Path(args.run_dir)
    if not run.is_dir():
        print("not a directory: %s" % run)
        return 1
    if args.counts:
        print(json.dumps(counts(run), ensure_ascii=False, indent=2))
        return 0
    missing = check_stage(run, args.stage)
    if missing:
        print("Stage %d: %d record(s) missing" % (args.stage, len(missing)))
        for m in missing:
            print(" - " + m)
        return 1
    print("Stage %d: records in place" % args.stage)
    return 0


if __name__ == "__main__":
    sys.exit(main())
