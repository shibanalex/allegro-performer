"""Загрузка датасетов с фиксацией коммита и SHA-256 манифестом.

Этап 1 — текущий цикл.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

from allegro_performer.data.registry import DatasetSpec, get_dataset_spec

MANIFEST_FILENAME = "manifest.json"
_HASH_CHUNK_BYTES = 1024 * 1024


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        while chunk := fh.read(_HASH_CHUNK_BYTES):
            digest.update(chunk)
    return digest.hexdigest()


def compute_sha256_manifest(root: Path) -> dict[str, str]:
    """Вычисляет SHA-256 хеши всех файлов в директории датасета.

    Пропускает служебную папку ``.git/`` и сам файл ``manifest.json``.

    Args:
        root: Корневая директория загруженного датасета.

    Returns:
        Отсортированный словарь ``{относительный_posix_путь: sha256_hex}``.
    """
    root = Path(root)
    entries: dict[str, str] = {}
    for file_path in sorted(root.rglob("*")):
        if not file_path.is_file():
            continue
        rel = file_path.relative_to(root)
        if ".git" in rel.parts or rel.as_posix() == MANIFEST_FILENAME:
            continue
        entries[rel.as_posix()] = _sha256_file(file_path)
    return entries


def write_manifest(
    dataset_dir: Path,
    spec: DatasetSpec,
    *,
    resolved_commit: str | None = None,
) -> Path:
    """Сохраняет ``manifest.json`` с метаданными источника и SHA-256 хешами файлов.

    Args:
        dataset_dir: Директория загруженного датасета.
        spec: Описание датасета из реестра.
        resolved_commit: Фактический commit SHA загруженного репозитория.

    Returns:
        Путь к записанному файлу ``manifest.json``.
    """
    dataset_dir = Path(dataset_dir)
    files = compute_sha256_manifest(dataset_dir)
    payload = {
        "dataset": spec.name,
        "url": spec.url,
        "commit": resolved_commit if resolved_commit is not None else spec.commit,
        "license": spec.license,
        "file_count": len(files),
        "files": files,
    }
    manifest_path = dataset_dir / MANIFEST_FILENAME
    manifest_path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return manifest_path


def verify_manifest(dataset_dir: Path) -> tuple[bool, list[str]]:
    """Сверяет файлы в директории с записанным ``manifest.json``.

    Args:
        dataset_dir: Директория датасета с файлом ``manifest.json``.

    Returns:
        Кортеж ``(ok, mismatches)``, где ``mismatches`` перечисляет расхождения.
    """
    dataset_dir = Path(dataset_dir)
    manifest_path = dataset_dir / MANIFEST_FILENAME
    if not manifest_path.is_file():
        return False, [f"Отсутствует файл {MANIFEST_FILENAME}"]

    payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    expected: dict[str, str] = payload.get("files", {})
    actual = compute_sha256_manifest(dataset_dir)

    mismatches: list[str] = []
    for rel_path, expected_hash in sorted(expected.items()):
        actual_hash = actual.get(rel_path)
        if actual_hash is None:
            mismatches.append(f"Отсутствует файл: {rel_path}")
        elif actual_hash != expected_hash:
            mismatches.append(f"Несовпадение SHA-256: {rel_path}")
    for rel_path in sorted(actual):
        if rel_path not in expected:
            mismatches.append(f"Лишний файл вне манифеста: {rel_path}")

    return len(mismatches) == 0, mismatches


def fetch_dataset(
    name: str,
    data_root: Path = Path("data"),
    *,
    repo_url_override: str | None = None,
    pin_commit: bool = True,
) -> Path:
    """Клонирует разрешённый датасет в ``data/raw/<name>`` и пишет SHA-256 манифест.

    Если директория уже существует и проходит проверку ``manifest.json``, повторное
    клонирование не выполняется.

    Args:
        name: Имя датасета из реестра ``allegro_performer.data.registry``.
        data_root: Базовая директория данных (по умолчанию ``data``).
        repo_url_override: Локальный или тестовый URL репозитория для офлайн-проверок.
        pin_commit: Переключаться ли на зафиксированный в реестре commit SHA.

    Returns:
        Путь к директории загруженного датасета.

    Raises:
        ValueError: Если датасет неизвестен или не поддерживает автоматическую загрузку.
    """
    spec = get_dataset_spec(name)
    if not spec.downloadable:
        raise ValueError(
            f"Датасет '{name}' не загружается автоматически (этап {spec.stage}). "
            f"См. карточку в docs/datasets/{name}.md (если создана) или docs/datasets/README.md."
        )

    target_dir = Path(data_root) / "raw" / spec.name
    if target_dir.exists():
        ok, _ = verify_manifest(target_dir)
        if ok:
            return target_dir
        raise ValueError(
            f"Директория '{target_dir}' уже существует, но не прошла проверку манифеста. "
            "Удалите или проверьте её вручную перед повторной загрузкой."
        )

    target_dir.parent.mkdir(parents=True, exist_ok=True)
    source_url = repo_url_override if repo_url_override is not None else spec.url
    subprocess.run(["git", "clone", source_url, str(target_dir)], check=True)

    if pin_commit and spec.commit and repo_url_override is None:
        subprocess.run(
            ["git", "checkout", "--detach", spec.commit],
            cwd=target_dir,
            check=True,
        )

    head = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=target_dir,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()

    write_manifest(target_dir, spec, resolved_commit=head)
    return target_dir
