from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from settings_loader import load_settings
from window_dataset import build_feature_frame, inverse_target, prepare_windowed_data


def _ramp(n: int = 144) -> pd.Series:
    index = pd.date_range("1949-01-01", periods=n, freq="MS")
    return pd.Series(np.arange(n, dtype=float) + 100.0, index=index, name="Passengers")


def test_p1_univariate_shapes() -> None:
    data = prepare_windowed_data(_ramp(), load_settings(), "univariate")
    assert data.x_train.shape == (97, 24, 1)
    assert data.y_train.shape == (97, 12)
    assert data.x_test.shape == (1, 24, 1)
    assert data.y_test.shape == (1, 12)
    assert data.feature_names == ("passengers",)


def test_p1_multivariate_shapes_and_names() -> None:
    data = prepare_windowed_data(_ramp(), load_settings(), "multivariate")
    assert data.x_train.shape == (97, 24, 5)
    assert data.feature_names == ("passengers", "month_sin", "month_cos", "year", "rolling_mean_12")


def test_p1_train_targets_end_before_test_start() -> None:
    series = _ramp()
    data = prepare_windowed_data(series, load_settings(), "univariate")
    last_train_target = inverse_target(data.y_train[-1], data)
    assert last_train_target[-1] == pytest.approx(series.iloc[131])
    assert data.test_target_dates[0] == series.index[132]
    assert data.test_input_dates[0] == series.index[108]
    assert data.test_input_dates[-1] == series.index[131]
    np.testing.assert_allclose(data.test_target_raw, series.to_numpy()[132:])
    np.testing.assert_allclose(inverse_target(data.y_test[0], data), series.to_numpy()[132:], rtol=1e-5)


def test_p1_scaling_uses_train_months_only() -> None:
    series = _ramp()
    settings = load_settings()
    baseline = prepare_windowed_data(series, settings, "multivariate")
    changed = series.copy()
    changed.iloc[132:] = changed.iloc[132:] * 10.0
    altered = prepare_windowed_data(changed, settings, "multivariate")
    assert altered.target_mean == pytest.approx(baseline.target_mean)
    assert altered.target_std == pytest.approx(baseline.target_std)
    np.testing.assert_allclose(altered.x_train, baseline.x_train)
    np.testing.assert_allclose(altered.y_train, baseline.y_train)
    assert baseline.target_mean == pytest.approx(float(series.iloc[:132].mean()))


def test_p1_rolling_mean_uses_only_past_values() -> None:
    series = _ramp()
    frame = build_feature_frame(series, 12)
    assert frame["rolling_mean_12"].iloc[0] == pytest.approx(series.iloc[0])
    assert frame["rolling_mean_12"].iloc[20] == pytest.approx(series.iloc[9:21].mean())
    changed = series.copy()
    changed.iloc[100:] = 0.0
    altered = build_feature_frame(changed, 12)
    np.testing.assert_allclose(altered["rolling_mean_12"].iloc[:100], frame["rolling_mean_12"].iloc[:100])


def test_p1_month_features_are_cyclic() -> None:
    frame = build_feature_frame(_ramp(), 12)
    assert frame["month_sin"].iloc[0] == pytest.approx(frame["month_sin"].iloc[12])
    assert frame["month_cos"].iloc[0] == pytest.approx(1.0)
    assert (frame["month_sin"] ** 2 + frame["month_cos"] ** 2).round(6).eq(1.0).all()


def test_p1_unknown_variant_and_short_series_rejected() -> None:
    settings = load_settings()
    with pytest.raises(KeyError):
        prepare_windowed_data(_ramp(), settings, "bivariate")
    with pytest.raises(ValueError):
        prepare_windowed_data(_ramp(40), settings, "univariate")
