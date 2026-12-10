# Held privately

Almost every file from this work is now in this repository. What stays out, and why, is listed here; each item has a row in `INVENTORY.csv` with its disposition and a short reason.

- **The raw clinical tables** (`held`). They are the dataset's own files and come with the ISLES'24 release that the notebooks download.
- **Trained networks, saved predictions, masks, feature caches and archives** (`external`). They are too large or in formats GitHub does not suit; they will be published with the trained models in a separate data release and linked from the README.
- **Exact copies** (`duplicate`) of files already here, and the dataset's own files and a third-party atlas (`external`), which are linked instead.
- **Files not yet copied from Drive** (`external` or `superseded`, with "not opened" or a similar note): a second, smaller batch of earlier runs and Colab notebooks, and a few large PDFs of scan pictures, to be added in a later update.

Until 10 Dec 2026 this page also listed 11 early pictures of individual patients' scans and one input record with local computer paths (`cohort.json`). They are now included, in the `drive-record/` folders of their studies; see [docs/DRIVE_RECORDS.md](docs/DRIVE_RECORDS.md).

The list of which patients were reserved for the held-out checks (`split_manifest.csv`, with `excluded_cases.json`) is in `studies/2026-09-25_sprint10-reproduction/outputs/inputs/`. The interim and final test sets' members can be read from those checks' per-patient tables.

## Report numbers with no file here

A few numbers in the report do not come from a study folder in this repository:

- **Part 4.7, development E6 minus A1, +0.045 (+0.018 to +0.078), 40 patients.** The point value is the difference of two numbers in [`2026-10-20_meeting-r4-sweep`](studies/2026-10-20_meeting-r4-sweep/) (0.284 minus 0.239). The interval was printed in a private run log of the rehearsal for the frozen final evaluation. The rehearsal's per-patient rows are now in [`2026-10-25_final-training/drive-record/rehearsal/`](studies/2026-10-25_final-training/drive-record/rehearsal/) (recipes `E6` and `A1 alone`, 40 patients); a patient bootstrap of the paired differences there gives the same mean, +0.045, and an interval of about +0.018 to +0.078.
- **Part 7, the research system's figures** (the retinal test's catch rate, the size of the code, failed jobs and restart notes, numbers reproduced). They come from the system's own records in the [concept-research-scout](https://github.com/Moroseui/concept-research-scout) repository; the retinal test came before ISLES'24.
- **Parts 2.2 and 2.6, the challenge's hospitals and published results.** These come from the papers the report cites.
