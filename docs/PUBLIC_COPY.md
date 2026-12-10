# What the public copy changed

This repository is published as a clean copy of the project's private record. The private record keeps every file exactly as it was saved during the work. The public copy was built from it by `tools/build_public_candidate.py`, which copies every listed file and changes a file only to take out private locators:

- **Google Drive file and folder IDs** become `DRIVE-ID-REDACTED-NNN`. The same private ID always gets the same number, so two files that named the same input still match each other. A third party's model-weights link quoted in research-system ideas 035 and 036 is left out too, with a note saying where the authors publish it.
- **Google Drive revision IDs** become `DRIVE-REVISION-REDACTED`.
- **Colab's record of which Drive notebook a notebook was copied from** (`metadata.colab.provenance`) is removed.
- **In `research-system/`**, the name of the chest CT dataset that the research system also worked on is replaced by `[chest CT dataset]`. Only the name is changed; nothing from that dataset is in this repository.

Pictures inside notebooks are left byte for byte as they were. Code, numbers and printed results are not changed.

## What this means for checking hashes

[`PUBLIC_CHANGES.csv`](../PUBLIC_CHANGES.csv) lists every changed file with its SHA-256 in the private record and in this copy. Folder `MANIFEST.csv` files and `INVENTORY.csv` give the public SHA-256, and each changed row says what was changed.

A changed file no longer matches a SHA-256 that a run recorded for it at the time, for example a printed code SHA-256, a `COMPLETE.json` list or a `MANIFEST_SHA256.txt` pin. Those checks were passed by the original files, which the private record keeps. Each study folder with a changed file says so in its README.

## Other conventions

- **Folder and file names ending in `-PRIVATE` or `_PRIVATE`** were the project's working convention for anything holding per-patient results before release. The files in this repository with such names were reviewed and cleared for release under the dataset's licence; the names were kept so that they match the run records.
- **Study notebooks are records, not runnable copies.** Each notebook under `studies/*/notebook/` is the notebook as it ran, kept to show what was done. It points to the project's private Drive folders, some by redacted IDs, so it will not run as it stands. To rerun the work, use the five notebooks in [`notebooks/`](../notebooks/).
- **Colab paths** such as `/content/drive/MyDrive/isles-pilot/...` are kept. They are the generic Colab location of the project's Drive folder and show only folder names.
- **Patients** are named only by the dataset's own case IDs (for example `sub-stroke0100`) or by labels such as T01. See [`data/NOTICE.md`](../data/NOTICE.md) for how to read and use the per-patient tables.
