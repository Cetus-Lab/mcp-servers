# Global Trade Show & Expo Venue Calendar MCP (`io.github.Cetus-Lab/trade-show-venue-calendar-mcp`)

<p><a href="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/trade-show-venue-calendar-mcp"><img src="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/trade-show-venue-calendar-mcp/badges/score.svg" alt="Global Trade Show Venue Calendar MCP connector" height="20"></a></p>

> **Hosted Remote Streamable-HTTP MCP Server & Sub-Second Rust REST API**
> - **Try in Browser ($5/mo Free Credit Included):** [https://apify.com/cetus/trade-show-venue-calendar-mcp](https://apify.com/cetus/trade-show-venue-calendar-mcp)
> - **Remote MCP Endpoint:** `https://cetus--trade-show-venue-calendar-mcp.apify.actor/mcp`
> - **Official MCP Registry ID:** `io.github.Cetus-Lab/trade-show-venue-calendar-mcp`

---

## 1-Click Setup for Claude Desktop, Cursor, Windsurf & VS Code Copilot

Get a free [Apify API Token](https://console.apify.com/settings/integrations) (`$5.00` free monthly usage credit included every month — no credit card required) and paste into your `claude_desktop_config.json`, `.cursor/mcp.json`, or `.vscode/mcp.json`:

```json
{
  "mcpServers": {
    "trade-show-venue-calendar-mcp": {
      "url": "https://cetus--trade-show-venue-calendar-mcp.apify.actor/mcp",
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
  "https://api.apify.com/v2/acts/cetus~trade-show-venue-calendar-mcp/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"venues": ["fiera_milano_rho", "messe_frankfurt"], "enrichEventIntelligence": true, "maxEvents": 25}'
```

### Python (`requests` / stdlib)
```python
import os, requests

resp = requests.post(
    "https://api.apify.com/v2/acts/cetus~trade-show-venue-calendar-mcp/run-sync-get-dataset-items",
    params={"token": os.environ["APIFY_TOKEN"]},
    json={
  "venues": [
    "fiera_milano_rho",
    "messe_frankfurt"
  ],
  "enrichEventIntelligence": true,
  "maxEvents": 25
},
    timeout=60,
)
items = resp.json()
print(f"Fetched {len(items)} records!")
```

---

# Global Trade Show & Exhibition Venue Calendar Scraper (MCP)

High-speed native **Rust** Apify Actor & **Model Context Protocol (MCP) Server** delivering structured **2026–2030 trade show, exhibition, and convention center calendars** by **specific exhibition venue (*Polo Fieristico*)**, **city**, or **country** — enriched with **hotel-demand attendance figures** and **direct event organizer / planner emails & phones**.

Built by **Cetus Lab** to run inside `128 MB` Apify containers (`< 5 MB` peak RAM, sub-second startup) for **Hotel Revenue Managers**, **Short-Term Rental Dynamic Pricing**, **Stand Builders**, **Event Logistics**, **B2B Sales Teams**, and **AI Agents (`Claude`, `Cursor`, `n8n`, `Make`)**.

---

## Multi-Source Coverage (Zero CAPTCHA, Sub-Second Rust Engine)

1. **32+ Flagship World Exhibition Venues (*Poli Fieristici* Presets):**
   - **Italy:** *Fiera Milano Rho*, *BolognaFiere*, *Rimini Fiera*, *Veronafiere*, *Fiera di Vicenza*, *PadovaFiere*, *Pordenone Fiere*, *Lario Fiere Erba* + official **Italian ISO-25639 Certified International Fairs Registry** (`calendariofiereinternazionali.it` JSON feed).
   - **Germany:** *Messe Frankfurt*, *Messe Düsseldorf*, *Koelnmesse (Cologne)*, *Messe München*, *NürnbergMesse*, *Hannover Exhibition Grounds*, *Messe Stuttgart*, *Messe Berlin*, *Hamburg Messe*, *Messe Essen*.
   - **Europe & UK:** *Paris Expo Porte de Versailles*, *Paris Nord Villepinte*, *Eurexpo Lyon*, *IFEMA Madrid*, *Fira de Barcelona Gran Via*, *ExCeL London*, *Olympia London*, *NEC Birmingham*, *RAI Amsterdam*, *Jaarbeurs Utrecht*, *Palexpo Geneva*.
   - **Middle East & Asia-Pacific:** *Dubai World Trade Centre*, *SNIEC Shanghai*, *NECC Shanghai*, *Canton Fair Complex Guangzhou*, *Tokyo Big Sight*, *Marina Bay Sands & Singapore Expo*.
2. **40+ Country-Wide Trade Show Calendars:**
   - Pull upcoming exhibitions across entire countries (`IT`, `DE`, `FR`, `ES`, `GB`, `NL`, `CH`, `AT`, `BE`, `PL`, `US`, `CA`, `MX`, `BR`, `AE`, `CN`, `JP`, `SG`, `IN`, `KR`, `AU`, `TR`, etc.) with keyword and date-window filtering (`startDateFrom` / `startDateTo`).
3. **US Convention & Visitors Bureau (CVB) Hotel-Demand & Planner Feed:**
   - Official convention bureau JSON feeds (**Las Vegas LVCVA**, **Denver**, **Orlando**, **Anaheim**, **Houston**, **New Orleans**) including **confirmed convention attendance (`estimatedAttendance`, e.g. `55,000` for AWS re:Invent)** and **direct event planner / buyer email & phone**.
4. **1-Click Bridge to Exhibitor Lists:**
   - Automatically tags matching flagship shows with `exhibitorScraperPreset` so you can immediately extract booth-by-booth company emails and VAT IDs with **[Trade Fair & Expo Exhibitors Scraper](https://apify.com/cetus/trade-fair-exhibitors-scraper)**.

---

## Transparent Pay-Per-Event Pricing & Store Discounts

Zero `Actor Start` fee and zero separate compute surcharge:

| Event Name | `FREE` | `BRONZE` (`-10%`) | `SILVER` (`-20%`) | `GOLD+` (`-30%`) | Description |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`venue-event-scraped`** *(Primary)* | **`$0.0025`**<br>(`$2.50/1k`) | **`$0.00225`** | **`$0.0020`** | **`$0.00175`** | Per validated trade show / convention calendar record written to Dataset. |
| **`event-intel-enriched`** *(Optional)* | **`$0.012`**<br>(`$12.00/1k`) | **`$0.0108`** | **`$0.0096`** | **`$0.0084`** | Charged **only** when `enrichEventIntelligence: true` extracts verified attendance counts or direct organizer/planner email, phone, or official show website (`$0` if none found). |

---

## Quick-Start Input Examples

### Example 1: Upcoming Exhibitions at Fiera Milano Rho, BolognaFiere & Messe Frankfurt

```json
{
  "venues": [
    "fiera_milano_rho",
    "bolognafiere",
    "messe_frankfurt"
  ],
  "startDateFrom": "2026-11-01",
  "enrichEventIntelligence": true,
  "maxEvents": 40
}
```

### Example 2: Las Vegas Convention Hotel-Demand Surge Calendar (With Attendance & Planner Emails)

```json
{
  "usConventionCities": [
    "las_vegas",
    "denver"
  ],
  "minAttendance": 2000,
  "enrichEventIntelligence": true,
  "maxEvents": 50
}
```

---

## Sample Output JSON (Venue Event + Attendance + Organizer Lead)

```json
{
  "source": "preset_venue",
  "eventName": "HOMI / Milano Home — International Living & Decor Exhibition",
  "startDate": "2027-01-21",
  "endDate": "2027-01-24",
  "durationDays": 4,
  "cycle": "Annual",
  "venueName": "Fiera Milano Rho",
  "venueAddress": "Strada Statale Sempione, 28, 20017 Rho MI",
  "city": "Milano",
  "country": "IT",
  "industries": ["Home & Lifestyle", "Design", "Retail"],
  "estimatedAttendance": 32000,
  "officialWebsite": "https://www.milanohome.fieramilano.it",
  "organizerName": "Fiera Milano S.p.A.",
  "organizerEmail": "milanohome@fieramilano.it",
  "organizerPhone": "+39 02 49971",
  "intelEnriched": true,
  "exhibitorScraperPreset": "fiera_milano",
  "exhibitorScraperUrl": "https://apify.com/cetus/trade-fair-exhibitors-scraper"
}
```

---

## Related B2B Tools by Cetus Lab

- **[Trade Fair & Expo Exhibitors Scraper (US, Germany & Italy)](https://apify.com/cetus/trade-fair-exhibitors-scraper):** Found an upcoming show in this calendar? Extract every exhibiting company's booth, website, verified email, LinkedIn, and EU/IT VAT ID.
- **[EU VIES VAT Validator, Company Registry & LEI Verifier (KYB)](https://apify.com/cetus/eu-vat-company-verifier-mcp):** Bulk-verify European organizers and exhibitors via EC VIES and GLEIF LEI.

