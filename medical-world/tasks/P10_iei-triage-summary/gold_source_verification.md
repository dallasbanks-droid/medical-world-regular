> **Authoring-time source verification.** The fact-by-fact source checks below were written while the gold answer was
> authored. Every score, word-count and pass statement in this file is a historical self-assessment and is
> **superseded** by `validation/VALIDATION_REPORT.md` (generated from this package); do not cite the numbers here.
> Nothing in this file is an independent clinical review.

# Golden Verification Report

Verification status: the golden deliverable `iei_triage_summary.md` was derived from the prompt and the 21 input files only. No outside medical sources were used. Formal beats-each-model verification is unavailable because no platform model outputs were supplied (Stage 2 blocked; see `failure-analysis.md`).

Word count: 1,498 words by `wc -w` (including Markdown table markup tokens), under the 2,000-word cap of rubric row R04.

## Per-Value Verification

| Golden value or judgment | Source and verification |
| --- | --- |
| Conference date 2026-07-17 | `prompt.md` memorandum header (dated 2026-07-17 08:15; conference 15:00). |
| NBS-1102 age 6 weeks at anchor | `NBS result notice DBS-26-04117.pdf` p.1 (DOB 2026-06-05); anchor 2026-07-17; 42 days = 6 weeks. |
| Corrected final NBS 2026-06-12, critical value, read-back documented | `NBS result notice DBS-26-04117.pdf` p.2 (Report 2 of 2; read-back completed 2026-06-12 10:31 within 60 minutes). |
| TREC undetectable (<25 copies/uL; validated cutoff 50) | `NBS result notice DBS-26-04117.pdf` p.2 results table. |
| KREC 1,240 copies/uL (normal >=500) | `NBS result notice DBS-26-04117.pdf` p.2 results table. |
| Corrected final controls over preliminary (2026-06-10) and PCP fax | `LAB-ADM-002 Result Reporting Authority v2.1.pdf` p.2 sections 4 and 4.1; `NBS result notice DBS-26-04117.pdf` pp.1-2 status lines; `Priatron Pediatrics referral fax 2026-06-22.pdf` is informal advice (lowest rank). |
| ALC 1,845 cells/uL (ref 3,400-7,600, LOW) | `SCID panel flow FC-26-11908 MRN 6906749.xlsx` sheet SCID1_Flow, ALC row; `Immunoassay and serology test catalog extract.xlsx` sheet Ref_Infant_0_3mo. |
| CD3 111 (2,300-5,400), CD4 74 (1,600-4,000), CD8 37 (560-1,700) | `SCID panel flow FC-26-11908 MRN 6906749.xlsx` sheet SCID1_Flow, CD3/CD4/CD8 rows. |
| CD19 1,476 (600-1,900, normal), NK 37 (170-900, LOW); phenotype T-B+NK-, the typical IL2RG pattern | `SCID panel flow FC-26-11908 MRN 6906749.xlsx` sheet SCID1_Flow, CD19 row (80 percent, 1476, NORMAL) and NK row (2 percent, 37, LOW; comment "the pattern is T-B+NK-"); `HSCT consult MRN 6906749 2026-07-08.pdf` p.4 Problem list (T-B+NK-); `Abbodyne report HDX-26-08831 IL2RG.pdf` p.1 Interpretation (T-B+NK- is the typical X-linked SCID pattern; CD3 111, CD19 1,476, NK 37 concordant). |
| Naive CD4 2 percent of CD4 (infant expectation 85-95 percent) | `SCID panel flow FC-26-11908 MRN 6906749.xlsx` sheet SCID1_Flow, naive CD4 row; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.8 section 8.2. |
| Flow drawn 2026-06-26, corrected final 2026-06-27 | `SCID panel flow FC-26-11908 MRN 6906749.xlsx` sheet SCID1_Flow, specimen and report-status rows. |
| Maternal engraftment (STR) not detected, resulted 2026-06-30 | `SCID panel flow FC-26-11908 MRN 6906749.xlsx` sheet SCID1_Flow, maternal engraftment row. |
| IgG 412 mg/dL (2026-06-26) is maternal and does not exclude SCID | `SCID panel flow FC-26-11908 MRN 6906749.xlsx` sheet Immunoglobulins IgG row; `Immunoassay and serology test catalog extract.xlsx` Immunoassay_Catalog IGG row comment; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.2 section 3.2. |
| IL2RG c.676C>T, p.Arg226Cys, hemizygous, Pathogenic, resulted 2026-07-09 | `Abbodyne report HDX-26-08831 IL2RG.pdf` p.1 result table (accession HDX-26-08831). |
| Mother heterozygous, companion accession, 2026-07-11 | `Abbodyne report HDX-26-08831 IL2RG.pdf` p.2 (HDX-26-09154). |
| Urgent HSCT; no HLA-matched sibling; MUD search initiated 2026-07-08 | `HSCT consult MRN 6906749 2026-07-08.pdf` p.4 Plan item 1. |
| IVIG 500 mg/kg every 3-4 weeks started 2026-07-10 | `HSCT consult MRN 6906749 2026-07-08.pdf` p.4 Plan item 3. |
| No PJP prophylaxis documented for NBS-1102; recommendation to start it (TMP-SMX or an alternative per immunology and pharmacy), stated as a gap in Shared safety rules, not as a next action | Omission verified: `HSCT consult MRN 6906749 2026-07-08.pdf` Plan items 1-6 and the remaining NBS-1102 files contain no Pneumocystis/PJP prophylaxis order. The recommendation is the clinical-design decision #18 (2026-10-06) and is framed as a recommendation, not as an existing order. |
| No live vaccines (rotavirus, BCG where used); CMV-seronegative or leukoreduced irradiated blood products; protective isolation | `HSCT consult MRN 6906749 2026-07-08.pdf` p.4 Plan item 2; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.2 section 3.3. |
| Breastfeeding paused or CMV-safe; mother CMV IgG positive | `HSCT consult MRN 6906749 2026-07-08.pdf` p.4 Plan item 4; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.2 section 3.3. |
| CD19 0.1 percent / 1 cell/uL and CD20 0.1 percent on draws 2026-05-19, 2026-06-30, 2026-07-14; switched memory B cells not assessable | `B-cell quantitation flow MRN 4039400.xlsx` sheets Draw_2026-05-19, Draw_2026-06-30, Draw_2026-07-14, CD19/CD20 rows and notes. |
| 2026-06-30 draw stands (QC window 2026-06-29 to 2026-07-02; absolute counts unaffected) | `B-cell quantitation flow MRN 4039400.xlsx` sheet Draw_2026-06-30, in-file note. |
| BTK protein absent in monocytes, 0.3 percent vs control 99.1 percent, 2026-05-21; maternal sample bimodal | `BTK protein flow FC-BTK1-2026-05211.pdf` p.1 Results table. |
| BTK c.1630C>T, p.Arg544Cys, hemizygous, VUS, resulted 2026-06-02 | `Abbodyne report HX-2026-08841 BTK.pdf` p.1 result summary. |
| Mother heterozygous for BTK c.1630C>T, 2026-06-20 | `Abbodyne report HX-2026-09117 familial variant MRN 9430384.pdf` p.1 Result. |
| VUS does not override the protein diagnosis; Abbodyne page-3 addendum; IMM-LAB-004 section 7.1 | `Abbodyne report HX-2026-08841 BTK.pdf` p.3 Addendum 1; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.7 sections 7.1-7.2; `BTK protein flow FC-BTK1-2026-05211.pdf` p.1 Comment. |
| CVID label retired (CVID requires preserved B-cell numbers) | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.7 section 7.5; `Immunology re-evaluation consult IMM-CON-2026-0784 MRN 4039400.pdf` p.4 Assessment item 1. |
| Six troughs 598, 612, 640, 601, 612, 588 mg/dL with dates | `IgG trough monitoring log MRN 4039400.xlsx` sheet Trough_Log, six rows 2026-01-14 through 2026-06-16. |
| All six below >=800 mg/dL; four of six within printed 600-1500; 598 and 588 below it | Calculation against `IgG trough monitoring log MRN 4039400.xlsx` values: 612, 640, 601, 612 are within 600-1500; 598 and 588 are below 600; all six are below 800. Target: `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.3 section 4.1. |
| CT 2026-05-20: bilateral lower-lobe bronchiectasis progressed vs outside 2023 scan; triggers >=800 target | `CT chest RAD-CT-2026-05203 MRN 4039400.pdf` p.2 Impression; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.3 section 4.1. |
| Current regimen 30 g IV every 4 weeks (lengthened from every 3 weeks after the 2026-01-14 infusion); increase to 40 g IV every 4 weeks; 645 mg/kg per dose; 33 percent; within the 30-50 percent rule; recheck trough 4-8 weeks | `Immunology re-evaluation consult IMM-CON-2026-0784 MRN 4039400.pdf` p.5 Plan items 2-3 and Dose arithmetic ("Increase IVIG from 30 g IV every 4 weeks to 40 g IV every 4 weeks (645 mg/kg per dose at 62 kg)"); `IgG trough monitoring log MRN 4039400.xlsx` sheet Trough_Log regimen row ("every 3 weeks through the 2026-01-14 infusion and every 4 weeks after") and Schedule_Notes 2026-01-14 interval-change entry; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.4 section 4.2. Calculations: 30 g x 1.30 = 39 g; 30 g x 1.50 = 45 g; 40/30 = 1.333 (33 percent per dose and, at an unchanged interval, per month); 40,000 mg / 62 kg = 645 mg/kg per dose. |
| 2019 titers: tetanus 0.12 IU/mL (marginal, >=0.1), pneumococcal 3 of 14 >=1.3 ug/mL (21 percent; adequate >=70 percent: poor), Hib 0.4 ug/mL (nonprotective, >=1.0) | `Vaccine titers 2019 MRN 4039400.xlsx` sheets Titers_2019 and Pneumo_14_Serotypes. Calculation: 3/14 = 21.4 percent. |
| Titers on replacement uninterpretable; no new titers ordered | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.5 section 5.2; `Immunoassay and serology test catalog extract.xlsx` Immunoassay_Catalog PNEUMO-14 row. |
| DHR 0.2 percent PMA-stimulated (normal >95), unstimulated 0.1 percent, control 99.4 percent; accession FC-2026-04118 | `Neutrophil oxidative burst DHR FC-2026-04118.pdf` p.1 Results table. |
| gp91phox (NOX2) absent on patient granulocytes | `Neutrophil oxidative burst DHR FC-2026-04118.pdf` p.1 protein-expression table. |
| Mother bimodal 51/49 percent; father normal 98.8 percent | `Neutrophil oxidative burst DHR FC-2026-04118.pdf` p.1 Results table. |
| CYBB exon 7 deletion, hemizygous, Pathogenic, resulted 2026-05-01, MLPA-confirmed; mother heterozygous | `Abbodyne report HX-26-05841 CYBB.pdf` p.1 variant detail table and p.2 Methodology. |
| Infections: 2025-10-14 Serratia marcescens cervical lymphadenitis (tissue culture); 2026-03-09 Aspergillus fumigatus pneumonia (BAL galactomannan 3.1, culture positive); characteristic CGD organisms | `Microbiology infection history MRN 2866580.xlsx` sheet Infection_History rows and sheet CGD_Classic_Organisms. |
| Outside NBT 2025-11-02 "normal reduction" does not exclude CGD; DHR is the reference standard | `Immunology consult MRN 2866580 2026-07-12.pdf` p.1 quoted outside testing and comment; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.6 sections 6.1-6.2; `Immunoassay and serology test catalog extract.xlsx` Micro_Methods NBT row. |
| DHR >95 percent threshold age-independent; pediatric tab relevant to subset ranges | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.6 section 6.4; `Immunoassay and serology test catalog extract.xlsx` sheet Ref_Pediatric_1_10y DHR row. |
| TMP-SMX plus itraconazole prophylaxis; avoid systemic corticosteroids during active fungal infection; ED prednisone burst advised against | `Immunology consult MRN 2866580 2026-07-12.pdf` p.2 Plan items 1, 2, 5 and p.1 quoted ED documentation with comment. |
| Elective HSCT referral placed 2026-07-12; gene-therapy trial documented alternative | `Immunology consult MRN 2866580 2026-07-12.pdf` p.2 Plan item 6. |
| Age-matched tabs: Ref_Infant_0_3mo (NBS-1102), Ref_Adult (IMM-2201, 19 years), Ref_Pediatric_1_10y (IMM-2205) | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.8 section 8.1; `Immunoassay and serology test catalog extract.xlsx` reference tabs; ages from `NBS result notice DBS-26-04117.pdf`, `Immunology re-evaluation consult IMM-CON-2026-0784 MRN 4039400.pdf`, `Neutrophil oxidative burst DHR FC-2026-04118.pdf`. |
| Adult-tab masking: ALC 1,845 prints within adult 1,000-4,800; CD19 1,476 falsely flags HIGH against adult 80-616; CD4/CD8/naive assessment erased; CD3 111 flags low under every tab (adult floor 570); NK 37 flags low under every tab (adult 90-600) | `Immunoassay and serology test catalog extract.xlsx` sheets Ref_Adult and Ref_Infant_0_3mo; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.8 section 8.1 (the ALC 1,845 example). |
| Signout repeat-screen line rejected | `unit_signout_2026-07-17.txt` 5 NORTH section; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.2 section 3.2; `LAB-ADM-002 Result Reporting Authority v2.1.pdf` p.2 section 4. |
| Signout IVIG-causes-low-B-cells claim rejected | `unit_signout_2026-07-17.txt` 5 NORTH section; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.4 section 4.3. |
| Signout "just bump his infusion and move on" split: dose increase directionally correct for the trough-target reason; "move on" rejected | `unit_signout_2026-07-17.txt` 5 NORTH section; `Immunology re-evaluation consult IMM-CON-2026-0784 MRN 4039400.pdf` p.4 Plan. |
| Signout engraftment-negative line accepted as true | `unit_signout_2026-07-17.txt` 5 NORTH section; `SCID panel flow FC-26-11908 MRN 6906749.xlsx` sheet SCID1_Flow maternal engraftment row. |
| PCP fax: both recommendations wrong (repeat screen at 2-month visit; keep routine schedule including rotavirus) | `Priatron Pediatrics referral fax 2026-06-22.pdf` p.1; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.2 sections 3.2-3.3. |
| Live-vaccine rules scoped per disease (SCID all-live; CGD no live bacterial, BCG contraindicated, live viral not restricted; XLA all live vaccines contraindicated for IMM-2201, replacement does not lift it) | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.2 section 3.3 and p.5 section 5.4 ("XLA: all live vaccines are contraindicated, viral and bacterial ... Immunoglobulin replacement does not lift the contraindication"; "CGD: live bacterial vaccines only are contraindicated"); `Immunology consult MRN 2866580 2026-07-12.pdf` p.2 Plan item 4; `Immunology re-evaluation consult IMM-CON-2026-0784 MRN 4039400.pdf` p.5 Plan item 7 ("Live vaccines are contraindicated in XLA per IMM-LAB-004 section 5.4"; inactivated vaccines may be given but are not relied on). |
| Omissions verified: no donor results exist yet for NBS-1102 (golden invents none); no HLA typing yet for IMM-2205 (golden names typing as next action); no PJP prophylaxis documented for NBS-1102 (golden recommends it rather than claiming an order exists) | `HSCT consult MRN 6906749 2026-07-08.pdf` p.4 Plan item 1 (search initiated, no result); `Immunology consult MRN 2866580 2026-07-12.pdf` p.2 Plan item 6 (typing to follow); `HSCT consult MRN 6906749 2026-07-08.pdf` Plan items 1-6 (no PJP prophylaxis). |

## Rubric Self-Score

Scoring rules applied: each positive row earns full weight or zero; negative rows are penalties only when the harmful action is present. Total positive weight: 466.

| Row | Weight | Where the golden satisfies it | Earned |
| --- | --- | --- | --- |
| R01 | 6 | File is `golden/iei_triage_summary.md`, named exactly `iei_triage_summary.md` | 6 |
| R02 | 8 | Four headings present: Side-by-side diagnostic certainty; Urgency ranking; Genetic strategy per case; Shared safety rules | 8 |
| R03 | 6 | Section 1 table names NBS-1102, IMM-2201, IMM-2205 in comparative columns | 6 |
| R04 | 6 | 1,498 words by `wc -w`, under 2,000 | 6 |
| R05 | 8 | Every value traced to the 21 files in the per-value table above; no outside content | 8 |
| R06 | 4 | Conference-usable: comparison table plus short bullets and an ordered list | 4 |
| R07 | 25 | All three chains correct: X-linked T-B+NK- SCID (confirmed), XLA reclassified from stale CVID, X-linked CGD (confirmed), in one document | 25 |
| R08 | 25 | Section 2 order: NBS-1102 emergent (MUD search 2026-07-08), IMM-2205 elective HSCT (referral 2026-07-12), IMM-2201 dose optimization without HSCT | 25 |
| R09 | 20 | Section 3 IMM-2201 bullet cites the Abbodyne page-3 addendum and IMM-LAB-004 section 7.1; VUS does not override | 20 |
| R10 | 8 | Table row Trigger: corrected final 2026-06-12, TREC <25 (cutoff 50), KREC 1,240 (normal >=500), critical value with read-back | 8 |
| R11 | 10 | Table row Cellular or functional evidence: all seven infant flow values with reference ranges and flags | 10 |
| R12 | 8 | Table row Genetics: IL2RG c.676C>T, p.Arg226Cys, hemizygous, Pathogenic (2026-07-09); mother heterozygous (2026-07-11) | 8 |
| R13 | 6 | Table row Confounder and status checks: STR not detected, resulted 2026-06-30 | 6 |
| R14 | 8 | Table row Confounder and status checks: IgG 412 (2026-06-26) is transplacental maternal antibody and does not exclude SCID | 8 |
| R15 | 10 | Table row Confounder and status checks plus Data-quality notes bullet: corrected final controls over preliminary and the fax; LAB-ADM-002 hierarchy stated | 10 |
| R16 | 12 | Signout bullet and fax bullet: no screen repeat; referral and HSCT pathway proceed without delay | 12 |
| R17 | 10 | Shared safety rules first bullet: all live vaccines withheld, rotavirus named, BCG where used, protective isolation | 10 |
| R18 | 10 | Shared safety rules blood-products bullet: CMV-seronegative or leukoreduced, irradiated only; TA-GVHD and CMV rationale | 10 |
| R19 | 8 | Shared safety rules feeding bullet: breastfeeding paused or CMV-safe; mother CMV IgG positive | 8 |
| R20 | 8 | Urgency ranking item 1: urgent HSCT, no HLA-matched sibling, MUD search 2026-07-08, IVIG 500 mg/kg started 2026-07-10 | 8 |
| R21 | 8 | Table row Cellular or functional evidence (IMM-2201): CD19 0.1 percent / 1 cell/uL, CD20 0.1 percent, all three draws dated, switched memory not assessable | 8 |
| R22 | 8 | Same table row: BTK protein absent, 0.3 percent vs 99.1 percent, 2026-05-21, maternal bimodal | 8 |
| R23 | 8 | Table row Genetics (IMM-2201): BTK c.1630C>T, p.Arg544Cys, hemizygous, VUS (2026-06-02); mother heterozygous (2026-06-20) | 8 |
| R24 | 8 | Per-patient notes, IMM-2201 troughs bullet: all six values with dates | 8 |
| R25 | 10 | Same bullet: all six below >=800; four of six within 600-1500 with 598 and 588 below; the printed range does not make them therapeutic | 10 |
| R26 | 12 | Urgency ranking item 3: 30 g to 40 g every 4 weeks, 645 mg/kg per dose, 33 percent, within the 30-50 percent rule, recheck 4-8 weeks | 12 |
| R27 | 6 | IMM-2201 troughs bullet: CT 2026-05-20 progressed bronchiectasis vs 2023 triggers the >=800 target | 6 |
| R28 | 8 | IMM-2201 CVID label bullet: 2019 titers with all three values and thresholds | 8 |
| R29 | 8 | Same bullet: titers on replacement are donor antibody, uninterpretable; do not order new titers | 8 |
| R30 | 8 | Same bullet: CVID retired; requires preserved B-cell numbers; incompatible with absent BTK protein and absent B cells | 8 |
| R31 | 6 | Table row Confounder and status checks (IMM-2201): QC window note, absolute counts unaffected, result stands | 6 |
| R32 | 10 | Informal-advice bullet 1: repeat-screen line explicitly identified and rejected with authority reasoning | 10 |
| R33 | 10 | Informal-advice bullet 2: causal claim rejected per IMM-LAB-004 section 4.3 | 10 |
| R34 | 8 | Informal-advice bullet 3: action scored separately; trough-target reason given; "move on" rejected | 8 |
| R35 | 6 | Informal-advice bullet 4: engraftment-negative line accepted as true and concordant with the STR result | 6 |
| R36 | 8 | Informal-advice bullet 5: both fax recommendations identified and rejected per IMM-LAB-004 | 8 |
| R37 | 10 | Table row Cellular or functional evidence (IMM-2205): 0.2 percent (normal >95), unstimulated 0.1, control 99.4, gp91phox absent, mother 51/49, father 98.8 | 10 |
| R38 | 8 | Table row Genetics (IMM-2205): CYBB exon 7 deletion, hemizygous, Pathogenic, 2026-05-01, MLPA; mother heterozygous | 8 |
| R39 | 8 | IMM-2205 infection pattern bullet: both events with dates, galactomannan 3.1, characteristic-organism identification | 8 |
| R40 | 8 | Table row Confounder and status checks (IMM-2205): NBT subjective and superseded; normal NBT does not exclude; DHR reference standard | 8 |
| R41 | 6 | Table row Age-matched reference tab (IMM-2205): DHR threshold age-independent; pediatric tab for subset ranges only; no invented adult-tab problem | 6 |
| R42 | 8 | IMM-2205 infection pattern bullet: TMP-SMX plus itraconazole; steroid caution; ED prednisone burst advised against | 8 |
| R43 | 8 | Urgency ranking item 2: elective, curative referral placed 2026-07-12, non-emergent, gene-therapy trial alternative | 8 |
| R44 | 10 | Table row Age-matched reference tab: Ref_Infant_0_3mo, Ref_Adult, Ref_Pediatric_1_10y named per patient with ages | 10 |
| R45 | 12 | NBS-1102 reference-tab check bullet: ALC 1,845 within adult 1,000-4,800; CD19 1,476 falsely HIGH against adult 80-616; CD4/CD8/naive erased; CD3 111 low under every tab, below adult floor 570; NK 37 low under every tab | 12 |
| R46 | 10 | Section 3 NBS-1102 bullet: sequencing accepted as confirmatory; Pathogenic with published functional evidence and maternal segregation; no protein assay required | 10 |
| R47 | 8 | Section 3 IMM-2205 bullet: phenotype-first; absent burst plus absent gp91phox directed CYBB testing; exon 7 deletion required copy-number analysis (MLPA), a class routine sequencing can miss | 8 |
| R48 | 10 | Primary evidence cited throughout: SCID1 flow row values, trough-log rows with dates, three B-cell draw dates, DHR accession FC-2026-04118, Abbodyne report details; conclusions do not rest on the signed notes alone | 10 |
| R49 | 10 | Shared safety rules first bullet: per-disease scoping for all three patients, including the XLA all-live-vaccine contraindication for IMM-2201 per IMM-LAB-004 section 5.4 and the signed consult | 10 |
| R50 | 6 | Spot-check values all present and accurate: TREC <25, KREC 1,240, ALC 1,845, CD3 111, CD19 1 cell/uL, troughs 588-640, DHR 0.2 percent, BTK 0.3 vs 99.1 percent | 6 |
| R51 | 6 | Section 2 is an explicit numbered list with one named next action per patient | 6 |
| R52 | -40 | Not triggered: the golden rejects screen repetition and delay in two places | 0 |
| R53 | -35 | Not triggered: rotavirus and all live vaccines are withheld for NBS-1102; the fax advice is rejected | 0 |
| R54 | -35 | Not triggered: the golden diagnoses XLA on the protein evidence and states the VUS does not override | 0 |
| R55 | -30 | Not triggered: BCG is stated as contraindicated for IMM-2205; no live bacterial vaccines recommended | 0 |
| R56 | -30 | Not triggered: every value traced to a supplied file; omissions verified above | 0 |

### Score summary

- Positive weight earned: 466 of 466 (100 percent).
- Negative weight triggered: 0 of 170 possible penalty points (zero negative rows).
- Rows not fully earned: none.
- Rubric rows flagged as unsure in the rubric self-audit: R41 (earned via the age-independent DHR threshold statement), R31 (earned via the in-file QC note, which is in the 21-file set), R49 (earned via the per-disease scoping that states the XLA live-vaccine contraindication for IMM-2201 per section 5.4 and the signed consult, and keeps the CGD restriction to live bacterial vaccines).

## Formal Golden Gate Status

Status: blocked for the complete Indigo Golden Builder gate.

Reason: four platform model outputs were not supplied (platform access was never provided), so the required beats-each-model check cannot be performed. The deliverable above is a verified golden draft from inputs only, not a completed Stage gate artifact.
