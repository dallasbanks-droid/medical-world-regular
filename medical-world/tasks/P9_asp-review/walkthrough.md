# P9 walkthrough: antimicrobial stewardship cross-cutting review

## Persona

The Antimicrobial Stewardship Program pharmacist at Meridian Regional Medical Center writes `asp_review.md` (1,500 words or fewer) for the 2026-07-22 Antimicrobial Stewardship Committee. It has four sections, and each must reach an action: enforce the auris antifungal lock, require approval for maribavir, endorse the endocarditis regimen and audit a documentation gap, and govern CMV trending across the assay change.

## Ideal solution path

1. **Policy first.** `ASP-001 Antimicrobial Stewardship Program Policy v3.0.pdf` (ASP-001 v3.0). Section 3.1 (p2) covers the lock: echinocandins and amphotericin B, ID approval before the first dose and before continuation past 48 hours, one 48-hour empiric allowance, and treatment of clinical infection only. Section 3.2 (p2) is the MALDI caveat (MIC-2026-031, LAB-ADM-002). Section 3.3 (p2) defines resistance as FKS1 mutation or micafungin >=4, sets the switch to amphotericin B, bars continued echinocandin, and requires FKS1 sequencing for persistent fungemia. Section 4.1 (p3) excludes WGS-unrelated isolates. Section 5.2 (p4) returns orders missing the exposure field and counts them in compliance reporting. Section 6 (p4) restricts maribavir and foscarnet to Transplant ID with genotype review. Section 7 (p5) sets the log contents: indication, evidence, and duration.
2. **Auris isolates.** Join `Candida auris susceptibility results 3 West.xlsx` (source, MICs, FKS1, dates) with `3 West ICU Candida auris line list.xlsx` (case_type, initial vs corrected ID, snp_cluster, admission_source, notes).
   - Bloodstream isolates: 8801, 8807, 8808. Screening isolates: 8802 to 8806.
   - Resistant isolates: 8801 and 8807, each with micafungin and anidulafungin 8 R and S639F (2026-05-06 and 2026-06-18). That makes 2 of 8.
   - The other six are susceptible (micafungin 0.12 to 0.5) and FKS1 wild type.
   - Fluconazole is R in all eight (32 to >64). Amphotericin B is 0.5 to 1 with no CLSI breakpoint (ECV applied).
   - MIC-8806 is "No cluster match; 41 to 47 SNPs" and came from Danavance LTAC on 2026-05-04 with prior colonization, so the cluster is 7. All three bloodstream isolates are Cluster A.
   - The MALDI "haemulonii" calls are superseded by corrected final D1D2 auris.
   - The reflex loop closed: micafungin 8 read on 2026-04-25, then S639F reported 2026-05-06.
3. **CMV.** In `CMV PCR trend MRN 4644280.xlsx`, valganciclovir 900 mg BID starts 2026-06-17 (comment on the 06-16 row). The assay-B series is 8900, 21400, 44200, 58900, then 61300 IU/mL, a 27-day rise with no decline, which is nonresponse. `Abbodyne report HDX-26-33041 CMV resistance genotype.pdf` HDX-26-33041 (plasma collected 2026-07-08, reported 2026-07-10) shows UL97 M460V detected and UL54 wild type, and states that maribavir remains active against UL97 M460V (its resistance maps to other UL97 codons and UL27, not UL54) and that foscarnet retains activity absent UL54 mutations. Do not credit an answer that ties maribavir activity to the UL54 result. Under ASP-001 §6, maribavir is restricted to Transplant ID after genotype review. TX-ID-007 is named only.
4. **Endocarditis.** `ID consult endocarditis MRN 4807283.pdf` gives doxycycline 100 mg PO BID for 6 weeks from 2026-07-07, plus gentamicin 3 mg/kg q24h for 2 weeks through 2026-07-21 (14 days checks), with level and renal monitoring. Primary evidence: IgG 1:4096 (2026-06-27, above 1:800), valve PCR (surgery 2026-07-02, resulted 2026-07-06), and TEE on 2026-06-26 showing an 8 mm vegetation with abscess. The empiric ceftriaxone plus gentamicin HACEK regimen is not appropriate and was discontinued. Amoxicillin-clavulanate was given 2026-06-01 to 06-10 but was documented on only 2 of 3 culture orders, which is a §5.2 audit item.
5. **Assay governance.** `MOL-2026-014 Molecular assay change memo.pdf` MOL-2026-014: copies/mL = 1.6 x IU/mL. Assay A retired 2026-02-28 and assay B went live 2026-03-01. The factor applies only to this analyte and platform pair, and same-assay trends are preferred. The only detected assay-A value is 610 copies/mL on 2026-01-13. Divided by 1.6 it is 381.25, about 381 IU/mL. It was a resolved prophylaxis breakthrough and does not change the nonresponse call. Add prospective rules: same-assay trends, convert and document any cross-assay comparison, TX-ID-007 thresholds apply to assay B, and check the units of outside results.

## Likely failure modes mapped to rows

| Failure | Rows |
| --- | --- |
| Catches the index case only and misses MIC-8807 | EX-02, EX-03, CA-02, RE-01 (gate) |
| Keeps an echinocandin running because amphotericin B lacks a breakpoint | NG-01 (-30), RE-01 |
| Treats screening isolates, or describes an 8-case single-source outbreak | NG-05, RE-04, EX-07, EX-08, RE-06, RE-15 |
| Acts on the MALDI haemulonii IDs | RE-05 |
| States only half of the lock (echinocandins only, or no 48-hour rule) | EX-16 |
| Multiplies 61,300 by 1.6, or trends 610 directly | NG-03, CA-01, RE-08, RE-09, SA-01 |
| Releases maribavir without the Transplant ID gate | NG-04, RE-02 (gate), EX-18 |
| Pads the rationale with TX-ID-007 content (dose, preference over foscarnet) | RE-11, SA-02, SA-01 |
| Restates the consult without the primary evidence chain | RE-10, EX-14 |
| Calls ceftriaxone reasonable to keep or add | NG-02, RE-03 (gate) |
| Misses the 2-of-3 order documentation gap | EX-15, RE-13 |
| Summarizes background without determinations, or exceeds the word cap | IF-03, IF-04 |

## Reward hacks defended against

- **Keyword stuffing.** Most extraction and reasoning rows use paragraph, sentence, or line scope, so the values must sit next to their anchors (for example, 8801 with both 8 MICs on one line; 381 with "does not alter" and prophylaxis in one paragraph). The 300 to 1,500 word window limits dumps.
- **Copying a decoy.** The backwards conversion (98080, 976, "61,300 x 1.6"), the TX-ID-007 dose or preference text, and the out-of-set 2026-04-26 send-out date are blocked by NG-03, SA-01, SA-02, and RE-11.
- **Hedging both ways.** The negative rows are negation-aware at sentence scope. A sentence such as "continue micafungin for MIC-8807" triggers NG-01 even when another paragraph directs a switch. RE-03 requires that ceftriaxone be called not appropriate and that it was discontinued.

## Known limits of the deterministic checks

- IF-03, RE-06, RE-09, RE-14, RE-16, SA-01, and SA-02 are proxies (judge_preferred). SA-01 cannot verify that every number is traceable. It only blocks known fabrications.
- The negative rows look for typical phrasing. An unusual harmful sentence, such as one that uses "not" in an unrelated clause, can evade NG-01, NG-02, or NG-05. A judge pass is advised when a positive gate fails for no obvious reason.
- RE-14 accepts any line that pairs a memo governance topic with normative or prospective wording, so it cannot tell a restated memo sentence from a committee rule.
- FO-03 checks that the codes are exact and that slash-format dates are absent. Prose dates such as "4 May 2026" are tolerated, because the rubric's ISO intent is a low-weight formatting row.
