"""
05_workday_migration_intent.py
------------------------------
Detect Fortune 2000 Legacy-to-Modern IT migrations (SAP ECC -> S/4HANA, Teradata -> Snowflake,
Legacy SIEM -> Zero Trust) and generate ready-to-send B2B SDR personalization hooks across
Workday CXS and 9 enterprise ATS platforms via `Zenonnnnnn/enterprise-workday-migration-signals`.

Usage:
    export APIFY_TOKEN="your_apify_token"
    python examples/python/05_workday_migration_intent.py
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import pandas as pd
from apify_client import ApifyClient
from dotenv import load_dotenv

ACTOR_ID = "Zenonnnnnn/enterprise-workday-migration-signals"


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

    # Exact input schema for Zenonnnnnn/enterprise-workday-migration-signals
    run_input = {
        "targets": [
            "https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite",
            "https://salesforce.wd12.myworkdayjobs.com/External_Career_Site",
            "mastercard.com",
        ],
        "outputMode": "company_signals",
        "searchQuery": "",
        "locationFilter": "",
        "migrationCategories": [],
        "minMigrationConfidence": 25,
        "maxJobsPerCompany": 15,
        "scrubPii": True,
    }

    print(f"Running {ACTOR_ID} for {len(run_input['targets'])} enterprise targets...")
    run = client.actor(ACTOR_ID).call(run_input=run_input)
    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())

    if not items:
        print("No enterprise migration summaries returned.")
        return

    rows = []
    for item in items:
        rows.append(
            {
                "companyName": item.get("companyName"),
                "companyDomain": item.get("companyDomain"),
                "atsPlatform": item.get("atsPlatform"),
                "jobsAnalyzedCount": item.get("jobsAnalyzedCount"),
                "migrationJobCount": item.get("migrationJobCount"),
                "maxMigrationConfidenceScore": item.get("maxMigrationConfidenceScore"),
                "activeMigrationCategories": ", ".join(item.get("activeMigrationCategories") or []),
                "legacyStackSummary": ", ".join(item.get("legacyStackSummary") or []),
                "modernTargetStackSummary": ", ".join(item.get("modernTargetStackSummary") or []),
                "estimatedEngineeringSpendUsd": item.get("estimatedEngineeringSpendUsd"),
                "sdrOutreachHook": item.get("sdrOutreachHook"),
                "careerSiteUrl": item.get("careerSiteUrl"),
            }
        )

    df = pd.DataFrame(rows)
    out_dir = Path("output")
    out_dir.mkdir(exist_ok=True)
    csv_path = out_dir / "workday_enterprise_migration_signals.csv"
    df.to_csv(csv_path, index=False)

    print(f"\nSaved {len(df)} account-level IT migration summaries to {csv_path}\n")
    print(
        df[
            [
                "companyName",
                "atsPlatform",
                "migrationJobCount",
                "maxMigrationConfidenceScore",
                "legacyStackSummary",
                "modernTargetStackSummary",
            ]
        ].to_string(index=False)
    )


if __name__ == "__main__":
    main()
