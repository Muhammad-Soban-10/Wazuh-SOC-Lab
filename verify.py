"""Run with Python 3.10+ from any directory. Uses the standard library."""
import csv
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check(ok, message):
    if not ok:
        raise ValueError(message)


def main():
    index = json.loads((ROOT / "evidence/index.json").read_text(encoding="utf-8"))
    viewer = (ROOT / "Walkthrough.html").read_text(encoding="utf-8")
    cases, _ = json.JSONDecoder().raw_decode(viewer.split("const cases=", 1)[1])
    figures = [f for case in cases for f in case["figures"]]
    check(len(cases) == 6 and sorted(figures, key=lambda f: f["id"]) == index, "Viewer data")
    check([f["id"] for f in index] == [f"E{i:02}" for i in range(1, 17)], "Exhibit IDs")
    for item in index:
        data = (ROOT / item["path"]).read_bytes()
        check(hashlib.sha256(data).hexdigest() == item["sha256"], item["path"])
    for doc in ROOT.rglob("*.md"):
        for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
            if not link.startswith("https://"):
                check((doc.parent / link.split("#")[0]).is_file(), link)
    for link in re.findall(r'href="([^"]+)"', viewer):
        check((ROOT / link).is_file(), link)
    with (ROOT / "evidence/counts.csv").open(encoding="utf-8", newline="") as table:
        counts = [int(row["count"]) for row in csv.DictReader(table)]
    check(len(counts) == 10 and sum(counts) == 1325 and counts[0] == 830, "E14 subtotal")
    print("OK | 6 cases | 16 exhibit hashes | local links | 1,325 records in E14")


if __name__ == "__main__":
    main()
