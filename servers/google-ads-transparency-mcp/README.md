# Google Ads Transparency & Competitor Ad Spy MCP (`io.github.Cetus-Lab/google-ads-transparency-mcp`)

<p><a href="https://mcpservers.org/servers/github-com-cetus-lab-mcp-servers-tree-main-servers-google-ads-transparency-mcp"><img src="https://mcpservers.org/badge.svg" alt="Listed on mcpservers.org" height="20"></a>&nbsp;<a href="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/google-ads-transparency-mcp"><img src="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/google-ads-transparency-mcp/badges/score.svg" alt="Google Ads Transparency MCP connector" height="20"></a></p>

> **Hosted Remote Streamable-HTTP MCP Server & Sub-Second Rust REST API**
> - **Try in Browser ($5/mo Free Credit Included):** [https://apify.com/cetus/google-ads-transparency-scraper](https://apify.com/cetus/google-ads-transparency-scraper)
> - **Remote MCP Endpoint:** `https://cetus--google-ads-transparency-scraper.apify.actor/mcp`
> - **Official MCP Registry ID:** `io.github.Cetus-Lab/google-ads-transparency-mcp`

---

## 1-Click Setup for Claude Desktop, Cursor, Windsurf & VS Code Copilot

Get a free [Apify API Token](https://console.apify.com/settings/integrations) (`$5.00` free monthly usage credit included every month — no credit card required) and paste into your `claude_desktop_config.json`, `.cursor/mcp.json`, or `.vscode/mcp.json`:

```json
{
  "mcpServers": {
    "google-ads-transparency-mcp": {
      "url": "https://cetus--google-ads-transparency-scraper.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_API_TOKEN"
      }
    }
  }
}
```

---

## Call Directly from Python or `curl` (Synchronous JSON API in `< 2s`)

No SDK installation required — call the synchronous REST endpoint and receive the JSON array directly:

### `curl`
```bash
curl -s -X POST \
  "https://api.apify.com/v2/acts/cetus~google-ads-transparency-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"queries": ["shopify.com", "booking.com"], "region": "IT", "includeCreativeDetails": true, "maxAdsPerQuery": 20}'
```

### Python (`requests` / stdlib)
```python
import os, requests

resp = requests.post(
    "https://api.apify.com/v2/acts/cetus~google-ads-transparency-scraper/run-sync-get-dataset-items",
    params={"token": os.environ["APIFY_TOKEN"]},
    json={
  "queries": [
    "shopify.com",
    "booking.com"
  ],
  "region": "IT",
  "includeCreativeDetails": true,
  "maxAdsPerQuery": 20
},
    timeout=60,
)
items = resp.json()
print(f"Fetched {len(items)} records!")
```

---

# Google Ads Transparency Center Scraper — Competitor Ad Spy & EU DSA Reach API (MCP)

Extract active and historical **Google Ads creatives** (*Search*, *YouTube*, *Display*, *Shopping*, *Play*, *Maps*) from the official **Google Ads Transparency Center** by **competitor domain**, **brand name**, **URL**, or **Advertiser ID (`AR...`)** — engineered in native **Rust (`128 MB` RAM)** with **zero residential proxy costs** and built-in **Model Context Protocol (MCP)** support.

---

## Why Media Buyers & PPC Agencies Switch to This Engine

1. **`$0.00` Proxy Cost & `128 MB` Native Rust Speed (`< 2s`):**
   - Legacy scrapers force you to enable expensive `$8/GB` Residential Proxies and run slow headless browsers. This engine speaks directly to the public Transparency RPC endpoints over pooled HTTP/2 keep-alive streams, extracting **60+ full ad creatives in `< 2 seconds`** inside Apify's minimum `128 MB` RAM tier.
2. **All-Inclusive Flat Pricing (`$1.20 / 1,000` Ads — Zero Extra "Detail" Surcharge):**
   - Competitors charge `$2.00/1k` for basic list rows plus a second fee per ad to fetch variations and EU impression stats. Here, `includeCreativeDetails: true` (A/B creative variations, EU DSA impression ranges, Google Search/YouTube/Shopping surface breakdown, and audience targeting signals) is **100% included** in the single `$0.0012` event (`$0.84/1k` on GOLD+ Store plans).
3. **Zero-Code Drop-In Migration:**
   - Already calling another Google Ads Transparency Actor from **n8n, Make, Python, or Clay**? Keep your exact JSON payload: `domains`, `advertiserIds`, `urls`, `startUrls` (`[{"url": "..."}]`), `adFormat`, `maxAdsPerSearch`, `maxItems`, `includeDetails`, and `country` are all natively recognized. Swap only the Actor ID to `cetus/google-ads-transparency-scraper`.
4. **Evergreen Winner Filter (`minDaysActive`):**
   - Set `minDaysActive: 30` or `90` to instantly filter out failed short-lived tests and isolate **profitable evergreen competitor ads** that have been running continuously for months.

---

## Quick Start Examples

### 1. Spy on Competitor Domains & Brand Names Worldwide
```json
{
  "queries": ["shopify.com", "Stripe"],
  "region": "anywhere",
  "adFormatFilter": "all",
  "includeCreativeDetails": true,
  "maxAdsPerQuery": 30,
  "maxTotalAds": 60
}
```

### 2. Extract EU Digital Services Act (DSA) Impression Counts & Surface Breakdown
```json
{
  "queries": ["booking.com", "zalando.it"],
  "region": "IT",
  "minDaysActive": 30,
  "includeCreativeDetails": true,
  "maxAdsPerQuery": 50,
  "maxTotalAds": 100
}
```

---

## Sample Output JSON (Ad Creative + A/B Variations + EU DSA Reach)

```json
{
  "queryInput": "booking.com",
  "advertiserId": "AR08798952736647184385",
  "advertiserName": "Booking.com B.V.",
  "advertiserCountry": "NL",
  "advertiserVerified": true,
  "creativeId": "CR10492817364920188929",
  "transparencyUrl": "https://adstransparency.google.com/advertiser/AR08798952736647184385/creative/CR10492817364920188929",
  "targetDomain": "booking.com",
  "adFormat": "VIDEO",
  "previewImageUrl": "https://tpc.googlesyndication.com/archive/simgad/14928374612",
  "variationsCount": 3,
  "firstShownIso": "2026-08-14T00:00:00Z",
  "lastShownIso": "2026-12-03T21:15:00Z",
  "daysActive": 111,
  "isEvergreen30d": true,
  "regionFilterApplied": "IT",
  "euTotalImpressionsMin": 1000000,
  "euTotalImpressionsMax": 1250000,
  "regionalStats": [
    {
      "countryCode": "IT",
      "impressionsMin": 250000,
      "impressionsMax": 300000,
      "surfaceBreakdown": [
        { "surface": "YouTube", "impressionsMin": 200000, "impressionsMax": 250000 },
        { "surface": "Google Search", "impressionsMin": 50000, "impressionsMax": 50000 }
      ]
    }
  ],
  "dsaTargetingSignals": ["Geographic location", "Contextual signals"],
  "scrapedAtUnix": 1764801912
}
```

---

## Native MCP Server (Claude Desktop, Cursor, VS Code & AI Agents)

- **Streamable-HTTP Endpoint:** `https://cetus--google-ads-transparency-scraper.apify.actor/mcp`
- **Header:** `Authorization: Bearer <YOUR_APIFY_TOKEN>`
- **Tools:** `search_google_advertisers`, `scrape_google_ads_creatives`, `inspect_ad_creative_details`

