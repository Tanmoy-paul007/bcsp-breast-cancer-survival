"""Clear outputs and check notebooks for patient identifiers before uploading them.

Usage:  python tools/check_notebooks.py notebooks/

For every .ipynb file in the folder it
  1. removes all cell outputs and execution counts (the file is rewritten), and
  2. searches the code and text for patient identifiers:
     TCGA barcodes (TCGA-XX-XXXX), METABRIC IDs (MB-0000) and GEO sample IDs (GSM000000).
It ends with "OK" only if no identifier was found. Uses the Python standard library only.
"""
import json
import pathlib
import re
import sys

PATTERNS = {
    "TCGA barcode": re.compile(r"TCGA-[A-Z0-9]{2}-[A-Z0-9]{4}"),
    "METABRIC ID": re.compile(r"\bMB-\d{4}\b"),
    "GEO sample ID": re.compile(r"\bGSM\d{5,}\b"),
}


def clean(path):
    nb = json.loads(path.read_text(encoding="utf-8"))
    cleared = 0
    for cell in nb.get("cells", []):
        if cell.get("cell_type") == "code":
            cleared += len(cell.get("outputs", []))
            cell["outputs"] = []
            cell["execution_count"] = None
    path.write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    text = "\n".join("".join(c.get("source", "")) for c in nb.get("cells", []))
    hits = {name: sorted(set(p.findall(text)))[:5] for name, p in PATTERNS.items() if p.search(text)}
    return cleared, hits


def main(folder):
    files = sorted(pathlib.Path(folder).glob("*.ipynb"))
    if not files:
        print(f"No .ipynb files in {folder}")
        return 1
    bad = False
    for f in files:
        cleared, hits = clean(f)
        status = "FOUND IDENTIFIERS " + str(hits) if hits else "clean"
        bad |= bool(hits)
        print(f"{f.name}: {cleared} outputs removed; {status}")
    print("STOP: remove the identifiers above before uploading." if bad else "OK: safe to upload.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "notebooks"))
