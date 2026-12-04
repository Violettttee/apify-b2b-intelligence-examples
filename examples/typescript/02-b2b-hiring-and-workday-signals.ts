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
  // 1. Growth & Modern Tech Hiring Waterfall (Greenhouse, Ashby, Lever, SmartRecruiters, Workable, Recruitee, Personio)
  console.log("1/2 Running Zenonnnnnn/multi-ats-hiring-signals (company_signals mode)...");
  const multiAtsRun = await client.actor("Zenonnnnnn/multi-ats-hiring-signals").call({
    companies: ["anthropic.com", "stripe.com", "linear.app"],
    outputMode: "company_signals",
    roleKeywords: ["AI", "Security", "Data"],
    excludeKeywords: ["Intern"],
    postedWithinDays: 45,
    includeDescriptionText: false,
  });

  const { items: multiAtsSignals } = await client
    .dataset(multiAtsRun.defaultDatasetId)
    .listItems();

  console.table(
    multiAtsSignals.map((c) => ({
      domain: c.domain,
      atsPlatform: c.atsPlatform,
      isHiring: c.isHiring,
      totalOpenRoles: c.totalOpenRoles,
      matchedOpenRoles: c.matchedOpenRoles,
      intentSignals: Array.isArray(c.buyingIntentSignals)
        ? c.buyingIntentSignals.join(", ")
        : "",
    }))
  );

  // 2. Enterprise Workday & Legacy-to-Modern IT Migration Intent
  console.log("\n2/2 Running Zenonnnnnn/enterprise-workday-migration-signals...");
  const workdayRun = await client
    .actor("Zenonnnnnn/enterprise-workday-migration-signals")
    .call({
      targets: [
        "https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite",
        "https://salesforce.wd12.myworkdayjobs.com/External_Career_Site",
      ],
      outputMode: "company_signals",
      minMigrationConfidence: 25,
      maxJobsPerCompany: 12,
      scrubPii: true,
    });

  const { items: workdaySignals } = await client
    .dataset(workdayRun.defaultDatasetId)
    .listItems();

  console.table(
    workdaySignals.map((w) => ({
      companyName: w.companyName,
      atsPlatform: w.atsPlatform,
      migrationJobCount: w.migrationJobCount,
      maxConfidence: w.maxMigrationConfidenceScore,
      sdrOutreachHook: String(w.sdrOutreachHook ?? "").slice(0, 72),
    }))
  );
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
