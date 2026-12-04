# Apify B2B Intelligence, Quant Financials & E-Commerce API Examples (Python, TypeScript, n8n, Clay & MCP)

[![Apify Store Suite](https://img.shields.io/badge/Apify_Store-Zenonnnnnn_B2B_Suite-00A36C?style=for-the-badge)](https://apify.com/Zenonnnnnn)
[![MCP Server Ready](https://img.shields.io/badge/Apify_B2B_MCP_Server-Claude_%7C_Cursor_%7C_Windsurf-6E56CF?style=for-the-badge)](https://mcp.apify.com/?tools=Zenonnnnnn/multi-ats-hiring-signals,Zenonnnnnn/enterprise-workday-migration-signals,Zenonnnnnn/global-kyb-new-incorporations-api,Zenonnnnnn/ebay-sold-listings-comps,Zenonnnnnn/gov-job-boards-eu-na-aggregator,Zenonnnnnn/sec-xbrl-congress-verified-financials)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)](./LICENSE)

Production-ready **Python (`apify-client` + `pandas`)**, **TypeScript / Node.js**, **importable n8n workflow JSONs**, **Clay.com HTTP API enrichment recipes**, and **1-click Model Context Protocol (MCP) configurations** for the [`Zenonnnnnn`](https://apify.com/Zenonnnnnn) B2B Intelligence, Official KYB, Government Labor, E-Commerce Comps, and Math-Verified Quant APIs on Apify.

Every integration in this repository runs against managed cloud endpoints—no browser infrastructure to maintain, no proxy rotation headaches, and deterministic Pay-Per-Event pricing with zero-charge failure guards.

---

## Table of Contents

1. [Quick Start (Python, TypeScript & Synchronous HTTP)](#quick-start-python-typescript--synchronous-http)
2. [6 Core API Guides & Developer Recipes](#6-core-api-guides--developer-recipes)
   - [eBay Sold Listings Python API & Fair Market Value Comps](#1-ebay-sold-listings-python-api--fair-market-value-comps)
   - [Greenhouse, Ashby, Lever & Workday Job Scraper Python API](#2-greenhouse-ashby-lever--workday-job-scraper-python-api)
   - [Companies House, GLEIF LEI & EU VIES KYB Python API](#3-companies-house-gleif-lei--eu-vies-kyb-python-api)
   - [Arbeitsagentur, Canada Job Bank LMIA & EU Government Jobs API](#4-arbeitsagentur-canada-job-bank-lmia--eu-government-jobs-api)
   - [SEC XBRL Python Decimal, Congress STOCK Act & 13F API](#5-sec-xbrl-python-decimal-congress-stock-act--13f-api)
   - [Apify B2B MCP Server for Claude Desktop, Cursor & Windsurf](#6-apify-b2b-mcp-server-for-claude-desktop-cursor--windsurf)
3. [Importable n8n Workflows (`workflows/n8n/`)](#importable-n8n-workflows-workflowsn8n)
4. [Clay.com HTTP API Enrichment Playbooks (`clay-playbooks/`)](#claycom-http-api-enrichment-playbooks-clay-playbooks)
5. [Full 14-Tool B2B, Quant & E-Commerce API Catalog](#full-14-tool-b2b-quant--e-commerce-api-catalog)

---

## Quick Start (Python, TypeScript & Synchronous HTTP)

### 1. Get Your Free Apify API Token
Create a free account at [Apify Console -> Settings -> Integrations](https://console.apify.com/settings/integrations) and export your token:

```bash
export APIFY_TOKEN="your_apify_api_token_here"
```

*(On Windows PowerShell: `$env:APIFY_TOKEN="your_apify_api_token_here"`)*

### 2. Run the Python Examples (`examples/python/`)
```bash
pip install -r examples/python/requirements.txt
python examples/python/01_ebay_sold_comps.py
python examples/python/02_multi_ats_hiring_signals.py
python examples/python/03_global_kyb_new_incorporations.py
python examples/python/04_gov_jobs_lmia_tracker.py
python examples/python/05_workday_migration_intent.py
python examples/python/06_sec_xbrl_congress_trades.py
```

### 3. Run the TypeScript / Node.js Examples (`examples/typescript/`)
```bash
cd examples/typescript
npm install
npm run start:all
```

### 4. Call Any Endpoint as a Single Synchronous REST POST (`cURL` / Clay / n8n / Make)
Every Actor supports Apify's synchronous `run-sync-get-dataset-items` endpoint—returning a clean JSON array in a single HTTP request:

```bash
curl -X POST "https://api.apify.com/v2/acts/Zenonnnnnn~multi-ats-hiring-signals/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "companies": ["anthropic.com", "stripe.com", "linear.app"],
    "outputMode": "company_signals",
    "roleKeywords": ["AI", "Security", "Data Engineer"]
  }'
```

---

## 6 Core API Guides & Developer Recipes

### 1. eBay Sold Listings Python API & Fair Market Value Comps
**Actor:** [`Zenonnnnnn/ebay-sold-listings-comps`](https://apify.com/Zenonnnnnn/ebay-sold-listings-comps)  
**Script:** [`examples/python/01_ebay_sold_comps.py`](./examples/python/01_ebay_sold_comps.py)

Looking for a reliable **eBay sold listings Python API** after eBay deprecated `findCompletedItems` in the Finding API? `Zenonnnnnn/ebay-sold-listings-comps` extracts clean Sold & Completed comps across 8 regional eBay marketplaces (`ebay.com`, `ebay.co.uk`, `ebay.de`, `ebay.ca`, `ebay.com.au`, `ebay.fr`, `ebay.it`, `ebay.es`), flags Best-Offer accepted deals, strips `"for parts"` / `"empty box"` noise, and computes quartile Fair Market Value (`medianSoldPrice`, `p25Price`, `p75Price`, `iqr`, `trimmedMeanPrice`, `estimatedSalesPerDay`).

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("Zenonnnnnn/ebay-sold-listings-comps").call(
    run_input={
        "queries": ["macbook m3 16gb", "psa 10 charizard"],
        "marketplace": "ebay.com",
        "condition": "used",
        "daysBack": 30,
        "filterNoise": True,
        "includeCompsSummaryInDataset": True,
        "maxItemsPerQuery": 60,
    }
)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
```

---

### 2. Greenhouse, Ashby, Lever & Workday Job Scraper Python API
**Actors:**
- [`Zenonnnnnn/multi-ats-hiring-signals`](https://apify.com/Zenonnnnnn/multi-ats-hiring-signals) — Greenhouse, Ashby, Lever, SmartRecruiters, Workable, Recruitee & Personio
- [`Zenonnnnnn/enterprise-workday-migration-signals`](https://apify.com/Zenonnnnnn/enterprise-workday-migration-signals) — Workday CXS (`*.myworkdayjobs.com`), Pinpoint, BambooHR, BreezyHR, Teamtailor, JazzHR, Jobvite, Rippling & Oracle Cloud

**Scripts:** [`02_multi_ats_hiring_signals.py`](./examples/python/02_multi_ats_hiring_signals.py) | [`05_workday_migration_intent.py`](./examples/python/05_workday_migration_intent.py)

Instead of maintaining brittle per-board HTML scrapers for a **Greenhouse Ashby Lever Workday job scraper in Python**, pass bare company domains (`stripe.com`, `nvidia.com`) or career URLs. Both Actors support two output schemas:
- `"outputMode": "jobs"` — 1 row per open job with normalized annual USD/EUR/GBP salary, 180+ detected tech-stack tags, and Legacy-to-Modern IT migration confidence scores (`0–100`).
- `"outputMode": "company_signals"` — **1 aggregated enrichment row per company** purpose-built for Clay.com, HubSpot, and outbound SDR routing, complete with `sdrOutreachHook`.

---

### 3. Companies House, GLEIF LEI & EU VIES KYB Python API
**Actor:** [`Zenonnnnnn/global-kyb-new-incorporations-api`](https://apify.com/Zenonnnnnn/global-kyb-new-incorporations-api)  
**Script:** [`examples/python/03_global_kyb_new_incorporations.py`](./examples/python/03_global_kyb_new_incorporations.py)

Automate B2B onboarding, entity verification, and daily newly incorporated company lead feeds with a unified **Companies House, GLEIF LEI, and EU VIES KYB Python API**:
- **10 Official Registries**: `GLOBAL_LEI` (GLEIF v1 + direct/ultimate parent & subsidiary ownership tree), `FR` (INSEE SIRENE), `FR_BODACC` (France Daily New Incorporations), `NO` (Norway Brønnøysundregistrene), `CZ` (Czech ARES), `EU_VIES` (live European Commission VAT check), `US_SEC` (EDGAR Form D newly funded startups), `US_NY` (NY SOS), `US_CO` (CO SOS), and `GB` (UK Companies House BYOK).
- **Deterministic Checksum Verification**: Validates ISO 17442 Mod-97 LEIs, Luhn SIREN/SIRET, Mod-11 Orgnr/ICO, and mathematical EU VAT derivations (`identifierChecksumValid`).

---

### 4. Arbeitsagentur, Canada Job Bank LMIA & EU Government Jobs API
**Actor:** [`Zenonnnnnn/gov-job-boards-eu-na-aggregator`](https://apify.com/Zenonnnnnn/gov-job-boards-eu-na-aggregator)  
**Script:** [`examples/python/04_gov_jobs_lmia_tracker.py`](./examples/python/04_gov_jobs_lmia_tracker.py)

Query 8 official national labor portals through one normalized **Arbeitsagentur, Canada Job Bank LMIA, UK Find a Job & France Travail API**:
- **Supported Portals (`countries`)**: `DE` (Bundesagentur für Arbeit / Arbeitsagentur), `CA` (Canada Job Bank + Temporary Foreign Worker / LMIA track `onlyVisaOrLmiaSponsored: true`), `GB` (UK DWP Find a Job / NHS), `FR` (France Travail), `EU` (EURES Mobility Portal), `NL` (Werk / Rijksoverheid), `AT` (AMS Austria), and `US` (Municipal Open Data + optional USAJOBS).
- **B2B Staffing Agency Filter**: Set `onlyDirectEmployers: true` to strip Randstad, Adecco, Hays, and Manpower listings—leaving pure direct-employer hiring leads mapped to ISCO-08 sectors and annualized USD salaries.

---

### 5. SEC XBRL Python Decimal, Congress STOCK Act & 13F API
**Actor:** [`Zenonnnnnn/sec-xbrl-congress-verified-financials`](https://apify.com/Zenonnnnnn/sec-xbrl-congress-verified-financials)  
**Script:** [`examples/python/06_sec_xbrl_congress_trades.py`](./examples/python/06_sec_xbrl_congress_trades.py)

Eliminate IEEE-754 floating-point drift and YTD/quarterly `10-Q` cash-flow bugs with a deterministic **SEC XBRL Python Decimal, US Congress STOCK Act & 13F API**:
- **Reconciled `10-K` / `10-Q` Financials**: Every metric (`revenue`, `grossProfit`, `operatingIncome`, `freeCashFlow`, `totalAssets`, `stockholdersEquity`) is emitted as an exact `Decimal` string with Balance Sheet accounting identity verification (`mathAuditStatus: "VERIFIED_EXACT"`, `balanceSheetBalanced: true`).
- **US House Clerk STOCK Act PTR Disclosures**: Parses official Periodic Transaction Report PDFs with statutory 45-day lag audits (`notificationLagDays`) and exact USD bounds.
- **SEC Form 13F-HR Institutional Holdings**: Proves portfolio table value summation across institutional managers (e.g., Berkshire Hathaway `0001067983`, Duquesne `0001536411`).

---

### 6. Apify B2B MCP Server for Claude Desktop, Cursor & Windsurf
**Configs & Setup Guide:** [`mcp/`](./mcp/README.md)

Turn Claude Desktop, Cursor, Windsurf, or any OpenAI Agents / LangGraph client into a live B2B intelligence terminal using the **Apify B2B MCP Server** (`https://mcp.apify.com`). Drop [`mcp/claude_desktop_config.json`](./mcp/claude_desktop_config.json) or [`mcp/cursor_mcp.json`](./mcp/cursor_mcp.json) into your IDE and ask:
> *"Check stripe.com and figma.com for active AI/Security hiring across Greenhouse/Ashby, verify their GLEIF LEI ownership tree, and cross-check any Workday legacy ERP migrations."*

---

## Importable n8n Workflows (`workflows/n8n/`)

All 5 JSON files inside [`workflows/n8n/`](./workflows/n8n/) can be imported directly via **n8n -> Workflows -> Import from File**:

| Workflow File | Schedule & Pipeline | Target Actor |
| :--- | :--- | :--- |
| [`01-daily-new-incorporations-kyb-to-sheets-slack.json`](./workflows/n8n/01-daily-new-incorporations-kyb-to-sheets-slack.json) | Daily 07:00 UTC -> Fetch newly incorporated US/EU entities -> Filter valid checksums -> Append to Google Sheets + Slack alert | `Zenonnnnnn/global-kyb-new-incorporations-api` |
| [`02-ebay-sold-fair-market-value-arbitrage-alert.json`](./workflows/n8n/02-ebay-sold-fair-market-value-arbitrage-alert.json) | Every 6h -> Pull eBay Sold comps & quartile FMV -> Compute under-P25 arbitrage spreads -> Slack deal alert | `Zenonnnnnn/ebay-sold-listings-comps` |
| [`03-multi-ats-and-workday-hiring-signals-to-clay-crm.json`](./workflows/n8n/03-multi-ats-and-workday-hiring-signals-to-clay-crm.json) | Daily 08:00 UTC -> Enrich accounts across Multi-ATS + Workday CXS -> Filter high-intent accounts -> Push to Clay / HubSpot Webhook | `Zenonnnnnn/multi-ats-hiring-signals` + `Zenonnnnnn/enterprise-workday-migration-signals` |
| [`04-eu-uk-canada-gov-jobs-lmia-sponsor-tracker.json`](./workflows/n8n/04-eu-uk-canada-gov-jobs-lmia-sponsor-tracker.json) | Daily 06:30 UTC -> Aggregate DE/CA/GB/FR direct-employer & LMIA-sponsored roles -> Append to Google Sheets | `Zenonnnnnn/gov-job-boards-eu-na-aggregator` |
| [`05-sec-xbrl-and-congress-stock-trades-digest.json`](./workflows/n8n/05-sec-xbrl-and-congress-stock-trades-digest.json) | Weekday 13:00 UTC -> Reconcile SEC XBRL 10-K/10-Q & House STOCK Act PTR trades -> Format digest -> Post to Slack | `Zenonnnnnn/sec-xbrl-congress-verified-financials` |

---

## Clay.com HTTP API Enrichment Playbooks (`clay-playbooks/`)

See [`clay-playbooks/CLAY_HTTP_API_RECIPES.md`](./clay-playbooks/CLAY_HTTP_API_RECIPES.md) for copy-paste **Clay HTTP API** configurations (URLs, `Authorization` headers, JSON bodies with `/domain` and `/company_name` column tokens, and exact Field Paths to Return) covering:
1. **Multi-ATS 1-Row Hiring Signals** (`Zenonnnnnn/multi-ats-hiring-signals`)
2. **Workday & Enterprise IT Migration Signals** (`Zenonnnnnn/enterprise-workday-migration-signals`)
3. **Global KYB, LEI Ownership Tree & EU VIES VAT Verification** (`Zenonnnnnn/global-kyb-new-incorporations-api`)
4. **Protocol-Verified DNS Technographics & Minimum SaaS Spend Floor** (`Zenonnnnnn/verified-dns-technographics-spend`)

---

## Full 14-Tool B2B, Quant & E-Commerce API Catalog

All 14 Actors in the [`Zenonnnnnn`](https://apify.com/Zenonnnnnn) suite work with the exact same `apify-client`, synchronous HTTP REST API, and Hosted Apify MCP endpoint patterns demonstrated in this repo:

| # | Actor Slug | Category | Core Capability | Hosted MCP Tool URL |
| :- | :--- | :--- | :--- | :--- |
| 1 | [`Zenonnnnnn/ebay-sold-listings-comps`](https://apify.com/Zenonnnnnn/ebay-sold-listings-comps) | E-Commerce & Comps | Sold & Completed listings across 8 eBay sites, Best-Offer detection & quartile Fair Market Value stats | [Connect MCP](https://mcp.apify.com/?tools=Zenonnnnnn/ebay-sold-listings-comps) |
| 2 | [`Zenonnnnnn/multi-ats-hiring-signals`](https://apify.com/Zenonnnnnn/multi-ats-hiring-signals) | B2B Hiring Intent | Open roles, 180+ tech tags, salaries & 1-row Clay signals across Greenhouse, Ashby, Lever, SmartRecruiters, Workable, Recruitee & Personio | [Connect MCP](https://mcp.apify.com/?tools=Zenonnnnnn/multi-ats-hiring-signals) |
| 3 | [`Zenonnnnnn/enterprise-workday-migration-signals`](https://apify.com/Zenonnnnnn/enterprise-workday-migration-signals) | Enterprise GTM Intent | Fortune 2000 Workday CXS & 9 Tier-2 ATS jobs + Legacy-to-Modern IT migration confidence & SDR hooks | [Connect MCP](https://mcp.apify.com/?tools=Zenonnnnnn/enterprise-workday-migration-signals) |
| 4 | [`Zenonnnnnn/global-kyb-new-incorporations-api`](https://apify.com/Zenonnnnnn/global-kyb-new-incorporations-api) | FinTech & KYB | 10-registry corporate verification, GLEIF LEI parent/subsidiary trees, live EU VIES VAT & daily new incorporations | [Connect MCP](https://mcp.apify.com/?tools=Zenonnnnnn/global-kyb-new-incorporations-api) |
| 5 | [`Zenonnnnnn/gov-job-boards-eu-na-aggregator`](https://apify.com/Zenonnnnnn/gov-job-boards-eu-na-aggregator) | Global Labor & Staffing | Official government job boards (DE Arbeitsagentur, CA Job Bank LMIA, UK, FR, EU EURES, NL, AT, US) + direct-employer filter | [Connect MCP](https://mcp.apify.com/?tools=Zenonnnnnn/gov-job-boards-eu-na-aggregator) |
| 6 | [`Zenonnnnnn/sec-xbrl-congress-verified-financials`](https://apify.com/Zenonnnnnn/sec-xbrl-congress-verified-financials) | Quant & RegTech | Zero-float `Decimal` SEC XBRL 10-K/10-Q statements with accounting proofs, US House STOCK Act PTR trades & 13F holdings | [Connect MCP](https://mcp.apify.com/?tools=Zenonnnnnn/sec-xbrl-congress-verified-financials) |
| 7 | [`Zenonnnnnn/verified-dns-technographics-spend`](https://apify.com/Zenonnnnnn/verified-dns-technographics-spend) | RevOps & MSP | Zero-false-positive DNS/SPF/MX/DMARC/CNAME technographics, DMARC spoofing risk & exact minimum annual SaaS spend floor | [Connect MCP](https://mcp.apify.com/?tools=Zenonnnnnn/verified-dns-technographics-spend) |
| 8 | [`Zenonnnnnn/agency-lead-geo-eaa-audit`](https://apify.com/Zenonnnnnn/agency-lead-geo-eaa-audit) | Agency Outbound | Bulk qualify B2B domains for AI Search readiness (`llms.txt`, GEO bot rules, JSON-LD) & EU Accessibility Act WCAG 2.2 gaps | [Connect MCP](https://mcp.apify.com/?tools=Zenonnnnnn/agency-lead-geo-eaa-audit) |
| 9 | [`Zenonnnnnn/us-options-greeks-insider`](https://apify.com/Zenonnnnnn/us-options-greeks-insider) | Quant Options | US options chain Greeks, IV, Max Pain & unusual flow paired with live SEC Form 4 insider cluster resonance | [Connect MCP](https://mcp.apify.com/?tools=Zenonnnnnn/us-options-greeks-insider) |
| 10 | [`Zenonnnnnn/math-verified-invoice-json`](https://apify.com/Zenonnnnnn/math-verified-invoice-json) | Accounting AI | Convert invoice & bank PDFs into `Decimal` cross-footed JSON + ready-to-import QuickBooks Online & Xero payloads | [Connect MCP](https://mcp.apify.com/?tools=Zenonnnnnn/math-verified-invoice-json) |
| 11 | [`Zenonnnnnn/mercadolibre-latam-api`](https://apify.com/Zenonnnnnn/mercadolibre-latam-api) | LatAm E-Commerce | 18-country MercadoLibre / MercadoLivre catalog, Brazilian Pix discounts, FULL logistics, seller metrics, Q&A & reviews | [Connect MCP](https://mcp.apify.com/?tools=Zenonnnnnn/mercadolibre-latam-api) |
| 12 | [`Zenonnnnnn/podcast-sponsor-tracker`](https://apify.com/Zenonnnnnn/podcast-sponsor-tracker) | Ad Intelligence | Extract podcast sponsors, promo codes, vanity URLs, brand domains & spoken ad reads from RSS feeds & Apple Podcasts | [Connect MCP](https://mcp.apify.com/?tools=Zenonnnnnn/podcast-sponsor-tracker) |
| 13 | [`Zenonnnnnn/skool-whop-creator-radar`](https://apify.com/Zenonnnnnn/skool-whop-creator-radar) | Creator Economy | Estimate Skool community MRR & affiliate commissions + track Whop Content Rewards clipping bounty burn rates | [Connect MCP](https://mcp.apify.com/?tools=Zenonnnnnn/skool-whop-creator-radar) |
| 14 | [`Zenonnnnnn/messy-tabular-polars-normalizer`](https://apify.com/Zenonnnnnn/messy-tabular-polars-normalizer) | Data Engineering | Auto-repair messy CSV, TSV, Excel (`.xlsx`) & XML into clean validated schemas via Rust Polars vectorization | [Connect MCP](https://mcp.apify.com/?tools=Zenonnnnnn/messy-tabular-polars-normalizer) |

---

## License

Released under the [MIT License](./LICENSE). Example scripts, n8n workflows, Clay playbooks, and MCP configurations are free to fork, modify, and embed into commercial internal pipelines.
