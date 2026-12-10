# Frozen baseline inputs for the research-system runs (11 Oct 2026)

**Question:** Which baseline plans and patient splits did the research-system training runs of 11 to 16 Oct read as their fixed starting point?

**How:** the research system (an automated experiment loop) copied two records from the earlier A1 nnU-Net run into a frozen folder: the nnU-Net plans file and the hand-off record that names the recipe, the 99 development patients and their five splits. Later runs check these files by SHA-256 before training.

**Ran:** no notebook. The folder holds copies only; the hand-off record itself was written on 26 Sep 2026 (its `utc` field) by the A1 run, and the copies were written to Drive on 11 Oct 2026. No notebook could be matched to the copying step.

**Status:** record, development. Nothing was trained or scored here.

## Result

- **Recipe:** `outputs/baseline/handoff.json` names arm `A1_ct_maps_cta`, fingerprint `92a75bb3d6`, plans digest `46838066a978`, nnU-Net 2.8.1 with planner `nnUNetPlannerResEncM`, plans `nnUNetResEncUNetMPlans`, six channels (`ncct`, `cbf`, `cbv`, `mtt`, `tmax`, `cta`) with fixed windows (for example `ncct` 0 to 80, `cta` 0 to 90).
- **Patients:** `handoff.json` lists 99 development patients in 5 splits, with 20, 20, 20, 20 and 19 patients held out per split.
- **Plans file:** `outputs/baseline/plans.json` has SHA-256 `532aa816…`. The same SHA-256 appears as `baseline_plans_sha256` in the start records of `studies/2026-10-12_pnormct-arm/` and `studies/2026-10-13_pnorm-v2-arm/`, and as `plans_sha256` in both results of `studies/2026-10-13_private-integration/`.
- The plans digest `46838066a978` is the one the Sprint 13b screen notebook prints for the Sprint 12 A1 baseline (`studies/2026-10-16_sprint13b-screen/`).

## Evidence that it ran

- These are records, not a run. The hand-off record carries its own write time (26 Sep 2026, 05:42 UTC). The later runs that cite the plans SHA-256 show that these exact bytes were used.

## Files

| File | What it is |
| --- | --- |
| `outputs/baseline/plans.json` | The nnU-Net ResEncM plans of the A1 baseline run |
| `outputs/baseline/handoff.json` | Recipe, channels, windows, the 99 development patients and their 5 splits |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: nothing; the folder holds these two files only.

`handoff.json` lists case IDs, which are the dataset's own public IDs. It is derived from ISLES'24 and shared under CC BY-NC-SA 4.0; see `data/NOTICE.md`.

## Claims

C-FRZ-01 in `CLAIMS.csv`.
