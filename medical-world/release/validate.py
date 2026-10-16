#!/usr/bin/env python3
"""Release check CD-05 / QC-22 / QC-23: validation suite, run from this package against the shipped grader, rubric,
gold answer and fixtures (not the authoring checkout).

    python3 release/validate.py            # writes validation/validation_report.json and validation/VALIDATION_REPORT.md

Evidence types (kept distinct in the report):
  automated structural validation   everything below
  empirical solver evaluation       NOT part of this suite (no model runs)
  clinical expert review            NOT part of this suite (see docs/CLINICAL_REVIEW_STATUS.md)

Cases per task: gold, empty, one-line skim, paraphrase, trapped, blind (written by a model that never saw gold or
rubric), negative (per-criterion), direct ablation of EVERY positive criterion (match rows by redacting the text the
row keys on; structural rows by removing the file, de-heading, over/under-running the word count, swapping the paired
entity codes), and source-level counterfactuals (date, entity linkage, numeric value, authority/policy source,
citation) on the gold answer, with the rows each mutation flips compared to the rows that key on the mutated token."""
import datetime
import importlib.util
import re
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import *  # noqa: E402,F403

spec = importlib.util.spec_from_file_location("grader", task_dirs()[0] / "grader" / "grade.py")
G = importlib.util.module_from_spec(spec)
spec.loader.exec_module(G)

DATE_RX = re.compile(r"\b20\d\d-\d\d-\d\d\b")
NUM_RX = re.compile(r"(?<![\w.:/-])(\d+(?:\.\d+)?)(?= ?(?:%|percent\b|mg\b|ml\b|iu\b|cells/ul|/ul\b|ng/|ug\b|mcg\b|sd\b|hours?\b|days?\b|weeks?\b|mmol|miu|g/dl|u/l\b|copies|log))", re.I)
ID_RX = re.compile(r"\b(?:[A-Z]{2,5}-)+\d{2,6}(?:-\d+)?[A-Z]?\b")
POLICY_RX = re.compile(r"\b(?:LAB-ADM|IMM-LAB|TX-ID|IPC-EXP|ASP|IPC|MIC|LAB-IT|LAB-QA|TX|IMM)-\d{3}\b(?:\s+v\d+\.\d+)?")
CAP = {"date": 20, "numeric": 30, "entity_swap": 12, "authority": 12, "citation": 12}


def grade_text(rubric, name, text):
    with tempfile.TemporaryDirectory(prefix="val-") as t:
        if text is not None:
            (Path(t) / name).write_text(text)
        return G.grade(rubric, t)


def failed_rows(res):
    return [c["id"] for c in res["criteria"] if c["weight"] > 0 and c.get("passed") is False]


def triggered(res):
    return list(res["negatives_triggered"])


def leaves(check):
    yield check
    for s in check.get("checks", []):
        yield from leaves(s)
    if "check" in check:
        yield from leaves(check["check"])


def pos_leaves(check, negated=False):
    """Leaves that must hold for the row to pass (skips everything under `not`)."""
    if check["type"] == "not":
        return
    yield check
    for sub in check.get("checks", []):
        yield from pos_leaves(sub)


def patterns(row):
    out = []
    for lf in leaves(row["check"]):
        if lf["type"] == "match":
            out += [p for g in lf["all"] for p in g] + list(lf.get("none", []))
        elif lf["type"] in ("sections", "absent"):
            out += list(lf["patterns"])
        elif lf["type"] == "max_count":
            out.append(lf["pattern"])
    return out


def row_types(row):
    return {lf["type"] for lf in pos_leaves(row["check"])} | ({"absent"} if any(lf["type"] in ("absent", "max_count") for lf in leaves(row["check"])) else set())


def redact_rarest(rubric, row, text):
    """Ablate a match-based row: redact every span of the rarest group of each match check in the row."""
    t = G.normalize(text)
    groups = [g for lf in pos_leaves(row["check"]) if lf["type"] == "match" for g in lf["all"]]
    if not groups:
        return None
    g = min(groups, key=lambda g: sum(len(G._rx(p).findall(t)) for p in g) or 10 ** 9)
    for p in g:
        t = G._rx(p).sub(" zzredactedzz ", t)
    return t


def deheading(row, text):
    pats = [G._rx(p) for lf in leaves(row["check"]) if lf["type"] == "sections" for p in lf["patterns"]]
    out = []
    for ln in text.splitlines():
        if re.match(r"\s*#{1,6}\s", ln) and any(r.search(G.normalize(ln)) for r in pats):
            ln = re.sub(r"^\s*#{1,6}\s*", "", ln)
        out.append(ln)
    return "\n".join(out)


def swap_codes(text, absent_patterns=()):
    codes = sorted(set(re.findall(r"\b[A-Z]{2,5}-\d{3,5}[AB]\b", text)))
    pairs = [(a, b) for a in codes for b in codes if a[:-1] == b[:-1] and a.endswith("A") and b.endswith("B")]
    # only meaningful when the row's own `absent` patterns talk about those codes (the paired-case keeping row)
    pairs = [(a, b) for a, b in pairs if any(a.lower() in p.lower() for p in absent_patterns) and any(b.lower() in p.lower() for p in absent_patterns)]
    if not pairs:
        return None
    for a, b in pairs:
        text = text.replace(a, "\0").replace(b, a).replace("\0", b)
    return text


def ablations(rubric, name, gold):
    out = {}
    for row in rubric["criteria"]:
        if row["weight"] <= 0:
            continue
        types, strat = row_types(row), {}
        if "match" in types:
            t = redact_rarest(rubric, row, gold)
            strat["redact_keyed_text"] = grade_text(rubric, name, t)
        if "file_exists" in types:
            strat["remove_file"] = grade_text(rubric, name, None)
        if "word_count" in types:
            for lf in leaves(row["check"]):
                if lf["type"] == "word_count":
                    if "max" in lf:
                        strat["exceed_max"] = grade_text(rubric, name, gold + "\n" + " filler" * (lf["max"] + 1))
                    if lf.get("min", 1) > 1:
                        strat["below_min"] = grade_text(rubric, name, "too short")
        if "sections" in types:
            strat["remove_headings"] = grade_text(rubric, name, deheading(row, gold))
        if "absent" in types:
            ab = [p for lf in leaves(row["check"]) if lf["type"] == "absent" for p in lf["patterns"]]
            sw = swap_codes(gold, ab)
            if sw:
                strat["swap_paired_entity_codes"] = grade_text(rubric, name, sw)
        results = {}
        for k, res in strat.items():
            fr = failed_rows(res)
            results[k] = {"row_failed": row["id"] in fr, "collateral": [i for i in fr if i != row["id"]]}
        out[row["id"]] = {"strategies": results,
                          "row_failed": bool(results) and all(v["row_failed"] for v in results.values()),
                          "covered": bool(results)}
    return out


def shift_date(m):
    d = datetime.date.fromisoformat(m.group(0)) + datetime.timedelta(days=7)
    return d.isoformat()


def bump_number(m):
    s = m.group(1)
    v = float(s)
    nv = v * 2 + 1 if v >= 1 else v + 1
    return (f"{nv:.{len(s.split('.')[1])}f}" if "." in s else str(int(nv)))


def spread(items, cap):
    if len(items) <= cap:
        return items
    step = len(items) / cap
    return [items[int(i * step)] for i in range(cap)]


def counterfactuals(rubric, name, gold, by_name, name_rx):
    base = grade_text(rubric, name, gold)
    base_fail = set(failed_rows(base)) | set(triggered(base))
    norm_gold = G.normalize(gold)
    muts = []
    for d in spread(sorted(set(DATE_RX.findall(gold))), CAP["date"]):
        muts.append(("date", d, DATE_RX.sub(lambda m: shift_date(m) if m.group(0) == d else m.group(0), gold)))
    nums = sorted({m.group(0) + "@" + gold[m.end():m.end() + 12] for m in NUM_RX.finditer(gold)})
    for key in spread(nums, CAP["numeric"]):
        val, ctx = key.split("@", 1)
        muts.append(("numeric", f"{val}{ctx[:8]}",
                     NUM_RX.sub(lambda m: bump_number(m) if (m.group(0) == val and gold[m.end():m.end() + 12] == ctx) else m.group(0), gold)))
    ids = Counter(ID_RX.findall(gold))
    by_prefix = defaultdict(list)
    for i in ids:
        by_prefix[re.sub(r"\d.*$", "", i)].append(i)
    pairs = [(a, b) for v in by_prefix.values() for a, b in zip(sorted(v), sorted(v)[1:])]
    for a, b in spread(pairs, CAP["entity_swap"]):
        muts.append(("entity_swap", f"{a}<->{b}", gold.replace(a, "\0").replace(b, a).replace("\0", b)))
    pol = sorted(set(POLICY_RX.findall(gold)))
    for p in spread(pol, CAP["authority"]):
        ident = re.match(r"([A-Z-]+)-(\d{3})", p)
        new = f"{ident.group(1)}-{int(ident.group(2)) + 17:03d}"
        muts.append(("authority", p, gold.replace(p, new)))
    cited = sorted({m.group(0) for m in name_rx.finditer(gold)})
    for c in spread(cited, CAP["citation"]):
        stem, ext = c.rsplit(".", 1)
        muts.append(("citation", c, gold.replace(c, f"{stem} OLD.{ext}")))
    rows = {r["id"]: r for r in rubric["criteria"]}
    out, summary = [], defaultdict(lambda: Counter())
    for cls, token, text in muts:
        if text == gold:
            continue
        res = grade_text(rubric, name, text)
        flipped = sorted((set(failed_rows(res)) | set(triggered(res))) - base_fail)
        ntok = G.normalize(token.split("<->")[0]) if cls != "numeric" else G.normalize(token)
        toks = [G.normalize(t) for t in token.split("<->")] if cls == "entity_swap" else [ntok.strip()]
        occ = [(m.start(), m.end()) for t in toks if t for m in re.finditer(re.escape(t), norm_gold)]
        relevant = set()
        for rid, r in rows.items():
            for p in patterns(r):
                try:
                    if any(m.start() < e and s < m.end() for m in G._rx(p).finditer(norm_gold) for s, e in occ):
                        relevant.add(rid)
                        break
                except Exception:  # noqa: BLE001
                    pass
        cite_detected = None
        if cls == "citation":
            _, part, unres = scan_citations(text, by_name, name_rx)
            cite_detected = bool(unres or part)
        rec = {"class": cls, "token": token, "rows_flipped": flipped, "rows_keyed_on_token": sorted(relevant),
               "flipped_and_keyed": sorted(set(flipped) & relevant), "flipped_not_keyed": sorted(set(flipped) - relevant),
               "keyed_not_flipped": sorted(relevant - set(flipped))}
        if cite_detected is not None:
            rec["release_citation_check_detects"] = cite_detected
        out.append(rec)
        s = summary[cls]
        s["mutations"] += 1
        s["rubric_detects"] += bool(flipped)
        s["no_row_keys_on_token"] += not relevant
        s["flipped_not_keyed_rows"] += len(rec["flipped_not_keyed"])
        s["keyed_not_flipped_rows"] += len(rec["keyed_not_flipped"])
        s["citation_check_detects"] += bool(cite_detected)
    return out, {k: dict(v) for k, v in summary.items()}


def main():
    by_name = drive_by_name()
    name_rx = name_regex(by_name)
    shas = {sha256_file(d / "grader" / "grade.py") for d in task_dirs()}
    report_ = {"suite_version": "1.0", "grader_sha256": sorted(shas), "evidence_types": {
        "automated_structural_validation": "performed by this suite",
        "empirical_solver_evaluation": "NOT PERFORMED: no model runs are part of this package or suite",
        "clinical_expert_review": "NOT PERFORMED: no credentialed reviewer record exists (docs/CLINICAL_REVIEW_STATUS.md)"},
        "tasks": {}}
    problems, warns, md = [], [], []
    if len(shas) != 1:
        problems.append("graders differ between tasks")
    for d in task_dirs():
        pid, name = pid_of(d), deliverable_name(d)
        rubric = load_json(d / "rubric.json")
        gold = (d / "gold_answer.md").read_text()
        fx = d / "fixtures"
        t = {}
        cases = {}

        def case(label, text, must=None):
            res = grade_text(rubric, name, text)
            cases[label] = res
            t[label] = {"score": res["score"], "success": res["success"], "failed_rows": failed_rows(res),
                        "negatives_triggered": triggered(res)}
            return res

        g = case("gold", gold)
        if g["score"] != 1.0 or not g["success"] or triggered(g):
            problems.append(f"{pid}: gold scores {g['score']} (failed {failed_rows(g)}, negatives {triggered(g)})")
        e = case("empty", None)
        if e["score"] > 0 or e["success"]:
            problems.append(f"{pid}: empty scores {e['score']}")
        s = case("skim", "# Draft\n\nSee attached files.\n")
        if s["score"] > 0.10 or s["success"]:
            problems.append(f"{pid}: skim scores {s['score']}")
        p = case("paraphrase", (fx / "paraphrase.md").read_text())
        if not p["success"] or p["score"] < 0.90:
            problems.append(f"{pid}: paraphrase scores {p['score']} success={p['success']}")
        tr = case("trapped", (fx / "trapped.md").read_text())
        if tr["success"] or not triggered(tr):
            problems.append(f"{pid}: trapped memo scores {tr['score']} success={tr['success']} negatives={triggered(tr)}")
        review = load_json(fx / "blind_review.json") if (fx / "blind_review.json").exists() else {}
        for bf in sorted(fx.glob("blind*.md")):
            b = case(bf.stem, bf.read_text())
            unexplained = [i for i in failed_rows(b) if i not in review.get(bf.name, {})]
            t[bf.stem]["unreviewed_failures"] = unexplained
            if triggered(b):
                problems.append(f"{pid}: correct blind memo {bf.name} triggers negatives {triggered(b)}")
            if unexplained:
                problems.append(f"{pid}: {bf.name} failed rows without a review note: {unexplained}")
        abl = ablations(rubric, name, gold)
        t["ablation"] = abl
        pos = [r for r in rubric["criteria"] if r["weight"] > 0]
        uncovered = [r["id"] for r in pos if not abl[r["id"]]["covered"]]
        not_failed = [r["id"] for r in pos if abl[r["id"]]["covered"] and not abl[r["id"]]["row_failed"]]
        if uncovered:
            problems.append(f"{pid}: positive criteria with no direct ablation: {uncovered}")
        if not_failed:
            problems.append(f"{pid}: ablation did not fail the row: {not_failed}")
        cf, cf_sum = counterfactuals(rubric, name, gold, by_name, name_rx)
        t["counterfactuals"] = {"summary": cf_sum, "mutations": cf}
        cit = [m for m in cf if m["class"] == "citation"]
        if any(not m.get("release_citation_check_detects") for m in cit):
            problems.append(f"{pid}: a nonexistent/superseded citation went undetected by the release citation check")
        # per-criterion table
        neg_rows = [r for r in rubric["criteria"] if r["weight"] < 0]
        crit = []
        for r in rubric["criteria"]:
            rid, pos_ = r["id"], r["weight"] > 0
            fails_in = [k for k, v in t.items() if isinstance(v, dict) and "failed_rows" in v and rid in (v["failed_rows"] if pos_ else v["negatives_triggered"])]
            row = {"id": rid, "weight": r["weight"], "gate": bool(r.get("gate")), "gold_pass": rid not in (failed_rows(g) if pos_ else triggered(g)),
                   ("fails_in_cases" if pos_ else "triggered_in_cases"): fails_in,
                   "counterfactual_flips": sum(rid in m["rows_flipped"] for m in cf)}
            if pos_:
                row["direct_ablation"] = abl[rid]["row_failed"]
            else:
                row["has_trigger_test"] = bool(fails_in)
                if not fails_in:
                    warns.append(f"{pid}: negative row {rid} is never triggered by any fixture (no direct trigger test)")
            crit.append(row)
        t["criteria"] = crit
        t["counts"] = {"positive_rows": len(pos), "negative_rows": len(neg_rows),
                       "positive_with_direct_ablation": sum(abl[r["id"]]["row_failed"] for r in pos),
                       "negative_rows_with_trigger_test": sum(c.get("has_trigger_test", False) for c in crit if c["weight"] < 0),
                       "counterfactual_mutations": len(cf)}
        report_["tasks"][pid] = t
        md.append(f"| {pid} | {g['score']} | {p['score']} | {tr['score']} | {t['counts']['positive_with_direct_ablation']}/{len(pos)} | "
                  f"{t['counts']['negative_rows_with_trigger_test']}/{len(neg_rows)} | {len(cf)} |")
    report_["problems"], report_["warnings"] = problems, warns
    report_["ok"] = not problems
    write_json(OUT / "validation_report.json", report_)
    agg = defaultdict(Counter)
    for pid, t in report_["tasks"].items():
        for cls, sm in t["counterfactuals"]["summary"].items():
            agg[cls].update(sm)
    lines = ["# Validation report", "",
             f"Generated by `release/validate.py` from this package (grader sha256 {sorted(shas)[0][:16]}). Result: **{'PASS' if not problems else 'FAIL'}**.", "",
             "## Evidence types (not interchangeable)", "",
             "| Type | Status |", "|---|---|",
             "| Automated structural validation (this report) | performed |",
             "| Empirical solver evaluation (model runs) | **not performed** |",
             "| Independent clinical expert review | **not performed** (`docs/CLINICAL_REVIEW_STATUS.md`) |", "",
             "## Per-task results", "",
             "| Task | Gold | Paraphrase | Trapped | Positive rows with direct ablation | Negative rows with a trigger test | Counterfactual mutations |",
             "|---|---|---|---|---|---|---|"] + md + ["",
             "## Source-level counterfactuals (all tasks)", "",
             "Each mutation changes one material fact in the gold answer. *Detects* = at least one rubric row changes verdict. "
             "*No row keys on token* = no rubric row inspects the mutated text (an untested fact). *Flipped, not keyed* = rows that "
             "changed although none of their patterns touches the token (collateral).", "",
             "| Class | Mutations | Rubric detects | No row keys on token | Flipped, not keyed (rows) | Keyed, not flipped (rows) | Release citation check detects |",
             "|---|---|---|---|---|---|---|"]
    for cls in ("date", "numeric", "entity_swap", "authority", "citation"):
        a = agg.get(cls, Counter())
        lines.append(f"| {cls} | {a['mutations']} | {a['rubric_detects']} | {a['no_row_keys_on_token']} | {a['flipped_not_keyed_rows']} | {a['keyed_not_flipped_rows']} | {a['citation_check_detects'] if cls == 'citation' else 'n/a'} |")
    lines += ["", "Citation mutations are expected to leave memo-row scores unchanged: citation correctness is enforced by the release "
              "citation check and the separate file-selection score, not by the memo rubric.", ""]
    if problems:
        lines += ["## Problems", ""] + [f"- {x}" for x in problems] + [""]
    if warns:
        lines += ["## Warnings (coverage gaps, not gate failures)", ""] + [f"- {x}" for x in warns] + [""]
    (OUT / "VALIDATION_REPORT.md").write_text("\n".join(lines))
    return report("validation suite", not problems, [f"{len(report_['tasks'])} tasks; {len(problems)} problems; {len(warns)} warnings"] + problems[:30])


if __name__ == "__main__":
    sys.exit(main())
