# Polymarket Orderbook, Arbitrage & Market Intelligence MCP (`io.github.Cetus-Lab/polymarket-intelligence-mcp`)

<p><a href="https://mcpservers.org/servers/github-com-cetus-lab-mcp-servers-tree-main-servers-polymarket-intelligence-mcp"><img src="https://mcpservers.org/badge.svg" alt="Listed on mcpservers.org" height="20"></a>&nbsp;<a href="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/polymarket-intelligence-mcp"><img src="https://glama.ai/mcp/connectors/io.github.Cetus-Lab/polymarket-intelligence-mcp/badges/score.svg" alt="Polymarket Intelligence MCP connector" height="20"></a></p>

> **Hosted Remote Streamable-HTTP MCP Server & Sub-Second Rust REST API**
> - **Try in Browser ($5/mo Free Credit Included):** [https://apify.com/cetus/polymarket-intelligence-mcp](https://apify.com/cetus/polymarket-intelligence-mcp)
> - **Remote MCP Endpoint:** `https://cetus--polymarket-intelligence-mcp.apify.actor/mcp`
> - **Official MCP Registry ID:** `io.github.Cetus-Lab/polymarket-intelligence-mcp`

---

## 1-Click Setup for Claude Desktop, Cursor, Windsurf & VS Code Copilot

Get a free [Apify API Token](https://console.apify.com/settings/integrations) (`$5.00` free monthly usage credit included every month — no credit card required) and paste into your `claude_desktop_config.json`, `.cursor/mcp.json`, or `.vscode/mcp.json`:

```json
{
  "mcpServers": {
    "polymarket-intelligence-mcp": {
      "url": "https://cetus--polymarket-intelligence-mcp.apify.actor/mcp",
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
  "https://api.apify.com/v2/acts/cetus~polymarket-intelligence-mcp/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"scanMode": "liquidity_rewards", "maxItems": 20}'
```

### Python (`requests` / stdlib)
```python
import os, requests

resp = requests.post(
    "https://api.apify.com/v2/acts/cetus~polymarket-intelligence-mcp/run-sync-get-dataset-items",
    params={"token": os.environ["APIFY_TOKEN"]},
    json={
  "scanMode": "liquidity_rewards",
  "maxItems": 20
},
    timeout=60,
)
items = resp.json()
print(f"Fetched {len(items)} records!")
```

---

# Polymarket Scraper, Arbitrage, Liquidity Rewards, Whales & MCP Server

Institutional-grade **Polymarket quantitative intelligence engine and Model Context Protocol (MCP) Server** built in native **Rust** by **Cetus Lab**.

While basic scrapers only dump market titles, this engine connects directly to Polymarket's **CLOB L2 Orderbooks**, **Gamma Events**, and **Live Trade Tape** using **exact fixed-point decimal arithmetic** (zero floating-point rounding drift) inside a **128 MB RAM** container (`< 10 MB` actual memory, sub-10ms cold start).

---

## 4 Quantitative Scanners + Real-Time AI MCP Server in One Tool

### 1. Liquidity Rewards ROI & L2 Shield Scanner (`scanMode: "liquidity_rewards"`)
Built for automated market makers and LP yield hunters:
- Extracts active **`dailyRewardUsd`**, **`rewardMaxSpreadCents`**, and **`rewardMinSize`** parameters.
- Inspects live L2 orderbooks to compute exact **Bid Shield USD** and **Ask Shield USD** resting inside the incentive spread window (or `±3c` around midpoint).
- Ranks markets by **`estimatedDailyYieldBps`** (estimated daily USDC yield in basis points per `$1,000` of balanced two-sided quoting competing in the incentive band).

### 2. Multi-Outcome `NegRisk` Arbitrage & Sum-of-Odds Scanner (`scanMode: "negrisk_arbitrage"`)
Scans mutually exclusive multi-outcome events (`negRisk: true`) where exactly one outcome resolves to `$1.00`:
- Computes exact fixed-point **`sumBestAsk`** and **`sumBestBid`** across all active YES legs.
- Flags **`BUY_ALL_YES_BASKET`** arbitrage when `sumBestAsk < $1.0000` (buy 1 share of every outcome for less than `$1.00` payout) and **`OVERPRICED_BASKET_MERGE`** when `sumBestBid > $1.0000`, reporting exact **`arbitrageEdgeBps`** and top-of-book executable size.

### 3. Active Markets + L2 Microstructure (`scanMode: "markets_l2"`)
- Live **`bestBid`**, **`bestAsk`**, **`midpoint`**, **`spreadBps`**, **`bidShieldUsd`**, **`askShieldUsd`**, and **`orderbookImbalance`** (`[-1.0000 .. +1.0000]`) showing real buying vs. selling pressure in the orderbook.

### 4. Live Whale Trades & Smart Money Flow (`scanMode: "whale_trades"`)
- Filters the live Polygon/CLOB trade feed above `minWhaleUsd` (e.g. `$2,500+`, `$10,000+`, `$50,000+`), capturing exact **`whaleNotionalUsd`**, **`whaleSide`** (`BUY` / `SELL`), **`whaleOutcome`**, trader **`pseudonym` / `proxyWallet`**, and **`transactionHash`**.

---

## Sample Output JSON (L2 Orderbook + Liquidity Reward Yield)

```json
{
  "recordType": "liquidity_reward",
  "title": "Fed interest rate decision in January?",
  "slug": "fed-interest-rate-decision-in-january",
  "midpoint": "0.6450",
  "bestBid": "0.6400",
  "bestAsk": "0.6500",
  "spreadBps": 155,
  "bidShieldUsd": "14820.50",
  "askShieldUsd": "16210.00",
  "orderbookImbalance": "-0.0448",
  "dailyRewardUsd": "450.00",
  "rewardMaxSpreadCents": "3.00",
  "estimatedDailyYieldBps": 145,
  "volume24hUsd": "892410.00",
  "marketUrl": "https://polymarket.com/event/fed-interest-rate-decision-in-january"
}
```

---

## Native MCP Server for Claude Desktop, Cursor, n8n & Make

Connect your AI agent directly to the Apify Standby Streamable-HTTP endpoint (`/mcp`) to unlock 4 live quantitative tools:
- `scan_polymarket_markets_l2` — Search markets with live CLOB L2 depth, spread, and orderbook imbalance.
- `rank_liquidity_rewards` — Rank top market-making reward pools by yield vs. L2 wall thickness.
- `scan_negrisk_arbitrage` — Detect multi-outcome sum-of-asks / sum-of-bids mispricings in real time.
- `get_whale_trades` — Query recent high-conviction whale trades filtered by USD size and keyword.

---

## Transparent Pay-Per-Event (PPE) Pricing

- **`intel-record`** (*Primary Event*): charged **only after** each validated quantitative signal record is written to your Dataset or delivered via MCP.

