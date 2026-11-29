import hashlib
import io
import json
import re
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests


# ============================================================
# PROJECT CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]

MANIFEST_PATH = BASE_DIR / "docs" / "source_manifest.json"
REFRESH_DIR = BASE_DIR / "Data" / "Refresh"

ANALYSIS_START = "2021-01"
ANALYSIS_END = "2026-10"

REPORTERS = ["BE", "CY", "DE", "IT", "LV"]
PARTNERS = ["AL", "CA", "RU", "CH", "UK"]
API_PARTNERS = PARTNERS + ["TOTAL"]

FREQUENCY = "M"
PRODUCT = "G3000"
UNIT = "MIO_M3"

EUROSTAT_API = (
    "https://ec.europa.eu/eurostat/api/"
    "dissemination/statistics/1.0/data/nrg_ti_gasm"
)

WORLD_BANK_XLSX = (
    "https://thedocs.worldbank.org/en/doc/"
    "74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/"
    "related/CMO-Historical-Data-Monthly.xlsx"
)

TIMEOUT = 180


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def sha256_bytes(content):
    return hashlib.sha256(content).hexdigest()


def sha256_file(path):
    digest = hashlib.sha256()

    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)

    return digest.hexdigest()


def load_baseline_manifest():
    return json.loads(
        MANIFEST_PATH.read_text(encoding="utf-8-sig")
    )


def verify_baseline_sources(manifest):
    print("\n--- BASELINE SOURCE INTEGRITY ---")

    for source in manifest["sources"]:
        path = BASE_DIR / source["file_path"]

        if not path.is_file():
            raise FileNotFoundError(path)

        if path.stat().st_size != source["size_bytes"]:
            raise ValueError(
                f"Baseline file size mismatch: {path.name}"
            )

        if sha256_file(path) != source["sha256"]:
            raise ValueError(
                f"Baseline checksum mismatch: {path.name}"
            )

        print(f"PASS: {path.name}")

    print("BASELINE SOURCE INTEGRITY: PASSED")


# ============================================================
# EUROSTAT API RETRIEVAL
# ============================================================

def retrieve_eurostat():

    print("\n--- EUROSTAT AUTOMATED RETRIEVAL ---")

    params = {
        "lang": "EN",
        "freq": FREQUENCY,
        "siec": PRODUCT,
        "unit": UNIT,
        "geo": REPORTERS,
        "partner": API_PARTNERS,
        "sinceTimePeriod": ANALYSIS_START,
        "untilTimePeriod": ANALYSIS_END
    }

    response = requests.get(
        EUROSTAT_API,
        params=params,
        timeout=TIMEOUT
    )

    response.raise_for_status()

    content = response.content
    dataset = response.json()

    if dataset.get("class") != "dataset":
        raise ValueError("Unexpected Eurostat response format.")

    expected_dimensions = {
        "freq": [FREQUENCY],
        "siec": [PRODUCT],
        "unit": [UNIT],
        "geo": REPORTERS,
        "partner": API_PARTNERS,
        "time": pd.period_range(
            ANALYSIS_START,
            ANALYSIS_END,
            freq="M"
        ).astype(str).tolist()
    }

    if set(dataset["id"]) != set(expected_dimensions):
        raise ValueError("Unexpected Eurostat dimensions.")

    for dimension, expected in expected_dimensions.items():

        actual = dataset["dimension"][dimension]["category"]["index"]

        actual_codes = (
            list(actual.keys())
            if isinstance(actual, dict)
            else list(actual)
        )

        if set(actual_codes) != set(expected):
            raise ValueError(
                f"Unexpected categories for {dimension}: "
                f"{actual_codes}"
            )

        print(
            f"Dimension {dimension}: "
            f"{len(actual_codes)} categories - PASS"
        )

    expected_positions = 1

    for size in dataset["size"]:
        expected_positions *= size

    values = dataset.get("value", {})

    if isinstance(values, dict):
        valid_observations = sum(
            value is not None
            for value in values.values()
        )
    else:
        valid_observations = sum(
            value is not None
            for value in values
        )

    missing_observations = (
        expected_positions - valid_observations
    )

    if valid_observations <= 0 or missing_observations < 0:
        raise ValueError("Invalid Eurostat observation counts.")

    metadata = {
        "source_id": "eurostat_natural_gas",
        "publisher": "Eurostat",
        "dataset_code": "nrg_ti_gasm",
        "dataset_label": dataset.get("label"),
        "request_url": response.url,
        "http_status": response.status_code,
        "publisher_last_updated": dataset.get("updated"),
        "retrieved_at_utc": datetime.now(
            timezone.utc
        ).isoformat(),
        "format": "JSON-stat",
        "dimensions": dataset["id"],
        "dimension_sizes": dataset["size"],
        "reporters": REPORTERS,
        "selected_partners": PARTNERS,
        "published_total_included": True,
        "frequency": FREQUENCY,
        "product_code": PRODUCT,
        "unit": UNIT,
        "first_month": ANALYSIS_START,
        "last_month": ANALYSIS_END,
        "expected_observations": expected_positions,
        "valid_observations": valid_observations,
        "missing_observations": missing_observations,
        "completeness_percentage": round(
            valid_observations / expected_positions * 100,
            2
        ),
        "status_flags_preserved": True,
        "size_bytes": len(content),
        "sha256": sha256_bytes(content)
    }

    print("HTTP status:", response.status_code)
    print("Publisher update:", dataset.get("updated"))
    print("Expected observations:", expected_positions)
    print("Valid observations:", valid_observations)
    print("Missing observations:", missing_observations)
    print("Published TOTAL included: YES")
    print("SHA-256:", metadata["sha256"])
    print("EUROSTAT RETRIEVAL: PASSED")

    return content, metadata


# ============================================================
# WORLD BANK RETRIEVAL
# ============================================================

def retrieve_world_bank():

    print("\n--- WORLD BANK AUTOMATED RETRIEVAL ---")

    response = requests.get(
        WORLD_BANK_XLSX,
        timeout=TIMEOUT
    )

    response.raise_for_status()

    content = response.content

    workbook = pd.read_excel(
        io.BytesIO(content),
        sheet_name="Monthly Prices",
        header=None
    )

    matching_cells = [
        (row, column)
        for row in range(min(15, len(workbook)))
        for column in range(workbook.shape[1])
        if str(workbook.iat[row, column]).strip()
        == "Natural gas, Europe"
    ]

    if len(matching_cells) != 1:
        raise ValueError(
            "European natural gas price column "
            "could not be uniquely identified."
        )

    header_row, price_column = matching_cells[0]

    unit_label = str(
        workbook.iat[header_row + 1, price_column]
    ).strip()

    if "mmbtu" not in unit_label.lower() or "$" not in unit_label:
        raise ValueError(
            f"Unexpected gas price unit: {unit_label}"
        )

    periods = workbook.iloc[:, 0].astype(str).str.strip()

    valid_periods = periods.str.fullmatch(
        r"\d{4}M(?:0[1-9]|1[0-2])"
    )

    price_data = pd.DataFrame({
        "month": periods[valid_periods],
        "gas_price_usd_mmbtu": pd.to_numeric(
            workbook.loc[valid_periods, price_column],
            errors="coerce"
        )
    })

    price_data["month"] = (
        price_data["month"].str.replace("M", "-", regex=False)
    )

    if price_data["month"].duplicated().any():
        raise ValueError("Duplicate World Bank monthly periods.")

    expected_months = pd.period_range(
        ANALYSIS_START,
        ANALYSIS_END,
        freq="M"
    ).astype(str).tolist()

    selected_prices = price_data[
        price_data["month"].isin(expected_months)
    ].copy()

    if set(selected_prices["month"]) != set(expected_months):
        raise ValueError("Missing World Bank monthly periods.")

    if selected_prices["gas_price_usd_mmbtu"].isna().any():
        raise ValueError("Missing gas price observations.")

    if not selected_prices["gas_price_usd_mmbtu"].gt(0).all():
        raise ValueError("Non-positive gas prices detected.")

    metadata_text = " ".join(
        workbook.iloc[:6].fillna("").astype(str)
        .to_numpy().flatten()
    )

    update_match = re.search(
        r"Updated on\s+([A-Za-z]+\s+\d{1,2},\s+\d{4})",
        metadata_text,
        flags=re.IGNORECASE
    )

    update_date = (
        update_match.group(1)
        if update_match
        else None
    )

    latest_valid_month = price_data.loc[
        price_data["gas_price_usd_mmbtu"].notna(),
        "month"
    ].max()

    metadata = {
        "source_id": "world_bank_pink_sheet",
        "publisher": "World Bank",
        "dataset_name": "Commodity Price Data - The Pink Sheet",
        "request_url": response.url,
        "http_status": response.status_code,
        "retrieved_at_utc": datetime.now(
            timezone.utc
        ).isoformat(),
        "stated_update_date": update_date,
        "http_last_modified": response.headers.get(
            "Last-Modified"
        ),
        "format": "XLSX",
        "worksheet": "Monthly Prices",
        "selected_variable": "Natural gas, Europe",
        "unit": "USD/MMBtu",
        "source_unit_label": unit_label,
        "worksheet_rows": workbook.shape[0],
        "worksheet_columns": workbook.shape[1],
        "analysis_start": ANALYSIS_START,
        "analysis_end": ANALYSIS_END,
        "latest_valid_price_month": latest_valid_month,
        "expected_observations": len(expected_months),
        "valid_observations": len(selected_prices),
        "missing_observations": 0,
        "duplicate_months": 0,
        "size_bytes": len(content),
        "sha256": sha256_bytes(content)
    }

    print("HTTP status:", response.status_code)
    print("Workbook update:", update_date)
    print("Latest valid price month:", latest_valid_month)
    print("Expected monthly prices:", len(expected_months))
    print("Valid monthly prices:", len(selected_prices))
    print("Missing prices: 0")
    print("SHA-256:", metadata["sha256"])
    print("WORLD BANK RETRIEVAL: PASSED")

    return content, metadata


# ============================================================
# MAIN REFRESH WORKFLOW
# ============================================================

def main():

    print("=" * 60)
    print("UC2 - AUTOMATED SOURCE REFRESH")
    print("=" * 60)

    started_at = datetime.now(timezone.utc)

    run_id = started_at.strftime("%Y-%m-%d_%H%M%S_UTC")

    snapshot_dir = REFRESH_DIR / run_id

    print("Refresh ID:", run_id)
    print("Analysis start:", ANALYSIS_START)
    print("Analysis end:", ANALYSIS_END)

    baseline_manifest = load_baseline_manifest()

    # Verify original cached files before retrieval.
    verify_baseline_sources(baseline_manifest)

    # Retrieve and validate both public data sources.
    eurostat_content, eurostat_metadata = retrieve_eurostat()

    world_bank_content, world_bank_metadata = (
        retrieve_world_bank()
    )

    # Create a unique directory to prevent overwriting snapshots.
    snapshot_dir.mkdir(parents=True, exist_ok=False)

    eurostat_path = snapshot_dir / "eurostat_nrg_ti_gasm.json"

    world_bank_path = (
        snapshot_dir / "CMO-Historical-Data-Monthly.xlsx"
    )

    eurostat_path.write_bytes(eurostat_content)
    world_bank_path.write_bytes(world_bank_content)

    eurostat_metadata["file_path"] = (
        eurostat_path.relative_to(BASE_DIR).as_posix()
    )

    world_bank_metadata["file_path"] = (
        world_bank_path.relative_to(BASE_DIR).as_posix()
    )

    # Verify persisted snapshots against downloaded content.
    for path, metadata in [
        (eurostat_path, eurostat_metadata),
        (world_bank_path, world_bank_metadata)
    ]:

        if path.stat().st_size != metadata["size_bytes"]:
            raise ValueError(
                f"Saved snapshot size mismatch: {path.name}"
            )

        if sha256_file(path) != metadata["sha256"]:
            raise ValueError(
                f"Saved snapshot checksum mismatch: {path.name}"
            )

        print(f"SNAPSHOT INTEGRITY PASS: {path.name}")

    # Confirm that the original cached sources remain unchanged.
    verify_baseline_sources(baseline_manifest)

    refreshed_manifest = {
        "project": "Global Trade Energy Intelligence",
        "use_case": "UC2",
        "manifest_version": "1.0.0",
        "snapshot_type": "live_refresh",
        "refresh_id": run_id,
        "refresh_started_at_utc": started_at.isoformat(),
        "refresh_completed_at_utc": datetime.now(
            timezone.utc
        ).isoformat(),
        "baseline_manifest": "docs/source_manifest.json",
        "baseline_manifest_version": baseline_manifest[
            "manifest_version"
        ],
        "analytical_scope": {
            "start_month": ANALYSIS_START,
            "end_month": ANALYSIS_END,
            "expected_months": len(
                pd.period_range(
                    ANALYSIS_START,
                    ANALYSIS_END,
                    freq="M"
                )
            ),
            "reporters": REPORTERS,
            "selected_partners": PARTNERS,
            "published_total_included": True
        },
        "sources": [
            eurostat_metadata,
            world_bank_metadata
        ],
        "validation_status": {
            "live_source_retrieval": "PASSED",
            "source_dimension_validation": "PASSED",
            "price_completeness_validation": "PASSED",
            "persistent_snapshot_caching": "PASSED",
            "refreshed_snapshot_integrity": "PASSED",
            "baseline_source_integrity": "PASSED",
            "historical_revision_comparison": "PENDING",
            "detailed_missing_observation_analysis": "PENDING",
            "refreshed_analytical_mart": "PENDING"
        }
    }

    refreshed_manifest_path = (
        snapshot_dir / "source_manifest.json"
    )

    refreshed_manifest_path.write_text(
        json.dumps(
            refreshed_manifest,
            indent=2,
            ensure_ascii=False
        ) + "\n",
        encoding="utf-8"
    )

    print("\n" + "=" * 60)
    print("REFRESH SUMMARY")
    print("=" * 60)

    print("Snapshot directory:", snapshot_dir)
    print("Eurostat snapshot:", eurostat_path.name)
    print("World Bank snapshot:", world_bank_path.name)
    print("Refresh manifest:", refreshed_manifest_path.name)
    print("Sources retrieved and cached: 2/2")
    print("Original cached sources: UNCHANGED")
    print("Original analytical outputs: NOT MODIFIED")
    print("Historical revision comparison: PENDING")
    print("Refreshed analytical mart: PENDING")
    print("FINAL SOURCE REFRESH: PASSED")


if __name__ == "__main__":
    try:
        main()

    except Exception as error:
        print("\nFINAL SOURCE REFRESH: FAILED")
        print("Error:", error)
        raise SystemExit(1)
