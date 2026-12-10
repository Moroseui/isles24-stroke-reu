# Synthetic integration test of the research-system training package (13 Oct 2026)

**Question:** Does the research system's training package install and run the real nnU-Net trainer end to end on a Colab A100 runtime, on synthetic data, before any patient training?

**How:** two runs of the package's integration check. Each installed the pinned software, ran the package's own unit tests, then ran the real nnU-Net trainer for a bounded time (600 s) on synthetic inputs with the frozen baseline plans (SHA-256 `532aa816…`, the plans in `studies/2026-10-11_frozen99-inputs/`), and wrote a gate record and an evidence package. No patient data was read (`patient_data` false in both gate records).

**Ran:** two launches on 13 Oct 2026, from Colab; no notebook for them was found in Drive, so none could be matched.
- `20261013-075905` (Drive folder `A1_multiwin`): 07:59:05 to 07:59:42 UTC.
- `20261013-080112` (Drive folder `A1_pnorm_v2`): 08:01:12 to 08:03:45 UTC.

**Status:** engineering check, synthetic data only. The first run failed; the second passed. Both records state `scientific_result_acceptance` false: a pass says the software works, not that any recipe is better.

## Result

- **First run failed.** `outputs/20261013-075905/PACKAGE_RESULT.json` has status FAIL with `RuntimeError: INTEGRATION_PACKAGE_CHILD_EXIT_1`; its gate record (`evidence/gate.json`) has status FAILED, return code 1, after 10.0 s. The evidence console log ends with `InputError: Ambiguous distribution: numpy`: the package's provenance check found more than one installed numpy. Its 2 unit tests had passed (`synthetic-tests-console.log`).
- **Second run passed.** `outputs/20261013-080112/PACKAGE_RESULT.json` has status PASS; its gate record (`evidence-package/gate.json`) has status PASS, return code 0, after 121.1 s, with `checkpoint_load_exercised` true in the native-trainer record. Its 6 unit tests passed.
- **Module identity.** The passing run's code module has SHA-256 `59363a58…`, the module named in every start record of the `A1_pnorm_v2` training run (`studies/2026-10-13_pnorm-v2-arm/`). The failing run's module was `a56878…`.

## Evidence that it ran

- **Result records** with start and finish times, gate records with return codes and durations, the installation, launcher and unit-test console logs, and (second run) `evidence.json` and a manifest listing each evidence file with its size and SHA-256.

## Files

| File | What it is |
| --- | --- |
| `outputs/<run>/PACKAGE_RESULT.json` | Overall result, module and plans SHA-256, times, error or native-trainer summary |
| `outputs/<run>/PRESERVED.json` | The files the run kept, each with its size and SHA-256 |
| `outputs/<run>/*-console.log`, `preinstalled-torch-constraints.txt` | Installation, launcher and unit-test console output |
| `outputs/20261013-075905/evidence/`, `outputs/20261013-080112/evidence-package/` | Gate record, manifest, console log; for the second run also `evidence.json` and its copy of the plans |
| `outputs/20261013-075905/plans.json` | The plans file the first run used (same SHA-256 as the frozen baseline plans) |
| `MANIFEST.csv` | Each file's source in Drive, size and SHA-256, before and after any change |

Left out: the second run's `execution.py` (code) and `native.pth` (an 814 MB synthetic checkpoint), both listed in the gate manifest and in `INVENTORY.csv`.

In Drive the result files of each run sit directly in the run folder and the evidence folder sits one level down under `result/`; here the `result/` level is dropped (MANIFEST.csv gives each file's full Drive path).

## Claims

C-PINT-01 in `CLAIMS.csv`.
