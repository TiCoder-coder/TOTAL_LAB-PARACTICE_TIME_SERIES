import json
import re
import sys
from pathlib import Path

import pandas as pd
import pytest

LAB_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = LAB_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from arima_model import fit_arima, forecast_arima, split_train_test
from config_loader import load_config
from data_loader import load_series
from diagnostics import residual_diagnostics
from metrics import compute_metrics

OUT_DIR = LAB_DIR / "results" / "exercise_5_arima"


@pytest.fixture(scope="module")
def summary():
    return json.loads((OUT_DIR / "summary.json").read_text(encoding="utf-8"))


def test_exercise_5_artifacts_and_contract(summary):
    cfg = load_config(LAB_DIR / "config" / "config.yaml")
    for name in summary["artifacts"]:
        path = OUT_DIR / name
        assert path.exists(), f"Missing artifact: {name}"
        assert path.stat().st_size > 0, f"Empty artifact: {name}"

    assert summary["exercise"] == "LAB2-EX5"
    assert summary["author"] == "Hoàng Văn Hưng"
    assert summary["dataset"] == "dataset1"
    assert summary["n_obs"] == 204
    assert summary["test_ratio"] == cfg["split"]["test_ratio"]
    assert summary["train_size"] == 163
    assert summary["test_size"] == 41
    assert summary["train_start"] == "1991-07-01"
    assert summary["train_end"] == "2005-01-01"
    assert summary["test_start"] == "2005-02-01"
    assert summary["test_end"] == "2008-06-01"

    assert len(summary["models"]) == len(cfg["arima"]["candidates"])
    for model_entry in summary["models"]:
        assert {"order", "aic", "bic", "converged", "trend"} <= set(model_entry.keys())
    assert {"mean", "std", "ljung_box", "is_white_noise", "skip_first", "model_df"} <= set(summary["residuals"].keys())
    assert {"10", "20"} == set(summary["residuals"]["ljung_box"].keys())


def test_exercise_5_recomputed_values_match_artifacts(summary):
    cfg = load_config(LAB_DIR / "config" / "config.yaml")
    series = load_series(cfg, "dataset1", LAB_DIR)
    train, test = split_train_test(series, float(cfg["split"]["test_ratio"]))

    selected_order = tuple(int(x) for x in summary["selected_model"]["order"])
    fit = fit_arima(train, selected_order)
    p, d, q = selected_order
    diag = residual_diagnostics(
        fit["resid"],
        skip_first=d,
        ljung_box_lags=[int(lag) for lag in cfg["diagnostics"]["ljung_box_lags"]],
        alpha=float(cfg["acf_pacf"]["alpha"]),
        model_df=p + q,
    )
    forecast = forecast_arima(fit, len(test), test.index)
    metrics = compute_metrics(test, forecast)

    assert summary["selected_model"]["aic"] == pytest.approx(fit["aic"])
    assert summary["selected_model"]["bic"] == pytest.approx(fit["bic"])
    assert summary["selected_model"]["converged"] is fit["converged"]
    assert summary["residuals"]["mean"] == pytest.approx(diag["mean"])
    assert summary["residuals"]["std"] == pytest.approx(diag["std"])
    assert summary["residuals"]["is_white_noise"] is diag["is_white_noise"]
    for lag in (10, 20):
        assert summary["residuals"]["ljung_box"][str(lag)]["lb_stat"] == pytest.approx(diag["ljung_box"][lag]["lb_stat"])
        assert summary["residuals"]["ljung_box"][str(lag)]["lb_pvalue"] == pytest.approx(diag["ljung_box"][lag]["lb_pvalue"])

    assert summary["mae"] == pytest.approx(metrics["mae"])
    assert summary["rmse"] == pytest.approx(metrics["rmse"])
    assert summary["mape"] == pytest.approx(metrics["mape"])

    forecast_csv = pd.read_csv(OUT_DIR / "forecast_vs_actual.csv")
    assert len(forecast_csv) == 41
    assert forecast_csv["forecast"].to_numpy() == pytest.approx(forecast.to_numpy())

    metrics_csv = pd.read_csv(OUT_DIR / "evaluation_metrics.csv")
    assert metrics_csv.loc[0, "mae"] == pytest.approx(metrics["mae"])
    assert metrics_csv.loc[0, "rmse"] == pytest.approx(metrics["rmse"])
    assert metrics_csv.loc[0, "mape_pct"] == pytest.approx(metrics["mape"])


def test_exercise_5_report_matches_summary_and_links_valid(summary):
    report_path = OUT_DIR / "REPORT.md"
    report = report_path.read_text(encoding="utf-8")
    selected = summary["selected_model"]
    residuals = summary["residuals"]
    worst_abs = summary["largest_abs_error"]
    worst_pct = summary["largest_pct_error"]

    expected_terms = [
        "5W1H",
        "Hoàng Văn Hưng",
        f"{selected['aic']:.4f}",
        f"{selected['bic']:.4f}",
        f"{residuals['mean']:.4f}",
        f"{residuals['std']:.4f}",
        f"{residuals['ljung_box']['10']['lb_stat']:.4f}",
        f"{residuals['ljung_box']['10']['lb_pvalue']:.4f}",
        f"{residuals['ljung_box']['20']['lb_stat']:.4f}",
        f"{summary['mae']:.4f}",
        f"{summary['rmse']:.4f}",
        f"{summary['mape']:.4f}",
        worst_abs["date"],
        f"{worst_abs['abs_error']:.4f}",
        worst_pct["date"],
        "Vì sao không được shuffle",
        "Ý nghĩa của `p, d, q`",
        "Mô hình có hội tụ không",
        "Residuals có phải white noise không",
        "Nếu residuals còn tự tương quan",
        "Dự đoán có bám sát xu hướng không",
        "Sai lệch lớn nhất xảy ra ở đâu",
        "Chỉ số nào nhạy với outlier nhất",
        "RMSE lớn hay nhỏ nói lên điều gì",
    ]
    for term in expected_terms:
        assert term in report, f"Missing expected content in REPORT.md: {term}"

    links = re.findall(r"\[[^\]]+\]\(([^)]+)\)", report)
    assert len(links) > 0
    for link in links:
        if link.startswith("http"):
            continue
        target = (report_path.parent / link.split("#")[0]).resolve()
        assert target.exists(), f"Broken relative link in REPORT.md: {link}"
