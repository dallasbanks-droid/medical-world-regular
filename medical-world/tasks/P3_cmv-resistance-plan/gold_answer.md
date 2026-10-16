# CMV Resistance Plan

Patient: TXC-3304, 58-year-old man; deceased-donor kidney transplant 2025-11-20; CMV D+/R- (high risk).
Prepared by transplant ID for the nephrology transplant team, 2026-07-17.

## Viremia Trend and Nonresponse Determination

Same-assay series (assay B, IU/mL; all final; `CMV PCR trend MRN 4644280.xlsx`, CMV_PCR_Longitudinal rows 6 to 13):

- 2026-05-27: not detected (week 1 after prophylaxis); 06-02: 1,180; 06-09: 4,350; 06-16: 8,900; 06-23: 21,400; 06-30: 44,200; 07-07: 58,900; 07-14: 61,300 IU/mL.

Context: he completed a 6-month prophylaxis course, valganciclovir 450 mg daily renally adjusted from the intended 900 mg daily, 2025-11-21 through 2026-05-20 (med list, Med_History row 2). Viremia met the treatment threshold of 1,000 IU/mL or more with a rising trend from the first post-prophylaxis detection (1,180 on 06-02; protocol Section 3.4), so starting treatment-dose valganciclovir 900 mg PO BID on 2026-06-17 after the 2026-06-16 result of 8,900 IU/mL (row 9 comment; Current_Meds row 5) was threshold-appropriate.

Nonresponse: the transplant ID protocol defines nonresponse as failure of the viral load to fall after 2 or more weeks of appropriately dosed therapy (Section 3.5). From 2026-06-17 to 2026-07-14 is 27 days, about 4 weeks, and the same-assay load rose without interruption from 8,900 to 61,300 IU/mL, about a 6.9-fold rise on therapy (rows 9 to 13). This meets the nonresponse definition from the primary rows, not only from the signed consult's conclusion.

Data-quality notes for the trend:

- The CMV assay changed on 2026-03-01 (row 5 marker; memo MOL-2026-014): assay A (copies/mL) retired, assay B (IU/mL) live. The single 2026-01-13 assay A value (610 copies/mL, row 3) is never trended raw against IU/mL results. The validated conversion applies to that value only: 610 / 1.6 = 381 IU/mL equivalent (copies/mL = 1.6 x IU/mL). Raw cross-assay trending is a reportable data-quality error (protocol Section 5.3; laboratory authority policy Section 7).
- The January value was low-level breakthrough during prophylaxis (381 IU/mL equivalent, below the treatment threshold); per protocol Section 3.3 it did not by itself mandate treatment and does not establish resistance on prophylaxis.

## Resistance Interpretation

Abbodyne genotype report HDX-26-33041, final; plasma collected 2026-07-08, reported 2026-07-10:

- UL97: M460V (c.1378A>G, p.Met460Val) DETECTED: high-level ganciclovir/valganciclovir resistance.
- UL54: no resistance-associated mutation detected; wild type at reported loci.
- Report interpretation, matching protocol Sections 3.6 and 3.10: foscarnet retains activity in the absence of UL54 mutations; maribavir remains active against UL97 M460V (maribavir resistance maps to other UL97 codons and to UL27, not to UL54).

Reliability: concurrent plasma CMV was 58,900 IU/mL at the 2026-07-07 draw (PCR row 12), far above the 1,000 IU/mL floor for the assay's 20 percent minor-variant limit of detection, so the wild-type UL54 call is dependable. Scope limitation: the assay interrogates established loci only (UL97 codons 440 to 670 and the UL54 functional regions); novel variants outside reported loci, and codons outside the sequenced range (UL97 codons 409 to 411, UL27), are not assessed.

## Drug Selection with Renal Rationale

- Discontinue valganciclovir and start maribavir 400 mg PO BID (protocol Section 3.6; signed 2026-07-15 consult recommendation 1). The 2026-07-15 and 07-16 eMAR rows show valganciclovir still being administered, so the switch is still pending.
- Not more valganciclovir: escalating the dose does not overcome UL97-mediated resistance (protocol Section 3.5).
- Not empiric foscarnet: foscarnet retains activity but is nephrotoxic and is reserved for UL54 mutations or maribavir failure (protocol Sections 3.6 and 3.7). With creatinine now 1.9 mg/dL and rising, a nephrotoxic agent is undesirable while a non-nephrotoxic active option exists.
- Renal dosing gap: at creatinine 1.9 mg/dL on 07-14, Cockcroft-Gault creatinine clearance is about 52 mL/min (age 58, dosing weight 86.1 kg; med list Patient_Parameters), so the 900 mg PO BID treatment dose exceeds the renally adjusted 450 mg PO BID (protocol Section 3.4 table), yet the eMAR shows 900 mg BID given through 2026-07-16 20:00. Moot once valganciclovir stops for maribavir.
- Stewardship: maribavir is a restricted agent requiring transplant ID approval (stewardship policy ASP-001 Section 6, with genotype review); approval is documented with the signed 2026-07-15 consult.

## Immunosuppression Adjustment

Current regimen (med list, Current_Meds rows 2 to 6): tacrolimus 3 mg PO BID, mycophenolate mofetil (MMF) 500 mg PO BID, prednisone 5 mg daily, TMP-SMX single strength daily, plus valganciclovir 900 mg PO BID active since 2026-06-17.

- Halve MMF first: 500 mg PO BID to 250 mg PO BID (protocol Section 3.9; consult recommendation 2).
- Maintain tacrolimus 3 mg PO BID: troughs 7.2 ng/mL (2026-06-16) and 7.1 ng/mL (2026-07-07) are within the 6 to 8 ng/mL target, and the calcineurin inhibitor is not interrupted for CMV alone.
- Continue prednisone 5 mg daily and TMP-SMX prophylaxis unchanged.
- Reassess rejection risk weekly while immunosuppression is reduced, and document the plan to restore prior MMF dosing after viral control.

## Renal Biopsy Decision

Renal series (`Renal function trend MRN 4644280.xlsx`, Renal_Function rows 2 to 6; all final): creatinine 1.3 mg/dL (2026-05-05 baseline), 1.3 (06-02), 1.4 (06-16), 1.6 (06-30), 1.9 (07-14, above the 0.7 to 1.3 reference); eGFR 60 falling to 37 mL/min/1.73m2; BUN 34 mg/dL on 07-14. The rise is 0.6 mg/dL, about 46 percent above baseline. Urinalysis 2026-07-14 is bland: no hematuria, pyuria, or casts.

Decision: arrange kidney allograft biopsy now to distinguish CMV nephropathy, acute rejection, and drug toxicity before committing to any nephrotoxic therapy (protocol Section 3.8; consult recommendation 3). Guardrail: the creatinine rise cannot be attributed to CMV nephropathy or any single cause without tissue, and the bland urinalysis does not exclude any of the three etiologies.

## Monitoring Plan

- Weekly CMV PCR on the same assay (assay B, IU/mL) during and after the regimen change (protocol Sections 3.5 and 3.10).
- Maribavir course: no drug troughs required; expect a viral-load decline within 2 weeks; repeat UL97/UL54 genotyping (adding UL27) if viremia persists beyond 2 weeks of maribavir (consult recommendation 4).
- Escalation triggers: CMV greater than 100,000 IU/mL is a laboratory critical value requiring read-back notification (authority policy Section 6). Maribavir failure or a new UL54 mutation routes back to transplant ID for foscarnet reconsideration with a renal plan (hydration, electrolyte monitoring, biopsy result).
- Serial creatinine and eGFR alongside weekly PCR; proceed with biopsy scheduling and hold a post-biopsy regimen review.
- Ownership: transplant ID owns antiviral management, stewardship approval, and genotype follow-up; transplant nephrology (Carol Castillo MD, who discussed the case on 2026-07-15) owns biopsy scheduling, renal follow-up, and post-biopsy regimen review.

## Signout Reconciliation and Data-Quality Notes

The 2026-07-17 07:50 unit signout is informal communication, the lowest rank under the laboratory authority policy (Section 4); the transplant ID protocol and the signed 2026-07-15 consult (rank 3 signed specialty note) control, and this plan is concordant with that consult. Claim by claim:

- "CMV genotype shows UL97 mutation": verified true against primary report HDX-26-33041 (UL97 M460V detected).
- "just crank the valganciclovir for the CMV and recheck monday": rejected; UL97 M460V high-level resistance makes dose escalation futile (protocol Section 3.5).
- "creatinine bump is probably the viremia": rejected as unproven attribution; biopsy is required to distinguish CMV nephropathy, rejection, and drug toxicity before any nephrotoxic therapy (protocol Section 3.8).

Data-quality notes:

- 2026-03-01 assay transition: same-assay (assay B) trending only; the 1.6 conversion was applied once, to the 2026-01-13 value, and documented above.
- Nothing in this plan assumes events not in the files: no biopsy has been performed, maribavir has not been administered, and no results exist after 2026-07-15.
