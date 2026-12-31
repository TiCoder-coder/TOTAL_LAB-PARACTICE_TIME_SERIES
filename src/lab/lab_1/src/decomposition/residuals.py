"""Residual white-noise evaluation for decomposition results."""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd

from white_noise import compute_series_acf, summarize_white_noise_check

from .validation import _validate_positive_series


def evaluate_residual_white_noise(
    resid: pd.Series,
    acf_config: dict[str, Any],
    ljung_box_lags: list[int],
    log_transform: bool = False,
) -> tuple[pd.DataFrame, float, dict[str, Any]]:
    n_dropped_nan = int(resid.isna().sum())
    clean_resid = resid.dropna().astype(float)
    if log_transform:
        clean_resid = _validate_positive_series(clean_resid, "log residual check")
        clean_resid = pd.Series(
            np.log(clean_resid.to_numpy()),
            index=clean_resid.index,
            name=clean_resid.name,
        )

    table, bound = compute_series_acf(clean_resid, acf_config)
    summary = summarize_white_noise_check(
        clean_resid,
        table,
        bound,
        acf_config["alpha"],
        ljung_box_lags,
    )
    summary["n_dropped_nan"] = n_dropped_nan
    summary["acf_at_lags"] = {
        str(lag): float(table.loc[lag, "ACF"])
        for lag in (1, 12, 24, 36, 40)
        if lag <= int(table["lag"].max())
    }
    return table, bound, summary
