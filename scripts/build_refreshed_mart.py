import argparse
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np
import pandas as pd


# ============================================================
# PROJECT CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]

BASELINE_DIR = (
    BASE_DIR / "Data" / "Processed" / "Reproducible Pipeline"
)

BASELINE_MANIFEST = BASE_DIR / "docs" / "source_manifest.json"

REPORTERS = ["BE", "CY", "DE", "IT", "LV"]
PARTNERS = ["AL", "CA", "RU", "CH", "UK"]

ANALYSIS_START = "2021-01"
BASELINE_END = "2026-09"
ANALYSIS_END = "2026-10"

TOLERANCE = 1e-8


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def sha256_file(path):
    digest = hashlib.sha256()

    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)

    return digest.hexdigest()


def read_json(path):
    return json.loads(
        path.read_text(encoding="utf-8-sig")
    )


def export_csv(data, path):
    data.to_csv(
        path,
        index=False,
        encoding="utf-8-sig"
    )

    print(f"EXPORTED: {path.name} | Rows: {len(data)}")


def verify_sources(manifest):

    for source in manifest["sources"]:

        path = BASE_DIR / source["file_path"]

        assert path.is_file(), f"Missing source: {path}"

        assert path.stat().st_size == source["size_bytes"], (
            f"Size mismatch: {path.name}"
        )

        assert sha256_file(path) == source["sha256"], (
            f"Checksum mismatch: {path.name}"
        )

        print(f"SOURCE INTEGRITY PASS: {path.name}")


# ============================================================
# DECODE EUROSTAT JSON-STAT
# ============================================================

def decode_eurostat(path):

    dataset = read_json(path)

    dimensions = dataset["id"]
    sizes = dataset["size"]

    categories = []

    for dimension, size in zip(dimensions, sizes):

        index = dataset["dimension"][dimension]["category"]["index"]

        if isinstance(index, dict):

            assert sorted(index.values()) == list(range(size))

            codes = sorted(index, key=index.get)

        else:
            codes = list(index)

        assert len(codes) == size

        categories.append(codes)

    values = dataset.get("value", {})
    statuses = dataset.get("status", {})

    expected_positions = int(np.prod(sizes))

    def get_position(container, position):

        if isinstance(container, dict):
            return container.get(str(position))

        if isinstance(container, list):
            return container[position]

        return None

    for container in [values, statuses]:

        if isinstance(container, dict):

            assert all(
                0 <= int(key) < expected_positions
                for key in container
            )

        elif isinstance(container, list):

            assert len(container) == expected_positions

    records = []

    for position, combination in enumerate(
        itertools.product(*categories)
    ):

        record = dict(zip(dimensions, combination))

        record["import_quantity"] = get_position(
            values, position
        )

        record["status_flag"] = get_position(
            statuses, position
        )

        records.append(record)

    data = pd.DataFrame(records)

    data = data.rename(
        columns={"geo": "reporter", "time": "month"}
    )

    data["month"] = pd.to_datetime(
        data["month"],
        format="%Y-%m"
    )

    data["import_quantity"] = pd.to_numeric(
        data["import_quantity"],
        errors="raise"
    )

    data = data.sort_values(
        ["reporter", "partner", "month"]
    ).reset_index(drop=True)

    assert len(data) == expected_positions

    assert not data.duplicated(
        ["reporter", "partner", "month"]
    ).any()

    assert set(data["reporter"]) == set(REPORTERS)

    assert set(data["partner"]) == set(PARTNERS + ["TOTAL"])

    assert set(data["freq"]) == {"M"}
    assert set(data["siec"]) == {"G3000"}
    assert set(data["unit"]) == {"MIO_M3"}

    assert data["import_quantity"].dropna().ge(0).all()

    print("\n--- EUROSTAT DECODING ---")
    print("Decoded positions:", len(data))
    print("Valid observations:", data["import_quantity"].count())
    print("Missing observations:", data["import_quantity"].isna().sum())
    print("Zero observations:", data["import_quantity"].eq(0).sum())
    print("Flagged observations:", data["status_flag"].notna().sum())
    print("JSON-STAT DECODING: PASSED")

    return data


# ============================================================
# EXTRACT WORLD BANK GAS PRICES
# ============================================================

def load_prices(path, end_month):

    workbook = pd.read_excel(
        path,
        sheet_name="Monthly Prices",
        header=None
    )

    matches = [
        (row, column)
        for row in range(min(15, len(workbook)))
        for column in range(workbook.shape[1])
        if str(workbook.iat[row, column]).strip()
        == "Natural gas, Europe"
    ]

    assert len(matches) == 1, (
        "European gas price column not uniquely identified."
    )

    header_row, price_column = matches[0]

    unit = str(
        workbook.iat[header_row + 1, price_column]
    ).lower()

    assert "mmbtu" in unit and "$" in unit

    periods = workbook.iloc[:, 0].astype(str).str.strip()

    valid_periods = periods.str.fullmatch(
        r"\d{4}M(?:0[1-9]|1[0-2])"
    )

    prices = pd.DataFrame({
        "month": pd.to_datetime(
            periods[valid_periods],
            format="%YM%m"
        ),
        "gas_price_usd_mmbtu": pd.to_numeric(
            workbook.loc[valid_periods, price_column],
            errors="coerce"
        )
    })

    prices = prices[
        prices["month"].between(
            pd.Timestamp(ANALYSIS_START),
            pd.Timestamp(end_month)
        )
    ].copy()

    prices = prices.sort_values(
        "month"
    ).reset_index(drop=True)

    expected_months = pd.date_range(
        ANALYSIS_START,
        end_month,
        freq="MS"
    )

    assert prices["month"].is_unique

    assert set(prices["month"]) == set(expected_months)

    assert prices["gas_price_usd_mmbtu"].notna().all()

    assert prices["gas_price_usd_mmbtu"].gt(0).all()

    return prices


# ============================================================
# LOAD BASELINE EUROSTAT OBSERVATIONS
# ============================================================

def load_baseline_eurostat(path):

    raw = pd.read_csv(
        path,
        sep="\t",
        dtype=str
    )

    metadata = raw.iloc[:, 0].str.split(
        ",",
        expand=True
    )

    assert metadata.shape[1] == 5

    metadata.columns = [
        "freq", "siec", "partner", "unit", "reporter"
    ]

    data = pd.concat(
        [metadata, raw.iloc[:, 1:]],
        axis=1
    )

    data.columns = [
        str(column).strip()
        for column in data.columns
    ]

    data = data[
        data["freq"].eq("M")
        & data["siec"].eq("G3000")
        & data["unit"].eq("MIO_M3")
        & data["reporter"].isin(REPORTERS)
        & data["partner"].isin(PARTNERS + ["TOTAL"])
    ].copy()

    months = pd.period_range(
        ANALYSIS_START,
        BASELINE_END,
        freq="M"
    ).astype(str).tolist()

    data = data.melt(
        id_vars=[
            "freq", "siec", "partner", "unit", "reporter"
        ],
        value_vars=months,
        var_name="month",
        value_name="raw_import_quantity"
    )

    # Match the original notebook's numeric extraction.
    data["import_quantity"] = pd.to_numeric(
        data["raw_import_quantity"]
        .astype(str)
        .str.extract(
            r"^\s*([-+]?(?:\d+(?:\.\d*)?|\.\d+))",
            expand=False
        ),
        errors="coerce"
    )

    data["status_flag"] = (
        data["raw_import_quantity"]
        .astype(str)
        .str.extract(
            r"\s+([A-Za-z]+)\s*$",
            expand=False
        )
    )

    data["month"] = pd.to_datetime(
        data["month"],
        format="%Y-%m"
    )

    assert not data.duplicated(
        ["reporter", "partner", "month"]
    ).any()

    assert len(data) == len(months) * len(REPORTERS) * 6

    return data


# ============================================================
# HISTORICAL REVISION COMPARISON
# ============================================================

def compare_history(
    baseline,
    refreshed,
    keys,
    value_column,
    compare_flags=False
):

    refreshed_history = refreshed[
        refreshed["month"] <= pd.Timestamp(BASELINE_END)
    ].copy()

    columns = keys + [value_column]

    if compare_flags:
        columns += ["status_flag"]

    comparison = baseline[columns].merge(
        refreshed_history[columns],
        on=keys,
        how="outer",
        suffixes=("_baseline", "_refreshed"),
        validate="one_to_one",
        indicator=True
    )

    assert comparison["_merge"].eq("both").all(), (
        "Historical observation keys do not match."
    )

    old = comparison[f"{value_column}_baseline"]
    new = comparison[f"{value_column}_refreshed"]

    comparison["revision_type"] = "unchanged"

    comparison.loc[
        old.isna() & new.notna(),
        "revision_type"
    ] = "missing_to_available"

    comparison.loc[
        old.notna() & new.isna(),
        "revision_type"
    ] = "available_to_missing"

    comparison.loc[
        old.isna() & new.isna(),
        "revision_type"
    ] = "both_missing"

    comparison["difference"] = new - old

    changed = (
        old.notna()
        & new.notna()
        & comparison["difference"].abs().gt(TOLERANCE)
    )

    comparison.loc[
        changed,
        "revision_type"
    ] = "numeric_revision"

    if compare_flags:

        comparison["status_changed"] = (
            comparison["status_flag_baseline"].fillna("")
            != comparison["status_flag_refreshed"].fillna("")
        )

    comparison = comparison.drop(columns="_merge")

    print("\nHistorical comparison:", value_column)

    print(
        comparison["revision_type"]
        .value_counts()
        .to_string()
    )

    return comparison


# ============================================================
# BUILD REFRESHED ANALYTICAL MART
# ============================================================

def build_mart(imports, prices, end_month):

    selected = imports[
        imports["partner"].isin(PARTNERS)
    ].copy()

    totals = imports[
        imports["partner"].eq("TOTAL")
    ][
        ["reporter", "month", "import_quantity"]
    ].rename(
        columns={"import_quantity": "total_import_quantity"}
    )

    mart = selected.pivot(
        index=["reporter", "month"],
        columns="partner",
        values="import_quantity"
    ).reindex(
        columns=PARTNERS
    ).reset_index()

    mart.columns.name = None

    mart = mart.sort_values(
        ["reporter", "month"]
    ).reset_index(drop=True)

    # Preserve the original five-partner completeness rule.
    mart["selected_partner_total"] = (
        mart[PARTNERS].sum(
            axis=1,
            min_count=len(PARTNERS)
        )
    )

    valid_share = (
        mart["selected_partner_total"].notna()
        & mart["selected_partner_total"].gt(0)
    )

    share_columns = []

    for partner in PARTNERS:

        share_column = f"{partner}_share"

        share_columns.append(share_column)

        mart[share_column] = np.nan

        mart.loc[valid_share, share_column] = (
            mart.loc[valid_share, partner]
            / mart.loc[
                valid_share,
                "selected_partner_total"
            ]
        ) * 100

    # HHI is calculated within the five selected partners.
    mart["HHI"] = np.nan

    mart.loc[valid_share, "HHI"] = (
        mart.loc[valid_share, share_columns]
        .div(100)
        .pow(2)
        .sum(axis=1)
        * 10000
    )

    mart["top_partner"] = pd.NA

    mart["top_partner_share_pct"] = np.nan

    mart.loc[valid_share, "top_partner"] = (
        mart.loc[valid_share, PARTNERS]
        .idxmax(axis=1)
    )

    mart.loc[valid_share, "top_partner_share_pct"] = (
        mart.loc[valid_share, share_columns]
        .max(axis=1)
    )

    # Calculate 12-month changes using complete monthly keys.
    change_columns = []

    for partner in PARTNERS:

        change_column = f"{partner}_share_change_12m"

        change_columns.append(change_column)

        mart[change_column] = (
            mart.groupby("reporter")[f"{partner}_share"]
            .diff(12)
        )

    # Merge monthly European natural gas prices.
    mart = mart.merge(
        prices,
        on="month",
        how="left",
        validate="many_to_one"
    )

    mart["available_partners"] = (
        mart[PARTNERS].notna().sum(axis=1)
    )

    # Merge independently published TOTAL imports.
    mart = mart.merge(
        totals,
        on=["reporter", "month"],
        how="left",
        validate="one_to_one"
    )

    mart["coverage_pct"] = np.nan

    valid_coverage = (
        mart["selected_partner_total"].notna()
        & mart["total_import_quantity"].notna()
        & mart["total_import_quantity"].gt(0)
    )

    mart.loc[valid_coverage, "coverage_pct"] = (
        mart.loc[
            valid_coverage,
            "selected_partner_total"
        ]
        / mart.loc[
            valid_coverage,
            "total_import_quantity"
        ]
    ) * 100

    # Dynamic data quality tests.
    expected_months = pd.date_range(
        ANALYSIS_START,
        end_month,
        freq="MS"
    )

    expected_rows = len(expected_months) * len(REPORTERS)

    assert len(mart) == expected_rows

    assert not mart.duplicated(
        ["reporter", "month"]
    ).any()

    assert set(mart["reporter"]) == set(REPORTERS)

    for reporter in REPORTERS:

        actual_months = mart.loc[
            mart["reporter"].eq(reporter),
            "month"
        ]

        assert set(actual_months) == set(expected_months)

    assert mart["gas_price_usd_mmbtu"].notna().all()

    assert mart["gas_price_usd_mmbtu"].gt(0).all()

    assert np.allclose(
        mart.loc[valid_share, share_columns].sum(axis=1),
        100,
        rtol=0,
        atol=TOLERANCE
    )

    assert mart["HHI"].dropna().between(
        0,
        10000 + TOLERANCE
    ).all()

    assert mart["coverage_pct"].dropna().between(
        0,
        100 + TOLERANCE
    ).all()

    expected_missing_hhi = (
        mart["selected_partner_total"].isna()
        | mart["selected_partner_total"].eq(0)
    )

    assert mart["HHI"].isna().equals(
        expected_missing_hhi
    )

    complete_changes = mart[
        change_columns
    ].notna().all(axis=1)

    assert np.allclose(
        mart.loc[
            complete_changes,
            change_columns
        ].sum(axis=1),
        0,
        rtol=0,
        atol=TOLERANCE
    )

    # New refresh-specific quality tests.
    assert mart.loc[
        mart["available_partners"].lt(len(PARTNERS)),
        "selected_partner_total"
    ].isna().all()

    assert mart.loc[
        mart["total_import_quantity"].isna(),
        "coverage_pct"
    ].isna().all()

    assert np.allclose(
        mart.loc[valid_share, "top_partner_share_pct"],
        mart.loc[valid_share, share_columns].max(axis=1),
        rtol=0,
        atol=TOLERANCE
    )

    print("\n--- ANALYTICAL MART VALIDATION ---")
    print("Expected rows:", expected_rows)
    print("Actual rows:", len(mart))
    print("Columns:", len(mart.columns))
    print("Duplicate keys: 0")
    print("Complete monthly keys: PASS")
    print("Partner share totals: PASS")
    print("HHI bounds: PASS")
    print("Coverage bounds: PASS")
    print("12-month share changes: PASS")
    print("Missing-value propagation: PASS")
    print("Top-partner validation: PASS")
    print("Gas price completeness: PASS")

    return mart


# ============================================================
# VERIFY BASELINE METHODOLOGY
# ============================================================

def verify_baseline_mart(rebuilt):

    reference_path = (
        BASELINE_DIR / "uc2_analysis_validated.csv"
    )

    reference = pd.read_csv(reference_path)

    reference["month"] = pd.to_datetime(
        reference["month"]
    )

    keys = ["reporter", "month"]

    reference = reference.sort_values(
        keys
    ).reset_index(drop=True)

    rebuilt = rebuilt.sort_values(
        keys
    ).reset_index(drop=True)

    assert set(reference.columns) == set(rebuilt.columns), (
        "Rebuilt baseline column names differ."
    )

    rebuilt = rebuilt[reference.columns]

    pd.testing.assert_frame_equal(
        reference,
        rebuilt,
        check_dtype=False,
        check_exact=False,
        rtol=0,
        atol=TOLERANCE
    )

    print("\nBASELINE METHODOLOGY RECONCILIATION: PASSED")

    return reference.columns.tolist()


# ============================================================
# LARGEST EXPOSURE SHIFT
# ============================================================

def build_exposure_summary(mart):

    change_columns = [
        f"{partner}_share_change_12m"
        for partner in PARTNERS
    ]

    records = []

    for reporter in REPORTERS:

        data = mart[
            mart["reporter"].eq(reporter)
        ]

        changes = data[
            ["month"] + change_columns
        ].melt(
            id_vars="month",
            var_name="partner",
            value_name="share_change_12m"
        )

        changes["partner"] = changes[
            "partner"
        ].str.replace(
            "_share_change_12m",
            "",
            regex=False
        )

        changes = changes.dropna(
            subset=["share_change_12m"]
        )

        if changes.empty:
            continue

        largest = changes.loc[
            changes["share_change_12m"].abs().idxmax()
        ]

        records.append({
            "reporter": reporter,
            "month": largest["month"],
            "partner": largest["partner"],
            "share_change_12m": largest["share_change_12m"],
            "absolute_change": abs(
                largest["share_change_12m"]
            )
        })

    return pd.DataFrame(records)


# ============================================================
# MAIN WORKFLOW
# ============================================================

def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--snapshot",
        required=True,
        help="Timestamped refresh directory"
    )

    args = parser.parse_args()

    snapshot_dir = (
        BASE_DIR / "Data" / "Refresh" / args.snapshot
    ).resolve()

    assert snapshot_dir.parent == (
        BASE_DIR / "Data" / "Refresh"
    ).resolve()

    assert snapshot_dir.is_dir()

    output_dir = snapshot_dir / "Processed"

    print("=" * 60)
    print("UC2 - REFRESHED ANALYTICAL MART")
    print("=" * 60)

    baseline_manifest = read_json(BASELINE_MANIFEST)

    refresh_manifest = read_json(
        snapshot_dir / "source_manifest.json"
    )

    # Protect original and refreshed source integrity.
    verify_sources(baseline_manifest)
    verify_sources(refresh_manifest)

    baseline_sources = {
        source["source_id"]: BASE_DIR / source["file_path"]
        for source in baseline_manifest["sources"]
    }

    refresh_sources = {
        source["source_id"]: BASE_DIR / source["file_path"]
        for source in refresh_manifest["sources"]
    }

    # Record baseline output hashes before processing.
    baseline_hashes = {
        path: sha256_file(path)
        for path in BASELINE_DIR.iterdir()
        if path.is_file()
    }

    refreshed_imports = decode_eurostat(
        refresh_sources["eurostat_natural_gas"]
    )

    refreshed_prices = load_prices(
        refresh_sources["world_bank_pink_sheet"],
        ANALYSIS_END
    )

    baseline_imports = load_baseline_eurostat(
        baseline_sources["eurostat_natural_gas"]
    )

    baseline_prices = load_prices(
        baseline_sources["world_bank_pink_sheet"],
        BASELINE_END
    )

    # Confirm that the new implementation reproduces
    # the existing validated analytical methodology.
    rebuilt_baseline = build_mart(
        baseline_imports,
        baseline_prices,
        BASELINE_END
    )

    reference_columns = verify_baseline_mart(
        rebuilt_baseline
    )

    # Compare overlapping historical source observations.
    import_comparison = compare_history(
        baseline_imports,
        refreshed_imports,
        ["reporter", "partner", "month"],
        "import_quantity",
        compare_flags=True
    )

    price_comparison = compare_history(
        baseline_prices,
        refreshed_prices,
        ["month"],
        "gas_price_usd_mmbtu"
    )

    # Build the extended analytical dataset.
    mart = build_mart(
        refreshed_imports,
        refreshed_prices,
        ANALYSIS_END
    )

    mart = mart[reference_columns]

    missing = refreshed_imports[
        refreshed_imports["import_quantity"].isna()
    ].copy()

    flagged = refreshed_imports[
        refreshed_imports["status_flag"].notna()
    ].copy()

    october_actuals = refreshed_imports[
        refreshed_imports["partner"].eq("TOTAL")
        & refreshed_imports["month"].eq(
            pd.Timestamp(ANALYSIS_END)
        )
    ][
        [
            "reporter",
            "month",
            "import_quantity",
            "status_flag"
        ]
    ].rename(
        columns={
            "import_quantity": "actual_total_import_quantity"
        }
    )

    exposure_summary = build_exposure_summary(mart)

    import_revisions = import_comparison[
        ~import_comparison["revision_type"].isin(
            ["unchanged", "both_missing"]
        )
        | import_comparison["status_changed"]
    ].copy()

    price_revisions = price_comparison[
        ~price_comparison["revision_type"].isin(
            ["unchanged", "both_missing"]
        )
    ].copy()

    # Export only after analytical validations have passed.
    output_dir.mkdir(parents=True, exist_ok=True)

    outputs = {
        "eurostat_decoded_observations.csv": refreshed_imports,
        "world_bank_monthly_gas_prices.csv": refreshed_prices,
        "eurostat_missing_observations.csv": missing,
        "eurostat_flagged_observations.csv": flagged,
        "eurostat_historical_comparison.csv": import_comparison,
        "eurostat_historical_revisions.csv": import_revisions,
        "world_bank_historical_comparison.csv": price_comparison,
        "world_bank_historical_revisions.csv": price_revisions,
        "uc2_analysis_refreshed.csv": mart,
        "uc2_exposure_shift_refreshed.csv": exposure_summary,
        "uc2_october_2026_actuals.csv": october_actuals
    }

    print("\n--- EXPORTING REFRESHED OUTPUTS ---")

    output_manifest = []

    for filename, data in outputs.items():

        path = output_dir / filename

        export_csv(data, path)

        output_manifest.append({
            "filename": filename,
            "rows": len(data),
            "columns": len(data.columns),
            "size_bytes": path.stat().st_size,
            "sha256": sha256_file(path)
        })

    # Verify that baseline outputs remain unchanged.
    for path, original_hash in baseline_hashes.items():

        assert sha256_file(path) == original_hash, (
            f"Baseline output modified: {path.name}"
        )

    verify_sources(baseline_manifest)
    verify_sources(refresh_manifest)

    report = {
        "project": "Global Trade Energy Intelligence",
        "use_case": "UC2",
        "refresh_id": args.snapshot,
        "analysis_start": ANALYSIS_START,
        "analysis_end": ANALYSIS_END,
        "baseline_mart_rows": len(rebuilt_baseline),
        "refreshed_mart_rows": len(mart),
        "additional_mart_rows": (
            len(mart) - len(rebuilt_baseline)
        ),
        "decoded_eurostat_positions": len(refreshed_imports),
        "valid_eurostat_observations": int(
            refreshed_imports["import_quantity"].count()
        ),
        "missing_eurostat_observations": len(missing),
        "flagged_eurostat_observations": len(flagged),
        "valid_gas_prices": len(refreshed_prices),
        "eurostat_historical_revision_counts": {
            str(key): int(value)
            for key, value in import_comparison[
                "revision_type"
            ].value_counts().items()
        },
        "eurostat_status_changes": int(
            import_comparison["status_changed"].sum()
        ),
        "world_bank_historical_revision_counts": {
            str(key): int(value)
            for key, value in price_comparison[
                "revision_type"
            ].value_counts().items()
        },
        "october_actuals_available": int(
            october_actuals[
                "actual_total_import_quantity"
            ].notna().sum()
        ),
        "baseline_methodology_reconciliation": "PASSED",
        "dynamic_data_quality_tests": "PASSED",
        "baseline_source_integrity": "PASSED",
        "baseline_output_integrity": "PASSED",
        "refresh_snapshot_integrity": "PASSED",
        "forecast_evaluation": "PENDING",
        "numerical_tolerance": TOLERANCE,
        "outputs": output_manifest
    }

    report_path = output_dir / "refresh_validation_report.json"

    report_path.write_text(
        json.dumps(
            report,
            indent=2,
            ensure_ascii=False
        ) + "\n",
        encoding="utf-8"
    )

    print("\n" + "=" * 60)
    print("FINAL REFRESH VALIDATION SUMMARY")
    print("=" * 60)

    print("Baseline analytical rows:", len(rebuilt_baseline))
    print("Refreshed analytical rows:", len(mart))
    print("Additional analytical rows:", len(mart) - len(rebuilt_baseline))
    print("Missing Eurostat observations:", len(missing))
    print("Flagged Eurostat observations:", len(flagged))
    print("Historical Eurostat changed records:", len(import_revisions))
    print("Historical World Bank changed records:", len(price_revisions))
    print("Baseline methodology reconciliation: PASSED")
    print("Baseline source integrity: PASSED")
    print("Baseline output integrity: PASSED")
    print("Dynamic data quality tests: PASSED")
    print("Forecast evaluation: PENDING")
    print("Output directory:", output_dir)
    print("FINAL REFRESHED MART VALIDATION: PASSED")


if __name__ == "__main__":

    try:
        main()

    except Exception as error:

        print("\nFINAL REFRESHED MART VALIDATION: FAILED")
        print("Error:", error)

        raise
