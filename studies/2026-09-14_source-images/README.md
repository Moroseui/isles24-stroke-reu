# Source images: nnU-Net on the perfusion maps (with and without CTA) against the tree reference (14 Sep 2026)

**Question:** Does a standard 3-D segmentation network (nnU-Net) trained on the source perfusion maps, with or without the CT angiogram, place the infarct better than the gradient-boosted tree trained on the cached 2 mm features?

**How:** one pipeline notebook with fingerprinted stages: environment, roster, data (restored from the validated Drive mirror made by `studies/2026-09-14_source-extract/`), quality control including SynthStrip brain masks, then four arms, all trained on the same 69 development-training patients and scored on the same 30 development-validation patients at the original NCCT resolution:
- **H_tree_2mm:** the frozen sprint 3b tree on 20 cached 2 mm features (the reference), raw and with 2 mm smoothing.
- **H1_tree_1mm:** the same tree recipe with features at 1 mm, smoothed. Its neighbourhood filters are set in voxels, so it is a higher-resolution recipe, not a pure resolution control.
- **R0_maps:** nnU-Net (residual-encoder plans, 3d_fullres, 250 epochs, one fold = the fixed 69 / 30 split) on CBF, CBV, MTT and Tmax.
- **R1_maps_cta:** the same with the CTA as a fifth channel. Its realised patch size differed from R0's, so the CTA was not the only change.

Each network was scored at argmax (probability above 0.5) and with probabilities smoothed 2 mm. Each tree scored the volume it predicted for itself (top-k voxels).

**Ran:** `isles24_sprint6_source_images_r7_recovery.ipynb` on a Colab A100 runtime, session 20260914T160907Z, 16:09 UTC on 14 Sep to 00:45 UTC on 15 Sep (516.6 minutes). R0 trained for 2.87 h and R1 for 2.7 h.

**Patients:** 69 development-training and 30 development-validation patients (the 99 development patients). The 25 interim test patients were fixed in the roster with labels locked and were not scored; the 24 final test patients were never referenced. One case was excluded (corrupt CBF member).

**Status:** exploratory, development only. The final stage did not run, as designed: "MODE is not FINAL_EVAL (test labels stay locked)". Three earlier revisions failed before training anything (see Evidence).

## Result

Mean Dice on the 30 development-validation patients (`outputs/meeting-export/development_comparison.csv`):

| Arm | Scoring | Mean Dice | Median signed volume error (ml) | Empty predictions |
| --- | --- | --- | --- | --- |
| H_tree_2mm (reference) | smoothed | 0.215 | +9.9 | 0 |
| H1_tree_1mm | smoothed | 0.211 | +8.2 | 0 |
| H_tree_2mm | raw | 0.194 | +9.8 | 0 |
| R1_maps_cta | argmax | 0.175 | −11.6 | 0 |
| R1_maps_cta | smoothed | 0.165 | −12.1 | 5 |
| R0_maps | argmax | 0.138 | −12.3 | 4 |
| R0_maps | smoothed | 0.124 | −13.0 | 8 |

- **The networks did not beat the tree.** Against the reference tree, R0 at argmax was −0.077 (95% −0.127 to −0.028; 6 patients better, 21 worse, 3 tied) and R1 at argmax −0.040 (−0.089 to +0.008; 10 / 18 / 2).
- **The trees over-marked and the networks under-marked:** the median signed volume error was positive for the trees and negative for both networks.
- **1 mm features did not help the tree:** H1_tree_1mm minus the reference was −0.004 (−0.022 to +0.012).
- **Smoothing helped the tree and hurt the networks.**
- The run froze a four-arm panel for a later interim-test evaluation (`outputs/frozen_final_panel.json`): H_tree_2mm smoothed, H1_tree_1mm smoothed, R0_maps argmax and R1_maps_cta argmax.

With 30 patients the intervals are wide; this is a development comparison, not a test.

## Evidence that it ran

- **Saved cell outputs:** cell 13 prints the restore from the mirror ("restored 1314 file(s) from the validated mirror"); cell 15 the 124 SynthStrip brain masks and the quality-control results; cells 17 and 19 the tree and network training and scoring lines; cell 21 the comparison table, which matches `development_comparison.csv`; cell 23 the final stage not run.
- **Stage records:** `outputs/stage_done/*.json` hold each stage's fingerprint, time, inputs and output hashes; `outputs/status_report.md` shows every development stage completed.
- **Network training:** the nnU-Net training logs and progress plots for both networks (`outputs/R*_checkpoints/*/training_log_*.txt`, `progress.png`) run to epoch 250; the training records give the durable checkpoint times.
- **Earlier failed attempts, kept as logs:** r3 (`outputs/console_20260914T065022Z.log`) wrote only its start line; r5 is its own study (`studies/2026-09-14_source-extract/`); r6 (`outputs/console_20260914T150936Z.log`, `outputs/run_history/20260914T160907Z/`) failed the geometry gate on one volume (the `cow` volume of sub-stroke0016, whose extent differs from its NCCT). r7 recorded that case as a metadata-only exception and continued.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_sprint6_source_images_r7_recovery.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/meeting-export/development_comparison.csv` | The seven arm/scoring rows on the 30 patients, with paired differences against R0 and against the reference tree |
| `outputs/meeting-export/results_ledger.csv` | The same rows with each arm's training regime, decision rule, features and intervals |
| `outputs/meeting-export/paired_dice_vs_tree_reference.png` | Paired per-patient Dice against the reference tree |
| `outputs/percase/*.csv` | Each development-validation patient's Dice, volumes and official metrics, one file per arm and scoring |
| `outputs/frozen_final_panel.json` | The four arms frozen for a later interim-test evaluation, with their bindings |
| `outputs/cohort_amendment.md`, `outputs/roster.json` | The patient roles and the roster |
| `outputs/decisions_md_note.txt` | The run's one-paragraph summary for the decision log |
| `outputs/status.json`, `outputs/status_report.md`, `outputs/stage_done/*.json`, `outputs/config_frozen.json` | Run status, per-stage records and the frozen configuration |
| `outputs/extracted_paths.json` | The data stage's record: route (mirror), archive inventory and each patient's file paths |
| `outputs/qc/*` | Geometry report, brain-mask provenance and lesion coverage, DWI label quality, label audit, nnU-Net smoke test log and record |
| `outputs/H1_predictor.json` | The 1 mm tree's predictor settings |
| `outputs/R0_maps_*`, `outputs/R1_maps_cta_*` | Each network's nnU-Net log, training record, training log, progress plot, plans, dataset description and fingerprint, debug record and identity |
| `outputs/console_*.log`, `outputs/environment_*.json`, `outputs/environment_commands_*.log` | Console logs and environment records of r7 and of the failed r3 and r6 attempts |
| `outputs/run_history/20260914T160907Z/` | r6's status and geometry report, archived when r7 started |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the network checkpoints (`.pth` and `.pth.prev`, about 814 MB each), the saved development-validation probabilities (`.npz`, one per patient and network), the 1 mm tree model (`H1_tree_1mm_model.json`, 2.45 MB), and byte-identical copies (three files in `meeting-export/`, the `bundle_identity.json` files and the model bundles' `identity.json` and `fold_0/debug.json`). All are listed in `INVENTORY.csv`. The r5 run records from the same Drive folder are in `studies/2026-09-14_source-extract/`.

`decisions_md_note.txt` calls this run "sprint 6 r6"; it was written by the r7 session (20260914T160907Z), the one that ran every stage.

In Drive the folder name carries `_PRIVATE`. The case IDs are the dataset's own public IDs. Per-case tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-SRCI-01 to C-SRCI-04 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 2 more files from this study's Drive folder (`Colab Notebooks`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/colab-notebooks` | 2 |

File types: .ipynb 2.

2 notebook(s) had the signed-in Colab account name and user ID removed from cell metadata, as for the other notebook snapshots; code and outputs are unchanged.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
