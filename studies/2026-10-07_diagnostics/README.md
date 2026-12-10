# Diagnostics: is the combined model better at placing the infarct, and where do the models fail? (7 Oct 2026)

**Question:** The average of the tree and nnU-Net + CTA scored higher than either alone (`studies/2026-10-05_complementarity/`). Is that because it places the infarct better, or only because it marks a different amount? And how do the models do by infarct size, by individual lesion, and in how well their probabilities are calibrated?

**How:** post-processing of saved predictions on the 99 development patients (split 101, seed 1); nothing was retrained. "Test 1" and "test 2" below are parts of this analysis, not held-out patient sets.
- **Test 1 (placement at equal amount):** every model marks exactly the tree's predicted number of voxels for each patient, so only where it marks can differ. Primary comparison, fixed in advance: average tree + nnU-Net minus tree, Dice. Two sensitivity versions change the smoothing and the scored region.
- **Test 2 (by size):** results by true infarct volume (none, under 5 ml, 5 to 50 ml, 50 ml or more), a lesion-by-lesion audit, and one router fixed before the results: use the union of the tree and nnU-Net masks when the tree predicts under 5 ml, otherwise the tree.
- **Calibration:** Brier scores and binned calibration error for four models, without fitting any recalibration.

**Ran:** `isles24_sprint14_diagnostics_r1.ipynb` on Colab, 7 Oct 2026, 759 s (last cell's output).

**Status:** exploratory, development diagnostics on patients used throughout the project. The intervals ignore training and selection uncertainty (`outputs/sprint14_provenance.json`, "limits").

## Result

- **Placement, test 1** (`outputs/sprint14_test1_paired.csv`, primary row): at the same amount, average tree + nnU-Net minus tree Dice +0.039 (+0.027 to +0.052), 58 better / 25 worse / 16 tied; predicted volume difference 0.0 ml, as designed. Means at the tree's amount (`outputs/sprint14_test1_methods.csv`): tree 0.208, nnU-Net + CTA 0.237 (against 0.200 at its own amount in `studies/2026-09-30_sprint12-summary/`), average 0.247. So the combination's gain is about where it marks, not only how much.
- **The router changed nothing** (`outputs/sprint14_test2_router_paired.csv`, `outputs/sprint14_test2_routing_table.csv`): the tree predicted 5 ml or more for all 99 patients, so the router always took the tree branch; router minus tree +0.000 for every patient.
- **Small lesions are rarely found** (`outputs/sprint14_test2_lesions_by_size.csv`): of 850 true lesions under 1 ml, the tree detected none at the matching threshold (IoU ≥ 0.2) and nnU-Net + CTA a share of 0.004; of the 19 lesions of 50 ml or more, the shares detected were 0.684 and 0.737.
- **Calibration** (`outputs/sprint14_calibration.csv`, tissue mask): mean Brier score tree 0.02215, small U-Net 0.02885, nnU-Net + CTA 0.02139, average tree + nnU-Net 0.01957 (lowest).

## Evidence that it ran

- **The four code cells** (execution counts 1 to 4, no errors): the second shows nnU-Net probabilities for 99 of 99 patients (reused from the complementarity study's cache, identity checked) and the reported masks matched to the saved rows; the third prints the tables; the fourth prints every check, including "calibration: probabilities are finite and within [0, 1]: 792 passed, 0 failed", and ends "done (sprint14-diagnostics-r1)".
- **Checks file:** `outputs/sprint14_validation_summary.json` has `all_checks_passed: true`.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_sprint14_diagnostics_r1.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/sprint14_test1_methods.csv`, `sprint14_test1_paired.csv` | Test 1: means and paired differences at equal amount |
| `outputs/sprint14_test1_per_patient.csv` | Test 1 per patient |
| `outputs/sprint14_test2_by_volume.csv`, `sprint14_test2_lesions_by_size.csv` | Test 2: results by true infarct volume and by individual lesion size |
| `outputs/sprint14_test2_router_paired.csv`, `sprint14_test2_routing_table.csv` | The fixed router: paired differences and which branch each group took |
| `outputs/sprint14_test2_per_patient.csv`, `sprint14_lesions.csv` | Test 2 per patient; every true and predicted lesion |
| `outputs/sprint14_calibration.csv`, `sprint14_calibration_per_patient.csv`, `sprint14_reliability.csv` | Calibration summaries, per patient, and reliability bins |
| `outputs/sprint14_dice_by_volume.png`, `sprint14_reliability.png` | Dice by infarct volume; reliability diagram |
| `outputs/sprint14_provenance.json`, `sprint14_validation_summary.json` | Design, inputs and limits; the checks passed |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256 |

Left out: the share archive (archives are not admitted), a row in `INVENTORY.csv`.

In Drive the per-patient and lesion tables carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-DIAG-01 to C-DIAG-04 in `CLAIMS.csv`.
