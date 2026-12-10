# Per-patient normalization for the tree: is the small gain stable, and which design choices matter? (26 Sep 2026)

**Question:** In the tree ablations (`studies/2026-09-25_tree-cta-ablations/`), giving the tree each patient's CBF, CBV, Tmax and plain-CT values as robust z-scores against that patient's own reference tissue (`T_pnorm`) was the only added input that helped, by a small margin. Does that gain hold across other split arrangements and training seeds, and which design choices matter?

**How:** on the same 99 development patients:
- **Primary (prespecified):** `T_pnorm` minus the reference tree `T_ref`, Dice, pooled over 5 split arrangements (shuffles 101 to 505) × 3 training seeds = 15 matched predictions per patient. The stated stability criterion: the pooled interval excludes zero and the mean difference is positive in at least 4 of the 5 arrangements.
- **Exploratory:** 23 variants, each changing one thing (reference tissue, form of the normalization, validity masks, scope, leave-one-channel-out, single channels, local and site normalization, an added MTT channel), on the 5 arrangements with training seed 1.
- **Frozen selection rule** for later use on reserved patients: a variant replaces `T_pnorm` only if its pooled gain over `T_pnorm` is positive and positive in all 5 arrangements (`outputs/run-ba04ab0db0/export/selected_for_reserved.json`).

The notebook says plainly that more splits and seeds add predictions, not patients, and that the normalization idea was chosen after seeing these patients' results.

**Ran:** `isles24_sprint12b_normalization_study.ipynb` on Colab with a GPU, run `run-ba04ab0db0`, 26 Sep 2026, about 440 minutes (`outputs/run-ba04ab0db0/console.log`).

**Status:** exploratory, development (a robustness analysis, not a confirmation). No reserved patients were read.

## Result

- **Primary robustness analysis** (cell 20 output; not written to a CSV): `T_pnorm` − `T_ref` pooled per-patient mean difference +0.008 (+0.000 to +0.015), 55 better / 37 worse / 7 tied; positive in 5 of 5 arrangements and for each of the 3 seeds; stability criterion printed as MET.
- **Seed-1 summary** (`outputs/run-ba04ab0db0/export/summary_by_arm_seed1.csv`, 99 patients, 5 arrangements): `T_ref` Dice 0.205 (0.167–0.244); `T_pnorm` 0.212 (0.175–0.251); best variant `T_pnorm_mtt` (adds MTT) 0.218 (0.181–0.258). All 25 arms lie between 0.203 and 0.218.
- **Seed-1 paired differences** (`outputs/run-ba04ab0db0/export/exploratory_contrasts_seed1.csv`): `T_pnorm` − `T_ref` +0.007 (+0.000 to +0.014), positive in 5 of 5 arrangements; `T_pnorm_mtt` − `T_pnorm` +0.006 (+0.002 to +0.011), 5 of 5.
- **Selection** (`selected_for_reserved.json`): default `T_pnorm`; selected `T_pnorm_mtt` (marked exploration-selected); qualifying variants `T_pnorm_mtt`, `T_prank`, `T_pnorm_contra`; reproduction checks passed. This only fixes what would be tried on reserved patients later; this run did not use them.

The gain is small (under 0.02 Dice) and its intervals sit at or just above zero.

## Evidence that it ran

- **Cells 2 to 20:** saved outputs show the 99 development patients, feature checks, one line per fold-run, "all planned combinations run", the primary robustness lines, the frozen selection and the export path. Cells 18 and 20 have saved outputs but no execution count in the saved notebook; it is unclear why.
- **Reproduction checks:** `console.log` ends with `T_pnorm` matching tree r9 exactly on every fold of shuffle 202 (largest per-patient Dice difference 0.0000).
- **Run records:** `export/completion.csv` marks all 75 fold-runs complete; `export/run_reference.json` (fingerprint ba04ab0db0) and `run_manifest.json`.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_sprint12b_normalization_study.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/run-ba04ab0db0/export/summary_by_arm_seed1.csv` | Per-arm Dice, lesion F1 and volume error, seed 1 |
| `outputs/run-ba04ab0db0/export/exploratory_contrasts_seed1.csv` | Paired differences, seed 1, with arrangements positive |
| `outputs/run-ba04ab0db0/export/selected_for_reserved.json` | The frozen selection and its rule |
| `outputs/run-ba04ab0db0/export/field_inventory_aggregate.csv`, `completion.csv`, `run_reference.json` | Clinical-field inventory (the same checks as the tree ablations), completion, identity |
| `outputs/run-ba04ab0db0/all_percase.csv` | Every patient, fold-run and arm row |
| `outputs/run-ba04ab0db0/expanded_selection.json`, `partitions.json` | Field selection per fold; the fold partitions |
| `outputs/run-ba04ab0db0/qc/` | Normalization records per patient and variant, site contributions on the first fold, feature summary, 3 feature pictures |
| `outputs/run-ba04ab0db0/console.log`, `run_manifest.json` | The run's log and manifest |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256 |

Left out: 233 predicted-mask arrays and 150 per-fold tables and records (`folds/`, `meta/`); `all_percase.csv` and the exports summarise them. Each group is a row in `INVENTORY.csv`.

In Drive the folder carries `_PRIVATE` in its name; file names here are unchanged. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-NRM-01 to C-NRM-03 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 150 more files from this study's Drive folder (`isles-pilot/sprint12b-normalization-PRIVATE/`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/run-ba04ab0db0` | 150 |

File types: .csv 75, .json 75.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
