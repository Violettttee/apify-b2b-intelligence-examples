"""
02_multi_ats_hiring_signals.py
------------------------------
Extract 1-row-per-company GTM hiring signals (or individual job postings), 180+ tech-stack tags,
and normalized annual compensation across Greenhouse, Ashby, Lever, SmartRecruiters, Workable,
Recruitee, and Personio via `Zenonnnnnn/multi-ats-hiring-signals`.

Usage:
    export APIFY_TOKEN="your_apify_token"
    python examples/python/02_multi_ats_hiring_signals.py
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import pandas as pd
from apify_client import ApifyClient
from dotenv import load_dotenv

ACTOR_ID = "Zenonnnnnn/multi-ats-hiring-signals"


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

    # Exact input schema for Zenonnnnnn/multi-ats-hiring-signals
    # Switch outputMode to "jobs" if you want 1 row per individual job posting instead of 1 row per company.
    run_input = {
        "companies": [
            "anthropic.com",
            "stripe.com",
            "linear.app",
            "vercel.com",
        ],
        "outputMode": "company_signals",
        "roleKeywords": ["AI", "Security", "Data", "Platform"],
        "excludeKeywords": ["Intern", "Campus"],
        "remoteOnly": False,
        "postedWithinDays": 45,
        "maxJobsPerCompany": 150,
        "includeDescriptionText": False,
    }

    print(f"Running {ACTOR_ID} across {len(run_input['companies'])} companies...")
    run = client.actor(ACTOR_ID).call(run_input=run_input)
    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())

    if not items:
        print("No matching ATS hiring records found.")
        return

    rows = []
    for item in items:
        max_sal = item.get("salaryBenchmarkMax") or {}
        top_roles = item.get("topRecentRoles") or []
        rows.append(
            {
                "domain": item.get("domain"),
                "companyName": item.get("companyName"),
                "atsPlatform": item.get("atsPlatform"),
                "boardSlug": item.get("boardSlug"),
                "isHiring": item.get("isHiring"),
                "totalOpenRoles": item.get("totalOpenRoles"),
                "matchedOpenRoles": item.get("matchedOpenRoles"),
                "buyingIntentSignals": ", ".join(item.get("buyingIntentSignals") or []),
                "peakSalaryAnnual": max_sal.get("maxAnnual"),
                "salaryCurrency": max_sal.get("currency"),
                "sampleRoleTitle": top_roles[0].get("title") if top_roles else None,
                "sampleRoleUrl": top_roles[0].get("jobUrl") if top_roles else None,
            }
        )

    df = pd.DataFrame(rows)
    out_dir = Path("output")
    out_dir.mkdir(exist_ok=True)
    csv_path = out_dir / "multi_ats_company_signals.csv"
    df.to_csv(csv_path, index=False)

    print(f"\nSaved {len(df)} enriched company hiring-signal rows to {csv_path}\n")
    print(df.to_string(index=False))


if __name__ == "__main__":
    main()
