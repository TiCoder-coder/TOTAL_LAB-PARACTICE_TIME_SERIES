"""Reusable infrastructure and domain modules for Lab 1 Time Series analysis."""

from artifact_io import (
    ensure_exercise_output_dir,
    save_dataframe_csv,
    save_figure,
    save_summary_json,
)
from autocorrelation import (
    compute_acf_pacf_table,
    extract_highlight_lags,
    summarize_acf_pacf,
    verify_seasonal_local_peaks,
)
from config_loader import get_lab_dir, load_config, load_env, resolve_lab_paths
from data_loader import (
    clean_air_passengers,
    compare_raw_vs_preprocessed,
    ensure_raw_dataset,
    load_or_prepare_dataset,
    load_preprocessed_dataset,
    summarize_univariate_distribution,
)
from visualization import (
    plot_acf_pacf_panel,
    plot_timeseries,
    plot_univariate_distribution,
)

__all__ = [
    "clean_air_passengers",
    "compare_raw_vs_preprocessed",
    "compute_acf_pacf_table",
    "ensure_exercise_output_dir",
    "ensure_raw_dataset",
    "extract_highlight_lags",
    "get_lab_dir",
    "load_config",
    "load_env",
    "load_or_prepare_dataset",
    "load_preprocessed_dataset",
    "plot_acf_pacf_panel",
    "plot_timeseries",
    "plot_univariate_distribution",
    "resolve_lab_paths",
    "save_dataframe_csv",
    "save_figure",
    "save_summary_json",
    "summarize_acf_pacf",
    "summarize_univariate_distribution",
    "verify_seasonal_local_peaks",
]
