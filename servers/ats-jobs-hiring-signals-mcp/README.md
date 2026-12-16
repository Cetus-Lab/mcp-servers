# Job Listings & Hiring Signals MCP (Greenhouse, Ashby, Lever) (`io.github.Cetus-Lab/ats-jobs-hiring-signals-mcp`)

<p><a href="https://mcpservers.org/servers/github-com-cetus-lab-mcp-servers-tree-main-servers-ats-jobs-hiring-signals-mcp"><img src="https://mcpservers.org/badge.svg" alt="Listed on mcpservers.org" height="20"></a>&nbsp;<a href="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/ats-jobs-hiring-signals-mcp"><img src="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/ats-jobs-hiring-signals-mcp/badges/score.svg" alt="ATS Job Listings & Hiring Signals MCP connector" height="20"></a></p>

> **Hosted Remote Streamable-HTTP MCP Server & Sub-Second Rust REST API**
> - **Try in Browser ($5/mo Free Credit Included):** [https://apify.com/cetus/ats-jobs-hiring-signals-mcp](https://apify.com/cetus/ats-jobs-hiring-signals-mcp)
> - **Remote MCP Endpoint:** `https://cetus--ats-jobs-hiring-signals-mcp.apify.actor/mcp`
> - **Official MCP Registry ID:** `io.github.Cetus-Lab/ats-jobs-hiring-signals-mcp`

---

## 1-Click Setup for Claude Desktop, Cursor, Windsurf & VS Code Copilot

Get a free [Apify API Token](https://console.apify.com/settings/integrations) (`$5.00` free monthly usage credit included every month — no credit card required) and paste into your `claude_desktop_config.json`, `.cursor/mcp.json`, or `.vscode/mcp.json`:

```json
{
  "mcpServers": {
    "ats-jobs-hiring-signals-mcp": {
      "url": "https://cetus--ats-jobs-hiring-signals-mcp.apify.actor/mcp",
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
  "https://api.apify.com/v2/acts/cetus~ats-jobs-hiring-signals-mcp/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["AI Engineer", "Rust"], "remoteOnly": true, "maxJobs": 30}'
```

### Python (`requests` / stdlib)
```python
import os, requests

resp = requests.post(
    "https://api.apify.com/v2/acts/cetus~ats-jobs-hiring-signals-mcp/run-sync-get-dataset-items",
    params={"token": os.environ["APIFY_TOKEN"]},
    json={
  "keywords": [
    "AI Engineer",
    "Rust"
  ],
  "remoteOnly": true,
  "maxJobs": 30
},
    timeout=60,
)
items = resp.json()
print(f"Fetched {len(items)} records!")
```

---

# Job Listings API: Greenhouse, Lever, Ashby & Workable Jobs (MCP)

**Job Listings API & B2B Hiring Signals Scraper** lets you search **17,000+ live open roles across 114+ built-in global AI, FinTech, DevTools, Cybersecurity, SaaS, and European unicorns** directly by **keyword, location, remote status, salary band, recency, and seniority** — with **zero company URLs required** — OR scan any unlimited list of custom **Greenhouse, Ashby, Lever, SmartRecruiters, Workable, and Recruitee** career boards.

Engineered in native **Rust** by **Cetus Lab** (`128 MB` RAM container, `< 3s` execution across 100+ boards), it costs just **`$1.50 / 1,000` jobs** (`70%` cheaper than competing `$5.00–$7.00 / 1,000` ATS feeds) and gives you up to **3,333 validated job listings every month for free** on Apify's `$5.00` Free plan.

---

## Why Teams Switch to This Multi-ATS Feed

- **Zero-Friction Keyword Search (`keywords`):** Just enter `["AI Engineer", "Rust", "Account Executive"]` and search simultaneously across **OpenAI, Anthropic, Perplexity, ElevenLabs, Harvey, Cognition, Stripe, Ramp, Plaid, Brex, Databricks, Cloudflare, Datadog, Linear, Supabase, Vercel, Zscaler, Okta, Vanta, 1Password, Notion, Figma, Clay, Apollo, Adyen, DeepL, Mistral, Alan, Canonical, DoorDash, Airbnb**, and 80+ more scaleups.
- **6 Major ATS Platforms in One Unified Schema:** Supports **Greenhouse**, **Ashby** (including structured `salaryMin` / `salaryMax` compensation bands), **Lever**, **SmartRecruiters**, **Workable**, and **Recruitee**.
- **B2B Outbound Tech-Stack & Buying-Signal Engine (Zero LLM Cost):** Automatically extracts **`mentionedTechStack`** (75+ Cloud, AI, Data, CRM, ERP & Security tools like `Snowflake`, `Kubernetes`, `HubSpot`, `Rust`, `SOC 2`), exact **`minYearsExperience`** (`0` for true Fresher/New Grad roles), and **`visaSponsorship`** from job descriptions — plus optional `requiredTechStack` & `maxExperienceYears` filters and corporate LinkedIn/email enrichment (`enrichCompanyContacts`).
- **Streamable-HTTP MCP Standby Server:** Query live hiring signals directly inside **Claude Desktop, Cursor, n8n (`mcpClientTool`), and Make**.

---

## Quick-Start Input Examples

### 1. Keyword Search Across 114+ Tech Unicorns (No URLs Needed!)
```json
{
  "keywords": ["AI Engineer", "Rust", "Account Executive"],
  "companySectorFilter": "all",
  "remoteOnly": true,
  "maxJobsPerCompany": 5,
  "maxJobs": 40
}
```

### 2. Target Specific Custom Company ATS Boards + LinkedIn Enrichment
```json
{
  "careerUrls": [
    "https://boards.greenhouse.io/stripe",
    "https://jobs.ashbyhq.com/openai",
    "https://jobs.lever.co/mistral"
  ],
  "departmentFilter": "Engineering",
  "seniorityFilter": "senior_staff",
  "enrichCompanyContacts": true,
  "maxJobs": 100
}
```

---

## Sample Output JSON (Unified Multi-ATS Job + Structured Salary Band)

```json
{
  "atsPlatform": "ashby",
  "companySlug": "openai",
  "companyName": "OpenAI",
  "jobId": "8f4c12a0-91e4-4d3b-a822-71c9204e119b",
  "title": "Research Engineer, Post-Training & Reasoning",
  "department": "Research",
  "seniority": "senior_staff",
  "location": "San Francisco, CA",
  "isRemote": false,
  "employmentType": "FullTime",
  "salaryMin": "245000",
  "salaryMax": "385000",
  "salaryCurrency": "USD",
  "compensationSummary": "$245K – $385K + Equity",
  "publishedAt": "2026-12-02T18:40:00Z",
  "applyUrl": "https://jobs.ashbyhq.com/openai/8f4c12a0-91e4-4d3b-a822-71c9204e119b",
  "companyLinkedinUrl": "https://www.linkedin.com/company/openai",
  "companyEmails": ["press@openai.com"],
  "descriptionSnippet": "We are looking for engineers to scale reinforcement learning and reasoning infrastructure..."
}
```

---

## Transparent Pay-Per-Event (PPE) Pricing & Store Discounts

Zero start fees and automatic Apify Store tiered discounts:

| Event Name | Free Plan | Bronze (`-10%`) | Silver (`-20%`) | Gold / Platinum / Diamond (`-30%`) | When Is It Charged? |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`job-scraped`** *(Primary)* | **`$0.0015`** (`$1.50 / 1k`) | **`$0.00135`** (`$1.35 / 1k`) | **`$0.0012`** (`$1.20 / 1k`) | **`$0.00105`** (`$1.05 / 1k`) | Charged per validated job posting written to the Dataset. |
| **`company-enriched`** *(Optional Upsell)* | **`$0.015`** (`$15.00 / 1k`) | **`$0.0135`** | **`$0.0120`** | **`$0.0105`** | Charged once per unique company **only** when `enrichCompanyContacts: true` finds verified LinkedIn URL or corporate emails. |

---

## AI Agent MCP Standby Server

- **Endpoint:** `https://cetus--ats-jobs-hiring-signals-mcp.apify.actor/mcp`
- **Authorization:** `Bearer <YOUR_APIFY_TOKEN>`
- **Exposed Tools:** `search_ats_jobs`, `inspect_company_hiring_signals`, `list_builtin_tech_boards`

---

## Related B2B Intelligence Tools by Cetus Lab

- **[Website Contact Finder, Tech Stack & Email Verifier](https://apify.com/cetus/website-contact-techstack-email-verifier):** Enrich hiring companies' domains with decision-maker emails, 65+ tech stack/pixel detections, and DNS MX/DMARC checks.
- **[Google News & Global Press Fast Scraper](https://apify.com/cetus/google-news-fast-scraper):** Combine hiring velocity signals with breaking funding and expansion press alerts.

