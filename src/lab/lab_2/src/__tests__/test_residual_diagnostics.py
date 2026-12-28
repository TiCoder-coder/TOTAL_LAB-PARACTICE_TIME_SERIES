import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from diagnostics import residual_diagnostics


def test_residual_diagnostics_white_noise_passes():
    rng = np.random.default_rng(42)
    noise = pd.Series(rng.normal(loc=0.0, scale=1.0, size=250))
    diag = residual_diagnostics(noise, skip_first=1, ljung_box_lags=[10, 20], alpha=0.05)
    assert diag["skip_first"] == 1
    assert diag["n_obs"] == 249
    assert diag["model_df"] == 0
    assert abs(diag["mean"]) < 0.2
    assert set(diag["ljung_box"].keys()) == {10, 20}
    assert diag["is_white_noise"] is True


def test_residual_diagnostics_skips_initial_spike_from_differencing():
    rng = np.random.default_rng(42)
    values = rng.normal(loc=0.0, scale=1.0, size=200)
    values[0] = 500.0
    resid = pd.Series(values)
    diag = residual_diagnostics(resid, skip_first=1, ljung_box_lags=[10, 20], alpha=0.05)
    assert abs(diag["mean"]) < 0.2
    assert diag["std"] < 1.5
    assert diag["is_white_noise"] is True


def test_residual_diagnostics_detects_autocorrelation_and_respects_model_df():
    rng = np.random.default_rng(42)
    size = 200
    ar = np.zeros(size)
    noise = rng.normal(size=size)
    for idx in range(1, size):
        ar[idx] = 0.75 * ar[idx - 1] + noise[idx]
    diag = residual_diagnostics(pd.Series(ar), skip_first=1, ljung_box_lags=[10, 20], alpha=0.05, model_df=2)
    assert diag["model_df"] == 2
    assert diag["is_white_noise"] is False
    assert diag["ljung_box"][10]["lb_pvalue"] < 0.05
    assert diag["ljung_box"][20]["lb_pvalue"] < 0.05


def test_residual_diagnostics_rejects_invalid_arguments():
    sample = pd.Series(np.random.default_rng(1).normal(size=40))
    with pytest.raises(ValueError, match="skip_first"):
        residual_diagnostics(sample, skip_first=-1)
    with pytest.raises(ValueError, match="skip_first"):
        residual_diagnostics(sample, skip_first=40)
    with pytest.raises(ValueError, match="model_df"):
        residual_diagnostics(sample, skip_first=0, ljung_box_lags=[2], model_df=2)
    with pytest.raises(ValueError, match="alpha"):
        residual_diagnostics(sample, alpha=1.2)
    with pytest.raises(ValueError, match="NaN"):
        bad = sample.copy()
        bad.iloc[5] = np.nan
        residual_diagnostics(bad, skip_first=1)
