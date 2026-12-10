# Eight-network ensemble sweep and meeting figures (20 Oct 2026)

**Question:** Does adding the specialist network A1_bigspec to the existing nnU-Net ensembles help, and how do ensembles of up to eight networks compare with the current recipe, mean(tree, A1)?

**How:** every recipe (single networks, ensembles, the tree, and the current recipe) was scored on the same 40 development patients (folds 0 and 1, all predictions out of fold). Every recipe marks the same amount of tissue S (the unsmoothed tree and A1 average), so the comparisons show where each recipe places its marks, not how much it marks. Differences are paired, with 95% intervals from a patient bootstrap. The notebook also drew the meeting's case figures from 13 case patients.

**Ran:** `isles24_meeting_r4b.ipynb` on a Colab CPU runtime; the run finished at 2,198 s (about 37 minutes). Nothing was trained.

**Status:** exploratory, development. The notebook labels every row descriptive; the membership decision was not changed by this run.

## Result

Pooled Dice at amount S, 40 development patients (`outputs/sweep_summary.csv`):

| Recipe | Pooled Dice (95%) | Mean Dice per patient |
| --- | --- | --- |
| A1 alone | 0.385 (0.264 to 0.488) | 0.239 |
| tree alone | 0.350 (0.237 to 0.447) | 0.193 |
| mean(tree, A1), the current recipe | 0.400 (0.286 to 0.495) | 0.249 |
| six current-pipeline networks (E6) | 0.416 (0.304 to 0.510) | 0.284 |
| all 8 networks | 0.416 (0.305 to 0.509) | 0.287 |

- **The specialist added little to a large ensemble.** All 8 minus the previous 7: pooled Dice +0.002 (−0.002 to +0.008). The six current-pipeline networks minus the five without the specialist: +0.004 (−0.002 to +0.013). Neither row would meet the project's usual rule (`outputs/sweep_comparisons.csv`, rows marked KEY).
- **Ensembles beat the current recipe.** All 8 networks minus mean(tree, A1): pooled Dice +0.016 (+0.004 to +0.034), mean per-patient Dice +0.038 (+0.007 to +0.071); 24 patients better, 14 worse, 2 tied. The six-network ensemble gave +0.016 (+0.003 to +0.034) pooled.
- **Adding the tree to the six networks changed little:** +0.001 (−0.007 to +0.008) pooled.
- The add-one, leave-one-out and growth-curve rows are in `outputs/sweep_comparisons.csv` and the figures.

## Evidence that it ran

- **Cell 5 (setup and scoring):** its saved output lists the runs it reused and ends with all 44 patients scored at 1,086 s.
- **Cell 7:** prints the comparison table that `outputs/sweep_comparisons.csv` holds.
- **Cell 11:** prints the validation summary and ends "done (meeting-r4)" at 2,198 s. `outputs/meeting_r4_validation_summary.json` records 69 checks, 2,819 passed and 0 failed.
- The notebook's cells were run with Run all; their saved outputs carry no execution counts except cell 3.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_meeting_r4b.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/sweep_summary.csv` | Each recipe at amount S: pooled and mean Dice, size groups, false positives, volume error |
| `outputs/sweep_comparisons.csv` | Paired differences between recipes, with intervals and better/worse/tied counts |
| `outputs/sweep_per_patient.csv` | Each recipe on each of the 40 patients: voxels marked, true positives, Dice |
| `outputs/patient_info.csv` | The 44 scored patients: fold, true volume, amount S, size group |
| `outputs/case_summary.csv` | The 13 case patients: fold, true volume, Dice and volume by recipe, vessel and tissue measures, and clinical and recovery fields |
| `outputs/deck_data.json` | The same case patients' values as laid out for the slides (image file names refer to slide tiles not included) |
| `outputs/selection.json` | Which 13 case patients the figures show, and the rule that drew them |
| `outputs/meeting_r4_provenance.json` | Pool, networks, recipe definitions and settings |
| `outputs/meeting_r4_validation_summary.json` | Every check and its result |
| `outputs/meeting_r4_warnings.txt` | The run's warnings file (no warnings) |
| `outputs/figures/*.png` | Growth curve, member value and five paired Dice-change plots |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the slide tiles and slide zip, the all-cases PDF and the share zip (images and archives are not admitted), the saved probability masks (compressed arrays), a second copy of the warnings file.

The notebook's code names private Drive folders by path when it reads other runs' records. These are paths only; nothing from those folders is in this repository.

In Drive the per-patient tables carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`. Per-patient tables that put segmentation results next to recovery scores are exploratory and come from small groups; see `data/NOTICE.md`.

## Claims

C-R4-01 to C-R4-03 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 343 more files from this study's Drive folder (`isles-pilot/meeting-r4-PRIVATE/`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/20261020-185605` | 343 |

File types: .png 343.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
