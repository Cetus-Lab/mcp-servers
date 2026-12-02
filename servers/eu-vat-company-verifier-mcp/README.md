# EU VIES VAT, GLEIF LEI & Company KYB Verifier MCP

Validate European VAT numbers via official EC VIES, lookup GLEIF LEI entities & domain RDAP.

- **Documentation & Playground:** https://apify.com/cetus/eu-vat-company-verifier-mcp
- **Streamable-HTTP MCP Endpoint:** `https://cetus--eu-vat-company-verifier-mcp.apify.actor/mcp`

## Quick Configuration (`mcp.json`)

```json
{
  "mcpServers": {
    "eu-vat-company-verifier-mcp": {
      "url": "https://cetus--eu-vat-company-verifier-mcp.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_APIFY_API_TOKEN>"
      }
    }
  }
}
```
