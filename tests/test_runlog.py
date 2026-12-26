"""Тесты журналирования запусков в директории runs/."""

from __future__ import annotations

import json
from pathlib import Path

from allegro_performer.config import ExperimentConfig
from allegro_performer.runlog import create_run_dir, write_run_metrics


def test_create_run_dir_and_update_metrics(tmp_path: Path) -> None:
    cfg = ExperimentConfig(
        id="test_exp",
        stage=1,
        dataset="vienna4x22",
        split="leave_one_piece_out",
        model="ridge",
        renderer="pianoteq",
        seed=7,
        features=("pitch",),
        targets=("velocity",),
        model_params={"alpha": 2.0},
    )
    run_dir = create_run_dir(cfg, runs_root=tmp_path, dry_run=True)
    assert run_dir.is_dir()

    snapshot = json.loads((run_dir / "config_snapshot.json").read_text(encoding="utf-8"))
    assert snapshot["id"] == "test_exp"
    assert snapshot["seed"] == 7
    assert snapshot["features"] == ["pitch"]
    assert snapshot["model_params"] == {"alpha": 2.0}

    env = json.loads((run_dir / "env.json").read_text(encoding="utf-8"))
    assert "python_version" in env
    assert "git_commit" in env
    assert "packages" in env

    metrics_initial = json.loads((run_dir / "metrics.json").read_text(encoding="utf-8"))
    assert metrics_initial["status"] == "dry_run"

    write_run_metrics(
        run_dir,
        status="completed",
        metrics={"velocity_mae": 8.5},
        error=None,
    )
    metrics_updated = json.loads((run_dir / "metrics.json").read_text(encoding="utf-8"))
    assert metrics_updated["status"] == "completed"
    assert metrics_updated["metrics"]["velocity_mae"] == 8.5
    assert metrics_updated["error"] is None
