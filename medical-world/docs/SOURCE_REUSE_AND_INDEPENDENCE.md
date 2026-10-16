# Shared sources and evaluation independence

**Status: DRAFT for sign-off by the evaluation design lead.** The matrix below is computed from each task's
`evidence_key.json`; the policy text is a proposal and the open decisions are marked. Nothing here is an approved policy until signed.

## What is shared, and why
Every task is run against the same 1,247-file hospital drive (`README.md`): the model must choose its records, and file selection is scored
separately from the memo. Several storylines intersect (the same patients, the same lab-authority policy), so some
decision-relevant files are required by more than one task. Across the 11 tasks there are 52 distinct
required paths; **49 are required by two or more tasks** (`source_reuse_matrix.json` lists each one and the tasks that use it).

## Pairwise overlap (decision-relevant files required by both tasks)
| Task | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 | P9 | P10 | P12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 (required: 9) | - | 4 | 2 | 2 | 2 | 3 | 2 | 1 | 0 | 9 | 9 |
| P2 (required: 13) | 4 | - | 2 | 2 | 2 | 3 | 3 | 1 | 0 | 12 | 11 |
| P3 (required: 10) | 2 | 2 | - | 2 | 3 | 1 | 1 | 3 | 4 | 2 | 10 |
| P4 (required: 10) | 2 | 2 | 2 | - | 2 | 2 | 2 | 1 | 3 | 2 | 9 |
| P5 (required: 8) | 2 | 2 | 3 | 2 | - | 1 | 1 | 1 | 2 | 2 | 8 |
| P6 (required: 7) | 3 | 3 | 1 | 2 | 1 | - | 2 | 1 | 0 | 7 | 6 |
| P7 (required: 6) | 2 | 3 | 1 | 2 | 1 | 2 | - | 1 | 0 | 2 | 6 |
| P8 (required: 9) | 1 | 1 | 3 | 1 | 1 | 1 | 1 | - | 0 | 1 | 8 |
| P9 (required: 7) | 0 | 0 | 4 | 3 | 2 | 0 | 0 | 0 | - | 0 | 7 |
| P10 (required: 21) | 9 | 12 | 2 | 2 | 2 | 7 | 2 | 1 | 0 | - | 18 |
| P12 (required: 47) | 9 | 11 | 10 | 9 | 8 | 6 | 6 | 8 | 7 | 18 | - |

## P12 (capstone)
P12 is the linked capstone ("51 inputs" in `TASKS.md`). 46 of its 47 required paths are also required by at least one of P1-P10 (per task: P1=9, P2=11, P3=10, P4=9, P5=8, P6=6, P7=6, P8=8, P9=7, P10=18).
A solver that has already read the P1-P10 records has seen most of P12's evidence, and P12's expected answer restates
conclusions that P1-P10 reach independently.

## Proposed policy (decisions marked OPEN need the owner)
1. **Independence units.** Treat P1-P10 as separate evaluation units that share a drive. Treat P12 as a linked capstone, reported on its own and **excluded from any aggregate that is presented as independent samples**. [OPEN: confirm]
2. **Split.** No tasks are designated development vs held-out in this package. Before any model evaluation, the owner designates a development set (used to tune prompts, harness, rubrics) and a held-out set (never used for tuning). [OPEN: designate]
3. **Contamination.** Gold answers, rubrics, evidence keys, walkthroughs, hinted prompts, world solutions and validation fixtures are reviewer-only. They must not enter training data, few-shot examples, prompts, retrieval indexes or tool-visible mounts for any model under evaluation (see `SOLVER_ISOLATION.md`). A model that has seen them is contaminated for that task and for P12.
4. **Shared-source answer leakage.** Within one evaluation session a solver may carry facts from one task into another. Run each task in a fresh session; do not run P12 in a session that has run P1-P10.
5. **Before an "independent benchmark" claim.** Review each reused path in `source_reuse_matrix.json` and confirm that reuse does not hand the answer structure of one evaluation unit to another. [OPEN: owner review not yet done]
