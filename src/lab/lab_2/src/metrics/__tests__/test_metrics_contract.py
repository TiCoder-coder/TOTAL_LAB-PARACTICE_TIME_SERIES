import numpy as np
import pytest

from metrics import compute_metrics


def test_compute_metrics_matches_expected_values():
    result = compute_metrics([10, 20, 30], [8, 22, 27])
    assert result["mae"] == pytest.approx(5 / 3)
    assert result["rmse"] == pytest.approx(np.sqrt(3))
    assert result["mape"] == pytest.approx((20 + 10 + 10 / 3) / 3)


def test_compute_metrics_rejects_invalid_inputs():
    with pytest.raises(ValueError, match="equal length"):
        compute_metrics([1, 2], [1])
    with pytest.raises(ValueError, match="must not be empty"):
        compute_metrics([], [])
    with pytest.raises(ValueError, match="zero"):
        compute_metrics([0, 1], [0, 1])
    with pytest.raises(ValueError, match="NaN"):
        compute_metrics([1, np.nan], [1, 2])
