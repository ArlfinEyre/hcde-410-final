#!/usr/bin/env python3
"""Validate the public A7 notebook and reproduce its analysis without Steam access."""
import csv
import json
import os
import re
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
notebook_file = ROOT / "HCDE410_A4_Proposal.ipynb"
nb = json.loads(notebook_file.read_text(encoding="utf-8"))
assert nb["nbformat"] == 4
cells = nb["cells"]
source = lambda cell: "".join(cell.get("source", []))
main_headings = [
    source(c).splitlines()[0]
    for c in cells if c["cell_type"] == "markdown"
    and source(c).startswith("## ")
]
expected = [
    "## Introduction / Motivation",
    "## Background / Related Work",
    "## Research Questions or Hypotheses",
    "## Methodology",
    "## Findings",
    "## Discussion (Limitations & Implications)",
    "## Conclusion",
    "## References",
]
assert main_headings == expected, (main_headings, expected)

csv_path = ROOT / "data/study_sample_200.csv"
with csv_path.open(newline="", encoding="utf-8") as stream:
    rows = list(csv.DictReader(stream))
assert len(rows) == 200
assert all(r["review_text"].strip() for r in rows)
assert not {"review_id", "steamid", "personaname", "profile_url"}.intersection(rows[0])
assert len({r["sample_id"] for r in rows}) == 200

from check_sampling import check_sampling
check_sampling()
periods = Counter(r["period"] for r in rows)
assert len(periods) == 5 and all(n == 40 for n in periods.values())
assert all(r["feedback_level"] in {"F0", "F1", "F2", "F3"} and r["coding_note"].strip() for r in rows)
assert sum(not r["civ6_total_hours_asof_2026_12"] for r in rows) == 1
assert any(r["sample_id"] == "CIV6_2026_033" and r["review_text"] == "no" and r["feedback_level"] == "F0" for r in rows)
with (ROOT / "data/exclusions.csv").open(newline="", encoding="utf-8") as stream:
    assert len(list(csv.DictReader(stream))) == 4

# Every relative Markdown link should point to a tracked resource.
for path in (notebook_file, ROOT / "README.md"):
    md = "\n".join(map(source, cells)) if path == notebook_file else path.read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)]+)\)", md):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = target.split("#")[0].split("?")[0]
        assert (ROOT / target).exists(), f"Broken {path.name} link: {target}"

# The preserved A5 function must not run network collection by default.
collector_cells = [
    source(c) for c in cells if c["cell_type"] == "code"
    and "def fetch_period(" in source(c)
]
assert len(collector_cells) == 1
assert "RUN_LIVE_PILOT = False" in collector_cells[0]

# Execute all notebook code cells in the same Python namespace.
namespace = {"__name__": "__main__"}
for index, cell in enumerate(cells):
    if cell["cell_type"] != "code":
        continue
    code = source(cell)
    print(f"Executing code cell {index}: {code.splitlines()[0]}")
    exec(compile(code, f"{notebook_file.name}:cell{index}", "exec"), namespace)

assert len(namespace["df"]) == 200
assert sum(namespace["counts"]) == 200
print("Validation succeeded: 200 unique records, 5 strata, 8 headings, "
      "working links, all analysis cells executed.")
