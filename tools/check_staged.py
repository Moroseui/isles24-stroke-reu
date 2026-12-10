"""Check what is staged for commit before a push.

1. Every staged file under studies/ must be listed in its folder's MANIFEST.csv
   with a matching SHA-256 (the allowlist).
2. Notebooks: no account details in cell metadata, no widget state, no
   attachments; embedded images are counted and listed for a look.
3. Archives (.zip, .7z, .tar, .gz) are refused.
4. A text scan for excluded names, Drive file IDs, emails and tokens, as a
   backstop only. An excluded name may pass only where tools/scan_allow.csv
   lists that file and pattern (or pattern name, such as drive_id) with the exact
   number of matches and a reason
   (for example a folder path inside a notebook's code that reveals nothing).
5. No file over 50 MB.

Usage: python tools/check_staged.py   (run from the repository root)
Exit code 1 on any failure.
"""
import csv
import hashlib
import json
import os
import re
import subprocess
import sys

# The overlap analysis (hard-outcome-overlap) was taken off this list on 10 Dec 2026, when the
# project owner decided to include it (studies/2026-12-04_hard-outcome-overlap/).
EXCLUDED = [r"ct[-_ ]?rate", r"phenotype[-_]reserve", r"phenotype[-_]test"]
PATTERNS = {
    "drive_id": r"drive\.google\.com/(?:file/d|drive/folders|open\?id=)/?[A-Za-z0-9_-]{20,}|colab\.research\.google\.com/drive/[A-Za-z0-9_-]{20,}",
    "email": r"[A-Za-z0-9._%+-]+@(?!users\.noreply\.github\.com|anthropic\.com)[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    "token": r"ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|hf_[A-Za-z0-9]{30,}|AIza[0-9A-Za-z_-]{30,}",
    # Drive IDs and revision IDs on their own, outside a link (backstop; base64 picture data is skipped
    # because an ID must stand alone and mix upper and lower case).
    "drive_id_bare": r"(?<![A-Za-z0-9_+/=-])1[A-Za-z0-9_-]{32}(?![A-Za-z0-9_+/=-])",
    "drive_revision": r"(?<![A-Za-z0-9_+/=-])0B[A-Za-z0-9_-]{30,}(?![A-Za-z0-9_+/=-])",
}


def fake_address(m):
    """Placeholder addresses on reserved test domains, and git's SSH user, are not real mail."""
    m = m.lower()
    return m == "git@github.com" or m.endswith((".invalid", ".test", "@example.com", "@example.org"))


ARCHIVES = (".zip", ".7z", ".tar", ".gz", ".tgz", ".rar")
MAX_BYTES = 50 * 1024 * 1024


def staged_files():
    out = subprocess.run(["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
                         capture_output=True, text=True, check=True).stdout
    return [p for p in out.splitlines() if p]


def staged_bytes(path):
    return subprocess.run(["git", "show", f":{path}"], capture_output=True, check=True).stdout


def manifest_for(path):
    parts = path.split("/")
    if len(parts) < 3 or parts[0] != "studies":
        return None
    return os.path.join(parts[0], parts[1], "MANIFEST.csv")


def load_allow():
    allow = {}
    path = os.path.join("tools", "scan_allow.csv")
    if os.path.exists(path):
        with open(path, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                allow[(r["path"], r["pattern"])] = int(r["count"])
    return allow


def main():
    problems, notes = [], []
    allow = load_allow()
    manifests = {}
    for path in staged_files():
        blob = staged_bytes(path)
        if len(blob) > MAX_BYTES:
            problems.append(f"{path}: {len(blob)} bytes, over 50 MB")
        if path.lower().endswith(ARCHIVES):
            problems.append(f"{path}: archives are not admitted")
        man = manifest_for(path)
        if man and not path.endswith(("MANIFEST.csv", "README.md")):
            if man not in manifests:
                rows = {}
                if os.path.exists(man):
                    with open(man, newline="", encoding="utf-8") as f:
                        for r in csv.DictReader(f):
                            rows[r["repo_path"]] = r
                manifests[man] = rows
            rel = path.split("/", 2)[2]
            row = manifests[man].get(rel)
            digest = hashlib.sha256(blob).hexdigest()
            if row is None:
                problems.append(f"{path}: not on the allowlist ({man})")
            elif row["repo_sha256"] != digest:
                problems.append(f"{path}: hash differs from {man}")
        if path.endswith(".ipynb"):
            nb = json.loads(blob)
            if "widgets" in nb.get("metadata", {}):
                problems.append(f"{path}: widget state in metadata")
            images = 0
            for c in nb.get("cells", []):
                info = c.get("metadata", {}).get("executionInfo", {})
                if isinstance(info, dict) and "user" in info:
                    problems.append(f"{path}: account details in cell metadata")
                    break
                if c.get("attachments"):
                    problems.append(f"{path}: cell attachments")
                for o in c.get("outputs", []):
                    images += sum(1 for k in o.get("data", {}) if k.startswith("image/"))
            if images:
                notes.append(f"{path}: {images} embedded image(s), look at each before pushing")
        try:
            text = blob.decode("utf-8")
        except UnicodeDecodeError:
            continue
        for pat in EXCLUDED:
            n = len(re.findall(pat, text, re.I))
            if not n:
                continue
            if allow.get((path, pat)) == n:
                notes.append(f"{path}: {n} match(es) of /{pat}/ allowed by tools/scan_allow.csv")
            else:
                problems.append(f"{path}: matches excluded name /{pat}/ ({n})")
        for name, pat in PATTERNS.items():
            found = re.findall(pat, text)
            if name == "email":
                found = [m for m in found if not fake_address(m)]
            if name == "drive_id_bare":
                found = [m for m in found if re.search("[A-Z]", m) and re.search("[a-z]", m)]
            n = len(found)
            if not n:
                continue
            if allow.get((path, name)) == n:
                notes.append(f"{path}: {n} match(es) of {name} allowed by tools/scan_allow.csv")
            else:
                problems.append(f"{path}: matches {name} ({n})")
    for n in notes:
        print("NOTE", n)
    for p in problems:
        print("FAIL", p)
    print(f"{len(problems)} problem(s)")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
