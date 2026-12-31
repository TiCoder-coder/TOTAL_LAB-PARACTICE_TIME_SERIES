from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from config_loader import load_config
from visualization import plot_acf_comparison, plot_acf_with_bound, plot_white_noise_series
from white_noise import (
    build_acf_comparison,
    compute_series_acf,
    generate_white_noise,
    summarize_white_noise_check,
)


def _noise() -> pd.Series:
    cfg = load_config()["white_noise"]
    return generate_white_noise(cfg["n_samples"], cfg["mean"], cfg["std"], cfg["random_seed"])


def _check(series: pd.Series) -> tuple[pd.DataFrame, float, dict]:
    cfg = load_config()
    table, bound = compute_series_acf(series, cfg["acf_pacf"])
    result = summarize_white_noise_check(
        series, table, bound, cfg["acf_pacf"]["alpha"], cfg["white_noise"]["ljung_box_lags"]
    )
    return table, bound, result


def test_generate_white_noise_is_reproducible() -> None:
    first = _noise()
    assert len(first) == 1000
    pd.testing.assert_series_equal(first, _noise())
    assert abs(first.mean()) < 0.1
    assert abs(first.std() - 1.0) < 0.1


def test_white_noise_is_not_rejected() -> None:
    _, bound, result = _check(_noise())
    assert bound == pytest.approx(1.96 / np.sqrt(1000))
    assert result["n_lags_tested"] == 40
    assert result["n_lags_outside"] <= 4
    assert all(p_value > 0.05 for p_value in result["ljung_box_p_values"].values())


def test_trending_series_is_rejected() -> None:
    _, _, result = _check(pd.Series(np.arange(200, dtype=float)))
    assert result["n_lags_outside"] > 20
    assert result["ljung_box_p_values"]["10"] < 0.05


def test_comparison_keeps_each_series_bound() -> None:
    noise_table, noise_bound, _ = _check(_noise())
    trend_table, trend_bound, _ = _check(pd.Series(np.arange(144, dtype=float)))
    comparison = build_acf_comparison(noise_table, noise_bound, trend_table, trend_bound)
    assert list(comparison["lag"]) == list(range(1, 41))
    assert comparison["bound_white_noise"].iloc[0] < comparison["bound_airpassengers"].iloc[0]


def test_white_noise_figures() -> None:
    noise = _noise()
    table, bound, _ = _check(noise)
    series_fig = plot_white_noise_series(noise)
    acf_fig = plot_acf_with_bound(table, bound, "ACF")
    comparison_fig = plot_acf_comparison([(table, bound, "A"), (table, bound, "B")])
    assert len(series_fig.axes) == 2
    assert list(acf_fig.axes[0].lines[0].get_xdata()) == list(range(1, 41))
    assert len(comparison_fig.axes) == 2
    plt.close("all")
