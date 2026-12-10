# Preservation fingerprints r1b (20261102-050540)

Checks: 1 passed, 0 failed. Warnings: 0.

- Section A inventory and inclusion rules: completed
- Section B resumable hashing: completed
- Section C coverage summary: completed

## listing

```
{
 "entries": 23035,
 "by_reason": {
  "per-patient file (images, caches, predictions): size only": 13782,
  "selected for hashing": 6069,
  "test material: size and date only, never opened": 1845,
  "source mirror (public dataset copy): size only": 1287,
  "file type outside the inclusion list: size only": 50,
  "locked or reserve folder: skipped, contents not listed": 2
 },
 "listed_bytes_gb": 890.03
}
```

## hashing

```
{
 "selected": 6069,
 "already_done": 5352,
 "hashed_this_run": 716,
 "errors_this_run": 1,
 "stopped": "all selected files done"
}
```

## coverage

```
{
 "by_tier_and_state": [
  {
   "tier": "1 notebooks, plans, receipts, manifests, notes",
   "state": "fingerprinted",
   "files": 3086,
   "gb": 0.19
  },
  {
   "tier": "1 notebooks, plans, receipts, manifests, notes",
   "state": "not yet fingerprinted",
   "files": 1,
   "gb": 0.0
  },
  {
   "tier": "2 results tables, bundles, documents, figures",
   "state": "fingerprinted",
   "files": 1887,
   "gb": 0.78
  },
  {
   "tier": "3 saved scores and fitted models",
   "state": "fingerprinted",
   "files": 240,
   "gb": 1.41
  },
  {
   "tier": "4 network checkpoints",
   "state": "fingerprinted",
   "files": 855,
   "gb": 700.83
  }
 ],
 "identical_content_groups": 416,
 "files_in_identical_groups": 1224
}
```

Fingerprints are not a backup. The cumulative file is preservation-PRIVATE/fingerprints_PRIVATE.csv; rerunning this notebook resumes where it stopped.
