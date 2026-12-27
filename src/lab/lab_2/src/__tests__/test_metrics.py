from pathlib import Path
import sys

import pytest

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from metrics import compute_metrics


def test_compute_metrics_matches_hand_calculation():
    result = compute_metrics([100, 200, 400], [110, 190, 400])
    assert result["mae"] == pytest.approx(20 / 3)
    assert result["rmse"] == pytest.approx((600 / 9) ** 0.5)
    assert result["mape"] == pytest.approx(5.0)


def test_compute_metrics_zero_true_raises():
    with pytest.raises(ValueError, match="MAPE is undefined"):
        compute_metrics([0, 2], [1, 2])


def test_compute_metrics_length_mismatch_raises():
    with pytest.raises(ValueError, match="equal length"):
        compute_metrics([1, 2], [1, 2, 3])


def test_compute_metrics_empty_raises():
    with pytest.raises(ValueError, match="must not be empty"):
        compute_metrics([], [])
