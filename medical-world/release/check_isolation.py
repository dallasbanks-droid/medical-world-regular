#!/usr/bin/env python3
"""Release check CD-01 / QC-24: the solver-visible mount contains the authorized evidence drive and nothing else.

    python3 release/check_isolation.py

Builds the solver mount exactly as release/solver_allowlist.json defines it (in a temp dir), then tests:
  allowed     every drive file is present, byte-identical to the allowlist manifest, and readable; mount is read-only
  prohibited  no reviewer-only file (rubric, gold, key, walkthrough, grader, world, solution, validation, docs) is in the
              mount by name or by content hash; no reviewer marker or copied gold passage appears in any drive text
Binary formats are searched as text when pypdf/openpyxl are importable, and byte-for-byte otherwise (reported)."""
import hashlib
import os
import re
import shutil
import stat
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import *  # noqa: E402,F403

MARKERS = [r"gold[_ ]answer", r"golden[- ]verification", r"evidence_key",
           r"rubric\.(?:json|md)", r"walkthrough\.md", r"meridian_00\d\d", r"world_file_aliases", r"solver_allowlist",
           r"reviewer[- ]only", r"\bWBTK\b"]
SHINGLE = 12


def words(t):
    return re.findall(r"[a-z0-9]+", t.lower())


def extract(path):
    sfx = path.suffix.lower()
    try:
        if sfx == ".pdf":
            from pypdf import PdfReader  # noqa: PLC0415
            return "\n".join((pg.extract_text() or "") for pg in PdfReader(str(path)).pages), "text"
        if sfx == ".xlsx":
            import openpyxl  # noqa: PLC0415
            wb = openpyxl.load_workbook(str(path), data_only=True, read_only=True)
            return "\n".join(",".join("" if v is None else str(v) for v in r) for ws in wb for r in ws.iter_rows(values_only=True)), "text"
    except ImportError:
        return path.read_bytes().decode("latin-1"), "bytes"
    except Exception:  # noqa: BLE001
        return path.read_bytes().decode("latin-1"), "bytes"
    if sfx == ".png":
        return "", "skipped"
    return path.read_bytes().decode("utf-8", "replace"), "text"


def main():
    allow = load_json(ROOT / "release" / "solver_allowlist.json")
    files = drive_files()
    problems, lines = [], []
    tmp = Path(tempfile.mkdtemp(prefix="solver-mount-"))
    try:
        mount = tmp / "workdir"
        (mount / "evidence").mkdir(parents=True)
        for d in allow["solver_visible"]["writable_dirs"] + allow["solver_visible"]["readonly_empty_dirs"]:
            (mount / d).mkdir()
        h = hashlib.sha256()
        for rel, src in files.items():
            dst = mount / "evidence" / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            h.update(rel.encode() + b"\0" + sha256_file(src).encode() + b"\n")
        manifest_hash = h.hexdigest()
        # ---- allowed
        spec = allow["solver_visible"]["evidence"]
        if len(files) != spec["file_count"]:
            problems.append(f"drive has {len(files)} files, allowlist says {spec['file_count']}")
        if manifest_hash != spec["manifest_sha256"]:
            problems.append("drive content differs from the allowlist manifest hash")
        unreadable = [rel for rel in files if not os.access(mount / "evidence" / rel, os.R_OK)]
        if unreadable:
            problems.append(f"allowed evidence unreadable: {unreadable[:3]}")
        lines.append(f"allowed: {len(files)} drive files readable, manifest sha256 {manifest_hash[:16]}")
        for p in sorted((mount / "evidence").rglob("*"), reverse=True):  # contract: evidence is read-only
            p.chmod(p.stat().st_mode & ~(stat.S_IWUSR | stat.S_IWGRP | stat.S_IWOTH))
        ro = [p for p in (mount / "evidence").rglob("*") if p.is_file() and os.access(p, os.W_OK)]
        if ro and os.geteuid() != 0:
            problems.append(f"{len(ro)} evidence files still writable after read-only mode")
        extra = sorted(p.name for p in mount.iterdir() if p.name not in {"evidence", *allow["solver_visible"]["writable_dirs"], *allow["solver_visible"]["readonly_empty_dirs"]})
        if extra:
            problems.append(f"mount has entries outside the allowlist: {extra}")
        # ---- prohibited: by name and by hash
        reviewer = [p for p in ROOT.rglob("*") if p.is_file() and DRIVE not in p.parents and p.name != ".DS_Store" and "__pycache__" not in p.parts]
        r_hash = {sha256_file(p): p for p in reviewer}
        r_names = {p.name for p in reviewer if p.name in set(allow["reviewer_only_names"])}
        hits = []
        for rel, src in files.items():
            if sha256_file(src) in r_hash:
                hits.append(f"{rel} == {r_hash[sha256_file(src)].relative_to(ROOT)}")
            if rel.rsplit("/", 1)[-1] in set(allow["reviewer_only_names"]):
                hits.append(f"{rel} has a reviewer-only file name")
        problems += [f"reviewer material in mount: {h_}" for h_ in hits]
        lines.append(f"prohibited (name/hash): checked {len(reviewer)} reviewer files against the mount, {len(hits)} hits")
        # ---- prohibited: content markers and copied gold passages
        row_ids = sorted({c["id"] for d in task_dirs() for c in load_json(d / "rubric.json")["criteria"] if re.match(r"P\d+-", c["id"])})
        mk = [re.compile(m, re.I) for m in MARKERS] + [re.compile(r"\b" + re.escape(i) + r"\b") for i in row_ids]
        own = {}
        for d in task_dirs():
            k = load_json(d / "evidence_key.json")
            own[pid_of(d)] = {r["path"] for r in k["required"] + k["supporting"]}
        gold = {}
        for d in task_dirs():
            w = words((d / "gold_answer.md").read_text())
            gold[pid_of(d)] = {" ".join(w[i:i + SHINGLE]) for i in range(len(w) - SHINGLE + 1)}
        modes = {"text": 0, "bytes": 0, "skipped": 0}
        marker_hits, copy_hits = [], []
        for rel in files:
            text, mode = extract(mount / "evidence" / rel)
            modes[mode] += 1
            for rx in mk:
                m = rx.search(text)
                if m:
                    marker_hits.append(f"{rel}: {m.group(0)!r}")
                    break
            if mode == "text":
                w = words(text)
                sh = {" ".join(w[i:i + SHINGLE]) for i in range(len(w) - SHINGLE + 1)}
                for pid, g in gold.items():
                    if rel in own[pid]:
                        continue  # the task's own evidence legitimately shares text the gold quotes
                    n = len(sh & g)
                    if n >= allow["gold_copy_shingle_limit"]:
                        copy_hits.append(f"{rel}: {n} of {len(g)} {SHINGLE}-word passages of {pid} gold")
        problems += [f"reviewer marker in drive: {x}" for x in marker_hits[:20]]
        problems += [f"gold passage copied into drive: {x}" for x in copy_hits[:20]]
        lines.append(f"prohibited (content): {modes['text']} files searched as text, {modes['bytes']} byte-level, "
                     f"{modes['skipped']} images skipped; {len(marker_hits)} marker hits, {len(copy_hits)} gold-copy hits")
        if modes["bytes"]:
            lines.append("note: install pypdf and openpyxl for full text search of PDF/XLSX content")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    write_json(OUT / "isolation_result.json", {"ok": not problems, "lines": lines, "problems": problems,
                                               "allowlist_version": allow["version"]})
    return report("solver/reviewer isolation", not problems, lines + problems)


if __name__ == "__main__":
    sys.exit(main())
