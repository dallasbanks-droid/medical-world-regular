# Release status (package 1.1.0)

**Go / no-go: NO-GO for distribution as a runnable, independently validated evaluation package.** The code-fixable gates below pass; the open items need people, a real gym run, or both.

| Gate | Item | Status | Evidence |
|---|---|---|---|
| CD-01 | Package config resolves; placeholder removed; startup from clean unpack | PASS (offline; re-run on the fresh unpack, `RELEASE_RECORD.json`) - `pgym run` through the real gym **not verified** (needs a wbtk checkout, Docker, the Inkling env id) | `release/startup.py`, `gym_package/inkling/meridian/{config.yaml,tasks.jsonl,pgym.yaml.template}` |
| CD-01 / QC-24 | Solver/reviewer isolation | PASS for mount content and file tools; **container isolation for bash not demonstrated** | `release/check_isolation.py`, `validation/solver_session_transcript.md`, `docs/SOLVER_ISOLATION.md` |
| CD-02 / QC-21 | Default grader invocation works for all 11 tasks | PASS | `release/check_graders.py`, `validation/default_grader_runs/` |
| CD-04 / QC-04 | One canonical answer/citation layer; zero unresolved citations | PASS | `release/check_citations.py`, `validation/citation_manifest.json` |
| CD-03 / QC-21 | P7 gold within word cap, scored 1.0 | PASS | `validation/VALIDATION_REPORT.md` |
| CD-05 / QC-22,23 | Validation rebuilt from the package, every positive criterion ablated, source-level counterfactuals | PASS (structural only) | `validation/VALIDATION_REPORT.md` |
| CD-06 | Evidence-map / inspection-log lineage | PASS | `release/check_lineage.py`, `validation/lineage_report.json` |
| QC-08/09/11 | Independent clinical and policy review | **OPEN** - not performed; no clinical-validation claim may be made | `docs/CLINICAL_REVIEW_STATUS.md` |
| QC-20 | Shared-source / independence policy | **DRAFT** - matrix computed; owner sign-off and split designation open | `docs/SOURCE_REUSE_AND_INDEPENDENCE.md` |
| - | Named owners, sign-offs | **OPEN** - no names were supplied | - |
