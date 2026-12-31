"""Structural tests for the whole `src` package tree."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

DOMAIN_PACKAGES = [
    "artifact_io",
    "autocorrelation",
    "config_loader",
    "data_loader",
    "data_quality",
    "decomposition",
    "visualization",
    "white_noise",
]


@pytest.mark.parametrize("package", DOMAIN_PACKAGES)
def test_domain_package_has_init_and_readme(package: str) -> None:
    package_dir = SRC_DIR / package
    assert (package_dir / "__init__.py").is_file()
    assert (package_dir / "README.md").is_file()
    assert (package_dir / "__tests__").is_dir()


@pytest.mark.parametrize("package", DOMAIN_PACKAGES)
def test_domain_package_imports_and_exposes_all(package: str) -> None:
    module = __import__(package, fromlist=["__all__"])
    assert isinstance(module.__all__, list)
    for name in module.__all__:
        assert hasattr(module, name), f"{package}.__all__ lists missing name {name}"


def test_top_level_facade_still_exports_public_api() -> None:
    import src

    assert len(src.__all__) == 21
    assert len(set(src.__all__)) == len(src.__all__)
    for name in src.__all__:
        assert hasattr(src, name)
