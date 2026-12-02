# Shopify Store Leads, Apps, Ad Pixels & Products MCP

Find & audit Shopify stores by keyword or URL: emails, Klaviyo/Meta pixels, gaps & product prices.

- **Documentation & Playground:** https://apify.com/cetus/shopify-store-leads-scraper
- **Streamable-HTTP MCP Endpoint:** `https://cetus--shopify-store-leads-scraper.apify.actor/mcp`

## Quick Configuration (`mcp.json`)

```json
{
  "mcpServers": {
    "shopify-store-leads-mcp": {
      "url": "https://cetus--shopify-store-leads-scraper.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_APIFY_API_TOKEN>"
      }
    }
  }
}
```
