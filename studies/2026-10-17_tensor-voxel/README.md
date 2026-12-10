# A low-rank weight tensor for ranking infarct voxels (17 Oct 2026)

**Question:** Each voxel's 10 mm neighbourhood (5×5×5 voxels × 7 channels) and its mirrored neighbourhood give 1,750 input values. Does a low-rank weight tensor over them (T1: a sum of 8 rank-one components, 193 parameters) rank infarct voxels better than an unconstrained one (B1: 1,751 parameters), with the same inputs, voxels, loss and penalty?

**How:** voxel models fitted inside each of the five development folds on 2,000 sampled voxels per patient. Also fitted: B0 (centre voxel only, 15 parameters) and T2 (T1 gated by patient context: log NIHSS, age, log Tmax > 6 volume and HIR; 233 parameters). Each model's scores were smoothed and ranked inside the tissue region and scored at the tree's amount. Primary comparison (pre-stated): T1 minus B1. PROMISING only if the mean gain is at least +0.01, the lower bound is above -0.005, and no size group of 10 or more patients loses more than 0.01. A practical row asked whether fusing T1 with the current average helps. Data efficiency was tested at 25% and 50% of each training fold.

**Ran:** `isles24_tensor_voxel_r4.ipynb` on a Colab GPU runtime (the saved output reports torch on cuda). The run's own timer ended at 1,294 s; run folder `20261017-174243`. An earlier revision, r3, started a run at 17:18 UTC the same day, stopped at a failed check and left an empty run folder (see below).

**Status:** exploratory, development. Finished; the pre-stated reading was NOT PROMISING, and the practical reading NOT USEFUL.

## Result

Dice at the tree's amount, 99 development patients (`outputs/export_aggregates_only/tensor_summary.csv`):

| Model | Mean Dice (95% CI) | Mean AUC |
| --- | --- | --- |
| Tree (saved, Sprint 8) | 0.208 (0.170 to 0.248) | 0.866 |
| nnU-Net (saved) | 0.237 (0.193 to 0.281) | 0.884 |
| B0, centre voxel | 0.194 (0.160 to 0.231) | 0.856 |
| B1, unconstrained | 0.194 (0.160 to 0.230) | 0.839 |
| T1, low rank | 0.197 (0.163 to 0.232) | 0.842 |
| T2, context-gated | 0.185 (0.150 to 0.222) | 0.817 |

- **The low-rank constraint helped a little.** T1 minus B1: +0.003 (+0.001 to +0.005), 45 better / 35 worse / 19 tied (`tensor_paired.csv`). The gain was below the +0.01 bar, so `tensor_decision.json` records "NOT PROMISING".
- **Context gating hurt:** T2 minus T1 -0.012 (-0.024 to +0.000).
- **The neighbourhood added nothing over the centre voxel:** B1 minus B0 -0.000 (-0.007 to +0.006).
- **Fusing T1 with the current average:** +0.005 (-0.007 to +0.017), "NOT USEFUL" (`tensor_decision.json`).
- **With less data the low-rank gain grew:** at 25% of training patients T1 minus B1 was +0.009 (+0.004 to +0.014), against +0.003 at 100% (`tensor_data_efficiency.csv`).
- All 40 fits listed in `tensor_fits.csv` (five folds; B0, B1, T1 and T2 on all training patients, and B1 and T1 at 25% and 50%) are marked converged.

## Evidence that it ran

- **Saved cell outputs:** cell 5 prints the startup check (402 saved files for 99 patients) and the training-voxel summary (198,000 voxels, 74,614 infarct). Cell 7 prints "fitting done ... {'converged: plateau': 40}". Cell 9 prints the scoring tables. Cell 11 ends with "done (tensor-voxel-r4). READING: NOT PROMISING; PRACTICAL: NOT USEFUL" and names the run folder `20261017-174243`.
- **Records:** `tensor_validation_summary.json` and `tensor_provenance.json` carry notebook version `tensor-voxel-r4`, matching the notebook's code; 34 check groups, 4,343 checks passed, 0 failed.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_tensor_voxel_r4.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/export_aggregates_only/tensor_summary.csv` | Dice and AUC for each model and variant |
| `outputs/export_aggregates_only/tensor_paired.csv`, `tensor_paired_by_group.csv` | Paired differences with intervals, overall and by true size group |
| `outputs/export_aggregates_only/tensor_decision.json` | The pre-stated criteria, readings, convergence and parameter counts |
| `outputs/export_aggregates_only/tensor_data_efficiency.csv` | Low-rank gain at 25% and 50% of training patients |
| `outputs/export_aggregates_only/tensor_calibration.csv` | Brier score, log loss and volume agreement per model |
| `outputs/export_aggregates_only/tensor_fits.csv` | Every fit: fold, fraction, convergence, objective |
| `outputs/export_aggregates_only/tensor_provenance.json`, `tensor_validation_summary.json`, `tensor_warnings.txt` | Run settings, every check, and the warnings log (none) |
| `outputs/export_aggregates_only/tensor_fig1_primary_by_group.png`, `tensor_fig2_data_efficiency.png` | T1 minus B1 by size group; data efficiency |
| `outputs/tensor_per_patient.csv` | Per patient, model and variant: Dice at both amounts, AUC |
| `outputs/tensor_calibration.csv` | Per patient and model: Brier, log loss, summed probability, true volume |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out:
- `isles24_tensor_voxel_r3.ipynb` (superseded, listed in `INVENTORY.csv`). Its saved output shows it fitted all 40 models and then stopped at a failed check ("conv3d scores equal the training-time patch dot product"). Its run folder `20261017-171844` holds only an empty export folder.
- the run's zip bundle `tensor_share.zip` (archives are not admitted), and the run folder's `warnings_PRIVATE.txt`, which has the same bytes as the export warnings file.

The notebook's code names private Drive folders by path, including the folder of clinical tables it reads for T2's context. These are paths only; nothing from those folders is in this repository.

In Drive the per-patient tables carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-TEN-01 to C-TEN-02 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 1 more files from this study's Drive folder (`Colab Notebooks`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/colab-notebooks` | 1 |

File types: .ipynb 1.

1 notebook(s) had the signed-in Colab account name and user ID removed from cell metadata, as for the other notebook snapshots; code and outputs are unchanged.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
