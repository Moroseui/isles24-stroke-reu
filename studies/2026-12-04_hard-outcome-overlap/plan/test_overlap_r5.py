# Tests for the overlap check r5 on made-up data only (made-up patient IDs, a fake Drive API service; nothing real is read).
# Usage: python -I test_overlap_r5.py <code file> <work dir> [<full notebook> <preflight notebook>]
import os, sys, json, shutil, runpy, hashlib, copy, zipfile, re, io, contextlib, random, types, builtins
for v_ in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[v_] = "1"     # the hard-stop cases fork; keep numeric libraries single-threaded
import numpy as np, pandas as pd
def roc_auc_score(y, p):
    """Independent pairwise AUC (ties count half), not the rank formula the notebook uses."""
    y, p = np.asarray(y).astype(bool), np.asarray(p, float); a, b = p[y], p[~y]
    return float(((a[:, None] > b[None, :]).sum() + 0.5 * (a[:, None] == b[None, :]).sum()) / (len(a) * len(b)))
def brier_score_loss(y, p): return float(np.mean((np.asarray(p, float) - np.asarray(y, float)) ** 2))
CODE, WORK = sys.argv[1], sys.argv[2]
PASS, FAIL, NOTES = [], [], []
def ok(name, cond, detail=""):
    (PASS if cond else FAIL).append(name); print(("PASS " if cond else "FAIL ") + name + ("" if cond else f"  [{str(detail)[:300]}]"), flush=True)

RUNS = {"predictability": "20990101-000001", "followup": "20990101-000002", "outcome": "20990101-000003", "roster": "run-test000001"}
SHA = {"predictability": "a" * 64, "followup": "b" * 64}
SINGLE = ["A1", "A0_ct_maps", "A1_pnorm_v2", "tree", "tree_TD"]
PANEL99 = SINGLE + ["mean(tree, A1)", "mean(tree_TD, A1)"]
PANEL40 = ["A1b", "A1_multiwin", "A1_histeq", "A1_L", "A1_bigspec", "E6"]
AMOUNTS = ["S_TD", "S", "TRUE"]
ROWS_COLUMNS = ["row", "panel", "amount", "fold", "case", "dev_patient", "K", "tp", "N", "N_M", "voxel_ml", "dice"]
FACTORS5 = ["true_ml", "lesion_pieces", "outside_mask_fraction", "core_ml", "tmax6_ml"]
SEED = 20261203
ANY_ID = re.compile(r"sub-[A-Za-z]*\d+|\bD\d{3}\b")
BANNED = "re" + "serve"          # a word that must not appear in this check's outputs or notebook
def dice_of(k, tp, n): return 1.0 if k + n == 0 else 2.0 * tp / (k + n)
def size_of(ml): return "under 5 ml" if ml < 5 else ("5 to 50 ml" if ml < 50 else "50 ml or more")
def ref_hard(fac, rows):
    """Independent re-implementation of the follow-up rule: Dice at S_TD at or below the 25th percentile (linear) for >= 4 of 5 single models, among patients with a reference infarct."""
    f = fac.set_index("case"); L = [c for c in f.index if float(f.loc[c, "true_ml"]) > 0]
    cnt = {c: 0 for c in L}
    for m in SINGLE:
        d = {r.case: r.dice for r in rows[(rows.row == m) & (rows.amount == "S_TD")].itertuples()}
        v = np.array([d[c] for c in L]); q = np.percentile(v, 25)
        for c in L: cnt[c] += d[c] <= q
    return {c: cnt[c] >= 4 for c in L}, L

def make(seed=3, hard_poor=None, hard_with_mrs=None):
    """Full-schema made-up inputs. Pairs (1,2)..(9,10) share N and voxel volume: odd pairs in different folds, even pairs in the same fold."""
    rng = np.random.default_rng(seed)
    cases = [f"sub-stroke{8001 + i:04d}" for i in range(99)]
    pseudo = {c: f"D{i:03d}" for i, c in enumerate(sorted(cases), 1)}
    folds = np.array([i % 5 for i in range(99)]); rng.shuffle(folds)
    vox = rng.choice([0.008, 0.0081, 0.009], 99)
    N = np.maximum(1, np.rint(np.exp(rng.normal(2.3, 1.6, 99)) / vox)).astype(int); N[0] = 0
    for k in range(10):
        a, b = 1 + 2 * k, 2 + 2 * k; N[b] = N[a]; vox[b] = vox[a]
        if k % 2 == 0 and folds[a] == folds[b]: folds[b] = (folds[a] + 1) % 5
        if k % 2 == 1: folds[b] = folds[a]
    latent = rng.normal(0, 1, 99)
    NM = np.array([int(np.rint(n * rng.uniform(0.7, 1.0))) for n in N])
    rr = []
    for r in PANEL99 + PANEL40:
        for amt in AMOUNTS:
            for i, c in enumerate(cases):
                if r in PANEL40 and folds[i] not in (0, 1): continue
                n = int(N[i]); k = int(np.rint(n * np.exp(rng.normal(0, 0.3)))) if n > 0 else int(rng.integers(0, 3))
                q = float(np.clip(0.35 + 0.15 * latent[i] + rng.normal(0, 0.05), 0, 1))
                tp = int(np.rint(min(k, n) * q))
                rr.append({"row": r, "panel": "99" if r in PANEL99 else "40", "amount": amt, "fold": int(folds[i]), "case": c, "dev_patient": pseudo[c],
                           "K": k, "tp": tp, "N": n, "N_M": int(NM[i]), "voxel_ml": float(vox[i]), "dice": dice_of(k, tp, n)})
    rows = pd.DataFrame(rr)[ROWS_COLUMNS]
    fac = pd.DataFrame({"case": cases, "dev_patient": [pseudo[c] for c in cases], "fold": folds, "true_ml": [float(N[i]) * float(vox[i]) for i in range(99)],
                        "outside_mask_fraction": [(1 - NM[i] / N[i]) if N[i] > 0 else np.nan for i in range(99)],
                        "lesion_pieces": [int(rng.integers(1, 15)) if N[i] > 0 else 0 for i in range(99)],
                        "core_ml": rng.uniform(0, 120, 99).round(3), "tmax6_ml": rng.uniform(1, 200, 99).round(3), "nihss": rng.integers(0, 25, 99)})
    hard, L = ref_hard(fac, rows)
    # the outcome table: 85 patients including the one without a reference infarct
    hard_ids = sorted(c for c in L if hard[c]); other_ids = [c for c in cases if c not in set(hard_ids)]
    nh = len(hard_ids) if hard_with_mrs is None else hard_with_mrs
    with_mrs = hard_ids[:nh] + [cases[0]] + list(rng.choice([c for c in other_ids if c != cases[0]], 85 - nh - 1, replace=False))
    mrs = {}
    hp = (nh // 2) if hard_poor is None else hard_poor
    for j, c in enumerate(hard_ids[:nh]): mrs[c] = float(rng.integers(3, 7)) if j < hp else float(rng.integers(0, 3))
    for c in with_mrs:
        if c not in mrs: mrs[c] = float(rng.integers(0, 7))
    m = np.array([mrs[c] for c in with_mrs]); y = (m <= 2).astype(int)
    p = np.clip(1 / (1 + np.exp(-(1.2 - 0.5 * m + rng.normal(0, 1.0, 85)))), 0.01, 0.99)
    mp = np.clip(np.rint(m + rng.normal(0, 1.3, 85)), 0, 6)
    pp = pd.DataFrame({"case": with_mrs, "nihss": rng.integers(0, 25, 85), "mrs_3m": m, "good": y, "oof_p_good_A3": p, "oof_mrs_pred_A3": mp, "oof_p_good_A6": rng.random(85)})
    conf = pd.crosstab(pd.Categorical(m.astype(int), categories=range(7)), pd.Categorical(mp.astype(int), categories=range(7)), dropna=False).values.tolist()
    summ = {"notebook_version": "outcome-prediction-r4b", "stamp": RUNS["outcome"],
            "cohort": {"development": 99, "with_3m_mrs": 85, "good_outcome": int(y.sum()), "mrs_counts": {str(k): int((m == k).sum()) for k in range(7)}},
            "results": {"A3": {"features": ["nihss", "age", "mrs_pre", "glucose"], "logistic_tuned": {"auc": float(roc_auc_score(y, p)), "brier": float(brier_score_loss(y, p))},
                               "ordinal_tuned": {"mae": float(np.mean(np.abs(mp - m)))}}},
            "mrs_confusion_counts": {"A3": conf}}
    a4 = {}
    for r in ["A1", "mean(tree_TD, A1)"]:
        for k in range(5):
            a4[f"{r} fold {k} mean at S_TD"] = {"value": round(float(rows.dice[(rows.row == r) & (rows.amount == "S_TD") & (rows.fold == k)].mean()), 4), "ci95": [0, 1]}
    f = fac.set_index("case"); Lf = f.loc[L]; hv = np.array([hard[c] for c in L])
    def vc(s): return {str(k): int(v) for k, v in s.value_counts().items()}
    sg = pd.Series([size_of(float(v)) for v in Lf.true_ml], index=L)
    q4 = {"shared_hard": int(hv.sum()), "lesion_patients": len(L), "shared_hard_by_size_group": vc(sg[hv]), "size_group_counts": vc(sg),
          "medians_all": {fn: [float(np.median(pd.to_numeric(Lf[fn][hv]).dropna())), float(np.median(pd.to_numeric(Lf[fn][~hv]).dropna()))] for fn in FACTORS5 + ["nihss"]}}
    prc = {"notebook": "predictability-cpu-r1b", "stamp": RUNS["predictability"], "code_sha256": SHA["predictability"], "test_mode": False,
           "checks": {"x": {"passed": 3, "failed": 0}}, "results": {"A4": a4}}
    fur = {"notebook": "predictability-followup-cpu-r1b", "stamp": RUNS["followup"], "code_sha256": SHA["followup"], "test_mode": False, "checks": {"y": {"passed": 2, "failed": 0}},
           "results": {"sections": {"Q4 shared-hard profiles and error types": "completed"}, "predictability_run": RUNS["predictability"], "Q4": q4}}
    shuffled = list(cases); rng.shuffle(shuffled)
    cfg = {"cases": shuffled, "seeds": [1, 2, 3], "features": "test"}
    fp = hashlib.sha256(json.dumps(cfg, sort_keys=True, default=str).encode()).hexdigest()[:10]
    man = {"fingerprint": fp, "config": cfg, "note": "made-up"}
    rec = {"shared_hard": q4["shared_hard"], "lesion_patients": len(L), "shared_hard_by_size_group": q4["shared_hard_by_size_group"], "development": 99, "with_3m_mrs": 85,
           "good_outcome": int(y.sum()), "o3_auc": summ["results"]["A3"]["logistic_tuned"]["auc"], "o3_brier": summ["results"]["A3"]["logistic_tuned"]["brier"],
           "o3_mae": summ["results"]["A3"]["ordinal_tuned"]["mae"]}
    return {"rows": rows, "fac": fac, "pp": pp, "summ": summ, "prc": prc, "fur": fur, "man": man, "fp": fp, "rec": rec, "hard": hard, "L": L, "cases": cases,
            "folds": folds, "N": N, "vox": vox}

P_ = f"predictability-PRIVATE/{RUNS['predictability']}"; F_ = f"predictability-followup-PRIVATE/{RUNS['followup']}"; O_ = f"outcome-prediction-PRIVATE/{RUNS['outcome']}"
PATHS = {"predictability rows": f"{P_}/predictability_rows_PRIVATE.csv", "predictability factors": f"{P_}/patient_factors_PRIVATE.csv",
         "predictability receipt": f"{P_}/export/predictability_receipt.json", "follow-up receipt": f"{F_}/export/followup_receipt.json",
         "outcome per-patient": f"{O_}/per_patient_PRIVATE.csv", "outcome summary": f"{O_}/export_aggregates_only/outcome_summary.json",
         "roster": f"sprint8-seeds-features-PRIVATE/{RUNS['roster']}/run_manifest.json"}
SHA_PINNED = {"predictability receipt", "follow-up receipt", "outcome summary"}
def write(base, W):
    for p in PATHS.values(): os.makedirs(os.path.dirname(f"{base}/{p}"), exist_ok=True)
    W["rows"].to_csv(f"{base}/{PATHS['predictability rows']}", index=False); W["fac"].to_csv(f"{base}/{PATHS['predictability factors']}", index=False)
    W["pp"].to_csv(f"{base}/{PATHS['outcome per-patient']}", index=False)
    for k, o in (("predictability receipt", W["prc"]), ("follow-up receipt", W["fur"]), ("outcome summary", W["summ"]), ("roster", W["man"])):
        open(f"{base}/{PATHS[k]}", "w").write(json.dumps(o, indent=1))
    if W.get("raw_override"):
        for k, b in W["raw_override"].items(): open(f"{base}/{PATHS[k]}", "wb").write(b)
    return pin_all(base)
def pin_all(base):
    pins, drive = {}, {}
    for k, p in PATHS.items():
        b = open(f"{base}/{p}", "rb").read(); fid = "fid-" + hashlib.md5(k.encode()).hexdigest()[:8]
        pins[k] = {"path": p, "file_id": fid, "parent_id": f"parent-{fid}", "size": len(b), "modified": "2099-01-01T00:00:00.000Z", "head_revision": f"rev-{fid}",
                   "revision_modified": "2099-01-01T00:00:05.000Z", "sha256": hashlib.sha256(b).hexdigest() if k in SHA_PINNED else None}
        drive[fid] = ({"id": fid, "name": p.rsplit("/", 1)[1], "parents": [f"parent-{fid}"], "size": str(len(b)), "md5Checksum": hashlib.md5(b).hexdigest(),
                       "headRevisionId": f"rev-{fid}", "modifiedTime": "2099-01-01T00:00:00.000Z", "trashed": False},
                      [{"id": f"rev-{fid}", "modifiedTime": "2099-01-01T00:00:05.000Z"}])
    return pins, drive

class FakeService:
    """Stands in for the Drive API client: files().get(...).execute() and revisions().list(...).execute(), answering from a dict of fid -> (file record, revisions).
    Logs every call; with page_size set, the revision list comes in pages joined by nextPageToken."""
    def __init__(self, DR, page_size=None): self.DR, self.page_size, self.log = DR, page_size, []
    def _rec(self, fid):
        if self.DR.get("__raise__"): raise ConnectionError("unreachable")
        return copy.deepcopy(self.DR[fid])
    def files(self):
        svc = self
        class F:
            def get(self, fileId, fields):
                svc.log.append(("files.get", fileId, fields)); return types.SimpleNamespace(execute=lambda: svc._rec(fileId)[0])
        return F()
    def revisions(self):
        svc = self
        class Rv:
            def list(self, fileId, fields, pageToken=None):
                svc.log.append(("revisions.list", fileId, fields))
                def ex():
                    revs = svc._rec(fileId)[1]
                    if not svc.page_size: return {"revisions": revs}
                    i = int(pageToken or 0); out = {"revisions": revs[i:i + svc.page_size]}
                    if i + svc.page_size < len(revs): out["nextPageToken"] = str(i + svc.page_size)
                    return out
                return types.SimpleNamespace(execute=ex)
        return Rv()
LAST_SERVICE = []
def preflight_note(base, W, pins, drive, fp=None):
    """Runs the metadata preflight on these records and returns (path, SHA-256) of the note it wrote."""
    Rp_ = run(base, W, pins, drive, {"PREFLIGHT_ONLY": True}, fp, approve=False)
    notes = [x for x in Rp_["added"] if x.startswith("preflight-")]
    assert Rp_["code"] is None and len(notes) == 1, (Rp_["code"], notes, Rp_["out"][-400:])
    pth = f"{base}/hard-outcome-overlap-PRIVATE/{notes[0]}"
    return pth, hashlib.sha256(open(pth, "rb").read()).hexdigest()
_REAL_OPEN = builtins.open
def run(base, W, pins, drive, extra=None, fp=None, approve=True, approve_drive=None, page_size=None, spy=None, nofile=False):
    """One run of the code. A full run first runs a preflight on approve_drive (default: the same records) and starts from that note, unless approve is False or the
    caller sets APPROVED_PREFLIGHT_SHA256 itself."""
    extra = dict(extra or {})
    if approve and not extra.get("PREFLIGHT_ONLY") and "APPROVED_PREFLIGHT_SHA256" not in extra:
        extra["APPROVED_PREFLIGHT_SHA256"] = preflight_note(base, W, pins, approve_drive if approve_drive is not None else drive, fp)[1]
    svc = FakeService(copy.deepcopy(drive), page_size); LAST_SERVICE[:] = [svc]
    g = {"DRIVE_BASE": base, "HO_TEST_MODE": True, "HO_TEST_RUNS": RUNS, "HO_TEST_CODE_SHA": SHA, "HO_TEST_RECORDED": copy.deepcopy(W["rec"]), "HO_TEST_PINS": copy.deepcopy(pins),
         "HO_TEST_ROSTER_FINGERPRINT": fp or W["fp"], "HO_TEST_NBOOT": 2000, "HO_TEST_NPERM": 300, "HO_TEST_SERVICE": svc}
    if extra.pop("HO_NO_SERVICE", False): g.pop("HO_TEST_SERVICE")
    g.update(extra)
    HO = f"{base}/hard-outcome-overlap-PRIVATE"
    def entries(): return set(os.listdir(HO)) if os.path.isdir(HO) else set()
    before = entries(); buf = io.StringIO(); code = None
    def spy_open(file, mode="r", *a, **k):
        if not isinstance(file, int): spy.append((os.path.abspath(os.fspath(file)), mode))
        return _REAL_OPEN(file, mode, *a, **k)
    with contextlib.redirect_stdout(buf):
        if spy is not None: builtins.open = spy_open
        try:
            if nofile:
                g2 = {"__name__": "__main__", **g}; exec(compile(_REAL_OPEN(CODE, encoding="utf-8").read(), "<code without its file>", "exec"), g2)
            else:
                runpy.run_path(CODE, init_globals=g, run_name="__main__")
        except SystemExit as e: code = str(e)
        finally: builtins.open = _REAL_OPEN
    added = sorted(entries() - before); new = [x for x in added if os.path.isdir(f"{HO}/{x}")]
    od = f"{HO}/{new[-1]}" if len(new) == 1 else None
    def jl(rel): return json.load(open(f"{od}/{rel}")) if od and os.path.exists(f"{od}/{rel}") else None
    pre = [json.load(open(f"{HO}/{x}")) for x in added if x.startswith("preflight-")]
    return {"rc": jl("private/overlap_receipt_PRIVATE.json"), "ex": jl("private/provisional_PRIVATE.json"), "mk": jl("COMPLETE.json"),
            "out": buf.getvalue(), "code": code, "od": od, "new": new, "added": added, "pre": pre[0] if pre else None, "svc": svc}
def tree_sha(d):
    out = {}
    for r, _, fs in os.walk(d):
        for f in fs: out[os.path.relpath(f"{r}/{f}", d)] = hashlib.sha256(open(f"{r}/{f}", "rb").read()).hexdigest()
    return out
def expect_stop(label, R, check_sub):
    od = R["od"]; rc = R["rc"] or {}
    note = json.load(open(f"{od}/STOPPED_note.json")) if od and os.path.exists(f"{od}/STOPPED_note.json") else {}
    clean = (od is not None and not os.path.exists(f"{od}/COMPLETE.json") and not os.path.exists(f"{od}/private/stray.tmp")
             and not os.path.exists(f"{od}/private/provisional_PRIVATE.json") and not os.path.exists(f"{od}/private/provisional_PRIVATE.json.tmp")
             and not os.path.exists(f"{od}/private/joined_per_patient_PRIVATE.csv") and not os.path.exists(f"{od}/private/joined_per_patient_PRIVATE.csv.tmp")
             and sorted(os.listdir(od)) == ["STOPPED_note.json", "private"] and os.listdir(f"{od}/private") == ["overlap_receipt_PRIVATE.json"])
    stopped_ok = R["code"] is not None and bool(rc.get("stopped")) and check_sub in (rc.get("stopped") or "") and note.get("stopped") == rc.get("stopped")
    no_id = not ANY_ID.search(R["out"]) and not ANY_ID.search(json.dumps(note)) and not ANY_ID.search(json.dumps(rc.get("details_private", [])))
    ok(f"{label}: stops at '{check_sub}', removes the joined table and provisional file, writes no completion marker, keeps only its receipt and a stop note, shows no identifier",
       stopped_ok and clean and no_id and set(note) == {"notebook", "attempt", "test_mode", "result", "stopped"} and "written_digests" not in rc, (rc.get("stopped"), R["code"], clean, no_id))
def sig2(x): return float(f"{x:.2g}")
def disp_val(s): return None if s is None else float(s)
def close_disp(s, x): return disp_val(s) == (round(x, 4) if abs(x) >= 0.01 else sig2(x)) if x != 0 else s == "0"

# =============== T1: happy path ===============
W = make(); base = f"{WORK}/t1"; pins, drive = write(base, W)
INPUT_DIRS = ("predictability-PRIVATE", "predictability-followup-PRIVATE", "outcome-prediction-PRIVATE", "sprint8-seeds-features-PRIVATE")
before = {k: tree_sha(f"{base}/{k}") for k in INPUT_DIRS}
note_path, note_sha = preflight_note(base, W, pins, drive)
R = run(base, W, pins, drive, {"APPROVED_PREFLIGHT_SHA256": note_sha}); rc, ex, od, mk = R["rc"], R["ex"], R["od"], R["mk"]
ok("T1 happy path: finishes, every check passed, nothing stopped", R["code"] is None and rc and rc["stopped"] is None and all(v["failed"] == 0 for v in rc["checks"].values()) and ex is not None and mk is not None,
   (R["code"], (rc or {}).get("stopped"), (rc or {}).get("details_private")))
EARLIER = {"v1": "014b468d29a863dbf0285ecc37a057cc5471ff288c8c9db172516a410676d490", "v2": "e25e07651349db128f9fe4ef5f8404dbf6900375c431f598aaf324b4566e0cb0",
           "v3": "7359168d9b3efe7e13d3dc6bc536eb06bf96c6339f9c07f11a42fe6353bbdb5f", "v4": "2a75c956b450031ea07656ef24637025587701d34cc744b963b58ffb03d7be49"}
ok("T1 the private receipt names the runs, prespec v5 (and the v1 to v4 it amends) by SHA-256, and this code's SHA-256",
   rc["runs"] == RUNS and rc["prespec_sha256"] == hashlib.sha256(open(os.path.join(os.path.dirname(CODE), "PRESPEC_hard_outcome_overlap_v5.md"), "rb").read()).hexdigest()
   and rc["prespec_earlier_sha256"] == EARLIER and rc["code_sha256"] == hashlib.sha256(open(CODE, "rb").read()).hexdigest())
ok("T1 the receipt records the approved preflight note it started from: its file, its SHA-256 and its contents as reviewed",
   rc["approved_preflight"]["sha256"] == note_sha and rc["approved_preflight"]["file"] == os.path.basename(note_path)
   and rc["approved_preflight"]["note"] == json.load(open(note_path)), rc.get("approved_preflight", {}).get("file"))
calls = R["svc"].log
ok("T1 the Drive API is called only with files.get (asking for exactly the anchor fields) and revisions.list, and the receipt lists those two methods",
   {c[0] for c in calls} == {"files.get", "revisions.list"} and all(c[2] == "id,name,parents,size,md5Checksum,headRevisionId,modifiedTime,trashed" for c in calls if c[0] == "files.get")
   and rc["api_methods_called"] == ["files.get", "revisions.list"], sorted({c[0] for c in calls}))
io_ = [tuple(x) for x in rc["input_order"]]; first_read = next(i for i, x in enumerate(io_) if x[0] == "read")
ok("T1 every input's Drive record is checked before any file is opened, and the roster is opened first",
   [x for x in io_[:first_read]] == [("metadata", k) for k in PATHS] and io_[first_read] == ("read", "roster") and sorted(k for kind, k in io_ if kind == "read") == sorted(PATHS), io_)
ok("T1 every input was bound (seven files, each with its SHA-256 and Drive revision)", set(rc["inputs_bound_private"]) == set(PATHS)
   and all(rc["inputs_bound_private"][k]["sha256"] == hashlib.sha256(open(f"{base}/{PATHS[k]}", "rb").read()).hexdigest() for k in PATHS))
hard, L = W["hard"], W["L"]; pp = W["pp"].set_index("case"); A = pp[pp.index.isin(L)]; g = np.array([hard[c] for c in A.index]); yv = A.good.values
bi = (A.oof_p_good_A3.values - yv) ** 2; diff = bi[g].mean() - bi[~g].mean()
rng = np.random.default_rng(SEED); h_, o_ = bi[g], bi[~g]
dd = h_[rng.integers(0, len(h_), (2000, len(h_)))].mean(1) - o_[rng.integers(0, len(o_), (2000, len(o_)))].mean(1)
lo, hi = float(np.percentile(dd, 2.5)), float(np.percentile(dd, 97.5))
P = ex["primary"]["result"]
ok("T1 primary difference and interval equal an independent computation (display rounding)", P["shown"] and close_disp(P["difference"], diff) and close_disp(P["ci95"][0], lo) and close_disp(P["ci95"][1], hi),
   (P, diff, lo, hi))
cls = "above 0" if lo > 0 else ("below 0" if hi < 0 else "includes 0")
ok("T1 the class is decided on the unrounded interval and the reading follows the rule", P["class"] == cls and (P["reading"].startswith("Inconclusive") == (cls == "includes 0")), (P["class"], cls))
ok("T1 the private receipt keeps the unrounded primary", abs(rc["primary"]["difference"] - diff) < 1e-12 and abs(rc["primary"]["ci95"][0] - lo) < 1e-12)
C = ex["cohort"]
ok("T1 cohort counts are availability counts that add up", C == {"development": 99, "with_reference_infarct": 98, "with_3m_mrs": 85, "analysed": len(A), "analysed_shared_hard": int(g.sum()),
   "analysed_others": int((~g).sum()), "with_reference_infarct_but_no_3m_mrs": 98 - len(A), "with_3m_mrs_but_no_reference_infarct": 85 - len(A)}, C)
sec = ex["secondary"]
four = [int((g & (yv == 1)).sum()), int((g & (yv == 0)).sum()), int((~g & (yv == 1)).sum()), int((~g & (yv == 0)).sum())]
ok("T1 outcome-mix blocks and within-outcome results are shown only when all four group-by-outcome cells reach 5", all(c >= 5 for c in four)
   and sec["outcome_mix_and_calibration_shared_hard"]["shown"] and sec["outcome_mix_and_calibration_others"]["shown"] and sec["primary_within_poor_outcome"]["shown"], four)
small = A.true_ml.values < 5 if "true_ml" in A else np.array([float(W["fac"].set_index("case").loc[c, "true_ml"]) < 5 for c in A.index])
cells = [int((g & small).sum()), int((~g & small).sum()), int((g & ~small).sum()), int((~g & ~small).sum())]
ok("T1 the small-infarct result is shown exactly when all four size-by-group cells reach 5", sec["primary_infarcts_under_5_ml"]["shown"] == all(c >= 5 for c in cells), cells)
mae_d = np.abs(A.oof_mrs_pred_A3.values - A.mrs_3m.values)
ok("T1 the 0 to 6 error difference equals an independent computation", close_disp(sec["abs_error_0_6"]["difference"], mae_d[g].mean() - mae_d[~g].mean()))
ok("T1 within-group AUC equals an independent computation", close_disp(sec["outcome_mix_and_calibration_shared_hard"]["auc"], roc_auc_score(yv[g], A.oof_p_good_A3.values[g])))
rngp = np.random.default_rng(SEED); obs = abs(diff); kk = 0
for _ in range(300):
    s = rngp.permutation(g); kk += abs(bi[s].mean() - bi[~s].mean()) >= obs - 1e-12
ok("T1 the shuffle sensitivity equals an independent computation", close_disp(sec["shuffle_sensitivity"]["share_of_shuffles_at_least_as_far_from_0"], (kk + 1) / 301))
after = {k: tree_sha(f"{base}/{k}") for k in INPUT_DIRS}
ok("T1 no input changed and nothing was written in an input folder", before == after)
EXPECTED = ["private/joined_per_patient_PRIVATE.csv", "private/provisional_PRIVATE.json", "private/overlap_receipt_PRIVATE.json"]
ok("T1 the attempt folder holds exactly COMPLETE.json and the three private files: no results/, staging or export folder, no leftover temporary file",
   set(tree_sha(od)) == set(EXPECTED) | {"COMPLETE.json"} and sorted(os.listdir(od)) == ["COMPLETE.json", "private"], sorted(tree_sha(od)))
def fsha(pth): return hashlib.sha256(open(pth, "rb").read()).hexdigest()
want_files = {rel: fsha(f"{od}/{rel}") for rel in EXPECTED}
ok("T1 COMPLETE.json, checked independently, has exactly its four fields, names this attempt and notebook, and lists exactly the three private files with their digests",
   mk == {"attempt": os.path.basename(od), "notebook": "hard-outcome-overlap-cpu-r5", "status": "complete", "files": want_files}, mk)
ok("T1 the receipt records the digests of the joined table and the provisional file as read back, and a run that did not stop",
   rc["written_digests"] == {k: want_files[k] for k in EXPECTED[:2]} and rc["stopped"] is None and rc["attempt"] == os.path.basename(od) and rc["notebook"] == "hard-outcome-overlap-cpu-r5")
ok("T1 with no earlier attempt, the receipt lists none", rc["earlier_attempts_listed"] == [], rc.get("earlier_attempts_listed"))
txt = open(f"{od}/private/provisional_PRIVATE.json").read()
ok("T1 the provisional file and the console show no patient ID or pseudonym, and no banned word", not ANY_ID.search(txt) and not ANY_ID.search(R["out"]) and BANNED not in (txt + R["out"]).lower())
def floats_in(o):
    if isinstance(o, float): return 1
    if isinstance(o, dict): return sum(floats_in(v) for v in o.values())
    if isinstance(o, list): return sum(floats_in(v) for v in o)
    return 0
ok("T1 every number in the provisional file is a whole-number count or a display string", floats_in(ex) == 0)
ok("T1 the private joined table exists, in private/ only", os.path.exists(f"{od}/private/joined_per_patient_PRIVATE.csv") and not os.path.exists(f"{od}/private/joined_per_patient_PRIVATE.csv.tmp"))
ok("T1 the provisional file says how many checks passed before writing, that it is private and awaiting review, that nothing is prepared for release, and that the attempt counts only with COMPLETE.json",
   ex["checks"]["failed"] == 0 and ex["checks"]["passed_before_writing"] > 50 and "COMPLETE.json" in ex["checks"]["completion"] and ex["status"].startswith("PRIVATE provisional")
   and "awaiting review" in ex["status"] and "Nothing from this check is prepared for release" in ex["status"] and ex["attempt"] == os.path.basename(od))
ok("T1 the console says everything is private and awaiting review and prints no result: no class, difference, interval, mean or count",
   "PRIVATE and awaiting review" in R["out"] and "do not send or copy" in R["out"] and "No result is printed here" in R["out"]
   and not any(w in R["out"] for w in ('"class"', '"difference"', '"ci95"', '"mean_', '"analysed"', "Inconclusive", "above 0", "below 0", "includes 0"))
   and "publish" not in R["out"].lower() and "send back" not in R["out"].lower(), R["out"][-500:])
ok("T1 the console reports that COMPLETE.json verified before it reports success", "checks passed and COMPLETE.json verifies" in R["out"])

# =============== T2: rerun isolation ===============
first_tree = tree_sha(od)
R2 = run(base, W, pins, drive)
ok("T2 a second run gets its own attempt folder and leaves the first untouched", R2["od"] and R2["od"] != od and R2["mk"] is not None and tree_sha(od) == first_tree)
R3 = run(base, W, pins, drive, {"HO_TEST_FAULT": "export_extra_key"})
ok("T2 a failed rerun leaves the earlier complete attempt untouched", R3["code"] is not None and tree_sha(od) == first_tree and not os.path.exists(f"{R3['od']}/COMPLETE.json"))
R4 = run(base, W, pins, drive, {"APPROVED_PREFLIGHT_SHA256": note_sha})
ok("T2 the same approved note can start a later run (the note is a record of the metadata, not a one-time ticket)", R4["code"] is None and R4["mk"] is not None, R4["out"][-300:])
ok("T2 that later run's receipt records the same note's SHA-256, its own attempt, and the earlier attempts by name only",
   R4["rc"]["approved_preflight"]["sha256"] == note_sha and R4["rc"]["attempt"] == os.path.basename(R4["od"]) != os.path.basename(od)
   and {e["attempt"] for e in R4["rc"]["earlier_attempts_listed"]} == {os.path.basename(x) for x in (od, R2["od"], R3["od"])}
   and all(set(e) == {"attempt", "marker"} for e in R4["rc"]["earlier_attempts_listed"]), R4["rc"].get("earlier_attempts_listed"))

# =============== B: binding to Drive's records (pins taken before the change) ===============
def fresh(label, tweak=None, seed=3, **mk):
    Wx = make(seed=seed, **mk); b = f"{WORK}/{label}"
    if tweak: tweak(Wx)
    p, d = write(b, Wx); return Wx, b, p, d
def bind_case(label, mutate_files=None, mutate_drive=None, mutate_pins=None, sub="Drive record"):
    """The preflight was approved on the unchanged records; then the files or Drive's records change before the full check."""
    Wx, b, p, d = fresh(label); d0 = copy.deepcopy(d)
    if mutate_files: mutate_files(b, Wx)
    if mutate_drive: mutate_drive(d, p)
    if mutate_pins: mutate_pins(p)
    expect_stop(label, run(b, Wx, p, d, approve_drive=d0), sub)
def flip_same_size(b, key):
    pth = f"{b}/{PATHS[key]}"; t = open(pth, "rb").read(); i = t.rfind(b"0.") + 2
    nb = t[:i] + (b"1" if t[i:i + 1] != b"1" else b"2") + t[i + 1:]; assert len(nb) == len(t); open(pth, "wb").write(nb)
bind_case("B1 same-size byte change in the outcome table", mutate_files=lambda b, Wx: flip_same_size(b, "outcome per-patient"), sub="MD5")
bind_case("B2 Drive lists a second stored version", mutate_drive=lambda d, p: d[p["predictability rows"]["file_id"]][1].append({"id": "rev-x", "modifiedTime": "2099-02-01T00:00:00.000Z"}),
          sub="exactly one stored version")
def set_f(key, field, val): return lambda d, p: d[p[key]["file_id"]][0].__setitem__(field, val)
bind_case("B3 the pinned file is in the bin", mutate_drive=set_f("predictability factors", "trashed", True), sub="not in the bin")
bind_case("B4 the pinned file moved to another folder", mutate_drive=set_f("outcome summary", "parents", ["elsewhere"]), sub="in its run folder")
bind_case("B5 Drive's head version differs from the pin", mutate_drive=set_f("roster", "headRevisionId", "rev-new"), sub="exactly one stored version")
bind_case("B6 a different file name under the pinned ID", mutate_drive=set_f("follow-up receipt", "name", "followup_receipt (1).json"), sub="with its name")
def app(b, Wx): open(f"{b}/{PATHS['predictability rows']}", "ab").write(b"\n")
bind_case("B7 the file grew by one byte", mutate_files=app, sub="the pinned size")
def drive_down(d, p): d["__raise__"] = True
bind_case("B8 Drive does not answer", mutate_drive=drive_down, sub="Drive answered")
bind_case("B9 an input file is missing", mutate_files=lambda b, Wx: os.remove(f"{b}/{PATHS['outcome summary']}"), sub="expected place")
def receipt_sha(b, Wx):
    pth = f"{b}/{PATHS['follow-up receipt']}"; open(pth, "w").write(json.dumps(Wx["fur"], indent=2))
Wx, b, p, d = fresh("B10 receipt bytes differ from the pre-review SHA-256 while Drive agrees with them")
receipt_sha(b, Wx); p2, d2 = pin_all(b); p2["follow-up receipt"]["sha256"] = p["follow-up receipt"]["sha256"]
expect_stop("B10 receipt bytes differ from the pre-review SHA-256 while Drive agrees with them", run(b, Wx, p2, d2), "SHA-256 of the copy")
def swap_outcome_rows(Wx):
    pp_ = Wx["pp"]; i, j = 3, 9; c_i, c_j = pp_.at[i, "case"], pp_.at[j, "case"]; pp_.at[i, "case"], pp_.at[j, "case"] = c_j, c_i
Wx, b, p, d = fresh("B11 two outcome rows swap patients (every aggregate kept) after the pin")
swap_outcome_rows(Wx); Wx["pp"].to_csv(f"{b}/{PATHS['outcome per-patient']}", index=False)
expect_stop("B11 two outcome rows swap patients (every aggregate kept) after the pin", run(b, Wx, p, d), "MD5")
bind_case("B12 Drive's file modification time differs from the pin", mutate_drive=set_f("predictability rows", "modifiedTime", "2099-01-02T00:00:00.000Z"), sub="file's pinned modification time")
def other_rev_id(d, p): d[p["outcome per-patient"]["file_id"]][1][0]["id"] = "rev-other"
bind_case("B13 Drive's one stored version has another revision ID", mutate_drive=other_rev_id, sub="exactly one stored version")
Wx, b, p, d = fresh("B14")
for k in PATHS: d[p[k]["file_id"]][1][0]["modifiedTime"] = d[p[k]["file_id"]][0]["modifiedTime"]
Rb = run(b, Wx, p, d)
ok("B14 Drive's revision time equal to the file's modification time (as ChatGPT's reader showed it) does not stop the run, and is recorded as such",
   Rb["code"] is None and Rb["mk"] is not None and all(v["revision_time_seen"]["matches"].startswith("the file's modification time") for v in Rb["rc"]["inputs_bound_private"].values()),
   (Rb["code"], (Rb["rc"] or {}).get("stopped")))
ok("B14 with the pinned revision time, the receipt records that it matches the pin", all(v["revision_time_seen"]["matches"].startswith("the pinned revision time") for v in rc["inputs_bound_private"].values()))
Wx, b, p, d = fresh("B15"); d0 = copy.deepcopy(d); set_f("roster", "size", "1")(d, p); Rb = run(b, Wx, p, d, approve_drive=d0)
expect_stop("B15 Drive's record of the last input listed has another size", Rb, "pinned size")
ok("B15 a metadata failure on the last input listed stops before any input file is opened", [x[0] for x in Rb["rc"]["input_order"]] == ["metadata"] * 7, Rb["rc"]["input_order"])
bind_case("B16 Drive gives no MD5 checksum", mutate_drive=set_f("outcome summary", "md5Checksum", None), sub="Drive gives an MD5 checksum")
def drop_f(key, field): return lambda d, p: d[p[key]["file_id"]][0].pop(field)
bind_case("B17 Drive's record has no bin field (v4: a missing field stops)", mutate_drive=drop_f("predictability rows", "trashed"), sub="every requested field is present")
bind_case("B18 Drive answers null for the bin field (v4: only an explicit false passes)", mutate_drive=set_f("predictability rows", "trashed", None), sub="not in the bin")
bind_case("B19 Drive's record has no parents field", mutate_drive=drop_f("roster", "parents"), sub="every requested field is present")
bind_case("B20 Drive's record has no modification time", mutate_drive=drop_f("outcome summary", "modifiedTime"), sub="every requested field is present")
def rev_no_time(d, p): d[p["follow-up receipt"]["file_id"]][1][0].pop("modifiedTime")
bind_case("B21 Drive's stored version has no time", mutate_drive=rev_no_time, sub="every requested field is present")
bind_case("B22 Drive answers the string false for the bin field", mutate_drive=set_f("predictability factors", "trashed", "false"), sub="not in the bin")
Wx, b, p, d = fresh("B23"); d[p["roster"]["file_id"]][1].append({"id": "rev-y", "modifiedTime": "2099-03-01T00:00:00.000Z"})
expect_stop("B23 a second stored version that Drive returns on a second page", run(b, Wx, p, d, approve_drive=pin_all(b)[1], page_size=1), "exactly one stored version")
Rb23 = run(b, Wx, p, pin_all(b)[1], page_size=1)
ok("B23 with one stored version and answers one per page, the run completes", Rb23["code"] is None and Rb23["mk"] is not None, (Rb23["code"], (Rb23["rc"] or {}).get("stopped")))

# =============== the replacement-member cases ===============
def pairs(Wx, same_fold):
    out = []
    for k in range(10):
        a, bb = Wx["cases"][1 + 2 * k], Wx["cases"][2 + 2 * k]
        if (Wx["folds"][1 + 2 * k] == Wx["folds"][2 + 2 * k]) != same_fold: continue
        if a in Wx["hard"] and bb in Wx["hard"] and Wx["hard"][a] != Wx["hard"][bb]: out.append((a, bb) if Wx["hard"][a] else (bb, a))
    return out
def swap_counts(Wx, h, o, rows_only99=True):
    r = Wx["rows"]
    for (rw, amt), grp in r.groupby(["row", "amount"]):
        if rw not in PANEL99: continue
        ih, io = grp.index[grp.case == h], grp.index[grp.case == o]
        for col in ("K", "tp", "dice"):
            vh, vo = r.at[ih[0], col], r.at[io[0], col]; r.at[ih[0], col], r.at[io[0], col] = vo, vh
def pick_seed(same_fold):
    for s in range(3, 60):
        Wx = make(seed=s)
        if pairs(Wx, same_fold): return s
    raise SystemExit("no seed with a usable pair")
s_diff = pick_seed(False); s_same = pick_seed(True)
NOTES.append(f"replacement cases use seeds {s_diff} (different folds) and {s_same} (same fold)")
def repl_diff(Wx):
    h, o = pairs(Wx, False)[0]; swap_counts(Wx, h, o)
Wx, b, p, d = fresh("C1 a not-hard patient in another fold, with the same truth count, replaces a shared-hard member", repl_diff, seed=s_diff)
hard_after, _ = ref_hard(Wx["fac"], Wx["rows"])
ok("C1 setup: the swap keeps the shared-hard count and size groups", sum(hard_after.values()) == sum(Wx["hard"].values()) and hard_after != Wx["hard"])
expect_stop("C1 a not-hard patient in another fold, with the same truth count, replaces a shared-hard member", run(b, Wx, p, d), "per-fold mean Dice")
def repl_same(Wx):
    h, o = pairs(Wx, True)[0]; f = Wx["fac"]
    ih, io = f.index[f.case == h][0], f.index[f.case == o][0]
    f.at[ih, "tmax6_ml"], f.at[io, "tmax6_ml"], f.at[ih, "lesion_pieces"], f.at[io, "lesion_pieces"] = 0.5, 500.0, 1, 14       # make the two people distinguishable
    Wx["_pair"] = (h, o)
def rebuild_receipts(Wx):
    """Recompute the follow-up record from the (untweaked) data so that the receipts describe the data before the swap."""
    hard, L = ref_hard(Wx["fac"], Wx["rows"]); f = Wx["fac"].set_index("case"); Lf = f.loc[L]; hv = np.array([hard[c] for c in L])
    Wx["fur"]["results"]["Q4"]["medians_all"] = {fn: [float(np.median(pd.to_numeric(Lf[fn][hv]).dropna())), float(np.median(pd.to_numeric(Lf[fn][~hv]).dropna()))] for fn in FACTORS5 + ["nihss"]}
def c2(Wx):
    repl_same(Wx); rebuild_receipts(Wx); h, o = Wx["_pair"]; swap_counts(Wx, h, o)
Wx, b, p, d = fresh("C2 a not-hard patient in the same fold, with the same truth count, replaces a shared-hard member", c2, seed=s_same)
hard_after, _ = ref_hard(Wx["fac"], Wx["rows"])
ok("C2 setup: the swap keeps the shared-hard count, the size groups and every fold mean", sum(hard_after.values()) == sum(Wx["hard"].values()) and hard_after != Wx["hard"])
expect_stop("C2 a not-hard patient in the same fold, with the same truth count, replaces a shared-hard member", run(b, Wx, p, d), "factor medians")
def relabel(Wx):
    """The case the aggregates cannot see: two patients in the same fold with the same truth count exchange every per-patient value (rows and factors), keeping keys, folds and pseudonyms."""
    h, o = pairs(Wx, True)[0]; r, f = Wx["rows"], Wx["fac"]
    for (rw, amt), grp in r.groupby(["row", "amount"]):
        ih, io = grp.index[grp.case == h], grp.index[grp.case == o]
        if len(ih) and len(io):
            for col in ("K", "tp", "N_M", "dice"): vh, vo = r.at[ih[0], col], r.at[io[0], col]; r.at[ih[0], col], r.at[io[0], col] = vo, vh
    ih, io = f.index[f.case == h][0], f.index[f.case == o][0]
    for col in ("outside_mask_fraction", "lesion_pieces", "core_ml", "tmax6_ml", "nihss"): vh, vo = f.at[ih, col], f.at[io, col]; f.at[ih, col], f.at[io, col] = vo, vh
Wx, b, p, d = fresh("L1", seed=s_same); relabel(Wx); Wx["rows"].to_csv(f"{b}/{PATHS['predictability rows']}", index=False); Wx["fac"].to_csv(f"{b}/{PATHS['predictability factors']}", index=False)
Rl = run(b, Wx, p, d)
st = (Rl["rc"] or {}).get("stopped") or ""
ok("L1 a full exchange of two same-fold patients' values after the pin is stopped by the file binding", Rl["code"] is not None and ("Drive record" in st or "inputs:" in st), st)
p2, d2 = pin_all(b); Rl2 = run(b, Wx, p2, d2)
NOTES.append("L1 (documented limit): with Drive records that also describe the exchanged files, the run " + ("completes" if Rl2["code"] is None else f"stops ({(Rl2['rc'] or {}).get('stopped')})")
             + "; every recorded aggregate is unchanged, so only the file binding can catch a full exchange.")

# =============== C: content checks (Drive records describe the changed files, so binding passes and the content checks must stop it) ===============
def content_case(label, tweak, sub, seed=3, fp_from_manifest=False):
    Wx = make(seed=seed); tweak(Wx); b = f"{WORK}/{label[:3].strip()}"
    p, d = write(b, Wx)
    fp = hashlib.sha256(json.dumps(Wx["man"]["config"], sort_keys=True, default=str).encode()).hexdigest()[:10] if fp_from_manifest else None
    if fp_from_manifest: Wx["man"]["fingerprint"] = fp; p, d = write(b, Wx)
    expect_stop(label, run(b, Wx, p, d, fp=fp), sub)
def swap_fac_keys(Wx):
    f = Wx["fac"]; a, bb = 5, 6
    if Wx["folds"][a] == Wx["folds"][bb]: bb = next(i for i in range(7, 99) if Wx["folds"][i] != Wx["folds"][a])
    f.at[a, "case"], f.at[bb, "case"] = f.at[bb, "case"], f.at[a, "case"]
content_case("C3 two factor rows exchange patient keys", swap_fac_keys, "factors and rows agree")
def swap_pseudo(Wx):
    r = Wx["rows"]; a, bb = Wx["cases"][11], Wx["cases"][12]; pa, pb = r.dev_patient[r.case == a].iloc[0], r.dev_patient[r.case == bb].iloc[0]
    r.loc[r.case == a, "dev_patient"] = pb; r.loc[r.case == bb, "dev_patient"] = pa
    f = Wx["fac"]; f.loc[f.case == a, "dev_patient"] = pb; f.loc[f.case == bb, "dev_patient"] = pa
content_case("C4 two patients exchange pseudonyms in both tables", swap_pseudo, "pseudonym is the one")
def foreign_out(Wx): Wx["pp"].at[7, "case"] = "sub-stroke9999"
content_case("C5 a patient outside the roster in the outcome table", foreign_out, "well-formed roster ID")
def bad_id_rows(Wx):
    r = Wx["rows"]; c = Wx["cases"][20]; r.loc[r.case == c, "case"] = "sub-stroke801"
content_case("C6 a malformed patient ID in the rows table", bad_id_rows, "well-formed roster ID")
def mrs7(Wx): Wx["pp"].at[4, "mrs_3m"] = 7.0; Wx["pp"].at[4, "good"] = 0
content_case("C7 a three-month mRS of 7", mrs7, "whole numbers 0 to 6")
def p12(Wx): Wx["pp"].at[4, "oof_p_good_A3"] = 1.2
content_case("C8 a probability above 1", p12, "probabilities finite in [0, 1]")
def pnan(Wx): Wx["pp"]["oof_p_good_A3"] = Wx["pp"]["oof_p_good_A3"].astype(object); Wx["pp"].at[4, "oof_p_good_A3"] = "nan"
content_case("C9 a probability written as nan", pnan, "numbers as written")
def dice_off(Wx): Wx["rows"].at[30, "dice"] = Wx["rows"].at[30, "dice"] + 0.01 if Wx["rows"].at[30, "dice"] < 0.99 else 0.5
content_case("C10 a Dice that its counts do not give", dice_off, "equal to the Dice its counts give")
def neg_tp(Wx): Wx["rows"].at[31, "tp"] = -1
content_case("C11 a negative true-positive count", neg_tp, "counts are whole numbers")
def dup_header(Wx):
    Wx["pp"] = Wx["pp"].rename(columns={"oof_p_good_A6": "good"})
content_case("C12 a repeated column name in the outcome table", dup_header, "no repeated column names")
def mixed_good(Wx): Wx["pp"]["good"] = Wx["pp"]["good"].astype(str); i = Wx["pp"].index[Wx["pp"].good == "1"][0]; Wx["pp"].at[i, "good"] = "1.0"
content_case("C13 two spellings of a good outcome", mixed_good, "one spelling")
def good_wrong(Wx): i = Wx["pp"].index[Wx["pp"].mrs_3m == 3.0][0]; Wx["pp"].at[i, "good"] = 1
content_case("C14 good outcome not equal to mRS 0 to 2", good_wrong, "good outcome = mRS 0 to 2")
def fp_mismatch(Wx): Wx["man"]["config"]["cases"][0] = "sub-stroke8100"
content_case("C15 the roster no longer reproduces its fingerprint", fp_mismatch, "reproduces its recorded fingerprint")
def roster_dup(Wx): Wx["man"]["config"]["cases"][0] = Wx["man"]["config"]["cases"][1]
content_case("C16 a repeated roster patient (fingerprint recomputed to match)", roster_dup, "well-formed, unique ID", fp_from_manifest=True)
def rcpt_failed(Wx): Wx["prc"]["checks"]["x"]["failed"] = 1
content_case("C17 the predictability receipt records a failed check", rcpt_failed, "0 failed checks")
def col_order(Wx): Wx["rows"] = Wx["rows"][["panel", "row"] + ROWS_COLUMNS[2:]]
content_case("C18 the rows table's columns in another order", col_order, "exact column list")
def drop_row(Wx): r = Wx["rows"]; Wx["rows"] = r.drop(r.index[(r.row == "tree") & (r.amount == "S_TD")][5])
content_case("C19 one patient missing from one model's rows", drop_row, "covers exactly its expected patients")
def true_ml_empty(Wx): Wx["fac"]["true_ml"] = Wx["fac"]["true_ml"].astype(object); Wx["fac"].at[8, "true_ml"] = ""
content_case("C20 an empty reference volume", true_ml_empty, "factors: numbers as written")
def q4_count(Wx): Wx["fur"]["results"]["Q4"]["shared_hard"] += 1
content_case("C21 the follow-up record's shared-hard count differs", q4_count, "recomputed count")
def auc_off(Wx): Wx["summ"]["results"]["A3"]["logistic_tuned"]["auc"] += 0.01
content_case("C22 the outcome summary's AUC differs", auc_off, "reproduces O3's recorded AUC")
def conf_off(Wx):
    c = Wx["summ"]["mrs_confusion_counts"]["A3"]; i = next(i for i in range(7) if sum(c[i]) > 0); j = next(j for j in range(7) if c[i][j] > 0)
    c[i][j] -= 1; c[i][(j + 1) % 7] += 1
content_case("C23 O3's recorded table of true against predicted mRS differs", conf_off, "O3's table of true against predicted mRS")
def unknown_row(Wx): Wx["rows"].at[0, "row"] = "A9"
content_case("C24 an unknown model row", unknown_row, "known rows")
def dup_row(Wx): Wx["rows"] = pd.concat([Wx["rows"], Wx["rows"].iloc[[10]]], ignore_index=True)
content_case("C25 a repeated row", dup_row, "one per (row, amount, patient)")
def a4_off(Wx): Wx["prc"]["results"]["A4"]["A1 fold 2 mean at S_TD"]["value"] += 0.001
content_case("C26 a recorded fold mean differs", a4_off, "per-fold mean Dice")
def nm_gt_n(Wx): r = Wx["rows"]; i = r.index[r.N > 3][0]; r.at[i, "N_M"] = r.at[i, "N"] + 1
content_case("C27 in-mask truth larger than truth", nm_gt_n, "in-mask truth <= truth")
def wrong_stamp(Wx): Wx["fur"]["stamp"] = "20990101-999999"
content_case("C28 the follow-up receipt is from another run", wrong_stamp, "follow-up receipt")
def fold_disagree(Wx):
    f = Wx["fac"]; f.at[9, "fold"] = (int(f.at[9, "fold"]) + 1) % 5
content_case("C29 factors and rows disagree on a fold", fold_disagree, "factors and rows agree")
def fold_frac(Wx):
    f = Wx["fac"]; f["fold"] = f["fold"].astype(float); f.at[9, "fold"] = f.at[9, "fold"] + 0.5
content_case("C30 a fractional fold in the factors table that would truncate to the rows table's fold", fold_frac, "fold a whole number 0 to 4")
def omf_big(Wx):
    f = Wx["fac"]; i = f.index[f.outside_mask_fraction.notna()][0]; f.at[i, "outside_mask_fraction"] = 1.2
content_case("C31 a share outside the mask above 1", omf_big, "share outside the mask")
def core_neg(Wx): Wx["fac"].at[12, "core_ml"] = -1.0
content_case("C32 a negative core-rule volume", core_neg, "core-rule and Tmax")
def tmax_neg(Wx): Wx["fac"].at[13, "tmax6_ml"] = -0.5
content_case("C33 a negative Tmax > 6 s volume", tmax_neg, "core-rule and Tmax")

# =============== S: what may be shown ===============
def suppress_case(label, mk, assertions):
    Wx = make(**mk); b = f"{WORK}/{label[:2]}"; p, d = write(b, Wx); Rx = run(b, Wx, p, d)
    ex_ = Rx["ex"]
    ok(f"{label}: finishes with a complete private attempt", Rx["code"] is None and ex_ is not None and Rx["mk"] is not None, (Rx["code"], (Rx["rc"] or {}).get("stopped")))
    if ex_ is not None: assertions(ex_, Rx, Wx)
    return Rx
def s1(ex_, Rx, Wx):
    s = ex_["secondary"]
    ok("S1 fewer than 5 poor outcomes among shared-hard: both outcome-mix blocks and both within-outcome results are hidden, the primary is shown",
       ex_["primary"]["result"]["shown"] and s["outcome_mix_and_calibration_shared_hard"] == {"shown": False, "why": "not shown: fewer than 5 good or 5 poor outcomes in a group"}
       and s["outcome_mix_and_calibration_others"]["shown"] is False and s["primary_within_good_outcome"]["shown"] is False and s["primary_within_poor_outcome"]["shown"] is False, s)
    ok("S1 the private receipt still holds the hidden values", Rx["rc"]["secondary"]["within_poor"]["n_hard"] == 3)
suppress_case("S1 three poor outcomes among shared-hard", {"hard_poor": 3}, s1)
def s2(ex_, Rx, Wx):
    s = ex_["secondary"]
    ok("S2 four shared-hard patients analysed: the primary and every group statistic are hidden, with no class",
       ex_["primary"]["result"] == {"shown": False, "why": "not shown: a group, or the rest of its group, has fewer than 5 patients"}
       and all(v.get("shown") is False for v in s.values()) and ex_["cohort"]["analysed_shared_hard"] == 4, (ex_["primary"], s))
    ok("S2 the console prints no result either way", '"shown"' not in Rx["out"] and '"class"' not in Rx["out"] and "No result is printed here" in Rx["out"])
s_small = next(sd for sd in range(3, 80) if sum(make(seed=sd)["hard"].values()) <= 18)      # room for 80 others with an mRS
NOTES.append(f"S2 uses seed {s_small}")
suppress_case("S2 four shared-hard patients with an mRS", {"hard_with_mrs": 4, "seed": s_small}, s2)
NH3 = sum(make()["hard"].values())
def s3(ex_, Rx, Wx):
    ok("S3 two shared-hard patients without an mRS: the private provisional file keeps the exact counts, and the attempt holds only the three private files and COMPLETE.json",
       ex_["cohort"]["analysed_shared_hard"] == NH3 - 2 and ex_["cohort"]["with_reference_infarct_but_no_3m_mrs"] == 98 - ex_["cohort"]["analysed"]
       and set(tree_sha(Rx["od"])) == set(EXPECTED) | {"COMPLETE.json"}, ex_["cohort"])
suppress_case("S3 two shared-hard patients without an mRS", {"hard_with_mrs": NH3 - 2}, s3)

# =============== F: failures after the analysis (nothing may look like success) ===============
for fault, sub, detail in (("export_extra_key", "only allowlisted keys", None), ("export_small_cell", "at least 5 patients", None), ("export_id", "no patient identifier", None),
                           ("export_float", "at least 5 patients", None), ("export_hidden_values", "hidden blocks carry no values", None),
                           ("marker_mismatch", "COMPLETE.json verifies", "a listed file differs from COMPLETE.json"),
                           ("leftover_file", "COMPLETE.json verifies", "the folder does not hold exactly the listed files"),
                           ("receipt_other_digest", "before COMPLETE.json is written", "the receipt records other digests"),
                           ("leftover_before_marker", "before COMPLETE.json is written", "the folder does not hold exactly the listed files"),
                           ("changed_before_marker", "before COMPLETE.json is written", "a listed file differs from the digests captured when each was written")):
    Wx, b, p, d = fresh(f"F_{fault}"); spy_f = []; Rf = run(b, Wx, p, d, {"HO_TEST_FAULT": fault}, spy=spy_f)
    expect_stop(f"F {fault}", Rf, sub)
    marker_writes = [m_ for pth_, m_ in spy_f if os.path.basename(pth_).startswith("COMPLETE.json") and ("w" in m_ or "a" in m_)]
    if sub.startswith("before"):
        ok(f"F {fault}: COMPLETE.json was never written (the check before it stopped the run)", marker_writes == [], marker_writes)
    if detail: ok(f"F {fault}: the private receipt names why the completion check failed", any(detail in str(x.get("detail", "")) for x in (Rf["rc"] or {}).get("details_private", [])),
                  (Rf["rc"] or {}).get("details_private"))

# =============== D: definitions only ===============
G = runpy.run_path(CODE, init_globals={"HO_DEFINE_ONLY": True}, run_name="__main__")
cl, dp = G["classify"], G["disp"]
ok("D1 classify uses the unrounded limits and counts a limit of exactly 0 as including 0",
   cl([1e-12, 0.1]) == "above 0" and cl([-0.2, -1e-15]) == "below 0" and cl([0.0, 0.1]) == "includes 0" and cl([-0.1, 0.0]) == "includes 0" and cl([None, 0.1]) == "not shown")
ok("D2 display keeps the sign of values near 0", dp(-3.2e-5).startswith("-") and float(dp(-3.2e-5)) == -3.2e-05 and dp(0.00123) == "0.0012" and dp(0.12345) == "0.1235" and dp(0) == "0" and dp(None) is None,
   [dp(-3.2e-5), dp(0.00123), dp(0.12345)])
ok("D3 no folder is made when only the definitions load", not os.path.exists(f"{G['DRIVE_BASE']}/hard-outcome-overlap-PRIVATE"))
ok("D4 the real pins name seven files, each with one stored version, and the three receipts carry a SHA-256", len(G["PINS"]) == 7
   and all(v["size"] > 0 and v["head_revision"] and v["file_id"] for v in G["PINS"].values())
   and {k for k, v in G["PINS"].items() if v["sha256"]} == SHA_PINNED)
ok("D5 the real recorded numbers match the prespec", G["RECORDED"]["shared_hard"] == 17 and G["RECORDED"]["with_3m_mrs"] == 85 and G["ROSTER_FINGERPRINT"] == "875c56c278")
ok("D6 the code pins prespec v5 by its SHA-256, and v1 to v4 as the versions it amends", G["PRESPEC_SHA256"] == hashlib.sha256(open(os.path.join(os.path.dirname(CODE), "PRESPEC_hard_outcome_overlap_v5.md"), "rb").read()).hexdigest()
   and G["PRESPEC_EARLIER_SHA256"] == EARLIER and G["NOTEBOOK_VERSION"] == "hard-outcome-overlap-cpu-r5")
ok("D7 the Drive API is asked for read-only metadata access, and only files.get and revisions.list are named",
   G["DRIVE_SCOPE"] == "https://www.googleapis.com/auth/drive.metadata.readonly" and tuple(G["API_METHODS"]) == ("files.get", "revisions.list"))
ok("D8 the release check is gone: no share candidate, release check, cell bounds or results files are defined",
   not any(k in G for k in ("verify_share", "cell_bounds", "release_passes", "released_constraints", "size_options", "SHARE_KEYS", "RESULT_FILES", "SHARE_STATUS"))
   and G["EXPECTED_FILES"] == EXPECTED)
ok("D9 without an approved SHA-256, the definitions load but the approval setting is empty", G["APPROVED_PREFLIGHT_SHA256"] == "")

# =============== H: hard stops (the runtime is lost; Python cannot clean up) ===============
def fork_run(base, W, pins, drive, fault):
    HO = f"{base}/hard-outcome-overlap-PRIVATE"; before = set(os.listdir(HO)) if os.path.isdir(HO) else set()
    import warnings
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", DeprecationWarning)     # single-threaded numeric libraries (set at the top); the child only runs the notebook code
        pid = os.fork()
    if pid == 0:
        try: run(base, W, pins, drive, {"HO_TEST_FAULT": fault})
        finally: os._exit(0)
    _, st = os.waitpid(pid, 0)
    new = sorted(x for x in set(os.listdir(HO)) - before if os.path.isdir(f"{HO}/{x}"))
    return os.waitstatus_to_exitcode(st), (f"{HO}/{new[0]}" if len(new) == 1 else None)
Wh, bh, ph, dh = fresh("H")
code_h, odh = fork_run(bh, Wh, ph, dh, "hard_stop_mid_write")
st_h = G["attempt_status"](odh) if odh else None
ok("H1 runtime lost after the joined table was written: it is there, but no provisional file, no receipt and no COMPLETE.json, so the attempt reads as incomplete",
   code_h == 3 and os.path.exists(f"{odh}/private/joined_per_patient_PRIVATE.csv") and not os.path.exists(f"{odh}/private/provisional_PRIVATE.json")
   and not os.path.exists(f"{odh}/COMPLETE.json") and not os.path.exists(f"{odh}/private/overlap_receipt_PRIVATE.json") and st_h == "incomplete: no COMPLETE.json", (code_h, st_h))
code_h2, odh2 = fork_run(bh, Wh, ph, dh, "hard_stop_before_marker")
ok("H2 runtime lost after the receipt but before COMPLETE.json: the attempt reads as incomplete",
   code_h2 == 3 and os.path.exists(f"{odh2}/private/overlap_receipt_PRIVATE.json") and not os.path.exists(f"{odh2}/COMPLETE.json") and G["attempt_status"](odh2).startswith("incomplete"))
keep = {x: tree_sha(x) for x in (odh, odh2)}
spy_h = []; Rh = run(bh, Wh, ph, dh, spy=spy_h)
ok("H3 the next run lists both earlier attempts by name, with no COMPLETE.json, opens nothing in them, leaves them as they were, and completes in its own folder",
   Rh["code"] is None and G["attempt_status"](Rh["od"]) == "complete"
   and all(f"earlier attempt {os.path.basename(x)}: marker absent; nothing in it is opened or copied here" in Rh["out"] for x in (odh, odh2))
   and not [pth_ for pth_, _ in spy_h if any(pth_.startswith(os.path.abspath(x) + os.sep) for x in (odh, odh2))]
   and all(tree_sha(x) == v for x, v in keep.items()), Rh["out"][-600:])
def tampered(fn, expect=None):
    d_ = f"{WORK}/H_tamper"; shutil.rmtree(d_, ignore_errors=True); shutil.copytree(Rh["od"], f"{d_}/{os.path.basename(Rh['od'])}"); d2_ = f"{d_}/{os.path.basename(Rh['od'])}"
    try: fn(d2_)
    except Exception as e: return f"test setup error: {type(e).__name__}"
    return G["attempt_status"](d2_, expect)
def jload(pth): return json.load(open(pth))
def jsave(o, pth): open(pth, "w").write(json.dumps(o, indent=1, sort_keys=True))
def remark(d_):
    """Rewrites COMPLETE.json so that it lists the files' current digests (a consistent record of changed files)."""
    m_ = jload(f"{d_}/COMPLETE.json"); m_["files"] = {rel: hashlib.sha256(open(f"{d_}/{rel}", "rb").read()).hexdigest() for rel in EXPECTED}; jsave(m_, f"{d_}/COMPLETE.json")
def mk_edit(fn_):
    def f(d_):
        m_ = jload(f"{d_}/COMPLETE.json"); fn_(m_); jsave(m_, f"{d_}/COMPLETE.json")
    return f
def receipt_edit(fn_):
    def f(d_):
        r_ = jload(f"{d_}/private/overlap_receipt_PRIVATE.json"); fn_(r_); jsave(r_, f"{d_}/private/overlap_receipt_PRIVATE.json"); remark(d_)
    return f
def prov_edit(fn_):
    def f(d_):
        r_ = jload(f"{d_}/private/provisional_PRIVATE.json"); fn_(r_); jsave(r_, f"{d_}/private/provisional_PRIVATE.json")
        rc_ = jload(f"{d_}/private/overlap_receipt_PRIVATE.json"); rc_["written_digests"]["private/provisional_PRIVATE.json"] = hashlib.sha256(open(f"{d_}/private/provisional_PRIVATE.json", "rb").read()).hexdigest()
        jsave(rc_, f"{d_}/private/overlap_receipt_PRIVATE.json"); remark(d_)
    return f
cap = {rel: hashlib.sha256(open(f"{Rh['od']}/{rel}", "rb").read()).hexdigest() for rel in EXPECTED}
TAMPER = [
    ("a listed file changes", lambda d_: open(f"{d_}/private/provisional_PRIVATE.json", "a").write(" "), "differs from COMPLETE.json"),
    ("private/ gains a file", lambda d_: open(f"{d_}/private/extra.json", "w").write("{}"), "exactly the listed files"),
    ("a leftover temporary file at the top", lambda d_: open(f"{d_}/COMPLETE.json.tmp", "w").write("{}"), "exactly the listed files"),
    ("an extra folder", lambda d_: os.makedirs(f"{d_}/results"), "exactly the listed files"),
    ("a listed file is missing", lambda d_: os.remove(f"{d_}/private/joined_per_patient_PRIVATE.csv"), "exactly the listed files"),
    ("COMPLETE.json names another attempt", mk_edit(lambda m_: m_.__setitem__("attempt", "other")), "not this attempt's"),
    ("COMPLETE.json names another notebook", mk_edit(lambda m_: m_.__setitem__("notebook", "hard-outcome-overlap-cpu-r3")), "not this attempt's"),
    ("COMPLETE.json has an extra field", mk_edit(lambda m_: m_.__setitem__("results_manifest_sha256", "0" * 64)), "exactly its expected fields"),
    ("COMPLETE.json lists a fourth file", mk_edit(lambda m_: m_["files"].__setitem__("results/share_candidate.json", "0" * 64)), "exactly the three private files"),
    ("COMPLETE.json lists only two files", mk_edit(lambda m_: m_["files"].pop("private/joined_per_patient_PRIVATE.csv")), "exactly the three private files"),
    ("COMPLETE.json is not JSON", lambda d_: open(f"{d_}/COMPLETE.json", "w").write("{"), "incomplete: JSONDecodeError"),
    ("the receipt records other digests (COMPLETE.json rewritten to match the receipt)", receipt_edit(lambda r_: r_["written_digests"].__setitem__("private/joined_per_patient_PRIVATE.csv", "0" * 64)), "records other digests"),
    ("the receipt records a run that stopped (COMPLETE.json rewritten)", receipt_edit(lambda r_: r_.__setitem__("stopped", "stopped at a check: x")), "records a run that stopped"),
    ("the receipt has no stopped field (COMPLETE.json rewritten)", receipt_edit(lambda r_: r_.pop("stopped")), "records a run that stopped"),
    ("the receipt names another attempt (COMPLETE.json rewritten)", receipt_edit(lambda r_: r_.__setitem__("attempt", "other")), "not this attempt's"),
    ("the provisional file names another attempt (receipt and COMPLETE.json rewritten to match)", prov_edit(lambda r_: r_.__setitem__("attempt", "other")), "provisional file is not this attempt's"),
]
res_t = {lbl: tampered(fn) for lbl, fn, _ in TAMPER}
ok("H4 a complete attempt reads as incomplete, for the stated reason, when: " + "; ".join(lbl for lbl, _, _ in TAMPER),
   all(res_t[lbl].startswith("incomplete") and want in res_t[lbl] for lbl, _, want in TAMPER), {k: v for k, v in res_t.items()})
ok("H5 the untouched copy reads as complete, with and without the captured digests, and as incomplete when a captured digest differs",
   tampered(lambda d_: None) == "complete" and tampered(lambda d_: None, cap) == "complete"
   and "captured when it was read back" in tampered(lambda d_: None, {**cap, "private/provisional_PRIVATE.json": "0" * 64}))
ok("H6 a fully consistent rewrite of every file and both records still reads as complete (documented limit: COMPLETE.json is the notebook's own record, not independent evidence)",
   tampered(prov_edit(lambda r_: r_.__setitem__("caveats", r_["caveats"] + ["edited"]))) == "complete")
def pre_marker(fn):
    """The check made before COMPLETE.json is written, on a copy of the complete attempt with COMPLETE.json taken away, against the captured digests."""
    d_ = f"{WORK}/H_pre"; shutil.rmtree(d_, ignore_errors=True); shutil.copytree(Rh["od"], f"{d_}/{os.path.basename(Rh['od'])}"); d2_ = f"{d_}/{os.path.basename(Rh['od'])}"
    os.remove(f"{d2_}/COMPLETE.json"); fn(d2_); return G["payload_status"](d2_, dict(cap), cap, marker_written=False)
res_p = {"untouched": pre_marker(lambda d_: None), "a COMPLETE.json already there": pre_marker(lambda d_: open(f"{d_}/COMPLETE.json", "w").write("{}")),
         "a stray file": pre_marker(lambda d_: open(f"{d_}/private/stray.tmp", "w").write("x")),
         "a changed file": pre_marker(lambda d_: open(f"{d_}/private/joined_per_patient_PRIVATE.csv", "a").write(" ")),
         "a receipt that records a stop": pre_marker(lambda d_: jsave({**jload(f"{d_}/private/overlap_receipt_PRIVATE.json"), "stopped": "x"}, f"{d_}/private/overlap_receipt_PRIVATE.json"))}
ok("H7 the check before COMPLETE.json is written passes on the untouched files and fails, for the stated reason, on a COMPLETE.json already there, a stray file, a changed file and a receipt that records a stop",
   res_p["untouched"] == "ok" and "exactly the listed files" in res_p["a COMPLETE.json already there"] and "exactly the listed files" in res_p["a stray file"]
   and "differs from the digests captured" in res_p["a changed file"] and "differs from the digests captured" in res_p["a receipt that records a stop"], res_p)

# =============== A: the full check starts only from the approved preflight note ===============
Wa, ba, pa_, da_ = fresh("A")
HOa = f"{ba}/hard-outcome-overlap-PRIVATE"
def refusal(label, extra, sub, prepare=None):
    if prepare: prepare()
    Ra = run(ba, Wa, pa_, da_, extra, approve=False)
    ok(f"{label}: refuses before any folder is made or any file is opened", Ra["code"] is not None and sub in Ra["code"] and Ra["new"] == [] and "Nothing was opened and no folder was made" in Ra["code"]
       and not any(c[0] for c in Ra["svc"].log), (Ra["code"], Ra["new"], len(Ra["svc"].log)))
refusal("A1 no approved SHA-256", {}, "needs the reviewed preflight note's SHA-256")
refusal("A2 an approved SHA-256 that is not 64 hex characters", {"APPROVED_PREFLIGHT_SHA256": "abc"}, "needs the reviewed preflight note's SHA-256")
refusal("A3 an approved SHA-256 that no note has", {"APPROVED_PREFLIGHT_SHA256": "0" * 64}, "No single preflight note")
pth_a, sha_a = preflight_note(ba, Wa, pa_, da_)
shutil.copy(pth_a, f"{HOa}/preflight-20990101-000000-abcdef.json")
refusal("A4 two notes with the approved SHA-256", {"APPROVED_PREFLIGHT_SHA256": sha_a}, "(2 found)")
os.remove(f"{HOa}/preflight-20990101-000000-abcdef.json")
def edited_note(fn_, name=None):
    n_ = jload(pth_a); fn_(n_); out = f"{HOa}/{name or 'preflight-20990101-000001-abcdef.json'}"
    if name is None: n_["note_id"] = "20990101-000001-abcdef"
    jsave(n_, out); return hashlib.sha256(open(out, "rb").read()).hexdigest(), out
EDITS = [("A5 the approved note records a file opened", lambda n_: n_.__setitem__("files_opened", ["roster"])),
         ("A6 the approved note is from another build of the code", lambda n_: n_.__setitem__("code_sha256", "f" * 64)),
         ("A7 the approved note is a stopped preflight", lambda n_: n_.__setitem__("result", "stopped at a check: x")),
         ("A8 the approved note lacks an input", lambda n_: n_["inputs"].pop("roster")),
         ("A9 the approved note is not from test mode while this run is", lambda n_: n_.__setitem__("test_mode", False)),
         ("A10 the approved note names another notebook", lambda n_: n_.__setitem__("notebook", "hard-outcome-overlap-cpu-r3")),
         ("A11 the approved note records another API method", lambda n_: n_["api_methods_called"].append("files.list")),
         ("A12 the approved note is for another prespec", lambda n_: n_.__setitem__("prespec_sha256", EARLIER["v3"])),
         ("A13 the approved note's file name is not its own id", lambda n_: n_.__setitem__("note_id", "20990101-000009-abcdef"))]
for lbl, fn_ in EDITS:
    if lbl.startswith("A13"):
        n_ = jload(pth_a); fn_(n_); out = f"{HOa}/preflight-20990101-000002-abcdef.json"; jsave(n_, out); sh_ = hashlib.sha256(open(out, "rb").read()).hexdigest()
    else:
        sh_, out = edited_note(fn_)
    refusal(lbl, {"APPROVED_PREFLIGHT_SHA256": sh_}, "does not show this build and mode")
    os.remove(out)
def rts(n_, k_="predictability rows"): return n_["inputs"][k_]["revision_time_seen"]
EDITS5 = [("A16 the approved note records only files.get", lambda n_: n_.__setitem__("api_methods_called", ["files.get"])),
          ("A17 the approved note records no Drive API method", lambda n_: n_.__setitem__("api_methods_called", [])),
          ("A18 the approved note records the two methods out of order", lambda n_: n_.__setitem__("api_methods_called", ["revisions.list", "files.get"])),
          ("A19 the approved note's revision-time record names an unknown match", lambda n_: rts(n_).__setitem__("matches", "both")),
          ("A20 the approved note's revision-time value is a number", lambda n_: rts(n_).__setitem__("value", 5)),
          ("A21 the approved note's revision-time record has an extra field", lambda n_: rts(n_).__setitem__("checked_by", "x")),
          ("A22 the approved note's revision-time record is missing", lambda n_: n_["inputs"]["roster"].pop("revision_time_seen")),
          ("A23 an input's record in the approved note has an extra field", lambda n_: n_["inputs"]["roster"].__setitem__("note", "x")),
          ("A24 the approved note records no code SHA-256", lambda n_: n_.__setitem__("code_sha256", None))]
for lbl, fn_ in EDITS5:
    sh_, out = edited_note(fn_); refusal(lbl, {"APPROVED_PREFLIGHT_SHA256": sh_}, "does not show this build and mode"); os.remove(out)
sh_, out = edited_note(lambda n_: rts(n_).update({"value": "2099-05-05T00:00:00.000Z", "matches": "neither"}))
Ra25 = run(ba, Wa, pa_, da_, {"APPROVED_PREFLIGHT_SHA256": sh_}, approve=False)
ok("A25 a well-formed revision-time record with another value is accepted (its form is checked, not its value), and the receipt records that it differs",
   Ra25["code"] is None and Ra25["mk"] is not None and Ra25["rc"]["revision_time_as_in_approved_note"]["predictability rows"] is False
   and Ra25["rc"]["revision_time_as_in_approved_note"]["roster"] is True, (Ra25["code"], (Ra25["rc"] or {}).get("stopped")))
os.remove(out)
Ra26 = run(ba, Wa, pa_, da_, {"APPROVED_PREFLIGHT_SHA256": sha_a}, approve=False, nofile=True)
ok("A26 when the code cannot work out its own SHA-256 (run without its file), the full check refuses before any folder is made or any file is opened",
   Ra26["code"] is not None and "own SHA-256 could not be worked out" in Ra26["code"] and "Nothing was opened and no folder was made" in Ra26["code"] and Ra26["new"] == []
   and not Ra26["svc"].log, Ra26["code"])
Ra27 = run(ba, Wa, pa_, da_, {"PREFLIGHT_ONLY": True}, approve=False, nofile=True)
ok("A27 the preflight refuses too: it asks Drive for nothing and writes no note", Ra27["code"] is not None and "own SHA-256 could not be worked out" in Ra27["code"]
   and Ra27["added"] == [] and not Ra27["svc"].log, (Ra27["code"], Ra27["added"]))
sh_, out = edited_note(lambda n_: n_.__setitem__("code_sha256", None))
Ra28 = run(ba, Wa, pa_, da_, {"APPROVED_PREFLIGHT_SHA256": sh_}, approve=False, nofile=True)
ok("A28 a note with no code SHA-256 does not match a run whose own SHA-256 is unknown (two unknowns are not a match): it refuses before any folder is made or any file is opened",
   Ra28["code"] is not None and "Nothing was opened and no folder was made" in Ra28["code"] and Ra28["new"] == [] and not Ra28["svc"].log, (Ra28["code"], Ra28["new"]))
os.remove(out)
Wb_, bb_, pb_, db_ = fresh("A14"); pth_b, sha_b = preflight_note(bb_, Wb_, pb_, db_)
db2 = copy.deepcopy(db_); db2[pb_["predictability rows"]["file_id"]][0]["md5Checksum"] = "0" * 32
Rk = run(bb_, Wb_, pb_, db2, {"APPROVED_PREFLIGHT_SHA256": sha_b})
expect_stop("A14 Drive's checksum for an input changed between the approved preflight and the full check (every pinned anchor still matches)", Rk, "matches the approved preflight note")
ok("A14 it stops before any input file is opened", [x[0] for x in Rk["rc"]["input_order"]] == ["metadata"] * 7, Rk["rc"]["input_order"])
ok("A15 the approved note's SHA-256 is accepted in capitals too", run(bb_, Wb_, pb_, db_, {"APPROVED_PREFLIGHT_SHA256": sha_b.upper()})["mk"] is not None)

# =============== E: earlier attempts are listed, never opened (read spy) ===============
We_, be_, pe_, de_ = fresh("E"); pth_e, sha_e = preflight_note(be_, We_, pe_, de_)
Re_ok = run(be_, We_, pe_, de_, {"APPROVED_PREFLIGHT_SHA256": sha_e})
Re_stop = run(be_, We_, pe_, de_, {"APPROVED_PREFLIGHT_SHA256": sha_e, "HO_TEST_FAULT": "export_extra_key"})
old = {Re_ok["od"]: "marker present, not verified", Re_stop["od"]: "marker absent"}
ok("E0 setup: one complete earlier attempt (with its joined patient table) and one stopped earlier attempt",
   Re_ok["mk"] is not None and os.path.exists(f"{Re_ok['od']}/private/joined_per_patient_PRIVATE.csv") and Re_stop["code"] is not None)
old_trees = {x: tree_sha(x) for x in old}
input_roots = [os.path.abspath(f"{be_}/{k}") + os.sep for k in INPUT_DIRS]
def under(pth_, roots): return any(pth_.startswith(r_) for r_ in roots)
old_roots = [os.path.abspath(x) + os.sep for x in old]
de2 = copy.deepcopy(de_); de2[pe_["outcome per-patient"]["file_id"]][0]["md5Checksum"] = "0" * 32
spy_e = []; Re1 = run(be_, We_, pe_, de2, {"APPROVED_PREFLIGHT_SHA256": sha_e}, spy=spy_e)
expect_stop("E1 a fresh metadata rejection with earlier attempts present", Re1, "matches the approved preflight note")
ok("E1 nothing inside the earlier attempts is opened (zero reads of their files), and no input file is opened",
   not [x for x in spy_e if under(x[0], old_roots)] and not [x for x in spy_e if under(x[0], input_roots)],
   ([x for x in spy_e if under(x[0], old_roots)][:3], [x for x in spy_e if under(x[0], input_roots)][:3]))
ok("E1 the console and the receipt list both earlier attempts by name, as marker present (not verified) or marker absent",
   all(f"earlier attempt {os.path.basename(x)}: {m_}; nothing in it is opened or copied here" in Re1["out"] for x, m_ in old.items())
   and sorted((e["attempt"], e["marker"]) for e in Re1["rc"]["earlier_attempts_listed"]) == sorted((os.path.basename(x), m_) for x, m_ in old.items()), Re1["out"][-600:])
spy_e2 = []; Re2 = run(be_, We_, pe_, de_, {"APPROVED_PREFLIGHT_SHA256": sha_e}, spy=spy_e2)
ok("E2 a complete run with earlier attempts present opens nothing inside them, and reads each of the seven inputs",
   Re2["code"] is None and Re2["mk"] is not None and not [x for x in spy_e2 if under(x[0], old_roots)]
   and {os.path.relpath(x[0], os.path.abspath(be_)) for x in spy_e2 if under(x[0], input_roots)} == set(PATHS.values()),
   ([x for x in spy_e2 if under(x[0], old_roots)][:3], Re2["code"]))
ok("E3 the earlier attempts are unchanged", all(tree_sha(x) == v for x, v in old_trees.items()))

# =============== K: the real branch of the Drive API client, with stand-in Google modules ===============
SEEN = {}
def fake_modules(svc):
    google = types.ModuleType("google"); colab = types.ModuleType("google.colab"); auth = types.ModuleType("google.colab.auth"); gauth = types.ModuleType("google.auth")
    gapi = types.ModuleType("googleapiclient"); disc = types.ModuleType("googleapiclient.discovery")
    auth.authenticate_user = lambda: SEEN.__setitem__("authenticate_user", SEEN.get("authenticate_user", 0) + 1)
    def default(scopes=None): SEEN["scopes"] = scopes; return ("creds-object", "project")
    gauth.default = default
    def build(name, version, credentials=None, cache_discovery=None): SEEN["build"] = (name, version, credentials, cache_discovery); return svc
    disc.build = build
    google.colab = colab; colab.auth = auth; google.auth = gauth; gapi.discovery = disc
    return {"google": google, "google.colab": colab, "google.colab.auth": auth, "google.auth": gauth, "googleapiclient": gapi, "googleapiclient.discovery": disc}
Wk, bk, pk, dk = fresh("K")
svc_k = FakeService(copy.deepcopy(dk)); mods = fake_modules(svc_k); saved = {k: sys.modules.get(k) for k in mods}
sys.modules.update(mods)
try:
    Rk1 = run(bk, Wk, pk, dk, {"PREFLIGHT_ONLY": True, "HO_NO_SERVICE": True}, approve=False)
finally:
    for k, v in saved.items():
        if v is None: sys.modules.pop(k, None)
        else: sys.modules[k] = v
ok("K1 the real branch authenticates once, asks Google for read-only Drive metadata access only, and builds the Drive v3 client with those credentials",
   SEEN.get("authenticate_user") == 1 and SEEN.get("scopes") == ["https://www.googleapis.com/auth/drive.metadata.readonly"] and SEEN.get("build") == ("drive", "v3", "creds-object", False), SEEN)
ok("K2 through the real branch, the preflight calls only files.get and revisions.list, once per input each, and its note says so",
   Rk1["code"] is None and sorted({c[0] for c in svc_k.log}) == ["files.get", "revisions.list"] and len(svc_k.log) == 14
   and Rk1["pre"]["api_methods_called"] == ["files.get", "revisions.list"], (Rk1["code"], len(svc_k.log)))

# =============== P: the metadata preflight ===============
Wp, bp, pp_, dp_ = fresh("P")
for k in PATHS: os.remove(f"{bp}/{PATHS[k]}")
Rp = run(bp, Wp, pp_, dp_, {"PREFLIGHT_ONLY": True})
ok("P1 the preflight passes with every input file absent (it opens none), makes no attempt folder, and writes a note naming no opened file",
   Rp["code"] is None and Rp["new"] == [] and Rp["pre"] is not None and Rp["pre"]["result"] == "all anchors passed" and Rp["pre"]["files_opened"] == []
   and set(Rp["pre"]["inputs"]) == set(PATHS) and Rp["pre"]["mode"] == "metadata preflight", (Rp["code"], Rp["pre"]))
ok("P1 the preflight records, for every input, Drive's MD5 and which reader's revision time Drive's answer matches",
   all(v["drive_md5"] == dp_[pp_[k]["file_id"]][0]["md5Checksum"] and v["revision_time_seen"]["matches"].startswith("the pinned revision time") for k, v in Rp["pre"]["inputs"].items()))
ok("P1 the preflight note and console show no patient ID and say it passed for all seven", not ANY_ID.search(json.dumps(Rp["pre"])) and not ANY_ID.search(Rp["out"]) and "preflight passed for all 7 inputs" in Rp["out"])
note_p = [x for x in Rp["added"] if x.startswith("preflight-")][0]; sha_p = hashlib.sha256(open(f"{bp}/hard-outcome-overlap-PRIVATE/{note_p}", "rb").read()).hexdigest()
ok("P3 the note says which access did what, lists only files.get and revisions.list, says it is awaiting review, and names its own id",
   Rp["pre"]["access"] == {"inputs": "Drive API, file records only (files.get and revisions.list), with read-only metadata access requested; no input file is opened",
                           "note": "Google Drive is mounted only to write this note"}
   and Rp["pre"]["api_methods_called"] == ["files.get", "revisions.list"] and "awaiting review" in Rp["pre"]["status"] and note_p == f"preflight-{Rp['pre']['note_id']}.json", Rp["pre"])
ok("P4 the console prints the note's SHA-256 as read back, says the note is awaiting review, and asks for nothing to be sent",
   f"Its SHA-256 is {sha_p}." in Rp["out"] and "awaiting review" in Rp["out"] and "send back" not in Rp["out"].lower() and "publish" not in Rp["out"].lower(), Rp["out"][-400:])
Rp5 = run(bp, Wp, pp_, dp_, {"APPROVED_PREFLIGHT_SHA256": sha_p})
ok("P5 the printed SHA-256 starts the full check: it gets past the approval, makes its folder, and here stops at the first missing input file",
   len(Rp5["new"]) == 1 and "expected place" in ((Rp5["rc"] or {}).get("stopped") or ""), (Rp5["code"], Rp5["new"]))
d2p = copy.deepcopy(dp_); d2p[pp_["outcome summary"]["file_id"]][0]["parents"] = ["elsewhere"]
Rp2 = run(bp, Wp, pp_, d2p, {"PREFLIGHT_ONLY": True})
ok("P2 a failing preflight names the check, makes no attempt folder and opens no file", Rp2["code"] is not None and Rp2["new"] == [] and Rp2["pre"] is not None
   and "in its run folder" in Rp2["pre"]["result"] and Rp2["pre"]["files_opened"] == [], (Rp2["code"], Rp2["pre"]))
note_p2 = [x for x in Rp2["added"] if x.startswith("preflight-")][0]
sha_p2 = hashlib.sha256(open(f"{bp}/hard-outcome-overlap-PRIVATE/{note_p2}", "rb").read()).hexdigest()
Rp3 = run(bp, Wp, pp_, dp_, {"APPROVED_PREFLIGHT_SHA256": sha_p2})
ok("P6 a failing preflight's note cannot start the full check", Rp3["code"] is not None and "does not show this build and mode" in Rp3["code"] and Rp3["new"] == [], Rp3["code"])

# =============== N: the notebooks (optional third and fourth arguments) ===============
if len(sys.argv) > 4:
    code_txt = "%%writefile /content/hard_outcome_overlap_cpu.py\n" + open(CODE, encoding="utf-8").read()
    for label, path, must, mustnot in (("full", sys.argv[3], 'init_globals={"DRIVE_BASE": DRIVE_BASE, "APPROVED_PREFLIGHT_SHA256": APPROVED_PREFLIGHT_SHA256}', "PREFLIGHT_ONLY"),
                                       ("preflight", sys.argv[4], 'init_globals={"DRIVE_BASE": DRIVE_BASE, "PREFLIGHT_ONLY": True}', "APPROVED_PREFLIGHT_SHA256")):
        nb = json.load(open(path, encoding="utf-8")); cells = nb["cells"]; codecells = [c for c in cells if c["cell_type"] == "code"]
        ok(f"N1 {label}: the notebook's code cell is the code file byte for byte", "".join(codecells[1]["source"]) == code_txt)
        ok(f"N2 {label}: no outputs or execution counts", all(c.get("outputs") == [] and c.get("execution_count") is None for c in codecells))
        runsrc = "".join(codecells[2]["source"]); setsrc = "".join(codecells[0]["source"])
        ok(f"N3 {label}: the run cell passes only what it must, so the notebook cannot switch on test mode", must in runsrc and "HO_" not in runsrc + setsrc
           and (mustnot is None or mustnot not in runsrc + setsrc))
        alltext = json.dumps(nb)
        ok(f"N4 {label}: names prespec v5, has no banned word and no patient ID", "PRESPEC_hard_outcome_overlap_v5.md" in alltext and "_v4.md" not in alltext and BANNED not in alltext.lower() and not re.search(r"sub-stroke\d", alltext))
        ok(f"N5 {label}: names no person with he, she, his, her or him", not re.search(r"\b(he|she|his|her|him)\b", "".join("".join(c["source"]) for c in cells if c["cell_type"] == "markdown"), re.I))
        ok(f"N6 {label}: no code line ends with spaces (Colab trims them, which would change the code cell)", all(ln.rstrip("\n") == ln.rstrip("\n").rstrip() for c in codecells for ln in c["source"]))
        mdtext = "".join("".join(c["source"]) for c in cells if c["cell_type"] == "markdown").lower()
        ok(f"N7 {label}: the text says awaiting review, and never publish, send back, share candidate or release check", "awaiting review" in mdtext
           and not any(w in mdtext for w in ("publish", "send back", "share candidate", "release check", "results/")), [w for w in ("publish", "send back", "share candidate", "release check", "results/") if w in mdtext])
    full_set = "".join([c for c in json.load(open(sys.argv[3], encoding="utf-8"))["cells"] if c["cell_type"] == "code"][0]["source"])
    ok("N8 full: the approval setting is empty in the built notebook, so it cannot run until the reviewed SHA-256 is entered", 'APPROVED_PREFLIGHT_SHA256 = ""' in full_set)

print(f"\n{len(PASS)} passed, {len(FAIL)} failed")
for n in NOTES: print("NOTE", n)
if FAIL: print("FAILED:", FAIL); sys.exit(1)
