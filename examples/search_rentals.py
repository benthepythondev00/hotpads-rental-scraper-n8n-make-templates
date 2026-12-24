#!/usr/bin/env python3
from __future__ import annotations

import json
import os
import sys
import urllib.request

api_key = os.environ.get("RAPIDAPI_KEY", "").strip()
if not api_key:
    raise SystemExit("Set RAPIDAPI_KEY from https://rapidapi.com/benthepythondev0/api/hotpads-rental-scraper")

location = sys.argv[1] if len(sys.argv) > 1 else "austin-tx"
property_type = sys.argv[2] if len(sys.argv) > 2 else "apartments-for-rent"
max_listings = max(1, min(20, int(sys.argv[3]) if len(sys.argv) > 3 else 5))

payload = {
    "mode": "search",
    "location": location,
    "propertyType": property_type,
    "sortBy": "newest",
    "maxListings": max_listings,
    "includePhotos": True,
}

req = urllib.request.Request(
    "https://hotpads-rental-scraper.p.rapidapi.com/",
    data=json.dumps(payload).encode("utf-8"),
    method="POST",
    headers={
        "Content-Type": "application/json",
        "x-rapidapi-host": "hotpads-rental-scraper.p.rapidapi.com",
        "x-rapidapi-key": api_key,
    },
)

with urllib.request.urlopen(req, timeout=90) as resp:
    rows = json.loads(resp.read().decode("utf-8"))
print(json.dumps(rows, indent=2))
