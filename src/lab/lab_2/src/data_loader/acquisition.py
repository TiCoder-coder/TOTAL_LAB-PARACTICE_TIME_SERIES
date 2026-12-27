import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


def _download_to_cache(dataset_cfg: dict[str, Any], download_cfg: dict[str, Any], cache_path: Path) -> None:
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    part_path = cache_path.with_name(cache_path.name + ".part")
    url = dataset_cfg["url"]
    request = urllib.request.Request(
        url,
        headers={"User-Agent": download_cfg["user_agent"]},
    )
    retries = int(download_cfg["retries"])
    timeout = float(download_cfg["timeout_seconds"])
    last_error: Exception | None = None
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                payload = response.read()
            if not payload:
                raise ValueError(f"Empty response from {url}")
            part_path.write_bytes(payload)
            part_path.replace(cache_path)
            return
        except (urllib.error.URLError, OSError, ValueError) as exc:
            last_error = exc
            part_path.unlink(missing_ok=True)
            if attempt + 1 < retries:
                time.sleep(0.5 * (attempt + 1))
    raise RuntimeError(
        f"Cannot download {url} to {cache_path} after {retries} attempts: {last_error}"
    ) from last_error


def ensure_raw_dataset(
    config: dict[str, Any], dataset_key: str, lab_dir: Path | None = None
) -> Path:
    from config_loader import get_lab_dir

    base_dir = lab_dir or get_lab_dir()
    dataset_cfg = config["datasets"][dataset_key]
    if "path" in dataset_cfg:
        source_path = base_dir.parents[2] / dataset_cfg["path"]
        if not source_path.exists():
            raise FileNotFoundError(
                f"Dataset {dataset_key} not found at configured path: {source_path}"
            )
        return source_path
    cache_path = base_dir / config["paths"]["raw_dir"] / dataset_cfg["filename"]
    if cache_path.exists():
        return cache_path
    _download_to_cache(dataset_cfg, config["download"], cache_path)
    return cache_path
