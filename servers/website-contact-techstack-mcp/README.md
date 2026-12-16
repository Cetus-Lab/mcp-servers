# Website Contact Finder, Tech Stack & Email DNS Verifier MCP (`io.github.Cetus-Lab/website-contact-techstack-mcp`)

<p><a href="https://mcpservers.org/servers/github-com-cetus-lab-mcp-servers-tree-main-servers-website-contact-techstack-mcp"><img src="https://mcpservers.org/badge.svg" alt="Listed on mcpservers.org" height="20"></a>&nbsp;<a href="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/website-contact-techstack-mcp"><img src="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/website-contact-techstack-mcp/badges/score.svg" alt="Website Contact, Tech Stack & Email Verifier MCP connector" height="20"></a></p>

> **Hosted Remote Streamable-HTTP MCP Server & Sub-Second Rust REST API**
> - **Try in Browser ($5/mo Free Credit Included):** [https://apify.com/cetus/website-contact-techstack-email-verifier](https://apify.com/cetus/website-contact-techstack-email-verifier)
> - **Remote MCP Endpoint:** `https://cetus--website-contact-techstack-email-verifier.apify.actor/mcp`
> - **Official MCP Registry ID:** `io.github.Cetus-Lab/website-contact-techstack-mcp`

---

## 1-Click Setup for Claude Desktop, Cursor, Windsurf & VS Code Copilot

Get a free [Apify API Token](https://console.apify.com/settings/integrations) (`$5.00` free monthly usage credit included every month — no credit card required) and paste into your `claude_desktop_config.json`, `.cursor/mcp.json`, or `.vscode/mcp.json`:

```json
{
  "mcpServers": {
    "website-contact-techstack-mcp": {
      "url": "https://cetus--website-contact-techstack-email-verifier.apify.actor/mcp",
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
  "https://api.apify.com/v2/acts/cetus~website-contact-techstack-email-verifier/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"websites": ["https://stripe.com", "https://www.velasca.com"], "detectTechStack": true, "verifyEmailsAndDns": true}'
```

### Python (`requests` / stdlib)
```python
import os, requests

resp = requests.post(
    "https://api.apify.com/v2/acts/cetus~website-contact-techstack-email-verifier/run-sync-get-dataset-items",
    params={"token": os.environ["APIFY_TOKEN"]},
    json={
  "websites": [
    "https://stripe.com",
    "https://www.velasca.com"
  ],
  "detectTechStack": true,
  "verifyEmailsAndDns": true
},
    timeout=60,
)
items = resp.json()
print(f"Fetched {len(items)} records!")
```

---

# Website Contact Finder, Tech Stack & Email Verifier (MCP)

**Website Contact Finder, Tech Stack & Email Verifier** is an all-in-one, Rust-native **3-in-1 B2B Domain & Lead Enrichment Engine** built for **Google Maps Scraper webhooks, Clay tables, n8n/Make workflows, marketing agencies, and AI sales agents**:

1. **Website Contact, Cloudflare De-Obfuscation & Legal/Impressum Extractor:** Crawls homepage + `/contact`, `/about`, `/impressum`, and `/legal` pages to extract **Cloudflare-obfuscated emails (`data-cfemail` / `/cdn-cgi/l/email-protection` decoded natively without a browser!), `[at]` obfuscations, `Schema.org JSON-LD` street addresses & phone numbers, decision-maker `personalEmails` vs `roleEmails` (`bestOutreachEmail`), 7 social networks (`LinkedIn`, `X/Twitter`, `Instagram`, `Facebook`, `YouTube`, `TikTok`, `GitHub`), and EU/Italian VAT IDs (`USt-IdNr`, `Partita IVA`, `TVA`)**.
2. **65+ Technology Stack & Ad-Pixel Detector (BuiltWith Alternative):** Identifies **Shopify, WooCommerce, Magento, BigCommerce, Stripe, Klarna, HubSpot, Salesforce, Klaviyo, Mailchimp, ActiveCampaign, Meta Pixel, TikTok Pixel, LinkedIn Insight Tag, Google Tag Manager, GA4, Intercom, Zendesk, Crisp, Drift, WordPress, Webflow, Next.js, Cloudflare**, and instant agency sales triggers (`isEcommerce`, `hasMetaPixel`, `hasGoogleAdsOrGtm`, `hasLiveChat`).
3. **Bulk Email & Domain DNS/MX/SPF/DMARC Verifier:** Verifies discovered emails — or standalone bulk `emails` lists / upstream Datasets — via multiplexed DNS-over-HTTPS (`MX` records, `Google Workspace` vs `Microsoft 365` provider identification, `SPF`, `DMARC` policy `reject/quarantine/none`, role-based, free webmail, and disposable domain detection).

Engineered in native **Rust** (`128 MB` RAM container, **zero start fee**, **zero proxy surcharges**), you can enrich and verify **up to 1,666 domains or emails every month for free** on Apify's `$5.00` Free plan.

---

## Zero-Code Drop-In Migration (10-Second Switch from Legacy Scrapers)

Already running an existing Contact Scraper, Email Verifier, or Google Maps workflow in **n8n, Make, Zapier, Python, or Apify Integrations**? You do **not** need to rewrite your JSON payloads:

- **Drop-In `startUrls` & `urls` Support:** Accepts `startUrls: [{"url": "https://..."}]`, `urls: ["https://..."]`, `maxRequestsPerStartUrl`, and `maxPagesPerSite` out of the box — swap only the Actor ID to `cetus/website-contact-techstack-email-verifier` and keep your exact integration code.
- **Drop-In `inputDatasetId` & `emailField` Bulk Verification:** Pass `inputDatasetId` (or `datasetId`) to verify or enrich thousands of leads directly from any Apify Dataset in seconds.
- **1-Click Google Maps Scraper Webhook Chaining:** In *Google Maps Scraper* -> **Integrations** -> **Trigger Actor on Run Succeeded**, select `cetus/website-contact-techstack-email-verifier` with **no custom payload needed**! It automatically reads `resource.defaultDatasetId`, skips `google.com/maps` listing links, and enriches every business `website` with contacts, ad pixels, tech stack, and verified MX/DMARC status.

---

## Why Agencies & Growth Teams Switch to This 3-in-1 Engine

- **Replace 3 Separate Tools with 1 Pass:** Instead of paying separately for a Contact Scraper + a Tech Stack Detector + a Bulk Email Verifier, get all 3 in `< 1.5s` inside a single `128 MB` RAM container (`~$0.00005` compute cost per run).
- **Instant Agency Sales Triggers:** Filter leads running paid ads (`hasMetaPixel: true`, `hasGoogleAdsOrGtm: true`), stores missing live chat (`hasLiveChat: false`), or companies missing `DMARC` (`hasDmarc: false` or `dmarcPolicy: "none"`).
- **One Flat Price (`$0.003` / target) — Zero Start Fees:** Competitors charge `$0.033` per run start + `$0.01` per tech-stack row + up to `$0.10` per Free-plan email check. Here, all three engines run together for **`$3.00 / 1,000` (`$2.10 / 1,000` on Gold+)**.

---

## Sample Output JSON (1 Pass = Contacts + VAT + Tech Stack + MX/DMARC)

```json
{
  "recordType": "website",
  "inputTarget": "https://www.velasca.com",
  "domain": "velasca.com",
  "finalUrl": "https://www.velasca.com/",
  "httpStatus": 200,
  "companyTitle": "Velasca — Handcrafted Italian Leather Shoes & Clothing",
  "emails": ["hello@velasca.com", "press@velasca.com"],
  "verifiedEmails": [
    {
      "email": "hello@velasca.com",
      "deliverabilityStatus": "deliverable_mx_verified",
      "isRoleBased": true,
      "isFreeWebmail": false,
      "isDisposable": false
    }
  ],
  "phones": ["+39 02 9475 5606"],
  "vatNumber": "IT08105490969",
  "linkedinUrl": "https://www.linkedin.com/company/velasca",
  "instagramUrl": "https://www.instagram.com/velasca",
  "technologies": [
    "Shopify",
    "Klaviyo",
    "Google Tag Manager",
    "Google Analytics 4",
    "Meta Pixel",
    "TikTok Pixel",
    "Gorgias",
    "Klarna"
  ],
  "techCategories": ["Ecommerce", "Marketing & CRM", "Analytics & Ad Pixels", "Customer Support & Chat", "Payments"],
  "isEcommerce": true,
  "hasMetaPixel": true,
  "hasGoogleAdsOrGtm": true,
  "hasLiveChat": true,
  "emailProvider": "Google Workspace",
  "deliverabilityStatus": "deliverable_mx_verified",
  "hasMx": true,
  "mxRecords": ["aspmx.l.google.com"],
  "hasSpf": true,
  "hasDmarc": true,
  "dmarcPolicy": "quarantine",
  "pagesScanned": 4,
  "scrapedAtUnix": 1764801200
}
```

---

## Input Parameters

| Field | Type | Default / Prefill | Description |
| :--- | :---: | :---: | :--- |
| `websites` *(or `startUrls` / `urls`)* | `array` | `["https://stripe.com", ...]` | Company URLs or bare domains to crawl and analyze. |
| `emails` *(or `email`)* | `array` | `[]` | Optional standalone email list for instant bulk DNS/MX/SPF/DMARC & disposable verification. |
| `inputDatasetId` *(or `datasetId`)* | `string` | — | Optional upstream Apify Dataset ID (also supports automatic `resource.defaultDatasetId` webhooks). |
| `crawlContactAndLegalPages` | `boolean` | `true` | Automatically scans `/contact`, `/about`, `/impressum`, and `/legal` links on the same domain. |
| `detectTechStack` | `boolean` | `true` | Detects 65+ CMS, Ecommerce, Payment, CRM, Live Chat, and Ad Pixel technologies. |
| `verifyEmailsAndDns` | `boolean` | `true` | Performs MX, SPF, DMARC, email provider, and disposable domain verification. |
| `maxPagesPerDomain` | `integer` | `4` | Maximum pages scanned per domain (`1` – `8`). |
| `concurrency` | `integer` | `10` | Concurrent domains/emails analyzed in parallel (`1` – `24`). |

---

## Transparent Pay-Per-Event (PPE) Pricing & Store Discounts

Zero start fees, zero proxy surcharges, and automatic Apify Store tiered discounts:

| Event Name | Free Plan | Bronze (`-10%`) | Silver (`-20%`) | Gold / Platinum / Diamond (`-30%`) | When Is It Charged? |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`target-analyzed`** *(Primary)* | **`$0.003`** (`$3.00 / 1k`) | **`$0.0027`** (`$2.70 / 1k`) | **`$0.0024`** (`$2.40 / 1k`) | **`$0.0021`** (`$2.10 / 1k`) | Charged once per analyzed website domain or standalone verified email written to the Dataset. |

---

## AI Agent MCP Standby Server

Connect Claude Desktop, Cursor, n8n, or custom MCP clients to the live Streamable-HTTP Standby endpoint:
- **Endpoint:** `https://cetus--website-contact-techstack-email-verifier.apify.actor/mcp`
- **Authorization:** `Bearer <YOUR_APIFY_TOKEN>`
- **Tools:** `analyze_websites_contacts_and_techstack`, `verify_emails_and_domain_dns`

---

## Related B2B Intelligence Tools by Cetus Lab

- **[EU VIES VAT Validator, Company Registry & LEI Verifier](https://apify.com/cetus/eu-vat-company-verifier-mcp):** Validate `vatNumber` IDs extracted from company websites against official European Commission VIES and GLEIF LEI registries.
- **[Shopify Store Leads, Tech Stack & Contacts Scraper](https://apify.com/cetus/shopify-store-leads-scraper):** Discover e-commerce stores by niche keyword and extract product catalogs, installed Shopify apps, and verified merchant contacts.
- **[Google Ads Transparency Center Scraper](https://apify.com/cetus/google-ads-transparency-scraper):** Inspect active Search, Display & YouTube ads and EU DSA impression volumes for any domain discovered here.

