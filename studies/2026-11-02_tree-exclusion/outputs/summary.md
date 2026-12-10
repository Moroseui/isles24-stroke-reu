# Tree exclusion GPU notebook r1b (20261102-054633)

Checks: 1295 passed, 0 failed (before the export's privacy checks). Warnings: 0.

Post hoc exploratory development experiment. Every arm is scored on all 99 patients out of fold; only the training set changes.

- Section T0 inputs, caches, repaired distance and device: completed
- Section T1 fold fits (control, exclusion, size-matched random drops): completed
- Section T2 scoring every patient out of fold: completed
- Section T3 comparisons and reading rule: completed

## Folds

- fold 0: {"training_patients": 79, "eligible": 77, "dropped_per_arm": {"C": 0, "X1": 19, "R11": 19, "R12": 19, "R13": 19, "R14": 19, "R15": 19}, "X1_dropped_by_size_group": {"under 5 ml": 12, "5 to 50 ml": 5, "50 ml or more": 2}, "random_dropped_by_size_group": {"R11": {"under 5 ml": 12, "50 ml or more": 2, "5 to 50 ml": 5}, "R12": {"under 5 ml": 12, "5 to 50 ml": 5, "50 ml or more": 2}, "R13": {"under 5 ml": 12, "5 to 50 ml": 5, "50 ml or more": 2}, "R14": {"50 ml or more": 2, "5 to 50 ml": 5, "under 5 ml": 12}, "R15": {"under 5 ml": 12, "5 to 50 ml": 5, "50 ml or more": 2}}, "control_max_abs_diff": 0.0, "control_reproduced": true, "gate_skipped_in_test": false}
- fold 1: {"training_patients": 79, "eligible": 77, "dropped_per_arm": {"C": 0, "X1": 19, "R11": 19, "R12": 19, "R13": 19, "R14": 19, "R15": 19}, "X1_dropped_by_size_group": {"under 5 ml": 11, "5 to 50 ml": 6, "50 ml or more": 2}, "random_dropped_by_size_group": {"R11": {"under 5 ml": 11, "5 to 50 ml": 6, "50 ml or more": 2}, "R12": {"5 to 50 ml": 6, "under 5 ml": 11, "50 ml or more": 2}, "R13": {"under 5 ml": 11, "5 to 50 ml": 6, "50 ml or more": 2}, "R14": {"50 ml or more": 2, "under 5 ml": 11, "5 to 50 ml": 6}, "R15": {"under 5 ml": 11, "5 to 50 ml": 6, "50 ml or more": 2}}, "control_max_abs_diff": 0.0, "control_reproduced": true, "gate_skipped_in_test": false}
- fold 2: {"training_patients": 79, "eligible": 77, "dropped_per_arm": {"C": 0, "X1": 19, "R11": 19, "R12": 19, "R13": 19, "R14": 19, "R15": 19}, "X1_dropped_by_size_group": {"under 5 ml": 11, "5 to 50 ml": 6, "50 ml or more": 2}, "random_dropped_by_size_group": {"R11": {"50 ml or more": 2, "under 5 ml": 11, "5 to 50 ml": 6}, "R12": {"5 to 50 ml": 6, "under 5 ml": 11, "50 ml or more": 2}, "R13": {"under 5 ml": 11, "5 to 50 ml": 6, "50 ml or more": 2}, "R14": {"under 5 ml": 11, "5 to 50 ml": 6, "50 ml or more": 2}, "R15": {"under 5 ml": 11, "5 to 50 ml": 6, "50 ml or more": 2}}, "control_max_abs_diff": 0.0, "control_reproduced": true, "gate_skipped_in_test": false}
- fold 3: {"training_patients": 79, "eligible": 79, "dropped_per_arm": {"C": 0, "X1": 19, "R11": 19, "R12": 19, "R13": 19, "R14": 19, "R15": 19}, "X1_dropped_by_size_group": {"under 5 ml": 9, "5 to 50 ml": 7, "50 ml or more": 3}, "random_dropped_by_size_group": {"R11": {"50 ml or more": 3, "under 5 ml": 9, "5 to 50 ml": 7}, "R12": {"5 to 50 ml": 7, "under 5 ml": 9, "50 ml or more": 3}, "R13": {"under 5 ml": 9, "50 ml or more": 3, "5 to 50 ml": 7}, "R14": {"50 ml or more": 3, "under 5 ml": 9, "5 to 50 ml": 7}, "R15": {"under 5 ml": 9, "50 ml or more": 3, "5 to 50 ml": 7}}, "control_max_abs_diff": 0.0, "control_reproduced": true, "gate_skipped_in_test": false}
- fold 4: {"training_patients": 80, "eligible": 78, "dropped_per_arm": {"C": 0, "X1": 19, "R11": 19, "R12": 19, "R13": 19, "R14": 19, "R15": 19}, "X1_dropped_by_size_group": {"under 5 ml": 12, "5 to 50 ml": 6, "50 ml or more": 1}, "random_dropped_by_size_group": {"R11": {"5 to 50 ml": 6, "under 5 ml": 12, "50 ml or more": 1}, "R12": {"under 5 ml": 12, "5 to 50 ml": 6, "50 ml or more": 1}, "R13": {"5 to 50 ml": 6, "under 5 ml": 12, "50 ml or more": 1}, "R14": {"under 5 ml": 12, "5 to 50 ml": 6, "50 ml or more": 1}, "R15": {"under 5 ml": 12, "5 to 50 ml": 6, "50 ml or more": 1}}, "control_max_abs_diff": 0.0, "control_reproduced": true, "gate_skipped_in_test": false}

## Means over 99 patients (tree alone and mean(tree, A1) at the frozen S_TD; AUC inside the eligible mask)

- C: {"tree_dice_mean": 0.2197, "combo_dice_mean": 0.2546, "tree_auc_mean": 0.8704, "tree_pooled_dice": 0.3829}
- X1: {"tree_dice_mean": 0.2174, "combo_dice_mean": 0.2551, "tree_auc_mean": 0.8741, "tree_pooled_dice": 0.3797}
- R11: {"tree_dice_mean": 0.2184, "combo_dice_mean": 0.2545, "tree_auc_mean": 0.8709, "tree_pooled_dice": 0.3806}
- R12: {"tree_dice_mean": 0.2144, "combo_dice_mean": 0.2541, "tree_auc_mean": 0.8737, "tree_pooled_dice": 0.3772}
- R13: {"tree_dice_mean": 0.2147, "combo_dice_mean": 0.2535, "tree_auc_mean": 0.8679, "tree_pooled_dice": 0.378}
- R14: {"tree_dice_mean": 0.2179, "combo_dice_mean": 0.2558, "tree_auc_mean": 0.8684, "tree_pooled_dice": 0.3786}
- R15: {"tree_dice_mean": 0.2186, "combo_dice_mean": 0.2548, "tree_auc_mean": 0.8715, "tree_pooled_dice": 0.3817}
- Rmean: {"tree_dice_mean": 0.2168, "combo_dice_mean": 0.2545, "tree_auc_mean": 0.8705, "tree_pooled_dice": null}

## Primary: tree-alone Dice, X1 - C: {'measure': 'tree_dice', 'comparison': 'X1 - C', 'patients': 'all 99', 'n': 99, 'mean_difference': -0.0023, 'ci95': [-0.0061, 0.002]}
- X1 - mean of the five size-matched random drops: {'measure': 'tree_dice', 'comparison': 'X1 - Rmean', 'patients': 'all 99', 'n': 99, 'mean_difference': 0.0006, 'ci95': [-0.0031, 0.0045]}
- Size groups (X1 - C, groups with at least 10 patients): {'under 5 ml': 0.0012, '5 to 50 ml': -0.0034, '50 ml or more': -0.0045}
- READING: DID NOT MEET THE PRE-SET SCREENING RULE (this does not mean the exclusion has no effect)

All comparisons: T3_comparisons.csv.

## Reading notes

- X1 drops, within each fold's training patients only, floor(25%) of eligible patients (true volume > 0 and infarct inside the eligible mask) with the highest in-mask infarct share outside both admission threshold regions; ties by pseudonym. Patients without infarct are never dropped.
- Random controls drop the same number per size group (under 5, 5-50, 50 ml or more) from the same eligible patients, five fixed draws; they are compared by each patient's mean score over the five fits, not as an ensemble.
- Every arm reuses the control's sampled rows for the patients it keeps; normative statistics are recomputed on the retained patients.
- The amount is the frozen S_TD of the saved tree_TD and A1, so this tests placement, not amount estimation.
- A gain would show that this exclusion helped this tree under this evaluation; it would not show that the excluded patients had wrong labels.
- Development evidence only; confirming any recipe change would need untouched patients. Nothing here changes a frozen result.
