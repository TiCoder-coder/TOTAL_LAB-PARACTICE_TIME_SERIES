"""Reusable Matplotlib visualization primitives for Lab 1 time-series analysis.

Public API (unchanged from the former `visualization.py`): every `plot_*` builder.

`style` is imported first on purpose: it must set the Matplotlib backend before any
submodule imports `matplotlib.pyplot`.
"""

from . import style  # noqa: F401  (backend guard, must run first)
from .acf import (
    _draw_acf_with_bound,
    plot_acf_comparison,
    plot_acf_pacf_panel,
    plot_acf_with_bound,
)
from .data_quality import (
    plot_before_after_treatment,
    plot_imputation_comparison,
    plot_imputation_errors,
    plot_original_and_missing,
    plot_outlier_detection,
    plot_rolling_statistics,
)
from .decomposition import plot_decomposition_components, plot_residual_diagnostics
from .distribution import plot_univariate_distribution
from .seasonality import plot_seasonal_by_month, plot_seasonality_heatmap
from .timeseries import plot_full_timeseries_line, plot_rolling_mean_std, plot_timeseries
from .white_noise import plot_white_noise_series

__all__ = [
    "plot_acf_comparison",
    "plot_acf_pacf_panel",
    "plot_acf_with_bound",
    "plot_before_after_treatment",
    "plot_decomposition_components",
    "plot_full_timeseries_line",
    "plot_imputation_comparison",
    "plot_imputation_errors",
    "plot_original_and_missing",
    "plot_outlier_detection",
    "plot_residual_diagnostics",
    "plot_rolling_mean_std",
    "plot_rolling_statistics",
    "plot_seasonal_by_month",
    "plot_seasonality_heatmap",
    "plot_timeseries",
    "plot_univariate_distribution",
    "plot_white_noise_series",
]
