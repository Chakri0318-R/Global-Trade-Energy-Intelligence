import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd


# ============================================================
# PROJECT CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]

FORECAST_PATH = (
    BASE_DIR
    / "Data"
    / "Processed"
    / "Reproducible Pipeline"
    / "uc2_october_2026_forecasts.csv"
)

REPORTERS = ["BE", "CY", "DE", "IT", "LV"]

TARGET_MONTH = pd.Timestamp("2026-10-01")

MODEL_COLUMNS = {
    "Recommended Model": "recommended_prediction",
    "Last-Month Naive": "last_month_prediction",
    "Seasonal Naive": "seasonal_naive_prediction",
    "Ridge Regression": "ridge_prediction"
}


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


def export_csv(data, path):

    data.to_csv(
        path,
        index=False,
        encoding="utf-8-sig"
    )

    print(f"EXPORTED: {path.name} | Rows: {len(data)}")


# ============================================================
# EVALUATION METRICS
# ============================================================

def calculate_metrics(data, prediction_column):

    valid = data[
        data["actual_total_import_quantity"].notna()
        & data[prediction_column].notna()
    ].copy()

    if valid.empty:

        return {
            "evaluated_observations": 0,
            "mae": None,
            "rmse": None,
            "mean_signed_error": None,
            "wape_pct": None,
            "mape_pct": None,
            "mape_observations": 0
        }

    actual = valid["actual_total_import_quantity"]
    predicted = valid[prediction_column]

    errors = predicted - actual

    absolute_errors = errors.abs()

    mae = float(absolute_errors.mean())

    rmse = float(
        np.sqrt(np.mean(errors ** 2))
    )

    bias = float(errors.mean())

    actual_total = float(actual.abs().sum())

    wape = (
        float(absolute_errors.sum() / actual_total * 100)
        if actual_total > 0
        else None
    )

    nonzero_actuals = actual.ne(0)

    mape = (
        float(
            (
                absolute_errors[nonzero_actuals]
                / actual[nonzero_actuals].abs()
            ).mean() * 100
        )
        if nonzero_actuals.any()
        else None
    )

    return {
        "evaluated_observations": len(valid),
        "mae": mae,
        "rmse": rmse,
        "mean_signed_error": bias,
        "wape_pct": wape,
        "mape_pct": mape,
        "mape_observations": int(nonzero_actuals.sum())
    }


# ============================================================
# MAIN EVALUATION WORKFLOW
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

    processed_dir = snapshot_dir / "Processed"

    actuals_path = (
        processed_dir / "uc2_october_2026_actuals.csv"
    )

    validation_path = (
        processed_dir / "refresh_validation_report.json"
    )

    print("=" * 60)
    print("UC2 - OCTOBER 2026 FORECAST EVALUATION")
    print("=" * 60)

    assert FORECAST_PATH.is_file()
    assert actuals_path.is_file()
    assert validation_path.is_file()

    # Record original file checksums.
    forecast_hash_before = sha256_file(FORECAST_PATH)
    actuals_hash_before = sha256_file(actuals_path)

    validation_report = json.loads(
        validation_path.read_text(encoding="utf-8-sig")
    )

    assert validation_report["refresh_id"] == args.snapshot

    assert (
        validation_report["dynamic_data_quality_tests"]
        == "PASSED"
    )

    assert (
        validation_report["baseline_methodology_reconciliation"]
        == "PASSED"
    )

    # Verify actuals against the refreshed output manifest.
    actuals_record = next(
        record
        for record in validation_report["outputs"]
        if record["filename"] == actuals_path.name
    )

    assert actuals_hash_before == actuals_record["sha256"]

    # Verify the original forecast against its baseline manifest.
    baseline_manifest_path = (
        FORECAST_PATH.parent
        / "uc2_reproducibility_manifest.csv"
    )

    baseline_manifest = pd.read_csv(
        baseline_manifest_path
    )

    forecast_record = baseline_manifest.loc[
        baseline_manifest["filename"].eq(
            FORECAST_PATH.name
        )
    ]

    assert len(forecast_record) == 1

    assert (
        forecast_hash_before
        == forecast_record.iloc[0]["sha256"]
    ), "Original forecast checksum mismatch."

    print("Original forecast integrity: PASS")
    print("Refreshed actuals integrity: PASS")

    # ========================================================
    # LOAD ORIGINAL FORECASTS AND PUBLISHED ACTUALS
    # ========================================================

    forecasts = pd.read_csv(FORECAST_PATH)

    actuals = pd.read_csv(actuals_path)

    forecasts["target_month"] = pd.to_datetime(
        forecasts["target_month"]
    )

    actuals["month"] = pd.to_datetime(
        actuals["month"]
    )

    actuals = actuals.rename(
        columns={
            "month": "target_month",
            "status_flag": "actual_status_flag"
        }
    )

    assert len(forecasts) == len(REPORTERS)
    assert len(actuals) == len(REPORTERS)

    assert set(forecasts["reporter"]) == set(REPORTERS)
    assert set(actuals["reporter"]) == set(REPORTERS)

    assert forecasts["target_month"].eq(
        TARGET_MONTH
    ).all()

    assert actuals["target_month"].eq(
        TARGET_MONTH
    ).all()

    keys = ["reporter", "target_month"]

    assert not forecasts.duplicated(keys).any()
    assert not actuals.duplicated(keys).any()

    evaluation = forecasts.merge(
        actuals,
        on=keys,
        how="outer",
        validate="one_to_one",
        indicator=True
    )

    assert evaluation["_merge"].eq("both").all()

    evaluation = evaluation.drop(columns="_merge")

    evaluation = evaluation.sort_values(
        "reporter"
    ).reset_index(drop=True)

    for column in MODEL_COLUMNS.values():

        evaluation[column] = pd.to_numeric(
            evaluation[column],
            errors="raise"
        )

        assert np.isfinite(
            evaluation[column].dropna()
        ).all()

    evaluation["actual_total_import_quantity"] = (
        pd.to_numeric(
            evaluation["actual_total_import_quantity"],
            errors="raise"
        )
    )

    assert np.isfinite(
        evaluation["actual_total_import_quantity"].dropna()
    ).all()

    assert evaluation[
        "actual_total_import_quantity"
    ].dropna().ge(0).all()

    assert evaluation[
        "recommended_prediction"
    ].notna().all()

    # Confirm that recommended predictions correspond
    # to the originally selected forecasting models.
    for _, row in evaluation.iterrows():

        model = row["recommended_model"]

        assert model in MODEL_COLUMNS
        assert model != "Recommended Model"

        model_column = MODEL_COLUMNS[model]

        assert np.isclose(
            row["recommended_prediction"],
            row[model_column],
            rtol=0,
            atol=1e-8
        )

    print("Forecast and actual key matching: PASS")
    print("Original model recommendation validation: PASS")

    # ========================================================
    # COUNTRY-LEVEL FORECAST EVALUATION
    # ========================================================

    evaluation["evaluation_status"] = "Evaluated"

    missing_actual = evaluation[
        "actual_total_import_quantity"
    ].isna()

    provisional = (
        evaluation["actual_status_flag"]
        .fillna("")
        .str.contains("p", regex=False)
    )

    evaluation.loc[
        provisional & ~missing_actual,
        "evaluation_status"
    ] = "Evaluated - provisional actual"

    evaluation.loc[
        missing_actual,
        "evaluation_status"
    ] = "Excluded - actual unavailable"

    evaluation["forecast_error"] = (
        evaluation["recommended_prediction"]
        - evaluation["actual_total_import_quantity"]
    )

    evaluation["absolute_error"] = (
        evaluation["forecast_error"].abs()
    )

    evaluation["squared_error"] = (
        evaluation["forecast_error"] ** 2
    )

    evaluation["absolute_percentage_error"] = np.nan

    valid_percentage = (
        evaluation["actual_total_import_quantity"].notna()
        & evaluation["actual_total_import_quantity"].ne(0)
    )

    evaluation.loc[
        valid_percentage,
        "absolute_percentage_error"
    ] = (
        evaluation.loc[
            valid_percentage,
            "absolute_error"
        ]
        / evaluation.loc[
            valid_percentage,
            "actual_total_import_quantity"
        ].abs()
    ) * 100

    # Missing actuals must never generate forecast errors.
    assert evaluation.loc[
        missing_actual,
        "absolute_error"
    ].isna().all()

    # Percentage errors are undefined for zero actuals.
    assert evaluation.loc[
        evaluation["actual_total_import_quantity"].eq(0),
        "absolute_percentage_error"
    ].isna().all()

    print("\n--- COUNTRY-LEVEL EVALUATION ---")

    print(
        evaluation[
            [
                "reporter",
                "recommended_model",
                "recommended_prediction",
                "actual_total_import_quantity",
                "absolute_error",
                "evaluation_status"
            ]
        ].to_string(index=False)
    )

    # ========================================================
    # RECOMMENDED FORECAST PERFORMANCE
    # ========================================================

    recommended_metrics = calculate_metrics(
        evaluation,
        "recommended_prediction"
    )

    available_actuals = int(
        evaluation[
            "actual_total_import_quantity"
        ].notna().sum()
    )

    coverage_pct = (
        available_actuals / len(REPORTERS) * 100
    )

    assert (
        recommended_metrics["evaluated_observations"]
        == available_actuals
    )

    print("\n--- RECOMMENDED FORECAST PERFORMANCE ---")

    print("Evaluated countries:", available_actuals)
    print("Evaluation coverage:", f"{coverage_pct:.2f}%")

    for metric, value in recommended_metrics.items():

        if isinstance(value, float):
            print(f"{metric}: {value:.6f}")
        else:
            print(f"{metric}: {value}")

    # ========================================================
    # FAIR MODEL COMPARISON
    # ========================================================

    # All models must be compared on the same observations.
    common_sample = evaluation.dropna(
        subset=[
            "actual_total_import_quantity",
            *MODEL_COLUMNS.values()
        ]
    ).copy()

    assert not common_sample.empty

    model_results = []

    for model, column in MODEL_COLUMNS.items():

        metrics = calculate_metrics(
            common_sample,
            column
        )

        model_results.append({
            "model": model,
            "evaluation_sample": "common_available_actuals",
            **metrics
        })

    model_comparison = pd.DataFrame(
        model_results
    ).sort_values(
        "mae"
    ).reset_index(drop=True)

    assert model_comparison[
        "evaluated_observations"
    ].nunique() == 1

    print("\n--- COMMON-SAMPLE MODEL COMPARISON ---")

    print(
        model_comparison[
            [
                "model",
                "evaluated_observations",
                "mae",
                "rmse",
                "wape_pct"
            ]
        ].to_string(index=False)
    )

    # ========================================================
    # SENSITIVITY ANALYSIS
    # ========================================================

    # Evaluate performance excluding provisional actuals.
    non_provisional_sample = evaluation.loc[
        ~provisional
    ].copy()

    non_provisional_metrics = calculate_metrics(
        non_provisional_sample,
        "recommended_prediction"
    )

    sensitivity = pd.DataFrame([
        {
            "evaluation_sample": "all_available_actuals",
            **recommended_metrics
        },
        {
            "evaluation_sample": "excluding_provisional_actuals",
            **non_provisional_metrics
        }
    ])

    print("\n--- PROVISIONAL DATA SENSITIVITY ---")

    print(
        sensitivity[
            [
                "evaluation_sample",
                "evaluated_observations",
                "mae",
                "rmse",
                "wape_pct"
            ]
        ].to_string(index=False)
    )

    # ========================================================
    # EXPORT EVALUATION OUTPUTS
    # ========================================================

    output_dir = processed_dir / "Forecast_Evaluation"

    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    outputs = {
        "uc2_october_forecast_evaluation.csv": evaluation,
        "uc2_october_model_comparison.csv": model_comparison,
        "uc2_october_sensitivity_analysis.csv": sensitivity
    }

    output_manifest = []

    print("\n--- EXPORTING EVALUATION OUTPUTS ---")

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

    # Confirm that original forecasts and actuals
    # have not been modified.
    assert (
        sha256_file(FORECAST_PATH)
        == forecast_hash_before
    )

    assert (
        sha256_file(actuals_path)
        == actuals_hash_before
    )

    # ========================================================
    # EVALUATION REPORT
    # ========================================================

    report = {
        "project": "Global Trade Energy Intelligence",
        "use_case": "UC2",
        "refresh_id": args.snapshot,
        "target_month": "2026-10",
        "unit": "million cubic metres",
        "evaluation_type": (
            "Subsequent-release evaluation of "
            "preserved original forecasts"
        ),
        "original_forecast_file": (
            FORECAST_PATH.relative_to(BASE_DIR).as_posix()
        ),
        "original_forecast_sha256": forecast_hash_before,
        "actuals_file": (
            actuals_path.relative_to(BASE_DIR).as_posix()
        ),
        "actuals_sha256": actuals_hash_before,
        "reporting_countries": len(REPORTERS),
        "available_actuals": available_actuals,
        "evaluation_coverage_pct": coverage_pct,
        "excluded_reporters": evaluation.loc[
            missing_actual,
            "reporter"
        ].tolist(),
        "provisional_actual_reporters": evaluation.loc[
            provisional & ~missing_actual,
            "reporter"
        ].tolist(),
        "zero_actual_reporters": evaluation.loc[
            evaluation["actual_total_import_quantity"].eq(0),
            "reporter"
        ].tolist(),
        "recommended_forecast_metrics": recommended_metrics,
        "common_sample_model_comparison": (
            model_comparison.to_dict(orient="records")
        ),
        "excluding_provisional_metrics": (
            non_provisional_metrics
        ),
        "model_retraining_performed": False,
        "original_forecasts_modified": False,
        "historical_revisions_used_in_original_forecasts": False,
        "original_forecast_integrity": "PASSED",
        "actuals_integrity": "PASSED",
        "forecast_evaluation_status": "PASSED",
        "limitations": [
            "Evaluation covers one target month.",
            "Countries with missing actuals are excluded.",
            "Provisional actuals may subsequently be revised.",
            "MAPE excludes zero actual observations.",
            "WAPE uses the sum of absolute actual quantities.",
            "Model comparisons use a common observation sample.",
            "Results do not establish general model superiority.",
            "Original forecasts were not retrained using refreshed data.",
            "Forecast creation timing has not been independently authenticated."
        ],
        "outputs": output_manifest
    }

    report_path = (
        output_dir / "october_forecast_evaluation_report.json"
    )

    report_path.write_text(
        json.dumps(
            report,
            indent=2,
            ensure_ascii=False,
            allow_nan=False
        ) + "\n",
        encoding="utf-8"
    )

    print("EXPORTED:", report_path.name)

    print("\n" + "=" * 60)
    print("FINAL FORECAST EVALUATION SUMMARY")
    print("=" * 60)

    print("Target month: October 2026")
    print("Reporting countries:", len(REPORTERS))
    print("Evaluated countries:", available_actuals)
    print("Evaluation coverage:", f"{coverage_pct:.2f}%")

    print(
        "Recommended forecast MAE:",
        f"{recommended_metrics['mae']:.6f}"
    )

    print(
        "Recommended forecast RMSE:",
        f"{recommended_metrics['rmse']:.6f}"
    )

    print(
        "Recommended forecast WAPE:",
        f"{recommended_metrics['wape_pct']:.6f}%"
    )

    print("Original forecast integrity: PASSED")
    print("Refreshed actuals integrity: PASSED")
    print("Common-sample model comparison: PASSED")
    print("Provisional data sensitivity: COMPLETED")
    print("Model retraining: NOT PERFORMED")
    print("Original forecasts: UNCHANGED")
    print("Output directory:", output_dir)
    print("FINAL OCTOBER FORECAST EVALUATION: PASSED")


if __name__ == "__main__":

    try:
        main()

    except Exception as error:

        print("\nFINAL OCTOBER FORECAST EVALUATION: FAILED")
        print("Error:", error)

        raise
