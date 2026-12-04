import "dotenv/config";
import { ApifyClient } from "apify-client";

const token = process.env.APIFY_TOKEN;
if (!token) {
  console.error(
    "Missing APIFY_TOKEN. Export APIFY_TOKEN from https://console.apify.com/settings/integrations"
  );
  process.exit(1);
}

const client = new ApifyClient({ token });

async function main() {
  console.log("Running Zenonnnnnn/sec-xbrl-congress-verified-financials...");
  const run = await client
    .actor("Zenonnnnnn/sec-xbrl-congress-verified-financials")
    .call({
      tickers: ["AAPL", "NVDA"],
      statementType: "all",
      periods: 2,
      includeCongressionalTrades: true,
      congressionalYear: 2026,
      maxCongressionalFilings: 4,
      filterCongressByTickers: false,
      include13fSignals: true,
      filer13fCiks: ["0001536411"],
      max13fHoldingsPerFiler: 5,
    });

  const { items } = await client.dataset(run.defaultDatasetId).listItems();
  const statements = items.filter(
    (r) => r.recordType === "verified_financial_statement"
  );
  const disclosures = items.filter(
    (r) => r.recordType !== "verified_financial_statement"
  );

  console.log("\n=== Zero-Float Decimal Reconciled SEC XBRL Statements ===");
  console.table(
    statements.map((s) => {
      const inc = (s.incomeStatement as Record<string, string> | null) ?? {};
      const cf = (s.cashFlowStatement as Record<string, string> | null) ?? {};
      return {
        ticker: s.ticker,
        form: s.form,
        periodEndDate: s.periodEndDate,
        mathAuditStatus: s.mathAuditStatus,
        balanceSheetBalanced: s.balanceSheetBalanced,
        identityDeltaUsd: s.accountingIdentityDeltaUsd,
        revenueUsd: inc.revenue,
        freeCashFlowUsd: cf.freeCashFlow,
      };
    })
  );

  console.log(
    `\n=== US House STOCK Act PTR & 13F Holdings (${disclosures.length} records) ===`
  );
  console.table(
    disclosures.slice(0, 8).map((d) => ({
      recordType: d.recordType,
      ticker: d.ticker,
      entityName: d.entityName,
      form: d.form,
      periodEndDate: d.periodEndDate,
      mathAuditStatus: d.mathAuditStatus,
    }))
  );
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
