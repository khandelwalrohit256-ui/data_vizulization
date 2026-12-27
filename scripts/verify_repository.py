"""Verify preservation of original native files and basic repository integrity."""
from pathlib import Path
import hashlib
import json
import re
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def git_blob_hash(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def main():
    manifest = json.loads((ROOT / "docs/original-files.json").read_text())
    assert len(manifest) == 9
    assert len({entry["path"] for entry in manifest}) == 9
    for entry in manifest:
        path = ROOT / entry["path"]
        data = path.read_bytes()
        assert len(data) == entry["bytes"], path
        assert git_blob_hash(data) == entry["sha"], path
        if path.suffix in {".xlsx", ".pbix"}:
            with zipfile.ZipFile(path) as archive:
                assert archive.testzip() is None, path
        elif path.suffix == ".twb":
            ET.fromstring(data)
    original = ROOT / "tableau/09-10-sales-regression-original.twb"
    root = ET.parse(original).getroot()
    connections = [el for el in root.iter("connection") if el.get("class") == "excel-direct"]
    assert len(connections) == 1
    filename = connections[0].get("filename", "")
    assert filename.replace(chr(92), "/").endswith("/Regression_Model_Practical_Dataset.xlsx")
    assert (ROOT / "excel/08-regression-what-if-analysis.xlsx").is_file()
    for path in [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]:
        for match in re.finditer(r"\]\(([^)]+)\)", path.read_text()):
            link = match[1]
            if link.startswith(("https://", "http://", "#", "mailto:")):
                continue
            assert (path.parent / link.split("#", 1)[0]).exists(), (path, link)
    for path in (ROOT / "previews").glob("*.png"):
        assert path.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
    assert len(list((ROOT / "previews").glob("*.png"))) == 3
    print("Verified 9 original native files, Tableau source reference, 3 PNG previews and Markdown links.")
    print("Static integrity checks passed; native BI refresh and rendering are not tested.")


if __name__ == "__main__":
    main()
