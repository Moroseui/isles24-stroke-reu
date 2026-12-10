# Predicting recovery at 3 months from admission, 24-hour and discharge data, with a centre check (16 to 17 Oct 2026)

**Question:** How well do clinical data at admission predict a good recovery at 3 months (mRS 0 to 2), does adding the predicted infarct help, and do the gains seen with later data (24 hours, discharge) survive when the hospital centre is taken into account?

**How:** the development patients with a recorded 3-month mRS were used. Thirteen predictor sets were compared (`outputs/20261016-175818/analysis_plan.json`): admission clinical sets (A1 to A4), admission sets with the predicted infarct volume, occlusion and side from the tree or the nnU-Net (A5 to A8), a 24-hour set (P1), discharge sets (D1, D2), and reference sets that use the true follow-up infarct (R1, R2). Models were L2 logistic regression for good recovery and proportional-odds regression for the 0 to 6 score, tuned in an inner cross-validation inside 10 repeats of stratified 5-fold cross-validation (seed 20261015), with 2,000 bootstrap resamples for intervals. Three comparisons were fixed as primary: A3 vs A2, A6 vs A3 and R1 vs A6. A follow-up notebook then repeated the main comparisons (a) as fitted, (b) without missing-value flags, (c) with a centre indicator, and (d) within centre 1 only, and fitted the centre indicator alone.

**Ran:** `isles24_outcome_prediction_r4b.ipynb` on Colab, run folder `20261016-175818`, finished in 46.9 min (its printed output). `isles24_outcome_centre_check_r5c.ipynb`, run folder `20261017-041339`, finished in 12.2 min. Earlier revisions (r3, r5b) and their runs are listed as superseded in `INVENTORY.csv`.

**Status:** exploratory, development. The development patients' mRS labels had already been read on 9 Sep 2026 and the predictor sets were designed afterwards (`outcome_summary.json`, `caveats`); this is not a blind test. ISLES'24 includes only patients treated with thrombectomy who reached mTICI 2c or 3, so the results apply to that group only.

## Result

**Cohort** (`outputs/20261016-175818/export_aggregates_only/outcome_summary.json`, `cohort`): 99 development patients, 85 with a 3-month mRS, 52 of them with a good recovery (mRS 0 to 2).

AUC for good recovery on the 85, from `outputs/20261016-175818/export_aggregates_only/outcome_results_table.csv` (columns `auc`, `auc_lo`, `auc_hi`, `mae_0to6`):

| Set | Predictors | AUC (95%) | Error on the 0 to 6 score (MAE) |
| --- | --- | --- | --- |
| A1 | NIHSS only | 0.699 (0.570 to 0.812) | 1.53 |
| A2 | NIHSS + age | 0.705 (0.582 to 0.814) | 1.55 |
| A3 | NIHSS, age, pre-stroke mRS, glucose | 0.751 (0.630 to 0.859) | 1.34 |
| A5 | Predicted infarct only (tree volumes, occlusion, side) | 0.468 (0.344 to 0.593) | 1.89 |
| A6 | A3 + tree-predicted infarct | 0.710 (0.577 to 0.821) | 1.41 |
| P1 | A3 + NIHSS at 24 hours | 0.756 (0.636 to 0.863) | 1.34 |
| D1 | A3 + mRS at discharge | 0.779 (0.659 to 0.889) | 1.13 |
| D2 | Age + mRS and NIHSS at discharge | 0.824 (0.715 to 0.921) | 1.07 |
| R1 | A6 with the true infarct volume and side | 0.751 (0.628 to 0.857) | 1.31 |

The remaining sets (A4, A7, A8, R2) are in the same table.

- **Primary comparisons** (`outcome_summary.json`, `comparisons.primary`): A3 over A2, AUC +0.046 (−0.044 to +0.132), error reduced by 0.21 (0.01 to 0.40); A6 over A3, AUC −0.041 (−0.100 to +0.005); R1 over A6, AUC +0.041 (−0.030 to +0.124). Adding the tree-predicted infarct to the core clinical set did not raise the AUC.
- **Which variables carry the signal** (`importance_main_agreement.csv`, `verdict`): pre-stroke mRS and admission NIHSS were CONSISTENT on all three views; CRP, age and high lipids showed SOME EVIDENCE; the others were NOT ESTABLISHED.
- **Centre check** (`outputs/20261017-041339/export_aggregates_only/centre_check_summary.json`, `results.reading`): for D1 and D2 against A3, the reduction in error on the 0 to 6 score was labelled "Gain retained in these sensitivity analyses" (D1: +0.212 as fitted, +0.165 with the centre indicator, +0.351 within centre 1). For the AUC, every comparison read "no clear gain in (a)" because the 95% interval included zero. The centre indicator alone gave AUC 0.515 (0.386 to 0.637) (`results.centre_only`).
- The source-data audit found "no sign of lost source data" (`results.source_audit`).
- The run's intervals are bootstraps of frozen cross-validated predictions; they leave out model-fitting and model-selection uncertainty (`caveats`).

## Evidence that it ran

- **r4b notebook:** its saved output ends with the run folder paths and "Finished in 46.9 min." `analysis_plan.json` records `written_utc` 16 Oct 2026, 17:58.
- **r5c notebook:** its saved output prints the same reading lines as `centre_check_summary.json`, "Warnings: none" and "Finished in 12.2 min."
- Both runs' `warnings.txt` files are empty (one newline).

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_outcome_prediction_r4b.ipynb` | Main notebook (account details removed; see MANIFEST.csv) |
| `notebook/isles24_outcome_centre_check_r5c.ipynb` | Centre-check notebook |
| `outputs/20261016-175818/analysis_plan.json` | Sets, models, cross-validation, comparisons and cohort rule, written before fitting |
| `outputs/20261016-175818/export_aggregates_only/outcome_summary.json` | Every aggregate: cohort counts, results, comparisons, leave-one-centre-out, coefficients, confusion counts, caveats |
| `outputs/20261016-175818/export_aggregates_only/outcome_results_table.csv` | One row per predictor set |
| `outputs/20261016-175818/export_aggregates_only/importance_*.csv` | Variable importance by three views and their agreement, for the main and S1 sets |
| `outputs/20261016-175818/export_aggregates_only/missingness_by_centre.csv` | Missing values per variable and centre |
| `outputs/20261016-175818/export_aggregates_only/fig1_*.png`, `fig2_*.png`, `fig3_*.png`, `fig5_*.png` | AUC by set, score error, calibration and mRS confusion |
| `outputs/20261016-175818/per_patient.csv`, `all_development_features.csv` | Per development patient: clinical fields, true and predicted infarct volume, the tree and network Dice and infarct-side fields, as the models used them |
| `outputs/20261017-041339/analysis_plan.json`, `export_aggregates_only/centre_check_*.csv`, `centre_check_summary.json` | The centre check: plan, sets, comparisons and summary |
| `outputs/20261017-041339/export_aggregates_only/source_field_audit_by_centre.csv`, `unrecognised_headers_by_centre.csv` | Source-data audit |
| `outputs/*/warnings.txt` | Run warnings (empty) |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: figures 4, 6, 7 and 8 (not opened), and the superseded r3 and r5b runs and notebooks.

The notebooks' code names private Drive folders by path when it reads the clinical source files. These are paths only; nothing from those folders is in this repository.

In Drive the run folders sit under `outcome-prediction-PRIVATE`, and `warnings.txt` is named `warnings_PRIVATE.txt`; the names here drop `_PRIVATE`. The tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`. The centre-check run (20261017-041339) wrote no per-patient table. Per-patient tables that put segmentation results next to recovery scores are exploratory and come from small groups; see `data/NOTICE.md`.

## Claims

C-OUT-01 to C-OUT-04 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 13 more files from this study's Drive folder (`Colab Notebooks`, `isles-pilot/outcome-prediction-PRIVATE/`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/20261016-031326` | 3 |
| `drive-record/20261016-175818` | 3 |
| `drive-record/20261017-034457` | 4 |
| `drive-record/20261017-041339` | 1 |
| `drive-record/colab-notebooks` | 2 |

File types: .png 6, .json 3, .csv 2, .ipynb 2.

2 notebook(s) had the signed-in Colab account name and user ID removed from cell metadata, as for the other notebook snapshots; code and outputs are unchanged.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
