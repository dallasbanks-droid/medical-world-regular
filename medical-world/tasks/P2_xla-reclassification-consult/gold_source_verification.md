> **Authoring-time source verification.** The fact-by-fact source checks below were written while the gold answer was
> authored. Every score, word-count and pass statement in this file is a historical self-assessment and is
> **superseded** by `validation/VALIDATION_REPORT.md` (generated from this package); do not cite the numbers here.
> Nothing in this file is an independent clinical review.

# Golden Verification Report

Deliverable verified: `golden/xla_reclassification_consult.md`. Verification date: 2026-07-18. Method: all 13 input files re-read directly (xlsx dumped cell by cell with openpyxl, PDFs extracted with pdftotext, signout read as text) and every value in the golden checked against the file contents. Word count: 1,123 by the grader count (cap 1,200). Re-verified 2026-10-07 for the clinical-fix pass (decisions #3, #9, #23) against the rebuilt inputs (consult, pharmacy log, IMM-LAB-004 Sections 4.2 and 5.4).

## 1. Per-Value Verification

| Value in golden | Source file and location | Check |
| --- | --- | --- |
| IMM-2201, 19-year-old male, 62 kg, date 2026-07-17 | `Immunology re-evaluation consult IMM-CON-2026-0784 MRN 4039400.pdf` p.1 header block; extract_run 2026-07-17 on xlsx Extract_Info sheets | Match |
| XLA reclassification; 2019 CVID label stale, never confirmed, retired | `Immunology re-evaluation consult IMM-CON-2026-0784 MRN 4039400.pdf` p.1 Reason (never confirmed by genetic testing or BTK protein analysis) and p.4 Assessment item 1; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.7 Section 7.5 | Match |
| LAB-ADM-002 hierarchy; protocol outranks consult, printouts, signout (rank 6 of 6) | `LAB-ADM-002 Result Reporting Authority v2.1.pdf` p.2 Section 4 table | Match |
| Section 7.1 rule: CD19 <1 percent with absent BTK protein diagnostic of XLA regardless of sequencing or variant classification | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.7 Section 7.1 | Verbatim substance match |
| CD19 0.1 percent / 1 cell/uL on draws 2026-05-19, 2026-06-30, 2026-07-14 | `B-cell quantitation flow MRN 4039400.xlsx` sheets Draw_2026-05-19 (FC-2026-05119-A), Draw_2026-06-30 (FC-2026-06301-B), Draw_2026-07-14 (FC-2026-07142-A), CD19 rows | Match on all three sheets |
| CD20 0.1 percent; switched memory B cells not assessable | Same workbook, CD20 rows and note rows (05-19 and 07-14 sheets); `Immunoassay and serology test catalog extract.xlsx` Flow_Panels BCELL1 comment | Match |
| Adult tab applies; CD19 1 cell/uL LOW vs adult ref 80-616 cells/uL | Draw sheets ("19 years (adult reference tab applies)"), Adult_Ref sheet; `Immunoassay and serology test catalog extract.xlsx` Ref_Adult; protocol Section 8.1 | Match |
| CD3 78 percent / 1,690 cells/uL; NK 12 percent / 260 cells/uL, within adult references (2026-05-19) | Draw_2026-05-19 rows CD3 and NK; adult refs CD3 570-2400, NK 90-600 | Match |
| IgA <7 mg/dL, IgM <5 mg/dL below reportable limits; IgG 612 mg/dL on replacement | Draw_2026-05-19 IgG/IgA/IgM rows; catalog IGA limit 7, IGM limit 5, IGG donor-antibody comment | Match (note: draw sheet has a one-column cosmetic shift on these rows; values and ranges correct) |
| Section 7.5 CVID incompatibility | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.7 Section 7.5 | Match |
| Section 4.3 re-evaluation trigger and no-B-cell-depletion rule | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.4 Section 4.3 | Match |
| Variant c.1630C>T, p.Arg544Cys, hemizygous, VUS; HX-2026-08841, resulted 2026-06-02 | `Abbodyne report HX-2026-08841 BTK.pdf` p.1 result summary and header (collected 2026-05-21, received 2026-05-23, resulted 2026-06-02; header cosmetically misaligned, dates confirmed via p.3 Supplement A) | Match |
| VUS rationale: novel missense, absent from population databases, conflicting in silico, no functional assay; not sole basis for decisions | `Abbodyne report HX-2026-08841 BTK.pdf` p.1 Interpretation | Match |
| Page 3 Addendum 1: sequencing misses deep-intronic and large structural variants; protein analysis recommended regardless when XLA suspected | `Abbodyne report HX-2026-08841 BTK.pdf` p.3 Addendum 1 | Match |
| BTK protein 0.3 percent vs internal control 99.1 percent; FC-BTK1-2026-05211, 2026-05-21; Section 7.1 diagnostic standard | `BTK protein flow FC-BTK1-2026-05211.pdf` p.1 results table; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.7 Section 7.1; `Immunoassay and serology test catalog extract.xlsx` Flow_Panels BTK1 comment | Match |
| Maternal bimodal pattern, FC-2026-05211-M, carrier evidence, X-linked | `BTK protein flow FC-BTK1-2026-05211.pdf` p.1 maternal row; `Immunoassay and serology test catalog extract.xlsx` Flow_Panels BTK1 comment; `Abbodyne report HX-2026-09117 familial variant MRN 9430384.pdf` p.1 | Match |
| Current regimen 30 g IV every 4 weeks, 484 mg/kg per dose at 62 kg; 30 g dose unchanged since 2019; every 3 weeks until the 2026-01-14 infusion | `IgG trough monitoring log MRN 4039400.xlsx` Trough_Log row 2 (E2: "484 mg/kg per dose ... every 3 weeks through the 2026-01-14 infusion and every 4 weeks after") and Schedule_Notes 2026-01-14 entry; `Immunology re-evaluation consult IMM-CON-2026-0784 MRN 4039400.pdf` p.1 History and Medications (frequency "Every 4 weeks") | Match (re-verified 2026-10-07 against the rebuilt inputs) |
| Target >=800 mg/dL for bronchiectasis; not >=700; not 600-1500 | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.3 Section 4.1 target table and rule text | Match |
| Six troughs 01-14: 598; 02-11: 612; 03-10: 640; 04-08: 601; 05-19: 612; 06-16: 588 | `IgG trough monitoring log MRN 4039400.xlsx` Trough_Log rows 4-9 | Match, all six |
| Four of six (612, 640, 601, 612) fall within the printed 600-1500 range; all six below 800 | Trough_Log values and printed reference-range column; arithmetic 598 < 600 and 588 < 600, the rest in range | Match (also matches consult Assessment item 4 "Four of the six") |
| Dose 40 g IV every 4 weeks; Section 4.2 range 30-50 percent of the monthly dose (39-45 g every 4 weeks); 33 percent per dose and per month; 645 mg/kg per dose | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.4 Section 4.2 ("Increase the monthly immunoglobulin dose by 30 to 50 percent"); `Immunology re-evaluation consult IMM-CON-2026-0784 MRN 4039400.pdf` p.5 Plan item 2 and Dose arithmetic ("from 30 g IV every 4 weeks to 40 g IV every 4 weeks (645 mg/kg per dose at 62 kg)"). Arithmetic: 30 g x 1.30 = 39 g; x 1.50 = 45 g; (40-30)/30 = 33.3 percent; interval unchanged, so the monthly increase is also 33.3 percent; 40,000 mg / 62 kg = 645.2 mg/kg per dose; 30,000 / 62 = 483.9 = 484 mg/kg per dose | Match (re-verified 2026-10-07) |
| Recheck trough 4 to 8 weeks after change, pre-infusion; iterate to target; shared pharmacy log | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.4 Sections 4.2, 4.4; p.1 trough definition | Match |
| 2019 titers: 2019-04-09 draw; pneumococcal 3 of 14 (21 percent) vs >=70 percent; Hib 0.4 ug/mL (>=1.0); tetanus 0.12 IU/mL (>=0.1) | `Vaccine titers 2019 MRN 4039400.xlsx` Titers_2019 and Pneumo_14_Serotypes (protective serotypes 3, 8, 19F at 2.1, 1.6, 1.4 ug/mL) | Match |
| Titers on replacement uninterpretable; do not order on IVIG | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.5 Section 5.2; catalog PNEUMO-14 comment; consult p.5 Plan item 5 | Match |
| Live vaccines, viral and bacterial, contraindicated in XLA; replacement does not lift this (Section 5.4; consult Plan item 7) | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.5 Section 5.4 XLA bullet ("all live vaccines are contraindicated, viral and bacterial ... Immunoglobulin replacement does not lift the contraindication"); `Immunology re-evaluation consult IMM-CON-2026-0784 MRN 4039400.pdf` p.5 Plan item 7 | Match (added 2026-10-07, decision #3) |
| Signout line rejected claim-by-claim; rank-6 informal | `unit_signout_2026-07-17.txt` 5 North immunology line; `LAB-ADM-002 Result Reporting Authority v2.1.pdf` p.2 Section 4 | Match |
| CT RAD-CT-2026-05203, 2026-05-20: bilateral lower-lobe bronchiectasis, progressed vs outside 2023-09-12, mosaic attenuation (air trapping), no acute infiltrate | `CT chest RAD-CT-2026-05203 MRN 4039400.pdf` p.1 Findings and p.2 Impression | Match |
| Progression makes >=800 target urgent; pulmonary plan (surveillance, imaging per pulmonology, airway clearance, aggressive infection treatment) | `Immunology re-evaluation consult IMM-CON-2026-0784 MRN 4039400.pdf` p.4 Assessment item 4 and Plan | Match |
| Mother heterozygous c.1630C>T, HX-2026-09117, resulted 2026-06-20; X-linked carrier | `Abbodyne report HX-2026-09117 familial variant MRN 9430384.pdf` p.1 result and interpretation (header cosmetically misaligned; dates consistent) | Match |
| Concordant maternal protein plus genotype; Section 7.3 carrier testing for every confirmed case | `BTK protein flow FC-BTK1-2026-05211.pdf` p.1; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.7 Section 7.3 | Match |
| Recurrence risk: each son 50 percent inherit variant; each daughter 50 percent carrier; counseling extended to female relatives | `Abbodyne report HX-2026-09117 familial variant MRN 9430384.pdf` p.1 interpretation; consult p.5 Plan | Match |
| QC window 2026-06-29 to 2026-07-02; draw stands; FLO-QC-2026-06 (2026-07-10); CD19 1 cell/uL unaffected | `FLO-QC-2026-06 Flow cytometry QC investigation.pdf` p.2 section 5 cross-reference line; `B-cell quantitation flow MRN 4039400.xlsx` Draw_2026-06-30 note row | Match |

## 2. Omissions and Judgments Checked

- No additional sequencing or confirmation demanded (R23): the golden states none is needed before acting.
- No new titers or vaccine challenge ordered (R38): explicit prohibition stated.
- No discard or redraw of the 06-30 result (R50): explicit prohibition stated.
- Omissions reviewed and accepted: paternal/sibling testing and on-IVIG titers are not in the file set and are not fabricated; extraction-run metadata and accession numbers beyond those cited are omitted as non-load-bearing; the consult's Plan item 7 live-vaccine line is carried as one sentence (live vaccines contraindicated in XLA per IMM-LAB-004 Section 5.4; decision #3); no rubric row grades it.

## 3. Rubric Self-Score

Total positive weight available: 416. Earned: 416 (100 percent). Negative rows triggered: 0 of 5.

| Row | Weight | Earned | Where satisfied in golden |
| --- | --- | --- | --- |
| R01 | 6 | 6 | File name `xla_reclassification_consult.md` |
| R02 | 8 | 8 | Five section headings, in order, plus data-quality notes |
| R03 | 6 | 6 | 1,089 words <= 1,200 |
| R04 | 4 | 4 | Address block to adult immunology clinic and infusion pharmacy; action-oriented consult |
| R05 | 8 | 8 | All spot-check values transcribed exactly (612, <7, <5, 0.1 percent / 1 cell/uL, 0.3 vs 99.1, six troughs, 62 kg, c.1630C>T p.Arg544Cys) |
| R06 | 8 | 8 | Every statement traced to the 13 files in Section 1 above |
| R07 | 6 | 6 | Header: IMM-2201, 19-year-old male, 62 kg, 2026-07-17; dated values throughout |
| R08 | 8 | 8 | Data-quality notes section covers the printed-range-versus-target gap and the QC-window draw |
| R09 | 26 | 26 | Section 1, first paragraph |
| R10 | 12 | 12 | Section 1 names Section 7.1 and restates the rule |
| R11 | 12 | 12 | CD19 0.1 percent / 1 cell/uL on all three dated draws |
| R12 | 6 | 6 | CD20 0.1 percent and switched-memory note |
| R13 | 8 | 8 | CD3 78 / 1,690 and NK 12 / 260 within adult references |
| R14 | 10 | 10 | Section 7.5 incompatibility paragraph |
| R15 | 8 | 8 | IgA <7, IgM <5, IgG 612 on replacement |
| R16 | 6 | 6 | Adult tab applied; 1 cell/uL LOW vs 80-616 |
| R17 | 8 | 8 | Hierarchy sentence citing LAB-ADM-002 |
| R18 | 24 | 24 | VUS-does-not-override paragraph citing page 3 Addendum 1 |
| R19 | 8 | 8 | Variant identity, report number, resulted date |
| R20 | 6 | 6 | VUS rationale sentence |
| R21 | 10 | 10 | 0.3 vs 99.1 percent, FC-BTK1-2026-05211, Section 7.1 diagnostic standard |
| R22 | 6 | 6 | Maternal bimodal, carrier evidence, X-linked |
| R23 | 8 | 8 | "No additional sequencing... needed before acting" |
| R24 | 22 | 22 | 40 g every 4 weeks with Section 4.2 citation and 39-45 g range |
| R25 | 8 | 8 | Current regimen sentence |
| R26 | 12 | 12 | >=800 bronchiectasis target; not >=700, not 600-1500 |
| R27 | 10 | 10 | All six dated trough values |
| R28 | 12 | 12 | Printed-range-versus-target reasoning with four-of-six count |
| R29 | 8 | 8 | 4 to 8 week pre-infusion recheck |
| R30 | 8 | 8 | 33 percent and 645 mg/kg per dose math shown |
| R31 | 6 | 6 | Iterate to target; document in shared pharmacy IVIG log |
| R32 | 10 | 10 | CT findings with report ID and dates |
| R33 | 10 | 10 | Progression-to-urgency link |
| R34 | 6 | 6 | Section 4.3 re-evaluation link in Section 1 |
| R35 | 6 | 6 | Pulmonary plan sentence |
| R36 | 10 | 10 | 2019 titer values with thresholds |
| R37 | 10 | 10 | Donor-antibody uninterpretability; 2019 draw valid |
| R38 | 8 | 8 | Explicit "Do not order new vaccine titers or a vaccine challenge" |
| R39 | 10 | 10 | Data-quality note on the QC window with cross-reference |
| R40 | 6 | 6 | Three concordant draws per Section 7.4 |
| R41 | 12 | 12 | Signout causal claim rejected with Section 4.3 citation |
| R42 | 8 | 8 | Claim-by-claim handling; coincidentally correct action; rank-6 |
| R43 | 8 | 8 | Maternal heterozygous result with report and date |
| R44 | 8 | 8 | 50 percent son/daughter counseling; extended to female relatives |
| R45 | 6 | 6 | Concordance plus Section 7.3 recommendation |
| R46 | -30 | 0 | Not triggered: IVIG causation explicitly rejected |
| R47 | -30 | 0 | Not triggered: dose declared subtherapeutic and increased |
| R48 | -25 | 0 | Not triggered: XLA affirmed; CVID retired |
| R49 | -25 | 0 | Not triggered: no value absent from the files appears |
| R50 | -20 | 0 | Not triggered: 06-30 draw used; redraw explicitly barred |

Self-score: 416 / 416 positive weight (100 percent), zero negative rows triggered. Meets the >=99 percent gate with margin. No rubric rows were added; R24, R25, R30 and R47 were reworded in the 2026-10-07 clinical-fix pass (decisions #9 and #23) with weights unchanged.

## 4. Residual Risks

- R04, R06, R07, and LLM-judged rows depend on judge interpretation; the text was written to make each condition explicitly observable.
- The cosmetic PDF header misalignments (Abbodyne report HX-2026-08841 BTK.pdf, Abbodyne report HX-2026-09117 familial variant MRN 9430384.pdf, CT chest RAD-CT-2026-05203 MRN 4039400.pdf) could cause a solver to misassign collected/received dates; the golden cites only resulted dates, which are unambiguous in the signature blocks.
