#!/usr/bin/env python3
"""
Suburb Lookup — Search Australian suburbs by name or postcode.

Usage:
    python suburb_lookup.py --suburb "Bondi"
    python suburb_lookup.py --postcode 2026
    python suburb_lookup.py --state NSW --limit 10
"""

import argparse
import csv
import json
from pathlib import Path

DATA_FILE = Path(__file__).parent.parent / "data" / "au_suburbs.csv"


def load_suburbs() -> list[dict]:
    """Load suburb data from CSV."""
    if not DATA_FILE.exists():
        print(f"⚠️  Data file not found: {DATA_FILE}")
        print("   Download or generate au_suburbs.csv — see README.")
        return []

    suburbs = []
    with open(DATA_FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            suburbs.append(row)
    return suburbs


def find_suburb(name: str = "", postcode: str = "", state: str = "", limit: int = 20) -> list[dict]:
    """Search suburbs by name, postcode, or state."""
    suburbs = load_suburbs()
    results = []

    for s in suburbs:
        if name and name.lower() not in s.get("suburb", "").lower():
            continue
        if postcode and s.get("postcode") != postcode:
            continue
        if state and s.get("state", "").upper() != state.upper():
            continue
        results.append(s)
        if len(results) >= limit:
            break

    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Australian Suburb Lookup")
    parser.add_argument("--suburb", help="Suburb name (partial match)")
    parser.add_argument("--postcode", help="Postcode")
    parser.add_argument("--state", help="State (NSW, VIC, QLD, etc.)")
    parser.add_argument("--limit", type=int, default=20)
    args = parser.parse_args()

    results = find_suburb(
        name=args.suburb or "",
        postcode=args.postcode or "",
        state=args.state or "",
        limit=args.limit,
    )

    print(json.dumps(results, indent=2))
    print(f"\n📍 Found {len(results)} suburb(s)")
