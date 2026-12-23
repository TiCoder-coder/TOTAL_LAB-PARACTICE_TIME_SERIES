from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

SRC_DIR = Path(__file__).resolve().parents[1]
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from lab1_recap import build_recap, dig, key_findings_table, load_lab1_summaries, read_final_conclusion
from settings_loader import load_settings, resolve_paths


def test_p1_dig_follows_dotted_paths() -> None:
    payload = {"a": {"b-c": {"d": 3}}}
    assert dig(payload, "a.b-c.d") == 3
    with pytest.raises(KeyError):
        dig(payload, "a.x")


def test_p1_every_configured_finding_resolves_in_lab1_summaries() -> None:
    settings = load_settings()
    paths = resolve_paths(settings)
    exercises = settings["part2"]["exercises"]
    summaries = load_lab1_summaries(paths["lab1_results_dir"], exercises)
    table = key_findings_table(summaries, exercises)
    assert len(table) == sum(len(item["findings"]) for item in exercises)
    assert table["value"].notna().all()


def test_p1_configured_figures_exist_in_lab1_results() -> None:
    settings = load_settings()
    paths = resolve_paths(settings)
    for exercise in settings["part2"]["exercises"]:
        for figure in exercise["figures"]:
            assert (paths["lab1_results_dir"] / exercise["key"] / figure).exists(), figure


def test_p1_final_conclusion_is_first_paragraph_of_section(tmp_path: Path) -> None:
    report = tmp_path / "report.md"
    report.write_text("# T\n\n## 7. Kết luận\n\nĐoạn một.\n\nĐoạn hai.\n", encoding="utf-8")
    assert read_final_conclusion(report, "## 7. Kết luận") == "Đoạn một."


def test_p1_build_recap_writes_outputs_and_live_check_matches(tmp_path: Path) -> None:
    payload = build_recap(load_settings(), tmp_path)
    assert (tmp_path / "lab1_key_findings.csv").exists()
    saved = json.loads((tmp_path / "summary.json").read_text(encoding="utf-8"))
    assert saved["live_acf_check"]["matches_stored_summary"] is True
    assert payload["final_conclusion"].startswith("Từ toàn bộ kết quả")
