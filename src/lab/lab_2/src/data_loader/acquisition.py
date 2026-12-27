import shutil
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


def _seed_local_cache(
    dataset_cfg: dict[str, Any], lab_dir: Path, cache_path: Path
) -> bool:
    local_seed = dataset_cfg.get("local_seed")
    if not local_seed or cache_path.exists():
        return False
    seed_path = lab_dir / "data" / local_seed
    if not seed_path.exists():
        return False
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(seed_path, cache_path)
    return True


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
    cache_path = base_dir / config["paths"]["raw_dir"] / dataset_cfg["filename"]
    if cache_path.exists():
        return cache_path
    if _seed_local_cache(dataset_cfg, base_dir, cache_path):
        return cache_path
    _download_to_cache(dataset_cfg, config["download"], cache_path)
    return cache_path
