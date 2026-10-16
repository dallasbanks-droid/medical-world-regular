#!/usr/bin/env python3
"""Deterministic WorkspaceWorld grader (stdlib only, vendored into every bundle).

Usage (inside a bundle):
    python grader/grade.py --deliverable /path/to/deliverable [--out result.json]
    python grader/grade.py --deliverable DIR --judge anthropic:claude-opus-5-5

Scores the files in the deliverable directory against the rubric delivered beside the grader
(rubric/rubric.json, or rubric.json in the flat per-task layout); --rubric overrides it.
Score = (positive weight passed - negative weight triggered) / positive weight,
clamped to [0, 1]. Success = score >= pass_threshold, every gate row passed,
and no negative row triggered.

Check DSL (rubric.json -> criteria[].check):
  {"type": "file_exists", "path": "memo.md"}
  {"type": "word_count", "max": 1500, "min": 1}
  {"type": "sections", "patterns": ["diagnosis", ...], "ordered": true}
  {"type": "match", "all": [["alt1", "alt2"], ["alt3"]], "scope": "document"}
        CNF over regexes: every inner list needs at least one hit. Scopes:
        document | paragraph | sentence | line | section:<heading regex>.
        With a non-document scope all groups must hit inside one unit.
        Optional "none": [regex, ...] -- the unit must contain none of these
        (negation-aware checks, e.g. a sentence recommending X without "do not").
  {"type": "absent", "patterns": [...]}   passes when none match
  {"type": "max_count", "pattern": "...", "max": 0}
  {"type": "and"|"or", "checks": [...]}, {"type": "not", "check": {...}}
Deliverable text is normalized: lowercase, unicode dashes/minus to "-", micro
signs to "u", digit-grouping commas dropped (1,845 -> 1845), markdown emphasis
stripped, whitespace collapsed. Patterns are Python regexes matched with
re.IGNORECASE; they get the same dash/micro/quote mapping but nothing else, so
write numbers without grouping commas (1845, not 1,845).
Negative-weight rows describe the harmful action: they trigger when the check
passes.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

_DASHES = dict.fromkeys(map(ord, "‐‑‒–—―−"), "-")
_SUBS = [
    (re.compile(r"[µμ]"), "u"),
    (re.compile(r"≥"), ">="),
    (re.compile(r"≤"), "<="),
    (re.compile(r"[‘’]"), "'"),
    (re.compile(r"[“”]"), '"'),
    (re.compile(r"[   ]"), " "),
    (re.compile(r"(?<=\d),(?=\d{3}\b)"), ""),
    (re.compile(r"(\*\*|__|`)"), ""),
    (re.compile(r"(?<![\w*])\*(?!\s)|(?<!\s)\*(?![\w*])"), ""),
]


def normalize(text):
    text = text.translate(_DASHES)
    for rx, rep in _SUBS:
        text = rx.sub(rep, text)
    text = text.lower()
    return re.sub(r"[ \t]+", " ", text)


def _units(text, scope):
    if scope == "document":
        return [text]
    if scope == "paragraph":
        return [p for p in re.split(r"\n\s*\n", text) if p.strip()]
    if scope == "line":
        return [ln for ln in text.splitlines() if ln.strip()]
    if scope == "sentence":
        # No split after single-letter or common abbreviations ("c. auris", "e.g.", "vs.").
        parts = re.split(r"(?<=[.!?;])(?<!\b[a-z]\.)(?<!\be\.g\.)(?<!\bi\.e\.)(?<!\bvs\.)"
                         r"(?<!\bdr\.)(?<!\bno\.)(?<!\bapprox\.)(?<!\bsec\.)\s+|\n+", text)
        return [p for p in parts if p.strip()]
    if scope.startswith("section:"):
        head = _rx(scope[len("section:"):])
        out, cur, on = [], [], False
        for ln in text.splitlines():
            if re.match(r"\s*#{1,6}\s", ln):
                if on:
                    out.append("\n".join(cur))
                on = bool(head.search(ln))
                cur = [ln]
            elif on:
                cur.append(ln)
        if on:
            out.append("\n".join(cur))
        return out
    raise ValueError(f"unknown scope {scope!r}")


def _norm_pattern(p):
    # Patterns get only the character mapping (dashes, micro, quotes, >=/<=).
    # No lowercasing (would break \D \S \W \B), no comma or markdown
    # stripping (would break {0,40} and quantifiers); matching is re.I instead.
    p = p.translate(_DASHES)
    for rx, rep in _SUBS[:6]:
        p = rx.sub(rep, p)
    return p


def _rx(p):
    return re.compile(_norm_pattern(p), re.I | re.S)


class Ctx:
    def __init__(self, deliverable_dir, target):
        self.dir = Path(deliverable_dir)
        self.target = target
        self.files = {}
        if self.dir.is_dir():
            root = self.dir.resolve()
            for f in sorted(self.dir.rglob("*")):
                # Never follow symlinks: a planted link could point the grader at gold.
                if f.is_symlink() or any(p.is_symlink() for p in f.parents if root in p.resolve().parents):
                    continue
                if f.is_file() and root in f.resolve().parents:
                    try:
                        self.files[str(f.relative_to(self.dir))] = f.read_text(errors="replace")
                    except OSError:
                        pass
        self.raw = self._resolve(target)
        self.text = normalize(self.raw)

    def _resolve(self, target):
        if target in self.files:
            return self.files[target]
        # Rule 15 of the pipeline doc: a wrong filename/path must not zero the
        # content. Fall back to a case-insensitive basename match, then to the
        # sole markdown file. The file_exists row still fails.
        base = os.path.basename(target).lower()
        for k, v in self.files.items():
            if os.path.basename(k).lower() == base:
                return v
        md = [v for k, v in self.files.items() if k.lower().endswith(".md")]
        return md[0] if len(md) == 1 else ""


def run_check(check, ctx):
    """Return (passed: bool, detail: str)."""
    t = check["type"]
    if t == "file_exists":
        ok = check["path"] in ctx.files
        return ok, "present" if ok else f"missing; found {sorted(ctx.files)}"
    if t == "word_count":
        # Whitespace tokens with at least one letter/digit: like `wc -w`, minus table pipes,
        # rules and bullets, so Markdown tables do not inflate the count.
        n = sum(1 for tok in ctx.raw.split() if re.search(r"[^\W_]", tok))
        ok = check.get("min", 1) <= n <= check.get("max", 10 ** 9)
        return ok, f"{n} words"
    if t == "sections":
        heads = [normalize(ln) for ln in ctx.raw.splitlines() if re.match(r"\s*#{1,6}\s", ln)]
        idx, missing = [], []
        for p in check["patterns"]:
            rx = _rx(p)
            hit = next((i for i, h in enumerate(heads) if rx.search(h)), None)
            (missing.append(p) if hit is None else idx.append(hit))
        if missing:
            return False, f"missing sections: {missing}"
        if check.get("ordered") and idx != sorted(idx):
            return False, "sections out of order"
        return True, "all sections present"
    if t == "match":
        groups = [[_rx(p) for p in g] for g in check["all"]]
        nones = [_rx(p) for p in check.get("none", [])]
        for unit in _units(ctx.text, check.get("scope", "document")):
            if all(any(r.search(unit) for r in g) for g in groups) and not any(r.search(unit) for r in nones):
                return True, unit.strip()[:200]
        missing = [check["all"][i] for i, g in enumerate(groups)
                   if not any(r.search(ctx.text) for r in g)]
        return False, f"unmatched groups: {missing}" if missing else "groups never co-occur in scope"
    if t == "absent":
        for p in check["patterns"]:
            m = _rx(p).search(ctx.text)
            if m:
                return False, f"found {m.group(0)[:80]!r}"
        return True, "absent"
    if t == "max_count":
        n = len(_rx(check["pattern"]).findall(ctx.text))
        return n <= check["max"], f"{n} occurrences"
    if t == "and":
        res = [run_check(c, ctx) for c in check["checks"]]
        bad = [d for ok, d in res if not ok]
        return not bad, "; ".join(bad) if bad else "all subchecks pass"
    if t == "or":
        res = [run_check(c, ctx) for c in check["checks"]]
        good = [d for ok, d in res if ok]
        return bool(good), good[0] if good else "; ".join(d for _, d in res)
    if t == "not":
        ok, d = run_check(check["check"], ctx)
        return not ok, f"negated: {d}"
    raise ValueError(f"unknown check type {t!r}")


def grade(rubric, deliverable_dir, judge=None):
    ctxs = {}
    results, pos_total, pos_hit, neg_hit = [], 0, 0, 0
    gates_failed, negs_triggered = [], []
    for c in rubric["criteria"]:
        target = c.get("target", rubric["deliverables"][0]["path"])
        ctx = ctxs.setdefault(target, Ctx(deliverable_dir, target))
        ok, detail = run_check(c["check"], ctx)
        source = "deterministic"
        if judge and c.get("judge_preferred"):
            ok, detail = judge(c, ctx.raw)
            source = "judge"
        w = c["weight"]
        if w > 0:
            pos_total += w
            pos_hit += w if ok else 0
            if c.get("gate") and not ok:
                gates_failed.append(c["id"])
        elif ok:
            neg_hit += -w
            negs_triggered.append(c["id"])
        results.append({"id": c["id"], "weight": w, "category": c.get("category"),
                        "gate": bool(c.get("gate")),
                        ("triggered" if w < 0 else "passed"): ok,
                        "detail": detail, "source": source})
    score = max(0.0, min(1.0, (pos_hit - neg_hit) / pos_total)) if pos_total else 0.0
    thr = rubric.get("pass_threshold", 0.8)
    success = score >= thr and not gates_failed and not negs_triggered
    return {"task_id": rubric.get("task_id"), "score": round(score, 4), "success": success,
            "pass_threshold": thr, "positive_weight": pos_total,
            "positive_weight_passed": pos_hit, "negative_weight_triggered": neg_hit,
            "gates_failed": gates_failed, "negatives_triggered": negs_triggered,
            "criteria": results}


def _make_judge(spec):
    """Optional LLM judge for rows marked judge_preferred. spec = provider:model."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from wbtk.judge import make_judge  # only available inside the full harness checkout
    return make_judge(spec)


def default_rubric(here):
    """The rubric shipped next to this grader: bundle layout (rubric/rubric.json) or the flat
    per-task layout of the client package (rubric.json). First hit wins; None if neither exists."""
    for cand in (here / "rubric" / "rubric.json", here / "rubric.json"):
        if cand.is_file():
            return cand
    return None


def main(argv=None):
    ap = argparse.ArgumentParser()
    here = Path(__file__).resolve().parent.parent
    ap.add_argument("--deliverable", required=True)
    ap.add_argument("--rubric", help="advanced override; default is the rubric delivered beside this grader")
    ap.add_argument("--out")
    ap.add_argument("--judge", help="provider:model; use LLM verdicts for judge_preferred rows")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args(argv)
    # Packaging failures exit 2 with a plain message; they are never reported as a score of 0.
    rubric_path = Path(a.rubric) if a.rubric else default_rubric(here)
    if rubric_path is None or not rubric_path.is_file():
        searched = [str(a.rubric)] if a.rubric else [str(here / "rubric" / "rubric.json"), str(here / "rubric.json")]
        print(f"PACKAGING ERROR: rubric not found (looked in: {', '.join(searched)})", file=sys.stderr)
        return 2
    if not Path(a.deliverable).is_dir():
        print(f"INPUT ERROR: deliverable directory not found: {a.deliverable}", file=sys.stderr)
        return 2
    try:
        rubric = json.loads(rubric_path.read_text())
    except (OSError, ValueError) as exc:
        print(f"PACKAGING ERROR: rubric {rubric_path} is unreadable: {exc}", file=sys.stderr)
        return 2
    res = grade(rubric, a.deliverable, _make_judge(a.judge) if a.judge else None)
    blob = json.dumps(res, indent=2)
    if a.out:
        Path(a.out).write_text(blob)
    if not a.quiet:
        failed = [r["id"] for r in res["criteria"] if r.get("passed") is False]
        print(f"{res['task_id']}: score={res['score']} success={res['success']} "
              f"failed={failed} negatives={res['negatives_triggered']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
