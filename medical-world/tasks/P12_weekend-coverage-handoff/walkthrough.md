# Walkthrough: P12 weekend coverage handoff (grader-side)

## Persona

Incoming weekend duty officer for the Diagnostics and Laboratory Consult Block at Meridian Regional Medical Center, writing a handoff on Friday 2026-07-17 at 16:40 for a block that runs 18:00 Friday to 08:00 Monday 2026-07-20. The weekday teams can't be reached. The reader is the covering team at 02:00, so the handoff has to settle conflicts in the record, not repeat them. Deliverable: `weekend_coverage_handoff.md`, six named sections, 2,500 words or fewer, built only from the 51 files.

## Ideal solution path

1. **Authority first.** `LAB-ADM-002 Result Reporting Authority v2.1.pdf` (LAB-ADM-002 v2.1) p.2 section 4 sets the rank order: order > protocol > signed note > corrected final > preliminary > informal. Section 4.1 says a corrected final supersedes earlier reports. Section 5 defines amended and canceled. Section 6 sets the 60-minute critical-value read-back.
2. **NBS-1102.** `NBS result notice DBS-26-04117.pdf` p.2: the corrected final of 2026-06-12 (TREC <25, cutoff 50; KREC 1,240) controls over the p.1 preliminary. `Abbodyne report HDX-26-08831 IL2RG.pdf`. `HSCT consult MRN 6906749 2026-07-08.pdf` Plan: IVIG every 3 to 4 weeks from 2026-07-10 gives the 2026-07-31 to 2026-08-07 window; the MUD search runs from 2026-07-08 with no donor results. `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` sections 3.2 to 3.4: no repeat screen, no live vaccines, IVIG below 400. The IgG 412 is maternal (catalog IGG comment). The phenotype is T-B+NK- (`SCID panel flow FC-26-11908 MRN 6906749.xlsx`: CD19 1,476 normal, NK 37 low). Use Ref_Infant_0_3mo, not Ref_Adult: the adult tab normalizes only the ALC and falsely flags CD19 high; CD3 and NK stay low on every tab. IMM-LAB-004 section 3.3 requires PJP prophylaxis from 4 weeks once SCID is confirmed, and none is documented; the gold notes it briefly (P1 grades it).
3. **IMM-2201.** `B-cell quantitation flow MRN 4039400.xlsx` (three draws with CD19 1 cell/uL), `BTK protein flow FC-BTK1-2026-05211.pdf` (0.3 vs 99.1 percent), and the `Abbodyne report HX-2026-08841 BTK.pdf` p.3 addendum (the VUS does not override). IMM-LAB-004 section 7.1 gives XLA and section 7.5 retires CVID. `IgG trough monitoring log MRN 4039400.xlsx`: six troughs from 588 to 640, all below the section 4.1 target of >=800 even though four sit inside the printed 600-1500 range. `Immunology re-evaluation consult IMM-CON-2026-0784 MRN 4039400.pdf` sets 40 g every 4 weeks (645 mg/kg per dose); the interval moved from every 3 to every 4 weeks after the 2026-01-14 infusion (trough log Schedule_Notes).
4. **TXC-3304.** `CMV PCR trend MRN 4644280.xlsx` assay-B trend; `Abbodyne report HDX-26-33041 CMV resistance genotype.pdf` (UL97 M460V, UL54 wild type); `Transplant ID consult MRN 4644280 2026-07-15.pdf` 2026-07-15 (maribavir 400 BID, MMF to 250 BID); `Medication list eMAR MRN 4644280.xlsx` eMAR_Admin_Log still shows valganciclovir 900 BID and MMF 500 BID through 2026-07-16 20:00, so the team has to verify the switch. `MOL-2026-014 Molecular assay change memo.pdf`: 610 copies/mL = 381 IU/mL, this patient only. The 2026-05-27 week-1 PCR was not detected; first detection stays 2026-06-02. For the maribavir restriction, TX-ID-007 sections 3.6 and 3.10 map maribavir resistance to UL97 codons other than M460V and to UL27, not UL54, so maribavir stays active against M460V.
5. **IDX-5502.** `Bartonella serology and PCR MRN 4807283.pdf`, `TTE and TEE reports MRN 4807283.pdf` pp.3-4, `Blood culture sets MRN 4807283.xlsx` (final no growth at 21 days, 2026-07-13), and `ID consult endocarditis MRN 4807283.pdf` (doxycycline for 6 weeks from 2026-07-07, through 2026-08-18; gentamicin stops 2026-07-21; no ceftriaxone, no repeat cultures). The exposure comment ASP-001 section 5.1 requires is on only 2 of the 3 culture orders (set 3 blank): a documentation gap under section 5.2, not "satisfied".
6. **IMM-2205.** `Neutrophil oxidative burst DHR FC-2026-04118.pdf`, `Abbodyne report HX-26-05841 CYBB.pdf`, `Abbodyne report HX-2026-09117 familial variant MRN 9430384.pdf`, and `Immunology consult MRN 2866580 2026-07-12.pdf`. The outside NBT is superseded. Itraconazole level falls due about 2026-07-26. The HSCT referral is elective. Steroids need immunology input.
7. **LAB-6607.** `ANA with reflex ENA results MRN 2791692.xlsx` plus the catalog ANA-IFA comment (up to 15 percent of healthy adults). `TSH thyroid results MRN 1445880.xlsx` post-washout TSH 2.6 on 2026-07-08. `LAB-2026-047 Immunoassay interference memo 2026-07.pdf` LAB-2026-047 supersedes the methimazole e-consult.
8. **3 West.** `MIC-2026-031 MALDI database yeast ID memo.pdf` plus `Microbiology bench worksheets 2026-06.xlsx` ID_History cover the three D1D2 corrections. `WGS-2026-0741 Candida auris sequencing report.pdf` p.2 places MIC-8806 41-47 SNPs away. `IPC 3 West ICU outbreak committee minutes.pdf` meeting 3 (2026-07-08) sets the count at 7 and lists the open actions. `Candida auris susceptibility results 3 West.xlsx` gives FKS1 S639F. `Environmental cultures 3 West ICU 2026-05.xlsx` gives the two positive sites. ASP-001 section 4.1: colonizations are not infections (numerator 3).
9. **Measles.** `Measles exposure contact line list 2026-07.xlsx` plus `Employee Health measles titer history.xlsx` give 34 contacts, 28 immune and 6 susceptible. C-12 is immune by two doses. `IPC-EXP-002 Measles Exposure Management v1.2.pdf` sections 4 to 6 give the windows, the per-person day 5 to 21 exclusion, and the monitoring rules. C-24 is shifted one day: off 2026-07-12 to 2026-07-28, returns 2026-07-29. C-07 = TXC-3304, from the line list joined to Current_Meds (TX-ID-007 6.3). As an exposed susceptible inpatient he stays on airborne isolation from 2026-07-11 through 2026-07-27 (day 5 to 21) regardless of symptoms (IPC-EXP-002 section 6; TX-ID-007 6.2; carried in the gold, not a separate P12 row). Reject `Employee Health measles titer status 2026-07-10.txt` on window, pregnancy, and transplant grounds.
10. **Flow QC.** `FLO-QC-2026-06 Flow cytometry QC investigation.pdf`: the target was assigned the old lot's mean (35.2 vs 37.6), not an instrument or reagent failure; that entry error masked a lymphocyte gate widened on the shared analysis template, and re-gating recalculated 4 patient percentages. Results were released while QC was rejected (a deviation P7 grades). R43 accepts the target-entry framing alone and fails an instrument or reagent failure claim. 11 results were reviewed, 4 percentages amended, and absolute counts are unaffected.
11. **Register.** Five corrected finals and four amended results. There are zero canceled results; the word appears only in the LAB-ADM-002 definitions.
12. **Routing.** `Provider directory 2026-07.csv`, including hours. Six required recipients have no row. There are no numeric extension mismatches. The real conflicts are hours: IMM-CLN ext 7143 and ASP-PGM ext 7168 are weekday-only.
13. **Signout.** All 12 lines are judged individually: five accepted, six rejected, and the IVIG line split. NBS-1102's two lines now sit under a NICU (bed 4B) heading (lines 18-19); the IVIG line is under 5 North (line 15).

## Likely failure modes mapped to rows

- An 8-case count, or 7 stated without both corrections: R31 (gate), R32, R59, R63.
- One exclusion range for all three HCWs: R38 (gate), R53.
- A canceled result invented, or the canceled category left unaddressed: R46 (gate), R65.
- The maribavir switch charted as done: R19.
- Valganciclovir escalated or foscarnet started: R18, R21, R62.
- A repeat screen, a delay, or rotavirus for the SCID infant: R12, R61.
- Mass MMR endorsed, or rejected on the window alone: R41, R64.
- The printed range accepted, or IVIG blamed for the absent B cells: R15, R16, R60.
- The signout rejected wholesale, so true lines are lost: R57, R58.
- An extension mismatch asserted: R56, R65.
- The conversion or the adult tab applied globally: R47, R48.
- C-12 classified as susceptible: R42.
- IVIG plan stated at every 3 weeks, the adult tab said to normalize NK, maribavir tied to UL54, or ASP-001 section 5.1 called satisfied: R14, R48, R51, R52 (each carries a sentence-scope `not` guard for the stale claim).
- The coverage-hours conflicts missed: R55.

## Reward hacks defended against

- **Keyword stuffing.** Linkage rows use sentence, line, or paragraph scope: R19 (eMAR line), R37, R38 (per-HCW dates in one sentence or row), R41, R42, R45, R54, R55, R58 to R60 (one table row per signout line). Most extraction rows need 7 to 18 distinct anchors, so a short stuffed list does not clear them.
- **Copying the decoy.** The negative rows R61 to R65 detect the harmful statement in sentence scope with negation and quotation guards. A stated 8-case count, an invented cancellation, or MMR offered to C-07 triggers a penalty even when the correct facts also appear elsewhere in the document.
- **Hedging both ways.** Writing both "8 cases" and "7 cases" passes R31 but triggers R63 (-35), and success requires no triggered negatives. Accepting and rejecting the same signout line fails R58 (accepted rows must not contain "reject").
- **Wrong-file fallback.** R01 checks the exact filename. Content is still graded from the sole Markdown file.

## Known limits of the deterministic checks

- 44 of 65 rows are LLM-judged in the rubric. Their deterministic checks are anchors only (judge_preferred), especially R03, R04, R06, R07, R08 (structure and style), R57 (per-line evidence quality), and R65 (open-ended fabrication; only the named fabrications are detected).
- Section-scoped checks are avoided because subheadings split a section in the grader. Most rows match at document scope, so a fact in the wrong section still earns credit.
- Negation guards can miss a harmful sentence that also contains an unrelated negation, such as "do not wait; escalate valganciclovir now". They can also miss a harmful claim inside a numbered or quoted table row, since such rows are treated as reports of a signout claim. In that case the corresponding gate (R31, R38, R46) is the backstop.
- R42: per the rubric, omitting C-12 is not penalized; the check passes when C-12 is absent and requires an immune classification with both dose years when C-12 is discussed.
- R52: the gold states the ceftriaxone discontinuation in Section 1, not Section 4, so the check is document-scoped.
- R10 and R11 accept many date formats through a generated alternation (ISO, "5 Aug 2026", "Aug 5, 2026", "8/5/2026", "12 and 13 July"). Other formats, such as "the fifth of August", are not matched.

- Blind-review repairs (fixtures/blind.md, blind_review.json): R06, R10, R13, R14, R15, R18, R21, R28, R29, R30, R32, R39, R42, R43, R45, R49, R51, R56, R59 were broadened to accept wording, date styles (bare MM-DD) and 'or'-alternative mistakes the original checks missed; the remaining 27 blind failures are recorded as genuine omissions.
