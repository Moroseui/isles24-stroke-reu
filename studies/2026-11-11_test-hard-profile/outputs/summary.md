# Test hard-profile CPU notebook r1b (20261111-121101)

Checks: 992 passed, 0 failed (before the export's privacy checks). Warnings: 0. Exclusions: 0.

POST HOC and EXPLORATORY, on held-out patients that have already been examined. Not a second test. The frozen F3 result is unchanged and stays the primary result.

- Section T0 development inputs: completed
- Section T1 development measures and the reconstruction gate: completed
- Section T2 development statistics: completed
- Section T3 seal: completed
- Section U0 approval, seal and test inventory: completed
- Section U1 test-patient measures: completed
- Section U2 difficulty scores from the recorded tables: completed
- Section U3 test statistics and reading: completed

- Stage 1 seal SHA-256: f3bfd18f3c2a2cd1528a6cc1bd70fda94cb5788abb29d00fcdd3998db6f48cbd
- Approved runs: anatomy 20261102-054530; follow-up 20261101-233757; predictability 20261101-193936
- Development gate: 7623 values compared with the anatomy r1b table; historical correlations reproduced for 5 measures

## Reading (fixed rule; the unrounded interval decides)

**Supports the development association in this post hoc test-cohort analysis**

- Primary: relative CBF in eligible infarct tissue against the frozen A1 model's Dice at S, partial rank correlation given the 2 mm reference volume.
- Inside the development interval: False (not a formal agreement test).
- Secondaries with the expected (negative) sign: 3 of 4 computed. No claim rests on them.
- Sensitivity 2: {'status': 'available', 'rows': 500, 'families': ['A1', 'A0_ct_maps', 'A1_pnorm_v2', 'tree', 'tree_TD'], 'folds': [0, 1, 2, 4]}
- Test stage runs with this code so far: 1

## Statistics (estimate [95% patient-bootstrap interval]; POSITIVE = higher Dice)

- development / A1 at S / reference__rel_cbf_median: n 97; partial rank -0.559 [-0.690, -0.392]; leave-one-out -0.591 to -0.543; raw Spearman -0.631 [-0.756, -0.469]; historical residual-only -0.553 [-0.670, -0.400]
- development / A1 at S / reference__tmax_4_6_share_of_valid: n 97; partial rank -0.213 [-0.401, -0.014]; leave-one-out -0.235 to -0.181; raw Spearman -0.304 [-0.495, -0.097]; historical residual-only -0.270 [-0.436, -0.067]
- development / A1 at S / reference__tmax_2_4_share_of_valid: n 97; partial rank -0.168 [-0.360, 0.038]; leave-one-out -0.196 to -0.139; raw Spearman -0.288 [-0.452, -0.086]; historical residual-only -0.172 [-0.338, 0.029]
- development / A1 at S / reference__occl_dist_median_mm: n 95; partial rank -0.374 [-0.546, -0.165]; leave-one-out -0.418 to -0.353; raw Spearman -0.324 [-0.492, -0.117]; historical residual-only -0.274 [-0.451, -0.066]
- development / A1 at S / reference__occl_dist_over_40mm_share: n 95; partial rank -0.384 [-0.544, -0.192]; leave-one-out -0.410 to -0.363; raw Spearman -0.351 [-0.516, -0.152]; historical residual-only -0.271 [-0.441, -0.060]
- development / five-model mean at S_TD / reference__rel_cbf_median: n 97; partial rank -0.672 [-0.778, -0.531]; leave-one-out -0.696 to -0.656; raw Spearman -0.700 [-0.805, -0.558]; historical residual-only -0.626 [-0.728, -0.477]
- development / five-model mean at S_TD / reference__tmax_4_6_share_of_valid: n 97; partial rank -0.274 [-0.457, -0.069]; leave-one-out -0.304 to -0.239; raw Spearman -0.348 [-0.538, -0.140]; historical residual-only -0.311 [-0.464, -0.122]
- development / five-model mean at S_TD / reference__tmax_2_4_share_of_valid: n 97; partial rank -0.271 [-0.451, -0.069]; leave-one-out -0.310 to -0.236; raw Spearman -0.362 [-0.521, -0.168]; historical residual-only -0.239 [-0.402, -0.040]
- development / five-model mean at S_TD / reference__occl_dist_median_mm: n 95; partial rank -0.427 [-0.583, -0.238]; leave-one-out -0.462 to -0.406; raw Spearman -0.350 [-0.519, -0.154]; historical residual-only -0.268 [-0.449, -0.069]
- development / five-model mean at S_TD / reference__occl_dist_over_40mm_share: n 95; partial rank -0.439 [-0.588, -0.247]; leave-one-out -0.466 to -0.415; raw Spearman -0.380 [-0.545, -0.179]; historical residual-only -0.274 [-0.451, -0.071]
- test / A1 at S / reference__rel_cbf_median: n 24; partial rank -0.737 [-0.888, -0.426]; leave-one-out -0.806 to -0.687; raw Spearman -0.718 [-0.857, -0.443]; historical residual-only -0.740 [-0.883, -0.334]
- test / A1 at S / reference__tmax_4_6_share_of_valid: n 24; partial rank -0.080 [-0.491, 0.418]; leave-one-out -0.188 to 0.081; raw Spearman -0.132 [-0.503, 0.306]; historical residual-only -0.080 [-0.498, 0.414]
- test / A1 at S / reference__tmax_2_4_share_of_valid: n 24; partial rank 0.096 [-0.409, 0.565]; leave-one-out 0.011 to 0.311; raw Spearman -0.049 [-0.473, 0.390]; historical residual-only 0.050 [-0.386, 0.481]
- test / A1 at S / reference__occl_dist_median_mm: n 24; partial rank -0.406 [-0.690, 0.016]; leave-one-out -0.511 to -0.348; raw Spearman -0.203 [-0.535, 0.192]; historical residual-only -0.279 [-0.631, 0.076]
- test / A1 at S / reference__occl_dist_over_40mm_share: n 24; partial rank -0.507 [-0.775, -0.045]; leave-one-out -0.596 to -0.451; raw Spearman -0.383 [-0.681, 0.059]; historical residual-only -0.417 [-0.740, 0.034]
- test / E6 at S (sensitivity 1) / reference__rel_cbf_median: n 24; partial rank -0.726 [-0.880, -0.413]; leave-one-out -0.795 to -0.672; raw Spearman -0.706 [-0.853, -0.438]; historical residual-only -0.743 [-0.875, -0.332]
- test / E6 at S (sensitivity 1) / reference__tmax_4_6_share_of_valid: n 24; partial rank -0.092 [-0.511, 0.442]; leave-one-out -0.204 to 0.071; raw Spearman -0.144 [-0.516, 0.297]; historical residual-only -0.093 [-0.504, 0.398]
- test / E6 at S (sensitivity 1) / reference__tmax_2_4_share_of_valid: n 24; partial rank 0.102 [-0.397, 0.553]; leave-one-out 0.019 to 0.292; raw Spearman -0.049 [-0.463, 0.371]; historical residual-only 0.061 [-0.376, 0.486]
- test / E6 at S (sensitivity 1) / reference__occl_dist_median_mm: n 24; partial rank -0.423 [-0.716, 0.005]; leave-one-out -0.531 to -0.366; raw Spearman -0.211 [-0.553, 0.181]; historical residual-only -0.293 [-0.645, 0.069]
- test / E6 at S (sensitivity 1) / reference__occl_dist_over_40mm_share: n 24; partial rank -0.526 [-0.802, -0.055]; leave-one-out -0.618 to -0.468; raw Spearman -0.395 [-0.698, 0.042]; historical residual-only -0.428 [-0.751, 0.024]
- test / five-family fold mean at S-own (sensitivity 2) / reference__rel_cbf_median: n 24; partial rank -0.801 [-0.913, -0.536]; leave-one-out -0.841 to -0.761; raw Spearman -0.753 [-0.869, -0.515]; historical residual-only -0.779 [-0.897, -0.429]
- test / five-family fold mean at S-own (sensitivity 2) / reference__tmax_4_6_share_of_valid: n 24; partial rank -0.147 [-0.531, 0.316]; leave-one-out -0.277 to 0.025; raw Spearman -0.203 [-0.546, 0.216]; historical residual-only -0.165 [-0.541, 0.278]
- test / five-family fold mean at S-own (sensitivity 2) / reference__tmax_2_4_share_of_valid: n 24; partial rank -0.053 [-0.500, 0.437]; leave-one-out -0.144 to 0.146; raw Spearman -0.211 [-0.579, 0.231]; historical residual-only -0.119 [-0.497, 0.329]
- test / five-family fold mean at S-own (sensitivity 2) / reference__occl_dist_median_mm: n 24; partial rank -0.470 [-0.721, -0.056]; leave-one-out -0.563 to -0.416; raw Spearman -0.203 [-0.545, 0.212]; historical residual-only -0.330 [-0.614, 0.029]
- test / five-family fold mean at S-own (sensitivity 2) / reference__occl_dist_over_40mm_share: n 24; partial rank -0.616 [-0.837, -0.218]; leave-one-out -0.701 to -0.567; raw Spearman -0.436 [-0.712, -0.049]; historical residual-only -0.483 [-0.737, -0.075]

## Coverage

- development: {"patients": 99, "measured": 99, "excluded": {}, "lesion_patients_measured": 98, "reference_tissue_available": 98, "relative_cbf_usable": 97, "occlusion_annotation": {"present": 95, "empty": 3}, "occlusion_distance_usable": 95}
- test: {"patients": 25, "measured": 25, "excluded": {}, "lesion_patients_measured": 24, "reference_tissue_available": 24, "relative_cbf_usable": 24, "occlusion_annotation": {"present": 24}, "occlusion_distance_usable": 24}
- Per-patient coverage shares and reference-tissue volumes: U3_coverage.json. Descriptive medians (reference, missed and false-mark tissue): U3_descriptive.json.

## Reading notes

- 'Relative CBF in eligible infarct tissue' is the median CBF of reference-infarct voxels inside the brain mask with finite positive Tmax and CBF, divided by the median CBF of the patient's own reference tissue (inside the brain mask, Tmax above 0 and below 4, CT 15 to 60 HU, positive CBF and CBV, at least 20 ml). A higher ratio does not establish physiological normality or explain why the tissue later infarcted. A patient with no usable CBV map, or under 20 ml of reference tissue, has no ratio.
- The partial rank correlation removes the volume rank from both the measure and the Dice. Development figures for it are computed here for the first time; anatomy r1b's -0.63 is the historical residual-only statistic against the five-model mean, shown as such.
- The follow-up reference mask defines where the measure is taken, so nothing here shows what was visible at admission.
- Missed and false-mark rows on test use the frozen A1 model's sealed mask at S, mapped to the CT grid by nearest neighbour: they are A1-specific. Development rows use mean(tree_TD, A1) at S_TD.
- Sensitivity 2 differs from the development definition in fold averaging and in the amount rule: supporting evidence, not an identical reproduction.
- Per-patient test Dice was known before this check. The measures, scores, statistics and reading rule were fixed and sealed in Stage 1 before any test measure was computed.
- Not opened: the 24 reserve patients, any test outcome or clinical file, any follow-up image, any model checkpoint. No model was run.
