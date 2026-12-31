"""Time-series data quality engineering: missing values, imputation, rolling stats, outliers.

Public API (unchanged from the former `data_quality.py`):
`simulate_missing_values`, `summarize_missing_values`, `impute_forward_fill`,
`impute_interpolation`, `evaluate_imputation`, `compute_rolling_statistics`,
`detect_rolling_outliers`, `detect_zscore_outliers`, `detect_iqr_outliers`,
`simulate_outliers`, `compare_outlier_detections`, `treat_outliers`.
"""

from .detection import (
    compare_outlier_detections,
    detect_iqr_outliers,
    detect_rolling_outliers,
    detect_zscore_outliers,
)
from .imputation import evaluate_imputation, impute_forward_fill, impute_interpolation
from .missing import simulate_missing_values, summarize_missing_values
from .rolling import compute_rolling_statistics
from .treatment import simulate_outliers, treat_outliers
from .validation import InterpolationMethod

__all__ = [
    "InterpolationMethod",
    "compare_outlier_detections",
    "compute_rolling_statistics",
    "detect_iqr_outliers",
    "detect_rolling_outliers",
    "detect_zscore_outliers",
    "evaluate_imputation",
    "impute_forward_fill",
    "impute_interpolation",
    "simulate_missing_values",
    "simulate_outliers",
    "summarize_missing_values",
    "treat_outliers",
]
