from __future__ import annotations

import ast
import io
import tokenize
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[1]


def _modules() -> list[Path]:
    return sorted(SRC_DIR.glob("*.py"))


def test_p1_modules_exist() -> None:
    names = {path.stem for path in _modules()}
    assert {
        "settings_loader",
        "window_dataset",
        "models",
        "train",
        "evaluation",
        "mechanism_tools",
        "cost_benchmark",
        "diagram",
        "figures",
    } <= names


def test_p1_modules_have_no_comments() -> None:
    for path in _modules():
        source = path.read_text(encoding="utf-8")
        comments = [t for t in tokenize.generate_tokens(io.StringIO(source).readline) if t.type == tokenize.COMMENT]
        assert comments == [], f"{path.name}: {comments}"


def test_p1_modules_have_no_docstrings() -> None:
    for path in _modules():
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, (ast.Module, ast.FunctionDef, ast.ClassDef, ast.AsyncFunctionDef)):
                assert ast.get_docstring(node) is None, f"{path.name}: docstring in {getattr(node, 'name', 'module')}"


def test_p1_modules_do_not_hardcode_cuda() -> None:
    for path in _modules():
        source = path.read_text(encoding="utf-8")
        assert '"cuda:0"' not in source
