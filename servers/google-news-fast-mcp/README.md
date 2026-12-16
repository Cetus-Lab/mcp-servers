# Google News & Global Press Fast Intelligence MCP (`io.github.Cetus-Lab/google-news-fast-mcp`)

<p><a href="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/google-news-fast-mcp"><img src="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/google-news-fast-mcp/badges/score.svg" alt="Google News & Global Press MCP connector" height="20"></a></p>

> **Hosted Remote Streamable-HTTP MCP Server & Sub-Second Rust REST API**
> - **Try in Browser ($5/mo Free Credit Included):** [https://apify.com/cetus/google-news-fast-scraper](https://apify.com/cetus/google-news-fast-scraper)
> - **Remote MCP Endpoint:** `https://cetus--google-news-fast-scraper.apify.actor/mcp`
> - **Official MCP Registry ID:** `io.github.Cetus-Lab/google-news-fast-mcp`

---

## 1-Click Setup for Claude Desktop, Cursor, Windsurf & VS Code Copilot

Get a free [Apify API Token](https://console.apify.com/settings/integrations) (`$5.00` free monthly usage credit included every month — no credit card required) and paste into your `claude_desktop_config.json`, `.cursor/mcp.json`, or `.vscode/mcp.json`:

```json
{
  "mcpServers": {
    "google-news-fast-mcp": {
      "url": "https://cetus--google-news-fast-scraper.apify.actor/mcp",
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
  "https://api.apify.com/v2/acts/cetus~google-news-fast-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"queries": ["AI startup funding", "NVIDIA"], "country": "US", "language": "en", "timeRange": "7d", "maxArticlesPerQuery": 20}'
```

### Python (`requests` / stdlib)
```python
import os, requests

resp = requests.post(
    "https://api.apify.com/v2/acts/cetus~google-news-fast-scraper/run-sync-get-dataset-items",
    params={"token": os.environ["APIFY_TOKEN"]},
    json={
  "queries": [
    "AI startup funding",
    "NVIDIA"
  ],
  "country": "US",
  "language": "en",
  "timeRange": "7d",
  "maxArticlesPerQuery": 20
},
    timeout=60,
)
items = resp.json()
print(f"Fetched {len(items)} records!")
```

---

# Google News & Global Press Fast Scraper (RSS, Full Text & MCP)

**Google News & Global Press Fast Scraper** extracts structured, deduplicated **news headlines, publisher names and domains, exact ISO-8601 UTC timestamps, summaries, thumbnails, and optional clean article full text** from **Google News RSS** and **Bing News RSS** across **28+ country and language editions** in **under 1 second**.

Built in native **Rust** by **Cetus Lab** to run inside Apify's smallest **128 MB RAM** container (`~3 MB` actual peak memory), it delivers ultra-low latency for **n8n, Make, Zapier, Clay, Slack/Telegram alerts, financial sentiment pipelines, PR monitoring, and AI agents (Claude, Cursor)** via **Model Context Protocol (MCP) Standby**. With Apify's `$5.00` monthly Free credit, you can scrape up to **2,500 news articles every month for free**.

---

## Key Capabilities

- **Bypass the 100-Article RSS Cap Automatically:** Set `maxArticlesPerQuery > 100` (with or without `dateFrom` / `dateTo`) and the engine automatically slices time windows (`after:YYYY-MM-DD before:YYYY-MM-DD`) and deduplicates headlines.
- **Dual-Feed Resilience (`Google News RSS` + `Bing News RSS`):** Combines Google News's deep publisher index (`<source url="...">` real publisher domain + story cluster size) with Bing News RSS's direct unmasked publisher URLs and HD `<News:Image>` thumbnails.
- **9 Official Topic Sections + Boolean Search:** Track `TOP_STORIES`, `WORLD`, `NATION`, `BUSINESS`, `TECHNOLOGY`, `SCIENCE`, `HEALTH`, `SPORTS`, and `ENTERTAINMENT` alongside custom boolean queries (`"Series A" OR "acquisition"`, `site:reuters.com`).
- **28+ Country & Language Editions:** Instant localization (`US`, `GB`, `DE`, `IT`, `FR`, `ES`, `NL`, `CH`, `CA`, `AU`, `IN`, `SG`, `JP`, `KR`, `BR`, `MX`, `AE`, etc.).
- **Optional Clean Full-Text & OpenGraph Enrichment:** Enable `extractFullArticleText` to extract readable `<article>` body paragraphs, `og:image`, and `author` metadata from direct publisher pages.

---

## How to Use (Step-by-Step Tutorial)

1. **Enter Search Queries (`queries`) or Select Topic Sections (`topics`):** Provide one or more keywords, company names, tickers, or boolean expressions.
2. **Choose Edition & Recency (`country`, `language`, `timeRange`):** Pick your target ISO-2 country (`US`, `IT`, `DE`, `GB`, etc.) and recency filter (`1h`, `24h`, `7d`, `30d`, `1y`), or specify exact `dateFrom` and `dateTo` (`YYYY-MM-DD`).
3. **Set Volume (`maxArticlesPerQuery`):** Choose `1`–`500` articles per query (`30` by default for sub-second runs).
4. **Optional Full Text (`extractFullArticleText`):** Leave `false` for instant RSS metadata extraction, or set `true` when feeding full article text into LLMs.
5. **Run or Connect via MCP:** Export clean JSON, CSV, or Excel from the Dataset, schedule hourly monitoring, or call live from Claude/Cursor/n8n via `/mcp`.

---

## Input Parameters

| Field | Type | Default / Prefill | Description |
| :--- | :---: | :---: | :--- |
| `queries` | `array` | `["artificial intelligence startup funding", "NVIDIA data center"]` | Search keywords or boolean expressions. |
| `topics` | `array` | `[]` | Optional Google News sections (`TOP_STORIES`, `WORLD`, `NATION`, `BUSINESS`, `TECHNOLOGY`, `ENTERTAINMENT`, `SPORTS`, `SCIENCE`, `HEALTH`). |
| `country` | `string` | `"US"` | Two-letter ISO country code (`US`, `GB`, `DE`, `IT`, `FR`, `ES`, `NL`, `CA`, `AU`, `IN`, `SG`, `JP`, etc.). |
| `language` | `string` | `"en"` | Two-letter ISO-639-1 language code (`en`, `de`, `it`, `fr`, `es`, `nl`, `pt`, `ja`). |
| `timeRange` | `string` | `"7d"` | Recency window (`any`, `1h`, `24h`, `7d`, `30d`, `1y`). |
| `dateFrom` / `dateTo` | `string` | `""` | Optional custom date range (`YYYY-MM-DD`). |
| `includeBingNewsFeed` | `boolean` | `true` | Adds matching Bing News RSS items with direct publisher URLs and HD thumbnails. |
| `extractFullArticleText` | `boolean` | `false` | Optional upsell: extracts clean article body text, author, and OpenGraph image from direct publisher URLs. |
| `maxArticlesPerQuery` | `integer` | `30` | Maximum deduplicated articles per query or topic (`1` – `500`). |
| `concurrency` | `integer` | `8` | Concurrent HTTP requests for full-text extraction (`1` – `16`). |

---

## Sample Output JSON (Deduplicated Press Item + Unmasked Publisher Domain)

```json
{
  "feedSource": "google_news",
  "queryOrTopic": "artificial intelligence startup funding",
  "title": "AI Infrastructure Startup Raises $120M Series B to Expand Sovereign Cloud - Reuters",
  "cleanHeadline": "AI Infrastructure Startup Raises $120M Series B to Expand Sovereign Cloud",
  "publisherName": "Reuters",
  "publisherDomain": "reuters.com",
  "articleUrl": "https://www.reuters.com/technology/artificial-intelligence/...",
  "publishedAtIso": "2026-12-04T09:15:00Z",
  "publishedAtUnix": 1764839700,
  "summary": "Venture funding into European and US AI infrastructure accelerated this quarter...",
  "relatedArticlesCount": 6,
  "country": "US",
  "language": "en",
  "fulltextEnriched": false,
  "scrapedAtUnix": 1764841020
}
```

---

## Transparent Pay-Per-Event (PPE) Pricing & Store Discounts

Zero start fees and zero separate compute charges (`128 MB` native Rust container):

| Event Name | Free Plan | Bronze (`-10%`) | Silver (`-20%`) | Gold / Platinum / Diamond (`-30%`) | When Is It Charged? |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`news-article-scraped`** *(Primary)* | **`$0.002`** (`$2.00 / 1k`) | **`$0.0018`** (`$1.80 / 1k`) | **`$0.0016`** (`$1.60 / 1k`) | **`$0.0014`** (`$1.40 / 1k`) | Charged per deduplicated news article written to the Dataset. |
| **`article-fulltext-extracted`** *(Optional Upsell)* | **`$0.004`** (`$4.00 / 1k`) | **`$0.0036`** (`$3.60 / 1k`) | **`$0.0032`** (`$3.20 / 1k`) | **`$0.0028`** (`$2.80 / 1k`) | Charged **only** when `extractFullArticleText: true` extracts >= 120 chars of clean body text (`$0.00` otherwise). |

- **Free Plan Allowance (`$5.00` monthly Apify credit):** Up to **2,500 news articles every month for free** (50% cheaper than competing `$4.00 / 1k` scrapers).

---

## AI Agent MCP Standby Server

Connect Claude Desktop, Cursor, n8n, or custom MCP clients to the live Streamable-HTTP Standby endpoint:
- **Endpoint:** `https://cetus--google-news-fast-scraper.apify.actor/mcp`
- **Authorization:** `Bearer <YOUR_APIFY_TOKEN>`
- **Tools:** `search_google_news`, `get_topic_headlines`

---

## Related B2B Intelligence Tools by Cetus Lab

- **[Website Contact Finder, Tech Stack & Email Verifier](https://apify.com/cetus/website-contact-techstack-email-verifier):** Enrich publisher or company domains from news alerts with verified emails, EU/IT VAT IDs, 65+ tech stack detections, and DNS/MX/SPF/DMARC deliverability checks.
- **[SEC EDGAR Form D Startup Funding, 10-K Financials & Form 4 Insiders](https://apify.com/cetus/sec-edgar-startup-funding-insiders-mcp):** Cross-verify funding news headlines against official SEC Form D filings and Form 4 insider trades.

