"""
06_sec_xbrl_congress_trades.py
------------------------------
Pull zero-float `Decimal` reconciled SEC EDGAR XBRL financials (10-K / 10-Q with Balance Sheet
accounting identity proofs), live US House Clerk STOCK Act Congressional PTR trades, and
sum-verified SEC Form 13F-HR institutional holdings via
`Zenonnnnnn/sec-xbrl-congress-verified-financials`.

Usage:
    export APIFY_TOKEN="your_apify_token"
    python examples/python/06_sec_xbrl_congress_trades.py
"""

from __future__ import annotations

import os
import sys
from decimal import Decimal
from pathlib import Path

import pandas as pd
from apify_client import ApifyClient
from dotenv import load_dotenv

ACTOR_ID = "Zenonnnnnn/sec-xbrl-congress-verified-financials"


def get_apify_client() -> ApifyClient:
    load_dotenv()
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit(
            "Missing APIFY_TOKEN environment variable.\n"
            "Get a free token at https://console.apify.com/settings/integrations"
        )
    return ApifyClient(token)


def to_decimal(val: str | None) -> Decimal | None:
    return Decimal(val) if val is not None else None


def main() -> None:
    client = get_apify_client()

    # Exact input schema for Zenonnnnnn/sec-xbrl-congress-verified-financials
    run_input = {
        "tickers": ["AAPL", "NVDA", "MSFT"],
        "statementType": "all",
        "periods": 2,
        "includeCongressionalTrades": True,
        "congressionalYear": 2026,
        "maxCongressionalFilings": 5,
        "filterCongressByTickers": False,
        "include13fSignals": True,
        "filer13fCiks": ["0001536411"],
        "max13fHoldingsPerFiler": 5,
    }

    print(f"Running {ACTOR_ID} for tickers={run_input['tickers']} + Congress PTR + 13F...")
    run = client.actor(ACTOR_ID).call(run_input=run_input)
    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())

    out_dir = Path("output")
    out_dir.mkdir(exist_ok=True)

    xbrl_rows = []
    disclosure_rows = []

    for rec in items:
        rec_type = rec.get("recordType")
        if rec_type == "verified_financial_statement":
            inc = rec.get("incomeStatement") or {}
            bs = rec.get("balanceSheet") or {}
            cf = rec.get("cashFlowStatement") or {}
            ratios = rec.get("ratios") or {}

            # Preserve exact Decimal arithmetic (no binary float precision loss)
            revenue = to_decimal(inc.get("revenue"))
            fcf = to_decimal(cf.get("freeCashFlow"))

            xbrl_rows.append(
                {
                    "ticker": rec.get("ticker"),
                    "entityName": rec.get("entityName"),
                    "form": rec.get("form"),
                    "periodEndDate": rec.get("periodEndDate"),
                    "mathAuditStatus": rec.get("mathAuditStatus"),
                    "balanceSheetBalanced": rec.get("balanceSheetBalanced"),
                    "accountingIdentityDeltaUsd": rec.get("accountingIdentityDeltaUsd"),
                    "revenueDecimal": str(revenue) if revenue is not None else None,
                    "netIncomeDecimal": inc.get("netIncome"),
                    "freeCashFlowDecimal": str(fcf) if fcf is not None else None,
                    "totalAssetsDecimal": bs.get("totalAssets"),
                    "grossMarginPct": ratios.get("grossMarginPct"),
                    "fcfMarginPct": ratios.get("fcfMarginPct"),
                    "sourceUrl": rec.get("sourceUrl"),
                }
            )
        else:
            details = rec.get("disclosureDetails") or {}
            disclosure_rows.append(
                {
                    "recordType": rec_type,
                    "ticker": rec.get("ticker"),
                    "entityName": rec.get("entityName"),
                    "form": rec.get("form"),
                    "periodOrTxDate": rec.get("periodEndDate"),
                    "filingDate": rec.get("filingDate"),
                    "mathAuditStatus": rec.get("mathAuditStatus"),
                    "detailsJson": str(details),
                    "sourceUrl": rec.get("sourceUrl"),
                }
            )

    if xbrl_rows:
        xbrl_df = pd.DataFrame(xbrl_rows)
        xbrl_path = out_dir / "sec_xbrl_verified_statements.csv"
        xbrl_df.to_csv(xbrl_path, index=False)
        print(f"\nSaved {len(xbrl_df)} reconciled SEC XBRL statements to {xbrl_path}")
        print(
            xbrl_df[
                [
                    "ticker",
                    "form",
                    "periodEndDate",
                    "mathAuditStatus",
                    "balanceSheetBalanced",
                    "revenueDecimal",
                    "freeCashFlowDecimal",
                ]
            ].to_string(index=False)
        )

    if disclosure_rows:
        disc_df = pd.DataFrame(disclosure_rows)
        disc_path = out_dir / "congress_ptr_and_13f_disclosures.csv"
        disc_df.to_csv(disc_path, index=False)
        print(f"\nSaved {len(disc_df)} Congressional STOCK Act & 13F records to {disc_path}")
        print(
            disc_df[
                ["recordType", "ticker", "entityName", "form", "periodOrTxDate", "mathAuditStatus"]
            ]
            .head(10)
            .to_string(index=False)
        )


if __name__ == "__main__":
    main()
