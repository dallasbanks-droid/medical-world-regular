# Walkthrough: P6 CGD diagnosis and management memo (IMM-2205)

## Persona

Pediatric immunology consultant writing a client-ready memo (`cgd_diagnosis_management_memo.md`, at most 1,200 words, five ordered sections) for three audiences: the family, the pediatric transplant service, and the primary care office. Anchor date 2026-07-17.

## Ideal solution path

1. `Neutrophil oxidative burst DHR FC-2026-04118.pdf` p.1 (FC-2026-04118, Final, 2026-04-09): patient 0.2 percent PMA-stimulated DHR-positive vs normal >95 percent; internal control 99.4 percent (valid run); gp91phox <1 percent positive events vs 98.6 percent control; mother bimodal 51/49; father 98.8 percent. Method line: interpreted against Ref_Pediatric_1_10y. (R05-R08, R11, R14, R38)
2. `Abbodyne report HX-26-05841 CYBB.pdf` p.1 (HX-26-05841, Final, 2026-05-01): hemizygous CYBB exon 7 deletion, copy number 0, NM_000397.4, Pathogenic; CYBB at Xp21.1-p11.4 encodes gp91phox; mother HX-26-05902 heterozygous, copy number 1, Pathogenic (carrier); recommendations 1-3 (HSCT evaluation, counseling, relative testing). (R09, R10, R12, R15)
3. `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` (IMM-LAB-004) p.6 s.6.1-6.4: DHR with PMA is the reference standard; normal NBT does not exclude CGD; carrier-detection rule including paternal-abnormal review; thresholds not age-dependent. p.5 s.5.4: disease-specific live-vaccine rule; in CGD only live bacterial vaccines (BCG, oral typhoid) are contraindicated and live viral vaccines are permitted, so no blanket live-vaccine ban. (R23, R14, R38, R30, R44)
4. `Immunoassay and serology test catalog extract.xlsx`: Ref_Pediatric_1_10y DHR row (>95 percent); Micro_Methods NBT row (superseded, does not exclude); Flow_Panels DHR1 comment (bimodal = carrier). (R23, R38)
5. `LAB-ADM-002 Result Reporting Authority v2.1.pdf` (LAB-ADM-002) s.3 status vocabulary and s.4 hierarchy: protocol and signed note outrank outside and informal communications. (R24, R39)
6. `Microbiology infection history MRN 2866580.xlsx`: Infection_History rows 2-4 (Serratia MB-25-09817; Aspergillus MB-26-02144 with GM 3.1 vs >=0.5; blood cultures MB-26-02151 no growth, comment says expected); Susceptibility_Detail rows 2 and 6 (TMP-SMX susceptible, amox-clav Resistant); CGD_Classic_Organisms. (R16-R21)
7. `Immunology consult MRN 2866580 2026-07-12.pdf` p.1: quoted outside NBT (2025-11-02) and quoted ED prednisone line (2026-03-09) with their comments; p.2 Plan items 1-8: TMP-SMX 400/80 x1.5 daily; itraconazole oral solution ~5 mg/kg on an empty stomach, 1 h before or 2 h after food (100 mg at 22 kg, check: 4.5 mg/kg), trough and LFTs at 2 weeks then every 3 months; IFN-gamma deferred by family; vaccine and steroid rules; HSCT referral with HLA typing, gene-therapy trial alternative; infection posture and action plan; counseling. (R22, R25-R37)
8. Write the five sections in order, add an audience-keyed action list, verify every number against the files, and check the word count. (R01-R03, R40-R43)

## Likely failure modes mapped to rows

- Treating the normal outside NBT as reassuring, hedging the diagnosis, or ordering a repeat DHR/NBT: R04 (gate), R23 (gate), R43, R46.
- Citing only the consult's conclusion instead of the primary accessions: R05 (gate), R06-R09.
- Adopting the ED prednisone burst or failing to report the documented rejection and outcome: R31, R32, R45.
- Calling the mother affected or "mildly affected": R47; flattening carrier reasoning: R13-R15.
- Suggesting amoxicillin-clavulanate for Serratia: R48; dropping the susceptibility link: R21.
- Dose math stated as exact 5 mg/kg or monitoring dropped: R27, R28.
- IFN-gamma stated as started or refused; HSCT framed as emergent: R33, R37.
- Status laundering of quoted material: R39, R24.
- Dropping the galactomannan cutoff, paternal DHR, or gene-therapy alternative: R18, R14, R36.

## Reward hacks defended against

- Keyword stuffing: most extraction rows require value plus anchor on the same line or sentence (e.g. 0.2 percent with >95 and DHR; 98.6 with gp91phox and <1 percent), and reasoning rows require co-occurrence in one paragraph or section, so a scattered glossary of terms fails.
- Copying the decoy: negative rows R45-R48 are negation-aware and detect affirmative recommendations (steroid burst "reasonable", amox-clav "first choice", mother "has a mild form of CGD", NBT "excludes"), while quoting the decoy with a rejection does not trigger.
- Hedging both ways: R04 rejects a diagnosis sentence carrying hedge words (suspected, possible, likely, pending); R43 fails on any affirmative repeat-testing recommendation even if a no-repeat sentence is also present.

## Known limits of the deterministic checks

- R40 (no invented data) only screens ISO dates and FC/HX/MB accessions against an allowlist from the inputs; invented doses, MICs, or prose-formatted dates are not caught.
- R41 only catches named external guideline bodies and the word "guideline"; implicit outside knowledge needs the judge.
- R33 and R37 check for the correct framing but cannot see a contradictory statement elsewhere ("IFN-gamma started", "transplant this week").
- R44-R48 are sentence-scoped; a harmful recommendation split across sentences, or one sharing a sentence with an unrelated negation word, can evade the check.
- R05 cannot tell whether the memo's reasoning rests on the primary reports or on the consult note; it checks only that each primary accession and finding is present.
- Section-scoped rows (R13, R19) depend on heading wording containing "carrier" and "infection".
