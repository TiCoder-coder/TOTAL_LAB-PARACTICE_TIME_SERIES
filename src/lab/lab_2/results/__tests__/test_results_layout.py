from pathlib import Path


RESULTS_DIR = Path(__file__).resolve().parents[1]


def test_exercise_result_directories_exist():
    assert (RESULTS_DIR / "exercise_1_eda").is_dir()
    assert (RESULTS_DIR / "exercise_2_adf_original").is_dir()
