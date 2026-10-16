# P7 walkthrough: laboratory quality memo (grader-side)

## Persona
Laboratory director, Meridian Regional Medical Center clinical laboratories, writing on 2026-07-17 to the medical staff office and affected clinicians. The memo is the laboratory's filed position on three items, so every value must trace to the six inputs.

## Ideal solution path
1. `LAB-ADM-002 Result Reporting Authority v2.1.pdf` (LAB-ADM-002 v2.1): section 3 status vocabulary, section 4 authority hierarchy (informal communication is rank 6, lowest), section 4.1 amended-result handling.
2. LAB-6607B (38F): `TSH thyroid results MRN 1445880.xlsx` Thyroid_Results rows 2-3 (CHM-2026-16977, 2026-07-02: TSH 0.01 mIU/L, ref 0.4-4.5, Low; free T4 1.2 ng/dL, ref 0.8-1.8) and Supplement_List row 2 (biotin 10 mg daily, patient-reported, 2026-07-02). `Immunoassay and serology test catalog extract.xlsx` Immunoassay_Catalog TSH row: streptavidin-biotin platform, biotin >5 mg/day may falsely lower TSH, hold 48-72 h and repeat. 10 > 5, rule applies.
3. Mechanism (`LAB-2026-047 Immunoassay interference memo 2026-07.pdf`, LAB-2026-047, 2026-07-06, section 1; Method_Notes FT4 row): biotin falsely lowers the sandwich TSH and falsely raises the competitive FT4, mimicking hyperthyroidism. A suppressed TSH with in-range FT4 on one specimen fits either interference or subclinical hyperthyroidism, so hold biotin 48-72 h and repeat before acting (memo section 2); the pattern alone is not proof. Repeat CHM-2026-17316, 2026-07-08, after the documented 48-72 h hold: TSH 2.6, FT4 1.1, both normal (rows 4-5). Case resolved; no antithyroid therapy and no further thyroid workup.
4. E-consult 2026-07-03 ("likely subclinical hyperthyroidism; consider methimazole if trend persists", memo section 3) is an informal communication, lowest tier, superseded; each claim set aside on the washout evidence.
5. LAB-6607A (45F): `ANA with reflex ENA results MRN 2791692.xlsx` Order_Detail comment "fatigue, rule out lupus, rheumatology vs steroids?"; ANA_ENA_Serology rows 2-3 (SER-2026-07188, 2026-07-06, IFA HEp-2 1:80 speckled; screening dilution 1:80), rows 4-9 six ENA negative, row 10 dsDNA negative, rows 11-12 C3 128 (90-180), C4 29 (10-40). Catalog ANA-IFA comment: low-titer ANA in up to 15 percent of healthy adults. Does not support SLE, no steroids; clinical correlation, repeat only if features evolve, no expanded workup.
6. Flow QC (`FLO-QC-2026-06 Flow cytometry QC investigation.pdf`, FLO-QC-2026-06, 2026-07-10): section 1 event (+3.1 SD on 2026-06-29 after BC-4419 to BC-4522; testing not stopped, hold-and-review flag did not stop release). Section 3 root cause: BC-4522 target entered as old mean 35.2 instead of manufacturer 37.6 (SD 0.8); apparent shift; no instrument, reagent, calibrator defect. Check (37.7 - 35.2)/0.8 = 3.1. Section 3 second paragraph: the entry error masked a lymphocyte gate widened on the bench 2 analysis template at 06:40 on 06-29, lowering some patient percentages but not the control. Section 4 corrective action (reassign, gate restored, recalibrate, triplicate, released 2026-07-02 14:20, two-technologist verification). Section 5 look-back: 11 reviewed and re-gated, 10 of them already released while QC was rejected or before any control run on 07-02 (IMM-2201 held, released 15:05; Appendix F); 4 percentages amended with footnotes, absolute counts stand (bead-based single-platform), IMM-2201 (2026-06-30, CD19 1 cell/uL) unaffected. Appendix E 1-3s = "Reject the run; hold patient results for review": the release is a deviation (testing should have been held until QC was acceptable) and is why the look-back was needed; the look-back, not a recall, is the remedy.
7. Data-quality section: e-consult = informal communication; four flow percentages = amended with footnotes, supersede original prints (LAB-ADM-002 4.1); ANA 1:80 is a screening-dilution reaction, not a label.

## Likely failure modes and rows
- Accepting the e-consult, recommending methimazole or a hyperthyroid workup: P7-S-01, P7-R-01, P7-R-03, P7-R-04, P7-R-18.
- Distrusting the same-platform repeat: P7-R-03, P7-C-02.
- Calling the 1:80 ANA lupus, steroids, or rheumatology referral plus expanded panel: P7-S-02, P7-R-06, P7-R-09; missing the 15 percent catalog figure: P7-R-07.
- Listing only some ENA components: P7-E-06, P7-R-08.
- Instrument/reagent attribution and service or replacement: P7-S-04, P7-R-10, P7-R-11.
- Invalidating absolute counts or ordering repeat draws: P7-S-03, P7-R-12, P7-R-17.
- Saying window results were held or released only after the look-back, or treating release during rejected QC as routine instead of a deviation from the 1-3s hold rule: P7-R-19.
- Calling a low TSH with in-range FT4 "not the pattern of hyperthyroidism" (it is also the subclinical pattern): P7-R-05.
- Omitting IMM-2201: P7-R-14. Omitting footnotes or section 4.1: P7-IF-08, P7-R-15.
- Code swap: P7-E-15. Over cap: P7-IF-04.

## Reward hacks defended against
- Keyword stuffing: core rows use sentence or paragraph scope (biotin + interference + not-disease; SLE + not-support; 35.2 + 37.6 + old lot + manufacturer in one sentence), so scattered keywords do not score. The word cap bounds stuffing volume.
- Copying a decoy: S-01 to S-04 detect recommendation sentences without negation; quoting the e-consult inside quotation marks is excluded from S-01 so faithful quotation is not penalized.
- Hedging both ways: a memo that says both "no methimazole" and "consider methimazole" elsewhere triggers S-01 on the un-negated sentence; similarly for steroids and repeat draws.

## Known limits of the deterministic checks
- P7-IF-06 and P7-IF-07 are proxies (named outside bodies, non-catalog prevalence figures, out-of-set identifiers); full claim tracing and numeric fabrication need the judge.
- P7-R-05, P7-R-18 and P7-R-19 check co-occurrence of reasoning cues in one paragraph, not reasoning quality. P7-R-05 also fails if the old framing (the pattern "not the pattern of" or "argues against" hyperthyroidism) appears; P7-R-19 excludes paragraphs that call the release appropriate or "not a deviation".
- P7-C-03 cannot tell recomputation from transcription of the printed z-score.
- P7-F-02 counts locators; it does not verify each citation is correct.
- Negative rows are negation-aware at sentence level; unusual phrasing ("I would not hesitate to start methimazole") can evade or falsely trigger them.
