from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from evaluation import baseline_row, mae, rmse, seasonal_naive_forecast, single_seed_table, summarize_runs


def test_p1_mae_and_rmse_known_values() -> None:
    actual = np.array([1.0, 2.0, 3.0, 4.0])
    forecast = np.array([2.0, 2.0, 1.0, 4.0])
    assert mae(actual, forecast) == pytest.approx(0.75)
    assert rmse(actual, forecast) == pytest.approx(np.sqrt(1.25))


def test_p1_seasonal_naive_repeats_last_cycle() -> None:
    values = np.array([1.0, 2.0, 3.0, 10.0, 20.0, 30.0])
    result = seasonal_naive_forecast(values, horizon=5, period=3)
    np.testing.assert_allclose(result, [10.0, 20.0, 30.0, 10.0, 20.0])


def test_p1_seasonal_naive_with_one_full_year_is_last_year() -> None:
    values = np.arange(24, dtype=float)
    np.testing.assert_allclose(seasonal_naive_forecast(values, 12, 12), values[-12:])
    with pytest.raises(ValueError):
        seasonal_naive_forecast(values[:5], 12, 12)


def _runs() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "model": ["lstm"] * 3 + ["transformer"] * 3,
            "variant": ["univariate"] * 6,
            "seed": [42, 43, 44] * 2,
            "mae": [10.0, 20.0, 30.0, 5.0, 5.0, 5.0],
            "rmse": [12.0, 22.0, 32.0, 6.0, 6.0, 6.0],
            "n_parameters": [100] * 3 + [200] * 3,
            "train_seconds": [1.0, 2.0, 3.0, 4.0, 4.0, 4.0],
        }
    )


def test_p1_summarize_runs_uses_sample_std() -> None:
    summary = summarize_runs(_runs()).set_index("model")
    assert summary.loc["lstm", "mae_mean"] == pytest.approx(20.0)
    assert summary.loc["lstm", "mae_std"] == pytest.approx(10.0)
    assert summary.loc["transformer", "mae_std"] == pytest.approx(0.0)
    assert summary.loc["lstm", "n_seeds"] == 3
    assert summary.loc["transformer", "n_parameters"] == 200


def test_p1_single_seed_table_and_baseline_row() -> None:
    table = single_seed_table(_runs(), 42)
    assert list(table["model"]) == ["lstm", "transformer"]
    assert list(table["mae"]) == [10.0, 5.0]
    row = baseline_row(np.array([1.0, 3.0]), np.array([2.0, 2.0]))
    assert row["model"] == "seasonal_naive"
    assert row["mae_mean"] == pytest.approx(1.0)
    assert row["mae_std"] == 0.0
