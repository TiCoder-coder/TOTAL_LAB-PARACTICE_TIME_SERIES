from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import pytest

LAB_DIR = Path(__file__).resolve().parents[1]
RESULTS = LAB_DIR / "results" / "exercise_5_visualization"
RAW_CSV = LAB_DIR / "data" / "raw" / "AirPassengers.csv"


def _summary() -> dict:
    return json.loads((RESULTS / "summary.json").read_text(encoding="utf-8"))


def test_exercise_5_deliverables_complete() -> None:
    for filename in (
        "01_full_timeseries_line.png",
        "02_rolling_mean_std_w12.png",
        "03_monthly_seasonal_plot.png",
        "04_seasonality_heatmap_month_year.png",
        "rolling_statistics_w12.csv",
        "seasonality_pivot_month_year.csv",
        "summary.json",
        "REPORT.md",
    ):
        path = RESULTS / filename
        assert path.exists() and path.stat().st_size > 0, f"Missing deliverable: {path}"


def test_summary_dataset_provenance() -> None:
    summary = _summary()
    dataset = summary["dataset"]
    assert dataset["name"] == "AirPassengers"
    assert dataset["kaggle_slug"] == "chirag19/air-passengers"
    assert dataset["n_observations"] == 144
    assert dataset["frequency"] == "MS"
    assert dataset["time_range"] == ["1949-01-01", "1960-12-01"]
    assert dataset["baseline_missing"] == 0


def test_summary_configuration_uses_config_values() -> None:
    summary = _summary()
    configuration = summary["configuration"]
    assert configuration["rolling_window"] == 12
    assert configuration["seasonal_period"] == 12
    assert configuration["anomaly_zscore_threshold"] == 2.5
    assert configuration["dpi"] > 0


def test_trend_summary_matches_raw_data() -> None:
    raw = pd.read_csv(RAW_CSV)
    values = pd.to_numeric(raw.iloc[:, 1], errors="coerce")
    dates = pd.to_datetime(raw.iloc[:, 0], format="%Y-%m")
    yearly = values.groupby(dates.dt.year).mean()
    trend = _summary()["trend"]
    assert trend["first_year"] == int(yearly.index.min())
    assert trend["last_year"] == int(yearly.index.max())
    assert trend["first_year_mean"] == pytest.approx(yearly.iloc[0], abs=1e-2)
    assert trend["last_year_mean"] == pytest.approx(yearly.iloc[-1], abs=1e-2)
    assert trend["growth_ratio"] == pytest.approx(yearly.iloc[-1] / yearly.iloc[0], abs=1e-4)
    assert trend["growth_ratio"] > 1.0


def test_seasonality_summary_consistent_with_monthly_profile() -> None:
    raw = pd.read_csv(RAW_CSV)
    values = pd.to_numeric(raw.iloc[:, 1], errors="coerce")
    dates = pd.to_datetime(raw.iloc[:, 0], format="%Y-%m")
    monthly = values.groupby(dates.dt.month).mean()
    seasonality = _summary()["seasonality"]
    assert seasonality["peak_month"] == int(monthly.idxmax())
    assert seasonality["lowest_month"] == int(monthly.idxmin())
    assert seasonality["peak_month_mean"] == pytest.approx(monthly.max(), abs=1e-2)
    assert seasonality["lowest_month_mean"] == pytest.approx(monthly.min(), abs=1e-2)
    assert seasonality["amplitude_ratio"] == pytest.approx(monthly.max() / monthly.min(), abs=1e-4)


def test_rolling_statistics_csv_matches_summary() -> None:
    summary = _summary()
    rolling = pd.read_csv(RESULTS / "rolling_statistics_w12.csv", index_col=0, parse_dates=True)
    assert len(rolling) == 144
    assert rolling["rolling_mean"].isna().sum() == 11
    assert rolling["rolling_std"].isna().sum() == 11
    assert rolling["rolling_mean"].dropna().iloc[0] == pytest.approx(summary["rolling_statistics"]["rolling_mean_first_valid"], abs=1e-2)
    assert rolling["rolling_mean"].dropna().iloc[-1] == pytest.approx(summary["rolling_statistics"]["rolling_mean_last_valid"], abs=1e-2)
    assert rolling["rolling_std"].max() == pytest.approx(summary["rolling_statistics"]["rolling_std_max"], abs=1e-2)


def test_rolling_stats_note_growing_variance() -> None:
    summary = _summary()
    rolling = summary["rolling_statistics"]
    assert rolling["rolling_mean_last_valid"] > rolling["rolling_mean_first_valid"]
    assert rolling["rolling_std_last_valid"] > rolling["rolling_std_first_valid"]


def test_seasonality_pivot_shape_and_consistency() -> None:
    pivot = pd.read_csv(RESULTS / "seasonality_pivot_month_year.csv", index_col=0)
    assert pivot.shape == (12, 12)
    assert list(pivot.columns) == [str(month) for month in range(1, 13)]
    raw = pd.read_csv(RAW_CSV)
    values = pd.to_numeric(raw.iloc[:, 1], errors="coerce")
    assert pivot.to_numpy().mean() == pytest.approx(values.mean(), abs=1e-2)


def test_anomaly_detection_candidates_match_zscore_rule() -> None:
    summary = _summary()
    detection = summary["anomaly_detection"]
    rolling = pd.read_csv(RESULTS / "rolling_statistics_w12.csv", index_col=0, parse_dates=True)
    observed = rolling["observed"]
    zscore = (observed - observed.mean()) / observed.std(ddof=1)
    expected = zscore[zscore.abs() > detection["threshold"]]
    assert detection["n_flagged"] == len(expected)
    assert sorted(detection["flagged_timestamps"]) == sorted(str(ts.date()) for ts in expected.index)


def test_summary_json_valid_and_artifacts_exist() -> None:
    text = (RESULTS / "summary.json").read_text(encoding="utf-8")
    assert "NaN" not in text and "Infinity" not in text
    summary = json.loads(text)
    assert len(summary["limitations"]) >= 4
    for artifact in summary["artifacts"]:
        assert (RESULTS / artifact).exists(), f"Summary references missing artifact: {artifact}"


def test_report_matches_summary_numbers() -> None:
    summary = _summary()
    report = (RESULTS / "REPORT.md").read_text(encoding="utf-8")
    assert f"{summary['trend']['growth_ratio']:.4f}" in report
    assert f"{summary['seasonality']['amplitude_ratio']:.4f}" in report
    assert "## 9. Artifact References" in report
