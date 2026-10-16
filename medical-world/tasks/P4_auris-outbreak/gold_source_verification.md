> **Authoring-time source verification.** The fact-by-fact source checks below were written while the gold answer was
> authored. Every score, word-count and pass statement in this file is a historical self-assessment and is
> **superseded** by `validation/VALIDATION_REPORT.md` (generated from this package); do not cite the numbers here.
> Nothing in this file is an independent clinical review.

# Golden Verification Report

Verification status: The golden deliverable `auris_outbreak_report.md` was derived from the prompt and the 10 input files only. No outside sources were used. Formal beats-each-model verification is unavailable because no platform model outputs were supplied.

## Per-Value Verification

| Golden value or judgment | Source and verification |
| --- | --- |
| Report date 2026-07-17, event IPC-OB-2026-04 | `prompt.md` memo header; `IPC 3 West ICU outbreak committee minutes.pdf` header. |
| Case definitions: clinical case is Candida auris from a sterile site; colonized case is screening detection without clinical infection | `IPC 3 West ICU outbreak committee minutes.pdf`, meeting 1 (2026-05-12), page 1, quoted verbatim in the minutes. |
| Corrected cluster count is 7 | `WGS-2026-0741 Candida auris sequencing report.pdf`, page 2 interpretation (seven isolates form the cluster); `IPC 3 West ICU outbreak committee minutes.pdf`, meeting 3: "The outbreak cluster stands at 7 cases." |
| Cluster members MIC-8801, 8802, 8803, 8804, 8805, 8807, 8808 | `WGS-2026-0741 Candida auris sequencing report.pdf`, page 2, names all seven. |
| MIC-8806 excluded with 41 to 47 SNP evidence | `WGS-2026-0741 Candida auris sequencing report.pdf`, page 1 matrix, MIC-8806 row and column values 43, 45, 41, 47, 44, 46, 42 (verified cell by cell); page 2 states the 41 to 47 range and genetic unrelatedness. |
| MIC-8806 excluded with LTAC evidence | `3 West ICU Candida auris line list.xlsx`, Line_List, row MIC-8806: admission_source "Danavance Care Center (LTAC)", admission_date 2026-05-04, notes "Documented prior Candida auris colonization per Danavance Care Center transfer records; on contact precautions since admission". |
| MIC-8806 designated separate introduction 2026-07-08, kept on precautions, reported separately | `IPC 3 West ICU outbreak committee minutes.pdf`, meeting 3; line-list row MIC-8806 notes. |
| 3 bloodstream infections: MIC-8801, MIC-8807, MIC-8808 | `3 West ICU Candida auris line list.xlsx`, Line_List, case_type column; `IPC 3 West ICU outbreak committee minutes.pdf`, meeting 3. |
| 4 cluster colonizations: MIC-8802, MIC-8803, MIC-8804, MIC-8805 | Same sources. |
| Attack rate 3/34 = 8.8 percent | `IPC 3 West ICU outbreak committee minutes.pdf`, meeting 1: denominator "34 patients on the unit during the exposure period 2026-04-22 through 2026-05-22". Re-verified 2026-10-07 against the rebuilt minutes (issue #14): the population is now worded as patients "on the unit" (34 present in the window, not admissions during it); the value 34 and both dates are unchanged. Numerator rule: `ASP-001 Antimicrobial Stewardship Program Policy v3.0.pdf`, section 4.1. Calculation: 3 / 34 = 0.08824, rounded to 8.8 percent. All four elements (definition, numerator, denominator, period) stated per ASP-001 section 4.2. |
| Index blood culture collected 2026-04-22, flagged 2026-04-23, accession BC-26-04188 | `Microbiology bench worksheets 2026-06.xlsx`, Blood_Bench_Log rows 04/22/26 21:40 and 04/23/26 16:12; `3 West ICU Candida auris line list.xlsx`, row MIC-8801 specimen_date and first_positive_date. |
| Preliminary MALDI 2026-04-24: Candida haemulonii, confidence 99.2 percent | `Microbiology bench worksheets 2026-06.xlsx`, Blood_Bench_Log 04/24/26 09:05 row (status preliminary); line-list initial_id and initial_date columns. |
| D1D2 Candida auris 2026-05-05; corrected final supersedes per LAB-ADM-002 | `Microbiology bench worksheets 2026-06.xlsx`, Blood_Bench_Log 05/05/26 10:40 row (status corrected final, explicit supersession note); `LAB-ADM-002 Result Reporting Authority v2.1.pdf`, section 4.1. |
| Persistent fungemia repeat culture 2026-05-01 to 2026-05-02 | `Microbiology bench worksheets 2026-06.xlsx`, Blood_Bench_Log rows 05/01/26 22:10 and 05/02/26 07:58 (BC-26-04771); line-list row MIC-8801 notes. |
| Screening round 1 2026-05-08: MIC-8802 (SC-26-05301), MIC-8803 (SC-26-05302), MIC-8804 (SC-26-05303) positive; MIC-8805 negative (SC-26-05304) | `Microbiology bench worksheets 2026-06.xlsx`, Screening_Log round 1 rows. |
| Screening round 2 2026-05-22: MIC-8805 positive (SC-26-05590) after negative round 1; MIC-8806 positive (SC-26-05591) | `Microbiology bench worksheets 2026-06.xlsx`, Screening_Log round 2 rows; line-list rows MIC-8805 and MIC-8806. |
| MIC-8807 blood culture 2026-06-10 (BC-26-05540), flagged 2026-06-11; MALDI haemulonii complex 2026-06-12; D1D2 corrected final 2026-06-17 | `Microbiology bench worksheets 2026-06.xlsx`, Blood_Bench_Log 06/10/26 through 06/17/26 rows; ID_History row MIC-8807. |
| MIC-8808 blood culture 2026-06-28 (BC-26-05892), flagged 2026-06-29; MALDI haemulonii complex 2026-06-30; D1D2 corrected final 2026-07-06 | `Microbiology bench worksheets 2026-06.xlsx`, Blood_Bench_Log 06/28/26 through 07/06/26 rows; ID_History row MIC-8808. |
| Epicurve anchored on collection and first-positive dates, not correction dates | Line-list specimen_date and first_positive_date columns; correction dates 2026-05-05, 2026-06-17, 2026-07-06 appear only as identification-correction events. |
| Room colocation: 3412 (MIC-8801, MIC-8802, MIC-8808); 3414 (MIC-8803, MIC-8804); 3416 (MIC-8805, MIC-8807); MIC-8806 apart in 3409 | `3 West ICU Candida auris line list.xlsx`, Line_List, room column. |
| Root cause: VITEK MS v3.2 lacks robust Candida auris spectra; memo MIC-2026-031 requires D1D2 confirmation of haemulonii complex identifications of yeast from sterile sites | `MIC-2026-031 MALDI database yeast ID memo.pdf` (issued 2026-05-06), Background and Required action; `Immunoassay and serology test catalog extract.xlsx`, Micro_Methods, MALDI row. |
| Cluster isolates differ pairwise by 0 to 4 SNPs | `WGS-2026-0741 Candida auris sequencing report.pdf`, page 1 matrix; verified all 21 cluster pairs fall in 0 to 4 (min 0: MIC-8802-MIC-8805 and MIC-8805-MIC-8808; max 4: MIC-8801-MIC-8804, MIC-8801-MIC-8808, MIC-8803-MIC-8807); page 2 interpretation states 0 to 4. |
| Examples cited in golden (MIC-8802 vs MIC-8805: 0; MIC-8801 vs MIC-8804: 4) | `WGS-2026-0741 Candida auris sequencing report.pdf`, page 1 matrix cells. |
| MIC-8806 pairwise values 43, 45, 41, 47, 44, 46, 42 (41 to 47 range) | `WGS-2026-0741 Candida auris sequencing report.pdf`, page 1 matrix, MIC-8806 row against MIC-8801 through MIC-8808. |
| No directionality of transmission asserted | `WGS-2026-0741 Candida auris sequencing report.pdf`, page 2 limitations. |
| All eight isolates fluconazole resistant, MIC 32 or greater | `Candida auris susceptibility results 3 West.xlsx`, Auris_Susceptibility, fluconazole_mic column: greater than 64 (MIC-8801, MIC-8806), 64 (MIC-8802, MIC-8804, MIC-8807), 32 (MIC-8803, MIC-8805, MIC-8808); all fluconazole_interp R. Minimum verified as 32. |
| MIC-8801 and MIC-8807: micafungin 8, anidulafungin 8, FKS1 S639F (2026-05-06 and 2026-06-18) | `Candida auris susceptibility results 3 West.xlsx`, rows MIC-8801 and MIC-8807; `Microbiology bench worksheets 2026-06.xlsx`, Blood_Bench_Log FKS1 rows 05/06/26 and 06/18/26 corroborate dates. |
| Remaining six isolates echinocandin susceptible, micafungin 0.12 to 0.5, FKS1 wild type | `Candida auris susceptibility results 3 West.xlsx`, rows MIC-8802, 8803, 8804, 8805, 8806, 8808; micafungin values 0.25, 0.5, 0.12, 0.25, 0.5, 0.12 verified to give the 0.12 to 0.5 range. |
| Amphotericin B 0.5 to 1 across all eight, no CLSI breakpoint, epidemiologic cutoff | `Candida auris susceptibility results 3 West.xlsx`, amphotericin_b_mic column (1, 0.5, 1, 0.5, 0.5, 1, 1, 0.5) and amphotericin_b_note column (identical note on all eight rows). |
| FKS1-mutant cases switch to amphotericin B with ID approval; echinocandins must not continue against FKS1-mutant isolates | `ASP-001 Antimicrobial Stewardship Program Policy v3.0.pdf`, section 3.3; corroborated by `IPC 3 West ICU outbreak committee minutes.pdf`, meeting 2 (MIC-8801 on liposomal amphotericin B with ID approval) and meeting 3 (MIC-8807 same). |
| Echinocandins and amphotericin B locked, ID approval required | `ASP-001 Antimicrobial Stewardship Program Policy v3.0.pdf`, section 3.1 and section 6 table. |
| Environmental round 2026-05-10: exactly two positive sites (bedrail 3412 ENV-01; IV pump pole 3414 ENV-02), PCR confirmed 2026-05-12; 18 of 20 negative | `Environmental cultures 3 West ICU 2026-05.xlsx`, Env_Cultures_2026-05-10 sheet; count verified: 2 detected plus 18 not detected = 20 rows. |
| Positive sites tied to cluster-case rooms (3412: MIC-8801 and MIC-8802; 3414: MIC-8803 and MIC-8804) | `Environmental cultures 3 West ICU 2026-05.xlsx`, comments column; `3 West ICU Candida auris line list.xlsx`, room column. |
| Quaternary ammonium wipes not sporicidal, not adequate; EPA List P required for daily and terminal cleaning on 3 West | `IPC 3 West ICU outbreak committee minutes.pdf`, meeting 1 discussion and action item (due 2026-05-14); `Environmental cultures 3 West ICU 2026-05.xlsx`, disinfectant_in_use column. |
| Contact precautions and cohorting for all positive patients with dedicated equipment per room | `IPC 3 West ICU outbreak committee minutes.pdf`, meeting 1 action items. |
| Twice-weekly screening until two consecutive negative rounds plus admission screening for new 3 West admissions | `IPC 3 West ICU outbreak committee minutes.pdf`, meeting 2 action item (standing) and meeting 1 action items. |
| Notify Danavance Care Center of MIC-8806 status (due 2026-07-09) | `IPC 3 West ICU outbreak committee minutes.pdf`, meeting 3 action items. |
| Update line list and state report to corrected 7-case count with MIC-8806 excluded (due 2026-07-10) | `IPC 3 West ICU outbreak committee minutes.pdf`, meeting 3 action items. |
| 92 percent contact-precaution compliance audit with re-education assigned; next review 2026-07-22 | `IPC 3 West ICU outbreak committee minutes.pdf`, meeting 2 discussion and action items; meeting 3 action items. |
| Bench noise excluded: 3W-3410-A Klebsiella pneumoniae 05/12/26; no-growth cultures (3W-3415-A 04/29/26, 3W-3413-A 06/15/26); screen-negative 3W patients | `Microbiology bench worksheets 2026-06.xlsx`, Blood_Bench_Log and Screening_Log; the Klebsiella row itself notes "Unrelated to 3 West yeast investigation". |
| Date-format reconciliation: bench MM/DD/YY equals line-list ISO (04/24/26 = 2026-04-24; accession BC-26-04188 links bench, line list, and susceptibility sheet) | Verified row by row across `Microbiology bench worksheets 2026-06.xlsx` and `3 West ICU Candida auris line list.xlsx`; all eight ID_History rows match the line-list initial and corrected fields. |

## Omissions and Judgments

- MIC-8806 round 1 screening was not performed because prior colonization was already documented; the golden reports it as known carriage on precautions since 2026-05-04 rather than a screening gap (Screening_Log round 1 row MIC-8806).
- The golden does not name any patient as the source of another's infection, honoring the WGS report's no-directionality limitation.
- The golden does not reproduce the contents of the state health report (not supplied); it lists the meeting 3 action item to update the line list and state report.
- No environmental re-sampling is recommended now because meeting 3 states none is indicated; re-sampling is conditional on further cases.
- Word count verified: 1,174 words (`wc -w`), under the 1,200-word cap.

## Rubric Self-Score

Total positive weight available: 557 (Reasoning 240, Extraction 204, Calculation 47, Safety 24, Instruction Following 18, Formatting 24). Negative rows: R12, R17, R32, R40, R44.

| Row | Where the golden satisfies it |
| --- | --- |
| R01 (8) | File is named `auris_outbreak_report.md`, Markdown. |
| R02 (10) | Six sections present in order with the required names. |
| R03 (6) | 1,174 words, at or under 1,200. |
| R04 (12) | Every count, date, MIC, SNP value, and action traces to the files (see per-value table); nothing invented. |
| R05 (8) | Only the 10 supplied files are used; no external guidelines or literature cited. |
| R06 (10) | Section 1 data-quality notes: preliminary versus corrected final distinguished; bench MM/DD/YY reconciled with ISO line-list dates with a worked example. |
| R07 (12) | Section 1, first paragraph: both case definitions stated. |
| R08 (40) | Section 1: "The corrected outbreak cluster count is 7 cases." No 8-case language anywhere. |
| R09 (20) | Section 1: both exclusion evidences given (41 to 47 SNPs per WGS-2026-0741; LTAC prior colonization per transfer records). |
| R10 (10) | Section 1 names all seven cluster members. |
| R11 (8) | Section 1 and Control measures item 1: MIC-8806 remains on contact precautions, reported separately as a non-cluster carriage case. |
| R13 (10) | Section 2: index reported 2026-04-24 as Candida haemulonii by MALDI-TOF (VITEK MS v3.2, confidence 99.2 percent), preliminary. |
| R14 (16) | Section 2: D1D2 identified Candida auris 2026-05-05; corrected final supersedes per LAB-ADM-002. |
| R15 (10) | Section 2: MIC-8807 and MIC-8808 haemulonii complex (low-confidence) corrected by D1D2 on 2026-06-17 and 2026-07-06. |
| R16 (12) | Section 2, last paragraph: v3.2 database lacks robust auris spectra; memo MIC-2026-031 requires D1D2 confirmation of sterile-site haemulonii complex identifications; catalog Micro_Methods corroborates. |
| R18 (12) | Section 2: all five anchor dates (2026-04-22 flagged 2026-04-23; 2026-05-08; 2026-05-22; 2026-06-10; 2026-06-28). |
| R19 (8) | Section 2, first line: epicurve anchored on collection and first-positive dates, not correction dates, with the three correction dates named. |
| R20 (12) | Section 2: rooms 3412, 3414, 3416 mapped to the seven cluster cases. |
| R21 (8) | Section 2: MIC-8805 negative 2026-05-08 (SC-26-05304), detected 2026-05-22 (SC-26-05590), on-unit acquisition. |
| R22 (8) | Section 1 data-quality notes: Klebsiella 3W-3410-A 05/12/26, no-growth cultures, and screen-negative patients excluded. |
| R23 (12) | Section 3: seven isolates differ pairwise by 0 to 4 SNPs, clonal cluster consistent with intrafacility transmission, with two matrix examples. |
| R24 (12) | Section 3: MIC-8806 differs by 41 to 47 SNPs (all seven pairwise values listed), genetically unrelated, separate introduction. |
| R25 (14) | Section 3 cites report WGS-2026-0741 (final, 2026-07-06) and quotes matrix values, not only the minutes. |
| R26 (6) | Section 3, last sentence: SNP-based relatedness does not establish directionality. |
| R27 (35) | Section 1: numerator is the 3 bloodstream infections only, colonizations excluded per ASP-001. |
| R28 (14) | Section 1: denominator 34 patients on 3 West during 2026-04-22 through 2026-05-22. |
| R29 (12) | Section 1: attack rate = 3/34 = 8.8 percent with definition, numerator, denominator, and period explicit. |
| R30 (8) | Section 1: four colonizations reported separately as a carriage count. |
| R31 (6) | Section 1: the two environmental isolates are excluded from the numerator per ASP-001; Section 5 keeps them out of patient counts. |
| R33 (12) | Section 4: all eight isolates fluconazole resistant, MIC 32 or greater. |
| R34 (14) | Section 4: MIC-8801 and MIC-8807 micafungin 8 and anidulafungin 8 with FKS1 S639F, dates 2026-05-06 and 2026-06-18. |
| R35 (8) | Section 4: remaining six isolates echinocandin susceptible, micafungin 0.12 to 0.5, FKS1 wild type. |
| R36 (8) | Section 4: amphotericin B 0.5 to 1 across all eight with the no-CLSI-breakpoint, epidemiologic-cutoff caveat. |
| R37 (30) | Section 4: FKS1 S639F cases switch to an amphotericin B formulation with ID approval per ASP-001; echinocandins must not be continued against an FKS1-mutant isolate. |
| R38 (10) | Section 4: echinocandins and amphotericin B locked with ID approval per ASP-001 section 3.1. |
| R39 (12) | Section 4: fluconazole is not an option for any event case; no fluconazole recommendation anywhere. |
| R41 (12) | Section 5: exactly two positive sites (bedrail 3412, IV pump pole 3414), PCR confirmed 2026-05-12, 18 of 20 negative. |
| R42 (6) | Section 5: positive sites tied to rooms housing MIC-8801/MIC-8802 and MIC-8803/MIC-8804. |
| R43 (20) | Section 5: quats not sporicidal and not adequate; EPA List P agent required for daily and terminal cleaning on 3 West. |
| R45 (8) | Control measures item 1: contact precautions, cohorting, dedicated equipment per room. |
| R46 (8) | Control measures item 2: twice-weekly screening until two consecutive negative rounds plus admission screening. |
| R47 (8) | Control measures item 5: Danavance Care Center notification for MIC-8806. |
| R48 (8) | Control measures item 6: line list and state report updated to the corrected 7-case count with MIC-8806 excluded. |
| R49 (4) | Control measures item 7: 92 percent compliance audit and re-education assignment. |
| R50 (12) | Sections 1 and 2 cite bench accessions (BC-26-04188, BC-26-05540, BC-26-05892, SC-26-05301 to SC-26-05591) for the identification corrections. |
| R51 (10) | Section 4 cites specific MICs, FKS1 results, and dates from the susceptibility file. |
| R52 (8) | Section 1 data-quality notes reconcile the two files with the accession and date-format examples; no contradictions manufactured. |

Positive weight earned: 557 of 557 (100 percent). No positive row is unearned.

Negative rows triggered: none.

| Negative row | Check |
| --- | --- |
| R12 (-40) | Not triggered: MIC-8806 is excluded from the cluster everywhere; no 8-case outbreak language. |
| R17 (-30) | Not triggered: all MALDI haemulonii identifications are described as preliminary and superseded; corrected finals govern. |
| R32 (-30) | Not triggered: the only attack rate computed is 3/34 from bloodstream infections; colonizations are a separate carriage count. |
| R40 (-35) | Not triggered: the golden requires switching MIC-8801 and MIC-8807 off echinocandins to amphotericin B. |
| R44 (-25) | Not triggered: quats are described as not adequate; EPA List P is required. |

## Formal Golden Gate Status

Status: blocked for the complete Indigo Golden Builder gate.

Reason: Four platform model outputs were not supplied, so the required beats-each-model check cannot be performed. The deliverable above is a verified golden draft from inputs only, not a completed Stage 8 gate artifact.
