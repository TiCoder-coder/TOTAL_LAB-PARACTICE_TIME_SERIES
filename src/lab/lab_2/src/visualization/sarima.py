import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.figure import Figure
from statsmodels.tsa.seasonal import STL

from .theme import BLUE, CHART_STYLE, NAVY, SKY, finish_axes


def plot_train_test_series(
    train: pd.Series,
    test: pd.Series,
    title: str = "AirPassengers (Train solid, Test dashed)",
    figsize: tuple[float, float] = (11.0, 4.5),
) -> Figure:
    if train.empty or test.empty:
        raise ValueError("train and test must both be non-empty")
    with plt.rc_context(CHART_STYLE):
        fig, ax = plt.subplots(figsize=figsize, layout="constrained")
        ax.fill_between(train.index, train.to_numpy(), color=SKY, alpha=0.14)
        ax.plot(
            train.index,
            train.to_numpy(),
            color=BLUE,
            linewidth=2.0,
            linestyle="-",
            label=f"Train ({train.index[0].strftime('%Y-%m')} to {train.index[-1].strftime('%Y-%m')}, n={len(train)})",
        )
        test_bridge = pd.concat([train.iloc[[-1]], test])
        ax.plot(
            test_bridge.index,
            test_bridge.to_numpy(),
            color=NAVY,
            linewidth=2.0,
            linestyle="--",
            label=f"Test ({test.index[0].strftime('%Y-%m')} to {test.index[-1].strftime('%Y-%m')}, n={len(test)})",
        )
        ax.axvline(test.index[0], color=SKY, linestyle=":", linewidth=1.4)
        finish_axes(ax, title, "Passengers")
        ax.set_xlabel("Date")
        ax.legend(loc="upper left")
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
        return fig


def plot_stl_decomposition(
    series: pd.Series,
    period: int = 12,
    title: str = "STL Decomposition (Train)",
    figsize: tuple[float, float] = (11.0, 7.5),
) -> Figure:
    if period < 2:
        raise ValueError(f"period must be >= 2, got {period}")
    stl_result = STL(series.astype(float), period=period).fit()
    components = [
        ("Observed", stl_result.observed, BLUE),
        ("Trend", stl_result.trend, NAVY),
        ("Seasonal", stl_result.seasonal, BLUE),
        ("Residual", stl_result.resid, SKY),
    ]
    with plt.rc_context(CHART_STYLE):
        fig, axes = plt.subplots(
            len(components),
            1,
            figsize=figsize,
            sharex=True,
            layout="constrained",
        )
        for idx, (label, values, color) in enumerate(components):
            ax = axes[idx]
            if label == "Residual":
                ax.vlines(values.index, 0, values.to_numpy(), color=color, linewidth=1.2)
                ax.axhline(0, color=NAVY, linewidth=0.9)
            else:
                ax.plot(values.index, values.to_numpy(), color=color, linewidth=1.6)
            panel_title = title if idx == 0 else ""
            finish_axes(ax, panel_title, label)
        axes[-1].set_xlabel("Date")
        axes[-1].xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
        return fig


def plot_model_comparison(
    train: pd.Series,
    test: pd.Series,
    forecasts: dict[str, pd.Series],
    title: str = "SARIMA vs ARIMA Forecast Comparison",
    figsize: tuple[float, float] = (11.0, 4.5),
) -> Figure:
    if train.empty or test.empty:
        raise ValueError("train and test must both be non-empty")
    if not isinstance(forecasts, dict) or not forecasts:
        raise ValueError("forecasts must be a non-empty dict of model name -> pd.Series")
    palette = ["#d97706", "#059669", "#7c3aed", "#dc2626"]
    linestyles = ["-", "-.", ":", "--"]
    with plt.rc_context(CHART_STYLE):
        fig, ax = plt.subplots(figsize=figsize, layout="constrained")
        ax.plot(
            train.index,
            train.to_numpy(),
            color=BLUE,
            linewidth=1.8,
            linestyle="-",
            label=f"Train (n={len(train)})",
        )
        test_bridge = pd.concat([train.iloc[[-1]], test])
        ax.plot(
            test_bridge.index,
            test_bridge.to_numpy(),
            color=NAVY,
            linewidth=2.0,
            linestyle="--",
            label=f"Test actual (n={len(test)})",
        )
        for idx, (model_name, series) in enumerate(forecasts.items()):
            color = palette[idx % len(palette)]
            style = linestyles[idx % len(linestyles)]
            ax.plot(
                series.index,
                series.to_numpy(),
                color=color,
                linewidth=2.0,
                linestyle=style,
                label=model_name,
            )
        ax.axvline(test.index[0], color=SKY, linestyle=":", linewidth=1.4)
        finish_axes(ax, title, "Passengers")
        ax.set_xlabel("Date")
        ax.legend(loc="upper left", ncol=2)
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
        return fig
