# EU VIES VAT, GLEIF LEI & Company KYB Verifier MCP (`io.github.Cetus-Lab/eu-vat-company-verifier-mcp`)

<p><a href="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/eu-vat-company-verifier-mcp"><img src="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/eu-vat-company-verifier-mcp/badges/score.svg" alt="EU VIES VAT & Company Verifier MCP connector" height="20"></a></p>

> **Hosted Remote Streamable-HTTP MCP Server & Sub-Second Rust REST API**
> - **Try in Browser ($5/mo Free Credit Included):** [https://apify.com/cetus/eu-vat-company-verifier-mcp](https://apify.com/cetus/eu-vat-company-verifier-mcp)
> - **Remote MCP Endpoint:** `https://cetus--eu-vat-company-verifier-mcp.apify.actor/mcp`
> - **Official MCP Registry ID:** `io.github.Cetus-Lab/eu-vat-company-verifier-mcp`

---

## 1-Click Setup for Claude Desktop, Cursor, Windsurf & VS Code Copilot

Get a free [Apify API Token](https://console.apify.com/settings/integrations) (`$5.00` free monthly usage credit included every month — no credit card required) and paste into your `claude_desktop_config.json`, `.cursor/mcp.json`, or `.vscode/mcp.json`:

```json
{
  "mcpServers": {
    "eu-vat-company-verifier-mcp": {
      "url": "https://cetus--eu-vat-company-verifier-mcp.apify.actor/mcp",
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
  "https://api.apify.com/v2/acts/cetus~eu-vat-company-verifier-mcp/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"domains": ["brembo.com", "adyen.com"]}'
```

### Python (`requests` / stdlib)
```python
import os, requests

resp = requests.post(
    "https://api.apify.com/v2/acts/cetus~eu-vat-company-verifier-mcp/run-sync-get-dataset-items",
    params={"token": os.environ["APIFY_TOKEN"]},
    json={
  "domains": [
    "brembo.com",
    "adyen.com"
  ]
},
    timeout=60,
)
items = resp.json()
print(f"Fetched {len(items)} records!")
```

---

# EU B2B Company, VIES VAT & LEI Registry Verifier + Enricher (MCP Server)

All-in-One **European Know-Your-Business (KYB), VIES VAT validation, Legal Entity Identifier (GLEIF LEI), National Registry lookup, and Website Contact Enricher** engineered in native **Rust** by **Cetus Lab** (`< 10 MB` RAM in **128 MB** Apify containers, sub-10ms cold start, and native **MCP Server**).

---

## 4 Official Verification & Enrichment Layers in One Pipeline

1. **Official European Commission VIES VAT Validation (`vatNumbers`):**
   - Queries the official EU `VIES` REST service across all **27 EU Member States** + Northern Ireland (`XI`), returning `viesValid`, official registered `legalName`, `registeredAddress`, and validation timestamp.
2. **Global LEI Index (`GLEIF` ISO 17442) & Open National Business Registries (`companyNames`):**
   - Resolves company names to official **`leiCode`**, **`nationalRegisterId`** (Handelsregister, CCIAA/REA, SIREN, Companies House number, KvK), **`entityStatus`** (`ACTIVE`), **`bicCodes`**, and headquarters address.
   - Automatic deep enrichment on **French** (`recherche-entreprises.api.gouv.fr` — SIREN, computed `FR` VAT, NAF code, workforce bracket, directors & latest revenue) and **Norwegian** (`Brønnøysundregistrene` `data.brreg.no`) entities.
3. **Domain-to-VAT Auto-Discovery (`domains`):**
   - Pass bare corporate domains (`brembo.com`, `schaeffler.de`): the engine crawls public `/impressum`, `/mentions-legales`, and `/contact` pages, extracts published **EU VAT IDs**, business **emails**, **phones**, and **LinkedIn** URLs, and **automatically cross-verifies the discovered VAT ID against EC VIES + GLEIF**!
4. **IANA RDAP Domain Intelligence:**
   - Enriches corporate domains with official RDAP registration date, registrar, and status (`active` / `clientTransferProhibited`).

---

## Sample Output JSON (VIES VAT + GLEIF LEI + Domain Contacts)

```json
{
  "queryInput": "brembo.com",
  "queryType": "domain",
  "legalName": "BREMBO S.P.A.",
  "countryCode": "IT",
  "vatNumber": "IT00222620163",
  "viesValid": true,
  "leiCode": "8156009E6B8D6D8F2819",
  "nationalRegisterId": "00222620163",
  "entityStatus": "ACTIVE",
  "registeredAddress": "VIA BREMBO 25, 24035 CURNO (BG), IT",
  "domain": "brembo.com",
  "domainRegisteredAt": "1996-05-14T00:00:00Z",
  "emails": ["ir@brembo.it", "press@brembo.it"],
  "phones": ["+39 035 6051111"],
  "linkedinUrl": "https://www.linkedin.com/company/brembo"
}
```

---

## Native MCP Server for AI KYB, Onboarding & Sales Agents

Connect via Apify Standby (`/mcp`) to give `Claude`, `Cursor`, `n8n`, and `Make` 3 instant verification tools:
- `validate_eu_vat_vies` — Real-time European Commission VIES VAT check.
- `lookup_european_company` — Search GLEIF LEI & open European business registries by legal name and country.
- `enrich_and_verify_domain` — Extract Impressum/contact details + VAT ID from a company domain and cross-validate on VIES + RDAP.

---

## Transparent Pay-Per-Event (PPE) Pricing

- **`company-verified`** (*Primary Event*): charged **only after** each verified company/VAT/domain record is written to your Dataset or returned via MCP.

