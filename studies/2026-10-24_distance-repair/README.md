# Repairing the tree's distance-to-occlusion feature (24 to 25 Oct 2026)

**Question:** The distance audit (`studies/2026-10-24_distance-audit/`) showed that the tree's "distance to the occlusion" feature was a constant 150 mm in most patients. If the distance is computed from the annotation at its own resolution, does the tree get better?

**How:** two XGBoost trees were trained on every fold of the 99 development patients (split 101, five folds) with the same rows, row order and settings: **T0** with the original features (the control) and **TD** with only the distance column replaced. The new distance is the distance in mm from each 2 mm tissue voxel to the nearest annotated voxel in the annotation's own scan; an empty annotation keeps 150 mm. Both trees, alone and averaged with the network A1, were scored at the frozen amount S. A pre-set screening rule decided the reading: a mean per-patient Dice gain of at least +0.01, a lower 95% bound above −0.005, and two guardrails (pooled Dice change no worse than −0.01; no size group of 10 or more patients losing more than 0.01).

**Ran:** `isles24_distrepair_r1.ipynb` on a Colab GPU runtime (XGBoost on cuda); done at 891 s. The run started late on 24 Oct and wrote its files on 25 Oct.

**Status:** exploratory, development. The decision was set in advance: the repair goes forward only if the rule is met both for the tree alone and in the tree and network combination.

## Result

From `outputs/export/distrepair_paired.csv` and `outputs/export/distrepair_decision.json`:

| Comparison (99 patients, at S) | Mean Dice per patient (95%) | Pooled Dice (95%) | Better / worse / tied | Reading |
| --- | --- | --- | --- | --- |
| TD alone minus T0 alone (primary) | +0.014 (+0.003 to +0.026) | +0.011 (+0.004 to +0.019) | 49 / 33 / 17 | met the rule |
| mean(TD, A1) minus mean(T0, A1) (key secondary) | +0.007 (+0.002 to +0.012) | +0.005 (+0.002 to +0.008) | 52 / 32 / 15 | did not meet the rule |
| the same combinations, each at its own amount | +0.005 (−0.000 to +0.012) | +0.002 (−0.004 to +0.009) | 51 / 36 / 12 | did not meet the rule |

- **Decision: not a candidate for the final recipe.** The tree alone improved, but in the combination with A1 the gain fell below the +0.01 bar.
- **The control reproduced the earlier tree exactly:** T0 minus the saved tree is +0.000 with 99 ties, and every fold's tree matches (largest difference 0, `outputs/export/distrepair_reproduction_by_fold.csv`).
- **Where the gain came from** (`outputs/export/distrepair_subgroups.csv`): for the tree alone, the 81 previously constant patients gained 0.0159 on average; the 14 whose distance already varied gained 0.0046; the 4 empty annotations were unchanged.

## Evidence that it ran

- **Cells 5 to 15** have saved printed output: the repaired distance built for 99 patients (95 non-empty, 4 empty), each fold trained with infarct row counts equal to the earlier log, 99 patients scored, the summary, and the end line with the decision at 891 s.
- `outputs/export/distrepair_validation_summary.json` records 48 checks, 2,156 passed and 0 failed. The notebook stops on the first failed check, so a saved summary means all passed.
- The repaired distance values were written to the separate Drive folder `feature-cache-2mm-v2-distnative` (per-patient compressed arrays; not in this repository; see `INVENTORY.csv`).

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_distrepair_r1.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/export/distrepair_paired.csv` | The three paired comparisons and two control rows |
| `outputs/export/distrepair_decision.json` | The rule, which criteria were met, and the decision |
| `outputs/export/distrepair_subgroups.csv` | Dice change by distance group |
| `outputs/export/distrepair_amounts.csv` | Volume error and amount for the saved tree, T0 and TD |
| `outputs/export/distrepair_gain.csv` | The distance feature's share of the trees' total gain, per fold |
| `outputs/export/distrepair_reproduction_by_fold.csv` | T0 against the saved tree, per fold |
| `outputs/export/distrepair_provenance.json` | Plan, settings, distance definition and code identities |
| `outputs/export/distrepair_validation_summary.json` | Every check and its result |
| `outputs/export/distrepair_warnings.txt` | The run's warnings file (no warnings) |
| `outputs/distrepair_per_patient.csv` | Each recipe on each patient: Dice, lesion F1, voxel AUC |
| `outputs/distrepair_amounts.csv` | Each patient's true volume, S and each tree's own amount |
| `outputs/distrepair_distance.csv` | Each patient's repaired distance: annotation size, minimum and median |
| `outputs/distrepair_reproduction.csv` | T0 against the saved tree, per patient |
| `outputs/distrepair_fold_meta.json` | Per-fold training records |
| `outputs/figures/distrepair_fig1.png` | Summary figure |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the share zip (archives are not admitted; not opened), the saved fold scores (compressed arrays), a second copy of the warnings file, and the repaired feature cache.

The notebook's code names private Drive folders by path. These are paths only; nothing from those folders is in this repository.

In Drive the per-patient tables carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-DR-01 to C-DR-03 in `CLAIMS.csv`.
