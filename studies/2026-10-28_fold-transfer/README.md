# Fold models on the interim test patients: where the higher scores appear (28 Oct 2026)

**Question:** Every model scored higher on the interim test set than in development. Is that because the 25 interim test patients were easier, or because the final models (trained on all 99 development patients) were better than the fold models scored in development?

**How:** each verified fold model from development was run again on the 25 interim test patients. For each recipe this gives three numbers:
- **D:** each fold model on its own development fold (about 20 patients each)
- **F:** the same fold models on the 25 interim test patients
- **T:** the final model on the 25 interim test patients (from the interim-test evaluation, `studies/2026-10-26_final-evaluation/`)

T − D splits into F − D (the patients differ, the models are the same) and T − F (the models differ, the patients are the same).

**Ran:** `isles24_fold_transfer_gpu_r2.ipynb` on a Colab A100 runtime, about 5.9 hours. It reused the development tables made by its CPU companion notebook (`isles24_fold_transfer_cpu_r2`, listed in `INVENTORY.csv`).

**Status:** post hoc and exploratory. It was written after the interim-test results were known. It describes; it does not re-estimate performance, retrain a network or choose a model. Several fold models scoring the same 25 patients are not independent, so spreads are described, not tested.

## Result

Mean Dice, every recipe marking its own amount (S-own):

| Recipe | Folds used | D | F | T | F − D (95%) | T − F (95%) |
| --- | --- | --- | --- | --- | --- | --- |
| A1 | 0, 1, 2, 4 | 0.257 | 0.310 | 0.330 | +0.052 (−0.052 to +0.161) | +0.020 (−0.008 to +0.048) |
| E6 | 0 | 0.237 | 0.325 | 0.338 | +0.088 (−0.050 to +0.217) | +0.013 (−0.011 to +0.039) |
| mean(tree, A1) | 0, 1, 2, 4 | 0.264 | 0.308 | 0.326 | +0.043 (−0.064 to +0.159) | +0.019 (−0.002 to +0.043) |
| tree | 0, 1, 2, 4 | 0.214 | 0.227 | 0.231 | +0.013 (−0.080 to +0.112) | +0.004 (−0.003 to +0.013) |

- **Most of the observed increase was already present before final retraining.** For every recipe in `outputs/decomposition.csv`, F was above D: the same fold models scored higher on the interim test patients than on their own development folds. The gap from fold model to final model on the same patients (T − F) was smaller. This does not establish why the scores were higher.
- **Every interval for F − D includes zero.** With about 20 development patients per fold and 25 test patients, the split is a description, not a test.
- **E6 rests on fold 0 only.** Four of its members had fold models for folds 0 and 1 only, and A1b's fold-1 model failed its check, so only fold 0 had all six. The tables here follow the rows the run emitted, which show fold 0 only. The run's `limits` line still says "two folds"; that mismatch is kept as a provenance note and does not make fold 1 a valid E6 transfer fold.
- **A1 leaves out fold 3.** Its fold-3 model failed the compatibility check, so A1's rows use folds 0, 1, 2 and 4.

`outputs/fold_transfer_gpu_summary.json` also holds the rows without the shared amount (native threshold 0.5), the size groups, the comparison at the final amount, and the spread across fold models.

## Evidence that it ran

- **Cell 23 (run):** its saved printed output shows each fold tree reproduced exactly, each fold network passing or failing its check, the 25 patients scored, the per-recipe D, F and T lines, and the end line: 6,944 checks passed, 4 failed (the 2 failed checks of each excluded fold model), 2 exclusions, 0 warnings.
- **Summary file:** `outputs/fold_transfer_gpu_summary.json` was written by the same run, finished at 11:02 UTC on 28 Oct 2026. It holds every check, the code SHA-256 the run printed, and the inventory of fold models.
- Cell 2 connects Drive. Cells 4 to 21 only write code; their saved output is the write message.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_fold_transfer_gpu_r2.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/fold_transfer_gpu_summary.json` | Every aggregate, check and exclusion the run recorded |
| `outputs/decomposition.csv` | D, F and T for each recipe, with both differences and their intervals |
| `outputs/test_seg_fold_models.csv` | Each fold model on each interim-test patient: voxels marked, true positives, Dice |
| `outputs/test_seg_final_models.csv` | The final models on each interim-test patient, as the run re-read them from the interim-test evaluation |
| `outputs/figures/seg_dumbbell_Sown.png`, `seg_dumbbell_native05.png` | Each fold model's D and F, with T, at its own amount and at threshold 0.5 |
| `outputs/figures/seg_reference_A1_Sown.png`, `seg_reference_A1_native05.png` | A1's F and T against 10,000 development subsets matched to the interim test set's infarct sizes |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: each fold model's saved predictions (one compressed array per patient, 12 to 25 MB each, kept in Drive), the run's zip bundle (archives are not admitted; it was not opened for this folder), and the two `_pseudonymised` copies of the per-patient tables, which hold the same rows with the case ID column removed (checked row by row for the final-model table).

The notebook's code names private Drive folders by path when it checks other runs' records. These are paths only; nothing from those folders is in this repository.

In Drive the per-patient tables carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-FT-01 to C-FT-03 in `CLAIMS.csv`.
