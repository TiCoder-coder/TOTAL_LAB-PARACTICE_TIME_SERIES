from __future__ import annotations

from typing import Any, Literal

import numpy as np
import pandas as pd

InterpolationMethod = Literal["time", "linear"]


def _validate_positive_int(value: int, name: str) -> int:
    if not isinstance(value, (int, np.integer)) or isinstance(value, bool) or value <= 0:
        raise ValueError(f"{name} must be a positive integer, got {value!r}")
    return int(value)


def _validate_ratio(value: float, name: str) -> float:
    if not isinstance(value, (int, float, np.floating)) or isinstance(value, bool):
        raise TypeError(f"{name} must be numeric, got {type(value).__name__}")
    ratio = float(value)
    if not 0.0 <= ratio < 1.0:
        raise ValueError(f"{name} must satisfy 0 <= value < 1, got {ratio}")
    return ratio


def _validate_threshold(value: float, name: str) -> float:
    if not isinstance(value, (int, float, np.floating)) or isinstance(value, bool):
        raise TypeError(f"{name} must be numeric, got {type(value).__name__}")
    threshold = float(value)
    if not np.isfinite(threshold) or threshold <= 0:
        raise ValueError(f"{name} must be a finite positive number, got {threshold}")
    return threshold


def _validate_series(series: pd.Series, name: str) -> pd.Series:
    if not isinstance(series, pd.Series):
        raise TypeError(f"{name} must be a pandas Series, got {type(series).__name__}")
    if not isinstance(series.index, pd.DatetimeIndex):
        raise TypeError(f"{name} must have a DatetimeIndex")
    if series.empty:
        raise ValueError(f"{name} must not be empty")
    return series.astype(float)


def simulate_missing_values(
    series: pd.Series,
    missing_ratio: float,
    random_seed: int,
    preserve_boundaries: bool = True,
) -> tuple[pd.Series, pd.Series]:
    clean = _validate_series(series, "series")
    ratio = _validate_ratio(missing_ratio, "missing_ratio")
    seed = _validate_positive_int(random_seed, "random_seed") if random_seed != 0 else 0

    observed_positions = np.flatnonzero(clean.notna().to_numpy())
    eligible_positions = observed_positions
    if preserve_boundaries and eligible_positions.size >= 2:
        eligible_positions = eligible_positions[1:-1]

    n_missing = int(round(ratio * len(clean)))
    n_missing = min(n_missing, eligible_positions.size)
    if n_missing == 0:
        mask = pd.Series(False, index=clean.index, name="is_simulated_missing")
        return clean.copy(), mask

    rng = np.random.default_rng(seed)
    sampled = rng.choice(eligible_positions, size=n_missing, replace=False)
    mask = pd.Series(False, index=clean.index, name="is_simulated_missing")
    mask.iloc[np.sort(sampled)] = True

    corrupted = clean.copy()
    corrupted.loc[mask] = np.nan
    corrupted.name = clean.name
    return corrupted, mask


def summarize_missing_values(series: pd.Series) -> dict[str, Any]:
    clean = _validate_series(series, "series")
    n_total = int(len(clean))
    n_missing = int(clean.isna().sum())
    return {
        "n_observations": n_total,
        "n_missing": n_missing,
        "missing_ratio": float(n_missing / n_total),
        "missing_percentage": float(n_missing / n_total * 100.0),
        "missing_timestamps": [str(ts) for ts in clean.index[clean.isna()]],
    }


def impute_forward_fill(series: pd.Series) -> pd.Series:
    clean = _validate_series(series, "series")
    filled = clean.ffill()
    filled.name = clean.name
    return filled


def impute_interpolation(
    series: pd.Series,
    method: InterpolationMethod = "time",
    limit_area: str | None = "inside",
) -> pd.Series:
    clean = _validate_series(series, "series")
    if method not in ("time", "linear"):
        raise ValueError(f"Unsupported interpolation method: {method!r}")
    if limit_area not in (None, "inside", "outside"):
        raise ValueError(f"Unsupported limit_area: {limit_area!r}")
    filled = clean.interpolate(method=method, limit_area=limit_area)
    filled.name = clean.name
    return filled


def evaluate_imputation(
    ground_truth: pd.Series,
    candidate: pd.Series,
    mask: pd.Series,
) -> dict[str, Any]:
    truth = _validate_series(ground_truth, "ground_truth")
    estimate = _validate_series(candidate, "candidate")
    if not truth.index.equals(estimate.index):
        raise ValueError("ground_truth and candidate must share the same index")
    if not truth.index.equals(mask.index):
        raise ValueError("mask must share the index of ground_truth")

    masked = mask.astype(bool)
    n_masked = int(masked.sum())
    recovered = masked & estimate.notna()
    n_recovered = int(recovered.sum())
    evaluation = recovered & truth.notna()
    n_evaluated = int(evaluation.sum())

    if n_evaluated == 0:
        mae = None
        rmse = None
    else:
        errors = estimate[evaluation] - truth[evaluation]
        mae = float(errors.abs().mean())
        rmse = float(np.sqrt((errors**2).mean()))

    return {
        "n_masked": n_masked,
        "n_recovered": n_recovered,
        "n_remaining_missing": int(masked.sum() - n_recovered),
        "recovery_coverage": float(n_recovered / n_masked) if n_masked else None,
        "n_evaluated": n_evaluated,
        "mae": mae,
        "rmse": rmse,
    }


def compute_rolling_statistics(
    series: pd.Series,
    window: int,
    min_periods: int | None = None,
    ddof: int = 1,
) -> pd.DataFrame:
    clean = _validate_series(series, "series")
    window = _validate_positive_int(window, "window")
    effective_min = min_periods if min_periods is not None else window
    _validate_positive_int(effective_min, "min_periods")
    if effective_min > window:
        raise ValueError("min_periods must not exceed window")
    if ddof < 0 or ddof >= window:
        raise ValueError(f"ddof must satisfy 0 <= ddof < window, got {ddof}")

    rolling = clean.rolling(window=window, min_periods=effective_min)
    return pd.DataFrame(
        {
            "observed": clean,
            "rolling_mean": rolling.mean(),
            "rolling_variance": rolling.var(ddof=ddof),
            "rolling_std": rolling.std(ddof=ddof),
        }
    )


def detect_rolling_outliers(
    series: pd.Series,
    window: int,
    min_periods: int | None = None,
    ddof: int = 1,
    z_threshold: float = 3.0,
) -> pd.DataFrame:
    clean = _validate_series(series, "series")
    window = _validate_positive_int(window, "window")
    threshold = _validate_threshold(z_threshold, "z_threshold")
    stats = compute_rolling_statistics(clean.shift(1), window, min_periods, ddof)

    std = stats["rolling_std"]
    mean = stats["rolling_mean"]
    evaluable = std.notna() & (std > 0) & clean.notna()
    score = pd.Series(np.nan, index=clean.index, name="rolling_score")
    score[evaluable] = (clean[evaluable] - mean[evaluable]) / std[evaluable]
    flag = (score.abs() > threshold).fillna(False)

    return pd.DataFrame(
        {
            "observed": clean,
            "rolling_mean": mean,
            "rolling_variance": stats["rolling_variance"],
            "rolling_std": std,
            "rolling_score": score,
            "rolling_outlier_flag": flag.astype(bool),
            "rolling_evaluable": evaluable.astype(bool),
        }
    )


def detect_zscore_outliers(
    series: pd.Series,
    z_threshold: float = 3.0,
    ddof: int = 1,
) -> pd.DataFrame:
    clean = _validate_series(series, "series")
    threshold = _validate_threshold(z_threshold, "z_threshold")
    valid = clean.dropna()
    if valid.empty:
        raise ValueError("series contains no valid observations")

    mean = float(valid.mean())
    std = float(valid.std(ddof=ddof))
    evaluable = clean.notna() & np.isfinite(clean)
    if std == 0 or not np.isfinite(std):
        score = pd.Series(0.0, index=clean.index).where(evaluable, np.nan)
        flag = pd.Series(False, index=clean.index)
    else:
        score = ((clean - mean) / std).where(evaluable)
        flag = (score.abs() > threshold).fillna(False)

    return pd.DataFrame(
        {
            "observed": clean,
            "zscore": score,
            "zscore_outlier_flag": flag.astype(bool),
            "zscore_evaluable": evaluable.astype(bool),
        }
    )


def detect_iqr_outliers(series: pd.Series, iqr_multiplier: float = 1.5) -> pd.DataFrame:
    clean = _validate_series(series, "series")
    multiplier = _validate_threshold(iqr_multiplier, "iqr_multiplier")
    valid = clean.dropna()
    if valid.empty:
        raise ValueError("series contains no valid observations")

    q1 = float(valid.quantile(0.25))
    q3 = float(valid.quantile(0.75))
    iqr = q3 - q1
    lower_bound = q1 - multiplier * iqr
    upper_bound = q3 + multiplier * iqr
    evaluable = clean.notna() & np.isfinite(clean)

    if iqr == 0:
        flag = pd.Series(False, index=clean.index)
    else:
        flag = ((clean < lower_bound) | (clean > upper_bound)).fillna(False)

    return pd.DataFrame(
        {
            "observed": clean,
            "q1": q1,
            "q3": q3,
            "iqr": iqr,
            "lower_bound": lower_bound,
            "upper_bound": upper_bound,
            "iqr_outlier_flag": flag.astype(bool),
            "iqr_evaluable": evaluable.astype(bool),
        }
    )


def simulate_outliers(
    series: pd.Series,
    outlier_count: int,
    magnitude_in_std: float,
    random_seed: int,
) -> tuple[pd.Series, pd.DataFrame]:
    clean = _validate_series(series, "series")
    count = _validate_positive_int(outlier_count, "outlier_count")
    magnitude = _validate_threshold(magnitude_in_std, "magnitude_in_std")
    seed = _validate_positive_int(random_seed, "random_seed") if random_seed != 0 else 0

    valid_positions = np.flatnonzero(clean.notna().to_numpy())
    if valid_positions.size < count + 2:
        raise ValueError("series is too short for the requested outlier_count")

    rng = np.random.default_rng(seed + 1)
    sampled = rng.choice(valid_positions[1:-1], size=count, replace=False)
    sampled = np.sort(sampled)

    std = float(clean.dropna().std(ddof=1))
    direction = rng.choice([-1.0, 1.0], size=count)
    delta = direction * magnitude * std

    corrupted = clean.copy()
    corrupted.iloc[sampled] = corrupted.iloc[sampled].to_numpy() + delta
    corrupted.name = clean.name

    ground_truth = pd.DataFrame(
        {
            "timestamp": clean.index[sampled],
            "original_value": clean.iloc[sampled].to_numpy(),
            "injected_value": corrupted.iloc[sampled].to_numpy(),
            "injection_delta": delta,
            "is_injected_outlier": True,
        }
    ).set_index("timestamp")
    return corrupted, ground_truth


def compare_outlier_detections(
    detections: dict[str, pd.Series],
    injected: pd.Series | None = None,
) -> pd.DataFrame:
    if not detections:
        raise ValueError("detections must not be empty")
    index = next(iter(detections.values())).index
    for name, flags in detections.items():
        if not flags.index.equals(index):
            raise ValueError(f"detection series {name!r} has a different index")

    table = pd.DataFrame({name: flags.astype(bool) for name, flags in detections.items()})
    if injected is not None:
        if not injected.index.equals(index):
            raise ValueError("injected mask has a different index")
        labels = injected.astype(bool)
        table["is_injected_outlier"] = labels
        for name in detections:
            detected = table[name]
            true_positive = int((detected & labels).sum())
            table[f"{name}_detected_injected"] = detected & labels
            table[f"{name}_precision"] = (
                float(true_positive / detected.sum()) if detected.sum() else None
            )
            table[f"{name}_recall"] = (
                float(true_positive / labels.sum()) if labels.sum() else None
            )
    table["n_detectors_flagging"] = (
        table[[name for name in detections]].astype(int).sum(axis=1)
    )
    return table


def treat_outliers(
    series: pd.Series,
    outlier_mask: pd.Series,
    method: InterpolationMethod = "time",
) -> tuple[pd.Series, pd.DataFrame]:
    clean = _validate_series(series, "series")
    if not clean.index.equals(outlier_mask.index):
        raise ValueError("outlier_mask must share the index of series")

    mask = outlier_mask.astype(bool) & clean.notna()
    treated = clean.copy()
    treated.loc[mask] = np.nan
    treated = treated.interpolate(method=method, limit_area="inside")
    treated.name = clean.name

    log = pd.DataFrame(
        {
            "timestamp": clean.index[mask],
            "original_value": clean[mask].to_numpy(),
            "treated_value": treated[mask].to_numpy(),
        }
    ).set_index("timestamp")
    return treated, log
