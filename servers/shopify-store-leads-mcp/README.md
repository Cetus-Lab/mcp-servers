# Shopify Store Leads, Apps, Ad Pixels & Products MCP (`io.github.Cetus-Lab/shopify-store-leads-mcp`)

<p><a href="https://mcpservers.org/servers/github-com-cetus-lab-mcp-servers-tree-main-servers-shopify-store-leads-mcp"><img src="https://mcpservers.org/badge.svg" alt="Listed on mcpservers.org" height="20"></a>&nbsp;<a href="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/shopify-store-leads-mcp"><img src="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/shopify-store-leads-mcp/badges/score.svg" alt="Shopify Store Leads MCP connector" height="20"></a></p>

> **Hosted Remote Streamable-HTTP MCP Server & Sub-Second Rust REST API**
> - **Try in Browser ($5/mo Free Credit Included):** [https://apify.com/cetus/shopify-store-leads-scraper](https://apify.com/cetus/shopify-store-leads-scraper)
> - **Remote MCP Endpoint:** `https://cetus--shopify-store-leads-scraper.apify.actor/mcp`
> - **Official MCP Registry ID:** `io.github.Cetus-Lab/shopify-store-leads-mcp`

---

## 1-Click Setup for Claude Desktop, Cursor, Windsurf & VS Code Copilot

Get a free [Apify API Token](https://console.apify.com/settings/integrations) (`$5.00` free monthly usage credit included every month — no credit card required) and paste into your `claude_desktop_config.json`, `.cursor/mcp.json`, or `.vscode/mcp.json`:

```json
{
  "mcpServers": {
    "shopify-store-leads-mcp": {
      "url": "https://cetus--shopify-store-leads-scraper.apify.actor/mcp",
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
  "https://api.apify.com/v2/acts/cetus~shopify-store-leads-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["matcha", "skincare"], "onlyWithEmails": true, "maxStores": 20}'
```

### Python (`requests` / stdlib)
```python
import os, requests

resp = requests.post(
    "https://api.apify.com/v2/acts/cetus~shopify-store-leads-scraper/run-sync-get-dataset-items",
    params={"token": os.environ["APIFY_TOKEN"]},
    json={
  "keywords": [
    "matcha",
    "skincare"
  ],
  "onlyWithEmails": true,
  "maxStores": 20
},
    timeout=60,
)
items = resp.json()
print(f"Fetched {len(items)} records!")
```

---

# Shopify Store Leads Scraper — Emails, Apps, Ad Pixels & Products API (MCP)

Discover, verify, and enrich **live Shopify e-commerce store leads** by **product keyword**, **industry vertical**, **country**, or **explicit store URLs** — powered by a compiled **Rust (`128 MB` RAM)** engine with native **Model Context Protocol (MCP)** support.

Built as a pay-as-you-go alternative to expensive monthly e-commerce subscriptions (*Store Leads*, *BuiltWith*, *Charm.io*), this Actor combines **keyword store discovery**, **official Shopify `/meta.json` & `/products.json` catalog analytics**, **45+ Shopify app/pixel/BNPL detections**, **agency pitch gap scoring**, and **DNS/MX/SPF/DMARC verified merchant emails** in a single run at **`$3.50 / 1,000` verified stores** (`$0.00` start fee, up to `-30%` automatic Store tier discounts).

---

## What You Get Per Verified Shopify Merchant

1. **Merchant Identity & Geography (`/meta.json`):**
   - `storeName`, `domain`, `myshopifyDomain` (e.g. `beardbrand.myshopify.com`), `shopifyStoreId`, `isShopifyPlus`, `shopifyThemeName` (`Dawn`, `Prestige`, `Impulse`, `Split`, `Palo Alto`, etc.)
   - Headquarters `city`, `province`, `countryCode`, `currency`, `shipsInternational`, `shipsToCountriesCount`, and `storeDescription`.
2. **Exact Fixed-Point Product & Pricing Analytics (`/products.json` & `/collections.json`):**
   - Exact decimal `minPrice`, `maxPrice`, `avgPrice`, `medianPrice`, `priceTier` (`budget`, `mid_market`, `premium`, `luxury`), `hasSaleItems`, `productsAnalyzedCount`, `inStockProductsCount`, `topVendors`, `topProductTypes`, and structured `sampleProducts` (`title`, `price`, `compareAtPrice`, `sku`, `inStock`, `productUrl`, `imageUrl`).
3. **45+ Installed Shopify Apps, Ad Pixels & BNPL Stack:**
   - **Email & SMS:** `Klaviyo`, `Omnisend`, `Attentive`, `Postscript`, `Mailchimp`, `Privy`, `Drip`
   - **Reviews & UGC:** `Judge.me`, `Yotpo`, `Okendo`, `Loox`, `Stamped.io`, `Junip`, `Trustpilot`, `Reviews.io`
   - **Subscriptions & Upsell:** `Recharge Subscriptions`, `Skio Subscriptions`, `Stay AI`, `Bold Commerce`, `Rebuy Engine`, `AfterSell / Zipify`
   - **Helpdesk & Loyalty:** `Gorgias`, `Zendesk`, `Intercom`, `Tidio`, `Re:amaze`, `Crisp Chat`, `Smile.io Loyalty`, `LoyaltyLion`
   - **Ad Pixels & Attribution:** `Meta Pixel`, `TikTok Pixel`, `Google Tag Manager`, `Google Analytics 4`, `Google Ads Conversion`, `Pinterest Tag`, `Snapchat Pixel`, `Microsoft Clarity`, `Hotjar`, `Triple Whale`, `Elevar`
   - **Payments & BNPL:** `Shop Pay`, `Klarna`, `Afterpay / Clearpay`, `Affirm`, `PayPal Express`, `Sezzle`
4. **Actionable Agency Pitch Gaps (`agencyPitchOpportunities`):**
   - Automatically flags missing growth infrastructure (`Missing Email/SMS Retention App`, `Missing Meta Pixel`, `Missing TikTok Pixel`, `Missing Reviews/UGC Widget`, `Missing E-Commerce Helpdesk/Chat`, `Missing Subscription Engine`) — and lets you filter **exclusively** for stores missing your agency's core service via `mustMissGrowthTool`!
5. **Verified Merchant Contacts & Email Deliverability (`Cloudflare DoH`):**
   - Crawls storefront + standard Shopify legal & contact endpoints (`/policies/contact-information`, `/policies/legal-notice`, `/pages/contact`) to extract `primaryEmail`, `emails`, `phones`, European `vatNumber`, and `instagramUrl` / `tiktokUrl` / `facebookUrl` / `linkedinUrl` / `youtubeUrl` / `pinterestUrl`.
   - Verifies `mxValid`, `mxProvider` (`Google Workspace`, `Microsoft 365`, `Zoho Mail`, `Proton Mail`, `Cloudflare Email Routing`), `hasSpf`, and `hasDmarc`.

---

## Quick Start Examples

### 1. Find Niche Shopify Stores by Keyword (No URLs Needed)
```json
{
  "keywords": ["matcha", "specialty coffee"],
  "onlyWithEmails": true,
  "mustMissGrowthTool": "any",
  "maxStores": 50
}
```

### 2. Find Klaviyo / Retention Agency Prospects (Stores Missing Email/SMS App)
```json
{
  "keywords": ["skincare", "supplements", "jewelry"],
  "countryFilter": "US",
  "onlyWithEmails": true,
  "mustMissGrowthTool": "email_sms",
  "maxStores": 100
}
```

### 3. Bulk Enrich & Audit Explicit Store Domains
```json
{
  "keywords": [],
  "storeUrls": [
    "beardbrand.com",
    "velasca.com",
    "primallypure.com",
    "innersparkle.de"
  ],
  "includeSampleProducts": true,
  "maxSampleProductsPerStore": 5
}
```

---

## Sample Output JSON (Merchant Contacts + Apps + Agency Pitch Gaps)

```json
{
  "domain": "beardbrand.com",
  "storeUrl": "https://www.beardbrand.com",
  "storeName": "Beardbrand",
  "myshopifyDomain": "beardbrand.myshopify.com",
  "isShopifyPlus": true,
  "shopifyThemeName": "Custom / Headless",
  "city": "Austin",
  "province": "TX",
  "countryCode": "US",
  "currency": "USD",
  "shipsInternational": true,
  "productsAnalyzedCount": 48,
  "inStockProductsCount": 45,
  "minPrice": "9.00",
  "maxPrice": "185.00",
  "avgPrice": "34.50",
  "priceTier": "mid_market",
  "primaryEmail": "support@beardbrand.com",
  "emails": ["support@beardbrand.com"],
  "instagramUrl": "https://www.instagram.com/beardbrand",
  "youtubeUrl": "https://www.youtube.com/beardbrand",
  "mxValid": true,
  "mxProvider": "Google Workspace",
  "hasSpf": true,
  "hasDmarc": true,
  "installedApps": ["Klaviyo", "Recharge Subscriptions", "Gorgias", "Okendo"],
  "adPixelsAndAnalytics": ["Meta Pixel", "Google Tag Manager", "Google Analytics 4"],
  "paymentAndBnpl": ["Shop Pay", "PayPal Express"],
  "agencyPitchOpportunities": ["Missing TikTok Pixel"],
  "leadScore": 92,
  "scrapedAtUnix": 1764802100
}
```

---

## Native MCP Server (Claude Desktop, Cursor, VS Code & AI Agents)

Connect directly over Streamable-HTTP Standby Mode:
- **Endpoint:** `https://cetus--shopify-store-leads-scraper.apify.actor/mcp`
- **Header:** `Authorization: Bearer <YOUR_APIFY_TOKEN>`
- **Tools:** `discover_shopify_store_leads`, `analyze_shopify_stores`

