# TXC-3304: Plan for Refractory, Resistant CMV Viremia

To: Transplant nephrology team (Carol Castillo MD)
From: Transplant infectious diseases, consultant on service
As of: 17 July 2026.

58-year-old male; deceased donor renal allograft November 20, 2025; CMV D+/R- (high risk).

## Viremia trend and nonresponse determination

Assay B, final (CMV PCR trend MRN 4644280.xlsx, rows 6-13):

| Collected | CMV (IU/mL) |
|---|---|
| May 27, 2026 | not detected (week 1 off prophylaxis) |
| Jun 2 | 1180 |
| Jun 9 | 4350 |
| Jun 16 | 8900 |
| Jun 23 | 21400 |
| Jun 30 | 44200 |
| Jul 7 | 58900 |
| Jul 14 | 61300 |

Prophylaxis (Med_History row 2): valganciclovir 450 mg once daily, renally adjusted (intended order 900 mg once daily), Nov 21, 2025 to May 20, 2026, a completed 6-month course.

Treatment start: the first detection after prophylaxis, 1180 on June 2, already satisfied the protocol Section 3.4 threshold (at least 1000 IU/mL and rising), so treatment was appropriate. Valganciclovir 900 mg orally twice daily began on 17 June 2026, the day after the 8900 IU/mL draw of 16 June (PCR row 9 comment; Current_Meds row 5).

Determination: the antiviral course is not working. Under TX-ID-007 Section 3.5, nonresponse means the viral load fails to fall after two or more weeks of appropriately dosed therapy. Treatment ran 27 days (June 17 to July 14), roughly four weeks, and across PCR rows 9-13 the same-assay load climbed every week, 8900 up to 61300 IU/mL, a rise of approximately 6.9-fold while on treatment.

Assay-change notes:

- On March 1, 2026 the lab switched assays (row 5 marker; memo MOL-2026-014). Validated relationship: copies/mL = 1.6 x IU/mL.
- The lone assay A result, 610 copies/mL on Jan 13, 2026 (row 3), is not plotted against the IU/mL values. Converted once, for reference only: 610 / 1.6 = 381 IU/mL equivalent. No assay B value is converted. Trending raw copies against IU is a reportable data-quality error (protocol Section 5.3; laboratory policy LAB-ADM-002 Section 7).
- That January value represents low-level breakthrough on prophylaxis, under the treatment threshold; under protocol Section 3.3 it did not by itself require treatment.

## Resistance interpretation

Report HDX-26-33041 (Abbodyne, final). Specimen plasma, collected July 8, 2026; reported July 10, 2026.

- UL97 gene: M460V (c.1378A>G; p.Met460Val) detected. This mutation confers high-level resistance to ganciclovir and valganciclovir.
- UL54 gene: wild type at the reported loci; no resistance-associated mutation detected.

Foscarnet keeps its activity because UL54 is intact. Maribavir also stays active against M460V: its resistance sites are other UL97 codons and UL27, not UL54 (report interpretation; protocol Sections 3.6, 3.10).

Reliability: the July 7 viral load was 58900 IU/mL (PCR row 12), well over the 1000 IU/mL needed for the assay's 20% minor-variant detection limit, so the wild-type UL54 call can be trusted. Limitation: only established loci are interrogated (UL97 codons 440-670 plus UL54 functional regions), and novel variants outside those loci (including UL97 codons 409-411 and UL27) are not assessed.

## Drug selection with renal rationale

Recommendation: stop valganciclovir; begin maribavir 400 mg by mouth twice daily (protocol Section 3.6; consult item 1). Not yet executed per the eMAR.

Why not a higher valganciclovir dose: UL97-mediated resistance is not overcome by dose escalation (protocol Section 3.5).

Why not foscarnet now: foscarnet is active but nephrotoxic, and the protocol holds it in reserve for a UL54 mutation or maribavir failure (Sections 3.6, 3.7). Serum creatinine has already climbed to 1.9 mg/dL, so a nephrotoxic drug is undesirable while a non-nephrotoxic active agent exists.

Dose note: valganciclovir 900 mg twice daily was never renally reduced. With creatinine 1.9 on July 14 (CrCl roughly 52 mL/min by Cockcroft-Gault at 86.1 kg) the adjusted treatment dose would be 450 mg twice daily, yet the eMAR records 900 mg doses through the 20:00 dose on July 16. Stopping valganciclovir for maribavir makes this moot.

Stewardship: under ASP-001 Section 6 maribavir is restricted and needs transplant ID approval with genotype review. That approval is documented in the signed consult of July 15, 2026.

## Immunosuppression adjustment

Current orders (Current_Meds rows 2-6): tacrolimus 3 mg PO twice daily; mycophenolate mofetil 500 mg PO twice daily; prednisone 5 mg once daily; TMP-SMX single-strength once daily; valganciclovir 900 mg PO twice daily since June 17.

| Agent | Action |
|---|---|
| Mycophenolate (MMF) | Cut in half as the first step: 500 mg to 250 mg PO twice daily (protocol Section 3.9; consult item 2) |
| Tacrolimus | Keep at 3 mg twice daily. Troughs were 7.2 ng/mL on June 16 and 7.1 ng/mL on July 7, inside the 6-8 ng/mL target; do not interrupt the calcineurin inhibitor because of CMV alone |
| Prednisone, TMP-SMX | No change |

While immunosuppression is lowered, reassess rejection risk weekly and document a plan to restore the earlier MMF dose after viral control.

## Renal biopsy decision

Renal function trend MRN 4644280.xlsx (Renal_Function rows 2-6, final):

| Date | Creatinine (mg/dL) | eGFR |
|---|---|---|
| May 5, 2026 (baseline) | 1.3 | 60 |
| Jun 2 | 1.3 | 60 |
| Jun 16 | 1.4 | 54 |
| Jun 30 | 1.6 | 46 |
| Jul 14 | 1.9 (reference 0.7-1.3) | 37 |

BUN 34 mg/dL on July 14. Creatinine is up 0.6 mg/dL from baseline, about a 46% increase, and eGFR has dropped from 60 to 37 mL/min/1.73m2. The July 14 urinalysis was bland, with no hematuria, no pyuria and no casts.

Decision: obtain a kidney allograft biopsy promptly, before any nephrotoxic agent is committed, so that CMV nephropathy, acute rejection and drug toxicity can be told apart (protocol Section 3.8; consult item 3). Without tissue, the creatinine rise cannot be pinned on CMV nephropathy or on any one cause, and a bland urinalysis rules out none of the three.

## Monitoring plan

- CMV PCR every week on assay B (IU/mL), the same assay, throughout and after the switch (protocol Sections 3.5, 3.10).
- On maribavir: drug levels (troughs) are not needed; the viral load should begin to fall within 2 weeks; if viremia continues past 2 weeks of maribavir, resend UL97/UL54 genotyping (consult item 4).
- Triggers: a CMV result above 100000 IU/mL is a lab critical value with read-back notification (LAB-ADM-002 Section 6). Maribavir failure or a newly detected UL54 mutation means referral back to transplant ID to reconsider foscarnet with a renal plan.
- Renal: serial creatinine and eGFR with each PCR; complete biopsy scheduling, followed by a post-biopsy review of the regimen.
- Ownership: transplant ID handles the antiviral, the stewardship approval and genotype follow-up. Transplant nephrology (Carol Castillo MD) handles biopsy scheduling, renal follow-up and the post-biopsy regimen review.

## Signout reconciliation and data-quality notes

The July 17, 2026 07:50 signout is informal communication, lowest rank under LAB-ADM-002 Section 4. TX-ID-007 and the signed July 15 transplant ID consult (rank 3, signed specialty note) take precedence, and this plan is in agreement with that consult. Each claim:

| Signout claim | Disposition |
|---|---|
| "CMV genotype shows UL97 mutation" | Accepted. Confirmed on report HDX-26-33041, which shows UL97 M460V detected |
| "just crank the valganciclovir for the CMV and recheck monday" | Rejected. M460V gives high-level resistance, so raising the dose is futile (Section 3.5) |
| "creatinine bump is probably the viremia" | Rejected. This attribution is unproven; biopsy is needed to separate CMV nephropathy, rejection and drug toxicity before nephrotoxic therapy (Section 3.8) |

Other data-quality points:

- Assay transition on March 1, 2026: only assay B results are trended; the 1.6 factor was used a single time, for the January 13 value.
- Nothing outside the files is assumed: no biopsy has occurred and maribavir has not been given.
