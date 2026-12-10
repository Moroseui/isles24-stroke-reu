# Wind-down CPU notebook r3b (20261101-081806)

Checks: 2054 passed, 0 failed. Warnings: 0.

## Part A: inventory

- files: 21963
- gb: 885.86
- by_access: {'dev': 18831, 'test': 1845, 'mirror': 1287}
- hashed: 2564
- bound: 27
- hash_found_elsewhere: 0
- unreadable: 0
- not_hashed_time: 16266
- size_only_cap: 1
- skipped_folders: 2
- hash_test_material: False

## Part B: Step 0 (development folds 0-1 are selection-informed)

- Section B0 module and inventory: completed
- Section B5 training inputs: completed
- Section B4 provenance: completed
- Section B1-B3 gates, baselines and subsets: completed
- Historical gates: fold tables {'reproduced': 15}; S-own valid True
- Pair and E5 checks: {'A1+A1b': "exact against rehearsal recipe 'mean(A1, A1b)'", 'A1+A1b+A1_multiwin+A1_histeq+A1_bigspec': 'no saved per-patient counts found (weaker check only)'}; mean(A1, A1b) unrounded 0.2617
- Provenance exclusions (known mismatches stop the affected comparisons): {'known_mismatches': [], 'folds_left_out_of_all_rows': [], 'folds_left_out_of_member_subsets': []}
- Primary amount: S_TD (repaired tree); the original tree's S is the comparison (and the amount behind every historical gate)
- Repaired tree, all 99 (rounded checks against the 24 Oct record): tree_TD_at_S 0.2203, mean_TD_A1_at_S 0.2561, mean_TD_A1_at_S_TD_minus_mean_tree_A1_at_S 0.0052, median_S_TD_over_S 0.9942
- [S_TD] A1 + A1b ranks 7 of 15 member pairs: 0.262 (mixed pairs 0.246 to 0.280, median 0.260)
- [S_TD] Growth by size (mean over subsets [min, max]): k=1 0.248 [0.234, 0.261]; k=2 0.260 [0.246, 0.280]; k=3 0.265 [0.250, 0.280]; k=4 0.270 [0.257, 0.280]; k=5 0.274 [0.264, 0.278]; k=6 0.277 [0.277, 0.277]
- [S_TD] Mask agreement: A1 vs A1b 0.576; mixed pairs 0.454 to 0.570
- [S_TD] Baselines, all 99: A1 0.240, mean(tree, A1) 0.248, mean(tree_TD, A1) 0.255, tree 0.206, tree_TD 0.220
- [S] A1 + A1b ranks 10 of 15 member pairs: 0.262 (mixed pairs 0.247 to 0.279, median 0.263)
- [S] Growth by size (mean over subsets [min, max]): k=1 0.251 [0.239, 0.260]; k=2 0.264 [0.247, 0.279]; k=3 0.271 [0.257, 0.287]; k=4 0.276 [0.265, 0.287]; k=5 0.281 [0.271, 0.285]; k=6 0.284 [0.284, 0.284]
- [S] Mask agreement: A1 vs A1b 0.575; mixed pairs 0.450 to 0.566
- [S] Baselines, all 99: A1 0.241, mean(tree, A1) 0.249, mean(tree_TD, A1) 0.256, tree 0.207, tree_TD 0.220
- A1 per fold at S: fold 0 0.199, fold 1 0.279, fold 2 0.333, fold 3 0.175, fold 4 0.218
- Provenance A1 fold 3: validation files {'verified': 6, 'mismatch': 0, 'unverified (no historical hash)': 55}; checkpoint vs fold-transfer record True
- Provenance A1b fold 1: validation files {'verified': 6, 'mismatch': 0, 'unverified (no historical hash)': 55}; checkpoint vs fold-transfer record True
- Training inputs: {'all_development_inputs_present': True, 'preprocessed': 'none found by name: the training notebooks build the nnU-Net dataset from the source mirror at the start of each run (about 1 h per arm in the screens)'}

Descriptive only. Nothing here decides membership or replaces any frozen result.
