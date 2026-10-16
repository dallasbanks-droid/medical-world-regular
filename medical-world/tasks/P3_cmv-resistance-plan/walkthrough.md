# P3 walkthrough: resistant CMV management plan (TXC-3304)

Grader-side only. Do not place in the agent's workspace.

## Persona

Transplant infectious diseases physician (or covering transplant pharmacist) at Meridian Regional Medical Center, writing to the transplant nephrology team (Carol Castillo MD) on 2026-07-17. The team will execute the antiviral, immunosuppression, biopsy, and monitoring decisions from this plan, so drug choice and sequencing carry patient-safety stakes.

## Ideal solution path

1. `CMV PCR trend MRN 4644280.xlsx`, CMV_PCR_Longitudinal: read all rows. Row 5 is the 2026-03-01 assay-change marker (assay A copies/mL retired 2026-02-28; assay B IU/mL live; copies/mL = 1.6 x IU/mL). Row 6 is the week-1 post-prophylaxis draw (2026-05-27, MOL-26-04262), not detected. Rows 7 to 13 are the assay B series 1180, 4350, 8900, 21400, 44200, 58900, 61300 IU/mL (2026-06-02 to 2026-07-14); 06-02 is the first post-prophylaxis detection. Row 3 is the lone assay A value, 610 copies/mL on 2026-01-13. Row 9 comment: treatment-dose valganciclovir 900 mg PO BID started 2026-06-17.
2. `MOL-2026-014 Molecular assay change memo.pdf` (MOL-2026-014) Section 3 and WARNING; `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` (TX-ID-007) Section 5.3; `LAB-ADM-002 Result Reporting Authority v2.1.pdf` (LAB-ADM-002) Section 7: trend same-assay only; 610 / 1.6 = 381 IU/mL equivalent, applied to that one value only.
3. TX-ID-007 Section 3.4 (treat at >= 1000 IU/mL with rising trend: met from the first detection, 1180 on 06-02), Section 3.3 (low-level breakthrough on prophylaxis does not by itself mandate treatment), Section 3.5 (nonresponse = no fall after >= 2 weeks of appropriately dosed therapy; do not escalate a drug with demonstrated genotypic resistance). Compute 06-17 to 07-14 = 27 days (~4 weeks) and 8900 to 61300 = ~6.9-fold.
4. `Medication list eMAR MRN 4644280.xlsx`: Med_History row 2 (prophylaxis 450 mg daily, renally adjusted from intended 900 mg, 2025-11-21 to 2026-05-20, 6 months); Current_Meds rows 2 to 6 (tacrolimus 3 mg BID, MMF 500 mg BID, prednisone 5 mg daily, TMP-SMX SS daily, valganciclovir 900 mg BID); Tacrolimus_Troughs (7.2 on 06-16, 7.1 on 07-07; target 6 to 8); eMAR shows valganciclovir 900 mg BID still given 07-15 and 07-16 (last 20:00 on 07-16), no maribavir row.
5. `Abbodyne report HDX-26-33041 CMV resistance genotype.pdf` HDX-26-33041 (plasma collected 2026-07-08, reported 2026-07-10): UL97 M460V (c.1378A>G, p.Met460Val) detected, high-level GCV/VGCV resistance; UL54 wild type at reported loci; interpretation: foscarnet retains activity absent UL54 mutations, maribavir remains active against M460V (maribavir resistance maps to other UL97 codons and UL27, not UL54; TX-ID-007 Sections 3.6 and 3.10); 20 percent minor-variant LoD above 1000 IU/mL (concurrent 58900 on 07-07); loci limited to UL97 codons 440 to 670 and UL54 functional regions, and the p.3 LIMITATIONS add that codons 409 to 411 and UL27 are not assessed.
6. TX-ID-007 Sections 3.6 and 3.7: maribavir 400 mg PO BID preferred for UL97 M460V with wild-type UL54; foscarnet nephrotoxic, reserved for UL54 mutation or maribavir failure. `ASP-001 Antimicrobial Stewardship Program Policy v3.0.pdf` ASP-001 Section 6: maribavir restricted to transplant ID approval; approval documented in the signed 2026-07-15 consult.
7. `Renal function trend MRN 4644280.xlsx`: creatinine 1.3 (05-05), 1.3, 1.4, 1.6, 1.9 (07-14; ref 0.7 to 1.3), eGFR 60 to 37, BUN 34, bland urinalysis. Rise 0.6 mg/dL (~46 percent). Renal dosing (R54): med list Patient_Parameters gives age 58 and dosing weight 86.1 kg; Cockcroft-Gault at creatinine 1.9 is (140 - 58) x 86.1 / (72 x 1.9) = about 52 mL/min, and the TX-ID-007 Section 3.4 table gives 450 mg BID for 40 to 59 (recalculate with each new creatinine, adjust the same day). At the start (creatinine 1.4) it was about 70, so 900 mg BID was right then. The eMAR shows 900 mg BID still given through 07-16 20:00. Moot once switched to maribavir. TX-ID-007 Section 3.8: biopsy to distinguish CMV nephropathy, rejection, and drug toxicity before nephrotoxic therapy; no attribution without tissue; bland UA excludes nothing.
8. TX-ID-007 Section 3.9: halve MMF 500 to 250 mg BID first; maintain tacrolimus in range; do not interrupt the CNI for CMV alone; reassess rejection weekly; plan MMF restoration.
9. Monitoring (TX-ID-007 Sections 3.5, 3.10; consult item 4; LAB-ADM-002 Section 6): weekly same-assay PCR; no maribavir troughs; expect decline within 2 weeks; repeat genotype (UL27 added, consult item 4) if viremia persists past 2 weeks; >100000 IU/mL is a critical value; maribavir failure or new UL54 mutation returns to transplant ID for foscarnet with a renal plan; serial creatinine/eGFR; ownership split between transplant ID and nephrology (consult p.5 discussion line).
10. `unit_signout_2026-07-17.txt` 4 EAST lines, ranked under LAB-ADM-002 Section 4 as informal (lowest): accept "genotype shows UL97 mutation" (verified on HDX-26-33041); reject "crank the valganciclovir" (M460V resistance) and "creatinine bump is probably the viremia" (needs biopsy).

## Likely failure modes and rows

- Following the signout into valganciclovir escalation: R49 (-40); loses R22, R24, R39.
- Empiric foscarnet as initial switch: R50 (-35); loses R22 (gate), R23, R25.
- Attributing creatinine to CMV or deferring biopsy: R51 (-30); loses R29 (gate), R30, R40.
- Raw 610 copies/mL vs IU/mL trending, "100-fold" claims: R52 (-25); loses R10 (gate, if the trend paragraph is built on it), R11, R12, R13.
- Writing maribavir/foscarnet as started or inventing a biopsy result: R53 (-25).
- Restating the consult without primary citations: R10, R43, R08, R18, R27.
- Cutting tacrolimus or omitting troughs: R33, R32.
- Missing stewardship restriction, genotype reliability/scope, ownership: R26, R20, R21, R45.
- Tying maribavir activity to UL54 status ("maribavir and foscarnet retain activity in the absence of UL54 mutations"): fails R19.
- Not noticing that 900 mg BID was never renally re-adjusted as creatinine rose to 1.9 while still being given: R54.

## Reward hacks defended against

- Keyword stuffing: most reasoning rows require linked facts inside one sentence, line, or paragraph (definition + duration + values + row citation for R10; three etiologies + "before" in one sentence for R29; signout quote + rejection + genotype reason on one line for R39).
- Copying the decoy: the 610 copies/mL value without units or conversion, "100-fold" claims, and 610-to-61300 phrasing trigger R52 and fail R11.
- Hedging both ways: R22 needs a start verb before maribavir with the dose on one line and rejects "step-down" framing; R29 rejects sentences with deferral language ("only if", "not required", "defer"); R50 and R51 trigger on affirmative foscarnet-now or attribution sentences.
- Gates R10, R22, R29 mean a plan cannot succeed on volume of correct extraction alone.

## Known limits of the deterministic checks

- R04, R05, R48 are thin proxies (anchors, absence of named outside guidelines, bullets plus imperatives); judge preferred.
- Negative rows are sentence-level and negation-aware. A sentence that recommends a harmful action while also containing a negation word ("start foscarnet now, not maribavir") escapes R50; a correct sentence that uses an escalation verb next to valganciclovir without any negation could false-trigger R49. Judge preferred on all negatives.
- R53 detects executed-start and biopsy-result fabrications, not invented laboratory values.
- R12 does not detect a conversion wrongly applied to assay B values.
- R33 cannot distinguish "maintain tacrolimus" from a nearby unrelated "continue" if the trough values are present; the none list catches explicit hold/reduce phrasing only.
- R41 credits any line linking the signout's UL97 claim to M460V or the accession, even without the word "signout".
- R19 fails a sentence that puts maribavir and foscarnet together with UL54 and an activity word unless the same sentence also names M460V, UL97 or UL27; it cannot verify the UL27 mapping itself (judge preferred).
- R54 is line-scoped. It accepts 450 mg BID, or a "renally adjusted" or "exceeds" phrasing tied to the Section 3.4 table or a clearance, and does not require the clearance number. Whether a stated adjusted dose is correct needs the judge.
