import matplotlib.pyplot as plt
import pandas as pd

from visualization import plot_monthly_profile, plot_rolling_statistics, plot_series, style_table


def test_plot_functions_return_figures():
    index = pd.date_range("2000-01-01", periods=24, freq="MS")
    series = pd.Series(range(24), index=index)
    profile = pd.DataFrame({"mean": range(1, 13), "std": [1] * 12}, index=range(1, 13))
    figures = [
        plot_series(series),
        plot_rolling_statistics(series, 12),
        plot_monthly_profile(profile),
    ]
    assert all(hasattr(figure, "savefig") for figure in figures)
    for figure in figures:
        plt.close(figure)


def test_style_table_has_gradient_and_escapes_html():
    table = style_table(
        pd.DataFrame({"value": [1.25], "label": ["<unsafe>"]}),
        caption="Results",
    ).to_html()
    assert "linear-gradient" in table
    assert "&lt;unsafe&gt;" in table
