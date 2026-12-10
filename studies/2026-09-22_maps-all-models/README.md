# Held-out segmentation maps of every tree and U-Net model, and how they handle small lesions (22 Sep 2026)

**Question:** What do the held-out predictions of every trained model (the tree recipes and the U-Nets) look like on the same patients, and where do the models mark tissue when the true infarct is small (under 5 ml)?

**How:** standalone cells pasted into Colab notebooks. They read the saved held-out masks of the tree run (`run-875c56c278`, `studies/2026-09-22_seeds-features/`) and the U-Net run (`run-0a60362503`, `studies/2026-09-22_unet-clinical/`) for shuffle 101 and training seed 1, check each mask's fingerprint, fold and recipe, and train nothing. Patients for the figures were chosen by rule (lesion-volume quantiles), not by eye, and appear under aliases.
- **Maps of every model** (`Untitled10.ipynb`, cell 0): key models, all tree models and all U-Nets on the chosen patients, plus each model's Dice on every patient.
- **Small lesions** (`Untitled11.ipynb`, cell 0): every patient with an infarct under 5 ml; a zoom on the lesion, a whole-brain "shadow" of where each model marked tissue, and a summary table.
- **Deck maps, second version** (`Untitled11.ipynb`, cell 1): the maps re-drawn to a fixed specification (Tmax background with colour bar, search-mask tint and boundary, reference outline, scale bar, raw and smoothed panels for the clinical U-Nets).

**Ran:** `Untitled10.ipynb` on 22 Sep 2026 (files written at 22:24 to 22:25 UTC); `Untitled11.ipynb` cell 0 at 22:35 UTC on 22 Sep and cell 1 at 12:55 UTC on 23 Sep. Cells 2 and 3 of `Untitled11.ipynb` belong to other work: cell 2 is the interval add-on of `studies/2026-09-23_trees-vs-unet/`, and cell 3 is a read-only check that wrote nothing.

**Patients:** the 99 development patients' held-out predictions from one shuffle and seed (each patient once per model); 28 of them had an infarct under 5 ml. The interim-test and final test patients were not read.

**Status:** descriptive, development only.

## Result

- **Every model, every patient:** `outputs/per_case_dice_all_models.csv` holds Dice, true volume and predicted volume for 15 models (10 tree recipes and 5 U-Net variants) on all 99 patients (1,485 rows).
- **Small lesions** (`outputs/small_lesions_summary.csv`, 28 patients, median true volume 2.0 ml): every model scored poorly. Mean Dice ranged from 0.020 (U-Net with post-intervention information) to 0.035 (tree with post-intervention information, and U-Net with FiLM baseline information). The models marked far more tissue than the lesion: median marked volume from 13.5 ml to 29.7 ml. The tree reference D touched the lesion in 22 of 28 patients, the plain U-Net in 17 of 28.
- The figures show the maps; `outputs/shown_patients_dice.csv` gives each model's Dice on the 9 patients shown.

## Evidence that it ran

- **`Untitled10.ipynb`, cell 0:** its saved output lists the masks found (99 per model), the three figures saved to Drive and the Dice table for the shown patients, which matches `shown_patients_dice.csv`.
- **`Untitled11.ipynb`, cell 0:** "28 patients with a lesion under 5 ml (median 2.0 ml)", progress to 28 of 28, the summary table (matches `small_lesions_summary.csv`) and the two saved figures.
- **`Untitled11.ipynb`, cell 1:** "missing or invalid saved masks: none" and "done: 23 figures"; the 23 PNGs are in `outputs/deck-v2/`.
- The D, B and C means in `per_case_dice_all_models.csv` agree with the tree study's shuffle 101, seed 1 means in its `dice_by_shuffle_and_seed.csv`.

## Files

| File | What it is |
| --- | --- |
| `notebook/Untitled10.ipynb` | The maps-of-every-model cell as it ran (account details removed; see MANIFEST.csv) |
| `notebook/Untitled11.ipynb` | The small-lesion and deck-map cells (cells 0 and 1) as they ran, with cells 2 and 3 described above |
| `outputs/per_case_dice_all_models.csv` | Every model's Dice and volumes on each of the 99 patients |
| `outputs/shown_patients_dice.csv` | Each model's Dice on the 9 aliased patients in the figures |
| `outputs/maps_key_models.png`, `maps_all_tree_models.png`, `maps_all_unet_models.png` | Held-out maps: key models, all trees, all U-Nets |
| `outputs/aliases.json` | The key from figure aliases to case IDs |
| `outputs/small_lesions_summary.csv` | Per model, on the 28 small-lesion patients: lesion touched, median true and marked volume, mean Dice and recall |
| `outputs/small_lesions_zoom.png`, `small_lesions_shadow.png` | Zoom on each small lesion, and where each model marked tissue across the brain |
| `outputs/small_aliases.json` | The alias key for the small-lesion figures |
| `outputs/deck-v2/*.png` | The 23 re-drawn deck maps: one per recipe (`map_B` to `map_K`, `map_U*`), tree and U-Net grids, and the `map_family`, `map_read` and `map_small` panels |
| `outputs/deck-v2/aspects_v2.json`, `outputs/deck-v2/aliases.json` | Figure sizes and the alias key for the deck maps |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the `sprint11/` sub-folder of the same Drive folder, which holds the expanded-clinical maps; they belong to `studies/2026-09-23_expanded-clinical/`. `Untitled12.ipynb` (an earlier version of the deck-map cell) is listed in `INVENTORY.csv` as superseded, and `Untitled9.ipynb` as unrelated. The zip archives the cells offered for download were local to the Colab session and are not admitted.

In Drive the folder name, the per-patient table and the alias keys carry `_PRIVATE`; the names here drop it. The case IDs are the dataset's own public IDs. Per-case tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-MAPS-01 to C-MAPS-03 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 1 more files from this study's Drive folder (`Colab Notebooks`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/colab-notebooks` | 1 |

File types: .ipynb 1.

1 notebook(s) had the signed-in Colab account name and user ID removed from cell metadata, as for the other notebook snapshots; code and outputs are unchanged.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
