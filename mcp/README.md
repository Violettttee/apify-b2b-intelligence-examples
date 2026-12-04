# 1-Click Apify B2B Intelligence MCP Server Setup (Claude Desktop, Cursor & Windsurf)

Connect Claude Desktop, Claude Code, Cursor, Windsurf, OpenAI Agents SDK, or LangGraph directly to the hosted **`Zenonnnnnn` B2B Intelligence, KYB, Government Labor, E-Commerce & Math-Verified Quant MCP Tools** via Apify's official Managed MCP Server (`https://mcp.apify.com`).

Zero Docker containers or local Python servers required—authentication and Pay-Per-Event billing run over your `APIFY_TOKEN`.

---

## Step 1: Get Your Apify Token

Grab a free API token from **[Apify Console -> Settings -> Integrations](https://console.apify.com/settings/integrations)** and export it in your shell profile (or paste it into the config placeholder):

```bash
export APIFY_TOKEN="your_apify_api_token_here"
```

---

## Step 2: Connect Your AI Client

### Option A: Cursor (`~/.cursor/mcp.json` or `.cursor/mcp.json`)
Copy [`cursor_mcp.json`](./cursor_mcp.json) into your project's `.cursor/mcp.json` (uses Streamable HTTP directly against `https://mcp.apify.com`):

```json
{
  "mcpServers": {
    "apify-b2b-intelligence": {
      "url": "https://mcp.apify.com/?tools=Zenonnnnnn/ebay-sold-listings-comps,Zenonnnnnn/multi-ats-hiring-signals,Zenonnnnnn/global-kyb-new-incorporations-api,Zenonnnnnn/gov-job-boards-eu-na-aggregator,Zenonnnnnn/enterprise-workday-migration-signals,Zenonnnnnn/sec-xbrl-congress-verified-financials",
      "headers": {
        "Authorization": "Bearer ${env:APIFY_TOKEN}"
      }
    }
  }
}
```

### Option B: Claude Desktop (`claude_desktop_config.json`)
Copy [`claude_desktop_config.json`](./claude_desktop_config.json) into:
- **macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`

Replace `<YOUR_APIFY_TOKEN>` with your Apify API token and restart Claude Desktop.  
*(Alternatively, in Claude.ai Web / Desktop **Settings -> Connectors -> Add Custom Connector**, paste the Streamable HTTP URL directly with OAuth!)*

### Option C: Windsurf (`~/.codeium/windsurf/mcp_config.json`)
Merge [`windsurf_mcp_config.json`](./windsurf_mcp_config.json) into `~/.codeium/windsurf/mcp_config.json` (uses Apify's `/sse` endpoint).

### Option D: Claude Code CLI (1-Line Command)
```bash
claude mcp add --transport http apify-b2b-intelligence \
  "https://mcp.apify.com/?tools=Zenonnnnnn/ebay-sold-listings-comps,Zenonnnnnn/multi-ats-hiring-signals,Zenonnnnnn/global-kyb-new-incorporations-api,Zenonnnnnn/gov-job-boards-eu-na-aggregator,Zenonnnnnn/enterprise-workday-migration-signals,Zenonnnnnn/sec-xbrl-congress-verified-financials" \
  --header "Authorization: Bearer $APIFY_TOKEN"
```

---

## Single-Tool & Specialized Hosted MCP URLs

Want to keep your agent's context window ultra-lean? Load only the specific tool(s) needed via `?tools=`:

| Use Case | Hosted Streamable HTTP MCP Endpoint |
| :--- | :--- |
| **eBay Sold Comps & FMV** | `https://mcp.apify.com/?tools=Zenonnnnnn/ebay-sold-listings-comps` |
| **Multi-ATS Hiring Signals** | `https://mcp.apify.com/?tools=Zenonnnnnn/multi-ats-hiring-signals` |
| **Workday IT Migration Signals** | `https://mcp.apify.com/?tools=Zenonnnnnn/enterprise-workday-migration-signals` |
| **Global KYB, LEI & EU VAT** | `https://mcp.apify.com/?tools=Zenonnnnnn/global-kyb-new-incorporations-api` |
| **EU/UK/CA Gov Jobs & LMIA** | `https://mcp.apify.com/?tools=Zenonnnnnn/gov-job-boards-eu-na-aggregator` |
| **SEC XBRL, Congress PTR & 13F** | `https://mcp.apify.com/?tools=Zenonnnnnn/sec-xbrl-congress-verified-financials` |
| **DNS Technographics & SaaS Spend** | `https://mcp.apify.com/?tools=Zenonnnnnn/verified-dns-technographics-spend` |
| **Agency GEO / `llms.txt` / WCAG Audit** | `https://mcp.apify.com/?tools=Zenonnnnnn/agency-lead-geo-eaa-audit` |
| **US Options Greeks & Form 4 Insider** | `https://mcp.apify.com/?tools=Zenonnnnnn/us-options-greeks-insider` |
| **Math-Verified Invoice PDF -> QBO/Xero** | `https://mcp.apify.com/?tools=Zenonnnnnn/math-verified-invoice-json` |
| **MercadoLibre 18-Country LatAm API** | `https://mcp.apify.com/?tools=Zenonnnnnn/mercadolibre-latam-api` |
| **Podcast Sponsor & Promo Tracker** | `https://mcp.apify.com/?tools=Zenonnnnnn/podcast-sponsor-tracker` |
| **Skool MRR & Whop Bounty Radar** | `https://mcp.apify.com/?tools=Zenonnnnnn/skool-whop-creator-radar` |
| **Messy CSV/Excel/XML Polars Normalizer** | `https://mcp.apify.com/?tools=Zenonnnnnn/messy-tabular-polars-normalizer` |

*(For legacy SSE-only MCP clients, replace `https://mcp.apify.com/?tools=...` with `https://mcp.apify.com/sse?tools=...`.)*

---

## High-Value Agent Prompts to Try

- **B2B Account Research:** *"Use `multi-ats-hiring-signals` (`outputMode: company_signals`) on `stripe.com`, `linear.app`, and `anthropic.com` to compare open AI & Security headcount, tech stacks, and top salary benchmarks."*
- **Enterprise Migration Prospecting:** *"Scan NVIDIA and Salesforce Workday boards with `enterprise-workday-migration-signals` and draft 2 cold outbound emails using the verified `sdrOutreachHook`."*
- **Cross-Border Compliance / KYB:** *"Verify `TotalEnergies SE` and `Equinor ASA` via `global-kyb-new-incorporations-api`, check their EU VIES VAT status, and map their GLEIF ultimate parent tree."*
- **Quant & Congressional Alpha:** *"Run `sec-xbrl-congress-verified-financials` for `AAPL` and `NVDA` (`periods: 2`, `includeCongressionalTrades: true`)—verify Balance Sheet identity delta is `$0` and summarize the latest US House STOCK Act PTR trades."*
