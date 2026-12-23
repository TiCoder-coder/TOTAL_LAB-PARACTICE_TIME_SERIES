"""Aggregate multi-method decomposition report."""

from __future__ import annotations

from typing import Any

import pandas as pd
from statsmodels.tsa.seasonal import DecomposeResult

from .method import _summarize_single_method


def summarize_decomposition(
    series: pd.Series,
    stl_raw_result: DecomposeResult,
    classical_result: DecomposeResult,
    config: dict[str, Any],
    stl_log_result: DecomposeResult | None = None,
) -> tuple[dict[str, Any], dict[str, tuple[pd.DataFrame, float]]]:
    decomp_cfg = config["decomposition"]
    acf_cfg = config["acf_pacf"]
    ljung_box_lags = config["white_noise"]["ljung_box_lags"]

    methods: dict[str, Any] = {}
    residual_tables: dict[str, tuple[pd.DataFrame, float]] = {}

    stl_raw_payload, stl_raw_table, stl_raw_bound = _summarize_single_method(
        stl_raw_result,
        model="additive",
        acf_config=acf_cfg,
        ljung_box_lags=ljung_box_lags,
    )
    methods["stl_raw"] = stl_raw_payload
    residual_tables["stl_raw"] = (stl_raw_table, stl_raw_bound)

    if stl_log_result is not None:
        stl_log_payload, stl_log_table, stl_log_bound = _summarize_single_method(
            stl_log_result,
            model="additive",
            acf_config=acf_cfg,
            ljung_box_lags=ljung_box_lags,
        )
        methods["stl_log"] = stl_log_payload
        residual_tables["stl_log"] = (stl_log_table, stl_log_bound)

    classical_model = decomp_cfg["classical_model"]
    classical_payload, classical_table, classical_bound = _summarize_single_method(
        classical_result,
        model=classical_model,
        acf_config=acf_cfg,
        ljung_box_lags=ljung_box_lags,
    )
    classical_key = f"classical_{classical_model}"
    methods[classical_key] = classical_payload
    residual_tables[classical_key] = (classical_table, classical_bound)

    yearly_observed = series.astype(float).groupby(series.index.year).agg(["min", "max", "mean"])
    yearly_observed["amplitude"] = yearly_observed["max"] - yearly_observed["min"]
    first_year = int(yearly_observed.index.min())
    last_year = int(yearly_observed.index.max())

    summary = {
        "exercise": "LAB1-EX3",
        "dataset": config["dataset"]["kaggle_slug"],
        "n_observations": int(len(series)),
        "period": f"{series.index.min():%Y-%m} -> {series.index.max():%Y-%m}",
        "config": {
            "seasonal_period": int(decomp_cfg["seasonal_period"]),
            "stl_robust": bool(decomp_cfg["stl_robust"]),
            "stl_include_log": bool(decomp_cfg.get("stl_include_log", False)),
            "classical_model": classical_model,
            "max_lags": int(acf_cfg["max_lags"]),
            "alpha": float(acf_cfg["alpha"]),
            "ljung_box_lags": [int(lag) for lag in ljung_box_lags],
        },
        "observed_yearly_growth": {
            "first_year": first_year,
            "last_year": last_year,
            "first_year_mean": round(float(yearly_observed.loc[first_year, "mean"]), 2),
            "last_year_mean": round(float(yearly_observed.loc[last_year, "mean"]), 2),
            "mean_growth_ratio": round(
                float(yearly_observed.loc[last_year, "mean"] / yearly_observed.loc[first_year, "mean"]),
                2,
            ),
            "first_year_amplitude": round(float(yearly_observed.loc[first_year, "amplitude"]), 2),
            "last_year_amplitude": round(float(yearly_observed.loc[last_year, "amplitude"]), 2),
            "amplitude_growth_ratio": round(
                float(yearly_observed.loc[last_year, "amplitude"] / yearly_observed.loc[first_year, "amplitude"]),
                2,
            ),
        },
        "methods": methods,
    }
    return summary, residual_tables
