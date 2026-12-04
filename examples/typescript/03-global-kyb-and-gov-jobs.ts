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
  // 1. Official Corporate KYB, GLEIF LEI Ownership Tree & EC VIES VAT Verification
  console.log("1/2 Running Zenonnnnnn/global-kyb-new-incorporations-api...");
  const kybRun = await client
    .actor("Zenonnnnnn/global-kyb-new-incorporations-api")
    .call({
      mode: "kyb_search",
      queries: ["TotalEnergies SE", "Danone"],
      jurisdictions: ["GLOBAL_LEI", "FR", "EU_VIES"],
      resolveOwnershipTree: true,
      validateEuVatVies: true,
      maxResults: 10,
    });

  const { items: kybItems } = await client.dataset(kybRun.defaultDatasetId).listItems();
  console.table(
    kybItems.map((r) => ({
      jurisdiction: r.jurisdiction,
      sourceRegistry: r.sourceRegistry,
      legalName: r.legalName,
      primaryIdentifier: r.primaryIdentifier,
      checksumValid: r.identifierChecksumValid,
      derivedEuVatId: r.derivedEuVatId,
      entityStatus: r.entityStatus,
    }))
  );

  // 2. Official EU, UK & Canada Government Job Portals + LMIA / Direct Employer B2B Leads
  console.log("\n2/2 Running Zenonnnnnn/gov-job-boards-eu-na-aggregator...");
  const govJobsRun = await client
    .actor("Zenonnnnnn/gov-job-boards-eu-na-aggregator")
    .call({
      countries: ["DE", "GB", "CA", "FR"],
      query: "engineer",
      maxJobsPerPortal: 10,
      onlyDirectEmployers: true,
      onlyVisaOrLmiaSponsored: false,
      minAnnualSalaryUsd: 0,
    });

  const { items: govJobs } = await client
    .dataset(govJobsRun.defaultDatasetId)
    .listItems();
  console.table(
    govJobs.slice(0, 10).map((j) => ({
      portalCode: j.portalCode,
      title: String(j.title ?? "").slice(0, 40),
      employerName: j.employerName,
      isDirectEmployer: j.isDirectEmployer,
      salaryUsdApproxAnnual: j.salaryUsdApproxAnnual,
      lmiaOrVisaEligible: j.lmiaOrVisaEligible,
    }))
  );
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
