"""Группы признаков: базовые (Baseline A) и структурные (модель B / абляции).

Этап 1 — текущий цикл.
"""

from __future__ import annotations

from typing import Any


def extract_basic_features(score: Any, note_array: Any) -> dict[str, Any]:
    """Базовая группа признаков для Baseline A.

    Ожидаемые признаки (раздел 3 Notion): ``pitch``, ``duration``, ``metrical_position``,
    ``written_dynamics``, ``local_context``.

    Args:
        score: Объект партитуры.
        note_array: Массив нот партитуры.

    Returns:
        Словарь ``{имя_признака: массив_длины_N}``.
    """
    raise NotImplementedError(
        "TODO(Алексей): реализовать базовую группу признаков для exp001_ridge_a "
        "(см. docs/research-question.md)."
    )


def extract_structural_features(score: Any, note_array: Any) -> dict[str, Any]:
    """Структурная группа признаков для модели B и последующих абляций.

    Предварительные кандидаты: ``cadence_proximity``, ``phrase_position``,
    ``harmonic_tension``. Зафиксировать точный список до просмотра тестовых результатов.

    Args:
        score: Объект партитуры.
        note_array: Массив нот партитуры.

    Returns:
        Словарь ``{имя_признака: массив_длины_N}``.
    """
    raise NotImplementedError(
        "TODO(Алексей): реализовать структурные признаки для exp002_ridge_b "
        "и абляции по каждой группе отдельно (Недели 5–8)."
    )
