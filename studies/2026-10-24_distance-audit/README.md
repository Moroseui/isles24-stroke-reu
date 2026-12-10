# Why the tree's "distance to the occlusion" feature was constant (24 Oct 2026)

**Question:** The vessel-territory analysis (`studies/2026-10-24_vessel-territory/`) found that the saved tree feature "distance to the occlusion" is the same everywhere in most patients. Is that explained by how the tree's feature code resampled the occlusion annotation?

**How:** for each of the 99 development patients the notebook found the source files as the tree's code did, measured the occlusion annotation in its own scan, rebuilt the 2 mm feature grid, resampled the annotation the same way (nearest neighbour), and re-ran the distance and affected-side rules. It checked the rebuilt columns against the saved feature cache. It never read an infarct mask, changed no saved file and trained nothing. The affected side was also compared with a side taken from the vessel labels of the vessel-territory run.

**Ran:** `isles24_distance_audit_r1b.ipynb` on a Colab CPU runtime; all 99 patients audited by 1,117 s.

**Status:** diagnostic, development. Its verdict line reads "MECHANISM CONFIRMED".

## Result

From `outputs/distance_audit_summary.json`:

- **The saved distance was a constant 150 mm in 85 of 99 patients.** In 4 the occlusion file was present but empty; in 81 the annotation was not empty but fewer than 5 voxels survived nearest-neighbour resampling to 2 mm, and the code then sets 150 mm everywhere. No constant patient was left unexplained.
- **The rebuild matched the cache for all 99 patients**: the grid, the Tmax column, the distance column and the affected-side column (largest differences 0).
- **The annotations are tiny.** The median non-empty annotation is 0.01 ml (30 native voxels); nearest-neighbour resampling keeps a median of 2 voxels.
- **Affected side against the vessel-derived side** (`outputs/side_agreement_by_method.csv`): 13 of 13 agree where the side came from the occlusion centroid, 73 of 78 where it came from the Tmax asymmetry. The vessel-derived side is itself uncertain, so this is agreement, not proof.

The distance repair (`studies/2026-10-24_distance-repair/`) followed this audit.

## Evidence that it ran

- **Cells 5, 7 and 9** have saved printed output: 99 development patients indexed, the reference side read from the vessel-territory run, "audited 99/99 patients" at 1,117 s, and the summary lines.
- `outputs/validation_summary.json` records 207 checks passed, 0 warnings, and notes which cache keys were read (no infarct masks).

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_distance_audit_r1b.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/distance_audit_summary.json` | The verdict and every aggregate |
| `outputs/side_agreement_by_method.csv` | Agreement of the saved affected side with the vessel-derived side |
| `outputs/distance_audit_per_patient.csv` | Each patient: files found, annotation size, grid and column reproduction, side |
| `outputs/pseudonym_key.csv` | Pseudonym to case ID |
| `outputs/validation_summary.json` | Every check and its result |
| `outputs/figures/fig_distance_audit.png` | Summary figure |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the run's share zip (archives are not admitted; it was not opened).

The notebook's code names private Drive folders by path. These are paths only; nothing from those folders is in this repository.

In Drive the per-patient tables carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-DA-01 to C-DA-02 in `CLAIMS.csv`.
