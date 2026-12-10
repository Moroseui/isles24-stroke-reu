# Builds the two private overlap-check notebooks r5 from one code file (each %%writefile cell holds the code file byte for byte):
# the metadata preflight (step 1) and the full check (step 2).
# Usage: python build_overlap_nb_r5.py <code file> <full notebook out> <preflight notebook out>
import json, sys, hashlib
code_path, out_full, out_pre = sys.argv[1], sys.argv[2], sys.argv[3]
code = open(code_path, encoding="utf-8").read()
def md(t): return {"cell_type": "markdown", "metadata": {}, "source": t.splitlines(keepends=True)}
def cc(t): return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": t.splitlines(keepends=True)}
META = {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python"}, "colab": {"provenance": []}}

intro_pre = """# Hard patients and outcome errors, step 1 of 2: metadata preflight (r5, private)

**Run this first, and only when Partho has said yes to it.** It checks Drive's records of the seven input files and opens none of them.

**How to run.**
1. Choose a **CPU runtime** (no GPU needed).
2. Click **Runtime > Run all**.
3. Google asks twice. First, to connect Google Drive: this is only so that the notebook can save its one note. Second, to let this notebook read Drive's records of the input files (their size, checksum and version history, not their contents). Read what each prompt lists. Google's prompts can list wider access than the notebook uses. If you are not comfortable with what a prompt lists, do not allow it and stop here: nothing has been read at that point.

Nothing needs editing. It should take under a minute (an estimate).

**What it does.** For each of the seven inputs it asks Drive for the file's record and its version history, using the same requests as the full check and only these two: `files.get` and `revisions.list`. It asks Google for read-only access to file records (Colab may grant more; the code uses nothing else). It checks each record against the pinned version anchors: file ID, name, run folder, Drive's explicit answer that the file is not in the bin, exactly one stored version with the pinned revision ID, the file's modification time and the size. Every field must be present. It also records Drive's checksum, and which of two known values Drive gives for the revision time (that time is recorded, not required). It reads no file contents, makes no attempt folder and computes nothing about any patient.

The rule is PRESPEC_hard_outcome_overlap_v5.md (its SHA-256 is in the code).

**After it finishes.** The note `hard-outcome-overlap-PRIVATE/preflight-<id>.json`, named on screen, stays in your Drive, awaiting review. It holds file records only (names, revision IDs, checksums, times), no patient data. The screen also shows the note's SHA-256. The full check (step 2) runs only after this note has been reviewed, with that SHA-256 entered in step 2's settings, and with Partho's separate yes.
"""
intro_full = """# Hard patients and outcome errors, step 2 of 2: the development-only check (r5, private)

**Run this only after all three of these:** the step 1 note has been reviewed; its SHA-256 has been entered below as `APPROVED_PREFLIGHT_SHA256`; and Partho has said yes to this run, separately from step 1.

**The question (Partho, 3 Dec walkthrough):** did the outcome model's saved held-out predictions have a higher mean Brier loss for the patients who made infarct prediction hard?

**How to run.**
1. Choose a **CPU runtime** (no GPU needed).
2. Fill in the one setting below, `APPROVED_PREFLIGHT_SHA256`, with the SHA-256 given after the review. Change nothing else.
3. Click **Runtime > Run all**.
4. Google asks twice: first to connect Google Drive, then, when the check starts, to let this notebook read Drive's records of the input files. Allow both.

It should take a few minutes (an estimate).

**What it does, in order.** It stops at the first check that fails.
1. **Finds the reviewed note.** Without exactly one note with that SHA-256, showing this build, both kinds of Drive request, all seven inputs, no file opened and every check passed, it refuses to start: it makes no folder and opens no file.
2. **Checks Drive's record of all seven inputs** against the pinned version anchors and against the reviewed note, before it opens any of them.
3. **Pins the patients.** It opens the Sprint 8 manifest first; it must reproduce its recorded fingerprint and list the 99 development patients.
4. **Opens the other six files**, checks each one's bytes against Drive's checksum (and three of them against earlier SHA-256 pins), **validates every table** and **reproduces the earlier runs' recorded numbers**: the per-fold mean Dice, the 17 shared-hard patients of 98 with their size groups and factor medians, and O3's AUC, Brier score, 0 to 6 error and table of true against predicted mRS.
5. Only then **joins** the shared-hard label to O3's held-out predictions and compares the mean per-patient Brier loss in shared-hard patients against the others, with a bootstrap interval, plus the secondary views listed in the rule.

**The rule was fixed before anything was computed** (PRESPEC_hard_outcome_overlap_v5.md; its SHA-256 is in the code). This is a **post hoc, exploratory** check on **development patients only**. It trains nothing, runs no model and opens no image.

**Everything it writes is private, and nothing is prepared for release.** Each run makes its own folder, `hard-outcome-overlap-PRIVATE/<attempt>/` on Drive. A complete attempt holds exactly four files:
- `private/joined_per_patient_PRIVATE.csv`, the joined per-patient table;
- `private/provisional_PRIVATE.json`, the provisional aggregates with exact counts;
- `private/overlap_receipt_PRIVATE.json`, the full receipt;
- `COMPLETE.json`, written last, only after the three files have been checked. **An attempt is complete only if COMPLETE.json is there and checks out.** A folder without it, for example after the runtime was lost, is incomplete: do not copy anything from it.

Earlier attempt folders are only listed on screen, by name and by whether a COMPLETE.json file is there. Nothing inside them is opened.

**After it finishes.**
- If it completes: **nothing is sent or copied.** The screen says that everything is private and awaiting review, and it shows no result. The result is read only from the private files after the completion check, never from this notebook's output or a screenshot.
- If it stops: the attempt is incomplete. The short note `hard-outcome-overlap-PRIVATE/<attempt>/STOPPED_note.json` names the check only and stays there, awaiting review.
- Running it again needs Partho's yes for that run, even with the same reviewed note. The notebook never retries on its own.
- Whether anything is shared, and with whom, is a separate decision after review, with Partho's yes.
"""
settings_pre = """DRIVE_BASE = "/content/drive/MyDrive/isles-pilot"
try:
    from google.colab import drive; drive.mount("/content/drive")
    print("Drive connected (only to save the note). Google asks once more when the check starts, to read Drive's records of the input files.")
except ImportError:
    pass
PIPE = "/content/hard_outcome_overlap_cpu.py"
"""
settings_full = """DRIVE_BASE = "/content/drive/MyDrive/isles-pilot"
APPROVED_PREFLIGHT_SHA256 = ""    # the reviewed preflight note's SHA-256, given after the review; the check refuses to start without it
try:
    from google.colab import drive; drive.mount("/content/drive")
    print("Drive connected. Google asks once more when the check starts, to read Drive's records of the input files.")
except ImportError:
    pass
PIPE = "/content/hard_outcome_overlap_cpu.py"
"""
run_pre = """import runpy, hashlib
print("code SHA-256", hashlib.sha256(open(PIPE, "rb").read()).hexdigest())
runpy.run_path(PIPE, init_globals={"DRIVE_BASE": DRIVE_BASE, "PREFLIGHT_ONLY": True}, run_name="__main__")
print("\\nFINISHED. The note named above stays in Drive, awaiting review.")
"""
run_full = """import runpy, hashlib
print("code SHA-256", hashlib.sha256(open(PIPE, "rb").read()).hexdigest())
runpy.run_path(PIPE, init_globals={"DRIVE_BASE": DRIVE_BASE, "APPROVED_PREFLIGHT_SHA256": APPROVED_PREFLIGHT_SHA256}, run_name="__main__")
print("\\nFINISHED. Everything stays in the attempt folder named above, private and awaiting review.")
"""
def nb(intro, settings, runcell):
    return {"cells": [md(intro), md("## Settings\n"), cc(settings), md("### Code file\n*This cell only writes the code; the cell below runs it.*\n"),
                      cc("%%writefile /content/hard_outcome_overlap_cpu.py\n" + code), md("## Run\n"), cc(runcell)],
            "metadata": META, "nbformat": 4, "nbformat_minor": 4}
for name, book in (("full", nb(intro_full, settings_full, run_full)), ("preflight", nb(intro_pre, settings_pre, run_pre))):
    for c in book["cells"]:
        if c["cell_type"] == "code":
            bad = [ln for ln in c["source"] if ln.rstrip("\n") != ln.rstrip("\n").rstrip()]
            assert not bad, f"{name}: a code line ends with spaces, which Colab would trim (the code cell would then differ from the code file): {bad[:2]}"
json.dump(nb(intro_full, settings_full, run_full), open(out_full, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
json.dump(nb(intro_pre, settings_pre, run_pre), open(out_pre, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("built", out_full, "and", out_pre, "code sha", hashlib.sha256(code.encode()).hexdigest())
