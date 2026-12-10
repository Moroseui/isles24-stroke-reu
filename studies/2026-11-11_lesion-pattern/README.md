# Lesion pattern: single, scattered or mixed infarcts, and how well they are predicted (11 Nov 2026)

**Question:** Do the development patients' infarcts fall into the lesion patterns that the dataset paper describes (one dominant lesion, scattered small lesions, or mixed)? Are the "shared-hard" patients mostly scattered? And is a more concentrated infarct predicted better once infarct size is allowed for?

**How:** each development patient's released reference infarct mask, registered to the admission CT, is split into connected pieces (26-connectivity, no size floor). The run checks that the 2 mm grid used for scoring loses or gains no lesion. Fixed class rules:
- **no infarct:** total volume 0;
- **single-lesion-dominant:** the largest piece holds over 95% of the volume;
- **scattered:** at least 3 pieces, and either the largest piece holds under 60% or the total is under 5 ml;
- **mixed:** everything else.

Two sensitivity versions test "scattered" first and use the 2 mm grid. The classes are tabulated against the 17 shared-hard patients (bottom quarter of Dice for at least four of the five single models, as defined in `studies/2026-11-01_predictability-followup/`) and against Dice.

The primary statistic was fixed in advance, with its reading rule: the partial rank correlation between the largest piece's share and the mean Dice of the five single models at S_TD (the shared amount computed with the distance-repaired tree), given the 2 mm infarct volume. Secondary rows ask whether the earlier link between relative CBF and Dice remains once the largest share is also adjusted for.

**Ran:** `isles24_lesion_pattern_cpu_r1b.ipynb` on a Colab CPU runtime, about 9 minutes (the printed timer ends at 527 s), run folder `20261111-143613`. It read the development table of the hard-profile run `20261111-121101` (`studies/2026-11-11_test-hard-profile/`), the follow-up run and the predictability run.

**Status:** post hoc, exploratory and descriptive; development patients only. The pattern labels describe lesion shape and spread on the follow-up mask. They do not establish micro-occlusions or any vascular mechanism, and they say nothing about what was visible at admission.

## Result

From `outputs/summary.md` and `outputs/P3_table_by_pattern.csv` (primary classes):

| Pattern | Patients | Shared-hard | Median volume (ml) | Mean Dice, five-model mean at S_TD |
| --- | --- | --- | --- | --- |
| single-lesion-dominant | 40 | 2 | 38.8 | 0.377 |
| scattered | 37 | 12 | 3.5 | 0.082 |
| mixed | 21 | 3 | 15.7 | 0.240 |
| no infarct | 1 | 0 | – | – |

- **Most shared-hard patients have scattered infarcts:** 12 of 17 (13 with scattered tested first). 12 of the 17 have an infarct under 5 ml.
- **Concentration matters beyond size:** primary partial rank correlation 0.266 (95% 0.089 to 0.443), 98 patients. The pre-set reading is "a more concentrated infarct is associated with better performance after the specified rank adjustment for infarct volume". It holds for A1 alone (0.203, 0.037 to 0.385) and for infarcts of 5 ml or more (0.286, 0.042 to 0.492).
- **The relative-CBF link stays:** relative CBF against Dice, given volume and largest share, −0.642 (−0.758 to −0.476), 97 patients; given volume only, −0.672.

Classes change with the order of the rules in 2 patients and with the grid in 2 (`outputs/summary.md`).

## Evidence that it ran

- **Cell 7 (run):** execution count 3, about 527 s. Its saved printed output shows:
  - the code SHA-256 (`8d883efc…`) and the three runs read;
  - progress through 99 patients, with all three 2 mm checks passed for every patient;
  - the class counts and the primary result;
  - the end line: 526 checks passed, 0 failed, 0 warnings.
- **Receipt:** `outputs/lesion_pattern_receipt.json` names the notebook (`lesion-pattern-cpu-r1b`), the run stamp and the same code SHA-256, and records 516 passed checks. `outputs/summary.md` states that its count is taken before the export's privacy checks, which explains the gap.
- Cell 3 connects Drive; cell 5 only writes the code file.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_lesion_pattern_cpu_r1b.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/summary.md`, `outputs/lesion_pattern_receipt.json` | The run's summary, and its checks, code SHA-256, rules and results |
| `outputs/P3_table_by_pattern.csv`, `outputs/P3_tables.json` | Table 1 by pattern, primary and the two sensitivity versions |
| `outputs/P3_statistics.json` | The primary, sensitivity and secondary statistics with leave-one-out ranges |
| `outputs/lesion_pattern_per_patient.csv` | Each development patient's lesion measures, classes, shared-hard status and Dice |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out:
- The run's zip bundle (archives are not admitted; it was not opened).

No recovery (outcome) or clinical data are used or included here. The run did not open any test or reserve patient, or the hard-profile run's test table.

The notebook's code names private Drive folders by path. These are paths only; nothing from those folders is in this repository.

In Drive the per-patient table carries `_PRIVATE` in its name; the name here drops it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-LPAT-01 to C-LPAT-03 in `CLAIMS.csv`.
