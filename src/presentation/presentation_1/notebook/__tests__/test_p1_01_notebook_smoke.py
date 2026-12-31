from __future__ import annotations

import ast
import io
import json
import re
import tokenize
from pathlib import Path

import pandas as pd

NOTEBOOK_PATH = Path(__file__).resolve().parents[1] / "01_lstm_transformer_forecasting.ipynb"
PRESENTATION_DIR = Path(__file__).resolve().parents[2]
RESULTS_DIR = PRESENTATION_DIR / "results" / "part_1_lstm_transformer"


def _notebook() -> dict:
    assert NOTEBOOK_PATH.exists(), f"Missing notebook: {NOTEBOOK_PATH}"
    return json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))


def _cells(cell_type: str) -> list[dict]:
    return [cell for cell in _notebook()["cells"] if cell["cell_type"] == cell_type]


def _code() -> str:
    return "\n".join("".join(cell["source"]) for cell in _cells("code"))


def _output_text() -> str:
    chunks = []
    for cell in _cells("code"):
        for output in cell.get("outputs", []):
            if output.get("output_type") == "stream":
                chunks.append("".join(output.get("text", [])))
            for mime in ("text/plain", "text/markdown"):
                if mime in (output.get("data") or {}):
                    chunks.append("".join(output["data"][mime]))
    return "\n".join(chunks)


def test_p1_01_header_and_src_imports() -> None:
    header = "".join(_cells("markdown")[0]["source"])
    for field in ("- **Created**:", "- **Last Updated**:", "- **Author**:", "- **Objective**:", "## References"):
        assert field in header
    for module_name in ("settings_loader", "window_dataset", "reporting", "figures"):
        assert f"from {module_name} import" in _code()


def test_p1_01_required_headings() -> None:
    headings = "\n".join("".join(cell["source"]) for cell in _cells("markdown"))
    for heading in (
        "## 1. Define problem",
        "## 2. 5W1H giới thiệu chủ đề",
        "## 3. Dữ liệu và cửa sổ trượt",
        "## 4. LSTM biểu diễn thông tin quá khứ như thế nào",
        "## 5. Cơ chế attention của Transformer",
        "## 6. Sơ đồ so sánh LSTM và Transformer",
        "## 7. Dự báo đơn biến, đa biến và nhiều bước",
        "## 8. Demo: chạy lại một cấu hình bằng script",
        "## 9. Kết quả so sánh",
        "## 10. Chi phí tính toán",
        "## 11. Yêu cầu dữ liệu và giới hạn",
        "## 12. Sản phẩm và kết luận",
    ):
        assert heading in headings, f"Missing heading: {heading}"


def test_p1_01_executed_cleanly_with_inline_figures() -> None:
    code_cells = _cells("code")
    assert all(cell.get("execution_count") is not None for cell in code_cells)
    outputs = [output for cell in code_cells for output in cell.get("outputs", [])]
    assert not any(output.get("output_type") == "error" for output in outputs)
    assert sum("image/png" in (output.get("data") or {}) for output in outputs) == 7


def test_p1_01_code_cells_contain_no_comments_or_explanatory_strings() -> None:
    for cell in _cells("code"):
        source = "".join(cell["source"])
        tree = ast.parse(source)
        for node in ast.walk(tree):
            assert not (
                isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str)
            )
        comments = [t for t in tokenize.generate_tokens(io.StringIO(source).readline) if t.type == tokenize.COMMENT]
        assert comments == []


def test_p1_01_notebook_never_trains() -> None:
    code = _code()
    for forbidden in ("for epoch", ".backward(", "optimizer.step", "torch.optim", "train_one("):
        assert forbidden not in code, forbidden
    for line in code.splitlines():
        assert not line.lstrip().startswith(("!", "%"))
    assert "train.py" in code and "subprocess.run" in code


def test_p1_01_no_absolute_paths_in_saved_file() -> None:
    text = NOTEBOOK_PATH.read_text(encoding="utf-8")
    assert "/Users/" not in text and "/private/" not in text


def test_p1_01_markdown_links_resolve() -> None:
    link_pattern = re.compile(r"\]\((?!https?://|#)([^)]+)\)")
    for cell in _cells("markdown"):
        for target in link_pattern.findall("".join(cell["source"])):
            clean = target.strip("<>").split("#")[0]
            assert (NOTEBOOK_PATH.parent / clean).exists(), f"Broken link: {target}"


def test_p1_01_reported_numbers_match_results_csv() -> None:
    aggregate = pd.read_csv(RESULTS_DIR / "metrics_aggregate.csv")
    output = _output_text()
    for _, row in aggregate[aggregate["model"] != "seasonal_naive"].iterrows():
        assert f"{row['mae_mean']:.1f} ± {row['mae_std']:.1f}" in output
        assert f"{row['rmse_mean']:.1f} ± {row['rmse_std']:.1f}" in output
    summary = json.loads((RESULTS_DIR / "summary.json").read_text(encoding="utf-8"))
    assert summary["environment"]["machine"] in output
    assert "MAE trùng với bảng chính (seed 42): True" in output
