# Status — sprint5-learned-context-r1 — session 20260913T205846Z
Elapsed 11.9 min

| Stage | State |
|---|---|
| preflight | completed |
| S0_repairs | completed |
| S1_smoothing_eval | completed |
| S2_weighted | completed — NOT_RUN_GATE_CLOSED (replayed sampling did not meet the declared criterion) |
| S3_cnn | completed |
| summary | completed |

## gates
```
{
 "S0_repairs.gate_weighted_open": false,
 "S0_repairs.sampling": {
  "n_small_lesion_dev_patients": 21,
  "median_positives_per_fold_small": 102.5,
  "fraction_small_below_min": 0.47619047619047616,
  "median_positives_per_fold_all": 523.5
 }
}
```

## notes
- torch capability: usable
- S0: sprint-4 weighted stage relabelled NOT_RUN_GATE_CLOSED; replayed real training draws; subset zero baseline recorded; ceiling wording corrected