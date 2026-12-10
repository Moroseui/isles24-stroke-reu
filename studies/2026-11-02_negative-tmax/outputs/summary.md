# Negative-Tmax CPU notebook r1b (20261102-041426)

Checks: 501 passed, 0 failed (before the export's privacy checks). Warnings: 0.

Post hoc exploratory data-quality check of the negative values in the admission Tmax maps, development patients only. It describes the values; it does not establish what the vendor software meant by them.

- Section N0 inputs: completed
- Section N1 per-patient negative-value measurements: completed
- Section N2 summaries, flags, hard against others, relation to difficulty: completed

- Follow-up run: 20261101-233757; map-quality run: 20261102-030020
- Excluded for missing inputs: {}
- Optional inputs found: {'cbf': 99, 'cbv': 99, 'mtt': 99, 'native_space_tmax': 0}
- Input notes: {}

## Medians across measured patients

- tmax_negative_share: 0.2713
- negative_most_common_value_share: 0.5277
- negative_unique_values: 11786.0000
- negative_median: -30.0000
- outside_brain_negative_share: 0.9989
- negative_share_of_rim: 0.6820
- negative_share_of_deep_brain: 0.0582
- negative_share_of_csf_like: 0.2768
- negative_share_of_tissue_like_15_60hu: 0.1842
- negative_median_hu: 38.0000
- nonnegative_brain_median_hu: 28.0000
- negative_blank_slices: 18.0000
- negative_largest_component_share: 0.9864
- cbf_nonpositive_share_in_negative_tmax: 0.4387
- cbf_nonpositive_share_in_nonnegative_brain: 0.0000
- cbv_nonpositive_share_in_negative_tmax: 0.6259
- mtt_nonpositive_share_in_negative_tmax: 0.6308
- infarct_share_negative_tmax: 0.0461
- infarct_negative_enrichment: 0.2104
- native_negative_share_inside_eligible_mask: 0.3428
- cache_tmax_negative_share: 0.1258
- cache_tmax_exact_zero_share: 0.0001
- cache_tmax_in_native_negative_median: -12.6055
- inmask_infarct_share_outside_both_regions: 0.3699
- inmask_infarct_share_outside_both_and_native_negative: 0.0205
- infarct_outside_eligible_mask_and_negative_share_2mm: 0.0178

## Pre-stated flags (all measured patients; shared-hard against other lesion patients)

- negative values are mostly one repeated value (at least 90% share one value): 0 of 99; hard 0/17, others 0/81; difference 0.0 [0.0, 0.0]
- at least one brain slice is at least 95% negative: 99 of 99; hard 17/17, others 81/81; difference 0.0 [0.0, 0.0]
- an infarct-bearing slice is at least 95% negative: 50 of 99; hard 6/17, others 44/81; difference -0.19 [-0.419, 0.057]
- at least 10% of the infarct in negative Tmax: 32 of 99; hard 7/17, others 25/81; difference 0.103 [-0.157, 0.36]
- at least half the in-mask 'outside both regions' infarct is native-negative tissue: 5 of 99; hard 0/17, others 5/81; difference -0.062 [-0.123, -0.012]

## Hard against others (medians; bootstrap interval of the difference; not size-matched)

- tmax_negative_share: hard 0.289 (n 17), others 0.267 (n 81); difference 0.022 [-0.012, 0.055]
- infarct_share_negative_tmax: hard 0.014 (n 17), others 0.049 (n 81); difference -0.035 [-0.066, 0.066]
- inbrain_infarct_share_in_negative_tmax: hard 0.014 (n 17), others 0.049 (n 81); difference -0.035 [-0.067, 0.069]
- infarct_negative_enrichment: hard 0.043 (n 17), others 0.231 (n 81); difference -0.189 [-0.259, 0.228]
- infarct_share_tmax_0_to_6: hard 0.536 (n 17), others 0.325 (n 81); difference 0.21 [0.054, 0.504]
- infarct_share_tmax_over_6: hard 0.213 (n 17), others 0.56 (n 81); difference -0.347 [-0.521, -0.114]
- inmask_infarct_share_outside_both_regions: hard 0.716 (n 16), others 0.346 (n 81); difference 0.37 [0.124, 0.552]
- inmask_infarct_share_outside_both_and_native_negative: hard 0.007 (n 16), others 0.023 (n 81); difference -0.015 [-0.025, 0.007]
- inmask_infarct_share_outside_both_and_not_negative: hard 0.629 (n 16), others 0.269 (n 81); difference 0.36 [0.17, 0.552]
- infarct_outside_eligible_mask_and_negative_share_2mm: hard 0.0 (n 17), others 0.02 (n 81); difference -0.02 [-0.027, 0.063]

## Relation to model performance (Spearman with mean Dice of the five single models at S_TD: POSITIVE means BETTER performance; 95% interval; size-adjusted = mean-Dice residual after one linear fit on log true volume, refitted in each resample)

- [negative-tmax r1b] tmax_negative_share: raw -0.054 [-0.269, 0.169]; size-adjusted 0.047 [-0.178, 0.274]; with log volume -0.069 (n 98)
- [negative-tmax r1b] infarct_share_negative_tmax: raw 0.197 [-0.011, 0.403]; size-adjusted 0.039 [-0.172, 0.241]; with log volume 0.35 (n 98)
- [negative-tmax r1b] infarct_negative_enrichment: raw 0.204 [-0.023, 0.417]; size-adjusted 0.04 [-0.168, 0.236]; with log volume 0.358 (n 98)
- [negative-tmax r1b] inmask_infarct_share_outside_both_and_native_negative: raw 0.206 [-0.0, 0.399]; size-adjusted -0.048 [-0.25, 0.154]; with log volume 0.369 (n 97)
- [negative-tmax r1b] inmask_infarct_share_outside_both_and_not_negative: raw -0.528 [-0.655, -0.372]; size-adjusted -0.369 [-0.515, -0.178]; with log volume -0.377 (n 97)
- [negative-tmax r1b] negative_blank_slices: raw -0.066 [-0.276, 0.154]; size-adjusted -0.025 [-0.254, 0.2]; with log volume -0.08 (n 98)
- [map-quality r1b] tmax6_csf_enrichment: raw -0.423 [-0.58, -0.24]; size-adjusted -0.242 [-0.408, -0.06]; with log volume -0.413 (n 98)
- [map-quality r1b] core_rule_share_in_tmax6: raw 0.399 [0.219, 0.556]; size-adjusted 0.37 [0.167, 0.533]; with log volume 0.284 (n 98)
- [map-quality r1b] core_rule_share_outside_brainmask: raw -0.235 [-0.434, -0.029]; size-adjusted -0.177 [-0.384, 0.042]; with log volume -0.097 (n 98)
- [map-quality r1b] cache_vs_native_tmax6_dice_shared_region: raw 0.429 [0.26, 0.571]; size-adjusted 0.281 [0.075, 0.45]; with log volume 0.354 (n 98)

## Reading notes

- 'Negative' means a finite Tmax below 0 inside the brain mask. The infarct partition (outside brain mask, zero or missing, negative, 0 to 6 s, over 6 s) adds up to the whole reference infarct.
- 'Native-negative' on the 2 mm grid is the native negative mask mapped by nearest neighbour, so it does not depend on what value the feature cache stored.
- The 'outside both regions' share is the follow-up r1b measure, reproduced exactly; it is split here into native-negative and other tissue.
- 'share_of_negatives_in_top/bottom_third_slices' is the fraction of ALL negative voxels located in that third of the brain slices, not the fraction of that third that is negative.
- 'scl_slope'/'scl_inter' are read from the data proxy (nibabel resets the header fields on load); the analysed values are already scaled.
- The size adjustment is one linear fit on log volume; it is not a size-independent measure. Hard against other comparisons are not size-matched.
- Descriptive and exploratory. Nothing here changes a frozen result.
