# Sprint 3: better tree recipes from the cached features (13 Sep 2026)

**Question:** Using only the 2 mm feature cache from the 9 Sep ambitious sprint (no new download), which change to the boosted-tree recipe predicts the final infarct best?

**How:** six experiment groups, each scored on the same 30 scoring patients:
- **E0:** the 9 Sep Model 1 and Model 2 re-scored under the new metrics, and with their cutoff and offset re-tuned on a wider grid.
- **E1 (calibrated):** Model 1 retrained on voxels in their natural proportions (about 2.8% infarct) instead of balanced samples. It was used with a tuned cutoff, with cutoff 0.5, and by marking each patient's own expected volume ("self volume": the top-scoring voxels up to the volume the model itself expects).
- **E2 (hybrid):** voxels ranked by Model 1 and the amount marked taken from Model 2. One variant takes the amount from the true infarct volume; it uses the answer and is a diagnostic upper bound, not a model.
- **E3 (territory):** a model trained only inside the likely affected territory.
- **E4 (treatment, explanatory):** the calibrated model with the post-treatment reperfusion grade (TICI) added.
- **E5 (ablations):** the calibrated recipe with feature groups removed one at a time.

Settings were chosen on the 69 development patients (out-of-fold, 5 folds); the 30 scoring patients were scored once.

**Primary metric:** mean Dice on the scoring patients whose infarct is at least 5 ml (22 of the 30), with median absolute volume error as co-primary (`outputs/decisions_md_note.txt`).

**Ran:** `isles24_sprint3_cache_experiments.ipynb` on a Colab GPU runtime, 15.2 minutes.

**Patients:** the 99 census cases split as on 9 Sep: 69 development patients and 30 scoring patients, seed 20260908; the 49 reserved cases were not read. The 30 scoring patients are not the interim test patients, and the numbers are not comparable with later held-out results.

**Status:** exploratory, development only. Superseded the same evening by sprint 3b (`studies/2026-09-13_sprint3b-cache-experiments/`), which changed the primary metric and re-ran the experiments.

## Result

From `outputs/meeting-export/results_ledger.csv` (26 rows), mean Dice on infarcts of at least 5 ml:
- **9 Sep Model 1, as run (cutoff 0.2):** 0.233, median absolute volume error 32.5 ml
- **E1 calibrated, cutoff 0.1:** 0.261 (Dice over all 30: 0.194), volume error 33.1 ml
- **E1 calibrated, self volume:** 0.245, volume error 15.2 ml
- **E5 without the slice-position feature, amount from Model 2:** 0.262, volume error 44.4 ml
- **E5 without the slice-position feature, self volume:** 0.260, volume error 15.3 ml
- **E2 with the true volume (diagnostic, uses the answer):** 0.283

Other findings:
- **Territory:** the likely affected territory held a median 0.62 of each development patient's infarct (`outputs/E3_settings.json`), which caps what the territory model can find.
- **Treatment (E4):** a TICI grade was read for 49 of the 99 patients, and all 49 were successful reperfusion. Among the scoring patients 18 had a grade and none was a failure, so no comparison was possible (`outputs/E4_treatment_test.json`). The grade parsing here was not reliable: sprint 4 later read 68 grades from the same clinical field, including 2b and 2c grades; see `studies/2026-09-13_sprint4-diagnose-and-target/`.

No variant was clearly better: the confidence intervals in the ledger overlap widely.

## Evidence that it ran

- **Cells 2 to 14:** all have execution counts 1 to 13 and saved printed output: the run directory, versions, the cache and split check, one block per experiment, and the summary table.
- **Run records:** `outputs/status_report.md` lists every stage as completed in 15.2 minutes; `outputs/stage_done/` has one record per stage; `outputs/console_20260913T185337Z.log` is the full log; `*_oof/fold_*.done.json` mark each completed fold.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_sprint3_cache_experiments.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/meeting-export/results_ledger.csv` | One row per variant: Dice (all and ≥5 ml) with intervals, volume error, surface distance, AUCs |
| `outputs/meeting-export/ledger_primary_coprimary.png` | The ledger as a figure |
| `outputs/percase_E*.csv` | Each scoring patient's scores for each variant (26 files) |
| `outputs/E*_settings.json`, `E0_retuned_settings.json`, `E1_normative.json` | Chosen settings and reference values |
| `outputs/E4_tici_per_case.csv`, `E4_treatment_test.json` | Reperfusion grade as parsed for each patient, and the E4 test |
| `outputs/status.json`, `status_report.md`, `stage_done/`, `E*_oof/fold_*.done.json`, `console_*.log` | Run records |
| `outputs/decisions_md_note.txt` | The run's own summary note |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: two fitted models (JSON, about 2.4 MB each), 247 saved per-patient score arrays (`.npz`), and a second copy of the summary note in `meeting-export/`, identical to the one included. All are listed in `INVENTORY.csv`.

In Drive the run folder and `E4_tici_per_case.csv` carry `_PRIVATE` in their names; the name here drops it. The case IDs are the dataset's own public IDs. Per-patient tables, including the reperfusion grade taken from the dataset's clinical tables, are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-S3-01 to C-S3-03 in `CLAIMS.csv`.
