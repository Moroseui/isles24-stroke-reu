# Does knowing the blocked artery help place the infarct? A vessel-territory prior (24 Oct 2026)

**Question:** If the blocked artery is known from the admission CT angiogram, and its supply region (territory) is taken from a published arterial-territory atlas warped to each patient, does down-weighting scores outside that territory improve the current recipe, mean(tree, A1)?

**How:** three stages on the 99 development patients.
- **Assignment (lesion-blind):** the artery nearest each occlusion annotation was found from the dataset's vessel labels. The territory prior was applied only where the assignment was clear.
- **Registration:** the atlas was registered to each patient's CT. Alignment was judged by eye on montages that show no infarct and no prediction (a pilot review, then a full review), together with automatic quality checks.
- **Analysis:** the current recipe's score was multiplied by alpha outside the territory (alpha 0.25, 0.5 or 0.75; 0.5 is the primary), and every recipe was scored at the same amount S. Patients where the prior could not be applied keep their unchanged score. Paired differences use a patient bootstrap. The pre-set bar was a mean Dice gain of at least 0.01 with guardrails.

**Ran:** `isles24_vessel_territory_r1e.ipynb` on a Colab CPU runtime. Its saved outputs are from the analyse stage (finished at 1,734 s). The registration stage ran earlier (run 20261024-200752-register); its saved cell outputs were overwritten by the analyse run.

**Status:** exploratory, development. A pass would have meant "worth further investigation", not a confirmed benefit.

## Result

From `outputs/vessel_territory_results.json` and `outputs/prior_comparisons.csv`:

- **The prior did not pass the bar.** Primary (territory prior, alpha 0.5, minus the current recipe, all 99 patients): mean Dice change +0.0003 (−0.0021 to +0.0022), pooled Dice change −0.0009 (−0.0041 to +0.0008); 22 better, 17 worse, 60 tied. The prior applied in 55 patients. Verdict: "DOES NOT PASS THE SCREENING BAR".
- **The other variants were also flat:** alpha 0.75 +0.0003, alpha 0.25 −0.0011, a whole-hemisphere prior +0.0003 (mean Dice changes, all 99).
- **On the 8-network ensemble** (40 patients of folds 0 and 1, secondary): mean Dice change −0.0019.
- **Why it could not help much** (diagnostics in the same file): in the patients with a territory, 86.6% of the in-region true infarct already lay inside the territory, and 85.9% of the infarct the current recipe missed was also inside it. So a restriction to the territory could mainly remove false alarms (15.9% of the current recipe's false alarms lay outside it); it cannot recover missed infarct inside it.
- **Assignment** (`outputs/occlusion_assignment_summary.json`): applicable in 59 of 99 patients; the rest were uncertain, posterior circulation, or had an empty annotation. Registration was available for 90 of 99 (4 automatic QC failures, 5 excluded on manual review).
- **A by-product:** the distance to the occlusion recomputed here had a median voxel AUC of 0.763 for infarct, while the saved tree feature was constant in most patients. That finding led to `studies/2026-10-24_distance-audit/`.

## Evidence that it ran

- **Cells 5 to 13 (execution counts 10 to 14)** have saved printed output: 99 patients and identities checked, the assignment counts, the pilot review read (7 of 8 reviewed patients judged aligned), registration available for 90 of 99, territories and priors for 99 of 99, and the end line "2285 checks passed, 0 warnings" at 1,734 s.
- `outputs/validation_summary.json` (stage analyse) records 59 checks, 2,285 passed and 0 failed.
- The two review files (`outputs/reviews/`) carry a registration fingerprint per patient, which the analyse stage checked against the stored registrations.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_vessel_territory_r1e.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/vessel_territory_results.json` | Primary result, verdict, rule, ensemble row and diagnostics |
| `outputs/prior_comparisons.csv` | Every prior variant against the current recipe, with intervals and size groups |
| `outputs/occlusion_assignment_summary.json` | Assignment counts by status, side and artery, and the rule |
| `outputs/validation_summary.json` | Every check of the analyse stage |
| `outputs/figures/fig1_prior_dice_change.png` | Dice change per patient for the primary prior |
| `outputs/prior_per_patient.csv` | Each recipe on each patient: applicability, Dice, lesion F1 |
| `outputs/ensemble40_per_patient.csv` | The same for the 8-network ensemble on 40 patients |
| `outputs/diagnostics_per_patient.csv` | Where each patient's true, found and missed infarct lies relative to the territory |
| `outputs/location_features.csv` | Share of true and predicted infarct in each atlas territory, per patient |
| `outputs/occlusion_assignment.csv`, `outputs/occlusion_components.csv` | The artery assignment per patient and per annotated piece |
| `outputs/registration_qc.csv` | Automatic registration quality measures per patient (register stage) |
| `outputs/pilot_selection.json` | The pilot patients and the rule that drew them |
| `outputs/pseudonym_key.csv` | Pseudonym to case ID and fold |
| `outputs/reviews/*.json` | The pilot and full alignment reviews, and the blank templates the notebook wrote for them |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the review montages (PDFs of patient images, one of 72.6 MB), the stored registrations, the atlas and template images, the share zip, and two earlier pilot runs that were superseded. The earlier notebook revision `isles24_vessel_territory_r1c` is listed in `INVENTORY.csv`.

The notebook's code names private Drive folders by path. These are paths only; nothing from those folders is in this repository. The review files and one check name in the validation summary name the reviewers.

In Drive the per-patient tables carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-VT-01 to C-VT-02 in `CLAIMS.csv`.

## Drive record (added 10 Dec 2026)

`drive-record/` holds 12 more files from this study's Drive folder (`Colab Notebooks`, `isles-pilot/vessel-territory-PRIVATE/`), copied as they were and kept in the same subfolders as on Drive. Some of the files that the notes above describe as left out, held back or kept in Drive are now here; archives, model weights, saved arrays and caches are still left out (see [held-privately.md](../../held-privately.md)). They were added so that every run of the study, including earlier, failed and smoke runs, can be followed. They include logs, run records, per-fold tables and, where present, picture panels of scan slices. The Result above rests on the files in the table; these extra files were checked for personal details and faces but were not all re-read for this summary.

| Subfolder | Files |
| --- | --- |
| `drive-record/colab-notebooks` | 1 |
| `drive-record/runs` | 11 |

File types: .json 5, .pdf 4, .csv 2, .ipynb 1.

1 notebook(s) had the signed-in Colab account name and user ID removed from cell metadata, as for the other notebook snapshots; code and outputs are unchanged.

`montage_all_PRIVATE.pdf` (72.6 MB, 297 pages) is split into two files, pages 1-150 and 151-297, to keep each file under 50 MB; the pages are unchanged.

Each file is listed in `MANIFEST.csv` with its Drive location and SHA-256, and in `INVENTORY.csv` at the top of the repository. Folder and file names ending in `_PRIVATE` are the working labels used on Drive; see [docs/DRIVE_RECORDS.md](../../docs/DRIVE_RECORDS.md).
