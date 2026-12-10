# Interim paired look at the two per-patient normalisation arms against A1 (16 Oct 2026)

**Question:** On the folds finished so far, does either per-patient normalisation arm (`A1_pnormct`, `A1_pnorm_v2`) beat the A1 nnU-Net by enough to justify spending the compute to finish its remaining folds?

**How:** for every finished fold of each arm, the held-out development patients were paired with the same patients' A1 predictions (Sprint 12 A1, same folds). Dice, precision, recall and volume error were re-scored per patient and compared. A spending rule was fixed before extraction: continue an arm only if its mean gain is at least +0.02 Dice and it is better in a majority of its expected finished folds. The rule is described in the output as a practical spending criterion, not a scientific success or failure boundary. Training runs: `studies/2026-10-12_pnormct-arm/` (folds 0 to 2) and `studies/2026-10-13_pnorm-v2-arm/` (folds 0 and 1).

**Ran:** `isles24_13b_interim_paired_r2.ipynb` on Colab, run folder `20261016-064251`, finished in 4.5 min (its printed output).

**Status:** exploratory, development, interim (2 or 3 of 5 folds). Intervals are descriptive patient bootstraps that leave out training variance; no significance claim is made (`caveats`).

## Result

From `outputs/20261016-064251/export_aggregates_only/interim_summary.json` (`arms.<arm>`):

| Arm | Folds | Patients | Mean Dice, arm | Mean Dice, A1 | Mean paired difference (95%) | Better / worse / tied | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A1_pnormct | 0, 1, 2 | 60 | 0.2146 | 0.2318 | −0.0172 (−0.0490 to +0.0149) | 20 / 27 / 13 | inconclusive; paused |
| A1_pnorm_v2 | 0, 1 | 40 | 0.2033 | 0.2007 | +0.0026 (−0.0267 to +0.0359) | 14 / 19 / 7 | inconclusive; paused |

- **Neither arm met the rule.** Both have `meets_gain` false and `meets_majority_of_folds` false; each won 1 fold (`folds_won`). The verdict for both is "INCONCLUSIVE; paused for resource priorities"; the caveats state this means paused for resources, not that normalisation failed.
- **Both arms beat A1 on fold 0 and lost on the later folds** (`per_fold`): A1_pnormct +0.021, −0.030, −0.043 on folds 0, 1, 2; A1_pnorm_v2 +0.029, −0.024 on folds 0, 1.
- **Head to head** on the shared folds 0 and 1 (40 patients, `head_to_head`): A1_pnormct minus A1_pnorm_v2 = −0.0070 (−0.0294 to +0.0147).
- Small infarcts (0 to 5 ml): A1_pnormct −0.020 on 15 patients, A1_pnorm_v2 +0.019 on 10 patients (`small_0_to_5ml`).

## Evidence that it ran

- **Notebook output:** verifies each finished fold with its recorded mean Dice (for example "A1_pnormct fold 0: verified finished run (20 patients, recorded mean Dice 0.1996)"), re-scores A1 for 60 patients, prints "all rescored Dice values reproduced their saved scores (A1: 60 patients; arms: 100 patient-folds)", then the same table as the summary file, and "Finished in 4.5 min."
- The per-fold arm means in `interim_summary.json` match each training fold's `metrics.json` in the two arm studies.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_13b_interim_paired_r2.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/20261016-064251/export_aggregates_only/interim_summary.json` | Decision rule, per-arm and per-fold results, head to head, caveats |
| `outputs/20261016-064251/paired_per_patient.csv` | Each patient-fold: lesion volume, Dice, precision, recall and predicted volume for arm and A1, and the difference |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: no other output of this run was identified.

In Drive the per-patient table is `paired_per_patient_PRIVATE.csv` in `sprint13b-interim-PRIVATE`; the name here drops `_PRIVATE`. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-INT-01 to C-INT-02 in `CLAIMS.csv`.
