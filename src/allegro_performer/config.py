"""Загрузка и валидация конфигураций экспериментов в формате TOML.

Этап 1 — текущий цикл.
"""

from __future__ import annotations

import tomllib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

ALLOWED_RENDERERS_STAGE1 = frozenset({"pianoteq", "fluidsynth"})

_REQUIRED_KEYS = (
    "id",
    "stage",
    "dataset",
    "split",
    "model",
    "renderer",
    "seed",
    "features",
    "targets",
)


@dataclass(frozen=True)
class ExperimentConfig:
    """Описание одного воспроизводимого эксперимента.

    Attributes:
        id: Уникальный идентификатор эксперимента (например, ``exp001_ridge_a``).
        stage: Номер этапа дорожной карты (``1`` — фортепианный MVP).
        dataset: Имя корпуса из реестра ``allegro_performer.data.registry``.
        split: Схема разбиения данных (например, ``leave_one_piece_out``).
        model: Имя модели (например, ``baseline0``, ``ridge``).
        renderer: Имя аудиорендерера (для этапа 1: ``pianoteq`` или ``fluidsynth``).
        seed: Целочисленное зерно генератора случайных чисел (>= 0).
        features: Упорядоченный список имён признаков.
        targets: Непустой список целевых переменных.
        model_params: Словарь гиперпараметров модели.
        notes: Свободная заметка о гипотезе или ограничениях запуска.
    """

    id: str
    stage: int
    dataset: str
    split: str
    model: str
    renderer: str
    seed: int
    features: tuple[str, ...]
    targets: tuple[str, ...]
    model_params: dict[str, Any] = field(default_factory=dict)
    notes: str = ""


def _require_non_empty_str(raw: dict[str, Any], key: str) -> str:
    value = raw.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Поле '{key}' должно быть непустой строкой.")
    return value.strip()


def _require_str_tuple(raw: dict[str, Any], key: str, *, allow_empty: bool) -> tuple[str, ...]:
    value = raw.get(key)
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise ValueError(f"Поле '{key}' должно быть списком строк.")
    cleaned = tuple(item.strip() for item in value)
    if not allow_empty and not cleaned:
        raise ValueError(f"Поле '{key}' не должно быть пустым.")
    if any(not item for item in cleaned):
        raise ValueError(f"Поле '{key}' содержит пустую строку.")
    return cleaned


def load_experiment_config(path: Path) -> ExperimentConfig:
    """Загружает и проверяет TOML-конфигурацию эксперимента.

    Args:
        path: Путь к ``.toml`` файлу эксперимента.

    Returns:
        Валидированный объект ``ExperimentConfig``.

    Raises:
        FileNotFoundError: Если файл конфигурации не найден.
        ValueError: Если отсутствуют обязательные поля или значения некорректны.
    """
    config_path = Path(path)
    if not config_path.is_file():
        raise FileNotFoundError(f"Файл конфигурации не найден: {config_path}")

    with config_path.open("rb") as fh:
        raw = tomllib.load(fh)

    missing = [key for key in _REQUIRED_KEYS if key not in raw]
    if missing:
        joined = ", ".join(missing)
        raise ValueError(f"В конфиге {config_path} отсутствуют обязательные поля: {joined}")

    exp_id = _require_non_empty_str(raw, "id")
    dataset = _require_non_empty_str(raw, "dataset")
    split = _require_non_empty_str(raw, "split")
    model = _require_non_empty_str(raw, "model")
    renderer = _require_non_empty_str(raw, "renderer")

    stage = raw["stage"]
    if isinstance(stage, bool) or not isinstance(stage, int) or stage < 1:
        raise ValueError("Поле 'stage' должно быть положительным целым числом.")

    seed = raw["seed"]
    if isinstance(seed, bool) or not isinstance(seed, int) or seed < 0:
        raise ValueError("Поле 'seed' должно быть неотрицательным целым числом.")

    if stage == 1 and renderer not in ALLOWED_RENDERERS_STAGE1:
        allowed = ", ".join(sorted(ALLOWED_RENDERERS_STAGE1))
        raise ValueError(
            f"Недопустимый renderer '{renderer}' для этапа 1. Разрешены: {allowed}."
        )

    features = _require_str_tuple(raw, "features", allow_empty=True)
    targets = _require_str_tuple(raw, "targets", allow_empty=False)

    model_params = raw.get("model_params", {})
    if not isinstance(model_params, dict):
        raise ValueError("Поле 'model_params' должно быть таблицей (словарем).")

    notes = raw.get("notes", "")
    if not isinstance(notes, str):
        raise ValueError("Поле 'notes' должно быть строкой.")

    return ExperimentConfig(
        id=exp_id,
        stage=stage,
        dataset=dataset,
        split=split,
        model=model,
        renderer=renderer,
        seed=seed,
        features=features,
        targets=targets,
        model_params=dict(model_params),
        notes=notes,
    )
