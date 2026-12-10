# A1 with per-patient normalisation of the perfusion maps only (A1_pnorm_v2), research-system run (13 to 16 Oct 2026)

**Question:** Does per-patient normalisation help A1 when it is applied to the four perfusion maps only (CBF, CBV, MTT, Tmax), leaving CT and CTA on their fixed windows?

**How:** the research system trained arm `A1_pnorm_v2`, the second version of the per-patient normalisation arm (`studies/2026-10-12_pnormct-arm/`). Everything else matches A1: six channels, nnU-Net 2.8.1 ResEncM, 3d_fullres, 250 epochs, seed 101, the frozen baseline plans and the 99 development patients in 5 folds (`start.json`, `scientific_config`). Its code module (SHA-256 `59363a58…`) is the one that passed the synthetic integration test in `studies/2026-10-13_private-integration/`.

**Ran:** the run notebook, once per attempt, on Colab A100 runtimes. The executed copy from fold-0 attempt `baa2c40a…` is in `notebook/`; its only saved output is the Drive mount.

**Status:** exploratory, development. Stopped after two of five folds: folds 0 and 1 finished, fold 2 failed, folds 3 and 4 never started. The paired comparison with A1 is in `studies/2026-10-16_sprint13b-interim/`.

## Result

Each completed fold, from its `metrics.json` (`metrics.dice.mean`, `metrics.fm_auroc.mean`, `n_heldout`) and `attempt-end.json` (`wall_seconds`):

| Fold | Attempt | Held-out patients | Mean Dice | Voxel AUROC | Wall time (h) |
| --- | --- | --- | --- | --- | --- |
| 0 | `baa2c40a…` | 20 | 0.207 | 0.857 | 3.8 |
| 1 | `e55c9c32…` | 20 | 0.200 | 0.864 | 6.6 |

Failed attempts (`attempt-end.json`):

| Attempt | Fold | Started | Wall time (s) | Error | Last epoch in its training.log |
| --- | --- | --- | --- | --- | --- |
| `eb154cba…` | 0 (first generation) | 13 Oct | 20907.4 | Heartbeat failed | 104 |
| `b693eca8…` | 2 | 14 Oct | 17618.5 | Heartbeat failed | 183 |
| `d1fca627…` | 0 (third generation) | 16 Oct | 613.3 | Heartbeat failed | no log |

- The first fold-0 attempt failed; a migration record (`outputs/A1_pnorm_v2/fold0/operational-migrations/baa2c40a…/intent.json`, 14 Oct) moved fold 0 to attempt `baa2c40a…` and records `scientific_choices_unchanged` true. That attempt completed.
- A third fold-0 attempt (`d1fca627…`) was started on 16 Oct, after fold 0 had already completed, and failed after about 10 minutes. Why it was started is not recorded in the included files.
- **Two watchdog records** (`outputs/watchdog-failure-f87c09ff….json`, 15 Oct, and `outputs/watchdog-failure-4b1a7b27….json`, 16 Oct) both read "Training child exited with code 1" with status `FAILED_NO_AUTOMATIC_RETRY`.

## Evidence that it ran

- **Attempt records:** folds 0 and 1 have `start.json`, `attempt-end.json` (status COMPLETE), `metrics.json`, `heldout-scores.json`, `run-summary.json` with its `.sha256`, `timing.json`, `checkpoint-provenance.json`, nnU-Net's `summary.json` and the training log.
- **Cross-check:** the interim analysis (`studies/2026-10-16_sprint13b-interim/`) verified these finished folds, re-scored them and printed that every re-scored Dice value reproduced its saved score; its per-fold arm means match `metrics.json`.

## Files

| File | What it is |
| --- | --- |
| `notebook/executed-notebook.ipynb` | The run notebook as executed for fold-0 attempt `baa2c40a…` (no account details were present; see MANIFEST.csv) |
| `outputs/A1_pnorm_v2/fold*/attempts/*/` | Start, end, metric, held-out score, summary, timing and provenance records per attempt; training logs |
| `outputs/A1_pnorm_v2/fold0/preparation-attempts/`, `operational-migrations/` | Data-preparation results of the three fold-0 generations and the migration record |
| `outputs/watchdog-failure-*.json` | The two watchdog failure records |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: model checkpoints, nnU-Net's native logs and progress plots, and the per-attempt executed copies of the same notebook (all listed in `INVENTORY.csv`).

In Drive the folder name carries `-PRIVATE`; the files here keep their own names. `heldout-scores.json` holds per-patient Dice under the dataset's own public case IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-PNV2-01 to C-PNV2-02 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 433 more files from this study's Drive folder (`isles-pilot/colab-arm-b9d64a3c09b799bc10b0eba7-PRIVATE/`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/A1_pnorm_v2` | 433 |

File types: .json 419, .py 8, .png 4, .ipynb 2.

1 notebook(s) had the signed-in Colab account name and user ID removed from cell metadata, as for the other notebook snapshots; code and outputs are unchanged.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
## In the public copy

These files differ from the private record: private Drive locators were taken out (see [docs/PUBLIC_COPY.md](../../docs/PUBLIC_COPY.md)). Code, numbers and printed results are unchanged, but a SHA-256 that the run recorded for one of these files (a printed code SHA-256, a COMPLETE.json list or a pin file) matches the original, not this copy. The original and public SHA-256 of each are in PUBLIC_CHANGES.csv at the top of the repository.

- `drive-record/A1_pnorm_v2/fold0/attempts/baa2c40a63e4425984ba3268f50e83bc/execution.py`: Drive IDs: 6
- `drive-record/A1_pnorm_v2/fold0/attempts/d1fca627242e4025af09ee293fb3226d/executed-notebook.ipynb`: Drive IDs: 6
- `drive-record/A1_pnorm_v2/fold0/attempts/d1fca627242e4025af09ee293fb3226d/execution.py`: Drive IDs: 6
- `drive-record/A1_pnorm_v2/fold0/attempts/eb154cba364b47c2b0726df7252714c0/executed-notebook.ipynb`: Drive IDs: 6
- `drive-record/A1_pnorm_v2/fold0/attempts/eb154cba364b47c2b0726df7252714c0/execution.py`: Drive IDs: 6
- `drive-record/A1_pnorm_v2/fold0/preparation-attempts/baa2c40a63e4425984ba3268f50e83bc/execution.py`: Drive IDs: 6
- `drive-record/A1_pnorm_v2/fold0/preparation-attempts/d1fca627242e4025af09ee293fb3226d/execution.py`: Drive IDs: 6
- `drive-record/A1_pnorm_v2/fold0/preparation-attempts/eb154cba364b47c2b0726df7252714c0/execution.py`: Drive IDs: 6
- `drive-record/A1_pnorm_v2/fold1/attempts/e55c9c3285a641de89b7e0c6f930bdfb/execution.py`: Drive IDs: 6
- `drive-record/A1_pnorm_v2/fold2/attempts/b693eca8545b4346aafbc9d33a93f850/execution.py`: Drive IDs: 6
- `notebook/executed-notebook.ipynb`: Drive IDs: 6
- `outputs/A1_pnorm_v2/fold0/attempts/d1fca627242e4025af09ee293fb3226d/attempt-end.json`: Drive IDs: 1
- `outputs/watchdog-failure-4b1a7b277ec04e85a1c422699cdd75bc.json`: Drive IDs: 2
