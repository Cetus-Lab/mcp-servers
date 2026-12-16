# Google Play Reviews & Developer Leads MCP (`io.github.Cetus-Lab/google-play-reviews-leads-mcp`)

<p><a href="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/google-play-reviews-leads-mcp"><img src="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/google-play-reviews-leads-mcp/badges/score.svg" alt="Google Play Reviews & Developer Leads MCP connector" height="20"></a></p>

> **Hosted Remote Streamable-HTTP MCP Server & Sub-Second Rust REST API**
> - **Try in Browser ($5/mo Free Credit Included):** [https://apify.com/cetus/google-play-reviews-developer-leads-scraper](https://apify.com/cetus/google-play-reviews-developer-leads-scraper)
> - **Remote MCP Endpoint:** `https://cetus--google-play-reviews-developer-leads-scraper.apify.actor/mcp`
> - **Official MCP Registry ID:** `io.github.Cetus-Lab/google-play-reviews-leads-mcp`

---

## 1-Click Setup for Claude Desktop, Cursor, Windsurf & VS Code Copilot

Get a free [Apify API Token](https://console.apify.com/settings/integrations) (`$5.00` free monthly usage credit included every month — no credit card required) and paste into your `claude_desktop_config.json`, `.cursor/mcp.json`, or `.vscode/mcp.json`:

```json
{
  "mcpServers": {
    "google-play-reviews-leads-mcp": {
      "url": "https://cetus--google-play-reviews-developer-leads-scraper.apify.actor/mcp",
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
  "https://api.apify.com/v2/acts/cetus~google-play-reviews-developer-leads-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"queries": ["invoice maker"], "mode": "apps_and_leads", "onlyWithDeveloperEmail": true, "maxAppsPerQuery": 10, "country": "DE"}'
```

### Python (`requests` / stdlib)
```python
import os, requests

resp = requests.post(
    "https://api.apify.com/v2/acts/cetus~google-play-reviews-developer-leads-scraper/run-sync-get-dataset-items",
    params={"token": os.environ["APIFY_TOKEN"]},
    json={
  "queries": [
    "invoice maker"
  ],
  "mode": "apps_and_leads",
  "onlyWithDeveloperEmail": true,
  "maxAppsPerQuery": 10,
  "country": "DE"
},
    timeout=60,
)
items = resp.json()
print(f"Fetched {len(items)} records!")
```

---

# Google Play Reviews & Developer Emails Scraper (MCP)

Extract **Google Play Android app metadata**, **verified developer support emails**, **EU DMA legal trader identities & addresses**, **exact unrounded install counts**, and **paginated user reviews** by search keyword, package ID (`com.Slack`), or Play Store URL — engineered in native **Rust (`128 MB` RAM)** with **zero proxy surcharges** and built-in **Model Context Protocol (MCP)** support.

---

## Why Mobile Growth Teams, Agencies & SaaS Founders Switch Here

1. **Verified Publisher B2B Leads (`developerEmail` + `legalTraderEmail`):**
   - Automatically extracts developer support emails, websites, physical addresses, and EU Digital Markets Act (DMA) verified legal entity names directly from Play Store `ds:5` payloads.
2. **Exact Unrounded Install Counts (`exactInstalls`):**
   - Don't settle for `"10,000,000+"` buckets: get exact integer install counts alongside star ratings, total ratings, and total reviews.
3. **High-Speed Paginated Reviews & Negative Churn Signals (`maxStarRating: 2`):**
   - Queries Google Play's native `batchexecute` (`oCPfdb`) RPC directly without headless browsers. Set `mode: "reviews"` and `maxStarRating: 2` to isolate unhappy 1–2 star competitor users, bug reports, and feature gaps in `< 2 seconds`.
4. **`$1.20 / 1,000` Flat Pay-Per-Event (`$0.84 / 1k` on GOLD+):**
   - Zero start fees, zero proxy fees, and up to **4,166 items/month free** on Apify's `$5.00` Free plan.

---

## Quick Start Examples

### 1. B2B Mobile App Publisher Lead Generation (By Niche Keyword)
```json
{
  "queries": ["invoice maker", "crm", "expense tracker"],
  "mode": "apps_and_leads",
  "onlyWithDeveloperEmail": true,
  "maxAppsPerQuery": 20,
  "country": "DE"
}
```

### 2. Competitor Negative Review & Bug Mining (1–2 Star Reviews)
```json
{
  "appIds": ["com.Slack", "com.notion.id"],
  "mode": "reviews",
  "reviewSort": "newest",
  "maxReviewsPerApp": 50,
  "maxStarRating": 2
}
```

---

## Sample Output JSON (Exact Installs + Verified Developer & EU DMA Emails)

```json
{
  "recordType": "app_lead",
  "appId": "com.Slack",
  "appUrl": "https://play.google.com/store/apps/details?id=com.Slack&hl=en&gl=DE",
  "title": "Slack",
  "summary": "All your team communication in one place",
  "category": "Business",
  "categoryId": "BUSINESS",
  "score": "4.50",
  "ratingsCount": 182490,
  "reviewsCount": 41205,
  "installsText": "10,000,000+",
  "exactInstalls": 23784621,
  "isFree": true,
  "price": "0.00",
  "currency": "EUR",
  "developerName": "Salesforce, Inc.",
  "developerEmail": "feedback@slack.com",
  "legalTraderName": "Slack Technologies Limited",
  "legalTraderEmail": "feedback@slack.com",
  "developerWebsite": "https://slack.com",
  "privacyPolicyUrl": "https://slack.com/privacy-policy",
  "reviewRating": 5,
  "reviewText": "Fast notifications and clean channel threads on Android.",
  "scrapedAtUnix": 1764802410
}
```

---

## Native MCP Server (Claude Desktop, Cursor, VS Code & AI Agents)

- **Streamable-HTTP Endpoint:** `https://cetus--google-play-reviews-developer-leads-scraper.apify.actor/mcp`
- **Header:** `Authorization: Bearer <YOUR_APIFY_TOKEN>`
- **Tools:** `search_google_play_developer_leads`, `scrape_google_play_app_reviews`

