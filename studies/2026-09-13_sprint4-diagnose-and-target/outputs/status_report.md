# Status — sprint4-diagnose-and-target — session 20260913T200842Z
Elapsed 8.4 min

| Stage | State |
|---|---|
| preflight | completed |
| S0_correct | completed |
| S1_diagnose | completed |
| S2A_weighted | completed |
| S2B_smoothing | completed |
| S3_phenotype | completed |
| summary | completed |

## gates
```
{
 "S1_diagnose.gate_2A_inadequate_sampling": false,
 "S1_diagnose.preprocessing_repair_recommended": false,
 "S1_diagnose.summary": {
  "support": {
   "dev": {
    "mask_coverage_median": 0.980594759850079,
    "mask_ceiling_mean": 0.9643164475384971,
    "mask_ceiling_lt5_mean": 0.9339640208272735,
    "territory_coverage_median": 0.6232548498197837,
    "territory_ceiling_mean": 0.6350825504801753,
    "n": 69
   },
   "test": {
    "mask_coverage_median": 0.967162870557241,
    "mask_ceiling_mean": 0.9414785017763887,
    "mask_ceiling_lt5_mean": 0.9302494525159979,
    "territory_coverage_median": 0.5286086022651117,
    "territory_ceiling_mean": 0.6292781655414958,
    "n": 30
   }
  },
  "ranking_incumbent": {
   "dev": {
    "best_prefix_dice_mean": 0.2279500876026657,
    "dice_at_true_volume_mean": 0.20342388459237687,
    "best_prefix_dice_lt5_mean": 0.0490014331775348
   },
   "test": {
    "best_prefix_dice_mean": 0.2322992093472622,
    "dice_at_true_volume_mean": 0.21287710005469002,
    "best_prefix_dice_lt5_mean": 0.017177966928167962
   }
  },
  "sampling_dev": {
   "median_sampled_positives_all": 563.0,
   "median_sampled_positives_small": 112.0,
   "fraction_small_patients_below_min": 0.47619047619047616,
   "n_small": 21
  },
  "detection_incumbent": {
   "dev": {
    "truth_components": 641,
    "detected": 134,
    "false_positive_components": 5133
   },
   "test": {
    "truth_components": 334,
    "detected": 70,
    "false_positive_components": 2060
   }
  }
 }
}
```

## notes
- zero-prediction baseline median abs volume error on pseudo-test: 13.9 ml
- S0: sprint 3b comparisons corrected to difference-of-medians; aliases labelled; E4 status = schema unresolved, no treatment comparison performed
- S2A not run: S1 found lesion sampling adequate (gate closed)