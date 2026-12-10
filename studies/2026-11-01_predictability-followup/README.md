# Why some development patients are hard: placement, infarct location and size (1 Nov 2026)

**Question:** The predictability study (`studies/2026-11-01_predictability/`) found that the same development patients are hard for every model. Is that still true once the shared amount is taken out of the score, and what do the hard patients have in common?

**How:** built on the predictability run `20261101-193936`. Every row was first re-decoded at S_TD (the shared amount computed with the distance-repaired tree) and required to equal that run exactly. Then, for the 98 development patients with an infarct:
- **Q1/Q2:** per-patient measures that do not depend on the amount marked, mainly the voxel AUC (how well a model ranks infarct voxels above healthy ones), and the patient-versus-model variance split repeated on them.
- **Q3:** which factors go with difficulty, before and after a linear adjustment for log infarct volume. Factors include where the true infarct lay relative to the admission Tmax > 6 s region and the core-rule region, and the infarct's shape. Factors marked retrospective use the follow-up infarct, so they explain difficulty but could not be known at admission.
- **Q4:** the "shared-hard" patients, defined as those in the bottom quarter of Dice for at least four of the five single models, compared with the others, and a count of error types (amount against placement).
- **Q5:** an exploratory cross-validated check of whether difficulty could be anticipated from admission information alone.

**Ran:** `isles24_predictability_followup_cpu_r1b.ipynb` on a Colab CPU runtime, about 37 minutes (run cell elapsed time 2,237 s), run folder `20261101-233757`.

**Status:** post hoc, exploratory, development patients only. Nothing was trained; no test or reserve patient was read.

## Result

- **Hard patients stay hard without the amount** (`outputs/Q2_variance_without_shared_amount.json`, five single models, 97 to 98 patients): the patient share of variance was 0.927 for Dice at S_TD and 0.771 (95% 0.643 to 0.865) for the amount-free voxel AUC. The model share stayed at or below 0.008.
- **17 of 98 patients were shared-hard** (`outputs/Q4_shared_hard_profiles.csv`, `outputs/summary.md`): 12 had an infarct under 5 ml and 5 had one of 5 to 50 ml; none had one of 50 ml or more. Their median true infarct was 1.4 ml against 15.8 ml for the others, and a median of 0.21 of their infarct (inside the mask) lay in the admission Tmax > 6 s region, against 0.60 for the others.
- **Location matters after size** (`outputs/Q3_factors.csv`): after adjusting for size, difficulty was most associated with the share of the infarct inside the core-rule region (Spearman 0.488, 95% 0.322 to 0.617) and with the number of lesion pieces (−0.433).
- **Admission information anticipates difficulty only weakly** (`outputs/Q5_admission_predictability.json`): cross-validated Spearman 0.374 (R² 0.152) from admission information, against 0.707 (R² 0.409) from the follow-up infarct volume alone. The run itself notes this is not an independent validation.

## Evidence that it ran

- **Cell 7 (run):** its saved printed output shows the code SHA-256 (`049fb16f…`), that it found predictability run `20261101-193936`, progress through the 99 patients, "every re-decoded row equal", one line per section, and the end line: 2,580 checks passed, 0 failed, 0 warnings.
- **Receipt:** `outputs/followup_receipt.json` names the notebook (`predictability-followup-cpu-r1b`), the run stamp and the same code SHA-256, and records 2,560 passed checks. `outputs/summary.md` explains the gap: its count is taken "before the bundle's privacy checks".
- Cell 3 connects Drive; cell 5 only writes the code file.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_predictability_followup_cpu_r1b.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/summary.md`, `outputs/followup_receipt.json` | The run's summary, and its checks, code SHA-256 and results |
| `outputs/Q2_variance_without_shared_amount.json` | Variance split on Dice, placement efficiency, Dice at the true volume and voxel AUC |
| `outputs/Q3_factors.csv`, `Q3_factor_distributions.json`, `Q3_centre_contrasts.csv` | Factor correlations before and after size adjustment, their distributions, and the two-centre contrast |
| `outputs/Q4_shared_hard_profiles.csv`, `Q4_error_types_all.csv`, `Q4_error_types_shared_hard.csv` | Shared-hard patients against the others, and error-type counts |
| `outputs/Q5_admission_predictability.json` | Cross-validated prediction of difficulty |
| `outputs/followup_per_patient.csv` | Each development patient's measures: voxel AUC per model, region shares, shape and admission factors |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: `followup_bundle.zip` (archives are not admitted; it was not opened). No recovery (outcome) data is used or included here.

In Drive the per-patient table carries `_PRIVATE` in its name; the name here drops it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-PFU-01 to C-PFU-04 in `CLAIMS.csv`.
