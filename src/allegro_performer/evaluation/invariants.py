"""Инварианты верности авторской партитуре.

Этап 1 — текущий цикл.
См. ``docs/architecture.md`` и ``docs/definition-of-done.md``.
"""

from __future__ import annotations

from typing import Any

from allegro_performer.performance.ir import PerformanceIR


def verify_score_fidelity(
    score_note_array: Any,
    performance: PerformanceIR,
) -> tuple[bool, list[str]]:
    """Проверяет, что модель не изменила высоты, порядок, состав голосов и число нот.

    Разночтения повторов, орнаменты, транспозиции и неполные соответствия должны
    обрабатываться явно, без молчаливых исправлений.

    Args:
        score_note_array: Исходный массив нот партитуры.
        performance: Полученное представление исполнения ``PerformanceIR``.

    Returns:
        Кортеж ``(ok, violations)``.
    """
    raise NotImplementedError(
        "TODO(Алексей): реализовать проверку сохранения нот, высот и голосов "
        "(см. docs/definition-of-done.md)."
    )
