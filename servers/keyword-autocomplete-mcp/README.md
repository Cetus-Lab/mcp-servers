# Google, YouTube & Amazon Keyword Autocomplete MCP (`io.github.Cetus-Lab/keyword-autocomplete-mcp`)

<p><a href="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/keyword-autocomplete-mcp"><img src="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/keyword-autocomplete-mcp/badges/score.svg" alt="Google, YouTube & Amazon Keyword Autocomplete MCP connector" height="20"></a></p>

> **Hosted Remote Streamable-HTTP MCP Server & Sub-Second Rust REST API**
> - **Try in Browser ($5/mo Free Credit Included):** [https://apify.com/cetus/google-youtube-amazon-keyword-scraper](https://apify.com/cetus/google-youtube-amazon-keyword-scraper)
> - **Remote MCP Endpoint:** `https://cetus--google-youtube-amazon-keyword-scraper.apify.actor/mcp`
> - **Official MCP Registry ID:** `io.github.Cetus-Lab/keyword-autocomplete-mcp`

---

## 1-Click Setup for Claude Desktop, Cursor, Windsurf & VS Code Copilot

Get a free [Apify API Token](https://console.apify.com/settings/integrations) (`$5.00` free monthly usage credit included every month — no credit card required) and paste into your `claude_desktop_config.json`, `.cursor/mcp.json`, or `.vscode/mcp.json`:

```json
{
  "mcpServers": {
    "keyword-autocomplete-mcp": {
      "url": "https://cetus--google-youtube-amazon-keyword-scraper.apify.actor/mcp",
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
  "https://api.apify.com/v2/acts/cetus~google-youtube-amazon-keyword-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"seeds": ["crm software", "ai agent"], "engines": ["google", "youtube", "amazon", "bing"], "expansionMode": "buyer_intent", "maxKeywords": 50}'
```

### Python (`requests` / stdlib)
```python
import os, requests

resp = requests.post(
    "https://api.apify.com/v2/acts/cetus~google-youtube-amazon-keyword-scraper/run-sync-get-dataset-items",
    params={"token": os.environ["APIFY_TOKEN"]},
    json={
  "seeds": [
    "crm software",
    "ai agent"
  ],
  "engines": [
    "google",
    "youtube",
    "amazon",
    "bing"
  ],
  "expansionMode": "buyer_intent",
  "maxKeywords": 50
},
    timeout=60,
)
items = resp.json()
print(f"Fetched {len(items)} records!")
```

---

# Google, YouTube & Amazon Keyword Autocomplete Scraper (MCP)

Ultra-fast multi-engine keyword expander, buyer-intent classifier, and **Model Context Protocol (MCP)** server built in native Rust (`128 MB` RAM, sub-2-second fanout, **zero proxies or API keys required**).

Expand seed topics simultaneously across **Google**, **YouTube**, **Amazon**, **Bing**, and **DuckDuckGo** autocomplete APIs with commercial buyer-intent prefixes (`best`, `vs`, `alternative`, `pricing`, `how to`), question modifiers (`how`, `what`, `why`, `which`, `where`), and full `a–z` alphabet soup fanout.

---

## Key Capabilities

- **5 Real-Time Search & E-Commerce Engines in One Run**:
  - **Google Search** (`suggestqueries.google.com` Chrome JSON with integer `google:suggestrelevance` scores)
  - **YouTube Search** (`ds=yt` video autocomplete with Chrome relevance scores)
  - **Amazon Marketplace Autocomplete** (`US`, `GB`/`UK`, `DE`, `IT`, `FR`, `ES`, `CA`, `JP`)
  - **Bing OpenSearch** (`market={lang}-{country}`)
  - **DuckDuckGo Autocomplete** (`ac.duckduckgo.com`)
- **Cross-Engine Consensus Deduplication**: Automatically merges identical normalized keywords across engines into a single enriched record showing `foundInEngines`, `engineCount`, `rankBestPosition`, and maximum `googleRelevanceScore`.
- **Automated Search Intent Classification**: Categorizes every keyword into:
  - `transactional` (`pricing`, `buy`, `cost`, `discount`, `free trial`, `demo`, `for sale`)
  - `commercial_investigation` (`best`, `top`, `reviews`, `for small business`, `worth it`)
  - `comparison` (`vs`, `versus`, `alternative`, `alternatives`, `competitors`, `instead of`)
  - `question_informational` (`how`, `what`, `why`, `which`, `where`, `guide`, `tutorial`)
  - `navigational_general`
- **Deterministic Consensus Ranking**: Results are automatically sorted by `engineCount DESC`, `isBuyerIntent DESC`, and `googleRelevanceScore DESC` so the highest-intent multi-platform keywords always appear first.
- **Native Apify Standby MCP Server (`cetus-keyword-autocomplete-mcp`)**: Connect directly from Claude Desktop, Cursor, n8n, or Make over HTTP/SSE.

---

## Transparent Pay-Per-Event Pricing

| Event Name | Price per Keyword | Price per 1,000 Keywords | Proxy / Compute Surcharges |
| :--- | :--- | :--- | :--- |
| `keyword-scraped` | **$0.0015** | **$1.50 / 1,000** | **$0.00** proxies · runs on minimal **128 MB** container |

Billing follows strict `charge_only_on_success` semantics: events are charged only after validated records are written to the Dataset, and optional `maxTotalChargeUsd` caps are enforced with exact fixed-point arithmetic.

---

## Input Example

```json
{
  "seeds": ["crm software", "matcha tea"],
  "engines": ["google", "youtube", "amazon", "bing", "duckduckgo"],
  "expansionMode": "buyer_intent",
  "country": "US",
  "language": "en",
  "deduplicateAcrossEngines": true,
  "maxKeywords": 150,
  "concurrency": 16,
  "maxTotalChargeUsd": "0.50"
}
```

### Expansion Modes (`expansionMode`)

1. `standard` — Queries exact base seeds only.
2. `buyer_intent` *(default)* — Queries base seed + `"best {seed}"`, `"{seed} vs"`, `"{seed} alternative"`, `"{seed} pricing"`, `"how to {seed}"`.
3. `questions` — Queries base seed + `"how to"`, `"how"`, `"what"`, `"why"`, `"which"`, `"where"`.
4. `alphabet_az` — Appends `"a"` through `"z"` (`27` queries per seed).
5. `full` — Combines `buyer_intent` modifiers + full `a..z` alphabet fanout (`32` queries per seed).

---

## Output Dataset Example

```json
{
  "seedKeyword": "crm software",
  "keyword": "crm software for small business",
  "wordCount": 5,
  "charLength": 31,
  "searchIntent": "commercial_investigation",
  "isBuyerIntent": true,
  "isQuestion": false,
  "foundInEngines": ["google", "youtube", "bing", "duckduckgo"],
  "engineCount": 4,
  "googleRelevanceScore": 1250,
  "rankBestPosition": 1,
  "country": "US",
  "language": "en",
  "expansionModifier": "base",
  "scrapedAtUnix": 1764800000
}
```

---

## Standby MCP Tools (`cetus-keyword-autocomplete-mcp`)

When invoked in Apify **Standby Mode**, this Actor exposes two MCP tools for AI SEO, content strategy, and PPC agents:

1. `expand_keywords_multi_engine` — Runs multi-engine autocomplete expansion (`standard`, `buyer_intent`, `questions`, `alphabet_az`, or `full`) with cross-engine deduplication and relevance scoring.
2. `find_buyer_intent_keywords` — Extracts and filters strictly for high-converting commercial, comparison, transactional, and optional buyer-question keywords.

