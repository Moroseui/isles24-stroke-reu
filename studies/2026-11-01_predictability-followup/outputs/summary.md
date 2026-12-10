# Predictability follow-up CPU notebook r1b (20261101-233757)

Checks: 2560 passed, 0 failed (before the bundle's privacy checks). Warnings: 0.

Post hoc exploratory development analysis, r1b lesion cohort (true volume > 0), S_TD. Retrospective factors use the reference infarct and are explanatory only.

- Section Q0 inputs: completed
- Section Q1 per-patient placement, threshold regions, shape and errors: completed
- Section Q2 variance without the shared amount: completed
- Section Q3 factors before and after a size adjustment: completed
- Section Q4 shared-hard profiles and error types: completed
- Section Q5 exploratory prediction of difficulty: completed
- Built on predictability run 20261101-193936

## Q2 patient share of variance, with and without the shared amount

- lesion patients, five single models | Dice at S_TD (reference): n 98, patient 0.927 [0.895, 0.95], model 0.007
- lesion patients, five single models | placement efficiency at S_TD (Dice / maximum possible Dice; still depends on the amount): n 97, patient 0.881 [0.819, 0.923], model 0.008
- lesion patients, five single models | Dice at the true volume (diagnostic): n 98, patient 0.917 [0.883, 0.942], model 0.007
- lesion patients, five single models | voxel AUC (amount-free ranking): n 97, patient 0.771 [0.643, 0.865], model 0.005
- folds 0-1 lesion patients, six E6 members | Dice at S_TD (reference): n 40, patient 0.94 [0.883, 0.974], model 0.002
- folds 0-1 lesion patients, six E6 members | placement efficiency at S_TD (Dice / maximum possible Dice; still depends on the amount): n 40, patient 0.865 [0.757, 0.94], model 0.003
- folds 0-1 lesion patients, six E6 members | Dice at the true volume (diagnostic): n 40, patient 0.903 [0.828, 0.951], model 0.002
- folds 0-1 lesion patients, six E6 members | voxel AUC (amount-free ranking): n 40, patient 0.792 [0.633, 0.894], model 0.002

## Q3 strongest correlates (Spearman, 95% interval; size-adjusted = residual after one linear fit on log true volume, refitted in each resample)

- size_adjusted_difficulty: inmask_infarct_share_in_core_rule 0.488 [0.322, 0.617]; lesion_pieces -0.433 [-0.566, -0.27]; inmask_infarct_share_outside_both_regions -0.399 [-0.528, -0.225]; tmax_median_in_inmask_infarct_s 0.391 [0.199, 0.536]; inmask_infarct_share_in_tmax6 0.352 [0.157, 0.505]; core_rule_share_in_reference_infarct 0.334 [0.199, 0.445]
- placement_auc: core_rule_share_in_reference_infarct 0.616 [0.459, 0.735]; tmax6_share_in_reference_infarct 0.591 [0.44, 0.712]; surface_share -0.59 [-0.709, -0.445]; largest_piece_share 0.589 [0.435, 0.71]; inmask_infarct_share_outside_both_regions -0.555 [-0.679, -0.41]; inmask_infarct_share_in_core_rule 0.545 [0.368, 0.687]
- Centre contrasts (mean difference, 1 minus 2): [{'target': 'difficulty', 'n_centre1': 67, 'n_centre2': 30, 'mean_difference_1_minus_2': -0.0467, 'ci95': [-0.1473, 0.0587]}, {'target': 'placement_auc', 'n_centre1': 66, 'n_centre2': 30, 'mean_difference_1_minus_2': -0.0114, 'ci95': [-0.0582, 0.0362]}, {'target': 'amount_log_ratio', 'n_centre1': 67, 'n_centre2': 30, 'mean_difference_1_minus_2': 0.4711, 'ci95': [-0.1248, 1.0867]}]

## Q4 shared-hard patients

- 17 of 98; by size group {'under 5 ml': 12, '5 to 50 ml': 5} (all patients by size group {'5 to 50 ml': 50, 'under 5 ml': 28, '50 ml or more': 20})
- Error types, all: {'about right (0.5x to 2x) | AUC not available (no infarct inside the mask)': 0, 'about right (0.5x to 2x) | placement AUC at or above median': 22, 'about right (0.5x to 2x) | placement AUC below median': 20, 'over-marked (more than 2x) | AUC not available (no infarct inside the mask)': 1, 'over-marked (more than 2x) | placement AUC at or above median': 15, 'over-marked (more than 2x) | placement AUC below median': 18, 'under-marked (less than half) | AUC not available (no infarct inside the mask)': 0, 'under-marked (less than half) | placement AUC at or above median': 12, 'under-marked (less than half) | placement AUC below median': 10}
- Error types, shared-hard: {'about right (0.5x to 2x) | AUC not available (no infarct inside the mask)': 0, 'about right (0.5x to 2x) | placement AUC at or above median': 0, 'about right (0.5x to 2x) | placement AUC below median': 4, 'over-marked (more than 2x) | AUC not available (no infarct inside the mask)': 1, 'over-marked (more than 2x) | placement AUC at or above median': 2, 'over-marked (more than 2x) | placement AUC below median': 8, 'under-marked (less than half) | AUC not available (no infarct inside the mask)': 0, 'under-marked (less than half) | placement AUC at or above median': 0, 'under-marked (less than half) | placement AUC below median': 2}
- Medians (shared-hard, others): true_ml [1.408, 15.84]; lesion_pieces [6.0, 8.0]; largest_piece_share [0.47058823529411764, 0.9293091477174101]; outside_mask_fraction [0.0009451795841209, 0.0287769784172661]; inmask_infarct_share_in_tmax6 [0.212125371768474, 0.6048223966340319]; inmask_infarct_share_outside_both_regions [0.7159645232815965, 0.3461794019933555]; tmax6_share_in_reference_infarct [0.0024400871459694987, 0.07442990824021077]; nihss [7.0, 11.0]; tmax6_ml [91.8, 131.936]; core_ml [88.016, 75.08]; marked_outside_reference_infarct_share_in_tmax6 [0.7532355478861087, 0.7018633540372671]; inmask_missed_infarct_share_outside_tmax6 [0.787874628231526, 0.48189890710382516]; pieces_ge_0p5ml_touched [0.0, 1.0]

## Q5 exploratory cross-validated prediction of raw difficulty (no permutation test)

- admission: log core-rule volume, log Tmax>6, NIHSS, age, centre: {'status': 'fitted', 'n': 98, 'cv_spearman': 0.374, 'cv_r2': 0.152, 'note': 'exploratory cross-validation on saved development scores; not an independent validation for future patients or final models'}
- retrospective reference: admission + in-mask infarct shares in Tmax>6 and outside both regions: {'status': 'fitted', 'n': 98, 'cv_spearman': 0.553, 'cv_r2': 0.299, 'note': 'exploratory cross-validation on saved development scores; not an independent validation for future patients or final models'}
- retrospective reference: log true volume only: {'status': 'fitted', 'n': 98, 'cv_spearman': 0.707, 'cv_r2': 0.409, 'note': 'exploratory cross-validation on saved development scores; not an independent validation for future patients or final models'}

## Reading notes

- Difficult for these models is not the same as inherently unpredictable.
- Factors marked retrospective use the follow-up infarct; they explain, they cannot be used at admission.
- Dice at the true volume is a diagnostic, neither deployable nor an upper bound.
- Voxel AUC removes the chosen amount, but a high AUC can coexist with poor segmentation; placement efficiency still depends on the amount. Read the measures together.
- Threshold regions: Tmax > 6 s and the cached core-rule region. Outside both is not the same as invisible on the scans. Shares marked in-mask use the reference infarct inside the eligible mask.
- Descriptive and explanatory only. Nothing here changes a frozen result.
