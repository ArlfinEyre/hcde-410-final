#!/usr/bin/env python3
"""Reconstruct the selected 200 original texts from the encrypted candidate archive.

Only works after decrypting the private 250-candidate CSV. Uses pseudonymous
sample IDs from the published 200-row analysis table; no raw text is published.
"""
import csv
from collections import Counter
from pathlib import Path

private = Path("data_private")
candidate_path = private / "steam_200_plus_reserves_private.csv"
selection_path = Path("data/study_sample_200.csv")

if not candidate_path.exists():
    raise SystemExit("Decrypt data_encrypted/steam_stratified_sample_encrypted.json first.")

with candidate_path.open(encoding="utf-8", newline="") as stream:
    candidates = list(csv.DictReader(stream))
with selection_path.open(encoding="utf-8", newline="") as stream:
    selected = list(csv.DictReader(stream))

by_id = {r["sample_id"]: r for r in candidates}
if len(by_id) != len(candidates):
    raise ValueError("Duplicate sample ID in private candidates.")

rows = []
for item in selected:
    record = dict(by_id[item["sample_id"]])
    if record["period"] != item["period"]:
        raise ValueError("Period mismatch for " + item["sample_id"])
    record["final_selection"] = (
        "reserve_replacement" if record["selection"] == "reserve"
        else "initial_primary"
    )
    rows.append(record)

period_counts = Counter(row["period"] for row in rows)
if len(rows) != 200 or len({row["review_id"] for row in rows}) != 200:
    raise ValueError("Expected 200 distinct selected reviews.")
if len(period_counts) != 5 or any(n != 40 for n in period_counts.values()):
    raise ValueError("Expected 40 reviews in each period.")
if any(not row["review"].strip() for row in rows):
    raise ValueError("The selected sample contains an empty review.")

output = private / "steam_screened_200_private.csv"
output.parent.mkdir(parents=True, exist_ok=True)
with output.open("w", newline="", encoding="utf-8") as stream:
    fields = list(rows[0])
    writer = csv.DictWriter(stream, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
output.chmod(0o600)
print("Reconstructed 200 reviews at", output, "(not committed publicly)")
