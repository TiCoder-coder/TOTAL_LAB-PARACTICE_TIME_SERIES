"""Decomposition summary builders (trend dynamics, seasonal profile, per-method, report)."""

from .method import _summarize_single_method
from .report import summarize_decomposition
from .seasonal import _summarize_seasonal_profile
from .trend import _summarize_trend_dynamics

__all__ = [
    "_summarize_seasonal_profile",
    "_summarize_single_method",
    "_summarize_trend_dynamics",
    "summarize_decomposition",
]
