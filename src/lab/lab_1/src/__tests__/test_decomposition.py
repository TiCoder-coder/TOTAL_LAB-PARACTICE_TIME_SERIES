from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

LAB_DIR = Path(__file__).resolve().parents[2]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))

from config_loader import load_config
from data_loader import load_or_prepare_dataset
from decomposition import (
    build_components_dataframe,
    compute_component_strengths,
    decompose_classical,
    decompose_stl,
    evaluate_residual_white_noise,
    summarize_decomposition,
)
from visualization import plot_decomposition_components, plot_residual_diagnostics
import matplotlib.pyplot as plt


def _load_passengers() -> tuple[dict, pd.Series]:
    cfg = load_config()
    _, clean_df = load_or_prepare_dataset(cfg, LAB_DIR, force_download=False)
    series = clean_df[cfg["dataset"]["value_column"]].astype(float)
    return cfg, series


def test_stl_and_classical_reconstruct_airpassengers() -> None:
    cfg, series = _load_passengers()
    period = cfg["decomposition"]["seasonal_period"]

    stl_raw = decompose_stl(series, period=period, robust=cfg["decomposition"]["stl_robust"])
    reconstructed_raw = stl_raw.trend + stl_raw.seasonal + stl_raw.resid
    assert np.allclose(reconstructed_raw.to_numpy(), series.to_numpy(), atol=1e-8)

    stl_log = decompose_stl(
        series,
        period=period,
        robust=cfg["decomposition"]["stl_robust"],
        log_transform=True,
    )
    reconstructed_log = np.exp((stl_log.trend + stl_log.seasonal + stl_log.resid).to_numpy())
    assert np.allclose(reconstructed_log, series.to_numpy(), atol=1e-8)

    classical = decompose_classical(series, period=period, model=cfg["decomposition"]["classical_model"])
    assert int(classical.trend.isna().sum()) == 12
    assert int(classical.resid.isna().sum()) == 12
    valid = classical.resid.dropna().index
    reconstructed_classical = (
        classical.trend.loc[valid] * classical.seasonal.loc[valid] * classical.resid.loc[valid]
    )
    assert np.allclose(reconstructed_classical.to_numpy(), series.loc[valid].to_numpy(), atol=1e-8)


def test_component_strengths_and_input_validation() -> None:
    cfg, series = _load_passengers()
    period = cfg["decomposition"]["seasonal_period"]

    stl_raw = decompose_stl(series, period=period, robust=True)
    strengths_stl = compute_component_strengths(
        stl_raw.observed, stl_raw.trend, stl_raw.seasonal, stl_raw.resid, model="additive"
    )
    assert strengths_stl["n_valid"] == 144
    assert 0.9 < strengths_stl["trend_strength"] <= 1.0
    assert 0.8 < strengths_stl["seasonal_strength"] <= 1.0

    classical = decompose_classical(series, period=period, model="multiplicative")
    strengths_cls = compute_component_strengths(
        classical.observed, classical.trend, classical.seasonal, classical.resid, model="multiplicative"
    )
    assert strengths_cls["n_valid"] == 132
    assert 0.9 < strengths_cls["trend_strength"] <= 1.0
    assert 0.8 < strengths_cls["seasonal_strength"] <= 1.0

    bad_series = pd.Series([0.0, 10.0, 20.0, 30.0])
    with pytest.raises(ValueError):
        decompose_stl(bad_series, period=2, log_transform=True)
    with pytest.raises(ValueError):
        decompose_classical(bad_series, period=2, model="multiplicative")
    with pytest.raises(ValueError):
        decompose_classical(series, period=12, model="unknown")
    with pytest.raises(ValueError):
        decompose_stl(series, period=1)


def test_summary_components_dataframe_and_residual_diagnostics() -> None:
    cfg, series = _load_passengers()
    period = cfg["decomposition"]["seasonal_period"]

    stl_raw = decompose_stl(series, period=period, robust=cfg["decomposition"]["stl_robust"])
    stl_log = decompose_stl(
        series,
        period=period,
        robust=cfg["decomposition"]["stl_robust"],
        log_transform=True,
    )
    classical = decompose_classical(
        series,
        period=period,
        model=cfg["decomposition"]["classical_model"],
    )

    components = build_components_dataframe(stl_raw, classical, stl_log_result=stl_log)
    assert len(components) == 144
    assert components.index.name == "Month"
    for col in (
        "observed",
        "stl_trend",
        "stl_seasonal",
        "stl_resid",
        "stl_log_observed",
        "stl_log_trend",
        "stl_log_seasonal",
        "stl_log_resid",
        "classical_trend",
        "classical_seasonal",
        "classical_resid",
    ):
        assert col in components.columns

    summary, residual_tables = summarize_decomposition(
        series,
        stl_raw,
        classical,
        cfg,
        stl_log_result=stl_log,
    )
    assert summary["exercise"] == "LAB1-EX3"
    assert summary["n_observations"] == 144
    assert set(summary["methods"].keys()) == {"stl_raw", "stl_log", "classical_multiplicative"}
    assert set(residual_tables.keys()) == {"stl_raw", "stl_log", "classical_multiplicative"}

    cls_diag = summary["methods"]["classical_multiplicative"]["residual_diagnostics"]
    assert cls_diag["n_observations"] == 132
    assert cls_diag["n_dropped_nan"] == 12

    stl_table, stl_bound, stl_diag = evaluate_residual_white_noise(
        stl_log.resid,
        cfg["acf_pacf"],
        cfg["white_noise"]["ljung_box_lags"],
    )
    assert len(stl_table) == 41
    assert stl_bound == pytest.approx(1.96 / np.sqrt(144), abs=1e-4)
    assert stl_diag["n_observations"] == 144
    assert stl_diag["n_dropped_nan"] == 0


def test_decomposition_figure_builders() -> None:
    cfg, series = _load_passengers()
    period = cfg["decomposition"]["seasonal_period"]
    stl_raw = decompose_stl(series, period=period, robust=True)
    stl_log = decompose_stl(series, period=period, robust=True, log_transform=True)
    classical = decompose_classical(series, period=period, model="multiplicative")

    _, residual_tables = summarize_decomposition(
        series, stl_raw, classical, cfg, stl_log_result=stl_log
    )

    fig_stl = plot_decomposition_components(stl_raw, "STL Decomposition", baseline=0.0)
    assert len(fig_stl.axes) == 4
    assert fig_stl.axes[0].get_title() == "STL Decomposition"

    fig_cls = plot_decomposition_components(classical, "Classical Decomposition", baseline=1.0)
    assert len(fig_cls.axes) == 4

    t_raw, b_raw = residual_tables["stl_raw"]
    t_log, b_log = residual_tables["stl_log"]
    t_cls, b_cls = residual_tables["classical_multiplicative"]
    fig_diag = plot_residual_diagnostics(
        [
            (stl_raw.resid, t_raw, b_raw, "STL (raw)", 0.0),
            (stl_log.resid, t_log, b_log, "STL (log)", 0.0),
            (classical.resid, t_cls, b_cls, "Classical (mult)", 1.0),
        ]
    )
    assert len(fig_diag.axes) == 6
    plt.close("all")
