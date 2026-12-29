import html
import numbers

from typing import TYPE_CHECKING

import numpy as np
import pandas as pd

from .theme import BLUES

if TYPE_CHECKING:
    from pandas.io.formats.style import Styler


def _format_value(value, precision):
    if isinstance(value, (bool, np.bool_)):
        return "True" if value else "False"
    if isinstance(value, numbers.Integral):
        return f"{value:,}"
    if isinstance(value, numbers.Real):
        if pd.isna(value):
            return "—"
        if value != 0 and abs(value) < 10 ** (-precision):
            return f"{value:.{precision}e}"
        return f"{value:,.{precision}f}"
    if isinstance(value, pd.Timestamp):
        return value.strftime("%Y-%m-%d")
    if value is None:
        return "—"
    return str(value)


def style_table(
    data: pd.DataFrame | pd.Series,
    caption: str = "",
    precision: int = 4,
    gradient: bool = True,
    hide_index: bool = False,
) -> "Styler":
    frame = data.to_frame() if isinstance(data, pd.Series) else data
    styled = frame.style.format(
        lambda value: _format_value(value, precision), escape="html", na_rep="—",
    ).format_index(escape="html", axis=0).format_index(escape="html", axis=1)
    styled = styled.set_caption(html.escape(caption)).set_table_attributes(
        'style="border-collapse:separate;border-spacing:0;width:100%;'
        'max-width:1100px;margin:14px 0 24px;font-family:Arial,sans-serif;font-size:14px;"'
    ).set_table_styles([
        {"selector": "caption", "props": [
            ("text-align", "left"), ("color", "#123968"), ("font-size", "17px"),
            ("font-weight", "700"), ("padding", "12px 0"),
        ]},
        {"selector": "thead th", "props": [
            ("background", "linear-gradient(110deg,#123968,#2269b5,#438bc9)"),
            ("color", "#ffffff"), ("padding", "12px 14px"),
            ("text-align", "left"), ("border-bottom", "3px solid #90c6ef"),
        ]},
        {"selector": "tbody th", "props": [
            ("background-color", "#eef6fd"), ("color", "#123968"),
            ("padding", "10px 14px"), ("text-align", "left"),
            ("font-weight", "600"), ("border-bottom", "1px solid #dce9f5"),
        ]},
        {"selector": "td", "props": [
            ("color", "#123968"), ("background-color", "#ffffff"),
            ("padding", "10px 14px"), ("border-bottom", "1px solid #dce9f5"),
            ("text-align", "left"), ("vertical-align", "top"),
            ("white-space", "normal"), ("overflow-wrap", "anywhere"),
            ("max-width", "560px"), ("font-variant-numeric", "tabular-nums"),
        ]},
        {"selector": "tbody tr:hover td", "props": [
            ("outline", "1px solid #70b8ee"), ("outline-offset", "-1px"),
        ]},
    ])
    numeric = frame.select_dtypes(include="number").columns
    if gradient and len(numeric):
        styled = styled.background_gradient(cmap=BLUES, subset=list(numeric), axis=0)
    if hide_index:
        styled = styled.hide(axis="index")
    return styled
