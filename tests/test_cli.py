"""Тесты командной строки ``allegro``."""

from __future__ import annotations

import json
from pathlib import Path

from allegro_performer.cli import main

ROOT = Path(__file__).resolve().parent.parent


def test_cli_info(capsys) -> None:
    code = main(["info"])
    assert code == 0
    out = capsys.readouterr().out
    assert "allegro-performer" in out
    assert "vienna4x22" in out
    assert "Pianoteq 9" in out


def test_cli_run_dry_run(tmp_path: Path) -> None:
    cfg = ROOT / "configs" / "experiments" / "exp000_baseline0.toml"
    code = main(["run", str(cfg), "--runs-dir", str(tmp_path), "--dry-run"])
    assert code == 0
    runs = list(tmp_path.iterdir())
    assert len(runs) == 1
    metrics = json.loads((runs[0] / "metrics.json").read_text(encoding="utf-8"))
    assert metrics["status"] == "dry_run"


def test_cli_run_stops_cleanly_at_not_implemented(tmp_path: Path) -> None:
    cfg = ROOT / "configs" / "experiments" / "exp001_ridge_a.toml"
    code = main(["run", str(cfg), "--runs-dir", str(tmp_path)])
    assert code == 2
    runs = list(tmp_path.iterdir())
    assert len(runs) == 1
    metrics = json.loads((runs[0] / "metrics.json").read_text(encoding="utf-8"))
    assert metrics["status"] == "not_implemented"
    assert "TODO" in (metrics["error"] or "")


def test_cli_render_returns_2_for_stub() -> None:
    code = main(["render", "input.mid", "--out", "output.wav", "--backend", "pianoteq"])
    assert code == 2
