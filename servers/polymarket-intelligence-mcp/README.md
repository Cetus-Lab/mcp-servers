# Polymarket Orderbook, Arbitrage & Market Intelligence MCP

Real-time Polymarket prediction odds, CLOB L2 orderbook depth, spreads & NegRisk arbitrage scanner.

- **Documentation & Playground:** https://apify.com/cetus/polymarket-intelligence-mcp
- **Streamable-HTTP MCP Endpoint:** `https://cetus--polymarket-intelligence-mcp.apify.actor/mcp`

## Quick Configuration (`mcp.json`)

```json
{
  "mcpServers": {
    "polymarket-intelligence-mcp": {
      "url": "https://cetus--polymarket-intelligence-mcp.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_APIFY_API_TOKEN>"
      }
    }
  }
}
```
