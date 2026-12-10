# Negative values in the admission Tmax maps (2 Nov 2026)

**Question:** The admission Tmax maps of the development patients contain many negative values. Where are they, what do they look like, does the reference infarct lie in them, and do they explain why some patients are predicted badly?

**How:** for each of the 99 development patients with all inputs, the run measures, inside the brain mask:
- how much of Tmax is negative, how varied the negative values are and how often one value repeats;
- where negatives sit: the outer 5 mm rim, deep brain, CSF-like (-10 to 15 HU) or tissue-like (15 to 60 HU) CT values, whole slices that are at least 95% negative, connected components;
- CBF, CBV and MTT inside the negative region;
- how the reference infarct divides between outside the brain mask, zero or missing, negative, 0 to 6 s and over 6 s Tmax;
- on the 2 mm feature cache, whether negative tissue is inside the eligible mask, what value the cache kept, and how much of the infarct that lies "outside both regions" (inside the eligible mask but outside both Tmax > 6 s and the cached core-rule region) is negative tissue. The follow-up study's share is first reproduced exactly, and the negative share must match the map-quality run patient by patient.

Five flags were stated in advance. The 17 "shared-hard" patients (bottom quarter of Dice for at least four of the five single models, as defined in `studies/2026-11-01_predictability-followup/`) are compared with the other 81 patients with an infarct. Each measure is related to the mean Dice of the five single models at S_TD (the shared amount computed with the distance-repaired tree), raw and after a linear adjustment for log infarct volume; a positive value means better Dice.

**Ran:** `isles24_negative_tmax_cpu_r1b.ipynb` on a Colab CPU runtime, about 41 minutes (the printed timer ends at 2,463 s), run folder `20261102-041426`. It reads the follow-up run `20261101-233757` and the map-quality run `20261102-030020` (`studies/2026-11-02_map-quality/`).

**Status:** post hoc, exploratory data-quality check, development patients only. It describes the values; it does not establish what the scanner software meant by them. Nothing here changes an earlier result.

## Result

From `outputs/summary.md` (medians over 99 patients):
- **Negatives are common and mostly at the edge:** a median 0.2713 of in-brain Tmax is negative, with a median value of -30 s and 11,786 distinct negative values per patient (not one fill value). A median 0.6820 of the rim is negative against 0.0582 of deep brain; 0.9864 of a patient's negatives lie in one connected component.
- **The other maps agree that this tissue is unusual:** in negative-Tmax tissue a median 0.4387 of CBF values are zero or below, against 0.0000 elsewhere in the brain.
- Little of the infarct lies in negative Tmax (median share 0.0461).

From `outputs/N2_flags.csv`: every patient (99 of 99) has at least one brain slice that is at least 95% negative; 50 of 99 have such a slice through the infarct; 32 of 99 have at least 10% of the infarct in negative Tmax.

From `outputs/N2_hard_vs_others.csv` and `outputs/N2_relation_to_difficulty.csv`:
- **Negative values do not explain the hard patients.** The negative share of in-brain Tmax barely differs (shared-hard median 0.289, others 0.267) and does not go with Dice (Spearman -0.054, -0.269 to 0.169).
- **The infarct of hard patients lies more in ordinary low-Tmax tissue:** in-mask infarct outside both regions and not negative, shared-hard median 0.629 against 0.269 (difference 0.36, 0.17 to 0.552). Across patients this share goes with worse Dice: Spearman -0.528 (-0.655 to -0.372), and -0.369 (-0.515 to -0.178) after size adjustment.
- Only 5 of 99 patients have at least half of that "outside both regions" infarct in negative tissue (shared-hard 0 of 17).

## Evidence that it ran

- **Cell 7 (run):** execution count 3, about 2,463 s. Its saved printed output shows the code SHA-256 (`4e880d49…`), the two earlier runs it read, the 17 shared-hard patients rebuilt, progress through all 99 patients, the five flag counts and the end line: 513 checks passed, 0 failed, 0 warnings.
- **Receipt:** `outputs/negative_tmax_receipt.json` names the notebook (`negative-tmax-cpu-r1b`), the run stamp and the same code SHA-256, and records 501 passed checks. `outputs/summary.md` states that its count is taken before the export's privacy checks, which explains the gap.
- Cell 3 connects Drive; cell 5 only writes the code file.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_negative_tmax_cpu_r1b.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/summary.md`, `outputs/negative_tmax_receipt.json` | The run's summary, and its checks, code SHA-256, fixed settings and results |
| `outputs/N2_flags.csv` | The five pre-stated flags: counts, and shared-hard against others |
| `outputs/N2_hard_vs_others.csv` | Shared-hard patients against the others, main measures |
| `outputs/N2_relation_to_difficulty.csv` | Measures against mean Dice, raw and size-adjusted (includes four map-quality measures recomputed with size adjustment) |
| `outputs/N2_distributions.json` | Distributions of every measure |
| `outputs/negative_tmax_per_patient.csv` | Each development patient's measures |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out:
- The run's zip bundle (archives are not admitted; it was not opened).

No recovery (outcome) data is used or included here.

The notebook's code names private Drive folders by path. These are paths only; nothing from those folders is in this repository.

In Drive the per-patient table carries `_PRIVATE` in its name; the name here drops it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-NEGT-01 to C-NEGT-03 in `CLAIMS.csv`.
