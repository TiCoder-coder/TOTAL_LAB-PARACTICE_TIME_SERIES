"""ACF and Ljung-Box based white-noise diagnostics."""

from __future__ import annotations

from typing import Any

import pandas as pd
from statsmodels.stats.diagnostic import acorr_ljungbox

from autocorrelation import compute_acf_pacf_table


def compute_series_acf(
    series: pd.Series, acf_config: dict[str, Any]
) -> tuple[pd.DataFrame, float]:
    return compute_acf_pacf_table(
        series,
        max_lags=acf_config["max_lags"],
        z_critical=acf_config["z_critical_95"],
        pacf_method=acf_config["pacf_method"],
        fft=acf_config["fft"],
    )


def summarize_white_noise_check(
    series: pd.Series,
    table: pd.DataFrame,
    bound: float,
    alpha: float,
    ljung_box_lags: list[int],
) -> dict[str, Any]:
    tested = table[table["lag"] > 0]
    outside = [int(lag) for lag in tested.loc[tested["ACF_significant_95pct"], "lag"]]
    p_values = acorr_ljungbox(series.astype(float), lags=list(ljung_box_lags))["lb_pvalue"]
    return {
        "n_observations": int(len(series)),
        "mean": float(series.mean()),
        "std": float(series.std()),
        "confidence_bound_95pct": float(bound),
        "n_lags_tested": int(len(tested)),
        "n_lags_outside": len(outside),
        "lags_outside": outside,
        "expected_lags_outside_by_chance": float(alpha * len(tested)),
        "max_abs_acf": float(tested["ACF"].abs().max()),
        "ljung_box_p_values": {
            str(lag): float(p_value) for lag, p_value in zip(ljung_box_lags, p_values)
        },
    }
