"""
01_ebay_sold_comps.py
---------------------
Fetch clean eBay Sold & Completed comps, Best-Offer flags, and quartile Fair Market Value (FMV)
analytics across 8 regional eBay marketplaces using `Zenonnnnnn/ebay-sold-listings-comps`.

Usage:
    export APIFY_TOKEN="your_apify_token"
    python examples/python/01_ebay_sold_comps.py
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import pandas as pd
from apify_client import ApifyClient
from dotenv import load_dotenv

ACTOR_ID = "Zenonnnnnn/ebay-sold-listings-comps"


def get_apify_client() -> ApifyClient:
    load_dotenv()
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit(
            "Missing APIFY_TOKEN environment variable.\n"
            "Get a free token at https://console.apify.com/settings/integrations"
        )
    return ApifyClient(token)


def main() -> None:
    client = get_apify_client()

    # Exact input schema for Zenonnnnnn/ebay-sold-listings-comps
    run_input = {
        "queries": ["macbook m3 16gb", "sony wh-1000xm5"],
        "marketplace": "ebay.com",
        "maxItemsPerQuery": 60,
        "condition": "used",
        "listingType": "all",
        "daysBack": 30,
        "filterNoise": True,
        "includeCompsSummaryInDataset": True,
    }

    print(f"Running {ACTOR_ID} for queries={run_input['queries']}...")
    run = client.actor(ACTOR_ID).call(run_input=run_input)
    dataset_id = run["defaultDatasetId"]
    items = list(client.dataset(dataset_id).iterate_items())

    # Also read full Fair Market Value analytics from Key-Value Store 'COMPS_SUMMARY'
    kv_summary = client.key_value_store(run["defaultKeyValueStoreId"]).get_record("COMPS_SUMMARY")
    if kv_summary and kv_summary.get("value"):
        print("\n=== Key-Value Store COMPS_SUMMARY Loaded ===")

    summary_rows = [r for r in items if r.get("recordType") == "comps_summary"]
    sold_rows = [r for r in items if r.get("recordType") != "comps_summary"]

    out_dir = Path("output")
    out_dir.mkdir(exist_ok=True)

    if summary_rows:
        summary_df = pd.DataFrame(summary_rows)
        cols = [
            c
            for c in [
                "query",
                "marketplace",
                "currency",
                "sampleSize",
                "medianSoldPrice",
                "trimmedMeanPrice",
                "p25Price",
                "p75Price",
                "iqr",
                "estimatedSalesPerDay",
            ]
            if c in summary_df.columns
        ]
        print("\n--- Fair Market Value (FMV) Summary ---")
        print(summary_df[cols].to_string(index=False))
        summary_df.to_csv(out_dir / "ebay_fmv_summary.csv", index=False)

    if sold_rows:
        sold_df = pd.DataFrame(sold_rows)
        display_cols = [
            c
            for c in [
                "query",
                "title",
                "soldPrice",
                "shippingPrice",
                "totalLandedPrice",
                "currency",
                "bestOfferAccepted",
                "listingFormat",
                "soldDate",
                "itemUrl",
            ]
            if c in sold_df.columns
        ]
        sold_path = out_dir / "ebay_sold_comps.csv"
        sold_df.to_csv(sold_path, index=False)
        print(f"\nSaved {len(sold_df)} clean sold comps to {sold_path}")
        print(sold_df[display_cols].head(10).to_string(index=False))


if __name__ == "__main__":
    main()
