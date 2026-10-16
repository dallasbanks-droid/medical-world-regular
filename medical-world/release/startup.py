#!/usr/bin/env python3
"""Documented package startup command.

    python3 release/startup.py                      # offline: verify the package and discover every task
    WBTK_MERIDIAN_ENV_ID=<id> python3 release/startup.py --render-pgym    # also write inkling/meridian/pgym.yaml

Verifies the manifest checksums, resolves every path pgym.yaml.template references (config, tasks listing), discovers
each task from tasks.jsonl, and confirms world, solution, prompt, rubric and grader exist for all of them. The Inkling
environment id is supplied at deployment through WBTK_MERIDIAN_ENV_ID; it is never stored in the archive."""
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import *  # noqa: E402,F403


def main(argv):
    problems, log = [], []
    ver = (ROOT / "VERSION").read_text().strip()
    log.append(f"package version {ver}")
    man = load_json(ROOT / "PACKAGE_MANIFEST.json")
    bad = [rel for rel, meta in man["files"].items()
           if not (ROOT / rel).is_file() or sha256_file(ROOT / rel) != meta["sha256"]]
    extra = [p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()
             and p.relative_to(ROOT).as_posix() not in man["files"] and p.name not in (".DS_Store", "PACKAGE_MANIFEST.json", "pgym.yaml")
             and "__pycache__" not in p.parts]
    if bad:
        problems.append(f"{len(bad)} manifest checksum mismatches, e.g. {bad[:3]}")
    if extra:
        problems.append(f"{len(extra)} files not in the manifest, e.g. {extra[:3]}")
    log.append(f"manifest: {len(man['files'])} files checked, {len(bad)} mismatches, {len(extra)} unlisted")

    tpl = (INKLING / "pgym.yaml.template").read_text()
    refs = {}
    for k in ("config", "tasks"):
        m = re.search(rf"^\s*{k}:\s*(\S+)", tpl, re.M)
        refs[k] = (INKLING / m.group(1)).resolve() if m else None
        ok = bool(refs[k] and refs[k].is_file())
        log.append(f"pgym.{k} -> {refs[k]} [{'ok' if ok else 'MISSING'}]")
        if not ok:
            problems.append(f"pgym.yaml.template {k} does not resolve inside the package")
    if "REPLACE_WITH" in tpl:
        problems.append("pgym.yaml.template still contains a placeholder")
    if "--render-pgym" in argv:
        env = os.environ.get("WBTK_MERIDIAN_ENV_ID", "").strip()
        if not env or env.startswith("REPLACE"):
            problems.append("WBTK_MERIDIAN_ENV_ID is not set; pgym.yaml not rendered")
        else:
            (INKLING / "pgym.yaml").write_text(tpl.replace("${WBTK_MERIDIAN_ENV_ID}", env))
            log.append("rendered inkling/meridian/pgym.yaml from the template")

    rows = [json.loads(ln) for ln in (refs["tasks"].read_text().splitlines() if refs["tasks"] and refs["tasks"].is_file() else []) if ln.strip()]
    dirs = {pid_of(d): d for d in task_dirs()}
    if len(rows) != len(dirs):
        problems.append(f"tasks.jsonl lists {len(rows)} tasks, tasks/ holds {len(dirs)}")
    for r in rows:
        tid, pid = r["task_id"], r["package_id"]
        w, s = ROOT / r["world"], ROOT / r["solution"]
        d = dirs.get(pid)
        miss = [str(x) for x in (w, s) if not x.is_file()]
        if d is None or miss or not all((d / f).is_file() for f in ("prompt.md", "rubric.json", "gold_answer.md", "grader/grade.py")):
            problems.append(f"{tid}: missing {miss or 'task folder files'}")
            continue
        if sha256_file(w) != r["world_sha256"]:
            problems.append(f"{tid}: world yaml checksum differs from tasks.jsonl")
        log.append(f"DISCOVERED {tid} ({pid}) rewards={r['n_rewards']} -> {r['world']}")
    n_drive = sum(1 for _ in DRIVE.rglob("*") if _.is_file())
    m = re.search(r"files: (\d+)", (TASK_DATA / "base_seed" / "MANIFEST.md").read_text())
    if not m or int(m.group(1)) != n_drive:
        problems.append(f"drive holds {n_drive} files, MANIFEST.md says {m.group(1) if m else '?'}")
    log.append(f"drive: {n_drive} files")
    return report("package startup", not problems, log + problems)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
