from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd
from statsmodels.stats.diagnostic import acorr_ljungbox

from autocorrelation import compute_acf_pacf_table


def generate_white_noise(
    n_samples: int, mean: float, std: float, random_seed: int
) -> pd.Series:
    values = np.random.default_rng(random_seed).normal(loc=mean, scale=std, size=n_samples)
    return pd.Series(values, name="white_noise")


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


def build_acf_comparison(
    noise_table: pd.DataFrame,
    noise_bound: float,
    series_table: pd.DataFrame,
    series_bound: float,
) -> pd.DataFrame:
    columns = {"lag": noise_table.loc[noise_table["lag"] > 0, "lag"].to_numpy()}
    for name, table, bound in (
        ("white_noise", noise_table, noise_bound),
        ("airpassengers", series_table, series_bound),
    ):
        tested = table[table["lag"] > 0]
        columns[f"acf_{name}"] = tested["ACF"].to_numpy()
        columns[f"bound_{name}"] = round(float(bound), 4)
        columns[f"outside_{name}"] = tested["ACF_significant_95pct"].to_numpy()
    return pd.DataFrame(columns)
