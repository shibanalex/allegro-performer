"""Офлайн-тесты загрузчика датасетов и SHA-256 манифеста."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest

from allegro_performer.data.fetch import MANIFEST_FILENAME, fetch_dataset, verify_manifest


def _make_local_repo(repo_dir: Path) -> None:
    repo_dir.mkdir(parents=True)
    (repo_dir / "sample.txt").write_text("score data", encoding="utf-8")
    subprocess.run(["git", "init", "-b", "main"], cwd=repo_dir, check=True, capture_output=True)
    subprocess.run(
        [
            "git",
            "-c",
            "user.name=Test",
            "-c",
            "user.email=test@example.com",
            "add",
            "sample.txt",
        ],
        cwd=repo_dir,
        check=True,
        capture_output=True,
    )
    subprocess.run(
        [
            "git",
            "-c",
            "user.name=Test",
            "-c",
            "user.email=test@example.com",
            "commit",
            "-m",
            "init",
        ],
        cwd=repo_dir,
        check=True,
        capture_output=True,
    )


def test_fetch_dataset_offline_and_verify_manifest(tmp_path: Path) -> None:
    src_repo = tmp_path / "upstream"
    _make_local_repo(src_repo)
    data_root = tmp_path / "data"

    fetched_dir = fetch_dataset(
        "vienna4x22",
        data_root=data_root,
        repo_url_override=str(src_repo),
        pin_commit=False,
    )
    assert fetched_dir == data_root / "raw" / "vienna4x22"
    manifest_path = fetched_dir / MANIFEST_FILENAME
    assert manifest_path.is_file()

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["dataset"] == "vienna4x22"
    assert manifest["file_count"] == 1
    assert "sample.txt" in manifest["files"]

    ok, mismatches = verify_manifest(fetched_dir)
    assert ok is True
    assert mismatches == []

    # Повторный вызов возвращает существующую директорию без ошибки
    again = fetch_dataset(
        "vienna4x22",
        data_root=data_root,
        repo_url_override=str(src_repo),
        pin_commit=False,
    )
    assert again == fetched_dir

    # Повреждение файла обнаруживается проверкой манифеста
    (fetched_dir / "sample.txt").write_text("tampered", encoding="utf-8")
    ok_after, mismatches_after = verify_manifest(fetched_dir)
    assert ok_after is False
    assert any("sample.txt" in msg for msg in mismatches_after)


def test_fetch_rejects_manual_and_unknown_datasets(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="не загружается автоматически"):
        fetch_dataset("asap", data_root=tmp_path)
    with pytest.raises(ValueError, match="Неизвестный датасет"):
        fetch_dataset("does_not_exist", data_root=tmp_path)
