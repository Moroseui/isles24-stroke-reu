# Do the tree and nnU-Net find different parts of the infarct, and does combining them help? (5 Oct 2026)

**Question:** The tree finds more of the infarct; nnU-Net + CTA marks less but more precisely. Do the two models find different infarct voxels, and does a simple combination of their probabilities, or a different rule for how much to mark, improve Dice on the 99 development patients?

**How:** post-processing of saved predictions only; nothing was retrained. Inputs: the tree (Sprint 8, seed 1), the small U-Net (Sprint 9, seed 1) and nnU-Net + CTA (Sprint 12 `A1_ct_maps_cta`, its fold-model probabilities resampled to the 2 mm grid). 15 rules were scored, among them a "self-volume" rule (mark the top voxels, as many as the summed probabilities say), an equal-weight average of the tree and nnU-Net probabilities, union and intersection of the reported masks, and combinations tuned on the other four folds. Two primary comparisons were fixed in advance (`outputs/sprint13a_provenance.json`):
- **P1:** nnU-Net + CTA with the self-volume rule, minus nnU-Net + CTA as reported.
- **P2:** the average of tree and nnU-Net with the self-volume rule, minus nnU-Net + CTA as reported.

**Ran:** `isles24_sprint13a_precision_recall_complementarity_r4.ipynb` on Colab, 5 Oct 2026, 632 s (last cell's output). Revision r3 stopped at one of its own checks and is listed in `INVENTORY.csv`.

**Status:** exploratory, development. The tuned rows are exploratory too: the models behind those predictions were trained partly on the scored fold's patients.

## Result

- **The models overlap but are not the same** (`outputs/sprint13a_complementarity.csv`, tree against nnU-Net + CTA): share of true infarct voxels found by both 0.12, by the tree only 0.145, by nnU-Net only 0.064, by neither 0.671. Spearman correlation of per-patient Dice 0.81.
- **P1, rule only** (`outputs/sprint13a_paired.csv`): +0.003 Dice (95%: +0.002 to +0.004), 48 better / 21 worse / 30 tied. A real but very small change.
- **P2, average of tree and nnU-Net** (same file): +0.028 Dice (95%: +0.016 to +0.041; 97.5%: +0.015 to +0.042), 62 better / 29 worse / 8 tied. Precision fell by 0.049 and recall rose by 0.067.
- **Means** (`outputs/sprint13a_methods.csv`): nnU-Net + CTA as reported 0.200 (0.155 to 0.247); average tree + nnU-Net, self-volume 0.228 (0.184 to 0.272); tuned combination 0.230 (0.185 to 0.276); picking the better model per patient using the true infarct (not achievable, a reference only) 0.246 (0.203 to 0.294).

Combining the two models' probabilities gave a larger gain than changing the marking rule. The diagnostics study (`studies/2026-10-07_diagnostics/`) asks whether this gain is about placing the infarct better or about marking a different amount.

## Evidence that it ran

- **The four code cells** (execution counts 1 to 4, no errors): the second shows a startup check of 613 saved files for 99 patients, nnU-Net probabilities for 99 of 99 patients (all reused from the probability cache) and the reported masks matched to the saved rows; the third prints the tuned choices; the fourth prints every check, including "tuning: grid Dice equals the fixed method's Dice: 396 passed, 0 failed", and ends "done (sprint13a-complementarity-r4)".
- **Checks file:** `outputs/sprint13a_validation_summary.json` has `all_checks_passed: true` and notebook version `sprint13a-complementarity-r4`.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_sprint13a_precision_recall_complementarity_r4.ipynb` | The notebook as it ran (account details removed; renamed, see MANIFEST.csv) |
| `outputs/sprint13a_methods.csv` | Each of the 15 rules: mean Dice, precision, recall, lesion F1, volume errors, empty predictions |
| `outputs/sprint13a_paired.csv` | Primary and exploratory paired differences |
| `outputs/sprint13a_complementarity.csv` | Overlap of what each pair of models finds |
| `outputs/sprint13a_tuned_choices.csv` | The weight and rule each tuned method chose per fold |
| `outputs/sprint13a_per_patient.csv` | Every patient and rule |
| `outputs/sprint13a_provenance.json`, `sprint13a_validation_summary.json` | Inputs, primary comparisons, and the checks passed |
| `outputs/sprint13a_precision_recall.png`, `sprint13a_dice_tree_vs_nnunet.png` | Precision against recall for each rule; per-patient Dice, tree against nnU-Net |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256 |

Left out: the cache of nnU-Net probabilities on the 2 mm grid (117 compressed arrays, per-voxel values) and the share archive (archives are not admitted). Both are rows in `INVENTORY.csv`. The notebook's Drive name ends in " (1)"; the copy here drops that suffix.

In Drive the per-patient table carries `_PRIVATE` in its name; the name here drops it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-CMP-01 to C-CMP-03 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 1 more files from this study's Drive folder (`Colab Notebooks`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/colab-notebooks` | 1 |

File types: .ipynb 1.

1 notebook(s) had the signed-in Colab account name and user ID removed from cell metadata, as for the other notebook snapshots; code and outputs are unchanged.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
