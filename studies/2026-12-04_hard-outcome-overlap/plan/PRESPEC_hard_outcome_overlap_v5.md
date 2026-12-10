# Pre-stated rule: do the shared-hard infarct patients overlap with the outcome model's errors? (v5, 4 Dec 2026)

**Status:** v5 amends v4 (`PRESPEC_hard_outcome_overlap_v4.md`, SHA-256 2a75c956b450031ea07656ef24637025587701d34cc744b963b58ffb03d7be49) after ChatGPT's review of the r4 notebooks: earlier attempts are listed without being opened, the approved preflight note is checked more strictly, and the completion record is checked before it is written as well as after. v4 amended v3 (`PRESPEC_hard_outcome_overlap_v3.md`, SHA-256 7359168d9b3efe7e13d3dc6bc536eb06bf96c6339f9c07f11a42fe6353bbdb5f) after ChatGPT's review of the r3 notebooks. v3 amended v2 (`PRESPEC_hard_outcome_overlap_v2.md`, SHA-256 e25e07651349db128f9fe4ef5f8404dbf6900375c431f598aaf324b4566e0cb0), which amended v1 (`PRESPEC_hard_outcome_overlap_v1.md`, SHA-256 014b468d29a863dbf0285ecc37a057cc5471ff288c8c9db172516a410676d490). None of v1 to v5 has been run on real data: no real input has been joined, and no result exists. The question, the patients, the shared-hard rule, the primary measure (called the Brier loss from v3 on; it is the same per-patient quantity), the bootstrap, the seed and the reading classes are **unchanged** from v1. v4 removed the share candidate and its release check (nothing from this check is prepared for release). What changed in each version is listed at the end. This is a **post hoc, exploratory** check on development patients. It is not a test and changes no reported result, and it is not on the path to rendering the report.

**Asked by:** Partho, in the 3 Dec walkthrough: whether the patients who made infarct prediction hard were also the ones who made outcome prediction hard.

**Who runs it, in two steps:** Partho, in private CPU notebooks, only after this rule and the notebooks have been reviewed, and only with Partho's yes for each step.
1. **Metadata preflight** (`isles24_hard_outcome_overlap_preflight_r5_PRIVATE.ipynb`): the same code and the same Drive API requests as the full check, but it reads only Drive's records of the seven inputs, opens none of them, and makes no attempt folder. It has two kinds of access, kept apart (v4):
   - **The inputs:** through the Drive API, file records only (`files.get` and `revisions.list`), with read-only metadata access requested (`drive.metadata.readonly`). Colab may grant wider access than requested; the code calls nothing else.
   - **The note:** Google Drive is mounted only so that the notebook can write its one note, `hard-outcome-overlap-PRIVATE/preflight-<time>.json`, which holds file records only (no patient data) and awaits review.
2. **Full check** (`isles24_hard_outcome_overlap_cpu_r5_PRIVATE.ipynb`), only after all three of these (v4):
   - the real preflight note has been reviewed: the exact build (this code's own SHA-256, which must be known) and mode, both Drive API methods called, all seven inputs each with a record of the expected form, no file opened, the observed checksums, and "all anchors passed" (v5 tightened);
   - the note's SHA-256 has been entered in the full check's setting `APPROVED_PREFLIGHT_SHA256`; the full check refuses to start without a note with that SHA-256 and those contents, before it makes any folder or opens any file;
   - Partho has said yes to the full check, separately from the preflight.
   The full check then repeats the metadata check, and stops if any input's fresh Drive record differs from the approved note. The same reviewed note may start a later attempt, but only with Partho's fresh yes for that attempt; each attempt's receipt records the note's SHA-256 and the attempt's own name, and nothing retries on its own (v5).

Claude wrote the rule and the notebooks and tested them on made-up data only.

## What this check measures, and what it does not

It compares the mean per-patient Brier loss of O3's saved held-out predictions between development patients whom at least four of the five single infarct models found hard (the shared-hard patients) and the other development patients. It is **not** an overlap of two lists of hard patients, it does **not** show a mechanism, and it does **not** explain any difference in O3's accuracy between development and test patients. The clinical model used no imaging; a pattern could reflect shared characteristics, outcome mix, selection or chance.

## Patients (unchanged)

- **Development patients only:** the 99 development patients of Sprint 8's split.
- **Analysed set:** development patients who have both a three-month mRS (the outcome model's 85) and a shared-hard/other label (the 98 with a reference infarct).

## Inputs and how each is bound to its original run (v2; anchors and order revised in v3)

The three earlier runs did not record a digest of their per-patient files, so a digest computed today would prove nothing. Instead each input is bound to Drive's own record of the version the original run wrote. On 3 Dec, Claude read Drive's metadata (not the contents) for each file: its file ID, folder, size, modification time and revision history. Every file has **one stored version**, written inside its run's own time window, and none has changed since. The three aggregate receipts are also pinned by SHA-256, taken from copies made before this review (the predictability receipt and outcome summary on 30 Nov; the follow-up receipt on 3 Dec), whose sizes match Drive's single stored version.

**The version anchors the notebook enforces (v3; v4 tightened):** for every input, the file ID, its name, its run folder, not in the bin, exactly one stored version whose revision ID is the pinned one and is also Drive's head revision, the file's modification time, the size, and Drive's MD5 checksum, against which the bytes read are checked; and the three SHA-256 pins above. From v4, every field of Drive's record must be present, and "not in the bin" needs Drive's explicit answer that the file is not in the bin: a missing field stops the check.

**When an anchor differs (v4).** A revision time that differs is recorded and is never on its own a reason to repin. A missing field, or a difference in any other anchor, is a stop: the check is held until the reason is understood, and no pin is changed to match what is current.

**Removed in v3, with the evidence:** v2 also required Drive's revision time to equal a pinned value. Two Drive readers disagree about that one field for the same revision ID. For all seven inputs, Claude's reader (3 Dec, after the review) gives the pinned revision times (for example 20:23:46.545 for the predictability rows), and ChatGPT's reader gives the file's modification time, 6 to 10 seconds earlier (20:23:40.397). Both readers agree on the revision ID, the file time and the size. Since the revision ID already names the version, the revision time adds nothing, and the notebook's own reader might give either value. The notebook therefore records which value it sees and does not require it. No pin was changed to match what is current.

**Order (v3; v4 added the approval):** the full check first finds the approved preflight note (refusing to start without it), then checks Drive's record of all seven inputs before it opens any of them and compares each with the approved note, then opens the roster first and validates it, and only then opens the other six. The metadata preflight (step 1 above) runs exactly the metadata stage and stops.

**Limits of the binding (stated in v3):**
- A matching revision and checksum attest to **these saved files**, as the original runs wrote them. They do not show that the original runs assigned every value to the right patient.
- **A full same-fold exchange cannot be caught by the content checks.** If two development patients in the same fold with the same truth count had exchanged every per-patient value before the files were saved, every recorded aggregate would be unchanged. Only the binding to the saved version guards against a change after saving; nothing here can detect an error made when the files were written.
- The receipts and the reproduced aggregates are **corroboration, not proof of membership**: they show that the files agree with what the earlier runs recorded, not which patient each row belongs to.

| Input | Run folder | Size (bytes) | Drive: written, and not changed since |
|---|---|---|---|
| Predictability rows (per-row Dice) | predictability-PRIVATE/20261101-193936 | 223,377 | 1 Nov, 20:23 UTC (run folder made 19:39) |
| Predictability factors (per patient) | same | 11,097 | 1 Nov, 20:23 UTC |
| Predictability receipt (aggregates) | same, export/ | 12,838 | 1 Nov, 20:24 UTC |
| Follow-up receipt (aggregates) | predictability-followup-PRIVATE/20261101-233757, export/ | 10,467 | 2 Nov, 00:15 UTC (run folder made 1 Nov, 23:38) |
| Outcome per-patient predictions | outcome-prediction-PRIVATE/20261016-175818 | 52,567 | 16 Oct, 18:44 UTC (run folder made 17:58) |
| Outcome summary (aggregates) | same, export_aggregates_only/ | 172,873 | 16 Oct, 18:44 UTC |
| Development roster (Sprint 8 run manifest) | sprint8-seeds-features-PRIVATE/run-875c56c278 | 14,808 | 22 Sep, 06:18 UTC (run folder made 06:18) |

**Development roster, pinned independently:** the Sprint 8 run manifest lists the 99 development patients, and the run's name (`875c56c278`) is the first 10 characters of the SHA-256 of the manifest's configuration, which includes that list. The notebook recomputes it. The outcome run took its cohort from the same Sprint 8 run.

**Recorded aggregates the notebook must reproduce before it joins anything** (all from the pinned receipts):

- Predictability receipt: the per-fold mean Dice at S_TD for A1 and for mean(tree_TD, A1), 10 values recorded to 4 decimals. These tie each patient's Dice to the fold they were held out in.
- Follow-up receipt: the shared-hard count (17 of 98), its split by infarct size, the size-group counts of all 98, and the shared-hard and other medians of five per-patient factors (reference volume, lesion pieces, share outside the mask, core-rule volume, Tmax > 6 s volume). No trusted record lists the shared-hard patients themselves. Matching medians corroborate that the recomputed group agrees with the earlier record; they cannot prove it is the same 17 people.
- Outcome summary: the cohort counts (99, 85, 52 good), the three-month mRS counts 0 to 6, O3's AUC (0.7506), Brier score (0.1915) and 0 to 6 mean absolute error (1.341), and O3's 7 × 7 table of true against predicted mRS.

**Validation before any join:** exact column list of the rows table; patient IDs present, well formed, unique where they must be, and all in the roster; every single model has exactly one S_TD row for each of the 99 roster patients; counts are whole numbers with true positives no larger than either count; Dice finite, in [0, 1] and equal to the Dice its counts give; reference volumes finite, at least 0 and equal to the rows table's count × voxel volume for the same patient; the factors table's fold a whole number 0 to 4 (checked before it is compared, v3); the share outside the mask finite and in [0, 1] and the core-rule and Tmax > 6 s volumes finite and at least 0 where present (v3); folds and pseudonyms agree between the two predictability files; the outcome table's good-outcome column read as written (one of a fixed set of spellings of 0 and 1, one spelling throughout) before conversion; three-month and predicted mRS whole numbers 0 to 6; probabilities finite in [0, 1]; good outcome equal to mRS 0 to 2; exactly 85 outcome patients. Any failure stops the notebook before the join.

**If the inputs cannot be bound:** if Drive cannot be reached, shows a second version of any file, or any check above fails, the notebook stops, writes no joined table, no provisional file and no results, and says which check stopped it. The real join is then held until the reason is understood.

## The shared-hard label (unchanged)

Among patients with a reference infarct, a patient is **shared-hard** when their Dice at S_TD is at or below that model's 25th percentile for at least 4 of the 5 single models (A1, A0_ct_maps, A1_pnorm_v2, tree, tree_TD): the follow-up r1b run's rule.

## Primary measure (unchanged)

- **Per-patient error:** the Brier loss (p − y)², where p is O3's averaged held-out probability of a good outcome and y is 1 for a good outcome (mRS 0 to 2), 0 otherwise.
- **Primary statistic:** mean Brier loss in shared-hard patients minus the mean in the other patients. The exact numbers of patients in each group, and the numbers left out and why, stay in the private files.
- **Interval:** 95% percentile interval from 10,000 bootstrap resamples, drawn within each group separately, seed 20261203. The interval treats O3's saved held-out predictions as fixed: it leaves out the uncertainty from refitting the models, the correlation that cross-validation creates between patients, and the choice of the shared-hard rule. It describes these patients; it is not a confirmatory test.

## How the primary result will be read (classification unchanged; wording revised)

The class is decided on the **unrounded** interval limits. Values are rounded only for display, to 4 decimals, or to 2 significant figures when smaller than 0.01 so that a limit near 0 still shows its sign.

- **Interval wholly above 0:** in these development patients, the mean Brier loss of O3's saved held-out predictions was higher in the shared-hard group than in the other patients. Descriptive and exploratory.
- **Interval wholly below 0:** it was lower in the shared-hard group. Descriptive and exploratory.
- **Interval includes 0 (a limit exactly 0 included):** inconclusive.

A positive difference means a higher mean Brier loss in the shared-hard group. It does not test whether two lists of hard patients coincide, and it does not explain the drop in O3's AUC on held-out data.

Whatever the result, the report adds: "The clinical model used no imaging; a pattern could reflect shared characteristics, outcome mix, selection or chance."

## Secondary and descriptive (no reading rule; small, unstable, not adjusted for confounders or for multiple comparisons)

1. **Shuffle sensitivity:** the primary difference against 10,000 shuffles of the shared-hard label among the analysed patients, same seed. A descriptive sensitivity check, not a confirmatory p-value.
2. **0 to 6 error:** mean absolute error of O3's predicted 0 to 6 score, shared-hard minus others, same bootstrap.
3. **Optimism:** in each group, mean predicted probability of a good outcome minus the observed share of good outcomes, and mean predicted minus true 0 to 6 score.
4. **Outcome mix:** the share of good outcomes in each group, and the primary difference within good-outcome patients and within poor-outcome patients separately.
5. **Discrimination within each group:** O3's AUC among shared-hard patients and among others. No interval.
6. **Small infarcts:** among patients with a reference infarct under 5 ml only, the primary difference with the same bootstrap.

## What this check writes (revised in v4: private files only; nothing is prepared for release)

**Everything stays private.** Each run makes its own attempt folder, `hard-outcome-overlap-PRIVATE/<attempt>/`. A complete attempt holds exactly four files:

- `private/joined_per_patient_PRIVATE.csv`: the joined per-patient table.
- `private/provisional_PRIVATE.json`: the provisional aggregates, with the exact availability counts (development, with a reference infarct, with a three-month mRS, analysed, and each group) and every primary and secondary result that the two small-number rules below allow.
- `private/overlap_receipt_PRIVATE.json`: the full receipt, with every check, any error detail, the approved preflight note it started from, and the SHA-256 of the other two private files as written and read back.
- `COMPLETE.json`, written last.

The two small-number rules for the provisional file (unchanged from v3):

1. **Statistics:** a mean, share, AUC, interval or shuffle result for a set of patients is shown only if that set has at least 5 patients and, where the set is part of a group that is also shown, the rest of that group also has at least 5.
2. **Outcome counts:** good and poor outcomes in a group (and a share or AUC that depends on them) are shown only when both counts are at least 5 in **both** groups. The same holds for the primary difference within good-outcome and within poor-outcome patients.

These rules keep the provisional file tidy for internal reading. They are not a release rule, and the file is never circulated.

**No share candidate and no release check (removed in v4).** v3 also wrote a "share candidate" and a release check that chose how exactly to show the group sizes. That check gave correct bounds for the counts it was given, but it was not evidence that a release would be safe, so v4 does not build one and makes no release claim. Preparing anything for release is a later, separate step, with its own review and Partho's yes. Before that step, at least these would be needed:

- **Withhold counts by default,** with a fixed form chosen in advance, so that neither an adaptive choice of range nor the reason for it carries information.
- **Test what the whole release implies,** not only the four counts already released: against the values the earlier releases already allow, including the complement of a small group, so that nothing newly determines or materially narrows whether anyone is in a small cell. An exact zero can expose absence just as a small count can.
- **An inventory of what the actual audience has already seen,** including any earlier cross-tables that constrain these counts through other attributes, the earlier overall Brier figure, and the rounding of the means, the difference and the interval.
- **A private record of every option tried,** never part of anything copied out: even a list of which options passed depends on the data.
- **Tests with invented counts** for a newly pinned group of 0 or 1, an absence or complement that can be inferred, an earlier cross-table, and a leak through the selection or the audit record.

Whether even a rounded contrast and interval with their scope can be shared at all is part of that later review.

**Completion (v4; v5 also checks before the marker).** The notebook writes the joined table and the provisional file, reads each back and records its SHA-256 as read back. It then writes the receipt, which records those two digests, reads it back and records its digest. It then checks the three files against the digests it captured, in the same way as the list below, and stops if any check fails (v5). Only then does it write `COMPLETE.json`, which names the attempt and the notebook and lists exactly the three private files with the digests captured when each was read back. An attempt counts as complete only if all of these hold:

- `COMPLETE.json` has exactly its expected fields and lists exactly the three private files, no more and no fewer;
- the attempt folder holds exactly those files and nothing else (no leftover temporary file);
- each file, read once, has the digest `COMPLETE.json` lists;
- the receipt, parsed from those same bytes, names this attempt and notebook, records a run that did not stop, and records the same digests for the other two files;
- the provisional file names this attempt and notebook.

The notebook checks this itself, also against the digests it captured in memory, before it reports success. A folder without `COMPLETE.json` (for example after the runtime was lost), or one that fails any of these, is incomplete, and nothing in it may be copied. A run that stops at a check removes what it wrote, keeps its receipt, and leaves a short note naming the check. A new run lists earlier attempt folders by name only, each as "marker present, not verified" or "marker absent", and opens nothing inside them (v5). Checking an older attempt in full is a separate step, for a named attempt, with its own yes. A matching `COMPLETE.json` is the notebook's own record; it is not independent evidence that the files are unaltered, since someone who changed every file and both records consistently could make it match.

**After a complete run,** nothing is sent or copied. The console says that everything is private and awaiting review, and it prints no result. The result is read only from the private files after the completion check, never from a notebook's saved output or a screenshot. Whether anything is shared, and with whom, is a separate decision after review and with Partho's yes.

The notebook trains nothing, runs no model and opens no image. Apart from the preflight notes it looks through to find the approved one, and the files it writes itself and reads back, it reads nothing beyond the seven pinned files above (v5 wording).

## Changes from v4 (v5)

- **Earlier attempts:** listed by folder name and by whether `COMPLETE.json` is there; nothing inside them is opened. v4 checked every earlier attempt in full, which opened its private files, including an older joined patient table.
- **Approved note:** it must record both Drive API methods (`files.get` and `revisions.list`), not a subset; the code's own SHA-256 must be known, and match, for the preflight and for the full check; each input's revision-time record must have the expected form (its value is recorded, not compared). The same note may start a later attempt only with a fresh yes, and nothing retries on its own.
- **Completion:** the three files are checked before `COMPLETE.json` is written, as well as after it is written and read back.
- **Wording:** what the notebook reads besides the seven inputs is stated. No change to the question, the patients, the measure, the bootstrap, the reading or the small-number rules.

## Changes from v3 (v4)

- **No release claim:** the share candidate, the release check, the `results/` folder and the size options are removed. What a later release would need is listed above, and that step is not built.
- **Completion:** `COMPLETE.json` lists exactly the three private files; the status check parses the receipt and the provisional file from the same bytes it hashes, compares each digest with `COMPLETE.json`, with the receipt and with the digests captured when each file was read back, and requires a run that did not stop.
- **Preflight and approval:** every field of Drive's record must be present, and "not in the bin" needs Drive's explicit answer; the Drive API is asked for read-only metadata access and only `files.get` and `revisions.list` are called; the note says which access did what; the full check requires the reviewed note by its SHA-256, refuses to start without it, and stops if a fresh record differs from it. A revision time alone is never a reason to repin.
- **Wording:** the three reading cases are listed together, with the explanation after them; messages say "awaiting review" and never "published"; the console prints no result; no reading from a saved notebook or a screenshot.

## Changes from v2 (v3)

- Version anchors listed; the revision-time equality removed, with the evidence above (no pin changed); Drive's record of all seven inputs checked before any file is opened, then the roster first; a separate metadata preflight notebook as the first step.
- Limits of the binding stated in this rule: the full same-fold exchange, what a provider-backed pin attests to, and receipts as corroboration, not membership proof. The medians sentence no longer says "same people".
- Validation: the factors table's fold must be a whole number 0 to 4 before it is compared; the share outside the mask in [0, 1]; core-rule and Tmax > 6 s volumes finite and at least 0.
- Reading wording: "less accurate" replaced by "higher mean Brier loss in the shared-hard group"; the measure is called the Brier loss.
- What may be shown: two tiers; v2's rule 3 withdrawn; the release check; the completion marker; the console no longer asks for anything to be sent.

## Changes from v1 (v2)

- New: binding of every input to Drive's record of its original version, the independent roster, the recorded aggregates to reproduce, and the validation list.
- Revised reading: classification on unrounded limits; "includes 0" now reads "inconclusive"; the v1 sentence "something about these patients would have to affect both" is replaced by the sentence above.
- New: the interval's limits stated; the permutation check renamed a shuffle sensitivity; secondaries marked as not adjusted.
- Revised reporting rule: the complement condition (rule 1); AUC within a group now needs at least 5 good and 5 poor outcomes in both groups (v1: 3 in that group), to match rule 2; private outputs separated from a proposed aggregate export, with staging and one-step publication.
