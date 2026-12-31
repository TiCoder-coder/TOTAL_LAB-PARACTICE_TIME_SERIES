"""Local `.env` loading for Lab 1 (Kaggle credentials, never logged)."""

from __future__ import annotations

from pathlib import Path

from .paths import get_lab_dir


def load_env(lab_dir: Path | None = None) -> Path:
    """Load Lab 1 local `.env` into process environment if `python-dotenv` is installed."""
    target_dir = lab_dir or get_lab_dir()
    env_path = target_dir / ".env"
    try:
        from dotenv import load_dotenv

        if env_path.exists():
            load_dotenv(env_path)
    except ImportError:
        pass
    return env_path
