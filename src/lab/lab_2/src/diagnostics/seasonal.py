import pandas as pd


def seasonal_lag_summary(
    table: pd.DataFrame,
    period: int = 12,
    n_cycles: int = 3,
) -> pd.DataFrame:
    required_cols = {"lag", "acf", "pacf", "acf_outside_ci", "pacf_outside_ci"}
    missing = required_cols - set(table.columns)
    if missing:
        raise ValueError(f"table missing required columns: {sorted(missing)}")
    if period < 1:
        raise ValueError(f"period must be positive, got {period}")
    if n_cycles < 1:
        raise ValueError(f"n_cycles must be positive, got {n_cycles}")
    target_lags = [period * cycle for cycle in range(1, n_cycles + 1)]
    subset = table.loc[table["lag"].isin(target_lags), [
        "lag",
        "acf",
        "pacf",
        "acf_outside_ci",
        "pacf_outside_ci",
    ]].copy()
    return subset.sort_values("lag").reset_index(drop=True)
