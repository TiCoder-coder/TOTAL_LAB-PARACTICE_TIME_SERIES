"""Unit tests for `data_quality` submodules."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

LAB_DIR = Path(__file__).resolve().parents[3]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))

from data_quality.detection import (  # noqa: E402
    compare_outlier_detections,
    detect_iqr_outliers,
    detect_rolling_outliers,
    detect_zscore_outliers,
)
from data_quality.imputation import (  # noqa: E402
    evaluate_imputation,
    impute_forward_fill,
    impute_interpolation,
)
from data_quality.missing import simulate_missing_values, summarize_missing_values  # noqa: E402
from data_quality.rolling import compute_rolling_statistics  # noqa: E402
from data_quality.treatment import simulate_outliers, treat_outliers  # noqa: E402


def _monthly(values: list[float]) -> pd.Series:
    index = pd.date_range("2000-01-01", periods=len(values), freq="MS")
    return pd.Series(values, index=index, name="Passengers", dtype=float)


def _air_like(n: int = 60) -> pd.Series:
    values = [100.0 + 2.0 * i + 10.0 * np.sin(2 * np.pi * i / 12) for i in range(n)]
    return _monthly(values)


def test_missing_simulation_reproducible_and_disjoint() -> None:
    series = _air_like()
    c1, m1 = simulate_missing_values(series, 0.1, random_seed=42)
    c2, m2 = simulate_missing_values(series, 0.1, random_seed=42)

    pd.testing.assert_series_equal(c1, c2)
    pd.testing.assert_series_equal(m1, m2)
    assert int(m1.sum()) == int(c1.isna().sum())
    assert not bool(m1.iloc[0]) and not bool(m1.iloc[-1])  # boundaries preserved

    summary = summarize_missing_values(c1)
    assert summary["n_missing"] == int(m1.sum())
    assert 0.0 < summary["missing_ratio"] < 1.0


def test_imputation_and_evaluation() -> None:
    series = _monthly([1.0, 2.0, np.nan, 4.0, 5.0])
    assert impute_forward_fill(series).iloc[2] == 2.0
    assert impute_interpolation(series, method="linear").iloc[2] == 3.0
    # "time" weights by real timestamp distance, so month lengths matter (not exactly 3.0).
    assert impute_interpolation(series, method="time").iloc[2] == pytest.approx(3.0, rel=0.02)

    truth = _monthly([1.0, 2.0, 3.0, 4.0, 5.0])
    mask = pd.Series([False, False, True, False, False], index=truth.index)
    metrics = evaluate_imputation(truth, impute_interpolation(series, method="linear"), mask)
    assert metrics["n_masked"] == 1
    assert metrics["mae"] == pytest.approx(0.0)

    with pytest.raises(ValueError):
        impute_interpolation(series, method="cubic")


def test_rolling_statistics_known_values() -> None:
    table = compute_rolling_statistics(_monthly([1.0, 2.0, 3.0, 4.0]), window=2)
    assert table["rolling_mean"].iloc[1] == pytest.approx(1.5)
    assert table["rolling_std"].iloc[1] == pytest.approx(np.std([1.0, 2.0], ddof=1))

    with pytest.raises(ValueError):
        compute_rolling_statistics(_monthly([1.0, 2.0]), window=1, min_periods=2)


def test_detectors_flag_injected_spike() -> None:
    # Varying baseline is required: a constant window has zero std, so the rolling
    # detector correctly marks it "not evaluable" instead of flagging the spike.
    values = [10.0 + (i % 3) for i in range(30)]
    values[15] = 1000.0
    series = _monthly(values)

    rolling = detect_rolling_outliers(series, window=5)
    zscore = detect_zscore_outliers(series, z_threshold=2.5)
    iqr = detect_iqr_outliers(series)

    assert bool(rolling["rolling_outlier_flag"].iloc[15])
    assert bool(zscore["zscore_outlier_flag"].iloc[15])
    assert bool(iqr["iqr_outlier_flag"].iloc[15])


def test_compare_outlier_detections_precision_recall() -> None:
    series = _monthly([10.0] * 20)
    injected = pd.Series(False, index=series.index)
    injected.iloc[7] = True

    flags = {
        "a": injected.copy(),
        "b": pd.Series(False, index=series.index),
    }
    table = compare_outlier_detections(flags, injected=injected)
    assert table["n_detectors_flagging"].iloc[7] == 1
    assert table["a_precision"].dropna().iloc[0] == 1.0
    assert table["a_recall"].dropna().iloc[0] == 1.0

    with pytest.raises(ValueError):
        compare_outlier_detections({})


def test_outlier_simulation_and_treatment() -> None:
    series = _air_like()
    corrupted, truth = simulate_outliers(series, outlier_count=3, magnitude_in_std=4.0, random_seed=7)
    assert len(truth) == 3
    assert truth["is_injected_outlier"].all()

    injected_mask = pd.Series(corrupted.index.isin(truth.index), index=corrupted.index)
    treated, log = treat_outliers(corrupted, injected_mask)
    assert len(log) == int(injected_mask.sum()) == 3
    assert not treated.isna().any()
    assert not treated.loc[log.index].equals(corrupted.loc[log.index])
