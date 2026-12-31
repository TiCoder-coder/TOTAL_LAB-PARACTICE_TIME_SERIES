from __future__ import annotations

import numpy as np
import pandas as pd


def mae(actual: np.ndarray, forecast: np.ndarray) -> float:
    return float(np.mean(np.abs(np.asarray(actual, dtype=float) - np.asarray(forecast, dtype=float))))


def rmse(actual: np.ndarray, forecast: np.ndarray) -> float:
    diff = np.asarray(actual, dtype=float) - np.asarray(forecast, dtype=float)
    return float(np.sqrt(np.mean(diff**2)))


def seasonal_naive_forecast(input_values: np.ndarray, horizon: int, period: int) -> np.ndarray:
    values = np.asarray(input_values, dtype=float)
    if len(values) < period:
        raise ValueError("input shorter than one seasonal period")
    last_cycle = values[-period:]
    return np.array([last_cycle[h % period] for h in range(horizon)], dtype=float)


def summarize_runs(runs: pd.DataFrame) -> pd.DataFrame:
    grouped = runs.groupby(["model", "variant"], sort=False)
    summary = grouped.agg(
        n_seeds=("seed", "nunique"),
        mae_mean=("mae", "mean"),
        mae_std=("mae", lambda s: float(s.std(ddof=1)) if len(s) > 1 else 0.0),
        rmse_mean=("rmse", "mean"),
        rmse_std=("rmse", lambda s: float(s.std(ddof=1)) if len(s) > 1 else 0.0),
        n_parameters=("n_parameters", "first"),
        train_seconds_mean=("train_seconds", "mean"),
    )
    return summary.reset_index()


def single_seed_table(runs: pd.DataFrame, seed: int) -> pd.DataFrame:
    table = runs.loc[runs["seed"] == seed, ["model", "variant", "seed", "mae", "rmse", "n_parameters", "train_seconds"]]
    return table.reset_index(drop=True)


def baseline_row(actual: np.ndarray, forecast: np.ndarray) -> dict[str, float | str | int]:
    return {
        "model": "seasonal_naive",
        "variant": "univariate",
        "n_seeds": 1,
        "mae_mean": mae(actual, forecast),
        "mae_std": 0.0,
        "rmse_mean": rmse(actual, forecast),
        "rmse_std": 0.0,
        "n_parameters": 0,
        "train_seconds_mean": 0.0,
    }
