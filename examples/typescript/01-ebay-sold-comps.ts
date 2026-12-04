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
  console.log("Running Zenonnnnnn/ebay-sold-listings-comps...");
  const run = await client.actor("Zenonnnnnn/ebay-sold-listings-comps").call({
    queries: ["macbook m3 16gb"],
    marketplace: "ebay.com",
    maxItemsPerQuery: 40,
    condition: "used",
    listingType: "all",
    daysBack: 30,
    filterNoise: true,
    includeCompsSummaryInDataset: true,
  });

  const { items } = await client.dataset(run.defaultDatasetId).listItems();
  const summaries = items.filter((item) => item.recordType === "comps_summary");
  const listings = items.filter((item) => item.recordType !== "comps_summary");

  console.log("\n=== Fair Market Value Summary ===");
  console.table(summaries);

  console.log(`\n=== Sample Sold Comps (${listings.length} total) ===`);
  console.table(
    listings.slice(0, 8).map((row) => ({
      title: String(row.title ?? "").slice(0, 52),
      soldPrice: row.soldPrice,
      totalLandedPrice: row.totalLandedPrice,
      currency: row.currency,
      bestOfferAccepted: row.bestOfferAccepted,
      soldDate: row.soldDate,
    }))
  );
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
