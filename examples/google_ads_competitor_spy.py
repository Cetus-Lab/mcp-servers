#!/usr/bin/env python3
"""Spy on competitor Google Search, YouTube & Display ads + EU DSA impression counts
in < 2 seconds without residential proxies.

Free $5/month API token: https://apify.com/cetus/google-ads-transparency-scraper
"""
import json, os, urllib.request

TOKEN = os.environ["APIFY_TOKEN"]
PAYLOAD = {
    "queries": ["shopify.com", "booking.com"],
    "region": "IT",
    "minDaysActive": 30,
    "includeCreativeDetails": True,
    "maxAdsPerQuery": 25,
}

req = urllib.request.Request(
    f"https://api.apify.com/v2/acts/cetus~google-ads-transparency-scraper/run-sync-get-dataset-items?token={TOKEN}",
    data=json.dumps(PAYLOAD).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST",
)
ads = json.loads(urllib.request.urlopen(req, timeout=60).read())
for ad in ads[:5]:
    print(ad["advertiserName"], "|", ad["adFormat"], "| active days:", ad["daysActive"], "| EU impressions:", ad.get("euTotalImpressionsMin"), "-", ad.get("euTotalImpressionsMax"))
