"""Журналирование запусков экспериментов в локальной директории ``runs/``.

Этап 1 — текущий цикл.
"""

from __future__ import annotations

import json
import platform
import subprocess
from dataclasses import asdict
from datetime import UTC, datetime
from importlib import metadata
from pathlib import Path
from typing import Any

from allegro_performer.config import ExperimentConfig

TRACKED_PACKAGES = (
    "partitura",
    "numpy",
    "scikit-learn",
    "mido",
    "pedalboard",
    "pyfluidsynth",
)


def _utc_now_iso() -> str:
    return datetime.now(UTC).isoformat()


def _utc_stamp() -> str:
    return datetime.now(UTC).strftime("%Y%m%d_%H%M%S")


def _run_git(args: list[str], cwd: Path) -> str | None:
    try:
        completed = subprocess.run(
            ["git", *args],
            cwd=cwd,
            capture_output=True,
            text=True,
            check=False,
        )
    except OSError:
        return None
    if completed.returncode != 0:
        return None
    return completed.stdout.strip()


def collect_environment_info(repo_root: Path | None = None) -> dict[str, Any]:
    """Собирает сведения о версии Python, библиотеках и состоянии git.

    Args:
        repo_root: Корень репозитория для опроса git (по умолчанию текущая директория).

    Returns:
        Словарь со сведениями об окружении для записи в ``env.json``.
    """
    cwd = repo_root or Path.cwd()
    packages: dict[str, str] = {}
    for pkg in TRACKED_PACKAGES:
        try:
            packages[pkg] = metadata.version(pkg)
        except metadata.PackageNotFoundError:
            packages[pkg] = "not_installed"

    git_commit = _run_git(["rev-parse", "--short", "HEAD"], cwd) or "unknown"
    git_status = _run_git(["status", "--porcelain"], cwd)
    git_dirty = bool(git_status) if git_status is not None else False

    return {
        "timestamp_utc": _utc_now_iso(),
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "git_commit": git_commit,
        "git_dirty": git_dirty,
        "packages": packages,
    }


def create_run_dir(
    config: ExperimentConfig,
    runs_root: Path = Path("runs"),
    *,
    dry_run: bool = False,
) -> Path:
    """Создаёт директорию запуска с копией конфига, сведениями об окружении и ``metrics.json``.

    Args:
        config: Валидированная конфигурация эксперимента.
        runs_root: Базовая папка для журналов запусков.
        dry_run: Если ``True``, начальный статус в ``metrics.json`` будет ``dry_run``.

    Returns:
        Путь к созданной директории запуска.
    """
    runs_root = Path(runs_root)
    runs_root.mkdir(parents=True, exist_ok=True)

    base_name = f"{_utc_stamp()}_{config.id}"
    run_dir = runs_root / base_name
    suffix = 1
    while run_dir.exists():
        run_dir = runs_root / f"{base_name}_{suffix}"
        suffix += 1
    run_dir.mkdir(parents=True, exist_ok=False)

    snapshot = asdict(config)
    snapshot["features"] = list(config.features)
    snapshot["targets"] = list(config.targets)
    (run_dir / "config_snapshot.json").write_text(
        json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    env_info = collect_environment_info()
    (run_dir / "env.json").write_text(
        json.dumps(env_info, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    initial_status = "dry_run" if dry_run else "started"
    write_run_metrics(run_dir, status=initial_status, metrics={}, error=None)
    return run_dir


def write_run_metrics(
    run_dir: Path,
    status: str,
    metrics: dict[str, Any] | None = None,
    error: str | None = None,
) -> Path:
    """Перезаписывает ``metrics.json`` в директории запуска.

    Args:
        run_dir: Директория запуска, созданная ``create_run_dir``.
        status: Строковый статус (например, ``dry_run``, ``completed``, ``not_implemented``).
        metrics: Словарь вычисленных метрик.
        error: Текст ошибки или причины остановки, если применимо.

    Returns:
        Путь к обновлённому файлу ``metrics.json``.
    """
    metrics_path = Path(run_dir) / "metrics.json"
    payload: dict[str, Any] = {
        "status": status,
        "timestamp_utc": _utc_now_iso(),
        "metrics": metrics if metrics is not None else {},
        "error": error,
    }
    metrics_path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return metrics_path
