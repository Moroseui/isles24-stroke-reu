# Sprint 3b: tree recipes re-run with a paired comparison against the 9 Sep model (13 Sep 2026)

**Question:** Re-running sprint 3's recipes with mean Dice over all 30 scoring patients as the primary metric, does any recipe beat the 9 Sep Model 1 on the same patients without a worse volume error?

**How:** the sprint 3 experiment groups (E0 to E5, see `studies/2026-09-13_sprint3-cache-experiments/`) were run again from the 2 mm feature cache, with three changes:
- **Primary metric:** mean Dice over all 30 scoring patients, with median absolute volume error as co-primary. The run's note says the metric was "amended after review before results existed"; sprint 3, scored on the same patients, had already finished.
- **Decision rule:** a variant counts as better only if its paired Dice difference against the 9 Sep Model 1 (cutoff 0.2) is positive and its volume error is no worse.
- **New experiments:** E2 hybrids that take the amount marked from Model 2 or from the territory model, and **E6**, a refined recipe: natural-proportion training without the slice-position feature, with a tuned cutoff (0.1), with its own expected volume, or with the territory volume.

**Ran:** `isles24_sprint3b_cache_experiments.ipynb` on a Colab GPU runtime, 18.2 minutes.

**Patients:** as in sprint 3: 69 development patients and 30 scoring patients, seed 20260908; the 49 reserved cases were not read. The 30 scoring patients are not the interim test patients.

**Status:** exploratory, development only. Its paired statistics were corrected by sprint 4 (`studies/2026-09-13_sprint4-diagnose-and-target/`).

## Result

From `outputs/meeting-export/paired_comparison_vs_reference.csv`, 7 variants met the decision rule. The best two have identical scores (the same model reached by two routes):
- **E6 refined, own expected volume** and **E5 without slice position, own expected volume:** paired Dice difference +0.021 (95% CI 0.005 to 0.037), 21 patients better and 7 worse, volume error 16.66 ml lower.
- Their mean Dice over all 30 was 0.194 (0.132 to 0.261), median volume error 15.3 ml, against 0.173 and 32.5 ml for the 9 Sep Model 1 (`outputs/meeting-export/results_ledger.csv`).
- **E6 with the tuned cutoff** had the highest mean Dice, 0.201, but a volume error of 39.2 ml (same file), so it failed the rule.

The other five variants that met the rule were all "own expected volume" variants, with Dice gains of 0.010 or less.

**Treatment (E4):** the strict column search found no reperfusion-grade column for any of the 99 patients, so no comparison was made (`outputs/E4_treatment_test.json`: column missing for 99, not estimable). `outputs/E4_tici_per_case.csv` is accordingly empty of grades.

**Correction:** the volume-error figure above is the median of each patient's paired change. Sprint 4 recomputed it as the difference of the two medians (−17.2 ml) and recorded this run's E4 as unresolved; see `studies/2026-09-13_sprint4-diagnose-and-target/outputs/meeting-export/sprint3b_corrected_comparisons.csv`.

## Evidence that it ran

- **Cells 2 to 15:** all have execution counts 1 to 14 and saved printed output: run directory, versions, cache and split check, one block per experiment, and the summary table with the paired comparison.
- **Run records:** `outputs/status_report.md` lists every stage as completed in 18.2 minutes; `outputs/stage_done/` has one record per stage; `outputs/console_20260913T191633Z.log` is the full log.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_sprint3b_cache_experiments.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/meeting-export/results_ledger.csv` | One row per variant (30 rows): Dice with intervals, volume error, surface distance, AUCs |
| `outputs/meeting-export/paired_comparison_vs_reference.csv` | Each variant against the 9 Sep Model 1 on the same patients |
| `outputs/meeting-export/paired_ablations_vs_all_features.csv` | Each ablation against the full feature set |
| `outputs/meeting-export/paired_dice_difference_vs_reference.png` | The paired differences as a figure |
| `outputs/percase_E*.csv` | Each scoring patient's scores for each variant (30 files) |
| `outputs/E3_territory_coverage_per_case.csv` | How much of each patient's infarct lies inside the territory |
| `outputs/E*_settings.json`, `E*_normative.json`, `E0_retuned_settings.json` | Chosen settings and reference values |
| `outputs/E4_tici_per_case.csv`, `E4_treatment_test.json` | Reperfusion-grade lookup (no grades found) and the E4 record |
| `outputs/status.json`, `status_report.md`, `stage_done/`, `E*_oof/fold_*.done.json`, `console_*.log` | Run records |
| `outputs/decisions_md_note.txt` | The run's own summary note |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: three fitted models (JSON, about 2.4 MB each), 297 saved per-patient score arrays (`.npz`), a second copy of the summary note, and `meeting-export/superseded_first_run_ledger.csv`, which is byte-identical to sprint 3's ledger (included in that study). All are listed in `INVENTORY.csv`.

In Drive the run folder and `E4_tici_per_case.csv` carry `_PRIVATE` in their names; the name here drops it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-S3B-01 to C-S3B-03 in `CLAIMS.csv`.
