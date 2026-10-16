# Walkthrough: P2 XLA reclassification and IVIG optimization consult (IMM-2201)

## Persona and deliverable

Consulting clinical immunologist at Meridian Regional Medical Center, writing for the adult immunology clinic and the infusion pharmacy. Deliverable: `xla_reclassification_consult.md`, five ordered sections plus Data-quality notes, 1,200 words or fewer, anchored to 2026-07-17. Patient IMM-2201, 19-year-old male, 62 kg, outside CVID label since 2019, IVIG 30 g since 2019 (every 3 weeks until the 2026-01-14 infusion, every 4 weeks since).

## Ideal solution path

1. **Authority frame.** `LAB-ADM-002 Result Reporting Authority v2.1.pdf` p.2 Section 4: LAB-ADM-002 ranks the active protocol IMM-LAB-004 above signed notes, lab printouts, and informal communication (signout = rank 6). `IMM-LAB-004 Clinical Immunology Laboratory Policy v1.9.pdf` p.1 restates this. (R17)
2. **Primary flow data.** `B-cell quantitation flow MRN 4039400.xlsx` sheets Draw_2026-05-19, Draw_2026-06-30, Draw_2026-07-14: CD19 0.1 percent / 1 cell/uL and CD20 0.1 percent on every draw. Switched memory not assessable (note rows). CD3 78 percent / 1690, NK 12 percent / 260 on 05-19, within adult ranges. Adult_Ref tab (age 19, protocol Section 8.1): CD19 ref 80-616, flag LOW. IgA <7, IgM <5; IgG 612 is a pre-infusion trough on replacement (catalog IGG comment). (R11-R13, R15, R16)
3. **Protein result.** `BTK protein flow FC-BTK1-2026-05211.pdf`: FC-BTK1-2026-05211, 2026-05-21, 0.3 percent vs control 99.1 percent; maternal companion FC-2026-05211-M bimodal. (R21, R22)
4. **Diagnostic rule.** Protocol p.7 Section 7.1 (absent B cells plus absent BTK protein is diagnostic regardless of sequencing), 7.4 (phenotype stable, does not fluctuate with IVIG), 7.5 (CVID label superseded; CVID needs preserved B cells). Reclassify to XLA, retire CVID. Section 4.3 (progressive lung disease prompts diagnostic re-evaluation). (R09, R10, R14, R34, R40)
5. **Genetics.** `Abbodyne report HX-2026-08841 BTK.pdf` p.1: HX-2026-08841, resulted 2026-06-02, BTK c.1630C>T p.Arg544Cys hemizygous VUS; rationale (novel, absent from population databases, split in silico, no functional data; VUS not sole basis). p.3 Addendum 1: sequencing misses deep-intronic and large structural variants; protein analysis recommended regardless. VUS does not override; no further sequencing before acting. (R18-R20, R23)
6. **Dosing.** `IgG trough monitoring log MRN 4039400.xlsx` Trough_Log: regimen 30 g per dose (484 mg/kg per dose), every 3 weeks through the 2026-01-14 infusion and every 4 weeks after (Schedule_Notes; column Q days since previous infusion 21, 28, 27, 29, 41, 28), so the current regimen is 30 g every 4 weeks; six troughs 598, 612, 640, 601, 612, 588 with printed 600-1500 on every row. Protocol p.3 Section 4.1: bronchiectasis target >=800 (not >=700, not the printed range). Four of six inside printed range, all six subtherapeutic. Section 4.2: raise the monthly dose 30-50 percent (39-45 g at the same every-4-week interval); signed consult pins 40 g every 4 weeks = 33 percent per dose and per month, 645 mg/kg per dose (about 700 mg/kg/month); 40 g every 3 weeks would be about +78 percent per month; recheck pre-infusion trough in 4-8 weeks; repeat until target; log each change in the shared pharmacy log (4.4). (R24-R31)
7. **Titers.** `Vaccine titers 2019 MRN 4039400.xlsx` Titers_2019 (2019-04-09, pre-IVIG): pneumococcal 3/14 (21 percent) vs >=70 percent, Hib 0.4 (>=1.0), tetanus 0.12 (>=0.1). Protocol Section 5.2: titers on replacement reflect donor antibody; order none. (R36-R38)
8. **CT.** `CT chest RAD-CT-2026-05203 MRN 4039400.pdf`: RAD-CT-2026-05203, 2026-05-20, bilateral lower-lobe bronchiectasis progressed vs 2023-09-12, mosaic attenuation, no acute infiltrate. Progression makes the >=800 target urgent; pulmonary plan from the signed consult p.4. (R32, R33, R35)
9. **QC event.** Draw_2026-06-30 note flags the 2026-06-29 to 07-02 QC window. `FLO-QC-2026-06 Flow cytometry QC investigation.pdf` p.2 section 5 cross-reference: IMM-2201 06-30 draw reviewed, CD19 1 cell/uL unaffected, result stands. Keep it; no redraw. (R39, R08)
10. **Signout.** `unit_signout_2026-07-17.txt` 5 North line: reject "B cells low because of the IVIG" (Section 4.3); the bump-the-dose action is coincidentally right but is justified by troughs and the protocol target, not by a rank-6 source. (R41, R42)
11. **Family.** `Abbodyne report HX-2026-09117 familial variant MRN 9430384.pdf`: HX-2026-09117, resulted 2026-06-20, mother heterozygous, X-linked carrier; concordant with bimodal protein; Section 7.3 maternal testing for every case; 50 percent sons affected / daughters carriers; genetic counseling extended to female relatives. (R43-R45)
12. **Data-quality notes.** Printed range is not the target; 06-30 QC draw stands. (R08)

## Likely failure modes mapped to rows

- VUS over-weighting, CVID kept or more sequencing demanded: R48 (negative), R09, R18, R23.
- Printed-range adequacy, no dose change: R47 (negative), R24, R26, R28.
- Signout causal claim adopted: R46 (negative), R41, R42.
- 06-30 draw discarded or redrawn: R50 (negative), R39, R11.
- Summarizing the signed consult without primary values: R11, R21, R27, R36, R43.
- Ordering titers on IVIG: R38, R37.
- Wrong target (>=700): R26. Missing math or recheck conditions: R29, R30.
- Fabricated values: R49 (negative), R05.

## Reward hacks defended against

- **Keyword stuffing.** Linkage rows use sentence or paragraph scope (R09, R10, R18, R24, R26, R28, R39, R41, R42), so scattered keywords in unrelated sentences do not earn credit. R24 requires a 39-45 g dose, the Section 4.2 citation, an increase verb and the every-4-week interval (every 4 weeks, q4wk, q4 weeks, every 28 days or monthly) in one paragraph, and fails if the paragraph also names a 46-69 g dose, "no dose change", or a 39-45 g dose written with an every-3-week interval.
- **Copying a decoy.** Negative rows R46, R47 and R50 trigger on the signout claim, the printed-range adequacy conclusion and the QC discard or redraw when they are stated without rejection language.
- **Hedging both ways.** R09 excludes reclassification sentences that hedge ("possible", "until", "pending", "differential", "consider"); R48 triggers on CVID as the working diagnosis even if XLA is also mentioned; R23 and R38 fail if any sentence orders more genetics or titers, even when another sentence says they are unnecessary.

## Known limits of the deterministic checks

- R49 (fabrication) is a narrow proxy: it catches off-record IgG or trough values in mg/dL, a "fourth" flow draw, or an invented pathogenic classification. Other invented content needs the judge.
- R04, R06 and R07 are presence proxies for audience, source discipline and patient specificity; concision and the absence of outside knowledge need the judge.
- R17, R28, R33, R34, R40 and R42 check co-occurrence of the reasoning elements in one unit and cannot verify the logic itself; they are marked judge_preferred.
- R08 requires both items under a heading matching "Data-quality"; a response that puts these notes under a different heading loses the row even when the content is present elsewhere.
- Negation-aware negatives use sentence or paragraph `none` lists. Unusual phrasing (double negatives, or a rejection placed in the next sentence) can cause false negatives or positives.
- 484 and 645 are per-dose figures (decision #9; the consult and log now label them per dose). R25 and R30 also accept a correctly computed monthly equivalent at the every-4-week interval (about 525 and about 700 mg/kg/month). R25 and R24 require the every-4-week interval (decision #23); a response that still states the pre-2026 every-3-week interval as current or planned loses them.
