# Final run, interim test set: six-network ensemble against single models (26 Oct 2026)

**Question:** On the 25 held-out patients of the interim test set, does the six-network ensemble E6 place the infarct better than its strongest single network, A1?

**Ran:** the evaluate stage of `isles24_final_eval_r2_F3_READY.ipynb`, on Colab, reading sealed predictions made earlier by the same notebook's predict stage. The rehearsal, freeze and predict stages ran in earlier copies of this notebook; this copy holds the evaluate stage only.

**Patients:** the 25 interim test patients, none of them a development or reserve patient (checked by the run). No patient was excluded.

**Rule fixed in advance:** every recipe marks the same amount of tissue for each patient (the shared amount S), so the comparison is about placement only. A 95% bootstrap interval wholly above zero reads as an improvement, wholly below zero as a loss, and otherwise as inconclusive. The comparison and this reading were frozen before any test infarct was read.

**Status:** held-out, interim test set. Scored once.

## Result

Mean Dice at S, with pooled Dice and lesion-level F1:

| Recipe | Mean Dice | Pooled Dice | Lesion F1 |
| --- | --- | --- | --- |
| E6, six networks | 0.338 | 0.400 | 0.183 |
| mean(A1, A1b) | 0.337 | 0.396 | 0.192 |
| A1 alone | 0.330 | 0.385 | 0.199 |
| mean(tree, A1) | 0.326 | 0.395 | 0.183 |
| tree alone | 0.231 | 0.344 | 0.118 |

*Mean Dice averages each patient's Dice; pooled Dice counts all patients' voxels together; lesion F1 scores separate lesions found and missed.*

- **Planned comparison (E6 minus A1):** mean Dice +0.008 (95% −0.003 to +0.021), inconclusive. Pooled Dice +0.015 (+0.004 to +0.026). E6 did better for 12 patients, worse for 9, tied for 4.
- **E6 minus mean(tree, A1):** +0.011 (−0.002 to +0.029), inconclusive.
- **E6 minus mean(A1, A1b):** +0.001 (−0.007 to +0.010), inconclusive. Nearly all of E6's lead came from averaging A1 with a second training run of itself.
- **A1b minus A1:** −0.006 (−0.024 to +0.010). The same network trained twice differed by about as much as the effects being compared.
- **Amount marked:** S marked a median of 22.8 ml per patient; the true infarcts had a median of 13.8 ml.

`outputs/results.json` also holds the size groups, the leave-one-network-out rows, the growth curve and the scores without the shared amount (native threshold 0.5).

## Evidence that it ran

- **Cell 17 (driver):** its saved printed output shows the seal verified on 25 patients and 572 files, the planned comparison and key secondary results, the results SHA-256, and 164 checks passed with none failed.
- **Receipt:** `outputs/evaluation_receipt.json`, written by the same run at 23:18 UTC on 26 Oct 2026. It records every check, the code, freeze and manifest SHA-256 values, and the library versions.
- **Results file:** the receipt's `results_sha256` is the SHA-256 of `results.json`'s content written with sorted keys. Recomputing it from `outputs/results.json` gives the same value.
- Cell 2 holds the settings and connects Drive. Cells 4 to 15 only write the pipeline code; their saved output is the write message.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_final_eval_r2_F3_READY.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/results.json` | Every aggregate the run computed |
| `outputs/evaluation_receipt.json` | The run's check list and hashes |
| `outputs/per_patient.csv` | Each patient and recipe at its fixed amount: voxels marked, true positives, Dice, predicted and true volume |
| `outputs/per_patient_native.csv` | Each patient for A1 and E6 at threshold 0.5, without the shared amount |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

In Drive the run's files carry `_PRIVATE` in their names. That marked them as held back while the sealed checks were still to come; the names here drop it. The run also wrote a copy of the results to `export_aggregates_only/final_results.json`, which matches `results.json` except that it leaves out the empty `excluded_reasons` list.

Other revisions of this notebook exist in Drive. They are listed in `INVENTORY.csv`; this one is the copy whose output the report's interim-test figures were checked against.

The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-FINAL-01 to C-FINAL-05 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 4 more files from this study's Drive folder (`Colab Notebooks`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/colab-notebooks` | 4 |

File types: .ipynb 4.

3 notebook(s) had the signed-in Colab account name and user ID removed from cell metadata, as for the other notebook snapshots; code and outputs are unchanged.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
