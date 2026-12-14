from __future__ import annotations

import math
import random
from typing import Any

import numpy as np
import torch
from torch import Tensor, nn


def set_seed(seed: int = 42) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)
        torch.backends.cudnn.deterministic = True
        torch.backends.cudnn.benchmark = False


def select_device() -> torch.device:
    return torch.device("cuda" if torch.cuda.is_available() else "cpu")


def count_parameters(model: nn.Module) -> int:
    return int(sum(p.numel() for p in model.parameters() if p.requires_grad))


class LSTMForecaster(nn.Module):
    def __init__(
        self,
        n_features: int,
        hidden_size: int,
        num_layers: int,
        dropout: float,
        horizon: int,
    ) -> None:
        super().__init__()
        self.lstm = nn.LSTM(
            input_size=n_features,
            hidden_size=hidden_size,
            num_layers=num_layers,
            batch_first=True,
            dropout=dropout if num_layers > 1 else 0.0,
        )
        self.head = nn.Linear(hidden_size, horizon)

    def forward(self, x: Tensor) -> Tensor:
        output, _ = self.lstm(x)
        return self.head(output[:, -1, :])


class PositionalEncoding(nn.Module):
    def __init__(self, d_model: int, max_len: int) -> None:
        super().__init__()
        position = torch.arange(max_len, dtype=torch.float32).unsqueeze(1)
        div_term = torch.exp(torch.arange(0, d_model, 2, dtype=torch.float32) * (-math.log(10000.0) / d_model))
        table = torch.zeros(max_len, d_model)
        table[:, 0::2] = torch.sin(position * div_term)
        table[:, 1::2] = torch.cos(position * div_term)
        self.register_buffer("table", table.unsqueeze(0), persistent=False)

    def forward(self, x: Tensor) -> Tensor:
        return x + self.table[:, : x.size(1), :]


class AttentionEncoderLayer(nn.Module):
    def __init__(self, d_model: int, nhead: int, dim_feedforward: int, dropout: float) -> None:
        super().__init__()
        self.attention = nn.MultiheadAttention(d_model, nhead, dropout=dropout, batch_first=True)
        self.norm1 = nn.LayerNorm(d_model)
        self.norm2 = nn.LayerNorm(d_model)
        self.feed_forward = nn.Sequential(
            nn.Linear(d_model, dim_feedforward),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(dim_feedforward, d_model),
        )
        self.dropout = nn.Dropout(dropout)

    def forward(self, x: Tensor, return_attention: bool = False) -> tuple[Tensor, Tensor | None]:
        attended, weights = self.attention(
            x,
            x,
            x,
            need_weights=return_attention,
            average_attn_weights=False,
        )
        x = self.norm1(x + self.dropout(attended))
        x = self.norm2(x + self.dropout(self.feed_forward(x)))
        return x, weights


class TransformerForecaster(nn.Module):
    def __init__(
        self,
        n_features: int,
        d_model: int,
        nhead: int,
        num_layers: int,
        dim_feedforward: int,
        dropout: float,
        horizon: int,
        max_len: int,
    ) -> None:
        super().__init__()
        self.input_projection = nn.Linear(n_features, d_model)
        self.positional_encoding = PositionalEncoding(d_model, max_len)
        self.layers = nn.ModuleList(
            [AttentionEncoderLayer(d_model, nhead, dim_feedforward, dropout) for _ in range(num_layers)]
        )
        self.head = nn.Linear(d_model, horizon)

    def forward(self, x: Tensor) -> Tensor:
        prediction, _ = self.forward_with_attention(x, return_attention=False)
        return prediction

    def forward_with_attention(
        self,
        x: Tensor,
        return_attention: bool = True,
    ) -> tuple[Tensor, list[Tensor]]:
        hidden = self.positional_encoding(self.input_projection(x))
        collected: list[Tensor] = []
        for layer in self.layers:
            hidden, weights = layer(hidden, return_attention=return_attention)
            if weights is not None:
                collected.append(weights)
        return self.head(hidden.mean(dim=1)), collected


def build_model(name: str, n_features: int, settings: dict[str, Any]) -> nn.Module:
    horizon = int(settings["data"]["horizon"])
    cfg = settings["models"]
    if name == "lstm":
        lstm_cfg = cfg["lstm"]
        return LSTMForecaster(
            n_features=n_features,
            hidden_size=int(lstm_cfg["hidden_size"]),
            num_layers=int(lstm_cfg["num_layers"]),
            dropout=float(lstm_cfg["dropout"]),
            horizon=horizon,
        )
    if name == "transformer":
        tf_cfg = cfg["transformer"]
        return TransformerForecaster(
            n_features=n_features,
            d_model=int(tf_cfg["d_model"]),
            nhead=int(tf_cfg["nhead"]),
            num_layers=int(tf_cfg["num_layers"]),
            dim_feedforward=int(tf_cfg["dim_feedforward"]),
            dropout=float(tf_cfg["dropout"]),
            horizon=horizon,
            max_len=int(tf_cfg["max_len"]),
        )
    raise KeyError(f"Unknown model: {name}")
