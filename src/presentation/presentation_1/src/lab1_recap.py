from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

import pandas as pd

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from settings_loader import load_airpassengers, load_settings, register_lab1_modules, resolve_paths


def dig(payload: dict[str, Any], path: str) -> Any:
    current: Any = payload
    for part in path.split("."):
        current = current[part]
    return current


def load_lab1_summaries(lab1_results_dir: Path, exercises: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    summaries = {}
    for exercise in exercises:
        path = lab1_results_dir / exercise["key"] / "summary.json"
        if not path.exists():
            raise FileNotFoundError(f"Missing Lab 1 summary: {path}")
        summaries[exercise["key"]] = json.loads(path.read_text(encoding="utf-8"))
    return summaries


def key_findings_table(summaries: dict[str, dict[str, Any]], exercises: list[dict[str, Any]]) -> pd.DataFrame:
    rows = []
    for exercise in exercises:
        for finding in exercise["findings"]:
            rows.append(
                {
                    "exercise": exercise["title"],
                    "metric": finding["label"],
                    "value": dig(summaries[exercise["key"]], finding["path"]),
                    "source": f"{exercise['key']}/summary.json::{finding['path']}",
                }
            )
    return pd.DataFrame(rows)


def read_final_conclusion(report_path: Path, heading: str) -> str:
    text = report_path.read_text(encoding="utf-8")
    start = text.index(heading) + len(heading)
    block = text[start:].strip()
    paragraphs = [part.strip() for part in block.split("\n\n") if part.strip()]
    return paragraphs[0]


def live_acf_check(settings: dict[str, Any], summaries: dict[str, dict[str, Any]]) -> dict[str, Any]:
    register_lab1_modules(settings)
    from autocorrelation import compute_acf_pacf_table

    series = load_airpassengers(settings)
    table, bound = compute_acf_pacf_table(series, max_lags=40)
    stored = summaries["exercise_1_acf_pacf"]
    result: dict[str, Any] = {"n_observations": int(len(series)), "confidence_bound_live": round(float(bound), 4)}
    result["confidence_bound_stored"] = float(stored["confidence_bound_95pct"])
    for lag in settings["part2"]["live_check_lags"]:
        live = float(table.loc[table["lag"] == lag, "ACF"].iloc[0])
        result[f"acf_lag{lag}_live"] = live
        result[f"acf_lag{lag}_stored"] = float(stored[f"acf_lag{lag}"])
    result["matches_stored_summary"] = all(
        abs(result[f"acf_lag{lag}_live"] - result[f"acf_lag{lag}_stored"]) < 1e-4
        for lag in settings["part2"]["live_check_lags"]
    ) and abs(result["confidence_bound_live"] - result["confidence_bound_stored"]) < 1e-4
    return result


def build_recap(settings: dict[str, Any], output_dir: Path | None = None) -> dict[str, Any]:
    paths = resolve_paths(settings)
    exercises = settings["part2"]["exercises"]
    summaries = load_lab1_summaries(paths["lab1_results_dir"], exercises)
    findings = key_findings_table(summaries, exercises)
    conclusion = read_final_conclusion(
        paths["lab1_results_dir"] / settings["part2"]["final_report"], settings["part2"]["conclusion_heading"]
    )
    live = live_acf_check(settings, summaries)
    target = output_dir or paths["part2_dir"]
    target.mkdir(parents=True, exist_ok=True)
    findings.to_csv(target / "lab1_key_findings.csv", index=False)
    payload = {
        "exercise": "presentation_1_part_2_lab1_recap",
        "source": "src/lab/lab_1/results",
        "n_findings": int(len(findings)),
        "live_acf_check": live,
        "final_report": settings["part2"]["final_report"],
        "final_conclusion": conclusion,
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
    }
    (target / "summary.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return payload


def main(argv: list[str] | None = None) -> dict[str, Any]:
    parser = argparse.ArgumentParser(description="Collect Lab 1 key findings for the presentation recap.")
    parser.add_argument("--output-dir", type=Path, default=None)
    args = parser.parse_args(argv)
    payload = build_recap(load_settings(), args.output_dir)
    print(json.dumps({"n_findings": payload["n_findings"], "matches": payload["live_acf_check"]["matches_stored_summary"]}))
    return payload


if __name__ == "__main__":
    main()
