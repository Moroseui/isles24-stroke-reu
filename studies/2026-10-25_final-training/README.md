# Training the final models on all development patients (25 to 26 Oct 2026)

**Question:** Train the frozen final recipe's models on all 99 development patients, with records that let the later sealed interim-test evaluation (`studies/2026-10-26_final-evaluation/`) verify exactly which models it used.

**How:** two parts.
- **The six networks (E6):** A1, A1b, A1_multiwin, A1_histeq, A1_L and A1_bigspec, the membership frozen before any held-out data were opened. Each was trained with nnU-Net v2 (residual encoder plans, M size; L size for A1_L) for 250 epochs on all 99 development patients ("fold all"). A short smoke run of every member had to pass a gate first. The training ran in three parallel Colab sessions.
- **The tree:** the Sprint 8 XGBoost tree, refitted on all 99 development patients with the same code and settings.

**Ran:**
- `isles24_final_train_r1.ipynb`: the smoke runs for all six members and the smoke gate. It stops on purpose after the gate passes.
- `isles24_final_train_r1_session1_A1_L.ipynb`, `..._session2_A1_multiwin_A1_bigspec.ipynb`, `..._session3_A1_A1_histeq_A1b.ipynb`: the full training, on Colab A100-SXM4-80GB GPUs.
- `isles24_final_tree_r1.ipynb` (failed a check, see below) and `isles24_final_tree_r1b.ipynb` (the tree that was kept).

**Status:** final-run step. It trains; it does not evaluate. nnU-Net's own validation was skipped: with all patients in training it would be in-sample.

## Result

| Member | Stage time (min) | Median epoch (s) | Peak GPU memory (GB) | Final checkpoint SHA-256 |
| --- | --- | --- | --- | --- |
| A1 | 228.0 | 35.1 | 7.2 | 30d2a478… |
| A1b | 179.2 | 35.3 | 7.2 | 1c31840f… |
| A1_multiwin | 327.2 | 55.4 | 7.3 | e54d1eca… |
| A1_histeq | 194.5 | 35.2 | 7.2 | a7637554… |
| A1_L | 505.8 | 99.1 | 21.0 | 3ede97fe… |
| A1_bigspec | 207.2 | 40.6 | 7.2 | eb0cadc1… |

Stage times are from the session notebooks' printed output and include preparation; epoch times and memory are from each member's `qc/train_stats.json`; checksums are from `outputs/train/status/members_status.json`.

- **All six members passed.** Each logged 250 epochs with finite losses, and each passed a prediction-path check (`outputs/train/status/members_status.json`; session 3 ends "6 of 6 frozen members complete").
- **The tree:** fitted on 5,940,000 sampled voxels (163,712 infarct) from 99 patients. The code first retrained the earlier fold-0 tree exactly (largest difference 0). Model SHA-256 5d8d6fbe… (`outputs/tree/final_tree_receipt.json`).
- **The first tree build failed a check.** `isles24_final_tree_r1` stopped because the saved model, read back, differed from the in-memory predictions by up to 1.13e-06. r1b compared the read-back on the CPU, as the later evaluation scores it; CPU against GPU differed by at most 1.85e-06 (floating-point rounding), and its receipt records all checks passed.
- Software: nnunetv2 2.8.1, torch 2.11.0+cu130 (`fold_receipt.json` of each member). The session notebooks note that torch and CUDA differ from those of the earlier fold models.

## Evidence that it ran

- **`isles24_final_train_r1` cell 21:** saved output shows each member's smoke stage PASSED and "smoke gate passed", then the planned stop.
- **Session notebooks, cell 21:** each shows its members' full stage PASSED with elapsed minutes; **cell 23** prints the member status table.
- **Per member:** `run_manifest.json` (identity, channels, windows, the 99 training cases), `qc/preflight.json`, `qc/prediction_path_check.json`, `qc/train_stats.json`, `model_bundle/plans.json`, `model_bundle/fold_all/fold_receipt.json` (checkpoint SHA-256 and size, trainer, plans, dataset, time) and nnU-Net's own training log.
- **Tree:** r1b cell 3 ends with the saved model and normative-statistics checksums; `outputs/tree/final_tree_receipt.json` holds every check.

## Files

| File | What it is |
| --- | --- |
| `notebook/*.ipynb` | The six notebooks as they ran (account details removed; see MANIFEST.csv) |
| `outputs/train/<member>/` | For each of the six members: run manifest, command log, QC records, nnU-Net plans, fold receipt and training log |
| `outputs/train/stages/` | Each member's stage record, and the four smoke-gate records |
| `outputs/train/status/members_status.json` | Pass/fail, fingerprint and checkpoint SHA-256 of every member |
| `outputs/train/plans_handoff/A1_L_nnUNetResEncUNetLPlans.json` | The L-size plans file used for A1_L |
| `outputs/tree/final_tree_receipt.json` | The tree's settings, data identity, checks and model checksum |
| `outputs/tree/final_tree_normative.json` | The normative statistics the tree's features use |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the model checkpoints (about 814 MB each; 1.1 GB for A1_L) and the tree model file, the smoke-run folders, progress plots and overlay pictures, nnU-Net's console and debug files, dataset and fingerprint records, and duplicate checkpoint copies. Also left out are the final run's `identity_runs`, `freeze`, `rehearsal` and `predict` folders, which belong to the interim-test evaluation and its rehearsal. All are listed in `INVENTORY.csv`.

The notebooks' code names private Drive folders by path, and some notebook text names the person who approved the membership and the GPU time. These are paths and names only; nothing from those folders is in this repository.

The run manifests list the training cases by the dataset's own public IDs. Records derived from ISLES'24 are shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-FTR-01 to C-FTR-03 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 259 more files from this study's Drive folder (`isles-pilot/final-run-PRIVATE/`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/freeze` | 1 |
| `drive-record/rehearsal` | 2 |
| `drive-record/train` | 256 |

File types: .json 130, .png 54, .log 50, .txt 24, .csv 1.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
