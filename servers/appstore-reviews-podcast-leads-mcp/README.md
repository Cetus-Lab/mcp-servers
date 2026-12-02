# Apple App Store Reviews & Podcast Host Leads MCP

Extract iOS App Store user reviews, podcast directories, RSS feeds & verified host contact emails.

- **Documentation & Playground:** https://apify.com/cetus/appstore-reviews-podcast-leads-mcp
- **Streamable-HTTP MCP Endpoint:** `https://cetus--appstore-reviews-podcast-leads-mcp.apify.actor/mcp`

## Quick Configuration (`mcp.json`)

```json
{
  "mcpServers": {
    "appstore-reviews-podcast-leads-mcp": {
      "url": "https://cetus--appstore-reviews-podcast-leads-mcp.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_APIFY_API_TOKEN>"
      }
    }
  }
}
```
