"""Side-by-side ACF comparison tables between white noise and a real series."""

from __future__ import annotations

import pandas as pd


def build_acf_comparison(
    noise_table: pd.DataFrame,
    noise_bound: float,
    series_table: pd.DataFrame,
    series_bound: float,
) -> pd.DataFrame:
    columns = {"lag": noise_table.loc[noise_table["lag"] > 0, "lag"].to_numpy()}
    for name, table, bound in (
        ("white_noise", noise_table, noise_bound),
        ("airpassengers", series_table, series_bound),
    ):
        tested = table[table["lag"] > 0]
        columns[f"acf_{name}"] = tested["ACF"].to_numpy()
        columns[f"bound_{name}"] = round(float(bound), 4)
        columns[f"outside_{name}"] = tested["ACF_significant_95pct"].to_numpy()
    return pd.DataFrame(columns)
