from pathlib import Path


RESULT_DIR = Path(__file__).resolve().parents[1]


def test_adf_artifacts_exist():
    for name in ("adf_result.csv", "summary.json", "REPORT.md"):
        assert (RESULT_DIR / name).exists()
