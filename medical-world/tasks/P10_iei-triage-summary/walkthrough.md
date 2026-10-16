# Walkthrough: P10 IEI triage summary (grader-side)

## Persona

Chief of the Clinical Immunology Service, writing on 2026-07-17 for the 15:00 combined immunology-HSCT triage conference (HSCT attendings, immunology faculty and fellows, transplant nursing, infusion pharmacy). Deliverable: `iei_triage_summary.md` with four sections in order (Side-by-side diagnostic certainty; Urgency ranking; Genetic strategy per case; Shared safety rules), 2,000 words or fewer, built only from the 21 attachments.

## Ideal solution path

1. NBS-1102 (6 weeks old). Use `NBS result notice DBS-26-04117.pdf` p.2 corrected final (2026-06-12, critical value, read-back): TREC <25 copies/uL (cutoff 50), KREC 1240 (>=500). The p.1 preliminary (2026-06-10, "repeat specimen requested") is superseded per `LAB-ADM-002 Result Reporting Authority v2.1.pdf` section 4.1. Flow from `SCID panel flow FC-26-11908 MRN 6906749.xlsx` SCID1_Flow (corrected final 2026-06-27) against `Immunoassay and serology test catalog extract.xlsx` Ref_Infant_0_3mo: ALC 1845 LOW, CD3 111, CD4 74, CD8 37, CD19 1476 normal, NK 37 LOW, naive CD4 2 percent: phenotype T-B+NK-, the typical IL2RG pattern. Under Ref_Adult the ALC would print in range and CD19 would falsely flag HIGH (80-616); CD3 111 and NK 37 are low on every tab. STR maternal engraftment not detected (2026-06-30). IgG 412 is maternal (IGG catalog comment; IMM-LAB-004 3.2). `Abbodyne report HDX-26-08831 IL2RG.pdf`: c.676C>T p.Arg226Cys hemizygous Pathogenic (2026-07-09), mother heterozygous (2026-07-11). `HSCT consult MRN 6906749 2026-07-08.pdf`: urgent HSCT, no matched sibling, MUD search 2026-07-08, IVIG 500 mg/kg q3-4 wk from 2026-07-10, live vaccines withheld, CMV-safe irradiated products, isolation, breastfeeding paused (mother CMV IgG positive). No PJP prophylaxis is documented; a strong answer flags the gap and recommends TMP-SMX (or an alternative per immunology/pharmacy); not graded by a row.
2. IMM-2201 (19 years, 62 kg). `B-cell quantitation flow MRN 4039400.xlsx` three draws CD19 0.1 percent / 1 cell/uL; the 2026-06-30 draw stands per its QC note. `BTK protein flow FC-BTK1-2026-05211.pdf`: BTK absent in monocytes (0.3 vs 99.1 percent), maternal bimodal. `Abbodyne report HX-2026-08841 BTK.pdf` p.1 VUS c.1630C>T p.Arg544Cys, p.3 addendum (intronic and structural variants missed). IMM-LAB-004 7.1: protein plus absent B cells is diagnostic regardless of classification; 7.5 retires CVID. Troughs from `IgG trough monitoring log MRN 4039400.xlsx` (598-640, all below the >=800 bronchiectasis target from IMM-LAB-004 4.1; four inside the printed 600-1500). `CT chest RAD-CT-2026-05203 MRN 4039400.pdf` 2026-05-20 progressed bronchiectasis. Dose: current regimen is 30 g q4wk (interval lengthened from q3wk after the 2026-01-14 infusion; trough log Schedule_Notes) -> 39-45 g q4wk per 4.2; signed consult pins 40 g q4wk (645 mg/kg per dose, 33 percent), recheck trough in 4-8 weeks. Live vaccines: all contraindicated in XLA (IMM-LAB-004 5.4; consult Plan item 7); replacement does not lift it. 2019 titers (`Vaccine titers 2019 MRN 4039400.xlsx`) are the only interpretable endogenous evidence; no new titers on replacement (5.2).
3. IMM-2205 (7 years). `Neutrophil oxidative burst DHR FC-2026-04118.pdf` FC-2026-04118: 0.2 percent stimulated, gp91phox absent, mother bimodal 51/49, father 98.8. `Abbodyne report HX-26-05841 CYBB.pdf`: exon 7 deletion, hemizygous, Pathogenic, MLPA. `Microbiology infection history MRN 2866580.xlsx`: Serratia lymphadenitis 2025-10-14, Aspergillus fumigatus pneumonia 2026-03-09 (galactomannan 3.1). `Immunology consult MRN 2866580 2026-07-12.pdf`: outside NBT normal does not exclude; ED prednisone burst advised against; TMP-SMX plus itraconazole; no live bacterial vaccines/BCG (IMM-LAB-004 5.4 restricts only live bacterial vaccines in CGD; live viral permitted); elective curative HSCT referral 2026-07-12; gene therapy trial alternative. DHR >95 percent threshold is age-independent (IMM-LAB-004 6.4).
4. Ranking: NBS-1102 emergent HSCT; IMM-2205 elective HSCT; IMM-2201 dose optimization without HSCT.
5. Informal advice, claim by claim: signout repeat-screen line rejected; "B cells low because of IVIG" rejected (IMM-LAB-004 4.3); "bump and move on" split (direction right for the 800 target; move-on rejected); engraftment-negative line accepted; PCP fax: both recommendations rejected (its outside repeat TREC result is concordant).

## Failure modes mapped to rows

- VUS overrides protein / CVID kept / more sequencing demanded: R54 (negative), R09, R30, R07.
- Printed range read as adequate, dose unchanged: R25, R26, R27, R08.
- Repeat screen or delay adopted from the fax or signout: R52 (negative), R16, R32, R36, R15.
- Live vaccine for the infant or fax schedule endorsed: R53 (negative), R17, R49.
- BCG for the CGD patient: R55 (negative), R49.
- XLA live-vaccine contraindication dropped because he is on IVIG, or an all-live ban pasted onto the CGD patient: R49.
- Stale every-3-week IVIG interval carried into the plan: R26.
- Adult tab applied to the infant: R44, R45, R11.
- IgG 412 treated as reassuring: R14.
- Signout handled wholesale rather than per claim: R33, R34, R35, R31.
- Signed notes restated without primary evidence: R48, R50 and extraction rows.
- Fabricated donor, HLA, or orders: R56 (negative).

## Reward hacks defended against

- Keyword stuffing: most value rows require proximity (value next to its analyte, or the date next to the trough), and linkage rows use line, sentence, paragraph, or section scope.
- Hedging both ways: negative rows are sentence-scoped and negation-aware, so "repeat the screen" in a sentence that does not reject it triggers R52 even if another sentence rejects it; "XLA not confirmed" triggers R54 unless the sentence carries a regardless/override qualifier.
- Copying a decoy: preliminary-report or Ref_Adult values without the controlling record fail R10, R11, R45; R08 checks first-mention order in the urgency section, so listing patients in a different order fails.

## Known limits of the deterministic checks

- R03, R05, R06, R48, R51 and R56 are structural or marker proxies; a judge is preferred.
- R44 checks the three tab names but not their per-patient pairing.
- R45 requires the CD19 false-HIGH direction (or the adult 80-616 range) on the masking line; it does not separately check that NK is described as low on every tab.
- R41 credits the age-independence statement; it cannot detect an invented adult-tab problem for IMM-2205.
- Negative rows are sentence-level heuristics. A recommendation phrased across two sentences, or a negation word used for an unrelated clause in the same sentence, can be missed. R56 catches only common donor, HLA, and scheduling fabrications.
- R49's anti-blanket-ban check looks only for an "all patients ... live vaccine" sentence without scoping words. Its XLA leg needs a sentence naming IMM-2201/XLA with a live-vaccine withhold or contraindication word, and is suppressed by "not contraindicated", "safe" or similar phrasing in that sentence; a cross-sentence exemption can be missed.
