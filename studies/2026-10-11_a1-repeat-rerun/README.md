# A1 repeat, full 250-epoch attempts by the research system (11 to 12 Oct 2026)

**Question:** Can the A1 recipe (CT, perfusion maps and CTA, nnU-Net ResEncM) be trained again, unchanged, on Colab while reading its frozen inputs from their existing Drive folders?

**How:** the research system prepared a run package on 11 Oct 2026 (`outputs/package/`): a specification, an output schema, the frozen partitions, an input inventory and mapping, the reserved patients to exclude, an execution plan, and an approval record. It checked the inputs in place (`outputs/results-in-place/`) and then started full 250-epoch training attempts of `A1_repeat` on folds 0 and 1 (`outputs/results-full250/`).

**Ran:** the package notebook, once per attempt, on a Colab A100 runtime (CUDA 13.0, torch 2.11.0+cu130, nnU-Net 2.8.1; from `start.json`). The executed copy from fold-0 attempt `9ca102d5…` is in `notebook/`. All executed copies were saved without printed outputs.

**Status:** failed. No attempt finished training and no score was produced.

## Result

- **Input check passed:** `outputs/results-in-place/input-check-cfc01ed3daa2468f8284aeee52d947ee.json` has `status` VERIFIED and `membership_checked` true for arm `A1_repeat`.
- **Package approved for preparation only:** `outputs/package/preparation-acceptance.json` has `scientific_preparation` APPROVE and `training_admission` false; `outputs/package/review4.json` has verdict APPROVE with no findings.
- **All three training attempts failed** with the same error, `KeyError: 'continue_training'`, raised in the pipeline code (each `attempt-end.json`, fields `status`, `error`, `wall_seconds`):

| Attempt | Fold | Wall time (s) | Status |
| --- | --- | --- | --- |
| `9ca102d5…` | 0 | 5915.9 | FAILED |
| `7b56d4ac…` | 1 | 5954.7 | FAILED |
| `0dbb0f9c…` | 0 | 125.4 | FAILED |

- The first two attempts wrote `preprocessing.json` before failing; the third failed after about two minutes. Why the third attempt was started, and whether the error was fixed later, is not recorded in this folder.

## Evidence that it ran

- **Attempt records:** each attempt has a `start.json` (environment and input bindings), `input-verification.json` and an `attempt-end.json` with the traceback and wall time, all written on 12 Oct 2026.
- **Notebook:** the executed copies carry no printed output, so the attempt records are the only evidence of what happened.

## Files

| File | What it is |
| --- | --- |
| `notebook/executed-notebook.ipynb` | The package notebook as executed for attempt `9ca102d5…` (account details removed; see MANIFEST.csv) |
| `outputs/package/SPEC.md`, `OUTPUT_SCHEMA.md` | The run specification and the schema of the records it writes |
| `outputs/package/*.json` | Frozen partitions, input inventory and mapping, reserved-patient exclusions, execution plan, smoke and input-check contracts, earlier preprocessing reference, reservation, review and approval records |
| `outputs/results-in-place/input-check-….json` | The in-place input check |
| `outputs/results-full250/A1_repeat/fold*/attempts/*/` | Start, input-verification, preprocessing, step and end records of the three attempts; the fold-0 attempt also has its prepared `dataset.json`, `splits_final.json` and nnU-Net plans |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out here: `package/accepted-input-reference.json` (an input-lock record that lists bare Drive file IDs; kept in Drive), the unexecuted package copy of the notebook and `execution.py` (code), and the two other executed notebook copies (same notebook, no outputs). All are listed in `INVENTORY.csv`. `package/cohort.json` was added on 10 Dec 2026 as `drive-record/package/cohort.json`, with the home-folder start of its three local paths removed (see `MANIFEST.csv`).

The specification and records name private Drive folders by path. These are paths only; nothing from those folders is in this repository.

Case IDs in the partition, exclusion and split files are the dataset's own public IDs. They are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-A1R-01 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 206 more files from this study's Drive folder (`isles-pilot/colab-1ad5fafc220b3d65f576ce08/`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/package` | 4 |
| `drive-record/results-full250` | 202 |

File types: .json 200, .py 4, .ipynb 2.

1 notebook(s) had the signed-in Colab account name and user ID removed from cell metadata, as for the other notebook snapshots; code and outputs are unchanged.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
## In the public copy

These files differ from the private record: private Drive locators were taken out (see [docs/PUBLIC_COPY.md](../../docs/PUBLIC_COPY.md)). Code, numbers and printed results are unchanged, but a SHA-256 that the run recorded for one of these files (a printed code SHA-256, a COMPLETE.json list or a pin file) matches the original, not this copy. The original and public SHA-256 of each are in PUBLIC_CHANGES.csv at the top of the repository.

- `drive-record/package/accepted-input-reference.json`: Drive IDs: 5
