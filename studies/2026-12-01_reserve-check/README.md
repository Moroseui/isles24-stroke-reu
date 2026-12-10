# Final test set on held-out patients: segmentation, hard-patient profile and recovery (1 to 3 Dec 2026)

**Question:** Do the frozen results hold on 24 final test patients that no one in the project had looked at? Three questions were fixed in advance:
- **Segmentation (primary):** does the six-network ensemble E6 mark infarcts better than the A1 network alone?
- **Hard-patient profile:** do infarcts with higher admission blood flow, relative to the patient's own normal tissue, again get worse Dice after allowing for infarct size?
- **Recovery (descriptive only):** does the four-field admission model rank 3-month outcomes better than the admission NIHSS alone?

**How:** four notebooks, each step sealed against the one before.
- **Notebook 0 (prepare):** extract the final test patients' admission files, follow-up masks and brain masks. The follow-up masks and outcome files go into locked folders unread.
- **Notebook 1 (predict and evaluate):** runs in stages.
  - It first repeats three reproduction checks on development patients only (`outputs/records/rehearsal_receipt.json`).
  - It then freezes the plan, the six networks' run identities, the recipes, the statistics and the reading rule (`outputs/records/freeze_record.json`, 3 Dec 2026).
  - It predicts from admission inputs and seals the predictions (`outputs/records/predict_manifest_sha256.txt`).
  - Only then does it open the follow-up masks to score them.
  - The amount marked is S, the frozen rule. Comparisons are paired per-patient Dice changes with a 95% patient-bootstrap interval (2,000 resamples). An interval above 0 reads "evidence of improvement", below 0 "evidence of worse performance", and one that includes 0 reads "inconclusive".
- **Notebook 2 (hard-patient profile):**
  - Stage 1 rebuilds the development measures and seals the measures, statistics and reading rule. This seal (`outputs/hard_profile/stage1_seal.json`) is recorded in the freeze record before any final-test file is opened.
  - Stage 2 measures the final test patients and reads their Dice from notebook 1's rows. No model is run.
- **Notebook 3 (recovery):** scores the final test patients with the four-field model fitted for the 26 Oct outcome test; nothing is refitted. It reads the 3-month mRS once. There is no reading rule.

**Ran:** Colab runtimes, 1 to 3 Dec 2026.
- `reserve_check_0_prepare_numpy213_v4.ipynb`: 1 Dec, about 434 s for the run cell.
- `reserve_check_1_predict_evaluate.ipynb`: rehearsal on 1 Dec; freeze, prediction and evaluation on 3 Dec. The saved outputs are from the evaluate stage, about 1,066 s.
- `reserve_check_2_hard_profile.ipynb`: run folder `20261203-204742`, about 744 s.
- `reserve_check_3_outcome.ipynb`: evaluate stage, about 38 s.

**Status:** a blind check, set up in advance. The interim-test result (25 patients) stays the primary held-out result; this check does not replace it. The hard-patient analysis takes its measure where the follow-up infarct lies, so it does not show what was visible at admission. The recovery comparison is descriptive.

## Result

**Segmentation**, from `outputs/segmentation/results.json` (24 of 24 final test patients evaluated, none excluded):
- **Primary, E6 minus A1 alone:** mean Dice change +0.0142 (95% +0.0042 to +0.0260). E6 did better for 15 patients, worse for 6, and tied for 3. Reading: **evidence of improvement**. The pooled Dice change was +0.0124 (+0.0044 to +0.0221).
- **Secondary, E6 minus mean(A1, A1b):** +0.0116 (+0.0024 to +0.0231), evidence of improvement. **A1b alone minus A1 alone:** −0.0033 (−0.0161 to +0.0085), inconclusive.
- **Key secondary, E6 minus mean(tree, A1):** +0.0087 (−0.0112 to +0.0267), inconclusive.
- **Mean Dice by recipe:**

  | Recipe | Mean Dice |
  | --- | --- |
  | A1 alone | 0.265 |
  | E6 | 0.279 |
  | mean(tree, A1) | 0.271 |
  | tree alone | 0.217 |

- **Size groups:** 9 patients under 5 ml, 12 at 5 to 50 ml and 3 at 50 ml or more. The last group is too small to interpret.
- **Pooled with the 25 interim test patients (49, descriptive, not blind):** the primary change is +0.0111 (+0.0033 to +0.0192) and the key secondary +0.0101 (−0.0016 to +0.0217).

**Hard-patient profile**, from `outputs/hard_profile/U3_statistics.csv` and `outputs/hard_profile/summary.md` (partial rank correlation given the 2 mm volume; negative means higher relative blood flow goes with lower Dice):
- **Final test patients:** relative CBF against A1 Dice at S gave −0.669 (−0.832 to −0.317), for 23 patients with an infarct. The pre-set reading is **"supports the association in blind patients"**. That reading covers this one association (A1's Dice at S, adjusted for infarct size, with relative CBF measured inside the eventual infarct); it does not confirm the full hard-patient profile. For comparison, the development figure is −0.559 (−0.690 to −0.392) for 97 patients. With E6 as the score it is −0.681 (−0.846 to −0.326).
- **Secondary measures:** 3 of the 4 had the expected negative sign. The Tmax 2 to 4 s share did not (+0.017).
- **Lesion pattern (descriptive),** from `outputs/hard_profile/Q3_table_by_pattern.csv`:

  | Pattern | Patients | Mean A1 Dice |
  | --- | --- | --- |
  | Single lesion dominant | 9 | 0.307 |
  | Scattered | 8 | 0.129 |
  | Mixed | 6 | 0.428 |
  | No infarct | 1 | count only |

  Adding the largest-piece share to the primary statistic changed it little: −0.666 (−0.840 to −0.306).
- **Plot:** `outputs/hard_profile/figures/primary_relative_cbf_against_dice.png` shows the primary relation for both groups, one point per patient, with no identifiers.

**Recovery (descriptive)**, from `outputs/outcome/q4_results.json`:
- 21 of the 24 final test patients have a 3-month mRS: 12 good outcomes (mRS 0 to 2) and 9 poor.
- The four-field model's AUC was 0.630 (0.333 to 0.898). The admission NIHSS alone gave 0.579 (0.306 to 0.847), a difference of +0.051 (−0.213 to +0.343).
- For context, the earlier outcome test gave a four-field AUC of 0.554 on 22 patients.
- The recovery results are reported in aggregate only.

## Evidence that it ran

- **Notebook 0:**
  - The run cell (execution count 5, about 434 s) prints the gate checks, finds all 216 files already in the mirror, and writes the preparation receipt. That receipt is `outputs/records/prepare_receipt.json`.
  - The superseded first attempt is not included; brain masking failed there for all 24 patients.
- **Notebook 1:**
  - The driver cell (execution count 13, about 1,066 s) prints stage "evaluate", the pipeline code SHA-256 (`fd7bf50b…`) and the results SHA-256 (`0a47d5aa…`). Its end line reads "153 checks passed, 0 failed".
  - `outputs/segmentation/evaluation_receipt.json` has the same code SHA-256 and records 152 passed checks, one fewer than the printed line; the reason is not known. The printed total and the receipt's total are recorded as two separate observations; neither is read as confirming that every check ran. The reported numbers come from the output files, not from these counts.
  - `outputs/segmentation/evaluation_complete.json` and `unblinding_log.json` record a single read of the follow-up masks.
  - The earlier stages left their own records:
    - the rehearsal receipt, which reports that 81 case masks were reproduced bit for bit and all checks passed;
    - the freeze record;
    - the prediction manifest's SHA-256 (`7e46afd2…`). It equals the manifest SHA-256 in the evaluation and hard-profile records.
- **Notebook 2:**
  - The run cell (execution count 3, about 744 s) prints the code SHA-256 (`d1e53ed1…`) and the Stage 1 seal SHA-256 (`605d0ea4…`). It then prints the line "no reserve-patient file has been opened up to this line", the primary result, and "560 checks passed, 0 failed".
  - `outputs/hard_profile/reserve_hard_profile_receipt.json` records 541 passed checks; the summary says its count is taken before the export's privacy checks.
  - `outputs/hard_profile/stage2_runs.json` and the mask-read start record show one reserve stage run with this code.
- **Notebook 3:**
  - The run cell (execution count 4, about 38 s) prints that all hashes were verified, and then the recovery result above.
  - `outputs/outcome/q4_complete.json` and `q4_unblinding_log.json` record a single outcome read (3 Dec 2026, after the freeze).

## Files

| File | What it is |
| --- | --- |
| `notebook/reserve_check_0_prepare_numpy213_v4.ipynb` | Notebook 0 as it ran (account details removed; see MANIFEST.csv) |
| `notebook/reserve_check_1_predict_evaluate.ipynb` | Notebook 1, saved after its evaluate stage |
| `notebook/reserve_check_2_hard_profile.ipynb` | Notebook 2 as it ran |
| `notebook/reserve_check_3_outcome.ipynb` | Notebook 3, saved after its evaluate stage |
| `outputs/records/freeze_record.json` | The freeze: plan and seal SHA-256, the six networks' identities, recipes, statistics and reading rule |
| `outputs/records/rehearsal_receipt.json`, `outputs/records/rehearsal_development_report.json` | Development-only rehearsal checks and results (40 development patients) |
| `outputs/records/predict_manifest_sha256.txt` | SHA-256 of the sealed prediction manifest |
| `outputs/segmentation/results.json` | All segmentation comparisons, recipe means, size groups and the pooled view |
| `outputs/segmentation/per_patient.csv`, `outputs/segmentation/per_patient_native.csv` | Each final-test patient's Dice and volumes by recipe |
| `outputs/segmentation/evaluation_receipt.json`, `evaluation_complete.json`, `evaluation_pending.json`, `unblinding_log.json`, `unblinding_log_starts/` | Checks, hashes and the record of the single mask read |
| `outputs/hard_profile/summary.md`, `outputs/hard_profile/reserve_hard_profile_receipt.json` | The hard-profile run's summary and checks |
| `outputs/hard_profile/stage1_seal.json`, `stage2_runs.json`, `stage2_mask_read_starts/` | The Stage 1 seal and the Stage 2 run records |
| `outputs/hard_profile/U3_statistics.csv`, `U3_statistics.json`, `U3_coverage.json`, `U3_descriptive.json` | Statistics (development and final-test), coverage and descriptive medians |
| `outputs/hard_profile/Q3_lesion_pattern.json`, `Q3_table_by_pattern.csv` | Lesion-pattern classes and results |
| `outputs/hard_profile/figures/primary_relative_cbf_against_dice.png` | Plot of the primary relation |
| `outputs/hard_profile/reserve_measures.csv`, `q3_lesion_pattern_per_patient.csv` | Each final-test patient's tissue measures and lesion pattern (no outcome columns) |
| `outputs/records/prepare_receipt.json` | Notebook 0's receipt: roster hashes, every prepared file with its SHA-256, the clinical files' records and checks |
| `outputs/outcome/q4_results.json` | Recovery comparison, aggregate |
| `outputs/outcome/q4_per_patient.csv` | Each final-test patient's four-field recovery prediction, admission NIHSS, missing fields and 3-month mRS |
| `outputs/outcome/q4_receipt.json` | The recovery run's receipt: inputs, hashes and checks |
| `outputs/outcome/q4_complete.json`, `q4_pending.json`, `q4_unblinding_log.json`, `q4_unblinding_log_starts/` | Records of the single outcome read |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out:
- **Superseded:** the first preparation notebook and its receipt, and the Stage 1-only hard-profile run of 1 Dec.
- **Duplicates:**
  - the export copies of the segmentation and recovery results;
  - a second copy of the Stage 1 seal;
  - the development measures table, which is byte-identical to `studies/2026-11-11_test-hard-profile/outputs/dev_measures.csv`.
- **Not admitted (left in Drive):**
  - prediction masks, scans, feature caches and model checkpoints, including the networks' re-creation runs;
  - the zip bundle and a pickled cache;
  - the sealed prediction manifest and mask digests, whose SHA-256 values are recorded in the included files;
  - development rehearsal per-patient rows;
  - the run ledger, kept as a Google Doc.

The notebooks' code names private Drive folders by path, including the locked folders that held the follow-up masks and clinical files. These are paths only; nothing from those folders is in this repository. Some included receipts carry a check label with a person's first name; the labels are left as written.

In Drive the per-patient tables carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`. Per-patient tables that put segmentation results next to recovery scores are exploratory and come from small groups; see `data/NOTICE.md`.

## Claims

C-RES-01 to C-RES-04 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 10 more files from this study's Drive folder (`Colab Notebooks`, `isles-pilot/reserve-check-PRIVATE/`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/colab-notebooks` | 1 |
| `drive-record/hard_profile` | 2 |
| `drive-record/predict` | 1 |
| `drive-record/prepare` | 4 |
| `drive-record/rehearsal` | 2 |

File types: .json 7, .csv 1, .md 1, .ipynb 1.

1 notebook(s) had the signed-in Colab account name and user ID removed from cell metadata, as for the other notebook snapshots; code and outputs are unchanged.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
## In the public copy

These files differ from the private record: private Drive locators were taken out (see [docs/PUBLIC_COPY.md](../../docs/PUBLIC_COPY.md)). Code, numbers and printed results are unchanged, but a SHA-256 that the run recorded for one of these files (a printed code SHA-256, a COMPLETE.json list or a pin file) matches the original, not this copy. The original and public SHA-256 of each are in PUBLIC_CHANGES.csv at the top of the repository.

- `drive-record/colab-notebooks/Copy of reserve_check_0_prepare.ipynb`: Colab copy-source record: 1
- `notebook/reserve_check_0_prepare_numpy213_v4.ipynb`: Colab copy-source record: 1
