#!/usr/bin/env python3
"""Release check CD-02 / QC-21: the documented default grader invocation works for all tasks from this unpack.

    python3 release/check_graders.py

Runs, for every task, exactly the documented command
    python3 tasks/<task>/grader/grade.py --deliverable <dir> --out <result.json>
(no --rubric) on the gold answer, saves the result JSON under validation/default_grader_runs/, and runs the regression
tests: the default rubric resolves; a missing rubric is a packaging error (exit 2), never a score of 0; a missing
deliverable directory is an input error (exit 2); the explicit --rubric override still works."""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import *  # noqa: E402,F403


def run(grader, *args):
    return subprocess.run([sys.executable, str(grader), *args], capture_output=True, text=True)


def main():
    problems, lines = [], []
    outdir = OUT / "default_grader_runs"
    outdir.mkdir(parents=True, exist_ok=True)
    for d in task_dirs():
        pid, name = pid_of(d), deliverable_name(d)
        with tempfile.TemporaryDirectory() as t:
            (Path(t) / name).write_text((d / "gold_answer.md").read_text())
            res = run(d / "grader" / "grade.py", "--deliverable", t, "--out", str(outdir / f"{pid}.json"), "--quiet")
        if res.returncode != 0:
            problems.append(f"{pid}: default grader exited {res.returncode}: {res.stderr.strip()[:200]}")
            continue
        r = load_json(outdir / f"{pid}.json")
        lines.append(f"{pid}: score={r['score']} success={r['success']} (default invocation)")
        if r["score"] != 1.0 or not r["success"] or r["negatives_triggered"]:
            problems.append(f"{pid}: gold under default grader scored {r['score']}, failed {[c['id'] for c in r['criteria'] if c.get('passed') is False]}")
    # regression tests on one task's grader
    d = task_dirs()[0]
    name = deliverable_name(d)
    with tempfile.TemporaryDirectory() as t:
        ok = Path(t) / "deliv"
        ok.mkdir()
        (ok / name).write_text((d / "gold_answer.md").read_text())
        iso = Path(t) / "moved" / "grader"
        iso.mkdir(parents=True)
        shutil.copy2(d / "grader" / "grade.py", iso / "grade.py")
        r1 = run(iso / "grade.py", "--deliverable", str(ok), "--quiet")           # rubric absent beside the grader
        r2 = run(d / "grader" / "grade.py", "--deliverable", str(Path(t) / "nope"), "--quiet")  # no such deliverable dir
        r3 = run(iso / "grade.py", "--deliverable", str(ok), "--rubric", str(d / "rubric.json"), "--quiet")  # override
        r4 = run(d / "grader" / "grade.py", "--deliverable", str(ok), "--quiet")  # default again
    checks = [("missing rubric is a packaging error (exit 2, not a 0 score)", r1.returncode == 2 and "PACKAGING ERROR" in r1.stderr),
              ("missing deliverable dir is an input error (exit 2)", r2.returncode == 2 and "INPUT ERROR" in r2.stderr),
              ("explicit --rubric override works", r3.returncode == 0),
              ("default rubric path resolves (fails if rubric.json is moved or removed)", r4.returncode == 0)]
    for label, ok_ in checks:
        lines.append(f"regression: {label}: {'ok' if ok_ else 'FAILED'}")
        if not ok_:
            problems.append(f"regression failed: {label}")
    return report("default grader invocation", not problems, lines + problems)


if __name__ == "__main__":
    sys.exit(main())
