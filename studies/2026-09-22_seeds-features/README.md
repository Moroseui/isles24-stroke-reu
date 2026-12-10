# Tree recipes with repeated training seeds and patient-level clinical information (22 Sep 2026)

**Question:** Under the rotated protocol, how much do the top tree recipes vary with the training seed, and does patient-level clinical information (admission details or the post-treatment reperfusion grade) help the tree, either as extra inputs or by setting how much tissue to mark?

**How:** all 99 development patients; 5 patient-level folds per shuffle, 2 shuffles (101, 202), each fold trained with 2 training seeds. Partitions depend only on the shuffle and fold, so the seed comparison measures training randomness alone. Every recipe in a fold sees the same training patients and is scored on the same held-out patients; choices are made inside the training fold.
- **Part 1:** B (natural sampling, score-sum amount), C (B without slice position), D (C with smoothing; the reference), and E (D trained on every eligible voxel instead of 60,000 sampled rows; training seed 1 only).
- **Part 2:** F adds the baseline clinical fields (age, sex, admission NIHSS) as constant inputs; G adds the post-intervention fields (reperfusion grade, recorded for 68 of 99 patients, and its recorded indicator); H adds both. I, J and K keep D's scores and ranking and change only the amount, through a ridge model on volumes: K uses the estimated volume alone (control), I adds baseline fields, J adds both groups.

Outcome-like fields (mRS at any time, NIHSS at 24 h and discharge) were excluded as inputs. No onset-to-imaging time or treatment flags were available.

**Ran:** `isles24_sprint8_r4_seeds_and_features.ipynb` on a Colab GPU runtime (XGBoost on CUDA), run `run-875c56c278`. A first session with revision r3 started the run at 06:18 UTC and stopped after six part-1 folds, when its validator rejected a valid fold file. r4 (session 06:39 UTC) continued the same run directory with an identical scientific configuration, reused the six validated folds and finished in 82 minutes.

**Patients:** the 99 development patients, each scored 4 times per recipe (2 shuffles × 2 seeds; E twice). The interim-test and final test patients were never read.

**Status:** exploratory, development only.

## Result

Mean Dice over 99 patients (`outputs/meeting-export/summary_by_recipe.csv`):

| Recipe | Mean Dice (95% CI) |
| --- | --- |
| D (reference) | 0.206 (0.169 to 0.247) |
| E (every voxel) | 0.206 (0.167 to 0.246) |
| G (+ post-intervention) | 0.205 (0.167 to 0.244) |
| H (+ both) | 0.194 (0.159 to 0.228) |
| F (+ baseline clinical) | 0.188 (0.153 to 0.225) |
| C | 0.183 (0.149 to 0.218) |
| B | 0.177 (0.143 to 0.213) |
| K (amount from volume only) | 0.177 (0.142 to 0.214) |
| I (amount + baseline clinical) | 0.175 (0.143 to 0.214) |
| J (amount + both) | 0.173 (0.139 to 0.208) |

Paired against D (`outputs/meeting-export/paired_vs_D.csv`):
- **No clinical arm beat D.** F − D −0.018 (−0.037 to +0.002); G − D −0.001 (−0.010 to +0.008); H − D −0.011 (−0.030 to +0.007).
- **Re-setting the amount made things worse:** K − D −0.029 (−0.041 to −0.017), with I and J similar. Against the volume-only control K, the clinical amount models gave nothing extra (I − K −0.002, −0.009 to +0.005; `paired_contrasts.csv`).
- **Smoothing mattered:** C − D −0.023 (−0.030 to −0.016). Training on every voxel (E) changed nothing: +0.000 (−0.001 to +0.002).
- **Training seed barely mattered:** within a shuffle, D's mean Dice was 0.208 and 0.207 (shuffle 101) and 0.204 and 0.204 (shuffle 202) for the two seeds (`dice_by_shuffle_and_seed.csv`).
- F, H, I, J and K marked less tissue than D (median signed volume error between −1.4 and −0.1 ml, against +8.3 ml for D; G +5.2 ml), without better overlap.
- Patients from centre 2 scored higher than those from centre 1 for every recipe (`by_center.csv`; 67 and 31 patients, one without a recorded centre).

## Evidence that it ran

- **Saved cell outputs (r4):** cell 6 the clinical field mapping and parse counts; cell 8 the continuation of `run-875c56c278` ("scientific configuration identical; code identity now sprint8-r4"); cells 14 and 16 one line per fold, seed and part with each recipe's Dice, ending "part 2 complete"; cell 18 the summary tables; cell 20 the saved figures.
- **Completion:** `outputs/meeting-export/completion.csv` lists 50 planned part/shuffle/fold/seed combinations, all complete.
- **Records:** `outputs/run_manifest.json`, `outputs/partitions.json` and the two execution records (`execution_20260922_061808.json` from the r3 session, `execution_20260922_063920.json` from r4, which records `continued_from`). `outputs/console.log` holds both sessions' lines.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_sprint8_r4_seeds_and_features.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/meeting-export/summary_by_recipe.csv` | Per recipe: Dice, precision, recall, volume errors, lesion-wise F1, surface distance and AUROC, with intervals |
| `outputs/meeting-export/paired_vs_D.csv`, `paired_contrasts.csv` | Paired differences against D and between clinical arms |
| `outputs/meeting-export/dice_by_shuffle_and_seed.csv` | Mean Dice per recipe, shuffle and training seed |
| `outputs/meeting-export/by_center.csv` | Mean Dice and volume error by centre |
| `outputs/meeting-export/completion.csv` | Every planned combination and its status |
| `outputs/meeting-export/volume_pred_vs_true.csv`, `figures/volume_pred_vs_true.png` | Predicted against true infarct volume |
| `outputs/meeting-export/figures/example_maps_all_arms.png`, `example_maps_meeting.png` | Example held-out maps (patients aliased) |
| `outputs/all_percase.csv` | Every held-out prediction with its scores |
| `outputs/clinical_field_summary.csv` | Count, mean and spread of each clinical input over the 99 patients |
| `outputs/folds/part1E_*.rows.json` | The training-row record of each E fold |
| `outputs/part2_arms.json`, `run_manifest.json`, `partitions.json`, `execution_*.json` | Arms and fields, the run's configuration, the partitions and the two sessions' records |
| `outputs/example_case_aliases.json` | The key from figure aliases to case IDs |
| `outputs/console.log` | Both sessions' console logs |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the 50 per-fold tables (`folds/*.csv`), whose rows are all in `all_percase.csv`; the saved held-out masks (`masks/`) and D's saved scores (`dscores/`), which are `.npz` arrays and stay in Drive. All are listed in `INVENTORY.csv`. The r3 notebook is listed there as superseded.

In Drive the per-patient files carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-case tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-SEED-01 to C-SEED-04 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 1 more files from this study's Drive folder (`Colab Notebooks`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/colab-notebooks` | 1 |

File types: .ipynb 1.

1 notebook(s) had the signed-in Colab account name and user ID removed from cell metadata, as for the other notebook snapshots; code and outputs are unchanged.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
