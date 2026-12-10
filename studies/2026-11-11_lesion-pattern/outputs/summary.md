# Lesion-pattern CPU notebook r1 (20261111-143613)

Checks: 516 passed, 0 failed (before the export's privacy checks). Warnings: 0. Exclusions: 0.

POST HOC and EXPLORATORY. Development patients only. Descriptive. Nothing here changes a frozen result.

The pattern labels are operational descriptions of lesion shape and distribution. They do not establish micro-occlusions or any vascular mechanism in a patient.

- Section P0 inputs: completed
- Section P1 lesion morphology and the reconstruction gates: completed
- Section P2 pattern classes: completed
- Section P3 table, statistics and reading: completed

- Runs read: hard-profile 20261111-121101 (development table and seal only); follow-up 20261101-233757; predictability 20261101-193936

## Reading (fixed rule; the unrounded interval decides)

**A more concentrated infarct is associated with better performance after the specified rank adjustment for infarct volume**

- Primary: largest component's share against the mean Dice of the five single models at S_TD, partial rank correlation given the 2 mm volume: 0.266 [0.089, 0.443], n 98.
- Patients: {"development": 99, "with a reference infarct at 2 mm (scored)": 98, "primary usable": 98, "5 ml or more subset": 70, "shared_hard": 17}

## Classes

- Rule: {"no infarct": "total volume = 0", "single-lesion-dominant": "largest component > 95% of the total volume", "scattered": "components >= 3 AND (largest component < 60% of the total volume OR total volume < 5 ml)", "mixed": "all remaining cases"}
- Mask: the released reference infarct mask registered to the admission CT (space-ncct), before this project's resampling to 2 mm; components by 26-connectivity, no size floor
- primary (as written): {"no infarct": 1, "single-lesion-dominant": 40, "scattered": 37, "mixed": 21}
- sensitivity (scattered first): {"no infarct": 1, "single-lesion-dominant": 38, "scattered": 39, "mixed": 21}
- sensitivity (2 mm grid, as written): {"no infarct": 1, "single-lesion-dominant": 41, "scattered": 36, "mixed": 21}
- patients meeting both the single-lesion-dominant and the scattered criteria: 2
- patients whose class changes with the order: 2
- patients whose class changes with the grid: 2
- under 5 ml on the CT-registered mask: 28
- under 5 ml and scattered (primary): 22
- under 5 ml and single-lesion-dominant (primary): 4
- Grids: {"patients": 99, "lesion_on_ct_grid": 98, "lesion_on_2mm_grid": 98, "lesion_on_ct_grid_but_none_at_2mm": 0, "lesion_at_2mm_but_none_on_ct_grid": 0, "ct_grid_voxel_ml_median": 0.00037176665500737727, "pieces_ct_median": 7.5, "pieces_2mm_median": 7.0, "ct_minus_2mm_volume_ml_median_abs": 0.07490478515624988}

## The shared-hard patients by pattern (measured, not assumed)

- primary (as written): {"no infarct": 0, "single-lesion-dominant": 2, "scattered": 12, "mixed": 3}
- sensitivity (scattered first): {"no infarct": 0, "single-lesion-dominant": 1, "scattered": 13, "mixed": 3}
- sensitivity (2 mm grid, as written): {"no infarct": 0, "single-lesion-dominant": 3, "scattered": 12, "mixed": 2}
- Shared-hard patients under 5 ml on the CT-registered mask: 12 of 17

## Table 1, primary (as written)

| Pattern | Patients | Shared-hard | Median volume, CT-registered mask (ml) | Median pieces, CT-registered mask | Median largest share, CT-registered mask | Mean Dice: five-model mean at S_TD / A1 at S | Median relative CBF | Median in-mask infarct share outside both regions |
|---|---|---|---|---|---|---|---|---|
| no infarct | 1 | 0 | (fewer than 5 patients: count only) | | | | | |
| single-lesion-dominant | 40 | 2 | 38.8 | 4 | 0.99 | 0.377 / 0.387 | 0.48 | 0.27 |
| scattered | 37 | 12 | 3.5 | 13 | 0.48 | 0.082 / 0.085 | 0.70 | 0.55 |
| mixed | 21 | 3 | 15.7 | 10 | 0.75 | 0.240 / 0.248 | 0.58 | 0.42 |

## Table 1, sensitivity (scattered first)

| Pattern | Patients | Shared-hard | Median volume, CT-registered mask (ml) | Median pieces, CT-registered mask | Median largest share, CT-registered mask | Mean Dice: five-model mean at S_TD / A1 at S | Median relative CBF | Median in-mask infarct share outside both regions |
|---|---|---|---|---|---|---|---|---|
| no infarct | 1 | 0 | (fewer than 5 patients: count only) | | | | | |
| single-lesion-dominant | 38 | 1 | 42.2 | 4 | 0.99 | 0.386 / 0.395 | 0.46 | 0.24 |
| scattered | 39 | 13 | 4.2 | 11 | 0.49 | 0.089 / 0.094 | 0.71 | 0.55 |
| mixed | 21 | 3 | 15.7 | 10 | 0.75 | 0.240 / 0.248 | 0.58 | 0.42 |

## Table 1, sensitivity (2 mm grid, as written)

Patients are grouped here by their class on the 2 mm grid. The volume, piece and share columns are still summaries of the CT-registered mask.

| Pattern | Patients | Shared-hard | Median volume, CT-registered mask (ml) | Median pieces, CT-registered mask | Median largest share, CT-registered mask | Mean Dice: five-model mean at S_TD / A1 at S | Median relative CBF | Median in-mask infarct share outside both regions |
|---|---|---|---|---|---|---|---|---|
| no infarct | 1 | 0 | (fewer than 5 patients: count only) | | | | | |
| single-lesion-dominant | 41 | 3 | 37.6 | 4 | 0.99 | 0.368 / 0.378 | 0.49 | 0.27 |
| scattered | 36 | 12 | 3.4 | 12 | 0.48 | 0.078 / 0.080 | 0.70 | 0.55 |
| mixed | 21 | 2 | 19.4 | 13 | 0.75 | 0.251 / 0.261 | 0.58 | 0.42 |

## Statistics (estimate [95% patient-bootstrap interval]; for Dice rows, POSITIVE = higher Dice)

- PRIMARY: largest share (CT-registered mask) against the five-model mean at S_TD, given the 2 mm volume; all eligible lesion patients: n 98; 0.266 [0.089, 0.443]; leave-one-out 0.244 to 0.313
- sensitivity: the same against A1 at S: n 98; 0.203 [0.037, 0.385]; leave-one-out 0.174 to 0.232
- sensitivity: the primary restricted to 5 ml or more (CT-registered volume): n 70; 0.286 [0.042, 0.492]; leave-one-out 0.258 to 0.348
- sensitivity: the primary with the largest share taken on the 2 mm grid: n 98; 0.258 [0.085, 0.446]; leave-one-out 0.240 to 0.299
- descriptive: raw Spearman of the largest share with the five-model mean (no volume adjustment): n 98; 0.577 [0.422, 0.702]; leave-one-out 0.568 to 0.622
- descriptive: Spearman of the largest share with the 2 mm volume: n 98; 0.600 [0.442, 0.726]; leave-one-out 0.590 to 0.647
- secondary: relative CBF against five-model mean at S_TD, given the 2 mm volume AND the largest share: n 97; -0.642 [-0.758, -0.476]; leave-one-out -0.669 to -0.616
- secondary (same patients): relative CBF against five-model mean at S_TD, given the 2 mm volume only: n 97; -0.672 [-0.778, -0.531]; leave-one-out -0.696 to -0.656
- secondary: relative CBF against A1 at S, given the 2 mm volume AND the largest share: n 97; -0.530 [-0.671, -0.352]; leave-one-out -0.563 to -0.510
- secondary (same patients): relative CBF against A1 at S, given the 2 mm volume only: n 97; -0.559 [-0.690, -0.392]; leave-one-out -0.591 to -0.543
- secondary: Spearman of the largest share with relative CBF: n 97; -0.435 [-0.578, -0.276]; leave-one-out -0.471 to -0.420

## Reading notes

- The classes use the released reference mask registered to the admission CT, components by 26-connectivity with no size floor. These are declared choices: the dataset paper names the cc3d library and states neither.
- The dataset paper's wording for the scattered class is compressed. The rule used here requires at least three components, so a single small lesion is not scattered merely because it is small.
- The classes and the 5 ml subgroup use the CT-registered mask's volume. The statistical adjustment uses the 2 mm scoring-reference volume, as in every wind-down analysis.
- The follow-up reference mask defines every class, so nothing here shows what was visible at admission.
- The secondary relative-CBF rows ask whether that association persists when the largest share is also adjusted for. They do not explain its mechanism.
- Not opened: any test or reserve patient, the hard-profile run's test table, any outcome or clinical file, any model checkpoint. No model was run. No image was made.
