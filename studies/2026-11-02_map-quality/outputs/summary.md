# Map-quality CPU notebook r1b (20261102-030020)

Checks: 205 passed, 0 failed (before the export's privacy checks). Warnings: 0.

Post hoc exploratory data-quality check of the admission Tmax maps and the cached core-rule region, development patients only. It measures; it does not establish which values are wrong.

- Section M0 inputs: completed
- Section M1 per-patient map measurements: completed
- Section M2 summaries, flags and relation to difficulty: completed

- Excluded for missing inputs: {}
- Input notes: {}

## Pre-stated flags (all measured patients; shared-hard against other lesion patients)

- any blank brain slice: 0 of 99; hard 0/17, others 0/81; difference 0.0 [0.0, 0.0]
- an infarct-bearing slice is blank: 0 of 99; hard 0/17, others 0/81; difference 0.0 [0.0, 0.0]
- at least 10% of the infarct in zero-or-missing Tmax: 0 of 99; hard 0/17, others 0/81; difference 0.0 [0.0, 0.0]
- Tmax > 6 s at least twice as concentrated in the outer 5 mm as the brain is: 3 of 99; hard 1/17, others 2/81; difference 0.034 [-0.049, 0.164]
- Tmax > 6 s at least twice as concentrated in CSF-like tissue as the brain is: 57 of 99; hard 13/17, others 43/81; difference 0.234 [-0.002, 0.435]
- under half of the core-rule region inside Tmax > 6 s: 95 of 99; hard 17/17, others 77/81; difference 0.049 [0.012, 0.099]
- at least 10% of the core-rule region outside the brain mask: 22 of 99; hard 7/17, others 15/81; difference 0.227 [-0.012, 0.487]

## Medians

- tmax_nan_share: 0.000
- tmax_exact_zero_share: 0.000
- blank_slice_share: 0.000
- infarct_share_in_zero_or_missing_tmax: 0.000
- tmax6_rim_enrichment: 0.780
- tmax6_csf_enrichment: 2.142
- core_rule_share_in_tmax6: 0.167
- core_rule_share_outside_brainmask: 0.042
- eligible_mask_share_outside_brainmask: 0.009
- cache_vs_native_tmax6_dice_footprint: 0.848
- cache_vs_native_tmax6_dice_shared_region: 0.895
- infarct_share_outside_brainmask: 0.000
- core_rule_median_rel_cbf: 0.195

## Relation to model difficulty (Spearman, 95% interval)

- blank_slice_share: None  (n 98)
- infarct_share_in_zero_or_missing_tmax: 0.167 [-0.074, 0.378] (n 98)
- tmax6_rim_enrichment: -0.216 [-0.413, -0.015] (n 98)
- tmax6_csf_enrichment: -0.423 [-0.582, -0.251] (n 98)
- core_rule_share_in_tmax6: 0.399 [0.205, 0.555] (n 98)
- core_rule_share_outside_brainmask: -0.235 [-0.426, -0.026] (n 98)
- inbrain_core_rule_share_in_rim: -0.216 [-0.401, -0.015] (n 98)
- cache_vs_native_tmax6_dice_shared_region: 0.429 [0.266, 0.569] (n 98)
- tmax_exact_zero_share: -0.044 [-0.235, 0.157] (n 98)

## Reading notes

- A zero Tmax and a missing Tmax look the same on the sheets; this notebook counts them separately where the files allow.
- 'CSF-like' (-10 to 15 HU on the admission CT) and the 5 mm rim are coarse; enrichment above 1 means Tmax > 6 s is more concentrated there than the brain as a whole.
- The core-rule region is the cached rule (configured threshold 0.30); this notebook describes where it falls, not whether the rule is right.
- Whole-region measures use the full reference infarct or the full core-rule region as denominator; names starting 'inbrain_' use only the part inside the brain mask.
- Cache against native Tmax > 6 s: 'footprint' compares the cache's eligible region with the whole brain mask (masks differ); 'shared_region' restricts both to their common region.
- Patients with a missing required input, or a Tmax map not on the CT grid, are excluded and listed; nothing is substituted or interpolated before counting.
- Descriptive and exploratory. Nothing here changes a frozen result.
