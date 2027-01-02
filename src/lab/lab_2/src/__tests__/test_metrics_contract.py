import sys
from pathlib import Path

import numpy as np
import pytest

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from metrics import compute_metrics


def test_compute_metrics_matches_expected_values():
    result = compute_metrics([10, 20, 30], [8, 22, 27])
    assert result["mae"] == pytest.approx(7 / 3)
    assert result["rmse"] == pytest.approx(np.sqrt(17 / 3))
    assert result["mape"] == pytest.approx((20 + 10 + 10) / 3)


def test_compute_metrics_rejects_invalid_inputs():
    with pytest.raises(ValueError, match="equal length"):
        compute_metrics([1, 2], [1])
    with pytest.raises(ValueError, match="must not be empty"):
        compute_metrics([], [])
    with pytest.raises(ValueError, match="zero"):
        compute_metrics([0, 1], [0, 1])
    with pytest.raises(ValueError, match="NaN"):
        compute_metrics([1, np.nan], [1, 2])
