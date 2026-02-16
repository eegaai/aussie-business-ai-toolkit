#!/usr/bin/env python3
"""
ABN Lookup — Validate and retrieve Australian Business Number details.
Uses the Australian Business Register (ABR) API.

Usage:
    python abn_lookup.py --abn 51824753556
    python abn_lookup.py --name "Example Pty Ltd" --state NSW

Get a free API GUID at: https://abr.business.gov.au/Tools/WebServices
"""

import argparse
import json
import os
import re
import sys
from urllib.parse import quote_plus
from urllib.request import urlopen

ABR_GUID = os.environ.get("ABR_GUID", "YOUR_ABR_GUID_HERE")
ABR_BASE = "https://abr.business.gov.au/abrxmlsearch/AbrXmlSearch.asmx"


def validate_abn(abn: str) -> bool:
    """Validate an ABN using the official weighting algorithm."""
    abn = re.sub(r"\s", "", abn)
    if len(abn) != 11 or not abn.isdigit():
        return False
    weights = [10, 1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    digits = [int(d) for d in abn]
    digits[0] -= 1  # Subtract 1 from first digit
    total = sum(d * w for d, w in zip(digits, weights))
    return total % 89 == 0


def lookup_abn(abn: str) -> dict:
    """Look up an ABN via the ABR API. Returns business details."""
    abn = re.sub(r"\s", "", abn)
    if not validate_abn(abn):
        return {"error": f"Invalid ABN: {abn}"}

    url = f"{ABR_BASE}/ABRSearchByABN?searchString={abn}&includeHistoricalDetails=N&authenticationGuid={ABR_GUID}"

    try:
        # Note: Production code should use proper XML parsing.
        # This is a simplified demo that returns the raw response.
        response = urlopen(url, timeout=10)
        data = response.read().decode("utf-8")

        # Basic extraction (demo — use xml.etree in production)
        result = {
            "abn": abn,
            "raw_response": data[:500] + "..." if len(data) > 500 else data,
            "note": "Parse XML response for full details. See ABR API docs.",
        }
        return result
    except Exception as e:
        return {"error": str(e), "abn": abn}


def search_by_name(name: str, state: str = "") -> dict:
    """Search ABR by business name."""
    encoded = quote_plus(name)
    state_filter = f"&searchState={state}" if state else ""
    url = f"{ABR_BASE}/ABRSearchByNameSimpleProtocol?name={encoded}&postcode=&legalName=Y&tradingName=Y&NSW=Y&SA=Y&ACT=Y&VIC=Y&WA=Y&NT=Y&QLD=Y&TAS=Y{state_filter}&authenticationGuid={ABR_GUID}"

    try:
        response = urlopen(url, timeout=10)
        data = response.read().decode("utf-8")
        return {"query": name, "results_preview": data[:1000]}
    except Exception as e:
        return {"error": str(e)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Australian Business Number Lookup")
    parser.add_argument("--abn", help="ABN to look up")
    parser.add_argument("--name", help="Business name to search")
    parser.add_argument("--state", help="State filter (NSW, VIC, QLD, etc.)", default="")
    parser.add_argument("--validate", help="Just validate an ABN (no API call)", action="store_true")
    args = parser.parse_args()

    if args.abn:
        if args.validate:
            valid = validate_abn(args.abn)
            print(f"ABN {args.abn} is {'✅ valid' if valid else '❌ invalid'}")
        else:
            result = lookup_abn(args.abn)
            print(json.dumps(result, indent=2))
    elif args.name:
        result = search_by_name(args.name, args.state)
        print(json.dumps(result, indent=2))
    else:
        parser.print_help()
