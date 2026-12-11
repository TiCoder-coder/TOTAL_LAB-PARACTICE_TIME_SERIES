from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

LAB_DIR = Path(__file__).resolve().parents[2]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))

from data_quality import (  # noqa: E402
    compare_outlier_detections,
    compute_rolling_statistics,
    detect_iqr_outliers,
    detect_rolling_outliers,
    detect_zscore_outliers,
    evaluate_imputation,
    impute_forward_fill,
    impute_interpolation,
    simulate_missing_values,
    simulate_outliers,
    summarize_missing_values,
    treat_outliers,
)


def _monthly_series(values: list[float]) -> pd.Series:
    index = pd.date_range("2000-01-01", periods=len(values), freq="MS")
    return pd.Series(values, index=index, name="Passengers")


def _air_like_series(n: int = 60) -> pd.Series:
    index = pd.date_range("2000-01-01", periods=n, freq="MS")
    values = 100 + 2.5 * np.arange(n) + 10 * np.sin(2 * np.pi * np.arange(n) / 12)
    return pd.Series(values, index=index, name="Passengers")


def test_simulate_missing_values_is_reproducible_and_preserves_input() -> None:
    series = _air_like_series()
    original = series.copy()

    corrupted_a, mask_a = simulate_missing_values(series, 0.1, random_seed=42)
    corrupted_b, mask_b = simulate_missing_values(series, 0.1, random_seed=42)

    pd.testing.assert_series_equal(corrupted_a, corrupted_b)
    pd.testing.assert_series_equal(mask_a, mask_b)
    pd.testing.assert_series_equal(series, original)
    assert int(mask_a.sum()) == int(round(0.1 * len(series)))
    assert corrupted_a.isna().equals(mask_a)
    assert mask_a.iloc[0] is np.False_ or not mask_a.iloc[0]
    assert not mask_a.iloc[-1]
    assert corrupted_a.index.equals(series.index)


def test_simulate_missing_values_uses_no_duplicate_positions() -> None:
    series = _air_like_series()
    _, mask = simulate_missing_values(series, 0.2, random_seed=7)
    assert mask.sum() == len(set(mask[mask].index))


def test_simulate_missing_values_zero_ratio_and_invalid_ratio() -> None:
    series = _air_like_series()
    corrupted, mask = simulate_missing_values(series, 0.0, random_seed=42)
    assert int(mask.sum()) == 0
    pd.testing.assert_series_equal(corrupted, series)

    with pytest.raises(ValueError):
        simulate_missing_values(series, 1.0, random_seed=42)
    with pytest.raises(ValueError):
        simulate_missing_values(series, -0.1, random_seed=42)


def test_summarize_missing_values_counts_and_positions() -> None:
    series = _monthly_series([10.0, np.nan, 30.0, np.nan])
    summary = summarize_missing_values(series)
    assert summary["n_observations"] == 4
    assert summary["n_missing"] == 2
    assert summary["missing_ratio"] == pytest.approx(0.5)
    assert summary["missing_timestamps"] == ["2000-02-01 00:00:00", "2000-04-01 00:00:00"]


def test_summarize_missing_values_without_missing() -> None:
    summary = summarize_missing_values(_monthly_series([1.0, 2.0, 3.0]))
    assert summary["n_missing"] == 0
    assert summary["missing_timestamps"] == []


def test_forward_fill_expected_values_and_leading_nan() -> None:
    series = _monthly_series([10.0, np.nan, 30.0, np.nan, 50.0])
    filled = impute_forward_fill(series)
    assert filled.tolist() == [10.0, 10.0, 30.0, 30.0, 50.0]

    leading = _monthly_series([np.nan, np.nan, 30.0])
    filled_leading = impute_forward_fill(leading)
    assert np.isnan(filled_leading.iloc[0]) and filled_leading.iloc[2] == 30.0

    trailing = _monthly_series([10.0, np.nan])
    assert impute_forward_fill(trailing).tolist() == [10.0, 10.0]
    pd.testing.assert_series_equal(impute_forward_fill(_monthly_series([1.0, 2.0])), _monthly_series([1.0, 2.0]))


def test_forward_fill_preserves_observed_values_and_index() -> None:
    series = _monthly_series([10.0, np.nan, 30.0])
    filled = impute_forward_fill(series)
    assert filled.iloc[0] == series.iloc[0] and filled.iloc[2] == series.iloc[2]
    assert filled.index.equals(series.index)
    assert int(series.isna().sum()) == 1


def test_interpolation_linear_expected_values() -> None:
    series = _monthly_series([10.0, np.nan, 30.0, np.nan, 50.0])
    filled = impute_interpolation(series, method="linear")
    assert filled.tolist() == pytest.approx([10.0, 20.0, 30.0, 40.0, 50.0])


def test_interpolation_time_differs_on_non_uniform_timestamps() -> None:
    index = pd.DatetimeIndex(["2000-01-01", "2000-02-01", "2000-05-01"])
    series = pd.Series([0.0, np.nan, 120.0], index=index)
    time_based = impute_interpolation(series, method="time")
    position_based = impute_interpolation(series, method="linear")
    assert time_based.iloc[1] == pytest.approx(120.0 * 31 / 121)
    assert position_based.iloc[1] == pytest.approx(60.0)
    assert time_based.iloc[1] != pytest.approx(position_based.iloc[1])


def test_interpolation_limit_area_inside_keeps_boundaries_missing() -> None:
    series = _monthly_series([np.nan, 10.0, np.nan, 40.0, np.nan])
    inside = impute_interpolation(series, method="linear", limit_area="inside")
    assert np.isnan(inside.iloc[0]) and np.isnan(inside.iloc[-1])
    assert inside.iloc[2] == pytest.approx(25.0)


def test_interpolation_invalid_method() -> None:
    with pytest.raises(ValueError):
        impute_interpolation(_monthly_series([1.0, np.nan, 3.0]), method="quadratic")


def test_evaluate_imputation_known_mae_rmse() -> None:
    truth = _monthly_series([10.0, 20.0, 30.0, 40.0])
    candidate = _monthly_series([10.0, 22.0, 28.0, 40.0])
    mask = pd.Series([False, True, True, False], index=truth.index)
    result = evaluate_imputation(truth, candidate, mask)
    assert result["n_masked"] == 2
    assert result["n_recovered"] == 2
    assert result["n_evaluated"] == 2
    assert result["mae"] == pytest.approx(2.0)
    assert result["rmse"] == pytest.approx(2.0)
    assert result["recovery_coverage"] == pytest.approx(1.0)


def test_evaluate_imputation_reports_unrecovered_positions() -> None:
    truth = _monthly_series([10.0, 20.0, 30.0])
    candidate = _monthly_series([10.0, np.nan, 30.0])
    mask = pd.Series([False, True, False], index=truth.index)
    result = evaluate_imputation(truth, candidate, mask)
    assert result["n_recovered"] == 0
    assert result["n_remaining_missing"] == 1
    assert result["recovery_coverage"] == pytest.approx(0.0)
    assert result["mae"] is None and result["rmse"] is None


def test_evaluate_imputation_empty_mask_returns_none_metrics() -> None:
    truth = _monthly_series([1.0, 2.0])
    mask = pd.Series([False, False], index=truth.index)
    result = evaluate_imputation(truth, truth, mask)
    assert result["mae"] is None and result["rmse"] is None
    assert result["recovery_coverage"] is None


def test_compute_rolling_statistics_known_values() -> None:
    series = _monthly_series([1.0, 2.0, 3.0, 4.0])
    table = compute_rolling_statistics(series, window=3, min_periods=3, ddof=1)
    assert np.isnan(table["rolling_mean"].iloc[0])
    assert table["rolling_mean"].iloc[2] == pytest.approx(2.0)
    assert table["rolling_variance"].iloc[2] == pytest.approx(1.0)
    assert table["rolling_std"].iloc[2] == pytest.approx(1.0)
    assert table["rolling_mean"].iloc[3] == pytest.approx(3.0)


def test_compute_rolling_statistics_ddof_zero_differs() -> None:
    series = _monthly_series([1.0, 2.0, 3.0])
    table = compute_rolling_statistics(series, window=3, min_periods=3, ddof=0)
    assert table["rolling_variance"].iloc[2] == pytest.approx(2 / 3)


def test_compute_rolling_statistics_invalid_window() -> None:
    series = _monthly_series([1.0, 2.0])
    with pytest.raises(ValueError):
        compute_rolling_statistics(series, window=0)
    with pytest.raises(ValueError):
        compute_rolling_statistics(series, window=3, min_periods=5)


def test_detect_rolling_outliers_flags_artificial_spike() -> None:
    series = _air_like_series(36)
    series.iloc[30] = series.iloc[30] + 500.0
    table = detect_rolling_outliers(series, window=12, min_periods=12, z_threshold=3.0)
    assert bool(table["rolling_outlier_flag"].iloc[30]) is True
    assert bool(table["rolling_evaluable"].iloc[30]) is True
    assert not table["rolling_evaluable"].iloc[:12].any()
    assert not table["rolling_outlier_flag"].iloc[:13].any()


def test_detect_rolling_outliers_constant_series_is_not_evaluable() -> None:
    table = detect_rolling_outliers(_monthly_series([5.0] * 20), window=6, min_periods=6)
    assert not table["rolling_evaluable"].any()
    assert not table["rolling_outlier_flag"].any()


def test_detect_zscore_outliers_flags_spike_and_handles_constant() -> None:
    series = _monthly_series([10.0] * 24)
    series.iloc[10] = 80.0
    table = detect_zscore_outliers(series, z_threshold=2.5)
    assert bool(table["zscore_outlier_flag"].iloc[10]) is True

    constant = detect_zscore_outliers(_monthly_series([5.0] * 10), z_threshold=3.0)
    assert not constant["zscore_outlier_flag"].any()
    assert (constant["zscore"].dropna() == 0.0).all()


def test_detect_zscore_outliers_missing_values_not_evaluable() -> None:
    series = _monthly_series([1.0, np.nan, 3.0, 4.0])
    table = detect_zscore_outliers(series, z_threshold=1.0)
    assert bool(table["zscore_evaluable"].iloc[1]) is False
    assert np.isnan(table["zscore"].iloc[1])
    assert bool(table["zscore_outlier_flag"].iloc[1]) is False


def test_detect_iqr_outliers_bounds_and_degenerate_case() -> None:
    series = _monthly_series([1.0, 2.0, 3.0, 4.0, 5.0, 100.0])
    table = detect_iqr_outliers(series, iqr_multiplier=1.5)
    assert bool(table["iqr_outlier_flag"].iloc[5]) is True
    assert table["lower_bound"].iloc[0] < table["upper_bound"].iloc[0]

    degenerate = detect_iqr_outliers(_monthly_series([7.0] * 6), iqr_multiplier=1.5)
    assert degenerate["iqr"].iloc[0] == 0.0
    assert not degenerate["iqr_outlier_flag"].any()


def test_detect_iqr_outliers_invalid_multiplier() -> None:
    with pytest.raises(ValueError):
        detect_iqr_outliers(_monthly_series([1.0, 2.0]), iqr_multiplier=0.0)


def test_simulate_outliers_reproducible_and_ground_truth_consistent() -> None:
    series = _air_like_series(48)
    original = series.copy()
    corrupted_a, truth_a = simulate_outliers(series, 3, 5.0, random_seed=42)
    corrupted_b, truth_b = simulate_outliers(series, 3, 5.0, random_seed=42)

    pd.testing.assert_series_equal(corrupted_a, corrupted_b)
    pd.testing.assert_frame_equal(truth_a, truth_b)
    pd.testing.assert_series_equal(series, original)
    assert len(truth_a) == 3
    assert truth_a["is_injected_outlier"].all()
    assert corrupted_a.index.equals(series.index)
    changed = corrupted_a != series
    assert int(changed.sum()) == 3
    assert set(corrupted_a.index[changed]) == set(truth_a.index)
    np.testing.assert_allclose(
        truth_a["injected_value"] - truth_a["original_value"],
        truth_a["injection_delta"],
    )


def test_simulate_outliers_rejects_too_short_series() -> None:
    with pytest.raises(ValueError):
        simulate_outliers(_monthly_series([1.0, 2.0, 3.0]), outlier_count=3, magnitude_in_std=5.0, random_seed=42)


def test_compare_outlier_detections_overlap_and_metrics() -> None:
    index = pd.date_range("2000-01-01", periods=5, freq="MS")
    injected = pd.Series([False, True, False, False, False], index=index)
    rolling = pd.Series([False, True, False, True, False], index=index)
    zscore = pd.Series([False, True, False, False, False], index=index)

    table = compare_outlier_detections({"rolling": rolling, "zscore": zscore}, injected)
    assert table.loc[index[1], "rolling_detected_injected"]
    assert table.loc[index[1], "n_detectors_flagging"] == 2
    assert table.loc[index[3], "n_detectors_flagging"] == 1
    assert table["rolling_precision"].iloc[0] == pytest.approx(0.5)
    assert table["rolling_recall"].iloc[0] == pytest.approx(1.0)
    assert table["zscore_precision"].iloc[0] == pytest.approx(1.0)


def test_compare_outlier_detections_requires_aligned_masks() -> None:
    a = pd.Series([True], index=pd.date_range("2000-01-01", periods=1, freq="MS"))
    b = pd.Series([True], index=pd.date_range("2001-01-01", periods=1, freq="MS"))
    with pytest.raises(ValueError):
        compare_outlier_detections({"a": a, "b": b})


def test_treat_outliers_replaces_only_flagged_positions() -> None:
    series = _monthly_series([1.0, 2.0, 3.0, 100.0, 5.0, 6.0])
    original = series.copy()
    mask = pd.Series([False, False, False, True, False, False], index=series.index)

    treated, log = treat_outliers(series, mask, method="linear")
    pd.testing.assert_series_equal(series, original)
    assert treated.iloc[3] == pytest.approx(4.0)
    assert treated.drop(treated.index[3]).equals(series.drop(series.index[3]))
    assert treated.index.equals(series.index) and len(treated) == len(series)
    assert len(log) == 1 and log.index[0] == series.index[3]
