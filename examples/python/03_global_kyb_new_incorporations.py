"""
03_global_kyb_new_incorporations.py
-----------------------------------
Verify corporate entities, resolve GLEIF LEI direct/ultimate parent ownership trees,
live-validate EU VAT IDs via European Commission VIES, and pull newly incorporated
companies across official registries via `Zenonnnnnn/global-kyb-new-incorporations-api`.

Usage:
    export APIFY_TOKEN="your_apify_token"
    python examples/python/03_global_kyb_new_incorporations.py
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import pandas as pd
from apify_client import ApifyClient
from dotenv import load_dotenv

ACTOR_ID = "Zenonnnnnn/global-kyb-new-incorporations-api"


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

    # 1. KYB Entity Verification + GLEIF Ownership Tree + EC VIES EU VAT Validation
    kyb_input = {
        "mode": "kyb_search",
        "queries": ["TotalEnergies SE", "Equinor ASA", "Danone"],
        "jurisdictions": ["GLOBAL_LEI", "FR", "NO", "EU_VIES"],
        "resolveOwnershipTree": True,
        "validateEuVatVies": True,
        "maxResults": 15,
    }

    print(f"Running {ACTOR_ID} (mode=kyb_search)...")
    kyb_run = client.actor(ACTOR_ID).call(run_input=kyb_input)
    kyb_items = list(client.dataset(kyb_run["defaultDatasetId"]).iterate_items())

    # 2. Newly Incorporated Companies Lead Feed (last 7 days across France BODACC, Norway Brreg, SEC Form D)
    inc_input = {
        "mode": "new_incorporations",
        "queries": [],
        "jurisdictions": ["FR_BODACC", "NO", "US_SEC"],
        "incorporatedWithinDays": 7,
        "maxResults": 15,
    }

    print(f"Running {ACTOR_ID} (mode=new_incorporations)...")
    inc_run = client.actor(ACTOR_ID).call(run_input=inc_input)
    inc_items = list(client.dataset(inc_run["defaultDatasetId"]).iterate_items())

    combined = []
    for rec in kyb_items + inc_items:
        tree = rec.get("ownershipTree") or {}
        ult_parent = (tree.get("ultimateParent") or {}).get("legalName")
        vies = rec.get("viesValidation") or {}
        combined.append(
            {
                "recordType": rec.get("recordType"),
                "jurisdiction": rec.get("jurisdiction"),
                "sourceRegistry": rec.get("sourceRegistry"),
                "legalName": rec.get("legalName"),
                "primaryIdentifierType": rec.get("primaryIdentifierType"),
                "primaryIdentifier": rec.get("primaryIdentifier"),
                "identifierChecksumValid": rec.get("identifierChecksumValid"),
                "derivedEuVatId": rec.get("derivedEuVatId"),
                "viesValid": vies.get("isValid"),
                "entityStatus": rec.get("entityStatus"),
                "incorporationDate": rec.get("incorporationDate"),
                "ultimateParent": ult_parent,
                "registryUrl": rec.get("registryUrl"),
            }
        )

    df = pd.DataFrame(combined)
    out_dir = Path("output")
    out_dir.mkdir(exist_ok=True)
    csv_path = out_dir / "kyb_and_new_incorporations.csv"
    df.to_csv(csv_path, index=False)

    print(f"\nSaved {len(df)} verified KYB & new incorporation records to {csv_path}\n")
    if not df.empty:
        print(
            df[
                [
                    "recordType",
                    "jurisdiction",
                    "legalName",
                    "primaryIdentifier",
                    "identifierChecksumValid",
                    "entityStatus",
                    "ultimateParent",
                ]
            ].to_string(index=False)
        )


if __name__ == "__main__":
    main()
