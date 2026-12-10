# Which development patients are hard for every model, and why (1 Nov 2026)

**Question:** When the infarct-prediction models score badly on a patient, is that patient hard for all of them (a property of the patient) or only for some models? And is the loss mainly from marking the wrong amount of tissue, or from putting it in the wrong place?

**How:** the 99 development patients were scored again for the single models (A1, A0, A1 with perfusion normalisation, the tree and the distance-repaired tree "tree_TD") and their averages with A1, and, on the 40 patients of folds 0 and 1, for the six members of E6. Every recipe marks the same amount per patient. The primary amount is S_TD, the shared amount computed with the distance-repaired tree; the original shared amount S is the comparison, and the true infarct volume is a diagnostic only. Before any analysis, each re-scored row had to equal earlier saved development tables exactly. The analyses:
- **A1:** how much of the spread in per-patient Dice is due to the patient and how much to the model (a variance split).
- **A2:** each patient's loss (1 − Dice) split into three parts: the amount marked, the part of the infarct lying outside the region the models may mark ("mask coverage"), and placement.
- **A3:** a short, fixed list of patient factors (admission volumes, age, NIHSS score, centre, and the true volume and number of lesion pieces, which are only known at follow-up) compared with patient difficulty.
- **A4:** leave-one-patient-out influence on the key differences.

A targeted "fingerprint" pass was switched off in this run.

**Ran:** `isles24_predictability_cpu_r1b.ipynb` on a Colab CPU runtime, about 45 minutes (run cell elapsed time 2,709 s), run folder `20261101-193936`.

**Status:** post hoc, exploratory, development patients only. No test or reserve patient was read; nothing was trained.

## Result

Variance split of per-patient Dice, at S_TD, all patients (`outputs/A1_shared_difficulty.json`, `outputs/summary.md`):

| Panel | Patients | Patient share | Model share |
| --- | --- | --- | --- |
| 99-patient panel, single models | 99 | 0.928 | 0.006 |
| 40-patient panel, six E6 members | 40 | 0.94 | 0.002 |

- **Difficulty is shared.** Almost all of the spread is between patients, not between models. In the 99-patient panel, 0.172 of patients were in the bottom quarter for all models but at most one; if the models ranked patients independently, the illustration value would be 0.017.
- **Amount and placement both matter** (`outputs/A2_loss_decomposition.csv`, S_TD, patients with an infarct). For A1 on the 99-patient panel (98 patients with an infarct): mean Dice 0.243; mean loss from amount 0.411, from mask coverage 0.023, from placement 0.323. The amount was the largest loss for 0.561 of patients.
- **Marking the true amount helps but does not fix it** (`outputs/A2_dice_by_amount_incl_true_volume.csv`): A1's mean Dice on the 99 patients was 0.243 at S_TD and 0.288 at the true volume.
- **Small infarcts are hard** (`outputs/A3_joint_model.json`): a joint model of patient difficulty on log true volume, core volume and Tmax>6 s volume had R² 0.468 (98 patients). True volume is follow-up information, so this explains difficulty; it does not predict it.
- **No single patient drives the E6 lead** (`outputs/A4_influence.json`): E6 minus A1 at S_TD on the 40 patients was +0.0388 (95% 0.0169 to 0.0659); leaving out any one patient changed it by at most 0.0085.

The notebook's own reading note applies: a patient being hard for all these models does not show that the patient's infarct is inherently unpredictable, and the maximum possible Dice describes limits set by the chosen amount and mask, not the best a future model could do.

## Evidence that it ran

- **Cell 7 (run):** its saved printed output shows the code SHA-256 (`bf682f16…`), the inventory of fold models, progress through the 99 patients, "reproduction checks passed", one line per section, and the end line: 2,741 checks passed, 0 failed, 0 warnings.
- **Receipt:** `outputs/predictability_receipt.json` names the notebook (`predictability-cpu-r1b`), the run stamp `20261101-193936` and the same code SHA-256. It records 2,715 passed checks and 0 failed; the printed end line counts 2,741. The difference is unexplained here (the receipt may have been written before the last checks); see the batch notes. The printed total and the receipt's total are recorded as two separate observations; neither is read as confirming that every check ran. The reported numbers come from the output files, not from these counts.
- Cell 3 connects Drive; cell 5 only writes the code file.

## Files

| File | What it is |
| --- | --- |
| `notebook/isles24_predictability_cpu_r1b.ipynb` | The notebook as it ran (account details removed; see MANIFEST.csv) |
| `outputs/summary.md` | The run's own summary of every section |
| `outputs/predictability_receipt.json` | Checks, code SHA-256 and results of the run |
| `outputs/A1_shared_difficulty.json`, `A1_spearman_99.csv`, `A1_spearman_40.csv` | Variance split and rank correlations between models |
| `outputs/A2_amount.json`, `A2_loss_decomposition.csv`, `A2_dice_by_amount_incl_true_volume.csv` | Amount errors, loss split and Dice at each amount |
| `outputs/A3_factors.csv`, `A3_eligibility.json`, `A3_joint_model.json`, `P1_clinical_parsing.json` | Patient factors against difficulty, which factors qualified, the joint model, and how each clinical field parsed |
| `outputs/A4_influence.json` | Leave-one-patient-out influence |
| `outputs/predictability_rows.csv` | Each recipe, amount and development patient: voxels marked, true positives, Dice |
| `outputs/A2_amount_placement.csv` | The same rows with the loss split per patient |
| `outputs/patient_factors.csv` | Each development patient's admission and follow-up factors as parsed |
| `outputs/A1_largest_residuals.csv`, `A4_top_influence.csv` | Patients with the largest model-specific residuals and largest influence |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: `predictability_bundle.zip` (archives are not admitted; it was not opened). `P1_clinical_parsing.json` lists the names of the dataset's outcome columns but holds none of their values; no recovery result is used or included here.

In Drive the per-patient tables carry `_PRIVATE` in their names; the names here drop it. The case IDs are the dataset's own public IDs; `dev_patient` codes are the project's development labels. Per-patient tables are derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-PRED-01 to C-PRED-04 in `CLAIMS.csv`.
