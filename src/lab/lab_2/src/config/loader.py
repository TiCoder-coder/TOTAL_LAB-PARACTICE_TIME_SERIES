from pathlib import Path
from typing import Any

REQUIRED_SECTIONS = (
    "datasets",
    "paths",
    "split",
    "seasonal",
    "adf",
    "acf_pacf",
    "arima",
    "diagnostics",
    "download",
    "eda",
    "visualization",
)

REQUIRED_KEYS = (
    "random_seed",
)

DATASET_KEYS = (
    "date_column",
    "value_column",
    "date_format",
    "freq",
    "expected_observations",
    "expected_start",
    "expected_end",
)


def get_lab_dir() -> Path:
    return Path(__file__).resolve().parents[2]


def resolve_lab_paths(
    config: dict[str, Any], lab_dir: Path | None = None
) -> dict[str, Path]:
    base_dir = lab_dir or get_lab_dir()
    paths_cfg = config["paths"]
    return {
        "lab_dir": base_dir,
        "raw_dir": base_dir / paths_cfg["raw_dir"],
        "processed_dir": base_dir / paths_cfg["processed_dir"],
        "results_dir": base_dir / paths_cfg["results_dir"],
    }


def _require_keys(mapping: dict[str, Any], keys: tuple[str, ...], prefix: str) -> None:
    missing = [f"{prefix}.{key}" for key in keys if key not in mapping]
    if missing:
        raise KeyError(f"Missing required config keys: {', '.join(missing)}")


def validate_config(config: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(config, dict):
        raise ValueError(f"Expected mapping in config YAML, got {type(config).__name__}")
    _require_keys(config, REQUIRED_SECTIONS + REQUIRED_KEYS, "config")
    for dataset_key in ("dataset1", "dataset2"):
        dataset_cfg = config["datasets"].get(dataset_key)
        if not isinstance(dataset_cfg, dict):
            raise KeyError(f"Missing required config key: datasets.{dataset_key}")
        source_keys = ("url", "filename") if dataset_key == "dataset1" else ("path",)
        _require_keys(dataset_cfg, (*source_keys, *DATASET_KEYS), f"datasets.{dataset_key}")
    _require_keys(config["paths"], ("raw_dir", "processed_dir", "results_dir"), "paths")
    _require_keys(config["split"], ("test_ratio",), "split")
    _require_keys(config["seasonal"], ("period", "d", "D", "test_start"), "seasonal")
    _require_keys(config["adf"], ("alpha", "regression", "autolag", "maxlag", "max_d"), "adf")
    _require_keys(config["acf_pacf"], ("nlags", "alpha"), "acf_pacf")
    _require_keys(config["arima"], ("candidates",), "arima")
    _require_keys(config["diagnostics"], ("ljung_box_lags",), "diagnostics")
    _require_keys(config["download"], ("retries", "timeout_seconds", "user_agent"), "download")
    _require_keys(config["eda"], ("rolling_window", "seasonal_period"), "eda")
    _require_keys(config["visualization"], ("dpi", "figsize_series"), "visualization")
    return config


def load_config(config_path: Path | None = None) -> dict[str, Any]:
    resolved_path = config_path or (get_lab_dir() / "config" / "config.yaml")
    if not resolved_path.exists():
        raise FileNotFoundError(f"Config file not found: {resolved_path}")
    with resolved_path.open("r", encoding="utf-8") as fh:
        import yaml

        config = yaml.safe_load(fh)
    return validate_config(config)
