import sys
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd
import pytest

matplotlib.use("Agg")

LAB_DIR = Path(__file__).resolve().parents[2]
SRC_DIR = LAB_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from arima_model import split_train_test
from sarima_model import compare_models, fit_sarima, forecast_sarima
from visualization import plot_model_comparison


def _synthetic_seasonal_series(n_obs: int = 144) -> pd.Series:
    rng = np.random.default_rng(42)
    index = pd.date_range("1949-01-01", periods=n_obs, freq="MS")
    t = np.arange(n_obs, dtype=float)
    values = 100.0 + 2.0 * t + 25.0 * np.sin(2.0 * np.pi * t / 12.0) + rng.normal(0, 1.5, n_obs)
    return pd.Series(values, index=index, name="Passengers")


def test_split_80_20_gives_115_train_and_29_test() -> None:
    series = _synthetic_seasonal_series(144)
    train, test = split_train_test(series, 0.2)
    assert len(train) == 115
    assert len(test) == 29
    assert train.index[-1] == pd.Timestamp("1958-07-01")
    assert test.index[0] == pd.Timestamp("1958-08-01")
    assert test.index[-1] == pd.Timestamp("1960-12-01")


def test_fit_and_forecast_sarima_contract() -> None:
    series = _synthetic_seasonal_series(144)
    train, test = split_train_test(series, 0.2)
    fit = fit_sarima(train, order=(1, 1, 1), seasonal_order=(1, 1, 1, 12))
    expected_keys = {"order", "seasonal_order", "aic", "bic", "converged", "warnings", "resid", "result"}
    assert expected_keys.issubset(fit.keys())
    assert fit["order"] == (1, 1, 1)
    assert fit["seasonal_order"] == (1, 1, 1, 12)
    assert len(fit["resid"]) == len(train)
    forecast = forecast_sarima(fit, steps=len(test), index=test.index)
    assert len(forecast) == len(test)
    assert forecast.index.equals(test.index)
    assert not forecast.isna().any()


def test_fit_sarima_rejects_invalid_seasonal_order() -> None:
    series = _synthetic_seasonal_series(144)
    train, _ = split_train_test(series, 0.2)
    with pytest.raises(ValueError, match="seasonal_order"):
        fit_sarima(train, order=(1, 1, 1), seasonal_order=(1, 1, 1))


def test_compare_models_sorts_by_rmse_ascending() -> None:
    rows = {
        "ARIMA(1,1,1)": {"mae": 40.0, "rmse": 50.0, "mape": 10.0},
        "SARIMA(1,1,1)(1,1,1)[12]": {"mae": 15.0, "rmse": 20.0, "mape": 4.0},
    }
    df = compare_models(rows)
    assert list(df["model"]) == ["SARIMA(1,1,1)(1,1,1)[12]", "ARIMA(1,1,1)"]
    assert list(df["rmse"]) == [20.0, 50.0]


def test_plot_model_comparison_renders_all_series() -> None:
    series = _synthetic_seasonal_series(144)
    train, test = split_train_test(series, 0.2)
    forecasts = {
        "ARIMA(1,1,1)": test + 5.0,
        "SARIMA(1,1,1)(1,1,1)[12]": test - 2.0,
    }
    fig = plot_model_comparison(train, test, forecasts)
    assert len(fig.axes) == 1
    assert len(fig.axes[0].get_lines()) == 5
