#!/usr/bin/env python3
"""
Convert a raw Bird-style vehicle dump into a GBFS v2.3-valid free_bike_status.json.

Usage:
    python3 make_free_bike_status.py raw_feed.json > free_bike_status.json

What it fixes vs the raw dump:
  - wraps in proper {last_updated, ttl, version, data:{bikes:[...]}} envelope
  - adds required per-vehicle `last_reported` (GBFS requires it)
  - maps `vehicle_type` -> `vehicle_type_id` (links to vehicle_types.json)
  - keeps bike_id, lat, lon, is_reserved, is_disabled
"""
import json, sys, time

TYPE_MAP = {
    "scooter": "scooter_standard",
    "bike": "bike_standard",
}

def convert(raw):
    now = raw.get("last_updated", int(time.time()))
    out_bikes = []
    for b in raw["data"]["bikes"]:
        out_bikes.append({
            "bike_id": b["bike_id"],
            "lat": b["lat"],
            "lon": b["lon"],
            "is_reserved": b.get("is_reserved", 0),
            "is_disabled": b.get("is_disabled", 0),
            "vehicle_type_id": TYPE_MAP.get(b.get("vehicle_type", "scooter"), "scooter_standard"),
            "last_reported": now,
        })
    return {
        "last_updated": now,
        "ttl": 60,
        "version": "2.3",
        "data": {"bikes": out_bikes},
    }

if __name__ == "__main__":
    raw = json.load(open(sys.argv[1]))
    print(json.dumps(convert(raw), indent=2))
