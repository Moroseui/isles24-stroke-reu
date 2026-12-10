# Tree ablations: angiogram, clinical fields, per-patient normalization, vessels and extent (25 to 26 Sep 2026)

**Question:** Does the reference tree (the gradient-boosted voxel classifier from Sprint 8) place the infarct better when it is given extra inputs: angiogram features, clinical fields, each patient's own baseline (per-patient normalization), Circle of Willis vessel features, or a measure of stroke extent?

**How:** 19 arms, all fitted in this one run on the 99 development patients with the same splits, seed and tree settings, so every comparison is like for like. `T_` arms add inputs to the voxel tree; `V_` arms change only the one-row-per-patient model that sets how much is marked. 5-fold cross-validation, repeated on two fixed shuffles (101 and 202), training seed 1. Clinical fields enter only if they pass fixed rules; follow-up outcomes, including later recovery scores, are excluded by design and never used as inputs. Five comparisons were named primary before the run; the rest are exploratory. The notebook's first cell has the full arm table.

**Ran:** `isles24_sprint12_trees_cta_ablations_r9.ipynb` on Colab with a GPU, run `run-40f10751f2`, 26 Sep 2026, about 112 minutes for the fits (`outputs/run-40f10751f2/console.log`).

**Status:** exploratory, development. Earlier revisions r5 and r6 stopped before training (an assertion on one patient's angiogram coverage, then a planned stop after the quality checks); their partial runs are listed in `INVENTORY.csv`.

## Result

Mean Dice over 99 patients (`outputs/run-40f10751f2/export/summary_by_arm.csv`): reference tree `T_ref` 0.206 (0.166–0.246); angiogram `T_cta` 0.206; per-patient normalization `T_pnorm` 0.214 (0.177–0.254); all clinical fields `T_exp` 0.179; Circle of Willis `T_cow` 0.183; everything together `T_combined` 0.178.

Primary comparisons, paired over 99 patients and 198 matched predictions (`outputs/run-40f10751f2/export/paired_contrasts.csv`):

| Comparison | Dice difference (95%) | Better / worse / tied |
| --- | --- | --- |
| T_cta − T_ref (angiogram) | −0.000 (−0.004 to 0.004) | 46 / 45 / 8 |
| T_exp − T_ref (clinical fields) | −0.027 (−0.050 to −0.005) | 43 / 50 / 6 |
| T_pnorm − T_ref (per-patient normalization) | 0.008 (0.000 to 0.016) | 57 / 35 / 7 |
| T_cow − T_ref (Circle of Willis) | −0.023 (−0.044 to −0.002) | 33 / 60 / 6 |
| V_extent − V_ref (stroke extent, volume model) | −0.000 (−0.006 to 0.006) | 37 / 46 / 16 |

- **The angiogram features added nothing measurable** to the tree, and **clinical fields and vessel features made Dice worse** on these 99 patients.
- **Per-patient normalization was the one small gain**; it was followed up in `studies/2026-09-26_normalization/`.
- **Hospital as an input (exploratory):** `T_centre` adds only the hospital label to the tree, as a control. It scored 0.211 (0.172–0.253), and `T_centre − T_ref` was +0.005 (−0.001 to 0.011), 50 better / 41 worse / 8 tied: inconclusive (`paired_contrasts.csv`, `summary_by_arm.csv`). The label was used in all 10 fold-runs (`field_reliance_T_centre.csv`).
- **The all-fields arm marked less:** median signed volume error 8.32 ml for `T_ref` against −1.18 ml for `T_exp`, with precision 0.258 against 0.304 and recall 0.261 against 0.198 (same file).

## Evidence that it ran

- **Cells 2 to 20** (execution counts 10 to 20): saved outputs show the 99 development patients, the clinical-field decisions, the feature checks, one line per fold with each arm's Dice, an early check that `T_ref` reproduced Sprint 8 on fold 1 (largest per-patient Dice difference 0.0000), "all planned combinations run", and the list of exports.
- **Run records:** `outputs/run-40f10751f2/run_manifest.json` and `export/run_reference.json` (fingerprint 40f10751f2, `complete: true`); `export/completion.csv` marks all 10 fold-runs complete.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_sprint12_trees_cta_ablations_r9.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/run-40f10751f2/export/summary_by_arm.csv` | Per-arm Dice, lesion F1, volume errors, precision, recall |
| `outputs/run-40f10751f2/export/paired_contrasts.csv` | Primary and exploratory paired differences |
| `outputs/run-40f10751f2/export/field_reliance_<arm>.csv` | How much each clinical or engineered input contributed, per arm |
| `outputs/run-40f10751f2/export/field_inventory_aggregate.csv` | Each clinical field: coverage, summary and whether it was used |
| `outputs/run-40f10751f2/export/completion.csv`, `run_reference.json` | Fold completion and run identity |
| `outputs/run-40f10751f2/all_percase.csv` | Every patient, fold-run and arm row |
| `outputs/run-40f10751f2/expanded_selection.json`, `partitions.json` | Which clinical fields each fold used; the fold partitions |
| `outputs/run-40f10751f2/qc/` | Angiogram coverage per patient, normalization statistics, feature summary, 6 feature pictures |
| `outputs/run-40f10751f2/console.log`, `run_manifest.json` | The run's log and manifest |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256 |

Left out: the 85 saved tree models, 266 predicted-mask arrays, and the per-fold tables and records (`folds/`, `meta/`, 20 files; `all_percase.csv` and the exports summarise them). Each group is a row in `INVENTORY.csv`. The notebook's code names private Drive folders by path, including the clinical-data folder it reads; nothing from those folders is in this repository beyond the aggregate field inventory.

In Drive the folder carries `_PRIVATE` in its name; file names here are unchanged. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-TCA-01 to C-TCA-05 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 33 more files from this study's Drive folder (`Colab Notebooks`, `isles-pilot/sprint12-trees-ablations-PRIVATE/`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/colab-notebooks` | 2 |
| `drive-record/run-40f10751f2` | 20 |
| `drive-record/run-4aed9a7b65` | 9 |
| `drive-record/run-c76cead247` | 2 |

File types: .json 13, .csv 11, .png 5, .log 2, .ipynb 2.

2 notebook(s) had the signed-in Colab account name and user ID removed from cell metadata, as for the other notebook snapshots; code and outputs are unchanged.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
