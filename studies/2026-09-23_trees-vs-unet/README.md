# Trees against the U-Net on identical folds: placement and amount separated (23 Sep 2026)

**Question:** On exactly the same development folds, seeds and patients, does the 3-D U-Net place the infarct better than the reference tree D, once the amount of tissue marked is held equal? And does clinical information help the network more than it helps the tree?

**How:** a comparison-only notebook. It reads the completed tree run (`run-875c56c278`, `studies/2026-09-22_seeds-features/`) and U-Net run (`run-0a60362503`, `studies/2026-09-22_unet-clinical/`), trains nothing, and writes to a new folder. Before comparing it checks that the two runs share the cache identity, case list, grid, shuffles, folds and complete partition dictionaries, that the U-Net run is not the smoke run, and that the clinical inputs are identical. It then scores each U-Net's ranking at D's predicted amount ("matched amount"), so the difference is about placement only, and computes paired contrasts with a patient bootstrap.

A later add-on cell (cell 2 of `Untitled11.ipynb`, kept in `studies/2026-09-22_maps-all-models/notebook/`) added per-model 95% intervals from the saved `all_percase.csv`.

**Ran:** `isles24_sprint10_r2_compare_trees_vs_unet.ipynb` on Colab; its files were written between 06:07 and 06:23 UTC on 23 Sep. The interval add-on wrote its files at 13:25 UTC the same day.

**Patients:** the 99 development patients, with 4 predictions each for the tree recipes and U_base and 2 for the clinical U-Nets. The interim-test and final test patients were not read.

**Status:** exploratory, development only.

## Result

Paired differences in mean Dice (`outputs/paired_contrasts.csv`):

| Comparison | Dice difference (95% CI) | Better / worse / tied |
| --- | --- | --- |
| U-Net (own amount) − tree D | −0.002 (−0.019 to +0.014) | 46 / 48 / 5 |
| U-Net at D's amount − tree D (placement only) | −0.010 (−0.023 to +0.003) | 38 / 56 / 5 |
| U-Net at D's amount − U-Net at its own amount | −0.007 (−0.020 to +0.003) | 41 / 52 / 6 |
| U-Net + reperfusion at D's amount − tree D | +0.003 (−0.010 to +0.017) | 44 / 49 / 6 |
| U-Net + baseline clinical − tree + baseline clinical | +0.015 (−0.007 to +0.040) | 46 / 48 / 5 |
| U-Net + reperfusion − tree + reperfusion | +0.015 (−0.003 to +0.034) | 52 / 41 / 6 |

- **The U-Net and the tree were level.** With its own amount the U-Net was within 0.002 of D; at D's amount it was slightly behind. Every interval includes zero.
- **Holding the amount equal did not favour the U-Net:** at D's amount it scored slightly lower than at its own amount.
- **Clinical information:** the network versions with clinical inputs were slightly ahead of the tree versions with the same inputs, but both intervals include zero.

Per-model means with 95% intervals are in `outputs/per_model_intervals.csv` (2,000 patient resamples; its receipt records `"checks_passed": true`). For example, D 0.206 (0.167 to 0.245) and U_base smoothed 0.204 (0.165 to 0.245).

## Evidence that it ran

- **Saved cell outputs:** cell 4 prints each compatibility check as `[ok]` and "comparable: sprint 8 875c56c278 vs sprint 9 0a60362503; 10 identical partitions; clinical inputs identical: True"; cell 5 "expected fold tables: 100 | complete 100"; cell 7 "matched-amount combinations: 50 paired of 50 expected"; cell 9 the paired contrasts (matching `paired_contrasts.csv`) and the list of files written; cell 11 the saved figure.
- **Records:** `outputs/comparison_reference.json` holds the hard checks (all true), 150 complete combinations, 50 matched-amount pairs and the row counts; `outputs/compatibility_report.json` and `outputs/completion.csv` the same checks in detail.
- **Interval add-on:** `outputs/per_model_intervals_receipt.json` records the source file's SHA-256, 2,000 resamples and `"checks_passed": true`; the add-on cell's saved output prints "CHECKS: all point estimates reproduce the reported values; 99 patients per model".

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_sprint10_r2_compare_trees_vs_unet.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/paired_contrasts.csv` | Every paired contrast: Dice, lesion F1, precision, recall and volume differences with intervals |
| `outputs/summary_by_recipe.csv` | Per recipe, tree and U-Net, on the shared patients |
| `outputs/per_model_intervals.csv` | Per-model 95% intervals for Dice, lesion F1 and absolute volume error (add-on) |
| `outputs/per_model_intervals_receipt.json` | The add-on's receipt: source file hash, method, resamples and checks |
| `outputs/all_percase.csv` | Every held-out prediction of both runs, plus the matched-amount rows |
| `outputs/completion.csv`, `outputs/matched_amount_status.csv` | Every expected combination and matched-amount pair, with its state |
| `outputs/comparison_reference.json`, `outputs/compatibility_report.json` | The runs compared and every compatibility check |
| `outputs/figures/example_maps_trees_vs_unet.png` | Example held-out maps, trees against U-Nets (patients aliased) |
| `outputs/example_case_aliases.json` | The key from figure aliases to case IDs |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: nothing from this Drive folder. The add-on notebook is not copied here; it is in `studies/2026-09-22_maps-all-models/notebook/Untitled11.ipynb` (cell 2).

In Drive the folder name and the alias key carry `_PRIVATE`; the names here drop it. The case IDs are the dataset's own public IDs. Per-case tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-TVU-01 to C-TVU-04 in `CLAIMS.csv`.
