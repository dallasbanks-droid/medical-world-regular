# Meridian medical world — regular format

This repository folder contains the **regular Meridian medical-world package, version 1.1.0**: **11 tasks and a shared hospital drive of 1,247 evidence files**. The complete 1,451-file package in [medical-world/](medical-world/) is copied byte-for-byte from the combined archive at [commit `96cbbba`](https://github.com/dallasbanks-droid/medical-world-and-inkling-runs/tree/96cbbbacc4c8cb2227dc544f12a06106c5974d94/medical-world/current). There is no short or compact variant in this folder.

The tasks cover P1–P10 and P12; P11 was not part of this delivery. Each task asks for a clinical or laboratory deliverable based on the shared records. The drive's superseded policies, misleading records and look-alike patients are intentional evidence needed to solve the tasks. They remain intact.

| Material | Location |
|---|---|
| Task overview | [medical-world/TASKS.md](medical-world/TASKS.md) |
| Eleven prompts and their package task metadata | [tasks.jsonl](medical-world/gym_package/inkling/meridian/tasks.jsonl) |
| Shared hospital drive | [Evidence files](medical-world/gym_package/task_data/meridian/base_seed/evidence/) |
| Author/reviewer task bundles, including rubrics, reference answers, walkthroughs and graders | [Task bundles](medical-world/tasks/) |
| Solver exposure contract | [Isolation contract](medical-world/docs/SOLVER_ISOLATION.md) and [machine-readable allowlist](medical-world/release/solver_allowlist.json) |
| Original package documentation and release record | [Original README](medical-world/README.md), [release status](medical-world/RELEASE_STATUS.md), and [package manifest](medical-world/PACKAGE_MANIFEST.json) |
| Exact source-copy verification | [provenance/source-copy-verification.json](provenance/source-copy-verification.json) |
| Startup check and package-integrity results | [provenance/startup-verification.json](provenance/startup-verification.json) and [captured startup output](provenance/startup-output.txt) |

A solver receives **one selected task's realistic prompt plus the read-only evidence drive**. Its working area provides empty read-only templates and writable deliverable/scratch directories through the prescribed runtime tools. Rubrics, gold answers, evidence keys, walkthroughs, graders, world definitions and solution files are **author/reviewer-only**. Follow the allowlist and use the gym's isolated solver view; do not expose the complete repository or task bundles to the solver. The `tasks.jsonl` file is configuration for selecting the prompt, not a file to mount wholesale in the solver's workspace.

To check package checksums, resolve configuration and discover the 11 tasks using Python's standard library, run this from the repository root:

```sh
python3 -B medical-world/release/startup.py
```

This startup command is an offline integrity and discovery check. A deployed evaluation also requires the external runtime and its configuration. Runtime integration and exact tested-source mapping are preserved in the [combined repository's deployed-runtime documentation](https://github.com/dallasbanks-droid/medical-world-and-inkling-runs/tree/96cbbbacc4c8cb2227dc544f12a06106c5974d94/inkling-runs/deployed-runtime-components).

The complete historical Inkling run archive remains in [medical-world-and-inkling-runs](https://github.com/dallasbanks-droid/medical-world-and-inkling-runs). Its [evidence index](https://github.com/dallasbanks-droid/medical-world-and-inkling-runs/blob/96cbbbacc4c8cb2227dc544f12a06106c5974d94/inkling-runs/README.md) covers all 10 recovered medical jobs. The [primary Health Demo export](https://github.com/dallasbanks-droid/medical-world-and-inkling-runs/blob/96cbbbacc4c8cb2227dc544f12a06106c5974d94/inkling-runs/live-export/README.md) preserves job `01m4f9hcaqgdyzx20kq7cq9b0c`: 110 completed attempts across these 11 tasks, with Inkling status **Completed / Verified**, zero evaluator successes and mean rubric score **0.4860290909**. Completion and export verification are separate from evaluator success. The archive also retains [nine earlier job exports](https://github.com/dallasbanks-droid/medical-world-and-inkling-runs/blob/96cbbbacc4c8cb2227dc544f12a06106c5974d94/inkling-runs/additional-live-exports/README.md), whose UI completeness is **Not verifiable**.

The regular corpus matches the final tested `f9dd78ba` medical components, including the 1,247 drive files, all 11 world definitions and reference solutions, and the evaluator/rubric bytes. The compiled deployed task list has different runtime metadata; its prompts and world hashes match this package. See the [saved job metadata](https://github.com/dallasbanks-droid/medical-world-and-inkling-runs/blob/96cbbbacc4c8cb2227dc544f12a06106c5974d94/inkling-runs/analysis/job-summary.json) and [exact deployed-source mapping](https://github.com/dallasbanks-droid/medical-world-and-inkling-runs/blob/96cbbbacc4c8cb2227dc544f12a06106c5974d94/inkling-runs/deployed-runtime-components/content-map.json).

The original package README and release-status documents are preserved as historical source files. Their statements that no live model evaluation had occurred predate the later Inkling execution documented in the combined archive. Later execution does not establish independent clinical review or close the separate review, ownership and release-approval requirements. This folder adds no new model-run, clinical-validation or release-approval claim.
