
import argparse
import hashlib
import io
import json
import re
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests


BASE_DIR = Path(__file__).resolve().parents[1]
MANIFEST_PATH = BASE_DIR / "docs" / "source_manifest.json"

WORLD_BANK_XLSX = (
    "https://thedocs.worldbank.org/en/doc/"
    "74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/"
    "related/CMO-Historical-Data-Monthly.xlsx"
)


def probe_eurostat(source):
    print("\n--- EUROSTAT SOURCE PROBE ---")

    params = {
        "lang": "EN",
        "freq": source["frequency"],
        "siec": source["product_code"],
        "unit": source["unit"],
        "geo": source["reporters"],
        "partner": source["partners"],
        "lastTimePeriod": 12
    }

    response = requests.get(
        source["api_url"],
        params=params,
        timeout=120
    )
    response.raise_for_status()

    data = response.json()

    if data.get("class") != "dataset":
        raise ValueError("Unexpected Eurostat response")

    months = data["dimension"]["time"]["category"]["index"]
    values = data.get("value", {})

    valid_count = sum(
        value is not None
        for value in (
            values.values() if isinstance(values, dict)
            else values
        )
    )

    if not months or valid_count == 0:
        raise ValueError("No usable Eurostat observations")

    latest_month = max(months)

    print("HTTP status:", response.status_code)
    print("Dataset:", data.get("label"))
    print("Publisher:", data.get("source"))
    print("Last updated:", data.get("updated", "Unavailable"))
    print("Dimensions:", data["id"])
    print("Dimension sizes:", data["size"])
    print("Earliest returned period:", min(months))
    print("Latest returned period:", latest_month)
    print("Valid observations:", valid_count)
    print("Cached latest column:", source["last_month_column"])
    print("Newer period returned:",
          latest_month > source["last_month_column"])
    print("Response SHA-256:",
          hashlib.sha256(response.content).hexdigest())
    print("Request URL:", response.url)
    print("EUROSTAT PROBE: PASSED")


def probe_world_bank(source):
    print("\n--- WORLD BANK SOURCE PROBE ---")

    page = requests.get(source["source_url"], timeout=120)
    page.raise_for_status()

    print("Source page HTTP status:", page.status_code)

    response = requests.get(
        WORLD_BANK_XLSX,
        timeout=120
    )
    response.raise_for_status()

    data = pd.read_excel(
        io.BytesIO(response.content),
        sheet_name=source["worksheet"],
        header=None
    )

    price_columns = [
        col for col in data.columns
        if data[col].astype(str).str.strip()
        .eq(source["selected_variable"]).any()
    ]

    if len(price_columns) != 1:
        raise ValueError("Gas price column not uniquely identified")

    periods = data.iloc[:, 0].astype(str).str.strip()
    prices = pd.to_numeric(
        data[price_columns[0]],
        errors="coerce"
    )

    valid = periods.str.fullmatch(r"\d{4}M(0[1-9]|1[0-2])")
    valid = valid & prices.notna()

    if not valid.any():
        raise ValueError("No valid monthly gas prices")

    latest_period = periods[valid].max()
    latest_month = latest_period.replace("M", "-")

    metadata = " ".join(
        data.iloc[:6].fillna("").astype(str)
        .to_numpy().flatten()
    )

    update_match = re.search(
        r"Updated on\s+([A-Za-z]+\s+\d{1,2},\s+\d{4})",
        metadata,
        flags=re.IGNORECASE
    )

    print("Workbook HTTP status:", response.status_code)
    print("Workbook URL:", response.url)
    print("Workbook dimensions:", data.shape)
    print("Workbook update date:",
          update_match.group(1) if update_match else "Unavailable")
    print("HTTP Last-Modified:",
          response.headers.get("Last-Modified", "Unavailable"))
    print("Latest valid gas price month:", latest_month)
    print("Cached latest month:", source["last_month"])
    print("Newer valid price month available:",
          latest_month > source["last_month"])
    print("Workbook size:", len(response.content))
    print("Workbook SHA-256:",
          hashlib.sha256(response.content).hexdigest())
    print("WORLD BANK PROBE: PASSED")


def main():
    parser = argparse.ArgumentParser(
        description="UC2 public data source probe"
    )
    parser.add_argument("--case", required=True, choices=["UC2"])
    args = parser.parse_args()

    print("=" * 60)
    print(args.case, "- LIVE PUBLIC DATA SOURCE PROBE")
    print("Probe timestamp (UTC):",
          datetime.now(timezone.utc).isoformat())
    print("=" * 60)

    with MANIFEST_PATH.open(encoding="utf-8-sig") as file:
        manifest = json.load(file)

    sources = {
        item["source_id"]: item
        for item in manifest["sources"]
    }

    checks = [
        ("Eurostat", probe_eurostat,
         sources["eurostat_natural_gas"]),
        ("World Bank", probe_world_bank,
         sources["world_bank_pink_sheet"])
    ]

    passed = 0

    for name, function, source in checks:
        try:
            function(source)
            passed += 1
        except Exception as error:
            print(f"{name} PROBE: FAILED")
            print("Error:", error)

    print("\n" + "=" * 60)
    print(f"Sources accessible and validated: {passed}/2")
    print("Cached source files: NOT MODIFIED")

    if passed == 2:
        print("FINAL LIVE SOURCE PROBE: PASSED")
        return 0

    print("FINAL LIVE SOURCE PROBE: FAILED")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
