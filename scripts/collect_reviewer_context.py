#!/usr/bin/env python3
"""Collect nonidentifying reviewer/review metadata without re-sampling.

This is a NEW time-stamped snapshot, not the November creation-time snapshot.
Review IDs are encrypted for local joins; SteamID/profile fields are NEVER stored.
"""
import base64
import csv
import gzip
import hashlib
import io
import json
import os
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import requests
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

SOURCE = "https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/"
PERIODS = {
    "base_2017": ("2017-03-01", "2017-08-31"),
    "rise_fall_2018": ("2018-03-01", "2018-08-31"),
    "gathering_2019": ("2019-03-01", "2019-08-31"),
    "frontier_2020": ("2020-06-01", "2020-11-30"),
    "recent_2026": ("2026-05-01", "2026-10-31"),
}
OUT = Path("data")
PRIV = Path("data_private")
CIPHER = Path("data_encrypted")
for d in (OUT, PRIV, CIPHER):
    d.mkdir(parents=True, exist_ok=True)
session = requests.Session()

def ts(day, end=False):
    return int(datetime.fromisoformat(day + ("T23:59:59+00:00" if end else "T00:00:00+00:00")).timestamp())

def get_page(config):
    for i in range(5):
        response = session.get(SOURCE, params={"input_json": json.dumps(config)}, timeout=45)
        if response.status_code == 429 or response.status_code >= 500:
            if i == 4: response.raise_for_status()
            time.sleep(min(45, 4 * 2**i))
            continue
        response.raise_for_status()
        payload = response.json()
        body = payload.get("response", payload)
        if not isinstance(body, dict): raise RuntimeError("Malformed API response")
        return body
    raise RuntimeError("No successful Steam response")

def hours(v):
    return "" if v is None else round(float(v)/60, 3)

def datestr(v):
    return "" if v is None or not v else datetime.fromtimestamp(int(v), tz=timezone.utc).isoformat()

FIELDS = [
    "review_id", "period", "retrieved_utc", "review_created_utc_now", "review_updated_utc_now",
    "author_num_reviews_current", "author_playtime_at_review_hours",
    "author_playtime_forever_hours_current", "author_playtime_last_two_weeks_hours_current",
    "author_deck_playtime_at_review_hours", "author_last_played_utc_current",
    "votes_up_current", "votes_funny_current", "weighted_vote_score_current",
    "review_comment_count_current", "received_for_free", "refunded_current",
    "developer_response_present", "developer_response_utc",
    "primarily_steam_deck_at_review", "written_during_early_access", "steam_purchase",
]
records = []
matched = {}
collected = datetime.now(timezone.utc).isoformat()
for period,(first,last) in PERIODS.items():
    config = {
        "appid": 289070,
        "filter": 1,
        "review_type": 2,
        "purchase_type": 0,
        "languages": ["english"],
        "num_per_page": 100,
        "filter_offtopic_activity": True,
        "date_range_start": ts(first),
        "date_range_end": ts(last, True),
        "cursor": "*",
    }
    seen=set()
    total=None
    pages=0
    while pages < 70:
        body=get_page(config)
        batch=body.get("reviews") or []
        total_new = body.get("total_matching")
        if total_new is None:raise RuntimeError("Missing total matching")
        if total is None:total=int(total_new)
        if total!=int(total_new):raise RuntimeError(period+": matching changed while paging")
        pages+=1
        if not batch and len(seen)!=total:raise RuntimeError(period+": empty early page")
        for r in batch:
            rid=str(r.get("recommendationid",""))
            if not rid or rid in seen: continue
            seen.add(rid)
            a=r.get("author") or {}
            # DO NOT store steamid, personaname, profile URL, avatar or hardware spec.
            records.append({
                "review_id":rid, "period":period, "retrieved_utc":collected,
                "review_created_utc_now":datestr(r.get("timestamp_created")),
                "review_updated_utc_now":datestr(r.get("timestamp_updated")),
                "author_num_reviews_current":a.get("num_reviews",""),
                "author_playtime_at_review_hours":hours(a.get("playtime_at_review")),
                "author_playtime_forever_hours_current":hours(a.get("playtime_forever")),
                "author_playtime_last_two_weeks_hours_current":hours(a.get("playtime_last_two_weeks")),
                "author_deck_playtime_at_review_hours":hours(a.get("deck_playtime_at_review")),
                "author_last_played_utc_current":datestr(a.get("last_played")),
                "votes_up_current":r.get("votes_up",""),
                "votes_funny_current":r.get("votes_funny",""),
                "weighted_vote_score_current":r.get("weighted_vote_score",""),
                "review_comment_count_current":r.get("comment_count",""),
                "received_for_free":r.get("received_for_free",""),
                "refunded_current":r.get("refunded",""),
                "developer_response_present":bool(r.get("developer_response")),
                "developer_response_utc":datestr(r.get("timestamp_dev_responded")),
                "primarily_steam_deck_at_review":r.get("primarily_steam_deck",""),
                "written_during_early_access":r.get("written_during_early_access",""),
                "steam_purchase":r.get("steam_purchase",""),
            })
        if len(seen)==total:break
        nxt=body.get("cursor")
        if not nxt or nxt==config["cursor"] or not batch:raise RuntimeError(period+": incomplete cursor frame")
        config["cursor"]=nxt
        time.sleep(1.3)
    if len(seen)!=total:raise RuntimeError(period+": failed to complete API frame")
    matched[period]={"total_matching_at_retrieval":total,"retrieved_unique_ids":len(seen),"pages":pages}
    print(period,"metadata rows",len(seen),"pages",pages)

buf=io.StringIO(newline="")
writer=csv.DictWriter(buf,fieldnames=FIELDS)
writer.writeheader()
writer.writerows(records)
data=buf.getvalue().encode("utf-8")
(PRIV/"review_metadata_full_private.csv").write_bytes(data)
pub=serialization.load_pem_public_key(Path("scripts/steam_pilot_public_key.pem").read_bytes())
key=os.urandom(32)
nonce=os.urandom(12)
encrypted=AESGCM(key).encrypt(nonce,gzip.compress(data,compresslevel=9),b"HCDE410_STEAM_PILOT_V1")
wrapped=pub.encrypt(key,padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()),algorithm=hashes.SHA256(),label=None))
b64=lambda x:base64.b64encode(x).decode("ascii")
archive={
    "format":"HCDE410_STEAM_PILOT_V1",
    "created_utc":collected,
    "algorithm":"gzip + AES-256-GCM + RSA-OAEP-SHA256",
    "encrypted_key_b64":b64(wrapped),"nonce_b64":b64(nonce),
    "encrypted_data_b64":b64(encrypted),"sha256_raw_csv":hashlib.sha256(data).hexdigest(),
}
(CIPHER/"steam_reviewer_metadata_encrypted.json").write_text(json.dumps(archive,indent=2)+"\n",encoding="utf-8")
availability={field:sum(str(r.get(field,""))!="" for r in records) for field in FIELDS if field not in ("review_id","period","retrieved_utc")}
manifest={
    "retrieved_at_utc":collected,
    "source":SOURCE,
    "collection_scope":"Same five date windows, negative English-labelled Steam-purchase reviews",
    "rows":len(records),
    "periods":matched,
    "field_nonblank_counts":availability,
    "private_join_key":"review_id; only in encrypted archive",
    "metadata_not_in_original_snapshot":True,
    "interpretation":"Lifetime playtime, review count, helpful votes, last played and other activity fields reflect a new retrieval snapshot, NOT their values in the original review year",
    "privacy":"No Steam IDs, names, profile links, avatar or device hardware are stored",
}
(OUT/"reviewer_metadata_availability.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
print("Encrypted",len(records),"review metadata records. No identifying reviewer fields stored.")
