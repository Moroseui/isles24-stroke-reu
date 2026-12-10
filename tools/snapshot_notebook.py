"""Make a reviewed snapshot of an executed Colab notebook for this repository.

Keeps every cell's code, markdown and printed outputs as they ran. Removes only
account details that Colab stores in cell metadata (the signed-in user's name
and Google user ID) and widget state. Prints what it removed, so the study's
MANIFEST.csv can record it. The original file is not changed.

Usage: python tools/snapshot_notebook.py ORIGINAL.ipynb SNAPSHOT.ipynb
"""
import hashlib
import json
import sys


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def main(src, dst):
    with open(src, encoding="utf-8") as f:
        nb = json.load(f)
    removed = {"executionInfo.user": 0, "widgets": 0, "attachments": 0}
    if "widgets" in nb.get("metadata", {}):
        del nb["metadata"]["widgets"]
        removed["widgets"] += 1
    for cell in nb.get("cells", []):
        info = cell.get("metadata", {}).get("executionInfo")
        if isinstance(info, dict) and "user" in info:
            del info["user"]
            removed["executionInfo.user"] += 1
        if "attachments" in cell:
            removed["attachments"] += len(cell["attachments"])
        for out in cell.get("outputs", []):
            data = out.get("data", {})
            if "application/vnd.jupyter.widget-view+json" in data:
                del data["application/vnd.jupyter.widget-view+json"]
                removed["widgets"] += 1
    with open(dst, "w", encoding="utf-8") as f:
        json.dump(nb, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print(json.dumps({"original_sha256": sha256(src), "snapshot_sha256": sha256(dst),
                      "removed": removed}))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
