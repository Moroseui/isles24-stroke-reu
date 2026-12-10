# Can the follow-up DWI or ADC supervise the CT model? A feasibility check (17 Oct 2026)

**Question:** Before an auxiliary training target for the CT nnU-Net (a normalised map of follow-up tissue abnormality) is defined, are the follow-up DWI and ADC images usable for it?

**How:** for each of the 99 development patients, without training anything:
- **Files and grids:** whether DWI, ADC, the lesion mask and the brain mask exist and share the NCCT grid; any multivolume image is flagged and left out.
- **b-values:** whether DWI `.bval` or `.json` sidecars exist.
- **Usability and coverage:** the finite-value check (at least 95% of the brain finite), field-of-view coverage, and the share of the lesion covered.
- **Contrast:** lesion against non-lesion brain, as a median ratio and a tie-aware AUC (DWI higher in the lesion, ADC lower). A high AUC shows the MRI agrees with its lesion mask, not that it is aligned to the NCCT.
- **Specificity of a candidate abnormality map:** robust z-scores against each patient's own non-lesion brain; the abnormal share inside and outside the lesion.
- **Alignment panels:** six patients across lesion sizes, NCCT, DWI and ADC with outlines.

**Ran:** `isles24_mri_target_check_r2.ipynb`, 99 development patients. The run's own timer ended at 1,295 s; run folder `20261017-190036`.

**Status:** descriptive feasibility check, development. Finished. It sets no rule and chooses no target, scale or weight.

## Result

From `outputs/export_aggregates_only/mri_check_inventory.csv`, `mri_check_sidecars.csv` and `mri_check_summary.csv`:

- **Files:** DWI, ADC, lesion and brain masks were present and single-volume for 99 of 99 patients, and all were on the NCCT grid.
- **No b-value sidecars:** 0 patients had a DWI `.bval` file and 0 had a `.json` sidecar.
- **Coverage:** both images passed the finite-value check for all 99; median brain coverage 0.964 (DWI) and 0.981 (ADC); median lesion coverage 1 (98 evaluable).
- **Contrast:** median lesion-vs-non-lesion AUC 0.959 for DWI, with 0 of 98 patients under 0.7; 0.734 for ADC, with 32 of 98 under 0.7.
- **Specificity:** median abnormal share inside the lesion 0.668 (DWI) and 0.001 (ADC); median abnormal volume outside the lesion 28.3 ml (DWI) and 49.5 ml (ADC).
- **Stored units differ across patients:** the per-patient brain median value ran from 185 to 4,830 for DWI and from 1.08 to 48,400 for ADC between the first and third quartiles, so the stored scale is not uniform.

What this means for the target is not stated by the run; its printed reading guide notes that much abnormal tissue outside the lesion would question this particular normalisation, not MRI supervision in general.

## Evidence that it ran

- **Saved cell outputs:** cell 5 prints progress to "checked 99/99 patients". Cell 7 prints the summary table and reading guide, then "tables saved ... run folder 20261017-190036" and "done (mri-target-check-r2). 6 PRIVATE alignment panels".
- **Record:** `mri_check_validation.json` carries notebook version `mri-target-check-r2`, matching the notebook's code, with its two startup and cohort checks passed. This run wrote no provenance file.
- Only one revision of this notebook was found in Drive.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_mri_target_check_r2.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/export_aggregates_only/mri_check_inventory.csv` | Files present, multivolume and on the NCCT grid |
| `outputs/export_aggregates_only/mri_check_sidecars.csv` | DWI b-value sidecars |
| `outputs/export_aggregates_only/mri_check_summary.csv` | Coverage, contrast and specificity summaries for DWI and ADC |
| `outputs/export_aggregates_only/mri_check_validation.json` | Checks and settings |
| `outputs/warnings.txt` | The run's warnings log (none) |
| `outputs/mri_check_per_patient.csv` | Per patient: every DWI and ADC measure |
| `outputs/panels/align_A.png` to `align_F.png`, `outputs/panels/panel_key.csv` | Six alignment panels and the key linking each to its case and lesion volume |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the run's zip bundle `mri_check_share.zip` (archives are not admitted).

The notebook's code names private Drive folders by path. These are paths only; nothing from those folders is in this repository.

In Drive the per-patient table, warnings file and panel folder carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. The per-patient table and the panels are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-MRI-01 to C-MRI-02 in `CLAIMS.csv`.
