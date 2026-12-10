# Rotated cross-validation of the tree recipes on all 99 development patients (16 Sep 2026)

**Question:** When every development patient takes a turn as a held-out case, which of four tree recipes places the infarct best, and do the step-by-step changes (natural sampling, no slice position, smoothing) each help?

**How:** repeated, nested, patient-level cross-validation on the cached 2 mm feature table: 5 folds per shuffle, 3 shuffles (seeds 101, 202, 303). Every recipe sees the same folds, so comparisons are paired per patient. Choices (A's probability cutoff, D's smoothing width) are made on an inner split of each training fold.
- **A:** lesion-enriched sampling, 21 features, cutoff chosen on the inner split.
- **B:** natural sampling, 21 features, amount from the score sum.
- **C:** B without slice position (20 features).
- **D:** C with smoothing, width chosen on the inner split, count kept.

**Ran:** `isles24_sprint7_rotated_cv.ipynb` on a Colab GPU runtime (XGBoost on CUDA), 17 minutes in all (log to "all shuffles complete").

**Patients:** the 99 development patients, each scored once per shuffle (297 scored predictions per recipe). The interim-test and final test patients were not read.

**Status:** exploratory, development only. The notebook's own note says the intervals are exploratory: models within a shuffle share training patients, and 30 of the development patients had already guided the recipe choices.

## Result

Mean Dice over the three shuffles (`outputs/summary_by_recipe.csv`):

| Recipe | Mean Dice | Spread across shuffles | Median absolute volume error (ml) |
| --- | --- | --- | --- |
| A | 0.169 | 0.014 | 28.5 |
| B | 0.177 | 0.002 | 15.7 |
| C | 0.183 | 0.004 | 15.8 |
| D | 0.199 | 0.006 | 15.8 |

Paired differences, patient-clustered over 99 patients (printed by cell 8):
- **D − A:** +0.030 (95% +0.019 to +0.042); 67 patients better, 28 worse, 4 tied.
- **D − C (smoothing):** +0.016 (+0.012 to +0.020); 75 / 17 / 7.
- **C − B (dropping slice position):** +0.005 (+0.001 to +0.010).
- **B − A:** +0.008 (−0.001 to +0.018).

D's inner split chose 2 mm smoothing in all 15 folds. A's cutoff varied from 0.05 to 0.4 across folds. Recipe A had a much larger median volume error than B to D.

## Evidence that it ran

- **Cells 2 to 5:** the saved printed output shows the 99 patients loaded, the XGBoost preflight on CUDA, and one line per fold (15 in all) with the chosen cutoff and smoothing and each recipe's fold Dice, ending "all shuffles complete".
- **Cell 7:** "15 folds finished; patients scored so far: 99 of 99", the summary table (identical to `summary_by_recipe.csv`) and the inner-split choices.
- **Cell 8:** the paired differences, patient-clustered and per shuffle.
- `outputs/console.log` repeats the run's log lines.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_sprint7_rotated_cv.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/summary_by_recipe.csv` | Mean Dice, spread across shuffles and volume errors per recipe |
| `outputs/all_percase.csv` | Every held-out prediction: shuffle, fold, patient, recipe, inner-split choice, Dice and volumes |
| `outputs/folds/seed*_assignment.json` | Each shuffle's patient-to-fold assignment |
| `outputs/console.log` | The run's console log |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the 15 per-fold tables (`folds/seed*_fold*.csv`). Their rows are all in `all_percase.csv`; they are listed as duplicates in `INVENTORY.csv`.

In Drive the folder name carries `_PRIVATE`. The case IDs are the dataset's own public IDs. Per-case tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-RCV-01 to C-RCV-03 in `CLAIMS.csv`.
