#!/usr/bin/env python3
"""
Lead Enrichment — Enrich a CSV of business leads with ABN and location data.

Usage:
    python lead_enrichment.py --input leads.csv --output enriched.csv

Input CSV columns: business_name, suburb, state
Output adds: abn, entity_type, status, postcode, industry_code
"""

import argparse
import csv
import json
import sys
import time
from pathlib import Path

# In production, import from abn_lookup
# from abn_lookup import search_by_name


def enrich_lead(business_name: str, suburb: str = "", state: str = "") -> dict:
    """
    Enrich a single lead. In production, this would:
    1. Search ABR by name + state
    2. Match the best result
    3. Pull ABN details
    4. Look up ANZSIC industry code
    5. Geocode the suburb

    This demo returns a placeholder structure.
    """
    return {
        "business_name": business_name,
        "suburb": suburb,
        "state": state,
        "abn": "DEMO_MODE",
        "entity_type": "Australian Private Company",
        "abn_status": "Active",
        "postcode": "",
        "industry_code": "",
        "note": "Set ABR_GUID env var for live lookups",
    }


def process_csv(input_path: str, output_path: str):
    """Read input CSV, enrich each row, write output."""
    input_file = Path(input_path)
    if not input_file.exists():
        print(f"❌ File not found: {input_path}")
        sys.exit(1)

    results = []
    with open(input_file, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row.get("business_name", "")
            suburb = row.get("suburb", "")
            state = row.get("state", "")

            print(f"🔍 Enriching: {name} ({suburb}, {state})")
            enriched = enrich_lead(name, suburb, state)
            results.append(enriched)
            time.sleep(0.5)  # Rate limiting

    # Write output
    if results:
        fieldnames = results[0].keys()
        with open(output_path, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(results)
        print(f"\n✅ Enriched {len(results)} leads → {output_path}")
    else:
        print("⚠️  No leads found in input file")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Enrich business leads with AU data")
    parser.add_argument("--input", required=True, help="Input CSV file")
    parser.add_argument("--output", default="enriched.csv", help="Output CSV file")
    args = parser.parse_args()

    process_csv(args.input, args.output)
