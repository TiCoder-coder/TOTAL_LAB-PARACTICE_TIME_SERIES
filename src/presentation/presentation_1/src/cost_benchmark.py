from __future__ import annotations

import statistics
import time
from typing import Any

import pandas as pd
import torch
from torch import nn

from models import build_model, count_parameters, set_seed


def _median_ms(action, warmup: int, repeats: int) -> float:
    for _ in range(warmup):
        action()
    samples = []
    for _ in range(repeats):
        start = time.perf_counter()
        action()
        samples.append((time.perf_counter() - start) * 1000.0)
    return float(statistics.median(samples))


def benchmark_models(settings: dict[str, Any], device: torch.device, seed: int = 42) -> pd.DataFrame:
    bench = settings["benchmark"]
    batch = int(bench["batch_size"])
    warmup = int(bench["warmup"])
    repeats = int(bench["repeats"])
    horizon = int(settings["data"]["horizon"])
    rows = []
    for name in ("lstm", "transformer"):
        for length in bench["window_lengths"]:
            set_seed(seed)
            model = build_model(name, 1, settings).to(device)
            x = torch.randn(batch, int(length), 1, device=device)
            y = torch.randn(batch, horizon, device=device)
            optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
            loss_fn = nn.MSELoss()

            model.eval()

            def forward_only() -> None:
                with torch.no_grad():
                    model(x)

            model.train()

            def train_step() -> None:
                optimizer.zero_grad(set_to_none=True)
                loss_fn(model(x), y).backward()
                optimizer.step()

            model.eval()
            forward_ms = _median_ms(forward_only, warmup, repeats)
            model.train()
            step_ms = _median_ms(train_step, warmup, repeats)
            rows.append(
                {
                    "model": name,
                    "window_length": int(length),
                    "batch_size": batch,
                    "n_parameters": count_parameters(model),
                    "forward_ms": forward_ms,
                    "train_step_ms": step_ms,
                    "pairs_length_squared": int(length) ** 2,
                }
            )
    return pd.DataFrame(rows)
