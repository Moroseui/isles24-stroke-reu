"""Build the public candidate of this repository as one clean folder.

The private branch keeps every file exactly as it was recorded. The public
candidate is built from it, file by file, and changes a file only to take out
private locators:

  1. Google Drive file and folder IDs, in links and on their own, become
     DRIVE-ID-REDACTED-NNN. The same private ID always gets the same number,
     so two files that named the same input still match. A third party's
     model-weights link quoted in research-system ideas 035 and 036 is left
     out too, with a note saying where the authors publish it.
  2. Google Drive revision IDs become DRIVE-REVISION-REDACTED.
  3. Colab's own record of which Drive notebook a notebook was copied from
     (metadata.colab.provenance) is removed.
  4. In research-system/, the name of the chest CT dataset that the system
     also worked on is replaced by "[chest CT dataset]". Only the name is
     changed; nothing from that dataset is in this repository.
  5. Folder MANIFEST.csv files and INVENTORY.csv get the new SHA-256 and size
     of each changed file, and the folder MANIFEST.csv says what was changed.

Pictures inside notebooks are left byte for byte as they were. Every changed
file is listed in PUBLIC_CHANGES.csv with its private and public SHA-256.

Usage: python tools/build_public_candidate.py OUT_DIR [MAP_CSV]
  OUT_DIR  an empty or missing folder for the candidate
  MAP_CSV  where to write the private ID-to-placeholder map (kept private)
"""
import csv
import hashlib
import io
import json
import os
import re
import subprocess
import sys

THIRD_PARTY_LINK = re.compile(r"\(`https://drive\.google\.com/drive/folders/[A-Za-z0-9_-]+`\)")
THIRD_PARTY_NOTE = "(not copied here; the link is in that repository's `model weights.txt`)"
THIRD_PARTY_FILES = {"research-system/ideas/035/keystone_screen.md", "research-system/ideas/036/keystone_screen.md"}
LEAVE_OUT = {
    # Built here for the candidate itself; the candidate gets its own copy.
    "PUBLIC_CHANGES.csv",
}
URL_ID = re.compile(
    r"((?:drive|docs)\.google\.com/(?:file/d/|drive/folders/|drive/u/\d+/folders/|open\?id=|uc\?id=|document/d/|spreadsheets/d/|presentation/d/)"
    r"|colab\.research\.google\.com/drive/"
    r"|googleapis\.com/drive/v\d/files/)([A-Za-z0-9_-]{20,})")
BARE_ID = re.compile(r"(?<![A-Za-z0-9_+/=-])(1[A-Za-z0-9_-]{32})(?![A-Za-z0-9_+/=-])")
REV_ID = re.compile(r"(?<![A-Za-z0-9_+/=-])0B[A-Za-z0-9_-]{30,}(?![A-Za-z0-9_+/=-])")
CT_NAME = re.compile(r"ct[-_ ]?rate", re.I)


def sha(b):
    return hashlib.sha256(b).hexdigest()


class Redactor:
    def __init__(self):
        self.ids = {}

    def placeholder(self, drive_id):
        if drive_id not in self.ids:
            self.ids[drive_id] = f"DRIVE-ID-REDACTED-{len(self.ids) + 1:03d}"
        return self.ids[drive_id]

    def text(self, s, path, counts):
        if path in THIRD_PARTY_FILES:
            n = len(THIRD_PARTY_LINK.findall(s))
            if n:
                counts["third-party weights link"] = counts.get("third-party weights link", 0) + n
                s = THIRD_PARTY_LINK.sub(THIRD_PARTY_NOTE, s)

        def url(m):
            counts["Drive IDs"] = counts.get("Drive IDs", 0) + 1
            return m.group(1) + self.placeholder(m.group(2))

        def bare(m):
            v = m.group(1)
            if not (re.search("[A-Z]", v) and re.search("[a-z]", v)):
                return v
            counts["Drive IDs"] = counts.get("Drive IDs", 0) + 1
            return self.placeholder(v)

        def rev(m):
            counts["Drive revision IDs"] = counts.get("Drive revision IDs", 0) + 1
            return "DRIVE-REVISION-REDACTED"

        s = URL_ID.sub(url, s)
        s = BARE_ID.sub(bare, s)
        s = REV_ID.sub(rev, s)
        if path.startswith("research-system/"):
            n = len(CT_NAME.findall(s))
            if n:
                counts["chest CT dataset name"] = counts.get("chest CT dataset name", 0) + n
                s = CT_NAME.sub("[chest CT dataset]", s)
        return s

    def notebook(self, raw, path, counts):
        nb = json.loads(raw)
        colab = nb.get("metadata", {}).get("colab")
        if isinstance(colab, dict) and "provenance" in colab:
            if colab["provenance"]:
                counts["Colab copy-source record"] = 1
            del colab["provenance"]

        def walk(x, under_image=False):
            if isinstance(x, dict):
                return {k: walk(v, under_image or k.startswith("image/")) for k, v in x.items()}
            if isinstance(x, list):
                return [walk(v, under_image) for v in x]
            if isinstance(x, str) and not under_image:
                return self.text(x, path, counts)
            return x

        new = walk(nb)
        if not counts:
            return raw
        return (json.dumps(new, indent=1, ensure_ascii=False) + "\n").encode("utf-8")


def describe(counts):
    return "; ".join(f"{k}: {v}" for k, v in sorted(counts.items()))


def main():
    out = sys.argv[1]
    map_csv = sys.argv[2] if len(sys.argv) > 2 else None
    if os.path.exists(out) and os.listdir(out):
        sys.exit(f"{out} is not empty")
    files = [p for p in subprocess.run(["git", "ls-files"], capture_output=True, text=True,
                                        check=True).stdout.splitlines() if p and p not in LEAVE_OUT]
    red = Redactor()
    changed = {}
    for p in files:
        raw = open(p, "rb").read()
        counts = {}
        new = raw
        if p.endswith(".ipynb"):
            new = red.notebook(raw, p, counts)
        else:
            try:
                s = raw.decode("utf-8")
            except UnicodeDecodeError:
                s = None
            if s is not None:
                t = red.text(s, p, counts)
                if t != s:
                    new = t.encode("utf-8")
        if new != raw:
            changed[p] = (sha(raw), sha(new), len(new), describe(counts))
        dst = os.path.join(out, p)
        os.makedirs(os.path.dirname(dst) or out, exist_ok=True)
        with open(dst, "wb") as f:
            f.write(new)

    # Study READMEs: say which files in the folder differ from the private record.
    by_folder = {}
    for p in changed:
        parts = p.split("/")
        if parts[0] == "studies" and len(parts) > 2 and not p.endswith(("MANIFEST.csv", "README.md")):
            by_folder.setdefault("/".join(parts[:2]), []).append(p)
    for folder, paths in sorted(by_folder.items()):
        readme = f"{folder}/README.md"
        if readme not in files:
            continue
        old = open(readme, "rb").read()
        lines = ["", "## In the public copy", "",
                 "These files differ from the private record: private Drive locators were taken out "
                 "(see [docs/PUBLIC_COPY.md](../../docs/PUBLIC_COPY.md)). Code, numbers and printed results are "
                 "unchanged, but a SHA-256 that the run recorded for one of these files (a printed code SHA-256, "
                 "a COMPLETE.json list or a pin file) matches the original, not this copy. The original and public "
                 "SHA-256 of each are in PUBLIC_CHANGES.csv at the top of the repository.", ""]
        for q in sorted(paths):
            lines.append(f"- `{q[len(folder) + 1:]}`: {changed[q][3]}")
        new = old.rstrip(b"\n") + ("\n".join(lines) + "\n").encode("utf-8")
        changed[readme] = (sha(old), sha(new), len(new), "section on the public copy added")
        open(os.path.join(out, readme), "wb").write(new)

    # Folder manifests: new hash and size, and a note of the change.
    for p in files:
        if not p.endswith("MANIFEST.csv"):
            continue
        folder = os.path.dirname(p)
        dst = os.path.join(out, p)
        text = open(dst, encoding="utf-8", newline="").read()
        lt = "\r\n" if "\r\n" in text else "\n"
        rows = list(csv.reader(io.StringIO(text)))
        head = rows[0]
        if "repo_path" not in head or "repo_sha256" not in head:
            continue
        i_path, i_sha = head.index("repo_path"), head.index("repo_sha256")
        i_bytes = head.index("bytes") if "bytes" in head else None
        i_chg = head.index("changes") if "changes" in head else None
        touched = False
        for r in rows[1:]:
            full = next((c for c in (f"{folder}/{r[i_path]}", f"{os.path.dirname(folder)}/{r[i_path]}")
                         if c in changed), None)
            if full:
                _, new_sha, size, what = changed[full]
                r[i_sha] = new_sha
                if i_bytes is not None:
                    r[i_bytes] = str(size)
                if i_chg is not None:
                    note = f"Public copy: private locators removed ({what}); see PUBLIC_CHANGES.csv."
                    r[i_chg] = (r[i_chg] + " " + note).strip() if r[i_chg] not in ("", "none") else note
                touched = True
        if touched:
            buf = io.StringIO()
            csv.writer(buf, lineterminator=lt).writerows(rows)
            new = buf.getvalue().encode("utf-8")
            old = open(p, "rb").read()
            prev = changed.get(p)
            what = (prev[3] + "; " if prev else "") + "hashes of changed files updated"
            changed[p] = (sha(old), sha(new), len(new), what)
            open(dst, "wb").write(new)

    # Inventory: the snapshot hash of each changed file.
    inv = os.path.join(out, "INVENTORY.csv")
    text = open(inv, encoding="utf-8", newline="").read()
    rows = list(csv.reader(io.StringIO(text)))
    head = rows[0]
    i_note, i_snap = head.index("note"), head.index("snapshot_sha256")
    for r in rows[1:]:
        if r[i_note] in changed:
            r[i_snap] = changed[r[i_note]][1]
    buf = io.StringIO()
    csv.writer(buf, lineterminator="\r\n").writerows(rows)
    new = buf.getvalue().encode("utf-8")
    old = open("INVENTORY.csv", "rb").read()
    prev = changed.get("INVENTORY.csv")
    changed["INVENTORY.csv"] = (sha(old), sha(new), len(new),
                                (prev[3] + "; " if prev else "") + "snapshot hashes of changed files updated")
    open(inv, "wb").write(new)

    with open(os.path.join(out, "PUBLIC_CHANGES.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["path", "private_sha256", "public_sha256", "public_bytes", "what_changed"])
        for p in sorted(changed):
            w.writerow([p, *changed[p]])
    if map_csv:
        with open(map_csv, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["placeholder", "private_drive_id"])
            for k, v in red.ids.items():
                w.writerow([v, k])
    print(f"{len(files)} files copied, {len(changed)} changed, {len(red.ids)} Drive IDs replaced")


if __name__ == "__main__":
    main()
