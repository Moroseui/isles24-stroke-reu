# Sprint 13b screen: input and network variants of the A1 nnU-Net on folds 0 and 1 (16 to 25 Oct 2026)

**Question:** Does any of several changes to the A1 nnU-Net (more CT windows, histogram equalisation, a larger network, a larger receptive field, an occlusion-distance channel) raise Dice enough over A1 to be worth a full five-fold run?

**How:** each variant ("arm") was trained with nnU-Net on folds 0 and 1 of the development patients (40 held-out patients in all), after a 12-patient smoke run that had to pass a gate (recovery from a killed run, finite losses, plans imported). An exact repeat of A1 (`A1_repeat`) was trained the same way, so that each arm could be compared both with the repeat and with the original Sprint 12 A1 on the same patients. The decision rule was fixed before results (`decision-*.json`, `rule`): promote an arm only if it gains at least +0.02 Dice over A1_repeat and over A1, and is at least as good as both in each fold.

| Arm | Recipe | Full stage passed (UTC, `stages/<arm>.json`) |
| --- | --- | --- |
| A1_repeat | N13_cta_repeat | 16 Oct 2026, 23:51 |
| A1_multiwin | N13_cta_multiwindow | 17 Oct 2026, 03:06 |
| A1_histeq | N13_cta_window_histeq | 17 Oct 2026, 09:46 |
| A1_L | N13_cta_resencL | 17 Oct 2026, 18:51 |
| A1_bigspec | N13_cta_bigspec | 18 Oct 2026, 06:58 |
| A1_occdist | N13_cta_occprox | 25 Oct 2026, 08:05 |

**Ran:** a sequence of notebook revisions on Colab A100 runtimes (80 GB), all writing to the same run folder. `isles24_sprint13b_screen_r3c.ipynb` (in `notebook/`) is the last one: it found the earlier arms complete, ran the A1_occdist smoke and full stages (about 400 min, "stage A1_occdist full: PASSED") and wrote the final decision table. The earlier arms ran under revisions r2 and r3b, which are listed as superseded in `INVENTORY.csv`.

**Status:** exploratory screen, development (folds 0 and 1 only). The decision labels say explicitly that "do not promote" is not a finding that an idea cannot help.

## Result

Final decision table, `outputs/screen_decision/decision-20261025-080604.csv` (40 patients each):

| Arm | Dice gain vs A1_repeat (95%) | Dice gain vs Sprint 12 A1 (95%) | Better / worse vs A1 | Decision |
| --- | --- | --- | --- | --- |
| A1_multiwin | +0.0093 (−0.011 to +0.032) | +0.0129 (−0.009 to +0.036) | 18 / 15 | do not promote |
| A1_histeq | +0.0081 (−0.022 to +0.040) | +0.0117 (−0.019 to +0.051) | 15 / 18 | do not promote |
| A1_occdist | +0.0035 (−0.014 to +0.023) | +0.0071 (−0.014 to +0.030) | 17 / 14 | do not promote |
| A1_L | +0.0034 (−0.028 to +0.038) | +0.0071 (−0.025 to +0.041) | 15 / 17 | do not promote |
| A1_zscore | — | — | — | incomplete: no full-stage receipt |

- **No arm reached +0.02** against either reference; every interval includes zero. A1_multiwin and A1_histeq met only the third condition (at least as good as both references in each fold).
- **The repeat of A1 reproduced A1 closely:** fold means in the same table are 0.185 and 0.224 for A1_repeat against 0.178 and 0.223 for Sprint 12 A1 on folds 0 and 1. The decision record notes a software difference from the Sprint 12 run (torch 2.11.0+cu128 to +cu130, CUDA 12.8 to 13.0) for every arm (`decision-20261025-080604.json`, `information`).
- **A1_bigspec is missing from every decision table.** Its smoke gate and full stage both passed, and its own export (`outputs/A1_bigspec/export/paired_contrasts.csv`) gives −0.008 (−0.033 to +0.021) Dice against Sprint 12 A1 and −0.011 (−0.041 to +0.017) against A1_repeat. Why it was left out of the decision tables is not recorded in the included files.
- The six decision tables in `outputs/screen_decision/` are successive versions written as arms finished (16 to 25 Oct); the last one supersedes the others.

## Evidence that it ran

- **Stage receipts:** `outputs/stages/` holds a smoke receipt, a smoke-gate record and a full-stage receipt for each of the six arms, each with `passed` true and a UTC time; the full-stage receipts also name the GPU.
- **Notebook output:** r3c's saved output shows the A1_occdist smoke gate passing, the full stage's matched comparisons, "stage A1_occdist full: PASSED" at 399.6 min, "all stages complete", and the printed decision table that was saved as `decision-20261025-080604.csv`. It prints aggregates only, with no patient rows.
- **Per-arm exports:** each arm's `per_patient.csv` (40 rows) and `paired_contrasts.csv`.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_sprint13b_screen_r3c.ipynb` | The last notebook revision, as it ran (account details removed; see MANIFEST.csv) |
| `outputs/screen_decision/decision-*.csv`, `.json` | The decision table after each arm finished, with the rule and status |
| `outputs/stages/*.json` | Smoke, smoke-gate and full-stage receipts per arm |
| `outputs/A1_<arm>/export/per_patient.csv` | Per held-out patient: Dice, lesion F1, volumes, precision, recall |
| `outputs/A1_<arm>/export/paired_contrasts.csv` | The arm against each reference on the same 40 patients, with intervals |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the per-fold `N13_*.csv` tables (summarised by the per-arm exports), smoke-run exports, run manifests, source inventories, specialist and recovery checks, logs and training logs, nnU-Net working files and figures, checkpoints, and 286 preprocessed `.pkl` caches. All are listed in `INVENTORY.csv`.

The notebook's code names private Drive folders by path when it checks other runs' records. These are paths only; nothing from those folders is in this repository. The word "hard_mismatches" in the decision records refers to software mismatches, not to patients.

In Drive the run folder is `sprint13b-screen-PRIVATE`; the files here keep their own names. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-SCR-01 to C-SCR-03 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 397 more files from this study's Drive folder (`Colab Notebooks`, `isles-pilot/sprint13b-screen-PRIVATE/`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/A1_L` | 37 |
| `drive-record/A1_L-SMOKE` | 28 |
| `drive-record/A1_bigspec` | 38 |
| `drive-record/A1_bigspec-SMOKE` | 31 |
| `drive-record/A1_histeq` | 37 |
| `drive-record/A1_histeq-SMOKE` | 28 |
| `drive-record/A1_multiwin` | 37 |
| `drive-record/A1_multiwin-SMOKE` | 30 |
| `drive-record/A1_occdist` | 37 |
| `drive-record/A1_occdist-SMOKE` | 27 |
| `drive-record/A1_repeat` | 34 |
| `drive-record/A1_repeat-SMOKE` | 28 |
| `drive-record/colab-notebooks` | 3 |
| `drive-record/plans_handoff` | 2 |

File types: .json 202, .png 66, .txt 49, .log 48, .csv 29, .ipynb 3.

3 notebook(s) had the signed-in Colab account name and user ID removed from cell metadata, as for the other notebook snapshots; code and outputs are unchanged.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
