from __future__ import annotations

import copy
import sys
from pathlib import Path

import torch

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from cost_benchmark import benchmark_models
from settings_loader import load_settings


def test_p1_benchmark_returns_one_row_per_model_and_length() -> None:
    settings = copy.deepcopy(load_settings())
    settings["benchmark"].update({"window_lengths": [24, 48], "repeats": 2, "warmup": 1, "batch_size": 4})
    table = benchmark_models(settings, torch.device("cpu"))
    assert len(table) == 4
    assert set(table["model"]) == {"lstm", "transformer"}
    assert sorted(table["window_length"].unique()) == [24, 48]
    assert (table["forward_ms"] > 0).all()
    assert (table["train_step_ms"] > 0).all()
    assert (table["pairs_length_squared"] == table["window_length"] ** 2).all()


def test_p1_benchmark_parameter_counts_do_not_depend_on_length() -> None:
    settings = copy.deepcopy(load_settings())
    settings["benchmark"].update({"window_lengths": [24, 96], "repeats": 1, "warmup": 0, "batch_size": 2})
    table = benchmark_models(settings, torch.device("cpu"))
    for _, group in table.groupby("model"):
        assert group["n_parameters"].nunique() == 1
