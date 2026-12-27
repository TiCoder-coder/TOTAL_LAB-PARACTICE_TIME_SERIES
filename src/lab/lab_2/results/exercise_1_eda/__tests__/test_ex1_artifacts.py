from pathlib import Path


RESULT_DIR = Path(__file__).resolve().parents[1]


def test_eda_artifacts_exist():
    for name in (
        "01_original_series.png",
        "02_rolling_statistics.png",
        "03_monthly_profile.png",
        "summary.json",
        "REPORT.md",
    ):
        assert (RESULT_DIR / name).exists()
