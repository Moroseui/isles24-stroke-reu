# Blinded image review of hard development patients: review pack and one set of blind ratings (2 Nov 2026)

**Question:** When the 17 "shared-hard" development patients are looked at on their scans, next to patients with similar infarct size, do they show image or reference problems (follow-up DWI not matching the reference outline, misalignment, a noisy Tmax map) or a different infarct pattern?

**How:** the notebook rebuilt the 17 shared-hard patients (bottom quarter of Dice at S_TD for at least four of the five single models; see `studies/2026-11-01_predictability-followup/`) and matched each with the unused non-hard patient nearest in log infarct volume, a rule stated in advance. The 34 patients were put in a random order and labelled R01 to R34 with no group information. For each it drew a blind image sheet and a montage, an unblinded sheet and a zoom, and it wrote a review pack: instructions, a fixed questionnaire with "not assessable" answers, a blank rating form, and five comparisons stated before any rating. The review was meant to be done by AI-model judges unless a person was named.

**Ran:** `isles24_hard_case_review_cpu_r1c.ipynb` on a Colab CPU runtime, about 20 minutes (run cell elapsed time 1,179 s), run folder `20261102-004800`. The blind ratings were added to the folder afterwards.

**Status:** post hoc, exploratory, development patients only. Incomplete: the folder holds one judge's blind ratings and no unblinded summary or comparison of ratings.

## Result

- **Selection** (`outputs/summary.md`): 17 pairs. Median true infarct volume 1.408 ml for the shared-hard patients and 3.336 ml for their comparison patients; the larger-to-smaller volume ratio within a pair had median 2.37 and maximum 7.36, and 7 pairs were within 1.25 times. The notebook notes that nearest-volume matching reduces the size imbalance but does not control it.
- **Sheets** (`outputs/summary.md`): 34 blind and 34 unblinded sheets, 34 montages and 34 zooms; an occlusion mask was present for 32 patients and empty for 2.
- **Ratings:** `outputs/for_reviewers/ratings_claude.csv` holds blind answers for all 34 review IDs from one AI-model judge (the file name says which), with free-text notes. `outputs/after_ratings/unblinding_key.json` maps each review ID to its patient code, group and pair. The pre-stated comparisons were not computed in this folder, and no other judge's ratings are here; whether the review was finished elsewhere is unclear.

## Evidence that it ran

- **Cell 7 (run):** its saved printed output shows the code SHA-256 (`160fcb52…`), "17 shared-hard and 17 comparison patients; median true volume 1.4 vs 3.3 ml", each of the 34 sheets drawn, the review pack written, and the end line: 242 checks passed, 0 failed, 0 warnings.
- **Receipt:** `outputs/hard_case_review_receipt.json` names the notebook (`hard-case-review-cpu-r1c`), the run stamp and the same code SHA-256, and records 236 passed checks; `outputs/summary.md` states that its count is taken before the export's privacy checks.
- The ratings file was written at 01:30 UTC on 2 Nov 2026, about 20 minutes after the notebook finished; it is a record of the rating, not an output of the notebook.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_hard_case_review_cpu_r1c.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/summary.md`, `outputs/hard_case_review_receipt.json` | The run's summary (selection and sheet counts), checks and code SHA-256 |
| `outputs/review_questions.json` | The questionnaire, the answers that count as not assessed, and the pre-stated comparisons |
| `outputs/for_reviewers/instructions.md`, `rating_form.csv` | The judges' instructions and blank form |
| `outputs/for_reviewers/ratings_claude.csv` | One judge's blind ratings, R01 to R34 |
| `outputs/after_ratings/review_ids.csv`, `unblinding_key.json` | Review ID to development patient code, and the group and pair of each |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: every image (the blind sheets and montages, the unblinded sheets and zooms, about 1 MB each, and two PDFs of 49.4 MB and 36.5 MB). They are slices of individual patients' scans; scans are not copied into this repository (see `data/NOTICE.md`), and both PDFs are over the size limit. The run's zip bundle was not opened. All are listed in `INVENTORY.csv`.

No recovery (outcome) data is used or included here. In Drive the key and the ID list carry `_PRIVATE` in their names (and sit in `after_ratings_PRIVATE/`); the names here drop it. Patient codes D001 to D099 are the project's development labels.

## Claims

C-HCR-01 to C-HCR-02 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 136 more files from this study's Drive folder (`isles-pilot/hard-case-review-PRIVATE/`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/20261102-004800` | 136 |

File types: .png 136.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
