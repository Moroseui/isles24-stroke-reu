# Sprint 10 reproduction: re-running the tree versus U-Net comparison from its saved results (25 to 27 Sep 2026)

**Question:** Does the finished Sprint 10 comparison of the tree and the small U-Net give exactly the same tables when it is run again from the saved development results, after a repair to how the excluded case and the output names were recorded?

**How:** a written run specification (`outputs/SPEC.md`) fixed the inputs, the notebook code (by SHA-256) and what counts as the same result. An independent review approved it (`outputs/review.json`, verdict APPROVE). The notebook then rebuilt the comparison from the saved tree (Sprint 8) and U-Net (Sprint 9) predictions on the 99 development patients. Nothing was trained. A receipt compared the SHA-256 of each new table with the original comparison's table.

**Ran:** `Sprint10.ipynb`, run `sprint10-stepd-36abeade22783fdf`, on Colab, 27 Sep 2026. The receipt records Python 3.13.15 and `training_performed: false`. Runtime is not recorded in the receipt; the cell outputs show about 16 minutes up to the matched-amount step.

**Status:** reproduction check, development only. It makes no new claim about which model is better.

## Result

- **The five result tables reproduced byte for byte.** In `outputs/return/execution_receipt.json`, `actual_sha256` equals `baseline_sha256` for `all_percase.csv`, `summary_by_recipe.csv`, `paired_contrasts.csv`, `completion.csv` and `matched_amount_status.csv`. The included copies in `outputs/comparison/` have those same hashes. Only `comparison_reference.json` and `compatibility_report.json` differ, as the receipt's tolerance allows (time stamps and run identity).
- **The comparison itself** (`outputs/comparison/summary_by_recipe.csv`, 99 patients): tree reference `D_noslice_smoothed` mean Dice 0.206 (0.169 to 0.247); U-Net `U_base_smoothed` 0.204 (0.164 to 0.244).
- **Paired difference** (`outputs/comparison/paired_contrasts.csv`, row `U_base_smoothed` vs `D_noslice_smoothed`): Dice −0.0021 (−0.0189 to 0.0138) over 396 matched predictions; 46 patients better, 48 worse, 5 tied. The U-Net's median per-patient absolute volume error was 11.076 ml larger.

An earlier run of the same package on 25 Sep 2026 (`sprint10-stepd-a9123b81e3ef32ee`) also reproduced the same hashes; why the run was repeated is not recorded in the files read. A first attempt of run 36abeade stopped with a `BadZipFile` error in cell 6 and computed nothing. Both are listed in `INVENTORY.csv` as superseded.

## Evidence that it ran

- **Cell 6 to cell 11:** saved outputs show the compatibility check (Sprint 8 run 875c56c278 against Sprint 9 run 0a60362503, 10 identical partitions), "expected fold tables: 100 | complete 100", "matched-amount combinations: 50 paired of 50 expected; rows built: 990", and the list of written outputs.
- **Cell 14:** prints the path of the completed private return archive.
- **Receipt:** `outputs/return/execution_receipt.json` holds the spec and notebook-code hashes, `development_count` 99 and both hash sets; `outputs/return/started.json` records the start.

## Files

| File | What it is |
| --- | --- |
| `notebook/Sprint10.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/SPEC.md` | The run specification: inputs, code hash, tolerance |
| `outputs/review.json` | The independent review of the specification (verdict and reasons) |
| `outputs/manifest.json` | The package manifest: hashes of the spec, review, notebook and allowed files |
| `outputs/return/started.json`, `outputs/return/execution_receipt.json` | Start record and receipt with original and new hashes |
| `outputs/comparison/summary_by_recipe.csv` | Per-recipe Dice, lesion F1, precision, recall and volume errors |
| `outputs/comparison/paired_contrasts.csv` | Paired differences between recipes |
| `outputs/comparison/all_percase.csv` | Every patient, fold and recipe row |
| `outputs/comparison/completion.csv`, `matched_amount_status.csv` | Which fold tables and matched-amount pairs were complete |
| `outputs/comparison/comparison_reference.json`, `compatibility_report.json` | Run identity and the compatibility checks |
| `outputs/comparison/example_case_aliases.json` | Which case each "case 1" to "case 6" label in the figure is |
| `outputs/comparison/figures/example_maps_trees_vs_unet.png` | Example maps from the tree and the U-Net |
| `outputs/inputs/split_manifest.csv` | The private input that fixed the patient split: one row per training-release case with its `population` (`census` or `reserved`) |
| `outputs/inputs/excluded_cases.json` | The one excluded case |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256 |

In Drive the comparison files sit one folder deeper (`comparison/compare-875c56c278-0a60362503-48109e175649/`); the folder name was shortened here.

Left out: the `return/actual/` copies (byte-identical to `outputs/comparison/`), the `return/baseline/` copies (the original Sprint 10 comparison, which is its own study), and the return archive (archives are not admitted).

The two input files in `outputs/inputs/` come from the private Drive folder `sprint10-inputs-PRIVATE` and match the SHA-256 values the run binds (notebook cell 2). The development cohort is the `census` rows minus the excluded case (99). The 49 `reserved` cases were later divided into the interim test set (25) and the final test set (24); those two rosters can be read from the held-out checks' per-patient tables (`studies/2026-10-26_final-evaluation/outputs/per_patient.csv`, `studies/2026-12-01_reserve-check/outputs/segmentation/per_patient.csv`) and are bound by hash in their freeze records.

In Drive the alias file carries `_PRIVATE` in its name; the name here drops it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-S10R-01 to C-S10R-03 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 5 more files from this study's Drive folder (`isles-pilot/manual-step-d/`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/sprint10-stepd-36abeade22783fdf-attempt1-failed` | 1 |
| `drive-record/sprint10-stepd-a9123b81e3ef32ee` | 4 |

File types: .ipynb 2, .md 2, .json 1.

2 notebook(s) had the signed-in Colab account name and user ID removed from cell metadata, as for the other notebook snapshots; code and outputs are unchanged.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
