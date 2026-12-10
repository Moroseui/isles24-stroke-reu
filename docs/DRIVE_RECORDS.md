# Drive records added on 10 Dec 2026

The first public version of this repository held the files each study's result rests on. On 10 Dec 2026 a further 3,337 files from the project's Google Drive were added, so that the whole process can be followed: earlier and failed runs, smoke runs, logs, per-fold tables and pictures, not only the final outputs. Where a run's method was later judged weak or was replaced, its files are still shown; the study README says what replaced it.

## Where they are

Each study folder that has such files now has a `drive-record/` subfolder. Inside it, the files keep the subfolders and names they had on Drive, below the study's Drive folder (for example `isles-pilot/vessel-territory-PRIVATE/runs/...` becomes `studies/2026-10-24_vessel-territory/drive-record/runs/...`). Copies of Colab notebooks are in `drive-record/colab-notebooks/`. A section at the end of each study README counts them by subfolder.

Names ending in `_PRIVATE` are working labels from Drive. They marked folders that were kept off shared links while the work was under way; they are kept here so that every file can be matched to its Drive original.

## What they are

| Kind | Files |
| --- | --- |
| Run records (JSON: stage receipts, plans, checks, settings, summaries) | 1,839 |
| Pictures (PNG: scan-slice panels, overlays, training curves, review sheets) | 991 |
| Tables (CSV: per-fold and per-patient rows, metrics) | 159 |
| Logs and text (training and install logs, notes) | 289 |
| Colab notebook copies | 32 |
| Code captured with runs (`.py`) | 19 |
| PDFs (review montages and case sheets) | 5 |
| Markdown notes | 3 |

The largest groups are the network training runs: `2026-10-12_pnormct-arm` (494), `2026-10-13_pnorm-v2-arm` (433), `2026-10-16_sprint13b-screen` (397), `2026-09-26_nnunet-all-arms` (357), `2026-10-20_meeting-r4-sweep` (343, mostly slide pictures), `2026-10-25_final-training` (259) and `2026-10-13_meeting-case-review` (235).

## How they were fetched and checked

1. **Listing.** The files were chosen from a listing of the project's Drive folders (`isles-pilot` and the project's Colab notebooks) together with later runs: notebooks, run records, logs, tables and figures that were not already in this repository. Unrelated files in the same Drive (coursework and other projects) were not listed. The locked folders that hold the test patients' outcome and clinical files, and the reserve folders, were not opened.
2. **Fetch.** A read-only Colab notebook on a CPU runtime copied them into numbered zip parts with a manifest of every file's SHA-256. The parts were downloaded and every file was checked against that manifest: 3,417 of 3,417 matched.
3. **Exact copies.** 81 files had the same bytes as a file already in this repository and were not added again.
4. **Faces and personal details.** Every picture was looked at on contact sheets, and the PDFs page by page in samples: all are slices of the head cropped to the brain or skull, perfusion maps, overlays and charts, with no 3D views and no faces. Picture metadata holds only the plotting library's name. A text search found no personal email addresses (the only addresses are those of open-source package maintainers printed in install logs), the project owner's name only in notebook credit lines, and his first name in a few local computer paths.
5. **Changes made.** 28 notebook copies had the signed-in Colab account name and user ID removed from cell metadata, as `tools/snapshot_notebook.py` does for the other notebook snapshots. One review montage of 72.6 MB was split into two PDFs (pages 1-150 and 151-297) to keep every file under 50 MB. Nothing else was changed in the private record. The public copy then takes out Drive file IDs, as for every other file (see [PUBLIC_COPY.md](PUBLIC_COPY.md)).

## In the inventory

Every added file has its own row in [`INVENTORY.csv`](../INVENTORY.csv), with kind `Drive record`, its Drive location, its original SHA-256 and its path here, and a row in its study's `MANIFEST.csv`.

- 36 rows that already named one of these files were changed to `included` and now point to it. Their earlier reasons were: early pictures of individual patients' scans (11), earlier or superseded runs, an input record with local computer paths (`cohort.json`), an input-lock record, and unexecuted or output-free notebook copies.
- `cohort.json` in `studies/2026-10-11_a1-repeat-rerun/drive-record/package/` had three local paths starting with a home folder. That start was removed, so the paths read relative to it. Its `MANIFEST.csv` row keeps the original SHA-256.
- 40 rows that described a whole group of files (for example "142 files from the smoke runs") now have the disposition `added as files`; their note says where the files are and keeps the earlier reason.

## What is still not here

See [held-privately.md](../held-privately.md): the dataset's own files, the trained networks and other large binary files (to be released with the models), exact copies, and a second, smaller batch of Drive files still to be added.
