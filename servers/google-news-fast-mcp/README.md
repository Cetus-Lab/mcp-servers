# Google News & Global Press Fast Intelligence MCP

Search Google News & Bing News RSS across 28+ countries by keyword, topic or timeframe in 1s.

- **Documentation & Playground:** https://apify.com/cetus/google-news-fast-scraper
- **Streamable-HTTP MCP Endpoint:** `https://cetus--google-news-fast-scraper.apify.actor/mcp`

## Quick Configuration (`mcp.json`)

```json
{
  "mcpServers": {
    "google-news-fast-mcp": {
      "url": "https://cetus--google-news-fast-scraper.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_APIFY_API_TOKEN>"
      }
    }
  }
}
```
