#!/usr/bin/env python3
"""Query live Fortune-500 Workday/Personio and 114+ Tech Unicorn Greenhouse/Ashby/Lever job boards
by keyword in < 3 seconds.

Free $5/month API token:
- https://apify.com/cetus/workday-personio-career-jobs-scraper
- https://apify.com/cetus/ats-jobs-hiring-signals-mcp
"""
import json, os, urllib.request

TOKEN = os.environ["APIFY_TOKEN"]
for actor in ["workday-personio-career-jobs-scraper", "ats-jobs-hiring-signals-mcp"]:
    req = urllib.request.Request(
        f"https://api.apify.com/v2/acts/cetus~{actor}/run-sync-get-dataset-items?token={TOKEN}",
        data=json.dumps({"keywords": ["AI Engineer", "Rust"], "maxJobs": 15}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    jobs = json.loads(urllib.request.urlopen(req, timeout=60).read())
    print(f"=== {actor}: {len(jobs)} jobs ===")
    for j in jobs[:3]:
        print(" ", j.get("company") or j.get("companyName"), "|", j["title"], "|", j.get("location"))
