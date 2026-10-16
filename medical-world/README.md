# Meridian immuno/micro tasks (package version 1.1.0)

Eleven realistic clinical and laboratory work requests (P1-P10, P12), each graded by a weighted, deterministic rubric.
**Release status: see `RELEASE_STATUS.md`.** Do not distribute as an evaluable package until every open gate there is closed.

## What the model faces
- A single shared hospital drive of 1,247 files (PDF, spreadsheets, email, text): policies, lab reports, chart notes,
  logs, correspondence, and look-alike records of other patients and superseded policy versions.
- A colleague's request that names patients and events but no files. The model must find the right records, reconcile
  conflicts using the hospital's current policies, and write the deliverable.
- Scoring: the memo is graded on the rubric (pass at 80%, every gated row, no harmful recommendation). File selection
  (which records were opened and cited, and whether a look-alike was relied on) is scored separately.

## What the model is shown
Only the prompt and the drive (`docs/SOLVER_ISOLATION.md`, `release/solver_allowlist.json`). The rubric, gold answer, file key,
walkthrough, world and solution files are reviewer-only; run the model through `gym_package` so it never sees them.

## Start here (clean unpack, Python 3 standard library only)
```
python3 release/startup.py          # verify checksums, resolve config/tasks, discover all 11 tasks
python3 release/run_all.py          # startup + citations + lineage + isolation + default graders + validation
python3 tasks/P1_scid-action-memo/grader/grade.py --deliverable <dir>    # default grader command (no --rubric needed)
```
To run in the gym: `WBTK_MERIDIAN_ENV_ID=<id> python3 release/startup.py --render-pgym`, then `pgym run` (see `gym_package/inkling/meridian/pgym.yaml.template`).
The environment id is supplied at deployment and is not stored in the archive. `tasks.jsonl` here is this package's own task listing; the gym's
`compile_tasks` produces the canonical rows in a full wbtk checkout.

## Contents
- `TASKS.md`: one-page overview of the eleven tasks.
- `tasks/`: per task, the prompt, rubric, gold answer, walkthrough, file key, fixtures and grader (reviewer-only).
- `gym_package/`: the runnable package (`task_data/meridian` holds the worlds, solutions and the shared drive; `inkling/meridian` the config, task listing and pgym template).
- `release/`: the release checks and the solver allowlist. `validation/`: generated reports. `docs/`: isolation, source reuse, clinical review status.
- `PACKAGE_MANIFEST.json`: version, build timestamp, source revision and SHA-256 of every file.

## Validation
Generated from this package by `release/validate.py` (`validation/VALIDATION_REPORT.md`): gold, empty, one-line, paraphrase, trapped and blind
memos; direct ablation of every positive criterion; and source-level counterfactuals (date, entity linkage, numeric value, authority/policy, citation).
That is automated structural validation only. No empirical model evaluation and no independent clinical expert review has been performed
(`docs/CLINICAL_REVIEW_STATUS.md`).
