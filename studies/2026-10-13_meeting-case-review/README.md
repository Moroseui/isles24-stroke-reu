# Case review for a meeting: nine development patients, three models side by side (13 to 14 Oct 2026)

**Question:** What do the existing predictions look like on a few individual patients of different infarct sizes, and what do simple perfusion rules and the vessel labels show for the same patients?

**How:** nine development patients were drawn at random (seed 2026), three from each true-infarct-volume group (under 5 ml, 5 to 50 ml, 50 ml or more), from the development cohort of split 101 (`outputs/selection.json`). For each patient the review notebook laid out slices and the whole-patient Dice of three existing held-out predictions: the nnU-Net with CTA, the tree, and the smoothed average at the tree's volume. Nothing was retrained; the Dice values are the ones already reported for those models. Two follow-up notebooks added, for the same nine patients, the vessel (circle of Willis) and occlusion labels and simple perfusion-threshold rules.

**Ran:** three notebooks on Colab, in this order:
- `isles24_meeting_case_review_r3_1.ipynb` (13 Oct): selection, case panels and `case_review_summary.csv` in run folder `20261013-214026`.
- `isles24_meeting_extra_scans.ipynb` (14 Oct): vessel labels and rule-based volumes, written to `extra/`.
- `isles24_meeting_extra_scans_r3.ipynb` (14 Oct): occlusion distances and low-flow and delayed-tissue rules, written to `extra_r3/`.

**Status:** descriptive, development. Nine patients chosen for illustration; no comparison is tested.

## Result

Whole-patient Dice per case, from `outputs/case_review_summary.csv` (columns `true_ml` and the three `whole-patient dice` columns):

| Case | Fold | True volume (ml) | nnU-Net + CTA | Tree | Smoothed average |
| --- | --- | --- | --- | --- | --- |
| 1 | 4 | 0.95 | 0.000 | 0.007 | 0.007 |
| 2 | 3 | 2.58 | 0.000 | 0.000 | 0.000 |
| 3 | 1 | 1.41 | 0.002 | 0.003 | 0.001 |
| 4 | 4 | 11.82 | 0.096 | 0.040 | 0.144 |
| 5 | 1 | 14.70 | 0.182 | 0.213 | 0.161 |
| 6 | 0 | 7.03 | 0.066 | 0.093 | 0.094 |
| 7 | 0 | 180.82 | 0.004 | 0.308 | 0.308 |
| 8 | 1 | 67.82 | 0.443 | 0.574 | 0.602 |
| 9 | 4 | 98.32 | 0.624 | 0.605 | 0.647 |

- All three models score close to zero on the three infarcts under 5 ml.
- On case 7 (181 ml) the nnU-Net with CTA scores 0.004 while the tree scores 0.308.
- **Perfusion rules** (`outputs/extra_r3/extra_summary.json`, per case `low_flow_dice` and `delayed_dice`): Dice of "delayed" tissue (Tmax above 6) ranges from 0.004 (case 3) to 0.481 (case 9); Dice of "low-flow" tissue (CBF below 30% of a reference) stays at or below 0.155 (case 8). The file states these rules are exploratory, not a published or clinical pipeline, and that ISLES does not document the Tmax unit.
- The first extra-scans run (`outputs/extra/extra_summary.json`) logged a warning for each of the nine cases that the registered CT perfusion series was not on Drive, so its time panels were skipped. The r3 run logged no warnings.

## Evidence that it ran

- **Run log:** `outputs/run_log.json` names the run folder `20261013-214026`, the nine cases and no warnings.
- **Notebooks:** the r3 extra-scans notebook's saved output prints each case and ends "done: 9 patients, 0 warnings" after 446 s. The case-review and first extra-scans notebooks were saved with their main output hidden ("Output hidden; open in Colab"), so for them the output files are the evidence.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_meeting_case_review_r3_1.ipynb` | Case-review notebook (account details removed; see MANIFEST.csv) |
| `notebook/isles24_meeting_extra_scans.ipynb`, `isles24_meeting_extra_scans_r3.ipynb` | The two follow-up notebooks |
| `outputs/selection.json` | The selection rule, seed and the nine case IDs |
| `outputs/case_review_summary.csv` | Per case: fold, true and predicted volumes, the three Dice values, geometry checks, slices shown |
| `outputs/case_clinical.csv` | Per case: the nine patients' admission, 24-hour, discharge and 3-month clinical values next to their true infarct volume and volume group |
| `outputs/run_log.json` | Run folder, cases and warnings |
| `outputs/extra/extra_summary.json` | Vessel labels, occlusion and rule-based volumes and Dice per case |
| `outputs/extra_r3/extra_summary.json` | Occlusion distances, low-flow and delayed-tissue volumes and Dice per case, with the rule definitions |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the 20.7 MB slide PDF, about 220 per-case image panels, and a vessels-on-MRI notebook saved without outputs. All are listed in `INVENTORY.csv`.

In Drive the review folder is `meeting-case-review-PRIVATE`. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`. Per-patient tables that put segmentation results next to recovery scores are exploratory and come from small groups; see `data/NOTICE.md`.

## Claims

C-MCR-01 to C-MCR-02 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 235 more files from this study's Drive folder (`Colab Notebooks`, `isles-pilot/meeting-case-review-PRIVATE/`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/20261013-214026` | 234 |
| `drive-record/colab-notebooks` | 1 |

File types: .png 234, .ipynb 1.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
## In the public copy

These files differ from the private record: private Drive locators were taken out (see [docs/PUBLIC_COPY.md](../../docs/PUBLIC_COPY.md)). Code, numbers and printed results are unchanged, but a SHA-256 that the run recorded for one of these files (a printed code SHA-256, a COMPLETE.json list or a pin file) matches the original, not this copy. The original and public SHA-256 of each are in PUBLIC_CHANGES.csv at the top of the repository.

- `notebook/isles24_meeting_case_review_r3_1.ipynb`: Drive IDs: 1
- `notebook/isles24_meeting_extra_scans.ipynb`: Drive IDs: 1
