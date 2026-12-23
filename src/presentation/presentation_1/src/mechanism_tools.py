from __future__ import annotations

import numpy as np
import pandas as pd
import torch
from torch import Tensor

from models import LSTMForecaster, TransformerForecaster

GATE_NAMES = ("input_gate", "forget_gate", "candidate", "output_gate", "cell_state", "hidden_state")


@torch.no_grad()
def lstm_first_layer_trace(model: LSTMForecaster, x: Tensor) -> dict[str, np.ndarray]:
    if x.dim() != 3 or x.size(0) != 1:
        raise ValueError("x must have shape (1, length, features)")
    lstm = model.lstm
    hidden_size = lstm.hidden_size
    w_ih = lstm.weight_ih_l0
    w_hh = lstm.weight_hh_l0
    bias = lstm.bias_ih_l0 + lstm.bias_hh_l0
    h = torch.zeros(hidden_size, dtype=x.dtype, device=x.device)
    c = torch.zeros(hidden_size, dtype=x.dtype, device=x.device)
    rows: dict[str, list[np.ndarray]] = {name: [] for name in GATE_NAMES}
    for step in range(x.size(1)):
        pre = w_ih @ x[0, step] + w_hh @ h + bias
        i_pre, f_pre, g_pre, o_pre = pre.chunk(4)
        i_gate = torch.sigmoid(i_pre)
        f_gate = torch.sigmoid(f_pre)
        candidate = torch.tanh(g_pre)
        o_gate = torch.sigmoid(o_pre)
        c = f_gate * c + i_gate * candidate
        h = o_gate * torch.tanh(c)
        for name, value in zip(GATE_NAMES, (i_gate, f_gate, candidate, o_gate, c, h)):
            rows[name].append(value.cpu().numpy())
    return {name: np.stack(values) for name, values in rows.items()}


def gate_trace_to_frame(trace: dict[str, np.ndarray], dates: pd.DatetimeIndex) -> pd.DataFrame:
    records = []
    for name, matrix in trace.items():
        steps, units = matrix.shape
        step_index = np.repeat(np.arange(steps), units)
        unit_index = np.tile(np.arange(units), steps)
        month = np.repeat(dates.strftime("%Y-%m").to_numpy(), units)
        records.append(
            pd.DataFrame(
                {
                    "step": step_index,
                    "month": month,
                    "unit": unit_index,
                    "gate": name,
                    "value": matrix.reshape(-1),
                }
            )
        )
    return pd.concat(records, ignore_index=True)


@torch.no_grad()
def attention_trace(model: TransformerForecaster, x: Tensor) -> np.ndarray:
    if x.dim() != 3 or x.size(0) != 1:
        raise ValueError("x must have shape (1, length, features)")
    _, weights = model.forward_with_attention(x, return_attention=True)
    return np.stack([w[0].cpu().numpy() for w in weights])


def attention_to_frame(attention: np.ndarray, dates: pd.DatetimeIndex) -> pd.DataFrame:
    layers, heads, length, _ = attention.shape
    layer_idx, head_idx, query_idx, key_idx = np.meshgrid(
        np.arange(layers), np.arange(heads), np.arange(length), np.arange(length), indexing="ij"
    )
    months = dates.strftime("%Y-%m").to_numpy()
    return pd.DataFrame(
        {
            "layer": layer_idx.reshape(-1),
            "head": head_idx.reshape(-1),
            "query": query_idx.reshape(-1),
            "key": key_idx.reshape(-1),
            "query_month": months[query_idx.reshape(-1)],
            "key_month": months[key_idx.reshape(-1)],
            "weight": attention.reshape(-1),
        }
    )


def attention_lag_profile(attention: np.ndarray) -> pd.DataFrame:
    mean_matrix = attention.mean(axis=(0, 1))
    length = mean_matrix.shape[0]
    rows = []
    for lag in range(-(length - 1), length):
        diagonal = np.diagonal(mean_matrix, offset=lag)
        rows.append({"lag": lag, "mean_weight": float(diagonal.mean()), "n_pairs": int(diagonal.size)})
    return pd.DataFrame(rows)
