#!/usr/bin/env python3
"""Release check CD-04: every file citation in every shipped artifact resolves to a file on the solver-visible drive.

    python3 release/check_citations.py        # writes validation/citation_manifest.json, exits 1 on any failure

Fails on: a cited filename that is not on the drive; any obsolete builder alias (release/legacy_aliases.json);
a required evidence path (evidence_key.json) that is missing; a world solution whose memo differs from the gold answer;
gold / solution / key disagreeing on the files a task requires."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import *  # noqa: E402,F403


def main():
    files = drive_files()
    by_name = drive_by_name(files)
    rx = name_regex(by_name)
    legacy = load_json(ROOT / "release" / "legacy_aliases.json")["obsolete_names"]
    legacy_rx = [(n, re.compile(r"(?<![A-Za-z0-9_])" + re.escape(n) + r"(?![A-Za-z0-9_])")) for n in legacy]
    manifest = {"drive_files": len(files), "artifacts": {}, "tasks": {}}
    problems, warnings = [], []
    for p in artifact_files():
        if p.name in ("legacy_aliases.json", "PACKAGE_MANIFEST.json") or (ROOT / "validation") in p.parents:
            continue  # generated outputs (they quote deliberately nonexistent names in counterfactuals)
        text = p.read_text(errors="replace")
        if p.suffix in (".yaml", ".yml"):
            text = re.sub(r"\n\s+", " ", text)  # the YAML dumper folds long plain scalars across lines
        res, part, unres = scan_citations(text, by_name, rx)
        stale = sorted({n for n, r in legacy_rx if r.search(text)})
        rel = p.relative_to(ROOT).as_posix()
        manifest["artifacts"][rel] = {"resolved": len(res), "partial": part, "unresolved": unres, "obsolete_aliases": stale}
        problems += [f"{rel}: unresolved citation {u!r}" for u in unres]
        problems += [f"{rel}: obsolete alias {s!r}" for s in stale]
        warnings += [f"{rel}: partial filename {t!r}" for t in part]
    for d in task_dirs():
        pid = pid_of(d)
        key = load_json(d / "evidence_key.json")
        gold = (d / "gold_answer.md").read_text()
        g_res, _, _ = scan_citations(gold, by_name, rx)
        gold_paths = sorted({rel for v in g_res.values() for rel in v})
        req = []
        for r in key["required"]:
            ok = r["path"] in files and Path(r["path"]).name == r["file"]
            if not ok:
                problems.append(f"{pid}: required evidence {r['file']!r} -> {r['path']!r} not on drive")
            req.append({"file": r["file"], "path": r["path"], "on_drive": ok,
                        "sha256": sha256_file(files[r["path"]]) if r["path"] in files else None,
                        "cited_in_gold_by_filename": r["path"] in gold_paths})
        n = int(pid[1:]) + 1
        sol_file, sol_body = solution_memo(TASK_DATA / "solutions" / f"meridian_{n:04d}_solution.yaml")
        if sol_body is None:
            warnings.append(f"{pid}: world solution memo not machine-readable without PyYAML (exact comparison skipped)")
            agree = None
        else:
            agree = sol_body.strip() == gold.strip()
            if not agree:
                problems.append(f"{pid}: world solution memo differs from gold_answer.md")
        manifest["tasks"][pid] = {"world": f"meridian_{n:04d}", "required_evidence": req,
                                  "gold_cited_drive_paths": gold_paths, "world_solution_equals_gold": agree}
    manifest["unresolved_total"] = sum(len(a["unresolved"]) + len(a["obsolete_aliases"]) for a in manifest["artifacts"].values())
    manifest["partial_total"] = sum(len(a["partial"]) for a in manifest["artifacts"].values())
    write_json(OUT / "citation_manifest.json", manifest)
    return report("citation/source resolution", not problems,
                  [f"{len(manifest['artifacts'])} artifacts scanned against {len(files)} drive files; "
                   f"unresolved/obsolete={manifest['unresolved_total']} partial={manifest['partial_total']}"]
                  + problems[:40] + warnings[:10])


if __name__ == "__main__":
    sys.exit(main())
