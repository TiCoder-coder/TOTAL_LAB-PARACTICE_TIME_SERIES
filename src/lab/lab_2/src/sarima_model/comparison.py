from typing import Any

import pandas as pd


def compare_models(rows: dict[str, dict[str, Any]]) -> pd.DataFrame:
    if not isinstance(rows, dict) or not rows:
        raise ValueError("rows must be a non-empty dict mapping model names to metric dicts")
    records: list[dict[str, Any]] = []
    required = ("mae", "rmse", "mape")
    for model_name, metrics in rows.items():
        if not isinstance(metrics, dict):
            raise TypeError(f"Metrics for {model_name!r} must be a dict")
        missing = [key for key in required if key not in metrics]
        if missing:
            raise ValueError(f"Metrics for {model_name!r} missing required keys: {missing}")
        row = {"model": str(model_name)}
        for key, value in metrics.items():
            row[str(key)] = value
        records.append(row)
    df = pd.DataFrame(records)
    return df.sort_values("rmse", ascending=True).reset_index(drop=True)
