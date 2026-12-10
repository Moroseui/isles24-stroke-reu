# Hard patients and recovery prediction errors (3 to 4 Dec 2026)

**Question:** were the development patients who made infarct prediction hard also the ones whose 3-month recovery was predicted badly? Asked in the 3 Dec walkthrough of the results.

**How:** two private CPU notebooks that read seven saved files from four earlier runs and train nothing.
- **Patients:** development patients only. The "shared-hard" patients are the 17 of 98 with an infarct whom at least four of the five single models placed in the bottom quarter of Dice ([predictability followup](../2026-11-01_predictability-followup/)). The analysed set is the 85 development patients with a 3-month mRS: 14 shared-hard and 71 others.
- **Recovery model:** the four-field admission model (NIHSS, age, pre-stroke mRS, glucose), called A3 in the run records and O3 in the report. Its saved held-out (cross-validated) predictions come from the [outcome prediction](../2026-10-16_outcome-prediction/) run `20261016-175818`. Nothing was refitted.
- **Primary measure, fixed in advance:** each patient's Brier loss, (p − y)², where p is the model's held-out probability of a good outcome (mRS 0 to 2) and y is 1 for a good outcome. Lower is better. The statistic is the mean in shared-hard patients minus the mean in the others, with a 95% percentile bootstrap interval (10,000 resamples within each group, seed 20261203). An interval that includes 0 reads "inconclusive".
- **The rule** (`plan/PRESPEC_hard_outcome_overlap_v5.md`) was written, and revised four times after review, before anything was computed on real data. The question, patients, measure, bootstrap and reading classes stayed the same from v1.
- **Step 1, preflight:** checked Drive's records of the seven inputs (file, version, size, checksum) without opening any of them, and wrote one note for review.
- **Step 2, full check:** started only from that reviewed note (named by its SHA-256 in the notebook's settings). It checked each input's bytes against Drive's checksum, reproduced the earlier runs' recorded numbers (17 shared-hard patients, the 85 with an mRS, the model's AUC 0.751, Brier 0.191 and error 1.341), and only then joined the tables.

**Ran:** Colab CPU runtimes on 4 Dec 2026. Preflight run cell about 208 s; full check run cell about 19 s, attempt folder `20261204-221611-a11d5f`.

**Status:** post hoc, exploratory, development patients only. Not a test; it changes no reported result. The interval treats the model's saved predictions as fixed, so it leaves out the uncertainty from refitting, the correlation that cross-validation creates between patients, and the choice of the shared-hard rule.

## Result

From `outputs/20261204-221611-a11d5f/private/provisional_PRIVATE.json`:
- **Primary:** mean Brier loss 0.156 in the 14 shared-hard patients against 0.198 in the 71 others. The difference is −0.042 (95% −0.138 to +0.081). Reading: **inconclusive**. If anything, the shared-hard patients' recovery was predicted slightly better, not worse.
- **Secondary results** (small, not adjusted for confounders or multiple comparisons; no reading rule applies):
  - **Error on the 0 to 6 mRS scale:** 1.29 against 1.35, a difference of −0.07 (−0.58 to +0.43).
  - **Direction of the error:** for shared-hard patients the predicted mRS was on average 0.57 above the true one (a worse outcome predicted than happened); for the others it was 0.14 below.
  - **Infarcts under 5 ml only:** 9 shared-hard against 15 others, a difference of +0.023 (−0.110 to +0.198).
  - **Shuffle check:** in 10,000 random reassignments of the shared-hard label, 46% gave a difference at least as far from 0. A description, not a p-value.
  - **Not shown:** the outcome mix, calibration and within-outcome comparisons, because a group had fewer than 5 good or 5 poor outcomes.

So the patients who were hard for infarct prediction were not, on this evidence, the ones whose recovery was predicted badly. The recovery model used no imaging, so a pattern either way could reflect shared characteristics, outcome mix, selection or chance.

## Evidence that it ran

- **Preflight notebook, run cell (execution count 3, about 208 s):** prints the code SHA-256 (`74d73f48…`), "anchors passed" for each of the seven inputs, and the note's name and SHA-256 (`e6a90c87…`). That note is `outputs/preflight-20261204-214731-2efed3.json`; its SHA-256 matches.
- **Full-check notebook:** its settings cell holds that same note SHA-256. The run cell (execution count 3, about 19 s) prints the same code SHA-256, the attempt name, the six steps, and "all 189 checks passed and COMPLETE.json verifies". It prints no result by design.
- **Receipt:** `private/overlap_receipt_PRIVATE.json` records the code and rule SHA-256s, the approved note (its file, SHA-256 and contents), each input's Drive revision, MD5 and SHA-256, and no stop. Its check table counts 187 passed and 0 failed; the provisional file says 183 passed before writing. The three totals (189 printed, 187, 183) are recorded as separate observations; the reported numbers come from the output files, not from these counts.
- **Completion marker:** `COMPLETE.json` lists the three private files with their SHA-256s, and the files here match them byte for byte.
- **Inputs:** all seven inputs are already in this repository, and the receipt's SHA-256 for each matches the copy here:
  - `studies/2026-11-01_predictability/outputs/predictability_rows.csv`, `patient_factors.csv` and `predictability_receipt.json`
  - `studies/2026-11-01_predictability-followup/outputs/followup_receipt.json`
  - `studies/2026-10-16_outcome-prediction/outputs/20261016-175818/per_patient.csv` and `export_aggregates_only/outcome_summary.json`
  - `studies/2026-09-22_seeds-features/outputs/run_manifest.json` (the list of the 99 development patients)
- **Code:** the code cell of both notebooks holds `plan/hard_outcome_overlap_cpu.py` byte for byte. Its tests (`plan/test_overlap_r5.py`) ran on made-up data only; `plan/TESTS_hard_outcome_overlap_r5.txt` is their log: 194 passed and 0 failed on the code as run. The log then tests five deliberately broken copies of the code; failures there are the expected result.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_hard_outcome_overlap_preflight_r5.ipynb` | Step 1 as it ran (account details removed; see MANIFEST.csv) |
| `notebook/isles24_hard_outcome_overlap_cpu_r5.ipynb` | Step 2 as it ran (account details removed) |
| `plan/PRESPEC_hard_outcome_overlap_v5.md` | The rule fixed before the run, with what changed in each version |
| `plan/hard_outcome_overlap_cpu.py`, `plan/build_overlap_nb_r5.py` | The code both notebooks run, and the script that built the notebooks from it |
| `plan/test_overlap_r5.py`, `plan/TESTS_hard_outcome_overlap_r5.txt` | The tests on made-up data, and their log |
| `plan/RESPONSE_REVIEW_hard_outcome_overlap_r4_v1.md` | What changed from round 4 to round 5 after review |
| `plan/MANIFEST_SHA256.txt` | The round-5 review packet's checksums (the diffs and unrun notebook copies it lists stay in the project's records) |
| `outputs/preflight-20261204-214731-2efed3.json` | The preflight note: file records only, no patient data |
| `outputs/20261204-221611-a11d5f/COMPLETE.json` | The completion marker |
| `outputs/20261204-221611-a11d5f/private/provisional_PRIVATE.json` | The results: counts, the primary and secondary results, and their caveats |
| `outputs/20261204-221611-a11d5f/private/overlap_receipt_PRIVATE.json` | The receipt: checks, inputs and their checksums, and unrounded results |
| `outputs/20261204-221611-a11d5f/private/joined_per_patient_PRIVATE.csv` | One row per analysed patient: good outcome, predicted probability, true and predicted mRS, shared-hard or not, size group, infarct volume, Brier loss and 0 to 6 error |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

**About the word PRIVATE.** The files and folder keep their original names, because `COMPLETE.json` and the receipt name them; renaming them would break that check. Their own text says they are private and awaiting review, as they were written to be before a decision on sharing. On 10 Dec 2026 the project owner decided that this analysis is included here, under the dataset's licence.

The case IDs are the dataset's own public IDs. The per-patient table puts recovery scores next to segmentation results and comes from small groups; see `data/NOTICE.md`. Values derived from ISLES'24 are shared under CC BY-NC-SA 4.0.

Not included: rounds 1 to 4 of the rule and code (none was run on real data), and the reviews of them; they stay in the project's records and are listed in `INVENTORY.csv`.

## Claims

C-HOO-01 to C-HOO-03 in `CLAIMS.csv`.
## In the public copy

These files differ from the private record: private Drive locators were taken out (see [docs/PUBLIC_COPY.md](../../docs/PUBLIC_COPY.md)). Code, numbers and printed results are unchanged, but a SHA-256 that the run recorded for one of these files (a printed code SHA-256, a COMPLETE.json list or a pin file) matches the original, not this copy. The original and public SHA-256 of each are in PUBLIC_CHANGES.csv at the top of the repository.

- `notebook/isles24_hard_outcome_overlap_cpu_r5.ipynb`: Drive IDs: 14; Drive revision IDs: 7
- `notebook/isles24_hard_outcome_overlap_preflight_r5.ipynb`: Drive IDs: 14; Drive revision IDs: 7
- `outputs/20261204-221611-a11d5f/private/overlap_receipt_PRIVATE.json`: Drive revision IDs: 7
- `plan/hard_outcome_overlap_cpu.py`: Drive IDs: 14; Drive revision IDs: 7
