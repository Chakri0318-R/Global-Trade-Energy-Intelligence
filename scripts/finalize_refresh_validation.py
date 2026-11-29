import argparse
import hashlib
import json
from pathlib import Path


# ============================================================
# PROJECT CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]

REFRESH_DIR = BASE_DIR / "Data" / "Refresh"

BASELINE_MANIFEST = (
    BASE_DIR / "docs" / "source_manifest.json"
)

EXPECTED_OUTPUT_COUNT = 16


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def sha256_file(path):

    digest = hashlib.sha256()

    with path.open("rb") as file:

        for chunk in iter(
            lambda: file.read(1024 * 1024),
            b""
        ):
            digest.update(chunk)

    return digest.hexdigest()


def read_json(path):

    assert path.is_file(), f"Missing file: {path}"

    return json.loads(
        path.read_text(encoding="utf-8-sig")
    )


def file_record(path):

    assert path.is_file(), f"Missing file: {path}"

    return {
        "file_path": path.relative_to(BASE_DIR).as_posix(),
        "size_bytes": path.stat().st_size,
        "sha256": sha256_file(path)
    }


def verify_source_manifest(manifest_path):

    manifest = read_json(manifest_path)

    verified = []

    for source in manifest["sources"]:

        path = BASE_DIR / source["file_path"]

        assert path.is_file(), f"Missing source: {path}"

        assert (
            path.stat().st_size == source["size_bytes"]
        ), f"Source size mismatch: {path.name}"

        assert (
            sha256_file(path) == source["sha256"]
        ), f"Source checksum mismatch: {path.name}"

        verified.append(file_record(path))

        print(f"SOURCE INTEGRITY PASS: {path.name}")

    assert len(verified) == 2

    return verified


def verify_report_outputs(report, directory):

    verified = []

    for output in report["outputs"]:

        path = directory / output["filename"]

        assert path.is_file(), f"Missing output: {path}"

        assert (
            path.stat().st_size == output["size_bytes"]
        ), f"Output size mismatch: {path.name}"

        assert (
            sha256_file(path) == output["sha256"]
        ), f"Output checksum mismatch: {path.name}"

        verified.append({
            **file_record(path),
            "rows": output["rows"],
            "columns": output["columns"]
        })

        print(f"OUTPUT INTEGRITY PASS: {path.name}")

    return verified


def directory_hashes(directory):

    assert directory.is_dir(), (
        f"Directory unavailable: {directory}"
    )

    return {
        path.relative_to(directory).as_posix():
        sha256_file(path)

        for path in directory.rglob("*")

        if path.is_file()
    }


# ============================================================
# MAIN VALIDATION WORKFLOW
# ============================================================

def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--snapshot",
        required=True
    )

    parser.add_argument(
        "--backup",
        required=True,
        help="Directory containing original generated outputs"
    )

    args = parser.parse_args()

    snapshot_dir = (
        REFRESH_DIR / args.snapshot
    ).resolve()

    assert snapshot_dir.parent == REFRESH_DIR.resolve()

    backup_dir = Path(args.backup).resolve()

    processed_dir = snapshot_dir / "Processed"

    evaluation_dir = (
        processed_dir / "Forecast_Evaluation"
    )

    refresh_manifest_path = (
        snapshot_dir / "source_manifest.json"
    )

    mart_report_path = (
        processed_dir / "refresh_validation_report.json"
    )

    forecast_report_path = (
        evaluation_dir
        / "october_forecast_evaluation_report.json"
    )

    final_manifest_path = (
        snapshot_dir / "final_validation_manifest.json"
    )

    print("=" * 60)
    print("UC2 - FINAL REFRESH VALIDATION")
    print("=" * 60)

    print("Refresh ID:", args.snapshot)

    # ========================================================
    # SOURCE INTEGRITY
    # ========================================================

    print("\n--- BASELINE SOURCE INTEGRITY ---")

    baseline_sources = verify_source_manifest(
        BASELINE_MANIFEST
    )

    print("\n--- REFRESHED SOURCE INTEGRITY ---")

    refreshed_sources = verify_source_manifest(
        refresh_manifest_path
    )

    # ========================================================
    # READ EXISTING VALIDATION REPORTS
    # ========================================================

    mart_report = read_json(mart_report_path)

    forecast_report = read_json(forecast_report_path)

    assert mart_report["refresh_id"] == args.snapshot

    assert forecast_report["refresh_id"] == args.snapshot

    mart_checks = [
        "baseline_methodology_reconciliation",
        "dynamic_data_quality_tests",
        "baseline_source_integrity",
        "baseline_output_integrity",
        "refresh_snapshot_integrity"
    ]

    print("\n--- ANALYTICAL VALIDATION STATUS ---")

    for check in mart_checks:

        assert mart_report[check] == "PASSED"

        print(f"{check}: PASSED")

    assert (
        forecast_report["forecast_evaluation_status"]
        == "PASSED"
    )

    assert (
        forecast_report["original_forecast_integrity"]
        == "PASSED"
    )

    assert (
        forecast_report["actuals_integrity"]
        == "PASSED"
    )

    assert (
        forecast_report["model_retraining_performed"]
        is False
    )

    assert (
        forecast_report["original_forecasts_modified"]
        is False
    )

    print("Forecast evaluation: PASSED")

    # ========================================================
    # VERIFY ALL REPORTED OUTPUTS
    # ========================================================

    print("\n--- ANALYTICAL OUTPUT INTEGRITY ---")

    analytical_outputs = verify_report_outputs(
        mart_report,
        processed_dir
    )

    assert len(analytical_outputs) == 11

    print("\n--- FORECAST OUTPUT INTEGRITY ---")

    forecast_outputs = verify_report_outputs(
        forecast_report,
        evaluation_dir
    )

    assert len(forecast_outputs) == 3

    # ========================================================
    # VERIFY ORIGINAL FORECAST AND ACTUALS
    # ========================================================

    original_forecast_path = (
        BASE_DIR / forecast_report["original_forecast_file"]
    )

    actuals_path = (
        BASE_DIR / forecast_report["actuals_file"]
    )

    assert (
        sha256_file(original_forecast_path)
        == forecast_report["original_forecast_sha256"]
    )

    assert (
        sha256_file(actuals_path)
        == forecast_report["actuals_sha256"]
    )

    print("\nOriginal forecast checksum: PASS")
    print("Published actuals checksum: PASS")

    # ========================================================
    # VERIFY CACHED-SOURCE REPRODUCIBILITY
    # ========================================================

    print("\n--- EXACT REPRODUCIBILITY VERIFICATION ---")

    original_hashes = directory_hashes(backup_dir)

    regenerated_hashes = directory_hashes(processed_dir)

    missing_files = sorted(
        original_hashes.keys()
        - regenerated_hashes.keys()
    )

    unexpected_files = sorted(
        regenerated_hashes.keys()
        - original_hashes.keys()
    )

    exact_matches = []

    mismatched_files = []

    for filename in sorted(original_hashes):

        if (
            filename in regenerated_hashes
            and original_hashes[filename]
            == regenerated_hashes[filename]
        ):

            exact_matches.append(filename)

            print(f"PASS - {filename}")

        else:

            mismatched_files.append(filename)

            print(f"FAIL - {filename}")

    assert len(original_hashes) == EXPECTED_OUTPUT_COUNT

    assert len(regenerated_hashes) == EXPECTED_OUTPUT_COUNT

    assert not missing_files

    assert not unexpected_files

    assert not mismatched_files

    assert original_hashes == regenerated_hashes

    print("\nOriginal output files:", len(original_hashes))

    print(
        "Regenerated output files:",
        len(regenerated_hashes)
    )

    print("Exact SHA-256 matches:", len(exact_matches))

    print("Missing files:", len(missing_files))

    print("Unexpected files:", len(unexpected_files))

    print("CACHED-SOURCE REPRODUCIBILITY: PASSED")

    # ========================================================
    # CONSOLIDATE HISTORICAL REVISION RESULTS
    # ========================================================

    revision_counts = (
        mart_report["eurostat_historical_revision_counts"]
    )

    eurostat_revision_file = next(
        output
        for output in analytical_outputs
        if output["file_path"].endswith(
            "eurostat_historical_revisions.csv"
        )
    )

    world_bank_revision_file = next(
        output
        for output in analytical_outputs
        if output["file_path"].endswith(
            "world_bank_historical_revisions.csv"
        )
    )

    assert (
        mart_report["october_actuals_available"]
        == forecast_report["available_actuals"]
    )

    # ========================================================
    # CREATE FINAL CONSOLIDATED MANIFEST
    # ========================================================

    final_manifest = {

        "project": "Global Trade Energy Intelligence",

        "use_case": "UC2",

        "manifest_version": "1.0.0",

        "refresh_id": args.snapshot,

        "validation_date": "2026-11-29",

        "analysis_period": {

            "start_month": mart_report["analysis_start"],

            "end_month": mart_report["analysis_end"],

            "baseline_end_month": "2026-09",

            "additional_months": 1

        },

        "source_integrity": {

            "baseline_sources_verified": len(
                baseline_sources
            ),

            "refreshed_sources_verified": len(
                refreshed_sources
            ),

            "baseline_sources": baseline_sources,

            "refreshed_sources": refreshed_sources,

            "status": "PASSED"

        },

        "analytical_mart": {

            "baseline_rows": (
                mart_report["baseline_mart_rows"]
            ),

            "refreshed_rows": (
                mart_report["refreshed_mart_rows"]
            ),

            "additional_rows": (
                mart_report["additional_mart_rows"]
            ),

            "columns": next(
                output["columns"]
                for output in analytical_outputs
                if output["file_path"].endswith(
                    "uc2_analysis_refreshed.csv"
                )
            ),

            "decoded_eurostat_positions": (
                mart_report["decoded_eurostat_positions"]
            ),

            "valid_eurostat_observations": (
                mart_report["valid_eurostat_observations"]
            ),

            "missing_eurostat_observations": (
                mart_report["missing_eurostat_observations"]
            ),

            "flagged_eurostat_observations": (
                mart_report["flagged_eurostat_observations"]
            ),

            "valid_gas_prices": (
                mart_report["valid_gas_prices"]
            ),

            "baseline_methodology_reconciliation": (
                mart_report[
                    "baseline_methodology_reconciliation"
                ]
            ),

            "dynamic_data_quality_tests": (
                mart_report["dynamic_data_quality_tests"]
            ),

            "numerical_tolerance": (
                mart_report["numerical_tolerance"]
            ),

            "status": "PASSED"

        },

        "historical_revisions": {

            "eurostat_revision_counts": revision_counts,

            "eurostat_changed_records": (
                eurostat_revision_file["rows"]
            ),

            "eurostat_status_changes": (
                mart_report["eurostat_status_changes"]
            ),

            "world_bank_revision_counts": (
                mart_report[
                    "world_bank_historical_revision_counts"
                ]
            ),

            "world_bank_changed_records": (
                world_bank_revision_file["rows"]
            )

        },

        "forecast_evaluation": {

            "target_month": (
                forecast_report["target_month"]
            ),

            "unit": forecast_report["unit"],

            "reporting_countries": (
                forecast_report["reporting_countries"]
            ),

            "available_actuals": (
                forecast_report["available_actuals"]
            ),

            "evaluation_coverage_pct": (
                forecast_report["evaluation_coverage_pct"]
            ),

            "excluded_reporters": (
                forecast_report["excluded_reporters"]
            ),

            "provisional_actual_reporters": (
                forecast_report[
                    "provisional_actual_reporters"
                ]
            ),

            "zero_actual_reporters": (
                forecast_report["zero_actual_reporters"]
            ),

            "recommended_forecast_metrics": (
                forecast_report[
                    "recommended_forecast_metrics"
                ]
            ),

            "common_sample_model_comparison": (
                forecast_report[
                    "common_sample_model_comparison"
                ]
            ),

            "excluding_provisional_metrics": (
                forecast_report[
                    "excluding_provisional_metrics"
                ]
            ),

            "model_retraining_performed": False,

            "original_forecasts_modified": False,

            "original_forecast_integrity": "PASSED",

            "status": "PASSED"

        },

        "reproducibility": {

            "validation_type": (
                "Cached-source output regeneration "
                "in the existing isolated Python environment"
            ),

            "original_output_files": len(original_hashes),

            "regenerated_output_files": len(
                regenerated_hashes
            ),

            "exact_sha256_matches": len(exact_matches),

            "missing_files": missing_files,

            "unexpected_files": unexpected_files,

            "mismatched_files": mismatched_files,

            "exact_match_percentage": (
                len(exact_matches)
                / EXPECTED_OUTPUT_COUNT
                * 100
            ),

            "cached_source_reproducibility": "PASSED",

            "fresh_clone_validation": "PENDING",

            "cross_environment_validation": "NOT_TESTED"

        },

        "supporting_evidence": {

            "baseline_source_manifest": file_record(
                BASELINE_MANIFEST
            ),

            "refresh_source_manifest": file_record(
                refresh_manifest_path
            ),

            "analytical_validation_report": file_record(
                mart_report_path
            ),

            "forecast_evaluation_report": file_record(
                forecast_report_path
            ),

            "original_forecast": file_record(
                original_forecast_path
            )

        },

        "output_checksums": [

            {
                "relative_path": filename,

                "sha256": regenerated_hashes[filename]

            }

            for filename in sorted(regenerated_hashes)

        ],

        "validation_status": {

            "source_integrity": "PASSED",

            "baseline_output_integrity": "PASSED",

            "analytical_output_integrity": "PASSED",

            "forecast_output_integrity": "PASSED",

            "dynamic_data_quality_tests": "PASSED",

            "forecast_evaluation": "PASSED",

            "cached_source_reproducibility": "PASSED",

            "fresh_clone_validation": "PENDING"

        },

        "limitations": [

            "Refresh retrieval uses a fixed October 2026 endpoint.",

            "Automatic discovery of future releases has not been validated.",

            "Germany's October actual is unavailable.",

            "Italy's October actual is provisional.",

            "Forecast evaluation covers one target month.",

            "Forecast creation timing has not been independently authenticated.",

            "Exact reproducibility was demonstrated in the existing isolated Python environment.",

            "Fresh-clone validation remains pending.",

            "Historical baseline source authentication remains partial.",

            "The analytical report records forecast evaluation as PENDING because it precedes the separate evaluation stage.",

            "A pandas FutureWarning concerning null representations remains non-blocking in the pinned environment."

        ],

        "overall_status": "PASSED_WITH_DOCUMENTED_LIMITATIONS"

    }

    # ========================================================
    # EXPORT FINAL VALIDATION MANIFEST
    # ========================================================

    final_manifest_path.write_text(

        json.dumps(
            final_manifest,
            indent=2,
            ensure_ascii=False,
            allow_nan=False
        ) + "\n",

        encoding="utf-8"

    )

    # Confirm that finalization has not modified any of
    # the 16 reproducible analytical or evaluation outputs.

    assert (
        directory_hashes(processed_dir)
        == regenerated_hashes
    )

    print("\n" + "=" * 60)
    print("FINAL CONSOLIDATED VALIDATION SUMMARY")
    print("=" * 60)

    print("Baseline sources verified: 2/2")

    print("Refreshed sources verified: 2/2")

    print("Analytical CSV outputs verified: 11/11")

    print("Forecast CSV outputs verified: 3/3")

    print("Total reproducible outputs verified: 16/16")

    print("Exact SHA-256 matches: 16/16")

    print("Output reproducibility: 100.00%")

    print("Original forecasts: UNCHANGED")

    print("Generated validation reports: UNCHANGED")

    print("Fresh-clone validation: PENDING")

    print("Final manifest:", final_manifest_path)

    print("FINAL CONSOLIDATED VALIDATION: PASSED")


if __name__ == "__main__":

    try:

        main()

    except Exception as error:

        print("\nFINAL CONSOLIDATED VALIDATION: FAILED")

        print("Error:", error)

        raise
