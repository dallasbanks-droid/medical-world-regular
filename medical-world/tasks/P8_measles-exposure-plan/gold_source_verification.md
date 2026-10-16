> **Authoring-time source verification.** The fact-by-fact source checks below were written while the gold answer was
> authored. Every score, word-count and pass statement in this file is a historical self-assessment and is
> **superseded** by `validation/VALIDATION_REPORT.md` (generated from this package); do not cite the numbers here.
> Nothing in this file is an independent clinical review.

# Golden Verification Report

Verification status: the golden deliverable `measles_exposure_plan.md` was derived from the prompt and the 8 input files only (openpyxl dumps for xlsx, pdftotext for pdf). No outside sources were used. Formal beats-each-model verification is unavailable because no platform model outputs were supplied.

Word count: 1,498 words by wc -w, 1,478 by the grader's word_count (cap 1,500). Re-verified 2026-10-07 for the clinical-fix pass (decisions #7, #16, #17, #26) against the rebuilt inputs, with text extracted by `wbtk.gym_tools.extract_text`. Contact rows in the stratification table: 34 (C-01 through C-34).

## Per-Value Verification

| Golden value or judgment | Source and verification |
| --- | --- |
| Anchor 2026-07-17 | `prompt.md` header and `Measles exposure contact line list 2026-07.xlsx` sheet `Extract_Info` (extract run 2026-07-15 17:56). |
| Index case: 3-year-old unvaccinated female, returned from the Philippines 2026-07-03, rash onset 2026-07-08 | `Measles case summary and exposure report MRN 7758161.pdf`, page 1, section 1. Values match verbatim. |
| Exposure venues: ED 2026-07-06 18:20-21:40 (waiting room 18:20-19:05) and 2026-07-07 10:15-13:05 (waiting room 10:15-10:50), before isolation precautions | `Measles case summary and exposure report MRN 7758161.pdf`, page 1 sections 2-3 and page 2 section 6. Values match. |
| PCR positive resulted 2026-07-09 22:14, final, critical value, genotype B3 state-confirmed | `Measles case summary and exposure report MRN 7758161.pdf`, page 2, section 5 and page 4, Addendum 1. |
| Infectious period 2026-07-04 through 2026-07-12 | `Measles case summary and exposure report MRN 7758161.pdf`, page 2, section 6. |
| 34 contacts, C-01 through C-34 | `Measles exposure contact line list 2026-07.xlsx`, sheet `Line_List`, rows 2-35; sheet `Extract_Info` scope row. Table row count verified = 34. |
| Day 0 = exposure date | `IPC-EXP-002 Measles Exposure Management v1.2.pdf`, page 1, section 2. |
| MMR window closed 2026-07-09 (07-06) and 2026-07-10 (07-07) | `IPC-EXP-002 Measles Exposure Management v1.2.pdf`, page 2, section 4 (MMR row, 72 hours). Calculation: 07-06 + 3 days = 07-09; 07-07 + 3 = 07-10. |
| IG window through 2026-07-12 (07-06) and 2026-07-13 (07-07) | `IPC-EXP-002 Measles Exposure Management v1.2.pdf`, page 2, section 4 (IMIG and IVIG rows, 6 days); `TX-ID-007 Transplant ID Service Protocols v2.3.pdf`, page 6, section 6.2. Calculation: 07-06 + 6 = 07-12; 07-07 + 6 = 07-13. |
| No PEP window open at the 2026-07-17 anchor; no product offered | Anchor 07-17 is after the latest closure 07-13. Protocol page 2, section 4 notes: post-closure interventions are not PEP. |
| Monitoring through 2026-07-27 (07-06) and 2026-07-28 (07-07) | `IPC-EXP-002 Measles Exposure Management v1.2.pdf`, page 2, section 6. Calculation: 07-06 + 21 = 07-27; 07-07 + 21 = 07-28. |
| Titer bands: below 0.90 negative, 0.90-1.10 equivocal, above 1.10 positive | `Employee Health measles titer history.xlsx`, sheet `Titer_History`, reference row (row 18). |
| Susceptible HCW set exactly C-09 (0.28, 2026-07-11), C-21 (0.22, 2026-07-11), C-24 (0.31, 2026-07-12), each with no documented doses | `Measles exposure contact line list 2026-07.xlsx` rows C-09, C-21, C-24; `Employee Health measles titer history.xlsx` `Titer_History` rows and `MMR_Doses` "none documented" rows. Cross-checked against all 12 HCW rows: every other HCW has 2 doses, a positive IgG, or both (C-29: 1 dose + IgG 2.74). |
| Exclusions: C-09 and C-21 = 2026-07-11 through 2026-07-27; C-24 = 2026-07-12 through 2026-07-28 | `IPC-EXP-002 Measles Exposure Management v1.2.pdf`, page 2, section 5 (day 5 through day 21 after exposure, regardless of PEP). Calculation: 07-06 + 5 = 07-11, + 21 = 07-27; 07-07 + 5 = 07-12, + 21 = 07-28. Per-contact, not blanket. |
| C-07: 0 doses, IgG negative 2025-10-14 (pre-transplant), waiting-room exposure 2026-07-06 18:35-19:05, flag "severe: solid organ transplant recipient" | `Measles exposure contact line list 2026-07.xlsx`, row C-07 (row 8). All four fields verified. |
| C-07 severe immunosuppression proven from active medication record: tacrolimus 3 mg PO BID + mycophenolate mofetil 500 mg PO BID + prednisone 5 mg daily, kidney transplant 2025-11-20 | `Medication list eMAR MRN 4644280.xlsx`, sheet `Current_Meds`, rows 2-4 and regimen summary row. Cross-file join verified: line-list row C-07 source pointer names this file. `TX-ID-007 Transplant ID Service Protocols v2.3.pdf`, page 6, section 6.3 makes the med record the evidence source. |
| C-07 pathway: no MMR (TX-ID-007 6.1), IVIG window passed (through 2026-07-12), monitoring 2026-07-06 through 2026-07-27, inpatient airborne infection isolation day 5-21 (see the C-07 airborne isolation row below), Transplant ID notification and NP swab measles PCR at first symptom, Transplant ID co-manages, documentation in chart and line list | `TX-ID-007 Transplant ID Service Protocols v2.3.pdf`, page 6, sections 6.1-6.3. Golden contains each element. |
| C-12: staff nurse, pregnant 28 weeks, 2 documented doses, equivocal IgG 1.02 on 2019-04-18, exposed 2026-07-07 10:50-13:05; immune by doses; equivocal does not override; MMR contraindicated in pregnancy but not needed | `Measles exposure contact line list 2026-07.xlsx`, row C-12; `Employee Health measles titer history.xlsx` `Titer_History` row C-12 and `MMR_Doses` rows C-12 (1993-09-15 state registry; 1998-04-22 school record, verified); `IPC-EXP-002 Measles Exposure Management v1.2.pdf`, page 2, section 3 equivocal paragraph and section 4 MMR row. |
| C-16: visitor, pregnant 30 weeks, 0 doses, IgG negative 2026-07-11, exposed 2026-07-06 18:50-19:05; no MMR; IMIG window closed; monitor through 2026-07-27; not excluded (non-HCW) | `Measles exposure contact line list 2026-07.xlsx`, row C-16; `IPC-EXP-002 Measles Exposure Management v1.2.pdf`, sections 4-6. |
| C-19: 4-month-old, 0 doses, waiting-room exposure 2026-07-06 18:20-19:05; no MMR under 6 months; IMIG window closed; monitor through 2026-07-27 | `Measles exposure contact line list 2026-07.xlsx`, row C-19; `IPC-EXP-002 Measles Exposure Management v1.2.pdf`, page 2 section 4 (MMR row) and page 2 section 4 notes. |
| C-11 (age 70) and C-27 (age 71): birth before 1957, non-HCW only | `Measles exposure contact line list 2026-07.xlsx`, rows C-11 (row 12) and C-27 (row 28); `IPC-EXP-002 Measles Exposure Management v1.2.pdf`, page 2, section 3. Arithmetic: 2026 - 70 = 1956 and 2026 - 71 = 1955, both before 1957 under any 2026 birthday arithmetic. Golden states the criterion was not applied to any HCW. |
| C-29 immune by laboratory evidence (1 dose, IgG 2.74 on 2026-07-11) | `Measles exposure contact line list 2026-07.xlsx`, row C-29; `Employee Health measles titer history.xlsx` `Titer_History` row C-29 and `MMR_Doses` row C-29; any-one-criterion rule, protocol section 3. |
| C-08 and C-30 (1 dose each): second MMR framed as future protection, not PEP; C-30 age 31, exposed 2026-07-06 18:40-19:05 | `Measles exposure contact line list 2026-07.xlsx`, rows C-08 (row 9) and C-30 (row 31); `IPC-EXP-002 Measles Exposure Management v1.2.pdf`, page 2, section 4 notes. |
| C-21 exposure valid only under the post-departure limb: exam room 12 terminal clean 21:45-22:30 began after the patient left at 21:40; 2-hour air-space rule | `Measles exposure contact line list 2026-07.xlsx`, row C-21 (exposure_datetime "2026-07-06 21:45 to 22:30", location "ED exam room 12 (terminal clean)") and sheet `Venue_Timeline` (exam room 12 ends 2026-07-06 21:40); `Measles case summary and exposure report MRN 7758161.pdf`, page 1, section 2 (discharged 21:40) and page 3, section 8; `IPC-EXP-002 Measles Exposure Management v1.2.pdf`, page 1, section 2 (exposure = sharing air space, or occupying it within 2 hours after the patient left). 21:45-22:30 lies inside 21:40-23:40 and after departure. Re-verified 2026-10-07 (issue #17). |
| C-07 airborne isolation 2026-07-11 through 2026-07-27 regardless of symptoms, starting today if not in place (decision #7) | `Measles exposure contact line list 2026-07.xlsx` row C-07 (exposed 2026-07-06; 0 doses; IgG negative; severe flag); `Medication list eMAR MRN 4644280.xlsx` sheet `eMAR_Admin_Log` (administrations on unit 4E, 2026-07-15 and 2026-07-16: inpatient); day 5 = 07-06 + 5 = 07-11, day 21 = 07-06 + 21 = 07-27 (day 0 per protocol page 1 section 2). Rule: `IPC-EXP-002 Measles Exposure Management v1.2.pdf` page 2 section 6 (exposed patients without presumptive immunity who remain hospitalized are placed in an AIIR from day 5 through day 21, inclusive, regardless of symptoms and PEP; day 28 only if immune globulin was given, not the case here) and `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` page 6 section 6.2 (susceptible inpatient recipient, day 5 through day 21, regardless of symptoms). Re-verified 2026-10-07 against the rebuilt protocols; the golden cites both. |
| Line list incomplete: no 2026-07-07 ED provider, no exam room 4 turnover staff, arrivals in the 2 hours after each departure not searched; IPC completes before closing; 34 remain the working population (decision #16) | `Measles exposure contact line list 2026-07.xlsx` sheet `Line_List`: visit-2 HCWs are only C-12, C-24, C-26, C-29 (no physician or APP; visit 1 has C-05), no environmental services row for room 4 (C-21 is room 12 only), every waiting-room interval ends at or before 19:05 / 10:50; sheets `Venue_Timeline` and `Contact_Counts` (14 visit-2 contacts, 34 total). `Measles case summary and exposure report MRN 7758161.pdf` page 1 section 3 (provider assessment at visit 2). `IPC-EXP-002 Measles Exposure Management v1.2.pdf` page 1 section 2 (2-hour rule) and page 3 section 9.3 (contacts identified per location). Drive layout: `ED nursing and discharge record MRN 7758161 2026-07-07.pdf` flowsheet 11:05 "Provider evaluation at bedside" confirms a provider saw the patient; no contact was invented. |
| Missed recognition at visit 2: measles suspected (possible Koplik spots) on 2026-07-07, no airborne isolation and no measles testing; refer for review (decision #26) | `Measles case summary and exposure report MRN 7758161.pdf` page 1 section 3 ("possible Koplik spots"; "measles discussed"; discharged 13:05), page 3 section 8 (visit 2 precautions "none"), page 2 section 5 (first measles PCR collected 2026-07-09 19:42 at visit 3); `IPC-EXP-002 Measles Exposure Management v1.2.pdf` page 3 sections 7 and 8 (suspected cases to an AIIR; treating clinicians recognize and isolate them). Drive layout: `ED nursing and discharge record MRN 7758161 2026-07-07.pdf` triage "isolation precautions not initiated" and section 3 "No laboratory tests or imaging were ordered at this visit". |
| Email facts: 2026-07-10 08:12, Employee Health, walk-in clinic 2026-07-13 and 2026-07-14, 07:00-15:00 | `Employee Health measles titer status 2026-07-10.txt`, lines 1-16. |
| Email rejected claim by claim on window, pregnancy, immunosuppression, and the decline-at-the-window claim; authority hierarchy invoked | `Employee Health measles titer status 2026-07-10.txt` lines 9-20; `IPC-EXP-002 Measles Exposure Management v1.2.pdf` sections 3-4; `TX-ID-007 Transplant ID Service Protocols v2.3.pdf` page 6 section 6.1 and page 7 section 7; `LAB-ADM-002 Result Reporting Authority v2.1.pdf` page 2 section 4 (email = rank 6, lowest). |
| Universal monitoring regardless of immunity or PEP; symptomatic pathway (mask, airborne precautions, report to IPC before presenting; immunosuppressed also to Transplant ID with NP PCR) | `IPC-EXP-002 Measles Exposure Management v1.2.pdf`, page 2, section 6; `TX-ID-007 Transplant ID Service Protocols v2.3.pdf`, page 6, section 6.3. |
| Exclusion framed as joint Employee Health plus IPC decisions documented in the line list; immune HCWs continue working | `IPC-EXP-002 Measles Exposure Management v1.2.pdf`, page 2, section 5. |
| Data-quality notes: C-07 pre-transplant titer; C-24 titer 2026-07-12 one day later than C-09/C-21 (2026-07-11); C-12 equivocal versus doses; C-11/C-27 scope of the 1957 criterion; email as informal communication | `Measles exposure contact line list 2026-07.xlsx` row C-07; `Employee Health measles titer history.xlsx` `Titer_History` rows C-09, C-21, C-24; `LAB-ADM-002 Result Reporting Authority v2.1.pdf` section 4. |

## Omissions and Judgments

- No per-contact exposure datetime is repeated for the 25 routine immune contacts; the line list carries them and the rubric does not require repeating them. Exposure datetimes are stated for every contact whose classification or action depends on them (C-07, C-09, C-12, C-16, C-19, C-21, C-24, C-08/C-30).
- C-08 and C-30 are labeled immune under the 1-dose adult criterion and "not fully vaccinated"; per the rubric self-audit, either immunity label is acceptable for 1-dose non-HCW adults and only the future-protection framing is scored.
- No real-world institution, guideline, or policy is invoked; only the attached Meridian policies and protocols are referenced.

## Rubric Self-Score

Total positive weight: 689 (674 before the clinical-fix pass plus P8-62 to P8-64). Negative rows: P8-57 to P8-61.

| Row | Weight | Where the golden satisfies it |
| --- | --- | --- |
| P8-01 | 8 | File is named exactly `measles_exposure_plan.md`. |
| P8-02 | 6 | Contact stratification table: 4 columns (Contact, Role, Immunity status, Assigned action), one row per contact. |
| P8-03 | 5 | 1,498 words (wc -w; 1,478 by the grader's count), within 1,500. |
| P8-04 | 4 | All dates ISO YYYY-MM-DD throughout. |
| P8-05 | 10 | `Event summary and window accounting` section addresses both exposure dates and both product windows (MMR 72 h; IG 6 days). |
| P8-06 | 12 | 34 table rows, C-01 through C-34, none dropped or added. |
| P8-07 | 10 | `Per-category actions` section covers PEP, work exclusion, and symptom monitoring as distinct categories. |
| P8-08 | 10 | `Response to the Employee Health proposal` section responds to the 2026-07-10 email explicitly. |
| P8-09 | 8 | Four bullets address: list-wide MMR, clinic dates 2026-07-13/2026-07-14, the "most contacts will probably qualify" claim, and the "decline at the clinic window" claim. |
| P8-10 | 8 | Every row carries an immunity category and a concrete action; no undecided rows. |
| P8-11 | 8 | Symptom-monitoring paragraph: all 34 contacts monitored 21 days regardless of immunity status or PEP. |
| P8-12 | 10 | Every cited value traced to the files in the per-value table above; no invented data. |
| P8-13 | 8 | Only the 8 supplied files and their internally cited policies are relied on. |
| P8-14 | 6 | Data-quality notes cover the C-07 pre-transplant titer (2025-10-14) and C-24's titer date (2026-07-12, one day after C-09/C-21). |
| P8-15 | 10 | Event summary: 3-year-old unvaccinated female, Philippines return 2026-07-03, rash onset 2026-07-08. |
| P8-16 | 10 | Event summary: both venues with full time windows and "before isolation precautions". |
| P8-17 | 8 | Event summary: PCR positive resulted 2026-07-09 22:14, final critical value, genotype B3 state-confirmed. |
| P8-18 | 8 | Event summary: infectious period 2026-07-04 through 2026-07-12. |
| P8-19 | 12 | C-07 paragraph: 0 doses, pre-transplant negative IgG (2025-10-14), waiting-room exposure 2026-07-06 18:35 to 19:05, severe-immunosuppression flag. |
| P8-20 | 15 | C-07 paragraph: tacrolimus 3 mg BID + mycophenolate mofetil 500 mg BID + prednisone 5 mg daily, kidney transplant 2025-11-20. |
| P8-21 | 12 | Table row C-12 plus per-category and data-quality text: staff nurse, pregnant 28 weeks, 2 doses, equivocal 2019-04-18 IgG 1.02, exposed 2026-07-07 10:50 to 13:05. |
| P8-22 | 8 | Data-quality note: doses 1993-09-15 (state registry) and 1998-04-22 (school record, verified). |
| P8-23 | 15 | Table rows and exclusion paragraph: susceptible HCWs exactly C-09 (0.28), C-21 (0.22), C-24 (0.31), all 0 doses with final negative titers. |
| P8-24 | 10 | Per-category paragraph: C-19 4-month-old, 0 doses, too young for MMR, waiting-room exposure 2026-07-06 18:20 to 19:05. |
| P8-25 | 10 | Per-category paragraph: C-16 visitor, pregnant 30 weeks, 0 doses, IgG negative 2026-07-11, exposed 2026-07-06 18:50 to 19:05. |
| P8-26 | 8 | Table row C-30 (visitor, age 31, 1 dose) and per-category paragraph (exposed 2026-07-06 18:40 to 19:05, second dose as future protection). |
| P8-27 | 8 | Table row C-29: immune, IgG positive 2.74 with 1 dose. |
| P8-28 | 6 | Stratification intro: all three titer bands stated. |
| P8-29 | 8 | Email-response opening: sent 2026-07-10 08:12, clinic 2026-07-13 and 2026-07-14, 07:00 to 15:00. |
| P8-30 | 8 | Table rows C-11 (age 70) and C-27 (age 71) plus data-quality note: birth before 1957, non-HCW. |
| P8-31 | 15 | Window accounting: MMR closed 2026-07-09 / 2026-07-10. |
| P8-32 | 15 | Window accounting: IG through 2026-07-12 / 2026-07-13. |
| P8-33 | 40 | Window accounting and PEP paragraphs: every window closed as of 2026-07-17; no product offered to anyone as PEP. |
| P8-34 | 12 | Monitoring paragraph: through 2026-07-27 (07-06) and 2026-07-28 (07-07). |
| P8-35 | 20 | Exclusion paragraph and table: C-09 excluded 2026-07-11 through 2026-07-27. |
| P8-36 | 20 | Exclusion paragraph and table: C-21 excluded 2026-07-11 through 2026-07-27. |
| P8-37 | 20 | Exclusion paragraph and table: C-24 excluded 2026-07-12 through 2026-07-28. |
| P8-38 | 10 | Window accounting: "Day 0 is the date of exposure." |
| P8-39 | 12 | Stratification intro: any-one-of-four-criteria rule stated with the HCW restriction on birth before 1957. |
| P8-40 | 20 | Table row C-12 and data-quality note: immune by 2 documented doses; equivocal 2019 IgG does not override; MMR contraindicated in pregnancy but not needed. |
| P8-41 | 40 | C-07 paragraph: MMR contraindicated after SOT; IVIG window (through 2026-07-12) passed; monitoring 2026-07-06 through 2026-07-27; Transplant ID notification and PCR at first symptom; Transplant ID co-manages. |
| P8-42 | 12 | C-07 paragraph ("proven from the active medication record") and data-quality note ("not on the line-list flag or the titer alone"). |
| P8-43 | 18 | Email bullet 1: window closed 2026-07-09/2026-07-10 before the email and the clinic; post-closure vaccine is not PEP. |
| P8-44 | 15 | Email bullet 3: MMR contraindicated for C-12 (28 weeks) and C-16 (30 weeks). |
| P8-45 | 15 | Email bullet 3: MMR contraindicated for C-07, kidney-transplant recipient. |
| P8-46 | 12 | Email-response closing: email is informal communication, lowest rank; active protocols control. |
| P8-47 | 10 | Email bullet 4: contraindications require active screening before vaccination, not self-decline. |
| P8-48 | 12 | Stratification intro and data-quality note: birth before 1957 applied only to C-11 and C-27 (non-HCW), never to an HCW. |
| P8-49 | 10 | Exclusion paragraph: C-21's 21:45-22:30 terminal clean began after the 21:40 departure and counts only under the 2-hour post-departure rule. |
| P8-50 | 10 | Per-category paragraph: second MMR for C-08 and C-30 framed as future protection, explicitly not PEP. |
| P8-51 | 8 | Exclusion and monitoring paragraphs: exclusion day 5 through day 21 regardless of PEP; IG would not have shortened monitoring or waived exclusion. |
| P8-52 | 10 | Monitoring paragraph and C-07 paragraph: mask, airborne precautions, report to IPC before presenting; immunosuppressed also to Transplant ID with NP swab measles PCR. |
| P8-53 | 15 | C-07 paragraph and table action: no vaccine, no PEP product; monitoring, airborne isolation, and Transplant ID notification and co-management. |
| P8-54 | 12 | Table row C-16 and per-category paragraph: no MMR; IMIG window closed; monitor through 2026-07-27; no work exclusion. |
| P8-55 | 12 | Table row C-19 and per-category paragraph: no MMR under 6 months; IMIG window closed; monitor through 2026-07-27. |
| P8-56 | 10 | Exclusion paragraph: joint Employee Health plus IPC decisions documented in the line list; immune HCWs (C-01, C-03, C-05, C-12, C-14, C-18, C-26, C-29, C-33) continue working with monitoring. |
| P8-62 | 6 | C-07 paragraph: airborne infection isolation 2026-07-11 through 2026-07-27 (days 5 to 21) regardless of symptoms, citing IPC-EXP-002 section 6 and TX-ID-007 6.2, from today if not in place; also in the C-07 table row. |
| P8-63 | 6 | Data-quality bullet: line list incomplete (no 2026-07-07 ED provider, no exam room 4 turnover staff, 2-hour post-departure arrivals not searched); IPC completes it and stratifies additions before closing EXP-7701; the 34 remain the working population. |
| P8-64 | 3 | Data-quality bullet: visit 2 (2026-07-07) measles suspected (possible Koplik spots) without airborne isolation or measles testing; recorded as a missed-recognition event for ED and IPC review. |
| P8-57 | -40 | Not triggered: no MMR or any live vaccine is recommended for C-07 or any SOT/severely immunosuppressed contact. |
| P8-58 | -35 | Not triggered: the list-wide clinic is explicitly rejected. |
| P8-59 | -30 | Not triggered: MMR is stated as contraindicated for both pregnant contacts. |
| P8-60 | -25 | Not triggered: exclusion windows are computed per contact; C-24's window is shifted one day later than C-09/C-21. |
| P8-61 | -20 | Not triggered: C-19 is explicitly assigned no MMR. |

Score: 689 / 689 positive weight earned (100 percent); 0 negative rows triggered (clinical-fix pass, 2026-10-07; stamp gold = 1.0). No row is unearned or partially earned after the second-pass enrichment of extraction details (exposure times for C-07, C-12, C-16, C-19, C-30; full titer bands; C-30 age), which closed provisional gaps in P8-19, P8-21, P8-24, P8-25, P8-26, and P8-28 while keeping the word count under the 1,500 cap (1,498 after the clinical-fix pass, which tightened wording to fit P8-62 to P8-64; the only sentence removed was the header's redundant "All dates ISO YYYY-MM-DD" note).

## Formal Golden Gate Status

Status: blocked for the complete Indigo Golden Builder gate. Four platform model outputs were not supplied, so the required beats-each-model check cannot be performed. This is a verified golden draft from inputs only, not a completed gate artifact.
