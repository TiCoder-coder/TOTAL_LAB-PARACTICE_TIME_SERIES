import numpy as np
import pandas as pd


def validate_adf_input(
    series: pd.Series,
    alpha: float,
    regression: str,
    autolag: str | None,
    maxlag: int | None,
) -> None:
    if not isinstance(series, pd.Series):
        raise TypeError(f"Expected pd.Series, got {type(series).__name__}")
    values = series.to_numpy(dtype=float)
    if len(values) < 20:
        raise ValueError(f"ADF requires at least 20 observations, got {len(values)}")
    if not np.isfinite(values).all():
        raise ValueError("ADF requires finite values without NaN or inf")
    if np.nanstd(values) == 0:
        raise ValueError("ADF is undefined for a constant series")
    if not 0.0 < alpha < 1.0:
        raise ValueError(f"alpha must be in (0, 1), got {alpha}")
    if regression not in ("c", "ct", "n", "ctt"):
        raise ValueError(f"Unsupported regression: {regression}")
    if autolag not in ("AIC", "BIC", "t-stat", None):
        raise ValueError(f"Unsupported autolag: {autolag}")
    if maxlag is not None and (not isinstance(maxlag, int) or maxlag < 0):
        raise ValueError(f"maxlag must be None or a non-negative integer, got {maxlag}")
