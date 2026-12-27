import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[4]
SRC_DIR = ROOT / "src" / "lab" / "lab_2" / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))


def collect_python_files():
    package_dir = ROOT / "src" / "lab" / "lab_2" / "src"
    utils_dir = ROOT / "src" / "lab" / "lab_2" / "utils"
    test_dir = ROOT / "src" / "lab" / "lab_2" / "config" / "__tests__"
    files = list(package_dir.rglob("*.py")) + list(utils_dir.rglob("*.py")) + list(test_dir.rglob("*.py"))
    return [p for p in files if "__pycache__" not in p.parts]


@pytest.mark.parametrize("path", collect_python_files(), ids=lambda p: p.name)
def test_no_comments_or_docstrings_in_code(path):
    import ast

    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, (ast.Expr,)) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
            pytest.fail(f"Docstring found in {path.name}")
    for line in path.read_text(encoding="utf-8").splitlines():
        code_part = line.split('"')[0].split("'")[0]
        if "#" in code_part:
            pytest.fail(f"Comment found in {path.name}: {line.strip()}")
