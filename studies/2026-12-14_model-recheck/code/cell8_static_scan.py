# Cell 8 (14 Dec, Partho picked the full repo): static file-safety check of all 731 files at the release commit, before any visibility change. No labels, no GPU work, nothing uploaded.
import collections, zipfile, struct, gzip
from huggingface_hub import snapshot_download
CAND_ALL = f"{WORK}/candidate"     # reuse the verified download; fetch only what it lacked (feature files, tree)
snapshot_download(HF_REPO, revision=CANDIDATE_COMMIT, token=api.token, local_dir=CAND_ALL)
SUMS = {l[66:]: l[:64] for l in open(f"{CAND_ALL}/SHA256SUMS.txt").read().splitlines()}
assert sha(f"{CAND_ALL}/SHA256SUMS.txt") == INVENTORY_SHA256
files = sorted(SUMS)
missing = [r for r in files if not os.path.exists(f"{CAND_ALL}/{r}")]
badhash = [r for r in files if r not in missing and sha(f"{CAND_ALL}/{r}") != SUMS[r]]
extra = sorted({os.path.relpath(p, CAND_ALL) for p in glob.glob(f"{CAND_ALL}/**/*", recursive=True) if os.path.isfile(p)} - set(files) - {"SHA256SUMS.txt"})
extra = [r for r in extra if not r.startswith(".cache/")]
print(f"files listed {len(files)} (+SHA256SUMS.txt); missing {len(missing)}; hash mismatches {len(badhash)}; unlisted extra {extra}")
PICKLE_MAGIC = (b"\x80\x02", b"\x80\x03", b"\x80\x04", b"\x80\x05")
issues = collections.defaultdict(list); kinds = collections.Counter()
TEXT_EXT = (".md", ".json", ".py", ".txt", ".csv", ".gitattributes", "LICENSE")
FLAG_STRINGS = ["/content/", "/mnt/", "/home/", "drive/MyDrive", "PRIVATE", "@gmail", "token", "hf_"]
text_hits = collections.defaultdict(list)
for r in files + ["SHA256SUMS.txt"]:
    p = f"{CAND_ALL}/{r}"; ext = ".nii.gz" if r.endswith(".nii.gz") else os.path.splitext(r)[1] or os.path.basename(r)
    kinds[ext] += 1
    head = open(p, "rb").read(4)
    if head[:2] in PICKLE_MAGIC: issues["starts like a pickle"].append(r)
    try:
        if ext == ".safetensors":
            from safetensors import safe_open
            n = struct.unpack("<Q", open(p, "rb").read(8))[0]; hdr = json.loads(open(p, "rb").read(8 + n)[8:])
            with safe_open(p, "pt") as f: _ = [f.get_slice(k).get_shape() for k in f.keys()]
            if any(isinstance(v, dict) and v.get("dtype") not in ("F32", "F16", "BF16", "I64", "I32", "U8", "BOOL", "F64") for k, v in hdr.items() if k != "__metadata__"): issues["unusual safetensors dtype"].append(r)
        elif ext == ".npz":
            with zipfile.ZipFile(p) as z:
                if any(not n.endswith(".npy") for n in z.namelist()): issues["npz member not .npy"].append(r)
            with np.load(p, allow_pickle=False) as z:
                for k in z.files: _ = z[k]          # raises if any array needs pickle (object dtype)
        elif ext == ".nii.gz":
            _ = nib.load(p).header
        elif ext == ".json":
            json.load(open(p))
        elif ext == ".ubj":
            import xgboost
            xgboost.Booster().load_model(p)
        elif ext in (".md", ".py", ".txt", ".csv", ".gitattributes") or os.path.basename(r) == "LICENSE":
            open(p, encoding="utf-8").read()
        else:
            issues["unexpected file type"].append(r)
    except Exception as e:
        issues[f"failed to open safely ({type(e).__name__})"].append(r)
    if ext in (".md", ".json", ".py", ".txt", ".csv") or os.path.basename(r) in ("LICENSE", ".gitattributes"):
        t = open(p, encoding="utf-8", errors="replace").read()
        for s in FLAG_STRINGS:
            if s in t: text_hits[s].append(r)
SCAN = {"run_id": RUN_ID, "utc": datetime.datetime.utcnow().isoformat() + "Z", "commit": CANDIDATE_COMMIT, "inventory_sha256": INVENTORY_SHA256,
        "files_checked": len(files) + 1, "missing": missing, "hash_mismatches": badhash, "unlisted_extra": extra, "by_type": dict(kinds),
        "issues": {k: v for k, v in issues.items()}, "text_strings_found": {k: v for k, v in text_hits.items()},
        "method": "every file opened with a non-executing reader: safetensors header + safe_open; npz with allow_pickle=False and all members .npy; NIfTI header; JSON parse; XGBoost UBJ load; text as UTF-8; no file may start with a pickle header. Text files searched for local paths, PRIVATE, email and token markers."}
with open(f"{OUT}/STATIC_scan_public_candidate_v1.json", "x") as fh: json.dump(SCAN, fh, indent=1)
print(json.dumps({k: SCAN[k] for k in ("files_checked", "missing", "hash_mismatches", "unlisted_extra", "by_type", "issues")}, indent=1))
print("text strings found (file names only):", json.dumps(SCAN["text_strings_found"], indent=1))
