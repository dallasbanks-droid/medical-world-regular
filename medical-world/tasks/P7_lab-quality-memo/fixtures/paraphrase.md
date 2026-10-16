# Memorandum: Laboratory Quality Close-Out

| | |
|---|---|
| Date | 17 July 2026 |
| From | Laboratory Director, Clinical Laboratories, Meridian Regional Medical Center |
| To | Medical Staff Office and the affected clinicians (Primary Care, the Endocrinology e-consult service, flow cytometry users) |
| Subject | Formal laboratory position on LAB-6607B, LAB-6607A and QC investigation FLO-QC-2026-06 |

## Case disposition: LAB-6607B (thyroid testing)

**Bottom line: this 38-year-old woman does not have a thyroid problem on the laboratory evidence, and the case is closed.**

The index specimen was drawn on July 2, 2026 (accession CHM-2026-16977). Results:

| Analyte | Result | Reference | Source |
|---|---|---|---|
| TSH | 0.01 mIU/L (Low) | 0.4 to 4.5 | TSH thyroid results MRN 1445880.xlsx, Thyroid_Results row 2 |
| Free T4 | 1.2 ng/dL (within range) | 0.8 to 1.8 | Thyroid_Results row 3 |

The patient's supplement list, documented the same day from patient report, shows biotin 10 mg once daily (TSH thyroid results MRN 1445880.xlsx, Supplement_List row 2). Our TSH method is a sandwich assay using streptavidin-biotin capture. The catalog warns that biotin intake above 5 mg/day can falsely depress TSH on this platform and calls for a 48 to 72 hour hold and repeat (Immunoassay and serology test catalog extract.xlsx, Immunoassay_Catalog, TSH row, Interference column). At 10 mg per day, this patient is over that level.

Memo LAB-2026-047 (dated 6 July 2026), section 1, explains that biotin pushes the two assays in opposite directions: the sandwich TSH reads falsely low and the competitive free T4 reads falsely high, which can imitate hyperthyroidism. So a very low TSH next to a normal free T4 from the same tube cannot by itself separate interference from subclinical hyperthyroidism; with this biotin dose the memo's rule is to stop biotin for 48-72 hours and redraw before acting (section 2). The redraw settles it. Accession CHM-2026-17316, collected 8 July 2026 after the documented 48-72 hour biotin washout, gave TSH 2.6 mIU/L and free T4 1.1 ng/dL, both normal (Thyroid_Results rows 4-5). The low July 2 TSH was a biotin interference artifact.

**Earlier endocrine advice.** On 3 July 2026, before the interference evaluation was done, an endocrine e-consult reply read "likely subclinical hyperthyroidism; consider methimazole if trend persists" (LAB-2026-047, section 3). That advice no longer stands. Taking its two parts in turn: the impression of subclinical hyperthyroidism is refuted by the normal washout TSH; and the methimazole suggestion was conditional on a persisting trend, which the repeat shows is absent. The reply is an informal communication, ranked lowest in the LAB-ADM-002 hierarchy; the final post-washout result read together with LAB-2026-047 governs (LAB-ADM-002 Result Reporting Authority v2.1.pdf, section 4).

**What to do next.** Do not start methimazole or any antithyroid drug, and do not pursue additional thyroid testing for LAB-6607B on these results.

## Interpretation guidance: LAB-6607A (antinuclear antibody result)

Primary Care asked: "fatigue, rule out lupus, rheumatology vs steroids?" (ANA with reflex ENA results MRN 2791692.xlsx, Order_Detail, Order Comment). The short answer for this 45-year-old woman: the serology does not point to lupus, and steroids are not indicated.

Serology from July 6, 2026 (ANA with reflex ENA results MRN 2791692.xlsx, ANA_ENA_Serology):

- ANA by IFA on HEp-2 cells, accession SER-2026-07188: titer 1:80 with a speckled pattern (rows 2-3). The catalog screening dilution is 1:80, and negative is defined as below 1:80 (Immunoassay and serology test catalog extract.xlsx, ANA-IFA row).
- ENA panel, every component negative: Sm, RNP, SSA/Ro, SSB/La, Scl-70 and Jo-1 (rows 4-9).
- Anti-dsDNA: negative (row 10).
- Complement, accession CHEM-2026-18402: C3 128 mg/dL (90-180) and C4 29 mg/dL (10-40), both normal (rows 11-12).

Per the catalog, a low-titer ANA is found in as many as 15% of healthy adults (Immunoassay and serology test catalog extract.xlsx, ANA-IFA row, Comments). A reaction at the 1:80 screening dilution is therefore not a diagnosis. With the whole reflex cascade negative, dsDNA negative and complement normal, these results do not support systemic lupus erythematosus, and corticosteroid therapy is not warranted. We recommend clinical correlation and repeating serology only if new clinical features evolve; an expanded autoimmune workup or reflexive rheumatology treatment is not indicated on the present data.

## Flow cytometry quality-control event

Investigation report FLO-QC-2026-06, dated 10 July 2026, FLO-QC-2026-06 Flow cytometry QC investigation.pdf.

### What happened

On June 29, 2026, bench 2's daily CD4% process control read 3.1 SD above target, right after the control lot was switched from BC-4419 to BC-4522 (section 1; Levey-Jennings table).

### Root cause

When lot BC-4522 was put into service on 29 June, its target was keyed into the QC module using the retired lot's mean of 35.2% rather than the manufacturer's assigned mean for BC-4522, 37.6% (SD 0.8) (section 3). Checking the table: (37.7 - 35.2) / 0.8 = 3.125, i.e. about +3.1 SD, matching the printed z-score. The shift was apparent, a target-value reassignment error and not an analytic failure. The investigation found no instrument malfunction, no reagent failure and no calibrator defect (sections 3 and 6).

### Patient-impact look-back

- Bench 2 kept testing throughout: ten of the eleven results were released while the daily control was rejected, or on the morning of July 2 before any control run; only the IMM-2201 draw was held, until 15:05 on July 2 (sections 1 and 5; Appendix F). That breaks our own 1-3s rule, reject the run and hold patient results for review (Appendix E); results should have been held until QC was acceptable. This deviation is why a look-back of already-released results was needed.
- Re-gating showed a lymphocyte gate widened on the analysis template at the lot change, lowering some patient percentages; the already-failing controls hid it (section 3).
- The look-back covered eleven patient results from the bench for 2026-06-29 to 2026-07-02. Of these, four percentage results (FLO-2026-04112, FLO-2026-04115, FLO-2026-04121, FLO-2026-04126) were amended on July 2 with footnotes recording the recalculation; the other seven needed no change (section 5). Since the look-back corrected the released results, no blanket recall or redraw campaign is needed.
- Every absolute cell count stands. Absolute counts come from bead-based single-platform enumeration, which does not depend on the CD4% process control (section 5).
- The amended percentages replace the original prints and each carries a footnote on what changed, why and when. Clinicians should act on the amended values (LAB-ADM-002 section 4.1).
- Cross-referenced immunology case IMM-2201 (drawn June 30, 2026) was reviewed: its absolute counts, including CD19 of 1 cell per microliter, were not affected, and the result stands (section 5).

### Corrective action

Completed July 2, 2026 (sections 4 and 6):

1. BC-4522 target reassigned to the manufacturer mean, 37.6% with SD 0.8.
2. Full recalibration of the bench.
3. Control re-run in triplicate after reassignment, within limits.
4. Bench returned to patient testing at 14:20 on 2026-07-02.
5. Two-technologist verification of assigned values now mandatory at every lot change.

The investigation was closed on 10 July 2026.

## Data-quality notes and result-status handling

| Record | Status in the files | What governs |
|---|---|---|
| 3 July 2026 endocrine e-consult reply | Informal communication; not a signed note and not a final result | Superseded for LAB-6607B by the final post-washout result with memo LAB-2026-047 (LAB-ADM-002 section 4) |
| Four flow percentage results (FLO-2026-04112, -04115, -04121, -04126) | Amended on 2026-07-02, each with a footnote | The amended values; the original prints are not for clinical use (LAB-ADM-002 sections 3 and 4.1) |
