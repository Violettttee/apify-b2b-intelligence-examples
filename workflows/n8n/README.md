# Importable n8n Workflows for Apify B2B, KYB, eBay & Quant APIs

Every `.json` file in this directory is a native n8n workflow (`executionOrder: v1`) ready for **1-click import**.

## How to Import & Run

1. Open your n8n instance (Cloud or self-hosted) -> **Add Workflow** -> click **`...` (top right)** -> **Import from File...** and select any `.json` file below.
2. Configure your Apify API token (`APIFY_TOKEN` from [Apify Console -> Settings -> Integrations](https://console.apify.com/settings/integrations)):
   - **Self-hosted n8n:** Set `APIFY_TOKEN` in your environment variables (`N8N_BLOCK_ENV_ACCESS_IN_NODE=false`), OR
   - **n8n Cloud:** Replace `=Bearer {{ $env.APIFY_TOKEN }}` in the HTTP Request node with n8n's built-in **Header Auth** credential (`Name: Authorization`, `Value: Bearer <YOUR_APIFY_TOKEN>`).
3. Connect your destination Google Sheets, Slack, or Clay/CRM inbound webhook and toggle the workflow **Active**.

## Included Workflows

1. **`01-daily-new-incorporations-kyb-to-sheets-slack.json`** — Pulls newly incorporated corporate entities across France BODACC, Norway Brreg, SEC Form D, and NY SOS via `Zenonnnnnn/global-kyb-new-incorporations-api`, filters deterministic Mod-97/Luhn/Mod-11 checksums, and pushes leads to Google Sheets + Slack.
2. **`02-ebay-sold-fair-market-value-arbitrage-alert.json`** — Runs `Zenonnnnnn/ebay-sold-listings-comps` every 6 hours, compares each clean sold item's landed cost against quartile `p25Price` and `medianSoldPrice`, and posts under-P25 arbitrage comps to Slack.
3. **`03-multi-ats-and-workday-hiring-signals-to-clay-crm.json`** — Chains `Zenonnnnnn/multi-ats-hiring-signals` + `Zenonnnnnn/enterprise-workday-migration-signals` in `company_signals` mode, normalizes high-intent accounts + `sdrOutreachHook`, and posts directly to your Clay Webhook table or HubSpot CRM.
4. **`04-eu-uk-canada-gov-jobs-lmia-sponsor-tracker.json`** — Queries Germany Arbeitsagentur, UK Find a Job, Canada Job Bank (LMIA track), France Travail, and EURES via `Zenonnnnnn/gov-job-boards-eu-na-aggregator` (`onlyDirectEmployers: true`) and routes verified hiring clients to Google Sheets + Slack.
5. **`05-sec-xbrl-and-congress-stock-trades-digest.json`** — Runs `Zenonnnnnn/sec-xbrl-congress-verified-financials` before US market open (13:00 UTC weekdays) and delivers a zero-float `Decimal` reconciled SEC 10-K/10-Q + US House STOCK Act PTR + 13F institutional digest to Slack.
