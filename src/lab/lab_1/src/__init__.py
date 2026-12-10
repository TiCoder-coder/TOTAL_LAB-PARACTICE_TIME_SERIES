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
    ensure_raw_dataset,
    load_or_prepare_dataset,
)
from visualization import (
    plot_acf_pacf_panel,
    plot_timeseries,
)

__all__ = [
    "clean_air_passengers",
    "compute_acf_pacf_table",
    "ensure_exercise_output_dir",
    "ensure_raw_dataset",
    "extract_highlight_lags",
    "get_lab_dir",
    "load_config",
    "load_env",
    "load_or_prepare_dataset",
    "plot_acf_pacf_panel",
    "plot_timeseries",
    "resolve_lab_paths",
    "save_dataframe_csv",
    "save_figure",
    "save_summary_json",
    "summarize_acf_pacf",
    "verify_seasonal_local_peaks",
]
