# Predictability CPU notebook r1b (20261101-193936)

Checks: 2715 passed, 0 failed. Warnings: 0.

Post hoc exploratory development analysis. S_TD (repaired tree) primary; S comparison.

- Section P0 inventory, gates and Step 0 tables: completed
- Section P1 per-patient rows and factors: completed
- Section A1 shared versus model-specific difficulty: completed
- Section A2 amount versus placement: completed
- Section A3 patient factors: completed
- Section A4 influence summaries: completed
- Section F targeted fingerprint pass: skipped (RUN_FINGERPRINTS is False; run it separately if wanted)
- Step 0 tables reproduced from winddown run 20261101-081806

## A1 shared difficulty (variance shares of per-patient Dice)

- 99-patient panel (single models) | S_TD | all patients: n 99, patient 0.928, model 0.006; bottom quarter for all-but-one model 0.172 (independent-ranking illustration 0.017)
- 99-patient panel (single models) | S_TD | lesion patients only: n 98, patient 0.927, model 0.007; bottom quarter for all-but-one model 0.173 (independent-ranking illustration 0.017)
- 99-patient panel (single models) | S | all patients: n 99, patient 0.922, model 0.007; bottom quarter for all-but-one model 0.162 (independent-ranking illustration 0.016)
- 99-patient panel (single models) | S | lesion patients only: n 98, patient 0.921, model 0.007; bottom quarter for all-but-one model 0.153 (independent-ranking illustration 0.017)
- 40-patient E6 panel (six members) | S_TD | all patients: n 40, patient 0.94, model 0.002; bottom quarter for all-but-one model 0.15 (independent-ranking illustration 0.005)
- 40-patient E6 panel (six members) | S_TD | lesion patients only: n 40, patient 0.94, model 0.002; bottom quarter for all-but-one model 0.15 (independent-ranking illustration 0.004)
- 40-patient E6 panel (six members) | S | all patients: n 40, patient 0.926, model 0.001; bottom quarter for all-but-one model 0.125 (independent-ranking illustration 0.005)
- 40-patient E6 panel (six members) | S | lesion patients only: n 40, patient 0.926, model 0.001; bottom quarter for all-but-one model 0.125 (independent-ranking illustration 0.005)

## A2 amount versus placement (lesion patients; S_TD)

- A1 (40-patient panel): mean Dice 0.238; mean loss from amount 0.371, mask coverage 0.023, placement 0.367; main limit amount/coverage/placement 0.45/0.0/0.55
- E6 (40-patient panel): mean Dice 0.277; mean loss from amount 0.371, mask coverage 0.023, placement 0.328; main limit amount/coverage/placement 0.475/0.0/0.525
- A1 (99-patient panel): mean Dice 0.243; mean loss from amount 0.411, mask coverage 0.023, placement 0.323; main limit amount/coverage/placement 0.561/0.01/0.429
- mean(tree_TD, A1) (99-patient panel): mean Dice 0.257; mean loss from amount 0.411, mask coverage 0.023, placement 0.308; main limit amount/coverage/placement 0.561/0.01/0.429
- Shared amount S: median signed error 1.5 ml, Spearman K vs N 0.53
- Shared amount S_TD: median signed error 1.5 ml, Spearman K vs N 0.53
- S_TD minus S: median -0.14 ml

## Clinical parsing (per field: header found, raw present, parsed, parse failures, missing)

- center: {'header_found': 99, 'raw_present': 98, 'parsed': 98, 'parse_failures': 0, 'missing': 1}
- age: {'header_found': 99, 'raw_present': 99, 'parsed': 99, 'parse_failures': 0, 'missing': 0}
- nihss: {'header_found': 99, 'raw_present': 97, 'parsed': 97, 'parse_failures': 0, 'missing': 2}
- mrs_pre: {'header_found': 99, 'raw_present': 62, 'parsed': 62, 'parse_failures': 0, 'missing': 37}
- wake_up: {'header_found': 99, 'raw_present': 98, 'parsed': 98, 'parse_failures': 0, 'missing': 1}
- onset_to_door: {'header_found': 99, 'raw_present': 0, 'parsed': 0, 'parse_failures': 0, 'missing': 99}
- door_to_imaging: {'header_found': 99, 'raw_present': 0, 'parsed': 0, 'parse_failures': 0, 'missing': 99}
- tici: {'header_found': 99, 'raw_present': 68, 'parsed': 68, 'parse_failures': 0, 'missing': 31}
- Perfusion coverage: {'field_used': None, 'cache_metadata_keys_mentioning_cover': [], 'status': 'not available: no explicitly identified coverage field with known units'}

## A3 factors

- Eligible: ['core_ml', 'tmax6_ml', 'mismatch_ml', 'age', 'nihss', 'true_ml', 'lesion_pieces', 'center']
- Not eligible: ['onset_to_imaging_min', 'perfusion_coverage', 'occlusion_annotated', 'reperfusion']
- Reperfusion: {'kind': 'retrospective (treatment)', 'groups': {'successful (2b-3)': 68}, 'missing': 30, 'eligible': False, 'note': 'compared only if both the successful and the unsuccessful group have at least 10 patients; otherwise counts and eligibility only'}
- Joint model: {'status': 'fitted', 'factors': ['log_true_ml', 'core_ml', 'tmax6_ml'], 'n': 98, 'r2': 0.4680089498312211}

## A4 influence (leave one patient out)

- mean(TD, A1) at S_TD minus mean(tree, A1) at S (99): +0.0052 [-0.0005, 0.0116]; max change 0.0011
- E6 minus A1 at S_TD (40): +0.0388 [0.0169, 0.0659]; max change 0.0085
- E6 minus A1 at S (40): +0.0449 [0.0182, 0.0767]; max change 0.0087
- A1 fold 0 mean at S_TD: +0.1982 [0.1088, 0.3005]; max change 0.0250
- A1 fold 1 mean at S_TD: +0.2787 [0.1791, 0.3785]; max change 0.0218
- A1 fold 2 mean at S_TD: +0.3289 [0.216, 0.4506]; max change 0.0224
- A1 fold 3 mean at S_TD: +0.1791 [0.0958, 0.2706]; max change 0.0221
- A1 fold 4 mean at S_TD: +0.2144 [0.1223, 0.3146]; max change 0.0232
- mean(tree_TD, A1) fold 0 mean at S_TD: +0.2194 [0.1284, 0.3215]; max change 0.0239
- mean(tree_TD, A1) fold 1 mean at S_TD: +0.2972 [0.1885, 0.4045]; max change 0.0201
- mean(tree_TD, A1) fold 2 mean at S_TD: +0.3393 [0.2302, 0.4575]; max change 0.0209
- mean(tree_TD, A1) fold 3 mean at S_TD: +0.1955 [0.1056, 0.2937]; max change 0.0234
- mean(tree_TD, A1) fold 4 mean at S_TD: +0.2200 [0.1228, 0.3296]; max change 0.0236

## Reading notes

- Patients being difficult for all these models does not establish that their outcomes are inherently unpredictable.
- The maximum possible Dice describes constraints imposed by the chosen amount and the eligible mask, not the best performance a future model could achieve.
- Descriptive and explanatory only. Nothing here changes a frozen result.
