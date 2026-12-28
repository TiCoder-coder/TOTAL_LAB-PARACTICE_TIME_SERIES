import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from statsmodels.tsa.arima.model import ARIMA

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from arima_model import fit_arima, forecast_arima, split_train_test


def _synthetic_monthly_series(n: int = 204) -> pd.Series:
    rng = np.random.default_rng(42)
    index = pd.date_range("1991-07-01", periods=n, freq="MS")
    noise = rng.normal(loc=0.0, scale=0.8, size=n)
    diff_vals = np.zeros(n)
    for idx in range(1, n):
        diff_vals[idx] = 0.4 * diff_vals[idx - 1] + noise[idx] - 0.3 * noise[idx - 1]
    values = 5.0 + np.cumsum(diff_vals) + 0.05 * np.arange(n)
    return pd.Series(values, index=index, name="value")


def test_split_train_test_preserves_order_and_204_sizes():
    series = _synthetic_monthly_series(204)
    train, test = split_train_test(series, 0.2)
    assert len(train) == 163
    assert len(test) == 41
    assert train.index.is_monotonic_increasing
    assert test.index.is_monotonic_increasing
    assert train.index[-1] < test.index[0]
    assert train.index.intersection(test.index).empty
    assert pd.concat([train, test]).equals(series)


def test_split_train_test_rejects_invalid_inputs():
    series = _synthetic_monthly_series(40)
    with pytest.raises(ValueError, match="test_ratio"):
        split_train_test(series, 0.0)
    with pytest.raises(ValueError, match="test_ratio"):
        split_train_test(series, 1.0)
    with pytest.raises(ValueError, match="ascending chronological"):
        split_train_test(series.iloc[::-1], 0.2)
    broken = series.copy()
    broken.iloc[5] = np.nan
    with pytest.raises(ValueError, match="NaN"):
        split_train_test(broken, 0.2)


def test_fit_arima_contract_and_matches_statsmodels():
    series = _synthetic_monthly_series(160)
    train, _ = split_train_test(series, 0.2)
    fitted = fit_arima(train, (1, 1, 1))
    expected = ARIMA(train, order=(1, 1, 1)).fit()
    assert set(fitted.keys()) >= {"order", "aic", "bic", "converged", "trend", "warnings", "resid", "result"}
    assert fitted["order"] == (1, 1, 1)
    assert fitted["trend"] == "n"
    assert isinstance(fitted["converged"], bool)
    assert fitted["aic"] == pytest.approx(expected.aic)
    assert fitted["bic"] == pytest.approx(expected.bic)
    assert fitted["resid"].index.equals(train.index)

    fitted_d0 = fit_arima(train.diff().dropna(), (1, 0, 0))
    assert fitted_d0["trend"] == "c"


def test_fit_arima_rejects_invalid_order():
    series = _synthetic_monthly_series(50)
    with pytest.raises(ValueError, match="order"):
        fit_arima(series, (1, -1, 1))
    with pytest.raises(ValueError, match="order"):
        fit_arima(series, (1, 1))


def test_forecast_arima_matches_test_index_and_values():
    series = _synthetic_monthly_series(150)
    train, test = split_train_test(series, 0.2)
    fitted = fit_arima(train, (1, 1, 1))
    forecast = forecast_arima(fitted, len(test), test.index)
    expected = fitted["result"].forecast(steps=len(test))
    assert isinstance(forecast, pd.Series)
    assert len(forecast) == len(test)
    assert forecast.index.equals(test.index)
    assert forecast.to_numpy() == pytest.approx(expected.to_numpy())


def test_forecast_arima_rejects_mismatched_index_or_steps():
    series = _synthetic_monthly_series(80)
    train, test = split_train_test(series, 0.2)
    fitted = fit_arima(train, (1, 1, 0))
    with pytest.raises(ValueError, match="index length"):
        forecast_arima(fitted, len(test), test.index[:-1])
    with pytest.raises(ValueError, match="steps"):
        forecast_arima(fitted, 0, test.index[:0])
