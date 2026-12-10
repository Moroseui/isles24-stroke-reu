# A large-infarct specialist network: as an ensemble member or behind a 25 ml router (18 Oct 2026)

**Question:** Does A1_bigspec (a network trained with components under 1 ml set to "ignore") help, either averaged with A1 as an ordinary member or used only for patients whose amount S is at least 25 ml?

**How:** saved predictions only; no model is trained. The pool is the 40 development patients of folds 0 and 1, the only ones with out-of-fold predictions from all three networks (A1, A1_repeat, A1_bigspec). Every network is scored against the same full lesion mask. Recipes, all smoothed once, ranked and marked at the amount S:
- **E_plain** = mean(A1, A1_repeat); **E_spec** = mean(A1, A1_bigspec); **E_3** = mean of all three;
- **Router (primary):** E_spec if S ≥ 25 ml, else E_plain; exploratory variants at 10 ml, a soft router, and a diagnostic router that uses the true volume.

Pre-stated comparisons on pooled Dice at S (gain ≥ +0.01, lower bound > -0.005, per-patient mean Dice change ≥ -0.01): **primary Router minus E_plain** (case A), and E_spec minus E_plain (case A′), plus Router minus E_spec and Router minus E_3. If neither case held, the run names case B: the ensemble with the extra member chosen by the ensemble-diagnostics study. A threshold sweep (t = 0.50 to 0.05 on the smoothed map) is descriptive only; no threshold is chosen.

**Ran:** `isles24_spec6_combination_r1c.ipynb`, no training. The run's own timer ended at 598 s; run folder `20261018-081232`. It added A1_bigspec's 40 probability arrays to the fusion study's cache in Drive.

**Status:** exploratory, development; implements sections 6 and 7 of a written plan (plan r3). Finished; the primary reading was NOT PROMISING and the case is B. Only six of the 40 patients have infarcts of 50 ml or more.

## Result

Pooled Dice at S, 40 development patients (`outputs/export_aggregates_only/spec6_summary.csv`):

| Recipe | Pooled Dice (95% CI) |
| --- | --- |
| A1 alone | 0.385 (0.264 to 0.488) |
| A1_repeat alone | 0.400 (0.288 to 0.496) |
| A1_bigspec alone | 0.394 (0.287 to 0.486) |
| mean(tree, A1), the current recipe | 0.400 (0.286 to 0.495) |
| E_plain | 0.403 (0.290 to 0.499) |
| E_spec | 0.402 (0.293 to 0.495) |
| E_3 | 0.409 (0.298 to 0.502) |
| Router, 25 ml (primary) | 0.400 (0.288 to 0.495) |

- **Routing did not help.** Router minus E_plain: -0.003 (-0.006 to +0.000); at 50 ml or more (6 patients): -0.003 (-0.005 to -0.001) (`spec6_comparisons.csv`).
- **The specialist as a member did not help either.** E_spec minus E_plain: -0.001 (-0.013 to +0.011).
- **Router minus E_3:** -0.009 (-0.019 to -0.002).
- **Case B.** Neither case A nor A′ met its criteria, so `spec6_decision.json` names case B, with the frozen recipe for folds 2 to 4 being mean(A1, A1_repeat, A1_histeq), from the ensemble-diagnostics study. The record notes that nothing is trained automatically and estimates about 23 A100 hours to train it.

## Evidence that it ran

- **Saved cell outputs:** cell 5 prints the startup check (164 saved files for the 40 fold 0–1 patients) and cache use (A1 reused for 40; two-fold models reused 40, built 40). Cell 7 prints the summaries and comparisons. Cell 9 ends with "done (spec6-r1c). PRIMARY: NOT PROMISING. SECTION 7 CASE: B." and names the run folder `20261018-081232`.
- **Records:** `spec6_validation_summary.json` and `spec6_provenance.json` carry notebook version `spec6-r1c`, matching the notebook's code; 50 check groups, 1,637 checks passed, 0 failed. The provenance names the ensemble-diagnostics run it used, `20261017-235052`.
- Only this revision (r1c) was found in Drive. Its text says the threshold sweep was added in r1b; no r1b copy was found.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_spec6_combination_r1c.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/export_aggregates_only/spec6_summary.csv` | Every recipe at S and at its own amount |
| `outputs/export_aggregates_only/spec6_comparisons.csv` | The pre-stated and exploratory comparisons with intervals and readings |
| `outputs/export_aggregates_only/spec6_decision.json` | Case A, A′ or B, with criteria and the frozen recipe |
| `outputs/export_aggregates_only/spec6_branches.csv`, `spec6_soft_router_weights.csv` | Where each router sends each size group |
| `outputs/export_aggregates_only/spec6_threshold_sweep.csv` | Descriptive threshold sweep |
| `outputs/export_aggregates_only/spec6_pairwise.csv`, `spec6_pairwise_by_group.csv`, `spec6_who_is_right.csv`, `spec6_diversity_by_group.csv`, `spec6_diversity_by_voxels.csv` | Error structure and diversity of the three networks |
| `outputs/export_aggregates_only/spec6_provenance.json`, `spec6_validation_summary.json`, `spec6_warnings.txt` | Run settings, every check, and the warnings log (none) |
| `outputs/export_aggregates_only/spec6_fig1_comparisons.png`, `spec6_fig2_threshold_sweep.png` | The comparisons; the threshold sweep |
| `outputs/spec6_per_patient.csv`, `spec6_info.csv` | Per patient and recipe: Dice and volumes; per patient amounts, router branches and soft weight |
| `outputs/spec6_pairs.csv`, `spec6_diversity.csv`, `spec6_disagreement.csv` | Per-patient rows behind the diagnostics |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the run's zip bundle `spec6_share.zip` (archives are not admitted); the run folder's `warnings_PRIVATE.txt`, which has the same bytes as the export warnings file; and the 40 A1_bigspec probability arrays it wrote to the fusion study's cache (arrays are not admitted; see `studies/2026-10-17_fusion/`).

The notebook's code names private Drive folders by path when it reads other runs' records. These are paths only; nothing from those folders is in this repository.

In Drive the per-patient tables carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-SPEC-01 to C-SPEC-03 in `CLAIMS.csv`.
