# Website Contact Finder, Tech Stack & Email DNS Verifier MCP

Extract company emails, phones & EU VAT, detect 65+ tech/ad pixels, and verify MX, SPF & DMARC.

- **Documentation & Playground:** https://apify.com/cetus/website-contact-techstack-email-verifier
- **Streamable-HTTP MCP Endpoint:** `https://cetus--website-contact-techstack-email-verifier.apify.actor/mcp`

## Quick Configuration (`mcp.json`)

```json
{
  "mcpServers": {
    "website-contact-techstack-mcp": {
      "url": "https://cetus--website-contact-techstack-email-verifier.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_APIFY_API_TOKEN>"
      }
    }
  }
}
```
