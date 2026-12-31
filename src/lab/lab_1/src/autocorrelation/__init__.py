"""Reusable ACF/PACF computation, seasonal peak verification, and summary helpers.

Public API (unchanged from the former `autocorrelation.py`):
`compute_acf_pacf_table`, `extract_highlight_lags`, `verify_seasonal_local_peaks`,
`summarize_acf_pacf`.
"""

from .seasonal import extract_highlight_lags, verify_seasonal_local_peaks
from .summary import summarize_acf_pacf
from .table import compute_acf_pacf_table

__all__ = [
    "compute_acf_pacf_table",
    "extract_highlight_lags",
    "summarize_acf_pacf",
    "verify_seasonal_local_peaks",
]
