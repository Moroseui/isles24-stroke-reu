# Choosing the amount from the probabilities: expected-Dice decoding, plus three diagnostics (17 Oct 2026)

**Question:** With the Sprint 14 ranking held fixed, does an approximate expected-Dice decision rule (D1) choose better amounts than the summed probability (S)? Only the number of voxels marked changes.

**How:** D1 marks the amount k that maximises 2 × (sum of probability over the top-k voxels) / (k + total probability), using the unsmoothed average of tree and nnU-Net; nothing is fitted. Primary comparison: D1 minus S. Secondary rows: D1 minus the tree's amount, D1 with the region-only probability total, and a component decoder (the same objective on whole components of the S mask). The best amount along this ranking and the true amount use the true infarct and are reference rows only. Three descriptive diagnostics follow, all on the S mask: components that touch no infarct (2c), whether missed tissue looks different from correctly left-out tissue (2a), and where the missed tissue lies (2b). Pre-stated rule: PROMISING only if D1 minus S gains at least +0.01, its lower bound is above -0.005, and no size group of 10 or more patients loses more than 0.01.

**Ran:** `isles24_decoding_r2.ipynb`, 99 development patients, no training. The run's own timer ended at 847 s; run folder `20261017-185957`.

**Status:** exploratory, development. Finished; the pre-stated reading was NOT PROMISING. The diagnostics are descriptive and use the true infarct.

## Result

Mean Dice on the 99 development patients (from `outputs/export_aggregates_only/decode_summary.csv`):

| Amount rule | Mean Dice (95% CI) |
| --- | --- |
| Tree's amount | 0.247 (0.203 to 0.294) |
| Summed probability, S (primary comparator) | 0.249 (0.204 to 0.298) |
| D1, expected-Dice decoding (primary) | 0.251 (0.205 to 0.299) |
| Component decoder on the S mask | 0.249 (0.204 to 0.298) |
| Best amount along this ranking (reference) | 0.331 (0.281 to 0.385) |
| True amount (reference) | 0.305 (0.254 to 0.362) |

- **D1 changed almost nothing.** D1 minus S: +0.001 (-0.004 to +0.007), 51 better / 36 worse / 12 tied (`decode_paired.csv`). It closed about 2% of the gap to the best amount along this ranking (`decode_decision.json`, 0.0176).
- **By size:** -0.006 under 5 ml (28 patients), -0.001 at 5 to 50 ml (50), +0.017 (+0.003 to +0.031) at 50 ml or more (20) (`decode_paired_by_group.csv`).
- **Reading:** the mean-gain criterion failed; the other two held; `decode_decision.json` records "NOT PROMISING".
- **Components (2c):** removing every S-mask component that touches no infarct would raise mean Dice from 0.249 to 0.266 (oracle); keeping the best subset of existing components, to 0.268 (oracle). The component decoder that uses no outcome stayed at 0.249 (`decode_2c_components.csv`, all-patients row).
- **Missed tissue (2a):** against unmarked non-infarct tissue in the same tissue class and distance band, the smoothed average score separated missed infarct with mean AUC 0.699 (0.665 to 0.732) for missed tissue meeting neither perfusion rule (88 patients); raw CBF gave 0.425, Tmax 0.615 (`decode_2a_auc.csv`).

## Evidence that it ran

- **Saved cell outputs:** cell 5 prints the startup check (403 saved files for 99 patients), the probability cache use, and the patient-by-patient reproduction (0.247, 0.249, 0.305). Cell 7 prints the summaries. Cell 9 ends with "done (decode-r2). READING: NOT PROMISING", names the run folder `20261017-185957` and the 4 example panels.
- **Records:** `decode_validation_summary.json` and `decode_provenance.json` carry notebook version `decode-r2`, matching the notebook's code; 27 check groups, 1,779 checks passed, 0 failed.
- The code banner in cell 5 still reads "(r1)"; the version constant and every record say r2. Only one revision was found in Drive.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_decoding_r2.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/export_aggregates_only/decode_summary.csv` | Mean Dice, lesion F1 and volume errors for each amount rule |
| `outputs/export_aggregates_only/decode_paired.csv`, `decode_paired_by_group.csv` | Paired differences with intervals, overall and by true size group |
| `outputs/export_aggregates_only/decode_decision.json` | The pre-stated criteria and the reading |
| `outputs/export_aggregates_only/decode_extremes.csv` | How often each rule marks very small or very large amounts |
| `outputs/export_aggregates_only/decode_2c_components.csv` | Component diagnostics by size group |
| `outputs/export_aggregates_only/decode_2a_auc.csv`, `decode_2a_coverage.csv` | Missed-tissue AUCs by measure; how much missed tissue each set covers |
| `outputs/export_aggregates_only/decode_2b_location.csv`, `decode_2b_occlusion_site.csv` | Where missed tissue lies; capture by occlusion-site label (names unverified) |
| `outputs/export_aggregates_only/decode_provenance.json`, `decode_validation_summary.json`, `decode_warnings.txt` | Run settings, every check, and the warnings log (none) |
| `outputs/export_aggregates_only/decode_fig1_primary_by_group.png`, `decode_fig2_amount_vs_true.png`, `decode_fig3_missed_tissue_auc.png` | D1 minus S by size group; amounts against true volume; missed-tissue AUCs |
| `outputs/decode_per_patient.csv` | Per patient and rule: Dice, lesion F1, volumes, components |
| `outputs/decode_info.csv` | Per patient: fold, true volume, probability totals, D1 objective, region facts, missed volumes |
| `outputs/decode_components.csv`, `decode_2a.csv`, `decode_2b.csv` | Per-patient rows behind 2c, 2a and 2b |
| `outputs/panels/case_A.png` to `case_D.png`, `outputs/panels/panel_key.csv` | Four example slices and the key linking each panel to its case, size group and missed volume |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the run's zip bundle `decode_share.zip` (archives are not admitted), and the run folder's `warnings_PRIVATE.txt`, which has the same bytes as the export warnings file.

The notebook's code names private Drive folders by path when it checks other runs' records. These are paths only; nothing from those folders is in this repository.

In Drive the per-patient tables and the panel folder carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-patient tables and the example panels are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-DEC-01 to C-DEC-03 in `CLAIMS.csv`.
