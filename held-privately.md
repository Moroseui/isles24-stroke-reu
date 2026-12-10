# Held privately

Some files from this work are kept out of this repository for now. They stay in the project's private records. Each one has a row in `INVENTORY.csv` with disposition `held` and a short reason.

- **A few early pictures of individual patients' scans** (11 files from September runs). They stay held; each has an `INVENTORY.csv` row pointing to where it is. They would be added only if tracing a result needs them.
- **One input record that holds personal computer paths** (`cohort.json`). It only lists the 99 development patients, which `split_manifest.csv` already gives.
- **The raw clinical tables,** which are the dataset's own files and come with the ISLES'24 release that the notebooks download.

The list of which patients were reserved for the held-out checks (`split_manifest.csv`, with `excluded_cases.json`) is in `studies/2026-09-25_sprint10-reproduction/outputs/inputs/`. The interim and final test sets' members can be read from those checks' per-patient tables.

Files that stay out for size or format (trained networks, prepared datasets, feature caches, predicted masks, archives) are listed in `INVENTORY.csv` as `external`, with where they are.

## Report numbers with no file here

A few numbers in the report do not come from a study folder in this repository:

- **Part 4.7, development E6 minus A1, +0.045 (+0.018 to +0.078), 40 patients.** The point value is the difference of two numbers in [`2026-10-20_meeting-r4-sweep`](studies/2026-10-20_meeting-r4-sweep/) (0.284 minus 0.239). The interval was printed in a private run log of the rehearsal for the frozen final evaluation, which is kept in the project's records.
- **Part 7, the research system's figures** (the retinal test's catch rate, the size of the code, failed jobs and restart notes, numbers reproduced). They come from the system's own records in the [concept-research-scout](https://github.com/Moroseui/concept-research-scout) repository; the retinal test came before ISLES'24.
- **Parts 2.2 and 2.6, the challenge's hospitals and published results.** These come from the papers the report cites.
