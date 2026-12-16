# Chrome, Shopify & WordPress App Leads MCP (`io.github.Cetus-Lab/saas-marketplace-leads-mcp`)

<p><a href="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/saas-marketplace-leads-mcp"><img src="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/saas-marketplace-leads-mcp/badges/score.svg" alt="Chrome, Shopify & WordPress SaaS Leads MCP connector" height="20"></a></p>

> **Hosted Remote Streamable-HTTP MCP Server & Sub-Second Rust REST API**
> - **Try in Browser ($5/mo Free Credit Included):** [https://apify.com/cetus/chrome-shopify-wordpress-app-leads-scraper](https://apify.com/cetus/chrome-shopify-wordpress-app-leads-scraper)
> - **Remote MCP Endpoint:** `https://cetus--chrome-shopify-wordpress-app-leads-scraper.apify.actor/mcp`
> - **Official MCP Registry ID:** `io.github.Cetus-Lab/saas-marketplace-leads-mcp`

---

## 1-Click Setup for Claude Desktop, Cursor, Windsurf & VS Code Copilot

Get a free [Apify API Token](https://console.apify.com/settings/integrations) (`$5.00` free monthly usage credit included every month — no credit card required) and paste into your `claude_desktop_config.json`, `.cursor/mcp.json`, or `.vscode/mcp.json`:

```json
{
  "mcpServers": {
    "saas-marketplace-leads-mcp": {
      "url": "https://cetus--chrome-shopify-wordpress-app-leads-scraper.apify.actor/mcp",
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
  "https://api.apify.com/v2/acts/cetus~chrome-shopify-wordpress-app-leads-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"queries": ["email marketing", "seo"], "marketplaces": ["chrome_web_store", "shopify_app_store", "wordpress_plugins"], "maxTotalItems": 20}'
```

### Python (`requests` / stdlib)
```python
import os, requests

resp = requests.post(
    "https://api.apify.com/v2/acts/cetus~chrome-shopify-wordpress-app-leads-scraper/run-sync-get-dataset-items",
    params={"token": os.environ["APIFY_TOKEN"]},
    json={
  "queries": [
    "email marketing",
    "seo"
  ],
  "marketplaces": [
    "chrome_web_store",
    "shopify_app_store",
    "wordpress_plugins"
  ],
  "maxTotalItems": 20
},
    timeout=60,
)
items = resp.json()
print(f"Fetched {len(items)} records!")
```

---

# Chrome, Shopify & WordPress App Leads & Reviews Scraper (MCP Ready)

**3-in-1 B2B SaaS, Extension & Plugin Marketplace Intelligence** built in pure **Rust (`128 MB` RAM, `< 10 ms` cold start)** with native **Model Context Protocol (MCP) Standby Server** support.

Extract verified **EU Digital Services Act (DSA) publisher emails**, **SaaS founder emails** (via bounded developer homepage enrichment), **active installs / user counts**, **exact fixed-point star ratings**, **review counts**, **versions**, and **developer websites** across the world's three largest software extension & plugin ecosystems in a single run:

1. **Chrome Web Store (`chrome_web_store`)** — Browser extensions, AI sidebars, sales/CRM tools, and developer productivity utilities with EU-DSA trader contact disclosures.
2. **Shopify App Store (`shopify_app_store`)** — E-commerce SaaS apps across marketing, store design, fulfillment, dropshipping, and conversion categories with JSON-LD `SoftwareApplication` ratings and support/developer websites.
3. **WordPress Plugin Directory (`wordpress_plugins`)** — Official WordPress.org Plugin Info API v1.2 (`active_installs`, `downloaded`, `0.00–5.00` star ratings, `num_ratings`, `version`, `last_updated`) combined with automatic external SaaS homepage email discovery.

---

## Transparent All-Inclusive Pay-Per-Event Pricing

- **Event:** `saas-app-lead-scraped` — **`$0.0025` per lead (`$2.50 / 1,000` leads)**
- **Zero proxy fees (`$0.00`)**: operates directly on public marketplace listings and official open JSON endpoints.
- **Included at `$0.00` extra cost**: external developer website founder email enrichment (`enrichDeveloperWebsite: true`) and strict `onlyWithEmail` / `minInstallsOrUsers` pre-billing filters (you only pay for leads that pass your filters and are written to your Dataset).

---

## Input Configuration

```json
{
  "queries": ["email marketing", "seo"],
  "directUrls": [],
  "marketplaces": [
    "chrome_web_store",
    "shopify_app_store",
    "wordpress_plugins"
  ],
  "enrichDeveloperWebsite": true,
  "onlyWithEmail": false,
  "minInstallsOrUsers": 0,
  "maxItemsPerMarketplace": 15,
  "maxTotalItems": 40,
  "concurrency": 8,
  "maxTotalChargeUsd": "0.50"
}
```

### Supported `directUrls` Formats
- `https://chromewebstore.google.com/detail/{slug}/{32-char-extension-id}`
- `https://apps.shopify.com/{app-slug}` or `https://apps.shopify.com/categories/{category-slug}`
- `https://wordpress.org/plugins/{plugin-slug}/`

---

## Sample Output Record

```json
{
  "marketplace": "chrome_web_store",
  "appIdOrSlug": "hgmhmanijnjhaffoampdlllchpolkdnj",
  "listingUrl": "https://chromewebstore.google.com/detail/hunter-email-finder-exten/hgmhmanijnjhaffoampdlllchpolkdnj",
  "appName": "Hunter - Email Finder Extension",
  "developerName": "Hunter Web Services, Inc.",
  "primaryEmail": "contact@hunter.io",
  "emails": ["contact@hunter.io"],
  "developerWebsite": "https://hunter.io/",
  "usersOrActiveInstalls": 600000,
  "ratingScore": "4.7",
  "ratingsCount": 12800,
  "version": "3.1.4",
  "lastUpdated": "November 18, 2026",
  "shortDescription": "Find email addresses from anywhere on the web, with just one click.",
  "scrapedAtUnix": 1764800000
}
```

---

## AI Agent & MCP Standby Server Integration

When started in **Apify Standby Mode** (`/mcp`), this Actor exposes two MCP tools for Claude Desktop, Cursor, Windsurf, n8n, and Make:

- `search_saas_marketplace_leads` — Search across Chrome Web Store, Shopify App Store, and WordPress Plugin Directory with `onlyWithEmail`, `minInstallsOrUsers`, and `enrichDeveloperWebsite` filters.
- `inspect_marketplace_listings` — Deep-inspect specific Chrome extension, Shopify app, or WordPress plugin URLs on demand.

