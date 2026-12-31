from __future__ import annotations

import ast
import io
import json
import re
import tokenize
from pathlib import Path

NOTEBOOK_PATH = Path(__file__).resolve().parents[1] / "02_lab1_recap.ipynb"


def _notebook() -> dict:
    assert NOTEBOOK_PATH.exists(), f"Missing notebook: {NOTEBOOK_PATH}"
    return json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))


def _cells(cell_type: str) -> list[dict]:
    return [cell for cell in _notebook()["cells"] if cell["cell_type"] == cell_type]


def _code() -> str:
    return "\n".join("".join(cell["source"]) for cell in _cells("code"))


def test_p1_02_header_and_lab1_module_imports() -> None:
    header = "".join(_cells("markdown")[0]["source"])
    for field in ("- **Created**:", "- **Last Updated**:", "- **Author**:", "- **Objective**:", "## References"):
        assert field in header
    code = _code()
    for module_name in ("settings_loader", "lab1_recap", "autocorrelation", "config_loader", "data_loader"):
        assert f"from {module_name} import" in code


def test_p1_02_required_headings() -> None:
    headings = "\n".join("".join(cell["source"]) for cell in _cells("markdown"))
    for heading in (
        "## 1. Define problem",
        "## 2. 5W1H giới thiệu Lab 1",
        "## 3. Demo code: dữ liệu và ACF/PACF tính trực tiếp",
        "## 4. Kết quả các bài tập Lab 1",
        "## 5. Sản phẩm và kết luận",
    ):
        assert heading in headings, f"Missing heading: {heading}"


def test_p1_02_executed_cleanly_with_inline_figures() -> None:
    code_cells = _cells("code")
    assert all(cell.get("execution_count") is not None for cell in code_cells)
    outputs = [output for cell in code_cells for output in cell.get("outputs", [])]
    assert not any(output.get("output_type") == "error" for output in outputs)
    assert sum("image/png" in (output.get("data") or {}) for output in outputs) == 7


def test_p1_02_live_acf_check_matches_and_is_displayed() -> None:
    texts = []
    for cell in _cells("code"):
        for output in cell.get("outputs", []):
            if output.get("output_type") == "stream":
                texts.append("".join(output["text"]))
    assert any("Tính lại khớp với kết quả đã lưu: True" in text for text in texts)


def test_p1_02_code_cells_contain_no_comments_or_explanatory_strings() -> None:
    for cell in _cells("code"):
        source = "".join(cell["source"])
        tree = ast.parse(source)
        for node in ast.walk(tree):
            assert not (
                isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str)
            )
        comments = [t for t in tokenize.generate_tokens(io.StringIO(source).readline) if t.type == tokenize.COMMENT]
        assert comments == []


def test_p1_02_no_absolute_paths_and_no_new_analysis_code() -> None:
    text = NOTEBOOK_PATH.read_text(encoding="utf-8")
    assert "/Users/" not in text and "/private/" not in text
    code = _code()
    for forbidden in ("statsmodels", "STL(", "seasonal_decompose", "torch"):
        assert forbidden not in code, forbidden


def test_p1_02_markdown_links_resolve() -> None:
    link_pattern = re.compile(r"\]\((?!https?://|#)([^)]+)\)")
    for cell in _cells("markdown"):
        for target in link_pattern.findall("".join(cell["source"])):
            clean = target.strip("<>").split("#")[0]
            assert (NOTEBOOK_PATH.parent / clean).exists(), f"Broken link: {target}"
