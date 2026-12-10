# Sprint 12 summary: every model side by side on the 99 development patients, with checks and example maps (30 Sep 2026)

**Question:** Put side by side, with the same checks and the same statistics, how did the small U-Net, the reference tree, the three nnU-Net arms and the follow-up MRI benchmark do on the 99 development patients, including by infarct size?

**How:** a post-processing cell that reads the saved per-patient results of each run (Sprint 8 tree, Sprint 9 U-Net, Sprint 12 nnU-Net arms from `studies/2026-09-26_nnunet-all-arms/`), checks each run's identity, fold assignment and cohort, then reports means with 95% intervals from resampling patients (2,000 resamples, seed 0) and draws example maps. It trains nothing and reads no reserved patients. This is export version 2; it adds checks to version 1 and computes the statistics the same way.

**Ran:** `Untitled15.ipynb` (an unnamed Colab notebook), cell 0, export version "sprint12-stats-v2", 30 Sep 2026; the cell printed "done" after 258 s.

**Status:** descriptive summary, development. One training run per model (split 101, seed 1); the intervals come from resampling patients, not retraining.

## Result

Mean over 99 patients (`outputs/sprint12_stats_by_model_v2.csv`):

| Model | Dice (95% CI) | Precision | Recall | Abs. volume error, median ml |
| --- | --- | --- | --- | --- |
| small U-Net | 0.194 (0.153 to 0.237) | 0.210 | 0.319 | 27.6 |
| tree | 0.208 (0.170 to 0.248) | 0.258 | 0.265 | 16.4 |
| nnU-Net no CTA | 0.195 (0.149 to 0.242) | 0.351 | 0.175 | 6.9 |
| nnU-Net + CTA | 0.200 (0.155 to 0.247) | 0.344 | 0.184 | 9.0 |
| nnU-Net + CTA + norm. | 0.203 (0.156 to 0.248) | 0.374 | 0.187 | 8.4 |
| follow-up MRI (benchmark, not a prediction) | 0.759 (0.720 to 0.796) | 0.815 | 0.759 | 1.4 |

- **nnU-Net + CTA against the tree** (`outputs/sprint12_paired_extra_v2.csv`): Dice −0.008 (−0.031 to 0.014), 39 better / 53 worse; precision +0.085 (0.049 to 0.124); recall −0.081 (−0.119 to −0.044). nnU-Net marked less and more precisely; the tree found more of the infarct.
- **By infarct size** (`outputs/sprint12_dice_by_size_v2.csv`): under 5 ml (28 patients) every CT model's mean Dice was 0.042 or less; at 50 ml or more (20 patients) they were between 0.431 and 0.474. One patient with no infarct is not in any size group (`outputs/sprint12_validation_summary_v2.json`, `empty_true_infarcts` 1).
- **Checks:** `outputs/sprint12_validation_summary_v2.json` has `all_checks_passed: true`.

The follow-up MRI interval here (0.720 to 0.796) differs in the third decimal from the one in `studies/2026-09-26_nnunet-all-arms/` (0.719 to 0.797); the two come from separate resampling runs.

## Evidence that it ran

- **Cell 0:** its saved output shows each model's 99 patients validated, the tables above, the check counts, and ends "done (sprint12-stats-v2)" with the path of a shareable archive. Cell 1 only prints the Python version (3.12.13).
- **Provenance:** `outputs/sprint12_provenance_v2.json` records the export version, cohort, split, seed, bootstrap settings and the run each model came from.
- The same folder holds the version 1 files, written earlier the same day by another unnamed notebook (`Untitled14.ipynb`); see below.

## Files

| File | What it is |
| --- | --- |
| `notebook/Untitled15.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/sprint12_stats_by_model_v2.csv` | Each model on its own: Dice, precision, recall, lesion F1, volume errors, per-fold Dice |
| `outputs/sprint12_paired_extra_v2.csv` | Paired differences between models |
| `outputs/sprint12_dice_by_size_v2.csv` | Mean Dice and recall by true infarct size |
| `outputs/sprint12_denominators_v2.csv` | How many patients each metric uses, and why any are left out |
| `outputs/sprint12_validation_summary_v2.json`, `sprint12_provenance_v2.json` | Checks passed and where each number came from |
| `outputs/sprint12_maps_main_A_G.png`, `sprint12_maps_main_H_I.png`, `sprint12_maps_backup_all_models.png` | Example segmentation maps |
| `outputs/sprint12_map_panel_values_v2.csv` | The values printed on the map panels |
| `outputs/map_aliases.json` | Which case each "Patient A, G, H, I" label is |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256 |

Left out: the version 1 tables (two are byte-identical to version 2; the size table differs only in a label) and the version 1 map figure, the notebook that wrote them (`Untitled14.ipynb`), and the two share archives (archives are not admitted). Each is a row in `INVENTORY.csv`.

In Drive the alias file carries `_PRIVATE` in its name; the name here drops it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-S12S-01 to C-S12S-03 in `CLAIMS.csv`.
