# Ensemble diagnostics: the amount check, where members agree and disagree, and the router branch table (17 Oct 2026)

**Question:** For the network ensembles under consideration, should the amount stay at S, or move to the ensemble's own summed probability (E) or their geometric mean (G)? Where do ensemble members agree and disagree, which extra member adds most, and how would a 25 ml router split the patients?

**How:** saved predictions only; no model is trained. The endpoint is pooled Dice (2·ΣTP / (Σ predicted + Σ true)), with a guardrail that per-patient mean Dice must not fall by more than 0.01.
- **Amount check:** judged on the two-network ensemble A1 + A1_repeat only. E or G qualifies with a pooled gain of at least +0.01, a lower bound above -0.005 and the guardrail; other rows are consistency checks.
- **Diagnostics (all at S):** spatial gains and losses against A1 alone, the diversity identity on the probabilities, pairwise double faults and shared false alarms, add-one and leave-one-out value of each network, and who is right when two models disagree.
- **Router branch table:** how many patients in each true size group the S amount sends to the specialist branch at 25 ml (and at an exploratory 10 ml).
- A1 is scored on all 99 development patients; the two-fold networks (A1_repeat, A1_multiwin, A1_histeq, A1_L, A1_pnorm_v2, A1_pnormct) exist only for folds 0 and 1, so ensemble rows use those 40 development patients.

**Ran:** `isles24_ensdiag_r2.ipynb`, no training. The run's own timer ended at 2,354 s; run folder `20261017-235052` (files written 18 Oct 2026, UTC).

**Status:** exploratory, development; implements sections 3, 4 and the section 6 table of a written plan (plan r3). Finished. Its two outputs fed the specialist-combination study (`studies/2026-10-18_spec6-combination/`).

## Result

- **The amount stays at S.** Neither E nor G qualified on A1 + A1_repeat: E minus S pooled -0.001 (-0.043 to +0.031); G minus S +0.008 (-0.019 to +0.030). Both lowered per-patient mean Dice (-0.042 and -0.014). Sources: `ensdiag_amount_pairs.csv`, `ensdiag_decisions.json` ("neither E nor G qualified; S is kept").
- **Extra member (case-B candidate): A1_histeq.** Add-one gains to A1 + A1_repeat at S: A1_multiwin +0.003, A1_histeq +0.005, A1_L +0.007 (`ensdiag_membership.csv`). A1_histeq and A1_L both qualified and were within 0.003 of each other, so the cheaper, A1_histeq, was named (`ensdiag_decisions.json`). It applies only if the specialist combination failed its own cases.
- **Router split at 25 ml, all 99 patients:** 1 of 28 under-5 ml patients (4%), 10 of 50 at 5 to 50 ml, and 14 of 20 at 50 ml or more go to the specialist branch (`ensdiag_router_branches.csv`).
- **Networks miss much of the same tissue.** The double fault (share of true infarct both miss) of A1 with each two-fold network was 0.597 to 0.609; with the U-Net it was 0.569 and with the tree 0.579 (`ensdiag_pairwise.csv`).

## Evidence that it ran

- **Saved cell outputs:** cell 5 prints the startup check (409 saved files for 99 patients) and cache use (A1 reused for 99; two-fold models reused 240, built 0). Cell 7 prints the summaries and the router line. Cell 9 ends with "done (ensdiag-r2). Amount rule: S. Case-B candidate: A1_histeq." and names the run folder `20261017-235052`.
- **Records:** `ensdiag_validation_summary.json` and `ensdiag_provenance.json` carry notebook version `ensdiag-r2`, matching the notebook's code; 45 check groups, 3,333 checks passed, 0 failed.
- The code banner in cell 5 still reads "(r1)"; the version constant and every record say r2. Only one revision was found in Drive.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_ensdiag_r2.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/export_aggregates_only/ensdiag_decisions.json` | The amount rule chosen, the case-B candidate and the router note |
| `outputs/export_aggregates_only/ensdiag_amounts.csv`, `ensdiag_amount_pairs.csv` | Each recipe at S, E and G; paired differences |
| `outputs/export_aggregates_only/ensdiag_marginal.csv`, `ensdiag_membership.csv`, `ensdiag_addone_vs_diversity.csv` | Add-one, leave-one-out and step values; membership criteria |
| `outputs/export_aggregates_only/ensdiag_pairwise.csv`, `ensdiag_who_is_right.csv` | Pairwise error structure; who is right when two models disagree |
| `outputs/export_aggregates_only/ensdiag_diversity_by_*.csv`, `ensdiag_spatial_by_*.csv` | Diversity identity and spatial changes by voxel set, perfusion state and size group |
| `outputs/export_aggregates_only/ensdiag_router_branches.csv` | Router branch table |
| `outputs/export_aggregates_only/ensdiag_provenance.json`, `ensdiag_validation_summary.json`, `ensdiag_warnings.txt` | Run settings, every check, and the warnings log (none) |
| `outputs/export_aggregates_only/ensdiag_fig1_amounts.png`, `ensdiag_fig2_marginal.png` | Amount check; marginal value of each network |
| `outputs/ensdiag_per_patient.csv`, `ensdiag_info.csv` | Per patient and recipe: Dice, volumes; per patient amounts |
| `outputs/ensdiag_diversity.csv`, `ensdiag_spatial.csv`, `ensdiag_pairs.csv`, `ensdiag_disagreement.csv` | Per-patient rows behind the diagnostics |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the run's zip bundle `ensdiag_share.zip` (archives are not admitted), and the run folder's `warnings_PRIVATE.txt`, which has the same bytes as the export warnings file. The two-fold probabilities it reused sit in the fusion study's cache in Drive (see `studies/2026-10-17_fusion/`).

The notebook's code names private Drive folders by path when it reads other runs' records. These are paths only; nothing from those folders is in this repository.

In Drive the per-patient tables carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-ENS-01 to C-ENS-03 in `CLAIMS.csv`.
