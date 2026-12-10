# Ambitious sprint v2: boosted-tree voxel models on a 2 mm feature cache, plus a first recovery model (9 Sep 2026)

**Question:** Starting from the archive, can one unattended run build a per-voxel feature cache and train two tree models that predict the final infarct better than the first baselines? Can a small model predict recovery at 3 months?

**How:**
- The run downloaded the training archive again from Zenodo, checked its MD5, and extracted the files it needed (990 files).
- It built a cache of 21 features per voxel on a 2 mm grid for each of the 99 census cases, and copied each case's clinical tables.
- **Model 1:** a gradient-boosted tree (XGBoost) that scores each voxel; voxels above a cutoff are marked as infarct.
- **Model 2:** a gradient-boosted tree that estimates each voxel's signed distance to the infarct edge; voxels inside an offset are marked.
- The cutoff (0.2) and the offset (4 mm) were chosen by 5-fold cross-validation on the development patients.
- **Recovery model:** a patient-level model of good recovery (mRS 0 to 2 at 3 months) from image volumes only, from clinical values only (NIHSS and age), and from both.

**Ran:** `isles24_ambitious_sprint_v2.ipynb` on a Colab GPU runtime (the console log shows XGBoost running on CUDA), 147.5 minutes in total.

**Patients:** the 99 census cases, split as in the 9 Sep baselines (`studies/2026-09-09_baselines/`): 69 development patients for fitting and choosing settings, and 30 scoring patients, seed 20260908, 5 folds. The 49 reserved cases were not read. This early split predates the 99 / 25 / 24 split used from mid-September on: the 30 scoring patients are not the interim test patients, and the numbers are not comparable with later held-out results.

**Status:** exploratory, development only.

## Result

Final infarct, on the 30 scoring patients (`outputs/meeting-export/aggregate_results.json`):

| Model | Mean Dice (95% CI) | Median Dice | Median absolute volume error |
| --- | --- | --- | --- |
| Model 1 (voxel classifier, cutoff 0.2) | 0.173 (0.109 to 0.245) | 0.119 | 32.5 ml |
| Model 2 (distance regressor, offset 4 mm) | 0.147 (0.084 to 0.217) | 0.061 | 10.0 ml |

- Model 1 marked too much tissue: its median predicted volume minus true volume was +29.8 ml. Model 2 marked too little (median −9.9 ml) and overlapped the infarct less (both from `outputs/pseudo_test_per_case.csv`).
- The 2 mm feature mask held a median 0.967 of each patient's infarct (same file).
- The feature with the largest mean contribution to Model 1 was the affected-side flag (`outputs/meeting-export/model1_feature_contributions.csv`).

Recovery at 3 months, test AUC on the 26 scoring patients with an mRS value (`outputs/meeting-export/outcome_model_aggregate.json`):
- **Image volumes only:** 0.552 (95% CI 0.319 to 0.781)
- **Clinical only (NIHSS, age):** 0.764 (0.562 to 0.929)
- **Both:** 0.727 (0.482 to 0.935)

The image volumes added nothing measurable to the clinical values. All three intervals are wide.

This run read the mRS values of all 99 census cases, so any later recovery result on these 99 is not blind (`outputs/decisions_md_note.txt`).

## Evidence that it ran

- **Cells 2 to 9:** saved printed output with execution counts: configuration, Drive mount, versions, device check, the 69 / 30 split and the archive download.
- **Cells 10 to 17:** these have saved printed output but no execution counts in this copy. The output is time-stamped log lines through extraction, the feature cache, cross-validation, both final models, the analysis, the recovery model and the summary, ending at +147.5 minutes.
- **Run records:** `outputs/status_report.md` lists every stage as completed; `outputs/stage_done/` has one record per stage; `outputs/console_20260909T053021Z.log` is the full log.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_ambitious_sprint_v2.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/meeting-export/aggregate_results.json` | Segmentation results on the 30 scoring patients, settings and caveats |
| `outputs/meeting-export/outcome_model_aggregate.json` | Recovery model results for the three feature sets |
| `outputs/meeting-export/*.png`, `model1_feature_contributions.csv` | Dice histogram, Model 1 against Model 2, feature contributions |
| `outputs/pseudo_test_per_case.csv` | Each scoring patient: infarct volume, Dice and volume for both models, case summary |
| `outputs/dev_oof_tuned_per_case.csv` | Each development patient, scored by the fold model that did not see them |
| `outputs/outcome_*_per_patient.csv`, `outcome_dev_patient_table.csv` | Each patient's recovery-model inputs, mRS and predicted score |
| `outputs/decision_settings.json`, `normative_stats_all_dev.json` | Chosen cutoff and offset; reference values from development patients |
| `outputs/status.json`, `status_report.md`, `stage_done/`, `predictions_oof/*.done.json`, `console_*.log`, `versions_*.json`, `acquisition_attempts_*.json`, `cache_failures_*.json`, `outcome_schema_*.json` | Run records |
| `outputs/decisions_md_note.txt` | The run's own summary note |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out:
- **Model files:** the two fitted tree models (JSON, about 2.6 and 3.0 MB) and the three recovery models (`.joblib`).
- **Saved arrays:** per-patient predictions (99 `.npz`) and the training table (`.npz`).
- **The feature cache:** written to its own Drive folder, `feature-cache-2mm-v2` (99 `.npz`, about 632 MB). Caches are not admitted.
- **Three image panels** of individual patients' scans with their predictions (best, median and worst case): held back; patient images stay in Drive.
- **A second copy of the summary note** in `meeting-export/`, identical to the one included.

All are listed in `INVENTORY.csv`. The clinical tables the run copied (`PRIVATE-phenotype-raw`) are listed there too and not included; the same data is in the ISLES'24 release.

In Drive the run folder carries `_PRIVATE` in its name. The case IDs are the dataset's own public IDs. Per-patient tables, including the clinical values and mRS taken from the dataset, are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-AMB-01 to C-AMB-03 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 3 more files from this study's Drive folder (`isles-pilot/ambitious-sprint-v2-PRIVATE/`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/figures` | 3 |

File types: .png 3.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
