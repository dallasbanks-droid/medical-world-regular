# Task overview

Each task is a real work request to a clinician or laboratory leader at the home hospital. The model works inside
the same 1,247-file hospital shared drive (`gym_package/task_data/meridian/base_seed/evidence`) and must choose which
records answer the request. The prompt never names files.

| Task | Request | Rubric rows | Pass | Files that carry the answer | Look-alike files on the drive |
|---|---|---|---|---|---|
| [P1](tasks/P1_scid-action-memo) | SCID critical-value action memo for infant NBS-1102 | 53 | 80% | 9 | 49 |
| [P2](tasks/P2_xla-reclassification-consult) | XLA reclassification and IVIG optimization consult (IMM-2201) | 50 | 80% | 13 | 60 |
| [P3](tasks/P3_cmv-resistance-plan) | Resistant CMV management plan for kidney transplant recipient TXC-3304 | 54 | 80% | 10 | 38 |
| [P4](tasks/P4_auris-outbreak) | Candida auris 3 West ICU outbreak investigation report (IPC-OB-2026-04) | 52 | 80% | 10 | 18 |
| [P5](tasks/P5_pve-consult) | Bartonella prosthetic valve endocarditis ID consult (IDX-5502) | 52 | 80% | 8 | 45 |
| [P6](tasks/P6_cgd-memo) | X-linked CGD diagnostic confirmation and management memo (IMM-2205) | 48 | 80% | 7 | 33 |
| [P7](tasks/P7_lab-quality-memo) | Laboratory quality memorandum: biotin TSH interference, low-titer ANA, flow QC lot-change shift | 52 | 80% | 6 | 10 |
| [P8](tasks/P8_measles-exposure-plan) | EXP-7701 measles exposure risk stratification and control plan | 64 | 80% | 9 | 15 |
| [P9](tasks/P9_asp-review) | Antimicrobial stewardship cross-cutting review for the committee (auris lock, maribavir restriction, Bartonella endocarditis, CMV assay conversion) | 55 | 80% | 7 | 25 |
| [P10](tasks/P10_iei-triage-summary) | Three-patient IEI triage summary for a combined immunology-HSCT conference | 56 | 80% | 21 | 72 |
| [P12](tasks/P12_weekend-coverage-handoff) | Weekend coverage handoff for the Diagnostics and Laboratory Consult Block (capstone, 51 inputs) | 65 | 80% | 47 | 103 |

Each task folder holds: `prompt.md` (the request as sent), `prompt_hinted.md` (same request with the approach spelled out),
`rubric.md` / `rubric.json` (weighted criteria and their checks), `gold_answer.md` and `gold_source_verification.md`,
`walkthrough.md` (ideal path, failure modes, defended shortcuts), `evidence_key.json` (which files matter; used for the
separate file-selection score), `fixtures/` (the paraphrase, trapped and blind memos the validation suite grades) and `grader/`.
