"""Unit tests for `decomposition/methods` estimators."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

LAB_DIR = Path(__file__).resolve().parents[4]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))

from config_loader import load_config  # noqa: E402
from data_loader import load_or_prepare_dataset  # noqa: E402
from decomposition.methods import decompose_classical, decompose_stl  # noqa: E402
from decomposition.methods.classical import decompose_classical as classical_direct  # noqa: E402
from decomposition.methods.stl import decompose_stl as stl_direct  # noqa: E402


@pytest.fixture(scope="module")
def passengers() -> tuple[dict, pd.Series]:
    cfg = load_config()
    _, clean_df = load_or_prepare_dataset(cfg, LAB_DIR, force_download=False)
    return cfg, clean_df[cfg["dataset"]["value_column"]].astype(float)


def test_facade_reexports_are_the_same_objects() -> None:
    assert decompose_stl is stl_direct
    assert decompose_classical is classical_direct


def test_stl_reconstructs_observed_series(passengers) -> None:
    cfg, series = passengers
    period = cfg["decomposition"]["seasonal_period"]

    result = decompose_stl(series, period=period, robust=True)
    reconstructed = result.trend + result.seasonal + result.resid
    assert np.allclose(reconstructed.to_numpy(), series.to_numpy(), atol=1e-8)


def test_stl_log_transform_reconstructs_on_original_scale(passengers) -> None:
    _cfg, series = passengers
    result = decompose_stl(series, period=12, robust=True, log_transform=True)
    reconstructed = np.exp((result.trend + result.seasonal + result.resid).to_numpy())
    assert np.allclose(reconstructed, series.to_numpy(), atol=1e-8)


def test_classical_multiplicative_reconstructs_valid_range(passengers) -> None:
    _cfg, series = passengers
    result = decompose_classical(series, period=12, model="multiplicative")
    assert int(result.trend.isna().sum()) == 12
    assert int(result.resid.isna().sum()) == 12

    valid = result.resid.dropna().index
    reconstructed = result.trend.loc[valid] * result.seasonal.loc[valid] * result.resid.loc[valid]
    assert np.allclose(reconstructed.to_numpy(), series.loc[valid].to_numpy(), atol=1e-8)


def test_invalid_inputs_raise(passengers) -> None:
    _cfg, series = passengers
    bad = pd.Series([0.0, 10.0, 20.0, 30.0])

    with pytest.raises(ValueError):
        decompose_stl(series, period=1)
    with pytest.raises(ValueError):
        decompose_stl(bad, period=2, log_transform=True)
    with pytest.raises(ValueError):
        decompose_classical(bad, period=2, model="multiplicative")
    with pytest.raises(ValueError):
        decompose_classical(series, period=12, model="unknown")
