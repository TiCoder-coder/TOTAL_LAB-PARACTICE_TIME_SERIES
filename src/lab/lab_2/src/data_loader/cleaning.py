from typing import Any

import pandas as pd


def _parse_raw_frame(raw_df: pd.DataFrame, dataset_cfg: dict[str, Any]) -> pd.Series:
    date_col = dataset_cfg["date_column"]
    value_col = dataset_cfg["value_column"]
    missing = [col for col in (date_col, value_col) if col not in raw_df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")

    dates = pd.to_datetime(
        raw_df[date_col], format=dataset_cfg["date_format"], errors="coerce"
    )
    if dates.isna().any():
        raise ValueError(f"Cannot parse dates in column '{date_col}'")
    if dates.duplicated().any():
        raise ValueError(f"Duplicate dates found in column '{date_col}'")

    values = pd.to_numeric(raw_df[value_col], errors="coerce")
    if values.isna().any():
        raise ValueError(f"NaN or non-numeric values found in column '{value_col}'")

    series = pd.Series(
        values.to_numpy(dtype="float64"),
        index=pd.DatetimeIndex(dates, name=date_col),
        name="value",
    )
    return series.sort_index()


def clean_series(raw_df: pd.DataFrame, dataset_cfg: dict[str, Any]) -> pd.Series:
    series = _parse_raw_frame(raw_df, dataset_cfg)
    freq = dataset_cfg["freq"]
    full_index = pd.date_range(series.index.min(), series.index.max(), freq=freq)
    if not series.index.equals(full_index):
        raise ValueError(f"Missing months in series for frequency '{freq}'")
    series = series.asfreq(freq)
    if series.isna().any():
        raise ValueError(f"Missing values after converting to frequency '{freq}'")

    expected_n = int(dataset_cfg["expected_observations"])
    expected_start = pd.Timestamp(dataset_cfg["expected_start"])
    expected_end = pd.Timestamp(dataset_cfg["expected_end"])
    if len(series) != expected_n:
        raise ValueError(
            f"Expected {expected_n} observations, got {len(series)}"
        )
    if series.index[0] != expected_start or series.index[-1] != expected_end:
        raise ValueError(
            f"Expected range {expected_start.date()} to {expected_end.date()}, "
            f"got {series.index[0].date()} to {series.index[-1].date()}"
        )
    return series
