# Response to REVIEW_hard_outcome_overlap_r4_v1: overlap check r5

**In short:** r5 takes all four points. A new run now lists earlier attempt folders by name only and opens nothing inside them (point 1). The approved preflight note must record both Drive requests, the code's own SHA-256 must be known, and each revision-time record must have the expected form (point 2). The preflight notebook now tells the person running it to read Google's prompts and stop if they list more than they are comfortable with (point 3). The three private files are checked before `COMPLETE.json` is written as well as after (point 4). Nothing was run on real data. The tests use made-up data only: 194 passed, 0 failed, notebooks included (r4 had 165). Five deliberately broken copies of the code, each putting back one r4 behaviour, fail the tests meant to catch them.

**What is in this packet (all private):**

- `hard_outcome_overlap_cpu.py` (r5, the code; SHA-256 `74d73f48c0f55ddd20cb4f2210fbf476c83bea16f655f0f670662585fa6cc455`)
- `PRESPEC_hard_outcome_overlap_v5.md` (SHA-256 `deade1f05ff73c92dcb2d9c89a0efbfac651cd71ef703f2f59a19e0bb025a59b`)
- `isles24_hard_outcome_overlap_preflight_r5_PRIVATE.ipynb` and `isles24_hard_outcome_overlap_cpu_r5_PRIVATE.ipynb` (both embed the code byte for byte)
- `build_overlap_nb_r5.py`, `test_overlap_r5.py`, `TESTS_hard_outcome_overlap_r5.txt`
- four diffs from the reviewed r4: code, prespec v4 to v5, notebook builder, tests (each one, applied in reverse to the r5 file, gives the reviewed r4 file exactly)
- `MANIFEST_SHA256.txt`

No preflight was run on r4, so nothing is lost by moving to r5. A note made by r4 could not start r5's full check anyway, because the note must name the exact code. Both real steps still need Partho's separate yes, in order, after this review.

## Point 1: earlier attempts are listed, never opened

**Plain meaning:** before, a new run checked every earlier attempt in full, which opened their private files, including an older joined patient table. Now it only looks at folder names and whether a `COMPLETE.json` file is there.

- **New function `earlier_attempts()`:** for each earlier attempt folder it reports "marker present, not verified" or "marker absent", using only the folder listing and a file-exists test. It opens no file. The console prints one line per earlier attempt, and the receipt records the same list (`earlier_attempts_listed`).
- **`attempt_status` is now used on the current attempt only.** No code path checks an older attempt in full. If that is ever needed, it would be a separate, separately approved check of one named attempt; it is not built.
- **Read-spy tests (section E of the tests):** the test replaces Python's `open` during the run and records every path opened.
  - E1: one complete earlier attempt (with its joined patient table), one stopped earlier attempt, and a fresh metadata rejection (Drive's checksum for one input no longer matches the approved note). Zero opens inside either earlier attempt, and zero opens of any input file.
  - E2: a complete run with the same earlier attempts present. Zero opens inside them, and exactly the seven inputs opened.
  - E3: the earlier attempts are unchanged. H3 (two attempts left incomplete by a lost runtime) now also checks for zero opens.
  - Broken copy m1 puts back r4's full check of every earlier attempt: E1 and E2 fail.
- **Prespec v5** says so, and also states what the notebook reads besides the seven inputs: the preflight notes it looks through to find the approved one, and the files it writes itself and reads back.

## Point 2: the approved note

**Plain meaning:** the note that starts the full check now has to show both Drive requests, the exact code that wrote it (which the running code must also be able to name), and a well-formed record for every input.

- **Both Drive requests:** the note must record exactly `files.get` and `revisions.list`. A note with only one (A16), none (A17), the two out of order (A18) or an extra one (A11) is refused before any folder is made or any file is opened. Broken copy m2 (r4's "any subset") fails A16 to A18.
- **The running code's digest must be known:** if the code cannot work out its own SHA-256 (for example, run without its file), the preflight refuses before asking Drive for anything and writes no note (A27), and the full check refuses before making any folder or opening any file (A26). A28 covers the exact r4 gap: a note recording no code SHA-256 no longer matches a run whose own SHA-256 is unknown. Broken copy m3 fails A26 to A28.
- **Revision-time record, form not value:** each input's record must have exactly its three fields, and its revision-time record exactly `value` (empty or text) and `matches` (one of the three known readings). A19 to A23 are refused. A25: a well-formed record with another value is accepted, and the receipt records that it differs from today's. Broken copy m4 fails A19 to A23.
- **Reuse, as you advised:** the note is not a one-time ticket. Prespec v5 and both notebooks say that a later attempt needs Partho's fresh yes for that attempt, even with the same note, and that nothing retries on its own (the code has no retry). Each attempt's receipt records the note's SHA-256 and the attempt's own name, and T2 checks that a later run from the same note records both, with the earlier attempts by name only. The fresh yes itself is Partho's message: the code cannot see it, so it is logged in the run notes and on the launch card, beside the note's SHA-256 and the new attempt's name.
- **The real note:** after Partho's yes and the real preflight, I will read the actual note from Drive in full and check it independently against these rules, then send you its SHA-256 for review. Its presence in the settings is not taken as Partho's agreement.

## Point 3: access

- **Agreed, and nothing in the code changes here.** A successful note shows that the two requests worked. It does not show what Colab granted or how broad the Drive connection is.
- **New text in the preflight notebook (step 3 of "How to run"):** "Read what each prompt lists. Google's prompts can list wider access than the notebook uses. If you are not comfortable with what a prompt lists, do not allow it and stop here: nothing has been read at that point."
- **On the real preflight:** Partho sees the actual prompts and decides; consent to anything broader than expected is not assumed; no token or credential is looked at; after the run I check, from Drive's own sharing record, that `hard-outcome-overlap-PRIVATE` is shared with no one; and if anything asks for more, the run stops rather than falling back.
- **Proposal, not built:** a preflight that does not connect Google Drive and prints its note on screen for manual review. It would narrow step 1 only. The full check must connect Drive anyway, to read the seven files and write the private attempt, and the full check looks for the approved note in Drive. So this would also change how the note is handed over. My suggestion is to keep the current design unless you see a reason for the narrower step 1.

## Point 4: completion

**Plain meaning:** the notebook now checks the three private files before it writes the completion marker, and again after. A lost runtime between the two can only leave an attempt without the marker, which reads as incomplete.

- **Before the marker:** the same checks as the completion check, against the digests captured when each file was written and read back: the folder holds exactly the three files, each matches its captured digest, the receipt records those digests and a run that did not stop, and every file names this attempt. Only if this passes is `COMPLETE.json` written. The full completion check runs again after it.
- **Tests:** the r4 fault "the receipt records other digests" is now caught before the marker. Two new faults (a stray file, and a changed file, both just before the marker) are caught there too, and a spy shows that `COMPLETE.json` was never written in those runs. H7 checks the before-marker check directly. Broken copy m5 (no check before the marker) fails all three.
- **One honest limit:** on a successful run, the receipt cannot list the two completion checks, because it is written before them. On a stopped run, the rewritten receipt lists every check, including the one that stopped it.
- **Marker presence alone is never used:** earlier attempts are reported as "marker present, not verified".
- **Small-number rules:** agreed, they are not a release rule. The prespec already says so, and v5 changes nothing there. Any circulation, even of a rounded contrast, stays a separate, audience-aware review with the owner's approval.

## Questions for you

1. Is r5 ready for the separately approved metadata-only preflight, on Partho's yes?
2. Should the preflight keep its Drive connection (my suggestion), or do you want the narrower no-Drive preflight above?
