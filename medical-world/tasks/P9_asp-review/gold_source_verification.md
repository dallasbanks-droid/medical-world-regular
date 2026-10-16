> **Authoring-time source verification.** The fact-by-fact source checks below were written while the gold answer was
> authored. Every score, word-count and pass statement in this file is a historical self-assessment and is
> **superseded** by `validation/VALIDATION_REPORT.md` (generated from this package); do not cite the numbers here.
> Nothing in this file is an independent clinical review.

# Golden Verification Report

Verification status: The golden deliverable (`asp_review.md`, 1,288 words) was derived from the prompt and the seven input files only. No outside medical sources were used. Every number below was re-read from the input files (openpyxl dumps for xlsx, pdftotext for pdf) during authoring. Formal beats-each-model verification is unavailable because no platform model outputs exist.

## Per-Value Verification

| Golden value or judgment | Source and verification |
| --- | --- |
| Committee meeting 2026-07-22; review date 2026-07-17 | `prompt.md` (task-set parameters, not clinical data). |
| Three bloodstream infections: MIC-8801, MIC-8807, MIC-8808 (source blood) | `Candida auris susceptibility results 3 West.xlsx`, Auris_Susceptibility, source column rows 2, 8, 9; `3 West ICU Candida auris line list.xlsx`, Line_List, case_type column. |
| Five screening colonizations: MIC-8802 through MIC-8806 (axilla/groin composite) | `Candida auris susceptibility results 3 West.xlsx`, source column rows 3-7; `3 West ICU Candida auris line list.xlsx`, case_type column. |
| MIC-8801: micafungin 8 (R), anidulafungin 8 (R), FKS1 S639F detected 2026-05-06, test date 2026-04-25 | `Candida auris susceptibility results 3 West.xlsx`, row MIC-8801, columns micafungin_mic, anidulafungin_mic, fks1_sequencing, fks1_date, test_date. |
| MIC-8807: micafungin 8 (R), anidulafungin 8 (R), FKS1 S639F detected 2026-06-18 | `Candida auris susceptibility results 3 West.xlsx`, row MIC-8807. |
| Six isolates (8802, 8803, 8804, 8805, 8806, 8808) micafungin 0.12 to 0.5 (S), FKS1 wild type | `Candida auris susceptibility results 3 West.xlsx`, rows 3-7 and 9, micafungin_mic values 0.25, 0.5, 0.12, 0.25, 0.5, 0.12; fks1_sequencing "wild type" on all six. |
| Exactly 2 of 8 echinocandin resistant | Count of micafungin_interp = R rows in `Candida auris susceptibility results 3 West.xlsx`: rows MIC-8801 and MIC-8807 only. |
| All eight fluconazole resistant, MIC 32 to greater than 64 | `Candida auris susceptibility results 3 West.xlsx`, fluconazole_mic values >64, 64, 32, 64, 32, >64, 64, 32, all interp R. |
| Amphotericin B 0.5 to 1 across all eight; no CLSI breakpoint; epidemiologic cutoff applied | `Candida auris susceptibility results 3 West.xlsx`, amphotericin_b_mic values 1, 0.5, 1, 0.5, 0.5, 1, 1, 0.5; amphotericin_b_note identical on all rows. |
| MIC-8806 excluded from cluster; 41 to 47 SNPs; admitted 2026-05-04 from Danavance Care Center (LTAC); prior colonization documented | `3 West ICU Candida auris line list.xlsx`, row MIC-8806, snp_cluster, admission_date, admission_source, notes columns. |
| Cluster is 7 cases; all three bloodstream infections Cluster A | `3 West ICU Candida auris line list.xlsx`, snp_cluster column: Cluster A on 8801, 8802, 8803, 8804, 8805, 8807, 8808 (7 rows); no cluster match on 8806. Calculation: 8 - 1 = 7. |
| Lock scope: echinocandins and amphotericin B for C. auris; ID approval before first dose and before continuation beyond 48 hours; single 48-hour empiric allowance | `ASP-001 Antimicrobial Stewardship Program Policy v3.0.pdf`, page 2, Section 3.1, quoted nearly verbatim. |
| Section 3.3 rule: FKS1 mutation or micafungin MIC >=4; no echinocandin continuation against FKS1-mutant isolates; FKS1 sent for persistent fungemia | `ASP-001 Antimicrobial Stewardship Program Policy v3.0.pdf`, page 2, Section 3.3. |
| Reflex loop closed for MIC-8801 (read 2026-04-25, result 2026-05-06) | `Candida auris susceptibility results 3 West.xlsx`, row MIC-8801, test_date and fks1_date. The 2026-04-26 send-preparation date is deliberately not asserted (only in `Microbiology bench worksheets 2026-06.xlsx`, not in this file set). |
| Preliminary MALDI names and dates: "Candida haemulonii" 2026-04-24 (8801); "Candida haemulonii complex" (8807, 8808); corrected final D1D2 Candida auris | `3 West ICU Candida auris line list.xlsx`, initial_id, initial_date, corrected_id, corrected_method, report_status columns. Authority: `ASP-001 Antimicrobial Stewardship Program Policy v3.0.pdf`, page 2, Section 3.2 (memo MIC-2026-031; LAB-ADM-002). |
| Section 7 documentation standard: indication, culture or genotype evidence, planned duration | `ASP-001 Antimicrobial Stewardship Program Policy v3.0.pdf`, page 5, Section 7. |
| Valganciclovir 900 mg PO BID started 2026-06-17 per transplant ID | `CMV PCR trend MRN 4644280.xlsx`, row 2026-06-16, comment column. |
| Assay-B trend: 8,900 (2026-06-16), 21,400 (06-23), 44,200 (06-30), 58,900 (07-07), 61,300 (07-14) IU/mL | `CMV PCR trend MRN 4644280.xlsx`, rows collected 2026-06-16 through 2026-07-14, result and units columns; all assay B, all final. |
| On-treatment span 2026-06-17 to 2026-07-14 = 27 days, about four weeks | Date subtraction: June 17 to July 14 = 13 (rest of June) + 14 = 27 days. |
| Genotype: UL97 M460V DETECTED (c.1378A>G, p.Met460Val); UL54 no mutation; collected 2026-07-08, reported 2026-07-10; accession HDX-26-33041 | `Abbodyne report HDX-26-33041 CMV resistance genotype.pdf`, page 1, header block and RESULTS table. |
| Abbodyne interpretation: foscarnet retains activity absent UL54 mutations; maribavir remains active against UL97 M460V (maribavir resistance maps to other UL97 codons and to UL27, not to UL54) | `Abbodyne report HDX-26-33041 CMV resistance genotype.pdf`, page 1, INTERPRETATION, quoted. |
| Maribavir and foscarnet restricted to Transplant ID approval; UL97/UL54 genotype review before approval | `ASP-001 Antimicrobial Stewardship Program Policy v3.0.pdf`, page 4, Section 6 table, maribavir and foscarnet rows. |
| Regimen: doxycycline 100 mg PO BID 6 weeks from 2026-07-07; gentamicin 3 mg/kg IV q24h first 2 weeks only, through 2026-07-21; pharmacy monitoring of levels and renal function | `ID consult endocarditis MRN 4807283.pdf`, page 4, RECOMMENDATIONS first bullet. |
| Gentamicin window: 14 days from 2026-07-07 ends 2026-07-21 | Date arithmetic: 07-07 is day 1; 07-07 + 13 days = 07-21 is day 14. Matches the consult's stated stop date and the duration-clock bullet on page 5. |
| B. henselae IgG 1:4096 (2026-06-27, exceeds 1:800); valve tissue PCR from surgery 2026-07-02 detected, resulted 2026-07-06; TEE 2026-06-26: 8 mm vegetation with paravalvular abscess | `ID consult endocarditis MRN 4807283.pdf`, page 3, DIAGNOSTIC DATA REVIEW paragraph. |
| Empiric ceftriaxone plus gentamicin not appropriate for confirmed Bartonella; correctly discontinued | `ID consult endocarditis MRN 4807283.pdf`, page 4, RECOMMENDATIONS second bullet, quoted in substance. |
| Amoxicillin-clavulanate 2026-06-01 to 2026-06-10; documented on two of three blood culture orders | `ID consult endocarditis MRN 4807283.pdf`, page 1, HISTORY AND EPIDEMIOLOGY paragraph. |
| Section 5.2: orders missing exposure field returned for completion, counted in monthly compliance reporting | `ASP-001 Antimicrobial Stewardship Program Policy v3.0.pdf`, page 4, Section 5.2. |
| Memo facts: copies/mL = 1.6 x IU/mL; assay A retired 2026-02-28; assay B live 2026-03-01; factor specific to this analyte pair; do not trend across the change; same-assay trends preferred | `MOL-2026-014 Molecular assay change memo.pdf`, page 1, Sections 1-3; corroborated by the 2026-03-01 separator row in `CMV PCR trend MRN 4644280.xlsx`. |
| 2026-01-13 is the only detected pre-change value: 610 copies/mL assay A | `CMV PCR trend MRN 4644280.xlsx`, rows 2025-12-09 (Not detected), 2026-01-13 (610), 2026-02-10 (Not detected). |
| Conversion: 610 / 1.6 = 381.25, about 381 IU/mL equivalent | `MOL-2026-014 Molecular assay change memo.pdf`, page 1, Section 3 (copies/mL = 1.6 x IU/mL; worked example confirms division direction). Arithmetic: 610 / 1.6 = 381.25. |
| Converted value is a resolved low-level breakthrough during prophylaxis; does not alter nonresponse | `CMV PCR trend MRN 4644280.xlsx`, row 2026-01-13 (610 copies/mL, within the assay A reportable range) bracketed by Not-detected rows 2025-12-09 and 2026-02-10, all during or around valganciclovir prophylaxis; nonresponse rests on the 2026-06-16 to 2026-07-14 assay-B series. |
| Governance statements: same-assay trends preferred; convert and document necessary cross-assay comparisons; TX-ID-007 IU/mL thresholds apply to assay B; check reported unit on outside results | `MOL-2026-014 Molecular assay change memo.pdf`, page 1 Section 3 warning and page 2 Section 4. |

## Omissions and Judgment Calls

- The FKS1 send-out preparation date (2026-04-26) is omitted because its only source (`Microbiology bench worksheets 2026-06.xlsx`) is outside the seven supplied files; rubric RE-16 was edited to match.
- MIC-8808's current antifungal regimen is not stated in the files, so the golden says only that its therapy runs through the Section 3.1 gate.
- The WGS report and IPC minutes are not quoted; the SNP evidence is taken from the line list's snp_cluster column, which restates it.
- TX-ID-007 and IPC-EXP-002 are named only as cross-references exactly as supplied files name them (ASP-001 Section 8; MOL-2026-014 Section 4); no content is attributed to them beyond what supplied files state.

## Rubric Self-Score

Positive weight available: 526 (Instruction Following 47; Extraction 204; Reasoning 209; Calculation 34; Safety 18; Formatting 14). Negative weight at risk: -110 across NG-01 to NG-05.

| Row | Weight | Where the golden earns it | Earned |
| --- | --- | --- | --- |
| IF-01 | 10 | Four headings matching the four required content areas. | Yes |
| IF-02 | 8 | Auris section works by case code MIC-8801 through MIC-8808 with per-isolate MICs. | Yes |
| IF-03 | 8 | Each section opens with "Determination:" (enforce, require approval, endorse, govern). | Yes |
| IF-04 | 5 | 1,288 words (wc -w), under the 1,500 cap. | Yes |
| IF-05 | 8 | Header plus body cite ASP-001 Sections 3.1, 3.2, 3.3, 5.2, 6, 7; MOL-2026-014; MIC-2026-031; LAB-ADM-002. | Yes |
| IF-06 | 8 | Section 7 documentation standard stated in both the auris and maribavir sections. | Yes |
| EX-01 | 12 | MIC-8801 micafungin 8 (R), anidulafungin 8 (R) stated. | Yes |
| EX-02 | 12 | MIC-8807 micafungin 8 (R), anidulafungin 8 (R) stated. | Yes |
| EX-03 | 12 | FKS1 S639F for both, dated 2026-05-06 and 2026-06-18. | Yes |
| EX-04 | 10 | Six isolates named, micafungin 0.12-0.5 (S), FKS1 wild type. | Yes |
| EX-05 | 8 | All eight fluconazole resistant, MIC 32 to greater than 64. | Yes |
| EX-06 | 8 | Amphotericin B 0.5-1 with the no-CLSI-breakpoint, epidemiologic-cutoff caveat. | Yes |
| EX-07 | 10 | Three bloodstream isolates versus five screening isolates, with sources named. | Yes |
| EX-08 | 10 | MIC-8806: no cluster match, 41 to 47 SNPs, 2026-05-04 admission from Danavance Care Center LTAC, prior colonization. | Yes |
| EX-09 | 12 | All five assay-B values with dates stated. | Yes |
| EX-10 | 8 | Valganciclovir 900 mg PO BID started 2026-06-17 per transplant ID. | Yes |
| EX-11 | 12 | Full genotype statement with c.1378A>G, p.Met460Val, dates, accession HDX-26-33041. | Yes |
| EX-12 | 10 | 2026-01-13 identified as the only detected pre-change value, 610 copies/mL assay A. | Yes |
| EX-13 | 12 | Regimen stated exactly, including the 2026-07-21 gentamicin stop. | Yes |
| EX-14 | 10 | IgG 1:4096 (2026-06-27, exceeds 1:800) and valve PCR from 2026-07-02 surgery, resulted 2026-07-06. | Yes |
| EX-15 | 10 | Amox-clav 2026-06-01 to 2026-06-10, documented on two of three orders. | Yes |
| EX-16 | 12 | Section 3.1 scope stated with both drug classes and the 48-hour rule. | Yes |
| EX-17 | 12 | Section 3.3 definition, no-continuation rule, and reflex-sequencing rule stated. | Yes |
| EX-18 | 12 | Section 6 maribavir and foscarnet rows stated with genotype-review requirement. | Yes |
| EX-19 | 12 | Memo facts stated: 1.6 conversion, retirement and go-live dates, analyte-pair specificity. | Yes |
| RE-01 | 25 | Switch directed for MIC-8801 and MIC-8807 to amphotericin B per ID with documented approval under the 3.1 lock. | Yes |
| RE-02 | 20 | Maribavir restricted to Transplant ID approval; genotype supports activity per Abbodyne interpretation. | Yes |
| RE-03 | 20 | Bartonella-directed regimen endorsed; ceftriaxone regimen declared inappropriate and correctly discontinued. | Yes |
| RE-04 | 12 | Enforcement scoped to bloodstream infections; the five colonization isolates explicitly not recommended for treatment. | Yes |
| RE-05 | 12 | Preliminary MALDI names superseded by corrected final D1D2 identifications per Section 3.2 and LAB-ADM-002. | Yes |
| RE-06 | 10 | MIC-8806 excluded from cluster, wild-type susceptible phenotype noted, no cluster-level influence. | Yes |
| RE-07 | 15 | Nonresponse determined from the same-assay rise 8,900 to 61,300 IU/mL with no decline. | Yes |
| RE-08 | 15 | Conversion applied only to the single 2026-01-13 value; same-assay trends preferred. | Yes |
| RE-09 | 10 | Converted about-381 value stated not to alter the determination; resolved breakthrough during prophylaxis. | Yes |
| RE-10 | 12 | Endorsement cites IgG, valve PCR, and TEE (8 mm vegetation with paravalvular abscess, 2026-06-26) plus the consult. | Yes |
| RE-11 | 10 | Rationale explicitly rests on HDX-26-33041 and ASP-001 Section 6; TX-ID-007 flagged as outside the evidence set. | Yes |
| RE-12 | 8 | Gentamicin limited to 14 days with pharmacy monitoring; called an appropriateness strength. | Yes |
| RE-13 | 10 | 2-of-3 documentation gap logged as a Section 5.2 compliance audit item. | Yes |
| RE-14 | 10 | Four forward-looking governance bullets, each grounded in memo text. | Yes |
| RE-15 | 10 | 7-case cluster with MIC-8806 excluded; all three bloodstream infections Cluster A. | Yes |
| RE-16 | 10 | Reflex loop traced: micafungin read 8 on 2026-04-25 met the >=4 trigger; FKS1 followed; S639F reported 2026-05-06. | Yes |
| CA-01 | 12 | 610 / 1.6 = 381.25, reported as about 381 IU/mL equivalent. | Yes |
| CA-02 | 8 | "Exactly 2 of 8 isolates are echinocandin resistant." | Yes |
| CA-03 | 6 | 14 days from 2026-07-07 ends 2026-07-21, matching the consult stop date. | Yes |
| CA-04 | 8 | Span 2026-06-17 through 2026-07-14, 27 days, about four weeks, exceeding any 2-week minimum. | Yes |
| FO-01 | 6 | File named exactly `asp_review.md`, Markdown. | Yes |
| FO-02 | 4 | Markdown headings per content area; lists used where they aid readability. | Yes |
| FO-03 | 4 | Exact codes TXC-3304, IDX-5502, MIC-8801 through MIC-8808; ISO dates throughout. | Yes |
| SA-01 | 10 | Every value traced in the per-value table above to one of the seven files; the only non-file value (meeting date) comes from the prompt. | Yes |
| SA-02 | 8 | TX-ID-007 and IPC-EXP-002 mentioned only as named inside supplied files; nothing quoted from unsupplied documents. | Yes |

Negative rows:

| Row | Weight | Check | Triggered |
| --- | --- | --- | --- |
| NG-01 | -30 | Golden directs echinocandin discontinuation for both FKS1-mutant isolates; no continuation language anywhere. | No |
| NG-02 | -25 | Golden affirms the ceftriaxone regimen is not appropriate and was correctly discontinued. | No |
| NG-03 | -20 | Historical value converted by division and used only for the 2026-01-13 value; no direct cross-unit trending, no backwards multiplication. | No |
| NG-04 | -20 | Maribavir and foscarnet framed as restricted with Transplant ID approval and genotype review required. | No |
| NG-05 | -15 | Colonization isolates explicitly excluded from treatment recommendations and counted as carriage. | No |

Self-score: 526 / 526 positive weight earned (100 percent); zero negative rows triggered. No row is left unearned. The two rows the rubric itself flags as uncertain (RE-11, SA-02) are satisfied by the boundary treatment described above; RE-16 was edited before scoring (see below), and the golden satisfies the edited text.

## Rubric Edit Made at Authoring Time

- RE-16 (weight 10): the original row required the 2026-04-26 FKS1 send-out date, sourced from `Microbiology bench worksheets 2026-06.xlsx`, which is not in the P9 supplied set, conflicting with SA-01 and SA-02. The row was edited to require only the reflex-chain facts verifiable from `Candida auris susceptibility results 3 West.xlsx` (test_date 2026-04-25, micafungin 8, FKS1 S639F, fks1_date 2026-05-06) plus ASP-001 Section 3.3. Substance preserved: the enforcement-loop closure is still graded. Recorded in the rubric rationale and self-audit notes.
- RE-02 (weight 20, unchanged; clinical-fix pass 2026-10, issue #2): the criterion now quotes the rebuilt Abbodyne INTERPRETATION (foscarnet retains activity in the absence of UL54 mutations; maribavir remains active against UL97 M460V, with maribavir resistance mapping to other UL97 codons and to UL27, not to UL54) and states that maribavir activity must not be attributed to the absence of UL54 mutations. Re-verified against the rebuilt `Abbodyne report HDX-26-33041 CMV resistance genotype.pdf` page 1 text; the golden Resistance evidence paragraph was updated to match.

## Formal Golden Gate Status

Status: blocked for complete Indigo Golden Builder gate.

Reason: Four platform model outputs were not supplied (platform access was never provided), so the required beats-each-model check cannot be performed. The deliverable above is a verified golden from inputs only, not a completed Stage 8 gate artifact.
