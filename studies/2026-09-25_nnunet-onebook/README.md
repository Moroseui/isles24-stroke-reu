# nnU-Net, first attempt in one notebook: smoke runs passed, the full run stopped at its input check (25 Sep 2026)

**Question:** Can one notebook train and score nnU-Net networks for three input sets on the 99 development patients: CT maps (plain CT plus the perfusion maps, `N_ct_maps`), CT maps plus the CT angiogram (`N_ct_maps_cta`), and follow-up MRI as a benchmark that is not a prediction (`N_mri_ceiling`)?

**How:** each input set ("arm") first ran a short smoke test: 12 patients, one fold, a 5-epoch trainer, scored on 4 patients. A gate then checked that every smoke run passed and projected the full run's time. Only after that would the full 5-fold runs start. Before training, each full run checks its inputs, including how much of each true infarct lies inside the brain mask.

**Ran:** `isles24_sprint12_nnunet_all_arms_r5.ipynb` on a Colab A100 runtime, 25 Sep 2026. Cells 4 to 18 wrote the pipeline; cell 20 ran the stages (cell numbers count from 0, all cells included).

**Status:** stopped before training, development only. The smoke numbers come from 4 patients and a 5-epoch network and are checks of the pipeline, not results. The full runs were redone in `studies/2026-09-26_nnunet-all-arms/`.

## Result

- **The smoke gate passed** (`outputs/stages/smoke_gate.json`): `passed: true` for `A1_ct_maps_cta`, `A0_ct_maps` and `C_mri_ceiling`. Projected full-run times: 12.38, 11.78 and 10.86 hours.
- **The first full run stopped at its input check.** `outputs/stages/A1_ct_maps_cta.json` has `passed: false` with the problem "input check before training: a true infarct lies mostly outside the brain mask (62% inside)". `outputs/A1_ct_maps_cta/console.log` shows "true infarct inside the brain mask: min 62.2% of its voxels, median 100.0%" over all 99 patients. Nothing was trained; the other full arms did not start.
- **Smoke checks** (4 patients each, `outputs/*-SMOKE/export/paired_contrasts.csv`): for example `N_ct_maps_cta` minus the reference tree, Dice −0.135 (−0.230 to −0.040). These only show that training, prediction and scoring ran end to end.

The next revision of the notebook (r8 and r9, in `studies/2026-09-26_nnunet-all-arms/`) reports the same 62.2% minimum but treats it as "reported only, not a rule", and the full runs went ahead. Whether that change was reviewed is not recorded in the files read.

## Evidence that it ran

- **Cell 20:** its saved output shows the smoke stages, the gate and the full-stage start, and ends with `RuntimeError: input check failed before training (A1_ct_maps_cta): ['a true infarct lies mostly outside the brain mask (62% inside)']; nothing was trained`.
- **Stage records:** `outputs/stages/*.json` record each stage's checks, fingerprint and time; `outputs/*-SMOKE/model_bundle/fold_0/fold_receipt.json` lists the smoke-scored patients; `outputs/*-SMOKE/qc/recovery_test.json` records a passed validation-only re-run of each smoke model.
- Cell 22 (combined results) has no saved output: it did not run.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_sprint12_nnunet_all_arms_r5.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/stages/smoke_gate.json` | The gate: which smoke runs passed, projected full-run hours |
| `outputs/stages/<arm>-SMOKE.json`, `outputs/stages/A1_ct_maps_cta.json` | Stage records: checks, fingerprint, environment, pass or fail |
| `outputs/<arm>-SMOKE/console.log`, `commands.log` | The smoke runs' logs and shell commands |
| `outputs/<arm>-SMOKE/export/per_patient.csv`, `paired_contrasts.csv`, `run_reference.json` | Smoke scores on 4 patients and their identity |
| `outputs/<arm>-SMOKE/qc/input_check.json`, `train_stats.json`, `recovery_test.json` | Input checks, training statistics, re-run check |
| `outputs/<arm>-SMOKE/model_bundle/fold_0/fold_receipt.json` | The smoke fold's scored patients and fingerprint |
| `outputs/A1_ct_maps_cta/console.log`, `commands.log`, `run_manifest.json`, `qc/input_check.json`, `qc/preflight.json` | The stopped full run: log, inputs and the failed check |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256 |

Left out: model checkpoints (.pth, about 0.8 GB each), prediction and validation arrays (npz, pkl, nii.gz), overlay pictures of single scans, nnU-Net's own checkpoint-folder records and logs, per-fold tables and masks, source inventories and plan hand-off files. Each group is a row in `INVENTORY.csv`.

In Drive the folder carries `_PRIVATE` in its name; file names here are unchanged. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-NOB-01 to C-NOB-02 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 63 more files from this study's Drive folder (`isles-pilot/sprint12-nnunet-onebook-PRIVATE/`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/A0_ct_maps-SMOKE` | 19 |
| `drive-record/A1_ct_maps_cta` | 4 |
| `drive-record/A1_ct_maps_cta-SMOKE` | 19 |
| `drive-record/C_mri_ceiling-SMOKE` | 19 |
| `drive-record/plans_handoff` | 2 |

File types: .json 30, .png 15, .txt 9, .log 6, .csv 3.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
