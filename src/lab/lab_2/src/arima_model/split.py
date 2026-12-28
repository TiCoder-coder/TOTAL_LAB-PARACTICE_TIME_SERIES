from decimal import Decimal, ROUND_FLOOR

import pandas as pd

from .validation import validate_series_for_arima


def split_train_test(
    series: pd.Series,
    test_ratio: float,
) -> tuple[pd.Series, pd.Series]:
    clean = validate_series_for_arima(series, "series")
    if isinstance(test_ratio, bool) or not isinstance(test_ratio, (int, float)):
        raise TypeError(f"test_ratio must be a float in (0, 1), got {type(test_ratio).__name__}")
    ratio = float(test_ratio)
    if not 0.0 < ratio < 1.0:
        raise ValueError(f"test_ratio must be in (0, 1), got {test_ratio}")
    train_fraction = Decimal("1") - Decimal(str(ratio))
    n_train = int((Decimal(len(clean)) * train_fraction).to_integral_value(rounding=ROUND_FLOOR))
    if n_train < 1 or n_train >= len(clean):
        raise ValueError(
            f"Invalid split sizes for len={len(clean)} and test_ratio={test_ratio}: n_train={n_train}"
        )
    train = clean.iloc[:n_train].copy()
    test = clean.iloc[n_train:].copy()
    return train, test
