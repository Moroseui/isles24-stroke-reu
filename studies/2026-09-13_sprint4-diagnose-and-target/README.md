# Sprint 4: why the tree misses, and one targeted fix (smoothing) (13 Sep 2026)

**Question:** Where does the best tree recipe so far lose Dice: missing input coverage, poor ranking of voxels, too few infarct voxels sampled in training, or scattered false detections? Does a fix aimed at the main cause help?

**How:**
- **S0, corrections:** sprint 3b's paired statistics were recomputed (volume error as a difference of medians), duplicate recipes were labelled, and sprint 3b's treatment test was recorded as unresolved.
- **S1, diagnosis:** for the reference model ("incumbent": sprint 3b's E6 recipe, marking its own expected volume) the run measured, per patient: how much of the infarct lies inside the 2 mm feature mask and inside the likely territory (ceilings on Dice), the best Dice reachable by marking the top-ranked voxels, how many infarct voxels training had sampled, and how many separate infarct pieces were found or falsely added.
- **S2A, weighted sampling:** to run only if S1 found too few infarct voxels sampled. It was not run (gate closed).
- **S2B, smoothing:** the incumbent's voxel scores were smoothed (0, 1 or 2 mm) before marking the same number of voxels. The scale was chosen on the development patients.
- **S3, treatment grade:** a census of the clinical table columns, then an association test of the reperfusion grade (TICI) with over-marking.

**Ran:** `isles24_sprint4_diagnose_and_target.ipynb` on a Colab GPU runtime, 8.4 minutes.

**Patients:** as in sprints 3 and 3b: 69 development patients and 30 scoring patients, seed 20260908; the 49 reserved cases were not read. The 30 scoring patients are not the interim test patients.

**Status:** exploratory, development only. The S3 test is an association only.

## Result

**Diagnosis** (`outputs/meeting-export/S1_diagnostics_summary.json`, development patients):
- **Coverage is not the problem:** the feature mask would allow a mean Dice of 0.964. The territory would cap it at 0.635.
- **Ranking:** marking the best number of top-ranked voxels gives a mean Dice of 0.228; marking exactly the true volume gives 0.203.
- **Scattered detections:** of 641 separate infarct pieces, 134 were found, with 5,133 false pieces. On the scoring patients: 70 of 334 found, 2,060 false.
- **Sampling** was judged adequate, so S2A was not run (`gate_2A: false`).

**Smoothing** (`outputs/meeting-export/paired_comparison_vs_references.csv`, 30 scoring patients):
- 2 mm smoothing, chosen on development (`outputs/S2B_settings.json`), raised mean Dice from 0.194 to 0.215.
- Paired difference against the incumbent: +0.021 (95% CI +0.013 to +0.031), 22 patients better, 5 worse, 3 tied. The amount marked, and so the volume error (15.3 ml), did not change.
- **Predicting nothing** has a median volume error of 13.9 ml on these patients, lower than the incumbent's 15.3 ml.

**Sprint 3b corrected** (`outputs/meeting-export/sprint3b_corrected_comparisons.csv`): E6's volume-error gain over the 9 Sep model becomes −17.2 ml (difference of medians) instead of −16.66 ml. Sprint 3b's treatment test is recorded as unresolved: its strict search looked for a column name the release does not use (`outputs/meeting-export/sprint3b_E4_status.json`).

**Treatment grade** (`outputs/S3_phenotype_test.json`): the field "TICI postinterventional" gave a grade for 68 patients, none below 2b, so success against failure could not be tested. Grade 3 against 2c on the scoring patients (19 against 3): median over-marking 11.9 ml against −4.0 ml, Mann-Whitney p = 0.857. No association was shown.

## Evidence that it ran

- **Cells 2 to 14:** cells with code that runs have execution counts 1 to 13 and saved printed output: run directory, versions, artifact checks, S0 table, S1 diagnosis, the S2A gate message, S2B scores, the S3 census, and the summary table. Cells 5 to 7 only define functions.
- **Run records:** `outputs/status_report.md` lists every stage as completed in 8.4 minutes; `outputs/stage_done/` has one record per stage; `outputs/console_20260913T200842Z.log` is the full log.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_sprint4_diagnose_and_target.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/meeting-export/results_ledger.csv` | One row per variant, including the reference rows copied from sprint 3b |
| `outputs/meeting-export/paired_comparison_vs_references.csv` | Each variant against the 9 Sep model and against the incumbent |
| `outputs/meeting-export/paired_dice_vs_incumbent.png` | The paired differences as a figure |
| `outputs/meeting-export/S1_diagnostics_summary.json`, `outputs/S1_diagnostics_per_case.csv` | The diagnosis, summarised and per patient |
| `outputs/meeting-export/sprint3b_corrected_comparisons.csv`, `sprint3b_E4_status.json` | Sprint 3b's comparisons and treatment test, corrected |
| `outputs/S2B_settings.json` | Development Dice at each smoothing scale, and the chosen scale |
| `outputs/S3_schema_census.json` | The names of the clinical table columns (names only, no values) |
| `outputs/S3_tici_per_case.csv`, `S3_phenotype_test.json` | Each patient's reperfusion grade, and the association test |
| `outputs/percase/*.csv` | Each scoring patient's scores for each variant (8 files) |
| `outputs/status.json`, `status_report.md`, `stage_done/`, `console_*.log` | Run records |
| `outputs/decisions_md_note.txt` | The run's own summary note |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: seven inspection images, each of one patient's scans (held back; patient images stay in Drive), and a second copy of the summary note, identical to the one included. Both are listed in `INVENTORY.csv`.

In Drive the run folder and two files carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-patient tables, including the reperfusion grade from the dataset's clinical tables, are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-S4-01 to C-S4-03 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 7 more files from this study's Drive folder (`isles-pilot/sprint4-diagnose-and-target-PRIVATE/`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/figures` | 7 |

File types: .png 7.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
