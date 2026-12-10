# Sprint 5b: closing the cached-feature line with two last comparisons (13 Sep 2026)

**Question:** Two loose ends from sprint 5, answered without any new training:
- Is the network's ranking better than the tree's when both are smoothed by 2 mm and mark exactly the same number of voxels?
- Does a volume correction fitted on the development patients improve the smoothed tree's amount marked?

**How:**
- **S0:** the reference rows and the sprint 5 network rows were carried over unchanged, and the reference was recomputed from the saved scores as a check.
- **S1, matched comparison:** the sprint 5 network's saved scores, smoothed by 2 mm, marked at the smoothed tree's own expected volume, so only the ranking of voxels differs.
- **S2, volume correction:** an isotonic regression from the tree's expected volume to the true volume, fitted on the development patients' out-of-fold predictions (leave one patient out), then applied once to the 30 scoring patients. The run itself calls this an exploratory second-stage check, not nested validation (`outputs/S2_calibration_map.json`).

The reference is sprint 4's tree with 2 mm smoothing (mean Dice 0.215).

**Ran:** `isles24_sprint5b_closeout_r1.ipynb` on a Colab runtime, 5.2 minutes. No model was trained.

**Patients:** as in sprints 3 to 5: 69 development patients and 30 scoring patients, seed 20260908; the 49 reserved cases were not read. The 30 scoring patients are not the interim test patients.

**Status:** exploratory and post hoc: the run's note says it was formulated after inspecting the sprint 5 results. It was the last planned round on the cached features (`outputs/decisions_md_note.txt`).

## Result

From `outputs/meeting-export/paired_comparison_vs_references.csv` and `closeout_table.csv`, 30 scoring patients:
- **Matched network:** mean Dice 0.221 against 0.215 for the smoothed tree at the same volume. Paired difference +0.006 (95% CI −0.014 to +0.028), 14 patients better, 13 worse, 3 tied. Not a clear gain.
- **Volume correction:** mean Dice 0.218 and median volume error 16.3 ml, against 15.3 ml without it. Paired volume-error change +1.1 ml (95% CI −6.5 to +4.6). It did not help.
- **Check:** the recomputed reference agreed with the carried-over rows for every patient (`outputs/meeting-export/S1_reference_agreement.json`: 0 disagreements).

`outputs/meeting-export/closeout_table.csv` is the summary of the whole cached-feature line, from the 9 Sep Model 1 (mean Dice 0.173) to the smoothed tree and the network variants (0.215 to 0.226). No variant scored clearly above the smoothed tree: every paired interval against it either includes zero or lies below zero (`paired_comparison_vs_references.csv`).

## Evidence that it ran

- **Saved output:** cells 2 to 4 and 9 to 13 have saved printed output: run directory, versions, artifact checks, the carried rows, the matched comparison, the volume correction and the summary table. Cells 5 to 8 only define functions.
- **Execution counts:** in this copy only cell 2 has an execution count; the others show none, although their output is saved. The time-stamped log lines in the saved output match `outputs/console_20260913T231256Z.log`, which ends with every stage complete at +5.2 minutes.
- **Run records:** `outputs/status_report.md` lists every stage as completed; `outputs/stage_done/` has one record per stage.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_sprint5b_closeout_r1.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/meeting-export/closeout_table.csv` | One row per variant of the cached-feature line on the 30 scoring patients |
| `outputs/meeting-export/results_ledger.csv` | The full ledger, including rows copied from earlier sprints |
| `outputs/meeting-export/paired_comparison_vs_references.csv` | Each variant against the smoothed tree, the raw tree and the 9 Sep model |
| `outputs/meeting-export/S1_matched_diagnostics.json`, `outputs/S1_matched_components_per_case.csv` | The matched comparison: pieces found and false pieces, summarised and per patient |
| `outputs/meeting-export/S1_reference_agreement.json` | The recomputed reference against the carried rows |
| `outputs/S2_calibration_map.json`, `S2_dev_loo_calibration.csv`, `S2_test_volumes_and_components.csv` | The volume correction: fitted map, development check and scoring-patient volumes |
| `outputs/percase/*.csv` | Each scoring patient's scores for each variant (8 files) |
| `outputs/status.json`, `status_report.md`, `stage_done/`, `console_*.log` | Run records |
| `outputs/decisions_md_note.txt` | The run's own summary note |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: a second copy of the summary note in `meeting-export/`, identical to the one included (listed in `INVENTORY.csv`).

In Drive the run folder carries `_PRIVATE` in its name. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-S5B-01 and C-S5B-02 in `CLAIMS.csv`.
