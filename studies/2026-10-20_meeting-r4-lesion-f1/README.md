# Dice and lesion-wise F1 for the eight-network sweep (20 Oct 2026)

**Question:** Do the ensemble comparisons of the eight-network sweep (`studies/2026-10-20_meeting-r4-sweep/`) hold when infarcts are counted as separate lesions rather than voxels?

**How:** the same 40 development patients (folds 0 and 1, out of fold) and the same recipes at the same amount S. Besides Dice (voxel-level F1) it computes lesion-wise F1 by the ISLES'24 rule: lesions are 26-connected pieces, matched one to one when their overlap (IoU) is at least 0.2. It also reports precision, recall, lesion count difference and volume error. Intervals are paired patient-bootstrap 95% intervals.

**Ran:** `isles24_meeting_r4_lesionf1.ipynb` on a Colab CPU runtime; done at 1,144 s. Nothing was trained.

**Status:** exploratory, development; an add-on to the sweep.

## Result

From `outputs/dice_and_lesion_f1_summary.csv` and `outputs/dice_and_lesion_f1_comparisons.csv`:

| Recipe | Pooled Dice | Mean lesion-wise F1 (95%) |
| --- | --- | --- |
| mean(tree, A1), the current recipe | 0.400 | 0.162 (0.086 to 0.251) |
| A1 alone | 0.385 | 0.157 (0.078 to 0.253) |
| six current-pipeline networks (E6) | 0.416 | 0.196 (0.114 to 0.291) |
| all 8 networks | 0.416 | 0.202 (0.120 to 0.295) |

- **Against the current recipe, lesion F1 moved the same way as Dice but less surely.** All 8 networks minus the current recipe: lesion F1 +0.040 (−0.001 to +0.080), 12 patients better, 2 worse, 26 tied. Six networks plus the tree minus the current recipe: +0.038 (+0.011 to +0.073).
- **The specialist added nothing on lesion F1:** all 8 minus the previous 7, −0.001 (−0.013 to +0.010); six minus five, −0.002 (−0.016 to +0.011).
- Most patients tie on lesion F1: 26 of 40 in the all-8 comparison against the current recipe, and 37 of 40 for all 8 minus the previous 7.

## Evidence that it ran

- **Cell 3:** scores all 44 patients (1,143 s) and reuses the sweep's probability caches.
- **Cell 4:** prints the checks and ends "done (meeting-r4-lesionf1)" at 1,144 s. `outputs/lesionf1_validation_summary.json` records 62 checks, 3,745 passed and 0 failed, including the check that its lesion F1 equals an earlier saved value for the tree masks.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_meeting_r4_lesionf1.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/dice_and_lesion_f1_summary.csv` | Each recipe: pooled Dice, mean Dice, lesion F1, precision, recall, volume error, size groups |
| `outputs/dice_and_lesion_f1_comparisons.csv` | Paired differences with intervals |
| `outputs/sweep_lesion_per_patient.csv` | Each recipe on each patient, at every amount it scored |
| `outputs/case_metrics.csv` | The same measures for the 13 case patients, with their slide labels |
| `outputs/selection.json` | The case patients and the rule that drew them |
| `outputs/lesionf1_validation_summary.json` | Every check and its result |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the deck zip (archives are not admitted) and `case_metrics_by_label_for_deck.csv`, which holds the same rows as `case_metrics.csv` without the case ID column.

The notebook's code names private Drive folders by path. These are paths only; nothing from those folders is in this repository.

In Drive the per-patient tables carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-LF1-01 to C-LF1-02 in `CLAIMS.csv`.
