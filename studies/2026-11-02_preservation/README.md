# Preservation fingerprints of the project's Drive files (2 Nov 2026)

**Question:** Before the project winds down, can every key development file in the project's Drive folders be listed and given a SHA-256 fingerprint, so that later copies (such as the ones in this repository) can be matched and checked against the originals?

**How:** the notebook lists every file under four Drive roots and sorts each one by an explicit access rule, the same one the wind-down study used (`studies/2026-11-01_winddown/`):
- locked and reserve folders are skipped and not listed;
- test material is listed by size and date only and never opened;
- the public dataset mirror and per-patient files (images, caches, predictions) are listed by size only.

The rules are written out (`outputs/inclusion_rules.json`) before any hashing. The selected development files are then fingerprinted in priority order: notebooks, plans, receipts and notes first; then results tables, bundles and figures; then saved scores and fitted models; network checkpoints last. Hashing runs within a 5-hour budget and resumes where it stopped; each fingerprint is saved as soon as it is computed.

**Ran:** `isles24_preservation_fingerprints_cpu_r1b.ipynb` on a Colab CPU runtime, in two passes with the same code. A first pass (an earlier copy of the notebook, run `20261102-040152`) hashed most of the files and then stopped. The included copy resumed it (run `20261102-050540`, about 2.4 hours; the printed timer ends at 8,630 s) and finished.

**Status:** housekeeping, not an analysis of patients. Fingerprints are not a backup.

## Result

From `outputs/summary.md` and `outputs/preservation_receipt.json`:
- **Listing:** 23,035 entries (890.03 GB). 6,069 were selected for hashing. The rest were recorded without being read: 13,782 per-patient files, 1,845 test-material files, 1,287 source-mirror files and 50 files of other types (size only, or size and date). 2 locked or reserve folders were skipped unlisted.
- **Hashing:** 5,352 files were already fingerprinted by the first pass. This run hashed 716 more, with 1 error, and stopped with "all selected files done".

From `outputs/coverage_by_tier.csv`:

| Tier | Fingerprinted files | GB |
| --- | --- | --- |
| Notebooks, plans, receipts, manifests, notes | 3,086 (1 not yet) | 0.19 |
| Results tables, bundles, documents, figures | 1,887 | 0.78 |
| Saved scores and fitted models | 240 | 1.41 |
| Network checkpoints | 855 | 700.83 |

The receipt also reports 416 groups of files with identical content, covering 1,224 files.

## Evidence that it ran

- **Cell 7 (run):** its saved printed output shows the code SHA-256 (`66af89ab…`), the four roots listed, "6069 selected, 5352 already fingerprinted … 717 to do", progress to 600 of 717, and the end line: all three sections completed, 716 hashed this run, 1 error, "all selected files done". The saved copy of this cell has no execution count or timing metadata, but its printed output is present.
- **Receipt:** `outputs/preservation_receipt.json` names the notebook (`preservation-fingerprints-cpu-r1b`), the run stamp and the same code SHA-256, and records 1 passed check and 0 failed. This notebook makes no other checks.
- **First pass:** the earlier copy of the notebook, which has the same code, prints the listing and hashing up to 5,200 of 6,059 files and then stops. It stays in Drive and is listed as superseded in `INVENTORY.csv`.
- Cell 3 connects Drive; cell 5 only writes the code file.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_preservation_fingerprints_cpu_r1b.ipynb` | The notebook copy that finished the run (account details removed; see MANIFEST.csv) |
| `outputs/summary.md`, `outputs/preservation_receipt.json` | The run's summary, and its checks, code SHA-256, rules and results |
| `outputs/inclusion_rules.json` | The access and inclusion rules, written before hashing |
| `outputs/coverage_by_tier.csv` | Fingerprinted files and size by priority tier |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out:
- **The file listings and the fingerprint file** (`listing_PRIVATE.csv` from each run, 4.6 MB each, and the cumulative `fingerprints_PRIVATE.csv`, 1.5 MB). These are Drive-wide lists of file paths that name private folders. They stay in Drive and were not opened.
- The first pass's `inclusion_rules.json`: byte-identical to the included one.
- The earlier notebook copy: superseded by the included copy (same code).

No patient data, scores or recovery (outcome) data are used or included here.

The notebook's code names private Drive folders by path. These are paths only; nothing from those folders is in this repository.

## Claims

C-PRES-01 to C-PRES-02 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 1 more files from this study's Drive folder (`Colab Notebooks`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/colab-notebooks` | 1 |

File types: .ipynb 1.

1 notebook(s) had the signed-in Colab account name and user ID removed from cell metadata, as for the other notebook snapshots; code and outputs are unchanged.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
