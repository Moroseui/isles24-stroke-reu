# Quality of the admission Tmax maps and the cached core-rule region (2 Nov 2026)

**Question:** Are the admission Tmax maps of the development patients sound: do they have missing or zero values, blank slices, or suspicious concentrations of Tmax > 6 s at the brain edge or in CSF-like tissue? Where does the cached core-rule region fall? And do any of these properties go with poor model performance?

**How:** for each of the 99 development patients with all inputs, the run measures from the native Tmax map, admission CT, brain mask, reference infarct and the 2 mm feature cache:
- shares of missing (NaN), exactly zero, negative and over-30 s Tmax inside the brain, counted separately;
- blank slices (zero or missing over at least 95% of the brain area) and how much of the reference infarct lies in zero-or-missing Tmax;
- where Tmax > 6 s falls: its share in the outer 5 mm rim and in CSF-like tissue (-10 to 15 HU), against those regions' share of the brain ("enrichment" above 1 means more concentrated there);
- where the cached core-rule region (configured threshold 0.30) falls: outside the brain mask, in the rim, inside Tmax > 6 s, and its median relative CBF;
- agreement between the cache's Tmax > 6 s and the native map's.

Seven flags were stated in advance and counted over all 99 patients, and for the 17 "shared-hard" patients (bottom quarter of Dice for at least four of the five single models, as defined in `studies/2026-11-01_predictability-followup/`) against the other 81 patients with an infarct. Each measure is also related to model difficulty, here the mean Dice of the five single models at S_TD (the shared amount computed with the distance-repaired tree); a positive Spearman value means better Dice.

**Ran:** `isles24_map_quality_cpu_r1b.ipynb` on a Colab CPU runtime, about 31 minutes (the printed timer ends at 1,881 s), run folder `20261102-030020`.

**Status:** post hoc, exploratory data-quality check, development patients only. It measures map properties; it does not establish which values are wrong. Nothing here changes an earlier result.

## Result

From `outputs/M2_flags.csv` (counts of 99 patients; shared-hard 17 against 81 others, difference in share with a 95% bootstrap interval):
- **No missing-data problems were found:** no patient had a blank brain slice, a blank slice through the infarct, or at least 10% of the infarct in zero-or-missing Tmax (0 of 99 each).
- **Tmax > 6 s concentrated in CSF-like tissue is common:** 57 of 99 patients; shared-hard 13/17 against 43/81, difference 0.234 (-0.002 to 0.435).
- **The core-rule region mostly lies outside Tmax > 6 s:** 95 of 99 patients had under half of it inside Tmax > 6 s (shared-hard 17/17, others 77/81).
- 22 of 99 had at least 10% of the core-rule region outside the brain mask (shared-hard 7/17, others 15/81; difference 0.227, -0.012 to 0.487). Rim concentration of Tmax > 6 s was rare (3 of 99).

From `outputs/M2_relation_to_difficulty.csv` (Spearman with mean Dice, 98 patients, 95% interval):
- Agreement between the cached and native Tmax > 6 s regions went with better Dice: 0.429 (0.266 to 0.569).
- A larger share of the core-rule region inside Tmax > 6 s went with better Dice: 0.399 (0.205 to 0.555).
- Stronger concentration of Tmax > 6 s in CSF-like tissue went with worse Dice: -0.423 (-0.582 to -0.251).

From `outputs/summary.md` (medians over 99 patients): missing and exactly-zero Tmax shares 0.000; CSF enrichment of Tmax > 6 s 2.142; share of the core-rule region inside Tmax > 6 s 0.167; cache against native Tmax > 6 s Dice 0.895 on the shared region.

## Evidence that it ran

- **Cell 7 (run):** execution count 3, about 1,881 s. Its saved printed output shows the code SHA-256 (`036580e0…`), the follow-up run it read (`20261101-233757`) and the 17 shared-hard patients rebuilt, progress through all 99 patients, the seven flag counts and the end line: 215 checks passed, 0 failed, 0 warnings.
- **Receipt:** `outputs/map_quality_receipt.json` names the notebook (`map-quality-cpu-r1b`), the run stamp and the same code SHA-256, and records 205 passed checks. `outputs/summary.md` states that its count is taken before the export's privacy checks, which explains the gap.
- Cell 3 connects Drive; cell 5 only writes the code file.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_map_quality_cpu_r1b.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/summary.md`, `outputs/map_quality_receipt.json` | The run's summary, and its checks, code SHA-256, fixed settings and results |
| `outputs/M2_flags.csv` | The seven pre-stated flags: counts, and shared-hard against others |
| `outputs/M2_relation_to_difficulty.csv` | Each measure against mean Dice (Spearman, bootstrap interval) |
| `outputs/M2_distributions.json` | Distributions of every measure |
| `outputs/map_quality_per_patient.csv` | Each development patient's map measurements |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out:
- The run's zip bundle (archives are not admitted; it was not opened).

No recovery (outcome) data is used or included here.

The notebook's code names private Drive folders by path. These are paths only; nothing from those folders is in this repository.

In Drive the per-patient table carries `_PRIVATE` in its name; the name here drops it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-MAPQ-01 to C-MAPQ-03 in `CLAIMS.csv`.
