"""Matplotlib backend guard (must be imported before any `pyplot` import)."""

from __future__ import annotations

import sys

import matplotlib

if "ipykernel" not in sys.modules:
    matplotlib.use("Agg")
