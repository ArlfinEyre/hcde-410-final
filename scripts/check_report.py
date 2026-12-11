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
import matplotlib.pyplot as plt
from matplotlib.container import BarContainer
import nbformat

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
notebook_file = ROOT / "beyond_gameplay.ipynb"
nb = json.loads(notebook_file.read_text(encoding="utf-8"))
assert nb["nbformat"] == 4
nbformat.validate(nbformat.read(notebook_file, as_version=4))
cells = nb["cells"]
source = lambda cell: "".join(cell.get("source", []))
main_headings = [
    source(c).splitlines()[0]
    for c in cells if c["cell_type"] == "markdown"
    and source(c).startswith("## ")
]
expected = [
    "## Introduction",
    "## Background",
    "## Research Questions",
    "## Methodology",
    "## Findings",
    "## Discussion",
    "## Conclusion",
    "## References",
]
assert main_headings == expected, (main_headings, expected)
# The short section names retain the rubric's required content.
assert any(source(c).startswith("## Discussion\n") and
           "### Limitations" in source(c) and "### Implications" in source(c)
           for c in cells if c["cell_type"] == "markdown")

csv_path = ROOT / "data/reviews_200.csv"
with csv_path.open(newline="", encoding="utf-8") as stream:
    rows = list(csv.DictReader(stream))
assert len(rows) == 200
assert all(r["review_text"].strip() for r in rows)
assert not {"review_id", "steamid", "personaname", "profile_url"}.intersection(rows[0])
assert len({r["sample_id"] for r in rows}) == 200
assert all(float(r["civ6_hours_at_review"]) >= 0 for r in rows)
assert all(r["review_created_utc"] <= r["review_last_edited_utc"] for r in rows)
assert all(r["edited_after_creation"] in {"True", "False"} for r in rows)
assert all(r["issue_tags"] or r["feedback_level"] == "F0" for r in rows)
assert all(not r["issue_tags"] for r in rows if r["feedback_level"] == "F0")
valid_tags = set("""G.ai G.balance G.diplomacy G.combat G.city G.pacing G.religion G.map G.other
U.ui U.tutorial U.visual U.audio U.localization
T.crash T.performance T.compat T.online T.mod T.bug
C.content C.dlc C.price C.paid
P.launcher P.access P.privacy P.support O.other""".split())
valid_flags = {"previous_game_comparison", "civ5_comparison", "release_readiness", "purchase_advice", "prior_experience"}
for row in rows:
    tags = row["issue_tags"].split(";") if row["issue_tags"] else []
    flags = row["framing"].split(";") if row["framing"] else []
    assert len(tags) == len(set(tags)) and set(tags) <= valid_tags, row["sample_id"]
    assert len(flags) == len(set(flags)) and set(flags) <= valid_flags, row["sample_id"]
    assert "civ5_comparison" not in flags or "previous_game_comparison" in flags
manifest = json.loads((ROOT / "data/sampling_manifest.json").read_text())
for row in rows:
    start, end = manifest["periods"][row["period"]]
    assert start <= row["review_created_utc"] <= end, row["sample_id"]
later_fields = ["civ6_total_hours_asof_2026_12", "author_public_reviews_asof_2026_12",
                "helpful_votes_asof_2026_12", "refunded_asof_2026_12"]
for field in later_fields:
    assert [r["sample_id"] for r in rows if not r[field]] == ["CIV6_2026_033"], field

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
for path in [notebook_file, ROOT / "README.md", ROOT / "CODEBOOK.md", ROOT / "data/coding_audit.md"]:
    md = "\n".join(source(c) for c in cells if c["cell_type"] == "markdown") if path == notebook_file else path.read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)]+)\)", md):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = target.split("#")[0].split("?")[0]
        assert (path.parent / target).exists(), f"Broken {path.name} link: {target}"

# The collection function must not run network collection by default.
collector_cells = [
    source(c) for c in cells if c["cell_type"] == "code"
    and "def fetch_period(" in source(c)
]
assert len(collector_cells) == 1
assert "RUN_LIVE_PILOT = False" in collector_cells[0]

# Execute all notebook code cells in the same Python namespace.
# Inspect the actual bar data during execution, not saved images.
plots = []
def capture_plots(*args, **kwargs):
    for number in plt.get_fignums():
        fig = plt.figure(number)
        fig.canvas.draw()
        assert len(fig.axes) == 1
        plots.append([list(c.datavalues) for c in fig.axes[0].containers
                      if isinstance(c, BarContainer)])
        plt.close(fig)

plt.show = capture_plots
namespace = {"__name__": "__main__"}
for index, cell in enumerate(cells):
    if cell["cell_type"] != "code":
        continue
    code = source(cell)
    print(f"Executing code cell {index}: {code.splitlines()[0]}")
    exec(compile(code, f"{notebook_file.name}:cell{index}", "exec"), namespace)

assert len(namespace["df"]) == 200
assert sum(namespace["counts"]) == 200

# Check the numerical statements in the fixed report against the computed snapshot.
assert namespace["counts"].to_dict() == {"F0": 35, "F1": 137, "F2": 19, "F3": 9}
assert namespace["family_counts"].tolist() == [79, 39, 50, 49, 37, 1]
assert namespace["topic_counts"] == {
    "AI opponents": 37, "Balance / difficulty": 28, "Diplomacy": 19,
    "Combat / units": 16, "Cities / economy": 15, "Pacing / progression": 20,
    "Religion": 7, "Map / terrain": 8}
assert namespace["period_F"].values.tolist() == [
    [5, 26, 5, 4], [5, 27, 5, 3], [7, 28, 3, 2], [7, 27, 6, 0], [11, 29, 0, 0]]
assert namespace["period_families"].values.tolist() == [
    [27,18,8,12,3,0], [14,8,7,10,19,0], [14,5,3,18,8,0],
    [11,4,19,5,5,0], [13,4,13,4,2,1]]
assert namespace["scope_counts"].tolist() == [32, 47, 86, 35]
assert namespace["framing_counts"]["civ5_comparison"].tolist() == [20, 16, 12, 5, 4]
assert namespace["framing_counts"]["release_readiness"].tolist() == [10, 5, 3, 8, 2]
assert int(namespace["edited"].sum()) == 46
assert namespace["length_table"][["Reviews", "Requests"]].values.tolist() == [[67,6],[90,9],[43,13]]
assert namespace["grouped"]["N"].tolist() == [28,27,29,31,39]
assert namespace["grouped"]["Requests"].tolist() == [7,5,4,5,0]
assert int(namespace["civ5"].sum()) == 57
assert int((namespace["civ5"] & namespace["experience"]).sum()) == 20
assert int(namespace["privacy_months"].sum()) == 15
assert set(namespace["privacy_months"].index) == {"2018-06", "2018-07"}
assert int(namespace["df"]["coding_uncertainty"].ne("").sum()) == 41
# Match the rounding used in the displayed pandas summary (ties to even).
assert float(namespace["playtime"].describe().round(1)["50%"]) == 44.6
assert namespace["word_count"].groupby(namespace["df"]["period"]).median().reindex(namespace["periods"]).tolist() == [99,39.5,25.5,28.5,19.5]
for tag, expected_count in [("C.price", 16), ("C.dlc", 11)]:
    data = namespace["df"]
    assert int((namespace["contains_tag"](data["issue_tags"], tag) & data["period"].eq("gathering_2019")).sum()) == expected_count

assert plots == [
    [namespace["counts"].tolist()],
    [namespace["topic_series"].tolist()],
    [namespace["family_counts"].sort_values().tolist()],
    [namespace["period_F"][level].tolist() for level in namespace["levels"]],
    [namespace["period_families"][name].tolist() for name in namespace["period_families"]],
    [namespace["scope_counts"].sort_values().tolist()],
], "Plotted bar data do not match the computed counts"

audit_text = (ROOT / "data/coding_audit.md").read_text(encoding="utf-8")
calibration_text, verification_text = audit_text.split("## Final human verification", 1)
calibration_ids = set(re.findall(r"CIV6_\d{4}_\d{3}", calibration_text))
reviewed = {f"CIV6_{year}_{i:03d}" for year in (2017, 2018, 2019, 2020, 2026)
            for i in range(1, 9)}
assert len(calibration_ids) == 22 and len(calibration_ids & reviewed) == 4
assert calibration_ids | reviewed <= {r["sample_id"] for r in rows}
assert reviewed <= set(re.findall(r"CIV6_\d{4}_\d{3}", verification_text))
assert len(calibration_ids | reviewed) == 58
print("All reported summary counts and six generated charts match the fixed sample.")
print("Validation succeeded: 200 unique records, 5 strata, 8 headings, "
      "working links, all analysis cells executed.")
