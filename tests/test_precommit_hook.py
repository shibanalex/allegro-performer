"""Проверка .githooks/pre-commit на блокировку .md, docs/, данных, аудио и весов."""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

HOOKS_DIR = Path(__file__).resolve().parent.parent / ".githooks"


def _init_repo(repo_dir: Path) -> None:
    subprocess.run(["git", "init", "-b", "main"], cwd=repo_dir, check=True, capture_output=True)
    subprocess.run(
        ["git", "config", "core.hooksPath", str(HOOKS_DIR)],
        cwd=repo_dir,
        check=True,
        capture_output=True,
    )
    subprocess.run(["git", "config", "user.name", "Test"], cwd=repo_dir, check=True)
    subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=repo_dir, check=True)


def test_precommit_allows_python_file(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    (tmp_path / "ok.py").write_text("x = 1\n", encoding="utf-8")
    subprocess.run(["git", "add", "ok.py"], cwd=tmp_path, check=True)
    result = subprocess.run(
        ["git", "commit", "-m", "add py"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr


@pytest.mark.parametrize(
    "rel_path",
    [
        "note.md",
        "docs/a.txt",
        "data/x.csv",
        "clip.wav",
        "model.pt",
        "song.MID",
    ],
)
def test_precommit_blocks_forbidden_paths(tmp_path: Path, rel_path: str) -> None:
    _init_repo(tmp_path)
    target = tmp_path / rel_path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("forbidden", encoding="utf-8")
    subprocess.run(["git", "add", "-f", rel_path], cwd=tmp_path, check=True)
    result = subprocess.run(
        ["git", "commit", "-m", "should fail"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )
    assert result.returncode != 0
    assert "pre-commit" in result.stderr
