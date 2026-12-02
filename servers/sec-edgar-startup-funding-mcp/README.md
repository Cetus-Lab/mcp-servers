# SEC EDGAR Form D Startup Funding & Form 4 Insiders MCP

Track US startup Form D VC funding rounds, executive officers & Form 4 insider equity trades.

- **Documentation & Playground:** https://apify.com/cetus/sec-edgar-startup-funding-insiders-mcp
- **Streamable-HTTP MCP Endpoint:** `https://cetus--sec-edgar-startup-funding-insiders-mcp.apify.actor/mcp`

## Quick Configuration (`mcp.json`)

```json
{
  "mcpServers": {
    "sec-edgar-startup-funding-mcp": {
      "url": "https://cetus--sec-edgar-startup-funding-insiders-mcp.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_APIFY_API_TOKEN>"
      }
    }
  }
}
```
