"""
04_gov_jobs_lmia_tracker.py
---------------------------
Aggregate official government job portals across Germany (Arbeitsagentur), UK (Find a Job),
Canada Job Bank (with LMIA / foreign-worker sponsorship tracking), France Travail, and EURES
via `Zenonnnnnn/gov-job-boards-eu-na-aggregator`.

Usage:
    export APIFY_TOKEN="your_apify_token"
    python examples/python/04_gov_jobs_lmia_tracker.py
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import pandas as pd
from apify_client import ApifyClient
from dotenv import load_dotenv

ACTOR_ID = "Zenonnnnnn/gov-job-boards-eu-na-aggregator"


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

    # Exact input schema for Zenonnnnnn/gov-job-boards-eu-na-aggregator
    # Tip: set onlyVisaOrLmiaSponsored=True to isolate Canada LMIA / EURES international mobility roles.
    run_input = {
        "countries": ["DE", "GB", "CA", "FR"],
        "query": "engineer",
        "location": "",
        "maxJobsPerPortal": 15,
        "onlyDirectEmployers": True,
        "onlyVisaOrLmiaSponsored": False,
        "targetSectors": [],
        "minAnnualSalaryUsd": 0,
    }

    print(f"Running {ACTOR_ID} across official portals {run_input['countries']}...")
    run = client.actor(ACTOR_ID).call(run_input=run_input)
    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())

    if not items:
        print("No matching government job postings returned.")
        return

    df = pd.DataFrame(items)
    out_dir = Path("output")
    out_dir.mkdir(exist_ok=True)
    csv_path = out_dir / "gov_jobs_direct_employers.csv"
    df.to_csv(csv_path, index=False)

    display_cols = [
        c
        for c in [
            "portalCode",
            "title",
            "employerName",
            "isDirectEmployer",
            "sector",
            "city",
            "salaryUsdApproxAnnual",
            "lmiaOrVisaEligible",
            "jobUrl",
        ]
        if c in df.columns
    ]
    print(f"\nSaved {len(df)} direct-employer government vacancies to {csv_path}\n")
    print(df[display_cols].head(15).to_string(index=False))


if __name__ == "__main__":
    main()
