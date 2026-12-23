"""Unit tests for `white_noise` submodules."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

LAB_DIR = Path(__file__).resolve().parents[3]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))

from config_loader import load_config  # noqa: E402
from data_loader import load_or_prepare_dataset  # noqa: E402
from white_noise.comparison import build_acf_comparison  # noqa: E402
from white_noise.diagnostics import compute_series_acf, summarize_white_noise_check  # noqa: E402
from white_noise.simulation import generate_white_noise  # noqa: E402


def _noise():
    cfg = load_config()["white_noise"]
    return cfg, generate_white_noise(cfg["n_samples"], cfg["mean"], cfg["std"], cfg["random_seed"])


def test_generate_white_noise_is_reproducible() -> None:
    cfg, first = _noise()
    second = generate_white_noise(cfg["n_samples"], cfg["mean"], cfg["std"], cfg["random_seed"])
    assert first.equals(second)
    assert first.name == "white_noise"
    assert len(first) == cfg["n_samples"]


def test_white_noise_is_not_rejected() -> None:
    cfg, noise = _noise()
    acf_cfg = load_config()["acf_pacf"]
    table, bound = compute_series_acf(noise, acf_cfg)
    summary = summarize_white_noise_check(
        noise, table, bound, acf_cfg["alpha"], [12, 24]
    )

    assert summary["n_observations"] == len(noise)
    assert summary["n_lags_tested"] == acf_cfg["max_lags"]
    assert set(summary["ljung_box_p_values"]) == {"12", "24"}
    # White noise should not have many lags outside the 95% band.
    assert summary["n_lags_outside"] <= summary["expected_lags_outside_by_chance"] * 3


def test_trending_series_is_rejected() -> None:
    cfg = load_config()
    _, clean_df = load_or_prepare_dataset(cfg, LAB_DIR, force_download=False)
    series = clean_df[cfg["dataset"]["value_column"]].astype(float)

    table, bound = compute_series_acf(series, cfg["acf_pacf"])
    summary = summarize_white_noise_check(
        series, table, bound, cfg["acf_pacf"]["alpha"], cfg["white_noise"]["ljung_box_lags"]
    )
    assert summary["n_lags_outside"] > summary["expected_lags_outside_by_chance"] * 3
    assert all(p < 0.05 for p in summary["ljung_box_p_values"].values())


def test_comparison_keeps_each_series_bound() -> None:
    cfg = load_config()
    acf_cfg = cfg["acf_pacf"]
    noise_cfg = cfg["white_noise"]
    noise = generate_white_noise(
        noise_cfg["n_samples"], noise_cfg["mean"], noise_cfg["std"], noise_cfg["random_seed"]
    )
    _, clean_df = load_or_prepare_dataset(cfg, LAB_DIR, force_download=False)
    series = clean_df[cfg["dataset"]["value_column"]].astype(float)

    noise_table, noise_bound = compute_series_acf(noise, acf_cfg)
    series_table, series_bound = compute_series_acf(series, acf_cfg)

    comparison = build_acf_comparison(noise_table, noise_bound, series_table, series_bound)
    assert list(comparison.columns) == [
        "lag",
        "acf_white_noise",
        "bound_white_noise",
        "outside_white_noise",
        "acf_airpassengers",
        "bound_airpassengers",
        "outside_airpassengers",
    ]
    assert len(comparison) == acf_cfg["max_lags"]
