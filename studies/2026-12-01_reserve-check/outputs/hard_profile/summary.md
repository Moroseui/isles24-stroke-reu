# Reserve check, notebook 2: hard profile and lesion pattern, R1 (20261203-204742)

Checks: 541 passed, 0 failed (before the export's privacy checks). Warnings: 0. Exclusions: 0.

A blind check on patients whose infarcts no one in the project has seen, with the question, statistics and reading rule fixed in advance (reserve_check_plan_r1). It does not replace the 25-patient frozen test, which stays the primary result.

- Section T0 development inputs: completed
- Section T1 development measures and the reconstruction gate: completed
- Section T2 development statistics: completed
- Section T3 seal: completed
- Section U0 approval, seal and reserve inventory: completed
- Section U1 reserve-patient measures: completed
- Section U2 difficulty scores from notebook 1's rows: completed
- Section U3 reserve statistics and reading: completed
- Section U4 Q3 lesion pattern (descriptive): completed

- Stage 1 seal SHA-256: 605d0ea4fb7644afa810dcd85c62d346620c74f613aab0e123e3c1bcced17c96
- Approved runs: anatomy 20261102-054530; follow-up 20261101-233757; predictability 20261101-193936
- Development gate: 7623 values compared with the anatomy r1b table; historical correlations reproduced for 5 measures
- Development statistics equal to the 11 Nov seal's: True
- Reserve patients: 24; evaluated by notebook 1: 24; excluded by notebook 1 (documented input defects): 0

## Q1 reading (fixed rule; the unrounded interval decides)

**supports the association in blind patients** (observed direction: negative)

- Primary: relative CBF in eligible infarct tissue against the frozen A1 model's Dice at S, partial rank correlation given the 2 mm reference volume.
- Inside the development interval: True (not a formal agreement test).
- Secondaries with the expected (negative) sign: 3 of 4 computed. No claim rests on them.
- Sensitivity 2: {'status': 'not used (R1)', 'reason': "the fold-transfer rows exist only for the 25 test patients; the reserve plan's only alternative score is E6 at S"}
- Reserve stage runs with this code so far: 1
- Follow-up mask read starts (R1, batch 7; recorded after U0 passed, before the first voxel was read): 1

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
- reserve / A1 at S / reference__rel_cbf_median: n 23; partial rank -0.669 [-0.832, -0.317]; leave-one-out -0.727 to -0.592; raw Spearman -0.563 [-0.788, -0.236]; historical residual-only -0.590 [-0.806, -0.217]
- reserve / A1 at S / reference__tmax_4_6_share_of_valid: n 23; partial rank -0.322 [-0.685, 0.167]; leave-one-out -0.470 to -0.219; raw Spearman -0.153 [-0.629, 0.394]; historical residual-only -0.391 [-0.710, 0.093]
- reserve / A1 at S / reference__tmax_2_4_share_of_valid: n 23; partial rank 0.017 [-0.364, 0.420]; leave-one-out -0.161 to 0.106; raw Spearman 0.209 [-0.221, 0.589]; historical residual-only 0.169 [-0.258, 0.471]
- reserve / A1 at S / reference__occl_dist_median_mm: n 23; partial rank -0.601 [-0.798, -0.225]; leave-one-out -0.667 to -0.529; raw Spearman -0.200 [-0.581, 0.296]; historical residual-only -0.318 [-0.673, 0.116]
- reserve / A1 at S / reference__occl_dist_over_40mm_share: n 23; partial rank -0.647 [-0.817, -0.287]; leave-one-out -0.702 to -0.583; raw Spearman -0.300 [-0.647, 0.188]; historical residual-only -0.331 [-0.700, 0.066]
- reserve / E6 at S (sensitivity 1) / reference__rel_cbf_median: n 23; partial rank -0.681 [-0.846, -0.326]; leave-one-out -0.748 to -0.602; raw Spearman -0.581 [-0.802, -0.248]; historical residual-only -0.620 [-0.817, -0.209]
- reserve / E6 at S (sensitivity 1) / reference__tmax_4_6_share_of_valid: n 23; partial rank -0.263 [-0.648, 0.248]; leave-one-out -0.421 to -0.161; raw Spearman -0.114 [-0.594, 0.435]; historical residual-only -0.317 [-0.686, 0.142]
- reserve / E6 at S (sensitivity 1) / reference__tmax_2_4_share_of_valid: n 23; partial rank -0.070 [-0.461, 0.343]; leave-one-out -0.243 to 0.013; raw Spearman 0.136 [-0.285, 0.512]; historical residual-only 0.039 [-0.338, 0.413]
- reserve / E6 at S (sensitivity 1) / reference__occl_dist_median_mm: n 23; partial rank -0.644 [-0.814, -0.318]; leave-one-out -0.695 to -0.588; raw Spearman -0.247 [-0.611, 0.236]; historical residual-only -0.396 [-0.705, 0.090]
- reserve / E6 at S (sensitivity 1) / reference__occl_dist_over_40mm_share: n 23; partial rank -0.711 [-0.851, -0.414]; leave-one-out -0.760 to -0.661; raw Spearman -0.363 [-0.689, 0.105]; historical residual-only -0.485 [-0.743, -0.028]

## Coverage

- development: {"patients": 99, "measured": 99, "excluded": {}, "lesion_patients_measured": 98, "reference_tissue_available": 98, "relative_cbf_usable": 97, "occlusion_annotation": {"present": 95, "empty": 3}, "occlusion_distance_usable": 95}
- reserve: {"patients": 24, "measured": 24, "excluded": {}, "lesion_patients_measured": 23, "reference_tissue_available": 23, "relative_cbf_usable": 23, "occlusion_annotation": {"present": 23}, "occlusion_distance_usable": 23}
- Per-patient coverage shares and reference-tissue volumes: U3_coverage.json. Descriptive medians (reference, missed and false-mark tissue): U3_descriptive.json.

## Q3, lesion pattern (descriptive; no reading)

- Classes (primary order): {"no infarct": 1, "single-lesion-dominant": 9, "scattered": 8, "mixed": 6}; class changes with the order: 0
- Mean Dice of A1 at S by class: Q3_table_by_pattern.csv (classes with fewer than 5 patients are counts only).
- Q3: relative CBF against A1 at S, given the 2 mm volume AND the largest share: n 23; -0.666 [-0.840, -0.306]; leave-one-out -0.734 to -0.569
- Q3 (same patients): relative CBF against A1 at S, given the 2 mm volume only: n 23; -0.669 [-0.832, -0.317]; leave-one-out -0.727 to -0.592

## Reading notes

- 'Relative CBF in eligible infarct tissue' is the median CBF of reference-infarct voxels inside the brain mask with finite positive Tmax and CBF, divided by the median CBF of the patient's own reference tissue (inside the brain mask, Tmax above 0 and below 4, CT 15 to 60 HU, positive CBF and CBV, at least 20 ml). A higher ratio does not establish physiological normality or explain why the tissue later infarcted. A patient with no usable CBV map, or under 20 ml of reference tissue, has no ratio.
- The partial rank correlation removes the volume rank from both the measure and the Dice. The development figures are the 11 Nov check's, reproduced exactly here before any reserve file was opened.
- The follow-up reference mask defines where the measure is taken, so nothing here shows what was visible at admission.
- Missed and false-mark rows on the reserve use the frozen A1 model's sealed mask at S, mapped to the CT grid by nearest neighbour: they are A1-specific. Development rows use mean(tree_TD, A1) at S_TD.
- An inconclusive reading is informative but is not proof of no association: with 24 patients, a true value at the development figure gives roughly an 80% chance of an interval below zero (the plan's estimate).
- The measures, scores, statistics, reading rule and the Q3 pattern rule were sealed in Stage 1, and that seal was recorded in notebook 1's freeze record before any reserve file was opened.
- The pattern labels are operational descriptions of lesion shape and distribution; they do not establish micro-occlusions or any vascular mechanism in a patient.
- Not opened: the 25 test patients' files, any outcome or clinical file, any follow-up image, any model checkpoint. No model was run.
