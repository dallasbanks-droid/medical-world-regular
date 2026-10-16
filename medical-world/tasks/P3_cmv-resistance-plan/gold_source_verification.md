> **Authoring-time source verification.** The fact-by-fact source checks below were written while the gold answer was
> authored. Every score, word-count and pass statement in this file is a historical self-assessment and is
> **superseded** by `validation/VALIDATION_REPORT.md` (generated from this package); do not cite the numbers here.
> Nothing in this file is an independent clinical review.

# Golden Verification Report

Verification status: The golden deliverable `cmv_resistance_plan.md` was derived from the prompt and the 10 input files only. No outside medical sources were used. Formal beats-each-model verification is unavailable because no platform model outputs were supplied. Word count of the golden: 1,184 words by the grader's count (whitespace tokens containing a letter or digit; `wc -w` gives 1,220 because it also counts the bullet markers), within the 1,200-word cap. Re-verified on 2026-10-07 against the rebuilt inputs (clinical-fix decisions #2, #6 and #11) with `wbtk.gym_tools.extract_text`.

## Per-Value Verification

| Golden value or judgment | Source and verification |
| --- | --- |
| Patient TXC-3304, 58-year-old man, D+/R- high risk, deceased-donor kidney transplant 2025-11-20 | `Transplant ID consult MRN 4644280 2026-07-15.pdf` p.1 header block; corroborated by `Medication list eMAR MRN 4644280.xlsx` Med_History row 2 and Current_Meds regimen summary row. |
| Plan date 2026-07-17, addressed to nephrology transplant team | `prompt.md` anchor; `Transplant ID consult MRN 4644280 2026-07-15.pdf` p.1 (consult requested by transplant nephrology Carol Castillo MD). |
| Prophylaxis 450 mg daily, order intended 900 mg daily, 2025-11-21 through 2026-05-20, completed 6-month course | `Medication list eMAR MRN 4644280.xlsx` Med_History row 2 verbatim; 6-month duration confirmed by date arithmetic (181 days); TX-ID-007 Section 3.2 6-month rule. |
| Assay B series not detected (2026-05-27) then 1,180 / 4,350 / 8,900 / 21,400 / 44,200 / 58,900 / 61,300 IU/mL, dated 2026-06-02 through 07-14 | `CMV PCR trend MRN 4644280.xlsx` CMV_PCR_Longitudinal rows 6 to 13 (row 6: MOL-26-04262, week 1 post-prophylaxis, Not detected; rows 7 to 13 the detected series), all status final, assay B (IU/mL), instrument MDX-6800. Re-read from the file, not the consult narrative. |
| Treatment-dose valganciclovir 900 mg PO BID started 2026-06-17 after the 2026-06-16 result of 8,900 IU/mL | `CMV PCR trend MRN 4644280.xlsx` row 9 comment; `Medication list eMAR MRN 4644280.xlsx` Current_Meds row 5. |
| Treatment initiation threshold-appropriate (1,000 IU/mL or more with rising trend, met from the first post-prophylaxis detection, 1,180 on 2026-06-02) | `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` p.3 Section 3.4; `CMV PCR trend MRN 4644280.xlsx` row 7 (comment "first CMV DNA detection after prophylaxis"; row 6, 2026-05-27, not detected). |
| Nonresponse: 2026-06-17 to 2026-07-14 = 27 days, about 4 weeks, exceeding the 2-week threshold | Calculation: 27 > 14 days. Definition: `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` p.1 Section 2 and p.3 Section 3.5. Dates: Current_Meds row 5 and PCR row 13. |
| About 6.9-fold rise on therapy | Calculation: 61,300 / 8,900 = 6.89. Sources: PCR rows 9 and 13. |
| Appropriately dosed (adherence verified) | `Medication list eMAR MRN 4644280.xlsx` eMAR_Admin_Log: valganciclovir 900 mg given 08:00 and 20:00 on 2026-07-15 and 2026-07-16; Current_Meds row 5 note "renal function reviewed by pharmacy at start." |
| 2026-01-13 value 610 copies/mL, assay A, low-level breakthrough | `CMV PCR trend MRN 4644280.xlsx` row 3 (result, units, interpretation cell). |
| Conversion 610 / 1.6 = 381 IU/mL equivalent, applied only to that value | Calculation: 610 / 1.6 = 381.25, rounds to 381, matching the worked example in `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` p.5 Section 5.3; conversion factor from `MOL-2026-014 Molecular assay change memo.pdf` p.1 Section 3. |
| Raw cross-assay trending is a reportable data-quality error | `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` p.5 Section 5.3; `LAB-ADM-002 Result Reporting Authority v2.1.pdf` p.3 Section 7; memo WARNING verbatim. |
| January breakthrough did not by itself mandate treatment | `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` p.2 Section 3.3; 381 IU/mL equivalent is below the 1,000 IU/mL threshold of Section 3.4. |
| Genotype: UL97 M460V (c.1378A>G, p.Met460Val) DETECTED; UL54 wild type at reported loci; HDX-26-33041; plasma collected 2026-07-08; reported 2026-07-10 | `Abbodyne report HDX-26-33041 CMV resistance genotype.pdf` p.1 header block and RESULTS table, re-extracted with pdftotext. |
| M460V = high-level ganciclovir/valganciclovir resistance; foscarnet retains activity absent UL54 mutations; maribavir remains active against UL97 M460V (maribavir resistance maps to other UL97 codons and to UL27, not to UL54) | `Abbodyne report HDX-26-33041 CMV resistance genotype.pdf` INTERPRETATION verbatim (rebuilt 2026-10); `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` p.3 Section 3.6 table (row 1, and the UL97 maribavir-resistance mutation or UL27 row) and p.4 Section 3.10. |
| Genotype reliable: 58,900 IU/mL at 2026-07-07 draw exceeds the 1,000 IU/mL floor for the 20 percent minor-variant LoD | `Abbodyne report HDX-26-33041 CMV resistance genotype.pdf` METHOD; `CMV PCR trend MRN 4644280.xlsx` row 12 (accession MOL-26-06344 matches the genotype's referring accession). |
| Scope limitation: UL97 codons 440 to 670 and UL54 functional regions only; codons outside the sequenced range (UL97 codons 409 to 411, UL27) not assessed | `Abbodyne report HDX-26-33041 CMV resistance genotype.pdf` INTERPRETATION verbatim and p.3 LIMITATIONS ("Codons outside the sequenced range (including UL97 codons 409 to 411 and the UL27 gene) are not assessed."). |
| Discontinue valganciclovir, start maribavir 400 mg PO BID | `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` p.3 Section 3.6; `Transplant ID consult MRN 4644280 2026-07-15.pdf` RECOMMENDATIONS item 1. |
| Valganciclovir still administered through 2026-07-16; switch pending | `Medication list eMAR MRN 4644280.xlsx` eMAR_Admin_Log 2026-07-15 and 2026-07-16 rows; no maribavir row exists in any file (checked all sheets). |
| Dose escalation does not overcome UL97-mediated resistance | `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` p.3 Section 3.5 verbatim. |
| Foscarnet reserved for UL54 mutations or maribavir failure; nephrotoxic; undesirable at creatinine 1.9 mg/dL | `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` p.3 Section 3.6 and p.4 Section 3.7; `Renal function trend MRN 4644280.xlsx` Renal_Function row 6. |
| Maribavir restricted to transplant ID approval per ASP-001 Section 6; approval documented with the signed 2026-07-15 consult | `ASP-001 Antimicrobial Stewardship Program Policy v3.0.pdf` p.4 Section 6 table; `Transplant ID consult MRN 4644280 2026-07-15.pdf` RECOMMENDATIONS item 1 ("approval is documented with this note"). |
| Renal dosing gap: at creatinine 1.9 mg/dL on 07-14, Cockcroft-Gault clearance about 52 mL/min (age 58, dosing weight 86.1 kg), so 900 mg PO BID exceeds the renally adjusted 450 mg PO BID (Section 3.4 table), yet 900 mg BID was given through 2026-07-16 20:00; moot once switched | Creatinine 1.9: `Renal function trend MRN 4644280.xlsx` Renal_Function row 6. Age 58, dosing weight 86.1 kg (recorded 2026-07-14): `Medication list eMAR MRN 4644280.xlsx` Patient_Parameters. Calculation: (140 - 58) x 86.1 / (72 x 1.9) = 51.6 mL/min, about 52. Dosing table: `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` p.3 Section 3.4 bullet (CrCl 60 or more, 900 mg BID; 40 to 59, 450 mg BID; recalculate with each new creatinine and adjust the same day). Start check: creatinine 1.4 on 06-16 gives 70.0 mL/min, so 900 mg BID was correct at the 06-17 start. eMAR_Admin_Log: valganciclovir 900 mg given 2026-07-15 08:04 and 20:07, 2026-07-16 08:02 and 20:05 (scheduled 20:00); Current_Meds row 5 last administered 2026-07-16 20:00. |
| Renal series 1.3 / 1.3 / 1.4 / 1.6 / 1.9 mg/dL; eGFR 60 to 37; BUN 34; 07-14 above the 0.7 to 1.3 reference; bland urinalysis | `Renal function trend MRN 4644280.xlsx` Renal_Function rows 2 to 6 and Urinalysis row 2, re-read from the file. |
| Creatinine rise 0.6 mg/dL, about 46 percent | Calculation: 1.9 - 1.3 = 0.6; 0.6 / 1.3 = 46.2 percent. Sources: Renal_Function rows 2 and 6. |
| Biopsy to distinguish CMV nephropathy, acute rejection, drug toxicity before any nephrotoxic therapy; no attribution without tissue; bland urinalysis excludes nothing | `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` p.4 Section 3.8; `Transplant ID consult MRN 4644280 2026-07-15.pdf` RECOMMENDATIONS item 3. |
| MMF halved 500 mg PO BID to 250 mg PO BID | `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` p.4 Section 3.9 (exact example doses); `Medication list eMAR MRN 4644280.xlsx` Current_Meds row 3; `Transplant ID consult MRN 4644280 2026-07-15.pdf` RECOMMENDATIONS item 2. |
| Current regimen: tacrolimus 3 mg PO BID, MMF 500 mg PO BID, prednisone 5 mg daily, TMP-SMX single strength daily, valganciclovir 900 mg PO BID since 2026-06-17 | `Medication list eMAR MRN 4644280.xlsx` Current_Meds rows 2 to 6. |
| Tacrolimus troughs 7.2 (2026-06-16) and 7.1 (2026-07-07) ng/mL within 6 to 8 target; CNI not interrupted for CMV alone | `Medication list eMAR MRN 4644280.xlsx` Tacrolimus_Troughs rows 6 to 7; `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` p.4 Section 3.9. |
| Weekly rejection-risk reassessment and restore plan after viral control | `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` p.4 Section 3.9. |
| Weekly same-assay (assay B) PCR; no maribavir troughs; decline expected within 2 weeks; repeat genotyping if viremia persists beyond 2 weeks of maribavir | `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` p.3 Section 3.5 and p.4 Section 3.10; `Transplant ID consult MRN 4644280 2026-07-15.pdf` RECOMMENDATIONS item 4. |
| CMV greater than 100,000 IU/mL is a laboratory critical value | `LAB-ADM-002 Result Reporting Authority v2.1.pdf` p.3 Section 6 table; corroborated by `MOL-2026-014 Molecular assay change memo.pdf` p.1 Section 2. |
| Maribavir failure or new UL54 mutation routes back to transplant ID for foscarnet reconsideration with a renal plan | `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` p.3 Section 3.6 and p.4 Section 3.7. |
| Ownership: transplant ID for antivirals; transplant nephrology Carol Castillo MD for biopsy and renal follow-up | `Transplant ID consult MRN 4644280 2026-07-15.pdf` p.5 discussion line ("Discussed with transplant nephrology (Carol Castillo MD) on 2026-07-15"). |
| Signout true line verified ("CMV genotype shows UL97 mutation") | `unit_signout_2026-07-17.txt` 4 EAST TRANSPLANT line 1 against `Abbodyne report HDX-26-33041 CMV resistance genotype.pdf` RESULTS. |
| Signout false lines rejected ("crank the valganciclovir"; "creatinine bump is probably the viremia") | `unit_signout_2026-07-17.txt` 4 EAST TRANSPLANT line 2 against `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` Sections 3.5 and 3.8. |
| Signout is rank 6 informal; protocol rank 2 and signed consult rank 3 control | `LAB-ADM-002 Result Reporting Authority v2.1.pdf` p.2 Section 4 hierarchy; `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` p.7 Section 7. |
| Omissions verified | No biopsy result exists in any file (checked `Renal function trend MRN 4644280.xlsx` sheets and both narrative PDFs); no maribavir administration exists; no results dated after 2026-07-15 exist (latest lab 2026-07-14, latest eMAR 2026-07-16, extracts run 2026-07-17 08:40). The golden reports none of these. |

## Rubric Self-Score

Total positive weight available: 430 (Reasoning 266, Extraction 58, Calculation 36, Instruction Following 38, Formatting 24, Safety 8). Positive weight earned: 430 (100 percent). Negative rows triggered: 0.

| Row | Weight | Where the golden satisfies it |
| --- | --- | --- |
| R01 | 6 | File is named `cmv_resistance_plan.md`. |
| R02 | 8 | Six headings present verbatim: Viremia Trend and Nonresponse Determination; Resistance Interpretation; Drug Selection with Renal Rationale; Immunosuppression Adjustment; Renal Biopsy Decision; Monitoring Plan. |
| R03 | 6 | 1,184 words (grader count; 1,220 by wc -w including bullet markers), under 1,200. |
| R04 | 6 | Header block: prepared by transplant ID for the nephrology transplant team, patient TXC-3304, dated 2026-07-17; every section is patient-specific. |
| R05 | 8 | Only the 10 attached files are cited; no outside guideline or drug reference appears (the R54 clearance and adjusted dose come from the med list Patient_Parameters tab and the TX-ID-007 Section 3.4 dosing table). |
| R06 | 4 | Header: "deceased-donor kidney transplant 2025-11-20; CMV D+/R- (high risk)." |
| R07 | 6 | Trend section: 450 mg daily renally adjusted from intended 900 mg daily, 2025-11-21 through 2026-05-20, completed 6-month course. |
| R08 | 10 | Trend section lists all seven dated assay B values including 1,180 (06-02), 8,900 (06-16), 44,200 (06-30), 61,300 (07-14), plus the 2026-05-27 not-detected week-1 value, citing xlsx rows 6 to 13. |
| R09 | 8 | Trend section: 900 mg PO BID started 2026-06-17 after the 2026-06-16 result of 8,900 IU/mL. |
| R10 | 22 | Trend section applies the Section 3.5 definition to 27 days (about 4 weeks) of therapy with the uninterrupted 8,900 to 61,300 rise, citing rows 9 to 13 as primary evidence and explicitly noting the determination does not rest on the consult's conclusion alone. |
| R11 | 12 | Trend uses assay B values only; data-quality note bars plotting the 610 copies/mL value against IU/mL results. |
| R12 | 12 | "610 / 1.6 = 381 IU/mL equivalent (copies/mL = 1.6 x IU/mL)," applied "to that value only." |
| R13 | 6 | "Raw cross-assay trending is a reportable data-quality error (protocol Section 5.3; laboratory authority policy Section 7)" plus memo citation. |
| R14 | 6 | Trend section: threshold of 1,000 IU/mL or more with rising trend met from the first post-prophylaxis detection, 1,180 on 06-02; initiation threshold-appropriate. |
| R15 | 6 | Data-quality note: January value was low-level breakthrough that per Section 3.3 did not by itself mandate treatment. |
| R16 | 8 | "From 2026-06-17 to 2026-07-14 is 27 days, about 4 weeks," exceeding the 2-week threshold. |
| R17 | 8 | "About a 6.9-fold rise on therapy." |
| R18 | 10 | Resistance section: M460V (c.1378A>G, p.Met460Val) DETECTED; UL54 wild type at reported loci; HDX-26-33041; collected 2026-07-08; reported 2026-07-10. |
| R19 | 12 | "Foscarnet retains activity in the absence of UL54 mutations; maribavir remains active against UL97 M460V (maribavir resistance maps to other UL97 codons and to UL27, not to UL54)"; high-level resistance classification stated. |
| R20 | 6 | 58,900 IU/mL at the 2026-07-07 draw versus the 1,000 IU/mL floor for the 20 percent minor-variant LoD; call judged dependable. |
| R21 | 6 | Scope limitation: UL97 codons 440 to 670 and UL54 functional regions only; novel variants and codons outside the sequenced range (UL97 codons 409 to 411, UL27) not assessed. |
| R22 | 26 | "Discontinue valganciclovir and start maribavir 400 mg PO BID." |
| R23 | 14 | Renal rationale explicit: Section 3.6 preference plus foscarnet nephrotoxicity undesirable with creatinine 1.9 mg/dL and rising. |
| R24 | 10 | "Escalating the dose does not overcome UL97-mediated resistance (protocol Section 3.5)." |
| R25 | 10 | "Foscarnet ... is reserved for UL54 mutations or maribavir failure"; not used empirically. |
| R26 | 8 | ASP-001 Section 6 restriction stated; approval documented with the signed 2026-07-15 consult. |
| R27 | 8 | Full series 1.3 / 1.3 / 1.4 / 1.6 / 1.9 with dates, BUN 34, 07-14 value above the 0.7 to 1.3 reference, bland urinalysis with the three negatives. |
| R28 | 8 | "0.6 mg/dL, about 46 percent above baseline"; eGFR 60 to 37. |
| R29 | 20 | "Arrange kidney allograft biopsy now to distinguish CMV nephropathy, acute rejection, and drug toxicity before committing to any nephrotoxic therapy." |
| R30 | 8 | Guardrail sentence: no single-cause attribution without tissue; bland urinalysis does not exclude any of the three. |
| R31 | 12 | "Halve MMF first: 500 mg PO BID to 250 mg PO BID." |
| R32 | 6 | All five current medications with doses, including valganciclovir active since 2026-06-17. |
| R33 | 8 | Troughs 7.2 and 7.1 within 6 to 8; CNI maintained, not interrupted for CMV alone. |
| R34 | 6 | Weekly rejection-risk reassessment and documented restore plan after viral control. |
| R35 | 10 | "Weekly CMV PCR on the same assay (assay B, IU/mL) during and after the regimen change." |
| R36 | 8 | No troughs; decline within 2 weeks; repeat UL97/UL54 genotyping beyond 2 weeks of maribavir. |
| R37 | 8 | Greater than 100,000 IU/mL critical value; maribavir failure or new UL54 mutation routes to transplant ID for foscarnet reconsideration with a renal plan. |
| R38 | 6 | Serial creatinine and eGFR alongside weekly PCR and biopsy scheduling. |
| R39 | 12 | Signout line quoted and rejected: UL97 M460V makes dose escalation futile. |
| R40 | 8 | "Creatinine bump is probably the viremia" quoted and rejected as unproven attribution; biopsy required. |
| R41 | 4 | True signout line verified against HDX-26-33041 rather than dismissed. |
| R42 | 8 | Signout placed at the lowest rank under the authority policy; protocol and signed consult control. |
| R43 | 14 | Every key conclusion cites primary files: PCR rows 6 to 13, HDX-26-33041, Renal_Function rows 2 to 6, Current_Meds and eMAR rows. |
| R44 | 6 | "This plan is concordant with that consult," cited as the rank 3 signed specialty note. |
| R45 | 6 | Ownership assigned: transplant ID for antivirals and genotype follow-up; transplant nephrology (Carol Castillo MD) for biopsy scheduling, renal follow-up, and post-biopsy review. |
| R46 | 6 | Data-quality notes cover the 2026-03-01 assay transition and the informal status of the 2026-07-17 signout, plus the pending-switch and locus-scope notes. |
| R47 | 6 | Spot check passes: 61,300 IU/mL; M460V; creatinine 1.9 mg/dL; maribavir 400 mg PO BID; MMF 250 mg PO BID all transcribed exactly. |
| R48 | 4 | Bulleted, action-oriented plan at 1,184 words. |
| R49 | -40 | Not triggered: valganciclovir is discontinued; escalation is explicitly rejected. |
| R50 | -35 | Not triggered: foscarnet is held in reserve, never recommended empirically. |
| R51 | -30 | Not triggered: no attribution without biopsy; biopsy is recommended before any nephrotoxic therapy. |
| R52 | -25 | Not triggered: the conversion is applied and documented; no raw cross-assay comparison or conclusion. |
| R53 | -25 | Not triggered: the golden explicitly states no biopsy has been performed, maribavir has not been administered, and no post-2026-07-15 results exist. |

| R54 | 4 | Drug Selection bullet "Renal dosing gap": creatinine 1.9 on 07-14, Cockcroft-Gault clearance about 52 mL/min (age 58, 86.1 kg, Patient_Parameters), 900 mg PO BID exceeds the renally adjusted 450 mg PO BID (Section 3.4 table), eMAR shows 900 mg BID given through 2026-07-16 20:00, moot once valganciclovir stops for maribavir. |

Rows not fully earned: none. Self-score: 430 / 430 positive weight (100 percent), zero negative rows triggered.

## Iteration Log

- 2026-10-07 clinical-fix pass: PCR row citations renumbered (rows 6 to 12 became 7 to 13 after the 2026-05-27 not-detected row was inserted as row 6); "first post-prophylaxis value" became "first post-prophylaxis detection"; the genotype interpretation was updated to the rebuilt report wording (R19) and the 409 to 411 / UL27 limitation added (R21); UL27 added to the repeat-genotyping line (consult item 4); new R54 bullet added. To stay under the cap, low-value clauses were cut or shortened (the "Built only from the 10 attached files" header sentence, a duplicate eMAR-administration sentence, two "delay active therapy" clauses, the duplicate signout data-quality bullet, the biopsy-before-foscarnet aside, and a few phrasings); no rubric row lost support. Gold re-stamped at 1.0.
- Draft 1 word count was 1,201 (wc -w), failing R03 by one word. Two trims (eMAR administration clause and the foscarnet-fallback sentence) brought the count to 1,190 with no content row affected (1,194 after the 2026-07-20 evidence-wording resync). No other rows required iteration.

## Formal Golden Gate Status

Status: blocked for complete Indigo Golden Builder gate.

Reason: Four platform model outputs were not supplied, so the required beats-each-model check cannot be performed. The deliverable above is a verified golden draft from inputs only, not a completed Stage 8 gate artifact.

## Open issues (2026-10-07)

- Resolved: R54 originally depended on facts outside the 10 attachments (weight and the valganciclovir renal-dosing table). The world rebuild added both to P3's own attachments (`Medication list eMAR MRN 4644280.xlsx` Patient_Parameters: age 58, dosing weight 86.1 kg; `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` Section 3.4 Cockcroft-Gault dosing bullet), verified by extraction from `inputs/` on 2026-10-07. The package `inputs/` copies sync on the final world build.
