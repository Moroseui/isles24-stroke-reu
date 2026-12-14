# Re-check of the published models from Hugging Face (14 Dec 2026)

**Question:** do the six networks published on Hugging Face give the same outputs as the original evaluation runs when downloaded and run again? The published weights were converted from the training checkpoints to safetensors, and the release has its own scripts to prepare inputs and predict, so a fresh run using only the public files was the check that both were right.

**How:** one Colab notebook on an A100 GPU (`notebook/recheck_hf_v2_bound.ipynb`).
- **Files:** it downloaded the release commit `42c47748003329d7eb66aa1a57fd123fdce362b9` of [moroseui/isles24-stroke-reu](https://huggingface.co/moroseui/isles24-stroke-reu) (674 files; all but the feature files) and checked every file's SHA-256 against the release's `SHA256SUMS.txt`.
- **Inputs:** for the 49 held-out test patients (25 interim, 24 final), it checked each admission scan against the SHA-256 recorded when the original predictions were made, rebuilt every network's inputs from those scans with the release's `code/prepare_inputs.py`, and compared them with the original prepared inputs.
- **Prediction:** it ran each of the six networks on the GPU with the release's `code/predict_safetensors.py`, then compared each new segmentation and probability file with the one saved by the original evaluation. It also built E6 with the release's `code/ensemble_e6.py` and compared the new A1 and E6 masks with the masks that were scored.
- **Rule fixed before the run:** the result reads PASS only if every new output equals the saved one, or if every probability is within 0.001 and every voxel that changed had a saved probability within 0.001 of the 0.5 cut-off and the scored masks are unchanged. Anything else reads DIFFERS. No labels were opened for this part.
- **Dice addendum (cell 7, `code/cell7_dice_addendum.py`):** after the verdict, and with a separate approval, the new A1 and E6 masks were scored against the follow-up infarct labels in the same runtime, with no new prediction. The label read was logged first (`outputs/label_reads_dice_addendum.json`).
- **File check (cell 9, `code/cell8_static_scan.py`):** before the release went public, every file of the release was opened with a reader that does not run code, checked against `SHA256SUMS.txt`, and searched for local paths, emails and tokens.

**Ran:** run `20261214T052235Z`, 14 Dec 2026, on an NVIDIA A100 80 GB (Python 3.13.18, PyTorch 2.14.1 with CUDA 13.0, nnU-Net 2.8.1, safetensors 0.8.0), 82.2 minutes.

**Status:** a check of the published files, not a new experiment. It changes no reported result.

## Result

**Verdict: DIFFERS.** The outputs were close to the originals but not bit-for-bit identical. No cause was isolated.

- **Files and inputs:** all 674 downloaded files matched their checksums, and all 1,764 rebuilt input files matched the original prepared inputs byte for byte.
- **Segmentations:** 66 of the 294 new segmentations (49 patients × 6 networks) were identical to the saved ones. The others differed by 1 to 21 voxels. All were on the saved grids and finite.
- **Probabilities:** the largest change in any voxel's probability was 0.0028 (A1_L).
- **Changed voxels:** in 293 of the 294 outputs, every voxel that changed had a saved probability within 0.001 of the 0.5 cut-off. The exception is one A1 output (final test set, `sub-stroke0159`, 4 changed voxels). There, no probability moved by more than 0.0014, and a voxel can only change sides of 0.5 if its probability was within that distance of the cut-off, so those 4 voxels were within 0.0014 of it.
- **Scored masks:** the new A1 masks equalled the scored masks for 8 of 49 patients and the new E6 masks for 23 of 49. The saved A1 outputs and the E6 rebuilt from the saved probabilities equalled the scored masks for all 49, so the published prediction files are the ones that were scored.

| Network | Identical segmentations (of 49) | Most voxels changed in one output | Voxels changed in total | Largest probability change | Every changed voxel within 0.001 of 0.5 |
| --- | --- | --- | --- | --- | --- |
| A1 | 8 | 21 | 189 | 0.0018 | 48 of 49 outputs |
| A1b | 11 | 17 | 174 | 0.0022 | 49 of 49 |
| A1_multiwin | 4 | 13 | 165 | 0.0025 | 49 of 49 |
| A1_histeq | 11 | 19 | 188 | 0.0019 | 49 of 49 |
| A1_L | 15 | 15 | 151 | 0.0028 | 49 of 49 |
| A1_bigspec | 17 | 17 | 133 | 0.0013 | 49 of 49 |

**Dice addendum.** Scoring the new masks moved the average Dice by at most 0.000004, and all four averages still equal the reported values to three decimals. Recomputing Dice from the scored masks reproduced all 98 recorded per-patient values first, which confirms the labels and the Dice definition match the original evaluation's. This is agreement at the reported precision, not exact replication.

| Test set and recipe | Recorded mean Dice | New mean Dice | Patients whose Dice changed | Largest change for one patient |
| --- | --- | --- | --- | --- |
| Interim, A1 | 0.320587 | 0.320584 | 19 of 25 | 0.0001 |
| Interim, E6 | 0.316719 | 0.316722 | 17 of 25 | 0.0001 |
| Final, A1 | 0.257253 | 0.257253 | 17 of 24 | 0.00003 |
| Final, E6 | 0.268118 | 0.268119 | 13 of 24 | 0.00004 |

**File check:** 730 files checked (729 listed in `SHA256SUMS.txt`, plus that file), none missing, no checksum mismatches, no issues and no local paths, emails or tokens found. The only extra file was a Python cache file written by the run itself, not part of the release. This is the project's own check; it is not the Hugging Face scan, which had not finished when the release went public.

## Evidence that it ran

- **Notebook:** cells 1 to 6 ran in order (execution counts 1 to 6). Cell 1 prints the run name and software versions, and the token was typed into a hidden prompt (shown as dots). Cell 2 prints the five download checks. Cell 6 prints the result and verdict that `outputs/RECHECK_result_v2.json` holds.
- **Cells 7 and 9** (execution counts 7 and 8) load `code/cell7_dice_addendum.py` and `code/cell8_static_scan.py` from the run folder and run them only if each file's SHA-256 equals the one written in the cell; the files here have those SHA-256s. Their printed results match `outputs/DICE_addendum_v2.json` and `outputs/STATIC_scan_public_candidate_v1.json`. The two empty cells were left by keyboard shortcuts and never ran.
- **Run records:** `outputs/RUN_STARTED.json` was written before the first prediction and `outputs/RUN_LOG.json` at the end, with GPU memory and use for each network.

## Files

| File | What it is |
| --- | --- |
| `notebook/recheck_hf_v2_bound.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `code/cell7_dice_addendum.py` | The Dice addendum that cell 7 ran |
| `code/cell8_static_scan.py` | The file check that cell 9 ran |
| `outputs/RUN_STARTED.json` | Written before prediction: commit, software, approval |
| `outputs/RECHECK_result_v2.json` | The verdict and the per-network summary |
| `outputs/per_output_recheck.csv` | One row per patient and network: grid, finite, voxels changed, whether every changed voxel was near 0.5, largest probability change, identical files |
| `outputs/RUN_LOG.json` | Run length, GPU use and seconds per network |
| `outputs/label_reads_dice_addendum.json` | The log of the label read, written before it |
| `outputs/DICE_addendum_v2.json` | The Dice comparison |
| `outputs/per_patient_dice_addendum.csv` | One row per patient and recipe: voxels changed, recorded, recomputed and new Dice |
| `outputs/STATIC_scan_public_candidate_v1.json` | The file check's result |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |
