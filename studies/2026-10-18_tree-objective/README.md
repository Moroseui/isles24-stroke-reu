# Retraining the tree with voxel weighting and within-patient ranking (18 Oct 2026)

**Question:** Does the Sprint 8 gradient-boosted tree place tissue better if it is retrained with a different objective, in particular ranking voxels within each patient (T2), instead of plain per-voxel classification (T0)?

**How:** six arms, five development folds each, on the same sampled voxels, row order and normative statistics:
- **T0 (control):** Sprint 8's tree reproduced (binary logistic, 400 trees, depth 6, 60,000 sampled voxels per training patient);
- **T0p:** T0 with a different booster seed only;
- **T1:** every tissue voxel weighted equally;
- **T1s:** equal infarct weight per patient;
- **T2 (primary):** pairwise ranking within each patient;
- **T2w:** T2 with one weight per patient in proportion to infarct volume.

Each arm's scores were smoothed and marked at the fixed amount S, so only placement differs. Primary (pre-stated): T2 alone minus T0 alone, pooled Dice, all 99 development patients out of fold. PROMISING needs a gain of at least +0.01, a lower bound above -0.005, and per-patient mean Dice falling by no more than 0.01. Also reported (exploratory): T2w minus T2, fusion of each arm with A1, each arm's own amount, and diversity against A1.

**Ran:** `isles24_tree_objective_r1b.ipynb` on a Colab GPU runtime (XGBoost 3.4.1 on cuda). The run's own timer ended at 1,349 s; run folder `20261018-031753`.

**Status:** exploratory, development; implements a written plan (plan r2). Finished; the pre-stated reading was NOT PROMISING.

## Result

Pooled Dice at S, 99 development patients (`outputs/export_aggregates_only/treeobj_summary.csv`):

| Recipe | Pooled Dice (95% CI) | Mean Dice per patient |
| --- | --- | --- |
| Saved Sprint 8 tree | 0.374 (0.305 to 0.432) | 0.207 |
| T0, control | 0.374 (0.305 to 0.432) | 0.207 |
| T1s, equal infarct weight per patient | 0.377 (0.308 to 0.433) | 0.217 |
| T2, within-patient ranking (primary) | 0.373 (0.302 to 0.430) | 0.209 |
| T2w, ranking with large-infarct weight | 0.369 (0.299 to 0.426) | 0.205 |
| A1 alone | 0.405 (0.334 to 0.464) | 0.241 |
| mean(saved tree, A1), the current recipe | 0.414 (0.345 to 0.472) | 0.249 |

- **Ranking did not help.** T2 minus T0: -0.002 (-0.012 to +0.008); per-patient mean +0.003 (-0.010 to +0.016); at 50 ml or more +0.000 (-0.009 to +0.010) (`treeobj_paired.csv`). `treeobj_decision.json` records "NOT PROMISING".
- **Extra large-infarct weight did not help:** T2w minus T2 -0.004 (-0.008 to +0.000).
- **T1s raised per-patient mean Dice slightly** (+0.010, +0.000 to +0.021) with no pooled change (+0.003, -0.003 to +0.010). Fused with A1 by rank averaging, it stayed below the current recipe: -0.014 (-0.026 to -0.004).
- **The control reproduced Sprint 8 exactly:** maximum absolute difference 0.0 and median Spearman 1.0 in every fold, with the same infarct row counts as the Sprint 8 log (`treeobj_reproduction_by_fold.csv`).

## Evidence that it ran

- **Saved cell outputs:** cell 5 prints the startup check (403 saved files for 99 patients) and "XGBoost 3.4.1 on cuda". Cell 7 prints training of the six arms per fold, with infarct row counts matching the Sprint 8 log. Cell 9 prints "scored 99/99 patients". Cell 11 prints the summaries. Cell 13 ends with "done (treeobj-r1b). PRIMARY READING: NOT PROMISING. T0 reproduces the saved Sprint 8 tree exactly".
- **Records:** `treeobj_validation_summary.json` and `treeobj_provenance.json` carry notebook version `treeobj-r1b`, run hash `0a99142cbb2a` and the run identity also written into each fold's metadata (`outputs/treeobj_fold_meta.json`); 40 check groups, 2,437 checks passed, 0 failed.
- Only this revision (r1b) was found in Drive.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_tree_objective_r1b.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/export_aggregates_only/treeobj_summary.csv` | Every arm, fusion and amount |
| `outputs/export_aggregates_only/treeobj_paired.csv` | The primary and exploratory comparisons with intervals and readings |
| `outputs/export_aggregates_only/treeobj_decision.json` | The pre-stated criteria and the reading |
| `outputs/export_aggregates_only/treeobj_reproduction_by_fold.csv`, `treeobj_run_facts.csv` | T0 against the saved Sprint 8 tree per fold; device, version, rows and weights per fold |
| `outputs/export_aggregates_only/treeobj_amounts.csv`, `treeobj_diversity.csv` | Each arm's own amount; diversity against A1 |
| `outputs/export_aggregates_only/treeobj_provenance.json`, `treeobj_validation_summary.json`, `treeobj_warnings.txt` | Run settings, every check, and the warnings log (none) |
| `outputs/export_aggregates_only/treeobj_fig1_tree_alone.png` | Each arm minus T0, all patients and 50 ml or more |
| `outputs/treeobj_per_patient.csv` | Per patient and recipe: Dice, volumes, lesion F1, voxel AUC |
| `outputs/treeobj_reproduction.csv`, `treeobj_amounts.csv`, `treeobj_diversity.csv` | Per-patient rows behind the reproduction, amounts and diversity |
| `outputs/treeobj_fold_meta.json` | Per fold: held-out cases, row counts, hashes of the sampled voxels, run and code identities |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the run's zip bundle `treeobj_share.zip` (archives are not admitted); the run folder's `warnings_PRIVATE.txt`, which has the same bytes as the export warnings file; and the five per-fold score caches in the study's `fold_scores/` folder in Drive (`.npz`, about 60 to 64 MB each; arrays and files over 20 MB are not admitted).

The notebook's code names private Drive folders by path when it reads other runs' records. These are paths only; nothing from those folders is in this repository.

In Drive the per-patient tables carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-TOBJ-01 to C-TOBJ-02 in `CLAIMS.csv`.
