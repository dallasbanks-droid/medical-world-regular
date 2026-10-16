#!/usr/bin/env python3
"""Release check CD-06: evidence key, inspection log (world solution), task attachments and cited filenames agree.

Definition: the inspection log is every file assigned to the task (what a reference solution is expected to open).
Each assigned file is either decision-relevant (cited by >=1 rubric row; evidence_key 'required') or contextual
(assigned, cited by no row; 'supporting', with a stated rationale)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import *  # noqa: E402,F403


def inspection_log(path):
    out, on = [], False
    for ln in Path(path).read_text().splitlines():
        if ln.startswith("inspection_log:"):
            on = True
            continue
        if not on:
            continue
        if ln.startswith("- "):
            out.append(ln[2:].strip())
        elif ln.startswith("  ") and out:          # folded continuation of a long entry
            out[-1] += " " + ln.strip()
        elif ln.strip():
            break
    fixed = []
    for e in out:
        if len(e) > 1 and e[0] == e[-1] and e[0] in "'\"":
            e = e[1:-1].replace("''", "'") if e[0] == "'" else e[1:-1]
        fixed.append(e)
    return fixed


def main():
    files = drive_files()
    problems, rows = [], {}
    for d in task_dirs():
        pid, n = pid_of(d), int(pid_of(d)[1:]) + 1
        key = load_json(d / "evidence_key.json")
        log = inspection_log(TASK_DATA / "solutions" / f"meridian_{n:04d}_solution.yaml")
        by_name = {Path(x).name: x for x in files}
        log_paths = set()
        for e in log:
            if e in files:
                log_paths.add(e)
            elif e in by_name:
                log_paths.add(by_name[e])
            else:
                problems.append(f"{pid}: inspection_log entry {e!r} is not on the drive")
        req = {r["path"] for r in key["required"]}
        sup = {r["path"]: r for r in key["supporting"]}
        for r in key["required"]:
            if r.get("role") != "decision-relevant":
                problems.append(f"{pid}: {r['file']} lacks role=decision-relevant")
        for p, r in sup.items():
            if r.get("role") != "contextual" or not r.get("rationale"):
                problems.append(f"{pid}: contextual file {r['file']} needs role=contextual and a rationale")
        if req - log_paths:
            problems.append(f"{pid}: required but not in inspection log: {sorted(req - log_paths)}")
        if log_paths - req - set(sup):
            problems.append(f"{pid}: in inspection log but neither required nor labelled contextual: {sorted(log_paths - req - set(sup))}")
        rows[pid] = {"inspection_log": len(log_paths), "decision_relevant": len(req), "contextual": len(sup)}
    write_json(OUT / "lineage_report.json", {"definition": "inspection_log = every assigned file; decision-relevant (required) + contextual (supporting, with rationale)", "tasks": rows})
    return report("evidence key / inspection log lineage", not problems,
                  [f"{p}: log={v['inspection_log']} decision-relevant={v['decision_relevant']} contextual={v['contextual']}" for p, v in rows.items()] + problems)


if __name__ == "__main__":
    sys.exit(main())
