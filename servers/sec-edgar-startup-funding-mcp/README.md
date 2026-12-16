# SEC EDGAR Form D Startup Funding & Form 4 Insiders MCP (`io.github.Cetus-Lab/sec-edgar-startup-funding-mcp`)

<p><a href="https://mcpservers.org/servers/github-com-cetus-lab-mcp-servers-tree-main-servers-sec-edgar-startup-funding-mcp"><img src="https://mcpservers.org/badge.svg" alt="Listed on mcpservers.org" height="20"></a>&nbsp;<a href="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/sec-edgar-startup-funding-mcp"><img src="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/sec-edgar-startup-funding-mcp/badges/score.svg" alt="SEC EDGAR Startup Funding & Insiders MCP connector" height="20"></a></p>

> **Hosted Remote Streamable-HTTP MCP Server & Sub-Second Rust REST API**
> - **Try in Browser ($5/mo Free Credit Included):** [https://apify.com/cetus/sec-edgar-startup-funding-insiders-mcp](https://apify.com/cetus/sec-edgar-startup-funding-insiders-mcp)
> - **Remote MCP Endpoint:** `https://cetus--sec-edgar-startup-funding-insiders-mcp.apify.actor/mcp`
> - **Official MCP Registry ID:** `io.github.Cetus-Lab/sec-edgar-startup-funding-mcp`

---

## 1-Click Setup for Claude Desktop, Cursor, Windsurf & VS Code Copilot

Get a free [Apify API Token](https://console.apify.com/settings/integrations) (`$5.00` free monthly usage credit included every month — no credit card required) and paste into your `claude_desktop_config.json`, `.cursor/mcp.json`, or `.vscode/mcp.json`:

```json
{
  "mcpServers": {
    "sec-edgar-startup-funding-mcp": {
      "url": "https://cetus--sec-edgar-startup-funding-insiders-mcp.apify.actor/mcp",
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
  "https://api.apify.com/v2/acts/cetus~sec-edgar-startup-funding-insiders-mcp/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"mode": "form_d_funding", "searchQuery": "Artificial Intelligence", "minAmountUsd": "1000000", "maxItems": 20}'
```

### Python (`requests` / stdlib)
```python
import os, requests

resp = requests.post(
    "https://api.apify.com/v2/acts/cetus~sec-edgar-startup-funding-insiders-mcp/run-sync-get-dataset-items",
    params={"token": os.environ["APIFY_TOKEN"]},
    json={
  "mode": "form_d_funding",
  "searchQuery": "Artificial Intelligence",
  "minAmountUsd": "1000000",
  "maxItems": 20
},
    timeout=60,
)
items = resp.json()
print(f"Fetched {len(items)} records!")
```

---

# SEC EDGAR Startup Funding (Form D), Insiders & XBRL API (MCP)

Institutional-grade native Rust Apify Actor & **Model Context Protocol (MCP) Server** turning official **U.S. SEC EDGAR** regulatory filings into structured **B2B Startup Funding Leads (`Form D`)**, **Executive Insider Trading Signals (`Form 4`)**, **10-K/10-Q/8-K/13F Full-Text Search**, and **Audited XBRL Company Financials** — with **exact fixed-point `Decimal` USD accounting** (zero floating-point rounding drift).

## 4 High-ROI Workflows in One 128 MB Rust Actor

1. **`form_d_funding` (Newly Funded Private Startups & VC Rounds — Before Crunchbase, Now with Auto Website & Email Discovery!):**
   - Parses raw SEC `Form D` XML filings within hours of submission to extract **company name**, **headquarters city/state**, **direct issuer phone number**, **exact `amountRaisedUsd` & `offeringAmountUsd`**, **investor count**, **industry**, and **named Founders, Executive Officers & Directors** — plus **`excludeAmendments`** (first-time rounds only) and optional **`enrichStartupContacts`** (resolves official **startup website domain**, **LinkedIn company URL**, **published emails incl. Cloudflare `data-cfemail`**, and **Google Workspace / M365 MX provider**, filling the #1 gap in raw SEC filings!).
2. **`form_4_insiders` (Real-Time C-Suite & Director Buying / Selling):**
   - Parses raw `Form 4` ownership XML filings to isolate high-conviction open-market purchases (`Code P`) and sales (`Code S`), computing exact `shares × pricePerShareUsd = transactionValueUsd`.
3. **`filings_search` (EDGAR Full-Text Search Across 10-K, 10-Q, 8-K, S-1, 13F-HR):**
   - Search corporate disclosures for AI capex, M&A events, cybersecurity incidents, risk factors, or institutional holdings.
4. **`company_xbrl_facts` (Audited US-GAAP Financials by Stock Ticker or CIK):**
   - Resolves US stock tickers (`NVDA`, `AAPL`, `MSFT`, `PLTR`) to 10-digit SEC CIKs and pulls latest reported **Revenue**, **Net Income**, **Total Assets**, **Cash & Equivalents**, and **Operating Cash Flow**.

## Transparent Pay-Per-Event Pricing

- **`sec-intel-record`**: **`$0.005`** (`$5.00 / 1,000` validated Form D startup funding rounds, Form 4 insider transactions, EDGAR search hits, or XBRL financial snapshots).

## Example 1: Newly Funded US Tech Startups Raising $1M+ (Form D Lead Gen)

```json
{
  "mode": "form_d_funding",
  "searchQuery": "Artificial Intelligence",
  "startDate": "2026-01-01",
  "minAmountUsd": "1000000",
  "maxItems": 25
}
```

## Example 2: High-Conviction Open-Market Executive Insider Purchases (Form 4)

```json
{
  "mode": "form_4_insiders",
  "insiderTransactionFilter": "open_market_buy_only",
  "minAmountUsd": "100000",
  "startDate": "2026-01-01",
  "maxItems": 25
}
```

## Sample Output JSON (Newly Funded Private Startup — SEC Form D)

```json
{
  "recordType": "form_d_funding",
  "formType": "D",
  "filedDate": "2026-12-03",
  "cik": "0002041892",
  "companyName": "TensorForge AI, Inc.",
  "industryGroup": "Other Technology",
  "location": "San Francisco, CA",
  "issuerPhone": "415-890-4412",
  "offeringAmountUsd": "18000000.00",
  "amountRaisedUsd": "18000000.00",
  "investorsCount": 11,
  "dateOfFirstSale": "2026-11-28",
  "executivesAndDirectors": [
    "Elena Vance (Chief Executive Officer, Director)",
    "Marcus Chen (Chief Technology Officer)"
  ],
  "accessionNumber": "0002041892-26-000001",
  "secDocumentUrl": "https://www.sec.gov/Archives/edgar/data/2041892/000204189226000001/primary_doc.xml"
}
```

