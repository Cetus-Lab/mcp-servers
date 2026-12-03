# Cetus Lab — Remote Streamable-HTTP MCP Servers

High-efficiency, sub-second B2B intelligence, job market, e-commerce, press, and corporate KYB **Model Context Protocol (MCP)** servers compatible with **Claude Desktop**, **Cursor**, **VS Code (GitHub Copilot)**, **Windsurf**, and **LangChain / n8n**.

## Live Streamable-HTTP Endpoints

| MCP Server | Streamable-HTTP Endpoint | Documentation |
|---|---|---|
| **Shopify Store Leads, Apps, Ad Pixels & Products MCP** | `https://cetus--shopify-store-leads-scraper.apify.actor/mcp` | [Docs](https://apify.com/cetus/shopify-store-leads-scraper) |
| **Job Listings & Hiring Signals MCP (Greenhouse, Ashby, Lever)** | `https://cetus--ats-jobs-hiring-signals-mcp.apify.actor/mcp` | [Docs](https://apify.com/cetus/ats-jobs-hiring-signals-mcp) |
| **Website Contact Finder, Tech Stack & Email DNS Verifier MCP** | `https://cetus--website-contact-techstack-email-verifier.apify.actor/mcp` | [Docs](https://apify.com/cetus/website-contact-techstack-email-verifier) |
| **Google News & Global Press Fast Intelligence MCP** | `https://cetus--google-news-fast-scraper.apify.actor/mcp` | [Docs](https://apify.com/cetus/google-news-fast-scraper) |
| **Global Trade Show & Expo Venue Calendar MCP** | `https://cetus--trade-show-venue-calendar-mcp.apify.actor/mcp` | [Docs](https://apify.com/cetus/trade-show-venue-calendar-mcp) |
| **EU VIES VAT, GLEIF LEI & Company KYB Verifier MCP** | `https://cetus--eu-vat-company-verifier-mcp.apify.actor/mcp` | [Docs](https://apify.com/cetus/eu-vat-company-verifier-mcp) |
| **Apple App Store Reviews & Podcast Host Leads MCP** | `https://cetus--appstore-reviews-podcast-leads-mcp.apify.actor/mcp` | [Docs](https://apify.com/cetus/appstore-reviews-podcast-leads-mcp) |
| **SEC EDGAR Form D Startup Funding & Form 4 Insiders MCP** | `https://cetus--sec-edgar-startup-funding-insiders-mcp.apify.actor/mcp` | [Docs](https://apify.com/cetus/sec-edgar-startup-funding-insiders-mcp) |
| **Polymarket Orderbook, Arbitrage & Market Intelligence MCP** | `https://cetus--polymarket-intelligence-mcp.apify.actor/mcp` | [Docs](https://apify.com/cetus/polymarket-intelligence-mcp) |

| **EU TED Public Tenders & Horizon Business Grants MCP** | `https://cetus--eu-public-tenders-grants-mcp.apify.actor/mcp` | [Docs](https://apify.com/cetus/eu-public-tenders-grants-mcp) |

| **Google Ads Transparency & Competitor Ad Spy MCP** | `https://cetus--google-ads-transparency-scraper.apify.actor/mcp` | [Docs](https://apify.com/cetus/google-ads-transparency-scraper) |

## Authentication

All endpoints accept standard MCP Streamable-HTTP (`POST /mcp`) authenticated with an [Apify API Token](https://console.apify.com/settings/integrations) ($5.00 monthly free usage credit included on the Free tier):

```json
{
  "mcpServers": {
    "cetus-ats-jobs": {
      "url": "https://cetus--ats-jobs-hiring-signals-mcp.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_APIFY_API_TOKEN>"
      }
    }
  }
}
```
