"""Unit tests for `autocorrelation` submodules."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

LAB_DIR = Path(__file__).resolve().parents[3]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))

from config_loader import load_config  # noqa: E402
from data_loader import load_or_prepare_dataset  # noqa: E402
from autocorrelation.seasonal import extract_highlight_lags, verify_seasonal_local_peaks  # noqa: E402
from autocorrelation.summary import summarize_acf_pacf  # noqa: E402
from autocorrelation.table import compute_acf_pacf_table  # noqa: E402


@pytest.fixture(scope="module")
def passengers():
    cfg = load_config()
    _, clean_df = load_or_prepare_dataset(cfg, LAB_DIR, force_download=False)
    return cfg, clean_df[cfg["dataset"]["value_column"]].astype(float)


def test_table_shape_bound_and_columns(passengers) -> None:
    cfg, series = passengers
    acf_cfg = cfg["acf_pacf"]
    table, bound = compute_acf_pacf_table(
        series,
        max_lags=acf_cfg["max_lags"],
        z_critical=acf_cfg["z_critical_95"],
        pacf_method=acf_cfg["pacf_method"],
        fft=acf_cfg["fft"],
    )
    assert len(table) == acf_cfg["max_lags"] + 1
    assert list(table.columns) == [
        "lag",
        "ACF",
        "PACF",
        "ACF_significant_95pct",
        "PACF_significant_95pct",
    ]
    assert bound == pytest.approx(1.96 / np.sqrt(len(series)), abs=1e-4)


def test_table_rejects_short_series() -> None:
    import pandas as pd

    with pytest.raises(ValueError):
        compute_acf_pacf_table(pd.Series([1.0, 2.0, 3.0]), max_lags=10)


def test_seasonal_helpers(passengers) -> None:
    _cfg, series = passengers
    table, _bound = compute_acf_pacf_table(series, max_lags=40)

    filtered = extract_highlight_lags(table, [1, 12, 24])
    assert filtered["lag"].tolist() == [1, 12, 24]

    peaks = verify_seasonal_local_peaks(table["ACF"].to_numpy(dtype=float))
    assert [p["lag"] for p in peaks] == [12, 24, 36]
    assert all(isinstance(p["is_local_peak"], bool) for p in peaks)


def test_summary_structure(passengers) -> None:
    _cfg, series = passengers
    table, bound = compute_acf_pacf_table(series, max_lags=40)
    summary = summarize_acf_pacf(series, table, bound, dataset_slug="air-passengers")

    for key in (
        "dataset",
        "n_observations",
        "confidence_bound_95pct",
        "acf_lag1",
        "significant_pacf_lags",
        "seasonal_local_peaks",
        "top5_abs_acf_lags",
    ):
        assert key in summary
    assert summary["n_observations"] == len(series)
    assert len(summary["top5_abs_acf_lags"]) == 5
