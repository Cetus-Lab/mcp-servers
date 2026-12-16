# Workday, Personio & Enterprise Career Jobs MCP (`io.github.Cetus-Lab/workday-personio-jobs-mcp`)

<p><a href="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/workday-personio-jobs-mcp"><img src="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/workday-personio-jobs-mcp/badges/score.svg" alt="Workday & Personio Enterprise Jobs MCP connector" height="20"></a></p>

> **Hosted Remote Streamable-HTTP MCP Server & Sub-Second Rust REST API**
> - **Try in Browser ($5/mo Free Credit Included):** [https://apify.com/cetus/workday-personio-career-jobs-scraper](https://apify.com/cetus/workday-personio-career-jobs-scraper)
> - **Remote MCP Endpoint:** `https://cetus--workday-personio-career-jobs-scraper.apify.actor/mcp`
> - **Official MCP Registry ID:** `io.github.Cetus-Lab/workday-personio-jobs-mcp`

---

## 1-Click Setup for Claude Desktop, Cursor, Windsurf & VS Code Copilot

Get a free [Apify API Token](https://console.apify.com/settings/integrations) (`$5.00` free monthly usage credit included every month — no credit card required) and paste into your `claude_desktop_config.json`, `.cursor/mcp.json`, or `.vscode/mcp.json`:

```json
{
  "mcpServers": {
    "workday-personio-jobs-mcp": {
      "url": "https://cetus--workday-personio-career-jobs-scraper.apify.actor/mcp",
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
  "https://api.apify.com/v2/acts/cetus~workday-personio-career-jobs-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["AI Engineer", "Software Engineer"], "maxJobsPerCompany": 5, "maxJobs": 30}'
```

### Python (`requests` / stdlib)
```python
import os, requests

resp = requests.post(
    "https://api.apify.com/v2/acts/cetus~workday-personio-career-jobs-scraper/run-sync-get-dataset-items",
    params={"token": os.environ["APIFY_TOKEN"]},
    json={
  "keywords": [
    "AI Engineer",
    "Software Engineer"
  ],
  "maxJobsPerCompany": 5,
  "maxJobs": 30
},
    timeout=60,
)
items = resp.json()
print(f"Fetched {len(items)} records!")
```

---

# Workday, Personio & Enterprise Career Jobs Scraper (MCP)

Keyword-first **Fortune 500 & European corporate job listings API** across **16 built-in live-verified Workday CXS & Personio XML career portals** plus **automatic custom URL resolution** for any **Workday (`*.myworkdayjobs.com`)**, **Personio (`*.jobs.personio.de` / `.com`)**, or **BambooHR (`*.bamboohr.com/careers`)** employer.

Compiled as a zero-bloat native **Rust** binary running inside **128 MB RAM** with sub-second startup, zero residential proxy overhead, and native **Model Context Protocol (MCP) Standby Mode** for AI recruiting, B2B buying-intent enrichment, and market intelligence workflows.

---

## Key Capabilities

- **Zero-URL Keyword Runs Out of the Box:** Run immediately with `keywords: ["AI Engineer", "Software Engineer"]` and zero URLs to query 16 pre-verified global enterprise employers concurrently:
  - **AI & Semiconductors:** NVIDIA, Intel
  - **Enterprise SaaS:** Salesforce, Adobe, Workday, Personio
  - **Fintech & Banking:** Mastercard, PayPal, Morgan Stanley, Bank of America
  - **Cloud & Networking:** Cisco, HP
  - **Pharma & Biotech:** AstraZeneca, Pfizer
  - **Aerospace & Industrial:** Boeing
  - **Retail & Consumer:** Target
- **Universal Custom URL Auto-Converter:** Paste any Workday career link (with or without locale segments such as `/en-US/`, e.g. `https://ferrari.wd3.myworkdayjobs.com/en-US/Ferrari_Careers`), Personio portal (`https://{slug}.jobs.personio.de` or `.personio.com`), or BambooHR career page (`https://{slug}.bamboohr.com/careers`) into `careerUrls` (also accepts `urls` and `startUrls`).
- **Server-Side Workday CXS Search + Word-Boundary Precision:** Passes primary search terms directly into Workday's `"searchText"` API for single-request relevance, then enforces strict whole-word boundary matching so `"AI"` never false-matches `"Retail"` and `"Intern"` never false-matches `"Internal"`.
- **Normalized Seniority, Tech-Stack & Experience Intelligence (Zero LLM Cost):** Automatically classifies roles into `entry`, `mid`, `senior_staff`, or `leadership`, extracts **`mentionedTechStack`**, **`minYearsExperience`** (`0` for true New Grad/Fresher openings), and **`visaSponsorship`**, supports `requiredTechStack` & `maxExperienceYears` filters, and aborts remaining concurrent tasks immediately once `maxJobs` is reached.
- **Transparent Pay-Per-Event Pricing:** `$0.0015` per validated job record (`$1.50 / 1,000` jobs) via `enterprise-job-scraped`, charged strictly after extraction with full support for `maxTotalChargeUsd` spend caps.

---

## Quick Start Input Examples

### 1. Keyword-Only Fortune 500 Search (Zero URLs Required)

```json
{
  "keywords": ["AI Engineer", "Machine Learning"],
  "excludeKeywords": ["Intern"],
  "sectorFilter": "all",
  "seniorityFilter": "senior_staff",
  "remoteOnly": false,
  "maxJobsPerCompany": 8,
  "maxJobs": 50
}
```

### 2. Custom Workday, Personio & BambooHR Portals

```json
{
  "keywords": ["Rust", "Backend Engineer", "Embedded"],
  "careerUrls": [
    "https://ferrari.wd3.myworkdayjobs.com/en-US/Ferrari_Careers",
    "https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite",
    "https://personio-gmbh.jobs.personio.de"
  ],
  "locationFilter": "Italy, Munich, Santa Clara",
  "maxJobsPerCompany": 15,
  "maxJobs": 60
}
```

---

## Sample Dataset Record

```json
{
  "company": "NVIDIA",
  "atsProvider": "workday",
  "sector": "ai_semiconductors",
  "requisitionId": "JR1992341",
  "title": "Senior AI Infrastructure Software Engineer",
  "seniority": "senior_staff",
  "department": null,
  "employmentType": null,
  "location": "US, CA, Santa Clara",
  "workplaceType": "onsite",
  "isRemote": false,
  "postedOn": "Posted Today",
  "matchedKeywords": ["AI Engineer", "Software Engineer"],
  "applyUrl": "https://nvidia.wd5.myworkdayjobs.com/en-US/NVIDIAExternalCareerSite/job/US-CA-Santa-Clara/Senior-AI-Infrastructure-Software-Engineer_JR1992341",
  "sourceBoardUrl": "https://nvidia.wd5.myworkdayjobs.com/en-US/NVIDIAExternalCareerSite",
  "scrapedAt": "2026-12-03T22:05:00Z"
}
```

---

## MCP Standby Server Tools (`/mcp`)

Connect Claude Desktop, Cursor, n8n, or Make to the Actor's Standby MCP endpoint to invoke two structured tools:

1. **`search_enterprise_workday_jobs`** — Searches built-in or custom Workday, Personio, and BambooHR portals by keyword, sector, location, remote eligibility, and seniority (`$0.0015` per returned job).
2. **`list_builtin_enterprise_employers`** — Lists all 16 built-in Fortune 500 & European enterprise career portals, sectors, and endpoints (free metadata call, `0` PPE events).

