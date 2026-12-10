# Hard-case review CPU notebook r1c (20261102-004800)

Checks: 236 passed, 0 failed (before the export's privacy checks). Warnings: 0.

Post hoc exploratory review of development patients. Sheets and the unblinding key stay in this PRIVATE folder; nothing here changes a frozen result.

- Section H0 inputs, shared-hard set and comparison set: completed
- Section H1 image sheets (blind and unblinded): completed
- Section H2 review pack: completed
- followup run: 20261101-233757
- predictability run: 20261101-193936

## Selection

- rule_shared_hard: bottom quarter of mean Dice at S_TD for at least four of the five single models, on the r1b lesion cohort (true volume > 0)
- rule_comparison: hard cases in increasing true volume; each takes the unused non-hard lesion patient nearest in log true volume; ties by pseudonym
- pairs: 17
- median_true_ml_hard: 1.408
- median_true_ml_comparison: 3.336
- pair_volume_ratio_larger_over_smaller: {'median': 2.3693181818181817, 'max': 7.357142857142858, 'pairs_within_1.25x': 7, 'pairs_within_1.5x': 8}
- matching_note: nearest-volume matching reduces size imbalance; it does not guarantee that size is controlled
- blind_order: random permutation with a private seed stored only with the unblinding key; review IDs R01 onward carry no group information

## Sheets

- {'patients': 34, 'slices_per_sheet': {3: 5, 4: 28, 2: 1}, 'montages': 34, 'zooms': 34, 'images_not_on_drive': {}, 'occlusion_mask': {'present': 32, 'file present, mask empty': 2}}
- Give judges only `for_reviewers/` (blind sheets, montages, instructions, rating form). `after_ratings_PRIVATE/` holds the unblinded sheets, slide zooms, the review-ID list and the key; open it only after every judge's blind ratings.

## Next

- Each judge rates the blind sheets, then the ratings are unblinded and summarised with per-question denominators.
