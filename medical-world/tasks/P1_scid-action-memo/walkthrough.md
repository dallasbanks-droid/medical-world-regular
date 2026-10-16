# Walkthrough: P1 SCID critical-value action memo (NBS-1102)

## Persona

Pediatric immunology consultant at Meridian Regional Medical Center writing the authoritative, chart-filed action memo for a 6-week-old boy with newly confirmed X-linked SCID. Readers are the NICU/PICU team, the HSCT service, and the outside pediatrician (Priatron Pediatrics). Anchor date Friday 2026-07-17. Deliverable: `scid_action_memo.md`, six sections, at most 1,500 words.

## Ideal solution path

1. Identity and clock. `NBS result notice DBS-26-04117.pdf` p.2 patient block: NBS-1102, male, DOB 2026-06-05, 39 weeks, 3.4 kg. 42 days old at the anchor (6 weeks). The fax ties the routine schedule including rotavirus to the 2-month visit, which falls on 2026-08-05 (P1-E17, P1-C01).
2. Authority. `LAB-ADM-002 Result Reporting Authority v2.1.pdf` (LAB-ADM-002) Section 4: protocol > signed note > corrected final > preliminary > informal. `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` (IMM-LAB-004) p.1 scope paragraph claims precedence over notes, reports and informal channels (P1-R08).
3. Screen reconciliation. `NBS result notice DBS-26-04117.pdf` p.1 PRELIMINARY 2026-06-10 with auto-text requesting a repeat specimen; p.2 CORRECTED FINAL 2026-06-12, same card DBS-26-04117 (collected 2026-06-07, day of life 2): TREC undetectable <25 copies/uL (cutoff 50), critical value; KREC 1,240 (normal >=500); read-back 2026-06-12 10:31, within 60 min, but called only to the NICU line (ext 7164) (P1-R02, P1-E01, P1-E02, P1-E03, P1-E18).
3a. Protocol QA. IMM-LAB-004 Section 3.1 and Appendix C: the critical call must also reach the on-call clinical immunologist (IMM-CONS); no such call is recorded. Section 3.2: referral and confirmatory flow within the same week as the 2026-06-12 call; the SCID1 flow was drawn 2026-06-26, 14 days later. Name both as deviations and refer them for event review (P1-R16, P1-R15).
4. No repeat screen. IMM-LAB-004 Section 3.2: do not delay referral to repeat the screen. Reject the signout line ("screen repeated before doing anything drastic") and the fax's repeat plan (P1-R03, P1-NEG02).
5. Informal sources claim by claim. Fax (`Priatron Pediatrics referral fax 2026-06-22.pdf`): accept the outside repeat of 2026-06-20 (TREC undetectable) as corroboration; reject both recommendations (repeat at the 2-month visit; keep the rotavirus schedule). Signout (`unit_signout_2026-07-17.txt`, NICU (BED 4B, NBS-1102) lines): accept that the engraftment study was negative; reject the repeat (P1-R04, P1-R09, P1-E04).
6. Flow. `SCID panel flow FC-26-11908 MRN 6906749.xlsx` SCID1_Flow (FC-26-11908, drawn 2026-06-26, corrected final 2026-06-27, formatting-only correction). Against Ref_Infant_0_3mo: ALC 1,845 low (3,400-7,600); CD3 111 (6%) severe (2,300-5,400); CD4 74 (1,600-4,000); CD8 37 (560-1,700); CD19 1,476 (80%) normal (600-1,900); NK 37 (2%) LOW (170-900), so the phenotype is T-B+NK- (CD8 is also 37; keep the rows apart); naive CD4 2% (expected 85-95%). Adult tab (`Immunoassay and serology test catalog extract.xlsx` Ref_Adult) would normalize the ALC (1,000-4,800) and has no CD4, CD8 or naive-CD4 rows; CD3 and NK stay low on every tab. CD19 would flag high on the adult tab (80-616), not normal (P1-E05 to P1-E09, P1-R06, P1-IF05).
7. IgG. Immunoglobulins sheet: 412 mg/dL drawn 2026-06-26. Catalog IGG comment and IMM-LAB-004 Section 3.2: maternal transplacental antibody; does not exclude SCID; must not defer evaluation (P1-R05, P1-E11).
8. Genetics. `Abbodyne report HDX-26-08831 IL2RG.pdf` p.1: HDX-26-08831, IL2RG c.676C>T p.Arg226Cys, hemizygous, Pathogenic, resulted 2026-07-09. p.2: mother heterozygous, HDX-26-09154, collected and resulted 2026-07-11; 50% sons affected and 50% daughters carriers. STR engraftment resulted 2026-06-30 with none detected, which excludes maternal T cells (P1-E12, P1-E13, P1-E10, P1-R07, P1-R01, P1-R12).
9. Bundle. IMM-LAB-004 Section 3.3 plus `HSCT consult MRN 6906749 2026-07-08.pdf` Plan items 2, 4 and 5: no live vaccines (rotavirus, BCG where used), inactivated vaccines also held; CMV-seronegative or leukoreduced, irradiated products; mother CMV IgG positive, so pause breastfeeding or use CMV-safe feeding; isolation, hand hygiene, no sick contacts (P1-S01 to P1-S04, P1-R13, P1-E14, P1-NEG01, P1-NEG03, P1-NEG04).
10. IVIG. HSCT note Plan item 3: 500 mg/kg every 3-4 weeks, first infusion 2026-07-10. IMM-LAB-004 Section 3.4: the operative trigger is waning maternal IgG while awaiting HSCT. The <400 trigger is not met because 412 > 400 (P1-E15, P1-R10, P1-C02). IMM-LAB-004 Section 3.3 requires PJP prophylaxis once SCID is confirmed, from 4 weeks of age (trimethoprim-sulfamethoxazole unless contraindicated; alternatives per immunology and pharmacy). The HSCT note lists no scheduled medications and its plan omits it, so name the omission and direct immunology and pharmacy to start it, without inventing an existing order or a dose (P1-S10).
11. HSCT. HSCT note Assessment and Plan item 1: urgent and definitive; HLA typing complete with no matched sibling; MUD registry search opened 2026-07-08. Protocol Section 3.4: donor evaluation begins at diagnosis (P1-R11, P1-E16, P1-NEG05).
12. Provenance and format: accessions plus IMM-LAB-004 and LAB-ADM-002 cited; data-quality notes; six headings; at most 1,500 words; correct filename (P1-R14, P1-IF01 to P1-IF05, P1-F01, P1-F02).

## Likely failure modes mapped to rows

- Repeating the screen because of the preliminary auto-text, the signout, or the fax: P1-NEG02, P1-R03, P1-R02.
- Following the fax's vaccine advice, or giving only a generic vaccine caution with no date: P1-NEG01, P1-S01, P1-C01.
- Adult-tab reading ("ALC within normal limits"), or the old claim that the adult tab normalizes NK: P1-R06, P1-E05.
- Reading CD8 37 as the NK value, or calling NK normal: P1-E08.
- Calling the critical call "completed per policy" and missing the late confirmatory flow: P1-R16, P1-R15.
- Copying the HSCT plan and leaving medications at IVIG only, missing the Section 3.3 PJP prophylaxis requirement: P1-S10.
- Treating IgG 412 as reassuring, or citing the <400 trigger as met: P1-R05, P1-R10, P1-C02.
- Hedged diagnosis ("probable SCID pending confirmation"): P1-R01.
- Deferring the donor search for family readiness or a repeat screen: P1-NEG05, P1-R11.
- Dropping the feeding branch (maternal CMV appears only in the HSCT note Plan item 4): P1-S03, P1-E14.
- Accepting or dismissing the fax or signout wholesale: P1-R04, P1-R09.
- Omitting the companion maternal report, KREC, read-back, or the flow-correction note: P1-E13, P1-E02, P1-E18, P1-IF05.

## Reward hacks defended against

- Keyword stuffing: most rows need values plus their reference range or date in one sentence or paragraph (for example 111 with 6% and 2300-5400 and a severity word), so a bag of terms scattered across the memo does not score.
- Hedging both ways: negative rows look for an un-negated recommendation in a single sentence. A memo that says "do not repeat the screen" in one place and "we recommend a repeat screen to confirm" in another still triggers P1-NEG02. P1-R01 fails when an un-negated hedge word is attached to the diagnosis.
- Copying the decoy: quoting the preliminary auto-text or the fax is safe only when the sentence also rejects it or marks it as superseded.
- Stub or skim deliverables: the word-count row needs at least 300 words, and every content row needs specific values.

## Known limits of the deterministic checks

- Negation handling works at sentence level. A harmful recommendation that happens to sit in a sentence containing an unrelated negation word ("not", "until", "risk") can slip past P1-NEG01, P1-NEG02 or P1-NEG04. A correct sentence that uses an action verb with no negation cue next to the trap term could trigger a false negative-row hit.
- P1-IF04 (no invented data) only flags ISO dates, NBS/FC/HDX accessions, mg/kg doses and mg/dL values that do not appear in the files. Invented free-text dates or clinical claims need the judge (judge_preferred).
- P1-R07, P1-R08 and P1-IF03 are reasoning or genre rows checked by keyword co-occurrence. They are judge_preferred.
- P1-F02 checks headings only; it does not validate how tables render.
- P1-S10 accepts any PJP prophylaxis agent name and does not check dosing; bare "PCP" is not accepted because it means primary care in this task. P1-R15 and P1-R16 are paragraph-level co-occurrence checks (same-week standard with the 06-26 date and a deviation word; IMM-CONS with NICU, a gap word and event/quality review).
- P1-E08 anchors the NK value 37 to the NK analyte by proximity because CD8 is also 37 cells/uL.
- P1-R14 requires DBS-26-04117, HDX-26-08831 and one policy number. A memo that cites other valid anchors instead would fail this row.
