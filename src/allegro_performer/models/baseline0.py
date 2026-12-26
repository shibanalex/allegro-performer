"""Baseline 0: буквальное (deadpan) исполнение с фиксированным темпом и динамикой.

Этап 1 — текущий цикл.
См. ``docs/research-question.md`` (Baseline 0).
"""

from __future__ import annotations

from typing import Any


class DeadpanBaselineModel:
    """Константный baseline: возвращает фиксированную динамику, темп и нулевые сдвиги."""

    def __init__(self, default_velocity: float = 64.0, default_bpm: float = 120.0) -> None:
        self.default_velocity = default_velocity
        self.default_bpm = default_bpm

    def fit(self, features: Any, targets: Any) -> DeadpanBaselineModel:
        """Сохраняет константу (или среднее train — выбрать и зафиксировать явно)."""
        raise NotImplementedError(
            "TODO(Алексей): реализовать Baseline 0 (константный / deadpan MIDI, "
            "см. docs/week-01.md, День 5)."
        )

    def predict(self, features: Any) -> Any:
        """Предсказывает константные исполнительские параметры."""
        raise NotImplementedError(
            "TODO(Алексей): реализовать предсказание Baseline 0."
        )
