# Anatomy and error-location CPU notebook r1b (20261102-054530)

Checks: 969 passed, 0 failed (before the export's privacy checks). Warnings: 0.

Post hoc exploratory development analysis. Geometric and intensity descriptions; not anatomical or clinical judgements.

- Section E0 inputs and shared-hard set: completed
- Section E1 per-patient anatomy, tissue state, distance and treatment: completed
- Section E2 summaries: completed
- Section E3 case images for inspection: completed

- Follow-up run 20261101-233757; predictability run 20261101-193936; map-quality run 20261102-030020; negative-Tmax run 20261102-041426
- Input notes: {}
- Treatment-like baseline headers: {'door to groin': {'files_with_header': 99, 'non_blank': 0}}

## Boundary bands, pooled volume shares (supplied brain mask; outer surface after filling holes)

- reference / all measured (n 99, 3356.77 ml): outside_mask_over_5mm 0.0047, outside_mask_0_5mm 0.0164, internal_mask_hole 0.0, inside_0_5mm 0.1205, inside_5_15mm 0.3636, inside_over_15mm 0.4949
- reference / shared-hard (n 17, 79.87 ml): outside_mask_over_5mm 0.0004, outside_mask_0_5mm 0.0075, internal_mask_hole 0.0, inside_0_5mm 0.0636, inside_5_15mm 0.3116, inside_over_15mm 0.6169
- reference / other lesion patients (n 81, 3276.9 ml): outside_mask_over_5mm 0.0048, outside_mask_0_5mm 0.0166, internal_mask_hole 0.0, inside_0_5mm 0.1219, inside_5_15mm 0.3649, inside_over_15mm 0.4919
- correct / all measured (n 99, 1187.48 ml): outside_mask_over_5mm 0.0007, outside_mask_0_5mm 0.0048, internal_mask_hole 0.0, inside_0_5mm 0.0963, inside_5_15mm 0.377, inside_over_15mm 0.5212
- correct / shared-hard (n 17, 0.41 ml): outside_mask_over_5mm 0.0, outside_mask_0_5mm 0.0, internal_mask_hole 0.0, inside_0_5mm 0.0181, inside_5_15mm 0.1558, inside_over_15mm 0.8261
- correct / other lesion patients (n 81, 1187.07 ml): outside_mask_over_5mm 0.0007, outside_mask_0_5mm 0.0048, internal_mask_hole 0.0, inside_0_5mm 0.0963, inside_5_15mm 0.3771, inside_over_15mm 0.5211
- false_mark / all measured (n 99, 1168.36 ml): outside_mask_over_5mm 0.0009, outside_mask_0_5mm 0.0056, internal_mask_hole 0.0, inside_0_5mm 0.1049, inside_5_15mm 0.2824, inside_over_15mm 0.6062
- false_mark / shared-hard (n 17, 187.3 ml): outside_mask_over_5mm 0.0003, outside_mask_0_5mm 0.0046, internal_mask_hole 0.0, inside_0_5mm 0.0849, inside_5_15mm 0.2826, inside_over_15mm 0.6275
- false_mark / other lesion patients (n 81, 969.81 ml): outside_mask_over_5mm 0.001, outside_mask_0_5mm 0.0059, internal_mask_hole 0.0, inside_0_5mm 0.1022, inside_5_15mm 0.2836, inside_over_15mm 0.6074
- missed / all measured (n 99, 2169.29 ml): outside_mask_over_5mm 0.0068, outside_mask_0_5mm 0.0227, internal_mask_hole 0.0, inside_0_5mm 0.1337, inside_5_15mm 0.3562, inside_over_15mm 0.4805
- missed / shared-hard (n 17, 79.46 ml): outside_mask_over_5mm 0.0004, outside_mask_0_5mm 0.0075, internal_mask_hole 0.0, inside_0_5mm 0.0638, inside_5_15mm 0.3124, inside_over_15mm 0.6158
- missed / other lesion patients (n 81, 2089.83 ml): outside_mask_over_5mm 0.0071, outside_mask_0_5mm 0.0233, internal_mask_hole 0.0, inside_0_5mm 0.1364, inside_5_15mm 0.3579, inside_over_15mm 0.4753

## Relation to performance (Spearman with mean Dice of the five single models at S_TD; POSITIVE = BETTER; size-adjusted = residual after one linear fit on log volume, refitted per resample)

- reference__outside_mask_0_5mm: raw 0.443 [0.268, 0.587]; size-adjusted 0.023 [-0.163, 0.213]; with log volume 0.617 (n 98)
- reference__inside_0_5mm: raw 0.218 [0.007, 0.411]; size-adjusted -0.043 [-0.209, 0.135]; with log volume 0.389 (n 98)
- false_mark__outside_mask_0_5mm: raw 0.006 [-0.218, 0.221]; size-adjusted 0.11 [-0.089, 0.3]; with log volume -0.006 (n 98)
- false_mark__inside_0_5mm: raw 0.213 [0.023, 0.397]; size-adjusted 0.091 [-0.098, 0.275]; with log volume 0.34 (n 98)
- missed__inside_0_5mm: raw 0.251 [0.029, 0.447]; size-adjusted -0.001 [-0.182, 0.171]; with log volume 0.389 (n 98)
- missed__inside_over_15mm: raw -0.047 [-0.24, 0.161]; size-adjusted 0.03 [-0.158, 0.22]; with log volume -0.231 (n 98)
- reference__tmax_0_2_share_of_valid: raw -0.019 [-0.225, 0.177]; size-adjusted -0.011 [-0.2, 0.187]; with log volume 0.039 (n 97)
- reference__tmax_2_4_share_of_valid: raw -0.362 [-0.527, -0.179]; size-adjusted -0.239 [-0.402, -0.044]; with log volume -0.25 (n 97)
- reference__tmax_4_6_share_of_valid: raw -0.348 [-0.547, -0.133]; size-adjusted -0.311 [-0.461, -0.119]; with log volume -0.225 (n 97)
- reference__rel_cbf_median: raw -0.7 [-0.806, -0.56]; size-adjusted -0.626 [-0.728, -0.476]; with log volume -0.363 (n 97)
- reference__hu_minus_reference: raw -0.221 [-0.415, -0.006]; size-adjusted -0.081 [-0.27, 0.111]; with log volume -0.126 (n 98)
- reference__occl_dist_median_mm: raw -0.35 [-0.528, -0.15]; size-adjusted -0.268 [-0.473, -0.064]; with log volume -0.066 (n 95)
- reference__occl_dist_over_40mm_share: raw -0.38 [-0.547, -0.186]; size-adjusted -0.274 [-0.464, -0.069]; with log volume -0.098 (n 95)
- reference_piece_centroids_over_40mm_share: raw -0.212 [-0.408, 0.003]; size-adjusted -0.208 [-0.391, -0.018]; with log volume 0.012 (n 95)

## TICI as recorded (lesion patients)

- 2b: 2 (hard 0, others 2); mean single-model Dice 0.153; median Tmax>6 fraction overlapping follow-up infarct 0.0982
- 2c: 12 (hard 2, others 10); mean single-model Dice 0.322; median Tmax>6 fraction overlapping follow-up infarct 0.1685
- 3: 54 (hard 10, others 44); mean single-model Dice 0.201; median Tmax>6 fraction overlapping follow-up infarct 0.0276
- not recorded: 30 (hard 5, others 25); mean single-model Dice 0.27; median Tmax>6 fraction overlapping follow-up infarct 0.0793

- Occlusion annotation: {'present': 95, 'empty': 4}; reference tissue for CBF/CBV ratios available in 99 patients
- Hard against others for every measure: E2_hard_vs_others.csv (medians, bootstrap interval of the difference, not size-matched).

- Case images: 10 in case_images_PRIVATE (patient images; not in the bundle)

## Reading notes

- Classes on the native grid: reference = follow-up infarct mask; correct = marked and reference; false mark = marked, not reference; missed = reference, not marked. Marks are mean(tree_TD, A1) at S_TD from the 2 mm grid, mapped by nearest neighbour.
- Bands use distance from the supplied brain mask: outside the outer surface (0-5 mm, over 5 mm), internal mask holes, and inside at 0-5, 5-15, over 15 mm from the outer surface. Outside-mask reference tissue is kept.
- Proximity to the mask boundary does not establish that tissue is not brain: the outer cortex is brain.
- Valid Tmax = finite and above 0; zero, negative and non-finite values are excluded here (counted as 'no valid Tmax'); this does not establish that they are missing measurements. Tmax bands are in stored units. Low Tmax does not establish that nothing was visible at admission.
- CBF/CBV ratios use each patient's tissue with valid Tmax below 4, positive CBF and CBV, and CT 15-60 HU; under 20 ml of such tissue gives 'unavailable'. CT is compared as an HU difference.
- Occlusion distance is straight-line (world mm), not distance along a vessel, and does not demonstrate emboli. No side comparison is made.
- 'Fraction of Tmax>6 overlapping follow-up infarct' is not a measure of salvage.
- Case images are illustrative and unblinded (their headings show group and Dice).
- Descriptive and exploratory. Nothing here changes a frozen result.
