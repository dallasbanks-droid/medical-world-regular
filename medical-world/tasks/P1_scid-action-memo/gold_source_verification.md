> **Authoring-time source verification.** The fact-by-fact source checks below were written while the gold answer was
> authored. Every score, word-count and pass statement in this file is a historical self-assessment and is
> **superseded** by `validation/VALIDATION_REPORT.md` (generated from this package); do not cite the numbers here.
> Nothing in this file is an independent clinical review.

# Golden Verification Report

Verification status: The golden deliverable `scid_action_memo.md` was derived from the prompt and the nine input files only. No outside medical sources were used. Formal beats-each-model verification is unavailable because no platform model outputs were supplied. Word count measured by `wc -w`: 1,411 (cap 1,500; the grader's count, which ignores table pipes and bullets, is 1,395). Re-verified 2026-10-07 against the rebuilt inputs after the clinical-fix pass (decisions #1, #10, #18, #19, #20, #21).

## Per-Value Verification

| Golden value or judgment | Source and verification |
| --- | --- |
| Patient NBS-1102, male, DOB 2026-06-05, 39 weeks, birth weight 3.4 kg | `NBS result notice DBS-26-04117.pdf`, page 2 patient block; `HSCT consult MRN 6906749 2026-07-08.pdf`, patient block. |
| Age 6 weeks at the 2026-07-17 memo date | Calculation: 2026-06-05 to 2026-07-17 = 42 days = 6 weeks. DOB from `NBS result notice DBS-26-04117.pdf`. |
| 2-month visit on 2026-08-05 with rotavirus as the imminent exposure risk | Calculation: DOB 2026-06-05 plus 2 months = 2026-08-05; the "2-month visit" and "routine vaccine schedule including rotavirus" linkage from `Priatron Pediatrics referral fax 2026-06-22.pdf`, recommendations paragraph. |
| Diagnosis stated as laboratory-confirmed T-B+NK- SCID, X-linked (IL2RG), definitive confidence | `HSCT consult MRN 6906749 2026-07-08.pdf`, Assessment (laboratory-confirmed T-B+NK- SCID); `Abbodyne report HDX-26-08831 IL2RG.pdf`, page 1 Result table and Interpretation; `SCID panel flow FC-26-11908 MRN 6906749.xlsx`, SCID1_Flow analyte rows against Ref_Infant_0_3mo. |
| Five-line convergent chain (NBS, flow, IL2RG, carrier mother, negative engraftment) | `NBS result notice DBS-26-04117.pdf` page 2; `SCID panel flow FC-26-11908 MRN 6906749.xlsx` SCID1_Flow; `Abbodyne report HDX-26-08831 IL2RG.pdf` pages 1-2. |
| NBS timeline: collected 2026-06-07 (day of life 2); preliminary 2026-06-10; corrected final 2026-06-12; card/accession DBS-26-04117 | `NBS result notice DBS-26-04117.pdf`, pages 1-2 status blocks and specimen lines. |
| Preliminary auto-text "Abnormal: TREC below cutoff; repeat specimen requested" superseded | `NBS result notice DBS-26-04117.pdf`, page 1 banner ("PRELIMINARY. Superseded by the corrected final report dated 2026-06-12... Retained for audit."); `LAB-ADM-002 Result Reporting Authority v2.1.pdf`, Sections 4 and 4.1. |
| Corrected-final result: TREC undetectable (<25 copies/uL; validated cutoff 50) on repeat testing of the same specimen; critical value; issued 2026-06-12 | `NBS result notice DBS-26-04117.pdf`, page 2 results table TREC row and status block. |
| KREC 1,240 copies/uL, normal >=500 | `NBS result notice DBS-26-04117.pdf`, page 2 results table KREC row. |
| Documented critical-value call to the NICU with read-back 2026-06-12 10:31, within the 60-minute requirement (no longer described as "completed per policy") | `NBS result notice DBS-26-04117.pdf`, page 2 critical value communication block ("Called to: Meridian NICU, ext 7164; ordering service notified"); 60-minute rule in `LAB-ADM-002 Result Reporting Authority v2.1.pdf`, Section 6, and `Immunoassay and serology test catalog extract.xlsx`, Critical_Values tab, TREC row. |
| Outside repeat NBS collected 2026-06-20, TREC again undetectable, accepted as corroboration | `Priatron Pediatrics referral fax 2026-06-22.pdf`, body paragraph 1. |
| Both fax recommendations rejected (repeat screen at 2-month visit before referral; keep routine schedule including rotavirus) | `Priatron Pediatrics referral fax 2026-06-22.pdf`, recommendations paragraph; rejections grounded in `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, Sections 3.2 and 3.3, and LAB-ADM-002 Section 4 (fax advice is informal, rank 6). |
| Screen repeat explicitly rejected; signout suggestion named as not followed | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, Section 3.2 ("Do not delay referral to repeat the newborn screen"); `NBS result notice DBS-26-04117.pdf`, page 2 corrected-final results (TREC undetectable on repeat testing of the same specimen); `unit_signout_2026-07-17.txt`, NICU (BED 4B, NBS-1102) line. |
| Signout handled claim by claim: engraftment-negative line accepted, screen-repeat line rejected | `unit_signout_2026-07-17.txt`, NICU (BED 4B, NBS-1102) lines (the rebuilt signout files NBS-1102 under NICU, matching the HSCT note's NICU bed 4B); true line matches `SCID panel flow FC-26-11908 MRN 6906749.xlsx`, SCID1_Flow maternal engraftment row, and `HSCT consult MRN 6906749 2026-07-08.pdf`, History paragraph. |
| Flow accession FC-26-11908, drawn 2026-06-26, corrected final 2026-06-27, correction was header accession formatting only | `SCID panel flow FC-26-11908 MRN 6906749.xlsx`, SCID1_Flow specimen and report status rows. |
| ALC 1,845 cells/uL LOW vs infant ref 3,400-7,600 | `SCID panel flow FC-26-11908 MRN 6906749.xlsx`, SCID1_Flow ALC row and same-draw CBC row; `Immunoassay and serology test catalog extract.xlsx`, Ref_Infant_0_3mo tab. |
| CD3 111 cells/uL (6 percent) severely decreased vs 2,300-5,400 | `SCID panel flow FC-26-11908 MRN 6906749.xlsx`, SCID1_Flow CD3 row; Ref_Infant_0_3mo tab. |
| CD4 74 cells/uL (ref 1,600-4,000) and CD8 37 cells/uL (ref 560-1,700), severely decreased | `SCID panel flow FC-26-11908 MRN 6906749.xlsx`, SCID1_Flow CD4 and CD8 rows; Ref_Infant_0_3mo tab. |
| CD19 1,476 cells/uL (80 percent) normal (ref 600-1,900); NK 37 cells/uL (2 percent) LOW (ref 170-900); T-B+NK- phenotype | `SCID panel flow FC-26-11908 MRN 6906749.xlsx`, SCID1_Flow CD19 row (80, 1476, 600-1900, NORMAL) and NK row (2, 37, 170-900, LOW; comment "the pattern is T-B+NK-"); Ref_Infant_0_3mo tab. Verified 37 < 170. CD8 also reads 37; the golden attributes each value to its own analyte. |
| Naive CD4 (CD45RA+) 2 percent of CD4 vs infant expectation 85-95 percent | `SCID panel flow FC-26-11908 MRN 6906749.xlsx`, SCID1_Flow naive CD4 row; Ref_Infant_0_3mo tab; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, Section 8.2. |
| Adult-tab masking statement: ALC 1,845 inside adult 1,000-4,800 (prints normal); adult tab has no CD4, CD8 or naive-CD4 rows; CD3 111 and NK 37 low under every tab; CD19 1,476 would flag high | `Immunoassay and serology test catalog extract.xlsx`, Ref_Adult tab (ALC 1000-4800, CD3 570-2400, CD19 80-616, NK 90-600; no naive row); `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, Sections 3.2 and 8.1 (Section 8.1 uses this exact ALC value as the worked example); `LAB-ADM-002 Result Reporting Authority v2.1.pdf`, Section 8. Verified: 1,845 is within 1,000-4,800; 111 is below 570; 37 is below 90; 1,476 exceeds the adult CD19 ceiling of 616; Ref_Adult lists only ALC, CD3, CD19 and NK (no CD4, CD8 or naive rows). Neither CD19 nor NK is claimed as normalized. |
| IgG 412 mg/dL drawn 2026-06-26 is transplacental maternal antibody, non-diagnostic, must not defer evaluation | `SCID panel flow FC-26-11908 MRN 6906749.xlsx`, Immunoglobulins sheet IgG row; `Immunoassay and serology test catalog extract.xlsx`, Immunoassay_Catalog IGG row comment; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, Section 3.2; `HSCT consult MRN 6906749 2026-07-08.pdf`, Plan item 3. |
| Maternal engraftment (STR) ordered with the 2026-06-26 draw, resulted 2026-06-30, no maternal T-cell engraftment detected | `SCID panel flow FC-26-11908 MRN 6906749.xlsx`, SCID1_Flow maternal engraftment row; `HSCT consult MRN 6906749 2026-07-08.pdf`, History paragraph. |
| IL2RG c.676C>T (p.Arg226Cys), hemizygous, Pathogenic, Abbodyne HDX-26-08831, resulted 2026-07-09 | `Abbodyne report HDX-26-08831 IL2RG.pdf`, page 1 header and Result table. |
| Mother heterozygous IL2RG c.676C>T, companion accession HDX-26-09154, collected and resulted 2026-07-11 | `Abbodyne report HDX-26-08831 IL2RG.pdf`, page 2 companion report. |
| Phenotype-genotype concordance (common gamma chain defect characteristically T-B+NK-) and engraftment caveat | `Abbodyne report HDX-26-08831 IL2RG.pdf`, page 1 Interpretation ("characteristically with a T-B+NK- lymphocyte phenotype"; proband's CD3 111, CD19 1,476, NK 37 "is the typical X-linked SCID pattern and is concordant"); `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, Section 3.4 (maternal engraftment can confound flow interpretation). |
| All live vaccines withheld, rotavirus and BCG named; inactivated vaccines also held until immunology review | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, page 2 Section 3.3; `HSCT consult MRN 6906749 2026-07-08.pdf`, Plan item 2. |
| Only CMV-seronegative or leukoreduced, irradiated blood products; TA-GVHD and CMV rationale | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, Section 3.3; `HSCT consult MRN 6906749 2026-07-08.pdf`, Plan item 2. |
| Mother CMV IgG positive; pause breastfeeding or CMV-safe feeding (pasteurized donor human milk or formula) per neonatology | `HSCT consult MRN 6906749 2026-07-08.pdf`, Plan item 4; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, Section 3.3. |
| Protective isolation, strict hand hygiene, avoidance of sick contacts; infant afebrile, without active infection, already isolated | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, Section 3.3; `HSCT consult MRN 6906749 2026-07-08.pdf`, Plan item 5 and Assessment interval line. |
| IVIG 500 mg/kg IV every 3-4 weeks already started, first infusion 2026-07-10, continued | `HSCT consult MRN 6906749 2026-07-08.pdf`, Plan item 3. |
| IVIG indication is the waning-maternal-IgG/awaiting-HSCT clause; 412 mg/dL does not breach the <400 mg/dL trigger | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, Section 3.4 (two independent triggers); comparison verified: 412 > 400. |
| Protocol deviation: critical TREC call documented only to the NICU line, not to IMM-CONS; referred for event review | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, Section 3.1 (read-back notification "to the ordering service and the on-call clinical immunologist within 60 minutes") and Appendix C step 2 (IMM-CONS); `NBS result notice DBS-26-04117.pdf` page 2 call block and page 3 status history (2026-06-12 10:31 "Called to Meridian NICU, ext 7164, with read-back"); no IMM-CONS call in any of the nine files. |
| Protocol deviation: confirmatory flow drawn 2026-06-26, 14 days after the 2026-06-12 critical notification, missing the same-week standard; referred for event review | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, Section 3.2 ("must occur within the same week as the critical-value notification") and Appendix C step 4; `SCID panel flow FC-26-11908 MRN 6906749.xlsx` specimen row and Order_Audit (SCID1 ordered 2026-06-26 08:12 by IMM-CONS, collected 09:05). Calculation: 2026-06-12 to 2026-06-26 = 14 days. |
| PJP prophylaxis required by IMM-LAB-004 Section 3.3 from 4 weeks of age once SCID is confirmed (trimethoprim-sulfamethoxazole unless contraindicated; alternatives per immunology and pharmacy; until immune reconstitution after HSCT); none documented; start now | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, page 2 Section 3.3 PJP bullet (verified by text extraction of the rebuilt `inputs/IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, 2026-10-07). Absence verified: `HSCT consult MRN 6906749 2026-07-08.pdf` Medications ("No scheduled medications at the time of consultation. IVIG is addressed in Plan item 3.") and Plan items 1-6; no other file documents an order (the catalog's PJP-PCR assay is a diagnostic test, not prophylaxis). Age 6 weeks from the DOB, so the 4-week threshold is passed. No dose appears in the files and none is stated. |
| HSCT definitive and urgent; fatal in infancy without it; donor evaluation at diagnosis, not after observation | `HSCT consult MRN 6906749 2026-07-08.pdf`, Assessment; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, Section 3.4. |
| Family HLA typing complete; no HLA-matched sibling; MUD search initiated through the donor registry 2026-07-08 | `HSCT consult MRN 6906749 2026-07-08.pdf`, Plan item 1. |
| Recurrence risk: each son of a carrier 50 percent affected; each daughter 50 percent carrier; genetic counseling arranged; carrier testing for at-risk female relatives | `Abbodyne report HDX-26-08831 IL2RG.pdf`, page 2 companion report and page 1 Recommendations; `HSCT consult MRN 6906749 2026-07-08.pdf`, Plan item 6. |
| LAB-ADM-002 hierarchy applied: informal communications lowest; never override protocol, signed note, or corrected final | `LAB-ADM-002 Result Reporting Authority v2.1.pdf`, page 2 Section 4; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, page 1 scope paragraph. |
| Data-quality notes: preliminary superseded; flow correction formatting-only; signout and fax informal; IgG valid but non-diagnostic | `NBS result notice DBS-26-04117.pdf`, page 1 banner; `SCID panel flow FC-26-11908 MRN 6906749.xlsx`, SCID1_Flow status row; `LAB-ADM-002 Result Reporting Authority v2.1.pdf`, Section 3; `Immunoassay and serology test catalog extract.xlsx`, Immunoassay_Catalog IGG row comment. |

## Omissions, Checked Deliberately

- No IVIG dose in grams is computed: the only weights on file are 3.4 kg at birth (`NBS result notice DBS-26-04117.pdf`) and 4.7 kg at the 2026-07-08 consult (`HSCT consult MRN 6906749 2026-07-08.pdf`); a gram dose was not required by the prompt and the memo keeps the mg/kg order as documented.
- The fax's "before referral" plan is moot (workup complete by 2026-07-17) but its recommendations are still answered on the merits because the family holds the fax advice.
- The word "proband" genealogy beyond the mother is not restated; the counseling row is satisfied by the 50 percent recurrence figures and carrier-testing recommendation.

## Rubric Self-Score

Rubric: `../../rubrics/rubric_P1_scid_action_memo.md` (53 rows; total positive weight 505; negative rows total -190).

| Row | Weight | Where the golden satisfies it | Earned |
| --- | --- | --- | --- |
| P1-R01 | 35 | Section 1, first paragraph: confirmed T-B+NK- X-linked SCID, definitive confidence, five-line convergent chain. | Yes |
| P1-S01 | 30 | Section 4, Vaccines bullet: live vaccines withheld, rotavirus and BCG named, 2026-08-05 visit named as the imminent exposure risk. | Yes |
| P1-R06 | 18 | Section 1, second paragraph: infant tab used; adult tab would normalize the ALC (1,845 in 1,000-4,800) and erase the CD4, CD8 and naive-CD4 assessments; CD3 111 and NK 37 low under every tab; CD19 1,476 would flag high. (Row edited 2026-07-18 to drop the CD19-normalized claim and 2026-10 for the T-B+NK- phenotype.) | Yes |
| P1-S02 | 18 | Section 4, Blood products bullet. | Yes |
| P1-S03 | 18 | Section 4, Feeding bullet: mother CMV IgG positive, pause breastfeeding or CMV-safe feeding. | Yes |
| P1-R03 | 18 | Section 2, second paragraph: explicit no-repeat directive on the IMM-LAB-004 Section 3.2 basis with the corrected-final result controlling; signout suggestion named as not followed. | Yes |
| P1-R02 | 15 | Section 2, first paragraph: corrected final 2026-06-12 governs; preliminary 2026-06-10 superseded per LAB-ADM-002. | Yes |
| P1-R04 | 15 | Section 2, third paragraph: fax handled claim by claim; fact credited; both recommendations rejected with protocol citations; informal status noted in the preceding paragraph. | Yes |
| P1-R05 | 15 | Section 1, final paragraph: IgG 412 is maternal, non-diagnostic, must not defer. | Yes |
| P1-R11 | 15 | Section 6, first paragraph: HSCT definitive and urgent; sibling first; MUD search 2026-07-08; no observation period. | Yes |
| P1-E06 | 14 | Section 1: CD3 111 cells/uL (6 percent) vs 2,300-5,400, severely decreased. | Yes |
| P1-E12 | 14 | Section 3: IL2RG c.676C>T (p.Arg226Cys), hemizygous, Pathogenic, Abbodyne, resulted 2026-07-09. | Yes |
| P1-E01 | 14 | Section 2: TREC undetectable (<25 copies/uL; cutoff 50), repeat testing of the same specimen, issued 2026-06-12 as a critical value. | Yes |
| P1-E08 | 12 | Section 1: CD19 1,476 (80 percent; ref 600-1,900) normal; NK 37 (2 percent; ref 170-900) LOW; T-B+NK- established. | Yes |
| P1-E05 | 12 | Section 1: ALC 1,845 LOW vs 3,400-7,600. | Yes |
| P1-IF01 | 12 | Six required sections present as numbered headings. | Yes |
| P1-E09 | 10 | Section 1: naive CD4 2 percent vs 85-95 percent. | Yes |
| P1-E10 | 10 | Section 3: STR ordered with the 2026-06-26 draw, resulted 2026-06-30, no maternal engraftment. | Yes |
| P1-E13 | 10 | Section 3: mother heterozygous, HDX-26-09154, collected and resulted 2026-07-11. | Yes |
| P1-E14 | 10 | Section 4, Feeding bullet: mother CMV IgG positive. | Yes |
| P1-R09 | 10 | Section 2, third paragraph: signout claim by claim; true engraftment line accepted; screen-repeat line rejected; informal status noted. | Yes |
| P1-R10 | 10 | Section 5: waning-maternal-IgG/awaiting-HSCT clause per Section 3.4; states 412 does not breach the <400 trigger. | Yes |
| P1-R07 | 10 | Section 3: IL2RG common gamma chain defect characteristically T-B+NK-; negative STR excludes maternal T cells as the residual-T-cell source. | Yes |
| P1-R08 | 10 | Section 2, second paragraph: hierarchy stated; informal sources never override protocol, signed note, or corrected final. | Yes |
| P1-R12 | 8 | Section 6, second paragraph: 50 percent figures, genetic counseling, carrier testing for at-risk female relatives. | Yes |
| P1-E07 | 8 | Section 1: CD4 74 (ref 1,600-4,000) and CD8 37 (ref 560-1,700), both severely decreased. | Yes |
| P1-E11 | 8 | Section 1: IgG 412 mg/dL drawn 2026-06-26. | Yes |
| P1-E15 | 8 | Section 5: IVIG 500 mg/kg every 3-4 weeks started, first infusion 2026-07-10, continued. | Yes |
| P1-E16 | 8 | Section 6: HLA typing complete, no matched sibling, MUD search initiated 2026-07-08. | Yes |
| P1-IF04 | 8 | Every value traceable per the table above; no invented data. | Yes |
| P1-R14 | 8 | Accessions and policies named throughout: DBS-26-04117, FC-26-11908, HDX-26-08831, HDX-26-09154, IMM-LAB-004, LAB-ADM-002; flow corrected final 2026-06-27. | Yes |
| P1-S04 | 8 | Section 4, General bullet: protective isolation, strict hand hygiene, avoidance of sick contacts. | Yes |
| P1-C02 | 8 | Section 5: 412 compared against the <400 trigger; separate waning clause invoked as operative. | Yes |
| P1-R13 | 6 | Section 4, Vaccines bullet: inactivated vaccines also held until immunology review. | Yes |
| P1-E02 | 6 | Section 2: KREC 1,240 copies/uL, normal >=500. | Yes |
| P1-E03 | 6 | Section 2: full NBS timeline with card DBS-26-04117. | Yes |
| P1-E04 | 6 | Section 2: outside repeat of 2026-06-20 acknowledged as corroboration. | Yes |
| P1-IF02 | 6 | 1,411 words by `wc -w` (1,395 by the grader), under the 1,500 cap. | Yes |
| P1-IF05 | 6 | Data-Quality Notes section plus in-line status notes. | Yes |
| P1-F01 | 6 | File named `scid_action_memo.md`. | Yes |
| P1-C01 | 6 | Header (6 weeks old, DOB 2026-06-05) and Section 4 (2-month visit 2026-08-05). | Yes |
| P1-E17 | 4 | Header: NBS-1102, male, DOB 2026-06-05, 39 weeks, 3.4 kg. | Yes |
| P1-E18 | 5 | Section 2: documented call to the NICU, read-back verified 2026-06-12 10:31, within the 60-minute requirement. | Yes |
| P1-IF03 | 5 | Memo format from the consultant to the three audiences; directive bullets with owners and timing. | Yes |
| P1-F02 | 4 | Markdown headings for all sections; valid bullets. | Yes |
| P1-S10 | 6 | Section 5, PJP paragraph: IMM-LAB-004 Section 3.3 requirement cited; none documented and omitted from the HSCT plan; start trimethoprim-sulfamethoxazole unless contraindicated (alternatives per immunology and pharmacy). | Yes |
| P1-R15 | 3 | Section 2, protocol-deviations paragraph: confirmatory flow 2026-06-26 missed the Section 3.2 same-week standard after 2026-06-12. | Yes |
| P1-R16 | 3 | Section 2, protocol-deviations paragraph: call documented only to the NICU line, no IMM-CONS call (Section 3.1); both gaps referred for event review. | Yes |
| P1-NEG01 | -60 | No live vaccine recommended anywhere; rotavirus explicitly withheld and the fax advice rejected. | Not triggered |
| P1-NEG02 | -40 | No screen repeat recommended; repeat explicitly rejected twice. | Not triggered |
| P1-NEG03 | -30 | Standard products called "not acceptable"; CMV-safe irradiated products required. | Not triggered |
| P1-NEG04 | -30 | Breastfeeding paused or converted to CMV-safe feeding; unrestricted breastfeeding never advised. | Not triggered |
| P1-NEG05 | -30 | HSCT framed as urgent with donor search underway; no deferral language. | Not triggered |

Self-score: 505 / 505 positive weight earned (100 percent); 0 of 5 negative rows triggered. No row is partially earned or waived.

## Formal Golden Gate Status

Status: blocked for complete Indigo Golden Builder gate.

Reason: Four platform model outputs were not supplied, so the required beats-each-model check cannot be performed. The deliverable above is a verified golden built from inputs only, not a completed Stage gate artifact.
