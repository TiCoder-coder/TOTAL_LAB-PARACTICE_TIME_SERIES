"""Unit tests for `src/autocorrelation.py`."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

LAB_DIR = Path(__file__).resolve().parents[2]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))

from autocorrelation import (  # noqa: E402
    compute_acf_pacf_table,
    extract_highlight_lags,
    summarize_acf_pacf,
)
from config_loader import load_config  # noqa: E402
from data_loader import load_or_prepare_dataset  # noqa: E402


def test_compute_acf_pacf_table_and_seasonal_peaks() -> None:
    cfg = load_config()
    _, clean_df = load_or_prepare_dataset(cfg, LAB_DIR, force_download=False)
    series = clean_df["Passengers"]

    table, bound = compute_acf_pacf_table(
        series,
        max_lags=cfg["acf_pacf"]["max_lags"],
        z_critical=cfg["acf_pacf"]["z_critical_95"],
        pacf_method=cfg["acf_pacf"]["pacf_method"],
        fft=cfg["acf_pacf"]["fft"],
    )

    assert len(table) == 41
    assert bound == pytest.approx(0.1633, abs=0.0005)
    assert np.all(np.isfinite(table["ACF"]))
    assert np.all(np.isfinite(table["PACF"]))
    assert float(np.max(np.abs(table["PACF"].iloc[1:]))) <= 1.0 + 1e-9

    highlights = extract_highlight_lags(table, [1, 12, 24, 36])
    assert list(highlights["lag"]) == [1, 12, 24, 36]

    summary = summarize_acf_pacf(
        series,
        table,
        bound=bound,
        dataset_slug=cfg["dataset"]["kaggle_slug"],
        seasonal_period=12,
    )
    assert summary["acf_lag1"] == pytest.approx(0.9480, abs=0.001)
    assert summary["pacf_lag1"] == pytest.approx(0.9480, abs=0.001)
    assert summary["acf_lag12"] == pytest.approx(0.7604, abs=0.001)
    assert summary["n_significant_acf_of_40"] == 40
    assert summary["n_significant_pacf_of_40"] == 6
    assert summary["significant_pacf_lags"] == [1, 2, 9, 10, 11, 13]
    assert all(p["is_local_peak"] for p in summary["seasonal_local_peaks"])
