# ================= Hard-patient vs outcome-error overlap check r5 (4 Dec 2026): did O3 have a higher Brier loss for the shared-hard infarct patients? =================
# POST HOC and EXPLORATORY, on DEVELOPMENT patients only. The rule (PRESPEC_hard_outcome_overlap_v5.md) was written before anything here was computed on real data.
# Reads seven saved files of four completed runs and nothing else. The full check starts only from a reviewed preflight note, named by its SHA-256 in
# APPROVED_PREFLIGHT_SHA256. It checks Drive's record of all seven files (metadata only, no contents, read-only metadata access) against the pinned version anchors and
# the approved note, then reads the roster, then the other files, checking each file's bytes against Drive's checksum of that version. It then validates every table,
# reproduces the earlier runs' recorded aggregates, and only then joins. Trains nothing, runs no model, opens no image. With PREFLIGHT_ONLY it checks the metadata, writes
# one note for review and stops. Everything it writes is PRIVATE and stays in hard-outcome-overlap-PRIVATE/<attempt>/; nothing is prepared for release. An attempt is
# complete only when COMPLETE.json exists and verifies; otherwise do not copy anything from it. A complete attempt is still private and awaiting review.
# Earlier attempt folders are only listed, by name and by whether a COMPLETE.json file is there; nothing inside them is opened.
import os, io, re, csv, json, time, hashlib, datetime, zipfile, warnings, secrets, shutil
import numpy as np, pandas as pd
from scipy.stats import rankdata
warnings.filterwarnings("ignore", category=FutureWarning)
T0 = time.time()
def say(m): print(f"[{time.time() - T0:5.0f}s] {m}", flush=True)
NOTEBOOK_VERSION = "hard-outcome-overlap-cpu-r5"
TEST_MODE = bool(globals().get("HO_TEST_MODE", False))
DRIVE_BASE = globals().get("DRIVE_BASE", "/content/drive/MyDrive/isles-pilot")
PRESPEC_SHA256 = "deade1f05ff73c92dcb2d9c89a0efbfac651cd71ef703f2f59a19e0bb025a59b"      # PRESPEC_hard_outcome_overlap_v5.md
PRESPEC_EARLIER_SHA256 = {"v1": "014b468d29a863dbf0285ecc37a057cc5471ff288c8c9db172516a410676d490",     # v1 to v4, which v5 amends (none was run on real data)
                          "v2": "e25e07651349db128f9fe4ef5f8404dbf6900375c431f598aaf324b4566e0cb0",
                          "v3": "7359168d9b3efe7e13d3dc6bc536eb06bf96c6339f9c07f11a42fe6353bbdb5f",
                          "v4": "2a75c956b450031ea07656ef24637025587701d34cc744b963b58ffb03d7be49"}
PREFLIGHT_ONLY = bool(globals().get("PREFLIGHT_ONLY", False))
APPROVED_PREFLIGHT_SHA256 = str(globals().get("APPROVED_PREFLIGHT_SHA256", "") or "").strip().lower()   # the full check: SHA-256 of the reviewed preflight note
DRIVE_SCOPE = "https://www.googleapis.com/auth/drive.metadata.readonly"     # the inputs are read through the Drive API as file records only
API_METHODS = ("files.get", "revisions.list")                                # the only Drive API methods this code calls

# ---------------- fixed in the prespec ----------------
RUNS = {"predictability": "20261101-193936", "followup": "20261101-233757", "outcome": "20261016-175818", "roster": "run-875c56c278"}
CODE_SHA = {"predictability": "bf682f1681145c70a93e60fe3923a44ddfad312701c7a242875ebece75fcd552",          # the approved, completed predictability r1b run
            "followup": "049fb16f665781b34eec466e2c6b08a6bd3c2e171a0e9c6a9c9743445b9f4023"}               # the approved, completed follow-up r1b run
NOTEBOOKS = {"predictability": "predictability-cpu-r1b", "followup": "predictability-followup-cpu-r1b", "outcome": "outcome-prediction-r4b"}
ROSTER_FINGERPRINT = "875c56c278"                        # Sprint 8: first 10 hex characters of SHA-256 of the manifest's configuration (which lists the patients)
OUTCOME_SET = "A3"                                       # the report's O3: NIHSS, age, pre-stroke mRS, glucose
O3_FEATURES = ["nihss", "age", "mrs_pre", "glucose"]
RECORDED = {"shared_hard": 17, "lesion_patients": 98, "shared_hard_by_size_group": {"under 5 ml": 12, "5 to 50 ml": 5},
            "development": 99, "with_3m_mrs": 85, "good_outcome": 52,
            "o3_auc": 0.7505827505827506, "o3_brier": 0.1914796759906381, "o3_mae": 1.3411764705882352}
SINGLE99 = ["A1", "A0_ct_maps", "A1_pnorm_v2", "tree", "tree_TD"]          # the five single models of the shared-hard rule
PANEL99 = ["A1", "A0_ct_maps", "A1_pnorm_v2", "tree", "tree_TD", "mean(tree, A1)", "mean(tree_TD, A1)"]
PANEL40 = ["A1b", "A1_multiwin", "A1_histeq", "A1_L", "A1_bigspec", "E6"]   # rows for the folds 0-1 patients only (A1 is in the 99 panel)
AMOUNTS = ["S_TD", "S", "TRUE"]
FOLDS = [0, 1, 2, 3, 4]
ROWS_COLUMNS = ["row", "panel", "amount", "fold", "case", "dev_patient", "K", "tp", "N", "N_M", "voxel_ml", "dice"]
FACTOR_COLUMNS = ["case", "dev_patient", "fold", "true_ml", "outside_mask_fraction", "lesion_pieces", "core_ml", "tmax6_ml"]
OUTCOME_COLUMNS = ["case", "mrs_3m", "good", f"oof_p_good_{OUTCOME_SET}", f"oof_mrs_pred_{OUTCOME_SET}"]
Q4_MEDIAN_FACTORS = ["true_ml", "lesion_pieces", "outside_mask_fraction", "core_ml", "tmax6_ml"]
A4_ROWS = ["A1", "mean(tree_TD, A1)"]
GOOD_SPELLINGS = [("0", "1"), ("0.0", "1.0"), ("False", "True")]           # the good-outcome column must use exactly one of these, as written
SIZE_GROUPS = [("under 5 ml", 0, 5), ("5 to 50 ml", 5, 50), ("50 ml or more", 50, 1e9)]
GOOD_MRS_MAX = 2
NBOOT, NPERM, SEED = 10000, 10000, 20261203
MIN_N = 5                                                # rules 1 and 2 of "What may be shown"
TOL = 1e-9
ID_RE = re.compile(r"^sub-stroke\d{4}$")
ANY_ID = re.compile(r"sub-[A-Za-z]*\d+|\bD\d{3}\b")      # patient IDs and the development pseudonyms
NUM_RE = re.compile(r"^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$")

# Drive's records of the one stored version of each input, read on 3 Dec 2026 (metadata only). sha256: from copies made before this review, same size as that version.
# The version anchors the check enforces: file ID, name, parent folder, not in the bin, exactly one stored version with the pinned revision ID (also Drive's head
# revision), the file's modification time, the size, and Drive's MD5 of the bytes read; plus the three SHA-256 pins. "revision_modified" is NOT enforced (since r3): two
# Drive readers report different times for the same revision ID (Claude's reader gives these values; ChatGPT's gives the file's modification time), so it is recorded only.
P_, F_, O_ = f"predictability-PRIVATE/{RUNS['predictability']}", f"predictability-followup-PRIVATE/{RUNS['followup']}", f"outcome-prediction-PRIVATE/{RUNS['outcome']}"
PINS = {
    "predictability rows": {"path": f"{P_}/predictability_rows_PRIVATE.csv", "file_id": "DRIVE-ID-REDACTED-016", "parent_id": "DRIVE-ID-REDACTED-017",
                            "size": 223377, "modified": "2026-11-01T20:23:40.397Z", "head_revision": "DRIVE-REVISION-REDACTED",
                            "revision_modified": "2026-11-01T20:23:46.545Z", "sha256": None},
    "predictability factors": {"path": f"{P_}/patient_factors_PRIVATE.csv", "file_id": "DRIVE-ID-REDACTED-018", "parent_id": "DRIVE-ID-REDACTED-017",
                               "size": 11097, "modified": "2026-11-01T20:23:40.427Z", "head_revision": "DRIVE-REVISION-REDACTED",
                               "revision_modified": "2026-11-01T20:23:46.710Z", "sha256": None},
    "predictability receipt": {"path": f"{P_}/export/predictability_receipt.json", "file_id": "DRIVE-ID-REDACTED-019", "parent_id": "DRIVE-ID-REDACTED-020",
                               "size": 12838, "modified": "2026-11-01T20:24:45.472Z", "head_revision": "DRIVE-REVISION-REDACTED",
                               "revision_modified": "2026-11-01T20:24:55.268Z", "sha256": "907441d0f3986e64fedafe266fa328f3895cd39dd4cc58b9307633d5445c9a34"},
    "follow-up receipt": {"path": f"{F_}/export/followup_receipt.json", "file_id": "DRIVE-ID-REDACTED-021", "parent_id": "DRIVE-ID-REDACTED-022",
                          "size": 10467, "modified": "2026-11-02T00:15:14.151Z", "head_revision": "DRIVE-REVISION-REDACTED",
                          "revision_modified": "2026-11-02T00:15:22.936Z", "sha256": "b8e585a452e6512633e3f9d7affbdb74a78576dca7726b8438a614b062576692"},
    "outcome per-patient": {"path": f"{O_}/per_patient_PRIVATE.csv", "file_id": "DRIVE-ID-REDACTED-023", "parent_id": "DRIVE-ID-REDACTED-024",
                            "size": 52567, "modified": "2026-10-16T18:44:52.650Z", "head_revision": "DRIVE-REVISION-REDACTED",
                            "revision_modified": "2026-10-16T18:45:00.479Z", "sha256": None},
    "outcome summary": {"path": f"{O_}/export_aggregates_only/outcome_summary.json", "file_id": "DRIVE-ID-REDACTED-025", "parent_id": "DRIVE-ID-REDACTED-026",
                        "size": 172873, "modified": "2026-10-16T18:44:52.682Z", "head_revision": "DRIVE-REVISION-REDACTED",
                        "revision_modified": "2026-10-16T18:45:00.487Z", "sha256": "0a557630567af3ede1fb715cddf6582cebd9af1be8e3581030819c7dd99443a6"},
    "roster": {"path": f"sprint8-seeds-features-PRIVATE/{RUNS['roster']}/run_manifest.json", "file_id": "DRIVE-ID-REDACTED-027", "parent_id": "DRIVE-ID-REDACTED-028",
               "size": 14808, "modified": "2026-09-22T06:18:08.262Z", "head_revision": "DRIVE-REVISION-REDACTED",
               "revision_modified": "2026-09-22T06:18:15.343Z", "sha256": None}}
if TEST_MODE:
    RUNS.update(globals().get("HO_TEST_RUNS", {})); CODE_SHA.update(globals().get("HO_TEST_CODE_SHA", {})); RECORDED.update(globals().get("HO_TEST_RECORDED", {}))
    PINS = globals()["HO_TEST_PINS"]; ROSTER_FINGERPRINT = globals().get("HO_TEST_ROSTER_FINGERPRINT", ROSTER_FINGERPRINT)
    NBOOT = int(globals().get("HO_TEST_NBOOT", NBOOT)); NPERM = int(globals().get("HO_TEST_NPERM", NPERM))
FAULT = str(globals().get("HO_TEST_FAULT", "")) if TEST_MODE else ""
for k_, v_ in PINS.items(): v_["name"] = v_["path"].rsplit("/", 1)[1]

# ---------------- checks and private details ----------------
CHECKS, DETAILS = {}, []
class CheckFailed(Exception): pass
def sanitize(m):
    m = ANY_ID.sub("<patient>", str(m)); return re.sub(r"\S*/\S*/\S*", "<path>", m)
def check(name, ok, detail=""):
    c = CHECKS.setdefault(name, {"passed": 0, "failed": 0}); c["passed" if ok else "failed"] += 1
    if not ok:
        DETAILS.append({"check": name, "detail": sanitize(detail)[:500]}); raise CheckFailed(name)
def jdump(obj, path): tmp = path + ".tmp"; open(tmp, "w").write(json.dumps(obj, indent=1, sort_keys=True, default=str)); os.replace(tmp, path)
def group_of(ml): return next((g for g, lo, hi in SIZE_GROUPS if lo <= ml < hi), SIZE_GROUPS[-1][0])
def close(a, b, rel=TOL): return a is not None and b is not None and np.isfinite(a) and np.isfinite(b) and abs(float(a) - float(b)) <= rel * max(1.0, abs(float(b)))

# ---------------- binding each input to Drive's record of its original version ----------------
_SVC, API_CALLS = [], []
FILE_FIELDS = ["id", "name", "parents", "size", "md5Checksum", "headRevisionId", "modifiedTime", "trashed"]
def drive_service():
    """The Drive API client, asking for read-only metadata access. Colab may grant wider access than asked; this code calls only files.get and revisions.list."""
    if TEST_MODE and "HO_TEST_SERVICE" in globals(): return globals()["HO_TEST_SERVICE"]
    if not _SVC:
        from google.colab import auth
        auth.authenticate_user()                           # Colab asks once to let this notebook read Drive's file records
        import google.auth
        creds, _ = google.auth.default(scopes=[DRIVE_SCOPE])
        from googleapiclient.discovery import build
        _SVC.append(build("drive", "v3", credentials=creds, cache_discovery=False))
    return _SVC[0]
def drive_record(file_id):
    """Drive's own record of a file (metadata only, no contents): the file and its full revision list."""
    s = drive_service()
    API_CALLS.append("files.get")
    f = s.files().get(fileId=file_id, fields=",".join(FILE_FIELDS)).execute()
    revs, tok = [], None
    while True:
        kw = {"fileId": file_id, "fields": "nextPageToken,revisions(id,modifiedTime)"}
        if tok: kw["pageToken"] = tok
        API_CALLS.append("revisions.list")
        r = s.revisions().list(**kw).execute(); revs += r.get("revisions", []); tok = r.get("nextPageToken")
        if not tok: return f, revs
META, BOUND, INPUT_ORDER = {}, {}, []
REVISION_MATCHES = ("the pinned revision time (Claude's reader)", "the file's modification time (ChatGPT's reader)", "neither")
def revision_time_seen(pin, revs):
    """Recorded, not enforced: which reader's value Drive's revision time matches here."""
    t = revs[0].get("modifiedTime") if len(revs) == 1 else None
    return {"value": t, "matches": REVISION_MATCHES[0] if t == pin["revision_modified"] else (REVISION_MATCHES[1] if t == pin["modified"] else REVISION_MATCHES[2])}
def revision_time_well_formed(v):
    """The shape of a recorded revision-time observation (its value is not compared): exactly value and matches, value empty or text, matches one of the three."""
    return isinstance(v, dict) and set(v) == {"value", "matches"} and (v["value"] is None or isinstance(v["value"], str)) and v["matches"] in REVISION_MATCHES
def check_metadata(key):
    """Drive's record of one input against its pinned version anchors. Reads no file contents. Every field must be present; a missing one stops the check."""
    pin = PINS[key]; INPUT_ORDER.append(("metadata", key))
    try: f, revs = drive_record(pin["file_id"])
    except CheckFailed: raise
    except Exception as e: check("Drive record: Drive answered for every input", False, f"{key}: {type(e).__name__}")
    check("Drive record: every requested field is present, for the file and for each stored version",
          isinstance(f, dict) and all(k in f for k in FILE_FIELDS) and isinstance(revs, list) and all(isinstance(r, dict) and "id" in r and "modifiedTime" in r for r in revs), key)
    check("Drive record: the pinned file, with its name, in its run folder, and Drive says it is not in the bin",
          f["id"] == pin["file_id"] and f["name"] == pin["name"] and isinstance(f["parents"], list) and pin["parent_id"] in f["parents"] and f["trashed"] is False, key)
    check("Drive record: exactly one stored version, the pinned revision, which is also Drive's head revision",
          [r["id"] for r in revs] == [pin["head_revision"]] and f["headRevisionId"] == pin["head_revision"], key)
    check("Drive record: the file's pinned modification time", f["modifiedTime"] == pin["modified"], key)
    check("Drive record: the pinned size", str(f["size"]) == str(pin["size"]), key)
    check("Drive record: Drive gives an MD5 checksum", bool(re.fullmatch(r"[0-9a-f]{32}", str(f["md5Checksum"]))), key)
    META[key] = {"md5": f["md5Checksum"], "revision_time_seen": revision_time_seen(pin, revs)}
def preflight():
    """Every input's Drive record, before any file is opened."""
    for k in PINS: check_metadata(k)
def read_bound(key):
    """Read the file once (its Drive record was already checked) and return those exact bytes if they are Drive's stored version (everything is parsed from them)."""
    pin = PINS[key]; path = f"{DRIVE_BASE}/{pin['path']}"
    check("inputs: every Drive record was checked before any file was opened", set(META) == set(PINS), key)
    INPUT_ORDER.append(("read", key))
    check("inputs: the file is at its expected place", os.path.isfile(path), key)
    with open(path, "rb") as fh: data = fh.read()
    check("inputs: the bytes read here have the pinned size", len(data) == pin["size"], key)
    md5 = hashlib.md5(data).hexdigest(); sha = hashlib.sha256(data).hexdigest()
    check("inputs: the bytes read here are Drive's stored version (MD5 against Drive's own checksum)", md5 == META[key]["md5"], key)
    if pin.get("sha256"): check("inputs: the bytes match the SHA-256 of the copy made before this review", sha == pin["sha256"], key)
    BOUND[key] = {"sha256": sha, "md5": md5, "size": len(data), "drive_head_revision": pin["head_revision"], "drive_modified": pin["modified"],
                  "revision_time_seen": META[key]["revision_time_seen"]}
    return data

# ---------------- strict parsing (every table is read twice from the same bytes: as written, and as the earlier runs read it) ----------------
def header_of(data):
    first = data.split(b"\n", 1)[0].decode("utf-8").rstrip("\r"); return next(csv.reader([first]))
def read_raw(data): return pd.read_csv(io.BytesIO(data), dtype=str, keep_default_na=False, na_filter=False)
def read_num(data): return pd.read_csv(io.BytesIO(data), dtype={"case": str})
def raw_numbers(s, allow_empty=False):
    s = s.astype(str).str.strip(); ok = s.str.match(NUM_RE.pattern)
    return ok | (s == "") if allow_empty else ok
def two_reads(key, data, cols, exact=False):
    hdr = header_of(data)
    check("tables: no repeated column names", len(hdr) == len(set(hdr)), key)
    if exact: check("tables: the exact column list", hdr == cols, key)
    else: check("tables: every needed column is present", all(c in hdr for c in cols), key)
    raw, num = read_raw(data), read_num(data)
    check("tables: both reads agree on columns, rows and patient keys", list(raw.columns) == list(num.columns) == hdr and len(raw) == len(num) and (raw.case.values == num.case.astype(str).values).all(), key)
    return raw, num
def whole(v, lo, hi): v = np.asarray(v, float); return np.isfinite(v).all() and (v == np.round(v)).all() and (v >= lo).all() and (v <= hi).all()
def dice_of(k, tp, n): return np.where(k + n > 0, 2 * tp / np.where(k + n > 0, k + n, 1), 1.0)

# ---------------- statistics (fixed in the prespec) ----------------
def auc(score, y):
    y = np.asarray(y, bool); n1 = int(y.sum()); n0 = y.size - n1
    if n1 == 0 or n0 == 0: return None
    r = rankdata(np.asarray(score, float)); return float((r[y].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))
def boot_diff(v, g):
    """Mean in group g minus mean in the rest, 95% percentile interval from NBOOT resamples within each group (fresh generator, seed SEED). Unrounded."""
    v, g = np.asarray(v, float), np.asarray(g, bool); h, o = v[g], v[~g]
    out = {"n_hard": int(len(h)), "n_others": int(len(o))}
    if len(h) < 2 or len(o) < 2: return {**out, "difference": None, "ci95": [None, None]}
    rng = np.random.default_rng(SEED)
    d = h[rng.integers(0, len(h), (NBOOT, len(h)))].mean(1) - o[rng.integers(0, len(o), (NBOOT, len(o)))].mean(1)
    return {**out, "mean_hard": float(h.mean()), "mean_others": float(o.mean()), "difference": float(h.mean() - o.mean()),
            "ci95": [float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))]}
def perm_p(v, g):
    v, g = np.asarray(v, float), np.asarray(g, bool); obs = abs(v[g].mean() - v[~g].mean()); rng = np.random.default_rng(SEED); k = 0
    for _ in range(NPERM):
        s = rng.permutation(g); k += abs(v[s].mean() - v[~s].mean()) >= obs - 1e-12
    return float((k + 1) / (NPERM + 1))
def classify(ci):
    """On the UNROUNDED limits. A limit exactly 0 counts as including 0."""
    lo, hi = ci
    if lo is None or hi is None: return "not shown"
    return "above 0" if lo > 0 else ("below 0" if hi < 0 else "includes 0")
READING = {"above 0": "In these development patients, the mean Brier loss of O3's saved held-out predictions was higher in the shared-hard group than in the other patients. Descriptive and exploratory.",
           "below 0": "In these development patients, the mean Brier loss of O3's saved held-out predictions was lower in the shared-hard group than in the other patients. Descriptive and exploratory.",
           "includes 0": "Inconclusive: the interval includes 0."}
def disp(x):
    """For display only: 4 decimals, or 2 significant figures below 0.01 so that a value near 0 keeps its sign."""
    if x is None: return None
    x = float(x)
    if x == 0: return "0"
    return f"{x:.4f}" if abs(x) >= 0.01 else np.format_float_positional(x, precision=2, unique=False, fractional=False, trim="-")
WHAT_THIS_IS = ("This compares the mean per-patient Brier loss of O3's saved held-out predictions between development patients whom at least four of the five single infarct models found hard "
                "(shared-hard) and the other development patients. It is not an overlap of two lists of hard patients, it does not show a mechanism, and it does not "
                "explain any difference in O3's accuracy between development and test patients.")
MECHANISM = "The clinical model used no imaging; a pattern could reflect shared characteristics, outcome mix, selection or chance."
INTERVAL_NOTE = (f"95% percentile bootstrap, {NBOOT} resamples drawn within each group, seed {SEED}. It treats O3's saved held-out predictions as fixed: it leaves out "
                 "the uncertainty from refitting the models, the correlation that cross-validation creates between patients, and the choice of the shared-hard rule. "
                 "It describes these patients; it is not a confirmatory test.")
SECONDARY_NOTE = "Secondary results are small, unstable and not adjusted for confounders or for multiple comparisons. No reading rule applies to them."
SHUFFLE_NOTE = f"{NPERM} shuffles of the shared-hard label among the analysed patients: a descriptive sensitivity check, not a confirmatory p-value."
NOT_SHOWN = "not shown: a group, or the rest of its group, has fewer than 5 patients"
NOT_SHOWN_CLASS = "not shown: fewer than 5 good or 5 poor outcomes in a group"

# ---------------- private provisional aggregates (nothing is prepared for release) ----------------
BINDING_NOTE = ("Each input matched Drive's record of its one stored version (revision, file time, size and checksum). That attests to these saved files, not that the "
                "original runs assigned every value to the right patient; the reproduced aggregates corroborate the files but cannot prove which patient each row belongs to.")
PROVISIONAL_STATUS = ("PRIVATE provisional aggregates with exact counts and secondary results, awaiting review. They stay in this attempt's private/ folder and are never "
                      "circulated. Nothing from this check is prepared for release; any release would be a later, separate step with its own review.")
def stat_block(d, ok, why=NOT_SHOWN, with_class=False):
    if not ok or d.get("difference") is None: return {"shown": False, "why": why}
    b = {"shown": True, "n_shared_hard": d["n_hard"], "n_others": d["n_others"], "mean_shared_hard": disp(d["mean_hard"]), "mean_others": disp(d["mean_others"]),
         "difference": disp(d["difference"]), "ci95": [disp(d["ci95"][0]), disp(d["ci95"][1])]}
    if with_class: c = classify(d["ci95"]); b.update({"class": c, "reading": READING[c]})
    return b
PROVISIONAL_KEYS = {"notebook", "attempt", "test_mode", "status", "prespec_sha256", "code_sha256", "post_hoc_exploratory", "population", "what_this_is", "inputs_bound", "checks",
                    "cohort", "primary", "interval_note", "secondary", "secondary_note", "caveats"}
COHORT_KEYS = {"development", "with_reference_infarct", "with_3m_mrs", "analysed", "analysed_shared_hard", "analysed_others",
               "with_reference_infarct_but_no_3m_mrs", "with_3m_mrs_but_no_reference_infarct"}
def no_floats_and_small_cells(obj, label):
    bad = []
    def walk(o, path):
        if isinstance(o, dict):
            if o.get("shown") is False and set(o) != {"shown", "why"}: bad.append(path + " (a hidden block carries values)")
            if o.get("shown") is True:
                ns = [v for k, v in o.items() if k.startswith("n_")]
                if (not ns and "group_sizes" not in o) or any((not isinstance(v, int)) or v < MIN_N for v in ns): bad.append(path + " (a shown block has a group under 5)")
            for k, v in o.items(): walk(v, f"{path}.{k}")
        elif isinstance(o, list):
            for i, v in enumerate(o): walk(v, f"{path}[{i}]")
        elif isinstance(o, float): bad.append(path + " (an unrounded number)")
    walk(obj, label)
    return bad
def verify_provisional(obj):
    """Allowlisted keys; every shown statistic meets the rules; nothing identifies a patient (private tier, so exact counts are allowed)."""
    check("provisional: only allowlisted keys", set(obj) == PROVISIONAL_KEYS and set(obj["cohort"]) == COHORT_KEYS, "")
    check("provisional: every count is a whole number", all(isinstance(v, int) for v in obj["cohort"].values()), "")
    bad = no_floats_and_small_cells({k: v for k, v in obj.items() if k not in ("cohort", "checks")}, "provisional")
    check("provisional: every shown statistic has at least 5 patients in each group it describes, and hidden blocks carry no values", not bad, "; ".join(bad))
    check("provisional: no patient identifier or pseudonym", not ANY_ID.search(json.dumps(obj)), "")


# ---------------- completion: an attempt counts only if its COMPLETE.json verifies against exactly the three private files ----------------
EXPECTED_FILES = ["private/joined_per_patient_PRIVATE.csv", "private/provisional_PRIVATE.json", "private/overlap_receipt_PRIVATE.json"]
MARKER_KEYS = {"attempt", "notebook", "status", "files"}
def sha_of(path): return hashlib.sha256(open(path, "rb").read()).hexdigest()
def folder_files(d):
    """Every file under d, as paths relative to d, and whether any folder other than private/ is there."""
    out, other_dirs = set(), False
    for root, dirs, fns in os.walk(d):
        rel_root = os.path.relpath(root, d)
        if rel_root not in (".", "private"): other_dirs = True
        out |= {fn if rel_root == "." else f"{rel_root}/{fn}" for fn in fns}
    return out, other_dirs
def payload_status(d, files, expect=None, marker_written=True):
    """'ok' only if the folder holds exactly the three private files (and COMPLETE.json, once it is written) and nothing else, each file read once has the digest in
    files (and the digest captured in memory, when given), and the receipt and the provisional file, parsed from those same bytes, name this attempt and notebook; the
    receipt must also record a run that did not stop and the same digests for the other two files. Otherwise the reason. Run on the current attempt only: before
    COMPLETE.json is written (files = the digests captured when each file was read back) and again after it (files = what COMPLETE.json lists)."""
    name, listed_in = os.path.basename(os.path.normpath(d)), ("COMPLETE.json" if marker_written else "the digests captured when each was written")
    try:
        if not isinstance(files, dict) or set(files) != set(EXPECTED_FILES): return "the listed files are not exactly the three private files"
        present, other_dirs = folder_files(d)
        if other_dirs or present != set(EXPECTED_FILES) | ({"COMPLETE.json"} if marker_written else set()): return "the folder does not hold exactly the listed files"
        data = {}
        for rel in EXPECTED_FILES:
            data[rel] = open(f"{d}/{rel}", "rb").read(); h = hashlib.sha256(data[rel]).hexdigest()
            if h != files[rel]: return f"a listed file differs from {listed_in}"
            if expect is not None and expect.get(rel) != h: return "a listed file differs from the digest captured when it was read back"
        rc = json.loads(data["private/overlap_receipt_PRIVATE.json"]); pv = json.loads(data["private/provisional_PRIVATE.json"])
        if not isinstance(rc, dict) or rc.get("attempt") != name or rc.get("notebook") != NOTEBOOK_VERSION or "stopped" not in rc or rc["stopped"] is not None:
            return "the receipt is not this attempt's, or records a run that stopped"
        if rc.get("written_digests") != {k: files[k] for k in EXPECTED_FILES[:2]}: return "the receipt records other digests"
        if not isinstance(pv, dict) or pv.get("attempt") != name or pv.get("notebook") != NOTEBOOK_VERSION: return "the provisional file is not this attempt's"
    except Exception as e:
        return type(e).__name__
    return "ok"
def attempt_status(d, expect=None):
    """'complete' only if COMPLETE.json has exactly its fields, names this attempt and notebook, lists exactly the three private files, and the files then pass
    payload_status against what it lists. Opens the attempt's files, so it is used on the current attempt only (or on a named older attempt, as a separately
    approved check); earlier attempts are only listed, by earlier_attempts()."""
    mk = f"{d}/COMPLETE.json"; name = os.path.basename(os.path.normpath(d))
    if not os.path.isfile(mk): return "incomplete: no COMPLETE.json"
    try:
        m = json.loads(open(mk, "rb").read())
        if not isinstance(m, dict) or set(m) != MARKER_KEYS: return "incomplete: COMPLETE.json does not have exactly its expected fields"
        if m["status"] != "complete" or m["attempt"] != name or m["notebook"] != NOTEBOOK_VERSION: return "incomplete: COMPLETE.json is not this attempt's or this notebook's"
        files = m["files"]
        if not isinstance(files, dict) or set(files) != set(EXPECTED_FILES): return "incomplete: COMPLETE.json does not list exactly the three private files"
    except Exception as e:
        return f"incomplete: {type(e).__name__}"
    st_ = payload_status(d, files, expect, marker_written=True)
    return "complete" if st_ == "ok" else f"incomplete: {st_}"
def earlier_attempts(ho):
    """Earlier attempt folders, listed from their names only: for each, whether a COMPLETE.json file is there. Opens no file in them and verifies nothing."""
    return [(x, "marker present, not verified" if os.path.isfile(f"{ho}/{x}/COMPLETE.json") else "marker absent")
            for x in sorted(os.listdir(ho) if os.path.isdir(ho) else []) if os.path.isdir(f"{ho}/{x}")]
def write_read_back(write, path):
    """Write a file, then read it back once and return the SHA-256 of the bytes read back."""
    write(path); return sha_of(path)

CODE_FILE = globals().get("__file__")
STAMP = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d-%H%M%S")
ATTEMPT = f"{STAMP}-{secrets.token_hex(3)}"
HO = f"{DRIVE_BASE}/hard-outcome-overlap-PRIVATE"
OUT = f"{HO}/{ATTEMPT}"; PRIV = f"{OUT}/private"

ACCESS = {"inputs": "Drive API, file records only (files.get and revisions.list), with read-only metadata access requested; no input file is opened",
          "note": "Google Drive is mounted only to write this note"}
PREFLIGHT_STATUS = "metadata only, awaiting review: the full check needs this note's SHA-256 in APPROVED_PREFLIGHT_SHA256 and Partho's separate yes"
CODE_SHA256 = hashlib.sha256(open(CODE_FILE, "rb").read()).hexdigest() if CODE_FILE and os.path.exists(CODE_FILE) else None
CODE_DIGEST_KNOWN = bool(re.fullmatch(r"[0-9a-f]{64}", str(CODE_SHA256)))
def run_preflight():
    """Metadata only: checks Drive's record of all seven inputs against the pinned anchors, opens no input file, makes no attempt folder, writes one note for review."""
    if not CODE_DIGEST_KNOWN:
        raise SystemExit("This code's own SHA-256 could not be worked out (run it from its file, as the notebook does). No Drive record was asked for and no note was written.")
    os.makedirs(HO, exist_ok=True)
    say("metadata preflight: checking Drive's record of all seven inputs (no file contents are read)")
    stopped = None
    try: preflight()
    except CheckFailed as e: stopped = f"stopped at a check: {e}"
    except Exception as e: stopped = f"stopped at an error: {type(e).__name__}"
    note = {"notebook": NOTEBOOK_VERSION, "mode": "metadata preflight", "note_id": ATTEMPT, "stamp": STAMP, "test_mode": TEST_MODE, "code_sha256": CODE_SHA256, "prespec_sha256": PRESPEC_SHA256,
            "status": PREFLIGHT_STATUS, "access": ACCESS, "api_methods_called": sorted(set(API_CALLS)),
            "result": "all anchors passed" if stopped is None else stopped, "files_opened": [k for kind, k in INPUT_ORDER if kind == "read"],
            "inputs": {k: {"anchors": "passed", "drive_md5": v["md5"], "revision_time_seen": v["revision_time_seen"]} for k, v in META.items()},
            "details": DETAILS}
    path = f"{HO}/preflight-{ATTEMPT}.json"
    note_sha = write_read_back(lambda p_: jdump(note, p_), path)
    for k, v in META.items(): say(f"  {PINS[k]['name']}: anchors passed; Drive's revision time matches {v['revision_time_seen']['matches']}")
    if stopped:
        say(stopped); say(f"The note hard-outcome-overlap-PRIVATE/preflight-{ATTEMPT}.json names the check (file records only) and is awaiting review.")
        raise SystemExit("preflight stopped (see above)")
    say(f"preflight passed for all {len(META)} inputs. The note hard-outcome-overlap-PRIVATE/preflight-{ATTEMPT}.json holds file records only (no patient data) "
        f"and is awaiting review. Its SHA-256 is {note_sha}. The full check runs only after review, with that SHA-256 in APPROVED_PREFLIGHT_SHA256 and Partho's separate yes.")

def approved_preflight():
    """The full check's starting point: exactly one preflight note in hard-outcome-overlap-PRIVATE/ with the approved SHA-256, whose contents (parsed from the same bytes)
    show this build (by this code's own SHA-256, which must be known) and mode, both Drive API methods called, all seven inputs with a well-formed record each, no file
    opened and every anchor passed. Runs before any folder is made or any file is opened; stops the run otherwise. The same note may start a later attempt, but only
    with a fresh yes for that attempt; the receipt records the note's SHA-256 and the new attempt, and nothing retries on its own."""
    if not re.fullmatch(r"[0-9a-f]{64}", APPROVED_PREFLIGHT_SHA256):
        raise SystemExit("The full check needs the reviewed preflight note's SHA-256 in APPROVED_PREFLIGHT_SHA256. Nothing was opened and no folder was made.")
    if not CODE_DIGEST_KNOWN:
        raise SystemExit("This code's own SHA-256 could not be worked out (run it from its file, as the notebook does). Nothing was opened and no folder was made.")
    found = []
    for fn in sorted(os.listdir(HO) if os.path.isdir(HO) else []):
        if re.fullmatch(r"preflight-[0-9]{8}-[0-9]{6}-[0-9a-f]{6}\.json", fn) and os.path.isfile(f"{HO}/{fn}"):
            data = open(f"{HO}/{fn}", "rb").read()
            if hashlib.sha256(data).hexdigest() == APPROVED_PREFLIGHT_SHA256: found.append((fn, data))
    if len(found) != 1:
        raise SystemExit(f"No single preflight note with the approved SHA-256 was found in hard-outcome-overlap-PRIVATE/ ({len(found)} found). Nothing was opened and no folder was made.")
    fn, data = found[0]
    try: n = json.loads(data)
    except Exception: n = None
    ok = (isinstance(n, dict) and n.get("notebook") == NOTEBOOK_VERSION and n.get("mode") == "metadata preflight" and fn == f"preflight-{n.get('note_id')}.json"
          and n.get("test_mode") is TEST_MODE
          and CODE_DIGEST_KNOWN and n.get("code_sha256") == CODE_SHA256 and n.get("prespec_sha256") == PRESPEC_SHA256 and n.get("result") == "all anchors passed"
          and n.get("files_opened") == [] and n.get("details") == [] and n.get("access") == ACCESS
          and n.get("api_methods_called") == sorted(API_METHODS)
          and isinstance(n.get("inputs"), dict) and set(n["inputs"]) == set(PINS)
          and all(isinstance(v, dict) and set(v) == {"anchors", "drive_md5", "revision_time_seen"} and v["anchors"] == "passed"
                  and re.fullmatch(r"[0-9a-f]{32}", str(v["drive_md5"])) and revision_time_well_formed(v["revision_time_seen"]) for v in n["inputs"].values()))
    if not ok:
        raise SystemExit(f"The approved preflight note {fn} does not show this build and mode, all seven inputs, no file opened and every anchor passed. "
                         "Nothing was opened and no folder was made.")
    return {"file": fn, "sha256": APPROVED_PREFLIGHT_SHA256, "note": n}

def main():
    if PREFLIGHT_ONLY: return run_preflight()
    for p_ in PINS.values():
        assert not os.path.abspath(HO).startswith(os.path.abspath(f"{DRIVE_BASE}/{p_['path'].split('/')[0]}") + os.sep), "outputs must not go inside an input folder"
    AP = approved_preflight()                                                       # before any folder is made or any file is opened
    say(f"starting from the approved preflight note {AP['file']}")
    R = {"notebook": NOTEBOOK_VERSION, "attempt": ATTEMPT, "test_mode": TEST_MODE, "prespec_sha256": PRESPEC_SHA256, "prespec_earlier_sha256": PRESPEC_EARLIER_SHA256, "runs": RUNS,
         "code_sha256": CODE_SHA256, "post_hoc_exploratory": True, "approved_preflight": AP, "access": ACCESS}
    R["earlier_attempts_listed"] = [{"attempt": x, "marker": m_} for x, m_ in earlier_attempts(HO)]      # names only: nothing inside them is opened
    for e_ in R["earlier_attempts_listed"]: say(f"earlier attempt {e_['attempt']}: {e_['marker']}; nothing in it is opened or copied here")
    os.makedirs(OUT, exist_ok=False); os.makedirs(PRIV)
    say(f"attempt {ATTEMPT}: outputs go to hard-outcome-overlap-PRIVATE/{ATTEMPT}/")
    STOPPED, joined, prov = None, f"{PRIV}/joined_per_patient_PRIVATE.csv", f"{PRIV}/provisional_PRIVATE.json"
    receipt, marker = f"{PRIV}/overlap_receipt_PRIVATE.json", f"{OUT}/COMPLETE.json"
    try:
        # ---------------- 1. every input's Drive record, before any file is opened; then the roster first ----------------
        say("1/6 checking Drive's record of every input against its pinned version and the approved preflight note (metadata only)")
        preflight()
        for k in PINS:
            check("Drive record: each input's fresh record matches the approved preflight note (Drive's checksum)", META[k]["md5"] == AP["note"]["inputs"][k]["drive_md5"], k)
        R["revision_time_as_in_approved_note"] = {k: META[k]["revision_time_seen"] == AP["note"]["inputs"][k].get("revision_time_seen") for k in PINS}   # recorded, not enforced
        B = {"roster": read_bound("roster")}

        # ---------------- 2. the development roster, pinned independently ----------------
        say("2/6 roster, receipts and tables")
        man = json.loads(B["roster"]); cfg = man.get("config", {})
        check("roster: the Sprint 8 manifest reproduces its recorded fingerprint",
              man.get("fingerprint") == ROSTER_FINGERPRINT and hashlib.sha256(json.dumps(cfg, sort_keys=True, default=str).encode()).hexdigest()[:10] == ROSTER_FINGERPRINT, "")
        roster = cfg.get("cases", [])
        check("roster: the recorded number of development patients, each a well-formed, unique ID",
              isinstance(roster, list) and len(roster) == RECORDED["development"] and len(set(roster)) == len(roster) and all(isinstance(c, str) and ID_RE.match(c) for c in roster), "")
        DEV = sorted(roster); DEVSET = set(DEV); PSEUDO = {c: f"D{i:03d}" for i, c in enumerate(DEV, 1)}     # the predictability run's pseudonyms, in roster order
        for k in PINS:
            if k != "roster": B[k] = read_bound(k)

        # ---------------- 3. receipts (pinned by SHA-256 as well) ----------------
        rp = json.loads(B["predictability receipt"]); fr = json.loads(B["follow-up receipt"]); sm = json.loads(B["outcome summary"])
        check("predictability receipt: the approved run and code, real data, 0 failed checks",
              rp.get("notebook") == NOTEBOOKS["predictability"] and rp.get("stamp") == RUNS["predictability"] and rp.get("code_sha256") == CODE_SHA["predictability"]
              and rp.get("test_mode") is False and sum(v["failed"] for v in rp["checks"].values()) == 0, "")
        check("follow-up receipt: the approved run and code, real data, 0 failed checks, shared-hard section completed, built on this predictability run",
              fr.get("notebook") == NOTEBOOKS["followup"] and fr.get("stamp") == RUNS["followup"] and fr.get("code_sha256") == CODE_SHA["followup"] and fr.get("test_mode") is False
              and sum(v["failed"] for v in fr["checks"].values()) == 0 and fr["results"]["sections"].get("Q4 shared-hard profiles and error types") == "completed"
              and fr["results"].get("predictability_run") == RUNS["predictability"], "")
        check("outcome summary: the expected run, cohort counts as recorded, set A3 is O3",
              sm.get("notebook_version") == NOTEBOOKS["outcome"] and sm.get("stamp") == RUNS["outcome"] and sm["cohort"]["development"] == RECORDED["development"]
              and sm["cohort"]["with_3m_mrs"] == RECORDED["with_3m_mrs"] and sm["cohort"]["good_outcome"] == RECORDED["good_outcome"]
              and list(sm["results"][OUTCOME_SET]["features"]) == O3_FEATURES, "")

        # ---------------- 4. predictability tables: strict validation ----------------
        rraw, rows = two_reads("predictability rows", B["predictability rows"], ROWS_COLUMNS, exact=True)
        check("rows: every patient key is a well-formed roster ID", rraw.case.map(lambda c: bool(ID_RE.match(c)) and c in DEVSET).all(), "")
        check("rows: numbers as written (counts, volume, Dice, fold)", all(raw_numbers(rraw[c]).all() for c in ["fold", "K", "tp", "N", "N_M", "voxel_ml", "dice"]), "")
        check("rows: known rows, panels and amounts", rraw.row.isin(PANEL99 + PANEL40).all() and rraw.amount.isin(AMOUNTS).all()
              and (rraw.panel == np.where(rraw.row.isin(PANEL99), "99", "40")).all(), "")
        check("rows: one per (row, amount, patient)", not rraw.duplicated(["row", "amount", "case"]).any(), "")
        K, tp, N, NM, vml, dc, fo = (rows[c].astype(float).values for c in ["K", "tp", "N", "N_M", "voxel_ml", "dice", "fold"])
        check("rows: counts are whole numbers with 0 <= true positives <= both counts, and in-mask truth <= truth", whole(K, 0, 1e12) and whole(tp, 0, 1e12) and whole(N, 0, 1e12)
              and whole(NM, 0, 1e12) and (tp <= K).all() and (tp <= N).all() and (NM <= N).all(), "")
        check("rows: voxel volume finite and positive; fold 0 to 4", np.isfinite(vml).all() and (vml > 0).all() and whole(fo, 0, 4), "")
        check("rows: Dice finite, in [0, 1] and equal to the Dice its counts give", np.isfinite(dc).all() and (dc >= 0).all() and (dc <= 1).all()
              and np.allclose(dc, dice_of(K, tp, N), rtol=0, atol=1e-12), "")
        per_case = rows.assign(dev_patient=rraw.dev_patient.values).groupby("case").agg(N=("N", "nunique"), v=("voxel_ml", "nunique"), f=("fold", "nunique"), d=("dev_patient", "nunique"))
        check("rows: each patient has one truth count, voxel volume, fold and pseudonym across all rows", (per_case == 1).all().all(), "")
        first = rows.assign(dev_patient=rraw.dev_patient.values).drop_duplicates("case").set_index("case")
        check("rows: each patient's pseudonym is the one the predictability run gave them (roster order)", all(first.loc[c, "dev_patient"] == PSEUDO[c] for c in first.index), "")
        P40 = {c for c in DEV if int(first.loc[c, "fold"]) in (0, 1)} if set(first.index) == DEVSET else set()
        for r_ in PANEL99 + PANEL40:
            for an in AMOUNTS:
                want = DEVSET if r_ in PANEL99 else P40
                check("rows: each row and amount covers exactly its expected patients (99, or the folds 0-1 patients)", set(rows.case[(rows.row == r_) & (rows.amount == an)]) == want, f"{r_} {an}")
        fraw, fac = two_reads("predictability factors", B["predictability factors"], FACTOR_COLUMNS)
        check("factors: one row per roster patient, keys well formed", fraw.case.is_unique and set(fraw.case) == DEVSET and fraw.case.map(lambda c: bool(ID_RE.match(c))).all(), "")
        check("factors: numbers as written", raw_numbers(fraw.fold).all() and raw_numbers(fraw.true_ml).all()
              and all(raw_numbers(fraw[c], allow_empty=True).all() for c in Q4_MEDIAN_FACTORS), "")
        fac = fac.assign(dev_patient=fraw.dev_patient.values).set_index("case")
        tml = fac.true_ml.astype(float)
        check("factors: reference volume finite and >= 0", np.isfinite(tml.values).all() and (tml.values >= 0).all(), "")
        check("factors: lesion pieces whole numbers where present", whole(pd.to_numeric(fac.lesion_pieces).dropna().values, 0, 1e9), "")
        check("factors: fold a whole number 0 to 4 (checked before it is compared with the rows table)", whole(pd.to_numeric(fac.fold).values, 0, 4), "")
        omf = pd.to_numeric(fac.outside_mask_fraction).dropna().values
        check("factors: share outside the mask finite and in [0, 1] where present", np.isfinite(omf).all() and (omf >= 0).all() and (omf <= 1).all(), "")
        vols = np.concatenate([pd.to_numeric(fac[c_]).dropna().values for c_ in ("core_ml", "tmax6_ml")])
        check("factors: core-rule and Tmax > 6 s volumes finite and >= 0 where present", np.isfinite(vols).all() and (vols >= 0).all(), "")
        check("factors and rows agree for every patient: fold, pseudonym, and reference volume = truth count x voxel volume",
              all(int(fac.loc[c, "fold"]) == int(first.loc[c, "fold"]) and fac.loc[c, "dev_patient"] == first.loc[c, "dev_patient"]
                  and close(tml[c], first.loc[c, "N"] * first.loc[c, "voxel_ml"]) for c in DEV), "")

        # ---------------- 5. reproduce the recorded aggregates, then the shared-hard label ----------------
        say("3/6 reproducing the earlier runs' recorded aggregates")
        a4 = rp["results"]["A4"]
        for r_ in A4_ROWS:
            for k in FOLDS:
                v_ = rows.dice[(rows.row == r_) & (rows.amount == "S_TD") & (rows.fold == k)].astype(float).mean()
                check("predictability receipt: per-fold mean Dice at S_TD reproduced (recorded to 4 decimals)", abs(v_ - a4[f"{r_} fold {k} mean at S_TD"]["value"]) <= 5e-5 + 1e-9, f"{r_} fold {k}")
        L = fac[tml > 0]
        W = rows[rows.row.isin(SINGLE99) & (rows.amount == "S_TD")].pivot(index="case", columns="row", values="dice").reindex(L.index)[SINGLE99].astype(float)
        bq = pd.DataFrame({m: W[m] <= np.percentile(W[m], 25) for m in W.columns}); hard = bq.sum(axis=1) >= len(SINGLE99) - 1     # the follow-up r1b rule
        size_group = pd.Series([group_of(float(v)) for v in L.true_ml], index=L.index)
        q4 = fr["results"]["Q4"]
        check("shared-hard label: the recomputed count, cohort and size groups equal the follow-up run's record and the prespec",
              int(hard.sum()) == int(q4["shared_hard"]) == RECORDED["shared_hard"] and len(L) == int(q4["lesion_patients"]) == RECORDED["lesion_patients"]
              and {str(k): int(v) for k, v in size_group[hard].value_counts().items()} == {str(k): int(v) for k, v in q4["shared_hard_by_size_group"].items()} == RECORDED["shared_hard_by_size_group"]
              and {str(k): int(v) for k, v in size_group.value_counts().items()} == {str(k): int(v) for k, v in q4["size_group_counts"].items()}, "")
        for f_ in Q4_MEDIAN_FACTORS:
            for j, sel in ((0, hard.values), (1, ~hard.values)):
                v_ = pd.to_numeric(L[f_][sel], errors="coerce").dropna().values
                check("shared-hard label: the group's factor medians equal the follow-up run's record (corroborates the group; medians cannot prove who is in it)",
                      len(v_) > 0 and close(float(np.median(v_)), q4["medians_all"][f_][j]), f"{f_} {j}")
        say("4/6 outcome table")
        oraw, pp = two_reads("outcome per-patient", B["outcome per-patient"], OUTCOME_COLUMNS)
        check("outcome table: one row per patient, each a well-formed roster ID, the recorded count",
              oraw.case.is_unique and oraw.case.map(lambda c: bool(ID_RE.match(c)) and c in DEVSET).all() and len(oraw) == RECORDED["with_3m_mrs"], "")
        gsp = set(oraw.good.str.strip())
        check("outcome table: the good-outcome column, as written, uses one spelling of 0 and 1", any(gsp <= set(s) for s in GOOD_SPELLINGS), "")
        y = oraw.good.str.strip().map(lambda s: 1 if s in ("1", "1.0", "True") else 0).astype(int).values
        check("outcome table: numbers as written", all(raw_numbers(oraw[c]).all() for c in OUTCOME_COLUMNS[1:] if c != "good"), "")
        m = pp.mrs_3m.astype(float).values; p = pp[f"oof_p_good_{OUTCOME_SET}"].astype(float).values; mp = pp[f"oof_mrs_pred_{OUTCOME_SET}"].astype(float).values
        check("outcome table: three-month and predicted mRS whole numbers 0 to 6; probabilities finite in [0, 1]", whole(m, 0, 6) and whole(mp, 0, 6)
              and np.isfinite(p).all() and (p >= 0).all() and (p <= 1).all(), "")
        check("outcome table: good outcome = mRS 0 to 2", np.array_equal(y, (m <= GOOD_MRS_MAX).astype(int)), "")
        res = sm["results"][OUTCOME_SET]; rec = {"auc": auc(p, y), "brier": float(np.mean((p - y) ** 2)), "mae": float(np.mean(np.abs(mp - m)))}
        check("outcome table: reproduces O3's recorded AUC, Brier score and 0 to 6 error (summary and prespec)",
              abs(rec["auc"] - res["logistic_tuned"]["auc"]) <= TOL and abs(rec["auc"] - RECORDED["o3_auc"]) <= TOL and abs(rec["brier"] - res["logistic_tuned"]["brier"]) <= TOL
              and abs(rec["brier"] - RECORDED["o3_brier"]) <= TOL and abs(rec["mae"] - res["ordinal_tuned"]["mae"]) <= TOL and abs(rec["mae"] - RECORDED["o3_mae"]) <= TOL, "")
        check("outcome table: reproduces the recorded mRS counts and O3's table of true against predicted mRS",
              {str(int(k)): int(v) for k, v in pd.Series(m).value_counts().items()} == {str(k): int(v) for k, v in sm["cohort"]["mrs_counts"].items() if int(v) > 0}
              and np.array_equal(pd.crosstab(pd.Categorical(m, categories=range(7)), pd.Categorical(mp, categories=range(7)), dropna=False).values,
                                 np.asarray(sm["mrs_confusion_counts"][OUTCOME_SET], int)), "")
        pp = pd.DataFrame({"good": y, "p": p, "mrs_3m": m, "mrs_pred": mp}, index=oraw.case.values)

        # ---------------- 6. join and analyse ----------------
        say("5/6 joining and analysing")
        A = pp.join(pd.DataFrame({"hard": hard, "size_group": size_group, "true_ml": L.true_ml.astype(float)}), how="inner")
        C = {"development": len(DEV), "with_reference_infarct": int(len(L)), "with_3m_mrs": int(len(pp)), "analysed": int(len(A)),
             "analysed_shared_hard": int(A.hard.sum()), "analysed_others": int((~A.hard).sum()),
             "with_reference_infarct_but_no_3m_mrs": int(len(L) - len(A)), "with_3m_mrs_but_no_reference_infarct": int(len(pp) - len(A))}
        check("analysed set: the counts add up", C["analysed_shared_hard"] + C["analysed_others"] == C["analysed"] and A.index.isin(L.index).all() and A.index.isin(pp.index).all(), "")
        g = A.hard.values.astype(bool); yy = A.good.values.astype(int); pa = A.p.values; ma = A.mrs_3m.values; mpa = A.mrs_pred.values
        brier_i = (pa - yy) ** 2; abs_i = np.abs(mpa - ma)
        nh, no = int(g.sum()), int((~g).sum())
        ok_groups = nh >= MIN_N and no >= MIN_N
        cls = {nm: {"n": int(sel.sum()), "good": int(yy[sel].sum()), "poor": int(sel.sum() - yy[sel].sum())} for nm, sel in (("shared_hard", g), ("others", ~g))}
        ok_cls = {nm: v["good"] >= MIN_N and v["poor"] >= MIN_N for nm, v in cls.items()}
        small = A.true_ml.values < 5
        cells_small = [int((g & small).sum()), int((~g & small).sum()), int((g & ~small).sum()), int((~g & ~small).sum())]
        prim = boot_diff(brier_i, g)
        S = {"shuffle": perm_p(brier_i, g) if ok_groups else None, "abs_error_0_6": boot_diff(abs_i, g),
             "within_good": boot_diff(brier_i[yy == 1], g[yy == 1]), "within_poor": boot_diff(brier_i[yy == 0], g[yy == 0]),
             "under_5_ml": boot_diff(brier_i[small], g[small]), "classes": cls, "cells_under_5_ml": cells_small,
             "optimism": {nm: {"p_minus_observed": float(pa[sel].mean() - yy[sel].mean()), "pred_minus_true_0_6": float((mpa[sel] - ma[sel]).mean()),
                               "good_share": float(yy[sel].mean())} for nm, sel in (("shared_hard", g), ("others", ~g)) if sel.sum() > 0},
             "auc": {nm: auc(pa[sel], yy[sel]) for nm, sel in (("shared_hard", g), ("others", ~g))}}
        R.update({"cohort": C, "primary": prim, "secondary": S})                    # private: unrounded and unsuppressed

        # ---------------- tier 1: private provisional aggregates (exact counts; never circulated) ----------------
        strata_ok = ok_groups and all(v["good"] >= MIN_N and v["poor"] >= MIN_N for v in cls.values())        # all four outcome-by-group cells >= 5
        sec = {"shuffle_sensitivity": ({"shown": True, "n_shared_hard": nh, "n_others": no, "share_of_shuffles_at_least_as_far_from_0": disp(S["shuffle"]), "note": SHUFFLE_NOTE}
                                       if ok_groups else {"shown": False, "why": NOT_SHOWN}),
               "abs_error_0_6": stat_block(S["abs_error_0_6"], ok_groups),
               "predicted_minus_true_0_6_by_group": ({"shown": True, "n_shared_hard": nh, "n_others": no, "shared_hard": disp(S["optimism"]["shared_hard"]["pred_minus_true_0_6"]),
                                                      "others": disp(S["optimism"]["others"]["pred_minus_true_0_6"])} if ok_groups else {"shown": False, "why": NOT_SHOWN})}
        for nm in ("shared_hard", "others"):
            sec[f"outcome_mix_and_calibration_{nm}"] = ({"shown": True, "n_good": cls[nm]["good"], "n_poor": cls[nm]["poor"], "good_share": disp(S["optimism"][nm]["good_share"]),
                                                         "mean_predicted_minus_observed_good_share": disp(S["optimism"][nm]["p_minus_observed"]), "auc": disp(S["auc"][nm])}
                                                        if strata_ok else {"shown": False, "why": NOT_SHOWN_CLASS})       # both groups or neither, so one cannot be worked out from the other
        sec["primary_within_good_outcome"] = stat_block(S["within_good"], strata_ok, NOT_SHOWN_CLASS)
        sec["primary_within_poor_outcome"] = stat_block(S["within_poor"], strata_ok, NOT_SHOWN_CLASS)
        sec["primary_infarcts_under_5_ml"] = stat_block(S["under_5_ml"], all(c_ >= MIN_N for c_ in cells_small))
        measure = {"measure": "per-patient Brier loss (p - y)^2 of O3's averaged held-out probability of a good outcome (mRS 0 to 2)",
                   "statistic": "mean Brier loss in shared-hard patients minus the mean in the other patients"}
        PROV = {"notebook": NOTEBOOK_VERSION, "attempt": ATTEMPT, "test_mode": TEST_MODE, "status": PROVISIONAL_STATUS, "prespec_sha256": PRESPEC_SHA256, "code_sha256": R["code_sha256"],
                "post_hoc_exploratory": True, "population": "development patients only", "what_this_is": WHAT_THIS_IS, "inputs_bound": BINDING_NOTE,
                "checks": None, "cohort": C, "primary": {**measure, "result": stat_block(prim, ok_groups, with_class=True)},
                "interval_note": INTERVAL_NOTE, "secondary": sec, "secondary_note": SECONDARY_NOTE, "caveats": [MECHANISM]}
        if FAULT == "export_extra_key": PROV["patients"] = "x"
        if FAULT == "export_small_cell": PROV["secondary"]["abs_error_0_6"] = {"shown": True, "n_shared_hard": 3, "n_others": no, "difference": "0.1"}
        if FAULT == "export_id": PROV["caveats"].append("sub-fake99")
        if FAULT == "export_float": PROV["primary"]["result"]["difference_raw"] = 0.123
        if FAULT == "export_hidden_values": PROV["secondary"]["primary_within_poor_outcome"] = {"shown": False, "why": NOT_SHOWN_CLASS, "n_shared_hard": 3}
        verify_provisional({**PROV, "checks": {"passed": 0, "failed": 0}})

        # ---------------- private files, each read back; then the receipt; then COMPLETE.json, written last ----------------
        say("6/6 writing the private files, reading each back, then the receipt, then the completion marker")
        def write_joined(p_):
            tmp = p_ + ".tmp"; A.assign(brier_contribution=brier_i, abs_error_0_6=abs_i).to_csv(tmp); os.replace(tmp, p_)
        CAPTURED = {"private/joined_per_patient_PRIVATE.csv": write_read_back(write_joined, joined)}
        if FAULT == "hard_stop_mid_write": os._exit(3)                                              # test only: the runtime is lost here
        PROV["checks"] = {"passed_before_writing": sum(v["passed"] for v in CHECKS.values()), "failed": 0,
                          "completion": "this attempt is complete only if COMPLETE.json in its folder exists and verifies; without it nothing here may be copied"}
        verify_provisional(PROV)
        CAPTURED["private/provisional_PRIVATE.json"] = write_read_back(lambda p_: jdump(PROV, p_), prov)
        R.update({"stopped": None, "checks": CHECKS, "details_private": DETAILS, "inputs_bound_private": BOUND, "input_order": INPUT_ORDER,
                  "api_methods_called": sorted(set(API_CALLS)), "written_digests": dict(CAPTURED)})
        if FAULT == "receipt_other_digest": R["written_digests"] = {**CAPTURED, "private/provisional_PRIVATE.json": "0" * 64}
        CAPTURED["private/overlap_receipt_PRIVATE.json"] = write_read_back(lambda p_: jdump(R, p_), receipt)
        if FAULT == "leftover_before_marker": open(f"{PRIV}/stray.tmp", "w").write("x\n")
        if FAULT == "changed_before_marker": open(joined, "a").write(" ")
        pre_ = payload_status(OUT, dict(CAPTURED), expect=CAPTURED, marker_written=False)
        check("completion: before COMPLETE.json is written, the folder holds exactly the three private files, each matches the digest captured when it was read back, "
              "the receipt records those digests and a run that did not stop, and every file names this attempt", pre_ == "ok", pre_)
        if FAULT == "hard_stop_before_marker": os._exit(3)
        jdump({"attempt": ATTEMPT, "notebook": NOTEBOOK_VERSION, "status": "complete", "files": dict(CAPTURED)}, marker)
        if FAULT == "marker_mismatch": open(prov, "a").write(" ")
        if FAULT == "leftover_file": open(f"{PRIV}/stray.tmp", "w").write("x\n")
        st_ = attempt_status(OUT, expect=CAPTURED)
        check("completion: COMPLETE.json verifies against exactly the three private files and the digests captured when each was read back", st_ == "complete", st_)
    except CheckFailed as e:
        STOPPED = f"stopped at a check: {e}"
    except Exception as e:
        STOPPED = f"stopped at an error: {type(e).__name__}"; DETAILS.append({"error": sanitize(f"{type(e).__name__}: {e}")[:500]})
    finally:
        if STOPPED:
            if os.path.exists(marker): os.remove(marker)
            for f_ in (joined, joined + ".tmp", prov, prov + ".tmp", f"{PRIV}/stray.tmp"):
                if os.path.exists(f_): os.remove(f_)
            R.update({"stopped": STOPPED, "checks": CHECKS, "details_private": DETAILS, "inputs_bound_private": BOUND, "input_order": INPUT_ORDER,
                      "api_methods_called": sorted(set(API_CALLS))})
            R.pop("written_digests", None)
            jdump(R, receipt)
            jdump({"notebook": NOTEBOOK_VERSION, "attempt": ATTEMPT, "test_mode": TEST_MODE, "result": "STOPPED: this attempt is incomplete; its joined table and provisional file were removed",
                   "stopped": STOPPED}, f"{OUT}/STOPPED_note.json")
    nck = sum(v["passed"] for v in CHECKS.values())
    if STOPPED:
        say(STOPPED); say(f"This attempt is incomplete. The short note hard-outcome-overlap-PRIVATE/{ATTEMPT}/STOPPED_note.json names the check only and is awaiting review.")
        raise SystemExit("stopped (see above)")
    say(f"all {nck} checks passed and COMPLETE.json verifies. Everything in hard-outcome-overlap-PRIVATE/{ATTEMPT}/ is PRIVATE and awaiting review: do not send or copy "
        "any of it. No result is printed here; it is read only from the private files after the completion check, never from this notebook's output or a screenshot.")

if not globals().get("HO_DEFINE_ONLY"): main()
