# Sprint10 system acceptance run ? once only

1. Keep original Sprint8/Sprint9 runs and the original Sprint10 comparison folder unchanged.
2. On Drive create `MyDrive/isles-pilot/manual-step-d/sprint10-stepd-a9123b81e3ef32ee/` and upload `Sprint10.ipynb`, `manifest.json`, `SPEC.md` and `review.json` there.
3. The hash-bound split manifest and exclusion list must already be beside each other at `MyDrive/isles-pilot/sprint10-inputs-PRIVATE/`. They are not included in this package; never download or paste them into model context. If absent, stop and report the missing file.
4. Open this exact Drive notebook in Colab and use Run all, without adding or editing cells. Its fixed first cell mounts Drive. Use a CPU runtime. Autosaved outputs, execution counts and JSON formatting may change; the ordered code-cell sources must match the reviewed manifest.

5. Check existing paths: `feature-cache-2mm-v2`, `sprint8-seeds-features-PRIVATE/run-875c56c278`, `sprint9-unet-PRIVATE/run-0a60362503`, and original `sprint10-comparison-PRIVATE/compare-875c56c278-0a60362503`, all under `MyDrive/isles-pilot/`. All original required files must exist. Do not substitute a different run or recreate missing outputs.
6. Run all original notebook cells exactly once, unchanged. It preserves the baseline tables first, checks the private membership hashes/count, retains the99-case assertion and uses the existing comparison code. No25 final-evaluation or24 reserve patient data may be accessed. If a cell fails, stop and preserve its output. Only an `identity-refusal-*.json` from the pre-computation guard, with no return/start marker, can authorize re-emitting the unchanged package through `advance --identity-refusal PATH`. Any later or uncertain failure stays blocked; never delete a return directory or rerun it.
7. The final cell prints `sprint10-stepd-a9123b81e3ef32ee-return-PRIVATE.zip` inside the package's Drive directory. Download it, extract to the collection inbox shown by the driver, and tell the operator session collection is ready. Keep both original and new Drive output folders.

Predeclared acceptance: identical CSV row/column ordering, labels, counts and formatted confidence intervals. Unformatted numeric cells use absolute tolerance1e-10 plus relative tolerance1e-9. Original bootstrap remains seed0/2000 samples. Only the comparison output-directory prefix is normalized. New provenance/fingerprint and timestamp fields are expected metadata differences; they cannot excuse metric differences. Any other discrepancy blocks acceptance and is reported.

If dependencies are missing, report the missing package; do not change scientific code or silently substitute inputs. The return records actual dependency versions. This is an acceptance run, not a new efficacy claim.
