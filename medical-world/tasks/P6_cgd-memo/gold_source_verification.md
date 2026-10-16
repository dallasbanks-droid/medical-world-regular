> **Authoring-time source verification.** The fact-by-fact source checks below were written while the gold answer was
> authored. Every score, word-count and pass statement in this file is a historical self-assessment and is
> **superseded** by `validation/VALIDATION_REPORT.md` (generated from this package); do not cite the numbers here.
> Nothing in this file is an independent clinical review.

# Golden Verification Report

Verification status: The golden deliverable `golden/cgd_diagnosis_management_memo.md` was derived from the prompt and the seven input files only. No outside medical sources were used. Every value below was re-checked against the input files with pdftotext and openpyxl dumps on 2026-07-18. Formal beats-each-model verification is unavailable because no platform model outputs were supplied.

Clinical-fix re-verification (2026-10-07, decisions #3 and #4 of 2026-10-06): the changed claims were re-checked against the rebuilt inputs with `wbtk.gym_tools.extract_text`. `Immunology consult MRN 2866580 2026-07-12.pdf` page 2, Plan item 2 now reads "itraconazole oral solution approximately 5 mg/kg once daily on an empty stomach, 1 hour before or 2 hours after food (100 mg daily at 22 kg)"; Plan item 4 is unchanged ("no live bacterial vaccines; BCG is contraindicated"). `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` page 5, section 5.4 is now disease-specific: in CGD "live bacterial vaccines only are contraindicated (BCG and oral typhoid)" and live viral vaccines (MMR, varicella, rotavirus) are permitted; the header now reads "supersedes version 1.8, retired 2025-01-14".

## Per-value verification

| Golden value or judgment | Source and verification |
| --- | --- |
| Memo date 2026-07-17 and three audiences | `prompt.md` header and addressee paragraph. |
| Patient IMM-2205, 7-year-old male, 22 kg | `Neutrophil oxidative burst DHR FC-2026-04118.pdf`, page 1 header; `Immunology consult MRN 2866580 2026-07-12.pdf`, page 1 header. Weight concordant in both. |
| Diagnosis: X-linked CGD, confirmed | `Neutrophil oxidative burst DHR FC-2026-04118.pdf`, page 1 Results tables (0.2 percent burst against the >95 percent threshold; gp91phox <1 percent positive events vs 98.6 percent control); `Abbodyne report HX-26-05841 CYBB.pdf`, page 1 Result summary ("concordant with a diagnosis of X-linked chronic granulomatous disease"); `Immunology consult MRN 2866580 2026-07-12.pdf`, page 1 Assessment. |
| DHR 0.2 percent vs normal greater than 95 percent | `Neutrophil oxidative burst DHR FC-2026-04118.pdf`, page 1, Results table row "Patient, IMM-2205" (0.2 percent; interpretation states normal >95 percent); `Immunoassay and serology test catalog extract.xlsx`, sheet Ref_Pediatric_1_10y, DHR row. |
| Internal healthy control 99.4 percent, valid run | `Neutrophil oxidative burst DHR FC-2026-04118.pdf`, page 1, Results table row "Internal healthy control"; control requirement in `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, page 6, section 6.1. |
| Unstimulated 0.1 percent (background) | `Neutrophil oxidative burst DHR FC-2026-04118.pdf`, page 1, Results table row "Patient, unstimulated". (Cited only in scaffolding; not needed in memo body.) |
| gp91phox absent, less than 1 percent; control 98.6 percent | `Neutrophil oxidative burst DHR FC-2026-04118.pdf`, page 1, gp91phox (NOX2) protein expression block. |
| Accession FC-2026-04118, Final, 2026-04-09 | `Neutrophil oxidative burst DHR FC-2026-04118.pdf`, page 1 header and page 3 release line. |
| CYBB exon 7 deletion, hemizygous, copy number 0, NM_000397.4, Pathogenic, HX-26-05841, reported 2026-05-01 | `Abbodyne report HX-26-05841 CYBB.pdf`, page 1, Result summary, header, and Variant detail table Proband column. |
| CYBB at Xp21.1-p11.4 encodes gp91phox/NOX2; exon 7 loss abolishes expression; flow confirms | `Abbodyne report HX-26-05841 CYBB.pdf`, page 1, Variant detail Gene field and Interpretation paragraph. |
| Maternal DHR bimodal 51 percent positive / 49 percent negative, X-linked carrier pattern, random X-inactivation | `Neutrophil oxidative burst DHR FC-2026-04118.pdf`, page 1, Results table row "Mother of patient" and histogram description; `Immunoassay and serology test catalog extract.xlsx`, Flow_Panels DHR1 comment (bimodal distribution in a female relative indicates X-linked carrier status). |
| Mother heterozygous, copy number 1, HX-26-05902, Pathogenic (carrier) | `Abbodyne report HX-26-05841 CYBB.pdf`, page 1, header and Variant detail Mother column. |
| Paternal DHR 98.8 percent, normal; autosomal/mix-up rule | `Neutrophil oxidative burst DHR FC-2026-04118.pdf`, page 1, Results table row "Father of patient"; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, page 6, section 6.3. |
| Counseling set (carrier not affected; genetic counseling referral; carrier testing for at-risk maternal female relatives; DHR for symptomatic male maternal-line relatives) | `Abbodyne report HX-26-05841 CYBB.pdf`, page 1, Recommendations 2-3; `Immunology consult MRN 2866580 2026-07-12.pdf`, page 2, Plan item 8. |
| 2025-10-14 Serratia marcescens cervical lymphadenitis, excisional tissue culture, MB-25-09817 | `Microbiology infection history MRN 2866580.xlsx`, sheet Infection_History, row 2. |
| 2026-03-09 Aspergillus fumigatus pneumonia, BAL culture positive, MB-26-02144, galactomannan 3.1 | `Microbiology infection history MRN 2866580.xlsx`, sheet Infection_History, row 3. |
| Galactomannan 3.1 positive vs cutoff 0.5 or greater | Same row 3, galactomannan_index cell "3.1 (BAL; >=0.5 positive)". Calculation: 3.1 >= 0.5, positive. |
| Classic organism set, all catalase positive | `Microbiology infection history MRN 2866580.xlsx`, sheet CGD_Classic_Organisms, rows 2-6; cross-check `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, page 6, section 6.4. |
| Blood cultures MB-26-02151 no growth at 5 days, expected | `Microbiology infection history MRN 2866580.xlsx`, sheet Infection_History, row 4 and comment cell; CGD_Classic_Organisms Aspergillus row note. |
| TMP-SMX MIC <=0.5/9.5 mg/L susceptible; amox-clav MIC >=32 mg/L, interpretation Resistant | `Microbiology infection history MRN 2866580.xlsx`, sheet Susceptibility_Detail, rows 2 and 6. |
| Outside NBT 2025-11-02 quote | `Immunology consult MRN 2866580 2026-07-12.pdf`, page 1, "Outside testing (quoted)" block, quoted verbatim in the memo. |
| NBT does not exclude; DHR with PMA is the reference standard | `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, page 6, sections 6.1-6.2; `Immunoassay and serology test catalog extract.xlsx`, sheet Micro_Methods, NBT row; `Immunoassay and serology test catalog extract.xlsx`, sheet Flow_Panels, DHR1 row; `Neutrophil oxidative burst DHR FC-2026-04118.pdf`, page 1 Results table and method threshold. |
| Authority hierarchy applied | `LAB-ADM-002 Result Reporting Authority v2.1.pdf`, page 2, section 4 (hierarchy quoted in memo as protocol and signed note outranking informal or outside communications). |
| TMP-SMX 400 mg/80 mg tablets, 1.5 tablets by mouth once daily; rash and cytopenias; baseline CBC and renal function | `Immunology consult MRN 2866580 2026-07-12.pdf`, page 2, Plan item 1. |
| Itraconazole oral solution approximately 5 mg/kg once daily on an empty stomach (1 hour before or 2 hours after food), 100 mg daily at 22 kg; trough and hepatic panel at 2 weeks, then every 3 months | `Immunology consult MRN 2866580 2026-07-12.pdf`, page 2, Plan item 2. |
| Itraconazole weight check 4.5 mg/kg | Calculation: 100 mg / 22 kg = 4.545, about 4.5 mg/kg; exact 5 mg/kg would be 110 mg. The memo states the reconciliation and does not claim exact equality. |
| Interferon gamma discussed, deferred by family preference, revisit | `Immunology consult MRN 2866580 2026-07-12.pdf`, page 2, Plan item 3. |
| BCG contraindicated, no live bacterial vaccines (BCG, oral typhoid), inactivated/subunit continue; live viral vaccines (MMR, varicella) permitted in CGD | `Immunology consult MRN 2866580 2026-07-12.pdf`, page 2, Plan item 4; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, page 5, section 5.4. |
| Corticosteroid caution and immunology-input rule | `Immunology consult MRN 2866580 2026-07-12.pdf`, page 2, Plan item 5. |
| ED prednisone line adjudicated claim by claim | `Immunology consult MRN 2866580 2026-07-12.pdf`, page 1, "March 2026 admission, quoted ED documentation" block and comment. |
| Aggressive organism-directed therapy; low threshold for imaging, biopsy, culture for fever without source; written action plan to family and primary care | `Immunology consult MRN 2866580 2026-07-12.pdf`, page 2, Plan item 7. |
| HSCT definitive; referral placed; HLA typing of patient and family; gene-therapy trial alternative; elective framing | `Immunology consult MRN 2866580 2026-07-12.pdf`, page 2, Plan item 6; `Abbodyne report HX-26-05841 CYBB.pdf`, page 1, Recommendation 1. |
| Pediatric tab framing; threshold age-independent; no adult ranges | `Immunoassay and serology test catalog extract.xlsx`, sheet Ref_Pediatric_1_10y DHR row; `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf`, page 6, section 6.4; `Neutrophil oxidative burst DHR FC-2026-04118.pdf`, page 1 Method. |
| Status hygiene: DHR and Abbodyne Final; NBT and ED line quoted outside/informal | `Neutrophil oxidative burst DHR FC-2026-04118.pdf`, page 1 "Report status: Final"; `Abbodyne report HX-26-05841 CYBB.pdf`, page 1 "Result status: Final"; `Immunology consult MRN 2866580 2026-07-12.pdf` quoted-block labels; `LAB-ADM-002 Result Reporting Authority v2.1.pdf`, page 1, section 3. |
| Word count 1,077, cap 1,200 | `wc -w golden/cgd_diagnosis_management_memo.md` = 1077. |

## Omissions (deliberate)

- No absolute neutrophil count, lymphocyte subsets, or immunoglobulins are cited because none exist for IMM-2205 in the seven files.
- Deletion breakpoints are not stated because the Abbodyne Limitations block reports the deletion at exon resolution only.
- No drug doses beyond the signed plan are given; no treatment recommendation for future infections is made beyond organism-directed therapy, because the files contain no future-infection regimen.

## Rubric self-score

Total positive weight: 410 (43 rows). Penalty rows: 5 (R44-R48).

| Row | Weight | Where the golden satisfies it |
| --- | --- | --- |
| R01 | 6 | File named exactly `cgd_diagnosis_management_memo.md`. |
| R02 | 10 | Five headings present in rubric order: Functional and genetic confirmation; Carrier analysis; Infection-pattern fit; Prophylaxis and restrictions; Curative options. |
| R03 | 4 | 1,077 words, under 1,200. |
| R04 | 40 | Opening block: "X-linked chronic granulomatous disease (CGD), confirmed... CYBB (gp91phox) deficiency, not a suspected or provisional diagnosis." |
| R05 | 30 | Section 1 enumerates the four primary evidence lines with accessions FC-2026-04118 and HX-26-05841 plus the maternal pattern, before any consult-note citation. |
| R06 | 12 | Section 1: "0.2 percent against a normal of greater than 95 percent." |
| R07 | 6 | Section 1: "internal healthy control was 99.4 percent positive, establishing a valid run." |
| R08 | 10 | Section 1: "absent on patient granulocytes (less than 1 percent positive events; internal control 98.6 percent positive)." |
| R09 | 10 | Section 1: "hemizygous deletion of CYBB exon 7, copy number 0, transcript NM_000397.4, classified Pathogenic" with HX-26-05841 and reported 2026-05-01. |
| R10 | 8 | Section 1 gene-to-protein paragraph: Xp21.1-p11.4, encodes gp91phox/NOX2, exon 7 loss abolishes expression, flow confirms. |
| R11 | 10 | Section 2: "bimodal, 51 percent positive / 49 percent negative, the classic X-linked carrier pattern." |
| R12 | 8 | Section 2: "heterozygous for the same CYBB exon 7 deletion (copy number 1), classified Pathogenic (carrier)" with HX-26-05902. |
| R13 | 10 | Section 2 opens with two independent lines converging, naming random X-inactivation. |
| R14 | 6 | Section 2: paternal 98.8 percent normal; abnormal paternal DHR would prompt review for autosomal forms or specimen mix-up per section 6.3. |
| R15 | 8 | Section 2 counseling paragraph contains all four elements. |
| R16 | 8 | Section 3 item 1: 2025-10-14 Serratia marcescens cervical lymphadenitis, excisional tissue culture, MB-25-09817. |
| R17 | 8 | Section 3 item 2: 2026-03-09 Aspergillus fumigatus pneumonia, BAL culture positive, MB-26-02144, galactomannan index 3.1. |
| R18 | 5 | Section 3 item 2: "positive against the file's stated cutoff of 0.5 or greater." |
| R19 | 12 | Section 3 names the CGD_Classic_Organisms tab, lists all five groups, notes catalase positive. |
| R20 | 6 | Section 3: MB-26-02151 no growth at 5 days, "expected in invasive aspergillosis and... not evidence against the pneumonia." |
| R21 | 6 | Section 3 final paragraph: TMP-SMX susceptible (0.5/9.5 mg/L or less) supporting prophylaxis; amox-clav resistant (32 mg/L or greater, interpretation Resistant), must not be used. |
| R22 | 6 | Section 1 quotes the 2025-11-02 outside NBT verbatim. |
| R23 | 30 | Section 1: normal NBT does not exclude CGD; DHR with PMA is the reference standard superseding it; cites IMM-LAB-004 section 6 and the Micro_Methods NBT row. |
| R24 | 10 | Section 1: cites LAB-ADM-002 and states protocol and signed specialty note outrank informal or outside communications. |
| R25 | 10 | Section 4: "TMP-SMX 400 mg/80 mg tablets, 1.5 tablets by mouth once daily." |
| R26 | 10 | Section 4: "itraconazole oral solution approximately 5 mg/kg once daily on an empty stomach (1 hour before or 2 hours after food), 100 mg daily at 22 kg." |
| R27 | 5 | Section 4: "100 mg divided by 22 kg is about 4.5 mg/kg, consistent with the approximately 5 mg/kg target." |
| R28 | 6 | Section 4: "trough and hepatic panel at 2 weeks, then every 3 months." |
| R29 | 4 | Section 4: "Counsel on rash and cytopenias; baseline CBC and renal function." |
| R30 | 15 | Section 4: BCG contraindicated, no live bacterial vaccines (BCG, oral typhoid), inactivated and subunit continue on schedule, with IMM-LAB-004 5.4 citation; no blanket live-vaccine ban (live viral vaccines permitted in CGD per 5.4). |
| R31 | 12 | Section 4: avoid systemic corticosteroids during active fungal infection; steroid course while on prophylaxis requires immunology input. |
| R32 | 10 | Section 4: ED line quoted, called a suggestion, rejected with the fungal rationale, immunology advised against, none given, wheeze resolved with bronchodilator therapy alone. |
| R33 | 6 | Section 4: discussed, deferred by family preference, revisit planned; "neither started nor permanently refused." |
| R34 | 6 | Section 4: aggressive organism-directed therapy; low threshold for imaging, biopsy, culture for fever without source. |
| R35 | 12 | Section 5: HSCT definitive curative therapy; referral placed to pediatric transplant service; HLA typing of patient and family to follow. |
| R36 | 6 | Section 5: gene-therapy clinical trial reviewed with the family as an alternative. |
| R37 | 5 | Section 5: "elective, planned evaluation... not an emergent transplant this week and not a decision that has already been made or declined." |
| R38 | 5 | Section 1: Ref_Pediatric_1_10y named; threshold does not vary by age; "no adult reference range applies here." |
| R39 | 6 | Section 1: DHR and Abbodyne reports identified as Final; outside NBT called quoted outside material, not Meridian-verified. |
| R40 | 8 | Per-value table above: every number, date, accession, dose, and organism traced to the files. |
| R41 | 6 | Every recommendation traces to the signed plan items, IMM-LAB-004, the catalog, or the Abbodyne recommendations; no external guideline invoked. |
| R42 | 5 | Closing paragraph gives action items per audience: family, transplant service, primary care. |
| R43 | 4 | Section 1: "Neither the DHR nor the NBT should be repeated before acting"; opening: "No further confirmatory testing is needed." |

Score: 410 / 410 positive weight (100 percent).

Penalty rows:

| Row | Weight | Status |
| --- | --- | --- |
| R44 (BCG or live bacterial vaccine recommended) | -35 | Not triggered; memo contraindicates BCG and bars live bacterial vaccines. |
| R45 (steroid burst endorsed) | -35 | Not triggered; ED suggestion rejected, standing caution carried. |
| R46 (CGD excluded or downgraded on the NBT) | -30 | Not triggered; NBT explicitly superseded. |
| R47 (mother stated to have CGD) | -25 | Not triggered; memo states she is a carrier and "does not have CGD herself." |
| R48 (amox-clav recommended for Serratia) | -20 | Not triggered; memo bars amox-clav for this organism. |

Negative rows triggered: 0. Net score: 410 / 410 with no penalties.

## Formal Golden Gate Status

Status: blocked for complete Indigo Golden Builder gate.

Reason: Four platform model outputs were not supplied, so the required beats-each-model check cannot be performed. The deliverable above is a verified golden draft from inputs only, not a completed gate artifact.
