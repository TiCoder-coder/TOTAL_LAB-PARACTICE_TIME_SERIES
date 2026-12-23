from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import torch
from torch import Tensor, nn

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from cost_benchmark import benchmark_models
from evaluation import baseline_row, mae, rmse, seasonal_naive_forecast, single_seed_table, summarize_runs
from mechanism_tools import (
    attention_lag_profile,
    attention_to_frame,
    attention_trace,
    gate_trace_to_frame,
    lstm_first_layer_trace,
)
from models import build_model, count_parameters, select_device, set_seed
from settings_loader import load_airpassengers, load_settings, resolve_paths
from window_dataset import MULTIVARIATE, UNIVARIATE, WindowedData, inverse_target, prepare_windowed_data

MODEL_NAMES = ("lstm", "transformer")
VARIANTS = (UNIVARIATE, MULTIVARIATE)


@dataclass
class RunResult:
    model_name: str
    variant: str
    seed: int
    forecast: np.ndarray
    history: list[float]
    train_seconds: float
    n_parameters: int
    epochs: int
    global_step: int
    model: nn.Module = field(repr=False)
    optimizer: torch.optim.Optimizer = field(repr=False)


def train_one(
    model_name: str,
    data: WindowedData,
    settings: dict[str, Any],
    seed: int,
    device: torch.device,
    epochs: int | None = None,
) -> RunResult:
    train_cfg = settings["training"]
    n_epochs = int(epochs if epochs is not None else train_cfg["epochs"])
    batch_size = int(train_cfg["batch_size"])
    set_seed(seed)
    model = build_model(model_name, len(data.feature_names), settings).to(device)
    optimizer = torch.optim.Adam(
        model.parameters(),
        lr=float(train_cfg["learning_rate"]),
        weight_decay=float(train_cfg["weight_decay"]),
    )
    loss_fn = nn.MSELoss()
    x = torch.from_numpy(data.x_train).to(device)
    y = torch.from_numpy(data.y_train).to(device)
    generator = torch.Generator().manual_seed(seed)
    n_samples = x.size(0)
    history: list[float] = []
    global_step = 0
    started = time.perf_counter()
    for _ in range(n_epochs):
        model.train()
        order = torch.randperm(n_samples, generator=generator)
        running = 0.0
        for begin in range(0, n_samples, batch_size):
            index = order[begin : begin + batch_size].to(device)
            optimizer.zero_grad(set_to_none=True)
            loss = loss_fn(model(x[index]), y[index])
            loss.backward()
            nn.utils.clip_grad_norm_(model.parameters(), float(train_cfg["grad_clip"]))
            optimizer.step()
            running += float(loss.item()) * index.numel()
            global_step += 1
        history.append(running / n_samples)
    elapsed = time.perf_counter() - started

    model.eval()
    with torch.no_grad():
        scaled = model(torch.from_numpy(data.x_test).to(device)).cpu().numpy()[0]
    return RunResult(
        model_name=model_name,
        variant=data.variant,
        seed=seed,
        forecast=inverse_target(scaled, data),
        history=history,
        train_seconds=elapsed,
        n_parameters=count_parameters(model),
        epochs=n_epochs,
        global_step=global_step,
        model=model,
        optimizer=optimizer,
    )


def checkpoint_name(model_name: str, variant: str, seed: int) -> str:
    return f"{model_name}_{variant}_seed{seed}_last.pt"


def save_checkpoint(path: Path, result: RunResult, data: WindowedData, settings: dict[str, Any]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "model_state_dict": result.model.state_dict(),
        "optimizer_state_dict": result.optimizer.state_dict(),
        "epoch": result.epochs,
        "global_step": result.global_step,
        "history": {"train_loss": list(result.history)},
        "config": {
            "model": result.model_name,
            "variant": result.variant,
            "seed": result.seed,
            "n_features": len(data.feature_names),
            "feature_names": list(data.feature_names),
            "data": settings["data"],
            "models": settings["models"],
            "training": settings["training"],
            "outputs": ["metrics_per_run.csv", "forecasts_per_run.csv", "training_history.csv"],
        },
        "rng": {"seed": result.seed, "torch_cpu_state_hex": torch.get_rng_state().numpy().tobytes().hex()},
        "timestamp": datetime.now().astimezone().isoformat(timespec="seconds"),
    }
    torch.save(payload, path)
    return path


def load_checkpoint(path: Path) -> dict[str, Any]:
    return torch.load(path, map_location="cpu", weights_only=True)


def restore_model(path: Path, settings: dict[str, Any]) -> tuple[nn.Module, dict[str, Any]]:
    payload = load_checkpoint(path)
    cfg = payload["config"]
    merged = dict(settings)
    merged["models"] = cfg["models"]
    merged["data"] = cfg["data"]
    model = build_model(cfg["model"], int(cfg["n_features"]), merged)
    model.load_state_dict(payload["model_state_dict"])
    model.eval()
    return model, payload


def environment_info(device: torch.device) -> dict[str, Any]:
    return {
        "machine": platform.platform(),
        "processor": platform.processor() or platform.machine(),
        "python": platform.python_version(),
        "torch": torch.__version__,
        "device": str(device),
        "torch_threads": int(torch.get_num_threads()),
    }


def _write_mechanism(
    settings: dict[str, Any],
    series: pd.Series,
    checkpoints_dir: Path,
    output_dir: Path,
    seed: int,
) -> dict[str, Any]:
    data = prepare_windowed_data(series, settings, UNIVARIATE)
    x = torch.from_numpy(data.x_test)
    lstm, _ = restore_model(checkpoints_dir / checkpoint_name("lstm", UNIVARIATE, seed), settings)
    transformer, _ = restore_model(checkpoints_dir / checkpoint_name("transformer", UNIVARIATE, seed), settings)

    gates = lstm_first_layer_trace(lstm, x)
    gate_trace_to_frame(gates, data.test_input_dates).to_csv(output_dir / "mechanism_lstm_gates.csv", index=False)

    attention = attention_trace(transformer, x)
    attention_to_frame(attention, data.test_input_dates).to_csv(output_dir / "mechanism_attention.csv", index=False)
    profile = attention_lag_profile(attention)
    profile.to_csv(output_dir / "mechanism_attention_lag_profile.csv", index=False)

    past = profile[profile["lag"] < 0]
    top = past.sort_values("mean_weight", ascending=False).head(3)
    return {
        "seed": seed,
        "window_start": str(data.test_input_dates[0].date()),
        "window_end": str(data.test_input_dates[-1].date()),
        "lstm_mean_input_gate": float(gates["input_gate"].mean()),
        "lstm_mean_forget_gate": float(gates["forget_gate"].mean()),
        "lstm_mean_output_gate": float(gates["output_gate"].mean()),
        "attention_uniform_weight": float(1.0 / attention.shape[-1]),
        "attention_top_past_lags": [
            {"lag": int(row.lag), "mean_weight": float(row.mean_weight)} for row in top.itertuples()
        ],
        "attention_weight_at_lag_minus_12": float(profile.loc[profile["lag"] == -12, "mean_weight"].iloc[0]),
    }


def run_experiment(
    settings: dict[str, Any],
    series: pd.Series,
    output_dir: Path,
    checkpoints_dir: Path,
    model_names: tuple[str, ...] = MODEL_NAMES,
    variants: tuple[str, ...] = VARIANTS,
    seeds: list[int] | None = None,
    epochs: int | None = None,
    with_mechanism: bool = True,
    with_benchmark: bool = True,
) -> dict[str, Any]:
    started = time.perf_counter()
    output_dir.mkdir(parents=True, exist_ok=True)
    device = select_device()
    train_cfg = settings["training"]
    seed_list = [int(s) for s in (seeds if seeds is not None else train_cfg["seeds"])]
    headline_seed = int(train_cfg["headline_seed"])
    horizon = int(settings["data"]["horizon"])
    period = int(settings["data"]["seasonal_period"])

    run_rows: list[dict[str, Any]] = []
    forecast_rows: list[dict[str, Any]] = []
    history_rows: list[dict[str, Any]] = []
    windows = {variant: prepare_windowed_data(series, settings, variant) for variant in variants}

    for variant in variants:
        data = windows[variant]
        for model_name in model_names:
            for seed in seed_list:
                result = train_one(model_name, data, settings, seed, device, epochs)
                save_checkpoint(checkpoints_dir / checkpoint_name(model_name, variant, seed), result, data, settings)
                run_rows.append(
                    {
                        "model": model_name,
                        "variant": variant,
                        "seed": seed,
                        "mae": mae(data.test_target_raw, result.forecast),
                        "rmse": rmse(data.test_target_raw, result.forecast),
                        "n_parameters": result.n_parameters,
                        "train_seconds": result.train_seconds,
                        "final_train_loss": result.history[-1],
                        "epochs": result.epochs,
                    }
                )
                for step in range(horizon):
                    forecast_rows.append(
                        {
                            "model": model_name,
                            "variant": variant,
                            "seed": seed,
                            "month": str(data.test_target_dates[step].date()),
                            "horizon_step": step + 1,
                            "actual": float(data.test_target_raw[step]),
                            "forecast": float(result.forecast[step]),
                        }
                    )
                for epoch, loss in enumerate(result.history, start=1):
                    history_rows.append(
                        {"model": model_name, "variant": variant, "seed": seed, "epoch": epoch, "train_loss": loss}
                    )

    reference = windows.get(UNIVARIATE) or next(iter(windows.values()))
    naive = seasonal_naive_forecast(reference.test_input_raw, horizon, period)
    for step in range(horizon):
        forecast_rows.append(
            {
                "model": "seasonal_naive",
                "variant": UNIVARIATE,
                "seed": -1,
                "month": str(reference.test_target_dates[step].date()),
                "horizon_step": step + 1,
                "actual": float(reference.test_target_raw[step]),
                "forecast": float(naive[step]),
            }
        )

    runs = pd.DataFrame(run_rows)
    aggregate = pd.concat(
        [summarize_runs(runs), pd.DataFrame([baseline_row(reference.test_target_raw, naive)])],
        ignore_index=True,
    )
    seed_table = single_seed_table(runs, headline_seed)
    baseline_seed = pd.DataFrame(
        [
            {
                "model": "seasonal_naive",
                "variant": UNIVARIATE,
                "seed": -1,
                "mae": mae(reference.test_target_raw, naive),
                "rmse": rmse(reference.test_target_raw, naive),
                "n_parameters": 0,
                "train_seconds": 0.0,
            }
        ]
    )
    seed_table = pd.concat([seed_table, baseline_seed], ignore_index=True)

    runs.to_csv(output_dir / "metrics_per_run.csv", index=False)
    aggregate.to_csv(output_dir / "metrics_aggregate.csv", index=False)
    seed_table.to_csv(output_dir / "metrics_seed42.csv", index=False)
    pd.DataFrame(forecast_rows).to_csv(output_dir / "forecasts_per_run.csv", index=False)
    pd.DataFrame(history_rows).to_csv(output_dir / "training_history.csv", index=False)

    mechanism: dict[str, Any] | None = None
    if with_mechanism and UNIVARIATE in variants and set(MODEL_NAMES) <= set(model_names) and headline_seed in seed_list:
        mechanism = _write_mechanism(settings, series, checkpoints_dir, output_dir, headline_seed)

    benchmark_summary: list[dict[str, Any]] | None = None
    if with_benchmark:
        benchmark = benchmark_models(settings, device)
        benchmark.to_csv(output_dir / "cost_benchmark.csv", index=False)
        benchmark_summary = benchmark.to_dict(orient="records")

    summary = {
        "exercise": "presentation_1_part_1_lstm_transformer",
        "dataset": "AirPassengers",
        "n_observations": int(len(series)),
        "window": {
            "input_window": int(settings["data"]["input_window"]),
            "horizon": horizon,
            "test_months": int(settings["data"]["test_months"]),
            "n_train_windows": int(windows[next(iter(windows))].x_train.shape[0]),
            "test_input_start": str(reference.test_input_dates[0].date()),
            "test_input_end": str(reference.test_input_dates[-1].date()),
            "test_start": str(reference.test_target_dates[0].date()),
            "test_end": str(reference.test_target_dates[-1].date()),
        },
        "seeds": seed_list,
        "headline_seed": headline_seed,
        "epochs": int(epochs if epochs is not None else train_cfg["epochs"]),
        "feature_sets": {variant: list(windows[variant].feature_names) for variant in variants},
        "aggregate": aggregate.to_dict(orient="records"),
        "single_seed": seed_table.to_dict(orient="records"),
        "mechanism": mechanism,
        "cost_benchmark": benchmark_summary,
        "environment": environment_info(device),
        "total_seconds": time.perf_counter() - started,
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
    }
    (output_dir / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return summary


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Train LSTM and Transformer forecasters on AirPassengers.")
    parser.add_argument("--config", type=Path, default=None)
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--models", nargs="+", choices=MODEL_NAMES, default=list(MODEL_NAMES))
    parser.add_argument("--variants", nargs="+", choices=VARIANTS, default=list(VARIANTS))
    parser.add_argument("--seeds", nargs="+", type=int, default=None)
    parser.add_argument("--epochs", type=int, default=None)
    parser.add_argument("--skip-mechanism", action="store_true")
    parser.add_argument("--skip-benchmark", action="store_true")
    parser.add_argument("--skip-figures", action="store_true")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> dict[str, Any]:
    args = parse_args(argv)
    settings = load_settings(args.config)
    paths = resolve_paths(settings)
    output_dir = args.output_dir or paths["part1_dir"]
    series = load_airpassengers(settings)
    summary = run_experiment(
        settings,
        series,
        output_dir=output_dir,
        checkpoints_dir=output_dir / settings["paths"]["checkpoints_subdir"],
        model_names=tuple(args.models),
        variants=tuple(args.variants),
        seeds=args.seeds,
        epochs=args.epochs,
        with_mechanism=not args.skip_mechanism,
        with_benchmark=not args.skip_benchmark,
    )
    if not args.skip_figures:
        from figures import build_all_figures

        build_all_figures(output_dir, settings, series)
    print(json.dumps({"output_dir": output_dir.name, "total_seconds": round(summary["total_seconds"], 1)}))
    return summary


if __name__ == "__main__":
    main()
