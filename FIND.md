# Finding things

Every study has one folder under `studies/`, named by the date it ran and a short name. Each folder's README says what was asked, what ran, on which patients, what came out and how we know it ran. Its MANIFEST.csv says where each file came from.

- **A number or figure:** look it up in [`CLAIMS.csv`](CLAIMS.csv). Each row names the study folder, the file and the place in the file.
- **A source in Drive or Colab:** look it up in [`INVENTORY.csv`](INVENTORY.csv). Each row says whether it is in this repository, stays where it is, or is a duplicate.
- **How the work was done overall:** see [`docs/METHODS.md`](docs/METHODS.md).
- **Something held back:** see [`held-privately.md`](held-privately.md).
- **Per-patient tables with recovery scores, and which patients were in each test set:** see the note in [`data/NOTICE.md`](data/NOTICE.md#per-patient-tables-with-recovery-scores); the patient split is in [`studies/2026-09-25_sprint10-reproduction/outputs/inputs/`](studies/2026-09-25_sprint10-reproduction/outputs/inputs/).

The one-line answers below are short summaries; each study's README gives the numbers with their intervals and the files they come from.

## By research question

### Data and setup

- [data and setup](studies/2026-09-05_data-and-setup/) (5 Sep). Was the ISLES'24 training archive downloaded intact, copied to Drive and checked, and was a working runtime in place? Yes: the archive matched its published size and MD5 in both copies, 99 eligible patients were verified with labels unopened, and every runtime setup step finished with return code 0.
- [source extract](studies/2026-09-14_source-extract/) (14 Sep). Can the full ISLES'24 training archive be downloaded, checked and mirrored to Drive? Yes: 1314 files verified (size and MD5), extracted and mirrored; the same run then failed quality control (24 volumes) and trained nothing.
- [qc anatomy](studies/2026-09-25_qc-anatomy/) (25 Sep). How much of each patient's eligible tissue does the brain mask cover? Median 99%, minimum 81%; 3 of 99 patients fall below 90%.
- [mri target check](studies/2026-10-17_mri-target-check/) (17 Oct). Are follow-up DWI and ADC usable as an auxiliary training target for the CT network? Files and grids complete for all 99; DWI matches its lesion mask well (median AUC 0.959), ADC less so (0.734); no b-value sidecars.
- [preservation](studies/2026-11-02_preservation/) (2 Nov). Can every key development file in the project's Drive be listed and fingerprinted so later copies can be checked? Yes: 23,035 entries listed and 6,068 of the 6,069 selected files fingerprinted (1 read error); test material and locked folders were not opened.

### Predicting the infarct: simple baselines and boosted trees

- [ambitious sprint v2](studies/2026-09-09_ambitious-sprint-v2/) (9 Sep). Can one unattended run build a 2 mm feature cache and train boosted-tree voxel models, plus a first recovery model? It ran end to end in 147.5 minutes; Model 1 reached mean Dice 0.173 and Model 2 0.147 on 30 scoring patients, and for recovery the clinical values (AUC 0.764) did better than image volumes (0.552).
- [baselines](studies/2026-09-09_baselines/) (9 Sep). How well do a simple clinical rule and a logistic regression on six measurements predict the infarct? Poorly: mean Dice 0.070 for the clinical rule and 0.155 for the logistic regression on 30 scoring patients; both marked far too much tissue.
- [sprint3 cache experiments](studies/2026-09-13_sprint3-cache-experiments/) (13 Sep). Which change to the tree recipe (calibrated training, hybrid amount, territory, ablations) predicts the infarct best? Calibrated training and dropping the slice-position feature reached about 0.26 Dice on infarcts of at least 5 ml against 0.233, with widely overlapping intervals; the treatment test was not possible.
- [rotated cv](studies/2026-09-16_rotated-cv/) (16 Sep). With every development patient rotated through the held-out role, which tree recipe is best? D (no slice position, smoothed) at 0.199, +0.030 over the starting recipe A.
- [seeds features](studies/2026-09-22_seeds-features/) (22 Sep). Do training seeds or patient-level clinical information change the tree? Seeds barely; no clinical arm beat D (0.206), and re-setting the amount lowered Dice.
- [expanded clinical](studies/2026-09-23_expanded-clinical/) (23 Sep). Do more admission-time clinical fields help the tree? No: 0.179 with the expanded fields against 0.206 imaging only (−0.027, −0.050 to −0.005).
- [tree cta ablations](studies/2026-09-25_tree-cta-ablations/) (25 Sep). Do angiogram, clinical, Circle of Willis or per-patient normalization features improve the reference tree? Angiogram features changed nothing, clinical and Circle of Willis features made it worse, and per-patient normalization gave a small gain (+0.008, 0.000 to 0.016).
- [normalization](studies/2026-09-26_normalization/) (26 Sep). Which per-patient normalization of the tree's features holds up across split arrangements, and which is frozen for later use? Normalization helped in 5 of 5 arrangements (about +0.007 Dice); T_pnorm_mtt was selected and frozen.
- [tensor voxel](studies/2026-10-17_tensor-voxel/) (17 Oct). Does a low-rank weight tensor over each voxel's neighbourhood rank infarct voxels better than an unconstrained one? Slightly (+0.003 mean Dice) but below the bar; NOT PROMISING, and fusing it with the current average NOT USEFUL.
- [tree objective](studies/2026-10-18_tree-objective/) (18 Oct). Does retraining the tree with voxel weighting or within-patient ranking place tissue better? No: ranking changed pooled Dice by -0.002, NOT PROMISING; the control reproduced the Sprint 8 tree exactly.
- [distance repair](studies/2026-10-24_distance-repair/) (24 Oct). Does computing the distance from the annotation at its own resolution improve the tree? The tree alone met the screening rule (+0.014 mean Dice), but not in combination with A1 (+0.007), so the repair was not carried into the final recipe.
- [tree exclusion](studies/2026-11-02_tree-exclusion/) (2 Nov). Does the distance-repaired tree do better when trained without the patients whose infarct the admission maps explain least? No: tree Dice changed by -0.0023 (no better than random drops), and the pre-set screening rule was not met.

### Predicting the infarct: neural networks (U-Net, nnU-Net)

- [sprint5 learned context](studies/2026-09-13_sprint5-learned-context/) (13 Sep). Does a small 3D U-Net on the cached features beat 2 mm smoothing of the tree? No: its best variant scored 0.226 against 0.215, with a paired interval that includes zero (−0.016 to +0.043).
- [source images](studies/2026-09-14_source-images/) (14 Sep). Does nnU-Net on the source perfusion maps (with or without CTA) beat the tree? No: on 30 development-validation patients the reference tree scored 0.215, nnU-Net 0.138 (maps) and 0.175 (maps + CTA).
- [maps all models](studies/2026-09-22_maps-all-models/) (22 Sep). What do every model's held-out maps look like, and how do the models handle infarcts under 5 ml? Maps for 15 models; on the 28 small-lesion patients every model scored 0.020 to 0.035 and marked far more tissue than the lesion.
- [unet clinical](studies/2026-09-22_unet-clinical/) (22 Sep). How does a small 3-D U-Net do under the rotated protocol, and does clinical information help it? 0.204 without clinical inputs; reperfusion grade +0.012 (interval includes zero); baseline fields and FiLM no help.
- [trees vs unet](studies/2026-09-23_trees-vs-unet/) (23 Sep). On identical folds, does the U-Net place the infarct better than tree D once the amount is held equal? No: level with its own amount (−0.002) and slightly behind at D's amount (−0.010); every interval includes zero.
- [nnunet onebook](studies/2026-09-25_nnunet-onebook/) (25 Sep). Can one notebook train and score the three nnU-Net arms after a short smoke run? The smoke gate passed for all three arms, but the first full run stopped at its input check (an infarct mostly outside the brain mask) before any training.
- [nnunet all arms](studies/2026-09-26_nnunet-all-arms/) (26 Sep). Does nnU-Net on CT maps, with or without the angiogram, beat the reference tree? No; nnU-Net with the angiogram reached Dice 0.200 against the tree's 0.208 (difference -0.008, -0.032 to 0.014), while the follow-up MRI benchmark reached 0.759.
- [sprint12 summary](studies/2026-09-30_sprint12-summary/) (30 Sep). How do the Sprint 12 models compare on Dice, precision, recall and infarct size? The tree, U-Net and nnU-Net variants sit close together around 0.19 to 0.21 Dice; nnU-Net trades recall for precision, and every CT model is near zero under 5 ml.
- [sprint13b interim](studies/2026-10-16_sprint13b-interim/) (16 Oct). On the folds finished so far, does either per-patient normalisation arm beat A1 by enough to finish its folds? No; differences were −0.017 (60 patients) and +0.003 (40 patients), both inconclusive, and both arms were paused for resource priorities.
- [sprint13b screen](studies/2026-10-16_sprint13b-screen/) (16 Oct). Does any of six A1 nnU-Net variants (more windows, histogram equalisation, larger network, larger receptive field, occlusion-distance channel) gain at least +0.02 Dice on folds 0 and 1? No; the best gain was +0.009 over the A1 repeat, every candidate was "do not promote", and the larger-receptive-field arm was left out of the decision tables.
- [spec6 combination](studies/2026-10-18_spec6-combination/) (18 Oct). Does the large-infarct specialist network help as an ensemble member or behind a 25 ml router? No on 40 patients (router -0.003, member -0.001 pooled Dice); case B names mean(A1, A1_repeat, A1_histeq) for folds 2 to 4.
- [meeting r4 lesion f1](studies/2026-10-20_meeting-r4-lesion-f1/) (20 Oct). Do the sweep's ensemble comparisons hold for lesion-wise F1? Lesion F1 moved the same way against the current recipe (all 8: +0.040, interval just touching zero) and the specialist again added nothing.
- [meeting r4 sweep](studies/2026-10-20_meeting-r4-sweep/) (20 Oct). Does the specialist network A1_bigspec add to large nnU-Net ensembles, and how do ensembles of up to eight networks compare with mean(tree, A1)? It added little (all 8 minus 7: pooled Dice +0.002, interval includes zero), but the 8-network and six-network ensembles beat the current recipe by +0.016 pooled Dice on 40 development patients.
- [final training](studies/2026-10-25_final-training/) (25 Oct). Were the six final networks and the tree trained on all 99 development patients with verifiable records? Yes: all six members trained 250 epochs and passed their checks; the tree was refitted after a first build failed a read-back check.
- [winddown](studies/2026-11-01_winddown/) (1 Nov). Can the saved development results be reproduced exactly from Drive, and how much does each extra E6 member add on the development folds? Yes, all 15 historical fold tables reproduced exactly; mean Dice rose steadily from 0.248 (one network) to 0.277 (all six), and A1 + A1b was a middling pair (7th of 15).

### Combining the tree and the networks

- [sprint5b closeout](studies/2026-09-13_sprint5b-closeout/) (13 Sep). At the same volume, does the network's ranking beat the smoothed tree's, and does a development-fitted volume correction help? Neither clearly: 0.221 against 0.215 (paired interval −0.014 to +0.028), and the correction left Dice at 0.218 with a slightly worse volume error; this closed the cached-feature line.
- [complementarity](studies/2026-10-05_complementarity/) (5 Oct). Do the tree and nnU-Net find different parts of the infarct, and does averaging them help? Partly; each finds tissue the other misses, and the average beat nnU-Net as reported by +0.028 Dice (0.016 to 0.041).
- [fusion](studies/2026-10-17_fusion/) (17 Oct). Can saved tree, U-Net and nnU-Net predictions be combined to place tissue better than mean(tree, A1)? max(tree, A1) changed pooled Dice by -0.002, NOT PROMISING; on 40 patients two networks beat one by +0.018.
- [vessel territory](studies/2026-10-24_vessel-territory/) (24 Oct). Does down-weighting scores outside the blocked artery's atlas territory improve mean(tree, A1)? No: +0.0003 mean Dice, far below the bar, because most missed infarct already lies inside the territory.

### How much tissue to mark

- [sprint3b cache experiments](studies/2026-09-13_sprint3b-cache-experiments/) (13 Sep). With Dice over all 30 patients as the primary metric, does any tree recipe beat the 9 Sep model in a paired comparison? Yes, modestly: the refined recipe (no slice position, own expected volume) gained +0.021 Dice (95% CI 0.005 to 0.037) and cut volume error from 32.5 to 15.3 ml.
- [amount](studies/2026-10-17_amount/) (17 Oct). Does an amount learned from admission information (NIHSS, age, wake-up, perfusion volumes) beat the tree's amount at a fixed ranking? No: mean Dice fell by 0.047, almost all of it in patients with 50 ml or more; NOT PROMISING.
- [decoding](studies/2026-10-17_decoding/) (17 Oct). Does expected-Dice decoding choose better amounts than the summed probability, and what do components and missed tissue look like? D1 changed mean Dice by +0.001, NOT PROMISING; removing components that touch no infarct (oracle) would add about 0.017.

### Where the predictions go wrong

- [sprint4 diagnose and target](studies/2026-09-13_sprint4-diagnose-and-target/) (13 Sep). Where does the best tree lose Dice, and does a targeted fix help? Mostly through many scattered false detections; smoothing its scores by 2 mm raised Dice from 0.194 to 0.215 (paired +0.021, 95% CI +0.013 to +0.031) at unchanged volume.
- [diagnostics](studies/2026-10-07_diagnostics/) (7 Oct). Where do the models fail (lesion size, routing, calibration), and does the tree + nnU-Net average still help at the tree's amount? The average beat the tree by +0.039 Dice and had the lowest Brier score; lesions under 1 ml were almost never detected; the fixed router always chose the tree.
- [meeting case review](studies/2026-10-13_meeting-case-review/) (13 Oct). What do the existing models' predictions and simple perfusion rules look like on nine development patients of different infarct sizes? All models scored near zero on the three infarcts under 5 ml; on one 181 ml infarct the nnU-Net with CTA scored 0.004 against 0.308 for the tree.
- [ensemble diagnostics](studies/2026-10-17_ensemble-diagnostics/) (17 Oct). Should network ensembles mark their own amount, which extra network adds most, and how would a 25 ml router split patients? S kept; A1_histeq named as the extra member; 1 of 28 under-5 ml patients would reach the specialist branch.
- [growth front](studies/2026-10-17_growth-front/) (17 Oct). Does growing the infarct from confident seeds place tissue better than probability ranking at the same amount? No: -0.006 mean Dice, and 60 of 99 patients had no seed; NOT PROMISING.
- [distance audit](studies/2026-10-24_distance-audit/) (24 Oct). Why was the tree's distance-to-occlusion feature constant in most patients? Occlusion annotations are tiny; after nearest-neighbour resampling to 2 mm, 81 of 99 had under 5 voxels and 4 were empty, so 85 got a fixed 150 mm.
- [anatomy errors](studies/2026-11-02_anatomy-errors/) (2 Nov). Where do the infarct and the prediction errors lie (mask boundary, admission perfusion, occlusion distance), and which of these go with poor Dice after allowing for size? Very little infarct lies outside the brain mask; infarcts with near-normal admission blood flow and those far from the occlusion are predicted worse, even after size adjustment.
- [map quality](studies/2026-11-02_map-quality/) (2 Nov). Are the admission Tmax maps sound (missing values, blank slices, odd concentrations), where does the cached core-rule region fall, and do these go with poor Dice? No missing-data problems; Tmax > 6 s is often concentrated in CSF-like tissue and that goes with worse Dice; the core-rule region mostly lies outside Tmax > 6 s.
- [negative tmax](studies/2026-11-02_negative-tmax/) (2 Nov). Where are the negative values in the admission Tmax maps, and do they explain the patients predicted badly? About a quarter of in-brain Tmax is negative, mostly at the brain edge, but it does not go with Dice; hard patients' infarct lies more in ordinary low-Tmax tissue.

### Which patients are hard

- [predictability](studies/2026-11-01_predictability/) (1 Nov). Are poorly predicted development patients hard for every model, and is the loss from the amount marked or its placement? Yes, difficulty is almost entirely shared across models (patient share about 0.93 of the Dice variance), and both amount and placement contribute, with infarct size the strongest explanation.
- [predictability followup](studies/2026-11-01_predictability-followup/) (1 Nov). Do hard development patients stay hard once the shared amount is removed, and what do they have in common? Yes (patient share 0.77 even for amount-free voxel AUC); the 17 shared-hard patients mostly have tiny infarcts lying largely outside the admission Tmax > 6 s region, and admission information anticipates difficulty only weakly.
- [hard case review](studies/2026-11-02_hard-case-review/) (2 Nov). Do the shared-hard patients show image or reference problems when viewed blind next to size-matched patients? Unclear: the blinded review pack (34 patients) and one AI judge's blind ratings exist, but no unblinded comparison was found.
- [lesion pattern](studies/2026-11-11_lesion-pattern/) (11 Nov). Are the hard patients' infarcts scattered, and is a more concentrated infarct predicted better once size is allowed for? Yes: 12 of 17 shared-hard patients have scattered infarcts, and concentration goes with better Dice beyond size (partial rank 0.266).
- [test hard profile](studies/2026-11-11_test-hard-profile/) (11 Nov). Do interim test patients show the development finding that infarcts with higher admission blood flow are predicted worse? Yes: partial rank -0.737 on 24 interim test patients (development -0.559); post hoc, not a second test.
- [hard outcome overlap](studies/2026-12-04_hard-outcome-overlap/) (4 Dec). Were the patients who were hard for infarct prediction also the ones whose 3-month recovery was predicted badly? No clear sign: the recovery model's mean Brier loss was 0.156 for 14 shared-hard patients against 0.198 for 71 others (difference -0.042, -0.138 to +0.081, inconclusive); post hoc, development patients only.

### Predicting recovery

- [outcome prediction](studies/2026-10-16_outcome-prediction/) (16 Oct). How well do admission, 24-hour and discharge data predict good recovery at 3 months, and does the predicted infarct or the centre change that? Core admission data gave AUC 0.751 and discharge data up to 0.824 on 85 development patients; adding the predicted infarct did not help, and the discharge sets' lower score error held after accounting for centre.
- [outcome location](studies/2026-10-26_outcome-location/) (26 Oct). Does the predicted infarct's location add to a clinical model of 3-month recovery? No: on the interim test patients AL minus A3 AUC was -0.071 (-0.161 to -0.009), evidence of worse performance.
- [fold transfer cpu](studies/2026-10-28_fold-transfer-cpu/) (28 Oct). Is the recovery models' low interim-test AUC specific to the full-fit model? No: the cross-validation fold models scored about as low on the interim test patients (A3 median 0.518), although their validation AUCs were above 0.7.

### Held-out checks

- [final evaluation](studies/2026-10-26_final-evaluation/) (26 Oct). On the 25 interim test patients, does the six-network ensemble beat a single network (A1 and its repeat run A1b) and the tree? Not clearly: E6 0.338 against mean(A1, A1b) 0.337 and A1 0.330; the main comparison (+0.008, −0.003 to +0.021) was inconclusive. The tree scored 0.231.
- [test case review](studies/2026-10-27_test-case-review/) (27 Oct). Do case-mix differences explain why segmentation rose and the clinical model fell on the interim test patients? Only partly: the size mix accounts for +0.022 of E6's +0.054 Dice rise, every interval includes zero, and A3 AUC fell from 0.751 to 0.554.
- [fold transfer](studies/2026-10-28_fold-transfer/) (28 Oct). Why did every model score higher on the interim test set than in development? Most of the observed increase was already present when the same fold models were applied to the interim set, before final retraining; this does not establish why the scores were higher.
- [reserve check](studies/2026-12-01_reserve-check/) (1 Dec). On 24 untouched final test patients, does the six-network ensemble beat A1 alone, does higher relative blood flow in the infarct again go with lower Dice, and how well do admission data rank 3-month recovery? E6 beat A1 alone (+0.014 Dice, evidence of improvement; against mean(tree, A1) inconclusive); the blood-flow relation held (-0.669); recovery AUC 0.630 against 0.579 for NIHSS alone, descriptive.
- [model recheck](studies/2026-12-14_model-recheck/) (14 Dec). Do the six networks published on Hugging Face reproduce the saved test-set outputs when downloaded and run again? Close but not bit-for-bit: 66 of 294 segmentations were identical, the rest differed by 1 to 21 voxels whose probabilities were close to the 0.5 cut-off, and the four reported A1 and E6 mean Dice values were unchanged at three decimals.

### Hospital (centre) checks

The ISLES'24 patients come from two hospitals, recorded as centre 1 and centre 2. These are the places where the hospital enters a result:

- [tree cta ablations](studies/2026-09-25_tree-cta-ablations/) (25 Sep). Does giving the tree the hospital label change Dice? Arm `T_centre`: +0.005 (-0.001 to 0.011) over the reference tree, inconclusive (`paired_contrasts.csv`, claim C-TCA-05).
- [seeds features](studies/2026-09-22_seeds-features/) (22 Sep). Dice and volume error by hospital: centre 2 patients scored higher than centre 1 patients for every recipe (`by_center.csv`; 67 and 31 patients).
- [expanded clinical](studies/2026-09-23_expanded-clinical/) (23 Sep). Which clinical fields were dropped because their missing values tracked the hospital (`expanded_selection.json`, claim C-XCLIN-03).
- [normalization](studies/2026-09-26_normalization/) (26 Sep). Does the per-patient normalization gain differ by hospital, and does normalizing per hospital help? The gain was +0.010 for centre 1 (67 patients) and +0.002 for centre 2 (31), descriptive (cell 20 printed output); arm `T_sitenorm`, statistics pooled per hospital, +0.004 (-0.000 to +0.008) over the reference tree (`exploratory_contrasts_seed1.csv`).
- [outcome prediction](studies/2026-10-16_outcome-prediction/) (16 to 17 Oct). Does the gain from discharge data in the recovery model hold with a hospital indicator and within one hospital? Centre check run `20261017-041339` (`centre_check_summary.json`, claim C-OUT-04); leave-one-centre-out and missing values by hospital in run `20261016-175818`.
- [fold transfer cpu](studies/2026-10-28_fold-transfer-cpu/) (28 Oct). The clinical recovery model with the hospital label (A3c) on the interim test patients: 0.562 against 0.554 without it (claim C-FTC-03).
- [predictability followup](studies/2026-11-01_predictability-followup/) (1 Nov). Patient difficulty contrasted between the two hospitals (`Q3_centre_contrasts.csv`).
- For context: [test case review](studies/2026-10-27_test-case-review/) (27 Oct) records good-recovery counts by hospital for the development and interim test patients (`case_review_summary.json`).

### Runs launched by the research system

- [sprint10 reproduction](studies/2026-09-25_sprint10-reproduction/) (25 Sep). Does re-running the Sprint 10 tree-versus-U-Net comparison from its frozen inputs give the same result tables? Yes; all five result tables matched the originals byte for byte, and the U-Net was no better than the tree (Dice difference -0.002, -0.019 to 0.014).
- [a1 repeat rerun](studies/2026-10-11_a1-repeat-rerun/) (11 Oct). Can the A1 nnU-Net be trained again, unchanged, by the research system reading its inputs in place on Drive? No; the inputs checked out, but all three full 250-epoch attempts failed with the same code error and produced no score.
- [frozen99 inputs](studies/2026-10-11_frozen99-inputs/) (11 Oct). Which baseline plans and patient splits did the research-system training runs read as fixed inputs? The A1 hand-off (99 development patients in 5 splits) and its nnU-Net plans, whose SHA-256 the later runs cite.
- [pnormct arm](studies/2026-10-12_pnormct-arm/) (12 Oct). Does per-patient normalisation of all six inputs help the A1 nnU-Net? Folds 0 to 2 finished with mean Dice 0.200, 0.193 and 0.251; fold 3 failed and the arm was paused (see the interim study).
- [pnorm v2 arm](studies/2026-10-13_pnorm-v2-arm/) (13 Oct). Does per-patient normalisation of the four perfusion maps only help the A1 nnU-Net? Folds 0 and 1 finished with mean Dice 0.207 and 0.200; fold 2 and two other attempts failed on lost heartbeats and the arm was paused.
- [private integration](studies/2026-10-13_private-integration/) (13 Oct). Does the research system's training package run the real nnU-Net trainer end to end on synthetic data? The first run failed on an ambiguous numpy install; the second passed in about 2.5 minutes with the module later used for A1_pnorm_v2.

## By date

| Date | Study |
| --- | --- |
| 5 Sep 2026 | [data and setup](studies/2026-09-05_data-and-setup/) |
| 9 Sep 2026 | [ambitious sprint v2](studies/2026-09-09_ambitious-sprint-v2/) |
| 9 Sep 2026 | [baselines](studies/2026-09-09_baselines/) |
| 13 Sep 2026 | [sprint3 cache experiments](studies/2026-09-13_sprint3-cache-experiments/) |
| 13 Sep 2026 | [sprint3b cache experiments](studies/2026-09-13_sprint3b-cache-experiments/) |
| 13 Sep 2026 | [sprint4 diagnose and target](studies/2026-09-13_sprint4-diagnose-and-target/) |
| 13 Sep 2026 | [sprint5 learned context](studies/2026-09-13_sprint5-learned-context/) |
| 13 Sep 2026 | [sprint5b closeout](studies/2026-09-13_sprint5b-closeout/) |
| 14 Sep 2026 | [source extract](studies/2026-09-14_source-extract/) |
| 14 Sep 2026 | [source images](studies/2026-09-14_source-images/) |
| 16 Sep 2026 | [rotated cv](studies/2026-09-16_rotated-cv/) |
| 22 Sep 2026 | [maps all models](studies/2026-09-22_maps-all-models/) |
| 22 Sep 2026 | [seeds features](studies/2026-09-22_seeds-features/) |
| 22 Sep 2026 | [unet clinical](studies/2026-09-22_unet-clinical/) |
| 23 Sep 2026 | [expanded clinical](studies/2026-09-23_expanded-clinical/) |
| 23 Sep 2026 | [trees vs unet](studies/2026-09-23_trees-vs-unet/) |
| 25 Sep 2026 | [nnunet onebook](studies/2026-09-25_nnunet-onebook/) |
| 25 Sep 2026 | [qc anatomy](studies/2026-09-25_qc-anatomy/) |
| 25 Sep 2026 | [sprint10 reproduction](studies/2026-09-25_sprint10-reproduction/) |
| 25 Sep 2026 | [tree cta ablations](studies/2026-09-25_tree-cta-ablations/) |
| 26 Sep 2026 | [nnunet all arms](studies/2026-09-26_nnunet-all-arms/) |
| 26 Sep 2026 | [normalization](studies/2026-09-26_normalization/) |
| 30 Sep 2026 | [sprint12 summary](studies/2026-09-30_sprint12-summary/) |
| 5 Oct 2026 | [complementarity](studies/2026-10-05_complementarity/) |
| 7 Oct 2026 | [diagnostics](studies/2026-10-07_diagnostics/) |
| 11 Oct 2026 | [a1 repeat rerun](studies/2026-10-11_a1-repeat-rerun/) |
| 11 Oct 2026 | [frozen99 inputs](studies/2026-10-11_frozen99-inputs/) |
| 12 Oct 2026 | [pnormct arm](studies/2026-10-12_pnormct-arm/) |
| 13 Oct 2026 | [meeting case review](studies/2026-10-13_meeting-case-review/) |
| 13 Oct 2026 | [pnorm v2 arm](studies/2026-10-13_pnorm-v2-arm/) |
| 13 Oct 2026 | [private integration](studies/2026-10-13_private-integration/) |
| 16 Oct 2026 | [outcome prediction](studies/2026-10-16_outcome-prediction/) |
| 16 Oct 2026 | [sprint13b interim](studies/2026-10-16_sprint13b-interim/) |
| 16 Oct 2026 | [sprint13b screen](studies/2026-10-16_sprint13b-screen/) |
| 17 Oct 2026 | [amount](studies/2026-10-17_amount/) |
| 17 Oct 2026 | [decoding](studies/2026-10-17_decoding/) |
| 17 Oct 2026 | [ensemble diagnostics](studies/2026-10-17_ensemble-diagnostics/) |
| 17 Oct 2026 | [fusion](studies/2026-10-17_fusion/) |
| 17 Oct 2026 | [growth front](studies/2026-10-17_growth-front/) |
| 17 Oct 2026 | [mri target check](studies/2026-10-17_mri-target-check/) |
| 17 Oct 2026 | [tensor voxel](studies/2026-10-17_tensor-voxel/) |
| 18 Oct 2026 | [spec6 combination](studies/2026-10-18_spec6-combination/) |
| 18 Oct 2026 | [tree objective](studies/2026-10-18_tree-objective/) |
| 20 Oct 2026 | [meeting r4 lesion f1](studies/2026-10-20_meeting-r4-lesion-f1/) |
| 20 Oct 2026 | [meeting r4 sweep](studies/2026-10-20_meeting-r4-sweep/) |
| 24 Oct 2026 | [distance audit](studies/2026-10-24_distance-audit/) |
| 24 Oct 2026 | [distance repair](studies/2026-10-24_distance-repair/) |
| 24 Oct 2026 | [vessel territory](studies/2026-10-24_vessel-territory/) |
| 25 Oct 2026 | [final training](studies/2026-10-25_final-training/) |
| 26 Oct 2026 | [final evaluation](studies/2026-10-26_final-evaluation/) |
| 26 Oct 2026 | [outcome location](studies/2026-10-26_outcome-location/) |
| 27 Oct 2026 | [test case review](studies/2026-10-27_test-case-review/) |
| 28 Oct 2026 | [fold transfer](studies/2026-10-28_fold-transfer/) |
| 28 Oct 2026 | [fold transfer cpu](studies/2026-10-28_fold-transfer-cpu/) |
| 1 Nov 2026 | [predictability](studies/2026-11-01_predictability/) |
| 1 Nov 2026 | [predictability followup](studies/2026-11-01_predictability-followup/) |
| 1 Nov 2026 | [winddown](studies/2026-11-01_winddown/) |
| 2 Nov 2026 | [anatomy errors](studies/2026-11-02_anatomy-errors/) |
| 2 Nov 2026 | [hard case review](studies/2026-11-02_hard-case-review/) |
| 2 Nov 2026 | [map quality](studies/2026-11-02_map-quality/) |
| 2 Nov 2026 | [negative tmax](studies/2026-11-02_negative-tmax/) |
| 2 Nov 2026 | [preservation](studies/2026-11-02_preservation/) |
| 2 Nov 2026 | [tree exclusion](studies/2026-11-02_tree-exclusion/) |
| 11 Nov 2026 | [lesion pattern](studies/2026-11-11_lesion-pattern/) |
| 11 Nov 2026 | [test hard profile](studies/2026-11-11_test-hard-profile/) |
| 1 Dec 2026 | [reserve check](studies/2026-12-01_reserve-check/) |
| 4 Dec 2026 | [hard outcome overlap](studies/2026-12-04_hard-outcome-overlap/) |
| 14 Dec 2026 | [model recheck](studies/2026-12-14_model-recheck/) |

## Words used throughout

- **Development:** the 99 patients used to build the methods. Early September runs split them 69 for fitting and 30 for scoring; later runs used five folds.
- **Interim test set / final test set:** the 25 and 24 held-out patients. The final test set stayed sealed until the end. Notebook outputs and run records from before 9 Dec 2026 call them the first check and the second check (the second also the reserve check).
- **Dice:** overlap between a predicted outline and the true infarct, from 0 (none) to 1 (perfect).
- **S:** the shared amount of tissue every recipe marks for a patient, so comparisons are about placement.
- **E6, A1, A1b, tree:** the six-network ensemble, the single network chosen during development, a second training run of A1, and the gradient-boosted tree.
- **AUC:** for recovery prediction, how well a score ranks patients with good and poor recovery, from 0.5 (chance) to 1.
- **Brier loss:** for one patient, the squared gap between the predicted chance of a good recovery and what happened (1 or 0); lower is better. The Brier score is its mean.
