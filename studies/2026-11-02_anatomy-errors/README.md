# Where the infarct and the errors sit: brain-mask boundary, tissue state and occlusion distance (2 Nov 2026)

**Question:** For the development patients, where do the true infarct, the correct marks, the false marks and the missed infarct lie: near the edge of the brain mask or deep inside, in tissue with what admission perfusion values, and how far from the annotated vessel occlusion? Which of these go with poor Dice once infarct size is allowed for?

**How:** the marks are those of mean(tree_TD, A1) at S_TD (the average of the distance-repaired tree and A1, marking the shared amount computed with the repaired tree), mapped from the 2 mm grid to each patient's native grid. Each voxel is classed as reference (follow-up infarct), correct, false mark or missed. Per patient and class the run measures:
- distance bands from the supplied brain mask's outer surface (outside it, and inside at 0 to 5, 5 to 15 and over 15 mm);
- Tmax in bands, relative CBF and CBV against the patient's own reference tissue, and the CT difference in HU;
- straight-line distance from the annotated occlusion;
- TICI (reperfusion grade) as recorded in the dataset.

These are related to the mean Dice of the five single models, raw and after a linear adjustment for log infarct volume, and compared between the 17 "shared-hard" patients (bottom quarter for at least four of the five single models, as defined in `studies/2026-11-01_predictability-followup/`) and the others. The run first rebuilt that set and checked several values, patient by patient, against earlier runs.

**Ran:** `isles24_anatomy_error_location_cpu_r1b.ipynb` on a Colab CPU runtime, about 1.5 hours (the printed timer ends at 5,416 s), run folder `20261102-054530`.

**Status:** post hoc, exploratory, development patients only. The measures are geometric and intensity descriptions, not anatomical or clinical judgements.

## Result

From `outputs/E2_relation_to_performance.csv` (Spearman with mean Dice; positive means better Dice; 95% bootstrap intervals):
- **Infarcts with higher relative blood flow at admission were predicted worse:** median relative CBF in the true infarct, −0.70 (−0.806 to −0.56); after size adjustment −0.626 (−0.728 to −0.476). This was the strongest relation found.
- **Infarcts farther from the occlusion were predicted worse:** median occlusion distance −0.35 (−0.528 to −0.15); size-adjusted −0.268 (−0.473 to −0.064), 95 patients with an occlusion annotation.
- **Infarct near the mask edge is a size effect:** the share of infarct just outside the mask (0 to 5 mm) went with better Dice raw (0.443) but not after size adjustment (0.023, −0.163 to 0.213).

From `outputs/E2_boundary_bands_pooled.csv`: over all 99 patients (3,356.77 ml of infarct), 0.0047 of the infarct volume lay more than 5 mm outside the brain mask and 0.0164 within 5 mm outside it; 0.4949 lay more than 15 mm inside.

`outputs/E2_hard_vs_others.csv` compares the 17 shared-hard patients with the other 81 on all 82 measures (medians and bootstrap intervals, not size-matched).

## Evidence that it ran

- **Cell 7 (run):** its saved printed output shows the code SHA-256 (`57e65f8d…`), the earlier runs it found and the 17 shared-hard patients rebuilt, progress through the 99 patients, the ten case images written, and the end line: 983 checks passed, 0 failed, 0 warnings. The saved copy of this cell has no execution count or timing metadata, but its printed output is present.
- **Receipt:** `outputs/anatomy_errors_receipt.json` names the notebook (`anatomy-error-location-cpu-r1b`), the run stamp and the same code SHA-256, and records 969 passed checks. `outputs/summary.md` states that its count is taken before the export's privacy checks, which explains the gap.
- Cell 3 connects Drive; cell 5 only writes the code file.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_anatomy_error_location_cpu_r1b.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/summary.md`, `outputs/anatomy_errors_receipt.json` | The run's summary, and its checks, code SHA-256, fixed settings and results |
| `outputs/E2_boundary_bands_pooled.csv` | Pooled volume shares by distance band, per class and group |
| `outputs/E2_relation_to_performance.csv` | Each measure against mean Dice, raw and size-adjusted |
| `outputs/E2_hard_vs_others.csv` | Shared-hard patients against the others, every measure |
| `outputs/E2_distributions.json` | Distributions of every measure |
| `outputs/E2_tici_as_recorded.csv` | Patients by TICI grade as recorded, with mean Dice |
| `outputs/anatomy_errors_per_patient.csv` | Each development patient's measures for the four classes |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out:
- **Case images** (`case_images_PRIVATE/`: ten PNG files of 0.3 to 0.7 MB, a 4.5 MB PDF of the same images, and the file saying which patients they show). They are slices of individual patients' scans with error overlays; scans are not copied into this repository (see `data/NOTICE.md`). They stay in Drive.
- The run's zip bundle (archives are not admitted; it was not opened).

No recovery (outcome) data is used or included here. TICI describes reperfusion after treatment, not recovery.

The notebook's code names private Drive folders by path. These are paths only; nothing from those folders is in this repository.

In Drive the per-patient table carries `_PRIVATE` in its name; the name here drops it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-ANAT-01 to C-ANAT-03 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 12 more files from this study's Drive folder (`isles-pilot/anatomy-errors-PRIVATE/`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/20261102-054530` | 12 |

File types: .png 10, .json 1, .pdf 1.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
