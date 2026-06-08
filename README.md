# GBFS feed — how to make it work, live and visual

## What this is
Your `gbfs.json` is part of **GBFS** (General Bikeshare Feed Specification) — the open
standard micromobility operators publish so apps (Google Maps, Transit, Apple Maps,
city dashboards) can read live vehicle locations. Bird, Lime, Veo, Spin all publish it.

The file you started with was a single `free_bike_status.json` (GBFS v2.x). That alone
won't "work" in any consumer because:

1. Consumers start at the **root `gbfs.json`** (the auto-discovery file) which lists the
   URLs of every other feed. Without it, nothing finds your data.
2. Your raw dump was missing GBFS-required fields — notably `last_reported` on each
   vehicle, and a `vehicle_type_id` that links to a `vehicle_types.json`.

This folder fixes both.

## Files
- `gbfs.json`              — root auto-discovery file (edit the URLs to your host)
- `system_information.json`— required system metadata
- `vehicle_types.json`     — defines the scooter / bike types
- `free_bike_status.json`  — live vehicle positions (generate from your raw dump)
- `make_free_bike_status.py` — converts a raw Bird dump into a valid free_bike_status.json

## Generate the live feed from your raw dump
```
python3 make_free_bike_status.py raw_feed.json > free_bike_status.json
```

## Serve it (any static host works)
GBFS just needs to be reachable over HTTPS with CORS enabled. Quick local test:
```
cd gbfs && python3 -m http.server 8000
```
Then your feeds are at http://localhost:8000/gbfs.json etc.
For production: drop these on S3 / Cloudflare / Netlify / GitHub Pages and set
`Access-Control-Allow-Origin: *` so map apps can fetch them.

Re-generate `free_bike_status.json` on a schedule (cron every minute) so it stays live.
Keep `ttl` honest — it tells consumers how often to re-poll.

## Validate it
Paste your public `gbfs.json` URL into the official validator:
https://gbfs-validator.mobilitydata.org/

## See it on a map
- The interactive map I built reads any `free_bike_status.json` URL (CORS required).
- Or register the feed with MobilityData so it flows into Google Maps / Transit.
