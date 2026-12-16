# Apple App Store Reviews & Podcast Host Leads MCP (`io.github.Cetus-Lab/appstore-reviews-podcast-leads-mcp`)

<p><a href="https://mcpservers.org/servers/github-com-cetus-lab-mcp-servers-tree-main-servers-appstore-reviews-podcast-leads-mcp"><img src="https://mcpservers.org/badge.svg" alt="Listed on mcpservers.org" height="20"></a>&nbsp;<a href="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/appstore-reviews-podcast-leads-mcp"><img src="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/appstore-reviews-podcast-leads-mcp/badges/score.svg" alt="Apple App Store Reviews & Podcast Leads MCP connector" height="20"></a></p>

> **Hosted Remote Streamable-HTTP MCP Server & Sub-Second Rust REST API**
> - **Try in Browser ($5/mo Free Credit Included):** [https://apify.com/cetus/appstore-reviews-podcast-leads-mcp](https://apify.com/cetus/appstore-reviews-podcast-leads-mcp)
> - **Remote MCP Endpoint:** `https://cetus--appstore-reviews-podcast-leads-mcp.apify.actor/mcp`
> - **Official MCP Registry ID:** `io.github.Cetus-Lab/appstore-reviews-podcast-leads-mcp`

---

## 1-Click Setup for Claude Desktop, Cursor, Windsurf & VS Code Copilot

Get a free [Apify API Token](https://console.apify.com/settings/integrations) (`$5.00` free monthly usage credit included every month — no credit card required) and paste into your `claude_desktop_config.json`, `.cursor/mcp.json`, or `.vscode/mcp.json`:

```json
{
  "mcpServers": {
    "appstore-reviews-podcast-leads-mcp": {
      "url": "https://cetus--appstore-reviews-podcast-leads-mcp.apify.actor/mcp",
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
  "https://api.apify.com/v2/acts/cetus~appstore-reviews-podcast-leads-mcp/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"mode": "podcast_leads", "searchTerms": ["B2B SaaS"], "onlyPodcastsWithEmail": true, "maxItems": 15}'
```

### Python (`requests` / stdlib)
```python
import os, requests

resp = requests.post(
    "https://api.apify.com/v2/acts/cetus~appstore-reviews-podcast-leads-mcp/run-sync-get-dataset-items",
    params={"token": os.environ["APIFY_TOKEN"]},
    json={
  "mode": "podcast_leads",
  "searchTerms": [
    "B2B SaaS"
  ],
  "onlyPodcastsWithEmail": true,
  "maxItems": 15
},
    timeout=60,
)
items = resp.json()
print(f"Fetched {len(items)} records!")
```

---

# App Store Reviews (175 Countries) & Podcast Host Emails MCP

High-speed native Rust Apify Actor & **Model Context Protocol (MCP) Server** combining **multi-country Apple App Store customer review intelligence** (`175` countries including US, EU, Japan, and **China Mainland `cn`**) with **B2B Podcast PR & Guest Outreach Lead Generation** (direct `<itunes:email>` extraction from public RSS feeds).

## Why Choose Cetus Lab's Apple Intelligence Engine?

1. **No 10-Review Cap & Full 175-Country Coverage (Incl. China `cn`):** Paginates Apple's public customer review feeds up to **500 reviews per app per country**, accepting numeric App IDs (`6448311069`), full `apps.apple.com` URLs, or iOS Bundle IDs (`com.openai.chat`).
2. **Competitor Pain-Point Mining (`maxRating` Filter):** Set `maxRating: 2` or `3` to extract only negative competitor reviews for product roadmap, churn analysis, and ad copy research.
3. **Verified Podcast Host Emails for PR & Founder Outreach:** Searches Apple Podcasts by keyword (`B2B SaaS`, `AI`, `FinTech`, `Cybersecurity`), parses each show's live RSS feed, and extracts direct **`hostEmail`**, owner name, website, episode count, and latest episode date.
4. **128 MB Native Rust Runtime + MCP Server:** Sub-10ms cold starts, near-zero compute overhead, and ready-to-use Streamable-HTTP MCP tools (`get_appstore_reviews`, `search_ios_apps`, `find_podcast_host_leads`) for Claude, Cursor, n8n, and Make.

## Transparent Pay-Per-Event Pricing

- **`app-or-review-record`**: **`$0.0005`** (`$0.50 / 1,000` App Store customer reviews or app metadata records).
- **`podcast-host-lead`**: **`$0.015`** per verified podcast lead containing a direct **host email** extracted from RSS (`$0.00` lead fee if no email is found).

## Example 1: Competitor App Store Reviews Across US, UK & China

```json
{
  "mode": "app_reviews",
  "appTargets": ["https://apps.apple.com/us/app/chatgpt/id6448311069"],
  "countries": ["us", "gb", "cn"],
  "sortBy": "mostRecent",
  "minRating": 1,
  "maxRating": 3,
  "maxItems": 150
}
```

## Example 2: B2B Podcast Guest Outreach Leads with Direct Host Emails

```json
{
  "mode": "podcast_leads",
  "searchTerms": ["B2B SaaS", "AI Startup Founders"],
  "countries": ["us"],
  "onlyPodcastsWithEmail": true,
  "maxItems": 50
}
```

## Sample Output JSON (Podcast Host Lead + RSS Email)

```json
{
  "recordType": "podcast_lead",
  "country": "us",
  "itemId": "1624198271",
  "name": "The B2B SaaS Founders Playbook",
  "developerOrArtist": "SaaS Growth Media",
  "averageRating": "4.9",
  "ratingCount": 412,
  "primaryGenre": "Business",
  "hostEmail": "booking@saasfoundersplaybook.io",
  "hostOwnerName": "Alex Rivera",
  "rssFeedUrl": "https://feeds.transistor.fm/b2b-saas-founders",
  "websiteUrl": "https://saasfoundersplaybook.io",
  "episodeCount": 148,
  "latestEpisodeTitle": "Scaling Outbound GTM with AI Agents from $1M to $10M ARR",
  "updatedAt": "2026-12-02T14:00:00Z",
  "storeUrl": "https://podcasts.apple.com/us/podcast/id1624198271"
}
```

