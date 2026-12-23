"""Configuration and path loading for Lab 1.

Public API (unchanged from the former `config_loader.py`):
`get_lab_dir`, `load_env`, `load_config`, `resolve_lab_paths`.
"""

from .environment import load_env
from .loader import REQUIRED_CONFIG_SECTIONS, load_config
from .paths import get_lab_dir, resolve_lab_paths

__all__ = [
    "REQUIRED_CONFIG_SECTIONS",
    "get_lab_dir",
    "load_config",
    "load_env",
    "resolve_lab_paths",
]
