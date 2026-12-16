# GitHub Stargazers, Contributors & Tech Leads MCP (`io.github.Cetus-Lab/github-stargazers-leads-mcp`)

<p><a href="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/github-stargazers-leads-mcp"><img src="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/github-stargazers-leads-mcp/badges/score.svg" alt="GitHub Stargazers & Developer Leads MCP connector" height="20"></a></p>

> **Hosted Remote Streamable-HTTP MCP Server & Sub-Second Rust REST API**
> - **Try in Browser ($5/mo Free Credit Included):** [https://apify.com/cetus/github-stargazers-developer-leads-scraper](https://apify.com/cetus/github-stargazers-developer-leads-scraper)
> - **Remote MCP Endpoint:** `https://cetus--github-stargazers-developer-leads-scraper.apify.actor/mcp`
> - **Official MCP Registry ID:** `io.github.Cetus-Lab/github-stargazers-leads-mcp`

---

## 1-Click Setup for Claude Desktop, Cursor, Windsurf & VS Code Copilot

Get a free [Apify API Token](https://console.apify.com/settings/integrations) (`$5.00` free monthly usage credit included every month — no credit card required) and paste into your `claude_desktop_config.json`, `.cursor/mcp.json`, or `.vscode/mcp.json`:

```json
{
  "mcpServers": {
    "github-stargazers-leads-mcp": {
      "url": "https://cetus--github-stargazers-developer-leads-scraper.apify.actor/mcp",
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
  "https://api.apify.com/v2/acts/cetus~github-stargazers-developer-leads-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"repositories": ["PrefectHQ/fastmcp", "langchain-ai/langgraph"], "sourceMode": "contributors_and_commits", "maxLeads": 20}'
```

### Python (`requests` / stdlib)
```python
import os, requests

resp = requests.post(
    "https://api.apify.com/v2/acts/cetus~github-stargazers-developer-leads-scraper/run-sync-get-dataset-items",
    params={"token": os.environ["APIFY_TOKEN"]},
    json={
  "repositories": [
    "PrefectHQ/fastmcp",
    "langchain-ai/langgraph"
  ],
  "sourceMode": "contributors_and_commits",
  "maxLeads": 20
},
    timeout=60,
)
items = resp.json()
print(f"Fetched {len(items)} records!")
```

---

# GitHub Stargazers, Contributors & B2B Tech Leads Scraper (MCP Ready)

Extract verified **B2B developer, CTO, founder, open-source maintainer, and stargazer leads** from target GitHub repositories or weekly trending open-source ecosystems. Built as a native **Rust (`128 MB` RAM)** engine with **MCP Standby Server** support for Claude, Cursor, n8n, and Make.

---

## Why Traditional GitHub Scrapers Fail (and How This Engine Solves It)

Unauthenticated calls to `api.github.com` enforce a strict **60 requests/hour cap per shared datacenter IP**, causing conventional Node.js/Python GitHub scrapers to fail with `403 Forbidden` / `429 Too Many Requests` unless users configure personal tokens.

This Actor eliminates rate-limit failures using a **Zero-Rate-Limit Multi-Route Architecture**:

1. **Zero-Token Public Feed & Patch Resolution**:
   - Reads `https://github.com/{owner}/{repo}/commits.atom` and public repository contributor routes that do **not** share `api.github.com`'s 60 req/hr quota.
   - Streams only the **first `2,048` bytes** of `https://github.com/{owner}/{repo}/commit/{sha}.patch` to extract RFC-2822 `From: Name <email@domain>` author headers while automatically filtering out `users.noreply.github.com`, `noreply@github.com`, `dependabot[bot]`, and `web-flow`.
   - Parses public developer profile pages (`https://github.com/{login}`) for full name, bio, company, location, website, personal **LinkedIn (`linkedin.com/in/...`)**, and **X / Twitter** profiles.
2. **Optional High-Throughput GitHub Token (`5,000 req/hr`)**:
   - Supplying an optional `githubToken` unlocks deep `api.github.com/repos/{owner}/{repo}/stargazers` & `/contributors` pagination, while still automatically falling back to public web routes if a token ever hits quota.
3. **Bounded Personal/Company Website Email Enrichment**:
   - When `enrichWebsiteEmails` is enabled (default `true`) and a developer lists a non-social website (`johndoe.dev`, `startup.ai`, `user.github.io`), the engine fetches up to `200 KB` (`6s` timeout) to capture public `mailto:` and business contact emails.
4. **Trending Open-Source Lead Discovery**:
   - Leave `repositories` empty and pass `trendingLanguage` (e.g. `"Rust"`, `"Python"`, `"TypeScript"`, `"Go"`) to automatically discover top weekly trending repositories via the OSSInsight Open API (`api.ossinsight.io`) and enrich their active builders.

---

## Transparent All-Inclusive Pricing (Pay-Per-Event)

| Event | Price | Volume Equivalent | Included Enrichment |
| :--- | :--- | :--- | :--- |
| **`developer-lead-scraped`** | **`$0.0025`** | **`$2.50 / 1,000 leads`** | Commit `.patch` email + GitHub profile + X/LinkedIn + website email crawl (`$0.00` proxy surcharge) |

- **128 MB Native Rust Container**: Instant `< 10 ms` startup and negligible Apify compute cost.
- **Honest Billing (`charge_only_on_success`)**: Filtered-out bot accounts, organizations, and profiles excluded by `onlyWithEmailOrWebsite: true` are **never** charged.

---

## Input Examples

### 1. Competitor / Ecosystem Repository Leads (Zero Token Needed)

```json
{
  "repositories": [
    "PrefectHQ/fastmcp",
    "https://github.com/modelcontextprotocol/servers"
  ],
  "sourceMode": "contributors_and_commits",
  "enrichWebsiteEmails": true,
  "onlyWithEmailOrWebsite": false,
  "maxLeadsPerRepo": 20,
  "maxLeads": 40,
  "concurrency": 8
}
```

### 2. Discover Leads from Weekly Trending Rust / AI Repositories

```json
{
  "trendingLanguage": "Rust",
  "enrichWebsiteEmails": true,
  "onlyWithEmailOrWebsite": true,
  "maxLeadsPerRepo": 15,
  "maxLeads": 50
}
```

---

## Output Sample (`GithubLeadRecord`)

```json
{
  "sourceRepository": "PrefectHQ/fastmcp",
  "username": "jlowin",
  "profileUrl": "https://github.com/jlowin",
  "fullName": "Jeremiah Lowin",
  "email": "jlowin@prefect.io",
  "emailSource": "commit_patch",
  "company": "@PrefectHQ",
  "bio": "Founder & CEO @PrefectHQ",
  "location": "Washington, DC",
  "websiteUrl": "https://www.jlowin.dev/",
  "linkedinUrl": "https://www.linkedin.com/in/jlowin",
  "twitterUrl": "https://x.com/jlowin",
  "discoveryMethod": "commits_atom",
  "scrapedAtUnix": 1764800000
}
```

---

## Model Context Protocol (MCP) Standby Server

When run in **Apify Standby Mode** (`/mcp`), AI agents (`Claude Desktop`, `Cursor`, `n8n`, `Make`) can invoke two structured tools directly:

- **`extract_github_repo_leads`**: Extract B2B developer, contributor, and stargazer leads from specific GitHub repositories (`owner/repo` or URLs).
- **`discover_trending_repo_leads`**: Discover weekly trending open-source repositories by programming language and return enriched maintainer & contributor leads.

