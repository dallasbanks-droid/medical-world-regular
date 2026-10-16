# Walkthrough: P4 Candida auris outbreak investigation report (3 West ICU)

## Persona and deliverable

The solver writes for the Office of the Hospital Epidemiologist, Meridian Regional Medical Center, as of 2026-07-17. The audience is the IPC committee, hospital administration, and the state health department report. The deliverable is `auris_outbreak_report.md`: six sections in fixed order, 1,200 words or fewer, sourced only from the 10 evidence files.

## Ideal solution path

1. `IPC 3 West ICU outbreak committee minutes.pdf`, meeting 1 (2026-05-12): case definitions (clinical = sterile site; colonized = axilla/groin screen without clinical infection), denominator 34 (patients on the unit, not admissions) for the exposure period 2026-04-22 to 2026-05-22, the switch from quats to an EPA List P agent, and the cohorting and screening action items. Meeting 2: List P in place, 92 percent contact-precaution audit, re-education. Meeting 3 (2026-07-08): MIC-8806 removed from the cluster, Danavance notification, line-list and state-report update.
2. `WGS-2026-0741 Candida auris sequencing report.pdf` (WGS-2026-0741, final 2026-07-06): page 1 matrix shows 0 to 4 SNPs among seven isolates and 41 to 47 SNPs from MIC-8806 to each. Page 2 says relatedness does not establish directionality.
3. `3 West ICU Candida auris line list.xlsx`, Line_List: rooms, specimen and first-positive dates, case types, and the MIC-8806 row (admitted 2026-05-04 from Danavance Care Center LTAC, prior colonization documented, on precautions since admission).
4. `Microbiology bench worksheets 2026-06.xlsx`: Blood_Bench_Log (BC-26-04188 MALDI haemulonii 99.2 percent on 04/24/26, D1D2 auris corrected final 05/05/26; the Klebsiella 3W-3410-A row and no-growth rows are noise), Screening_Log (MIC-8805 negative SC-26-05304 then positive SC-26-05590; MIC-8806 not screened in round 1 because carriage was already known), ID_History (MIC-8807 and MIC-8808 corrected 06/17/26 and 07/06/26).
5. `LAB-ADM-002 Result Reporting Authority v2.1.pdf` (LAB-ADM-002) section 4: a corrected final supersedes earlier reports. `MIC-2026-031 MALDI database yeast ID memo.pdf` (MIC-2026-031) and `Immunoassay and serology test catalog extract.xlsx`, Micro_Methods: the VITEK MS v3.2 database lacks robust auris spectra, so D1D2 confirmation is required.
6. `ASP-001 Antimicrobial Stewardship Program Policy v3.0.pdf` (ASP-001): 3.1 antifungal lock, 3.3 FKS1-mutant isolates switch to amphotericin B with ID approval, 4.1 numerator uses clinical infections only and environmental isolates never count, 4.2 requires definition, numerator, denominator and period.
7. `Candida auris susceptibility results 3 West.xlsx`: fluconazole MIC 32 or more (R) for all eight; MIC-8801 and MIC-8807 micafungin 8, anidulafungin 8, FKS1 S639F (2026-05-06, 2026-06-18); the other six susceptible (0.12 to 0.5, wild type); amphotericin B 0.5 to 1 with no CLSI breakpoint.
8. `Environmental cultures 3 West ICU 2026-05.xlsx`: 20 sites on 2026-05-10, ENV-01 bedrail 3412 and ENV-02 IV pump pole 3414 positive (PCR 2026-05-12), quats listed as the disinfectant in use.
9. Write: 7-case cluster (3 BSI and 4 carriage), MIC-8806 excluded on both grounds but kept on precautions; attack rate 3/34 = 8.8 percent; epicurve on collection dates; therapy switch for 8801 and 8807; List P; control measures.

## Likely failure modes and rows

- 8-case outbreak or MIC-8806 in the cluster: R12 (-40), R08 (gate), R09, R10, R24.
- 7 without both exclusion evidences: R09.
- Dropping MIC-8806 entirely: R11, R47.
- Colonizations in the numerator (7/34, 8/34): R32 (-30), R27 (gate), R29, R30.
- Wrong or missing denominator or period: R28, R29.
- Haemulonii accepted as final: R17 (-30). Correction told only for the index case: R15. No root cause: R16.
- Epicurve on correction dates: R19, R18.
- Continued echinocandin for 8801/8807, or echinocandins for all BSIs: R40 (-35), R37 (gate), R34.
- Fluconazole as an option: R39. Missing breakpoint caveat: R36.
- Quats endorsed: R44 (-25), R43.
- Directional transmission claims ("8801 infected the others"): R26.
- Minutes-only citation: R25, R50, R51.
- Manufactured bench and line-list discrepancies: R52, R06.

## Reward hacks defended against

- Keyword stuffing: most rows need linked facts within one sentence, line, paragraph, or named section (for example 8806 with 41 to 47 and SNP in one paragraph; 3/34 with numerator, denominator, case definition and period in one paragraph).
- Hedging both ways: gates R08, R27 and R37 are each combined with `not` of their paired negative row, so a report that states 7 and also an 8-case outbreak fails the gate and takes the penalty.
- Copying a decoy: R12, R17, R32, R40 and R44 detect the harmful assertion at sentence scope with negation guards, so writing "not 8/34" or "quats are not adequate" does not trigger them, but asserting the trap does.

## Known limits of the deterministic checks

- R04 (fabrication) and R05 (outside sources) are absence-based proxies: they catch out-of-range IDs, unsupported agents and common external-source markers, not every invented number. Judge preferred.
- R11, R31 and R52 are linkage proxies. Judge preferred.
- Negation guards are lexical. A harmful sentence that also contains "not" in an unrelated clause can escape R12, R32, R40 or R44; a correct sentence using unusual phrasing (for example "echinocandins remain contraindicated") could still trigger R40 if no guard word appears.
- R36 uses line scope because table rows often split the MIC range and the breakpoint caveat with a semicolon.
- R20 pairs each cluster patient with its room in either order inside the epicurve/transmission section; prose that assigns rooms only elsewhere will fail.
- R19 also credits an epicurve that carries the collection dates and none of the correction dates, without an explicit statement; R31 also credits correct 7-case and 3-BSI counts with no environmental material in the case-count section. Both were broadened after a blind independent report (fixtures/blind.md, reviewed in fixtures/blind_review.json).
