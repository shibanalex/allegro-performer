"""Выравнивание нот партитуры и исполнительских событий.

Этап 1 — текущий цикл.
См. ``docs/algorithms/alignment-dtw.md`` и ``docs/algorithms/score-performance-matching.md``.
"""

from __future__ import annotations

from typing import Any


def align_score_performance(
    score_note_array: Any,
    performance_note_array: Any,
    alignment: list[dict[str, Any]] | None = None,
) -> list[dict[str, Any]]:
    """Сопоставляет ноты партитуры и исполненные ноты с учётом повторов, пропусков и вставок.

    Args:
        score_note_array: Массив нот партитуры (единицы: beats).
        performance_note_array: Массив нот исполнения (единицы: seconds).
        alignment: Готовая разметка соответствий из Match-файла (если есть).

    Returns:
        Список пар/записей выравнивания со статусами ``match`` / ``deletion`` / ``insertion``.
    """
    raise NotImplementedError(
        "TODO(Алексей): реализовать сопоставление нот партитуры и исполнения "
        "(см. docs/algorithms/score-performance-matching.md)."
    )
