from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
import torch

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from figures import FIGURE_FILES, build_all_figures
from models import build_model
from settings_loader import load_settings
from train import (
    checkpoint_name,
    load_checkpoint,
    parse_args,
    restore_model,
    run_experiment,
    save_checkpoint,
    train_one,
)
from window_dataset import prepare_windowed_data


def _series() -> pd.Series:
    index = pd.date_range("1949-01-01", periods=144, freq="MS")
    t = np.arange(144, dtype=float)
    values = 120.0 + 2.5 * t + 30.0 * np.sin(2 * np.pi * t / 12.0)
    return pd.Series(values, index=index, name="Passengers")


def _tiny_settings() -> dict:
    settings = copy.deepcopy(load_settings())
    settings["training"]["epochs"] = 2
    settings["training"]["seeds"] = [42, 43]
    settings["benchmark"].update({"window_lengths": [24, 48], "repeats": 1, "warmup": 0, "batch_size": 2})
    return settings


@pytest.fixture(scope="module")
def tiny_run(tmp_path_factory: pytest.TempPathFactory) -> dict:
    out = tmp_path_factory.mktemp("p1_run")
    settings = _tiny_settings()
    series = _series()
    summary = run_experiment(settings, series, out, out / "checkpoints")
    build_all_figures(out, settings, series)
    return {"out": out, "summary": summary, "settings": settings, "series": series}


def test_p1_train_one_is_deterministic_for_a_seed() -> None:
    settings = _tiny_settings()
    data = prepare_windowed_data(_series(), settings, "univariate")
    device = torch.device("cpu")
    first = train_one("lstm", data, settings, 42, device, epochs=3)
    second = train_one("lstm", data, settings, 42, device, epochs=3)
    third = train_one("lstm", data, settings, 43, device, epochs=3)
    np.testing.assert_allclose(first.forecast, second.forecast)
    assert first.history == second.history
    assert not np.allclose(first.forecast, third.forecast)
    assert len(first.history) == 3
    assert first.global_step == 3 * int(np.ceil(97 / 16))


def test_p1_training_reduces_loss() -> None:
    settings = _tiny_settings()
    data = prepare_windowed_data(_series(), settings, "univariate")
    result = train_one("transformer", data, settings, 42, torch.device("cpu"), epochs=30)
    assert result.history[-1] < result.history[0]


def test_p1_checkpoint_round_trip_with_weights_only(tmp_path: Path) -> None:
    settings = _tiny_settings()
    data = prepare_windowed_data(_series(), settings, "multivariate")
    result = train_one("transformer", data, settings, 42, torch.device("cpu"), epochs=2)
    path = save_checkpoint(tmp_path / checkpoint_name("transformer", "multivariate", 42), result, data, settings)
    payload = load_checkpoint(path)
    for key in ("model_state_dict", "optimizer_state_dict", "epoch", "global_step", "history", "config", "rng", "timestamp"):
        assert key in payload
    assert payload["epoch"] == 2
    assert payload["config"]["n_features"] == 5
    model, _ = restore_model(path, settings)
    x = torch.from_numpy(data.x_test)
    with torch.no_grad():
        restored = model(x).numpy()
        original = result.model.eval()(x).numpy()
    np.testing.assert_allclose(restored, original, atol=1e-6)


def test_p1_run_experiment_writes_all_tables(tiny_run: dict) -> None:
    out = tiny_run["out"]
    for name in (
        "metrics_per_run.csv",
        "metrics_aggregate.csv",
        "metrics_seed42.csv",
        "forecasts_per_run.csv",
        "training_history.csv",
        "mechanism_lstm_gates.csv",
        "mechanism_attention.csv",
        "mechanism_attention_lag_profile.csv",
        "cost_benchmark.csv",
        "summary.json",
    ):
        assert (out / name).exists(), name
    runs = pd.read_csv(out / "metrics_per_run.csv")
    assert len(runs) == 2 * 2 * 2
    aggregate = pd.read_csv(out / "metrics_aggregate.csv")
    assert set(aggregate["model"]) == {"lstm", "transformer", "seasonal_naive"}
    assert (aggregate.loc[aggregate["model"] != "seasonal_naive", "n_seeds"] == 2).all()
    forecasts = pd.read_csv(out / "forecasts_per_run.csv")
    assert len(forecasts) == 2 * 2 * 2 * 12 + 12


def test_p1_summary_json_agrees_with_csv(tiny_run: dict) -> None:
    out = tiny_run["out"]
    summary = json.loads((out / "summary.json").read_text(encoding="utf-8"))
    aggregate = pd.read_csv(out / "metrics_aggregate.csv")
    assert summary["seeds"] == [42, 43]
    assert summary["window"]["n_train_windows"] == 97
    assert summary["window"]["test_start"] == "1960-01-01"
    for row in summary["aggregate"]:
        match = aggregate[(aggregate["model"] == row["model"]) & (aggregate["variant"] == row["variant"])]
        assert match.iloc[0]["mae_mean"] == pytest.approx(row["mae_mean"])
    assert summary["environment"]["device"] in {"cpu", "cuda"}


def test_p1_aggregate_matches_per_run_mean(tiny_run: dict) -> None:
    out = tiny_run["out"]
    runs = pd.read_csv(out / "metrics_per_run.csv")
    aggregate = pd.read_csv(out / "metrics_aggregate.csv")
    for _, row in aggregate[aggregate["model"] != "seasonal_naive"].iterrows():
        subset = runs[(runs["model"] == row["model"]) & (runs["variant"] == row["variant"])]
        assert subset["mae"].mean() == pytest.approx(row["mae_mean"])
        assert subset["mae"].std(ddof=1) == pytest.approx(row["mae_std"])


def test_p1_headline_seed_is_reported_separately(tiny_run: dict) -> None:
    table = pd.read_csv(tiny_run["out"] / "metrics_seed42.csv")
    assert set(table.loc[table["model"] != "seasonal_naive", "seed"]) == {42}
    assert len(table) == 5


def test_p1_attention_artifact_rows_sum_to_one(tiny_run: dict) -> None:
    attention = pd.read_csv(tiny_run["out"] / "mechanism_attention.csv")
    sums = attention.groupby(["layer", "head", "query"])["weight"].sum()
    np.testing.assert_allclose(sums.to_numpy(), 1.0, atol=1e-5)


def test_p1_figures_are_written(tiny_run: dict) -> None:
    out = tiny_run["out"]
    for filename in FIGURE_FILES.values():
        assert (out / filename).exists(), filename
        assert (out / filename).stat().st_size > 1000
    assert (out / FIGURE_FILES["diagram"]).with_suffix(".svg").exists()


def test_p1_parse_args_defaults_and_choices() -> None:
    args = parse_args([])
    assert args.models == ["lstm", "transformer"]
    assert args.variants == ["univariate", "multivariate"]
    assert args.seeds is None
    parsed = parse_args(["--models", "lstm", "--seeds", "42", "--epochs", "3", "--skip-figures"])
    assert parsed.models == ["lstm"] and parsed.seeds == [42] and parsed.epochs == 3 and parsed.skip_figures
    with pytest.raises(SystemExit):
        parse_args(["--models", "gru"])


def test_p1_restore_model_rebuilds_same_architecture(tiny_run: dict) -> None:
    settings = tiny_run["settings"]
    path = tiny_run["out"] / "checkpoints" / checkpoint_name("lstm", "univariate", 42)
    model, payload = restore_model(path, settings)
    reference = build_model("lstm", 1, settings)
    assert type(model) is type(reference)
    assert payload["config"]["seed"] == 42
