# EU TED Public Tenders & Horizon Business Grants MCP (`io.github.Cetus-Lab/eu-public-tenders-grants-mcp`)

<p><a href="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/eu-public-tenders-grants-mcp"><img src="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/eu-public-tenders-grants-mcp/badges/score.svg" alt="EU TED Public Tenders & Grants MCP connector" height="20"></a></p>

> **Hosted Remote Streamable-HTTP MCP Server & Sub-Second Rust REST API**
> - **Try in Browser ($5/mo Free Credit Included):** [https://apify.com/cetus/eu-public-tenders-grants-mcp](https://apify.com/cetus/eu-public-tenders-grants-mcp)
> - **Remote MCP Endpoint:** `https://cetus--eu-public-tenders-grants-mcp.apify.actor/mcp`
> - **Official MCP Registry ID:** `io.github.Cetus-Lab/eu-public-tenders-grants-mcp`

---

## 1-Click Setup for Claude Desktop, Cursor, Windsurf & VS Code Copilot

Get a free [Apify API Token](https://console.apify.com/settings/integrations) (`$5.00` free monthly usage credit included every month — no credit card required) and paste into your `claude_desktop_config.json`, `.cursor/mcp.json`, or `.vscode/mcp.json`:

```json
{
  "mcpServers": {
    "eu-public-tenders-grants-mcp": {
      "url": "https://cetus--eu-public-tenders-grants-mcp.apify.actor/mcp",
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
  "https://api.apify.com/v2/acts/cetus~eu-public-tenders-grants-mcp/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["cloud", "cybersecurity"], "countries": ["ITA", "DEU"], "maxItems": 20}'
```

### Python (`requests` / stdlib)
```python
import os, requests

resp = requests.post(
    "https://api.apify.com/v2/acts/cetus~eu-public-tenders-grants-mcp/run-sync-get-dataset-items",
    params={"token": os.environ["APIFY_TOKEN"]},
    json={
  "keywords": [
    "cloud",
    "cybersecurity"
  ],
  "countries": [
    "ITA",
    "DEU"
  ],
  "maxItems": 20
},
    timeout=60,
)
items = resp.json()
print(f"Fetched {len(items)} records!")
```

---

# EU Public Tenders, Procurement & Business Grants Scraper (TED Europa + EU Grants + MCP)

Monitor **European public procurement notices (`TED Europa API v3`)**, **European Commission R&D / SME funding calls (`EU Funding & Tenders SEDIA`)**, and **Italian business grants (`Incentivi.gov.it`)** in one ultra-fast **Rust** engine (`< 10 MB` RAM in **128 MB** Apify containers) with native **Model Context Protocol (MCP) Standby** support for `Claude`, `Cursor`, `n8n`, and `Make`.

---

## Official Open Data Sources Covered

1. **TED Europa v3 (`ted_tenders`) — All 27 EU Member States + EEA:**
   - Official Tenders Electronic Daily notices filtered by **CPV code** (`72000000` IT, `45000000` Construction, `33000000` Medical, `48000000` Software), **ISO country** (`ITA`, `DEU`, `FRA`, `ESP`, `NLD`, `POL`, etc.), **lookback days**, and **keywords**.
   - Extracts `noticeId`, `title`, contracting authority (`buyerOrProgram`), `country`, `city`, `estimatedValue`, `currency`, `publicationDate`, `deadlineDate`, `cpvOrTopicCodes`, and direct official `TED` URLs.
2. **European Commission Funding & Tenders Portal (`eu_grants`):**
   - Official EU `SEDIA` search feed covering *Horizon Europe*, *Digital Europe*, *LIFE*, *ERDF*, *EIC Accelerator*, and SME cascade funding calls (open & forthcoming).
3. **Italian MIMIT Business Grants & Tax Credits (`italian_incentives`):**
   - Official `Incentivi.gov.it` national & regional business grants, subsidized loans, and R&D tax incentives for enterprises and consultants.

---

## Sample Output JSON (TED Europa Tender / EU Grant Record)

```json
{
  "source": "ted_tenders",
  "noticeId": "741829-2026",
  "noticeType": "cn-standard",
  "title": "Cloud Infrastructure, Cybersecurity SOC & Managed Kubernetes Services",
  "buyerOrProgram": "Agenzia per l'Italia Digitale (AgID)",
  "country": "ITA",
  "city": "Roma",
  "estimatedValue": "4850000.00",
  "currency": "EUR",
  "publicationDate": "2026-12-03",
  "deadlineDate": "2027-01-22",
  "status": "OPEN",
  "cpvOrTopicCodes": ["72000000", "72260000"],
  "summary": "Framework contract for sovereign cloud hosting, DevSecOps automation, and 24/7 SOC monitoring.",
  "url": "https://ted.europa.eu/en/notice/-/detail/741829-2026"
}
```

---

## Native MCP Server for AI Procurement & Grant Agents

Connect via Apify Standby (`/mcp`) to give `Claude`, `Cursor`, or `n8n` agents real-time access to 3 tools:
- `search_ted_eu_tenders` — Query TED Europa v3 procurement notices by keyword, CPV code, country, and lookback window.
- `search_eu_funding_grants` — Search open & forthcoming European Commission grants and Horizon/Digital Europe calls.
- `search_italian_business_incentives` — Search active Italian enterprise grants and tax incentives.

---

## Transparent Pay-Per-Event (PPE) Pricing

- **`tender-or-grant-record`** (*Primary Event*): charged **only after** each validated tender or grant record is written to your Dataset or delivered via MCP.

