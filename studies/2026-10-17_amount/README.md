# Learning how much to mark, with the ranking held fixed (17 Oct 2026)

**Question:** With the Sprint 14 ranking held fixed (the smoothed average of tree and nnU-Net inside the tissue region), does an amount learned from admission information give a better-sized mask than the tree's amount (T) or the summed probability (S)? Only the number of voxels marked changes.

**How:** a ridge regression on log(1 + true infarct ml), fitted inside each of the five development folds (split 101) with the penalty chosen by inner 5-fold cross-validation. Inputs were NIHSS (log), age, the wake-up flag and four perfusion volumes inside the tissue region; model outputs were not allowed as inputs. Fixed comparators: T, S, their geometric mean, and a low-relative-CBF volume proxy. The true amount and the Dice-optimal amount are context rows only (they use the true infarct). The rule was stated before the run: PROMISING only if the learned amount beats T by at least +0.01 with a lower bound above -0.005, no size group of 10 or more patients loses more than 0.01, and it also beats S.

**Ran:** `isles24_amount_r2.ipynb`, 99 development patients. The run's own timer ended at 743 s; run folder `20261017-064255`.

**Status:** exploratory, development. Finished; the pre-stated reading was NOT PROMISING. No model or rule was carried forward from it.

## Result

Mean Dice on the 99 development patients (from `outputs/export_aggregates_only/amount_summary.csv`):

| Amount rule | Mean Dice (95% CI) |
| --- | --- |
| Tree's amount, T (primary comparator) | 0.247 (0.203 to 0.294) |
| Summed probability, S | 0.249 (0.204 to 0.298) |
| Learned: clinical + imaging (primary) | 0.201 (0.165 to 0.238) |
| True amount (context only) | 0.305 (0.254 to 0.362) |
| Dice-optimal amount (context only) | 0.331 (0.281 to 0.385) |

- **The learned amount was worse.** Learned minus T: -0.047 (-0.071 to -0.022), 37 better / 52 worse / 10 tied. Learned minus S: -0.049 (-0.073 to -0.026). Source: `amount_paired.csv`.
- **The loss sits in the large infarcts.** By true size, learned minus T was +0.014 under 5 ml (28 patients), -0.009 at 5 to 50 ml (50 patients) and -0.228 at 50 ml or more (20 patients). Source: `amount_paired_by_group.csv`, `amount_decision.json`.
- **Reading:** all four criteria failed; `amount_decision.json` records "NOT PROMISING".
- Clinical coverage recorded by the run: NIHSS 97/99, age 99/99, wake-up 98/99 (`amount_decision.json`).

## Evidence that it ran

- **Saved cell outputs:** cell 5 prints the startup check (403 saved files for 99 patients) and the patient-by-patient reproduction of earlier results (0.247 at T, 0.249 at S, 0.305 at the true amount). Cell 7 prints the fits and penalties. Cell 9 ends with "done (amount-r2). READING: NOT PROMISING" and names the run folder `20261017-064255`.
- **Records:** `amount_validation_summary.json` and `amount_provenance.json` carry notebook version `amount-r2`, matching the notebook's code; 33 check groups, 1,822 checks passed, 0 failed.
- Only one revision of this notebook was found in Drive.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_amount_r2.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/export_aggregates_only/amount_summary.csv` | Mean Dice and volume errors for each amount rule, both rankings |
| `outputs/export_aggregates_only/amount_paired.csv`, `amount_paired_by_group.csv` | Paired differences with intervals, overall and by true size group |
| `outputs/export_aggregates_only/amount_decision.json` | The pre-stated criteria and the reading |
| `outputs/export_aggregates_only/amount_inputs.csv` | How many patients had each input, with medians |
| `outputs/export_aggregates_only/amount_penalties.csv` | Chosen ridge penalty per model and fold |
| `outputs/export_aggregates_only/amount_provenance.json`, `amount_validation_summary.json`, `amount_warnings.txt` | Run settings, every check, and the warnings log (none) |
| `outputs/export_aggregates_only/amount_fig1_primary_by_group.png`, `amount_fig2_predicted_vs_true.png` | Learned minus T by size group; predicted against true volume |
| `outputs/amount_inputs.csv` | Per patient: fold, true volume, each amount, perfusion volumes, NIHSS, age, wake-up flag, size group |
| `outputs/amount_per_patient.csv` | Per patient, ranking and rule: voxels, Dice, volumes, errors |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the run's zip bundle `amount_share.zip` (archives are not admitted), and the run folder's `warnings_PRIVATE.txt`, which has the same bytes as the export warnings file.

The notebook's code names private Drive folders by path when it reads other runs' records, including the folder of clinical tables. These are paths only; nothing from those folders is in this repository beyond the per-patient values in `outputs/amount_inputs.csv`.

In Drive the per-patient tables carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-patient tables, including the admission NIHSS, age and wake-up values, are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-AMT-01 to C-AMT-02 in `CLAIMS.csv`.
