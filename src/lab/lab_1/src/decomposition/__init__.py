"""STL/Classical decomposition, strength metrics, residual diagnostics, and summary.

Public API (unchanged from the former `decomposition.py`):
`decompose_stl`, `decompose_classical`, `compute_component_strengths`,
`evaluate_residual_white_noise`, `build_components_dataframe`, `summarize_decomposition`.
"""

from .components import build_components_dataframe
from .methods import decompose_classical, decompose_stl
from .residuals import evaluate_residual_white_noise
from .strengths import compute_component_strengths
from .summary import summarize_decomposition

__all__ = [
    "build_components_dataframe",
    "compute_component_strengths",
    "decompose_classical",
    "decompose_stl",
    "evaluate_residual_white_noise",
    "summarize_decomposition",
]
