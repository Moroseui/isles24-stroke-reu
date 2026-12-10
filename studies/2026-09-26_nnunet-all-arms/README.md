# nnU-Net on the development patients: CT maps, plus angiogram, plus per-patient normalization, and a follow-up MRI benchmark (26 to 28 Sep 2026)

**Question:** Does a standard 3D segmentation network (nnU-Net) predict the follow-up infarct from admission CT better than the reference tree or the small image-only U-Net, and does adding the CT angiogram or per-patient normalization help it?

**How:** four nnU-Net arms, each trained from scratch with 5-fold cross-validation on the 99 development patients (split 101, 250 epochs per fold):
- **`A0_ct_maps` (`N_ct_maps`):** plain CT and the perfusion maps (CBF, CBV, MTT, Tmax).
- **`A1_ct_maps_cta` (`N_ct_maps_cta`):** the same plus the CT angiogram. Called "nnU-Net + CTA" in later studies.
- **`A1_pnorm_v2` (`N_ct_maps_cta_pnorm`):** the same, with the maps normalized against each patient's own reference tissue.
- **`C_mri_ceiling` (`N_mri_ceiling`):** follow-up MRI (DWI and ADC) as input. This is a benchmark for how well the network can draw the lesion when it is nearly visible, not a prediction.

Each arm first passed a short smoke run (12 patients, 5 epochs) and a smoke gate. Each fold's predictions were scored on its own held-out development patients and compared, patient by patient, with the reference tree (Sprint 8, seed 1) and the image-only U-Net (Sprint 9, seed 1).

**Ran:** `isles24_sprint12_nnunet_all_arms_r9.ipynb` on a Colab A100 runtime, 26 to 28 Sep 2026. Each fold took about 2.5 to 2.8 hours (`outputs/<arm>/console.log`). Two folds resumed after an interruption (A0 fold 3, C fold 1); the logs say so.

**Status:** exploratory, development. These are whole-pipeline comparisons: inputs, resolution, loss, architecture and the scored region all differ between nnU-Net and the tree.

## Result

Mean over 99 patients (`outputs/combined_by_model.csv`):

| Model | Dice (95% CI) | Lesion F1 | Abs. volume error, ml |
| --- | --- | --- | --- |
| nnU-Net, CT maps | 0.195 (0.149 to 0.242) | 0.077 | 6.9 |
| nnU-Net, CT maps + angiogram | 0.200 (0.153 to 0.247) | 0.081 | 9.0 |
| nnU-Net, + angiogram + normalization | 0.203 (0.156 to 0.248) | 0.088 | 8.4 |
| Reference tree (Sprint 8, seed 1) | 0.208 (0.169 to 0.248) | 0.109 | 16.4 |
| Image-only U-Net (Sprint 9, seed 1) | 0.194 (0.153 to 0.237) | 0.088 | 27.6 |
| Follow-up MRI benchmark (not a prediction) | 0.759 (0.719 to 0.797) | 0.650 | 1.4 |

Paired over 99 patients (`outputs/combined_paired_contrasts.csv`):
- **Angiogram effect** (primary): `N_ct_maps_cta` − `N_ct_maps` Dice 0.005 (−0.007 to 0.016), 40 better / 36 worse / 23 tied.
- **Normalization effect** (primary): `N_ct_maps_cta_pnorm` − `N_ct_maps_cta` 0.003 (−0.015 to 0.020).
- **Against the tree** (exploratory): `N_ct_maps_cta` − tree −0.008 (−0.032 to 0.014), 39 / 53 / 7.
- **Benchmark gap:** `N_mri_ceiling` − `N_ct_maps_cta` 0.560 (0.512 to 0.607), better for all 99.

None of the nnU-Net arms beat the reference tree on Dice; they made smaller volume errors. The follow-up MRI benchmark shows the network itself can draw infarcts well when the infarct is visible in the input.

The input check that stopped the first attempt (`studies/2026-09-25_nnunet-onebook/`) is reported here as information only: `outputs/stages/A1_ct_maps_cta.json` records `lesion_in_brain_min` 0.62 and `passed: true`.

## Evidence that it ran

- **Cells 4 to 18** wrote the pipeline (cell numbers count from 0, all cells included). **Cell 20** (driver) and **cell 22** (combined results) have saved outputs but no execution count in the saved notebook; it is unclear why. Cell 20's output ends "all stages complete"; cell 22's output is the combined table above and "All arms have validated results for every planned fold."
- **Stage records:** `outputs/stages/<arm>.json` for the four full arms record `passed: true`, folds 0 to 4 scored, finite losses, training statistics for all folds, GPU and package versions. `outputs/stages/smoke_gate.json` records the smoke gate.
- **Fold receipts:** `outputs/<arm>/model_bundle/fold_<k>/fold_receipt.json` list each fold's scored patients and the arm's fingerprint.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_sprint12_nnunet_all_arms_r9.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/combined_by_model.csv`, `outputs/combined_paired_contrasts.csv` | The combined results above |
| `outputs/<arm>/export/per_patient.csv` | Each patient's scores for that arm |
| `outputs/<arm>/export/paired_contrasts.csv`, `run_reference.json` | The arm's own paired comparisons and identity |
| `outputs/<arm>/console.log`, `commands.log`, `run_manifest.json` | The arm's log, shell commands and manifest |
| `outputs/<arm>/qc/input_check.json`, `preflight.json`, `train_stats.json` | Input checks, preflight and training statistics |
| `outputs/<arm>/model_bundle/fold_<k>/fold_receipt.json` | Each fold's scored patients |
| `outputs/stages/*.json` | Stage records for the smoke and full runs, and the smoke gate |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256 |

Left out: model checkpoints (.pth), prediction and validation arrays (npz, pkl, nii.gz), overlay pictures, nnU-Net's own training logs and progress plots (about 90 KB and 1 MB per fold; `console.log` summarises each fold), per-fold tables, source inventories, plan hand-offs, and the smoke runs' folders (their stage records are included). Each group is a row in `INVENTORY.csv`. An earlier smoke-only run of a first normalization version (`A1_pnorm`) passed its smoke stage but was replaced by `A1_pnorm_v2`; only its stage record is included. Revision r8 of the notebook ran the smoke stages and paused as planned; it is listed in `INVENTORY.csv`.

In Drive the folder carries `_PRIVATE` in its name; file names here are unchanged. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-NAA-01 to C-NAA-04 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 357 more files from this study's Drive folder (`Colab Notebooks`, `isles-pilot/sprint12-nnunet-r8-PRIVATE/`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/A0_ct_maps` | 59 |
| `drive-record/A0_ct_maps-SMOKE` | 23 |
| `drive-record/A1_ct_maps_cta` | 57 |
| `drive-record/A1_ct_maps_cta-SMOKE` | 23 |
| `drive-record/A1_pnorm-SMOKE` | 24 |
| `drive-record/A1_pnorm_v2` | 59 |
| `drive-record/A1_pnorm_v2-SMOKE` | 25 |
| `drive-record/C_mri_ceiling` | 59 |
| `drive-record/C_mri_ceiling-SMOKE` | 23 |
| `drive-record/colab-notebooks` | 2 |
| `drive-record/plans_handoff` | 3 |

File types: .json 149, .png 72, .txt 57, .log 42, .csv 35, .ipynb 2.

2 notebook(s) had the signed-in Colab account name and user ID removed from cell metadata, as for the other notebook snapshots; code and outputs are unchanged.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
