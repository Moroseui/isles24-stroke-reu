# Reserve check, notebook 2: hard profile and lesion pattern, R1 (20261201-211657)

Checks: 724 passed, 0 failed (before the export's privacy checks). Warnings: 0. Exclusions: 0.

A blind check on patients whose infarcts no one in the project has seen, with the question, statistics and reading rule fixed in advance (reserve_check_plan_r1). It does not replace the 25-patient frozen test, which stays the primary result.

- Section T0 development inputs: completed
- Section T1 development measures and the reconstruction gate: completed
- Section T2 development statistics: completed
- Section T3 seal: completed
- Section U0 approval, seal and reserve inventory: not started (Stage 1 only: the approval setting is empty)
- Section U1 reserve-patient measures: not started (Stage 1 only: the approval setting is empty)
- Section U2 difficulty scores from notebook 1's rows: not started (Stage 1 only: the approval setting is empty)
- Section U3 reserve statistics and reading: not started (Stage 1 only: the approval setting is empty)
- Section U4 Q3 lesion pattern (descriptive): not started (Stage 1 only: the approval setting is empty)

- Stage 1 seal SHA-256: 605d0ea4fb7644afa810dcd85c62d346620c74f613aab0e123e3c1bcced17c96
- Approved runs: anatomy 20261102-054530; follow-up 20261101-233757; predictability 20261101-193936
- Development gate: 7623 values compared with the anatomy r1b table; historical correlations reproduced for 5 measures
- Development statistics equal to the 11 Nov seal's: True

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

## Reading notes

- 'Relative CBF in eligible infarct tissue' is the median CBF of reference-infarct voxels inside the brain mask with finite positive Tmax and CBF, divided by the median CBF of the patient's own reference tissue (inside the brain mask, Tmax above 0 and below 4, CT 15 to 60 HU, positive CBF and CBV, at least 20 ml). A higher ratio does not establish physiological normality or explain why the tissue later infarcted. A patient with no usable CBV map, or under 20 ml of reference tissue, has no ratio.
- The partial rank correlation removes the volume rank from both the measure and the Dice. The development figures are the 11 Nov check's, reproduced exactly here before any reserve file was opened.
- The follow-up reference mask defines where the measure is taken, so nothing here shows what was visible at admission.
- Missed and false-mark rows on the reserve use the frozen A1 model's sealed mask at S, mapped to the CT grid by nearest neighbour: they are A1-specific. Development rows use mean(tree_TD, A1) at S_TD.
- An inconclusive reading is informative but is not proof of no association: with 24 patients, a true value at the development figure gives roughly an 80% chance of an interval below zero (the plan's estimate).
- The measures, scores, statistics, reading rule and the Q3 pattern rule were sealed in Stage 1, and that seal was recorded in notebook 1's freeze record before any reserve file was opened.
- The pattern labels are operational descriptions of lesion shape and distribution; they do not establish micro-occlusions or any vascular mechanism in a patient.
- Not opened: the 25 test patients' files, any outcome or clinical file, any follow-up image, any model checkpoint. No model was run.
