"""White-noise simulation, diagnostics, and ACF comparison.

Public API (unchanged from the former `white_noise.py`):
`generate_white_noise`, `compute_series_acf`, `summarize_white_noise_check`,
`build_acf_comparison`.
"""

from .comparison import build_acf_comparison
from .diagnostics import compute_series_acf, summarize_white_noise_check
from .simulation import generate_white_noise

__all__ = [
    "build_acf_comparison",
    "compute_series_acf",
    "generate_white_noise",
    "summarize_white_noise_check",
]
