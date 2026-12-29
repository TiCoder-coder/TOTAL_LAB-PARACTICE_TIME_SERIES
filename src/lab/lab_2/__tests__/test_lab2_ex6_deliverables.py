import json
from pathlib import Path

import pandas as pd

LAB_DIR = Path(__file__).resolve().parents[1]
RESULTS_DIR = LAB_DIR / "results" / "exercise_6_sarima_advanced"


def test_ex6_required_artifacts_exist() -> None:
    expected_files = [
        "01_train_test_series.png",
        "02_stl_decomposition_train.png",
        "03_differenced_series_train.png",
        "04_acf_pacf_train_diff.png",
        "05_sarima_residual_diagnostics.png",
        "06_model_comparison_forecast.png",
        "adf_results.csv",
        "acf_pacf_train_diff.csv",
        "seasonal_lag_summary.csv",
        "residual_diagnostics.csv",
        "forecast_vs_actual.csv",
        "model_comparison.csv",
        "summary.json",
        "REPORT.md",
        "README.md",
    ]
    for filename in expected_files:
        path = RESULTS_DIR / filename
        assert path.exists(), f"Missing artifact: {path}"
        assert path.stat().st_size > 0, f"Empty artifact: {path}"


def test_ex6_summary_and_comparison_contract() -> None:
    summary = json.loads((RESULTS_DIR / "summary.json").read_text(encoding="utf-8"))
    assert summary["train_size"] == 115
    assert summary["test_size"] == 29
    assert summary["order"] == [1, 1, 1]
    assert summary["seasonal_order"] == [1, 1, 1, 12]
    assert summary["converged"] is True
    assert summary["residuals"]["is_white_noise"] is True
    comparison = pd.read_csv(RESULTS_DIR / "model_comparison.csv")
    assert len(comparison) == 2
    assert comparison.iloc[0]["model"] == "SARIMA(1,1,1)(1,1,1)[12]"
    assert comparison.iloc[0]["rmse"] < comparison.iloc[1]["rmse"]
