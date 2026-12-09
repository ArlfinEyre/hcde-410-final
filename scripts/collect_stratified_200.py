#!/usr/bin/env python3
"""Collect COMPLETE fixed-period Steam review frames and draw seeded samples.

The source collector is the tested fetch_period function in the A5 notebook.
Save fresh API results and sampling candidates locally as CSV files.
"""
import hashlib
import json
import time
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

nb = json.loads(Path("HCDE410_A4_Proposal.ipynb").read_text("utf-8"))
code = next("".join(c["source"]) for c in nb["cells"]
            if c["cell_type"] == "code" and "def fetch_period(" in "".join(c["source"]))
if "RUN_LIVE_PILOT = False" not in code:
    raise RuntimeError("Unexpected source notebook; review it before collecting")
ns = {}
exec(compile(code, "A5:fetch_period", "exec"), ns)
fetch_period = ns["fetch_period"]
periods = ns["PERIODS"]
private = Path("data_private")
private.mkdir(exist_ok=True)
for filename in ("full_steam_frame_private.csv", "steam_200_plus_reserves_private.csv", "stratified_collection_manifest.json"):
    if (private / filename).exists():
        raise FileExistsError("Existing snapshot: use a fresh clone or archive " + str(private / filename))

frame_parts, sample_parts, statuses, samples_per_period = [], [], [], {}
drawn_ranks = {}
for i, label in enumerate(periods):
    frame, stat = fetch_period(label, max_pages=50, page_size=100, wait_seconds=1.5)
    api_count = stat["matching_reported"]
    if not stat["complete_frame"] or api_count is None or stat["seen_ids"] != api_count:
        raise RuntimeError("Incomplete sampling frame for " + label + ": " + str(stat))
    if len(frame) != api_count:
        raise RuntimeError("Some returned reviews failed the inclusion checks: " + label)
    if len(frame) == 0 or frame["review_id"].duplicated().any():
        raise RuntimeError("Missing or duplicate review IDs in " + label)
    stat["validated_review_rows"] = len(frame)
    stat["nonblank_eligible"] = int(frame["review"].fillna("").str.strip().ne("").sum())
    stat["blank_excluded"] = len(frame) - stat["nonblank_eligible"]
    stat["edited"] = int((frame["updated_utc"] != frame["created_utc"]).sum())
    statuses.append(stat)
    frame_parts.append(frame)
    eligible = frame[frame["review"].fillna("").str.strip().ne("")].copy()
    eligible["_numeric_id"] = eligible["review_id"].map(int)
    eligible = eligible.sort_values("_numeric_id").drop(columns="_numeric_id").reset_index(drop=True)
    if len(eligible) < 50:
        raise RuntimeError("Fewer than 50 nonblank reviews in " + label)
    candidate_count = 50
    picked = eligible.sample(n=candidate_count, replace=False, random_state=410 + i)
    drawn_ranks[label] = [int(j) + 1 for j in picked.index]
    picked = picked.reset_index(drop=True).copy()
    picked.insert(0, "selection", ["primary" if j < 40 else "reserve"
                                    for j in range(candidate_count)])
    picked.insert(0, "sample_id", [
        "CIV6_" + label.split("_")[-1] + "_" + str(j + 1).zfill(3)
        for j in range(candidate_count)
    ])
    sample_parts.append(picked)
    samples_per_period[label] = {
        "primary_count": min(40, candidate_count),
        "reserve_count": max(0, candidate_count - 40),
        "full_frame_nonblank_count": len(eligible),
    }
    print("VERIFIED FRAME", label, "matched:", stat["seen_ids"],
          "validated:", len(frame), "pages_cap:", stat["pages_requested_max"],
          "primary:", samples_per_period[label]["primary_count"])
    time.sleep(1.5)

full = pd.concat(frame_parts, ignore_index=True)
selected = pd.concat(sample_parts, ignore_index=True)
full_path = private / "full_steam_frame_private.csv"
sample_path = private / "steam_200_plus_reserves_private.csv"
full.to_csv(full_path, index=False)
selected.to_csv(sample_path, index=False)
full_sha = hashlib.sha256(full_path.read_bytes()).hexdigest()
sample_sha = hashlib.sha256(sample_path.read_bytes()).hexdigest()
manifest = {
    "app_id": 289070,
    "source": "https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/",
    "collected_at_utc": datetime.now(timezone.utc).isoformat(),
    "sampling_method": "Complete frames followed by random sample (seed 410+period index) after sorting numeric review IDs",
    "seed_base": 410,
    "sampling_audit": {
        "rank_definition": "One-based position in nonblank frame sorted by numeric review ID",
        "draw_order": "First 40 primary, next 10 reserve",
        "replace": False,
        "weights": None,
        "seed_by_period": {label: 410+i for i, label in enumerate(periods)},
        "drawn_ranks_1based": drawn_ranks,
    },
    "filters": {"review_type": "negative", "purchase_type": "Steam",
                "language": "english", "filter": "Recent",
                "filter_offtopic_activity": True},
    "periods": periods,
    "frames": statuses,
    "per_period_draws": samples_per_period,
    "all_frames_complete": all(s["complete_frame"] and
                               s["seen_ids"] == s["matching_reported"]
                               for s in statuses),
    "total_api_ids": sum(s["seen_ids"] for s in statuses),
    "total_validated_api_rows": len(full),
    "primary_candidate_n": int((selected["selection"] == "primary").sum()),
    "reserve_candidate_n": int((selected["selection"] == "reserve").sum()),
    "sha256_full_private": full_sha, "sha256_sample_private": sample_sha,
    "cautions": [
        "This is a drawn sample, not yet manually coded F0-F3.",
        "API English labels can be inaccurate; human language validation pending.",
        "Some reviews are edited after creation, affecting period interpretations.",
        "Equal-sized period strata are not proportional to Steam review volume."
    ],
}
(private / "stratified_collection_manifest.json").write_text(
    json.dumps(manifest, indent=2) + "\n", "utf-8"
)
print("Saved full reviews and primary/reserve candidates to", private)
print("FULL COLLECTION SUCCESS: frames=", manifest["total_api_ids"],
      "sampled=", manifest["primary_candidate_n"],
      "reserves=", manifest["reserve_candidate_n"])
if manifest["primary_candidate_n"] < 200:
    print("WARNING: fewer than 200 sample candidates; revise claims accordingly.")
