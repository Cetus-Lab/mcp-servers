#!/usr/bin/env python3
"""Discover live Shopify stores by keyword and extract verified merchant emails,
installed Shopify apps (Klaviyo, Gorgias, Recharge), ad pixels, and product pricing.

Free $5/month API token: https://apify.com/cetus/shopify-store-leads-scraper
"""
import json, os, urllib.request

TOKEN = os.environ["APIFY_TOKEN"]
PAYLOAD = {
    "keywords": ["matcha", "specialty coffee"],
    "onlyWithEmails": True,
    "mustMissGrowthTool": "any",
    "maxStores": 20,
}

req = urllib.request.Request(
    f"https://api.apify.com/v2/acts/cetus~shopify-store-leads-scraper/run-sync-get-dataset-items?token={TOKEN}",
    data=json.dumps(PAYLOAD).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST",
)
stores = json.loads(urllib.request.urlopen(req, timeout=90).read())
for st in stores[:10]:
    print(st["domain"], "| email:", st.get("primaryEmail"), "| apps:", st.get("installedApps"), "| gaps:", st.get("agencyPitchOpportunities"))
