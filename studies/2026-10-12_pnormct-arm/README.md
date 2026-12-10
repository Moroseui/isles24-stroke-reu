# A1 with per-patient normalisation of all inputs (A1_pnormct), research-system run (12 to 16 Oct 2026)

**Question:** Does rescaling each patient's input maps to that patient's own brain statistics (per-patient normalisation, CT included) help the A1 nnU-Net find the infarct?

**How:** the research system trained arm `A1_pnormct`: the A1 recipe (six channels: CT, CBF, CBV, MTT, Tmax and CTA; nnU-Net 2.8.1 ResEncM, 3d_fullres, 250 epochs, seed 101) with nnU-Net's own normalisation switched off and a per-patient z-score applied instead (clip at 5, minimum reference of 20,000 voxels; settings in `start.json`, `scientific_config`). It used the frozen baseline plans (`studies/2026-10-11_frozen99-inputs/`) and the 99 development patients in 5 folds. Each fold was scored on its 20 held-out development patients.

**Ran:** the run notebook, once per attempt, on Colab A100 runtimes (CUDA 13.0, torch 2.11.0+cu130). The executed copy from fold-0 attempt `1e16b5ae…` is in `notebook/`; its only saved output is the Drive mount.

**Status:** exploratory, development. Stopped after three of five folds: folds 0 to 2 finished, fold 3 failed, fold 4 never started. The paired comparison with A1 is in `studies/2026-10-16_sprint13b-interim/`.

## Result

Each completed fold, from its `metrics.json` (`metrics.dice.mean`, `metrics.fm_auroc.mean`, `n_heldout`) and `attempt-end.json` (`wall_seconds`):

| Fold | Attempt | Held-out patients | Mean Dice | Voxel AUROC | Wall time (h) |
| --- | --- | --- | --- | --- | --- |
| 0 | `1e16b5ae…` | 20 | 0.200 | 0.852 | 4.1 |
| 1 | `3144fde6…` | 20 | 0.193 | 0.856 | 6.5 |
| 2 | `c556ec6c…` | 20 | 0.251 | 0.897 | 6.6 |

- **Fold 3 failed** after 5809.9 s: `outputs/A1_pnormct/fold3/attempts/2ebfd614…/attempt-end.json` ends with a read timeout from the Google API (`requests.exceptions.ReadTimeout`).
- **Two watchdog records** (`outputs/watchdog-failure-a04ff649….json`, 14 Oct, and `outputs/watchdog-failure-33f5c916….json`, 16 Oct) both read "Training child exited with code 1" with status `FAILED_NO_AUTOMATIC_RETRY`. The later record's log tail shows a 403 Forbidden reply from the Drive API.
- **The first fold-0 attempt was replaced.** Attempt `cedf9206…` started on 12 Oct; its `training.log` stops at the start of epoch 87 on 13 Oct, with no end record. An operational migration record (`outputs/A1_pnormct/fold0/operational-migrations/1e16b5ae…/intent.json`, 13 Oct) moved fold 0 to a second-generation attempt and records `scientific_choices_unchanged` true. Whether the new attempt resumed from the old checkpoint is not stated in the included files.
- The `metrics.json` files label every result exploratory and note that resampling patients does not estimate training variance.

## Evidence that it ran

- **Attempt records:** each completed fold has `start.json`, `attempt-end.json` (status COMPLETE), `metrics.json`, `heldout-scores.json`, `run-summary.json` with its `.sha256`, `timing.json` and `checkpoint-provenance.json`.
- **Training log:** fold 0's `work/training.log` ends with nnU-Net's own validation line, "Mean Validation Dice: 0.19890670187882528", on 14 Oct 2026. That number is nnU-Net's internal score; the table above uses the pipeline's re-scoring in `metrics.json`.
- **Cross-check:** the interim analysis (`studies/2026-10-16_sprint13b-interim/`) verified these finished folds, re-scored them and printed that every re-scored Dice value reproduced its saved score; its per-fold arm means match `metrics.json`.

## Files

| File | What it is |
| --- | --- |
| `notebook/executed-notebook.ipynb` | The run notebook as executed for fold-0 attempt `1e16b5ae…` (no account details were present; see MANIFEST.csv) |
| `outputs/A1_pnormct/fold*/attempts/*/` | Start, end, metric, held-out score, summary, timing and provenance records per attempt; training logs |
| `outputs/A1_pnormct/fold*/attempts/*/work/native-results/fold_*/` | nnU-Net's own validation summary per completed fold; for fold 0 also its log, debug record and progress plot |
| `outputs/A1_pnormct/fold0/preparation-attempts/`, `operational-migrations/` | Data-preparation results and the fold-0 migration record |
| `outputs/watchdog-failure-*.json` | The two watchdog failure records |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: model checkpoints, the per-attempt executed copies of the same notebook, and nnU-Net's native logs and plots for folds 1 and 2 (all listed in `INVENTORY.csv`).

In Drive the folder name carries `-PRIVATE`; the files here keep their own names. `heldout-scores.json` holds per-patient Dice under the dataset's own public case IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-PNCT-01 to C-PNCT-02 in `CLAIMS.csv`.
## In the public copy

These files differ from the private record: private Drive locators were taken out (see [docs/PUBLIC_COPY.md](../../docs/PUBLIC_COPY.md)). Code, numbers and printed results are unchanged, but a SHA-256 that the run recorded for one of these files (a printed code SHA-256, a COMPLETE.json list or a pin file) matches the original, not this copy. The original and public SHA-256 of each are in PUBLIC_CHANGES.csv at the top of the repository.

- `notebook/executed-notebook.ipynb`: Drive IDs: 6
- `outputs/watchdog-failure-33f5c9162629426999c287f5536865cf.json`: Drive IDs: 2
