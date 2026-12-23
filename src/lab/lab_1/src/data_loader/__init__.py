"""Cache-first dataset acquisition, cleaning, and profiling for Lab 1.

Public API (unchanged from the former `data_loader.py`):
`ensure_raw_dataset`, `clean_air_passengers`, `load_or_prepare_dataset`,
`load_preprocessed_dataset`, `summarize_univariate_distribution`,
`compare_raw_vs_preprocessed`. `_download_from_kaggle` is re-exported so tests can
monkeypatch it at package level.
"""

from .acquisition import _download_from_kaggle, ensure_raw_dataset
from .cleaning import (
    clean_air_passengers,
    load_or_prepare_dataset,
    load_preprocessed_dataset,
)
from .profiling import compare_raw_vs_preprocessed, summarize_univariate_distribution

__all__ = [
    "clean_air_passengers",
    "compare_raw_vs_preprocessed",
    "ensure_raw_dataset",
    "load_or_prepare_dataset",
    "load_preprocessed_dataset",
    "summarize_univariate_distribution",
]
