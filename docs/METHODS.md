# Methods: how the work was done

This page explains the data, the patient groups, the models and the scoring used across the study folders, and then how each kind of idea was tested, with links to the folders that hold the runs. Results are not repeated here; each study's README gives them with the files they come from.

## The question

In an ischaemic stroke, a blocked artery starves part of the brain of blood. On arrival, a perfusion CT scan maps how much blood reaches each region and how late it arrives. In the ISLES'24 patients, treatment then successfully restored blood flow (mostly near-complete or complete reperfusion), and a follow-up MRI 2 to 9 days later shows which tissue finally died: the final infarct. The work had two aims:

1. **Infarct:** predict from the admission CT scans where the final infarct will be.
2. **Recovery:** predict from admission data how well the patient will have recovered at three months (modified Rankin Scale, mRS 0 to 2 counted as a good recovery), and ask whether the predicted infarct adds anything to the clinical fields.

## The data

ISLES'24 (the Ischemic Stroke Lesion Segmentation challenge of 2024) released 149 training patients from two centres. One of them (sub-stroke0043) could not be read in the downloaded archive (a corrupt CBF file) and was left out of every run, leaving 148 usable patients: 99 for development and 49 held out. This is why the release is described as 149 patients and the project's analyses as 148. This work used version 3 of the release from Zenodo (record 16813698), licensed CC BY-NC-SA 4.0; see [`data/NOTICE.md`](../data/NOTICE.md). How the archive was downloaded and checked is in [`studies/2026-09-05_data-and-setup`](../studies/2026-09-05_data-and-setup/). Each patient has:

- **Admission scans:** a plain CT, a CT angiogram, and four perfusion maps: blood flow (CBF), blood volume (CBV), mean transit time (MTT) and the delay before blood arrives (Tmax).
- **A mark on the blocked vessel** (the occlusion).
- **Clinical fields** such as age, stroke severity on admission (NIHSS) and disability before the stroke, and recovery at three months (mRS).
- **A reference infarct outline** from a follow-up MRI 2 to 9 days later.

## The patient groups

- **Development (99 patients).** 100 patients were opened for development; one could not be read. Early September runs split them into 69 for fitting and 30 for scoring. From mid-September, development used five-fold cross-validation: each patient was scored by a model trained on the other four folds. The same 99 patients also decided what to try next, so development figures are optimistic.
- **Interim test set (25 patients).** Drawn by a recorded random rule from the 49 held-out patients, scored once with the final models on 26 Oct 2026, and then studied. Earlier project records and the notebooks' outputs call it the first check.
- **Final test set (24 patients).** The other 24 held-out patients, sealed until the end and scored once in early December 2026 under a plan written down before any of their labels was read. Earlier project records and the notebooks' outputs call it the second check (or the reserve check).

## The main models

Every model gives each voxel (a small cube of the scan, a few millimetres across) a score for how likely it is to be infarct, and a rule then decides which voxels to mark.

- **The tree:** a gradient-boosted tree model scoring each voxel from about twenty measurements on a 2 mm grid (perfusion values, CT density, comparisons with the other side of the brain, tissue type, distance from the blocked vessel, two clinical perfusion rules and neighbourhood averages), with its scores smoothed before marking. Built in September: [`2026-09-09_ambitious-sprint-v2`](../studies/2026-09-09_ambitious-sprint-v2/) to [`2026-09-23_expanded-clinical`](../studies/2026-09-23_expanded-clinical/).
- **A1:** an nnU-Net (residual encoder, medium size) given the plain CT, the angiogram and the four perfusion maps, inside a SynthStrip brain outline and with fixed intensity windows, following the challenge winners. Trained for 250 epochs per fold.
- **A1b:** A1's recipe trained a second time (nnU-Net training was not seeded, so the two runs differ).
- **E6:** the per-voxel average of six networks: A1, A1b and four variants of A1 (a second intensity window, histogram equalisation, a larger network size, and training that favours large infarcts), smoothed and marked at S.
- **mean(tree, A1):** half A1's probability plus half the tree's score.

The final versions of all of these were trained on all 99 development patients in [`2026-10-25_final-training`](../studies/2026-10-25_final-training/).

## How results are scored

- **Dice:** twice the volume a prediction shares with the true infarct, divided by the two volumes added together; 0 is no overlap, 1 a perfect match. **Mean Dice** averages over patients; **pooled Dice** adds up all patients' volumes first, so large infarcts count more.
- **Amount and placement.** Dice depends on how much tissue a model marks and on where. To compare placement fairly, most later comparisons make every model mark the same amount for each patient: the **shared amount S**, halfway between how much tissue A1 expects and how much the tree expects.
- **AUC** (recovery): the chance that a model ranks a patient who recovered well above one who did not; 0.5 is chance.
- **Intervals:** 95% intervals from resampling patients (bootstrap). Where a held-out check's plan fixed a reading rule in advance, it was: wholly above zero is an improvement, wholly below a loss, and an interval that includes zero is inconclusive. Each study page says whether its comparison had such a rule; results without one, such as the final test set's four-field recovery model against the admission NIHSS, are descriptive.

## How each kind of idea was tested

Unless a README says otherwise, development tests compared two models on the same patients and gave bootstrap intervals over patients. A "bar" is a gain a test had to reach, set before its result was seen.

**First models (early September, 69 fitting and 30 scoring patients)**
- Clinical rule (relative blood flow below 30%) and logistic regression on six measurements: [`2026-09-09_baselines`](../studies/2026-09-09_baselines/).
- The first tree, and a first recovery model: [`2026-09-09_ambitious-sprint-v2`](../studies/2026-09-09_ambitious-sprint-v2/).
- Tree recipe changes, the true-volume check and the best single cutoff (both use the answer, so they only measure how much error comes from the amount), and smoothing: [`2026-09-13_sprint3-cache-experiments`](../studies/2026-09-13_sprint3-cache-experiments/), [`2026-09-13_sprint3b-cache-experiments`](../studies/2026-09-13_sprint3b-cache-experiments/), [`2026-09-13_sprint4-diagnose-and-target`](../studies/2026-09-13_sprint4-diagnose-and-target/), [`2026-09-13_sprint5-learned-context`](../studies/2026-09-13_sprint5-learned-context/), [`2026-09-13_sprint5b-closeout`](../studies/2026-09-13_sprint5b-closeout/).
- First networks on the source images: [`2026-09-14_source-extract`](../studies/2026-09-14_source-extract/), [`2026-09-14_source-images`](../studies/2026-09-14_source-images/).

**A fairer test, and patient information (five folds)**
- Moving to five-fold cross-validation and fixing the reference tree: [`2026-09-16_rotated-cv`](../studies/2026-09-16_rotated-cv/), [`2026-09-22_seeds-features`](../studies/2026-09-22_seeds-features/).
- Clinical fields as tree inputs, and in a small network through a FiLM layer: [`2026-09-23_expanded-clinical`](../studies/2026-09-23_expanded-clinical/), [`2026-09-22_unet-clinical`](../studies/2026-09-22_unet-clinical/).
- Trees against a small U-Net, and probability maps from every model: [`2026-09-23_trees-vs-unet`](../studies/2026-09-23_trees-vs-unet/), [`2026-09-25_sprint10-reproduction`](../studies/2026-09-25_sprint10-reproduction/), [`2026-09-22_maps-all-models`](../studies/2026-09-22_maps-all-models/).

**The winner-style network and additions**
- nnU-Net with and without the angiogram: [`2026-09-25_nnunet-onebook`](../studies/2026-09-25_nnunet-onebook/), [`2026-09-26_nnunet-all-arms`](../studies/2026-09-26_nnunet-all-arms/), summary in [`2026-09-30_sprint12-summary`](../studies/2026-09-30_sprint12-summary/).
- Angiogram, clinical, Circle of Willis and per-patient normalisation features in the tree: [`2026-09-25_tree-cta-ablations`](../studies/2026-09-25_tree-cta-ablations/), [`2026-09-26_normalization`](../studies/2026-09-26_normalization/).
- Brain-mask coverage check: [`2026-09-25_qc-anatomy`](../studies/2026-09-25_qc-anatomy/).
- The follow-up MRI as a control target: [`2026-10-17_mri-target-check`](../studies/2026-10-17_mri-target-check/).

**Pairing the network with the tree**
- Whether the two find different parts of the infarct, and the average: [`2026-10-05_complementarity`](../studies/2026-10-05_complementarity/), [`2026-10-07_diagnostics`](../studies/2026-10-07_diagnostics/).
- The nine-patient visual review (three patients from each size group, under 5 ml, 5 to 50 ml, 50 ml or more): [`2026-10-13_meeting-case-review`](../studies/2026-10-13_meeting-case-review/).

**The misses and the screens.** Network ideas were first screened on two of the five folds (40 patients), with a retrained copy of A1 as a reference.
- Network variants (second window, histogram equalisation, larger network, distance input): [`2026-10-16_sprint13b-screen`](../studies/2026-10-16_sprint13b-screen/), [`2026-10-16_sprint13b-interim`](../studies/2026-10-16_sprint13b-interim/).
- Per-patient normalisation in A1, run by the research system: [`2026-10-12_pnormct-arm`](../studies/2026-10-12_pnormct-arm/), [`2026-10-13_pnorm-v2-arm`](../studies/2026-10-13_pnorm-v2-arm/).
- How much to mark: a learned amount [`2026-10-17_amount`](../studies/2026-10-17_amount/); expected-overlap amount [`2026-10-17_decoding`](../studies/2026-10-17_decoding/); ensemble amounts [`2026-10-17_ensemble-diagnostics`](../studies/2026-10-17_ensemble-diagnostics/).
- Combining saved predictions, including the higher of two scores: [`2026-10-17_fusion`](../studies/2026-10-17_fusion/).
- Growing the infarct outward from confident seeds: [`2026-10-17_growth-front`](../studies/2026-10-17_growth-front/).
- A compact neighbourhood (tensor) voxel model: [`2026-10-17_tensor-voxel`](../studies/2026-10-17_tensor-voxel/).
- Retraining the tree with other objectives: [`2026-10-18_tree-objective`](../studies/2026-10-18_tree-objective/).
- The large-infarct specialist network and ensembles of up to eight networks: [`2026-10-18_spec6-combination`](../studies/2026-10-18_spec6-combination/), [`2026-10-20_meeting-r4-sweep`](../studies/2026-10-20_meeting-r4-sweep/), [`2026-10-20_meeting-r4-lesion-f1`](../studies/2026-10-20_meeting-r4-lesion-f1/).
- The distance-from-the-blocked-vessel feature, its audit and repair: [`2026-10-24_distance-audit`](../studies/2026-10-24_distance-audit/), [`2026-10-24_distance-repair`](../studies/2026-10-24_distance-repair/).
- The arterial-territory prior from a published atlas: [`2026-10-24_vessel-territory`](../studies/2026-10-24_vessel-territory/).

**The held-out checks**
- Final models trained on all 99 development patients: [`2026-10-25_final-training`](../studies/2026-10-25_final-training/).
- Predictions for each held-out group were saved and fingerprinted before any of that group's labels was read, and each group was scored once, with no rerun. Interim test set: [`2026-10-26_final-evaluation`](../studies/2026-10-26_final-evaluation/). Final test set: [`2026-12-01_reserve-check`](../studies/2026-12-01_reserve-check/).

**After the interim test set was scored.** These analyses were chosen after the interim-test results were known, so they are exploratory.
- Where the higher interim-test scores appear: [`2026-10-28_fold-transfer`](../studies/2026-10-28_fold-transfer/), [`2026-10-27_test-case-review`](../studies/2026-10-27_test-case-review/).
- Patients against models, and which patients are hard for every model: [`2026-11-01_predictability`](../studies/2026-11-01_predictability/), [`2026-11-01_predictability-followup`](../studies/2026-11-01_predictability-followup/), [`2026-11-01_winddown`](../studies/2026-11-01_winddown/).
- Explanations checked: where errors lie [`2026-11-02_anatomy-errors`](../studies/2026-11-02_anatomy-errors/); scan quality [`2026-11-02_map-quality`](../studies/2026-11-02_map-quality/), [`2026-11-02_negative-tmax`](../studies/2026-11-02_negative-tmax/); a blind look at hard patients [`2026-11-02_hard-case-review`](../studies/2026-11-02_hard-case-review/); training without the least-explained patients [`2026-11-02_tree-exclusion`](../studies/2026-11-02_tree-exclusion/); scattered infarcts [`2026-11-11_lesion-pattern`](../studies/2026-11-11_lesion-pattern/); the finding tested on interim test patients [`2026-11-11_test-hard-profile`](../studies/2026-11-11_test-hard-profile/).
- Fingerprinting the development records so later copies can be checked: [`2026-11-02_preservation`](../studies/2026-11-02_preservation/).

**Predicting recovery**
- Logistic regression with an L2 penalty, its strength chosen by an inner cross-validation, under repeated five-fold cross-validation; missing values filled with the training median; all preprocessing fitted inside each training fold: [`2026-10-16_outcome-prediction`](../studies/2026-10-16_outcome-prediction/).
- Whether the predicted infarct's location adds to the clinical model, fixed before the interim-test outcomes were seen: [`2026-10-26_outcome-location`](../studies/2026-10-26_outcome-location/), with a follow-up in [`2026-10-28_fold-transfer-cpu`](../studies/2026-10-28_fold-transfer-cpu/).
- The ISLES'24 recovery labels of all 99 development patients were read in the first September run ([`2026-09-09_ambitious-sprint-v2`](../studies/2026-09-09_ambitious-sprint-v2/)), so later development recovery results on these patients are not blind.

**The two hospitals.** Each patient's hospital (centre 1 or 2) is recorded. It was never a model input except in these checks, which are listed together in [`FIND.md`](../FIND.md#hospital-centre-checks):
- The hospital label as a tree input, as a control: [`2026-09-25_tree-cta-ablations`](../studies/2026-09-25_tree-cta-ablations/) (arm `T_centre`).
- The hospital label in the recovery model: [`2026-10-16_outcome-prediction`](../studies/2026-10-16_outcome-prediction/) (centre check and leave-one-centre-out) and [`2026-10-28_fold-transfer-cpu`](../studies/2026-10-28_fold-transfer-cpu/) (set A3c).
- Clinical fields whose missing values differed by hospital were kept out as inputs: [`2026-09-23_expanded-clinical`](../studies/2026-09-23_expanded-clinical/).

**Runs launched by the research system.** The LLM research system (see [`research-system/`](../research-system/)) also launched some training runs on Colab. Their inputs, packaging tests and results: [`2026-10-11_frozen99-inputs`](../studies/2026-10-11_frozen99-inputs/), [`2026-10-11_a1-repeat-rerun`](../studies/2026-10-11_a1-repeat-rerun/), [`2026-10-13_private-integration`](../studies/2026-10-13_private-integration/), and the two normalisation arms above.

## What every study folder holds

- `notebook/`: the notebook as it ran, with only Colab's account details removed (`tools/snapshot_notebook.py`).
- `outputs/`: the files the run wrote, byte for byte, except that `_PRIVATE` is dropped from some names.
- `MANIFEST.csv`: each file's source in Drive, size and SHA-256 before and after any change.
- `README.md`: the question, how it was tested, the result, and the evidence that it ran.

Files left out of GitHub for size or format (trained networks, feature caches, predicted masks, archives) are listed in [`INVENTORY.csv`](../INVENTORY.csv) with where they are. The six final networks, the XGBoost tree and the saved predictions, scored masks and feature files for the 49 held-out patients are published on Hugging Face at [moroseui/isles24-stroke-reu](https://huggingface.co/moroseui/isles24-stroke-reu), release commit `bdfb0d3972fb155400695c610b1c4a2e16efd7ea`. Files held back are described in [`held-privately.md`](../held-privately.md).

## Names in the run records

Plans, notebooks and run records were written during the work and are kept exactly as they ran, so that their checksums still match. Two kinds of name appear in them:

- **"Astra"** is the name the project gave to the reviewing and planning model. It reviewed plans and code before runs, and records say "approved by Astra" or "Astra review". In the research system's code the model is named specifically: `gpt-6-astra` for Astra's stages and `claude-fable-5` for Claude's (`research-system/code/orchestrator/hosted_cycle.py`). Where a record names no model, read "Astra" as "the reviewing model" and "Claude" as the Claude model used to write and run the code.
- **The project owner's first name** appears in some records as a label on checks and approvals. It marks a person's decision, not a result.
