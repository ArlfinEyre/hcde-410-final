#!/usr/bin/env python3
"""Replay the historical random draw and exclusions without contacting Steam."""
import argparse
import hashlib
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def check_sampling(frame_path=None):
    manifest = json.loads((ROOT / "data/stratified_collection_manifest.json").read_text())
    sample = pd.read_csv(ROOT / "data/study_sample_200.csv", keep_default_na=False)
    excluded = pd.read_csv(ROOT / "data/exclusions.csv", keep_default_na=False)
    audit = manifest["sampling_audit"]
    frame = None
    if frame_path is not None:
        path = Path(frame_path)
        if hashlib.sha256(path.read_bytes()).hexdigest() != manifest["sha256_full_private"]:
            raise ValueError("Input does not match the original archived frame")
        frame = pd.read_csv(path, dtype={"review_id": str}, keep_default_na=False)
        assert len(frame) == manifest["total_validated_api_rows"]
    selected_ids = []
    matched_texts = 0
    for period in manifest["periods"]:
        n = manifest["per_period_draws"][period]["full_frame_nonblank_count"]
        seed = audit["seed_by_period"][period]
        draw = pd.Series(range(1, n + 1)).sample(n=50, replace=False, random_state=seed).tolist()
        assert draw == audit["drawn_ranks_1based"][period], (period, "draw mismatch")
        ids = [f"CIV6_{period.split('_')[-1]}_{j:03d}" for j in range(1, 51)]
        replacements = excluded[excluded["period"] == period]
        assert set(replacements["excluded_id"]).issubset(ids[:40])
        assert replacements["replacement_id"].tolist() == ids[40:40 + len(replacements)]
        final = [x for x in ids[:40] if x not in set(replacements["excluded_id"])]
        final += replacements["replacement_id"].tolist()
        assert len(final) == len(set(final)) == 40
        assert set(final) == set(sample.loc[sample["period"] == period, "sample_id"])
        selected_ids.extend(final)
        if frame is not None:
            group = frame[frame["period"] == period].copy()
            group = group[group["review"].str.strip().ne("")].copy()
            group["numeric_id"] = group["review_id"].map(int)
            assert group["review_id"].is_unique and len(group) == n
            group = group.sort_values("numeric_id").reset_index(drop=True)
            for sample_id in final:
                original = group.iloc[draw[ids.index(sample_id)] - 1]
                actual = sample.loc[sample["sample_id"] == sample_id].iloc[0]
                normalize = lambda t: t.replace("\r\n", "\n").replace("\r", "\n")
                assert normalize(original["review"]) == normalize(actual["review_text"]), sample_id
                assert original["created_utc"][:10] == actual["review_created_utc"], sample_id
                assert original["updated_utc"][:10] == actual["review_last_edited_utc"], sample_id
                assert abs(float(original["playtime_at_review_hours"]) - float(actual["civ6_hours_at_review"])) <= 0.1, sample_id
                assert str(original["edited_since_creation"]).lower() == str(actual["edited_after_creation"]).lower(), sample_id
                matched_texts += 1
    assert len(selected_ids) == len(set(selected_ids)) == len(sample) == 200
    print("Sampling audit: 250 random draw positions and all 200 final sample IDs match.")
    if frame is not None:
        assert matched_texts == 200
        print("Original frame hash and 200 source texts match.")
    else:
        print("Text-to-source verification requires the original frame file (--frame).")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frame", type=Path, help="Original full-frame CSV, if available")
    check_sampling(parser.parse_args().frame)
