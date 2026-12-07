#!/usr/bin/env python3
"""3-in-1 Website Contact Extractor, 65+ Tech Stack/Pixel Detector & Bulk MX/SPF/DMARC Email Verifier.
Drop-in compatible with Google Maps Scraper exports (`inputDatasetId` / `startUrls`).

Free $5/month API token: https://apify.com/cetus/website-contact-techstack-email-verifier
"""
import json, os, urllib.request

TOKEN = os.environ["APIFY_TOKEN"]
PAYLOAD = {
    "websites": ["https://www.velasca.com", "https://stripe.com"],
    "crawlContactAndLegalPages": True,
    "detectTechStack": True,
    "verifyEmailsAndDns": True,
}

req = urllib.request.Request(
    f"https://api.apify.com/v2/acts/cetus~website-contact-techstack-email-verifier/run-sync-get-dataset-items?token={TOKEN}",
    data=json.dumps(PAYLOAD).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST",
)
leads = json.loads(urllib.request.urlopen(req, timeout=60).read())
for row in leads:
    print(row["domain"], "| emails:", row["emails"], "| VAT:", row.get("vatNumber"), "| tech:", row["technologies"][:6], "| DMARC:", row.get("dmarcPolicy"))
