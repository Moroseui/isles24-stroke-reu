# Cached 3-D U-Net under the rotated protocol, with and without clinical information (22 Sep 2026)

**Question:** Under the same folds and seeds as the tree study (`studies/2026-09-22_seeds-features/`), how well does a small 3-D U-Net on the cached features place the infarct, and does adding clinical information to the network help?

**How:** the same 99 development patients, the same 2 shuffles × 5 folds, inner partitions and training seeds as the tree study, derived by the same rules and saved to `partitions.json`; nothing from the tree study is read. The network is a two-level 3-D U-Net (width 16, 348,529 parameters) on the 20 cached 2 mm features plus a support-mask channel. Per arm, fold and seed, an inner run chooses the number of epochs and the smoothing width, then a fresh model trains on the whole training fold and predicts the held-out fold. Clinical information enters in two ways:
- **Broadcast:** each standardised clinical value (with a missing indicator) as a constant input channel.
- **FiLM:** a small generator turns the clinical values into a per-channel scale and shift after each convolutional block.

Arms: `U_base` (no clinical; both training seeds), `U_bc_baseclin` (broadcast age, sex, admission NIHSS), `U_film_baseclin` (FiLM, same fields), `U_bc_postint` (broadcast reperfusion grade and its recorded indicator); the clinical arms use training seed 1 only. Each arm is scored raw and smoothed, marking its own score-sum amount.

**Ran:** `isles24_sprint9_unet_clinical.ipynb` on a Colab A100 runtime. First a smoke run (`run-4a3a5ceee7-SMOKE`: one fold, seed 1, every arm, short training) to measure time and memory; then the full run `run-0a60362503`, 383 minutes.

**Patients:** the 99 development patients, scored 4 times each for `U_base` and twice for each clinical arm. The interim-test and final test patients were never read.

**Status:** exploratory, development only. The smoke run is a timing check; its numbers are not results.

## Result

Mean Dice over 99 patients, full run (`outputs/run-0a60362503/meeting-export/summary_by_recipe.csv`):

| Arm | Raw | Smoothed (95% CI) |
| --- | --- | --- |
| U_base | 0.196 | 0.204 (0.166 to 0.246) |
| U_bc_baseclin | 0.195 | 0.204 (0.162 to 0.245) |
| U_film_baseclin | 0.193 | 0.197 (0.159 to 0.240) |
| U_bc_postint | 0.211 | 0.220 (0.179 to 0.265) |

Paired differences (`outputs/run-0a60362503/meeting-export/paired_contrasts.csv`):
- **Smoothing helped a little:** U_base smoothed − raw +0.008 (95% +0.005 to +0.010); 71 patients better, 24 worse, 4 tied.
- **Clinical information did not clearly help:** against U_base (smoothed, matched on fold and seed), broadcast baseline −0.004 (−0.020 to +0.010), FiLM baseline −0.011 (−0.028 to +0.005), broadcast post-intervention +0.012 (−0.003 to +0.027).
- **FiLM was no better than broadcast** for the same baseline fields: −0.007 (−0.020 to +0.006).
- The networks over-marked: U_base's median signed volume error was +22.2 ml.

The same-fold comparison with the trees is in `studies/2026-09-23_trees-vs-unet/`.

## Evidence that it ran

- **Saved cell outputs (full run):** cell 4 the cache load and torch preflight; cell 8 the run fingerprint `0a60362503` and the four arms; cell 12 one line per epoch and per trained model, ending "all planned arm/fold/seed combinations complete" at 383 minutes; cell 14 the summary tables; cell 16 the saved figure.
- **Completion:** `outputs/run-0a60362503/meeting-export/completion.csv` lists 50 planned arm/shuffle/fold/seed combinations, all complete; the smoke run's lists 4, all complete.
- **Training curves:** `outputs/run-0a60362503/ckpt/curves_*.json` hold the inner-run curves for each of the 50 combinations (4 for the smoke run).
- **Records:** each run's `run_manifest.json` (`"smoke": false` for the full run, `true` for the smoke run), `partitions.json`, execution record and console log.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_sprint9_unet_clinical.ipynb` | The notebook as it ran for the full run (account details removed; see MANIFEST.csv) |
| `outputs/run-0a60362503/meeting-export/summary_by_recipe.csv` | Per arm and scoring: Dice, precision, recall, volume errors, lesion-wise F1, surface distance and AUROC, with intervals |
| `outputs/run-0a60362503/meeting-export/paired_contrasts.csv` | Paired differences: smoothing, each clinical arm against U_base, FiLM against broadcast |
| `outputs/run-0a60362503/meeting-export/completion.csv` | Every planned combination and its status |
| `outputs/run-0a60362503/meeting-export/volume_pred_vs_true.csv` | Predicted against true infarct volume |
| `outputs/run-0a60362503/meeting-export/figures/example_maps_unet_arms.png` | Example held-out maps (patients aliased) |
| `outputs/run-0a60362503/all_percase.csv` | Every held-out prediction with its scores |
| `outputs/run-0a60362503/ckpt/curves_*.json` | Inner-run training curves, one per arm, fold and seed |
| `outputs/run-0a60362503/run_manifest.json`, `partitions.json`, `execution_*.json`, `console.log` | The run's configuration, partitions, session record and console log |
| `outputs/run-0a60362503/example_case_aliases.json` | The key from figure aliases to case IDs |
| `outputs/run-4a3a5ceee7-SMOKE/` | The same files for the smoke run |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the per-fold tables (`folds/*.csv`, 50 for the full run and 4 for the smoke run), whose rows are all in each run's `all_percase.csv`; the saved held-out masks (`masks/`) and network scores (`uscores/`), which are `.npz` arrays and stay in Drive. All are listed in `INVENTORY.csv`. The notebook's saved outputs are from the full run; no saved notebook output belongs to the smoke run.

In Drive the per-patient files carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-case tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-UNET-01 to C-UNET-04 in `CLAIMS.csv`.
