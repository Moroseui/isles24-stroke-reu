# Fold models on the interim test patients, CPU part: recovery models and development tables (28 Oct 2026)

**Question:** The recovery models scored much lower on the interim test patients than in development. Is that a property of the one model fitted on all development patients, or does every model fitted during development cross-validation score low on these patients too? This run also built the development segmentation tables (D) that the GPU companion study `studies/2026-10-28_fold-transfer/` uses.

**How:**
- **Recovery fold models:** for each of eight feature sets, the development 10 × 5 cross-validation was refitted with its recorded code, splits and seeds. Each set first had to reproduce its saved development predictions. Every one of the 50 fitted models per set then also scored the 22 interim test patients with an mRS. The sets are:
  - A1o: NIHSS
  - A2o: NIHSS and age
  - A3: the clinical model (NIHSS, age, pre-stroke mRS, glucose)
  - A4o: a wider admission set
  - A3c: A3 plus centre
  - AL, RV and RL: as in `studies/2026-10-26_outcome-location/`
- **Learning curve:** 20 repetitions of training on nested subsets of 40, 55 and 68 development patients.
- **Development segmentation tables (D):** each fold model's Dice on its own development fold, from the saved validation probabilities, under two procedures: S-own (each recipe marks its own amount) and native-0.5.

**Ran:** `isles24_fold_transfer_cpu_r2.ipynb` on a Colab CPU runtime; done at 2,723 s.

**Status:** post hoc and exploratory. The run's status line says it was written after the interim-test results, the recovery results and the case review were known; it changes no frozen result, retrains no network and selects no model. Many models scoring the same 22 patients are not independent, so spreads are described, not tested.

## Result

Interim-test AUC for good outcome, fold models (median of 50) and the model fitted on all development patients (cell 7 printed output; `outputs/outcome_per_model.csv`):

| Set | Fold-model median (IQR) | Full fit | Fold-model validation AUC (median) |
| --- | --- | --- | --- |
| A1o | 0.509 (0.5 to 0.509) | 0.509 | 0.721 |
| A2o | 0.536 (0.527 to 0.551) | 0.536 | 0.750 |
| A3 | 0.518 (0.491 to 0.571) | 0.554 | 0.758 |
| A4o | 0.679 (0.652 to 0.714) | 0.696 | 0.735 |
| A3c | 0.571 (0.545 to 0.623) | 0.562 | 0.802 |
| AL | 0.473 (0.455 to 0.5) | 0.482 | 0.743 |
| RV | 0.661 (0.634 to 0.688) | 0.670 | 0.794 |
| RL | 0.688 (0.67 to 0.73) | 0.696 | 0.788 |

- **The drop is not specific to the full-fit model.** For the clinical sets, the fold models scored about as low on the interim test patients as the full-fit model, while their own validation AUCs were above 0.7.
- **Hospital added (A3c):** the clinical model with the hospital label scored 0.562 on the interim test patients against 0.554 without it (full fits), with a fold-model median of 0.571 against 0.518. On 22 patients this difference is not tested.
- **The learning curve** (`outputs/learning_curve.csv`, summary in `outputs/fold_transfer_cpu_summary.json`) describes how the scores change from 40 to 68 training patients. The run states that it does not say what much more data would do.
- **Development tables D** (`outputs/dev_seg_per_fold.csv`): S-own mean Dice with all folds weighted equally was 0.241 for A1 (5 folds), 0.284 for E6 (folds 0 and 1 only) and 0.249 for mean(tree, A1). The 27 earlier fold tables were all reproduced. The GPU study reports E6 on fold 0 only; see its README.

## Evidence that it ran

- **Cell 7:** saved printed output shows Part 0 passed (28 checks), the fold-model inventory, the recovery refits and learning curve, the D tables per fold, "historical gates: fold tables … reproduced 27", the per-set AUC lines, the bundle written to run folder 20261028-051029, and "DONE: 1850 checks passed, 0 failed; 0 exclusions; 0 warnings" at 2,723 s.
- `outputs/fold_transfer_cpu_summary.json` lists 39 named checks with 1,831 passes and 0 failures. The printed total (1,850) and the summary's total (1,831) differ; the reason is unclear. The printed total and the summary's total are recorded as two separate observations; neither is read as confirming that every check ran. The reported numbers come from the output files, not from these counts.
- `outputs/LATEST_DSEG_r2.json` points the GPU notebook to this run; `outputs/dseg_receipt.json` records the D-table build.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_fold_transfer_cpu_r2.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/fold_transfer_cpu_summary.json` | Every aggregate, check, the inventory and the readings |
| `outputs/outcome_per_model.csv` | Each fitted recovery model: validation and interim-test AUC and MAE |
| `outputs/outcome_coefficients.csv` | Coefficients per set and variable, full fit against fold models |
| `outputs/outcome_test_patient_spread_pseudonymised.csv` | Each interim-test patient's predicted probability of good outcome across fold models, with their outcome |
| `outputs/learning_curve.csv` | Every learning-curve repetition |
| `outputs/dev_seg_per_fold.csv` | D tables: each recipe and fold, both procedures |
| `outputs/dev_seg_per_patient_pseudonymised.csv` | The same per development patient (pseudonymised) |
| `outputs/dseg_receipt.json`, `outputs/LATEST_DSEG_r2.json` | Receipt of the D-table build and the pointer the GPU notebook reads |
| `outputs/inventory.json` | Inventory of fold-model folders and files |
| `outputs/figures/*.png` | Fold-model AUCs, learning curve, probability spreads for A3 and AL, reference subsets |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the saved fold-model predictions (compressed arrays), the bundle zip (archives are not admitted; not opened), and the per-patient D table with case IDs (`dev_seg_per_patient_PRIVATE.csv`), a larger copy of the pseudonymised table that also carries case IDs (not downloaded or compared row by row).

The notebook's code names private Drive folders by path. These are paths only; nothing from those folders is in this repository.

In Drive the inventory file carries `_PRIVATE` in its name; the name here drops it. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-FTC-01 to C-FTC-02 in `CLAIMS.csv`.
