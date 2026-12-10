# Sprint10 known-case reproduction — proposed notebook run specification

**Question:** Reproduce the completed tree/U-Net comparison after the exclusion-reference and output-identity repair, without new efficacy claims.
**Evidence:** Saved external outputs report 99 patients, 100 complete fold tables, 50 paired score combinations and 990 matched-amount rows. Main Dice contrast: −0.002 (−0.019 to +0.014). [O, cells 5/7/9]
**Limitations:** Private baseline/return files, manifest, notebook JSON and acceptance original are absent here. No experiment was run.
**Next decision:** Independent review of this exact spec/code through the registered workflow. Reconcile completed/uncertain attempts first; inspect existing valid returns instead of rerunning. Proposal only; no launch or successor authority.

run_id: sprint10-stepd-36abeade22783fdf
notebook_code_sha256: 592bce39fb11a75f2ed03c514af6ac2525f0dec14f95e579b3c4b034c10bc04f

## Evidence identities and inspection

[S] `evidence/56171cff31c23aaf22a1a7dd5478a19c9da3afe5941d2f9acce3975aa08cdcaf-notebook_source.txt` and [O] `evidence/6faa89dc1ee2ffdcdc5ffbab55a514f84908900353a114fb09e8e552cf39368e-result_tables.txt`: both originals read completely; SHA256 verified equal to each filename's 64-character digest. [S] citations identify functions/sections; [O] cites saved-output cell numbers. Text and notebook-code hashes are distinct; verify code cells against the package.

[B] Inline `current/baseline-bindings.json` (SHA256 `93f814a84d1acceb60cd700e3fa005d483a593d99457b71ab86b68a298407087`) and [V] `current/validator.py` (`17131f054b66051129bb2b13596fa816be182c85406094c11c52762efd435ffe`) were inspected as supplied; filesystem originals are absent. STATE's historical acceptance original is also absent; preserve that record without claiming fresh verification or execution authority.

## Immutable scope and inputs

Target: released follow-up infarct tissue from admission information. Reperfusion arms are post-intervention analyses, not admission predictors or treatment effects. Preserve P001/task921/047 originals.

Only the frozen 99 development cases, census minus one private exclusion, are in scope. Keep 25 final-evaluation and 24 reserve patients untouched. No extraction, cache construction, fitting, tuning, repartitioning, extra exclusions, clinical parsing, model calls, installations or spending.

All paths below are under `/content/drive/MyDrive/isles-pilot`:

- Cache: `feature-cache-2mm-v2` (read only).
- Completed tree run: `sprint8-seeds-features-PRIVATE/run-875c56c278` (read only).
- Completed full-protocol network run: `sprint9-unet-PRIVATE/run-0a60362503` (read only).
- Private inputs: `sprint10-inputs-PRIVATE/split_manifest.csv`, SHA256 `da79e94bdae3f59d23db497d5f26f0d57aa4f279847fe57ec9a8d05ebcf18843`; adjacent `excluded_cases.json`, SHA256 `ee8d4f96b0c16620450c0e7e2e6a56993d2ee68e20913c78a1bb8fe7af0f1ab2`, count 1. Do not inline membership.
- Baseline: `sprint10-comparison-PRIVATE/compare-875c56c278-0a60362503` (read only).
- Package: `manual-step-d/sprint10-stepd-36abeade22783fdf`.

Freeze [S, CONFIG]: target 2 mm, vessel percentile 98, core threshold 0.30, Tmax 6, schema `isles24-features-2mm-v2`, map shuffle/seed 101/1, probability tolerance `1e-6`, code version `sprint10-r2-exclusion-reference-v1`, repository commit `c17281a11dd2ed15e59cc38bbb526fb6c466b145` (no fetch).

Output: `<package>/comparison/compare-875c56c278-0a60362503-<fingerprint>`. Fingerprint is the first 12 SHA256 hex characters of `json.dumps(run_identity, sort_keys=True).encode()`. Identity contains exactly code_version, sprint8_fingerprint, sprint9_fingerprint, exclusions_sha256, exclusions_count, split_manifest_sha256 with the bound values. Never overwrite originals. [S, RUN_IDENTITY; V, expected_identity]

[B] binds exact SHA256 values for: `completion.csv`, `matched_amount_status.csv`, `summary_by_recipe.csv`, `paired_contrasts.csv`, `all_percase.csv`, `comparison_reference.json`, `compatibility_report.json`. Require all hashes; never repin changed originals.

## Bounded manual execution and stopping rules

Outside this author stage, execution requires recorded authority: at most one manual comparison attempt in existing Colab entitlement; zero fits, resumes or searches. Embedded legacy training/cache-writing functions must not be invoked. No automatic retries/scheduling.

For an eligible unstarted attempt, run the exact reviewed notebook in order once. Match code cells, SPEC.md and review.json against manifest bindings; verify private input hashes and baseline hashes/key sets. Require adjacent nonsymlinked split/exclusion files, unique string exclusions, count 1 and `assert len(CASES) == 99`. Preserve identity refusals; no runtime code/spec repairs. [S, Acceptance capture/load_exclusions]

Dependencies must already exist: NumPy, pandas, SciPy, scikit-learn, nibabel, matplotlib and XGBoost. Record actual versions; never assume environment equivalence. Advisory: the early dependency check omits XGBoost, so its absence can fail after the start marker and requires reconciliation, not retry/installation.

Capture the seven baseline files and durable `started.json` before comparison. Existing return/start/archive or uncertain execution stops new work. Preserve console and partial outputs; never delete them to enable Run All. Re-emission after identity refusal requires confirming no computation started. [S, Acceptance capture/export]

Stop on cache identity, membership, grid, complete partition dictionary, shuffle/fold or full-protocol mismatch. Clinical digest/field/header mismatch disables cross-pipeline clinical contrasts and fails known-case equality. Enumerate complete/pending/invalid/skipped/unpaired combinations; none may disappear. [S, HARD/CLIN]

Require fold identities, exact recipe-patient sets, finite metrics and permitted missingness; reject infinity. Require saved-score filename/arm/fingerprint, allowed width, positive epoch, exact held set, correct shape and finite probabilities within tolerance. Match network rankings at D's predicted volume for the same shuffle/fold/seed/patient, with descending score/ascending voxel-index ties. Never target true lesion volume. [S, fold_check/score_check/rule_topk_lexsort]

One finite comparison; no retries or input/dependency repair. Historical elapsed milestones: compatibility 3.5 min, fold import 5.1 min, matched amount 15.3 min (not total runtime). New runtime, GPU usage, cost, intervention time and token usage are unavailable. [O, cells 4–7]

## Metrics, uncertainty and equality contract

Primary readout: mean patient Dice versus complete truth (voxel F1; both empty = 1). Preserve separate lesion F1/count difference (26-connected components, greedy IoU >=0.2 matching), precision/recall, mask specificity/AUROC/AP, empty rate, volume errors, coverage and surface distance. AUROC/AP need both mask classes; missing values remain undefined. No fresh validation against official metric code is asserted. [S, patient_scores/official_lesion_metrics]

Average valid repeats within patient for descriptive tables. For contrasts, join shuffle/fold/seed/patient, subtract first minus second, average within patient, bootstrap patients. Dice/lesion F1 use mean differences; volume uses median patient-mean paired absolute-error difference, not difference of descriptive medians. Keep all 22 recipes and 12 contrasts, order and single sequential RNG stream through all intervals; do not reseed per row. [S, summary/contrast section]

Binding comparison policy:

- Bootstrap resamples: 2000; bootstrap seed: 0; percentile endpoints: 2.5 and 97.5.
- Numeric absolute tolerance: `1e-10`; relative tolerance: `1e-09`.
- Row and column order: exact.
- Strings, counts and formatted intervals: exact.
- Only permitted path change: original/new comparison output directory prefix.
- Only permitted metadata differences: `utc`, `code_version`, `fingerprint`, `run_identity`. These exceptions do not permit changing predecessor fingerprints or scientific contents; the new identity must equal the bound expected identity.

Compare every cell of five CSVs privately, including `all_percase.csv`. Require [B]'s baseline hashes/JSON key sets, new JSON keys adding fingerprint/run_identity, unchanged scientific content, exact 99-case membership, completion/paired/row counts and provisional status. No widened tolerance, sorting, dropped columns or selected-row acceptance. [V, compare_tables/_validate_return]

Return exactly started.json, execution_receipt.json and baseline/actual directories each with all seven files. Receipt binds run, manifest, source, spec/code, private hashes, paths, file hashes, 99 cases, no training and comparison policy. Export `<run_id>-return-PRIVATE.zip` once and verify unchanged originals. Figures/aliases stay private and outside the seven-file equality claim. Only aggregates/count-only diagnostics enter later model review. [S, export; V, RETURN_FILES]

VALID establishes known-case reproduction only; mechanical `scientific_acceptance=False` is distinct from independent scientific acceptance. Failures preserve evidence and stop acceptance, with a concrete BLOCKER[category] in any REVISE rationale (test-set/leakage, code/spec mismatch, metric/statistic, privacy/secret, budget, execution authority/provenance). Other concerns are advisories; APPROVE cannot hide a blocker. Failure is not negative efficacy.

## Preserved measured results and interpretation

Values are transcribed from [O, cell 9]; all recipes have 99 patients. Reproduce all 22 recipes and 12 contrasts, not just the excerpts below.

| Recipe | Mean Dice (exploratory 95% interval) | Repeats/patient |
|---|---|---|
| D_noslice_smoothed | 0.206 (0.169 to 0.247) | 4 |
| U_base_raw | 0.196 (0.161 to 0.236) | 4 |
| U_base_smoothed | 0.204 (0.164 to 0.244) | 4 |
| U_base_at_D_amount | 0.196 (0.158 to 0.235) | 4 |
| U_bc_baseclin_smoothed | 0.204 (0.165 to 0.249) | 2 |
| U_film_baseclin_smoothed | 0.197 (0.157 to 0.240) | 2 |
| U_bc_postint_smoothed | 0.220 (0.180 to 0.266) | 2 |

U-base versus D uses 396 matched observations from 99 patients: 46/48/5 better/worse/tied; lesion-F1 difference −0.019; precision −0.043 (99 valid patients), recall +0.079 (98). Paired median absolute-volume-error difference is +11.1 ml (+6.9 to +14.0), favouring D. At D's amount, U-base minus D Dice is −0.010 (−0.023 to +0.003), with zero volume-error difference by construction. These results do not demonstrate U-base superiority or equivalence.

Clinical network-versus-tree comparisons use 198 observations/99 patients: baseline Dice +0.015 (−0.007 to +0.040); post-intervention +0.015 (−0.003 to +0.034). These are whole-pipeline contrasts. Without matched clinical U-versus-U_base contrasts, no within-network clinical gain is established. Preserve all contrasts/counts [O, cell 9].

## Advisories retained for review

Known 69/30 development exposure prevents untouched-test claims. Clinical network arms use seed 1; U-base uses seeds 1/2, insufficient for a reliable training-variance estimate. Overlapping folds/training sets mean patient bootstrap intervals omit full fitting, split, selection and external-population uncertainty; no multiplicity-adjusted confirmation is claimed.

Shared annotation-assisted caches and mask restrictions limit inference. Differences combine architecture, loss, sampling and preprocessing, not isolated spatial context. Matching clinical digests does not establish admission timing. Post-intervention mTICI/missingness supports neither admission-only nor causal treatment claims. D/U-base smoothed Dice for 29 patients <5 ml is 0.028/0.031. AUROC/AP have 97 valid patients; recall/ASD 98. Preserve undefined values and full truth. [O, cell 9]

S10-R4-01–04 and earlier training/resume/parser/dependency findings remain open absent exact recorded resolutions. Source protections do not establish universal robustness or justify retraining. No clinical utility claim follows.
