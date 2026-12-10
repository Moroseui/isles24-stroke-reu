# Growing the infarct from confident seeds instead of ranking by probability (17 Oct 2026)

**Question:** At the same amount of predicted tissue, does growing the infarct outward from confident seeds put that tissue in better places than taking the highest-probability voxels?

**How:** p is the Sprint 14 smoothed average of the tree and nnU-Net + CTA. Seeds are local maxima of p with p ≥ 0.5, at least 10 mm apart. Each tissue voxel gets the cheapest path cost from any seed, with step cost 1/(0.05 + p); the front marks the voxels with the lowest cost, up to the tree's predicted voxel count. Patients with no seed fall back to the probability ranking. Primary comparison (pre-stated): Dice of the front minus Dice of the probability ranking, at the tree's amount. PROMISING only if the mean gain is at least +0.01, the lower bound is above -0.005, and no size group of 10 or more patients loses more than 0.01. Secondary rows: plain distance growth from the same seeds, a Tmax-based cost, another amount, and the true amount (not deployable). Descriptive audits of missed tissue, ordering, perfusion availability and infarct outside the tissue region use the true infarct.

**Ran:** `isles24_growth_front_r2.ipynb`, 99 development patients, no training. The run's own timer ended at 1,796 s; run folder `20261017-054517`.

**Status:** exploratory, development. Finished; the pre-stated reading was NOT PROMISING.

## Result

Mean Dice at the tree's amount, 99 development patients (`outputs/export_aggregates_only/growth_summary.csv`):

| Ordering | Mean Dice (95% CI) |
| --- | --- |
| Tree (smoothed) | 0.208 (0.170 to 0.248) |
| nnU-Net + CTA (smoothed) | 0.237 (0.193 to 0.281) |
| Average, probability ranking (comparator) | 0.247 (0.203 to 0.294) |
| Front, cost 1/(0.05 + p) (primary) | 0.241 (0.199 to 0.284) |
| Distance growth from the same seeds | 0.225 (0.187 to 0.265) |
| Front with a Tmax-based cost | 0.219 (0.180 to 0.259) |

- **The front was slightly worse.** Front minus probability ranking: -0.006 (-0.012 to -0.001), 13 better / 26 worse / 60 tied (`growth_paired.csv`).
- **Most patients had no seed.** 60 of 99 had no voxel with p ≥ 0.5 as a seed, so their front equals the probability ranking; that explains the 60 ties (`growth_seeds.csv`).
- **The loss sits in the large infarcts:** group means -0.000 under 5 ml, +0.002 at 5 to 50 ml, -0.037 at 50 ml or more (`growth_decision.json`).
- **Reading:** all three criteria failed; `growth_decision.json` records "NOT PROMISING".
- **Infarct outside the tissue region:** 212.8 of 3,358.7 ml of true infarct (6.3%) lay outside the region every ordering is limited to (`growth_outside_region.csv`).
- **Side checks:** no development patient had a raw or NCCT-registered CTP file in the image root checked; the project-folder search stopped after 180 s (`growth_ctp_inventory.json`). Of the eight timing columns checked in the baseline clinical table, the seven time intervals had no value for any patient; only the wake-up flag had values, for 98 of 99 (`growth_timing_coverage.csv`).

## Evidence that it ran

- **Saved cell outputs:** cell 5 prints the startup check (402 saved files for 99 patients) and the patient-by-patient reproduction of Sprint 14 (tree 0.208, nnU-Net 0.237, average 0.247). Cell 7 prints the summaries; cell 9 the side checks. Cell 11 ends with "done (growth-front-r2). READING: NOT PROMISING" and names the run folder `20261017-054517`.
- **Records:** `growth_validation_summary.json` and `growth_provenance.json` carry notebook version `growth-front-r2`, matching the notebook's code; 27 check groups, 3,126 checks passed, 0 failed.
- Only one revision of this notebook was found in Drive.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_growth_front_r2.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/export_aggregates_only/growth_summary.csv` | Dice, lesion F1, recall, precision and false positives for each ordering and amount |
| `outputs/export_aggregates_only/growth_paired.csv`, `growth_paired_by_group.csv` | Paired differences with intervals, overall and by true size group |
| `outputs/export_aggregates_only/growth_decision.json` | The pre-stated criteria and the reading |
| `outputs/export_aggregates_only/growth_seeds.csv`, `growth_seeds_by_group.csv` | Seed counts |
| `outputs/export_aggregates_only/growth_missed_tissue.csv`, `growth_order_audit.csv` | Where missed tissue lies (distance, perfusion state, side); how much must be marked to reach 50% and 80% recall |
| `outputs/export_aggregates_only/growth_perfusion_availability.csv`, `growth_outside_region.csv` | Infarct where perfusion maps are empty; infarct outside the tissue region |
| `outputs/export_aggregates_only/growth_timing_coverage.csv`, `growth_ctp_inventory.json` | Side checks: timing columns in the clinical table; raw CTP files |
| `outputs/export_aggregates_only/growth_provenance.json`, `growth_validation_summary.json`, `growth_warnings.txt` | Run settings, every check, and the warnings log (none) |
| `outputs/export_aggregates_only/growth_fig1_primary_by_group.png`, `growth_fig2_missed_by_distance.png` | Front minus ranking by size group; missed tissue by distance |
| `outputs/growth_per_patient.csv` | Per patient, amount and ordering: Dice, precision, recall, volumes, components |
| `outputs/growth_seeds_amounts.csv`, `growth_missed_audit.csv`, `growth_order_audit.csv` | Per-patient rows behind the seed, missed-tissue and ordering audits |
| `outputs/overlays/example_A.png` to `example_C.png` | Three example slices with the orderings drawn (no key file was written) |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the run's zip bundle `growth_front_share.zip` (archives are not admitted), and the run folder's `warnings_PRIVATE.txt`, which has the same bytes as the export warnings file.

The notebook's code names private Drive folders by path, including the folder of clinical tables it reads for the timing check. These are paths only; nothing from those folders is in this repository beyond the counts in `growth_timing_coverage.csv`.

In Drive the per-patient tables and the overlay folder carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-patient tables and the example overlays are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-GRO-01 to C-GRO-02 in `CLAIMS.csv`.
