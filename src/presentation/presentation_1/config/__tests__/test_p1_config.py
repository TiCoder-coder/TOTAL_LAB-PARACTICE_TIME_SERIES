from __future__ import annotations

import sys
from pathlib import Path

PRESENTATION_DIR = Path(__file__).resolve().parents[2]
SRC_DIR = PRESENTATION_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from settings_loader import REQUIRED_SECTIONS, load_settings


def test_p1_config_has_all_sections() -> None:
    settings = load_settings(PRESENTATION_DIR / "config" / "config.yaml")
    for section in REQUIRED_SECTIONS:
        assert section in settings


def test_p1_config_matches_approved_design() -> None:
    settings = load_settings(PRESENTATION_DIR / "config" / "config.yaml")
    data = settings["data"]
    assert data["input_window"] == 24
    assert data["horizon"] == 12
    assert data["test_months"] == 12
    assert data["rolling_window"] == 12
    assert settings["features"]["multivariate"] == [
        "passengers",
        "month_sin",
        "month_cos",
        "year",
        "rolling_mean_12",
    ]
    assert settings["features"]["univariate"] == ["passengers"]


def test_p1_config_seeds_include_headline_seed() -> None:
    training = load_settings(PRESENTATION_DIR / "config" / "config.yaml")["training"]
    assert training["seeds"] == [42, 43, 44, 45, 46]
    assert training["headline_seed"] in training["seeds"]


def test_p1_config_benchmark_fits_positional_encoding() -> None:
    settings = load_settings(PRESENTATION_DIR / "config" / "config.yaml")
    assert max(settings["benchmark"]["window_lengths"]) <= settings["models"]["transformer"]["max_len"]


def test_p1_config_part2_exercises_cover_lab1() -> None:
    part2 = load_settings(PRESENTATION_DIR / "config" / "config.yaml")["part2"]
    assert [item["key"] for item in part2["exercises"]] == [
        "exercise_1_acf_pacf",
        "exercise_2_white_noise",
        "exercise_3_decomposition",
        "exercise_4_data_quality",
        "exercise_5_visualization",
    ]
