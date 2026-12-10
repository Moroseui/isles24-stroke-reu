# First baselines: clinical rule and logistic regression (9 Sep 2026)

**Question:** How well do two simple models predict the final infarct from the admission perfusion maps?
- A clinical rule marks tissue whose blood flow is below 30% of the healthy side.
- A logistic regression scores each voxel on six measurements.

**Ran:** `isles24_manual_sprint_baselines.ipynb` on a Colab A100 runtime, reading the ISLES'24 training release from the project's Drive copy.

**Patients:** 99 of the 100 "census" cases; one case was left out as corrupt. They were split at random with seed 20260908:
- 69 for fitting and choosing the cutoff
- 30 for scoring

The other 49 cases were reserved and never read. This early split predates the 99 / 25 / 24 split used from mid-September on, so its numbers are not comparable with later held-out results.

**Status:** Exploratory, development only. The report uses it as the starting point for predicting the infarct.

## Result

On the 30 scoring patients, mean Dice was:
- **Clinical rule:** 0.070
- **Logistic regression:** 0.155, at a probability cutoff of 0.7 chosen on the 69

Both marked far more tissue than the true infarct. The median over-marking was:
- **Clinical rule:** 48.4 ml
- **Logistic regression:** 55.6 ml

The tissue-death figure shows how the chance of infarct rises with the delay (Tmax) and falls with relative blood flow, in the voxels the model was fitted on.

## Evidence that it ran

- **Cells 1 to 10:** the notebook's saved printed output shows the archive check, the 69 / 30 split, the fitted coefficients, and the cutoff search with its chosen cutoff of 0.7.
- **Cells 11 to 13:** these scored the 30 patients, drew the figure and saved the files. Their outputs were not saved in this copy of the notebook. The files those cells write are present in `outputs/`, and they agree with the printed coefficients and cutoff.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_manual_sprint_baselines.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/per_case_dev.csv` | Each fitting patient: true infarct volume, clinical-rule Dice |
| `outputs/per_case_pseudo_test.csv` | Each scoring patient: true and predicted volumes and Dice for both models |
| `outputs/run_config.json` | Seed, split, cutoff, coefficients and case lists |
| `outputs/tissue_death_curve.png` | The tissue-death figure |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

The case IDs are the dataset's own public IDs. Per-case tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-BASE-01 to C-BASE-04 in `CLAIMS.csv`.
