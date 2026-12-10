# Sprint 5: does a small 3D U-Net beat smoothing the tree's scores? (13 Sep 2026)

**Question:** Sprint 4 found that smoothing the tree's voxel scores by 2 mm raised Dice by removing scattered false detections. Does a small network that learns spatial context from the same cached features do better?

**How:**
- **S0, repairs without fitting:** the real training draws of sprint 3b were replayed and checked against the fold records, to settle whether small infarcts had too few sampled voxels. The declared gate for weighted sampling stayed closed.
- **S1, what smoothing changed:** raw and 2 mm smoothed scores of the tree compared on each patient: Dice, surface distance, pieces found and false pieces.
- **S2, weighted sampling:** to run only if S0's gate opened. Not run.
- **S3, network:** a small 3D U-Net (20 cached features plus the mask as 21 input channels, width 16, patches of 48 × 48 × 32 voxels at 2 mm). The number of epochs was chosen on an inner split of the development patients (55 training, 14 validation); the network was then retrained on all 69 for that many epochs and scored once on the 30. It marked voxels in three ways: its own expected volume, the tree's expected volume, and its own volume after 2 mm smoothing.

The reference ("incumbent") is sprint 4's tree with 2 mm smoothing.

**Ran:** `isles24_sprint5_learned_context_r1.ipynb` on a Colab GPU runtime (PyTorch on CUDA), 11.9 minutes.

**Patients:** as in sprints 3 to 4: 69 development patients and 30 scoring patients, seed 20260908; the 49 reserved cases were not read. The 30 scoring patients are not the interim test patients.

**Status:** exploratory, development only.

## Result

**Smoothing** (`outputs/meeting-export/S1_smoothing_evaluation.json`, 30 scoring patients): 2 mm smoothing cut the false pieces from 2,060 to 202 and the pieces found from 70 to 60 (of 334), and raised mean Dice from 0.194 to 0.215.

**Network training** (`outputs/S3_predictor.json`): best inner-validation Dice 0.224 at epoch 8, so the final network was trained for 8 epochs.

**Network on the 30 scoring patients** (`outputs/meeting-export/paired_comparison_vs_references.csv`):

| Network marking | Mean Dice | Median volume error | Paired Dice difference against the incumbent (95% CI) |
| --- | --- | --- | --- |
| Own expected volume | 0.220 | 38.6 ml | +0.005 (−0.024 to +0.035) |
| Tree's expected volume | 0.218 | 15.3 ml | +0.003 (−0.018 to +0.027) |
| Own volume, 2 mm smoothed | 0.226 | 38.6 ml | +0.011 (−0.016 to +0.043) |

The incumbent's mean Dice was 0.215. Every interval includes zero, and with its own volume the network's volume error was more than twice the incumbent's. The network did not beat smoothing.

## Evidence that it ran

- **Cells 2 to 14:** cells with code that runs have execution counts 1 to 13 and saved printed output: run directory, versions (PyTorch on CUDA), artifact checks, the S0 replay, the S1 comparison, the S2 gate message, the network's training curve and scores, and the summary table. Cells 5 to 8 only define functions.
- **Run records:** `outputs/status_report.md` lists every stage as completed in 11.9 minutes, with S2 recorded as not run because its gate was closed; `outputs/stage_done/` has one record per stage; `outputs/console_20260913T205846Z.log` is the full log; `outputs/input_manifest_*.json` lists the inputs and their hashes.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_sprint5_learned_context_r1.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/meeting-export/results_ledger.csv` | One row per variant, including reference rows copied from earlier sprints |
| `outputs/meeting-export/paired_comparison_vs_references.csv` | Each variant against the smoothed incumbent, the raw incumbent and the 9 Sep model |
| `outputs/meeting-export/paired_dice_vs_smoothed_incumbent.png` | The paired differences as a figure |
| `outputs/meeting-export/S1_smoothing_evaluation.json`, `outputs/S1_smoothing_per_case.csv` | Raw against smoothed scores, summarised and per patient |
| `outputs/meeting-export/sprint4_corrections.json` | Corrections to sprint 4's records |
| `outputs/S0_sampling_*.csv` | The replayed training draws and their check |
| `outputs/S3_predictor.json`, `S3_curve_inner.json`, `S3_curve_final.json` | Network settings, epoch choice and training curves |
| `outputs/S3_rank_prefix_diagnostic_test.csv` | Best reachable Dice from the network's ranking, per scoring patient |
| `outputs/percase/*.csv` | Each scoring patient's scores for each variant (6 files) |
| `outputs/status.json`, `status_report.md`, `stage_done/`, `console_*.log`, `input_manifest_*.json` | Run records |
| `outputs/decisions_md_note.txt` | The run's own summary note |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the network's weights and checkpoints (four `.pt` files, about 12.7 MB in total), its 30 saved score arrays (`.npz`), a contact sheet of individual patients' scans and predictions (held back; patient images stay in Drive), and a second copy of the summary note. All are listed in `INVENTORY.csv`.

In Drive the run folder carries `_PRIVATE` in its name. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-S5-01 to C-S5-03 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 1 more files from this study's Drive folder (`isles-pilot/sprint5-learned-context-r1-PRIVATE/`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/figures` | 1 |

File types: .png 1.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
