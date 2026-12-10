# Wind-down check: reproducing development results and scoring every E6 member subset (1 Nov 2026)

**Question:** Before the project wound down, could the saved development results still be reproduced exactly from the files in Drive? And on the development patients, how much does each extra network add to an ensemble drawn from E6's six members?

**How:** two parts, read-only, nothing trained.
- **Part A, evidence inventory:** lists every project file in Drive with size and date, fingerprints development files within a time budget, and records which are tied to their own run record. Test material is listed by size and date only; locked and reserve folders are skipped.
- **Part B, ensemble "Step 0":** re-scores the 99 development patients and requires every row to equal the historical development tables exactly; scores the baselines on all 99; scores all 63 subsets of the six E6 members on the 40 patients of folds 0 and 1; and re-checks two fold models (A1 fold 3 and A1b fold 1) against saved hashes. Two amounts are used: S_TD, the shared amount from the distance-repaired tree (primary), and S, from the original tree (comparison). Folds 0 and 1 were used when E6's members were chosen, so subset scores there are selection-informed.

**Ran:** `isles24_winddown_cpu_r3b.ipynb` on a Colab CPU runtime, about 4 hours (the printed timer ends at 14,269 s; most of it is Part A's fingerprinting), run folder `20261101-081806`.

**Status:** exploratory, development only; a reproduction and housekeeping run. The notebook says it decides nothing and replaces no frozen result.

## Result

- **Historical tables reproduced** (`outputs/winddown_receipt.json`, `part_b.gates`): all 15 fold tables were reproduced, and the amount rule gave the same S for all 99 patients.
- **Baselines on all 99 development patients, mean Dice at S_TD** (`outputs/step0_baselines.csv`, fold "all"): A1 0.240, mean(tree, A1) 0.248, mean(tree_TD, A1) 0.255, tree 0.206, tree_TD 0.220.
- **Each extra member adds a little** (`outputs/step0_growth_by_size.csv`, S_TD, folds 0 and 1): the mean over subsets of one network was 0.248 and rose to 0.260 (two), 0.265 (three), 0.270 (four), 0.274 (five) and 0.277 (all six).
- **A1 + A1b is an average pair** (`outputs/step0_pairs.csv`, S_TD): averaging A1 with a second training run of itself gave 0.262, ranking 7th of the 15 pairs. Their predicted masks agreed with mean mask Dice 0.576 (`outputs/step0_member_agreement.csv`), slightly above the most similar pair of different members.
- **Two fold models re-checked** (`outputs/step0_fold_provenance_summary.json`): for A1 fold 3 and A1b fold 1, 6 validation files matched their historical hashes, none mismatched, and 55 had no historical hash to compare.
- **Inventory** (`outputs/summary.md`, Part A): 21,963 files (885.86 GB) listed; 2,564 fingerprinted; 27 tied to their own run record; 2 folders skipped.

## Evidence that it ran

- **Cell 7 (run):** its saved printed output shows the code SHA-256 (`1ccc1f76…`), the Part A counts, the fold-model inventory, progress through the 99 patients for each stage, the A1 + A1b ranking line, and the end line: 2,080 checks passed, 0 failed, 0 warnings. The saved copy of this cell has no execution count or timing metadata, but its printed output is present.
- **Receipt:** `outputs/winddown_receipt.json` names the notebook (`winddown-cpu-r3b`), the run stamp and the same code SHA-256, and records 2,054 passed checks and 0 failed. The printed end line counts 26 more; the difference is unexplained here (the companion predictability runs count their receipt before the bundle's final checks). The printed total and the receipt's total are recorded as two separate observations; neither is read as confirming that every check ran. The reported numbers come from the output files, not from these counts.
- Cell 3 connects Drive; cell 5 only writes the code file.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_winddown_cpu_r3b.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/summary.md`, `outputs/winddown_receipt.json` | The run's summary, and its checks, code SHA-256 and results |
| `outputs/step0_baselines.csv`, `step0_per_fold.csv` | Baselines per fold and over all 99 patients at both amounts |
| `outputs/step0_subsets.csv`, `step0_pairs.csv`, `step0_growth_by_size.csv` | All 63 member subsets on folds 0 and 1, the 15 pairs ranked, and the mean by subset size |
| `outputs/step0_member_agreement.csv` | How much the members' predicted masks agree, pair by pair |
| `outputs/step0_fold_provenance_summary.json`, `step0_fold_provenance.json` | The hash checks of A1 fold 3 and A1b fold 1, summary and full record |
| `outputs/step0_training_inputs.json` | Whether the inputs needed to train again are present |
| `outputs/step0_dev_per_patient.csv` | Each fold model and development patient at threshold 0.5 and at its own amount: voxels, Dice, volumes |
| `outputs/step0_baselines_per_patient.csv`, `step0_subsets_per_patient.csv`, `step0_member_agreement_per_patient.csv` | The per-patient rows behind the baseline, subset and agreement tables |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the run's zip bundle (archives are not admitted; it was not opened) and Part A's four inventory listings of Drive (by folder, skipped folders, non-patient files and the full listing, 13.8 KB to 4.7 MB). They are housekeeping records of the project's Drive rather than study results, and they name private project folders; they stay in Drive and are listed in `INVENTORY.csv`.

The notebook's code names private Drive folders by path when it lists or skips them. These are paths only; nothing from those folders is in this repository.

In Drive the per-patient tables carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-WIND-01 to C-WIND-03 in `CLAIMS.csv`.
