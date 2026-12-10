# Reviewing the interim test patients: case mix, segmentation and recovery (27 Oct 2026)

**Question:** After the held-out results were known, two things needed explaining. Segmentation scored higher on the 25 interim test patients than in development, while the clinical recovery model scored lower. Do differences in the patients (infarct size, stroke severity, pre-stroke disability) explain either?

**How:** the notebook re-read the sealed interim-test segmentation results and the recovery results, checked each against its recorded hash, and reproduced them. It then compared the interim test patients with the development patients:
- **Case mix:** volume, NIHSS, age, glucose, pre-stroke mRS, outcome and size groups.
- **Segmentation:** the change in mean Dice from development to the interim test set, split into a part due to the size-group mix and a part within size groups. Development here means the 40 rehearsal patients of folds 0 and 1.
- **Recovery:** the clinical model A3 by stratum and by outcome band.

Intervals are 95% percentile bootstrap intervals (2,000 resamples).

**Ran:** `isles24_test_case_review_r1b.ipynb` on a Colab CPU runtime; done at 941 s.

**Status:** post hoc and exploratory. The run's own status line says these questions were asked after the held-out results were seen and that nothing here changes the frozen results. With 25 patients, the intervals are wide.

## Result

From `outputs/case_review_summary.json`:

- **The size mix explains only part of the segmentation rise.** E6 mean Dice, interim test set minus development: +0.054 (−0.062 to +0.179). Of that, +0.022 (−0.036 to +0.086) is due to the size-group mix and +0.032 (−0.073 to +0.145) is within size groups. For A1 alone the total is +0.091 (−0.028 to +0.218), with the same mix part. Every interval includes zero.
- **The clinical model dropped from development to the interim test set:** A3 AUC 0.751 out of fold on the 85 development patients, against 0.554 on the 22 interim test patients with an mRS. AL went from 0.709 to 0.482.
- **Some case-mix differences:** NIHSS above 13 in 37% of development patients and 43% of interim test patients; pre-stroke mRS 3 or more in 10 of 85 against 1 of 22. Median true volume was similar: 13.4 ml and 13.8 ml (`outputs/figures/casemix_volume_severity.png`).
- No follow-up DWI image was on Drive for any of the 25 interim test patients (only their lesion masks were extracted), so the case pictures outline the true infarct on the admission CT.

## Evidence that it ran

- **Cell 7:** saved printed output shows the inputs verified, the reproductions, the case-mix lines, and "DONE: 243 checks passed, 0 failed; 0 warnings" at 941 s.
- `outputs/case_review_summary.json` holds every check, including the reproduction of the recorded interim-test and recovery results from their files, with the hashes of the inputs it verified.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_test_case_review_r1b.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/case_review_summary.json` | Case mix, segmentation decomposition, recovery by stratum, every check |
| `outputs/development_oof.csv` | The 85 development patients' out-of-fold recovery predictions, with NIHSS, pre-stroke mRS, true volume and mRS |
| `outputs/per_case.csv` | Each interim test patient (labelled T01 to T25): centre, admission values, true and marked volume, Dice and lesion F1 by recipe, 3-month mRS and the recovery models' predictions |
| `outputs/deck_sample.json` | Which cases the slides showed |
| `outputs/figures/casemix_volume_severity.png` | Infarct volume and NIHSS, development against interim test set |
| `outputs/figures/dice_vs_volume.png`, `dice_by_size_group.png` | E6 Dice against true volume, and by size group |
| `outputs/figures/mrs_distribution.png`, `a3_pgood_by_outcome.png`, `a3_auc_by_stratum.png` | Outcome distribution and the clinical model's predictions and AUC by stratum |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the per-case pictures and the all-cases PDF (patient images), the bundle zip, and a second, byte-identical copy of the per-case table (`export/per_case_pseudonymised.csv`).

The notebook's code names private Drive folders by path. These are paths only; nothing from those folders is in this repository.

In Drive the per-patient table carries `_PRIVATE` in its name; the name here drops it. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`. Per-patient tables that put segmentation results next to recovery scores are exploratory and come from small groups; see `data/NOTICE.md`.

## Claims

C-TCR-01 to C-TCR-02 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 31 more files from this study's Drive folder (`isles-pilot/test-case-review-PRIVATE/`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/20261027-041506` | 31 |

File types: .png 31.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
