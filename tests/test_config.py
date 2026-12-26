"""Тесты загрузки и валидации TOML-конфигов экспериментов."""

from __future__ import annotations

from pathlib import Path

import pytest

from allegro_performer.config import load_experiment_config

EXPERIMENTS_DIR = Path(__file__).resolve().parent.parent / "configs" / "experiments"


@pytest.mark.parametrize(
    ("filename", "expected_model"),
    [
        ("exp000_baseline0.toml", "baseline0"),
        ("exp001_ridge_a.toml", "ridge"),
        ("exp002_ridge_b.toml", "ridge"),
    ],
)
def test_load_shipped_configs(filename: str, expected_model: str) -> None:
    cfg = load_experiment_config(EXPERIMENTS_DIR / filename)
    assert cfg.stage == 1
    assert cfg.dataset == "vienna4x22"
    assert cfg.split == "leave_one_piece_out"
    assert cfg.model == expected_model
    assert cfg.renderer in {"pianoteq", "fluidsynth"}
    assert cfg.seed == 42
    assert len(cfg.targets) >= 1


def test_exp002_extends_exp001_features() -> None:
    cfg_a = load_experiment_config(EXPERIMENTS_DIR / "exp001_ridge_a.toml")
    cfg_b = load_experiment_config(EXPERIMENTS_DIR / "exp002_ridge_b.toml")
    assert set(cfg_a.features).issubset(set(cfg_b.features))
    assert len(cfg_b.features) > len(cfg_a.features)


def test_invalid_renderer_rejected(tmp_path: Path) -> None:
    bad = tmp_path / "bad.toml"
    bad.write_text(
        """
id = "bad"
stage = 1
dataset = "vienna4x22"
split = "leave_one_piece_out"
model = "ridge"
renderer = "swam"
seed = 1
features = []
targets = ["velocity"]
""",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="renderer"):
        load_experiment_config(bad)


def test_empty_targets_rejected(tmp_path: Path) -> None:
    bad = tmp_path / "bad.toml"
    bad.write_text(
        """
id = "bad"
stage = 1
dataset = "vienna4x22"
split = "leave_one_piece_out"
model = "ridge"
renderer = "pianoteq"
seed = 1
features = []
targets = []
""",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="targets"):
        load_experiment_config(bad)


def test_negative_seed_rejected(tmp_path: Path) -> None:
    bad = tmp_path / "bad.toml"
    bad.write_text(
        """
id = "bad"
stage = 1
dataset = "vienna4x22"
split = "leave_one_piece_out"
model = "ridge"
renderer = "pianoteq"
seed = -5
features = []
targets = ["velocity"]
""",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="seed"):
        load_experiment_config(bad)


def test_missing_required_fields_rejected(tmp_path: Path) -> None:
    bad = tmp_path / "bad.toml"
    bad.write_text('id = "only_id"\n', encoding="utf-8")
    with pytest.raises(ValueError, match="отсутствуют обязательные поля"):
        load_experiment_config(bad)
