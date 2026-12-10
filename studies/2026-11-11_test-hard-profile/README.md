# Does the hard-patient profile hold on the interim test patients? (11 Nov 2026)

**Question:** In the development patients, infarcts with higher admission blood flow relative to the patient's own normal tissue were predicted worse, even after allowing for infarct size (`studies/2026-11-02_anatomy-errors/`). Does the same relation appear in the 25 interim test patients?

**How:** two stages, with the second sealed against the first.
- **Stage 1 (development only):**
  - rebuild the per-patient measures for the 99 development patients and check 7,623 values against the anatomy-errors table;
  - compute the development statistics;
  - fix the measures, scores, statistics and reading rule in a seal (`outputs/stage1_seal.json`) before any interim-test file is opened.
- **Stage 2 (interim test patients):** after an approval dated 11 Nov 2026 and a check that the seal is unchanged, measure the 25 interim test patients the same way. Their Dice scores are read from the per-patient tables already recorded for them; no model is run.

The primary statistic is the partial rank correlation between relative CBF in eligible infarct tissue and the frozen A1 model's Dice at S, given the 2 mm reference volume (positive means better Dice). Four secondary measures cover Tmax bands and occlusion distance. Two sensitivity scores are also used: E6 at S, and the mean of the five single model families across folds, each at its own amount.

**Ran:** `isles24_test_hard_profile_cpu_r1b.ipynb` on a Colab CPU runtime, about 1 hour (the printed timer ends at 3,604 s), run folder `20261111-121101`.

**Status:** post hoc and exploratory, on interim test patients whose per-patient Dice was already known. It is not a second test, and the frozen final result is unchanged. The measure is taken where the follow-up infarct lies, so it does not show what was visible at admission.

## Result

From `outputs/U3_statistics.csv` and `outputs/summary.md` (partial rank correlation given volume, 95% patient-bootstrap interval):
- **The relation holds on the interim test patients:** relative CBF against A1 Dice was −0.737 (−0.888 to −0.426), 24 patients with an infarct. The pre-set reading is "supports the development association in this post hoc test-cohort analysis". For comparison, the development figure was −0.559 (−0.690 to −0.392), 97 patients.
- The same was seen with the sensitivity scores: E6 −0.726 (−0.880 to −0.413) and the five-family mean −0.801 (−0.913 to −0.536).
- Secondary measures: 3 of the 4 computed had the expected negative sign. The Tmax 2 to 4 s share did not (0.096). Distance from the occlusion (share over 40 mm) gave −0.507 (−0.775 to −0.045).

`outputs/figures/primary_relative_cbf_against_dice.png` plots the primary relation for both groups (one point per patient, no identifiers). Coverage: all 25 interim test patients measured, 24 with an infarct, and all 24 with a usable ratio (`outputs/U3_coverage.json`).

## Evidence that it ran

- **Cell 7 (run):** execution count 3, about 3,604 s. Its saved printed output shows:
  - the code SHA-256 (`1b7544d7…`);
  - the development table reproduced (7,623 values) and the Stage 1 seal SHA-256, then the line "no test-patient file has been opened up to this line";
  - the approval and seal check, progress through the 25 interim test patients, and the primary result;
  - the end line: 1,007 checks passed, 0 failed, 0 warnings.
- **Receipt:** `outputs/test_hard_profile_receipt.json` names the notebook (`test-hard-profile-cpu-r1b`), the run stamp and the same code SHA-256, and records 992 passed checks. `outputs/summary.md` states that its count is taken before the export's privacy checks, which explains the gap.
- `outputs/stage2_runs.json` records that this was the only interim-test stage run with this code.
- Cell 3 connects Drive; cell 5 only writes the code file.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_test_hard_profile_cpu_r1b.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/summary.md`, `outputs/test_hard_profile_receipt.json` | The run's summary, and its checks, code SHA-256 and results |
| `outputs/stage1_seal.json` | The Stage 1 seal: measures, scores, statistics and reading rule fixed before any interim-test file was opened |
| `outputs/stage2_runs.json` | The record of interim-test stage runs with this code |
| `outputs/U3_statistics.csv`, `outputs/U3_statistics.json` | All statistics, development and interim-test |
| `outputs/U3_coverage.json`, `outputs/U3_descriptive.json` | Coverage, and descriptive medians by tissue class |
| `outputs/figures/primary_relative_cbf_against_dice.png` | Plot of the primary relation, both groups |
| `outputs/dev_measures.csv` | Each development patient's tissue measures |
| `outputs/test_measures.csv` | Each interim-test patient's tissue measures |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out:
- The run's zip bundle (archives are not admitted; it was not opened).
- A pickled resume cache of the development measures (pickle files are not admitted).
- A second copy of the Stage 1 seal in the run's state folder, byte-identical to the included one.

No recovery (outcome) or clinical data are used or included here. The run did not open any final-test patient, follow-up image or model checkpoint.

The notebook's code names private Drive folders by path. These are paths only; nothing from those folders is in this repository.

In Drive the per-patient tables carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-THP-01 to C-THP-02 in `CLAIMS.csv`.
