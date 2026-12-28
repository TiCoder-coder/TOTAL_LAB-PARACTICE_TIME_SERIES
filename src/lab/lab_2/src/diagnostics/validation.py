import pandas as pd


def validate_series(series: pd.Series, nlags: int) -> pd.Series:
    if not isinstance(series, pd.Series):
        raise TypeError(f"Expected pd.Series, got {type(series).__name__}")
    if series.isna().any():
        raise ValueError("Series contains NaN")
    values = series.astype(float)
    if values.nunique() < 2:
        raise ValueError("Series is constant")
    if nlags < 1 or nlags >= len(values) / 2:
        raise ValueError(f"nlags must be in [1, {len(values) / 2}), got {nlags}")
    return values
