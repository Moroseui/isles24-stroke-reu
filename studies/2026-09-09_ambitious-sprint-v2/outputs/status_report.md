# Status — ambitious-sprint-v2 (full) — session 20260909T053021Z
Elapsed 147.5 min. Deadline enforced: False.

| Stage | State |
|---|---|
| preflight | completed |
| acquisition | completed |
| extraction | completed |
| feature_cache | completed |
| cross_validation | completed |
| final_m1 | completed |
| final_m2 | completed |
| analysis | completed |
| outcome_model | completed |
| summary | completed |

## cohort
```
{
 "planned_dev": 69,
 "planned_test": 30,
 "folds": 5,
 "cached_dev": 69,
 "cached_test": 30,
 "cache_failures": [],
 "excluded_after_feature_failure": []
}
```

## results
```
{
 "pseudo_test_m1_dice": {
  "n": 30,
  "mean": 0.17320763120993002,
  "median": 0.1189654321305193,
  "ci95": [
   0.1094810459359342,
   0.24543537588823974
  ]
 },
 "pseudo_test_m2_dice": {
  "n": 30,
  "mean": 0.14656291020596987,
  "median": 0.0607148408741119,
  "ci95": [
   0.08395878091464964,
   0.217220853818593
  ]
 },
 "pseudo_test_m1_abs_vol_err_ml": {
  "n": 30,
  "mean": 36.133333333333326,
  "median": 32.504000000000005,
  "ci95": [
   27.546026666666666,
   45.80477333333333
  ]
 },
 "pseudo_test_m2_abs_vol_err_ml": {
  "n": 30,
  "mean": 21.028800000000004,
  "median": 9.968,
  "ci95": [
   10.918953333333333,
   34.36275999999999
  ]
 },
 "pseudo_test_lesion_fraction_inside_feature_mask": {
  "n": 30,
  "mean": 0.9025273291939963,
  "median": 0.967162870557241,
  "ci95": [
   0.8457571791951923,
   0.9477964737427724
  ]
 },
 "pseudo_test_m1_penumbra_auc_mean": 0.7037430641988264
}
```

## notes
- outcome labels for census cases were read into memory during the schema check (exposure recorded)