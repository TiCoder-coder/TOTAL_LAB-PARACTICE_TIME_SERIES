from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest
import torch

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from models import (
    LSTMForecaster,
    TransformerForecaster,
    build_model,
    count_parameters,
    select_device,
    set_seed,
)
from settings_loader import load_settings


def test_p1_models_output_shape_for_both_variants() -> None:
    settings = load_settings()
    for name in ("lstm", "transformer"):
        for n_features in (1, 5):
            model = build_model(name, n_features, settings).eval()
            output = model(torch.randn(3, 24, n_features))
            assert output.shape == (3, 12)


def test_p1_build_model_types_and_unknown_name() -> None:
    settings = load_settings()
    assert isinstance(build_model("lstm", 1, settings), LSTMForecaster)
    assert isinstance(build_model("transformer", 1, settings), TransformerForecaster)
    with pytest.raises(KeyError):
        build_model("gru", 1, settings)


def test_p1_set_seed_makes_initialisation_reproducible() -> None:
    settings = load_settings()
    set_seed(7)
    first = build_model("transformer", 1, settings)
    set_seed(7)
    second = build_model("transformer", 1, settings)
    set_seed(8)
    third = build_model("transformer", 1, settings)
    for p1, p2 in zip(first.parameters(), second.parameters()):
        assert torch.equal(p1, p2)
    assert any(not torch.equal(p1, p3) for p1, p3 in zip(first.parameters(), third.parameters()))


def test_p1_attention_rows_sum_to_one() -> None:
    settings = load_settings()
    model = build_model("transformer", 1, settings).eval()
    x = torch.randn(2, 24, 1)
    prediction, weights = model.forward_with_attention(x, return_attention=True)
    assert len(weights) == settings["models"]["transformer"]["num_layers"]
    for layer_weights in weights:
        assert layer_weights.shape == (2, settings["models"]["transformer"]["nhead"], 24, 24)
        np.testing.assert_allclose(layer_weights.sum(dim=-1).detach().numpy(), 1.0, atol=1e-5)
    np.testing.assert_allclose(prediction.detach().numpy(), model(x).detach().numpy(), atol=1e-5)


def test_p1_forward_without_attention_returns_no_weights() -> None:
    model = build_model("transformer", 1, load_settings()).eval()
    _, weights = model.forward_with_attention(torch.randn(1, 24, 1), return_attention=False)
    assert weights == []


def test_p1_parameter_count_and_device() -> None:
    settings = load_settings()
    lstm = build_model("lstm", 1, settings)
    hidden, features, horizon = 32, 1, 12
    expected = 4 * hidden * features + 4 * hidden * hidden + 2 * 4 * hidden + hidden * horizon + horizon
    assert count_parameters(lstm) == expected
    assert select_device().type in {"cpu", "cuda"}
