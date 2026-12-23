"""Structural tests for the `decomposition` package layout."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

LAB_DIR = Path(__file__).resolve().parents[3]
if str(LAB_DIR / "src") not in sys.path:
    sys.path.insert(0, str(LAB_DIR / "src"))

import decomposition  # noqa: E402
from decomposition.methods import decompose_classical, decompose_stl  # noqa: E402
from decomposition.summary import summarize_decomposition  # noqa: E402

EXPECTED_PUBLIC_API = {
    "build_components_dataframe",
    "compute_component_strengths",
    "decompose_classical",
    "decompose_stl",
    "evaluate_residual_white_noise",
    "summarize_decomposition",
}


def test_facade_exposes_full_public_api() -> None:
    assert set(decomposition.__all__) == EXPECTED_PUBLIC_API
    for name in EXPECTED_PUBLIC_API:
        assert callable(getattr(decomposition, name))


@pytest.mark.parametrize("submodule", ["methods", "summary", "validation", "strengths", "residuals", "components"])
def test_submodules_are_importable(submodule: str) -> None:
    assert __import__(f"decomposition.{submodule}", fromlist=["_"])


def test_subpackage_facades_reexport_expected_names() -> None:
    assert decompose_stl.__module__ == "decomposition.methods.stl"
    assert decompose_classical.__module__ == "decomposition.methods.classical"
    assert summarize_decomposition.__module__ == "decomposition.summary.report"
