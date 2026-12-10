# Anatomy check before Sprint 12: where the scored tissue leaves the brain mask, and where angiogram vessels sit (25 Sep 2026)

**Question:** Before the Sprint 12 changes to preprocessing, how much of the tissue each model scores ("eligible tissue") lies outside the brain mask, which patients are worst, and does a proposed new vessel rule move the angiogram vessel signal away from the edge of the brain?

**How:** a read-only, label-blind check on the 99 development patients. No true infarct was read, computed or drawn.
- **Part 1 (all 99):** share of eligible tissue covered by the brain mask, with the uncovered part split by a rough flag: inside or outside the skull's bone ring, filled slice by slice on the plain CT. The flag guides inspection; it does not certify anatomy.
- **Part 2 (3 flagged patients and 3 fixed random controls):** anatomy panels on the plain CT, the angiogram and their difference, with the candidate vessel voxels.
- **Part 3 (same 6):** share of the vessel signal in the outer 4 mm of eligible tissue, current rule (150 HU on the angiogram) against the proposed enhancement rule. Descriptive only: real cortical vessels are near the surface too.

**Ran:** `Untitled13.ipynb` (an unnamed Colab notebook), cell 1, on Colab, 25 Sep 2026. Cell 0 is a read-only inventory of the source scans that wrote nothing.

**Status:** quality check, development only. It changes nothing by itself; which later choices it informed is not recorded in its files.

## Result

- **Coverage** (`outputs/brainmask_gaps.csv`, 99 rows; cell 1 printed the same summary): median 99%, minimum 81%. 3 patients below 90%, 12 below 95%. The three lowest were sub-stroke0028 (0.809), sub-stroke0094 (0.824) and sub-stroke0142 (0.893); these were the flagged patients in Part 2.
- **Vessel panels** (`outputs/anatomy_panel_stats.csv`): candidate vessel volume, share within about 3 mm of the bone guard, median subtraction value and a misregistration sign for the 6 shown patients, with pictures in `outputs/anatomy_*.png`.
- **Vessel rule** (cell 1 output, Part 3; pictures `outputs/vessels_*.png`): the share of the vessel signal in the outer 4 mm fell under the proposed rule for all 6 shown patients, for example from 80% to 43% for sub-stroke0028 and from 88% to 77% for sub-stroke0142. These six numbers are only in the saved cell output, not in a file.

## Evidence that it ran

- **Cell 1:** its saved output shows progress through 99 patients, the Part 1 summary and the 12 lowest-coverage patients, the Part 2 table (identical to `outputs/anatomy_panel_stats.csv`), the Part 3 lines, and the end line "Read-only, label-blind confirmation finished. No true infarct was used."
- The output folder's files were written the same day (see MANIFEST.csv). The notebook has no name and no run record, so the match rests on the cell output naming the same folder and the same values.

## Files

| File | What it is |
| --- | --- |
| `notebook/Untitled13.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/brainmask_gaps.csv` | Each development patient: coverage, uncovered volume inside and outside the bone ring, eligible and brain-mask volume |
| `outputs/anatomy_panel_stats.csv` | The 6 shown patients' vessel descriptions |
| `outputs/anatomy_flagged_<case>.png`, `outputs/anatomy_control_<case>.png` | Anatomy panels for the 3 flagged and 3 control patients |
| `outputs/vessels_<case>.png` | Current against proposed vessel rule for the same 6 patients |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256 |

Left out: nothing; the Drive folder holds only these files.

In Drive the folder carries `_PRIVATE` in its name; file names here are unchanged. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-QCA-01 to C-QCA-02 in `CLAIMS.csv`.
