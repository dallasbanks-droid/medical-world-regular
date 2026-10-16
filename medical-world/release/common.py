"""Shared helpers for the release checks. Standard library only: every check runs from a fresh unpack.

The package root is the directory above release/. Nothing here reads anything outside it."""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GYM = ROOT / "gym_package"
TASK_DATA = GYM / "task_data" / "meridian"
DRIVE = TASK_DATA / "base_seed" / "evidence"
INKLING = GYM / "inkling" / "meridian"
TASKS = ROOT / "tasks"
OUT = ROOT / "validation"

CITED_EXT = ("pdf", "xlsx", "csv", "eml", "txt", "png")
_TOKEN_RX = re.compile(r"[^\s/\\\[\]()\"'`,;<>|]+?\.(?:%s)\b" % "|".join(CITED_EXT), re.I)


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_text(t):
    return hashlib.sha256(t.encode("utf-8")).hexdigest()


def drive_files():
    """relative path (posix) -> absolute Path, for every file on the shared drive."""
    return {p.relative_to(DRIVE).as_posix(): p for p in sorted(DRIVE.rglob("*")) if p.is_file()}


def drive_by_name(files=None):
    out = {}
    for rel in (files or drive_files()):
        out.setdefault(rel.rsplit("/", 1)[-1], []).append(rel)
    return out


def task_dirs():
    return sorted((p for p in TASKS.iterdir() if p.is_dir()), key=lambda p: int(re.match(r"P(\d+)_", p.name).group(1)))


def pid_of(d):
    return re.match(r"(P\d+)_", d.name).group(1)


def load_json(p):
    return json.loads(Path(p).read_text())


def deliverable_name(task_dir):
    return load_json(task_dir / "rubric.json")["deliverables"][0]["path"]


def solution_memo(path):
    """(file, body) of a world solution YAML. Uses PyYAML when installed; otherwise reads the literal block
    the exporter writes (`memo:` / `file:` / `body: |`). Returns (None, None) when it cannot be read exactly."""
    text = Path(path).read_text()
    try:
        import yaml  # noqa: PLC0415
        d = yaml.safe_load(text)
        return d["memo"]["file"], d["memo"]["body"]
    except ImportError:
        pass
    m = re.search(r"^memo:\n  file: (\S+)\n  body: \|(\d?[+-]?)\n((?:    .*\n|\n)*)", text, re.M)
    if not m:
        return None, None
    lines = m.group(3).split("\n")
    body = "\n".join(ln[4:] if ln.startswith("    ") else ln for ln in lines)
    return m.group(1), body


def artifact_files():
    """Every shipped text artifact that may cite a drive file (the drive itself is the corpus, not an artifact)."""
    out = []
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file() or DRIVE in p.parents or "__pycache__" in p.parts:
            continue
        if p.suffix.lower() in (".md", ".json", ".jsonl", ".yaml", ".yml", ".txt", ".template"):
            out.append(p)
    return out


def scan_citations(text, by_name, name_rx):
    """Resolve drive-file citations in `text`. Returns (resolved{name: [relpaths]}, partial[str], unresolved[str])."""
    resolved, spans = {}, []
    for m in name_rx.finditer(text):
        resolved[m.group(0)] = by_name[m.group(0)]
        spans.append((m.start(), m.end()))
    partial, unresolved = [], []
    for m in _TOKEN_RX.finditer(text):
        tok = m.group(0).strip(".:")
        if any(s <= m.start() and m.end() <= e for s, e in spans):
            continue
        if tok in by_name:
            resolved[tok] = by_name[tok]
        elif any(n.endswith(tok) for n in by_name):
            partial.append(tok)
        else:
            unresolved.append(tok)
    return resolved, sorted(set(partial)), sorted(set(unresolved))


def name_regex(by_name):
    names = sorted(by_name, key=len, reverse=True)
    return re.compile("(?<![A-Za-z0-9_])(?:" + "|".join(re.escape(n) for n in names) + ")(?![A-Za-z0-9_])")


def report(name, ok, lines, out=None):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}")
    for ln in lines:
        print("   " + ln)
    return 0 if ok else 1


def write_json(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=1, sort_keys=False) + "\n")


if __name__ == "__main__":
    sys.exit("import me")
