"""Метрические признаки партитуры (позиция в такте, сила доли, размер).

Этап 1 — текущий цикл.
"""

from __future__ import annotations

from typing import Any


def compute_metrical_features(score: Any, note_array: Any) -> dict[str, Any]:
    """Вычисляет метрическую позицию каждой ноты в долях и долю такта.

    Args:
        score: Объект партитуры.
        note_array: Массив нот партитуры (единицы: beats).

    Returns:
        Словарь ``{имя_признака: массив_длины_N}``.
    """
    raise NotImplementedError(
        "TODO(Алексей): реализовать метрические признаки (см. docs/week-01.md, День 5)."
    )
