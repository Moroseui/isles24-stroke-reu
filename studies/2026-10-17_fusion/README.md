# Combining the models already trained, judged on pooled Dice (17 Oct 2026)

**Question:** Can the saved predictions of the tree, the small U-Net and the nnU-Net networks be combined so that tissue is placed better than by the current recipe, mean(tree, A1), at the same amount? Does a two-network ensemble beat one network?

**How:** saved predictions only; no model is trained. The endpoint is pooled Dice (2·ΣTP / (Σ predicted + Σ true)), chosen for this experiment after earlier results; it weights large infarcts most. Guardrail: per-patient mean Dice must not fall by more than 0.01.
- **Primary (pre-stated):** max(tree, A1) minus mean(tree, A1), same smoothing, region and fixed amount S. PROMISING needs a pooled gain of at least +0.01, a lower bound above -0.005 and the guardrail.
- **Full set, 99 development patients (exploratory):** each model alone, every pair and the triple of {tree, U-Net, A1} under five operators (mean, max, rank-max, noisy-OR, geometric mean), at S and at the tree's amount.
- **Screen set, 40 development patients of folds 0 and 1 (descriptive):** the two-fold networks alone and as ensembles, which model finds which infarct, an ensemble growth curve, and what share of infarct the union of all masks captures.
- Picking the best exploratory row is development model selection, not an unbiased estimate.

**Ran:** `isles24_fusion_r2.ipynb`, no training. The run's own timer ended at 2,346 s; run folder `20261017-211837`. This run built the cache of two-fold network probabilities in Drive that later studies reused.

**Status:** exploratory, development. Finished; the pre-stated reading was NOT PROMISING.

## Result

- **Primary:** max(tree, A1) minus mean(tree, A1) at S: pooled Dice -0.002 (-0.004 to +0.001); per-patient mean -0.003 (-0.005 to -0.001); 28 better / 47 worse / 24 tied (`fusion_paired_full.csv`). `fusion_decision.json` records "NOT PROMISING".
- **Full set at S, pooled Dice** (`fusion_summary_full_S.csv`): tree alone 0.374, U-Net alone 0.351, A1 alone 0.405, mean(tree, A1) 0.414, geometric mean(tree, A1) 0.416, geometric mean of all three 0.416.
- **Two networks beat one on the screen set.** A1 + A1_repeat minus A1 alone at S: pooled Dice +0.018 (+0.006 to +0.033); all seven available nnU-Nets minus A1 alone: +0.029 (+0.015 to +0.047) (`fusion_paired_screen.csv`).
- **Ensemble growth on the screen set** (`fusion_ensemble_growth.csv`, fixed order): pooled Dice 0.385 with A1 alone, 0.403 with two networks, 0.418 with all nine models.
- **Union of masks:** the union of the nine evaluated masks captured 0.541 of true infarct, against 0.363 for the best single model; this is not a bound on probability fusion (`fusion_ceilings.csv`).
- **Small specks:** 850 of 975 true components on the 2 mm grid were under 1 ml, holding 3% of infarct voxels pooled; 16 patients had all their infarct in such components (`fusion_specks.csv`).

## Evidence that it ran

- **Saved cell outputs:** cell 5 prints the startup check (409 saved files for 99 patients) and cache use (A1 reused for 99; two-fold models built 240). Cell 7 prints the summaries. Cell 9 ends with "done (fusion-r2). READING: NOT PROMISING" and names the run folder `20261017-211837`.
- **Records:** `fusion_validation_summary.json` and `fusion_provenance.json` carry notebook version `fusion-r2`, matching the notebook's code; 40 check groups, 2,521 checks passed, 0 failed.
- Only one revision of this notebook was found in Drive.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_fusion_r2.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/export_aggregates_only/fusion_decision.json` | The primary comparison, criteria and reading |
| `outputs/export_aggregates_only/fusion_summary_full_S.csv`, `fusion_summary_full_T.csv`, `fusion_paired_full.csv` | Full set: every recipe at S and at the tree's amount; paired differences |
| `outputs/export_aggregates_only/fusion_summary_screen.csv`, `fusion_paired_screen.csv` | Screen set: each network and ensemble; paired differences |
| `outputs/export_aggregates_only/fusion_ensemble_growth.csv`, `fusion_ceilings.csv` | Ensemble growth curve; union and oracle-choice shares |
| `outputs/export_aggregates_only/fusion_complementarity.csv`, `fusion_unique_capture_location.csv`, `fusion_pairwise_overlap.csv`, `fusion_agreement_with_A1.csv`, `fusion_dice_correlation.csv` | Which model finds which infarct, where, and how the models' Dice values move together |
| `outputs/export_aggregates_only/fusion_specks.csv` | Infarct components under 1 ml |
| `outputs/export_aggregates_only/fusion_provenance.json`, `fusion_validation_summary.json`, `fusion_warnings.txt` | Run settings, every check, and the warnings log (none) |
| `outputs/export_aggregates_only/fusion_fig1_recipes.png`, `fusion_fig2_unique_capture.png`, `fusion_fig3_ensemble_growth.png` | Recipes on the full set; unique capture; ensemble growth |
| `outputs/fusion_per_patient.csv`, `fusion_info.csv` | Per patient and recipe: Dice, volumes, lesion F1; per patient amounts and union facts |
| `outputs/fusion_growth.csv`, `fusion_pairs.csv`, `fusion_complementarity.csv`, `fusion_specks.csv` | Per-patient rows behind the growth curve, pairwise overlap, complementarity and specks |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out:
- the run's zip bundle `fusion_share.zip` (archives are not admitted);
- the run folder's `warnings_PRIVATE.txt`, which has the same bytes as the export warnings file;
- the probability cache `nn_prob_2mm/` in the study's Drive folder: per-patient compressed arrays (`.npz`, about 0.2 to 0.55 MB each, several hundred in all, not counted one by one) in seven network subfolders. Six were built by this run; the seventh, `A1_bigspec`, was added on 18 Oct by the specialist-combination study. Arrays are not admitted.

The notebook's code names private Drive folders by path when it reads other runs' records. These are paths only; nothing from those folders is in this repository.

In Drive the per-patient tables carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-FUS-01 to C-FUS-03 in `CLAIMS.csv`.
