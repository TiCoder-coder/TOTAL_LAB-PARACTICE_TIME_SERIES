from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import torch

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from mechanism_tools import (
    GATE_NAMES,
    attention_lag_profile,
    attention_to_frame,
    attention_trace,
    gate_trace_to_frame,
    lstm_first_layer_trace,
)
from models import build_model, set_seed
from settings_loader import load_settings


def _dates(length: int = 24) -> pd.DatetimeIndex:
    return pd.date_range("1958-01-01", periods=length, freq="MS")


def test_p1_hand_computed_lstm_matches_torch() -> None:
    settings = load_settings()
    set_seed(3)
    model = build_model("lstm", 5, settings).eval()
    x = torch.randn(1, 24, 5)
    trace = lstm_first_layer_trace(model, x)
    output, (h_n, c_n) = model.lstm(x)
    np.testing.assert_allclose(trace["hidden_state"], output[0].detach().numpy(), atol=1e-5)
    np.testing.assert_allclose(trace["hidden_state"][-1], h_n[0, 0].detach().numpy(), atol=1e-5)
    np.testing.assert_allclose(trace["cell_state"][-1], c_n[0, 0].detach().numpy(), atol=1e-5)


def test_p1_gate_values_are_in_valid_ranges() -> None:
    settings = load_settings()
    model = build_model("lstm", 1, settings).eval()
    trace = lstm_first_layer_trace(model, torch.randn(1, 24, 1))
    assert set(trace) == set(GATE_NAMES)
    for name in ("input_gate", "forget_gate", "output_gate"):
        assert trace[name].min() >= 0.0 and trace[name].max() <= 1.0
    assert trace["candidate"].min() >= -1.0 and trace["candidate"].max() <= 1.0
    assert trace["input_gate"].shape == (24, 32)


def test_p1_gate_trace_to_frame_row_count() -> None:
    model = build_model("lstm", 1, load_settings()).eval()
    trace = lstm_first_layer_trace(model, torch.randn(1, 24, 1))
    frame = gate_trace_to_frame(trace, _dates())
    assert len(frame) == len(GATE_NAMES) * 24 * 32
    assert set(frame["gate"]) == set(GATE_NAMES)
    assert frame["month"].iloc[0] == "1958-01"


def test_p1_attention_trace_shape_and_normalisation() -> None:
    settings = load_settings()
    model = build_model("transformer", 1, settings).eval()
    attention = attention_trace(model, torch.randn(1, 24, 1))
    assert attention.shape == (2, 4, 24, 24)
    np.testing.assert_allclose(attention.sum(axis=-1), 1.0, atol=1e-5)


def test_p1_attention_frame_and_lag_profile() -> None:
    attention = np.full((2, 4, 6, 6), 1.0 / 6.0)
    frame = attention_to_frame(attention, _dates(6))
    assert len(frame) == 2 * 4 * 6 * 6
    np.testing.assert_allclose(frame["weight"].sum(), 2 * 4 * 6, atol=1e-6)
    profile = attention_lag_profile(attention)
    assert len(profile) == 2 * 6 - 1
    assert profile["lag"].min() == -5 and profile["lag"].max() == 5
    np.testing.assert_allclose(profile["mean_weight"], 1.0 / 6.0)
    assert int(profile.loc[profile["lag"] == 0, "n_pairs"].iloc[0]) == 6
    assert int(profile.loc[profile["lag"] == -5, "n_pairs"].iloc[0]) == 1
