# Does the predicted infarct's location help predict recovery? (26 to 27 Oct 2026)

**Question:** Does the coarse location of the infarct predicted at admission add to a clinical model of 3-month recovery? As a reference that uses information not available at admission: does the true infarct's location add to its volume?

**How:** recovery is "good outcome", a 3-month modified Rankin Scale (mRS) of 0 to 2. Four logistic models were fitted on the 85 development patients with an mRS and frozen (`outputs/models/models_receipt.json`):
- **A3:** NIHSS, age, pre-stroke mRS and glucose (the clinical model)
- **AL:** A3 plus three location shares of the predicted infarct: deep, insular, and left (from a published arterial-territory atlas registered to each CT). The predicted infarct is the current recipe mean(tree, A1) at amount S; for the interim test patients it was read from the sealed evaluation masks.
- **RV:** A3 plus the log of the true infarct volume
- **RL:** RV plus the same three shares of the true infarct

The primary comparison, fixed in a plan frozen on 26 Oct, is AL minus A3 in AUC; RL minus RV and RV minus A3 are secondary. The interim test patients' registrations were reviewed blind (no infarct, no prediction, no outcome shown) before any outcome was read. Intervals use a paired, class-stratified bootstrap (2,000 resamples).

**Ran:** two notebooks on Colab CPU runtimes.
- `isles24_outcome_location_r1c_runall.ipynb` ran three stages: extract (clinical files checked and copied; no outcome read), dev (development analysis, models fitted and hashed), and test_admission (25 interim test patients registered).
- `isles24_outcome_location_r1c_test_outcome_READY.ipynb` ran the test_outcome stage after the blinded review and after the interim-test evaluation: it read the interim test patients' mRS once.

**Status:** the interim-test result is a held-out test of a comparison prespecified for the locked interim outcome comparison: the plan `outcome_location_plan_r2` (frozen 26 Oct) is pinned by its SHA-256 (`557481b1…`, in full in notebook cell 4 as `OUTCOME_PLAN_SHA256` and in `outputs/test_outcome/outcome_receipt.json`); the plan document itself is not in this repository. This applies to this comparison only, not to other imaging additions. The development results are exploratory: the development labels had been seen before.

## Result

**Interim test patients** (`outputs/test_outcome/results.json`): 22 of the 25 had a 3-month mRS (14 good outcomes); location was available for 13.

| Model | AUC |
| --- | --- |
| A3 | 0.554 |
| AL | 0.482 |
| RV | 0.670 |
| RL | 0.696 |

- **Primary, AL minus A3: −0.071 (−0.161 to −0.009).** The notebook reads this as evidence of worse performance: adding predicted location made the clinical model worse on these patients.
- RL minus RV: +0.027 (−0.036 to +0.107), inconclusive. RV minus A3: +0.116 (−0.027 to +0.295), inconclusive.
- **The clinical model itself fell from development to the interim test set:** out-of-fold AUC on the 85 development patients was 0.751 for A3, 0.709 for AL, 0.747 for RV and 0.752 for RL; development AL minus A3 was −0.042 (−0.091 to −0.001) (`outputs/development_report.json`; dev stage output). `studies/2026-10-27_test-case-review/` looks at why.

## Evidence that it ran

- **`..._runall` cell 12:** saved output shows "stage extract finished; 630 checks passed, 0 failed", the development AUCs and "DEV DONE" with the models receipt SHA-256, "stage dev finished; 915 checks passed, 0 failed", and "Stage 'test_admission' complete: 25 test patients registered (4 flagged by automatic QC)". The run stops there on purpose for the blinded review.
- **`..._test_outcome_READY` cell 12:** saved output shows the PRIMARY line with the results SHA-256 and "stage test_outcome finished; 300 checks passed, 0 failed".
- `outputs/test_admission/test_admission_receipt.json` and `outputs/test_outcome/outcome_receipt.json` tie each stage to its inputs by SHA-256.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_outcome_location_r1c_runall.ipynb` | The notebook that ran extract, dev and test_admission (account details removed; see MANIFEST.csv) |
| `notebook/isles24_outcome_location_r1c_test_outcome_READY.ipynb` | The notebook that ran test_outcome (account details removed) |
| `outputs/test_outcome/results.json` | Interim-test AUC, Brier score, calibration and MAE per model, and the comparisons |
| `outputs/test_outcome/per_patient.csv` | Each interim-test patient: mRS, admission fields, true volume and the location shares |
| `outputs/test_outcome/outcome_receipt.json` | Checks and input hashes of the test_outcome stage |
| `outputs/development_report.json` | Development (out-of-fold) results, a sensitivity analysis and the reproduction checks |
| `outputs/development_features.csv` | The 85 development patients' model inputs and outcome |
| `outputs/models/models_receipt.json` | The four frozen models: features, settings and SHA-256 |
| `outputs/extraction_receipt.json` | Checks of the extract stage |
| `outputs/test_admission/admission_clinical.csv` | Interim test patients' admission fields |
| `outputs/test_admission/location_features.csv` | Interim test patients' location shares of the predicted infarct (current recipe and E6) |
| `outputs/test_admission/pseudonym_key.csv` | Pseudonym (T01 to T25) to case ID |
| `outputs/test_admission/test_admission_receipt.json` | Registration and feature hashes of the test_admission stage |
| `outputs/reviews/test_review.json`, `test_review_TEMPLATE.json` | The blinded registration review and its blank template |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the fitted model files (pickles), the stored registrations (compressed arrays), and the registration review PDF (17.9 MB of patient images). The earlier run-all revision `isles24_outcome_location_r1b_runall`, which stopped at its dev stage, is listed in `INVENTORY.csv` as superseded.

The notebooks' code and text name private Drive folders by path, including the folders where the held-out clinical and outcome files were kept. These are paths only; nothing from those folders was opened for this repository. The review file names the reviewers.

In Drive the per-patient tables carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-OL-01 to C-OL-03 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 1 more files from this study's Drive folder (`Colab Notebooks`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/colab-notebooks` | 1 |

File types: .ipynb 1.

1 notebook(s) had the signed-in Colab account name and user ID removed from cell metadata, as for the other notebook snapshots; code and outputs are unchanged.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
