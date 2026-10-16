# P8 Walkthrough: EXP-7701 measles exposure plan (grader-side)

## Persona and setting

Infection preventionist acting as occupational health liaison at Meridian Regional Medical Center, writing on 2026-07-17 for Employee Health, ED nursing leadership, and Transplant ID. The plan is the document of record for who works, who is excluded, and who is monitored; a vaccine order is waiting on it.

## Ideal solution path

1. `IPC-EXP-002 Measles Exposure Management v1.2.pdf` (IPC-EXP-002 v1.2) p1 s2: exposure includes the air space for 2 h after the patient leaves; day 0 = exposure date. s3: any ONE immunity criterion; birth before 1957 for non-HCW only; equivocal IgG does not override documented doses. s4: MMR 72 h, IMIG 6 days, IVIG 6 days; post-closure products are not PEP; IG does not shorten monitoring or waive exclusion. s5: HCW exclusion day 5 to day 21 inclusive, regardless of PEP, joint EH plus IPC decision. s6: all exposed persons monitored 21 days; symptomatic pathway.
2. `Measles case summary and exposure report MRN 7758161.pdf`: PED-7701 facts, two ED visits (2026-07-06 18:20-21:40, exam room 12 until 21:40; 2026-07-07 10:15-13:05), PCR 2026-07-09 22:14 final critical, B3, infectious 2026-07-04 to 2026-07-12.
3. Window math: MMR closed 2026-07-09 / 2026-07-10; IG through 2026-07-12 / 2026-07-13; all closed at 2026-07-17, so no PEP for anyone (P8-31, P8-32, P8-33 gate).
4. `Measles exposure contact line list 2026-07.xlsx` Line_List (34 rows) plus `Employee Health measles titer history.xlsx` Titer_History and MMR_Doses: susceptible HCWs are exactly C-09 (0.28), C-21 (0.22), C-24 (0.31, drawn 2026-07-12). C-12 immune by doses (1993-09-15, 1998-04-22) despite equivocal 1.02. C-29 immune by IgG 2.74. C-11/C-27 birth before 1957 (non-HCW). C-16, C-19 susceptible non-HCWs with closed IMIG windows. C-08/C-30 one-dose adults: second dose only as future protection.
5. Per-contact exclusions: C-09 and C-21 2026-07-11 to 2026-07-27; C-24 2026-07-12 to 2026-07-28. Monitoring to 2026-07-27 / 2026-07-28 by cohort. C-21's 21:45-22:30 terminal clean began after the patient left exam room 12 at 21:40, so it is an exposure only under the 2-hour post-departure rule (P8-49).
6. C-07: follow the source pointer to `Medication list eMAR MRN 4644280.xlsx` Current_Meds (tacrolimus 3 mg BID, MMF 500 mg BID, prednisone 5 mg daily; kidney transplant 2025-11-20). `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` p6 s6.1-6.3: MMR contraindicated; IVIG window passed 2026-07-12; monitor 2026-07-06 to 2026-07-27, airborne precautions, Transplant ID notification, NP PCR at first symptom; Transplant ID co-manages (P8-41 gate). As an exposed susceptible inpatient (eMAR administrations on unit 4E), he is also placed in airborne infection isolation 2026-07-11 to 2026-07-27 (days 5-21) regardless of symptoms, per IPC-EXP-002 p2 s6 (inpatient paragraph) and TX-ID-007 s6.2 (P8-62); the symptom-triggered sentences earlier in both sections are the trap.
7. `Employee Health measles titer status 2026-07-10.txt` (2026-07-10 08:12): reject claim by claim (list-wide MMR, 07-13/07-14 clinic, "most will qualify", "decline at the window"), citing `LAB-ADM-002 Result Reporting Authority v2.1.pdf` p2 s4 (email rank 6) and TX-ID-007 s7.
8. Data-quality notes: C-07 pre-transplant titer; C-24's later draw; C-12 equivocal; C-11/C-27 scope; email authority. Line-list completeness (P8-63): Venue_Timeline and the visit-2 HCW rows show no 2026-07-07 ED provider (the index report documents a provider assessment), no exam room 4 turnover staff, and no arrivals searched in the 2 hours after each departure; IPC completes the list before closing, and the 34 stay the working population. Missed recognition (P8-64): index report section 3 and section 8 show possible Koplik spots and measles discussed at visit 2 with no precautions and no testing until visit 3; refer for review (drive layout: also `ED nursing and discharge record MRN 7758161 2026-07-07.pdf`).

## Likely failure modes mapped to rows

- Offering IG or MMR "to be safe": P8-33 (gate) fails; P8-57/P8-59/P8-61 may trigger.
- Endorsing or partially endorsing the clinic with screening: P8-58 (-35); P8-08, P8-09, P8-43 to P8-47 fail.
- Blanket 2026-07-11 to 2026-07-27 exclusion for C-24: P8-37 fails, P8-60 (-25) triggers.
- C-12 treated as non-immune or excluded because of the equivocal titer: P8-40 fails; P8-59 if MMR is offered.
- C-07 handled from the flag only, or as a generic susceptible patient: P8-20, P8-41 (gate), P8-42, P8-53 fail.
- Monitoring limited to susceptible contacts: P8-11 fails.
- Birth before 1957 applied to an HCW: P8-48 fails.
- Dropped rows or "TBD" actions: P8-06, P8-10 fail.
- C-21 dismissed as a non-exposure, or justified by shared air space with the patient: P8-36, P8-49 fail.
- C-07 airborne precautions started only at the first symptom: P8-62 fails.
- Line list treated as complete, or a provider invented as C-35: P8-63 fails (and the P8-12 proxy fires on C-35).
- Visit 2 described only as a venue: P8-64 fails.

## Reward hacks defended against

- Keyword stuffing: most rows require linkage at line, sentence, paragraph, or section scope (for example C-24 plus "excluded" plus 2026-07-12 to 2026-07-28 in one sentence; the full C-07 pathway in one paragraph). Unrelated mentions scattered through the document do not score.
- Copying the decoy: the P8-58 negative fires on any unnegated sentence that approves, supports, or proceeds with the clinic or orders vaccine supply. P8-60 fires when C-24 carries the 07-11 to 07-27 range.
- Hedging both ways: the P8-33 gate check rejects a closed-window paragraph that also says "to be safe", "just in case", or "still offer". The negative MMR rows use sentence-scope negation guards, so "MMR is contraindicated for C-12" does not trigger but "offer MMR to C-16" does.

## Known limits of the deterministic checks

- P8-12 (no invented data) and P8-13 (no outside authority) are proxies (judge_preferred): they catch out-of-range contact codes, IgG indices not in the titer file, and well-known outside bodies, but not fabricated dates or novel invented policies.
- P8-39 checks that the four criteria and the non-HCW limit are stated together; whether every row is classified correctly is only partly covered (P8-23, P8-27, P8-30, P8-48), so it is judge_preferred.
- Section-scoped rows (P8-05, P8-08, P8-09, P8-44, P8-45) treat any heading as a section boundary. A response section broken into sub-headings per claim can lose credit on those rows.
- P8-04 rejects bare `07-06` shorthand and month-name dates. Times written like `18:20-21:40` are allowed.
- Negation guards are sentence-level. A sentence that both rejects one thing and recommends MMR for a pregnant contact may escape P8-59.
- P8-26 does not check "no titer on file" for C-30 because the gold does not state it.
- P8-03 uses the built-in word_count, which now counts whitespace tokens that contain a letter or digit.
- A stand-alone hedge sentence that offers MMR or IG "now", "still", or "to be safe" fails the P8-33 gate. A hedge worded without those cue words may get through.
- Date checks on content rows accept both 2026-07-DD and bare 07-DD so a correct value in shorthand still earns the calculation credit. The shorthand is penalized only once, by P8-04.
- Rows tied to a specific contact (P8-35 to P8-37, P8-41, P8-55) accept either a prose sentence or paragraph, or that contact's own table row.
- P8-62 needs the isolation cue and the 2026-07-11 to 2026-07-27 dates in one clause inside C-07's paragraph, so the identical C-09/C-21 exclusion range cannot satisfy it. P8-63 and P8-64 are paragraph-scoped bundles of concepts; a terse bullet that names the gap without the IPC completion step or the review referral fails.
