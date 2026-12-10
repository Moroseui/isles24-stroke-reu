# Source-image extraction: download, check and Drive mirror of the ISLES'24 training archive (14 Sep 2026)

**Question:** Can the full ISLES'24 training archive (source images, perfusion maps and labels) be downloaded, checked and kept as a validated copy in Drive, so later runs can read the source images instead of the cached 2 mm features?

**How:** the first stages of the sprint 6 notebook (revision r5): record the environment, fix the patient roster, download the archive from Zenodo, verify it by size and MD5, extract every member and mirror the validated files to the Drive folder `source-extract-v1`. The same run then went on to the quality-control stage, which failed.

**Ran:** `isles24_sprint6_source_images_r5_reviewed.ipynb` on a Colab A100 runtime, session 20260914T072034Z, from 07:20 to 08:32 UTC.

**Patients:** the roster fixed in this run: 69 development-training and 30 development-validation patients (the 99 development patients), 25 interim test patients (labels locked) and 24 final test patients (never referenced). The archive itself holds every case of the training release.

**Status:** data preparation, development only. The extraction and mirror completed; the run stopped at quality control and trained nothing. The next revisions (`studies/2026-09-14_source-images/`) read the mirror instead of downloading again.

## Result

From `outputs/console_20260914T072034Z.log`:
- **Roster:** 69 / 30 / 25 / 24.
- **Archive:** 1314 members, 12.96 GB; "archive verified (size + MD5)"; all 1314 members extracted in about 14 minutes.
- **Mirror:** "1314 file(s) written and validated", then the data stage was marked complete.
- **Brain masks:** the SynthStrip model files could not be fetched (HTTP 404), so the run fell back to a CT-intensity (HU) mask for every patient.
- **Quality control failed:** the geometry gate found 24 volumes that did not match their NCCT reference or were not finite; the examples printed are ADC volumes with non-finite values. Every later stage (trees, networks, comparison) was skipped.
- **Metric backend:** the official metric backend was unavailable (a missing `ruamel` module), so the run used its fixture-checked fallback, aligned with the pinned evaluator.

## Evidence that it ran

- **Saved cell outputs:** cell 11 (environment), cell 13 (download, extraction and mirror) and cell 15 (the quality-control failure with its traceback) carry printed output that matches the console log line for line. Cells 21 and 23 print the stage table with every later stage skipped.
- **Run records:** `outputs/console_20260914T072034Z.log`, `outputs/environment_20260914T072034Z.json` and `outputs/environment_commands_20260914T072034Z.log` were written by the same session (session ID in each name).
- **The mirror:** the Drive folder `source-extract-v1` was created during this session (08:25 UTC on 14 Sep), when the log reports the mirroring step.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_sprint6_source_images_r5_reviewed.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/console_20260914T072034Z.log` | The run's console log, from start to the quality-control failure |
| `outputs/environment_20260914T072034Z.json` | Hardware, package versions and configuration recorded at the start |
| `outputs/environment_commands_20260914T072034Z.log` | The environment set-up commands and their results |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the mirror itself (the `train/` and `LOCKED/` trees in `source-extract-v1`, which hold the dataset's NIfTI images and labels, and the `brainmask/` records added by later runs). Images are not admitted and stay in Drive; they are listed in `INVENTORY.csv`. The same Drive folder (`sprint6-source-images-PRIVATE`) also holds the records of the later revisions; those are in `studies/2026-09-14_source-images/`.

The case IDs are the dataset's own public IDs. Per-case tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-SRCX-01 to C-SRCX-02 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 124 more files from this study's Drive folder (`isles-pilot/source-extract-v1/`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/brainmask` | 124 |

File types: .json 124.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
