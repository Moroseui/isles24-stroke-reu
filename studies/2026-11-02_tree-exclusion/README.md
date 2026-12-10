# Dropping hard-to-explain training patients from the tree (2 Nov 2026)

**Question:** Does the distance-repaired tree (tree_TD) place infarct better when it is trained without the patients whose infarct is least explained by the admission maps?

**How:** five-fold training on the 99 development patients, with every patient scored out of fold. Only the training set changes between arms:
- **C (control):** the usual training set, reproduced exactly against the saved tree.
- **X1 (exclusion):** within each fold's training patients only, drop the quarter of eligible patients with the highest share of in-mask infarct outside both admission threshold regions (Tmax > 6 s and the core-rule region). Eligible means an infarct lying inside the eligible mask. 19 patients are dropped per fold. Patients with no infarct are never dropped.
- **R11 to R15:** five fixed random drops of the same number per size group (under 5, 5 to 50, 50 ml or more) from the same eligible patients.

All arms are scored with the frozen S_TD amount (the shared amount computed with the distance-repaired tree), so this tests placement, not amount. Measures are tree-alone Dice, Dice of mean(tree, A1), and the tree's AUC inside the eligible mask.

The screening rule was fixed in advance. It passes only if:
- X1 gains at least 0.01 Dice over C;
- the lower 95% bounds against both C and the random drops are above 0;
- no size group (of at least 10 patients) loses more than 0.01.

**Ran:** `isles24_tree_exclusion_gpu_r1b.ipynb` on a Colab A100 GPU runtime (XGBoost 3.4.1), about 30 minutes (the printed timer ends at 1,808 s), run folder `20261102-054633`.

**Status:** post hoc, exploratory, development patients only. A gain would not have shown that the dropped patients had wrong labels. Nothing here changes an earlier result.

## Result

From `outputs/T3_comparisons.csv` (paired mean differences over 99 patients, 95% bootstrap intervals):
- **Dropping these patients did not help the tree:** X1 − C tree-alone Dice −0.0023 (−0.0061 to 0.002). Against the mean of the random drops it was 0.0006 (−0.0031 to 0.0045).
- **The combined prediction did not change:** mean(tree, A1) Dice, X1 − C 0.0004 (−0.0021 to 0.0029).
- By size group, X1 − C tree Dice was 0.0012 for under 5 ml (28 patients), −0.0034 for 5 to 50 ml (50) and −0.0045 (−0.0088 to −0.0009) for 50 ml or more (20).
- For the 17 shared-hard patients (as defined in `studies/2026-11-01_predictability-followup/`), X1 − C was −0.0001 (−0.0015 to 0.0011).

From `outputs/summary.md`: control means were tree Dice 0.2197, mean(tree, A1) Dice 0.2546 and tree AUC 0.8704; X1 means were 0.2174, 0.2551 and 0.8741. The reading is "did not meet the pre-set screening rule".

## Evidence that it ran

- **Cell 7 (run):** its saved printed output shows:
  - the code SHA-256 (`8c1ef011…`);
  - the device (A100) and the 17 shared-hard patients rebuilt;
  - for each fold, the control reproduced exactly (maximum difference 0) and 19 patients dropped;
  - the comparison line;
  - the end line: 1,301 checks passed, 0 failed, 0 warnings.

  The saved copy of this cell has no execution count or timing metadata, but its printed output is present.
- **Receipt:** `outputs/tree_exclusion_receipt.json` names the notebook (`tree-exclusion-gpu-r1b`), the run stamp and the same code SHA-256, and records 1,295 passed checks. `outputs/summary.md` states that its count is taken before the export's privacy checks, which explains the gap.
- Cell 3 connects Drive; cell 5 only writes the code file.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_tree_exclusion_gpu_r1b.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/summary.md`, `outputs/tree_exclusion_receipt.json` | The run's summary, and its checks, code SHA-256, fold details, rule and results |
| `outputs/T3_comparisons.csv` | All paired comparisons, overall and by size group and shared-hard status |
| `outputs/tree_exclusion_per_patient.csv` | Each development patient's out-of-fold scores in every arm |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out:
- **Saved per-fold state** (`state/fold0.npz` to `fold4.npz`, 70 to 75 MB each): arrays kept so the run could resume. They are too large and in a format that is not admitted.
- The run's zip bundle (archives are not admitted; it was not opened).

No recovery (outcome) data is used or included here.

The notebook's code names private Drive folders by path. These are paths only; nothing from those folders is in this repository.

In Drive the per-patient table carries `_PRIVATE` in its name; the name here drops it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-TEXC-01 to C-TEXC-02 in `CLAIMS.csv`.
