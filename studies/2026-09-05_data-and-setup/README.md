# Getting and checking the ISLES'24 training data, and setting up the runtime (5 to 9 Sep 2026)

**Question:** Was the ISLES'24 training release downloaded intact, kept as a verified copy in Drive, readable, and was a working Python runtime in place before any model was fitted?

**How:** four setup runs, each writing its own run records to its own Drive folder:
- **5 Sep, download:** the training archive `train.7z` was downloaded from Zenodo record 16813698 and checked against its published size and MD5.
- **6 Sep, archive copy:** the downloaded archive was copied to the project's Drive folder and the copy was checked again.
- **7 Sep, preflight:** the archive was opened, the list of eligible patients was checked, and the image header of one admission scan was read. No outcome labels were opened and no prediction was made.
- **9 Sep, runtime setup:** the project code was fetched at a pinned commit, pinned packages were installed, and the installed environment was listed.

**Ran:** no notebook. These runs were driven by the project's research-system scripts (see `research-system/` in this repository), in Colab runtimes. The two scripts that did the download and the copy check are included as run records (`download.py`, `verify.py`).

**Status:** setup only. No model was fitted and nothing was scored.

## Result

- **Download:** `outputs/input-acquisition/identity.json` records 99,014,629,647 bytes with MD5 `36ae28b9a17f7340b8bbef62b595cb57`, the values pinned in `download.py`. `status.json` reads `VALIDATED`. The download took about 12,302 seconds.
- **Archive copy:** `outputs/archive-preservation/receipt.json` reads `VERIFIED` and `FRESH_DRIVE_COPY_VERIFIED`. Both the runtime copy and the new Drive copy match the expected size and MD5. An older copy found elsewhere in Drive had a different size (99,022,114,670 bytes) and was not used.
- **Preflight:** `outputs/preflight/attempt/receipt.json` reads `INPUT_INTEGRITY_AND_HEADERS_VERIFIED`, with 99 eligible patients verified, `labels_opened: false` and `prediction_executed: false`. One admission member was checked: `admission_headers.private.json` gives the Tmax map of sub-stroke0002 as 512 × 605 × 75 voxels, float32. `extraction.console.log` shows 15 files (568,737,936 bytes) extracted for this check, and 7-Zip reported "Everything is Ok". The check took about 1,445 seconds.
- **Runtime setup:** the three operation results (acquisition, dependencies, seven-zip) all record return code 0 and status `COMPLETE`. `environment.child.json` records Python 3.13.15, 7-Zip 16.02 and an inventory of 659 installed-package entries. `dependencies.console.log` shows one pip warning: the pinned numpy 2.3.3 is newer than the installed numba package supports.

## Evidence that it ran

- Each step's own run record was written by the run itself: `identity.json` and `status.json` (download), `receipt.json` (archive copy), `attempt/receipt.json` and `preflight.console.log` (preflight), and the `*.operation-result.json` files (runtime setup).
- `setup.console.log` shows the project code fetched at commits d6a1184 and 687f826 and the pinned packages being installed.
- **One record is out of date, not a failure:** `outputs/preflight/process.json` reads `DISPATCHED_NOT_COMPLETED`. It was written at launch (21:13 UTC on 7 Sep). The preflight receipt written when the check finished (21:37 UTC) reads `INPUT_INTEGRITY_AND_HEADERS_VERIFIED`.

## Files

| File | What it is |
| --- | --- |
| `outputs/input-acquisition/download.py` | The download script, with the pinned URL, size and MD5 |
| `outputs/input-acquisition/identity.json`, `status.json` | Size, MD5 and time of the download; final status |
| `outputs/archive-preservation/verify.py` | The script that copied and re-checked the archive |
| `outputs/archive-preservation/receipt.json` | The copy check: expected and found size and MD5 for each copy |
| `outputs/preflight/` | Preflight records: launch and process status, setup and preflight console logs, binding of the run to its code and archive, extraction log, receipt and the one header that was read |
| `outputs/runtime-setup/` | Runtime setup records: intents and results of each operation, console logs, and the environment listing |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the archive itself (`train.7z`, 99 GB; archives are not admitted), the one extracted image volume read for the header check (`.nii.gz`; image volumes are not admitted), and five console logs that are empty (0 bytes). All are listed in `INVENTORY.csv`.

The run records name Drive and runtime paths, and the console logs name the project's code repository. The scans themselves are not in this repository. The one per-patient record here (the image header of sub-stroke0002) is derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-SETUP-01 to C-SETUP-03 in `CLAIMS.csv`.
