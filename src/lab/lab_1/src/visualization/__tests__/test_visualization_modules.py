"""Smoke tests for every `visualization` figure builder."""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import pytest

LAB_DIR = Path(__file__).resolve().parents[3]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))

from config_loader import load_config  # noqa: E402
from data_loader import load_or_prepare_dataset  # noqa: E402
import visualization  # noqa: E402


@pytest.fixture(scope="module")
def prepared() -> tuple[dict, pd.DataFrame, pd.DataFrame]:
    cfg = load_config()
    raw_df, clean_df = load_or_prepare_dataset(cfg, LAB_DIR, force_download=False)
    return cfg, raw_df, clean_df


def test_style_guard_returns_known_backend() -> None:
    assert plt.get_backend().lower() in {"agg", "module://matplotlib_inline.backend_inline"}


def test_core_builders(prepared) -> None:
    _cfg, raw_df, clean_df = prepared
    series = clean_df["Passengers"].astype(float)

    fig_uni = visualization.plot_univariate_distribution(raw_df, col="#Passengers")
    assert len(fig_uni.axes) == 2
    plt.close(fig_uni)

    fig_ts = visualization.plot_timeseries(clean_df)
    assert len(fig_ts.axes) == 1
    plt.close(fig_ts)

    fig_panel = visualization.plot_acf_pacf_panel(series, max_lags=40)
    assert len(fig_panel.axes) == 2
    plt.close(fig_panel)


def test_data_quality_builders(prepared) -> None:
    _cfg, _raw_df, clean_df = prepared
    series = clean_df["Passengers"].astype(float)

    missing_mask = pd.Series(False, index=series.index)
    missing_mask.iloc[5:8] = True
    corrupted = series.mask(missing_mask)

    fig_missing = visualization.plot_original_and_missing(series, corrupted)
    assert len(fig_missing.axes) == 1
    plt.close(fig_missing)

    fig_impute = visualization.plot_imputation_comparison(
        series,
        corrupted,
        corrupted.ffill(),
        corrupted.interpolate(method="time"),
        missing_mask,
    )
    assert len(fig_impute.axes) == 1
    plt.close(fig_impute)

    from data_quality import compute_rolling_statistics  # local import to keep test focused

    table = compute_rolling_statistics(series, window=12)
    fig_rolling = visualization.plot_rolling_statistics(table, window=12)
    assert len(fig_rolling.axes) == 3
    plt.close(fig_rolling)


def test_seasonality_builders(prepared) -> None:
    cfg, _raw_df, clean_df = prepared
    series = clean_df["Passengers"].astype(float)

    fig_seasonal = visualization.plot_seasonal_by_month(series)
    assert len(fig_seasonal.axes[0].lines) == series.index.year.nunique()
    plt.close(fig_seasonal)

    fig_heat = visualization.plot_seasonality_heatmap(
        series, cmap=cfg["visualization"]["heatmap_cmap"]
    )
    assert len(fig_heat.axes) == 2
    plt.close(fig_heat)
