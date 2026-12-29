import json
from pathlib import Path
from typing import Any

import pandas as pd
from matplotlib.figure import Figure


def ensure_exercise_output_dir(results_dir: Path, exercise_subdir: str) -> Path:
    out_dir = results_dir / exercise_subdir
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir


def save_figure(
    fig: Figure,
    output_path: Path,
    dpi: int = 150,
    close: bool = False,
) -> Path:
    import matplotlib.pyplot as plt

    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=dpi, bbox_inches="tight")
    if close:
        plt.close(fig)
    return output_path


def save_dataframe_csv(
    df: pd.DataFrame,
    output_path: Path,
    index: bool = False,
) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=index, encoding="utf-8")
    return output_path


def save_summary_json(
    summary: dict[str, Any],
    output_path: Path,
) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return output_path
