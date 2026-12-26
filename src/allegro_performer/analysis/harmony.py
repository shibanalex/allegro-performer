"""Гармонические признаки партитуры (тональный контекст, напряжение, аккорды).

Этап 1 — текущий цикл (подключается после Baseline A, Недели 5–6).
"""

from __future__ import annotations

from typing import Any


def compute_harmonic_features(score: Any, note_array: Any) -> dict[str, Any]:
    """Вычисляет проверяемые score-derived признаки гармонии и гармонического напряжения.

    Args:
        score: Объект партитуры.
        note_array: Массив нот партитуры (единицы: beats).

    Returns:
        Словарь ``{имя_признака: массив_длины_N}``.
    """
    raise NotImplementedError(
        "TODO(Алексей): выбрать и реализовать одну проверяемую группу гармонических признаков "
        "(см. docs/research-question.md и docs/roadmap.md, Недели 5–6)."
    )
