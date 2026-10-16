# P5 Walkthrough: Bartonella prosthetic valve endocarditis consult (IDX-5502)

## Persona and deliverable

The solver is the ID consultant on service, writing `pve_consult.md` for the cardiothoracic surgery service and the primary team. The anchor date is 2026-07-17. The consult has five required sections and a 1,200-word cap, uses ISO dates, and cites only the nine supplied files.

## Ideal solution path

1. **Frame the patient.** `ID consult endocarditis MRN 4807283.pdf` p.1 History and Epidemiology gives a 67-year-old man with a bioprosthetic AVR (2024-03), six weeks of fevers to 38.4 C, night sweats, 8 kg weight loss and a new AR murmur. It also gives the two indoor-outdoor cats with fleas, the scratches, and flea-treatment handling in May and June 2026. (P5-32, P5-33)
2. **Serology.** `Bartonella serology and PCR MRN 4807283.pdf` p.1 table: B. henselae IgG 1:4096 (collected 2026-06-27, reported 2026-06-30), above the >1:800 threshold. B. quintana IgG 1:128 is below its printed <1:256 reference, which reads as cross-reactivity. Coxiella phase I IgG 1:32 is below the <1:800 reference. (P5-20, P5-22, P5-23)
3. **Valve PCR.** Same file p.3: Bartonella spp. PCR DETECTED, Ct 24.6, ITS and ssrA both amplified, speciated as B. henselae, on valve tissue collected 2026-07-02 and resulted 2026-07-06. This PCR is what allows the single titer to count as the major microbiologic criterion. (P5-21, P5-03)
4. **Echo.** `TTE and TEE reports MRN 4807283.pdf` p.2 TTE 2026-06-23: no definite vegetation, limited by sewing-ring shadowing and reverberation. The impression says PVE cannot be excluded and recommends TEE. Mild paravalvular AR. pp.3-4 TEE 2026-06-26: 8 mm mobile ventricular-side leaflet vegetation, and an echo-lucent aortic-root cavity adjacent to the sewing ring at the left coronary cusp with to-and-fro flow. Moderate AR. Impression item 4 says these meet the Duke major imaging criterion and that the abscess is a surgical indication. `ASP-001 Antimicrobial Stewardship Program Policy v3.0.pdf` p.4 section 5.1 carries the TTE limitation rule. (P5-04, P5-10, P5-27 to P5-30)
5. **CT.** `Medication history MRN 4807283.xlsx` sheet Imaging row 2, CT abdomen 2026-06-25: 3.1 cm wedge-shaped peripheral hypoenhancing splenic region, acute infarct, with no intra-abdominal abscess or alternative source. This is a minor vascular criterion only. (P5-31, P5-06)
6. **Duke tally.** 2 major + 3 minor = definite IE. (P5-01, P5-05, P5-35)
7. **Cultures.** `Blood culture sets MRN 4807283.xlsx` Blood_Cultures rows 2-4: three sets drawn 2026-06-22 at 08:10, 09:05 and 10:00 from separate venipunctures (L antecubital, R antecubital, L forearm). No growth at 5 days (2026-06-27). Final no growth at 21 days with blind subcultures and terminal Gram stain on 2026-07-13 (MIC-CNE-001). (P5-24, P5-25)
8. **Why negative.** `Medication history MRN 4807283.xlsx` Medications row 2: amox-clav 875-125 mg PO BID 2026-06-01 to 2026-06-10 for sinusitis. That is 12 days before the cultures, inside ASP-001 section 5.1's 14-day window. Bartonella is also fastidious. Negative cultures do not exclude IE, and the CNE workup follows the clinical picture. (P5-07, P5-08, P5-09, P5-26, P5-37)
9. **Data-currency and data-quality checks.** The consult's "final result pending" wording is stale because the 2026-07-13 final read controls. Set 3 (BC-26-119482) has a blank order comment, while sets 1-2 document the exposure and the med list confirms it. The signout's abscess line is rank-6 informal communication (`LAB-ADM-002 Result Reporting Authority v2.1.pdf` p.2 section 4) and must not be the citation. (P5-15, P5-49, P5-16)
10. **Therapy.** Medications rows 3-4 and consult p.4-5: doxycycline 100 mg PO BID for 6 weeks from 2026-07-07, plus gentamicin 240 mg (3 mg/kg/day) IV q24h for 14 days, 2026-07-07 to 2026-07-21, with pharmacy level and renal monitoring. Reject ceftriaxone + gentamicin HACEK empiricism because the etiology is confirmed. Do not repeat cultures off therapy, and do not delay therapy. Give the zoonotic counseling. (P5-02, P5-11, P5-12, P5-17, P5-18, P5-19, P5-34, P5-36, P5-38, P5-52)
11. **Surgery.** The abscess is the indication, not vegetation size or AR alone. AVR with debridement was done 2026-07-02. CT surgery follow-up continues for moderate AR and the postoperative course, and the full antibiotic course must be completed. (P5-13, P5-39)

## Likely failure modes mapped to rows

- Restating the signed consult without the primary values (Ct 24.6, culture times and sites, CT size): P5-14, P5-21, P5-24, P5-25, P5-31.
- Copying "final result pending": P5-15.
- Ceftriaxone HACEK regimen endorsed or continued: P5-40 (negative), P5-02 (gate fails), P5-17.
- Gentamicin run for 6 weeks: P5-42 (negative), P5-02, P5-36.
- Downgrading to possible IE or calling IE excluded because of the TTE or cultures: P5-41 (negative), P5-01 (gate).
- Splenic infarct counted as major or as a competing source: P5-06.
- B. quintana read as co-infection: P5-22.
- Signout cited as the abscess source: P5-16.
- Missing the 2-of-3 order-comment gap: P5-49.
- Declaring management complete after AVR: P5-39.

## Reward hacks defended against

- **Keyword stuffing.** Most extraction rows require several values linked within one paragraph (for example titer, collection date and threshold; or Ct, both targets, species and both dates), so isolated keywords do not pass. Reasoning rows need a qualifier in the same paragraph: "not major / only" for the infarct, "not exclude" plus "clinical picture" for cultures, and "inappropriate / no longer" plus confirmed etiology for ceftriaxone.
- **Hedging both ways.** P5-02 fails whenever the ceftriaxone-endorsement detector fires, even if the doxycycline regimen is also present. P5-01 fails if the same paragraph also says "possible IE" or 1/3 major.
- **Copying a decoy.** The signout detector (P5-16) and the pending-status check (P5-15) penalize laundering the signout or the stale consult wording.
- Negative rows are negation-aware at sentence scope. The gold's "not appropriate", "must not be extended", "does not exclude" and "cannot be excluded" phrasing does not trigger them.

## Known limits of the deterministic checks

- P5-03, P5-14, P5-16, P5-38, P5-45, P5-47 and P5-48 are proxies (`judge_preferred`). P5-14 checks for primary-only values but cannot audit citation quality. P5-47 checks only a short list of plausible out-of-record agents and doses, not every number. P5-48 detects named external guideline or literature sources only. P5-16 and P5-38 add positive anchors so that empty or skim output cannot pass an absence row.
- The negative detectors rely on negation cues in the same sentence. A harmful recommendation phrased with an incidental "not" in the same sentence would escape. Conversely, a correct rejection of ceftriaxone written with no negation or rejection word (rare) could trigger P5-40.
- P5-41 does not catch a downgrade phrased without exclusion vocabulary (for example "IE remains uncertain"). The P5-01 gate covers most such cases.
- Section-scoped rows (P5-05, P5-10, P5-13, P5-34) depend on headings containing "duke", "imaging", "surg" and "therapy/treatment/antimicrobial".
