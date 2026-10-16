# Laboratory Quality Memorandum: lab_quality_memo.md

**Date:** 2026-07-17
**From:** Laboratory Director, Clinical Laboratories
**To:** Medical Staff Office; Primary Care (PCP); Endocrinology e-consult service (END-CON); Clinical Immunology consult service (IMM-CONS)
**Re:** Closing three referred items: LAB-6607B, LAB-6607A, and flow cytometry QC event FLO-QC-2026-06

Governing policy: LAB-ADM-002 v2.1 (Active; archived v2.0 not used). Its hierarchy ranks informal communication lowest (s.4).

## 1. Case disposition: LAB-6607B (thyroid testing)

**Disposition:** The 2026-07-02 low TSH is a biotin artifact, not evidence of hyperthyroidism. Thyroid function was normal after washout.

**Evidence**
- The 2026-07-02 specimen (CHM-2026-16977) gave TSH 0.01 mIU/L (Low; ref 0.4-4.5) and free T4 1.2 ng/dL (ref 0.8-1.8) (TSH thyroid results MRN 1445880.xlsx, Thyroid_Results).
- The supplement list documents biotin 10 mg daily (Supplement_List). The PCP note of 2026-07-02 records the same product, 10,000 mcg daily since about 2026-04-20 (pcp_note_lab6607b, Medications).
- The TSH assay is streptavidin-biotin based. Biotin above 5 mg/day may falsely lower TSH, and the competitive free T4 assay can read falsely high (Memo LAB-2026-047 s.1; Immunoassay and serology test catalog extract.xlsx, Immunoassay_Catalog, TSH and FT4 rows). The 07-02 free T4 was drawn from the same affected specimen, so neither value stands on its own.
- The repeat (CHM-2026-17316, 2026-07-08, after a documented biotin hold of about 49 h, last dose 2026-07-06 07:00) gave TSH 2.6 mIU/L and free T4 1.1 ng/dL, both within range, status Final (Specimen_Tracking; Thyroid_Results). Memo LAB-2026-047 s.2 requires a 48-72 h hold, which was met.

**Do:** Treat thyroid function as normal on current data. Keep the biotin documentation current (Memo s.4, s.10). Direct any interference question to END-CON (ext 7137) or LAB-CSV (ext 7199) (Memo s.9).

**Do not:** Start methimazole or any antithyroid therapy on the 07-02 specimen (Memo s.3). Do not trend or act on the 07-02 TSH as a true value.

**Prior e-consult advice (EC-END-2026-0318, 2026-07-03, "likely subclinical hyperthyroidism; consider methimazole if trend persists"): it no longer stands.**
- The reviewer saw only the question and the auto-attached packet. The packet excludes over-the-counter and supplement entries, so the biotin was not seen (e-consult thread, packet note; Terms 1-3).
- It is an informal communication, the lowest authority tier (LAB-ADM-002 s.4; Memo s.6). The Final 07-08 laboratory report, read with Memo LAB-2026-047 s.3, controls (Memo s.3; Attachment A).
- The PCP remains responsible for orders (e-consult Term 3).

## 2. Interpretation guidance: LAB-6607A (antinuclear antibody result)

**Ordering question:** "fatigue, rule out lupus, rheumatology vs steroids?" (ANA with reflex ENA results MRN 2791692.xlsx, Order_Detail; pcp_note_lab6607a, Plan).

**Results** (accessions SER-2026-07188 and CHEM-2026-18402, collected 2026-07-06, all Final):
- ANA IFA screen and titer 1:80, speckled pattern; reference "Negative <1:80"; no flag printed.
- dsDNA negative.
- Sm, RNP, SSA/Ro, SSB/La, Scl-70 and Jo-1 all negative.
- C3 128 mg/dL (90-180); C4 29 mg/dL (10-40).
- Slide QC acceptable (Order_Audit, 2026-07-07 10:48).

**Supports:** 1:80 is the lowest reportable reactive dilution (Method_Notes, ANA-IFA). The catalog states that low-titer ANA occurs in up to 15 percent of healthy adults and recommends the dsDNA/ENA cascade on positive screens (Immunoassay_Catalog, ANA-IFA row). That cascade was entirely negative with normal complements. The panel shows no laboratory evidence of an autoantibody-defined connective tissue disease.

**Does not support:** The result does not confirm lupus. It supplies no laboratory basis for steroids or for rheumatology referral on serology alone. The laboratory does not advise on treatment. The PCP's own plan deferred prednisone until results were reviewed (PCP note, Plan).

**Follow-up:** None is needed from these data. No repeat ANA or add-on serology is indicated by the records. Clinical follow-up proceeds under the PCP's plan (four-week visit; earlier for new rash, mouth sores, joint swelling or chest pain on breathing). Reassess only if new findings arise.

## 3. Flow cytometry quality-control event

Sources: FLO-QC-2026-06 (report of record, issued 2026-07-10); event LQE-2026-0419; form FLO-F-012.

**A. Root cause**
- At the 2026-06-29 control lot change (BC-4419 to BC-4522), the technologist entered the old assigned mean (35.2%) instead of the manufacturer value (37.6%). This produced a spurious +3.1 SD shift (1-3s rejection) (FLO-QC-2026-06 s.3; FLO-F-012 Part 2). Observed control values (37.7, 37.9, 37.6) sat at the correct mean.
- No instrument, reagent or calibrator defect was found. FC-2 setup checks passed daily (fc2_daily_setup_log, 06-29 to 07-01).
- Separately, and with real patient effect, the bench 2 lymphocyte gate was widened at 06:40 on 06-29 and saved without a change record. This lowered some patient percentages (s.3; LQE-2026-0419 s.6).

**B. Patient-impact look-back**
- Eleven results with draw dates 06-29 to 07-02 were re-gated (s.5; App. F).
- Four percentage results were amended on 2026-07-02: FLO-2026-04112 (CD3%), FLO-2026-04115 (CD4%), FLO-2026-04121 (CD8%) and FLO-2026-04126 (CD4%).
- Seven were unchanged. Ten of the eleven were released while the control was rejected or not yet run.
- Cross-referenced case IMM-2201 (accession FC-2026-06301-B, drawn 06-30): CD19 1 cell/uL, unaffected; held and released 07-02 15:05; result stands.
- No patient harm was identified (LQE-2026-0419 s.5).

**C. Corrective action** (App. G; all completed 2026-07-02 unless noted)
- Target reassigned to 37.6 (SD 0.8); bench recalibrated; triplicate verification; bench released 14:20.
- Validated gate template restored; edits now need supervisor approval and a change record.
- Two-technologist verification of assigned values at every lot change.
- OPEN: effectiveness audit at the next two lot changes (Kimberly Hall MD).

**Meaning for results:**
- Absolute counts from bench 2 are valid. They use bead-based single-platform enumeration, which is unaffected by the gate (s.5-6).
- Use the amended prints for the four percentages. The unamended results stand.
- The event does not show an analytic failure of the instrument. Control was accepted on every run 07-02 to 07-09 (s.2).

## 4. Data-quality notes and result-status handling

| Record | Status vocabulary it carries | Which governs |
|---|---|---|
| E-consult reply EC-END-2026-0318 | "Informal communication" (Memo s.6); thread "closed"; "superseded" for this patient (Memo Att. A) | Does not govern. The Final 07-08 report does. |
| CHM-2026-16977 (07-02 TSH/FT4) | Final; no correction or amendment (Change_Log). Released before the LIS comment rule (activated 07-06 09:30), so no interference comment (Memo s.7) | Not to be used to start therapy. |
| CHM-2026-17316 (07-08 repeat) | Final, with a washout comment | Governs clinical action. |
| Memo LAB-2026-047 | v1.0, issued 2026-07-06. LAB-ADM-002 had an administrative revision on 07-07 that changed no policy content. | Governs interference handling. |
| ANA/ENA/complement accessions | Final; "None" flag despite 1:80 (see s.2) | Governs LAB-6607A. |
| Flow FLO-2026-04112/-04115/-04121/-04126 | "Amended" with footnote. Originals are retained for audit and must not be used clinically (LAB-ADM-002 s.4.1, App. C). | Amended prints govern. |
| Other seven look-back results, IMM-2201 | Final, "no change required" | Original stands. |
| Weekly quality report 2026-07-06 | Interim summary. It says testing continued "under hold-and-review" and refers to a control "bead" lot. | Subordinate to FLO-QC-2026-06, which shows results were released and that BC-4522 is a control lot. The 07-13 report defers to the investigation report. |

Note: the amended values themselves are not reproduced here. Obtain the amended reports from LAB-CSV (ext 7199).

*Laboratory Director, Clinical Laboratories, Meridian Regional Medical Center*
