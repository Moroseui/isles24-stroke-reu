# Does more admission-time clinical information help the tree? (23 Sep 2026)

**Question:** The tree study (`studies/2026-09-22_seeds-features/`) tested only age, sex and admission NIHSS, plus the post-treatment reperfusion grade. Do the other admission-time fields in the clinical files (medical history, medication, laboratory values, wake-up and in-house stroke, referral) help the tree place the infarct?

**How:** three tree arms on the same patients, partitions (checked identical to the tree study for all 10 shuffle/fold pairs) and training seed 1:
- **T_ref:** the 20 imaging features only (the same recipe as the reference tree D).
- **T_adm:** plus age, sex and admission NIHSS (the same recipe as the tree study's F).
- **T_exp:** plus every expanded admission-time field that passed inclusion rules fixed in advance and applied inside each training partition: at least 50% readable, at least two values, at least 5 patients in the smaller group of a yes/no field, at most 10% unreadable, and missingness that does not track the hospital.

The post-treatment reperfusion grade, the centre, the timings after the scan and every follow-up outcome were kept out as inputs.

**Ran:** `isles24_sprint11_expanded_clinical_trees.ipynb` on a Colab GPU runtime (XGBoost on CUDA), run `run-be2a3b7cb2`, 22 minutes. A last cell drew comparison maps from the saved masks.

**Patients:** the 99 development patients, each scored twice per arm (2 shuffles, 1 seed). The interim-test and final test patients were never read.

**Status:** exploratory, development only.

## Result

Mean Dice over 99 patients (`outputs/export/summary_by_arm.csv`):

| Arm | Clinical columns per fold | Mean Dice (95% CI) | Median signed volume error (ml) |
| --- | --- | --- | --- |
| T_ref | 0 | 0.206 (0.166 to 0.246) | +8.3 |
| T_adm | 3 | 0.189 (0.154 to 0.225) | −1.1 |
| T_exp | 13 to 14 | 0.179 (0.146 to 0.214) | −1.2 |

Paired differences (`outputs/export/paired_contrasts.csv`):
- **More clinical information made the tree worse:** T_exp − T_ref −0.027 (95% −0.050 to −0.005); 43 patients better, 50 worse, 6 tied.
- T_adm − T_ref −0.017 (−0.036 to +0.003); T_exp − T_adm −0.011 (−0.026 to +0.004).
- As in the tree study, the clinical arms marked less tissue than the imaging-only tree, without better overlap.
- **Which fields were used** (`outputs/expanded_selection.json`): ten fields passed in every fold (hypertension, diabetes, atrial fibrillation, anticoagulation, wake-up stroke, hyperlipidaemia, lipid-lowering drugs, PAIs, referral, glucose). CRP, INR, leucocytes and premorbid and admission mRS were excluded in every fold because their missingness tracked the centre; in-house stroke passed in 2 folds.
- **What the expanded tree leaned on** (`outputs/export/field_reliance_T_exp.csv`): age, glucose and admission NIHSS carried the largest contributions.

## Evidence that it ran

- **Saved cell outputs:** cell 8 prints the run fingerprint, "partitions identical to Sprint 8 for all 10 shuffle/fold pairs" and the field selection per fold; cell 14 one line per fold with each arm's Dice, ending "all planned combinations run"; cell 16 "Completion: 10 of 10 planned combinations complete", the tables above and a consistency check: T_ref and T_adm reproduce the tree study's D and F on the 198 matched seed-1 predictions (mean Dice 0.206 vs 0.206 and 0.189 vs 0.189; largest per-patient difference 0.000).
- **Cell 17:** the maps, with "Sprint 11 reference-tree masks identical to Sprint 8's for the patients shown: True".
- **Records:** `outputs/export/completion.csv` (10 of 10 complete), `outputs/export/run_reference.json` (`"complete": true`), the per-fold `outputs/meta/*.json`, `run_manifest.json`, `partitions.json` and `console.log`.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_sprint11_expanded_clinical_trees.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/export/summary_by_arm.csv` | Per arm: Dice, lesion F1, volume errors, precision and recall with intervals |
| `outputs/export/paired_contrasts.csv` | The three paired comparisons |
| `outputs/export/field_reliance_T_adm.csv`, `field_reliance_T_exp.csv` | How much each clinical field contributed to the trees' outputs |
| `outputs/export/field_inventory_aggregate.csv` | Descriptive inventory of every candidate field over the 99 patients (aggregates only) |
| `outputs/export/completion.csv`, `run_reference.json` | Planned combinations and the run's summary record |
| `outputs/expanded_selection.json` | The fields chosen and excluded (with reasons) in each fold |
| `outputs/all_percase.csv` | Every held-out prediction with its scores |
| `outputs/meta/meta_*.json` | Per-fold records |
| `outputs/run_manifest.json`, `partitions.json`, `console.log` | The run's configuration, partitions and console log |
| `outputs/figures/s11_*.png` | Maps of T_ref, T_adm and T_exp on the deck patients (patients aliased) |
| `outputs/figures/aliases.json` | The key from figure aliases to case IDs |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the 10 per-fold tables (`folds/*.csv`), whose rows are all in `all_percase.csv`; the 30 saved tree models (`models/*.ubj`, about 1.6 MB each); and the saved held-out masks (`masks/`, `.npz`). All are listed in `INVENTORY.csv`.

The maps in `outputs/figures/` were written by this notebook's cell 17 into the Drive folder `maps-all-models-PRIVATE/sprint11/`, not into this run's folder.

In Drive the folder names and the alias key carry `_PRIVATE`; the names here drop it. The case IDs are the dataset's own public IDs. Per-case tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-XCLIN-01 to C-XCLIN-03 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 1 more files from this study's Drive folder (`Colab Notebooks`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/colab-notebooks` | 1 |

File types: .ipynb 1.

1 notebook(s) had the signed-in Colab account name and user ID removed from cell metadata, as for the other notebook snapshots; code and outputs are unchanged.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
